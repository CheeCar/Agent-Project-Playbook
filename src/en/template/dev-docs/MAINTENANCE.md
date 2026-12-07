# MAINTENANCE.md · Maintenance tables

This file holds: project profile and switches, tool capabilities, delegation, limits, counting and check scripts, dated items, backups.

When to read: at kickoff, at checkups, when setting a number.

When something a table describes changes, whoever changed it updates the table in the same change. What is written elsewhere only gets a pointer here.

## 1. Project profile and switches

### 1.1 Project profile

> Fill-in note: fill in at kickoff steps 1 and 2. For the privacy baseline, ask the owner first as in `dev-docs/PRIVACY.md` Section 1. Write "don't know" for what you don't know; don't guess.

| Profile | Now |
|---|---|
| Tier | `<which tier>` |
| Who it is for | |
| How it is shipped | |
| Which platforms | |
| Has a user interface | |
| Touches other people's data | |
| Uses outside services | Which ones, and whether they need the user's own key or account: see `dev-docs/ARCHITECTURE.md` Section 3 |
| Stores users' things | |
| How long it is meant to last | |
| Will the code be made public later | |
| Privacy baseline | `<privacy baseline>` |
| How often to do a checkup | By date by default; with packaging or releases, also by number of packages (numbers in Section 4) |

When the profile changes, go through the switch table to see what needs catching up and what can be turned off, and change the table when done.

### 1.2 Switch table

> Fill-in note: at kickoff step 2, draft "on", "off", or "provisional" in the "Now" column from the profile, and show the whole table to the owner once; the owner changes only what they disagree with. Delete every optional section that is not on, and delete the words elsewhere that point to it, keeping section numbers as they are; keep the row in the table and write "off".

| Switch (where) | Which projects turn it on | What it costs when on | What is missing when off | Now |
|---|---|---|---|---|
| Don't lose user data (`AGENTS.md` 6.9) | Projects that store users' things or change users' files | Write the migration and tests first; count before and after installing | One update could lose users' things | |
| Agree on the look before UI changes (`dev-docs/WORKFLOW.md` Section 9) | Projects with a user interface | Make a mock-up first; one more round | Finding out only after writing that it isn't what was wanted | |
| Same thing shown in several places (`dev-docs/DESIGN_RULES.md` Section 4) | Projects that show the same thing in several places | Change one place, change them all | The places don't match | |
| Layout check (`dev-docs/DESIGN_RULES.md` Section 5) | Projects with a user interface | Every language, text size, and window has to be looked at | Crowded or broken layouts go unnoticed | |
| Full credits (`AGENTS.md` 6.10) | Projects that use other people's data, assets, or code | One list; change every place when adding, removing, or renaming | May not meet the license | |
| Things that expire (Section 7) | Projects that use things that expire | Record expiry dates; check regularly | Found out only after it has expired | |
| Failure states must expire (`dev-docs/DESIGN_RULES.md` Section 6) | Projects with a user interface that also use outside services | Write states so that they expire | One failure stays shown for good | |
| Review by another agent (`dev-docs/WORKFLOW.md` Section 7) | Changes that are hard to undo, touch privacy, or change how data is stored | One more task; ask every time | Can't see your own blind spots | |
| Work in several tasks (`dev-docs/TASKS.md` Section 5) | Lots of work that one task can't hold | Write task cards and reports | The conversation gets too long, and earlier decisions get lost | |
| Change of owner (`dev-docs/SWITCHING.md` Section 2) | Projects that more than one person may touch | Ask first when the person speaking doesn't match | Someone else's words could be taken as the owner's | |
| Using outside services (`AGENTS.md` 6.11; `dev-docs/DESIGN_RULES.md` Section 3) | Projects that use outside services | Real tests, checking the calls, regular looks | Nobody notices a broken key or a used-up quota | |
| Many outside services (`dev-docs/DESIGN_RULES.md` 3.1) | Projects with many such services | One table plus one shared way of doing things | Gets messier with every one added | |
| Testing many outside services (`dev-docs/DESIGN_RULES.md` 3.2) | Same as above | Recorded answers run every time; real tests in rotation | The number of tests grows with the number of services | |
| Accessibility: which ones (`dev-docs/DESIGN_RULES.md` Section 2) | Projects with a user interface | Colorblind-friendly, screen readers, text size, right-to-left: how far to go | Some people can't use it | |
| Multiple languages (`dev-docs/DESIGN_RULES.md` Section 2) | Projects for people who speak different languages | Sentences must be translatable; check the layout in each language | Only people who speak one language can use it | |
| Which tier of final verification (Phase 3) | Projects that ship versions (even just for yourself) | Check with Phase 3 before shipping | Users hit the problems first | |
| The project's own audit (Phase 1) | Projects that already have earlier audits | As before (earlier audits as input), or check first and then compare (suggested) | Doing it as before carries the earlier views in | |

- What can't be decided now is marked "provisional"; follow the suggestion for now, and ask the owner to decide at the first review (`dev-docs/WORKFLOW.md` Section 10). It can be changed at any time; after a change, catch up as the line under the profile says; to turn on one that is off, copy that section back from the kit's template.
- The five that can't be turned off are on for every project and are not in the table (`AGENTS.md` 6.1). The last four rows choose how far to go; they don't match sections.

## 2. Tool capabilities and where the work happens

Tool in use now: `<tool name>`. Choose the workflow by this table: what the tool can't do isn't written into the workflow, and the owner isn't asked about it.

> Fill-in note: at kickoff step 1 the agent fills this in from the tool's documentation, and actually tries what can be tried: only things that lose nothing and don't touch the owner's computer. Write "don't know" for what you don't know. When switching tools, fill in the whole table again (`dev-docs/SWITCHING.md` Section 1).

| Capability | In this tool |
|---|---|
| Build and run: which parts the agent can build, run, and test | |
| Using the owner's computer: can it, and does the owner have to approve each time | |
| How many tasks at once; can tasks pass messages to each other directly; are the owner's exact words passed on copied by the tool, so the passing task can't change them | |
| Is there a main task that oversees everything; what "task" and "main task" are in this tool | |
| Memory across conversations: is there any, does it have an index, is it shared by several projects | |
| When the conversation gets too long: can you see how much is used; does it compact by itself; can you choose what to keep when compacting; can the agent tell afterwards that it was compacted | |
| Standing instructions: is there a place that comes with every conversation; do new conversations read the rule files by themselves | |
| Task conversations: can they be listed, read in full, deleted, recovered, exported | |
| Can it schedule; can it attach files to replies | |
| Web access: which sites can't be reached (for those, check on the owner's computer) | |
| Things the owner has to do by hand | |

### 2.1 Where the work happens

> Fill-in note: ask the owner at kickoff step 1, and fill the answers into the table below.

| What | Where |
|---|---|
| Where to edit | |
| Where to build and test | See `AGENTS.md` Section 5 |
| Where to install and try it out | |
| Where the only copy is | |

- Before asking, tell the truth based on the table above: which parts the agent can build, run, and test, and which it can't (those can only be checked by reading the code, and mistakes show up only at install time); whether the owner's computer has to stay on, and whether the owner has to click to approve along the way; what the agent can see. Also make clear that changing places doesn't save the agent's time to read, think, and write.
- It can be changed at any time, and the agent may suggest a change when it sees signs that one is due; how to change follows `dev-docs/SWITCHING.md` Section 1.
- Rules for working on the owner's computer: `AGENTS.md` Section 7.

## 3. Delegation

> Fill-in note: at kickoff step 2, give this to the owner to choose together with the switch table; draft it from the table below first, and the owner changes only what they disagree with.

| How | What |
|---|---|
| Ask first; do it only when the owner says so explicitly this time | Deleting, overwriting what can't be recovered, sending anything outside the project (pushing counts too, `AGENTS.md` 6.1) |
| Ask first | Remotely operating the owner's computer (which folder and what sits at its top, whether each time needs approval); more than one task at once (the maximum is in Section 4); anything that uses more quota or money; adding, removing, or upgrading dependencies; opening new tasks, handoffs, renaming tasks; plans with choices for the owner; recording standing rules, recording decisions; whether something counts as done (the owner replies "confirm") |
| Do it, then tell | Plans with no choices: post it and start; the owner can stop it at any time |
| No need to tell | Verification after each change; clearing finished items in the same round; rewording or deleting outdated sentences along the way (deleting whole passages or files: ask first, as in `AGENTS.md` 6.1 item 4) |

Don't ask about what the tool can't do (see Section 2). Treat anything not asked about as not allowed. It can be changed at any time; when it changes, change this table in the same round.

## 4. Limits and today's numbers

Limits, "how many to keep", and other adjustable numbers are written only in this table; other files only point here. The counting script reads only this table: it recognizes the key in the first column and takes the first number in the "Now" column (1 KB = 1000 bytes); to change a number, change only "Now", never the key. Every number in the table needs someone to count it: what can be counted from files is counted by the counting script (Section 5); what can't (for example how many messages a conversation has, or how many tasks are open at once) is counted on the spot at the step under "Used in". A limit nobody counts isn't written as a limit: when it is exceeded, nobody sees it. How short to keep things that are read only when needed (for example a one-page report) is a matter of writing style and stays out of this table. At kickoff they are all default numbers and count as provisional; ask the owner to decide at the first review. Those with "yes" under "Tool-dependent" are set by today's tools and quota; look at them again when the tool changes, when the quota changes, or when they are always exceeded; at checkups, ask once whether they still fit. When setting a new limit, list and count everything in that place that can grow (for example the files and subfolders in a folder); count only half, and the other half quietly piles up.

To add a number, add a row following the same pattern.

> Fill-in note: delete the rows you don't need.

| Key | What number | Now | Tool-dependent | Used in |
|---|---|---|---|---|
| `must_read_kb` | The two must-read files together | 29 KB | yes | `AGENTS.md` Section 4; `dev-docs/TASKS.md` Section 2; `dev-docs/CHECKUP.md` Section 8 |
| `entry_bytes` | Each entry in STATUS, the to-do list, and decisions | 600 bytes | yes | `AGENTS.md` Section 4; `dev-docs/DECISIONS.md` Section 1 |
| `todo_kb` | To-do list | 40 KB | yes | `dev-docs/TODO.md` |
| `keep_list_kb` | Each task's keep-list | 5 KB | yes | `dev-docs/TASKS.md` Section 3 |
| `standing_kb` | Standing instructions (count the full text in the copy, `STANDING_INSTRUCTIONS.md` Section 1) | 5 KB | yes | `STANDING_INSTRUCTIONS.md` beginning |
| `memory_index_kb` | Index of the tool's memory (where there is one) | 6 KB | yes | Section 10 |
| `devlog_line_bytes` | Each line of the dev log | 1000 bytes | yes | `notes/DEV_LOG.md` |
| `devlog_kb` | How long the dev log gets before a new volume | 300 KB | yes | `notes/DEV_LOG.md` |
| `decisions_kb` | How long the decisions get before a new volume | 200 KB | yes | `dev-docs/DECISIONS.md` Section 1 |
| `rule_file_grow_kb` | How much longer a rule file can get than at the last checkup before looking for old wording | 5 KB | yes | `dev-docs/CHECKUP.md` Section 2 |
| `full_check_changes` | How many changes to collect before one full verification | 3 changes | yes | `dev-docs/WORKFLOW.md` Section 4 |
| `long_chat_messages` | About how many messages make a conversation long | 500 messages | yes | `dev-docs/TASKS.md` Section 2 |
| `tasks_at_once` | Most tasks open at once (the main task counts too) | 3 tasks | yes | Section 3 |
| `eyeball_at_most` | Most places per report that the owner has to look at in person | 3 places | — | `dev-docs/WORKFLOW.md` Section 5 |
| `first_review_changes` | When the first version never gets finished, after how many changes to do the first review anyway | 5 changes | — | `dev-docs/WORKFLOW.md` Section 10 |
| `notes_top_files` | Files at the top level of `notes/` | 30 files | — | `dev-docs/CHECKUP.md` Section 2 |
| `checkup_days` | Days since the last checkup before asking for one | 30 days | — | `dev-docs/CHECKUP.md` Section 1 |
| `checkup_packages` | With packaging: packages since the last checkup before asking too | 20 packages | — | `dev-docs/CHECKUP.md` Section 1 |
| `checkup_min_days` | With packaging: once the packages are reached, days since the last checkup still needed before asking | 7 days | — | `dev-docs/CHECKUP.md` Section 1 |
| `ask_later_days` | Days to wait before asking again after "ask again later" (without packaging) | 7 days | — | `dev-docs/CHECKUP.md` Section 8 |
| `ask_later_packages` | With packaging: packages to wait before asking again after "ask again later" | 5 packages | — | `dev-docs/CHECKUP.md` Section 8 |
| `ask_at_most` | Most items per checkup for the owner to answer | 10 items | — | `dev-docs/CHECKUP.md` Section 7 |
| `keep_checkups` | How many recent checkups' lists and counts to keep | 2 checkups | — | `dev-docs/CHECKUP.md` Section 5 |
| `keep_drafts` | In-between products (mock-ups, previews, one-off notes) not cleared in the same round: how many of the most recent to keep | 5 | — | Section 10 |
| `keep_builds` | With packaging: how many old installers to keep | 10 | — | Section 10 |
| `keep_backups` | How many pre-install backups to keep | 15 | — | Section 10 |

## 5. The counting script and the rule-check script

> Fill-in note: the template comes without scripts. At kickoff step 7, the agent writes these two scripts, puts them in `tools/`, runs them once where it works, and saves the first counts; once they are written, add how to run them at the end of this section.

- **The counting script**: counts, doesn't read: it looks only at file names, sizes, dates, and numbers of entries; it doesn't print content and doesn't open files the owner handed in. Limits are read from the table in Section 4, not hard-coded in the script. It uses only what comes with the language, so it runs on every computer the owner has.
  - Full mode: counts everything in Section 4 that can be counted from files and every place in Section 10; lists by date the rule files changed since the last checkup; saves a copy of the result into `notes/checkups/` (one per checkup, named with the checkup date plus "-counts"), to compare next time how much has grown.
  - Short mode, done in a few seconds: counts only the two must-read files, entry lengths, and the to-do list, and works out from the intervals in Section 4 whether a checkup is due (the date of the last checkup is in STATUS Section 4). The "Counts" line in reports comes from it (`dev-docs/WORKFLOW.md` Section 5); the full output is saved into a file, to look at when needed.
- **The rule-check script**: read-only; its file list can be configured; it runs on any computer. It checks four things: pointers to sections that don't exist; pointers to files that don't exist; version numbers, times of day, and "who said what on which day" mixed into rule text; still citing a decision that has been overturned without mentioning the new one. A pointer to a section that is "off" in the switch table and has been removed doesn't count as an error. It is hooked into the short mode, so it runs with every report. Fix what it finds in the same round; when two places truly conflict, stop and ask as in `AGENTS.md` Section 3.

## 6. Dated items

The agent only wakes up when the owner comes to it; when the day comes, it won't come and say so by itself (where the tool can schedule, add a schedule as well, per Section 2). So each dated item gets a calendar file for the owner, kept in `notes/reminders/` and attached to a reply, for the owner to import into their own calendar (where files can't be attached, remind the owner to note it themselves).

> Fill-in note: set this up at kickoff step 7.

- When a new dated item is added, add a row in the same change, and give the owner a calendar file.
- Projects that use outside services (switch table) have a "regular look" row in the table: check whether each service's documentation and terms have changed, test each one for real once, and write the results in a section of their own (`dev-docs/DESIGN_RULES.md` Section 3).

| What | Date | What to do then | Calendar file |
|---|---|---|---|

## 7. Things that expire (optional: projects that use things that expire)

> Fill-in note: if "Things that expire" is off in the switch table, delete the whole section. If it is on, one row per item.

Outside data, certificates, domain names, services that need renewing, and data bundled in the program that goes out of date all count. Record each one's expiry date and how often to check it in the table in Section 6 as well; for the outside-services half, follow `dev-docs/DESIGN_RULES.md` Section 3.

| Item | Expires on | How often to check | What to do then |
|---|---|---|---|

## 8. Backups

> Fill-in note: fill in at kickoff step 7 from the project profile; ask the owner what you don't know.

| Item | Where it is (every place) | Only one copy? |
|---|---|---|
| Source code | `<source folder>`; `<working repository>` | |
| Rule files and notes | | |
| Standing instructions | In the tool (the original); `STANDING_INSTRUCTIONS.md` (the copy) | No; the copy may lag behind, so compare them at checkups |
| The tool's memory | In the tool; at checkups, copy it into `notes/archive/` | |
| Task conversations | In the tool | Only one copy; write what matters into files as the rules say |
| Files the owner handed in | Recorded in `notes/RECEIVED_FILES.md` | |
| Users' data (projects that store users' things) | | |
| Keys and accounts | | Only one copy on purpose: every extra place is one more place to leak |

At checkups, look for new things that exist in only one copy, together with the tool-switch table (`dev-docs/SWITCHING.md` Section 1); add a row for each new one. When clearing, go through this table place by place (`dev-docs/CHECKUP.md` Section 5).

## 9. Repositories and version mapping

> Fill-in note: fill in at kickoff step 6. With only one repository, delete the public repository row and the two tables at the end.

| Repository | Public? | What it holds |
|---|---|---|
| `<working repository>` | | Saving work (commits), testing, backup; start committing from day one |
| `<public repository>` | Public | Only released versions, one commit each, never edited directly; passes the privacy scan before anything goes in (`dev-docs/PRIVACY.md` Section 3) |

- Releasing means syncing the latest confirmed content of the working repository over: change the version number and remove what belongs only to development (development tools, debugging switches, internal identifiers, the working repository's name, and its own changelog entries), checking item by item against the list at the end of this section, commit messages and every link included. The list is kept from day one; add a row whenever a new kind turns up. Contents and names don't say "beta" or anything like it; versions are told apart only by their version numbers.
- Even if the working repository is made public only for a while, check its whole history first as in `dev-docs/PRIVACY.md` Section 3.
- From the start, commit authorship uses an identity that reveals no personal information, following the privacy baseline (`dev-docs/PRIVACY.md` Section 1).
- If the two repositories use different version numbers, keep a mapping table, adding a row for each release:

| Public version | Working repository version | Working repository commit |
|---|---|---|

What a release removes:

| What to remove | Where | How to check |
|---|---|---|

## 10. Places where things pile up

> Fill-in note: fill in at kickoff step 7 from the project profile; one row for each of the owner's computers, giving only the kind and the system, not the computer's name.

| Place | What piles up | How much to keep, how often to clear |
|---|---|---|
| `notes/` | Process files, drafts, temporary tasks' folders | Number of top-level files (Section 4); cleared at checkups |
| In-between products | Mock-ups, previews, one-off notes, exported things | Cleared in the same round once used, or keep only the most recent few (Section 4) |
| Old installers (with packaging) | | Section 4 |
| Backups | | Section 4 |
| The tool's memory | Facts found, ways around problems | Size of the index (Section 4); moved into files at checkups |
| `<owner's computer>` | Old versions installed, downloaded packages, backups, test folders | At checkups, only listed by reading, and written as commands for the owner to run themselves |
| Task conversations | Finished but not marked finished; ones that can be deleted | Listed at checkups; deleted only when the owner says so (`dev-docs/CHECKUP.md` Section 5) |
| Files the owner handed in | | As recorded in `notes/RECEIVED_FILES.md`; ask the owner about clearing the ones that are done with |
| Branches other than the main branch in the repository | Branches left over after the work was done | List them at checkups; delete only when the owner says so |

## 11. Hard-to-change names and accounts

> Fill-in note: start with only the few that every project has; the ones specific to this kind of project (for example the app's identifier, what the places that store user data and keys are called), the agent adds after checking the project profile, and the owner confirms.

| Name or account | Where it is set | What depends on it | Decision |
|---|---|---|---|
| The project's public name | | | |
| Repository name and address | | | |
| Commit authorship | | | |
| Accounts for releasing and publishing to stores | | | |
| License | | | |

Before each one is first used, explain it as in `dev-docs/PRIVACY.md` Section 2, and decide after the owner has chosen; record it as a decision, then in this table.

## 12. Recalibration records

Each row is the state at the end of one recalibration, and the baseline for the next. The first row is recorded at the Phase 4 wrap-up; both tiers compare against the previous baseline. Only add rows at the bottom; don't change old rows. When a checkup shows signs that a recalibration is due, mention it (`dev-docs/CHECKUP.md` Section 2); whether to do one is the owner's call.

| Date | Version | Commit | Main drift | Rule changes | Packages built | Size of the two must-read files |
|---|---|---|---|---|---|---|
