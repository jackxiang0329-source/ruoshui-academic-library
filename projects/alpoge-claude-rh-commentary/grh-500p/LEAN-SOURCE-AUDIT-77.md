# 第九十五批固定源码审计：分歧秩、矩阵压缩、HN 截断及局部赋值

基线 720da5533d2159c4c5d6087d4cc42f056cef5d7e（第604章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。实际读取以下声明和证明片段；非独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean | cbccb968fd96afe14797b8890f4e5dc63bd11d26 | ramShareF、MatK、MatS、MatRealF、FrameRealF、Parseval |
| src/Formalism/SharpRestriction/GlobalSchurBounds/LinkPk.lean | 08b8ac2f5a183e2547b8c4adf5865a82f026f5ca | ramRankF_of 真实秩接口 |
| src/Formalism/SizeWindowBrackets/ChainSlopeWindows/TraceConjTransposeMulSelf.lean | d760f54c4fa755a635394a69821f02c4deff01e6 | 压缩迹下界、F1/F2、num_main、num_ram |
| src/Formalism/SizeWindowBrackets/ChainSlopeWindows/JointDModelAppliesUnitLattice.lean | e72610dfa0b530ad4c9f39c207490d934d84e2e1 | word_count_bound_holds、RamLin、joint_a_ramified_holds |
| src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean | a8f8c3bf7560fbab8302f3127fcaf0f5d9eacff8 | theoremFSharp_of、HN 截断与层蛋糕 |
| src/Formalism/LocalToGlobal/GroupLattices/JointServices/ShiftIdealSgFl.lean | 549695d761165ada4c9bac2ad87a8869fcf88d10 | shiftIdeal_sgFl、nu_map_eq、nu_into |
| src/Formalism/LocalToGlobal/GroupLattices/ServJointF.lean | 8528595b43c92b8a7d3a8a1409a3e3f0849a2b88 | perToVal2F、val2AllAtRF |

605：RamRank 的实际调用、Bernoulli 秩亏损、2f/b 与指数衰减；零维分支单列。
606：正交基矩阵化、保范共轭与 MatK 的正性；BlockReal_at、BesselId 仍为实质输入。
607：MatS 行数与秩识别、共同 E²、2E² 的选择、11/18 衰减预算。
608：双边等距压缩、对角 HS 误差、Cauchy–Schwarz 迹损失。
609：num_main 与 num_ram 的显式多项式不等式、迹平方比常数 5sg+3√de。
610：词数下界、RamLin 的重编号、e=2e0 的范围；joint_a_ramified_holds 取普通版第一投影，不是 sharp 第二投影。
611：HN 截断的低尾比例、秩控制和层蛋糕积分；保留 FrameLA1、thmF_place、HN 截断和高度传递。
612：非零分式理想消去、真实格子等式及非 Archimedean 赋值下界的模延伸；保留 adm2、CutUp、NprimeDef、真实兼容性。

下一批优先 frame_linear_algebra_first、thmF_place、frameB_hnStep、frameB_count_lt、slope_inequality_mean、blockReal_at_of、unfolding_constant_pos_of_diagonal、product_first_zeroth_parts 的秩公式、CutUp/adm2、linkDIV_L2R_face 与 wordFacts_of_face。第211章等秩反例完整传递依赖隔离未完成。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
