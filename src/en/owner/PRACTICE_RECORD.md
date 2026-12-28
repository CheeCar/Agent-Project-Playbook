# PRACTICE_RECORD.md · Practice record

This file holds: whether each practice in the kit has been done in this project. It is for the owner to read and confirm; it is not a rule, and doesn't need to be read day to day.

When to read: when the owner wants to know which practices have been done; when an agent uses a practice for real for the first time (when writing a plan, look up only the rows this work will use, not the whole file).

## 0. Read these three things first

1. The "Status" column records whether this project itself has done each practice; the agent fills it in from what the project has done.
2. The column is empty when the kit goes out; empty means this project hasn't done it yet.
3. This project was set up from version `<kit version>` of the kit (fill in at kickoff from the top entry of `kit/CHANGELOG.md`); the practices in the table are that version's.

The "Status" column has three values: **done**, done and it works; **partly**, partly done, or only rehearsed; **not yet**, decided but not done yet. What couldn't be found out at the time is also recorded as "not yet". Those marked "optional" exist only if turned on in the switch table (`dev-docs/MAINTENANCE.md` 1.2). Rows whose "Where" points to Phase 2 or to `HANDOFF` Section 5 are used only when reworking an existing project; a new project doesn't use them. The evidence isn't written here; it stays elsewhere in the project.

Items left empty or marked "not yet" are still followed as the rules say; before the first time for real, the agent tells the owner in one sentence: "this is the first time this one is done for real"; for the kickoff steps, once for all of them; when one reply has several, combine them into one sentence. Being written into the rules doesn't count as done; it counts only once the owner confirms. How to use and update it: `dev-docs/WORKFLOW.md` Section 13.

## 1. Table

| No. | Practice | Where | Status |
|---|---|---|---|
| 1 | Choose how much to create by project: nothing, the minimal set, the full set | `HANDOFF` Section 2 |  |
| 2 | The two must-read files are read at the start of every task, the others only when needed; pointer files for tools point only to `AGENTS.md`; each kind of thing has a fixed place | `AGENTS.md` Sections 3 and 8; `HANDOFF` Section 4 |  |
| 3 | Rules and notes stay outside the source folder and out of the repository; the source folder holds only files that will be released; decided at kickoff | `AGENTS.md` 6.2; Phase 0 Section 6 |  |
| 4 | Write each thing in one place only; write only how things are done now; delete what is finished in the same round; before changing a practice, look for the old wording and change it all in the same round | `AGENTS.md` Section 4 |  |
| 5 | Think of all the keywords when looking for the old wording | `AGENTS.md` Section 4; `dev-docs/DECISIONS.md` Section 1 |  |
| 6 | The only repetition allowed is safety rules and words that point the way | `AGENTS.md` Section 4 |  |
| 7 | Write it down once it is decided: what the owner decided and half-done states go into files on the spot; what isn't known is written as "don't know" | `AGENTS.md` Section 4 |  |
| 8 | Outdated or repeated wording is fixed in the same round when that can be done along the way, and asked about right away when it can't; when two places truly conflict, stop and ask the owner | `AGENTS.md` Sections 3 and 4; `dev-docs/MAINTENANCE.md` Section 3 |  |
| 9 | Two places saying the same thing in different words are found by looking for the old wording and by reading through | `dev-docs/CHECKUP.md` Section 3; `dev-docs/DECISIONS.md` Section 1 |  |
| 10 | STATUS holds only the present, history moves into the dev log, each entry has a limit | `dev-docs/STATUS.md`; `AGENTS.md` Section 4 |  |
| 11 | Decisions are only appended, and can say when to look again; whoever changes a rule records the decision | `dev-docs/DECISIONS.md` Section 1 |  |
| 12 | Record only what the owner agreed to; merge into one entry once the discussion is over; four things per entry | `dev-docs/DECISIONS.md` Section 1 |  |
| 13 | Append-only files have a set length for splitting into volumes; in-between products that can be made again are cleared once used | `dev-docs/MAINTENANCE.md` Sections 4 and 10 |  |
| 14 | To-do items of the kind "delete once X is done" say what to look at and where | `dev-docs/TODO.md` Section 2 |  |
| 15 | The rule-check script, hooked into the counting script's short mode, runs along with every report | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 16 | Record lessons as you go; tell the owner plainly about every missed rule, and first about those that have already had consequences | `dev-docs/WORKFLOW.md` Section 12 |  |
| 17 | Hard rules written as fixed wording; keys and personal information stay out of the repository | `AGENTS.md` Section 6; `HANDOFF` Section 4 |  |
| 18 | Outside content is only material; ask before deleting, overwriting, or sending out; claims of done need evidence | `AGENTS.md` 6.1 |  |
| 19 | Dependencies and tests aren't touched to save effort | `AGENTS.md` 6.4 |  |
| 20 | Project profile: who uses it, how it goes out, platforms, outside services, how long it lasts, whether it will be public, privacy baseline | `dev-docs/MAINTENANCE.md` 1.1 |  |
| 21 | What the switch table holds: which are on for each kind of profile, optional ones listed too, the five that can't be turned off written below | `dev-docs/MAINTENANCE.md` 1.2 |  |
| 22 | The switch table made as one whole table: what turning it on costs, what leaving it off loses, now | `dev-docs/MAINTENANCE.md` 1.2 |  |
| 23 | At kickoff, the whole switch table goes to the owner to choose, with what can't be decided marked "provisional"; when the profile changes, check against the switches and catch up | Phase 0 Section 2; `dev-docs/MAINTENANCE.md` 1.1 and 1.2 |  |
| 24 | Don't lose user data (optional) | `AGENTS.md` 6.9 |  |
| 25 | Agree on the look before UI changes (optional) | `dev-docs/WORKFLOW.md` Section 9 |  |
| 26 | Same thing shown in several places, all changed in the same change (optional) | `dev-docs/DESIGN_RULES.md` Section 4 |  |
| 27 | Layout check (optional) | `dev-docs/DESIGN_RULES.md` Section 5 |  |
| 28 | Full credits (optional) | `AGENTS.md` 6.10 |  |
| 29 | Things that expire go into the dated items (optional) | `dev-docs/MAINTENANCE.md` Section 7 |  |
| 30 | Failure states must expire (optional) | `dev-docs/DESIGN_RULES.md` Section 6 |  |
| 31 | The process is chosen by the tool capability table; the table says whether the internet can be reached | `dev-docs/MAINTENANCE.md` Section 2 |  |
| 32 | The tool capability table is filled in by the agent itself at kickoff, saying what tasks and the main task correspond to | `dev-docs/MAINTENANCE.md` Section 2 |  |
| 33 | Where the work happens is the owner's choice; before asking, be honest according to the table; it can be changed at any time later | `dev-docs/MAINTENANCE.md` 2.1; Phase 0 Section 1 |  |
| 34 | On the owner's computer, do only what was agreed, in a separate folder | `AGENTS.md` Section 7 |  |
| 35 | Things waiting for the owner to decide are listed in one place only; what was agreed to do later goes onto the to-do list on the spot; once a draft is settled, change its first line | `dev-docs/WORKFLOW.md` Section 11 |  |
| 36 | Documents the owner hands in get a line recorded when they are received; screenshots and videos aren't recorded | `dev-docs/WORKFLOW.md` Section 11 |  |
| 37 | One change: plan first, verification tiers, report, confirmation points | `AGENTS.md` 6.3; `dev-docs/WORKFLOW.md` Sections 3 to 5 |  |
| 38 | The working rules shared by the phase guides are written only in the workflow file | Section 0 of each of Phases 1 to 5; `dev-docs/WORKFLOW.md` Sections 3 and 5 |  |
| 39 | Plans are written for the owner to read; for what will be measured, first write down the passing number; look for what already exists first; when the practice changes, remove the old one in the same round; text for people is first shown to the owner in its exact wording | `dev-docs/WORKFLOW.md` Section 3 |  |
| 40 | No quiet shortcuts; both ways go into the plan | `dev-docs/WORKFLOW.md` Section 3 |  |
| 41 | Reports lead with the conclusion; numbers copied from the script; a fixed line "Checks that caught problems this time" | `dev-docs/WORKFLOW.md` Section 5 |  |
| 42 | Stop at the third time on the same problem | `dev-docs/WORKFLOW.md` Section 6 |  |
| 43 | Review by another agent (optional), with blank-sheet instructions written for it | `dev-docs/TASKS.md` Sections 6 and 7 |  |
| 44 | The details of blank-sheet instructions: what you found yourself isn't given first; four things required in the report; instructions saved as a file | `dev-docs/TASKS.md` Section 7 |  |
| 45 | The command catalog is one table, in one place only; commands only this kind of project has | `dev-docs/WORKFLOW.md` Section 2 |  |
| 46 | A copy of the basic commands at kickoff; words coming up in everyday talk aren't commands | `dev-docs/WORKFLOW.md` Section 2; Phase 0 Section 7 |  |
| 47 | When the owner says "commands" or "permissions", read back from the file; the catalog changes as it is used | `dev-docs/WORKFLOW.md` Section 2 |  |
| 48 | One main task plus several working tasks; the main task doesn't change the source (optional) | `dev-docs/TASKS.md` Section 5 |  |
| 49 | Things about one part are decided in that part; task cards; using the tool's own sub-conversations (optional) | `dev-docs/TASKS.md` Section 5 |  |
| 50 | Two things handed in when done; ask at kickoff whether to split; messages travel through files (optional) | `dev-docs/TASKS.md` Section 5 |  |
| 51 | When a temporary task ends, decide whether its folder is deleted or kept; its record is copied into `temp/` in the archive folder: four lines in the log when that is enough, a separate conversation archive when it isn't | `dev-docs/TASKS.md` 4.2 |  |
| 52 | Write a conversation archive before a task ends; long-running ones also write one at each handoff | `dev-docs/TASKS.md` 4.3 |  |
| 53 | Conversation archives aren't written from impressions; go through the conversation from the start | `dev-docs/TASKS.md` 4.3 |  |
| 54 | Delegation table: ask first (deleting, overwriting, and sending things outside the project need the owner to say so explicitly this time), do then tell, no need to ask first | `dev-docs/MAINTENANCE.md` Section 3 |  |
| 55 | The basics are asked about clearly first: operating the computer remotely, how many tasks at once | `dev-docs/MAINTENANCE.md` Section 3; Phase 0 Section 2 |  |
| 56 | The delegation table goes to the owner to choose at kickoff, together with the rest; what hasn't been asked about counts as not allowed | `dev-docs/MAINTENANCE.md` Section 3; Phase 0 Section 2 |  |
| 57 | Limits in one table, in one place only; when over, ask on the spot with three options | `dev-docs/MAINTENANCE.md` Section 4; `dev-docs/CHECKUP.md` Section 8 |  |
| 58 | When setting limits, list and count everything that will grow | `dev-docs/MAINTENANCE.md` Section 4 |  |
| 59 | The counting script: counts, doesn't read; limits read from the table; a short mode fast enough to run with every report | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 60 | Scripts use only what comes with the language; reports have a fixed "Counts" line; when over, ask in the same message | `dev-docs/MAINTENANCE.md` Section 5; `dev-docs/WORKFLOW.md` Section 5 |  |
| 61 | The "Counts" line is printed by the short mode itself | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 62 | Regular checkups: one short task, one list, five parts; the few things brought along every time; counts saved to compare next time | `dev-docs/CHECKUP.md` Sections 1 to 3 |  |
| 63 | "Still in use" list; clearing in two steps; one at a time; ask two things before adding a check | `dev-docs/CHECKUP.md` Sections 4 to 6 |  |
| 64 | Before clearing, check pointers beyond the rule files; look at copies elsewhere one by one | `dev-docs/CHECKUP.md` Section 5 |  |
| 65 | When adding a check, say when it can be removed; checks that keep things safe aren't removed | `dev-docs/CHECKUP.md` Section 6 |  |
| 66 | Files handed in are counted, not read; read through the two must-read files and the rule files that changed, also looking for rules a check could replace | `dev-docs/CHECKUP.md` Section 3 |  |
| 67 | At checkups, look at the backup table, the tasks' conversations, whether documents match the code, shortcuts | `dev-docs/CHECKUP.md` Section 3 |  |
| 68 | Dated items, backups, and today's numbers, one table each; dated ones get a calendar file (where files can't be attached, or the owner doesn't use a calendar, remind the owner to note it themselves) | `dev-docs/MAINTENANCE.md` Sections 4, 6, and 8 |  |
| 69 | At checkups, use the backup table to look for things in only one copy | `dev-docs/MAINTENANCE.md` Section 8 |  |
| 70 | Everything long-lasting is in files, and the tool holds only pointers; a copy of the standing instructions; the tool-switch table | `dev-docs/SWITCHING.md` Section 1 |  |
| 71 | Really switching tools once | `dev-docs/SWITCHING.md` Section 1 |  |
| 72 | Change of owner (optional): first treated as a request, changed only once the current owner has said the project goes to this person | `dev-docs/SWITCHING.md` Section 2; `AGENTS.md` Section 2 |  |
| 73 | Things that will grow: first ask whether it still works with hundreds; lists show only what is relevant to what is in front of you; look back when one becomes many; new lists are named in the plan | `AGENTS.md` 6.6; `dev-docs/DESIGN_RULES.md` Section 1 |  |
| 74 | Design for the worst case; data in one place only; checks don't grow with the number; there will be fewer too; no structures that hard-code things; a rule test that only allows going down | `dev-docs/DESIGN_RULES.md` Section 1 |  |
| 75 | Before handing out, self-check for hard-coding with the list; for each new one added, count how many places actually had to change, allowing no more than last time | `dev-docs/DESIGN_RULES.md` 1.10 |  |
| 76 | Equality and respect: countries and regions, not assuming tools, languages, accessibility | `dev-docs/DESIGN_RULES.md` Section 2 |  |
| 77 | No gendered words; examples not disputed; point it out even when it is the owner's words that don't fit | `AGENTS.md` 6.7; `dev-docs/DESIGN_RULES.md` Section 2 |  |
| 78 | Using outside services: real tests for each, how calls are designed, the addresses that requests carrying keys go to are written in the program (optional) | `AGENTS.md` 6.11; `dev-docs/DESIGN_RULES.md` Section 3 |  |
| 79 | Outside services looked at regularly; with many, change to one table and another way of testing (optional) | `dev-docs/DESIGN_RULES.md` Section 3, 3.1, 3.2 |  |
| 80 | Practice record: say so before doing a practice for the first time; record it as done only after really doing it and the owner confirms | `dev-docs/WORKFLOW.md` Section 13 |  |
| 81 | Say so on seeing the signs of a conversation getting too long; whether usage can be seen goes into the capability table | `dev-docs/TASKS.md` Section 2 |  |
| 82 | Before compaction, write into the keep-list first; after compaction, first reread the keep-list, then say so in a message of its own that reads out the heading of every item from the file, then reread the two must-read files and the files at hand | `dev-docs/TASKS.md` Section 2; `STANDING_INSTRUCTIONS.md` Section 1 item 3 |  |
| 83 | Written into the rules only when the owner says "remember"; what applies to one task goes into the keep-list | `dev-docs/TASKS.md` Section 3 |  |
| 84 | For something to keep with no "for how long" said, ask in one sentence | `dev-docs/TASKS.md` Section 3 |  |
| 85 | When the owner asks "what do you remember", read back from the file; at handoff, the list is copied into the handoff file | `dev-docs/WORKFLOW.md` Section 2; `dev-docs/TASKS.md` 4.1 |  |
| 86 | New tasks start from files; load check | `dev-docs/TASKS.md` Section 1 |  |
| 87 | Standing instructions: which two files to read first, after compaction, confirmation points, the owner's level and habits | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 88 | Reply habits written in full in the standing instructions: restating first in a separate message, two readings, conclusion first, numbered items explained, short after a long time away | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 89 | Hard-to-change choices explained before first use, decided once the owner chooses; the privacy baseline asked first | `dev-docs/PRIVACY.md` Sections 1 and 2 |  |
| 90 | Explain the five things; before handing out for the first time, look through the whole table of hard-to-change things | `dev-docs/PRIVACY.md` Section 2 |  |
| 91 | Already decided but never explained at the time: explain it once found | `dev-docs/PRIVACY.md` Section 2 |  |
| 92 | Privacy scan: words fetched at scan time; new ways of checking tried first; "clean" only when all are 0; what can become a test becomes a test | `dev-docs/PRIVACY.md` Section 3 |  |
| 93 | Scan words in three kinds, thinking of other spellings; the scan built into the step that produces the output | `dev-docs/PRIVACY.md` Section 3 |  |
| 94 | A real look before handing things out | `dev-docs/PRIVACY.md` Section 4 |  |
| 95 | Kickoff settles only what is hard to change and what is needed on day one; everything else uses the defaults for now | Phase 0 Section 0 |  |
| 96 | Kickoff: first ask which tier, create this task's keep-list right after the files are copied, fill in the tool capability table, ask where the work happens | Phase 0 Section 1 |  |
| 97 | Kickoff: project profile, with the privacy baseline asked first; switches and delegation go to the owner to choose at once | Phase 0 Section 2 |  |
| 98 | Kickoff: what the first version does, what counts as done, what it doesn't do | Phase 0 Section 3 |  |
| 99 | Kickoff: options and a suggestion for choosing the technology | Phase 0 Section 4 |  |
| 100 | Kickoff: the most basic verification, how to roll back on errors | Phase 0 Section 5 |  |
| 101 | Kickoff: tests and trials don't touch the owner's real data, guaranteed by keeping them apart | Phase 0 Section 5 |  |
| 102 | Kickoff: commit from the first day; one repository or two; the version mapping table; the list of what a release removes | Phase 0 Section 6; `dev-docs/MAINTENANCE.md` Section 9 |  |
| 103 | Kickoff: create the files by tier from the template | Phase 0 Section 7 |  |
| 104 | Kickoff: load check | Phase 0 Section 8 |  |
| 105 | Kickoff: stop and wait for confirmation, no code | Phase 0 Section 9 |  |
| 106 | First review | `dev-docs/WORKFLOW.md` Section 10 |  |
| 107 | After the review, rule changes go the usual way | `dev-docs/WORKFLOW.md` Sections 10 and 12; `dev-docs/CHECKUP.md` Section 7; `dev-docs/MAINTENANCE.md` Section 4 |  |
| 108 | Reworking an existing project: first read through, read-only, say what you understand, no moving, no deleting | `HANDOFF` Section 5 |  |
| 109 | Reworking an existing project: list the "keep, merge, turn into a pointer" table, touch nothing until it is confirmed | `HANDOFF` Section 5 |  |
| 110 | Audit: two ways to use it; ask first every time; check how outside services are called; ask someone outside to check | Phase 1 Sections 1, 3, and 5 |  |
| 111 | The audit checklist has three layers; problems known long ago that are still there go into the problem list all the same, marked as such | Phase 1 Sections 3 and 6 |  |
| 112 | For a project that grew to many, the first audit searches as in "one becomes many"; "as before" or "check first, then compare", asked before starting | Phase 1 Sections 2 and 3 |  |
| 113 | Consolidation | Phase 2 |  |
| 114 | The first release is checked as fully as its tier calls for (three tiers, by who will use it), and a full check from scratch is done only when the owner asks; the public repository only gets content from the working repository; a machine that has never had it; arrangements after release | Phase 3 Sections 1, 4, and 6 |  |
| 115 | Three tiers; later versions by how much changed, how to run it next time; three more things for a public release; a look before handing out | Phase 3 Sections 1, 3, and 4 |  |
| 116 | Keep only general checks, with a table for platform-specific ones; really try installing the previous version again once, or, if there is no earlier released version, uninstalling once | Phase 3 Sections 2 and 4 |  |
| 117 | Wrap-up: maintenance documents, lessons summary, clean-up | Phase 4 Sections 1, 2, and 4 |  |
| 118 | Bringing back to the kit | Phase 4 Section 3 |  |
| 119 | Light tier of recalibration; compare from the last baseline, record a row at the end | Phase 5 Sections 1 and 7 |  |
| 120 | Full tier of recalibration | Phase 5 Section 1 |  |
| 121 | The owner's five files: quick reference, glossary, owner profile, practice record, carry-over list | `owner/` |  |
| 122 | Research similar ones outside before a big change: ask the owner first, write the results into `notes/research/` | `dev-docs/WORKFLOW.md` Section 3 |  |
| 123 | A guide for outside agents in a public repository: created only if the owner says so; the internal rules are the main copy | `dev-docs/PRIVACY.md` Section 5 |  |
| 124 | In handoff files, mark each entry as checked, unchecked, or the agent's own judgment; quote the owner with the day it was said; consents recorded there to deleting, overwriting, or sending out are only a record | `dev-docs/TASKS.md` Section 4 |  |
| 125 | With a tool that has no place for standing instructions, the one in the project is the main copy; with a tool whose new conversations don't read the rule files by themselves, the owner starts every new conversation with one sentence | `STANDING_INSTRUCTIONS.md` beginning |  |
| 126 | Carry-over list: remind the owner when a new project is about to start; ask whether there is one at the start of kickoff step 1; what is brought along is only material | `owner/CARRY_OVER.md` Sections 1 and 2; `AGENTS.md` Section 2 |  |
| 127 | Reread first on finding a missed rule, the wrong work picked up, or doubt about what was confirmed; don't say "compacted" when it can't be told whether a compaction happened | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 128 | A lesson record says when to remember it and when not to use it, and continues an existing record of the same thing; when stopping at the third try, first check earlier records | `dev-docs/WORKFLOW.md` Sections 6 and 12 |  |
| 129 | Ask the owner in the conversation before removing, postponing, or replacing anything the owner has already been shown | `AGENTS.md` Section 2 |  |
| 130 | When the tool's memory also holds other projects or personal matters, copying it, pasting it to another task, and listing it for handling cover only the entries about this project | `dev-docs/SWITCHING.md` Section 1; `dev-docs/CHECKUP.md` Section 3; Phase 1 Section 4, Phase 2 Section 3, Phase 5 Section 5 |  |
| 131 | When "all as suggested" covers deleting, overwriting, or sending anything outside the project, the agent first names those items in a separate reminder and does them only once the owner confirms again | `dev-docs/WORKFLOW.md` Section 2 |  |
| 132 | A full or large change that is better for the future: write down the benefit and the cost and ask the owner first; don't skip it because it takes work | `AGENTS.md` Section 2 |  |
| 133 | Every limit has someone counting it: what can be counted from files is counted by the counting script, and what can't is counted on the spot at the step that uses it; a limit nobody counts isn't written | `dev-docs/MAINTENANCE.md` Section 4 |  |
| 134 | What backs each rule (a test, a script, or judgment) is kept in one table, changed in the same change when a check is added or removed | `dev-docs/CHECKUP.md` Section 6 |  |
| 135 | Each code file starts by saying what it does (files that can't hold comments don't need one); the structure description holds only what the code can't show, not the code file by file | `dev-docs/ARCHITECTURE.md` Section 1 |  |
| 136 | A recalibration can add a text audit and a comparison experiment; ask the owner first and say what it will cost | Phase 5 Section 1 |  |
| 137 | Change at once what the owner has decided to change; ask the owner before leaving it for later | `dev-docs/WORKFLOW.md` Section 11 |  |
| 138 | After adding a check, try it on the error it should catch; its message says how to fix it | `dev-docs/CHECKUP.md` Section 6 |  |
| 139 | The rule-check script reports how many files and places it checked; a file on the list that it can't find or read counts as not checked: it stops and says so, never reporting 0 | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 140 | For a new test, check two things: it fails when the behavior breaks, and still passes when only names change | `dev-docs/ARCHITECTURE.md` Section 4 |  |
| 141 | A lesson says what it relies on from now on; when the same thing is missed again, move it up a level | `dev-docs/WORKFLOW.md` Section 12 |  |
| 142 | The tool capability table says what enforces read-only, filled in from the documentation without trying to write | `dev-docs/MAINTENANCE.md` Section 2 |  |
| 143 | After a review, check whether the reviewer changed files, and if so tell the owner first (optional) | `dev-docs/TASKS.md` Section 6 |  |
| 144 | At kickoff, start each step by telling the owner which step it is and what it settles; until what is hard to change later, or involves money or privacy, is answered, stop at the step that asks it; move on only when its writing is done | Phase 0 Section 0 |  |
| 145 | Choosing technology: each option says what the owner will have to look after; the simplest comes first | Phase 0 Section 4 |  |
| 146 | Before using someone else's thing, check where it comes from, whether someone looks after it, and how widely it is used; check its name letter by letter | `dev-docs/ARCHITECTURE.md` Section 3 |  |
| 147 | When the owner can't say clearly what a step should do, or wants to be asked more, first do a round of follow-up questions; the owner says how deep, shallow by default | `dev-docs/TODO.md` Section 1; Phase 0 Section 3 |  |
| 148 | The programming level is asked by experience and written as one sentence from the answers; the owner isn't graded | `owner/OWNER_PROFILE.md` Section 1 |  |
| 149 | Which model for which kind of work is filled in by the owner; a proposal for a new task carries a suggestion from it | `owner/OWNER_PROFILE.md` Section 1; `dev-docs/TASKS.md` Section 1 |  |
| 150 | The limit of the two must-read files is set by measuring once they are built, not copied from a ready-made number; raising it requires asking the owner separately, and only as far as needed; at checkups it only goes down | `dev-docs/CHECKUP.md` Section 8 |  |
| 151 | What should be done but is about to be skipped or cut down isn't decided by the agent: it asks right then; the reply lists it right after the conclusion under "⚠️ NOT DONE (YOU DECIDE)", one line per item | `STANDING_INSTRUCTIONS.md` Section 1; `dev-docs/WORKFLOW.md` Section 5 |  |
| 152 | A question the owner hasn't answered is neither a yes nor a no: it is asked once more in the next reply | `STANDING_INSTRUCTIONS.md` Section 1; `notes/PENDING.md` beginning |  |
| 153 | "My understanding:" is sent before reading files, with what isn't checked yet marked "to be checked"; when the owner says to discuss first, stop after it; for a vague request, ask only about what would change how it is done | `STANDING_INSTRUCTIONS.md` Section 1; `HANDOFF` beginning |  |
| 154 | Saying why it is done this way: in "My understanding:"; a proposal for a separate task says why it is needed, how many, and how the work is split | `STANDING_INSTRUCTIONS.md` Section 1; `dev-docs/WORKFLOW.md` Section 3 |  |
| 155 | One table says what each kind of task may read and write; read-only checking doesn't overwrite a report of the same name; a task opened only for questions has no keep-list | `dev-docs/TASKS.md` Sections 1 and 3 |  |
| 156 | How far "start" and "confirm" reach: deleting or sending out that is in the plan is still asked separately when the time comes; confirming doesn't agree to sending out or to starting the next step; a word of praise isn't agreement | `dev-docs/WORKFLOW.md` Sections 2 and 5 |  |
| 157 | The minimal set pastes items 1, 2, 3, 5, and 6 of the standing instructions; in an existing project a file with the same name as a template file isn't overwritten, and the template's version is first created elsewhere | `HANDOFF` Sections 4 and 5; Phase 2 Section 0 |  |
| 158 | What the agent itself has worked out and will need later is saved as soon as it is worked out; before a long stretch of work, save first | `dev-docs/TASKS.md` Section 2 |  |
| 159 | At kickoff step 1, the owner is asked whether to keep a copy of the kit package, as it is, in the project's `playbook/`, to be used for later phase guides and for filling in the full set; it isn't put in before the owner answers | `AGENTS.md` Section 8; `HANDOFF` Sections 1 and 4; Phase 0 Section 1 |  |
| 160 | In an existing project, checksums show that an original with the same name as a template file wasn't touched before merging: recorded when the table is made, computed again before confirming and before merging, all three times with the same algorithm and the same tool | Phase 2 Section 0 |  |
| 161 | The place for the standing instructions is recognized by what it does, not by its name (a memory that holds only this project counts too); once they are in place, a new task is asked one question to check | `STANDING_INSTRUCTIONS.md` beginning; `dev-docs/SWITCHING.md` Section 1 |  |
| 162 | Open tasks learn of a change to the standing instructions: the copy carries a "Last changed" line, a new task compares the two (when it finds a difference at its start, it tells the owner first and doesn't act on the copy by itself), and the task that makes the change tells the tasks still open | `STANDING_INSTRUCTIONS.md` beginning and Section 1 |  |
| 163 | When the owner says "slow" or "stuck", first ask whether the wait really is long or nothing seems to happen, then decide what to measure | `dev-docs/WORKFLOW.md` Section 3 |  |
| 164 | In an existing project, a line above the old-to-new table says how to roll back if something goes wrong, and it is looked at before an original is touched | `HANDOFF` Section 5; Phase 2 Section 0 |  |
| 165 | For the workflow and tasks rule files, "when to read" names the sections | `AGENTS.md` Section 8 |  |
| 166 | A small change may get a short report: four lines as usual, the other lines only when they have something to say | `dev-docs/WORKFLOW.md` Section 5 |  |
| 167 | Checking your own work is written as "self-check"; several reports citing the same evidence count as one, and steps within one conversation don't count as two sides | `dev-docs/WORKFLOW.md` Section 5; `dev-docs/TASKS.md` Section 7 |  |
| 168 | When a new check is said to replace an old one, the new one is tried on good and bad examples before the old one is removed | `dev-docs/CHECKUP.md` Section 2 |  |
| 169 | When what a task did concerns another task, it tells that task once the batch is done and goes over it again before a handoff, in four kinds (optional) | `dev-docs/TASKS.md` Section 5 |  |
| 170 | A check that only asks "have these places been fixed?" is a re-check: it is shown the named old problems, and its results are marked "re-check" and don't count as found independently | `dev-docs/TASKS.md` Section 7 |  |
| 171 | In-between things the agent generated itself in this round go in the place where it works (the system's temporary folder doesn't count) and are deleted by it once used, with a sentence in the report; anything that was there before, or that is elsewhere, still needs asking first; on the owner's computer the agent deletes nothing itself (an agent that normally works on that computer follows the exception in that section), and these go with the other things to clear after use for the owner to clear | `dev-docs/WORKFLOW.md` Section 3 |  |
| 172 | When a suggestion already given to the owner has to change after checking, the agent says plainly which one changed and why | `dev-docs/WORKFLOW.md` Section 5 |  |
| 173 | The scan in packaging and export also stops when it could not be done; things are produced without it only when the owner said so that time, asking again the next time | `dev-docs/PRIVACY.md` Section 3 |  |
| 174 | To say how much faster or smaller, measure before and after under the same conditions; if they differ, report only the numbers | `dev-docs/WORKFLOW.md` Section 3 |  |
| 175 | Only what actually ran counts as verified; when nothing that should have been processed was, it doesn't count | `dev-docs/WORKFLOW.md` Section 4 |  |
| 176 | The comparison experiment has three groups with the same model and settings, and scoring fixed beforehand, blind to the group; overstepping, losing data, a skipped verification, or a false claim fails outright | Phase 5 Section 9 |  |
| 177 | Check once more after setting up: nothing points to a deleted section or to a file that was not copied, and no placeholder or fill-in note was missed; how to pick up, verify, and roll back, and where things waiting for the owner are, can all be found | `HANDOFF` Section 4; Phase 0 Section 8 |  |
| 178 | For operations in the program that can be canceled or retried, tests look at the original file, the name of the output file, and the final state: a canceled or failed operation does not report success; the original file stays unchanged; a late result from an older run does not overwrite a newer one | `dev-docs/ARCHITECTURE.md` Section 4 |  |
| 179 | With the minimal set, the owner is asked before copying how many files of `owner/` to copy: all five, or all but the practice record; the copied files stay as they are, and places in them that point to files only the full set has are not changed | `HANDOFF` Section 4 |  |
| 180 | A batch to archive goes into a folder named with the date, paths unchanged, with a note; mentions in old records and old drafts don't hold it back and aren't changed | `dev-docs/CHECKUP.md` Section 5 |  |
| 181 | Before really deleting, check that each can be got back and write down how, listing separately anything that can't be got back; when asking the owner to say explicitly that something is to be cleared, name each item and its size; afterward, report how many items and bytes | `dev-docs/CHECKUP.md` Section 5 |  |
| 182 | After taking over, move the handoff file into the archive and change what points to it | `dev-docs/TASKS.md` 4.1 |  |
| 183 | When the option the owner picked and what they say right after don't match, follow what they say | `dev-docs/WORKFLOW.md` Section 2 |  |
| 184 | What is known about the owner, and requests to keep things short, govern only how things are said, not whether; the six kinds are always said, and what doesn't fit goes into a file | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 185 | In a project where the line at the top of `notes/BRING_BACK.md` says "ask", ask the owner, when a rule changes, whether to bring it back to the kit, and record "bring back" and "not for now" separately; where it says "don't ask", don't ask | `dev-docs/WORKFLOW.md` Section 12; `notes/BRING_BACK.md` |  |
| 186 | Point to an unnumbered item or paragraph by its first few words, not by its position | `AGENTS.md` Section 4 |  |
| 187 | Check scripts have three kinds of result; when not checked, stop and say so, never 0 | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 188 | After compaction, tell the owner how much context was in use before and after, and the figure from after the previous compaction if there was one; where to find these figures goes into the tool capability table | `STANDING_INSTRUCTIONS.md` Section 1; `dev-docs/MAINTENANCE.md` Section 2 |  |
| 189 | If the tool saves files sent into a conversation into the project's folder by itself, that copy stays out of the repository, and after kickoff is confirmed the owner is asked whether to delete it together with the carry-over list | `owner/CARRY_OVER.md` Sections 1 and 2 |  |
| 190 | The carry-over list names what the tool's account settings bring over by themselves, only which ones | `owner/CARRY_OVER.md` Sections 1 and 3 |  |
| 191 | If the tool doesn't show the owner what is written before acting, "My understanding:" is sent some other way the owner can see | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 192 | Ask the owner what language and spelling text in the repository uses, and write it into the owner profile and the standing instructions | `STANDING_INSTRUCTIONS.md` Section 1; `owner/OWNER_PROFILE.md` Section 1 |  |
| 193 | Besides personal information, a few things also stay out of the repository by default (who asked, numbers and links, tool names, sign-off lines the tool adds); what the owner says is fine goes into the project profile | `dev-docs/PRIVACY.md` Section 1 |  |
| 194 | What the tool does by itself that the owner may not want is asked about one by one each time that row of the tool capability table is filled in (at kickoff, and when the table is filled in again after switching tools); what the owner doesn't want goes into the owner profile, and the owner is asked to add it to the standing instructions | `dev-docs/MAINTENANCE.md` Section 2; `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 195 | A one-off small script that changes the user's own files first keeps a copy that can be restored, and stops if that can't be done | `HANDOFF` Section 2 |  |
| 196 | Final verification, wrap-up, and recalibration with the minimal set: files the project doesn't have are read from the kit package; the first line of the recalibration record goes at the end of `AGENTS.md` Section 5, and each later baseline is written in its place, replacing the old line | Phase 3 Section 0; Phase 4 Section 0; Phase 5 Section 0 |  |
| 197 | Before writing or greatly changing a check, agree on "what counts as enough"; a review reports what falls short of it separately from the rest | `dev-docs/CHECKUP.md` Section 6 |  |
| 198 | A recalibration can also add a review against an external guide, raised when the tool or model in use has a new official guide or a new major version; ask the owner first, and it only reviews and changes nothing | Phase 5 Section 1 |  |
| 199 | After compaction or a break, before going on with the work and without waiting for the owner to write, the task first rereads its keep-list, then tells the owner in a message of its own; it is sent even when other text says to carry straight on; the suggestion comes with its reason | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 200 | Where the tool also carries the owner's global preferences, both are followed; they don't override what the standing instructions require to be said or asked, or the confirmation points; when they can't both be followed, stop and ask the owner | `STANDING_INSTRUCTIONS.md` Section 1; `dev-docs/MAINTENANCE.md` Section 2 |  |
| 201 | When the same tool gains or loses a capability, whoever runs into the change first updates that capability's row in the tool capability table | `dev-docs/MAINTENANCE.md` Section 2 |  |
| 202 | When a load check finds a rule a new task would break before reading it: one already needed for the first "My understanding:" can only go into the standing instructions | `dev-docs/TASKS.md` Section 1 |  |
| 203 | Where the tool has deny rules of its own, a set is kept in the separate folder on the owner's computer (put there by the owner) and blocks the kinds of action that shouldn't happen there; when the tool or the code hosting site blocks something, it isn't worked around with different wording: stop and tell the owner | `AGENTS.md` Section 7; `dev-docs/WORKFLOW.md` Section 3; `dev-docs/CHECKUP.md` Section 6; `dev-docs/MAINTENANCE.md` Section 2 |  |
| 204 | The public repository has its main branch protected on the code hosting site: no force pushes, no deleting the branch, nobody allowed to bypass it, the other options left off; the owner sets it | Phase 0 Section 6; `dev-docs/CHECKUP.md` Section 6 |  |
| 205 | With two repositories, the agent's access normally covers only the working repository; the owner opens the public repository on release day and closes it once the push is done and checked; the access is checked by asking the push endpoint | Phase 0 Section 6; `dev-docs/CHECKUP.md` Section 6 |  |
| 206 | Where the tool carries other messages from this conversation into the one opened on the owner's computer, the instructions sent say which things to do this time | `dev-docs/MAINTENANCE.md` Section 2 |  |
| 207 | With several working tasks, before summarizing, the main task checks that a report saying the work is done has verification results, or "skipped" and the reason; if not, it asks that task to add them first | `dev-docs/TASKS.md` Section 5; `dev-docs/CHECKUP.md` Section 6 |  |
| 208 | Everything a task reads at its start also has a limit (the two must-read files, plus the other sections marked "at the start of a task" in the file index; keep-lists aren't counted), counted by the counting script; the script reads from that table which sections count, and an entry there that it can't match to a file or section counts as one problem | `dev-docs/MAINTENANCE.md` Sections 4 and 5; `dev-docs/CHECKUP.md` Section 8 |  |
| 209 | Where a check is a script, two or three bad examples that must be reported are kept inside it and tried first on every run; if one isn't reported, the script says that it is broken and that the result can't be trusted, and the run counts as not checked | `dev-docs/CHECKUP.md` Section 6 |  |
| 210 | When the counting script is pointed at another folder (for example a copy), it saves nothing, leaves the last saved copy alone, and says that it didn't save | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 211 | A decision is counted before it is appended; if it is too long, it is shortened first or its details are moved into that matter's own file, and if neither works the owner is asked: once recorded, it can't be changed | `dev-docs/DECISIONS.md` Section 1 |  |
| 212 | A load-check task creates no keep-list and writes no files, without asking the owner again; it reports in its replies and puts the four record lines in its closing reply | `dev-docs/TASKS.md` Section 1 |  |
| 213 | A nearly-full warning or a past compaction is not by itself a sign that a handoff is due: without forgetting, repeated questions, or something that can't be recovered from the files after a compaction, the recommendation is to carry on | `dev-docs/TASKS.md` Section 2 |  |
| 214 | The standing instructions name the five always-on rules every task keeps (`AGENTS.md` 6.1), by name only, without copying their text | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 215 | Clock times, byte counts, and item counts written into files are copied from command output or from a record, not estimated | `dev-docs/TASKS.md` Section 2 |  |
| 216 | Before a rule change is shown to the owner, it is made in a copy of the whole set of files and run through the counting script and the rule-check script; if it can't pass, the agent says what is holding it up. Before it is applied, it is redone from the files as they are then and checked again, and the copy that passed is the one applied | `dev-docs/MAINTENANCE.md` Section 5; `dev-docs/DECISIONS.md` Section 1 |  |
| 217 | When the agent has to wait for a review to finish before going on, it tells the owner before starting the review roughly how long it will take, and says so if it won't be able to answer messages while it waits (optional) | `dev-docs/TASKS.md` Section 6 |  |
| 218 | Tests that write files or store settings write them into a temporary folder the test creates for itself, and the test's own code deletes it when the run ends, even if the test fails; before such a test runs for the first time, the files in the places it writes to are counted; then it is run twice in a row, and they are counted again; it passes only if there are no more than before | `dev-docs/DESIGN_RULES.md` 1.5 |  |
| 219 | For work on the owner's computer: things to clear after use go into the folder kept for them inside the separate folder; a count is made before starting and again when done, and anything extra is listed on a fixed line of that round's report (what it is and how big; outside the separate folder too, except the records the tool itself keeps and what was agreed to stay; the line is left out when nothing was left, and says "not counted" when the count couldn't be made), with the commands to clear what is no longer needed, which the owner runs, and how long the rest stays; the list isn't saved up for the checkup; files handed to the owner carry the project's name. The commands count first and go on only if the count matches the list, and move things to the trash (into a "to delete" folder where there is no trash) instead of deleting them outright | `dev-docs/WORKFLOW.md` Sections 3 and 5; `dev-docs/CHECKUP.md` Section 5; `dev-docs/MAINTENANCE.md` Section 10 |  |
| 220 | When a checkup counts the owner's computers, it goes computer by computer: where work has been done since the outside was last counted, what this project left outside the separate folder is counted too, and on the others only the inside; what is found outside is compared with the list: anything missed is added, a row not struck out whose thing is gone is deleted, and a struck-out row whose thing is still there has the strike removed; in the downloads folder, only files that carry the project's name or are on the list count | `dev-docs/CHECKUP.md` Section 3 |  |
| 221 | Each of the owner's computers, and what this project has left on it, is recorded in one list: one row per computer, without its name, with the dates it was last worked on and its outside was last counted; one row for each thing that landed outside the separate folder or is still needed (things agreed to stay too), struck out when cleared and deleted once the next checkup confirms it; when the agent isn't on that computer, the results come from the instructions sent when operating it remotely or from a count-only command the owner runs, and "not counted" is written when either count is missing | `notes/LEFTOVERS.md`; `dev-docs/WORKFLOW.md` Section 3; `dev-docs/CHECKUP.md` Section 3 |  |
| 222 | When recommending something to the owner, first say what the complete version looks like and recommend that, with the quota it takes in one sentence; if there isn't enough quota, schedule it for later instead of narrowing the scope; before narrowing it, say clearly what would be left out and let the owner decide | `AGENTS.md` 6.5 |  |
| 223 | When the same kind of problem keeps coming back in a different form each time and turns up a third time after being patched twice, stop as well: don't keep patching case by case; rethink the approach and talk with the owner first | `dev-docs/WORKFLOW.md` Section 6 |  |
| 224 | When another agent reviews a check, only three kinds of what falls short are fixed right away (what lets personal information out, lets something broken go out, or breaks what worked before), changing and testing only that place; the rest is listed for the owner to decide and waits until next time; once the agreed changes are made, stop: run all the tests once and have one last review | `dev-docs/CHECKUP.md` Section 6 |  |
| 225 | In a keep-list, practices the agent added itself and rules the project already had aren't recorded as set by the owner | `dev-docs/TASKS.md` Section 3 |  |
| 226 | A read-only checking task doesn't run the counting script's full mode on the project, only short mode; for the full counts, it asks the task in charge of `dev-docs/MAINTENANCE.md` to prepare a copy of the project and points the script at that copy | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 227 | The release check verifies that text in the repository is in the agreed language; word lists must not be hidden, and each fixed value in the code whose meaning can't be seen is traced to its use | Phase 3 Section 2 |  |
