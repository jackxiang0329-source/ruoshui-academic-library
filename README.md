# 数学分析仓库

**主要入口** · [第一册](vol1/main.tex) · [第二册](vol2/main.tex) · [第三册](vol3/main.tex) · [勘误](ERRATA.md) · [全部仓库索引](https://github.com/jackxiang0329-source/math-delivery-packs/blob/main/MATH_REPOSITORIES.md)

周民强编著《数学分析习题演练》第二版（科学出版社，第一、二册 2010 年，第三册 2012 年）的 LaTeX 排版与勘误。三册分别编译，使用 [ElegantBook 4.7](https://ctan.org/pkg/elegantbook) 中文模式。原书题号用于跨版本定位。

| 册 | 编译入口 | 当前录入范围 | 批次 |
| --- | --- | --- | --- |
| 第一册 | [vol1/main.tex](vol1/main.tex) | 第 1–3 章，原书第 1–150 页 | 前 3 批完成 |
| 第二册 | [vol2/main.tex](vol2/main.tex) | 第 1 章及第 2 章的 §2.1，原书第 1–140 页 | 第 1 批完成，第 2 批进行中 |
| 第三册 | [vol3/main.tex](vol3/main.tex) | 第 1–3 章及第 4 章至例 4.2.3，原书第 1–155 页 | 第 1 批完成，第 2 批进行中 |

[18 批页码与进度](PROGRESS.md) · [勘误和验证依据](ERRATA.md)

## 编译

使用 TeX Live 2026（XeLaTeX、latexmk、ElegantBook 4.7 和中文语言包）。若使用由 tlmgr 管理的 TeX Live，可安装缺少的组件。

    tlmgr install collection-xetex collection-langchinese elegantbook newtx
    make

单册可用 `make vol1`、`make vol2` 或 `make vol3`。输出位于 `build/vol1/main.pdf` 等目录。章节源码由对应的 `main.tex` 引入，扫描件是逐页复核的原书来源。
