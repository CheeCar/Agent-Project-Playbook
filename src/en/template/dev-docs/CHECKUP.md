# CHECKUP.md · Checkup list

This file holds: when to do a checkup, what to check, how to clear; what to do when over a limit.

When to read: at checkups; before adding a check; when asking the owner about tidying up.

A checkup is a small check done regularly: see what has piled up, what has sat too long, what needs changing, what is coming due, which lists should shrink, and put it into one list for the owner; only after the owner replies with the numbers does anyone act. Things keep piling up, and checks and rules too only ever get added; without regular looks, nobody pulls anything back.

## 1. When

- How often is set by the project profile (`dev-docs/MAINTENANCE.md` Section 1); by default it goes by date: ask once a set number of days has passed since the last checkup. With a packaging or release process, also by packages: ask too once a set number of packages and a set number of days have both passed since the last one (so that when packages come thick and fast, it isn't every few days); and do one before every official release. The days and packages are in `dev-docs/MAINTENANCE.md` Section 4.
- The counting script works from these numbers and prints "checkup due" when one is reached; the agent asks the owner in the same report (how to ask: `AGENTS.md` Section 4). The owner can also say "checkup now" at any time (`dev-docs/WORKFLOW.md` Section 2). The date of the last checkup and what is waiting for the owner to choose are recorded in `dev-docs/STATUS.md` Section 4.
- One short task, one list. The list is a file in `notes/checkups/`, named with the checkup date plus "-list".
- The checkup task only reads, counts, and lists: all it writes is the checkup list, the counts, and the copy of the memory (this task's own keep-list and conversation archive also go in `notes/checkups/`); nothing else is moved, deleted, or changed. For things that have piled up, it looks only at names, sizes, and dates, not at the content.
- Kept apart from recalibration: checkups are frequent and look only at what has happened since the last checkup; recalibrations are rare and compare everything from the start (records in `dev-docs/MAINTENANCE.md` Section 12).

## 2. Five parts

> Fill-in note: fill in the table in part 5 with the lists this project follows every time; delete the rows it doesn't need.

The list has five parts, written in this order. Each part has only what has evidence: give the number, or where the evidence is; what has no evidence isn't asked about. The items in Section 3 are in it every time.

1. **What has piled up**: for each place where things pile up, the count now and how much it grew since last time; what goes beyond the rules, one per line. If the top-level files in `notes/` are over the number, ask whether to archive, merge, or keep them; for rule files that grew by more than a set amount since the last checkup, the task in charge looks for old wording that should be deleted. Both numbers are in `dev-docs/MAINTENANCE.md` Section 4.
2. **What has sat too long**: how long something has sat is worked out from whether it has been touched since the last checkup; items carry only the date (the one in [ ]). Items in the to-do list and in `dev-docs/STATUS.md` that were recorded before the last checkup, haven't been touched since, and don't say what they are waiting for, are listed and asked about: do it now, drop it, keep it for now. Those chosen as "drop it" are deleted there and get one line in the checkup list; if the owner says never to raise it again, record a decision. Ones kept last time are listed again, with the suggestion "keep, as last time". Things that have waited a long time in `notes/PENDING.md` are also asked about.
3. **What needs changing**: six things, each with its evidence. ① Is the project profile still right (`dev-docs/MAINTENANCE.md` Section 1). ② Where the owner's reply could be dropped, and where it should be required more strictly (evidence: what the owner agreed to straight away every time since last time, and where they changed their mind; the delegation table is in `dev-docs/MAINTENANCE.md` Section 3). ③ Which rule keeps getting worked around, or keeps needing to be asked about again. ④ Which step has the most rework and costs the most quota (evidence: `notes/lessons/`, the dev log). ⑤ Do the limits and other numbers still fit (evidence: how often they were exceeded or asked about; for the "tool-dependent" ones, whether the tool has changed, `dev-docs/MAINTENANCE.md` Section 4). ⑥ For decisions that say "look again" and whose condition has come, ask one by one: keep as is, change, or drop; for change and drop, append an entry as in `dev-docs/DECISIONS.md` Section 1. Older decisions overturned, changed, or added to since the last checkup are listed as "old number, touched by which entry"; list them, don't ask. Finally ask the owner two questions: has your thinking changed on anything decided earlier; what has been the most annoying lately.
   Signs that a recalibration is due are also mentioned in this part; whether to do one is the owner's call: the same kind of error keeps coming back; documents and code don't match, and tasks start going around `AGENTS.md`; back to a full verification after every little change; the tool's memory and standing instructions keep getting longer; many versions since the last recalibration; the two must-read files over their limit; when asked about tidying up, "leave it for now" chosen several times in a row.
4. **What is coming due**: from the table of dated items (`dev-docs/MAINTENANCE.md` Section 6; with "Things that expire" on, Section 7 as well), list what comes due before the next checkup. If the owner hasn't got a calendar file for one yet, put it on the list.
5. **Which lists should shrink**: checks, steps, rules, report lines, places that need the owner's confirmation each get one more item every time something goes wrong, and nobody takes any away. Using the table below, count how many items each list has and how big it is, and compare with last time. When one marked "suggest item by item" has grown, the task in charge of that file gives a suggestion for each item: remove, merge, change to spot checks, keep; saying why it was added in the first place, how many problems it caught since the last checkup (count the "Checks that caught problems this time" lines in reports, `dev-docs/WORKFLOW.md` Section 5), and how long one run takes. Removing takes two steps: first change it to spot checks; if the next checkup still finds it caught nothing, remove it. Safety items aren't shrunk this way (Section 6). The "only report counts" kind gets only counts, no suggestions. Finally ask: is there anything followed every time that isn't in this table; if one comes to mind, add it to the table.

| List | Where | How to handle |
|---|---|---|
| What each verification tier does | `dev-docs/WORKFLOW.md` Section 4 | Suggest item by item |
| Report lines; places that need the owner's reply or the owner's eyes | `dev-docs/WORKFLOW.md` Section 5 | Suggest item by item |
| The checkup list itself | This file | Suggest item by item |
| Command catalog | `dev-docs/WORKFLOW.md` Section 2 | Only report counts |
| Standing instructions | In the tool; copy in `STANDING_INSTRUCTIONS.md` | Only report counts |
| Words for the privacy scan | `dev-docs/PRIVACY.md` Section 3 | Only report counts (safety; no suggestions to shrink) |

## 3. Brought along every time

Whatever was found last time, the items below are checked every time and written into the matching part of Section 2.

**What has piled up**

1. Every row of the table of places where things pile up (`dev-docs/MAINTENANCE.md` Section 10), one row for each of the owner's computers. What is on the owner's computers is only listed by reading, including anything extra at the top of the separate folder (`AGENTS.md` Section 7), but not hidden files the system or tools create; what should be cleared is written as commands for that computer's system, for the owner to run themselves.
2. Run the counting script's full mode once, save the result into `notes/checkups/` (`dev-docs/MAINTENANCE.md` Section 5), and compare it with last time.
3. The tool's memory (if the tool has one): copy it into `notes/archive/` as in `dev-docs/SWITCHING.md` Section 1 step 2, then look at it entry by entry. Facts found and ways around problems that exist only in the memory are listed, saying which file they should move into.
4. Files the owner handed in: don't open the content; report counts as the beginning of `notes/RECEIVED_FILES.md` says; for unrecorded ones, report how many there are.
5. Task conversations: as far as the tool capability table says they can be listed, list the ones that are finished but not yet marked finished. List separately the ones that can be deleted: only those that are finished and have their conversation archive written (`dev-docs/TASKS.md` 4.3), each with one sentence of reason and where its conversation archive is. Delete only when the owner says so from the list; the agent doesn't delete by itself, and ones in use aren't deleted. Where no conversation archive has been written yet, first write one as in `dev-docs/TASKS.md` 4.3.

**What needs changing**

6. Read the rule files through: the two must-read files, and the rule files changed since the last checkup (the counting script lists which ones by date); read them through once, looking for three things: places that say the same thing in different words; places that don't match the current practice; rules added since the last checkup that a test or a script could back instead (before adding the check, ask the two questions in Section 6; once it is replaced, keep only one sentence for the part the check covers, name the check that backs it, and record it in the table in Section 6). Scripts can't find any of these. Reading all the rule files from the start is done at recalibration; a full audit of the text the agent reads, and comparison experiments, aren't done at a checkup, and a recalibration can add them.
7. Compare the documents about structure and features (`dev-docs/ARCHITECTURE.md`, and places in other documents that describe the code) with the real code, with one of three results for each: right; needs changing, saying where the code is; can be cleared (text that only retells the code, which reading the code already shows, counts too), and before clearing, follow Section 5. Where a document says something exists and the code doesn't have it, that counts as two places conflicting: stop and ask as in `AGENTS.md` Section 3, and don't just take the document as right.
8. Compare the standing instructions with the copy (`STANDING_INSTRUCTIONS.md`); list the differences, and once confirmed, the task in charge updates the copy; if the standing instructions have grown long, or repeat `AGENTS.md`, remind the owner.
9. Look at the backup table (`dev-docs/MAINTENANCE.md` Section 8) together with the tool-switch table (`dev-docs/SWITCHING.md` Section 1): is there anything new that exists in only one copy? If so, put it on the list.
10. Shortcuts: go through each one recorded in the decisions (`dev-docs/WORKFLOW.md` Section 3): has the time come to switch to the proper way; those that have already caused trouble go into the plan.
11. Practice record (`owner/PRACTICE_RECORD.md`): has what was really done since the last checkup been recorded (what counts as done: `dev-docs/WORKFLOW.md` Section 13)?
12. The "Counts" line in reports (`dev-docs/WORKFLOW.md` Section 5): since the last checkup, how many reports left this line out.

**Which lists should shrink**

13. For checks and tests that are run regularly, record one line per checkup on how long one run takes; if it takes longer than last time, see as in `dev-docs/DESIGN_RULES.md` 1.5 whether it is growing with the number of things.
14. Command catalog (`dev-docs/WORKFLOW.md` Section 2): list the words never used and ask whether to keep them; list the old words kept from word changes, for removal.

## 4. "Still in use" list

> Fill-in note: empty at kickoff; add a row the first time you meet something that looks old but is still in use.

Things that look old but are still used by someone are listed in this table. At each checkup, list them again with their reasons; before clearing and archiving, check against this table first (Section 5).

| Thing | Why it stays | What would let it be cleared |
|---|---|---|

## 5. Clearing and archiving

- **Four ways to go**: clearing is deleting; merging is combining several copies of the same thing into one, with the originals archived (read only the content of the items the owner chose to merge); archiving is moving into `notes/archive/`, with the name unchanged; keeping is leaving it alone this round.
- **Clearing takes two steps**: archive first; at the next checkup, list what has been archived for a full round, and delete only when the owner explicitly says to clear it. What can be made again (old installers, in-between products) can be cleared directly once the owner nods.
- **Keeping counts for one round only**: "keep", "leave it for now", and "skip this time" all count only until the next checkup; if the owner gave a deadline, ask again when it comes.
- **Check pointers before clearing**: first check against the "still in use" list (Section 4); then search for the name, not only in the rule files but also in the tool's folders, plans and lists in use, and memos; then see whether the task in charge of it has ended. What something still points to stays until the pointers are gone; the folders of tasks still open aren't touched.
- **Who acts**: after the owner replies with the numbers, whoever is in charge of that file acts (`dev-docs/WORKFLOW.md` Section 1). The checkup task doesn't change files other tasks are in charge of; what needs changing is written as a handoff for the task in charge. When done, add the before and after counts to the list.
- **Copies elsewhere**: clearing one place doesn't clear the copies elsewhere. Go through the backup table (`dev-docs/MAINTENANCE.md` Section 8) place by place; what is extra on the owner's computers is only listed by reading, and written as commands for the owner to run themselves.
- **One at a time**: operations the owner has to confirm one by one are sent one at a time; send the next after a reply.
- **The checkup's own files**: the lists and counts in `notes/checkups/` keep the most recent few (the number is in `dev-docs/MAINTENANCE.md` Section 4); older ones go to the archive.

## 6. Ask before adding a check

- Before adding a check, a step, a rule, a report line, or a place that needs the owner's confirmation, first ask two things: can this error be blocked by changing how things are done? Is the cost of the error large? If it can be blocked by changing how things are done, change that first; if the cost isn't large, don't add it.
- When adding one, write why it is added and when it can be taken away. When adding a new list that is followed every time, or moving a list somewhere else, change the table in Section 2 in the same change.
- Safety checks aren't removed just because they never caught anything: backups, privacy scans, not deleting files, users' data unchanged, keys.
- What backs each rule is recorded in the table below; when a check or test is added or removed, change this table in the same change. At a checkup, when a rule keeps getting worked around (Section 2, part 3 ③) and it rests on judgment, use the two questions above to decide whether to add a check.

> Fill-in note: fill in at kickoff step 7 for this project: for each test or check written, split the rule it covers out of the last row, one rule per row (for example, the test names for 6.9 and 6.10 when they are on); rules that still rest on judgment stay in the last row.

| Rule | Backstop | Not covered |
|---|---|---|
| `AGENTS.md` Section 4: limits; pointers that resolve; no version numbers, times of day, or who said what on which day in rule text | the counting script and the rule-check script (`dev-docs/MAINTENANCE.md` Section 5) | two places saying the same thing in different words |
| `AGENTS.md` 6.1 item 2: personal information | privacy scan (`dev-docs/PRIVACY.md` Section 3) | only what goes out is scanned; what the word list can't find |
| Other rules in `AGENTS.md` Section 6 | nothing yet (judgment) | — |

## 7. How the owner replies

- Each item in the list has a number and is marked clear, merge, archive, or keep, with one sentence of reason. The owner replies by number, for example "1, 3 clear; 2 keep"; clearing goes in two steps as in Section 5.
- What the owner has to answer: at most a set number of items per list (the number is in `dev-docs/MAINTENANCE.md` Section 4); if there are more, list the oldest to-do items and the most time-consuming lists first, and leave the rest for next time.
- Record in this list what the owner replied, then act as in Section 5.

## 8. Over a limit, or found needing tidying

When to ask and which options to give: `AGENTS.md` Section 4. This section says what to do after the choice.

- **Write it down**: record the owner's choice in `dev-docs/STATUS.md` Section 4; once it is recorded, other tasks follow it and don't ask again.
- **1 check now**: list what can be cleared as in Section 7; the owner replies by number; then clear as in Section 5.
- **2 ask again later**: with packaging, ask again after a set number of packages; without packaging, after a set number of days (the numbers are in `dev-docs/MAINTENANCE.md` Section 4).
- **3 leave this one for now**: it holds until the next checkup (Section 5).
- **4 allow them to grow** (only for the two must-read files): the new limit is the total after the addition plus a tenth, rounded up to a whole KB; change the number in that row of `dev-docs/MAINTENANCE.md` Section 4 and record a decision: from what to what, and why. After a checkup has cleared things, set the limit to the total at that time plus a tenth, but only if that is smaller than before; it only goes down, never up.
- **One entry too long**: an entry in STATUS, the to-do list, or the decisions that can't be cut to its limit without losing its meaning isn't forced shorter. Details that can move to another file, leaving a pointer here, are moved as usual; if they can't be moved, ask the owner whether this entry may go over, and record a yes in `dev-docs/STATUS.md` Section 4.
