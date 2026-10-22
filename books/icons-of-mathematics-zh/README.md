# 《数学图标：二十个关键图像的探索》中文译稿

- 原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（美国数学协会，2011；Dolciani Mathematical Expositions #45）。
- 底本：用户提供的347页英文PDF，正文从PDF物理第20页开始。
- 工作规范：10轮逐段严格翻译；数学证明、挑战题与答案、图号及引用逐项核对；A4、XeLaTeX、ElegantBook风格兼容类。
- **当前进度：前言、献辞、20图标名称及第1—5章完整正文初译，含39道挑战题。** 原书印刷第1—60页（第44页空白），对应PDF物理第20—79页。第6—20章、全部解答、参考文献与索引尚未翻译。
- 源码：`main.tex`、`chapters/ch01.tex`—`ch05.tex` 及各章 `*-challenges.tex`；进度与问题见 `progress.md`、`quality-check.md`。
- 图像：`tools/extract_figures.py` 可从用户本地原书导出图1.1—5.28，共91组；或将提供的图片ZIP中 `figures/` 解压到本项目。
- **重要：截至本记录，这91张PNG尚未提交到GitHub。** GitHub Actions使用 `tools/verify_figures.py` 进行图像齐全性检查；缺图时阻止发布不完整PDF。
- 本地完整编译命令（装有XeLaTeX、中文字体，且已复制全部PNG）：`latexmk -xelatex -interaction=nonstopmode main.tex`。最终版本仍需三遍编译、逐页检查图片与数学公式。
- 本仓库为Private；不存储整本原著PDF，公开发行或商业使用须取得相应授权。
