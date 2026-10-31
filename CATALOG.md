# 三千弱水 · 物理译著总目录 / Physics Translation Catalog

此目录仅索引私有仓库主分支中真实存在的书稿。源码录入、数学复核、真实PDF编译和出版授权是不同阶段。

最后核对：2026-10-31；共 3 本。

| 中文书名 | 英文原名 | 作者 | 方向 | 当前阶段 |
|---|---|---|---|---|
| [《物理数学方法：习题与问题》](books/cicogna-mathematical-methods/README.md) | *Exercises and Problems in Mathematical Methods of Physics* | Giampaolo Cicogna | 数学物理方法、泛函分析与复分析 | 主分支已录入四章350道习题及350份同号详解，并保存作者答案与参考文献。 |
| [《复积分：积分与求和的巧妙方法集萃》](books/ron-gordon-complex-integration/README.md) | *Complex Integration: A Compendium of Smart and Little-Known Techniques for Evaluating Integrals and Sums* | Ron Gordon | 复分析、积分计算与求和技巧 | 前言、序章及第一至第五章中文源码已录入，覆盖原 PDF 第 220 页，含第五章全部15道习题；第六章（原PDF221–255）尚待翻译。 |
| [《借助复数的积分：复分析初阶》](books/mccluskey-mcmaster-integration-complex/README.md) | *Integration with Complex Numbers: A Primer on Complex Analysis* | Aisling McCluskey、Brian McMaster | 复分析、复积分、留数定理与实积分 | 第1章（原PDF第14–23页）1.1–1.4节中文LaTeX初稿已录入；第2–11章与前置资料尚待翻译。 |

## 分书详细资料

### 《物理数学方法：习题与问题》

- 原著作者：Giampaolo Cicogna；出版年：2018
- 内容简介：希尔伯特空间、复变量、傅里叶与拉普拉斯方法、微分方程及群论的习题与独立详解。
- 翻译进度：主分支已录入四章350道习题及350份同号详解，并保存作者答案与参考文献。
- 质量状态：已建立结构与题号静态检查；逐题独立数学终审、GitHub Actions整书成功构建和逐页出版校样未完成。
- [源码入口](books/cicogna-mathematical-methods/README.md) · [进度](books/cicogna-mathematical-methods/progress.md) · [质检](books/cicogna-mathematical-methods/quality-check.md)
- PDF：尚无已核实的仓库Release，成功构建后从Actions下载。
- 说明：私人研究与校勘用途；未经许可不公开发行。

### 《复积分：积分与求和的巧妙方法集萃》

- 原著作者：Ron Gordon；出版年：2023
- 内容简介：涵盖复积分、留数与围道方法、积分变换和渐近方法的中文翻译工程。
- 翻译进度：前言、序章及第一至第五章中文源码已录入，覆盖原 PDF 第 220 页，含第五章全部15道习题；第六章（原PDF221–255）尚待翻译。
- 质量状态：前五章累计820个带编号公式、27幅TikZ图及各章习题已做源码静态检查；部分数学结果独立数值/符号核验，原书重要错误已标注；数学逐式终审、完整XeLaTeX/PDF验收均未完成。
- [源码入口](books/ron-gordon-complex-integration/README.md) · [进度](books/ron-gordon-complex-integration/progress.md) · [质检](books/ron-gordon-complex-integration/quality-check.md)
- PDF：尚无已核实的仓库Release，成功构建后从Actions下载。
- 说明：仅限私人研究与校勘；原著及翻译权归相应权利人。

### 《借助复数的积分：复分析初阶》

- 原著作者：Aisling McCluskey、Brian McMaster；出版年：2022
- 内容简介：以复数、复函数与路径积分为基础，逐步建立柯西理论、泰勒与洛朗展开、留数方法和实定积分求值技术。
- 翻译进度：第1章（原PDF第14–23页）1.1–1.4节中文LaTeX初稿已录入；第2–11章与前置资料尚待翻译。
- 质量状态：已建立章节源码与进度记录；逐句核对、数学终审、XeLaTeX编译及PDF出版验收尚未完成。
- [源码入口](books/mccluskey-mcmaster-integration-complex/README.md) · [进度](books/mccluskey-mcmaster-integration-complex/progress.md) · [质检](books/mccluskey-mcmaster-integration-complex/quality-check.md)
- PDF：尚无已核实的仓库Release，成功构建后从Actions下载。
- 说明：私人研究与校勘用途；原著及翻译权归权利人，未经许可不公开发行。

## 登记新书

新项目放入 books/<book-id>/，包含 main.tex、README.md、progress.md、quality-check.md；同步 books/catalog.json 和本目录。使用 python3 scripts/update_book_catalog.py 及 --check。

注意：未经授权不得公开发行原著或整书译本。
