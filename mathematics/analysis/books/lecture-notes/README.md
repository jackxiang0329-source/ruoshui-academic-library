# 《数学分析习题课讲义（第 2 版）》习题解析

来源为谢惠民等编、高等教育出版社出版的第 2 版。上册为 2018 年 11 月版（ISBN 978-7-04-049851-6），下册为 2019 年 3 月版（ISBN 978-7-04-051152-9）。

- [上册 LaTeX 入口](upper/main.tex) · [下册 LaTeX 入口](lower/main.tex)
- [两册目录与录入进度](PROGRESS.md) · [已核实的题面与证明问题](ERRATA.md)

题干按原题条件和任务重述，保留原小节和题号。每题标出印刷页码及从 1 起计的 PDF 页序。解析给出推导、判别依据和必要的反例。原书的参考题提示分别始于上册第 403 页、下册第 386 页。

## 编译

沿用仓库的 ElegantBook 4.7 中文模式及封面。上册作图题使用随 TeX 源码编译的 PGFPlots 矢量图。配置好 XeLaTeX、latexmk、中文语言包、ElegantBook 与 PGFPlots 后，在仓库根目录运行：

    make lectures-upper
    make lectures-lower

编译结果分别位于 build/lectures-upper/main.pdf 和 build/lectures-lower/main.pdf。
