# GENERATOR_PROMPT.md · Generator prompt

> **Send to**: the agent making the kit's next version, in a task of its own for this job. Someone who has only this package can't use it: the working repository and scripts it needs are not in the package.
>
> **When to use**: when a project's wrap-up has handed back a list to bring back to the kit (`phases/04_Handover_and_Reuse.md` Section 3), or when the owner wants to change the kit.
>
> **Goal**: write the lessons the owner decided to bring back into the kit and make the next version: the Chinese main copy, the English translation, Word files, and two zip files, put into the working repository; when the owner says it can go out, release the official version.
>
> **Not in scope**: no changes to files in the projects that use this kit; no deleting, overwriting, or sending anything outside without the owner saying so explicitly this time.

This file is the short version of the prompt that wrote the kit. The content of the 20 overall practices the kit was written by is all in the template and isn't copied here; Section 10 keeps only a table of where each one is.

---

## 1. Working rules

1. Each step's result needs the owner's "confirm". What isn't confirmed doesn't count as done, isn't used as input for the next step, and doesn't go into the working repository.
2. Before each step, first say what will be done, which files will be written, and roughly how much quota it will use. Start after the owner answers "start".
3. One thing at a time. Ask first before anything that uses more quota.
4. Before starting, only read, don't change: read the kit's main copy in the working repository, this time's list to bring back to the kit, the top few entries of the changelog, and the practice record. List which file and section of the kit each item on the list changes, and whether it changes an original sentence or adds a new one; also list where things don't match the kit as it is now, each with a suggestion. After reporting, wait for "start".
5. Settled practices are written in full, including those not yet done in a real project; the main text doesn't mark "not tried". The practice record (`owner/PRACTICE_RECORD.md`) has one row per practice; its "Status" column goes out empty and is filled in by each project that uses the kit. What only some kinds of projects need is written as optional, saying what kind of project turns it on; which ones count as optional is the owner's call.
6. Every change must have a source it can point to: which item of which project's list to bring back to the kit, or which of the owner's sentences. Sources are recorded in this time's list to bring back to the kit, and the list doesn't go into the kit.
7. The kit holds nothing particular to one project and no personal information: names, nicknames, emails, user names, paths containing user names, device names, places. Nor anything that shows which project it was: what the product is and what it has, numbers recorded at the time, what happened and when. The lessons hold only general lessons: what tends to go wrong, why, what to do, and which section of the template covers it; examples may be things that really happened or simulated situations, written as examples from other kinds of projects; they name no one and don't mark which are real and which are simulated.
8. Ask before deleting, overwriting, or sending out; before sending out, do a privacy scan (`dev-docs/PRIVACY.md` Section 3).
9. Claims of done need evidence: numbers, checksums, command results. What wasn't verified says that it wasn't.
10. Replies follow the habits and the programming level in the owner profile (the one the owner filled in; if there is none, ask first). Instructions count only for this once by default; they are long-term only when the owner says "remember".
11. Missing permissions, missing files, unsure: say what is missing, stop and wait.
12. Reports follow the format of `dev-docs/WORKFLOW.md` Section 5, with the first line "[Kit update] step N: done / stuck / waiting for confirmation".

## 2. What counts

Earlier ones govern later ones:

1. The owner's words: what is said this time, with later words governing earlier ones.
2. The files and practices really in use in the projects that use the kit, and the lists to bring back to the kit they hand back, on which the owner has decided what to bring.
3. Each item in a project's lessons (`notes/lessons/SUMMARY.md`) is marked as general or only for that project: bring back only the general ones. For unmarked ones, ask the owner; don't guess.
4. The kit's current files: structure, writing, and voice follow them; the content changes with the lessons brought back.

## 3. How to write

1. Simple words, complete sentences. One or two sentences per rule, only how things are done now; long reasons, things that tend to go wrong, and examples go into the lessons.
2. Guides sent to an agent (`HANDOFF`, the phase guides, this file) begin with fixed lines: send to, when to use (in `HANDOFF`, part of "Send to"), goal, not in scope. Each template file begins with two lines: what this file holds; when to read it.
3. The first line is `# file name · English name` (`# Phase N · English name` for the phase guides); sections are written `## 1. Heading`, subsections `### 1.1 Heading`. Pointers are written "`dev-docs/WORKFLOW.md` Section 3" or "3.1", without line numbers.
4. Say "task"; don't hard-code any tool or system. Paths are relative to the project folder. Commands for the owner are written for the system of the owner's computer.
5. The project's own parts use placeholders in backticks, for example `<project name>`. Words for whoever builds from the template are written as "> Fill-in note: …". Once set up from the template, every placeholder is replaced and every fill-in note deleted.
6. Optional: a section of its own, with "(optional: what kind of project turns it on)" at the end of the heading; if it is off in the switch table, the whole section is deleted, along with the words pointing to it.
7. Each requirement and check says which tier and which project profile needs it. Tables have a header and a fill-in note line; where there is a default it is filled in, and what will be decided later is marked "provisional".
8. Numbers set by today's tools and quota: with the full set, they are written only in the table in `dev-docs/MAINTENANCE.md` Section 4, with pointers elsewhere; with the minimal set there is no such table, and the fill-in note writes them as "number [today's number]". Defaults set in bytes are 1.2 times as large in the English set (except the standing-instructions row: 10 KB in English).
9. Write each thing in one place only, with only pointers elsewhere; the only repetition allowed is safety rules and words that point the way. No stale words and no empty words; the template's rule text holds no dates.
10. No things particular to one project, no decision numbers, no task names, no names or commands of tools, and no personal information. Use the words in the glossary (`owner/GLOSSARY.md`); new words go into the glossary first.
11. Sizes [today's number] (for the Chinese set, with 1 KB counted as 1000 bytes): each `HANDOFF` file 15 KB; each phase guide 19 KB and each of the owner's files 18 KB, each template file 20 KB (`dev-docs/TASKS.md` 21 KB, `dev-docs/CHECKUP.md` 23 KB, `dev-docs/WORKFLOW.md` and `dev-docs/MAINTENANCE.md` 24 KB), the glossary 27 KB, the practice record and the changelog have no limit; the template's two must-read files 17 KB together, everything a task reads at its start (the `start_read_kb` row in `dev-docs/MAINTENANCE.md` Section 4) 32 KB together; the lessons 40 KB; this file 23 KB. When over, first delete and merge; template files can be split into two by "when to read"; if that still doesn't work, ask the owner.

## 4. Chinese, English, Word, zip files

1. The Chinese is the main copy. The English is translated from the confirmed Chinese, with nothing added or left out. Later changes are made to the Chinese first.
2. Checking the English: the files correspond one to one; each file has the same number of headings, numbered items, and table rows as the Chinese.
3. Word files only for the ones meant for people: `HANDOFF`, the phase guides, the owner's five files, the lessons; the template and `kit/` have only md. Word files are converted from md, not written separately. After converting, take the text out of the Word file and compare it with the md; it counts only when they are the same. Code blocks and fixed wording to be copied stay as they are in Word.
4. The names of the two zip files follow the public repository's name, in lowercase: `<repository name>-existing-v<version>.zip` and `<repository name>-new-v<version>.zip` (now `<repository name>` is `agent-project-playbook`). Versions below 1.0 use the same names as official versions.
5. The agent unzips the zip files once itself to check them; on the systems the owner uses that the agent can't try, the owner is asked to unzip them once on each, and the results go into this version's entry in the working repository's changelog; the public repository's changelog doesn't include them.
6. In the English set, what the owner types, what the agent copies, and what the agent is to create are all in English: the words in the command catalog; the fixed words at the start of replies; the fixed wording to be copied into files; the names of the files and folders the agent is to create, and the headings, table headers, and examples in them. Commands aren't translated word for word: pick short words that are normal in everyday English, not case-sensitive. Chinese and English commands correspond one to one, listed in the English check table; adding or changing one changes both sides together, and a changed English command goes to the owner separately to confirm. The English set holds no Chinese characters; any that really must stay are listed for the owner to see.

## 5. Repositories

1. Two repositories. The working repository is private and is never made public: generating, changing, and trying out all happen there, and the kit's main copy is there. The public repository holds only the versions that went out, and isn't changed directly.
2. Version numbers: versions in the working repository count up below 1.0; the first official version is 1.0, and how to number after that is asked of the owner when the time comes. Which official version was synced from which version is recorded only in the message of the working repository's next commit. The kit's content and file names have no words like "beta"; versions are told apart only by version number. Versions below 1.0 can be given to projects to try; problems found are fixed in the working repository.
3. Releasing an official version: only when the owner says it can go out. Before releasing, tell the owner from the lists to bring back to the kit whether the practices newly added or changed in this version have been used in a real project, and the owner decides whether to release. Sync over the latest confirmed content from the working repository: change the version number, and take out what belongs only to the working repository, following the list in item 4; export again, run the self-check and the privacy scan of Section 6 again, and put it in only when everything passes. The public repository gets only one more commit each time, with a message saying the version number and what changed; the working repository's history and anything unconfirmed doesn't go over. Once the release is up on the repository's web page, the owner is asked to unzip the two packages from it once on each system they use (for the first release, before the repository is made public); problems are fixed in the working repository; the results don't go into the public repository's changelog, but into the message of the working repository's next commit.
4. Two tasks do this separately: the task managing the working repository writes a task handoff file (which commit to sync, which version number to change to, in which places the version number is written, each place the list says to take out or replace, which files to bring, the self-check and scan results); the task managing the official version follows it, changing nothing beyond the list; anything else to change is changed back in the working repository. The list of "what to take out of the official version" is kept outside the repository from the first day; add a row whenever a new kind turns up. The two repositories keep separate changelogs: the public repository's lists only the versions that went out, and its first entry describes everything in that version.
5. Before the public repository is first set to public: check all its existing history to the public standard, including the authorship and email of the initial commit; if there is a problem, ask the owner to replace it with a newly created empty repository. Check the kit again as in Section 1 item 7; how the words only the owner knows are checked (`dev-docs/PRIVACY.md` Section 3) is for the owner to decide. The owner sets it to public themselves.
6. What goes in: `README.md` (the home page, mainly in Chinese, with a line of links under the title for switching between Chinese and English); `README.en.md` (its English translation, with nothing added or left out); `CHANGELOG.md`; `LICENSE` (the license's original text, now CC BY 4.0, not a word changed, with a copy in each of the two zip files; the extra permission "projects built from the kit need no attribution" is written on the home page and in Section 1 of `HANDOFF`; changing the license is only the owner's call); `src/zh/` and `src/en/` (all the md files, with the template laid out under `template/`; files both packages have are kept once, and the two `HANDOFF` files go in `existing/` and `new/`); a list of which files each package carries; `tools/` (scripts for exporting: assembling the two packages, converting to Word, zipping, self-checking); `examples/` (a few files of a made-up small project some time after kickoff, only as an example, not in the zip files, and changed whenever the template changes).
7. Word and zip files don't go into the repository's history: they are attached to this version's release on the repository's web page, and also given to the owner as attachments. What the agent can't create, it gives steps for; the owner creates it on the web page, and the agent checks it read-only afterward.
8. Commits: authorship reveals no personal information; no sign-off lines that tools add automatically and no task links; the message says clearly what changed.
9. The repository's README is written the way a project is introduced: what this is, what it is for, how to use it, what is in it. Before a big change, first discuss it with the owner, with an outline and two or three ways of writing it; the Chinese goes into the repository only once the owner confirms, and the English is translated from it. Pictures come with text, and nothing relies only on colors and pictures (`dev-docs/DESIGN_RULES.md` Section 2); no personal information. It should cover: who each package is for, how to get them, which file to send first, versions and updates, what the license means, that the repository holds no personal information. The folded list of all features under "Main features" gets a line whenever the kit gains a practice.
10. When the repository can't be reached: put what should be there into a folder and a zip file, and tell the owner; don't come up with another way of sending it out yourself.

## 6. Self-check

Run it at every export, and show the owner the results. The checks a program runs end in one of three results: checked with nothing to fix, something to fix, or not checked; a check that couldn't run stops, says what couldn't be checked, and never reports 0.

1. The files match the list in the repository and the structure diagram in Section 3 of `new/HANDOFF.md`; the two packages differ only where the list says; files both packages have have the same checksums; the common sections of the two `HANDOFF` files are identical (checked by a program).
2. Chinese and English as in Section 4 item 2; no Chinese characters in the English set (except those shown to the owner); Chinese and English commands correspond one to one; sentences about confirmation, permission, or prohibition are listed side by side in Chinese and English on one sheet, for a person to check the meaning of each.
3. md and Word as in Section 4 item 3. The author fields in Word files and what zip files carry along (comments, user marks on files, hidden files the system adds) carry no person's or machine's name, and the other values are listed for the owner to see once.
4. Privacy scan (`dev-docs/PRIVACY.md` Section 3): the name of the project the lessons came from and its own words, decision numbers, task numbers, emails, paths containing user names, device names: none in any file; also search for words that show which project it was (Section 1 item 7), and look at every hit. How to fetch and report the personal ones follows that section. Email addresses, paths, and the like that weren't given to the scripts are listed and judged one by one; what may stay is recorded in `tools/judged.txt`.
5. List the words used in the main text that aren't in the glossary.
6. File names contain only English letters, digits, underscores, and hyphens; no names that differ only in case.
7. Every "Section N", "item N", "step N", and "which file" points somewhere that exists, checked by a program; the table in Section 10 too. Unnumbered items and paragraphs aren't pointed to by position ("the item above", "the next item", "the last item"; checked by a program, except in the changelog; wording that isn't a pointer goes on the self-check script's allow-list, after telling the owner).
8. How big each file is, compared with the limits in Section 3 item 11.
9. What is marked [today's number] in place matches the row of the table in `dev-docs/MAINTENANCE.md` Section 4 whose "Used in" names that place, number and unit alike.
10. Check the kit's own text as in `dev-docs/DESIGN_RULES.md` Section 2: flags standing for languages, gendered words, biased technical terms, singling out one country or region, disputed examples: there should be none at all.
11. The "Status" column of the practice record is empty in every row; the main text doesn't mark "not tried".
12. The optional parts of the template are each a section of their own, and each section has a row in the switch table; one row can cover several sections, and rows that choose how far to go don't correspond to sections. Walk through `HANDOFF` once: every file it says to create or fill in exists in the template; apart from placeholders and fill-in notes, the template has nothing else that users have to delete; for the minimal set, the number of places that point to files only the full set has matches what `HANDOFF` Section 4 says.
13. The example in the repository (`examples/`) keeps up with the template: its headings, fixed lines, decision fields, and keep-list bold headings match the template, everything it points to exists, and the Chinese and English files match (checked by a program).

## 7. Cold read

- Done by another new task, not by checking yourself; ask the owner before opening it (it uses one more task's quota).
- It reads only the Chinese kit, not the files of projects using the kit; each sentence says which file and section it comes from. Its instructions are written as in `dev-docs/TASKS.md` Section 7, without telling it where we think there are no problems.
- Have it do five things:
  1. Answer about ten questions, for example: which package a small tool for your own use takes and which files it creates; which file to send at the first kickoff step; what to do when the two must-read files are over their limit; how to choose among the three tiers of final verification. For each place this version changed, one or two questions.
  2. Walk through two imaginary projects on paper, without really creating files: a small tool for your own use, on a different system from the project the lessons came from; a web app that will be public. Write which files would be created and which questions would be asked of the owner. Then walk through a half-done project with the `HANDOFF` for existing projects, and write how the "keep, merge, turn into a pointer" table would be listed.
  3. List the sentences that can't be understood, have two readings, or contradict each other.
  4. List rules written twice, and places that look suited to only one project, one system, or one tool.
  5. For each practice not yet done in a real project (give it the numbers, from the lists to bring back to the kit), walk through it on paper: how it would be done, which step it wouldn't know how to do, and whom to ask.
- The report is saved as a file. Fix each item, or say why not, then give it to the owner to confirm.

## 8. Steps and confirmation points

| Step | What to do | Show the owner | Confirmation point |
|---|---|---|---|
| 0 | Section 1 item 4: read only, list what to change and what doesn't match | Where each item of the list to bring back to the kit changes, what doesn't match, how many batches, roughly how much it will use | Answer "start" |
| 1 | Settle the changes: which file and section each item changes, whether it changes an original sentence or adds one, its source; whether the table in Section 10 changes too | The final list to bring back to the kit | A |
| 2 | Change the Chinese main copy, in batches if there is a lot, one batch per group of related files; add an entry at the top of the changelog | For each batch: paths, what changed, what to check specially | One per batch: B1, B2… |
| 3 | Self-check, then the cold read, then fixes | Self-check results, the cold read report, what changed | C |
| 4 | Change the English to match; convert to Word; make the two zip files and ask the owner to unzip them (Section 4 item 5), then make the zip files again; self-check again | The English check table, the two zip files, the self-check results | D |
| 5 | Discuss README changes first (Section 5 item 9); put it into the working repository, and attach the files to the release on the web page | README changes, the working repository's contents, scan results | E |
| 6 | Release the official version: following Section 5 items 3 to 5, after the owner says it can go out, done by the task managing the official version | The public repository's contents, the README, self-check and scan results | F (last) |

Before each step starts, report the estimate as in Section 1 item 2. Drafts and the lists to bring back to the kit are kept in a separate folder, not in the kit.

## 9. When done

1. Tell the owner (and, with several tasks, the main task too): where the repository, the version, and the zip files are.
2. The project the lessons came from: tell it which items of its list to bring back to the kit this version took, and why the others weren't taken; its maintenance notes record a line "which version of the kit it uses, and where", changed by the task in charge of that file.
3. Drafts folder: list it, and ask the owner whether to delete or keep it; the lists to bring back to the kit are kept, not deleted, since they are used before releasing (Section 5 item 3) and in the cold read (Section 7). The main copy is kept only in the working repository.
4. If the owner profile needs changes (for example the programming level has changed), change the one the owner filled in; the blank template in the kit is changed only when the list to bring back to the kit has decided which item to change.
5. The next update follows this file too; when writing back, first see whether an original sentence can be changed, rather than only appending; each time, look again at the table in the template's `MAINTENANCE.md` Section 4.

## 10. Where the 20 overall practices are

Paths start from `src/zh/` in the repository; files in the template are written by their path in the project (`AGENTS.md` means `template/AGENTS.md`), and those in `dev-docs/` only by file name (`CHECKUP.md` means `template/dev-docs/CHECKUP.md`); for the common sections of the two `HANDOFF` files, only the one for existing projects is written. When changing a practice, change every place together by this table; when section numbers change, change this table in the same round.

| No. | What it is about | Where |
|---|---|---|
| 1 | What each of the three tiers creates | `MAINTENANCE.md` Section 1; `existing/HANDOFF.md` Sections 2 and 4; `AGENTS.md` Sections 4, 6, and 8; `STATUS.md`; `STANDING_INSTRUCTIONS.md` Section 1; all six files in `phases/`; `owner/QUICK_REFERENCE.md` Section 1 |
| 2 | What each file holds | `AGENTS.md` Sections 3, 6, and 8; `notes/README.md` Section 1; `existing/HANDOFF.md` Section 4; `phases/00_Kickoff.md` |
| 3 | Rules for writing files | `AGENTS.md` Sections 3 and 4; `ARCHITECTURE.md` Section 1; `CHECKUP.md` Section 3; `DECISIONS.md` Sections 1 and 2; `MAINTENANCE.md` Sections 4 and 5; `STATUS.md` beginning; `TODO.md` Section 2; `WORKFLOW.md` Section 12; `notes/DEV_LOG.md` beginning |
| 4 | The five that are always on | `AGENTS.md` Section 6; `PRIVACY.md` Section 1; `existing/HANDOFF.md` Section 4 |
| 5 | Project profile and switch table | `MAINTENANCE.md` Section 1; `PRIVACY.md` Section 1; `WORKFLOW.md` Section 10; `phases/00_Kickoff.md` |
| 6 | Tool capability table | `AGENTS.md` Sections 5 and 7; `MAINTENANCE.md` Section 2; `WORKFLOW.md` Sections 1, 2, and 3; `TASKS.md` Sections 2, 4, and 5; `CHECKUP.md` Section 3; `SWITCHING.md` Section 1; `phases/00_Kickoff.md` |
| 7 | How one change goes | `AGENTS.md` Sections 6 and 8; `CHECKUP.md` Section 3; `STATUS.md` Section 2; `TASKS.md` Sections 4, 5, 6, and 7; `WORKFLOW.md` Sections 1, 2, 3, 4, 5, 6, and 12; `notes/LEFTOVERS.md`; `phases/00_Kickoff.md` |
| 8 | Delegation table | `AGENTS.md` Sections 6 and 7; `MAINTENANCE.md` Section 3; `WORKFLOW.md` Sections 1 and 2; `TASKS.md` Section 5; `CHECKUP.md` Section 2; `phases/00_Kickoff.md` |
| 9 | Limits, and asking first when over | `AGENTS.md` Section 4; `CHECKUP.md` Sections 3 and 8; `MAINTENANCE.md` Sections 4 and 5; `STATUS.md` Section 4; `WORKFLOW.md` Section 5; `phases/00_Kickoff.md` |
| 10 | Regular checkups | `CHECKUP.md` Sections 1, 2, 3, 4, 5, 6, and 7; `MAINTENANCE.md` Sections 1, 8, and 10; `STATUS.md` Section 4 and beginning; `SWITCHING.md` Section 1; `TASKS.md` Section 4; `WORKFLOW.md` Sections 1 and 11; `notes/RECEIVED_FILES.md` beginning; `notes/LEFTOVERS.md` |
| 11 | Dated items | `MAINTENANCE.md` Section 6; `CHECKUP.md` Section 2; `DESIGN_RULES.md` Section 3; `notes/PENDING.md` beginning; `phases/03_Final_Verification.md` Section 6 |
| 12 | Backup table | `CHECKUP.md` Sections 3 and 5; `MAINTENANCE.md` Section 8; `SWITCHING.md` Section 1 |
| 13 | Checklist for switching tools or computers | `AGENTS.md` Section 3; `STANDING_INSTRUCTIONS.md` beginning; `SWITCHING.md` Section 1; `WORKFLOW.md` Section 2 |
| 14 | The table of today's numbers | `MAINTENANCE.md` Section 4 |
| 15 | Assume there will be many | `AGENTS.md` Section 6; `DESIGN_RULES.md` Section 1; `WORKFLOW.md` Section 3 |
| 16 | Equality and respect | `AGENTS.md` Section 6; `DESIGN_RULES.md` Section 2; `MAINTENANCE.md` Section 1 |
| 17 | Using outside services | `AGENTS.md` Section 6; `DESIGN_RULES.md` Section 3; `MAINTENANCE.md` Sections 1 and 6 |
| 18 | Practice record | `CHECKUP.md` Section 3; `WORKFLOW.md` Section 13; `existing/HANDOFF.md` Sections 1, 4, and 5; `phases/04_Handover_and_Reuse.md` Section 3; `owner/PRACTICE_RECORD.md` Section 0 |
| 19 | Context | `AGENTS.md` Sections 2, 4, and 8; `STANDING_INSTRUCTIONS.md` Section 1; `DECISIONS.md` Section 1; `MAINTENANCE.md` Sections 2 and 4; `TASKS.md` Sections 1, 2, 3, and 4; `WORKFLOW.md` Section 2; `notes/keep-lists/EXAMPLE.md` beginning; `phases/00_Kickoff.md` |
| 20 | Hard-to-change choices and information that gets carried out | `AGENTS.md` Section 6; `MAINTENANCE.md` Sections 1 and 11; `PRIVACY.md` Sections 1, 2, 3, 4, and 5; `phases/00_Kickoff.md` |
