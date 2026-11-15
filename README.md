# 数学分析仓库

周民强编著《数学分析习题演练》第二版（科学出版社，第一、二册 2010 年，第三册 2012 年）的 LaTeX 排版、原书勘误与整理稿复核。三册分别编译，使用 [ElegantBook 4.7](https://ctan.org/pkg/elegantbook) 中文模式。原书题号用于跨版本定位。

**主要入口** · [第一册](vol1/main.tex) · [第二册](vol2/main.tex) · [第三册](vol3/main.tex) · [勘误](ERRATA.md) · [全部仓库索引](https://github.com/jackxiang0329-source/math-delivery-packs/blob/main/MATH_REPOSITORIES.md)

| 册 | 编译入口 | 当前录入范围 | 批次 |
| --- | --- | --- | --- |
| 第一册 | [vol1/main.tex](vol1/main.tex) | 第 1–6 章及补记，原书第 1–355 页 | 全册完成 |
| 第二册 | [vol2/main.tex](vol2/main.tex) | 第 1–6 章及补记，原书第 1–428 页 | 全册完成 |
| 第三册 | [vol3/main.tex](vol3/main.tex) | 第 1–8 章及 72 道补充练习与解答，原书第 1–423 页 | 全册完成 |

[18 批录入页码与进度](PROGRESS.md) · [已核实的勘误与复核断点](ERRATA.md)

## 《数学分析习题课讲义（第 2 版）》

谢惠民等编、高等教育出版社出版的上下册习题解析，沿用 ElegantBook 中文模式。可查看[编译入口、录入进度及题面核验](lecture-notes/)。

## 专题习题集

[《数学分析习题集：中高难度1000例》](advanced-analysis-1000/)收录 20 章、1000 道习题。可直接阅读 [PDF](advanced-analysis-1000/数学分析习题集：中高难度1000例.pdf)，或使用 [LaTeX 源码](advanced-analysis-1000/main.tex)编译。

## 编译

使用 TeX Live 2026（XeLaTeX、latexmk、ElegantBook 4.7 和中文语言包）。若使用由 tlmgr 管理的 TeX Live，可安装缺少的组件。

    tlmgr install collection-xetex collection-langchinese elegantbook newtx
    make

单册可用 `make vol1`、`make vol2` 或 `make vol3`。输出位于 `build/vol1/main.pdf` 等目录。章节源码由对应的 `main.tex` 引入，扫描件是逐页复核的原书来源。
