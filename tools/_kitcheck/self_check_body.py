"""What self_check.py does when it runs: the checks themselves. How to run it, and what it checks, is at the top of
self_check.py. Internal: self_check.py loads this file, with the other parts of this folder named in __init__.py, from this
folder only, and calls run(); see the loader there."""
import collections, io, os, re, stat, sys
import builtins


def run(argv, _KC, invocation):
    """All counters and callbacks belong to this invocation."""
    files, result, privacy, scan, second, madeup, tables = (_KC[n] for n in ("files", "result", "privacy", "scan", "second", "madeup", "tables"))
    RULES = []   # the personal items and the lines of the word list; read below (_kitcheck/privacy.py)
    _print = builtins.print

    def print(f="", *a, file=None):
        text = privacy.hide(f % a if a else f, RULES); fd = 2 if file is sys.stderr else 1
        invocation.shown(text)
        try: _print(text, file=sys.stderr if fd == 2 else sys.stdout)
        except OSError as e: unseen(e, fd)
    def flush():
        if sys.stdout is None: return   # started with it closed: nothing held back, nothing to show
        try: sys.stdout.flush()
        except OSError as e: unseen(e, 1)
    def nowhere(fd):   # what still goes to that screen (1 or 2) goes nowhere
        if not invocation.cli: return
        try:
            n = os.open(os.devnull, os.O_WRONLY); os.dup2(n, fd); os.close(n)
        except OSError: pass
    def out_flush():   # at a stop, and noted as one first, so that whatever comes of the rest this run can't end as checked: what is held back goes out; where its screen is gone, the reason still goes to the other one
        invocation.stopped = True
        try:
            if sys.stdout is not None: sys.stdout.flush()
        except (OSError, ValueError, RuntimeError): nowhere(1)   # RuntimeError: a signal came while it was writing there
    FINISHING = []   # set once the totals are being printed
    def unseen(e, fd):   # what it prints can't be shown any more (its terminal closed, or what read its output stopped)
        nowhere(fd)
        if FINISHING: return   # the checks are done: the run goes on to its end, and its exit code says how that went
        invocation.stopped = True
        try: sys.stderr.write("stopped, not checked: what it printed couldn't be shown any more (I/O error)\n"); sys.stderr.flush()
        except (OSError, ValueError): nowhere(2)
        raise SystemExit(2)
    def die(f, *a):
        out_flush()
        print("stopped, not checked: " + f, *a, file=sys.stderr)
        sys.exit(2)
    def stop(msg): die("%s", msg)   # what _kitcheck/files.py says
    def crashed(t, v, tb):
        # No traceback, exception data, file names or untrusted system messages.
        out_flush()
        try:
            kind = "interrupted (Ctrl-C)" if issubclass(t, KeyboardInterrupt) else "the check itself failed (%s)" % privacy.failure_kind(t, v)   # a class name and the system's words only
            sys.stderr.write("stopped, not checked: %s\n" % kind)
            sys.stderr.flush()
        except (OSError, ValueError, AttributeError): pass
        raise SystemExit(2)
    def ended(n, frame):
        out_flush()
        try:
            sys.stderr.write("stopped, not checked: the run was ended from outside (signal %d)\n" % n)
            sys.stderr.flush()
        except (OSError, ValueError, AttributeError, RuntimeError): nowhere(2)
        raise SystemExit(2)
    invocation.on_end = ended
    invocation.on_error = crashed
    def read(p):   # a file that can't be read, isn't a plain file, or isn't UTF-8 stops the run
        if os.path.exists(p) and not stat.S_ISREG(os.stat(p).st_mode): die("%s is not a plain file", p)
        try:
            with io.open(p, encoding="utf-8") as f: return f.read()
        except UnicodeDecodeError: die("%s is not UTF-8 text", p)
        except OSError as e: die("can't read %s (%s) [%s]", p, privacy.io_reason(e), privacy.io_kind(e))
    def plain_files(base, empty_ok=False):
        """Every file under base, by its path relative to base. The folder given being a link, a link, a pipe, or anything
        else that isn't a plain file under it, and a folder that can't be listed stop the run (a pipe would make it wait
        forever; a link could bring in a file from outside; a folder skipped would hide its files from every check), and so
        does a folder that isn't there or has no files (unless empty_ok). See _kitcheck/files.py."""
        return files.tree(base, stop, empty_ok)
    args = argv; words_file = None
    if "--words" in args:
        k = args.index("--words")
        if k + 1 >= len(args): die("--words needs a file, or - for what comes in on the standard input")
        words_file = args[k + 1]; del args[k:k + 2]
        if not words_file.strip(): die("--words was given an empty file name (a variable left empty?)")
    no_personal = "--no-personal-check" in args
    if no_personal: args.remove("--no-personal-check")
    if len(args) != 2: die("usage: see the top of this file")
    for k, a in enumerate(args, 1):
        if not a.strip(): die("argument %d is empty (a variable left empty?)", k)
    ZH, MANIFEST = args[0].rstrip("/") + "/", args[1]
    personal = os.environ.get("SELF_CHECK_PERSONAL", "")
    bad_sample = invocation.trust("samples", privacy.sample_wrong())   # tried first: what the search finds is trusted from here on
    if bad_sample: die("the made-up sample %d of _kitcheck/privacy.py is missing, or the search for personal items and words gets it wrong, so that search can't be trusted", bad_sample)
    bad_text = invocation.trust("texts", madeup.wrong())   # then all the way from a text to the line that tells what is in it
    if bad_text: die("group %d of the made-up texts in _kitcheck/madeup.py doesn't come out as it has to: something in them isn't found, or told right, so what this run would say can't be trusted", bad_text)
    PERSONAL, wrong = privacy.personal_items(personal)   # a part written wrong stops the run; only its number is printed, never the part
    if wrong: die("SELF_CHECK_PERSONAL: part %d %s", wrong[0], wrong[1])
    RULES.extend(PERSONAL)
    if not PERSONAL and not no_personal:
        die("no personal items given (SELF_CHECK_PERSONAL). Give them; or, only when the owner has said for this run that "
            "they need not be checked, add --no-personal-check (for this run only; ask again next time)")
    if PERSONAL and no_personal: print("  personal items given: --no-personal-check is ignored, they are checked")
    words = ""   # the word list, reminders too; read before the files, so that a bad line stops the run here
    if words_file is not None:
        try: words = sys.stdin.buffer.read().decode("utf-8") if words_file == "-" else read(words_file)
        except (OSError, ValueError, AttributeError): die("the word list can't be read from the standard input")
        WORDS, why = privacy.word_list(words)
        if why: die("%s", why)
        RULES.extend(WORDS)
    LOOK = second.Look(personal, words, no_personal)   # the second search: it reads what is looked for by itself
    if not LOOK.same_rules(RULES): die("the two searches (_kitcheck/privacy.py and _kitcheck/second.py) don't read the personal items or the word list alike, so what this run would find can't be trusted")
    record = read(result.RECORD) if os.path.lexists(result.RECORD) else ""; judged, wrong = result.judgments(record)
    if wrong: die("line %d of tools/judged.txt is not written as a judgment: <key> | <tool, item> | <file> | why: <the reason>", wrong)
    FILES = plain_files(ZH)
    TEXT = {r: read(p) for r, p in sorted(FILES.items()) if r.endswith(".md")}
    manifest_text = read(MANIFEST)
    # the example and the home page for item 13, read here. What isn't there is kept in EX_GONE and doesn't stop the other
    # items (item 13 then says it was not checked). What is there is looked at first, also when something else is missing:
    # a link, a folder that can't be listed, or a file that can't be read stops the run before any item
    EX_TOP = os.path.dirname(os.path.dirname(os.path.abspath(ZH)))   # the set given is src/zh: two below the top
    EX_DIR = os.path.join(EX_TOP, "examples")
    EX_FILE, EX_HOME = os.path.join(EX_DIR, "README.md"), os.path.join(EX_TOP, "README.md")
    def ex_there(p):   # is it there? One that is there and is a link, or can't be looked at, stops the run
        try: mode = os.lstat(p).st_mode
        except FileNotFoundError: return False
        except OSError as e: die("can't look at %s (%s) [%s]", p, privacy.io_reason(e), privacy.io_kind(e))
        if stat.S_ISLNK(mode): die("%s is a link; item 13 reads plain files only", p)
        return True
    EX_GONE = [p for p in (EX_DIR, EX_HOME) if not ex_there(p)]
    EX_FILES = {}
    if EX_DIR not in EX_GONE:
        if not os.path.isdir(EX_DIR): die("%s is not a folder; item 13 reads the files in it", EX_DIR)
        try: ex_names = os.listdir(EX_DIR)
        except OSError as e: die("can't list %s (%s) [%s]", EX_DIR, privacy.io_reason(e), privacy.io_kind(e))
        EX_GONE += [p for p in (EX_FILE,) if not ex_there(p)]
        EX_FILES = plain_files(EX_DIR, empty_ok=True)   # a link, a pipe, or anything else that isn't a plain file in examples/ stops the run; no file at all is "no example"
    # what is there is read here, also when something else is missing: one that can't be read stops the run before any item
    EX = read(EX_FILE) if EX_DIR not in EX_GONE and EX_FILE not in EX_GONE else None
    EX_HOME_T = read(EX_HOME) if EX_HOME not in EX_GONE else None
    EX_READ = [EX_FILE, EX_HOME]   # printed at the end of item 13
    LICENSE = os.path.join(os.path.dirname(os.path.abspath(MANIFEST)), "LICENSE")   # it goes into both packages, and no other check reads it
    LICENSE_T = read(LICENSE) if os.path.lexists(LICENSE) else None
    RES = result.Result(print, "self_check", ("1", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13"), judged)   # FIX and LOOK of each item, and what could not be done: _kitcheck/result.py
    SCAN = scan.Scan(RULES, LOOK, RES)
    item, bad, look, say = RES.item, RES.bad, RES.look, RES.say   # bad: a FIX. What they are given: the tool's own words, %s for each value (see print)
    def finish(note=None, *a, blocked=False):
        if SCAN.passed_over(): die("something that was registered is in the files, and this run went on all the same, so it can't be trusted")
        if RES.left_out() and not blocked: die("these items did not run to their end, or went through nothing at all, so this run can't say that there is nothing to fix in them: %s", "; ".join(RES.left_out()))
        flush()
        if invocation.swallowed:
            if KeyboardInterrupt in invocation.swallowed: crashed(KeyboardInterrupt, None, None)
            raise SystemExit(2)
        invocation.seal()
        FINISHING.append(1)
        print("\nTotal")
        for x in RES.totals({"13": " (not checked)"} if "item 13" in RES.not_done else None): print("%s", x)
        if note: print(note, *a, file=sys.stderr)
        flush()
        sys.exit(RES.code())

    # ---------- what was registered: looked for in everything this run reads, before any item (_kitcheck/scan.py) ----------
    EX_NAME = "examples/README.md"
    PRIVACY = "4", "privacy scan: words that must not be there, personal items (the lessons too)"
    BESIDE = {(name, name): path for name, path, there in (("MANIFEST.md", MANIFEST, True), ("LICENSE", LICENSE, LICENSE_T is not None), (EX_NAME, EX_FILE, EX is not None),
                                                          ("README.md", EX_HOME, EX_HOME_T is not None), ("tools/judged.txt", result.RECORD, record)) if there}   # what has to be looked through, whether or not it was handed over below
    for r, t in TEXT.items(): SCAN.text(r, t); RES.files[r] = [t]
    for r in sorted(FILES): SCAN.name("file name " + r, r)
    SCAN.text("MANIFEST.md", manifest_text, "MANIFEST.md"); RES.files["MANIFEST.md"] = [manifest_text]
    if LICENSE_T is not None: SCAN.text("LICENSE", LICENSE_T, "LICENSE"); RES.files["LICENSE"] = [LICENSE_T]
    if EX is not None: SCAN.text(EX_NAME, EX, EX_NAME); RES.files[EX_NAME] = [EX]
    if EX_HOME_T is not None: SCAN.text("README.md", EX_HOME_T, "README.md", words=False); RES.files["README.md"] = [EX_HOME_T]   # the home page: the personal items only, not the word list
    if record: SCAN.text("tools/judged.txt", record, "tools/judged.txt")
    stem, lno = _KC["manifest"].name_field(manifest_text)
    latest = _KC["manifest"].latest_entry(TEXT.get("kit/CHANGELOG.md", "")); version = latest.group(1) if latest else None
    try: entries = _KC["manifest"].parse(manifest_text)
    except _KC["manifest"].Invalid: entries = []   # item 1 says what is wrong with it
    SCAN.shipped(entries, stem, lno, version)
    n = invocation.trust("registered", SCAN.differ(ZH, BESIDE))
    if n: die("%d files were not looked through for personal items and words as they are there (left out, or changed while the check ran), so this run can't be trusted", n)
    if any(RULES[h.rule].kind != "reminder" for h in SCAN.hits):
        item(*PRIVACY); SCAN.registered()
        print("\nSomething that was registered is in the files, so nothing else was checked: take it out, then run again")
        finish(blocked=True)

    def heads(t):
        """{section number: (heading line, line after the section)}; '## N.' and '### N.N'; Section 0 without a heading is the top."""
        lines = t.split("\n"); marks = []
        for i, l in enumerate(lines):
            m = re.match(r"^(##|###) (\d+(?:\.\d+)?)[. ]", l)
            if m: marks.append((i, len(m[1]), m[2]))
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
        nums = [int(m[1]) for l in lines[a + 1:b] for m in [re.match(r"^(\d+)\. ", l)] if m]
        return max(nums) if nums else sum(1 for l in lines[a + 1:b] if l.startswith("- "))

    def resolve(name, src=None):
        """A file name is looked for as a path in the package, as a path in the template, and beside the file naming it."""
        name = name.strip("`")
        if name in ("HANDOFF", "HANDOFF.md"): return [x for x in ("existing/HANDOFF.md", "new/HANDOFF.md") if x in TEXT]
        here = os.path.dirname(src) + "/" if src and "/" in src else ""
        for c in (name, "template/" + name, "template/dev-docs/" + name, here + name):
            if c in TEXT: return [c]
        return []

    def phase_file(k): return [r for r in TEXT if re.match(r"phases/0*%d_" % int(k), r)]
    def split_handoff(s):
        """The two HANDOFF files: own top (down to the first ---), common part, own Section 5, common part."""
        head, rest = s.split("\n---\n", 1)
        m5 = re.search(r"^## 5\..*?(?=^## 6\.)", rest, re.S | re.M)
        return head, rest[:m5.start()], rest[m5.end():]


    # ---------- item 1 ----------
    item("1", "the files match the manifest; the common sections of the two %s files are identical", "HANDOFF")
    try:
        entries = _KC["manifest"].parse(manifest_text)
    except _KC["manifest"].Invalid as problem:
        die("%s", problem.diagnostic())
    rows = [(entry.source, entry.existing, entry.new) for entry in entries]
    if not rows: die("no rows in the manifest: no line of it reads as a row of the table of files (five cells between \"|\": the file in backticks; \"the same path\" or a path in backticks; then yes or no three times)")
    listed = {r for r, _, _ in rows if r != "LICENSE"}
    for f in sorted(set(FILES) - listed): bad("in the sources, not in the manifest: %s", f)
    for f in sorted(listed - set(FILES)):
        bad("in the manifest, not in the sources: %s", f)
    for f in sorted(FILES):
        if not f.endswith(".md"): bad("not an md file: %s", f)
    differ = ["%s (existing: %s; new: %s)" % (r, a, b) for r, a, b in rows if a != b]
    say("%d files; the manifest has %d rows; the two packages differ in: %s", len(FILES), len(rows), "; ".join(differ) or "nothing")
    ex, nw = TEXT.get("existing/HANDOFF.md"), TEXT.get("new/HANDOFF.md")
    if ex and nw:
        eh, eb, ea = split_handoff(ex); nh, nb, na = split_handoff(nw)
        if eb != nb: bad("the two %s files: the common part before Section 5 differs", "HANDOFF")
        if ea != na: bad("the two %s files: the common part from Section 6 on differs", "HANDOFF")
        say("common part: Sections 1 to 4 %s; Section 6 on %s", "identical" if eb == nb else "DIFFERENT", "identical" if ea == na else "DIFFERENT")
    RES.went(1)

    # ---------- item 4 ----------
    item(*PRIVACY)
    if words_file is None: RES.note("no word list given (--words): only the personal items, and what looks suspicious, were looked for")
    n_seen, n_reminders = SCAN.tell("", "MANIFEST.md", "LICENSE")
    say("%d words and patterns: %d hits (the lessons count too); reminder words: %d hits", scan.N_NETS + sum(r.kind == "word" for r in RULES), n_seen, n_reminders)
    if PERSONAL: say("personal items: %d given, %d checked", len(PERSONAL), len(PERSONAL))
    else: RES.note("personal items not checked: --no-personal-check (for this run only; ask the owner again next time)")
    for p in PERSONAL: say("%s: 0 (%s)", p.label, "also without spaces, dots, underscores, and hyphens, any case" if p.loose else "exactly, any case")
    RES.went(1)

    # ---------- item 5 ----------
    item("5", "terms: bold words used in at least two files that the glossary doesn't have (listed, for people to look at)")
    g = TEXT.get("owner/GLOSSARY.md", "")
    bold = collections.defaultdict(set); n_bold = 0
    for rel, t in TEXT.items():
        if rel == "owner/GLOSSARY.md": continue
        for m in re.finditer(r"\*\*([^*\n]{2,16}?)\*\*", t):
            w = m[1].strip("：: "); n_bold += 1
            if w and w not in g:
                bold[w].add(rel)
    for w, fs in sorted(bold.items(), key=lambda x: (-len(x[1]), x[0])):
        if len(fs) >= 2: look("not in the glossary: %s (%d files: %s)", w, len(fs), ", ".join(sorted(fs))[:120], about="not in the glossary: " + w)
    RES.went(n_bold)

    # ---------- item 6 ----------
    item("6", "file names: only English letters, digits, underscores, and hyphens; no names that differ only in case")
    low = collections.defaultdict(list)
    for f in FILES:
        for part in f.split("/"):
            stem = part[:-3] if part.endswith(".md") else part
            if not re.fullmatch(r"[A-Za-z0-9_-]+", stem): bad("file name not allowed: %s", f); break
        low[f.lower()].append(f)
    for k, v in low.items():
        if len(v) > 1: bad("names differ only in case: %s", ", ".join(v))
    say("%d files, %d folders", len(FILES), len({os.path.dirname(f) for f in FILES if "/" in f}))
    RES.went(len(low))

    # ---------- item 7 ----------
    item("7", "pointers: every file, section, item, and step pointed to exists")
    R_FILE = re.compile(r"`([A-Za-z0-9_./-]+\.md|HANDOFF)`(?:（[^）]*）)?\s*(?:的)?\s*(?:第 (\d+)((?:、\d+)*)(?: 到 (\d+))? 节(?:第 (\d+) 条)?|(\d+\.\d+)(?: 到 (\d+\.\d+))?(?: ?第 (\d+) 条)?)")
    R_PHASE = re.compile(r"Phase (\d+) 第 (\d+) 节(?:第 (\d+) 条)?")
    R_STEP = re.compile(r"(?:开工|Phase 0 ?)第 (\d+) 步")
    R_ANY = re.compile(r"`([A-Za-z0-9_./<>-]+\.(?:md|txt|json|py|sh|ics|docx|zip|csv))`")
    n_ok = 0; unknown = collections.defaultdict(set)   # a name: the files
    def check_sec(src, i, targets, sec, nth=None):
        nonlocal n_ok
        for t in targets:
            h = HEADS[t][0]
            if sec not in h: bad("%s line %d: %s has no %s", src, i, t, sec if "." in sec else "Section %s" % sec); continue
            if nth and items_in(t, sec) < int(nth): bad("%s line %d: %s %s has no item %s (only %d)", src, i, t, sec, nth, items_in(t, sec)); continue
            n_ok += 1
    for src, t in TEXT.items():
        for i, line in enumerate(t.split("\n"), 1):
            for m in R_FILE.finditer(line):
                tg = resolve(m[1], src)
                if not tg: unknown[m[1]].add(src); continue
                if m[2]:
                    secs = [m[2]] + [x[0] for x in re.finditer(r"\d+", m[3] or "")]
                    if m[4]: secs = [str(x) for x in range(int(m[2]), int(m[4]) + 1)]
                    for s in secs: check_sec(src, i, tg, s, m[5] if s == secs[-1] else None)
                else:
                    secs = [m[6]] + ([m[7]] if m[7] else [])
                    for s in secs: check_sec(src, i, tg, s, m[8] if s == secs[-1] else None)
            for m in R_PHASE.finditer(line):
                tg = phase_file(m[1])
                if not tg: bad("%s line %d: no file for %s %s", src, i, "Phase", m[1]); continue
                check_sec(src, i, tg, m[2], m[3])
            for m in R_STEP.finditer(line):
                tg = phase_file("0")   # kickoff step N is Section N of the Phase 0 guide
                if not tg: bad("%s line %d: no file for %s 0", src, i, "Phase"); continue
                check_sec(src, i, tg, m[1])
            for m in R_ANY.finditer(line):
                if "<" in m[1]: continue
                if not resolve(m[1], src): unknown[m[1]].add(src)
    if not n_ok: die("item 7 found no pointers to check; its patterns may be wrong")
    say("places checked: %d", n_ok)
    # pointers by position: adding an item before the one meant makes them point to the wrong place (template/AGENTS.md
    # Section 4). Wording that isn't a pointer goes on POSITION_ALLOW, after telling the owner; text in backticks doesn't
    # count. The changelog isn't checked: it records how things were in each version. The examples run first: if one
    # gives the wrong count, the run stops (not checked).
    POSITION = re.compile(r"上一条|下一条|最后一条|上一段|下一段|最后一段")
    POSITION_ALLOW = [
        "不写第几条、上一条、下一条、最后一条",   # template/AGENTS.md Section 4: the rule itself
        "按位置指的说法（上一条、下一条、最后一条",   # template/dev-docs/MAINTENANCE.md Section 5: the rule check, describing this
        "不按位置指（上一条、下一条、最后一条",   # kit/GENERATOR_PROMPT.md Section 6: this check, described
        "编号接着上一条",   # template/dev-docs/DECISIONS.md Section 1: numbers go on from the entry before; not a pointer
    ]
    POSITION_EXAMPLES = [("见本节最后一条", 1), ("照上一条做，再看下一段", 2), ("命令写在 `见下一条` 里", 0),
                         ("编号接着上一条，第一条是 1", 0), ("见“每次推送以后”那一条", 0)]
    def position_hits(line):   # the phrases found, each as the piece of line it was read from (text in backticks and POSITION_ALLOW taken out first)
        plain, at = str(line), list(range(len(line)))
        for m in reversed(list(re.finditer(r"`[^`\n]*`", plain))): del at[m.start():m.end()]
        for phrase in POSITION_ALLOW:   # as str.replace: left to right, not overlapping
            bare, k, out = "".join(plain[j] for j in at), 0, []
            while phrase:
                f = bare.find(phrase, k)
                if f < 0: break
                out.append((f, f + len(phrase))); k = f + len(phrase)
            for a, b in reversed(out): del at[a:b]
        bare = "".join(plain[j] for j in at)
        hits = []
        for m in POSITION.finditer(bare):
            a, b = at[m.start()], at[m.end() - 1] + 1
            hits.append(line[a:b] if b - a == m.end() - m.start() else m.group())
        return hits
    for sample, want in POSITION_EXAMPLES:
        if len(position_hits(sample)) != want:
            die("item 7, pointers by position: the example %r gives %d, not %d (look at POSITION and POSITION_ALLOW)", sample, len(position_hits(sample)), want)
    n_pos = 0
    for src, t in TEXT.items():
        if src == "kit/CHANGELOG.md": continue
        for i, line in enumerate(t.split("\n"), 1):
            n_pos += 1
            for w in position_hits(line):
                bad("%s line %d: \"%s\" points by position; write the first few words of the item meant (wording that isn't a pointer goes on POSITION_ALLOW in this script, after telling the owner)", src, i, w)
    say("pointers by position: %d lines checked (the changelog not checked)", n_pos)
    for name in sorted(unknown):
        look("file name not in the kit (made when the kit is used, or a wrong pointer?): %s <- %s", name, ", ".join(sorted(unknown[name]))[:100], about="file name not in the kit (made when the kit is used, or a wrong pointer?): %s <- %s" % (name, ", ".join(sorted(unknown[name]))))
    RES.went(n_pos)

    # ---------- item 8 ----------
    item("8", "sizes against the limits; how %s and placeholders are written", "fill-in notes")
    KB = 1000   # the limits of kit/GENERATOR_PROMPT.md Section 3 item 11; change both together
    CAPS = [(r"(^|/)HANDOFF\.md$", 15 * KB), (r"^phases/", 19 * KB), (r"^template/dev-docs/MAINTENANCE\.md$", 24 * KB), (r"^template/dev-docs/WORKFLOW\.md$", 24 * KB), (r"^template/dev-docs/TASKS\.md$", 21 * KB),
            (r"^template/dev-docs/CHECKUP\.md$", 23 * KB), (r"^template/", 20 * KB), (r"^LESSONS\.md$", 40 * KB), (r"^kit/GENERATOR_PROMPT\.md$", 23 * KB),
            (r"^owner/GLOSSARY\.md$", 27 * KB), (r"^owner/PRACTICE_RECORD\.md$", None), (r"^owner/", 18 * KB)]   # None: no limit; the first pattern that matches counts
    MUST_READ = ["template/AGENTS.md", "template/dev-docs/STATUS.md"]; MUST_READ_CAP = 17 * KB
    total = 0
    for rel in sorted(TEXT):
        n = len(TEXT[rel].encode("utf-8")); total += n
        cap = next((c for pat, c in CAPS if re.search(pat, rel)), None)
        say("%-46s %6d%s", rel, n, " / %d" % cap if cap else "")
        if cap and n > cap: bad("%s is over the limit: %d / %d", rel, n, cap)
    for pat, cap in CAPS:
        if cap and not any(re.search(pat, rel) for rel in TEXT): look("no file fits the pattern %s any more, so its limit, %d, holds for none: has the file another name now?", pat, cap)
    mr = [len(TEXT[f].encode("utf-8")) for f in MUST_READ if f in TEXT]
    if len(mr) == len(MUST_READ):
        say("the two must-read files of the template together: %d / %d", sum(mr), MUST_READ_CAP)
        if sum(mr) > MUST_READ_CAP: bad("the two must-read files together are over the limit: %d / %d", sum(mr), MUST_READ_CAP)
        elif sum(mr) * 10 > MUST_READ_CAP * 9: RES.note("the two must-read files together are past nine tenths of the limit: %d / %d; make room before adding more", sum(mr), MUST_READ_CAP)
    say("%d files, %d bytes", len(TEXT), total)
    # Everything a task of a project reads at its start: the files and sections that the table in template/AGENTS.md Section 8 marks
    # "任务开头", as tables.py reads it. The limit of the two must-read files doesn't see what is marked so in other files.
    # Needed as long as the template marks what is read at the start of a task.
    START_CAP = 32 * KB
    start, told, gone = tables.at_start(TEXT, MUST_READ)
    if gone == "sections": bad("the sections of %s are not numbered one by one: which one is Section 8, with the table of files, can't be told; every line of the file was read as if it were there", "template/AGENTS.md")
    if gone == "header": bad("%s Section 8 has no table headed %s: which lines say when a file is read can't be told, except for those marked as read at the start of a task", "template/AGENTS.md", "| 文件 | 什么时候读 |")
    for i, l, why, mark in told:
        if mark: bad("%s line %d: marked as read at the start of a task, but %s: %s", "template/AGENTS.md", i, why, l.strip()[:100])
        else: look("%s line %d: a line of the table of files that can't be read and isn't counted (it isn't marked as read at the start of a task): %s: %s", "template/AGENTS.md", i, why, l.strip()[:100])
    for f in MUST_READ:
        if None not in start.get(f, ()) and not any(mark and f[len("template/"):] in l for i, l, why, mark in told): bad("the table in %s Section 8 has no row saying %s is read at the start of every task", "template/AGENTS.md", f)
    def size(f, secs):   # of the whole file, or of these sections of it; the line end after a section belongs to it
        ls = TEXT[f].split("\n"); hs = tables.sections(ls); parts = [(0, len(ls))] if None in secs else [hs[x] for x in secs]
        return sum(len("\n".join(ls[x:y]).encode("utf-8")) + (y < len(ls)) for x, y in parts)
    sizes = [(f, size(f, secs)) for f, secs in start.items()]
    n_start = sum(n for _, n in sizes)
    say("everything a task reads at its start: %d / %d (%s)", n_start, START_CAP, "; ".join(["%s %d" % (f, n) for f, n in sizes]))
    if n_start > START_CAP: bad("everything a task reads at its start is over the limit: %d / %d", n_start, START_CAP)
    n_l = 0
    for rel in sorted(TEXT):
        t = TEXT[rel]; in_tpl = rel.startswith("template/")
        for i, l in enumerate(t.split("\n"), 1):
            n_l += 1
            if in_tpl and "填写说明" in l and not l.lstrip().startswith("> 填写说明："):
                bad("%s line %d: a %s is written as a quote line starting with \"%s\"", rel, i, "fill-in note", "> 填写说明：")
            if in_tpl and re.search(r"20\d\d-\d\d-\d\d", l): look("%s line %d: a date in the template's rules", rel, i)
        bare = re.sub(r"`[^`\n]*`", "", re.sub(r"(?ms)^```.*?^```", "", t))   # without code
        for m in re.finditer(r"<(?:[^<>\n]{1,40}|[A-Za-z/!?][^<>\n]{0,79})>", bare):   # a tag may be longer; "<10 ... >10" in a sentence is none
            bad("%s: placeholder %s not in backticks (angle brackets vanish on web pages and in Word)", rel, m[0])
    RES.went(total, n_l, len(sizes) == len(start), n_start or not start)   # no file read at the start: told above

    def unread(rel, table, what, head, lang=""):   # what stands beside a table that was read, and wasn't read with it
        for i in table.others: look("%s line %d%s: another table with as many cells as %s, headed %s, under the same heading; it was not read. Rows cut off from that one belong back to it, without an empty line between", rel, i, lang, what, head)
        if not table.at: look("%s%s: %s is not headed %s any more; only the lines whose first cell looks like one of its rows were read", rel, lang, what, head)
        unseen(rel, table, what, lang)
    def unseen(rel, table, what, lang=""):   # its rows that nobody sees
        for i in sorted(table.buried)[:1]: look("%s line %d%s: in %s, %d rows stand in a fenced block or in a comment, this one first: they are checked like the others, but whoever reads the page sees no table there", rel, i, lang, what, len(table.buried))

    unseen("template/AGENTS.md", tables.of_files(TEXT)[4], "the table of files")   # in item 8; what else is wrong with that table was told above

    # ---------- item 9 ----------
    item("9", "today's numbers: each \"%s\" matches the row of the table in %s Section 4 whose \"used in\" names that place, number and unit alike", "〔今天的数〕", "MAINTENANCE.md")
    MT = "template/dev-docs/MAINTENANCE.md"; mt = TEXT.get("template/dev-docs/MAINTENANCE.md", "").split("\n")
    rows4, odd, own4 = [], [], 0   # (key, what, now, tool, where) of each row; the lines that can't be read as one; how many of the rows are the table's own
    table4 = tables.find(mt, ("键", "什么数", "现在", "随工具变", "用在哪"), first=r"`\w+`")
    for i, l, c in table4.rows:
        if c and all(c[:5]) and re.fullmatch(r"`\w+`", c[0]): rows4.append((c[0].strip("`"), *c[1:5])); own4 += table4.its_own(i)
        else: odd.append((i, l))
    USED = re.compile(r"`([^`]+\.md)`(?: 第 (\d+) 节| 开头)?|第 (\d+) 节")
    def where_refs(where):   # what a "used in" cell names, part by part: [(file, section or None)], None for a part that names nothing
        found = [[m for m in USED.finditer(x) if m[1]] or ".md" not in x and [*USED.finditer(x)] or [None] for x in where.split("；")]   # a file without backticks is not looked for: the section of another file could be meant
        return [m and (m[1] or "dev-docs/MAINTENANCE.md", m[2] or m[3]) for ms in found for m in ms]
    def used_in(where):   # the places it names: [(file in the kit or None, section or None)]
        return [((resolve(r[0]) or [None])[0], r[1] or None) for r in where_refs(where) if r]
    def value(s):   # "5 x" -> ("5", "x"); a placeholder such as `<...>` stays whole
        s = s.strip()
        if re.match(r"`<[^`>]+>`$", s): return (s, "")
        m = re.match(r"([\d,]+(?:\.\d+)?) ?(\S*)", s)
        return (m[1].replace(",", ""), m[2]) if m else (s, "")
    SPOKEN_OF = re.compile("(?:数|大小|标|的)$")   # what stands before a mark that is only spoken of
    n9 = 0
    for rel, t in TEXT.items():
        h = HEADS[rel][0]; now_on = rel != "kit/CHANGELOG.md"   # what the changelog tells of older releases doesn't count as something found
        for i, line in enumerate(t.split("\n"), 1):
            read = set()
            for m in re.finditer(r"(?:(`<[^`>]+>`)|([\d,]+(?:\.\d+)?) ?([^\d\s〔，；。`]{0,4}))〔今天的数〕", line):
                n9 += now_on; read.add(m.end()); got = (m[1], "") if m[1] else (m[2].replace(",", ""), m[3])
                as_written = m[1] or (line[m.start(2):m.end(3)] if m.end(2) == m.start(3) else (m[2] + m[3]))   # the number and its unit, without a space between
                secs = {n for n, (a, b) in h.items() if a <= i - 1 < b}
                mine = [(key, now) for key, what, now, tool, where in rows4 if any(f == rel and (s is None or s in secs) for f, s in used_in(where))]
                same = [key for key, now in mine if value(now) == got]
                if same: say("%s line %d: %s -> %s", rel, i, as_written, ", ".join(same))
                elif not mine: bad("%s line %d: %s%s: no row of the table in %s Section 4 names this place under \"used in\"; add this file (and section) to the row this number belongs to", rel, i, as_written, "〔今天的数〕", "MAINTENANCE.md")
                else: bad("%s line %d: %s%s, but the row for this place says %s; write the number of the table here, or change the table first", rel, i, as_written, "〔今天的数〕", "; ".join(["%s %s" % (a, b) for a, b in mine]))
            for m in re.finditer("〔今天的数〕", line if now_on else ""):
                if m.end() not in read and not SPOKEN_OF.search(line[:m.start()]): look("%s line %d: what stands before this %s can't be read as a number, so it was compared with nothing: %s", rel, i, "〔今天的数〕", line[max(0, m.start() - 20):m.end()])
    for key, what, now, tool, where in rows4:
        if None not in where_refs(where) and not all(map(USED.fullmatch, where.split("；"))): look("table row %s, where it is used: there is more in it than %s, and only that was read: %s", key, "`文件.md` 第 N 节；第 N 节", where)
        for ref in where_refs(where):
            if ref is None and ".md" not in where: look("table row %s, where it is used: a part not written as %s, so it was not looked at: %s", key, "`文件.md` 第 N 节；第 N 节", where); continue
            if ref is None: bad("table row %s, where it is used: not written as %s: %s", key, "`文件.md` 第 N 节；第 N 节", where); continue
            f, s = ref; tg = resolve(f)
            t_key, t_file = key, f   # cells of the table as read on that row (a file the cell doesn't name: the kit's own)
            if not tg: bad("table row %s, where it is used: no file %s", t_key, t_file); continue
            if s and s not in HEADS[tg[0]][0]: bad("table row %s, where it is used: %s has no Section %s", t_key, t_file, s); continue
            body = TEXT[tg[0]]
            if s: h, lines = HEADS[tg[0]]; a, b = h[s]; body = "\n".join(lines[a:b])
            n = re.match(r"([\d,]+(?:\.\d+)?)", now.strip()); n = n[1] if n else "@@"
            if key not in body and "第 4 节" not in body and n not in body:
                look("table row %s (%s) says it is used in %s%s; no key, number, or pointer to Section 4 there", t_key, what.strip(), t_file, " Section %s" % s if s else "")
    # the mark or the table written another way would leave this item nothing to check, and it would say nothing; items 11 and 12 the same
    if not own4 or not n9: die("item 9 found no number marked \"%s\" or no row in the table; its patterns may be wrong: the table is headed %s", "〔今天的数〕", "| 键 | 什么数 | 现在 | 随工具变 | 用在哪 |")
    for i, l in odd: bad("%s line %d: a line of the table of numbers that is not written as %s, with something in each: %s", MT, i, "| `键` | 什么数 | 现在 | 随工具变 | 用在哪 |", l.strip()[:100])
    unread(MT, table4, "the table of numbers", "| 键 | 什么数 | 现在 | 随工具变 | 用在哪 |")
    say("table rows: %d", len(rows4))
    RES.went(1)

    # ---------- item 10 ----------
    item("10", "equality and respect: words that may be a problem (listed, for people to look at)")
    EQ = re.compile(r"国旗|旗子|[他她]们?(?!人)|男|女(?!儿)|先生|女士|黑名单|白名单|master|slave|主从|正常人|残疾|外国|洋|西方|东方|中国|美国|日本|韩国|欧洲|台湾|香港|俄|印度|穷|富")
    n_l = 0
    for rel, t in TEXT.items():
        for i, l in enumerate(t.split("\n"), 1):
            n_l += 1
            for m in EQ.finditer(l):
                if m[0] in ("他", "他们") and "其他" in l[max(0, m.start() - 1):m.end()]: continue
                look("%s line %d \"%s\": %s", rel, i, m[0], l[max(0, m.start() - 12):m.end() + 12].strip())
    RES.went(n_l)

    # ---------- item 11 ----------
    def status_key(value):
        return (value or "empty"), not value   # a cell that says "empty" isn't an empty one

    def status_counts(counts):
        return ", ".join(["%s %d" % (label, n) for (label, _), n in counts.items()])

    item("11", "practice record: rows by status, the status column empty in every row; nothing in the body marked \"%s\" (listed, for people to look at)", "not tried")
    kinds = collections.Counter(); odd = []; own = 0
    record = tables.find(TEXT.get("owner/PRACTICE_RECORD.md", "").split("\n"), ("编号", "做法", "在哪", "哪一种"), first="[0-9]+", only=True)
    for n, l, c in record.rows:
        if not c or not re.fullmatch(r"\d+", c[0]) or not c[1]: odd.append((n, l)); continue
        kinds[status_key(c[3])] += 1; own += record.its_own(n)
        if c[3]: bad("practice record row %s: the status column is not empty (%s)", c[0], c[3])
    if not own: die("item 11 found no rows in the practice record; its patterns may be wrong: the table is headed %s", "| 编号 | 做法 | 在哪 | 哪一种 |")
    for n, l in odd: bad("practice record line %d: a line of the table that is not written as %s, with a number and a practice: %s", n, "| 编号 | 做法 | 在哪 | 哪一种 |", l.strip()[:100])
    unread("owner/PRACTICE_RECORD.md", record, "the practice record", "| 编号 | 做法 | 在哪 | 哪一种 |")
    say("practice record: %d rows (%s)", sum(kinds.values()), status_counts(kinds))
    NOT = re.compile(r"没试过|还没试|没有试过|未验证|没验证过|没做过"); n_l = 0
    for rel, t in TEXT.items():
        if rel == "owner/PRACTICE_RECORD.md": continue
        for i, l in enumerate(t.split("\n"), 1):
            m = NOT.search(l); n_l += 1
            if m: look("%s line %d has \"%s\": %s", rel, i, m[0], l.strip()[:70])
    RES.went(n_l)

    # ---------- item 12 ----------
    item("12", "each optional section has one row in the switch table; walking through %s finds nothing missing or left over", "HANDOFF")
    opts, odd_heads = [], []
    for rel, t in TEXT.items():
        what = tables.kinds(t.split("\n")) if "备选" in t else ()
        for n, l in enumerate(t.split("\n"), 1):
            m = re.match(r"^(##|###) (\d+(?:\.\d+)?)[. ] ?(.*（备选：.*）)", l)
            if m: opts.append((rel, m[2], m[3]))   # the file, the section number, its title
            elif "备选" in l and l.lstrip(" >").startswith("#") and not what[n - 1]: odd_heads.append((rel, n, l))
    switches = tables.find(mt, ("开关（在哪）", "什么样的项目才开", "开了花什么", "不开少什么", "现在"), first=r".*（[^（）]*[0-9][^（）]*）"); odd = [(i, l) for i, l, c in switches.rows if not c]; sw_rows = [c[0] for i, l, c in switches.rows if c]   # the first cell of each row
    if not opts or not any(c and switches.its_own(i) for i, _, c in switches.rows): die("item 12 found no optional section or no row in the switch table; its patterns may be wrong: the table is headed %s, and a section is optional when its heading is written as %s", "| 开关（在哪） | 什么样的项目才开 | 开了花什么 | 不开少什么 | 现在 |", "## N. 标题（备选：什么样的项目才开）")
    point = collections.defaultdict(list); plain = []
    for first in sw_rows:
        refs = [(resolve(m[1])[0] if resolve(m[1]) else m[1], m[2] or m[3])
                for m in re.finditer(r"`([^`]+\.md)` ?(?:第 (\d+) 节|(\d+\.\d+))", first)]
        refs += [("template/dev-docs/MAINTENANCE.md", m[1]) for m in re.finditer(r"（第 (\d+) 节）", first)]
        for x in refs: point[x].append(first.split("（")[0])   # the row's name
        if not refs: plain.append(first)
    for rel, s, title in opts:
        k = point.get((rel, s), [])
        if len(k) != 1: bad("optional %s %s \"%s\" has %d rows in the switch table", rel, s, title[:20], len(k))
    optset = {(r, s) for r, s, _ in opts}
    for (rel, s), names in point.items():
        if (rel, s) not in optset:
            look("switch table row points to a section that is not optional: %s -> %s %s", ", ".join(names), rel, s)
    for p in plain: look("switch table row points to no section: %s", p)
    for rel, n, l in odd_heads:
        if re.search(r"[（(【\[] *备选", l): bad("%s line %d: the heading of an optional section that is not written as %s: %s", rel, n, "## N. 标题（备选：什么样的项目才开）", l.strip()[:100])
        else: look("%s line %d: a heading that says %s; if this section is only for some projects, write it as %s: %s", rel, n, "备选", "## N. 标题（备选：什么样的项目才开）", l.strip()[:100])
    unread(MT, switches, "the switch table", "| 开关（在哪） | 什么样的项目才开 | 开了花什么 | 不开少什么 | 现在 |")
    for i, l in odd: bad("%s line %d: a line of the switch table that is not written as %s: %s", MT, i, "| 开关（在哪） | 什么样的项目才开 | 开了花什么 | 不开少什么 | 现在 |", l.strip()[:100])
    say("optional sections %d; switch table rows %d", len(opts), len(sw_rows))
    n_named = 0
    for rel in ("existing/HANDOFF.md", "new/HANDOFF.md"):
        for m in R_ANY.finditer(TEXT.get(rel, "")):
            nm = m[1]; n_named += nm.startswith(("phases/", "owner/", "kit/"))
            if "<" in nm or resolve(nm): continue
            if nm.startswith(("phases/", "owner/", "kit/")): bad("%s names %s, which the kit doesn't have", rel, nm)
    if not n_named and ("existing/HANDOFF.md" in TEXT or "new/HANDOFF.md" in TEXT): die("item 12 found no file of %s in backticks in the two %s files; its patterns may be wrong", ", ".join([x for x in ("phases/", "owner/", "kit/")]), "HANDOFF")
    LEFT = re.compile(r"(建好以后|照样板建好|用不上的|不开的).{0,12}(删|拿掉)|示例|样例|（例）|XXX|\bTODO\b(?!\.md)|待填"); n_l = 0
    for rel, t in TEXT.items():
        if not rel.startswith("template/"): continue
        for i, l in enumerate(t.split("\n"), 1):
            n_l += 1
            if l.lstrip().startswith("> 填写说明："): continue
            if LEFT.search(l): look("%s line %d (not a %s; looks like something users must delete): %s", rel, i, "fill-in note", l.strip()[:80])

    # the minimal set (HANDOFF Section 4): how many places point to files only the full set has, counted against what HANDOFF says
    LITE_KEEP = ("template/AGENTS.md", "template/dev-docs/STATUS.md")   # the two files the minimal set copies (owner/ is copied as it is)
    def lite_places():
        """Lines of the two files that point to a template file the minimal set does not copy. Not counted: fill-in notes,
        the table in AGENTS.md Section 8 and STATUS Section 4 (HANDOFF Section 4 deals with those two on their own)."""
        out = {}
        for rel, sec, rows_only in (("template/AGENTS.md", "8", True), ("template/dev-docs/STATUS.md", "4", False)):
            h, lines = HEADS.get(rel, ({}, [])); a, b = h.get(sec, (0, 0)); hits = []
            for i, l in enumerate(lines):
                if (a <= i < b and (l.startswith("|") or not rows_only)) or l.lstrip().startswith("> 填写说明"): continue
                tg = [x for m in R_ANY.finditer(l) for x in resolve(m[1], rel)]
                if any(x.startswith("template/") and x not in LITE_KEEP for x in tg):
                    hits.append((i + 1, {n for n, (p, q) in h.items() if p <= i < q}))
            out[rel] = hits
        return out
    lp = lite_places(); ag, st = lp["template/AGENTS.md"], lp["template/dev-docs/STATUS.md"]
    counted = (len(ag), sum(1 for i, s in ag if "6" in s), len(st))
    for rel in ("existing/HANDOFF.md", "new/HANDOFF.md"):
        m = re.search(r"`AGENTS\.md` (\d+) 处，其中第 6 节 (\d+) 处；`dev-docs/STATUS\.md` (\d+) 处", TEXT.get(rel, ""))
        if not m: bad("%s Section 4: the sentence saying how many places point to files only the full set has was not found", rel); continue
        raw = tuple(m[i] for i in (1, 2, 3))
        said = tuple(map(int, raw))
        shown_said = tuple(str(n) for n, part in zip(said, raw))
        if said != counted: bad("%s Section 4 says %s %s (Section 6: %s), %s %s; the template has %s %d (Section 6: %d), %s %d: %s lines %s; %s lines %s", rel, "AGENTS.md", shown_said[0], shown_said[1], "STATUS.md", shown_said[2], "AGENTS.md", counted[0], counted[1], "STATUS.md", counted[2], "AGENTS.md", ", ".join(["%d" % i for i, _ in ag]), "STATUS.md", ", ".join(["%d" % i for i, _ in st]))
    say("minimal set: places that point to files only the full set has: %s %d (Section 6: %d), %s %d", "AGENTS.md", counted[0], counted[1], "STATUS.md", counted[2])
    RES.went(n_l)

    # ---------- item 13 ----------
    item("13", "the example in the repository keeps up with the template (%s)", "examples/README.md")
    if EX_GONE:   # no example or no home page in this copy: the other items stand, this one isn't checked, and the run doesn't end with 0
        say("not checked: %s isn't there", ", ".join([x for x in EX_GONE]))
        RES.undone("item 13")
        finish("stopped, item 13 not checked: %s isn't there; the other items were checked, see above", ", ".join([x for x in EX_GONE]))
    # The example (in the repository only, not in the packages; read at the start, with the home page) shows four files of
    # a made-up project some weeks after kickoff, each in a part "## N. <title>" (numbered from 1, in order) with one
    # fenced block (``` or ~~~); the path in the title says which: dev-docs/STATUS.md, an entry of
    # dev-docs/DECISIONS.md, a keep-list in notes/keep-lists/, and a task handoff file
    # notes/archive/<task>-handoff-<n>.md, each once. Against the template:
    # - STATUS.md: the title and the "## " headings (any other line starting "#" is read as a line). A line with a label (the words before the first colon) and no date at
    #   its end (〔年-月-日〕) is one of the template's lines: its label and its words must be the template's, numbers
    #   aside but not the sections it points to. A line with neither a label nor a date is one of the template's lines
    #   word for word, numbers aside. A note in brackets on a line of its own is skipped. A dated line is the project's own,
    #   a value it filled in too. If its words are a template line's, it must point where that line does; if only the words
    #   after its label are near (difflib 0.75), it is a LOOK: a copied line that got a date and a value filled in into
    #   the template's words look the same. Template lines with a label the example doesn't show are listed, not counted.
    # - the decision: its start and date as in the format in DECISIONS.md Section 2; its fields, split after each
    #   sentence; a field with a label starts with that label or with the words the format quotes for it; the last field
    #   may be left out where the format says it is written only sometimes.
    # - a keep-list, and the one copied at the top of the handoff file: the title (first in the keep-list's own part), the
    #   "## " headings, and the bold headings of notes/keep-lists/EXAMPLE.md that aren't placeholders; every item starts
    #   with a bold heading.
    # - the handoff file: the section of dev-docs/TASKS.md that names "-handoff-" names the handoff file and `notes/archive/`
    #   in one part of a sentence (no comma, period, semicolon, question or exclamation mark between, except inside
    #   backticks or brackets, whose words are still read; in English one followed by a letter, a digit or a path's
    #   slash, as in "1.5" or "./", doesn't count, and an ellipsis or a full-width mark does), and that part doesn't
    #   take it back: not with "not" before a word for moving or before the handoff file itself
    #   (不, 没, 未, 勿, 无需, 无须 or 别, a few characters (no closing bracket) or a 把 phrase, before
    #   移, 放, 挪, 搬, 进, 归档 or 存; 不含交接文件, 交接文件除外),
    #   nor by naming another backticked folder on the way (one it comes from is fine) or taking it out of
    #   `notes/archive/`; only its title and one heading come before the keep-list copied at its top.
    # - what it points to: files and sections read as item 7 reads them (a section named in a way they can't read is a
    #   FIX); backticked paths: the kit's files and folders must exist, or be named in the template for a folder. The
    #   made-up project's own, when the kit has no such file: a name shaped like a keep-list (notes/keep-lists/<name>.md)
    #   or a handoff file (notes/<task>-handoff-<n>.md, or in notes/archive/), with its sections; a path whose top folder
    #   isn't one of the kit's or close to one (difflib 0.8: a close one is a FIX, a typo); a file the kit doesn't have in
    #   a folder the template names but holds none of the kit's files in. A name without a folder is checked only when it
    #   ends in .md. The home page headings it names in quotes.
    # - privacy: the example as item 4 checks the set; the home page for the fixed words and the personal items only (it
    #   names the repository, its license holder, and the tools its credits thank, which a word list may hold).
    # - examples/ holds only README.md and README.en.md, and no folders.
    # Not checked: whether the made-up content still reads right; a template line moved to another section or repeated.
    import difflib
    EX_LINES = EX.lstrip("\ufeff").split("\n")
    EX_N = collections.Counter()
    EX_SEP, EX_SEP_RX, EX_DATE_END = '：', re.compile('：|:(?![/\\\\])'), re.compile('〔\\d{4}-\\d{2}-\\d{2}〕$')
    EX_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")

    def ex_fences(lines):
        """[(opening, closing)]: the indexes of each fenced block's fences; closing is None for a block left open."""
        out, i = [], 0
        while i < len(lines):
            m = EX_FENCE.match(lines[i])
            if not m or (m[1][0] == "`" and "`" in m[2]): i += 1; continue
            j = i + 1
            while j < len(lines):
                m2 = EX_FENCE.match(lines[j])
                if m2 and m2[1][0] == m[1][0] and len(m2[1]) >= len(m[1]) and not m2[2].strip(): break
                j += 1
            out.append((i, j if j < len(lines) else None)); i = j + 1
        return out

    def ex_outside(lines):   # the lines outside fenced blocks
        inside = set()
        for a, b in ex_fences(lines): inside.update(range(a, (len(lines) - 1 if b is None else b) + 1))
        return [l for i, l in enumerate(lines) if i not in inside]

    def ex_block(lines):   # the lines of the first fenced block, or None
        f = ex_fences(lines)
        return lines[f[0][0] + 1:f[0][1]] if f and f[0][1] is not None else None

    def ex_tpl(r): return TEXT[r].lstrip("\ufeff").split("\n")   # a file of the set, as lines; a byte order mark taken off

    def ex_parts(lines):
        """[(number, title, index, [(index of its first line, lines)])] for each part heading "## N. <title>" outside
        fenced blocks, with the fenced blocks under it; and whether a fenced block is left open."""
        fences = ex_fences(lines); starts = dict(fences); parts, i = [], 0
        while i < len(lines):
            if i in starts:
                b = len(lines) if starts[i] is None else starts[i]
                if parts: parts[-1][3].append((i + 1, lines[i + 1:b]))
                i = b + 1; continue
            if lines[i].startswith("## "):
                m = re.match(r"^## (\d+)\. (.+?)\s*$", lines[i])
                if m: parts.append((m[1], m[2], i, []))
                else: bad("%s line %d: %r isn't a part heading \"## N. <title>\"", EX_NAME, i + 1, lines[i].strip())
            i += 1
        if [p[0] for p in parts] != [str(k) for k in range(1, len(parts) + 1)]:
            bad("%s: the parts are numbered %s; they go 1, 2, 3 and on, in order", EX_NAME, ", ".join([p[0] for p in parts]))
        return parts, any(b is None for _, b in fences)

    def ex_heads(lines): return [l.rstrip() for l in lines if l.startswith("## ")]
    def ex_norm(s): return re.sub(r"\d+", "#", s.strip())
    def ex_pkey(p): return tuple("" if v is None else str(v) for v in p)   # pointers with and without an item number sort together
    EX_NOTE = re.compile(r"^[（(].*[）)]$")   # a note in brackets on a line of its own, such as the one for the lines left out

    def ex_label(l):
        """The words before the first colon of a line ("- " taken off), when they are a few words, not a sentence; a colon
        in backticks doesn't count."""
        s = l.strip()
        if s.startswith("- "): s = s[2:]
        m = EX_SEP_RX.search(re.sub(r"`[^`]*`", lambda x: "x" * len(x[0]), s))
        if not m or m.start() == 0: return None
        k = s[:m.start()]
        return None if re.search(r"[。；]|\. |; ", k) else k

    def ex_after(l):   # the words after the label and its colon (the whole line without "- " when it has no label)
        x, s = ex_label(l), l.strip()
        if s.startswith("- "): s = s[2:]
        return s[len(x):].lstrip('：' + ": ") if x else s

    def ex_ptrs(line):   # the pointers in a line, read as item 7 reads the set: (kind, name, section, item)
        out = []
        for m in R_FILE.finditer(line):
            if m[2]:
                secs = [m[2]] + [x[0] for x in re.finditer(r"\d+", m[3] or "")]
                if m[4]: secs = [str(x) for x in range(int(m[2]), int(m[4]) + 1)]
                out += [("file", m[1], s, m[5] if s == secs[-1] else None) for s in secs]
            else:
                secs = [m[6]] + ([m[7]] if m[7] else [])
                out += [("file", m[1], s, m[8] if s == secs[-1] else None) for s in secs]
        out += [("phase", m[1], m[2], m[3]) for m in R_PHASE.finditer(line)]
        return out + [("phase", "0", m[1], None) for m in R_STEP.finditer(line)]
    EX_PTR_RX = (R_FILE, R_PHASE, R_STEP)
    EX_SECWORD = re.compile('第 ?\\d+(?:、\\d+)*(?: ?到 ?\\d+)? ?节')

    def ex_status(no, at, block):
        r = "template/dev-docs/STATUS.md"
        if r not in TEXT: bad("%s part %s shows %s; the template has none", EX_NAME, no, "dev-docs/STATUS.md"); return
        tl = [l for l in ex_outside(ex_tpl(r)) if l.strip() and not l.startswith(">")]
        t_title = next((l.rstrip() for l in tl if l.startswith("# ")), None)
        tk = next((k for k, l in enumerate(block) if l.startswith("# ")), None)
        got = None if tk is None else block[tk].rstrip()
        if got != t_title:
            if got is not None and t_title is None: bad("%s line %d: title %r; the template's is None", EX_NAME, at + tk + 1, got)
            elif got is not None: bad("%s line %d: title %r; the template's is %r", EX_NAME, at + tk + 1, got, t_title)
            else: bad("%s part %s: no line starting \"# \" (the title); the template's title is %r", EX_NAME, no, t_title)
        if ex_heads(block) != ex_heads(tl): bad("%s part %s: headings %s; the template's are %s", EX_NAME, no, repr([l.rstrip() for l in block if l.startswith("## ")]), repr([*ex_heads(tl)]))
        fixed, fixed_l = {}, {}   # a label: the template's line with it (stripped), and that line as it is
        for l in tl:
            x = ex_label(l)
            if x and x not in fixed: fixed[x], fixed_l[x] = l.strip(), l
        if not fixed: die("item 13: the template's %s has no line with a label to compare with; the check may need updating", "dev-docs/STATUS.md")
        seen, whole = set(), {ex_norm(l): l.strip() for l in tl if not (l.startswith("## ") or l.rstrip() == t_title)}
        for k, l in enumerate(block):
            x, lno, s = ex_label(l), at + k + 1, l.strip()
            if not s or k == tk or l.startswith("## ") or EX_NOTE.match(s): continue   # the title and headings are compared above
            if EX_DATE_END.search(l.rstrip()):   # the project's own line, or a value it filled in
                EX_N["own"] += 1
                if x: seen.add(x)
                body = l.rstrip()[:EX_DATE_END.search(l.rstrip()).start()].strip()
                if x in fixed and ex_norm(body) == ex_norm(fixed[x]):   # the template's line with a date: it points where that line does
                    if collections.Counter(ex_ptrs(body)) != collections.Counter(ex_ptrs(fixed[x])):
                        bad("%s line %d: the line starting %r points to %s; the template's line points to %s", EX_NAME, lno, x, sorted(ex_ptrs(body), key=ex_pkey), sorted(ex_ptrs(fixed[x]), key=ex_pkey))
                elif not x and ex_norm(body) in whole:   # a template line without a label, with a date: it points where that line does
                    w = whole[ex_norm(body)]
                    if collections.Counter(ex_ptrs(body)) != collections.Counter(ex_ptrs(w)):
                        bad("%s line %d: the line points to %s; the template's line points to %s", EX_NAME, lno, sorted(ex_ptrs(body), key=ex_pkey), sorted(ex_ptrs(w), key=ex_pkey))
                elif x in fixed and difflib.SequenceMatcher(None, ex_norm(ex_after(body)), ex_norm(ex_after(fixed[x])), autojunk=False).ratio() >= 0.75:
                    look("%s line %d: the line starting %r has a date at its end, so it is read as the project's own, but its words after the label are nearly the template's %r: if it is that line, take the date off and copy the template's words", EX_NAME, lno, x, fixed[x])
                continue
            if not x:   # no label: one of the template's lines word for word (numbers aside)
                if ex_norm(s) not in whole: bad("%s line %d: a line with no date at its end and no label should be one of the template's lines (numbers aside); none reads %r", EX_NAME, lno, s[:60]); continue
                EX_N["status"] += 1
                w = whole[ex_norm(s)]
                if collections.Counter(ex_ptrs(s)) != collections.Counter(ex_ptrs(w)):
                    bad("%s line %d: the line points to %s; the template's line points to %s", EX_NAME, lno, sorted(ex_ptrs(s), key=ex_pkey), sorted(ex_ptrs(w), key=ex_pkey))
                continue
            if x in fixed:
                seen.add(x); EX_N["status"] += 1
                if ex_norm(l) != ex_norm(fixed[x]): bad("%s line %d: the line starting %r isn't worded as in the template (numbers aside): %r; if the project changed it, put the date at its end (%s)", EX_NAME, lno, x, fixed[x], '〔年-月-日〕')
                elif collections.Counter(ex_ptrs(l)) != collections.Counter(ex_ptrs(fixed[x])):
                    bad("%s line %d: the line starting %r points to %s; the template's line points to %s", EX_NAME, lno, x, sorted(ex_ptrs(l), key=ex_pkey), sorted(ex_ptrs(fixed[x]), key=ex_pkey))
                continue
            near = max(fixed.values(), key=lambda y: difflib.SequenceMatcher(None, ex_norm(l), ex_norm(y), autojunk=False).ratio())
            close = difflib.SequenceMatcher(None, ex_norm(l), ex_norm(near), autojunk=False).ratio() >= 0.6
            bad("%s line %d: the line starting %r has no date at its end (%s), so it should be one of the template's lines, but no line of the template starts so%s", EX_NAME, lno, x, '〔年-月-日〕', "; the nearest: %r" % near if close else "")
        if not EX_N["status"]: bad("%s part %s: none of the template's lines is shown (a line without a date at its end)", EX_NAME, no)
        left = [x for x in fixed if x not in seen]
        if left: say("part %s: template lines with a label the example doesn't show (not checked): %s", no, "; ".join(left))

    EX_FIELDS = re.compile('(?<=。)\\s*·\\s*')
    def ex_fields(l):   # an entry: its start up to the date, then its fields, split after each sentence
        head, sep, rest = l.partition(" · ")
        if not sep: return [l]
        out, pos = [], 0
        for m in EX_FIELDS.finditer(rest): out.append(rest[pos:m.start()]); pos = m.end()   # as EX_FIELDS.split, each piece keeping where it was read
        return [head] + [x.strip() for x in out + [rest[pos:]]]

    def ex_decision(no, at, block):
        r = "template/dev-docs/DECISIONS.md"
        if r not in TEXT or "2" not in HEADS[r][0]: bad("%s part %s shows a decision; the template has no %s Section 2 to compare with", EX_NAME, no, "DECISIONS.md"); return
        a, b = HEADS[r][0]["2"]
        fmt = [l for l in (ex_block(ex_tpl(r)[a:b]) or []) if l.startswith("- **")]
        if len(fmt) != 1: die("item 13: %s Section 2 has no one-line format in a fenced block; the check may need updating", "DECISIONS.md")
        fmt = fmt[0]; m = re.match(r"^- \*\*(.+?) (\S+)\*\* (\S+) · ", fmt)
        if not m: die("item 13: the format in %s Section 2 doesn't start \"- **<word> <number>** <date> · \"; the check may need updating", "DECISIONS.md")
        es = [(k, l) for k, l in enumerate(block) if l.startswith("- **")]
        if len(es) != 1: bad("%s part %s: one entry expected, found %d", EX_NAME, no, len(es)); return
        k, e = es[0]; lno = at + k + 1
        date = re.escape(m[3])
        for w, rx in [('年', '\\d{4}'), ('月', '\\d{2}'), ('日', '\\d{2}')]: date = date.replace(re.escape(w), rx)
        if not re.match(r"^- \*\*" + re.escape(m[1]) + r" \d+\*\* " + date + " · ", e):
            bad("%s line %d: the entry doesn't start like the format in %s Section 2: %r", EX_NAME, lno, "DECISIONS.md", fmt[:fmt.index(" · ") + 3])
        tf, ef = ex_fields(fmt), ex_fields(e)
        opt = '才写' in tf[-1]
        if len(ef) != len(tf) and not (opt and len(ef) == len(tf) - 1):
            bad("%s line %d: %d fields; the format in %s Section 2 has %d%s", EX_NAME, lno, len(ef), "DECISIONS.md", len(tf), " (the last may be left out)" if opt else "")
        for i, (x, y) in enumerate(zip(tf, ef)):
            EX_N["fields"] += 1
            lab = ex_label(x) if i else None
            if not lab: continue
            alts = [lab + EX_SEP] + [q[1] for q in re.finditer('“([^”]+)”', x)]
            if not any(y.startswith(z) for z in alts): bad("%s line %d: field %d should start %s, as in the format", EX_NAME, lno, i + 1, " or ".join(["%r" % z for z in alts]))

    EX_KEEP = "template/notes/keep-lists/EXAMPLE.md"
    EX_KEEP_B = ex_block(ex_tpl(EX_KEEP)) if EX_KEEP in TEXT else None
    EX_KEEP_PRE = re.match(r"^(# .+? · )", next((l for l in EX_KEEP_B or [] if l.startswith("# ")), ""))
    if not EX_KEEP_PRE: bad("the template's %s has no keep-list title \"# ... · ...\" in a fenced block; the example's keep-lists aren't compared", EX_KEEP)
    EX_BOLD = re.compile(r"^- \*\*(.+?)\*\*(?:" + '：|:(?![/\\\\])' + ")")
    def ex_sections(lines):   # [(heading, [(index, line)])] under each "## " heading
        out = []
        for k, l in enumerate(lines):
            if l.startswith("## "): out.append((l.rstrip(), []))
            elif out: out[-1][1].append((k, l))
        return out
    EX_KEEP_FIXED = {h: [m[1] for _, l in items for m in [EX_BOLD.match(l)] if m and not m[1].startswith('（')]
                     for h, items in ex_sections(EX_KEEP_B or [])}

    def ex_keeplist(where, at, lines, whole):
        """The keep-list in lines: a title starting as in EX_KEEP's block, then its headings and its bold headings; with
        whole False, only as many sections as the template's (a handoff file goes on after the copy)."""
        if not EX_KEEP_PRE: return None
        i = next((k for k, l in enumerate(lines) if l.startswith(EX_KEEP_PRE[1])), None)
        if i is None: bad("%s %s: no keep-list title starting %r", EX_NAME, where, EX_KEEP_PRE[1]); return None
        want, secs = ex_heads(EX_KEEP_B), ex_sections(lines[i + 1:])
        if not whole: secs = secs[:len(want)]
        if [h for h, _ in secs] != want: bad("%s %s: keep-list headings %s; the template's are %s", EX_NAME, where, repr([h for h, _ in secs]), repr([*want]))
        for h, items in secs:
            got = []
            for k, l in items:
                if not l.startswith("- "): continue
                m = EX_BOLD.match(l)
                if m: got.append(m[1]); EX_N["labels"] += 1
                else: bad("%s line %d: a keep-list item starts with a bold heading of a few words", EX_NAME, at + i + k + 2)
            for x in EX_KEEP_FIXED.get(h, []):
                if x not in got: bad("%s %s: under %r, no item with the template's bold heading %r", EX_NAME, where, h, x)
        return i

    EX_MARKS = r"[，。；？！,.;?!…]"   # the marks that end a part of a sentence, in either language
    def ex_mask(l):   # in backticks and brackets those marks become spaces and the words stay; `notes/archive/` is kept
        l = re.sub("[\ue000-\ue002]", " ", l).replace("`notes/archive/`", "\ue000")
        l = re.sub(r"`[^`\n\ue000]*`", lambda m: re.sub(EX_MARKS, " ", m[0]), l)   # a stray backtick doesn't reach across the folder
        while True:   # brackets inside brackets: the innermost first, hidden so that the one around it matches next
            new = re.sub(r"（[^（）\n]*）|\([^()\n]*\)", lambda m: "\ue001" + re.sub(EX_MARKS, " ", m[0][1:-1]) + "\ue002", l)
            if new == l: return l.replace("\ue001", "(").replace("\ue002", ")").replace("\ue000", "`notes/archive/`")
            l = new

    def ex_moves(l):   # a part of a sentence says the handoff file goes into `notes/archive/` and doesn't take it back
        s = ex_mask(l)
        for m in re.finditer('交接文件[^，。；？！\\n]*?`notes/archive/`', s):
            start = max([b.end() for b in re.finditer('[，。；？！]', s) if b.end() <= m.start()] or [0])
            if re.search('(?:不(?![仅但只光单止久])|没|未|勿|无需|无须|(?<![分类区特个级差识辨性派告离])别(?![的处人忘]))再?[^，。；？！\\n)）]{0,2}?再?(?:把[^，。；？！\\n]{0,8}?)?(?:移|放|挪|搬|进|归档|存(?!在))|不(?:含|包括|算|是)交接文件|交接文件除外', s[start:m.end()]): continue   # said with "not"
            if re.search('(?:从|[移搬挪拿取]出)$', s[:m.end() - len("`notes/archive/`")].rstrip()): continue   # taken out of it
            mid = s[m.start():m.end() - len("`notes/archive/`")]
            other = [f for f in re.finditer(r"`[^`\n]*/`", mid) if not re.search('(?:从|[移搬挪拿取]出)$', mid[:f.start()].rstrip())]
            if not other: return True   # no other backticked folder for it on the way (one it comes from is fine)
        return False

    def ex_handoff(no, at, block):
        r = "template/dev-docs/TASKS.md"
        if r not in TEXT: bad("%s part %s shows a handoff file; the template has no %s to say how they are named", EX_NAME, no, "dev-docs/TASKS.md")
        else:
            h, tl = HEADS[r]; named = [j for j, l in enumerate(tl) if "-handoff-" in l]
            secs = {max(((a, b) for a, b in h.values() if a <= j < b), key=lambda s: s[0], default=(0, len(tl))) for j in named}
            if not named or any(not any(ex_moves(l) for l in tl[a:b]) for a, b in secs):
                bad("%s part %s: the template's %s doesn't say, in the section that names \"%s\", in one part of a sentence that the handoff file goes to `%s` (one with \"not\", with another folder for it on the way, or that takes it out of the folder doesn't count); see where it puts them now and change the example, or, if it still says so in other words, update the check", EX_NAME, no, "dev-docs/TASKS.md", "-handoff-", "notes/archive/")
        if not block or not block[0].startswith("# "): bad("%s line %d: the handoff file doesn't start with its title", EX_NAME, at + 1)
        i = ex_keeplist("part %s (the keep-list copied at its top)" % no, at, block, False)
        before = [l for l in (block[1:i] if i is not None else []) if l.strip()]
        if len(before) > 1 or (before and not before[0].startswith("## ")):
            bad("%s part %s: the keep-list isn't copied at the top (only one heading may come before it)", EX_NAME, no)

    EX_P = r"(?<![A-Za-z0-9_./-])%s(?![A-Za-z0-9_./-])"
    EX_KINDS = [("dev-docs/STATUS.md", EX_P % r"dev-docs/STATUS\.md"), ("an entry of dev-docs/DECISIONS.md", EX_P % r"dev-docs/DECISIONS\.md"),
                ("a keep-list in notes/keep-lists/", EX_P % r"notes/keep-lists/[^\s/`]+\.md"),
                ("a task handoff file in notes/archive/", EX_P % r"notes/archive/[^\s/`]+-handoff-\d+\.md")]
    EX_OWN_PAT = r"notes/keep-lists/[^\s/`]+\.md|notes/(?:archive/)?[^\s/`]+-handoff-\d+\.md"   # shaped like a keep-list or a handoff file
    def ex_is_own(name):   # the made-up project's own file: not one the kit has
        return not resolve(name) and (name in ex_own or bool(re.fullmatch(EX_OWN_PAT, name)))
    EX_PARTS, ex_open = ex_parts(EX_LINES)
    if ex_open: bad("%s: a fenced block isn't closed", EX_NAME)
    ex_seen, ex_own = set(), set()
    for no, title, at, blocks in EX_PARTS:
        hits = [(what, m) for what, rx in EX_KINDS for m in [re.search(rx, title)] if m]
        if len(hits) != 1: bad("%s line %d: the title %r doesn't say which one of the template's files it shows", EX_NAME, at + 1, title); continue
        what, m = hits[0]
        if what in ex_seen: bad("%s line %d: a second part showing %s", EX_NAME, at + 1, what)
        ex_seen.add(what)
        if what in (EX_KINDS[2][0], EX_KINDS[3][0]): ex_own.add(m[0])
        if len(blocks) != 1: bad("%s line %d: part %s should have one fenced block, found %d", EX_NAME, at + 1, no, len(blocks)); continue
        first, lines = blocks[0]
        if what == EX_KINDS[0][0]: ex_status(no, first, lines)
        elif what == EX_KINDS[1][0]: ex_decision(no, first, lines)
        elif what == EX_KINDS[2][0]:
            i = ex_keeplist("part %s" % no, first, lines, True)
            if i and any(l.strip() for l in lines[:i]): bad("%s line %d: part %s: the keep-list doesn't start with its title", EX_NAME, first + 1, no)
        else: ex_handoff(no, first, lines)
    for what, _ in EX_KINDS:
        if what not in ex_seen: bad("%s has no part showing %s", EX_NAME, what)

    # what it points to: sections as item 7 reads them; then backticked paths; then home page headings
    for k, line in enumerate(EX_LINES):
        for kind, name, sec, nth in ex_ptrs(line):
            if ex_is_own(name): continue   # a section of the made-up project's own file
            tg = phase_file(name) if kind == "phase" else resolve(name)
            if not tg: bad("%s line %d: %s", EX_NAME, k + 1, "no file for %s %s" % ("Phase", name) if kind == "phase" else "points to %s; the kit has no such file" % name); continue
            for t in tg:
                if sec not in HEADS[t][0]: bad("%s line %d: %s has no %s", EX_NAME, k + 1, t, sec if "." in sec else "Section %s" % sec); continue
                if nth and items_in(t, sec) < int(nth): bad("%s line %d: %s %s has no item %s (only %d)", EX_NAME, k + 1, t, sec, nth, items_in(t, sec)); continue
                EX_N["sections"] += 1
        rest = re.sub(r"`(?P<own>" + EX_OWN_PAT + r")`\s*(?:[（(][^（）()]*[）)])?\s*的?\s*(?:" + EX_SECWORD.pattern + ")",
                 lambda m: " " if ex_is_own(m.group("own")) else m.group(0), line)   # a section of the made-up project's own file
        for rx in EX_PTR_RX: rest = re.sub(rx, " ", rest)
        for m in EX_SECWORD.finditer(rest): bad("%s line %d: %r names a section in a way the check can't read; %s", EX_NAME, k + 1, m[0], 'write it as `<file>` 第 N 节')
    EX_KIT = set(FILES) | {x[len("template/"):] for x in FILES if x.startswith("template/")}
    EX_TOPS = {x.split("/")[0] for x in EX_KIT if "/" in x}
    EX_DIRS = {x.rsplit("/", 1)[0] + "/" for x in EX_KIT if "/" in x}   # folders that hold files of the kit
    EX_TPL_TEXT = "\n".join(t for r, t in TEXT.items() if r.startswith("template/"))
    def ex_project_folder(d):   # a folder the template names but holds none of the kit's files in, or one inside it
        parts = d.rstrip("/").split("/")
        for n in range(len(parts), 0, -1):
            p = "/".join(parts[:n]) + "/"
            if p in EX_DIRS: return False
            if p in EX_TPL_TEXT: return True
        return False
    for k, line in enumerate(EX_LINES):
        for tok in [m[1] for m in re.finditer(r"`([^`\s]+)`", line)]:
            if "<" in tok: continue
            if ex_is_own(tok): EX_N["own paths"] += 1; continue   # the made-up project's own keep-list or handoff file
            if "/" not in tok:
                if tok.endswith(".md"):
                    EX_N["paths"] += 1
                    if not resolve(tok): bad("%s line %d: names %s; the kit has no such file", EX_NAME, k + 1, tok)
                continue
            top = tok.split("/")[0]
            if top not in EX_TOPS:
                near = difflib.get_close_matches(top, sorted(EX_TOPS), 1, 0.8)
                if near: bad("%s line %d: names %s; the kit has no folder %s/ (%s/?)", EX_NAME, k + 1, tok, top, near[0])
                else: EX_N["own paths"] += 1   # a folder of the made-up project's own
                continue
            if tok.endswith("/"):
                EX_N["paths"] += 1
                if not (any(x.startswith(tok) for x in EX_KIT) or tok in EX_TPL_TEXT):
                    bad("%s line %d: names the folder %s; the kit has no such folder and the template doesn't name it", EX_NAME, k + 1, tok)
            elif tok in EX_KIT: EX_N["paths"] += 1
            elif ex_project_folder(tok.rsplit("/", 1)[0] + "/"): EX_N["own paths"] += 1   # a file of the made-up project's own
            else:
                d = tok.rsplit("/", 1)[0] + "/"; EX_N["paths"] += 1
                bad("%s line %d: names %s; the kit has no such file%s", EX_NAME, k + 1, tok, "" if any(x.startswith(d) for x in EX_KIT) or d in EX_TPL_TEXT else ", nor the folder %s" % tok[:tok.rfind("/") + 1])
    EX_HOME_HEADS = {re.sub(r"[ \t]+#+[ \t]*$", "", l.lstrip("#").strip()) for l in ex_outside(EX_HOME_T.lstrip("\ufeff").split("\n")) if re.match(r"^#{1,6}[ \t]", l)}
    for k, line in enumerate(EX_LINES):
        for rx in ['首页[^“”。；\\n]{0,8}“([^”\\n]+)”']:
            for m in re.finditer(rx, line):
                EX_N["home"] += 1
                if m[1].strip() not in EX_HOME_HEADS: bad("%s line %d: names %r on the home page; %s has no such heading", EX_NAME, k + 1, m[1], "README.md")
    if not EX_N["home"] and re.search('首页', EX): bad("%s names the home page, but no heading of it in quotes could be read; %s", EX_NAME, 'write it as 首页“<heading>”')

    # privacy; then examples/ itself
    SCAN.tell(EX_NAME, "README.md")
    if not PERSONAL: RES.note("personal items not checked in the example and the home page: --no-personal-check (for this run only)")
    for x in sorted(os.listdir(EX_DIR)):
        if os.path.isdir(os.path.join(EX_DIR, x)): bad("%s: %s holds only %s and %s, no folders", "examples/" + x + "/", "examples/", "README.md", "README.en.md")
    for x in sorted(EX_FILES):
        if x not in ("README.md", "README.en.md"): bad("%s: %s holds only %s and %s; the check reads no other file", "examples/" + x, "examples/", "README.md", "README.en.md")
    say("%s: %d parts; %s lines compared with the template: %d (the project's own, dated: %d); decision fields: %d; keep-list bold headings: %d", EX_NAME, len(EX_PARTS), "STATUS.md", EX_N["status"], EX_N["own"], EX_N["fields"], EX_N["labels"])
    say("pointed to: sections %d; paths of the kit %d (the made-up project's own: %d); home page headings %d", EX_N["sections"], EX_N["paths"], EX_N["own paths"], EX_N["home"])
    say("read: %s", "; ".join(EX_READ))

    # ---------- total ----------
    RES.went(1); finish()


WHOLE = True
