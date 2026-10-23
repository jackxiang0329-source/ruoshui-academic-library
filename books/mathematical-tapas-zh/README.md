# 《数学小品》合订本 —— Mathematical Tapas Volumes 1 & 2

- 作者：Jean-Baptiste Hiriart-Urruty
- 英文原书：*Mathematical Tapas*, Volume 1 (for Undergraduates), Springer 2016；Volume 2 (From Undergraduate to Graduate Level), Springer 2017。
- 本项目：使用 `math_tran/templates/elegantbook` 的 ElegantBook 4.7 中文配置及随机种子 TikZ 封面；A4、XeLaTeX 编译。两卷合订，按卷保留原书题号。
- 原文及版权：两卷均为受版权保护的 Springer 著作；本仓库只保存中文研读译稿和必要的 LaTeX 源码，不上传用户提供的原版 PDF，且不表示拥有公开出版或商业传播的翻译授权。
- 进度与勘误：[progress.md](progress.md) / [quality-check.md](quality-check.md)。

## 九轮边界

| 轮次 | 第一卷（共 333 题） | 第二卷（222 题 + 8 道开放问题） |
|---|---|---|
| 1 | 1—37 | 1—26 |
| 2 | 38—74 | 27—52 |
| 3 | 75—111 | 53—78 |
| 4 | 112—148 | 79—104 |
| 5 | 149—185 | 105—130 |
| 6 | 186—222 | 131—156 |
| 7 | 223—259 | 157—182 |
| 8 | 260—296 | 183—208 |
| 9 | 297—333 | 209—230 |

**轮次范围是目标，不是完成声明**。每题须包含原书实际提供的题干、提示、答案与评注；对不存在的原书解答不擅自添加。可进一步另行撰写独立解答，须标明“译者补充”。

## 构建

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
```

模板类文件来自 GitHub 已存在的官方 ElegantBook 4.7 中文适配方案，而非此前使用的自制 `ctexbook` 兼容类。封面采用与原模板相同的 `cover-design.tex`，固定本书专用种子，确保可复编。截至第 8/9 轮，第一卷第 1—296 题、第二卷第 1—208 题的中文初译已纳入主文件，共 504/563 个编号条目（89.52%）。第二卷原著在这部分附带的提示、答案和评注均随题纳入；两卷完整前言、符号表及所有题目的独立数学严格质检仍待完成。第二卷第 31 题以 TikZ 绘制半圆弧示意图。持续直接更新 GitHub 源码；不在本地生成或交付 PDF、ZIP。第 8 轮源书校勘新增第一卷第 267、271、275、277、283 题和第二卷第 183、184、188、195、198、202、205、206 题的原版图像核对及数学条件疑点（见 quality-check.md）；云端编译与全部题目严格数学终审仍未验收。

