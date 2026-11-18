# 卓里奇《数学分析 I》课后习题详解

依据 Vladimir A. Zorich [《Mathematical Analysis I》Springer 英文第 2 版](https://doi.org/10.1007/978-3-662-48792-1) 整理中文题解。

## 编译

本目录的 [main.tex](main.tex) 使用仓库共用的 ElegantBook 4.7。[frontmatter.tex](frontmatter.tex) 包含编写说明、总目录和符号表。[zorich_solutions.tex](zorich_solutions.tex) 为唯一题解稿。封面矢量图直接由 `main.tex` 绘制，无外部图片依赖。

从本目录运行：

```sh
TEXINPUTS=".:../../templates/elegantbook//:${TEXINPUTS:-}:" \
  latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error main.tex
```

需要 XeLaTeX、CTeX 中文字体、ElegantBook 所需的 LaTeX 套件（包括 `biblatex`、`bbding`、`adforn`），以及 `newtx` 提供的 TeX Gyre Termes X 和系统字体 Liberation Sans。若直接调用 XeLaTeX，使用同样的 `TEXINPUTS` 设置，并连续运行直至目录和书签稳定。

## 审校进度

第一卷已累计校订 **221 道原书编号题**，完成第一至第七章及 §8.3.4、§8.4.7。续做从 **第一卷 §8.5.5 第 1 题**（印刷第 494 页）开始。见[进度](progress.md)和[逐题质检](quality-check.md)。

旧仓库[历史目录](https://github.com/jackxiang0329-source/math-book-translations/tree/main/%E5%9B%BE%E4%B9%A6%E7%BF%BB%E8%AF%91/zorich)的原稿 Git blob SHA 为 `a7d58b81cd6e6bc8b0724acffa9f0c55a3dbbad9`。两卷教材 PDF 和历史译解 PDF 尚未迁入。其余章节的数学审校、PDF 出版验收与外部传播授权待核。
