# 历史数学图书译稿：14本已恢复至main（2026-10-27）

> **私有源码归档，不是出版验收。** 2026-10-27已将原先只存在于迁移分支的14本图书纳入主分支main，并保留全部待审核标记`.migration-pending`。原有10本图书的近期TeX合并内容未覆盖。

- [恢复提交 df02b82](https://github.com/jackxiang0329-source/ruoshui_math_tran/commit/df02b82d6e39830b2903d99bf10e27538dbc94f3)；[当时的24本总目录](https://github.com/jackxiang0329-source/ruoshui_math_tran/blob/b90c7400a468e656c205e7123c0497ecf50203f4/CATALOG.md)。
- 旧来源`jackxiang0329-source/math-book-translations`，原main SHA `29622c68b3ad863a770ca1708da4d4cf383732af`。
- 14本共714个历史来源文件；已迁的**696份原始文件Git SHA全部相符**；**18份历史PDF/ZIP仍未迁入**，不应声称恢复完成。
- 旧来源仓库API当前返回404，尚不能区分删除、改名或权限失效；原始完整Git提交历史没有并入main。
- [固定历史迁移快照](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/ece5a9c1ce76afbcc2dc660d3da2364045e2f9ea)和[PR #40](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/40)保留审计用途，**不要把旧文件树覆盖现在的main**。分支历史通过双亲归档合并纳入主分支；后续读取固定提交，不依赖临时分支名称。

## 主分支已恢复的14本历史图书

1. [zorich](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/zorich-analysis-solutions-zh/) — `zorich-analysis-solutions-zh`；已复制 1/4 份原始文件，尚缺 3 份历史 PDF/ZIP。
2. [伽罗瓦理论导论【Hernandez-Laszlo】](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/hernandez-laszlo-galois-theory-zh/) — `hernandez-laszlo-galois-theory-zh`；原始文件已全量复制（仍未完成数学及出版验收）。
3. [分析的历史及若干问题](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/garding-history-of-analysis-zh/) — `garding-history-of-analysis-zh`；原始文件已全量复制（仍未完成数学及出版验收）。
4. [哥德巴赫猜想：选论](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/goldbach-conjecture-essays-zh/) — `goldbach-conjecture-essays-zh`；已复制 18/19 份原始文件，尚缺 1 份历史 PDF/ZIP。
5. [实分析与复分析基础【Aksoy】](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/aksoy-real-complex-analysis-zh/) — `aksoy-real-complex-analysis-zh`；原始文件已全量复制（仍未完成数学及出版验收）。
6. [数学分析中的极限级数和连分数积分](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/analysis-limits-series-integrals-zh/) — `analysis-limits-series-integrals-zh`；已复制 9/11 份原始文件，尚缺 2 份历史 PDF/ZIP。
7. [数学分析中的问题与定理【波利亚】](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/polya-problems-and-theorems-analysis-zh/) — `polya-problems-and-theorems-analysis-zh`；已复制 120/123 份原始文件，尚缺 3 份历史 PDF/ZIP。
8. [数学分析习题集【Piotr Biler】](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/biler-analysis-exercises-zh/) — `biler-analysis-exercises-zh`；已复制 24/25 份原始文件，尚缺 1 份历史 PDF/ZIP。
9. [数学分析原理【Rudin】](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/rudin-principles-analysis-zh/) — `rudin-principles-analysis-zh`；已复制 20/23 份原始文件，尚缺 3 份历史 PDF/ZIP。
10. [数论中未解决的问题](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/unsolved-number-theory-problems-zh/) — `unsolved-number-theory-problems-zh`；已复制 28/29 份原始文件，尚缺 1 份历史 PDF/ZIP。
11. [未解决的数学问题](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/unsolved-mathematical-problems-zh/) — `unsolved-mathematical-problems-zh`；已复制 5/6 份原始文件，尚缺 1 份历史 PDF/ZIP。
12. [未解决的数论及几何问题](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/unsolved-number-theory-geometry-zh/) — `unsolved-number-theory-geometry-zh`；已复制 52/53 份原始文件，尚缺 1 份历史 PDF/ZIP。
13. [精进数学分析能力【Ovidiu Furdui】](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/furdui-refine-analysis-zh/) — `furdui-refine-analysis-zh`；已复制 83/84 份原始文件，尚缺 1 份历史 PDF/ZIP。
14. [贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译）](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/main/books/berkovich-math-olympiad-zh/) — `berkovich-math-olympiad-zh`；已复制 29/30 份原始文件，尚缺 1 份历史 PDF/ZIP。


## 核查与恢复顺序

1. 对照[迁移总台账](legacy-translation-archive-2026-10-26.json)、[逐文件SHA与18份缺件清单](legacy-translation-archive-2026-10-26.json)，保留所有历史Git对象。
2. 如有旧库管理权限，检查是否改名、删除或无法访问，能恢复时优先备份18份旧PDF/ZIP及原仓库完整历史；参考[旧库恢复/归档检查表](legacy-source-snapshot/RETIREMENT_CHECKLIST.md)。
3. 在GitHub Actions的Runner执行恢复后运行目录、哈希和TeX依赖回归；此前确有Runner在任何step前失败，不能假定CI或XeLaTeX已通过。
4. 每本书还须独立完成数学、插图、排版、版权核对及真正的PDF逐页验收。未完成前不得移除`.migration-pending`或自动公开发布。

本文件只记录历史迁移状况和恢复入口，不代表14本书已具备出版条件。


## 2026-10-29：历史迁移JSON双台账无损合订

原两份 `legacy-translation-inventory-2026-10-26.json` 和 `legacy-translation-blobs-2026-10-26.json` 已归入 [统一迁移审计档案](legacy-translation-archive-2026-10-26.json)，分别封存原始JSON文本、历史Git Blob SHA-1及 UTF-8字节数。原14本书、714条来源记录、696份已复制与18份留在源库的文件状态未被更改。旧脚本通过 `scripts/verify_legacy_migration.py` 的数据读取接口恢复原文，不能把文件精简当成权利审查或迁移完整性放行。


## 2026-12-14：历史审计谱系归并

本次仅保留历史提交可达性及修正上述导航，不恢复旧译稿、不改变任何书稿、构建、质检或发布门禁。递归树对照固定历史候选 `ece5a9c1ce76afbcc2dc660d3da2364045e2f9ea`（2174 文件项）、恢复提交 `df02b82d6e39830b2903d99bf10e27538dbc94f3`（1850 项）、本次归并前 main `eed6848b028aeb3422a6c0fbe396063fa10da73e`（1080 项）：历史候选有1737项的原blob出现在恢复提交或当时main，437项未找到相同blob；这437项需要逐项判断是否为已更新稿、迁移、删减或独有成果，不宣称内容已全部等价迁入。现行合订审计JSON中两份 raw_json 与历史候选原文件逐字一致，原blob和714/696/18计数一致。18份源库缺件与原外部仓库完整历史仍待恢复；此归档合并只纳入本仓库旧分支历史，不等于翻译、数学、版权、编译或出版验收。保留现行迁移待审标记，不发布。
