# Compare the text of a Markdown file with the Word file made from it.
# Two checks: (1) both turned to plain text by the converter, must be equal;
# (2) text pulled straight out of the Word file's XML, every run of letters from the md must be there in order.
# Usage (from the top of the repository; needs pandoc; first export LC_ALL=C.UTF-8 where the default encoding isn't UTF-8):
#   python3 -B tools/compare_md_docx.py <file.md> <the Word file made from it>
import sys, re, subprocess, zipfile, xml.etree.ElementTree as ET
if len(sys.argv) != 3: sys.exit("usage: see the top of this file")
md, dx = sys.argv[1], sys.argv[2]
def plain(path, fmt):
    out = subprocess.run(["pandoc", path, "-f", fmt, "-t", "plain", "--wrap=none"], capture_output=True, encoding="utf-8", check=True).stdout
    return re.sub(r"[\s\-+|=]+", "", out)   # drop spaces and the lines drawn around tables
a, b = plain(md, "gfm"), plain(dx, "docx")
print("check 1 (both to plain text):", "same" if a == b else "DIFFERENT", len(a), len(b))
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
root = ET.fromstring(zipfile.ZipFile(dx).read("word/document.xml"))
word_text = "".join(t.text or "" for t in root.iter(W + "t"))
keep = lambda s: "".join(ch for ch in s if ch.isalnum())
src = open(md, encoding="utf-8").read()
# Code fence lines are not text in Word (their "text" would match a later word and skip ahead);
# list numbers, also in quoted lines, are Word's own numbering, not text.
lines = [l for l in src.split("\n") if not l.lstrip().startswith("```")]
src_runs = [keep(re.sub(r"^(\s*>?\s*)\d+\. ", r"\1", l)) for l in lines]
wk = keep(word_text); pos = 0; missing = []
for run in src_runs:
    if not run: continue
    i = wk.find(run, pos)
    if i < 0: missing.append(run[:30])
    else: pos = i + len(run)
print("check 2 (straight from the Word file):", "all lines found in order" if not missing else "MISSING %d: %s" % (len(missing), missing[:5]))
sys.exit(0 if (a == b and not missing) else 1)
