# 第五十八批固定源码审计：Hodge–Tate 余特征标、Plancherel 与水平计数
基线 ade075690ab34a33756b211c75289d1da0180c25，第308章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取关键定义和证明（路径相对于 src/Development）：
- AbelianVarietyTheory/Proofs/InertiaEigenvalues/VanishAtHodgeTateCocharacter.lean — 2095d6d5482b060e2859ddbda38965c732bcf636；MemClosureOfJumps.lean — ef7c8ab81040f769fe4b87ab71b1ffe3d8187c1e。
- WeilBound/CoreStatements/PadicHodgeComparison/CocharacterLieDivisors/StGalW.lean — 07e476260a2cab5634de8883b03bc57d3b9b7cc7；CocharacterLieAlgebra/PCocharToLie.lean — 341aae58ea3b1dc766e9cb5fc7ed1880f3c59a08。
- AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/ZetaCharacterDivisibility/HtCocharOf.lean — 032bb68dd88444718d1cbe34978d6fc6fcf9b25a；PhiOfDivOf.lean — db82432f63ea9e9c968346b2718ba06056d239bd；PLacBridge.lean — 0ec08c6ab1aff8b3168cc2020b49753e1c0bbf18。
- 同 GaloisRepresentations/SeparatingAlgebras/StGlob.lean — 3592cafab2b75e3ee25513520e895effea62a243；SmallPf.lean — 28f1e2f1d0a3737b7ec3ff9d19749a7e941e8611；Planch.lean — e71c371626ba824b6e6a0ea1f3e60f133b365640。
- GammaConjAt.lean — 00ab473e546d4399406d5f8c5ee04e94d74189d2；HalfCancel.lean — 0bb985d915aba69fde19ed37d2055e76e6634b3d；HalfInt.lean — cb58b1cf16b51a53159ebe561e9746b274bb99bc；RIntPf.lean — 7e7f72c790ace569ad8a11174ff05d5dbc00b783；GammaInt.lean — f0252019da8eb13f91742344aa70b1935d838d17；GammaConj.lean — fa20196ca062c4136d7bb14d8cf1181a8b03ee9d；StLocB.lean — 3bbf932cf3a7b1937a49c9cd5259b366711b8e30。
- EigOfHasSat.lean — 095bc41c2f8f330a09f3ee428bcfd0ea94c0eea5；GlobOp.lean — 3437c59e7f7b086cfde89a1eaa87870ad1f4ebca；CoverPf.lean — 9f0fd28ffde8865c963546d14374ecc31d362a8a；EqOneOfFinInf.lean — a5fa4058f50febc9e58b2458d8d1a857c2c6a47c；OpOfFinsetSum.lean — 05f77fbe0a8d36fa52425b3515bc2450617212f4。

309–311：实际 Tate 非零扭曲不变量条件下，用主元坐标证明分级稳定子空间分裂；真实余特征标消失理想保持、局部到全局、LacBridge 的有限集枚举、双数微分（含负整数幂）。保留经典 Tate 不变量、de Rham/Hodge–Tate 比较、JumpCard 和实际 HTRichEx 几何数据。SenWLac 是经 HTCochar 的路线，不是任意 Sen 算子直接属于 Lie 的断言。
312：准确 half/dens 定义、支配指数下 Fourier 常数项；实际 RFormula 分母方向为 half(z^-1)，乘 dens 后为 half(z)，由 HalfCancel 再次核验并修订正文。Macdonald 与 Satake 经典公式及真实源 RFormula 的来源仍为输入。
313–314：实际 Planch 的 m² n! 归一及积分等式，LocOp 离散系数乘 Haar 量 m、GlobOp 的有限支撑传递；SmallPf 确认对复非酉坏点亦恰取1，非零多项式零测与支配收敛。真实局部整体张量作用仍为输入。
315–316：Cover 的有限类集乘水平指数、Sep 的紧集内有限有理候选与统一阈值；Count 的 ε/(M|S|+1) 截取和维数上界。与前批 CountGen/DenseGen 接通条件式代数链；保留实际类集有限、局部模型、PartFacts、Ell、FrameOps 等输入。

未独立执行 Lean kernel replay，未确认 XeLaTeX 编译。真实 FamEx/FamWt、CoverExists/Breuil–Kisin、权一几何及 HTRichEx 产生、Siegel–Weil 局部首项、VWin 和最终公理依赖仍待闭合。第211章反例继续保留，未确定其最终传递依赖。最终 GRH 尚未独立证明。
