# Lean 源码追踪审计 01（第十三批）

日期：2026-11-23。**核验等级：S1 源码已见；不是逐行 S2 或机器 S3。**

## 固定出处与校验边界

- 社区原始版：`leanprover-community/riemann-hypothesis` 的 `original` 分支，提交 `40e56bab026552e089d7afcfeff08d2defb9c005`。
- 独立镜像：`CocoSgt/riemann-hypothesis-lean`，提交 `7cbf7a0c32fca1badf05931879a37c3f8a2b03b4`。
- 这两个固定源版本中的 `PNTDens.lean`、`PNTDHB.lean`、`DeuringHeilbronnFinishTuran.lean`、`PNTFinal.lean`、`PNTDHBSt.lean`，本轮经 GitHub 文件全文及 blob SHA 逐项比较，**5 份内容一致**。没有验证全部其他源文件一致。
- 发布资料报告原压缩档案 SHA-256 为 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`；**本轮未下载整个原始包独立重算**。
- 用户 `jackxiang0329-source/ruoshui-math-notes` 仓库经当前 main 全树递归查验，共 1165 个条目，`.lean` 文件为 0。另抽查 `ruoshui_math_tran`、`math-delivery-packs`、`ruoshui-math-problem-archive` 三仓库也未见 Lean 源码。故前十二批绝大部分并非逐行 Lean 源代码转写。

下文所有源路径以公共前缀 `src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/` 为准。完整永久链接形如：https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTDens.lean

## 实际已阅读的声明与 blob SHA

| 文件 | Git blob SHA | 实际声明及位置 | 已有纸面章节 |
| --- | --- | --- | --- |
| `PNTDens.lean` | `6c089dac8798bf070c82de5cc4661b89ac26159a` | L19 `log_density_bound : LogDensityM`；L21—22 调用 `zero_count_first`、`zero_count_second` 并显式选择指数 24、对数次数 10 | 第52—55章仅数学路线对应，**非 Lean 逐行译稿** |
| `ZeroCountFirst.lean` | `a3961f0e3496a6f11adc01eac51c0b5540b4a02d` | L90 `zero_count_first : Count0`，真实调用 `zero_detection_first`；`Count0` 是主特征分支 | 第54章主支 |
| `SecondBlockCount.lean` | `79cfc153e655dd07942eb11f133e93fe668a6d3c` | L87 `zero_count_second : Count1`，真实调用 `log_pow_five_le_sqrt`；`Count1` 为非主支 | 第54—55章非主支 |
| `PNTDensSt.lean` | `8cd0f709cb85f52b9edd56c2a09eb3bb47512119` | L90、L97 的 `Count1`、`Count0` 真正包含 M≥3、T≥2、σ≥3/4、qd 的统一门槛、单位虚部间隔和真实 L 零点 | 第55章应继续逐前提校对 |
| `DeuringHeilbronnM.lean` | `c88517739b211c9cb0da65b0f6bc59611f809901` | L77 `LogDensityM` 的类型是存在实数 A、B、C 及所有 M,T,σ 的统一界；定义本身**没有固定 A=24** | 第55章和第48章 |
| `PNTDHBSt.lean` | `7466805c5bbd5a7d1aa2693973b04051939151fe` | L11 `DeuringHeilbronnMB` 量化二次非主字符、实零 β₁、其它零点、正整数 B；L19 `ZeroSumOfB := LogDensityM → DeuringHeilbronnMB → ZeroSum` | 第49—50章 |
| `DHFinish2Of.lean` | `c22676665e421256b004db6847e94fc45e8693e9` | L58 `DHFinish2Of := DHTuran2 → DHIneqF → DHPrime → DeuringHeilbronnMB` | 第49章的明确上游接口 |
| `DeuringHeilbronnFinishTuran.lean` | `11352304975f13f21f84b86ee32063f2a9e2e32e` | L14 `deuring_heilbronn_finish_turan : DHFinish2Of`；先获得 hTur、hIneq、hPrime，并调用 `excBound (1/2)` 与 `DHF.region_gap`，最后显式取 B=3 | 第49章 |
| `PNTDHB.lean` | `96eaf0e7239e3768fa6627f3ead6c1e2805d0abf` | L13 `deuring_heilbronn_lossy : DeuringHeilbronnMB`，用 Turán 幂和、局部分析、素数和与上述 finish 证明项装配 | 第49章 |
| `PNTZSumL.lean` | `2d1438deccaebf79100398eddc33ad8a9b8e3627` | L30 `zero_sum_bound_lossy : ZeroSumOfB`，使用 `density_norm hLD` 与 DH 输入；实际 hDH 还包含自然数损失次数 N | 第48—50章 |
| `PNTFinal.lean` | `616aec99297d346eb1570dc53468c5e9bf79886c` | L16—23 将 `smoothed_explicit_formula`、密度、推斥、`zero_sum_bound_lossy`、近远段与 `prime_count_of_psi` 连接 | 第38—50章、第41章 |

另已读取 `src/Main.lean`（blob `dbd5db70bc11b35f18fa5751216ab335321e7bfc`）与 `src/Statements.lean`（blob `1cd1bce93344065936b2b392b23306254e0785ef`）。原始顶层声明包括 `riemannHypothesis`、`riemannZeta_eq_zero_re`、`LFunction_ne_zero_of_half_lt_re`、`LFunction_eq_zero_re`、`LFunction_eq_zero_re_of_isPrimitive`。**只确认源码存在这些 Lean 表述，并非本次已做 kernel replay。**

## 证据等级

- **S0 — 仅 PDF**：依据 2178 页数学文稿及其对 Lean 名字的引述，未打开对应真实 .lean 文件。前十二批大部分原属此级。
- **S1 — 源码已见**：已打开固定提交里的具体 .lean 文件，记录路径、SHA、实际 statement/直接证明依赖。上述表格属于此级。
- **S2 — 逐语义对照**：每个 Lean 实参、实例参数、量词、例外零选项、归一化和外部引理均按实际定义翻译，纸面逐步与 proof term 对齐。**未完成**。
- **S3 — 机器重新验证**：独立得到原始压缩档，计算 SHA-256，复现固定 Lean/Mathlib 版本，执行 build、axiom audit、kernel replay。**未完成**。

## 本次发现的严谨性更正

1. 先前第52—55章的 Gram 与零密度证明，在总体数学结构上同真实 `Count0`（主支）、`Count1`（非主支）吻合；但没有证明完全等价于 Lean 的 `qd`、`pJd`、隐式 `NeZero`、门槛以及检测常数。不得继续把它称作逐行 Lean 重构。
2. `LogDensityM` 的一般类型只要求存在 A、B、C；是 `PNTDens.lean` 的证明中选出 24 和 10。
3. 第49章的 Z2 强推斥在 Lean 不是无前提的叶子：`DHFinish2Of` 有三个真实上游条件 `DHTuran2`、`DHIneqF`、`DHPrime`，后者由其它命题组合取得。B=3 是 `deuring_heilbronn_finish_turan` 证明中构造的。
4. `PNTZSumL.lean` 所需的真实接口是 `LogDensityM → DeuringHeilbronnMB → ZeroSum`；纸面简写的 D/M/Z1/Z2 尚需与 Lean `density_norm`、`zeroSum_core` 和 `eOf` 对齐。

## 下阶段优先级

继续直接核对 `ZeroDetectionFirst.lean`、`ZeroCountFirst.lean`、`SecondBlockCount.lean`、`PNTDHPos.lean`、`PNTDHCauchy.lean`、`TuranPowerSumBound.lean`、`PNTDHDom.lean` 等文件，建立「Lean 类型 → 中文命题 → 纸面逐式证明 → 调用者」表，并继续量化哪些章节仍是 S0。

**当前结论：本批开始真实 Lean 源码定位；整稿尚未达到按 Lean 源码严格重构完成的等级，更未形成独立无条件 GRH 纸面证明。**
