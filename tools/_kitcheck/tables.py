"""The one way to read the tables of the kit that a check depends on: the command catalog, the table of today's numbers, the
practice record, the switch table, and the table of files (which file a task reads when).

A row is written in one way: "| " at its start, " |" at its end, as many cells as the header, and no bar inside a cell. Every line
of a table is either read, cell by cell, or handed back as a line that can't be read, and the check tells that one, whatever is
wrong with it: it is never passed over or counted as 0. The same goes for a cell that only certain things can stand in (the times of
the table of files, a remark after a file). A table is known by its header, and where the first cell of its rows says it too (a
number, a key, what a switch is for and where), by that wherever the row stands. The columns are known by their names, so one more is
no matter, wherever it stands behind the first.

Not told, because it is no line of the table: text above it or below it, with a bar in it too; a quote or a list, unless it stands
below the header, under the same heading, and has as many bars as a row; a line under another
heading that doesn't start as its rows do; another table, with a header and a line of hyphens of its own. But when such a table
stands under the same heading and has as many cells, its header could be a row that was cut off, or this table's own, written
another way: the check says that it wasn't read. In a fenced block or in a comment nobody who reads the page sees a table: what is
written as a row there is read, as whoever reads the file itself sees it, but it can't stand in for the rows of the table, and the
check says that it is there. Whether HTML tags around a table hide it is not looked at.

Nothing here prints or stops.
"""
import collections, html, re

_FENCE = re.compile(r"(`{3,})[^`]*|(~{3,}).*")
_CODE = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")   # inline code
_BAR = re.compile(r"\\.|[|｜│┃¦]")   # what stands between two cells, or is meant to; \| is none
_MARKS = re.compile(r"[*_`~]|<[^<>]*>")   # what makes the words of a cell bold and the like
_LEAD = re.compile(r"[ \t]*(?:(?:[>+*-]|[0-9]+[.)])[ \t]+|>)*[ \t]*")   # quote marks and list marks at the start of a line
_RULE = re.compile(r"(?=.*\|)\|?[ \t]*:?-+:?[ \t]*(?:\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*")   # the line of hyphens under a header
_OPENS = re.compile(r" {0,3}(?:>|[-+*][ \t]|[0-9]{1,9}[.)][ \t]|#{1,6}(?:[ \t]|$)|`{3}|~{3}|([-*_])[ \t]*(?:\1[ \t]*){2,}$|(?:<[^<>]*>[ \t]*)+$)")   # a line that starts something else, or is nothing but tags

Row = collections.namedtuple("Row", "n line cells")   # the number of the line, the line, its cells; None for them when it can't be read
class Table(collections.namedtuple("Table", "at rows away stray others buried")):   # at: the numbers of the lines with its header; rows: every line of it, in order; away: the header outside the part looked at; stray: the rows that are only known by how they start; others: where another table with as many cells starts, under the same heading; buried: the rows in a fenced block or a comment
    def its_own(self, n): return n not in self.buried and (not self.at or n not in self.stray)   # whether line n is a row of the table with the header, when there is one: rows of another table don't stand in for all of its own


def kinds(lines):
    """What each line is on the page: "" text; "code" in a fenced block, its two fences too; "hidden" in a comment: each
    line that starts in one or with one. A block or a comment that is never closed goes on to the
    end of the text, also when the list it is in is over before: what it takes in is told then, not passed over."""
    out, end, note = [], None, False   # end: what closes the fenced block that is open; note: whether a comment is open
    for l in lines:
        rest = l[_LEAD.match(l).end():].rstrip()
        if end:
            out.append("code")
            if end.fullmatch(l.strip(" \t>")): end = None
            continue
        m = None if note else _FENCE.fullmatch(rest); kind = "hidden" if note or rest.startswith("<!--") else ""
        if m: out.append("code"); f = m[1] or m[2]; end = re.compile("%s{%d,}" % (re.escape(f[0]), len(f))); continue
        rest = _CODE.sub("", rest)   # in a comment too: an end that stands in code may be none, and too much told is better than a table that nobody sees
        while True:   # each place where a comment ends or starts
            at = rest.find("-->" if note else "<!--")
            if at < 0: break
            rest = rest[at + (3 if note else 4):]; note = not note
        out.append(kind)
    return out


def cells(line):
    """The cells of a line written as a row, each without the spaces around it; None for any other line. A row starts with "| " and
    ends with "|", and has no \\| in it; spaces after its end don't matter."""
    if not line.startswith("| ") or not line.rstrip(" \t").endswith("|") or "\\|" in line: return None
    return [x.strip(" \t") for x in line.rstrip(" \t")[1:-1].split("|")]


def _bars(line): return sum(m.group()[0] != "\\" for m in _BAR.finditer(_CODE.sub("", line)))   # the bars in a line, those in code left out
def _starts(line): m = _BAR.match(line, _LEAD.match(line).end()); return bool(m) and m.group()[0] != "\\"   # whether a bar stands at its start, after quote marks and list marks
def _rule(line): return _RULE.fullmatch(line[_LEAD.match(line).end():]) is not None
def _empty(line): return not line.strip(" \t")
def _first(line):   # the first cell of a line that starts with a bar, or None
    at = _LEAD.match(line).end(); bars = [m.start() for m in _BAR.finditer(line, at) if m.group()[0] != "\\"]
    return line[bars[0] + 1:bars[1]].strip(" \t") if len(bars) > 1 and bars[0] == at else None
def _names(line): return [re.split("[（(]", _MARKS.sub("", x))[0].strip().lower() for x in map(str, cells(line) or ())]   # the cells of a header as they are compared: without what makes them bold, and without a remark
def _width(line): l = line.strip(" \t"); return _bars(l) + 1 - _starts(l) - l.endswith(("|", "｜"))   # how many cells a line has, however it is written


def section(lines, n):
    """(first line, line after the last) of the section "## n. " of a text, or None."""
    what = kinds(lines); at = [i for i, l in enumerate(lines) if l.startswith("## ") and not what[i]]
    return next(((i, (at + [len(lines)])[k + 1]) for k, i in enumerate(at) if lines[i].startswith("## %d. " % n)), None)


def find(lines, head, part=None, first=None, only=False):
    """The table whose header has these cells, the first one first, in one part of a text (first line, line after the last), or in all
    of it. The cells of its rows come in the order of head, and after them those of any other column.
    To the table belongs every line from its header to the next empty line. What an empty line cuts off from it belongs to it too:
    a line under the same heading that starts with a bar, or has as many as a row, and is in no other table, or in one that has
    another number of cells while the line has as many as this one. Several tables with this header are read as one.
    first: what the first cell of its rows is like, a pattern. A line that starts so is a row of it anywhere in the text; in another
    table only when that one has another number of cells and the line as many as this one, when no table has this header (it may
    have been changed) and that one has as many cells or more, or with only=True, for a text in which no other rows start so."""
    what = kinds(lines); text = [not k for k in what]; wanted = _names("| %s |" % " | ".join(head)); own = {}   # own: where its header is: the columns of head in it, and how many there are
    for k, l in enumerate(lines):
        names = _names(l) if text[k] else []
        if names[:1] == wanted[:1] and set(wanted) <= set(names): own[k] = [names.index(x) for x in wanted], len(names)
    i, last = part or (0, len(lines)); here = [k for k in own if i <= k < last]
    turns = [k for k, l in enumerate(lines) if text[k] and re.match("#{1,6} ", l)]; near = {}; rows, stray, buried, others, state, wide = [], set(), set(), [], "", 0   # state: "" in no table, "own" in this one, "other" in another, with wide cells in its header
    for k in reversed(here):   # near: the lines under the same heading, or in the part given, with the header there
        near.update(dict.fromkeys(range(i, last) if part else range(max([0] + [h for h in turns if h <= k]), min([last] + [h for h in turns if h > k])), own[k]))
    heads = [k for k, l in enumerate(lines) if what[k] != "code" and re.match("#{1,6} ", l)]   # also those in a comment: whoever reads the file itself sees them
    below = {n for k in here for n in range(k + 1, min([last] + [h for h in heads if h > k]))}   # the lines under a header of this table, up to the next heading
    def read(l): c = cells(l); return [c[k] for k in order] + [x for k, x in enumerate(c) if k not in order] if c is not None and len(c) == width and not _rule(l) else None
    def least(): return max(1, width - 1)   # the bars that a row has at least, however it is written: those between its cells
    while i < last:
        l = lines[i]; i += 1
        if state != "own": order, width = near.get(i - 1, (range(len(head)), wide if state and not own and wide > len(head) else len(head)))
        if what[i - 1] == "hidden" and state == "own" and _bars(l): rows.append(Row(i, l, None)); buried.add(i); continue   # a row in a comment cuts the table in two
        if not text[i - 1] or _empty(l):
            state = ""
            if not text[i - 1] and not _rule(l) and not set(wanted) <= set(_names(l)) and (first is not None and re.fullmatch(first, _first(l) or "") or i - 1 in near and (first is None and read(l) or i - 1 in below and _bars(l) >= least())): rows.append(Row(i, l, read(l))); buried.add(i)   # also one that is written wrong: it is told all the same
            continue
        if state != "own" and i - 1 in here: state = "own"; order, width = own[i - 1]; i += i < last and _rule(lines[i]); continue
        if state and not _bars(l) and _OPENS.match(l): state = ""; continue   # a note, a list, a heading, or a block right under a table
        starts = first is not None and not _OPENS.match(l) and re.fullmatch(first, _first(l) or "") is not None
        if not state and not starts and "|" in l and i < last and text[i] and _rule(lines[i]):
            state = "other"; wide = _width(l)
            if i - 1 in near and wide == width: others.append(i)
            continue
        c = read(l)
        if state == "own" or i - 1 in near and (c and width != wide if state else _bars(l) >= least() if i - 1 in below and _OPENS.match(l) else not _OPENS.match(l) and (_starts(l) or _bars(l) >= max(2, least()))): rows.append(Row(i, l, c))
        elif starts and (only or not state or (c and width != wide if own else wide >= len(head))): rows.append(Row(i, l, c)); stray.add(i)
    return Table([k + 1 for k in here], rows, [k + 1 for k in own if k not in here], stray, others, buried)


def sections(lines):
    """{N: (its first line, the line after it)} of the "## N" sections of a text, 0 for what stands before the first; or {} when which one is
    meant can't be told: their numbers don't go up one by one, or a "## N" line may or may not be a heading, with a space before it or
    after a tag. In a fenced block it is none, and left out. In a comment it is none either; but whoever reads the file itself sees it, so
    the numbers have to go up one by one with it as well as without it."""
    at, every, what = [], [], kinds(lines)
    for i, l in enumerate(lines):
        m = re.match("( {0,3})##[ \t]+([0-9]+)", l)
        if not m or what[i] == "code": continue
        every.append(int(m[2]))
        if what[i] == "hidden": continue
        if m[1] or what[i]: return {}
        at.append((int(m[2]), i))
    if any(numbers != [numbers[0] + k for k in range(len(numbers))] for numbers in ([n for n, _ in at], every)): return {}
    out = {n: (i, end) for (n, i), end in zip(at, [i for _, i in at[1:]] + [len(lines)])}
    out.setdefault(0, (0, at[0][1] if at else len(lines)))
    return out


# ---------- the table of files: Section 8 of the Chinese template/AGENTS.md ----------
# What a task of a project reads at its start is marked "任务开头" there. A line that is marked is read in the few ways given here, or told
# as something to fix. A line that isn't marked is read too, against the list of the times that files are read at: a
# time that isn't on it could be the start in other words, so the line is told, to be looked at.
# Needed as long as the template marks what is read at the start of a task.
OWN = {"notes/keep-lists/": "每个任务的留着的清单"}   # {name: the one remark it may have in brackets}: one file for each task, with a limit of its own; not counted
SEC = "第 [0-9]{1,2}(?: 到 [0-9]{1,2}|(?:、[0-9]{1,2})+)? 节"; SECS = "%s(?:、%s)*" % (SEC, SEC)
ROW = re.compile(r"\| (\S(?:[^|]*\S)?) \| (\S(?:[^|]*\S)?) \|")
NAMES = "`[^`]+`(?:、`[^`]+`)*"; NAMES_MARKED = re.compile(NAMES + "|" + "|".join("`%s`（%s）" % (re.escape(x), re.escape(y)) for x, y in OWN.items()))   # any other remark could name something that is not counted
REMARKS = ("给所有者看的五份", *OWN.values())   # the remarks in the lines without the mark; any other could say that every task reads the file
NAMES_OTHER = re.compile(NAMES + "(?:（(?:%s)）)?" % "|".join(map(re.escape, REMARKS)))
OTHER = ("对话变长", "交接和结束的时候", "分任务、请别的 agent 来审以前", "压缩或者断过以后", "改常驻指令、换工具、体检的时候")   # the other times in marked lines. A new one has to be added here: one that is only guessed at could be the start in other words
TIMES = OTHER + ("定下一步做什么的时候", "每次动手改以前", "所有者说了指令的时候", "同一个问题改到第三次、同一类问题第三次冒出来", "别的节碰到那件事再读", "开工、定难改的事、把东西交出去以前", "做取舍以前",
                 "定了一件事、要找为什么这样定的时候", "改结构、加新的部分以前", "开工、体检、定一个数的时候", "换工具、换电脑以前", "体检的时候", "说话的人对不上的时候", "要加一项检查以前", "问所有者整理的时候",
                 "设计和写代码的时候", "找笔记、建笔记文件夹以前", "做完一件事的时候", "有事要所有者定、所有者答了的时候", "出计划以前、接手任务的时候", "所有者交来文件的时候", "数数、跑检查的时候",
                 "改代码的时候", "平时不读", "查所有者档案、记实践记录、所有者要开新项目的时候")   # the times in the lines without the mark
_IN_WORD, _IN_CLAUSE = re.compile("[\u4e00-\u9fff|｜；，。、：（）]"), re.compile("[|｜；。]")
MARKS = (("开头", (_IN_WORD,)), ("任务开始", (_IN_WORD, _IN_CLAUSE, _IN_WORD)), ("开始任务", (_IN_WORD, _IN_CLAUSE, _IN_WORD)))   # the mark, and what may not stand after each of its characters: other words inside a word, the end of a clause between two words
_NOISE = re.compile(r"&#?\w+;|<[^<>|]*>|[^\w|｜；，。、：（）]|_")
_PLAIN = str.maketrans("開頭務", "开头务")   # the mark in traditional characters
_AS_ABOVE = re.compile("(?<![\u4e00-\u9fff])同(?:上|前)(?!下)|[〃″]|^[^|｜]*[|｜][^|｜]*[|｜]\\s*(?:[|｜]\\s*)?$")   # a row that leaves the time to the row above: in words, with a ditto mark, with an empty cell

SHAPE = "the line is not written as | … | … |, with one space inside each | and nothing before the first or after the last"
FIRST = "its first cell is not file names in backticks with 、 between them, and nothing else (only `notes/keep-lists/` may have its remark after it, （每个任务的留着的清单）)"
WHEN = "when to read it is not written in a way this check reads: 任务开头 or 任务开头（第 1 到 3 节、第 5 节）, and after a ； one of the times in OTHER of _kitcheck/tables.py, like 交接和结束的时候（第 4 节）"
REMARK = "it has a remark after its file names that is not in REMARKS of _kitcheck/tables.py: add it there, if it does not say that every task reads them"
OTHERS = "it heads another table with as many cells, and what is in that one is not read"
TIME = "its times are not all in TIMES of _kitcheck/tables.py: write 任务开头 when that is what it means, or add the new time there"
WHOSE = "it names a section, and more than one file it could be in"
NOFILE = "the template has no such file"
SECT = "it names a section that the file does not have, or the file's sections (## N. at the start of a line) are not numbered one by one"


def _in(s, mark, stops):
    """Whether the characters of the mark stand in s one after the other, with nothing between two of them that may not stand
    there; or with anything, from the first half-width bracket to the last one: a tag, a comment, a note, where a link goes.
    One pass, however long the line is."""
    at = set()   # each way of having come this far: (how many characters of the mark are behind, 0 before any bracket, 1 from the first one on, 2 after a closing one)
    for c in s:
        new = {(1, 0)} if c == mark[0] else set()
        for k, b in at:
            if b != 1 and c == mark[k]:
                if k + 1 == len(mark): return True
                new.add((k + 1, 0))
            if b == 1 or not stops[k - 1].match(c): new.add((k, b))
            if b == 0 and c in "<[({": new.add((k, 1))
            if b == 1 and c in ">])}": new.add((k, 2))
        at = new
    return False


def marked(line):   # the line is looked at as it is, and with its tags, entities, and signs taken out; each also with the entities read as characters. What one look loses (words between < and >, say) another sees, and one more look can only find more
    line = line.translate(_PLAIN); return any(_in(x, mark, stops) for y in (line, html.unescape(line)) for x in (y, _NOISE.sub("", y)) for mark, stops in MARKS)


def _read(line, mark, texts, together):
    """What one line of the table says is read at the start, as {file: its sections, with None in them for the whole file}; or {}
    and why that can't be told."""
    m = ROW.fullmatch(line); secs, named, out = set(), set(), {}; when = WHEN if mark else TIME
    if not m: return {}, SHAPE
    if not (NAMES_MARKED if mark else NAMES_OTHER).fullmatch(m[1]): return {}, REMARK if not mark and re.fullmatch(NAMES + "（[^（）]*）", m[1]) else FIRST
    start = re.compile("(?:每个)?任务开头读?(?:（(%s)）|，和 (?:%s) 一起)?" % (SECS, "|".join("`%s`" % re.escape(x) for x in together)))
    other = re.compile("(?:%s)(?:（(%s)）)?" % ("|".join(map(re.escape, OTHER if mark else TIMES)), SECS)); begins = False
    for part in m[2].split("；"):   # what is said for each time
        w = mark and start.fullmatch(part) or other.fullmatch(part); s = w is not None and w[1] or ""
        ranges = [(int(x), int(y or x)) for x, y in re.findall("([0-9]+)(?: 到 ([0-9]+))?", s)]; at_start = w is not None and w.re is start
        if w is None or any(x > y for x, y in ranges): return {}, when
        begins |= at_start; those = [k for x, y in ranges for k in range(x, y + 1)]; named.update(those)   # named: whatever time it is for
        if at_start: secs.update(those or [None])
    if mark and not begins: return {}, when
    names = [x for x in re.findall("`([^`]+)`", m[1]) if x not in OWN]
    if named and len(names) > 1: return {}, WHOSE
    for name in names:
        f = "template/" + name
        if f not in texts:
            if mark or not re.fullmatch("[\\w.-]+/(?:[\\w.-]+/)*|<[^<>]+>", name): return {}, NOFILE
            continue   # a folder, or a place to fill in
        if named - set(sections(texts[f].split("\n"))): return {}, SECT
        if mark: out[f] = secs
    return out, ""


def of_files(texts):
    """The table of files itself: (the lines of its file, its sections, the first line of Section 8 and the line after it, or of all of
    the file when which one that is can't be told, the table)."""
    lines = texts.get("template/AGENTS.md", "").split("\n"); hs = sections(lines); a, b = hs.get(8, (0, 0)) if hs else (0, len(lines))
    return lines, hs, a, b, find(lines, ("文件", "什么时候读"), (a, b))


def at_start(texts, must_read):
    """The table of files read as a project's counting script reads it (template/dev-docs/MAINTENANCE.md Section 5), texts being the files of
    the Chinese set: ({file: the sections read at the start, with None in them for the whole file}, [(line number, the line, why it can't be read,
    whether it is marked)], the parts it was looked for in: "" when all is there, "sections" when which one is Section 8 can't be told, "header"
    when no table with this header is there). A line of the section outside the table is read too when it is marked and could be a line of one:
    in a block that starts with a bar, below a header in its block, or with a bar in it."""
    lines, hs, a, b, table = of_files(texts); own = {r.n for r in table.rows} - table.buried; together = [f[len("template/"):] for f in must_read]
    out, told, block, broken, above = {}, [(n, lines[n - 1], OTHERS, False) for n in table.others], False, [], False   # above: whether the line before is marked
    def done():   # the lines right before this one that aren't rows: the mark can stand across the end of a line
        if len(broken) > 1 and not any(marked(l) for _, l in broken) and marked("".join(l for _, l in broken)):
            told[:] = [x for x in told if x[0] != broken[0][0]] + [(broken[0][0], broken[0][1], SHAPE, True)]
        broken.clear()
    for n, l in enumerate(lines[a:b], a + 1):
        if _empty(l): block = above = False; done(); continue
        if n == a + 1 or _empty(lines[n - 2]): block = _starts(l)
        block = block or n < b and _rule(lines[n])
        mark = above = marked(l) or above and n in own and _AS_ABOVE.search(l) is not None
        if n in own or mark and (block or _bars(l)):
            got, why = _read(l, mark, texts, together)
            for f, secs in got.items(): out.setdefault(f, set()).update(secs)
            if why: told.append((n, l, why, mark))
        if (n in own or block) and not ROW.fullmatch(l): broken.append((n, l))
        else: done()
    done()
    return out, sorted(told, key=lambda x: x[0]), "sections" if not hs else "" if table.at else "header"


WHOLE = True   # the last line: see __init__.py
