# 卓里奇《数学分析》课后习题详解

依据 Vladimir A. Zorich 的 Springer 英文第 2 版整理两卷中文题解。[第一卷原著](https://doi.org/10.1007/978-3-662-48792-1) · [第二卷原著](https://doi.org/10.1007/978-3-662-48993-2)

| 卷 | 编译入口 | 题解源码 | 审校进度 |
| --- | --- | --- | --- |
| 第一卷 | [main.tex](main.tex) | [zorich_solutions.tex](zorich_solutions.tex) | 第 1–8 章 29 组 245 道 |
| 第二卷 | [main-ii.tex](main-ii.tex) | [zorich_solutions_ii.tex](zorich_solutions_ii.tex) | 第 9–19 章 376 道，卷末与附录 37 道，共 413 道 |

全项目现有 **658 道** 经核题解，其中两卷第 1–19 章 **621 道**，第二卷卷末与附录 **37 道**。下一轮从**第一卷卷末期中考试题第 1 节**（原书印刷第 545 页）接做，既有编者补充练习也待审校。参见[进度](progress.md)与[逐题质检](quality-check.md)。

## 编译

两卷共用 ElegantBook 4.7 与 `main.tex` 内的布局定义。第二卷从 `main-ii.tex` 指定书名、书前页和正文；第一卷仍可用原入口直接编译。封面为内嵌 TikZ 矢量图。

在本目录运行以下命令。编译单册时只保留相应的文件名。

```sh
TEXINPUTS=".:../../templates/elegantbook//:${TEXINPUTS:-}:" \
  latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error main.tex main-ii.tex
```

需要 XeLaTeX、CTeX 中文字体、ElegantBook 所需套件（含 `biblatex`、`bbding`、`adforn`）、`newtx` 提供的 TeX Gyre Termes X 与 Liberation Sans。直接调用 XeLaTeX 时沿用相同的 `TEXINPUTS`，复编至目录和书签稳定。

旧仓库[历史目录](https://github.com/jackxiang0329-source/math-book-translations/tree/main/%E5%9B%BE%E4%B9%A6%E7%BF%BB%E8%AF%91/zorich)的原稿 Git blob SHA 为 `a7d58b81cd6e6bc8b0724acffa9f0c55a3dbbad9`。两卷教材 PDF 和历史译解 PDF 尚未迁入。全书出版验收与外部传播授权待核。
