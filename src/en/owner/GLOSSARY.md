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
| main task, working task | When the work is split into several tasks, the main task looks after the whole and doesn't do the work itself; each working task handles one part and hands in a short report when done. |
| temporary task | A task the owner opens by writing "temp:" at the start of a message: it is for this once only, writes only its own folder, and changes no rules or code. When it ends it leaves four lines, which a regular task enters in the log, or a separate conversation archive when four lines aren't enough. |
| standing instructions | A few lines that the tool brings into every conversation automatically: usually pasted into the tool's settings, in some tools kept in a memory that holds only this project; the project keeps a copy, and when the two differ, the one in the tool wins. If the tool has no such place, the one in the project is the main copy. |
| global preferences | Preferences the owner wrote that some tools keep in a separate place; they apply to every project and are kept outside the standing instructions. |
| the tool's memory | What some tools record on their own. It holds only pointers and what is useless without this tool, and rules are written in files; the part that holds the standing instructions is the exception. |
| tool capability table | What this tool can and can't do; the agent fills it in itself at kickoff. |
| deny rules | A set of rules some tools can be given: a command whose literal text matches one of them is refused. They match only the literal text, so a different wording gets through. |
| administrator rights | The highest level of permission on a computer: with it, system settings can be changed and other accounts' things touched. |
| context | What the agent can keep in mind within one conversation. It has a limit; the longer it gets, the more easily the earlier parts are forgotten, and the more quota it uses. |
| compaction | When a conversation gets too long, the tool shortens the earlier parts; details may be lost. |
| quota | How much of the tool you can use. Opening more tasks, having another agent review, and deep research all use more. |
| programming level | Whether the owner can write code, and how much. The agent asks two or three questions about experience, writes one sentence from the answers for the owner to nod to; it changes only when the owner says so; the kind of words and whether to use terms follow it. |
| kit | This whole set of things: the kit handoff file, the template, the phase guides, the owner's five files, the lessons, the generator prompt, and the changelog. |
| package for existing projects, package for new projects | The two packages the kit is split into, with the same template; the package for existing projects also has Phase 2. |
| kit handoff file (`HANDOFF`) | The file to read first on getting the kit: what is in the package and how to use the template; for the kickoff steps it points to the Phase 0 guide. |
| template | The set of files in the kit that projects build their files from. |
| blank template | Only the items to fill in and the fill-in notes, describing no one; filled in after being copied into the project. |
| fill-in note | Words in the template for whoever builds from it; deleted once things are set up. |
| placeholder | A word in the template in backticks and angle brackets, to be replaced with the project's own content. |
| optional | A practice turned on only for certain kinds of projects. If it is off, the whole section is deleted. |
| switch table | The table listing whether each practice is on or off; the owner chooses. |
| phase guide | The guides for Phase 0 to 5 in the kit. Kickoff (Phase 0) is read right after `HANDOFF`; the others are sent only when needed. |
| quick reference | A short file for the owner to look at any time: what each command does, what to look at at confirmation points, how to answer the agent, which guide to send when. |
| owner profile | The owner's own habits and requirements, going with the owner. In the kit it is a blank template; the filled-in one is kept in the project. |
| practice record | A table: whether each practice in the kit has been done in this project. |
| done, partly, not yet | The three kinds in the practice record: done; partly done or only rehearsed; decided but not done yet. When it can't be found out whether something was done, or the column is empty, it also counts as "not yet". |
| first time for real | Doing a practice left empty or marked "not yet" in the practice record for the first time for real in this project. The agent tells the owner in one sentence before doing it. |
| lessons | Which events the kit's rules came from, and why they are the way they are. Each project also gathers its own at wrap-up (`notes/lessons/SUMMARY.md`). |
| generator prompt, 20 overall practices | The short version of the prompt that produced the kit, sent to an agent when updating the kit; its last table lists where each of the 20 overall practices the kit follows ended up. |
| changelog (the kit's) | What changed in each version of the kit: version number, date, what changed, which lines of the practice record changed. |
| the kit's main copy | The copy in the kit's repository. Every project copies from it, and changes to the kit are made only there; people who got the kit from the internet can't change it, but can hand what they want changed to the kit's author. |
| the two must-read files | `AGENTS.md` and `dev-docs/STATUS.md`, read at the start of every task. |
| structure diagram, [must-read] | What the project folder looks like once the full set is set up, one line per item; the ones marked [must-read] are the two must-read files. |
| pointer file for a tool | A file created when a tool only recognizes its own file name; it holds only a sentence pointing to `AGENTS.md`, and no rules. |
| decision log, append only | `dev-docs/DECISIONS.md`: what was decided and why. Append only: new entries go at the end, and existing ones aren't changed. |
| volumes | When an append-only file gets too long, the old entries move unchanged into the earlier volume, with their numbers unchanged. |
| dev log | `notes/DEV_LOG.md`: one line for each thing done. |
| to-do list, roadmap | The to-do list is `dev-docs/TODO.md`, the things still to do. The roadmap is what the first version does and nothing more, and what may be added step by step later. |
| a round of follow-up questions | When the owner can't say clearly what the first version should do, or wants to be asked more: one more round of questions at kickoff step 3, each with a suggestion, stopping once the answers no longer change the first version. |
| project profile | What kind of project this is: who uses it, how it goes out, the privacy baseline, and so on. |
| delegation table | Which things the agent asks about before doing, does and then tells, or doesn't need to ask about first. |
| keep-list | The things a task must keep in mind all along, written as a file; after compaction or a break, the task rereads it first. |
| conversation archive | A file written before a task ends: what was done, what was decided, what it left behind, what is still unfinished. |
| log (kept by tasks) | A record that entries are added to one after another, in order of time; not a program's log. |
| saving (committing) | Putting the project into the repository (version control), from kickoff on; not the same as a conversation archive or archiving. |
| task card | The instructions for a task: what to do, which files it may change, what counts as finished, what to read first, the owner's exact words. |
| handoff, task handoff file | When a conversation gets too long, the work in hand is passed to a new task to carry on; the file written for whoever takes over is the task handoff file. |
| tool-switch handoff file, tool-switch table | A short file written when moving to another agent tool: what to read first, where things are. Practices only the current tool has are listed in the tool-switch table, saying how to do them after the switch. |
| change of owner | A different person takes charge of the project. When the person speaking doesn't match, ask first; the owner changes only once the current owner has said who takes over. |
| lesson record | A short record written on the spot when something goes wrong, kept in `notes/lessons/`. |
| hard rules, the five that are always on | A fixed set of rules, copied word for word without changes; five of them can't be turned off by any kind of project. |
| pointer | Writing only "which file, which section", without copying the content again. |
| pointer by position | Pointing to an unnumbered item or paragraph by where it sits. Adding an item before it makes the pointer wrong, so quote its first few words, not its number, "the item above", "the next item", or "the last item"; the rule check looks for these. |
| looking for the old wording | Before changing a practice, searching out every place that mentions it, and changing them all in the same round. |
| limit | How long a file or an entry may be at most. When it is over, ask the owner on the spot: check now, ask again later, or leave it for now. |
| today's numbers, tool-dependent | Numbers set by today's tools and quota, listed in the table in `dev-docs/MAINTENANCE.md` Section 4 with "yes" in the "Tool-dependent" column; look at them again when the tool or the quota changes. With the minimal set there is no such table, and they are marked [today's number] in place. |
| hard-coding | Lists, branches, defaults, and limits that should come from data but are written straight into code or documents. |
| rule test that only allows going down | Existing problems are listed, and their count may only go down; add one more and the test fails. |
| backstop | When a rule isn't followed after all, a check or a test still catches the mistake. |
| the two questions | Asked before adding a rule or a check: can this mistake be blocked by how the work is done? Is the cost high when it goes wrong? |
| key | The string of characters used to log in to outside services; keep it hidden like a password. |
| privacy baseline | Which information others must not see, and whether screen names, emails, and the like may appear. Asked of the owner at kickoff. |
| privacy scan, clean | Before handing something out, checking the files for personal information. Only when every category has 0 hits is it called "clean". |
| word list | The list of words the privacy scan looks for. It holds personal information the agent shouldn't know, so the owner keeps it on the owner's own computer, outside the repository; the agent only runs the check and doesn't open it. |
| hard-to-change choice, the five things to explain | A choice that can't be changed once made, or that carries the owner's information out. Before deciding, explain five things to the owner (`dev-docs/PRIVACY.md` Section 2). |
| hard-to-change names and accounts | Names, identifiers, and accounts that can't be changed once set, or that make every user start over when changed, recorded in a table. |
| a real look before handing things out | Before handing something to anyone else, open it and look: signatures, release pages, commit authorship; the scan can't catch these. |
| migration | After the storage format changes, converting the old data to the new format without losing anything. |
| real test, recorded answers | A real test asks the outside service once for real with a real key; recorded answers are what it answered, saved for use in tests. |
| evidence | What proves something: a file path and line number, a commit id, the output of a command. |
| version control, commit, commit message, push, force push | A way of recording every change so you can go back. Recording one change is a commit, and the sentence written with it, saying what changed, is the commit message; sending commits to the repository is a push; a push that overwrites commits already in the repository is a force push, and what is overwritten can't always be recovered. |
| main branch, protection of the main branch, pull request | A branch is a line of work in the repository that moves forward on its own; the main branch is the one treated as the main copy. A code hosting site can protect it, for example with no force pushes and no deleting. A pull request proposes a change so that it is looked at before being merged. |
| source archive, issue | Two things on the site that hosts the code: a source archive is the bundle of source code the site makes automatically for a version, for people to download; an issue is one of the entries where users report problems or make suggestions there. |
| push endpoint | The address a push actually goes through; to check whether the agent can push, ask the endpoint itself. |
| command, command catalog | Words that have a fixed meaning when the owner says them, for example "start" and "confirm", listed in the command catalog (`dev-docs/WORKFLOW.md` Section 2). |
| one change | One thing or one problem the owner asked for; once done and confirmed, it counts as one. |
| plan | The six things written for the owner before acting: what changes will be seen, how to see them, what is touched, what isn't done, how to verify, how to roll back on errors. |
| unconfirmed | Marked this way while not yet verified, instead of being written as if it already exists. |
| to be checked, unchecked, not verified, guess, don't know | All are marks that tell the owner "don't take this as settled yet"; they differ in why. To be checked: in "My understanding:", what hasn't been checked against the files yet. Unchecked: what the writer didn't check, for example in handoff files and the carry-over list. Not verified: what hasn't actually been run and had its result looked at. Guess: a judgment with a reason but no evidence. Don't know: what can't be found out. "Unconfirmed" marks what a document hasn't verified yet, and "not counted" means one of the owner's computers couldn't be counted this time; each of these two has a row of its own. |
| shortcut | A way around the proper practice; it looks fine for now, but may cause trouble later. |
| ⚠️ NOT DONE (YOU DECIDE) | A fixed line in the agent's replies: things that should be done but that it is about to skip or cut down, listed for the owner to decide. |
| verification, changes built up, full verification | Verification is making sure nothing broke after a change: building, running tests, using it the way users do. Normally only the light one is done; once enough changes have built up, a full verification is done. |
| provisional | The default is used for now, and settled at the first review. |
| report | The message telling the owner about a finished piece of work, written in a fixed format. |
| checks that caught problems this time | A fixed line in reports; at checkups, used to see which checks are useful and which can be cut. |
| confirmation point | A place where work stops and goes on only after the owner answers. Each phase guide numbers them: audit A, consolidation B1 to B4, final verification C, wrap-up D, recalibration E1 to E5. |
| first review | After the first version has been through once completely, looking back to settle the verification tiers and whatever is marked provisional. |
| mock-up | Pictures or a clickable version made first for the owner to see; not the real code. |
| counting script | A script that counts how big files are and how many entries they have; its short mode runs fast, and is run for every report. |
| rule-check script | A small read-only program that checks pointers to wrong sections and files, version numbers and times of day mixed into rules, overturned decisions still being cited, and pointers by position. |
| allow-list | A list at the top of a check script: wording that reads like a pointer by position but isn't a pointer goes here, and isn't reported. Tell the owner before adding to it. |
| good example, bad example | Examples for trying out a check: a bad example is wrong on purpose and must be reported; a good example has nothing wrong and must be let through. |
| where the work happens, the only copy | Where changes are made, where to build and test, where to install and try it out. The only copy is the one place where something really lives; everywhere else holds copies. |
| separate folder, remote operation | The separate folder is the one on the owner's computer set aside for this project, with the project inside it. Remote operation is the agent running commands and changing files on the owner's computer through a tool. |
| review | Asking another agent to look through a plan or code read-only, looking for problems. |
| treat it as a blank sheet | When writing instructions for whoever checks, write the facts in detail, but without our own views. |
| merging the lists | Combining the problems from several reports into one list; nothing is deleted, and the owner decides which to change. |
| cold read, load check | Both ask a new task that knows nothing to read only files. A cold read sees whether the files can be understood and whether the task would get things wrong; a load check reads only the two must-read files, to see whether it can answer a few questions correctly; it writes no files and gives its results in its replies. |
| checkup, five parts | Going through the files regularly. The checkup list has five parts: what has piled up, what has sat too long, what needs changing, what is coming due, which lists should shrink. |
| lists to count, switching to spot checks | The lists whose length is counted at checkups. When a check has never caught a problem, it first switches to spot checks; if it still catches nothing next time, it is removed. |
| "still in use" list | Things that look old but are still in use, each saying why it stays and what it takes to clear it. |
| clear, merge, archive, keep | The four destinations for each item in the checkup list: delete it; combine several into one; move it into the archive; leave it this round. |
| checks that keep things safe | Backups, privacy scans, not deleting files, users' data unchanged, keys: these aren't removed just because they have never caught a problem. |
| dated items, calendar file | Things to do on a given day, recorded in a table, plus a file the owner can import into a calendar; the agent doesn't wake up by itself on that day. |
| things that expire | Outside data, certificates, domains, services that need renewing, and the like, each with an expiry date. |
| backup table | Which places each important thing exists in, and whether any exists in only one copy. |
| working repository, public repository, official version | A repository holds the files in the source folder and the record of every change; rules, notes, and `owner/` stay out of the repository. The working repository is for commits and testing; the public repository holds only the official versions that were released. |
| places where things pile up | Places that keep growing and need clearing regularly; each of the owner's computers and each task's conversation also counts as one. |
| not counted | One of the owner's computers couldn't be counted this time; it is counted first the next time it can be reached. |
| recalibration records, baseline | The row recorded at the end of each recalibration; the next recalibration compares from this row. |
| check entry point | An entry point that can be checked without opening the interface: give it input and see whether what it works out is right. |
| count, don't read | Looking only at file names, sizes, dates, and numbers; a file is opened only to count, and its content is not printed. |
| kickoff (Phase 0) | The 9 steps taken before writing code: settling what is hard to change later and what is needed on day one, creating the files, doing the load check, and stopping to wait for the owner to confirm. |
| tier | Several ways of doing something, from light to heavy. The tiers in different places are separate: how much a project creates, verification, final verification, recalibration. |
| three tiers: nothing, the minimal set, the full set | How much to create, by project: a one-off small script creates nothing; a small tool for your own use gets the minimal set (the two must-read files; `owner/` is copied as usual); a project that will go to others creates the full set. |
| `playbook/` | A copy of the kit package kept in the project as it is: later phase guides come from it, and a minimal set is filled in to the full set from it; whether to keep it is the owner's choice. |
| reworking an existing project, the smallest set first | A project that already has code: first read only, say what you understand, list how each old file will be handled, and touch nothing until the owner confirms; you can start with the minimal set. |
| starting from scratch | A project with no code yet starts from kickoff step 1. |
| audit (Phase 1), 1A to 1C, regular review | Checking the project read-only, changing nothing but its own reports and records (Phase 1 Section 0): 1A checks code and product, 1B checks process and documents, 1C combines them into one report. Later ones are called regular reviews, and check only the changes since the last one. |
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
| the small set done every time, how to run it next time | After the first full check, the few things to check for every later version that adds features, written as one short file, `dev-docs/RELEASE.md`. |
| platform-specific table | Checks only this kind of platform has, for example signing and store requirements; the agent adds them from the project profile, and the owner confirms. |
| changelog (the project's), release notes | The changelog is a file in the repository with an entry added at the top for each release: version number, date, main changes. Release notes are a few sentences for users with each version: what was added, what was fixed, how to install; released only once the owner confirms. |
| known problems for users | The few problems fixed only after release that users really will hit, one sentence each plus "what to do"; crossed off one by one as they are fixed. |
| the last package | The package to be released, settled with the owner before release. After it, things are recorded without fixing, except crashes, data loss, privacy problems, and failing to install. |
| a machine that has never had it, can go back | A machine that has never had it: a computer that has never had this program installed; install it once following the instructions, and open it once. Can go back: if the new version has problems, users can install the previous one again; really try it once before releasing. |
| virtual environment | A clean, separate space set up inside one computer: what is installed inside and what is outside don't affect each other, so it can stand in for a machine that never had the program. |
| must fix before release, can ship with it | Problems are split into two groups: crashes, data loss, privacy or keys exposed, and the like must be fixed before release; the others go onto the to-do list and ship with it. |
| recheck | After fixing, rechecking only the categories that were changed, and updating the check results. |
| cleaning commit history | Removing personal information or keys that were committed from the repository's history; it can't be taken back, so it is a separate task, done only after the owner confirms. |
| arrangements after release | The four things settled after the first release: where feedback comes from, how urgent fixes go, who writes the release notes, which dates to record. |
| wrap-up (Phase 4), maintenance documents | Moving to maintenance once the first version is out: writing the documents that let whoever takes over carry on just by reading them, gathering lessons to bring back to the kit, and clearing away what the process left behind. |
| bringing back to the kit, list to bring back to the kit | Writing general new lessons and changed rules back into the kit and making its next version. If the kit's main copy can't be reached, what the owner decided is written as a list and handed to whoever changes the kit. |
| carry-over list | A list the owner asks the current project's agent to write when a new project is about to start: the owner profile, the lines the owner added or changed in the standing instructions, where useful things are. It is used once, as material at the new project's kickoff; it is neither a handoff file nor a rule (`owner/CARRY_OVER.md`). |
| recalibration (Phase 5), light tier, full tier | After the project has become messy or been left for a long time, going through its code, process, and documents together as the guide says, comparing from the previous baseline. The light tier changes only documents and process; the full tier does the audit, the corrections, and the fixes. |
| new features paused | No new features during the recalibration; new requests go onto the to-do list, to be done after the recalibration. |
| inventory | The first step of a recalibration: only count and list, compare with the last baseline, then ask the owner for the three messiest things right now. |
| drift audit, drift list, S1 to S3 | Checking read-only where things have drifted from the rules since the baseline, one row each in the drift list (`DRIFT-1`, `DRIFT-2`). Severity: S1 must be fixed now; S2 is worth fixing this round; S3 goes onto the to-do list. |
| R+1, R~1, R-1 | The rule changes proposed in a recalibration: R+ is new, R~ is changed, R- is deleted; changed only after the owner answers. |
| text audit, comparison experiment | An extra step a recalibration can add: going through all the text the agent reads; doing the same tasks several times each in three groups, with all the rule text, with only the rules that bear on the task, and with the least, scored in a way fixed beforehand, to see whether the work differs. The owner is asked first each time. |
| review against an external guide | Another extra step a recalibration can add: comparing every layer of text the agent reads with the official guide for the tool or model in use, looking for text that is outdated, repeated, in conflict, holding the agent back, or the only thing stopping an action that can't be undone. It only reviews and changes nothing. The owner is asked first each time. |
| preventing recurrence | After a recurring problem is fixed, checking that the matching rules, tests, or automatic checks are really in place, so it doesn't happen again. |
| user interface, layout check, accessibility | A project with a user interface has windows and buttons for people to click. The layout check looks at whether the layout breaks at various window sizes, text sizes, and languages; accessibility means that people who can't tell colors apart or can't see the screen can use it too. |
| source code, build, packaging, installer | Source code is the files the program is written in; building turns source code into a program that runs; packaging turns the program into an installer that others can install. |
| compiling, signing, certificate | Compiling turns code into a program that runs; it is one step of building. Signing puts the publisher's seal on a program, so the system can tell who published it and whether it was changed; a certificate is the credential used for signing, and it expires. |
| comment | A note written in the code for people to read; the program ignores it when it runs. "Commenting out" turns a piece of code into a comment so that it no longer runs. |
| dependencies, software package | A software package is a set of code made by others and packaged up for people to install or use; the libraries, packages, and tools of this kind that the project uses are its dependencies. |
| license | How others may use a project's things, written in its `LICENSE` file. Check the license before using someone else's things. |
| log | The record a program writes as it runs, used to find the cause when something goes wrong. |
| screen reader | A feature that reads out the text on the screen; people who can't see the screen use the computer with it. |
| zip file | A set of files packed into one file for easy passing around; the kit's two packages are two zip files. |
| checksum | A short string computed from a file's content; it changes whenever the file changes, so it shows that a file wasn't touched, or whether two copies are exactly the same. |
| md, Word | md is a plain-text file that marks headings, lists, and tables with a few symbols; the kit's main copies are all md. Word is a laid-out document; the files meant for people are converted from md. |
| encoding | The rules used when text is saved as a file; the same character saved in another encoding looks different on disk. |
| escaping | Some symbols have a special use in a tool, so they are written another way when shown or passed along (for example `>` becomes `&gt;`); the text looks different, the meaning is the same. |
| contrast | How different the colors of text and background are; with too little, it is hard to read. |
| debugging | Finding out why a program goes wrong, and fixing it. |
| interface | The agreed way two programs or two parts of code deal with each other: one side gives by it, and the other receives by it. |
| command line, parameter | The command line is the way of using a computer by typing commands; a program used that way is a command-line tool. A parameter is a setting given to a command or an interface, telling it what to act on and how this time. |
| deploy | Putting a new version of a web page or service onto the server so that users get it; it is the same thing as installing a new version. |
| in-between products | Things produced along the way that don't go out in the end, for example mock-ups, previews, one-off notes. |
| cache | What a program keeps so that the next run is faster; when deleted it can be made again, and only the next run is slower. |
| redirect, status code | When you open an address and the server tells you to go to another address instead, that is a redirect. The number the server sends with its answer is the status code, saying whether it succeeded; for example 404 means not found. |
| main conversation, sub-conversation | Some tools can open several small conversations within one conversation to work separately: the first one is the main conversation, and the ones split off are sub-conversations. |
