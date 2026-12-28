# MY-RULES

运营规则 SSOT，两层结构：**L0 常驻**（`My rule.md`，每次开工必读）+ **L1 专题**（按需读取）。专业技能正文在 `{SKILLS}`（L2），可运行代码在 `{CODES}`。

入口永远是 `My rule.md` §5 / `routes:` 路由表：先认触发，再读专题。三仓互指只用别名，不复制正文。

## 文件结构

根目录只留 L0、`README.md`、`paths.yaml`（活路径别名 SSOT）、`aliases.yaml`（旧名档案）和两道门脚本（`check_paths.py`、`qc_rules.py`）。L1 / 支撑正文按功能分五个夹；文件名不变，正文反引号引用与 `My rule.md` §5「读」列仍只用文件名。

| 夹 | 文件 | 层 | 做什么 | 边界 |
|---|---|---|---|---|
| （根） | `My rule.md` | L0 | 裁决顺序、硬闸、授权矩阵、交付落点、路由第一跳、QC | 不写领域细节 / 步骤 / 史 |
| （根） | `README.md` | 支撑 | 本文件：仓地图与维护入口 | 不承载规则正文 |
| （根） | `paths.yaml` | 索引 | 活路径别名唯一机器来源（含 `{RAW}` 只读例外） | 旧名映射 → `aliases.yaml` |
| （根） | `aliases.yaml` | 档案 | 旧名 → 现行名（机器可读） | 不是规则 |
| `core/` | `workspace-layout.md` | L1 总图 | 根到 zone 对照、`syn.bat`、数据流向 | 退役禁建表 → `retired-paths.md`；各区内部规则 → 各 zone 文件 |
| `core/` | `retired-paths.md` | L1 | 退役禁建表：禁止再建的旧根 / 旧夹与去向（机器来源 `aliases.yaml`） | 根到 zone 对照 → `workspace-layout.md` |
| `core/` | `execution.md` | L1 | 席位、忙时改派、执行准则、E1–E6、交接、汇报、备忘录、盘问 | 授权与落点 → `My rule.md`；做法 → `{SKILLS}` |
| `core/` | `local-overlay.md` | L1 | 本机覆盖层只收紧、路径与授权分工、冲突先报再执行 | 别名表 → `paths.yaml` |
| `core/` | `network-security.md` | L1 | 网段红线、敏感外发、代理、留痕 | 不写执行步骤 |
| `core/` | `skills.md` | L1 | 技能仓读边界、按需加载、演进、MY-SKILLS PR | fine-id 路由在技能仓，不在此 |
| `core/` | `QC.md` | 支撑 | 规则门 R1–R17、频率、失败处置、豁免 | 技能树 QC → `skills.md` §6 |
| `core/` | `run-receipt.md` | L1 | 统一运行回执字段（任务 / 细 ID / 代码版本 / 配置哈希 / 种子 / 输入版本 / 产物清单）与 v0.2 运行时门禁 | 判据/失败语义 → `run-receipt.md`；规则仓静态门 → `QC.md` |
| `zones/` | `zone-docs.md` | L1 | harvest 对象与布局、H1–H4、harvest 授权（§Z3）、`{doc_root}` 分桶、目录命名（§N2） | 批件 / 期刊池 → `library-taxonomy.md` |
| `zones/` | `zone-database.md` | L1 | `{RAW}` 落点、家族分桶、`_` 非课题分支、`_grants` / `_reviews` | 家族桶 / 家族库 / 散表归并 / 台账 → `db-library-layout.md` |
| `zones/` | `zone-projects.md` | L1 | 阶段夹、closeout、paper 收工落点、项目内落点、子工程约定 | `ref\` 地图 → `project-ref-layout.md`；稿件硬闸 → `manuscript-docx.md` |
| `zones/` | `zone-del.md` | L1 | `{DEL}` 三档、三查、活依赖、新建禁区（§N1）、旧稿落点（§X2） | harvest 方法 → `zone-docs.md` |
| `database/` | `db-library-layout.md` | L1 | 家族桶 `_PHI` / `__zip`、家族库与子库 1+N、散表归并、台账落点 | 表结构 → `db-schema.md`；建库契约 → `db-build-contract.md` |
| `database/` | `db-schema.md` | L1 | 家族库 / 子库表结构（`clin` / `_modules_*` / `qc`）、DICOM 映射（§P2、§P3） | 身份表与病理段 → `db-schema-identity.md`；PII 总闸 → `My rule.md` §P1；D 码 → `db-gates.md` / `db-gates-data.md`；建库契约 → `db-build-contract.md` |
| `database/` | `db-schema-identity.md` | L1 | `id` v2、`clin` v2 头部、病理段、D87–D92 门禁 | PII 总闸 → `My rule.md` §P1；入表清洗 → `db-adjudication.md`；D 码 → `db-gates-data.md` |
| `database/` | `db-build-contract.md` | L1 | 建库契约（契 1–10、律 1–5）、全局 dict、目录目标态 | 表结构 → `db-schema.md` / `db-schema-identity.md`；D 码 → `db-gates.md` / `db-gates-data.md`；落点 → `zone-database.md` / `db-library-layout.md` |
| `database/` | `db-gates.md` | L1 | 库门禁码表 D1–D75（手写口径） | D87–D107 → `db-gates-data.md`；表结构 → `db-schema.md` |
| `database/` | `db-gates-data.md` | L1 | 库门禁码表 D87–D107（含数据标准 v1 的 D100–D106 与行序门 D107；D93–D105 多为 report-only） | D1–D75 → `db-gates.md`；表结构 → `db-schema.md` / `db-schema-identity.md` |
| `database/` | `db-adjudication.md` | L1 | 入库判据（数据清洗裁定）、入表前清洗、建库工程约束、决策基线、契 12、D93–D99 实测基线 | 建库契约 → `db-build-contract.md`；表结构 → `db-schema.md` / `db-schema-identity.md`；D 码 → `db-gates.md` / `db-gates-data.md` |
| `projects/` | `project-ref-layout.md` | L1 | 项目 `ref\` 地图、幂等 | 落点总则 → `zone-projects.md`「文件落点」；稿名 / 投稿包 / 目标刊格式版 → `manuscript-docx.md`；稿件硬闸 / 手改识别 → `manuscript-docx.md` |
| `projects/` | `project-fact-lookup.md` | L1 | 开工、改稿、内审必查：通讯作者、伦理号、扫描序列、实验室范围 | 批件分类 → `library-taxonomy.md`；指针落点 → `project-ref-layout.md` |
| `projects/` | `manuscript-docx.md` | L1 | Track Changes、手改后禁止重标、回滚、无稿不造空件（§M1–§M4）、稿名 / 投稿包 / 目标刊格式版、母版唯一入口与投稿版 clean 对拍、效应量口径（§M6）、稿件正文命名口径（§M7） | `-org` 落点 → `project-ref-layout.md`；版式 → 技能 |
| `library/` | `library-taxonomy.md` | L1 | 库分类 L1/L2、三库分工、批件 / 期刊池、伦理材料留存 | 归并脚本 → 技能 `db-library` |

## 三仓分工

| 仓 | 放什么 | 不放什么 |
|---|---|---|
| **MY-RULES**（本仓） | 运营政策：布局、落点、新建禁区、网络红线、技能库契约、`ref\` 地图 | 专业技能正文、可运行代码 |
| **MY-SKILLS** | 专业技能：`NN_slug/base/` + `advanced/` + `qc/`（正文 SSOT） | 可运行代码；患者数据 |
| **MY-CODES** | 可运行代码（全席位）：`modules/` + `modules/validation/` + `tools/` | 技能正文；课题配置；患者数据 |

判据：**经常用的运营规则进 RULES，专业技能进 SKILLS，能跑的脚本进 MY-CODES。**
一句话以上、每次开工都要看的写 RULES；只在特定席位上展开的写法写 SKILLS；要 `python` 跑起来的进 MY-CODES。
代码归属：`{CODES}` 内容、结构与 QC 归 Loopnow（02 为默认编码席位）；席位分工 → `core\execution.md` §6。

## 维护

- 改规则：三仓流程 → §S2（`My rule.md`）。
- 提交前跑 `python -B check_paths.py --check`；规则门与频率见 `QC.md`。
- `aliases.yaml` 是旧名唯一来源，正文不写旧名；变更理由写进 PR 正文，仓内不留史。
- 技能侧只保留运行期索引镜像（`rules-mirror-of` 头，必需的清单见 `check_paths.py` 的 `REQUIRED_MIRRORS`）；F15 校验源文件存在，并核对哈希或 pointer 指向。技能正文以 `{SKILLS}` 英文版为准，规则正文以本仓中文版为准。

## 开发辅助（`tools/`）

- **只读检查器**（`tools/qc/`）：不联网、不写盘、不进交付物。`grepfile.py`、`scope_check.py`、`check_html.py`、`smoke_page.js`、`check_dsh_junctions.py`。
- **生成器**（`tools/gen/`）：写盘，受 §W1 约束，须当轮点名。`extract_inline.py`、`fill_start_placeholders.py`、`sync_project_page.py`。

用哪个、何时跑，以及改 `project.html` 的固定步骤 → `tools/README.md`。

## Local check (E3)

```bash
python -B check_paths.py --check   # R4：RULES 不写 SKILLS 具体文件；席位 / 细 ID 存在 + 退役路径 live 引用
python -B qc_rules.py              # R1–R3、R5–R7、R9、R10、R13–R17：路由闭合、正文无史、旧名唯一、无副本、头字段、行长、节号、指针壳、体量、锚点、术语表、路径写法、D 码表
python -B -m pytest -q tests       # 门的负向用例（改规则时必跑）
python -B tools/qc/run_three_repo_checks.py --mock-root   # 三仓合并检查（只读；CI 无实盘时用 mock root）
python -B tools/qc/check_dsh_junctions.py   # 本机 DSH junction vs registry（需 PyYAML）
```

R4 需要本机同时克隆兄弟仓 MY-SKILLS（默认与本仓同级，或设 `SKILLS_ROOT` / `MY_SKILLS`）。`check_paths.py` 缺技能根默认 fail loud（exit 1），除非 `--allow-missing-skills`；`qc_rules.py` 的判据与豁免见 [QC.md](<core/QC.md>)。

GitHub Actions（`.github/workflows/ci.yml`）在每条 push / PR 上跑 `check_paths.py --check`、`qc_rules.py` 与 `tests/`；`.github/workflows/three-repo.yml` 每周及手动跑完整三仓 runner（含 MY-CODES pytest）。R15 不禁「主人」、R13 对已超目标的文件只报告不失败，均异于计划原文（D-3 / D-8）。
