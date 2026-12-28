if not __import__("pathlib").Path(__file__).read_bytes().rstrip().endswith(b"sys.exit(main(_cli=True))"): (print("stopped, not checked: incomplete script; copy the whole tools folder again", file=__import__("sys").stderr), __import__("sys").exit(2))   # a copy cut off partway would run part of the file and could end with 0: it is refused before anything else; one bracketed expression, and the file is read with pathlib, which closes it
# Self-check of the kit, English set: compares the English set with the Chinese main copy line by line, and runs
# on the English set the checks of kit/GENERATOR_PROMPT.md Section 6 that a program can do. Run it after
# self_check.py (the Chinese set) and before build_kit.py. It changes no file, except the rules sheet when asked for one.
# Usage (from the top of the repository; first export LC_ALL=C.UTF-8 where the default encoding isn't UTF-8):
#   python3 -B tools/check_en.py src/zh src/en [--words <file>] [--rules-sheet <file> [--old <old src>]] [--no-personal-check]
#     --words  the same optional word list as for self_check.py; keep it outside the repository.
#     --rules-sheet <file>  also write a sheet for people to read before a release: every line with words of confirmation,
#              permission, or prohibition, Chinese and English side by side; on the screen only the count. It writes only
#              that file. That must be a plain file that can be replaced, or a new one (not a folder, a pipe, a socket, a
#              device, or a file with something mounted on it); one with text in it must be an earlier sheet (its first
#              line starts "# Rules sheet:"), so that a file such as MANIFEST.md given by mistake is left as it is; and
#              it must be outside what this run reads: not in the two sets,
#              their shared root for a sibling zh/en pair, the old release root or examples/, and none of the files read (those, the two home pages, the
#              word list, this tool's own files), also under another name (a link, a hard link, a bind mount, capitals
#              on a volume that ignores case). That is looked at before the first item, and again just before the sheet
#              is put in place: where the way to it changed meanwhile, the sheet is not written. The sheet is written
#              into a new file beside it and put in place whole once ready, so one that can't be written leaves an old
#              sheet as it was; a link given stays a link. The new file keeps the old one's mode, owner, and group as
#              far as the system lets (written over by someone else, it becomes theirs), and on Linux its access list
#              and other extended attributes; where the group or the access list can't be kept, only the owner may
#              read and write it. Another name of the old file (a hard link) keeps the old text.
#              With --old <old src> (a folder with zh/ and en/ of the last release), only
#              the lines new or changed since: a pair of lines (the Chinese and the English, as written) that is in a
#              file more often than in the same file of the old release is new. The old release is read before the
#              first item, walked as the sources are; a file of it whose two languages have different numbers of
#              lines stops the run. A file whose two languages have different numbers of lines, or that is in one
#              language only, is listed as not paired, and the sheet says how many lines were not paired. Given
#              without --rules-sheet, --old is not used, and a line says so.
# Use ASCII | and = as personal-item separators. In word lists use LF, CRLF or CR, and at
# most one initial BOM. Spaces around the re: colon, invisible separators and 提醒: stop the run.
# Write re:\x20word for a leading space. Mixed-case or full-width re: variants check both
# the pattern and the legacy literal. Use lowercase ASCII re: for a pattern alone.
# A silent exit is not proof of completion. Verify the final totals or build result, too.
# Personal items (item 4): give them at run time in the environment variable SELF_CHECK_PERSONAL,
# written "category=word|category=word". Without them the run stops before checking anything; so it does when a part
# is written in a way that could never be found: no "=", no category before it or no word after it (a variable left
# empty), a second "=" or a line break in the word (parts joined with something other than "|"), a quote at the start
# or the end of the category or of the word (quotes around the whole value, or around one part), or text that isn't UTF-8.
# Even one- or two-letter ASCII items are looked for, and may match ordinary text.
# Only when the owner has said, for this one run, that they need not be
# checked, add --no-personal-check: that run says in the privacy item that they were not checked; the next run asks
# the owner again.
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
# Size limits apply to the Chinese set only (self_check.py); English sizes are printed as they are.
# Item 13 also reads examples/ (both examples) and README.en.md in the folder two above the English set given
# (the top of the repository, run as above). They are read first. When the folder or one of the three files isn't
# there, or the folder holds no file (a copy of the repository that keeps no example or no home page), the other items
# are still checked, item 13
# says it was not checked, and the run ends with 2 (with 1 when another item has something to fix); a rules sheet asked
# for is still written. One that is there and is a link or can't be read stops the run before any item, also when
# another is missing.
# Output: every "FIX" must be gone before exporting. Each "LOOK" is for somebody to read, a person or an agent: correct the
# text, or, when it may stay, copy the line that the end of the run gives for it into tools/judged.txt and write the reason
# there; it isn't listed again as long as the text stays as it is. Item 4 lists whatever looks suspicious in this way (an
# "@", a path with a user name, a long number): wide patterns, for what nobody registered (_kitcheck/scan.py).
# Exit code: 0 checked, nothing to fix or to judge; 1 something to fix, or listed and not judged yet; 2 not checked. Rather than report 0 for what it couldn't
# check, it stops with 2 and says why: a folder or file that isn't there or can't be read (a folder among the sources
# that can't be listed too), a file that isn't UTF-8, a link (the folder given being one too), a pipe, or anything else
# that isn't a plain file among the sources, a word list given an empty file name, without words, or with a line that isn't a valid regular expression, no personal items, one written wrong,
# a rules sheet that has no file name, isn't a file that can be replaced, is in what this run
# reads, or is a file with text in it that isn't an earlier sheet (see --rules-sheet), or can't be written where it was asked for (looked at before any item; when
# writing fails only at the end, on a full disk or because the way to it changed meanwhile for example, the items
# stand, the totals are printed, an old sheet is kept as it was, and the run ends with 2, or with 1 when an item has
# something to fix), --old without a folder name, with an old release that holds none of the files, or with a file whose
# two languages don't have the same number of lines (looked at before any item), a made-up sample or text that one of the
# two searches gets wrong (all are tried before every run), the two reading what was given differently, a line of tools/judged.txt
# that isn't written as a judgment, a file that was left out or changed while the searches ran, an item that finds nothing to check or to compare
# with (items 2d, 7, 9, 11, 12, and 13: what it looks for may be written another way now), an item that did not run to its
# end or went through nothing at all (told after the last one), or the check itself failing.
# A TERM or HUP signal (its terminal closed) ends the run with 2, an old sheet kept as it was, until the sheet is being
# written; from then on the run finishes. So does output that can no longer be shown (its terminal closed, or what read
# it stopped). Started with HUP ignored (nohup), it goes on when its terminal closes.
# What it can't check: whether an English sentence says the same as the Chinese one. That is for people to read.
# The checks themselves are in _kitcheck/check_en_body.py. This file reads _kitcheck/entry.py from its own folder,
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
    try: return e["dispatch"](__file__, 'check_en_body', argv, _cli)
    except KeyboardInterrupt:
        if not _cli: raise
        sys.stderr.write("stopped: interrupted (Ctrl-C)\n"); return 2
    return 2   # reached only when the exit code got lost above
if __name__ == "__main__":
    sys.exit(main(_cli=True))
