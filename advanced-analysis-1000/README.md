# 数学分析习题集：中高难度1000例

全书 20 章，共 1000 道习题，涵盖实数与极限、微积分、级数、调和分析、测度论与泛函分析。末三章讨论复分析方法与特殊函数、偏微分方程及非线性分析、高阶常微分方程与积分变换。

- [阅读 PDF](数学分析习题集：中高难度1000例.pdf)
- [LaTeX 源码](main.tex)

## 编译

进入本目录后，使用 TeX Live 运行以下命令。

```sh
latexmk -xelatex -halt-on-error -jobname="数学分析习题集：中高难度1000例" main.tex
```

主要依赖 CTeX、xeCJK、Fandol、TeX Gyre、newtx、TikZ、tcolorbox、mathtools 和 biblatex。随附的 ElegantBook 4.7 类文件按 LPPL 1.3c 或更新版本分发。
