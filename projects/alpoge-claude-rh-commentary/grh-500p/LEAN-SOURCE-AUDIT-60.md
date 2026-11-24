# 第七十八批固定源码审计：局部迹、滤过符号、Tate 消失及共轭

基线 667bad4656c5528a05bf7893edd294684e0daa4f（第468章）。固定 [源码镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。路径 B = src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/；A = src/Development/AbelianVarietyTheory/Proofs/。以下为实际读取的声明及关键证明片段；不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| B/ExistsGoodPoly.lean | 39af05196c586330ac71a14e487fafc0852809ab | deriv_aeval、exists_good_poly、core、有限估值下降 |
| B/FaithfulIntegralClosure.lean | 675a4b7d6ee5095f769b5fd7a6456058f2c74f5b | trace_radical、exists_den、valuation_bounds、trace_jac_dvr |
| B/ExistsPderivNotDvd.lean | c28c0b6107ea83ad794d6e188daf646bb6d3b7d5 | at_prime_abs、偏导非整除、分式域有限性 |
| A/InertiaEigenvalues/DeRhamExistsHodgeTateEigenbasis.lean | d188e48905509ac9499c92a287f71f45de4bffeb | exists_dR_frame、htc_basis |
| A/InertiaEigenvalues/HodgeTateSymbolMatrixIsUnitDetStatement.lean | 4fa0ecfa939c5ba9183082d2c76240e64d6c6832 | 符号矩阵行列式接口 |
| A/InertiaEigenvalues/HodgeTateSymbolMatrixIsUnitDet.lean | 533d8eb6bf76b9ff29cd7c095fbfa396f5d27af1 | colHT_isUnit_det |
| A/InertiaEigenvalues/HodgeTateSymbolMatrixEquivariantStatement.lean | 1fb399698434bb4b5dc8832a247d93b3e39a07a7 | 等变性接口 |
| A/InertiaEigenvalues/HodgeTateSymbolMatrixEquivariant.lean | 5975f9f6b2094deaa537f43e58df9cca86510278 | colHT_equivariant |
| A/InertiaEigenvalues/ExistsAdaptedOfSurjective.lean | 52afec352ce140c7fca56b6baad2c8f4ce83b61e | exists_adapted 入口、filSpans 与 period 输入 |
| A/InertiaEigenvalues/TateNoTwistedInvariantsComplexPadic.lean | 48749424daa6a39a1c9ebae7f55801c8fb7946cd | zeta_pow/prim、exists_gamma、estimate、full、twist_fin、tate_chiQ |
| A/IwasawaDecomposition/LocalIndepBridge.lean | ff48b8f2c49031d3b2654a02a205535e1aa94206 | exists_conj、conjdR、mem_FildR_conj、multV_conj |

469：最小次数首一多项式及导数非消失、估值改进；所有正整数在底环可逆是关键。
470：有限模统一分母及有限估值下降；不预设导数保持整闭包。
471：根理想迹整除、行变换、所有高度一估值及局部迹无极点；保留标准整闭包有限性、DVR、估值交定理。
472：严格滤过生成与独立性推出符号矩阵可逆，反例排除只用普通基。
473：t^{-k_i} 的负权及 Galois 等变公式；系数域固定和 theta 相容性不能删除。
474：cyclotomic 塔及全群 Tate 估计，第二次近似误差依赖已选非平凡特征值，保留 Ax–Sen–Tate 与塔的统一估计。
475：有限指数子群通过陪集乘积下降，不要求子群正规。
476：实际共轭张量同构、嵌入相容及逐权滤过维数保持，因而跳跃重数保持。

未重读原 PDF、未独立执行 Lean kernel replay 或确认 XeLaTeX 编译。第211章反例保留，未证实终端传递依赖。仍需审计 de Rham filtered comparison、Ax–Sen–Tate、cyclotomic bound、ConeLocal/ConeLdlog/ConeLRestr、Rees 局部 NI、EtSide.dual/comp、DiagEt3/HodgeKill、FixK/GeoStep、Harris–Taylor、Siegel–Weil/VWin。GRH 尚未独立证明。
