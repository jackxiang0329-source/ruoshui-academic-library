# 线性代数 1000 证明题：阶段性重复审计与修订清单

## 最新主分支阶段性审计（2026-11-21）

- 全册 1000 个题号，**134 道**有独立 LaTeX 证明，**70 道**是最近按 2027 统考线代基础工具重新编写，原有 64 道独立证明仍需逐题复核是否超纲。旧题族 **666** 道，其中约 **466 道**是同证明机制的参数变式；另有 200 道补充题待全量审核。
- 本次原位改写第 **703–710、713–714** 及 **753–760、763–764** 题共 **20 道**，各附独立 LaTeX 证明；清理张量、外幂及数值线代方向的旧题。
- 对第 **708** 题修正证明工具，去除广义特征向量推理，改以严格对角占优主子式及行列式求导证明特征值 1 的代数单重；此修订不另计题数。
- 静态关系核对：第 11–20 章 500 道题号连续；元数据 1000 行、134 条独立题；200 个旧题族包含 666 个非独立题号且无冲突；17 份独立证明源含 134 个唯一证明编号、全部在提示册引用；考纲方法表 70 个题号。
- 第 11–20 章存在 **155 个按数字与空白归一化后可检出的重复题位**；本次新增题未落入这种字面重复组。此结果不等于数学语义或跨仓库去重。
- SymPy 符号及精确数值抽样通过：第 706 题三对角逆（n=1–7）、第 755 题 Pascal 逆（n=1–7）、第 763 题三次矩阵多项式（符号恒等式）、第 714 题分块逆与行列式（n=1–5）。抽样不能代替全部证明的数学终审。
- 官方出版社页仅证实 2027 大纲图书出版信息，卷种标签仍为暂定；GitHub Actions 仍有失败记录，XeLaTeX、新版 PDF 及逐页视觉检查均未验收。

**以下原有 84、94、114 等题数均属旧阶段快照，不代表当前统计。**

> 2026-11-21 · GitHub `main` 源码快照 · 按实际提交核对，不等于全书数学终审

## 第 607 题跨批证明机制去重（2026-11-21）

原第 607 题依赖 Vandermonde 行列式，与已有第 529 题的证明核心相近。已替换为固定迹正定矩阵行列式的 AM--GM 最优界与逆迹 Cauchy--Schwarz 下界，题面、独立完整证明、题目元数据及专题索引同步修订。本纠错不增加累计独立题数。

## 2027 考纲当前重构进度（2026-11-21 最新）

- 线代仍为连续 1000 题号：其中独立重构 **84**、原 200 题族尚保留 **716**、补充题 **200**。原题族中还存在 **516** 道同机制的参数变式。
- 第 **521–540** 题共 **20** 道已经根据 2027 统考数一/二/三线性代数范围，原位改为不同的中高难度综合证明；完整新解析见 \`guide/independent-proofs-521-525.tex\` 至 \`guide/independent-proofs-536-540.tex\`。
- 之前其他 64 道独立重构题（511–520、以及第 12–20 章选定题）尚未全部通过 2027 统考考纲审核；不应简单把 84 道算成 84 道合规且数学终审通过的题。
- 文本归一化初筛仍存在 482 个冗余位置，属于表层相似度，不代表 482 组数学等价；还需跨库语义去重。已抽样以全部章节源码做静态题号核查，数学外审与新版 PDF 编译、视觉验收仍未完成。

## 最新新增 10 道考纲内证明题（2026-11-21）

线代第 553–560、563–564 题已原位替换，10 道证明不同，详见 [独立 TeX 证明](../guide/independent-proofs-553-564.tex)。累计独立重构 94 道、原题族 706、补充 200；同机制参数变式余 506。代码结构已同步，专家终审与 XeLaTeX 编译尚未执行。以下为历史审计快照。

## 最新进度（此前 79 题阶段）：2027 考纲范围纠偏（2026-11-21）

- 当前线代共 **1000** 个连续题号，**79** 道独立重构、**721** 道仍在旧题族、**200** 道补充题；旧题族中尚有 **521** 道同证明机制的参数变式。
- **521–530** 十题已从超纲高等矩阵专题改为考研考试范围内的行列式、秩、线性方程组、特征值与二次型综合证明；**531–535** 五题也已原位替换参数变式并附独立解析。
- **511–520、561 起等原有 64 题** 的考纲适用性并未统一核准；余下大多数 501–1000 题仍需要逐题重新归类，不能把「独立」等同于「考研符合」。
- 证据入口：[2027统考考纲登记与进度](2027-KAOYAN-EXAM-SCOPE.md)，完整证明分别为 [521–525](../guide/independent-proofs-521-525.tex)、[526–530](../guide/independent-proofs-526-530.tex) 和 [531–535](../guide/independent-proofs-531-535.tex)。
- 本轮仅对修改题号进行了题面—证明—元数据关系的静态校核。数学同行终审、跨所有数学库的逐题语义去重、实际 XeLaTeX 编译与新版 PDF 逐页检查尚未完成。下方 74/726/526、64/736/536 及 503 种归一题面均属历史快照。

## 当前追加修订（历史阶段）（2026-11-21，较此前 64 道阶段）

- 题号仍连续为 **1–1000**：独立重构 **74 道**，旧题族 **726 道**，原补充题 **200 道**；旧题族尚有 **526 道**仅因参数或阶数变化的同题族变式。
- 本轮原位重构第 **521–530** 题，采用主子式判别、奇异块矩阵收缩分解、半正定锥极射线、最优投影、外幂惯性、Kantorovich 最优常数、Fischer 行列式、相关 Gram 矩阵、Birkhoff 分解、最短 Householder 分解十类不同证明机制。
- [第 521–525 题完整 TeX](../guide/independent-proofs-521-525.tex)；[第 526–530 题完整 TeX](../guide/independent-proofs-526-530.tex)。题面、题族 CSV、元数据和检查脚本均已同步。
- 下文的 **64、736、536** 和 **503 种归一题面**均是此前 64 题阶段的历史审计值，不是当前统计。新一轮完整字面归一统计、跨库语义比对、数学外审、XeLaTeX 编译和 PDF 逐页验收仍需完成。

## 结果综述（历史快照：64 题阶段）

- 题号 **1000** 个，连续 `1–1000`，20 章 × 50 题，保持原编号。
- **64 道**已由原位变参数题重构为独立证明任务，并附完整 LaTeX 推导。
- **736 道**继续列在原有 200 个题族中（其中 **536** 道是相对于题族首题的参数变式）；此外另有 **200 道**补充题。
- 对每道题题面作数字与少量 TeX 标记归一、去空白和符号标点后，得到 **503 种归一题面**、**497 个文字层面冗余位置**，共 **173 个重复组**（151 组各 4 题、22 组各 3 题）。**这不是语义等价性的证明，也不是通过独立学术审稿的题型数。**
- 本次新增的 18 题为第 12–20 章各两道的最后一个阶数变式：581、582、631、632、681、682、731、732、781、782、831、832、881、882、931、932、981、982。前两轮还有 46 道独立重构，合计 64 道。

## 64 道独立重构题索引

以下题目已经同时具有章节题面和独立解析附录。题面由 `chapters/01.tex`–`chapters/20.tex` 管理，独立证明在相应 `guide` 文件中，`hints.tex` 已统一引入。

| 题号 | 独立证明专题 | 完整证明 |
|---:|---|---|
| 511 | 不定二次型的零锥刚性 | [LaTeX](../guide/independent-proofs-511-515.tex) |
| 512 | 超平面压缩的严格及非严格交错 | [LaTeX](../guide/independent-proofs-511-515.tex) |
| 513 | 低秩扰动的惯性跳跃 | [LaTeX](../guide/independent-proofs-511-515.tex) |
| 514 | KKT 鞍点矩阵的完整惯性 | [LaTeX](../guide/independent-proofs-511-515.tex) |
| 515 | 三对角矩阵的 Sturm 符号序列 | [LaTeX](../guide/independent-proofs-511-515.tex) |
| 516 | 对称矩阵空间的 Sylvester 算子 | [LaTeX](../guide/independent-proofs-516-520.tex) |
| 517 | Kronecker 积的完整惯性 | [LaTeX](../guide/independent-proofs-516-520.tex) |
| 518 | Cauchy 核的严格正定性与行列式 | [LaTeX](../guide/independent-proofs-516-520.tex) |
| 519 | Lorentz 锥上的反向三角不等式 | [LaTeX](../guide/independent-proofs-516-520.tex) |
| 520 | 最大正定子空间与严格收缩算子 | [LaTeX](../guide/independent-proofs-516-520.tex) |
| 561 | 对数行列式增量的双侧矩阵界 | [LaTeX](../guide/independent-proofs-cross-chapters-a.tex) |
| 562 | 正定矩阵并联和的变分刻画 | [LaTeX](../guide/independent-proofs-cross-chapters-b.tex) |
| 571 | 矩阵几何平均的唯一正定 Riccati 解 | [LaTeX](../guide/independent-proofs-cross-chapters-c.tex) |
| 572 | 矩阵对数的 Löwner 单调性 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 581 | Minkowski 行列式不等式及其取等条件 | [LaTeX](../guide/independent-proofs-cross-chapters-e.tex) |
| 582 | 正定 Sylvester 方程的正性保持与迹界 | [LaTeX](../guide/independent-proofs-cross-chapters-f.tex) |
| 611 | 核范数与谱范数的精确对偶 | [LaTeX](../guide/independent-proofs-cross-chapters-a.tex) |
| 612 | 全体奇异值的 Hoffman–Wielandt 稳定性 | [LaTeX](../guide/independent-proofs-cross-chapters-b.tex) |
| 621 | 外幂算子范数与奇异值乘积 | [LaTeX](../guide/independent-proofs-cross-chapters-c.tex) |
| 622 | 单重正奇异值的扰动一阶公式 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 631 | Moore–Penrose 逆的秩稳定性充要判据 | [LaTeX](../guide/independent-proofs-cross-chapters-e.tex) |
| 632 | 核范数软阈值与奇异值逐项收缩 | [LaTeX](../guide/independent-proofs-cross-chapters-f.tex) |
| 661 | 正规矩阵交换子的伴随封闭性 | [LaTeX](../guide/independent-proofs-cross-chapters-a.tex) |
| 662 | 实正规矩阵的正交二维块标准形 | [LaTeX](../guide/independent-proofs-cross-chapters-b.tex) |
| 671 | 正规矩阵酉轨道的最佳匹配定理 | [LaTeX](../guide/independent-proofs-cross-chapters-c.tex) |
| 672 | 特殊酉群的无迹反 Hermite 对数 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 681 | 双交换子与正规矩阵的多项式代数 | [LaTeX](../guide/independent-proofs-cross-chapters-e.tex) |
| 682 | Halmos 酉扩张的显式构造 | [LaTeX](../guide/independent-proofs-cross-chapters-f.tex) |
| 711 | 逆矩阵的互补子式恒等式 | [LaTeX](../guide/independent-proofs-cross-chapters-a.tex) |
| 712 | 对称张量幂的迹生成函数 | [LaTeX](../guide/independent-proofs-cross-chapters-b.tex) |
| 721 | Sylvester 行列式恒等式与外幂迹 | [LaTeX](../guide/independent-proofs-cross-chapters-c.tex) |
| 722 | 四维二重外幂的 Plücker 可分解判别 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 731 | Hodge 星算子的平方与外幂正交结构 | [LaTeX](../guide/independent-proofs-cross-chapters-e.tex) |
| 732 | 单 Jordan 块的二重外幂 Jordan 型 | [LaTeX](../guide/independent-proofs-cross-chapters-f.tex) |
| 761 | 分离 Gershgorin 圆盘的特征值计数 | [LaTeX](../guide/independent-proofs-cross-chapters-a.tex) |
| 762 | 矩阵幂有界的 Jordan 充要条件 | [LaTeX](../guide/independent-proofs-cross-chapters-b.tex) |
| 771 | Chebyshev 极小极大多项式与迭代误差 | [LaTeX](../guide/independent-proofs-cross-chapters-c.tex) |
| 772 | GMRES 最优残差多项式与停滞反例 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 781 | Bauer–Fike 谱扰动界及其非正规意义 | [LaTeX](../guide/independent-proofs-cross-chapters-e.tex) |
| 782 | 残差控制下的 Hermite 特征向量角度界 | [LaTeX](../guide/independent-proofs-cross-chapters-f.tex) |
| 811 | 归一化邻接谱与二部图的严格等价 | [LaTeX](../guide/independent-proofs-cross-chapters-a.tex) |
| 812 | 图笛卡儿积的全部 Laplace 特征值 | [LaTeX](../guide/independent-proofs-cross-chapters-b.tex) |
| 821 | 懒惰随机游走的精确谱混合界 | [LaTeX](../guide/independent-proofs-cross-chapters-c.tex) |
| 822 | 生成树多项式的对数导数与有效电阻 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 831 | 有效电阻的严格三角不等式 | [LaTeX](../guide/independent-proofs-cross-chapters-e.tex) |
| 832 | Kirchhoff 指数的谱公式与最优电导配置 | [LaTeX](../guide/independent-proofs-cross-chapters-f.tex) |
| 861 | Hamilton 矩阵谱的正负与共轭对称 | [LaTeX](../guide/independent-proofs-cross-chapters-a.tex) |
| 862 | 辛空间中的秩一剪切与完全分类 | [LaTeX](../guide/independent-proofs-cross-chapters-b.tex) |
| 871 | 有限维正则对易关系的不可能性与截断振子 | [LaTeX](../guide/independent-proofs-cross-chapters-c.tex) |
| 872 | Williamson 辛正定标准形 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 881 | 辛 Cayley 变换的双向刻画 | [LaTeX](../guide/independent-proofs-cross-chapters-e.tex) |
| 882 | Williamson 辛谱与量子协方差不等式 | [LaTeX](../guide/independent-proofs-cross-chapters-f.tex) |
| 911 | 线性递推最小阶数与 Hankel 秩 | [LaTeX](../guide/independent-proofs-cross-chapters-a.tex) |
| 912 | 有限域线性码的 MacWilliams 恒等式 | [LaTeX](../guide/independent-proofs-cross-chapters-b.tex) |
| 921 | 有限域 Fourier 反演与乘积型不确定性 | [LaTeX](../guide/independent-proofs-cross-chapters-c.tex) |
| 922 | 有限域线性化多项式的核维数界 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 931 | 二次 Gauss 和的模与平方公式 | [LaTeX](../guide/independent-proofs-cross-chapters-e.tex) |
| 932 | 不可约伴随矩阵的中心化子是有限域 | [LaTeX](../guide/independent-proofs-cross-chapters-f.tex) |
| 961 | 不变图空间与矩阵 Riccati 方程 | [LaTeX](../guide/independent-proofs-cross-chapters-a.tex) |
| 962 | 矩阵指数的 Duhamel 公式及二阶误差 | [LaTeX](../guide/independent-proofs-cross-chapters-b.tex) |
| 971 | 矩阵 Lie 群交换子的二阶括号极限 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 972 | 对数范数与非正规稳定矩阵的瞬态增长 | [LaTeX](../guide/independent-proofs-cross-chapters-d.tex) |
| 981 | Riesz 谱投影与 Jordan 主空间 | [LaTeX](../guide/independent-proofs-cross-chapters-e.tex) |
| 982 | 可控 Gram 矩阵与最小能量状态转移 | [LaTeX](../guide/independent-proofs-cross-chapters-f.tex) |

## 静态核查范围

通过直接从 GitHub 重新读取 20 个章节文件、8 个证明源文件、`docs/exercises.csv`、`docs/families.csv`、`guide-common.tex` 和 `hints.tex`，验证：

1. 原有 1000 个题号严格连续，20 章每章 50 道，200 道补充题保持题型环境。
2. 八份独立证明中恰有 64 个不同编号，全部存在于相应的正文题目中，`hints.tex` 八处引用均已建立。
3. CSV 的 64 条新题元数据均标记为“独立重构／证明／三星”；200 个旧题族含 736 个互异题号，不再包含这 64 道；题号与参数列表长度一致。
4. 这 64 道题在上述**字面归一化**规则下不落入任何重复组。

可进一步使用 `python3 tools/check_independent_proofs.py` 或 `make source-qa` 自行运行项目级 Python 静态核验。但脚本的存在和按文件读取确认并不等于已在 CI 中成功执行。

## 题源参考与原创性约束

参考了账号中的大学生数学竞赛数学分析专题（`ruoshui-math-analysis/topics/undergraduate-contest`）、数学专题题目归档（`ruoshui-math-problem-archive`）、数学专题笔记（`ruoshui-math-notes`）及考研题库目录（`ruoshui_math_kaoyan`）等的主题分布；独立编写新命题和证明，没有将其他仓库的完整题面、题解原样搬入。本轮**尚未对所有仓库的所有数学题完成逐题语义去重，也未对每一题单独登记精确书页来源**。其余库中若存在版权或使用限制，不应复制题面／解析。

## 尚待完成的严格验收

**未完成：** 余下 536 道旧题族参数变式的内容复核或原位替换、跨仓库数学等价检测、逐题独立专家证明审查、XeLaTeX 实际编译、新旧 PDF 差异检查及 PDF 逐页视觉核验。旧 PDF 仍不反映最新重构内容。此前 GitHub Actions 自动核验曾显示失败且日志不可读，**不能宣称自动化测试已通过**。

本报告的“已重构”仅指：题面、完整手写 TeX 推导、独立解析附录、题族索引和元信息已提交且通过上述静态关系核对，不表示经过证明终审。
