# 第二十九批固定源码审计：Perron 与零密度

基线 a1a7e573c2f6e7e5de0f1bb6a7022ec9008060e2；固定原始 Lean 提交 40e56bab026552e089d7afcfeff08d2defb9c005。未重新取得原 PDF 对应页。

| 文件 | blob SHA | 本轮核对 |
|---|---|---|
| ExceptionalZeroBounds/PerronChi.lean | cc156e3db7cb610e125cd79750bdc5db3c6ecf96 | perron_formula_character, mellin_chebyshev_character |
| PNTExplMainB.lean | ac16354b180260494f8c61c430d4371072d8b9dc | exm_core 的 hper 调用 |
| PNTDensSt.lean | 8cd0f709cb85f52b9edd56c2a09eb3bb47512119 | qd,pYd,pJd,pNd,Detect0/1,Count0/1 |
| ZeroDetectionSecond.lean | 9f50b85aefbb8905beba26c0de4eeee9c25f1fe8 | 非主检测 |
| OneSubTwoCpowLower.lean | 29ddc423297fba43e7a6b8b0c497115408c6ed88 | 主检测、双截断及 c0/24 |
| PNTDensBlock.lean | 3b6b4b1397fe39bff1df7335f13dd9c963cae5ed | off_diagonal_bound, dyadic_block_count |
| PNTDensDiv.lean | 6632388853259827c98ec231a4d1d1b356d3c673 | divisor_square_bound |
| PNTDensSpace.lean | ef9e13b4b2069628b4fe026d771d6cb365f3001c | spacing,trivial_bound |
| ZeroCountFirst.lean | a3961f0e3496a6f11adc01eac51c0b5540b4a02d | count_block0, zero_count_first |
| SecondBlockCount.lean | 79cfc153e655dd07942eb11f133e93fe668a6d3c | second_block_count, zero_count_second |
| DyadicSizeLePowTwelveSecond.lean | 65d3ce2ba4a4c650ab5d40ff4cfb5350ffd675ea | second_small_condition |
| PNTDens.lean | 6c089dac8798bf070c82de5cc4661b89ac26159a | log_density_bound |
| PNTFinal.lean | 616aec99297d346eb1570dc53468c5e9bf79886c | 显式公式和密度接口的直接调用 |

上述 PNT 文件位于 src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/，PerronChi 位于 src/Formalism/LandauZeroFreeBounds/ExceptionalZeroBounds/。

严格边界：Perron 核为 (y/n−1)_+ 而非 y−n；主特征工作模1与原模M不同；双截断系数不同不能混用；Gram 必须共轭；吸收常数通过显式乘法核算；Count0/1 只数分隔见证；Detect0 保留经典主特征零域。第98—102章为源声明层的独立数学重构，非逐 tactic 重放。无成功 PDF 或本项目 Lean kernel 核验记录。
