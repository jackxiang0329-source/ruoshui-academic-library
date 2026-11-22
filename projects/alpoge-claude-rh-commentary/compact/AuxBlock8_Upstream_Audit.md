# AuxBlock8 局部计数上游依赖核查（95页版）

本版对照 **tamnd/riemann-lean** 主源码而非自造定理。局部损失的传递结论不能替代原始赋值估计。

## 确认存在且在源码中带证明的定理

- `Formalism/SharpRestriction/GrowthBounds/LogarithmicSums.lean`：`AuxBlock8.Pf.stmtF` 由 `stmtEF`、`stmtF_of_stmtEF` 组合。
- `Formalism/SharpRestriction/GrowthBounds/LogarithmicSums/RemainingCountingStatement.lean`：`stmtEF_of` 合并六组最终估计，采用共同最大阈值；`remainingCountingStatement_of_restStar` 明确选择常数 `C1=max(C0,3,2*K.dl1+Ce+1,4*K.dl2)`，然后 `C=C1+1`。
- `Formalism/SharpRestriction/GrowthBounds/SmallOrderPrimes.lean`：`Conclusion₂` 的六个分量，`KudlaFamilyStatement` 的准确假设。
- `Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean`：`link_of_family_theorem`、`linkG_at_core`、`linkG_at_of`。
- `Formalism/LocalToGlobal/GlobalTheory/LossRequirementsOfSmallShares.lean`：从 `LinkG` 经 `loss_setting_family` 到损失结论。

## 量词与边界

`stmtF` 的类型是：给定家族、常数及局部数据，**假设** `AdmF` 后，推出 `ConclusionOnFamily`。不应改写为对所有未受限真实家族无条件成立。

`admitted` 的十二个分量中，`adm6`、`adm7` 含独立的局部形式群 `LPprime` 赋值下界。其他还有 `ArchimedeanSignatureMatching`、`unitBoundAtTwistedPlaces`、`admG1` 和参数窗口等必要输入。真实家族如何满足这些条件仍应逐项核查。

## 本轮独立证明的内容

- 六组最终估计的共同阈值最大值法；
- 正的局部误差倍率及衰减函数 `delta(x)=x^(-eps/2)`；
- 明确的统一计数常数和逐项支配；
- `0<=g_j(p)<=4|T|a/p` 导致的加权素数总增益界；
- 若另有 `Conclusion1` 的亏量比较，可把增益界用于局部素数和的明确上界。单项增益界不能单独推出亏量比较。

此版本是证明链的核查与条件性装配，不是黎曼猜想独立完整证明。GitHub 文稿与本地 PDF 的新增章节详略有所区别，不宣称二者逐字节一致。
