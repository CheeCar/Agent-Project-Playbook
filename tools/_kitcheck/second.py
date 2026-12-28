"""The search for personal items and words once more, in another way. privacy.py looks for each of them in the text as it is
written, with patterns; here a text is put into one form first (full-width characters plain, a letter and its marks one character,
everything in small letters), and characters are compared there; and once more with %20 and the like, as a web address has
them, read as what they stand for.

The two are kept apart on purpose. This file takes nothing from privacy.py: it reads the personal items, the word list, and the files
by itself. One of the two finding something is enough to stop the run (scan.py), so an edit that breaks one of them loses
nothing as long as the other works. When what is to be found changes, both have to change. What both miss alike stays
unnoticed; that is what the made-up samples and texts are for, which each run asks of both (madeup.py).
"""
import collections, html, io, os, re, unicodedata, urllib.parse, zipfile

Rule = collections.namedtuple("Rule", "kind label word bare patterns")   # word: in its one form; bare: the same without separators, for a personal item of six letters or more
_PLAIN = str.maketrans("".join(map(chr, range(0xFF01, 0xFF5F))) + "\u3000\u3002", "".join(map(chr, range(0x21, 0x7F))) + " .")


def _plain(s): return s.translate(_PLAIN)
def _nfc(s): return unicodedata.normalize("NFC", s)
def _both(s): return _nfc(_plain(s))
def _one(s): return _nfc(re.sub("i\u0307|\u0131", "i", unicodedata.normalize("NFD", _plain(s)).casefold()))   # the one form; an i is the same with and without its dot
def _bare(s): return "".join(s.split()).replace(".", "").replace("_", "").replace("-", "")   # without what may stand between two letters of an item


def _all(text, word):   # each place where word starts in text, also where two of them overlap
    i = text.find(word)
    while i >= 0:
        yield i
        i = text.find(word, i + 1)


def _address(s):   # s as the reader of a web address reads it
    return re.sub("(?:%[0-9a-f]{2})+", lambda m: urllib.parse.unquote_to_bytes(m[0]).decode("utf-8", "replace"), s, flags=re.I) if "%" in s else s


def files(folder):   # {path from folder on, with "/": where it is} of every file in it, and of every link; a folder that can't be listed stops the run
    def stop(error): raise error
    return {os.path.relpath(p, folder).replace(os.sep, "/"): p for d, ds, fs in os.walk(folder, onerror=stop)
            for p in [os.path.join(d, x) for x in fs] + [os.path.join(d, x) for x in ds if os.path.islink(os.path.join(d, x))]}


def whole(path):
    with open(path, "rb") as f: return f.read()


def ends(text): return text.replace("\r\n", "\n").replace("\r", "\n")   # each line ending the same way
def read(path): return ends(whole(path).decode("utf-8", "replace"))   # what is no UTF-8 stops a tool that reads it; one that passed over it read another text


def visible(name, xml):
    """The texts a reader of a Word file sees in one part of it: each run of text up to the next paragraph, cell, break, or
    picture; and the values of its properties, and what is written in a tag with an escape in it. (wordscan.py reads the same with an
    XML parser.)"""
    if not name.startswith(("word/", "docProps/")) or not name.endswith(".xml"): return []
    if name.startswith("docProps/"): return [html.unescape(x) for x in re.findall(r"<[^/?!<>](?:[^<>]*[^/<>])?>([^<>]+)</", xml) + re.findall(r"\sname=\"([^\"]+)\"", xml)]
    xml = re.sub(r"<w:noBreakHyphen[^>]*>", "<w:t>\u2011</w:t>", re.sub(r"<w:softHyphen[^>]*>", "<w:t>\u00ad</w:t>", xml))
    return [html.unescape("".join(re.findall(r"<w:(?:t|delText|instrText)(?:\s[^>]*)?>([^<]*)</", piece)))
            for piece in re.split(r"<w:(?:p|tc|br|cr|tab|drawing|object|fldChar)(?=[\s/>])", xml)] + [html.unescape(x) for x in re.findall(r"=\"([^\"<]*&[^\"<]*)\"", xml)]


class Look:
    """personal: the value of SELF_CHECK_PERSONAL as it was given; words: the text of the word list. Both are read again here;
    privacy.py has refused what is written wrong before."""
    def __init__(self, personal, words="", without=True):
        self.rules, self.without = [], without   # without: whether it was said that there need not be a personal item
        for part in personal.split("|"):
            if not part.strip(): continue
            label, word = (x.strip() for x in part.split("=", 1))
            self.rules.append(Rule("personal", label, _one(word), _bare(_one(word)) if len(_bare(_both(word))) >= 6 else "", ()))
        for n, l in enumerate(re.split("\r\n|\r|\n", words[words[:1] == "\ufeff":]), 1):
            l = l.strip(); kind = "word"
            if not l or _plain(l[0]) == "#": continue
            if l[:2] == "提醒" and l[2:3].isspace(): kind, l = "reminder", l[3:].lstrip()
            pattern = _plain(l[:3]).lower() == "re:"
            self.rules.append(Rule(kind, "word list line %d" % n, "" if l[:3] == "re:" else _one(l), "",
                                   tuple(re.compile(x) for x in dict.fromkeys((l[3:], _nfc(l[3:])))) if pattern else ()))
        self.patterns = [(n, rx) for n, r in enumerate(self.rules) for rx in r.patterns]
        self.kept = {}

    def same_rules(self, rules):
        """Whether privacy.py read the same: the kind of each and what its lines are told by, in order. Not when there is no
        personal item and nobody said that there need not be one: the run had to stop before."""
        return (self.without or "personal" in [r.kind for r in self.rules]) and [(r.kind, r.label) for r in rules] == [(r.kind, r.label) for r in self.rules]

    def _words_in(self, text):   # (rule number, the text it was found in, start, end) of the items and words
        one = _one(text); bare = at = None
        for n, r in enumerate(self.rules):
            if r.word:
                for a in _all(one, r.word): yield n, one, a, a + len(r.word)
            if r.bare:
                if bare is None: bare = _bare(one)
                for a in _all(bare, r.bare):
                    if at is None: at = [i for i, c in enumerate(one) if _bare(c)]
                    yield n, one, at[a], at[a + len(r.bare) - 1] + 1

    def _matched_in(self, text):   # the same of the expressions: in the whole text and on each line
        for t in dict.fromkeys(form(text) for form in (str, _plain, _nfc, _both)) if self.patterns else ():
            pieces, start = [(0, t)], 0
            for l in t.split("\n") if "\n" in t else (): pieces.append((start, l)); start += len(l) + 1
            for n, rx in self.patterns:
                for start, piece in pieces:
                    for m in rx.finditer(piece): yield n, t, start + m.start(), start + m.end()

    def places(self, text):
        """{(rule number, line, start, end)} of everything found in text; start and end in the form it was found in."""
        if text not in self.kept:
            t = text[text[:1] == "\ufeff":]   # a byte order mark is no part of the first line
            self.kept[text] = {(n, x.count("\n", 0, a) + 1, a, b) for y in dict.fromkeys((t, _address(t), _address(_address(t)))) for f in (self._words_in, self._matched_in) for n, x, a, b in f(y)}
        return self.kept[text]

    def in_name(self, path):
        """{(rule number, start, end)} in a path: as in a text, and each name on the way that an expression fits as a whole."""
        out, at = {(n, a, b) for n, _, a, b in self.places(path)}, 0
        for part in path.split("/"):
            out |= {(n, at, at + len(part)) for n, rx in self.patterns for t in {part, _plain(part), _nfc(part), _both(part)} if t and any(m.span() == (0, len(t)) for m in rx.finditer(t))}
            at += len(part) + 1
        return out

    def _wide(self, b):   # in bytes that are no plain text in UTF-8: they may hold UTF-16 text, or Latin-1 (only what isn't the same in UTF-8, and no two letters, which are there by chance)
        for k, code in ((0, "utf-16-le"), (1, "utf-16-le"), (0, "utf-16-be"), (1, "utf-16-be"), (0, "latin-1")):
            t = _one((b[k:] if code == "latin-1" else b[k:k + (len(b) - k) // 2 * 2]).decode(code, "surrogatepass"))
            for n, r in enumerate(self.rules):
                if r.word and r.word in t and not (code == "latin-1" and (len(r.word) < 3 or r.word.isascii())): yield n

    def in_bytes(self, name, b):
        """The numbers of the rules that have a place in a file of the packages: in its bytes; of a Word file or a zip file: in
        the names, comments, and bytes of its parts, and in what a reader of the Word file sees."""
        key = name.endswith(".docx"), b
        if key in self.kept: return self.kept[key]
        out = set()
        if not zipfile.is_zipfile(io.BytesIO(b)):   # in the bytes of a zip file itself something would be there by chance; its parts and their names are looked through one by one
            text = b.decode("utf-8", "ignore"); out |= {n for n, _, _, _ in self.places(ends(text))}
            if text.encode("utf-8") != b or "\0" in text: out.update(self._wide(b))
        else:
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                out |= self.in_bytes("", z.comment) if z.comment else set()
                for i in z.infolist():
                    part = z.read(i); out |= {n for n, _, _ in self.in_name(i.filename)} | self.in_bytes(i.filename, part)
                    for more in (i.comment, i.extra): out |= self.in_bytes("", more) if more else set()
                    if key[0]: out |= {n for t in visible(i.filename, part.decode("utf-8", "ignore")) for n, _, _, _ in self.places(ends(t))}
        self.kept[key] = out
        return out


WHOLE = True   # the last line: see __init__.py
