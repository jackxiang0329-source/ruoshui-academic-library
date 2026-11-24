# 第一百零三批固定源码审计：adelic 拓扑、有理点离散性及严格基本域

基线 0bb479052c7541ed93811bf18dd8d0978eb5ea9b（第668章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。U=src/Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts；P=src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/AdelicUnimodularity。实际读取如下声明或证明片段，非独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| U/ConcreteLevelAdelicSubset.lean | cb515ff8f9b9602e89b8225f2296457b4cef89ad | nt_int_eq_zero、nt_dual、nt_Lf_denom、gf_discrete、foldReady、Srat、严格基本域 |
| U/InHHFinal.lean | bdd9d13081c9ad1081919a4e981af96a2f8efb5e | foldReadyX_holds、sratFund_holds、InHH 实际依赖 |
| U/IUnfold.lean | 20deb3e16218dce2763358c37fd9e8bde3258d8c | IUnfold、MultPoly 的后续调用入口 |
| P/ConstructionA.lean | 7e875b867ac1d52504d3955b8742285b010e7a44 | KgSubgroup、紧稳定子 |
| P/ConstructionB.lean | 64db294054f8e0dc33da4293cc51d90651851809 | PN、half、step、compact_countable |
| P/KCountable.lean | 619fe8b7db87656743b7c630bb2b49571cc8ae94 | KCountable 与 Ksub 定义 |
| P/NatSmulMulEq.lean | 7767e88248c532ee0782c9211efe747d20826148 | isCompact_Kset 的紧空间连续像组装 |
| src/Formalism/SharpRestriction/CuspSpanNormBounds/UnimodularSchurMeasures/RrsSecondCountableAbs.lean | 7f05407f587aca151ff3332c06dda3bf44c844a5 | rrs_cover、可数拓扑基 |

669：CM 共轭模长、整范数严格小于1的隔离。
670：迹对偶基与 adelic 整性给统一分母，保留局部整数环交及张量识别。
671：真实有限生成格子与有理点离散；有限位 Kset 条件不可省。
672：同余子群；紧空间连续像的真实组装；模 N² 系数编码给可数陪集覆盖，保留底层紧性与编码输入。
673：sigma 有限、极大不交开集族与可数拓扑基，sepK 的有限位分歧零交机制。
674：环上旗标稳定子乘法及逆元，不依赖域维数，Srat 的 closure 为代数生成子群。
675：最小轨道覆盖构造严格可测基本域，不宣称其体积有限。
676：定位 foldReadyX_holds、sratFund_holds 的无额外参数源码供给；muA_isHaar' 的实际搜索声明及第84份审计中的 InHHCut 记录。第668章的拓扑条件已有源码路径，不等于独立机器验证。

下一批优先 IUnfold、MultPoly、SCompact、SinfSection、ColBound、WuDecay、紧 Cset 与有限 adele 系数编码的底层证明，以及真实 KerSide、hpin、GoodOp、分歧秩、CutUp/adm2。第211章等秩反例完整传递隔离仍未完成。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
