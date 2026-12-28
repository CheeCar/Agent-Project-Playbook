"""What one run of a self-check found, item by item, and the exit code that follows from it. A line is counted, kept, and
printed in one step here, the same for both self-checks, so that none is printed without being counted or the other way
round (Failures: the same for the build).

Exit codes: 0 checked, nothing to fix or to judge; 1 something to fix, or something for people to look at that nobody has judged yet;
2 not checked. Something to fix wins: a run with a FIX ends with 1 even when a part could not be done (item 13 without its
example, a rules sheet that could not be written), and says what was not done. A run without a FIX that left a part undone
ends with 2. A run that stops ends with 2 where it stops, without totals, also when it told a FIX before: before its first
item (a wrong argument, a file that can't be read, a made-up sample that the search gets wrong),
in an item that finds nothing to check or to compare with (item 7, 9, 11, 12, or 13, item 1 of the Chinese check, item 2d of the
English one: what it looks for may be written another way now), at its end when an item did not run to its end or went
through nothing at all (Result.went), or where the check itself fails.

The judgments. A line marked LOOK is for somebody to read: a person, or an agent asked to do it. What is wrong gets corrected in the
text. What may stay gets a line in tools/judged.txt, with the reason, and isn't shown again as long as the text stays as it is:
  <key> | <tool, item> | <file> | why: <the reason>
The key is made of what the line says, without its line number, and of the lines of the files it names; so a change in one of
them asks for a new judgment, and the same line further down in the file doesn't. For a reminder of the word list it is made of the
line of the text, and of how many reminders are on it, so that the list can change; its item says "reminder", as a run without
such a list doesn't look for it. The record quotes nothing, as it is published
with the repository. The tool prints each missing line, ready to be copied in; one without a reason doesn't count.
"""
import collections, hashlib, os, re

RECORD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "judged.txt")
_LINE = re.compile(r"([0-9a-f]{12}) \| ([^|]+) \| ([^|]+) \| why:(.*)")


def judgments(text):
    """({key: (tool and item, reason)}, None) of the record; (None, the number of a line that isn't written as one) otherwise. Empty lines
    and lines that start with "#" don't count."""
    out = {}
    for n, l in enumerate(text.split("\n"), 1):
        if not l.strip() or l.startswith("#"): continue
        m = _LINE.fullmatch(l.rstrip())
        if not m: return None, n
        out[m[1]] = (m[2], m[4].strip())
    return out, None


class Lines:
    """Lines on the screen. send: prints one."""
    def __init__(self, send): self.send = send
    def print(self, f, *a): self.send(f % a if a else f)
    def say(self, f, *a): self.print("  " + f, *a)


class Result(Lines):
    def __init__(self, send, tool="", items=(), judged=None):   # tool: its name in the record; items: the number of each item that has to run; judged: what judgments() read
        super().__init__(send)
        self.tool, self.items, self.ran, self.judged = tool, items, set(), judged or {}
        self.counts = collections.OrderedDict()   # item -> [FIX, LOOK], in the order the items ran
        self.current = None
        self.not_done = []   # what could not be done, said in a few words
        self.files = {}   # {a file as told: [its text in each language that this run reads]}, for the keys
        self.asked = set()   # the sorts of judgments that not every run looks for (reminders: only with a word list that has some), as far as this one did
        self.met, self.open = set(), collections.OrderedDict()   # the keys judged before that came up again; those nobody has judged: {key: the line for the record}

    def item(self, n, fmt, *a):
        self.current = n; self.counts.setdefault(n, [0, 0])
        self.print("\nItem %s: %s", n, fmt % a if a else fmt)

    def bad(self, f, *a):   # f: the tool's own words, %s for each value of a
        self.counts[self.current][0] += 1; self.print("  FIX: " + f, *a)

    def note(self, f, *a):   # to know, with nothing to judge: what this one run didn't look at, as it was asked not to; what is nearly full
        self.counts[self.current][1] += 1; self.print("  LOOK: " + f, *a)

    def look(self, f, *a, about=None, sort=""):
        """Something for people to look at: shown until somebody has judged it. about: what the judgment is of, where that isn't
        all that the line says. sort: written behind the item in the record, for what not every run looks for (asked, above)."""
        said = f % a if a else f; named = [(m[1], int(m[2])) for m in re.finditer(r"([\w./-]+) line (\d+)", said) if m[1] in self.files]
        there = [t.split("\n")[n - 1].strip() for name, n in named for t in self.files[name] if n <= t.count("\n") + 1]
        key = hashlib.sha256("\n".join([self.tool, self.current, re.sub(r"(?<!word list) line \d+", " line", about or said), *there]).encode("utf-8", "replace")).hexdigest()[:12]
        if self.judged.get(key, ("", ""))[1]: self.met.add(key); return
        self.note("%s", said)
        self.open.setdefault(key, "%s | %s, item %s%s | %s | why: " % (key, self.tool, self.current, sort and ", " + sort, ([n for n, _ in named][:1] or [x for x in re.findall(r"[\w./-]+", said) if x in self.files][-1:] or ["-"])[0]))

    def went(self, *through):
        """Called at the end of each item, with how much each of its loops went through where nothing else asks for that; with 1
        where the item has a stop of its own for finding nothing, or where there is always something."""
        if all(through): self.ran.add(self.current)

    def undone(self, what): self.not_done.append(what)

    def left_out(self):
        """The items that did not run to their end or went through nothing at all, and were not said to be undone: a run without
        them can't say that there is nothing to fix."""
        return [n for n in self.items if n not in self.ran and "item " + n not in self.not_done]

    def fixes(self): return sum(b for b, _ in self.counts.values())

    def totals(self, marks=None):
        """The lines of the totals, and what is left to judge; marks: {item: text put after its line}."""
        marks = marks or {}
        out = ["  item %s: FIX %d, LOOK %d%s" % (n, b, w, marks.get(n, "")) for n, (b, w) in self.counts.items()]
        if self.met: out.append("  judged before, and not shown again: %d (tools/judged.txt)" % len(self.met))
        old = [k for k, (what, _) in self.judged.items() if what.split(", ")[0] == self.tool and k not in self.met and k not in self.open and (not what.endswith(", reminder") or "reminder" in self.asked)]
        if old and not self.left_out(): out.append("  judged, but nothing in this run is like it any more: %d; take these lines out of tools/judged.txt, unless this run looked at less than usual: %s" % (len(old), ", ".join(old)))
        if self.open:
            out.append("JUDGE: %d of the things marked LOOK above are not judged yet. Read each of them where it stands. What is wrong is corrected there. For what may stay, "
                       "copy its line into tools/judged.txt and write the reason after \"why:\"; quote nothing there, the file is published. The lines, in the order of the things above:" % len(self.open))
            out += list(self.open.values())
        return out

    def code(self):
        if self.fixes(): return 1
        return 2 if self.not_done else 1 if self.open else 0


class Failures(Lines):
    """What fails in the build: any of it, and nothing is written to the output folder."""
    def __init__(self, send):
        super().__init__(send); self.failed = []

    def fail(self, f, *a):
        self.failed.append(f % a if a else f); self.print("  FAIL: %s", self.failed[-1])

    bad = fail   # what scan.py finds
    def look(self, f, *a): pass   # what is for people to look at: the self-checks tell it, and the build runs them first


WHOLE = True   # the last line: see __init__.py
