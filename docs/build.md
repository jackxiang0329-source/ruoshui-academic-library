# LaTeX 编译

## 习题集与讲义

书籍使用 XeLaTeX、latexmk 与 ElegantBook 中文模式。在由 tlmgr 管理的 TeX Live 中可安装 `collection-xetex collection-langchinese elegantbook newtx pgfplots`。

| 目标 | 命令 |
| --- | --- |
| 《习题演练》三册 | `make` |
| 《习题演练》单册 | `make vol1`、`make vol2` 或 `make vol3` |
| 《习题课讲义》 | `make lectures-upper` 或 `make lectures-lower` |
| 《数学分析解题指南》 | `make problem-solving-guide` |
| 《数学分析题解精粹》 | `make problem-solving-essence` |
| 《数学分析中的典型问题与方法》 | `make typical-problems-methods` |
| 《中高难度1000例》 | `make advanced` |
| 《数学分析精选习题全解》 | `make selected-exercises-upper` 或 `make selected-exercises-lower` |

《数学分析解题指南》《数学分析题解精粹》和《数学分析中的典型问题与方法》使用仓库中的 ElegantBook 4.7，并需要 TeX Gyre Termes X 字体（由 `newtx` 提供）、Liberation Sans、`biblatex`、`bbding` 和 `adforn`。

默认输出为 `build/<目标>/main.pdf`。译著及课程题库各自附有编译与核验说明。


## 译著和专题

- 译著按 [书目](../translations/) 进入对应目录。项目说明中的编译参数、字体和验收条件随书维护。
- 课程题库的主稿、检查脚本和命令见 [高校试题与题解](../exams/)。
- 考研数学分析和高等代数分别编译：[数学分析主稿](../exams/graduate-entrance-problems/analysis.tex)使用 make graduate-entrance-analysis，产生 build/graduate-entrance-analysis/analysis.pdf；[高等代数主稿](../exams/graduate-entrance-problems/algebra.tex)使用 make graduate-entrance-algebra，产生 build/graduate-entrance-algebra/algebra.pdf。make graduate-entrance-problems 同时构建两本。
- 两套百图可分别从根目录执行 `make atlas-calculus`、`make atlas-complex`。命令先运行逐图检查，再生成 PDF。
- 《未解决的数学分析和数论问题》随附历史模板和已有 PDF，见 [专题说明](../topics/open-analysis-and-number-theory/)。
