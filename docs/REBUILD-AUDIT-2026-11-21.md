# 2026-11-21：线性代数 1000 题重复机制审计（首轮）

## 本轮实际完成

- 全书仍是 1–1000 号、20 章 × 50 题，未新加虚假题号。
- 已将 **第 511–520 题以及第 12–20 章每章四题，共 46 题** 从仅改变矩阵阶数的同题族练习原位替换为不同的高级证明任务。
- 已新增逐题完整证明 `guide/independent-proofs-511-515.tex`、`guide/independent-proofs-516-520.tex`、`guide/independent-proofs-cross-chapters-a.tex`、`guide/independent-proofs-cross-chapters-b.tex`、`guide/independent-proofs-cross-chapters-c.tex` 和 `guide/independent-proofs-cross-chapters-d.tex`，同步修订 `hints.tex`、`guide-common.tex`、`docs/exercises.csv`、`docs/families.csv` 与前言；原题族提示不再错误关联这四十六题。
- **以下结构审计为程序化文本归一统计，不等于专家判断数学内容已正确或已全量去重。**

## 全章扫描结果（GitHub main，当前版本）

| 指标 | 数值 | 定义 |
|---|---:|---|
| 题号数量 | 1000 | 从 `chapters/01.tex` 至 `chapters/20.tex` 解析题环境 |
| 数字参数归一后的不同题面 | 486 | 将独立数字替换为占位符、去除空格、合并部分数学格式之后的完整题面文本 |
| 可直接检出的重复冗余题面 | 514 | 归一题面重复组内除首题外的数量 |
| 归一重复组 | 190 | 其中 151 组各四题、22 组各三题、17 组各两题 |
| 按原书题族编排统计的未重构升阶变式 | 554 | 200 个首题 + 554 个同题族变式，另有 200 个补充题与新 46 个独立题 |

**不能把 514 和 554 说成相同指标。** 514 为严格归一字面重复的冗余数；554 是按原题族归属计数的待重构参数变式。有些变式增加了额外问法，未被严格字面规则识别。554 也不等于 554 道必定数学等价，仍要逐题判断。

## 已替换题与不同证明机制

| 题号 | 独立专题 | 核心证明 |
|---|---|---|
| 511 | 不定二次型零锥刚性 | Sylvester 惯性定律、迷向向量消去双线性型的交叉项 |
| 512 | 任意超平面压缩的特征值交错 | Courant–Fischer 的两个互补变分公式 |
| 513 | 低秩扰动的惯性跃迁 | 最大正负定子空间与核的维数交 |
| 514 | KKT 鞍点矩阵的完整惯性 | 适配核空间的合同坐标变换 |
| 515 | 三对角矩阵的 Sturm 符号序列 | 主子式递推与 `LDL^T` 消元，零主子式用左邻近扰动处理 |
| 516 | Sylvester 自伴矩阵算子 | Frobenius 自伴性与谱成对求和 |
| 517 | Kronecker 积的完整惯性 | 谱定理与符号组合 |
| 518 | Cauchy 核 Gram 矩阵 | Laplace 积分与交错多项式行列式 |
| 519 | Lorentz 锥反向不等式 | 型正交分解与等号条件 |
| 520 | 最大正定子空间 | 投影单射、图空间表示和奇异值 |

## 第二批跨章节独立命题（新增 18 题）

| 题号 | 数学专题 | 方法或关键结构 |
|---|---|---|
| 561 | 对数行列式增量界 | 正谱逐项标量比较 |
| 562 | 矩阵并联和 | 严格凸二次极小化 |
| 611 | 核范数对偶 | SVD 与对偶范数取等 |
| 612 | 全体奇异值稳定性 | 对称扩张与双随机重排 |
| 661 | 正规矩阵交换子 | 谱投影多项式插值 |
| 662 | 实正规矩阵标准形 | 对称／反对称部分可交换 |
| 711 | Jacobi 互补子式 | Schur 补、行列置换与稠密延拓 |
| 712 | 对称张量幂的迹 | 生成函数与多项式恒等延拓 |
| 761 | Gershgorin 分离计数 | 连续同伦与谱分支 |
| 762 | 矩阵幂有界充要条件 | Jordan 块二项式展开 |
| 811 | 图的归一化谱 | 二部图符号对称与奇闭走步 |
| 812 | 图笛卡儿积谱 | Kronecker 和谱分解 |
| 861 | Hamilton 矩阵谱 | 辛相似、偶特征多项式 |
| 862 | 辛秩一剪切 | 交替形式、秩一扰动分类 |
| 911 | 有限域 Hankel 秩 | 最小线性递推与主子式 |
| 912 | 线性码重量分布 | 加法特征与 MacWilliams 恒等式 |
| 961 | 不变图空间 | 分块不变性与 Riccati 方程 |
| 962 | 矩阵指数扰动 | Duhamel 公式及二阶余项 |

这 18 道题均保留原题号，其证明存放在两份 `guide/independent-proofs-cross-chapters-*.tex` 中，并通过 `hints.tex` 引入；已更新题族、难度标签和索引。

## 后续入库的硬性质量门槛

1. **不以换数字、阶数、指数、变量名作为新题。** 与本库或其他数学库核心结论、证明策略相同者只保留一题；真正涉及不同假设、失败边界或反例的变式需说明本质增量。
2. 每题保留题设、必要条件、明确结论、LaTeX 严格证明、边界与反例、难度等级、对应交叉引用；原题目题号不变。
3. 源题仅作研究主题与方法参考：优先对照数学分析的题解精粹、北大清华微积分专题、大学生数学竞赛、考研高代资料、数学笔记及已授权资料，避免照搬别人的原题文本或超范围复制第三方数据。
4. 每批回查全 1000 题，区分字符串重复、题族重合、证明路线重合与真正的数学等价。未经独立核验，不标为“1000 道完全不同且均经终审”。
5. 本轮未运行 XeLaTeX、PDF 目视检查及人工独立终审；仓库原 PDF 仍为旧版。

## 可参考的已核对仓库入口

- [数学分析题解精粹](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/main/books/problem-solving-essence)
- [大学生数学竞赛题目归档](https://github.com/jackxiang0329-source/ruoshui-math-problem-archive)
- [考研数学与高等代数资料](https://github.com/jackxiang0329-source/ruoshui_math_kaoyan)
- [数学笔记与同济版线代图谱](https://github.com/jackxiang0329-source/ruoshui-math-notes)
- [数学分析高校试题](https://github.com/jackxiang0329-source/ruoshui-math-analysis/tree/main/exams)
- [跨库统一索引](https://github.com/jackxiang0329-source/math-delivery-packs/blob/main/MATH_REPOSITORIES.md)

本轮为首批，尚未完成剩余 554 道变式的独立替换。

## 本次最终静态复核（2026-11-21）

重新读取 `chapters/01.tex` 至 `chapters/20.tex`：**1000 个不重复题号，连续为 1–1000**。按去空白、替换数字及少量 TeX 格式规范化的口径，得到 **486 个不同题面、514 个冗余归一题面、190 个重复组（151 组四题、22 组三题、17 组两题）**。这只是严格文本近似，不能把“486”直接当作经独立专家认证的题型数量。六份独立证明 TeX 共列出 **46 个不重复题号**，均能在正文章节中找到；提示册六份附录均已引用，46 题的 CSV 类型都已更新为独立证明。

数学终审、XeLaTeX 实编译、PDF 逐页校核及跨全部数学仓库的语义去重仍**未完成**。当前版本不得标记为正式完成全部 500 道独立替换。

## GitHub Actions 运行记录

本轮新增 [Proof source QA](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/actions/workflows/proof-source-qa.yml) 工作流。首次运行 [#1](https://github.com/jackxiang0329-source/ruoshui-linear-algebra/actions/runs/44833876685) 显示为 `completed / failure`。连接器未能取得可读的 job 日志与有效步骤明细，因此**失败根因尚不能确认**；现有 1000 题题号与 46 证明覆盖的静态读取核对，与 GitHub Actions 的自动测试通过是两回事，不应混淆。

## 第三、四组新增 18 道证明及关联核验

新增题号为 `571, 572, 621, 622, 671, 672, 721, 722, 771, 772, 821, 822, 871, 872, 921, 922, 971, 972`；两份源码分别为 [`guide/independent-proofs-cross-chapters-c.tex`](../guide/independent-proofs-cross-chapters-c.tex) 和 [`guide/independent-proofs-cross-chapters-d.tex`](../guide/independent-proofs-cross-chapters-d.tex)。依次涉及矩阵几何平均及对数、SVD 外幂范数与谱扰动、正规矩阵酉轨道及特殊酉群、外幂迹与 Plücker、Chebyshev 与 GMRES、图随机游走与生成树灵敏度、辛正则对易及 Williamson、有限域 Fourier 与线性化多项式、Lie 括号与非正规瞬态增长等全新任务。

对 `chapters/01.tex`–`chapters/20.tex` 重新按题环境解析：**1000 道、1–1000 连续且无重复题号**；规范化文本 **486 类、514 个冗余题面、190 个重复组**。所有 46 道重构题号均有对应的六份证明附录标题；`hints.tex` 已逐份引用，CSV 里 46 条记录均标记为“独立重构／证明／三星”，`docs/families.csv` 的 200 个原题族剩余 754 个不同题号且不包含新题。第 17–02 题族的参数列曾与剩余题号不一致，已经修正。

此统计是源码结构与归一化字面审核，未验证题目间是否存在不同表述但数学等价的情况；**数学命题正确性、外部独立审稿、实际 XeLaTeX 编译、现有 PDF 文件与排版以及其他数学仓库的全量内容比对均仍有未完成项**。GitHub Actions 之前的运行仍返回失败，不能被算作自动验收通过。
