# Build the Word reference file used for export: pandoc's default styles with
# black headings, table borders, a shaded box for text to copy, and a marked quote block.
# Usage (from the top of the repository; needs python-docx), starting from pandoc's own default file:
#   pandoc -o default.docx --print-default-data-file reference.docx
#   python3 -B tools/make_reference.py default.docx tools/reference.docx
import sys, copy
if len(sys.argv) != 3: sys.exit("usage: see the top of this file")
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

src, dst = sys.argv[1], sys.argv[2]
doc = Document(src)
styles = doc.styles.element

def find(style_id):
    for s in styles.findall(qn("w:style")):
        if s.get(qn("w:styleId")) == style_id:
            return s
    return None

def child(parent, tag, first=False):
    el = parent.find(qn(tag))
    if el is None:
        el = OxmlElement(tag)
        if first:
            parent.insert(0, el)
        else:
            parent.append(el)
    return el

def border(tag, sz="4", color="808080", space="0"):
    b = OxmlElement(tag)
    b.set(qn("w:val"), "single"); b.set(qn("w:sz"), sz)
    b.set(qn("w:space"), space); b.set(qn("w:color"), color)
    return b

# 1. headings in plain black
for sid in ["Title", "Heading1", "Heading2", "Heading3", "Heading4", "Heading5"]:
    s = find(sid)
    if s is None: continue
    rpr = child(s, "w:rPr")
    for c in rpr.findall(qn("w:color")): rpr.remove(c)
    col = OxmlElement("w:color"); col.set(qn("w:val"), "000000"); rpr.append(col)

# 2. tables: a line around every cell, header row bold on light gray
t = find("Table")
tblpr = child(t, "w:tblPr")
for old in tblpr.findall(qn("w:tblBorders")): tblpr.remove(old)
tb = OxmlElement("w:tblBorders")
for side in ["top", "left", "bottom", "right", "insideH", "insideV"]:
    tb.append(border("w:" + side))
tblpr.append(tb)
for sp in t.findall(qn("w:tblStylePr")):
    if sp.get(qn("w:type")) == "firstRow":
        rpr = child(sp, "w:rPr", first=True)
        if rpr.find(qn("w:b")) is None: rpr.append(OxmlElement("w:b"))
        tcpr = child(sp, "w:tcPr")
        for old in tcpr.findall(qn("w:shd")): tcpr.remove(old)
        shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), "EDEDED")
        tcpr.append(shd)

# 3. text to copy: gray box with a border
sc = find("SourceCode")
if sc is None:
    sc = OxmlElement("w:style")
    sc.set(qn("w:type"), "paragraph"); sc.set(qn("w:customStyle"), "1"); sc.set(qn("w:styleId"), "SourceCode")
    nm = OxmlElement("w:name"); nm.set(qn("w:val"), "Source Code"); sc.append(nm)
    bo = OxmlElement("w:basedOn"); bo.set(qn("w:val"), "Normal"); sc.append(bo)
    styles.append(sc)
ppr = child(sc, "w:pPr", first=True)
for old in ppr.findall(qn("w:pBdr")) + ppr.findall(qn("w:shd")): ppr.remove(old)
pb = OxmlElement("w:pBdr")
for side in ["top", "left", "bottom", "right"]:
    pb.append(border("w:" + side, space="4"))
ppr.append(pb)
shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), "F5F5F5")
ppr.append(shd)

# 4. quote block: a bar on the left
bt = find("BlockText")
ppr = child(bt, "w:pPr", first=True)
for old in ppr.findall(qn("w:pBdr")): ppr.remove(old)
pb = OxmlElement("w:pBdr"); pb.append(border("w:left", sz="18", color="808080", space="8")); ppr.append(pb)

# 5. no names in the file's own fields
cp = doc.core_properties
cp.author = ""; cp.last_modified_by = ""; cp.title = ""; cp.comments = ""
doc.save(dst)
