# 卓里奇《数学分析与自然科学问题》（2011）习题全解

这是既有“卓里奇《数学分析》两卷习题详解”项目中的**独立附册**。

书目：Vladimir Zorich, *Mathematical Analysis of Problems in the Natural Sciences*, Springer 2011, DOI 10.1007/978-3-642-14813-2。

## 习题覆盖

对照用户上传的 148 页英文 PDF，原书唯一单列的 “Exercises” 小节为 Part I, Chapter 2, §2.7，原书印刷页 16–18（上传 PDF 第 29–31 页）。该节 1–10 题已全部给出独立中文详细解答；第 6 题的 (a)–(d) 四小问分别解决，共 13 个独立解答单元。

- [main.tex](main.tex)：独立 ElegantBook 编译入口。
- [solutions.tex](solutions.tex)：原书 10 题的证明、计算、假设及关键勘误。
- [quality-check.md](quality-check.md)：逐题完成情况与质量限制。

## 编译

在本目录运行 XeLaTeX（CTeX、ElegantBook 等依赖同旧项目）。设置 TEXINPUTS 以指向仓库根目录的 templates/elegantbook，再以 latexmk -xelatex main.tex 编译。

## 必须保留的注释

- 第 5 题原式右端为**质量流率**，原书却把左端称作速度。已分开给出体积流率、质量流率、平均速度及 Poiseuille 推导；维度检查不能单独导出全部数值常数。
- 第 9 题 \(\nu/T\) 并非真正无量纲，需借助 \(h/k_B\)；频率谱最大值与波长谱最大值位置不同。
- 第 10 题用题设的 \(h\)，并非标准约化 \(\hbar\)。

本附册**不改变**原有两卷 759 道习题的主稿、题号及其 CSV 台账。首次草拟与针对量纲的逻辑检查已完成；尚未进行独立专家终验或 XeLaTeX 编译 / PDF 逐页视觉审校。不可宣称出版级质检通过。
