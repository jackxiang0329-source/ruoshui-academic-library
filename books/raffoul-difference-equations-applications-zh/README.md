# 《差分方程及其应用》中文译稿

原著：**Youssef N. Raffoul**, *Difference Equations and Applications*, first edition, Academic Press / Elsevier, 2025。

当前初译：献辞、前言、完整第1章及第2章至原PDF物理第116页（§2.4.4习题2.34）。第一章35道习题和第二章习题2.1—2.34均已录入。图2.3—2.6尚未准确复绘；XeLaTeX、PDF视觉、完整数学终审均未验收。严格数学终审及完整PDF视觉验收尚未完成；第2章其余部分、第3—7章、附录、文献与索引仍未翻译。

## 源码唯一入口及文件

- `main.tex` — 唯一正式编译入口；
- `frontmatter.tex` — 献辞、完整前言、章节关系图（TikZ）；
- `chapters/chapter-01.tex` — 第一章开篇（上轮已译）；
- `chapters/chapter-01-part-11.tex` — §1.1后半部，原PDF22—28页；
- `chapters/chapter-01-part-12.tex` — §1.2，原PDF28—34页；
- `chapters/chapter-01-part-13.tex` — §1.3，原PDF34—45页；
- `chapters/chapter-01-part-14.tex` — §1.4，原PDF45—57页；
- `chapters/chapter-02.tex` — 第2章§2.1一阶差分方程（原PDF58—65页）；
- `chapters/chapter-02-part-21-apps.tex` — §2.1.2应用（原PDF66—72页，在§2.1.3前截止）；
- `chapters/chapter-02-part-21-logistic.tex` — §2.1.3离散Logistic模型开篇（物理72—75页）及原印勘误；
- `progress.md`、`quality-check.md`、`terminology.md`、`errata.md`、`figure-audit.md`：精确范围及六类质检证据。

## 编译与边界

采用官方ElegantBook 4.7，A4纸、XeLaTeX、Noto/Fandol中文字体。可在本目录用 `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` 实编，或从仓库GitHub Actions的“Build changed math books”检查。**未取得成功构建与PDF图像逐页核对之前不得标称出版权通过。**

**原著仅用于用户授权的内部翻译与核验**，不提交原始PDF，不公开发布版权受限书稿。下一续译断点：原PDF物理第116页§2.5待定系数法的开头（随后接第117页）。

## 本轮新增的权威章节文件（PDF物理76—105页）

- `chapters/chapter-02-part-21-logistic-cont.tex`：Logistic模型及分岔；
- `chapters/chapter-02-part-21-exercises.tex`：习题2.4—2.16；
- `chapters/chapter-02-part-22.tex`：参数变分法、定理、证明与例题；
- `chapters/chapter-02-part-22-exercises.tex`：习题2.17—2.20；
- `chapters/chapter-02-part-23.tex`、`chapters/chapter-02-part-23-cont.tex`：高阶差分方程及习题2.21—2.23；
- `chapters/chapter-02-part-24.tex`：常系数方程与互异实根定理。

原印数学疑点有独立推导，见 `errata.md`；图形和构建状态见 `figure-audit.md`、`quality-check.md`。本书仍在私有仓库按章增量维护。

### 本轮追加（源PDF物理106—116页）

- `chapters/chapter-02-part-24-cont.tex`：Fibonacci通解、重根和复根、原著例2.14—2.17；
- `chapters/chapter-02-part-24-exercises.tex`：§2.4.4原著习题2.24—2.34全部题目与子问。

本轮从源PDF第76页续至第116页，文字和数学公式完成初译；数学二校、图2.3—2.6复绘、出版PDF编译均未通过完整验收。
