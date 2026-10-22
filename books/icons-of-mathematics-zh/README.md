# 《数学图标：二十个关键图像的探索》中文译稿

- 原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（美国数学协会，2011），原版PDF共347页。
- 译排标准：中文逐段严格初译，保留原书全部公式、数学证明、图形与挑战题编号；A4、ElegantBook风格、XeLaTeX。
- **目前已经译入第1—11章全部正文、93道挑战题**，覆盖原书印刷第1—147页（包含第44、76、102、116页空白）；第12—20章及全部解答、参考文献、索引未译。
- 主文件 `main.tex`，章节 `chapters/ch01.tex`—`ch11.tex` 与对应各章的 `chXX-challenges.tex`；进度台账 `progress.md`，数学质检 `quality-check.md`。
- 图1.1—11.34合计**222组图片引用**，`tools/extract_figures.py` 提供原版PDF裁切方法，`tools/verify_figures.py` 严格核对引用和PNG完整性。
- **GitHub尚缺图片PNG二进制文件**：聊天交付的 `icons-mathematics-ch01-ch11-222-figures.zip` 请解压至项目 `figures/`；缺图时云端禁止发布残缺PDF。
- 本地持有全部插图、安装XeLaTeX/中文字体后，可运行 `latexmk -xelatex -interaction=nonstopmode main.tex`；全书最终还需3遍XeLaTeX、逐页视觉核对、数学证明验算及独立复编。
- 仓库为Private。原书PDF与图像著作权、译稿公开发行权限须另行确认；当前仅限授权研读与审校。
