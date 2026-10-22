# 《数学图标：二十个关键图像的探索》中文译稿

- 原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（美国数学协会，2011）；原版PDF共347页。
- 译排规范：分10轮严格中文初译，按原书章节、公式、证明、挑战题及图号完整录入，A4、XeLaTeX；**现用项目自制ElegantBook风格兼容类，尚未替换为官方ElegantBook 4.7**。
- **已完成阶段性初译：第1—14章，115道挑战题**，覆盖印刷第1—182页（第44、76、102、116、148、162页为空白）。第15—20章、全部书末解答、参考文献、索引尚未翻译完毕。
- 主入口：`main.tex`；章节：`chapters/ch01.tex`—`ch14.tex`，每章挑战题另见 `chapters/chXX-challenges.tex`。
- 进度台账：`progress.md`；数学/图像质量台账：`quality-check.md`；术语表：`terminology.md`。
- **图1.1—14.14共270组图像引用**，原版PDF裁切坐标在 `tools/extract_figures.py`，`tools/verify_figures.py` 对所有 `ch*.tex` 执行图号、缺失PNG及文件基本规格预检。
- **GitHub仓库没有270张PNG二进制。** 用户收到的 `icons-mathematics-ch01-ch14-270-figures.zip` 请解压到本工程的 `figures/` 目录；缺图时GitHub Actions必须拒绝发布图文不全的PDF。
- 本地具备全部资源、XeLaTeX和中文字体时，运行 `latexmk -xelatex -interaction=nonstopmode main.tex`；最终还应切换到官方ElegantBook 4.7，进行三遍XeLaTeX、逐页排版检查、数学终校与干净目录独立复编。
- 项目为私有学术研读/校订译稿，原著与图像公开出版、再利用或商业发行的权限尚需另行核实。
