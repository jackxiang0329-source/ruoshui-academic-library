# 第八十七批固定源码审计：算术计数与共同窗口

基线 40ad9dd4e1b87dca2671227899cf154cad220244（第540章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。A = src/Development/AutomorphicArithmetic/AutomorphicVarieties/；H = A/HeightAndVanishing/；L = A/LayeredIsomorphisms/；D = A/ModularityArgument/ThresholdArguments/DenseThresholdCases/；C = A/CMFieldExponentialBounds/。实际读取下列文件的声明或证明片段；不是独立 Lean 内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| H/OrbFacts.lean | 3e9cc961e8adf343cb1dce03b6765402605dfb64 | 同核轨道、循环商 |
| H/OrbSum.lean | 3596c37deeaa00866afb256a16181c4891878e87 | totient 总量 |
| H/CountI.lean | 0075a75eb866984f83cfd0c8d639f309557c9cc8 | CorG 版本 |
| A/UnitaryThreeGroups/CountI.lean | 9e3faf892430e58c8d5f8d92e4196d838346c674 | CorGK 版本，实际终端 |
| H/Counts.lean | 0d9f87aacf2d53abe43d894c1d822f071599ee57 | CountShape、PropZ、CorG |
| H/CountZ.lean | 5601df23547fac2586abcd3717f6ae7c468e8b03 | 平凡字符、偶性 |
| H/CountVs.lean | 3b29717c74e14806d898cbbf9f96417396a2d37d | nrm_le、次数与判别式 |
| H/VsField.lean | b6ce23de6b5c75a4e25b22df26dbb5cbecde343f | 圆分固定域 |
| H/CountIV.lean | d029e3cfe40b3c0107309da643ef4884c2403b9a | sum_le、nuSum |
| H/LayerLe.lean | 88eec332233203a9222b50ad7e77772490b3cce0 | CountIV、PointHV 量词 |
| D/CountVOf.lean | c875ff7cfd31de0e8df8d3a528b956f83b20dd57 | abstract_count、长度正规化 |
| D/ConductorAtMapInjectiveCoeff.lean | 405273b645350912160052c08191fb034656dc2e | sp4Main_alt、系数扩大 |
| D/AdjointLiftingOfCohomology.lean | bf3079c04320afb2abe45ddca29351c091f2367e | CountII/III 实际输入 |
| D/LinkedUnlE.lean | 01ff1f8cd56f56488e044a35443a8eda3d5d0e3e | CountI/V 实际调用 |
| H/VwinOfEnd.lean | e8787692b07f13814d03da3a8479e96365869e24 | 另一组 CountI 入口 |
| H/VwinOfLeaves.lean | 7ce2f8110d052b7661525abc6c3a5b9eac47ff06 | Kato/刚性输入 |
| L/Window1.lean | 3d39aa0fc809fe8408a55186f7f4c4364d0a7f4c | 有限例外归纳 |
| L/Window.lean | 386bec7e22094a4309c4a8e2846435357f703375 | 对数变量转移 |
| L/ThmBabOf.lean | d4b0c37c79996fca0b0d30fb53fe798eceb90cff | 并集大小、统一阈值 |
| L/ThmBabOfLemmaK.lean | 20c347251400d31a39cf68f964d6648d87f3dda4 | FixedIn/TwoIn/TowerBound |
| H/ThmHV.lean | e5d8b97420078b2d97086d847f6db8e2c8953e63 | Host.Big 与 PointHV |
| A/PrimeSetBoundDataOfPrimitiveChar.lean | 52224122dd8f9deefef473151d716984f3e1f1ff | BConst、JointWin、ThmBcFree |
| C/AdmissibleOfPageN.lean | 5afd609c06ffbef90f5df59e9915343c913c6257 | vwinAt_of_joint |
| C/LogConductorMulHeightLeOfPageN.lean | e10e8b1f69a27515f6e282f54351b2c265d0e438 | 导子对数界 |
| C/ErrorTermsLeSqrtExpRpow.lean | 3b6bf1f5987f7cc8fa9025e0bb25a0419cd3f69e | 最终误差吸收 |
| src/Development/AutomorphicArithmetic/CharacterBoxes/ExistsPageN.lean | 398eb8ed3528aa2666e9d3b2b09a582ad4390dd7 | PageN、VVle、VWinAt 的确切定义 |

另尝试读取 H/SumIn.lean 返回404，未计入文件数，不据此判定 sumIn 不存在；后续按声明搜索真实路径。

541：同核字符数为 totient，有限 Abel 群复对偶总量。
542：明确实际 U3.countI 使用 CorGK，不与 HV.countI 的 CorG 混同；固定字符后选择辅助素数及统一指数。
543：PropZ 条件下平凡字符归约；ENat 有限性先于 toNat；零分母约定。
544：CountVs 圆分固定域、次数及判别式对数控制，保留 vsOrd、LemmaK、upV。
545：CountIV 的逐层损失，CountII/III 系数扩大和 CountV 长度估计；底层自守提升仍为输入。
546：window1 的完整有限归纳及对数变量转移，严格端点。
547：ThmBab 同一窗口、ThmHV 量词、JointWin 与 ThmBcFree。
548：PageN、导子对数及显式误差吸收阈值。VWinAt 的 VVle 实际断言所有 0<e<t 的 shaLen 有限，且任意有限素数集合上 log(l) 加权长度总和受 sqrt(exp(x^eps)) 控制，t=floor(x^401)；不是直接零点估计。WinPair 为前置条件，不能从 VWin 推出任意 X 存在相应素数对。

仍需审 CorGK/propGK/oneCharU、KatoTwoW、rigIUE/rigII、numberSp4Alt、SymplecticFourImageDense、coefIndep、HostRigid/HostNumber、abstract_count、PropZ、sumIn、PartA/B、FixedIn/TwoIn/TowerBound、WinPair 构造、VWinAt 至 supplyOfAdmOf/EveryCharacter 的传递依赖。前批 Siegel–Weil/等秩反例边界不变，未完成第211章反例的完整常量隔离。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
