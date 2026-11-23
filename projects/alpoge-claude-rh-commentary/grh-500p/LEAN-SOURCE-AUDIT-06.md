# 第十八批 Lean 源码与纸面数学审计：终端强化 Deuring–Heilbronn（B=3）

日期：2026-11-23。所对照的**原始源码基准**为
[leanprover-community/riemann-hypothesis 的 original 分支](https://github.com/leanprover-community/riemann-hypothesis/tree/original)，固定提交
`40e56bab026552e089d7afcfeff08d2defb9c005`。
本批直接打开真实 `.lean` 文件并抄录数学声明中的量词、常数及源文件层次；所完成的数学推导仍须独立同行逐式审核，不声称自己已重新执行 Lean kernel。

## A. 源文件 SHA 与准确职责

以下 `JacobiCharacterSums/` 文件均位于
`src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/`。

| 固定原始 Lean 文件 | Git blob SHA | 原始类型或构件 |
| --- | --- | --- |
| `JacobiCharacterSums/PNTDHBSt.lean` | `7466805c5bbd5a7d1aa2693973b04051939151fe` | `DeuringHeilbronnMB`：先存在 `c0,c1,c2>0` 和整数 `B`，随后全称模数、字符、例外零、其余零点；最终强推斥与 `(log MT)^B` |
| `JacobiCharacterSums/DHFinish2Of.lean` | `c22676665e421256b004db6847e94fc45e8693e9` | `DHTuran2`、`DHIneqF`、`DHPrime` 的真实类型和 `DHFinish2Of := DHTuran2 → DHIneqF → DHPrime → DeuringHeilbronnMB` |
| `JacobiCharacterSums/DeuringHeilbronnFinishTuran.lean` | `11352304975f13f21f84b86ee32063f2a9e2e32e` | 源 `deuring_heilbronn_finish_turan`，L14–150；明确选择 `B=3`，取得 `excBound(1/2)`、`DHF.region_gap`，由 `TuranPowerSumBounds.core2` 结束证明 |
| `JacobiCharacterSums/ExistsPowerSumLowerBound.lean` | `d70aa884be2df30cbaa6829a58e38e5f638706ad` | 有限范数幂和近/远项分拆 `exists_power_sum_lower_bound`；`turan_lb`；`fact_bound`；`log_sq_bound` |
| `JacobiCharacterSums/TwentyFiveMulSmallConstant.lean` | `b54ed2fd0dd4dc547a8e8b452e251b3d462d70b5` | `rr`、`eps`、`th`、`kap`、`c0`、`E0`、`j0`、`GG`、`K0` 的精确定义；`final_step` 中 `8^j≥(j+1)^3` |
| `JacobiCharacterSums/UbTerms.lean` | `85262dec9bb343729d3dd3163fff124e4b3c6db4` | `lb_part`、`x_part`、`far_part`、`ub_terms`：一项指数下界与五项上界的显式常数吸收 |
| `JacobiCharacterSums/NormUSum.lean` | `94b2687432ee54b172e9d6a7bffe1cf5f84c4323` | `norm_u_sum`，`core2`：先 `u=η/w`，再 `m=ceil(th*K)`，最后 `8^j≤E0G(j+1)^2` 矛盾 |
| `JacobiCharacterSums/PNTDHFinishA.lean` | `51ab923cb9362826c51d9509c32437232a687df1` | 辅助的“实部正幂和”`near_far` 与另一条 `final_contra`；**这不是本批采用的 `core2` 实际最后路径**，本批以 `NormUSum` 为准 |
| `JacobiCharacterSums/PNTDHFinishB.lean` | `e3bf51fc084d66f6fde85ebff1f0ebbea5283ccb` | `u_disc`、`u_sum_re`，也包含另一路 `DHF.core`；`NormUSum` 只直接利用其中的圆盘恒等式 |
| `JacobiCharacterSums/PNTDHFinish.lean` | `a863d39c1105b1752a3832c30e4a61555f918495` | `DHF.region_gap`（依赖 `zFRDirichlet`），及旧的 `deuring_heilbronn_finish` 组合 |
| `JacobiCharacterSums/PNTDHB.lean` | `96eaf0e7239e3768fa6627f3ead6c1e2805d0abf` | `deuring_heilbronn_lossy` 实际将本批终端定理与 `turan_power_sum_bound`、`deuring_heilbronn_inequality`、`deuring_heilbronn_prime_sum` 接起来 |
| `LandauZeroFreeBounds/LogDerivRegionChiOf.lean` | `282c7417f72a6e98cca2ead361b08f23fbea0dee` | `ExcBound`：对任意 ε>0 先存在 c>0，随后任何非主二次字符实零 β 满足 `β≤1−c q^(−ε)` |
| `LandauZeroFreeBounds/Statement.lean` | `a090de92b0ef66f98ad1ef8fb3a65e3c8aa4cc25` | `ZFRDirichlet`：窄零域内实二次零点单一、简单并独占，不是 GRH 的临界线断言 |
| `LandauZeroFreeBounds/NoZeroComplex.lean` | `b8c132fbe9a43bd99443274dc757e14b3debdbde` | `zFRDirichlet` 的原 theorem |

上表最后一项也已在固定原始分支直接读取源文件并记录 Git blob SHA；其分析性证明链仍须在后续批次逐数学义务展开。

## B. 第70章：终端量词和常数

定义
`R=16exp(a+1)`、`ε=1/R`、`θ=1/(2logR)`、`D=log max(CT,1)`、
`κ=θ ε²/[a(D+1)]`、`c0=1/(25R)`、
`E0=exp(aD/ε²)`、`j0=1+a/ε²`。
`G=[8CP/cZ+4/cZ+32CP/cS] c1 exp(j0 logR)+1+R+R²`，
`K*=E0G/θ`，
`c1=min(cZ/4,1/20)`，
`c2=min(κ/(25CF),θ/(2e CP R), cZ/[2(|K*|+1)])`。
证明三者严格为正且与模数、字符和零点参数无关。

**数值提示**：`E0` 对 `CT=1600,a=1` 远超普通浮点动态范围，所以任何数值回归必须用对数比较或精确代数计算；`overflow` 不构成数学错误或数值验证成功。

## C. 第71章：有限截断全部纸面展开

独立证明半平面圆盘映射：
`Re w≥η>0` 使 `u=η/w` 满足 `|u|²≤Re u`；`w=2η` 变成 `u=1/2`。
对近项 `|u|≥ε`，设其个数为 `n`，最大模为 `r∈[1/2,1]`，
将近项除以 `r` 使用第60章有限 Turán 定理，
得到指数长度下界。
远项满足 `|u|^j≤ε^(j−2) Re u`（`j≥2`）。
完整结论：
`2^(−j)[n/(CT(m+n))]^(a n) ≤ |Σu_i^j|+ε^(j−2)Σ Re u_i`，
`m+1≤j≤m+an` 且 `nε²≤ΣRe u_i`。

另独立证明
`exp(−a m−a n D)≤[n/(CT(m+n))]^(a n)`，
`x^j/(j−1)!≤j(e x/j)^j`，
`log²(3M)≤32√M`。
这三项分别对应原源码 `turan_lb`、`fact_bound`、`log_sq_bound`。

## D. 第72章：完整重证 NormUSum.core2 的五项预算

在 `L≥1`、`0≤ℓ≤2L`、`λ>0`、`η≥cZ/(2L)`、
`η≤1/(25R)`、`ηL<c2 K`、
`ℓ²/M≤32λ/cS`、`λL³=c1exp(−K)`、
`K>K*` 下，
利用第一阶和得到
`S=ΣRe(η/w_i)≤1+κK`。
选 `m=ceil(θK)`，
有限 Turán 见证满足
`θK<j≤2θK+j0`。
完整指数下界：
`1/[E0(R/8)^j]≤|Σu_i^j|+ε^(j−2)S`。

对 `j≥1`，高阶倒数幂和五类误差逐项乘以 `η^j`：
1. 例外零 L 值项 `≤(8CP/cZ)(j+1)^2 λL³`；
2. 阶乘项 `≤(j+1)^2/R^j`，用 `j>θK` 和 `2e CP c2 R≤θ`；
3. 有限模数项 `≤(32CP/cS)(j+1)^2 λL³`；
4. 极点配对项 `≤(4/cZ)(j+1)^2 λL³`；
5. 局部正则项 `≤R(j+1)^2/R^j`，用 `25η≤1/R` 和 `25CF c2≤κ`。

远项 `ε^(j−2)S≤R²(j+1)^2/R^j`。
`j≤2θK+j0` 又使
`λL³=c1exp(−K)≤c1exp(j0logR)/R^j`。
最终
`8^j≤E0G(j+1)^2`，但
`j>θK>E0G` 与
`8^j≥(j+1)^3` 矛盾。
这是一条完整的**条件式数学不相容证明**，逐一展示所有条件，没有以源文件名称代替论证。

## E. 第73章：零点条件真正接入，B=3

给定主定理全部前件，记
`L=log(MT)≥1`、`ℓ=log(3M)≤2L`、
`λ=1−β>0`、`η=1−Reρ≥cZ/(2L)>0`。
反设结论失败，则
`ηL<c2 log(c1/(λL³))=c2 K`，
结合 `ηL≥cZ/2` 与 `2c2(|K*|+1)≤cZ`，
强制 `K>K*`。
利用 `excBound(1/2)`：
`λ≥cS/√M`，
加 `log²(3M)≤32√M` 得
`ℓ²/M≤32λ/cS`。
又由 `c1≤1/20`、`L≥1`、`ℓ≤2L` 得
`β≥19/20`、`β≥1−1/ℓ`。
`η≤c0≤1/25` 保证
`Reρ≥24/25>22/25`、`1<1+η≤2`。
于是第69章在移位 `η`
生成有限 `w_i`，
第65章 `DHPrime` 在 `σ=1+η`
逐项补齐高阶范数预算；
全部前件恰好接入第72章矛盾。
终端得到
`1−Reρ ≥ [c2/log(MT)] log{ c1/[(1−β)log³(MT)] }`。

**准确的工作状态**：强化 Deuring–Heilbronn `B=3` 的**数学归约**已写出完整纸面证明，使用清楚列明的经典 Dirichlet 零域唯一性、Siegel 异常零下界及已重构的中间数学接口。其未被升级为“原 Lean 全源码逐 tactic 等价”。尤其 `zFRDirichlet`、`excBound` 的叶级中文证明、`ZeroSum` 等后继主链仍有巨大未闭合工作。完整 RH/Dirichlet GRH 的**本项目中文人工可读证明**仍未完成。

## F. 编译与外部机器核验的区别

本项目第70—73章及审计直接写入 GitHub；测试脚本仅作数学一致性检查，不构成正式证明。
GitHub Actions 是否真正完成 XeLaTeX 需以**实际成功作业和 PDF artifact** 为准，不凭静态测试推测。
对原 Alpöge–Claude 形式化，已有 Rubinstein/Waterloo、Sutherland/MIT 等独立核验者公开报告通过完整 Lean 编译、kernel replay 和独立 checker；这些核验**不等于本中文 TeX 文稿已得到机器形式化认证**。

验收下一阶段应优先：
- 固定源码追踪 `zFRDirichlet`、`excBound` 的全部分析叶节点及外部引用；
- 从 `DeuringHeilbronnMB` 和 `LogDensityM` 到 `ZeroSum`、`PNTFinal` 的逐证明义务重构；
- 逐个进行已上传章节的人工数学反例测试、引用及编译复核；
- 对齐未合订的前1—18章，最终汇总为可审计的完整中文著作。

本批新增 **第70—73章，共4章**，独立 XeLaTeX 子工程累计 **第19—73章，共55章**。不得将其错记为完成500页或独立证明GRH。
