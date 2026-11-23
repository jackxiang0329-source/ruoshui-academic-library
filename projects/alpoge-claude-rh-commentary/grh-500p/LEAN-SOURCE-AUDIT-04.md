# 第十六批严格审计：DHPrime 完整条件合成、Jensen 局部计数及外部 Lean 核验

日期：2026-11-23。项目采用真实 Lean 源码固定基线：`leanprover-community/riemann-hypothesis` 的 `original` 分支，提交 `40e56bab026552e089d7afcfeff08d2defb9c005`。此处的“数学独立重构”指中文纸面证明，不是原创发现了一个和 Alpöge–Claude 形式化成果相互独立的 RH/GRH 大定理。

## 必须首先纠正项目的目标表述

2026-11-20 Levent Alpöge 宣布了 RH 与 Dirichlet L 函数版 GRH 的 Lean 形式化。**2026-11-21—23 多位研究者公开报告通过了相当充分的独立机器核验**，这一事实不同于早期“尚无人核验”的报道，也不同于“本工作稿自己已执行 Lean”。

权威可追踪资料（链接及观察时间）：

- Michael Rubinstein（滑铁卢大学）个人页面：https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ 。其 2026-11-23 页面说明：175,187 个模块全部编译；五个主要定理仅使用 `propext`、`Classical.choice`、`Quot.sound`；Lean kernel 对全部模块重放接受；独立 Rust kernel nanoda 对主定理依赖声明核验通过。这些是**对原形式化**的外部独立检查，并非本项目作出的结论。
- Rubinstein 的核验详情与 SHA：https://mrubinst.github.io/grh-lean-verification/ 。原始发行分卷、归档哈希、依赖库、axiom 审计、全部模块 replay 和 nanoda 的过程都附有记录。
- Andrew Sutherland（MIT）截至 2026-11-23 14:35 UTC 的验证页：https://math.mit.edu/~drew/grh/ 。该页记录 Lean 默认 kernel、paranoid kernel、nanoda、con-leche、lean4lean、Comparator 等多种核查的成功与部分仍在运行的额外检查；不可把“部分附加运行尚在进行”混同“此前已经完成的核验失败”。
- 社区原始保存与声明：https://github.com/leanprover-community/riemann-hypothesis 。`original` 分支保留初始公开版；`Main.lean` 中的五个顶层定理对应 Mathlib 的 RH 与所有 Dirichlet 字符 L 函数右半临界带无零，及其对称形式。
- Rubinstein 于 2026-11-22 更新的 **265 页英文人类可读工作稿**：其首页在上述 Waterloo 页面。该稿作者明确指出主不等式 (M) 尚归约到 13 项编号假设，未在该篇解读中一一完成证明。因此 `Lean 正式验证` 与 `这份265页人类可读解释已经独立写完` **不是同一命题**。

因此本项目目标应精确表述为：**从已获外部独立机器核验的原 Lean 成果出发，重构便于人工审读的中文数学证明，并独立质检各段推导及来源**。这种文字稿何时完成不可能仅从章节数推算；更不能许诺所有尚未展开的自动形式化证明必定可在约500页全部严谨压缩。

此外，术语 `GRH` 在此仅指**Dirichlet L 函数广义黎曼猜想**，不自动涵盖所有自守 L 函数、Hasse–Weil L 函数或 Langlands 范畴的广义猜想。

## 本批新增第65章：DHPrime 真正的数学闭合

### 已直接读取并锚定的 Lean 文件

均为固定 `original` 版本，除另注外共同路径前缀是：
`src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/`。

| 文件 | Git blob SHA | 源码职责 |
| --- | --- | --- |
| `DHFinish2Of.lean` | `c22676665e421256b004db6847e94fc45e8693e9` | `DHPrime` 类型：全部模数 M、二次非主字符、实零 β、σ∈(1,2]、k≥0；目标三项误差，且 `DHPrimeOf := DHHyper → DHPrime` |
| `PNTDHPrime.lean` | `36282a6bea7ecc5c5881df11931e19a229d944db` | `deuring_heilbronn_prime_sum : DHPrimeOf`；内部 `dhpr_partial` 的对数块积分与 `dhpr_arith` 常数吸收 |
| `PNTDHPrimeA.lean` | `f2997d0aae7e9f487a7aca326ef811424c4e1b55` | `lfunction_one_le_of_siegel_zero` 从 `lfunction_deriv_near_one` 得 `|L(1,χ)| ≤ C δ log²(3M)`，以及正素数权重的逐素数幂比较 |
| `PNTDHHyper.lean` | `baf8b9ee2f690180da1bd2a7f4b4b0110f708ca2` | 上一批第64章已独立证明 `DHHyper` 所需 400 误差 |
| `TailMertens.lean` | `dee7e7a236eca86925997dd26d3d8618ed517023` | `tail_mertens_psi` 与 `tail_mertens`；第65章补出 `ΣΛ(n)/n ≤20log x` 的初等完整证明 |
| `LDerivNearOne.lean` | `776bf51be8f7e768ee9d338b23205247e4753d67` | `lfunction_deriv_near_one : LDerivNearOne`，证明给出统一见证 `76*exp(3/2)`；第51章的导数上界已在纸面用 Cauchy 圆独立推导 |

第65章直接从三项标准或已证明输入推出真实 `DHPrime` 类型的数学不等式：
对于 `ℓ=log(3M)`，`δ=1−β`，`λ=σ−1∈(0,1]`、`k≥0`，
`S_k(σ)=(-1)^k (Dχ0^(k)+Dχ^(k))(σ)/k!` 满足

`S_k(σ) ≤ C* δ ℓ² (k+2)²/λ^(k+2) + (C*ℓ)^(k+1)/k! + C* (k+2)ℓ²/(M λ^(k+1))`。

证明分四段：

1. 用第51章 Cauchy 导数界证明 `A=|L(1,χ)|≤C_D δ ℓ²`；这与第51章用 Siegel **下界**推出零点距离**下界**的方向不同。
2. 从 Chebyshev 二项式计数、素数幂展开 `ψ(x)≤5x`、Abel 求和，推出 `Σ_{n≤x} Λ(n)/n≤20log x`（`x≥2`）。
3. 用 `a=1*χ≥0` 及 `Λcχ≤2(log n)a(n)`，取 `v0=ceil(8log M)`，低段付 `40v0^(k+1)`；高段 `e^v<n≤e^(v+1)` 以 `DHHyper` 控制为 `2(v+1)^(k+1)e^(−λv)[A+400 M(v+1)e^(−v/2)]`。
4. 两条离散 Gamma 估计分别处理主项和尾项，得到 `2 e² A (k+1)!/λ^(k+2)` 及 `128 e^(9/4) CH M e^(−v0/4)(k+1)!/λ^(k+1)`。利用 `e^(−v0/4)≤M^(−2)`、`v0≤9ℓ`，以统一常数 `C*≥max(360,2e²C_D,128e^(9/4)CH,1)` 吸收全部三项。

**数学地位：本稿已独立证明标准输入下的 `DHPrime` 数学结论（且三项标准输入也各有本稿纸面证明）。但未把每一 Lean tactic 逐命令翻译。**

## 本批新增第66章：Landau 局部重数上界独立证明

| 固定源码 | Git blob SHA | 作用 |
| --- | --- | --- |
| `PNTDHCauchy.lean` | `6d76918e0262f09bed1bef7b141836898f736bb9` | `deuring_heilbronn_cauchy : DHCauchy`，向 `landau_local3` 索取有限零集、重数及正则部分上界 |
| `LandauLocal3.lean` | `1da9f4d2d083d8d1b5dee8ecca6f4fdc0e8c7de9` | `landau_local3 : LandauLocal3` 直接由 `exists_localZeroExpansion_of_bound` 得 |
| `ExistsLocalZeroExpansionOfBound.lean` | `a95faae8258fd82450a38db69439d2b9a7f71055` | 局部零点数、真实重数、去极点正则化的联合接口 |

第66章以 `f` 在半径 `r` 圆盘全纯、`|f(z)|≤B|f(z0)|` 为前提，严格按真实零点阶数计入 Jensen 公式；令积分半径从下方趋于 `2r/3`，得到 `Σ_{|ρ−z0|≤r/3}m(ρ)≤log B/log2`。这条重数计数叶引理已经独立完整证明。

**仍未完成的输入**：`landau_local3` 同时要求去极点正则部分 `|H|≤72 log B/r` 等信息；仅有 Jensen 零点计数并不能推出这条对数导数幅度预算。第62、63章的 `DHLocal`、`DHIneqF` 仍未作为一个整体完成。

## 当前形式化和人工文字稿的严格界限

| 核验对象 | 2026-11-23 状态 |
| --- | --- |
| Alpöge–Claude 原版 RH/Dirichlet GRH 形式化 | **有多个独立团队报告完整编译、Lean kernel replay、额外独立检查器核验成功**；本项目引用公开记录，不冒充本地复跑 |
| 本项目第65章 `DHPrime` 数学不等式 | 独立中文纸面推导已写出，仍需其他研究者复核排版和推导 |
| 本项目第66章 Jensen 零点数 | 独立中文纸面推导已写出；正则部分幅度尚未闭合 |
| 本项目剩余 `DHIneqF`、自守谱与共同宿主、前18章合订 | 未完成系统独立纸面重构 |
| 本项目完整 500 页可独立阅读论文、成功的 XeLaTeX PDF | 尚未完成 |
| 本项目本地 Lean build、axiom audit、kernel replay | 未执行，不得借用别人的核验结果当本工程的执行结果 |

**工期回答**：对于这个项目最终的人类可读、全部关键证明义务独立闭合的成果，当前无法给出有数学依据的预计完成时间。以“已关闭依赖节点的真实清单”而非页数、章节数或批次数作为进度标准。
