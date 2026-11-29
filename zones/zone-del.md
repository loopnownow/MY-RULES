---
name: zone-del
description: L1 专题：{DEL} 三档、落 harvested 前三查、活依赖、新建禁区（N1）、旧稿落点（X2）、永不自动清名单。
up: My rule.md §5
owns: [X2, N1]
---

# {DEL} 区
- 管：`{DEL}` 三档怎么落、落 `harvested` 前三查、活依赖怎么解、新建禁区（§N1）、旧稿与中间件落点（§X2）、永不自动清名单。
- 管理权：内容、结构与 QC 归 Bai（park / 勿清空 / 仅主人清空）。→ `My rule.md` §7。
- 不管：harvest 方法与对象（→ `zone-docs.md`）、编辑授权（→ `My rule.md` §2）、扫描实现（→ `{doc_root}\test\cleanup_scan.py`）、何时清（→ `QC.md` §5）。

# 1 `{DEL}` 三档
| 档 | 判据 | 可弃度 | 处置 |
|---|---|---|---|
| `park` | 未定归属、待分流的旧件 | 可弃 | 定期清，或按 `zone-docs.md` §1（H1–H4）分流 |
| `harvest-park` | 可能抽出 how-to 的批次 | 条件可弃 | promote 只更新台账与去向；夹迁 `harvested` 是 closeout，须主人点名或主人自己清 `{DEL}` |
| `harvested` | 已抽完 / 不需要抽的剩余件 | 可弃 | 达保留期由城城手动清 |

- 三档一律**平铺**，不再新增层级；旧档名映射见 `aliases.yaml`（`kind: del_tier`）。harvest 轮次夹是三档下的分类目录，不是新的可弃度档。
- **harvest 剩余件**：一次 harvest 之后应进 `{DEL}` 的剩余件一律落 `harvested`，含原可进 `_by-project` 或 `harvest-park` 的收尾件；非 harvest 的三档落点不变。
- **promote 不是夹迁**：promote 只更新 `{doc_root}\harvest\LEDGER.tsv` 与去向，不自动把轮次夹移出 `{DEL}\harvest-park\rounds\`。把该夹移 `{DEL}\harvested\rounds\<round>\` 是 closeout，须主人点名或主人自己清 `{DEL}`；执行方不得自动搬字节。待定 ≠ H2：有可复用做法但无现行 fine id 的，记待定，不因缺细 ID 判 H2 丢掉。
- **禁止活指针引用 `{DEL}`**：不得留 junction / link / 写死路径指向 `{DEL}` 内文件（实例：DSH profile `link:` 项指向 `.Del\_by-function\…\bundle`）。
- **只能主人清空**：`{DEL}`（含就地 `_Del`）只能由主人手动清空；执行方不得清空、批量删除或「压缩后删除」。主人逐项点名删除时，须先备份台账与报告。
- **空目录**：确认目录内文件已全部落位、文件数为 0 后，才可移除该空目录。
- **大数据盘就地隔离**：影像 / 数据盘上的淘汰件落该盘自己的 `_Del\_by-function\<批次>\`，不跨盘复制到系统盘 `{DEL}`；该 `_Del` 同样只能主人清空。不把外机盘符写进本仓。

# 2 落 `harvested` 前三查
1. **无活引用**：grep 字面路径、`DEL_ROOT`、`DEFAULT_BATCH`、`--del-root`、`link:`，确认无命中。
2. **依赖已改写**：改指向后复测；不能改的复制到稳定位置，原件再清。
3. **台账已记**：sha256、原路径、去向、日期。

# 3 活依赖
- 定义：脚本 / 配置按写死路径读 `{DEL}` 内文件，或 DSH / Cline 的 `link:` 指向 `{DEL}`。
- 处理顺序：改指向 → 复制到稳定位置并改引用 → 瘦身保留（去大件留入口）→ 都不行则**不搬**。
- 记忆点位：`My rule.md` §2 新建禁区、本文件 §1 禁活指针、`QC.md` §5 清理扫描。

# 4 新建禁区
**§N1** **新建**（本条为定义；所有写盘另须 §W1）：
1. 全部新建默认只许 `{DEL}` 的 `_by-project\` / `_by-function\`。
2. 显式例外四类：bot 记忆导出（`{mem_root}\`）、子工程 `ref\tmp\`、`My rule.md` §3 落点表所列的当轮点名交付落点（含子工程根与 `ref\` 各子夹）、用户当轮明确同意的其他路径。
   例外只开放新建路径，不构成编辑许可。不得把未点名的文件写到子工程根。
   一次性脚本 / 小补丁只落 `{DEL}`，不进主目录、`.grok\tmp`、课题根。
3. **改已有文件同问**：`{RULES}` / `{SKILLS}` / `{doc_root}\harvest\*` / `{mem_root}\*` / 子工程已有稿（含 Track Changes）都不是自由编辑区。
4. `{doc_root}` 默认禁 mkdir；唯一例外是用户当轮明确同意。目录名 ASCII 英文。
5. ACCEPT 备注、digest、by-fine-id lane、笔记只落 `{DEL}`；子工程内旧版稿与中间件落点 → §X2。
6. 优先 patch 已有文件；不新建 `ACCEPT.md`；不在课题根 / 主目录新建未点名的文件。
7. 用户点名的终稿落点仍按 `My rule.md` §3（优先改已有终稿）；该落点属于第 2 条第三类例外。

# 5 **§X2** 旧稿与中间件落点
- 子工程内的旧版稿与中间件 → `ref\tmp\`，保相对路径，不进 `{DEL}`。
- 离开子工程的清理件和无子工程的一次性件 → `{DEL}` 的 `_by-project` / `_by-function`，保相对路径。
- 任何情形都不静默永久删除（§X1）。过后把子工程内旧件清出 `ref\tmp\`、移入 `{DEL}`，须当轮先问。

# 6 永不自动清名单
`{doc_root}` 清理时下列对象属 C 档，永不自动清：`{lib_root}`、期刊池、批件、`{mem_root}`、harvest 台账。何时清与扫描实现 → `QC.md` §5。
