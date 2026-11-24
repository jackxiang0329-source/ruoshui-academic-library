# 第一百零五批固定源码审计：乘数增长、紧覆盖、截面与加权展开

基线 47bb09292b3990e626f5bb302db0a2bf4de17600 已存在第677—684章。本轮经回读发现并发批次，保留原第104批及第86份审计；新增证明顺延至685—692。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。S=src/Formalism/LocalToGlobal/SiegelLatticeTheory。以下为实际读取的声明与证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| S/HaarTransversals/UnitaryHaarProducts/IUnfold.lean | 20deb3e16218dce2763358c37fd9e8bde3258d8c | NormPow、TauTrans、MultPoly、wt、Weil、IUnfold |
| S/HaarTransversals/UnitaryHaarProducts/SCompact.lean | def618593bd86f09006c268414caca520779a82a | colBound_of |
| S/HaarTransversals/UnitaryHaarProducts/RightInvOfLattice.lean | 6bb9018fc9eea5ed616f7f62e502e6dfef0831b7 | sCompact_of、sinfSection_of、muN_right、iUnfoldAll_of |
| S/HaarTransversals/ExplicitFormulaBoundHolds.lean | 194a7abc2174c0593eeffb5bdbc24d6222706a09 | multBound_of_latCount、muA_isHaar |
| S/ClosedVolumeStatements/WuDefiniteHolds.lean | dc12d0dd4df0153eb625e2b12a9be8f0d7ff609c | ColBound_holds、MultPoly_holds |

WuDecay.lean 的 WuWeighted、UnipStmt.lean 的 NOCocompact 及 SCompact.lean 的 omCover_holds 仅核对搜索声明；未读取的完整证明不计入。

685：酉不定范数≥1，全正定分支范数=1；Gram 与 tau1 传递，保留 ReductionTau。
686：有限命中集合单射、LatCount 到乘数及统一多项式增长，k=4n²f、N1=4n²√(2q)，紧集最小 tau1>0。
687：有限双陪集代表上的算子范数有限和给 ColBound。
688：FinLevi、NOCocompact、NDenseAt 条件下显式紧覆盖及有理元乘积。
689：最小轨道层构造可测截面 a，紧 KN 控制纤维，依赖格子推出右 Haar 不变的底层定理。
690：无穷位范数下确界的上半连续性，Wu 权重不变性，真实 Weil 公式与 BQ 上界。
691：近似最小范数的 t 与截面选择 t' 分开；构造非负可测支配函数 Ψ 及 Srat 周期和。
692：非负 Tonelli 和乘积测度得 I≤K0 μf(Cf) BQ<∞。真实 iUnfoldAll_of 仍需 FinLeviC、NOCocompactC、NDense。WuReprod/WuWeighted 的底层解析供给未闭合。

下一批优先 FinLevi、NOCocompact、NDense、haar_map_mul_right_of_lattice、WuDecay 的复现与加权衰减来源、LatCount/ReductionTau、KerSide。紧 Cset 底层、hpin、GoodOp、真实分歧秩、CutUp/adm2、第211章等秩反例完整传递隔离仍保留。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
