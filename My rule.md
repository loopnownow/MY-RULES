---
name: My rule
description: L0 常驻层：裁决顺序、硬闸、授权矩阵、交付落点、路由第一跳、QC。
routes: [workspace-layout.md, retired-paths.md, zone-del.md, zone-database.md, db-library-layout.md, db-schema.md, db-build-contract.md, db-gates.md, db-adjudication.md, zone-docs.md, library-taxonomy.md, zone-projects.md, project-ref-layout.md, manuscript-docx.md, project-fact-lookup.md, execution.md, network-security.md, skills.md, local-overlay.md, run-receipt.md, QC.md, README.md]
owns: [W1, W2, W3, W4, W5, X1, P1, S1, S2]
---

# 0 阅读顺序与层级契约
- 本文件 = **L0 常驻层**，每次开工必读。细则按 §5 路由读 L1 专题；做法按派单挂到 MY-SKILLS（L2）。
- **课题事实：** 开工、改稿、内审须先查 `project-fact-lookup.md`（通讯作者、伦理号、扫描序列、实验室范围）；挂载不等于已查。
- 层级契约：L0 只写裁决、授权、落点、路由、门；L1 只写「放哪 / 什么算对 / 何时停」；L2 不碰授权、落点、网络、PR、别名、路由。L1 只能收紧硬闸，不能放宽。
- 生效对象：Aitor、子代理、本机 DSH、Cline、Cloud Agent，一律遵守，无例外、无需再问。云端 prompt 必须写明 `{RULES}`；Skills 按本次任务写入。云端 = Grok Bot 的 box；本地 = 城城本机（盘面见 §4），勿对调。
- 工作区只有一层 → `workspace-layout.md`。
- 席位分工与一任务一执行方 → `execution.md`。
- 库管理 / 座位分层 → §7。

# 1 裁决与硬闸
## 1.1 裁决顺序
用户当轮 > 硬闸 > L1 领域契约 > 本文件一般条款 > 子工程内约定 > 技能默认写法。只有用户当轮能放宽硬闸；L1 更具体，可以压 L0 的一般条款，但压不了硬闸。
- 多机位可另设本机覆盖层：只收紧、不放宽；路径与授权分工、冲突先报再执行 → `local-overlay.md`。不得用本机表覆盖本文件 §4 别名。
- **Rules 必须挂载并遵守；Skills 仅在派具体 fine id / 工作包时附加。**「Skills 未挂载」不是跳过 Rules 的理由；冲突裁决 Rules > Skills。
- 单项目约定写在子工程内（`<project>\_Docs\` / `ref\`），不写全局 `{RULES}` / `{SKILLS}`。
- **人工确认**：城城当轮明确确认的事实，按该确认修改；agents 只再核落实与一致性，不以文件、方案或旧稿口径覆盖确认。细则 → `execution.md`。

## 1.2 硬闸五类
1. **写盘授权**：只读不用授权（`{mem_root}\` 除外，见 §2）；任何写盘先获当轮点名（§2）。
2. **禁删**：清理只移不删，保相对路径（§X1）；旧稿落点 → §X2。
3. **新建禁区**：默认只许 `{DEL}`（§N1）。
4. **网络红线**：禁止网段默认拒绝；敏感外发先说明再获同意（`network-security.md`）。
5. **§S1** **三仓写边界**：`{RULES}` / `{SKILLS}` 只读，变更走 PR；可写代码只在 `{CODES}`。

**§P1** **PII 边界**：姓名 / 电话 / 身份证 / 地址只许落本机家族库 `_PHI` 的 `id` 表，不进任何仓、回执或聊天。例外：子工程根目录标准主数据 `{短码}.xlsx` 可另设一张不进统计的工作单 `PHI`，只存放该题患者的姓名、电话、身份证、地址；该工作单只留本机，不外发，不进任何仓、回执、聊天或备忘录。家族库 `_PHI` 仍是库侧身份落点。住院号、门诊号不因本条例外强制搬入 `PHI`。已有工程不自动增表或搬列，除非当轮点名。整本锁定后的快照若含 `PHI`，按同样口径只留本机；子库零 PHI，跨库一律用 `family_uid`，不以姓名为键；无 PHI 家族不建身份表，用 `meta.family_code`。字段口径与判级 → `db-library-layout.md`「PII 边界」、`db-schema.md` §P2、§P3。

# 2 写盘与授权
**§W1** **总闸：只读不用授权（`{mem_root}\` 查阅见下条）；任何新建 / 编辑 / 覆盖 / 移动 / 删除前，须用户当轮点名该项或明确同意；未获授权即停，不静默落盘。**
- **§W3** **mem 查阅：** 未经当轮点名，`{mem_root}\` 只许读 `README.md` 与 `SENSITIVE.md`；其余路径与子夹（含列出、打开、检索）须点名（细则 → `execution.md`「mem 查阅」）。写盘仍按 §W1。
- **§W2** **授权按项按轮**：点名 A 只授权 A 的该处；「继续」「好」「你看着办」不等于写盘许可。须问条款（D-1 移底表、网络、MY-SKILLS PR/merge、Word 城城已改先问、稿件回滚须授权）继续有效。
- **§X1** **禁删**：清理只移不删，保留相对路径；禁止静默永久删除。旧稿与中间件落点 → §X2。 `{DEL}` 只能由主人手动清空（空目录、就地 `_Del` 等细则 → `zone-del.md` §1）。
- **新建**默认只许 `{DEL}`；显式例外与细则 → §N1。
- **§W4** 默认禁止直接改 `{RULES}`、`{SKILLS}`、`{doc_root}`、子工程已有文件；**改已有文件同样须当轮点名**，含 `{doc_root}\harvest\*`、`{mem_root}\*`、已有稿（含 Track Changes）。
- 目录名一律 ASCII 英文，中文只进索引列；`{doc_root}` 下 mkdir 见 `zone-del.md`「位置授权矩阵」。
- **§W5** **后果性操作**（投稿 Approve、付费、改稿开跑、接审）与**开工**（目标与验收、假设 ≤3、取舍、谁执行）都先出计划等「同意」；「直接做」不跳过 PR/merge 确认与须批网络。
- 盘问 / grill-me（§W6）→ `execution.md`。

位置授权矩阵（9 类位置的建 / 改 / 移 / 删）→ `zone-del.md`「位置授权矩阵」；该表只回答「这个位置允许做什么」，所有写盘另须 §W1。

# 3 交付落点
子工程**没有** `0result\`：最终交付 → 子工程根；中间 → `ref\` 地图（`project-ref-layout.md`）；子工程内临时 / 中间 / 旧版稿，以及无子工程的一次性件，落点 → §X2；把原件放入 Downloads 仍须当轮点名。

交付表（最终交付 / 需查看件 / 报告 QC / DOCX 与 XLSX / 文献全文 / 期刊池与批件 / 扫描参数与实验室范围）→ `zone-projects.md`「文件落点」；`ref\` 地图 → `project-ref-layout.md`。

- **稿件硬闸**：未当轮点名禁改 `.docx` / `.pdf` 版式；助手改稿、手改后禁止重标、回滚、无稿不造空件 → §M1–§M4（`manuscript-docx.md`）。
- 备忘录夹与备忘录正文 → `execution.md`。
- 单档体量上限、分卷说明与同一分析 `Results*.html` / `.xlsx` 冲突口径 → `zone-projects.md`「文件落点」。

# 4 别名与术语
活路径别名（含 `{RULES}` / `{SKILLS}` / `{CODES}` / `{RAW}` / `{DEL}` / `{doc_root}` / `{mem_root}` 等）的唯一机器来源是同仓根 `paths.yaml`；正文只写 token，不重复值。`{RAW}` 的只读例外（`_index.csv` / `_index-nonpaper.csv` / `_diseases.csv`）记在该文件 `readonly_exceptions`。

机位差异（`{RULES}` / `{SKILLS}` / `{CODES}` 的实际盘面、`{AITOR}`、盘位与只读口径）由 `local-overlay.md` §1 承接；`paths.yaml` 为 SSOT 默认值。

中文称呼：`{doc_root}`（`_Library`，旧名 `_Docs`）称**资料库**，`{RAW}`（`_DataBase`）称**数据库**。两区勿混称。

旧名一律不写进正文，映射见 `aliases.yaml`。术语：`A`=城城的修订与批注作者标记；`Adm`=不得新写的历史标记；各席展示名 `Aitor` / `Bai` / `Loopnow` / `Aitee` / `Victor` / `Lee` 为该席作者标记；本机 DeepSeek / Cline 用 `DSH` / `Cline`，不得写 `A`；`00`–`07`=技能层。

角色（草稿，本轮不替换现行用词）：主人 / 城城 = 所有者（点名授权、批准、手改、清空 `{DEL}`、说「合」）；Aitor = 总调度（派单、开子代理）；用户 = 当轮发话者（只有它能放宽硬闸）。

# 5 路由表（第一跳）
| 触发 | 读 |
|---|---|
| 盘面 / 根目录总图 / 退役禁建 / 旧根去向 | `workspace-layout.md`、`retired-paths.md` |
| `{DEL}` / 三档 / 新建禁区 / 旧稿落点 / 位置授权矩阵 | `zone-del.md` |
| `_DataBase` 家族分桶 / `_` 分支 / 家族桶 `_PHI`、`__zip` / 家族库与子库 / 散表归并 / 台账 | `zone-database.md`、`db-library-layout.md` |
| `id` 表 / 病理段 / 入表清洗 / DICOM 映射 / D 码与库门禁 / 入库判据 / 建库契约 / 全局 dict / map.csv | `db-schema.md`、`db-gates.md`、`db-adjudication.md`、`db-build-contract.md` |
| `{doc_root}` / harvest / `{mem_root}` / `{lib_root}` / 库分类 L1–L2 / 批件 / 期刊池 | `zone-docs.md`、`library-taxonomy.md` |
| 阶段夹 / closeout / accepted 收工 / archived / 子工程约定 / 交付落点总表 | `zone-projects.md` |
| 项目 `ref\` 地图 / 稿名 / 幂等 | `project-ref-layout.md` |
| Track Changes / 手改 / 回滚 / 无稿不造空件 / 稿件禁令 | `manuscript-docx.md` |
| 通讯作者 / 伦理号 / 扫描序列 / 实验室范围 | `project-fact-lookup.md` |
| 执行准则 / 汇报 / 备忘录 / 盘问 / 长任务交接 / 席位执行 / 库管理座位 | `execution.md` |
| 运行回执 / 复现记录 / provenance | `run-receipt.md` |
| 网络 / 敏感外发 / 代理 / 留痕 | `network-security.md` |
| 技能库 / PR 同步 / 演进 | `skills.md` |
| 本机覆盖层 | `local-overlay.md` |
| 规则 QC / 门 | `QC.md` |
| 三仓分工 / 内容该放哪 | `README.md` |
| 派单 / 盯梢 | 席位 `00_orchestrator`（派单与盯梢契约） |
| 文献 / 选刊 / 统计 / 建模 | 挂 `03_research` / `find-journal` / `02_data-processing` |

# 6 QC 与三仓流程
- **频率**：改规则跑 `python -B check_paths.py --check` + `python -B qc_rules.py`（R1–R3 / R5–R7 / R9 / R10；负向用例 `python -B -m pytest -q tests`；R11 活文档门在 `{doc_root}\test\structure_check.py` S30）；每季度清一次史。
- **规则门 R1–R17**（判据 / 豁免 / 失败处置）→ `QC.md`；QC 不得 ignore / skip / 假绿，skip / archived / 退役仅指针不是停放位（技能树 → `skills.md` §6）。
- **§S2** **三仓流程**：本地分支 + 测试 → 出示完整变更清单 → 批准开 PR → 不直推 main → 用户说「合」「和」「推合」才 merge；默认 QC 由 Aitor 本人做（点名除外）；MY-SKILLS 细则 → `skills.md` §5。

# 7 库管理 / 座位
管理栈三层（规则与调度 / 技能全席 SSOT / 资料库·课题·`{DEL}`）是管理权划分，不改活树、不搬家；各层归属、各座分工与 `{mem_root}` 查阅 → `execution.md`「库管理 / 座位分层」。写盘仍须当轮点名（§W1）；三仓变更走 §S2，须「合」；活树 → `workspace-layout.md`。
