---
name: db-gates-data
description: L1 子页：库门禁码表 D87–D107（D93–D105 多为 report-only；D76–D86 判级以 gates.py 为准）。
up: My rule.md §5
generated: false
---

# 库门禁码表（数据标准段）
- 管：D87–D107 的码表口径（含数据标准 v1 新增的 D100–D106 与行序门 D107）；D1–D75 见 `db-gates.md`。
- 边界：表结构见 `db-schema.md`；身份表见 `db-schema-identity.md`；清洗见 `db-adjudication.md`；机器判级以脚本为准。

### 库门禁码表（D87–D107；D76–D86 判级以 `gates.py` 为准）

| 码 | 名称 | 判级 | 判据摘要 |
|---|---|---|---|
| D87 | `id` / `clin` 结构指纹 | P1（先 report-only） | 指纹是**列名 + 列序**，不是行数：`id` 24 列、`clin` 头 11 列按名按序逐字比对（`SELECT name FROM pragma_table_info`），`clin.schema_block` 须为 `clin-v2`。列序不符即「物理序没重建」，靠 `ADD COLUMN` 加出来的库一律中招 |
| D88 | `dict` 覆盖与登记完整 | P1 | `id` / `clin` / `_modules_*` 每列须有全局 `dict` 行且 `full_name_en` 非空（入口层 `meta.full_name`）；定性列须有 `value_map`，数值列须有 `unit`。`clin` 一个 176 列的库只登记 30 行是常态，判据按「列 − 已登记」报数，不按比例 |
| D89 | 列名缩写合规 | P1 | 正则 `^[a-z][a-z0-9_]{1,30}$`；命中中文 / 大写 / `_\d+$` 后缀族 / SQL 保留字即报；`*_raw` 无 `*_canon` 配套只报数。缩写须在 `dict.full_name_en` 给全称（入口层 `meta.full_name`），不靠猜 |
| D90 | 空值不挪位 | P2（`subject_label` 越界升 P1） | 统计占位词（`无` / `/` / `-` / `NA` / `?` / `0` 填充）与真 NULL 并存即报；`id.subject_label` 出现迁移后新写的号码或姓名升 P1。**空与「填了个占位词」在库里同形**，与 D44 / D52 同一类陷阱 |
| D91 | 病理长文本不得入 `clin` | P2 | 除 `path_dx` / `path_other` / `ihc_panel_raw` 外，`clin` 任一 TEXT 列 max 长度 >200 即报；`path_dx` >1000 字须有 `qc(PATH_DX_LONG)`。只报数：先把长列点出来，再决定拆哪一列 |
| D92 | 入表清洗残留 | P2 | 值内嵌单位（`\d+\s*(mm|cm|%)`）、`值+单位` 与 `号+名` 拼接串、全角数字、`#VALUE!` / `#N/A` 公式残值、行内换行、首尾空白；逐列报数。实测 `lvsi0` 里 108 个 `#VALUE!` 与 `g分级` 的 `I/高/1/0` 混装都属此类 |
| D93 | 参考区间软门 | 只报数（尚未机器化） | 对 `ri_normal` 软判：`OUT_OF_RI` / `UNIT_SUSPECT` / `IMPLAUSIBLE`。单侧区间不得判单位。基线不是失败阈值：121 列 pass 27 / OUT_OF_RI 61 / IMPLAUSIBLE 5 列 71 值。 |
| D94 | qc.code 受控 | report-only | `qc.code` 须在 `{CODES}\tools\db-library\db5t\qc_codes.tsv`（code/severity/meaning/since）登记。词表落地 **189 码**（首版 42 基础上，从退役库 190 个历史码里挑入 147）；另 `qc_codes_retired.tsv` 记 11 个被新码取代（`superseded_by`）与 16 个一次性历史码（`status=retired`，样例保留）。未登记码只报数、不判级（翻 P1 前先把码补齐）；新增码先登记再写库 → `db-adjudication.md` §1.3。 |
| D95 | dict 覆盖契约 | P1（默认 report-only，`--strict` 转 P1） | 物理列（除 `meta` / `dict`）须在 `{RAW}\dict.db` 有行；`dtype` 与存储域不矛盾；scope 解析顺序见 `db-build-contract.md` 契 3。 |
| D96 | 计数守恒 | P1（默认 report-only，`--strict` 转 P1） | `Σ clin.merged_n = Σ src.rows`（`src.status='active'`）。 |
| D97 | 列格式纯度 | 尚未机器化 / report-only | 按域判混合；禁 `typeof` 四类占比（曾误报 32 列）。基线：真混合 0 列。 |
| D98 | 命名与外置单位 | P1（默认 report-only，`--strict` 转 P1） | 标识与业务字符串须 ASCII（律 1）；列名不得内嵌单位。基线：中文列名 379、大写 124、单位内嵌 194、值内糊单位 4 处（见契约）。 |
| D99 | 枚举值域 | 尚未机器化 / report-only | 取值须落在 dict `enum_values`；入口层 Sex=Male/Female/Missing，DB 存量 M/F/U 接受并映射记 `meta`。基线：`id.sex` 41,060 NULL 且 8 种写法混装，入库时归一。 |
| D100 | 7-sheet 合同 | P1（默认 report-only，`--strict` 转 P1） | 新建工作簿 sheet 集为 `cln` / `rad` / `qc` / `icc` / `meta` / `phi` / `changelog`（小写）；历史项目不批量迁移。 |
| D101 | phi 读取与暴露 | P0 | `phi` 不进 `settings.ini`、console、preview、导出、分析读取；回执不得含 `phi` 值；外发/投稿 xlsx 须剥离 `phi` 工作单。 |
| D102 | meta ↔ OUTCOME_COLS | P1（默认 report-only，`--strict` 转 P1） | 有 v1 `meta`（表头含 `scope` / `name` / `outcome_candidate`）时，`OUTCOME_COLS` 每列须在 `meta` 的 `scope=column` 行且 `outcome_candidate=true`；无 / 旧 `meta` 豁免。 |
| D103 | 抽取暂存与 fixture | P1（默认 report-only，`--strict` 转 P1） | 抽取只写 `extract_run` / `extract_hit` / `extract_review`；未复核不得写 `cln`；每条 active 规则须 ≥1 正例 + ≥1 反例 fixture。 |
| D104 | 分析层 >50% 丢列留痕 | P1（默认 report-only，`--strict` 转 P1） | 分析入口层严格 >50% 缺失列须有列名 + 缺失率回执（流水线 `ref/qc_missingness_drop.json`，不得改写输入工作簿；release / QC 步骤镜像进工作簿 `meta` / `qc`；`cox_source` 同口径弃列）；保护 ID / Split / Group / 结局 / 时间；源库保留。 |
| D105 | CJK 范围 | P1（默认 report-only，`--strict` 转 P1） | 业务值 ASCII；CJK 仅 extract 相关表（alias / pattern / enum 源值 / fixture 文本）。 |
| D106 | 同表工作单分片 | P1 | 同一 target table 的工作簿 sheet 最多 5 张（不分表名改单绕限）；整簿不设上限。 |
| D107 | 入库行序冻结 | P1（默认 report-only，`--strict` 转 P1） | 5t 子库 `clin` / `person` 入库时按「姓名」排一次后行序冻结；`meta.row_order.<table>` 记基线（JSON：主键列 `keys` + 行数 `n` + 主键序列 `seq`，由 `row_order.py` 在入库 / 重排后写入）。门禁按 rowid 序取当前主键序列：基线须是当前序列的前缀（只允许尾部追加）；重排、中插、删行、改主键列一律报。无基线只报「未登记」，不判级。owner 点名的重排须先留前后快照 + changelog + 下游重跑清单，再重记基线。 |

- **机器点**：`D23`–`D107` 的 5t 实现落 `{CODES}\tools\db-library\db5t\gates.py`（跨库项用只读 `ATTACH` / `file:?mode=ro` 打开家族库），判据用的 SCHEMA / 全局 dict 由 `db5t\paths.py` 解析（`DB5T_BATCH` / `DB5T_ROOT` / `DB5T_SCHEMA` / `DB5T_DICT`）；`D100`–`D105` 可用 `validate_data_gates.py` 出 JSON 回执 + exit code（`--strict` 才阻断 P1）。**文档编号与代码输出必须逐条对应**（已入 `gates.py` 的码）。
  `D95` / `D96` / `D98` 代码已入，判级为 P1 但**默认 report-only**（输出 `· 待修(report-only)`，`--strict` 或 `DB5T_GATES_STRICT=1` 才写 `!! P1`），过渡期与翻级条件见 `db-build-contract.md`「过渡期口径」；`D93` / `D94` / `D97` / `D99` 恒 report-only，不是已生效 P1。`D100` / `D102` / `D103` / `D104` / `D105` 默认 report-only、`--strict` 转 P1，`D101` 为 P0 阻断；`D106` 同表分片为 P1 照常报；均以当前脚本实现为准，不写未实现的机器化。
  `D107` 入库行序冻结默认 report-only、`--strict` 转 P1；基线由 `db5t\row_order.py` 写（缺省 dry-run，`--apply` 才写 `meta.row_order.<table>`），未登记基线只报数不判级。
- **`D76`–`D86` 未入表**：`D76`–`D79`（模块派生句 / 旧库迁移句）、`D80`（PHI 拼接串）、`D81`、`D82`（`dict.source` 债）已在 `gates.py` 实现并出报告，本表只记到这里；新码从 `D87` 起编，**不回填** `D76`–`D86` 行，免得文档与脚本各写一套口径。
- **判级**：P0 阻断（退出码 1），P1 应修，P2 提示；同一问题按最高级只报一次。

- **建库工程约束**（改门禁或写 build 时逐条对照）→ `db-adjudication.md`。
