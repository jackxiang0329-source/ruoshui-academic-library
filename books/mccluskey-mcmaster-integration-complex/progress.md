# 翻译进度 / Integration with Complex Numbers

- 原著：Aisling McCluskey、Brian McMaster，Oxford University Press，2022。
- 原始材料：用户提供的 `借助复数的积分：复分析初阶.pdf`，共 283 个 PDF 页面。
- 页码约定：下表的页码均指 PDF 阅读器从 1 开始的页面，不是纸质书页脚页码。
- 已提交：PDF **6、8–11 页**的题献、前言、致授课教师与致学生读者；PDF **14–23 页**，第一章 1.1–1.4 节中文初译（包含全部四节的主要正文、定理、公式与书中对应例子；仍需逐句校对）。
- 下个断点：PDF **第 24 页**，第 2 章 *What are complex numbers?*。

## 章节索引

| 原书部分 | 原 PDF 页面（约） | 状态 |
|---|---|---|
| 版权页、题献、前言、师生说明 | 4–11 | 题献、前言及师生说明中文初译已录入（PDF 6、8–11）；版权页保留书目信息 |
| 第 1 章 Background part A | 14–23 | 中文 LaTeX 初稿已录入；未终审 |
| 第 2 章 What are complex numbers? | 24–53 | 未录入 |
| 第 3 章 Background part B | 54–75 | 未录入 |
| 第 4 章 Complex functions | 76–97 | 未录入 |
| 第 5 章 Background part C | 98–121 | 未录入 |
| 第 6 章 Paths in the complex plane | 122–151 | 未录入 |
| 第 7 章 Cauchy's theorem(s) | 152–173 | 未录入 |
| 第 8 章 Taylor's theorem | 174–191 | 未录入 |
| 第 9 章 Residues | 192–211 | 未录入 |
| 第 10 章 Reality from complexity | 212–265 | 未录入 |
| 第 11 章 The repair shop for broken promises | 266–279 | 未录入 |
| 进一步阅读与索引 | 280–283 | 未录入 |

> 以上后续章节页码由印刷页目录与 PDF 页码的偏移量推算，实际分节边界应以原书页为准。不能用它代替页面级质检结果。

## 文件

- `main.tex`：编译主文件。
- `frontmatter/preface.tex`：题献、前言、致教师和致学生读者的中文初译。
- `chapters/ch01-background-a.tex`：初译正文。
- `quality-check.md`：六项质量状态。

## 继续工作的原则

1. 按英文原书顺序推进，不因完成源码初录而跳过原文中的题、表、图、脚注与证明。
2. 原书数式优先用 LaTeX 手工校对；有疑问另立校勘记录，不直接改写作者原式。
3. 只有通过实际 XeLaTeX 编译及 PDF 逐页抽查，才可把 Q5、Q6 标为通过。
4. 原始 PDF 不提交仓库；私人研究与校勘使用，不代表获得翻译发行许可。
