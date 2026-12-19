---
name: retired-paths
description: L1 子页：退役禁建表——禁止再建的旧根 / 旧夹与去向（机器来源 aliases.yaml 的 status: retired）。
up: My rule.md §5
---

# 退役禁建表

下列名称勿重建；机器来源是 `aliases.yaml` 中 `status: retired` 的条目。

| 名称 | 去向 |
|---|---|
| `00ds` 旧根 / 夹名 `00ds` | 禁止再建；改用 `{RAW}`。活引用算 QC 发现，不得当 legacy 保留 |
| `0script` 旧根 / 课题根 `0script\` | 禁止再建；改用 `{CODES}\tools\<group>\` |
| 活兄弟根 `R&P` | 禁止再建；申请包 → `{lib_root}\_grants\<year>\`；评阅 → `{lib_root}\_reviews\{peer,grants,thesis}\<year>\`（细则 `zone-database.md`） |
| retired path: `_Docs\_code` | 禁止再建；脚本在 `{CODES}`；壳与索引在 `{DEL}` |
| `_DataBase\_lab\ethics` | 禁止再建该子树；批件留存 → `library-taxonomy.md` §3 |
| 勿建 `_code\04-analysis\stats-analysis` | 禁止再建；改用 `{CODES}` |
| 课题根或 `ref\` 下的 `results\` / `analysis\` / `materials\` / `exec\` / `code\` / `gates\` / `writing-refs\` / `raw-pre\` | 禁止再建；改用 `ref\` 地图（`project-ref-layout.md`） |
| `harvest-sources-park` 吸收批次夹 | 禁止按旧批次名再建；原件去向见 `aliases.yaml` |
| `<family>\_share\ethics` / `_DataBase` 伦理桶 | 禁止再建；伦理材料不进 `{RAW}`；批件与提取物 → `{lib_root}\ethics\`（`library-taxonomy.md` §3） |
| `accepted` stage folder | retired; read as `reviewing`; closeout -> `{RAW}\<family>\<slug>\paper\` |
| `archived` cold folder | retired; read as `{RAW}\<family>\<slug>\paper\` |
| `_DataBase\Family` | retired; families at `_DataBase\<family>\`; `dict.db` -> `_DataBase\dict.db` |
| `{RAW}` 库预览页 `*-库预览.html` / `DB-QC-OVERVIEW.html` | retired from live `{RAW}` (2026-12-19); moved to `{DEL}\_DataBase\` keeping relative path; do not regenerate into `{RAW}` |

路径沿革（压缩）：2026-11-28 家族桶由 `_DataBase\<family>\` 迁入 `_DataBase\Family\<family>\`。2026-12-19 `Family` 容器退役，家族回到 `_DataBase\<family>\`，全局字典为 `_DataBase\dict.db`。各家族与 `_PHI` 的 `目录说明.md` 不再重复这段迁移记录；`.Del` 里当时的 park 路径仍按当时落点保留。

