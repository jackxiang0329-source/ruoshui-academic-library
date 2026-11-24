# 第七十三批固定源码审计：étale Core、HT 比较矩阵与 Hodge 谱提取

基线 7a036e5ec85c7b9da3396446b368511f7791378b，第428章。固定源码镜像 [CocoSgt/riemann-hypothesis-lean@7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。以下路径相对于 src/Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/。读取声明及关键证明片段，不宣称全文件逐行语义审计。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| KunnethLefschetz/CoreHolds.lean | a9c558d5d197a6249e277618ab45fd46c84f4087 | core_holds 五项输入 |
| KunnethLefschetz/EtSideGood.lean | 7ed1e047001e38f0d5f3de6b40d577522f4ff753 | Core.upTo、inputs、qDual/qDiag、etFin |
| KunnethLefschetz/EtSideGoodHolds.lean | 4ea4d153ecddd3b23f891ab5faaaf6b7c8084c6b | 三个 Core 投影 |
| CrystallineTowers/ClosedHT.lean | 0d212d2c030cd1f6df54b844539c680d65988d93 | htBij、htSpecGood 的调用链 |
| CrystallineTowers/SpecOf.lean | 18713dc7dc13b8615a0329f2c9c2942928f5b947 | Hm、hm_inj、sum_e、phi_spec、isHT、nat_entry 等前段 |
| IntegralStructures/GeometricFlagBases/RepMain.lean | b8d451f004e10cb25a96f199e5a4e37cb36a65a7 | repEx_core 与 Core |
| IntegralStructures/GeometricFlagBases/StepsMain.lean | 741722ffb47f56ad88d06182644eb441d1b096b6 | steps_of |
| IntegralStructures/GeometricFlagBases/CovLink.lean | bb57772349a7d5d5b2f98f412b43729fee1693f7 | Harris–Taylor 模型输入 |
| LefschetzSigmaSums/KsHodgeOfGeo.lean | a7d61d0d4c186d70c262692c7344dacc013c7d83 | ksHodge_of_geo |
| LefschetzSigmaSums/HodgeTraceOfLefschetzAndGroupSide.lean | 65c990e6ffacb42c8d79f1628f3cedb04e316d2f | HodgeTr/HodgeEig/KSHodge 汇合 |
| LefschetzSigmaSums/PHodgeTr.lean | a8f89a2e09d504cae011cd0ec714a27fe06b94d3 | 几何交错迹输入 |
| LefschetzSigmaSums/PHodgeEig.lean | fade68b09464cf4ee9663d1bb19e7ea34c3f5e33 | 非零 trace 与特征向量 |
| LefschetzSigmaSums/PCoeffOcc.lean | 0de0c7c6b016c4908f43adde02ebe9c1fdc4573b | 系数提取 |
| LefschetzSigmaSums/PEigOf.lean | 9a1f769f15c5e6a5ec8164e7e9baee0955ad18c5 | 循环空间、限制、共同特征向量 |
| LefschetzSigmaSums/PHExpInj.lean | 84be39074d9bc651e0b05ac2efeeddd0a8639911 | 指数单射 |
| LefschetzSigmaSums/PUnifBound.lean | 606d140f2437ba5ed93ebe1dfccd386c4f95cb20 | 有限选择与统一上界 |
| LefschetzSigmaSums/POccOf.lean | c85dace7648bd66781177ed56c16ef3df980960e | correspondence 基变换 |
| LefschetzSigmaSums/HeckeTraceSemiHolds.lean | 69c6bc76f5ece848d8e7b951e7904ca52f268628 | EigOf/GroupTop 的入口 |
| LefschetzSigmaSums/HeckeTraceSemi.lean | 25bed1103f7e0e7d977b97376c45c0edda9bcc3f | Spec、CoeffOcc、EigOf 定义片段 |
| DefiniteTraceForms/WeightedCountDefiniteUnitary.lean | 3e0be200c195e7347f038f7ed2d3e207baa31f64 | 两项计数/迹输入 |

429：Core 五字段与额外传递依赖，条件式完美配对。
430：P.Inj 加维数等式才产生比较双边逆；零维、非方阵及等秩反例。
431：逆比较矩阵的负权与矩形自然性；几何自然性不由抽象同构保证。
432：有限嵌入置换、两类合法指数、统一阈值与各分支指数单射。
433：有限多项式恒等式推出指数不超过 d 及系数非零，交错迹仅推出至少一项非零。
434：循环空间交换性；同时三角化、CRT、Cayley–Hamilton 与有限谱分离的纸面证明，允许无限算子指标 J；不声称已核对完整 ProjOne 的 Lean 实现。
435：从非零投影构造真正共同特征向量；Spec 非零与 HodgeTr 才给实际出现，POccOf 的几何基变换仍待核验。
436：明确区分 KSHodge 的四项输入、HTBij 的两类数学条件、Harris–Taylor 模型与终端剩余义务。

质检范围：本批数学纸面审查及源接口定位；尚未重读原 PDF，未独立 Lean kernel replay，未确认 XeLaTeX 编译。第211章反例仍保留，未证实终端传递依赖。GRH 尚未独立证明。
