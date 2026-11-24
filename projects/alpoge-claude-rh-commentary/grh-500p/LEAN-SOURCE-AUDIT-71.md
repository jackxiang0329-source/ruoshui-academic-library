# 第八十九批固定源码审计：解析坏集、Selmer 特征空间及 Landau 窗口

基线 3f40440218f702b1bafe0c3b11526fcaeb7d72a2（第556章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。A = src/Development/AutomorphicArithmetic/；M = A/MeanSquareBounds/；L = A/DedekindLFunctions/LandauTheorems/；J = src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/。实际读取下列声明或证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| M/meanSqK.lean | 136f54f1321278b0ed23791fb2660ddd162bac97 | 五项均方估计吸收 |
| M/BadShare.lean | 5cd176ccccf4c232a31c6f852536aa579320d4d3 | bs_block、bs_markov、二进分组 |
| M/CountBadCore.lean | 21abeb93cac94666454d133f31160e8a8290fdfb | 坏字符选择、单射 |
| M/StagePow.lean | 2f7159075ea0e309f4a7ff7e237ede7b71bbe5e7 | 两类坏集、阈值 |
| J/CountZAll.lean | 05913e317e80aa22414e39b3dbdb2be45507c2f9 | zero_density_box 的实际组装 |
| M/Kappa4Loglog.lean | e7f65342e957fa42936e7d8223888312a8967462 | 对数导数与常数4 |
| J/TailContour.lean | 172dc8ec7a49b85b8140055cf79571e9c2549d38 | 局部无零框、矩形轮廓误差 |
| A/AutomorphicVarieties/GaloisLibrary/SelmerTransport/SelBaseEig.lean | 7b42f0747727ee3ca2ddc740b4102d21bcc0620a | 共轭及坐标特征空间 |
| L/LandauGrowthContra.lean | bf6f3c703e6ae4f7fa37d4a7fd59eaa2e2aeeeda | 指数增长矛盾 |
| L/landauWindow.lean | 7915058f10b33a52652290cd887cbccdc00e676a | Taylor 系数及极点分支 |
| L/lemmaL.lean | 6c37aebd05121b6d68e3532d8529f0ce8357386f | 窗口到字符无零 |
| L/ZeroFreeOfRpowWindow.lean | 2ed00ad3aa862f3e522686557fb8f559b17fc002 | 固定幂宽窗口 |
| A/PrimitiveCosets/Imports.lean | 2dc9b4e690951c66ffe443e279fcada259bcce13 | FormB 的真实调用 |
| src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/TopWin.lean | a6ac464a67f99a546566ee3a3e0fd1db1f4c2550 | epsilon 选取、level_of_tiedWin |
| A/CharacterBoxes/ZeroFreeAllOfTopG.lean | 54d1b4b84e8c4b97c98379f0bf1bd6bf2f3b2da1 | TopG、FamilyClassConnected、终端组装 |

557：均方五项的统一参数吸收；保留 meanSq_abs、例外项及系数和输入。
558：变化取样点必须使用导数控制，二进分块及几何级数给统一坏集比例。
559：坏素数到坏本原字符单射、3/8 与 9/10 的指数余量、有限并集；实际局部 ZeroFreeBox 不等同 GRH。
560：轮廓差分及有限和、1000 log log Q 与 4 log Y 的条件式常数；保留局部框及轮廓定理。
561：Selmer 共轭作用与有限自由坐标、共同特征空间和长度基变换；补足第555章未读支路。
562：指数增长严格矛盾，d<e 不可删。
563：非实极点及正实留数分支的 Taylor 系数下界，窗口上界与矛盾；保留 PoleData 和窗口核估计。
564：FormB 的真实窗口判据、epsilon 量词及 TopG 组装；仅局部直接接口非循环证据，不作完整依赖结论。

下一批优先核查 CountZDetect/Moll/Dual/Pair、meanSq_abs、PNTFinal、Siegel 下界、poleData、landau_tails、landau_dichotomy、landau_nearest、WindowHypOfRpow、level_gm_le_on_family_scales、FamilyClassConnected 与 TopG 的实际证明；继续保留第70份报告中的 fieldChi、shortNorm/smallOne、boundedTw、admissibleClassesTwistedChar、Abs.coord_count 等未读证明。第211章等秩反例完整传递常量隔离未完成。未重读原 PDF、未独立 Lean kernel replay、公理审计或 XeLaTeX 编译。GRH 尚未独立证明。
