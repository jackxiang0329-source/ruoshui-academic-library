# 第二十批：PNT 近远模数拼接、Abel 核与相对素数计数的 Lean 数学重构审计

日期：2026-11-24。
原始源代码固定基线：`leanprover-community/riemann-hypothesis` 仓库提交 `40e56bab026552e089d7afcfeff08d2defb9c005`。
已从用户连接的 GitHub 直接读取原始 Lean 实际文件，按源文件的实参/常数/定理接口写出新增第81—85章，并更新 README/STATUS/结构检查。
**重要：这是独立中文 LaTeX 纸面推导，不代表本项目运行了 Lean kernel，也不代表任何新结论无条件解出了 RH/Dirichlet GRH。**

## 原始 Lean 文件与固定 blob SHA

以下文件均位于
`src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/`：

| 源文件 | SHA | 对照的真实引理 |
| --- | --- | --- |
| `PNTRangeA.lean` | `91acb9e608ae0b94882fe181ddb0917d86335d99` | `rangeA_far_term`、`rangeA_excZeros_empty/single`、`rangeA_one_char`、`psi_relative_near_range : PsiRelA` |
| `PNTGlue.lean` | `6e6f6f96c860d401ccd24925673095ad549357e3` | `glue_aux`、`glue_ranges : GlueOf` |
| `PNTPiB.lean` | `3f24fc150b92e14b5652485035ed10ac6709ac40` | `abel_log`、`Fm_parts`、`abel_core`，精确误差 `5DX/logX+40√X` |
| `PNTPiA.lean` | `d3e687208d938c05f6374a308ea2c6e308278eb1` | `abs_piAP_sub_le`、`abs_psiAP_sub_le`、`mainPsi_sum_none/some`，素数幂余项 `4√X logX` |
| `PNTPiC.lean` | `3ddbaa0ff2ded4ac263218a357635abb952b0a0f` | `main_lower`、`exp_sum_le_min_exponent`、`small_terms`、`pi_core`，相对误差和常数 `5632` |
| `PrimeCountOfPsi.lean` | `b9de07b020e092a99735799208f2762dabf0551c` | `prime_count_of_psi : PiOf`，真实最终常数 `min(c/2,c²/2)`、`10|A|+5632 exp(2d)/cη`、`max(2C0,16)` |
| `PNTSharpA.lean` | `4812f86521edb4cd661fddfe170845b906c99a4b` | `sharp_cpow_sub_one`、`differenced_kernel_bound`、`sharp_kernel` |
| `PNTSharpB.lean` | `d1f77ac690fc1ae72999e456ad62a22951fbf989` | `sharp_schi_div`、`sharp_identity`、`sharp_term`、`sharp_arith` |
| `PNTSharp.lean` | `4fa407ec47f5348055b71503b37df41bc7c6efde` | `sharp_zero_term`、`sharp_log_term`、`differenced_explicit_formula : SharpenS` |
| `PNTBAsm.lean` | `4ff480d42f552af6a4839a0cdfa65a4b388d2d8b` | `psi_relative_far_range : PsiRelBOf`，所需大模数分支原始装配 |
| `PNTExplMain.lean` | `4301e193ef02436917a5de235623f7d0f8ffd871` | `smoothed_explicit_formula : ExplicitS`，仍需进一步追溯 `exm_core`、`ex_box`、避零矩形等 |
| `PNTFinal.lean` | `616aec99297d346eb1570dc53468c5e9bf79886c` | `pnt_progressions_relative_weak_holds` 的实际全链收尾 |

上述哈希为目标源码的 Git blob SHA，不是本稿 TeX 文件 SHA。

## 第81章：近模数（Near range）的独立量化重证

输入：原 `PsiChiBound` 的非主/主字符带例外零公式、`etaOf_lower(1)`、`zFRDirichlet` 近域唯一性。
- 原始 `rangeA_far_term`：对 β≥1/2、β 不在 `InRegion(cZ,M)`，若 `logM≤cA √log y`、`cA≤cZ`，得 `y^β/β≤2y exp(−√log y/2)`，并证明该衰减不是直接由 β<1 获得。
- 原始 `eOf M` 优先选择近域例外零；三种字符分支全部明确枚举，用空例外集或单点例外集调用 `PsiChiBound`。
- 取 `cA=min(c/4,cZ)`、`d=min(c/2,2/5)`、`A=(|C|+2)/cη`；利用 `cZ≤1/20` 和 `etaM≥cη/M` 严格补上 `M²` 及不可有效常数的相对误差消去。
- 结论为 `PsiRelA` 的完整**条件式**数学归约，尚未独立重证源 `PsiChiBound` 与 `etaOf_lower`。

## 第82章：PNTGlue 的精确无缝合并

若近范围 `logM≤cA√logy` 有 `S≤A y etaM exp(−c√logy)`，远范围反向严格不等式有 `S≤A' y etaM exp(−c'logy/logM)`，两种情形完全互补。
统一 `d=min(c,c')`、`A*=max(A,0)+max(A',0)`，在阈值 `C0 logM log(logM+2)≤logy` 下得到
`S≤A*y etaM (exp(−d logy/logM)+exp(−d√logy))`。
本章无新解析前提，但不能自行宣称远范围 `PsiRelB` 的更深 `num_main/ExplicitS` 已完成。

## 第83章：PNTPiB.abel_core 的完整两段积分计算

对 `0≤c_n≤Λ(n)`、`K∈[0,1]`、`|θ|≤1`、`β∈[1/2,1]`、`X≥16`，
假设 `|Ψ_c(t)−K(t−θt^β/β)|≤D t` 仅在 `t∈[√X,X]`。
- 全区间 Abel 分步公式 `∑c_n/logn = Ψ(X)/logX + ∫₂ˣ Ψ(t)/(tlog²t)dt`。
- 低段 `[2,√X]` 从经典 Chebyshev `ψ(t)≤6t` 与 `|F(t)|≤3t` 推出积分 `≤36(√X−2)`。
- 高段 `[√X,X]` 利用 `logt≥logX/2`，积分 `≤4DX/logX`；终点误差再付 `DX/logX`。
- 主项端点 `|F(2)/log2|≤12`、`|Li₂(2^β)|≤4`，恢复 `5DX/logX+40√X`。
- 最后强调 `∑Λ(n)/logn` 与真正 `π(X;M,b)` 的区别，素数幂修正额外 `4√X logX`。
这里的 `Li₂(x)=∫₂ˣdt/logt` 对所有 `x>1` 以有向积分定义；`2^β<2` 时不能以 `x≥2` 的域误写。

## 第84章：PNTPiC 的完整相对误差数学归约

证明 `main_lower`：只要
`θ≤0` 或 `etaM≤(1−β)logM`，
`Li₂(X)−θLi₂(X^β) ≥ X etaM/(2logX)`。
严格证明
`d=min(c/2,c²/2)` 对双指数的共同支配。
另外独立证明 `small_terms`：
`L≥16ℓ≥0`、
`etaM≥cη e^(−ℓ)`、
`φ≤e^ℓ` 时，
`44e^(L/2)L≤[5632 exp(2d)/cη] exp(−√(dL)) e^L etaM/(2L φ)`。
主要初等支撑：
`√(dL)≤2d+L/8`，
`L²≤64exp(L/4)`，
`2ℓ≤L/8`。
结合第83章 Abel 和第 PNTPiA 素数幂修正，获得
`|π−Mmain| ≤(10A+5632 exp(2d)/cη) (exp(−dL/ℓ)+exp(−√(dL))) Mmain`。
精确保留 $ϕ(M)$ 的分母、`θ∈[-1,1]` 与 β 的范围。
更深字符正交 `mainPsi_sum_some` 和 `etaOf_lower` 仍须后续逐证明义务审计。

## 第85章：PNTSharp 的真正差分核、算术区间与 4-20-4

独立证明 `F(t)=[(t^(ρ−1)−1)/(ρ−1)]+t^(−1)−1` 的导数
`F'(t)=(t^ρ−1)/t²`。
以 `|t^ρ−1|≤|ρ|(t−1)` 和 `F(1)=0`
得到 `|(1+δ)/δ × [(1+δ)^(ρ−1)−1]/(ρ−1) −1|≤2δ|ρ|`；
因此每个零点的差分残差至多 `2δ y^(Reρ)`，没有虚假的 `1/|ρ−1|`。
对 `u=(1+δ)y`，算术段严格是 `(y,u]`，尾项加权 `≤(δy+1)log(2y)`；主字符对数残差 `≤δy`。
双端平滑显式公式误差 `E` 导致总控制
`4 y E/δ +20δ y Σρ mρ y^(Reρ−1)+4(δy+1)log(2y)`，
即原 `SharpenS` 的完全数学归约。

## 第86章：PNTPiA 算术叶引理的独立证明

- 直接对照 §PNTPiA.lean§ Git blob §d3e687208d938c05f6374a308ea2c6e308278eb1§；在本稿第86章从素数幂分解独立证明 §0≤P*(X;M,b)−π(X;M,b)≤4√X log X§。事实上 §X≥4§ 时先按每个 §p≤√X§ 的 §k≥2§ 数量估计，得到更强的 §≤√X logX/(2log2)§；§X<4§ 时左边恰为零。
- 对任何 §gcd(b,M)=1§，由有限单位群角色正交 §Σχ χ(b^(−1))χ(n)=φ(M)·1_{n≡b}§（非单位上所有 Dirichlet 角色为零），逐项证明 §φ(M)ψ(X;M,b)=Σχ χ(b^(−1))ψχ(X)§。
- 保留 §eOf M§ 近域优先、§χ₁^2=1§、§χ₁(b)∈{±1}§，推出 §Σχ χ(b^(-1)) mainPsi(e,χ,t)=t−θt^β/β§，从而严格得 §abs_psiAP_sub_le§，用于第84章 §pi_core§。
- 这两条先前需要外接的算术输入已经有数学叶证明；但对应 Lean 的具体范畴实例和 proof term 尚未由本稿重新编译。

## 余留证明义务与质量结论

本批完成上面的五项**有明确输入的数学归约**；不得据此宣称 `PNTFinal` 的解析链从零闭合。具体仍缺：
1. `PNTExplMain` 的 `ex_choose`、`ex_box`、`exm_core`、矩形避零与水平边控制的全部逐源书面证明；
2. `PNTBAsm` 所使用 `num_main`、`one_char`、`sum_excW` 等零点权重转移及远范围数值阈值完整审计；
3. `PNTPiA` 字符正交与素数幂余项的源声明逐步骤核验；
4. 上游 `SiegelLower`、`NoZeroComplex`、`TwoReal`、`zero_count_first/second` 等深层证明以及 RH/Dirichlet GRH 全局主链；
5. 本项目真正的 Lean kernel replay、TeX 编译及 PDF 实际页数需依赖真实成功执行，静态检查不替代。

本批新增第81—86章（6章），独立 TeX 子工程累计第19—86章（68章）。前1—18章不在当前入口。
