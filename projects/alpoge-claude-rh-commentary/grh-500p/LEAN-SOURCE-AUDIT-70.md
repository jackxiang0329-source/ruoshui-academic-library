# 第八十八批固定源码审计：素数对、主机供给、Selmer 系数扩张及 CorGK

基线 7225afb4340c91be226f5b7b39bc54ed918f9c69（第548章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。A = src/Development/AutomorphicArithmetic/；M = A/MeanSquareBounds/；C = A/CharacterBoxes/；V = A/AutomorphicVarieties/；S = V/GaloisLibrary/SelmerTransport/。实际读取以下文件的声明或证明片段，非独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| M/PairShare.lean | 712579c16be75074705a2c5c00f69e2f5d835cf9 | 好集补集与两阶段选择 |
| M/PairExists.lean | 7e63fdeda04264253733059bf951a4c1635cebaa | eta=1/2、非空及 q>N0 |
| M/Stage1Succ.lean | 79f79fe71e41f403a4d22e5b86540410748ac7c3 | stage1 本原化与参数 |
| M/CharOf.lean | 3eeed8077330efa249cde313d99d89a7c09d8ba6 | stage2 字符族与模数 |
| M/RowsOfMem.lean | f9d738eb0e0dce29b14633183dcafe3e0db5cb0d | 两段对数区间及整除 |
| M/IndDrop.lean | 1fc497069c8499edef750d4264a106e442dcb1ef | 二次扭曲、本原诱导唯一性 |
| M/pairEx.lean | 0020840fcf9b97e9e6e834c591e8516b9875e003 | PairGood、Box、kappa4 |
| C/PairHyp.lean | d47dbeec05e2463c5882a8a7643dc2bf22059f35 | Jacobi 互反与 HostHyp |
| C/TwistForm.lean | 5e8b1a992a393336dffd3603524526dfccfa1981 | KerChi、TwistForm、WinDatum |
| C/WinPairs.lean | 4670fec488d1eb59a3cc52dffc8d0eab16e16b0b | 尺度运输与窗口 |
| C/EventuallyRankLeRpowOfLtOneDivFiftytwo.lean | d60585aca568591e8192b6fd1ce9a91433c4af2d | 秩上界400及常数 |
| A/ShortNorms/supplyOfAdmOf.lean | 04ca5068e90544580c7684a316ec79c49d3572fc | 统一常数、主机供给 |
| C/HostOfField.lean | d98214b25bf84966a5b4e858a35f21ac9193b49f | shortNorm、smallOne |
| C/SupplyChi.lean | 339885b77069601fb716a60739369805241e8222 | admissibleClassesTwistedChar |
| A/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopPlug.lean | c51cb6b5bd4bf2944ace89e00a2990da16bd519a | Green、VWin、HypsAlt |
| S/ContinuousCocycleMapApply.lean | d1ea81150d6f3fb3433bf80ee9fc7ca55a923342 | 坐标余循环及 Selmer 基变换 |
| S/SelBase.lean | 82384bdf3bed574076b4859f32e719b654b6f70a | 长度公式入口 |
| S/QoExt.lean | ed2251924008ff1885bf68261b696c41e39606b0 | DVR 分歧长度及扭曲基变换 |
| V/HeightAndVanishing/CoefIndep.lean | 4ab385a7ec93e019e8e5cb44e34becb61c107c61 | enat_cmp、coef_le、共同系数 |
| V/UnitaryThreeGroups/CorGSumLog.lean | 39005a0a8594b8cd96d19794ee58dd04cdd35f52 | 整数赋值汇总、双辅助素数 |
| V/UnitaryThreeGroups/OrbEquiv.lean | 091c8f9ea18eea7d2d3314927e69dc5362bf657b | 同核复字符及 PropGK |
| V/ModularityArgument/LinkedUnramifiedChains/WeightInfinitesimalCharacters/PropGKU.lean | 060e4030cbe309eadf469a9a31c2f7329f35ddf4 | 实际 PropGKU、vl_bound |
| V/UnitaryThreeDeformations/AbstractCount.lean | 0a54e6e89ff542a518f05e239d1cb2e190049ff6 | Abs.coord_count 调用、轨道及迹差 |

549：两阶段好素数比例与依赖于 q 的 d 选择；不从 CRT 推导素数区间非空。
550：本原二次扭曲、对数参数、Jacobi 符号及 PairGood 条件。
551：WinPairs 的固定尺度 k、窗口 Z 至 Z^(3/2)、401 至400 的长度余量。
552：RankVal 实际秩不等式及统一阈值 2^100，显式常数10708。
553：supplyOfAdmOf 的常数顺序及实际 TopPlug 三输入，非 VWin 单独推出无零。
554：有限自由坐标下连续余循环、余边界及 LocSel；不假设无限交一般交换。
555：DVR 分歧指数、长度缩放、无穷标记及 coefIndep；SelBaseEig 尚未读取。
556：两个辅助素数的非零整数赋值和、PropGKU 同核双射、Abs.coord_count 真实依赖。

仍需深入 StagePow/stage、零点密度与平均平方基础、kappa4、fieldChi、shortNorm、smallOne、boundedTw、admissibleClassesTwistedChar、zeroFreeAll_of_topG、GLq.Green、HypsAlt；SelBaseEig、coefSup、OneCharU、CongruenceNumberUnitaryThree、Abs.coord_count、exists_relations、tangent_eq_orbit、mprime_coord，以及第69份审计保留的其余算术/自守输入。第211章反例完整传递常量隔离尚未完成。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译。GRH 尚未独立证明。
