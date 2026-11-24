# 第九十八批固定源码审计：Minkowski 格子、无穷位分解、Gram 界与 Bessel 核

基线 b62a5578a868f60a430b5ace3c078093c45ed85d（第628章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。H=src/Formalism/HarderNarasimhan；L=src/Formalism/LatticeSlopes/LatticeSlopesProofs。以下为实际读取的声明与证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| H/HarderNarasimhanProofs/PlaceSplit.lean | f442f465a9116dde56cd94546e34f3f648bdcc15 | dense_comb、精确投影、实复包、块维数 |
| H/HarderNarasimhanProofs/DiscreteSpanOfLinIndep.lean | ac1300f441bf9a00421576deefe9b9cf9bb867a3 | 嵌入单射、清分母、整数秩、PlLat |
| L/CovolPos.lean | ba0abd72a25142ef97109f33c437a16839e343f0 | 离散整数基实独立、余体积正性 |
| L/SlopesBdd.lean | 7fd5f6d227a7defc8de8bf6b33fea6c38923441f | 实独立及整数 Gram 斜率上界 |
| H/DefsPl.lean | b6defb458880711e79cbc4d87d40f6f2db7385d0 | PlaceSplit、GramBlock 的精确前提 |
| H/HarderNarasimhanProofs/GramBlock.lean | 76b0b0a6ecc5304106dc3a6bfeff284aebf331ef | 分块 Gram 界与取等、零缩放分支 |
| H/StatementPl.lean | 0ef994d7e7998e4b46dfce96b8ccd24bebe4bda8 | ht、size、muDef、htMap 定义 |
| src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/KerJoinS.lean | 7cdbf400afaa3828fb518c78277ea1fd55e0948b | KerSide、BesselUnfold、ColJoinS、adm13 |
| src/Formalism/SharpRestriction/GlobalSchurBounds/MainSup.lean | 364960f766dd5994ca8adc07ddf1ec7718b178a6 | BesselId 定义、TRF/SBF 的 LinkDIV 投影 |

629：Minkowski 实基与精确插值；独立用迹判别式证明，不将 dense_comb 理解为仅稠密。
630：实独立推出离散、离散整数基推出实独立，后者用整数近似与紧球有限性；Gram 正性。
631：realization 单射、有限生成元清分母、整数秩 dr 夹逼；不假设任意整数环模自由。
632：用整数基实系数精确实现单个位投影，证明全局实包正交分解；不声称整数格子自身直和。
633：单个位实包对复标量闭合，块维数 2r。
634：一般分块 Gram 不等式与精确缩放等式，零维及零缩放分开。
635：全复数域 Minkowski 余体积、标准 Hermitian Gram 自由模公式与 ht 归一化、SlopesBdd；实际 majAt/gramPl 的 HtGram 源证明另审。
636：真实 Q 代表、KerSide 经 BesselUnfold 至 KerJoinS、列字典复合 W∘U、行识别至 adm13。BesselId 仍需要 BuRational 与实际 TR_at。

下一批优先 HtGram、HtImage、真实 majAt 与度数归一化、BesselUnfold、KerSide、ColDictInto/Bij、hpin、GoodOp、TR_at 的完整来源及 product_first_zeroth_parts、CutUp/adm2。继续保留此前实质未闭合输入。第211章等秩反例完整传递依赖隔离未完成。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
