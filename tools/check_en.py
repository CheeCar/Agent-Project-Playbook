#!/usr/bin/env python3
# Self-check of the kit, English set: compares the English set with the Chinese original line by line, and runs
# on the English set the checks of kit/GENERATOR_PROMPT.md Section 6 that a program can do. Run it after
# self_check.py (the Chinese set) and before build_kit.py. Read only: changes no file.
# Usage (from the top of the repository; first export LC_ALL=C.UTF-8 where the default encoding isn't UTF-8):
#   python3 -B tools/check_en.py src/zh src/en [--words <file>]
#     --words  the same optional word list as for self_check.py; keep it outside the repository.
# Personal items (item 4): give them at run time in the environment variable SELF_CHECK_PERSONAL,
# written "category=word|category=word". They are never written into any file. What the privacy check finds is
# not printed as it is: personal items by category, words of the word list by line number.
# In everything else it prints, error messages too, each word of the word list (reminders too) and each personal
# item of 3 characters or more becomes [private]. Both are read first: a line of the word list that is not a
# valid regular expression stops the run at the start, naming the line.
# Size limits apply to the Chinese set only (self_check.py); English sizes are printed as they are.
# Output: every "FIX" must be gone before exporting; each "LOOK" is for people to read once.
# What it can't check: whether an English sentence says the same as the Chinese one. That is for people to read.
import collections, io, os, re, sys, traceback

def read(p): return io.open(p, encoding="utf-8").read()
HIDE = []   # patterns of the word list (reminders too) and of the personal items; read below
def hide(s):   # in what is printed, every match of HIDE becomes [private]
    s = str(s); cut = []
    for rx in HIDE: cut += [m.span() for m in rx.finditer(s) if m.end() > m.start()]
    out, pos = [], 0
    for a, b in sorted(cut):
        if b <= pos: continue
        if a >= pos: out += [s[pos:a], "[private]"]
        pos = b
    return "".join(out) + s[pos:]
_print = print
def print(*a, **k): _print(*(hide(x) for x in a), **k)
sys.excepthook = lambda t, v, tb: sys.stderr.write(hide("".join(traceback.format_exception(t, v, tb))))
ARGS = sys.argv[1:]; words_file = None
if "--words" in ARGS:
    k = ARGS.index("--words"); words_file = ARGS[k + 1]; del ARGS[k:k + 2]
if len(ARGS) != 2: sys.exit("usage: see the top of this file")
ZH, EN = ARGS[0].rstrip("/") + "/", ARGS[1].rstrip("/") + "/"
def die(msg): sys.exit(hide("stopped: " + msg))
WORDS = []   # (label, pattern, reminder or not); read first, so that a bad line stops the run here
if words_file:
    for k, l in enumerate(read(words_file).split("\n"), 1):
        l = l.strip()
        if not l or l.startswith("#"): continue
        warn = l.startswith("提醒 "); w = l[3:] if warn else l
        try: rx = re.compile(w[3:]) if w.startswith("re:") else re.compile(re.escape(w), re.I)
        except re.error: die("word list line %d is not a valid regular expression" % k)
        WORDS.append(("word list line %d" % k, rx, warn)); HIDE.append(rx)
personal = os.environ.get("SELF_CHECK_PERSONAL", "")
PERSONAL = []   # (category, pattern, loose or not); no pattern: shorter than 3 characters, not checked
for part in personal.split("|"):
    if "=" not in part: continue
    cat, word = part.split("=", 1); word = word.strip()
    if len(word) < 3: PERSONAL.append((cat, None, False)); continue
    core = re.sub(r"[\s._-]+", "", word)
    loose = len(core) >= 6   # short words only exactly: the loose form of a short word matches ordinary text
    pats = [re.escape(word)] + ([r"[\s._-]*".join(re.escape(c) for c in core)] if loose else [])
    rx = re.compile("|".join(pats), re.I); PERSONAL.append((cat, rx, loose)); HIDE.append(rx)

def tree(base):
    out = {}
    for d, _, fs in os.walk(base):
        for f in fs:
            p = os.path.join(d, f); out[os.path.relpath(p, base).replace(os.sep, "/")] = p
    return out
FZ, FE = tree(ZH), tree(EN)
TZ = {r: read(p) for r, p in sorted(FZ.items()) if r.endswith(".md")}
TE = {r: read(p) for r, p in sorted(FE.items()) if r.endswith(".md")}
BOTH = [r for r in TE if r in TZ]
COUNT = collections.OrderedDict(); CUR = [None]

def item(n, title): CUR[0] = n; COUNT[n] = [0, 0]; print("\nItem %s: %s" % (n, title))
def bad(msg): COUNT[CUR[0]][0] += 1; print("  FIX: " + msg)
def look(msg): COUNT[CUR[0]][1] += 1; print("  LOOK: " + msg)
def say(msg): print("  " + msg)

def code_flags(t):
    """For each line: True when it is inside a fenced code block (fence lines count as code)."""
    out = []; code = False
    for l in t.split("\n"):
        if l.lstrip().startswith("```"): out.append(True); code = not code; continue
        out.append(code)
    return out

def heads(t):
    """{section number: (heading line, line after the section)}; '## N.' and '### N.N'; Section 0 without a heading is the top."""
    lines = t.split("\n"); marks = []
    for i, l in enumerate(lines):
        m = re.match(r"^(##|###) (\d+(?:\.\d+)?)[. ]", l)
        if m: marks.append((i, len(m.group(1)), m.group(2)))
    out = {}
    for j, (i, lv, n) in enumerate(marks):
        end = len(lines)
        for i2, lv2, _ in marks[j + 1:]:
            if lv2 <= lv: end = i2; break
        out[n] = (i, end)
    if "0" not in out: out["0"] = (0, marks[0][0] if marks else len(lines))
    return out, lines
HEADS = {r: heads(t) for r, t in TE.items()}

def items_in(rel, sec):
    """How many numbered items the section itself has (not counting its subsections); without numbers, the '- ' items."""
    h, lines = HEADS[rel]; a, b = h[sec]
    for n, (i, _) in h.items():
        if n.startswith(sec + ".") and a < i < b: b = min(b, i)
    nums = [int(m.group(1)) for l in lines[a + 1:b] for m in [re.match(r"^(\d+)\. ", l)] if m]
    return max(nums) if nums else sum(1 for l in lines[a + 1:b] if l.startswith("- "))

def resolve(name, src=None):
    name = name.strip("`")
    if name in ("HANDOFF", "HANDOFF.md"): return ["existing/HANDOFF.md", "new/HANDOFF.md"]
    here = os.path.dirname(src) + "/" if src and "/" in src else ""
    for c in (name, "template/" + name, "template/dev-docs/" + name, here + name):
        if c in TE: return [c]
    return []

def phase_file(k): return [r for r in TE if r.startswith("phases/0%s_" % k)]

# ---------- the command catalog (template WORKFLOW.md Section 2): zh and en rows in the same order ----------
def catalog(t, head):
    s = t[t.index(head):]; s = s[:s.index("\n## ", 1)]
    return [l.split(" | ")[0].lstrip("| ").strip() for l in s.split("\n") if l.startswith("| ") and not l.startswith("|---")][1:]
cz = catalog(TZ["template/dev-docs/WORKFLOW.md"], "## 2. "); ce = catalog(TE["template/dev-docs/WORKFLOW.md"], "## 2. ")
CMD = []   # (zh word, [en words that count]); the first en word is the full one, then the short form if there is one
for zh, en in zip(cz, ce):
    if zh.startswith("临时："): CMD.append(("临时：", ["temp:"])); continue
    for z, e in zip(zh.split(" / "), en.split(" / ")):
        ab = re.match(r"^(.+?) \((\w+)\)$", e)
        CMD.append((z.strip(), [ab.group(1), ab.group(2)] if ab else [e.strip()]))
CMD_ZH = dict(CMD)

# ---------- item 1, 6 ----------
item("1, 6", "files one to one with the Chinese set; file names")
for f in sorted(set(FZ) - set(FE)): bad("in zh, not in en: %s" % f)
for f in sorted(set(FE) - set(FZ)): bad("in en, not in zh: %s" % f)
low = collections.defaultdict(list)
for f in sorted(FE):
    if not f.endswith(".md"): bad("not an md file: %s" % f)
    for part in f.split("/"):
        stem = part[:-3] if part.endswith(".md") else part
        if not re.fullmatch(r"[A-Za-z0-9_-]+", stem): bad("file name not allowed (only letters, digits, _, and -): %s" % f); break
    low[f.lower()].append(f)
for k, v in low.items():
    if len(v) > 1: bad("names differ only in case: %s" % ", ".join(v))
say("%d files in en, %d in zh; %d folders" % (len(FE), len(FZ), len({os.path.dirname(f) for f in FE if "/" in f})))

# ---------- item 2: shape, line by line ----------
def cells(l): return re.sub(r"`[^`]*`", "", l.replace("\\|", "")).count("|")
def kinds(t):
    out = []; code = False
    for l in t.split("\n"):
        if l.lstrip().startswith("```"): out.append(("fence",)); code = not code; continue
        if code: out.append(("code",)); continue
        if not l.strip(): out.append(("blank",)); continue
        m = re.match(r"^(#{1,6}) ", l)
        if m:
            n = re.match(r"(\d+(?:\.\d+)*)[. ]", l[len(m.group(0)):])
            out.append(("heading", len(m.group(1)), n.group(1) if n else "")); continue
        if l.startswith(">"):
            r = l[1:].strip(); m = re.match(r"^(\d+)\. ", r)
            out.append(("quote", m.group(1) if m else ("-" if r.startswith("- ") else ""))); continue
        m = re.match(r"^(\s*)(\d+)\. ", l)
        if m: out.append(("numbered", len(m.group(1)), int(m.group(2)))); continue
        m = re.match(r"^(\s*)[-*] ", l)
        if m: out.append(("bullet", len(m.group(1)))); continue
        if l.startswith("|"): out.append(("table", cells(l))); continue
        if l.strip() == "---": out.append(("rule",)); continue
        out.append(("text",))
    return out

item("2", "Chinese and English: same headings, numbered items, table rows, line by line")
SHAPE = []
for r in BOTH:
    a, b = TZ[r].split("\n"), TE[r].split("\n"); ka, kb = kinds(TZ[r]), kinds(TE[r])
    if len(a) != len(b): bad("%s: %d lines in zh, %d in en" % (r, len(a), len(b)))
    diffs = [(i + 1, x, y) for i, (x, y) in enumerate(zip(ka, kb)) if x != y]
    for i, x, y in diffs[:8]: bad("%s line %d: zh %s, en %s" % (r, i, x, y))
    if len(diffs) > 8: bad("%s: %d more lines differ" % (r, len(diffs) - 8))
    c = lambda ks, k: sum(1 for x in ks if x[0] == k)
    SHAPE.append((r,) + tuple(c(ks, k) for k in ("heading", "numbered", "table", "bullet") for ks in (ka, kb)) + ("same" if not diffs and len(a) == len(b) else "DIFFERENT",))
say("%-46s %9s %9s %9s %9s" % ("file (zh / en)", "headings", "numbered", "table", "bullets"))
for s in SHAPE: say("%-46s %4d/%-4d %4d/%-4d %4d/%-4d %4d/%-4d %s" % s)

# ---------- item 2b: placeholders and fixed marks, line by line ----------
item("2b", "placeholders and fixed marks: same number on every line; one Chinese placeholder to one English one")
def placeholders(line, in_code):
    if in_code: return re.findall(r"<[^<>\n]{1,80}>", line)
    return re.findall(r"`(<[^<>`\n]{1,80}>)`", line)
single = collections.defaultdict(collections.Counter); multi = []
for r in BOTH:
    a, b = TZ[r].split("\n"), TE[r].split("\n"); ca, cb = code_flags(TZ[r]), code_flags(TE[r])
    for i, (x, y) in enumerate(zip(a, b), 1):
        pa, pb = placeholders(x, ca[i - 1]), placeholders(y, cb[i - 1])
        if len(pa) != len(pb): bad("%s line %d: %d placeholders in zh, %d in en" % (r, i, len(pa), len(pb))); continue
        if len(pa) == 1: single[pa[0]][pb[0]] += 1
        elif pa: multi.append((r, i, pa, pb))
        if not cb[i - 1]:
            bare = re.sub(r"`[^`\n]*`", "", y)
            for m in re.finditer(r"<[^<>\n]{1,80}>", bare): bad("%s line %d: placeholder %s not in backticks (angle brackets vanish on web pages and in Word)" % (r, i, m.group(0)))
pairs = collections.defaultdict(collections.Counter)
for z, c in single.items(): pairs[z].update(c)
for r, i, pa, pb in multi:
    left = list(pb)
    for z in pa:
        known = [e for e in pairs.get(z, {}) if e in left]
        e = known[0] if known else left[0]
        left.remove(e); pairs[z][e] += 1
rev = collections.defaultdict(set)
for z, c in pairs.items():
    for e in c: rev[e].add(z)
    if len(c) > 1: bad("one Chinese placeholder, several English ones: %s -> %s" % (z, ", ".join("%s (%d)" % kv for kv in c.items())))
for e, zs in rev.items():
    if len(zs) > 1: look("one English placeholder for several Chinese ones: %s <- %s" % (e, ", ".join(sorted(zs))))
say("placeholders: %d Chinese, %d English, %d uses" % (len(pairs), len(rev), sum(sum(c.values()) for c in pairs.values())))
MARKS = [("〔今天的数〕", "[today's number]"), ("> 填写说明：", "> Fill-in note:"), ("填写说明", "fill-in note"),
         ("（备选：", "(optional:"), (("【Phase", "〔Phase"), "[Phase"), ("可以发 Phase", "ready for Phase"), ("【必读】", "[must-read]"),
         ("〔套件：", "[Kit:"), ("〔一部分：", "[Partly:"), ("【更新套件】", "[Kit update]")]
mark_n = collections.Counter()
for r in BOTH:
    for i, (x, y) in enumerate(zip(TZ[r].split("\n"), TE[r].split("\n")), 1):
        for z, e in MARKS:
            nz, ne = sum(x.count(k) for k in ((z,) if isinstance(z, str) else z)), y.lower().count(e.lower())
            mark_n[z] += nz
            if nz != ne: bad("%s line %d: %s %d times in zh, %s %d times in en" % (r, i, z, nz, e, ne))
say("fixed marks: " + "; ".join("%s = %s (%d)" % (z if isinstance(z, str) else " ".join(z), e, mark_n[z]) for z, e in MARKS))

# ---------- item 2c: numbers, code, bold, and links, line by line ----------
item("2c", "code spans (those without Chinese unchanged), numbers, bold parts, and links: the same on every line")
HAN = re.compile(r"[\u3400-\u9fff]")
def parts(line, in_code):
    if in_code: return [], collections.Counter(), 0, 0
    spans = re.findall(r"`([^`\n]+)`", line)
    nums = re.findall(r"(?<![\w.])\d+(?:[.,]\d+)*", re.sub(r"`[^`\n]+`", "", line))
    return collections.Counter(spans), collections.Counter(nums), line.count("**") // 2, len(re.findall(r"\]\(", line))
n_lines = 0
for r in BOTH:
    a, b = TZ[r].split("\n"), TE[r].split("\n"); ca, cb = code_flags(TZ[r]), code_flags(TE[r])
    for i, (x, y) in enumerate(zip(a, b), 1):
        sz, nz, bz, lz = parts(x, ca[i - 1]); se, ne, be, le = parts(y, cb[i - 1]); n_lines += 1
        lost = collections.Counter(s for s in sz if not HAN.search(s)) - collections.Counter(se)
        if len(sz) != len(se): bad("%s line %d: %d code spans in zh, %d in en" % (r, i, len(sz), len(se)))
        elif lost: bad("%s line %d: code spans of the Chinese line missing in English: %s" % (r, i, sorted(lost.elements())))
        if nz != ne: look("%s line %d: numbers differ: zh only %s; en only %s" % (r, i, sorted((nz - ne).elements()), sorted((ne - nz).elements())))
        if bz != be: look("%s line %d: bold parts: %d in zh, %d in en" % (r, i, bz, be))
        if lz != le: bad("%s line %d: links: %d in zh, %d in en" % (r, i, lz, le))
say("lines compared: %d" % n_lines)

# ---------- item 2d: commands one to one; no Chinese characters ----------
item("2d", "commands one to one; no Chinese characters in the English set")
if len(cz) != len(ce): bad("command catalog: %d rows in zh, %d in en" % (len(cz), len(ce)))
for k, (z, e) in enumerate(zip(cz, ce)):
    if len(z.split(" / ")) != len(e.split(" / ")): bad("command catalog row %d: zh %s / en %s don't have the same number of words" % (k + 1, z, e))
say("command catalog: %d rows in zh, %d in en" % (len(cz), len(ce)))
QZ = re.compile(r"「([^」\n]+)」|“([^”\n]+)”")
used = collections.Counter(); used_en = collections.Counter()
for r in BOTH:
    a, b = TZ[r].split("\n"), TE[r].split("\n"); ca = code_flags(TZ[r])
    for i, (x, y) in enumerate(zip(a, b), 1):
        yl = y.lower()
        for m in QZ.finditer(x):
            w = (m.group(1) or m.group(2)).strip()
            if w not in CMD_ZH: continue
            used[w] += 1
            hit = [e for e in CMD_ZH[w] if ('"%s"' % e.lower()) in yl or ('"%s' % e.lower() in yl and e.endswith(":"))]
            if hit: used_en[w] += 1
            else: bad("%s line %d: zh has the command %s, en line has none of %s in quotes" % (r, i, w, " / ".join(CMD_ZH[w])))
say("commands quoted in the text: " + "; ".join("%s %d/%d" % (w, used_en[w], n) for w, n in used.most_common()))
for r in BOTH:
    ca = code_flags(TZ[r])
    for i, (x, y) in enumerate(zip(TZ[r].split("\n"), TE[r].split("\n")), 1):
        if ca[i - 1]: continue
        nq, ne = len(QZ.findall(x)), re.sub(r"`[^`\n]*`", "", y).count('"') // 2
        if nq != ne: look("%s line %d: %d quoted parts in zh, %d in en" % (r, i, nq, ne))
CJK = re.compile(r"[⺀-⿿　-〿぀-ヿ㄀-ㄯ㐀-䶿一-鿿豈-﫿︰-﹏＀-￯]+")
KEEP = {"kit/GENERATOR_PROMPT.md": ["简体中文"]}   # a language named in its own form (README language switch lines)
kept = collections.Counter(); other = collections.Counter()
for r, t in TE.items():
    for i, l in enumerate(t.split("\n"), 1):
        for k in KEEP.get(r, []):
            if k in l: kept[(r, k)] += l.count(k); l = l.replace(k, "")
        for m in CJK.finditer(l): bad("%s line %d: Chinese characters or punctuation left: %s" % (r, i, m.group(0)))
        for ch in l:
            if ord(ch) > 126 and not CJK.match(ch): other[ch] += 1
for (r, k), n in kept.items(): say("kept on purpose, to show the owner: %s in %s, %d times" % (k, r, n))
curly = sum(other[c] for c in "“”‘’")
if curly: look("curly quotes in en: %d (the English set uses straight quotes)" % curly)
say("other non-ASCII characters in en: " + (", ".join("%s U+%04X x%d" % (c, ord(c), n) for c, n in other.most_common()) or "none"))

# ---------- item 4: words that must not be there; personal items ----------
item("4", "privacy scan: words that must not be there, personal items (the lessons too)")
errw, warnw = [], []
for w in ("/Users/", "/home/", "C:\\Users"): errw.append((w, re.compile(re.escape(w), re.I)))
errw.append(("anything shaped like an email address", re.compile(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}")))
for w, rx, warn in WORDS: (warnw if warn else errw).append((w, rx))   # read at the start
if not words_file: look("no word list given (--words): only the fixed words and email addresses were checked")
hits = collections.Counter(); lesson_hits = collections.Counter(); warn_hits = collections.Counter()
for rel, t in TE.items():
    for i, line in enumerate(t.split("\n"), 1):
        for w, rx in errw:
            for m in rx.finditer(line):
                hits[w] += 1
                bad("%s line %d: %s" % (rel, i, w))
        for w, rx in warnw:
            for m in rx.finditer(line): warn_hits[w] += 1; look("%s line %d: reminder, %s" % (rel, i, w))
say("%d words and patterns: %d hits (the lessons count too); reminder words: %d hits" % (len(errw), sum(hits.values()), sum(warn_hits.values())))
if not personal: look("no personal items given (SELF_CHECK_PERSONAL): this half was not checked")
else:
    for cat, rx, loose in PERSONAL:   # read at the start
        if rx is None: look("%s shorter than 3 characters, not checked" % cat); continue
        n = sum(len(rx.findall(t)) for t in TE.values())
        if n: bad("%s: %d times (the word is not printed)" % (cat, n))
        else: say("%s: 0 (%s)" % (cat, "also without spaces, dots, underscores, and hyphens, any case" if loose else "exactly, any case"))

# ---------- item 7: pointers, the same as in the Chinese line, and they exist ----------
item("7", "pointers: each English line points where the Chinese line does, and the place exists")
FN = r"`([A-Za-z0-9_./-]+\.md|HANDOFF)`"
ZF = re.compile(FN + r"(?:（[^）]*）)?\s*(?:的)?\s*(?:第 (\d+)((?:、\d+)*)(?: 到 (\d+))? 节(?:第 (\d+) 条)?|(\d+\.\d+)(?: 到 (\d+\.\d+))?(?: ?第 (\d+) 条)?)")
EF = re.compile(FN + r"(?: \([^)]*\))?\s*(?:Sections? (\d+)((?:, \d+(?!\d|\.\d))*(?:,? and \d+(?!\d|\.\d))?)(?: to (\d+))?(?: item (\d+))?|(\d+\.\d+)(?: to (\d+\.\d+))?(?: item (\d+))?)")
EF2 = re.compile(r"Sections? (\d+)((?:, \d+(?!\d|\.\d))*(?:,? and \d+(?!\d|\.\d))?)(?: to (\d+))?(?: item (\d+))? (?:of|in) (?:the )?" + FN)
ZP, EP = re.compile(r"Phase (\d) 第 (\d+) 节(?:第 (\d+) 条)?"), re.compile(r"Phase (\d) Section (\d+)(?: item (\d+))?")
ZS, ES = re.compile(r"(?:开工|Phase 0 ?)第 (\d+) 步"), re.compile(r"(?:[Kk]ickoff|Phase 0) step (\d+)")
ANY = re.compile(r"`([A-Za-z0-9_./<>-]+\.(?:md|txt|json|py|sh|ics|docx|zip|csv))`")
def expand(first, more, to, nth):
    secs = [first] + re.findall(r"\d+", more or "")
    if to: secs = [str(x) for x in range(int(first), int(to) + 1)]
    return [(s, nth if s == secs[-1] else None) for s in secs]
def ptrs(line, zh):
    out = []
    for m in (ZF if zh else EF).finditer(line):
        if m.group(2): out += [("file", m.group(1), s, n) for s, n in expand(m.group(2), m.group(3), m.group(4), m.group(5))]
        else: out += [("file", m.group(1), s, m.group(8) if s == ([m.group(6)] + [x for x in [m.group(7)] if x])[-1] else None) for s in [m.group(6)] + [x for x in [m.group(7)] if x]]
    if not zh:
        for m in EF2.finditer(line): out += [("file", m.group(5), s, n) for s, n in expand(m.group(1), m.group(2), m.group(3), m.group(4))]
    for m in (ZP if zh else EP).finditer(line): out.append(("phase", m.group(1), m.group(2), m.group(3)))
    for m in (ZS if zh else ES).finditer(line): out.append(("step", "HANDOFF", "6." + m.group(1), None))
    out += [("name", m.group(1), None, None) for m in ANY.finditer(line)]
    return collections.Counter(out)
n_ok = n_par = 0; unknown = collections.defaultdict(set)
for r in BOTH:
    for i, (x, y) in enumerate(zip(TZ[r].split("\n"), TE[r].split("\n")), 1):
        pz, pe = ptrs(x, True), ptrs(y, False)
        if pz != pe:
            bad("%s line %d: pointers differ: zh %s; en %s" % (r, i, sorted((pz - pe).elements()), sorted((pe - pz).elements())))
        n_par += sum(pz.values())
        for kind, name, sec, nth in pe.elements():
            if kind == "name":
                if "<" not in name and not resolve(name, r): unknown[name].add(r)
                continue
            tg = phase_file(name) if kind == "phase" else resolve(name, r)
            if not tg: (unknown[name].add(r) if kind == "file" else bad("%s line %d: no file for Phase %s" % (r, i, name))); continue
            for t in tg:
                h = HEADS[t][0]
                if sec not in h: bad("%s line %d: %s has no %s" % (r, i, t, sec)); continue
                if nth and items_in(t, sec) < int(nth): bad("%s line %d: %s %s has no item %s (only %d)" % (r, i, t, sec, nth, items_in(t, sec))); continue
                n_ok += 1
say("pointers compared with the Chinese lines: %d; places checked in en: %d" % (n_par, n_ok))
for name in sorted(unknown): look("file name not in the kit (made when the kit is used, or a wrong pointer?): %s <- %s" % (name, ", ".join(sorted(unknown[name]))[:100]))

# ---------- item 9: today's numbers ----------
item("9", "today's numbers: each \"[today's number]\" matches the table in MAINTENANCE.md Section 4")
mt = TE["template/dev-docs/MAINTENANCE.md"]
rows = re.findall(r"^\| `(\w+)` \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|$", mt, re.M)
nums = {}
for key, what, now, tool, where in rows:
    mm = re.match(r"([\d,]+) ?(\S)", now.strip())
    if mm: nums.setdefault(mm.group(1).replace(",", "") + mm.group(2).lower(), []).append(key)
for rel, t in TE.items():
    for i, line in enumerate(t.split("\n"), 1):
        for m in re.finditer(r"([\d,]+) ?([A-Za-z%]{0,8}) \[today's number\]", line):
            n = m.group(1).replace(",", "") + m.group(2)[:1].lower()
            if n in nums: say("%s line %d: %s %s -> %s" % (rel, i, m.group(1), m.group(2), ", ".join(nums[n])))
            else: bad("%s line %d: %s %s [today's number] is not in the table" % (rel, i, m.group(1), m.group(2)))
for key, what, now, tool, where in rows:
    for f, s in re.findall(r"`([^`]+\.md)`(?: Section (\d+))?", where) or [("dev-docs/MAINTENANCE.md", x) for x in re.findall(r"Section (\d+)", where)]:
        tg = resolve(f)
        if not tg: bad("table row %s, \"Used in\": no file %s" % (key, f)); continue
        if s and s not in HEADS[tg[0]][0]: bad("table row %s, \"Used in\": %s has no Section %s" % (key, f, s)); continue
        body = TE[tg[0]]
        if s: h, lines = HEADS[tg[0]]; a, b = h[s]; body = "\n".join(lines[a:b])
        n = re.match(r"([\d,]+)", now.strip()); n = n.group(1) if n else "@@"
        if key not in body and "MAINTENANCE.md` Section 4" not in body and "Section 4" not in body and n not in body:
            look("table row %s (%s) says it is used in %s%s; no key, number, or pointer to Section 4 there" % (key, what.strip(), f, " Section %s" % s if s else ""))
say("table rows: %d" % len(rows))

# ---------- item 12: optional sections and the switch table ----------
item("12", "each optional section has one row in the switch table")
opts = []
for rel, t in TE.items():
    for l in t.split("\n"):
        m = re.match(r"^(##|###) (\d+(?:\.\d+)?)[. ] ?(.*\(optional: .*\))", l)
        if m: opts.append((rel, m.group(2), m.group(3)))
sw = mt[mt.index("### 1.2"):mt.index("## 2. ")]
sw_rows = [l for l in sw.split("\n") if l.startswith("| ") and not l.startswith("| Switch") and not l.startswith("|---")]
point = collections.defaultdict(list); plain = []
for l in sw_rows:
    first = l.split(" | ")[0].lstrip("| ")
    refs = [(resolve(f)[0] if resolve(f) else f, s or s2) for f, s, s2 in re.findall(r"`([^`]+\.md)` ?(?:Section (\d+)|(\d+\.\d+))", first)]
    refs += [("template/dev-docs/MAINTENANCE.md", s) for s in re.findall(r"\(Section (\d+)\)", first)]
    for x in refs: point[x].append(first.split(" (")[0])
    if not refs: plain.append(first)
for rel, s, title in opts:
    k = point.get((rel, s), [])
    if len(k) != 1: bad("optional %s %s \"%s\" has %d rows in the switch table" % (rel, s, title[:30], len(k)))
optset = {(r, s) for r, s, _ in opts}
for (rel, s), names in point.items():
    if (rel, s) not in optset: look("switch table row points to a section that is not optional: %s -> %s %s" % (", ".join(names), rel, s))
for p in plain: look("switch table row points to no section: %s" % p)
say("optional sections %d; switch table rows %d" % (len(opts), len(sw_rows)))

# ---------- item 1, 12: the two HANDOFF files ----------
item("1, 12", "the common sections of the two HANDOFF files are identical; nothing in the template for users to delete")
def split(s):
    head, rest = s.split("\n---\n", 1)
    m5 = re.search(r"^## 5\..*?(?=^## 6\.)", rest, re.S | re.M)
    return head, rest[:m5.start()], rest[m5.end():]
eh, eb, ea = split(TE["existing/HANDOFF.md"]); nh, nb, na = split(TE["new/HANDOFF.md"])
if eb != nb: bad("the common part before Section 5 differs")
if ea != na: bad("the common part from Section 6 on differs")
say("common part: Sections 1 to 4 %s; Section 6 on %s" % ("identical" if eb == nb else "DIFFERENT", "identical" if ea == na else "DIFFERENT"))
LEFT = re.compile(r"(once set up|set up from the template|not needed|is off|turned off).{0,30}\b(delete|remove)|\bsample\b|\(example\)|\bXXX\b|\bTODO\b(?!\.md)|\bTBD\b|to be filled", re.I)
for rel, t in TE.items():
    if not rel.startswith("template/"): continue
    for i, l in enumerate(t.split("\n"), 1):
        if l.lstrip().startswith("> Fill-in note:"): continue
        if LEFT.search(l): look("%s line %d (not a fill-in note; looks like something users must delete): %s" % (rel, i, l.strip()[:80]))

# ---------- item 10: equality and respect (listed for people to look at) ----------
item("10", "equality and respect: words that may be a problem (listed, for people to look at)")
EQ = re.compile(r"\bflags?\b|\b(he|she|him|her|his|hers|himself|herself)\b|\b(man|men|woman|women|guys|gentlemen|ladies|manpower|mankind)\b|"
                r"\b(master|slave|blacklist|whitelist|sanity|dummy|crazy|lame|cripple|handicapped)\b|native speaker|normal (people|users)|"
                r"\bforeign(ers?)?\b|\b(western|eastern|oriental)\b|\b(China|America|American|USA|Japan|Korea|Europe|Taiwan|Hong Kong|Russia|India)\b|"
                r"third world|developing countr|\bpoor\b|\brich\b", re.I)
for rel, t in TE.items():
    for i, l in enumerate(t.split("\n"), 1):
        for m in EQ.finditer(l): look("%s line %d \"%s\": %s" % (rel, i, m.group(0), l[max(0, m.start() - 30):m.end() + 30].strip()))

# ---------- item 11: practice record; nothing marked "not tried" ----------
item("11", "practice record: the same status on every row as in Chinese; nothing in the body marked \"not tried\"")
ST = {"做过": "done", "一部分": "partly", "还没": "not yet", "": ""}
RZ = re.compile(r"^\| (\d+) \| (.+?) \| (.*?) \| ([^|]*) \|$"); RE_ = RZ; NUM = re.compile(r"^\| \d+ \|"); nz = ne = 0
kz = collections.Counter(); ke = collections.Counter()
for i, (x, y) in enumerate(zip(TZ["owner/PRACTICE_RECORD.md"].split("\n"), TE["owner/PRACTICE_RECORD.md"].split("\n")), 1):
    nz += bool(NUM.match(x)); ne += bool(NUM.match(y))
    mz, me = RZ.match(x), RE_.match(y)
    if bool(mz) != bool(me): bad("practice record line %d: a row in one language only" % i); continue
    if not mz: continue
    sz, se = mz.group(4).strip(), me.group(4).strip()
    kz[sz or "empty"] += 1; ke[se or "empty"] += 1
    if mz.group(1) != me.group(1) or ST.get(sz) != se: bad("practice record line %d: zh %s %s, en %s %s" % (i, mz.group(1), sz, me.group(1), se))
if nz != sum(kz.values()) or ne != sum(ke.values()): bad("practice record: numbered rows zh %d, en %d; read in the table's format zh %d, en %d" % (nz, ne, sum(kz.values()), sum(ke.values())))
say("rows: zh %s; en %s" % (", ".join("%s %d" % kv for kv in kz.items()), ", ".join("%s %d" % kv for kv in ke.items())))
NOT = re.compile(r"\bnot tried\b|never tried|not verified|unverified|haven't tried|never done", re.I)
for rel, t in TE.items():
    if rel == "owner/PRACTICE_RECORD.md": continue
    for i, l in enumerate(t.split("\n"), 1):
        m = NOT.search(l)
        if m: look("%s line %d has \"%s\": %s" % (rel, i, m.group(0), l.strip()[:70]))

# ---------- item 8: sizes (reported as they are) ----------
item("8", "sizes of the English files (limits apply to the Chinese set only)")
tz = te = 0
for r in BOTH:
    nz, ne = len(TZ[r].encode("utf-8")), len(TE[r].encode("utf-8")); tz += nz; te += ne
    say("%-46s zh %6d  en %6d" % (r, nz, ne))
say("total: zh %d bytes, en %d bytes" % (tz, te))

print("\nTotal")
for n, (b, w) in COUNT.items(): print("  item %s: FIX %d, LOOK %d" % (n, b, w))
sys.exit(1 if any(b for b, _ in COUNT.values()) else 0)
