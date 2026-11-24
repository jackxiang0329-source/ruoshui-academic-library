# 第九十三批固定源码审计：四项尺寸界、强迹预算与格子取整

基线 93a318c45076b0d3a2ad71e1f4065f16d07842d6（第588章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。以下为本批实际读取的证明片段，非独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean | 4012be2d32b5475bb420d1cd8da4aa1ebb4c6e6b | SZ.T1–T4、nT_bound |
| src/Formalism/SizeWindowBrackets/ChainSlopeWindows/PChain.lean | 57559bc6dedbabbac7365c9f31fbbab09164edca | size_windows_split、errX5at_le |
| src/Formalism/ZetaNonvanishing/GzLipschitz.lean | 339c28ebcbab310534b0ce757997b432184edeeb | 阶乘恒等式、Mertens、lip_piece |
| src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LevelOfCongruence.lean | e08edc360cdf8d5d95d82ef1b805a8ea1a6151ef | Ga_bound5、each_unit_bound_statement |
| src/Formalism/SizeWindowBrackets/ChainSlopeWindows/SubThreeMulLogTwoLe.lean | 28ee72c3eb9d128f39780d53241ebb18ab723374 | core_ineq、error_sizes、large_x_eventually |
| src/Formalism/SizeWindowBrackets/ErrorFormsWeakWindowsFalse.lean | 1d1d179d111b5aa668893327264648558f30fdb6 | 强弱 ErrWindows、CErr、KBig |
| src/Formalism/SharpRestriction/AdmissibleParameterJoins/SumLogPrimeFactorsLe.lean | 0b93e48fae78be04aa36d67a3ae20a61ae1af7ec | mu_frac、round_le、nprimeMu_at |
| src/Formalism/LocalToGlobal/Divisibility/RecBridgeTied.lean | 008d3f4dffea0a919e19a0606435308eb97ad6c1 | rowsTtoF、BridgeRowsT.toF |
| src/Formalism/LocalToGlobal/Divisibility/RecBridge.lean | 7feeab6e0483aeb44a7b36e75af04f8e8a792d94 | linkDIVt_of_rowsF、共同阈值 |

589–590：四项原始误差系数 2,2,4,2，补足第587章保留的 SZ.T1–T4；正性与 nT 的正确下界（含 n/2）明确。
591：阶乘与 von Mangoldt 有限恒等式，Mertens 粗界，跨整数折点的 Lipschitz；保留 mathlib Chebyshev 粗界和 Euler 常数范围。
592：逐单位加权平均、正因子及 Ga/ASK 误差；保留 s_lower5、phi_bound、key_identity5、SlopeIneq 等。
593：core_ineq 的原始逐项代数及 200 系数吸收。
594：强迹项约束、CErr=eDiv+eLoss+3；区分逐点 errX5at_le 与平均 error_sizes。标量示例只排除弱参数有界直接推出强迹界的推理，不是完整 ErrWindowsWeak 反例。
595：分式理想清分母、负指数范数、取整误差及有限素数支撑。保留 mu_smul_ideal 的体积公式和 ZeroAbove、NprimeDef。
596：行列包至 Face 包投影与十二个共同阈值、真实格子识别。

下一批优先实际读取 ld/lsplit/lunram、s_lower5、phi_bound、key_identity5、mu_smul_ideal、linkDIV_at_words、wordFacts、强迹项几何来源、wire_sel_alt、不可约性与设计供给。第211章等秩反例完整传递依赖隔离未完成；未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译。GRH 尚未独立证明。
