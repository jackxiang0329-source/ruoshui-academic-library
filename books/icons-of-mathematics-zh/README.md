# 《数学图标：二十个关键图像的探索》中文译稿

- 原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（美国数学协会，2011），原版PDF共347页。
- 翻译原则：按原书逐章逐段翻译，保留图号、数学公式、证明、参考文献线索与挑战题，A4、XeLaTeX、ElegantBook风格。
- **已完成第1—18章全部正文与146道挑战题的阶段性初译**，覆盖原书印刷第1—242页。第19—20章、全部书末挑战题解答、参考文献与索引仍未翻译。
- 主入口 `main.tex`；正文 `chapters/ch01.tex`—`ch18.tex`，挑战题分别保存在 `chapters/chXX-challenges.tex`。进度台账、数学质检及术语表见 `progress.md`、`quality-check.md`、`terminology.md`。
- **图1.1—18.16共362组原版图引用**，原版PDF提图坐标在 `tools/extract_figures.py`，`tools/verify_figures.py` 对全部 `ch*.tex` 的图片引用及必备图片进行严格预检。
- **GitHub尚未包含362张PNG的二进制素材。** 本轮聊天提供 `icons-mathematics-ch01-ch18-362-figures.zip` 作为完整图片资源；将其中的 `figures/` 解压到项目根目录即可在本地恢复图片。云端缺图时必须拦截残缺PDF发布。
- 已核对第17—18章无穷级数、折纸长度、斐波那契恒等式、卡西尼恒等式、均值不等式和数学图片；**这一阶段的数值及结构核验不代表独立全面数学终校**。
- **官方ElegantBook模板差异**：本工程的 `elegantbook.cls` 当前仍是自制的ElegantBook风格兼容类，尚未替换为用户指定的官方ElegantBook 4.7。正式成品需在官方类下进行XeLaTeX三轮编译、整书逐页检查和源码ZIP干净目录独立复编。
- 当前为私人授权研读、校对和排版工作稿。原著与图像公开发行、转载、改作和商业利用的许可需要另行核实。
