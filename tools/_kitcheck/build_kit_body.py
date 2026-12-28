"""What build_kit.py does when it runs: the checks themselves. How to run it, and what it checks, is at the top of
build_kit.py. Internal: build_kit.py loads this file, with the other parts of this folder named in __init__.py, from this
folder only, and calls run(); see the loader there."""
import calendar, collections, datetime, errno, hashlib, html, io, json, os, pathlib, re, shutil, stat, subprocess, sys, tempfile, zipfile
import builtins
_TOOLS = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))   # the tools folder: this file is in its _kitcheck


def run(argv, _KC, invocation):
    """All counters and callbacks belong to this invocation."""
    kitfiles, result, privacy, scan, packed, second, madeup = (_KC[n] for n in ("files", "result", "privacy", "scan", "packed", "second", "madeup"))   # ("files" below is a package's files)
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
    def out_flush():   # at a stop, and noted as one first, so that whatever comes of the rest nothing is put in place: what is held back goes out; where its screen is gone, the reason still goes to the other one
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
        try: sys.stderr.write("stopped: what it printed couldn't be shown any more (I/O error); nothing written to the output folder\n"); sys.stderr.flush()
        except (OSError, ValueError): gone()
        raise SystemExit(2)
    def finishing():   # every check is done: from here on neither a TERM or HUP, nor Ctrl-C, nor a screen that is gone stops the run, so the output folder is put in place whole or not at all, and said so
        if ENDED or invocation.swallowed:   # a stop that came inside a clean-up, where Python drops it: the run still ends here, with nothing written
            out_flush()
            if KeyboardInterrupt in invocation.swallowed and not ENDED: crashed(KeyboardInterrupt, None, None)   # says so, exit 2
            # else: a stop of the tool itself (die, ended), already told as it came
            raise SystemExit(2)
        flush(); hold(); FINISHING.append(1)   # first what is held back: a screen gone by now still stops the run
    def die(f, *a):
        out_flush()
        print("stopped: " + f, *a, file=sys.stderr)
        sys.exit(2)
    def stop(msg): die("%s", msg)   # what _kitcheck/files.py says
    def crashed(t, v, tb):
        # No traceback, exception data, file names or untrusted system messages.
        out_flush()
        try:
            kind = "interrupted (Ctrl-C)" if issubclass(t, KeyboardInterrupt) else "the build itself failed (%s)" % privacy.failure_kind(t, v)   # a class name and the system's words only
            sys.stderr.write("stopped: %s; nothing written to the output folder\n" % kind)
            sys.stderr.flush()
        except (OSError, ValueError, AttributeError): pass
        raise SystemExit(2)
    invocation.on_error = crashed
    def ended(n, frame):   # TERM, or HUP (its terminal closed): ends the run as Ctrl-C does, so the private folder goes
        hold(); ENDED.append(n)   # a second one does not cut that short
        out_flush()
        try: sys.stderr.write("stopped: the run was ended from outside (signal %d)\n" % n); sys.stderr.flush()
        except (OSError, ValueError, AttributeError): nowhere(2)
        raise SystemExit(2)
    invocation.on_end = ended
    def read_bytes(p):   # a file that can't be read or isn't a plain file stops the run
        if os.path.exists(p) and not stat.S_ISREG(os.stat(p).st_mode): die("%s is not a plain file", p)
        try:
            with open(p, "rb") as f: return f.read()
        except OSError as e: die("can't read %s (%s) [%s]", p, privacy.io_reason(e), privacy.io_kind(e))
    def read(p, as_it_is=False):   # text: also stops when it isn't UTF-8; Windows line endings are read as plain ones, unless as_it_is
        try: return (lambda t: t if as_it_is else t.replace("\r\n", "\n"))(read_bytes(p).decode("utf-8"))
        except UnicodeDecodeError: die("%s is not UTF-8 text", p)
    def plain_files(base):
        # Every file under base, by its path relative to base. The folder given being a link, a link, a pipe, or anything
        # else that isn't a plain file under it, and a folder that can't be listed stop the run (a pipe would make it wait
        # forever; a link could bring a file from outside into the packages; a folder skipped would leave its files out
        # unnoticed), and so does a folder that isn't there or has no files. See _kitcheck/files.py.
        return kitfiles.tree(base, stop)
    args = argv; words_file = None
    if "--words" in args:
        k = args.index("--words")
        if k + 1 >= len(args): die("--words needs a file, or - for what comes in on the standard input")
        words_file = args[k + 1]; del args[k:k + 2]
        if not words_file.strip(): die("--words was given an empty file name (a variable left empty?). Nothing was built")
    no_personal = "--no-personal-check" in args
    if no_personal: args.remove("--no-personal-check")
    if len(args) != 5: die("usage: see the top of this file")
    for k, a in enumerate(args, 1):
        if not a.strip(): die("argument %d is empty (a variable left empty?); nothing was built", k)
    SRC, MANIFEST, LICENSE, REF, OUT = args
    bad_sample = invocation.trust("samples", privacy.sample_wrong())   # tried first: what the search finds is trusted from here on
    if bad_sample: die("the made-up sample %d of _kitcheck/privacy.py is missing, or the search for personal items and words gets it wrong, so that search can't be trusted. Nothing was built", bad_sample)
    bad_text = invocation.trust("texts", madeup.wrong(packed))   # then all the way from a text to the line that tells what is in it, and made-up packages
    if bad_text: die("group %d of the made-up texts in _kitcheck/madeup.py doesn't come out as it has to: something in them isn't found, or told right, so what this run would say can't be trusted. Nothing was built", bad_text)
    personal = os.environ.get("SELF_CHECK_PERSONAL", "")
    PERSONAL, wrong = privacy.personal_items(personal)   # "category=word"
    if wrong: die("SELF_CHECK_PERSONAL: part %d %s. Nothing was built", wrong[0], wrong[1])   # only the part's number is printed, never the part
    RULES.extend(PERSONAL)
    if not PERSONAL and not no_personal:
        die("no personal items given (SELF_CHECK_PERSONAL), so nothing was built. Give them; or, only when the owner has said "
            "for this run that they need not be checked, add --no-personal-check (for this run only; ask again next time)")
    if PERSONAL and no_personal: print("  personal items given: --no-personal-check is ignored, they are scanned")
    words = ""   # the word list, reminders too; read first, so that a bad line stops the run here
    if words_file is not None:
        try: words = sys.stdin.buffer.read().decode("utf-8") if words_file == "-" else read(words_file, as_it_is=True)   # privacy.py knows each way a line can end
        except (OSError, ValueError, AttributeError): die("the word list can't be read from the standard input")
        WORDS, why = privacy.word_list(words)
        if why: die("%s", why)
        RULES.extend(WORDS)
    LOOK = second.Look(personal, words, no_personal)   # the second search: it reads what is looked for by itself
    if not LOOK.same_rules(RULES): die("the two searches (_kitcheck/privacy.py and _kitcheck/second.py) don't read the personal items or the word list alike, so what this run would find can't be trusted. Nothing was built")
    if kitfiles.inside(OUT, SRC): die("the output folder is inside the sources; give a folder outside them")   # by what the folders are, not how they are written
    if not shutil.which("pandoc"): die("pandoc not found; install it first")
    COMPARE = os.path.join(_TOOLS, "compare_md_docx.py")
    LANGS = ("zh", "en"); FAILED = result.Failures(print); fail, FAIL = FAILED.fail, FAILED.failed
    def sha(b): return hashlib.sha256(b).hexdigest()
    def text(p):   # md files and LICENSE go in with LF line endings, also from a copy whose line endings were turned into CRLF
        b = read_bytes(p).replace(b"\r\n", b"\n")
        try: b.decode("utf-8")
        except UnicodeDecodeError: die("%s is not UTF-8 text", p)
        return b

    def message(stream): return "; ".join(stream.strip().split("\n"))   # what another program said, on one line

    def conclusion(status):
        return "\nResult: %s%s%s" % (status, "" if PERSONAL else "; personal items were not scanned (--no-personal-check, for this run only)", "" if words_file else "; no word list given (--words): only the personal items, and what looks suspicious, were scanned")

    # ---------- the two self-checks, before anything is made: what they tell to fix or to judge isn't packed ----------
    given = (["--words", "-"] if words_file is not None else []) + (["--no-personal-check"] if no_personal else [])
    def as_they_are():   # what goes into the packages: a file changed after the self-checks read it is one that nobody checked
        try: return {p: os.path.isfile(p) and sha(pathlib.Path(p).read_bytes()) for p in (MANIFEST, LICENSE, *second.files(SRC).values())}   # what is no file (a named pipe, say) the self-checks tell; reading it could wait for ever
        except OSError: return None
    checked = as_they_are()
    print("Self-checks (each on its own prints all it finds):")
    for tool, rest in (("self_check.py", [MANIFEST]), ("check_en.py", [os.path.join(SRC, "en")])):
        try: r = subprocess.run([sys.executable, "-B", os.path.join(_TOOLS, tool), os.path.join(SRC, "zh"), *rest, *given], input=words, capture_output=True, encoding="utf-8", timeout=600, env=dict(os.environ, PYTHONUTF8="1"))
        except (OSError, UnicodeError, subprocess.TimeoutExpired) as e: die("%s didn't come to an end (%s), so nothing was built", tool, type(e).__name__)
        if r.returncode not in (0, 1): die("%s could not check everything (exit code %d), so nothing was built: %s", tool, r.returncode, message(r.stderr))
        found = [l.strip() for l in r.stdout.split("\n") if l.startswith(("  FIX: ", "JUDGE: "))]
        if r.returncode == 0 and not found: print("  %s: nothing to fix or to judge", tool); continue
        for l in found: fail("%s: %s", tool, l if l.startswith("FIX") else "%s of the things it lists are not judged yet; run it by itself, with the same word list and personal items: it says what to do" % l.split()[1])
        if not found: die("%s ends with 1 and doesn't say why, so nothing was built", tool)
    if FAIL:
        invocation.trust("registered", 0); print("%s", conclusion("%d problems in the self-checks; nothing was built" % len(FAIL)))
        sys.exit(1)

    # ---------- manifest and version ----------
    man = read(MANIFEST)
    NAME, _ = _KC["manifest"].name_field(man)
    if not NAME: die("no Name line in the manifest")
    try:
        ROWS_WITH_LINES = [row.record() for row in _KC["manifest"].parse(man)]
    except _KC["manifest"].Invalid as problem:
        die("%s", problem.diagnostic())
    ROWS = [r[1:] for r in ROWS_WITH_LINES]
    if not ROWS: die("no rows in the manifest: no line of it reads as a row of the table of files (five cells between \"|\": the file in backticks; \"the same path\" or a path in backticks; then yes or no three times)")
    kitfiles.not_a_link(SRC, stop)   # the sources are looked at, from <src> down, before anything in them is read
    HAVE = {lang: set(plain_files(os.path.join(SRC, lang))) for lang in LANGS}
    def top_entry(lang):
        # Select the first heading before trying its syntax. A malformed latest date must not promote an older entry.
        t = read(os.path.join(SRC, lang, "kit", "CHANGELOG.md"))
        m = _KC["manifest"].latest_entry(t)
        if not m: die("no version entry in %s", lang + "/kit/CHANGELOG.md")
        date = tuple(int(x) for x in m.group(2, 3, 4))
        try:
            datetime.date(*date)
        except ValueError:
            die("the top changelog entry has an invalid calendar date")
        if not 1980 <= date[0] <= 2107:
            die("the top changelog date cannot be stored in a ZIP file")
        return m[1], date

    VER, DATE = top_entry("zh")
    if top_entry("en") != (VER, DATE): die("the top entries of the two changelogs differ")
    child_env = dict(os.environ, SOURCE_DATE_EPOCH=str(calendar.timegm(DATE + (12, 0, 0))))   # pandoc puts this time in the Word properties
    print("Manifest: %d rows. Version %s, %s", len(ROWS), VER, "%04d-%02d-%02d" % DATE)
    listed = {r[0] for r in ROWS if r[0] != "LICENSE"}
    for lang in LANGS:
        have = HAVE[lang]
        for f in sorted(have - listed):
            fail("%s is not in the manifest", lang + "/" + f)
        for f in sorted(listed - have):
            fail("%s is in the manifest, not in the sources", lang + "/" + f)
    if FAIL: die("the sources and the manifest don't match")
    SRC_IDS = [(kitfiles.folder_ids(SRC), "the sources")]   # <src> and every folder under it, to tell a second name of any of them
    parent = kitfiles.outdir_preflight(OUT, SRC_IDS, stop)
    with invocation.registering():
        tmp = kitfiles.stage(parent, stop)   # on the way to the output folder, which must not be there yet
        identity = os.lstat(tmp)
        marker_text = None
        def same_stage():
            if not os.path.samestat(identity, os.lstat(tmp)):
                raise OSError(errno.ESTALE, "the private folder was replaced")
            if marker_text is not None:
                with open(os.path.join(tmp, "stage-mark"), encoding="ascii") as mark:
                    if mark.read() != marker_text:
                        raise OSError(errno.ESTALE, "the private marker changed")

        def clean():
            hold()
            invocation.cleanup = None
            try:
                same_stage()
                shutil.rmtree(tmp, True)
                if not os.path.lexists(tmp): return
            except FileNotFoundError:
                if not os.path.lexists(tmp): return
            except (OSError, ValueError):
                pass
            # Never follow a replacement or reveal a local path on stderr.
            print("warning: staging cleanup incomplete; check the output parent for a temporary folder", file=sys.stderr)

        invocation.cleanup = clean
    token = os.urandom(16).hex()
    with open(os.path.join(tmp,"stage-mark"),"x",encoding="ascii") as mark:
        mark.write(token)
    marker_text = token
    MADE = os.path.join(tmp, "result")   # everything is made here, and put at OUT only if every check passed
    os.mkdir(MADE)

    def write_product(prefix, rel, data):
        # Only create descendants of an existing result directory. If the
        # stage vanished, do not implicitly re-create its parent chain.
        same_stage()
        parent = MADE
        components = [prefix] + rel.split("/")
        for component in components[:-1]:
            parent = os.path.join(parent,component)
            try: os.mkdir(parent)
            except FileExistsError:
                if not stat.S_ISDIR(os.lstat(parent).st_mode): raise
        with open(os.path.join(parent,components[-1]), "wb") as output:
            output.write(data)

    ref = os.path.join(tmp, "reference.docx"); REF_B = read_bytes(REF); pathlib.Path(ref).write_bytes(REF_B)

    # ---------- Word files: made once per language, the same bytes go into both packages ----------
    COUNTS = re.compile(rb"\s*<(Pages|Words|Characters|CharactersWithSpaces|Lines|Paragraphs|TotalTime)>[^<]*</\1>")
    def same_date(docx):
        # pandoc copies a few parts from the reference file with that file's own date and mode: give every part the
        # version's date and the mode the zip files use. docProps/app.xml also comes from the reference file, with that
        # file's own numbers (83 words, 1 page, ...): take them out; Word counts again when it saves the file
        old = zipfile.ZipFile(io.BytesIO(docx)); new = io.BytesIO()
        with zipfile.ZipFile(new, "w") as z:
            for i in old.infolist():
                n = zipfile.ZipInfo(i.filename, DATE + (0, 0, 0)); n.create_system = 3; n.external_attr = 0o100644 << 16
                b = old.read(i.filename)
                if i.filename == "docProps/app.xml": b = COUNTS.sub(b"", b)
                z.writestr(n, b, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        return new.getvalue()
    def checked_result(path, process):
        """Require a complete versioned record and matching public diagnostics.
        Missing or interrupted comparisons must never look like a content diff.
        """
        if process.returncode not in (0, 1) or process.stderr: return False

        def unique(pairs):
            obj = dict(pairs)
            if len(obj) != len(pairs): raise ValueError("duplicate report fields")
            return obj

        try:
            with open(path,encoding="ascii") as stream:
                record = json.load(stream,object_pairs_hook=unique)
        except (OSError,ValueError,RecursionError): return False
        if type(record) is not dict or set(record) != {"version","checks"}: return False
        if type(record["version"]) is not int or record["version"] != 1: return False
        checks = record["checks"]
        if type(checks) is not list or len(checks)!=3 or any(type(b) is not bool for b in checks):
            return False
        if process.returncode != int(not all(checks)): return False
        lines = process.stdout.splitlines()
        if len(lines) != 3: return False
        near = r"(?:, near line \d+ of the md)?"
        difference = (r": piece \d+ \(the md has \d+, the Word file \d+\): "
                      r"(?:the Word file has more pieces than the md|"
                      r"the md has more pieces than the Word file|"
                      r"the first difference is at character \d+ of the piece "
                      r"\(\d+ characters in the md, \d+ in the Word file\))" + near)
        missing = r"; \d+ not found in the md as written: piece \d+(?:, \d+){0,4}"
        forms = (
            ("check 1 (both to plain text): ", r"same (\d+) \1",
             r"DIFFERENT \d+ \d+ \(spaces left out\); the first difference is at character \d+"+near),
            ("check 2 (straight from the Word file): ", r"all lines found in order",
             r"MISSING \d+: lines? \d+(?:, \d+){0,4} of the md(?: and more)?"),
            ("check 3 (code, every character): ", r"\d+ pieces, all the same",
             r"DIFFERENT(?=[:;])(?:"+difference+r")?(?:"+missing+r")?"))
        return all(line.startswith(prefix) and re.fullmatch(yes if passed else no, line[len(prefix):])
                   for line, passed, (prefix, yes, no) in zip(lines, checks, forms))


    def how_it_ended(r):
        """How a comparison ended that didn't come to a result, and what it says itself: its own sentence, or else the system's words for
        an error, or the kind of an error. Nothing else of what it wrote is shown: that could quote a path, or a piece of the text."""
        for line in reversed(r.stderr.split("\n")):   # the last one that says something of this: Python itself may write more after it
            own = re.fullmatch(r"(?:stopped, )?(not compared: [ -~]+)", line)
            system, kind = re.search(r"\[Errno (\d{1,4})\]", line), re.match(r"(?:\w+\.)*([A-Z][A-Za-z]*(?:Error|Exception|Exit|Interrupt|Expired))(?=:|$)", line)
            if own or system or kind: break
        said = own[1] if own else privacy.io_reason(OSError(int(system[1]), "")) if system else kind[1] if kind else None
        return "%s%s" % ("ended by signal %d" % (-r.returncode,) if r.returncode < 0 else "exit code %d" % r.returncode, "; %s" % said if said else "")

    print("\nWord files (converted with pandoc; text taken out of the Word file and compared with the md)")
    WORD, WORD_PATHS = {}, {}
    for lang in LANGS:
        for row, src, dest, ex, nw, word in ROWS_WITH_LINES:
            if not word: continue
            a, b = os.path.join(tmp, "in.md"), os.path.join(tmp, "out.docx")
            pathlib.Path(a).write_bytes(text(os.path.join(SRC, lang, src)))
            md_path, doc_path = lang + "/" + src, lang + "/" + src[:-3] + ".docx"
            r = subprocess.run(["pandoc", a, "-f", "gfm", "-o", b, "--reference-doc=" + ref, "--preserve-tabs",
                                "-V", "lang=" + {"zh": "zh-CN", "en": "en-US"}[lang]], env=child_env, capture_output=True, text=True)
            if r.stderr.strip(): print("  pandoc, %s: %s", md_path, message(r.stderr))
            if r.returncode: die("pandoc failed on %s", md_path)
            d = same_date(pathlib.Path(b).read_bytes()); pathlib.Path(b).write_bytes(d)
            report = os.path.join(tmp, "compare-%s-%d.json" % (lang, row))
            try:
                r = subprocess.run([sys.executable, "-B", COMPARE, a, b, "--result-json", report],
                                   env=child_env, capture_output=True, text=True, timeout=300)
            except (OSError, UnicodeError, subprocess.TimeoutExpired) as e:
                die("couldn't compare %s with its Word file: comparison did not complete (%s)", md_path, "it couldn't be started: %s [%s]" % (privacy.io_reason(e), privacy.io_kind(e)) if isinstance(e, OSError)
                    else "what it wrote isn't UTF-8 text" if isinstance(e, UnicodeError) else "no answer in %d seconds" % e.timeout)
            if not checked_result(report,r):
                die("couldn't compare %s with its Word file: incomplete or inconsistent comparison result (%s)", md_path, how_it_ended(r))
            print("  %s: %s", doc_path, "the same as the md (all three checks)" if r.returncode == 0 else "DIFFERENT")
            if r.returncode:
                fail("%s: %s", md_path, message(r.stdout))
            WORD_PATHS[lang, src] = doc_path; WORD[lang, src] = pathlib.Path(b).read_bytes()
            write_product("word", doc_path, WORD[lang, src])
    print("  %d Word files", len(WORD))
    PROPS, TAG = ("docProps/core.xml", "docProps/app.xml", "docProps/custom.xml"), re.compile(r"<([\w:]+)(?: [^>]*)?>([^<]*)</\1>")
    print("\nWord metadata: every value found, with how many files have it")
    meta = collections.OrderedDict()
    def add_meta(label, value): meta.setdefault(label, collections.Counter())[value] += 1

    for (lang, src), b in WORD.items():
        z = zipfile.ZipFile(io.BytesIO(b))
        for part in PROPS:
            if part not in z.namelist(): continue
            x = z.read(part).decode("utf-8")
            part_name = part.split("/")[-1]
            for mm in TAG.finditer(x):
                add_meta("%s <%s>" % (part_name, mm[1]), html.unescape(mm[2]))   # as Word shows it, so that what is looked for is known in it and hidden
            if part.endswith("custom.xml"):
                add_meta("%s properties" % part_name, "%d" % len(re.findall(r"<property ", x)))
        for i in z.infolist():
            when = "%04d-%02d-%02d %02d:%02d:%02d" % i.date_time
            add_meta("entry dates inside the Word files", when)
            if i.date_time != DATE + (0, 0, 0) or i.external_attr >> 16 != 0o100644:
                fail("%s: %s has another date or mode", WORD_PATHS[lang, src], i.filename)
    def shown(value): return privacy.HIDDEN if privacy.places(value, RULES) or LOOK.places(value) else value   # not the value when anything of it is looked for: what the sources hold was looked through before, and a value can come from the reference file
    for label, values in meta.items(): print("  %s: %s", label, "; ".join("%r x%d" % (shown(v), n) for v, n in values.items()))

    # ---------- the two packages ----------
    PKGS, FROM = collections.OrderedDict(), {}
    package_plan = [(_KC["manifest"].package_name(NAME, kind, VER), col) for kind, col in (("existing", 2), ("new", 3))]
    # The contract is derived from the parsed manifest and the frozen source/
    # conversion bytes. It is never inferred by listing the output directory.
    delivery = {}
    zip_contents = {name: {} for name, _ in package_plan}
    for pair, path in WORD_PATHS.items():
        delivery[os.path.join("word", path)] = sha(WORD[pair])
    for _, src, dest, ex, nw, word in ROWS_WITH_LINES:
        for (pkg, _), include in zip(package_plan, (ex, nw)):
            if not include: continue
            members = zip_contents[pkg]
            if src == "LICENSE":
                members[dest] = sha(text(LICENSE))
            else:
                for language in LANGS:
                    relative = language + "/" + dest
                    members[relative] = sha(text(os.path.join(SRC, language, src)))
                    if word: members[relative[:-3] + ".docx"] = sha(WORD[(language,src)])
    for pkg, members in zip_contents.items():
        for rel, digest in members.items(): delivery[os.path.join(pkg,rel)] = digest

    def check_archive(pkg, archive):
        names = zip_contents[pkg]
        folders = {r[:i+1] for r in names for i,c in enumerate(r) if c=="/"}
        entries = archive.infolist()
        if len(entries)!=len(names)+len(folders) or set(archive.namelist())!=set(names)|folders:
            return False
        return all((not i.file_size and i.is_dir()) if i.filename in folders
                   else sha(archive.read(i))==names[i.filename] for i in entries)

    for pname, col in package_plan:
        files, src_of, place, under = collections.OrderedDict(), {}, {}, {}
        FROM[pname] = {}
        def put(row, rel, b, src):
            low = rel.lower(); folders = [rel[:k] for k, c in enumerate(rel) if c == "/"]
            if low in place:
                fail("%s: two rows of the manifest put a file at %s (%s and %s); the first is kept", pname, rel, src_of[place[low]], src)
                return
            if low in under:
                fail("%s: the manifest puts a file at %s, which is also a folder (%s is in it); the file is left out", pname, rel, under[low][1])
                return
            for u in folders:
                if u.lower() in place:
                    fail("%s: the manifest puts %s in %s, which is also a file; it is left out", pname, rel, place[u.lower()])
                    return
                if u.lower() in under and under[u.lower()][0] != u:
                    fail("%s: two folders differ only in capital and small letters (%s and %s); on many computers they are one folder", pname, under[u.lower()][0], u)
                    return
            place[low] = rel
            files[rel], src_of[rel], FROM[pname][rel] = b, src, row
            for u in folders: under.setdefault(u.lower(), (u, rel))
        for row, src, dest, ex, nw, word in ROWS_WITH_LINES:
            if not (ex if col == 2 else nw): continue
            if src == "LICENSE":
                put(row, dest, text(LICENSE), src)
                continue
            for lang in LANGS:
                put(row, lang + "/" + dest, text(os.path.join(SRC, lang, src)), src)
                if word: put(row, lang + "/" + dest[:-3] + ".docx", WORD[lang, src], src)
        if "LICENSE" not in src_of.values():
            fail("%s: %s is not in the package: no row of the manifest puts it there", pname, "LICENSE")
        for rel, b in files.items():
            write_product(pname,rel,b)
        PKGS[pname] = files
        print("\n%s: %d files, %d bytes", pname, len(files), sum(len(b) for b in files.values()))

    def write_zip(path, files):
        dirs = {r[:k + 1] for r in files for k, c in enumerate(r) if c == "/"}
        with zipfile.ZipFile(path, "w") as z:
            for n in sorted(set(files) | dirs):
                i = zipfile.ZipInfo(n, DATE + (0, 0, 0)); i.create_system = 3
                if n.endswith("/"): i.external_attr = (0o40755 << 16) | 0x10; z.writestr(i, b"")
                else:
                    i.external_attr = 0o100644 << 16; i.compress_type = zipfile.ZIP_DEFLATED
                    z.writestr(i, files[n], compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)

    print("\nZip files (made, then opened again and unpacked into a new folder)")
    for pname, files in PKGS.items():
        zp = os.path.join(MADE, pname + ".zip"); write_zip(zp, files); raw = pathlib.Path(zp).read_bytes()
        print("  %s: %d bytes, sha256 %s", pname + ".zip", len(raw), sha(raw))
        z = zipfile.ZipFile(io.BytesIO(raw)); infos = z.infolist()
        if not FAIL and not check_archive(pname,z):
            die("archive differs from the requested delivery")
        delivery[pname+".zip"] = sha(raw)
        if z.comment: fail("%s: the zip has a comment", pname)
        if sorted(i.filename for i in infos if not i.filename.endswith("/")) != sorted(files): fail("%s: zip entries differ from the package", pname)
        for i in infos:
            parts = i.filename.rstrip("/").split("/")
            if any(p.startswith(".") or p in ("__MACOSX", "Thumbs.db", "desktop.ini") for p in parts): fail("%s: hidden or system entry %s", pname, i.filename)
            if i.extra or i.comment: fail("%s: extra field or comment on %s", pname, i.filename)
            if not re.fullmatch(r"[A-Za-z0-9_./-]+", i.filename): fail("%s: name not allowed: %s", pname, i.filename)
        unpack = tempfile.mkdtemp(prefix="unzip-", dir=tmp); z.extractall(unpack); got = {}
        for d, _, fs in os.walk(unpack):
            for f in fs: got[os.path.relpath(os.path.join(d, f), unpack).replace(os.sep, "/")] = pathlib.Path(d, f).read_bytes()
        diff = sorted(set(got) ^ set(files)) + [r for r in files if r in got and got[r] != files[r]]
        if diff: fail("%s: unpacked files differ: %s", pname, repr([*diff[:5]]))
        n_dir = sum(1 for i in infos if i.filename.endswith("/"))
        print("    %d files and %d folders; unpacked again: %s", len(infos) - n_dir, n_dir, "every file there, every byte the same" if not diff else "DIFFERENT")
        vals = collections.Counter(("folder" if i.filename.endswith("/") else "file", i.create_system, oct(i.external_attr >> 16), "%04d-%02d-%02d %02d:%02d" % i.date_time[:5], i.flag_bits, i.compress_type) for i in infos)
        for k, n in vals.items():
            # ZIP attributes are observed values, not counts.
            print("    %s entries: system %s, mode %s, date %s, flag bits %s, method %s: %d",
                  k[0], str(k[1]), k[2], k[3],
                  str(k[4]), str(k[5]), n)

    (pa, fa), (pb, fb) = PKGS.items()
    common = sorted(set(fa) & set(fb))
    same_row = [r for r in common if FROM[pa][r] == FROM[pb][r]]
    other_row = [r for r in common if FROM[pa][r] != FROM[pb][r]]
    bad = [r for r in same_row if fa[r] != fb[r]]
    if bad: fail("files from the same row differ between the packages: %s", bad)
    print("\nBoth packages: %d files in common; %d from the same row, all with the same checksum%s; %d from different rows: %s",
          len(common), len(same_row), " EXCEPT %d" % len(bad) if bad else "",
          len(other_row), ", ".join(other_row))
    print("  only in %s: %s", pa, ", ".join([*sorted(set(fa) - set(fb))]) or "none")
    print("  only in %s: %s", pb, ", ".join([*sorted(set(fb) - set(fa))]) or "none")

    # ---------- privacy scan ----------
    print("\nPrivacy scan: every file in both packages, the XML inside each Word file, zip entry names, comments, and extra fields")
    if checked is None or as_they_are() != checked: die("a file of the sources, the manifest, or %s changed while the kit was being built, so what is in the packages may not be what the self-checks looked at. Nothing was built; run it again when nothing else writes there", "LICENSE")
    read_by_check = os.path.join(os.path.dirname(os.path.abspath(MANIFEST)), "LICENSE")   # self_check.py looks at the one beside the manifest; another one given here was judged by nobody
    texts = [man] + [text(p).decode("utf-8") for p in (LICENSE,) if os.path.isfile(read_by_check) and text(read_by_check) == text(p)] + [text(os.path.join(SRC, lang, f)).decode("utf-8") for lang in LANGS for f in sorted(HAVE[lang])]
    PACKED = packed.Packed(FAILED, RULES, LOOK, texts)   # where they are searched: _kitcheck/packed.py
    unread = PACKED.look_through([packed.Package(pname, files, pathlib.Path(MADE, pname + ".zip").read_bytes()) for pname, files in PKGS.items()],
                                 [packed.Copy("word/" + WORD_PATHS[key], b) for key, b in WORD.items()], NAME)
    if unread is not None: die("cannot check the Word content of %s", unread)
    SCAN = scan.Scan(RULES, LOOK, FAILED); SCAN.text("MANIFEST.md", second.ends(man), "MANIFEST.md")   # it is in no package, but in the repository
    PACKED.tell(); SCAN.registered()
    n = invocation.trust("registered", PACKED.missed(MADE))
    if n: die("%d of the finished files were not looked through for personal items and words as they are there, so this run can't be trusted. Nothing was built", n)
    if not invocation.sound():
        die("this run didn't look whether its own search works, or went on after it was to stop, so what it says can't be trusted. Nothing was built")

    if not invocation.agrees(1 if FAIL else 0):
        die("a line above or the result says something else than what would come of it, so what this run says can't be trusted. Nothing was built")
        return 2   # also when die() doesn't stop any more, here or above: nothing is put in place below
    def verify_before_commit():
        same_stage()
        kitfiles.verify_delivery(MADE, delivery)
        same_stage()

    finishing()
    if not FAIL:
        try:
            same_stage()
            kitfiles.commit_dir(MADE, OUT, SRC_IDS, verify=verify_before_commit)
        except OSError as e:
            print("%s", conclusion("every check passed, but the output folder could not be put in place; nothing written to it"))
            print("stopped: the output folder was not made: %s (OSError: %s); nothing was written there", OUT, privacy.io_reason(e), file=sys.stderr)
            clean()
            flush()
            sys.exit(2)
    print("%s", conclusion("%d problems; nothing written to the output folder" % len(FAIL) if FAIL else "everything passed; written to the output folder"))
    clean()
    flush()
    sys.exit(1 if FAIL else 0)


WHOLE = True
