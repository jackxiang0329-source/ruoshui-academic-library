# 第七十六批固定源码审计：Rees 降阶、Chern 顶次留数及 Hodge 跳跃传递

基线 01154f544d36da1175316d41e2b62c06e37cbfd6（第452章）。固定 [源码镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。除标注外路径相对于 src/Development/WeilBound/CoreStatements/PadicHodgeComparison/。以下是实际读取的声明及证明片段，非独立 Lean 重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| EtaleCohomologyComparison/ZariskiEtaleLifting/SubsingletonH.lean | 11e97feac8ecf9c773f964d83567f186a0b4759b | local_of、global_of、ri_pow、transfer、level_all |
| EtaleCohomologyComparison/ZariskiEtaleLifting/FGlob.lean | bca2187ffb20420abaa789bdc1f07044c5479f1d | glob 的覆盖限制 |
| EtaleCohomologyComparison/ZariskiEtaleLifting/FChart.lean | 6b416cb4d7166524c2943671e7338e23090e4a2b | chart、P.rel 与指数 |
| EtaleCohomologyComparison/ZariskiEtaleLifting/FRiCalc.lean | 92e3887ad2b27bb493c927cc4e9788f1e4fc79d4 | RI 复合与消去 |
| EtaleCohomologyComparison/ZariskiEtaleLifting/FReesDown.lean | 7182c049d747bfefa041dceeed195b7cbf123118 | rees_down |
| src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CmpPutSucc.lean | 6456a7e15279ea5a4a21930bcd093ced0704430d | ReesDown.main、put/cmp |
| EtaleCohomologyComparison/HodgeTateResidues/DlogClassExistsUnique.lean | 4f2c1b0f81b7b63d85831e4148f8f9b12ab9968f | four/five、fz_coc、cz_eq、dlog_class_exists_unique、kTop |
| EtaleCohomologyComparison/HodgeTateResidues/ClsZeroOfRep.lean | cbc67bbe623b8e9961004b8ef0bd6e3b45b5fb53 | rep_cup、cls_zero_of_rep、rep_congr、rep_uniq |
| EtaleCohomologyComparison/PerfectoidPullbacks/ConeSectionRestriction/PowKPull.lean | 45f02459d86530722c0c60aad95238f8bb61a725 | powK_pull |
| EtaleCohomologyComparison/PerfectoidPullbacks/ConeSectionRestriction/IsFirstChernDeRhamUnique.lean | f54103f2889d65a6d62d56d40f79ca59f2387e36 | de Rham Chern 存在及顶次非零入口 |
| EtaleCohomologyComparison/PerfectoidPullbacks/ConeSectionRestriction/PowTop.lean | 76e292c7fffaa78c58190a22e3e0cc69ddc6c55f | powK_ne_zero_main |
| EtaleCohomologyComparison/PerfectoidPullbacks/ConeSectionRestriction/PowKNeZeroOf.lean | 6cdf0f58e26e06c222d51b0f49f95238eeb23160 | 顶次反证、Cech、Jacobian、残数等式 |
| EtaleCohomologyComparison/PerfectoidPullbacks/ConeSectionRestriction/ResidStmt.lean | 9aec3fb6ec9569f7f0851118a4e566d12bbdd47d | resid_alg、迹传递、留数反证 |
| GoodCoverEigenspaces/JumpStepOf.lean | 48752f4ba45f92a44a98be9fc699c662041a2759 | LowData、13接口、JumpCore、jumpStep_of |
| GoodCoverEigenspaces/JumpOf.lean | ecfbbbb2b18cdaea5f4c56d513dc1f4876740531 | occ_low、jumpCore_of |
| src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/PAdicWittLattices/TraceSplitHolds.lean | bcaaa5bb3467b42b9f3dd5f978792379eebba293 | G3.jumpStep_of 真实组装 |

453：UpTo 三种复合消去及指数扩张；实际统一界 max(N_r)*(2j+3)，P.rel 的内部证明未重构。
454：ReesDown.main 的第0层 put 和第N层 cmp 两个方向；不假设逆极限正合，任意起始滤过权需 CmpPutrNe。
455：乘法障碍首阶线性化、四面 cocycle、选择差为 coboundary；真实 cone lift 及限制双射保留。
456：顶层 F^{d+1}=0 时 graded 零类向普通零类传递；与 de Rham 顶次非零矛盾。
457：对数 Jacobian 的三角矩阵计算及零类导致的实际 Cech/Jacobian 表示接口。
458：有限扩域迹及 Laurent 留数代数反证；真正 chart trace、res_R 等输入尚待审。
459：低塔 Hodge 出现、局部 HTOcc、单射及旗商；明确半线性系数条件，不将抽象计算视为 OccMove 的独立证明。
460：固定 J 的量词、十三接口的真实组装，成员包含不推出重数包含。

未重读原 PDF、未独立 Lean kernel replay 或确认 XeLaTeX 编译。第211章反例保留，未证实终端传递依赖。P.rel/local_ni、CmpPutrNe、geo_setup、cone_transfer、res_R、trace_chart、EtSide.dual/comp、DiagEt3/HodgeKill、OccMove/JumpOfHT2、FixK/GeoStep、Harris–Taylor、Siegel–Weil/VWin 仍有待验收。GRH 尚未独立证明。
