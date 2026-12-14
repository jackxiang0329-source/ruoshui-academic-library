# 《未解决的数学分析和数论问题》翻译项目

## 项目说明

本目录是《未解决的数学分析和数论问题》的中文翻译排版项目，模板复用自《分析学中的若干问题及其历史》翻译项目（elegantbook + XeLaTeX + MiKTeX）。

## 目录结构

| 文件 | 说明 |
|------|------|
| `未解决的数学分析和数论问题.tex` | 编译主文件，含主体内容、排版设置与附录 |
| [共享旧版模板](../../templates/elegantbook-legacy/) | 文档类及封面绘图 |
| [共享翻译质检规范](../../translations/garding-history-of-analysis-zh/翻译质检规范.md) | 复用原 Gärding 译著的六类质检规则；本专题按自身术语与数学内容增补核验 |

## 内容结构

- 第 1 章《分析与偏微分方程中的七十五个问题》（据 V. Maz'ya 2018 年论文）：
  基本记号、Sobolev 空间、积分算子、线性椭圆算子、非线性椭圆算子、抛物/双曲/一般算子、定常 Stokes 与 Navier--Stokes、表面波理论、杂项
- 第 2 章《数论中的若干未解决问题》（据 Klee \& Wagon《平面几何与数论中的新旧未解决问题》）

问题环境为 `\begin{problem}[可选标题]...\end{problem}`，按节编号（如"问题 1.2.1"）。

## 编译方式

```
xelatex 未解决的数学分析和数论问题.tex
xelatex 未解决的数学分析和数论问题.tex
```

需编译两次以生成目录。

## 章节录入规范

每章按以下结构录入：

```latex
\chapter{章标题}
\section{节标题}

正文中文叙述，短公式用 $...$ 行内，含 \sum/\int/\frac 的大公式用 \[...\] 显示。
定理用 \begin{theorem}{定理名}{label} ... \end{theorem}
证明用 \begin{proof} ... \end{proof}
```

## 待办

- [x] 录入主体内容（75 个分析与 PDE 问题 + 数论问题）
- [ ] 补充原著信息（作者、出版社、年份）
- [ ] 撰写译者序（替换占位文本）
- [ ] 翻译作者序言

## 规范复用与历史

2026-12-14：原本专题的 `翻译质检规范.md` 与 Gärding 译著质检规则的 Git blob 完全相同（`5aa38c99d3777e0d4719d1c1287c58854e013a47`），已撤下重复副本，统一从[原规范](../../translations/garding-history-of-analysis-zh/翻译质检规范.md)读取。[旧路径固定历史版本](https://github.com/jackxiang0329-source/ruoshui-math-analysis/blob/0188f423c800621f01222356b9d1cbb3378c5730/topics/open-analysis-and-number-theory/翻译质检规范.md)可用于追溯，迁移清单保持原样。仅调整文档导航，不更改任何 TeX、PDF、数学内容或既有质检状态。该规范不是本专题数学证明已经通过终审的证据。
