# QUICK_REFERENCE.md · Owner's quick reference

This file holds: what each command does, what to look at at confirmation points, how to answer when the agent asks, which guide to send when. It is short; no need to read it in order.

When to read: the owner, at any time; agents don't read it day to day.

## 1. What each command does

- **start**: begin the work in that proposal or plan
- **confirm**: this result counts as done, and can be relied on for what comes next; sending anything out or starting the next step needs its own word from you
- **all as suggested**: every item on that list or in that set of options is decided as the agent suggested; for anything to be deleted, overwritten, or sent out, for cutting report columns or places where you confirm things, or, at kickoff, for the rows in the two tables you choose from (switches and delegation) that are hard to change later or involve money or privacy, it will ask you separately once more
- **remember / no need**: the answer to the agent's "should I remember this?": remember, and it is written into the rules or this task's keep-list, and the agent tells you where; no need, and nothing is recorded; if you don't answer, it asks once more next time
- **just asking**: only answer, don't act
- **temp:** (at the start of the message) open a temporary task for this once only: no changes to rules or code, nothing sent out
- **permissions**: see which practices are on, and which things the agent may do on its own
- **what do you remember**: see this task's keep-list
- **checkup now**: open a short task that only counts and lists
- **prepare to switch tools**: move to another agent tool step by step ("checkup now" and "prepare to switch tools" exist only with the full set; with the minimal set, the other words follow the command catalog in the kit package, and where a table was never created, the agent says so)
- **ok to hand off**: said after reading the handoff file; the new task takes over
- **commands**: see the full command catalog again at any time

Also:

- You don't have to use these words; plain words that say clearly what you want and what you should see when it is done work the same. It counts as a command only when the whole message is that word, or when it is used as written (for example "temp:" at the start). To add or change a word, just say so; the agent changes the command catalog (`dev-docs/WORKFLOW.md` Section 2), and this section changes with it.
- You can change these at any time: where the work happens (for example "run the tests on my computer from now on"), delegation, limits, and other numbers. Say how you want it; the agent changes the table and tells you which steps change with it (`dev-docs/MAINTENANCE.md` Sections 2 to 4).
- To bring rule changes made in this project from now on back to the kit (for example, when you maintain the kit yourself), say "from now on, when a rule changes, ask me whether to bring it back to the kit": from then on, each time a rule changes, the agent asks in its report and records it in `notes/BRING_BACK.md`; when you don't answer, it counts as not bringing that change back for now, and at wrap-up those are listed again for you to choose. If you also want the rules changed before then, say so at the same time. Say "no need to ask anymore" to stop; if you say nothing, it doesn't ask. This exists only with the full set.
- With several tasks: things that concern only one part are said in the task doing that work; things involving several parts, in the main task (`dev-docs/TASKS.md` Section 5).

## 2. Confirmation points and the first review

The agent stops and waits for you at these points, and a word of praise doesn't count as agreement (`dev-docs/WORKFLOW.md` Section 5):

1. Before opening a new task: look at what is to be done, why it needs a separate task, and which files change, and answer "start".
2. When a plan has choices for you: answer by number, or answer "all as suggested".
3. When a result is done: look at the conclusion and the "Please check" items; if all is well, answer "confirm".
4. Handoff: read the handoff file, and answer "ok to hand off".
5. Deleting, overwriting what can't be recovered, sending anything outside the project: you have to say so explicitly every time.
6. When working from a phase guide: the confirmation points written in that guide.

**First review**: after the first version has been through once completely, or after a set number of changes. The agent first gives the facts (which errors happened, which step took the most time, which things you had to do yourself every time), then lists everything that needs deciding at once, each row with a suggestion; you change only what you disagree with (`dev-docs/WORKFLOW.md` Section 10).

## 3. When the agent stops to ask you

- **Tidying up, checkups**: answer by number, for example "1, 3 clear, 2 keep", or answer "all as suggested" (`dev-docs/CHECKUP.md` Section 7). When it says a file has grown long again, answer 1 check now (it lists what can be cleared, and you answer by number), 2 ask again later, or 3 leave this one for now (`dev-docs/CHECKUP.md` Section 8; with the minimal set, `AGENTS.md` Section 4). When it says a checkup is due, answer with the same three: 1 does one checkup, and 3 means it asks again only after another full interval.
- **The third attempt at one problem** (new errors introduced by the change and found in a review also count): it reproduces and experiments first; if that fails, choose one of three: keep going (it says how much more it will take); try another way; set it aside. Its saying how sure it is doesn't count; ask it for the steps to reproduce and the results of its experiments. When the same kind of problem keeps coming back in a different form each time and turns up a third time, it stops as well and first talks with you about what other approach to take (`dev-docs/WORKFLOW.md` Section 6).
- **When it says something is being done for real for the first time**: this item is written in the kit but this project hasn't done it for real yet. If that's fine, let it go ahead; if you want to look first, ask it what it will do (`dev-docs/WORKFLOW.md` Section 13).
- **When a reply has "⚠️ NOT DONE (YOU DECIDE)"**: there is something that should be done which the agent is about to skip or cut down. One line per item says what wasn't done, why, what could go wrong, and what doing it would cost; you decide whether it gets done. If you don't answer, it asks again next time (`dev-docs/WORKFLOW.md` Section 5).
- **To check whether it left out anything important**: ask "what haven't you said?". It answers the six kinds one by one: what you must decide, what wasn't done, what went wrong, what it isn't certain of, what is risky, and what others raised in reviews; for a kind with nothing, it says "none" (item 2 of the standing instructions).
- **When a report lists things left on your computer**: it says what each one is and how big. What is no longer needed comes with a command to clear it, which you run yourself; it counts first, goes on only if the count matches, and moves things to the trash (on a computer with no trash, into a "to delete" folder, which you empty yourself after looking). Once you have run it, tell the agent, and it strikes the item out on its list; if you don't want to clear something, don't run it; if you don't know what something is, ask first (`dev-docs/CHECKUP.md` Section 5). When nothing was left, the report has no "Left on the owner's computer" line; "not counted" means the count couldn't be made this time (most often because it wasn't on that computer and didn't get the results of both counts), and it will count first the next time it can reach that computer; when it asks you to run a command that only counts and changes nothing, paste the output back. What landed outside the separate folder the project uses, and what is still needed, is recorded in `notes/LEFTOVERS.md`.

## 4. Context and what it remembers

- **Context** is what the agent can keep in mind within one conversation: the longer the conversation, the more easily it forgets the earlier parts, and the more quota it uses. Whether you can see how much is used: see the tool capability table (`dev-docs/MAINTENANCE.md` Section 2).
- **When it says the conversation is too long**: it first asks whether to hand off or split the task; only if you say yes does it write a handoff file, and after reading it you answer "ok to hand off"; if you want to finish what is in hand first, say not to hand off yet (`dev-docs/TASKS.md` Section 2).
- **When it says the conversation was compacted**: without waiting for you to write, it first rereads the keep-list and then sends a message of its own that says how much context was in use before and after (if the tool shows it), reads out the heading of every item in the keep-list and suggests carrying on, handing off, or splitting the task, with the reason; if anything is missing from the list, tell it. You can ask it at any time whether it has been compacted. If the tool doesn't read the rule files by itself, start every new conversation with "read AGENTS.md first", and say it again after compaction or a break.
- **When you want it to always remember something**: say "from now on, always …"; it asks whether to remember it; answer "remember", and it tells you where it is recorded. To check whether it still remembers: for this task, say "what do you remember"; for the whole project, ask it which file and section it is recorded in (`dev-docs/TASKS.md` Section 3).
- **When you change the standing instructions**: after pasting, the task that made the change tells the tasks still open which item changed; where tasks can't message each other, say "the standing instructions changed" in each of those tasks, and it will reread the standing instructions.

## 5. Privacy and hard-to-change choices

- **The privacy baseline** is recorded in the project profile (`dev-docs/MAINTENANCE.md` 1.1), and your usual answers are in `owner/OWNER_PROFILE.md`. To change it, just say what to change it to.
- **When the agent says a choice is hard to change once made** (names, identifiers, accounts, licenses, the first time going public, and the like): look at the five things it explains: where it will be seen later; what it would take to change it anyway; what it carries out with it, and whether that passes the privacy baseline; which account it follows; which ways there are to choose, and which can be decided later (`dev-docs/PRIVACY.md` Section 2).

## 6. Which guide to send when

- `HANDOFF`: send it first, at kickoff (Phase 0): put the whole package outside the project folder, somewhere the agent can read, and tell it to read `HANDOFF.md` first; it then reads the kickoff guide (`phases/00_Kickoff.md`), and asks you questions and creates the files as that guide says. When you are about to start a new project, ask the current project's agent to write a carry-over list as in `owner/CARRY_OVER.md`.
- **Before kickoff**: there are no files to prepare; it asks one thing at a time and suggests an answer when you have to choose. Worth thinking about first: whether others will ever use it; where to edit, test, and install; what information others must not see; what the first version does and nothing more, and what counts as done; whether the code will be public later. If an earlier project used this kit, bring that list (`owner/CARRY_OVER.md`) or your filled-in owner profile. For what is asked, and in what order, go by the kickoff guide (`phases/00_Kickoff.md`).
- Phase 1 · Audit: for an existing project, check once before consolidation; later, use it as a regular review.
- Phase 2 · Consolidation: for an existing project, after confirmation point A of the audit (only in the package for existing projects).
- Phase 3 · Final verification: before every release. Phase 4 · Wrap-up: when the first version is in use and the project moves to maintenance. Phase 5 · Recalibration: when the project has become messy again, or when picking it up after a long break. These three are sent only when needed.
- **Practice record** (`owner/PRACTICE_RECORD.md`): "done" means this project has really done it, "partly" means partly done or only rehearsed, "not yet" or empty means not done yet, and these are still followed.
