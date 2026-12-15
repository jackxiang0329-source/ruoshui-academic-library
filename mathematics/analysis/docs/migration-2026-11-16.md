# 数学分析资料跨仓库迁移

以[逐文件清单](migration-2026-11-16.tsv)记录源提交、原路径、目标路径和 Git Blob SHA。清单固定为迁移时的快照，后续修改以项目历史为准。

| 原仓库 | 文件数 | 内容 |
| --- | ---: | --- |
| [数学翻译仓库](https://github.com/jackxiang0329-source/ruoshui_math_tran/tree/b90c7400a468e656c205e7123c0497ecf50203f4/books) | 420 | 9 套数学分析译著，包括源码、插图、进度、勘误和质检 |
| [数学讲义仓库](https://github.com/jackxiang0329-source/ruoshui-math-notes) | 218 | 数列上下极限、两套 TikZ 百图、专题译稿和所需版式文件 |
| [数学题库归档](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive/tree/2fe44defe084ca176c712a6995f171339b411fb8) | 30 | 北大、清华微积分与数学分析题库项目 |
| [数学交付归档](https://github.com/jackxiang0329-source/math-delivery-packs/tree/8d6a9c8fece1cc0e1132d9e8d8993f2660846141) | 11 | PDF、ZIP 和大学生数学竞赛辅导源稿 |
| [组卷系统](https://github.com/jackxiang0329-source/ruoshui-math-exam/tree/c115d92e5f28cefe92de607528ac3c5927389d65) | 12 | 北大、清华高等数学与微积分课程作业和考题 |
| 合计 | 691 | |

《数学分析习题演练》《数学分析习题课讲义》和《数学分析习题集：中高难度1000例》从本仓库旧根目录整理至 [books/](../books/)。北大、清华资料分为两个独立工程，题号、来源台账与排版入口各自维护。

[成品索引](../resources/)同时列出本库成品与交付归档。考研、高考和竞赛整套试卷中的微积分章节随原套题维护。跨学科《数学千图》合订本留在讲义仓库，引用本仓库的高等数学与复变函数图源。

归集后修复了高校微积分题库的两处 CSV 引号及试卷题目锚点计数。上述四个文件的原始 Blob 可在[迁移提交](https://github.com/jackxiang0329-source/ruoshui-math-analysis/commit/1db999365a454bc9d613816c1d97c2eba3cc4625)查看。

## 补充迁移

| 来源 | 文件数 | 去向 |
| --- | ---: | --- |
| [数学交付归档](https://github.com/jackxiang0329-source/math-delivery-packs/tree/04cc74e3602526c43262edb247ef8585fa978a84) | 5 | [教材与竞赛训练的 PDF、ZIP](../resources/) |
| [考研数学历史归档](https://github.com/jackxiang0329-source/ruoshui_math_kaoyan/tree/978aaabe15752f3fe43def9eab813ae005f322a0) | 4 | [反函数与极限补充练习的源码及核验记录](../books/calculus-reference-exercises/) |

[补充迁移清单](migration-followup-2026-11-16.tsv)记录每个文件的原路径、源提交及 Git Blob SHA。仍由交付归档提供的文件见[下载索引](../resources/)。补充练习的题干与原归档 PDF 的同版关系待核，先按参考练习保存。
