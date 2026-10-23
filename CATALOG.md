# 三千弱水 · 数学译著总目录 / Mathematics Translation Catalog

> 最后核对：2026-10-23。本目录只列出 GitHub 私有仓库 `math_tran` 中已存在的图书工程。表格所列翻译或质检进度来自书籍台账；**未合并 PR 与 main 分支、源码录入与完整数学质检、Release 与最新工作稿，均不可混为一谈**。

**当前收录：6 本**。按 `Ctrl+F` 可搜索中文书名、英文原名、作者或学科。所有英文项目目录名保持不变，以免影响旧链接与自动构建。

## 一、图书速查

| 中文书名（点击进入工程） | 英文原名 | 原著作者 | 领域 | 当前阶段 |
|---|---|---|---|---|
| [《数学可视化：用图像理解数学》](books/math-made-visual-cn/) | *Math Made Visual: Creating Images for Understanding Mathematics* | Claudi Alsina、Roger B. Nelsen | 数学可视化与几何 | 正文与附录译排已完成；新一组六轮严格复核进行到第3/6轮。 |
| [《通俗易懂的高等数学》](books/mooculus-calculus-zh/) | *MOOCULUS: Calculus* | Jim Fowler、Bart Snapp | 微积分 | 第0—15章和参考答案已入主分支；六轮144页基线成品质检已记录完成，仍持续校订。 |
| [《四边形的宝库》](books/cornucopia-quadrilaterals-zh/) | *A Cornucopia of Quadrilaterals* | Claudi Alsina、Roger B. Nelsen | 平面几何 | main 仅收录前言、第1章及第2章部分初译；工作PR #5 已推进到原PDF物理第271页（第5/6批），尚未合并。 |
| [《证明：一本长篇数学教科书》](books/proofs-long-form-zh/) | *Proofs: A Long-Form Mathematics Textbook* | Jay Cummings | 证明方法与数学基础 | 计划10轮；第1/10轮（第一章1.1—1.4、28道习题）已合并到main，其余部分未译。 |
| [《数学图标：二十个关键图像的探索》](books/icons-of-mathematics-zh/) | *Icons of Mathematics: An Exploration of Twenty Key Images* | Claudi Alsina、Roger B. Nelsen | 几何图示证明与数学可视化 | 20章正文、158道挑战题与158道解答已初译；参考文献160条及作者简介入稿，原书索引经双栏勘误为354条并已完成中英对照首轮翻译；正式中文版页码索引待完成。 |
| [《数学小品（第一卷、第二卷合订本）》](books/mathematical-tapas-zh/) | *Mathematical Tapas: Volume 1 (for Undergraduates) and Volume 2 (From Undergraduate to Graduate Level)* | Jean-Baptiste Hiriart-Urruty | 数学分析、线性代数、凸分析与最优化 | 九轮翻译第3/9轮：第一卷第1—111题、第二卷第1—78题，累计189/563个编号条目已有中文初译（33.57%）；原书相应提示/答案/评注一并录入，完整前言与逐题数学质检尚未完成。 |

## 二、逐书介绍与资源

### 1. 《数学可视化：用图像理解数学》

**英文原名：** *Math Made Visual: Creating Images for Understanding Mathematics*（2006）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 数学可视化与几何

**内容简介：** 借助几何图像、拼图、空间想象和直观构造理解数学。含20章主体内容、课堂可视化专题、挑战题提示与解答、参考文献和索引。

**翻译进度：** 正文与附录译排已完成；新一组六轮严格复核进行到第3/6轮。

**质检说明：** 数学解答6批累计40道实质补强、原书插图6批481/481组裁切审校完成（共248组坐标调整）。本轮成书阶段已安装与用户权威ZIP逐字节一致的官方ElegantBook 4.7，修复缺PNG时静默丢图问题；新增私有PDF→481幅PNG及SHA-256来源清单→三轮XeLaTeX→实际PDF A4及图像数量检查的手动GitHub Actions流水线。源书347页PDF SHA-256已实际核验；仓库仍缺481幅PNG及私有Release原书资产，云端真实三轮编译未执行成功，图中文字中文化/版权/成品PDF逐页终检尚未完成。

**源文件：** [本书工程](books/math-made-visual-cn/) · [进度台账](books/math-made-visual-cn/progress.md) · [质检记录](books/math-made-visual-cn/quality-check.md)
**PDF：** [已发布版本（私有仓库，需有访问权限）](https://github.com/jackxiang0329-source/math_tran/releases/tag/book-math-made-visual-cn-latest)
**说明：** 2026-10-23直接推送官方ElegantBook4.7（Git blob ad8bb9ce1d0669c8846cc90708901b823aedb72e）、两个显式缺图错误宏、私有提图与逐PNG哈希验证工具、手动build-icons-private.yml及qa/private-build-handoff.md。实际私有GitHub构建需先在标签icons-original-private的私有Release附上icons-original.pdf（或配置ICONS_SOURCE_PDF_URL Secret），本轮未将原书PDF/PNG入Git；不得视为正式出版完成。

### 2. 《通俗易懂的高等数学》

**英文原名：** *MOOCULUS: Calculus*（2014）  
**原著作者：** Jim Fowler、Bart Snapp  
**学科方向：** 微积分

**内容简介：** 面向微积分初学者，覆盖函数、极限、连续性、导数、求导法则、最优化、线性近似、原函数、定积分及其应用；中文工程含第0—15章与参考答案。

**翻译进度：** 第0—15章和参考答案已入主分支；六轮144页基线成品质检已记录完成，仍持续校订。

**质检说明：** 六轮成品质检完成；习题数量对应核对不等于612道习题的全部解法均已独立证明，专项复核需继续看最新报告。

**源文件：** [本书工程](books/mooculus-calculus-zh/) · [进度台账](books/mooculus-calculus-zh/README.md) · [质检记录](books/mooculus-calculus-zh/第6轮严格质检报告.md)
**PDF：** [已发布版本（私有仓库，需有访问权限）](https://github.com/jackxiang0329-source/math_tran/releases/tag/book-mooculus-calculus-zh-latest)
**说明：** 原著采用CC BY-NC-SA 3.0；请保留仓库中原署名、许可与修订说明。

### 3. 《四边形的宝库》

**英文原名：** *A Cornucopia of Quadrilaterals*（2020）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 平面几何

**内容简介：** 以四边形为主线，研究内接、外切、双心四边形、梯形、平行四边形、矩形、正方形、特殊构型及数论关联，含定理证明、插图和挑战题。

**翻译进度：** main 仅收录前言、第1章及第2章部分初译；工作PR #5 已推进到原PDF物理第271页（第5/6批），尚未合并。

**质检说明：** 工作分支存在待复绘插图、待核验数学推导和未完成的全书ElegantBook编译；不得把PR进度视为正式Release进度。

**源文件：** [本书工程](books/cornucopia-quadrilaterals-zh/) · [进度台账](books/cornucopia-quadrilaterals-zh/progress.md) · [质检记录](books/cornucopia-quadrilaterals-zh/quality-check.md)
**PDF：** [已发布版本（私有仓库，需有访问权限）](https://github.com/jackxiang0329-source/math_tran/releases/tag/book-cornucopia-quadrilaterals-zh-latest)
**尚未合并的续译：** [工作 PR](https://github.com/jackxiang0329-source/math_tran/pull/5)
**说明：** Release 是 main 的历史构建；第5/6批初译只在未合并的PR #5中，下一断点为原PDF物理第272页。

### 4. 《证明：一本长篇数学教科书》

**英文原名：** *Proofs: A Long-Form Mathematics Textbook*  
**原著作者：** Jay Cummings  
**学科方向：** 证明方法与数学基础

**内容简介：** 循序讲解数学证明的直观、直接证明、集合、归纳法、逻辑、逆否命题、反证法、函数、关系与群论初步，并配有练习。

**翻译进度：** 计划10轮；第1/10轮（第一章1.1—1.4、28道习题）已合并到main，其余部分未译。

**质检说明：** 首轮源码与部分数学内容已检查；整书XeLaTeX成品PDF尚未验收。

**源文件：** [本书工程](books/proofs-long-form-zh/) · [进度台账](books/proofs-long-form-zh/progress.md) · [质检记录](books/proofs-long-form-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [GitHub Actions](https://github.com/jackxiang0329-source/math_tran/actions)。
**说明：** 当前没有经核实的该书Release；成品PDF须待Actions实际构建通过后提供。

### 5. 《数学图标：二十个关键图像的探索》

**英文原名：** *Icons of Mathematics: An Exploration of Twenty Key Images*（2011）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 几何图示证明与数学可视化

**内容简介：** 通过二十个具有代表性的平面几何图标探索几何定理、整数、均值不等式、三角恒等式、微积分与趣味数学，含挑战题、解答、参考文献和索引。

**翻译进度：** 20章正文、158道挑战题与158道解答已初译；参考文献160条及作者简介入稿，原书索引经双栏勘误为354条并已完成中英对照首轮翻译；正式中文版页码索引待完成。

**质检说明：** 第二轮数学解答专项6/6批完成，共40道题实质补强。全部481组原著图片**六批源PDF图号与裁切专项6/6已全部覆盖**：正文387组、书末解答94组，累计248组裁切坐标经修正（7+24+40+62+22+93）；最终第6批94组改框93组，S14.4、S15.1、S16.3、S16.8四处原页越界与主体错位已修复。481组图号唯一、页内边界合法。**但GitHub仍缺481组PNG，图内中文化、版权、官方ElegantBook 4.7、XeLaTeX三轮及中文版PDF逐页印前视觉验收均未完成，不能作为正式出版稿。**

**源文件：** [本书工程](books/icons-of-mathematics-zh/) · [进度台账](books/icons-of-mathematics-zh/progress.md) · [质检记录](books/icons-of-mathematics-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [GitHub Actions](https://github.com/jackxiang0329-source/math_tran/actions)。
**说明：** 2026-10-23直接推送第6/6批解答94组源图复核、93组裁切修订及qa/figure-audit-round06.md，已在CI接入全部6批映射的静态检查；完整六批原书图像裁切层已结束。下一阶段须合规导入PNG、官方模板编译、对成品PDF进行逐页图片与图中文字终检。

### 6. 《数学小品（第一卷、第二卷合订本）》

**英文原名：** *Mathematical Tapas: Volume 1 (for Undergraduates) and Volume 2 (From Undergraduate to Graduate Level)*  
**原著作者：** Jean-Baptiste Hiriart-Urruty  
**学科方向：** 数学分析、线性代数、凸分析与最优化

**内容简介：** 合订2016年本科篇和2017年进阶篇，第一卷333题，第二卷222道常规题及8道开放问题；采用官方ElegantBook 4.7中文排版、可复编TikZ原创封面，保留两卷各自题号及原文提示、答案、评注。

**翻译进度：** 九轮翻译第3/9轮：第一卷第1—111题、第二卷第1—78题，累计189/563个编号条目已有中文初译（33.57%）；原书相应提示/答案/评注一并录入，完整前言与逐题数学质检尚未完成。

**质检说明：** 第3轮已完成新增63题题号覆盖、关键公式原页核查及疑点记录；第一卷第77、83、86、98、103、106题和第二卷第57、63、67、68题另记源书勘误。全部189题独立复核及GitHub XeLaTeX成品验收尚未完成。

**源文件：** [本书工程](books/mathematical-tapas-zh/) · [进度台账](books/mathematical-tapas-zh/progress.md) · [质检记录](books/mathematical-tapas-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [GitHub Actions](https://github.com/jackxiang0329-source/math_tran/actions)。
**说明：** 两卷原书版权均保留翻译权，仅作私有研究校订。第3/9轮新增37+26题，仅向GitHub提交LaTeX与Markdown，不在本地生成PDF或ZIP；下轮接第一卷112题、第二卷79题。

## 三、后续新增图书的维护方法

1. 每本新书继续使用 `books/<book-id>/`，英文短目录名不必改成中文。保存 `README.md`、`main.tex`、`progress.md` 和 `quality-check.md`。
2. 在 [`books/catalog.json`](books/catalog.json) 的 `books` 数组新增一条记录，填写中文名、英文原名、原著作者、学科、内容简介、进度及可信的文件链接；未核实的出版年、PDF 和 PR 填 `null`，**不要臆测**。
3. 运行 `python3 scripts/update_book_catalog.py` 重新生成本页；运行 `python3 scripts/update_book_catalog.py --check` 检查有无遗漏、重复书目和过期目录。
4. 更新每本书自己的进度台账后，及时同步索引中的 `status`、`qa`；本目录仅为索引，**以对应项目最新 `progress.md`、`quality-check.md` 和 GitHub Actions 为准**。

**版权提醒：** 这个目录仅索引私有仓库内源码与已授权可访问的构建产物，不表示译稿或原书已经取得对外公开出版、转载或商业使用的许可。

