# 三千弱水 · 数学译著总目录 / Mathematics Translation Catalog

> 最后核对：2026-10-23。本目录只列出 GitHub 私有仓库 `math_tran` 中已存在的图书工程。表格所列翻译或质检进度来自书籍台账；**未合并 PR 与 main 分支、源码录入与完整数学质检、Release 与最新工作稿，均不可混为一谈**。

**当前收录：5 本**。按 `Ctrl+F` 可搜索中文书名、英文原名、作者或学科。所有英文项目目录名保持不变，以免影响旧链接与自动构建。

## 一、图书速查

| 中文书名（点击进入工程） | 英文原名 | 原著作者 | 领域 | 当前阶段 |
|---|---|---|---|---|
| [《数学可视化：用图像理解数学》](books/math-made-visual-cn/) | *Math Made Visual: Creating Images for Understanding Mathematics* | Claudi Alsina、Roger B. Nelsen | 数学可视化与几何 | 正文与附录译排已完成；新一组六轮严格复核进行到第3/6轮。 |
| [《通俗易懂的高等数学》](books/mooculus-calculus-zh/) | *MOOCULUS: Calculus* | Jim Fowler、Bart Snapp | 微积分 | 第0—15章和参考答案已入主分支；六轮144页基线成品质检已记录完成，仍持续校订。 |
| [《四边形的宝库》](books/cornucopia-quadrilaterals-zh/) | *A Cornucopia of Quadrilaterals* | Claudi Alsina、Roger B. Nelsen | 平面几何 | main 仅收录前言、第1章及第2章部分初译；工作PR #5 已推进到原PDF物理第271页（第5/6批），尚未合并。 |
| [《证明：一本长篇数学教科书》](books/proofs-long-form-zh/) | *Proofs: A Long-Form Mathematics Textbook* | Jay Cummings | 证明方法与数学基础 | 计划10轮；第1/10轮（第一章1.1—1.4、28道习题）已合并到main，其余部分未译。 |
| [《数学图标：二十个关键图像的探索》](books/icons-of-mathematics-zh/) | *Icons of Mathematics: An Exploration of Twenty Key Images* | Claudi Alsina、Roger B. Nelsen | 几何图示证明与数学可视化 | 20章正文、158道挑战题与158道解答已初译；参考文献160条及作者简介入稿，原书索引经双栏勘误为354条并已完成中英对照首轮翻译；正式中文版页码索引待完成。 |

## 二、逐书介绍与资源

### 1. 《数学可视化：用图像理解数学》

**英文原名：** *Math Made Visual: Creating Images for Understanding Mathematics*（2006）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 数学可视化与几何

**内容简介：** 借助几何图像、拼图、空间想象和直观构造理解数学。含20章主体内容、课堂可视化专题、挑战题提示与解答、参考文献和索引。

**翻译进度：** 正文与附录译排已完成；新一组六轮严格复核进行到第3/6轮。

**质检说明：** 第二轮数学专项6/6批完成，40道题实质补强。全481组原书图片六批严检当前第4/6批：已审324组源PDF图号与裁切，累计修正133组；本批第14—16章68组修订62组（第14章8、第15章20、第16章34）。剩余157组（第17—20章63、书末解答附图94）待审。书末4组S14.4、S15.1、S16.3、S16.8坐标越过648pt原书页界待处理；GitHub仍缺481组PNG，官方ElegantBook 4.7、XeLaTeX三轮及中文版PDF印前终验尚未通过。

**源文件：** [本书工程](books/math-made-visual-cn/) · [进度台账](books/math-made-visual-cn/progress.md) · [质检记录](books/math-made-visual-cn/quality-check.md)
**PDF：** [已发布版本（私有仓库，需有访问权限）](https://github.com/jackxiang0329-source/math_tran/releases/tag/book-math-made-visual-cn-latest)
**说明：** 本批私有GitHub修复62处第14—16章源图裁切、生成qa/figure-audit-round04.md中68组全部逐图检查记录，并将第4批加入CI静态检查。下批5/6审核第17—20章63组。原著图号/裁切检查不等同完整版中文图片PDF出版质检。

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

**质检说明：** 第二轮数学专项6/6批已覆盖，累计40道题有实质补强。481组原书图片独立专项现到第3/6批：第1—3批共审256组原版PDF图号和裁切，第3批第10—13章90组确认并修正40组（第10章3、第11章11、第12章19、第13章7）；三批合计71组裁切修正。剩225组待核验，书末S14.4、S15.1、S16.3、S16.8四组旧坐标越过PDF页界。GitHub仍缺481幅PNG，官方ElegantBook 4.7、XeLaTeX及中文版A4图文PDF终验尚未完成。

**源文件：** [本书工程](books/icons-of-mathematics-zh/) · [进度台账](books/icons-of-mathematics-zh/progress.md) · [质检记录](books/icons-of-mathematics-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [GitHub Actions](https://github.com/jackxiang0329-source/math_tran/actions)。
**说明：** 本轮GitHub直接推送第10—13章40处裁切修正、qa/figure-audit-round03.md中全部90组逐图台账，新增第3批CI静态核查；第4批应继续正文第14—16章68组。只代表原书裁切层质检，不代表出版级完整中文图片PDF已通过。

## 三、后续新增图书的维护方法

1. 每本新书继续使用 `books/<book-id>/`，英文短目录名不必改成中文。保存 `README.md`、`main.tex`、`progress.md` 和 `quality-check.md`。
2. 在 [`books/catalog.json`](books/catalog.json) 的 `books` 数组新增一条记录，填写中文名、英文原名、原著作者、学科、内容简介、进度及可信的文件链接；未核实的出版年、PDF 和 PR 填 `null`，**不要臆测**。
3. 运行 `python3 scripts/update_book_catalog.py` 重新生成本页；运行 `python3 scripts/update_book_catalog.py --check` 检查有无遗漏、重复书目和过期目录。
4. 更新每本书自己的进度台账后，及时同步索引中的 `status`、`qa`；本目录仅为索引，**以对应项目最新 `progress.md`、`quality-check.md` 和 GitHub Actions 为准**。

**版权提醒：** 这个目录仅索引私有仓库内源码与已授权可访问的构建产物，不表示译稿或原书已经取得对外公开出版、转载或商业使用的许可。

