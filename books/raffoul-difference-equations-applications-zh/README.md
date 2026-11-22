# 《差分方程及其应用》中文译稿

原著：**Youssef N. Raffoul**, *Difference Equations and Applications*, first edition, Academic Press / Elsevier, 2025。

当前初译：**献辞、前言、完整第1章、完整第2章（习题2.1—2.67）、第3章§3.1—§3.7全章（习题3.1—3.68和本章参考文献），以及第4章§4.1—§4.2至例4.3、习题4.1**。最新可追溯断点：原PDF物理第247页，接续第4章线性系统。第4章其余内容及第5—7章、附录等尚未译；全书数学二校、旧图2.4精确复绘和XeLaTeX/PDF视觉验收仍未通过。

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

**原著仅用于用户授权的内部翻译与核验**，不提交原始PDF，不公开发布版权受限书稿。下一续译断点：原PDF物理第247页§4.2线性方程组，接续例4.3后。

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

## 最新新增源码：原PDF物理第116—183页

- `chapters/chapter-02-part-25.tex`、`chapter-02-part-25-exercises.tex` — §2.5待定系数法、例2.18—2.22、表2.1和习题2.35—2.37；
- `chapters/chapter-02-part-26.tex`、`chapter-02-part-26-exercises.tex` — §2.6参数变分定理及证明、例2.23、习题2.38—2.41；
- `chapters/chapter-02-part-27.tex` — §2.7反求方程、例2.24—2.25、习题2.42—2.46；
- `chapters/chapter-02-part-28.tex`、`chapter-02-part-28-exercises.tex` — §2.8非线性方程变换、例2.26—2.30、习题2.47—2.67；
- `chapters/chapter-02-bibliography.tex` — 原著第2章参考文献；
- `chapters/chapter-03.tex` — 第3章导言与§3.1定义、存在性与唯一性；
- `chapters/chapter-03-part-32.tex`、`chapter-03-part-32-exercises.tex` — §3.2基本Z变换与习题3.1—3.4；
- `chapters/chapter-03-part-33a.tex`、`chapter-03-part-33b.tex`、`chapter-03-part-33-exercises.tex` — §3.3伸缩、移位、初终值及周期变换、例3.2—3.9、习题3.5—3.23。

所有新增文件通过`main.tex`按原书顺序输入。源码已提交与PDF构建成功是不同的质量状态，必须以CI及独立数学复核结果为准。

## 2026-11-22 本轮新增：原PDF物理第183—246页

- `chapters/chapter-03-part-34.tex`、`chapter-03-part-34-exercises.tex` — 卷积、例3.10—3.13、习题3.24—3.28和TikZ系统图；
- `chapters/chapter-03-part-35a.tex`、`chapter-03-part-35b.tex`、`chapter-03-part-35-exercises-a.tex`、`chapter-03-part-35-exercises-b.tex` — 逆Z变换、例3.14—3.28、习题3.29—3.58；
- `chapters/chapter-03-part-35-table.tex` — 原PDF第219页21行Z变换对照表，原著标题误作Laplace另有注释；
- `chapters/chapter-03-part-36a.tex`、`chapter-03-part-36b.tex` — §3.6传递函数、采样和响应、例3.29—3.32及图3.4—3.8；
- `chapters/chapter-03-part-37.tex` — §3.7习题3.59—3.68与参考文献；
- `chapters/chapter-04.tex`、`chapter-04-part-42.tex` — 第4章§4.1、§4.2开篇、例4.1—4.3、习题4.1。

本轮连续覆盖64个原PDF物理页、46道原书编号习题、26个原书例题；新增内容均入库 `main.tex`。数学源印勘误见 `errata.md`，图表复绘见 `figure-audit.md`，当前没有成功PDF构建/六类终审证据，不作出版级完成承诺。
