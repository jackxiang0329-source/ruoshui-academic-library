# 三千弱水 · 当前项目状态与续审入口

> 更新于 2026-11-30。本页只保留最新状态，不再堆叠历次题号累计记录。精简前逐批历史可在 [备份分支](https://github.com/jackxiang0329-source/ruoshui-math-analysis/blob/backup/pre-simplify-2026-11-22/docs/CONTINUE.md)恢复。

## 项目入口

| 模块 | 主入口 | 进度或质量说明 |
|---|---|---|
| 考研数学分析、高等代数 | [真题与解析](../exams/graduate-entrance-problems/) | [当前进度](../exams/graduate-entrance-problems/PROGRESS.md) · [来源缺口](../exams/graduate-entrance-problems/SOURCE_GAPS.md) · [勘误](../exams/graduate-entrance-problems/ERRATA.md) |
| 数学分析书籍、练习及讲义 | [books](../books/) | 各书内 `PROGRESS.md`、`ERRATA.md`、`qa/` |
| 译著与习题译解 | [translations](../translations/) | 各译著的来源、译审与版本文件 |
| 专题与竞赛 | [topics](../topics/) | 各专题说明及质量记录 |
| 独立发布 PDF / ZIP | [resources](../resources/) | [文件清单](../resources/README.md) |

更多按项目整理的导航在 [CATALOG](CATALOG.md)，编译命令在 [build](build.md)。

## 研究生入学考试数学分析真题集解（三册，2026-11-30）

[首批主稿及来源、质检台账](../exams/liang-math-analysis-exam-solutions/README.md)：六个标称页段（5份MD+1份TXT）均已入库，标称覆盖1,167/1,167页段；201–400 TXT已核对10,416行、609,756字节并保留于source-original/。合订OCR内部卷序为上→下→中，书稿按上→中→下整理。上册1.1第1–17题已整合唯一主稿，第8题原解校正、第9题四个应用极限、第10题两类极限、第11题六个小问、第12题三类幂和极限、第13题十个n项和极限、第14题Riemann和定理及22个应用极限、第15题对数和、第16题十类乘积极限、第17题七类加权和均已复核；第13(6)、第13(9)、第14(6)、第14(20)、第15题余项估计、第16(6)指数化简、第17(6)端点尾项控制均已校正，第16(8)平方根与n次根的原印歧义保留待核；下一断点第18题（原件第1079行）。424处图片引用、OCR逐页完整性及整书终验仍未完成；第8–11题内容段已用XeLaTeX+ctexbook完成8页兼容性编译，第12–13题内容段另通过7页，第14题段通过4页，第15–16题段通过3页，第17题段通过2页；这些不是ElegantBook整稿编译。ElegantBook整稿编译仍待验收。独立Actions工作流已配置，但相关运行均在runner分配前失败（runner_id=0、steps为空），未执行正式构建，PDF尚未生成。与既有高校真题按来源交叉去重，中文书优先。

## 数学分析习题集七册（2026-11-30）

[原文及统一分册索引](../books/math-analysis-exercise-collections/README.md)：林源渠上下册、邹应一册、李傅山王培合三册、布朗克中文译本。13份附件标称2486页，实际已传12份（94,809行、4,884,764字节，SHA与附件一致）；201–400段因文件读取接口未返回正文，尚待按清单SHA补传。七册章节已定位，不与其他同名习题集混合；先补唯一缺口，再逐册复审、详解和编译，中文书先于英文，不重复归档。

## 新增法文数学分析三卷（2026-11-29）

[Kaczor–Nowak 三卷中文题解](../translations/kaczor-nowak-analysis-problems-zh/)已合并六份法文来源并写入首批30道题详解。下一断点：第一卷 I.1.13、第二卷 I.1.11、第三卷 I.1.9。后续直接续写各卷主稿，不重复归档；[进度与质检](../translations/kaczor-nowak-analysis-problems-zh/progress.md)记录正式编译与原图待核状态。

## X–ENS 数学口试习题集（2026-11-29）

[代数三卷、分析两卷](../translations/francinou-gianella-nicolas-oraux-x-ens-zh/)已合并九份来源并写入首批23道中文题解。下一断点：代数 I、II、分析 I、II 均为1.6，代数 III 为1.4。直接续写现有主稿；[质检台账](../translations/francinou-gianella-nicolas-oraux-x-ens-zh/progress.md)记录待编译和原图核对事项。

## Balac–Sturm 大一代数与分析教材（2026-11-29）

[代数与分析第2版](../translations/balac-sturm-algebre-analyse-zh/)已合并六份来源，写入第1章核心正文与第2章8道编号题详解。下一断点：第1章全文补漏及第2章2.1起理论正文；之后推进第3章。不重新归档。[质检台账](../translations/balac-sturm-algebre-analyse-zh/progress.md)保留未编译和原图待核状态。

## Balac–Chupin 大二分析与代数教材（2026-11-29）

[配套大二教材](../translations/balac-chupin-analyse-algebre-zh/)六份来源按13章合并为五组，第一章核心正文及16道编号习题详解已提交。下一断点：第一章理论、原解、例证与 Maple 算例补漏；第2章函数列从1–200文件2653行继续。不重复录入已有题号。[质检台账](../translations/balac-chupin-analyse-algebre-zh/progress.md)记录原图与正式编译待核项。

## 四部法文教辅（2026-11-29）

- [1850 道数学口试习题（Luc Moisotte）](../translations/moisotte-1850-exercices-zh/)：首批15题。下一断点：第一章第3节关系，第1题（1–200文件359行）。[质检台账](../translations/moisotte-1850-exercices-zh/progress.md)。
- [数学分析习题集（MPSI）（David Delaunay）](../translations/delaunay-exercices-analyse-zh/)：首批8题。下一断点：第1章理论1.1–1.3补齐，随后习题9（1–200文件7489行）。[质检台账](../translations/delaunay-exercices-analyse-zh/progress.md)。
- [代数与概率论（第3版）（Xavier Gourdon）](../translations/gourdon-algebre-probabilites-zh/)：首批8题。下一断点：第一章理论1.1–1.2补齐，随后1.3节习题9（601–800文件735行）。[质检台账](../translations/gourdon-algebre-probabilites-zh/progress.md)。
- [数学分析（第3版）（Xavier Gourdon）](../translations/gourdon-analyse-zh/)：首批5题。下一断点：第一章1.1–1.5理论补齐，随后第2节度量空间中的数列（1001–1200文件2052行）。[质检台账](../translations/gourdon-analyse-zh/progress.md)。

四部共70,093行法文来源及36道首批中文题解，逐题续写既有主稿，不重复归档；图片及正式编译尚待验收。

## 法国数学高级教资竞考两部教材（2026-11-29）

- [数学高级教资口试专题讲义](../translations/agregation-lecons-oral-zh/)：首批4道编号题解。下一断点：口试说明、专题101和230原文补漏，再按原书专题续录。[进度及质检](../translations/agregation-lecons-oral-zh/progress.md)。
- [数学高级教资内部竞考教程](../translations/franchini-jacquens-agregation-interne-zh/)：首批9道编号题解。下一断点：第一章第II节其余理论，原习题10（401–600文件2688行）。[进度及质检](../translations/franchini-jacquens-agregation-interne-zh/progress.md)。

七份来源归并共36,669行、396处图片引用；后续仅增量推进现有主稿。作者待核、图像缺失及正式编译阻塞如台账所示。

## Arnaudiès–Fraysse 数学教程四卷（2026-11-29）

[四卷中文主稿](../translations/arnaudies-fraysse-cours-mathematiques-zh/)首批22道编号题（8、5、3、6）已提交。13份原始MD全文已上传并通过逐份Git blob SHA校验（89,908行，7,093,108字节），见[原始法文材料](../translations/arnaudies-fraysse-cours-mathematiques-zh/source-fr/)；10份[配套法文解答](../translations/arnaudies-fraysse-cours-mathematiques-zh/solutions-source-fr/)也全部入库并校验（69,119行、4,434,667字节），两套原文共23份MD、4,350个合订页；四卷分界见进度台账。下一断点：第一卷I.2、第二卷I.3、第三卷第一章补齐及II.1习题1和5、第四卷I.2。详见[进度与勘误](../translations/arnaudies-fraysse-cours-mathematiques-zh/progress.md)。后续集中续写各卷main.tex，不新增零散章节文件；正式编译与原图核验待完成。

## Edwards 积分学专论两卷（2026-11-29）

[原始MD工程与校验清单](../translations/edwards-integral-calculus-zh/)10份英文MD已全文入库，合订页1–1954、85,809行、4,356,837字节，10/10 Git blob SHA与原附件一致。第二卷从801–1000文件6307行开始；630处图片引用原样保留，原图待核。本轮未开展中文重构、习题详解或正式编译，后续按两卷原书顺序集中维护主稿。

## Gradshteyn–Ryzhik 积分学大典第八版及勘误（2026-11-29）

[原始MD及勘误索引](../translations/gradshteyn-ryzhik-integral-tables-zh/)6份英文MD完整入库，合订页1–1177、83,522行、3,489,538字节，6/6 Git blob SHA与原附件一致。勘误起于1001–1177文件第9864行，文档注明2019-01-27；原书与勘误均保留，不覆盖原公式。20处图片引用保留，原图待核。中文重构、勘误对应、逐条公式复审和正式编译待开始。

## 三本积分学英文教材（合订01）（2026-11-29）

[原始MD及分书索引](../translations/english-integral-textbooks-01/)8份英文MD覆盖合订页1–1557，64,990行（LF计数）、3,677,270字节，8/8 Git blob SHA 与附件一致，79处图片引用保留。第二本始于201–400文件第6634行，第三本始于1001–1200文件第2614行。原图、公式数学复审、中文重构及正式编译待开展；不重复归档。

## 三本积分学英文教材（合订02）（2026-11-29）

[原始MD及分书索引](../translations/english-integral-textbooks-02/)8份英文MD覆盖合订页1–1600，60,667行、3,771,628字节，8/8 Git blob SHA 与附件一致，80处图片引用保留。第二本始于401–600文件第4686行，第三本始于1001–1200文件第2460行。原图、末尾索引完整性、公式数学复审、中文重构及正式编译待核，不重复归档。

## 五本英文解题书籍（合订01）（2026-11-29）

[原文与分书索引](../translations/english-problem-solving-books-01/)7份英文MD，文件名合订页1–1369，63,289个LF分隔行、4,551,479字节，7/7 Git blob SHA与附件一致，648处图片引用保留。五本书的分界详见索引。第一本OCR明显缺段，第五本为索引书，不将题量宣称为已复审题数。原图、公式、题面完整性及中文重构、编译待核；不重复归档。

## 五本英文解题书籍（合订02）（2026-11-29）

[原文及分书索引](../translations/english-problem-solving-books-02/)8份英文MD，文件名合订页1–1548，48,794行、2,722,332字节，8/8 Git blob SHA与附件一致，207处图片引用保留。五本书的分界及章节点见各书索引。第五本原书章末训练题不附解答，第三本5.4疑似OCR符号缺失。原图、公式复审、中文重构及正式编译待开展，不重复归档。

## 解题书籍合订03（2026-11-29）

[原文及分书索引](../translations/english-problem-solving-books-03/)：6份MD，文件名合订页1–1061，35,483行、2,140,773字节，6/6 Git blob SHA与附件一致，111处图片引用保留。识别3本英文资料及1本中文译解本，文件名标称5本但未确认第五本；中文《国际最佳数学征解问题分析》与英文Dunkel题集关联，译者明确删去21题，逐题映射待核。原图、OCR、公式数学复审、中文重构、编译待开展；不重复归档或计题。

## 当前考研真题

截至 2026-11-22，**3,003 个原书来源一级题号**，其中博士家园 **1,044**（中科院 149，其他高校 895）；另有 24 道原创拓展题，不混入原书数量。博士家园 938 页合订 PDF 的 **15 个来源页段均已完成页码遍历和去重索引**，并非所有残缺题面、匿名习题和证明都已经彻底验收。[完整的 15 批索引](BOSHI_15_PASS_SOURCE_LEDGER.md)保留可追溯页码。

最近补录：浙江大学 2007 年数学分析个人图像题解中第 1–8 大题，已归入数学分析知识章节，保留第三方来源可信度标记。[补录证据](BOSHI_ZJU2007_ANALYSIS_IMAGE_RECOVERY_475_482.md)。

## 下一步审查顺序

优先恢复和核实原题资料：浙江 2008 高代原卷、USTC 2015 线代缺失矩阵数值、武汉 2015 数分题面印刷错误、938 页 PDF 中部分损坏扫描页。对匿名数学专题 79 个题号，只有找到完整原题条件后才能另行以匿名资料入库，不得冒用大学考研真题来源。

## 自动化与精简

考研模块已按学科分为数学分析2,380道、代数623道的独立主稿；全部来源映射见 [3,003条来源索引](../exams/graduate-entrance-problems/source-map.tsv)。统一 QA 入口为 [scripts/check_graduate_entrance_project.py](../scripts/check_graduate_entrance_project.py)，GitHub Actions 将结构检验与 XeLaTeX 作为两个不同阶段。代码提交不表示 PDF 已成功编译。精简后日期快照脚本的旧版可从备份分支恢复；其他书籍、译著的 QA 文件与发布成品保持独立，不在此次整理中误删。
