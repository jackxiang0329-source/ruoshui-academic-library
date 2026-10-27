# 四边形的宝库（中文 LaTeX 译稿）

- 原书：Claudi Alsina / Roger B. Nelsen，A Cornucopia of Quadrilaterals，AMS / MAA Press，2020 年（Dolciani 55）。
- 本书单独保存在 books/cornucopia-quadrilaterals-zh 目录，不覆盖同仓库其他作品。
- main.tex：XeLaTeX 主文件，A4、ElegantBook 风格；elegantbook.cls 是同仓库 math-made-visual-cn 的项目版样式副本，不是官方 ElegantLaTeX 原版。
- chapters/preface.tex：已译前言。
- chapters/ch01.tex：第 1 章已译内容按 §1.1—§1.8 直接归并至单文件，保留原小节标题；原分节文件的历史可从 Git 提交追溯。
- figures/ch01-diagrams.tex：可编辑 TikZ 重绘示意图，尚不能代替全部原版插图；具体差异参见 quality-check.md。
- progress.md：每轮已完成范围和下一轮起点。
- quality-check.md：数学、术语、图像及编译核查状态。

编译使用 latexmk -xelatex main.tex，需要 TeX Live、Noto Serif CJK SC、Noto Sans CJK SC 和 Liberation 字体。
现有仓库 GitHub Actions 可在 books 目录更改后触发 XeLaTeX 构建和 Release PDF 发布。

上传的原版扫描 PDF 不纳入 Git 仓库；本译稿不意味着原著的公开出版授权。
