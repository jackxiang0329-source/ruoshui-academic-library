# 第七十四批固定源码审计：HTBij、对角类与截面下降

基线 7d6b222f87dda95e979c6dd0c99fdd31bf4440a2（第436章）。固定 [源码镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。路径相对于 src/Development/WeilBound/CoreStatements/PadicHodgeComparison/。以下是本轮读取声明及证明片段的文件，不表示全部传递依赖已独立证明。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| HodgeSurjectivity/HtBijOf.lean | 2173151ccb181113d0d8fb5ecf5310c15f812b91 | parts、htBij_of |
| HodgeSurjectivity/HtBijOfParts.lean | f9abe07a48d21f1a95b0d24449a552e275e340ab | HTBij、htBij_of_parts |
| HodgeSurjectivity/OntoAllOf.lean | e2203baaebeb46a9d484a4f98bbe8e6732b28434 | Parts、hodgeKill、slant、ontoAll_of |
| HodgeSurjectivity/HodgeTateSurjectivePositiveDim.lean | 5a6d2b61f20b84d66909b0c8a36fc53b1078f0c8 | Sq、DiagEt、EtFin、Surj、维数等式 |
| HodgeSurjectivity/CupSurjectivity/HodgeTateDimensionEquality.lean | 1d06f9d38524738cfeaa35f73eaaec7df0892d3b | 两侧线性独立、rank_equality |
| HodgeSurjectivity/CupSurjectivity/OntoOf3Pf.lean | 1cb45a45458b6236b88182ced7ac2ccd4a39f2b2 | 高维满射汇合 |
| HodgeSurjectivity/CupSurjectivity/SurjOfCore.lean | 059d9f585dd103ac47d89e1c580e16ec32aab82a | 目标向量与行独立 |
| HodgeSurjectivity/CupSurjectivity/MkDat.lean | b76a1f230f01b4fed361b7e4da76bd1838f3a3a7 | Dat、Chern、HodgeKill |
| HodgeSurjectivity/CupSurjectivity/Tgt.lean | a7b437a8999a836752f865d98e3c90369577688d | 顶次数独立、目标张成 |
| HodgeSurjectivity/CupSurjectivity/StepA.lean | d196d8c7befc834cd45459ebac0ec8c678c7cb9e | 对偶延拓、Chern 消灭 |
| HodgeSurjectivity/CupSurjectivity/RhsF.lean | 4a8372fdd640fbc612723539b6b45f4b220e52ce | eid、slant、对角差、t1/t2z/t2a |
| HodgeSurjectivity/CupSurjectivity/Retract.lean | 7e12f9bc7fec6ac2bb23123446c89fecbb2f1140 | 射影平面及截面 |
| HodgeSurjectivity/CupSurjectivity/OntoLow.lean | 6c0f973be39e412752fcf0c1f7e0c0dfaaa1704e | 高维到低维 Surj |
| HodgeSurjectivity/EtaleChartBaseChange/RelInjOf.lean | d755c7449cdfa0a998a8efc5e44199382239d9ed | ri_glob、相对零类下降 |
| EtaleCohomologyComparison/HodgeTateResidues/HtOf.lean | 574356405b3d642f53883b05d8ede9c53058fb4e | half2、ht_of、inj_of 入口 |
| EtaleCohomologyComparison/HodgeTateResidues/HodgeTateComparisonSmoothProjective.lean | 3be28a6ac9ef7d84f264881bc0fe91aec2bc8c6f | hodgeTate_of_etale_side |
| EtaleCohomologyComparison/HodgeTateResidues/HodgeTateSpectral/HTSpecGood.lean | 2432f2f839ada8244c5c8b914eef415fa43a5892 | HTSpecGood 精确量词 |

437：31字段 Parts、统一 P、Inj/Surj/rank 顺序；定位 inj_of 而非声称重构其证明。
438：矩阵行列独立的两个维数不等式；注意 C_l 标量扩张单射，给出原域单射但扩域失败的反例。
439：tgt 的坐标单位向量和非零 N，Surj 的对偶判据。
440：顶次数独立向量扩基，配对向量张成全坐标空间，常数向量与零度因子之和导出目标；保留几何 eid。
441：商空间对偶延拓、Chern 权1条件下的 cup 消灭。
442：对角差的函子性，eid 的真实分支及高维入口；未独立重证 Slant、DiagEt3、HodgeKill。
443：射影平面增维与截面下降；需要所有模型的 Inj。
444：相对闭元边界判据、局部到整体单射的条件机制；MVBij、CovDesc、ZarRel、TopRes 等尚待核验。

未重读原 PDF，未独立 Lean kernel replay 或确认 XeLaTeX 编译。第211章反例保留，未证实终端传递依赖。真实 period Inj、DiagEt3、HodgeKill、G3.jumpStep_of、几何固定点公式及 Siegel–Weil/VWin 未闭合。GRH 尚未独立证明。
