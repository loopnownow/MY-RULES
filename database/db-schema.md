---
name: db-schema
description: L1 子页：家族库 / 子库表结构（clin / _modules_* / qc）、DICOM 映射（P2、P3）；身份表与病理段见 db-schema-identity.md。
up: My rule.md §5
owns: [P2, P3]
---

# 库表结构与 DICOM 映射
- 管：项目业务表（`clin` / `_modules_<mod>` / `qc`）、DICOM 来源的 PHI 映射（§P2）、伪匿名标识（§P3）。
- 不管：身份表与病理段（`id` v2 / `clin` v2 / 病理段 / D87–D92 → `db-schema-identity.md`）；PII 总闸（→ `My rule.md` §P1）；门禁码表拆两册；`db-gates.md` 记 D1–D75；`db-gates-data.md` 记 D87+；入表前清洗（→ `db-adjudication.md`）；家族桶与 `_PHI` 落点（→ `db-library-layout.md`）。

### 项目业务表（`clin` + `_modules_<mod>` + `qc`；不再按长/宽各一限表）

- **范围**：约束的是每个**子工程库**的业务表，不是家族库骨架。家族库只存身份、号与子库登记（`id` / `id_number` / `ref_project` 及既有 `ref_*`），不存项目业务表；不留 `dict` 表，格式真源为 `{RAW}\Family\dict.db`（`db-build-contract.md`）。子库业务表 = `clin` 一张 + `_modules_<mod>` N 张（每模态/特征域一张，须在全局 `dict` 登记）+ `qc` 一张；`person` 是占位表，不是业务表。「每项目至多长表与宽表各一」不再适用。
- **现行源文件**：每个叶只保留一份现行源文件，且须是一份工作簿，不得长表、宽表各放一个文件。该文件内为长表与宽表；无内容的一侧省略，空席不垫。现行骨架仍是本文件的 5t（家族库不留 dict；子库 `clin` / `_modules_<mod>` / `qc` 等），不得用精简登记册或 blob 库骨架替换。工作单名与子库表名一致：`person` / `clin` / `_modules_<mod>` / `<mod>_value` / `qc`（`analysis` 仅作分析台账，不入子库表）；入子库后固定落到同名表，**不得按工作单另开表**。同一张表最多拆 5 个工作单（分片），不得靠改单名绕开上限。`person` 必须入簿：`clin.family_uid` 外键指向它，缺单则回填在首行即报 `FOREIGN KEY constraint failed`；
  `<mod>_value` 是 `_modules_<mod>` 的配对长表，删单等于删该模态全部测量值。 叶库预置官方模态 7 对空桩（`_modules_<mod>` + `<mod>_value`）；现行工作簿按「空席不垫」省略无内容的官方模态，不要把「库里已有某模态宽表」读成「这份工作簿有该模态数据」。白名单外的特征域可以追加，但仍须成对，禁止多模态共用一张长表。
- **表族三组、各管一段**：`clin` 是唯一「人 × 时点」主表；`_modules_<mod>` 只收不宜拉长的矩阵（组学 / 谱图 / ICC / 相关矩阵 / 影像组学）；`qc` 只收门禁结果与人工裁决。三组之外要建表，先在本节登记再建，不靠临时命名。
- **可选提取暂存模块**：标准 v1 子库可另带 `extract_run` / `extract_hit` / `extract_review` / `extract_apply` 四张暂存表（不属业务表；DDL 单一来源见 `schema-v1.md` §2.1，`newdb.py --with-staging` 才建，`meta.staging_version` 标记；存量库显式迁移，不自动加表）。抽取只写暂存，未复核不得写 `cln`，promote 才记 `extract_apply`。
- **表名与语义固定**：临床特征表名 `clin`（`cln` 只作别名，不建表）；`_modules_<mod>` 收计算测量（影像、影像组学、谱图、连接 / 网络指标、代谢组）；`<mod>_value` 是 values 长表（`exam_uid` / `entity` / `feature` / `value` / `unit`），与 `_modules_<mod>` 的「一次检查一行」配对，**不是验证子集**——删 `*_value` 等于删全部模块测量值（实测 EC `radi_value` 568,106 行、全库 `*_value` 6,775,401 行），禁止。旧名 `<mod>_val` 已停用（`val` 与 validation 混），退役库保留旧名；门禁与工具按两种后缀都认。
- **入口层映射**：`StudyDate` 只进 `phi`，`cln` 用派生区间 / 时长；`Patient_ID` 用 fuid 或项目伪匿名，不得为姓名，拼写 `Patient_ID`；`dict` 只指全局 `{RAW}\Family\dict.db`（题目说明用工作单 `meta`，扩展见 `db-build-contract.md`）。
- **量表进 `clin`，指标进模块**：问卷 / 量表 / 认知条目（PSQI、PQSI、TST、SE、SOL 等）是「人 × 时点」临床特征，落 `clin` 列；由影像或信号算出的标量指数（ALPS 等）落 `_modules_<mod>`。同一源表两类列并存时按语义拆表，不混表、不两边并存。
- **验证组是列不是表**：训练 / 验证划分落 `clin` 的 `group_v`（或 `cohort` / `group_raw` / `group_canon`）列，须在 `dict` 登记 `role='group'`；不建队列表、不删数据、不以文件名区分。
- **拆表留痕**：按语义拆表须在 `dict` 逐表登记列，并在子库 `meta.business_tables` 列全表名；`src` 源行保留。
- **`clin` 的派生句窄例外**：`clin` 默认要求 `dict.source` 可追原件（`blob:` 形态）；由行序 / 行号 / 计数 / 归一等得到的**结构派生列**（如 `visit_no` / `row_ix` / `group_raw` / `dx_n`）允许写 `派生：…` 句，但句内必须点名依据（源表 / 源列 / 行序 / 条数 / 归一 / 重编码）；泛泛的「派生：见源表」仍按债计。门禁只报数（D82 输出「clin 结构派生 N 行」），不判债。
- **`clin` 旧库迁移列**：家族确有迁移前旧库快照（`{RAW}\_lab\db-runtime\db5t\snapshots\<日期>\<FAM>db`）时，某列若只能定位到「旧库迁入」、列级原件未登记，允许写 `派生：旧库迁移——家族自 <FAM>db@<日期> 迁入，列级原件未登记（待回原件核对）`；句内必须点名快照库与日期，且只在该快照确实存在时允许；点名了具体工作簿的列不得用此句。门禁只报数（D82 输出「clin 旧库迁移 N 行」），不判债。
- **模块表正文列的派生句**：`_modules_<mod>` 不是 `clin`，但它的**正文列**若由 `clin` 列整理（合并 / 归并 / 重编码）、或由迁移前旧库 blob 而来，允许写 `派生：由 clin.<列> 整理（…）` / `派生：由 blob:<地址> 迁移（…）`；句内必须点名来源列或 blob 地址，泛泛的「派生：见源表」仍按债计。门禁只报数（D82 输出「模块正文派生 N 行」），不判债。
- **横断面一张、纵向按波次分张**：横断面研究 `clin` 一张。纵向研究若各波次变量集不同或列不能对齐，按波次分表 `clin_t0` / `clin_t1` …，序号按时间先后；模块同法 `_modules_<mod>_t<k>`。变量集相同、只是采集时间不同 → **仍是一张长表**加 `period_month`，不按波次拆。
- **波次须显式登记**：分波次时子库 `meta` 记 `clin_layout='wave'`、`wave_map`（`{"t0": {"period_from": "...", "period_to": "...", "crf": "...", "src_id": 1}}`）、`business_tables`（数组，列全部业务表名）。校验按 `business_tables` 枚举，**不得**用 `_t\d+` 或 `_1` / `_2` 猜表名、猜波次；同一张表用后缀列（`var_1` / `var_2`）承载不同波次同样禁止。
- **一人一波一行**：第 `k` 波次表一行 = 一个受试者 × 该波次一次采集；同一人跨波各一行，靠 `family_uid` + 波次号对齐，不得把两个波次的列并进同一行。
- **长表与宽表**：

| 表 | 内容 |
|---|---|
| `clin` | 一行一条「受试者 × 时点 × visit」记录（`family_uid` / `period_month` / `month_ix` / `visit_ix`）。随访与结局叠入本表并带时点或拆分列，不单立第三张表。临床敏感字段可留；**姓名 / 身份证 / 电话 / 地址只进家族库 `id`，`clin` 不得出现**（D28）。 |
| `_modules_<mod>` | 不宜强行拉长的矩阵（组学 / 影像组学 / 谱图 / ICC 或相关矩阵）按模态或特征域建表，如 `_modules_radiomics` / `_modules_us` / `_modules_mri`。组学走 `_modules_radiomics(exam_uid, roi, feature, value)` 长表，**不建千列宽表**。 |
| `qc` | 门禁结果与人工裁决（`scope` / `code` / `severity` / `status`）；是正式表，不是业务数据表。 |

- **「不收」要分层登记，不许静默丢**：整张工作单不入库 → `meta.excluded_sheets`，每条结构化 `{slug, src_id, rel_path, sheet, rows, cols, reason}`，`reason ∈ {no_individual_key, empty, duplicate, phi_only, title_page}`；**每一行必须能唯一定位到一条 `src_id`**（否则十几张同名的 `Sheet1` 无法查证，登记表只是清单不是账）。
- 「重复」（`duplicate`：同一份数据的另一种切法、0 个新列）与「没键」（`no_individual_key`：数据无法归人）是两件事，写错会让后来的人以为被标 `duplicate` 的表还有独立数据。
- 单列不入库 → `meta.excluded_columns`（`{column, reason, source_sheet, rows_nonnull}`）。两者之外还要留「扫过」的证据（如 `qc(TEXT_SCANNED)`）——**零命中与没扫过在库里长得一样**。
- **粒度必须与表对应**：`clin` 一行 = 一个受试者 × 一个月。exam 级数据（一次检查 / 一个样本 / 一张谱）**不得进 `clin`**，只能进 `_modules_<mod>`，或按 `meta.modules_exam_policy='deferred_until_requested'` 显式声明延后建表。keyless 宽表（有数据、无个体键）整表进 `excluded_sheets`，**不许把行号当身份塞进 `clin`**——实测一张 906 行的 `clin` 里 269 行是 exam 占位，报告里的「442 人」因此不是真人数（真数 173）。

- **时点粒度（`period_unit`）**：以月为原子，`period_month` = `YYYY-MM`，`month_ix` = year*12+month-1，`bin_ix` = `month_ix` // `period_unit`（派生不落盘）。三种情形：① 源表无日期 → `period_unit` 为 `NULL`，`clin` 全 `UNK`；② 有日期且能连成序列 → 声明 `1` / `3` / `6`。
- **有日期但逐人归组未定**（如 `qrx_LUNG_his`：808 行中 253 行带日期、每人仅 1 行）→ 照常声明粒度，并记 `qc(LONGITUDINAL_UNAVAILABLE)`（P2）+ `identity_state='unresolved'`。`NULL` 只表示「库里没有时间」，**不得**表示「有时间但连不成序列」（D37/D38）；`unknown` 不得有 `month_ix`，也不得用假日期填充（D29）。

- **只收原始行列数据**：入库的只是原始矩形数据（行 × 列）。论文统计与作图结果、伦理材料、通讯录、汇报稿、方法说明及其他非原始数据不进库。相关分析系数 / p 值 / 模型指标 / 作图数据等可复现统计内容写 `{DEL}` 交接文档（脚本入口一并登记），不进库、不占 `_modules_<mod>`；库内只留原始测量值与 `dict.source` 派生句（D82）。**`dict`（变量字典）与 `qc`（门禁日志）自 5t 起是正式表，不受「不得占用第三张库内表」限制**；但只登记字典与门禁结果，不得借道塞业务数据。伦理材料仍不进库（旧 core-6t 由 D19 拦；5t 库里伦理材料不得进入 `dict.source` / `ref_project.slug` / 子库 `src.rel_path`）。
- **版本链**：计算 / 校正 / old / copy 等版本只把现行 `clin` / `_modules_<mod>` 纳入定稿，其余留子库 `src.kind='workbook'` 的源表（保留 `rel_path` + `sha256`）。
- **角色与源表**：5t 子库 `src.kind` 只许 `old_db`、`workbook`、`archive_member`，保留 `rel_path` + `sha256`，不得删除 `src` 行。冻结旧库的 `src.role`（兼容视图 `sheet.role`）仍只许 `raw` / `curated` / `derived`，定稿标 `curated`、来源留 `raw`、`derived` 只留 blob 不写 `val` / `fact`（`verify_db` D22，仅旧库适用）。
- **写库**：把 `clin` / `_modules_<mod>` 写入子库（身份字段写家族库 `id` / `id_number`）或 `{RAW}`，以及 `--apply` / `--move`，须当轮点名；缺省 dry-run。写盘总闸见 `My rule.md` §2。
- **外发边界**：家族库含 PHI，**一律不得外发**；子库在 D28「零 PHI」通过后才可单独外发。业务表中的敏感字段与记录键不得写入聊天、记忆、备忘录、规则正文或回执（见 `My rule.md` §1.2）。

- **身份表与病理段**（`id` v2 / `clin` v2 / 病理段 / D87–D92 门禁）→ `db-schema-identity.md`。

# 建库契约

契 1–10、律 1–5 → `db-build-contract.md`。D93–D99 尚未机器化（report-only，码表见 `db-gates-data.md`）。做法 → skill `db-library` 的 `load-pipeline.md`。

# DICOM 与伪匿名
**§P2** **DICOM 来源的 PHI**：以 DICOM 头为源，只进家族库——`PatientName`→`id.name`、`PatientID` / `OtherPatientIDs` / `AccessionNumber`→`id_number`、`PatientBirthDate`→`id.birth_date`、`PatientSex`→`id.sex`、`PatientAddress`→`id.address`、`PatientTelephoneNumbers`→`id.phone`。
- `InstitutionName` / `ReferringPhysicianName` / `OperatorsName` 不进子库；子库只留模态、扫描参数与 UID。
- **§P3** 伪匿名标识（`ANON*` / `XXX` / `TEST` / 纯数字 / 单字符重复）不得当真名、不得据此合并身份；一头多姓名或一姓名多头各建身份并记 qc，不合并。
- 像素内烧入的文字属无法自动剥离的 PHI，外发前须人工复核。
- DICOM 头与院内名单冲突时以头为准并记 `qc(DICOM_NAME_CONFLICT)`。判级见 `db-gates.md` D56–D58。
