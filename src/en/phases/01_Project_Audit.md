# Phase 1 · Audit

> **Send to**: the agent doing the audit. If the work is split into several tasks, send it to the main task.
>
> **When to use**: for an existing project, check everything once before consolidation (Phase 2) (Section 5 of the `HANDOFF` for existing projects). Later, use it as a regular review that checks only the changes since the last audit; when to do one is the owner's call.
>
> **Goal**: find out what the project looks like now, the process actually followed, and what problems there are, and hand in a prioritized problem list and candidate rules. For the first audit of an existing project, what is handed in is the input for Phase 2.
>
> **Not in scope**: read only. No changes to code, settings, or existing documents; no packaging, installing, or pushing.

---

## 0. Working rules

1. The shared rules are in `dev-docs/WORKFLOW.md` Sections 3 and 5; only what is particular to this guide is written here.
2. Audits use a lot of quota, so ask the owner before each one starts (`AGENTS.md` 6.5), together with the "as before, or check first and then compare" question in Section 2.
3. What is written goes only into this audit's folder: create a new one under `notes/audits/`, named with the start date; the keep-lists and conversation archives of this audit's tasks go here too; things normally recorded at once (a line in the dev log, a lesson) are also kept here during the audit, and the main task adds them to their usual place once the audit is done. No other file is changed, with only four exceptions, changed by the main task after the owner has decided: the "The project's own audit" row in the switch table (Section 2); the line in STATUS pointing to the report (Section 7); the research results (Section 2 item 7); the two lines logged in `notes/PENDING.md` when the owner answers only about the report (Section 7). Write this sentence, as it is, on every task card:

   ```text
   Only create new files in this audit's folder; don't change any other file, not even a quick fix along the way.
   ```

4. Don't copy personal information or keys into the report: for names, emails, user names, and keys that are found, write only which file and line, which kind, and how many places, not the thing itself (`AGENTS.md` 6.1 items 1 and 2).
5. Ask the owner first before any check that has to run on the owner's computer, or that needs real data or keys.
6. For template files the project hasn't created yet (for example the switch table, `dev-docs/WORKFLOW.md`), read the one in this package's `template/`. With the minimal set, the to-do list and the other things only the full set has go into the two must-read files, as in `HANDOFF` Section 4.

## 1. Two ways to use it

- **First full check**: from the beginning up to now. For an existing project, do it once before consolidation (Phase 2).
- **Regular review**: checks only the changes since the last audit; the task card says from which version or which day. The report looks the same as the first one, and sections with nothing in them say "none". A project built from scratch with the kit uses only this kind; the first one covers everything since kickoff.
- Both kinds are asked about first every time (Section 0 item 2). When someone outside the project is asked to check, they check everything from the start every time (Section 5).

## 2. Before starting

The main task does this itself, without opening a new task. First send the owner a message with these things:

1. **Versions and repositories**: the latest version now; which places the latest code is in, and whether they are the same; how many repositories there are, whether each is private or public, and whether any will become public later.
2. **Tasks in progress**: tasks still in progress or waiting, one sentence each: what it is doing, and whether it will change code.
3. **Rules and notes**: rule files, standing instructions, the tool's memory, documentation, earlier audits, and handoff files, each with its name and size in bytes; for the tool's memory, the number of entries and roughly what is in them; the total size of what every task must read at the start; how many process files there are, and where they pile up. If there is a counting script (`dev-docs/MAINTENANCE.md` Section 5), copy the numbers it prints. These are the numbers before consolidation, for Phase 2 to compare against.
4. **Four things to count, not read**: how many there are in each place where things pile up (old installers, backups, files the owner handed in, mock-ups and previews, unfinished tasks, things on the owner's computer); how many items each list that must be followed every time has; important things that exist in only one copy; dated items (certificates, domain names, services that need renewing, and the like). Write the counts into the audit report; for what the counting script doesn't count, the first checkup compares with these (`dev-docs/CHECKUP.md` Section 2).
5. **Development history**: by version or stage, one or two sentences each: what was done, how it was verified, whether there were rollbacks or rework. The checking tasks can't see the conversation history; this history is their only source on what happened before, so write it in full.
6. **As before, or check first and then compare**: if there are earlier audits or a list of known problems, ask the owner which one to choose, explaining the benefits and costs, with a suggestion.
   - **As before**: first show the checking tasks the earlier audits and known problems, and add to them. Less work; but what was missed before will most likely be missed again.
   - **Check first, then compare** (the default suggestion): first give only the facts (where the project is, what changes were made, what range to check); write down the results once the check is done, then compare them against the earlier audits and known problems, marking which are new, which were known long ago, and which were said to be fixed but were found again. What was missed before has a chance of being found; the cost is reporting more known problems, which have to be compared and marked one by one.
   - The choice is recorded in the switch table (`dev-docs/MAINTENANCE.md` 1.2); the next audit follows it, and the owner can change it at any time.
7. **Similar ones outside** (asked only for the first full check): whether to also research similar products and projects outside, as in `dev-docs/WORKFLOW.md` Section 3 item 2. It uses more quota, so it is done only if the owner agrees; the results go into `notes/research/`, with a few sentences of conclusions at the end of Section 2 of the report (Section 6).

Then propose how to split the work into tasks as in Section 4, and wait for "start".

## 3. The checklist has three layers

Every problem found comes with evidence: the file path and line number, or the commit id.

- **Layer one: checked for every kind of project**
  - Code and product (1A): structure (whether the parts are clearly separated, duplicated code, files that are too big, unused code, old ways of doing things left behind, whether names are consistent); tests (which parts have them, which important paths don't; whether any are skipped or commented out; how long a full run takes); privacy (in the source, comments, asset files, build settings, commit messages, and commit history, search for the three kinds in `dev-docs/PRIVACY.md` Section 3, each repository written up separately); keys (whether they are in code, settings, commit history, or built packages; how they are stored; whether every connection is encrypted); stability (no network, timeouts, wrong answers from the other side, empty data, time zones and daylight saving time, passing midnight, and the like); performance (for things that stay open: how often it refreshes, what it does in the background, whether memory use grows the longer it is used; for things that run once and finish: how long one run takes, how much slower it gets with more data).
  - Process and documents (1B): how it actually goes (from a request to installing the new version, every step down to the commands); repeated work (how many full packaging and install rounds were done, and how many of them were only for small changes; how many full test runs; how many rollbacks and reworks, and why each happened); what was dropped (features and practices that were added and then removed, changed direction, or were rolled back, one sentence of reason each); rules and notes (whether places repeat each other, conflict, or are out of date; which rules live only in memory or conversations and were never written into files; whether the to-do list has finished items and history mixed in; whether the process files have an index); documents (which are useful, which are out of date, which repeat; whether a structure description, how to run the tests, how to release, design rules, or a decision log is missing).
- **Layer two: particular to this kind of project**: drafted by the agent from the project profile (`dev-docs/MAINTENANCE.md` 1.1), confirmed by the owner. For example: with a user interface, check accessibility to the level turned on in the switch table (whether colors are defined in only one place, whether any state is told apart only by color, contrast, screen reader labels); for projects that store users' things, check whether updates can lose data; for projects that use outside services, check how calls are designed as in `dev-docs/DESIGN_RULES.md` Section 3, and for real tests use the owner's machine and keys, asking first. For projects that have already grown from one to many (languages, platforms, kinds of data, and the like), the first audit searches for what was written when there was only one, as in `dev-docs/DESIGN_RULES.md` 1.6, and then looks for hard-coding with the list in 1.9.
- **Layer three: the owner's own requests**: before starting, ask the owner whether there is anything to check specially; what is in the owner profile (`owner/OWNER_PROFILE.md`) is used as the suggestion.

## 4. Splitting the audit into tasks

- **1A · Code and product**: done where the latest code is (where, and why, goes in the proposal). Input: all the code, the commit history, the list of dependencies, the tests. Checks the code and product part of Section 3, and the parts of layers two and three that concern code. Hands in `1A_code_audit.md`.
- **1B · Process and documents**: input: the development history from Section 2; the commit history; the rule files; the full text of the standing instructions and the tool's memory (pasted to it by the main task; if the memory also holds other projects or personal matters, only the entries about this project); documentation; the list of backups and installers. Checks the process and documents part of Section 3, and the rest of layers two and three. Hands in `1B_process_audit.md`.
- 1A and 1B write different files and can run at the same time; how many tasks at once follows the delegation table (`dev-docs/MAINTENANCE.md` Section 3).
- When 1A and 1B are each done, send the owner these things: the file path; the number of problems by priority; the facts most in need of the owner's check (for example the order of events in the development history, whether a problem holds up). The owner confirms them one by one; where something is wrong, the original task fixes it and gives it to the owner to confirm again. 1C starts only when both are confirmed.
- **1C · Summary**: combine the two into `AUDIT_REPORT.md`, laid out as in Section 6; 1A and 1B are kept as evidence.
- Without splitting into tasks, one task does 1A, 1B, and 1C in that order, each confirmed before the next. If "check first, then compare" was chosen, the earlier audits and known problems are brought out for comparing only after 1A and 1B are both confirmed; this protects only 1A: known problems already written in the files 1B has to read are marked in the report "read, not found by checking".

## 5. Asking someone outside to check

- When an agent or person from outside the project is asked to check, write the instructions as in `dev-docs/TASKS.md` Section 7: treat them as a blank sheet, write in detail, and don't include our views. It uses more quota, so ask the owner first.
- The report they hand in goes into this audit's folder; 1A and 1B don't see it until they are finished, and at 1C it is compared item by item and merged in (`dev-docs/TASKS.md` Section 7): delete nothing; list separately, with reasons, what you think isn't a problem, and the owner decides.

## 6. The report and the list for the owner

`AUDIT_REPORT.md` has ten sections:

1. **Summary** (10 lines at most): how things are overall; the 3 most important problems; what is suggested to do first next.
2. **What the project looks like now**: which features there are; how many parts, and what each does; the languages, frameworks, and dependencies used (with versions); how building, testing, packaging, installing, and releasing are actually done. If research was done, a few sentences at the end: how similar ones outside do it and what can be borrowed, pointing to the file in `notes/research/`.
3. **Development history**: a table (version or stage, what was done, how it was verified, whether there was rework); the counts of repeated work.
4. **What was dropped and rolled back**.
5. **Problem list**, one table:

   | ID | Category | Problem | Evidence | Priority | Size of change | Risk | Suggested fix |
   |---|---|---|---|---|---|---|---|

   - IDs are written like `P1-1`, `P2-3`; the first part is the priority. Categories: code structure, development process, tests, documents and rules, privacy, security, accessibility, stability, performance.
   - Priority: **P1** must be fixed before anything goes out: personal information or keys exposed, data lost, crashes, important information told apart only by color; **P2** worth fixing, with clear benefits; **P3** can be fixed or left. Whether personal information in the commit history counts as P1 depends on whether that repository will become public.
   - Size of change: roughly how many files it touches. Risk: what the change could break.
6. **What the rules and notes look like now**: for each place, one sentence on what it holds; what repeats, conflicts, or is out of date; a size table (bytes for each file, the total size of what must be read), to compare against after consolidation.
7. **Candidate rules**, numbered `R1`, `R2`…, in three groups: hard rules; how to change, how to verify, when to package; things not to do (from the reasons for what was dropped and reworked). Each says which problem or which rework it comes from. Each first goes through two questions (`dev-docs/CHECKUP.md` Section 6): can this mistake be blocked by how the work is done; is the cost high when it goes wrong. What can be blocked by how the work is done is written as "change the way of working", and what wouldn't cost much isn't listed; what a test or a check can catch is written as "add a test or a check", not as a rule; each one that stays says when it can be removed.
8. **Unfinished work** (known problems are in Section 5).
9. **Scope of the next step**: which P1 and P2 problems are suggested for fixing; how to split them into batches; roughly how many full packaging and install rounds it will take (the fewer the better).
10. **Appendix**: problems really fixed don't go into Section 5; record one line for each here, saying which version fixed it. Problems known long ago that are still there go into Section 5 all the same, with a priority like the others, and their "Problem" cell starts with "Known long ago". This applies with both "as before" and "check first, then compare".

**What counts as done**:

- This audit's folder has `1A_code_audit.md`, `1B_process_audit.md`, and `AUDIT_REPORT.md`, and nothing elsewhere has changed apart from the four exceptions in Section 0 item 3. Each task says in its report how it proved this: with version control, paste the list of changes it shows, and for what is outside the repository (rules, notes, `owner/`) also list the files and their checksums; without it, list the files and their checksums. Compute the checksums once before starting and save them, and again when done, with the same algorithm and the same tool; modification times can't be relied on and aren't used as proof.
- Every entry in the problem list has evidence.
- The beginning of the report says which version of the project it is based on.

## 7. Confirmation point A and reporting

When the audit is done, send the owner (without pasting the whole report):

1. The exact text of Section 1 "Summary" of the report.
2. The P1 and P2 problems, one line each: ID, category, one sentence, size of change; how many P3 problems there are, and where the list is.
3. The candidate rules, one line each: ID, one sentence.
4. The path of `AUDIT_REPORT.md`, asking the owner to read it through and check whether the facts are right and the priorities reasonable. If something needs changing, 1C changes it (`dev-docs/WORKFLOW.md` Section 5).
5. Ask the owner to answer like this:

   ```text
   Report: confirm / change: ...
   Rules: R1 yes; R2 no; R3 change to "..."; the rest as suggested
   Problems: this time fix all P1, P2-2, P2-5; put the rest on the to-do list
   ```

If the owner answers only about the report: log the rules and problems lines in `notes/PENDING.md`, and this audit counts as done; once they are answered later, do as below.

Once the report is confirmed and the owner has answered about the rules and problems:

- The owner's answer is recorded as it is at the end of `AUDIT_REPORT.md`, under the heading "Phase 1 decisions"; STATUS records one line pointing to it, and it doesn't go into the tool's memory.
- For the first audit of an existing project: tell the owner "ready for Phase 2", and don't start Phase 2 yourself.
- For a regular review: the audit ends here, and what follows goes as everyday changes: what is to be fixed goes onto the to-do list (`dev-docs/TODO.md`) per the owner's answer, and each item is changed as in `dev-docs/WORKFLOW.md` Section 3; the rules that were accepted are written into the right files as in `AGENTS.md` Sections 2 and 4.

The first line of every progress message in this phase:

```text
[task name] Phase 1: done / stuck / waiting for confirmation
```

Below it, write in the format of `dev-docs/WORKFLOW.md` Section 5; lines with nothing in them say "none".
