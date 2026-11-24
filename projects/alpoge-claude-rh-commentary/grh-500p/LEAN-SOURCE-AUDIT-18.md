# 第三十六批源码审计

基线 a9e413ced757d2bfbe0c9263c18122947de301ce；固定原 Lean 提交 40e56bab026552e089d7afcfeff08d2defb9c005。通过固定 ref 的 contents 目录实际枚举 src/Formalism/GL3MeanSquares 及其 HookFormulaTorsion、GenusMeanAsymptotics，纠正先前仅按同名文件直接猜测路径导致404的问题。

直接回读以下文件（路径均相对于 src/Formalism/GL3MeanSquares/）：

| 文件 | blob SHA |
|---|---|
| ZeroFreeRegionGl2PrimeChoiceResults.lean | 6425db0ab2f90e8ea80b3f479062dd0c2b5ad7f7 |
| AffineFibreCountComparison.lean | 13997d847d8047ad8ca9adcfdda263af9db56335 |
| QuadraticFormLowerBound.lean | 31fd5980da83c1251c6ef91d63f418c86e56ddce |
| WeightedSumIntegralFormula.lean | d328f820cbcf2fe747435032271073db05626b52 |
| SmoothedRemainderRealIntegralFormula.lean | 9d9ece3ed20ea4480c0981c5a799d1de983701bb |
| FinalB.lean | f1192e35d05d0fedc839e38812380df4b0b700f0 |
| ConcavityEquidistribution.lean | 7c9b2fbc272ec6b3d4f9d3f1e17939df51eca9e2 |
| TraceIntegralityResults.lean | 5b51bc45a97935f3d9a65bab52d4096d44518377 |
| IntegralMultipleNormLowerBound.lean | a4d1375d6630603c82c1bb1d559ac3e27e5bde2c |
| InverseNormLeOfIntegerInner.lean | b033d91d1156cd49b2763aed69b71bc02fdd69c1 |
| OrbitPointsDistinct.lean | eb84296346055ccb49d60a3356c3f7c99164f0f7 |
| GlobalBoundRefinementResults.lean | 2a5036f7ec8311783923e797dd7b9c3146101f78 |
| HookFormulaTorsion/SecondEstimateOfHypothesis.lean | 31bef6f9c6e966714d7ad18c1b0d48604006e3bf |
| HookFormulaTorsion/SeparatedSetPackingBound.lean | 440d19272d52b69e97b68453c8d6fcb76d90db93 |
| HookFormulaTorsion/WeightedVonMangoldtSumIdentity.lean | 2c73f2f3005e8fe05017d74506cff497df52e4bd |
| HookFormulaTorsion/NormOneEstimateOfHypothesis.lean | ab93f85eab2f924281aaedf08f4c6bb38a425339 |
| HookFormulaTorsion/NumericalZeroDensityBound.lean | 0712f9e612f5b7eb61a1925078c6d30fee4b62bb |
| HookFormulaTorsion/SquareMomentArithmeticBound.lean | 95ee678355bdc573b7fca4f0a5900deb1bf13a12 |
| HookFormulaTorsion/SmoothedRemainderRealIntegralFormula.lean | 27c59fca89282255ab35dfd4de1f4368a3054c53 |
| HookFormulaTorsion/SquareMomentFromBound.lean | 75456269660bd8046a7f24794ca8de17d4662acc |
| HookFormulaTorsion/BlockOperatorNormBound.lean | 82fa190f8ff56b93cafe4ab9ffc7c3f8a75c80ef |
| HookFormulaTorsion/GlobalBoundRefinements.lean | 2ff06e5310f87f3967d224e5096112fb2c49b6e2 |

本批对上述已读取类型和相关证明片段给纸面数学重构，不称全文件逐tactic验证。139-140 使用有限维 Haar 缩放、离散子群结构、标准 Poisson 与 Tonelli；141 用极坐标和无条件级数绝对一致收敛，允许积分为无穷；142 用有限群正交、加权 Cauchy；143 明确保留分式理想非零、正定非半正定等前提；144 对实际有限核积分及实字符分类。具体 GL3 排除集合的几何映射及真实谱算子仍待定位。未重读原PDF、未完成 S2/S3 或独立编译。
