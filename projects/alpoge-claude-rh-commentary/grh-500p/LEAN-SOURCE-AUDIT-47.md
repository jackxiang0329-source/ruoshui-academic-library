# 第六十五批固定源码审计：圆盘比值、系数理想、WSeed 与 Hodge 算子
基线 2b854779b6d8c9ce63fcc8171f5899b2b6812b01，第364章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取的声明及关键证明片段（路径相对于 src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/）：
- AinfClosedDiscLinearDisjointOverPowerSeries.lean — bcaef1cbeb58608b04c56c1d37963f0cc731834c；ClosedDiscToDiscInjectiveOfAdicBasis.lean — 0aecd06bbce6be2102cef908cccddcc191cf4987；BreuilKisinAinfDiscIsDomainNormBounds.lean — 6da87840bcee415467848598c7068486c3c4ee4c。
- TopologicalBasisBasicFacts.lean — 39cf9190950adbebf6f1bb03ea10b4399a9b2eff；ExistsPowMemSpanCoeffPeriodPow.lean — 99b0ba8d15ff650e6350fa3e2993d819372defcf（本批补读 c_frob_mem）。
- CrystallineLatticeFrobeniusRationalColumns.lean — 77abef31ae803f38d15f24cfbd2580b63f83b82e。
- ExistsAcrisRingHomBounded.lean — 5816865e51296f9a4b3ad70a68168e5f475cdda5；AcrisDiscRingHomExtOfAinf.lean — e13746a523062cd820058fb1990111b90155579e；AcrisFilDvdEisensteinPowOnDisc.lean — de38de77c26c8fcc4f90bbab6a8bd918073540b1。
- SemistableSeedOfAcrisPeriods.lean — 66e76fc194a2969d964bc91fd3c7844e1590b060；CrystallineLatticeDiscPeriodDataOfAcrisPeriods.lean — 1dcb4721c0e93143c3a4f8eba5aed2bdc0b0a4fe。
- SemistablePeriodCocycleFrobeniusRelationOnDisc.lean — c592f39c2ee066225fa1daff123f491cc6c71a85；SemistablePeriodFrameCocycleFrobeniusTwistOnDisc.lean — ee8a04404910cd75ff367be7cebc908e93275a27；SemistablePeriodFrameFrobeniusIsUnitDisc.lean — ad02c4242b5a89c998c57b6763fa72cb7ff63486；SemistablePeriodFrameIsDeRham.lean — 6f36328259c798644b40307667d516d9bb129f13。
- AdaptedBasisThetaGaloisFixedPoles.lean — 344b1f14126bc37c4ebaba0216e5816aaaa013ec；HodgeTateOperatorOfGaloisRelations.lean — c60335466550ee1ae19ad634459cf8bcb3490520。

365：linDisjoint_disc 的非零系数消去，证明比值交集而非任意有限族线性无交性；圆盘整域下界依赖真实 Gauss 等价范数。
366：c_frob_mem 正向运输和 Noether 环 Krull 交；纠正第358章不必要的反向生成性义务。系数理想的余下步骤见第337章，仍保留 BK.not_expand。
367：实际 rational columns 的伴随矩阵及有限清分母，保留 seed Frobenius 关系。
368：除幂生成元范数、单位球 p 进完成、有界映射唯一性及 filtration 闭像；保留真实 period 模型和有界近似。
369：fil_nopole 的阶数 5N 对 3N，WSeed 的双侧归一及 Frobenius/Galois/log 条件运输；原始 Acris 矩阵与 log 存在性仍是输入。
370：cocycle 与 Frobenius 交换关系、H 的可逆性、初始 IsDR 前段，连接第363章。
371：适配基 theta 固定的模幂反映及 Hodge–Tate 算子共轭，保留实际适配基和近似定理。ThetaGaloisFixedOfCongr.lean 猜测路径404，未计为已读；实际调用已核对。
372：依赖验收。原始 semistable period 数据与 log、Ainf Gauss 模型、period 比较及 Hodge 基、非齐次 OE 下降，以及权一几何/HTRichEx、Siegel–Weil 局部首项、VWin、最终公理依赖仍待闭合。

第211章等秩反例保留，未确认传递依赖。未独立执行 Lean kernel replay 或 XeLaTeX 全量编译，最终 GRH 未独立证明。
