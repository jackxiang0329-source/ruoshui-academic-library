# 《差分方程及其应用》中文译稿

原著：**Youssef N. Raffoul**, *Difference Equations and Applications*, first edition, Academic Press / Elsevier, 2025。

现阶段：**献辞与前言、原著第1章（PDF物理页17—57）已完成逐页初译；第2章§2.1及§2.1.2（PDF物理页58—72，止于§2.1.3之前）已初译**；第一章14个例题、35道练习、定理及证明、公式和两张表已进入XeLaTeX源码。严格数学终审及完整PDF视觉验收尚未完成；第2章其余部分、第3—7章、附录、文献与索引仍未翻译。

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

**原著仅用于用户授权的内部翻译与核验**，不提交原始PDF，不公开发布版权受限书稿。下一续译断点：原PDF物理第76页§2.1.3剩余的图2.3及后续内容。
