# v0.113 对应表、符号与常数核查

固定原始 Lean 提交：7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。目标为源定理的纸面重构，不冒充 Lean 内核已重放。

| Lean 定理 | 源文件（以下均相对 src/） | 附录定位 | 差异及状态 |
|---|---|---|---|
| AN.psi_le_three、AN.sum_vM_le | Formalism/SizeWindowBrackets/ChainSlopeWindows/LipschitzWeightAndMinimum.lean | 引理 1 前半 | 采用二的幂累加替换源 Chebyshev.psi_le；保留系数 3，独立证明 |
| AN.norm_primVal_le、AN.norm_coef_le | 同上 | 第4节首段 | 有限陪集平均及乘积；不使用实际 Artin 识别 |
| LogFactorialMertensBounds.mertens_upper、mertens_lower | Formalism/ZetaNonvanishing/GzLipschitz.lean | 引理 1 后半 | 阶乘恒等式与积分比较；仅需 t≥1 |
| AN.deriv_char、derivative_integral_all | LipschitzWeightAndMinimum.lean（同上完整路径） | 定理 1 | 常数改为 4；保留复系数及 log(max(y,z))+|\ell| 项 |
| zetaPrimeSumErrorLipschitz | Formalism/ZetaNonvanishing/GzLipschitz.lean | 定理 1 主特征部分 | 仅替代 y,z≥1 的搬移界；原源还含 y≥1/2 的增长界，不标记为全命题闭合 |
| AN.lip_char、AN.lip_triv_le、AN.lip_triv、lipschitz_weight_all | LipschitzWeightAndMinimum.lean（同上完整路径） | 定理 2 | 正部 Lipschitz、主特征两非负量之差；覆盖 a/w<1 |
| thinChoice_host | Development/AutomorphicArithmetic/CharacterBoxes/ThinChoice.lean | 本轮只审上游 | 依赖 QH.thin、QH.small_zeros、realClass、oddQS_le、hbox；未证明 |
| boundedTw_key、boundedTw | Development/AutomorphicArithmetic/CharacterBoxes/BoundedTw.lean | 本轮只审上游 | 依赖 TwistForm、导子支撑及 PairGood.bounds；未证明 |

源 blob：LipschitzWeightAndMinimum.lean 4012be2d32b5475bb420d1cd8da4aa1ebb4c6e6b；GzLipschitz.lean 339c28ebcbab310534b0ce757997b432184edeeb；ThinChoice.lean 00b6f5fe9348e1d26ef97b7cdcc16ada3a38b489；BoundedTw.lean 69e88858735720bd60454c30c64d6380e216613f。

## 参数表与符号表（仅本附录及接口）

| 符号 | 定义/范围 | 统一性及误差 |
|---|---|---|
| Λ(n) | von Mangoldt 函数 | 非负；与 Level Λ 按上下文区分 |
| Ψ(t) | Σ_{n≤t} Λ(n)，t≥0 | ≤3t，绝对常数 |
| A(t) | Σ_{n≤t} Λ(n)/n，t≥1 | -1-log 2≤A(t)-log t≤3 |
| v(n) | 形式本原值或任意模≤1的复序列 | 对群阶、导子一致 |
| ℓ | 任意固定复数 | 搬移中保留模；权函数差中严格抵消 |
| γ | Euler 常数 | 0≤γ≤1 |
| Cd | 统一搬移常数 | 4，与宿主、字符、导子、尺度无关 |
| a,w,w' | 正实数 | 权差界 3a/min(w,w')·|w-w'|；无需 a/w≥1 |
| M,Ko,CE | 固定 Level 和族的既有输入 | A1=9+|Ko|+|M|(8+|Ko|)+4|CE|；x≥max(3,(|M|A1)^4) |
| ε | 正实数 | 上一轮尺寸阈值 26^(8/(3ε)) 和 (1+4o)^(1/ε) 仍须同时满足 |

常数替换仅用于 DerivInt，不替代任何薄尺度、补集或几何存在性假设。原始 Lean 定理名称与路径须在最终全图审计时再用内核导出验证。
