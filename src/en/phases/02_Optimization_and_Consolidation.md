# Phase 2 · Consolidation

> **Send to**: the agent doing the consolidation. If the work is split into several tasks, send it to the main task. Only in the package for existing projects.
>
> **When to use**: after the owner has answered at confirmation point A of Phase 1.
>
> **Goal**:
>
> 1. bring the rules and knowledge scattered across conversations, the tool's memory, and old documents into the template's set of files;
> 2. change the development process to "after each change only light verification; a full one once enough have built up";
> 3. fix the problems the owner chose at confirmation point A.
>
> Once done, day-to-day development follows this set of files, and the owner doesn't have to restate the rules each time.
>
> **Input**: `AUDIT_REPORT.md` and the "Phase 1 decisions" at its end.
>
> **Not in scope**: 2A and 2B don't change code; old files aren't deleted directly; nothing is deleted on the owner's computer.

---

## 0. Working rules

1. The shared rules are in `dev-docs/WORKFLOW.md` Sections 3 and 5; only what is particular to this guide is written here.
2. Four steps: 2A → 2B → 2C → 2D. Each step stops at its confirmation point, and the next starts only after the owner confirms. 2A and 2B change only documents and settings (2A's two scripts count as these), not code.
3. Before changing an existing file, first show the owner what will change: old and new side by side, or the main points of the change. This matters most for the standing instructions and the two must-read files. Change it only after the owner confirms.
4. Old files are handled per `notes/OLD_TO_NEW.md` (the table in `HANDOFF` Section 5): the column for where the content goes says keep, merge into which template file, or turn into a pointer; the column for what happens to the old file says keep, archive, or clear. Clearing has two steps: first move it into the archive, then ask again at the next checkup (`dev-docs/CHECKUP.md` Section 5); before clearing, first check the "still in use" list, then search for anything that still points to it. Nothing moves until the owner has confirmed its destination in the table; before touching an original, look at the "how to roll back if something goes wrong" line above the table and complete it from what kickoff step 5 settled. Old rules and old notes that used to be in the repository are still in the old commits after they are moved out; when the repository is public or is going to be, ask the owner whether to clean the history (`dev-docs/PRIVACY.md` Section 3). Three cases the table doesn't cover:
   - An old file with the same name as a template file (the same name, and in the place where the template's file goes; for example an `AGENTS.md` the tool reads by itself): until the merge in 2A the original stays untouched and in force, the template's version is first created in `notes/` with "-new" added before the extension (for example `AGENTS-new.md`), and both are read at the start of a task; where the two differ, follow the original. At the merge in 2A it is rewritten in place once its content is merged into the template, with a copy archived first and the copy in `notes/` archived as well once that is done. Checksums show the original wasn't touched early: record its checksum when making the table, compute it again before the owner confirms the table and before merging, all three times with the same algorithm and the same tool, stop and tell the owner if they differ, and put the results in the report.
   - Words for agents inside a file meant for users: they are taken out and merged into the template, and the file meant for users doesn't name the rule files.
   - Old documents about packaging and releasing: they are merged into `dev-docs/WORKFLOW.md` first, and moved there when Phase 3 creates `dev-docs/RELEASE.md`.
5. Nothing is deleted on the owner's computer: for what is to be cleared (for example old backups), give the owner the commands, written as in "Commands for the owner" in `dev-docs/CHECKUP.md` Section 5, and the owner runs them.
6. In this phase only 2D packages and installs. If something to be done conflicts with the project's current process, ask the owner first.
7. With the minimal set: the checkup, the tables in `dev-docs/MAINTENANCE.md`, and the counting and rule-check scripts are not created, and template files that are needed are read from this package's `template/`; the to-do list and the other things only the full set has go into the two must-read files, as in `HANDOFF` Section 4: limits are written in place in `AGENTS.md` Section 4, backups and verification go into `AGENTS.md` Section 5, and which items of the standing instructions are pasted is as in `HANDOFF` Section 4. To fill in the full set later, follow `HANDOFF` Section 4.

## 1. Goal: build to the template, or align with it

- What it looks like after consolidation is the template (`template/`): the two must-read files (`AGENTS.md` and `dev-docs/STATUS.md`); the rule files in `dev-docs/`; the index, dev log, each version's process files, and the archive in `notes/`; pointer files for tools. When to read each file is in the file index in `AGENTS.md` Section 8; what each holds is written at its own beginning.
- Build by the template, or align what exists with the template; don't start a separate set. What was already created as in `HANDOFF` Section 5 only gets its gaps filled.
- Three destinations are made clear from the start: finished work goes into the dev log, trade-offs into the decision log, old files into the archive.
- Rules are written only in `AGENTS.md` and the files listed in its index. For a tool that recognizes another file name, create a pointer file as in `HANDOFF` Section 4 item 6. If the project's original file has a lot of content that belongs to only one tool and can't easily be changed this way, explain it in the 2A proposal and give another way; the owner decides.
- Existing projects often lack these; don't miss them: the checkup and its tables (`dev-docs/CHECKUP.md`; `dev-docs/MAINTENANCE.md` Section 10); the two questions before adding a rule or a check (`dev-docs/CHECKUP.md` Section 6); the "Checks that caught problems this time" line in reports (`dev-docs/WORKFLOW.md` Section 5); how the top of the decision log is written (`dev-docs/DECISIONS.md` Section 1).

## 2. 2A · Consolidating rules and documents

One task does it, changing only documents and the two scripts in item 4.

1. **Consolidate per the table**: consolidate per `notes/OLD_TO_NEW.md`. The content comes from: the project's existing rule files and documentation; earlier handoff and audit files; `AUDIT_REPORT.md` Sections 2, 4, 6, and 7; the rules the owner accepted at confirmation point A. Things marked "provisional" at kickoff (Phase 0) and still open are settled now: fill in those the report and the existing files answer, and ask the owner only about the rest.
2. **Hard rules**: as in the template's `AGENTS.md` Section 6: the five that are always on aren't changed by a single word; the optional ones are turned on per the switch table; rules the owner accepted are added, each first going through the two questions (`dev-docs/CHECKUP.md` Section 6); which rules the project's existing tests and checks cover goes into the table in `dev-docs/CHECKUP.md` Section 6.
3. **Privacy**: personal information and keys found in notes, the tool's memory, and rule files are not moved into the new files; only report where they are and which kind, and the owner decides how to handle them. The owner's screenshots and recordings are not copied.
4. **Verification tiers**: as in `dev-docs/WORKFLOW.md` Section 4, the commands each tier runs are written from the actual commands recorded by the audit; how many changes build up before a full one uses the default number for now (`dev-docs/MAINTENANCE.md` Section 4), marked "provisional". How many have built up is recorded in the line at the top of STATUS (`dev-docs/WORKFLOW.md` Section 4). Write the counting script and the rule-check script as in `dev-docs/MAINTENANCE.md` Section 5, run them once, and save the first set of counts; if they were already written at kickoff, add only what is missing and don't save the first set again.
5. **Backups**: list which places each thing is in, as in `dev-docs/MAINTENANCE.md` Section 8; how many pre-install backups to keep is suggested by the agent and decided by the owner, and written into Section 4 of the same file; for what is to be cleared, give commands as in Section 0 item 5.
6. **Old files**: fill in both columns for every old file in `notes/OLD_TO_NEW.md` (Section 0 item 4). No file is deleted or moved while this table is being filled in.
7. **Limit of the two must-read files**: don't copy a ready-made number. Measure once when 2A is done and set the limit as in `dev-docs/CHECKUP.md` Section 8; once the owner agrees, write it into `dev-docs/MAINTENANCE.md` Section 4; later, to raise the limit, ask the owner separately (`dev-docs/CHECKUP.md` Section 8).

**What counts as done**:

- Each rule is in only one file; the file index (`AGENTS.md` Section 8) lists every rule file and top-level folder.
- Report the size of the two must-read files before and after the change; the before numbers are in Section 6 of `AUDIT_REPORT.md`.
- The design rules make up no paths or values, and what isn't in the code is marked "unconfirmed"; the structure description (`dev-docs/ARCHITECTURE.md`) matches what the code looks like now; where it explains the code file by file, that goes into the to-do list, to be moved into each file's header the next time that file is changed (Section 1 of the same file).
- Only documents and settings have changed: with version control, paste the list of changes it shows, and for what is outside the repository (rules, notes, `owner/`) also list the files and their checksums; without it, list the files and their checksums. Compute the checksums once before starting and save them, and again when done, with the same algorithm and the same tool; modification times can't be relied on and aren't used as proof.

**Confirmation point B1**: send the owner these things:

1. Each file created or changed: the path, one sentence on what changed, and what the owner needs to check (for example what is marked "unconfirmed", or whether the verification commands match what the owner actually does).
2. The full text of `AGENTS.md`. It matters most; ask the owner to read it line by line.
3. `notes/OLD_TO_NEW.md`, and the list of what is to be moved and cleared according to it.

The owner answers "confirm" or what to change, file by file; for changes, the same task makes them (`dev-docs/WORKFLOW.md` Section 5), until everything is confirmed. Once everything is confirmed, the same task moves the files on the list the owner agreed to (what is to be cleared goes into the archive first), and tells the owner the result.

## 3. 2B · Consolidating memory and standing instructions

The main task does it itself; the load check opens a short task.

1. **The tool's memory**: list all entries and mark each with one way to handle it: already written into some file, suggest forgetting it; a pointer, or useless outside this tool, keep it; still needed but not yet in any file (coordination habits count too, for example how many tasks at once, how to report), first write it into the file where it belongs, then suggest forgetting it; the ones every task has to follow, merge into the standing instructions (item 2); out of date, suggest forgetting it. STATUS is what counts for the current state; memory keeps only pointers, as in `AGENTS.md` Section 3; the memory index has a limit too (`dev-docs/MAINTENANCE.md` Section 4). Entries about other projects or personal matters are not listed and not touched.
2. **Standing instructions**: write a new version from the full text in the template's `STANDING_INSTRUCTIONS.md` Section 1, adding only what the owner wants, with only coordination rules (how tasks are opened, how many at once, when to report, when to stop and ask the owner); for the project's rules, always write "see `AGENTS.md`", with no repetition, within the limit (`dev-docs/MAINTENANCE.md` Section 4). Show the owner old and new side by side.
3. **Load check**: open a new short task that does nothing else: first, as in `dev-docs/TASKS.md` Section 1, read only the two must-read files and answer those five questions; then follow the pointers in the two must-read files and answer the three more written in that section. The answers must match the files; if they don't, the tool didn't read them or the pointers aren't clear: report it to the owner, with a fix.

**Confirmation point B2**: send the owner: the list of how the memory is handled; old and new standing instructions side by side; the load check results. Once the owner confirms:

- First copy the memory into `notes/archive/` (`dev-docs/SWITCHING.md` Section 1 step 2), then remove the entries marked to be forgotten, per the list.
- Who changes the standing instructions and how to swap them: the beginning of `STANDING_INSTRUCTIONS.md`.
- When done, send the owner the new full text of the standing instructions and the remaining memory entries to confirm once more.

## 4. 2C · Fix plan

The main task does it itself. From the problems the owner chose at confirmation point A, give a plan:

1. How many tasks; which items each task does, which files it changes, and where it works.
2. Which can run at the same time: as in `dev-docs/WORKFLOW.md` Section 1.
3. Roughly at which item the conditions for full verification will be met (`dev-docs/WORKFLOW.md` Section 4), and how many packages in all. Merge what can be merged; the fewer packages the better.
4. P1 problems touching privacy or keys: say whether only the current code changes, or the commit history also has to be cleaned. Cleaning history can't be undone, so ask the owner separately for each repository: first ask whether that repository will become public later, then explain how to back it up.
5. Propose an automatic check that keeps personal information from getting into the code again (for example a check that runs by itself before each commit, or a check on the site that hosts the code): where it goes, how it checks, and how the words it looks for are themselves kept out of the repository (`dev-docs/PRIVACY.md` Section 3). Whether to add it is the owner's call.

**Confirmation point B3**: wait for the owner to answer "start", or say what to change.

## 5. 2D · Changing the code

Follow the 2C plan. Each task:

1. First reads the two must-read files; of the to-do list (`dev-docs/TODO.md`), reads only the items assigned to it.
2. Does only the problems assigned to it. Before acting, it gives a plan in this task (which files, how, what could break, `dev-docs/WORKFLOW.md` Section 3); if the plan has choices for the owner, it waits until the owner has chosen in this task before acting (`AGENTS.md` 6.3).
3. After changing, verifies by tier (`dev-docs/WORKFLOW.md` Section 4) and reports in the format of Section 6.
4. When it is done, the main task sends it to the owner to confirm: which files changed, what was done in each place, the verification results, and what is to be added to the to-do list and the decisions. For changes, the original task makes them (`dev-docs/WORKFLOW.md` Section 5).
5. Only once the owner confirms does the item count as done: then the main task records it as in `dev-docs/WORKFLOW.md` Section 3 item 5 and Section 4, and adds the new to-do items.
6. When the conditions for full verification are met, it tells the main task; the main task combines the changes the owner has confirmed, together with the change that met the conditions, into one package and installs or deploys it per the project's process. Once installed, the full verification results are also sent to the owner to confirm. Urgent fixes are done right away (`dev-docs/WORKFLOW.md` Section 4).

**Confirmation point B4**: once all the chosen problems are done and the last full verification has passed, send the owner: the IDs of the problems done; the problems not done or postponed, and why; the final version; how many package-and-install rounds this phase took in all.

## 6. Day to day after consolidation, and reports

Once consolidation is done, day-to-day development follows `AGENTS.md` and `dev-docs/WORKFLOW.md`, and the owner doesn't have to restate the rules:

- The owner brings new requests or problems; if a new task is needed, propose it first, and open it after the owner answers "start".
- Each task plans first, then changes and verifies. Every written result goes to the owner to confirm first; only once confirmed does it count as done, and only then does the main task update STATUS, the to-do list, and the decisions; a package holds the confirmed changes plus the change that met the conditions for full verification (Section 5 item 6).
- Full verification and packaging are done only when the conditions in `dev-docs/WORKFLOW.md` Section 4 are met.
- When the owner corrects the same kind of problem for the second time (the same kind of request coming a second time counts too), ask as in item 2 of the standing instructions whether to make it a lasting rule: first through the two questions (`dev-docs/CHECKUP.md` Section 6), saying when it can be removed; if adding it would put the two must-read files over their limit, ask as in `AGENTS.md` Section 4. Write it only once the owner says "remember".
- Ask on your own when files have grown long again (`AGENTS.md` Section 4); do a checkup when it is time (`dev-docs/CHECKUP.md` Section 1).

The first line of every progress message in this phase:

```text
[task name] Phase 2 · 2A / 2B / 2C / 2D: done / stuck / waiting for confirmation
```

Below it, write in the format of `dev-docs/WORKFLOW.md` Section 5; lines with nothing in them say "none". 2D reports have one more line: how many changes have built up (per the line at the top of STATUS).
