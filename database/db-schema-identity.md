---
name: db-schema-identity
description: L1 子页：身份表与病理段（id v2、clin v2 头部、病理段、D87–D92 门禁）。
up: My rule.md §5
---

### 身份表与病理段（`id` v2 · 病理拆分 · 入表前清洗）

家族库 `{RAW}\Family\<FAM>\_PHI\<FAM>db` 目标态不留 `dict`（改读 `{RAW}\Family\dict.db`），身份与登记为 `meta` / `id` / `id_number` / `ref_project` 及既有 `ref_*`，**不因病理信息加表**。现行 D23 仍按旧五表机器校验，待另批改 MY-CODES。

#### `id` v2：24 列、物理列序固定

| # | 列 | 类型 | 口径 |
|---|---|---|---|
| 01 | `family_uid` | TEXT PK | `^[A-Z0-9_]+-\d{6}$`（D24）。本机此后新发为 `AITOR_<家族码>-<6位号>`；已发旧号不重编；Aitee 并入号保留原号 |
| 02 | `patient_id` | TEXT | 家族内业务主键，一人一号、终身不变；不对外、不作 join 键 |
| 03 | `subject_label` | TEXT | **原样兼容列**：只留迁移时的原值，**不再写新值**，不得承载姓名或新号码 |
| 04 | `name` | TEXT | 中文姓名，形态见「入表前清洗」 |
| 05 | `name_pinyin` | TEXT | 大写、单空格分隔；`1-CAO-YAN` 这类「序号-姓名」串拆开，序号进 `patient_id` |
| 06 | `sex` | TEXT | `Male` / `Female` / `Missing`（DB 存量 `M` / `F` / `U` 接受，映射记 `meta`） |
| 07 | `birth_date` | TEXT | ISO 8601；只有年月写 `YYYY-MM` 并在 `note` 记精度 |
| 08 | `id_card` | TEXT | 脱敏：前 3 + 11 个 `*` + 后 4；末位 `X` 大写；**不存明文** |
| 09 | `phone` | TEXT | 脱敏：前 3 + `****` + 后 4；13 位「区号-号码」先规范化再脱敏 |
| 10 | `address` | TEXT | 只到区 / 县，不存门牌 |
| 11–18 | `inpatient_no` / `outpatient_no` / `mrn` / `imaging_no` / `pathology_no` / `sample_no` / `study_uid` / `misc_id` | TEXT | 一人一号一位；同种多号、多 issuer 一律进 `id_number`（D25 / D75） |
| 19 | `id_status` | TEXT | `keyed_full` / `keyed_partial` / `label_only` / `label_only_omics`（沿用 D63 三元） |
| 20 | `identity_state` | TEXT | `resolved` / `unresolved` |
| 21 | `source` | TEXT | 本条身份的来源登记（`blob:` 或表名 + 日期） |
| 22–23 | `created_on` / `updated_on` | TEXT | `YYYY-MM-DD HH:MM:SS` |
| 24 | `note` | TEXT | 别名、精度、迁移说明；不放业务信息 |

- **`sex` 入库归一**：`男` / `1` → `Male`，`女` / `2` → `Female`，值域 `Male` / `Female` / `Missing`；DB 存量 `M` / `F` / `U` 接受并在 `meta` 映射，其它停列送审（D99，尚未机器化）。
- **一列一号、余号进 `id_number`**：`id` 每类号只放一个，其余全部落 `id_number(family_uid, kind, issuer, value)`；`kind` 白名单随 v2 扩为 `inpatient` / `outpatient` / `mrn` / `imaging` / `pathology` / `sample` / `study` / `other`（`other` 是既有主力号种，实测 8,588 行，**不得改名**；`misc` 只作列名，不作 `kind`）。同号在不同 `issuer` 是不同号（D75）。
- **`subject_label` 是兼容列不是键空间**：EC 实测 1,447 个非空值里拼音 747、号名混装 326、纯数字 9、其他 365；**禁止**回填、禁止据此 join（D90 兜底）。
- **只许重建、不许 `ALTER` 改序**：`ADD COLUMN` 只能追加到末尾，物理序 24 列只能靠 `CREATE TABLE id_v2(…)` → `INSERT … SELECT` → 换名 → 重建 `id_number` 外键；动土前 `VACUUM INTO` 全库备份、`PRAGMA integrity_check`、落盘后逐列核行数与空值数（空值数变化 = 搬串列了）。

#### `clin` v2：头 11 列与 legacy 三元组

- **头 11 列固定、按名按序**（D87）：`family_uid` / `observed_on` / `period_month` / `cohort` / `group_v` / `subgroup` / `src_id` / `src_row` / `merged_n` / `unk_seq` / `schema_block`（取值 `clin-v2`）。其后是 legacy 三元组 `month_ix` / `period_source` / `period_origin`，再后才是变量列（小写缩写、按字母序）。
- **legacy 三元组留在变量区、不删**：`month_ix` 撑着 `ix_clin_month` 与 D29；`period_source` 记时间来源（迁移时放开 `NOT NULL`）；`period_origin` 是唯一证据（OTHERS `ybc_BONETUMOR` 5,052 行 `'0'` 占位，清洗成 NULL 前不得删列）。
- **`group_v` / `subgroup` 由变量列升为头列**：迁移时同名旧列并值进头列（头列统一 TEXT，`0.0` 记 `'0'`，类型转换行数记 `meta.clin_v2_type_cast`），旧列不再保留；旧 `schema_block` 值被吸收。
- **15 个 `path_*` 列在重建时一次建空列**，不二次重建宽表；`ihc_*` / `ihc_panel_raw` 待拆列时 `ALTER ADD` 到表尾，不触动头 11 列。
- **只许重建、不许 `ALTER` 改序**（同 `id` v2）：旧头 → v2 头只能 `CREATE TABLE clin__v2(…)` → `INSERT … SELECT` → 换名 → 重建索引 / 触发器；头列与变量列的顺序漂移由 D87 报数。

#### 病理段：拆分入表，原文不入库

- **落点**：病理与免疫组化结论进子库 `clin` 的 `path_*` / `ihc_*` 列；**病理号进 `id.pathology_no`**（多号进 `id_number`）；报告原件与扫描件留 `__zip\<FAM>\<叶>\`，不拆句进库。家族库不加表（见上）。
- **原文为什么不留库**：① 家族库不留 dict、不加病理表（D23）；② 子库零 PHI（D28）——EC `EC病理.zip` 508 个成员中 499 张 jpg 的文件名带人名；③ 长文本正是现有门禁的盲区：D54 只比「整格 == 某个号」，D80 只认 ≤60 字的「姓名(号码)」拼接串，**1,200 字的报告全文两边都漏**；④ 全文不可分析，只增加查找负担。回溯靠 `clin` 头已有的 `src_id` + `src_row`，不靠另存一列。
- **列族（小写 ASCII，按字母序）**：一人多份报告取最近一次进 `clin`，历史份不进库、留原件。

| 列 | 值域 | 说明 |
|---|---|---|
| `path_kind` | `curettage` / `surgery` / `biopsy` / `review` | 诊刮 / 手术 / 活检 / 复核 |
| `path_on` | ISO 日期 | 报告日期（**不是**手术日；手术日另列 `surgery_on`） |
| `path_histology` | enum | 内膜样腺癌 / 浆液性 / 透明细胞 / 黏液性 / 癌肉瘤 / 其他；源文本映射进 `dict.value_map` |
| `path_grade` | 1 / 2 / 3 | 组织学分级，源里 `I` / `II` / `高分化` / `1` 一律映射；诊刮与手术分级不一致时并存 `path_grade_curettage` / `path_grade_surgery`，不取其一 |
| `path_mi` | 0 / 1 / 2 | 无 / 浅（<1/2）/ 深（≥1/2）；毫米值另列 `path_mi_mm` |
| `path_lvsi` | 0 / 1 | 脉管癌栓 |
| `path_csi` | 0 / 1 | 宫颈间质浸润 |
| `path_ln_pos` / `path_ln_total` / `path_lnm` | int / int / 0-1 | 阳性数 / 检出数 / 是否转移；`path_lnm` 必须与 `path_ln_pos > 0` 一致 |
| `path_eu` | 0 / 1 | 宫外转移（附件 / 腹膜 / 大网膜 / 膀胱直肠） |
| `path_figo` | `IA` / `IB` / `II` / `IIIA` … | 病理分期；临床分期另列 `clin_figo`，不得同列混装 |
| `path_dx` | TEXT ≤1000 | **清洗后的诊断结论句**（去姓名 / 号码 / 医师 / 日期）；不是报告全文，超长须继续拆字段并记 `qc(PATH_DX_LONG)` |
| `path_other` | TEXT ≤200 | 拆不动的合并发现（肌瘤 / 腺肌病 / 囊肿）；不得装大体描述或镜下描述 |
| `ihc_<marker>` | 0-3 或 `neg` / `pos` | ER / PR / P53 / Ki-67 / P16 / CK7 / Vimentin / MLH1 / MSH2 / MSH6 / PMS2 / PTEN；强度 0-3，百分比进 `ihc_<marker>_pct`，P53 野生 / 突变 / 缺失进 `ihc_p53_state` |
| `ihc_panel_raw` | TEXT ≤300 | 原始半定量串（如 `CK7(+)/ER(90% 强)/PR(-)`），**只作溯源**；必须有对应 `ihc_*` 列，不得只有它不拆 |

- **入表前清洗**（`id` 与 `clin` 同规）→ `db-adjudication.md`。

#### 门禁

D87 标准指纹 / D88 `dict` 覆盖 / D89 缩写合规 / D90 空值不挪位 / D91 病理长文本报数 / D92 入表清洗报数（码表见 `db-gates-data.md`）。初版一律 **report-only**，跑满一个批次无新债后再转 P1。
