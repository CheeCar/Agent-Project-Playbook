"""What the finished packages of the build hold: every file in them, what is inside the zip files and the Word files, and every
name. This is the one place where the build searches them, and it is tried on made-up packages before each build (madeup.py).

Each place in their bytes counts, as often as the bytes are there: files, names, comments, extra fields, and the parts inside the
Word files, read as UTF-8, and as UTF-16 (either byte first) and Latin-1 where they can hold it. Only what is nowhere in the bytes is counted
where it shows instead: in the names put together, and in the text that a reader of a Word file sees.

Personal items, words of the word list, and the fixed words are not allowed at all; both searches are asked (privacy.py and second.py).
What only looks suspicious (scan.py) was judged in the sources, by the self-checks that the build runs first; here it counts when it is in
the packages and not in the sources: the way they are made has put it there.
"""
import collections, contextlib, html, io, itertools, re, unicodedata, zipfile

from . import privacy, scan, second, wordscan

FIXED = [("fixed word " + w, re.compile(re.escape(w), re.I), w) for w in ("gmail", "c2pa", "ghp_", "github_pat_", "BEGIN PRIVATE")]   # never allowed
NEW = [("fixed word " + w, re.compile(re.escape(w) + r"[^\s\"'<>`|]*", re.I), w) for w in ("/Users/", "/home/", "C:\\Users")] + [
    ("anything shaped like an email address", re.compile(r"[\w.+-]+@(?!v?\d+(?:\.\d+)+(?:[-+]|\.?(?:\s|$)))[\w-]+(?:\.[\w-]+)*?\.[A-Za-z]{2,}"), None)]   # allowed when the sources have the same; name@1.2.3 names a version

Package = collections.namedtuple("Package", "name files zipped")   # its name; {path: bytes}; the bytes of the zip file
Copy = collections.namedtuple("Copy", "path data")   # a Word file beside the packages


def _stored(c):
    """A letter with its marks in every way it can be stored: each mark of its own, or joined to the letter, in any order that is
    the same letter."""
    s = unicodedata.normalize("NFD", c); ways = [s[0] + "".join(m) for m in itertools.permutations(s[1:])] if 1 < len(s) < 6 else [s]
    return {c} | {unicodedata.normalize("NFC", w[:k]) + w[k:] for w in ways if unicodedata.normalize("NFD", w) == s for k in range(1, len(w) + 1)}


def _in_bytes(words):
    """An expression that finds these words in bytes, stored as UTF-16, at an even place or an odd one, either byte first: each letter
    in any case and full width or not, a letter and its marks in one character or in several. Those that UTF-8 stores otherwise are
    found in Latin-1 too, as a picture has the name of its author; not when they have two letters only, which stand in any
    picture by chance."""
    def letter(c, code):
        forms = {f(c) for f in (str, str.lower, str.upper, str.title, str.casefold)}
        forms |= {y for x in forms for y in _stored(x)}
        forms |= {"".join(chr(ord(x) + 0xFEE0) if "!" <= x <= "~" else "\u3000" if x == " " else x for x in f) for f in forms}
        if c == ".": forms.add("\u3002")
        stored = []
        for x in sorted(forms, key=lambda x: (-len(x), x)):
            with contextlib.suppress(UnicodeEncodeError): stored.append(re.escape(x.encode(code)))   # Latin-1 has some of them only
        return b"(?:" + (b"|".join(stored) or b"(?!)") + b")"
    return re.compile(b"|".join(b"".join(letter(c, code) for c in w) for code in ("utf-16-le", "utf-16-be", "latin-1") for w in (unicodedata.normalize("NFC", w) for w in words)
                                if code != "latin-1" or len(w) > 2 and not w.isascii()))


def _plain_text(b):   # whether bytes are a text in UTF-8: there two Latin letters are not a Chinese one in UTF-16, though the bytes are the same
    try: b.decode("utf-8")
    except UnicodeDecodeError: return False
    return b"\0" not in b


class Packed:
    """report: the result.Failures that counts and prints; rules: the words (reminders are skipped) and the personal items to look for; look: the
    second search for the same rules, in the same order (second.Look); sources: the texts that the packages are made of."""
    def __init__(self, report, rules, look, sources):
        self.report, self.rules, self.look = report, rules, look
        self.asked = [k for k, r in enumerate(rules) if r.kind != "reminder"]
        text = "\n".join(sources); self.sources = "\n".join((text, html.unescape(text), unicodedata.normalize("NFKC", text)))
        self.in_bytes, self.in_names, self.in_texts = collections.Counter(), collections.Counter(), collections.Counter()   # how often each: by the number of the rule, or what a fixed word is called
        self.known, self.word_files, self.where = {}, {}, collections.defaultdict(dict)
        self.again, self.seen, self.odd = set(), set(), {}   # the rules that the second search finds; the files it looked through; {(file, what is suspicious in it): the piece of text}
        self.wide = {k: _in_bytes(rules[k].plain) for k in self.asked if rules[k].plain}
        self.fixed_wide = [(what, _in_bytes([w])) for what, _, w in FIXED + NEW if w]

    def look_through(self, packages, copies, name):
        """Everything in the packages and in the Word files beside them; name: what the packages are named by. Gives back the
        Word file that can't be looked through, or None."""
        names, inside, beside, packed = [], [], [], set()
        for p in packages:
            names += [(p.name, p.name), (p.name + ".zip", p.name + ".zip")]; self._second(p.name + ".zip", p.zipped)
            for path, b in p.files.items():
                label = p.name + "/" + path; self._second(label, b); self._data(path.encode()); inside.append((path, label))
                if path.endswith(".docx"):
                    if not self._word_file(b, label): return label
                    packed.add(b)
                else: self._data(b)
            with zipfile.ZipFile(io.BytesIO(p.zipped)) as z:
                self._data(z.comment)
                for i in z.infolist():
                    for part in (i.filename.encode(), i.comment, i.extra): self._data(part)
        for c in copies:
            beside.append((c.path, c.path)); self._second(c.path, c.data)
            if not self._word_file(c.data, c.path, c.data in packed): return c.path
        for path, label in names + beside: self._name(path, label)
        # A rule for the whole name the packages have may match no longer once something is put after it.
        self._name(name, name, new=True)
        for path, label in inside + beside: self._name(path, label, whole=True)   # each name on the way on its own: a rule for a whole name (^...$) finds it
        return None

    def missed(self, folder):   # how many files there were not looked through as they are
        return sum(second.whole(p) not in self.seen for p in second.files(folder).values())

    def _second(self, path, b):   # a file, looked through by the second search
        self.seen.add(b)
        found = {k for k, _, _ in self.look.in_name(path)} | self.look.in_bytes(path, b)
        for k in found: self.again.add(k); self.where[k][path] = None

    def _in(self, text):   # how often each thing looked for is in a text; a line may end as it likes
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        n = collections.Counter(self.asked[k] for k, _, _ in privacy.places(text, [self.rules[k] for k in self.asked]))
        n.update({what: len(rx.findall(text)) for what, rx, _ in FIXED})
        n.update({what: sum(m[0] not in self.sources for m in rx.finditer(text)) for what, rx, _ in NEW})
        return +n

    def _data(self, b):   # bytes of the packages, once for each time they are there
        if b not in self.known:
            n = self._in(b.decode("utf-8", "ignore"))
            if not _plain_text(b):
                n.update({what: len(rx.findall(b)) for what, rx in [*self.wide.items(), *self.fixed_wide]})
            self.known[b] = +n
        self.in_bytes.update(self.known[b])

    def _name(self, name, label, whole=False, new=False):
        """A name put together; label: as it is shown. whole: its bytes were counted already; what is new is a rule that matches
        one of the names on the way as a whole. new: a part of names given before, for the rules found in none of them."""
        n = collections.Counter(k for k, _, _ in privacy.whole_names(name, self.rules) if k in self.asked) if whole else self._in(name)
        if new: n = collections.Counter(k for k in n if not self.in_names[k])
        self.in_names.update(n); self._found_at(n, label)

    def _word_file(self, b, label, again=False):
        """A Word file (b: its bytes): the bytes inside it, and the texts that a reader sees. again: the same file was in a
        package, so what is in it was counted there. Gives back whether it could be looked through."""
        if b not in self.word_files:
            parts, texts = [], []
            try:
                with zipfile.ZipFile(io.BytesIO(b)) as docx:
                    for i in docx.infolist():
                        data = docx.read(i); parts += [data, i.filename.encode(), i.comment, i.extra]
                        texts.extend(wordscan.views(i.filename, data))
            except zipfile.BadZipFile:   # a text renamed to .docx: told, and its bytes are searched all the same
                self.report.fail("%s is not a Word file", label); self._data(b)
                return True
            except (OSError, ValueError, LookupError, wordscan.ET.ParseError): return False
            n = collections.Counter()
            for t in texts:
                n.update(self._in(t))
                for what, rx in scan.NETS:
                    for m in re.finditer(r"[\w@.%%&#;/\\:~+-]*(?:%s)[\w@.%%&#;/\\:~+-]*" % rx.pattern, unicodedata.normalize("NFKC", t), re.I | re.A):
                        if m[0] not in self.sources: self.odd.setdefault((label, what), m[0])
            self.in_texts.update(n); self.word_files[b] = parts, n
        parts, n = self.word_files[b]
        for part in () if again else parts: self._data(part)
        self._found_at(set(n).union(*(self.known[part] for part in parts)), label)
        return True

    def _found_at(self, ks, label):   # only names as shown are kept, each once
        for k in ks: self.where[k][label] = None

    def tell(self):
        fail, say = self.report.fail, self.report.say
        given = [r for r in self.rules if r.kind == "personal"]
        if given: say("personal items: %d given, all scanned for", len(given))
        else: say("personal items not scanned: --no-personal-check (for this run only; ask the owner again next time)")
        for what, _, _ in NEW[:3] + FIXED + NEW[3:]:
            n = self.in_bytes[what] or self.in_names[what] + self.in_texts[what]
            if n: fail("%s: %d times", what, n)
            else: say("%s: 0", what)
        for k in sorted((k for k, r in enumerate(self.rules) if r.kind != "reminder"), key=lambda k: self.rules[k].kind == "personal"):
            r = self.rules[k]; n = self.in_bytes[k] or self.in_names[k] + self.in_texts[k] or int(k in self.again)
            if r.kind == "word":
                if n: fail("%s: %d times", r.label, n)
                else: say("%s: 0", r.label)
            else:
                if n: fail("personal: %s: %d times", r.label, n)
                else: say("personal: %s: 0", r.label)
            if n and self.where.get(k): say("  affected output: %s", ", ".join(self.where[k]))
        for (label, what), piece in self.odd.items(): fail("%s: %s is not in the sources, and looks suspicious (%s)", label, piece, what)


WHOLE = True   # the last line: see __init__.py
