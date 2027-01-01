---
name: zone-projects
description: L1 专题：子工程区，阶段夹、closeout、paper 收工、项目内落点、子工程约定。
up: My rule.md §5
owns: [Z1, Z2]
---

# 子工程区
- 管：阶段夹与课题名、阶段库管理、closeout、paper 收工落点（`accepted` / `archived` 已退役，勿重建）、项目内文件落点、子工程约定、`settings.ini` 与 codes / skills 的调用口径。
- 管理权：活阶段夹归 Aitee；收工 `paper\` 仅主人点名 closeout 时协同。细则 → `execution.md`「库管理 / 座位分层」。
- 不管：`ref\` 地图（→ `project-ref-layout.md`）；稿件硬闸（→ `manuscript-docx.md`）。

## 阶段夹与课题名

课题路径：`{lab_root}\<stage>\<project>`。

| 阶段 | 含义 |
|---|---|
| `drafting` | 选题 / 数据 / house 稿 |
| `pre-submit` | 投目标刊前打磨 |
| `reviewing` | 已投 / 在审 / 修回再投（收到审稿意见是事件，不是阶段） |

- 已有文件夹若仍用旧名 → 按 `aliases.yaml`（`kind: stage`）阅读；**不改写**、**勿重建**。**不新建** `DER` 阶段夹或根目录（`DER` 仅是 `_diseases.csv` 的家族码，不是阶段 / 工作区）。

课题夹名：`lowercase_UPPERCASE`（如 `fyh_CAC`、`xlm_LG`）。禁止 `CAC_fyh`、`lung_xlm` 这类写法。

**命名：** `<prefix>_<suffix>`——`<prefix>` = sub-PI 小写拼音首字母（如 `lxf`），`<suffix>` = 项目短码（大写或约定写法，如 `RC`/`CID`）。一人多题、一题多人都不改名；同后缀多例加 `_1`/`_2`（如 `llj_OV_1`）。中文人名只进台账（`{mem_root}\people.csv`），路径与正文不写中文名。

### 阶段库管理规则（工程库）

| 事项 | 规则 |
|---|---|
| 谁能动 | 阶段夹内的搬件/改名/删只由该项目 owner 发起，或 owner 当轮点名；QC 只报不擅动，修复须授权（`My rule.md` §2）。 |
| 进场 | 新课题先建 `ref\` 四件（`settings.ini` / `README.md` / `manuscript-revision.md` + `ref\`），`INPUT` 必须可解析；空 `INPUT` 视为未开跑。 |
| 出场 | 阶段推进靠事件（开跑 / 投稿 / 接收 / 校样），不靠目录名；`reviewing` 收工按本文件「closeout 收工」落到 `paper\`。 |
| 痕迹 | 版本推进、搬件、改名、`.bak` 处置都写 `ref\manuscript-revision.md`；台账追加，不覆盖。 |
| 判据 | 骨架 / 命名 / 数据口径 → `{doc_root}\_test\STAGE-QC-STANDARD.md`；机器门 S32–S34（`structure_check.py`）每轮 QC 必跑。 |

**`accepted` / `archived` 已退役：** 不是阶段，不进上表、不进 `study_folder_stage_aliases`，勿重建；收工落点见本文件「paper 收工落点」。关系总图 → §Z1、§Z2、§Z3。

## 工作区关系：阶段 · 分流 · harvest · 冷库

主人确认的工作区关系总图。细则清单仍见本文件「closeout 收工」「paper 收工落点」；本节约束**关系**与授权，不复写硬留字节表。

### **§Z1** 两层：活阶段 vs 分流落点

- **活阶段 = 活课题生命周期：** `drafting` / `pre-submit` / `reviewing`。路径 `{lab_root}\<stage>\<prefix_suffix>\`。
- **分流落点（非阶段）：** `_DataBase` / `{doc_root}` / `.Del` / `paper\`。`accepted` / `archived` 已退役（见本文件「paper 收工落点」；不进阶段表、不进 `study_folder_stage_aliases`）。

### closeout（物理落点；绑 reviewing 该稿流程结束）

**closeout = 收工搬盘**：精简活树后把字节落到分流落点。绑在 `reviewing` 该稿流程结束之后，从 `reviewing` 直接进 `{RAW}\<family>\<prefix_suffix>\paper\`；细节见本文件「closeout 收工」。概要：

1. 可复用语料 / 批件 / 模板 → `{doc_root}`（与 `{lib_root}` 同根；须当轮点名「放 _Library」）
2. 库侧原始件 raw / 不可复现图 / 难再算中间件 → `_DataBase\<family>\<prefix_suffix>\`（≥20 散文件先压，沿用现条）。`R*`/`P*` 包不再整夹进数据库
3. 可脚本重生图 / 热副本 / 过期草稿 → `.Del`
4. `paper\` 硬留：只留 `FinalData_*.xlsx`、`ref\settings.ini`、`ARCHIVED.md`、`ref\refer\` 的 `DOI_*.md` / `NOID_*.md` 指针 → `{RAW}\<family>\<prefix_suffix>\paper\`（四条件齐仍有效）

### **§Z2** harvest（抽取）≠ closeout（搬盘）

- **harvest：** 抽「怎么做」→ `{DEL}\harvest-park` 草稿；吸收进 MY-SKILLS 须「进skills」，写入 `{doc_root}` 活夹须「进库」或「放 _Library」。`{doc_root}\_harvest` 只留台账与标准，不当摘录投放点（extract ≠ promote；流程与纳入门禁由席位 `00_orchestrator` 的 harvest 技能承担，00 只调度/门禁/复核；指针见 `skills.md` §3）。先吸收再抽完即搬，见 `zone-docs.md` §1 / `zone-del.md` §1。
- **closeout：** 物理落点与精简；**不是** harvest 的替代步骤。
- **harvest 也不代替搬盘：** 抽完仍须按 closeout 把字节落到 `_DataBase` / `{doc_root}` / `.Del` / `paper\`。
- **harvest 剩余件 / 先判 H1–H4 / 轮次去留** → `zone-del.md` §1 / §2 与 `zone-docs.md` §1（本文件不复写判据）。
- 关系总图 / harvest 授权 → §Z1、§Z2、§Z3。harvest 技能只抽「怎么做」；closeout 是落点；勿把 closeout 写成 harvest 步骤。

## closeout 收工

**目标：** 按 closeout 精简 `reviewing\<prefix_suffix>\`，再从 `reviewing` 直接搬进 `{RAW}\<family(suffix)>\<prefix_suffix>\paper\`，并写 `ARCHIVED.md`。`accepted` / `archived` 已退役，不再经过。本条是**落点契约**（closeout）；关系与 harvest 授权 → §Z1、§Z2、§Z3。harvest ≠ closeout。

### `paper\` 硬留（只留复现结果的配置与数据）
收工并入后，`{RAW}\<family>\<prefix_suffix>\paper\` 只留：
1. 复现 SSOT：`FinalData_<slug>.xlsx`（或 `ref\README` 钉死的现用 data.xlsx）；同题有多份 `FinalData_*.xlsx` 的都留。
2. `ref\settings.ini`。
3. `ARCHIVED.md`（收工记录）。
4. `ref\refer\` 的 `DOI_*.md` / `NOID_*.md` 文献指针。

其余都不是硬留：终稿 Word（最新带号稿；已点名生成的 `Manuscript_<slug>_clean.docx` 若有）、`R*` / `P*` 包及其他非复现件，在 harvest 之后移入 `{DEL}\_by-project\<slug>\`，不删除，也不进 `paper\`。缺 `FinalData` 或 `settings.ini` 的不补造。

### R*/P* 不再整夹进数据库
课题树内名为 `R*` / `P*` 的夹（修订包、投稿包，如 R1/R2/P1/P1.1）收工时**不再整夹**进 `_DataBase`，也不进 `paper\`；harvest 之后整夹移入 `{DEL}\_by-project\<slug>\`，不删除。

### 图分流
可复现图 → `.Del\_by-project\<slug>\`；不可复现 → `_DataBase`。

### 其它
- 其它 csv/xlsx：去重合并→DB；移删先问（D-1）。
- 脚本：仅用一次的留指针；功能相近且多次使用的先作 harvest 对象，可复用提案 MY-CODES（权威 → `zone-docs.md` §1 / §3）。
- THESIS/行政（伦理·科教科·财务）与单篇 SCI 分轨。
- 四条件齐再收工进 `paper\`（含 skill_ref 或 none）；更新 `_DataBase\_index.csv`、`{mem_root}\people.csv`（见本文件「paper 收工落点」）。
- syn 口径 → `workspace-layout.md`。
- 关系总图 / harvest 授权 → §Z1、§Z2、§Z3。harvest 技能只抽「怎么做」；closeout 是落点；勿把 closeout 写成 harvest 步骤。

## paper 收工落点

`{RAW}\<family>\<prefix_suffix>\paper\` 放**已完结**项目的复现件（L1=`<family>` **家族根**短码；`<family>` 取自 `_diseases.csv` 的 `family` 列，与 `_DataBase\<family>\<prefix_suffix>\` 同桶；第二层 = 完整课题夹名）。不按年份分层。

- **L1 = 家族根：** 冷库按疾病家族/文档类型分桶，桶名 = `_diseases.csv` 的 `family` 列（留空 = 自家族，即基码本身；挂靠按同源聚合，见 `zone-database.md` §2（同源聚合））。例：`EGVB\js_CN\paper\`、`MHE_PA\ly_SCH_HE\paper\`、`OTHERS\lxj_BMP6\paper\`。
- **叶夹名后缀 = 病种基码：** `{RAW}\<family>\<prefix>_<suffix>[_<n>]\paper\`；`<suffix>` 仍是基码（去末尾 `_\d+`；`SSD_DKI`、`SCH_HE` 等语义复合整段保留），实例号只留在叶子夹名（例 `CC\fyh_CAC_1\paper\`）。
- **同桶：** `paper\` 落在 `_DataBase\<family>\<prefix_suffix>\` 叶内，与家族桶同 `<family>`；靠 `_diseases.csv` 的 `suffix`/`family` 对应，S23 校验家族桶名与叶后缀。家族桶 `_PHI` / `__zip`（学位目标落点 `__zip\thesis`；勿再新建 `_thesis`）与 `.lab` 仅存在于 `_DataBase`，不放进 `paper\`。
- **疾病短码 SSOT：** `_DataBase\_diseases.csv`（UTF-8；列 `suffix,name_en,name_zh,l1,l2,aliases,family`）。`suffix` = 基码；`family` = 家族根（留空 = 自家族）；编号形式进 `aliases`（如 `SSD_1`）。中英文全称**只**进本表（及 `_index.csv` 可抄空值）；路径规则不写长病名。
- **ethics / references** 仍用 library L1/L2（`library-taxonomy.md`）；靠 `_diseases.csv` 的 `suffix`↔`l1`/`l2` 对照，不另造路径层。

- **进场（四条全满足）：** ① 在 `reviewing` 且该稿流程结束（接收/校样完成）；② skill 已提取或已按 `skills.md` §3 提案（`harvest` 有记录，无则记 `none`）；③ rule 候选已提交（无则记 `none`）；④ `_DataBase\_index.csv` 行与 `{mem_root}\people.csv` 行已更新。
- **历史旧论文（如 `000-vip\科研\文章`）：** 先在 `reviewing` 按 `<prefix>_<suffix>` 建项目；抽取（skill/rule/_DataBase/`{doc_root}`）完成后再按上条收工进 `paper\`。不经已退役的 `accepted` / `archived`。
- **`ARCHIVED.md`（每个 `paper\` 一份）：** `archived_on`、`from_stage`、`slug`、`family`、`skill_ref`、`rule_ref`、`index_row`、`note`；缺项不进。
- **非阶段：** 不进阶段表、不进 `study_folder_stage_aliases`；新写的 `project-state.yaml` 不再写 `accepted` / `archived` 阶段。
- **与 QC 禁令消歧：** `My rule.md` §6 与 `skills.md` §6 的 skip/archived 禁令只约束**技能树/文档 QC**，**不适用**项目收工落点 `paper\`；`paper\` = 已完成，不是未处理。
- **只读默认：** `paper\` 不参与日常检索/改写；解冻 = 移回对应阶段夹 + 移除 `ARCHIVED.md`（须当轮点名）。
- **命名：** `name_zh → prefix` 进 `{mem_root}\people.csv`。
- 不预建空夹；同一 `<prefix_suffix>` 不重复。

## 文件落点
本表是交付落点权威。`ref\` 子目录 → 同仓 `project-ref-layout.md`；下表为交付总表，其后只补项目内差异。

| 产物 | 落点 |
|---|---|
| 最终交付（稿件 / 终表 / 报告） | 子工程根；无子工程且点名下载 → Downloads；否则 `{DEL}` |
| 需查看件 / 在做项目的查阅入口 | `{memo_dir}` 不放 `.lnk`；查阅入口与原件不搬家、不另存 → `execution.md` |
| 报告 / QC（HTML，中间） | 子工程 `ref\` 或阶段夹；否则 `{DEL}` |
| DOCX 稿件 / XLSX 终表 | 子工程根；稿名见 `manuscript-docx.md`「SCI 稿件文件名」 |
| 文献全文（PDF / HTML） | `{lib_root}\_references\`（路径、命名与三类保留见 `library-taxonomy.md`）；子工程 `ref\refer\` 只留 `DOI_*.md` / `NOID_*.md` 指针 |
| 期刊池 / 批件 | `{lib_root}\_journals\index.csv`；`{lib_root}\_ethics\approvals\<L1>\<L2>\`（口径 `library-taxonomy.md`） |
| 扫描参数 / 实验室参考范围 | `{lib_root}\_scanner-registry\`；`{lib_root}\_lab-ref-ranges\`（查找口径 `project-fact-lookup.md`） |

- **单档 ≤1 GiB**；预计超限直接分 900 MiB 字节卷 + `分卷说明.md`，不先造大档再拆（细则 `zone-database.md`）。
- 同一分析 `Results*.html` 与 `.xlsx` 冲突 → 以 HTML 为准并写明；清理旧稿 → §X2，长表口径按席位 `00_orchestrator` 的交付契约执行。

项目内差异：

| 种类 | 落点 |
|---|---|
| 草稿 / 旧稿 / 一次性脚本 | → §X2。值得长期保留的不放 `{DEL}`。 |
| 共享统计库 | `{code_modules}`。入口：`PYTHONPATH={CODES}` 后 `python -m modules.pipeline`。课题只指向该树，不在课题内再放 `modules\`。未获城城本人批准则不改该库；批准前须先列出详细条目。技能正文按细 ID 选型（席位 `02_data-processing`）；本仓只管代码。 |
| 02 运维（整理 / 清洗 / 同步） | `{CODES}\tools\`（`{CODES}` + `tools/<group>/`；席位夹名不镜像 `02-…`/`03-…`；例：`tools\db-library\lab-align\`）。统计引擎与建模 CLI 在 `{CODES}`。 |
| 参考包 / 锁定笔记 | 课题 `ref\`。运行键只在 `ref\settings.ini`。可选 `ref\project-state.yaml` 只记设计与稿件进度。 |
| 现行分析数字 | `<project>/<endpoint>/`；成对比较再套 `<positive_display>_vs_<negative_display>/`。稿件活数字只来自该处 MY-CODES 当次落盘的结果件：agents / MY-CODES 产生的结果默认 PDF；人工从 HTML 界面手动统计时，结果仍默认 `Results*.html`（新写 `Results{subproject}.html`）。HTML 仍为界面 / 人工跑的产物与核对底稿。旧 `{endpoint}-results.html`、`results.html` 仍可读取。与 `.xlsx` 冲突以 HTML 为准。**结果 HTML 不提升到子工程根**。agents / LLM 做子工程 / 项目统计、存在主数据时，以及 02 QC / advance，必须使用 MY-CODES：只认该题 `ref\settings.ini`、工程根目录数据，以及 `{code_modules}` 跑出的当次落盘结果件（该夹结果 PDF、`Results*.html` 及该次表图）。不得以 LLM / agents 手算、手拼，或课题内临时脚本的数字替代正式落盘。审稿（06）、核对、QC 文章、审稿回复（07），以及 02 base，可按 `{SKILLS}` 对应 base 做 LLM / agents 手算，仅用于核对与评阅；须对照正式结果，不得改正式数字，也不得作为新结果写入稿面。该库增改移见 `zone-del.md`「位置授权矩阵」。 |
| 课题 QC | 主 QC：`<project>/ref\qc.html`。外部 QC：`<project>/ref\qc-ext-*.html`（文件名不用 `qc.html`）。 |

同夹多份稿件：留与当前 HTML 相符的最新一份；其余仅当用户要求才移入 `{DEL}`。


## 控制台与 `ref\settings.ini`

- 课题侧运行配置只留 console（`{project}.html`）与 `ref\settings.ini`。
- 起始页占位符、生成脚本与冒烟步骤 → 见 `tools/README.md`。
- 算法只来自 `{code_modules}`。不留课题内 `modules\`，不留长期 `config\settings.py`。
- `MODULES_DIR` 必须指向已存在的目录。空或不是目录时，console 与 `import modules` 明确报错，不回退到默认或旧路径。
- `{project}.html` 当次可覆盖 ini；写回更新 `ref\settings.ini`。无覆盖的命令行只读 ini。
- 标签列即 ID 列；新文档与新 ini 不写 `LABEL_COL`，代码只保留兼容读取。

- 影响正式统计数字的随机过程（划分训练/测试、LASSO，及其他需种子的模块）必须固定种子，以便同一份 `ref\settings.ini` + 工程根数据 + `{code_modules}` 可复现。
- 实验室默认 `SEED = 66666`。该值须写入该题 `ref\settings.ini` 的 `[repro]` 段；不得只靠 MY-CODES 模块缺省。
- 已有正式落盘结果、稿件数字或投稿记录的课题，不得改 `SEED`（改种子即改结果）。ini 里若已是别的值，保持原值，不改写成 66666。改种子须城城当轮点名批准，随后正式重跑并按版本抬升规则处理。
- 新课题与尚未落盘正式结果的课题用 66666。不得按题另起种子，也不得用时间戳或未记录的随机种子。
- 本条不回填既有 ini。旧题若缺该键，模块缺省已是 66666；该题再跑前先把 `SEED = 66666` 写入 ini（写入缺省不算改种子）。

## 子工程约定

- 写入 `{doc_root}\` 须用户点名「进库」或「放 _Library」。
- 最终 / 中间 / 临时落点与备忘录查阅入口 → 本文件「文件落点」；旧版稿与中间件 → §X2。
- 可复用脚本 → 统计引擎与建模 CLI 在 `{CODES}`（`modules/` + `modules/validation/`），运维/加工脚本在 `{CODES}\tools\<group>\`（壳与索引在 `{DEL}`；例：`tools\db-library\lab-align\`）。长期规则/语料 → `{doc_root}` 相应层。
- 根不留临时/草稿/一次性中间件（例外：现行在改稿 / 现行 `Vn`）。旧版稿与中间件落点 → §X2。`{code_modules}` 增改移见 `zone-del.md`「位置授权矩阵」。
- 数据课题根可留：`rawdata`、`derivatives`、`atlases`、索引/manifest、`ref`。`{doc_root}` 仅当点名「放 _Library」。默认从 `derivatives` 拷出要用的结果，原件留在原处。最终交付与不建 `0result\` → 本文件「文件落点」。禁止再建 `0script\`（→ 总图退役禁建表）。
- 同键终表合并为一张（一段说明，值列加前缀）。把原件移出子工程根须先同意。
- 移脚本或文档前先搜 `import` / `addpath` / `settings.ini` / README。仍有未改引用则不移。移完后改路径与 `{doc_root}` 示例再测。
- **改名 / 搬迁后的旧路径门**（与 `QC.md` R11 同方向，范围扩到项目数据件）：先扫描影响面，再定「改引用 / 留史证 / 回滚」，不允许先改目录、引用以后再说。数据件（csv / tsv / ini / py 等）当批改值，改前备份；活文档改指向，不留旧值；史证（交接单 / MOVED 台账 / changelog）可留旧值，但同句必须带标记词（`史证` / `旧布局` / `MOVED` / `已退役`）。通过标准：命中清单里只剩带标记词的史证行。
- 课题索引用 `.xlsx`，说明用 `.md`。不用 `*.tsv` 当课题索引。
- 02 整理 / 清洗 / 同步 / 抽取 → 席位 `02_data-processing`（按 registry 细 ID 选型：`clean-data` 与统计 / 图页）。表先于统计、`exc`、假分类、控制台键位与界面不在本文件展开。
- 子工程根目录标准主数据（源层 / 入口层 / 分析单位 / 标签层 / 配置层；单元格内容用英文）→ 细 ID `clean-data`。
- **`ref\` 子目录** → 同仓 `project-ref-layout.md`；技能正文按席位 `00_orchestrator` 读取。

- **工程入口不用 `.bat`**：课题工程根不建、不复制入口 `.bat`；已有的移 `{DEL}` 并留台账。同步入口 `{lab_root}\syn.bat` 不在此列。

## 交付落点细则
- 子工程没有 `0result\`：最终交付 → 子工程根；中间 → `ref\` 地图（`project-ref-layout.md`）。
- 子工程内临时 / 中间 / 旧版稿，以及无子工程的一次性件，落点 → §X2。
- 把原件放入 Downloads 仍须当轮点名。
- 交付表（最终交付 / 需查看件 / 报告 QC / DOCX 与 XLSX / 文献全文 / 期刊池与批件 / 扫描参数与实验室范围）→ 本节「文件落点」；`ref\` 地图 → `project-ref-layout.md`。
- 稿件硬闸：未当轮点名禁改稿件版式；不主动生成任何文档 clean 版（仅点名，§M5）；助手改稿、手改后禁止重标、回滚、无稿不造空件 → §M1–§M6（`manuscript-docx.md`）。
- 备忘录夹与备忘录正文 → `execution.md`。
- 单档体量上限、分卷说明与同一分析 `Results*.html` / `.xlsx` 冲突口径 → 本节「文件落点」。
