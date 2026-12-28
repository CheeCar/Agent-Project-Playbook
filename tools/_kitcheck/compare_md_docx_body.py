"""What compare_md_docx.py does when it runs: the checks themselves. How to run it, and what it checks, is at the top of
compare_md_docx.py. Internal: compare_md_docx.py loads this file from this
folder only, and calls main(); see the loader there."""
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
import zlib


class NotCompared(Exception):
    """A fixed diagnostic that never quotes the input or a converter message."""


def read_md(path):
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except UnicodeDecodeError:
        raise NotCompared("Markdown is not UTF-8 text")
    if "\x00" in text:
        raise NotCompared("Markdown holds a NUL character")
    if not re.search(r"\w", text):
        raise NotCompared("Markdown has no text to compare")
    return text


def read_word(path):
    # Only absence means "optional". An empty member is broken XML, not a
    # request to fall back to the default styles. Parse before running pandoc.
    try:
        with zipfile.ZipFile(path) as z:
            doc = ET.fromstring(z.read("word/document.xml"))
            notes = ET.fromstring(z.read("word/footnotes.xml")) if "word/footnotes.xml" in z.namelist() else None
            styles = ET.fromstring(z.read("word/styles.xml")) if "word/styles.xml" in z.namelist() else None
    except (ET.ParseError, LookupError, ValueError, UnicodeError):
        raise NotCompared("a required Word part is missing or its XML cannot be read")
    except (OSError, RuntimeError, zipfile.BadZipFile, EOFError, zlib.error):
        raise NotCompared("the Word file cannot be read")
    return doc, notes, styles


def pandoc(args, given=None):
    try:
        r = subprocess.run(["pandoc"] + args, input=given, capture_output=True, encoding="utf-8")
    except FileNotFoundError:
        raise NotCompared("pandoc not found")
    if r.returncode:
        raise NotCompared("pandoc could not read the input (%s)" % ("exit code %d" % r.returncode if r.returncode > 0 else "ended by signal %d" % -r.returncode))
    return r.stdout


def reading(path, fmt):
    return json.loads(pandoc([os.path.abspath(path), "-f", fmt, "-t", "json", "--preserve-tabs"]))


def keep(text):
    return "".join(ch for ch in text if ch.isalnum())


def near(text, lines):
    want = keep(text)[:24]
    return next((i for i, line in enumerate(lines, 1) if want in keep(line)), 0) if len(want) >= 6 else 0


def at(n):
    return ", near line %d of the md" % n if n else ""


# Check 1. On both sides, before the plain text is written: struck-out text is taken without its marks and pictures
# are left out (the plain text marks them in ways the Word file doesn't carry); the items of a bulleted list stand
# without their bullets, and every numbered list has its numbers written the same way (read back from the Word file, a
# list inside a list can come with another mark after the number, and a code block in a list with one more bullet);
# a code block is taken out and its place marked (where it stands is compared here; check 3 compares what is in it,
# character for character).
HERE = "\ue000"   # stands where a code block stood (a character no text uses)
def unmarked(x):
    if isinstance(x, list):
        out = []
        for v in x:
            t = v.get("t") if isinstance(v, dict) else None
            if t == "Strikeout": out += unmarked(v["c"])
            elif t == "Image": continue
            elif t == "CodeBlock":   # its place is compared here, its text by check 3; an empty one has no place (the converter doesn't read one back from the start of a Word file)
                if v["c"][1].strip(): out.append({"t": "Para", "c": [{"t": "Str", "c": HERE}]})
            elif t == "BulletList": out += [b for item in v["c"] for b in unmarked(item)]
            elif t == "OrderedList": out.append({"t": t, "c": [[v["c"][0][0], {"t": "Decimal"}, {"t": "Period"}], unmarked(v["c"][1])]})
            else: out.append(unmarked(v))
        return out
    if isinstance(x, dict): return {k: unmarked(v) for k, v in x.items()}
    return x
def plain(doc):   # one piece per line of the plain text, spaces left out
    out = []
    for l in pandoc(["-f", "json", "-t", "plain", "--wrap=none"], json.dumps(unmarked(doc))).split("\n"):
        if re.fullmatch(r"[\s\-+|=:]*", l): continue   # an empty line, or one drawn around a table or between its rows
        if re.fullmatch(r"\s*\|.*\|\s*", l): l = l.replace("|", "")   # a row of a table drawn with bars
        x = re.sub(r"\s+", "", l)
        if HERE in x and out and out[-1][0] == x: continue   # code blocks one after another are one place (read back from the Word file they can come as one)
        out.append((x, l))
    return out


def check_plain(markdown, word, lines):
    pa, pb = plain(markdown), plain(word)
    a, b = "".join(x for x, _ in pa), "".join(x for x, _ in pb)
    label = "check 1 (both to plain text): "
    if a == b:
        return True, label + "same %d %d" % (len(a), len(b))
    k = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    n, line = 0, ""
    for x, line in pa:
        n += len(x)
        if n > k: break
    return False, label + "DIFFERENT %d %d (spaces left out); the first difference is at character %d%s" % (
        len(a), len(b), k + 1, at(near(line, lines)))


# Check 2 reads the source lines and the XML independently of pandoc. A
# fenced block is literal even when its body looks like reference definitions,
# list numbers or emoji. A container can end before the fence is closed.
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
QUOTE = re.compile(r"^ {0,3}> ?")
ITEM = re.compile(r"^ {0,3}(?:[-*+]|\d{1,9}[.)])( {1,4}(?! )| )")
OPEN = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def fenced_lines(lines):
    """Map original line numbers to literal content, or None for fence markers.

    Track quote prefixes and the actual continuation widths of list markers.
    A new marker is recognized only outside code. Four spaces showing an
    example fence in indented code do not open a fence in the next paragraph.
    """
    blocks, containers, close = {}, [], None
    for n, raw in enumerate(lines, 1):
        line = raw.expandtabs(4)
        for i, width in enumerate(containers):
            if width is None:
                mark = QUOTE.match(line)
                if mark:
                    line = line[mark.end():]
                    continue
            elif not line.strip() or line.startswith(" " * width):
                line = line[width:]
                continue
            del containers[i:]
            close = None
            break
        if close is not None:
            if close.fullmatch(line):
                blocks[n] = close = None
            else:
                blocks[n] = line
            continue
        while True:
            quote = QUOTE.match(line)
            mark = quote or ITEM.match(line)
            if not mark: break
            containers.append(None if quote else mark.end())
            line = line[mark.end():]
        m = OPEN.match(line)
        if m:
            fence, info = m.groups()
            if fence[0] == "`" and "`" in info: continue
            close = re.compile(r" {0,3}%s{%d,} *" % (fence[0], len(fence)))
            blocks[n] = None
    return blocks


NOTE_DEF = re.compile(r"^\[\^[^\]\s]+\]:")
REF_DEF = re.compile(r"^(?:\s*>)*\s*\[(?!\^)([^\]]+)\]:\s*(?:<[^>]*>|\S+)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*$")
label = lambda s: re.sub(r"\s+", " ", s).strip().casefold()
ENTITY = re.compile(r"&(?:#\d{1,7}|#[xX][0-9a-fA-F]{1,6}|[A-Za-z][A-Za-z0-9]{1,31});")
NUMBER = re.compile(r"^((?:\s*>)*\s*)\d+[.)][ \t]+")   # the number of a list item, also in a quoted line
def written(l, refs):   # the line as ordinary text: what of it is text in the Word file
    def named(m): return "]" if label(m.group(1)) in refs else m.group(0)
    spans = []   # code spans are set aside first: nothing inside them is a link, a picture, or a box
    def aside(m): spans.append(m.group(0)); return "\x00%d\x00" % (len(spans) - 1)
    l = re.sub(r"(`+)(?!`).*?(?<!`)\1(?!`)", aside, l)
    l = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", l)   # a picture
    l = re.sub(r"!\[([^\]]*)\]\[([^\]]*)\]", lambda m: "" if label(m.group(2) or m.group(1)) in refs else m.group(0), l)
    l = re.sub(r"!\[([^\]]*)\](?![\[(])", lambda m: "" if label(m.group(1)) in refs else m.group(0), l)   # a picture named by its description alone
    l = re.sub(r"\]\(\s*(?:<[^>]*>|(?:[^()\s]|\([^()\s]*\))*)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)", "]", l)   # the address of a link
    l = re.sub(r"\]\[([^\]]*)\]", named, l)   # the name of an address given on a line of its own
    l = re.sub(r"\[\^[^\]\s]+\]", "", l)   # the mark of a note
    l = re.sub(r"^((?:\s*>)*\s*(?:[-*+]|\d+[.)])[ \t]+)\[[ xX]\][ \t]", r"\1", l)   # the box of a task item
    l = NUMBER.sub(r"\1", l)   # the number of a list item
    l = ENTITY.sub(lambda m: html.unescape(m.group(0)), l)
    return re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m.group(1))].replace(":", "\x00"), l)


SHORT = re.compile(r":([a-z0-9_+-]+):")


def short_match(line, text, pos):
    """Match optional emoji names without backtracking over their subsets.

    A state is a viable start and its preferred end. Work from the last
    required token backwards. For an optional token, skipping it wins ties,
    so a trailing emoji cannot consume the start of the following line.
    There are at most len(text)+1 states at any step.
    """
    parts = [(keep(s), i % 2) for i, s in enumerate(SHORT.split(line))]
    parts = [(s, optional) for s, optional in parts if s]
    while parts and parts[-1][1]:
        parts.pop()
    if not parts: return pos, pos

    tail, _ = parts.pop()
    ends = {}
    i = text.find(tail, pos)
    while i != -1:
        ends[i] = i + len(tail)
        i = text.find(tail, i + 1)
    for token, optional in reversed(parts):
        if not ends: return None
        width = len(token)
        earlier = {i - width: end for i, end in ends.items()
                   if i - width >= pos and text.startswith(token, i - width)}
        if optional: earlier.update(ends)
        ends = earlier
    if ends:
        first = min(ends)
        return first, ends[first]
    return None


def find_line(line, text, pos, refs, literal=False):
    # The empty line is satisfied without advancing. Otherwise prefer the
    # earliest position, then the standard Markdown reading, then raw forms.
    if literal:
        spellings = [keep(line)]
        short = None
    else:
        normal = written(line, refs)
        if not keep(normal): return pos
        spellings = [keep(normal), keep(line), keep(NUMBER.sub(r"\1", line))]
        short = short_match(normal, text, pos) if SHORT.search(normal) else None
    best = short
    for word in dict.fromkeys(spellings):
        if not word: return pos
        i = text.find(word, pos)
        if i >= 0 and (best is None or i < best[0]):
            best = (i, i + len(word))
    return best[1] if best else None


def check_order(lines, root, notes):
    def letters(part):
        return keep("".join(t.text or "" for t in part.iter(W + "t")))
    body = letters(root)
    foot = letters(notes) if notes is not None else ""
    blocks = fenced_lines(lines)
    refs = {label(m.group(1)) for n, line in enumerate(lines, 1)
            if n not in blocks for m in [REF_DEF.match(line)] if m}
    pos, missing = 0, []
    in_note = blank = False
    for n, raw in enumerate(lines, 1):
        literal = n in blocks
        line = blocks.get(n, raw)
        if line is None or (not literal and REF_DEF.match(line)): continue
        m = NOTE_DEF.match(line) if notes is not None and not literal else None
        if m:
            in_note, blank = True, False
        elif in_note:
            if not raw.strip(): blank = True
            elif blank and not re.match(r"^(    |\t)", raw): in_note = False
        if in_note:
            # Footnotes are ordered by their markers, not by their definitions.
            if find_line(line[m.end():] if m else line, foot, 0, refs, literal) is not None:
                continue
            in_note = False
        end = find_line(line, body, pos, refs, literal)
        if end is None: missing.append(n)
        else: pos = end
    label2 = "check 2 (straight from the Word file): "
    if not missing: return True, label2 + "all lines found in order"
    where = "line " + str(missing[0]) if len(missing) == 1 else "lines " + ", ".join(map(str, missing[:5]))
    return False, label2 + "MISSING %d: %s of the md%s" % (
        len(missing), where, "" if len(missing) <= 5 else " and more")


# Check 3. The md side is the converter's own reading of the md (its code spans and code blocks, in order; code spans
# with nothing between them are one piece, as in the Word file), and every line of every piece must also be in the md
# as written (spaces and line breaks apart). The Word side is taken from the XML by style: a paragraph in the
# code-block style is one piece; runs in the code style are one piece, neighbors joined. Code in notes at the foot is
# compared after the rest, on both sides.
THROUGH = ("Emph", "Strong", "Strikeout", "Underline", "Superscript", "Subscript", "SmallCaps", "Span", "Link", "Quoted", "Cite")
def md_code(markdown):   # the pieces; each piece is a list of the spans it is made of (one, unless spans stand side by side)
    main, foot = [], []
    def walk(x, out, joined):   # joined[0]: the last thing read was a code span, so the next one goes on with it
        if isinstance(x, list):
            for v in x: walk(v, out, joined)
        elif isinstance(x, dict):
            t = x.get("t")
            if t == "Code":
                if joined[0]: out[-1][1].append(x["c"][1])
                else: out.append((False, [x["c"][1]]))
                joined[0] = True
            elif t == "CodeBlock": out.append((True, [x["c"][1]])); joined[0] = False
            elif t == "Note": joined[0] = False; walk(x.get("c"), foot, [False])
            elif t == "Image": joined[0] = False   # a picture is left out, its description too
            elif t in THROUGH: walk(x.get("c"), out, joined)
            else:
                joined[0] = False
                for v in x.values(): walk(v, out, joined)
                joined[0] = False
    walk(markdown.get("blocks", []), main, [False]); return main + foot


def style_id(styles, name, default):   # the converter finds the styles of the Word file by name; the id is what the text carries
    if styles is None: return default
    for s in styles.iter(W + "style"):
        n = s.find(W + "name")
        if n is not None and (n.get(W + "val") or "").lower() == name: return s.get(W + "styleId") or default
    return default
MARKS = {W + "br": "\n", W + "cr": "\n", W + "tab": "\t", W + "noBreakHyphen": "\u2011", W + "softHyphen": "\u00ad"}   # the two hyphens are not the plain one: they show as a difference
def word_code(part, styles):
    INLINE = style_id(styles, "verbatim char", "VerbatimChar")
    BLOCK = style_id(styles, "source code", "SourceCode")
    out = []
    for p in part.iter(W + "p"):
        ps = p.find(W + "pPr/" + W + "pStyle"); block = ps is not None and ps.get(W + "val") == BLOCK
        cur = "" if block else None   # the piece being collected
        for r in p.iter(W + "r"):
            rs = r.find(W + "rPr/" + W + "rStyle")
            if block or (rs is not None and rs.get(W + "val") == INLINE):
                cur = (cur or "") + "".join((c.text or "") if c.tag == W + "t" else MARKS.get(c.tag, "") for c in r)
            elif cur is not None: out.append((block, cur)); cur = None
        if cur is not None: out.append((block, cur))
    return out


def check_code(markdown, src, lines, root, notes, styles):
    flat = lambda s: re.sub(r"\s+", " ", s).strip()
    def normalized(block, text):
        return text.rstrip("\n") if block else text
    pieces = md_code(markdown)
    SPANS = [spans for block, spans in pieces]
    mc = [normalized(block, "".join(spans)) for block, spans in pieces]
    word = word_code(root, styles)
    if notes is not None: word.extend(word_code(notes, styles))
    wc = [normalized(block, text) for block, text in word]
    as_written = [flat(src), flat(re.sub(r"(?m)^[ \t>]+", "", src))]   # as it is; and without the marks of a quote at the line starts
    odd = sorted({n for n, spans in enumerate(SPANS, 1) for span in spans for q in filter(None, (flat(l) for l in span.split("\n")))
                  if not any(s in t for t in as_written for s in (q, q.replace("|", "\\|")))})   # in a table, "|" inside code is written "\|"
    def line_of(k):   # the line of the md piece k starts on (the pieces are in the order of the md; notes come last), or 0
        cur = hit = 0
        for spans in SPANS[:k + 1]:
            q = next(filter(None, (flat(l) for l in spans[0].split("\n"))), ""); hit = 0
            if not q: continue
            has = lambda j: any(s in flat(lines[j]) for s in (q, q.replace("|", "\\|")))
            j = next((j for j in range(cur, len(lines)) if has(j)), None)
            if j is None: j = next((j for j in range(cur) if has(j)), None)
            if j is not None: cur, hit = j, j + 1
        return hit
    k = next((k for k, (x, y) in enumerate(zip(mc, wc)) if x != y), None)
    if k is None and len(mc) != len(wc): k = min(len(mc), len(wc))
    def where(k):   # which character of piece k differs, and near which line of the md the piece is
        if k >= len(mc): return "the Word file has more pieces than the md"
        if k >= len(wc): return "the md has more pieces than the Word file%s" % at(line_of(k))
        c = next((i for i, (x, y) in enumerate(zip(mc[k], wc[k])) if x != y), min(len(mc[k]), len(wc[k])))
        return "the first difference is at character %d of the piece (%d characters in the md, %d in the Word file)%s" % (c + 1, len(mc[k]), len(wc[k]), at(line_of(k)))
    code_same = k is None and not odd
    details = ("%d pieces, all the same" % len(mc) if code_same else "DIFFERENT"
          + ("" if k is None else ": piece %d (the md has %d, the Word file %d): %s" % (k + 1, len(mc), len(wc), where(k)))
          + ("" if not odd else "; %d not found in the md as written: piece %s" % (len(odd), ", ".join(map(str, odd[:5])))))
    return code_same, "check 3 (code, every character): " + details


def result_file(path, checks):
    """Publish a complete, new sidecar. Never overwrite an existing destination."""
    directory = os.path.dirname(os.path.abspath(path))
    with tempfile.NamedTemporaryFile(mode="w", encoding="ascii", dir=directory) as f:
        json.dump({"version": 1, "checks": checks}, f, separators=(",", ":"))
        f.write("\n")
        f.flush()
        os.link(f.name, path)


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    try:
        if len(args) != 2 and not (len(args) == 4 and args[2] == "--result-json" and args[3]):
            raise NotCompared("usage: see the top of this file")
        md, dx = args[:2]
        if not all(os.path.isfile(path) for path in (md, dx)):
            raise NotCompared("no such file or not a plain file")
        src = read_md(md)
        root, notes, styles = read_word(dx)
        lines = src.split("\n")
        markdown = reading(md, "gfm")
        results = (check_plain(markdown, reading(dx, "docx"), lines),
                   check_order(lines, root, notes),
                   check_code(markdown, src, lines, root, notes, styles))
        checks = [ok for ok, _ in results]
        if len(args) == 4:
            result_file(args[3], checks)
        for _, message in results:
            print(message)
        return 0 if all(checks) else 1
    except NotCompared as e:
        reason = str(e)
    except (OSError, ValueError, KeyError, TypeError, IndexError, RecursionError) as e:   # its kind, and the system's words for it: never its own text, which may quote a path
        system = isinstance(e, OSError) and e.errno and os.strerror(e.errno)
        reason = "could not read the input or produce the comparison result (%s%s)" % (type(e).__name__, ": " + system if system else "")
    print("not compared: " + reason, file=sys.stderr)
    return 2


WHOLE = True
