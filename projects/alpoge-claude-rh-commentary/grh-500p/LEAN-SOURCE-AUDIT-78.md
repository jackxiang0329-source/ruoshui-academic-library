# 第九十六批固定源码审计：框架余秩、HN 截断与斜率传递

基线 a5e1042b3cd6a2fef87d93306d2ccaeeb8ba9c96（第612章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。以下为实际读取的声明及证明片段；不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/FrameLinearAlgebraFirst.lean | 7b95526eb3a09eb56d7d5536a495bc37ff542f0f | FrameLA1、final_real1、正交补迹 |
| src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/PlaceSplit.lean | f442f465a9116dde56cd94546e34f3f648bdcc15 | finrank_span_complex |
| src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean | a8f8c3bf7560fbab8302f3127fcaf0f5d9eacff8 | thmF_place、真行投影 |
| src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/HNStep.lean | 86838c8f233b764ce81cba39d76535874a4951c1 | hnStep_of、饱和与最大增量斜率 |
| src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/FrameHermSharpB.lean | 21681e780a1592a469189fded4ac2effef8b89e2 | frameB_count_lt、frameB_sum_sl、归一化 |
| src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/SlopeIneq.lean | 8f0446fe0ee5419a6937268644609d9ce760e292 | rank_range_eq_and_degree_le、商范数与极端斜率 |
| src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/SlopeIneqMean.lean | 7525fb1fa80a8138efc88b5a2a26e4face840d5e | slopeIneqMean_of、零平均度量扭曲 |
| src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean | cbccb968fd96afe14797b8890f4e5dc63bd11d26 | blockReal_at_of、exists_rowBasis、vr_gram、权常数正性 |

613：总迹与正交补迹的两次 Cauchy–Schwarz，零维分支。
614：中心化迹平方与 final_real1，余秩上界 eta+4eps+4sqrt(e)。
615：域嵌入后非零子式保持，真实格子的单无穷位复秩。
616：真行投影、附加行核维数与 thmF_place。
617：度数超模性下合格子格子有限和闭合及饱和性。
618：最大增量斜率严格小于阈值，HN 计数及斜率归一化。
619：有界映射的余体积控制、饱和商传递、无穷位几何平均。
620：Bessel 双线性变基、普通转置、等距列及共轭嵌入，权常数正性。

下一批优先 DegSupermod、MuChar、RatioMax、FinSup、SatR/SatBasic、polygon_slopes_characterization、Twist/rescale_covolume_formula、BesselId 的实际算术来源、product_first_zeroth_parts 的秩公式、CutUp/adm2。第211章等秩反例完整传递依赖隔离未完成。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
