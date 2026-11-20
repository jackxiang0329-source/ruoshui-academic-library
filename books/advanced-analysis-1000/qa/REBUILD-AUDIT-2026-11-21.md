# 2026-11-21：数学分析 1000 题差异与难度初筛

## 审计范围及局限

从 `books/advanced-analysis-1000/main.tex` 中读取所有 `bookexercise` / `supplementexercise` 环境：

- 题号总数：**1000**。
- 以数字归一、去空白及少量 TeX 格式规范化为规则，直接完全相同的归一化题面：**0 对**；归一后的不同文本 **1000** 条。
- **0 对严格文本重复并不意味着 1000 道都彼此数学独立，也不意味着全部满足高难度门槛。** 例如此前第 523 题仅要求计算两个无穷级数，第 527、528 题也属于相对直接的敛散判别，明显不符合整套证明集的高难度定位。

## 第一批原位修订

| 题号 | 新任务 | 数学方法 |
|---|---|---|
| 523 | 条件收敛级数的重排：任意广义极限与无界振荡 | 正负项分拆、阈值穿越与超调误差 |
| 527 | 正弦级数紧区间一致收敛，但非全区间一致收敛 | Abel 变换、Dirichlet 核、复对数边界 |
| 528 | 有界部分和生成的全纯 Dirichlet 级数 | 复参数的一致 Abel 分部求和、逐项微分 |
| 532 | 无条件收敛在有限维与无限维 Hilbert 空间的差异 | 无条件 Cauchy 准则、有限维坐标分解、正交级数 |

题面已写入 `main.tex`，证明完整源码为 `qa/independent-proofs-523-527-528-532.tex`，每题均与原来仅计算或直接判别的题目不同。题号保持不变。

## 跨库主题参考

可在以下已连接的数学资料中寻找**经合法使用许可允许参考的命题主题**，并独立设计命题与证明，不能简单整题复制：

- [数学分析题解精粹](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/main/books/problem-solving-essence)及[数学分析习题课讲义](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/main/books/lecture-notes)：极限、连续性、微分与积分、高难度分析证明。
- [考研数学仓库](https://github.com/jackxiang0329-source/ruoshui_math_kaoyan)：考研证明题的假设检查、反例构造。
- [大学竞赛与数学资料归档](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive)：不等式、构造、极值与泛化思路。
- [数学专题笔记](https://github.com/jackxiang0329-source/ruoshui-math-notes)：几何或线性代数跨学科视角。
- [线性代数习题集](https://github.com/jackxiang0329-source/ruoshui-linear-algebra)：谱与泛函分析的交叉证明。

## 验收不合格时的处理原则

发现命题无解、条件缺失、错误极限、证明跳步或与已有题数学等价时，继续修订或替换对应题号，**不因已有 LaTeX 文本便算作“已质检”**。

本轮只完成 4 题的编辑自检，未进行全库人工语义去重、独立学术审稿、XeLaTeX 编译及 PDF 逐页验收；仓库原 PDF 仍为旧版。目标是逐号提升有效证明题的数量，不以单纯 1000 个编号代替品质。

## 第二批：2026-11-21 九个不同证明机制的严格替换

| 题号 | 新专题 | 数学证明方法 |
|---|---|---|
| 505 | Schwartz 类 Poisson 求和 | 周期化、傅里叶系数与绝对一致收敛 |
| 506 | 无理旋转的 Weyl 等分布 | 几何级数、三角多项式一致逼近 |
| 551 | 单调 Tauber 密度定理 | 可变区间端点的上下夹逼 |
| 552 | Euler–Maclaurin 二阶余项 | 周期 Bernoulli 多项式分部积分 |
| 553 | 非驻相振荡积分 | 两次分部积分及一致常数 |
| 556 | Laplace 非退化极大点渐近 | 局部二次展开与控制收敛 |
| 561 | 一致可积与依测度收敛 | 异常集分解及反例 |
| 562 | Arzelà–Ascoli 紧性双向论证 | 有限网及稠密集对角子列 |
| 584 | Poisson 核的调和延拓 | 近似恒等核与局部一致导数控制 |

题面已经在 `main.tex` 原位替换，附录引用了完整证明文件 `qa/independent-proofs-2026-11-21-batch2.tex`，保持 1000 个原题号不变。至今累计 13 道高数／数学分析题完成独立重构；其余题目尚需进行跨库数学语义去重及分级审查，**不能因为文本去重结果为 0 就声称已完成独立性审查**。PDF 仍为旧文件，当前尚未实编译、逐页排版验收或外部学术终审。
