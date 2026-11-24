# 第六十批固定源码审计：BK period、整性、Link 及 de Rham/crystalline 比较
基线 b2a862a6eff4dfc5dc4a85ba4696d8a398a055b3，第324章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取的定义、定理及证明片段（路径均相对于 src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/）：
- BreuilKisinPeriodIsUnitWittTiltAndNeZero.lean — 6d8ce8f4e831186b5f73bbb03baadbfd9e9de04b；ThetaAinfPeriodPowNeZero.lean — c161d26395307097054793e1c706f6e808b6aef2。
- FrobRowIntegral.lean — 0b4fec77b8c3138e19218d3d43f91cacba63d594；FrobeniusIntegralityWittTiltAinf.lean — 2628fc1e239ed70e2b2d54b36605d9c94de3cb39；BreuilKisinPreframeBoundedPoles.lean — df5de96e3c03ba3c37cd081cdf1473f1a79be5ad。
- AinfPrincipalIdealSaturatedClosed.lean — db4ca656be09b94e4048cb98b6c503c6a2adf7e8；ExistsBreuilKisinLatticeFrameOfLinkedPreframe.lean — 8fb001feaa89f115b2726ecf3d7f482fc681748b；BreuilKisinLatticeFrameCocyclesLinked.lean — 754745886217258e949f531f0ce1f2a0c8168f4b；BreuilKisinFrameIsCrOfLinkedTower.lean — 044fef01c547594b806bade652d28bdd9063db27。
- ExistsBreuilKisinBasisLimitLattice.lean — 7692409a29558c5e81697aae47d98c3af7da83c3；MittagLefflerImageBreuilKisinModPow.lean — e74d826311d3212d3d7b7ef6f6b26b37e976d827；BreuilKisinQuotientEisensteinCompactness.lean — ce379b6bdafc9e334ad03c806c16f2b2f14be0ba；SaturatedAinfLatticeFreeOverBreuilKisin.lean — 820cebcb949727163dd7945f9092dc2c2f2ba962；AinfClosedMembershipLimit.lean — e8cf649e6e1a06b701ae0e635adb788005dd1438。
- IsDROfLinks.lean — da5751f90de017d2a66e048390a3ae04980c6409；BreuilKisinBetaBoundedDenominators.lean — 7964a97672f4fc9b9290cfd7bdadf0563f4aa139；BreuilKisinBetaUniqueModEPow.lean — 81ff9f2da4eecd4165fb593afcfd8ddd076dcabc；ExistsBetaLimitBdRPlusDeRhamFrame.lean — be8634a5e2a41ef3e7caa02f7c353a7b57754d4d。
- ExistsInvariantBasisDeRhamBreuilKisin.lean — e36aace631e057897756502a41e37f87ac1dbdd1；IsDeRhamOfInvertiblePeriodMatrix.lean — f2601c6878358cc49ad78eed43f67ebbbe9232c8；IsDeRhamOfBreuilKisinFrameIsDeRham.lean — ac779df17593c2982e6c229677bda1f42a3cc1c0。
- PrimePowDvdTiltUniformizerPowAcrisEventually.lean — f47c6d99ba62687512672cc4f8a57e7ceeff5411；AcrisFrobeniusMatrixEqZeroOfDvd.lean — daad313ca7f400849587f5933805d73d14b5d674；FrobeniusEquationOfTwistedCocycleDefect.lean — a4e3bfafc682b64fadef30ceada7481d4cdf2d3e。
- ExistsFrobeniusSectionAcrisBreuilKisin.lean — 63fa73c598637aba4e041b114647157052a0fcc9（末段与 core 调用，未完整审其 core）；ExistsInvariantUnitMatrixBcrisFrame.lean — 1fa74aac8df32b03fe46322948019ff30352fa7f；IsCrysOfCrystallineBreuilKisinFrame.lean — 801fd573518ff667579bbdc7445ead888c77ba5a。
- ExistsBreuilKisinFrameSemistableBoundedJumps.lean — 2c3fae97c61580219efbce22d3a2b3e56288732c；ExistsDeRhamFrameLimitLatticeBreuilKisinTower.lean — 06af51fbafc13bb4efecb542bfa2ccb7fa9e782b。

325–326：区分 tau 在 W 中为单位、theta(tau) 非零与 E 的 theta 值为零。基于标准 perfect tilt/Witt 环与兼容单位根输入，恢复 period 非零性。Frobenius 整性用模 p 最大赋值矛盾及逐级提升；已有 height N 的 Pre 给 tau^N T、tau^N T^-1 的整提升及 YY'=tau^(2N)I。未从 Hodge 界直接构造 Pre。
327–328：Witt 坐标的 p 饱和闭性、主理想饱和、模幂近逆；Link 的目标 cocycle 整性、精确 p^n 可除性与 IsCr 下降。保留真实 Link 存在及 ev_X_dvd_gal 输入。
329：递减像经统一 X^c 公共子模约化到有限商，稳定像兼容提升；Eisenstein 有限商的紧性与代表修正。未闭合真实 etale 基、极限饱和格自由基及统一 r 的构造。
330：IsDROfLinks 的 beta 分母与 invariant lift 条件下的有限商下降；beta_unique 条件下的 BdR+ 极限、可逆不变 period 矩阵及固定空间维数。真实 beta 叶、period 比较仍为输入。
331：Acris 中 u^(ep) 被 p 整除，Frobenius 指数增长消灭 cocycle defect；以 Frobenius section 与 period 单位性为输入，给 Bcris 可逆不变基的比较机制。未证明实际 section 构造。
332：实际闭性入口与未闭合义务登记。统一 height、semistable seed、极限自由基、beta 叶、Frobenius section 与真实比较仍待审计；权一几何、HTRichEx、严格 Siegel–Weil 局部首项、VWin 仍待闭合。

第211章等秩反例保留，未确定最终传递依赖。未执行独立 Lean kernel replay，未确认 XeLaTeX 编译，最终 GRH 未独立闭合。
