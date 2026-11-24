# 第八十批固定源码审计：普通 de Rham 张成、étale 对偶及整对角类

基线 68c828528445646b3d1dcdeb6b96aa2f2ac67a10（第484章）。固定 [Lean 源码镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。A = src/Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/；K = src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/KunnethLefschetz/。以下为实际读取声明和证明，不是独立 Lean 内核验收。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| A/LinearIndependentOfInvariant.lean | b8dee10aca59d049c83244f3c933e88d60c73a94 | 支撑归纳、固定系数独立 |
| A/DeRhamDieudonneSpansTensorDeRhamPeriods.lean | a71363d5712d53f059f3696942f6159c388fbe9c | finrank_DdRK、span_of_isField |
| K/IntOne.lean | 3d11f460bd2b067abb49c31f3e3bb6c4f5b9b864 | pt_ne、tr_int、int_one、qDual、qDiag |
| K/BasisOne.lean | ad97eab033326fcf20da28125c26a42074816b44 | Detect、LimOnto、DivL、TopPart 等接口 |
| K/EtMain.lean | b445acb3f68f076c307c40f012ae8fdf3122d561 | steps_holds、qDual_holds、qDiag_holds |
| K/PLimOnto.lean | b4c3cc70887a0ed3044e3b84f921aae7f0059783 | 有限逆系统相容提升 |
| K/PTrComp.lean | 75af8bfb46e51f6a6b29f63f30c9639ea376daa8 | 分支迹与点限制 |
| K/PDetectL.lean | fd2321adc8da8bd05a219b26c418f85f3897abd6 | 积分与杯积、有限检测 |
| K/PDualL.lean | ecad8d38bf18f5466a20e675bc0ec628ed8798e6 | 有限维、超顶消失、完美对偶 |
| K/PBasisOne.lean | 8ae7cb89b89f05bd3e4b7964515c906fe14f6fe6 | 归一化顶次基 |
| K/PTopPart.lean | 697a4f0531742cc37d713f2079bafe16e10cdb56 | 对角类双次数分解 |
| K/DivLHolds.lean | 71908593983149e652c55ecd87105a364a92dc59 | PBQ 独立、支持类整除 |
| K/DiagonalPullbacks/PDiagSq.lean | 7797cd4d7a651deab45085293749c1a4f6504abd | 外积运输、DiagQ |
| K/DiagonalPullbacks/PClear.lean | 31d83777719657785ec4ff1604d3503ea09c3c92 | 共同分母、整 cup 见证 |
| K/DiagonalPullbacks/UntwZero.lean | 02a8a55c46d3deda11b8b6c970483c9fa76de566 | 去 twist、例外除子、DiagEt2 |
| K/DiagonalPullbacks/DiagEt3Of.lean | e385f3f1d94b550eddc95832eee75347d4c3a688 | 14项 Steps、DiagEt3 组装 |

485：固定向量扩域独立性，最小支撑及归一化。
486：IsDR 维数运输、普通比较张成；保留 PD.invdR、tied_field。
487：有限逆系统的有限分枝树证明，点类归一化与分支迹；保留 Gysin、点类非零的几何前提。
488：有限检测重构式、有限维、超顶消失及完美配对，避免预设对偶。
489：归一化基、顶次与右正次数余项；不连通模型不预设顶次一维。
490：射影丛系数比较、支持类整除与纤维积运输。
491：共同非零分母 D，外积乘 D²、零次和乘 D，整 cup 见证及有理像等式严格区分。
492：两支依赖汇合；33项 Steps 并非全部独立验收。

保留 PD.invdR、ThetaL/LocTied、QOnto、Kunneth、InjL、PnCls、FinSupp、PComps、PBQOf/PBLim、EtSide.dual/comp、HodgeKill、FixK/GeoStep、Harris–Taylor、Siegel–Weil/VWin 和终端传递依赖。第211章反例保留。未重读原 PDF，未独立 Lean kernel replay 或确认 XeLaTeX 编译。GRH 尚未独立证明。
