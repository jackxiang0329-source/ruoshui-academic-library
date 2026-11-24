# 第六十三批固定源码审计：赋值点、FixFlat、圆盘有界性与不变提升
基线 271ca2248b63579882eeab0edcf358f865ec2456，第348章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取的定义、声明及证明片段（均相对于 src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/）：
- BoundedPowersOrExistsValuationSubringDvd.lean — b1fd475507d5268d29a4d530950396f9b67fb1cf；ExistsValuationSubringAlgClosedNotIsUnit.lean — a94866f812611f03909ed8a17960bbd4cc42df5b。
- AdicCompletionValuationRingCompleteValuationDoma.lean — 6a84f857b0d3d59f4e121fa1553c9f20bc34b016；AdicCompletionPrincipalPerfect.lean — a4f1ff2ed82621f99798bcd52e3413f06162ef0e；PowDvdOfVanishingAtPerfectValuationPoints.lean — 0ea8debd935ea8f4f74d0702e2992d30c5247c8f。
- FrobeniusPowEquationDvdAllPow.lean — fe76a9ab0bde70b2fc028b30f30f2469e0b7ca38；DvdAllPowOfFrobeniusEqKilledByPerfectPoints.lean — 28a033f9d02765fae6fa61cb384a7f615addf3bd。
- TeichmullerDistinguishedSpanIsPrimeAndNotMem.lean — b0fa9408c7a61be1e16c56a38b31dca51b9d401a；ExistsInjectiveMapIntegersClToWittQuotient.lean — ef1de3cb16a3adc6f36768a3771e8e8a66f1892a；WittVectorMapBreuilKisinEvEq.lean — 4a56860d02191521c8de4f85ed5e31f081c19d72。
- ExistsGaloisEqEmbeddingsOCModPrime.lean — 625581cefff9cb381dc42fb22839d6f8ddc05780；ExistsFixFlatOfTiltMapsAgree.lean — 5d7e9788517dfc79f85e5b9c8cb11246d53d0b06；RingHomEqOfPerfectOfDvdSubAdicSeparated.lean — 3b3b7695d81a4b12ca5f6d66a7a76f4f4f66ad07。
- ExistsPhiContractionDiscStep.lean — 12ca103b0d39dbca930df62f5e8fa3957428f751；ExistsBoundedOfPhiEquationDisc.lean — 3e28b13aed93abc4b72b56e3c37106586b3cc3ea；ExistsBaseEqOfClosedDiscExtendsNormLeOne.lean — 5c9e0bc872c55ce7853928a98490bf104e7038c1；DiscBoundedFunctionIsPowerSeries.lean — c45f4d454bae281261f8c65b67e47a97d15d0fa0。
- EisensteinImagePowIdealAinfProperties.lean — 5fc36f9cd83a1101c2aa53bf27e246ac41b1f8ab；ExistsApproxRootEisensteinAwayPrime.lean — a6d846cf0298c0624ee655a8274d3d42fb07c886；PowMulSubMemOfRootsModPow.lean — 1c85b683974618a77f0facdf21024a7473777d2c；BreuilKisinApproxRootImageIndep.lean — 675ec85826a78ddbed7c7bf2af2537cf49752a44；ExistsInvLift.lean — e1982afe4758f69ef48b797d1d81a26225c7eb2e（真实 invariant lift 路径）。
- SemistablePeriodFrameIsDeRham.lean — 6f36328259c798644b40307667d516d9bb129f13（定位 ExistsBetaOfDiscCocycle 转引，未重构后者）。

349–351：赋值二择、局部支配、完成保持赋值域与 perfect 性、Frobenius 指数迭代及 1-ur 局部化分母消去。此前 all-powers 检测叶已有独立纸面代数证明，使用经典赋值支配定理；不能不经分离性直接从全部幂整除推出零。
352–353：distinguished Witt 商的正则性、闭性、normal form 和整域性；两 untilt 嵌入的代数闭包像一致、模 p 逼近、固定兼容根及 perfect 同余放大。保留真实 Fontaine theta、Eisenstein 评价、untilt 根模型及 OE/tilt 基础输入。
354：超度量无条件和、零族矩阵递推、r_n=r_0^(p^-n) 的统一半径界和 Gauss 系数重构；保留圆盘 gauge、Frobenius 延拓、Eisenstein 精确除法反映和 TopBasis 圆盘系数。
355：Eisenstein 幂理想 p 饱和及闭性、评价反映；缩根 Taylor 迭代、Bézout 近似根唯一性与 k=Me 不变提升。保留真实 prism 评价相容、Weierstrass 及 theta/filtration 模型。
356：依赖验收。仍需真实 TopBasis regular pair、OE 非齐次剩余下降、圆盘代数与 seed period 构造、rational-in-columns、初始 IsDR/IsCr、Hodge theta 固定及权一几何、HTRichEx、Siegel–Weil 严格局部首项、VWin 和终端公理依赖。

第211章等秩反例保留，未确认传递依赖。未独立执行 Lean kernel replay 或 XeLaTeX 全量编译，最终 GRH 尚未独立闭合。
