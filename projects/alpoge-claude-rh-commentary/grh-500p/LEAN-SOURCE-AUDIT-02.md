# 第十四批：固定 Lean 源码审计 02 — 检测、Turán、正性与支配

日期：2026-11-23。代码基准：`leanprover-community/riemann-hypothesis` 的 `original` 分支固定提交
`40e56bab026552e089d7afcfeff08d2defb9c005`。直接只从 GitHub 读取下述源文件的实际文本；并没有克隆或运行全量 Lean 工程、没有执行 kernel replay 或 `#print axioms`。

## 本次纠正两种此前混用的“严格重构”状态

第1—12批主要按用户提供的 2178 页 PDF 作纸面数学重构；第13批部分 Lean 声明达到 **S1：已核对固定源码**。第14批继续补充 S1，并对有限参数定义、`mco` 与 Möbius 因子对、Turán 幂和、`DHPos` / `DHDom` 的数学结论分别给出**可独立检查的纸面证明**。这比单纯引用 Lean theorem 名称更强，但仍**不能等同于整个工程 S2 逐语义翻译或 S3 编译认证**。

### A. 检测接口及真实路径

| 固定源码文件 | blob SHA | 直接核验到的定义或 theorem |
| --- | --- | --- |
| `PNTDensSt.lean` | `8cd0f709cb85f52b9edd56c2a09eb3bb47512119` | L12—18：`qd=ceil(MT)`，`pYd=qd^3`，`pJd=8*(Nat.log 2 qd+1)`，`pNd=2^pJd`；`Detect1` 是非主 `j<J`、`1/(2J)`；`Detect0` 是主 `i<2,j<J+1`、`c/((J+1) log q)` |
| `CountZDefs.lean` | `3969c470a932b535ac5318bbd06ad59b39b6ce37` | `mco(Y,N,n)` 的实际有限因子对定义与前第52章的 `a(n)` 完全同义；对应数学证明新写入第59章 |
| `OneSubTwoCpowLower.lean` | `29ddc423297fba43e7a6b8b0c497115408c6ed88` | L59：真正的 `zero_detection_first : Detect0`（之前错误猜测的 `ZeroDetectionFirst.lean` 路径不存在）；直接取 `zFRDirichlet`，构造 `c=c0/24`、`q0=ceil(96/c0)`，并使用 `principal_zeta_bound` 和 `eta_partial_sums` |
| `ZeroDetectionSecond.lean` | `9f50b85aefbb8905beba26c0de4eeee9c25f1fe8` | L16：`zero_detection_second : Detect1`；使用非主周期部分和、`mollifier_identity` 与 dyadic sum |
| `ZeroCountFirst.lean` | `a3961f0e3496a6f11adc01eac51c0b5540b4a02d` | L90：`zero_count_first : Count0`，数值吸收依赖 `87880000/c² * (log q)^7 ≤ sqrt q`、`q≥512` 等 |
| `SecondBlockCount.lean` | `79cfc153e655dd07942eb11f133e93fe668a6d3c` | L87：`zero_count_second : Count1`，依赖 `971882496*(log q)^5 ≤ sqrt q`、`q≥256` 等 |

`q^8≤N≤256q^8`、`2Y N≤q^12 (q≥512)` 均在第59章给出完整初等证明。主支截断 `N` 或 `2N`，所以仍然必须区分三个共同系数家族。第55章仅用抽象“大阈值”完成纸面计数，与源 Lean 的以上实际巨大常数**尚未逐行一致**。

### B. Turán 有限幂和：实质性纸面闭合

| 固定源码 | blob SHA | 实际关系 |
| --- | --- | --- |
| `Turan2Main.lean` | `49577c8404c7e69f1f239e66d7824d3da06ec2f8` | L29：对 `n≥1, m≥0, |z_i|≤1` 且至少一项单位模，有 `m<k≤m+n` 及 `(n/[1600(m+n)])^n ≤ |sum_i z_i^k|` |
| `TuranPowerSumBound.lean` | `79d8e1d1ff3aed78dc910a5fa4c4904969faee6c` | L12：`turan_power_sum_bound : DHTuran2`，以 `C=1600, A=1` 和 `T2.turan2Main` 构造 |
| `DHFinish2Of.lean` | `c22676665e421256b004db6847e94fc45e8693e9` | `DHTuran2` 的真实 type，接入 `DHFinish2Of := DHTuran2 → DHIneqF → DHPrime → DeuringHeilbronnMB` |

**第60章独立完整证明**这条有限维 Turán 不等式，而不是只接受源码结论：先在宽度 `2r` 的区间对各 `log|ρ-a_i|` 积分，得到乘积下界 `(r/e)^n`；再以有限基本对称式展开把分母有理函数控制在短幂和 `P_{m+1},...,P_{m+n}` 内；最后对单位圆取 Laurent 常数项平均，该平均为“内部模大于一的样本个数”的负整数，与函数绝对值 `<1` 矛盾。具体核心预算：
- `r=n/[6(m+n)]`，选 `ρ∈[1-3r,1-r]`，乘积 `P≥(r/25)^n`；
- `ρ^{m+1}P≥[n/(300(m+n))]^n`；
- `n 2^n [n/(1600(m+n))]^n < ρ^{m+1}P`，因为 `n(3/8)^n<1`；
- 单位圆平均给精确的非零整数障碍。

这里 **有限 Turán 的数学结论在本稿已独立纸面完成**；仍需标注它与原 Lean 证明项是“同数学声明的另一证明”，不是每行 tactic 的字面翻译。

### C. 正性和支配两个额外叶节点

| 固定源码 | blob SHA | 第61章处理 |
| --- | --- | --- |
| `PNTDHSt.lean` | `141872758ce4b4347718a5517f115d7034b88716` | `DHPos` 的完整量词；还含局部 Cauchy 类型 `DHCauchy` 与 `DHLocal` |
| `PNTDHPos.lean` | `5523ab159649199799c7c274350be4a924eec5e7` | L149：`deuring_heilbronn_positivity : DHPos` |
| `PNTDHDom.lean` | `2ede92572b318ddcfa7109a83ab06e0bf8db5cc4` | L108：`deuring_heilbronn_dominant : DHDom` |

**第61章**从 `Re s>1` 的绝对收敛级数
`(-1)^k D_χ^(k)(s) = ΣΛ(n)(log n)^k χ(n)n^(-s)`
独立证明：
1. `DHPos`：在模 `M` 单位上，`χ1(n)=±1`，每项实部等于 `w_n(1+χ1(n))(1+Re(χ(n)e^{-iγlog n}))≥0`；非单位处全部字符为零。
2. `DHDom`：三角不等式使两个移位对数导数之和被主字符与二次字符的非负实级数支配。

这样把 `DHIneqFOf := DHPos → DHLocal → DHDom → DHIneqF` 中 **DHPos、DHDom** 的数学输入展开，但 `DHLocal`、`DHIneqF` 本身未重构；`DHPrime` 仍需要另外的超几何与素数和推导。

## 本批严格证明状态

| 内容 | 当前证据 |
| --- | --- |
| 有限尺度参数和 `mco` 对照 | 固定 Lean 原定义 + 纸面等价推导 |
| Turán `DHTuran2` 数学不等式 | 固定 Lean 类型 + 本稿独立完整有限维证明 |
| `DHPos` 与 `DHDom` 数学不等式 | 固定 Lean 类型 + 本稿独立完整绝对收敛级数证明 |
| `Count0/Count1` 整个 Lean 证明项 | 部分类型与数值门槛已见，尚未逐行语义核对 |
| `DHLocal`、`DHIneqF`、`DHPrime`、`DeuringHeilbronnMB` 全链 | 尚未独立闭合 |
| 原始 Lean 工程的当前重建、axiom audit、kernel replay | 本批未执行 |
| 500 页 RH/Dirichlet GRH 独立纸面证明 | 未完成 |

## 云端编译诊断限制

此前第13批的 GitHub Actions 运行 `45190153457` 在四秒左右失败，
所返回的 `build` 作业没有可用步骤记录；再次请求该作业日志返回 404 的 BlobNotFound。
这**不足以确定失败来自 YAML、runner、账号权限、额度或 XeLaTeX**，
因此本轮不会盲目声称修好工作流或已得到新的 PDF 页数。
本批仍只直接写入 GitHub 的 LaTeX 源码、审计及有限一致性代码。
