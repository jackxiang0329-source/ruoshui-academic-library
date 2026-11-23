# 第十七批 Lean 源码对应与数学闭合审计 — LandauLocal3、DHLocal、DHIneqF

日期：2026-11-23。原始形式化固定基准仍为 `leanprover-community/riemann-hypothesis` 的 `original` 分支提交 `40e56bab026552e089d7afcfeff08d2defb9c005`。本批直接读取并逐式对照了下列真实 Lean 源文件：没有执行 Lean build / kernel replay，没有把数学证明的“纸面独立重证”误写成“与所有 Lean tactics 逐行同义”。

## 1. 本批真正闭合的三项数学接口

| 新章 | 证明结果与常数 | 前提／地位 |
| --- | --- | --- |
| 第67章 `LandauLocal3` / `DHCauchy` | 对 `|f(z)|≤B|f(z0)|`、`B≥1`、`r>0`，按真实重数 `ν=Σmρ≤log B/log2`；在 `|s−z0|≤r/6` 且 `f(s)≠0` 时 `|f'/f−Σmρ/(s−ρ)|≤72log B/r` | 从局部有限因式分解、最大模、解析对数、Schwarz 引理和 Cauchy 导数估计完整证明；经典复分析，不用 RH/GRH |
| 第68章 `DHLocalOf`：`DHCauchy→DHLocal` | 取 `z_t=26/25+it`、圆盘半径 `12/25`；选择 `K=10400`、`C_L=150(log10400+2)`，对任意模数/字符/高度得有限真实零点重数、`Reρ<1` 及 `C_L log(M(|t|+2)) 25^k` 的统一高阶校正界 | 独立证明非主 L 的周期 Abel 增长、主 L 消极点后的 ζ Euler 求和增长、在 `Re z_t=26/25` 中心的 `1/26` 逆界；**明确引用经典 Dirichlet L 函数的 `Re s≥1` 无零线**，这不是 GRH |
| 第69章 `DHIneqFOf`：`DHPos→DHLocal→DHDom→DHIneqF` | 四族重数零点多重集保留单份例外零删除；`C_I=8C_L+1`；证明 `ReΣ1/w≤2δ/η²+C_I log(MT)*25` 与任意 `j≥1` 的完整范数上界 | 第61章 `DHPos`、`DHDom` 及本批第68章 `DHLocal` 在上述经典零线下的数学归约；完成有限多重集归并，不表示最终强化推斥已经完成 |

**特别强调：** 第68章用基本的周期 Abel 求和独立得非主字符在 `Re s≥1/2` 的增长 `|L(s,χ)|≤2M(1+|s|)`；主特征以 `F_M(s)=(s−1)L(s,χ0)`，由 `ζ(s)=s/(s−1)−s∫_1∞{t}t^(−s−1)dt` 和有限 Euler 因子得 `|F_M(s)|≤4M(1+|s|)²`。这里的 `K=10400` 是依照这两项更明确的纸面界自行选出的有效常数；原始 Lean 从 `lfunction_polynomial_growth` 得 `K=max(10400,52C0)`，不应宣称机器证明实际选择了同样的单一固定值。

## 2. 最核心的源文件锚定

| 原始路径（前缀见下） | Git blob SHA | 源文件中已核对的内容 |
| --- | --- | --- |
| `ExceptionalZeroBounds/ExistsLocalZeroExpansionOfBound.lean` | `a95faae8258fd82450a38db69439d2b9a7f71055` | L49—179：真实零点阶数、分解 `f=∏(z−ρ)^m*h`、`2^ν≤B`、`logDerivBoundOnBall`、`72logB/r` |
| `ZeroFreeRegion/ZetaLogDerivativeBounds/LogDerivBound.lean` | `e98ad58ef3892d5ac70615d087b334d884c20388` | `zflb_exists_log`、`logDerivBoundOnBall`：Borel–Carathéodory 归约、半径 `3R/4`、Cauchy 半径 `R/4`、常数 `24logB/R` |
| `JacobiCharacterSums/PNTDHLocalA.lean` | `35793903b7ae43c181c2804661675169d7d021cc` | 主支 `dhl_triv_growth`、有限 Euler 因子、`dhl_log` |
| `JacobiCharacterSums/PNTDHLocalB.lean` | `7059e844c59414c45266db7b5df492de8748c5cd` | `dhl_core`、`dhl_inv`、`dhl_nontriv` 与 `DHLocalAt` 的真实量词、圆盘 |
| `JacobiCharacterSums/PNTDHLocal.lean` | `a2dbefd3419db88f5d8d6d4c0bbd692e927e2837` | `dhl_triv`、`dhl_triv_iter`、`deuring_heilbronn_local : DHLocalOf`，原始常数 `K=max(10400,52C0)` |
| `JacobiCharacterSums/PNTDHIneqF.lean` | `a2c6d171166646f351ca98b8873dee8b1ad6d21f` | L12—226：`deuring_heilbronn_inequality : DHIneqFOf`，取 `C=8CL+1`，四族局部集合、`dhAssemble`、`dhFlat`、`dhfPoles`、`dhfNormArith` |
| `JacobiCharacterSums/PNTDHIneqFA.lean` | `cc6c4dfdafe5ba0af849183b8b4d1bd5db6f916d` | `dhfShiftPoleN`，匹配时 `jδ/η^(j+1)`；不匹配时 `|Imρ|≥1/8` 贡献 `8^j` |
| `JacobiCharacterSums/PNTDHIneqB.lean` | `2aed5b109ac54d2dfd6766c83bc9c736d7c64990` | 多重集 `dhFam`、`dhPair`、`dhAssemble` 的真实有限算术结构 |
| `JacobiCharacterSums/DHFinish2Of.lean` | `c22676665e421256b004db6847e94fc45e8693e9` | `DHIneqF` 的所有量词以及 `DHIneqFOf := DHPos → DHLocal → DHDom → DHIneqF` |

公共源路径前缀：`src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/`；前两个例外在 `src/Formalism/LandauZeroFreeBounds/ExceptionalZeroBounds/` 和 `src/Formalism/ZeroFreeRegion/ZetaLogDerivativeBounds/`。

## 3. 一份零点为何只删一份：对照真实 Lean

当 `χ=χ₁` 且 `β∈Z₃`，第三族删一份 `s₁−β`；当 `χ=1` 且 `β∈Z₄`，第四族删一份。由于 `χ₁≠1`，两种情况不同时发生。若有匹配的例外零，按高阶倒数配对 `|(s−1)^(-j)−(s−β)^(-j)|≤j(1−β)/η^(j+1)`；若没有匹配而出现一个主极点，源圆盘几何 `19/20≤β<1` 与圆盘半径 `4/25` 强迫 `|Imρ|≥1/8`，于是剩下的主极点至多 `8^j`。

第一阶实部预算来自 `DHPos`，且前两族所有剩余点满足 `Re(1/w)>0`，可以丢弃非负贡献。高阶复范数预算来自 `DHDom`，**不能将这两个预算混作同一个实部不等式**。统一误差来自四次 `DHLocal`：`log(M(|t|+2))≤2log(MT)`，故四族误差 `≤8CL log(MT)25^(j−1)`；再吸收 `8^j≤log(MT)25^j` 得最终 `C_I=8CL+1`。

## 4. 需要后续独立审核的事项

1. 虽然 `DHTuran2`（第60章）、`DHPos/DHDom`（第61章）、`DHHyper`（第64章）、`DHPrime`（第65章）、`DHLocal`（第67—68章）、`DHIneqF`（第69章）现在均有本稿纸面数学推导，**还必须独立重构 `deuring_heilbronn_finish_turan` 由这三大接口得 `B=3` 的精确常数与量词**，不能仅凭箭头关系宣告得到 Deuring–Heilbronn 定理。
2. 源代码固定 SHA 和关键数学命题已核对，但逐命令 Lean tactics、隐式 instance 和全导入闭包尚未完成本项目的 S2/S3 验证；外部研究者已公开报告原始 Lean 的独立机器核验，这属于原作者形式化工作，不是本项目独立复跑。
3. 更大尺度的局部整体谱、自守表示、Theta、伽罗瓦实现、上同调联合窗口与最终 RH/Dirichlet GRH 正文依赖仍须单独归档核对，不能用成功推导一条解析 Deuring–Heilbronn 子链代替整份证明。
4. 只有 GitHub Actions 实际成功并出现可访问的 PDF artifact 才能报告编译完成及页数；之前 Actions 作业失败且无正常步骤记录。

**本批真实结论：基于经典线边界定理的 LandauLocal3、DHLocal、DHIneqF 数学接口已可逐式审阅；最终强化零点推斥和全稿人类可读证明仍未完成。**
