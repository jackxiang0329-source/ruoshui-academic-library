# 数学分析习题集：中高难度1000例

## 2027 考研数学统考限定版：2026-11-21 最新状态

全书仍保持 **1000 个连续题号**，但这不代表已经完成 1000 道不同的、符合考研数学考纲的严格证明。当前 **111 个题号**附有独立 LaTeX 证明，其中 **78 道**在近期按 2027 统考考点重写；其余 **33 道历史独立证明**仍需逐项清理超纲内容。另 **889 道**尚未获得这类独立证明审查，不能算作合格新增证明题。

新补的题按具体卷种登记：[2027 考纲与方法标签](qa/2027-KAOYAN-EXAM-SCOPE.md)。幂级数等仅列数一／数三，Fourier、曲线曲面积分和三重积分等按相应数一专题单列。卷种适用是依据公开信息的**暂定归类**，并非已与纸本大纲逐条核对完成的官方认证。

**新增证明索引：**
[539、544、560](qa/independent-proofs-2026-11-21-batch5.tex)；
[554、555、557–559](qa/independent-proofs-2026-11-21-exam-551-555.tex)；
[563–567](qa/independent-proofs-2026-11-21-exam-563-567.tex)；
[568–571、672–673、738–739、988–989](qa/independent-proofs-2026-11-21-exam-568-989.tex)；
[787–796](qa/independent-proofs-2026-11-21-exam-787-796.tex)；
[797–806](qa/independent-proofs-2026-11-21-exam-797-806.tex)；
[807–816](qa/independent-proofs-2026-11-21-exam-807-816.tex)；
[817–826](qa/independent-proofs-2026-11-21-exam-817-826.tex)；
[827–836](qa/independent-proofs-2026-11-21-exam-827-836.tex)。

**质量说明：** 已用主分支源码核查连续题号、已登记证明的独立编号、解析引用及新题的表面文字碰撞；未完成全部 1000 题的跨仓库数学语义去重、专家数学终审、2027 纸本大纲逐条核对、XeLaTeX 最新编译或 PDF 逐页视觉审核。仓库原 PDF 仍为历史版本，不能代表最新源码。

## 历史编排与早期录入记录（以下数字是当时快照）

全书 20 章，共 1000 个题号。2026-11-21 起按独立证明机制逐题替换偏基础、简单计算与低价值重合题：已替换第 504、505、506、508、516、521、523、524、527、528、529、530、532、533、538、543、549、551、552、553、556、561、562、584、599 共 33 题，编号不变。全书其余题目尚未完成逐题的跨库证明机制去重及独立复核。原版，涵盖实数与极限、微积分、级数、调和分析、测度论与泛函分析。末三章讨论复分析方法与特殊函数、偏微分方程及非线性分析、高阶常微分方程与积分变换。

- [阅读 PDF](数学分析习题集：中高难度1000例.pdf)
- [LaTeX 源码](main.tex)
- [首批独立证明（4 题）](qa/independent-proofs-523-527-528-532.tex) · 重排、傅里叶、Dirichlet 级数、无条件收敛。
- [第二批独立证明（9 题）](qa/independent-proofs-2026-11-21-batch2.tex) · Poisson 求和、Weyl 等分布、单调 Tauber 定理、Euler–Maclaurin、非驻相法、Laplace 渐近、Vitali、一致紧性、Poisson 调和延拓。
- [第三批独立证明 A（6 题）](qa/independent-proofs-2026-11-21-batch3a.tex) · 同时丢番图逼近、Fekete 引理、Hausdorff 矩、Baire 完美集、Helly 选列与 Borel 任意 jets。
- [第三批独立证明 B（6 题）](qa/independent-proofs-2026-11-21-batch3b.tex) · theta 模变换、Hardy–Littlewood 极大不等式、Portmanteau、Poincaré 重返、van der Corput 二阶引理及 Gamma 倍增。

- [持续更新的独立证明／1000 题结构核验报告](qa/REBUILD-AUDIT-2026-11-21.md) · 明确区分题号连续性、证明关联、数学正确性和编译状态。
- [第四批独立证明（8 题）](qa/independent-proofs-2026-11-21-batch4.tex) · Ekeland 变分原理、Gaussian 严格正定、Kolmogorov 强大数律、Hilbert–Schmidt 紧算子、Sobolev 紧性、Cantor 函数、Fenchel 对偶与 Lagrange 反演。


## 编译

进入本目录后，使用 TeX Live 运行以下命令。

```sh
latexmk -xelatex -halt-on-error -jobname="数学分析习题集：中高难度1000例" main.tex
```

主要依赖 CTeX、xeCJK、Fandol、TeX Gyre、newtx、TikZ、tcolorbox、mathtools 和 biblatex。随附的 ElegantBook 4.7 类文件按 LPPL 1.3c 或更新版本分发。

## 当前交付状态

33 道独立重构题已经在 `main.tex` 原位更换题面，完整证明见下方五份源码，且已由 `main.tex` 的附录载入；题号与全书章节总数保持不变。原有 PDF **尚未按新题面重编译**，不应将其视作本轮更新的 PDF。此次完成 25 题的直接编辑与证明自检，尚未完成全书 1000 题的内容级语义去重、XeLaTeX 编译、公式视觉质检及独立审稿。后续不得以单纯换数字、改维数、把同一证明分拆成多题来凑独立题数。

## 源码结构检查

已添加 [`qa/check_source.py`](qa/check_source.py)：在仓库根目录执行 `python3 books/advanced-analysis-1000/qa/check_source.py`，可核对 20 章题号、题环境完整性、33 道独立解析编号及四份附录引用；它不会自动证明题目的数学正确性。

## 质检状态

本轮已确认 1000 个题号连续无重复；对应 33 道独立重构题，各有一份明确编号的证明且五份源码均在 `main.tex` 附录引入。此前第 506 题中误处理 `$1$` 的 LaTeX 文本已纠正。**尚未通过数学独立专家审查、跨所有数学仓库全量语义去重、XeLaTeX 实编译或新版 PDF 逐页视觉质检**；原有 PDF 为旧版，不作为本批更新结果。

## 第四批更新与待验收事项

新增题号 `526, 535, 540, 545, 546, 547, 548, 550`，均已替换为不同证明目标，提供完整的 TeX 论证及独立章节标签，主源码已引入附录。当前累计 **33 道独立重构证明**，剩余题仍需要逐题审稿。所有数字是已提交的手写解析数量，不代表已完成数学外审或 PDF 重编译。
