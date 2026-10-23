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

模板类文件来自 GitHub 已存在的官方 ElegantBook 4.7 中文适配方案，而非此前使用的自制 `ctexbook` 兼容类。封面采用与原模板相同的 `cover-design.tex`，固定本书专用种子，确保可复编。截至第 9/9 轮，第一卷第 1—333 题、第二卷第 1—230 题的中文初译已纳入主文件，共 563/563 个编号条目（100%题号覆盖；非最终数学/排版验收）。第二卷原著在这部分附带的提示、答案和评注均随题纳入；两卷完整前言、符号表及所有题目的独立数学严格质检仍待完成。第二卷第 31 题以 TikZ 绘制半圆弧示意图。持续直接更新 GitHub 源码；不在本地生成或交付 PDF、ZIP。第 9 轮新增第一卷第 300、308 题原图复核，以及第二卷第 209、214、219、223—230 题的公式、插图及历史开放问题记录（见 quality-check.md）；已完成全部编号题初译，但云端编译、原书非编号材料及全部数学严审仍未验收。



## 六轮逐页逐行严格质检

九轮编号题目初译结束后，另分六轮校核数学与原书逐行完整性。第1/6轮的证实错误、实际修订、核查范围以及待验收项记录在 [`strict-quality-rounds.md`](strict-quality-rounds.md)。编号563/563并不意味着每题原书长答案均已完整译出或数学、插图、XeLaTeX已通过终审。


六轮严格质检继续推进至**第2/6轮**（第一卷57—111、第二卷40—78）；第二轮证实错误、补译遗漏及独立数学证明见 [`strict-quality-rounds.md`](strict-quality-rounds.md)。当前仍不是全部原书提示与答案逐行译完、563题数学终审或XeLaTeX排版验收通过的正式版本。


六轮严格质检已推进至 **第3/6轮**（第一卷112—167、第二卷79—117，共95题）。本轮纠正原印疑误并补回部分缺失证明，记录见 [`strict-quality-rounds.md`](strict-quality-rounds.md)。这不代表全部提示、长答案、插图或成功XeLaTeX构建已完成终审。


六轮严格质检已推进至 **第4/6轮**，本轮核对第一卷168—222、第二卷118—156题，共94题；已直接修订七个题号。完整核查范围、反例、已证实数学修订与未完成的长答案回补记录在 strict-quality-rounds.md。当前仍不能称原书逐行出版级精校或成品XeLaTeX排版全部通过。
