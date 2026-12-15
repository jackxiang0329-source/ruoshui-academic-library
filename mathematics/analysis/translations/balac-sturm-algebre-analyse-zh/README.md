# 代数与分析：大学一年级数学教程及习题详解（第2版）

Stéphane Balac、Frédéric Sturm 原著。法文原名 *Algèbre et analyse — Cours de mathématiques de première année avec exercices corrigés*，Presses polytechniques et universitaires romandes，2009，ISBN 978-2-88074-828-9。

来源：用户上传的第1–1117页六份 MinerU Markdown。按原著六大部分归并，保留法文 OCR 文字、题号、公式及外链图片引用。仅在合法授权范围内私有整理，不公开分发。

- [中文主稿](main.tex)：第一章四节核心内容重构，第二章8道原编号习题及详解。不是完整中文译本。
- [来源与质检台账](progress.md)：行号映射、复审状态、断点。
- [法文来源](source-fr/)：按原书六大部分保存一套，后续不重复归档。

## 构建
采用官方 ElegantBook 4.7、XeLaTeX、中文字体及仓库统一依赖。在本目录两次执行 `xelatex -halt-on-error -interaction=nonstopmode main.tex`。当前执行环境有 XeLaTeX，但无法定位 elegantbook.cls，未作正式编译或生成PDF。
