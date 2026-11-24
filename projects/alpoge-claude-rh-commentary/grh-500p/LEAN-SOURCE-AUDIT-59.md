# 第七十七批固定源码审计：任意滤过起点、双复形、留数及跳跃权

基线 1a407e28de25c5d413606bb87e8fbd6d1a6296ed（第460章）。固定 [源码镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。路径缩写 P = src/Development/WeilBound/CoreStatements/PadicHodgeComparison/；E = P/EtaleCohomologyComparison/；B = src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/。实际读取声明及关键证明片段，不代表所有传递依赖已独立核验。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| E/HodgeTateResidues/CmpPutrNe.lean | 20cc5787e5db1a5f2fdbe0bf4a0e9073a4632731 | putr/cmpS、inj/surj、系数比较 |
| E/CechPairings/TerminalRes.lean | 21a1315df721e967201bb83dc9f2c3af072ec0b6 | row_res、col_upTo、P.rel |
| E/CechPairings/DcColSurj.lean | 738a96bb9105dbea131e5d22bbaff75d29338b06 | stair、dc_col、dc_row |
| E/CechPairings/DoubleComplexMapMemTotal.lean | c87586c73e7164a2d8d336dc8aa9302f6465bdef | surj_step/stage/main、inj_step/stage/main |
| E/PerfectoidPullbacks/ConeSectionRestriction/ResR.lean | a9e102342db0c484a5e306e74d09236c03fa6d92 | res_R |
| E/PerfectoidPullbacks/ConeSectionRestriction/ResidResPf.lean | cb8237d8ec2ccca348e0df1fd1dfa0228cf20d8e | Laurent 独立、对偶延拓、导数消失 |
| E/PerfectoidPullbacks/ConeSectionRestriction/ChartExt.lean | f7c62118291f698637120518431f5abdb755d119 | chart_ext |
| E/PerfectoidPullbacks/ConeSectionRestriction/ResidChartPf.lean | d0830e0d8cf8661bbdac16fb4603cdbd489d39ec | 首一清分母、整代数扩图 |
| E/PerfectoidPullbacks/ConeSectionRestriction/TraceChart.lean | 65f96aeed6655db49318d035f48995f7d67dcfdd | 分式域、迹与 Jacobian 张成 |
| B/FractionFieldTranscendenceBasisExtStatement.lean | ce598b50dcc49218cc32a4529eb457da09516fe0 | trace_minor_mem 接口 |
| B/FractionFieldTranscendenceBasisExt.lean | f07e55edf6cb0a136b2b99e10b7d1d4ca4435cbf | 子式补齐 |
| B/ExistsPrimeDvdNotUnit.lean | 5ef1c45cb4e67fcb5aeb49443da3e5692a10e8ef | main_abs、trace_jacobian_mem |
| E/PerfectoidPullbacks/ConeSectionRestriction/ConeTransfer.lean | c1276c4e45f267fcb8966bf8d0eff20313566e59 | cone_transfer |
| B/ProjectiveChartAffineCoordsStatement.lean | 5bfd0f841049bcc17804301eaafccaa5106e5aea | ConeTransfer.main 接口 |
| B/ProjectiveChartAffineCoords.lean | ddcfeaf566fa5b1c98585c91687ca4a6ad29fff0 | glue、glue_res、main |
| P/GoodCoverEigenspaces/CubeCechEquivalences/OccMoveHolds.lean | d1d4172af4b1befc6fbcaf1fca209b1f97101ac8 | 有限固定集合、最大支撑块 |
| src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/PAdicWittLattices/JJumpOfHT2.lean | e360ec8882af859414b81a22f8cd96a3d0d46fcb | eig_coord、chi_solve、jJumpOfHT2 |

461：滤过起点 r 的核消灭必须在 F^{r+N} 同调成立；满射也在目标 F^N 同调成立。t=μu 无需 u 可逆。
462：双复形逐柱消去，每柱乘 s²，余核最后乘 s；核方向实际较宽统一界为 s^{2n+3}。P.rel 的两边 edge 同构及交换方块已定位。
463：Laurent 基独立、线性泛函延拓及 torusS 导数消失；反例禁止扩大至全环。
464：首一多项式清分母、有限生成整扩图及分式域保持。
465：补齐 Jacobian 子式、UFD 局部无极点消去分母；at_prime_abs 尚需展开。
466：ConeTransfer.main 的真实类提升、glue 与顶权代表唯一性；三个局部几何表示和 exact_lift 尚需审。
467：HTOcc 的实际半线性符号、有限固定集合及最大支撑块，修正上一批仅有条件的运输。
468：半线性特征基、Tate 非零 twist 消失和多重集固定量词；de Rham 特征基及 BridgeInd 等仍是输入。

本轮未重读原 PDF，未独立执行 Lean kernel replay 或确认 XeLaTeX 编译。第211章反例保留，未证实终端传递依赖。仍需审查 at_prime_abs、ConeLocal/ConeLdlog/ConeLRestr、Rees 局部 NI、de Rham eigenbasis、Tate 非零 twist 消失、BridgeInd、EtSide.dual/comp、DiagEt3/HodgeKill、FixK/GeoStep、Harris–Taylor、Siegel–Weil/VWin。GRH 尚未独立证明。
