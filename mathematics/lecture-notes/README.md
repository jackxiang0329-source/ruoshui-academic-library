# 三千弱水 · 数学讲义与笔记

**主要入口** · [百图合订本](projects/collected-atlases/README.md) · [专题笔记](notes/README.md) · [讲义项目](projects/) · [全部仓库索引](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/blob/main/delivery-packs/MATH_REPOSITORIES.md)

- [《数学千图：从数与形到模型》](projects/collected-atlases/README.md) · 11 套百图讲义的总合订本
- [百图讲义](#百图讲义) · 11 套 ElegantBook 4.7 + TikZ 讲义
- [专题笔记与资料](notes/README.md) · 9 个专题、工作记录与目录迁移对照

- [《黎曼猜想的等价形式精选（100 条）》](projects/riemann-hypothesis-equivalents/README.md) · ElegantBook 中文专题讲义（文献与证明路线稿）

- [《ABC 猜想的等价形式》](projects/abc-conjecture-equivalents/README.md) · ElegantBook 中文专题讲义（100个专题已录入，严格审校中）
- [《哥德巴赫猜想专题讲义》](projects/goldbach-conjecture/README.md) · ElegantBook 中文研究讲义（100专题初稿完成）

- [《陈景润与哥德巴赫猜想——原始论文校勘及证明详解》](projects/chen-theorem/README.md) · ElegantBook 中文研究讲义（首批独立讲解及校勘账本）

- [《平面几何之美：课本之外的300个经典定理》](projects/beautiful-plane-geometry/README.md) · ElegantBook 中文专题讲义（300条、15章，待终审）

- [《沙努埃尔猜想：从基础到证明》](projects/schanuel-conjecture/README.md) · 本科基础导读与中文译读（XeLaTeX 编译通过）

- [《扩展黎曼猜想：基础与证明导读》](projects/extended-riemann-hypothesis/README.md) · 本科基础与首批中文译读（XeLaTeX 编译通过，待逐段精译）
- [《巴黎高师数学讲义精编》](projects/ens-mathematics/README.md) · 获授权原稿的分阶段中文译编及基础导读（逐卷核实许可，尚非全文译本）

## 百图讲义

| 讲义 | 源码 |
| --- | --- |
| 初等数学 | [001–100](projects/elementary-mathematics-tikz/README.md) |
| 同济版高等数学 | [001–100](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/topics/tongji-calculus-tikz) |
| 同济版线性代数 | [001–100](projects/tongji-linear-algebra-tikz/README.md) |
| 概率论与数理统计 | [001–100](projects/probability-statistics-tikz/README.md) |
| 解析几何 | [001–100](projects/analytic-geometry-tikz/README.md) |
| 复变函数 | [001–100](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/topics/complex-analysis-tikz) |
| 数理方程 | [001–100](projects/math-physics-equations-tikz/README.md) |
| 数值分析 | [001–100](projects/numerical-analysis-tikz/README.md) |
| 常微分方程 | [001–100](projects/ordinary-differential-equations-tikz/README.md) |
| 离散数学 | [001–100](projects/discrete-mathematics-tikz/README.md) |
| 运筹学与数学建模 | [001–100](projects/operations-research-modeling-tikz/README.md) |

各套讲义的入口链接到主稿、可编辑 TikZ 图、编译说明和逐图质检，统一使用 [ElegantBook 4.7 模板](templates/elegantbook/)。

## 构建入口

- [历史构建配置归档](../../docs/migration-audit/workflows/mathematics/lecture-notes/)：原有 12 份嵌套配置均保留原始内容；它们不是当前仓库自动执行的工作流。恢复时须适配合并后的路径并实际验收。

- [扩展黎曼猜想整书构建](../../.github/workflows/extended-riemann-hypothesis.yml)：由仓库根工作流执行，原嵌套配置已移入[迁移审计](../../docs/migration-audit/workflows/lecture-notes-extended-riemann-hypothesis.yml)。[历史成功运行](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions/runs/49544484492)仅证明其对应提交的构建结果。

## 相关仓库

[数学题库](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/problem-collections) · [数学 ZIP 成品](https://github.com/jackxiang0329-source/ruoshui-math-competition-library/tree/main/delivery-packs) · [数学翻译源码](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/translations)

## 系统复习讲义

- [《同济高等数学（第八版）系统复习讲义》](projects/tongji-calculus-8-review/README.md) · 上下册合编，封面版次 1.0（内部修订 V29.1，201页；82节专项深化全覆盖；481项数学计算及整书 XeLaTeX 编译通过；持续数学审校中）

- [《高等数学中高难度500例》](gaoshu-upper-final-500/README.md) · 高等数学上册，供期末复习、竞赛训练和拓展学习；[整书审校构建](../../.github/workflows/gaoshu-upper-final-500.yml)（非正式发布）。
- [《高等数学中高难度500例（下册）》](gaoshu-lower-500/README.md) · 同济第八版下册，累计 500 例附详解。
