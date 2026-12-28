# SWITCHING.md · Switching tools and owners

This file holds: switching tools, computers, and owners.

When to read: before switching tools or computers; at checkups; when the person speaking doesn't match.

## 1. Switching tools and computers

- Switching tools means moving to another agent tool; a handoff between tasks within the same tool belongs to `dev-docs/TASKS.md` 4.1, and the two are kept apart.
- Changing where the work happens (`dev-docs/MAINTENANCE.md` 2.1) comes in a light and a heavy form.
  - Light: the only copy doesn't move, and just one step is done somewhere else; try it with one change first, agreeing beforehand on two or three things to look at; if it works, write it into the rules; if not, go back.
  - Heavy: the only copy has to move (for example to a new computer); follow the steps below, reading "new tool" as the new place, and changing only the rows of the tool capability table that changed; pick a gap between two big pieces of work.
  - Both kinds need: changing the tables in `dev-docs/MAINTENANCE.md` Section 2 and 2.1; setting the verification again from the new table (`dev-docs/WORKFLOW.md` Section 4); looking again at the numbers in `dev-docs/MAINTENANCE.md` Section 4 that change along with it; telling the owner which steps changed.
- Do three things all along, so that everything long-term is in files: the tool's memory holds only pointers and things that are useless outside this tool (`AGENTS.md` Section 3); the standing instructions have a copy in `STANDING_INSTRUCTIONS.md`; the table below lists the practices only the tool in use now has (`dev-docs/MAINTENANCE.md` Section 2).

> Fill-in note: fill in at kickoff step 7; at checkups, look at it together with the backup table (`dev-docs/MAINTENANCE.md` Section 8), and add a row for anything new.

| What it is called now | What it is | What to do when switching tools |
|---|---|---|
| Task, main task | | Rewrite `dev-docs/WORKFLOW.md` Section 1 and `dev-docs/TASKS.md` to fit the new tool |
| Standing instructions | Words that come automatically at the start of every task; where the tool keeps them now | Put them into the place in the new tool that comes with every conversation (whatever it is called); if it has no such place, follow the top of `STANDING_INSTRUCTIONS.md` |
| The tool's memory | Pointers across conversations | What they point to is all in files; conversation numbers don't need to come along |
| How the owner is given choices | | Change to numbered options |
| Scheduling | | Stop it; the calendar files stay as they are |
| The tool's own folders | | Change to the new tool's |

When the owner says "prepare to switch tools", do it step by step, telling the owner after each step; steps 1 to 4 are done in the current tool, and from step 5 on in the new one:

1. Update STATUS; for every task still open, write a handoff (`dev-docs/TASKS.md` 4.1); for finished tasks that have no conversation archive yet, write one (`dev-docs/TASKS.md` 4.3).
2. Copy the memory into `notes/archive/`: if it holds only this project, copy the full text; if it also holds other projects or personal matters, copy only the entries about this project, and ask the owner about any you can't tell. Move long-term knowledge that is only in the memory into files. List the rules the owner set for this project that are in force now but are not in the project's rule files, and where the tool keeps each (settings, memory, elsewhere), and write the list into the tool-switch handoff file; words built into the tool don't count. Compare the standing instructions with the copy.
3. From the backup table (`dev-docs/MAINTENANCE.md` Section 8) and the table above, list what exists only in the tool; the owner decides what to bring. What the owner doesn't allow to be copied, or what carries personal information, the agent doesn't move or write into the handoff file; the owner takes it themselves.
4. Write the tool-switch handoff file `TOOL_HANDOFF.md`, next to `AGENTS.md`, and add a temporary line at the very top of `AGENTS.md` pointing to it. Pack what is to be brought along and give it to the owner; ask before uploading it to the new tool's cloud.
5. In the new tool, open a new task to do a load check: give it no memory and no standing instructions; it reads only the handoff file and the two must-read files, and answers five questions (`dev-docs/TASKS.md` Section 1); for anything it can't answer or answers wrongly, add it to the files and check again; once it passes, do "the first things the new agent does" in the handoff file. Once the standing instructions are in place, open another new task, have it read no files, and ask which rules it has to follow besides the rule files: only if it can give the items of the standing instructions are they in the right place.
6. The switch is done only when the owner confirms. Whether to delete what is in the old tool is the owner's call. For a new computer, add a row for it to the table of places where things pile up (`dev-docs/MAINTENANCE.md` Section 10) and to `notes/LEFTOVERS.md` Section 1.

The tool-switch handoff file is kept short, with only the order and pointers, and doesn't copy the two must-read files: what to read first; where the only copy is; how each row of the table above is done in the new tool; what was brought along, and a list of what wasn't (the owner judges whether it matters); the first things the new agent does (fill in the tool capability table again, create the pointer files, set up the standing instructions, change the steps tied to the old tool), each with a plan for the owner first. Mark each entry as in `dev-docs/TASKS.md` 4.1; the owner's words aren't copied in, only pointers to them. When the switch is done, delete the top line in `AGENTS.md` and move the handoff file into `notes/archive/`. Write it only when actually switching.

## 2. Change of owner (optional: projects that more than one person may touch)

> Fill-in note: if "Change of owner" is off in the switch table, delete the whole section. If the tool can't tell who is speaking, this can't be done, so it isn't turned on either.

When the person speaking in the conversation is not the owner written in `AGENTS.md` Section 2, first ask, give options, wait for the answer, and change nothing yet: "Let me check: are you the person in charge of this project? Please pick one: 1 I am the new person in charge; 2 I am only here to help; 3 I am the person in charge, under a different name."

- If 1: don't change anything yet; treat it as a request and record one line in `notes/PENDING.md` (what this person is called and when they asked, not their account). Change the owner's name in `AGENTS.md` Section 2 only once the current owner has said the project goes to this person (in the conversation, or recorded in a file by that owner); if the current owner can't be reached, the new person changes it themselves, the agent doesn't do it for them, and whoever changes it records a decision (who, when, why). After that, replace the owner profile with the new person's, as the top of `owner/OWNER_PROFILE.md` says, ask them to update item 6 of the standing instructions from it, and go through the privacy baseline, switches, and delegation (`dev-docs/MAINTENANCE.md` Sections 1 and 3) with them; then list the things that go with the person and let the new person choose whether to change them: the repository address, the copyright line, identifiers that contain names, commit authorship. Most of these are hard to change; explain them as in `dev-docs/PRIVACY.md` Section 2 before deciding.
- If 2: change nothing, and don't ask again in the same task; treat this person's words as a colleague's request: they can get work done, but changing rules, deleting, overwriting, or sending anything outside the project waits for the owner.
- If 3: first check that the account speaking is the current owner's; if it is, change only the owner's name in `AGENTS.md` Section 2, everywhere it appears; if it isn't, or you can't tell, handle it as 1.
