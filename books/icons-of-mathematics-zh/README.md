# 《数学图标：二十个关键图像的探索》中文译稿

- 原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（美国数学协会，2011；Dolciani Mathematical Expositions #45）。
- 底本：用户提供的 347 页英文 PDF，正文从 PDF 物理第20页开始。
- 工作规范：计划10轮逐段严格翻译；保留完整数学公式、挑战题与解答，并按图号做逐图数学/排版质检；A4、XeLaTeX、ElegantBook风格。
- **当前进度：前言、献辞、20图标名称与原书第1—3章正文/23道挑战题已完成初译，覆盖原书正文第1—28页（PDF物理第20—47页）。** 第4—20章与所有挑战题解答未翻译。
- 章节源码：`main.tex` + `chapters/ch01.tex`—`ch03.tex`及各章 `*-challenges.tex`。
- 图片恢复：`tools/extract_figures.py` 可从用户本地原著 PDF 提取已翻译部分的图1.1—3.9共40组，输出 `figures/fig-1.1.png` 等。
- **重要：GitHub里尚无这40张源图PNG，因此从仓库单独编译会缺失插图。图文完整版本须先运行图片提取，并将图片添加到工程后编译。** 以质检记录核查情况为准。
- 编译：在工程根目录将 `main.tex` 用 XeLaTeX 编译，建议 `latexmk -xelatex -interaction=nonstopmode main.tex`，至少编译三遍校核目录与引用。构建后仍须人工检查缺图、图题、版面和公式。
- 版权与使用：仓库为 Private，不上传原著整书 PDF，未经授权不作公开传播或商业发行。
