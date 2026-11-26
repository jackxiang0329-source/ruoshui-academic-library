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

## 独立教材：线性代数——挑战性习题（第2版）

- [Fuzhen Zhang 教材中文学习整理稿](books/zhang-challenging-problems.tex)：五章题面及答案集中在一个 ElegantBook 源文件，共 433 组题答（51、91、112、128、51）。非官方授权译本，仅供有权访问原书者私人学习。
- 不改变原有千题册的默认编译目标，不另建教材目录或拆分批次文件。

~~~sh
make zhang-source-check  # 检查题答、交叉引用与环境配对
make zhang              # 需要官方 ElegantBook 类，生成 build/zhang-challenging-problems.pdf
make zhang-check        # 进一步检查 PDF 文本、日志、题答锚点与跳转
~~~

请先安装官方 ElegantBook 模板及中文 XeLaTeX 依赖；可用 `kpsewhich elegantbook.cls` 确认模板。PDF 检查还需要 Poppler 与支持 `Document.resolve_names()` 的 PyMuPDF。源码结构检查不替代原文核对、数学审校或全书版面验收。当前真实 ElegantBook 全书编译尚未验收；既有样例编译不可视为全书通过。
