# Phase 4 · Wrap-up

> **Send to**: the agent doing the wrap-up. If the work is split into several tasks, send it to the main task.
>
> **When to use**: when the first version is done and has been released or put to use by the owner, and the project moves to maintenance. If Phase 3 was done, it ends by saying "ready for Phase 4".
>
> **Goal**:
>
> 1. **Maintenance**: whoever takes over later, and however long the gap before coming back, can carry on just by reading the files;
> 2. **Lessons**: gather what was learned this time, bring the general ones back to the kit, and make its next version;
> 3. **Clean-up**: clear away what the process left behind, so the project returns to a clean maintenance state.
>
> **Not in scope**: only documents and settings change; no code changes, no packaging, no releasing; no files are deleted directly (Section 4).

---

## 0. Working rules

1. The shared rules are in `dev-docs/WORKFLOW.md` Sections 3 and 5; only what is particular to this guide is written here.
2. Four parts, in this order: the maintenance documents (Section 1) and the lessons summary (Section 2) write different files, and can be done by two tasks at the same time; bringing things back to the kit (Section 3) waits until the lessons summary is confirmed; clean-up (Section 4) comes last.
3. Before deleting files, forgetting the tool's memory, or marking tasks as done, first list them for the owner to confirm; normally move things into the archive instead of deleting them directly (`dev-docs/CHECKUP.md` Section 5).
4. **Before starting**, the main task first lists for the owner: each file this phase will write or change, where it is, and who writes it (the documentation for users is in the repository, and is written by the task that can change it, `dev-docs/WORKFLOW.md` Section 1); and whether to split into tasks. Once the owner has decided, wait for "start".
5. With the minimal set: the project has no `dev-docs/MAINTENANCE.md`, `dev-docs/CHECKUP.md`, or counting script. Read the template files that are needed from this package's `template/`; the to-do list and the other things only the full set has go into the two must-read files, as in `HANDOFF` Section 4; the lessons in Section 2 are gathered from the end of `AGENTS.md` Section 5; what isn't cleared yet in Section 4 is listed for the owner, with no "still in use" list; the tables in Section 1 item 5 are not filled in; the first line of the recalibration record in item 8 is still written, at the end of `AGENTS.md` Section 5 (this line is a record, not rule text, so version numbers and counts are written as they are), with the size of the two must-read files counted in bytes (1 KB is 1000 bytes, and every line break counts as one byte).

## 1. Maintenance documents

One task does it, changing only documents. The aim: someone who has never been here, person or agent, can carry on just by reading the files.

1. **Documentation** (for example the repository's README and the few pages it points to), written for someone coming for the first time: what it is, who it is for, the main features; what system and tools it needs; from scratch, how to get the code, install the dependencies, apply for keys and put them in place (only how to get them, never real keys), build, run, and test; roughly what the folders look like (details in `dev-docs/ARCHITECTURE.md`); common questions. Follow it once to make sure it works, and fill in what is missing.
2. **Structure description** (`dev-docs/ARCHITECTURE.md`): check it against the current code, and change what is out of date.
3. **Changelog**: for a public release, every version has an entry (Phase 3 Section 3); fill in any that are missing. If it isn't public, ask the owner whether one is wanted.
4. **To-do list and STATUS**: the to-do list has the known problems (including those shipped with in Phase 3), ideas for later, and debts owed; STATUS has nothing in progress, and one sentence "where to pick up from".
5. **The maintenance tables** (`dev-docs/MAINTENANCE.md`): fill each one in as things are now; for anything still marked "provisional", ask the owner row by row whether to settle it.
6. **How to run it next time** (`dev-docs/RELEASE.md`, Phase 3 Sections 1 and 6): both the small set done every time and the arrangements after release are written down.
7. **Release records**: in `notes/releases/`, each version keeps only the check conclusion and the release notes, with what must be kept of the process merged into the conclusion and the rest moved into the archive (not deleted directly, Section 4). Keep the "Checks that caught problems this time" line in the conclusion: it is used next time for picking checks, and for trimming lists at checkups.
8. **The first row of the recalibration records** (`dev-docs/MAINTENANCE.md` Section 12): date, version, commit, size of the two must-read files; the "Main drift", "Rule changes", and "Packages built" columns say "baseline". This row is the baseline for the first recalibration (Phase 5).
9. **Standing instructions**: remove what applied only to the development stage, and keep what day-to-day work needs; show the owner old and new side by side. Who changes them and how to swap them: the beginning of `STANDING_INSTRUCTIONS.md`.
10. **Notes**: list what is out of date in `notes/` the way checkups do (`dev-docs/CHECKUP.md` Section 5), merged into the list of Section 4 to be decided together; the index in `notes/README.md` matches what is actually there.
11. **Owner profile**: update the one in the project (`owner/OWNER_PROFILE.md`) to match how this project went, asking the owner whether the level written there should change; at the next project's kickoff, the owner takes it along, or brings a carry-over list as in `owner/CARRY_OVER.md`.

**Confirmation**: send the owner each changed file: the path, one sentence on what changed, and what to check. The owner confirms them one by one.

## 2. Lessons summary

One task does it, only creating new files.

- Gather from `notes/lessons/` (`dev-docs/WORKFLOW.md` Section 12) into this project's lessons: `notes/lessons/SUMMARY.md`. Five parts; when they are brought back to the kit's lessons (`LESSONS.md`), each item of parts 2 and 3 goes into its kind, and parts 4 and 5 each have a matching section:
  1. What this project is, how long it took, which phases it went through (one paragraph).
  2. Practices that worked: which rules, processes, and wordings cut down rework, with examples.
  3. Costly practices and things that went wrong: which ones brought rework, rollbacks, or repeated packaging, and why. The evidence comes from the audit reports (`notes/audits/`), the dev log and the release records.
  4. What to do on day one of the next project: a list.
  5. Working with agents: what kind of request is clear; when to open a new task or hand off; how to say "what counts as finished"; when to stop and check first.
- Mark each item as applying to every kind of project, or only to this one; give evidence (file, decision number, which line of the dev log); say so where it is a guess.
- **Confirmation**: send the owner: the file path; the exact text of part 4, "what to do on day one"; how many items are marked general. Section 3 starts only once this is confirmed.

## 3. Bringing it back to the kit

First ask the owner where the kit's main copy is (for example the kit's repository), and who changes it. If the kit came from the internet and its main copy can't be reached, hand the list of what to bring back to the owner; whether to send it to the kit's author is the owner's call.

1. **List a table for the owner to decide**: one row for each thing to bring back. Five kinds are brought: the rule changes under "Bring back" in `notes/BRING_BACK.md` (those under "Not for now" are listed at the end of the whole table, so the owner can change their mind; when both sections of that file are empty, say after the table that no rule changes are listed, and if the owner wants them now, find the changed rules in the decision log, `dev-docs/DECISIONS.md`, and say that what is found there may be incomplete); general new lessons (Section 2); what this project newly did in the practice record (`owner/PRACTICE_RECORD.md`); items to add or change in the owner profile template (`owner/OWNER_PROFILE.md`) (the filled-in content isn't brought back, Section 1 item 11); "today's numbers" (`dev-docs/MAINTENANCE.md` Section 4) that this project's experience says should change. Each row says what it is, which file and section of the kit it goes back into, whether it changes an original sentence or adds a new one, and where the evidence is. The owner answers with the numbers of the rows to bring.
2. **Write them back**: rules go back into the template and `HANDOFF`, reasons and examples into the kit's lessons (`LESSONS.md`), written as in Section 1 item 7 of the generator prompt so that no one can tell which project they came from; part 1 of Section 2 (what this project is) is not brought back. First see whether an original sentence can be changed, rather than only appending. Rules are written in the template's voice: one or two sentences each, only how things are done now. Nothing particular to this project, and no personal information (`AGENTS.md` 6.1 item 2).
3. **Make the next version** (only for those who keep the kit's main copy themselves): change it per the generator prompt in the kit's `kit/`; add an entry at the top of the changelog (`kit/CHANGELOG.md`): version number, date, what changed, which lines of the practice record changed. If this task can't reach the main copy, write what the owner decided as a list to bring back to the kit, put it in `notes/`, and hand it to whoever changes the kit.
4. Pushing to the kit's repository is sending something outside the project: push only when the owner says so explicitly this time (`AGENTS.md` 6.1 item 4).

## 4. Clean-up

List, have the owner confirm, then do it; destinations follow the four kinds in `dev-docs/CHECKUP.md` Section 5. Before clearing, first check against the "still in use" list, then search for anything that still points to it; by default move things into the archive instead of deleting them directly.

1. **What the process left behind**: in-between files outside the source folder (process files of audits and checks, drafts, mock-ups, previews, folders of temporary tasks); the old notes listed in Section 1 item 10.
2. **The tool's memory**: first write what is still needed but not yet in any file into the file where it belongs; then list the entries already written into files and those that applied only to this wrap-up, and once confirmed, first copy the memory into `notes/archive/` (`dev-docs/SWITCHING.md` Section 1 step 2), then forget them. What stays is only pointers, and things that are useless outside this tool (`AGENTS.md` Section 3).
3. **Tasks**: for finished ones, first write the conversation archive (`dev-docs/TASKS.md` 4.3), then mark them done; for those still waiting, one sentence each on what they are waiting for, and the owner decides.
4. **On the owner's computer** (old backups, old installers, what `notes/LEFTOVERS.md` still lists): list them read-only, and write commands, as in "Commands for the owner" in `dev-docs/CHECKUP.md` Section 5, for the owner to run.
5. **Not cleared yet**: record them in the "still in use" list (`dev-docs/CHECKUP.md` Section 4), saying why each stays and what it takes to clear it: what hasn't been brought back to the kit yet (Section 3); the audit reports (`notes/audits/`) and release conclusions (`notes/releases/`), which recalibration compares against; this project's lessons.
6. Files with personal information that are kept (for example a review report saved as it was) don't go into handoff files or the kit.

## 5. Confirmation point D and reporting

When clean-up is done, send the owner what it finally looks like:

1. The list of files: rule files, the notes index, the documents for users in the repository, plus the "not cleared yet" items; anything more or less than in the file index (`AGENTS.md` Section 8), and why.
2. The remaining entries in the tool's memory.
3. The first row of the recalibration records.
4. One sentence: how to carry on in this project from now on.

Once the owner says "confirm", this phase ends.

The first line of every progress message in this phase:

```text
[task name] Phase 4: done / stuck / waiting for confirmation
```

Below it, write in the format of `dev-docs/WORKFLOW.md` Section 5; lines with nothing in them say "none".
