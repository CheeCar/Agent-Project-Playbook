if not __import__("pathlib").Path(__file__).read_bytes().rstrip().endswith(b"sys.exit(main(_cli=True))"): (print("stopped: incomplete script; copy the whole tools folder again; nothing written", file=__import__("sys").stderr), __import__("sys").exit(2))   # a copy cut off partway would run part of the file and could end with 0: it is refused before anything else; one bracketed expression, and the file is read with pathlib, which closes it
# Build the two packages of the kit: run the two self-checks (self_check.py and check_en.py, with the same word list and
# personal items; when one of them has something to fix or to judge, nothing is built), copy the md files the manifest lists, make the Word files, add LICENSE,
# zip each package, then open the zip files again and check them, and scan everything for personal information, the
# manifest too (every line of it; what is found there is told with the name MANIFEST.md, and nothing is written).
# It only reads the sources. Everything is made in a private folder first (.kit-building- and a few letters, in the
# nearest folder on the way to the output folder that is there, so on the same disk) and put in place, with one rename,
# only when every check passed, so a failed run leaves nothing there; the private folder is removed even when the run
# stops on an error, on Ctrl-C, or on a TERM or HUP signal (a KILL signal leaves it). A TERM or HUP (its terminal
# closed) ends the run with 2 until the output folder is being put in place; from then on the run finishes. So does
# output that can no longer be shown (its terminal closed, or what read it stopped). Started with HUP ignored (nohup),
# it goes on when its terminal closes. The output folder must not exist yet (a link to
# nowhere counts as there); one that appears while the kit is being built is left as it is, and nothing is put in
# place (exit 2); so it is when the way to it leads into the sources by then, or when the private folder was taken
# away or replaced meanwhile. Folders above it that aren't there yet are made only at that last step, and taken away
# again when it can't be put in place.
# These count as a problem too, and nothing is written: two rows of the manifest that put a file in the same place of a
# package (the second would replace the first unnoticed; places that differ only in the case of their letters are one
# place on many computers); a place that is a file in one row and a folder in another; two folders that differ only in
# the case of their letters; and a package that LICENSE is not put into.
# The manifest's table is found by what it holds (see _kitcheck/manifest.py); another table in that file is left alone.
# Usage (from the top of the repository, after export LC_ALL=C.UTF-8):
#   python3 -B tools/build_kit.py <src> <MANIFEST.md> <LICENSE> <reference.docx> <out> [--words <file>] [--no-personal-check]
#     (the output folder must not be inside <src>; the sources must be plain UTF-8 files, no links)
#     <src>    the folder with zh/ and en/ (src/ in the repository)
#     <out>    a new folder for the two unpacked packages, word/ (each Word file once), and the two zip files
#     --words  optional list of words that must not appear: one per line, "re:" for a regular expression;
#              lines starting with "#" are skipped; lines starting with "提醒 " are reminders: the self-checks
#              list what they match, and the packages aren't searched for them. "--words -" reads the list from the standard input
# Use ASCII | and = as personal-item separators. In word lists use LF, CRLF or CR, and at
# most one initial BOM. Spaces around the re: colon, invisible separators and 提醒: stop the run.
# Write re:\x20word for a leading space. Mixed-case or full-width re: variants check both
# the pattern and the legacy literal. Use lowercase ASCII re: for a pattern alone.
# A silent exit is not proof of completion. Verify the final totals or build result, too.
# Personal items to scan for come from the environment variable SELF_CHECK_PERSONAL ("category=word|category=word").
# Without them the run stops before anything is built; so it does when a part is written in a way that could never be
# found: no "=", no category before it or no word after it (a variable left empty), a second "=" or a line break in
# the word (parts joined with something other than "|"), a quote at the start or the end of the category or of the
# word (quotes around the whole value, or around one part), or text that isn't UTF-8. Every word
# given is scanned for, the short ones too. Only when the owner has said, for this one run, that they need not be
# checked, add --no-personal-check: that run builds without that part of the scan and says so at the end; it holds
# for that run only, and the next run asks the owner again.
# They are never written into any file. Neither they nor the words of the word list are printed: the scan of the finished
# packages gives only the category, or the line number in the word list, and counts. A path given on the command line, a
# category, and what pandoc or the system says are printed with [private] in place of such a word. Two searches that are
# written differently go through each text; what one of them finds is enough. Personal items are looked for over the whole
# text, the word list on each line and over the whole text; a letter with a mark is found whether it is stored as one
# character or as the letter and the mark (NFC or NFD), and plain words and personal items are looked for as UTF-16 and
# Latin-1 too. What only looks suspicious was judged in the sources; here it fails the build when it is in a Word file and
# not in the sources. The two lists are read first; one byte order mark at the start
# of the word list is not part of its first line. A word list given an empty file name, or with a line that is not
# a valid regular expression (a repeat count too large too), stops the run before anything is built, naming the
# line and the kind of error, never the line itself.
# Exit code: 0 built, every check passed; 1 problems found (by the self-checks too), nothing written to the output folder; 2 stopped before
# building or checking everything, saying why: a folder or file that isn't there or can't be read (a folder among the
# sources that can't be listed too), a source that isn't UTF-8 text, a link (<src>, zh/ or en/ being one too), a pipe,
# or anything else that isn't a plain file among the sources, an output folder inside the sources (also under another
# name: a link, a bind mount, capitals on a volume that ignores case), one that is there already or can't be made or
# put in place (a "." or ".." below a folder that isn't there yet, a name too long for the disk, a path longer than the
# system takes), a word list given an empty file name, without words, or with a line that isn't a valid regular expression, no personal items or one written wrong, a line of the manifest's table that
# can't be read as a row or that names a place outside the package, a line written as a row that doesn't start with
# "|", a made-up sample, text, or package that one of the two searches gets wrong (all are tried
# before every run), the two reading what was given differently, a self-check that couldn't check everything, pandoc missing, or the build itself failing.
# Line endings: a copy whose files have Windows line endings (CRLF) is read the same; the packages get LF.
# Needs pandoc. Word files, every part inside them, and zip entries get the date of the version (SOURCE_DATE_EPOCH),
# so the same content gives the same bytes when built again. The time in the Word properties is noon (UTC) of that
# day, so most time zones show the same date. Each Word file is marked with its language: the English ones en-US;
# in the Chinese ones the East Asian text is marked zh-CN and the rest stays en-US.
# The checks themselves are in _kitcheck/build_kit_body.py. This file reads _kitcheck/entry.py from its own folder,
# which loads them with the other parts of _kitcheck, from this folder only; it stops with 2 when one is missing,
# cut off, or broken. The code here is kept to a few lines, so that a copy cut off is told (the first line).
import os, sys
def main(argv=None, *, _cli=False):   # run with the arguments after the script name; return 0, 1, or 2
    try: e = {"__name__": "_kitcheck_entry"}; exec(compile(__import__("pathlib").Path(os.path.dirname(os.path.realpath(__file__)), "_kitcheck", "entry.py").read_bytes(), "entry.py", "exec"), e); why = None if e.get("WHOLE") is True and callable(e.get("dispatch")) else "entry.py incomplete"
    except KeyboardInterrupt: sys.stderr.write("stopped: interrupted (Ctrl-C); nothing written to the output folder\n"); return 2
    except OSError as x: why = "%s in entry.py: %s" % (type(x).__name__, os.strerror(x.errno) if x.errno in __import__("errno").errorcode else "I/O error")
    except BaseException as x: why = "%s in entry.py" % type(x).__name__   # a file broken, or one that can't be read: its kind only
    if why:
        try: sys.stderr.write("stopped: tools/_kitcheck is missing or incomplete (%s); copy the whole tools folder. Nothing was built\n" % why)
        except (OSError, ValueError, AttributeError): pass   # a screen that is closed or gone: the exit code says it all the same
        return 2
    try: return e["dispatch"](__file__, 'build_kit_body', argv, _cli)
    except KeyboardInterrupt:
        if not _cli: raise
        sys.stderr.write("stopped: interrupted (Ctrl-C)\n"); return 2
    return 2   # reached only when the exit code got lost above
if __name__ == "__main__":
    sys.exit(main(_cli=True))
