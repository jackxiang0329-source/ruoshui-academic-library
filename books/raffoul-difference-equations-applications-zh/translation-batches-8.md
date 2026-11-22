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
| **6/8** | 471—494（至§7.2.3中性差分方程定义7.2.7） | 第7章§7.1—§7.2.2及§7.2.3开篇：新参数变分、普通压缩/大压缩、周期解、定理7.2.1—7.2.8、例7.1—7.2 | **初译已推送main；符号、周期压缩常数已局部数学核验；Q1—Q6终验未完成** | `chapters/chapter-07.tex`、`chapter-07-part-721.tex`、`chapter-07-part-722.tex` |
| **7/8** | 495—524（第七章后半至附录A结束） | 第7章§7.2.3中性延迟方程的定义7.2.8—7.2.9、定理7.2.9—7.2.11、例7.3、习题7.1—7.5、项目与章末文献；附录A的定义A.0.1—A.0.10、例A.1—A.8、定理和证明 | **初译已推送main；变时滞求和分部条件已标勘误；Q1—Q6终验未完成** | `chapters/chapter-07-part-723.tex`、`chapter-07-part-724-exercises.tex`、`chapter-07-bibliography.tex`、`appendix-a-part1.tex`、`appendix-a-part2.tex`、`appendix-a-part3.tex` |
| **8/8** | 525—544（原PDF最后一页） | 全书参考文献[1]—[45]、原书243项索引，中英双语词条及原书印刷页码 | **初译/书目/索引录入均已推送main；文献出版信息终核与译本新页码索引未验收** | `chapters/book-bibliography.tex`、`book-index.tex` |

**八份已全部初译入库：** 本轮第6—8份的GitHub提交已经覆盖原书第471—544页，第七章、附录A、总参考文献和索引皆接入`main.tex`。**下一任务不是继续新页码，而是全书Q1—Q6第二轮严格质检、原图复绘、可编译PDF检查及印刷页码索引再映射。**

**注意：** 上表的“初译”不等于逐句出版级精校，也不等于每道习题都附有严格解答；未按原书完成图5.1—5.7等相图精确重绘，不能计为图像QA通过。第二本 Kelley–Peterson 源文件为 DjVu，当前工具环境尚未可靠解码，不能把它计入本书八份或谎报其已译页数。

**2026-11-22 实际追加：** 本轮直接执行第4—5份，共新增源PDF物理页414—470（57个不同物理页，436页为两节共享分界），习题6.14—6.38共25题、例6.11—6.19共9例，新建12个TeX文件且全部由main.tex引用。译稿为初译与局部数学复算，终验不通过。下一精确起点p471第7章。

## 2026-11-22 最新执行：八份计划8/8已初译入库

| 本轮份次 | PDF物理页 | 增量源码 | 核验要点 |
|---|---|---|---|
| 6/8 | 471—494 | `chapter-07.tex`、`chapter-07-part-721.tex`、`chapter-07-part-722.tex` | 第七章定理7.2.1—7.2.8、例7.1—7.2；压缩映射、周期判据及原印符号部分局部复核 |
| 7/8 | 495—524 | `chapter-07-part-723.tex`、`chapter-07-part-724-exercises.tex`、`chapter-07-bibliography.tex`、`appendix-a-part1.tex`、`appendix-a-part2.tex`、`appendix-a-part3.tex` | 第七章习题7.1—7.5、例7.3、附录A定义/证明/例A.1—A.8；任意时变时滞的求和分部等价性需补前提 |
| 8/8 | 525—544 | `book-bibliography.tex`、`book-index.tex` | 全部45条书目、243项中英索引词；原作者英文题名和原印页码均保留 |

**八份总计划自PDF物理第345页§5.7起至最后第544页，已建立完整初译源码，且所有文件直接写入原GitHub仓库main。** 此结论`仅表示内容初译与结构入库`，不表示数学终审、全部习题详细解答、图5.1—5.7视觉复绘、中文PDF真实编译或源书逐字出版审校已完成。索引保留原版印刷页码，不是中文译稿新页码。
