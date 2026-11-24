# 第一百零一批固定源码审计：双陪集积分、复数展开与 Bessel 桥接

基线 785cbd8061a734306b594cf72252a9f82352eb5e（第652章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。P=src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula；S=src/Formalism/LocalToGlobal/SiegelLatticeTheory；F=src/Development/AbelianVarietyTheory/Proofs/FlagMeasures。以下为本批实际读取的声明或证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| P/UnfoldingIdentity/FoldUnfoldMain.lean | 33f7f86c6248cf59922aa75e5c958a1e70440401 | count_ae_one、foldUnfold_main |
| P/ComplexDoubleCosets/FoldL2ComplexOf.lean | ecf9a311ab61852be3fb3508a5c0ccc8fcb41913 | 混合积分预算及真实 Inner |
| P/ComplexDoubleCosets/ComplexDoubleCoset.lean | de22d3cc1eb23183a4152be13867ec23665c0863 | 四非负部、toReal、绝对求和 |
| P/FoldingUnfolding/FoldDCUnfoldOf.lean | ab6d0dc6c9824aeb5dce67d110fdd1529b37f90c | pointwise_of、foldDCUnfold_of |
| P/FoldingUnfolding/DoubleCosetTranslation.lean | 66c414d1ed57fa7720181f499649f2f7583ae118 | dc_core、双陪集逆向重编号 |
| P/FoldingUnfolding/TranslationIndependent.lean | baa8c791a9ff6c0907cb5066d65178682a9087ae | 横截面存在、右移不变、乘积 |
| S/FlagStabilizerTensors/KerJoinS.lean | 7cdbf400afaa3828fb518c78277ea1fd55e0948b | 真实 BesselUnfold、perU、KerSide |
| S/HaarTransversals/PoincareInHH.lean | 7bf59cba2a1bbcb1c81a5182c4155de354f9def4 | IsReps、InHH、IFinite、PuFun |
| F/IsContRepKernelIntegralCompactSupport.lean | 2b8a1388258a22058ff79e5b3c2b9a37b656454a | ext_ae_eq_on_fund |
| S/FlagStabilizerTensors/RootLatticeThresholds/EvalTOntoExt.lean | 2173a725b4a65c5eddced3fa9f691de977f3303f | ext0、hFD、测度实例 |

653：可数平移基本域的几乎处处唯一性，例外集统一处理。
654：实际 lintegralTransversalSum 底层证明，零可测与 ENNReal 非负求和。
655：三级横截面、双陪集逆元、稳定子及依赖指标单射。
656：非负双陪集积分展开，保持真实稳定子基本域输入。
657：复数四部分、十六乘积、逐轨道绝对可积及绝对求和。
658：混合预算 aJI'、绝对轨道和与共轭复积分恒等式。
659：独立纸面桥接：绝对主和 A 本身的 L2 界，任意 L2 函数的单 Poincare 展开；依赖全局可测左不变代表。
660：核对真实 BesselUnfold 接口、PuFun 的 toLp 分支及 ext 在 fund 的 a.e. 识别；未宣称已得到同名 Lean 定理。ext0 与真实 ext 的全局等式及可测性、star 代表、rr_GF 与实际基本域类型仍待核查。

下一批优先 rr_N_null、rr_N_smul、rr_rep_smul、rr_rep 的可测代表、AutInst.ext 定义与 ext0 的全局 a.e. 识别，真实 L2 star 代表及实际基本域运输。继续保留 KerSide、hpin、真实分歧秩、CutUp/adm2、第211章等秩反例完整传递隔离。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
