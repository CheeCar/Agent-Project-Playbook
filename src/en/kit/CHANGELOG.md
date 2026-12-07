# CHANGELOG.md · Changelog

This file tracks what changed in each version of the kit. Whenever a new version comes out, a new entry is added at the top with the version number, date, summary of changes, and any updated rows in the practice record. Changes are grouped under added, changed, and removed so it's easy to compare with the previous version. If a project was built on an older version, its owner and agent can look through this log and decide what's worth adopting.

When to read: when releasing a new version, or when you want to check which version of the kit you're using.

## 1.2.0 · 2026-12-07

- **Limits**:
  - Changed (`dev-docs/MAINTENANCE.md` Sections 4 and 5): every limit in the table must be actively tracked—anything measurable from files is handled by the counting script, and anything else is checked on the spot at the relevant step. Limits nobody checks aren't listed, and length guidance for on-demand files is treated as writing style rather than a table limit.
  - Added (`dev-docs/MAINTENANCE.md` Section 4): two new limits—5 KB each for a task's keep-list and the standing instructions.
  - Changed (`dev-docs/TASKS.md` Section 3, `STANDING_INSTRUCTIONS.md` opening, Phase 2 [2B item 2], Phase 5 Section 5 item 2): replaced "one page at most" with a reference to the limits in that table.
  - Changed (fill-in note under `AGENTS.md` Section 4): for the minimal set, recount the two listed limits whenever either of the two must-read files changes.
- **Rule enforcement**:
  - Added (`dev-docs/CHECKUP.md` Section 6): a table mapping each rule to the test or script that enforces it (or noting that it relies on judgment), along with what the check doesn't cover. Update the table in the same change whenever a check is added or removed.
  - Added (Phase 2 [2A item 2], Phase 5 Section 4 item 2): during consolidation, log existing tests and checks in this table; at recalibration, rules backed by automated checks can be trimmed down to one sentence plus the check's name.
- **Code file descriptions**:
  - Added (`dev-docs/ARCHITECTURE.md` Section 1, `kit/GENERATOR_PROMPT.md` Section 10): each code file now starts with a brief header stating its purpose; the structure description covers only what isn't obvious from the code itself, rather than walking through files one by one.
  - Added (Phase 2 [2A completion criteria]): when an existing structure description walks through code file by file, add it to the to-do list and move those notes into each file's header the next time that file is touched.
- **Optional recalibration step**:
  - Added (Phase 5 Section 1, last sentence of Section 2): an optional text audit and comparison experiment for both tiers. First audit all agent-facing text, then run a comparison experiment on copies of the project—running the same tasks several times with fuller vs. leaner rule sets to see if the results differ. Tasks must be challenging enough to show a real difference. Ask the owner whether to run this alongside the inventory recommendations, including a rough cost estimate. Safety, privacy, and owner-communication rules are never removed based on experiment results.
  - Added (glossary): "text audit" and "comparison experiment".
- **Temporary task conversation archives**:
  - Changed (`dev-docs/TASKS.md` 4.2 and 4.3): write the archive in the task's own folder first, then have a regular task copy it into `notes/archive/conversations/` when the task wraps up—delete the folder only after copying. Previously, the archive was kept or deleted along with the folder; archives already deleted that way don't need to be recreated.
- **Checkups**:
  - Changed (`dev-docs/CHECKUP.md` Section 3 item 6): when reviewing the rule files, also look for rules added since the last checkup that could be enforced by a test or script instead. Full audits of agent-facing text and comparison experiments aren't done during checkups.
  - Changed (`dev-docs/CHECKUP.md` Section 3 item 7): text that merely restates what the code already does also counts as removable.
  - Changed (`phases/05_Recalibration.md` Section 3 item 7): updated to specify "the first two kinds" from item 6, keeping the recalibration review scope unchanged.
- **Replies**:
  - Added (`STANDING_INSTRUCTIONS.md` Section 1 item 2): when referencing a numbered item, add a brief note on what it refers to.
- **Changelog and English formatting**:
  - Changed (this changelog): version lines now use `##` headings; polished the wording of 1.0.0 and 1.1.0 without changing their meaning (split long items into lists and smoothed out phrasing in both Chinese and English); formatted 1.1.1 using the breakdown described at the top.
  - Changed (scripts in `tools/`): `build_kit.py` now reads the version and date from the `##` heading line.
  - Changed (all English text, including scripts in `tools/`): added Oxford commas to lists of three or more items.
- **Practice record**: added rows 133–136 (136 rows total) and reworded rows 51, 66, and 88 (plus Oxford commas in the English version).

## 1.1.1 · 2026-12-04

- Added: nothing.
- Changed: minor wording adjustments.
- Removed: nothing.
- Practice record: nothing.

## 1.1.0 · 2026-12-04

- **Owner files and standing instructions**:
  - Added (`owner/CARRY_OVER.md`, owner profile): the carry-over list (a new page; `owner/` goes from 4 files to 5). When the owner is ready to start a new project, the current project's agent drafts a list from this template. Kickoff step 1 of the new project asks whether one exists, and any carried-over notes are used for reference only.
  - Added (standing instructions, owner profile, `STANDING_INSTRUCTIONS.md`, `dev-docs/MAINTENANCE.md`, Phase 2):
    - Item 3 of the standing instructions now triggers a reread in more situations.
    - New item 6 is filled in from the owner profile and should be pasted into minimal-set projects as well.
    - The owner profile now includes two new rows: "Reviewing drafts, and before sending things out" and "Form of address".
    - For tools without a standing-instructions field, `STANDING_INSTRUCTIONS.md` serves as the main copy, and the tool capability table adds one more question.
    - During consolidation, the standing instructions are written from the full template text.
    - Projects that have already pasted the standing instructions need to re-paste them for these changes to take effect.
- **Asking the owner first**:
  - Added (`AGENTS.md`): before removing, postponing, or replacing anything the owner has already been shown, ask the owner; don't skip a broader or larger change that's better long-term just because it takes more work: write down the benefit and the cost, and let the owner decide.
  - Added (`dev-docs/WORKFLOW.md`, quick reference): when "all as suggested" includes deleting, overwriting, or sending anything outside the project, the agent first names those items in a separate reminder, and the owner confirms once more.
  - Changed (`dev-docs/SWITCHING.md`, `AGENTS.md`, glossary): ownership changes only after the current owner explicitly approves it, and input from someone who says they're just helping out is treated as a colleague's request.
  - Changed (`AGENTS.md`): whether to ask first about dependencies follows the delegation table.
- **Kickoff and the minimal set**:
  - Added (both `HANDOFF` files, template `AGENTS.md` and `dev-docs/STATUS.md`, phase guides, quick reference, glossary):
    - How audits, consolidations, and releases work for minimal-set projects.
    - Existing-project kickoffs now start by asking where rules and notes live, and consolidation covers three cases not handled by `notes/OLD_TO_NEW.md`.
    - Kickoff tables must be filled out with no empty cells.
    - The quick reference now includes "Before kickoff", and the glossary includes "saving" (putting the project into the repository from kickoff onward).
  - Changed (both `HANDOFF` files, `dev-docs/MAINTENANCE.md`): kickoff step 1 also asks where the project lives, the repository holds only the source folder, and the `.md` takes precedence over the `.docx`; when an optional section is taken out, section numbers stay as they are.
- **Tasks**:
  - Added (`dev-docs/TASKS.md`, `dev-docs/CHECKUP.md`, Phase 1):
    - Each entry in a task handoff file must be marked as verified, unverified, or the agent's own judgment. Any prior approval recorded there for deleting, overwriting, or sending anything outside the project is for reference only—the owner still needs to confirm it again before acting.
    - How to format task names in file names.
    - Where to store a task's keep-list, handoff files, and conversation archive, and how to archive them once the task wraps up.
    - How to identify the main task and count open tasks.
  - Changed (`dev-docs/MAINTENANCE.md`, phase guides): the maximum number of open tasks goes from 2 to 3, counting the main task; fixes go to the owner for confirmation first.
- **Changes and verification**:
  - Changed (`dev-docs/WORKFLOW.md`, `dev-docs/TASKS.md`, phase guides): a plan says what could break; at confirmation points, any clear everyday phrasing from the owner counts as confirmation; how accumulated changes are counted, and when the load check is done, are spelled out.
- **When problems come up**:
  - Added (`dev-docs/WORKFLOW.md`): on the third attempt at the same issue, check existing lessons first; each lesson now specifies when to apply it and when not to; if a missed rule has already had consequences, be upfront about it first.
  - Changed (quick reference): on the third attempt at one problem, the agent reproduces the problem and experiments first.
- **Audits, releases, and checkups**:
  - Added (Phase 1, Phase 3):
    - If the owner replies only to the audit report, log two lines and mark the audit done.
    - Projects previously used only by the owner also use the three tiers when released to others for the first time.
    - If there is no previous release, mark the upgrade item "skipped", and for "Can go back", run an actual uninstall following the written steps.
  - Changed (`dev-docs/CHECKUP.md`, Phase 1): long-standing unresolved issues go into the problem list too; any calendar files not yet handed off to the owner, along with new single-copy items, are listed during checkups for the owner to decide on, with cleanup handled in two steps.
  - Removed (`dev-docs/MAINTENANCE.md`): "or releases" from the checkup frequency.
- **Privacy and design**:
  - Added (`dev-docs/PRIVACY.md`): a project that will store other people's personal information gets one more question in the privacy baseline.
  - Changed (`dev-docs/SWITCHING.md`, `dev-docs/CHECKUP.md`, phase guides): when a tool's memory includes other projects or personal info, copy only entries relevant to this project.
  - Changed (`dev-docs/MAINTENANCE.md`, `dev-docs/DESIGN_RULES.md`): enabled the layout check for any project with a UI; borders and disputed areas are left to the platform's own map.
- **Naming, wording, and the file index**:
  - Changed (several files):
    - Renamed the tier "only the two must-read files" to "the minimal set" in both languages; updated the Chinese name for "the full set" while keeping its English name unchanged.
    - Consolidated each rule and fact into a single source of truth, replacing other occurrences with pointers; clarified wording in several places and removed duplicate sentences.
    - About ten smaller additions and edits aren't listed individually—see the files for details.
  - Changed (`AGENTS.md`, `notes/README.md`, Phase 2): the file index records only rule files and top-level folders.
- **Generator prompt, changelog, limits, and scripts**:
  - Changed (two files in `kit/`, quick reference, glossary, `tools/`):
    - Limits: the template's two must-read files together go from 15 KB to 16 KB, each template file from 19 KB to 20 KB, and the Chinese quick reference from two pages to three.
    - The generator prompt notes that someone who only has this package can't use it.
    - An official release now includes a step asking the owner to unzip the two packages, with the results recorded in the next commit message in the working repository.
    - The top of this changelog specifies that each entry uses "added, changed, removed", and that whether a project built on an older version adopts these changes is up to its owner and agent.
  - Changed (scripts in `tools/`):
    - Packaging now builds everything in a temporary folder first and puts it into the output folder only after every check passes.
    - The privacy checks no longer print the matched text verbatim.
    - The `.md` files and `LICENSE` always go into the zip files with LF line endings; the Word files' properties no longer carry the reference file's own counts.
    - The usage and comments of several scripts are clearer.
- **Practice record**: added rows 124–132 (132 rows total) and reworded rows 1, 16, 51, 72, 87, 111, 116, and 121, plus Section 0.

## 1.0.0 · 2026-12-02

- Two packages: the package for existing projects and the package for new projects. Each has the kit handoff file (`HANDOFF`), 18 template files, the phase guides (Phases 1 to 5 in the package for existing projects; no Phase 2 in the package for new projects), 4 owner files, and the lessons; `kit/` has the generator prompt and this changelog.
- Each package has a Chinese set and an English set (`zh/`, `en/`) with the same content.
- Practice record: 123 rows; the "Status" column is left blank for each project to fill in.
