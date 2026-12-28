# HANDOFF · The kit handoff file (package for existing projects)

> **What this package is**: a set of project rules and file layouts for agents. Set up the project's rules, notes, and process from it, so that later, when switching tasks or tools, or coming back after a long break, the work carries on from the files.
>
> **Send to**: an agent taking over a project that already has code. If the work is split into several tasks, send it to the main task.
>
> **First**: before reading the other files in this package, send a "My understanding:" message (how you understand what the owner wants and what you plan to do; mark what isn't checked against the files yet "to be checked"), then go on reading; if the tool doesn't show the owner this message, put it at the very top of your first reply.
>
> **The other package**: for a new project with no code written yet, use the package for new projects: the same template, no Phase 2, and the beginning and Section 5 of this file differ.
>
> **Goal**: understand the project; for how to handle the existing files, act only once the owner has confirmed; settle the things that are hard to change later, create the files that will be needed, and stop to wait for the owner to confirm.
>
> **Not in scope**: until the owner confirms the table in Section 5, no existing file is moved, deleted, or overwritten; no project code is written until the kickoff steps are finished.
>
> **Version**: which version this package is: see the top entry of `kit/CHANGELOG.md`. Which practices have really been done in this project: see `owner/PRACTICE_RECORD.md`.

---

## 1. What is in this package

There is no separate overall description of the rules; they are all written in the template's files: what each file holds is at its beginning, and when to read it is in `template/AGENTS.md` Section 8.

| File | What it is | When to use |
|---|---|---|
| `HANDOFF.md` | This file: the entry point, how to use the template | Read first |
| `template/` | The template: the files the project should have once set up, with placeholders left for the project's own parts | Copied into the project at kickoff step 1, finished at step 7 |
| `phases/00_Kickoff.md` | Phase 0 · Kickoff: the 9 steps | Right after this file, to start the project |
| `phases/01_Project_Audit.md` | Phase 1 · Audit | For an existing project, check once before consolidating; later, use it as a regular review |
| `phases/02_Optimization_and_Consolidation.md` | Phase 2 · Consolidation (only in the package for existing projects) | After confirmation point A of the audit |
| `phases/03_Final_Verification.md` | Phase 3 · Final verification | Before every release |
| `phases/04_Handover_and_Reuse.md` | Phase 4 · Wrap-up | When the first version is done and the project moves to maintenance |
| `phases/05_Recalibration.md` | Phase 5 · Recalibration | When the project has become messy again, or when picking it up after a long break |
| `owner/` | The five files for the owner: quick reference, glossary, owner profile, practice record, carry-over list | For the owner to read; copied into the project at kickoff step 1 |
| `LESSONS.md` | Lessons | When you want to know why a rule is the way it is |
| `kit/` | Generator prompt and changelog | To check which version this is; the generator prompt is used only to make the kit's next version |

- Phase 3, 4, and 5 don't go in order; send them to the agent only when they are needed.
- Keep the whole package outside the project folder, out of the repository; keep it after setup too: later phase guides, and filling in the full set, both come from it. At kickoff step 1, ask the owner whether to also keep a copy, as it is, in `playbook/` at the top of the project (the fill-in note in `template/AGENTS.md` Section 8); keeping it is suggested.
- Every `.md` meant for people has a `.docx` of the same name beside it; the content is the same, and the `.md` is the one that counts. When `owner/` is copied into the project, copy only the `.md` files; the `.docx` files stay in the package. `template/` and `kit/` have only `.md`.
- License: the `LICENSE` at the top level of the zip file, CC BY 4.0. Projects built from this package need no attribution in their files; if you share this package itself, as is or changed, give attribution.

## 2. Choosing one of the three tiers

The template is a single set; both tiers that create files come from it.

| What kind of project | What to create | Kickoff steps |
|---|---|---|
| A one-off small script | Nothing; `template/AGENTS.md` 6.1 still applies; if it changes the user's own files, first keep a copy that can be restored, and stop if that can't be done | Not needed |
| A small tool for your own use | The minimal set (Section 4): the two must-read files (`owner/` is copied as usual) | Every step; where it says "With the minimal set", do what that sentence says |
| A project that will go to others | The full set | Every step |

- If unsure which tier, ask one question, "will it ever go to other people?": if yes, create the full set; if no, ask one more, "will it be used again later?": if yes, create the minimal set.

## 3. Structure diagram

Once the full set is set up, the project folder looks like this. Folder names can be changed to suit the project; the levels and the division of work stay the same.

```text
project folder/
├── AGENTS.md                 Main rules for agents  [must-read]
├── STANDING_INSTRUCTIONS.md  Copy of the standing instructions; the main copy is in the tool
├── (pointer files for tools) Only if the tool needs them; they only point to AGENTS.md
├── dev-docs/                 Rule folder
│   ├── STATUS.md             Where things stand  [must-read]
│   ├── TODO.md               To-do list
│   ├── WORKFLOW.md           How one change goes
│   ├── TASKS.md              How tasks are opened and handed off
│   ├── PRIVACY.md            Privacy and hard-to-change choices
│   ├── DECISIONS.md          Decision log, append only
│   ├── ARCHITECTURE.md       Structure
│   ├── MAINTENANCE.md        Tables for maintenance
│   ├── SWITCHING.md          Switching tools and owners
│   ├── CHECKUP.md            Checkup list
│   └── DESIGN_RULES.md       Design rules
├── notes/                    Things from the process: plans, reports, drafts, records
│   ├── README.md             Index of the notes
│   ├── DEV_LOG.md            Dev log, one line per thing
│   ├── PENDING.md            Things waiting for the owner to decide
│   ├── BRING_BACK.md         Rule changes to bring back to the kit
│   ├── RECEIVED_FILES.md     Files the owner has handed in
│   ├── LEFTOVERS.md          What is left on the owner's computers
│   ├── keep-lists/           Each task's keep-list
│   └── ...                   Other folders only when needed; their names go in README.md
├── tools/                    Counting and check scripts
├── owner/                    The five files for the owner; agents don't read them day to day
├── playbook/                 A copy of the kit package, kept as it is; the owner's choice
└── (source folder)/          Only files that will be released; everything above is outside it
```

The two marked [must-read] are read at the start of every task, and together they have a limit; the others are read only when needed.

## 4. How to use the template

1. **Copy into the project**: once kickoff step 1 has made clear which tier, copy the files that tier needs from `template/` into the project, with the levels as in Section 3, without overwriting a file of the same name that is already there; what the later steps ask about is written into these files on the spot.
2. **Replace the placeholders**: replace every `` `<…>` `` in backticks with this project's content, and leave no angle brackets in the files (except the example in `owner/CARRY_OVER.md` Section 3) and no empty cells in the tables filled in at kickoff. Write the owner the way the owner wants to be called, not by their real name; for computers, write the kind and the system, plus the use or a number when these are the same, not the computer's name.
3. **Remove the optional sections that are off**: a section whose heading ends with "(optional: …)" and that is off in the switch table (`dev-docs/MAINTENANCE.md` 1.2) is deleted whole, together with the words elsewhere that point to it, and section numbers stay as they are; its row in the switch table stays, saying "off".
4. **Delete the fill-in notes**: lines starting with "> Fill-in note:" are deleted once done. The rules are all in the main text, so nothing is lost.
5. **Copy the hard rules as they are**: `AGENTS.md` Section 6 is fixed wording; copy it as it is and only replace the placeholders; with the minimal set, also delete the pointers as described below.
6. **Pointer files for tools**: for a tool that recognizes another file name, first check it against the tool's documentation, then create a pointer file that only points to `AGENTS.md`, with no rules in it; add a row to `AGENTS.md` Section 8.
7. **Standing instructions**: replace the placeholders in the full text of `STANDING_INSTRUCTIONS.md` Section 1, and ask the owner to paste it into the place in the tool that comes with every conversation (whatever it is called; a memory that holds only this project counts); how to find it, and what to do for a tool without such a place, are at the beginning of that file.
8. **The owner's five files**: copy `owner/` into the project, so that agents can update the owner profile and the practice record.
9. **Check once more at the end**: when the steps above are done (with the minimal set, after trimming as below), search the project's rule files: nothing still points to a deleted section or to a file that was not copied, and nothing from items 2 and 4 was missed; how to pick up after a break or a compaction, how to verify, how to roll back after a mistake, and where things waiting for the owner are written can all be found in these files and the standing instructions.

**With the minimal set**:

- Copy only `AGENTS.md`, `dev-docs/STATUS.md`, and `owner/`.
- In the two files, delete each sentence or half-sentence that points to files only the full set has; the rule itself stays, and where a fill-in note says what to write instead, follow it. One line counts as one place; there are now 13 such places in `AGENTS.md` (6 of them in Section 6) and 4 in `dev-docs/STATUS.md`, not counting the table in `AGENTS.md` Section 8 and STATUS Section 4, which are dealt with below. Places that give only a name are counted apart and deleted too: "the dev log" (2 places) and "the delegation table" (1 place).
- Before copying `owner/`, ask the owner how many of its files to copy: all five, or all but the practice record, that is, the other four only. Suggest all five: the practice record shows which practices of the kit this project has really done. If it is not copied, this project does not record which practices it has really done; in the table in `AGENTS.md` Section 8, the `owner/` row says "the four files" and drops "recording practice".
- The copied files stay as they are: places in them that point to files only the full set has (including the practice record, if it was not copied) are not deleted or changed, and item 9 does not check them: they are needed when filling in the full set later.
- The few things only the full set has go here: decisions one line each, at the end of `AGENTS.md` Section 5, with one sentence on why; things waiting for the owner to decide in `dev-docs/STATUS.md` Section 3; keep-lists under that item in STATUS Section 2, with a sentence added to that section's text saying so; the to-do list in STATUS Section 1, and when there are many items, keep them in a file of their own, with only one line here pointing to it; the dev log, lessons, files handed in, and changes to bring back to the kit get no file of their own, and what must be kept is recorded the way a decision is; what is left on the owner's computer is listed in the report, and what is still needed is also recorded the way a decision is; a task's handoff file, conversation archives, and load-check results are created only when needed, in `notes/`.
- For the standing instructions, paste only items 1, 2, 3, 5, and 6 of `template/STANDING_INSTRUCTIONS.md` Section 1 (leaving out each sentence or half-sentence that points to files only the full set has; change item 5 as the fill-in note in that section says), and create no copy. If the tool has no such place, write these items at the very top of `AGENTS.md`; if new conversations don't read `AGENTS.md` by themselves, tell the owner to start every new conversation with "read AGENTS.md first".
- The "change of owner" sentence in `AGENTS.md` Section 2: keep it if more than one person may touch the project, and delete its pointer.
- In the table in `AGENTS.md` Section 8, keep only four rows: the two must-read files, the source folder, and `owner/`; add one row each for whatever else was created (`playbook/`, pointer files, a notes folder); delete `dev-docs/STATUS.md` Section 4 whole.
- The three optional items `AGENTS.md` 6.9 to 6.11: keep 6.9 for projects that store users' things or change users' files, 6.10 for those that use other people's data, assets, or code, 6.11 for those that use outside services, and delete the others; if unsure, ask the owner.
- To fill in the full set later: put back the deleted pointers, STATUS Section 4, and the places replaced per fill-in notes; move the decisions at the end of `AGENTS.md` Section 5 into `dev-docs/DECISIONS.md`, the to-do items in STATUS Section 1 into `dev-docs/TODO.md`, the things waiting for the owner in STATUS Section 3 into `notes/PENDING.md`, and the keep-lists under each item in STATUS Section 2 into `notes/keep-lists/`, deleting the sentence in that section's text that says where they are; copy in from the package the files that weren't created; for each kickoff step, do as in the full set what its "With the minimal set" item skipped, and move over what it wrote elsewhere (the tool capability, switch, and delegation tables, and the tables and two scripts from step 7 included); paste the other items of the standing instructions; if the practice record was not copied, copy it in from the package and fill in its "Status" column from what the project already does, and it counts only once the owner confirms.

## 5. Reworking an existing project

Before the kickoff (Section 6), do these steps first:

1. **Read through, read-only**: code, documentation, existing rule files, notes, and records; create nothing, change nothing, delete nothing.
2. **Say what you understand**: tell the owner in a few sentences what the project is, where it stands, and which rule files and notes there are.
3. **Ask only what can't be found**: don't ask what the files show, and mark what was filled in from them "from the files, not asked"; ask everything at once, numbered, with options where they can be given, and with a suggestion. The question in kickoff step 1, "has another project used this kit before", is asked here too.
4. **If the repository holds more than the files that will be released** (the code has no separate source folder, or the rules and notes are in the repository too): first ask the owner whether to move the files that will be released into a source folder, or to put the rules and notes into a folder outside the repository; nothing is moved until that is decided (`AGENTS.md` 6.2).
5. **Make a table**, saved as `notes/OLD_TO_NEW.md` (until item 4 is decided, keep it outside the repository): against the template, one row for each existing rule file and note (when its content goes to several places, one row per place), with two columns: where the content goes (keep, merge into which template file, turn into a pointer); what happens to the old file (keep, archive, clear; details as in Phase 2 Section 0 item 4). Above the table, add a line "how to roll back if something goes wrong": where the originals are kept, where their checksums are recorded, and which step a rollback follows; until kickoff step 5 settles it, write "the originals are untouched; moving the newly created files away rolls it back". For each piece of content, say whether the owner said it, it was seen in the files, or it is a guess. Don't start a separate set.
6. **Wait for the owner to confirm the table**, and act only according to it; nothing outside the table is moved, deleted, or overwritten. The table is carried out in Phase 2; until then, where the old and new rules conflict, stop and ask.
7. **The smallest set can come first**: create the two must-read files first (where a file of the same name is already there, create it elsewhere first, as in Phase 2 Section 0 item 4); what the kickoff steps would write into other files goes into these two for now, as each step's "With the minimal set" item says, and words pointing to files not created yet stay; once kickoff step 9 is confirmed, the owner sends Phase 1 (audit) and Phase 2 (consolidation, following this table); when to create the full set is the owner's call. `notes/audits/` is created on the spot when needed. The limit of the two must-read files is first marked "provisional", and set as in Phase 2 2A item 7.

Then start the kickoff as in Section 6; for steps whose answers are already in the files, only check, don't ask again. The practice record copied in at kickoff step 1: the agent first fills in its "Status" column from what the project already does, and it counts only once the owner confirms.

## 6. Kickoff (Phase 0)

The 9 kickoff steps are in `phases/00_Kickoff.md` (Phase 0); follow it step by step. Before starting to ask, tell the owner in one sentence that the few things worth thinking about first are in `owner/QUICK_REFERENCE.md` Section 6 in the package.

## 7. Reporting when done

Report as in kickoff step 9, plus four things:

1. Which files were created, and the size of each; the total size of the two must-read files.
2. Which things are guesses that the owner needs to check.
3. Which the owner didn't answer (the cell says "not answered"; it isn't left empty).
4. How each existing file was handled (only for existing projects), one per line.
