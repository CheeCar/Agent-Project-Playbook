# Phase 0 · Kickoff

> **Send to**: the agent setting up the project from `HANDOFF`; it isn't sent separately: read it right after `HANDOFF`. If the work is split into several tasks, the main task reads it.
>
> **When to use**: the first time the project is set up from this package. For an existing project, first finish the steps in `HANDOFF` Section 5.
>
> **Goal**: settle the things that are hard to change later and the things needed before the first line of code, create the files that will be needed, and stop to wait for the owner to confirm.
>
> **Not in scope**: no project code is written until the kickoff steps are finished (the two scripts of step 7 don't count); nothing the owner hasn't chosen is decided for the owner.

---

## 0. What kickoff settles

Kickoff settles only two kinds of things:

- Things that can't be changed later, or are costly to change: personal information and keys stay out of the repository, commit authorship, how the repository is set up, whether it will become public later, the privacy baseline, the project's public name, identifiers, and accounts (`dev-docs/PRIVACY.md` Section 2).
- Things needed before the first line of code: which tier, where the work happens, which things the agent may do on its own, what the first version does, the most basic verification, and rolling back.

Everything else uses the defaults for now, marked "provisional" in the tables; it isn't asked item by item at kickoff (the switch table and the delegation table are shown to the owner once, whole, at step 2), and is settled at the first review (Section 9). Keep the questions the owner must answer on the spot as few as possible: where a suggestion can be made from the project profile, make it, and the owner changes only what they disagree with. What will be hard to change later, or involves money or privacy, is listed separately, each with a sentence on what will be hard to change once chosen, and the owner answers them one by one; until they are answered, stop at the step that asks them instead of filling in a "provisional" choice for the owner and going on (where that step says an item may be marked "provisional" or decided later, that counts only once the owner answers so); for the kind needed before the first line of code, while an item is unanswered, the part that can't go on without the answer waits, the rest goes on as usual, and nothing is chosen for the owner; everything outside the two kinds at the top of this section doesn't wait for the owner and is marked "provisional" with the defaults. At the start of each step, tell the owner which step it is (of 9) and what it settles; move on only when everything the step writes is written. In each step, the "With the minimal set" item says only what differs from the items above it (what isn't created, where things are written instead); what it doesn't mention is done as above.

## 1. Step 1 · First ask which tier

- Before asking which tier, ask the owner whether another project has used this kit before, and whether there is a carry-over list or a filled-in owner profile. If there is, use it as in `owner/CARRY_OVER.md` Section 2; if there is neither and that project is still around, tell the owner how to make up for it, as the beginning of `owner/CARRY_OVER.md` says.
- Ask the owner which tier as in `HANDOFF` Section 2 and where the project lives, and, as in `HANDOFF` Section 1, whether to keep a copy of the kit package inside the project; once the tier and the place are clear, copy the files as in `HANDOFF` Section 4, and right after copying create this kickoff task's own keep-list (`dev-docs/TASKS.md` Section 3; with the minimal set, first add a kickoff item to STATUS Section 2, then write it under that item); if a copy of the package is to be kept, put it in `playbook/` in the same step and add its row to the table, as the fill-in note in `AGENTS.md` Section 8 says, and don't ask again at step 7. Until the owner has answered whether to keep a copy, the kit package isn't put into the project, and no copy is put in first under a "provisional" mark as in Section 0: if the answer is no, it would have to be deleted, and deleting needs asking first (`AGENTS.md` 6.1 item 4). Everything else goes on as usual; once the owner says to keep it, put it in.
- Fill in the tool capability table (`dev-docs/MAINTENANCE.md` Section 2), following that section's fill-in note.
- Ask the owner where changes are made, where to build and test, and where to install and try it out, and write it into `dev-docs/MAINTENANCE.md` 2.1.
- With the minimal set: don't fill in the table; tell the owner what the tool can and cannot do, according to its documentation; where the work happens goes in `AGENTS.md` Section 5.

## 2. Step 2 · Project profile

- Fill in the project profile (`dev-docs/MAINTENANCE.md` 1.1). First ask the privacy-baseline questions (`dev-docs/PRIVACY.md` Section 1), and at the same time ask how the owner plans to check the kind of words only the owner knows; this can be marked "provisional" for now (`dev-docs/PRIVACY.md` Section 3).
- Fill in the owner profile (`owner/OWNER_PROFILE.md`) following its fill-in notes.
- From the profile, draft the switch table (`dev-docs/MAINTENANCE.md` 1.2) and the delegation table (Section 3 of the same file), and give them to the owner to choose from in one go, each row with a suggestion; when asking, each table counts as one item with its rows lettered, so the owner can answer a whole table with "all as suggested" and name only the rows to change; rows that will be hard to change later, or involve money or privacy, aren't covered by "all as suggested" and are asked separately. For delegation, first ask clearly about operating the owner's computer remotely and how many tasks run at once. Ask at the same time whether to split the work into several tasks (`dev-docs/TASKS.md` Section 5). Write the choices into the tables on the spot.
- With the minimal set: ask only for the privacy baseline, and write it into `AGENTS.md` Section 1, together with the few other things that stay out of the repository by default (`template/dev-docs/PRIVACY.md` Section 1 in the package); fill in the owner profile all the same; settle the optional hard rules as in `HANDOFF` Section 4.

## 3. Step 3 · What the first version does

- Before settling it, ask the owner whether to research similar products and projects outside first (`dev-docs/WORKFLOW.md` Section 3 item 2). When converting an existing project, this question goes into the first audit (Phase 1 Section 2).
- Settle with the owner: what the first version does and nothing more, what counts as done, and what it doesn't do. Then list a rough roadmap: start from the simplest, and what may be added step by step later; it doesn't need detail and can change later. Write it into `dev-docs/TODO.md` Section 1; if the owner can't say clearly, or wants to be asked more, first do a round of follow-up questions as in that section.
- Things on the roadmap that will become many (languages, platforms, kinds of users, file formats, and the like) are built as "one of many" from the first version (`dev-docs/DESIGN_RULES.md` 1.8).
- With the minimal set: write it into `dev-docs/STATUS.md` Section 1.

## 4. Step 4 · Choosing the technology

- Give options and a suggestion; the owner chooses. Before choosing, first check whether something ready-made can be used directly or learned from (licenses as in `template/dev-docs/ARCHITECTURE.md` Section 3). Compare two more things: whether the agent can build, run, and test it on its own; and what the owner will have to look after once it is chosen, writing "none" if there is nothing (whether keys or accounts are needed, and whose they are, goes into the table in Section 3 of the project's own copy; the keys themselves are never written down). The simplest option the owner can manage comes first, with the reason said; also say which would be best if they weren't ranked this way.
- With a user interface, the chosen technology must be able to keep the part that computes things separate from the interface (`AGENTS.md` Section 5); only what needs human eyes or ears is left to the owner.
- Names, identifiers, and accounts that are hard to change once set: explain them first as in `dev-docs/PRIVACY.md` Section 2, then choose; don't just use what the tool fills in automatically. Those that can't be decided now are explained too, with a note of by when they must be decided.
- Write the choices into `AGENTS.md` Section 5 (when work will be done on the owner's computer, ask the owner now where the separate folder goes and what sits at its top), the hard-to-change names and accounts into `dev-docs/MAINTENANCE.md` Section 11, and why they were chosen as a decision (`dev-docs/DECISIONS.md`).
- With the minimal set: all three go into `AGENTS.md` Section 5 (decisions as in `HANDOFF` Section 4).

## 5. Step 5 · Verification and rolling back

- Settle the most basic verification (how to make sure nothing broke after each change) and how to roll back when something goes wrong, and write them into `dev-docs/WORKFLOW.md` Section 4; where there is no code yet and the commands can't be written, write "to be decided" and when they will be filled in. How many tiers, which kind of change gets which tier, and how often to do a full one: use the defaults for now, marked "provisional".
- Tests and trials don't touch the owner's real data, accounts, and settings (`AGENTS.md` Section 7): use made-up data and a separate place to store it, not just a sentence saying "don't touch it". Where only the real thing will do, ask the owner first; for outside services, do the real tests as in `dev-docs/DESIGN_RULES.md` Section 3.
- With the minimal set: write it into `AGENTS.md` Section 5, one line for verification and one for rolling back.

## 6. Step 6 · Commits and repositories

- Start committing on the first day; from the start, commit authorship uses an identity that reveals no personal information (following the privacy baseline), and the repository holds only the source folder: rules, notes, `owner/`, and `tools/` are outside it and don't go into the repository (`AGENTS.md` 6.2), and their backups follow `dev-docs/MAINTENANCE.md` Section 8. What the owner has to do on their own computer (installing version control, setting the authorship) is written as step-by-step commands for that computer's system.
- Ask the owner "will this project's code ever be public?", and set up the repositories by the answer: not public, one private repository; possibly public, two: the private working repository for commits, testing, and backups, and the public one getting content only at release; public from the start, one public repository, held to the public standard from the first commit: how the third kind of words is checked (`dev-docs/PRIVACY.md` Section 3) is decided before the first commit, not marked "provisional", and whether to add the guide for outside agents (Section 5 of the same file) is asked then too. A project that won't be public can also have two, one for testing and one official; whether to split is the owner's choice.
- With two, how to release and how versions correspond follow `dev-docs/MAINTENANCE.md` Section 9; the working task can write a handoff file, and the release task syncs according to it.
- Once the public repository exists, ask the owner to set two things on the code hosting site, where the site has them: protect the main branch (no force pushes, no deleting the branch, nobody allowed to bypass it) and leave the other options off (in a project that pushes directly, without pull requests, options such as requiring pull requests, signed commits, or passing checks would block a release); and with two repositories, let the agent's access normally cover only the working repository, with the owner opening the public repository on release day and closing it once the push is done and checked. Protection belongs to the repository: a new repository with the same name needs it set again. The agent only writes the steps, from the site's current pages; what was set and whether it was tried goes into the table in `dev-docs/CHECKUP.md` Section 6: write "the owner says it is set, unchecked" when the agent can't see the site's settings, and "can't be set" where the site doesn't allow it (for example, limits while the repository is still private). To check the access, ask the push endpoint directly; a list of "repositories I can push to" doesn't count, because it may show the owner's own account permissions.
- Even if the working repository is only made public for a while, check its whole history as in `dev-docs/PRIVACY.md` Section 3 before making it public.
- With the minimal set: write it into `AGENTS.md` Section 5, and write there too where the backups of the rules and notes are kept.

## 7. Step 7 · Creating the files

- Fill in the files from the template by tier (`HANDOFF` Section 4); the rules and notes are all outside the source folder (`AGENTS.md` 6.2). Fill in seven tables: places where things pile up, dated items, backups, delegation, limits and "how much to keep", hard-to-change names and accounts (`dev-docs/MAINTENANCE.md` Sections 10, 6, 8, 3, 4, 11), and what backs each rule (`dev-docs/CHECKUP.md` Section 6). With the full set, the copy of the standing instructions (`STANDING_INSTRUCTIONS.md`) and the tool-switch table (`dev-docs/SWITCHING.md` Section 1) are also filled in at this step.
- Command catalog (`dev-docs/WORKFLOW.md` Section 2): the basic kinds follow the template; those only this kind of project has are proposed by the agent from the project profile and decided by the owner; once built, show it to the owner once.
- Standing instructions: ask the owner to paste the whole text of `STANDING_INSTRUCTIONS.md` Section 1 into the tool (`HANDOFF` Section 4); do step 8 only once it is pasted.
- Write the counting script and the rule-check script as in `dev-docs/MAINTENANCE.md` Section 5 (the template doesn't include them; before writing them, agree with the owner on "what counts as enough", `dev-docs/CHECKUP.md` Section 6), run them once, and save the first set of counts.
- With the minimal set: no tables, no scripts.

## 8. Step 8 · Load check

- Open a new task and run a load check (`template/dev-docs/TASKS.md` Section 1; the minimal set does it the same way), then have it follow the pointers in the two must-read files and also answer the four questions in `HANDOFF` Section 4 item 9. Add whatever couldn't be answered to the two files (only a pointer when another file already says it), and say in the report what was added.
- Ask the owner before opening one more task (`AGENTS.md` 6.5).

## 9. Step 9 · Stop and wait for confirmation

- Stop and wait for the owner to say "confirm"; no project code. List separately in the report: what is settled now; what is provisional, and when it will be settled.
- After the confirmation: if a carry-over list was brought, ask whether to delete it (`owner/CARRY_OVER.md` Section 2).
- The first review: follow the line in `dev-docs/STATUS.md` Section 1.
