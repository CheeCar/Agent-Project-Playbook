# TASKS.md · How tasks are opened and handed off

This file holds: how tasks are opened, context, keep-lists, handoff and wrap-up, conversation archives.

When to read: at the start of a task; when the conversation gets long; at handoff and at the end.

What an agent can remember within one conversation is limited: the longer the conversation, the more likely the earlier parts are compacted or forgotten, and the more quota each message costs. So what matters isn't kept in the conversation but in files; each task reads only what it needs.

## 1. Starting a new task

- A new task starts from files, not from the previous conversation's memory: first read the two must-read files, then the files named in the task card, the handoff file, or the keep-list.
- **Load check**: open a new task that reads only the two must-read files and answers five questions: what the project is; where things stand; the next step; what must not be touched; where to find things. It checks for two kinds of problem the writer can't see: the two files saying opposite things; rules a new task would break before getting round to reading them. Move the second kind into the two must-read files, or into the standing instructions.
- **When to do a load check**: at kickoff step 8; after every change to the rules in the two must-read files (ordinary progress in STATUS doesn't count; a few small changes can wait and be checked together at the next full verification or checkup); after every big tidy-up and recalibration, with three more answers: which hard rules must be followed, how many verification tiers there are and what each does, when to do a full verification; when the pre-release check is done at the full tier. It opens one more task, so ask the owner first (`AGENTS.md` 6.5).

## 2. Context

- **Read less**: keep the two must-read files small (limits in `dev-docs/MAINTENANCE.md` Section 4); read the rest only when needed, and when to read each is in `AGENTS.md` Section 8. Task cards also say which files to read first.
- **Signs the conversation is too long**: the tool warns that it is nearly full, or it has already compacted; the agent forgets what was decided earlier, or asks again what it already asked; answers get noticeably slower; the conversation reaches a set number (set from the tool capability table; the number is in `dev-docs/MAINTENANCE.md` Section 4). When you see them, tell the owner and propose a handoff (4.1) or splitting into tasks (Section 5); don't push on regardless.
- **Visible or not**: whether the tool has a place that shows how much is used is recorded in the tool capability table (`dev-docs/MAINTENANCE.md` Section 2). If it doesn't, the agent watches for the signs above itself and tells the owner without waiting to be asked; if it doesn't know exactly how much is used, it says so, and says only which signs it saw. When a conversation has been open for a long time, reports include a sentence on whether these signs are there.
- **Before compaction**: when the tool compacts by itself, the agent may not know beforehand, so this relies not on warnings beforehand but on "write it down once it is decided" all along (`AGENTS.md` Section 4). When you know compaction is near, tell the owner first, and write the goal, unfinished work, and the rules the owner set temporarily in this conversation into the keep-list (Section 3). If the owner wants to compact by hand, first update the list and STATUS, and reply "ready to compact"; if the tool lets you say what to keep when compacting, give the owner a sentence they can paste, saying "reread the keep-list first" and where the list is.
- **After compaction**: follow item 3 of the standing instructions (`STANDING_INSTRUCTIONS.md` Section 1). It is written in the standing instructions, so every task carries it; task cards and handoff files don't copy it again. If the tool doesn't carry the standing instructions by itself, follow the top of `STANDING_INSTRUCTIONS.md`.
- These two compaction items apply alike to the main task, working tasks, and temporary tasks.

## 3. Keep-lists

Things to keep come in three kinds by how long they are kept: what the whole project must follow goes into the rule files (when the owner says "remember", `dev-docs/WORKFLOW.md` Section 2); what applies only to one task goes into that task's keep-list; what applies only this once isn't kept. When unsure how long to keep something, ask as in `AGENTS.md` Section 2.

- **What to write**: this task's goal; the rules the owner set for this task; what must not be touched; half-done work. What the rule files already say isn't copied; write a pointer. Within the limit (`dev-docs/MAINTENANCE.md` Section 4).
- **Where**: one per task, in `notes/keep-lists/`, named after the task, shaped like `notes/keep-lists/EXAMPLE.md`; a short task may also put it at the top of its own file (for example its plan). A task that goes across handoffs keeps using the same one.
- **When to write**: create it at the start of the task; when the owner sets a rule for this task, the goal changes, or work is half done, change it right away, and tell the owner where it went.
- **When to reread**: follow item 4 of the standing instructions (`STANDING_INSTRUCTIONS.md` Section 1); where the tool carries them with every conversation, compaction can't remove it.
- When the owner says something is missing after "what do you remember" (`dev-docs/WORKFLOW.md` Section 2), add it to the file.
- The list keeps what has been written into it; what hasn't been written can still get lost, so decisions still go straight into that matter's file as usual.

## 4. Ending a task

Handoffs, wrapping up temporary tasks, and conversation archives all happen when a task ends.

### 4.1 Handoff between tasks

- **When**: the conversation is too long (Section 2), or a piece is to be split off to a new task. First propose it to the owner, asking only whether to hand off; only after the owner says yes, write the handoff file and the conversation archive (4.3), and change STATUS.
- **Writing the handoff file**: put it in `notes/`, named with the task's name plus "-handoff-" and a number. At the top, copy the keep-list from the file as it is at that moment; the rest holds only what STATUS doesn't (details of half-done work); status, next steps, and rules aren't copied. Mark each entry as one of three kinds: checked against the files or the conversation record, not checked, or the agent's own judgment. When quoting the owner, give the day it was said and copy the exact words. Consents recorded there to deleting, overwriting, or sending anything outside the project are only a record: these still need the owner to say so explicitly this time (`AGENTS.md` 6.1); other consents still count. Update STATUS before the handoff.
- **Show it to the owner**: only when the owner replies "ok to hand off", open a new task to take over (how to open one follows the tool capability table, `dev-docs/MAINTENANCE.md` Section 2), then stop. The new task's name carries a number (the task's name plus "#2", "#3"), so the owner can tell them apart; when a name is used in a file name, "#", "·", and spaces become "-".
- **The new task** first reads `AGENTS.md` and `dev-docs/STATUS.md`, then the handoff file; it goes on changing the same keep-list.
- Write the conversation archive (4.3) at the handoff too. The handoff file is written for the task taking over (what it needs next); the conversation archive is written for whoever looks things up later (what happened in this conversation); neither replaces the other.

### 4.2 Wrapping up a temporary task

- What a temporary task (the owner says "temp:") may and may not do: that row in `dev-docs/WORKFLOW.md` Section 2. Its name starts with "Temp · ", so it stands out in the task list. Its things go only in a folder under `notes/temp/` named after the task, and its conversation archive (4.3) is written there first; when it ends, a regular task copies the archive into `notes/archive/conversations/`, so the archive is still there if the folder is deleted later. When a regular task needs its other things, the regular task fetches them.
- When it ends, decide right away whether its folder is deleted or kept; the owner decides, and it isn't left for the checkup to guess. If it is to be deleted, delete it only after the archive has been copied.

### 4.3 Conversation archive

- **When to write**: before the task is marked done, write one yourself; once the task's conversation is deleted, what was in it can't be recovered. A long-running task writes one at every handoff together with the handoff file; the old task that was handed off counts as a finished task.
- **Where and what**: `notes/archive/conversations/` (a temporary task writes it in its own folder first, and it is copied here, 4.2), one per task, named after the task. Four things: what was done; what was decided; which files and commits were left; what is still unfinished. What the rule files, STATUS, the handoff file, and the one-page report already say isn't copied; only point to it. This is not the same as "saving" the project into the repository at kickoff.
- **Not from impressions**: if the conversation record can be read back, go through it from the start; decisions and the owner's exact words that are only in the conversation and not yet in files go into the right files now. Say plainly which parts couldn't be read back. No personal information or keys (`dev-docs/PRIVACY.md`).
- If the tool can export conversations, ask the owner whether to keep a full copy too: the full text may contain personal information, and where it goes follows the privacy baseline.
- Earlier finished tasks without a conversation archive can be put on the checkup's "can be deleted" list only after one has been written (`dev-docs/CHECKUP.md`): first ask that task to write it; if it can't be woken up, the current task writes it from the conversation record. A temporary task whose archive was deleted along with its folder needs none.
- When a task is done, its keep-list and handoff files are moved into `notes/archive/` too (a temporary task's follow 4.2).

## 5. Work in several tasks (optional: projects with lots of work that one task can't hold)

> Fill-in note: if "Work in several tasks" is off in the switch table, delete the whole section.

- One main task plus several working tasks. The main task only looks after the whole: it takes the owner's requests, splits the work into pieces, writes a task card for each piece, collects the one-page reports, and updates STATUS; it doesn't change `<source folder>` and doesn't do the actual work, so that its context doesn't fill up with details. Each working task looks after one piece, with its own files that it may change (`dev-docs/WORKFLOW.md` Section 1); other tasks' files it only lists, never changes.
- **Who decides what**: decisions that concern only one piece, the owner makes directly in that working task; those that involve other pieces go back to the main task, which then tells the tasks concerned.
- **Task cards**: written by the main task, one per piece. They say: what to do; which files may be changed and what must not be touched; what counts as finished and how it is verified; which files to read first; the owner's exact words.
- **Two things handed in when done**: a one-page report to the main task (what was done, which files changed, where the evidence is, what is unfinished, what other pieces need to know); the full process stays in this piece's own files, which the main task reads only when it needs to check.
- **Messages travel through files**, not memory: status is in STATUS, details in each piece's own files; how to pass on the owner's words follows `AGENTS.md` 6.1 item 3.
- Things the owner has to do or answer are said in the task the owner is using at that moment; said in another task, the owner may not see them.
- **How to set it up in the tool** follows the tool capability table (`dev-docs/MAINTENANCE.md` Section 2). If the tool has its own main and sub conversations, use them, and the tool passes the task cards and reports. If not, the agent sets it up: one new conversation per task; task cards and one-page reports written as files, in that version's folder in `notes/versions/` (so that every conversation can read them); the owner only has to pass on the one sentence "which file to go and read". Both setups use the same files, so nothing has to be redone when switching tools. In both setups, the main task is the one the owner sends `HANDOFF`, the phase guides, and matters involving several pieces to, and it writes all the task cards; every task started from a task card is a working task. To know how many working tasks are open, the main task counts the task cards it has sent out whose reports have not come back.
- **Whether to use it, and how many pieces**, is asked at kickoff together with the delegation table (`dev-docs/MAINTENANCE.md` Section 3); before asking, explain what one more task costs and what it saves. It's fine not to split at first and to split later when the work grows: first update STATUS, then write a handoff file as in 4.1.
