# 第八十六批固定源码审计：精确计数、解析极限与等秩整体组装

基线 a4532aa16d81974a0bded117c0acd507804712a4（第532章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。W = src/Development/WeilBound/CoreStatements/AutomorphicKernels/；S = W/SiegelWeilFormula/；L = W/UnitarySchrodingerModel/UnitarySchrodingerLemmas/LowRankSiegelDensities/；B = src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/；A = src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/；V = src/Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/。实际读取以下文件的声明或关键证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| L/SharpCount.lean | 6a8813acfc5c93c3f0310a3f154802fd542224ea | gauss_const、sharp |
| L/OneVecBinaryMassOf.lean | 9ac48e6c905344943c8ff0e1cc96e6c4008fdfd5 | dens_unit、lattice_unit |
| L/SiegelDensitiesLowAOf.lean | fb980735b91e5c905b07ea8fef96589e5a41f63f | one_vec_bound、mass_good_lt、swMeas_lt |
| S/MassOneCounts/CountGood.lean | 3fb3b0b37ebbe374de08c4448079df41c528ffe5 | 残余商、form_res、计数 |
| S/MassOneCounts/SolCountOneOne.lean | 07d8d5ec48414edfa82215be19172ae73aeb38fd | card_bridge、单条目识别 |
| S/MassOneCounts/DensExact.lean | b8cdb438cbfb7300cceb4fab17ac0e112bceaedb | 单位目标精确密度 |
| B/SiegelWeilRankOneBaseCase.lean | 0751ff001ba8ede28ac316928a2e8251c92e58a0 | lamLim_nonneg、baseOne_of_parts |
| src/Development/WeilBound/RepresentationTheoryGL/SiegelWeilProof/BaseOneSide/PsiSide.lean | 32bb11b2e94f9caec6a50da10fdc8c42b45d80f0 | Prop1、Simil、Hasse、Cnt |
| B/CountingFormulaOfComponents.lean | b203937f218bcd8e7bad7571378e0e85877cfa01 | lam_tendsto、limit_cancel、cnt_of |
| A/EulerProductMeasureZero.lean | dfeb51f493fc0869cb3d0a978931e93b8b05e136 | 正尾积、可数覆盖、零测度 |
| S/SiegelDensities/NotRep.lean | 108f0d1af5426519b1d1b019232a29fc1a805863 | halfLam、不表示分支 |
| S/SiegelDensities/SmulIndicatorMass.lean | d1764995198d6dba983566838d7bd3421a4f9548 | stepC_of、修正块积分 |
| S/SiegelDensities/Bridge.lean | dbe18cbaa96491108fba50250a9a8674ce6eca4f | densEq_of_C |
| V/JointWinOfCounts.lean | 2f86e49421d870aa158af11ad1388da80b5d70d1 | pointHV、ThmHV、JointWin、VWin |
| V/SumOut.lean | 781726edc101d9f7bfae6b49bf68a1d1f1f67ee5 | 有限性及逐层界 |
| V/PointArith.lean | 494089e0cce2cf2e342ae05b6e2a69d52413f7aa | 固定坏素数集拼合 |

第536章另沿用第67份审计固定的 SWMeasCAll.lean（daf35474a474f98d99a8163287de75277b715d37）；Dedekind zeta 简单极点/正留数为独立经典定理输入，不算本轮 Lean 源码核查，也未声称已在上游形式化链内定位。

533：偶维 Gauss 和对非零尺度不变，非零目标误差精确为 q^(M-1)，零目标另列。
534：单位目标无需排除零残余向量之外的非原始部分；二元边缘秩密度二次误差，区分局部可和与整体 anisotropic 条件。
535：分裂/惯性范数计数和 card_bridge 双射；整数模型与五项 unramified 条件保留。
536：经典 zeta 比值及有限分歧修正给正有限右极限，不是无条件 s=1 乘积极限。
537：零测度与正尾积、可数覆盖、不表示支路；fibre_zero_of_one 保留。
538：BaseOne 的全目标同常数及 Cnt 的条件式极限消去；指数2依赖实际 HEx/Tate。
539：等秩块修正、Haar 比例抵消、DensEq；局部公式及 theta 整体分解仍为输入。
540：VWin 的逐层计数拼合与有限坏素数指数放大；底层 CountI/II/III/V/Z 未闭合。

第211章反例仍有效。下一批优先核查 CountI/II/III/V/Z、CountVs、ThmHV、ThmBab、vwin_of_joint，及 BaseOne 的 Tate/PsiSide/Ratio/LSide/ThetaId、fibre_zero_of_one、实际局部整数模型、theta 块分解、DensEq 的终端传递调用。尚未完成 SchwartzBruhatConvergence 的完整常量隔离、独立 Lean kernel replay、公理审计或 XeLaTeX 编译；未重读原 PDF，GRH 尚未独立证明。
