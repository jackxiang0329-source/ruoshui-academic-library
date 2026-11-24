# 第五十九批固定源码审计：权重同余族、实际格层覆盖及 BK 共轭估计
基线 05d13f6c9229f0c6d1e8bfa8e71db3d76c643551，第316章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取关键定义和证明（路径相对于 src/Development）：
- AutomorphicArithmetic/Foundations/GaloisRepresentations/WeightCharacters/KaplFin.lean — d692ed5e6f2cb5ce33f1cbe6e65e7d6477970e3c；KaplOf.lean — c247870e47c05ceb7c852d80a266ff826fc38f7d；SepPoly.lean — 8032fd4ef4092960d4f39beef907eb27160cbccc；Pieces.lean — 4ba09cb948a4d11e621b8c294cb82f1351fcedc2；DeltaNearH.lean — 4733592ecfcdbb09e49472d44ebf123d89575e1b。
- 同目录 FamExOf.lean — cb979d351bb451c1203d7055c1fc267e9096f221；FamOfOf.lean — 0ffd3775ca054f4468f8eeea408346edfc691b50；FamOfA.lean — e2823c9a7e8ef1947130193bc6139a34245af88c；FamProj.lean — 4b18b6211c962408bc9e4f9fa0f7425d29e8da23；EvLemOf.lean — 08f0a59e273e930bd2f514f96841e3f299cad2c5。
- 同目录 ExpBasic.lean — e01a2d876d0a4bade2ec23fb71e6069895b9dbbf；PevExp.lean — d7fb2195e591de39bbeebe9b09f1f6c216ac706e；SqExpH.lean — 4706862b486bb96c5365664da6fa1e635600a74f；WExpH.lean — 6af9d65d9aa1d2dd1bba51bb4d9c03552664d5fc；DomOf.lean — e75ddc0fbe2d0523d84be35ccb45731962198d68；ExistsDual.lean — a07db1d9dcbb0310812c9144f54f49add0468c32。
- 同目录 FamSum.lean — a8e10e90c499063584ef6a5df9c07d694d63f08f；FamOffHolds.lean — ce8d7d92f6dbccfc5d29a0434aaa4e9328f92755；DeltaNear.lean — 4a125469bed0bd8841be05f358750e661db68d38；LadicWeightEmbeddingOverPlace.lean — 27b0e6abc40fbf2fdefe4b7899b906a1fb4f4f01。尝试 FamEx.lean、FamOf.lean 为404，真实路径为 FamExOf.lean、FamOfOf.lean，未把404计入已读。
- AbelianVarietyTheory/Proofs/InertiaEigenvalues/CoverExists.lean — f96471e338f7278e7910dea1f7f2f727e3ea9049；ClosedOfCover.lean — 75f051622de0fdbd68c7fd282ebc5073aa53c3d4；TupMemLatT.lean — 5e47d29748b27da269fae829dbca3ccc3317a137。
- 同目录 ExistsLatticeLayerCoverBasisModPowStatement.lean — 45027c7c73e7456224ab4cc3378204a4fb056b65；ExistsLatticeLayerCoverBasisModPow.lean — 9bfe485ab05c7356ad7c015eb1ca4581e7709069；ExistsEquivariantTransitionMatrixCoverStatement.lean — 3b32585ef6a8a17577bdab229116e0a045dd8599；ExistsEquivariantTransitionMatrixCover.lean — 5518af34860a900726cff41810a4e3ddfcce2865。
- TracePowEqAlongLatticeTowerCoverStatement.lean — 20a3c4525b3493e056fd2d124d4bf8b45a0；TracePowEqAlongLatticeTowerCover.lean — 6cab4bb66c43a519e35351c6596de7f76f25e62b；ThetaConjBoundedCompatibleBreuilKisinFramesStatement.lean — e298835eed6f1a45ec3a7d02d7d0d3afb87daddf；ThetaConjBoundedCompatibleBreuilKisinFrames.lean — 968ee742415f1e82f095252fdb3574b539b07657。

317–318：Kaplansky 有限中心按模归纳、紧集远区覆盖、多变量精确误差分离、Pieces 有限陪集；DeltaNear 的整多项式、行列式负幂及统一权重误差。
319–321：实际 M、n、Twist、双参数 B 公式、统一 R 与 ε/R；FamOf 有限维性与 d=max deg P+d0，EvLem 和 SumRep 谱投影、WtBd 的上下界、QR 非零参数归一、前缀差及逐坐标 2d 偏差。纸面权重同余机制已贯通，保留 NeatLev/EllC/Kap0/TwistBd、实际自守谱分解与标准单项式 dominance、无穷处模型及 EmbProj 输入。
322–323：实际 latT=B+ell^M D、半单目标迹测试分离、DVR Smith 饱和界、群代数关系传递、Carries 良定义、模幂 Onto/单位/迹列估计；递增有限族及坐标遗忘给严格等变过渡、P_n f_n≡P_(n+1) mod ell^n。真实 CoverExists 的主要代数构造已纸面重构。幂迹估计用最大范数避免层维数增长，并用 j=0 的非零秩 a 归一线性组合系数（不假定 a 为 ell 进单位）。
324：实际 HTBound 的矩阵恒等式 (UP-PU')y'=UD+yE-De'，一致界 |s|^-2 ell^-n；保留 period 非零、统一极点界、theta 评价与 cocycle 可除性、frame 极限和 de Rham/crystalline 比较。未把纯代数估计当成完整晶体闭性。

未独立执行 Lean kernel replay，未确认 XeLaTeX 编译。实际权一几何、HTRichEx、Breuil–Kisin frame 与 period 比较、严格 Siegel–Weil 局部首项、VWin 和最终公理依赖仍未闭合。第211章等秩反例保留。最终 GRH 尚未独立证明。
