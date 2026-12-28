"""Read the file tables shared by self_check and build_kit.

Recognising something that looks like a file row is intentionally looser than
accepting it. Only the original, untrimmed text can supply a field or a path.
"""
import re
from typing import NamedTuple


def name_field(text):
    """The release stem, kept as a slice of the manifest, and its line."""
    match = re.search(r"^Name: `([a-z0-9-]+)`", text, re.M)
    if match:
        return match[1], text.count("\n", 0, match.start()) + 1
    return None, None


def latest_entry(text):
    """Use the first heading only. Never select an older version after a malformed one."""
    head = re.search(r"^##.*$", text, re.M)
    return re.fullmatch(r"## (\d+\.\d+\.\d+) · (\d{4})-(\d\d)-(\d\d)", head[0]) if head else None


def package_name(stem, kind, version):
    return "%s-%s-v%s" % (stem, kind, version)


class Row(NamedTuple):
    line: int
    source: str
    destination: str
    existing: str
    new: str
    word: str

    def record(self):
        """Boolean switches for the build plan. Keep the original path slices."""
        return (self.line, self.source, self.destination,
                self.existing == "yes", self.new == "yes", self.word == "yes")


def word_paths(row):
    """Standalone Word exports follow the source, ZIP members the destination."""
    for lang in ("zh/", "en/"):
        yield "word/" + lang + str(row.source)[:-3] + ".docx"
        if row.existing == "yes" or row.new == "yes":
            yield lang + str(row.destination)[:-3] + ".docx"


class Invalid(ValueError):
    """A controlled reason and line number. Never copy raw file text into the exception."""
    def __init__(self, kind, line=None, path=None):
        self.kind, self.line, self.path = kind, line, path
        super().__init__(("line %d: " % line if line else "") + kind)

    def diagnostic(self):
        n = self.line
        if self.kind == "path":
            return ('line %d of the manifest: %s is not a path inside the sources or the package '
                            '(no "..", no "/" at the start, no empty part)') % (n, self.path)
        if self.kind == "word":
            return ("line %d of the manifest asks for a Word file (the last cell is yes), "
                            "but the file or its place in the package does not end in .md") % n
        how = ('A row has five cells: the file in backticks; "the same path", or a path in backticks (a remark may follow it); '
            'then yes or no three times, in small letters. One space on each side of every "|" and no other spaces around it '
            '(a table lined up in columns can\'t be read), nothing before the first "|" and nothing after the last, not even a space')
        if self.kind == "prefix":
            return ('line %d of the manifest is written like a row of the table of files but doesn\'t start with "|" '
                            '(a quote mark, a bullet, or a character that can\'t be seen before it? Full-width bars?). %s') % (n, how)
        return ("line %d of the manifest is in the table of files but can't be read as a row "
                        "(the heading is known by the line of hyphens under it). %s") % (n, how)


_ROW = re.compile(r"^\| `([^`]+)` \| (.+?) \| (yes|no) \| (yes|no) \| (yes|no) \|$")
_DEST = re.compile(r"`([^`]+)`")
_DRAWN = re.compile(r"\s*\|[\s:|-]*\|\s*|\s*\|[\s:|]*-[\s:|-]*")
# A data cell beginning with a marked path, even if the bar before the
# destination is missing, cannot be excused as the heading above a rule.
_PATH_FIRST = re.compile(r"\s*\|\s*`[^`]+`\s*(?:\||`)")
_PREFIX = re.compile(r"^(?:[>+*-]|\d+[.)])\s*")
_BARS = re.compile(r"\\.|[|｜]")


def _cells(line):
    """Count structural separators for recognition only.

    Skip an escaped character as a pair. This also handles a doubled backslash
    before a real separator. Discard at most one outside bar per side so an
    empty first or last cell stays visible.
    """
    text = str(line).strip()
    cells, start = [], 0
    for m in _BARS.finditer(text):
        if m.group() in ("|", "｜"):
            cells.append(text[start:m.start()].strip().lower())
            start = m.end()
    cells.append(text[start:].strip().lower())
    if cells and not cells[-1]:
        cells.pop()
    if cells and (not cells[0] or _PREFIX.fullmatch(cells[0])):
        cells.pop(0)
    return cells


def _candidate(line):
    cells = _cells(line)
    if len(cells) < 4 or not all(c in ("yes", "no") for c in cells[-3:]):
        return False
    # A damaged first row may have two paths in a single cell. A different
    # four-column table with an escaped bar in its first cell is ordinary text.
    if len(cells) == 4:
        return bool(re.match(r"`[^`]+`\s*`[^`]+`", cells[0]))
    return len(cells) == 5 or any("`" in c for c in cells[:-3])


def _match(line):
    m = _ROW.fullmatch(line)
    if m is None:
        return None
    dest = m.group(2)
    if dest != "the same path" and not _DEST.match(dest):
        return None
    # A literal bar is allowed in a remark only when escaped. A full-width
    # character inside a remark is text, not a table separator.
    if any(t.group() == "|" for t in _BARS.finditer(dest)):
        return None
    return m


def _row(number, match):
    source, place, existing, new, word = (match[i] for i in range(1, 6))
    dest = source if place == "the same path" else _DEST.match(place)[1]
    for path in (source, dest):
        if "\\" in path or ":" in path or any(c in ("", ".", "..") for c in path.split("/")):
            raise Invalid("path", number, path)
    if word == "yes" and not (source.endswith(".md") and dest.endswith(".md")):
        raise Invalid("word", number)
    return Row(number, source, dest, existing, new, word)


def parse(text):
    """Return each occurrence in order, with its original line and field positions.

    A file table can be split by comments or blank lines. Inspect every block
    independently, then require every data line in a recognised block to pass.
    A row outside a block with a quote or other prefix is diagnosed in place.
    """
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        start = i
        while i < len(lines) and lines[i].lstrip().startswith("|"):
            i += 1
        if start == i:
            if _candidate(lines[i]):
                raise Invalid("prefix", i + 1)
            i += 1
            continue
        block = range(start, i)
        if not any(_match(lines[j]) or _candidate(lines[j]) for j in block):
            continue
        for j in block:
            line = lines[j]
            match = _match(line)
            if match:
                out.append(_row(j + 1, match))
            elif _DRAWN.fullmatch(line):
                continue
            elif (j == start and j + 1 < i and "-" in lines[j + 1] and _DRAWN.fullmatch(lines[j + 1])
                  and not _candidate(line) and not _PATH_FIRST.match(line)):
                continue
            else:
                raise Invalid("row", j + 1)
    return out


def sample_rows(path, which):
    """Test entry. Preserve each caller's newline policy, including bare CR."""
    if which not in ("self_check", "build_kit"):
        raise ValueError("unknown manifest reader")
    try:
        with open(path, encoding="utf-8", newline=None if which == "self_check" else "") as f:
            text = f.read()
    except UnicodeDecodeError:
        raise Invalid("encoding") from None
    if which == "build_kit":
        text = text.replace("\r\n", "\n")
    return [row.record() for row in parse(text)]


WHOLE = True
