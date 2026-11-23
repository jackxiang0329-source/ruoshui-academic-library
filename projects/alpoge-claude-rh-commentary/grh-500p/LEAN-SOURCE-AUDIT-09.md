# 第二十七批：固定 Lean 矩形留数至 ExplicitS 的条件式装配

2026-11-24。基线 cd8c01c3f7bfbad101d034c7f4f79bad508434b8。重新读取用户原稿 PDF（2178 页）第117–120页，重点第118页式(76)、第119页远模数使用；与第38、90–92章衔接。

固定原始提交 40e56bab026552e089d7afcfeff08d2defb9c005；直接读取目录 src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/ 内以下文件：

| Lean 文件 | blob SHA | 本批数学范围 |
|---|---|---|
| PNTExplRect.lean | 4089ccdbb9039edb856d51a53e3294d47236f49c | ex_rect_logDeriv，解析余项差商 |
| PNTExplRectF.lean | da221691636581be5644fe34c0ffd4f66915937a | ex_rect_double, ex_rect_Fchi，真实重数及闭边界 |
| PNTExplNeg.lean | 6428de672ec611b7433d951caf9c027712b0ecd9 | ex_negLD_bound，19/20、107/100、100/7 |
| PNTExplEdge.lean | c3152213cfc89c3f3f24ea8a30d72e06084cffc1 | ex_left_bound, ex_horiz_bound, ex_tail_gen, ex_tail_bound |
| PNTExplMainA.lean | d83772bb3424f7bab715b5f215114399d652494a | exm_alg, exm_norm, N 与边界数值归一（读取主要声明） |
| PNTExplMainB.lean | ac16354b180260494f8c61c430d4371072d8b9dc | exm_core |
| PNTExplMain.lean | 4301e193ef02436917a5de235623f7d0f8ffd871 | smoothed_explicit_formula : ExplicitS |

第93章：经典 Cauchy 定理下独立构造解析余项并计算单双极留数；从已明确的 ex_local 和右侧粗界推出避零对数导数。第94章：逐边积分与双尾、逆时针方向、1/(2πy) 归一化、G=6C1C2/κ、AL、AW、C 及选择量词、包含性、重数窗完整条件式合成。

仍缺：exLF 的整性、1 点非零及零点实部严格小于 1 的源级数学重证；exLF_growth/exLF_lower 与局部 Landau 接口、右侧粗界；更深 zero_count_first/second、SiegelLower 及全局 RH/GRH 主链。经典复分析定理显式引用而非重新形式化。未运行本项目 Lean kernel replay。基线 Actions 45281753184 failure，无 PDF 编译成功证据。不得以章节数代表 GRH 完成比例。
