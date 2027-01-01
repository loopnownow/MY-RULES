---
name: zone-del
description: L1 专题：{DEL} 分流档（含 _keep-do-not-purge）、落 harvested 前三查、活依赖、新建禁区（N1）、旧稿落点（X2）、永不自动清名单。
up: My rule.md §5
owns: [X2, N1]
---

# {DEL} 区
- 管：`{DEL}` 分流档怎么落、落 `harvested` 前三查、活依赖怎么解、新建禁区（§N1）、旧稿与中间件落点（§X2）、永不自动清名单。
- 管理权：内容、结构与 QC 归 Bai（park / 勿清空 / 仅主人清空）。→ `execution.md`「库管理 / 座位分层」。
- 不管：harvest 方法与对象（→ `zone-docs.md`）、编辑授权（→ `My rule.md` §2）、扫描实现（→ `{doc_root}\_test\cleanup_scan.py`）、何时清（→ `QC.md` §5）。

# 1 `{DEL}` 分流档
| 档 | 判据 | 可弃度 | 处置 |
|---|---|---|---|
| `park` | 未定归属、待分流的旧件 | 可弃 | 定期清，或按 `zone-docs.md` §1（H1–H4）分流 |
| `harvest-park` | 可能抽出 how-to 的批次 | 条件可弃 | 先吸收再抽完即搬：吸收进技能或资料库后再把轮次夹迁 `harvested\rounds\`；待定留在本档；promote 仍只更新台账与去向；不得清空 `{DEL}` |
| `harvested` | 已抽完 / 不需要抽的剩余件 | 可弃 | 达保留期由城城手动清 |
| `_keep-do-not-purge` | 须保留的唯一副本，不得当收获剩余件丢进 `harvested` | 不可弃（除非主人点名删除） | 不进定期清；只由主人清空或逐项点名 |

- 分流档一律**平铺**在 `{DEL}` 根下，不再新增可弃度层级；旧路径映射见 `aliases.yaml`。harvest 轮次夹是档下的分类目录，不是新的可弃度档。
- **harvest 剩余件**：一次 harvest 之后应进 `{DEL}` 的剩余件一律落 `harvested`，含原可进 `_by-project` 或 `harvest-park` 的收尾件；非 harvest 的 park / harvest-park 落点不变，但分流完成后见下条。
- **分流后工作层应空**：按本条分流之后，除 `harvested` 与 `_keep-do-not-purge` 外，其余夹（含 `_by-function`、`_by-project`、`_work`、`gates`、`harvest-park` 等）不应再有文件；空目录可留作容器。本条是分流口径，不是删除 `harvested` / `_keep-do-not-purge` 的授权，也不是清空整个 `{DEL}` 的授权。已空的 `harvested` 不得自行恢复，除非主人当轮重新点名。
- **抽完即搬（先吸收再搬），promote 不是夹迁**：抽取与纳入质控本身不够迁夹。须先吸收进技能或 `{doc_root}`（仍须主人说「进skills」或「进库」/「放 _Library」，或批准规则 / 代码去向），再把轮次夹从 `{DEL}\harvest-park\rounds\<round>\` 移 `{DEL}\harvested\rounds\<round>\`。待定件判类口径 → `zone-docs.md` §3；`_keep-do-not-purge` 侧与 H1 吸收口径 → 同文件 §1。promote 只更新 `{doc_root}\_harvest\LEDGER.tsv` 与去向；不得清空 `{DEL}`，也不得搬其他树，更不得把别的树的 closeout 当成 harvest 步骤。
- **禁止活指针引用 `{DEL}`**：不得留 junction / link / 写死路径指向 `{DEL}` 内文件（含 `harvested` 与 `_keep-do-not-purge`；实例：DSH profile `link:` 项指向 `.Del\_by-function\…\bundle`）。代码、技能与规则里的默认活路径不得落在 `{DEL}`。建库工具的稳定活根是 `{RAW}\.lab\db-runtime`（可用环境变量 `DB_RUNTIME` 覆盖）；史证不得把 `{DEL}` 写成现行默认。落 `harvested` 前须先改写活引用（见 §2、§3）。
- **只能主人清空**：`{DEL}`（含就地 `_Del`）只能由主人手动清空；执行方不得清空、批量删除或「压缩后删除」。主人逐项点名删除时，须先备份台账与报告。
- **空目录**：确认目录内文件已全部落位、文件数为 0 后，才可移除该空目录。
- **大数据盘就地隔离**：影像 / 数据盘上的淘汰件落该盘自己的 `_Del\_by-function\<批次>\`，不跨盘复制到系统盘 `{DEL}`；该 `_Del` 同样只能主人清空。不把外机盘符写进本仓。

# 2 落 `harvested` 前三查
1. **无活引用**：grep 字面路径、`DEL_ROOT`、`DEFAULT_BATCH`、`--del-root`、`link:`，确认无命中。
2. **依赖已改写**：改指向后复测；不能改的复制到稳定位置，原件再清。处理顺序见 §3。
3. **台账已记**：sha256、原路径、去向、日期。

# 3 活依赖
- 定义：脚本 / 配置按写死路径读 `{DEL}` 内文件，或 DSH / Cline 的 `link:` 指向 `{DEL}`。
- 处理顺序：改指向 → 复制到稳定位置并改引用 → 瘦身保留（去大件留入口）→ 都不行则**不搬**。
- 建库工具默认改写到 `{RAW}\.lab\db-runtime`（盐文件只复制、不进仓、不打印）。合入前不搬原夹。
- 记忆点位：`My rule.md` §2 新建禁区、本文件 §1 禁活指针、`QC.md` §5 清理扫描。

# 4 新建禁区
**§N1** **新建**（本条为定义；所有写盘另须 §W1）：
1. 一次性 park 件（备注、digest、笔记、交接稿、用完即弃的小脚本）默认仍可新建在 `{DEL}` 的 `_by-project\` / `_by-function\`。这些是 park 写入，不是代码或技能的默认活路径；分流完成后按 §1 把剩余件迁走，工作层应空。
2. 显式例外：bot 记忆导出（`{mem_root}\`）、子工程 `ref\tmp\`、`zone-projects.md`「文件落点」所列的当轮点名交付落点（含子工程根与 `ref\` 各子夹）、用户当轮明确同意的其他路径，以及建库工具活根 `{RAW}\.lab\db-runtime`（盐、gates、replay、批次 `_work` / 快照 / 新批次，不得再把这些默认写进 `{DEL}`）。
   例外只开放新建路径，不构成编辑许可。不得把未点名的文件写到子工程根。
   一次性脚本 / 小补丁只落 `{DEL}` 或上述工具活根，不进主目录、`.grok\tmp`、课题根。
3. **改已有文件同问**：`{RULES}` / `{SKILLS}` / `{doc_root}\_harvest\*` / `{mem_root}\*` / 子工程已有稿（含 Track Changes）都不是自由编辑区。
4. `{doc_root}` 默认禁 mkdir；唯一例外是用户当轮明确同意。目录名 ASCII 英文。
5. ACCEPT 备注、digest、by-fine-id lane、笔记只落 `{DEL}`；子工程内旧版稿与中间件落点 → §X2。
6. 优先 patch 已有文件；不新建 `ACCEPT.md`；不在课题根 / 主目录新建未点名的文件。
7. 用户点名的终稿落点仍按 `zone-projects.md`「文件落点」（优先改已有终稿）；该落点属于第 2 条第三类例外。

# 5 **§X2** 旧稿与中间件落点
- 子工程内的旧版稿与中间件 → `ref\tmp\`，保相对路径，不进 `{DEL}`。
- 离开子工程的清理件和无子工程的一次性件 → `{DEL}` 的 `_by-project` / `_by-function`，保相对路径；分流后再按 §1 迁入 `harvested` 或 `_keep-do-not-purge`。
- 任何情形都不静默永久删除（§X1）。过后把子工程内旧件清出 `ref\tmp\`、移入 `{DEL}`，须当轮先问。

# 6 永不自动清名单
`{doc_root}` 清理时下列对象属 C 档，永不自动清：`{lib_root}`、期刊池、批件、`{mem_root}`、harvest 台账。何时清与扫描实现 → `QC.md` §5。

# 7 位置授权矩阵
本表只回答「这个位置允许做什么」；所有写盘另须 `My rule.md` §W1，本表不构成编辑或删除许可。

| 位置 | 新建 | 编辑已有 | 移动 / 覆盖 | 删除 |
|---|---|---|---|---|
| `{DEL}` | 允许（默认唯一落点） | 须当轮点名 | 移入须当轮点名 | 禁止；只由主人手动清空 |
| 子工程 `ref\tmp\` | 允许（常设例外） | 须当轮点名 | 须当轮点名 | 禁止；移入 `{DEL}` 须当轮先问（§X2） |
| `{mem_root}\` | 允许（bot 记忆导出） | 须当轮点名 | 须当轮点名 | 禁止 |
| `{doc_root}` 其余 | 禁止，除非当轮点名「放 _Library」或用户当轮明确同意；默认禁 mkdir | 须当轮点名 | 须当轮点名 | 禁止 |
| 子工程根与 `ref\` 其余子夹 | 仅限 `zone-projects.md`「文件落点」所列交付，且须当轮点名 | 须当轮点名 | 须当轮点名；把原件移出子工程根须先同意 | 禁止 |
| `.docx` / `.pdf` 稿件 | 无稿不造空件（§M4） | 须当轮点名；只许 Track Changes 增量（§M1） | 覆盖禁止；回滚须当轮点名（§M3） | 禁止 |
| `{RAW}` | 默认只读，`_index.csv` / `_index-nonpaper.csv` 与 `_diseases.csv` 除外；其余须当轮点名 | 须当轮点名 | 须当轮点名 | 禁止 |
| `{RULES}`、`{SKILLS}` | 只读 | 只读 | 只读 | 只读；变更走 PR（§S1、§S2） |
| `{CODES}` | 允许写代码；`{code_modules}` 增改移须城城本人批准，并先列出详细条目 | 同左 | 同左 | 禁止 |
