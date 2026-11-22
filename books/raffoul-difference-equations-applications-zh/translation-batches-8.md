# Raffoul《差分方程及其应用》剩余内容八份翻译录入计划

- 书籍唯一原件：用户提供的 `Difference Equations and Applications.pdf`（544个PDF物理页），从上一轮已完成的第5章§5.6习题5.29（物理第345页上半）接续。
- 目标仓库：`jackxiang0329-source/ruoshui_math_tran`，工作分支 `main`；权威编译入口 `main.tex`。
- 用户要求：**剩余内容按八份连续翻译录入；每份按原PDF源页、章节自然边界安排，不重复题号**。页码为 PDF 物理页而非原书印刷页码。
- 凡跨一页两节的情况，以精确节标题作为分界，不能把重叠物理页误报为重复录入。
- 每份都记录：正式TeX文件、原著定义/定理/例题/习题编号、疑似原印错误及独立核算、插图和表格Q3状态、GitHub实际提交、Q1—Q6是否真实验收。
- 有源文图片或数学公式无法看清时不凭常识补写；未经XeLaTeX/视觉/逐题验收，不标“正式完成”。

| 份次 | 原PDF物理页（节标题为精确分界） | 原著章节/内容 | 实际状态 | 文件 |
|---|---|---|---|---|
| **1/8** | 345—368上半，至 §5.8 标题之前 | §5.7 Linearization：Jacobian线性化、定理5.7.1—5.7.3、引理5.1、例5.16—5.19、习题5.30—5.39 | **初译已入GitHub，数学局部核验；Q1—Q6终验未完成** | `chapters/chapter-05-part-57a.tex`、`chapter-05-part-57b.tex`、`chapter-05-part-57-exercises.tex` |
| **2/8** | 368下半—390，至第6章标题前 | §5.8 Floquet theory：周期矩阵、Floquet乘子、非齐次周期系统、例5.20—5.23、习题5.40—5.51、第五章参考文献 | **初译已入GitHub，矩阵幂/单周期矩阵与原印疑点已局部核验；Q1—Q6终验未完成** | `chapters/chapter-05-part-58a.tex`、`chapter-05-part-58b.tex`、`chapter-05-part-58-exercises.tex`、`chapter-05-bibliography.tex` |
| **3/8** | 391—414上半，至 §6.2 标题之前 | 第6章 Lyapunov functions 导论与 §6.1，定义6.1.1—6.1.7、定理6.1.1—6.1.4、例6.1—6.10、习题6.1—6.13 | **已初译并推送main；数学源印疑点已有反例，Q1—Q6终验未完成** | `chapters/chapter-06.tex`、`chapter-06-part-61b.tex`、`chapter-06-part-61-exercises.tex` |
| **4/8** | 414—436上半（§6.4标题之前） | §6.2 LaSalle不变性原理与§6.3非自治系统：定义、定理及证明、例6.11—6.15、习题6.14—6.29 | **已初译推送main；部分原印数学问题已核查；Q1—Q6终验未完成** | `chapters/chapter-06-part-62.tex`、`chapter-06-part-62-exercises.tex`、`chapter-06-part-63a.tex`、`chapter-06-part-63b.tex`、`chapter-06-part-63-exercises.tex` |
| **5/8** | 436下半—470（第7章前） | §6.4矩阵Lyapunov方程、§6.5指数稳定、§6.6 $l^p$与Volterra方程，例6.16—6.19、习题6.30—6.38 | **已初译推送main；独立矩阵验算和边界条件核查；Q1—Q6终验未完成** | `chapters/chapter-06-part-64.tex`、`chapter-06-part-64-exercises.tex`、`chapter-06-part-65a.tex`、`chapter-06-part-65b.tex`、`chapter-06-part-65-exercises.tex`、`chapter-06-part-66.tex`、`chapter-06-part-66-exercises.tex` |
| **6/8** | 471—494，至 §7.2 后段 | 第7章新参数变分方法，第7.1节及第7.2节前半（定理、证明及例题） | **待录入** | 待创建 |
| **7/8** | 495—524，至全书 Bibliography 前 | 第7章§7.2后半、题7.1等，以及附录的结尾 | **待录入** | 待创建 |
| **8/8** | 525—544 | 全书 Bibliography、索引及最后附页（若有） | **待录入** | 待创建 |

**第5份完成后的精确接续点：** 原PDF物理第471页第7章 `New variation of parameters` 导言。第1—6章含第6章全部习题6.1—6.38已有初译源码；第6—8份尚未入库，不重复本章。

**注意：** 上表的“初译”不等于逐句出版级精校，也不等于每道习题都附有严格解答；未按原书完成图5.1—5.7等相图精确重绘，不能计为图像QA通过。第二本 Kelley–Peterson 源文件为 DjVu，当前工具环境尚未可靠解码，不能把它计入本书八份或谎报其已译页数。

**2026-11-22 实际追加：** 本轮直接执行第4—5份，共新增源PDF物理页414—470（57个不同物理页，436页为两节共享分界），习题6.14—6.38共25题、例6.11—6.19共9例，新建12个TeX文件且全部由main.tex引用。译稿为初译与局部数学复算，终验不通过。下一精确起点p471第7章。
