# CHANGELOG.md · 版本记录

这份文件记录套件各版本的更新。每当有新版本发布时，会在本文档最上方新增一条，写明版本号、日期、具体改动，以及实践记录更新了哪几行。改动按“加了、改了、去掉了”分类列出，方便和上一版对照；如果项目是用旧版建好的，要不要跟进，由项目所有者和 agent 看完后自己决定。

什么时候读：发布新版本时，或者想确认手上这套文件是哪一版时。

## 1.2.0 · 2026-12-07

- **上限**：
  - 改了（`dev-docs/MAINTENANCE.md` 第 4、5 节）：表里的每项上限都必须有明确统计方式——能从文件里算出的由统计脚本负责，算不出的在对应步骤现场核对；没人统计的不列作上限。按需才读的内容，篇幅控制属于写法建议，不进这张表。
  - 加了（`dev-docs/MAINTENANCE.md` 第 4 节）：新增两项上限——每个任务的“留着的清单”、常驻指令，各 5 KB。
  - 改了（`dev-docs/TASKS.md` 第 3 节，`STANDING_INSTRUCTIONS.md` 开头，Phase 2 2B 第 2 条，Phase 5 第 5 节第 2 条）：把“一页以内”改为指向该表中的对应上限。
  - 改了（`AGENTS.md` 第 4 节下的填写说明）：精简版记录的两项上限，每次改动必读两份文件时重新统计。
- **规则兜底方式**：
  - 加了（`dev-docs/CHECKUP.md` 第 6 节）：新增一张对照表，记录每条规则是由哪个测试或脚本兜底，还是靠人工判断，并注明检查覆盖不到的地方；增删检查时同步更新这张表。
  - 加了（Phase 2 2A 第 2 条，Phase 5 第 4 节第 2 条）：整合阶段把已有测试和检查填入该表；校准时，已有检查兜底的规则可将细节精简为一句话加检查名称。
- **代码文件说明**：
  - 加了（`dev-docs/ARCHITECTURE.md` 第 1 节，`kit/GENERATOR_PROMPT.md` 第 10 节）：每个代码文件开头写明自身用途；结构说明只写代码里看不出的信息，不再逐个文件介绍代码。
  - 加了（Phase 2 2A 做完的标准）：现有结构说明里逐个文件介绍代码的内容，记入待办，等后续改到对应文件时再移入文件头。
- **校准时的可选步骤**：
  - 加了（Phase 5 第 1 节，第 2 节最后一句）：新增文字审计和对比实验，两档都可以选用——先对给 agent 看的全部规则文字做一遍完整审计，再在项目副本上做对比实验（用同一批有足够难度的任务，分别在规则较多和较少的情况下各跑几次，看结果是否有差异）。是否要做，在盘点给建议时一并询问所有者并说明大概成本；涉及安全、隐私以及与所有者沟通的规则，不因实验结果而删除。
  - 加了（术语表）：补充“文字审计”“对比实验”。
- **临时任务的对话存档**：
  - 改了（`dev-docs/TASKS.md` 4.2、4.3）：先记在临时任务自己的文件夹里，任务结束时由正式任务拷进 `notes/archive/conversations/`；需要删除文件夹的，拷完再删。此前是随文件夹一并保留或删除，已随文件夹删掉的不用补写。
- **体检**：
  - 改了（`dev-docs/CHECKUP.md` 第 3 节第 6 条）：通读规则文件时多排查一类——上次体检后新增的规则里，有没有能改用测试或脚本兜底的；面向 agent 的整套文字审计和对比实验不在体检阶段做。
  - 改了（`dev-docs/CHECKUP.md` 第 3 节第 7 条）：只是把代码逻辑复述一遍的文字，也算可清理项。
  - 改了（`phases/05_Recalibration.md` 第 3 节第 7 条）：同步改为“第 6 条说的前两种”，校准通读时的排查范围不变。
- **回复**：
  - 加了（`STANDING_INSTRUCTIONS.md` 第 1 节第 2 条）：提到编号时，顺带用一句话说明它指什么事。
- **版本记录与英文格式**：
  - 改了（这份版本记录）：版本号行改为 `##` 标题；润色了 1.0.0 和 1.1.0 的措辞（内容不变），将长句拆成小列表并顺了中英文里几处生硬表达；1.1.1 改为按开头体例分项列写。
  - 改了（`tools/` 的脚本）：`build_kit.py` 改为从 `##` 标题行读取版本号和日期。
  - 改了（全套英文及 `tools/` 的脚本）：三项及以上的并列列举，在最后一项前统一补上逗号。
- **实践记录**：新增第 133 到 136 行，共 136 行；修改第 51、66、88 行措辞（英文版同步补全了并列逗号）。

## 1.1.1 · 2026-12-04

- 加了：没有。
- 改了：调整了一些文案细节。
- 去掉了：没有。
- 实践记录：没有。

## 1.1.0 · 2026-12-04

- **所有者的文件和常驻指令**：
  - 加了（`owner/CARRY_OVER.md`，所有者档案）：新增“带去新项目的清单”（`owner/` 由 4 份增至 5 份）。开新项目前，可让当前项目的 agent 照模板整理一份；新项目开工第 1 步会先询问有没有这份清单，带过来的内容仅作参考资料。
  - 加了（常驻指令，所有者档案，`STANDING_INSTRUCTIONS.md`，`dev-docs/MAINTENANCE.md`，Phase 2）：
    - 常驻指令第 3 条补充了更多需要先重读的情况。
    - 新增第 6 条，按所有者档案填写，精简版项目同样需要粘贴。
    - 所有者档案新增“看稿和发出去以前”和“称呼”两行。
    - 如果工具不支持设置常驻指令，以 `STANDING_INSTRUCTIONS.md` 为准；工具能力表相应增加一问。
    - 整合时直接按样板全文编写常驻指令。
    - 已经粘贴过常驻指令的项目，需要重新粘贴才会生效。
- **先问所有者**：
  - 加了（`AGENTS.md`）：给所有者看过的东西，要拿掉、推后或替换时先问所有者；大改或全改对以后更好的，不因为费事就跳过，写清好处和代价再请所有者定。
  - 加了（`dev-docs/WORKFLOW.md`，速查页）：当“全部照建议”涉及删除、覆盖或发到项目外的内容时，先单独提醒，由所有者再确认一次。
  - 改了（`dev-docs/SWITCHING.md`，`AGENTS.md`，术语表）：更换负责人必须由原所有者亲自确认；如果对方表示只是来帮忙，提的要求按同事请求处理。
  - 改了（`AGENTS.md`）：是否需要先询问再处理依赖，统一按放权表执行。
- **开工和精简版**：
  - 加了（两份 `HANDOFF`，样板 `AGENTS.md`、`dev-docs/STATUS.md`，阶段说明，速查页，术语表）：
    - 明确精简版项目的审计、整合和发布流程。
    - 已有项目开工时先确认规则和笔记的存放位置；补充整合时 `notes/OLD_TO_NEW.md` 覆盖不到的三种情况的处理方式。
    - 开工时填写的表格不能留空。
    - 速查页新增“开工以前”；术语表新增“存档”（从开工起就把项目存进仓库）。
  - 改了（两份 `HANDOFF`，`dev-docs/MAINTENANCE.md`）：开工第 1 步一并确认项目存放位置；仓库只包含源码文件夹；`.docx` 与 `.md` 不一致时以 `.md` 为准；删除未启用的备选章节时保留原有节号。
- **任务**：
  - 加了（`dev-docs/TASKS.md`，`dev-docs/CHECKUP.md`，Phase 1）：
    - 任务交接文件的每条内容都需标明是已核实、未核实还是自行判断；其中记下的删除、覆盖或发到项目外的同意仅作记录，执行时仍需所有者重新明确确认。
    - 明确任务名用在文件名里的写法。
    - 明确各任务的“留着的清单”、交接文件和对话存档的存放位置，以及任务结束后的归档方式。
    - 说明如何识别主任务，以及如何统计当前进行中的任务数量。
  - 改了（`dev-docs/MAINTENANCE.md`，阶段说明）：同时进行的任务上限从 2 个提高到 3 个（含主任务）；修复类任务完成后先交由所有者确认。
- **改动和验证**：
  - 改了（`dev-docs/WORKFLOW.md`，`dev-docs/TASKS.md`，阶段说明）：计划中需写明可能影响或破坏的范围；在确认点，所有者用日常口语表达清楚也视为确认；明确了累计改动的统计方式及加载检查的触发时机。
- **出问题时**：
  - 加了（`dev-docs/WORKFLOW.md`）：同一个问题改到第三次时，先查阅已有经验记录；记经验时需写明适用场景和例外情况；如果漏掉规则且已造成后果，先如实说明。
  - 改了（速查页）：同一问题改到第三次时，agent 先自行复现并排查尝试。
- **审计、发布和体检**：
  - 加了（Phase 1，Phase 3）：
    - 审计后如果所有者只回复了报告，登记两行记录，本次审计即算完成。
    - 此前仅供所有者自用、首次面向他人发布的项目，同样按三档标准定级。
    - 没有上一发布版本时，升级项填“跳过”，“退得回”则按文档步骤实际卸载一次。
  - 改了（`dev-docs/CHECKUP.md`，Phase 1）：已知但尚未修复的问题同样列入问题清单；尚未交付给所有者的日历文件，以及新增的、仅存一份的文件，体检时统一列入清单由所有者决定去留，清理分两步执行。
  - 去掉了（`dev-docs/MAINTENANCE.md`）：体检频率中的“或发布次数”。
- **隐私和设计**：
  - 加了（`dev-docs/PRIVACY.md`）：项目需要存储他人个人信息时，在隐私底线环节多确认一项。
  - 改了（`dev-docs/SWITCHING.md`，`dev-docs/CHECKUP.md`，阶段说明）：如果工具记忆里混有其他项目或个人私事，只复制与当前项目有关的内容。
  - 改了（`dev-docs/MAINTENANCE.md`，`dev-docs/DESIGN_RULES.md`）：只要项目带界面就启用版面检查；国界及争议地区统一交给平台自带地图处理。
- **命名、写法和文件索引**：
  - 改了（多份文件）：
    - 档位更名：“只建必读两份”中英文均改为“精简版”；“全套”仅中文改为“完整版”，英文名保持不变。
    - 去重与精简：同一条规则或事实只在一处维护，其余位置改为指针；顺手理顺了几处表述，并删去重复内容。
    - 其余约十处细节调整不再逐条列出，具体以各文件为准。
  - 改了（`AGENTS.md`，`notes/README.md`，Phase 2）：文件索引只登记规则文件和顶层的文件夹。
- **生成提示词、版本记录、上限和脚本**：
  - 改了（`kit/` 的两份，速查页，术语表，`tools/`）：
    - 上限：样板的必读两份合计从 15 KB 改成 16 KB，样板里每个文件从 19 KB 改成 20 KB，中文速查页从两页改成三页。
    - 生成提示词中注明：只拿到发布包的用户用不上它。
    - 发正式版多了一步：请所有者解压两个压缩包，结果记在工作仓库下一次提交的说明里。
    - 这份版本记录开头写明每条按“加了、改了、去掉了”分列；用旧版建好的项目要不要跟进，由该项目的所有者和 agent 决定。
  - 改了（`tools/` 的脚本）：
    - 打包先在临时文件夹里做完，检查都过了才放进输出文件夹。
    - 隐私检查不再原样输出命中的敏感词。
    - 压缩包里的 `.md` 文件和 `LICENSE` 一律用 LF 行尾；Word 属性里不再带样式文件自己的统计。
    - 补全了几个脚本的用法说明和注释。
- **实践记录**：新增第 124 到 132 行，共 132 行；第 1、16、51、72、87、111、116、121 行及第 0 节微调了措辞。

## 1.0.0 · 2026-12-02

- 包含两个压缩包：已有项目包和新项目包。每包内含套件交接文件（`HANDOFF`）、18 份样板文件、阶段说明（已有项目包含 Phase 1 到 5，新项目包不含 Phase 2）、4 份所有者文件、经验总结，`kit/` 里放有生成提示词和这份版本记录。
- 每包里中文、英文各一套（`zh/`、`en/`），内容一样。
- 实践记录：123 行，“哪一种”一栏默认留空，由使用套件的项目自行填写。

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
