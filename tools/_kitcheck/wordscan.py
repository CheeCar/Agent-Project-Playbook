"""Additional Word views for the build. Raw XML remains an independent input.

Field values and visible paragraph text can span XML entity escapes and
formatting runs. Paragraphs, table cells and hard breaks are boundaries.
The name of a style, a font, or a theme can have such an escape in it too.
Whoever changed a style may have put something of their own in its name: names are always read.
Never concatenate independent fields or cross from a note into the body.
"""
import re
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
NAMES = ("name", "typeface", "author", "initials", "descr", "title")   # attributes that hold a name somebody gave
BREAKS = {W + tag for tag in ("p", "tc", "br", "cr", "tab", "drawing", "object", "fldChar")}


def views(name, data):
    """Yield one decoded property or uninterrupted piece of paragraph at a time."""
    if not name.endswith(".xml"): return
    if not name.startswith(("word/", "docProps/")): return
    root = ET.fromstring(data)
    if name.startswith("docProps/"):
        for e in root.iter():
            if not len(e) and e.text: yield e.text
            for k,v in e.attrib.items():
                if k=="name" and v: yield v
        return
    # iterating in document order keeps adjacent styled runs together. The
    # first paragraph in a new cell or story always begins a fresh sequence.
    buf = []
    for e in root.iter():
        if e.tag in BREAKS:
            if buf: yield "".join(buf)
            buf = []
        elif e.tag in (W+"t",W+"delText",W+"instrText") and e.text:
            buf.append(e.text)
        elif e.tag==W+"noBreakHyphen": buf.append("\u2011")
        elif e.tag==W+"softHyphen": buf.append("\u00ad")
    if buf: yield "".join(buf)
    wide = b"\0" in data   # stored as UTF-16: an expression finds nothing in its bytes
    other = wide or re.search(rb"<[^<>]*&", data)   # some name or value in a tag is not written as it reads
    for e in root.iter():
        for k, v in e.attrib.items():
            named = k.rsplit("}", 1)[-1] in NAMES and e.tag != W + "bookmarkStart" or e.tag in (W + "name", W + "aliases")   # the name of a style stands in the value of a tag of its own; Pandoc makes the name of a bookmark from a heading
            if named or other and (wide or not v.isascii() or any(c in v for c in "&<>\"'")): yield v


WHOLE = True
