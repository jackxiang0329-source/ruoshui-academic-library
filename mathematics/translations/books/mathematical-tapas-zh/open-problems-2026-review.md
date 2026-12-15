# 第二卷八道历史开放问题：原著与2026年现状双层质检

核查日期：**2026-10-24**。原版基线是用户提供的 `Mathematical Tapas（第二卷）.pdf`，**266物理页**，本轮逐页检查物理**259—265页**。该段在PDF中从印刷第247页延至253页，题号223—230。原版“Part 4. Open problems”和 Atiyah 题辞必须留存，现代状态不应更改原书的历史题名。

**对应源码**：`chapters/volume2-original-open-problems-223-230.tex` 是2017年作者的题设、说明、公式和参考资料；`chapters/volume2-modern-status-223-230.tex` 是单独加编的“2026年译校附记”；两文件从 `volume2-problems-220-230.tex` 顺序接入唯一主稿。

## 逐题完成内容和2026年确认边界

| 题号 | PDF物理页 | 原版内容完整性恢复 | 2026-10-24研究状态与证据 |
|---|---|---|---|
| 223 | 259 | 素数序列及两个已知性质；Andrica 1985猜想原为 **≤1**，原版所称数值检验至`4×10^18`；保留原文，不擅换严格小于号 | 仍无已核实的普遍证明；Wolfram MathWorld常见形式为 **<1**，与印本稍有差别 |
| 224 | 259—260 | Gamma定义、e/π对照、第一卷60/77关联、条件分母下界 `q>10^242080` 和Havil(2003)来源 | Euler–Mascheroni 常数是否无理仍不知；这个条件下界≠无理性证明 |
| 225 | 260 | Hadamard矩阵、变换保不变、4整除必要条件及其含义；准确恢复原书“已知全部4k<668”与Horadam(2007) | **一般猜想仍未证明**；Egan、Kotsireas、London、Ó Catháin 2026-10-19预印本对8月公布的12个之前未知阶数构造进行了验证，并报告10000内仍有95个未知阶数 |
| 226 | 260—261 | OMC猜想完整凸包公式（1）、正规定义、原书列明的全部已知特殊类别、Hermite区间和交换矩阵例子 | 2026年《Linear Algebra and its Applications》740卷研究仍将一般情况列为开放 |
| 227 | 261—262 | 三维支撑函数式（1）、宽度式（2）、极小体积式（3）、存在性、旋转不变、历史下界≈0.365与Meissner候选 | 2025年IMRN研究明确维数至少3的最小体积问题仍开放 |
| 228 | 262—263 | 迷航船只的平面引例、与每条切线相交、单位球每个切平面、地球任一点可见的另一曲线问题、Hiriart-Urruty 2009文献 | 未检索到可以确认**这两个精确三维版本**均已解决的可靠直接论文；**不能仅以检索无果证明当前仍开放** |
| 229 | 263—264 | Hermite内积、数值域式（1）、旧常数11.08式（2）、正常矩阵常数1式（3）、2017年1+√2历史成果、作者和其兄弟评注；修正原印谱范数x∈R^n的符号 | **2026年已有完整证明论文**：Jin于7月公布，Lorist–Schwenninger于8月4日独立公布；9月14日TU Delft公开报道。预印本/机构报道不等于已核实同行评审正式发表 |
| 230 | 264—265 | Riemann假设、ζ函数来源、调和数及约数和定义、两个计算例、Lagarias(2002)不等式（1）、Balazard(2010)书目；注明Dirichlet级数原始收敛域 | Clay数学研究所仍列为未解决，不能拿有限例核查代替无限量词 |

## 优先级最高的两处原印数学问题

**第229题，PDF物理第263页。** 原版先将矩阵置于 `M_n(C)`，紧接着谱范数定义的上确界却写 `R^n∋x≠0`。对于一般复矩阵的诱导欧几里得算子范数，正确范围应是 **`C^n∋x≠0`**。不是OCR造成，已看源页图片。中文在数学上正确呈现，同时在正文和 `errata.md` 留原印差异。

**第230题，物理第264页。** 原版相关行容易被解读成 Dirichlet 级数`Σn^-s`对任意`s≠1`均收敛。正确表述为该级数仅在 `Re(s)>1` 收敛；其余复域中需用解析延拓定义 Riemann ζ 函数。已用译校注避免把该域条件悄然遗漏。

## 权威研究来源与证据分级

- **第223**：Wolfram MathWorld，Andrica's Conjecture：<https://mathworld.wolfram.com/AndricasConjecture.html>。证明不存在属于有限期限内文献核查结论，非可数学严格穷尽证明。
- **第224**：Wolfram MathWorld，Euler-Mascheroni Constant：<https://mathworld.wolfram.com/Euler-MascheroniConstant.html>。
- **第225**：Egan 等（2026-10-19），*Recent progress in the construction of Hadamard matrices*，arXiv:2610.27175，<https://arxiv.org/abs/2610.27175>；属预印本且包含独立重算声明，不等于一般猜想获证。
- **第226**：Mulero-Martínez（2026），*A variational framework for determinantal inequalities of normal matrices: Successes and obstructions*，*Linear Algebra and its Applications* **740**, 19–38，<https://doi.org/10.1016/j.laa.2026.03.019>；同行评议出版来源明确说一般未解。
- **第227**：D. Radchenko（2025-02-13），*Small Volume Bodies of Constant Width*，*International Mathematics Research Notices*，<https://doi.org/10.1093/imrn/rnaf020>。
- **第228**：Hiriart-Urruty（2009），*ESAIM: COCV* **15**，454–470。最新状态无本次足以认定“已解/未解”的直接资料，标“待后续高置信复核”。
- **第229**：S. Jin（2026-07），*The Numerical Range Is a 2-Spectral Set*，<https://www.preprints.org/manuscript/202607.1919>；E. Lorist、F. Schwenninger（2026-08-04），*A Solution to Crouzeix's Conjecture*，<https://arxiv.org/abs/2608.03841>；TU Delft（2026-09-14），<https://www.tudelft.nl/en/2026/eemcs/crouzeixs-mathematical-puzzle-has-finally-been-solved>。这些证明稿和机构公告支持“2026年已取得解决性结果”，但本轮未对所有定理证明开展自足的同行审稿式验证。
- **第230**：Clay Mathematics Institute 官方问题页，<https://www.claymath.org/millennium/Riemann-Hypothesis/>。

## 有限数学回归和出版验收边界

`qa/verify_open_problems_223_230.py` 使用Python标准库检查：15000以内素数的1753组相邻差、4阶Hadamard矩阵、OMC交换对角特例、Crouzeix常数2不能再减的二阶幂零矩阵样例、Lagarias对于`2≤n≤1000`的数值不等式。**2026-10-24本地实际运行通过**。这些只是识别翻译中的错误公式、符号和例子，不是猜想证明，不复核2026年论文的完整理论内容。

目前新译文和现代附记已接入GitHub唯一主稿；**全书原著Q1、数学Q2、插图Q3、中文Q4均尚需跨两卷完整终审；Q5正式PDF逐页视觉与Q6整本XeLaTeX多轮复编仍阻塞**。不要把本轮“223—230历史文本已补录”改写成“八道问题全部给出数学证明”。


## 本次续审勘误（2026-10-24）

原著物理第260页第225题把Hadamard矩阵与Sylvester--Hadamard笼统等称，属于术语外延混淆，旧译随之误传。Sylvester 从二阶种子迭代Kronecker积，仅给二幂阶；一般Hadamard的12阶Paley构造是直接反例。脚本中加入模11二次剩余精确构造并核对12×12矩阵满足HHᵀ=12I。该测试检验名称区别的实例，不解决一般阶数存在性猜想。相关参考Sage Hadamard文档 https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/matrices/hadamard_matrix.html 及 https://mathworld.wolfram.com/PaleyConstruction.html 。

对Egan等2026年10月19日预印本arXiv:2610.27175的摘要再核：除了核验8月公告的12个之前缺失阶数之外，作者还报告构造了16个此前已发表文献中未知的阶数；列出不超过10000中仍未知95个阶数。二者不能混计为“总共12个新阶数”，也不得把预印本当作一般猜想完成的定理。
