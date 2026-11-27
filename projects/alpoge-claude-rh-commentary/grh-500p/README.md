# 广义黎曼猜想中文证明重构：统一合稿工作台

**状态：合稿、去重与核验阶段，不是已完成的 GRH 证明。**

唯一正文入口：[main.tex](main.tex)。编号第1—708章，208个章节文件：第1—18章已重建为一个正文文件并加入入口，第19—708章原207文件全部保持。历史前三批准确源文件仍未找回，重建版不是原件。历史74页稿 [固定原件](https://github.com/jackxiang0329-source/ruoshui-math-notes/blob/8e3d3d888d8501aafbcd5bcbc3b83a7c1f4d7c5c/projects/alpoge-claude-rh-commentary/compact/RH_Proof_74p_full.tex) 是独立的分节讲义，尚不能等同缺失18章。

唯一当前审计入口：[证明义务台账及章节清单](PROOF-CLOSURE-LEDGER.md)。历史原文集中为 [历史审计合订档](AUDIT-HISTORY.md)，其中保留106份历史报告、原README、STATUS和近期附录审计；每份附原始 blob 与固定链接。旧历史相对链接可从对应固定原件打开。基线 [8e3d3d8](https://github.com/jackxiang0329-source/ruoshui-math-notes/tree/8e3d3d888d8501aafbcd5bcbc3b83a7c1f4d7c5c/projects/alpoge-claude-rh-commentary/grh-500p) 完整可恢复。

正文不新增章节以堆积篇幅。closure-main.tex 与 audit/v0113—v0115 仅作待回填证明来源，不是第二套主稿；保留直到核对并完成整本编译。当前研究策略（v0.164）：以[第548章反向终端审计](chapters/541_548_arithmetic_counts_simultaneous_window.tex)及[台账最新工作单](PROOF-CLOSURE-LEDGER.md#v0164--终端反向重构工作单2026-11-25现行优先级)为准。唯一终点为 Dirichlet 右半平面非消失 H；五板块按终端调用逆向追踪，已核验经典定理准确引用，不重复证明；未确认回链的旁支暂冻结，历史正文保留。第211章反例须完成证明项依赖隔离。未完成原始 Lean 全传递公理审计、专家复核及整本 PDF 验收，禁止宣称无条件 GRH。

## 自然语言精简主链（v0.330，2026-11-27）

现有 [closure-main.tex](closure-main.tex) 采用固定模数素数定理替代第二尺度长窗口矩估计；与固定 [自然语言来源](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis/blob/163ad1f1289299b14dad7f48aa292cd5f85c69ca/sections/opening.tex) 及 Lean 精简版的余项定义对照。原 Lean 路径保留于 [v0.289 固定原稿](https://github.com/jackxiang0329-source/ruoshui-math-notes/blob/f34c974d5f5410fa8ccf1ba4731a3887914a0ddd/projects/alpoge-claude-rh-commentary/grh-500p/closure-main.tex)。这只是条件式归约的压缩，不是完整 GRH 证明，也不宣称替代路径已形式化。第一轮静态检查未新增未定义引用，环境成对；提交 07e3fa3 的两项 XeLaTeX 工作流失败，日志下载返回 404，原因待核实。未通过编译验收前不替换 main.tex 或删减历史数学正文。

v0.291 合并 `LongForms.lean`、`RowVolume.lean`、`LiftVolumeHeight.lean` 对应的高度相消及 Gram 恒等式，统一为一个推导并保留源中共同扭曲、两次整性损失、满秩和固定素数嵌入量词。静态审计未删除任何既有标签，环境嵌套、引用及标签唯一性检查通过；未执行 Lean 内核重放。前一版两个 CI 矩阵任务在约两秒内结束且步骤数组为空，不能确定失败是 TeX 源码造成的，不据此宣称编译通过。

v0.292：对照固定 Lean 基线的 `RowBalanced.lean`、`CrystallineRank.lean`、`CrystallineBound.lean`、`OnePlaceDefect.lean` 与 `RibetElement.lean`，统一相对长度的商同构、有限交对角单射、Tate 对偶缺陷及各块总预算；保留三支晶体估计、tame 类型、共同系数环与分解群前件。修正已有 TeX 未定义命令 lambdaLoss 和 mathscr 宏包缺失。现有证明标签全部保留，静态检查未发现缺失引用或环境嵌套错误；深层 period 格子指数定理、局部对偶证明及 Lean 全传递审计未独立完成。不能据此宣称完整证明或 PDF 已验收。

v0.293：合并 `Moments.lean`、`Setup.lean`、`FillingTheorem.lean`、`OneDeterminant.lean` 对应的有限维迹与近满秩张成归约，核实 mainEnergy 的定义，显式给出第一矩与两中心坏投影的常数预算、行空间非零的非循环归约、分歧算子的原像损失；统一奇异 minor 的尾部及 CrudeEnergy 吸收入口。保留全部既有标签，静态引用及环境检查通过；实际相干 link 主项、Bessel 相关积分、质量和测度归一化等仍待独立验收，未运行完整 Lean 内核与 XeLaTeX 验收。

v0.294：核对固定 Lean 基线 `TopFloor.lean`、`FixedLines.lean`、`FiniteSystem.lean` 与 `Moments.lean` 的直接接口，合并重复的底层固定向量衰减、空集常数、顶层紧开平均及 CrudeEnergy 尾项。保留 Haar 归一化、有限平均与点值的区别、全集遗漏 link 的量词和全部原有证明标签。静态交叉引用、标签及环境检查通过；实际局部壳层估计、相关积分 unfolding、Siegel 质量及完整 XeLaTeX/Lean 验收仍开放。

v0.295：核对固定 Lean 基线 `OneVector.lean`、`FinitePlaceDensity.lean`、`TorusMajorant.lean`、`StandardLevel.lean`、`FiniteSystem.lean` 与 `Setup.lean`，精简 Siegel 单向量公式、逆不同理想正交性、Gauss/zeta 预算及水平外质量。修正邻域与截断参数的量词顺序，保留半迹因子、Haar 正规化、末坐标紧开集合与最终包界的体积因子。全部旧标签保留，静态引用及环境检查通过。Weil 原论文逐页核对、模型实现、局部 disintegration、完整 Lean 与 XeLaTeX 验收仍未完成；上一版 CI 两个矩阵任务在约两秒内失败且步骤为空，尚不能定位编译错误。

v0.296：核对固定 Lean 基线 `ChainValuation.lean`、`IntegralAsCosetSum.lean`、`SeesawTheorem.lean`、`AdmissibleComb.lean`、`NamesAtSplitLevel.lean`、`LiftCharacters.lean`、`ConjugatesOfJets.lean`，统一中心差分的原像维数、自由水平短基、有限截断覆盖重数、admissible 组合及共同 seesaw 常数，合并成对 Fourier 链与 N 处公共整模预算。保留每处独立的分歧见证、正规核的导子幂整除、成对标量的重复乘积、嵌入与扭曲的量词；不把有限生成整模 IndexDvd 当作非离散估值环的有限商基数。静态检查通过；实际 theta/Weil 交换、局部 jet 整性、mirabolic 水平识别、完整 Lean 与 XeLaTeX 验收仍开放。

v0.297：核对固定 Lean 基线 `FittingDuality.lean`、`RibetFirstOrder.lean`、`Corepresentable.lean` 与 `LinePointPowers.lean`；统一 Fitting 单行增广规则及逐 tie 代价、共同有限坐标与锐 Fitting 多项式。恢复源对较早非当前块指标的完整条件 X_i R^d ⊆ N，保留兼容泛函的量词、共同多项式在所有允许专门化与扩张的长度界。静态引用、标签、环境检查通过；实际 HasTriangleCost、有限类域商与局部表示接口仍须验收，完整 Lean 与 XeLaTeX 未验收。

v0.298：核对固定 Lean 基线 `TrianglePrimes.lean`、`TateTwistSteps.lean`、`RootsOfUnityPoints.lean`、`DiscreteUnits.lean`；合并奇偶 Tate cocycle 检测、异类型权投影、整数格子消去、共同 Frobenius 选择与两轮辅助扭曲预算。恢复源的圆分域包含及至少四个无穷处条件，明确指标集先于 ν 选择、因子 4 不得遗漏、同一辅助字符控制全部幂次。保留原有标签，静态结构检查通过。实际 IsLaw 关系计数、局部晶体消失、Frobenius 滤子与 unseen-class 长度仍是开放前件；完整 Lean 与 XeLaTeX 未验收。

v0.299：核对固定 Lean 基线 `ReciprocityLaw.lean`、`Avatars.lean`、`SelmerRelations.lean`、`TiltingLemma.lean`、`GreenbergWilesBound.lean`；统一实子域关系降维、Kummer 字符完备性、局部平凡化计数、镜像共同新处及双侧 tame 倍数和 unseen-class 长度预算。保留至少四个无穷处、全虚基域中心元计数、根检测及共同见证的量词。旧标签全部保留，静态结构检查通过；实际 split-primes 关系、一般中心元计数及完整 Lean/XeLaTeX 验收仍开放。

v0.300：核对固定 Lean 基线 `ProjectiveCount.lean`、`ProjectiveModules.lean`、`GreenbergWilesBound.lean` 与 `OnePrimeTie.lean` 的相关路径，统一 Higman 平凡化计数、整格子比较、Sylow 正规化子返回、仿射超平面乘性消去及多处顶系数提取。保留模 ℓ^ν 商内不除非单位、原特征零空间才能消去 ℓ^ν 的区别。主链 9813 行，较 v0.289 减少 2151 行，第一阶段行数目标达成；全部原有标签保留、静态结构检查通过。一般中心元计数仍消费真实 split places 提升、根检测、互反及单位定理，实际局部 tie 与 Ribet 预算仍为前件；完整 Lean/XeLaTeX 未验收，五大板块尚未物理重排。

v0.301：结构性合稿。原 v0.300 的32个历史层标题下130个技术小节重新归入解析与数据（7节）、Theta 短形式与近满秩张成（59节）、高度比较（6节）、Galois/Selmer（58节），另保留原主链总览与第五板块文献/Lean验证、历史附录。原稿固定在 ef12278，各节注释记录历史版本；44处相对位置引用改为明确标签。正文原有证明标签全保留，静态标签、引用和环境检查通过。主链9756行，较9813行减少57行，但增加1776字符（主要为标签、交叉引用及历史版本注释）；本轮为结构合稿，不是实质数学压缩。尚未完成板块内部重复证明清理与完整编译验收。

v0.302：在五板块正文内统一标记 Hecke 指数、第二矩调用、顶层 Bessel 能量及相关积分共同系数，精简整求值张成、对称幂对角配对、class mean 迹构造与紧开阶梯函数，去除仅重复引用的历史小节。核对固定 Lean 基线 MarkedPrimeType、SizeEstimates、LocalStatement、FiniteSystem、GlobalSieve 的实际声明；保留任意截断参数、Frobenius 相容、同末坐标及共同 Gram、索引单射和 Weyl 移动后水平外整性。主链9541行、265214字符，本轮减少215行及4384字符，原有标签全部保留，静态引用与环境检查通过。实际局部积分、Hecke 代表、class mean 指标方向及完整 Lean/XeLaTeX 仍须独立验收。

v0.303：核对固定 Lean 基线 OddShaBound、StickelbergerInteger、ComponentBound、GaussSums 的实际声明，统一奇部共同整数、检测点长度、Bernoulli/Voronoi 构造、奇字符单位和与 annihilator 消去、Gauss 和到 Jacobi 族的赋值及分布关系。明确 CM 域嵌入圆分域、系数环足够单位根、共同整数先于素数及扭曲选择、不除以2和分布关系仅差单位根。主链9240行、259807字符，减少301行及5407字符，旧标签全保留、静态引用与环境检查通过。Kolyvagin降阶原有证明保留，未完成全部导数类接口、经典文献与完整 Lean/XeLaTeX 独立验收。

v0.304：核对固定 Lean 基线 ComponentBound、Components、OddShaBound、Avatars，合并 Kolyvagin 降阶、Kummer 模互反、CM 字符分解、导数类构造及大小素数检测。保留两种截断模数、共同 Chebotarev 预选、任意有限系数模、局部单位取根与两处主单位比较，明确小素数检测的替代纸面路径。最终主链8764行、252535字符，较v0.303减少476行及7272字符；旧标签全保留，静态引用与环境检查通过。上版CI矩阵任务1–2秒失败、步骤为空，尚无XeLaTeX实际执行证据；完整内核、文献和局部接口仍未独立验收。

v0.305：核对固定 Lean 基线 RibetElement、OnePlaceDefect、DenominatorBound、FewLowJumps、ExponentTheorems、LiftVolumeHeight 的实际声明。合并 Ribet 分母与总估值、深度常数相对长度及低跳跃损失；修正 liftVolume 接收原扭曲而非已取幂扭曲的记号，恢复 tame 分支存在 n 使 ℓ=D.g(n) 的条件。主链8540行、248936字符，净减224行及3599字符；旧标签全部保留，静态引用和环境检查通过。crudeUnit、实际尺度、局部 period 格子、迹关系与完整 Lean/XeLaTeX 验收仍开放；两项CI仍失败。

v0.306：核对固定 Lean 基线 New/Main、DataExist、AdmissibleData、Different、OneSidedCriterion、ZeroFreeTwist、ShortAndEnough、LongForms 的实际接口，合并五个终端归约、极点留数和 Landau 判据、Gaussian 均方及二次扭曲零密度、固定模数平滑余项、Behrend 球面编码与完整共同算术数据。保留五项尺度、所有允许素数及共同扭曲量词、缺失维数项；明确 Poisson 对偶为共轭字符及 gProd 的记号。固定模数第二尺度替代回收并非原 Lean 长窗口内核重放。主链8304行、244661字符，净减236行及4275字符，旧标签全部保留，静态引用及环境检查通过。实际 A/B/C 深层供给、文献精确对应与完整 Lean/XeLaTeX 验收仍开放。

v0.307：核对固定 Lean 基线 FrobeniusFactors、RootLemma、Counting、GlobalSieve、LocalStatement 的实际声明，合并泛矩阵带行过滤、跨旗双过滤与 Frobenius 放大、正核筛法递推、双侧 Hecke 指数及共同重标。保留商环首一因子计数、陪集方向、频率包络对允许缩放及有限集的量词、同一 Hecke 系数服务所有支撑点的条件。主链7874行、238090字符，净减430行及6571字符，累计减少4090行，八千行阶段达成。全部原有标签保留，静态引用及环境检查通过。实际局部算子、投影同余、测度及 Satake 接口、完整 Lean/XeLaTeX 验收仍开放。

v0.308：核对固定 Lean 基线 DeepFormCost、ElementaryDivisors、InterlacingCone 的相关声明；统一整模有限族指数与配对、加权消失成本、深度局部插值与维数、循环锥精确体积及平移、近似投影张量消去、原始深度因子。保留非离散赋值环、CRT 重数、共同框架、Jacobians、正负均值及模截断间隔条件。两次证明稿提交后主链7455行、230982字符，净减419行及7108字符，全部原有标签保留，静态交叉引用及环境检查通过。实际表示方向、class mean、parahoric 及根权识别仍需独立验收；完整 Lean/XeLaTeX 尚未验收。

v0.309：核对固定 Lean 基线 NearTerms、GlobalSieve、TopFloor、GlobalToLocal、Moments、LocalStatement 的相关声明。合并相干主项归一化、频率点态支配、余维一 Minkowski 正交格子及倒数和、逐层移动与共同局部子模、六次分母包络、相干块不重计数及共同 Gram/amplitude。保留共同有限处截断量词、实际局部 raising、向量相位等式及正有限测度条件；余维一格点证明为纸面特化，不称为一般 Lean 证明重放。主链6961行、222897字符，本轮净减494行及8085字符；全部旧标签保留、静态交叉引用及环境检查通过。实际广义指数规范、壳层积分、局部轨道邻域及完整 Lean/XeLaTeX 仍待验收。

v0.310：核对固定 Lean 基线 FiniteSystem、SeesawTheorem、AdmissibleComb、IntegralAsCosetSum、NamesAtSplitLevel、LiftCharacters 的实际声明。合并 Siegel–Weil 单向量、逆不同理想与 Gauss、水平外质量及包界、覆盖重数、Seesaw 共同见证、分裂处成对 Fourier 和水平素数整性。恢复包界的点族二次型及局部轨道前件，明确正整数 M 沿有限 adelic 零邻域的整除选择；修正旧稿对 normUnit 的过强解释，直接消费 normUnit_smul，并补全展开周期的端点条件与最终 seesaw 等式。主链6828行、219552字符，较v0.309净减133行及3345字符，旧标签全部保留，静态引用及环境检查通过。Weil 模型、测度、实际 jet 与字符估值及完整 Lean/XeLaTeX 验收仍开放。

v0.311：核对固定 Lean 基线 FiniteSystem、IntegralAsCosetSum、NamesAtSplitLevel、LiftCharacters、ModuleIndex、SizeEstimates、LocalStatement、TwistedHeckeType 的实际声明。合并主链总览的重复局部整性与 Seesaw 展开，明确截断偏移 b_T(τ) 与联合有限 adelic 邻域，恢复中间秩至少1及分歧标量的剩余约化条件。按 IndexDvd 的真实有限族定义说明公共原像子模；水平素数 N 处 allowedLoss=4mfb、mfb≥1，β<−4mfb+1≤−3mfb，故指数 e_N≤4mfb·dim C 与 gauge≤N^{3mfb} 分别满足预算，保留共同嵌入、扭曲及 good datum 量词。主链6819行、219764字符，较v0.310净减9行、增加212字符（明确数学前件和符号，非纯字符压缩）；136个旧标签保留、147处静态引用可解析、环境嵌套检查通过。主链提交 a980c014ddae22b8e58c30ebbeb4a6a0b6bd0cce。未独立验收 Weil 模型、局部测度、jet、字符估值、Lean 全传递公理及 XeLaTeX 编译；不宣称 GRH 已证明。

v0.312：核对固定 Lean 基线 DeterminantBound、DenominatorBound、LiftVolumeHeight、ComparisonForms、RowVolume、LongForms、Heights、OneDeterminant、CrudeRows、CostOfSquares、TriangleLevelExponent 的实际声明。合并局部共同整点与 Gram 行列式、共同比较形式及族高度转移；恢复比较形式整性仅在素数与扭曲导子互素时使用的前件，区分无扭曲复大小界。补明同一补基的缺失维数 h=d_r−n、两个共轭嵌入各自的整化矩阵、额外预算 h(A_crude+g)≤d_rb；保留平方体积、原扭曲与取幂扭曲区别。恢复 Ribet 分母接口的辅助扭曲、标签投影、行字符关系及自然数下取整 Selmer 截断，并区分 rowBudget 与乘 log ℓ 后的实指数。主链6753行、219677字符，较v0.311净减66行、87字符；136个旧标签保留、148处静态引用可解析、环境嵌套检查通过。主链提交 50e9f153dcd5bc974c581c3a2c1853396af7db27、1c372ccaec4a0a6f7344f864b6ae9ea4851d246a。实际比较形式积分、粗行投影尺度、Ribet 元及 Selmer 供给、完整 Lean 全传递公理及 XeLaTeX 编译仍未独立验收，不宣称 GRH 已证明。

v0.313：核对固定 Lean 基线 RibetFirstOrder、RibetCramer、FittingDuality、BlockFittingBound 的实际声明。合并共同群环选择器、DVR 对偶及单行增广、双伴随 trace ideal 和分块 Smith 长度推导；恢复 ty 单调分块、支撑理想的 colon 关系、修正多项式模 p 整除、HasTriangleCost 同一检测集及其两项长度条件。保留非交换乘法次序、不除以 β、严格截断 b₀<v(p₀)、共同系数代数及目标点首项条件。主链6678行、219269字符，较v0.312净减75行、408字符；136个旧标签保留、149处静态引用可解析、环境嵌套检查通过。主链提交 604bdf4fe7d3e4a6f9a27308c07f155574b4600d。实际 obeyingCocycles、局部晶体、Selmer 长度与完整 Lean 全传递公理及 XeLaTeX 编译仍未独立验收，不宣称 GRH 已证明。

v0.314：核对固定 Lean 基线 TateTwistSteps、OddShaBound、StickelbergerInteger、ComponentBound、GaussSums 的实际声明。合并 Tate 扭曲三角、奇部长度与共同整数、逆字符 Artin 互反、Gauss 赋值标记及 Jacobi 分布式，精简 Voronoi 同余和单位和消去。区分 e=0 的局部 Weil pair 条件与 e>0 的完整 cyclotomic 核；保留先选共同整数、后选局部素数的量词顺序，双倍因子与整除方向，以及 Jacobi 分布式仅模单位根成立。明确 Artin 正字符权重来自逆向共轭、非有效 Chebotarev 不依赖 GRH；共同 annihilator 不替代检测点数界。主链6546行、217171字符，较v0.313净减132行、2098字符；136个旧标签保留、150处静态引用可解析、环境嵌套检查通过。主链提交 879dcda1acad76f0385c2af2b8bf46ccd3f5d9af、274b2ac770f87d0467dad3e4e9255bcdd49dcce9。实际局部晶体、类域论接口、Kolyvagin 导数检测、完整 Lean 公理依赖及 XeLaTeX 编译仍未独立验收，不宣称 GRH 已证明。

v0.315：核对固定 Lean 基线 ComponentBound、OddShaBound 的相关实际声明。合并 Kolyvagin 降阶、模 ℓ Kummer 互反、CM 奇分量字符和、小素数共同检测及导数类偏移与局部传递；区分原模 ℓ^ν 与辅助模 ℓ^m，恢复新处分解群逐处检测、有限预选顺序、底层单位条件、局部环 Nakayama 前件及不除以 tame 参数。保留 Frobenius–inertia 传递中从 A 到 γ⁻¹A 的单位根刚性及偏移无关性，不假设辅助素数彼此模对方为1。小素数检测为传统替代路径（局部指数取 ℓ 而非源 M），Artin 商阶只用上界。主链6480行、215827字符，较v0.314净减66行、1344字符；136个旧标签保留、149处静态引用可解析、环境嵌套检查通过。主链提交 06c856d18c6c47458cf4b52da8a80b9346d30e35、72d978678cec43e42a683b9d70466e9648934e00。实际类域论、局部 tame 满射、导数类根选择、完整 Lean 公理依赖及 XeLaTeX 编译仍未独立验收，不宣称 GRH 已证明。

v0.316：核对固定 Lean 基线 DiscreteUnits、TrianglePrimes、ReciprocityLaw、SelmerRelations、ProjectiveCount 的实际声明。合并有限模原始关系、整数格子消去、异类型权投影、共同 Frobenius 选择、实子域关系及 Greenberg–Wiles 一维平凡化计数。明确 4 的整除在 Z_ℓ 内、逆幂差为单位倍，保留检测集先于截断、W 的滤子前件及有限开集交；恢复全部实处的 2X(c)=0，而非仅固定复共轭。保留局部 coboundary 条件、无限处自由平凡化坐标、额外两处根检测及主 idèle 覆盖；一维素于 ℓ 的平均投影为传统特化，不宣称一般 Higman 投影版已重构。主链6318行、213296字符，较v0.315净减162行、2531字符；136个旧标签保留、150处静态引用可解析、环境嵌套检查通过。主链提交 3ad28b3f42af6a2ad97ec5766568386760960a80、1b2af1145946c42fa5d80a2ecbdf861f3e203594。实际 split 关系、根域选择、正向互反、局部 tame、完整 Lean 公理依赖及 XeLaTeX 编译仍未独立验收，不宣称 GRH 已证明。

v0.317：核对固定 Lean 基线 SplitPrimeReciprocity、SelmerRelations、Avatars、RootsOfUnityPoints 的实际声明。补足正向互反中实无限处的局部幂条件、逆向全虚前件、共同例外集与中间域主 idèle 覆盖；保留 tame 规范、共轭权、corestriction 不除以群阶及零关系传递。合并段内短行（此部分主要为重排，不代表逻辑证明缩短），并精简度数无关 Gauss 范数与多变量共同根单位选择，明确先统一阈值、后系数环、最后输入的量词顺序及空指标边界。主链6045行、212644字符，较v0.316净减273行、652字符；136个旧标签保留、150处静态引用可解析、环境嵌套检查通过。主链提交 58b8bd019bfcbe09644b3ce6cd078ae72c5f0fd3、049bdfe358986c1b2163959bb1037c152b385eac。实际局部类域论、tame 规范、Frobenius 滤子、完整 Lean 公理依赖及 XeLaTeX 编译仍未独立验收，不宣称 GRH 已证明。

v0.318：核对固定 Lean 基线 Corepresentable、LinePointPowers、TiltingLemma、TwistTheorem 的实际声明。合并共同有限坐标、锐 Fitting 行列式、一般斜率及逐级择素下降、辅助反循环字符与释放 tie 的双侧行列式损失。明确矩阵函数在形式多项式环中不必为群同态、模数消去使用线性同构而非商环求逆、统一处数预算先于根阶选择、DVR 长度与归一化估值区别、固定 helper 及全部斜率可容许的新处前件。保留原表示惯性平凡、点字符有效阶与 affine 惯性指数、逆共轭侧、释放 helper 须 u=1 等前件。主链5916行、212143字符，较v0.317净减129行、501字符；136个旧标签保留、151处静态引用可解析、环境嵌套检查通过。主链提交 0ed316c5cc233d573a989ccdfde94e2e50988955、4589b07deab0dd6816c4cac88db482997e786938。择素下降仍消费实际 unseen-class 与各向同性计数；局部 tame-affine、类域论、完整 Lean 公理依赖及 XeLaTeX 编译仍未独立验收，不宣称 GRH 已证明。

v0.319：核对固定 Lean 基线 DenominatorBound、LinePointPowers、TwistTheorem、TiltingLemma、Corepresentable 的实际声明及 ribetNormaliser、localCocycles 的搜索定位。补足有限正规化算子只对非恒定特征根1类共同非零、共同消去多项式先于最终截断；修正两次根单位选择中的逐行测试点，Selmer 行沿各自斜率直线、Hecke 行仅改变 helper 坐标，分开双侧行列式损失及逐处8δ损失。核对各向同性字符单射、完整加法共轭律及标量移入泛函输入；明确 localCocycles 是全局连续 cocycle 的局部限制像、Y 可大于全局 Selmer、归一化评价满射与原平衡条件。主链5855行、212622字符，较v0.318净减61行、增加479字符（补足前件优先于压缩）；136个旧标签保留、151处静态引用可解析、环境嵌套检查通过。主链提交 1792942d2ddfe72595718d1b44e70279da93f636、f63a129066f02139e2818b77d3bbe09b3cb961eb。实际镜像新处、中心元平凡化、Hecke局部递推、完整Lean公理依赖及XeLaTeX编译仍未独立验收，不宣称GRH已证明。

v0.320：核对固定 Lean 基线 TameCocycles、TiltingLemma、GreenbergWilesBound、ProjectiveCount、ProjectiveModules 的实际声明及 FrobeniiDetectRoots 定义的搜索定位。补足镜像新处中 U 不必共轭稳定、H 的正规闭包来源、全斜率量词、同一 tame 倍数及算术 Frobenius 符号，区分镜像假设与推导恒等式。明确 Higman 标量参数1并非秩1、迹等变化换元、整格子特征多项式比较、torsion 消去、Sylow 正规化子的提升根检测及根差条件、余限制常值 coboundary 修正、仿射截面及稳定过滤。主链5860行、213654字符，较v0.319增加5行、1032字符；136个旧标签保留、152处静态引用可解析、环境嵌套检查通过。主链提交 0c8aa550f6ab020bf3409f0c58f5472d90b80100、788bc38bb94ae5674120db781f45587c3dd38ffa。上述为条件式传统证明重构及源接口核查，实际类域论、split提升及局部tame规范、精确文献引用、完整Lean公理依赖和XeLaTeX编译仍未独立验收，不宣称GRH已证明。

v0.321：核对固定 Lean 基线 AuxPlaceOperators、OnePrime、OnePrimeTie、ChainLemma、TypeFrobenius 的实际声明。修正辅助水平Higman权的约化轨道模型、转移与行列式字符、原环群阶消去和模环保留2n!的条件；明确单处tie的Artin与逆Frobenius约定、根串归一化、整算子提升、链引理正交与两条独立的加权恒等式。补写TypeFrobenius中非平凡惯性像上的Vandermonde消去，保留Jacquet指数与局部全局相容性的真实供给，未声称Frobenius在整个表示为标量。主链5775行、214249字符，较v0.320净减85行、增加595字符（补充必要代数推导）；136个旧标签保留、147处静态引用可解析、环境嵌套检查通过。主链提交 f060000ce65ae3bb2670c7883033f57211001e6f、59cff06184f47136556dbf010a2789c1942a6687。实际Jacquet指数、局部全局相容性、链引理正交及整算子提升、完整Lean公理依赖和XeLaTeX编译仍未独立验收，不宣称GRH已证明。

v0.322：核对固定 Lean 基线 OnePrimeTie、BlocksAndCocycles、RowBalanced、CrystallineDuality、GaloisLattices、CrystallineRank、CrystallineBound、OnePlaceDefect 的实际声明。完善多素处递推筛选因子、F2归纳量词、迹理想原像、循环左商与特征零空间中的最终消去；明确输出Hecke函数先于待测形式选择。完善Artin–Rees图格子、局部联合单射及晶体cocycle饱和性；补足局部对偶中的同一提升、Tate配对、第三晶体cocycle及全部正交成员量词，记录晶体缺陷的尺度及Kummer chart前件。主链5776行、215458字符，较v0.321增加1行、1209字符；136个旧标签保留、147处静态引用可解析、环境嵌套检查通过。主链提交 3523f7c4b6a1879d10419033f13f22d003881c59、67bcd5652165ac729364c3efe0c2136cff506aa4。实际局部对偶指数定理、晶体指数定理、各块损失总估值、完整Lean公理依赖和XeLaTeX编译仍未独立验收，不宣称GRH已证明。

v0.323：核对固定 Lean 基线 RibetElement、RibetFirstOrder、AptTupleDefs、ExponentTheorems、FewLowJumps、SparseThickLetters 的实际声明，并定位 IsAuxTwist 及 LongGap 切点声明。补足各块允许类的共同格子、分解群相等及 eventual 量词，严格区分行块和字符块截断、三角分离常数与全局群阶，先独立由局部缺陷界证明行块严格小于截断，再调用 Ribet 一阶定理；核对 crudeUnit、rowBudget、双侧附加惯性总估值及常数吸收。补足普适侧配对量词、低跳跃深度指数和三阶段预算、零缺陷分支及切点传播的尺度与长间隔条件，区分51κ湮灭指数与chart分歧指数。主链5833行、218506字符，较v0.322增加57行、3048字符；136个旧标签保留、148处静态引用可解析、环境嵌套检查通过。主链提交 8ed4d2ce2266f5068badfe55377db41e5dbaca95、f3ac5fcfb773bac550e5d84e249d68d5b7ecdedf。实际period格子安全性、深度提升供给、晶体局部对偶、完整Lean公理依赖和XeLaTeX编译仍未独立验收，不宣称GRH已证明。

v0.324：核对固定 Lean 基线 ExponentTheorems、SparseThickLetters、LongGap、PairingDefs、CupProductBound 的 tame 指数、三侧湮灭多项式、限制后晶体性、lift ideal 递推与四组安全性条件，并核对 Statements、Main、New/Main、LongForms、ShortAndEnough、DataExist 的终端调用，定位 OneSidedCriterion 的相关声明。补入现有 PROOF-CLOSURE-LEDGER.md 的精简版直接调用证据及固定源 blob，明确旧版 allChi 台账仅作历史对照。主链5896行、221197字符，较v0.323增加63行、2691字符；136个旧标签保留、148处静态引用可解析、环境嵌套检查通过。主链提交 63bb9c03fe7f505ef015af312b75a08e434bb9b5，台账提交 a97eaf351bd929b9c2c81f11d9f90b5eee56a958。实际 smallPart 整性、period 格子提升与安全性、晶体局部对偶、几何供给、完整 Lean 证明项依赖及独立内核重放、当前 XeLaTeX 编译均待验收。未证明历史第211章反例的传递隔离，不宣称 GRH 已证明。

v0.325：固定 Lean 基线读取公理检查脚本、Comparator 白名单、Challenge 题目占位、工具链及文献分类；区分配置、作者报告、独立运行日志三个证据层级。展开 smallPart 与常数模的零交、Artin–Schreier–Witt 差分、near-one 有限 Witt 坐标证明；核对 tame 初始公共幂界，纠正 cup 比较中乘数不必为单位。主链5969行、224143字符，较v0.324增加73行、2946字符；136个旧标签保留、148处静态引用可解析、环境嵌套检查通过。主链提交 b5267b1713f99cae8815c0b178df9fffa672de6e、ee4fbbb44ef168346072aa7ee8e7ebfe235e948a；台账提交 a7ff8b28bddd12879a7ae689c91cd0343703bb3e。v0.324记录提交的combined status及PR workflow查询为空，不推断不存在所有CI。未独立重放Lean/Comparator或取得当前XeLaTeX日志；period首项格子、四组安全性、完整cochain核对、几何供给及历史反例隔离仍待验收，不宣称GRH已证明。

v0.326：固定 Lean 基线核对 LongGap、CupProductBound、HodgeExpansion、CrystallineDuality、RealPlaceSymbols 五个源文件的相关证明体；展开两次配对的指数条件、切点传播、四组安全性的差分比较及 near-one 局部常值，补足 Cartier 对偶、相反 Tate 扭曲、最大正交乘积与整除消去。主链6086行、228319字符，较v0.325增加117行、4176字符；136个旧标签保留、148处静态引用可解析、环境嵌套检查通过。主链提交 973814bcafbf42ca99a7ec3e324f9dd52cfa36b2；台账提交 fa5dafa3daa6888cc26043d0b8b6a1c61826f3c3。首项period格子、逐字母安全性见证、晶体秩公式、正交最大性与余限制供给仍待独立验收；完整Lean依赖、内核独立重放和当前XeLaTeX编译未完成，不宣称GRH已证明。

v0.327：固定 Lean 基线核对 HodgeExpansion、CokernelKillers、HodgeTateProjectors、RealPlaceSymbols、BlochKato 五个源文件的相关证明体；展开 Hodge 基泛函分解、配对饱和性、晶体余限制的有限左陪集求和、最大正交子群返回和有限群整除，并给出晶体 cocycle 秩的传统条件式计算及清分母。主链6215行、233110字符，较v0.326增加129行、4791字符；136个旧标签保留、148处静态引用可解析、环境嵌套检查通过。主链提交 d4fa52d5bcafc2a69f9880a4ca11d284aa2b994b；台账提交 641632ba9c422e917345dacefb0e789c2bd525d8。实际frame theorem、Fontaine基本正合列、Hodge类型泛函、Kummer非退化性、局部不变量及投影公式和晶体秩有限生成仍待独立验收；未独立比对文献原文、重放Lean或编译XeLaTeX，不宣称GRH已证明。

v0.328：固定 Lean 基线核对 BdR、FrameTheorem、PeriodMatrixFrame、AmaxStructure、RealPlaceSymbols 的相关证明体，另读取 PeriodMatrixBasis 并定位 CrystallinePeriodMatrix 与 ThetaKernel。区分 Fontaine period 环满射及上同调正合列，核查显式见证结构；展开 Frame 矩阵夹逼，复查对称跳跃窗口矩阵高度2h与格子损失h的区别；补足平凡模Kummer计数与非退化归约、有限有理秩推出整cocycle有限生成的有限评价单射证明。主链6338行、237819字符，较v0.327增加123行、4709字符；136个旧标签保留、148处静态引用可解析、环境嵌套检查通过。主链提交 377dd2871d43089d03508f85688b46b1d2928f63、b27d35c957bed7b42ebda56bc0bdc5a76a749010；台账提交 7888c96f8f118e3a8a40b59f609b3624642e8486。period矩阵构造、逐层除性、radius_lemma、Fontaine近似及环比较、有限有理秩前件、循环类局部不变量及一般模逐级化简仍待独立验收；未运行Lean或XeLaTeX、不宣称GRH已证明。

v0.329：固定 Lean 基线核对 CrystallinePeriodMatrix、ThetaKernel、FundamentalKernel、CrystallineLimit、ProjectiveModules 的相关证明体；补写一般有限模短正合列、Cartier 对偶核像基数与正交归纳，Fontaine 核的公共 μ 幂下降，Period 矩阵全层整化与过渡矩阵固定性、τ 除性归约，以及 Radius lemma 末尾两次 p^(2δ) 近似形成 p^(4δ) 张成的代数分解。主链6455行、242380字符，较v0.328增加117行、4561字符；136个旧标签保留、148处静态引用可解析、环境嵌套检查通过。主链提交 6bc60374828d67d045c7462693d027f82deae95a；台账提交 24af0fcbff623f788c7e76609ec9f458d296d95a。Witt常数坐标除性、BPlus除性及contraction、Period矩阵整除测试与自由基、Radius近似收敛、Kummer底例局部不变量与文献仍待独立验收；未独立重放Lean或编译XeLaTeX，不宣称GRH已证明。

v0.330：固定 Lean 基线核对 ThetaKernel、PeriodMatrixBasis、HodgeFrame、AmaxStructure、CrystallineLimit、SuccessiveApprox、CyclicNorm、RealPlaceSymbols 八个源文件的相关证明体；补写 Witt 全 Frobenius 核中先证 μ 再推出 τ 的无循环整除链，Period 模的分离/无挠/饱和/秩界与有限自由基，Radius lemma 的 z 进分离、阶乘估值校正和 p^(2δ) 两次近似的 p^(4δ) 矩阵消去，以及局部 Kummer 计数和 classOfInv/cyclicClass 非退化链。主链6694行、248875字符，较v0.329增加239行、6495字符；136个旧标签保留、148处静态引用可解析、环境嵌套检查通过。主稿提交 f987d9d7e42bf877f73cd3fae0a69ce39c79b8f7；台账提交 8fdbede8a4cebe54f9a14c14559e47884a76a4a6。固定源 combined status 无状态项、PR workflow runs 为空；容器有XeLaTeX/latexmk但无仓库工作树及Lean/Lake，故未做内核重放或整稿编译。Witt底层坐标整除、Period自由基Lean重放、Radius完整传递依赖及Kummer/局部Brauer原始文献仍待独立验收；不宣称GRH已证明。

## 构建与交付

- 安装 XeLaTeX、latexmk、Noto Serif/Sans CJK SC、TeX Gyre 字体。
- `python3 scripts/check_tex_structure.py`：检查章节范围、路径、编号和交叉引用；静态检查不是编译。
- `python3 scripts/check_tex_structure.py --merge`：在 build 生成单一候选 TeX（不覆盖正文，不自动提交）。仅在整本编译、数学内容与字体质检通过后，才允许采用候选文件替换原章节文件。
- `bash build.sh`：原主稿编译。完整日志、中文嵌入和 PDF 渲染均需检查。CI 失败不能冒称已通过。

本轮减少文档文件数量，不删除任何数学正文或程序。其余证明文件精简须经实质去重与全量编译门槛。
