# 2026-11-21：数学分析 1000 题差异与难度初筛

## 审计范围及局限

从 `books/advanced-analysis-1000/main.tex` 中读取所有 `bookexercise` / `supplementexercise` 环境：

- 题号总数：**1000**。
- 以数字归一、去空白及少量 TeX 格式规范化为规则，直接完全相同的归一化题面：**0 对**；归一后的不同文本 **1000** 条。
- **0 对严格文本重复并不意味着 1000 道都彼此数学独立，也不意味着全部满足高难度门槛。** 例如此前第 523 题仅要求计算两个无穷级数，第 527、528 题也属于相对直接的敛散判别，明显不符合整套证明集的高难度定位。

## 本轮原位修订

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
