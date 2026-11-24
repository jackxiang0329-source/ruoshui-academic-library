# 第六十一批固定源码审计：BK 高度、étale 极限基、饱和格及 Frobenius section
基线 01f5b31ca8eb437952bcb12e1b784c1edb533853，第332章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取的定理声明及证明片段（路径相对于 src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/）：
- ExistsBreuilKisinFrameHeightOfJumpsLe.lean — ffe59221b714a6a2f51756143f9685881d250070；AdaptedBasisThetaGaloisFixedPoles.lean — 344b1f14126bc37c4ebaba0216e5816aaaa013ec。
- SemistableSeedOfAcrisPeriods.lean — 66e76fc194a2969d964bc91fd3c7844e1590b060（末段及声明）；ExistsBreuilKisinFrameSemistablePeriods.lean — 6bb692e2d648ccc58ef8f21c134753a2e0e6a9cc。
- ExistsEtaleBasisModPow.lean — 29cd2a20366d5d839fa72e9d0a45b9b765d37819；ExistsEtaleOEBasisOfIsogenousLattice.lean — 38758e557b6ca5c805756959710a4725d9b71ea4；ExistsEtaleBasisLimitLatticeTower.lean — efc756254ebcee787ce1a8a015c6893b45b3502d；LimitBreuilKisinBasisInvariantEtale.lean — ace08336808528fc58a6bf1796596d15f8d54c19；IntegralElementsUnitFactorization.lean — 3a655e7fc10fa4e3c3cfa2083c1926e3b4298000。
- LimitVectorsInvertibleBasisOverOE.lean — 9271f89c3671b8c5a50250fe4ba3898a200e6750；AinfClosedMembershipLimit.lean — e8cf649e6e1a06b701ae0e635adb788005dd1438；LatticeApproximationMittagLeffler.lean — 7c83664e4ad4c26122436433fdccfd82623fb3a5。
- TwistedMatrixCongruenceLiftSequence.lean — 995d711f3e4b6271e5305fb69a4ddb7fb241cc46；DescendRightInverse.lean — 0e8f5279253aab1b92973818dc9fa057cc5235ea；ExistsPowMemSpanCoeffPeriodPow.lean — 99b0ba8d15ff650e6350fa3e2993d819372defcf；IsUnitOfFrobeniusDvdEisensteinPowMul.lean — 69f1398331463989dd0268bf1d8d5cc9cc9821bb；AinfAdicTopologicalBasisOverBreuilKisin.lean — 665edc809d2340e05b2e2e6d7de23bea1abeb486。
- BreuilKisinBetaNextCoeffThetaMem.lean — 5c9ccec37d16fdaec6ab4c4f60838be6ae1ea203；BreuilKisinBetaBoundedDenominators.lean — 7964a97672f4fc9b9290cfd7bdadf0563f4aa139（上批）；BreuilKisinBetaUniqueModEPow.lean — 81ff9f2da4eecd4165fb593afcfd8ddd076dcabc（上批）。
- ExistsFrobeniusSectionAcrisBreuilKisin.lean — 63fa73c598637aba4e041b114647157052a0fcc9（本批补读 core 全部关键递推和归一极限）。

333–334：真实 WSeed 入口及初始 frame 的依赖；raise/lower 保持 T、epsilon；适配基的 A=V0 diag(x^(N+p_j-q))(Bc)^-1、A' 反向指数，保留真实 Eisenstein 整除反映和 Hodge 基及初始比较；未证明 theta(V0) 的 Galois 固定。
335–336：单层模幂核格及平坦扩张；T_n U_n 拼合、C_n 归一、OE Frobenius/逆及 FixFlat 精确传递；稳定像 V 模 p 为 X^a I；剩余 PID 子模的自由基提升，完整证明逐次 p 进生成及秩等于 d；保留单层 isogenous lattice 基、真实 ML 公共子模、limitVector 整性及 OE 模 p 结构。
337：Twisted link、近逆、TopBasis 线性系数抽取与统一 r；饱和系数理想主生成元、Frobenius 整除和最大模根矛盾，明确保留 BK.not_expand、Weierstrass 及系数运输输入。
338：beta 的逐次系数恒等式、S_b 统一分母及归一化唯一性，保留真实 theta 整除反映、cyclotomic 选择、invariant lift。猜测的 ExistsInvariantLiftModE.lean 与 PowDvdEntriesOfMulEqDiagonalPow.lean 返回404，不计入已读。
339：CrisSec.core 的双序列、差分整除、归一极限与 k=(2N+1)n0；恢复 QQ'=p^(2k) I、Q beta=alpha phi(Q)、Q,Q' 模 u 归一。保留真实 Acris 环、单位因子及比较输入。
340：闭性代数后段的依赖验收，明确初始 semistable frame、单层 etale 基、ML 公共子模、TopBasis 与真实 period 比较尚待核验。权一几何、HTRichEx、严格 Siegel–Weil 局部首项、VWin 和最终公理依赖仍未闭合。

第211章反例保留；未确认传递依赖。未执行独立 Lean kernel replay 或确认 XeLaTeX 全量编译，最终 GRH 未独立闭合。
