---
name: db-library-layout
description: L1 专题：家族桶（`_PHI` / `__zip`）、家族库与子库 1+N、散表归并、台账落点。
up: zone-database.md
---

# 家族桶与家族库（落点 · 1+N · 台账）
- 落点总则与 `{RAW}` 分支见 `zone-database.md`；本页承接家族桶、家族库 / 子库、散表归并与台账，沿用既有编号 §4 / §5 / §8。

## 4 家族桶落点（`_PHI` / `__zip`）

- **一句话（目标态，已落地）**：课题家族进 `{RAW}\Family\<family>\`。一个家族 = 身份桶 `_PHI\` + 原始件池 `__zip\` + 每个子工程叶内一个子库 `<slug>db`。全局词典唯一落点 `{RAW}\Family\dict.db`。学位原件目标落点 `__zip\thesis\<slug>\`；勿再新建 `_thesis`。`_PHI` 只放身份。非家族目录（`_grants` / `_lab` / `_med` / `_reviews` / `_teach` 等）留 `_DataBase` 根，不进 `Family\`；**家族目录下不再新建 `_work`**。建库工具临时件与批次工作落 `{RAW}\_lab\db-runtime`（`_lab` 其余子夹仍是归档；`db-runtime` 是工具活根例外）；
  一次性 park 件仍可落 `{DEL}` 工作层（见 `zone-del.md` §N1），但不得把 `{DEL}` 写成代码或技能的默认活路径。
- **现行盘面**：31 个家族夹已在 `{RAW}\Family\<family>\`；68 个活叶。无活叶 5 个：`GDM`、`LAA`、`SFRP4`、`STD`、`VEGF`（`LAA` 有 `__zip` 叶档但无兄妹叶夹）。有叶无 `__zip`：`MM`。仅 `_PHI`、无叶无 `__zip`：`GDM`、`SFRP4`、`STD`、`VEGF`。`dict.db` 在 `{RAW}\Family\dict.db`（20,753 行）。`目录说明.md` 共 157 份（家族根 31、`_PHI` 31、`__zip` 27、叶 68）；`__zip` 说明默认只在桶根。旧家族树已整体退役，不再作活路径。论文实体改挂 `__zip\thesis` 仍待另点名。
- **`<family>\_PHI\`（唯一 PHI 落点）**：放家族库 `<family>db`（有 PHI 家族：`meta` / `id` / `id_number` / `ref_project` 及既有 `ref_*`；**不留 `dict` 表**，格式真源改读全局 `{RAW}\Family\dict.db`）、冻结旧库 `<family>db_6t`、`目录说明.md`、可重建预览页；**不存业务表**。整桶不得外发、不得进任何仓、不得压包外送；外发只走子库（D28 零 PHI 通过后）。现行 D23 / S25 仍按旧五表（含家族 `dict`）做机器校验，待另批改 MY-CODES。
- **`<family>\__zip\`（原始件池）**：按子工程分夹 `<family>\__zip\<leaf>\`，放该叶原始件压缩档与随档清单 `<名>.files.txt`；随档非表格件（原始图 / 扫描记录 / 说明）同夹一层平铺，不建 `raw\` / `cohort\` 子夹。档内表格解出按「散表归并」入库，原档留本桶；桶根须自带 `目录说明.md`。
- **伦理材料不进 `_DataBase`**：申请包 / 方案 / 知情同意 / 批件按「伦理材料留存」归 `{lib_root}\ethics\`；`_DataBase` 侧不设伦理桶：原件整夹退役进 `{DEL}`（带 sha256 台账），写作模式入库 `{lib_root}\ethics\`。
- **勿再新建 `_thesis`**：学位论文 / 博士后 / 汇报稿原件目标落点 `<family>\__zip\thesis\<slug>\`；实体改挂待另点名。
- **越界即 P1**：库文件出现在 `__zip`（含 `thesis` 支）或叶根散落归档；PHI 出现在 `_PHI` 以外的落点；`_PHI` 里的家族库出现 `clin` / `qc` / `_modules_<mod>` 业务表。新建 `_thesis` 亦为越界。
- **写侧只认本节桶名**：不设兼容分支、不按别名兜底。旧桶名与旧表前缀出现在盘面或库内即 **P1 QC 发现**，按清理对象处理；`aliases.yaml` 的映射只用于识别与清理，不是读侧开关。
- **迁移先试点一个家族**：首批 `ACN`（压缩档与非归档件同时在册、`src` 表路径耦合最多）。单家族搬完 → 重写库内字面路径 → 复算 `src.sha256` → `gates.py <family> --cutover` 与 `align_check.py` 全 PASS → 台账登记（`family` / 桶 / 完成日 / 门禁结果 / 回滚点）→ 再按家族铺开；试点未过不批量搬。
- **库内路径随桶改名同批改**：`src.rel_path`（`blob:<family>/<桶>/…`）、`meta.source_db`、`meta.excluded_columns.source_sheet` 存的是字面路径，改名后须同批重写并复算 `src.sha256`；只搬目录不改这些值 = 悬挂引用（P0）。

## 5 家族库 `_PHI\\` 与子工程库（1+N）

- **位置（1+N，目标态）**：家族库 `{RAW}\Family\<family>\_PHI\<family>db`；子工程库 `{RAW}\Family\<family>\<slug>\<slug>db`（**扁平**，不建 `<slug>\_PHI\` 或 `<family>\_PHI\<short_code>\` 子夹）。层深见 `db-build-contract.md` 契 10。根级 `_DataBase` 与 `Family\` 下不设散落库桶。已迁入 `Family\`（见上条「现行盘面」）。
- **目录内容**：`_PHI` 内放家族库 `<family>db`、并存期冻结旧库 `<family>db_6t`、`目录说明.md`，以及常驻、可重建的预览页；子工程叶内现行五件套为 `<slug>db`、`<slug>.xlsx`（现行工作簿）、`<slug>-库预览.html`（可重建预览）、`map.csv`、`目录说明.md`。两处都不建 `raw\\` / `originals\\` / 日期子夹。预览页由库重生成，不是第二份库，也不得代替库文件；改库后必须重生成，否则页面数字是旧账。预览若含本地文件名或姓名，只留本机并标明禁止外发；不因页面做了脱敏开关就认为库已脱敏。
- **构建收尾与边车**：缺 `目录说明.md` = 构建未完成，不是可选项；build 脚本收尾按模板写骨架（家族库写管什么 / 身份与登记表且不留 dict，无 PHI 家族写 `meta` / `ref_project` 且不留 dict / PHI 只在此处；子库写零 PHI / 时点口径 / 可选模态）。SQLite 边车 `<库>db-wal` 与 `-shm` 同在 = 库正被打开 / 未 checkpoint（构建中，放行）；只有 `-wal` 无 `-shm`、跨一次构建仍在 = 上次写坏残留，记 **P1**（S25/S26）。
- **1+N：一库一工程**：每家族恰一个家族库 `<family>db`；每个子工程恰一个子库 `<slug>db`。短码 = 子工程 slug，靠 `ref_project` 与子库 `src` 区分，只表示项目归属，不是个体主索引；家族拆分时整树随 `<family>` 走。
- **可独立处理**：家族库与子库可分别备份 / VACUUM；子库在 D28「零 PHI」通过后可单独外发，家族库含 PHI 一律不得外发。
- **跨库唯一引用（有 PHI 家族）**：只靠 `family_uid`（已发号形如 `ACN-000137`；本机此后新发形如 `AITOR_ACN-000137`，见 D24）。SQLite 无跨库外键，父子一致性由 `verify_db` 的 ATTACH 检查（D27/D34）承担。
- **现役骨架（5t，有 PHI 家族，目标态）**：家族库实表 `meta` / `id` / `id_number` / `ref_project`（及既有 `ref_study` / `ref_batch` 若已建）；**不留 `dict` 表**，格式真源改读 `{RAW}\Family\dict.db`。子库实表 `meta` / `src` / `person` / `clin` / `_modules_<mod>`（有模态数据则 ≥1 张）/ `qc`（六类）不变。`id` / `id_number` 是库侧唯一 PHI 落点（项目 `phi` 工作单见 §P1）；`person` 是**无 PHI 占位表**（`family_uid` / `subject_label` / `id_status`），不存姓名 / 身份证 / 电话 / 地址。
- **机器门仍待另批**：现行 D23 / S25 仍按旧五表（含家族 `dict`）校验，本批不改 `gates.py` / `structure_check`。
- **家族库表口径**：`id` 存姓名 / 电话 / 身份证 / 地址 / `family_uid`（`^[A-Z0-9_]+-\d{6}$`）；各类号走 `id_number(kind, value)`（住院号 / 门诊号 / 影像号 / 病理号 / 样本号）；变量词典改挂全局 `{RAW}\Family\dict.db`（`role='phi'` 只许 `scope='family'`，细则 `db-build-contract.md`）；`ref_project` 登记子库清单与 `db_rel_path` / `built_at` / `sha256`。
- **无 PHI 家族用家族编码：** 家族库无 PHI 不建 `id` / `id_number` 身份表，家族库只留 `meta` / `ref_project`（不留 `dict`）；家族级登记改用家族编码（family code）+ `ref_project` 映射，子库在 `meta.family_code` 记所属家族编码，跨库引用用家族编码而非 `family_uid`；PHI 永不下沉子库。`id` / `id_number` / `family_uid` 及依赖它们的 D24 / D27 / D54 / D63 / D75 只约束有 PHI 家族。
- **汇编族（`OTHERS`）保留家族库、PHI 按子工程放置：** `OTHERS` 跨项目汇编，按有 PHI 家族对待：`_PHI\OTHERSdb` 保留 `id` / `id_number`，是 PHI 唯一落点，身份表不拆进子库；但身份不合并到家族级——每个 uid 恰属一个子工程（归属由子库 `person.family_uid` 唯一决定），不做跨子工程去重 / crosswalk / 统一主索引。家族库 `meta` 记 `family_code='OTHERS'`、`phi_layout='by_project'` 与子工程清单；子库在 `meta.family_code='OTHERS'` 记归属并保持零 PHI。「子库自带身份表、家族库退役」的判据（D86）不适用，与「PHI 永不下沉子库」冲突。
- **`ref_project` 四个计数**：`person_count`（person 行数，含占位）/ `clin_person_n`（有 ≥1 条 clin 行的人数 = **队列人数口径**）/ `longitudinal_n`（有 ≥2 个不同 `period_month` 的人数）/ `multi_record_n`（有 >1 条 clin 行的人数）。四列由门禁实时重算比对，任一不等即 **P0**（D35）；**对外只报 `clin_person_n`**。
- **家族级人数不报**：`id` 行数 ≠ 患者数，`person_count` 也不是队列人数。跨子库未解析时只报项目级 `clin_person_n`；`id` 行数只允许作「身份行数」出现在方法学附注（D36）。试点实测：LC 家族库 `id` 3,050 行，四个项目 `clin_person_n` 合计 2,234 人；非姓名证据判同一人为 0，故不提供家族级合计。
- **冻结旧库（core-6t）**：旧七表 `meta` / `project` / `src` / `item` / `val` / `person` / `person_key` 与兼容视图 `doc` / `sheet` / `sheet_dup` / `entity` / `fact` 只在 `<family>db_6t` 内保留，**只读**，供迁移对账；不得在旧库继续建表 / 改数，也不再按此骨架新建库。旧库 `meta.source_db` + `sha256` 须指向原始旧库并校验（D33）。
- **命名**：库文件 `<family>db` / `<slug>db`（均无扩展名；实例 `MHE_ANdb`、`lxj_ACNdb`）；冻结旧库 `<family>db_6t`（同目录、无扩展名、只读）。`_PHI` 与子工程叶内放「库文件 + `目录说明.md` + 可重建预览页」；说明须含口径 / 表结构 / 查询示例 / 重建步骤 / 限制 / `source_db` 对应关系（旧库名 + sha256）。
- **只收表格（去重合并结果）**：xlsx / xls / csv 等可解析的原始行列数据入库；入库即按「散表归并」去重合并（文件 sha → 整表 → 行级），同格式多份并入对应子库（`src.rel_path` + `src.sha256` 区分）；非原始数据不入库，口径 → 见 `db-schema.md`。库不是散表仓，不存原件、不存合并中间簿。**压缩档内的表格同样入库**：解出到 staging 后按同一条去重合并，档本身仍归 `__zip`。
- **压缩档本身不进 db、不留叶**：`*.tar.zst`、`7z`、`zip`、`gz`、`rar` 等归档一律进 `<family>\__zip\`（归位见「`__zip` 原始件池」）；**档内表格文件须解出、按「散表归并」入库**，档内非表格件（原始图 / 记录 / 文档）不入库；解包树校验后移 `{DEL}`，readme / 移动台账记「档→表」映射。
- **叶内现行五件套**：原表入库并校验后，叶内留 `<slug>db`、`<slug>.xlsx`、`<slug>-库预览.html`、`map.csv`、`目录说明.md`（写入库日 / 项目 slug / 原件去向 / 未入库例外 / `source_db`+sha256）；不得留散表或压缩档。未入库件（PHI 花名册、模板、解析失败件）留叶并在 readme 写明原因，不得另存副本；**PHI 花名册只作迁移证据，不得并入子库**（迁移后按 D28 复核）。
- **原件留痕**：建库并校验通过后，原件移 `{RAW}\_lab\db-runtime\<batch>\originals\<code>\<family>\<leaf>\`，写 `*-MOVED-YYYYMMDD.tsv`（相对路径 / 字节 / sha256）；原件不回流。
- **门禁**：`_PHI` 是 `_` 前缀桶，不参与 S23 桶/叶后缀校验。`structure_check.py` **S25** 校验家族库/子库落点与库文件（`<family>db` / `<slug>db` / 冻结 `<family>db_6t`、库头 SQLite、按 `meta.kind` + `schema_version` 分派 5t 家族表 / 子库六类表、根级 `_DataBase` 下不得出现库桶（目标态不留 `dict`，机器门待另批））；**S26** 允许叶内 `<slug>db`；**S27** 确认 `__zip` 不收库文件。`verify_db.py` 先按 `schema_version` 分派：旧 core-6t 仍跑 D1–D22，5t 跑 D23–D45（含跨库 ATTACH）。建库 / 迁移前后仍须全门 PASS。
- 细则（去重层级、5t/6t schema、`family_uid` 分配、QA 清单、重建命令、旧库对账）→ skill `db-library`。

### PII 边界
- 姓名 / 电话 / 身份证 / 地址在库侧的唯一合法落点是本机家族库 `_PHI\<family>db` 的 `id` 表；身份证与地址一并落该表也允许，但只限本机。项目侧例外见下条 `phi` 工作单。
- PHI 不进任何仓（`{RULES}` / `{SKILLS}` / `{CODES}` / 子工程库）、不进回执、不进聊天与备忘录；子工程库 `<slug>db` 恒为零 PHI。
- **项目 `phi` 工作单（§P1 例外）**：`phi` 小写固定名；含同一 `Patient_ID` 键 + `uid`（fuid/伪匿名）+ Name/Name_Suffix/BirthDate/StudyDate/Phone/ID_Card/Address + 身份号（门诊/住院/病理/影像/样本/体检/MRN）。只留本机，不进仓、回执、聊天、备忘录；住院号/门诊号不因本条例外搬入；已有工程不增表搬列，除非当轮点名；含 `phi` 的整本快照同只留本机。
- **金山医院 10 位号**：`1200`/`09` 开头 10位号为门诊/全院号，非身份证号，不派生年龄性别
- **`phi` 固定非统计**：不写 `settings.ini`、console / 预览不读、不导出、不列为可选工作单；`_PHI` 家族库仍是库侧身份落点。P1 不放宽：姓名 / 证件 / 电话 / 地址不进 `cln` / `rad` / `qc` / `icc` 任何分析工作单或子库。
- **`Patient_ID` 与 `StudyDate`**：仅当 `phi` 存在且 fuid 与 phi 的 id 匹配时用 fuid 作 `Patient_ID`，否则用项目伪匿名 `P001…`；`Patient_ID` 不得为姓名，不写 `Pateint_ID`。`StudyDate` 只留 `phi`，`cln` 用派生区间 / 时长。
- **入口层工作单**：题目主数据 / 分析入口工作簿的工作单名固定小写七张：`cln`/`rad`/`qc`/`icc`/`meta`/`phi`/`changelog`；不增任意工作单，crosswalk/合并记录/台账/子集清单进 `ref\`；新项目用七张，历史项目不批量迁移，除非当轮点名。
- **`meta` 工作单**：每题数据说明，替代旧题目级 `dict` 工作单；`dict` 只指全局 `{RAW}\Family\dict.db`，不是工作单。v1 布局为一张长表：`scope | name | value | cluster | full_name | dtype | unit_si | unit_old | conversion_factor | conversion_offset | conversion_source | enum_values | decimals | plausible_low | plausible_high | role | outcome_candidate | derivation | reader | source | note`。
- **`meta` 行口径**：`scope=workbook`：`name` 工作簿键、`value` 值；`scope=column`：`name` 标准列名、其余字段；表头同时含 `scope`/`name`/`outcome_candidate` 即 v1 meta，无 v1 meta 的旧簿忽略、不判失败。
- **`meta` / `changelog` 定位**：`meta` 仅描述，`OUTCOME_COLS` 仍是运行时真源；所选结局须全被 `meta` 标 `outcome_candidate`，闸 / 一致性检查须核；`meta` / `changelog` 不作统计入口，不写进 `settings.ini` 数据表键；全称 / 单位 / 小数位 / 换算以全局 `dict` 为权威，`meta` 记项目应用。
- **`meta` 工作簿级键与 `changelog`**：工作簿级 release_date/clin_asof/imaging_asof/qc_asof/period_unit/standard_version/unit_system/id_policy；`changelog` 收 release_date/sheets_changed/n/reason/snapshot，现行 as-of 日期写在 `meta`。
- 有 PHI 家族的跨库引用一律用 `family_uid`，不以姓名为键；SQLite 无跨库外键，父子一致性由 `verify_db` 的 ATTACH 检查承担。
- 无 PHI 家族不建 `id` / `id_number`，家族级登记改用家族编码，子库在 `meta.family_code` 记所属家族；PHI 永不下沉子库。
- DICOM 来源的 PHI、伪匿名标识与冲突判级 → `db-schema.md` §P2、§P3；字段清单见本文件 §5，D 码见 `db-gates.md`/`db-gates-data.md`。

### 散表归并与表格入库

- **触发**：家族根 / 叶根散落表格（同项目多份、`(n)` 版本、一簿多 sheet）需要「去重 → 对齐 → 合并成一个 Excel」或「入 `_PHI`」时。
- **项目粒度 = 叶 slug**；合并产物 `<项目名>_merged_YYYYMMDD.xlsx` **不落**叶根 / 家族根：同格式多份直接入库对应子库 `<slug>\\<slug>db`（家族级身份映射另登记家族库 `id` / `id_number`），确需中间簿只暂存 `{DEL}\\_by-function\\<batch>\\`；`__zip\\` 内不动。
- **去重三层**：① 文件级 sha256；② 整表级（表头 + 行哈希集合全等 = 重复；真子集 = subset，只记边、不存第二份字节）；③ 行级 / 实体级（自然键整行全等才去重；跨项目映射只人工建）。
- **对齐**：列名词典 + 表头驱动解析；**不按 mtime 判新旧**（迁移会刷新 mtime，本轮 239/258 张挤在 13 个分钟桶）；版本簇（`(n)` / `copy`）只作线索，须开表核对。
- **去重合并**：行名或行键一致时按列合并去重，以较新数据为准，旧表独有列回填，不得编造数值或列名。列名一致时按行合并去重，以较新数据为准，旧表独有行保留。较新指同一版本链中较后的来源（版本标记、`(n)`、`copy`、新旧线索）；mtime 判定 → 见上「对齐」。
- **合并冲突**：若较后的表明显更小、覆盖会缩小队列，则保留更完整的表，较小者只记 subset，不得覆盖。新旧无法判定时，重叠行保留非空单元格最多的一行，并列时取原行序更前的；被丢行只回填空位。表头缺失、双层或把数据行误当表头时，须先修好再合并。
- **留痕**：原件移 `{RAW}\_lab\db-runtime\<batch>\originals\<code>\<family>\<leaf>\`，写 `*-MOVED-YYYYMMDD.tsv`（件数 / 字节 / sha256 100% 核验）；结果与限制写叶 / 家族 `目录说明.md` 追加段 + `_index.csv` note；批次报告 `<batch>-REPORT.md`。
- **闸**：改动前后 `structure_check.py` 全门 PASS；手工删除 / 清除须主人确认后写 `REVOKED-YYYYMMDD.tsv`，不得静默。
- 策展后每叶只留一份现行源文件，内含长表与宽表（同一张表最多 5 个工作单 = 分片上限；工作单名 = 子库表名 `person` / `clin` / `_modules_<mod>` / `<mod>_value` / `qc`）；子库内 `clin` 一张 + `_modules_<mod>` 按模态/特征域各一张（逐张登记 `dict`）+ `qc` 一张，口径见 `db-schema.md`。
- 细则（三类型判定、表头驱动解析、坑位清单、合并簿 sheet 约定）→ skill `db-library`。

## 8 台账落点（契约与回填）

建库产生的契约与台账，一律不进库内表。路径按目标态书写；建库过程中的临时台账落 `{RAW}\_lab\db-runtime\<batch>\`，不留在家族目录。**库根与家族目录下不得新建 `_work`**：台账开工落批次目录，收口时 `map.csv` 随库进叶（叶内现行五件套：`<slug>db`、`<slug>.xlsx`、`<slug>-库预览.html`、`map.csv`、`目录说明.md`）。

| 台账 | 落点 | 谁写 | 谁读 |
|---|---|---|---|
| `map.csv` | 开工 `{RAW}\_lab\db-runtime\db5t\_work\<slug>\map.csv`；收口后随库到 `<family>\<slug>\map.csv` | 建库人 | `fill` / D95 |
| `qc_codes.tsv` | `{RAW}\_lab\db-runtime\db5t\_work\<family>\qc_codes.tsv` | 建库人 | D94 |
| `REVIEW-QUEUE.csv` | `{RAW}\_lab\db-runtime\db5t\_work\<family>\REVIEW-QUEUE.csv` | 停列时自动追加 | 用户 / D94 |
| `dict.db` | `{RAW}\Family\dict.db`（全局唯一） | 建库人 | 所有门禁与脚本 |
| `schema.sql` | `{CODES}\tools\db-library\db5t\schema.sql`（由 `schema-v1.md` 反编译，随代码仓提交） | `mkschema.py` | `newdb.py` |

规则：中文映射、枚举对照只许出现在 `map.csv` 与 `qc_codes.tsv`，不得写进 `dict` / `qc`；单位分三层：`map.csv` 记源→目标映射，`meta` 记每题换算审计（unit_old / factor / offset / source），全局 `dict` 记规范 SI（unit_si / unit_old / conversion / conversion_source）。CJK 例外仅 extract 相关表，见 `db-adjudication.md`。（`db-build-contract.md` 律 1）
`qc_codes.tsv` 已落盘 `{CODES}\tools\db-library\db5t\qc_codes.tsv`（189 码），退役库 190 个历史码的去向记同目录 `qc_codes_retired.tsv`（`superseded_by` / `retired`）；新增码先登记再写库 → `db-adjudication.md` §1.3。
