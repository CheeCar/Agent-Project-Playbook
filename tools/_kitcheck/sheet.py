"""The rules sheet of check_en.py: the lines with words of confirmation, permission, or prohibition, Chinese and English
side by side, taken from the line pairs of the two sets as they are; with an old release, only what is new since.

Nothing here prints, exits, reads, or writes: text() returns what the tool writes.
"""
import collections, re

RULE = re.compile(r"确认|明说|先问|问所有者|所有者定|同意|点头|允许|放权|不许|不能|不要|不准|禁止|不得|只能|才能|才可以|不用|不碰|不删|不改|不发|不推|一定要|必须")
TITLE = "# Rules sheet:"   # how the first line of a sheet starts; a file that starts otherwise is not written over (files.py)


def lines(t):
    """The lines of a text: a line end at the very end is not a line of its own, so a file that ends without one has
    the same lines (an empty line before it stays a line)."""
    x = t.split("\n")
    return x[:-1] if x[-1] == "" else x


def pairs(zh, en):
    """The line pairs of one file of the old release as a Counter of (zh line, en line), or None when the two don't
    have the same number of lines (then no line can be said to be the other's translation). Whether each ends with a
    line end doesn't matter (lines())."""
    a, b = lines(zh), lines(en)
    return collections.Counter(zip(a, b)) if len(a) == len(b) else None


def text(tz, te, old=None):
    """(the sheet, how many pairs, how many lines without a pair). old: {file: its pairs() in the old release}, when only what is new
    since is asked for: each pair there takes one like it out of the sheet."""
    body = []; npairs = nlone = lone_files = 0

    def section(rel): body.extend(["", "## " + rel, ""])

    def row(i, z, e): body.extend(["- line %d" % i, "  - zh: " + z.strip(), "  - en: " + ("(not paired)" if e is None else e.strip())])

    for rel in sorted(set(tz) | set(te)):
        if rel not in tz:
            section(rel); body.append("Not paired: no Chinese file; its lines can't be picked (the words looked for are Chinese).")
            lone_files += 1
            continue
        zl = tz[rel].split("\n"); el = te[rel].split("\n") if rel in te else None
        if el is not None and len(el) == len(zl):
            left = collections.Counter((old or {}).get(rel, ())); rows = []
            for i, (z, e) in enumerate(zip(zl, el), 1):
                if not RULE.search(z): continue
                if left[z, e] > 0: left[z, e] -= 1
                else: rows.append((i, z, e))
            if rows: section(rel)
            for x in rows: row(*x)
            npairs += len(rows)
            continue
        section(rel); rows = [(i, z) for i, z in enumerate(zl, 1) if RULE.search(z)]
        why = "no English file" if el is None else "the Chinese file has %d lines, the English %d" % (len(zl), len(el))
        body.append("Not paired: %s; its Chinese lines with those words are listed without English." % why)
        if rows: body.append("")
        for i, z in rows: row(i, z, None)
        nlone += len(rows); lone_files += 1

    summary = "%d pairs%s" % (npairs, " (only lines new or changed since the old version given)" if old is not None else "")
    if lone_files:
        summary += ("; not paired: %d lines in %d files whose Chinese and English can't be put side by side line by line "
                    "(one of them missing, or not the same number of lines; see those files below)" % (nlone, lone_files))
    head = [TITLE + " lines with confirmation, permission, or prohibition words, Chinese and English side by side", "",
            "For a person to read before a release: check that each English line says the same as the Chinese one about who may do what, "
            "what needs the owner's confirmation first, and what is not allowed.", "", summary + "."]
    return "\n".join(head + body) + "\n", npairs, nlone


WHOLE = True   # the last line: see __init__.py

