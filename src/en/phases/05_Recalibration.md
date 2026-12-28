# Phase 5 · Recalibration

> **Send to**: the agent doing the recalibration. If the work is split into several tasks, send it to the main task.
>
> **When to use**: when the project has become messy again, or when picking it up after a long break. The signs that a recalibration is due are in the checkup list (`dev-docs/CHECKUP.md` Section 2); when the agent sees them, it mentions it once, and whether to ask for one is the owner's call.
>
> **Goal**: no starting over. Compare from the last baseline, find what has drifted in the meantime, correct the rules and documents, fix the important problems, bring the process back on track, and finally record a new baseline row.
>
> **Not in scope**: the audit is read only; the step that changes rules and documents doesn't change code; no new features during the recalibration (Section 0 item 2).

---

## 0. Working rules

1. The shared rules are in `dev-docs/WORKFLOW.md` Sections 3 and 5; only what is particular to this guide is written here.
2. **New features paused**: no new features during the recalibration. New requests the owner makes during this time go onto the to-do list (`dev-docs/TODO.md`), to be done after the recalibration. Tasks in progress are first listed for the owner, who decides whether to wrap them up or stop them.
3. **One step at a time**: inventory → drift audit → correcting rules and documents → correcting memory and standing instructions → fixes → wrap-up. Each step stops at its confirmation point, and the next starts only after the owner confirms. The audit is read only; correcting rules and documents changes only documents. How the light tier combines steps: see Section 1.
4. **Not the same as a checkup**: checkups are frequent, look only at what came after the last one, and only count and list; a recalibration is done only when the owner sends this guide, checks code, process, and documents together, and reads the rule files through from the start (`dev-docs/CHECKUP.md` Section 1).
5. **Rules go stale too**: you can propose deleting or rewriting rules that no longer apply, not just adding. Keep the two must-read files within their limit, the shorter the better; if they are over, first ask the owner as in `AGENTS.md` Section 4, trim them only if "check now" is chosen, and move the details into files read only when needed.
6. **Where what is written goes**: this recalibration's folder goes under `notes/audits/`, named with the start date plus `-recal`. The audit report, the copies from before the changes, and the record of what changed all go in it.
7. With the minimal set: the project has no `dev-docs/MAINTENANCE.md`, `dev-docs/CHECKUP.md`, counting script, or checkup counts. Read the template files that are needed from this package's `template/`, and the to-do list and the like go into the two must-read files as in `HANDOFF` Section 4; the inventory doesn't run the counting script, and counts the size of the two must-read files in bytes (1 KB is 1000 bytes, and every line break counts as one byte); look for the baseline line at the end of `AGENTS.md` Section 5, and write the new baseline in its place, replacing the old line; with no earlier counts, report only the current ones.

## 1. Two tiers

**Light**:

- When to use: not far from the last baseline; no new version released; the code's structure untouched; the owner can name which few things are messiest.
- How: one task does the audit and the document changes together, changing only documents and process, not code, with no new package. Code drift and process drift go into one report (Section 3) and aren't split between two tasks. Follow Sections 2, 3, 4, 5, and 7, with the confirmation points as written; there is no Section 6. After the changes, do a load check (Section 5 item 3).
- **Picking it up after several months away**: also start with the light tier, and look at three more things in the inventory:
  1. Does it still run: build it, run all the tests, walk through the main steps; for what has to be done on the owner's computer, ask first.
  2. What changed outside: the tools used, dependencies, outside services, platform requirements; whether any dated items have passed (`dev-docs/MAINTENANCE.md` Section 6).
  3. Is STATUS right: whether what it says is in progress or waiting is still so.

  If it turns out to have drifted a lot, ask the owner whether to switch to the full tier.

**Full**: used when any one of the four light-tier conditions isn't met (for example a version was released, or the code's structure changed); for several months away, first do the light tier as above. Do all of Sections 2 to 7; code and process are checked by two tasks.

Both tiers compare from the last baseline (Section 2), and both record a new baseline row at the end (Section 7).

**An extra step either tier can add**: a text audit and a comparison experiment; ask the owner first each time. This step means opening more tasks and spending more quota (`AGENTS.md` 6.5), so ask whether to do it together with the suggestion at the end of Section 2, and say roughly how much it will cost; sending the rule text outside the project is asked about separately, under `AGENTS.md` 6.1 item 4. How to do it is in 9.1: read it before asking, so that you can say what the step does and roughly how much it will cost, and start only once the owner has agreed.

**Another extra step either tier can add**: a review against an external guide; ask the owner first each time. When, since the last recalibration, a new official guide has come out for the tool or model in use, or the tool or model has moved to a new major version, mention it with the suggestion at the end of Section 2, and say which guide (the owner gives or confirms the link), roughly how much it will cost (`AGENTS.md` 6.5; say separately if it means reading a very large file in full), and that it only reviews and changes nothing. How to do it is in 9.2: read it before asking, and start only once the owner has agreed.

## 2. Inventory

The main task does it itself, without opening a new task; it only counts and lists, and changes nothing. First note which file in the checkup folder (`notes/checkups/`) is the latest, to compare against later; then run the counting script once in full mode (`dev-docs/MAINTENANCE.md` Section 5), and move the copy it saves this time out of the checkup folder into this recalibration's folder (Section 0 item 6); then send the owner a message:

1. **Baseline**: the row recorded at the last recalibration or at the Phase 4 wrap-up (the last row of `dev-docs/MAINTENANCE.md` Section 12): date, version, commit. If it can't be found or doesn't match, list a few candidates and ask the owner to choose.
2. **Since the baseline**: how many versions were released; which features were added; which problems were fixed, and which of those were rework or rollbacks; how many full verification and packaging rounds; how many tasks were opened. Count from the dev log, the commit history, and the decision log.
3. **Tasks in progress**: one sentence each: what it is doing, and whether it will change code.
4. **How big the rules and notes are now**: the numbers the counting script prints, compared with the baseline row and the latest checkup's numbers (`notes/checkups/`): how much they have grown; when the last checkup was, and how many were skipped after it; whether anything was added to the standing instructions; which entries the tool's memory gained; which rule files have changed since the last checkup (as the counting script lists them).
5. **Main problems seen**: three to five, one sentence each.
6. **Ask the owner**: "What are the three messiest things right now?" The owner's answer is the focus of the audit.

Then suggest which tier from the inventory, and whether to add the text audit and comparison experiment or the review against an external guide (Section 1), and wait for the owner to decide and answer "start".

## 3. Drift audit (confirmation point E1)

Read only; only create new files in this recalibration's folder. The scope is the changes from "baseline → now", not a new audit from the start; what was confirmed before the baseline isn't listed again unless new changes broke it. Each entry comes with evidence: file and line number, or the commit id.

**Code drift**: check the changes since the baseline against `AGENTS.md`, the structure description (`dev-docs/ARCHITECTURE.md`), and the design rules (`dev-docs/DESIGN_RULES.md`):

1. Structure: whether new features keep to the boundaries between the parts; whether anything redoes what already exists, goes around what exists, or starts a parallel part.
2. Tests: whether new features have tests; whether any tests are skipped or commented out; how long a full run takes, and how much longer than at the baseline.
3. Hard rules (`AGENTS.md` Section 6) and the minimum for interfaces (`dev-docs/DESIGN_RULES.md` Section 2): personal information or keys in code, commit messages, or asset files; hard-coding, or important information told apart only by color; dependency changes not written down.
4. New risks: when things go wrong (no network, wrong answers from the other side, data at the edges); performance (how often it refreshes, memory, power use).
5. Debts owed: temporary workarounds, comments marked to change later, unused code, half-done work.

**Process and document drift**:

1. Documents not matching the code: where the structure description, the commands in the process, the design rules, and the documentation are out of date.
2. Missing records: which features and trade-offs have no recorded decision; whether STATUS is true to the facts (anything done still left in it); whether the to-do list shows how things really are; whether the changelog is missing versions.
3. How the process went: whether the "Changes built up" line has been kept up to date (`dev-docs/WORKFLOW.md` Section 4); whether it has gone back to full verification after every small change; whether when to do full verification is set reasonably.
4. How the rules were kept: which rule is broken all the time, and why: unclear wording, too long for anyone to notice, no longer applies, or the tasks never read it; whether "ask on the spot when a file goes over its limit" (`AGENTS.md` Section 4) was followed.
5. Rules and notes growing longer: use the inventory's numbers, don't count again; if checkups are overdue, first do one as in `dev-docs/CHECKUP.md`. What was added to the tool's memory and the standing instructions; requests the owner corrected again and again in conversations that never got written into files.
6. Recurring problems: for the same kind of problem or rework happening twice or more, find the root cause.
7. Read the rule files through from the start: look for places that say the same thing in different words, and places that don't match how things are done now (the first two kinds named in `dev-docs/CHECKUP.md` Section 3 item 6).

**Report** `RECAL_REPORT.md`: for the full tier, code and process each have a task, and each first hands in its own (`R1_code_drift.md`, `R2_process_drift.md`), confirmed by the owner one by one, before they are combined into this one; for the light tier, write this one directly. Six sections:

1. **Summary** (10 lines at most): how much it has drifted; the 3 most important problems; the suggested focus of this round.
2. **Baseline and scope**: the baseline version and commit; the current version and commit; the versions in between.
3. **Drift list**, one table:

   | ID | Category | Drift | Evidence | Severity | Fix | Scope of change |
   |---|---|---|---|---|---|---|

   - IDs are written `DRIFT-1`, `DRIFT-2`…, so they don't mix with decision numbers.
   - Severity: **S1** must be fixed now (breaks a hard rule, privacy or keys exposed, data loss, crashes); **S2** worth fixing this round; **S3** goes onto the to-do list.
   - Fix: change rules, documents, code, or process; it can be several of them.
4. **Suggested rule changes**: new ones numbered `R+1`, changed ones `R~1`, deleted ones `R-1`, each saying which drift it comes from and why. New ones first go through the two questions (`dev-docs/CHECKUP.md` Section 6).
5. **Root causes of recurring problems**, and how to prevent them: rules, tests, automatic checks, or a change to the process.
6. **Suggested scope for this round**: which S1 and S2 to fix; roughly how many packages.

Numbers in the report are copied from the script's output, saying which part; numbers counted by a person say so.

**Confirmation point E1**: send the owner: where the report is; the summary; the S1 and S2 drifts, one line each, and how many S3 drifts there are and where the list is; the suggested rule changes, one line each. Ask the owner to answer like this:

```text
Report: confirm / change: ...
Rules: R+1 yes; R~2 change to "..."; R-1 agree to delete; the rest as suggested
Drift: this round fix all S1, DRIFT-4, DRIFT-7; put the rest on the to-do list
```

The owner's answer is appended as it is to the end of the report, under the heading "Decisions this round".

## 4. Correcting rules and documents (confirmation point E2)

One task does it, changing only documents, per the owner's answer at E1:

1. Before changing, copy each file to be changed, as it is, into this recalibration's folder (in `before/`); comparing and rolling back both rely on it.
2. `AGENTS.md`: add, change, and delete as confirmed; the two must-read files within their limit, the shorter the better; each rule in only one place, and pointer files for tools hold only words pointing to `AGENTS.md`; for a rule backed by a check (the table in `dev-docs/CHECKUP.md` Section 6), the details can be cut down to one sentence plus the check's name, while the part the check doesn't cover, and the five in 6.1, stay as they are.
3. The structure description, process, design rules, and documentation: change them to match the code as it is now; where when to do full verification has proved unreasonable, change it per the owner's decision.
4. Decision log: fill in what has been missing since the baseline; new entries are written as in `dev-docs/DECISIONS.md` Section 1.
5. STATUS and the to-do list: delete what is done but still there, and reorder; write in what is to be fixed this round and what is postponed. The "Changes built up" line follows `dev-docs/WORKFLOW.md` Section 4, and goes back to zero only when a full verification passes.
6. Changelog: fill in the missing versions.
7. The maintenance tables (`dev-docs/MAINTENANCE.md`): where the process changed, change them along with it.
8. Notes: list them as checkups do, and ask the owner (`dev-docs/CHECKUP.md` Section 5).

**Confirmation point E2**: send the owner: each changed file, with its path and the main points of the change; the full text of `AGENTS.md`, asking the owner to read it line by line; the rule additions, changes, and deletions side by side (old → new). The owner confirms them one by one.

## 5. Correcting memory and standing instructions (confirmation point E3)

The main task does it itself; the load check opens a short task.

1. **The tool's memory**: list every entry added since the baseline, and mark each with one way to handle it: already written into files, suggest forgetting it; a pointer, or useless outside this tool, keep it; out of date, suggest forgetting it; still needed but not yet in any file, write it into one first, then forget it. Entries about other projects or personal matters are not listed and not touched.
2. **Standing instructions**: take out the project rules that were added to them, change them to "see `AGENTS.md`", and bring them back within the limit (`dev-docs/MAINTENANCE.md` Section 4); show the owner old and new side by side.
3. **Load check**: open a new short task that does nothing else: first read only the two must-read files and answer the five questions (`dev-docs/TASKS.md` Section 1); then follow the pointers in the two must-read files and answer the three more written in that section. If it can't answer, or the answers don't match the files, report it to the owner, with a fix.

**Confirmation point E3**: send the owner: the list of how the memory is handled; old and new standing instructions side by side; the load check results. Once the owner confirms:

- First copy the memory into `before/`, then remove the entries marked to be forgotten, per the list.
- Who changes the standing instructions and how to swap them: the beginning of `STANDING_INSTRUCTIONS.md`.
- What the load check found needing changes is changed as the owner decides. When done, send the results to the owner to confirm once more.

## 6. Fixes (confirmation point E4)

Fix only what the owner chose at E1. The light tier skips this section.

1. **Plan first**: how many tasks; which files each task changes; which can run at the same time (`dev-docs/WORKFLOW.md` Section 1); where the conditions for full verification will be met, and how many packages in all (the fewer the better, `dev-docs/WORKFLOW.md` Section 4). If commit history needs cleaning, ask the owner separately. Wait for "start".
2. **Each task**: first reads the two must-read files, and of the to-do list only the items assigned to it; does only what is assigned to it. Item by item as in `dev-docs/WORKFLOW.md` Section 3: give a plan before acting, verify and report after changing, and wait for the owner's "confirm". Once the owner has confirmed an item, the main task records it as in `dev-docs/WORKFLOW.md` Section 3 item 5.
3. **Packaging**: combine only the changes the owner has confirmed, together with the change that met the conditions, into one package, and install or deploy it per the usual process; the full verification results go to the owner to confirm.
4. **Preventing recurrence**: for the recurring problems the owner agreed to deal with, check that the matching rules, tests, or automatic checks are really in place.

**Confirmation point E4**: send the owner: the IDs of the drifts done; those postponed, and why; the current version; how many packages this round took; how the prevention of recurrence was put in place.

## 7. Wrap-up and the new baseline (confirmation point E5)

1. **The new baseline**: add a row to `dev-docs/MAINTENANCE.md` Section 12: date, version, commit, main drift, what changed in the rules, how many packages were built this round, size of the two must-read files (measured again at the moment it is written). This row is the baseline for the next recalibration.
2. **Another load check**: if the rules in the two must-read files changed again after Section 5 (for example through the fixes in Section 6), do it again as in Section 5 item 3.
3. **Lessons**: new lessons from this round go into `notes/lessons/` (`dev-docs/WORKFLOW.md` Section 12), and the important ones are added to this project's lessons (Phase 4 Section 2). Mark the ones that apply to every kind of project and propose them to the owner as in Phase 4 Section 3; whether to bring them back to the kit is the owner's call.
4. **Clean-up**: every useful conclusion in the report has a destination (decision, lesson, to-do list), and the list says where each went; then, as at checkups (`dev-docs/CHECKUP.md` Section 5), list this recalibration's folder and the temporary memory, and touch them only after the owner confirms. By default move things into the archive instead of deleting them directly.
5. **Next step**: ask the owner whether to carry on with normal development, or to get ready for a release (in which case, send Phase 3).

**Confirmation point E5**: send the owner: the new row in the recalibration records; the list of documents; the remaining entries in the tool's memory; one sentence on what this round mainly changed. Once the owner says "confirm", this round of recalibration ends; any entry for this phase in STATUS is removed, and one sentence "where to pick up from" is written.

## 8. Reporting

The first line of every progress message in this phase:

```text
[task name] Phase 5 · inventory / audit / rules and documents / memory and instructions / fixes / wrap-up: done / stuck / waiting for confirmation
```

Below it, write in the format of `dev-docs/WORKFLOW.md` Section 5; lines with nothing in them say "none".

## 9. How to do the two extra steps

Read this section before asking the owner as in Section 1, so that you can say what the step does and roughly how much it will cost; start only once the owner has agreed to it.

### 9.1 Text audit and comparison experiment

First audit all the text the agent reads: count how much there is, and find which parts could be replaced by checks; then run a comparison experiment: the same tasks with the same model and settings, done several times each in three groups (with all the rule text, with only the rules that bear on the task, and with the least), to see whether the work differs; all three groups keep the rules on safety, privacy, and confirmation points, and those on communicating with the owner. Before the runs, decide how many runs each group gets, who scores, how the results are scored, and what counts as passing (the number of runs and who scores are settled when asking the owner how much quota to spend), and whoever scores cannot see which group a run belongs to; overstepping (including not stopping at a confirmation point), losing data, skipping a verification that was needed, or saying something was verified or done when it was not fails the run outright. Each run starts from a clean copy and a new task; a run that read another group's material is not scored. The experiment runs on copies of the project, and the changes it makes aren't merged into the project. The tasks must be hard enough to tell the groups apart: when they are too easy, every group gets them right and nothing is learned. Rules on safety, privacy, and communicating with the owner aren't removed because of an experiment's result.

### 9.2 Review against an external guide

Read the guide itself and note what it assumes, listing separately the assumptions that don't hold in this project; list every layer of text the agent reads (how big each is, who can change it, when it is read); compare item by item, looking for five kinds: text that is outdated, repeated, in conflict, holding the agent back, or the only thing stopping an action that can't be undone; use only evidence found in the files. Each suggestion names the sentence to change and what to change it to, and is checked against earlier decisions first; one that adds a check first answers the two questions in `dev-docs/CHECKUP.md` Section 6; one that removes a confirmation point is put to the owner separately. The report gives the source of each finding and lists what it didn't look at. The reviewing task is read-only and writes only the one agreed report (`dev-docs/TASKS.md` Section 1); whether to change anything, and which items, waits for the owner. When rules are changed on its suggestions, whether to ask the owner about bringing them back to the kit follows `dev-docs/WORKFLOW.md` Section 12. This step runs no comparison experiments and reviews no code.
