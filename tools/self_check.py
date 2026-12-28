if not __import__("pathlib").Path(__file__).read_bytes().rstrip().endswith(b"sys.exit(main(_cli=True))"): (print("stopped, not checked: incomplete script; copy the whole tools folder again", file=__import__("sys").stderr), __import__("sys").exit(2))   # a copy cut off partway would run part of the file and could end with 0: it is refused before anything else; one bracketed expression, and the file is read with pathlib, which closes it
# Self-check of the kit, Chinese set: the checks of kit/GENERATOR_PROMPT.md Section 6 that a program can do.
# Read only: changes no file. Run it before every export; then check_en.py for the English set, then build_kit.py.
# Usage (from the top of the repository; first export LC_ALL=C.UTF-8 where the default encoding isn't UTF-8):
#   python3 -B tools/self_check.py src/zh MANIFEST.md [--words <file>] [--no-personal-check]
#     --words  optional list of words that must not appear (for example the name and words of the project the
#              lessons came from): one per line; "re:" starts a regular expression; lines starting with "#" are
#              skipped; lines starting with "提醒 " are reminders: what they match is listed, to be judged.
#              Keep this file outside the repository. "--words -" reads the list from the standard input.
# Use ASCII | and = as personal-item separators. In word lists use LF, CRLF or CR, and at
# most one initial BOM. Spaces around the re: colon, invisible separators and 提醒: stop the run.
# Write re:\x20word for a leading space. Mixed-case or full-width re: variants check both
# the pattern and the legacy literal. Use lowercase ASCII re: for a pattern alone.
# A silent exit is not proof of completion. Verify the final totals or build result, too.
# Personal items (item 4): give them at run time in the environment variable SELF_CHECK_PERSONAL, written
# "category=word|category=word" (user names, the account email, device names). Without them the run stops before
# checking anything; so it does when a part is written in a way that could never be found: no "=", no category before
# it or no word after it (a variable left empty), a second "=" or a line break in the word (parts joined with
# something other than "|"), a quote at the start or the end of the category or of the word (quotes around the whole
# value, or around one part), or text that isn't UTF-8.
# Even one- or two-letter ASCII items are looked for, and may match ordinary text.
# Only when the owner has said, for
# this one run, that they need not be checked, add --no-personal-check: that run says in item 4 that they were not
# checked; the next run asks the owner again.
# They are never written into any file. They and the words of the word list are looked for before anything else,
# by two searches that are written differently. When either of them finds one, the run tells where it is
# and what it is (a personal item by its category, a word by its line number in the word list), never the word itself;
# it runs no item, and ends with 1. No judgment lets that through.
# A path given on the command line, a category, and what the system says are printed with [private] in place of such a
# word. Reminders are not hidden: the lines they match are listed.
# How a text is matched: personal items over the whole text, the word list on each line and over the whole text (so a
# pattern can reach over a line end). A letter with a mark is found whether it is stored as one character or as the letter
# and the mark (NFC or NFD), in the files and in what is given. One byte order mark at the start of the
# word list is not part of its first line. A word list given an empty file name, or with a line that is not a valid
# regular expression (a repeat count too large too), stops the run at the start, naming the line and the kind of
# error, never the line itself.
# Output: every "FIX" must be gone before exporting. Each "LOOK" is for somebody to read, a person or an agent: correct the
# text, or, when it may stay, copy the line that the end of the run gives for it into tools/judged.txt and write the reason
# there; it isn't listed again as long as the text stays as it is. Item 4 lists whatever looks suspicious in this way (an
# "@", a path with a user name, a long number): wide patterns, for what nobody registered (_kitcheck/scan.py).
# Exit code: 0 checked, nothing to fix or to judge; 1 something to fix, or listed and not judged yet; 2 not checked. Rather than report 0 for what it couldn't
# check, it stops with 2 and says why: a folder or file that isn't there or can't be read (a folder among the sources
# that can't be listed too), a file that isn't UTF-8, a link (the folder given being one too), a pipe, or anything else
# that isn't a plain file among the sources, a word list given an empty file name, without words, or with a line that isn't a valid regular expression, no personal
# items, one written wrong, a line of the manifest's table that can't be read as a row or
# that names a place outside the package, a line written as a row that doesn't start with "|", a made-up sample or text that
# one of the two searches gets wrong (all are tried before every run), the two reading what was given differently, a line of
# tools/judged.txt that isn't written as a judgment, a file that was left out or changed while the searches ran, an item that finds nothing to
# check or to compare with (items 1, 7, 9, 11, 12, and 13: what it looks for may be written another way now), an item
# that did not run to its end or went through nothing at all (told after the last one), the check itself
# failing, or output that can no longer be shown before the totals (its terminal closed, or what read it stopped).
# Items 2 and 3 (Chinese and English; md and Word) are checked by check_en.py and build_kit.py.
# Item 13 also reads examples/ and README.md in the folder two above the Chinese set given (the top of the
# repository, run as above). They are read first. When the folder or one of the two files isn't there, or the folder
# holds no file (a copy of the repository that keeps no example or no home page), the other items are still checked,
# item 13 says it was not
# checked, and the run ends with 2 (with 1 when another item has something to fix). One that is there and is a link
# or can't be read stops the run before any item, also when another is missing.
# What it can't check: two places saying the same thing in different words; whether a sentence reads well.
# The checks themselves are in _kitcheck/self_check_body.py. This file reads _kitcheck/entry.py from its own folder,
# which loads them with the other parts of _kitcheck, from this folder only; it stops with 2 when one is missing,
# cut off, or broken. The code here is kept to a few lines, so that a copy cut off is told (the first line).
import os, sys
def main(argv=None, *, _cli=False):   # run with the arguments after the script name; return 0, 1, or 2
    try: e = {"__name__": "_kitcheck_entry"}; exec(compile(__import__("pathlib").Path(os.path.dirname(os.path.realpath(__file__)), "_kitcheck", "entry.py").read_bytes(), "entry.py", "exec"), e); why = None if e.get("WHOLE") is True and callable(e.get("dispatch")) else "entry.py incomplete"
    except KeyboardInterrupt: sys.stderr.write("stopped, not checked: interrupted (Ctrl-C)\n"); return 2
    except OSError as x: why = "%s in entry.py: %s" % (type(x).__name__, os.strerror(x.errno) if x.errno in __import__("errno").errorcode else "I/O error")
    except BaseException as x: why = "%s in entry.py" % type(x).__name__   # a file broken, or one that can't be read: its kind only
    if why:
        try: sys.stderr.write("stopped, not checked: tools/_kitcheck is missing or incomplete (%s); copy the whole tools folder\n" % why)
        except (OSError, ValueError, AttributeError): pass   # a screen that is closed or gone: the exit code says it all the same
        return 2
    try: return e["dispatch"](__file__, 'self_check_body', argv, _cli)
    except KeyboardInterrupt:
        if not _cli: raise
        sys.stderr.write("stopped: interrupted (Ctrl-C)\n"); return 2
    return 2   # reached only when the exit code got lost above
if __name__ == "__main__":
    sys.exit(main(_cli=True))
