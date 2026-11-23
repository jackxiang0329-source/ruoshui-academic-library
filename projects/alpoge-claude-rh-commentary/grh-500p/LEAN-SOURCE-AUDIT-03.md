# 第十五批（2026-11-23）固定 Lean 原始源码与纸面数学审计

源码固定基准：`leanprover-community/riemann-hypothesis` 的 `original` 分支提交
`40e56bab026552e089d7afcfeff08d2defb9c005`。
本批继续依靠 GitHub 读取此提交的实际 `.lean` 文件、类型、调用链与证明正文，没有运行原 Lean kernel，也没有把 2178 页 PDF 叙述冒充源码证明。用户数学讲义工程中的重构仍为中文 TeX。

## 1. 完成的数学内容与精确限制

| 新章 | 实质性纸面证明 | 尚未关闭的真实条件 |
| --- | --- | --- |
| 62 — 局部对数导数 | 证明有限重数零点的 `f'/f - Σmρ/(s-ρ)` 可去奇性、高阶极点归一化抵消、复分析 Cauchy 导数传递、主字符 `(s-1)L(s,χ0)` 消极点的正确负号 | `landau_local3` 给出的零点数与正则部分幅度、`lfunction_polynomial_growth`、`DHLocal` 主非主同时统一常数尚未独立验证 |
| 63 — DHIneqF 类型与多重数 | 真实 `s0=1+η` 与 `s1=1+η+i Imρ`、四套局部 Z/m、带重数 Multiset.erase 一份例外零；证明 `Re(s-ζ)>η`、`Re(1/w)>0`、任意阶极点配对上界 `j(1-β)/η^{j+1}` | 四族 `dhAssemble`、`dhfPoles`、`dhfNormArith` 复杂校正，全部常数以及真正 `DHIneqF` 尚需核实 |
| 64 — DHHyper | 从 `χ` 周期和与 Abel 尾界、Dirichlet 双曲线和、两条条件收敛级数，**独立证明** `Σ_{y<n≤x}(1*χ)(n)/n ≤ |L(1,χ)| log(x/y)+400M(1+log y)/√y`（非主二次字符）；逐素数幂证明 `Λ(n)(χ0+χ)(n)≤2 log n (1*χ)(n)` | `DHPrime` 仍需 `lfunction_one_le_of_siegel_zero`、高阶导数主项与因子 `k!` 的余项估计，不由 `DHHyper` 直接推出 |

关键变量防混淆：第63章 `η` 是源类型里的任意局部移位参数 `0<η≤2/25`，**不等于**第49章终端零权里的 `min(1,(1-β*)log M)`。主特征原始源码使用 `LFunctionTrivChar₁` 清除 `s=1` 极点；局部零点有限集来自围绕 `26/25+it`、半径 `4/25` 的圆盘，评估只在更小半径 `1/25`。源 `DHCauchy` 的基础半径为 `r`，零集半径 `r/3`，估计半径 `r/12`。

## 2. 原始 Lean 路径与固定 Git blob SHA

下表如未另注，完整共同路径前缀为
`src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/`。

| 文件 | 固定 blob SHA | 源码事实 |
| --- | --- | --- |
| `PNTDHSt.lean` | `141872758ce4b4347718a5517f115d7034b88716` | `DHCauchy`、`DHLocal` 真实类型：零点计数/重数、半径与高阶对数导数 |
| `PNTDHCauchy.lean` | `6d76918e0262f09bed1bef7b141836898f736bb9` | `deuring_heilbronn_cauchy : DHCauchy`，直接调用 `landau_local3` 与可去奇性、Cauchy 导数 |
| `PNTDHLocal.lean` | `a2dbefd3419db88f5d8d6d4c0bbd692e927e2837` | `deuring_heilbronn_local : DHCauchy → DHLocal`，分 `dhl_triv`、`dhl_nontriv`，使用 `K=max 10400 (52*C0)` 与 `C=150(log K+2)` |
| `LandauLocal3.lean` | `1da9f4d2d083d8d1b5dee8ecca6f4fdc0e8c7de9` | `landau_local3 : LandauLocal3`，自身调用 `exists_localZeroExpansion_of_bound`；因此 Landau 输入须继续向这一引理上溯 |
| `PNTDHIneqF.lean` | `a2c6d171166646f351ca98b8873dee8b1ad6d21f` | `deuring_heilbronn_inequality : DHIneqFOf`，四套局部零点 `hL M 1 0`、`hL M χ1 0`、`hL M χ (Imρ)`、`hL M (χχ1)(Imρ)`，再作多重数零点与条件删项 |
| `PNTDHIneqFA.lean` | `cc6c4dfdafe5ba0af849183b8b4d1bd5db6f916d` | `norm_inv_pow_sub_inv_pow_le`、`dhfPoles`：高阶主极点和例外零的配对及不匹配时的 `8^j` |
| `PNTDHIneqB.lean` | `2aed5b109ac54d2dfd6766c83bc9c736d7c64990` | `dhPair`、`dhAssemble`、`dhFam_re`、`dhFamPow` 及最后的条件算术归并 |
| `DHFinish2Of.lean` | `c22676665e421256b004db6847e94fc45e8693e9` | `DHIneqF`、`DHHyper`、`DHPrime`、`DHPrimeOf := DHHyper → DHPrime` 类型 |
| `PNTDHPrimeA.lean` | `f2997d0aae7e9f487a7aca326ef811424c4e1b55` | `dhpr_C_bounds`、`dhpr_zetaMul_prime_pow`、`dhpr_coef_le`、`lfunction_one_le_of_siegel_zero` |
| `PNTDHHyper.lean` | `baf8b9ee2f690180da1bd2a7f4b4b0110f708ca2` | `deuring_heilbronn_hypergeometric : DHHyper`，证明确实选择统一常数 `400` |
| `PNTDHPrime.lean` | `36282a6bea7ecc5c5881df11931e19a229d944db` | `deuring_heilbronn_prime_sum : DHPrimeOf`，调用 `lfunction_one_le_of_siegel_zero`、`dhpr_partial` 与 `dhpr_main` 等 |

注意：此前根据名称猜测的 `PNTDHPrimeSum.lean` 并不存在。实际源路径是 `PNTDHPrime.lean`。该修正已纳入未来源码路径检查。

## 3. 第64章独立估计的逐项核算

以 `a(n)=(1*χ)(n)`、`F(x)=Σ_{n≤x}a(n)/n`、`h=floor√x`，使用
`Σ_{ab≤x}χ(b)/(ab)` 的双曲线分拆：
`F(x)=Σ_{a≤h}Sχ(x/a)/a + Σ_{b≤h}χ(b)/b(H_floor(x/b)-H_h)`。
由非主周期和 `|Σ_{n≤u}χ(n)|≤M` 得
`|Sχ(u)-L(1,χ)|≤2M/u` 和
`|Tχ(u)-T∞|≤2M(log u+1)/u`。
由 `h≥√x/2` 与
`|H_floor v-log v-γ_E|≤4/v` 得
`F(x)=L(1,χ)log x+γ_E L(1,χ)-T∞+E(x)`，
`|E(x)|≤25M(1+log x)/√x`。
差分 `x≥y≥1` 时，`(1+log x)/√x≤2(1+log y)/√y`，
于是误差至多 `75M(1+log y)/√y`，**有裕量地满足源所需常数400**。

这给出的是独立数学证明（不等于原 Lean 里的 `Hyp.diff_bound` 逐行转写），但已达到 `DHHyper` 所需的实际数学数值强度。

## 4. 下一阶段不可跳过的深层前提

1. `exists_localZeroExpansion_of_bound` 的 Landau 局部计数、重数与解析正则化具体证明。
2. 逐式核对 `dhfPoles` 的全部二元逻辑分支，尤其 `χ=χ1`、`χ=1` 时的多重数一次删项，证明剩余 `8^j` 界。
3. `PNTDHPrime.lean` 中 `lfunction_one_le_of_siegel_zero` 的统一常数及高阶导数微分、素数和积分、尾项转换，最终才可将 `DHHyper` 接入 `DHPrime`。
4. 全部导入闭包、形式化 kernel replay、全稿纸面独立证明都未完成。

**结论：本批完成了更多可独立审核的局部数学步骤，尤其是 `DHHyper` 数学定理；还不能称为 `DHIneqF`、`DHPrime` 或 GRH 已完成。**
