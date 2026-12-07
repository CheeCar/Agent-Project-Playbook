#!/usr/bin/env python3
# Self-check of the kit, Chinese set: the checks of kit/GENERATOR_PROMPT.md Section 6 that a program can do.
# Read only: changes no file. Run it before every export; then check_en.py for the English set, then build_kit.py.
# Usage (from the top of the repository; first export LC_ALL=C.UTF-8 where the default encoding isn't UTF-8):
#   python3 -B tools/self_check.py src/zh MANIFEST.md [--words <file>]
#     --words  optional list of words that must not appear (for example the name and words of the project the
#              lessons came from): one per line; "re:" starts a regular expression; lines starting with "#" are
#              skipped; lines starting with "提醒 " are reminders only. Keep this file outside the repository.
# Personal items (item 4): give them at run time in the environment variable SELF_CHECK_PERSONAL, written
# "category=word|category=word" (user names, the account email, device names). They are never written into any
# file. What the privacy check finds is not printed as it is: personal items by category, words of the word list
# by line number.
# In everything else it prints, error messages too, each word of the word list (reminders too) and each personal
# item of 3 characters or more becomes [private]. Both are read first: a line of the word list that is not a
# valid regular expression stops the run at the start, naming the line.
# Output: every "FIX" must be gone before exporting; each "LOOK" is for people to read once.
# Items 2 and 3 (Chinese and English; md and Word) are checked by check_en.py and build_kit.py.
# What it can't check: two places saying the same thing in different words; whether a sentence reads well.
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
args = sys.argv[1:]; words_file = None
if "--words" in args:
    k = args.index("--words"); words_file = args[k + 1]; del args[k:k + 2]
if len(args) != 2: sys.exit("usage: see the top of this file")
ZH, MANIFEST = args[0].rstrip("/") + "/", args[1]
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
FILES = {}
for d, _, fs in os.walk(ZH):
    for f in fs:
        p = os.path.join(d, f); FILES[os.path.relpath(p, ZH).replace(os.sep, "/")] = p
TEXT = {r: read(p) for r, p in sorted(FILES.items()) if r.endswith(".md")}
COUNT = collections.OrderedDict(); CUR = [None]

def item(n, title): CUR[0] = n; COUNT[n] = [0, 0]; print("\nItem %s: %s" % (n, title))
def bad(msg): COUNT[CUR[0]][0] += 1; print("  FIX: " + msg)
def look(msg): COUNT[CUR[0]][1] += 1; print("  LOOK: " + msg)
def say(msg): print("  " + msg)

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
HEADS = {r: heads(t) for r, t in TEXT.items()}

def items_in(rel, sec):
    """How many numbered items the section itself has (not counting its subsections); without numbers, the '- ' items."""
    h, lines = HEADS[rel]; a, b = h[sec]
    for n, (i, _) in h.items():
        if n.startswith(sec + ".") and a < i < b: b = min(b, i)
    nums = [int(m.group(1)) for l in lines[a + 1:b] for m in [re.match(r"^(\d+)\. ", l)] if m]
    return max(nums) if nums else sum(1 for l in lines[a + 1:b] if l.startswith("- "))

def resolve(name, src=None):
    """A file name is looked for as a path in the package, as a path in the template, and beside the file naming it."""
    name = name.strip("`")
    if name in ("HANDOFF", "HANDOFF.md"): return ["existing/HANDOFF.md", "new/HANDOFF.md"]
    here = os.path.dirname(src) + "/" if src and "/" in src else ""
    for c in (name, "template/" + name, "template/dev-docs/" + name, here + name):
        if c in TEXT: return [c]
    return []

def phase_file(k): return [r for r in TEXT if r.startswith("phases/0%s_" % k)]

def split_handoff(s):
    """The two HANDOFF files: own top (down to the first ---), common part, own Section 5, common part."""
    head, rest = s.split("\n---\n", 1)
    m5 = re.search(r"^## 5\..*?(?=^## 6\.)", rest, re.S | re.M)
    return head, rest[:m5.start()], rest[m5.end():]

# ---------- item 1 ----------
item("1", "the files match the manifest; the common sections of the two HANDOFF files are identical")
rows = []
for l in read(MANIFEST).split("\n"):
    m = re.match(r"^\| `([^`]+)` \| (.+?) \| (yes|no) \| (yes|no) \| (yes|no) \|$", l)
    if m: rows.append((m.group(1), m.group(3), m.group(4)))
listed = {r for r, _, _ in rows if r != "LICENSE"}
for f in sorted(set(FILES) - listed): bad("in the sources, not in the manifest: %s" % f)
for f in sorted(listed - set(FILES)): bad("in the manifest, not in the sources: %s" % f)
for f in sorted(FILES):
    if not f.endswith(".md"): bad("not an md file: %s" % f)
differ = ["%s (existing: %s; new: %s)" % (r, a, b) for r, a, b in rows if a != b]
say("%d files; the manifest has %d rows; the two packages differ in: %s" % (len(FILES), len(rows), "; ".join(differ) or "nothing"))
ex, nw = TEXT.get("existing/HANDOFF.md"), TEXT.get("new/HANDOFF.md")
if ex and nw:
    eh, eb, ea = split_handoff(ex); nh, nb, na = split_handoff(nw)
    if eb != nb: bad("the two HANDOFF files: the common part before Section 5 differs")
    if ea != na: bad("the two HANDOFF files: the common part from Section 6 on differs")
    say("common part: Sections 1 to 4 %s; Section 6 on %s" % ("identical" if eb == nb else "DIFFERENT", "identical" if ea == na else "DIFFERENT"))

# ---------- item 4 ----------
item("4", "privacy scan: words that must not be there, personal items (the lessons too)")
errw, warnw = [], []
for w in ("/Users/", "/home/", "C:\\Users"): errw.append((w, re.compile(re.escape(w), re.I)))
errw.append(("anything shaped like an email address", re.compile(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}")))
for w, rx, warn in WORDS: (warnw if warn else errw).append((w, rx))   # read at the start
if not words_file: look("no word list given (--words): only the fixed words and email addresses were checked")
hits = collections.Counter(); warn_hits = collections.Counter()
for rel, t in TEXT.items():
    for i, line in enumerate(t.split("\n"), 1):
        for w, r in errw:
            for m in r.finditer(line): hits[w] += 1; bad("%s line %d: %s" % (rel, i, w))
        for w, r in warnw:
            for m in r.finditer(line): warn_hits[w] += 1; look("%s line %d: reminder, %s" % (rel, i, w))
say("%d words and patterns: %d hits; reminder words: %d hits" % (len(errw), sum(hits.values()), sum(warn_hits.values())))
if not personal: look("no personal items given (SELF_CHECK_PERSONAL): this half was not checked")
else:
    for cat, rx, loose in PERSONAL:   # read at the start
        if rx is None: look("%s shorter than 3 characters, not checked" % cat); continue
        n = sum(len(rx.findall(t)) for t in TEXT.values())
        if n: bad("%s: %d times (the word is not printed)" % (cat, n))
        else: say("%s: 0 (%s)" % (cat, "also without spaces, dots, underscores, and hyphens, any case" if loose else "exactly, any case"))

# ---------- item 5 ----------
item("5", "terms: bold words used in at least two files that the glossary doesn't have (listed, for people to look at)")
g = TEXT.get("owner/GLOSSARY.md", "")
bold = collections.defaultdict(set)
for rel, t in TEXT.items():
    if rel == "owner/GLOSSARY.md": continue
    for m in re.finditer(r"\*\*([^*\n]{2,16}?)\*\*", t):
        w = m.group(1).strip("：: ")
        if w and w not in g: bold[w].add(rel)
for w, fs in sorted(bold.items(), key=lambda x: (-len(x[1]), x[0])):
    if len(fs) >= 2: look("not in the glossary: %s (%d files: %s)" % (w, len(fs), ", ".join(sorted(fs))[:120]))

# ---------- item 6 ----------
item("6", "file names: only English letters, digits, underscores, and hyphens; no names that differ only in case")
low = collections.defaultdict(list)
for f in FILES:
    for part in f.split("/"):
        stem = part[:-3] if part.endswith(".md") else part
        if not re.fullmatch(r"[A-Za-z0-9_-]+", stem): bad("file name not allowed: %s" % f); break
    low[f.lower()].append(f)
for k, v in low.items():
    if len(v) > 1: bad("names differ only in case: %s" % ", ".join(v))
say("%d files, %d folders" % (len(FILES), len({os.path.dirname(f) for f in FILES if "/" in f})))

# ---------- item 7 ----------
item("7", "pointers: every file, section, item, and step pointed to exists")
R_FILE = re.compile(r"`([A-Za-z0-9_./-]+\.md|HANDOFF)`(?:（[^）]*）)?\s*(?:的)?\s*(?:第 (\d+)((?:、\d+)*)(?: 到 (\d+))? 节(?:第 (\d+) 条)?|(\d+\.\d+)(?: 到 (\d+\.\d+))?(?: ?第 (\d+) 条)?)")
R_PHASE = re.compile(r"Phase (\d) 第 (\d+) 节(?:第 (\d+) 条)?")
R_STEP = re.compile(r"(?:开工|Phase 0 ?)第 (\d+) 步")
R_ANY = re.compile(r"`([A-Za-z0-9_./<>-]+\.(?:md|txt|json|py|sh|ics|docx|zip|csv))`")
n_ok = 0; unknown = collections.defaultdict(set)
def check_sec(src, i, targets, sec, nth=None):
    global n_ok
    for t in targets:
        h = HEADS[t][0]
        if sec not in h: bad("%s line %d: %s has no %s" % (src, i, t, sec if "." in sec else "Section %s" % sec)); continue
        if nth and items_in(t, sec) < int(nth): bad("%s line %d: %s %s has no item %s (only %d)" % (src, i, t, sec, nth, items_in(t, sec))); continue
        n_ok += 1
for src, t in TEXT.items():
    for i, line in enumerate(t.split("\n"), 1):
        for m in R_FILE.finditer(line):
            tg = resolve(m.group(1), src)
            if not tg: unknown[m.group(1)].add(src); continue
            if m.group(2):
                secs = [m.group(2)] + re.findall(r"\d+", m.group(3) or "")
                if m.group(4): secs = [str(x) for x in range(int(m.group(2)), int(m.group(4)) + 1)]
                for s in secs: check_sec(src, i, tg, s, m.group(5) if s == secs[-1] else None)
            else:
                secs = [m.group(6)] + ([m.group(7)] if m.group(7) else [])
                for s in secs: check_sec(src, i, tg, s, m.group(8) if s == secs[-1] else None)
        for m in R_PHASE.finditer(line):
            tg = phase_file(m.group(1))
            if not tg: bad("%s line %d: no file for Phase %s" % (src, i, m.group(1))); continue
            check_sec(src, i, tg, m.group(2), m.group(3))
        for m in R_STEP.finditer(line):
            check_sec(src, i, ["existing/HANDOFF.md", "new/HANDOFF.md"], "6." + m.group(1))
        for m in R_ANY.finditer(line):
            if "<" in m.group(1): continue
            if not resolve(m.group(1), src): unknown[m.group(1)].add(src)
say("places checked: %d" % n_ok)
for name in sorted(unknown):
    look("file name not in the kit (made when the kit is used, or a wrong pointer?): %s <- %s" % (name, ", ".join(sorted(unknown[name]))[:100]))

# ---------- item 8 ----------
item("8", "sizes against the limits; how fill-in notes and placeholders are written")
KB = 1000   # the limits of kit/GENERATOR_PROMPT.md Section 3 item 11; change both together
CAPS = [(r"(^|/)HANDOFF\.md$", 18 * KB), (r"^phases/", 18 * KB), (r"^template/", 20 * KB), (r"^LESSONS\.md$", 32 * KB),
        (r"^kit/GENERATOR_PROMPT\.md$", 21 * KB), (r"^owner/GLOSSARY\.md$", 22 * KB), (r"^owner/", 18 * KB)]
MUST_READ = ["template/AGENTS.md", "template/dev-docs/STATUS.md"]; MUST_READ_CAP = 16 * KB
total = 0
for rel in sorted(TEXT):
    n = len(TEXT[rel].encode("utf-8")); total += n
    cap = next((c for pat, c in CAPS if re.search(pat, rel)), None)
    say("%-46s %6d%s" % (rel, n, (" / %d" % cap) if cap else ""))
    if cap and n > cap: bad("%s is over the limit: %d / %d" % (rel, n, cap))
mr = [len(TEXT[f].encode("utf-8")) for f in MUST_READ if f in TEXT]
if len(mr) == 2:
    say("the two must-read files of the template together: %d / %d" % (sum(mr), MUST_READ_CAP))
    if sum(mr) > MUST_READ_CAP: bad("the two must-read files together are over the limit: %d / %d" % (sum(mr), MUST_READ_CAP))
say("%d files, %d bytes" % (len(TEXT), total))
for rel in sorted(TEXT):
    t = TEXT[rel]; in_tpl = rel.startswith("template/")
    for i, l in enumerate(t.split("\n"), 1):
        if in_tpl and "填写说明" in l and not l.lstrip().startswith("> 填写说明："):
            bad("%s line %d: a fill-in note is written as a quote line starting with \"> 填写说明：\"" % (rel, i))
        if in_tpl and re.search(r"20\d\d-\d\d-\d\d", l): look("%s line %d: a date in the template's rules" % (rel, i))
    bare = re.sub(r"(?ms)^```.*?^```", "", t); bare = re.sub(r"`[^`\n]*`", "", bare)
    for m in re.finditer(r"<[^<>\n]{1,40}>", bare):
        bad("%s: placeholder %s not in backticks (angle brackets vanish on web pages and in Word)" % (rel, m.group(0)))

# ---------- item 9 ----------
item("9", "today's numbers: each \"〔今天的数〕\" matches the table in MAINTENANCE.md Section 4")
mt = TEXT["template/dev-docs/MAINTENANCE.md"]
rows4 = re.findall(r"^\| `(\w+)` \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|$", mt, re.M)
nums = {}
for key, what, now, tool, where in rows4:
    mm = re.match(r"([\d,]+) ?(\S)", now.strip())
    if mm: nums.setdefault(mm.group(1).replace(",", "") + mm.group(2), []).append(key)
for rel, t in TEXT.items():
    for i, line in enumerate(t.split("\n"), 1):
        for m in re.finditer(r"([\d,]+) ?([^\d\s〔，；。]{0,4})〔今天的数〕", line):
            n = m.group(1).replace(",", "") + m.group(2)[:1]
            if n in nums: say("%s line %d: %s%s -> %s" % (rel, i, m.group(1), m.group(2), ", ".join(nums[n])))
            else: bad("%s line %d: %s%s〔今天的数〕 is not in the table" % (rel, i, m.group(1), m.group(2)))
for key, what, now, tool, where in rows4:
    for f, s in re.findall(r"`([^`]+\.md)`(?: 第 (\d+) 节)?", where) or [("dev-docs/MAINTENANCE.md", x) for x in re.findall(r"第 (\d+) 节", where)]:
        tg = resolve(f)
        if not tg: bad("table row %s, where it is used: no file %s" % (key, f)); continue
        if s and s not in HEADS[tg[0]][0]: bad("table row %s, where it is used: %s has no Section %s" % (key, f, s)); continue
        body = TEXT[tg[0]]
        if s: h, lines = HEADS[tg[0]]; a, b = h[s]; body = "\n".join(lines[a:b])
        n = re.match(r"([\d,]+)", now.strip()); n = n.group(1) if n else "@@"
        if key not in body and "第 4 节" not in body and n not in body:
            look("table row %s (%s) says it is used in %s%s; no key, number, or pointer to Section 4 there" % (key, what.strip(), f, " Section %s" % s if s else ""))
say("table rows: %d" % len(rows4))

# ---------- item 10 ----------
item("10", "equality and respect: words that may be a problem (listed, for people to look at)")
EQ = re.compile(r"国旗|旗子|[他她]们?(?!人)|男|女(?!儿)|先生|女士|黑名单|白名单|master|slave|主从|正常人|残疾|外国|洋|西方|东方|中国|美国|日本|韩国|欧洲|台湾|香港|俄|印度|穷|富")
for rel, t in TEXT.items():
    for i, l in enumerate(t.split("\n"), 1):
        for m in EQ.finditer(l):
            if m.group(0) in ("他", "他们") and "其他" in l[max(0, m.start() - 1):m.end()]: continue
            look("%s line %d \"%s\": %s" % (rel, i, m.group(0), l[max(0, m.start() - 12):m.end() + 12].strip()))

# ---------- item 11 ----------
item("11", "practice record: rows by status, the status column empty in every row; nothing in the body marked \"not tried\" (listed, for people to look at)")
kinds = collections.Counter(); numbered = 0
for l in TEXT.get("owner/PRACTICE_RECORD.md", "").split("\n"):
    if re.match(r"^\| \d+ \|", l): numbered += 1
    m = re.match(r"^\| (\d+) \| (.+?) \| (.*?) \| ([^|]*) \|$", l)
    if not m: continue
    status = m.group(4).strip()
    kinds[status or "empty"] += 1
    if status: bad("practice record row %s: the status column is not empty (%s)" % (m.group(1), status))
if numbered != sum(kinds.values()): bad("practice record: %d numbered rows in the table, only %d read in the table's format" % (numbered, sum(kinds.values())))
say("practice record: %d rows (%s)" % (sum(kinds.values()), ", ".join("%s %d" % kv for kv in kinds.items())))
NOT = re.compile(r"没试过|还没试|没有试过|未验证|没验证过|没做过")
for rel, t in TEXT.items():
    if rel == "owner/PRACTICE_RECORD.md": continue
    for i, l in enumerate(t.split("\n"), 1):
        m = NOT.search(l)
        if m: look("%s line %d has \"%s\": %s" % (rel, i, m.group(0), l.strip()[:70]))

# ---------- item 12 ----------
item("12", "each optional section has one row in the switch table; walking through HANDOFF finds nothing missing or left over")
opts = []
for rel, t in TEXT.items():
    for l in t.split("\n"):
        m = re.match(r"^(##|###) (\d+(?:\.\d+)?)[. ] ?(.*（备选：.*）)", l)
        if m: opts.append((rel, m.group(2), m.group(3)))
sw = mt[mt.index("### 1.2"):mt.index("## 2. ")]
sw_rows = [l for l in sw.split("\n") if l.startswith("| ") and not l.startswith("| 开关") and not l.startswith("|---")]
point = collections.defaultdict(list); plain = []
for l in sw_rows:
    first = l.split(" | ")[0].lstrip("| ")
    refs = [(resolve(f)[0] if resolve(f) else f, s or s2) for f, s, s2 in re.findall(r"`([^`]+\.md)` ?(?:第 (\d+) 节|(\d+\.\d+))", first)]
    refs += [("template/dev-docs/MAINTENANCE.md", s) for s in re.findall(r"（第 (\d+) 节）", first)]
    for x in refs: point[x].append(first.split("（")[0])
    if not refs: plain.append(first)
for rel, s, title in opts:
    k = point.get((rel, s), [])
    if len(k) != 1: bad("optional %s %s \"%s\" has %d rows in the switch table" % (rel, s, title[:20], len(k)))
optset = {(r, s) for r, s, _ in opts}
for (rel, s), names in point.items():
    if (rel, s) not in optset: look("switch table row points to a section that is not optional: %s -> %s %s" % (", ".join(names), rel, s))
for p in plain: look("switch table row points to no section: %s" % p)
say("optional sections %d; switch table rows %d" % (len(opts), len(sw_rows)))
for rel in ("existing/HANDOFF.md", "new/HANDOFF.md"):
    for m in R_ANY.finditer(TEXT.get(rel, "")):
        nm = m.group(1)
        if "<" in nm or resolve(nm): continue
        if nm.startswith(("phases/", "owner/", "kit/")): bad("%s names %s, which the kit doesn't have" % (rel, nm))
LEFT = re.compile(r"(建好以后|照样板建好|用不上的|不开的).{0,12}(删|拿掉)|示例|样例|（例）|XXX|\bTODO\b(?!\.md)|待填")
for rel, t in TEXT.items():
    if not rel.startswith("template/"): continue
    for i, l in enumerate(t.split("\n"), 1):
        if l.lstrip().startswith("> 填写说明："): continue
        if LEFT.search(l): look("%s line %d (not a fill-in note; looks like something users must delete): %s" % (rel, i, l.strip()[:80]))

# ---------- total ----------
print("\nTotal")
for n, (b, w) in COUNT.items(): print("  item %s: FIX %d, LOOK %d" % (n, b, w))
sys.exit(1 if any(b for b, _ in COUNT.values()) else 0)
