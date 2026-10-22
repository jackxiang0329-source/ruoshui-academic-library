# 《数学图标：二十个关键图像的探索》中文译稿

- 原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（美国数学协会，2011），原版PDF共347页。
- 译排标准：按原书逐段翻译，保留章节、公式、证明、挑战题和图号；A4、ElegantBook风格、XeLaTeX。
- **当前第1—12章正文及103道挑战题已完成阶段性中文初译**，覆盖原书印刷第1—161页（第44、76、102、116、148、162页为空白）。第13—20章、书末所有挑战题答案、参考文献和索引未译完。
- 主文件 `main.tex`；章节 `chapters/ch01.tex`—`ch12.tex` 与对应的 `chXX-challenges.tex`；进度与质检见 `progress.md`、`quality-check.md`。
- 图1.1—12.19共**241组图片引用**。原书PDF裁切坐标在 `tools/extract_figures.py`；`tools/verify_figures.py` 检查全部 `ch*.tex` 文件引用与图像完整性。
- **GitHub尚未存入241张PNG图像。** 本轮聊天交付 `icons-mathematics-ch01-ch12-241-figures.zip`，请将ZIP内 `figures/` 解压到项目根目录下的 `figures/` 文件夹；否则严格预检会阻止发布缺图PDF。
- 安装XeLaTeX、中文字体及ElegantBook文档类后，可运行 `latexmk -xelatex -interaction=nonstopmode main.tex`。正式终稿还须三遍XeLaTeX、逐页视觉检查、独立数学审核及干净目录复编。
- 当前为私有研读和校订工程，不是可公开发行的终稿。原著和图像的公开发行/商业使用权限须另行确认。
