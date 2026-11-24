# 第五十一批固定源码审计
基线 3651928d284ffc5fdbd94ad51848857aeeb59438，第252章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取（路径均相对于 src/Development）：
- AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExtensionUnramifiedAtOnePlaceStatement.lean — 89fda4c28942de6354670bef01af5cfffacf95b2；ExtensionUnramifiedAtOnePlace.lean — 50dbc10957fa356fdd9daeed32c702eafab786af。
- 同目录 KummerCharacterFactorsAbsoluteGaloisAbelianizatiStatement.lean — 026c0d0e930f614a4cd5de47afb3863d105b8845。
- AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsIneOfUnit.lean — 67a56d63a217e1fd918b3a09859b38fc30019c2c；ExistsFrobFixOfEisensteinStatement.lean — 2635a8c33b41f40f8b2f40118e24205764f124cb；FrobeniusRatioPiCongrTameUnitStatement.lean — 8ba148e1f5f62ef7268b414a03075275d01ea2ef。
- AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SglobDzMatchCut.lean — e53b21beec8f56236330747dc81de0711fc42647；MNarrow.lean — ceb555f0e730c4cd2b602a468543a098beb5c3f0。
- AutomorphicArithmetic/Foundations/UnitarySphericalFixing/SatakeParameters/Narrow.lean — 71a4be6b6cb9d9cd4b7e21c7a629fe0430af5e99；DzGoodVec.lean — 134e0d2b34c52254cd28e569678d0fbe7c23e618。
- AutomorphicArithmetic/Foundations/LocalLanglands/IsRecTOfIsRec.lean — baddfb181bfefea1533526863033f99b63bb4d17；LocalCentralUnits/RecTExists.lean — 268786576f96cb5a2cea5fab2da4cf4f291c1116。
- AbelianVarietyTheory/Definitions/NonGaloisDescent/RecTExists.lean — b578601dc02600072c535ff22501a7295f35954b。
- AbelianVarietyTheory/Proofs/InertiaEigenvalues/DepthZeroSupercuspidalCuspidalModule.lean — dfd2107bcff50bd13b49731c9b11386778c85ae6；MapPrimeToPartFbar.lean — 8b0e486ad5b2da86b1d2acb190b0c0f50f3e65cc。
- DiscreteGroups/GlobalIrreducibility/IneEqOfHasGreenLe.lean — 83ba420738fba5fa02a5a223808903349ea5b6be；SerLocOfTiesLe.lean — 8c3b9775f8cebe63e141a476ab01b93b6b9a63d7。
- AbelianVarietyTheory/Proofs/FoundationProofs/MemChainVecsDet.lean — 9fe27f1fac04d1026c2718670352a42f71f1ae88。
- AbelianVarietyTheory/Proofs/SatakeParameters/CharpolyReductionGoodPrime.lean — 9c5253ad1c8e2792d075e836526ec322cc19a8a1。

253–255：全局 cyclotomic 非分歧实现（包括 g=2,3）、Kummer 交换化、相容 tame 生成元、几何 Frobenius Artin 方向及 tame 单位公式；采用标准 Hensel、tame inertia 结构、局部/全局类域论及范数相容性。
256：New.typeS 从 IsRecT 投影 LawsT.type，NarrowBigAlt 不是独立的 TypeLaw 证明；Old.typeS 使用 Sw.elim，未核验最终依赖图。真实 recTExists 依赖 artEx/cuspEx/exists_isLExt/extDim/extTw/extDual/extInj/extDepth/typeIff，关键惯性公式实际由 hr.type 提供。已恢复 MDzInertia 的 Artin-Kummer 拼合，未独立验证 cuspEx 的构造。
257–258：经典深度零超尖点分类输入，Cartan 双陪集固定向量计算，Iwasawa 下抛物诱导固定空间、紧群平均正合及标签乘积，恢复 LabParamLe 核心。
259：真实 Good 行需通过 dualLab、SeriesConj、ConjIn 而非直接套用原标签；证明 Good 对偶不变性及条件式传递。全局谱存在、OPinAlt、实际半线性输运、RowSide 仍保留。
260：有限阶根约化杀去 l 主分量，素于 l 单位根约化单射，charpoly_tameGen 在实际 IotaRed/RbarTie/RowRepAtG 下成立；两类型 BB 不交接剩余不可约性。MemMaximalIdealIff 的 admissible_at_of_irreducible_tame 仅搜索定位，未审其完整证明。
未执行 Lean kernel replay，未确认 XeLaTeX 编译。最终 GRH 尚未独立闭合。下一层优先 cuspEx/TypeAt 的真实存在性、RowRepAtG 及 Theta/Galois 几何、VWin，而非重复已推导的抽象标签公式。
