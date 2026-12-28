"""Personal items and the word list: how they are read, and the first of the two searches for them (the second: second.py).
scan.py asks both before anything else is looked at, and a run in which one of them finds something goes no further.

Nothing here prints, exits, or reads the environment: each function returns data, or a problem for the tool to say.

How a text is matched (the same in the three tools):
- A personal item is looked for in the whole text: written as given, and loosely (also without spaces, dots,
  underscores, and hyphens) when it has at least 6 letters left without them; any case.
- A word of the word list is looked for on each line and in the whole text: a rule meant for one line (^ and $) keeps
  its meaning, and one that reaches over a line end is found too. A plain word is found in any case; a rule written
  "re:" as written. A capitalized or full-width variant of the prefix also keeps the old, literal meaning of
  the entire entry. Plain words and personal items include overlapping occurrences.
- A letter with a mark can be stored as one character or as the letter and then the mark (NFC and NFD). Each item and
  each word is also tried in its NFC form on the text with every letter and its marks put together (NFC), and the
  places found there are taken back to the text; so either way of storing is found, on either side, and the places,
  line numbers, and columns are those of the text as it is.
- A full-width letter, digit, or sign (ａ, １, ＠, ．, ／, and the rest of U+FF01 to U+FF5E), the ideographic space, and
  the ideographic full stop are read as their plain forms too (a, 1, @, ., /, a space, a dot), one character for one: in
  the text, and in a personal item and a plain word of the word list (not in a "re:" rule). So an item or a word typed
  with an input method that writes them full width is found either way.
- Some letters have a capital that is written with more than one character (\u00df and SS, a ligature and its letters).
  Where a text, an item, or a word has one of them, the text is looked at once more with everything in one form for any
  case (the caseless match of Unicode), and the places found there are taken back to the text too. The letter i is the
  same with and without its dot there, as it is everywhere here: i, I, \u0131, \u0130, and an i with a dot as a mark of its own.
- In a web address copied from a browser, a space and each letter other than a to z stand as % and two digits for each of
  their bytes in UTF-8 (%20, %C3%A9). A text with such signs is looked at once more, in all these ways, with the
  characters they stand for in their place (and again, when there are such signs in that); the places found there are
  taken back to the text too.
- A place is where a match starts. One rule found twice at the same place (by two of the ways above) counts once.
- A rule that takes no characters where it matches (it only looks around it, like re:(?=x)) is found too: its place is
  the whole line it matches on, and it counts once on that line. A
  rule that matches an empty text (re:, ^, $, ^$) is refused when the word list is read: it would hit every line.

second.py searches the same texts in another way: whoever changes what is found here changes it there too.
"""
import errno, os, re, unicodedata, warnings

QUOTES = ("\"'`´“”‘’„‚‛‟«»‹›「」『』"
          "〝〞〟＂＇｢｣﹁﹂﹃﹄｀′″‵❛❜❝❞˝")
# straight, curly, low, reversed, angle, corner (half-width and upright ones too), double-prime, full-width, and
# ornament quotes, the backtick (full-width too), the acute and the double acute accent, and the primes. Brackets of any
# kind, asterisks, and the letter apostrophe (U+02BC, a letter in some languages) are not quotes: they are taken as part of the word


def written_wrong(cat, word):   # ways of writing a part that could never be found in a file; the part itself is never in the reason
    if not cat: return "has no category before \"=\""
    if "\n" in word or "\r" in word: return "has a line break in the word (one item per line? join the parts with \"|\")"
    if "=" in word: return "has a second \"=\" (two parts joined with something other than \"|\"?)"
    if any(x[0] in QUOTES or x[-1] in QUOTES for x in (cat, word)): return "has a quote at the start or the end of the category or of the word (quotes around the whole value, or around one part? They would be looked for too; take them out)"
    try: (cat + word).encode("utf-8")
    except UnicodeEncodeError: return "is not UTF-8 text"


class Rule:
    """One personal item or one line of the word list. kind: "personal", "word", or "reminder" (a line of the word list
    starting with "提醒 "). label: the category, or "word list line N". short: a one- or two-character ASCII item, looked for in the files like any other, but not in what the tool itself says (hide). plain: the words to look for as UTF-16 too (the build), or ()."""
    def __init__(self, kind, label, rxs, line_wise, short=False, plain=(), loose=False):
        self.kind, self.label, self.rxs, self.line_wise, self.short, self.plain, self.loose = kind, label, rxs, line_wise, short, plain, loose
        # The regular expressions precede one matcher per plain form. Plain matches can overlap.
        self.pattern_count = len(rxs) - len(plain)
        self.odd = any(_ODD.search(x) for x in plain)
        self.caseless = [_exactly_or_loose(x, loose) for x in dict.fromkeys(_caseless(x.translate(_WIDE)) for x in plain)]


# Letters whose capital and small forms are not one character for one, or which re.I does not take as the same in every
# version of Python. re.I takes all the others as the same, so only a text or a word with one of these is looked at in
# its caseless form too.
_ODD = re.compile("[\u00df\u0130\u0149\u01f0\u0345\u0390\u03b0\u0587\u1c80-\u1c88\u1e96-\u1e9a\u1e9e\u1f50-\u1ffc\ufb00-\ufb06\ufb13-\ufb17]|[iI]\u0307")


def _caseless(s):   # one form for every way of writing the same letters in any case
    return unicodedata.normalize("NFC", unicodedata.normalize("NFD", s).casefold().replace("i\u0307", "i").replace("\u0131", "i"))


def _exactly_or_loose(w, loose):   # as personal_items() does it, for a word in its caseless form
    letters = map(re.escape, re.sub(r"[\s._-]+", "", w))
    return re.compile(re.escape(w) + ("|" + r"[\s._-]*".join(letters) if loose else ""))


def _forms(s):   # s as given, and its NFC form when that differs
    n = unicodedata.normalize("NFC", s)
    return [s] if n == s else [s, n]


# Full-width letters, digits, and signs (U+FF01 to U+FF5E), the ideographic space, and the ideographic full stop, each read
# as its plain form (one character for one, so a place found stays where it is): an item or a word typed with an input
# method that writes them full width.
_WIDE = {c: c - 0xFEE0 for c in range(0xFF01, 0xFF5F)}
_WIDE.update({0x3000: 0x20, 0x3002: 0x2E})


def _plain_forms(s):   # the forms of s, and those of s with its full-width characters plain (a personal item, a plain word)
    out = _forms(s)
    p = s.translate(_WIDE)
    return out if p == s else out + [x for x in _forms(p) if x not in out]


def personal_items(value):
    """The personal items of "category=word|category=word": (rules, None), or (None, (part number, why)) for the first
    part written wrong. A part with nothing in it (between two "|") is skipped."""
    out = []
    for k, part in enumerate(value.split("|"), 1):
        if not part.strip(): continue
        # A wide separator can merge two items, even leaving a value in the category we would print.
        if "｜" in part or "＝" in part:
            return None, (k, 'has a full-width separator; use ASCII "=" and "|" in category=word|category=word')
        if "=" not in part: return None, (k, "has no \"=\"; write category=word")
        cat, word = (x.strip() for x in part.split("=", 1))
        if not word: return None, (k, "has no word after \"=\" (a variable left empty?); give the word, or take the part out")
        wrong = written_wrong(cat, word)
        if wrong: return None, (k, "%s; write category=word, the parts joined with \"|\"" % wrong)
        pw = word.translate(_WIDE)   # a full-width item is taken as its plain form: a short one is short as that is
        short = len(pw) < 3 and all(ord(c) < 128 for c in pw)
        core = re.sub(r"[\s._-]+", "", unicodedata.normalize("NFC", pw))
        loose = len(core) >= 6   # short words only exactly: the loose form of a short word matches ordinary text
        rxs = []
        for w in _plain_forms(word):
            c = re.sub(r"[\s._-]+", "", w)
            rxs.append(re.compile("|".join([re.escape(w)] + ([r"[\s._-]*".join(re.escape(x) for x in c)] if loose else [])), re.I))
        out.append(Rule("personal", cat, rxs, False, short=short, plain=tuple(_plain_forms(word)), loose=loose))
    return out, None


def _kind_of_error(e):   # the kind of error only: what Python says about a pattern may quote part of it
    if isinstance(e, OverflowError): return " (a repeat count too large)"
    if isinstance(e, RecursionError): return " (nested too deep)"
    if isinstance(e, MemoryError): return " (too large)"
    return ""


def word_list(text):
    """The rules of a word list (the file's text): (rules, None), or (None, why). One byte order mark at the very start
    is not part of the first line. Empty lines and lines starting with "#" are skipped; "提醒 " starts a reminder; "re:"
    a regular expression. These marks are read on the plain form of the line, so a mark typed full width ("＃", "re：",
    "ｒｅ:") counts as well; "re:" in any case, and "提醒" followed by any space (an ideographic one too). The pattern
    after "re:" is kept as written. Reject ambiguous spacing and invisible separators without quoting the line.
    Only the original lowercase ASCII "re:" prefix is exclusively a regular expression."""
    if text.startswith("\ufeff"): text = text[1:]
    out = []
    re.purge()   # a pattern compiled before in this process would not warn again (see below)
    for k, l in enumerate(re.split(r"\r\n|\r|\n", text), 1):   # a line ends with LF, CRLF, or CR alone
        # Check before strip() and before skipping comments: a second rule could otherwise disappear.
        if re.search(r"[\x00\x0b\x0c\x1c-\x1e\x85\u2028\u2029]", l):
            return None, "word list line %d: unexpected control or line separator; use UTF-8 and LF, CRLF or CR" % k
        if "\ufeff" in l:
            return None, "word list line %d: unexpected byte order mark; keep at most one at the start of the file" % k
        l = l.strip(); p = l.translate(_WIDE)   # the plain form: one character for one, so places in p are places in l
        if not l or p.startswith("#"): continue
        if re.search(r"[\u200b-\u200d\u2060]", l):
            return None, "word list line %d: invisible character; remove it or spell it with a Unicode escape in a regular expression" % k
        if re.match(r"提醒\s*:", p):
            return None, "word list line %d: use a space after the reminder mark, without a colon" % k
        m = re.match(r"提醒\s+", p); warn = m is not None; w = l[m.end():] if warn else l
        mark = w.translate(_WIDE)
        if re.match(r"re\s+:|re:\s", mark, re.I):
            return None, "word list line %d: write re:pattern with no spaces around the colon; use \\x20 for a leading space" % k
        regex = mark[:3].lower() == "re:"
        # A variant like "Re:" was a case-insensitive plain word before it became a regex mark.
        # Search both under one line number, including the literal in the build's UTF-16 scan.
        plain = () if w.startswith("re:") else tuple(_plain_forms(w))
        with warnings.catch_warnings(record=True) as heard:   # what Python says about a pattern names the file of the tool, a path
            warnings.simplefilter("always")
            try:
                rxs = [re.compile(x) for x in _forms(w[3:])] if regex else []
                rxs.extend(re.compile(re.escape(x), re.I) for x in plain)
            except Exception as e:   # re.error, OverflowError (a repeat count too large), RecursionError, and the like
                return None, "word list line %d is not a valid regular expression%s" % (k, _kind_of_error(e))
        if heard:   # e.g. FutureWarning: the pattern may mean something else in a later Python
            return None, "word list line %d: Python warns about this regular expression (%s); write it another way" % (k, heard[0].category.__name__)
        if regex and any(rx.search("") is not None for rx in rxs):   # it would hit every line of every file
            return None, "word list line %d matches an empty text, so it would hit every line; write what it should find" % k
        out.append(Rule("reminder" if warn else "word", "word list line %d" % k, rxs, True, plain=plain))
    if not out: return None, "the word list given with --words has no words"
    return out, None


def _nfc(text):
    """None when text is NFC already; else (text in NFC, start, end): character i of the NFC text comes from text[start[i]:end[i]].
    A letter, the marks after it, and what joins it into one character (Korean letters into a syllable) are one group,
    put into NFC on its own; so a place found in the NFC text is taken back to whole groups of the text."""
    if unicodedata.is_normalized("NFC", text): return None
    return _by_letter(text, lambda g: unicodedata.normalize("NFC", g))


def _by_letter(text, form):   # see _nfc: each group of text put through form
    out, start, end, i, n = [], [], [], 0, len(text)
    while i < n:
        j = i + 1
        while j < n and (unicodedata.combining(unicodedata.normalize("NFD", text[j])[0]) or   # a mark; also one that is two in one character
                         len(unicodedata.normalize("NFC", text[i:j + 1])) < len(unicodedata.normalize("NFC", text[i:j])) + 1):
            j += 1
        g = form(text[i:j])
        out.append(g); start += [i] * len(g); end += [j] * len(g)
        i = j
    return "".join(out), start, end


def _find(rx, s, line_wise, overlap=False):   # (start, end) of each match; one that takes no characters too (start == end)
    if overlap:
        # Personal items and literal words are nonempty. Keep overlapping starts.
        found, pos = set(), 0
        while pos < len(s):
            m = rx.search(s,pos)
            if not m: break
            found.add(m.span())
            pos = m.start()+1
        return found
    found = {m.span() for m in rx.finditer(s)}
    if line_wise and "\n" in s:
        at = 0
        for line in s.split("\n"):
            found.update((at + a, at + b) for a, b in (m.span() for m in rx.finditer(line)))
            at += len(line) + 1
    return found


def _line_of(text, i):   # (start, end) of the line of text that position i is on; i on a line end is on that line
    return text.rfind("\n", 0, i) + 1, (lambda e: len(text) if e < 0 else e)(text.find("\n", i))


def _views(text):
    """(view, offset) pairs the rules are matched in: text; text with the characters of _WIDE plain (when it has any);
    and each of these without a byte order mark at the very start, so that a rule for the start of a line finds line 1.
    A place found in a view is that place of text, offset added."""
    out = [(text, 0)]
    plain = text.translate(_WIDE)
    if plain != text: out.append((plain, 0))
    if text.startswith("\ufeff"): out += [(v[1:], 1) for v, _ in list(out)]
    return out


def whole_names(path, rules):
    """[(rule number, start, end)] in path for each name on the way ("/" between them) that a rule matches as a whole: a rule
    for a whole name (re:^zzqdir$) finds it there. A match over part of a name only is not one (^TODO\\b in TODO.md is a
    rule for the text); places(path) finds those already where they count."""
    out, at = [], 0
    for part in path.split("/"):
        if part: out.extend((k, at + a, at + b) for k, a, b in places(part, rules) if a == 0 and b == len(part))
        at += len(part) + 1
    return out


def name_places(path, rules):   # every place in a name (a path given or listed): those in it as a text, and the names on the way
    return sorted(set(places(path, rules)) | set(whole_names(path, rules) if "/" in path else ()))


_ESCAPED = re.compile("(?:%[0-9A-Fa-f]{2})+")


def _unescaped(text):
    """(text with the characters that %20, %C3%A9, and the like stand for, start, end), start and end as in _nfc(). What stands for
    no character stays as it is."""
    out, start, end, at = [], [], [], 0
    def as_it_is(a, b): out.append(text[a:b]); start.extend(range(a, b)); end.extend(range(a + 1, b + 1))
    for m in _ESCAPED.finditer(text):
        b, i = bytes.fromhex(m[0].replace("%", " ")), 0
        while i < len(b):
            for n in range(1, 5):   # how many bytes the next character has
                try: c = b[i:i + n].decode("utf-8")
                except UnicodeDecodeError: continue
                a = m.start() + 3 * i; as_it_is(at, a); at = a + 3 * n
                out.append(c); start.append(a); end.append(at)
                break
            else: n = 1
            i += n
    as_it_is(at, len(text))
    return "".join(out), start, end


def places(text, rules):
    """[(rule number, start, end)] in text, sorted: every place a rule matches (see the top of this file)."""
    out = set()
    for view, at in _views(text):
        norm = _nfc(view)
        for k, r in enumerate(rules):
            for j, rx in enumerate(r.rxs):
                overlap = j >= r.pattern_count
                out.update((k,) + (_line_of(text, at + a) if a == b else (at + a, at + b)) for a, b in _find(rx, view, r.line_wise, overlap))
                if norm:
                    t, st, en = norm
                    out.update((k,) + (_line_of(text, at + (st[a] if a < len(st) else len(view))) if a == b else (at + st[a], at + en[b - 1]))
                               for a, b in _find(rx, t, r.line_wise, overlap))
    view, at = _views(text)[-1]
    odd = _ODD.search(unicodedata.normalize("NFC", view)) is not None   # such a letter can be stored in parts too: it is asked for put together
    if odd or any(r.odd for r in rules):   # some letter with a capital of another length: once more, everything in its caseless form
        whole = _caseless(view); asked = [(k, rx) for k, r in enumerate(rules) if odd or r.odd for rx in r.caseless if rx.search(whole)]
        if asked:
            t, st, en = _by_letter(view, _caseless)
            out.update((k, at + st[a], at + en[b - 1]) for k, rx in asked for a, b in _find(rx, t, False, True))
    t, st, en = _unescaped(text) if _ESCAPED.search(text) else (text, (), ())
    if t != text: out.update((k, st[a], en[b - 1]) for k, a, b in places(t, rules) if a < b)
    first = {}   # one rule at one place (where it starts) once: the longest of what was found there
    for k, a, b in out:
        if (k, a) not in first or b > first[(k, a)]: first[(k, a)] = b
    return sorted((k, a, b) for (k, a), b in first.items())


# Made-up items and words, tried before every run of the two self-checks and the build: (what is looked for, what must be found
# of it). Each is looked for in several texts: two of it side by side between Chinese characters (not those for the start or
# the end of a line); one on the first line and one on the last, also after a byte order mark; then all samples together, each at
# three places, among signs that stand beside words in the kit; and some of them in long texts, on a line of more than 5,000
# characters and again at the end, some 255,000 characters on (the longest text the tools look through, inside a Word document of
# the kit, has some 200,000). It must be found whole, at each of its places, once, and nothing else with it.
# Each line of the word list is there twice, as a word and as a reminder; the kind and the line number of each must be right too.
# What they try, for personal items (long ones, short ones, and those of two letters), words, and regular expressions: as
# written, in capitals, with other separators; over a line end, and at the start and the end of a line; a letter with a mark
# stored one way here and the other way there, both ways round; full-width characters in the text and in the item or word
# (each one there is, with the space and the full stop); the last two together, and each over a line end; letters whose capital
# is written with more characters.
# That is all they try: the fixed words and the e-mail addresses, for example, which the tools look for in a way of their
# own, have no sample. A search that gets one wrong could report 0 with personal information in the kit, and what is
# published can't be taken back, so the run stops there. Needed as long as the tools look for personal information.
# A few samples can't show every way an edit can break the search. So each run also tries it on many texts put together from
# parts, and searches what it reads, shows, and packs once more in another way: see second.py.
SAMPLE_ITEMS = (("zq+sample(one)", "ZQ+Sample_ - (One)"), ("zqv.two", "zqv\n        two"), ("zv+x", "ZV+X"),   # the second of six letters, the fewest that are found with other separators too
                ("zqsampl\u00e9three", "zqsample\u0301three"), ("zqsample\u0301four", "zqsampl\u00c9four"), ("zq\u00e9v", "ZQE\u0301V"), ("zqe\u0301w", "zq\u00e9w"),
                ("zqsamplefive", "ＺＱ－ｓａｍｐｌｅ。Ｆｉｖｅ"), ("ｚｑｓａｍｐｌｅ－ｓｉｘ", "zqsamplesix"), ("zxv", "ＺＸＶ"), ("ｚｘｗ", "zxw"),
                ("zqsampl\u00e9seven", "ｚｑｓａｍｐｌＥ\u0301ｓｅｖｅｎ"), ("ｚｑｓａｍｐｌｅ\u0308ｅｉｇｈｔ", "zqsampl\u00ebeight"), ("zq\u00e9k", "ｚｑｅ\u0301ｋ"), ("ｚｑｅ\u0301ｊ", "ZQ\u00c9J"),
                ("zq.sample nine", "ｚｑｓａｍｐｌｅ\nｎｉｎｅ"), ("zq.sampl\u00e9 ten", "zqsample\u0301\nten"), ("xj", "XJ"), ("vj", "ＶＪ"), ("ｋｘ", "kx"),
                ("zqsampleeleven", "zqsample\neleven"), ("zqgro\u00dfman", "ZQGROSSMAN"), ("zqgrossmen", "zqgro\u00dfmen"))   # nothing between its letters as given; a capital of two letters, there and here
SAMPLE_LINES = (("zqword", "ZQWord"), ("re:zqv[0-9]", "zqv7"), ("ｒｅ：zqn[0-9]", "zqn7"),   # lines of a word list
                ("re:^zqs[0-9]", "zqs7"), ("re:^zqb[0-9]", "ｚｑｂ７"), ("re:^zqc\u00e9[0-9]", "zqce\u03017"), ("re:^zqd\u00e9[0-9]", "ｚｑｄｅ\u0301７"), ("re:zqe[0-9]$", "zqe7"),
                ("re:zqleft\\s+zqright", "zqleft\nzqright"), ("re:zqup\\s+zqdown", "ｚｑｕｐ\nｚｑｄｏｗｎ"), ("re:zqupp\u00e9\\s+zqdown", "zquppe\u0301\nzqdown"),
                ("zqmark\u00e9one", "zqmarke\u0301one"), ("zqmarke\u0301two", "zqmark\u00c9two"), ("re:zqr\u00e9[0-9]", "zqre\u03017"), ("re:zqqe\u0301[0-9]", "zqq\u00e97"),
                ("zqt\u1ec7", "zqtE\u0323\u0302"), ("zqk\ud55c", "zqk\u1112\u1161\u11ab"),   # two marks; Korean letters joined into one
                ("zqall" + "".join(map(chr, range(0x21, 0x7F))), "zqall" + "".join(map(chr, range(0xFF01, 0xFF5F)))), ("zqgap six.7", "zqgap　six。7"),
                ("ＺＱｗｉｄｅ－４", "zqwide-4"), ("re:zqw[0-9]", "ｚｑｗ５"), ("re:ｚｑｇ[0-9]", "ｚｑｇ6"), ("re:zqh\u00e9[0-9]", "ｚｑｈｅ\u0301７"),
                ("zqmarkt\u00f6hree", "ｚｑｍａｒｋｔＯ\u0308ｈｒｅｅ"), ("ｚｑｍａｒｋｅ\u0301ｆｏｕｒ", "zqmark\u00e9four"),
                ("zqo\u0439", "zqo\u0438\u0306"), ("zqp\u304c", "zqp\u304b\u3099"), ("zqwei\u00df", "ZQWEISS"))   # marks of other scripts; a capital of two letters
N_SAMPLES = 51   # how many there are: one that went missing counts as wrong
N_FAR = 27   # and how many in SAMPLE_FAR below, all the texts together
SAMPLE_SIGNS = (("then ", " too"), ("\t- `", "`"), ("| 表 | ", " |"), ("\U0001F600<!-- ", " -->"), ("“", "”，见说明（下）。"))   # what stands before and after a sample; full-width signs in the last one only
SAMPLE_FAR = ((4800, ("zq+sample(one)", "zqv.two", "zv+x", "xj", "zqsample\u0301four", "ｚｑｓａｍｐｌｅ－ｓｉｘ", "ｚｑｓａｍｐｌｅ\u0308ｅｉｇｈｔ", "zqword", "ｚｑｍａｒｋｅ\u0301ｆｏｕｒ", "re:zqv[0-9]", "re:zqleft\\s+zqright")),   # samples in long texts: how many lines, and which. One text for each look the search takes: at the text as it is;
              (4800, ("zqsamplefive", "zxv", "vj", "zq.sample nine", "zqgap six.7", "re:zqw[0-9]", "re:zqup\\s+zqdown")),   # with its full-width characters plain;
              (4800, ("zqsampl\u00e9three", "zq\u00e9v", "zq.sampl\u00e9 ten", "zqmark\u00e9one", "re:zqr\u00e9[0-9]", "re:zqupp\u00e9\\s+zqdown")),   # with each letter and the marks after it made one;
              (110, ("zqsampl\u00e9seven", "zqmarkt\u00f6hree", "re:zqh\u00e9[0-9]")))   # with both: fewer lines, because that takes long
def sample_wrong():   # the number of the first sample the search gets wrong, or 0; the number after the last when there are not as many as there should be
    pairs, n = SAMPLE_ITEMS + SAMPLE_LINES, len(SAMPLE_LINES)
    items, _ = personal_items("|".join("a=" + x for x, _ in SAMPLE_ITEMS))
    words, _ = word_list("\n# a note, then an empty line\n\n".join(mark + x for mark in ("", "提醒 ") for x, _ in SAMPLE_LINES))
    if len(pairs) != N_SAMPLES or len(items) + len(words) != N_SAMPLES + n: return N_SAMPLES + 1   # some missing, or not read
    if [(r.kind, r.label) for r in items + words] != [("personal", "a")] * len(items) + [("reminder" if i >= n else "word", "word list line %d" % (3 * i + 1)) for i in range(2 * n)]: return N_SAMPLES + 1   # read as something else, or told by another line
    far = [x for _, some in SAMPLE_FAR for x in some]
    if len(far) != N_FAR or not set(far) <= {x for x, _ in pairs}: return N_SAMPLES + 1   # one missing in the long texts, or written another way there
    rules = list(enumerate(items)) + [(len(items) + i % n, r) for i, r in enumerate(words)]   # (which sample, its rule): each line of the word list as a word, and as a reminder
    def wrong(text, want, only=None):   # the number of the first sample not found at each of its places, want: [(sample, start)], or found at another; or 0
        used = [(k, r) for k, r in rules if only is None or k in only]
        want = {(i, a, a + len(pairs[k][1])) for i, (k, _) in enumerate(used) for x, a in want if x == k}
        found = places(text, [r for _, r in used])
        if found == sorted(want): return 0
        return min((used[i][0] for i, _, _ in want.symmetric_difference(found)), default=len(pairs)) + 1   # the last: each at its place, but one of them more than once, or not in order
    alone = [k for k, (x, _) in enumerate(pairs) if x.startswith("re:^") or x.endswith("$")]   # found at the start or at the end of a line only
    for k, (x, s) in enumerate(pairs):
        bad = k not in alone and wrong("用" + s + s + "的", [(k, 1), (k, 1 + len(s))])
        for mark in ("", "\ufeff"): bad = bad or wrong(mark + s + "\nanother line\n" + s, [(k, len(mark)), (k, len(mark + s) + 14)])
        if bad: return bad
    together = [x for x, s in pairs if "\u00df" not in s]   # where a text has a letter of this kind, all of it is searched in one more way, which would make up for a break of the others
    for turns, signs, lines, some in [(3, 5, 0, together)] + [(2, 4, *far) for far in SAMPLE_FAR]:
        text, want = "one word after the other, " * 200 if lines else "", []
        for turn in range(turns):
            if turn: text += "\nanother line, like the one before and the one after" * lines
            for k, (x, s) in sorted(enumerate(pairs), key=lambda p: "\n" in p[1][1]):   # those that go over a line end last: the others all stand on the long line then
                if x not in some: continue
                before, after = SAMPLE_SIGNS[(k + turn) % signs]
                text += "\n" * (turn or not lines) + ("" if x.startswith("re:^") else before); want.append((k, len(text))); text += s + ("" if x.endswith("$") else after)
        bad = wrong(text, want, {k for k, _ in want} if lines else None)
        if bad: return bad
    return 0


def in_name(path, rules):   # what is found in a path: in it as a text, and in each name on the way as a whole
    return sorted({k for k, _, _ in name_places(path, rules)})


HIDDEN = "[private]"
_PATH_NAME = re.compile(r"(?i)([/\\](?:users|home)[/\\]+)[\w.-][^/\\\s]*")


def hide(line, rules):
    """A line as it is printed: what it holds of the personal items and words (reminders apart) is written [private]. Nothing of
    them is left in the files once the run has gone on past its first look (scan.py); this is for a path given on the
    command line, for a category that holds the item itself, and for what the system says. A user name in a path is
    written so too. An item of one or two letters is looked for in paths and the names of files only: elsewhere it would
    take the tool's own words apart."""
    line = str(line); asked = [r for r in rules if r.kind != "reminder" and not r.short]; short = [r for r in rules if r.short]
    found = {(a, b) for _, a, b in places(line, asked) if a < b} if asked else set()
    for m in re.finditer(r"[^\s\"'`:;,()]*(?:[/\\]|\.\w)[^\s\"'`:;,()]*", line) if short else ():
        found |= {(m.start() + a, m.start() + b) for _, a, b in name_places(m[0], short) if a < b}
    for m in re.finditer(r"[^\s\"'`:;,()]+", line) if any(r.pattern_count for r in asked) else ():   # an expression for a whole name
        found |= {(m.start() + a, m.start() + b) for _, a, b in whole_names(m[0], asked)}
    return _PATH_NAME.sub(lambda m: m[1] + HIDDEN, cover(line, found))


def cover(line, spans):   # line with [private] in place of each of these (start, end)
    for a, b in reversed(_joined(spans)): line = line[:a] + HIDDEN + line[b:]
    return line


def _joined(spans):   # places that overlap made one, in order
    out = []
    for a, b in sorted(spans):
        if out and a < out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out


# ---------- what a tool says of an error: the system's words for it, never the error's own text, which can quote a path ----------
WRITE_REASONS = ("the folder it goes in is not there any more",
                 "the way to it changed while the items ran",
                 "a file that is not a rules sheet is there now",
                 "the file was changed by something else while the sheet was being written",
                 "the output folder appeared while the kit was being built")


def _system_words(n):   # what the system calls error number n (os.strerror: a fixed text, never a path), or None
    if n not in errno.errorcode: return None
    try: return os.strerror(n)
    except (ValueError, OverflowError): return None


def io_kind(e): return type(e).__name__ if type(e).__module__ == "builtins" else "OSError"
def io_reason(e): return e.strerror if e.strerror in WRITE_REASONS else _system_words(getattr(e, "errno", None)) or "I/O error"


def failure_kind(t, v):
    """How a run that failed on an error it didn't expect names that error: its class name, and what the system calls it."""
    name = getattr(t, "__name__", None) or "error"
    said = _system_words(getattr(v, "errno", None)) if isinstance(v, OSError) else None
    return "%s: %s" % (name, said) if said else name


WHOLE = True   # the last line: see __init__.py
