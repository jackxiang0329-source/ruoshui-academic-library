# 《数学分析解题指南》习题解析

题源为林源渠、方企勤编，北京大学出版社《数学分析解题指南》。已录入第一至第六章各节“练习题”及第七章综合练习，共 508 道编号题。每题保留印刷页码与从 1 起计的 PDF 页序，重述题意与条件，并附完整解析。原书题面或书末提示存在问题时，在相应题解中核明并给出反例、修正条件或补充论证。

- [阅读全书复核稿 PDF（154 页）](solutions.pdf) · [LaTeX 主稿](main.tex)
- [录入进度与原页定位](PROGRESS.md) · [勘误及限定条件](ERRATA.md)
- [质检修改记录](QC-EDITORIAL.md) · [数学推导专项复核](QC-MATH.md) · [终检验收清单](QC-ACCEPTANCE.md)

全书 PDF 从同目录的最新源码编译，含七章 508 道题、508 条解析及 40 个目录书签。本轮订正题面和原书答案，补全有界区域与端点条件的证明，调整封面、题框分页及 TikZ 图的图题。全册数学证明的独立逐行终审尚未签发。

## 编译

沿用《数学分析习题课讲义》的题解环境、共用封面与 ElegantBook 4.7 中文模式。题解中的曲线和区域图随 LaTeX 源文件生成。

在仓库根目录运行：

    make problem-solving-guide

输出为 `build/problem-solving-guide/main.pdf`。参见[依赖与编译说明](../../docs/build.md)。

第 3.1.15(2) 题采用 [Chebyshev 二项微分判别定理](https://encyclopediaofmath.org/wiki/Differential_binomial) 判定初等可积性。
