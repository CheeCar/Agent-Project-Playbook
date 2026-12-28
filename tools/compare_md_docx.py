if not __import__("pathlib").Path(__file__).read_bytes().rstrip().endswith(b"sys.exit(main())"): (print("stopped, not compared: incomplete script; copy the whole tools folder again", file=__import__("sys").stderr), __import__("sys").exit(2))   # a copy cut off partway would run part of the file and could end with 0: it is refused before anything else; one bracketed expression, and the file is read with pathlib, which closes it
# Compare the text of a Markdown file with the Word file made from it.
# Three checks:
# (1) the converter reads both and writes each as plain text; the two must be equal. Spaces are left out, and so are
#     the lines the plain text draws around tables; list items are compared without their bullets, and numbered ones
#     with the number written one way on both sides (a bullet, and the mark after a number, are not text in the Word
#     file); of a code block only the place is compared here, its text is left to check 3 (a code block that holds
#     nothing but spaces has no place; code blocks one after another are one place, so a block without a letter or a
#     digit that moves from one such group into the next is not reported). A hyphen, plus, bar or equals sign in the
#     text is compared like any other character, also at the start of a paragraph or of a list item.
# (2) text pulled straight out of the Word file's XML: the letters and digits of every line of the md as written must
#     be there, in order (the lines of a note at the foot: anywhere in the notes of the Word file).
# (3) code: what the md has in backticks and in code blocks, and what the Word file's XML has in the styles the converter
#     gives code, must be the same, piece by piece and character for character, tabs too (line breaks at the end of a
#     code block apart).
# What a difference prints: numbers only (which check, which piece, which character, near which line of the md), never
# the text itself, so that nothing private in a file gets printed in part.
# Read as ordinary Markdown, not reported: a link, written in the line or with its address on a line of its own (the
# address is not text in the Word file), the number of a list item written "1." or "1)" at the start of its line,
# also in a list inside a list, the box of a task item, struck-out text, a character written as an entity ("&amp;"), an emoji written as a
# short code between colons, a note at the foot of the page (looked for in the notes of the Word file), a code block
# in a quote or in a list. A picture is
# left out of checks 1 and 2 (its description is not text in the Word file); when the picture could not be put into the
# Word file, the description stands there as text, and check 1 reports it.
# Not compared by any check: the address of a link, the description of a picture, spaces outside code, and what
# check 1 can't tell from the lines drawn around a table: a row of a table, a paragraph, or a list item that holds
# nothing but the marks - + | = :, and the bars of a paragraph that starts and ends with a bar.
# Reported by check 2 although nothing is wrong: HTML written in the md (a comment, or text inside tags: the converter
# drops them), a block of data between lines of three hyphens at the top of the md, math written between dollar signs,
# the address or the title of a link when it stands on the line after the name it belongs to, the number of a list
# item that stands after a bullet or after another number on the same line ("- 3. text"), and the few emoji short
# codes whose emoji is itself a digit or a letter-like sign (":one:").
# Usage (from the top of the repository; needs pandoc; first export LC_ALL=C.UTF-8 where the default encoding isn't UTF-8):
#   python3 -B tools/compare_md_docx.py <file.md> <the Word file made from it> [--result-json <new file>]
# The optional sidecar is created only after all three checks ran. Its booleans
# give the outcomes in order. A completed comparison may find differences.
# The command requires a new destination for each comparison.
# Exit code: 0 the same; 1 different; 2 not compared, saying why (pandoc missing, a file that can't be read, a md file
# that isn't UTF-8, has no text, or holds a NUL character, a Word file that isn't one or is damaged).
# The comparison itself is in _kitcheck/compare_md_docx_body.py. This file reads _kitcheck/entry.py from its own folder,
# which loads it from this folder only; it stops with 2 when it is missing, cut off, or broken. The code here is kept to
# a few lines, so that a copy cut off is told (the first line).
import os, sys
def main(argv=None):   # compare with the arguments after the script name; return 0, 1, or 2
    try: e = {"__name__": "_kitcheck_entry"}; exec(compile(__import__("pathlib").Path(os.path.dirname(os.path.realpath(__file__)), "_kitcheck", "entry.py").read_bytes(), "entry.py", "exec"), e); why = None if e.get("WHOLE") is True and callable(e.get("dispatch")) else "entry.py incomplete"
    except KeyboardInterrupt: print("not compared: interrupted (Ctrl-C)", file=sys.stderr); return 2
    except OSError as x: why = "%s in entry.py: %s" % (type(x).__name__, os.strerror(x.errno) if x.errno in __import__("errno").errorcode else "I/O error")
    except BaseException as x: why = "%s in entry.py" % type(x).__name__   # a file broken, or one that can't be read: its kind only
    if why:
        try: sys.stderr.write("not compared: tools/_kitcheck is missing or incomplete (%s); copy the whole tools folder\n" % why)
        except (OSError, ValueError, AttributeError): pass   # a screen that is closed or gone: the exit code says it all the same
        return 2
    try: return e["dispatch"](__file__, 'compare_md_docx_body', argv, False)
    except KeyboardInterrupt: print("not compared: interrupted (Ctrl-C)", file=sys.stderr); return 2
    return 2   # reached only when the exit code got lost above
if __name__ == "__main__":
    sys.exit(main())
