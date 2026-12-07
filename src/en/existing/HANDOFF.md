# HANDOFF · The kit handoff file (package for existing projects)

> **What this package is**: a set of project rules and file layouts for agents. Set up the project's rules, notes, and process from it, so that later, when switching tasks or tools, or coming back after a long break, the work carries on from the files. This file is the entry point; read it first.
>
> **Send to**: an agent taking over a project that already has code. If the work is split into several tasks, send it to the main task.
>
> **The other package**: for a new project with no code written yet, use the package for new projects: the same template, no Phase 2, and the beginning and Section 5 of this file differ.
>
> **Goal**: understand the project and how to handle the existing files, acting only once the owner has confirmed; settle the things that are hard to change later, create the files that will be needed, and stop to wait for the owner to confirm.
>
> **Not in scope**: until the owner confirms the table in Section 5, no existing file is moved, deleted, or overwritten; no code is written until the kickoff steps are finished.
>
> **Version**: which version this package is: see the top entry of `kit/CHANGELOG.md`. Which practices have really been done in this project: see `owner/PRACTICE_RECORD.md`; it is empty when the kit is released.

---

## 1. What is in this package

There is no separate overall description of the rules; they are all written in the template's files. What each file holds is in `template/AGENTS.md` Section 8.

| File | What it is | When to use |
|---|---|---|
| `HANDOFF.md` | This file: the entry point, how to use the template, the kickoff steps | Read first |
| `template/` | The template: the files the project should have once set up, with placeholders left for the project's own parts | Copied into the project at kickoff step 1, finished at step 7 |
| `phases/01_Project_Audit.md` | Phase 1 · Audit | For an existing project, check once before consolidating; later, use it as a regular review |
| `phases/02_Optimization_and_Consolidation.md` | Phase 2 · Consolidation (only in the package for existing projects) | After confirmation point A of the audit |
| `phases/03_Final_Verification.md` | Phase 3 · Final verification | Before every release |
| `phases/04_Handover_and_Reuse.md` | Phase 4 · Wrap-up | When the first version is done and the project moves to maintenance |
| `phases/05_Recalibration.md` | Phase 5 · Recalibration | When the project has become messy again, or when picking it up after a long break |
| `owner/` | The five files for the owner: quick reference, glossary, owner profile, practice record, carry-over list | For the owner to read; copied into the project at kickoff step 1 |
| `LESSONS.md` | Lessons | When you want to know why a rule is the way it is |
| `kit/` | Generator prompt and changelog | When updating the kit |

- Phase 3, 4, and 5 don't go in order; send them to the agent only when they are needed.
- Keep the whole package outside the project folder, out of the repository; keep it after setup too: later phase guides, and filling in the full set, both come from it.
- Every `.md` meant for people has a `.docx` of the same name beside it, for the owner to read; the content is the same, and the `.md` is the one that counts. `template/` and `kit/` have only `.md`.
- License: the `LICENSE` at the top level of the zip file, CC BY 4.0. Projects built from this package need no attribution in their files; if you share this package itself, as is or changed, give attribution.

## 2. Choosing one of the three tiers

The template is a single set; both tiers that create files come from it.

| What kind of project | What to create | Kickoff steps |
|---|---|---|
| A one-off small script | Nothing; `template/AGENTS.md` 6.1 still applies | Not needed |
| A small tool for your own use | The minimal set: `AGENTS.md` and `dev-docs/STATUS.md` (`owner/` is copied as usual) | Every step; where it says "With the minimal set", do what that sentence says |
| A project that will go to others | The full set | Every step |

- If unsure which tier, ask one question, "will it ever go to other people?": if yes, create the full set.
- Which files to take and which places to delete with the minimal set is in Section 4; if it is later going to others, fill in the full set as in Phase 2 Section 0 item 7.

## 3. Structure diagram

Once the full set is set up, the project folder looks like this. Folder names can be changed to suit the project; the levels and the division of work stay the same.

```text
project folder/
├── AGENTS.md                 Main rules for agents  [must-read]
├── STANDING_INSTRUCTIONS.md  Copy of the standing instructions; the original is in the tool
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
│   ├── RECEIVED_FILES.md     Files the owner has handed in
│   ├── keep-lists/           Each task's keep-list
│   └── ...                   Other folders only when needed; their names go in README.md
├── tools/                    Counting and check scripts
├── owner/                    The five files for the owner; agents don't read them day to day
└── (source folder)/          Only files that will be released; everything above is outside it
```

The two marked [must-read] are read at the start of every task, and together they have a limit; the others are read only when needed, and when to read each is in `AGENTS.md` Section 8.

## 4. How to use the template

1. **Copy into the project**: once kickoff step 1 has made clear which tier, copy the files that tier needs from `template/` into the project, with the levels as in Section 3; what the later steps ask about is written into these files on the spot.
2. **Replace the placeholders**: replace every `` `<…>` `` in backticks with this project's content, and leave no angle brackets in the files (except the example in `owner/CARRY_OVER.md` Section 3) and no empty cells in the tables filled in at kickoff. Write the owner the way the owner wants to be called, not by their real name; for computers, write only the kind and the system, not the computer's name.
3. **Remove the optional sections that are off**: a section whose heading ends with "(optional: …)" and that is off in the switch table (`dev-docs/MAINTENANCE.md` 1.2) is deleted whole, together with the words elsewhere that point to it, and section numbers stay as they are; its row in the switch table stays, saying "off".
4. **Delete the fill-in notes**: lines starting with "> Fill-in note:" are deleted once done. The rules are all in the main text, so nothing is lost.
5. **Copy the hard rules as they are**: `AGENTS.md` Section 6 is fixed wording; copy it as it is and only replace the placeholders.
6. **Pointer files for tools**: for a tool that recognizes another file name, first check it against the tool's documentation, then create a pointer file that only points to `AGENTS.md`, with no rules in it; add a row to `AGENTS.md` Section 8.
7. **Standing instructions**: replace the placeholders in the full text of `STANDING_INSTRUCTIONS.md` Section 1, and ask the owner to paste it into the place in the tool that comes with every conversation. The original is in the tool, and this file is a copy; for a tool without such a place, do as the beginning of this file says.
8. **The owner's five files**: copy `owner/` into the project, so that agents can update the owner profile and the practice record; the owner profile is filled in at kickoff step 2 (6.2).

**With the minimal set**:

- Copy only `AGENTS.md`, `dev-docs/STATUS.md`, and `owner/`.
- In the two files, delete each sentence or half-sentence that points to files only the full set has; the rule itself stays (there are 6 such places in `AGENTS.md` Section 6).
- The few things only the full set has go here: decisions one line each, at the end of `AGENTS.md` Section 5, with one sentence on why; things waiting for the owner to decide in `dev-docs/STATUS.md` Section 3; keep-lists under that item in STATUS Section 2; the to-do list in STATUS Section 1, and when there are many items, only one line pointing to the problem list in the audit report; no dev log.
- For the standing instructions, paste only items 1, 2, and 6 of `template/STANDING_INSTRUCTIONS.md` Section 1, and create no copy. If the tool has no such place, write these items at the very top of `AGENTS.md`; if new conversations don't read `AGENTS.md` by themselves, tell the owner to start every new conversation with "read AGENTS.md first".
- The "change of owner" sentence in `AGENTS.md` Section 2: keep it if more than one person may touch the project, and delete its pointer.
- In the table in `AGENTS.md` Section 8, keep only the first two rows and the rows for the source folder and `owner/`; delete `dev-docs/STATUS.md` Section 4 whole.
- Numbers are written in place, following the fill-in notes in the two files.
- The three optional items `AGENTS.md` 6.9 to 6.11: keep 6.9 for projects that store users' things or change users' files, 6.10 for those that use other people's data, assets, or code, 6.11 for those that use outside services, and delete the others; if unsure, ask the owner.

## 5. Reworking an existing project

Before the kickoff steps (Section 6), do these steps first:

1. **Read through, read-only**: code, documentation, existing rule files, notes, and records; create nothing, change nothing, delete nothing.
2. **Say what you understand**: tell the owner in a few sentences what the project is, where it stands, and which rule files and notes there are.
3. **Ask only what can't be found**: don't ask what the files show; ask everything at once, numbered, with options where they can be given, and with a suggestion. The first question of kickoff step 1 (6.1) is asked here too.
4. **If the code has no separate source folder**: first ask the owner whether to move the files that will be released into a source folder, or to put the rules and notes into a folder outside the repository; nothing is moved until that is decided (`AGENTS.md` 6.2).
5. **Make a table**, saved as `notes/OLD_TO_NEW.md`: against the template, one row for each existing rule file and note, with two columns: where the content goes (keep, merge into which template file, turn into a pointer); what happens to the old file (keep, archive, clear; details as in Phase 2 Section 0 item 4). For each piece of content, say whether the owner said it, it was seen in the files, or it is a guess. Don't start a separate set.
6. **Wait for the owner to confirm the table**, and act only according to it; nothing outside the table is moved, deleted, or overwritten. The table is carried out in Phase 2; until then, where the old and new rules conflict, stop and ask.
7. **The smallest set can come first**: create the two must-read files first, then send Phase 1 (audit) and Phase 2 (consolidation, following this table); when to create the full set is the owner's call. `notes/audits/` is created on the spot when needed. The limits of the two must-read files are first marked "provisional", and set as in Phase 2 2A item 7.

Then start the kickoff as in Section 6; for steps whose answers are already in the files, only check, don't ask again. Once step 9 is confirmed, send Phase 1 and Phase 2 as in item 7. The practice record copied in at kickoff step 1 (`owner/PRACTICE_RECORD.md`): the agent first fills in its "Status" column from what the project already does, and it counts only once the owner confirms.

## 6. Kickoff (Phase 0)

Kickoff settles only two kinds of things:

- Things that can't be changed later, or are costly to change: personal information and keys stay out of the repository, commit authorship, how the repository is set up, whether it will become public later, the privacy baseline, the project's public name, identifiers, and accounts (`dev-docs/PRIVACY.md` Section 2).
- Things needed before the first line of code: which tier, where the work happens, which things the agent may do on its own, what the first version does, the most basic verification, and rolling back.

Everything else uses the defaults for now, marked "provisional" in the tables; it isn't asked at kickoff, and is settled at the first review (6.9). Keep the questions the owner must answer on the spot as few as possible: where a suggestion can be made from the project profile, make it, and the owner changes only what they disagree with.

### 6.1 Step 1 · First ask which tier

- First ask the owner whether another project has used this kit before, and whether there is a carry-over list. If there is, use it as in `owner/CARRY_OVER.md` Section 2; if there isn't and that project is still around, the owner can send `owner/CARRY_OVER.md` to that project's agent to have one written, or bring only the filled-in owner profile.
- Ask the owner which tier as in Section 2 and where the project lives; once clear, copy the files as in Section 4.
- Fill in the tool capability table (`dev-docs/MAINTENANCE.md` Section 2), following that section's fill-in note.
- Ask the owner where changes are made, where to build and test, and where to install and try it out, and write it into `dev-docs/MAINTENANCE.md` 2.1.
- With the minimal set: don't fill in the table; tell the owner what the tool can and cannot do, according to its documentation; where the work happens goes in `AGENTS.md` Section 5.

### 6.2 Step 2 · Project profile

- Fill in the project profile (`dev-docs/MAINTENANCE.md` 1.1). First ask the two privacy-baseline questions (`dev-docs/PRIVACY.md` Section 1), and at the same time ask how the owner plans to check the kind of words only the owner knows; this can be marked "provisional" for now (`dev-docs/PRIVACY.md` Section 3).
- Fill in the owner profile (`owner/OWNER_PROFILE.md`) following its fill-in notes.
- From the profile, draft the switch table (`dev-docs/MAINTENANCE.md` 1.2) and the delegation table (Section 3 of the same file), and give them to the owner to choose from in one go, each row with a suggestion. For delegation, first ask clearly about operating the owner's computer remotely and how many tasks run at once. Ask at the same time whether to split the work into several tasks (`dev-docs/TASKS.md` Section 5). Write the choices into the tables on the spot.
- With the minimal set: ask only for the privacy baseline, and write it into `AGENTS.md` Section 1; fill in the owner profile all the same; settle the optional hard rules as in Section 4.

### 6.3 Step 3 · What the first version does

- Before settling it, ask the owner whether to research similar products and projects outside first (`dev-docs/WORKFLOW.md` Section 3 item 2). When converting an existing project, this goes into the first audit (Phase 1 Section 2).
- Settle with the owner: what the first version does and nothing more, what counts as done, and what it doesn't do. Then list a rough route: start from the simplest, and what may be added step by step later; it doesn't need detail and can change later. Write it into `dev-docs/TODO.md` Section 1.
- Things in the route that will become many (languages, platforms, kinds of users, file formats, and the like) are built as "one of many" from the first version (`dev-docs/DESIGN_RULES.md` 1.8).
- With the minimal set: write it into `dev-docs/STATUS.md` Section 1.

### 6.4 Step 4 · Choosing the technology

- Give options and a suggestion; the owner chooses. Before choosing, first check whether something ready-made can be used directly or learned from (licenses as in `template/dev-docs/ARCHITECTURE.md` Section 3). Compare one more thing: whether the agent can build, run, and test it on its own.
- With a user interface, the chosen technology must be able to keep the part that computes things separate from the interface (`AGENTS.md` Section 5); only what needs human eyes or ears is left to the owner.
- Names, identifiers, and accounts that are hard to change once set: explain them first as in `dev-docs/PRIVACY.md` Section 2, then choose; don't just use what the tool fills in automatically. Those that can't be decided now are explained too, with a note of by when they must be decided.
- Write the choices into `AGENTS.md` Section 5, the hard-to-change names and accounts into `dev-docs/MAINTENANCE.md` Section 11, and why they were chosen as a decision (`dev-docs/DECISIONS.md`).
- With the minimal set: all three go into `AGENTS.md` Section 5 (decisions as in Section 4).

### 6.5 Step 5 · Verification and rolling back

- Settle the most basic verification (how to make sure nothing broke after each change) and how to roll back when something goes wrong, and write them into `dev-docs/WORKFLOW.md` Section 4. How many tiers, which kind of change gets which tier, and how often to do a full one: use the defaults for now, marked "provisional".
- Tests and trials don't touch the owner's real data, accounts, and settings (`AGENTS.md` Section 7): use made-up data and a separate place to store it, not just a sentence saying "don't touch it". Where only the real thing will do, ask the owner first; for outside services, do the real tests as in `dev-docs/DESIGN_RULES.md` Section 3.
- With the minimal set: write it into `AGENTS.md` Section 5, one line for verification and one for rolling back.

### 6.6 Step 6 · Commits and repositories

- Start committing on the first day; from the start, commit authorship uses an identity that reveals no personal information (following the privacy baseline), and the repository holds only the source folder: rules, notes, `owner/`, and `tools/` are outside it and don't go into the repository (`AGENTS.md` 6.2), and their backups follow `dev-docs/MAINTENANCE.md` Section 8. What the owner has to do on their own computer (installing version control, setting the authorship) is written as step-by-step commands for that computer's system.
- Ask the owner "will this project's code ever be public?", and set up the repositories by the answer: not public, one private repository; possibly public, two: the private working repository for commits, testing, and backups, and the public one getting content only at release; public from the start, one public repository, held to the public standard from the first commit. A project that won't be public can also have two, one for testing and one official; whether to split is the owner's choice.
- With two, how to release and how versions correspond follow `dev-docs/MAINTENANCE.md` Section 9; the working task can write a handoff file, and the release task syncs according to it.
- Even if the working repository is only made public for a while, check its whole history as in `dev-docs/PRIVACY.md` Section 3 before making it public.
- With the minimal set: write it into `AGENTS.md` Section 5.

### 6.7 Step 7 · Creating the files

- Fill in the files from the template by tier (Section 4); the rules and notes are all outside the source folder (`AGENTS.md` 6.2). Fill in six tables: places where things pile up, dated items, backups, delegation, limits and "how much to keep", hard-to-change names and accounts (`dev-docs/MAINTENANCE.md` Sections 10, 6, 8, 3, 4, 11). With the full set, the copy of the standing instructions (`STANDING_INSTRUCTIONS.md`) and the tool-switch table (`dev-docs/SWITCHING.md` Section 1) are also created at this step.
- Command catalog (`dev-docs/WORKFLOW.md` Section 2): the basic kinds follow the template; those only this kind of project has are proposed by the agent from the project profile and decided by the owner; once built, show it to the owner once.
- Write the counting script and the rule-check script as in `dev-docs/MAINTENANCE.md` Section 5 (the template doesn't include them), run them once, and save the first set of counts.
- With the minimal set: no tables, no scripts.

### 6.8 Step 8 · Load check

- Open a new task and run a load check (`template/dev-docs/TASKS.md` Section 1; the minimal set does it the same way). Add whatever couldn't be answered to the two files, and say in the report what was added.
- A new task starts from the files, not from the memory of the previous conversation. Ask the owner before opening one more task (`AGENTS.md` 6.5).

### 6.9 Step 9 · Stop and wait for confirmation

- Stop and wait for the owner to say "confirm"; no code. List separately in the report: what is settled now; what is provisional, and when it will be settled.
- The first review: follow the line in `dev-docs/STATUS.md` Section 1.

## 7. Reporting when done

Report as in 6.9, plus four things:

1. Which files were created, and the size of each; the total size of the two must-read files.
2. Which things are guesses that the owner needs to check.
3. Which are left empty because the owner didn't answer.
4. How each existing file was handled (only for existing projects), one per line.
