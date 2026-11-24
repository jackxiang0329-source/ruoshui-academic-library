# 第七十九批固定源码审计：Ax 近似、cyclotomic 估计与严格滤过

基线 b111cdad1eb382fa6db397b3f260bfddd6d17e2b（第476章）。固定 [Lean 源码镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。路径 A = src/Development/AbelianVarietyTheory/Proofs/；K = src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/KunnethLefschetz/。以下为实际读取的源码及证明片段，不是独立 Lean 内核验收。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| A/IwasawaDecomposition/AxSenTateComplexPadicFixedClosure.lean | 5d4fa550ec8a182f63e3634db2c074e52150d56b | ax_sen_tate |
| A/IwasawaDecomposition/BoundedOrbitHasNearbyFixedPointStatement.lean | 297ca2b0e291abd9d874fbad23a313531843199e | 统一 Ax 接口 |
| A/IwasawaDecomposition/BoundedOrbitHasNearbyFixedPoint.lean | 37c59f0b70bdb0893c14b1893ebb47e0737f03d5 | norm_taylor_coeff_le、ax_step、ax_lemma |
| A/IwasawaDecomposition/ExistsRootNormSubPowLe.lean | 49b6f86866d35e69976ddf48a90cc49c40077158 | 最近根估计 |
| A/IwasawaDecomposition/CLTateInvariantsFiniteExtensionMem.lean | 25809ade54f90f73016f418dbc0e91bf6d48df2a | invariants_finExt |
| A/IwasawaDecomposition/NormSubOnePowTotient.lean | fbbf6fe66fbb64a6a7afe3cf65c3c95de6e5ff46 | coeff_bound、normalised_trace_bound |
| A/IwasawaDecomposition/EqZeroOfTateTwistInvariantFiniteExtension.lean | d28656505fef7072c1dc3ae848952778d5a50d0b | Vz_repr、bound、decomp、Vz_stable、le_natDegree |
| A/InertiaEigenvalues/DeRhamComparisonIsFilteredStatement.lean | 887cae2fea2f844ffe5907654d02da47519e9f1b | 严格滤过接口 |
| A/InertiaEigenvalues/DeRhamComparisonIsFiltered.lean | 6ddf120307579e0b56c897122b871e0f0347b7cf | graded_inv、graded_invariants、graded_indep、step、filtered |
| K/EtSideGoodHolds.lean | 4ea4d153ecddd3b23f891ab5faaaf6b7c8084c6b | diagEt3_holds、etSide_sm_holds |
| K/CoreHolds.lean | a9c558d5d197a6249e277618ab45fd46c84f4087 | Core 的五项实际输入 |
| K/EtSideGood.lean | 7ed1e047001e38f0d5f3de6b40d577522f4ff753 | inputs、qDual、qDiag、etSide_sm、etFin |

477：Hasse 导数减半轨道，Legendre 公式控制首项系数。
478：损失乘积有界于16，完备化固定域；无限扩张不可去掉闭包。
479：本原根距离、互异范数及逆 Taylor 平移系数界。
480：指数余数分离给统一投影界，最小多项式下界和上界相合，稳定补空间及估计。
481：分次逆元和分次不变量；保留真实 ThetaL 与 LocTied 构造。
482：归一化及 Galois 作差，较小族归纳，排除分次消去关系。
483：项数强归纳及整数权有限归纳给严格滤过张成；普通 de Rham 张成仍是前提。
484：定位实际 etale 对偶和对角类入口，仅依赖追踪，未将几何接口标作已重证。

第474章的 Ax–Sen–Tate、cyclotomic bound 已展开纸面机制，仍使用标准范数、Galois 对应、完备性及多项式事实。第472章的严格滤过前提已还原至普通 de Rham 张成与 period datum。保留普通 de Rham 张成、ThetaL/LocTied、qDual_holds/qDiag_holds、comp/geo、ConeLocal/ConeLdlog/ConeLRestr、Rees 局部 NI、DiagEt3/HodgeKill、FixK/GeoStep、Harris–Taylor、Siegel–Weil/VWin 及终端传递依赖。第211章反例保留。未重读原 PDF，未独立 Lean kernel replay 或确认 XeLaTeX 编译。GRH 尚未独立证明。
