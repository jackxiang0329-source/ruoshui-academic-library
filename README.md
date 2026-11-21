# 线性代数习题集：中高难度1000例

质检修订版，20 章，每章 50 题。**200 个题族各有 4 道参数与变式题，另有 200 道补充题。** 保留原 A4 封面、交互目录和章节题框。公众号署名移至前言的版本说明。

- [习题册 PDF](线性代数习题集：中高难度1000例.pdf)
- [提示与要点 PDF](线性代数习题集：提示与要点.pdf) · 400 条，按题号覆盖全书
- [题族与参数表](docs/families.csv) · 参数含义、题号与追加的变式
- [题号索引](docs/exercises.csv) · 题型、难度、前置知识、参考用时及提示条目
- [审读记录与专题参考](docs/review.md)

## 编译与校验

编译需 XeLaTeX、latexmk、xeCJK、Unicode Math、Latin Modern Math、TikZ、tcolorbox、AMS-LaTeX、mathtools、fancyhdr、titlesec 和 multicol。中文优先使用 Noto CJK，缺少时使用 TeX Live 自带的 Fandol。可用带上述宏包和字体的 TeX Live、MacTeX 或 MiKTeX。

~~~sh
make               # 编译两册
make pdf           # 仅编译习题册
make hints         # 仅编译提示册
make check         # 编译并检查两册，需要 Python 3、Poppler 和 PyMuPDF
~~~

生成文件为 build/main.pdf 与 build/hints.pdf。也可在仓库根目录分别对 main.tex、hints.tex 运行 latexmk -xelatex -outdir=build。

## 源码结构

chapters/01.tex 至 chapters/20.tex 是逐章题面。guide/chapters/01.tex 至 guide/chapters/20.tex 是逐章提示及标签，两册共用其中的题型、题族标题和前置知识。preamble.tex 与 bookstyle.tex 保存字体和版式。contents.tex 保存目录的专题分组，页码和跳转由 LaTeX 引用解析。每题的难度及参考用时为编排估计。
