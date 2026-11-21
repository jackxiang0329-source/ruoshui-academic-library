# 卓里奇《数学分析与自然科学问题》：原书习题全解与原创深化

仓库：jackxiang0329-source/ruoshui-math-analysis。所在目录：translations/zorich-analysis-solutions-zh/natural-sciences-2011。它与该仓库原先的《Mathematical Analysis》第一、二卷（759 道习题与独立质检台账）并列存放，不改变旧有题号。

原著：Vladimir Zorich, *Mathematical Analysis of Problems in the Natural Sciences*, Springer, 2011，DOI 10.1007/978-3-642-14813-2。按上传的 148 页 PDF 对照，原书正式编号的 Exercises 位于 Part I Chapter 2 §2.7，印刷页 16–18（PDF 第 29–31 页），共有 10 道大题，第 6 题含 (a)–(d) 四问。

## 2026-11-21 累计题解

| 系列 | 类型 | 数量 | 主体文件 |
| --- | --- | ---: | --- |
| 2011 原著 §2.7 | 原书课后习题 | 10 大题（13 个解答单元） | [solutions.tex](solutions.tex) |
| A | 原创：量纲分析与湍流 | 12 | [extensions-part-i.tex](extensions-part-i.tex) |
| B | 原创：高维与通信 | 14 | [extensions-part-ii.tex](extensions-part-ii.tex) |
| C | 原创：热力学与接触几何 | 16 | [extensions-part-iii.tex](extensions-part-iii.tex) |
| D | **原创：相似律、扩散、连续介质** | **20** | [extensions-part-iv.tex](extensions-part-iv.tex) |
| E | **原创：概率集中、信息与编码** | **18** | [extensions-part-v.tex](extensions-part-v.tex) |
| F | **原创：热力学稳定性、接触几何** | **18** | [extensions-part-vi.tex](extensions-part-vi.tex) |
| **上一轮 G：守恒律与流体波动** | **原创深化** | **20** | [extensions-part-vii.tex](extensions-part-vii.tex) |
| **上一轮 H：高维概率与信息论** | **原创深化** | **20** | [extensions-part-viii.tex](extensions-part-viii.tex) |
| **上一轮 I：热力学与接触几何** | **原创深化** | **20** | [extensions-part-ix.tex](extensions-part-ix.tex) |
| **原创 J：连续介质与偏微分方程** | **编者原创** | **20** | [extensions-part-x.tex](extensions-part-x.tex) |
| **原创 K：谱分析、采样与信息论** | **编者原创** | **20** | [extensions-part-xi.tex](extensions-part-xi.tex) |
| **原创 L：热机、统计与接触变换** | **编者原创** | **20** | [extensions-part-xii.tex](extensions-part-xii.tex) |
| **总数** | **原书 10 + 原创 218** | **228 道** | [main.tex](main.tex) |

本轮新增 **60 道独立编拟且有详细 LaTeX 解答的原创专题题**，编号 J-01–J-20、K-01–K-20、L-01–L-20。前一轮 G/H/I 共 60 道仍保留。原书其余章节是讲解实例与学术论述，并无另外独立编号的课后题清单；**不能把原创 218 道说成卓里奇原著的题目**。

## 目录及验证

- [main.tex](main.tex)：完整 ElegantBook 入口，加载原著题解与 A–I 九组原创题。
- [source-map.md](source-map.md)：原著有关章节与原创专题对照，区分背景来源与题目来源。
- [quality-check.md](quality-check.md)：原书勘误、数学前提与审核边界。
- [progress.md](progress.md)：实际录入数量及未完成审校项。
- [qa/check_companion.py](qa/check_companion.py)：核对 228 道题的编号、解答段、TeX 基础定界和数值抽查。
- [qa/book-exercise-ledger.csv](qa/book-exercise-ledger.csv)：原著 PDF 第 29–31 页的 13 个题目与分问来源位置。
- [qa/extension-ledger.csv](qa/extension-ledger.csv)：A–L 共 218 道原创题的逐题来源、已录入状态及待独立数学终验标记。
- [Makefile](Makefile)：make qa 和 make pdf，后者需本仓库共用 ElegantBook 类、CTeX、XeLaTeX、latexmk 等环境。
- [自动源文件 QA 工作流](../../../.github/workflows/zorich-natural-sciences-qa.yml)：GitHub Actions 结构检查。

## 确认过的特殊问题

- 原书第 5 题印刷式带密度系数，右端量纲为质量流率，但题面称速度；原著题解单列勘误，并推导体积流量、质量流率、平均速度。
- 黑体辐射必须区分按频率与按波长的两个谱峰，且真正无量纲变量为 hν/(k_BT)。
- 原书的自然单位使用 h，不能直接替换为约化 Planck 常数 hbar 而沿用相同数值。

源文件已经提交并逐项核对存在性，不代表完成**独立数学终验**。此前 GitHub Actions 曾报告失败，日志接口没有提供可追踪的错误原因；须依据后续真实运行结果确认 CI。XeLaTeX 编译、PDF 逐页视觉审查及全部 228 道的第二人学术核验尚无已完成证据。题面只写简短中文问题要旨与原创解答，不复制整本受版权保护的英文教材。
