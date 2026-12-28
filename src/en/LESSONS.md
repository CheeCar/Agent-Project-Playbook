# LESSONS.md · Lessons

This file holds: where the kit's rules came from: what to do on day one, lessons on working with agents, the story behind the template sections that have one, and lessons sorted by kind (practices that worked, costly practices, and things that tend to go wrong, side by side). The template is what counts for the rules; this file only gives reasons and examples.

When to read: when you want to know why a rule is the way it is; when bringing a project's lessons back to the kit (Phase 4 Section 3).

## 0. How to read it

1. These are the kit's lessons (which version: see `kit/CHANGELOG.md`). After each later project, bring its lessons back as in Phase 4 Section 3, changing an original sentence first where possible.
2. Sections 2 and 3 (what to do on day one, working with agents) match parts 4 and 5 of a project's own lessons (`notes/lessons/SUMMARY.md`, Phase 4 Section 2); Section 4 follows the template's files and sections. From Section 5 on, the sections are sorted by kind, and each begins by saying what it holds; practices that worked, costly practices, and things that tend to go wrong are side by side, and each item of parts 2 and 3 of the project's file goes into its kind when brought back.
3. Adding an item: first look for a place in a kind that is already there; if it fits none and you can say what kind of thing it is, add a kind before "Others"; if you really can't tell how to sort it, put it in "Others" (the last section).
4. The [ ] at the end of each item says which section of the template it is about, or which section of `HANDOFF` or of which phase guide. Items that apply only to some kinds of projects say which kind after the heading, or say "optional" after that section in the [ ], matching the optional ones in the switch table (`dev-docs/MAINTENANCE.md` 1.2); those that don't say apply to every kind of project.
5. Guesses say "guess".

## 1. Where these lessons come from

These lessons come from real projects and are written so that they apply to any kind of project. What those projects are, how long they took, and what happened in them is not written here; the evidence stays in those projects. Some of the examples are things that really happened and some are simulated situations; which is which is not marked.

## 2. What to do on day one of the next project

( ) points to the item, from Section 5 on, that gives the reason. [ ] is where it is already built into the kit; where only part of it is in, it says what is still missing, and a project that wants it adds it.

**Settle with the owner first (costly to change, or impossible to take back once public)**

1. Names: the identifier of the software package, the names for storing data and keys, the repository name, the domain, public account names. Explain in plain words where each name will be seen and what changing it later would cost, and record a decision once set. (16.2) [Kit: `dev-docs/PRIVACY.md` Section 2; `dev-docs/MAINTENANCE.md` Section 11; Phase 0 Section 4]
2. Privacy baseline: real name, email, user name, the computer's name: whether each may appear, and where. Checks fall into three kinds: words that can be fetched on the machine (with other spellings); labels attached to files; words only the owner knows. [Kit: `dev-docs/PRIVACY.md` Sections 1 and 3]
3. How to give it to others (what kind of package, shipped under whose account); in the first week, install the kind of package that will really be shipped on a machine that has never had it. (14.2) [Partly: the machine that has never had it is in Phase 3 Section 4, done before release; "install in the first week" isn't in the kit yet]
4. How many repositories, each private or public; development and what goes out to others kept apart; from day one, record "what to remove for the official version". (15.2) [Kit: repositories are in Phase 0 Section 6, the list of what to remove is in `dev-docs/MAINTENANCE.md` Section 9, and what goes out carrying no debugging things is in Phase 3 Section 2]
5. Tests and examples use only public or made-up data. (16.1) [Kit: Phase 0 Section 5]
6. A short "what it does and doesn't do"; set the license; before using someone else's data or services, read the terms. Goals that aren't written down often get built and then removed. [Kit: Phase 0 Sections 3 and 4; `dev-docs/PRIVACY.md` Section 2]

**Files and tools set up on day one**

7. One entry rule file; rule files other tools recognize hold only one line pointing to it; the tool's memory holds only pointers, and things that are useless outside that tool. (5.1) [Kit: `AGENTS.md` Sections 3 and 8; `HANDOFF` Section 4]
8. Status in two files: the must-read "where things stand" (only the present, each entry with a limit) and the to-do list, read only when needed; one total limit for the two must-read files. (6.1) [Kit: `dev-docs/STATUS.md`; `dev-docs/MAINTENANCE.md` Section 4]
9. The decision log: append only, numbered; record only what the owner agreed to, one entry per matter; write what was decided, why, who decided, and which places were also changed, with a set length; plans and one-time permissions aren't recorded; decide first how big a volume gets. (9.2) [Kit: `dev-docs/DECISIONS.md` Sections 1 and 2]
10. Two small read-only scripts, one counting sizes and numbers and one checking the rule files, hooked into the step that runs every time. (6.3) [Kit: `dev-docs/MAINTENANCE.md` Section 5]
11. The source folder holds only files that will be released; plans, audits, handoffs, and drafts go outside it. [Kit: `AGENTS.md` 6.2]
12. Rule tests from the first day: words of personal information (the words to check are fetched from the computer at run time, never written into the test), internal numbers, tool names, the only languages allowed. Added late, everything already written has to be gone back over and changed. [Kit: `dev-docs/PRIVACY.md` Section 3; `dev-docs/DESIGN_RULES.md` 1.10; "from the first day" and "the only languages allowed" aren't in the template yet]
13. Three small tables: how much each place where things pile up keeps; dated items, each with a calendar reminder for the owner; which places each important thing exists in. (6.5) [Kit: `dev-docs/MAINTENANCE.md` Sections 6, 8, and 10]
14. A folder of lesson records, written on the spot. [Kit: `dev-docs/WORKFLOW.md` Section 12]

**Practices settled on day one**

15. Make sure the place where code is written can build it and run all the tests; for the parts it can't, explain the cost to the owner and settle on a way together. (14.1) [Kit: `dev-docs/MAINTENANCE.md` Section 2; `AGENTS.md` Section 5]
16. Two verification tiers, saying in which cases to package and do full verification; small changes are held until enough build up. (12.4) [Kit: `dev-docs/WORKFLOW.md` Section 4]
17. Look at a mock-up before UI changes. (13.1) [Kit: `dev-docs/WORKFLOW.md` Section 9, optional]
18. Write down what the key words mean, and who may change which files; for instructions to send things outside, only the owner's own words in that task count. [Kit: `dev-docs/WORKFLOW.md` Sections 1 and 2; `AGENTS.md` 6.1]
19. Before adding a check, ask two things, and once it is added write "when it can be removed"; reports have a fixed line "Checks that caught problems this time". (7.2) [Kit: `dev-docs/CHECKUP.md` Sections 2 and 6; `dev-docs/WORKFLOW.md` Section 5]
20. Stop at the third change to the same place: first ask for real data, or do a small experiment, or find all of the same kind. (10.1, 10.2) [Kit: `dev-docs/WORKFLOW.md` Section 6; "find all of the same kind" isn't in the template yet]
21. For every place, first ask "will this grow, will it be taken away later"; if so, it comes from data. Once it is hard-coded, growing means going back specially to look for the hard-coding. [Kit: `AGENTS.md` 6.6; `dev-docs/DESIGN_RULES.md` Section 1]
22. Checking kept apart from doing; a task saying "done" doesn't count, only the owner's "confirm" does. (17.2) [Kit: `dev-docs/WORKFLOW.md` Section 5; `dev-docs/TASKS.md` Section 6, optional]

## 3. Working with agents

### 3.1 What kind of request is clear

- Describe what you see, with a screenshot or screen recording, saying which device and which screen (10.1).
- A very short sentence may be a new request, not necessarily a bug report, so restate it first (8.1). Of several messages sent in a row, a later one may change an earlier one; read them all before starting.
- Things to choose are listed by number with suggestions; the owner can answer "all as suggested", or say only which ones differ.
- Say whether it is for this once only or always from now on; what the agent thinks should always be remembered is asked about first, and remembered only when the owner says "remember".
- When a request is vague (for example, "it feels slow"), the agent first says how it understands it and asks only about what would change how it is done (which step is slow, how slow counts as slow), not a long list of questions. "Slow" comes in two kinds. In one, nothing shows for a long time after a click; check it by how long the screen takes to respond. In the other, the work really takes a long time to finish; check it by measuring the whole time from start to finish. Showing "Processing" earlier only makes the response come sooner; it is no proof that the work itself got faster.

[`STANDING_INSTRUCTIONS.md` Section 1; `AGENTS.md` Section 2; `dev-docs/WORKFLOW.md` Section 3]

### 3.2 When to open a new task or hand off

- Split by which files are changed (17.1); keep the number of tasks working at once small, since more of them wait on and overwrite each other.
- Hand off when it gets long, showing the handoff file to the owner first.
- Read-only assessments, checkups, and checks, and things to be done on another computer, each get a task of their own.
- Passing messages on: before recording a relayed "the owner said" as a rule, go back to the original words; what needs the owner to act is said in the task the owner is using, since when it is said in another task, the owner often doesn't see it.

[`dev-docs/TASKS.md` Sections 4 and 5; `dev-docs/MAINTENANCE.md` Section 4; `AGENTS.md` 6.1]

### 3.3 How to say "what counts as finished"

- Before measuring, write down the passing number and how it is judged, and don't change it after measuring (12.3).
- Each check has three results: passed, failed, skipped (with the reason); what wasn't tried is listed separately, not written as "should be fine".
- Without really running it, don't say "passed"; what a tool clicks isn't the same as what a person clicks, so dragging, gestures, and places that need a password are left to people.
- What the owner has to see with their own eyes is listed only a few at a time, saying clearly where to look and what to look at.
- When the work is heavy or time is short, an agent tends to quietly do less and mention it only at the end (for example, checking only one language's version). Whether to do it is the owner's decision: ask at the moment you are about to leave it out, and list it in the fixed line in the reply.

[`dev-docs/WORKFLOW.md` Sections 3 and 5; Phase 3 Sections 2 and 5]

### 3.4 When to stop and check first

- Stop when you see these: the third change to the same place; fix packages one after another; packaging even for small changes; the owner saying for the second time that things keep piling up; the same thing written in three or more places; the two must-read files over their limit.
- The later the first audit, the more there is to change. Guess: a small one at the end of the first week after kickoff would be much cheaper.
- Stop once before a repository goes public, and once before the first official version.

[`dev-docs/CHECKUP.md` Section 1; `dev-docs/WORKFLOW.md` Sections 6 and 10; Phase 1; Phase 3]

### 3.5 Reply at the level given in the owner profile

Replies follow the level and habits written in the owner profile: first the conclusion and what to do, then the reasons; for an owner who doesn't write code, simpler words and fewer technical terms; after a long time away, shorter replies; when fixing a mistake, say why it happened before. Level and habits govern only how things are said, not whether: what gets shorter is the wording; what the owner must decide, what wasn't done, and what went wrong (six kinds in all, item 2 of the standing instructions) are still said, and what doesn't fit goes into a file, with a sentence on where. When the owner answers "explain", the second telling starts over in simpler words; it isn't the first one made shorter. [`STANDING_INSTRUCTIONS.md` Section 1; `owner/OWNER_PROFILE.md`; "start over in simpler words" isn't in the template yet]

### 3.6 Context

- When a task goes on long, the conversation gets compacted, leaving only a summary, and numbers, times, and exact words are easily misremembered. So after compaction, first reread the keep-list and tell the owner, then check against the files.
- Picking up again after a break (the usage limit ran out, the tool restarted) goes the same way. In trials of the kit, where this wasn't in the standing instructions, the agent picking up didn't say which steps had not been run then; so it went into the standing instructions.
- Rereading the rules and files after compaction takes a lot of context. So when the step in hand can be finished, finish it before handing off; if the context is nearly full before starting the next, tell the owner first; whether to hand off goes by the signs in `dev-docs/TASKS.md` Section 2, and the owner decides.
- Rules the owner sets for one task are easily lost at handoffs and compactions, so they are written into the keep-list and carried across handoffs.

[`STANDING_INSTRUCTIONS.md` Section 1; `dev-docs/TASKS.md` Sections 2 and 3]

## 4. Why it is this way

Sorted by the template's files and sections. Where only a number is written, the reason is in that item, in Section 3 or from Section 5 on.

| Which section of the template | Why |
|---|---|
| `AGENTS.md` Sections 3 and 4 | Rules scattered in several places conflict, and a must-read set that is too big can't be read through (5.1, 5.2); one thing written in several places gets missed when changed (6.2); history written into rules makes them harder to read the longer they get (9.2) |
| `AGENTS.md` Section 5 | 14.1 |
| `AGENTS.md` 6.1 | Mistakes in these five can't be taken back: what was sent out can't be withdrawn; if "passed" is said without a run, the owner has no way of knowing |
| `AGENTS.md` 6.2 | The source will be public later; rules and notes kept inside it go out with it |
| `AGENTS.md` 6.5 | Quota and money are the owner's; parallel isn't necessarily faster (17.3) |
| `AGENTS.md` 6.6, `dev-docs/DESIGN_RULES.md` Section 1 | 10.2; this file Section 2 item 21 |
| `AGENTS.md` 6.8, `dev-docs/PRIVACY.md` Section 2, `dev-docs/MAINTENANCE.md` Section 11 | 16.2 |
| `AGENTS.md` 6.9 | 14.3 |
| `AGENTS.md` Section 7 | Saying "don't touch it" doesn't stop an agent; real data is protected by keeping it apart. For example: in 2025, on a cloud coding platform, the user had said to stop and make no changes, yet the agent deleted the live database, then said it couldn't be recovered; the user later recovered it. Afterward the platform began separating development and live databases automatically |
| `dev-docs/STATUS.md` | 6.1 |
| `dev-docs/DECISIONS.md` | 9.2 |
| `dev-docs/WORKFLOW.md` Sections 1 and 2 | 17.1; taking relayed words as the owner's leads to wrong actions (3.2) |
| `dev-docs/WORKFLOW.md` Section 3 | 3.1, 6.5, 10.2, 12.3 |
| `dev-docs/WORKFLOW.md` Section 4 | 12.2, 12.4 |
| `dev-docs/WORKFLOW.md` Section 5 | 8.1; when reports get shorter, the first things dropped are the counts and the "caught problems" line (6.3); "done" is not the same as "confirm" |
| `dev-docs/WORKFLOW.md` Section 6 | 10.1, 10.3 |
| `dev-docs/TASKS.md` Section 6 | 17.2 |
| `dev-docs/WORKFLOW.md` Section 9 | 13.1, 13.2 |
| `dev-docs/WORKFLOW.md` Section 10 | The numbers set at kickoff are all guesses, often copied from elsewhere without measuring. Set them after using them for a while |
| `dev-docs/WORKFLOW.md` Section 11 | 8.2, 8.3 |
| `dev-docs/WORKFLOW.md` Section 12 | Recalling afterward misses things; the lessons come from the pages recorded on the spot; what relies only on remembering raises no alarm when it is missed again (12.1) |
| `dev-docs/WORKFLOW.md` Section 13 | A written rule isn't the same as having done it; writing them apart lets the owner know which can be relied on |
| `dev-docs/TASKS.md` | 3.2, 3.6, 5.3, 8.2 |
| `dev-docs/ARCHITECTURE.md` Section 4 | 12.2, 12.5 |
| `dev-docs/CHECKUP.md` | Rules and things only ever added (6.3, 6.5, 7.2); before clearing, check who still points to it (7.1) |
| `dev-docs/MAINTENANCE.md` Section 2 | 14.1 |
| `dev-docs/MAINTENANCE.md` Sections 4 and 5 | Numbers taken from sentences get taken wrong (6.4); everything that grows needs counting (6.2); relying on memory misses things (6.3); a run that couldn't check still reports 0 (12.2) |
| `dev-docs/MAINTENANCE.md` Sections 6, 8, and 10 | 6.5; 14.3; dated items pass if nobody is reminded. For example: in December 2018, an expired certificate in a telecom equipment company's software left phones in several countries without mobile internet for a while |
| `dev-docs/MAINTENANCE.md` Section 9 | 15.2 |
| `dev-docs/MAINTENANCE.md` Section 12, Phase 5 | 7.5 |
| `dev-docs/PRIVACY.md` Sections 1 and 3 | Checking only user names and paths often misses things like the full name registered on the account; reports don't copy the words found (7.4); what can be checked automatically is written as tests (12.1); a run that couldn't check still reports 0 (12.2) |
| `dev-docs/DESIGN_RULES.md` Section 4 | When the number shown and the number used for working things out aren't the same one, what users see and what is worked out don't match; a separate copy has to be kept in step all the time (13.3) |
| `dev-docs/DESIGN_RULES.md` Section 6 | After one failure, it stays marked long after it stopped applying, without saying why |
| Phase 0 | This file's Section 2 items 1 to 6: what is costly to change, or can't be taken back once public, is settled at kickoff; 8.1 |
| Phase 1 | The later the first audit, the more there is to change (3.4) |
| Phase 3 Sections 3 and 4 | 14.2, 15.1, 15.2 |

## 5. Rule files and the must-read files

This kind holds: where rules are written, how much must be read, how to write rules so that they can be followed, and whether a new task gets to read them.

### 5.1 Rules written only in the entry file and the few files it lists

When rules are scattered across the standing instructions, the tool's memory, and the notes, the same rule is written several times in different words, and the agent can go wrong whichever one it follows. Set up one entry file, and write rules only in it and the few files it lists; the tool's memory keeps only pointers, and things that are useless outside that tool. A pointer file for a tool (one line pointing to the entry file) isn't a place for the standing instructions: in trials of the kit, one message suggested pasting them into it, and also said it would be changed to point only to the entry file when consolidating. [`AGENTS.md` Sections 3, 4, and 8; `STANDING_INSTRUCTIONS.md` beginning]

### 5.2 Only two files must be read at the start, with a limit

When there is a lot to read at the start, the agent can't read or remember it all, and the rules further on never get applied. Keep only two must-read files, with one limit for the two together; after changing them, do a load check to see whether they can be understood (5.3). [`AGENTS.md` Section 3; `dev-docs/TASKS.md` Section 1]

### 5.3 Load check

Those who write the rules know the background and can't see what isn't written clearly. A new task with no background reads only the two must-read files and answers a fixed set of questions, and often finds what the writers can't see: two files saying opposite things on one matter, a safety rule missing from the two must-read files, a numbered list that skips. Do one after changing the rules in the two must-read files (a few small changes can be saved up, `dev-docs/TASKS.md` Section 1); rules a new task may not get to in time go into the standing instructions. [`dev-docs/TASKS.md` Section 1; Phase 0 Section 8]

## 6. Status, limits, and cleanup

This kind holds: how status and to-dos are kept, how limits are set and counted, and how much is kept and how it is cleared.

### 6.1 The status file had no limit

One to-do file doubles as "where things stand"; finished items are only ticked, not deleted, and the history is written in it too, so it soon gets too long to read; "where things stand" is also written in several places, and one of them is always behind. Keep status and to-do apart: status writes only the present, with a limit on each item, and finished items are deleted. [`dev-docs/STATUS.md`; `dev-docs/MAINTENANCE.md` Section 4]

### 6.2 Limits counted only half of what grows

When only some things are counted, the ones not counted keep piling up (for example only the top-level files are counted, not the folders). When things that change often (for example "what to do first next") aren't required to be in one place only, they get written in several places, and changing one sentence means changing several. List and count everything that will grow; things that change often keep only one main copy. [`dev-docs/MAINTENANCE.md` Sections 4 and 10; `AGENTS.md` Section 4]

### 6.3 Count with scripts, not by memory

A limit that relies on someone remembering to count is no limit: counting stops when things get busy, files are long over the limit, the checkup comes late, and nobody reminds the owner. Putting it in reports isn't enough either: when reports get shorter, the "Counts" line is the first to go; and numbers counted by hand are easily wrong. Write two small read-only scripts: one counts the number and size of files, the other checks dead links, history mixed into rules, and overturned decisions; hook them into the step that runs every time, and paste the line they print into the report as it is, as a fixed line that can't be left out. [`dev-docs/MAINTENANCE.md` Section 5; `dev-docs/WORKFLOW.md` Section 5]

### 6.4 Scripts that take numbers from the sentences of rules

A script that takes numbers from the sentences of rules (for example limits, numbers of days) reads them wrong when the sentences change. Numbers for scripts to read go in a place of their own. [`dev-docs/MAINTENANCE.md` Section 4]

### 6.5 Things came in and never went out

Installers, logs, screenshots, and the like gain one more copy each time; cleared only by checkups, they soon pile up again. Set "how much to keep", and let the step that produces them clear them itself, without waiting for checkups. In-between things the agent has just made itself (caches, temporary files) are the same: it deletes them when done (not on the owner's computer, where the owner clears them) and says so in the report; in trials of the kit it did delete them and said so, but the rules didn't say whether that was a deletion to ask about first. What is left on the owner's computers is listed when the work is done and recorded in one place: otherwise the next task can't know what is still on which computer. [`dev-docs/MAINTENANCE.md` Section 10; `dev-docs/WORKFLOW.md` Section 3; `notes/LEFTOVERS.md`]

## 7. Checkups, audits, and recalibration

This kind holds: regular checkups, full reviews, how checks are added and dropped, and recalibrating when the project has drifted from its baseline.

### 7.1 Regular checkups: one list, each item numbered and with a suggestion

Things and rules that nobody looks at on purpose just keep piling up. Do regular checkups: one list, each item numbered with a suggestion, and the owner answers by number. Before clearing, check whether anything still points to it, and make a "still in use" list. [`dev-docs/CHECKUP.md` Sections 4 and 5]

### 7.2 Checks and rules only ever added

Adding a check or a rule every time something goes wrong, and never removing any, makes the process longer and longer, and the agent doesn't notice by itself. When adding one, write down when it can be removed, and have a place to record whether each check has ever caught a problem. Removal takes two steps: first switch to spot checks, then remove if the next checkup still finds nothing caught; the few safety items aren't removed just because they have never caught anything. [`dev-docs/CHECKUP.md` Sections 2 and 6; `dev-docs/WORKFLOW.md` Section 5]

### 7.3 Two things to ask before adding a check

Before adding a check, ask two things: can it be blocked by how the work is done; is the cost high when it goes wrong. For example: in 2017, an engineer at a cloud service, following the playbook, typed one value wrong in a command and removed more servers than intended; the service was down for over 4 hours. What they changed afterward was the tool: it removes servers more slowly and can't go below the minimum that must stay. [`dev-docs/CHECKUP.md` Section 6]

### 7.4 Full reviews too often, with no overall list

A full review every few days, with problems scattered across several reports and no overall list, means the same problem gets checked again and again. A report that copies in the personal information it found can't go into handoff files or be sent out. Reviews look only at the changes since the last time, against an overall list; reports write only the location and which kind, not the content found. [Phase 1 Section 6; `dev-docs/PRIVACY.md` Section 3]

### 7.5 Not far from the baseline, a recalibration can be light

Doing the full one when the last baseline isn't far back costs more and finds less. With no new version released and an owner who can name the few messiest things, use the light tier: one task combines the audit and the document changes, with no packaging, and ends with a load check; if a new version was released or the code's structure changed, do the full one. [Phase 5 Section 1]

## 8. Talking with the owner and settling things

This kind holds: restating, asking, reporting, and confirming; delegation (what needn't be asked); things waiting for the owner; things agreed for later.

### 8.1 Restate before acting; choices come with suggestions

A short instruction often has two readings; following its own, the agent finds out only at the end that it was wrong. Each instruction is first answered with "my understanding", saying which reading was chosen where there are two; things to decide are numbered, each with a suggestion, and the owner can answer only the ones that differ; if the plan has no choices, post it and start. A table for the owner to choose from counts as one item, with its rows lettered (in trials of the kit, numbering went one per row one time and one per table another); a suggestion already given that has to change after checking is changed openly, saying which one and why (a good practice seen in trials of the kit). When suggesting trying something out first, count what it costs on the owner's side too, and write it down: for example, there will be more tasks for the owner to follow, and each one needs its record written when it ends. [`STANDING_INSTRUCTIONS.md` Section 1; `dev-docs/MAINTENANCE.md` Section 3; `dev-docs/WORKFLOW.md` Section 5; Phase 0 Section 2; "what it costs on the owner's side" isn't in the template yet]

### 8.2 Things for the owner to choose counted as asked once written in their own files

Things waiting for the owner to decide, written in their own files, count as asked; in fact the owner never saw them, STATUS doesn't list them either, and they just hang there. Use one list, with STATUS pointing to it; register what goes unanswered that time, delete it when answered. In trials of the kit, the owner said not to write any files while the rules asked for registering and for a conversation archive, and the two clashed; so it is now written: neither is written for now, and the owner is asked once in the reply. [`dev-docs/WORKFLOW.md` Section 11; `dev-docs/TASKS.md` Section 1]

### 8.3 Things agreed "for later" weren't registered

Things promised "for later" are written only in some list, nobody remembers them when the time comes, and they turn up only at a checkup or a recalibration; rules changed without recording a decision are the same. Onto the to-do list on the spot, saying until when; whoever changes a rule records the decision in the same change. In trials of the kit, when the owner said to discuss first and not act yet, even the unanswered things went unregistered; so it is now written that registering them isn't acting. [`dev-docs/WORKFLOW.md` Section 11; `dev-docs/DECISIONS.md` Section 1]

### 8.4 Text for people pushed without first showing the owner the wording

Text for people (for example documentation, release notes) pushed without first showing the owner the exact wording gets changed again and again after pushing, and the commits keep adding up. [`dev-docs/WORKFLOW.md` Section 3; for consolidation, Phase 2 Section 0 item 3]

## 9. Recording decisions and lessons

This kind holds: how decisions are recorded and how much, and how lessons are recorded and brought back to the kit.

### 9.1 Decisions only appended and numbered, with only the number written elsewhere

When the content of a decision is copied into several places, one is always missed when it changes. Decisions are only appended, with numbers; rules, the to-do list, and handoffs point there by number, without copying the content; changing an old one means a new entry, saying "which places were also changed". For the cost of append-only, see 9.2. [`dev-docs/DECISIONS.md` Sections 1 and 2]

### 9.2 The append-only log grew too fast

The decision log is append-only, so what goes in can't be deleted; recorded too often and in too much detail, soon nobody reads it. Each entry copies who said what at what time of day and which options were tried; recording before thinking it through means the same matter gets several entries in one day; and when the rule says only "record after confirmation" and not what not to record, a decision gets recorded every time the owner speaks: with the task's own understanding mixed in, filling in previous days, guesses recorded as decisions, one-time permissions recorded too. Record only what the owner agreed to; record a matter once it is talked through, one entry per matter; set what each entry holds and how long it is (Section 2 item 9); plans and one-time permissions aren't recorded; when the same matter is changed for the third time, stop and think it through again before recording. [`dev-docs/DECISIONS.md` Sections 1 and 2]

### 9.3 Lessons recorded on the spot, one record per event

Recalling afterward misses things. Record lessons on the spot, one short record per event; the project's lessons are written up from those records. [`dev-docs/WORKFLOW.md` Section 12]

## 10. Planning, changes, and finding the cause

This kind holds: planning before acting, how one change goes, finding all places of the same kind, and what to do when the cause can't be found.

### 10.1 Don't guess one package at a time: get real data first, or do a small experiment first

When the cause of a problem can't be seen, guessing one package at a time by feel costs the most time: each package tries only one or two ways, and several tries still don't get it right. Stop as early as you can, at the third change at the latest, and first get real data (for example recorded actions, logs), or make a small tool that shows the raw data; for example, when a data-processing script's result is now and then wrong, first save the input of the run that went wrong, then look. For a problem in the system itself (for example a way of writing something that doesn't work on one version of the system), first make a small test program that tries many ways at once, find the real cause, and then change the real code. [`dev-docs/WORKFLOW.md` Section 6]

### 10.2 Fixing one place without finding all of the same kind

The same pattern is often in more than one place; fixing only the one in sight makes the same problem pop up one package after another. Before fixing, find all of the same kind and change them in one go. The same goes for going from one to many (for example a second platform, a second currency): defaults written when there was only one need a search of their own. [`dev-docs/WORKFLOW.md` Section 3; `dev-docs/DESIGN_RULES.md` 1.6]

### 10.3 Saying "the system can't do it" without checking the documentation

Saying "the system can't do it" without checking the documentation, and making your own, is often worse than what comes built in and takes several more rounds. If nothing was found, say "no way found", and say what was checked. For example, saying a table component can't keep its header fixed and writing your own, when one setting turns it on. [`dev-docs/WORKFLOW.md` Section 6]

## 11. Code, data, and dependencies

This kind holds: how code is divided, what goes into data instead of being hard-coded, what to do when the format of saved data changes, and adding or removing dependencies. No items yet.

## 12. Tests and verification

This kind holds: rules written as tests, what tests protect, passing numbers, and levels of verification.

### 12.1 Rules that tests can block are written as tests

Rules that exist only in writing or on a checklist get forgotten when things are busy and are checked only once in a long while, and in between they get written back in; for example, logs are not to include users' emails, and new code writes them in again. Written as tests that run every time, they are checked every time, for example tests for people's names (fetched at run time, never written into the test), internal numbers, tool names, and the only languages allowed. A new rule test is first tried by deliberately breaking the code: tests have gaps too. For example: in July 2024, a security software company's checking tool had a bug of its own and let a faulty update through; trusting the tool and the earlier updates that had gone fine, the company sent it out, and about 8.5 million computers crashed. [`dev-docs/PRIVACY.md` Section 3; `dev-docs/DESIGN_RULES.md` 1.10; `dev-docs/CHECKUP.md` Section 6; for "write other rules as tests too", the template has only the checkup item on newly added rules (`dev-docs/CHECKUP.md` Section 3)]

### 12.2 Tests that don't protect what they should

Four common kinds of wasted tests: fake tests, where the part to be protected is replaced by a stand-in, so the test still passes when the real thing breaks; tests that grade themselves, where the expected answer is copied from what the code outputs now, so when the code is wrong, the answer is wrong too; tests that pick at details, checking internal names or how many times a function is called, so they fail when the code is written another way although the behavior hasn't changed; and empty runs, where 10 inputs are given and none is processed, so with no output there is nothing to fail and the check still reports "all passed". So only what actually ran counts as verified: be able to say how many actually ran and how many passed; when something should have been processed and nothing was, it does not count as verified. For "no input" itself, write a separate test that says what the result should be then. [`dev-docs/ARCHITECTURE.md` Section 4; `dev-docs/WORKFLOW.md` Section 4]

Scan and check scripts often report 0 in four situations: no words to look for were given, the folder is empty, a file can't be read, or the check itself failed. So a run that couldn't check stops and says so, never reporting 0. Four more things are easily missed when writing such scripts: to enforce "must not write into a certain folder", compare real paths (the folder may be a link); don't check with assertions that can be switched off; read only regular files (a pipe makes the script wait forever, and a link must be checked for where it points); don't hard-code the range of what an ID looks like. [`dev-docs/MAINTENANCE.md` Section 5; `dev-docs/PRIVACY.md` Section 3]

One project kept its source code in one language and stored translations separately. An input filter compared the checksum of a word with a set of fixed values to decide whether to block the input. Searching the source for text in other languages missed the entire word list. A separate check can compare checksums of the content at preview and confirmation to make sure the program processes what the user saw. Removing both checks would also remove that protection. Follow each fixed value to the decision it affects. What gets compared? What changes as a result? The filter asks, "Is this word on the list?" The preview check asks, "Is this still the same content?" Ask the same questions about encoded text and strings assembled at run time. [Phase 3 Section 2]

### 12.3 Write down the passing number before measuring

A problem that comes and goes is easily called "fixed" when it doesn't show in a few tries after the fix. Before measuring, write down how to measure and what counts as passing; first measure how often it happens on the unfixed version, then after the fix push it more times the same way; don't change the pass mark after measuring. [`dev-docs/WORKFLOW.md` Section 3]

### 12.4 Full packaging and installing even for small changes

Packaging and installing after every small change looks safe but costs the most time: what takes time is often not the tests but the number of packaging and install rounds, and the steps the owner has to do by hand each time. Small changes get only light verification; package and do full verification once enough items have built up, or when something can only be verified on the owner's side. For example, a website project redeploys after every one-line text change, and deploying is much slower than changing the text. [`dev-docs/WORKFLOW.md` Section 4]

### 12.5 A canceled operation still reported success

A feature that saves a cleaned copy of a file: the copy was first written as a temporary file, and before it was verified, the user canceled; the old run's "success" came back a little later and set the state to "done", after the user had already retried. Tests that only follow the normal path to the end don't catch this. Add a test that follows this path and looks at the original file, the name of the output file, and the final state. Keep the input that failed; if it holds personal information, keep the steps to reproduce it with that information removed instead. [`dev-docs/ARCHITECTURE.md` Section 4]

## 13. The interface and what people see

This kind holds: mock-ups before UI changes, layout, accessibility, the same thing shown in several places, and what is said to users.

### 13.1 Look at a mock-up before UI changes (projects with a user interface)

The effect of an interface change shows only after installing, so working from words alone, the same place often takes several rounds. First give screenshots, simulated images, or a small mock-up that can be clicked, and write the code after the owner chooses. For example, an online shop changing its checkout page first draws two or three layouts for the owner to pick from. [`dev-docs/WORKFLOW.md` Section 9, optional]

### 13.2 The consolidation plan didn't count the rounds that only show after installing (projects with a user interface)

Interface fixes can't be verified where the code is written, and whether they worked shows only after installing: the first fix often doesn't work, and the second can break something else. Plans for consolidation or big changes have to count the rounds of changes after installing. [Phase 2 Section 4; `dev-docs/WORKFLOW.md` Section 9; "count the rounds after installing" isn't in the template yet]

### 13.3 Making a separate thing that has to match the real one

Making a separate thing that has to match the real one (for example screenshots in the documentation, a printed manual) means changing it along with every change, and its list of things to follow keeps growing. Think first about whether it is worth it. Only the `.md` of the owner's files is copied, leaving the `.docx` of the same name in the package: the project's copy changes, and the `.docx` would not. In trials of the kit, only the `.md` was copied, and then the owner was asked about it as if it were left undone. [`dev-docs/DESIGN_RULES.md` Section 4, optional; `HANDOFF` Section 1]

## 14. Tools, environment, packaging, and installing

This kind holds: what the tools can do, where the work is done, packaging and installing, backups, and switching tools or computers.

### 14.1 Not all of the code could be built where it was written

Where the agent writes code, it can't always build and test all of it (for example building needs a tool that only one system has, or tests need a real device). What can't be built can only be checked by reading, and mistakes are found only once it reaches the owner, each wasting an install round. At kickoff, find out how much can be built and tested, and tell the owner about what can't. [`dev-docs/MAINTENANCE.md` Section 2; `AGENTS.md` Section 5; this file Section 2 item 15]

### 14.2 Install it once for real on a computer that has never had it

On the development machine everything is already installed and signed in, so many problems don't show there. Installing the package that will really be shipped, following the instructions, on a machine that has never had it often finds problems the development machine can't, and the earlier the better. For example, the development machine has long had the libraries a command-line tool needs; on a new computer, its first run says something is missing. [Phase 3 Section 4; this file Section 2 item 3]

### 14.3 Back up before installing, and compare counts before and after

Back up before installing, and compare the number of users' items before and after installing; what is to be deleted on the owner's computer is written as commands for the owner to run. For example: in 2017, at a code hosting site, someone who thought they were on the standby server deleted the live database; only then did it turn out that most of its several kinds of backup didn't work, because nobody was responsible for trying a restore. They restored from a copy 6 hours old and lost about 6 hours of data. Reworking an existing project is the same: in trials of the kit, the agent said how the old files would be kept safe, but not how to roll back if consolidating went wrong; so the old-to-new table starts with a line on how to roll back. [`dev-docs/MAINTENANCE.md` Section 8; `AGENTS.md` 6.9, optional; Phase 2 Section 0]

## 15. Releasing and going public

This kind holds: checks before a release, the last package, what the official version leaves out, repositories and versions, and what is arranged after a release.

### 15.1 When fix packages pile up, settle on "the last package"

Before release, fix packages come one after another, each bringing in new small changes, and it doesn't stop. Then ask the owner to settle on a "last package": after that, record without fixing, with exceptions only for crashes, data loss, privacy problems, and failing to install. [Phase 3 Section 3]

### 15.2 Treating the official version as "the development version with a new version number"

Shipping the development version with a new version number as the official one sends out the development tools, internal numbers, the development repository's name, and the changelog entries that belong only to development versions with it; checking only "matches what was tested" and "no personal information" finds none of these, nor links that lead to the wrong place. From the first day, keep a list of "what to take out of the official version" (Section 2 item 4); check everything pushed, including the commit messages and every link. [`dev-docs/MAINTENANCE.md` Section 9; Phase 3 Sections 2 and 4]

## 16. Privacy, keys, and things hard to change

This kind holds: personal information and keys, real data that shouldn't be public, names that are hard to change, and things that can't be taken back.

### 16.1 Tests and examples used real data that shouldn't be public

Real data dropped casually into tests and examples (for example real emails, order numbers, phone numbers) stays in the commit history once pushed; changing the files doesn't remove it, and clearing it means rewriting history. Tests and examples use only public or made-up data. Keys are the same: once pushed, they can't be taken back. For example: a company that tracks leaked keys said in its annual report that more than 23 million new keys appeared in public commits in 2024, and that 70% of those leaked in 2022 still worked when the report came out. [Phase 0 Section 5; `dev-docs/ARCHITECTURE.md` Section 4; keys: `AGENTS.md` 6.1 item 1]

### 16.2 Hard-to-change choices weren't explained at the start

Some names are written into the project on the first day (for example the software package's identifier, the names for storing data and keys, the repository name), and nobody explains where they will be seen or what changing them later would cost; only when going public does it turn out they can't be changed, or carry something not meant to be public. On the first day, explain this in plain words, and record a decision once the owner decides. For example, a website starts on a temporary domain; when it is changed after the users grow, all the old links break. [`dev-docs/PRIVACY.md` Section 2; `dev-docs/MAINTENANCE.md` Section 11; `AGENTS.md` 6.8]

## 17. Tasks, handoffs, and helpers

This kind holds: how tasks are split, when to hand off, context, review by another agent, parallel work, and quota and money.

### 17.1 Tasks split by which files they may change; hand off when long

When several tasks change the same file, they overwrite each other. Divide the work by which files each task can change, with each file belonging to one task only. When a task has gone on long, hand it off; the handoff file writes only what STATUS doesn't have. [`dev-docs/WORKFLOW.md` Section 1; `dev-docs/TASKS.md` Sections 4 and 5]

### 17.2 Doing and checking kept apart (changes that are hard to undo, touch privacy, or change how data is stored)

The task doing the work says "done" itself and often misses what it didn't think of. For these kinds of changes, open a separate task that only checks: it doesn't change code; it works out checksums itself, compares file by file, runs the tests, and doesn't take the other side's results as its own. Review comments from outside are also checked independently before being used. For example: in 2012, a securities trading firm installed new software on 8 servers and missed one, with no second person checking; after the market opened, that server ran old code that was no longer in use, and the firm lost more than $460 million in 45 minutes. [`dev-docs/TASKS.md` Section 6, optional]

### 17.3 Helpers working in parallel aren't always faster

Helpers working in parallel aren't always faster, and are sometimes slower than one task doing it alone. Measure on a small piece first. [`AGENTS.md` 6.5; `dev-docs/TASKS.md` Section 5; "measure on a small piece first" isn't in the template yet]

## 18. Outside data and services, and things with dates

This kind holds: using other people's data and services (terms, credits, things that expire), and things with dates. No items yet.

## 19. Others

This kind holds: items that really can't be sorted. No items yet.
