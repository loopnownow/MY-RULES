---
name: db-adjudication
description: L1 子页：入库判据（数据清洗裁定）、入表前清洗、建库工程约束、决策基线、契 12 与 D93–D99 实测基线——用户裁定与实测教训。
up: My rule.md §5
---

# 入库判据与工程约束
- 管：入库判据（数据清洗裁定）、入表前清洗口径、建库工程约束（改门禁 / 写 build 时逐条对照）、决策基线、契 12 数据标准 v1（库侧）、D93–D99 实测基线。
- 不管：建库契约与全局 `dict`（→ `db-build-contract.md`）；表结构与 `id` v2 / `clin` v2 / 病理段（→ `db-schema.md` / `db-schema-identity.md`）；D 码表：`db-gates.md` D1–D75；`db-gates-data.md` D87+；家族桶与台账（→ `db-library-layout.md`）。

## 1 入库判据（数据清洗裁定）

来源：对 27 个家族、68 个子库逐库复核，用户对 12 类「NEEDS-HUMAN」逐条裁定。同类情形照此办；新情形照「文献—证据—裁定」三段记录到本节。

### 1.1 五条通则

1. **统计结果不入库**：均值±SD、p 值、相关系数、样本量等「对一组病人的汇总」不是患者数据。整列是统计量 → 删列；列里混进统计量 → 该格置 `NULL` 并记 `qc(STAT_NULLED)`。
2. **PHI 只进家族库**：姓名、院号、身份证、电话、地址出现在业务表即违规。脱敏后写 `id`（`name` / `phone` / `id_card` / `address` / `outpatient_no` …）与 `id_number`，业务列改名 `*_masked` 或整列移走；`person.subject_label` 一律是 uid，不得放姓名。记 `qc(PHI_RELOCATED)`，detail 只写条数，不写姓名。
3. **同指标双列合并**：同一指标因来源不同拆成两列、且两列互不重叠（无一行同时有值）时，`coalesce` 合并成一列，旧名进 `dict.aliases`，另一列删除。记 `qc(COLS_MERGED)`。
4. **混合语义列必拆**：一列同时装两种语义（`bmi` 装「身高/体重」、分期码列装整段病理报告）→ 拆到各自语义列，原列删除。真数值进数值列（如 `bmi_value`），长文本进 `*_text`。记 `qc(COLS_SPLIT)` / `qc(CELL_MOVED)`。
5. **改名不改值**：列名与内容不符（`site` 装皮损描述、`hist_text` 装「4天」）→ 按内容改名，原名进 `aliases`，单位写 `dict.unit`；值只做类型与编码归一，不改语义。记 `qc(COLS_RENAMED)`。

### 1.2 六条具体处理

6. **元组/列表串（错误透视残留）**：取首个非空值——年龄取数字、日期取最早、诊断取最长；列类型改对（`age` → REAL、`first_visit_date` → date、`diagnosis_text` → text）。记 `qc(TUPLE_PARSED)`。
7. **编码混编归一**：`1/male` → `Male`、`0/female` → `Female`、`0` → `WBC` 这类按论文口径或值分布归一，映射写 `dict.enum_values` 并记 `qc(ENUM_MAPPED)`；分不清的留 `Missing`，不猜。
8. **字面 `0` 不擅自置空**：可能是真实取值（如「0 期」）时保留，记 `qc` 待作者确认；只有明确是 Excel 错误值（`#N/A`、`#VALUE!`）才置 `NULL`。
9. **结局两列错位**：列名与内容互换（`survival_months` 装死亡说明、`died` 装日期）→ 改名 `death_note_text` / `died_date`，并按「手术日（缺则入院日）→ 死亡日」重算 `survival_months`（月精度日期按当月 15 日）。记 `qc(DATE_SEMANTICS)`、`qc(SURVIVAL_RECOMPUTED)`。
10. **重复读片/重复测量保留**：两位阅片者的独立读数（`*_read_first` / `*_read_second`）是真实测量，不合并；`role='aux'`，`description` 写明是第几位阅片者。
11. **全空源列**：登记 `dict` 并逐列记 `qc(COLUMN_EMPTY)`；只有确认无用才删并记 `qc(COLS_DROPPED)`，与库压缩同口径（§4）。

### 1.3 每改一库的收尾顺序（硬）

`改数据/dict` → 新 `qc.code` 先登记进 `{CODES}\tools\db-library\db5t\qc_codes.tsv`（D94 认词表） → `PRAGMA wal_checkpoint(TRUNCATE)` → `fix_sha.py <FAM>` → `gates.py <FAM>` 归零 → `preview.py --gates` 重生成叶内预览。缺一步就会出现「sha 旧值」或「门禁读旧 WAL」的假阳性。

### 1.4 作者侧事项（不自行决定）

标签方向与稿件相反（SCHTUM 309/347）、相邻复制行（UGIB 54 对）、同一概念两列键（AKSK 两列病理号）、字面 `0` 的真实含义（LUNG_his stage2）——这四类记 `qc` 并在交付时列成「回告作者」清单，不改数据。

## 2 入表前清洗（`id` 与 `clin` 同规）

- **值先归位、再入库**：入表前逐列过「形态 → 枚举 / 数值 / 空」；形态不合法即 NULL + `qc(VALUE_DIRTY, P2)`，不许原样入库等下游猜。EC 实证脏值：`g分级` 混 `I` / `II` / `III` / `高` / `1` / `0`；`lvsi0` 有 `#VALUE!` 108 个与句子碎片；`诊刮` 有 `/`、`无`、`0` 与自由句。
- **数值列不带单位**：单位进 `dict.unit`，不得写进列名或值；「值 + 单位」拼接串按 D92 报数。
- **定性列不留自由文本**：值域须在 `dict.value_map` 有映射；映射不上的不许自造枚举，宁可 NULL 并记 `qc(VALUE_UNMAPPED)`。
- **空值不挪位**：空就是 NULL，不写 `0` / `无` / `/` / `-`，不把 A 列缺失挪进 B 列（D90 从 `id` 扩到 `clin` 全表）；入口层定性缺值写字面 `Missing`（v1），数值仍留空 / NULL。
- **同义列先归一**：全库 103 个病理同义列（`figo_raw` / `figo_canon` / `figo_stage` / `FIGO stage`、`mi` / `nmi` / `smi` / `肌层1`、`p53` / `p53_status`、`ki67` / `Ki67` / `ki67_status` …）入表前映射到规范名；`*_raw` 只作溯源列，必须有 `*_canon` 配套。
- **列名规范**：`^[a-z][a-z0-9_]{1,30}$`；禁中文列名、禁 `_数字` 后缀族（D48）、禁 SQL 保留字（D89）。
- **`dict` 全覆盖**：每列入全局 `{RAW}\Family\dict.db`，缺行即 D88（与尚未机器化的 D95 同读全局表）。

## 3 建库工程约束

每条都对应一次实测事故，改门禁或写 build 时逐条对照：

1. **改判据必须自带正反 fixture**：改动门禁判据时同批提两张最小库（该报的、不该报的），否则「改完变绿」分不清是修对了还是判据失效。
2. **门禁只读、先写完库再算 sha**：`mode=ro` 打开，跑完不得写任何东西；`meta` / `sha256` 在最后一次写库之后计算，且连跑两遍结果不变（幂等）。
3. **计数一律 SQL 现算**：`meta` 与 `ref_project` 的人数/行数不得用「总数 − 已知数」构造（`7,656 − 210` 这类减法在两个库上各错 5 与 1）。
4. **清值 / 删行先 dry-run**：先把将被改动的行导出 csv 再执行；判据按该 `kind` 的合法形态写，禁「长度 < 4 当垃圾」这种复用 PHI 阈值的规则（曾删掉 8 家 357 条合法短号）。
5. **`src_row` 只在同一 `src_id` 内唯一**：`UPDATE … WHERE src_row = ?` 会跨表命中，必须带 `src_id`。
6. **DDL 逐字读时只剥行首注释符**：含 `**` 的散文行曾被整行吃掉，导致 `ref_project` 少一列而门禁全绿。
7. **`entity` / `feature` 一维一字段**：不许把两个维度拼进一个字符串（`<样本>|<靶标>`）；拼接后的同名重复会被主键 `INSERT OR REPLACE` 静默吃掉（实测 16,586 格塌成 5,436 格）。
8. **不是身份键的正确落点是「换一张表」**：从 `id_number` 撤下的号码进 `clin` 的 `*_seq_no` / `label_id` 等 `role='aux'` 列并留痕，**不删**——删把已知变未知，而库最贵的是还能查回去。

## 4 数据标准 v1（入口层与库压缩）

- **入口层值域**：`Sex` = `Male` / `Female` / `Missing`；`Split` = `train` / `test`；二分类 = `Positive` / `Negative` / `Missing`；`Smoking` = `Never` / `Former` / `Current` / `Missing`；DB 存量 `M` / `F` / `U`、`0` / `1`、`training` 继续接受，映射记 `meta`；新入口值只用 v1。
- **IHC 与 reader**：IHC 任一 `+`（含 1+ / 2+ / 3+）记 `Positive`，`-` / 阴性 / 未见记 `Negative`，未查 / 未做 / 空记 `Missing`；空白 IHC 不得当 `Negative`。人工读值在 `meta.reader` 记 `doctor`，仪器读记 `instrument`，未知留空。
- **缺值**：定性列写 `Missing`、数值列留空 / NULL，一列一域；插补前先把字面 `Missing` 当缺值，不当类别；缺失 20–50% 仍须问主人，禁静默插补。
- **`>50%` 弃列**：只在分析入口层对严格 `>50%` 缺失的列弃用；有 `Split` 按 `train` 算，否则全分析队列；`Patient_ID` / `Split` / `Group` / 结局 / 时间列永不弃；弃列回执为流水线 `ref/qc_missingness_drop.json`（列名 + 缺失率），流水线不得改写输入工作簿，release / QC 步骤把弃列与缺失率镜像进工作簿 `meta` / `qc`，`cox_source` 源框同口径弃列；源文件与子库保留，`clean-data` 底座不删列；历史项目不批量改，除非当轮点名迁移。
- **单位与小数位**：值以 SI 存；试剂依赖换算（D-dimer FEU/DDU、troponin 等）停列送审，禁静默换算；小数位 0–2 按项设定，整数项目 / 量表 0。
- **派生列**：库保留原始输入；派生列记 `role=derived` 与公式，不双存；源只有派生值时按原值保留，不造输入；统计量 / 分析产物不入库（`NLR` / `PLR` = `lab.nlr` / `lab.plr`，`unit=ratio`）。
- **库压缩删列**：只删可证无用列：全空 / 恒值 / 纯重复或别名 / 统计量或汇总 / 纯标识（已移 `phi` 或 id）/ 可由现有输入重算；逐列记 `qc`，确认无用才删，禁批量删（D42）。
- **规范定义层**：全局 `dict` 的 `canonical_item` 按 `canonical_id` 给标准名、`unit_si`、`decimals`、`enum_id`、簇、状态、版本与来源；抽取配置先聚合项目 / 家族 / stage 的 `dict` 行，缺处回退该定义层，标准元数据不再写进代码；活跃规则的 `canonical_id` 须有定义，数值规则须有单位与小数位，枚举规则须有 `enum_set`，每个定义须有至少一条活跃规则与 fixture。
- **抽取规则**：正则规则只存全局 `dict` 的 `extract_rule`，每题 `meta` 只记 run id / snapshot sha / conversions / overrides applied；每条规则至少 1 个正例 + 1 个负例 fixture；旧规则 v2 支持 HIS 的 `label` / 项目代码 / 值三行版式，病案首页模板字段带上下文 guard。
- **抽取流水线**：docx / txt / pdf → 归一（先上标、NFKC、µ / μ / u、全半角、空白）→ 标签锚定 regex（命名组 value / unit / op / qualifier）→ 数值解析（千分位、比较符、区间、±）→ 单位换算 → 按 dict.decimals 取整 → 枚举映射 → 合理性检查 → 暂存（`extract_run` / `extract_hit` / `extract_review`）→ 复核 → `extract_apply` 写入 `cln`；不得直写 `cln`；暂存模块另见 `db-schema.md`。
- **别名歧义**：`item_alias` 一处多指向不自动回填；eGFR（肾）与 EGFR（病理 / 分子）按上下文标签区分，NLR / PLR 只作派生项（`lab.nlr` / `lab.plr`，`role=derived`，`unit=ratio`），错误旧别名移除或降优先级；项目列裁决记 `dict.status` / `description`。
- **抽取边界**：排除参考区间、mean±SD / CI、Table 1 汇总；`未查 / 未做 / not reported` 不作测量值抽取（IHC 仍记 `Missing`）；`<` / 删失值默认禁写，`allow_censored` 才可用；`未见` = `Negative`，`未查 / 未做` = `Missing`。
- **CJK 例外**：库内业务值仍 ASCII；仅 extract 相关表（`item_alias` 别名、`extract_rule` 正则、`enum_map` 枚举源值、`extract_fixture` 文本、`extract_override` 覆写）许 CJK。

## 决策基线

本轮给定，作新库口径；不在本文件改 `id_number.kind`，也不把试点重建写成已做：

| # | 口径 |
|---|---|
| 1 | 多时点白名单只有 `SCH/js_SCH`、`PAH/lxf_PAH`；`zjl_RDL` 数据不动，另加 meta 例外位。不得由任意库自行设 `multi_visit_exempt=1`。 |
| 2 | `ybc_BONETUMOR` 与 `ybc_STWZ` 零交集（3,422 vs 590 人），不是同一队列；改名归档 `ybc_BONETUMOR_screen`，标 `kind=screen_pool`，不删。 |
| 3 | 不设同月多次检查；随访按「间隔 ≥6 个月一次」；术前 / 术后按实际时间。 |
| 4 | `dict` / `qc` 不放中文映射；映射在入库前由 `map.csv` 台账解决；CJK 例外仅 extract 相关表（契 3）。 |
| 5 | 「列名与值语义不符」算停列第 6 类。 |
| 6 | **已落地**：`dict` 是全局单表 `{RAW}\Family\dict.db`；31 个家族夹已进 `{RAW}\Family\`，旧家族树不再作活路径。桶级盘面 → `db-library-layout.md` §4。 |
| 7 | 试点重建现库、开工前备份（不用影子库）是待另点名的操作口径；本批未备份、未重建、未改现行家族 `.db`。 |
| 8 | DB 数据按实际填写，参考区间只作软门。 |
| 9 | `NLR` / `PLR` 要有 `canonical_id`（`lab.nlr` / `lab.plr`，`role=derived`，`unit=ratio`）。 |
| 10 | `dict` 按 v1 扩展并新增扩展表（契 3）；回填 `canonical_id`（当前全 NULL）。 |
| 11 | `id_number.kind` 增加 `accession` 为单独一批，本文件与本批不改 kind 白名单。 |
| 12 | `sex` 值域与存量映射见契 5 / D99。 |
| 13 | 枚举值域门禁单开 D99（尚未机器化，report-only）。 |
| 14 | 家族库不留 `dict`；`__zip` 双下划线；勿建 `_thesis`，论文落 `__zip\thesis\<slug>\`；实体改挂待另点名。 |
| 15 | `_PHI` 只放身份；`clin` / `_modules_*` / `qc` 零 PHI。 |

## 契 12 数据标准 v1（库侧）

- **v1 库侧**：分析入口层弃严格 `>50%` 缺失列（有 `Split` 按 `train`，否则全队列），保护 `Patient_ID` / `Split` / `Group` / 结局 / 时间列；弃列回执 `ref/qc_missingness_drop.json`，流水线不改输入工作簿，release / QC 步骤镜像进工作簿 `meta` / `qc`，`cox_source` 同口径弃列；源与库保留；库压缩只删可证无用列（全空 / 恒值 / 纯重复 / 统计量 / 纯标识 / 可重算），逐列记 `qc`，D42 记录 + 确认后删
- **续**：库留输入的派生列 `role=derived` 不双存，`NLR`/`PLR` = `lab.nlr`/`lab.plr`（`unit=ratio`），统计 / 分析产物不入库；SI 存值，`meta` 记换算审计，`dict` 记规范，`decimals` 0–2；多结局用 `meta.outcome_candidate` + `OUTCOME_COLS` 运行时选择且所选须标记、不作预测变量；`LABEL_COL` 退役，ID 即标签列。

## D93–D99 实测基线

下列数字在 `{RAW}` 量得，写入口径时照抄，不作二次估算。判级与摘要以 `db-gates-data.md` 码表为准；本节只补该表写不下的细分。

- **D93**：软判三级为 `OUT_OF_RI`（疾病合法偏离，只报数）/ `UNIT_SUSPECT`（出区间且按已知因子反算落回）/ `IMPLAUSIBLE`（越过硬上限）。具体计数与「是否失败阈值」以码表 D93 为准。
- **D98** 值内糊单位 4 处：`OTHERS/ybc_STWZ.pain_duration`=`300d`、`SLE/mlh_SLE.disease_course`=`<9w`、`HZ/lln_HZ.pain_maximum`=`第一周`、`EGVB/js_TIPS_his.timing_raw`=`After`。另有中文列名 379 个、大写 124、单位内嵌 194 列。
- **D99** `id.sex`：41,060 NULL + 男1,349 女1,039 男性447 M225 女性212 F211 m15（8 种写法混装，入库时归一）。
