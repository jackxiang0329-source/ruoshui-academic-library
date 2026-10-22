# 《数学图标：二十个关键图像的探索》中文译稿

- 原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（美国数学协会，2011），用户提供原版PDF共347页。
- 工作计划：约10轮中文初译，原书章节、数学公式、证明、图号及挑战题完整录入；A4、XeLaTeX、ElegantBook风格排版。
- **当前已完成第1—16章正文与132道挑战题的初译**，覆盖原书印刷1—219页（第44、76、102、116、148、162、200页空白）。第17—20章、全部书末解答、参考文献和索引尚未翻译。
- 主源文件 `main.tex`；分章 `chapters/ch01.tex`—`ch16.tex` 与各章的 `chXX-challenges.tex`。进度台账 `progress.md`，数学与图像质检 `quality-check.md`，统一术语表 `terminology.md`。
- **图1.1—16.34共324组引用**，`tools/extract_figures.py` 含原版PDF完整裁切坐标，`tools/verify_figures.py` 检查全部 `ch*.tex` 图号及图片完整性。
- **GitHub中尚没有这些324张PNG二进制素材**。用户获取的 `icons-mathematics-ch01-ch16-324-figures.zip` 可解压到工程根目录（使图片位于 `figures/fig-N.N.png`）；远端缺图时自动构建预检会拒绝发布不完整PDF。
- 本地若已有原版PDF、完整插图、XeLaTeX与中文字体，可运行 `latexmk -xelatex -interaction=nonstopmode main.tex` 编译。正式终版仍须独立数学全面终校、三遍XeLaTeX、图文逐页核对及源码ZIP干净目录复编。
- **重要排版差异：** `elegantbook.cls` 目前是自制的ElegantBook风格兼容类，不是用户指定的**官方ElegantBook 4.7**。必须在正式排版验收前替换并单独验证官方示例兼容性，不得冒充官方模板成品。
- 原著PDF、照片及插图的对外公开发行、改作、转载及商业利用版权尚需核实，当前仅用于有权限的私有研读和校勘。
