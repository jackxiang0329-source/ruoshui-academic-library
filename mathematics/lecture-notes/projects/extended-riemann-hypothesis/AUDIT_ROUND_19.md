# 第十九轮数学审校记录（2026-12-14）

## 范围与基线

- 第十八版 Git blob：`45e654f300b5d2c83efdb6de338730622c679ba3`；本地底稿哈希与远程完全一致。
- 对照用户提供的原论文第26—32页，逐段精修第4节五个小节。保留定义4.1、定理4.2、引理4.3、4.4与式(4.1)—(4.7)；小节改用自动编号，避免标题与节号脱节。
- 增补标签约化矩阵、线段与正方形宽度、Q(i) 地方权重、Smith 矩阵约化四个具体算例（累计66个），并展开移动收缩、紧致性、初始斜率、外代数及端点凸性推导。前言更新至第1—4节第一轮逐段审校。

## 本轮数学核查

| 检查项 | 处理 |
| --- | --- |
| 4.1–4.2 | 分开系数约化和标签约化；验证标准配对的整性及宽度归一化；区分零张量、零宽度的 soft 规则。 |
| 4.3 | 明确局部次数权重及复处绝对值；对非整张量仅在包含分母处的集合之后使用单调性；区分固定 H 和可随 T 改变的见证 P；给出总差额的高度界。 |
| 4.3 紧致性 | 为每个不等式的见证独立设置坐标，给出由移动估计获得的有界闭区间、有限交性质；不假设可数性或选取子列。 |
| 4.4 | 明确凸差商有限右极限、极大理想的严格间隙及零宽度情形；从缩放参数导出 J 的齐次性，未预设 P 齐次。 |
| 4.5 | 外乘和收缩在整数基上的恒等式、特征2兼容性、相邻二项式系数在参数端点的估计、四项非负权重及零加数。 |

## 外部依赖：本轮实际调阅与核验层级

1. [ACH] [公开版本入口](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/README.md)，[实际调阅源码](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex)，Git blob `c9f3e651efefe398c041b98ee0825b394d040f81`。第A1节 `thm:Aprices` 的(1)—(3)陈述与第4.3节所需的固定 H、概率分布、点态上界及乘积不等式相符；无穷处直和参数为 W(S)+lambda/2 而非 W(S)，本章归约只使用无穷处上界。源码标题日期写作 December 9, 2026，公开目录为 December 11, 2026 edition；保留版本标识，不据此断言证明已验证。尚未独立验证该存在性定理的完整证明。
2. [Geom] [公开版本入口](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md)，[实际调阅源码](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex)，Git blob `408773173318cb2dc09b5d288d021c969b7fed76`。定位 `lem:wire-one-index`、`prop:joint-convexity` 及外代数构造，核对单指标插值和耦合端点的陈述、整系数恒等式；[Geom] 使用谱点的乘性表达，而ERH原文用对数泛函与软最大值另给中点论证。没有独立审完该预印本及其谱空间扩张结果。
3. [ATG] [公开版本入口](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) 已定位；本轮未完成定理级核验，不将其标记为已证明。

## 可复现检查

运行 `python audit_round_19.py main.tex`（Python标准库）：

- 26,104组外代数整数基反交换恒等式（精确）。
- 2,016组相邻二项式系数比及4,340组交叉端点凸性权重（有理数精确）。
- 72组Smith约化与余数秩（整数精确）。
- 120组软最大值间隙估计（浮点）；24组线段与正方形宽度积分（中点求积，容许误差2e-6）。
- 第4节5个小节、4项编号陈述、7个编号公式结构检查通过。

## 编译验收

- 两轮 XeLaTeX 实际成功，208页，190 mm × 260 mm；最终日志无Overfull、Underfull或缺字警告，仅原有的xeCJK字族重定义提示。
- 渲染检查物理页46—58及相邻章节，非全书逐页专业校样。
- 编译源码 Git blob：`ab320974d93d33dd93bd3336347a132fdd670dcc`。
- 检查脚本 Git blob：`f6deced487da0aaf1ff77b9fe0a20f55ff68f30e`。
- PDF为构建产物，不入库。上述计算及外部陈述核对不构成原论文或外部预印本的完整独立证明。

## 后续

第1—4节完成第一轮逐段精修（20%按原文章节数计算）；第5—20节及附录仍待逐段终审。下一轮优先第5节的虚拟谱代数、合格张量族、定理5.5和5.6的量词和参数；保留同一对 H、J 的一致性检查。外部存在性定理的完整证明与ERH主定理尚未独立核验。
