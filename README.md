# 三千弱水 · 数学分析

## 书籍与讲义

| 项目 | 阅读与维护 |
| --- | --- |
| 周民强《数学分析习题演练》（第 2 版） | [第一册](books/exercise-drills/vol1/main.tex) · [第二册](books/exercise-drills/vol2/main.tex) · [第三册](books/exercise-drills/vol3/main.tex) · [进度](books/exercise-drills/PROGRESS.md) · [勘误](books/exercise-drills/ERRATA.md) |
| 谢惠民等《数学分析习题课讲义》（第 2 版） | [上册](books/lecture-notes/upper/main.tex) · [下册](books/lecture-notes/lower/main.tex) · [进度](books/lecture-notes/PROGRESS.md) · [勘误](books/lecture-notes/ERRATA.md) |
| 《数学分析习题集：中高难度1000例》 | [LaTeX](books/advanced-analysis-1000/main.tex) · [PDF](books/advanced-analysis-1000/数学分析习题集：中高难度1000例.pdf) · [编译说明](books/advanced-analysis-1000/README.md) |

《习题演练》三册分别编译，题号沿用原书。《习题课讲义》保留原小节、题号和页码。两套书共用 [封面与排版素材](books/common/)。

## 专题与扩展资料

| 入口 | 内容 |
| --- | --- |
| [数学分析译著](translations/) | Rudin、卓里奇、Pólya–Szegő、Biler 等 9 套书稿 |
| [高校课程试题](exams/) | 北大、清华相关历年试卷、专题题解与课程作业 |
| [专题笔记](topics/sequence-limsup-liminf/) | 数列上下极限讲义与源码 |
| [全国大学生数学竞赛辅导](training/undergraduate-contest/) | 《数学分析篇》 |
| [教材、PDF 与 ZIP 索引](resources/) | 教材成品、竞赛训练及微积分专题 |

[迁移记录与校验清单](docs/migration-2026-11-16.md) · [全部 GitHub 仓库索引](https://github.com/jackxiang0329-source/math-delivery-packs/blob/main/MATH_REPOSITORIES.md)

## 编译

书籍使用 XeLaTeX、latexmk 与 ElegantBook 中文模式。在由 tlmgr 管理的 TeX Live 中可安装 `collection-xetex collection-langchinese elegantbook newtx pgfplots`。

| 目标 | 命令 |
| --- | --- |
| 《习题演练》三册 | `make` |
| 《习题演练》单册 | `make vol1`、`make vol2` 或 `make vol3` |
| 《习题课讲义》 | `make lectures-upper` 或 `make lectures-lower` |
| 《中高难度1000例》 | `make advanced` |

默认输出为 `build/<目标>/main.pdf`。译著及课程题库各自附有编译与核验说明。
