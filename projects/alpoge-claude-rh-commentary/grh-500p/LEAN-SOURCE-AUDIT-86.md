# 第一百零四批固定源码审计：多项式重数、紧稳定子与加权展开

基线 `2cfb4eb376ef9a4a832428006aac489d9f72362a`，第676章。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。H=src/Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals；U=H/UnitaryHaarProducts。以下为实际读取的源码声明或证明片段，不是机器重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| U/IUnfold.lean | 20deb3e16218dce2763358c37fd9e8bde3258d8c | mult 四运输、TauTrans、NormPow、multPoly_of、SCompact、ColBound、SinfSection、wt、weil_bound、iUnfold_of、tauTrans_holds |
| U/SCompact.lean | def618593bd86f09006c268414caca520779a82a | omCover_holds、frame 展开及紧性、Hinf、hFinite、colBound_of、SCompactC/SinfSectionC 定义 |
| U/InHHCut.lean | 7ead8c1bf99029cef1a4ce5384a206b76ecaa2f0 | MultPoly、IUnfold、iFinite_of |
| U/InHHAlg.lean | a0818d20735e89ef490514da89a899443b6e90f1 | 声明索引；SGroup、ClassFin、PhWellDef 等接口 |
| U/InHHFinal.lean | bdd9d13081c9ad1081919a4e981af96a2f8efb5e | 声明索引及后续组装入口 |
| H/WuDecay.lean | 334cf439a37c7bcbd70086a204267b822311f603 | opn、normInf、nuInf、N1、WuWeighted、WuReprod、FoldOK |

- 677 群重数四运输，不需要正规子群。
- 678 紧投影有限开陪集与连续 polar 对数半径；保留 polar decomposition。
- 679 不定酉算子范数，完全正定时 N=1 而非错误的指数比较。
- 680 Gram 行列式奇异/正定双分支；真实 coordV 方向和 tau1 截断。
- 681 条件式 MultPoly 统一常数 |A| COm/m^(4n²f)。
- 682 固定双曲框的正定补紧性与有限双陪集 ColBound；ClassFin 不由无穷位紧性推出。
- 683 权函数上半连续、可测、S 不变；保留实际截面共同量词和 WuWeighted/Weil。
- 684 分别选择近下确界 t 与截面 t'，非负主和通过真实基本域展开，给出 IUnfold 的条件式纸面证明。SCompactC/SinfSectionC 在所读文件末尾为定义，不是存在性证明；后续需追踪实际供给。

保留 LatCount、DistTri、ReductionTau、polar、SCompact、SinfSection、ClassFin、PsiUnit、WuWeighted、PhWellDef、实际 Weil 公式及完整传递依赖。KerSide、hpin、GoodOp、分歧秩、CutUp/adm2、第211章反例完整隔离仍未完成。未重读原 PDF，未独立 Lean replay、公理审计或 XeLaTeX 编译，GRH 尚未独立证明。
