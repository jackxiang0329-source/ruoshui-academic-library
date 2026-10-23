# 《数学太空漫游：21世纪的立体几何》

原著 *A Mathematical Space Odyssey: Solid Geometry in the 21st Century*（Claudi Alsina、Roger B. Nelsen，MAA Press，2015），Dolciani Mathematical Expositions 第50册。

- 项目：官方 ElegantBook 4.7 中文翻译与数学插图校对；A4、XeLaTeX。
- 翻译计划：10轮，原PDF共288页；十章及挑战题解答、文献、索引逐步译录。
- 译稿进度：前言、第1—8章完整文字初译；第1章原PDF第17—41页（印刷1—25页），第2章原PDF第43—59页（印刷27—43页），包括第2章全部13道挑战题；第9—10章未译。
- 状态：前八章文字初译已入库，第2章已有5组TikZ矢量示意，第3章已有6组；仍有许多复杂数学图、摄影照片及第一章图形待处理，未完成数学终审和整书PDF质量验收；相关事实见 progress.md、quality-check.md。
- 构建：`latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`。源代码使用本项目内官方 ElegantBook 4.7 类文件；封面为专属 TikZ 矢量图。
- 原版 PDF 不纳入仓库；当前译稿仅供有权访问该私有仓库的人内部校订，未取得公开传播或商业出版授权。

## 第2章独立数学回归

`python3 qa/verify_ch02.py` 可在本项目目录中执行，用标准库核验主要计数公式、题号和本章源文件结构；它不检查原著插图是否忠实，也不代替 XeLaTeX/PDF 实际编译验收。

## 第3章专项核验

从本书工程目录运行 `python3 qa/verify_ch03.py`，可检查编号公式、13道挑战题及部分代数、数值不等式。与第二章一样，这类脚本仅作辅助，不代替原图逐幅对照、XeLaTeX三轮编译和源码独立复编。

## 第4章数学核验

从项目根目录运行 `python3 qa/verify_ch04.py`，可重复抽核第4章主要多面体体积公式、棱锥台恒等式和整数立方数分解；此脚本不能证实具体小立方体的三维无重叠装箱，亦不代替TikZ/PDF编译。

## 第5章专项核验

`python3 qa/verify_ch05.py` 可核对第5章主要公式和源文件结构、全部18道挑战题以及8组图形的引用关系。此脚本不能代替原著逐图校对或出版级数学终审。

## 第6章独立数学与结构检查

`python3 qa/verify_ch06.py`：按固定种子验证三圆柱体积、球面几何公式、球径仪半径、球面轨迹和鲁珀特立方体长度关系，及正式公式(6.1)、6.1—6.10的题号与新增TikZ引用。它只验证数学表达与LaTeX结构，并不证明复杂三维装配及插图与原著逐线一致。

## 第7章专项核验

`python3 qa/verify_ch07.py` 检查门格尔海绵、施瓦茨灯笼、完全不全等长方体体积表、第7章9道挑战题及8组TikZ引用；不能据此宣布复杂立体原图或整本PDF完成审核。

## 第8章数学及源文件独立检查

在本书工程根目录运行 `python3 qa/verify_ch08.py`，可核验塑性数、帕多万数列、立方体最少切割次数、圆锥旋转坐标方程、Instant Insanity编码和本章9道挑战题、10组TikZ引用及公式(8.1)。脚本不等同于正文/图像的出版级逐行校验或整书XeLaTeX成品验收。
