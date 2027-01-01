---
name: library-taxonomy
description: 库分类 L1/L2、文献三库与其它根席分工、批件与期刊池契约；伦理材料留存。
---

# 库分类与三库契约（L1/L2 SSOT）

**范围**：`{lib_root}` 的现役根席：`references`（全文；书目在 `_references\_lit-bank`）、`journals`（期刊池）、`ethics`（批件/提取）、`lab-ref-ranges`（写稿/审稿数值可压性）、`glossary`（自有写作语料）、`scanner-registry`（扫描参数）。`authors`（作者名册）已退役，不再是现役根席；稿件首页人员信息记 `{mem_root}\人员.xlsx` 的「工作单」。范围还包括子工程 `ref\citation` / `ref\refer` 的分工。文献侧（references 含 lit-bank 书目 / journals）与 ethics 的 L1/L2 仍按 §1–§4；后四席不按临床 L1/L2 归类。

权威顺序：用户当轮 > 本文件 > `project-ref-layout.md` > `zone-docs.md` / `workspace-layout.md`。

## 1 共用临床 L1/L2（references / ethics / journals 三处共用）

| L1 | L2 |
|---|---|
| `obgyn` | ovary, endometrium, cervix, gestation, **gyn-oncology**（跨器官妇科肿瘤/AI） |
| `hepatology` | MHE-HE, portal-hypertension, schistosomiasis, NAFLD-fibrosis, liver-tumor |
| `neuropsych` | cognitive, SSD, WML, gut-brain, **pain**（神经痛）, **cerebral-ischemia**, **neurotoxicity** |
| `oncology` | breast, lung, GI, pancreas, renal, head-neck, skin, soft-tissue |
| `nephrology` | CKD-ESRD |
| `cardio-vascular` | coronary, vascular, **cardiac**（结构/心耳等非冠脉非血管病变） |
| `gastro` | UGIB, GI-non-tumor |
| `guidelines` | hepatology, neuropsych, obgyn, other |
| `other` | methods, **dermatology**, **occupational**, **chest**, **endocrine** |

归类规则：

1. **不设 radiology 一级**；按研究问题所属临床专科归类，不按影像方法。
2. 妇科肿瘤进 `obgyn`，不进 `oncology`。
3. 纯方法学（无病种）进 `other\methods`；指南按「来源指南所属 L1」进 `guidelines\<L1|other>`。
4. 一文/一件只存一个物理文件；跨主题按主专科归一类，次主题写进索引的 `notes`。
5. L2 无法判定时：目录落 `<L1>\_unmapped\`，索引 `needs_owner=l2_unmapped`；**不硬凑**。
6. 新增 L1/L2 须主人点名；不得在子工程自造同名变体。

## 2 三库分工

| 库 | 放 | 不放 |
|---|---|---|
| `{lib_root}\_references\<L1>\<L2>\` | 文献全文实体（PDF/HTML），一文一文件；文件名见下「references 命名」；`index.csv` 记 `doi,pmid,l1,l2,rel_path,sha256,source_project,fetched_at,notes` | 书目卡片、批件、稿件、第二份副本 |
| `{lib_root}\_references\_lit-bank\` | 书目 SSOT：`index.csv`（NLM 引用 + 结论 + 主题），**无 PDF** | 全文实体 |
| `{lib_root}\_journals\` | 期刊池 `index.csv`（单表；不再留 xlsx）/ `l1-l2-map.csv` / 选刊侧私有 `whitelist-submitted.csv` + `submission-prior.jsonl`（旧表按年重建时移 `{DEL}`，不留 `archive\`）/ 期刊版式本地记录 `format-records\` | 全文、`submission-urls.csv`、名单本体 |
| `{lib_root}\_ethics\` | `approvals\<L1>\<L2>\` 批件 PDF + `approvals-index.xlsx` + `extract\`（briefs/phrases/doc-role/held-out 提取层） + **`sections\`** | 已填申请材料原件、第二份全文副本 |
| `{lib_root}\_glossary\` | **自有写作语料 + 四层**（与 glossary README 同口径）：`words\` / `sentences\` / `paragraphs\` + `sections\*.md` **指针页**（无正文）+ `index.csv`（**13 列**，含 `sections` 列，**由 md 生成**）；证据层 `banks\`（jsonl + `glossary.db`，gitignore；`GATES.md` 已清）。环境变量 **`GLOSSARY_ROOT`**。判据 SSOT 在 local pack `vocab`（席位 `05_manuscript`；具名 advanced 同席）；此处只放实例 + `rule_ptr` | **他人文献**（不进 `references`/`lit-bank`）、L1/L2 归类、规则/词表本体 |
| `{lib_root}\_lab-ref-ranges\` | 写稿/审稿数值可压性工作簿（`lab-reference-ranges.xlsx` + `schema.yaml`）。不是临床决策支持，不能替代机构 LIS | 含 PHI 的 LIS 导出；实验室区间不要写入 `scanner-registry` |
| `{lib_root}\_scanner-registry\` | 扫描参数：稿件摘录工作簿 `scanner-parameter-registry.xlsx` 与 DICOM 头汇总 `protocol-registry.csv`。二者互补，csv 不是唯一 SSOT | 实验室参考区间；不要把机读行（机构/站点字段）写入技能正文 |
| `{lib_root}\authors\` | 作者名册（由 `graduate\` 改名）：`authors` 夹已退役，整夹移到 `{DEL}\_keep-do-not-purge\_by-function\authors-retired-20261231\`，不删除。稿件首页人员信息不再写入 `authors.xlsx`，改记 `{mem_root}\人员.xlsx` 的「工作单」。只写「工作单」：首页中文名、英文名、单位和地址、邮箱、ORCID 对到现有列 姓名、英文名、单位地址、邮箱、ORCID。人员表没有单独的单位列，单位和地址按首页原文一起写入「单位地址」，不拆列、不加列。首页有电话才写电话。作者顺序和通讯作者是这一篇稿的信息，不写进人员行。先按姓名匹配，没有中文名时按英文名匹配；不用短码去对首页。已有的非空格子不被空白覆盖。两个非空值冲突时，保留人员表原值并报给城城；城城确认后，按确认改该格，并在该行「说明」记下确认和来源课题。表里没有的人加在「工作单」末尾，缺的格子留空，不编造。稿件作者只出现在「研究生」表、不在「工作单」时，先报给城城，不自动把培养名册那一行搬过来。查阅或写入 `人员.xlsx` 仍须城城当轮点名。不回填未点名的旧稿。gitignore，不进 Harvest watch，不可外发 | 账号、密码、证件号；不读「工作单」的 F 到 K 列；不要把名册行写入技能或规则 |


### references 命名

适用范围：`{lib_root}\_references\<L1>\<L2>\` 的文献全文实体（PDF 为主；同库 HTML 全文同一命名）。不是批件 PDF、不是 templates、不是子工程稿件。

- 文件名：`YYYY_<doi-with-slash-as-underscore>.<ext>`，例：`2024_10.1007_s00330-020-06846-1.pdf`。DOI 中 `/` 仍改为 `_`；不要用 Windows 非法字符。
- `YYYY` 为论文正式发表年（四位）；印出年与在线首发年冲突时，以能核到的正式发表年为准，**不得臆造**。无法确定发表年时用 `NOYEAR`（与本文件 ethics 缺年口径一致），并在 `index.csv` 的 `notes` 标明待补。
- 无 DOI：仍用既有 `NOID_` 前缀；有年则年在前，如 `YYYY_NOID_...`。
- 一文一文件；`index.csv` 列保持现有（`doi,pmid,l1,l2,rel_path,sha256,source_project,fetched_at,notes`），`rel_path` 随文件名。
- **自本条生效起新入库按此命名**。库中已按旧规则（仅 DOI、无年份前缀）保存的文件**不自动改名**；批量重命名并更新 `index.csv` 的 `rel_path` 须当轮点名。

子工程侧：`ref\refer\` 只放**文献指针**（`DOI_*.md` / `NOID_*.md`，`fulltext:` 指向 `{lib_root}\_references`）+ NLM 引用与摘要列表 + 写作参考；核对痕迹与替换状态见 `project-ref-layout.md`「核对过的文献痕迹」。
`ref\citation\` 放**审计台账 + 期刊/候选刊**（见 `project-ref-layout.md`）。

### references 全文保留

下列三类核对过的文献保留 PDF 全文在 `{lib_root}\_references`（一文一份）：

- 最新诊断标准 / 国际指南：`_references\guidelines\<L1|other>\`
- 近 5 年相关研究：按临床专科 `_references\<L1>\<L2>\`；近 5 年按核对当日往前推
- 本课题组研究（金山医院）：按临床专科 `_references\<L1>\<L2>\`，不另建课题组夹；书目可记在 `_references\_lit-bank\index.csv`，层标 `fsk`

被替换或从文献表拿掉，不构成从库里拿掉 PDF 的理由。其他只核对过、但不属于这三类的文献，子工程留指针即可，不要求为此补 PDF。

## 3 ethics 批件契约

- 路径：`{lib_root}\_ethics\approvals\<L1>\<L2>\<approval_id>_<year>_<slug>.pdf`；照片件 slug 加 `-photo`。
- `approval_id`：批号规范化（空格 -> `-`，去「编号未知」段）；确缺时 `NOID` / `<机构>-<year>-NOID`。
- `year`：批准日期年 > 批号内年份 > `NOYEAR`。
- 索引 `approvals-index.xlsx` 19 列：`seq,l1,l2,approval_id,id_year,approval_date,valid_until,project_title,institution,file_name,rel_path,pages,size_kb,sha256,archive_name,original_name_zh,id_source,needs_owner,note`。
- `approval_date` 与 `valid_until`（**批件有效期**）能确定者必录；批件未载明有效期时显式填 `NOEXP`（区分「没有」与「还没做」）。扫描件无文本层时用 OCR 出候选 + **人工确认**，只补空、不覆盖人工值。
- **批件日期不能确定则待判、留原夹、不得自填日期。** 不得为凑满索引或凑切分线而臆造批准日 / 文件标注日（切分线见本节「批件原件」条）；`approval_date` 留空，`needs_owner` / `note` 标明待判，文件留原夹，不搬进 `approvals\<L1>\<L2>\`，也不按猜测日期进 `{DEL}`。
- 压缩件为现役批件（建议体积较小）；未压缩原件在 `approvals\_originals\<L1>\<L2>\`，与压缩件同名（扩展名随原件）。台账 `_MANIFEST.tsv` 记复制关系。`approvals-index.xlsx` **只登记压缩件**；原件不另开索引行。原件只复制入库，不从 `{DEL}` 退役树删移。压缩件与原件哈希不同属正常，不要用压缩件哈希去对原件台账。
- 子工程只挂指针（批号 + 路径），不存批件副本。
- **伦理材料落点** = `{lib_root}\_ethics\`，只收两处产物：`approvals\<L1>\<L2>\` + `approvals-index.xlsx`（批件 PDF）、`extract\{briefs,phrases}\`（写作模式提取物，SSOT 层）。`sections\` 是空白表分节的生成物，不手放原件。`_DataBase` 侧不设伦理桶：原件按家族落 `{DEL}\retired-_ethics\<family>\`，带 sha256 台账。
- **批件原件**：仅保留日期 ≥ 2023-11-10 的进 `{lib_root}\_ethics\approvals\<L1>\<L2>\`，并在 `approvals-index.xlsx` 登记。日期取批件批准日 / 文件标注日（能确定者；不能确定则按上条待判、留原夹、不得自填日期）；**早于 2023-11-10** 的批件原件 → `{DEL}`。分类口径见本节，不另造 approvals 路径。
- **临床研究方案 + 知情同意书**：随所在家族整夹退役进 `{DEL}`，不落 `sections\`；文件名保留 `<CODE>__` 前缀便于回溯。harvest 只抽写作模式进 `extract\`，原件不留 `_DataBase`。
- **`_DataBase\.lab\ethics` 子树**：禁止再建（→ 总图退役禁建表）；`.lab` 根其它历史档只读口径不变。
- 申请包/申报原件不是批件：随家族退役进 `{DEL}`，不落 `{lib_root}\_ethics\sections\`。`{lib_root}\_ethics` 只收批件 PDF + 索引 + 提取层。
- `{doc_root}` 目录命名 → §N2（`zone-docs.md`）。

## 4 journals 契约

- `{lib_root}\_journals\index.csv` 列见该库 `README.md`（单表，不再派生 xlsx）；关键：`jcr_year`（版本年）、`metric_year`（指标年）、`layer`、`l1/l2`、`whitelist`（含 `submitted` / `reviewed` / `bmc` / `mdpi`）、`queried_at`。
- **每年跨年后 7 月**按新 JCR 年版整表重建一次；旧表连同压缩前分层 CSV 移 `{DEL}`，不逐行手改。
- 选刊侧私有数据（投过/选刊/审稿白名单 `whitelist-submitted.csv`、投稿先验 `submission-prior.jsonl`）打平在 `_journals\` 内，**不建年夹**。
- 名单本体（blacklist/graylist/whitelist-bmc/submission-urls）仍在 MY-SKILLS `find-journal/data\<year>\`。
- 期刊版式本地记录放 `format-records\`，不写入 `index.csv`。记录分选过与投过两档，投过的一档才含版式本身和当时须知的副本。两档内容和复核处置见 `projects\manuscript-docx.md` 中精简 QC 一条之后的版式各条。
- 子工程候选刊**只用 csv/xlsx**：`ref\citation\journals.csv` + 合并笔记 `ref\citation\_notes.md`；被替代原稿进 `ref\tmp\`。选刊结果只交到 Downloads、桌面或聊天时，不算记录，还须写入该课题的 `ref\citation`。

## 5 索引与巡检（harvest-watch）

`{lib_root}\_library\INDEX.md` 的 Harvest watch 段是**索引清单**：只列路径、形态、计数、复查节奏
（`_references/_lit-bank/index.csv`、`_references/index.csv`、`_journals/index.csv`、`_journals/l1-l2-map.csv`、`_journals/whitelist-submitted.csv`、`_journals/submission-prior.jsonl`、`_ethics/approvals-index.xlsx`、`_glossary/index.csv` + `_glossary/banks/` 的 jsonl 与 `glossary.db`、`lab-ref-ranges` 工作簿、`scanner-registry` 工作簿与 `protocol-registry.csv`）。
`authors\` 已退役，原夹在 `{DEL}\_keep-do-not-purge\_by-function\authors-retired-20261231\`，不进 Harvest watch。

**禁止**把 PDF 全文、批件扫描、期刊全量行抽进技能正文；技能只引用路径与列名。

## 6 迁移与临时件

- 库内改名/移动：保留 `MOVED-FROM.md` 记录；被替代原件进 `{DEL}\_by-project\<task>\superseded\`。
- 收工进 `{RAW}\<family>\<slug>\paper\` 前（`accepted` 已退役），子工程的临时/中间/旧版/试跑一律 `ref\tmp\`；**禁止自动进 `{DEL}`、禁止自动删**。

- `{lib_root}` 下深度 ≤3 层（数据年份目录除外）。**不预建空 L1/L2**；L2 判不出落 `<L1>\_unmapped\`，索引标 `needs_owner`，不硬凑。现行未映射夹名是 `_unmapped`；盘上若仍有 `pending-L2` 等旧名，改名为 `<L1>\_unmapped\`，文件仍不硬编进 index。不要把某席 README 里的旧 L2 表当 SSOT。
- 库内**不建 `archive\`**；旧表或过窗记录整表或整批移 `{DEL}`，并在 `MOVED-FROM.md` 记一行。
- 根上现役说明文件是 `README.md` / `INDEX.md` / `MOVED-FROM.md`。盘已打平：不再有树级 `personal\` / `base\` 目录；`lit-bank` 的 personal/base 只是 `index.csv` 的 `layer` 字段。`STRUCTURE.md` 里出现的 `personal/base` 人读层是史证，勿据此重建目录。
