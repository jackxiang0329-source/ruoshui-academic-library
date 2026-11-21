# 卓里奇《数学分析》课后习题详解

依据 Vladimir A. Zorich 的 Springer 英文第 2 版整理两卷中文题解。[第一卷原著](https://doi.org/10.1007/978-3-662-48792-1) · [第二卷原著](https://doi.org/10.1007/978-3-662-48993-2)

| 卷 | 编译入口 | 题解源码 | 题量 |
| --- | --- | --- | --- |
| 第一卷 | [main.tex](main.tex) | [zorich_solutions.tex](zorich_solutions.tex) | 第 1–8 章 246 道，期中考试 46 道，附录 24 道，共 316 道原书题，另有 30 道编者补充 |
| 第二卷 | [main-ii.tex](main-ii.tex) | [zorich_solutions_ii.tex](zorich_solutions_ii.tex) | 第 9–19 章 376 道，卷末与附录 37 道，共 413 道 |

两卷共收录 **729 道原书编号习题**，涵盖第 1–19 章 **622 道**、卷末及附录 **107 道**。另有 **30 道**已复核的编者补充练习，总计 **759 道题解**。 为避免将“已有题解”误认作“已独立证明通过”，另设[逐题终验台账](qa/exercise-review-ledger.csv)及[自动结构一致性检查](qa/check_exercise_ledger.py)。台账初始状态不承诺全部数学终验，已有各轮审校证据仍见下方质量记录。最近二十三轮此前分别修订了 13、15、10、11、11、12、13、15、19、21、19、17、19、22、19、22、21、26、24、23、39、29、35 道题。第 24 轮另针对 7 道题补正 8 处严谨性问题；第 25 轮在专项复读 124 道题解文本后修订 5 道存在数学条件或证明错误的题；第 26 轮复读第二卷 77 道题解文本、修订其中 3 道；第 27 轮扫描两卷 107 道高风险题解，修订其中 3 道。第 24–27 轮均未重新编译。 第 29 轮针对第一卷积分与凸分析等 90 道题解文本复读，修订 4 道题的 5 个证明要点；本轮亦未重新编译。 第 30 轮复读第 6、11 章共 70 道题解，修订 3 道题的关键证明前提；本轮未重新编译。历史各轮以已对照原书的清单复核题号。第二卷 §10.7.1 第 8 题 (c) 给出等距、保有限维切片及逆支半径足以覆盖完备化新点等情形下的证明。另证实内积空间上凸函数的梯度满足题设时在整个单位球强单调。题解进一步处理了完备化例外值落在可数个余维至少为三的闭仿射子空间的情形，并给出非单射时缺失提升极限的范围。对于 $k>1$ 且两空间均不完备，已有满足题设的单射例表明短路径可能无法提升到终点。原印无附加条件的一般单射结论仍待核定。参见[进度](progress.md)与[逐题质检](quality-check.md)。

## 编译

两卷共用 ElegantBook 4.7 与 `main.tex` 内的布局定义。第二卷从 `main-ii.tex` 指定书名、书前页和正文；第一卷仍可用原入口直接编译。封面为内嵌 TikZ 矢量图。

在本目录运行以下命令。编译单册时只保留相应的文件名。

```sh
TEXINPUTS=".:../../templates/elegantbook//:${TEXINPUTS:-}:" \
  latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error main.tex main-ii.tex
```

需要 XeLaTeX、CTeX 中文字体、ElegantBook 所需套件（含 `biblatex`、`bbding`、`adforn`）、`newtx` 提供的 TeX Gyre Termes X 与 Liberation Sans。直接调用 XeLaTeX 时沿用相同的 `TEXINPUTS`，复编至目录和书签稳定。

旧仓库[历史目录](https://github.com/jackxiang0329-source/math-book-translations/tree/main/%E5%9B%BE%E4%B9%A6%E7%BF%BB%E8%AF%91/zorich)的原稿 Git blob SHA 为 `a7d58b81cd6e6bc8b0724acffa9f0c55a3dbbad9`。两卷教材 PDF 和历史译解 PDF 尚未迁入。全书出版验收与外部传播授权待核。
