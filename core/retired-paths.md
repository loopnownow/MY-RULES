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
| `0script` 旧根 / 课题根 `0script\` | 禁止再建；改用 `{code_root}\tools\<group>\` |
| 活兄弟根 `R&P` | 禁止再建；申请包 → `_DataBase\_grants\<year>\`；评阅 → `_DataBase\_reviews\{peer,grants,thesis}\<year>\`（细则 `zone-database.md`） |
| retired path: `_Docs\_code` | 禁止再建；脚本在 `{code_root}`；壳与索引在 `{DEL}` |
| `_DataBase\_lab\ethics` | 禁止再建该子树；批件留存 → `library-taxonomy.md` §3 |
| 勿建 `_code\04-analysis\stats-analysis` | 禁止再建；改用 `{code_root}` |
| 课题根或 `ref\` 下的 `results\` / `analysis\` / `materials\` / `exec\` / `code\` / `gates\` / `writing-refs\` / `raw-pre\` | 禁止再建；改用 `ref\` 地图（`project-ref-layout.md`） |
| `harvest-sources-park` 吸收批次夹 | 禁止按旧批次名再建；原件去向见 `aliases.yaml` |
| `<family>\_share\ethics` / `_DataBase` 伦理桶 | 禁止再建；伦理材料不进 `{RAW}`；批件与提取物 → `{lib_root}\ethics\`（`library-taxonomy.md` §3） |

