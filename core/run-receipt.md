---
name: run-receipt
description: L1 专题：统一运行回执字段（任务 / 细 ID / 代码版本 / 配置哈希 / 随机种子 / 输入数据版本 / 产物清单）；第一阶段只记录。
up: My rule.md §6
---
# 运行回执（记录规范 v0.1）
- 管：正式跑数、建库、出图后，一份回执说明「谁、用什么代码与配置、吃什么输入、产出什么」。
- 不管：门禁与阻断（第一阶段不加门）、库结构（→ `db-library-layout.md`）、交付落点（→ `zone-projects.md`「文件落点」）。
- 原则：只记录事实；拿不到的字段留 `null` 并写 `note`，不猜、不补造。

## 1 字段
| 字段 | 必填 | 内容 |
|---|---|---|
| `task` | 是 | 任务短名或子工程 slug |
| `fine_ids` | 是 | 本次调用的细 ID 列表（无则空数组） |
| `codes.version` / `codes.commit` / `codes.modules_dir` / `codes.canonical` | 是 | 取自 `modules.provenance` 的代码版本与 commit |
| `config.path` / `config.sha256` | 是 | 本次 `ref\settings.ini`（或实际配置件）与 sha256 |
| `config.keys` | 是 | 影响结果的键值快照（至少 `SEED` / `TRAIN_RATIO` / `SPLIT_COL` / `VAL_MODE`） |
| `seed.value` / `seed.source` | 是 | 随机种子数值与来源（配置键 / 代码默认 / 未设） |
| `inputs[]` | 是 | `path` + `sha256` + `rows`（表）或 `bytes`（文件） |
| `outputs[]` | 是 | `path` + `sha256` + `bytes` + `kind`（表 / 图 / 报告 / 库） |
| `env` | 否 | Python 版本与关键包版本 |
| `started_at` / `finished_at` | 是 | Asia/Shanghai ISO 8601 |
| `status` | 是 | `ok` / `partial` / `failed` + 一句原因 |

## 2 落点与命名
- 一次运行一份：`run-receipt-<YYYYMMDD-HHMMSS>.json`，放该次结果所在阶段夹；无结果夹时放子工程 `ref\pipeline\`。
- 只有一份时可直接叫 `run-receipt.json`；多次运行按时间戳并存，不覆盖。
- 回执是记录，不是第二份结果：产物仍以正式结果件为准。

## 3 与 `provenance` 的分工
- `modules.provenance` 负责代码侧事实（source / modules_dir / codes.root / version / commit / canonical）。
- 回执负责把代码事实与本次配置、种子、输入、产物绑定；两者冲突时以回执所记的本次运行文件为准，并记 `note`。

## 4 第一阶段边界
- 只记录：脚本或席位写出回执即可，不因缺字段阻断运行，不新开失败门。
- 字段增删或升级为门禁，须城城点头后另改；本页不预设门禁编号。
