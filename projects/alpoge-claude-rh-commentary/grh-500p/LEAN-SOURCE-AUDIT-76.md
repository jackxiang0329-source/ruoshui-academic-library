# 第九十四批固定源码审计：框架强迹预算、理想扭曲及局部傅里叶核

基线 e77495aa1698fe8685032a41890340a6ddc5cf6b（第596章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。以下为本批实际读取的声明或证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| src/Formalism/RankGapBounds/RankGapProofs/WeightedMeanData.lean | 9172d2d30c5cec478b08c10a4b34e39fa16ab981 | phi_bound、sub_wmean_le、key_identity |
| src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean | e08edc360cdf8d5d95d82ef1b805a8ea1a6151ef | s_lower5、Vvar_bound5、u_function_le_mean |
| src/Formalism/HarderNarasimhan/HarderNarasimhanProofs/DualPl.lean | 87062eeec1a7cb76a77ec8799c89904538931d80 | twist_span_smul、twist_prime_le、twist_index |
| src/Formalism/SharpRestriction/AdmissibleParameterJoins/SumLogPrimeFactorsLe.lean | 0b93e48fae78be04aa36d67a3ae20a61ae1af7ec | mu_smul_ideal、余体积及秩归一化 |
| src/Formalism/SizeWindowBrackets/ChainSlopeWindows/StronglyIrreducible.lean | 94a385f59f3781ae6b1ab4beddc73850708a2bc6 | orthogonality_ramified、素数幂重排 |
| src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/ChBalance.lean | 37648715bcf507e086374e8cc476ee746fd274f4 | ld、lsplit、lunram、askExp |
| src/Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean | cbccb968fd96afe14797b8890f4e5dc63bd11d26 | frame_at_of、FrameRealF、frameF_of |
| src/Formalism/SharpRestriction/GlobalSchurBounds/LossesSmallShares.lean | 70624b10f53b29e43deb89bd9dae257403ecb61e | linkCore 的 E1、B1、R1、W1、S1 |
| src/Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean | 7828c8b1060818fe158e23f87f1ad9e2efcf79eb | linkGLOBAL_of 的 E1 与组装 |
| src/Formalism/LocalToGlobal/GlobalTheory/FamRec.lean | 988d2d5b2e192959f81477e8ec54a7868de20ad8 | globM、etaM、eM、Chain2Rec 的强条件 |
| src/Formalism/LocalToGlobal/Divisibility/RecBridge.lean | 7feeab6e0483aeb44a7b36e75af04f8e8a792d94 | DivisionPackageFace.wordFacts、linkDIV_at_words |

597：phi_bound 的切线不等式及零参数分支。
598：逐单位斜率、振幅和最大值控制，明确保留原始斜率估计。
599：对数归一化及 Main 精确恒等式。
600：理想扭曲指数、余体积及 mu 变化；附 Dedekind 局部自由的独立纸面证法。
601：惯性余类傅里叶核 2/|I|，三类素数的正确系数；HostFactsS 的算术实现仍为输入。
602：FrameRealF 到 FrameF 的共同阈值和常数6，frame_at_of 保留 joint_a_ramified_holds。
603：FrameF 到强 ErrWindows 的真实 E1 证明及 BNBounds 识别；此前弱参数不足的问题获得条件式解决。
604：真实除性包、取整和词级接口，不将独立存在的抽象格子当作真实兼容格子。

下一批重点：frameRealF_of''、matKF_of、ramRankF_of、joint_a_ramified_holds、word_count_bound_holds、sharp_flat_lattice_theorem_holds、linkDIV_L2R_face、nu_into、val2AllAtRF、wordFacts_of_face。继续保留 E0 与原始几何供给、HostFactsS 的算术实现、不可约性及设计构造；第211章等秩反例完整传递依赖隔离未完成。未重读原 PDF、未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
