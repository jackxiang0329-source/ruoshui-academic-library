# 第四十七批固定源码审计
基线 1ec02967a550897609628b91abec688c2fc143fb，第220章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。
直接读取：
- src/Formalism/CyclotomicNorms/StatementI.lean — 31894284549f6fc0ec09893f1f1e44265c7450e3：Exc、BB、BBCount、RootsOfUnityCount、ChoiceCount、BlocksCycle、Restriction。
- src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/DivLeRpowThreeQuarters.lean — 8bcf6e3032131f5cb3a8dd0dee3064267f7e6b68：choice_count 真实证明。
- 同目录 CardPowEqOneLeOfIsCyclicUnits.lean — 22699b0abd107f9956c50d00bb833c899738326c。
- src/Development/AutomorphicArithmetic/ShortNorms/typePrimesN.lean — 6266e7a7ae390ed96f7457ede11c99b5d27e3cce。
- 同目录 normPrimesN.lean — 79cbd131465925a7a872e8e0c7223ac2d120094c；ShortNorm.lean — 5298f086585350d55232dffa917c1827b328da9f；levelPrimeN.lean — 52fbe9e09e57ac996994ad5a8df205d989a3ee82；Primes.lean — a61dcd354b2dae8240b13591af29acaf635f41a4。
- src/Development/AbelianVarietyTheory/Definitions/Foundations/RayPrimes.lean — 7a15775fd81401803807bd100f89eadb63bb7411：NormOne、normPrimes。
- src/Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsTwoLargeNormOnePrimes.lean — e24af86debaf11bf476955318554dcf05cd0adaf。
- src/Formalism/CyclotomicNorms/StatementT.lean — 5906a3af695f0021ea03d948954a1688a5fe5169：primeToPart、IsGood、IrreducibilityCriterion。
- src/Development/AbelianVarietyTheory/Definitions/Foundations/SamePartIffOfNeZero.lean — 4de5f03f4779fa1127f37806b52cfca60d829912。
- src/Development/AbelianVarietyTheory/Proofs/FoundationProofs/CardIrreducibleSamePrimeToPartRootsLe.lean — 7b541eb8614225fa519a5c06f4af3e6cf83d0062。
- src/Formalism/CyclotomicNorms/NonsquarefreeBounds/IrreducibilityOfRestriction.lean — 72d5d5ea272c1d8d716c66710f1b32642ef5a692。

221–223：实际排除集为分圆素数赋值 BB，而非此前泛称的几何排除集。每指数至多3个坏素数，奇/二进单位根计数，最小赋值固定模数及剩余类计数，严格恢复 ChoiceCount。经典奇素数幂原根定理作为输入。
224–225：NormOne 的二次整数范数等价、真实 normPrimes 半开区间、ShortNorm 条件下两个 BB 不交素数及第三水平素数，参数一致渐近估计。Primes.lean 有 shortNorm theorem 转引真实解析下界，未独立重放下界的全部叶证明。第三素数只要求主射线同余，不额外假定第三 BB 不交。
226：去 l 主分量投影与同一不可约因子碰撞界 g^(3d/4)，不是完整 IsGood 概率证明。
227–228：真实特征多项式、Frobenius 共轭、素于 l 阶单射和 IsGood 输入下不可约及指定特征值排除；利用半单限制、等大小分块和经典 Jordan 原始置换群定理得对有限可解商的限制不可约。实际局部 Langlands 和惯性谱识别仍未建立。
未独立执行 Lean kernel replay，未确认 XeLaTeX 编译。尚待跨因子碰撞、指定值避开、因子型概率、真实 Galois/Theta/上同调匹配，最终 GRH 未闭合。
