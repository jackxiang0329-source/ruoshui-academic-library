# 物理数学方法：习题与问题

Giampaolo Cicogna，*Exercises and Problems in Mathematical Methods of Physics*（Springer，2018）的中文整理本。原著习题、独立解答与作者简答分列，数学修正均明示来源。

本仓库为**私人研究与校勘项目**。原著及其翻译权归相应权利人所有，未经授权不得公开发行整部译本；不存储原书扫描PDF。

## 书稿结构

| 部分 | 目录与入口 | 内容 |
|---|---|---|
| 正文习题 | `chapters/` | 四章350道题，主题化源文件 |
| 详细解答 | `solutions/` | 350份同号独立解答，主题化源文件 |
| 作者答案、书目与原著资料 | `appendices/` | 四章各一份作者答案（272个题号）、29条文献和原著出版资料 |
| 矢量线图 | `figures/` | 8张编号图的TikZ重绘 |
| 前置材料 | `frontmatter/` | 编者说明与原著前言 |
| 版式 | `main.tex`、`book-style.tex`、`cover-design.tex` | ElegantBook 4.7、A4双面及矢量封面 |

编译：`latexmk -pdfxe -interaction=nonstopmode -halt-on-error -file-line-error main.tex`。

GitHub Actions运行 `.github/workflows/build-pdf.yml`，在XeLaTeX容器内配置中文字体，并通过 `scripts/check_pdf_preflight.py` 逐页检查A4纸型，并检查字体嵌入及中文文本层。只有实际编译和PDF逐页校样通过，才能宣称出版级排版已完成。

## 阅读顺序

前言置于目录之前，目录随后列出四章习题、四章详细解答、原作者答案、参考文献。原著出版资料及原印页码目录移至书末，不与中文目录重复呈现。原作者答案四章小节均有独立目录链接。

## 编辑与质检

- [项目现状与验收门槛](STATUS.md)
- [中文术语与编校规范](docs/editorial-guide.md)
- [188页原书核对台账](docs/eight-round-page-qa.md)
- [数学及原印勘误](docs/errata.md)
- [来源与图示核验](docs/production-notes.md)

精简重复报告与无效文件，但不因追求减少文件数删除重要的原题、数学证明、图示或版权说明。

## 其他独立翻译项目

- [Ron Gordon《复积分：积分与求和的巧妙方法集萃》](books/ron-gordon-complex-integration/README.md)：独立 XeLaTeX 工程。已从作者前言、序章及第一章起始部分开始录入；不影响本书既有 350 道习题和解答。
