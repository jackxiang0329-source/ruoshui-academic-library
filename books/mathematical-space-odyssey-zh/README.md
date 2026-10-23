# 《数学太空漫游：21世纪的立体几何》

原著 *A Mathematical Space Odyssey: Solid Geometry in the 21st Century*（Claudi Alsina、Roger B. Nelsen，MAA Press，2015），Dolciani Mathematical Expositions 第50册。

- 项目：官方 ElegantBook 4.7 中文翻译与数学插图校对；A4、XeLaTeX。
- 翻译计划：10轮，原PDF共288页；十章及挑战题解答、文献、索引逐步译录。
- 译稿进度：前言、第1—2章完整文字初译；第1章原PDF第17—41页（印刷1—25页），第2章原PDF第43—59页（印刷27—43页），包括第2章全部13道挑战题；第3—10章未译。
- 状态：前两章文字初译已入库，第2章已有5组TikZ矢量示意；仍有许多复杂数学图、摄影照片及第一章图形待处理，未完成数学终审和整书PDF质量验收；相关事实见 progress.md、quality-check.md。
- 构建：`latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`。源代码使用本项目内官方 ElegantBook 4.7 类文件；封面为专属 TikZ 矢量图。
- 原版 PDF 不纳入仓库；当前译稿仅供有权访问该私有仓库的人内部校订，未取得公开传播或商业出版授权。

## 第2章独立数学回归

`python3 qa/verify_ch02.py` 可在本项目目录中执行，用标准库核验主要计数公式、题号和本章源文件结构；它不检查原著插图是否忠实，也不代替 XeLaTeX/PDF 实际编译验收。
