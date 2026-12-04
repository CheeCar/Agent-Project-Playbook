# CHANGELOG.md · 版本记录

这份文件记录套件每个版本的改动。每发一个新版本，都在最上面补一条，写明版本号、日期、具体变动，以及实践记录改了哪几行。变动按“加了、改了、去掉了”分开列，方便和上一版对照。用旧版建好的项目要不要跟进，由项目所有者和 agent 看完记录后决定。

什么时候读：发新版本时，或者想确认手上这套文件是哪一版时。

**1.1.1** · 2026-12-04

调整了一些文案细节。

**1.1.0** · 2026-12-04

- **所有者的文件和常驻指令**：
  - 加了（`owner/CARRY_OVER.md`，所有者档案）：带去新项目的清单（新的一页，`owner/` 从四份变成五份）。所有者要开新项目时，请现在这个项目的 agent 照它写一份；新项目开工第 1 步先问有没有，带来的只当资料用。
  - 加了（常驻指令，所有者档案，`STANDING_INSTRUCTIONS.md`，`dev-docs/MAINTENANCE.md`，Phase 2）：常驻指令第 3 条在更多情况下先重读；新的第 6 条照所有者档案填，建精简版的也贴；所有者档案多“看稿和发出去以前”“称呼”两行；工具没有常驻指令的位置的，`STANDING_INSTRUCTIONS.md` 当正本，工具能力表多一问；整合时照样板的全文写常驻指令。已经贴过常驻指令的项目要重贴才生效。
- **先问所有者**：
  - 加了（`AGENTS.md`）：给所有者看过的东西，要拿掉、推后或者换掉，先问所有者；全改、大改对以后更好的，不因为费事就跳过，写清好处和代价，先问所有者。
  - 加了（`dev-docs/WORKFLOW.md`，速查页）：“全部照建议”里有删除、覆盖、发到项目外面的，先单独提醒，所有者再确认一次。
  - 改了（`dev-docs/SWITCHING.md`，`AGENTS.md`，术语表）：换负责人要原来的所有者说了才换，说是只来帮忙的人的话当同事的请求。
  - 改了（`AGENTS.md`）：依赖要不要先问，照放权表。
- **开工和精简版**：
  - 加了（两份 `HANDOFF`，样板 `AGENTS.md`、`dev-docs/STATUS.md`，阶段说明，速查页，术语表）：只建精简版的项目，审计、整合、发布各怎么走；已有项目开工先问规则和笔记放哪，整合时 `notes/OLD_TO_NEW.md` 接不住的三种怎么办；开工要填的表不留空格子；速查页加“开工以前”；术语表加“存档”（开工起就把项目存进仓库）。
  - 改了（两份 `HANDOFF`，`dev-docs/MAINTENANCE.md`）：开工第 1 步一起问项目放在哪，仓库只包源码文件夹，`.docx` 以 `.md` 为准；拿掉不开的备选节时，节号不动。
- **任务**：
  - 加了（`dev-docs/TASKS.md`，`dev-docs/CHECKUP.md`，Phase 1）：任务的交接文件每一条标明核过、没核还是自己的判断，里面记着的删除、覆盖、发到项目外面的同意只是记录，照样要所有者这一次明说；任务名在文件名里的写法；任务的留着的清单、交接文件和对话存档放在哪，做完怎么归档；怎么认主任务，怎么数开着的任务。
  - 改了（`dev-docs/MAINTENANCE.md`，阶段说明）：同时最多开的任务从 2 个改成 3 个，主任务也算；修的任务做完先给所有者确认。
- **改动和验证**：
  - 改了（`dev-docs/WORKFLOW.md`，`dev-docs/TASKS.md`，阶段说明）：计划里写可能碰坏什么；确认点上，所有者用平常的话说清楚了也算；攒着的改动怎么数、加载检查什么时候做，写清楚了。
- **出问题时**：
  - 加了（`dev-docs/WORKFLOW.md`）：同一个问题改到第三次，先查记过的经验，记经验时写明什么时候该想起、什么时候不该用；漏了规矩、已经造成后果的，先照实说。
  - 改了（速查页）：一个问题改到第三次，agent 先重现、先试。
- **审计、发布和体检**：
  - 加了（Phase 1，Phase 3）：审计以后所有者只回了报告的，登记两行，这一次审计就算做完；以前只给所有者自己用过、第一次给别人用的，也照三档定；没有上一个发出去的版本的，升级那一条写“跳过”，“退得回”照写的步骤真的卸一次。
  - 改了（`dev-docs/CHECKUP.md`，Phase 1）：早就知道、还没修的问题也进问题清单；还没给所有者的日历文件、新加的、只存了一份的东西，体检列进清单由所有者定，清除分两步。
  - 去掉了（`dev-docs/MAINTENANCE.md`）：多久体检一次里的“或发布次数”。
- **隐私和设计**：
  - 加了（`dev-docs/PRIVACY.md`）：要存别人个人信息的，隐私底线多问一句。
  - 改了（`dev-docs/SWITCHING.md`，`dev-docs/CHECKUP.md`，阶段说明）：工具的记忆里还有别的项目或者私事的，只抄和这个项目有关的。
  - 改了（`dev-docs/MAINTENANCE.md`，`dev-docs/DESIGN_RULES.md`）：版面检查有界面就开；国界和有争议的地方交给平台自带的地图。
- **命名、写法和文件索引**：
  - 改了（好几份）：“只建必读两份”这一档改名叫“精简版”，中英文都改了；“全套”这一档改名叫“完整版”，只改中文，英文名照旧；同一条规矩、同一个事实只写在一处，别处换成指针；几处说得更清楚，删掉了说了两遍的句子。还有十来处小的加和改没有逐条写，细节以各文件为准。
  - 改了（`AGENTS.md`，`notes/README.md`，Phase 2）：文件索引只登记规则文件和顶层的文件夹。
- **生成提示词、版本记录、上限和脚本**：
  - 改了（`kit/` 的两份，速查页，术语表，`tools/`）：上限：样板的必读两份合计从 15 KB 改成 16 KB，样板里每个文件从 19 KB 改成 20 KB，中文速查页从两页改成三页。生成提示词写明只拿到这一包的人用不上它；发正式版多了一步：请所有者解开两个压缩包，结果记在工作仓库下一次提交的说明里。这份版本记录的开头写明每一条分“加了、改了、去掉了”写，已经照旧版建好的项目要不要照着改，由那个项目的所有者和 agent 定。
  - 改了（`tools/` 的脚本）：打包先在临时文件夹里做完，检查都过了才放进输出文件夹；隐私检查不再照原样打出查到的字；压缩包里的 `.md` 文件和 `LICENSE` 一律用 LF 行尾，Word 属性里不再带样式文件自己的统计；几个脚本的用法和说明写清楚了。
- **实践记录**：加了第 124 到 132 行，一共 132 行；第 1、16、51、72、87、111、116、121 行和第 0 节改了字。

**1.0.0** · 2026-12-02

- 两包：已有项目的包和新项目的包。每包有套件的交接文件（`HANDOFF`）、样板十八份、阶段说明（已有项目的包 Phase 1 到 5，新项目的包没有 Phase 2）、所有者的四份、经验总结，`kit/` 里有生成提示词和这份版本记录。
- 每包里中文、英文各一套（`zh/`、`en/`），内容一样。
- 实践记录：123 行，“哪一种”那一栏空着，由用套件的项目自己填。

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
