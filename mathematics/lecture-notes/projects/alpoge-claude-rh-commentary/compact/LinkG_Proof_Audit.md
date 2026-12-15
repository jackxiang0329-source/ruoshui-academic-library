# 实际局部格亏量：Lean 依赖链核查（85页增订版）

## 定理链

1. `GrowthBounds/PlaneCountTheoremWithConstants.lean` 中 `linkG_at_of`：
   `AuxBlock8.Conclusion0/1/2`、`AuxBlock8.admG1`、`NuDef`、`LatTied`、`LatticeLengthsAtPlace`、`ParametersFill`、`ServedGIdx`、`SvBound`、`NuServed` 等，推出 `LinkG_at(X,K,4*abs(C)+1,bo)`。
2. `GlobalTheoremInputs.lean` 定义 `LinkG_at`，其中第三分量给出真实格增益与局部素数和的比较，而非由预算自动生成。
3. `PowFourLtCeilThresholdPrime.lean` 中 `ask_at` 证明奇指数求和与实际冯·曼戈尔特类和相同；`loss_bound_at` 用 `PtH.fills` 的标签、增益和 tau 同一性，将 `LinkG_at` 的第三分量搬运到 `LD`。
4. 同文件的 `lossHyp_at` 调用 `unitRule_at`、`side_at`、`served_le`、`high_gt`、`nonserved_zero`、`loss_bound_at`，组装 `ParametersHyp`。
5. 同文件的 `Ga_at` 和 `IO_at` 使用 `sum_places`、零延拓、支撑条件，将有限处和转回实际全局增益与分母指标；地方权重不能未经证明就替换为普通分歧指数。
6. `LossRequirementsOfSmallShares.lean` 的 `loss_setting_family` 证明 `PrimeClassLossHypotheses`；`losses_of_small_share_weight` 联合 `joint_discriminant_eventually` 得到实际家族的带权重条件的损失上界。

## 已在短篇讲义中独立可核算的部分

- 有限奇次幂求和按筛选指标重写；
- 标签单射诱导的有限和换元；
- 在真实局部格比较成立时，服务素数的局部亏量搬运；
- 有限处按残余素数分组的抽象加权求和恒等式；
- 起始尺度取有限最大值、预算常数传递。

## 尚须独立重证的核心输入

最上游的 `AuxBlock8.Conclusion1` 对实际 theta/格映射的局部不等式与 `LinkHyps` 的逐条实现，仍需顺 Lean 源码审查。当前证明 `loss_bound_at` 的接口正确，不等于已独立证明 `AuxBlock8.Conclusion1`，也不等于主不等式 (M) 闭合。

## 源码定位

- [GlobalTheoremInputs.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/SharpRestriction/GlobalTheoremInputs.lean)
- [PlaneCountTheoremWithConstants.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean)
- [PowFourLtCeilThresholdPrime.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/GlobalTheory/PowFourLtCeilThresholdPrime.lean)
- [LossRequirementsOfSmallShares.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/GlobalTheory/LossRequirementsOfSmallShares.lean)
