---
name: zone-database
description: L1 专题：_DataBase 区（数据库），{RAW} 落点、家族分桶、_PHI / __zip（学位改挂 __zip\thesis）、家族桶目标树（`Family` 容器层已退役）、家族库与子库 1+N、散表归并、_grants / _reviews。
up: My rule.md §5
---

# `_DataBase` 区（数据库）
- 中文称**数据库**；活根仍是 `{RAW}`，不改路径、不另造活根。资料库并入 `{RAW}`，来源子夹使用 `_` 前缀。`{doc_root}` / `{lib_root}` 与 `{RAW}` 同根。家族桶仍称数据库，这些前缀子夹仍称资料库。
- 管：`{RAW}` 落点、家族分桶、`_PHI` / `__zip`（学位目标落点 `__zip\thesis`）、家族桶目标树（`Family` 容器层已退役）、家族库与子库 1+N、散表归并、`_DataBase` 可收、`_grants` / `_reviews`。
- 不管：表结构与 DICOM 映射（→ `db-schema.md`）；D 码（→ `db-gates.md` / `db-gates-data.md`）；伦理材料留存（→ `library-taxonomy.md` §3）。
- 管理权：`{RAW}` 归 Loopnow，不再与 Aitee 分席。→ `execution.md`「库管理 / 座位分层」。

## 1 `{RAW}`

- **落点：** `{RAW}\<family>\<prefix_suffix>\`（`<family>` 取自 `_diseases.csv` 的 `family` 列；按家族分桶）存放该 MyProjects 子工程的**原始数据与原始影像**：DICOM 树、未压缩导出、作为源数据的原始照片、NIfTI/NII.GZ、未处理的 4D/导出包等。衍生图/表/统计仍在课题侧（见下条）。
- **子工程只留指针：** 在 `ref\settings.ini` 写 data path；**不要**把原始体拷进 `{lab_root}\…` 或三仓（MY-RULES / MY-SKILLS / MY-CODES）。
- **衍生件仍在课题侧：** 衍生物 / 图 / 表按本文件与 `project-ref-layout.md` 落在子工程；勿塞进 `_DataBase`。
- **临床底表 ≠ 影像 raw：** Excel/CSV 底表仍落 `ref\` 或 `ref\data/`（D-1：移动前先问）。**不要**把所有「data」都倒进 `_DataBase`。
- **现行名只写 `_DataBase`；活 `00ds` = QC 对象：** 禁止再建（→ 总图退役禁建表）。
  - 任何活路径、夹名、过滤器 / 默认项仍写 `00ds` 的，视为 QC 发现，**必须更正为 `_DataBase`**；**不要**在活 allowlist / filter 里把 `00ds` 留作「legacy」。
  - 不另造第三个 raw 根。**更正活引用 ≠ 搬迁磁盘树**：不 bulk 迁移旧根；两边若都在，维持原状，等主人另批搬迁。
- **禁止进 git：** 原始影像二进制**不要**进 git（含 Git LFS）或任何 GitHub remote（DICOM 头含 PHI；二进制无有效 delta）。可选轻量清单（相对路径 + 大小 + SHA-256 + 入库日）可放子工程 `ref\pipeline/`（同 `hashes.tsv` / `MANIFEST.md` 思路）。该清单若需版本，可用**无 remote 的本地 git**；备份 = 拷到另一块盘，不是 git。
- **进 `_DataBase` 多文件先压缩：** 进 `{RAW}\…`（或其 E 镜）时，若某目录内「单独文件」≥20，或明显是大量小文件堆（DICOM 序列、切片导出、逐例中间件、碎日志），先压成**一个**归档再入库；单文件或本来就少的目录不压。
  - **格式与落点：** 优先 `7z`（`-mx=5`；固态 DICOM 可 `-m0=LZMA2`）；无 7z 用 `zip`。归档名=`<原目录名>.7z`，**唯一落点 = `<family>\__zip\<leaf>\`**（叶内与家族根禁归档，见本节「`__zip` 原始件池」）；`<名>.files.txt`（相对路径清单）**随档同放** `__zip\<leaf>\`。
  - **原目录：** 压缩校验通过（文件数/抽样 hash）后，原散目录移入 `{DEL}`；不要两边长期并存。工作中的热数据先不压；定稿/冷存再压。
  - **例外不压：** 根上索引与表（`settings.ini`、`*.xlsx`、`console.html`、README）；已是单一大文件（`.nii.gz`、整包 `.dcm`、现成 `.7z/.zip`）；主人点名要随时打开的活数据集。
  - **单元粒度：** 优先按 subject / session / modality（或一次采集单元）一档，**不要**整 slug 打成一个 mega-zip。
  - **值得 deflate：** 未压缩 DICOM 夹、未压缩 `.nii`、BMP/TIFF 栈。已压缩对象（JPEG/JPEG-LS/JPEG2000 DICOM、PNG 等）若只需容器，用 zip **store**（不二次压缩）；避免 zip-in-zip。
  - **归档后：** 不要在 `_DataBase` 或 `{lab_root}` 下再留第二份解压树。处理仍走 copy-on-need：需要时抽到工作区，**不要**长期解压在 archive 旁。
  - **清单：** `__zip\<leaf>\` 内 `<名>.files.txt` 为相对路径清单，随档同放；课题 `ref\pipeline/` 可选再记 archive（相对路径 + 大小 + SHA-256 + 入库日）。
  - 归档只是打包，**不是**加密；DICOM 头 PHI 与禁止进 git/LFS 仍适用。**不**强制密码。本条为**今后入库闸**；本票不 bulk 转换已有解压树。
  - **syn：** 压完后 `_DataBase` 仍随主树同步；`syn` 仅 `/XD .Del`。
- **单档 ≤1 GiB / 分卷：** 进 `{RAW}`、交付或归档打包时，**单个文件 ≤1 GiB（1,073,741,824 B）**；预计超限就**先分卷**，不要造出大档再拆。
  - **分卷：** 命名 `<原名>.001/.002/…`（900 MiB = 943,718,400 B 字节卷，末卷可小）；`split -b 943718400 -d -a 3 --numeric-suffixes=1 <档> <档>.`；同夹写 `分卷说明.md`（拆自档 + 原字节 + 原 sha256 + 卷表 + 还原/校验命令）。
  - **还原：** Windows `copy /b a.001+a.002+a.003 a`；Linux/macOS `cat a.0* > "a"`；拼接后 sha256 须等于记录值，再 `zstd -t` / `unzip -t` / `7z t` 验档。
  - **存量超限：** 已入库的 >1 GiB 单档同法拆分；拼接逐字节校验通过后原档才移 `{DEL}`（禁删）+ 台账（原路径 / 字节 / sha256 / 卷数）。
  - **例外：** `{DEL}` 下临时件、正在写/正在压的在途中间件不拆；归档预计超 1 GiB 时按本条**入库即分卷**（与压缩闸叠加：先压一个归档，超限再分卷）。**不** bulk 重拆 `{DEL}` 历史件。
- **只读默认：** `{RAW}` 只读，除非主人点名写入。**不预建空夹**（用到再拷 / copy-on-need）。

## 2 `{RAW}` 非课题分支与家族分桶
`{RAW}`内存三类：① 课题原始件（按家族分桶）；② `.lab`；③ `_` 开头的非课题归档分支（新件落这里；**留根**、不分桶）。
- **按家族分桶：** 课题原始件路径为 `_DataBase\<family>\<prefix_suffix>\`（例 `SCH\lxf_RC`、`EGVB\js_CN`、`MHE\ly_SCH_HE`）。
  - `<prefix>` = sub-PI 缩写；`<family>` = `_diseases.csv` 的 `family` 列（留空 = 该基码即家族根）。
  - `<prefix_suffix>` 的**后缀仍是基码**（剥末尾 `_\d+` 实例；语义复合如 `SCH_HE` / `SSD_DKI` 整段保留），实例号只在叶子夹名。
  - 家族根本身必须在 `suffix` 列有行，清单一律由 `_diseases.csv` 决定，不另设 allowlist。
  - 存量编号桶（`SSD_1\`、`LUNG2\`、`MHE1\`、`SHE\` 等）已批量归并为家族桶；家族桶与收工落点 `<family>\<slug>\paper\` 用同名家族桶（含 `OTHERS` 兜底），`{doc_root}/_test/structure_check.py` S23 守门。
- **同源聚合：** `<family>` 按**同源数据**聚合，不是按病名近义随便并。
  1. 同一影像/队列母集、同一纳排、或多篇稿共用一批 raw/底表 → 同一 `family`。
  2. 同病但非同源（独立采集 / 独立伦理 / raw 不可互指）→ 可自家族；若仅临床谱系同桶仍分叶，**文件不得跨叶混放**。
  3. 叶夹仍是 `<prefix_suffix>`。共用 raw **只存一份**：优先 `_DataBase\<family>\__zip\`（或钉死的主叶）；其它课题经 `ref\settings.ini`（或 README）指针；禁止整树复制进多叶。
  4. **`__zip` 原始件池：** 课题的原始数据 / 原始记录 / 原始图片一律进 `<family>\__zip\`，不再按叶分散。
     - **各类固定**（自各桶起普通叶 ≤2 层，D1 最终口径）：`__zip\<leaf>\<文件>` 放该叶原始件压缩档（`tar.zst` 原样，**不就地解压**，解压树用完即移 `{DEL}`）；学位论文 / 博士后 / 汇报稿原件目标落点 `__zip\thesis\<slug>\<文件>`（`__zip` 下 thesis 支为层级例外；勿再新建 `<family>\_thesis`）。
     - **一级结构：** 仅 `_PHI` / `__zip` 两桶 + `目录说明.md`（`__zip` 存在必须自带 `__zip\目录说明.md`；无叶家族例外 `__zip\<family>\` 直放，须在家族 `目录说明.md` 登记）；其下**一层平铺**，不建 `raw\` / `cohort\` 子夹。勿再新建 `_thesis` 桶。
     - **家族根：** `<family>` 根放 `目录说明.md` 记件清单 / 使用者 / PHI；搬入前先 grep 全库按路径引用；迁移记 `MOVED-*.tsv`（件数 / 字节 / sha 校验），原叶留指针；压缩档与解压树并存时**只留档**（先验档为解压树超集再移树）。
     - **唯一落点与层级：** `__zip` 为压缩档唯一落点（收的是原始件压缩档；档内表格按「家族库 `_PHI\`」条解出入库，原档仍留 `__zip`），叶内与家族根不得留任何归档；`__zip` 下普通叶文件层级 ≤2（`__zip\<leaf>\<文件>`）；`__zip\thesis\<slug>\<文件>` 为学位支例外，不再加其它中间夹。
     - **存量：** 首个实例 = `_DataBase\ACN\__zip\`（`人-血浆-171 - 0.7z`、`2026碳纤维部数据-- (3).xls`）；20 个家族已建 `__zip\`（伦理 48 项 + 学位论文 7 项 + 原始件档 13 个）。叶内非表格 raw 按一级目录 / loose 单元压 `<PREFIX>__<leaf>__<unit>-raw-<YYYY-MM-DD>.tar.zst` 上收 `__zip\<leaf>\`（不整叶 mega-zip）；原件移 `{RAW}\.lab\db-runtime\<batch>\originals\<code>\<family>\<leaf>\`，写 tsv（相对路径 / 字节 / sha256），叶 `目录说明.md` 记「raw→档」映射。
  5. SSOT = `_diseases.csv` 的 `family` 列（L1 桶名以此为准；`family` 留空 = 该基码即自家族）；改挂靠先改表再搬盘；`OTHERS` 仅兜底。`_PHI` / `__zip` 为保留名（下划线前缀），与 `.lab` 同类例外：`structure_check.py` S23 **已实现**桶内 `_` / `.` 前缀叶跳过叶后缀校验。勿再新建 `_thesis`；现存 `_thesis` 夹仍受该下划线前缀跳过，实体改挂待另点名。
  6. **短码夹层级：** 目标态位于 `{RAW}\<family>\<prefix_suffix>`。层深见 `db-build-contract.md` 契 10。**现行盘面**：31 个家族夹已在 `{RAW}\<family>\`，`_DataBase` 根只留非家族夹。无活叶 5 个（`GDM`、`LAA`、`SFRP4`、`STD`、`VEGF`）；不要再写成仅 `VEGF` 无子库。**叶内目录 ≤3 层**，超深链条按 `<父>_<子>` 合并为单层名（实例：`DER\zyx_H`，原 8 层 / 1,188 个超深目录 → 3 层）；派生件（期刊成图 / 投稿包 / 汇报稿）不进叶内 raw，`_未标天数` 这类纯归档中间层不保留；
      表格入库后叶内现行四件套为 `<slug>db`、`<slug>.xlsx`（含 `phi` 工作单）、`map.csv`、`目录说明.md`（见「家族库 `_PHI\`」），不得另留散表或压缩档。
  7. 收工落点同桶：`paper\` 在 `<family>\<slug>\` 叶内，L1 仍跟同一 `family`；收工硬留清单见 `zone-projects.md`「closeout 收工」。
- **文档支：** 学位论文 / 标书 / 伦理申请材料不建 `_DataBase` 顶层 `_thesis`、`_grants\_misc`、`_ethics\_misc` 三夹；勿再新建家族 `_thesis`，论文目标落点 `<family>\__zip\thesis\<slug>\`（家族在 `{RAW}\<family>\`）。标书原件归 `{lib_root}\_grants\<year>\`；伦理材料不进家族桶：批件与写作模式提取物归 `{lib_root}\_ethics\`，方案与知情同意随家族退役进 `{DEL}`。禁止再建 `_grants\2025\_ethics-forms\`（申报随附伦理表，清理时移 `{DEL}`）。

## 3 非课题 `_` 分支与台账
| 分支 | 放 | 不放 |
|---|---|---|
| `{lib_root}\_teach\<topic-slug>\` | 教学语料（课件/病例/试题/模板）；slug 用英文小写连字符 | 课题原始影像 |
| `{lib_root}\_med\{gcp,meeting,year-end,rules}\` | 医疗行政 | 科研数据 |
| `_books\<year>\` | 书稿/章节 | 课题原稿 |
| `{lib_root}\_grants\<year>\` | 课题申请包（进行中与已结题；活兄弟根 `R&P` 禁止再建，→ 总图退役禁建表） | 本组期刊稿（走四阶段） |
| `{lib_root}\_reviews\{peer,grants,thesis}\<year>\` | 他人稿 / 标书 / 毕业论文评阅（原 `R&P` 评阅侧） | 本组稿件（走四阶段） |
| `_personal\` | 个人材料（进修/签证） | 任何课题数据 |

- **硬规则：** 课题原始数据不得进 `_` 分支；`_` 分支不得被课题 `ref\settings.ini` 当数据源。
- **`目录说明.md`：** 每个 `_` 分支根与 `.lab` 根必须有（放什么、谁维护、更新日）；它是**活文档**——正文里作现行指令的路径与计数须与实盘一致，史证须同句带标记词，搬件 / 改名 / 计数变化当轮同步（门 → `QC.md` R11）。
- **`{RAW}\_diseases.csv`：** 列 `suffix,name_en,name_zh,l1,l2,aliases,family`；`suffix`=基码（无 `_\d+` 实例）；`family`=该基码所属家族根（留空=自家族；家族根必须在 `suffix` 列有本人行，如 `MHE`、`SCC`、`EC`、`THESIS`、`OTHERS`）；编号形式进 `aliases`；library `l1`/`l2` 对照 _ethics/references。全称不进路径规则。`_diseases.csv` 复核：`RI` 挂 `SCH`（IR 数据随 SCH 队列）；`SCH\ly_RI` 只留 `目录说明.md` 为最终态（archived 同挂 SCH 口径）。
- **可写台账（两张，列结构相同）：** 列均为 `kind,slug,prefix,suffix,title,l1,l2,stage,owner,indexed_on,note`；新建/改名当轮更新。`{RAW}\_index.csv` 只留课题（paper）主表，拆表时空 stage 不补造。`{RAW}\_index-nonpaper.csv` 收非课题行：ethics / grant / teach / review / thesis / med / book / personal / archive。此为数据库台账，与资料库文献三库 `_references\_lit-bank\index.csv`、`_references\index.csv`、`_journals\index.csv` 不是同一张表，那些文件名不跟着拆。
- **只读不变：** 除 `_index.csv`、`_index-nonpaper.csv` 与 `_diseases.csv` 外 `_DataBase` 默认只读；新建分支/子夹属写盘，须当轮点名（`My rule.md` §2 不豁免）。
- 不预建空夹。
可选：数据课题也可在上述子工程树内自建文件夹；约定写在该子工程内，不进全局 rules/skills。

- 家族桶落点、家族库 / 子库 1+N、散表归并、台账落点 → `db-library-layout.md`。

## 6 `_DataBase` 可收
（≥20 散文件或小文件堆先 7z/zip + `.files.txt`，校验后散目录→`.Del`；见 §1（多文件先压缩）。）
- 课题树 `R*` / `P*` 整夹：不再收（harvest 后移 `{DEL}`，见 `zone-projects.md`「closeout 收工」）
- raw 影像/数据
- 不可复现资料图
- 去重合并底表 `MergedTables_*.xlsx`、纳排日志（非 FinalData）
- 难再算中间产物（手工 ROI/掩膜、半自动分割、radiomics 大表、外验导出、第三方一次性结果）
- 影像旁路元数据（DICOM 头汇总、序列清单、质控截图栈、扫描仪参数快照；整库登记仍可在 `{lib_root}\_scanner-registry`）
- 不可再采过程件（知情扫描、纸质 CRF 扫描、科教科/财务回执扫描、唯一仪器打印；PHI 敏感不进 skill 正文）
- 可选投稿锁定包（终版图+表压缩包）
- 外部数据快照（公开库某日下载、合作方移交盘、不可再拉 API dump）

**不进 DB：** 终稿 Word、_glossary/期刊池/文献全文、可脚本重生图、热分析工作副本。

## 7 `_grants` / `_reviews` 落点
- **课题申请包** → `{lib_root}\_grants\<year>\`
- **评阅他人稿**（peer / grants / thesis）→ `{lib_root}\_reviews\{peer,grants,thesis}\<year>\`
二者不是稿件流水线阶段：不要写入 `drafting` / `pre-submit` / `reviewing` 阶段表，也不进 `study_folder_stage_aliases`。本组期刊草稿 / R&R / 校样仍走四阶段夹（→ `zone-projects.md`）。`R&P` 活兄弟根禁止再建（→ 总图退役禁建表）。

