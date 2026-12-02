#!/usr/bin/env python3
# Build the two packages of the kit: copy the md files the manifest lists, make the Word files, add LICENSE,
# zip each package, then open the zip files again and check them, and scan everything for personal information.
# It only reads the sources; it writes only into the output folder, which must not exist yet.
# Usage (after export LC_ALL=C.UTF-8):
#   python3 -B build_kit.py <src> <MANIFEST.md> <LICENSE> <reference.docx> <out> [--words <file>]
#     <src>    the folder with zh/ and en/ (src/ in the repository)
#     <out>    a new folder for the two unpacked packages, word/ (each Word file once) and the two zip files
#     --words  optional list of words that must not appear: one per line, "re:" for a regular expression;
#              lines starting with "#" or "提醒 " (reminders only) are skipped
# Personal items to scan for come from the environment variable SELF_CHECK_PERSONAL ("category=word|category=word").
# They are never written into any file; only categories and counts are printed.
# Needs pandoc. Word files, every part inside them, and zip entries get the date of the version (SOURCE_DATE_EPOCH),
# so the same content gives the same bytes when built again. The time in the Word properties is noon (UTC) of that
# day, so most time zones show the same date. Each Word file is marked with its language (zh-CN or en-US).
import calendar, collections, hashlib, io, os, re, shutil, subprocess, sys, tempfile, zipfile

def die(msg): sys.exit("stopped: " + msg)
args = sys.argv[1:]; words_file = None
if "--words" in args:
    k = args.index("--words"); words_file = args[k + 1]; del args[k:k + 2]
if len(args) != 5: die("usage: see the top of this file")
SRC, MANIFEST, LICENSE, REF, OUT = args
HERE = os.path.dirname(os.path.abspath(__file__)); COMPARE = os.path.join(HERE, "compare_md_docx.py")
LANGS = ("zh", "en"); FAIL = []
def fail(msg): FAIL.append(msg); print("  FAIL: " + msg)
def sha(b): return hashlib.sha256(b).hexdigest()

# ---------- manifest and version ----------
man = io.open(MANIFEST, encoding="utf-8").read()
m = re.search(r"^Name: `([a-z0-9-]+)`", man, re.M)
if not m: die("no Name line in the manifest")
NAME = m.group(1); ROWS = []   # (source path, path in the package, in existing, in new, Word)
for l in man.split("\n"):
    m = re.match(r"^\| `([^`]+)` \| (.+?) \| (yes|no) \| (yes|no) \| (yes|no) \|$", l)
    if not m: continue
    dest = m.group(1) if m.group(2) == "the same path" else re.match(r"`([^`]+)`", m.group(2)).group(1)
    ROWS.append((m.group(1), dest, m.group(3) == "yes", m.group(4) == "yes", m.group(5) == "yes"))
if not ROWS: die("no rows in the manifest")
def top_entry(lang):
    t = io.open(os.path.join(SRC, lang, "kit", "CHANGELOG.md"), encoding="utf-8").read()
    m = re.search(r"^\*\*(\d+\.\d+\.\d+)\*\* · (\d{4})-(\d\d)-(\d\d)$", t, re.M)
    if not m: die("no version entry in %s/kit/CHANGELOG.md" % lang)
    return m.group(1), tuple(int(x) for x in m.group(2, 3, 4))
VER, DATE = top_entry("zh")
if top_entry("en") != (VER, DATE): die("the top entries of the two changelogs differ")
os.environ["SOURCE_DATE_EPOCH"] = str(calendar.timegm(DATE + (12, 0, 0)))   # pandoc puts this time in the Word properties
print("Manifest: %d rows. Version %s, %04d-%02d-%02d" % ((len(ROWS), VER) + DATE))
listed = {r[0] for r in ROWS if r[0] != "LICENSE"}
for lang in LANGS:
    base = os.path.join(SRC, lang); have = set()
    for d, _, fs in os.walk(base):
        for f in fs: have.add(os.path.relpath(os.path.join(d, f), base).replace(os.sep, "/"))
    for f in sorted(have - listed): fail("%s/%s is not in the manifest" % (lang, f))
    for f in sorted(listed - have): fail("%s/%s is in the manifest, not in the sources" % (lang, f))
if FAIL: die("the sources and the manifest don't match")
if os.path.exists(OUT): die("the output folder already exists; move it away first: " + OUT)
os.makedirs(OUT); tmp = tempfile.mkdtemp(prefix="kit-build-")
ref = os.path.join(tmp, "reference.docx"); shutil.copyfile(REF, ref)

# ---------- Word files: made once per language, the same bytes go into both packages ----------
def same_date(docx):
    # pandoc copies a few parts from the reference file with that file's own date and mode: give every part the
    # version's date and the mode the zip files use
    old = zipfile.ZipFile(io.BytesIO(docx)); new = io.BytesIO()
    with zipfile.ZipFile(new, "w") as z:
        for i in old.infolist():
            n = zipfile.ZipInfo(i.filename, DATE + (0, 0, 0)); n.create_system = 3; n.external_attr = 0o100644 << 16
            z.writestr(n, old.read(i.filename), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return new.getvalue()
print("\nWord files (converted with pandoc; text taken out of the Word file and compared with the md)")
WORD = {}
for lang in LANGS:
    for src, dest, ex, nw, word in ROWS:
        if not word: continue
        a, b = os.path.join(tmp, "in.md"), os.path.join(tmp, "out.docx")
        shutil.copyfile(os.path.join(SRC, lang, src), a)
        subprocess.run(["pandoc", a, "-f", "gfm", "-o", b, "--reference-doc=" + ref,
                        "-V", "lang=" + {"zh": "zh-CN", "en": "en-US"}[lang]], check=True)
        d = same_date(open(b, "rb").read()); open(b, "wb").write(d)
        r = subprocess.run([sys.executable, "-B", COMPARE, a, b], capture_output=True, text=True)
        print("  %s/%s: %s" % (lang, src[:-3] + ".docx", "the same as the md (both checks)" if r.returncode == 0 else "DIFFERENT"))
        if r.returncode: fail("%s/%s: %s" % (lang, src, r.stdout.strip().replace("\n", "; ")))
        WORD[(lang, src)] = open(b, "rb").read()
        p = os.path.join(OUT, "word", lang, src[:-3] + ".docx"); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "wb").write(WORD[(lang, src)])
print("  %d Word files" % len(WORD))
print("\nWord metadata: every value found, with how many files have it")
meta = collections.OrderedDict()
for (lang, src), b in WORD.items():
    z = zipfile.ZipFile(io.BytesIO(b))
    for part in ("docProps/core.xml", "docProps/app.xml", "docProps/custom.xml"):
        if part not in z.namelist(): continue
        x = z.read(part).decode("utf-8")
        for tag, val in re.findall(r"<([\w:]+)(?: [^>]*)?>([^<]*)</\1>", x):
            meta.setdefault("%s <%s>" % (part.split("/")[1], tag), collections.Counter())[val] += 1
        if part.endswith("custom.xml"):
            meta.setdefault("custom.xml properties", collections.Counter())[str(len(re.findall(r"<property ", x)))] += 1
    for i in z.infolist():
        meta.setdefault("entry dates inside the Word files", collections.Counter())["%04d-%02d-%02d %02d:%02d:%02d" % i.date_time] += 1
        if i.date_time != DATE + (0, 0, 0) or i.external_attr >> 16 != 0o100644:
            fail("%s/%s: %s has another date or mode" % (lang, src[:-3] + ".docx", i.filename))
for k, c in meta.items(): print("  %s: %s" % (k, "; ".join("%r x%d" % kv for kv in c.items())))

# ---------- the two packages ----------
PKGS = collections.OrderedDict(); FROM = {}
for kind, col in (("existing", 2), ("new", 3)):
    pname = "%s-%s-v%s" % (NAME, kind, VER); files = collections.OrderedDict(); src_of = {}
    for src, dest, *flags in ROWS:
        if not flags[col - 2]: continue
        if src == "LICENSE": files[dest] = open(LICENSE, "rb").read(); src_of[dest] = src; continue
        for lang in LANGS:
            files["%s/%s" % (lang, dest)] = open(os.path.join(SRC, lang, src), "rb").read(); src_of["%s/%s" % (lang, dest)] = src
            if flags[2]:
                files["%s/%s" % (lang, dest[:-3] + ".docx")] = WORD[(lang, src)]; src_of["%s/%s" % (lang, dest[:-3] + ".docx")] = src
    for rel, b in files.items():
        p = os.path.join(OUT, pname, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "wb").write(b)
    PKGS[pname] = files; FROM[pname] = src_of
    print("\n%s: %d files, %d bytes" % (pname, len(files), sum(len(b) for b in files.values())))

def write_zip(path, files):
    dirs = {"/".join(r.split("/")[:k]) + "/" for r in files for k in range(1, r.count("/") + 1)}
    with zipfile.ZipFile(path, "w") as z:
        for n in sorted(set(files) | dirs):
            i = zipfile.ZipInfo(n, DATE + (0, 0, 0)); i.create_system = 3
            if n.endswith("/"): i.external_attr = (0o40755 << 16) | 0x10; z.writestr(i, b"")
            else:
                i.external_attr = 0o100644 << 16; i.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(i, files[n], compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)

print("\nZip files (made, then opened again and unpacked into a new folder)")
for pname, files in PKGS.items():
    zp = os.path.join(OUT, pname + ".zip"); write_zip(zp, files); raw = open(zp, "rb").read()
    print("  %s.zip: %d bytes, sha256 %s" % (pname, len(raw), sha(raw)))
    z = zipfile.ZipFile(zp); infos = z.infolist()
    if z.comment: fail("%s: the zip has a comment" % pname)
    if sorted(i.filename for i in infos if not i.filename.endswith("/")) != sorted(files): fail("%s: zip entries differ from the package" % pname)
    for i in infos:
        parts = i.filename.rstrip("/").split("/")
        if any(p.startswith(".") or p in ("__MACOSX", "Thumbs.db", "desktop.ini") for p in parts): fail("%s: hidden or system entry %s" % (pname, i.filename))
        if i.extra or i.comment: fail("%s: extra field or comment on %s" % (pname, i.filename))
        if not re.fullmatch(r"[A-Za-z0-9_./-]+", i.filename): fail("%s: name not allowed: %s" % (pname, i.filename))
    unpack = tempfile.mkdtemp(prefix="unzip-", dir=tmp); z.extractall(unpack); got = {}
    for d, _, fs in os.walk(unpack):
        for f in fs: got[os.path.relpath(os.path.join(d, f), unpack).replace(os.sep, "/")] = open(os.path.join(d, f), "rb").read()
    diff = sorted(set(got) ^ set(files)) + [r for r in files if r in got and got[r] != files[r]]
    if diff: fail("%s: unpacked files differ: %s" % (pname, diff[:5]))
    n_dir = sum(1 for i in infos if i.filename.endswith("/"))
    print("    %d files and %d folders; unpacked again: %s" % (len(infos) - n_dir, n_dir, "every file there, every byte the same" if not diff else "DIFFERENT"))
    vals = collections.Counter(("folder" if i.filename.endswith("/") else "file", i.create_system, oct(i.external_attr >> 16), "%04d-%02d-%02d %02d:%02d" % i.date_time[:5], i.flag_bits, i.compress_type) for i in infos)
    for k, n in vals.items(): print("    %s entries: system %s, mode %s, date %s, flag bits %s, method %s: %d" % (k + (n,)))

(pa, fa), (pb, fb) = PKGS.items(); common = sorted(set(fa) & set(fb))
same_row = [r for r in common if FROM[pa][r] == FROM[pb][r]]; other_row = [r for r in common if FROM[pa][r] != FROM[pb][r]]
bad = [r for r in same_row if fa[r] != fb[r]]
if bad: fail("files from the same row differ between the packages: %s" % bad)
print("\nBoth packages: %d files in common; %d from the same row, all with the same checksum%s; %d from different rows: %s"
      % (len(common), len(same_row), "" if not bad else " EXCEPT %d" % len(bad), len(other_row), ", ".join(other_row)))
print("  only in %s: %s" % (pa, ", ".join(sorted(set(fa) - set(fb))) or "none"))
print("  only in %s: %s" % (pb, ", ".join(sorted(set(fb) - set(fa))) or "none"))

# ---------- privacy scan ----------
print("\nPrivacy scan: every file in both packages, the XML inside each Word file, zip entry names, comments and extra fields")
blobs = []
for pname, files in PKGS.items():
    for r, b in files.items():
        blobs.append(r.encode())
        if not r.endswith(".docx"): blobs.append(b)   # a Word file is compressed: its parts are scanned instead
        else:
            zz = zipfile.ZipFile(io.BytesIO(b))
            for i in zz.infolist(): blobs += [zz.read(i.filename), i.filename.encode(), i.comment, i.extra]
    z = zipfile.ZipFile(os.path.join(OUT, pname + ".zip")); blobs.append(z.comment)
    for i in z.infolist(): blobs += [i.filename.encode(), i.comment, i.extra]
texts = [b.decode("utf-8", "ignore") for b in blobs]
def count(rx, plain=None):
    n = sum(len(rx.findall(t)) for t in texts)
    if plain: n += sum(b.lower().count(plain.lower().encode("utf-16-le")) for b in blobs)
    return n
cats = [("fixed word %s" % w, re.compile(re.escape(w), re.I), w) for w in ("/Users/", "/home/", "C:\\Users", "gmail", "c2pa", "ghp_", "github_pat_", "BEGIN PRIVATE")]
cats.append(("anything shaped like an email address", re.compile(r"[\w.+-]+@[\w-]+\.[A-Za-z]{2,}"), None))
if words_file:
    for l in io.open(words_file, encoding="utf-8").read().split("\n"):
        l = l.strip()
        if not l or l.startswith("#") or l.startswith("提醒 "): continue
        cats.append(("word list %s" % l, re.compile(l[3:]) if l.startswith("re:") else re.compile(re.escape(l), re.I), None if l.startswith("re:") else l))
personal = os.environ.get("SELF_CHECK_PERSONAL", "")
for part in [p for p in personal.split("|") if "=" in p]:
    cat, word = part.split("=", 1); word = word.strip(); core = re.sub(r"[\s._-]+", "", word)
    pats = [re.escape(word)] + ([r"[\s._-]*".join(re.escape(c) for c in core)] if len(core) >= 6 else [])
    cats.append(("personal: %s" % cat, re.compile("|".join(pats), re.I), word))
if not personal: print("  no personal items given (SELF_CHECK_PERSONAL): that part was not scanned")
for cat, rx, plain in cats:
    n = count(rx, plain)
    if n: fail("%s: %d times (the word itself is not printed for personal items)" % (cat, n))
    else: print("  %s: 0" % cat)
print("\nResult: %s" % ("everything passed" if not FAIL else "%d problems" % len(FAIL)))
shutil.rmtree(tmp)
sys.exit(1 if FAIL else 0)
