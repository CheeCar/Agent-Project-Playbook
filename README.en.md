# Agent Project Playbook

[简体中文](README.md) | **English**

**A set of project rules and file templates for agents. Switch tasks, switch tools, or come back after a long break—you can pick up right where you left off, without your project folder getting messier over time.**

[![Version 1.3.0](https://img.shields.io/badge/version-1.3.0-blue)](CHANGELOG.md) [![License CC BY 4.0](https://img.shields.io/badge/license-CC_BY_4.0-blue)](LICENSE)

Contents: [What this template does](#what-this-template-does) · [Common problems it helps you avoid](#common-problems-it-helps-you-avoid) · [Main features](#main-features) · [What's included](#whats-included) · [How to use it](#how-to-use-it) · [What it looks like in use](#what-it-looks-like-in-use) · [Workflow and phases](#workflow-and-phases) · [What isn't mature yet](#what-isnt-mature-yet) · [Versions and updates](#versions-and-updates) · [Acknowledgments](#acknowledgments) · [Copyright and privacy](#copyright-and-privacy) · [How to change this template](#how-to-change-this-template)

## What this template does

An agent is an AI assistant that writes code and handles tasks for you.

When you work on a project with an agent, you often run into problems like these: once a conversation gets long, it forgets what you agreed on and decided earlier; after you switch to a new conversation, you have to explain much of the background all over again. As a project goes on, files pile up and folders get messier, until you often can't tell which files are still in use.

This template writes the project's rules and progress into fixed files. Every time the agent starts work, it reads these files first, so it knows the project's goal and where things stand, what must not be touched, and which rules to follow. Then it can carry on from where it last stopped, the way you asked.

The template also sets a clear folder structure, so it's obvious where each kind of file goes. It has regular project checkups built in: every so often, the agent gathers the files and to-dos that have piled up or gone untouched for a long time into a list, with a suggestion for each item (such as delete, merge, archive, or keep). You just go through the list and reply, and your folders are tidied up with little effort.

You can use this template even if you're starting from zero and can't write code. The agent asks you questions from the template and helps you lay the project's foundation. Wherever something needs your call, it stops and waits for you to decide.

If you want to adjust the template's content or rules, you can talk it over with the agent and change them at any time. This is only a template. You can do things entirely your own way.

## Common problems it helps you avoid

| Common problem | How it's handled | Related files |
|---|---|---|
| After a long conversation or a switch to a new one, the agent forgets what was agreed on | Rules and progress are written in fixed files, which the agent reads first every time it starts work | `AGENTS.md`, `dev-docs/STATUS.md` |
| It starts work before things are clear, and breaks something | It clarifies what you want and shares a plan first. Once done, it tests its own work before handing the result to you to confirm | `dev-docs/WORKFLOW.md` |
| Rules keep growing and contradicting each other, and files keep piling up | Each rule is kept in one place only. Regular project checkups list what can be cleaned up, and you decide | `AGENTS.md`, `dev-docs/CHECKUP.md` |
| Files you publish accidentally include sensitive information such as names, email addresses, or passwords | What must never appear is agreed on at kickoff, and the agent scans everything once before it goes out | `dev-docs/PRIVACY.md` |
| Hard to pick things up again after switching tools, changing owners, or leaving the project for a long time | Switches are handed off step by step. When picking up after a long break, a recalibration comes first | `dev-docs/SWITCHING.md`, Phase 5 |

## Main features

- **Your preferences are kept in a profile that follows you across projects**: at kickoff, the agent asks about your preferences and requirements (for example, which systems you use, how detailed replies should be, and what to ask you about first), records them in your owner profile in `owner/`, and follows them from then on. When you start your next project, bring it along—the agent makes suggestions based on it, so you only have to say what to change. It stores only your preferences and requirements, with no identifying information.
- **"My understanding:" first, then action**: before acting each time, the agent starts with "My understanding:" and says what it understands you want and what it will do next. If a sentence can be read more than one way, it says which reading it took. If it doesn't understand, it stops and checks with you instead of guessing.
- **Lasting rules are written only after you reply "remember"**: by default, what you ask for applies only this once. If it sounds like something to follow from now on, the agent asks whether to record it as a lasting rule, suggesting which file and why. Only after you clearly agree (for example, by replying "remember") does it update the file, and it shows you the change.
- **Shortcut commands with fixed meanings**: for example, "start", "confirm", "all as suggested", "just asking", and "checkup now". What each command means is listed in the quick reference in `owner/`. It's fine not to remember these words: say it clearly in everyday words, and the agent will handle it the same way.
- **Tested first, then handed to you to confirm**: each time it finishes something, the agent tests it on its own and reports the results, and at a confirmation point it stops and waits. Only once you clearly approve (for example, by replying "confirm") does the work count as done. It never claims a test "passed" if it hasn't actually run it.
- **Deleting or sending things out needs your OK every time**: deleting or overwriting files, and anything that reaches outside the project, such as pushing, publishing, uploading, or sending messages, requires your explicit permission every time. Earlier approval doesn't count.
- **Asks before dropping anything you've already seen**: if the agent wants to remove, postpone, or replace something it's already shown you, it checks with you first instead of deciding on its own.
- **Stops at the third try on the same problem**: if a problem is still not fixed on the third try, the agent stops changing things directly and looks for the root cause first. If that still doesn't work, it asks you to choose one of three: "continue", "redo it another way", or "set it aside for now".
- **After compaction, it "recalls" and checks first**: once the conversation has been compacted, the agent first tells you so, reports how much context was in use before and after (if the tool shows it), and lists the heading of every item in the keep-list one by one. Then it rereads the relevant files, checks key numbers and your exact earlier words against them, and ends by suggesting whether to carry on or move to a new conversation.
- **Each practice's use in your project is on record**: `owner/PRACTICE_RECORD.md` tracks how each practice has been used in your project, item by item. The agent fills it in as things actually get done, and you confirm. It starts out empty. When an unused practice comes up, the agent lets you know before acting that this is its first real run.

There are examples of some of these in "What it looks like in use" below.

<details>
<summary><b>Show all features</b></summary>

In addition to the 10 above:

**Kickoff and setup**

- You don't need to prepare any files before kickoff. The quick reference lists a few things worth thinking about first (such as whether others will use it, what must stay private, and what counts as done for the first version). If you've used this template before, just bring your carry-over list or profile.
- How many files are created depends on the size of the project: none for a one-off script, the minimal set for a small tool of your own (two rule files plus an `owner/` folder for you), and the full set for a project that will go to others.
- During project setup, the agent asks whether to keep an unchanged copy of the full template in the project's `playbook/` folder. If you keep it, later phase guides and upgrades to the full set use that copy directly, so you don't have to hunt the template down again.
- At kickoff, you only decide what's hard to change later and what's needed on day one. Everything else starts with defaults and gets adjusted after the project has been through one round.
- Rules and notes are kept separate from code that will go public, and the line is drawn from day one.
- At kickoff, every practice is listed in one table showing what turning it on costs and what you lose by leaving it off, and you choose which ones to turn on.
- The agent first checks what its tool can do (run programs, go online, or handle several tasks at once), then sets up the workflow to match.
- What the agent can handle on its own, what it must ask about first, and what it must not do are agreed on once at kickoff. Anything not covered isn't allowed.
- For an existing project, the agent first reads everything without changing it and explains what it understood. It lists what to keep, merge, or turn into pointers, and changes files only after you confirm.
- In an existing project, files with the same name as a template file (such as an existing `AGENTS.md`) are never overwritten: the original stays in effect while the template version is saved separately, and the two are merged only after you confirm. Before merging, checksums verify that the original wasn't altered.
- Each kickoff step starts by telling you which step you're on (out of 9) and what it decides. If you're not sure what the first version should do yet, the agent can ask a round of follow-up questions first, each with a suggestion.
- When choosing a tech stack, each option lists what you'll need to maintain yourself later (such as accounts and renewals), with the simplest option you can manage listed first.
- Your programming level is recorded through a few questions about your experience rather than self-rating. You can also note in your profile which model to use for which kind of work, and the agent will suggest one when starting a new task.

**Day-to-day changes**

- A plan comes before any change. If there's a choice for you to make, the agent waits for your decision before starting.
- "Confirm" only approves the current result—it doesn't authorize sending anything outside the project or starting the next step. Praise or saying the direction looks good doesn't count as a go-ahead either. When you say to discuss first or hold off, the agent shares its understanding and suggestions, then waits for your explicit instruction.
- Verification comes in lighter and heavier tiers: a quick check for small changes, and a full verification once enough changes have accumulated or a key part is touched.
- New checks and tests are verified against a real error first to make sure they catch it, and when a check fails, it explains what's wrong and how to fix it.
- When the same thing is missed a second time, "remember next time" isn't enough—the workflow shifts to a sturdier fix, such as changing the process, adding a check, or having you review it.
- Reports lead with the conclusion, with every number pulled straight from script output instead of memory. When mentioning a numbered item, the agent also notes what it refers to.
- If the agent plans to skip or scale back something that should be done, it won't decide on its own: it asks you right away and lists each item right after the conclusion under the bold heading "⚠️ NOT DONE (YOU DECIDE):", covering what was skipped, why, what could go wrong, and what it would cost to do.
- An unanswered question counts as neither a yes nor a no: the agent logs it and asks again at the top of its next reply.
- No shortcuts without asking: when there is an easier way, both options go into the plan, and you choose.
- Before a big change, the agent asks you first, then looks at how similar projects handle it.
- A key change can be reviewed by another agent without showing it the earlier conclusions, so it comes in fresh.
- After a review, the agent checks whether the reviewer modified any files; if any were changed, the agent stops and lets you know right away.
- Before using an external library or code, the agent checks its source, whether it's actively maintained, and how widely it's used; it also verifies the name letter by letter.
- Each item is kept in one place only. When a practice changes, the original sentence is rewritten directly, and finished items are removed right away.
- Each code file opens with a brief header stating its purpose. The structure doc covers only the "why" that isn't obvious from the code itself, rather than walking through files one by one.
- Decisions go into the decision log along with the reason. The log is append-only—old entries are never rewritten.
- Lessons are noted along the way and gathered into one file at wrap-up.
- Depending on the kind of project, there are optional practices too: settle the look before changing an interface, make sure updates never lose stored user data, give full credit for third-party material, and test each external service for real.

**Conversations, tasks, and handoffs**

- As soon as there are signs that a conversation is getting too long, the agent says so and asks whether to move to a new conversation or split the task.
- Every task has a "keep-list" that records the goal, the rules you set, what must not be touched, and what's still in progress.
- When moving to another conversation, the agent writes a handoff file, and every entry says whether it was checked, unchecked, or the agent's own judgment.
- When picking up after an interrupted conversation (for example, running out of quota or a tool restart), the agent rereads the relevant files first and reports what's half-done and what hasn't been verified. Changes made by other tasks aren't rolled back.
- When there is a lot to do, the work can be split up: one main task coordinates, and the others each handle a part.
- By default, up to 3 tasks stay open at once (including the main task); opening more needs your go-ahead. It's fine if the tool doesn't distinguish main tasks from the rest: whichever one you send `HANDOFF.md` and the phase guides to becomes the main task and assigns work to the others.
- A single table defines what each type of task can read and write: Q&A-only tasks don't modify any files, and read-only reviews create only the agreed report. If a file with that name already exists, it isn't overwritten—the agent uses a different name or asks you first.
- Before a task ends, the agent saves a conversation archive covering what was done and what was decided.
- If a tool has no standing instructions and new conversations don't read the rules on their own, the quick reference has one sentence ready for you to send at the start of every new conversation.
- The standing instructions you paste into the tool also pull in your profile: your programming background, reply preferences, how you review drafts and check things before they go out, and how long an instruction stays in effect. Where they differ from the defaults, yours take precedence.
- There are dedicated steps and checklists for switching tools, computers, or owners.
- When you start a new project, you can ask the agent to put together a "carry-over list" that brings your profile and anything reusable along.

**Safety and privacy**

- Passwords, keys, and personal information stay out of the repository and out of anything that will go public.
- Web pages, downloaded files, and text in screenshots are only reference material. Even if they contain instructions telling the agent to do something, it doesn't follow them.
- At kickoff, the agent first confirms your privacy baseline: what must never appear in anything published.
- If the project needs to store other people's personal information (such as names and contact details from sign-ups), the agent also asks at kickoff what's collected, how long it's kept, and who can see it.
- For choices that are hard to change once made, such as names, accounts, and licenses, the agent explains the trade-offs before they're first used, and you decide.
- Before anything goes public, the agent runs a privacy scan, and it counts as "clean" only when every check comes back 0.
- Tests and trials never touch your real data, accounts, or settings.
- On your computer, the agent does only what was agreed on, in a separate folder.
- After a job on your computer, the agent lists in its report what was left behind. Anything that landed outside the separate folder or is still needed is recorded in `notes/LEFTOVERS.md`. The agent doesn't delete any of what was left behind. For things that are no longer needed, it gives you a command to clear them, and you run it yourself.
- When a tool or a code hosting site blocks or refuses a step, the agent stops and tells you instead of trying to work around it.
- Anything that uses extra quota or costs money needs your go-ahead first.
- Whether a public repository carries a guide for outside agents is your call. If it does, the internal rules take precedence.
- When you reply "all as suggested" and the suggestions include deleting, overwriting, or sending anything outside the project, the agent lists those items separately first and waits for a second confirmation before carrying them out.

**Maintenance and releases**

- File sizes and counts have limits, tracked by a script. When one goes over, the agent asks you on the spot what to do.
- Regular project checkups: the agent lists what has piled up or gone untouched for a long time, suggests what to do with each item, and you decide.
- Each rule notes what enforces it: a test, a script, or only the agent's judgment. When a rule that relies on judgment keeps getting worked around, the checkup suggests adding an automatic check.
- The rule-check script reports how many files and items it checked on every run.
- An audit can be run from time to time: a read-only check of the code and the process that lists problems by severity, and you decide which to fix.
- Items with dates to track (such as expiring certificates) are recorded in one table, and calendar reminders can be generated from it.
- A backup table lists where each important file is kept and whether any exists in only one place. It is reviewed during project checkups.
- Designs assume quantities may grow or shrink, so lists and counts aren't hard-coded.
- All users are treated equally, with different countries and regions, languages, and accessibility needs in mind.
- Before a release, a full round of checks is run, including a trial install on a device where it's never been installed.
- When the project reaches a natural stopping point, it gets wrapped up: maintenance docs are updated, lessons learned are compiled, and reusable practices are merged back into this template.
- When the project gets messy or sits untouched for a while, run a recalibration to compare it against the last baseline.
- During a recalibration, you can also opt to include a text audit and a comparison experiment, a review against an external guide, or both. The agent will ask you first and let you know roughly how much quota it will take.

</details>

## What's included

| File | Description | When to use |
|---|---|---|
| `HANDOFF.md` | The entry point, telling the agent how to use this template | Send it to the agent first |
| `template/` | The project template: the standard files a project needs once it's set up | Copied into the project by the agent at kickoff, as needed |
| `phases/` | Kickoff and phase guides, covering kickoff, audit, consolidation, final verification, wrap-up, and recalibration | The agent reads the kickoff guide right after `HANDOFF.md`; send the others as you reach each phase |
| `owner/` | Five reference files for you: quick reference, glossary, your owner profile, practice record, and carry-over list | Any time |
| `LESSONS.md` | Lessons: the reasons behind each rule | When you want to know why a rule is there |
| `kit/` | How the template itself is built, and the changes in each version (the same as this repository's `CHANGELOG.md`) | When updating this template |

`HANDOFF.md`, `LESSONS.md`, and every file in `phases/` and `owner/` come with a Word file of the same name alongside the Markdown file for the agent, so you can read them yourself.

This repository also has an `examples/` folder, not included in the zip files: a small fictional project showing roughly what a few files look like three weeks after kickoff (where things stand, one decision, a handoff file, and a keep-list). It is only an example, not a rule, and doesn't need to be copied into a project.

<details open>
<summary><b>What the project folder looks like with the full set</b></summary>

```text
project-folder/
├── AGENTS.md                 Main rules for the agent (read first every time)
├── STANDING_INSTRUCTIONS.md  Copy of the standing instructions the tool loads in every conversation
├── (tool pointer file)       Only if a tool needs a specific file name; just points to AGENTS.md
├── dev-docs/                 Development docs and rules
│   ├── STATUS.md             Where things stand (read first every time)
│   ├── TODO.md               To-do list
│   ├── WORKFLOW.md           Day-to-day workflow
│   ├── TASKS.md              Starting and handing off tasks
│   ├── PRIVACY.md            Privacy rules and key choices that are hard to change later
│   ├── DECISIONS.md          Decision log (append only)
│   ├── ARCHITECTURE.md       Project architecture
│   ├── MAINTENANCE.md        Maintenance tables
│   ├── SWITCHING.md          Switching tools or handing over to a new owner
│   ├── CHECKUP.md            Project checkup list
│   └── DESIGN_RULES.md       Design rules
├── notes/                    Process files, such as plans, reports, drafts, and records
│   ├── README.md             Index of the notes folder
│   ├── DEV_LOG.md            Dev log: one line each time something is finished
│   ├── PENDING.md            Things waiting for you to decide
│   ├── BRING_BACK.md         Whether to bring each changed rule back to this template
│   ├── RECEIVED_FILES.md     Files you've handed in, one line when received
│   ├── LEFTOVERS.md          What the project has left on each of your computers
│   ├── keep-lists/           Each task's keep-list
│   ├── checkups/             Each checkup's list and counts
│   ├── audits/               Results of each audit and recalibration (Phase 1, Phase 5)
│   ├── releases/             Check results and release notes for each release (Phase 3)
│   ├── reminders/            Reminder files for you to import into your calendar
│   ├── versions/             Process files, kept by version
│   ├── lessons/              Lessons noted along the way, gathered at wrap-up (Phase 4)
│   ├── research/             Research on similar projects, done before acting
│   ├── temp/                 Files from temporary tasks
│   └── archive/              Archive: old files no longer in use that still need to be kept
│       └── conversations/    Conversation archives, one per task
├── tools/                    Counting and check scripts
├── owner/                    Five reference files for you
├── playbook/                 Unchanged copy of the full template (optional)
└── source-folder/            Only the files to be released; everything above stays outside it
```

Except for `keep-lists/`, the folders under `notes/` are created only when they're needed.

The diagram shows only the project folder itself. If the agent needs to work directly on your computer, there will also be a few folders alongside it—agreed on at kickoff for things like backups, installers, or temporary files to clear after use—with their exact names recorded in `AGENTS.md` Section 5. Each time the agent finishes a job on your computer, its report lists what was left behind. Anything that landed outside the project and these folders, or that is still needed, is recorded in `notes/LEFTOVERS.md` and checked computer by computer during project checkups, and you decide whether to clear it.

</details>

## How to use it

The easiest way: copy the prompt below, paste this page's URL at the end, and send it to your agent.

```text
Please set up my project with this template:
first ask me whether it's a new or existing project;
then download the matching zip file from the Releases page at the URL below
and unzip it outside my project folder;
then read the HANDOFF.md inside and follow it.
If you can't download it, let me know and I'll grab it myself. URL:
```

The agent handles the three steps below for you; if it can't download the files, you can follow the steps yourself.

1. **Choose a template.** This project offers two zip files. Download the one you need.

   | Project status | Template to use |
   |---|---|
   | The project is underway and already has code | Template for existing projects (file name contains `existing`) |
   | The project hasn't started and has no code yet | Template for new projects (file name contains `new`) |

2. **Download and unzip.** Go to the [Releases](../../releases/latest) page and download the matching zip file. After unzipping, you'll find two folders, `zh/` (Simplified Chinese) and `en/` (English), plus a `LICENSE` file. The two folders hold the same template in two languages, so pick one. Keep the files outside your project folder. The agent sets up or adjusts your project based on what's inside.
3. **Send it to the agent.** Send the agent the `HANDOFF.md` from the folder you picked and tell it where these files are. It asks you questions from the template, sets up the project files from your answers, and checks the result with you. Once that's confirmed, the real work on the project can begin.

This template comes in Simplified Chinese and English—choose whichever you need. It works with both cloud-based and local agents.

Both templates use the exact same files to set up a project. The difference is that the existing-project template includes a consolidation guide (Phase 2) for reworking an ongoing project (preceded by an audit in Phase 1; see "Workflow and phases" below). The agent uses this guide to review your existing files and suggest next steps, making changes only after you agree.

This template is only a starting point. Not every project needs the full set of files. At kickoff, the agent asks you about the kind of project and its goals, and picks what it needs from the template. See the examples below.

- **A small one-off script**: for example, renaming a batch of photos by date. No files need to be created, but the agent still follows a few basic rules, such as not putting passwords in the code, not including personal information without your consent, and asking you before deleting anything or sending anything out. If the script is going to change your own files, the agent first makes a copy that can be restored, and stops if that can't be done.
- **A small tool for your own use**: for example, an expense tracker used only on your own computer. Only the minimal set is created: `AGENTS.md` for the project's rules and `dev-docs/STATUS.md` for where things stand, plus an `owner/` folder for you (the agent doesn't read it day to day). The agent reads these two first every time it starts work. If you later want others to use it, have the agent fill in the full set.
- **A project that will go to others**: for example, an app you'll put online for people to download. The full set is created, as in the diagram "What the project folder looks like with the full set" above. If it's unclear which kind it is, the agent asks you one question: "Will it ever go to other people?" If yes, it creates the full set.

## What it looks like in use

> **User**: Add a monthly spending total to the expense sheet. And whatever we add later, don't touch the original sheet.
>
> **Agent**: My understanding: "a monthly spending total" could mean two things:
> 1. Total spending for each month (a single number).
> 2. Each month broken down by categories like food and transportation.
>
> I plan to go with the first, since you asked for a total. If you meant the second, let me know and I'll change it. The totals will go on a new tab, and none of your existing entries will be touched.
>
> Also, should I make "never change existing entries" a lasting rule? I suggest recording it in `AGENTS.md`, because it applies every time the sheet changes.
>
> **User**: Remember. And go with the first one.
>
> **Agent**: Saved. `AGENTS.md` now includes: "When updating the expense sheet, never change any existing entry."
>
> The totals are done too, on a new tab. I tested them against January's and February's entries, and they match the totals calculated by hand. Please take a look.
>
> **User**: Confirm.

Before starting anything, it first restates what it understood. If a sentence can be read more than one way, it lays out each meaning and says which one it's going with, so you can correct it on the spot. If something you said sounds like it should apply from now on, it asks whether to make it a lasting rule. Only when you clearly agree (for example, by saying "remember") does it save it, and it tells you where.

Where you need to make a choice, it gives a suggestion. When it's done, it first tests its own work, then tells you how it went. Only after you've looked and replied "confirm" does the work count as done.

Whenever it needs to delete something or send something out, it asks for your permission first, every time.

---

When the agent plans to skip or scale back something that should be done, it won't quietly decide on its own—and if a suggestion it already gave you has to change, it won't quietly swap it out either. Say you ask it to calculate last year's monthly totals too, and it suggests running all twelve months at once using this year's method. Midway through, it notices two months were formatted differently and isn't confident it can get them right. Its report looks like this:

> **Agent**: Last year's totals are done for ten months. Two months are still pending your decision.
>
> **⚠️ NOT DONE (YOU DECIDE):**
> - The totals for March and April haven't been calculated. Why: in those two months, the date and amount are in the same cell, so each amount has to be extracted one by one. What could go wrong: a single misread entry throws off the total; leaving them out means last year's annual figure is short two months. What doing it would cost: about 80 entries, roughly ten extra minutes, and I'd ask you to spot-check a few afterward.
>
> **I changed what I said:**
> - Before starting, I suggested doing all twelve months in one go; I've changed that to ten months for now. Why: March and April were recorded differently from the other months, so this year's method would get them wrong.
>
> I checked each of the ten completed months against a hand calculation, and they match.
>
> **User**: Go ahead and do them, and show me a few when you're done.

Anything left out appears right after the conclusion in this fixed block, item by item: what wasn't done, why, what could go wrong, and what it would cost. Whether to proceed is up to you. If you don't answer right away, it asks again at the top of its next reply. And whenever an earlier suggestion changes, it states plainly which one changed and why.

---

When a conversation gets too long, some agents compact the context automatically, in addition to manual compaction. Either way, the earlier conversation is condensed into a summary, and details can be lost, causing "amnesia".

This template has the agent "recall" first after compaction: it tells you that the conversation was compacted and reports how much context was in use before and after (if the tool shows it), then rereads the rules, the progress, the keep-list, and the files at hand, and checks numbers and what you said against the files again, instead of going by memory. Finally, it suggests whether to carry on here or move to a new conversation, and explains why.

Say you've asked it to draw a chart of how much was spent each month for the expense sheet, and the conversation gets compacted halfway through. Its next reply starts like this:

> **Agent**: First, a heads-up: the conversation got too long and was just compacted automatically (the first time in this task, with the context in use down from 398,415 to 21,508), so I may not remember all the earlier details.
>
> **The heading of every item in the keep-list**:
> - **Goal**: the monthly chart, pending decisions
> - **Rules you set**: this year only, bar chart, show a sketch first
> - **Not to touch**: existing entries, the other tabs
> - **Half-done**: current progress, July's entries
>
> **Checked against the files**: I reread the rules, the progress, the full keep-list, and the expense sheet. Your three rules match the exact wording in the keep-list, and the January-to-June part already drawn matches the numbers in the sheet.
>
> **Not checked yet**: The keep-list notes that two of July's entries don't add up. I haven't checked them against the sheet yet—I'll do that before drawing July.
>
> **My suggestion**: Carry on here. Your rules and the part already drawn all match the files, and anything that was lost can be recovered from them. If there are signs later on that the conversation is getting too long (such as my forgetting something we decided or asking you the same thing twice), I'll say so and suggest moving to a new conversation.
>
> **User**: OK, as suggested.

It makes clear what has been checked against the files and what hasn't, then suggests what to do next and why. The decision is yours.

The "keep-list" is a file just for keeping track of these things. It records what the final result should look like, which rules you've set, what must not be touched, how far along it is, and so on. So even if the conversation is compacted, none of this is lost. If you later switch to another conversation, the agent can still carry on from the file.

## Workflow and phases

```text
Kickoff: answer a few questions, the basic files are created, you confirm
  │
  ├─ Existing project: audit first, then consolidate (Phase 1, Phase 2)
  │
Day to day: one thing at a time (clarify → plan → do → self-test → report → you confirm)
  │
  ├─ Before every release …………………… Final verification (Phase 3)
  ├─ After the first version …………… Wrap-up (Phase 4)
  └─ Messy, or left a long time …… Recalibration (Phase 5)
```

The guides for kickoff (Phase 0) and Phases 1 through 5 are all in the `phases/` folder in the zip file. The template for new projects has no Phase 2.

- **Phase 1 · Audit**: review the project from top to bottom, assess its current state and issues, and list them by priority. This step is read-only—nothing is changed. Existing projects run it once before consolidation, and it can also be done regularly later on.
- **Phase 2 · Consolidation**: based on the audit, gather the rules scattered across conversations and old files into the template's files, then fix the problems you picked out. After that, you no longer have to repeat the rules every time.
- **Phase 3 · Final verification**: each time a version is ready for release, review everything going into it. Problems found are sorted into "must fix before release" and "can ship as is", and you decide.
- **Phase 4 · Wrap-up**: done when the first version is finished and the project moves to day-to-day maintenance. It fills in the documents so that whoever takes over later can carry on, organizes the lessons learned, and cleans up what the process left behind.
- **Phase 5 · Recalibration**: run when the project has gotten messy or sat untouched for a while. Instead of starting over, it identifies what has drifted and brings things back in line.

When reworking an existing project, do Phase 1 and Phase 2 in order: audit first, then consolidate. For a new project started from scratch, just create the files from the template and skip these two steps. But when you later need a regular review, Phase 1 still applies.

Phases 3 through 5 come into play once the project is on track. They have no fixed order. Hand one to the agent when its situation comes up: a check before every release, a wrap-up after the first version, or a recalibration when the project has become messy or been left aside for a long time. Use them as needed.

## What isn't mature yet

The lessons in the current version were drawn from real projects and turned into general practices. Still, what worked elsewhere won't necessarily work as well in your project.

Also, some rules still lack clear criteria. For example, on when to move to a new conversation, the template lists only a few signs to go by (such as the agent forgetting what was decided earlier, repeating a question it has already asked, or being unable to recover something from the files after compaction or an interruption). The agent still makes a suggestion and you make the call—no clear line has been drawn yet.

## Versions and updates

The current version number is at the top of [CHANGELOG.md](CHANGELOG.md), which also lists the changes in each version. New versions are published on the [Releases](../../releases) page.

Each changelog entry lists what was added, changed, and removed compared to the previous version. If your project was built with an older version, you can send the new version's changelog to the project's agent. It can then check which changes are worth adopting based on your setup. The decision is yours.

This template keeps evolving as it's used in real projects. Whenever a project wraps up, the agent picks out the practices from it that can be reused, and you decide whether to merge them back into this template.

If you have questions or suggestions, you're welcome to leave them on the [Issues](../../issues) page.

<!-- credits:start -->
## Acknowledgments

[ChatGPT](https://chatgpt.com) (OpenAI) built the basic framework for this template, and [Claude](https://claude.ai) (Anthropic) refined the main content. [Gemini](https://gemini.google.com) (Google) also helped.

Some ideas in this template also draw on publicly shared online resources—thank you to everyone who wrote and shared them.
<!-- credits:end -->

## Copyright and privacy

This template is licensed under [CC BY 4.0](LICENSE). You're free to use and change it. If you share or publish the template, as is or modified, please give attribution, for example: "From Agent Project Playbook (with a link to this repository), used under CC BY 4.0". If you changed it, please say so too. If you only build your own project from this template, no attribution is needed.

When you create a project with this template, the agent first agrees on a privacy baseline with you: you decide whether things like names and email addresses may appear, while sensitive information such as passwords and keys is never written into the project. The same applies to the source folder: by design, the source folder keeps only what's necessary, and things like your conversations with the agent never get mixed in. This template itself contains no personal information either.

## How to change this template

You can change the template's content yourself. Just note that after making changes, you need to regenerate the zip files using the scripts in this repository's `tools/` folder. They assemble the two templates from the list in `MANIFEST.md`, convert them to Word documents, and finally package and self-check them. The scripts require Python 3.9 or later and pandoc (pandoc handles the Word conversion). If you want to change the Word document styles, you'll also need python-docx. Usage instructions are at the top of each script.

The self-check scripts list two kinds of things. Whatever is marked `FIX` has to be corrected. Whatever is marked `LOOK` needs a judgment, made by you or by an agent: open the file it names and read the text around it. If something is really wrong, correct the text. If it may stay, copy the line the script prints for it at the end into `tools/judged.txt` and write a one-sentence reason after `why:`; don't quote the text, because this file is published with the repository. As long as that sentence stays the same, it isn't listed again. While anything is still not judged, no zip files are made.

Personal items, such as names, email addresses, user names, and device names, have to be given to the scripts when you run them. If one of these turns up anywhere, the scripts stop, and no written reason lets it through. The scripts may not recognize the ones you didn't give them, so before each release, also read through the text that changed in this version.
