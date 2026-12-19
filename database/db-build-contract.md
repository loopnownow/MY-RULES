---
name: db-build-contract
description: L1 子页：建库契约（契 1–10、律 1–5）、全局 dict、新库目录目标态。
up: My rule.md §5
---

# 建库契约（契 1–10）

- 管：新库从零建的硬约束（契 1–10、律 1–5）、全局 `{RAW}\dict.db`、目录目标态。
- 不管：既有表结构细目、`id` v2 / `clin` v2 / 病理段与 DICOM 映射（→ `db-schema.md` / `db-schema-identity.md`）；D 码正文分见两册；`db-gates.md` 管 D1–D75；`db-gates-data.md` 管 D87+；决策基线、契 12 数据标准 v1（库侧）、D93–D99 实测基线（→ `db-adjudication.md`）；家族桶与台账落点（→ `db-library-layout.md`）；建库做法 → 细 ID `db-library`。
- 分工：本节说必须怎样，门禁说怎么判，流水线说怎么做。D93–D99 只在 `db-gates-data.md` 写判据，本节只引用编号。

本节约束「新库从零建」。现行盘面的家族树、家族库 `dict` 表与 `_thesis` 夹，在另点名搬迁 / 重建之前可以仍在旧位；本文件不把搬盘或重建写成已执行。

## 契 1 三份契约先于第一个字节

新建一个子库，先冻结三份契约，缺一不许建表、不许导数据：

1. **`map.csv`**：源列 → 目标列的逐列契约，13 列固定（见下表）。文件名即 `map.csv`（目录名已含 slug）；开工落 `{RAW}\_lab\db-runtime\db5t\_work\<slug>\`，收口后随库。
2. **`qc_codes.tsv`**：`qc.code` 受控词表，家族级台账，新增码必须先在词表登记。
3. **`schema.sql`**：结构唯一真源，由 `schema-v1.md` 反编译生成；手工改库不算建库。生成物落
   `{CODES}\tools\db-library\db5t\schema.sql`，随 MY-CODES 提交；生成与校验用 `mkschema.py`
   （`--check` 比 `source_sha256`，schema-v1.md 一改就报过期）。家族库段落已剔除 `dict` 表（契 3）。

| 列 | 必填 | 含义 |
|---|---|---|
| `src_file` | 是 | 源文件名（不含路径） |
| `src_sheet` | 是 | sheet 名或 `-` |
| `src_header_row` | 是 | 表头所在行号（1 起）；多行表头写起始行 |
| `src_header` | 是 | 源列名原文（允许中文；CJK 例外见律 1） |
| `src_column` | 否 | 多行表头拼接后的子列定位，如 `行1\|行2` |
| `target_table` | 是 | `clin` / `person` / `_modules_<mod>` / `<mod>_value` |
| `target_column` | 是 | 目标列名，ASCII snake_case |
| `dtype` | 是 | `REAL` / `INTEGER` / `TEXT` / `DATE` / `enum` |
| `unit` | 否 | 目标单位代码（外置，不写进列名）；无单位写 `-` |
| `enum_values` | 否 | 英文枚举，竖线分隔（如 `Male\|Female\|Missing`；存量 `M\|F\|U` 在 `meta` 映射）；非枚举写 `-` |
| `missing_rule` | 是 | **源侧缺值标记**（`NA\|NR\|.`，竖线分隔）：命中写 `NULL`；留空只判空串；`keep` 不判缺；`stop` 空就停（整组不写）。与 `dict.missing_rule` 三值（`null`/`na`/`pending`）不同 |
| `transform` | 否 | 声明式变换，见契 2；无变换写 `-` |
| `expect_rows` | 是 | 该源列期望落库的非空行数，收口时对账用（契 6） |

`map.csv` 是入库前台账：中文映射与枚举对照只写这里（及 `qc_codes.tsv`），不写进 `dict` / `qc`；单位换算分三层——`map.csv` 记源→目标映射，`meta` 记每题换算审计，全局 `dict` 记规范 SI（律 1）。台账落点 → `db-library-layout.md` §8。

`qc_codes.tsv` 口径：以首发 16 码为底（清单见细 ID `db-library` 的 load-pipeline 页），旧 190 码按 `superseded_by` 归一。完整词表文件待另文件落盘，本文件不编造 190 码对照表。

## 契 1b 建库工具（六者都只读盘上现状，产出可复核）

六个脚本落在 `{CODES}\tools\db-library\db5t\`，失败即停、不猜：

| 脚本 | 干什么 | 关键开关 | 何时跑 |
|---|---|---|---|
| `mkschema.py` | `schema-v1.md` → `schema.sql`（两段 ```sql 围栏、7 个模态、家族库剔 `dict`、记 `source_sha256`） | `--check`（过期 rc=1） | 改 schema 后；建库前 |
| `newdb.py` | 按 `schema.sql` 建空库：家族库 + 子库 + `meta` 六键 + `目录说明.md`；目标已存在就跳过，绝不覆盖 | `--family/--slug/--root/--period-unit/--dry-run` | 每次新建子库 |
| `mkdict.py` | 旧家族 `dict` → 全局 `dict.db`（列见契 3），补 `stage` 骨架行，同键异写进报告 | `--dry-run/--out/--report` | dict 真源变更后；新家族入库前 |
| `mkid.py` | 阶段 3：搬 `id`/`id_number`，算 `longitudinal_n`/`multi_record_n`，写 `ref_project` 与两库 `meta` | `--from-family-db/--family/--slug/--identity-grain` | 建空库后、回填前 |
| `fill.py` | 阶段 5：按依赖序回填 src→person→clin→`_modules_*`→`*_value`；按 sheet + header_row 或表名读源；`transform` 支持 `const:` / `mint:`；`missing_rule` 判缺；无 dict 行不 ALTER；重跑先清旧行 | `--map/--root/--family/--slug/--src-root/--dry-run` | 每个列组一批，先 dry-run |
| `preview.py` | 阶段 7：只读 HTML 预览（KPI / src / 表清单 / clin 逐列 dict + NULL + 样例 / 门禁摘要）；`--gates` 就地跑门禁 | `--root/--family/--slug/--out/--gates/--sample` | 每个库建完、汇报前 |

`--dry-run` 是默认姿势：先看它要写哪些路径、几行，再跑。除 `preview.py` 只读、`mkdict.py` 写 `{RAW}\dict.db` 外，其余都不写 `_DataBase` 以外的地方
（`newdb.py` 默认写 stage，`--root` 显式指真库时才写真库）。

## 契 2 五条硬律

### 律 1 仅英文

库内一切可读标识与取值必须是 ASCII：

- 表名、列名、枚举值、单位代码、`qc.code`、`meta` 的键与值、文件名：ASCII snake_case。
- 业务表字符串值：100% ASCII。病理 / 量表原文不入库；需要保留原文时，靠 `src_id` + `src_row` 回指源文件。
- 中文原名只出现在两处：源文件本身、`map.csv` 的 `src_header`；CJK 例外见契 3。
- 违反即 P1（D98）。

### 律 2 单一格式

一个目标列只放一个域：numeric（`REAL` / `INTEGER`）/ text / date / enum。
判据：该列非空值里同时出现「可转数值」与「不可转数值」即违规；`INTEGER` 与 `REAL` 混在同一 numeric 列合规；`NULL` 不参与判定。
「数值列里塞 `1.2 (3)` 这种带注释的字符串」属违规，注释拆到 `*_note` 列。

### 律 3 列内禁混

同一目标列内禁止混：语言、单位、尺度、编码、时点。粒度是**列**，不是库——跨批次、跨来源可以进同一个库，只要同一目标列不混。
同一列出现两种单位且无法声明换算（如 DDimer `mg/L DDU` 与 `mg/L FEU`）→ 停列送审，不许自行换算。

### 律 4 dict 是格式真源

`{RAW}\dict.db` 的 `dict` 表是唯一格式真源。目标列的 `dtype` / `unit` / `unit_si` / `enum_values` / `missing_rule` / `canonical_id` / `full_name_en` / `decimals` 以 dict 为准：

- `map.csv` 与 dict 不一致 → 停，先裁决改哪边。
- dict 里没有该列 → 不许 ALTER，先补 dict 行。
- dict 行通过 `source='map:<slug>#<n>'` 指回 map.csv 行号。

**现行盘面**：`dict` 20,753 行，`meta` 11 行；`scope` 为 `stage` 116 行、`family` 24 行，其余为 `proj:<slug>`。以本轮计数为准。
旧家族库里的 `dict` 表未删（批 C）。

### 过渡期口径（D95 / D96 / D98）

代码已入 `gates.py`，默认 report-only（`--strict` 或 `DB5T_GATES_STRICT=1` 才写 `!! P1`）；三块存量债如下：

| 码 | 存量（现测） | 翻 P1 的条件 |
|---|---|---|
| D95 | 829 项，主要是旧 `dict.dtype='text'` 与物理 `INTEGER`/`REAL` 矛盾（数值全存 TEXT 的旧账） | 折叠进 L2 清洗回填，逐列改 dtype |
| D96 | 56 / 80 个子库 `Σ clin.merged_n ≠ Σ src.rows(active)` | 每库重算 src.rows 与 merged_n 并留 dry-run 记录 |
| D98 | 180,002 格（中文业务值为主，`SCC` 51,634 / `OTHERS` 46,672 / `EC` 16,138） | 按列裁决「该列本就该中文」还是「命名/单位该外置」 |

试点 B（MM/zy_MM 重建）与 A（EC 重放）跑通后翻 P1；D95 归零、D96 差额清零、D98 有逐列豁免清单为过渡期终点。

### 律 5 不可决即问（六类停列）

命中任一类，**停该列**并做三件事：写 `qc(code='PENDING_REVIEW', status='open')`、在 `REVIEW-QUEUE.csv` 加一行、当轮问用户。禁止猜默认值、取中位、先到者胜、写 NULL 掩盖、按姓名合并。

1. 枚举值在词表里找不到对应英文；
2. 单位不可换算或换算系数随试剂变化；
3. 同一人同一变量两值不等（同人同变量，不是同人不同时点）；
4. 字段语义不明（不知道这一列代表什么）；
5. 时点不明（有值无日期、日期与检查不符、`period_month` 与 `observed_on` 矛盾）；
6. 列名与值语义不符（典型：列名是 `tp`，值是病理类型文本）。

## 契 3 dict 表结构（全局唯一）

```sql
CREATE TABLE dict (
  scope        TEXT NOT NULL,   -- 'stage' | 'family' | 'proj:<slug>'
  table_name   TEXT NOT NULL,
  column_name  TEXT NOT NULL,
  role         TEXT,            -- key / outcome / value / score / derived / id
  dtype        TEXT,            -- REAL / INTEGER / TEXT / DATE / enum
  aliases      TEXT,            -- 英文别名，竖线分隔；禁中文（律 1）
  unit         TEXT,
  unit_si      TEXT,
  enum_values  TEXT,            -- Male|Female|Missing
  canonical_id TEXT,            -- 对齐 lab-ref-ranges，如 lab.creatinine / lab.nlr
  cluster      TEXT,            -- v1 簇名，如 lab_biochem / derived
  full_name_en TEXT,            -- 全称权威；入口层见 meta.full_name
  decimals     INTEGER,         -- 0–2；整数项目 / 量表 0
  unit_old     TEXT,
  conversion   TEXT,
  conversion_source TEXT,
  status       TEXT,
  source       TEXT,            -- 'map:<slug>#<row>'
  missing_rule TEXT,            -- null / na / pending
  description  TEXT,
  added_on     TEXT,
  PRIMARY KEY (scope, table_name, column_name)
);
```

- `scope` 三级，解析优先级 `proj:<slug>` → `family` → `stage`。
- `stage` 放所有子库共有的骨架列（`clin` 11 个头列 + 15 个 `path_*`、`person` / `qc` / `src` 全列）。
- **扩展表与 CJK**：新增 canonical_item / item_alias / enum_set / enum_map / unit_conversion / extract_rule / extract_fixture / extract_override / ref_range；CJK 仅 extract 相关表，业务值仍 ASCII（律 1）；canonical_item 的口径见 `db-adjudication.md` §4。
- **enum_set 最少项**：sex=Male|Female|Missing、split=train|test、binary=Positive|Negative|Missing、smoking=Never|Former|Current|Missing。
- **可选暂存模块**：子库可另带提取暂存四表；建表与迁移口径见 `db-schema.md` 的「可选提取暂存模块」条，本文件不重复。
- 家族库不再有 `dict` 表；D88 / D89 / D95 与脚本读全局表（`DB5T_DICT`）；D88 仍 report-only。

## 契 4 每格可回溯

每个业务表行必须能指回源文件的具体格子：`src_id`（`src` 表主键）+ `src_row`（源行号，1 起）。

- 多行表头：还要能指到子列（`src_column` 记 `行1|行2`）。
- 人工勘误：原值永不改，clin 取最后修订版，指到该单元格；修订过程记 `qc(code='SUPERSEDED')` + 台账。
- 拼表 / 合并产生的行：`merged_n` 记来源行数，Σ`merged_n` = 源记录数（契 6）。

## 契 5 身份先于值

先建身份、再填值。顺序不可颠倒：身份聚类错，后面所有值都挂错人。

- 身份键只认 `id_number`（`kind` 白名单见 `db-schema-identity.md`）；姓名只进 `id.name`，不参与判重（D41）。
- 伪匿名编号不得当真名；9 段占位可多人共用，不判冲突。
- `id.sex` / `id.birth_date` 入库归一：`Male` / `Female` / `Missing`，日期 ISO；DB 存量 `M` / `F` / `U` 继续接受并映射记 `meta`；非 v1 值停列送审（D99，尚未机器化）。

**PHI 边界（硬）**：`{RAW}\<FAM>\_PHI\<FAM>db` 的 `id` / `id_number` 是库侧唯一允许放姓名、电话、身份证、地址的表。子工程根目录主数据里不进统计的工作单 `phi` 是 `My rule.md` §P1 写明的项目侧例外，不改变库侧落点；子库 `clin` / `_modules_*` / `qc` / `*_value` 一律零 PHI，跨表引用只用 `family_uid`。

## 契 6 计数守恒

收口时必须满足：`Σ clin.merged_n` = `Σ src.rows`（`src.status='active'` 的行）。
不等就是丢行或多行，先查清再收口，不许用「大致相等」放行。判据见 D96。

## 契 7 冲突一律停列

同一目标列的来源之间出现分歧（值不等、单位不同、编码不同、时点不同），不许在库内择一：

1. 该列停止回填；
2. `qc(code='PENDING_REVIEW', status='open', note=冲突摘要)`；
3. `REVIEW-QUEUE.csv` 一行：`review_id, family, slug, uid, column, src_a_src_id, src_a_row, src_a_value, src_b_src_id, src_b_row, src_b_value, rule, raised_at, resolution`；
4. 当轮问用户。

## 契 8 三类「没有」必须可分

| 情形 | `clin` 表现 | `missing_rule` |
|---|---|---|
| 未采集 | 该人无对应行 | — |
| 采了但缺 | 有行、该列 `NULL` | `null` |
| 不适用 | 有行、该列 `NULL` 且 `missing_rule='na'` | `na` |

禁止用 `0` / `未知` / `空字符串` 冒充缺失。插补只在分析层做，库内不填。

入口层定性列缺值写字面 `Missing`、数值列留空 / NULL，一列一域；`Missing` 是枚举一级，不得当 NULL 或与 NULL 混用；`map.csv` 的源侧缺值标记只用于数值列，不把定性 `Missing` 判成 NULL。

## 契 9 时点模型

`meta.period_unit` 三值，建库时必填：

| 值 | 含义 | 判据 |
|---|---|---|
| `singleton` | 单一时点（默认） | 一人一行 |
| `followup_6m` | 随访，间隔 ≥6 个月 | 相邻两次 `period_month` 月差 ≥6；首次基线可任意 |
| `peri_op` | 术前 / 术后 | 一人最多两行，`visit_kind` ∈ `preop` / `postop`，按 `observed_on` 排序 |

- **不设同月多次检查**：同一人同一月出现两行 → 停列送审，不许自行合并。
- `visit_kind` ∈ `single` / `preop` / `postop` / `followup`；`visit_no` 为随访序号（1 起）。
- `month_ix` 停用（保留列但不再写入语义）；`period_source` ∈ `exact` / `approx` / `unknown`。
- **多时点白名单写死**：仅 `SCH/js_SCH`、`PAH/lxf_PAH` 可走 `followup_6m`；`zjl_RDL` 数据不动，只在 `meta` 记例外位（只报数、不判 P0）。其它库不得自行写 `multi_visit_exempt=1`。
- 新库时点模型与现行 D29 的 `unit ∈ {1,3,6}` 并存，至门禁另批升级。

## 契 10 目录契约

目标态（已搬盘、已建 `dict.db`；论文实体改挂仍待另点名）：

```
_DataBase\
├─ dict.db                    ← 全局字典（唯一；`Family` 容器层已退役）
├─ <FAM>\
│  ├─ _PHI\<FAM>db         ← 身份：id / id_number / ref_project / 既有 ref_* / meta；不留 dict
│  ├─ __zip\<leaf>\        ← 源压缩包（双下划线，不改名）
│  ├─ __zip\thesis\<slug>\ ← 论文原件目标落点（勿再新建 _thesis）
│  └─ <slug>\               ← 子工程叶：<slug>db（clin / person / qc / src / _modules_* / *_value）+ 收工件 paper\
├─ …共 31 个家族
└─ _lab\                      ← 不再新建 _work 类工作区；_grants / _reviews / _teach / _med 已移入 _Library
```

- 家族库与子库文件名必须等于所在目录名 + `db`。
- 勿再新建 `_thesis`；论文目标落点 `__zip\thesis\<slug>\`；实体改挂待另点名。
- 非家族目录 `_lab` 留 `_DataBase` 根；`_grants` / `_reviews` / `_teach` / `_med` 已移入 `{lib_root}`；`Family` 容器层已退役，勿重建。
- `__zip` 下普通叶仍 ≤2 层（`__zip\<leaf>\<文件>`）；`__zip\thesis\<slug>\<文件>` 是学位支例外。
- 自 `_DataBase` 起：家族深 1，叶深 2，子库文件深 3（`Family` 容器层已退役）。现行盘面已迁入 `{RAW}\<family>\`。
- 叶库预置官方模态空桩（白名单 7 对：`_modules_<mod>` + `<mod>_value`，即使现行工作簿空席不垫）；白名单外的特征域须成对追加，禁止多模态共用一张长表。不要把「库里已有某模态宽表」读成「这份工作簿有该模态数据」。

## 契 11 入库判据（数据清洗裁定）

本节正文 → `db-adjudication.md`（入库判据 / 数据清洗裁定）。
