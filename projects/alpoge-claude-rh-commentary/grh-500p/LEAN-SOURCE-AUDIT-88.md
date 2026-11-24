# 第一百零六批固定源码审计：有限位 Levi、Cayley 过滤、幂零逼近与 Haar

基线 3f80dc4781c4e58adc4efd2de10aa157e018ef62（第692章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。S=src/Formalism/LocalToGlobal/SiegelLatticeTheory；U=S/HaarTransversals/UnitaryHaarProducts；G=S/ClosedLocalOrbits/GaugeLatticeShifts。实际读取的声明或证明片段如下，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| U/FinLevi.lean | a3bddcc84fa625f101b0efcb78743dcb759ebd3b | PWl、SA.hA_H、Hl_comp、SA.nfin、finLeviC_holds |
| U/PrincipalCongruenceMemLevel.lean | e96bdda3ee2dadb1dc63398655525e158145302d | step_exists、noCocompact_of、分母及紧覆盖 |
| U/UnipTool.lean | af757955be02fcfa564bf06326a7c4b2686b3079 | InPat、sharp、proj、cay、step_mat、cover_of_steps |
| U/UnipLatStepPf.lean | fdd2e206f969059d376a6ba99b2ed41cb5aedff1 | latStep_lvl、latStep_holds、统一常数 |
| U/UnipFinal.lean | b5699b7b1ae134f2b5c1253bd03fed89b1fae57f | noCocompactC_holds、noCofinite_holds |
| G/SlabNDensePf.lean | ebdd289bf36b5ca1f467fd7ddc63d007f143491d | nDense_of、nilradical_strong_approximation |
| G/SkewHermitianApproximation.lean | 81e608f2490fc4f0c793d2f2f4300fb0497e51a3 | cg_approx、skew 投影、level_of_close_element |
| G/AdelicHermitianHyperbolicEAnisotropicEqZero.lean | 76701d03dd8f7a2aa8dc81c06a387d8d4ba3130f | cay_inv_R |
| G/RCocompactPfApproxFinal.lean | db062fb9cd2551e2194cc23620738acc8db61e43 | ratApprox_holds 包装 |
| G/RCocompactPfSolApprox.lean | 7c22934c0363e0cb35a01a0dcc54518b9d45bd19 | condMat、核投影及整格逼近 |
| G/RCocompactPfMain.lean | 6205b2b5e71b37f22b1dcfb9b6fc43a4dbe54d93 | RO 过滤覆盖的相关调用 |
| S/CokernelGLCounts/RankPointCounts/IsMulRightInvariantOfLattice.lean | 6d7f6ee5eb8bdd83205c0e7271e1e8e7a8e42535 | lwt、积分独立性、模函数及 Haar |

693：环上的双曲框正交投影，无需域维数。
694：Levi 因子的双侧逆、保 Hermitian 形式、幂零剩余与有限位分解。
695：F^kF^l⊂F^(k+l)，sharp 与 Cayley 多项式，逐级余项进入 F^(2k)。
696：有理核投影、共同分母及 Minkowski 格子统一有界逼近；ratApprox_of_sol 只查调用和搜索声明。
697：统一整分母、逐级消去、紧集反向归纳及 NOCocompact 全局供给路径。
698：有限位模 k IntAf 逼近、反 Hermitian 投影分母预算、逆 Cayley 与 NDense 路径。
699：紧覆盖归一化权、非负 Tonelli、0<I<∞、模函数消去；给出适用于任意右移的直接证明及源代码的有界幂增长证明。
700：对接第688—692章的 FinLevi/NOCocompact/NDense 与 muN_right，保留底层类型、测度和整性输入。

下一批优先 RCocompactPfApprox 的 ratApprox_of_sol、dual_dense/dual_denominator、cg_Kg、CayCont、HermitianETransportInvariant，WuReprod/WuWeighted 的真实解析供给。仍保留 KerSide、hpin、GoodOp、真实分歧秩、CutUp/adm2、第211章反例完整传递隔离。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；本中文重构尚未独立证明 GRH。
