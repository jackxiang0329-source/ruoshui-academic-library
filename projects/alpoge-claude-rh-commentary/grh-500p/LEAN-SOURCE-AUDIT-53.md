# 第七十一批固定源码审计：代数截面、Fontaine Core、Frobenius 满射与 de Rham 比较
基线 9c71b4f3461f566c14022f3e57a2859c1659f549，第412章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取的声明及关键证明片段（相对于 src/Development/AbelianVarietyTheory/Proofs/）：
- IwasawaDecomposition/ExistsIsBdRPlusSectionOfTheta.lean — 407549c2faf10bddfda364ee045d0920e3a43ee9；BdRPlusSimpleRootsSectionUniqueEquivariant.lean — 3c9a28eec7d94b56297332daf8d73c0bbabcb42c。
- IwasawaDecomposition/RootOfUnityPrimeToTeichmullerLift.lean — 11fac2279a7acb2eb0078d5fd6ab075bc8b4afa8；ExistsMaxUnramifiedEmbeddingIntoBcris.lean — bcc51306b914747fa9750cf08fe3072e3975113b；LocalPeriodRingsDataUnramifiedLaws.lean — 4bc8a77ab071e591a88536fbff5de30590f227db；ExistsInjectiveBcrisToBdR.lean — 4b45e580cc116bffe27b783f40660d151bbf31e1。
- IwasawaDecomposition/NonemptyLocalPeriodRingsData.lean — e5a4ea3e9a74889cd2a500a731e4fcd8830501ae；ExistsCyclotomicChar.lean — 87079d18af21c3bc5337d85e7304f24903ea0caf；PeriodRingsGaloisActionLawsFrobeniusComm.lean — 6343ca791cf1f5a4029ba23065cd5089f04a9adb；BdRFiltrationLaws.lean — d0a909bc0b070a5d74a0561fef7853942c793a27；BdRGaloisInvariantsEqFinExt.lean — 2f0b187a11158e48ec37c6f15a024b972e23b811。
- IwasawaDecomposition/FrobeniusPeriodRingInjective.lean — ea6998349825eaeceab24f3cccfcec4fb8cfa5cb（仅末段）；InertiaEigenvalues/FrobSubMulSurjective.lean — f6474f27f0e862e23b50f5ec3be02b073e70a36e。
- InertiaEigenvalues/BcrisOneSubFrobeniusSurjective.lean — 443560199f03e1b810d5c40197a25f2894aea611（实际位于 InertiaEigenvalues，IwasawaDecomposition 下同名路径404，不计已读）；FoundationProofs/SurjectiveHalf.lean — 337f5ee81a090f589883569dfa867e66a21b236f。
- IwasawaDecomposition/ExistsConcretePeriodDatumPadicFiniteExtension.lean — aac361d5acbc26e42f4bf476781c6c9ceee72ae1；ExistsLocalPrimeAinf.lean — e6be19c151989ebc47bd4cc2c0d5368248df54cf。
- InertiaEigenvalues/LinearIndependentOfInvariant.lean — b8dee10aca59d049c83244f3c933e88d60c73a94；DeRhamDieudonneSpansTensorDeRhamPeriods.lean — a71363d5712d53f059f3696942f6159c388fbe9c。

413：实际 formally etale 截面以独立的有限扩张 Hensel/Newton 提升重构；唯一性与 Galois 相容；不假定整个 C_p 截面。
414：prime-to-p 兼容根、简单根唯一性、未分歧域代数生成、嵌入反像、Galois/Frobenius 相容；采用标准未分歧分类与模型。
415：作用延拓、固定域及 Core 顺序核对；实际 RingIface/CrisLoc 桥接保留。
416：独立范数路线：Witt Gauss Frobenius 公式、对数凸性与第394章右邻域非零性；不得用局部化后的半径单调性。实际 FrobeniusPeriodRingInjective 的 bounded_mod/approx_mem 上游未审完。AS-Witt 模 p 逐次提升，依赖 tilt 分式域代数闭。
417：p phi(x)=pa+tz，AS-Witt 解 phi(beta)-p^r beta=a；极点降阶及 1-phi 满射，与 FundOnto 拼合联合映射；实际 SurjectiveHalf 调用已定位，ontoAt_of_core/surjective_half_of_onto 未审定义。
418：PeriodData 字段及 LocPrime/LocAinf/LocTied 共轭运输；保留归一化赋值的具体结构类型与真实桥接。
419：不变向量最小支撑，IsDR 的 L 维数 kd 经 F 维数 skd 换算为 K 维数 sd，张成并连接严格过滤及适配基。
420：标准模型局部 period 数学链已进一步贯通；真实模型桥接、tilt 代数闭性、IsCrisDR、底层传递公理及全局权一几何、HTRichEx、Galois realization、Siegel–Weil 局部首项、VWin 仍未闭合。第211章反例保留，未确认终端依赖。未独立执行 Lean replay 或确认 XeLaTeX 编译，最终 GRH 尚未独立证明。
