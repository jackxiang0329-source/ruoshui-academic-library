# 差分方程及其应用 · 中英术语统一表

| 英文术语 | 统一中文译名 | 备注 |
|---|---|---|
| difference equation | 差分方程 | 书名及正文统一 |
| finite difference calculus | 有限差分演算 | 第1章基本概念 |
| forward difference operator | 前向差分算子 | 符号$\Delta$ |
| shift operator | 移位算子 | 符号$E$ |
| linear operator | 线性算子 | $\mathcal L$，需加法和齐次性 |
| homogeneous equation | 齐次方程 | 与非齐次对应 |
| Gamma function | Gamma函数 | 保留希腊字母$\Gamma$ |
| factorial function / falling factorial | 阶乘函数 / 下降阶乘 | 原著使用$[t]^r$ |
| double factorial | 双阶乘 | $n!!$ |
| Euler reflection formula | Euler反射公式 | Gamma函数性质 |
| binomial coefficient | 二项式系数 | $\binom ni$ |
| product rule | 乘积法则 | 差分版需注意移位 |
| quotient rule | 商法则 | 分母$y(n)Ey(n)$ |
| antidifference | 反差分 | 又称不定和 |
| indefinite sum | 不定和 | 反差分运算符$\sum$ |
| summation by parts | 分部求和 | 与分部积分对应 |
| Fundamental Theorem of Difference Calculus | 有限差分演算基本定理 | 简称FTDC |
| Lyapunov function | Lyapunov函数 | 后文统一 |
| z-transform | Z变换 | 第3章 |
| stability | 稳定性 | 第5—7章 |

**标注原则：** 原著单个数学表达式若有经证明的原印问题，保留原始页码、编号、公式证据及更正，不能直接无说明替换。目录、译文、图表与质检台账分别核对。

## 第二章新增术语

| 英文 | 中文译法 | 范围 |
|---|---|---|
| first-order linear difference equation | 一阶线性差分方程 | §2.1 |
| homogeneous / nonhomogeneous | 齐次 / 非齐次 | §2.1 |
| bank account | 银行账户 | 例2.3 |
| cell division | 细胞分裂 | 例2.4 |
| Fibonacci sequence | Fibonacci数列 | 例2.5 |
| amortization of a loan | 贷款分期偿还 | 例2.6 |
| Newton's law of cooling | Newton冷却定律 | 例2.7 |
| Tower of Hanoi | 汉诺塔 | 例2.8 |

## 第二章§2.1.3—§2.4术语

| 英文 | 中文 | 用法 |
|---|---|---|
| period-doubling bifurcation | 倍周期分岔 | Logistic映射 |
| bifurcation diagram | 分岔图 | 原图2.4 |
| transient behavior | 暂态行为 | 数值轨道 |
| variation of parameters | 参数变分法 | §2.2 |
| product factor | 乘积因子 | 离散积分因子 |
| fundamental set of solutions | 基本解组 | §2.3 |
| Casoratian | Casoratian行列式 | 离散Wronskian |
| higher-order difference equation | 高阶差分方程 | §2.3 |
| characteristic equation | 特征方程 | §2.4 |
| distinct real roots | 互异实根 | §2.4.1 |

## 第二章§2.5—第三章§3.3新增术语（2026-11-22）

| 英文原术语 | 统一中文 | 位置 |
|---|---|---|
| method of undetermined coefficients | 待定系数法 | §2.5 |
| forcing function | 强迫函数 | §2.5 |
| particular solution / complementary solution | 特解 / 齐次通解 | §2.5 |
| variation of parameters | 参数变分法 | §2.6 |
| Cramer's rule | Cramer法则 | §2.6 |
| Riccati difference equation | Riccati差分方程 | §2.8 |
| rationally homogeneous difference equation | 有理齐次型差分方程 | §2.8 |
| log transformation / linearization | 对数变换 / 线性化 | §2.8 |
| one-sided / two-sided z-transform | 单边 / 双边Z变换 | §3.1 |
| exponential order | 指数阶 | §3.1 |
| region of convergence | 收敛域 | §3.1—§3.3 |
| sampling / sifting property | 取样/筛选性质 | §3.2 |
| unit step sequence | 单位阶跃数列 | §3.2 |
| unit impulse sequence | 单位冲激数列 | §3.2 |
| scaling / shifting | 伸缩 / 平移 | §3.3 |
| delayed unit step sequence | 延迟单位阶跃数列 | §3.3 |
| initial value theorem | 初值定理 | §3.3 |
| final value theorem | 终值定理 | §3.3，注意额外适用条件 |
| periodic sequence | 周期数列 | §3.3 |
| bilateral transform / annulus | 双边变换 / 收敛环带 | §3.3 |

## 第三章§3.4—第四章§4.2新增术语（2026-11-22）

| 原文 | 统一译法 | 范围 |
|---|---|---|
| convolution / convolution theorem | 卷积 / 卷积定理 | §3.4 |
| impulse response | 冲激响应 | §3.4、§3.6 |
| linear time-invariant (LTI) system | 线性时不变系统 | §3.4 |
| BIBO stability | 有界输入—有界输出稳定性 | §3.4 |
| causal system | 因果系统 | §3.4 |
| inverse Z-transform | 逆Z变换 | §3.5 |
| long division / partial fractions | 长除法 / 部分分式 | §3.5 |
| residue / pole / region of convergence | 留数 / 极点 / 收敛域 | §3.5 |
| transfer function | 传递函数 | §3.6 |
| zero-input response / zero-state response | 零输入响应 / 零状态响应 | §3.6 |
| delay unit / cascade connection | 延迟模块 / 串联连接 | §3.6 |
| sampling interval / sampling period | 采样间隔 / 采样周期 | §3.6 |
| steady state / transient | 稳态 / 暂态 | §3.7 |
| system of difference equations | 差分方程组 | 第4章 |
| companion matrix | 伴随矩阵 | §4.1 |
| eigenvalue / eigenvector / eigenpair | 特征值 / 特征向量 / 特征对 | §4.2 |
| fundamental matrix solution | 基本矩阵解 | §4.2 |

## 第四章§4.2—第五章§5.1术语（2026-11-22）

| 英文术语 | 中文译法 | 原章 |
|---|---|---|
| repeated eigenvalue / algebraic multiplicity | 重特征值 / 代数重数 | §4.2 |
| generalized eigenvector / Jordan chain | 广义特征向量 / Jordan链 | §4.2 |
| Putzer algorithm | Putzer算法 | §4.3 |
| Cayley--Hamilton theorem | Cayley--Hamilton定理 | §4.3 |
| diagonalizable matrix / diagonalization | 可对角化矩阵 / 对角化 | §4.3 |
| time-varying system | 变系数方程组 | §4.4 |
| fundamental matrix / principal fundamental matrix | 基本矩阵解 / 主基本矩阵 | §4.4 |
| matrix variation of parameters | 矩阵参数变分法 | §4.5 |
| equilibrium solution / fixed point | 平衡解 / 不动点 | §5.1 |
| scalar difference equation / linearization | 标量差分方程 / 线性化 | §5.1 |
| stable / asymptotically stable / unstable | 稳定 / 渐近稳定 / 不稳定 | §5.1 |
| orbit / cobweb diagram / staircase diagram | 轨道 / 蛛网图 / 阶梯图 | §5.1 |
| carrying capacity / Verhulst model | 承载量 / Verhulst模型 | §5.1 |

## §5.2—§5.6 稳定性理论术语（2026-11-22）

| English | 中文术语 | 章节 |
|---|---|---|
| norm / Euclidean norm | 范数 / Euclid范数 | §5.2 |
| stable / uniformly stable (S/US) | 稳定 / 一致稳定 | §5.2 |
| asymptotically stable / uniformly asymptotically stable (AS/UAS) | 渐近稳定 / 一致渐近稳定 | §5.2 |
| uniformly exponentially stable (UES) | 一致指数稳定 | §5.2 |
| $l^p$ stability | $l^p$稳定 | §5.2 |
| globally asymptotically stable (GAS) | 全局渐近稳定 | §5.2 |
| matrix norm / induced 1-norm / infinity norm | 矩阵范数 / 一范数 / 无穷范数 | §5.3 |
| fundamental matrix / evolution operator | 基本矩阵 / 演化算子 | §5.3 |
| spectrum / spectral radius | 谱 / 谱半径 | §5.4 |
| simple eigenvalue / unit circle | 单重特征值 / 单位圆 | §5.4 |
| discrete Gronwall inequality | 离散Gronwall不等式 | §5.5 |
| perturbed linear system / summable perturbation | 受扰动线性系统 / 可和扰动 | §5.5 |
| phase plane / orbit / phase portrait | 相平面 / 轨道 / 相图 | §5.6 |
| sink / source / saddle | 汇点 / 源点 / 鞍点 | §5.6 |
| stable node / center / focus | 稳定结点 / 中心 / 焦点 | §5.6 |
| real Jordan canonical form | 实Jordan规范形 | §5.6 |

## §5.7—§5.8 专业译名（八份计划第1—2份）

| 原文术语 | 统一中文 | 备注 |
|---|---|---|
| linearization | 线性化 | §5.7 |
| Jacobian matrix | Jacobian矩阵 | 定理5.7.1—5.7.3 |
| Schur stability condition | Schur稳定条件 | 二维特征多项式单位圆判据 |
| predator-prey model | 捕食者—猎物模型 | 原著例5.18的来源用语 |
| host-parasitoid model | 寄主—拟寄生者模型 | 习题5.38—5.39 |
| Floquet theory | Floquet理论 | §5.8 |
| Floquet multiplier | Floquet乘子 | 单周期矩阵特征值 |
| monodromy matrix | 单周期矩阵 | 周期T的转移乘积 |
| principal fundamental matrix | 主基本矩阵 | 初值取单位矩阵 |
| critical / noncritical | 临界 / 非临界 | 存在/不存在非零周期齐次解 |
| periodic forcing | 周期外力 | 非齐次周期系统 |
| discrete Hill equation | 离散Hill方程 | 习题5.51 |

## 第三份：第六章§6.1译名（2026-11-22）

| English | 中文统一译法 |
|---|---|
| Lyapunov function / strict Lyapunov function | Lyapunov函数 / 严格Lyapunov函数 |
| positive definite | 正定 |
| variation of V / first difference | Lyapunov函数差分 / 一阶差分 |
| open ball / compact annulus | 开球 / 紧致环带 |
| bounded / uniformly bounded solution | 有界解 / 一致有界解 |
| globally asymptotically stable (GAS) | 全局渐近稳定 |
| radially unbounded | 径向无界 |
| domain of attraction | 吸引域 |
| invariant sublevel set | 不变子水平集 |
| LaSalle invariance principle | LaSalle不变性原理（下一节） |

## 第6章§6.2—§6.6新增专业术语（2026-11-22）

| English | 中文译名 |
|---|---|
| invariant set / omega-limit set | 不变集 / $\omega$极限集 |
| LaSalle invariance principle | LaSalle不变性原理 |
| largest invariant set | 最大不变子集 |
| wedge function / decrescent | 楔函数 / 渐减 |
| nonautonomous Lyapunov function | 非自治Lyapunov函数 |
| discrete Lyapunov matrix equation | 离散Lyapunov矩阵方程 |
| quadratic form / positive definite | 二次型 / 正定 |
| exponential stability / uniformly exponential stability | 指数稳定 / 一致指数稳定 |
| $l^p$ stability | $l^p$稳定 |
| functional difference equation | 泛函差分方程 |
| Volterra difference equation / memory kernel | Volterra差分方程 / 记忆核 |
| initial history function | 初始历史函数 |

## 第七章、附录与双语书末索引（2026-11-22）

| English | 统一中文 |
|---|---|
| new variation of parameters | 新参数变分法 |
| product factor | 乘积因子 |
| contraction mapping | 压缩映射 |
| large contraction | 大压缩映射 |
| bounded / equi-bounded solutions | 有界解 / 等有界解 |
| neutral difference equation | 中性差分方程 |
| functional delay | 泛函时滞 |
| initial history function | 初始历史函数 |
| summation by parts | 求和分部 |
| periodic solution | 周期解 |
| Cauchy sequence | Cauchy序列 |
| complete metric space | 完备度量空间 |
| uniformly equicontinuous | 一致等度连续 |
| compact / relatively compact | 紧致 / 相对紧致 |
| Ascoli--Arzelà theorem | Ascoli--Arzelà定理 |
| Weierstrass M-test | Weierstrass M判别法 |
| normed vector space / Banach space | 赋范向量空间 / Banach空间 |
| weighted supremum norm | 带权上确界范数 |
| Banach contraction mapping principle | Banach压缩映射原理 |
| iterated contraction | 迭代压缩 |
| bilingual index | 中英双语索引 |
| original printed page numbers | 原书印刷页码 |

全书英文索引词表已在`chapters/book-index.tex`中与原印页码逐项对应；编辑性中文词条需在出版终校阶段统一对照`terminology.md`。
