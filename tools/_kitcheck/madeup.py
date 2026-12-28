"""Made-up texts, tried before each run of the two self-checks and the build. They show that the run would notice something if it were
there: each search on its own, what looks suspicious, the way from a text to the line that tells it and to the exit code, the
judgments, and in the build a made-up package too. One that comes out another way stops the run.

They can't show every way a later edit can break something: an edit that spoils only what none of them holds goes unnoticed. That is what
the second search is for: it looks through everything of the kit as well, and what only one of the two finds is told all the same.
"""
import io, zipfile

from . import privacy, result, scan, second

# 1. What is written so that it could never be found: each of these has to be refused, as an item and as a line of the word list.
ENDS = "\"'`\u00b4\u201c\u201d\u2018\u2019\u201e\u201a\u201b\u201f\u00ab\u00bb\u2039\u203a\u300c\u300d\u300e\u300f\u301d\u301e\u301f\uff02\uff07\uff62\uff63\ufe41\ufe42\ufe43\ufe44\uff40\u2032\u2033\u2035\u275b\u275c\u275d\u275e\u02dd"   # quotes, at either end of either part
WRONG_ITEMS = [x % q for q in ENDS for x in ("%sa=zq", "a%s=zq", "a=%szq", "a=zq%s")] + ["zq", "a=", "=zq", "a=z=q", "a==zq", "a=z\nq", "a=z\rq", "a\uff5cb=zq", "a=z\uff1dq", "a=zq\udc80"]
WRONG_LINES = ["z%sq" % c for c in "\x00\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029\ufeff\u200b\u200c\u200d\u2060"] + ["提醒:zq", "提醒\uff1azq", "提醒 : zq", "re :zq", "re: zq", "RE\uff1a zq", "提醒 re: zq", "re:(zq", "re:zq{2,1}", "re:[[zq]", "re:", "re:z*", "re:^$"]
N_WRONG = 593   # how often something is to be refused, in all


def _refused():
    why = [privacy.personal_items(x)[1] for item in WRONG_ITEMS for x in (item, "b=zqgood|" + item, item + "|b=zqgood")]
    why += [privacy.word_list(x)[1] for line in WRONG_LINES for x in (line, "zqgood\n" + line, line + "\nzqgood")] + [privacy.word_list(x)[1] for x in ("", "# a note\n\n")]
    return len(why) == N_WRONG and all(why) and not second.Look("", "", False).same_rules([]) and second.Look("", "", True).same_rules([])   # no personal item at all, too


# 2. Every sample of privacy.py, which its own search has just found (sample_wrong), looked for by the second search too.
def _second():
    items = [("a=" + x, "", s) for x, s in privacy.SAMPLE_ITEMS] + [("", x, s) for x, s in privacy.SAMPLE_LINES]
    for personal, words, s in items + [("a=zq place", "", "zq%20place"), ("", "zqcaf\u00e9", "zqcaf%C3%A9"), ("", "zqtwice", "zq%2574wice")]:
        look = second.Look(personal, words)
        for before, after in (("", ""), ("\ufeff", ""), ("a line\nanother\n", "\nand one more")):
            if {(k, n) for k, n, _, _ in look.places(before + s + after)} != {(0, before.count("\n") + 1)}: return False
        if look.places("a line without any of them\n"): return False
    return len(items) == privacy.N_SAMPLES


# 3. Names: on the way to a file, as a part and as a whole; and what is printed.
def _names():
    words = "re:^zqdir$\nzqpart\n提醒 zqremind\nre:^zq[0-9]$"; personal = "name=zq.owner"
    rules = privacy.personal_items(personal)[0] + privacy.word_list(words)[0]; look = second.Look(personal, words)
    for path, want in (("a/zqdir/b.md", {1}), ("a/b/zqdir", {1}), ("zqdirs/b.md", set()), ("a/xzqpart.md", {2}), ("zqpart/zqdir/zq7", {1, 2, 4}), ("a/ZQ_Owner/x.md", {0}), ("a/b.md", set())):
        if set(privacy.in_name(path, rules)) != want or {k for k, _, _ in look.in_name(path)} != want: return False
    if privacy.hide("the zq in words, x/zq_1.md, C:\\zq\\x", privacy.personal_items("s=zq")[0]) != "the zq in words, x/[private]_1.md, C:\\[private]\\x": return False   # of two letters: in paths only
    return look.same_rules(rules) and [privacy.hide(x, rules) for x in ("can't read /top/zqdir/ZQ-owner.md: zqremind", "/U" "sers/somebody/x, C:\\Users\\somebody\\x, /home/somebody", "nothing here")] == [
        "can't read /top/[private]/[private].md: zqremind", "/U" "sers/[private]/x, C:\\Users\\[private]\\x, /home/[private]", "nothing here"]


# 4. What looks suspicious: for each of scan.NETS, some that it has to list; and what none of them lists.
SUSPICIOUS = (("zq@" "example.org", "@zq", "zq \uff20 example"), ("/U" "sers/zq", "\\\\pc\\Users\\zq", "\uff0fhome\uff0fzq", "home/zq", "cd /home"), ("~zq/x", "~/x"), ("C:\\zq", "d:/zq", "\uff23\uff1a\uff3czq", "\u5728D:\\zq"), ("see /srv/zq/x", "(/opt/zq/", "\u5728/srv/zq/x", "\uff1a/srv/zq/x"),
              ("zq&#64;zq", "zq%40zq", "zq&commat;zq"), ("1234567", "\uff11\uff12\uff13\uff14\uff15\uff16\uff17"), ("212-555-0100", "(212) 555 0100", "\u7535\u8bdd212-555-0100\u3002", "212-555-0100."), ("10.0.0.1", "\u573010.0.0.1", "10.0.0.1."))
PLAIN = "a line of the kit: `notes/PENDING.md`, 2026-12-26, 0.26.0, 30,064 / 32,000, 14 to 15, src/zh/, and/or, C, 6.5"


def _suspicious():
    if len(scan.NETS) != scan.N_NETS or len(SUSPICIOUS) != scan.N_NETS or scan.suspicious(PLAIN): return False
    return all(what in scan.suspicious(PLAIN + "\nhere: " + x).get(2, ()) and 1 not in scan.suspicious(PLAIN + "\nhere: " + x) for (what, _), some in zip(scan.NETS, SUSPICIOUS) for x in some)


# 5. The whole way from the texts to the lines and the exit code: with something registered, with something to judge, and with nothing.
def _run(texts, names=(), judged=None, words="zqword\n提醒 zqremind", only=("first", "second")):
    """(the lines, the exit code, how many files were not looked through as they are) of a run over these texts. only: the searches that find anything."""
    lines = []; rules = privacy.personal_items("name=zq.owner")[0] + privacy.word_list(words)[0]
    report = result.Result(lambda f, *a: lines.append(f % a if a else f), "tried", ("4",), judged); report.files = {called: [t] for (_, called), t in texts.items()}
    find = scan.Scan(rules, second.Look("name=zq.owner", words), report)
    if "first" not in only: find.rules = [privacy.Rule(r.kind, r.label, (), False) for r in rules]
    if "second" not in only: find.look = second.Look("", "")
    for (group, called), t in texts.items(): find.text(called, t, group)
    for x in names: find.name("file name " + x, x)
    find.rules = rules; report.item("4", "tried"); told = find.registered()
    if not told: find.tell("", "beside.md")
    report.went(1)
    return [l.strip() for l in lines[1:]] + [l.strip() for l in report.totals()], report.code(), told


def _told():
    bad = {("", "a.md"): "one\nzqword and ZQ_OWNER\n", ("beside.md", "beside.md"): "zqremind\nzq.\nowner"}
    want = ["FIX: a.md line 2: word list line 1", "FIX: file name x/%s: word list line 1", "FIX: name: 1 times (the word is not printed): a.md line 2",
            "FIX: beside.md: name: 1 times (the word is not printed): beside.md line 2", "item 4: FIX 4, LOOK 0"]
    for only, name in ((("first", "second"), "[private].md"), (("first",), "[private].md"), (("second",), "[private]")):   # what the second search alone finds in a name: all of that name
        if _run(bad, ["x/zqword.md"], only=only) != ([l.replace("%s", name) for l in want], 1, 4): return False
    if _run({("", "zqhere.md"): "zqword"}, ["zqhere.md"], words="zqword\nre:^zh/zqh")[0][:2] != ["FIX: [private]ere.md line 1: word list line 1", "FIX: file name [private]ere.md: word list line 2"]: return False   # found with the folder before it, which isn't printed
    odd = {("", "a.md"): "one\nask zq@" "example.org or zqremind\n"}; lines, code, told = _run(odd)
    keys = [l[:12] for l in lines if l.endswith("why:")]
    if code != 1 or told or len(keys) != 2 or lines[:3] != ["LOOK: a.md line 2: reminder, word list line 2", "LOOK: a.md line 2: an @: an address, or somebody's name?", "item 4: FIX 0, LOOK 2"] or not lines[3].startswith("JUDGE: 2 "): return False
    record, why = result.judgments("# a note\n\n" + "".join("%s | tried, item 4 | a.md | why: made up\n" % k for k in keys))
    if why or _run(odd, judged=record) != (["item 4: FIX 0, LOOK 0", "judged before, and not shown again: 2 (tools/judged.txt)"], 0, 0): return False
    if _run({("", "a.md"): "one more line\n" + odd["", "a.md"]}, judged=record)[1] != 0: return False   # further down: the same judgment
    lines, code, _ = _run(odd, judged=record, words="zqword\nzqmore\n\u63d0\u9192 zqremind")
    if code != 0 or len(lines) != 2: return False   # the word list has one more line: the same judgment
    if _run({("", "a.md"): "one\nask zq@" "example.net or zqremind\n"}, judged=record)[1] != 1: return False   # another text: judged anew
    if _run(odd, judged=result.judgments("".join("%s | tried, item 4 | a.md | why: \n" % k for k in keys))[0])[1] != 1: return False   # without a reason
    lines, code, _ = _run({("", "a.md"): PLAIN}, ["x/zq@.md"])
    if code != 1 or lines[0] != "LOOK: file name x/zq@.md: an @: an address, or somebody's name?": return False   # in a name
    return [result.judgments(x)[1] for x in ("zq", "# a note\n0123456789ab | tried, item 4 | a.md", "0123456789AB | tried | a.md | why: x")] == [1, 2, 1] and _run({("", "a.md"): PLAIN}) == (["item 4: FIX 0, LOOK 0"], 0, 0)


# 6. In the build: made-up packages, with each thing looked for at one kind of place only.
def _zip(files, comment=b"", first=(b"", b"")):   # {name: bytes} as a zip file; first: the comment and the extra field of its first entry
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.comment = comment
        for name, data in files.items():
            i = zipfile.ZipInfo(name); i.comment, i.extra = first; first = b"", b""; z.writestr(i, data, zipfile.ZIP_DEFLATED)   # so that what is in a file can only be read by opening the zip file
    return out.getvalue()


BODY = '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>%s</w:body></w:document>'
RUNS = "<w:p><w:r><w:t>zqse</w:t></w:r><w:r><w:t>en</w:t></w:r></w:p><w:p><w:r><w:t>%s</w:t></w:r></w:p>"
PLACES = ("zqinzip", "zqinentry", "zqinextra", "zqinname", "re:^zqwhole$", "zqintext", "zqinword", "zqseen", "zqproperty", "zq&half", "zq\u4f8bbig", "zq \u00e4latin", "zqincopy", "re:^zqkit-b$", "zqpicture")


def _packages(packed):
    def build(text="", sources=(), words="\n".join(PLACES), only=None, spoiled=False):
        docx = _zip({"word/document.xml": (BODY % (RUNS % text + "<!-- zqinword -->")).encode(), "docProps/core.xml": b"<c><d>zqproperty zq&amp;half</d></c>"})
        files = {"zqinname/a.md": b"x", "zqwhole/b.md": "zqintext".encode(), "c.txt": "a zq\u4f8bbig".encode("utf-16-be"), "d.png": b"\x89\0" + "zq \u00e4latin".encode("latin-1") + b"\xff zqpicture", "e.docx": b"zq" if spoiled else docx}
        extra = b"\x99\x99" + bytes([9, 0]) + b"zqinextra"; pack = packed.Package("zqkit-b", files, _zip(files, b"zqinzip", (b"zqinentry", extra)))
        lines = []; rules = privacy.word_list(words)[0]; look = second.Look("", words); report = result.Failures(lambda f, *a: lines.append(f % a if a else f))
        found = packed.Packed(report, rules, second.Look("", "") if only == "first" else look, sources)
        if only == "second": found.look_through = None; found._second("zqkit-b.zip", pack.zipped); found._second("word/zqincopy.docx", docx); found._second("zqkit-b", b"")
        else: found.look_through([pack], [packed.Copy("word/zqincopy.docx", docx)], "zqkit")
        found.tell(); return lines, report.failed
    for only in (None, "first", "second"):
        failed = build(only=only)[1]
        if [f.split(":")[0] for f in failed] != ["word list line %d" % (n + 1) for n in range(len(PLACES))]: return False
    if build(words="zqnowhere")[1] or build(words="提醒 zqintext")[1]: return False
    for text, what in (("/U" "sers/zq/x", "fixed word /U" "sers/"), ("zq@" "example.org", "anything shaped like an email address"), ("212-555-0100", "zqkit-b/e.docx"), ("ghp_zq", "fixed word ghp_")):
        if not any(f.startswith(what) for f in build(text, words="zqnowhere")[1]): return False
        if bool(build(text, ["here: " + text], "zqnowhere")[1]) != text.startswith("ghp_"): return False   # the sources have the same, and there it was judged; a key is never allowed
    return build(words="zqnowhere", spoiled=True)[1] == ["zqkit-b/e.docx is not a Word file"]


GROUPS = _refused, _second, _names, _suspicious, _told
N_GROUPS = 5


def wrong(packed=None):
    """0; or the number of the first group that doesn't come out as it has to, or fails; packed: in the build, packed.py: the packages too."""
    if len(GROUPS) != N_GROUPS: return N_GROUPS + 2
    for n, group in enumerate(GROUPS + ((lambda: _packages(packed),) if packed else ()), 1):
        try: right = group() is True
        except OSError: raise   # the computer's own trouble, told as such
        except Exception: right = False
        if not right: return n
    return 0


WHOLE = True   # the last line: see __init__.py
