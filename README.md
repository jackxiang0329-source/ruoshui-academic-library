# 线性代数习题集：中高难度1000例

全书 20 章，每章 50 题，沿用《数学分析习题集：中高难度1000例》的 A4 封面、目录、页眉、章节题框和水印。内容包括子空间与秩、谱与标准形、内积与二次型、奇异值与张量、数值方法、有限域与线性系统。每章有 10 个专题题型的四种参数版本，以及 10 道独立补充题。

## 编译

安装带有 XeLaTeX、latexmk、xeCJK、TikZ、tcolorbox、AMS-LaTeX、mathtools、fancyhdr 和 titlesec 的 TeX Live，也可使用包含这些宏包的 MacTeX 或 MiKTeX。中文字体优先使用 Noto CJK，缺少时使用 TeX Live 的 Fandol 字体。TikZ 图形直接由 LaTeX 绘制。

在仓库根目录执行：

~~~sh
make
~~~

也可直接执行：

~~~sh
latexmk -xelatex -no-shell-escape -halt-on-error -outdir=build main.tex
~~~

成品为 build/main.pdf。安装 Python 3 和 Poppler 后，执行 make check 可同时核验源文件与 PDF 内题号。

## 源文件

- main.tex 是编译入口，包含前言和各章的引用。
- bookstyle.tex 定义封面、题框、水印、页眉与目录样式。
- contents.tex 定义目录的专题分组，页码由 LaTeX 引用解析。
- chapters/01.tex 至 chapters/20.tex 为可直接编辑的逐章题目。
- tools/check.py 检查每章题量、全书编号、重复题面和编译日志。
