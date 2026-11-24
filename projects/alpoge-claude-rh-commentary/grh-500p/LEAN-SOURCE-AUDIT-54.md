# 第七十二批固定源码审计：GeoOne、几何旗、Pack 与 HTRichEx
基线 6acdc08d63d69ad01bb668e191b06ad71a80ff60，第420章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取的声明及关键证明片段（相对于 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/）：
- IntegralStructures/GeometricFlagBases/：WeightOneGeometricRealization.lean — 4af6c909184001b272f7bfc504eac4606dcda763；GeometricRealizationOfWeightOne.lean — a3966183e2d20f54fc7109a14dcf14979d89d8e1；GeoOneOfParts.lean — 3954be7d48aae14c9c362152bdb3fffdb968fa05；HodgeTrAt.lean — 604ffa570273fb3b322d4418da2248f8f35cdffd。
- 同路径：RepMain.lean — b8d451f004e10cb25a96f199e5a4e37cb36a65a7；RepAsm.lean — ec6a5c2003a6d27eb1319b9bf2ce1f274f677684；PFlagEx.lean — cc7f2d1a2b1e2e9b95e40c63c940bd4cfb0fa1d1；PFlagBasis.lean — 0b7a9668cee752b9fd8860c3cb27386d69cfc813；PFlagMove.lean — 2ca113008c310137881cc818a3c15884bae125f0；PGrHom.lean — 373de4b433d0f65e25139c48ad9db3dcb16f8294；PSSOfSum.lean — 964077c98b93d148f1db1dc7f6391701ae895bf8。
- 同路径：PackExOf.lean — 760bbf58b01d01e4fbcea2f829564ab08e5bb621；CovLink.lean — bb57772349a7d5d5b2f98f412b43729fee1693f7；PrimeLevelLocalization/SpecTopHolds.lean — 8cf10d013812af3c28862907cfbf0d62847dd302；MapInvMul.lean — 5f0b07b831bbe8bf0dea7ce8a5e7378a28614f0b；StepsMain.lean — 741722ffb47f56ad88d06182644eb441d1b096b6。
- 同路径：TwJ.lean — eb1f90d08a003d3ed0ec7f0555970113b1d071f7；TwCrys.lean — 33734b0dbd9ac9b69c98b81f31ab883a0f1fc2b5；JumpsOf.lean — 51e3a72707ce668d6fe6c6e832e381e1c9dafde7；SatCard.lean — df35fb370256c1be5aa2bcae32e97b29aeddda6e；RichOf.lean — c8cde3356ea572866f048e637a57f552ec5cfe18。
- LefschetzSigmaSums/KsHodgeOfGeo.lean — a7d61d0d4c186d70c262692c7344dacc013c7d83；CrystallineTowers/ClosedHT.lean — 0d212d2c030cd1f6df54b844539c680d65988d93；KunnethLefschetz/EtSideGoodHolds.lean — 4ea4d153ecddd3b23f891ab5faaaf6b7c8084c6b。

421：GeoOne 真实量词及 Steps/KSAll/PlanEx 入口；每个素位可选不同表示、维数；不将局部逐位存在改为全局统一存在。
422：稳定特征空间的交换条件、有限合成旗、适配基及共轭。真实 piece 定义和 hopGal 的几何交换仍待核查。
423：块三角投影乘法性、逆元、不可约层、最大稳定补空间、连续性及特征多项式不变；不从半单化直接推出局部晶体性。
424：有限上同调标量扩张及稳定 piece 矩阵化的条件式线性代数后段；RepMain 的真实 KunnethLefschetz.Core、HopSpec、PieceStab 上游未闭合。
425：Plan.pack 统一 k/T 的量词顺序、异常集、Good/Cong/Exp 运输；KSHodge 和 KSAll 的实质几何叶仍待审。
426：非零标量根缩放、rank-one period 基与严格过滤跳跃移位、-m 逆移；JOcc 是逐元素出现，不能无条件推出重数。保留真实 CharEx、twLoc、twJumps、WD 扭曲、ES/PhiStep。
427：实际 RichOf 的整数范数、极大理想逆元、赋值子环构造、嵌入延拓及 bridge 输入、HTRichEx 见证。SatCard 不推出 dd=a。
428：geoOne_of 的四类存在见证及 Pack.rep 链。明确剩余 KunnethLefschetz.core_holds、HTSpecGood/G3.jumpStep_of、KSHodge、Harris–Taylor 模型、PlanEx；Lefschetz/Siegel–Weil/VWin 和终端依赖未闭合。

第211章等秩反例保留，尚未证实终端传递依赖。未独立执行 Lean replay 或确认 XeLaTeX 编译，最终 GRH 尚未独立证明。
