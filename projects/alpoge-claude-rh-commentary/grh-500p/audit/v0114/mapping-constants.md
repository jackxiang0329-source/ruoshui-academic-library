# v0.114 Lean—中文证明映射、常数及未决义务

固定源：7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。以下路径相对 src/Development/AutomorphicArithmetic/；全部为本轮实际读取的源码。证明定位为 thin_pair.tex。

| 源定理或定义 | 文件及 blob SHA | 纸面对应与差异 |
|---|---|---|
| QH.small_zeros、noExc_one、noExc_level | MeanSquareBounds/SmallZeros.lean；181f5dee248928e109c200108f64da26ec04d21a | 定理1，有限集合取最小半径，含空族；经典非消失引文保留 |
| QH.int_thin、thin_integral、thin_ptw | MeanSquareBounds/IntThin.lean；2f4793c5f745dd1d955aedd4702e9b46b231b5cb | 定理2，统一尾积分，额外明示可测性（实际素数阶梯函数满足）；不声称 Lean 全命题等价 |
| QH.g_integral | MeanSquareBounds/GIntegral.lean；2aec6ab92f2444079d849f50b20ec83a37343728 | 引理1、2；在实际 psi_thin 前件下，直接闭合两种特征的积分识别，不独立复刻原源使用的 Siegel–Walfisz 全域结论 |
| QH.thin | MeanSquareBounds/Thin.lean；d322f531dc42b40bee2cddc76f83f53a2f592ba6 | 第3节末；条件式闭合，psi_thin 的实际供给未证 |
| QH.psi_thin、pt_zero_free、pt_zero_sum | MeanSquareBounds/PsiThin.lean；9e669a084dd244d41a04f1b9f46ad13cd0b3426c | 直接依赖 zFRDirichlet、explicitFormula_closed、zerosWindow_closed；未重构 |
| QH.log_exp_product_bounds | MeanSquareBounds/pairEx.lean；0020840fcf9b97e9e6e834c591e8516b9875e003 | 引理3，Y≥8eM |
| QH.kappa4、kappa4_loglog | MeanSquareBounds/Kappa4Loglog.lean；e7f65342e957fa42936e7d8223888312a8967462 | 引理4，仅闭合对数吸收；tail_contour 等前件未证 |
| QH.pair_share、share_of_bad | MeanSquareBounds/PairShare.lean；712579c16be75074705a2c5c00f69e2f5d835cf9 | 第4节末，组合选择；stage1/2 未证 |
| QH.pair_exists | MeanSquareBounds/PairExists.lean；7e63fdeda04264253733059bf951a4c1635cebaa | 同上，仅非空选择部分；Rows 与同余构造另计 |
| PairGood、PairEx | CharacterBoxes/PairGood.lean；68d04b506355e999c0f6020ee066c4967c1e6939 | 量词及接口核验，尚非完整证明 |

## 常数与量词
- 有限导子 c0=min({1}∪{rχ})：仅依赖固定 N0；不可用于无限增长的导子族。
- 固定 ε,c,C,A,d>0；a=39/100，b=61/100；b/3=1/5+1/300，a/3=13/100，13/100−1/8=1/200。
- V0=x^(ε/3)/2；取 x^(ε/3)≥4，2A(log x)^2≤x^(ε/300)，K=a^(-1)(4/c)^(3/a)Γ(3/a)，4CK≤exp((c/16)x^(13ε/100))，x^(ε/200)≥16d/c。共同阈值先于 y、λ、F。
- R(u) 为减主项后的 von Mangoldt 和；δχ 仅在本原主特征（模1）取1。积分前件由实际 psi_thin 供给而不是 GRH。
- Q_j=8M exp(Y^(ε/5)+jY^(ε/5)(log Y)^2)，j∈{0,1}，Y≥8eM。log Q_j 的下界 Y^(ε/6)，上界 3Y^(ε/5)(log Y)^2。
- kappa4 对数吸收余量 4−200ε>0（ε<1/52）；需要先证明 1000 log log Q+D 的盒估计。
- PairEx 量词：固定 M>0、0<ε<1/52、A≥1；存在 Y1；对每个 Y≥Y1，存在同一 q,d；对全部固定基特征、三个非零扭曲、全部诱导本原特征及 y∈[Y,Y^A] 成立。不允许 y 后置选择 q,d。
- PairGood.bounds 的平方根误差指数 1/2+ε/2；boundedTw 才放宽为 1/2+ε。两者不可混淆。PairGood.boxes 的右端实部边界是 1−1/400，而非 1/2。

## 文献实际核对
NIST DLMF 25.15(i) 非主特征整函数；25.15.9 非主特征 L(1,χ) 非零；25.15.2 Euler 乘积；5.2.1 Gamma 积分；25.2.4 ζ Laurent 展开及 25.2.5 Stieltjes 常数定义。精确链接见正文。其余深层估计本轮未作已核实的文献替换。
