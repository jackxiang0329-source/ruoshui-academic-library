# 第六十四批固定源码审计：TopBasis、临界圆盘除法与初始 IsBeta
基线 afa9f16dc5d9e89e01668bbc1dcffd32369c75c0，第356章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取的声明及关键证明片段（路径相对于 src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/）：
- IdealSpanPrimeVariableBasis.lean — 20695c7fa7433864ab000a9089f19a31a38df091；StrictIndepPowOfRegularPair.lean — e43e45ab94f0a73707e102ca07a601313c3a97f6；AinfAdicTopologicalBasisOverBreuilKisin.lean — 665edc809d2340e05b2e2e6d7de23bea1abeb486。
- NormEisensteinMulClosedDiscEqRpow.lean — d953c52faf7b6f98a195ef813a0c880056afd813；WeierstrassDivisionClosedDiscBreuilKisin.lean — 374a7fc2ec46284fe47d9ec717ccc7229a13dc35；BreuilKisinPolyEqZeroOfDiscDvd.lean — c5b41e6fe7312d14ef8d97498feafac9b7647dfe；EisensteinDvdOfDvdRestrictClosedDisc.lean — 23f51593bec6135e09103de43fd4142c03391768。
- EisensteinDivClosedDiscOfTopBasis.lean — 6f43e33685f6c538aa9dfc1f55134908fe2e6eb5；AinfDvdOfClosedDiscDvdEisensteinPow.lean — 6a55b5ae099a9d5fefbef28e17d4409fd5314153。
- ExistsTopologicalBasisCoeffDiscExtension.lean — 6c1808ee91672b9f8d1297f4c00ea8048f8545b6；ClosedDiscTopologicalBasisExpansion.lean — 6de9b7083c0feb7bda326865ab03469fb8c7bac7；ClosedDiscCoefficientsTopologicallyFree.lean — a9c64b3c6b3d0a729905b323bcc2933b39c8789c。
- ExistsCongrPowE.lean — f623f4f793141ac449b6d7d87e503a0379aeed88；ExistsBetaOfDiscCocycle.lean — bf089a3cafe4eace12a6b6ea63245fc01e2d7322；CrystallineLatticeFrobeniusRationalColumns.lean — 77abef31ae803f38d15f24cfbd2580b63f83b82e（读取末段及线性无交性调用）。

357–358：非零剩余向量空间的基（含1），regular pair 双指数归纳和 2n strict 界，Witt 坐标混合完备，(p,X)/(p,E) 拓扑等价。保留真实 tilt 模型；Frobenius 系数理想运输的反向/生成性仍待核验。
359–360：标准 Gauss 模型最大达到指标、临界半径乘法性、长除法与余项唯一性，实际 gauge 球生成元的有界提升、完备稠密延拓、大/小圆盘和 base 的除法反映。实际 gauge 与 Gauss 模型同一性的源细节仍需核对。
361：真实系数局部化、gauge 范数不增、cofinite 零族、无条件和及 c0 等距 Banach 模（非环同构），限制交换。
362–363：模 E^m 递归逼近、统一有限矩阵分母及不变提升；phi(E) 在临界圆盘可逆；A=phi(E)^(-N)H 消去 twist，beta 近似 p^k A^-1 Lambda Hs，精确反映到 S 与 Ainf。保留 seed log/带 kappa 不变 Lambda、真实 H 可逆及 cocycle 等式。
364：审计验收，定位 rational-in-columns 的线性无交性转引。真实 semistable period seed、cocycle/log 与 IsCr 入口、Hodge theta 固定、非齐次 OE 下降、period 基础比较、权一几何、HTRichEx、严格 Siegel–Weil 局部首项、VWin 与最终依赖尚未闭合。

第211章反例保留，未确认传递依赖。未执行独立 Lean kernel replay，未确认 XeLaTeX 编译，最终 GRH 尚未独立闭合。
