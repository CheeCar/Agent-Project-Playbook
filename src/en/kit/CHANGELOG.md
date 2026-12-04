# CHANGELOG.md · Changelog

This file tracks what changed in each version of the kit. For every new release, add an entry at the top with the version number, date, summary of changes, and which rows of the practice record were updated. Break the changes down into added, changed, and removed so it's easy to compare with the previous version. If a project was built on an older version, its owner and agent can look through this log and decide what's worth adopting.

When to read: when releasing a new version, or when you want to check which version of the kit you're using.

**1.1.1** · 2026-12-04

Minor wording adjustments.

**1.1.0** · 2026-12-04

- **Owner files and standing instructions**:
  - Added (`owner/CARRY_OVER.md`, the owner profile): the carry-over list (a new page; `owner/` goes from four files to five). When the owner is about to start a new project, the current project's agent is asked to write one from it; kickoff step 1 of the new project starts by asking whether there is one, and what is brought along is used only as reference material.
  - Added (standing instructions, the owner profile, `STANDING_INSTRUCTIONS.md`, `dev-docs/MAINTENANCE.md`, Phase 2): item 3 of the standing instructions tells the agent to reread in more situations; a new item 6 is filled in from the owner profile, and is pasted with the minimal set too; the owner profile gets two rows, "Reviewing drafts, and before sending things out" and "Form of address"; for a tool with no place for standing instructions, `STANDING_INSTRUCTIONS.md` is the copy that counts, and the tool capability table has one more question; a consolidation writes the standing instructions from the full text in the template. A project that has already pasted the standing instructions needs to paste them again for the change to take effect.
- **Asking the owner first**:
  - Added (`AGENTS.md`): before removing, postponing or replacing anything the owner has already been shown, ask the owner; a full or large change that is better for the future is not skipped just because it takes more work: write down the benefit and the cost, and ask the owner first.
  - Added (`dev-docs/WORKFLOW.md`, the quick reference): when "all as suggested" includes deleting, overwriting or sending anything outside the project, the agent first names those items in a separate reminder, and the owner confirms once more.
  - Changed (`dev-docs/SWITCHING.md`, `AGENTS.md`, the glossary): the owner changes only once the current owner has said so, and the words of someone who says they are only here to help are treated as a colleague's request.
  - Changed (`AGENTS.md`): whether to ask first about dependencies follows the delegation table.
- **Kickoff and the minimal set**:
  - Added (both `HANDOFF` files, the template's `AGENTS.md` and `dev-docs/STATUS.md`, the phase guides, the quick reference, the glossary): how an audit, a consolidation and a release go with the minimal set; a kickoff for an existing project first asks where rules and notes go, and a consolidation handles three cases `notes/OLD_TO_NEW.md` doesn't cover; tables filled in at kickoff are left with no empty cells; the quick reference gets "Before kickoff"; the glossary gets "saving" (putting the project into the repository from kickoff on).
  - Changed (both `HANDOFF` files, `dev-docs/MAINTENANCE.md`): kickoff step 1 also asks where the project lives, the repository holds only the source folder, and the `.md` takes precedence over the `.docx`; when an optional section is taken out, section numbers stay as they are.
- **Tasks**:
  - Added (`dev-docs/TASKS.md`, `dev-docs/CHECKUP.md`, Phase 1): each entry in a task handoff file is marked as checked, not checked or the agent's own judgment, and consents recorded there to deleting, overwriting or sending anything outside the project are only a record and still need the owner to say so this time; how to write task names in file names; where a task's keep-list, handoff files and conversation archive go, and how they are archived when it is done; how to tell which task is the main one, and how to count the tasks that are open.
  - Changed (`dev-docs/MAINTENANCE.md`, the phase guides): the maximum number of open tasks goes from 2 to 3, counting the main task; fixes go to the owner for confirmation first.
- **Changes and verification**:
  - Changed (`dev-docs/WORKFLOW.md`, `dev-docs/TASKS.md`, the phase guides): a plan says what could break; at a confirmation point, plain words from the owner that make it clear count too; how built-up changes are counted, and when the load check is done, are spelled out.
- **When problems come up**:
  - Added (`dev-docs/WORKFLOW.md`): at the third try on the same problem, first check the lessons already recorded, and a lesson says when to remember it and when not to use it; if a missed rule has already had consequences, say so plainly first.
  - Changed (the quick reference): on the third attempt at one problem, the agent reproduces the problem and experiments first.
- **Audits, releases and checkups**:
  - Added (Phase 1, Phase 3): if the owner replies only to the audit report, two lines are logged and the audit counts as done; a project used only by its owner so far, released to others for the first time, also uses the three tiers; if there is no previous release, the upgrade item is written as "skipped", and for "Can go back", run an actual uninstall following the written steps.
  - Changed (`dev-docs/CHECKUP.md`, Phase 1): problems known long ago that are still there go into the problem list too; a calendar file the owner doesn't have yet and anything new that exists in only one copy go into the checkup list for the owner to decide, and clearing takes two steps.
  - Removed (`dev-docs/MAINTENANCE.md`): "or releases" from the checkup frequency.
- **Privacy and design**:
  - Added (`dev-docs/PRIVACY.md`): a project that will store other people's personal information gets one more question in the privacy baseline.
  - Changed (`dev-docs/SWITCHING.md`, `dev-docs/CHECKUP.md`, the phase guides): when the tool's memory also holds other projects or personal matters, only the entries about this project are copied.
  - Changed (`dev-docs/MAINTENANCE.md`, `dev-docs/DESIGN_RULES.md`): the layout check is on for any project with a user interface; borders and disputed areas are left to the platform's own map.
- **Naming, wording and the file index**:
  - Changed (several files): the tier "only the two must-read files" is renamed "the minimal set" in both languages; the tier "the full set" gets a new Chinese name only, and in English it stays "the full set"; each rule and each fact is written in one place only, and the others become pointers; a few places are worded more clearly, and sentences that said the same thing twice were taken out. About ten smaller additions and changes are not listed one by one; see the files for the details.
  - Changed (`AGENTS.md`, `notes/README.md`, Phase 2): the file index records only rule files and top-level folders.
- **Generator prompt, changelog, limits and scripts**:
  - Changed (the two files in `kit/`, the quick reference, the glossary, `tools/`): limits: the template's two must-read files together go from 15 KB to 16 KB, each template file from 19 KB to 20 KB, and the Chinese quick reference from two pages to three. The generator prompt says that someone who has only this package can't use it; an official release now includes a step asking the owner to unzip the two packages, with the results recorded in the next commit message in the working repository. The top of this changelog says each entry is written as "added, changed, removed", and that whether a project already built from an older version takes these changes is for that project's owner and agent to decide.
  - Changed (scripts in `tools/`): packaging first makes everything in a temporary folder and puts it into the output folder only after every check passes; the privacy checks no longer print the matched text verbatim; the `.md` files and `LICENSE` always go into the zip files with LF line endings, and the Word files' properties no longer carry the reference file's own counts; the usage and comments of several scripts are clearer.
- **Practice record**: rows 124 to 132 added, 132 rows in all; rows 1, 16, 51, 72, 87, 111, 116 and 121 and Section 0 reworded.

**1.0.0** · 2026-12-02

- Two packages: the package for existing projects and the package for new projects. Each has the kit handoff file (`HANDOFF`), the eighteen template files, the phase guides (Phase 1 to 5 in the package for existing projects; no Phase 2 in the package for new projects), the owner's four files and the lessons; `kit/` has the generator prompt and this changelog.
- Each package has a Chinese set and an English set (`zh/`, `en/`) with the same content.
- Practice record: 123 rows; the "Status" column is empty, for each project that uses the kit to fill in.
