# 四边形的宝库（中文 LaTeX 译稿）

- 原书：Claudi Alsina / Roger B. Nelsen，A Cornucopia of Quadrilaterals，AMS / MAA Press，2020 年（Dolciani 55）。
- 本书单独保存在 books/cornucopia-quadrilaterals-zh 目录，不覆盖同仓库其他作品。
- main.tex：XeLaTeX 主文件，A4、ElegantBook 风格；elegantbook.cls 是同仓库 math-made-visual-cn 的项目版样式副本，不是官方 ElegantLaTeX 原版。
- chapters/preface.tex：已译前言。
- chapters/ch01.tex：第 1 章 §1.1—§1.8 合并为一个可编辑 TeX 文件。原分节文件可从 Git 历史追溯。
- chapters/ch02.tex：第 2 章 §2.1—§2.10 已合并为唯一正文TeX，15道挑战题与§2.9均已接入并保留原Git SHA。
- figures/ch01-diagrams.tex：可编辑 TikZ 重绘示意图，尚不能代替全部原版插图；具体差异参见 quality-check.md。
- progress.md：每轮已完成范围和下一轮起点。
- quality-check.md：数学、术语、图像及编译核查状态。

编译使用 latexmk -xelatex main.tex，需要 TeX Live、Noto Serif CJK SC、Noto Sans CJK SC 和 Liberation 字体。
现有仓库 GitHub Actions 可在 books 目录更改后触发 XeLaTeX 构建和 Release PDF 发布。

上传的原版扫描 PDF 不纳入 Git 仓库；本译稿不意味着原著的公开出版授权。

## 2026-10-29｜第2章 §2.9—2.10 独有内容回迁

当前 `chapters/ch02.tex` 已完整接入旁切四边形 §2.9（原 `ch02-s9.tex`）与 PR #4 的 §2.10 挑战题2.1—2.15。旧题面四段及原 §2.9 通过 SHA 可恢复，且 `figures/ch02-diagrams.tex` 已无损接入四组原分支 TikZ 宏。旧 `ch02-s9.tex` 不再独立保存，本次净减1个TeX文件。`qa_verify_figure_merge.py` 核验历史源SHA、题数、图形定义及编译入口。图的逐线复刻、独立数学审查、XeLaTeX及PDF终验仍未完成；PR #5 的第3—11章尚未接入。
