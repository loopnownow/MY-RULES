---
name: run-receipt
description: L1 专题：统一运行回执字段（任务 / 细 ID / 代码版本 / 配置哈希 / 随机种子 / 输入数据版本 / 产物清单）与运行时门禁。
up: My rule.md §6
---
# 运行回执（记录规范 v0.2 · 已启门禁）
- 管：正式跑数、建库、出图后，一份回执说明「谁、用什么代码与配置、吃什么输入、产出什么」；以及回执不完整时判本次运行失败。
- 不管：库结构（→ `db-library-layout.md`）、交付落点（→ `zone-projects.md`「文件落点」）、规则仓静态门（→ `QC.md`）。
- 原则：只记录事实；拿不到的字段留 `null` 并在 `note` 写原因，不猜、不补造。

## 1 字段
| 字段 | 必填 | 内容 |
|---|---|---|
| `task` | 是 | 任务短名或子工程 slug |
| `fine_ids` | 是 | 本次调用的细 ID 列表（无则空数组） |
| `codes.version` / `codes.commit` / `codes.modules_dir` / `codes.canonical` | 是 | 取自 `modules.provenance` 的代码版本与 commit；`commit` 允许 `null`（无 git） |
| `config.path` / `config.sha256` | 是 | 本次 `ref\settings.ini`（或实际配置件）与 sha256 |
| `config.keys` | 是 | 影响结果的键值快照（至少 `SEED` / `TRAIN_RATIO` / `SPLIT_COL` / `VAL_MODE`） |
| `seed.value` / `seed.source` | 是 | 随机种子数值与来源（配置键 / 代码默认 / 未设）；`value` 可为 `null`，`source` 必须有值 |
| `inputs[]` | 是 | `path` + `sha256` + `rows`（表）或 `bytes`（文件）；文件不在时可写 `null`，但须带 `note` |
| `outputs[]` | 是 | `path` + `sha256` + `bytes` + `kind`（表 / 图 / 报告 / 库）；`status=ok` 时不得为空 |
| `env` | 否 | Python 版本与关键包版本 |
| `started_at` / `finished_at` | 是 | Asia/Shanghai ISO 8601 |
| `status` | 是 | `ok` / `partial` / `failed` + 一句原因（`status_reason`） |

## 2 落点与命名
- 一次运行一份：`run-receipt-<YYYYMMDD-HHMMSS>.json`。
- 只有唯一结果夹时写进该结果夹；多结局 / 多配对（多个结果夹）或无结果夹时写子工程 `ref\pipeline\`——一份回执要能同时覆盖多个 outcome，故不按结局拆文件。
- 结果夹不可写时退回 `ref\pipeline\`，不让回执静默消失；多处都写不出即判失败（§4）。
- 只有一份时可直接叫 `run-receipt.json`；多次运行按时间戳并存，不覆盖。
- 回执是记录，不是第二份结果：产物仍以正式结果件为准。

## 3 与 `provenance` 的分工
- `modules.provenance` 负责代码侧事实（source / modules_dir / codes.root / version / commit / canonical）。
- 回执负责把代码事实与本次配置、种子、输入、产物绑定；两者冲突时以回执所记的本次运行文件为准，并记 `note`。

## 4 门禁（v0.2）
- **执行方**：MY-CODES `modules\receipt.py` 的 `validate_receipt()`；`main()` 用 `gate_exit_code()` 把缺字段并进进程退出码。规则仓不跑运行时判据。
- **判据（缺即失败）**：`task`；`codes.version` / `codes.modules_dir` / `codes.canonical`；`config.path` / `config.sha256` / `config.keys` 四键齐全；`seed.source`；`inputs` 非空且每项有 `path` 且（`sha256` 或 `note`）；`status` 属 `ok` / `partial` / `failed`；`status=ok` 时 `outputs` 非空；`started_at` / `finished_at`。
- **允许 `null`**：`codes.commit`、`seed.value`、`inputs[].rows` / `inputs[].bytes`（取不到时）。这些不算缺字段，但 `note` 必须写清原因。
- **失败语义**：本次运行判失败，进程退出码至少 1；回执照写（记录事实优先），日志打印 `⚠ run-receipt INCOMPLETE（v0.2 门禁）: <字段清单>`。
- **回执模块自身异常**同样判失败：宁可红，不可静默丢账。
- `--dry-run` 不写回执，也不判门。
- 判据增删须主人点头后另改本页。本门**不进 `QC.md` 的 R1–R17**：规则仓只读静态文件，判不了运行时回执；QC 侧只做人门复核（回执是否在、字段是否齐）。
