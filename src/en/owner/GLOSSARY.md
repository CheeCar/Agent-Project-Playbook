# GLOSSARY.md · Glossary

This file holds: the terms used in the kit, each explained once in one or two simple sentences. When another file uses a word the owner may not understand, add it here first; everyday words don't need to be included.

When to read: when a word isn't clear.

## 1. Terms

Sorted in this order: people and tools; the parts of the kit; files in the project; rules; how the work is done; checkups and maintenance; the phases; and last, a few common words from writing code. Several terms on one line are used together.

| Term | Meaning |
|---|---|
| owner | The person in charge of the project. "Owner" in the rules always means this person. |
| agent | The AI assistant that writes code and files for the owner. |
| task | Two meanings: one conversation with the agent; also the same piece of work carried on across several conversations after handoffs (with #2, #3 after the name). |
| main task, working task | When the work is split into several tasks, the main task looks after the whole and doesn't do the work itself; each working task handles one part and hands in a one-page report when done. |
| temporary task | A task the owner opens by writing "temp:" at the start of a message: it does this one thing only, writes only its own folder, and changes no rules or code. |
| standing instructions | A few lines pasted into the tool's settings that come with every conversation automatically; the project keeps a copy, and when the two differ, the one in the tool wins. If the tool has no such place, the one in the project is the original. |
| the tool's memory | What some tools record on their own. It holds only pointers; rules are written in files. |
| tool capability table | What this tool can and can't do; the agent fills it in itself at kickoff. |
| context | What the agent can keep in mind within one conversation. It has a limit; the longer it gets, the more easily the earlier parts are forgotten, and the more quota it uses. |
| compaction | When a conversation gets too long, the tool shortens the earlier parts; details may be lost. |
| quota | How much of the tool you can use. Opening more tasks, having another agent review, and deep research all use more. |
| programming level | Whether the owner can write code, and how much. The agent asks the owner, writes it in the owner's words, and updates it later; how detailed replies are follows it. |
| kit | This whole set of things: the kit handoff file, the template, the phase guides, the owner's five files, the lessons, the generator prompt, and the changelog. |
| package for existing projects, package for new projects | The two packages the kit is split into, with the same template; the package for existing projects also has Phase 2. |
| kit handoff file (`HANDOFF`) | The file to read first on getting the kit: what is in the package, how to use the template, how to start. |
| template | The set of files in the kit that projects build their files from. |
| blank template | Only the items to fill in and the fill-in notes, describing no one; filled in after being copied into the project. |
| fill-in note | Words in the template for whoever builds from it; deleted once things are set up. |
| placeholder | A word in the template in backticks and angle brackets, to be replaced with the project's own content. |
| optional | A practice turned on only for certain kinds of projects. If it is off, the whole section is deleted. |
| switch table | The table listing whether each practice is on or off; the owner chooses. |
| phase guide | The guides for Phase 1 to 5 in the kit, sent only when needed. Kickoff (Phase 0) is written in `HANDOFF`. |
| quick reference | At most three pages for the owner to look at any time: what each command does, what to look at at confirmation points, how to answer the agent, which guide to send when. |
| owner profile | The owner's own habits and requirements, going with the owner. In the kit it is a blank template; the filled-in one is kept in the project. |
| practice record | A table: whether each practice in the kit has been done in this project. |
| done, partly, not yet | The three kinds in the practice record: done; partly done or only rehearsed; decided but not done yet. When it can't be found out whether something was done, or the column is empty, it also counts as "not yet". |
| first time for real | Doing a practice left empty or marked "not yet" in the practice record for the first time for real in this project. The agent tells the owner in one sentence before doing it. |
| lessons | Which events the kit's rules came from, and why they are the way they are. Each project also gathers its own at wrap-up (`notes/lessons/SUMMARY.md`). |
| generator prompt, 20 overall practices | The short version of the prompt that produced the kit, sent to an agent when updating the kit; its last table lists where each of the 20 overall practices the kit follows ended up. |
| changelog (the kit's) | What changed in each version of the kit: version number, date, what changed, which lines of the practice record changed. |
| the kit's original | The copy in the kit's repository. Every project copies from it, and changes to the kit are made only there; people who got the kit from the internet can't change it, and hand what they want changed to the kit's author. |
| the two must-read files | `AGENTS.md` and `dev-docs/STATUS.md`, read at the start of every task. |
| structure diagram, [must-read] | What the project folder looks like once the full set is set up, one line per item; the ones marked [must-read] are the two must-read files. |
| pointer file for a tool | A file created when a tool only recognizes its own file name; it holds only a sentence pointing to `AGENTS.md`, and no rules. |
| decision log, append only | `dev-docs/DECISIONS.md`: what was decided and why. Append only: new entries go at the end, and existing ones aren't changed. |
| volumes | When an append-only file gets too long, the old entries move unchanged into the earlier volume, with their numbers unchanged. |
| dev log | `notes/DEV_LOG.md`: one line for each thing done. |
| to-do list, route | The to-do list is `dev-docs/TODO.md`, the things still to do. The route is what the first version does and nothing more, and what may be added step by step later. |
| project profile | What kind of project this is: who uses it, how it goes out, the privacy baseline, and so on. |
| delegation table | Which things the agent asks about before doing, does and then tells, or doesn't need to mention. |
| keep-list | The things a task must keep in mind all along, written as a file; after compaction, the task re-reads by it. |
| conversation archive | A file written before a task ends: what was done, what was decided, what is still unfinished. |
| saving | Putting the project into the repository (version control), from kickoff on; not the same as a conversation archive or archiving. |
| task card | The instructions for a task: what to do, which files it may change, what counts as finished, what to read first, the owner's exact words. |
| handoff, task handoff file | When a conversation gets too long, the work in hand is passed to a new task to carry on; the file written for whoever takes over is the task handoff file. |
| tool-switch handoff file, tool-switch table | One page written when moving to another agent tool: what to read first, where things are. Practices only the current tool has are listed in the tool-switch table, saying how to do them after the switch. |
| change of owner | A different person takes charge of the project. When the person speaking doesn't match, ask first; the owner changes only once the current owner has said who takes over. |
| lesson record | A page written on the spot when something goes wrong, kept in `notes/lessons/`. |
| hard rules | A fixed set of rules, copied word for word without changes. |
| the five that are always on | The five hard rules that no kind of project can turn off. |
| pointer | Writing only "which file, which section", without copying the content again. |
| looking for the old wording | Before changing a practice, searching out every place that mentions it, and changing them all in the same round. |
| limit | How long a file or an entry may be at most. When it is over, ask the owner on the spot: check now, ask again later, or leave it for now. |
| today's numbers, tool-dependent | Numbers set by today's tools and quota, listed in the table in `MAINTENANCE.md` Section 4 with "yes" in the "Tool-dependent" column; look at them again when the tool or the quota changes. With the minimal set there is no such table, and they are marked [today's number] in place. |
| hard-coding | Lists, branches, defaults, and limits that should come from data but are written straight into code or documents. |
| rule test that only allows going down | Existing problems are listed, and their count may only go down; add one more and the test fails. |
| the two questions | Asked before adding a rule or a check: can this mistake be blocked by how the work is done? Is the cost high when it goes wrong? |
| key | The string of characters used to log in to outside services; keep it hidden like a password. |
| privacy baseline | Which information others must not see, and whether screen names, emails, and the like may appear. Asked of the owner at kickoff. |
| privacy scan, clean | Before handing something out, checking the files for personal information. Only when every category has 0 hits is it called "clean". |
| hard-to-change choice, the five things to explain | A choice that can't be changed once made, or that carries the owner's information out. Before deciding, explain five things to the owner (`dev-docs/PRIVACY.md` Section 2). |
| hard-to-change names and accounts | Names, identifiers, and accounts that can't be changed once set, or that make every user start over when changed, recorded in a table. |
| a real look before handing things out | Before handing something to anyone else, open it and look: signatures, release pages, commit authorship; the scan can't catch these. |
| migration | After the storage format changes, converting the old data to the new format without losing anything. |
| real test, recorded answers | A real test asks the outside service once for real with a real key; recorded answers are what it answered, saved for use in tests. |
| evidence | What proves something: a file path and line number, a commit id, the output of a command. |
| version control, commit, push | A way of recording every change so you can go back. Recording one change is a commit; sending commits to the repository is a push. |
| command, command catalog | Words that have a fixed meaning when the owner says them, for example "start" and "confirm", all listed in the command catalog (`dev-docs/WORKFLOW.md` Section 2). |
| one change | One thing or one problem the owner asked for; once done and confirmed, it counts as one. |
| plan | The six things written for the owner before acting: what changes will be seen, how to see them, what is touched, what isn't done, how to verify, how to roll back on errors. |
| to check | Marked this way while not yet verified, instead of being written as if it already exists. |
| shortcut | A way around the proper practice; it looks fine for now, but may cause trouble later. |
| verification, changes built up, full verification | Verification is making sure nothing broke after a change: building, running tests, using it the way users do. Normally only the light one is done; once enough changes have built up, a full verification is done. |
| provisional | The default is used for now, and settled at the first review. |
| report | The message telling the owner about a finished piece of work, written in a fixed format. |
| checks that caught problems this time | A fixed line in reports; at checkups, used to see which checks are useful and which can be cut. |
| confirmation point | A place where work stops and goes on only after the owner answers. Each phase guide numbers them: audit A, consolidation B1 to B4, final verification C, wrap-up D, recalibration E1 to E5. |
| first review | After the first version has been through once completely, looking back to settle how verification and reports are done. |
| mock-up | Pictures or a clickable version made first for the owner to see; not the real code. |
| counting script | A script that counts how big files are and how many entries they have; its short mode runs in a few seconds, and is run for every report. |
| rule-check script | A small read-only program that checks pointers to wrong sections and files, version numbers and times of day mixed into rules, and overturned decisions still being cited. |
| where the work happens, the only copy | Where changes are made, where to build and test, where to install and try it out. The only copy is the one place where something really lives; everywhere else holds copies. |
| review | Asking another agent to look through a plan or code read-only, looking for problems. |
| treat it as a blank sheet | When writing instructions for whoever checks, write the facts in detail, but without our own views. |
| merging the lists | Combining the problems from several reports into one list; nothing is deleted, and the owner decides which to change. |
| cold read | Asking a new task that knows nothing to read only the files, to see whether they can be understood and whether it would get things wrong. |
| load check | Opening a new task that reads only the two must-read files, to see whether it can answer a few questions correctly. |
| checkup, five parts | Going through the files regularly. The checkup list has five parts: what has piled up, what has sat too long, what needs changing, what is coming up to its date, which lists should shrink. |
| lists to count, switching to spot checks | The lists whose length is counted at checkups. When a check has never caught a problem, it first switches to spot checks; if it still catches nothing next time, it is removed. |
| "still in use" list | Things that look old but are still in use, each saying why it stays and what it takes to clear it. |
| clear, merge, archive, keep | The four destinations for each item in the checkup list: delete it; combine several into one; move it into the archive; leave it this round. |
| checks that keep things safe | Backups, privacy scans, not deleting files, users' data unchanged, keys: these aren't removed just because they have never caught a problem. |
| dated items, calendar file | Things to do on a given day, recorded in a table, plus a file the owner can import into a calendar; the agent doesn't wake up by itself on that day. |
| things that expire | Outside data, certificates, domains, services that need renewing, and the like, each with an expiry date. |
| backup table | In how many places each important thing exists, and whether any exists in only one copy. |
| working repository, public repository, official version | A repository holds the project's files and the record of every change. The working repository is for commits and testing; the public repository holds only the official versions that were released. |
| places where things pile up | Places that keep growing and need clearing regularly; each of the owner's computers and each task's conversation also counts as one. |
| recalibration records, baseline | The row recorded at the end of each recalibration; the next recalibration compares from this row. |
| check entry point | An entry point that can be checked without opening the interface: give it input and see whether what it works out is right. |
| count, don't read | Looking only at file names, sizes, dates, and numbers, without opening the content. |
| kickoff (Phase 0) | The 9 steps taken before writing code: settling what is hard to change later and what is needed on day one, creating the files, doing the load check, and stopping to wait for the owner to confirm. |
| tier | Several ways of doing something, from light to heavy. The tiers in different places are separate: how much a project creates, verification, final verification, recalibration. |
| three tiers: nothing, the minimal set, the full set | How much to create, by project: a one-off small script creates nothing; a small tool for your own use gets the minimal set (the two must-read files; `owner/` is copied as usual); a project that will go to others creates the full set. |
| reworking an existing project, the smallest set first | A project that already has code: first read only, say what you understand, list how each old file will be handled, and touch nothing until the owner confirms; you can start with the minimal set. |
| starting from scratch | A project with no code yet starts from kickoff step 1. |
| audit (Phase 1), 1A to 1C, regular review | Checking the project read-only, changing nothing: 1A checks code and product, 1B checks process and documents, 1C combines them into one report. Later ones are called regular reviews, and check only the changes since the last one. |
| as before, check first and then compare | Two ways of checking when there are earlier audits: as before adds to the earlier ones; check first and then compare finishes its own check first, then compares with the earlier ones. |
| development history | The history written by version or stage: what was done, how it was verified, whether there was rework. |
| problem list, P1, P2, P3 | One row per problem in the audit report, with evidence. P1 must be fixed before anything goes out; P2 is worth fixing; P3 can be fixed or left. |
| candidate rules (R1, R2…) | Rules proposed in the audit but not yet decided. They first go through the two questions; only those the owner accepts are written into rule files. |
| Phase 1 decisions, decisions this round | The owner's answers to the audit report and the recalibration report, recorded as they are at the end of the report; what follows goes by them. |
| consolidation (Phase 2), 2A to 2D | Bringing the rules scattered across conversations, the tool's memory, and old documents into the template's set of files, then fixing the problems chosen in the audit; four steps, 2A to 2D. |
| old-to-new table | `notes/OLD_TO_NEW.md`: a table made when reworking an existing project: where each old file's content goes, and what happens to the old file. |
| final verification (Phase 3), light, medium, full | Checking each version before it is released. How thorough depends on who it is for: only the owner, light; a few people you know, medium; a public release, full. |
| version freeze | Once final verification has started, only problems found by the checks that the owner says to fix are fixed; no new features. |
| check results | Results written down one row per item: passed, failed, or skipped, with evidence. |
| the list the owner checks by hand | Checks that need human eyes or ears, or the owner's accounts, keys, or real data, combined into one list for the owner to follow. |
| the small set done every time, how to run it next time | After the first full check, the few things to check for every later version, written as one page, `dev-docs/RELEASE.md`. |
| platform-specific table | Checks only this kind of platform has, for example signing and store requirements; the agent adds them from the project profile, and the owner confirms. |
| changelog (the project's) | A file in the repository with an entry added at the top for each release: version number, date, main changes. |
| release notes | A few sentences for users with each version: what was added, what was fixed, how to install; released only once the owner confirms. |
| known problems for users | The few problems fixed only after release that users really will hit, one sentence each plus "what to do"; crossed off one by one as they are fixed. |
| the last package | The package to be released, settled with the owner before release. After it, things are recorded without fixing, except crashes, data loss, privacy problems, and failing to install. |
| a machine that has never had it, can go back | A machine that has never had it: a computer that has never had this program installed; install it once following the instructions, and open it once. Can go back: if the new version has problems, users can install the previous one again; really try it once before releasing. |
| must fix before release, can ship with it | Problems are split into two groups: crashes, data loss, privacy or keys exposed, and the like must be fixed before release; the others go onto the to-do list and ship with it. |
| recheck | After fixing, rechecking only the categories that were changed, and updating the check results. |
| cleaning commit history | Removing personal information or keys that were committed from the repository's history; it can't be taken back, so it is a separate task, done only after the owner confirms. |
| arrangements after release | The four things settled after the first release: where feedback comes from, how urgent fixes go, who writes the release notes, which dates to record. |
| wrap-up (Phase 4), maintenance documents | Moving to maintenance once the first version is out: writing the documents that let whoever takes over carry on just by reading them, gathering lessons to bring back to the kit, and clearing away what the process left behind. |
| bringing back to the kit, list to bring back to the kit | Writing general new lessons back into the kit and making its next version. If the kit's original can't be reached, what the owner decided is written as a list and handed to whoever changes the kit. |
| carry-over list | A list the owner asks the current project's agent to write when a new project is about to start: the owner profile, the lines the owner added or changed in the standing instructions, where useful things are. It is used once, as material at the new project's kickoff; it is neither a handoff file nor a rule (`owner/CARRY_OVER.md`). |
| recalibration (Phase 5), light tier, full tier | After the project has become messy or been left for a long time, going through it all against the guide. The light tier changes only documents and process; the full tier does the audit, the corrections, and the fixes. |
| new features paused | No new features during the recalibration; new requests go onto the to-do list, to be done after the recalibration. |
| inventory | The first step of a recalibration: only count and list, compare with the last baseline, then ask the owner for the three messiest things right now. |
| drift audit, drift list, S1 to S3 | Checking read-only where things have drifted from the rules since the baseline, one row each in the drift list (`DRIFT-1`, `DRIFT-2`). Severity: S1 must be fixed now; S2 is worth fixing this round; S3 goes onto the to-do list. |
| R+1, R~1, R-1 | The rule changes proposed in a recalibration: R+ is new, R~ is changed, R- is deleted; changed only after the owner answers. |
| text audit, comparison experiment | An extra step a recalibration can add: going through all the text the agent reads; doing the same tasks several times each with more rule text and with less, to see whether the work differs. The owner is asked first each time. |
| preventing recurrence | After a recurring problem is fixed, checking that the matching rules, tests, or automatic checks are really in place, so it doesn't happen again. |
| user interface, layout check, accessibility | A project with a user interface has windows and buttons for people to click. The layout check looks at whether the layout breaks at various window sizes, text sizes, and languages; accessibility means that people who can't tell colors apart or can't see the screen can use it too. |
| source code, build | Source code is the files the program is written in; building turns source code into a program that runs. |
| packaging, installer | Packaging is turning the program into an installer that others can install. |
| dependencies | Libraries, packages, and tools written by others that the project uses. |
| license | How others may use a project's things, written in its `LICENSE` file. Check the license before using someone else's things. |
| log | The record a program writes as it runs, used to find the cause when something goes wrong. |
| screen reader | A feature that reads out the text on the screen; people who can't see the screen use the computer with it. |
| zip file | A set of files packed into one file for easy passing around; the kit's two packages are two zip files. |
| md, Word | md is a plain-text file that marks headings, lists, and tables with a few symbols; the kit's originals are all md. Word is a laid-out document; the files meant for people are converted from md. |
| checksum | A string worked out from a file's content; if the content differs by one character, it changes; used to see whether two copies are exactly the same. |
| encoding | The rules used when text is saved as a file; the same character saved in another encoding looks different on disk. |
| contrast | How different the colors of text and background are; with too little, it is hard to read. |
| debugging | Finding out why a program goes wrong, and fixing it. |
| interface | The agreed way two programs or two parts of code deal with each other: one side gives by it, and the other receives by it. |
| software package | A set of code made by others and packaged up for people to install or use. |
| deploy | Putting a new version of a web page or service onto the server so that users get it; it is the same thing as installing a new version. |
| in-between products | Things produced along the way that don't go out in the end, for example mock-ups, previews, one-off notes. |
| commit message | The sentence written each time something is saved into the repository, saying what changed. |
| force push | A push that overwrites commits already in the repository; what is overwritten can't always be recovered. |
| redirect, status code | When you open an address and the server tells you to go to another address instead, that is a redirect. The number the server sends with its answer is the status code, saying whether it succeeded; for example 404 means not found. |
| main conversation, sub-conversation | Some tools can open several small conversations within one conversation to work separately: the first one is the main conversation, and the ones split off are sub-conversations. |
