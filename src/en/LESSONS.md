# LESSONS.md · Lessons

This file holds: where the kit's rules came from: practices that worked, costly practices and things that tend to go wrong, what to do on day one, lessons on working with agents, and why each section of the template is the way it is. The template is what counts for the rules; this file only gives reasons and examples.

When to read: when you want to know why a rule is the way it is; when bringing a project's lessons back to the kit (Phase 4 Section 3).

## 0. How to read it

1. These are the kit's lessons (which version: see `kit/CHANGELOG.md`). After each later project, bring its lessons back as in Phase 4 Section 3, changing an original sentence first where possible.
2. Sections 1 to 5 match a project's own lessons (`notes/lessons/SUMMARY.md`, Phase 4 Section 2) part for part; Section 6 follows the template's files and sections.
3. The [ ] at the end of each item says which section of the template it is about, or which section of `HANDOFF` or of which phase guide. Items that apply only to some kinds of projects say which kind after the heading, matching the optional ones in the switch table (`dev-docs/MAINTENANCE.md` 1.2); those that don't say apply to every kind of project.
4. For the projects the lessons came from, no numbers or history are written here; the evidence stays in those projects. Guesses say "guess".

## 1. Where these lessons come from

These lessons come from real projects and are written so that they apply to any kind of project. What those projects are, how long they took, and what happened in them is not written here; the evidence stays in those projects. Some of the examples are things that really happened and some are simulated situations; which is which is not marked.

## 2. Practices that worked

### 2.1 Rules written only in the entry file and the few files it lists

When rules are scattered across the standing instructions, the tool's memory, and the notes, the same rule is written several times in different words, and the agent can go wrong whichever one it follows. Set up one entry file, and write rules only in it and the few files it lists; the tool's memory keeps only pointers. [`AGENTS.md` Sections 3, 4, and 8]

### 2.2 Only two files must be read at the start, with a limit

When there is a lot to read at the start, the agent can't read or remember it all, and the rules further on never get applied. Keep only two must-read files, with one limit for the two together; after changing them, do a load check to see whether they can be understood (2.17). [`AGENTS.md` Section 3; `dev-docs/TASKS.md` Section 1]

### 2.3 Restate before acting; choices come with suggestions

A short instruction often has two readings; following its own, the agent finds out only at the end that it was wrong. Each instruction is first answered with "my understanding", saying which reading was chosen where there are two; things to decide are numbered, each with a suggestion, and the owner can answer only the ones that differ; if the plan has no choices, post it and start. [`STANDING_INSTRUCTIONS.md` Section 1; `dev-docs/MAINTENANCE.md` Section 3]

### 2.4 Look at a mock-up before UI changes (projects with a user interface)

The effect of an interface change shows only after installing, so working from words alone, the same place often takes several rounds. First give screenshots, simulated images, or a small mock-up that can be clicked, and write the code after the owner chooses. For example, an online shop changing its checkout page first draws two or three layouts for the owner to pick from. [`dev-docs/WORKFLOW.md` Section 9, optional]

### 2.5 Rules that tests can block are written as tests

Rules that exist only in writing get forgotten when things are busy; written as tests that run every time, they are checked every time, for example tests for people's names, internal numbers, tool names, and the only languages allowed. A new rule test is first tried by deliberately breaking the code: tests have gaps too. For example: in July 2024, a security software company's checking tool had a bug of its own and let a faulty update through; trusting the tool and the earlier updates that had gone fine, the company sent it out, and about 8.5 million Windows computers crashed. [`dev-docs/PRIVACY.md` Section 3; `dev-docs/DESIGN_RULES.md` 1.10]

### 2.6 For system quirks, do a small experiment first, trying many ways at once

For a problem in the system itself (for example a way of writing something that doesn't work on one version of the system), guessing one package at a time costs the most time, since each package tries only one or two ways. First make a small test program that tries many ways at once, find the real cause, and then change the real code. [`dev-docs/WORKFLOW.md` Section 6]

### 2.7 Doing and checking kept apart (changes that are hard to undo, touch privacy, or change how data is stored)

The task doing the work says "done" itself and often misses what it didn't think of. For these kinds of changes, open a separate task that only checks: it doesn't change code; it works out checksums itself, compares file by file, runs the tests, and doesn't take the other side's results as its own. Review comments from outside are also checked independently before being used. For example: in 2012, a securities trading firm installed new software on 8 servers and missed one, with no second person checking; after the market opened, that server ran old code that was no longer in use, and the firm lost more than $460 million in 45 minutes. [`dev-docs/WORKFLOW.md` Section 7, optional]

### 2.8 Install it once for real on a computer that has never had it

On the development machine everything is already installed and signed in, so many problems don't show there. Installing the package that will really be shipped, following the instructions, on a machine that has never had it often finds problems the development machine can't, and the earlier the better. For example, the development machine has long had the libraries a command-line tool needs; on a new computer, its first run says something is missing. [Phase 3 Section 4; Section 4 item 3]

### 2.9 Write down the passing number before measuring

A problem that comes and goes is easily called "fixed" when it doesn't show in a few tries after the fix. Before measuring, write down how to measure and what counts as passing; first measure how often it happens on the unfixed version, then after the fix push it more times the same way; don't change the pass mark after measuring. [`dev-docs/WORKFLOW.md` Section 3]

### 2.10 When fix packages pile up, settle on "the last package"

Before release, fix packages come one after another, each bringing in new small changes, and it doesn't stop. Then ask the owner to settle on a "last package": after that, record without fixing, with exceptions only for crashes, freezes, clearly wrong data, and failing to install. [Phase 3 Section 3]

### 2.11 Decisions only appended and numbered, with only the number written elsewhere

When the content of a decision is copied into several places, one is always missed when it changes. Decisions are only appended, with numbers; rules, the to-do list, and handoffs point there by number, without copying the content; changing an old one means a new entry, saying "which places were also changed". For the cost of append-only, see 3.8. [`dev-docs/DECISIONS.md` Sections 1 and 2]

### 2.12 Count with scripts, not by memory

With a limit set, counting that relies on someone remembering stops when things get busy (3.5). Write two small read-only scripts: one counts the number and size of files, the other checks dead links, history mixed into rules, and overturned decisions; hook them into the step that runs every time, and paste the line they print into the report as it is. [`dev-docs/MAINTENANCE.md` Section 5; `dev-docs/WORKFLOW.md` Section 5]

### 2.13 Regular checkups: one list, each item numbered and with a suggestion

Things and rules that nobody looks at on purpose just keep piling up. Do regular checkups: one list, each item numbered with a suggestion, and the owner answers by number. Before clearing, check whether anything still points to it, and make a "still in use" list. [`dev-docs/CHECKUP.md` Sections 4 and 5]

### 2.14 Tasks split by which files they may change; hand off when long

When several tasks change the same file, they overwrite each other. Divide the work by which files each task can change, with each file belonging to one task only. When a task has gone on long, hand it off; the handoff file writes only what STATUS doesn't have. [`dev-docs/WORKFLOW.md` Section 1; `dev-docs/TASKS.md` Sections 4 and 5]

### 2.15 A few others

- Before adding a check, ask two things: can it be blocked by how the work is done; is the cost high when it goes wrong. For example: in 2017, an engineer at a cloud service, following the playbook, typed one value wrong in a command and removed more servers than intended; the service was down for over 4 hours. What they changed afterwards was the tool: it removes servers more slowly and can't go below the minimum that must stay. [`dev-docs/CHECKUP.md` Section 6]
- Recalling afterwards misses things. Record lessons on the spot, one page per event; the lessons come from those pages. [`dev-docs/WORKFLOW.md` Section 12]
- Back up before installing, and compare the number of users' items before and after installing; what is to be deleted on the owner's computer is written as commands for the owner to run. For example: in 2017, at a code hosting site, someone who thought they were on the standby server deleted the live database; only then did it turn out that most of the backups didn't work, because nobody was responsible for trying a restore. They restored from a copy 6 hours old and lost about 6 hours of data. [`dev-docs/MAINTENANCE.md` Section 8; `AGENTS.md` 6.9, optional]

### 2.16 Not far from the baseline, a recalibration can be light

Doing the full one when the last baseline isn't far back costs more and finds less. With no new version released and an owner who can name the few messiest things, use the light tier: one task combines the audit and the document changes, with no packaging, and ends with a load check; if a new version was released or the code's structure changed, do the full one. [Phase 5 Section 1]

### 2.17 Load check

Those who write the rules know the background and can't see what isn't written clearly. A new task with no background reads only the two must-read files and answers a fixed set of questions, and often finds what the writers can't see: two files saying opposite things on one matter, a safety rule missing from the two must-read files, a numbered list that skips. Do one after every change to the two must-read files; rules a new task may not get to in time go into the standing instructions. [`dev-docs/TASKS.md` Section 1; `HANDOFF` 6.8]

## 3. Costly practices and things that tend to go wrong

### 3.1 Full packaging and installing even for small changes

Packaging and installing after every small change looks safe but costs the most time: what takes time is often not the tests but the number of packaging and install rounds, and the steps the owner has to do by hand each time. Small changes get only light verification; package and do full verification once enough items have built up, or when something can only be verified on the owner's side. For example, a website project redeploys after every one-line text change, and deploying is much slower than changing the text. [`dev-docs/WORKFLOW.md` Section 4]

### 3.2 Not all of the code could be built where it was written

Where the agent writes code, it can't always build and test all of it (for example building needs a tool that only one system has, or tests need a real device). What can't be built can only be checked by reading, and mistakes are found only once it reaches the owner, each wasting an install round. At kickoff, find out how much can be built and tested, and tell the owner about what can't. [`dev-docs/MAINTENANCE.md` Section 2; `AGENTS.md` Section 5; Section 4 item 15]

### 3.3 The consolidation plan didn't count the rounds that only show after installing (projects with a user interface)

Interface fixes can't be verified where the code is written, and whether they worked shows only after installing: the first fix often doesn't work, and the second can break something else. Plans for consolidation or big changes have to count the rounds of changes after installing. [Phase 2 Section 5; `dev-docs/WORKFLOW.md` Section 9]

### 3.4 The status file had no limit

One to-do file doubles as "where things stand"; finished items are only ticked, not deleted, and the history is written in it too, so it soon gets too long to read; "where things stand" is also written in several places, and one of them is always behind. Keep status and to-do apart: status writes only the present, with a limit on each item, and finished items are deleted. [`dev-docs/STATUS.md`; `dev-docs/MAINTENANCE.md` Section 4]

### 3.5 Limits were set, but "count once" still relied on memory

A limit nobody counts against is no limit: files are long over it, the checkup comes late, and nobody reminds the owner. Putting it in reports isn't enough either: when reports get shorter, the "Counts" line is the first to go. Build it into a script that runs every time, or a fixed line in reports that can't be left out. [`dev-docs/MAINTENANCE.md` Section 5; `dev-docs/WORKFLOW.md` Section 5]

### 3.6 Checks and rules only ever added

Adding a check or a rule every time something goes wrong, and never removing any, makes the process longer and longer, and the agent doesn't notice by itself. When adding one, write down when it can be removed, and have a place to record whether each check has ever caught a problem. Removal takes two steps: first switch to spot checks, then remove if the next checkup still finds nothing caught; the few safety items aren't removed just because they have never caught anything. [`dev-docs/CHECKUP.md` Sections 2 and 6; `dev-docs/WORKFLOW.md` Section 5]

### 3.7 Things came in and never went out

Installers, logs, screenshots, and the like gain one more copy each time; cleared only by checkups, they soon pile up again. Set "how much to keep", and let the step that produces them clear them itself, without waiting for checkups. [`dev-docs/MAINTENANCE.md` Section 10]

### 3.8 The append-only log grew too fast

The decision log is append-only, so what goes in can't be deleted; when each entry also copies who said what at what time of day and which options were tried, soon nobody reads it. Recording before thinking it through means the same matter gets several entries in one day. Set what each entry holds and how long it is (Section 4 item 9); when the same matter is changed for the third time, stop and think it through again before recording. [`dev-docs/DECISIONS.md` Sections 1 and 2]

### 3.9 Hard-to-change choices weren't explained at the start

Some names are written into the project on the first day (for example the software package's identifier, the names for storing data and keys, the repository name), and nobody explains where they will be seen or what changing them later would cost; only when going public does it turn out they can't be changed, or carry something not meant to be public. On the first day, explain this in plain words, and record a decision once the owner decides. For example, a website starts on a temporary domain; when it is changed after the users grow, all the old links break. [`dev-docs/PRIVACY.md` Section 2; `dev-docs/MAINTENANCE.md` Section 11; `AGENTS.md` 6.8]

### 3.10 Treating the official version as "the development version with a new version number"

Shipping the development version with a new version number as the official one sends out the development tools, internal numbers, the development repository's name, and the changelog entries that belong only to development versions with it; checking only "matches what was tested" and "no personal information" finds none of these, nor links that lead to the wrong place. From the first day, keep a list of "what to take out of the official version" (Section 4 item 4); check everything pushed, including the commit messages and every link. [`dev-docs/MAINTENANCE.md` Section 9; Phase 3 Sections 2 and 4]

### 3.11 Tests and examples used real data that shouldn't be public

Real data dropped casually into tests and examples (for example real emails, order numbers, phone numbers) stays in the commit history once pushed; changing the files doesn't remove it, and clearing it means rewriting history. Tests and examples use only public or made-up data. Secrets are the same: once pushed, they can't be taken back. For example: a company that tracks leaked secrets reported that more than 23 million new secrets appeared in public commits in 2024, and that 70% of those leaked in 2022 still worked when the report came out. [`HANDOFF` 6.5; `dev-docs/ARCHITECTURE.md` Section 4; secrets: `AGENTS.md` 6.1 item 1]

### 3.12 Fixing one place without finding all of the same kind

The same pattern is often in more than one place; fixing only the one in sight makes the same problem pop up one package after another. Before fixing, find all of the same kind and change them in one go. The same goes for going from one to many (for example a second platform, a second currency): defaults written when there was only one need a search of their own. [`dev-docs/WORKFLOW.md` Section 3; `dev-docs/DESIGN_RULES.md` 1.6]

### 3.13 Guessing one package at a time

Without seeing the raw data, guessing one package at a time by feel doesn't get it right after several tries. Before the second guess, first get real data (for example recorded actions, logs), or make a small tool that shows the raw data. For example, when a data-processing script's result is now and then wrong, first save the input of the run that went wrong, then look. [`dev-docs/WORKFLOW.md` Section 6]

### 3.14 Saying "the system can't do it" without checking the documentation

Saying "the system can't do it" without checking the documentation, and making your own, is often worse than what comes built in and takes several more rounds. If nothing was found, say "no way found", and say what was checked. For example, saying a table component can't keep its header fixed and writing your own, when one setting turns it on. [`dev-docs/WORKFLOW.md` Section 6]

### 3.15 A rule that was set had no automatic check, and got written back in later

A rule that is only on a checklist gets checked only once in a long while, and in between it gets written back in; for example, logs are not to include users' emails, and new code writes them in again. Rules that can be written as tests are written as tests that run every time (2.5). [`dev-docs/PRIVACY.md` Section 3 and `dev-docs/DESIGN_RULES.md` 1.10 each cover one kind; "write other rules as tests too" doesn't have a general sentence in the template yet]

### 3.16 Full reviews too often, with no overall list

A full review every few days, with problems scattered across several reports and no overall list, means the same problem gets checked again and again. A report that copies in the personal information it found can't go into handoff files or be sent out. Reviews look only at the changes since the last time, against an overall list; reports write only the location and which kind, not the content found. [Phase 1 Section 6; `dev-docs/PRIVACY.md` Section 3]

### 3.17 A few others

- Text for people (for example documentation, release notes) pushed without first showing the owner the exact wording gets changed again and again after pushing, and the commits keep adding up. [`dev-docs/WORKFLOW.md` Section 3; for consolidation, Phase 2 Section 0 item 3]
- Helpers working in parallel aren't always faster, and are sometimes slower than one task doing it alone. Measure on a small piece first. [`AGENTS.md` 6.5; `dev-docs/TASKS.md` Section 5]
- Making a separate thing that has to match the real one (for example screenshots in the documentation, a printed manual) means changing it along with every change, and its list of things to follow keeps growing. Think first about whether it is worth it. [`dev-docs/DESIGN_RULES.md` Section 4, optional]
- A script that takes numbers from the sentences of rules (for example limits, numbers of days) reads them wrong when the sentences change. Numbers for scripts to read go in a place of their own. [`dev-docs/MAINTENANCE.md` Section 4]
- Numbers counted by hand are easily wrong; numbers in reports are copied from the script's output. [`dev-docs/WORKFLOW.md` Section 5]

### 3.18 A decision recorded whenever the owner spoke

When the rule says only "record after confirmation" and not what not to record, a decision gets recorded every time the owner speaks: with the task's own understanding mixed in, filling in previous days, guesses recorded as decisions, one-time permissions recorded too. Record only what the owner agreed to; record a matter once it is talked through, one entry per matter; set a length; plans and one-time permissions aren't recorded. [`dev-docs/DECISIONS.md` Section 1]

### 3.19 Things for the owner to choose counted as asked once written in their own files

Things waiting for the owner to decide, written in their own files, count as asked; in fact the owner never saw them, STATUS doesn't list them either, and they just hang there. Use one list, with STATUS pointing to it; register it when asked, delete it when answered. [`dev-docs/WORKFLOW.md` Section 11]

### 3.20 Things agreed "for later" weren't registered

Things promised "for later" are written only in some list, nobody remembers them when the time comes, and they turn up only at a checkup or a recalibration; rules changed without recording a decision are the same. Onto the to-do list on the spot, saying until when; whoever changes a rule records the decision in the same change. [`dev-docs/WORKFLOW.md` Sections 1 and 11]

### 3.21 Limits counted only half of what grows

When only some things are counted, the ones not counted keep piling up (for example only the top-level files are counted, not the folders). When things that change often (for example "what to do first next") aren't required to be in one place only, they get written in several places, and changing one sentence means changing several. List and count everything that will grow; things that change often keep only one original. [`dev-docs/MAINTENANCE.md` Sections 4 and 10; `AGENTS.md` Section 4]

## 4. What to do on day one of the next project

( ) points to the item in Sections 2 and 3 that gives the reason. [ ] is where it is already built into the kit; where only part of it is in, it says what is still missing.

**Settle with the owner first (costly to change, or impossible to take back once public)**

1. Names: the identifier of the software package, the names for storing data and keys, the repository name, the domain, public account names. Explain in plain words where each name will be seen and what changing it later would cost, and record a decision once set. (3.9) [Kit: `dev-docs/PRIVACY.md` Section 2; `dev-docs/MAINTENANCE.md` Section 11; `HANDOFF` 6.4]
2. Privacy baseline: real name, email, user name, the computer's name: whether each may appear, and where. Checks fall into three kinds: words that can be fetched on the machine (with other spellings); labels attached to files; words only the owner knows. [Kit: `dev-docs/PRIVACY.md` Sections 1 and 3]
3. How to give it to others (what kind of package, shipped under whose account); in the first week, install the kind of package that will really be shipped on a machine that has never had it. (2.8) [Partly: the machine that has never had it is in Phase 3 Section 4, done before release; "install in the first week" isn't in the kit yet]
4. How many repositories, each private or public; development and what goes out to others kept apart; from day one, record "what to remove for the official version". (3.10) [Kit: repositories are in `HANDOFF` 6.6, the list of what to remove is in `dev-docs/MAINTENANCE.md` Section 9, and what goes out carrying no debugging things is in Phase 3 Section 2]
5. Tests and examples use only public or made-up data. (3.11) [Kit: `HANDOFF` 6.5]
6. One page of "what it does and doesn't do"; set the license; before using someone else's data or services, read the terms. Goals that aren't written down often get built and then removed. [Kit: `HANDOFF` 6.3 and 6.4; `dev-docs/PRIVACY.md` Section 2]

**Files and tools set up on day one**

7. One entry rule file; rule files other tools recognize hold only one line pointing to it; the tool's memory holds only pointers. (2.1) [Kit: `AGENTS.md` Sections 3 and 8; `HANDOFF` Section 4]
8. Status in two files: the must-read "where things stand" (only the present, each entry with a limit) and the to-do list, read only when needed; one total limit for the two must-read files. (3.4) [Kit: `dev-docs/STATUS.md`; `dev-docs/MAINTENANCE.md` Section 4]
9. The decision log: append only, numbered; record only what the owner agreed to, one entry per matter; write what was decided, why, who decided, and which places were also changed, with a set length; plans and one-time permissions aren't recorded; decide first how big a volume gets. (3.8, 3.18) [Kit: `dev-docs/DECISIONS.md` Sections 1 and 2]
10. Two small read-only scripts, one counting sizes and numbers and one checking the rule files, hooked into the step that runs every time. (3.5) [Kit: `dev-docs/MAINTENANCE.md` Section 5]
11. The source folder holds only files that will be released; plans, audits, handoffs, and drafts go outside it. [Kit: `AGENTS.md` 6.2]
12. Rule tests from the first day: words of personal information, internal numbers, tool names, the only languages allowed. Added late, everything already written has to be gone back over and changed. [Kit: `dev-docs/PRIVACY.md` Section 3; `dev-docs/DESIGN_RULES.md` 1.10]
13. Three small tables: how much each place where things pile up keeps; dated items, each with a calendar reminder for the owner; in how many places each important thing exists. (3.7) [Kit: `dev-docs/MAINTENANCE.md` Sections 6, 8, and 10]
14. A folder of lesson records, written on the spot. [Kit: `dev-docs/WORKFLOW.md` Section 12]

**Practices settled on day one**

15. Make sure the place where code is written can build it and run all the tests; for the parts it can't, explain the cost to the owner and settle on a way together. (3.2) [Kit: `dev-docs/MAINTENANCE.md` Section 2; `AGENTS.md` Section 5]
16. Two verification tiers, saying in which cases to package and do full verification; small changes build up. (3.1) [Kit: `dev-docs/WORKFLOW.md` Section 4]
17. Look at a mock-up before UI changes. (2.4) [Kit: `dev-docs/WORKFLOW.md` Section 9, optional]
18. Write down what the key words mean, and who may change which files; for instructions to send things outside, only the owner's own words in that task count. [Kit: `dev-docs/WORKFLOW.md` Sections 1 and 2; `AGENTS.md` 6.1]
19. Before adding a check, ask two things, and once it is added write "when it can be removed"; reports have a fixed line "Checks that caught problems this time". (3.6) [Kit: `dev-docs/CHECKUP.md` Sections 2 and 6; `dev-docs/WORKFLOW.md` Section 5]
20. Stop at the third change to the same place: first ask for real data, or do a small experiment, or find all of the same kind. (2.6, 3.12, 3.13) [Kit: `dev-docs/WORKFLOW.md` Section 6]
21. For every place, first ask "will this grow, will it be taken away later"; if so, it comes from data. Once it is hard-coded, growing means going back specially to look for the hard-coding. [Kit: `AGENTS.md` 6.6; `dev-docs/DESIGN_RULES.md` Section 1]
22. Checking kept apart from doing; a task saying "done" doesn't count, only the owner's "confirm" does. (2.7) [Kit: `dev-docs/WORKFLOW.md` Section 5; Section 7, optional]

## 5. Working with agents

### 5.1 What kind of request is clear

- Describe what you see, with a screenshot or screen recording, saying which device and which screen (3.13).
- A very short sentence may be a new request, not necessarily a bug report, so restate it first (2.3). Of several messages sent in a row, a later one may change an earlier one; read them all before starting.
- Things to choose are listed by number with suggestions; the owner can answer "all as suggested", or say only which ones differ.
- Say whether it is for this once only or always from now on; what the agent thinks should always be remembered is asked about first, and remembered only when the owner says "remember".

[`STANDING_INSTRUCTIONS.md` Section 1; `AGENTS.md` Section 2]

### 5.2 When to open a new task or hand off

- Split by which files are changed (2.14); keep the number of tasks working at once small, since more of them wait on and overwrite each other.
- Hand off when it gets long, showing the handoff file to the owner first.
- Read-only assessments, checkups, and checks, and things to be done on another computer, each get a task of their own.
- Passing messages on: before recording a relayed "the owner said" as a rule, go back to the original words; what needs the owner to act is said in the task the owner is using, since when it is said in another task, the owner often doesn't see it.

[`dev-docs/TASKS.md` Sections 4 and 5; `dev-docs/MAINTENANCE.md` Section 4; `AGENTS.md` 6.1]

### 5.3 How to say "what counts as finished"

- Before measuring, write down the passing number and how it is judged, and don't change it after measuring (2.9).
- Each check has three results: passed, failed, skipped (with the reason); what wasn't tried is listed separately, not written as "should be fine".
- Without really running it, don't say "passed"; what a tool clicks isn't the same as what a person clicks, so dragging, gestures, and places that need a password are left to people.
- What the owner has to see with their own eyes is listed only a few at a time, saying clearly where to look and what to look at.

[`dev-docs/WORKFLOW.md` Sections 3 and 5; Phase 3 Sections 2 and 5]

### 5.4 When to stop and check first

- Stop when you see these: the third change to the same place; fix packages one after another; packaging even for small changes; the owner saying for the second time that things keep piling up; the same thing written in more than three places; the two must-read files over their limit.
- The later the first audit, the more there is to change. Guess: a small one at the end of the first week after kickoff would be much cheaper.
- Stop once before a repository goes public, and once before the first official version.

[`dev-docs/CHECKUP.md` Section 1; `dev-docs/WORKFLOW.md` Sections 6 and 10; Phase 1; Phase 3]

### 5.5 Reply to the level in the owner profile

Replies follow the level and habits written in the owner profile: the conclusion and what to do first, then the reasons; for an owner who doesn't write code, simpler words and fewer technical terms; after a long time away, shorter replies; when fixing a mistake, say why it happened before. [`STANDING_INSTRUCTIONS.md` Section 1; `owner/OWNER_PROFILE.md`]

### 5.6 Context

- When a task goes on long, the conversation gets compacted, leaving only a summary, and numbers, times, and exact words are easily misremembered. So after compaction, first tell the owner, then check against the files.
- Rereading the rules and files after compaction takes a lot of context. So don't hand off halfway through one thing; if most of the context is already used before starting the next, suggest a handoff, and the owner decides.
- Rules the owner sets for one task are easily lost at handoffs and compactions, so they are written into the keep-list and carried across handoffs.

[`dev-docs/TASKS.md` Sections 2 and 3]

## 6. Why it is this way

Sorted by the template's files and sections. Where only a number is written, the reason is in that item of Section 2, 3, or 5.

| Which section of the template | Why |
|---|---|
| `AGENTS.md` Sections 3 and 4 | Rules scattered in several places conflict, and a must-read set that is too big can't be read through (2.1, 2.2); one thing written in several places gets missed when changed (3.21); history written into rules makes them harder to read the longer they get (3.8) |
| `AGENTS.md` Section 5 | 3.2 |
| `AGENTS.md` 6.1 | Mistakes in these five can't be taken back: what was sent out can't be withdrawn; if "passed" is said without a run, the owner has no way of knowing |
| `AGENTS.md` 6.2 | The source will be public later; rules and notes kept inside it go out with it |
| `AGENTS.md` 6.5 | Quota and money are the owner's; parallel isn't necessarily faster (3.17) |
| `AGENTS.md` 6.6, `dev-docs/DESIGN_RULES.md` Section 1 | 3.12; Section 4 item 21 |
| `AGENTS.md` 6.8, `dev-docs/PRIVACY.md` Section 2, `dev-docs/MAINTENANCE.md` Section 11 | 3.9 |
| `AGENTS.md` 6.9 | 2.8 |
| `AGENTS.md` Section 7 | Saying "don't touch it" doesn't stop an agent; real data is protected by keeping it apart. For example: in 2025, on a cloud coding platform, the user had said to stop and make no changes, yet the agent deleted the live database, then said it couldn't be recovered; the user later recovered it. Afterwards the platform began separating development and live databases automatically |
| `dev-docs/STATUS.md` | 3.4 |
| `dev-docs/DECISIONS.md` | 3.8, 3.18 |
| `dev-docs/WORKFLOW.md` Sections 1 and 2 | 2.14; taking relayed words as the owner's leads to wrong actions (5.2) |
| `dev-docs/WORKFLOW.md` Section 3 | 2.9, 3.12 |
| `dev-docs/WORKFLOW.md` Section 4 | 3.1 |
| `dev-docs/WORKFLOW.md` Section 5 | When reports get shorter, the first things dropped are the counts and the "caught problems" line (3.5); "done" is not the same as "confirm" |
| `dev-docs/WORKFLOW.md` Section 6 | 2.6, 3.13, 3.14 |
| `dev-docs/WORKFLOW.md` Section 7 | 2.7 |
| `dev-docs/WORKFLOW.md` Section 9 | 2.4, 3.3 |
| `dev-docs/WORKFLOW.md` Section 10 | The numbers set at kickoff are all guesses, often copied from elsewhere without measuring. Set them after using them for a while |
| `dev-docs/WORKFLOW.md` Section 11 | 3.19, 3.20 |
| `dev-docs/WORKFLOW.md` Section 12 | Recalling afterwards misses things; the lessons come from the pages recorded on the spot |
| `dev-docs/WORKFLOW.md` Section 13 | A written rule isn't the same as having done it; writing them apart lets the owner know which can be relied on |
| `dev-docs/TASKS.md` | 2.17, 5.2, 5.6 |
| `dev-docs/CHECKUP.md` | Rules and things only ever added (3.5, 3.6, 3.7); before clearing, check who still points to it (2.13) |
| `dev-docs/MAINTENANCE.md` Section 2 | 3.2 |
| `dev-docs/MAINTENANCE.md` Sections 4 and 5 | Numbers taken from sentences get taken wrong (3.17); everything that grows needs counting (3.21); relying on memory misses things (3.5) |
| `dev-docs/MAINTENANCE.md` Sections 6, 8, and 10 | 3.7; dated items pass if nobody is reminded. For example: in December 2018, an expired certificate in a telecom equipment company's software left phones in several countries without mobile internet for a while |
| `dev-docs/MAINTENANCE.md` Section 9 | 3.10 |
| `dev-docs/MAINTENANCE.md` Section 12, Phase 5 | 2.16 |
| `dev-docs/PRIVACY.md` Sections 1 and 3 | Checking only user names and paths often misses things like the full name registered on the account; reports don't copy the words found (3.16); what can be checked automatically is written as tests (2.5) |
| `dev-docs/DESIGN_RULES.md` Section 4 | When the number shown and the number used for working things out aren't the same one, what users see and what is worked out don't match; a separate copy has to be kept in step all the time (3.17) |
| `dev-docs/DESIGN_RULES.md` Section 6 | After one failure, it stays marked long after it stopped applying, without saying why |
| `HANDOFF` Section 6 | Section 4 items 1 to 6: what is costly to change, or can't be taken back once public, is settled at kickoff |
| Phase 1 | The later the first audit, the more there is to change (5.4) |
| Phase 3 Sections 3 and 4 | 2.10, 2.8, 3.10 |
