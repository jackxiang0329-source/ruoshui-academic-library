# 第三十二批固定 Lean 源码审计

基线 05f4944f033afed15a45bd64e6d36cf7579f02ce；固定原 Lean 提交 40e56bab026552e089d7afcfeff08d2defb9c005。
直接读取 src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/ 下：

| 文件 | blob SHA |
|---|---|
| PNTDHB.lean | 96eaf0e7239e3768fa6627f3ead6c1e2805d0abf |
| PNTDHBSt.lean | 7466805c5bbd5a7d1aa2693973b04051939151fe |
| DeuringHeilbronnFinishTuran.lean | 11352304975f13f21f84b86ee32063f2a9e2e32e |
| PNTDHFinish.lean | a863d39c1105b1752a3832c30e4a61555f918495 |
| PNTZSumL.lean | 2d1438deccaebf79100398eddc33ad8a9b8e3627 |
| PNTZSum.lean | cdc892744a760f3089f81d17be4df6bbac3024e3 |
| DeuringHeilbronnM.lean | c88517739b211c9cb0da65b0f6bc59611f809901 |
| PNTDensSt.lean | 8cd0f709cb85f52b9edd56c2a09eb3bb47512119 |
| PNTExplMain.lean | 4301e193ef02436917a5de235623f7d0f8ffd871 |
| PNTSharp.lean | 4fa407ec47f5348055b71503b37df41bc7c6efde |
| PNTBAsmA.lean | 73eccf9ef5d1942ca6f5bd908e2760f9684ad7fd |
| PNTBAsm.lean | 4ff480d42f552af6a4839a0cdfa65a4b388d2d8b |
| PrimeCountOfPsi.lean | b9de07b020e092a99735799208f2762dabf0551c |
| PNTFinal.lean | 616aec99297d346eb1570dc53468c5e9bf79886c |
| MeanSquareHypWIff.lean | 0d25e5e062a1478f85f0115d7684eb9a6ff90f29 |

另直接读取 src/Formalism/GL3MeanSquares/SecondEstimateOfIntervalHypothesis.lean
bdea967f4db26bfc2b040f01beeebbed0ff8909c；
PrimePairOfBoxAndWeakMeanSquareHypotheses.lean
b0451bce8d37b2f54da4e319f0071b16ae47dd1c。

本批直接核对真实 MeanSquareHypW 类型（含完全乘法、8|m0、素因子大小二分、三个 log X 条件、截断 x^400），并给独立条件式数学替代证明。未找到原下游 MeanSquareHypW 实现文件，不能声称源级全覆盖。关键创新于本中文稿的推导是共同倍模数而非所有素数乘积、活跃例外项至多一个无序对、全候选集相对误差不乘纤维基数。使用经典二次互反律、Euler 因子提升/下降及 Chebyshev 粗界，PNTAPRelW 为明示输入。第34章连续高度和任意子集的强归一化仍需核查。原 PDF 未重读，未重放 kernel，未确认 PDF。
