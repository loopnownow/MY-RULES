---
name: zone-docs
description: L1 专题：{doc_root} 区（资料库），harvest 对象与布局、H1–H4、harvest 授权、资料库分桶、目录命名（N2）。
up: My rule.md §5
owns: [Z3, N2]
---

# `{doc_root}` 区（资料库）
- 中文称**资料库**。资料库并入 `{RAW}`（`_DataBase`）。`{doc_root}` / `{lib_root}` 与 `{RAW}` 同根。资料库来源的子夹使用 `_` 前缀；根上说明文件在 `{RAW}\_library`。旧根 `_Library` 不再是活根。三仓在 `{github_root}`，mem 在 `{mem_root}`。家族桶仍称数据库，这些前缀子夹仍称资料库。
- 管：`{lib_root}` 各席、glossary 入口、资料库分桶、harvest 对象与布局、H1–H4、harvest 授权（§Z3）、ASCII 目录命名（§N2）。mem 查阅 → `My rule.md` §W3。
- 管理权：内容、结构、harvest 耐久台账与 QC、检索 / 盘点归 Victor；harvest 仍由 00 调度，耐久抽取落入本根由 Victor 接收。→ `execution.md`「库管理 / 座位分层」。
- 不管：批件与期刊池契约（→ `library-taxonomy.md`）；`{DEL}` 三档与新建禁区（→ `zone-del.md`）。

# 1 先判 harvest 再定落点（H1–H4）
| 类 | 判据 | 动作 |
|---|---|---|
| H1 可复用 how-to | 有步骤 / 陷阱 / 判据，值得进技能或规则 | 先吸收进技能或资料库，再抽完即搬 `harvested` |
| H2 不需要 harvest | 数据、原始件、PHI、第三方源码、构建产物、浏览器配置、仅用一次的一次性修补脚本、日志截图 | 不进队列，核对后直接 `harvested` |
| H3 活依赖 | 脚本 / 配置 / link 仍引用该路径 | 先解依赖（`zone-del.md` §3）再搬；可先瘦身留台账 |
| H4 课题件 | 属某课题的中间件或旧稿 | 落 `_by-project\<slug>\` |

- **多次使用的一次性脚本：** 功能相近、已被多次使用的一次性脚本视为 harvest 对象，按 H1 抽可复用做法、接口与陷阱，并提案进 MY-CODES；不得因文件名或落点是「一次性」就直接判 H2。仅用一次、不再重复的修补脚本仍属 H2。
- `park` **不是长期仓**，禁止积压；批次进 park 当轮就要分到 H1–H4。
- **抽完即搬（先吸收再搬）：** 迁夹机制、待定件处理与 `_keep-do-not-purge` 禁区 → `zone-del.md` §1。

# 2 耐久层 vs 瞬态
- **耐久**：成品稿、批件、索引、可复用数据 → 按 `zone-projects.md`「文件落点」，不进 `{DEL}`。
- **瞬态**：日志、截图、构建产物、缓存、仅用一次的一次性脚本 → 直接 `harvested`。功能相近且多次使用过的一次性脚本先按 §1 / §3 作 harvest 对象，抽完剩余件再进 `harvested`。
- **指针壳（stub / redirect）属瞬态**：移动后若无活引用（脚本 / 配置 / 技能正文 / 外部 README 按旧路径打开），直接 absent，不留 stub，也不在 `{DEL}` 留副本；`MOVED.md` 只是惯例不是命名契约；确需保留时 ≤3 行，只写「旧路径 → 新位置」，并接受 `QC.md` §5 的 C11 扫描。
- 判据：能否用现有材料 30 分钟内重建；能否用一段文字复述。二者皆可 → 瞬态。

# 3 harvest 对象与布局
- **三类对象**：过程 how-to、判据 / 阈值、模板片段；不含未发表全文、含姓名表、PHI。
- **城城标记：** Word 中作者标记 **A** 下的订正和批注是重要 harvest 对象（只抽标记，不抽全文）。各席展示名与本机 DeepSeek 的 `D` 不是城城本人，不当作业主标记来抽。既有稿面的 `DSH` / `Cline` 作者也不是城城，同样不回改。不得新写 **Adm**。既有稿面的 `w:author` 一律不回改。
- **多次使用的一次性脚本：** 功能相近、已被多次使用的一次性脚本是重要 harvest 对象（抽可复用做法、接口与陷阱，提案进 MY-CODES，不把整树脚本写入技能）。仅用一次、无复用价值的修补脚本不当对象。
- **三桶**：规则候选、技能候选、不抽（→ `harvested`）。
- 轨道可以是现行 fine id、去向类（规则 / `{doc_root}` 活夹 / 代码）或待定，不预先定技能；不新造 fine id。细 ID 仍是执行座位；库夹是去向类。待定 ≠ H2：有可复用做法但无现行 fine id、也无现成去向类的，记待定，不因缺细 ID 判 H2 丢掉。glossary 条目以 `glossary` 为去向，不自造细 ID（`vocab` 是 local pack，不是 fine id）。一份材料可同时进细 ID（做法）和库夹（可复用条目）。抽与 promote 分离，promote 走 `skills.md` §5。
- **快照不保留**：只收正文 + `MANIFEST.tsv` + `evidence\` + `tools\`；实体镜像不进 `{doc_root}`。
- **轮次工作目录**落 `{DEL}\harvest-park\rounds\<YYYYMMDD><letter>-<slug>\`（必含 `HARVEST-*.md` / `INDEX.md` / `MANIFEST.tsv` / `evidence\`；`tools\` 可选）。不在 `{doc_root}\_harvest\` 下建 `rounds\` 或 lane 活层，也不把 `_harvest\rounds` + `by-fine-id` 写成活 SSOT。一次 harvest 可有多条轨道；轨道为现行 fine id（`registry.yaml`，只作分类列与文件名，不建目录）、去向类、或待定。
- 收集标准 → `skills.md` §3；轮次台账 `{doc_root}\_harvest\LEDGER.tsv`（一行一轮，属耐久层，不进 `{DEL}`）。`by-fine-id` 笔记只落 `{DEL}`（§N1）。内容吸收进规则 / 技能 / 资料库后再抽完即搬，其后轮次目录可由主人删除。

# 4 **§Z3** harvest 授权范围

- 可在 `drafting` / `pre-submit` / `reviewing` / `{RAW}\<family>\<slug>\paper\` / `.Del` **任一侧**进行（`accepted` / `archived` 已退役）。
- **每次须主人当轮授权**；不因阶段自动触发。
- `paper\` 默认只读：从收工落点抽也要当轮点名；不解冻整夹除非另批。
- **QC 分三处** → `skills.md` §3。

### 不进 harvest / 慎进 `{doc_root}` 公开层

填好知情、含姓名表、未发表全文、PHI：不进 harvest；慎进 `{doc_root}` 公开层（与 `zone-projects.md`「closeout 收工」同口径）。

# 5 `{doc_root}` 分桶
须当轮点名「进库」或「放 _Library」才写；默认禁 mkdir。mem 已不在本根下（`{mem_root}`；`My rule.md` §2）。
活去向夹（harvest 去向类，不新造 fine id；写入仍须「进库」/「放 _Library」或「进skills」）：
- `_ethics\`：伦理耐久条目（`_ethics\approvals\`：已批批件 PDF+索引）
- `_glossary\`：写作语料 / 词表条目（以此为去向，不自造细 ID；`vocab` 是 local pack）
- `authors\`：已退役，不再是活去向夹。原夹在 `{DEL}\_keep-do-not-purge\_by-function\authors-retired-20261231\`。去向类名字仍可叫 `authors`。首页人员信息 → `library-taxonomy.md` §2
- `_journals\`：期刊池、投稿 prior、期刊版式本地记录 `_journals\format-records\`（选过的刊与投过的刊分两档，不写入 `index.csv`）
- `_lab-ref-ranges\`：实验室参考范围
- `_references\_lit-bank\`：书目
- `_references\`：文献全文；课题 `ref\refer` 只 DOI 指针
- `_scanner-registry\`：扫描仪登记
- `_templates\`：空白伦理/SCI骨架/清单/金样/brand
- `_test\`：只收 QC 规则与检查，不进一般摘录
- `_harvest\`：只留台账与标准（`LEDGER.tsv` / `HARVEST-STANDARD.md`），不当摘录投放点
- mem 不在本根：`{mem_root}\`（people.csv、JCR 可变、证件/签名；不进 skill 正文）
一份材料可同时进细 ID（做法）和库夹（可复用条目）。

填好知情、含姓名表、未发表全文不进 harvest；慎进 `{doc_root}` 公开层。

# 6 **§N2** 目录命名
`{doc_root}` 下目录一律 ASCII 英文（`approvals` / `journals` / `jcr`）；中文目录发现即当轮 rename，并在 `{doc_root}\_library\MOVED-FROM.md` 记一行。库分类与 L1/L2 → `library-taxonomy.md`。
