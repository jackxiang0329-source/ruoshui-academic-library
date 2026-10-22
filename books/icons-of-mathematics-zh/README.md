# 《数学图标：二十个关键图像的探索》中文译稿

- 原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（美国数学协会，2011）；用户提供原版PDF共347页。
- **20个数学图标章节及其158道章末挑战题已完成第一轮中文初译**。原书印刷第1—260页（PDF物理第20—279页）已处理，书末从印刷第261页（PDF物理第280页）起的《挑战题解答》、参考文献及索引尚未翻译。
- 译稿遵守原章节、定理、公式、证明及原图号，采用A4、XeLaTeX、ElegantBook风格排版；对源书可核实的数学/图号错误在正文和 `quality-check.md` 明确注明。
- 主文件 `main.tex` 已输入 `chapters/ch01.tex`—`ch20.tex` 及各章 `chXX-challenges.tex`；进度 `progress.md`，质检 `quality-check.md`，术语 `terminology.md`。
- **图1.1—20.13共387组原书插图引用**，`tools/extract_figures.py` 载有其原版PDF裁切坐标，`tools/verify_figures.py` 严格检查全部源文件的图号、图片存在性及基本有效性。完整图片ZIP在本轮聊天附件 `icons-mathematics-ch01-ch20-387-figures.zip`。
- **GitHub目前尚缺387张PNG二进制图像文件**。用户可在本地将ZIP的 `figures/` 放入工程目录；缺图时远端Actions将主动阻止发布没有原图的残缺PDF。
- **正式验收尚未完成**：所有题的独立数学严格质检、整书图片中文标记/必要的TikZ重绘、三轮XeLaTeX、PDF逐页视觉检查、全量源码ZIP独立复编和Release核验仍待实施。
- `elegantbook.cls` 目前是自制的ElegantBook风格兼容类，不是用户所指定的**官方ElegantBook 4.7**；终版必须迁移并用官方样张核验。
- 本稿仅用于有权限的私有研读与审校，原著及插图对外公开出版、改作、转载和商业使用的许可须另行确认。

## 接下来的翻译工作

从原书印刷第261页、PDF物理第280页起逐题翻译《挑战题解答》（Solutions to the Challenges），随后处理参考文献、索引，并进行全书严格数学与排版终校。
