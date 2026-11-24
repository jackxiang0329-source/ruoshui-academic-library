# 第九十二批固定源码审计：字符平衡、厚薄权重及除性连接

基线 d35fe36a40a1dffac8d1e304bb526aef1e8312b3（第580章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。A = src/Development/AutomorphicArithmetic/；P = A/PrimitiveCosets/；L = A/DedekindLFunctions/LandauTheorems/。以下为实际读取的声明或证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| P/CardPsiA.lean | 4fe4ded735dd1ba55db3a01fc181ad794a2c4a0a | 商群字符下降与 4o |
| P/TopsSum.lean | da934dfb2e0eabfccea5df2c4177fcf0c01c3f43 | 余类分布与 Fourier 误差 |
| P/PrimInj.lean | 5720fe0139394b6e9d8c688b36ae2d6f5af10478 | Artin 满射下本原化单射 |
| P/PrimRead.lean | 3960cf3e7d166f6664405a0d5fcb995924621ffb | primVal 与 GPsi 识别 |
| P/charsA.lean | 7d6a3faa3f6dcc1923a65473d848d8da0601e7a2 | kept、bounded、CharsA |
| P/GmAEq.lean | 2f1a763f43d65eea1f6e61018c8b70c02d2dfa03 | 保留字符权重与 GmA |
| P/SigALe.lean | e9c80e2017ec149ac559bc20c184b9264b9ec0c2 | 未保留字符总和界 |
| L/ChBalance.lean | 37648715bcf507e086374e8cc476ee746fd274f4 | askExp、ch_balance |
| L/ChTop.lean | ce06a34a9e0b1b332e10d3b7efb04a06e9ab77f5 | Main 指标转换与 gapA |
| L/ChCore.lean | 878f5077bc382426c7da988e5a375b85deeaa7de | sum_Th、th_le、one_char、core |
| src/Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean | 4012be2d32b5475bb420d1cd8da4aa1ebb4c6e6b | lipschitz_weight_all、proposition_size_bound |
| A/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/DIVRecBridgeSel.lean | 71b97c08ecfdcb6ceb1a90ddefbb43c98d40d1f3 | kernel 到 columns、closed_linkDIVt |
| src/Formalism/SharpRestriction/AdmissibleParameterJoins/SumLogPrimeFactorsLe.lean | 0b93e48fae78be04aa36d67a3ae20a61ae1af7ec | fN_le、LinkMu |

581：有限商群对偶、余类分布及 oδ|TT|。
582：固定主机本原化单射、权重识别及 SigA；保留 EAtH。
583：共同截断、主字符对数修正与 ramp 差异号，常数3；保留 Mertens、zetaPrimeSumErrorLipschitz、sum_vM_le。
584：ch_balance 的有限傅里叶重排、ch_top 的指标双射及 ErrText 比较；ld/lsplit/lunram 和各项几何误差仍为输入。
585：厚处 Lipschitz、薄处 X'/3 界、子群正交及 delta2/2 系数。
586：逐字符三分支、A1 参数与总误差吸收。
587：SizeWindows 条件下 Err≤10PYQ、26 与 3eps/8 余量；SZ.T1--T4 尚未逐项展开。
588：kernel 包投影到行列包、Closed 量词保留、fN 对数界和 LinkMu 统一阈值。

下一批优先核查 SZ.T1--T4、size_windows_split、each_unit_bound_statement、errX5at_le、zetaPrimeSumErrorLipschitz、askExp 的 ld/lsplit/lunram、linkDIVt_of_rowsT、nprimeMu_at、wire_sel_alt、link_brest_alt、closed_linkIRR_of_join_count、designExists_of_tuSize_aux4n_litThin。保留第73份及此前报告的实质未闭合依赖。第211章反例完整传递常量隔离尚未完成。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
