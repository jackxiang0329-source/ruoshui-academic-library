# 《数学图标：二十个关键图像的探索》中文译稿

原著：Claudi Alsina、Roger B. Nelsen，*Icons of Mathematics: An Exploration of Twenty Key Images*（Mathematical Association of America，2011）。翻译底本为用户提供的347页原版英文PDF。本项目保存在私有仓库，公开出版、转载和商业使用须另行确认原著及图像的授权。

## 已完成的第一轮翻译

- **二十章正文**：`chapters/ch01.tex`—`chapters/ch20.tex`，连同二十个`chXX-challenges.tex`文件，覆盖原书印刷第1—260页（PDF物理第20—279页）。
- **158道原书挑战题及其158道书末解答**：`solutions/sol01.tex`—`solutions/sol20.tex`，覆盖原书印刷第261—308页（PDF物理第280—327页）。书末解答还有孤立编号1.8，但第1章实际挑战题止于1.7；译稿独立保留该段，不将其计入158道题。
- **原书插图共481组有图号映射**：二十章正文387组，书末解答94组（S1.1—S20.5）。原版PDF物理页与初步裁切区域登记在`tools/extract_figures.py`，`tools/verify_figures.py`会核对图号与必备PNG文件。

**上述“已完成”仅指首轮中文录入，并不是出版级最终验收。** 原有公式、推导、定义域、图中标注及中文术语仍需逐式严格审校；所述插图裁切坐标并不代表全部图像已经实际提取或完成视觉检查。

## 尚未完成的书末材料

- 参考文献：原书印刷第309—319页（PDF物理328—338页）。
- 索引：原书印刷第321—326页（PDF物理340—345页）。
- 作者简介：原书印刷第327页（PDF物理346页）。

上述材料尚未收入完整中文译稿。原书印刷第320页（PDF物理339页）为空白。

## 源码结构与构建条件

主文件为`main.tex`，使用A4、XeLaTeX与ElegantBook风格。全部二十章正文、挑战题和二十个解答文件均已在主文件中按顺序输入。

- 进度：`progress.md`
- 数学质检、原书勘误及图形问题：`quality-check.md`
- 数学术语译名：`terminology.md`
- 原版插图裁切与严格预检：`tools/extract_figures.py`、`tools/verify_figures.py`

**关键限制：** GitHub的本书工程尚未包含全部481张PNG二进制源图，缺图预检会阻止发布不完整的PDF。现有`elegantbook.cls`仍是自制的ElegantBook风格兼容类，**不是用户指定的官方ElegantBook 4.7**；官方类迁移、三轮XeLaTeX、图文逐页验收与源码独立复编均未完成。

本轮及后续按用户要求，优先直接修改私有GitHub源码，**不在本地生成PNG、PDF、ZIP或其他交付文件**。下一工作阶段为书末参考文献、索引和作者简介的整理与翻译，随后进行全书数学、中文与排版终校。
