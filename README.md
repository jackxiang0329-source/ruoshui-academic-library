# 物理数学方法：习题与问题

Giampaolo Cicogna，*Exercises and Problems in Mathematical Methods of Physics*（Springer，2018）的中文整理本。原著习题、独立解答与作者简答分列，数学修正均明示来源。

本仓库为**私人研究与校勘项目**。原著及其翻译权归相应权利人所有，未经授权不得公开发行整部译本；不存储原书扫描PDF。

## 书稿结构

| 部分 | 目录与入口 | 内容 |
|---|---|---|
| 正文习题 | `chapters/` | 四章350道题 |
| 详细解答 | `solutions/` | 350份同号独立解答 |
| 原作者答案与书目 | `appendices/` | 272个不同答案题号、29条参考书目 |
| 矢量线图 | `figures/` | 8张编号图的TikZ重绘 |
| 原著前言等 | `frontmatter/` | 出版信息、前言 |
| 版式 | `main.tex`、`book-style.tex`、`cover-design.tex` | ElegantBook 4.7、A4双面及矢量封面 |

编译：`latexmk -pdfxe -interaction=nonstopmode -halt-on-error -file-line-error main.tex`。

GitHub Actions运行 `.github/workflows/build-pdf.yml`。在实际编译和PDF逐页校验通过之前，不能宣称出版级排版已完成。

## 编辑与质检

- [项目现状与验收门槛](STATUS.md)
- [中文术语与编校规范](docs/editorial-guide.md)
- [188页原书核对台账](docs/eight-round-page-qa.md)
- [数学及原印勘误](docs/errata.md)
- [来源与图示核验](docs/production-notes.md)

精简重复报告与无效文件，但不因追求减少文件数删除重要的原题、数学证明、图示或版权说明。