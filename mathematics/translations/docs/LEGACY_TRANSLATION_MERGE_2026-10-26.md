# 旧数学译著仓库整合审计与迁移台账（2026-10-26）

> 本文统计对象为 GitHub Draft PR #40 的 `consolidation/import-legacy-books-2026-10-26` 分支，不是 `main`；旧仓库 `math-book-translations` 未删除、未归档、未修改。

## 当前实测状态

- 原始来源：14个项目、714份原始Git文件；迁入并对照原Git blob SHA：**696/714**。
- 14 个项目都有唯一的规范目录；**3** 个源目录的全部原始文件在整合分支中齐备，其余 11 个只缺 18 份历史 PDF/ZIP。
- 18 份未迁入大文件继续保留旧私有仓库；这不等于已完成完整归档，也不代表版权授权。
- 总索引：`books/catalog.json` / `CATALOG.md` 当前 24 本（原有10本+旧库14本）。
- 校正旧台账遗漏：Biler 24/25、Richard K. Guy 28/29、未解决数学问题 5/6、Furdui 83/84；另两本本轮新增数论与几何52/53、贝尔科维奇29/30。
- 消除整合分支中两处 SHA 一致重复目录：`books/goldbach-selected-essays-zh` 与 `books/analysis-limits-series-fractions-zh`；各自规范保留 `books/goldbach-conjecture-essays-zh` 和 `books/analysis-limits-series-integrals-zh`，旧源仓库未变。

## 逐书完整性

| 原始项目 | 目标工程 | 已迁/原始 | 缺项 |
|---|---|---:|---|
| zorich | `books/zorich-analysis-solutions-zh` | 1/4 | 3份PDF/ZIP |
| 伽罗瓦理论导论【Hernandez-Laszlo】 | `books/hernandez-laszlo-galois-theory-zh` | 78/78 | 无 |
| 分析的历史及若干问题 | `books/garding-history-of-analysis-zh` | 5/5 | 无 |
| 哥德巴赫猜想：选论 | `books/goldbach-conjecture-essays-zh` | 18/19 | 1份PDF/ZIP |
| 实分析与复分析基础【Aksoy】 | `books/aksoy-real-complex-analysis-zh` | 224/224 | 无 |
| 数学分析中的极限级数和连分数积分 | `books/analysis-limits-series-integrals-zh` | 9/11 | 2份PDF/ZIP |
| 数学分析中的问题与定理【波利亚】 | `books/polya-problems-and-theorems-analysis-zh` | 120/123 | 3份PDF/ZIP |
| 数学分析习题集【Piotr Biler】 | `books/biler-analysis-exercises-zh` | 24/25 | 1份PDF/ZIP |
| 数学分析原理【Rudin】 | `books/rudin-principles-analysis-zh` | 20/23 | 3份PDF/ZIP |
| 数论中未解决的问题 | `books/unsolved-number-theory-problems-zh` | 28/29 | 1份PDF/ZIP |
| 未解决的数学问题 | `books/unsolved-mathematical-problems-zh` | 5/6 | 1份PDF/ZIP |
| 未解决的数论及几何问题 | `books/unsolved-number-theory-geometry-zh` | 52/53 | 1份PDF/ZIP |
| 精进数学分析能力【Ovidiu Furdui】 | `books/furdui-refine-analysis-zh` | 83/84 | 1份PDF/ZIP |
| 贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译） | `books/berkovich-math-olympiad-zh` | 29/30 | 1份PDF/ZIP |

## 18份未复制的大文件（在旧私有仓库保留）

- **zorich** / `Mathematical Analysis I (Vladimir A. Zorich) .pdf`：3030444 bytes；Git SHA `3eaeccd64ee75e171cb97b4ea8d5afddafbac788`
- **zorich** / `Mathematical Analysis II (Vladimir A. Zorich) .pdf`：6253327 bytes；Git SHA `d349c799ab493ba751c4fce94de5144571e302cf`
- **zorich** / `zorich_solutions.pdf`：1204418 bytes；Git SHA `34e71465fee8c60558e84abd15fd611080cd58e8`
- **哥德巴赫猜想：选论** / `哥德巴赫猜想：选论.pdf`：1247752 bytes；Git SHA `a7b42011159f297b721e5c95e409aa6dad86bd31`
- **数学分析中的极限级数和连分数积分** / `数学分析中的极限级数和连分数积分.pdf`：1347637 bytes；Git SHA `02b491e77e8f08035f7457022b1d30db0a53b9e4`
- **数学分析中的极限级数和连分数积分** / `数学分析里面的极限级数和连分数积分（英文版）.pdf`：1690904 bytes；Git SHA `bb8da211129d924fbccfd94c48327ad1fb35832c`
- **数学分析中的问题与定理【波利亚】** / `合订本/数学分析中的问题与定理（合订本）.pdf`：3340653 bytes；Git SHA `05ef1c814b1bf6676db518fe53bfdd28b9796689`
- **数学分析中的问题与定理【波利亚】** / `第一册/数学分析中的问题与定理（第一卷）.pdf`：2144917 bytes；Git SHA `7264bd751dc47f7fda7c4c7cb529002c6c7e491a`
- **数学分析中的问题与定理【波利亚】** / `第二册/数学分析中的问题与定理（第二卷）.pdf`：2004798 bytes；Git SHA `0b6a4e762d50273ba87b17d4570fd657f84a9f2b`
- **数学分析习题集【Piotr Biler】** / `数学分析习题集【Piotr Biler】.pdf`：1648706 bytes；Git SHA `3662324f2b0e761bdfe0fb0128c43c64e9838932`
- **数学分析原理【Rudin】** / `rudin_en.pdf`：1819407 bytes；Git SHA `69591d197ed4ff40cc16b6d1f6daef0fcae25136`
- **数学分析原理【Rudin】** / `归档压缩包/数学分析原理【Rudin】.zip`：3687084 bytes；Git SHA `e51903fcafabaa37be127a4daecd7ed25ac77fb2`
- **数学分析原理【Rudin】** / `数学分析原理.pdf`：1800108 bytes；Git SHA `cbfaae82ae26a1dc4761eebc2dfdb257bfa94498`
- **数论中未解决的问题** / `数论中未解决的问题.pdf`：3188316 bytes；Git SHA `3a2c5e296d00db8bec82ae725040e50a8ee53b69`
- **未解决的数学问题** / `未解决的数学问题.pdf`：2367234 bytes；Git SHA `5336eb5b34bf09329b5d953c024ae71af11b14d7`
- **未解决的数论及几何问题** / `未解决的数论及几何问题.pdf`：2552053 bytes；Git SHA `0667ea4da798d4e199dcfdd9c34eab28dacd025d`
- **精进数学分析能力【Ovidiu Furdui】** / `精进数学分析能力.pdf`：1789355 bytes；Git SHA `6b7a8d8e0a8529da47570896a156affb9bf40e3a`
- **贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译）** / `Berkovich.pdf`：1346815 bytes；Git SHA `79af1120e9bdce4e5e47dc1440d88757741650e8`

## 质量边界

1. 迁移只核对源码和素材的 Git blob SHA；尚未证明任一本数学内容或排版达到出版要求。
2. 14个迁入工程均须受 `.migration-pending` 门禁保护；未经人工数学、中文、图形、XeLaTeX、PDF视觉及公开授权审核，不得自动构建正式 Release。
3. 原仓库 `_history/` Git bundle 与原始提交历史尚未合并；直到另行确认完整历史、归档策略、版权许可，不删除或归档旧仓库。
4. GitHub Actions 的 `Check book catalog` 近期仍出现没有步骤日志的失败；不能将此类失败解释为 LaTeX 自身出错或测试通过。

机读SHA核验与缺件信息：[`legacy-translation-inventory-2026-10-26.json`](legacy-translation-archive-2026-10-26.json)。


## 本轮增量：清单交叉校验与发布门禁（2026-10-26）

- 在整合分支新增并强化 `scripts/verify_legacy_migration.py`，将逐书汇总台账与714条逐文件 Git blob 来源清单按项目、相对路径、状态、字节数和SHA交叉对账；检测重复目标、路径逃逸、缺少独立工程文件、遗漏待审标记及迁移状态回退。
- `scripts/verify_legacy_migration.py --verify-blobs-only` 继续负责对**已在目标树里的696份文件**实际计算 Git blob SHA。两种检查模式职责不同：清单内部一致性不能替代字节哈希校验，字节哈希通过也不能替代数学/版权/排版终审。
- 新增 `scripts/test_legacy_migration.py`，对错误SHA、误删发布门禁、数量漂移、重复目标和非法路径等问题设计回归测试；已加入 `.github/workflows/book-catalog.yml`，使相应清单、检查脚本或工作流发生变化时触发 PR 校验。
- 经连接的GitHub工具直接对两份JSON进行独立比对：14个项目映射、714份记录、696份已迁、18份仅存旧库，**未发现清单间差异**。此外直接逐一读取了14本的 `.migration-pending` 和 `main.tex`，两类文件在目标分支中均为14/14。
- 尚在来源仓库留存的18份归档由**17个PDF与1个ZIP**组成，合计42,463,928字节（约40.50 MiB）。这不是缺失的章节TeX；迁入与否须遵守版权与内部保存策略，**不得因“凑齐714”而自动公开或发布这些文件**。
- GitHub Actions `Check book catalog` 的最新已查看运行编号 `40333139184` 为 `failure`，该作业的 `steps=null`、`logs_url=null`。故本轮不能宣称Python单测、全部Git blob SHA计算、XeLaTeX或PDF验收在Runner上成功。
- PR #40维持Draft。解除 `.migration-pending` 必须逐书留存数学与原文复核、中文校审、可复现构建、PDF视觉审阅、图像/原著权利审查和审核记录；不能因迁移台账一致就解锁正式Release。

下一次可执行检查：
```bash
python3 -m unittest discover -s scripts -p 'test_legacy_migration.py'
python3 scripts/verify_legacy_migration.py
python3 scripts/verify_legacy_migration.py --verify-blobs-only
python3 scripts/update_book_catalog.py --check
```

