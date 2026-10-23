# 《数学太空漫游：21世纪的立体几何》

原著 *A Mathematical Space Odyssey: Solid Geometry in the 21st Century*（Claudi Alsina、Roger B. Nelsen，MAA Press，2015），Dolciani Mathematical Expositions 第50册。

- 项目：官方 ElegantBook 4.7 中文翻译与数学插图校对；A4、XeLaTeX。
- 翻译计划：10轮，原PDF共288页；十章及挑战题解答、文献、索引逐步译录。
- 初始译稿：前言及第1章§1.1十个例子（原PDF第11—12、17—25页；书正文印刷页1—9）；§1.2—1.3未录。
- 状态：中文文字首轮译录，未完成插图复原及整书质量验收；相关事实见 progress.md、quality-check.md。
- 构建：`latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`。源代码使用本项目内官方 ElegantBook 4.7 类文件；封面为专属 TikZ 矢量图。
- 原版 PDF 不纳入仓库；当前译稿仅供有权访问该私有仓库的人内部校订，未取得公开传播或商业出版授权。
