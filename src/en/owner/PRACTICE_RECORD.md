# PRACTICE_RECORD.md · Practice record

This file holds: whether each practice in the kit has been done in this project. It is for the owner to read and confirm; it is not a rule, and doesn't need to be read day to day.

When to read: when the owner wants to know which practices have been done; when an agent uses a practice for real for the first time.

## 0. Read these three things first

1. The "Status" column records whether this project itself has done each practice; the agent fills it in from what this project has done.
2. The column is empty when the kit goes out; empty means this project hasn't done it yet.
3. This project was set up from version `<kit version>` of the kit (fill in at kickoff from the first entry of `kit/CHANGELOG.md`); the practices in the table are that version's.

The "Status" column has three values: **done**, done and it works; **partly**, partly done, or only rehearsed; **not yet**, decided but not done yet. What couldn't be found out at the time is also recorded as "not yet". Those marked "optional" exist only if turned on in the switch table (`dev-docs/MAINTENANCE.md` 1.2). The evidence isn't written here; it stays elsewhere in the project.

Items left empty or marked "not yet" are still followed as the rules say, with nothing left out; before the first time for real, the agent tells the owner in one sentence: "this is the first time this one is done for real"; for the kickoff steps, once for all of them. Being written into the rules doesn't count as done; it counts only once the owner confirms. How to use and update it: `dev-docs/WORKFLOW.md` Section 13.

## 1. Table

| No. | Practice | Where | Status |
|---|---|---|---|
| 1 | Choose how much to create by project: nothing, the minimal set, the full set | `HANDOFF` Section 2 |  |
| 2 | The two must-read files are read at the start of every task, the others only when needed; pointer files for tools point only to `AGENTS.md`; each kind of thing has a fixed place | `AGENTS.md` Sections 3 and 8 |  |
| 3 | Rules and notes are kept apart from code that will later be public, decided at kickoff | `AGENTS.md` 6.2 |  |
| 4 | Write each thing in one place only; write only how things are done now; delete what is finished in the same round; before changing a practice, look for the old wording and change it all in the same round | `AGENTS.md` Section 4 |  |
| 5 | Think of all the keywords when looking for the old wording | `AGENTS.md` Section 4 |  |
| 6 | The only repetition allowed is safety rules and words that point the way | `AGENTS.md` Section 4 |  |
| 7 | Write it down once it is decided: what the owner decided and half-done states go into files on the spot; what isn't known is written as "don't know" | `AGENTS.md` Section 4 |  |
| 8 | Fix what is found in the same round; when two places truly conflict, stop and ask the owner | `AGENTS.md` Section 3 |  |
| 9 | Two places saying the same thing in different words are found by looking for the old wording and by reading through | `dev-docs/CHECKUP.md` Section 3 |  |
| 10 | STATUS holds only the present, history moves into the dev log, each entry has a limit | `dev-docs/STATUS.md` |  |
| 11 | Decisions are only appended, and can say when to look again; whoever changes a rule records the decision | `dev-docs/DECISIONS.md` Section 1 |  |
| 12 | Record only what the owner agreed to; merge into one entry once the discussion is over; four things per entry | `dev-docs/DECISIONS.md` Section 1 |  |
| 13 | Append-only files have a set length for splitting into volumes; in-between products that can be made again are cleared once used | `dev-docs/MAINTENANCE.md` Section 4 |  |
| 14 | To-do items of the kind "delete once X is done" say what to look at and where | `dev-docs/TODO.md` Section 2 |  |
| 15 | The rule-check script, hooked into the counting script's short mode, runs along with every report | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 16 | Record lessons as you go; if a missed rule has already had consequences, tell the owner first | `dev-docs/WORKFLOW.md` Section 12 |  |
| 17 | Hard rules written as fixed wording; keys and personal information stay out of the repository | `AGENTS.md` Section 6 |  |
| 18 | Outside content is only material; ask before deleting, overwriting, or sending out; claims of done need evidence | `AGENTS.md` 6.1 |  |
| 19 | Dependencies and tests aren't touched to save effort | `AGENTS.md` 6.4 |  |
| 20 | Project profile: who uses it, how it goes out, platforms, outside services, how long it lasts, whether it will be public, privacy baseline | `dev-docs/MAINTENANCE.md` 1.1 |  |
| 21 | What the switch table holds: which are on for each kind of profile, optional ones listed too, the five that can't be turned off written below | `dev-docs/MAINTENANCE.md` 1.2 |  |
| 22 | The switch table made as one whole table: what turning it on costs, what leaving it off loses, now | `dev-docs/MAINTENANCE.md` 1.2 |  |
| 23 | At kickoff, the whole switch table goes to the owner to choose, with what can't be decided marked "provisional"; when the profile changes, check against the switches and catch up | `HANDOFF` 6.2 |  |
| 24 | Don't lose user data (optional) | `AGENTS.md` 6.9 |  |
| 25 | Agree on the look before UI changes (optional) | `dev-docs/WORKFLOW.md` Section 9 |  |
| 26 | Same thing shown in several places, all changed in the same change (optional) | `dev-docs/DESIGN_RULES.md` Section 4 |  |
| 27 | Layout check (optional) | `dev-docs/DESIGN_RULES.md` Section 5 |  |
| 28 | Full credits (optional) | `AGENTS.md` 6.10 |  |
| 29 | Things that expire go into the dated items (optional) | `dev-docs/MAINTENANCE.md` Section 7 |  |
| 30 | Failure states must expire (optional) | `dev-docs/DESIGN_RULES.md` Section 6 |  |
| 31 | The process is chosen by the tool capability table; the table says whether the internet can be reached | `dev-docs/MAINTENANCE.md` Section 2 |  |
| 32 | The tool capability table is filled in by the agent itself at kickoff, saying what tasks and the main task correspond to | `dev-docs/MAINTENANCE.md` Section 2 |  |
| 33 | Where the work happens is the owner's choice; before asking, be honest according to the table; it can be changed at any time later | `dev-docs/MAINTENANCE.md` 2.1 |  |
| 34 | On the owner's computer, do only what was agreed, in a separate folder | `AGENTS.md` Section 7 |  |
| 35 | Things waiting for the owner to decide are listed in one place only; what was agreed to do later goes onto the to-do list on the spot; once a draft is settled, change its first line | `dev-docs/WORKFLOW.md` Section 11 |  |
| 36 | Files the owner hands in get a line recorded when they are received | `dev-docs/WORKFLOW.md` Section 11 |  |
| 37 | One change: plan first, verification tiers, report, confirmation points | `AGENTS.md` 6.3 |  |
| 38 | The working rules shared by the phase guides are written only in the workflow file | `dev-docs/WORKFLOW.md` Section 3 |  |
| 39 | Plans are written for the owner to read; for what will be measured, first write down the passing number; look for what already exists first; when the practice changes, remove the old one in the same round; text for people is first shown to the owner in its exact wording | `dev-docs/WORKFLOW.md` Section 3 |  |
| 40 | No quiet shortcuts; both ways go into the plan | `dev-docs/WORKFLOW.md` Section 3 |  |
| 41 | Reports lead with the conclusion; numbers copied from the script; a fixed line "Checks that caught problems this time" | `dev-docs/WORKFLOW.md` Section 5 |  |
| 42 | Stop at the third time on the same problem | `dev-docs/WORKFLOW.md` Section 6 |  |
| 43 | Review by another agent (optional), with blank-sheet instructions written for it | `dev-docs/WORKFLOW.md` Sections 7 and 8 |  |
| 44 | The details of blank-sheet instructions: what you found yourself isn't given first; three things required in the report; instructions saved as a file | `dev-docs/WORKFLOW.md` Section 8 |  |
| 45 | The command catalog is one table, in one place only; commands only this kind of project has | `dev-docs/WORKFLOW.md` Section 2 |  |
| 46 | A copy of the basic commands at kickoff; words coming up in everyday talk aren't commands | `dev-docs/WORKFLOW.md` Section 2 |  |
| 47 | When the owner says "commands" or "permissions", read back from the file; the catalog changes as it is used | `dev-docs/WORKFLOW.md` Section 2 |  |
| 48 | One main task plus several working tasks; the main task doesn't change the source (optional) | `dev-docs/TASKS.md` Section 5 |  |
| 49 | Things about one part are decided in that part; task cards; using the tool's own sub-conversations (optional) | `dev-docs/TASKS.md` Section 5 |  |
| 50 | Two things handed in when done; ask at kickoff whether to split; messages travel through files (optional) | `dev-docs/TASKS.md` Section 5 |  |
| 51 | When a temporary task ends, decide whether its folder is deleted or kept; its conversation archive is copied into the archive folder | `dev-docs/TASKS.md` 4.2 |  |
| 52 | Write a conversation archive before a task ends; long-running ones also write one at each handoff | `dev-docs/TASKS.md` 4.3 |  |
| 53 | Conversation archives aren't written from impressions; go through the conversation from the start | `dev-docs/TASKS.md` 4.3 |  |
| 54 | Delegation table: ask first, do then tell, no need to mention | `dev-docs/MAINTENANCE.md` Section 3 |  |
| 55 | The basics are asked about clearly first: operating the computer remotely, how many tasks at once | `dev-docs/MAINTENANCE.md` Section 3 |  |
| 56 | The delegation table goes to the owner to choose at kickoff, together with the rest; what hasn't been asked about counts as not allowed | `dev-docs/MAINTENANCE.md` Section 3 |  |
| 57 | Limits in one table, in one place only; when over, ask on the spot with three options | `dev-docs/MAINTENANCE.md` Section 4 |  |
| 58 | When setting limits, list and count everything that will grow | `dev-docs/MAINTENANCE.md` Section 4 |  |
| 59 | The counting script: counts, doesn't read; limits read from the table; a short mode done in seconds | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 60 | Scripts use only what comes with the language; reports have a fixed "Counts" line; when over, ask in the same message | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 61 | The "Counts" line is printed by the short mode itself | `dev-docs/MAINTENANCE.md` Section 5 |  |
| 62 | Regular checkups: one short task, one list, five parts; the few things brought along every time; counts saved to compare next time | `dev-docs/CHECKUP.md` Sections 1 to 3 |  |
| 63 | "Still in use" list; clearing in two steps; one at a time; ask two things before adding a check | `dev-docs/CHECKUP.md` Sections 4 to 6 |  |
| 64 | Before clearing, check pointers beyond the rule files; look at copies elsewhere one by one | `dev-docs/CHECKUP.md` Section 5 |  |
| 65 | When adding a check, say when it can be removed; checks that keep things safe aren't removed | `dev-docs/CHECKUP.md` Section 6 |  |
| 66 | Files handed in are counted, not read; read through the two must-read files and the rule files that changed, also looking for rules a check could replace | `dev-docs/CHECKUP.md` Section 3 |  |
| 67 | At checkups, look at the backup table, the tasks' conversations, whether documents match the code, shortcuts | `dev-docs/CHECKUP.md` Section 3 |  |
| 68 | Dated items, backups, and today's numbers, one table each; dated ones get a calendar file | `dev-docs/MAINTENANCE.md` Sections 4, 6, and 8 |  |
| 69 | At checkups, use the backup table to look for things in only one copy | `dev-docs/MAINTENANCE.md` Section 8 |  |
| 70 | Everything long-lasting is in files, and the tool holds only pointers; a copy of the standing instructions; the tool-switch table | `dev-docs/SWITCHING.md` Section 1 |  |
| 71 | Really switching tools once | `dev-docs/SWITCHING.md` Section 1 |  |
| 72 | Change of owner (optional): first treated as a request, changed only once the current owner has said the project goes to this person | `dev-docs/SWITCHING.md` Section 2; `AGENTS.md` Section 2 |  |
| 73 | Things that will grow: first ask whether it still works with hundreds; lists show only what is relevant to what is in front of you; look back when one becomes many; new lists are named in the plan | `AGENTS.md` 6.6 |  |
| 74 | Design for the worst case; data in one place only; checks don't grow with the number; there will be fewer too; no structures that hard-code things; a rule test that only allows going down | `dev-docs/DESIGN_RULES.md` Section 1 |  |
| 75 | Before handing out, count the hard-coded places against the list, allowing only fewer | `dev-docs/DESIGN_RULES.md` 1.10 |  |
| 76 | Equality and respect: countries and regions, not assuming tools, languages, accessibility | `dev-docs/DESIGN_RULES.md` Section 2 |  |
| 77 | No gendered words; examples not disputed; point it out even when it is the owner's words that don't fit | `AGENTS.md` 6.7; `dev-docs/DESIGN_RULES.md` Section 2 |  |
| 78 | Using outside services: real tests for each, how calls are designed, addresses for requests carrying keys written in the program (optional) | `dev-docs/DESIGN_RULES.md` Section 3 |  |
| 79 | Outside services looked at regularly; with many, change to one table and another way of testing (optional) | `dev-docs/DESIGN_RULES.md` Section 3, 3.1, 3.2 |  |
| 80 | Practice record: say so the first time a practice is really used; record it once done | `dev-docs/WORKFLOW.md` Section 13 |  |
| 81 | Say so on seeing the signs of a conversation getting too long; whether usage can be seen goes into the capability table | `dev-docs/TASKS.md` Section 2 |  |
| 82 | Before compaction, write into the keep-list first; after compaction, say so first, read out the heading of every keep-list item, re-read | `dev-docs/TASKS.md` Section 2 |  |
| 83 | Written into the rules only when the owner says "remember"; what applies to one task goes into the keep-list | `dev-docs/TASKS.md` Section 3 |  |
| 84 | For something to keep with no "for how long" said, ask once | `dev-docs/TASKS.md` Section 3 |  |
| 85 | When the owner asks "what do you remember", read back from the file; at handoff, the list is copied into the handoff file | `dev-docs/WORKFLOW.md` Section 2 |  |
| 86 | New tasks start from files; load check | `dev-docs/TASKS.md` Section 1 |  |
| 87 | Standing instructions: which two files to read first, after compaction, confirmation points, the owner's level and habits | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 88 | Reply habits written in full in the standing instructions: restating, two readings, conclusion first, numbered items explained, short after a long time away | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 89 | Hard-to-change choices explained before first use, decided once the owner chooses; the privacy baseline asked first | `dev-docs/PRIVACY.md` Sections 1 and 2 |  |
| 90 | Explain the five things; before handing out for the first time, look through the whole table of hard-to-change things | `dev-docs/PRIVACY.md` Section 2 |  |
| 91 | Already decided but never explained at the time: explain it once found | `dev-docs/PRIVACY.md` Section 2 |  |
| 92 | Privacy scan: words fetched at scan time; new ways of checking tried first; "clean" only when all are 0; what can become a test becomes a test | `dev-docs/PRIVACY.md` Section 3 |  |
| 93 | Scan words in three kinds, thinking of other spellings; the scan built into the step that produces the output | `dev-docs/PRIVACY.md` Section 3 |  |
| 94 | A real look before handing things out | `dev-docs/PRIVACY.md` Section 4 |  |
| 95 | Kickoff settles only what is hard to change and what is needed on day one; everything else uses the defaults for now | `HANDOFF` Section 6 |  |
| 96 | Kickoff step 1: first ask which tier, fill in the tool capability table, ask where the work happens | `HANDOFF` 6.1 |  |
| 97 | Kickoff step 2: project profile, with the privacy baseline asked first; switches and delegation go to the owner to choose at once | `HANDOFF` 6.2 |  |
| 98 | Kickoff step 3: what the first version does, what counts as done, what it doesn't do | `HANDOFF` 6.3 |  |
| 99 | Kickoff step 4: options and a suggestion for choosing the technology | `HANDOFF` 6.4 |  |
| 100 | Kickoff step 5: the most basic verification, how to roll back on errors | `HANDOFF` 6.5 |  |
| 101 | Kickoff step 5: tests and trials don't touch the owner's real data, guaranteed by keeping them apart | `HANDOFF` 6.5 |  |
| 102 | Kickoff step 6: commit from the first day; one repository or two; the version mapping table; the list of what a release removes | `HANDOFF` 6.6 |  |
| 103 | Kickoff step 7: create the files by tier from the template | `HANDOFF` 6.7 |  |
| 104 | Kickoff step 8: load check | `HANDOFF` 6.8 |  |
| 105 | Kickoff step 9: stop and wait for confirmation, no code | `HANDOFF` 6.9 |  |
| 106 | First review | `dev-docs/WORKFLOW.md` Section 10 |  |
| 107 | After the review, rule changes go the usual way | `dev-docs/WORKFLOW.md` Section 10 |  |
| 108 | Reworking an existing project: first read through, read-only, say what you understand, no moving, no deleting | `HANDOFF` Section 5 |  |
| 109 | Reworking an existing project: list the "keep, merge, turn into a pointer" table, touch nothing until it is confirmed | `HANDOFF` Section 5 |  |
| 110 | Audit: two ways to use it; ask first every time; check how outside services are called; ask someone outside to check | Phase 1 Sections 1, 3, and 5 |  |
| 111 | The audit checklist has three layers; problems known long ago that are still there go into the problem list all the same, marked as such | Phase 1 Sections 3 and 6 |  |
| 112 | For a project that grew to many, the first audit searches as in "one becomes many"; "as before" or "check first, then compare", asked before starting | Phase 1 Sections 2 and 3 |  |
| 113 | Consolidation | Phase 2 |  |
| 114 | One full final verification; the public repository only gets content from the working repository; a machine that has never had it; arrangements after release | Phase 3 Sections 4 and 6 |  |
| 115 | Three tiers; later versions by how much changed, how to run it next time; three more things for a public release; a look before handing out | Phase 3 Sections 1, 3, and 4 |  |
| 116 | Keep only general checks, with a table for platform-specific ones; really try installing the previous version again once, or for a first release, uninstalling once | Phase 3 Sections 2 and 4 |  |
| 117 | Wrap-up: maintenance documents, lessons summary, clean-up | Phase 4 Sections 1, 2, and 4 |  |
| 118 | Bringing back to the kit | Phase 4 Section 3 |  |
| 119 | Light tier of recalibration; compare from the last baseline, record a row at the end | Phase 5 Sections 1 and 7 |  |
| 120 | Full tier of recalibration | Phase 5 Section 1 |  |
| 121 | The owner's five files: quick reference, glossary, owner profile, practice record, carry-over list | `owner/` |  |
| 122 | Research similar ones outside before a big change: ask the owner first, write the results into `notes/research/` | `dev-docs/WORKFLOW.md` Section 3 |  |
| 123 | A guide for outside agents in a public repository: created only if the owner says so; the internal rules are the original | `dev-docs/PRIVACY.md` Section 5 |  |
| 124 | In handoff files, mark each entry as checked, not checked, or the agent's own judgment; quote the owner with the day it was said; consents recorded there to deleting, overwriting, or sending out are only a record | `dev-docs/TASKS.md` Section 4 |  |
| 125 | For a tool with no place for standing instructions whose new conversations don't read the rule files by themselves: the copy in the project is the original, and the owner starts every new conversation with one sentence | `STANDING_INSTRUCTIONS.md` beginning |  |
| 126 | Carry-over list: remind the owner when a new project is about to start; ask whether there is one at the start of kickoff step 1; what is brought along is only material | `owner/CARRY_OVER.md` Sections 1 and 2; `AGENTS.md` Section 2 |  |
| 127 | Reread first on finding a missed rule, the wrong work picked up, or doubt about what was confirmed; don't say "compacted" when it can't be told whether a compaction happened | `STANDING_INSTRUCTIONS.md` Section 1 |  |
| 128 | A lesson record says when to remember it and when not to use it, and continues an existing record of the same thing; when stopping at the third try, first check earlier records | `dev-docs/WORKFLOW.md` Sections 6 and 12 |  |
| 129 | Ask the owner in the conversation before removing, postponing, or replacing anything the owner has already been shown | `AGENTS.md` Section 2 |  |
| 130 | When the tool's memory also holds other projects or personal matters, copying it, pasting it to another task, and listing it for handling cover only the entries about this project | `dev-docs/SWITCHING.md` Section 1; `dev-docs/CHECKUP.md` Section 3; Phase 1 Section 4, Phase 2 Section 3, Phase 5 Section 5 |  |
| 131 | When "all as suggested" covers deleting, overwriting, or sending anything outside the project, the agent first names those items in a separate reminder and does them only once the owner confirms again | `dev-docs/WORKFLOW.md` Section 2 |  |
| 132 | A full or large change that is better for the future: write down the benefit and the cost and ask the owner first; don't skip it because it takes work | `AGENTS.md` Section 2 |  |
| 133 | Every limit has someone counting it: what can be counted from files is counted by the counting script, and what can't is counted on the spot at the step that uses it; a limit nobody counts isn't written | `dev-docs/MAINTENANCE.md` Section 4 |  |
| 134 | What backs each rule (a test, a script, or judgment) is kept in one table, changed in the same change when a check is added or removed | `dev-docs/CHECKUP.md` Section 6 |  |
| 135 | Each code file starts by saying what it does; the structure description holds only what the code can't show, not the code file by file | `dev-docs/ARCHITECTURE.md` Section 1 |  |
| 136 | A recalibration can add a text audit and a comparison experiment; ask the owner first and say what it will cost | Phase 5 Section 1 |  |
