# 原刊校勘与形式化证据账本

## 来源与状态（2026-12-10）

- 1966： [英文简报](https://www.sciengine.com/doi/pdf/8663c8f4bb65481c80325a4101d215ac)，第385–386页。可读文本已经提取；两页截图请求失败，未完成影像核对。
- 1973中文、1978中文：[中科院题录](https://amss.cas.cn/ryszl/cjr/lwzz/) 第33、29项。1973原刊PDF链接本轮无法访问。
- 1973英文：[MacTutor题录](https://mathshistory.st-andrews.ac.uk/Extras/Chen_Jingrun_publications/) 与 [Math Conjectures](https://mathconjectures.com/references/Chen1973Goldbach) 交叉确认16卷157–176页；不要沿用中文刊本页码。
- 第三方 [README](https://github.com/lixiang90/chen_theorem/blob/main/README.md) blob c4206adf4b329d7e6ed382f1332870cccb6aabc4；[主文件](https://github.com/lixiang90/chen_theorem/blob/main/latex/main.tex) blob ff812c9f748d46a8c0dda9be4e037297d60b6597。根 LICENSE 未取得；不复制整篇转录、翻译或Lean源码。

## 校勘问题

| 编号 | 来源 | 核查对象 | 状态 |
|---|---|---|---|
| C66-01 | 385页 第二部分 | 第一层筛定义同余符号疑似遗漏否定 | 文本疑点，影像待核 |
| C66-02 | 386页 引理1–3及结论 | 提取文本的主项尺度可能缺少 x | 文本疑点，影像待核 |
| C66-03 | 386页 公式(1) | 端点、重复素因子、误差指数 | 现代组合归约已写；原式待核 |
| C66-04 | 386页 结尾 | 9.976−(15.355+4.4)/2=0.0985，保留0.098的余量 | 精确算术已验证；解析输入未重证 |
| C73-01 | 中文111–128 / 英文157–176 | 双刊页码和所有公式编号 | 题录核对，逐页待核 |
| C73-02 | 第三方形式化说明 | 引理3的高度对数修正及公式(25)的渐近强度 | 第三方报告，原刊及内核待核 |
| C78-01 | 477–494页 | 改进系数、归一化、参数区间 | 题录核对，全文待核 |

## 1973年逐页登记
- 中文第111页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第112页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第113页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第114页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第115页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第116页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第117页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第118页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第119页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第120页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第121页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第122页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第123页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第124页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第125页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第126页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第127页：影像待取得；公式、引理、引文、异文均未审定。
- 中文第128页：影像待取得；公式、引理、引文、异文均未审定。

## Lean 对照候选

| 数学主题 | 第三方路径 | 本项目证据 |
|---|---|---|
| 殆素数、表示数 | formal/ChenTheorem/Defs.lean | README定位，声明待读 |
| 大筛 | formal/ChenTheorem/LargeSieve/ | README定位 |
| 引理5、6 | formal/ChenTheorem/Lemma5/、Lemma6/ | README定位 |
| 公式(24)、(27)数值积分 | formal/ChenTheorem/Main/NumericalBounds.lean | README定位 |
| BV 与加权筛 | formal/ChenTheorem/Lemma9/ | README定位 |
| 内核审计 | formal/Audit.lean、AuditAll.lean | 尚未独立运行 |

外部报告不等于本项目验证。后续固定上游提交、核对许可及工具链，检查原声明、传递公理和结论量词；须独立运行 lake build 和审计文件，记录实际日志。

## 第二批：1973年转录定位与独立证明

读取第三方三个 TeX 分卷的完整内容用于结构定位，不复制全文：
- [part1.tex](https://github.com/lixiang90/chen_theorem/blob/main/latex/part1.tex) blob 4c6215ad70880c1b7fe6f8ed3cd78f4e0007d4c3
- [part2.tex](https://github.com/lixiang90/chen_theorem/blob/main/latex/part2.tex) blob b64b189c837f692c51ac866c59ce8ab9e88ee01d
- [part3.tex](https://github.com/lixiang90/chen_theorem/blob/main/latex/part3.tex) blob e4b4b7061c75e9af6de4cbbb917ec73ee514100d

下列编号只经第三方转录核查，不代表已完成原刊影像校勘。

| 原编号 | 数学内容 | 讲义进度 |
|---|---|---|
| 定理1 | 偶数殆素数表示的0.67下界 | 引理8、9到定理的独立条件归约完成 |
| 定理2 | 固定偶数移位 | 下标、量词和移位符号范围待校 |
| 引理1 | 平滑积分及尾部 | Gamma密度、Fourier反演、指数尾界独立证明完成 |
| 引理2 (2),(3) | 大筛与二进分块 | 仅定位，未重证 |
| 引理3 | Dirichlet L四次矩 | 高度范围和修正接口待查 |
| 引理4 | 无平方因子奇模原特征和 | CRT与正交性独立证明完成 |
| 引理5 | 三因子异常计数分解 | 仅定位 |
| 引理6 | M₂余项 | 仅定位 |
| 引理7 | M₁上界 | 仅定位 |
| 引理8 (24) | Ω上界3.9404 | 待重证数值积分和解析输入 |
| 引理9 (25)–(27) | 加权筛下界2.6408 | 局部乘积恒等式及Mertens输入下渐近已证，完整加权筛待重证 |
| (28) | 组合扣除 | 独立条件归约0.6706→0.67；Ω与Q精确接口待核 |

新增 C73-03：1966常数与1973常数归一化区别 2exp(−γ)，讲义用不同符号。C73-04：定理2转录下界的常数下标及固定移位取值域有待原刊核验；Lean采用自然数移位，不能直接据此覆盖负偶数或零。

实际读取 [Defs.lean](https://github.com/lixiang90/chen_theorem/blob/main/formal/ChenTheorem/Defs.lean) blob afcb0d78941ab62b89cfe099d5931b9b6，确认 Chen.IsP2、Chen.chenCount、Chen.chenCountShift、Chen.chenConst、Chen.chenPhi 的定义。读取 [SieveLemmas.lean](https://github.com/lixiang90/chen_theorem/blob/main/formal/ChenTheorem/SieveLemmas.lean) blob a457ed0cd629d8a0c51fdcb65b34fd60a0bb2e60，确认声明名称 chenPhi_eq_zero、chenPhi_nonneg、chenPhi_le_one、chenPhi_monotoneOn、chenPhi_ge、large_sieve、large_sieve_dyadic、lemma3FourthMomentWithHeightLog_of_strong、primitive_char_sum_bound_prime、primitive_char_sum_bound。chenPhi 定义为实不完全Gamma积分而非复轮廓积分，本轮传统证明补充二者等价；Lean中是否另行形式化该等价尚未确认。声明定位不等于内核验证。

## 第三批：大筛与四次矩接口

原式(2)(3)的编号和常数由先前登记的 part1.tex 核对；独立证明采用中心频率平移、圆周采样、Farey距离、Gauss和、有限群正交性与二进块求和。得到更强的 X²+π(N−1) 和显式 8Q+2πN/D。公式(2)(3)可作为讲义独立结论，原刊影像仍待核。

C73-05：转录引理3的 q≤Q 若包括模1，则 s=1 处 ζ 极点使该字面范围不成立；必须排除或单独处理模1。转录的强式仅含 log Q，而有限多项式估计随截断长 H 带 log H。完整L函数的高度对数版尚需独立建立解析桥梁。本轮不宣称强式在修正范围后为假。

[第三方 SieveLemmas.lean](https://github.com/lixiang90/chen_theorem/blob/main/formal/ChenTheorem/SieveLemmas.lean) 中 Lemma3FourthMoment 和 Lemma3FourthMomentWithHeightLog 是不同 Prop；lemma3FourthMomentWithHeightLog_of_strong 仅证明强式蕴含修正式。已读取 [Lemma6/FourthMoment.lean](https://github.com/lixiang90/chen_theorem/blob/main/formal/ChenTheorem/Lemma6/FourthMoment.lean) 前100行，核对 lDerivFourthTerm、lemma6BetaPoint、lemma6CauchyRadius、half_le_re_of_mem_closedBall_lemma6BetaPoint 等定义或声明。未执行Lean，也未核实上游全局是否另有无条件的修正式证明。

本轮对引理6公式(15)后接口建立有条件的 Cauchy 导数四次矩传递与模数块权重，保留高度对数；M₂的整体积分及公式(13)–(21)尚未重构。不得把条件接口算作无条件证明。

## 第四批：完整四次矩与公式(5)–(11)

- 引理3：读取第三方 part1.tex 的截断证明；以已证 Gauss 和、几何级数、部分和界、分部求和及有限四次矩，独立建立排除模1的完整高度对数版。无 GRH 假设。若 |s|≤Q^A 且 A 固定，则可恢复 log Q 的量级；无限制强式仍未证明。上一批 Cauchy 导数及二进权重接口的四次矩输入已经解除，原特征在 Re s>0 的全纯性也已由截断证明建立。
- 引理5：依据第三方 part1.tex、part2.tex 中公式(5)–(11)的结构，独立证明 Selberg 权重单位界、lcm 重数、平滑平方筛、特征正交分解、绝对收敛轮廓反演、主特征非既约项及诱导特征 Euler 因子修正的幂次节省。
- C73-06：转录(6)中间等式非主特征和前似缺 1/φ(d)，下一个积分等式已带该因子。讲义从正交性推导正确归一化，原刊影像待校。
- C73-07：非主特征与原特征求和范围不可混同；需按导体分类，保留(p₁p₂,d)=1。Euler修正的平滑支集使 h=x−p₁p₂p^j>0，从而可合法使用除数界。
- 引理5未平滑到平滑的窄边界仍需二维筛的独立证明，故不能宣布引理5全文完成。
- 引理6初始轮廓从实部2移至1+1/log x已独立证明，仅在绝对收敛区内；跨入临界带的零点自由区域、导体分块、公式(13)–(21)整体余项仍未完成。

原刊影像仍未核验；不将转录疑点归咎于原作者。不复制第三方完整文本，未运行Lean或实际TeX编译。

## 第五批：窄边界闭合与导体分块

- 引理5：独立推导二维 Selberg 优化、精确对角化、单位权重及 O(R⁴) 区间误差。以经典 Mertens 乘积定理为明确外引输入，用有限概率质量及 Markov 不等式控制截断筛质量，统一排除 2xp₁p₂ 的坏素因子。得到窄边界 O(x(log x)^(-2.1)(1+log log x)²) 加幂次节省，严格为 o(x/(log x)^2.01)。平滑归约闭合，尚未求原特征余项的数值上界。
- 引理6：由导体唯一性及三元因子倒数和建立公式(12)的 log⁵ 外层损失（足够替代转录中的 log⁶）；公式(13)保留末块截断；公式(14)、(15)以截断逆级数、除数平方估计与二进大筛独立证明；(16)为精确代数恒等式。
- C73-08：公式(12)转录的 max 范围从 m>1 开始，可能漏掉 m=1 的原特征项。本书明确取 1≤m≤D；(13)的导体最后一块保留原上限。
- C73-09：公式(17)转录中核的线性模长替代及 x^(3/2) 前因子待核。独立证明使用真实核 |1+s/a|²=(1+σ/a)²+(t/a)²，分裂后的 L′S_H 全纯积分可移至 β=1/2+1/log x，x^β=e√x。不能擅自移含 L′/L 的另一项。
- C73-10：公式(21)所述零点自由区须区别导体、高度与可能实零点；不能仅由转录的无高度条件竖线断言对整个实轴可移线。尚未证明所需有限高矩形零点自由输入与小导体界。
- 尚待公式(18)权重、(19)(20)各尺度截断长度、(21)小导体及 M₂ 总界。引理5的 Ω 为允许 p₃ 未排序的计数；与最终组合 Q 的接口及小素数补数误差还待逐项核对。原刊影像、实际编译和Lean复验均未完成。

本轮仍以先前登记的第三方转录 part1.tex、part2.tex 为编号定位来源；未将转录疑点认定为原刊错误。

## 第六批：引理6的总余项闭合

- (18)：由不同素因子的阶乘下界证明 3^ω(d)≤exp(3 log d/log log d)（充分大时）；导体块权重 W_B=B^{o(1)} 一致。
- (19)(20)：建立素数对多项式二次、四次矩，选择 H=ceil(L^64 W_B² max(B,B²/T))。该选择满足 H≤x；第一项由 Cauchy--Schwarz、逆级数均方及真实积分核控制为 O(x/L^26)。第二项按 B≤T 与 B>T 分别用 (2,4,4) 与 (4,2,4) Hölder，得到固定幂次节省。所有块保持原末端约束。
- (21)：不复制转录中的全高度移线，改用经典无条件 Siegel--Walfisz 特征和定理及单调平滑权的分部求和。外引 [R. C. Vaughan, The Bombieri-Vinogradov Theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf)，第1节第2页、式(5)后的特征形式；本轮已查看该页影像并核对公式。只用固定 A,C 下 q≤(log u)^A、非主特征 ψ(u,χ)≪_{A,C}u(log u)^(-C) 的较弱形式，允许无效常数。未重证 Siegel 定理或原文零点自由区域。
- 结论：对本书归一化的原特征余项 R，分块及导体外层损失给出 O_ε(x/L^13)，继而在经典 Mertens 和 Siegel--Walfisz 输入下得到 Ω≤M₁/(1−ε)+o(x/L^2.01)。这是独立的无条件解析归约（使用已知定理），不是原刊逐式校勘或形式化内核复验。
- 剩余：引理7的主项及 Selberg 质量精确常数、引理8数值积分、引理9的加权线性筛、Ω与最终组合 Q 的一致性。历史转录疑点继续保留，不能因替代证明成功而认定原刊存在错误。

## 第七批：引理7、8及公式(24)

- 由原权重的有限Möbius反演及二次型对角化，独立证得公式(22)的精确最小值1/S。按整数根基分组证明 V_k(U)≥φ(k)log U/k，随后用绝对收敛的Euler积及对数矩严格控制截断，取得 S≥log R/(2D_x)(1−O(1/log R))，相对误差对偶数x一致。外引经典素数定理后证明引理7的8+24ε常数。
- 以素数倒数测度及积测度的弱收敛处理移动边界，得到公式(23)中的素数对和的精确积分极限。公式(24)以4096等分的单调Riemann和及10项对数级数和几何尾界构造定点整数证书，严格区间[0.490827284343,0.491163149320]；上界优于转录的0.49254。固定ε=1/10000，精确有理数比较表明可吸收余项，得到Ω≤3.9404 x D_x/log²x。
- C73-11：第三方part2.tex的引理8内积分某处下限写为 S^(1/3)，而由素数范围推得 x^(1/3)；以原刊影像核定前仅登记转录疑点。引理7的截断误差采用对x一致的相对界，避免不明方向的等号或不够精确的绝对O(1)。
- 独立补齐 Q≤Ω+x^(1/4) 的异常集合接口，使用唯一排序的三素数分解及小补数例外，额外误差可吸收。
- 已核验 Richert, Selberg's sieve with weights, Mathematika 16(1), 1–22 (1969), DOI 10.1112/S0025579300004563 的出版社题录；定理A及对应公式尚未全文核对。引理9仍未完成。原刊三篇未逐页核验，未实编译或运行Lean。
