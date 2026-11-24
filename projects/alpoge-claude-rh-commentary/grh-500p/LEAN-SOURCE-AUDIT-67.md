# 第八十五批固定源码审计：局部二次密度、整合同与等秩修正

基线 186cd1e49c681e34232783ef9269c6729b9f41d8（第524章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。A = src/CompanionTheory/SpectralGeometry/LocalGlobalProofs/AdelicAnalysis/；W = src/Development/WeilBound/CoreStatements/AutomorphicKernels/；S = W/SiegelWeilFormula/；V = src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/。实际读取以下文件的声明或证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| A/FiniteFieldQuadraticFormPointCount.lean | c07f3be4cb94d2926afe58a772422d322d60091b | Gauss 和、card_quadric_even |
| A/LocalHaarQuadraticSubstitutionInvariant.lean | 2da353a4de456240cc499db33aed9041cf0b854e | 单位斜率、measure_quad |
| A/PrimitiveVectorQuadraticLevelMeasure.lean | 9cc6a0aeaf35f2d2cafcdee81f589eb9d9bc0d55 | 原始残余类切片 |
| A/LocalQuadraticDensityNearOne.lean | d39a703d0adf12fb6d3a8cfa985e4d9c7800a0d1 | 原始类数与密度 |
| A/LocalQuadraticDensityBoundNonzero.lean | 098a8c4bfbca2348eb24a4049df5ed4a3cb1c993 | 赋值强归纳、bound_step |
| A/ContinuousDensitiesEqOfIntegralsOnCompacts.lean | a1ad795057891fa358fb940cad6469600ce290c1 | 紧集积分唯一性 |
| A/RankOneLocalDensityAlmostAll.lean | fc8eb5529fbead870185670b848b1e2bdddb35d8 | local_mass、density_standard_lattice |
| A/HermitianUnitFormRepresentsUnit.lean | fd6f9ed6e81005f140497ee4d0dd6aa07a170574 | 单位自配对 |
| A/HermitianUnitFormDiagonalizes.lean | ed585b292712f18d2cb87581c2821cdfa103c37c | Schur 补及对角化 |
| A/HermitianFormsIntegrallyEquivalentAlmostAll.lean | fde28cafeb35e38c4b7e8aece37029044af6e948 | good_iso、整合同 |
| A/LocalGramFiberMeasuresAgreeAlmostAll.lean | 948d3caa7f0a5f5ba6e1d09e6e95bb85396cdd76 | 格子质量相等 |
| A/GramFiberMeasuresChangeOfForm.lean | 7bfb2681dc6a609d555115c0b0ce224c7fafb230 | fibre_map_isometry |
| S/SiegelDensities/SWMeasCAll.lean | daf35474a474f98d99a8163287de75277b715d37 | cfac、IsLamLim、SWMeasC |
| S/SiegelDensities/Pieces.lean | 3023a97c4f7ba990a50957298e82aac8be1b761e | MassOne、MassCAll、StepC |
| S/SiegelDensities/MassGoodEq.lean | aed224e1f40ddbbebe6d009d602ce49552d145b8 | 等秩修正质量归纳 |
| S/MassOneBase/MassOne.lean | 660fd504d2272c9563a61c36f606a9542266e738 | 一维单位目标修正 |
| S/SiegelDensities/DensEqOfPieces.lean | b4ee74380bfb7354d8d3cd2ce4051841921c144d | DensEq 调用 |
| W/WeilSiegelFormula/HeadOfSiegel.lean | ec446d25b2556c9f837e508ea452f5ba401d66ec | head_of_deg、BigCell |
| S/SiegelWeilStandard/SiegelWeilStd.lean | fa7cbd3fa829f36b8a35e68b62e1661857fed732 | CTSplit 入口 |
| S/SiegelWeilStandard/SiegelWeilStdOfCt.lean | 80df756458f29dd1bd4e6dda50fe6f470e22c067 | Poisson 输入 |
| S/SiegelWeilStandard/SiegelWeilStdPre.lean | 43cdbcee0171674f12ffb4759d139412baf9e1aa | TWeyl、KFinPoly、LDEx |
| V/WindowBoundOfLiteratureLevel.lean | 01c499108485b16d33791a9e46fbb1e2af865522 | patching 至四计数 |
| V/HVCore.lean | f4b900eb48df14f16eea03d08b7d9ef077f3d4a1 | of_four_alt、vwin_of_counts |

525：有限域加性特征正交及 Gauss 和平方，点数误差。
526：单位斜率二次替换，迭代逼近、等距满射及球测度唯一性。
527：原始向量切片及按目标赋值递降两级；非零目标与零目标严格区分。
528：紧集积分相等给连续密度逐点相等；秩一 Hermitian 的 2M 个标量坐标。
529：半局部环极大理想轨道拼合、单位自配对、补列及 Schur 消元。
530：好处整合同保持格子、Haar 正规化及 Gram 纤维运输。
531：发现 SWMeasC 另有 cfac=(1-eR/q)^{-1} 的等秩修正；MassOne 的单位目标计数及 MassGoodEq 的条件式二次误差。IsLamLim 是右侧解析参数极限，不能认作有限子集乘积极限，也不能由条件式等式推出存在性。
532：head_of_deg 的 Poisson/ND/Deg 汇合、SiegelWeilStd 的 CTSplit 链及 VWin 的 CountI/II/III/V 与 CountZ 入口。

第211章未经修正的等秩反例仍有效。本批新增具体修正分支，但尚未确认完整终端传递依赖。优先继续审 MassOneCounts/CountGood、DensExact、OneVecBinaryMass、BaseOne、IsLamLim、stepC/notRepC、DensEq 的终端调用、纤维全点唯一性及整环范数满射、head_of_deg 的 BigCell、CountI/II/III/V/Z、vwin_of_counts。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译。GRH 尚未独立证明。
