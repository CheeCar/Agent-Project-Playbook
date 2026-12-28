"""What check_en.py does when it runs: the checks themselves. How to run it, and what it checks, is at the top of
check_en.py. Internal: check_en.py loads this file, with the other parts of this folder named in __init__.py, from this
folder only, and calls run(); see the loader there."""
import bisect, collections, io, os, re, stat, sys
import builtins
_TOOLS = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))   # the tools folder: this file is in its _kitcheck
_ENTRY = os.path.join(_TOOLS, "check_en.py")   # the tool this is the body of


def run(argv, _KC, invocation):
    """All counters, pending records and callbacks belong to this invocation."""
    files, result, privacy, sheet, scan, second, madeup, tables = (_KC[n] for n in ("files", "result", "privacy", "sheet", "scan", "second", "madeup", "tables"))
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
    ENDED = []   # the TERM or HUP that ended the run
    hold = invocation.seal
    def gone():   # its terminal is gone: what is still to be printed goes nowhere, so the run ends with its own exit code
        nowhere(1); nowhere(2)
    FINISHING = []   # set by finishing()
    def unseen(e, fd):   # what it prints can't be shown any more (its terminal closed, or what read its output stopped)
        nowhere(fd)
        if FINISHING: return   # the run goes on to its end, and its exit code says how that went
        invocation.stopped = True
        hold(); ENDED.append(0)   # as after a TERM or HUP, the run ends with 2
        try: sys.stderr.write("stopped, not checked: what it printed couldn't be shown any more (I/O error)\n"); sys.stderr.flush()
        except (OSError, ValueError): gone()
        raise SystemExit(2)
    def finishing():   # the items are done: from here on neither a TERM or HUP, nor Ctrl-C, nor a screen that is gone stops the run, so a sheet is written whole or not at all, and said so
        if ENDED or invocation.swallowed:   # a stop that came inside a clean-up, where Python drops it: the run still ends here, with no sheet written
            out_flush()
            if KeyboardInterrupt in invocation.swallowed and not ENDED: crashed(KeyboardInterrupt, None, None)   # says so, exit 2
            # else: a stop of the tool itself (die, ended), already told as it came
            raise SystemExit(2)
        flush(); hold(); FINISHING.append(1)   # first what is held back: a screen gone by now still stops the run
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
    invocation.on_error = crashed
    def ended(n, frame):   # TERM, or HUP (its terminal closed): ends the run as Ctrl-C does, so a sheet half written goes
        hold(); ENDED.append(n)   # a second one does not cut that short
        out_flush()
        try: sys.stderr.write("stopped, not checked: the run was ended from outside (signal %d)\n" % n); sys.stderr.flush()
        except (OSError, ValueError, AttributeError): nowhere(2)
        raise SystemExit(2)
    invocation.on_end = ended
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
    ARGS = argv; words_file = None
    if "--words" in ARGS:
        k = ARGS.index("--words")
        if k + 1 >= len(ARGS): die("--words needs a file, or - for what comes in on the standard input")
        words_file = ARGS[k + 1]; del ARGS[k:k + 2]
        if not words_file.strip(): die("--words was given an empty file name (a variable left empty?)")
    no_personal = "--no-personal-check" in ARGS
    if no_personal: ARGS.remove("--no-personal-check")
    SHEET = OLD_SRC = None   # --rules-sheet <file> [--old <old src>]: see the top of this file
    for flag in ("--rules-sheet", "--old"):
        if flag in ARGS:
            k = ARGS.index(flag)
            if k + 1 >= len(ARGS): die("usage: see the top of this file")
            if flag == "--rules-sheet":
                SHEET = ARGS[k + 1]
                if not SHEET.strip(): die("--rules-sheet was given an empty file name (a variable left empty?)")
            else:
                OLD_SRC = ARGS[k + 1]
                if not OLD_SRC.strip(): die("--old was given an empty folder name (a variable left empty?)")
            del ARGS[k:k + 2]
    if len(ARGS) != 2: die("usage: see the top of this file")
    for k, a in enumerate(ARGS, 1):
        if not a.strip(): die("argument %d is empty (a variable left empty?)", k)
    ZH, EN = ARGS[0].rstrip("/") + "/", ARGS[1].rstrip("/") + "/"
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
    SETS = "the Chinese or the English set"; OLD_SETS = "the old release given with --old"
    SHEET_AT = None   # where the rules sheet goes, links followed. Looked at in two steps, both before the first item (see
    # _kitcheck/files.py): here what it is, from its path (what a message says of a path has the personal items hidden by now); below,
    # once everything this run reads was found, that it is none of those files and in none of those folders, also under
    # another name (a hard link, a bind mount, capitals on a volume that ignores case)
    if SHEET:
        protected = files.source_roots(ZH, EN, SETS)
        SHEET_AT = files.sheet_where(SHEET, protected, stop)
    if OLD_SRC and not (os.path.isdir(os.path.join(OLD_SRC, "zh")) and os.path.isdir(os.path.join(OLD_SRC, "en"))):
        die("--old: no zh/ and en/ folders in the folder given")
    if OLD_SRC and not SHEET: print("  --old given without --rules-sheet: it is not used (it only narrows the rules sheet)")

    FZ, FE = plain_files(ZH), plain_files(EN)
    TZ = {r: read(p) for r, p in sorted(FZ.items()) if r.endswith(".md")}
    TE = {r: read(p) for r, p in sorted(FE.items()) if r.endswith(".md")}
    OLD_PAIRS, OLD_READ = {}, []   # with --rules-sheet and --old: the line pairs of each file of the old release, counted (_kitcheck/sheet.py).
    # Read here, before the first item: the old release's zh/ and en/ are walked as the sources are (a folder that can't be
    # listed, a link, or a pipe stops the run: a file not seen there would make all its lines look new); a file whose
    # Chinese and English have different numbers of lines there stops it too (no line of it can be said to be paired);
    # and so does an old release that holds none of the files
    if SHEET and OLD_SRC:
        OZ, OE = plain_files(os.path.join(OLD_SRC, "zh"), empty_ok=True), plain_files(os.path.join(OLD_SRC, "en"), empty_ok=True)
        for rel in TZ:
            if rel in OZ and rel in OE:
                oz, oe = read(OZ[rel]), read(OE[rel]); c = sheet.pairs(oz, oe)
                if c is None: die("--old: %s has %d lines in zh/ and %d in en/ of the old release, so its lines can't be paired and what is new since can't be told; give a release whose two sets go line by line", rel, len(sheet.lines(oz)), len(sheet.lines(oe)))
                OLD_PAIRS[rel] = c; OLD_READ.extend((OZ[rel], OE[rel]))
        if not OLD_PAIRS: die("--old: none of the files is in the old release given")
    # the example and the home page for item 13, read here. What isn't there is kept in EX_GONE and doesn't stop the other
    # items (item 13 then says it was not checked). What is there is looked at first, also when something else is missing:
    # a link, a folder that can't be listed, or a file that can't be read stops the run before any item
    EX_TOP = os.path.dirname(os.path.dirname(os.path.abspath(EN)))   # the set given is src/en: two below the top
    EX_DIR = os.path.join(EX_TOP, "examples")
    EX_FILE, EX_HOME = os.path.join(EX_DIR, "README.en.md"), os.path.join(EX_TOP, "README.en.md")
    EXZ_FILE = os.path.join(EX_DIR, "README.md")   # the Chinese example, compared line by line in item 13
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
        EX_GONE += [p for p in (EX_FILE, EXZ_FILE) if not ex_there(p)]
        EX_FILES = plain_files(EX_DIR, empty_ok=True)   # a link, a pipe, or anything else that isn't a plain file in examples/ stops the run; no file at all is "no example"
    # what is there is read here, also when something else is missing: one that can't be read stops the run before any item
    EX = read(EX_FILE) if EX_DIR not in EX_GONE and EX_FILE not in EX_GONE else None
    EX_HOME_T = read(EX_HOME) if EX_HOME not in EX_GONE else None
    EXZ = read(EXZ_FILE) if EX_DIR not in EX_GONE and EXZ_FILE not in EX_GONE else None
    EX_READ = [EX_FILE, EX_HOME, EXZ_FILE]   # printed at the end of item 13
    RES = result.Result(print, "check_en", ("1, 6", "2", "2b", "2c", "2d", "4", "7", "9", "12", "1, 12", "10", "11", "8", "13"), judged)   # FIX and LOOK of each item, and what could not be done: _kitcheck/result.py
    SCAN = scan.Scan(RULES, LOOK, RES)
    BOTH = [r for r in TE if r in TZ]
    SHEET_AGAIN = None   # step two below gives the same looks once more, for just before the sheet is put in place
    if SHEET:   # step two of the rules sheet (see above): none of what this run reads, in none of its folders
        SHEET_AGAIN = files.sheet_apart(SHEET, SHEET_AT, [(files.folder_ids(f), name) for f, name in protected
                                            + ([(OLD_SRC, OLD_SETS)] if OLD_SRC else [])
                                            + ([(EX_DIR, "examples/")] if EX_DIR not in EX_GONE else [])],
                          list(FZ.values()) + list(FE.values()) + OLD_READ + list(EX_FILES.values())
                          + [p for p in (EX_HOME, os.path.join(EX_TOP, "README.md")) if os.path.isfile(p)] + ([words_file] if words_file and words_file != "-" else [])
                          + [_ENTRY, os.path.join(_TOOLS, "_kitcheck", "__init__.py")] + [m.__file__ for m in _KC.values()], stop, title=sheet.TITLE)
    item, bad, look, say = RES.item, RES.bad, RES.look, RES.say   # bad: a FIX. What they are given: the tool's own words, %s for each value (see print)
    def all_told():   # before the totals: whether each item ran
        if SCAN.passed_over(): die("something that was registered is in the files, and this run went on all the same, so it can't be trusted")
        if RES.left_out(): die("these items did not run to their end, or went through nothing at all, so this run can't say that there is nothing to fix in them: %s", "; ".join(RES.left_out()))
    def totals(*notes):   # the last lines, and the end of the run; notes: [(what to say on the other screen, its values)]
        print("\nTotal")
        for x in RES.totals({"13": " (not checked)"} if "item 13" in RES.not_done else None): print("%s", x)
        for f, *a in notes: print(f, *a, file=sys.stderr)
        flush()
        sys.exit(RES.code())

    # ---------- what was registered: looked for in everything this run reads, before any item (_kitcheck/scan.py) ----------
    EX_NAME, EXZ_NAME, HOME_NAME = "examples/README.en.md", "examples/README.md", "README.en.md"
    PRIVACY = "4", "privacy scan: words that must not be there, personal items (the lessons too)"
    IN_ZH = "the Chinese set"; now = {(IN_ZH, "zh/" + r): FZ[r] for r in TZ}   # told with zh/ before the file; what looks suspicious there is told by self_check.py
    for r, t in TE.items(): SCAN.text(r, t)
    for r, t in TZ.items(): SCAN.text("zh/" + r, t, IN_ZH)
    for r in sorted(FE): SCAN.name("file name " + r, r)
    for r in sorted(FZ): SCAN.name("file name zh/" + r, r, group=IN_ZH)
    now.update({(name, name): path for name, t, path in ((EX_NAME, EX, EX_FILE), (EXZ_NAME, EXZ, EXZ_FILE), (HOME_NAME, EX_HOME_T, EX_HOME), ("tools/judged.txt", record or None, result.RECORD)) if t is not None})   # what has to be looked through, whether or not it is handed over below
    for name, t, path, words in ((EX_NAME, EX, EX_FILE, True), (EXZ_NAME, EXZ, EXZ_FILE, True), (HOME_NAME, EX_HOME_T, EX_HOME, False)):   # the home page: the personal items only, not the word list
        if t is not None: SCAN.text(name, t, name, words); RES.files[name] = [t]
    if record: SCAN.text("tools/judged.txt", record, "tools/judged.txt")
    for r in {**TZ, **TE}: RES.files[r] = [t[r] for t in (TZ, TE) if r in t]
    n = SCAN.differ(EN, now), len(set(second.files(ZH)) ^ set(FZ))   # of the English set, and of the names in the Chinese one
    n = invocation.trust("registered", n[0] or n[1] if n[0] is not None else None)
    if n: die("%d files were not looked through for personal items and words as they are there (left out, or changed while the check ran), so this run can't be trusted", n)
    if any(RULES[h.rule].kind != "reminder" for h in SCAN.hits):
        item(*PRIVACY); SCAN.registered(); finishing()
        print("\nSomething that was registered is in the files, so nothing else was checked%s: take it out, then run again", " and no rules sheet was written" if SHEET else "")
        totals()

    def code_flags(t, left_open=None):
        """Mark opening, body and closing lines of backtick and tilde fences. left_open: a list that gets the line a
        fenced block starts on when the file ends inside it (every line after that line is marked as code)."""
        out = []
        fence = None
        for line in t.split("\n"):
            if fence is not None:
                if fence.fullmatch(line): fence = None
                out.append(True)
                continue
            match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
            if match and (match[1][0] != "`" or "`" not in match[2]):
                mark = match[1]
                fence = re.compile(r" {0,3}%s{%d,}[ \t]*" % (mark[0], len(mark))); start = len(out) + 1
            out.append(fence is not None)
        if fence is not None and left_open is not None: left_open.append(start)
        return out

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
    HEADS = {r: heads(t) for r, t in TE.items()}

    def items_in(rel, sec):
        """How many numbered items the section itself has (not counting its subsections); without numbers, the '- ' items."""
        h, lines = HEADS[rel]; a, b = h[sec]
        for n, (i, _) in h.items():
            if n.startswith(sec + ".") and a < i < b: b = min(b, i)
        nums = [int(m[1]) for l in lines[a + 1:b] for m in [re.match(r"^(\d+)\. ", l)] if m]
        return max(nums) if nums else sum(1 for l in lines[a + 1:b] if l.startswith("- "))

    def resolve(name, src=None):
        name = name.strip("`")
        if name in ("HANDOFF", "HANDOFF.md"): return [x for x in ("existing/HANDOFF.md", "new/HANDOFF.md") if x in TE]
        here = os.path.dirname(src) + "/" if src and "/" in src else ""
        for c in (name, "template/" + name, "template/dev-docs/" + name, here + name):
            if c in TE: return [c]
        return []

    def phase_file(k): return [r for r in TE if re.match(r"phases/0*%d_" % int(k), r)]
    # ---------- the command catalog (template WORKFLOW.md Section 2): zh and en rows in the same order ----------
    CAT = "template/dev-docs/WORKFLOW.md"
    CAT_WORD = re.compile(r"([^\W_](?:[^\W_]|[ ':：，、。,.;+/?？!！…&%’()（）-])*?)(（[^（）]*）|\([^()]*\))?")   # a command, plain words with the signs that belong to them, and what stands in brackets after it. With other signs around it (bold marks, quotes) it would never be found in the text
    CAT_NONE = {"没有", "还没有", "还没", "暂无", "暂时没有", "尚无", "无", "待定", "none", "none yet", "not yet", "nothing", "nothing yet", "tbd"}   # a row that says there is no command
    def catalog(t, head):
        """The table of commands in Section 2, line by line: (line number, the line, its first cell, the commands in it, each with what stands in
        brackets after it; None for these two when it isn't written as a row); and the table as it was found."""
        ls = t.split("\n"); part = tables.section(ls, 2); table = tables.find(ls, (head,), part or (0, 0)); out = []
        for i, l, c in table.rows:
            says = c and [x for x in c[1:] if re.search(r"\w", x) and x != c[0]]   # what the row says of its words; nothing beside them, or the same: no command
            words = [CAT_WORD.fullmatch(x) for x in c[0].split(" / ")] if says and c[0].lower() not in CAT_NONE else [None]
            out.append((i, l, c[0], [(w[1].strip(), w[2]) for w in words]) if all(words) else (i, l, None, None))
        return out, table
    CAT_Z, in_zh = catalog(TZ.get(CAT, ""), "所有者说"); CAT_E, in_en = catalog(TE.get(CAT, ""), "The owner says")
    def unread(rel, table, what, head, lang=""):   # what stands beside a table that was read, and wasn't read with it
        for i in table.others: look("%s line %d%s: another table with as many cells as %s, headed %s, under the same heading; it was not read. Rows cut off from that one belong back to it, without an empty line between", rel, i, lang, what, head)
        if not table.at: look("%s%s: %s is not headed %s any more; only the lines whose first cell looks like one of its rows were read", rel, lang, what, head)
        for i in sorted(table.buried)[:1]: look("%s line %d%s: in %s, %d rows stand in a fenced block or in a comment, this one first: they are checked like the others, but whoever reads the page sees no table there", rel, i, lang, what, len(table.buried))
    cz, ce = [x for _, _, x, _ in CAT_Z], [x for _, _, x, _ in CAT_E]
    CMD = []   # (zh word, [en words that count]); the first en word is the full one, then the short form if there is one: one word in brackets
    CMD_ON = {}   # zh word: the line of the first of these rows, and which of its commands it is
    for (n, _, _, zh), (_, _, _, en) in zip(CAT_Z, CAT_E):
        if not zh or not en: continue   # told in item 2d
        for k, ((z, _), (e, more)) in enumerate(zip(zh, en), 1):
            CMD_ON.setdefault(z, (n, k))
            short = more and re.fullmatch(r"\((\w+)\)", more)
            CMD.append((z, [e, short[1]] if short else [e]))
    CMD_ZH = dict(CMD)

    # ---------- item 1, 6 ----------
    item("1, 6", "files one to one with the Chinese set; file names")
    for f in sorted(set(FZ) - set(FE)): bad("in zh, not in en: %s", f)
    for f in sorted(set(FE) - set(FZ)): bad("in en, not in zh: %s", f)
    low = collections.defaultdict(list)
    for f in sorted(FE):
        if not f.endswith(".md"): bad("not an md file: %s", f)
        for part in f.split("/"):
            stem = part[:-3] if part.endswith(".md") else part
            if not re.fullmatch(r"[A-Za-z0-9_-]+", stem): bad("file name not allowed (only letters, digits, _, and -): %s", f); break
        low[f.lower()].append(f)
    for k, v in low.items():
        if len(v) > 1: bad("names differ only in case: %s", ", ".join(v))
    say("%d files in en, %d in zh; %d folders", len(FE), len(FZ), len({os.path.dirname(f) for f in FE if "/" in f}))
    RES.went(len(low))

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
                n = re.match(r"(\d+(?:\.\d+)*)[. ]", l[len(m[0]):])
                out.append(("heading", len(m[1]), n[1] if n else "")); continue
            if l.startswith(">"):
                r = l[1:].strip(); m = re.match(r"^(\d+)\. ", r)
                out.append(("quote", m[1] if m else ("-" if r.startswith("- ") else ""))); continue
            m = re.match(r"^(\s*)(\d+)\. ", l)
            if m: out.append(("numbered", len(m[1]), int(m[2]))); continue
            m = re.match(r"^(\s*)[-*] ", l)
            if m: out.append(("bullet", len(m[1]))); continue
            if l.startswith("|"): out.append(("table", cells(l))); continue
            if l.strip() == "---": out.append(("rule",)); continue
            out.append(("text",))
        return out

    item("2", "Chinese and English: same headings, numbered items, table rows, line by line")
    SHAPE = []
    for r in BOTH:
        a, b = TZ[r].split("\n"), TE[r].split("\n"); ka, kb = kinds(TZ[r]), kinds(TE[r])
        if len(a) != len(b): bad("%s: %d lines in zh, %d in en", r, len(a), len(b))
        diffs = [(i + 1, x, y) for i, (x, y) in enumerate(zip(ka, kb)) if x != y]
        for i, x, y in diffs[:8]: bad("%s line %d: zh %s, en %s", r, i, repr([*x]) if isinstance(x, list) else str(x), repr([*y]) if isinstance(y, list) else str(y))
        if len(diffs) > 8: bad("%s: %d more lines differ", r, len(diffs) - 8)
        c = lambda ks, k: sum(1 for x in ks if x[0] == k)
        SHAPE.append((r,) + tuple(c(ks, k) for k in ("heading", "numbered", "table", "bullet") for ks in (ka, kb)) + (("same" if not diffs and len(a) == len(b) else "DIFFERENT"),))
    say("%-46s %9s %9s %9s %9s", "file (zh / en)", "headings", "numbered", "table", "bullets")
    for s in SHAPE: say("%-46s %4d/%-4d %4d/%-4d %4d/%-4d %4d/%-4d %s", *s)
    RES.went(len(SHAPE))

    # ---------- item 2b: placeholders and fixed marks, line by line ----------
    item("2b", "placeholders and fixed marks: same number on every line; one Chinese placeholder to one English one")
    def placeholders(line, in_code): return [x for x, _ in placeholders_at(line, in_code)]
    def placeholders_at(line, in_code):   # each placeholder of the line, with the column it starts at
        if in_code: return [(m[0], m.start()) for m in re.finditer(r"<[^<>\n]{1,80}>", line)]
        return [(m[1], m.start(1)) for m in re.finditer(r"`(<[^<>`\n]{1,80}>)`", line)]
    single = collections.defaultdict(collections.Counter); multi = []
    for r in BOTH:
        a, b = TZ[r].split("\n"), TE[r].split("\n"); ca, cb = code_flags(TZ[r]), code_flags(TE[r])
        for i, (x, y) in enumerate(zip(a, b), 1):
            pa, pb = placeholders(x, ca[i - 1]), placeholders(y, cb[i - 1])
            if len(pa) != len(pb): bad("%s line %d: %d placeholders in zh, %d in en", r, i, len(pa), len(pb)); continue
            if len(pa) == 1: single[pa[0]][pb[0]] += 1
            elif pa: multi.append((r, i, pa, pb))
            if not cb[i - 1]:
                bare = re.sub(r"`[^`\n]*`", "", y)
                for m in re.finditer(r"<[^<>\n]{1,80}>", bare): bad("%s line %d: placeholder %s not in backticks (angle brackets vanish on web pages and in Word)", r, i, m[0])
    pairs = collections.defaultdict(collections.Counter)
    for z, c in single.items(): pairs[z].update(c)
    for r, i, pa, pb in multi:
        left = list(pb)
        for z in pa:
            seen_e = [e for e in pairs.get(z, {}) if e in left]
            e = seen_e[0] if seen_e else left[0]
            left.remove(e); pairs[z][e] += 1
    rev = collections.defaultdict(set)
    for z, c in pairs.items():
        for e in c: rev[e].add(z)
        if len(c) > 1: bad("one Chinese placeholder, several English ones: %s -> %s", z, ", ".join(["%s (%d)" % (e, n) for e, n in c.items()]))
    for e, zs in rev.items():
        if len(zs) > 1: look("one English placeholder for several Chinese ones: %s <- %s", e, ", ".join(sorted(zs)))
    say("placeholders: %d Chinese, %d English, %d uses", len(pairs), len(rev), sum(sum(c.values()) for c in pairs.values()))
    MARKS = [("〔今天的数〕", "[today's number]"), ("> 填写说明：", "> Fill-in note:"), ("填写说明", "fill-in note"),
             ("（备选：", "(optional:"), ("〔Phase", "[Phase"), ("】Phase", "] Phase"), ("可以发 Phase", "ready for Phase"), ("【必读】", "[must-read]"),
             ("〔套件：", "[Kit:"), ("〔一部分：", "[Partly:"), ("【更新套件】", "[Kit update]")]
    PLAIN = set(TZ) - {"kit/CHANGELOG.md"}   # the changelog may still name an old one
    WAYS = [k for z, _ in MARKS for k in ((z,) if isinstance(z, str) else z)]   # each way of writing each mark
    mark_n, mark_here = collections.Counter(), collections.Counter()   # mark_here: how often each way is in the Chinese files but the changelog
    for r in PLAIN:   # all of it: also a file that English doesn't have, and what stands after the last line of a shorter English one
        for k in WAYS: mark_here[k] += TZ[r].count(k)
    BESIDE = ["\n".join(TZ[r].split("\n")[:TE[r].count("\n") + 1]) for r in BOTH]   # the Chinese lines that have an English one beside them: what the loops here and in item 2d compare; counted once more from these at the end of both items, as a loop that loses some of them has nothing to tell
    n_l = 0
    for r in BOTH:
        for i, (x, y) in enumerate(zip(TZ[r].split("\n"), TE[r].split("\n")), 1):
            for z, e in MARKS:
                on = {k: x.count(k) for k in ((z,) if isinstance(z, str) else z)}; nz, ne = sum(on.values()), y.lower().count(e.lower())
                mark_n[z] += nz
                if nz != ne: bad("%s line %d: %s %d times in zh, %s %d times in en", r, i, str(z) if isinstance(z, str) else " ".join(z), nz, e, ne)
            n_l += 1
    for k in WAYS:   # a mark written another way in both languages would count 0 on both sides and never differ
        if not mark_here[k]:
            bad("the fixed mark %s is nowhere in the Chinese set but the changelog: written another way now, or no longer used (change MARKS in _kitcheck/check_en_body.py with it)", k)
    say("fixed marks: %s", "; ".join(["%s = %s (%d)" % (z if isinstance(z, str) else " ".join(z), e, mark_n[z]) for z, e in MARKS]))
    RES.went(len(pairs), n_l == sum(t.count("\n") + 1 for t in BESIDE), all(mark_n[z] == sum(t.count(k) for t in BESIDE for k in ((z,) if isinstance(z, str) else z)) for z, _ in MARKS))

    # ---------- item 2c: numbers, code, bold, and links, line by line ----------
    item("2c", "code spans (those without Chinese unchanged), numbers, bold parts, and links: the same on every line")
    HAN = re.compile(r"[\u3400-\u9fff]")
    def left_over(a, b):   # the items of list a not matched, by text, by one in list b: each the copy read at its own place
        rest, out = collections.Counter(b), []
        for x in a:
            if rest[x]: rest[x] -= 1
            else: out.append(x)
        return out
    def inline_code(line):
        """Pair equal-length runs within a paragraph. Backslashes escape an
        opening tick only outside code.
        Index possible closers once, including those after unmatched runs."""
        runs = list(re.finditer(r"`+", line))
        next_run, closers = {}, {}
        for run in reversed(runs):
            start, end = run.span()
            n = end - start
            closers[start] = (next_run.get(n), next_run.get(n - 1))
            next_run[n] = (start, end)
        cursor = 0
        for run in runs:
            start, end = run.span()
            if start < cursor: continue
            i = start
            while i and line[i - 1] == "\\": i -= 1
            escaped = (start - i) % 2
            close = closers[start][escaped]
            if close is None: continue
            left, cursor_after = close
            value = line[end:left]
            if value.startswith((" ", "\n")) and value.endswith((" ", "\n")) and value.strip(" \n"):
                value = value[1:-1]
            if "\n" in value:
                value = str(value).replace("\n", " ")
            yield start + escaped, cursor_after, value
            cursor = cursor_after

    def line_parts(text, lines, flags):
        """Associate each code span with its opening line, also across a
        soft line break. Keep a map back to the input for numbers outside it."""
        starts = [0]
        for line in lines: starts.append(starts[-1] + len(line) + 1)
        spans, skipped = [[] for _ in lines], [[] for _ in lines]
        def boundary(i):
            return flags[i] or not lines[i].strip() or re.match(
                r"^ {0,3}(?:#{1,6}\s|>|\||[-+*]\s|\d+[.)]\s|(?:---+|===+)\s*$)", lines[i])
        first = 0
        for i in range(len(lines)):
            if i + 1 < len(lines) and not boundary(i) and not boundary(i + 1): continue
            if not flags[first]:
                offset = starts[first]
                for a, b, value in inline_code(text[offset:starts[i + 1] - 1]):
                    a += offset
                    b += offset
                    row = bisect.bisect_right(starts, a) - 1
                    spans[row].append(value)
                    while row <= i and starts[row] < b:
                        pos = starts[row]
                        skipped[row].append((max(0, a-pos), min(len(lines[row]), b-pos)))
                        row += 1
            first = i + 1
        for line, code, values, skip in zip(lines, flags, spans, skipped):
            if code:
                yield [], collections.Counter(), 0, 0
                continue
            bare = line
            if skip:
                keep, pos = [], 0
                for a, b in skip:
                    keep.extend(range(pos, a))
                    pos = b
                keep.extend(range(pos, len(line)))
                bare = "".join(line[j] for j in keep)
            nums = re.findall(r"(?<![\w.])\d+(?:[.,]\d+)*", bare)
            yield values, collections.Counter(nums), line.count("**") // 2, len(re.findall(r"\]\(", line))

    n_lines = 0
    for r in BOTH:
        oz, oe = [], []
        a, b = TZ[r].split("\n"), TE[r].split("\n"); ca, cb = code_flags(TZ[r], oz), code_flags(TE[r], oe)
        for lno in oz: bad("%s line %d: a fenced block opened here in zh isn't closed; the lines after it weren't compared", r, lno)
        for lno in oe: bad("%s line %d: a fenced block opened here in en isn't closed; the lines after it weren't compared", r, lno)
        left, right = line_parts(TZ[r], a, ca), line_parts(TE[r], b, cb)
        empty = ([], collections.Counter(), 0, 0)
        for i in range(1, max(len(a), len(b)) + 1):
            sz_l, nz, bz, lz = next(left, empty)
            se_l, ne, be, le = next(right, empty)
            if i > min(len(a), len(b)):
                if sz_l or se_l:
                    bad("%s line %d: %d code spans in zh, %d in en", r, i, len(sz_l), len(se_l))
                continue
            n_lines += 1
            sz, se = collections.Counter(sz_l), collections.Counter(se_l)
            lost = [s for s in sz if not HAN.search(s) and s not in se]
            nz_s, ne_s = len(sz_l), len(se_l)
            if len(sz) != len(se): bad("%s line %d: %d code spans in zh, %d in en", r, i, len(sz), len(se))
            elif lost: bad("%s line %d: code spans of the Chinese line missing in English: %s", r, i, sorted(lost))
            elif nz_s != ne_s: look("%s line %d: code spans counted with repeats: %d in zh, %d in en", r, i, nz_s, ne_s)
            elif any(sz[s] != se[s] for s in sz if s in se):   # the same totals, but one span more often in zh and another more often in en
                look("%s line %d: code spans used a different number of times in zh and en: %s", r, i, sorted(s for s in sz if s in se and sz[s] != se[s]))
            if nz != ne: look("%s line %d: numbers differ: zh only %s; en only %s", r, i, sorted((nz - ne).elements()), sorted((ne - nz).elements()))
            if bz != be: look("%s line %d: bold parts: %d in zh, %d in en", r, i, bz, be)
            if lz != le: bad("%s line %d: links: %d in zh, %d in en", r, i, lz, le)
    say("lines compared: %d", n_lines)
    RES.went(n_lines)

    # ---------- item 2d: commands one to one; no Chinese characters ----------
    item("2d", "commands one to one; no Chinese characters in the English set")
    (nz, own_z), (ne, own_e) = ((len(own), sum(own)) for own in [[table.its_own(i) for i, _, x, _ in rows if x] for rows, table in ((CAT_Z, in_zh), (CAT_E, in_en))])   # how many rows were read, and how many of them stand in the table: one that nobody who reads the page sees doesn't count for it
    absent = [n for n, texts in (("zh", TZ), ("en", TE)) if CAT not in texts]
    if not own_z or not own_e:
        unseen = [n for n, read, own in (("zh", nz, own_z), ("en", ne, own_e)) if read and not own]
        why = "the file is not in " + " and not in ".join(absent) if absent else "the rows in " + " and in ".join(unseen) + " all stand in a fenced block or in a comment, where nobody who reads the page sees a table" if unseen else \
            "its patterns may be wrong: it reads a table headed | 所有者说 | in zh, | The owner says | in en, with rows like | words | ... |"
        die("item 2d found no rows in the command catalog (%s Section 2): %d in zh, %d in en; %s", CAT, own_z, own_e, why)
    if len(cz) != len(ce): bad("command catalog: %d rows in zh, %d in en", len(cz), len(ce))
    for lang, rows in (("zh", CAT_Z), ("en", CAT_E)):
        for i, l, x, _ in rows:
            if not x: bad("%s line %d in %s: a line of the command catalog that is not written as | words | ... |, with one space inside each | and no signs around the words, so the text can't be compared with it: %s", CAT, i, lang, l.strip()[:100])
    for lang, table, head in (("zh", in_zh, "| 所有者说 | agent 做什么 | … |"), ("en", in_en, "| The owner says | What the agent does | … |")):
        for i in sorted(table.buried)[:1]: look("%s line %d in %s: %d rows of the command catalog stand in a fenced block or in a comment, this one first: they are checked like the others, but whoever reads the page sees no table there", CAT, i, lang, len(table.buried))
        for i in table.away: bad("%s line %d in %s: a table of commands outside Section 2; its rows are not read", CAT, i, lang)
        for i in table.others: bad("%s line %d in %s: another table with as many cells as the command catalog, headed %s, in the same section; its rows are not read. Rows cut off from the catalog belong back to it, without an empty line between; a table of its own goes under a heading of its own", CAT, i, lang, head)
    for k, (z, e) in enumerate(zip(cz, ce)):
        if z and e and len(z.split(" / ")) != len(e.split(" / ")): bad("command catalog row %d: zh %s / en %s don't have the same number of words", k + 1, z, e)
    say("command catalog: %d rows in zh, %d in en", nz, ne)
    QZ = re.compile(r"「([^」\n]+)」|“([^”\n]+)”")
    used = collections.Counter(); used_en = collections.Counter()
    met = {w for r in PLAIN for m in QZ.finditer(TZ[r]) for w in [(m[1] or m[2]).strip()] if w in CMD_ZH}   # outside the changelog, which quotes what older releases said; in all of the Chinese text, like the marks above
    for r in BOTH:
        a, b = TZ[r].split("\n"), TE[r].split("\n"); ca = code_flags(TZ[r])
        for i, (x, y) in enumerate(zip(a, b), 1):
            yl = y.lower()
            for m in QZ.finditer(x):
                w = (m[1] or m[2]).strip()
                if w not in CMD_ZH: continue
                used[w] += 1
                hit = [e for e in CMD_ZH[w] if ('"%s"' % e.lower()) in yl or ('"%s' % e.lower() in yl and e.endswith(":"))]
                if hit: used_en[w] += 1
                else: bad("%s line %d: zh has the command %s, en line has none of %s in quotes", r, i, w, " / ".join(CMD_ZH[w]))
    if not met: die("item 2d found none of the commands of the catalog in quotes in the text; its patterns may be wrong")
    say("commands quoted in the text: %s", "; ".join(["%s %d/%d" % (w, used_en[w], n) for w, n in used.most_common()]))
    for w, (i, k) in CMD_ON.items():
        if w not in met: look("%s line %d: command %d of this row is nowhere in quotes in the Chinese text, so the English word for it was compared with nothing", CAT, i, k)
    for r in BOTH:
        ca = code_flags(TZ[r])
        for i, (x, y) in enumerate(zip(TZ[r].split("\n"), TE[r].split("\n")), 1):
            if ca[i - 1]: continue
            nq, ne = len(QZ.findall(x)), re.sub(r"`[^`\n]*`", "", y).count('"') // 2
            if nq != ne: look("%s line %d: %d quoted parts in zh, %d in en", r, i, nq, ne)
    CJK = re.compile(r"[⺀-⿿　-〿぀-ヿ㄀-ㄯ㐀-䶿一-鿿豈-﫿︰-﹏＀-￯]+")
    KEEP = {"kit/GENERATOR_PROMPT.md": ["简体中文"]}   # a language named in its own form (README language switch lines)
    kept = collections.Counter(); other = collections.Counter(); n_l = 0
    for r, t in TE.items():
        for i, l in enumerate(t.split("\n"), 1):
            seen = l; n_l += 1
            for k in KEEP.get(r, []):
                if k in l: kept[(r, k)] += l.count(k); seen = seen.replace(k, "")
            for m in CJK.finditer(seen): bad("%s line %d: Chinese characters or punctuation left: %s", r, i, m[0])
            for ch in seen:
                if ord(ch) > 126 and not CJK.match(ch): other[ch] += 1
    for (r, k), n in kept.items(): say("kept on purpose, to show the owner: %s in %s, %d times", k, r, n)
    curly = sum(other[c] for c in "“”‘’")
    if curly: look("curly quotes in en: %d (the English set uses straight quotes)", curly)
    say("other non-ASCII characters in en: %s", ", ".join(["%s U+%s x%d" % (c, "%04X" % ord(c), n) for c, n in other.most_common()]) if other else "none")
    RES.went(n_l, sum(used.values()) == sum((m[1] or m[2]).strip() in CMD_ZH for t in BESIDE for m in QZ.finditer(t)))

    # ---------- item 4: words that must not be there; personal items ----------
    item(*PRIVACY)
    if words_file is None: RES.note("no word list given (--words): only the personal items, and what looks suspicious, were looked for")
    n_seen, n_reminders = SCAN.tell("")
    say("%d words and patterns: %d hits (the lessons count too); reminder words: %d hits", scan.N_NETS + sum(r.kind == "word" for r in RULES), n_seen, n_reminders)
    if PERSONAL: say("personal items: %d given, %d checked", len(PERSONAL), len(PERSONAL))
    else: RES.note("personal items not checked: --no-personal-check (for this run only; ask the owner again next time)")
    for p in PERSONAL: say("%s: 0 (%s)", p.label, "also without spaces, dots, underscores, and hyphens, any case" if p.loose else "exactly, any case")
    RES.went(1)

    # ---------- item 7: pointers, the same as in the Chinese line, and they exist ----------
    item("7", "pointers: each English line points where the Chinese line does, and the place exists")
    FN = r"`([A-Za-z0-9_./-]+\.md|HANDOFF)`"
    ZF = re.compile(FN + r"(?:（[^）]*）)?\s*(?:的)?\s*(?:第 (\d+)((?:、\d+)*)(?: 到 (\d+))? 节(?:第 (\d+) 条)?|(\d+\.\d+)(?: 到 (\d+\.\d+))?(?: ?第 (\d+) 条)?)")
    EF = re.compile(FN + r"(?: \([^)]*\))?\s*(?:Sections? (\d+)((?:, \d+(?!\d|\.\d))*(?:,? and \d+(?!\d|\.\d))?)(?: to (\d+))?(?: item (\d+))?|(\d+\.\d+)(?: to (\d+\.\d+))?(?: item (\d+))?)")
    EF2 = re.compile(r"Sections? (\d+)((?:, \d+(?!\d|\.\d))*(?:,? and \d+(?!\d|\.\d))?)(?: to (\d+))?(?: item (\d+))? (?:of|in) (?:the )?" + FN)
    ZP, EP = re.compile(r"Phase (\d+) 第 (\d+) 节(?:第 (\d+) 条)?"), re.compile(r"Phase (\d+) Section (\d+)(?: item (\d+))?")
    ZS, ES = re.compile(r"(?:开工|Phase 0 ?)第 (\d+) 步"), re.compile(r"(?:[Kk]ickoff|Phase 0) step (\d+)")
    ANY = re.compile(r"`([A-Za-z0-9_./<>-]+\.(?:md|txt|json|py|sh|ics|docx|zip|csv))`")
    def expand(first, more, to, nth):
        secs = [first] + [x[0] for x in re.finditer(r"\d+", more or "")]
        if to: secs = [str(x) for x in range(int(first), int(to) + 1)]
        return [(s, nth if s == secs[-1] else None) for s in secs]
    FILE, PHASE, NAME = "file", "phase", "name"   # the kinds of pointer
    def ptrs(line, zh, as_list=False):   # each part a piece of line (a number counted between two: made from them)
        out = []
        for m in (ZF if zh else EF).finditer(line):
            if m[2]: out += [(FILE, m[1], s, n) for s, n in expand(m[2], m[3], m[4], m[5])]
            else: out += [(FILE, m[1], s, m[8] if s == ([m[6]] + [x for x in [m[7]] if x])[-1] else None) for s in [m[6]] + [x for x in [m[7]] if x]]
        if not zh:
            for m in EF2.finditer(line): out += [(FILE, m[5], s, n) for s, n in expand(m[1], m[2], m[3], m[4])]
        for m in (ZP if zh else EP).finditer(line): out.append((PHASE, m[1], m[2], m[3]))
        for m in (ZS if zh else ES).finditer(line): out.append((PHASE, "0", m[1], None))   # kickoff step N is Section N of the Phase 0 guide
        out += [(NAME, m[1], None, None) for m in ANY.finditer(line)]
        return out if as_list else collections.Counter(out)
    def pkey(p): return tuple("" if v is None else str(v) for v in p)   # pointers with and without an item number sort together
    n_ok = n_par = 0; unknown = collections.defaultdict(set)   # a name: the files
    for r in BOTH:
        for i, (x, y) in enumerate(zip(TZ[r].split("\n"), TE[r].split("\n")), 1):
            lz, le = ptrs(x, True, True), ptrs(y, False, True); pz, pe = collections.Counter(lz), collections.Counter(le)
            if pz != pe:
                bad("%s line %d: pointers differ: zh %s; en %s", r, i, sorted(left_over(lz, le), key=pkey), sorted(left_over(le, lz), key=pkey))
            n_par += sum(pz.values())
            for kind, name, sec, nth in le:
                if kind == "name":
                    if "<" not in name and not resolve(name, r): unknown[name].add(r)
                    continue
                tg = phase_file(name) if kind == "phase" else resolve(name, r)
                if not tg: (unknown[name].add(r) if kind == "file" else bad("%s line %d: no file for %s %s", r, i, "Phase", name)); continue
                for t in tg:
                    h = HEADS[t][0]
                    if sec not in h: bad("%s line %d: %s has no %s", r, i, t, sec); continue
                    if nth and items_in(t, sec) < int(nth): bad("%s line %d: %s %s has no item %s (only %d)", r, i, t, sec, nth, items_in(t, sec)); continue
                    n_ok += 1
    if not n_ok: die("item 7 found no pointers to check; its patterns may be wrong")
    say("pointers compared with the Chinese lines: %d; places checked in en: %d", n_par, n_ok)
    # pointers by position, in the English set: adding an item before the one meant makes them point to the wrong place
    # (template/AGENTS.md Section 4). Wording that isn't a pointer goes on POSITION_ALLOW, after telling the owner; text in
    # backticks doesn't count. The changelog isn't checked: it records how things were in each version. The examples run
    # first: if one gives the wrong count, the run stops (not checked).
    POSITION = re.compile(r"\bthe (?:item|paragraph) (?:above|below)\b|\bthe (?:next|previous|last) (?:item|paragraph)\b", re.I)
    POSITION_ALLOW = [
        '"the item above", "the next item", or "the last item"',   # template/AGENTS.md Section 4: the rule itself
        '("the item above", "the next item", "the last item"; wording',   # template/dev-docs/MAINTENANCE.md Section 5: the rule check, describing this
        '("the item above", "the next item", "the last item"; checked',   # kit/GENERATOR_PROMPT.md Section 6: this check, described
    ]
    POSITION_EXAMPLES = [("see the last item of this section", 1), ("do as the item above says, then read the next paragraph", 2),
                         ("the command is in `the next item`", 0), ('see the item that starts "After each push"', 0),
                         ("numbers go on from the previous entry", 0)]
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
            hits.append(line[a:b] if b - a == m.end() - m.start() else m[0])
        return hits
    for sample, want in POSITION_EXAMPLES:
        if len(position_hits(sample)) != want:
            die("pointers by position: the example %r gives %d, not %d (look at POSITION and POSITION_ALLOW)", sample, len(position_hits(sample)), want)
    n_pos = 0
    for src, t in TE.items():
        if src == "kit/CHANGELOG.md": continue
        for i, line in enumerate(t.split("\n"), 1):
            n_pos += 1
            for w in position_hits(line):
                bad('%s line %d: "%s" points by position; write the first few words of the item meant (wording that isn\'t a pointer goes on POSITION_ALLOW in this script, after telling the owner)', src, i, w)
    say("pointers by position: %d lines checked (the changelog not checked)", n_pos)
    for name in sorted(unknown): look("file name not in the kit (made when the kit is used, or a wrong pointer?): %s <- %s", name, ", ".join(sorted(unknown[name]))[:100], about="file name not in the kit (made when the kit is used, or a wrong pointer?): %s <- %s" % (name, ", ".join(sorted(unknown[name]))))
    RES.went(n_pos)

    # ---------- item 9: today's numbers ----------
    item("9", "today's numbers: each \"%s\" matches the row of the table in %s Section 4 whose \"Used in\" names that place, number and unit alike", "[today's number]", "MAINTENANCE.md")
    MT = "template/dev-docs/MAINTENANCE.md"; mt = TE.get("template/dev-docs/MAINTENANCE.md", "").split("\n")
    rows, odd, own = [], [], 0   # (key, what, now, tool, where) of each row; the lines that can't be read as one; how many of the rows are the table's own
    table4 = tables.find(mt, ("Key", "What number", "Now", "Tool-dependent", "Used in"), first=r"`\w+`")
    for i, l, c in table4.rows:
        if c and all(c[:5]) and re.fullmatch(r"`\w+`", c[0]): rows.append((c[0].strip("`"), *c[1:5])); own += table4.its_own(i)
        else: odd.append((i, l))
    USED = re.compile(r"`([^`]+\.md)`(?: Section (\d+)| beginning)?|Section (\d+)")
    def where_refs(where):   # what a "Used in" cell names, part by part: [(file, section or None)], None for a part that names nothing
        found = [[m for m in USED.finditer(x) if m[1]] or ".md" not in x and [*USED.finditer(x)] or [None] for x in where.split("; ")]   # a file without backticks is not looked for: the section of another file could be meant
        return [m and (m[1] or "dev-docs/MAINTENANCE.md", m[2] or m[3]) for ms in found for m in ms]
    def used_in(where):   # the places it names: [(file in the kit or None, section or None)]
        return [((resolve(r[0]) or [None])[0], r[1] or None) for r in where_refs(where) if r]
    def value(s):   # "5 x" -> ("5", "x"); a placeholder such as `<...>` stays whole
        s = s.strip()
        if re.match(r"`<[^`>]+>`$", s): return (s, "")
        m = re.match(r"([\d,]+(?:\.\d+)?) ?(\S*)", s)
        return (m[1].replace(",", ""), m[2].lower()) if m else (s, "")
    SPOKEN_OF = re.compile(r"(?:\bnumber|\bSizes|\bmarked|\bthe) $")   # what stands before a mark that is only spoken of
    n9 = 0
    for rel, t in TE.items():
        h = HEADS[rel][0]; now_on = rel != "kit/CHANGELOG.md"   # what the changelog tells of older releases doesn't count as something found
        for i, line in enumerate(t.split("\n"), 1):
            read = set()
            for m in re.finditer(r"(?:(`<[^`>]+>`)|([\d,]+(?:\.\d+)?) ?([A-Za-z%]{0,8})) \[today's number\]", line, re.I):
                n9 += now_on; read.add(m.end()); got = (m[1], "") if m[1] else (m[2].replace(",", ""), m[3].lower())
                if m[1] or not m[3]: as_written = m[1] or m[2]
                elif line[m.end(2):m.start(3)] == " ": as_written = line[m.start(2):m.end(3)]
                else: as_written = "%s %s" % (m[2], m[3])   # the number and its unit, one space between
                secs = {n for n, (a, b) in h.items() if a <= i - 1 < b}
                mine = [(key, now) for key, what, now, tool, where in rows if any(f == rel and (s is None or s in secs) for f, s in used_in(where))]
                same = [key for key, now in mine if value(now) == got]
                if same: say("%s line %d: %s -> %s", rel, i, as_written, ", ".join(same))
                elif not mine: bad("%s line %d: %s %s: no row of the table in %s Section 4 names this place under \"Used in\"; add this file (and section) to the row this number belongs to", rel, i, as_written, "[today's number]", "MAINTENANCE.md")
                else: bad("%s line %d: %s %s, but the row for this place says %s; write the number of the table here, or change the table first", rel, i, as_written, "[today's number]", "; ".join(["%s %s" % (a, b) for a, b in mine]))
            for m in re.finditer(r"\[today's number\]", line if now_on else "", re.I):
                if m.end() not in read and not SPOKEN_OF.search(line[:m.start()]): look("%s line %d: what stands before this %s can't be read as a number, so it was compared with nothing: %s", rel, i, "[today's number]", line[max(0, m.start() - 30):m.end()])
    for key, what, now, tool, where in rows:
        if None not in where_refs(where) and not all(map(USED.fullmatch, where.split("; "))): look("table row %s, \"Used in\": there is more in it than %s, and only that was read: %s", key, "`file.md` Section N; Section N", where)
        for ref in where_refs(where):
            if ref is None and ".md" not in where: look("table row %s, \"Used in\": a part not written as %s, so it was not looked at: %s", key, "`file.md` Section N; Section N", where); continue
            if ref is None: bad("table row %s, \"Used in\": not written as %s: %s", key, "`file.md` Section N; Section N", where); continue
            f, s = ref; tg = resolve(f)
            t_key, t_file = key, f   # cells of the table as read on that row (a file the cell doesn't name: the kit's own)
            if not tg: bad("table row %s, \"Used in\": no file %s", t_key, t_file); continue
            if s and s not in HEADS[tg[0]][0]: bad("table row %s, \"Used in\": %s has no Section %s", t_key, t_file, s); continue
            body = TE[tg[0]]
            if s: h, lines = HEADS[tg[0]]; a, b = h[s]; body = "\n".join(lines[a:b])
            n = re.match(r"([\d,]+(?:\.\d+)?)", now.strip()); n = n[1] if n else "@@"
            if key not in body and "MAINTENANCE.md` Section 4" not in body and "Section 4" not in body and n not in body:
                look("table row %s (%s) says it is used in %s%s; no key, number, or pointer to Section 4 there", t_key, what.strip(), t_file, " Section %s" % s if s else "")
    # the mark or the table written another way would leave this item nothing to check, and it would say nothing; items 11 and 12 the same
    if not own or not n9: die("item 9 found no number marked \"%s\" or no row in the table; its patterns may be wrong: the table is headed %s", "[today's number]", "| Key | What number | Now | Tool-dependent | Used in |")
    for i, l in odd: bad("%s line %d: a line of the table of numbers that is not written as %s, with something in each: %s", MT, i, "| `key` | What number | Now | Tool-dependent | Used in |", l.strip()[:100])
    unread(MT, table4, "the table of numbers", "| Key | What number | Now | Tool-dependent | Used in |")
    say("table rows: %d", len(rows))
    RES.went(1)

    # ---------- item 12: optional sections and the switch table ----------
    item("12", "each optional section has one row in the switch table")
    opts, odd_heads = [], []
    for rel, t in TE.items():
        what = tables.kinds(t.split("\n")) if "optional" in t.lower() else ()
        for n, l in enumerate(t.split("\n"), 1):
            m = re.match(r"^(##|###) (\d+(?:\.\d+)?)[. ] ?(.*\(optional: .*\))", l)
            if m: opts.append((rel, m[2], m[3]))   # the file, the section number, its title
            elif "optional" in l.lower() and l.lstrip(" >").startswith("#") and not what[n - 1]: odd_heads.append((rel, n, l))
    switches = tables.find(mt, ("Switch (where)", "Which projects turn it on", "What it costs when on", "What is missing when off", "Now"), first=r".*\([^()]*[0-9][^()]*\)"); odd = [(i, l) for i, l, c in switches.rows if not c]; sw_rows = [c[0] for i, l, c in switches.rows if c]   # the first cell of each row
    if not opts or not any(c and switches.its_own(i) for i, _, c in switches.rows): die("item 12 found no optional section or no row in the switch table; its patterns may be wrong: the table is headed %s, and a section is optional when its heading is written as %s", "| Switch (where) | Which projects turn it on | What it costs when on | What is missing when off | Now |", "## N. Title (optional: which projects turn it on)")
    point = collections.defaultdict(list); plain = []
    for first in sw_rows:
        refs = [(resolve(m[1])[0] if resolve(m[1]) else m[1], m[2] or m[3])
                for m in re.finditer(r"`([^`]+\.md)` ?(?:Section (\d+)|(\d+\.\d+))", first)]
        refs += [("template/dev-docs/MAINTENANCE.md", m[1]) for m in re.finditer(r"\(Section (\d+)\)", first)]
        for x in refs: point[x].append(first.split(" (")[0])   # the row's name
        if not refs: plain.append(first)
    for rel, s, title in opts:
        k = point.get((rel, s), [])
        if len(k) != 1: bad("optional %s %s \"%s\" has %d rows in the switch table", rel, s, title[:30], len(k))
    optset = {(r, s) for r, s, _ in opts}
    for (rel, s), names in point.items():
        if (rel, s) not in optset:
            look("switch table row points to a section that is not optional: %s -> %s %s", ", ".join(names), rel, s)
    for p in plain: look("switch table row points to no section: %s", p)
    for rel, n, l in odd_heads:
        if re.search(r"[（(【\[] *optional", l, re.I): bad("%s line %d: the heading of an optional section that is not written as %s: %s", rel, n, "## N. Title (optional: which projects turn it on)", l.strip()[:100])
        else: look("%s line %d: a heading that says %s; if this section is only for some projects, write it as %s: %s", rel, n, "optional", "## N. Title (optional: which projects turn it on)", l.strip()[:100])
    unread(MT, switches, "the switch table", "| Switch (where) | Which projects turn it on | What it costs when on | What is missing when off | Now |")
    for i, l in odd: bad("%s line %d: a line of the switch table that is not written as %s: %s", MT, i, "| Switch (where) | Which projects turn it on | What it costs when on | What is missing when off | Now |", l.strip()[:100])
    say("optional sections %d; switch table rows %d", len(opts), len(sw_rows))
    RES.went(1)

    # ---------- item 1, 12: the two HANDOFF files ----------
    item("1, 12", "the common sections of the two %s files are identical; nothing in the template for users to delete", "HANDOFF")
    def split(rel):   # its common part before Section 5, and the one from Section 6 on
        m = re.search(r"\n---\n(.*?)^## 5\..*?(?=^## 6\.)(.*)", TE.get(rel, ""), re.S | re.M)
        if not m: bad("%s is not there, or has no line %s with Sections 5 and 6 after it, so the two files were not compared", rel, "---")
        return (m[1], m[2]) if m else None
    halves = [split("existing/HANDOFF.md"), split("new/HANDOFF.md")]; (eb, ea), (nb, na) = halves if all(halves) else ((None, None), (None, None))
    if eb != nb: bad("the common part before Section 5 differs")
    if ea != na: bad("the common part from Section 6 on differs")
    if all(halves): say("common part: Sections 1 to 4 %s; Section 6 on %s", "identical" if eb == nb else "DIFFERENT", "identical" if ea == na else "DIFFERENT")
    LEFT = re.compile(r"(once set up|set up from the template|not needed|is off|turned off).{0,30}\b(delete|remove)|\bsample\b|\(example\)|\bXXX\b|\bTODO\b(?!\.md)|\bTBD\b|to be filled", re.I); n_l = 0
    for rel, t in TE.items():
        if not rel.startswith("template/"): continue
        for i, l in enumerate(t.split("\n"), 1):
            n_l += 1
            if l.lstrip().startswith("> Fill-in note:"): continue
            if LEFT.search(l): look("%s line %d (not a %s; looks like something users must delete): %s", rel, i, "fill-in note", l.strip()[:80])
    RES.went(n_l)

    # ---------- item 10: equality and respect (listed for people to look at) ----------
    item("10", "equality and respect: words that may be a problem (listed, for people to look at)")
    EQ = re.compile(r"\bflags?\b|\b(he|she|him|her|his|hers|himself|herself)\b|\b(man|men|woman|women|guys|gentlemen|ladies|manpower|mankind)\b|"
                    r"\b(master|slave|blacklist|whitelist|sanity|dummy|crazy|lame|cripple|handicapped)\b|native speaker|normal (people|users)|"
                    r"\bforeign(ers?)?\b|\b(western|eastern|oriental)\b|\b(China|America|American|USA|Japan|Korea|Europe|Taiwan|Hong Kong|Russia|India)\b|"
                    r"third world|developing countr|\bpoor\b|\brich\b", re.I); n_l = 0
    for rel, t in TE.items():
        for i, l in enumerate(t.split("\n"), 1):
            n_l += 1
            for m in EQ.finditer(l): look("%s line %d \"%s\": %s", rel, i, m[0], l[max(0, m.start() - 30):m.end() + 30].strip())
    RES.went(n_l)

    # ---------- item 11: practice record; nothing marked "not tried" ----------
    def status_key(value):
        return (value or "empty"), not value   # a cell that says "empty" isn't an empty one

    def status_counts(counts):
        return ", ".join(["%s %d" % (label, n) for (label, _), n in counts.items()])

    item("11", "practice record: the same status on every row as in Chinese; nothing in the body marked \"%s\"", "not tried")
    ST = {"做过": "done", "一部分": "partly", "还没": "not yet", "": ""}
    records = [tables.find(texts.get("owner/PRACTICE_RECORD.md", "").split("\n"), head, first="[0-9]+", only=True) for texts, head in ((TZ, ("编号", "做法", "在哪", "哪一种")), (TE, ("No.", "Practice", "Where", "Status")))]
    RZ, RE_ = ({r.n: r for r in x.rows} for x in records)   # line number: the row
    def numbered(r): return r is not None and r.cells is not None and re.fullmatch(r"\d+", r.cells[0]) is not None and r.cells[1] != ""
    if not all(any(numbered(r) and x.its_own(r.n) for r in x.rows) for x in records): die("item 11 found no rows in the practice record; its patterns may be wrong: the table is headed %s in zh, %s in en", "| 编号 | 做法 | 在哪 | 哪一种 |", "| No. | Practice | Where | Status |")
    for x, lang, head in zip(records, (" in zh", " in en"), ("| 编号 | 做法 | 在哪 | 哪一种 |", "| No. | Practice | Where | Status |")): unread("owner/PRACTICE_RECORD.md", x, "the practice record", head, lang)
    kz = collections.Counter(); ke = collections.Counter()
    for i in sorted(set(RZ) | set(RE_)):
        x, y = RZ.get(i), RE_.get(i)
        for lang, r, form in (("zh", x, "| 编号 | 做法 | 在哪 | 哪一种 |"), ("en", y, "| No. | Practice | Where | Status |")):
            if r is not None and not numbered(r): bad("practice record line %d in %s: a line of the table that is not written as %s, with a number and a practice: %s", i, lang, form, r.line.strip()[:100])
        if numbered(x) != numbered(y): bad("practice record line %d: a row in one language only", i); continue
        if not numbered(x): continue
        sz, se = x.cells[3], y.cells[3]
        kz[status_key(sz)] += 1; ke[status_key(se)] += 1
        if x.cells[0] != y.cells[0] or ST.get(sz) != se: bad("practice record line %d: zh %s %s, en %s %s", i, x.cells[0], sz, y.cells[0], se)
    say("rows: zh %s; en %s", status_counts(kz), status_counts(ke))
    NOT = re.compile(r"\bnot tried\b|never tried|not verified|unverified|haven't tried|never done", re.I); n_l = 0
    for rel, t in TE.items():
        if rel == "owner/PRACTICE_RECORD.md": continue
        for i, l in enumerate(t.split("\n"), 1):
            m = NOT.search(l); n_l += 1
            if m: look("%s line %d has \"%s\": %s", rel, i, m[0], l.strip()[:70])
    RES.went(n_l)

    # ---------- item 8: sizes (reported as they are) ----------
    item("8", "sizes of the English files (limits apply to the Chinese set only)")
    tz = te = 0
    for r in BOTH:
        nz, ne = len(TZ[r].encode("utf-8")), len(TE[r].encode("utf-8")); tz += nz; te += ne
        say("%-46s zh %6d  en %6d", r, nz, ne)
    say("total: zh %d bytes, en %d bytes", tz, te)
    RES.went(tz)

    # ---------- the rules sheet (only with --rules-sheet): for people to read before a release; not a check. It is written
    # after the last item. It needs neither the example nor the home page, so it is written also when item 13 can't be checked ----------
    def finish():
        """What people are to read is put together before anything is told of the end, and written once nothing can stop the run any more."""
        all_told()
        notes = [("stopped, item 13 not checked: %s isn't there; the other items were checked, see above", ", ".join(EX_GONE))] if EX_GONE else []
        if SHEET: text, npairs, nlone = sheet.text(TZ, TE, OLD_PAIRS if OLD_SRC else None)
        finishing()
        if SHEET:
            try: files.write_replace(SHEET_AT, text, SHEET_AGAIN)
            except OSError as e:
                RES.undone("rules sheet")
                notes.append(("stopped: the rules sheet was not written: can't write %s (%s) [OSError]; the items were checked, see above", SHEET, privacy.io_reason(e)))
            else: print("\nRules sheet: %d pairs%s, written to the file given", npairs, ", %d lines not paired" % nlone if nlone else "")
        totals(*notes)


    # ---------- item 13 ----------
    item("13", "the example in the repository keeps up with the template (%s)", "examples/README.en.md")
    if EX_GONE:   # no example or no home page in this copy: the other items stand, this one isn't checked, and the run doesn't end with 0
        say("not checked: %s isn't there", ", ".join(EX_GONE))
        RES.undone("item 13")
        finish()
    # The example (in the repository only, not in the packages; read at the start, with the home page) shows four files of
    # a made-up project some weeks after kickoff, each in a part "## N. <title>" (numbered from 1, in order) with one
    # fenced block (``` or ~~~); the path in the title says which: dev-docs/STATUS.md, an entry of
    # dev-docs/DECISIONS.md, a keep-list in notes/keep-lists/, and a task handoff file
    # notes/archive/<task>-handoff-<n>.md, each once. Against the template:
    # - STATUS.md: the title and the "## " headings (any other line starting "#" is read as a line). A line with a label (the words before the first colon) and no date at
    #   its end ([year-month-day]) is one of the template's lines: its label and its words must be the template's, numbers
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
    #   (not, cannot, never, no longer or n't, a word (alone or in brackets; not only, just, merely or
    #   a form of forget or fail) and "to be" at most, no other closing bracket, before move, go, put, place,
    #   archive; not, except or excluding the handoff file),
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
    # - check_en.py also compares the two examples line by line, as item 2 compares the two sets: the kind of line, dates,
    #   pointers to the kit, the number of fields split by "·", backticked parts (those without Chinese the same), bold
    #   parts (their numbers too where both have as many), task numbers "#N", and which of the template's keep-list bold
    #   headings an item has. Numbers in plain text and a sentence added in one language only aren't compared.
    # Not checked: whether the made-up content still reads right; a template line moved to another section or repeated.
    import difflib
    EX_LINES = EX.lstrip("\ufeff").split("\n")
    EX_N = collections.Counter()
    EX_SEP, EX_SEP_RX, EX_DATE_END = ': ', re.compile(': |：'), re.compile('\\[\\d{4}-\\d{2}-\\d{2}\\]$')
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

    def ex_tpl(r): return TE[r].lstrip("\ufeff").split("\n")   # a file of the set, as lines; a byte order mark taken off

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
        return s[len(x):].lstrip(': ' + ": ") if x else s

    def ex_ptrs(line): return [p for p in ptrs(line, False, True) if p[0] != "name"]   # read as item 7 reads the set
    EX_PTR_RX = (EF, EF2, EP, ES)
    EX_SECWORD = re.compile('\\b(?:[Ss]ections?|SECTIONS?) \\d+')

    def ex_status(no, at, block):
        r = "template/dev-docs/STATUS.md"
        if r not in TE: bad("%s part %s shows %s; the template has none", EX_NAME, no, "dev-docs/STATUS.md"); return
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
                        bad("%s line %d: the line starting %r points to %s; the template's line points to %s", EX_NAME, lno, x, sorted(ex_ptrs(body), key=pkey), sorted(ex_ptrs(fixed[x]), key=pkey))
                elif not x and ex_norm(body) in whole:   # a template line without a label, with a date: it points where that line does
                    w = whole[ex_norm(body)]
                    if collections.Counter(ex_ptrs(body)) != collections.Counter(ex_ptrs(w)):
                        bad("%s line %d: the line points to %s; the template's line points to %s", EX_NAME, lno, sorted(ex_ptrs(body), key=pkey), sorted(ex_ptrs(w), key=pkey))
                elif x in fixed and difflib.SequenceMatcher(None, ex_norm(ex_after(body)), ex_norm(ex_after(fixed[x])), autojunk=False).ratio() >= 0.75:
                    look("%s line %d: the line starting %r has a date at its end, so it is read as the project's own, but its words after the label are nearly the template's %r: if it is that line, take the date off and copy the template's words", EX_NAME, lno, x, fixed[x])
                continue
            if not x:   # no label: one of the template's lines word for word (numbers aside)
                if ex_norm(s) not in whole: bad("%s line %d: a line with no date at its end and no label should be one of the template's lines (numbers aside); none reads %r", EX_NAME, lno, s[:60]); continue
                EX_N["status"] += 1
                w = whole[ex_norm(s)]
                if collections.Counter(ex_ptrs(s)) != collections.Counter(ex_ptrs(w)):
                    bad("%s line %d: the line points to %s; the template's line points to %s", EX_NAME, lno, sorted(ex_ptrs(s), key=pkey), sorted(ex_ptrs(w), key=pkey))
                continue
            if x in fixed:
                seen.add(x); EX_N["status"] += 1
                if ex_norm(l) != ex_norm(fixed[x]): bad("%s line %d: the line starting %r isn't worded as in the template (numbers aside): %r; if the project changed it, put the date at its end (%s)", EX_NAME, lno, x, fixed[x], '[year-month-day]')
                elif collections.Counter(ex_ptrs(l)) != collections.Counter(ex_ptrs(fixed[x])):
                    bad("%s line %d: the line starting %r points to %s; the template's line points to %s", EX_NAME, lno, x, sorted(ex_ptrs(l), key=pkey), sorted(ex_ptrs(fixed[x]), key=pkey))
                continue
            near = max(fixed.values(), key=lambda y: difflib.SequenceMatcher(None, ex_norm(l), ex_norm(y), autojunk=False).ratio())
            close = difflib.SequenceMatcher(None, ex_norm(l), ex_norm(near), autojunk=False).ratio() >= 0.6
            bad("%s line %d: the line starting %r has no date at its end (%s), so it should be one of the template's lines, but no line of the template starts so%s", EX_NAME, lno, x, '[year-month-day]', "; the nearest: %r" % near if close else "")
        if not EX_N["status"]: bad("%s part %s: none of the template's lines is shown (a line without a date at its end)", EX_NAME, no)
        left = [x for x in fixed if x not in seen]
        if left: say("part %s: template lines with a label the example doesn't show (not checked): %s", no, "; ".join(left))

    EX_FIELDS = re.compile('(?<=\\.)\\s+·\\s+')
    def ex_fields(l):   # an entry: its start up to the date, then its fields, split after each sentence
        head, sep, rest = l.partition(" · ")
        if not sep: return [l]
        out, pos = [], 0
        for m in EX_FIELDS.finditer(rest): out.append(rest[pos:m.start()]); pos = m.end()   # as EX_FIELDS.split, each piece keeping where it was read
        return [head] + [x.strip() for x in out + [rest[pos:]]]

    def ex_decision(no, at, block):
        r = "template/dev-docs/DECISIONS.md"
        if r not in TE or "2" not in HEADS[r][0]: bad("%s part %s shows a decision; the template has no %s Section 2 to compare with", EX_NAME, no, "DECISIONS.md"); return
        a, b = HEADS[r][0]["2"]
        fmt = [l for l in (ex_block(ex_tpl(r)[a:b]) or []) if l.startswith("- **")]
        if len(fmt) != 1: die("item 13: %s Section 2 has no one-line format in a fenced block; the check may need updating", "DECISIONS.md")
        fmt = fmt[0]; m = re.match(r"^- \*\*(.+?) (\S+)\*\* (\S+) · ", fmt)
        if not m: die("item 13: the format in %s Section 2 doesn't start \"- **<word> <number>** <date> · \"; the check may need updating", "DECISIONS.md")
        es = [(k, l) for k, l in enumerate(block) if l.startswith("- **")]
        if len(es) != 1: bad("%s part %s: one entry expected, found %d", EX_NAME, no, len(es)); return
        k, e = es[0]; lno = at + k + 1
        date = re.escape(m[3])
        for w, rx in [('year', '\\d{4}'), ('month', '\\d{2}'), ('day', '\\d{2}')]: date = date.replace(re.escape(w), rx)
        if not re.match(r"^- \*\*" + re.escape(m[1]) + r" \d+\*\* " + date + " · ", e):
            bad("%s line %d: the entry doesn't start like the format in %s Section 2: %r", EX_NAME, lno, "DECISIONS.md", fmt[:fmt.index(" · ") + 3])
        tf, ef = ex_fields(fmt), ex_fields(e)
        opt = 'only for' in tf[-1]
        if len(ef) != len(tf) and not (opt and len(ef) == len(tf) - 1):
            bad("%s line %d: %d fields; the format in %s Section 2 has %d%s", EX_NAME, lno, len(ef), "DECISIONS.md", len(tf), " (the last may be left out)" if opt else "")
        for i, (x, y) in enumerate(zip(tf, ef)):
            EX_N["fields"] += 1
            lab = ex_label(x) if i else None
            if not lab: continue
            alts = [lab + EX_SEP] + [q[1] for q in re.finditer('["“]([^"”]+)["”]', x)]
            if not any(y.startswith(z) for z in alts): bad("%s line %d: field %d should start %s, as in the format", EX_NAME, lno, i + 1, " or ".join(["%r" % z for z in alts]))

    EX_KEEP = "template/notes/keep-lists/EXAMPLE.md"
    EX_KEEP_B = ex_block(ex_tpl(EX_KEEP)) if EX_KEEP in TE else None
    EX_KEEP_PRE = re.match(r"^(# .+? · )", next((l for l in EX_KEEP_B or [] if l.startswith("# ")), ""))
    if not EX_KEEP_PRE: bad("the template's %s has no keep-list title \"# ... · ...\" in a fenced block; the example's keep-lists aren't compared", EX_KEEP)
    EX_BOLD = re.compile(r"^- \*\*(.+?)\*\*(?:" + ': |：' + ")")
    def ex_sections(lines):   # [(heading, [(index, line)])] under each "## " heading
        out = []
        for k, l in enumerate(lines):
            if l.startswith("## "): out.append((l.rstrip(), []))
            elif out: out[-1][1].append((k, l))
        return out
    EX_KEEP_FIXED = {h: [m[1] for _, l in items for m in [EX_BOLD.match(l)] if m and not m[1].startswith('(')]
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
        for m in re.finditer('[Hh]andoff files?(?:[^,.;?!…，。；？！\\n]|[,.;?!](?=\\w|\\.?/))*?`notes/archive/`', s):
            start = max([b.end() for b in re.finditer('[…，。；？！]|[,.;?!](?!\\w|\\.?/)', s) if b.end() <= m.start()] or [0])
            if re.search("(?i)(?:\\b(?:(?:can)?not|never|no longer)\\b|n['’]t\\b)[^\\w)）]+(?:(?!(?:only|just|merely|forg[eo]t\\w*|fail\\w*)\\b)(?:\\w+|(?<=[(（])\\w+[)）])[^\\w)）]+)?(?:(?:to|be|been|being)[^\\w)）]+){0,2}(?:move[sd]?|moving|go(?:es|ne|ing)?|went|put(?:s|ting)?|place[sd]?|placing|archived?|archiving)\\b|\\b(?:not|except|excluding)\\W+(?:(?:the|its|a|any)\\W+)?handoff files?\\b", s[start:m.end()]): continue   # said with "not"
            if re.search('(?i)\\b(?:from|out of)(?:\\s+the)?$', s[:m.end() - len("`notes/archive/`")].rstrip()): continue   # taken out of it
            mid = s[m.start():m.end() - len("`notes/archive/`")]
            other = [f for f in re.finditer(r"`[^`\n]*/`", mid) if not re.search('(?i)\\b(?:from|out of)(?:\\s+the)?$', mid[:f.start()].rstrip())]
            if not other: return True   # no other backticked folder for it on the way (one it comes from is fine)
        return False

    def ex_handoff(no, at, block):
        r = "template/dev-docs/TASKS.md"
        if r not in TE: bad("%s part %s shows a handoff file; the template has no %s to say how they are named", EX_NAME, no, "dev-docs/TASKS.md")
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
        for m in EX_SECWORD.finditer(rest): bad("%s line %d: %r names a section in a way the check can't read; %s", EX_NAME, k + 1, m[0], 'write it as "`<file>` Section N"')
    EX_KIT = set(FE) | {x[len("template/"):] for x in FE if x.startswith("template/")}
    EX_TOPS = {x.split("/")[0] for x in EX_KIT if "/" in x}
    EX_DIRS = {x.rsplit("/", 1)[0] + "/" for x in EX_KIT if "/" in x}   # folders that hold files of the kit
    EX_TPL_TEXT = "\n".join(t for r, t in TE.items() if r.startswith("template/"))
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
        for rx in ['(?i)["“]([^"”\\n]+)["”] on the home[ -]?page', '(?i)the home[ -]?page(?:\\\'s)?(?: section| heading)? ["“]([^"”\\n]+)["”]']:
            for m in re.finditer(rx, line):
                EX_N["home"] += 1
                if m[1].strip() not in EX_HOME_HEADS: bad("%s line %d: names %r on the home page; %s has no such heading", EX_NAME, k + 1, m[1], "README.en.md")
    if not EX_N["home"] and re.search('(?i)home[ -]?page', EX): bad("%s names the home page, but no heading of it in quotes could be read; %s", EX_NAME, 'write it as "<heading>" on the home page')

    # privacy; then examples/ itself
    SCAN.tell(EX_NAME, HOME_NAME)
    if not PERSONAL: RES.note("personal items not checked in the example and the home page: --no-personal-check (for this run only)")
    for x in sorted(os.listdir(EX_DIR)):
        if os.path.isdir(os.path.join(EX_DIR, x)): bad("%s: %s holds only %s and %s, no folders", "examples/" + x + "/", "examples/", "README.md", "README.en.md")
    for x in sorted(EX_FILES):
        if x not in ("README.md", "README.en.md"): bad("%s: %s holds only %s and %s; the check reads no other file", "examples/" + x, "examples/", "README.md", "README.en.md")
    # the two examples, line by line, as item 2 compares the two sets (the made-up project's own names aside: they are
    # translated)
    def ex_shape(l):
        if not l.strip(): return "blank line"
        if EX_FENCE.match(l): return "fence"
        m = re.match(r"^(#{1,6}) ", l)
        if m: return "heading " + m[1]
        return "list item" if re.match(r"^\s*(?:[-*+]|\d+\.) ", l) else "line of text"
    EXZ_LINES = EXZ.lstrip("\ufeff").split("\n")
    ex_own_z = {m[0] for l in EXZ_LINES if l.startswith("## ") for _, rx in EX_KINDS[2:] for m in [re.search(rx, l)] if m}
    EX_CJK = re.compile(r"[\u3400-\u9fff\uf900-\ufaff\u3000-\u303f\uff00-\uffef]")
    EX_BOLD_Z = re.compile(r"^- \*\*(.+?)\*\*(?:：|:(?![/\\]))")
    def ex_keep_heads(lines, rx, ph):   # the template's keep-list bold headings, in order, placeholders left out
        return [m[1] for l in (ex_block(lines) or []) for m in [rx.match(l)] if m and not m[1].startswith(ph)]
    EX_KH_Z = ex_keep_heads(TZ[EX_KEEP].lstrip("\ufeff").split("\n"), EX_BOLD_Z, "（") if EX_KEEP in TZ else []
    EX_KH_E = ex_keep_heads(ex_tpl(EX_KEEP), EX_BOLD, "(") if EX_KEEP in TE else []
    def ex_pair_ptrs(line, zh, own):   # pointers to the kit's files and to the phase guides
        return collections.Counter(p for p in ptrs(line, zh).elements() if p[0] == "phase" or (p[1] not in own and resolve(p[1])))
    if len(EXZ_LINES) != len(EX_LINES): bad("%s has %d lines, %s %d; the two go line by line", "examples/README.md", len(EXZ_LINES), EX_NAME, len(EX_LINES))
    else:
        for k, (x, y) in enumerate(zip(EXZ_LINES, EX_LINES), 1):
            EX_N["pair"] += 1
            if ex_shape(x) != ex_shape(y): bad("examples line %d: the Chinese line is a %s, the English line a %s", k, ex_shape(x), ex_shape(y)); continue   # a kind of line (a heading with its marks)
            dz, de = (sorted(m[0] for m in re.finditer(r"\d{4}-\d{2}-\d{2}", t)) for t in (x, y))
            if dz != de: bad("examples line %d: dates differ: zh %s; en %s", k, dz, de)
            if x.count("·") != y.count("·"): bad("examples line %d: fields split by \"·\" differ: zh %d; en %d", k, x.count("·"), y.count("·"))
            pz, pe = ex_pair_ptrs(x, True, ex_own_z), ex_pair_ptrs(y, False, ex_own)
            if pz != pe: bad("examples line %d: pointers differ: zh %s; en %s", k, sorted((pz - pe).elements(), key=pkey), sorted((pe - pz).elements(), key=pkey))
            cz, ce = [m[1] for m in re.finditer(r"`([^`]+)`", x)], [m[1] for m in re.finditer(r"`([^`]+)`", y)]
            if len(cz) != len(ce): bad("examples line %d: backticked parts differ: zh %d; en %d", k, len(cz), len(ce))
            else:
                miss = left_over([c for c in cz if not EX_CJK.search(c)], ce)
                if miss: bad("examples line %d: backticked in the Chinese line but not in the English (or not as many times): %s", k, ", ".join(sorted(miss)))
            bz, be = [m[1] for m in re.finditer(r"\*\*(.+?)\*\*", x)], [m[1] for m in re.finditer(r"\*\*(.+?)\*\*", y)]
            if len(bz) != len(be): bad("examples line %d: bold parts differ: zh %d; en %d", k, len(bz), len(be))
            else:
                for u, v in zip(bz, be):
                    nu, nv = re.findall(r"\d+", u), re.findall(r"\d+", v)
                    if nu and len(nu) == len(nv) and sorted(nu) != sorted(nv): bad("examples line %d: the numbers in bold differ: zh %r; en %r", k, u, v)
            hz, he = (sorted(m[0] for m in re.finditer(r"#\d+", t)) for t in (x, y))
            if hz != he: bad("examples line %d: task numbers differ: zh %s; en %s", k, hz, he)
            mz, me = EX_BOLD_Z.match(x), EX_BOLD.match(y)
            if mz and me:
                iz = EX_KH_Z.index(mz[1]) if mz[1] in EX_KH_Z else None
                ie = EX_KH_E.index(me[1]) if me[1] in EX_KH_E else None
                if iz != ie: bad("examples line %d: the keep-list bold headings don't match: zh %r, en %r", k, mz[1], me[1])
    say("%s and %s compared line by line: %d lines", "examples/README.md", EX_NAME, EX_N["pair"] - (EX_LINES[-1:] == [""]))
    say("%s: %d parts; %s lines compared with the template: %d (the project's own, dated: %d); decision fields: %d; keep-list bold headings: %d", EX_NAME, len(EX_PARTS), "STATUS.md", EX_N["status"], EX_N["own"], EX_N["fields"], EX_N["labels"])
    say("pointed to: sections %d; paths of the kit %d (the made-up project's own: %d); home page headings %d", EX_N["sections"], EX_N["paths"], EX_N["own paths"], EX_N["home"])
    say("read: %s", "; ".join(EX_READ))

    RES.went(1); finish()


WHOLE = True
