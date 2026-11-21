# 卓里奇《数学分析与自然科学问题》2011：原书习题全解与原创拓展

本附册仍位于此前卓里奇《数学分析》课后习题解析项目目录中，不另建仓库。原书信息：Vladimir Zorich, *Mathematical Analysis of Problems in the Natural Sciences*, Springer 2011, DOI 10.1007/978-3-642-14813-2。

## 实际覆盖范围

| 类别 | 题数 | 状态 |
| --- | ---: | --- |
| 原著 Part I §2.7 编号习题 1–10 | **10** | 中文解答稿已录入，第 6 题 (a)–(d) 均独立处理，共 13 个单元 |
| 编者原创拓展 A：量纲、流体与湍流 | **12** | A-01–A-12 各有详解 |
| 编者原创拓展 B：高维几何、信号与信息论 | **14** | B-01–B-14 各有详解 |
| 编者原创拓展 C：热力学与接触几何 | **16** | C-01–C-16 各有详解 |
| **合计** | **52** | 原书 10 道 + 明确标记的原创拓展 42 道 |

依据所提供的 148 页 PDF，原书唯一独立列出的课后习题章节为 Part I Chapter 2 §2.7（印刷页 16–18，PDF 第 29–31 页）。其余正文含讲解实例和研究讨论，并没有第二套独立标号的 Exercises 习题。因此，42 道新题绝不冒充原著原题。原《Mathematical Analysis》第一、二卷现有的 759 道及其质检台账也不因此变动。

## 项目文件

- [main.tex](main.tex)：整册 ElegantBook 主文件，按原书 10 道、原创 A、B、C 四部分编排。
- [solutions.tex](solutions.tex)：原书编号习题的中文问题要旨、推导和特殊勘误。
- [extensions-part-i.tex](extensions-part-i.tex)：原创 A 系列 12 题。
- [extensions-part-ii.tex](extensions-part-ii.tex)：原创 B 系列 14 题。
- [extensions-part-iii.tex](extensions-part-iii.tex)：原创 C 系列 16 题。
- [source-map.md](source-map.md)：原著章节主题与原创新题逐组对应。
- [quality-check.md](quality-check.md)：数学假设、发现的问题与审校边界。
- [progress.md](progress.md)：本附册的状态快照。
- [qa/check_companion.py](qa/check_companion.py)：核对 10+42 题编号、解答段、TeX 结构和部分数值。
- [Makefile](Makefile)：在仓库环境中进行 QA 和 XeLaTeX 编译。

## 编译与 QA

在此目录内运行 Python 3 的结构检查：

    python3 qa/check_companion.py

或使用 Makefile：

    make qa
    make pdf

后者依赖仓库已有 templates/elegantbook、XeLaTeX、CTeX 中文字体及 latexmk。GitHub Actions 中另设相应的自动结构与数值检查工作流。**目前没有经实测通过的 PDF 编译、逐页视觉审校或第三方独立数学证明终验记录**；不可把自动检查当作出版级验收。

## 重要勘误

原书 §2.7 第 5 题的原式右端是 **质量流率** 而不是文字中所称的速度；题解还分别推导体积流率和平均速度。第 9 题须区分频率谱和波长谱的峰值。第 10 题明确使用 Planck 常数 h，而不是约化常数 hbar。

为避免复制受版权保护的教材正文，本附册仅给出简短中文问题要旨、原创数学推导、独立编拟的拓展练习。来源页码以用户自己的 PDF 为准。
