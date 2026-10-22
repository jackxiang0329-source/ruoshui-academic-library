# 《数学图标：二十个关键图像的探索》中文译稿

- 原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（美国数学协会，2011）。
- 底本：用户提供的347页原版PDF，正文PDF物理第20页起。
- 译排：计划10轮严格译排，A4、ElegantBook风格、XeLaTeX；按原书连续页码逐段翻译，保留公式、证明、图号、挑战题及日后全部解答。
- **当前已录入第1—7章正文与62道挑战题**：印刷页1—90（第44、76页为空白），PDF物理页20—109。**第8—20章、所有挑战题解答、参考文献及索引尚未译。**
- 主文件 `main.tex`；章节在 `chapters/ch01.tex`—`ch07.tex` 与各 `chXX-challenges.tex`；进度与质检请看 `progress.md`、`quality-check.md`。
- 原书插图：第1—7章共**128组**（图1.1—7.17），用 `tools/extract_figures.py` 可从用户持有的原版PDF重新提取。已向用户提供全部128组图PNG ZIP。
- **GitHub仓库目前尚无128张PNG素材。** 使用 `tools/verify_figures.py` 的远端构建将会拒绝发布缺图PDF；如需在本地完整编译，应先解压ZIP，保持 `figures/fig-N.N.png`。
- 本地完整构建：`latexmk -xelatex -interaction=nonstopmode main.tex`（须安装XeLaTeX及中文字体），最终应进行三遍XeLaTeX、数学/图像/版式终校与独立复编。
- 所有翻译文档及图像仅供经授权的私人研读与校订；公开出版和传播须另行确认原著及图像版权。
