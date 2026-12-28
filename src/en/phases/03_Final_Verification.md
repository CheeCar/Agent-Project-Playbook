# Phase 3 · Final verification

> **Send to**: the agent doing the final verification. If the work is split into several tasks, send it to the main task.
>
> **When to use**: before every release. For the first release, how thorough the check is depends on who it is for; for each later version, on how much that version changed (Section 1).
>
> **Goal**: check the version to be released and confirm it can be released; the problems found are split into two groups, "must fix before release" and "can ship with it", and the owner decides.
>
> **Not in scope**: no new features, no refactoring, no dependency upgrades (Section 0 item 2); no pushing, releasing, or deleting without the owner saying so explicitly this time.

---

## 0. Working rules

1. The shared rules are in `dev-docs/WORKFLOW.md` Sections 3 and 5; only what is particular to this guide is written here.
2. **Version freeze**: from the owner's "start" on ("Before starting" in Section 1), fix only problems found by the checks that the owner says to fix; no new features, no refactoring, no dependency upgrades. New requests the owner makes during this time go onto the to-do list (`dev-docs/TODO.md`), to be done after the release. During the freeze, write a line "Version frozen" in `dev-docs/STATUS.md` Section 1, and delete it once released (Section 6).
3. **Record what is found first; don't fix it directly**; it all goes to the owner together at confirmation point C (Section 5). Two cases don't wait and are reported right away: the check itself can't go on (for example the build fails); or a key or personal information is found to be already exposed, or users' data could be lost. When a key is already exposed, first ask the owner to revoke it and issue a new one, and only then talk about whether to clean the history.
4. **Every check comes with evidence**: the command run and an excerpt of its output, and where the screenshots and logs are; what wasn't done is marked "skipped" as in `dev-docs/WORKFLOW.md` Section 5.
5. **What can only be done elsewhere**: checks the agent can't do where it works (for example ones that can only run on the owner's computer) go to a task that can do them there, or onto the list the owner checks by hand (Section 2); what hasn't really been run there isn't written as "passed". Ask the owner first before using real data, accounts, or keys.
6. **Where results go**: under `notes/releases/` (with the minimal set, this folder and the `dev-docs/RELEASE.md` of Section 1 are created when needed, and once created get a row in `AGENTS.md` Section 8; which tier is used is written in `dev-docs/RELEASE.md`), one folder per release, named with the released version number. Three files in it: the check results `RELEASE_CHECK.md`; the list the owner checks by hand `MANUAL_CHECKLIST.md`; the release notes `RELEASE_NOTES.md`. When several tasks check together, one task first creates the skeleton of the check results and the others fill in only their own sections; or each writes its own, and one task combines them at the end.
7. With the minimal set: read the template files the project doesn't have from this package's `template/`; the to-do list and the other things only the full set has go into the two must-read files, as in `HANDOFF` Section 4; skip filling in the tables in `dev-docs/MAINTENANCE.md` and `dev-docs/CHECKUP.md`, running the counting script, and the checkup.

## 1. Tiers

**First release**: three tiers by who it is for, which set how thorough this check is; if earlier versions were used only by the owner, the first release to others is also settled here, and the version the owner has installed counts as the last released version, so upgrade and rollback are tried with it. Which categories each tier checks: see the "Which tier" column of the table in Section 2.

| Who it is for | Which tier | What it covers |
|---|---|---|
| Only the owner | Light | What would break the owner's own things (the categories marked "light" in the table in Section 2) |
| A few people you know | Medium | Plus what goes out with it, whether others can install and use it, and Section 4 |
| Public release | Full | All of Section 2, plus Sections 3 and 4 |

**Each later version**, by how much it changed:

- A small version that only fixes problems: recheck only what was changed.
- A version that adds features: check what this version changed, plus the small set done every time.
- Checking everything again from the start: only when the owner asks for it.
- For people other than the owner, every version also adds Section 4.

**The small set done every time** (done for every version that adds features; not for a small version that only fixes problems, though the privacy scan is done every time something is sent out, `AGENTS.md` 6.1): once everything has been checked the first time, settle with the owner which ones they are, and write them as one short file, "how to run it next time": `dev-docs/RELEASE.md`. Four things in it: what each tier checks; how each one is checked (what to run, what to look at); the platform-specific table (Section 2); the arrangements after release (Section 6). When picking, look at two things: the checks that caught problems this time; the checks that keep things safe (`dev-docs/CHECKUP.md` Section 6). Once it is created, add a row to the file index in `AGENTS.md` Section 8; it is a list followed every time, so also add a row to the table in `dev-docs/CHECKUP.md` Section 2 (as Section 6 of that file says). From then on, each version first follows that file, and follows this guide for what the file doesn't cover.

The "Which tier of final verification" row of the switch table (`dev-docs/MAINTENANCE.md` 1.2) says which tier is used now.

**Before starting**, the main task first sends the owner a message with these things:

1. Which version is being released this time, and its version number; what changed since the last released version (from the dev log and the commit history). For the first release, what was done since kickoff.
2. Preconditions: no task is changing code; the most recent full verification passed (`dev-docs/WORKFLOW.md` Section 4); the two must-read files aren't over their limit. Write down any that isn't met.
3. Which tier is suggested, and why; and whether this counts as an official version, for the owner to decide (if it does, do the checkup in Section 2).
4. Division of work: which the agent checks itself, which have to be checked elsewhere, and which the owner checks by hand, with how many in all. Items on the to-do list marked "before release" are scheduled in too.
5. The platform-specific table (Section 2): for the first release, draft one; for later ones, follow `dev-docs/RELEASE.md`, and write down anything to add.
6. Code to change for the release (for example the version number): suggest finishing it before the freeze, so that what is checked is the very package that will go out; if that can't be scheduled, say so, and the owner decides.

Then wait for "start".

## 2. The checklist

Check results are written into this version's `RELEASE_CHECK.md`, one table per category:

| ID | What to check | Who does it | Result (passed / failed / skipped) | Evidence | Notes |
|---|---|---|---|---|---|

Only the categories every kind of project has are listed here:

| Category | What to check | Which tier |
|---|---|---|
| Features | All tests: how many passed, how many failed, how long they took. Walk through the main steps from the start, the way users get it (listed from "what counts as done" in `dev-docs/TODO.md` Section 1). For projects that store users' things: after upgrading from the last released version, users' things and settings are all still there (`AGENTS.md` 6.9; if there is no earlier released version, write "skipped: first release") | Light, medium, full |
| Build and settings | Build it from a clean copy of the code, recording the tools and versions used and how many warnings there are. What goes out has no debug switches, test addresses, extra logging, or test keys. The version number and the publicly shown copyright are right and carry no personal information; if there is an "About" page, look at it too | Light, medium, full |
| Text in the repository | Text in the source and the tests is in the agreed language (`STANDING_INSTRUCTIONS.md` Section 1 item 6); translations kept separately and users' own content don't count. Word lists must not be hidden: a list stored as checksums, in another encoding, or assembled at run time isn't found by searching for visible text. So for each fixed value in the code whose meaning can't be seen (a string of characters, a string of numbers), find out where it comes from, what it is compared with, and what happens to the input on a match; look only at how it is used, without recovering the original words. A hidden word list fails; a check that content hasn't changed stays; a value whose use isn't clear does not pass | Light, medium, full |
| Keys | No keys in the code, the whole commit history, or the built packages; how keys are stored; every network connection is encrypted; whether dependencies have known vulnerabilities (if a tool can check) | Light, medium, full |
| Privacy | Scan everything that will be sent out as in `dev-docs/PRIVACY.md` Section 3, each repository written up separately; for what is found, write only where it is and which kind, don't change it, and the owner decides (Section 5). Which of the user's things the program collects, where they are stored, whether users can delete them; when it collects other people's personal information, ask the owner whether those people need to be given a privacy notice and asked for consent; the owner checks the local requirements | Medium, full |
| When things go wrong | No network, the other side not answering or answering wrongly, keys no longer valid, stored things that can't be read: no crash, a message shown, recovering by itself. Edges of time: time zones, daylight saving time, passing midnight. Empty data, lots of data, very long names. Things that stay open: still right after being left alone for a while (for example after sleep), no crash after being open for a long stretch. Things that run once and finish (for example command-line tools, scripts): still right when run again after being interrupted halfway, with no half-finished files left behind | Medium, full |
| Performance | Pick from the project profile: for things that stay open, how long it takes to open, how much it uses when idle, whether memory grows the longer it is open, how often it refreshes, how many requests it sends, whether it drains power; for things that run once and finish (for example command-line tools, scripts), how long one run takes, how much memory it uses, how much slower it gets with more data; for web pages, how long they take to open | Full |
| Accessibility (with a user interface) | To the level turned on in the switch table (`dev-docs/DESIGN_RULES.md` Section 2): states can be told apart in the colorblind modes; nothing is told apart only by color; text contrast is enough; walk through the main steps with a screen reader; the main steps can be done with the keyboard alone | Medium, full |
| Documents | The install, build, and run steps in the documentation work when followed. The structure description (`dev-docs/ARCHITECTURE.md`) matches the code; trade-offs visible in the code are all in the decision log; the to-do list and STATUS are true to the facts, with nothing done still left in them; run the counting script once (`dev-docs/MAINTENANCE.md` Section 5) and write the numbers into the check results; the file index matches the actual files; do a load check (`dev-docs/TASKS.md` Section 1), where answers that can't be given or are wrong count as failed | Medium (install steps only), full |
| Platform-specific | The agent adds a table from the project profile (`dev-docs/MAINTENANCE.md` 1.1): checks only this kind of platform has (for example signing, store requirements, several system versions), each row saying what to check and which tier; the owner confirms | Per that table |

- **The list the owner checks by hand**, `MANUAL_CHECKLIST.md`: things that need human eyes or ears, and things that need the owner's own accounts, keys, or real data, combined into one file. Each item says how to do it and what counts as passing; what the agent can try out itself isn't put in. The list first goes to the owner to confirm (whether it is complete, whether it can be followed), and checking starts once it is confirmed; when done, the owner answers with the IDs that failed, or ticks the items in the file. Items already in another list are written in only one place, with a pointer in the other.
- **Checkup**: do one before an official release (`dev-docs/CHECKUP.md` Section 1), finished before confirmation point C, with its list going to the owner at the same time; whether this release counts as an official version is asked first when the tier is set (Section 1).
- The check results end with a line "Checks that caught problems this time": which item, and what it caught. Picking the small set done every time (Section 1) and trimming lists at checkups (`dev-docs/CHECKUP.md` Section 2) both rely on this line.
- When each task has finished checking, it sends the owner its categories' results to confirm: how many passed, failed, and skipped, what failed, and why things were skipped. They go into the final check results only once confirmed.

## 3. Three more things for a public release

1. **Changelog**: for each release, add an entry at the top of the changelog in the repository (for example `CHANGELOG.md`): version number, date, main changes. The content comes from the release notes the owner has confirmed (Section 6).
2. **Known problems for users**: for problems fixed only after release, put a note where users look first when reporting problems (for example a pinned one). Write only the few more serious ones that users really will hit, one sentence each, plus "what to do"; which ones is the owner's call. Cross each one off when it is fixed, and close the note when all are fixed. The release notes don't list them separately; only their last line points there.
3. **The last package** (with packaging): when fixed packages follow one after another before release, settle with the owner which one is the last. After that, record without fixing, except for crashes, data loss, privacy problems, and failing to install; serious ones go into the known problems for users, the others onto the to-do list for after release.

## 4. Before handing it out

For versions going to people other than the owner, do this every time, small versions too:

- **With two repositories**: the public repository only gets released versions from the working repository, after they pass the privacy scan (`dev-docs/MAINTENANCE.md` Section 9). When checking commit history, check both repositories and write them up separately; things for the owner to decide (whether to clean history, whether to push, whether to release) say which repository, and whether it is public now and whether it will be later.
- **A real look**: as in `dev-docs/PRIVACY.md` Section 4, open what will be handed out and look at it. Before the first time anything is handed out, also look through the whole table of hard-to-change names and accounts (`dev-docs/MAINTENANCE.md` Section 11).
- **The guide for outside agents**: if there is one, check the `AGENTS.md` in the source folder against the internal rules and documents, and fix what doesn't match first; if there isn't, ask the owner before the first public release whether to add it (`dev-docs/PRIVACY.md` Section 5).
- **A machine that has never had it**: for things that are installed, take the very package to be released, install it once on a machine that has never had it (with no spare machine, use a newly created user account or a clean virtual environment; with neither, put it on the list the owner checks by hand), following the instructions, open it once, and walk through the main steps; for web pages, services, and the like, walk through from the start in a browser that has never been signed in. There is no need to release first for this step.
- **Can go back**: keep the last released version; the release notes say clearly how users install it again if the new one has problems (for web pages and services, how to roll back to the previous deployment and what happens to the data); before releasing, really try going back once by the written steps. "Can roll back" can't be only something written in documents. If there is no earlier released version, instead really uninstall it once by the written steps (for web pages and services, the steps say how to take the deployment down), and see that everything it installed can be removed.

## 5. Confirmation point C, fixes, and rechecks

Once everything has been checked (including the results of the owner's hand checks), send the owner:

1. How many passed, failed, and skipped.
2. The failures, by severity, in two groups:
   - **Must fix before release**: crashes, data loss, privacy or keys exposed, main features unusable, important information told apart only by color.
   - **Can ship with it**: goes onto the to-do list; for a public release, the more serious ones go into the known problems for users (Section 3).
3. What was skipped and why, and whether skipping it carries risk.
4. The path of `RELEASE_CHECK.md`, asking the owner to read it through.
5. Ask the owner to answer: whether the check results are confirmed; which to fix and which to ship with; whether to clean the commit history of personal information that was found (asked per repository, Section 4).

**Fixes**: change them one by one as in `dev-docs/WORKFLOW.md` Section 3: plan first, then change, verify, and each one's result waits for the owner's "confirm". Who changes which files follows `dev-docs/WORKFLOW.md` Section 1. Once all are confirmed, combine them into one package for full verification (`dev-docs/WORKFLOW.md` Section 4), and give the results to the owner to confirm too.

**Rechecks**: recheck only the categories that were changed, and update the results and dates in `RELEASE_CHECK.md`.

**Cleaning commit history**: for what the owner says to clean, open a separate task, and first give a complete plan: what changes, how to back up, and what it means for people who already have a copy. It can't be taken back once changed, so do it only after the owner confirms.

## 6. Release and arrangements after release

1. **Release notes**: write `RELEASE_NOTES.md` for users, not about how things work inside. Keep the first one short: one sentence of introduction, a few main features, what system it needs, how to install it, pointing to the documentation; if other people's data, assets, or code are used, add a sentence of credit (`AGENTS.md` 6.10). Later versions say what was added and what was fixed. For a public release, the last line points to the known problems for users (Section 3). Give the full text to the owner to confirm, and change it per the owner's comments until it is confirmed.
2. **Release**: once the release notes are confirmed, ask the owner which repository to push to, and whether to release and where; whether it counts as an official version stays as set in Section 1; if something has changed, bring it up again. Do as the owner answers this time; when done, send the owner the result (version number, link, what was released) to confirm.
3. **After releasing**: delete the "Version frozen" line in STATUS; with two repositories, add a row to the version mapping table (`dev-docs/MAINTENANCE.md` Section 9); log one line in the dev log; ask the owner whether the level in the profile should change (top of `owner/OWNER_PROFILE.md`).
4. **After the first release**: tell the owner "ready for Phase 4", and don't start Phase 4 yourself.

**Arrangements after release**: after the first release, in the message telling the owner "ready for Phase 4", ask four things: where feedback comes from; how urgent fixes go; who writes the release notes; which dates go into the dated-items table; for a service that is always on (a website, a backend), ask one more: how to find out when it stops, and who looks. The answers are written into `dev-docs/RELEASE.md`; for the dated ones, add a row for each in `dev-docs/MAINTENANCE.md` Section 6, and give the owner a calendar file. If they change later, change these two places the same way.

## 7. Reporting

The first line of every progress message in this phase:

```text
[task name] Phase 3 (which categories were checked): done / stuck / waiting for confirmation
```

Below it, write in the format of `dev-docs/WORKFLOW.md` Section 5; lines with nothing in them say "none". Check reports have one more line: how many passed, failed, and skipped.
