# 第八十四批固定源码审计：稳定秩、Euler 密度、theta 收敛

基线 cc831327d94007d375b67e62081763d5ac9927d6（第516章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。S = src/CompanionTheory/SpectralGeometry/；A = S/LocalGlobalProofs/AdelicAnalysis/；D = src/Development/；F = src/Formalism/。实际读取以下声明或关键证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| A/Imports.lean | 53a6df00f14ec601e72020ca8b15fe16a4e4fe69 | SW.siegelWeilUnitaryConvergent |
| A/SiegelDensitiesOfHermitianFormStatement.lean | 9e7a33f8f0e60b1b715e83c7d43c6a4f86953a41 | TopDens 入口 |
| A/SiegelDensitiesOfHermitianForm.lean | 3e783017b2047444510fff065cefb53999ebb9bd | 2n<M、rescale_tprod、测度密度 |
| S/CountingDefinitions/AdelicEulerProducts/IsEulerProd.lean | 6341eea11489ecd82bda087171023fad7d68415e | IsEulerProd、SWMeas |
| F/UnipotentAdelicQuotients/SiegelWeilUnitaryConvergent.lean | 53812df9bed2dc18c411c67e3c189ea22736938a | FinVol、SiegelDensities 的严格秩界 |
| F/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/LocalInductionFinitePlace.lean | 9bb43181f62f46bd7c7192499e2a616e1a33103d | SchwartzBruhatConvergence 的 n≤M |
| A/SiegelWeilMeasureOfRankSmallOrZeroStatement.lean | e8ece4a88f63abeb39f7f2fced4b8e7fec8147d2 | 稳定秩接口 |
| A/SiegelWeilMeasureOfRankSmallOrZero.lean | 4b5e663734a58c78096a86f89588bb73e27049a4 | swMeas_all |
| A/LocalDensitiesBoundedAlmostAll.lean | 282d69def9b6debba97acffe9ff279b2f42aead4 | exists_aniso、arith、key |
| A/EulerProductLocalDensitiesConverges.lean | 15cc1efcf29baaea022dd11616a0a5aaa0d86813 | mass_fibre_summable |
| A/SummableOneDivAbsNormSq.lean | ed4adde944b3450395e0bfa93b4f0c908973bdbd | 范数平方倒数可和 |
| A/SiegelWeilMeasureAddRankOneBlock.lean | 483cddaedca466daa256e387fee0a85536a03d59 | blockOne_step、有限坏处及乘积拆分 |
| A/EulerProductLocallyFinite.lean | 52b35945abdff66080a4659257a39997a10779ea | euler_int、finprod_eq_indicator |
| D/AbelianVarietyTheory/Proofs/DivisorProofs/LintegralSiegelTorusConeModulusLtTopStatement.lean | 968b806eb228b02e712ca9ab374cc69f80037de0 | 锥积分接口 |
| D/AbelianVarietyTheory/Proofs/DivisorProofs/LintegralSiegelTorusConeModulusLtTop.lean | 0d3d9ac631687b1590ac72e76fb27d05fad4b603 | Witt 秩界与零秩 |
| D/AbelianVarietyTheory/Proofs/TwistedOperators/LintegralSiegelConeInvModulusLtTopWeil.lean | 529895aa0979141cb2220e25b2978fa076eb7903 | 前缀指数归纳及模函数 |
| D/AbelianVarietyTheory/Proofs/DivisorProofs/WeilThetaConvergenceOfSiegelSet.lean | bc63d5894c23289893499c64e9c9915eec791c07 | theta 绝对积分估计 |
| D/AutomorphicArithmetic/ThetaCorrespondence/FockModels/FockAnisoFree.lean | 3bd0e416bb59fe28d983c6bfe9a16a87008a6e80 | Sw47.weilUnitary |
| D/WeilBound/CoreStatements/TemperedRepresentationTheory/SiegelFormulaSchwartz/SiegelFormulaThetaOfSchwartz.lean | 94e2d947b71b47c87e0f4e0473f718b077f9b0b9 | 严格秩界、余类和与标准公式 |
| D/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/WeilSiegelFormula.lean | 0d765b1a8e7c936992a6639c08f73ef34efbb77c | head_of_deg |
| D/WeilBound/RepresentationTheoryGL/SiegelWeil/ArchimedeanSiegelWeil/PlaceIntegrals/SiegelDeg.lean | c484fde797d2e44ee01245613d83922264d768fa | 奇异目标与表示分支 |
| D/WeilBound/ThetaLifts/Reductions/FiniteClosure/TheoremKOfMod.lean | 61ff0c7c5ee7e5df0681112d6727ab143c3b6996 | theoremK_head2、Tr.closeSph |
| D/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TopMainZj.lean | 23b7a05606074da30e6f8eb3b3821e877a968d3e | 四组 VWin 输入 |

517：区分同名 SiegelWeil 命题和秩范围，等秩反例不能直接代入严格范围。
518：Hermitian 正交分裂、秩差保持及表示/不表示分支。
519：二次误差递推 C(n+1)=3C(n)+2；真实局部计数及比较仍是输入。
520：素理想范数平方倒数可和、零因子单列、有限处重标度。
521：矩形测度唯一性、有限 Fubini、尾积拆分；实际全局测度分解仍待审。
522：Siegel 锥前缀指数判据与边界，零维单列。
523：theta 绝对积分、余类重索引、标准公式和奇异目标分支。
524：三支终端调用与 VWin 四组输入，尚未完成完整传递依赖核验。

第211章等秩反例仍保留。此次确认 SW 密度直接证明的稳定秩边界及独立的好处误差递推，但不宣称完整终端依赖已绕开该声明。仍需审 rank_one_local_density、局部纤维测度比较、rank-one thetaMeas、head_of_deg、rank_coefficient、siegelWeilStd、Tr.closeSph、v_window_of_literal_automorphy_n、RowSrc、BaseChangeN、Harris–Taylor、FixK/GeoStep 及其余前批依赖。未重读原 PDF，未独立 Lean kernel replay、公理审计或确认 XeLaTeX 编译。GRH 尚未独立证明。
