"""What a run looks for in the texts, and how it is told. There are two kinds, and they are treated in opposite ways.

- What was registered: the personal items and the word list (Scan.text and Scan.name, asked of both searches: privacy.py and
  second.py). Either of them finding something is enough: the run tells where it is, never what it is, and goes no further
  (Scan.registered). Nobody can wave it through.
- What looks suspicious: NETS below, and the lines of the word list marked as reminders. These patterns are wide on purpose: they
  don't try to tell an address from a version number. Whoever runs the tool reads each line they list, corrects the text, or
  writes the reason why it may stay into tools/judged.txt (result.py). So a way of writing that nobody thought of is best met by making a
  pattern wider here, not by adding one more exact pattern.
"""
import collections, re, unicodedata

from . import manifest, privacy, second

# In Chinese nothing stands between a word and what follows it: only the letters, digits, and "_" of ASCII are the rest of a word here.
NETS = tuple((what, re.compile(rx, re.I)) for what, rx in (
    ("an @: an address, or somebody's name?", "@"),
    ("Users or home beside a slash: a path with a user name?", r"[/\\](?:users|home)(?![a-z])|(?<![a-z])(?:users|home)[/\\]"),
    ("~ before a name or a slash: a home folder?", r"~[^\W\d]|~/"),
    ("a drive and a slash: a path on somebody's computer?", r"(?<![a-z0-9_])[a-z]:[\\/](?!/)"),
    ("a path from the top of a disk: on somebody's computer?", r"(?<![a-z0-9_.<>)\]}/*:-])/[a-z][\w.-]*/"),
    ("a sign written as code: what does it stand for?", r"&#|&[a-z]+;|%[0-9a-f]{2}"),
    ("a number of seven digits or more", r"\d{7,}"),
    ("shaped like a phone number", r"(?<![a-z0-9_.])\+?\(?\d{2,4}\)?[ .-]\d{3,4}[ .-]\d{4}(?!\.?[a-z0-9_])"),
    ("shaped like a network address", r"(?<![a-z0-9_.])(?:\d{1,3}\.){3}\d{1,3}(?!\.?[a-z0-9_])")))
N_NETS = 9   # one that went missing would be noticed by nobody: see madeup.py


def _plain(c): x = unicodedata.normalize("NFKC", c); return x if len(x) == 1 else c   # one character for one: a full-width sign is that sign


def suspicious(text):
    """{line number: [what is there]} of a text, for people to look at."""
    out = {}; colon = [re.sub("[^\x00-\x7f]", lambda m: _plain(m[0]), l.replace("\uff1a", " ")) if "\uff1a" in l else "" for l in text.split("\n")]   # a full-width colon ends what stands before it: a path can follow; one of a drive is found in the line as it is
    for n, line in enumerate(re.sub("[^\x00-\x7f]", lambda m: _plain(m[0]), text).split("\n"), 1):
        here = [what for what, rx in NETS if rx.search(line) or colon[n - 1] and rx.search(colon[n - 1])]
        if here: out[n] = here
    return out


Hit = collections.namedtuple("Hit", "group where rule times")   # group: "" for the set and its names, else what the text beside it is called; where: as told


SETS = ("zh/", "en/")   # the folders that a file of the set is in, in the packages


class Scan:
    """What one run reads. rules: what was registered; look: the second search (second.Look); report: the result.Result (in the build a
    result.Failures)."""
    def __init__(self, rules, look, report):
        self.rules, self.look, self.report = rules, look, report
        self.stopped = False   # whether registered() was asked: the run goes no further then
        self.hits, self.texts, self.names = [], {}, []   # texts: {(group, file as told): text}; names: [(group, where, as told, path)]
        self.covered = {}   # {a path with something registered in it: as it is printed}

    def text(self, called, text, group="", words=True):
        """A text that was read. called: its file as told; words: whether the word list counts in it, or the personal items only (the
        home page)."""
        at = collections.Counter((text.count("\n", 0, a) + 1, k) for k, a, _ in privacy.places(text, self.rules))
        for k, n in {(k, n) for k, n, _, _ in self.look.places(text)}: at.setdefault((n, k), 1)
        self.hits += [Hit(group, "%s line %d" % (called, n), k, times) for (n, k), times in sorted(at.items()) if words or self.rules[k].kind == "personal"]
        self.texts[group, called] = text; return text

    def _in_name(self, path, ways):
        return {k for way in ways for k, _, b in (*privacy.name_places(way + path, self.rules), *self.look.in_name(way + path)) if b > len(way)}

    def name(self, where, path, also=(), group="", ways=SETS):
        """A path. where: how it is told; also: the rules told of it already, by another name; ways: the folders it is in, as in the
        packages: a rule for the start of a text (re:^TODO\\b) isn't one for the names of files. What is found."""
        found = self._in_name(path, ways); asked = {k for k in found if self.rules[k].kind != "reminder"}
        if asked: self.covered[path] = self._cover(path, ways, asked)
        self.hits += [Hit(group, where, k, 1) for k in sorted(found - set(also))]
        self.names.append((group, where, path)); return found

    def _cover(self, path, ways, found):
        """path as it is printed: without what these rules found in it. An expression can ask for what stands before it (re:^zh/name), which
        isn't there any more where the path is told, so privacy.hide() would leave it. What only the second search finds: the names on
        the way that it finds it in, or all of the path."""
        spans = set()
        for k in found:
            here = {(max(a, len(way)) - len(way), b - len(way)) for way in ways for n, a, b in privacy.name_places(way + path, self.rules) if n == k and b > max(a, len(way))}
            parts = [(m.start(), m.end()) for m in re.finditer("[^/]+", path) if k in {n for n, _, _ in self.look.in_name(m[0])}]
            spans |= here or set(parts) or {(0, len(path))}
        return privacy.cover(path, spans)

    def _where(self, where):   # a place as it is printed: with each path in it covered
        for path in sorted(self.covered, key=len, reverse=True): where = re.sub(r"(?<![^ /])%s(?![^ ])" % re.escape(path), lambda m: self.covered[path], where)
        return where

    def shipped(self, entries, stem, line, version):
        """The names that the manifest makes, which ship too: of the files that get another name in the packages, of the Word files, and
        of the packages. stem and line: the name of the packages, and its line; version: as far as there is one."""
        there = {}
        for e in entries:
            if e.destination != e.source: there[e.destination] = self.name("manifest line %d: in the packages as %s" % (e.line, e.destination), e.destination, ways=SETS if e.source != "LICENSE" else ("",))
        for e in entries:
            if e.word == "yes" and e.source != "LICENSE":
                told = self._in_name(e.source, SETS) | there.get(e.destination, set())
                for path in manifest.word_paths(e): told |= self.name("manifest line %d: Word file name" % e.line, path, told, ways=("",))
        told = set()
        for kind in ("existing", "new") if stem else ():
            package = manifest.package_name(stem, kind, version) if version else stem
            for name in (stem, package, package + ".zip"): told |= self.name("manifest line %d: package Name" % line, name, told, ways=("",))

    def differ(self, folder, beside=()):
        """How many files of folder, and of those beside it ({(group, file as told): path}), this run did not look through as they are
        there: they are listed and read once more, by the second search."""
        paths = second.files(folder); names = {path for group, _, path in self.names if not group}
        now = {("", rel): path for rel, path in paths.items() if rel.endswith(".md")}; now.update(beside)
        return sum(rel not in names for rel in paths) + sum(self.texts.get(key) is None or second.ends(self.texts[key]) != second.read(path) for key, path in now.items())

    def registered(self):
        """Tells every place of a personal item or a word: how many things were told."""
        self.stopped = True
        personal, told = collections.defaultdict(list), 0
        for h in self.hits:
            r = self.rules[h.rule]
            if r.kind == "personal": personal[h.group, h.rule].append(h)
            elif r.kind == "word":
                told += 1
                for _ in range(h.times): self.report.bad("%s: %s", self._where(h.where), r.label)
        for (group, k), hits in personal.items():
            told += 1; places = [self._where(h.where) for h in hits]
            self.report.bad("%s%s: %d times (the word is not printed): %s%s", group and group + ": ", self.rules[k].label, sum(h.times for h in hits), "; ".join(places[:20]), " and %d more" % (len(places) - 20) if len(places) > 20 else "")
        return told

    def passed_over(self):   # something registered was found, and the run went on all the same: asked at its end, so that no run ends well with it
        return not self.stopped and any(self.rules[h.rule].kind != "reminder" for h in self.hits)

    def tell(self, *groups):
        """What is there for people to look at, in the texts of these groups ("": the set, and the names). How many things: the
        suspicious ones, the reminders."""
        look, n = self.report.look, [0, 0]; hints = [h for h in self.hits if self.rules[h.rule].kind == "reminder" and h.group in groups]
        if any(r.kind == "reminder" for r in self.rules): self.report.asked.add("reminder")
        there = collections.Counter(h.where for h in hints); seen = collections.Counter()
        for h in hints:   # judged as the first, the second, ... of so many on its line: which line of the word list it is changes with the list, and which word it is stays out of the record
            seen[h.where] += 1; n[1] += h.times
            look("%s: reminder, %s", h.where, self.rules[h.rule].label, about="%s: reminder %d of %d" % (h.where, seen[h.where], there[h.where]), sort="reminder")
        for where, called, text in [("%s line %d" % (called, i + 1), called, l) for (g, called), t in self.texts.items() if g in groups for i, l in enumerate(t.split("\n"))] + [(w, "", p) for g, w, p in self.names if g in groups]:
            for what in suspicious(text).get(1, ()): look("%s: %s", where, what); n[0] += 1
        return n


WHOLE = True   # the last line: see __init__.py
