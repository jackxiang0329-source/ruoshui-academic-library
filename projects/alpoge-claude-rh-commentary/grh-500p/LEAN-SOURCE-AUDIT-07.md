# 第十九批：固定 Lean 源码逐义审计——ExcBound、ZFRDirichlet、LogDensityM 与 ZeroSum

日期：**2026-11-24**。用户目标：以原始已公开 Lean 成果为精确语义基准，继续大量推进完整可独立数学阅读的中文证明，所有文本与测试脚本直接提交 GitHub，不在本地交付文件。原始基线仍固定为 `leanprover-community/riemann-hypothesis` 的 `original` 分支、提交 `40e56bab026552e089d7afcfeff08d2defb9c005`；本批使用 GitHub 连接工具**重新读取了真实原源码**。底层原始 Lean kernel 重放、完整 XeLaTeX 编译与纸面同行审查，均不能由这些源码阅读、文件提交或有限测试替代。

## 原始源码逐文件定位（重新读取）

| 源文件（路径后缀） | Git blob SHA | 数学职责 |
| --- | --- | --- |
| `LandauZeroFreeBounds/ExceptionalZeroBounds/ExcBoundOf.lean` | `e56e8a338a9cc0bd1e7119440dd4ab9dda7a37f7` | `exceptional_zero_bound_of : ExcBoundOf`，从 `SiegelLower`、`LDerivNearOne` 经两种 β 情况推出任意 ε>0 的 `1−β≥cε q^(−ε)` |
| `LandauZeroFreeBounds/SiegelWalfiszAP.lean` | `3864a4b20dfe9db1f6f5b7223e275526e996b94e` | `SiegelLower` 的真正声明：`L(1,χ)` 的非有效幂次下界 |
| `LandauZeroFreeBounds/LogDerivRegionChiOf.lean` | `282c7417f72a6e98cca2ead361b08f23fbea0dee` | `LDerivNearOne`、`ExcBound` 和 `ExcBoundOf` 等 Prop 类型 |
| `LandauZeroFreeBounds/SiegelWalfiszAPOfSiegelLower.lean` | `7f597a8d5c9c8f1969835cb63bd14a77e857a750` | 原 `excBound_of_siegelLower` / `excBound` 的真实调用 |
| `LandauZeroFreeBounds/Statement.lean` | `a090de92b0ef66f98ad1ef8fb3a65e3c8aa4cc25` | `InRegion` / `IsLZero` / `ZFRDirichlet` 的严格定义 |
| `LandauZeroFreeBounds/NoZeroComplexOf.lean` | `fe15c4fd77fdf6aae9463410d336d7474df5b2b3` | 六输入 `ZFRDirichletOf` 的精确 Prop，包含大/小高度、非实、同/异二次字符两种互斥 |
| `LandauZeroFreeBounds/ExceptionalZeroBounds/ZFRDirichletOf.lean` | `013d1bfadfd8fab50d27e35434f8f54348401138` | 原 `zeroFreeRegionExceptionalZeroOfBounds`；选择所有常数的 min，证明简单唯一实例外零 |
| `LandauZeroFreeBounds/NoZeroComplex.lean` | `b8c132fbe9a43bd99443274dc757e14b3debdbde` | 原 `zFRDirichlet` 的具体装配，显示 `localZeros`、`realLargeT`、`realSmallT`、`twoReal` 的依赖 |
| `GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/DeuringHeilbronnM.lean` | `c88517739b211c9cb0da65b0f6bc59611f809901` | `eOf` 优先选择近域例外零；`etaOf`，`excW`，`LogDensityM`，`ZeroSum` 的真实 Prop |
| `GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTDHBSt.lean` | `7466805c5bbd5a7d1aa2693973b04051939151fe` | `ZeroSumOfB := LogDensityM → DeuringHeilbronnMB → ZeroSum` |
| `GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTZSumB.lean` | `d23a92d81ccbe2c6a7a1da9ab8fc918399439e28` | `density_norm`、`ell_bounds`，零密度指数归一化和两个对数尺度比较 |
| `GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTZSum.lean` | `cdc892744a760f3089f81d17be4df6bbac3024e3` | `pow_mul_exp_neg_le_of_large_Y`、`sum_zero_multiplicity_le_two_mul_of_separated`、`zeroSum_core`，最深层有限分层总和 |
| `GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTZSumL.lean` | `2d1438deccaebf79100398eddc33ad8a9b8e3627` | `pow_absorb` 和 `zero_sum_bound_lossy : ZeroSumOfB`，例外零 θ 的全部分支及对数幂吸收 |
| `GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTDens.lean` | `6c089dac8798bf070c82de5cc4661b89ac26159a` | `Dens.log_density_bound` 的实际构造，仍依赖源 `zero_count_first` / `zero_count_second` |
| `GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTFinal.lean` | `616aec99297d346eb1570dc53468c5e9bf79886c` | 最终 `pnt_progressions_relative_weak_holds` 把 `zero_sum_bound_lossy` 送入 `psi_relative_far_range` |

所有源文件均在指定 `original` 分支读取；本稿的纸面证明与原 Lean 的数学声明相匹配，但**不是逐个 tactic 和 kernel proof term 的验证副本**。

## 本次新增第74—80章：数学成果与界限

### 第74章：ExcBoundOf 的完整条件式证明

固定 ε>0，从 `SiegelLower(ε/3)` 得 `a>0`，从 `LDerivNearOne` 得统一导数常数 `CD`；取
`K=log 3+3/ε`，`C=max(CD,1)`，`c=min(1/K,a/(C K²))>0`。
对实零 β，分为
- `β≤1−1/log(3q)`：`1−β≥1/log(3q)≥c q^(−ε)`；
- `β>1−1/log(3q)`：积分导数给 `|L(1,χ)|≤CD log²(3q)(1−β)`，与 Siegel 下界 `|L(1,χ)|≥a q^(−ε/3)` 比较得到 `1−β≥c q^(−ε)`。

**边界**：第74章完成的是 `SiegelLower → LDerivNearOne → ExcBound` 的真实量词蕴涵，不是独立重新证明 `SiegelLower`；即使 c 写成 min 的公式，仍继承 Siegel 常数的不可有效性。对 ε=1/2 正确恢复第73章使用的 `1−β≥cS/√q`。

### 第75章：ZFRDirichletOf 的完整条件式证明

取 `c=min(cζ,cN,cL,cS,c2,1/2)>0`。区域 `InRegion c` 随 c 增大变宽，因此更小 c 的区域在六种输入区域之内。按序排除：
1. 主字符零：由 `TrivZeros` 转成 ζ 零，再由 ζ 的经典 `ZeroFreeRegion` 排除；
2. `χ²≠1`：由 `NoZeroComplex` 排除；
3. `χ²=1,χ≠1` 但高度大：由 `RealLargeT` 排除；
4. 小高度实二次零由 `RealSmallT` 强迫虚部零、导数非零、同字符零点唯一；
5. 对另外字符的候选例外零由 `TwoReal` 排除。

源声明 **比“没有零点”弱**：它允许同一个非主实二次字符在窄域有**一个简单实零**，不可误写为 GRH 或“窄域无零”。

**边界**：输入 `NoZeroComplex`、`RealLargeT`、`RealSmallT`、`TwoReal` 等深层解析零域定理，尚须逐层纸面展开；第75章只完成真正六输入归并。

### 第76章：零密度指数归一化和指数吸收

从 `LogDensityM` 的
`#S≤C(MT)^{A(1−σ)} log^B(MT)`，
对 `v≥0` 取
`σ=max(1/2,1−v/log(MT))`，
归一化 `a=max(A,1)≥1`、`b=max(B,0)≥0`、`C0=max(C,1)≥1`，得到
`#S≤C0 exp(av) log^b(MT)`。
特别检查非空集合时 C>0 的必要性。
另从 `M≥8,A1≥1` 得
`2≤log M≤log(M(M^A1+3))≤(A1+2)log M`，
并独立证明
`log Y≥(2N/c) ℓ log(ℓ+2) ⇒ ℓ^N exp(−c logY/(2ℓ))≤1`。

### 第77章：带真实重数的 2RK 分隔计数

对每个字符按 `floor(Imρ)` 划为单位整数格；每格真实重数总和 ≤ K。偶数格与奇数格分别代表元高度至少相距1，各自的代表元总数至多 R。严格得到
`ΣχΣρ mχ(ρ)≤2RK`。
不遗漏 `R≥0,K≥0`、代表元唯一性以及真实重数，而不是把密度定理误用到非分隔的所有零点。

### 第78章：ZeroSum 的例外零 θ 外层选择

直接遵守 `eOf` 的近域优先规则，记 `ηM=1` 或 `min(1,(1−β)log M)`。
依次处理无例外零、例外零在近域外、近域内且 `c1≤λℓ`、近域内 `λℓ<c1≤λℓ^N`、最后真正困难 `λℓ^N<c1` 的五个子情形。
困难情形选
`θ=λℓ^N/c1∈(0,1)`；
在 `DeuringHeilbronnMB` 作用下得
`c2 log(1/θ)≤ℓ(1−Reρ)`，
且所有情形均有
`η0 θ≤ηM ℓ^N`。
结合第76章吸收得到 `ZeroSum` 目标常数。

### 第79章：每层零点点态指数预算的完整证明

重新证明 `PNTZSum.lean` 真实私有引理 `pow_mul_exp_neg_le_of_large_Y`：
`L^(b+1) exp(−w Y/L) ≤ (A1+2)^(b+1) exp(−(a+log2)(n−1)) θ exp(−cY/log M)`。
详细为 `wY/L` 分配：
- 层号成本不超过 `(3/4)wg(a+1)`；
- 例外 θ 成本不超过 `(3/4)wg(2/c2)`；
- 对数幂成本不超过 `(3/4)wg(4(b+1)/cZ)`；
- 最后共用衰减 `cY/logM≤(1/4)wμ`；
其中 `g=log(logM+2)≥log4>4/3`，`μ=Y/((A1+2)logM)`。
四项求和完成无漏洞的指数预算。

### 第80章：完整的 zeroSum_core 层次重证

先用第75章 ZFR 唯一性和 `IsExcPair` 的额外门槛
`1−β<1/[8log M]`
确保所有近域零点是被 `excW` **恰好扣除的一份简单零**。
远域零点定义
`wρ=L(1−Reρ)>cZ`、
`k(ρ)=ceil(wρ)−1`，
满足 `0≤k<ceil L`、
`k<wρ≤k+1`。
对每层：
- `density_norm` 给分隔数上界 `Rk=C exp(a(k+1))L^b`；
- 局部单位高度重数界给 `Kk=|C1|L`；
- 第77章给带重数总和 `≤2 RkKk`；
- 第79章给单点指数权重 `≤(A1+2)^(b+1) exp(−(a+log2)k) θ exp(−cY/logM)/L^(b+1)`；
- 相乘严格抵消 `L^(b+1)`，剩余 `2^(−k)`；求有限几何和不超过2。
最后得到源 `zeroSum_core` 的完整定量结论
`4|C1| C exp(a+a cZ/2)(A1+2)^(b+1) θ exp(−cY/logM)`。

因此相对于第十八批，本批**已经把原来保留为未展开依赖的 `zeroSum_core` 深层分层数值部分也独立展开**。第78章和第80章合起来覆盖 `ZeroSumOfB` 的数学证明链（**以前置定理 LogDensityM、DeuringHeilbronnMB、zFRDirichlet 及局部重数估计为输入**）。

## 当前必须继续追溯的深层证明义务

- `SiegelLower` 的证明来源：`FinalSiegel.lean` 及其更深的产品 L 函数、函数值与零点论证；第74章未独立重证此经典深层结果。
- `ZFRDirichlet` 的六个输入：尤其 `NoZeroComplex`、`RealLargeT`、`RealSmallT`、`TwoReal` 的实际正性/局部零点分析；第75章仅做真实六输入归并。
- `LogDensityM` 的叶子 `zero_count_first` 和 `zero_count_second`；第76章没有假装证明深层密度。
- `PNTFinal` 链还必须把 `ExplicitS`、`SharpenS`、`PsiRelB`、`PsiRelA` 与 `prime_count_of_psi` 衔接，并继续审核更上层的全局谱/Theta/上同调和 Frobenius 结构。
- 已写中文数学推导需同行审阅、公式交叉引用和实际 XeLaTeX 产物核查；**本项目的 Lean kernel replay 未执行**。原形式化已有公开的外部独立核验记录，这不证明我们的纸面稿同样经过正式机器检查。

**本批新增第74—80章，共七章；独立工程累计第19—80章，共62章。** 前1—18章仍未合订；不能报告“已完成500页”或给出没有依据的GRH完成日期。
