# 三千弱水 · 数学译著总目录 / Mathematics Translation Catalog

> 最后核对：2026-10-24。本目录只列出 GitHub 私有仓库 `math_tran` 中已存在的图书工程。表格所列翻译或质检进度来自书籍台账；**未合并 PR 与 main 分支、源码录入与完整数学质检、Release 与最新工作稿，均不可混为一谈**。

**当前收录：8 本**。按 `Ctrl+F` 可搜索中文书名、英文原名、作者或学科。所有英文项目目录名保持不变，以免影响旧链接与自动构建。

## 一、图书速查

| 中文书名（点击进入工程） | 英文原名 | 原著作者 | 领域 | 当前阶段 |
|---|---|---|---|---|
| [《数学可视化：用图像理解数学》](books/math-made-visual-cn/) | *Math Made Visual: Creating Images for Understanding Mathematics* | Claudi Alsina、Roger B. Nelsen | 数学可视化与几何 | 正文与附录译排已完成；新一组六轮严格复核进行到第3/6轮。 |
| [《通俗易懂的高等数学》](books/mooculus-calculus-zh/) | *MOOCULUS: Calculus* | Jim Fowler、Bart Snapp | 微积分 | 第0—15章和参考答案已入主分支；六轮144页基线成品质检已记录完成，仍持续校订。 |
| [《四边形的宝库》](books/cornucopia-quadrilaterals-zh/) | *A Cornucopia of Quadrilaterals* | Claudi Alsina、Roger B. Nelsen | 平面几何 | main 仅收录前言、第1章及第2章部分初译；工作PR #5 已推进到原PDF物理第271页（第5/6批），尚未合并。 |
| [《证明：一本长篇数学教科书》](books/proofs-long-form-zh/) | *Proofs: A Long-Form Mathematics Textbook* | Jay Cummings | 证明方法与数学基础 | 计划10轮；第1/10轮（第一章1.1—1.4、28道习题）已合并到main，其余部分未译。 |
| [《数学图标：二十个关键图像的探索》](books/icons-of-mathematics-zh/) | *Icons of Mathematics: An Exploration of Twenty Key Images* | Claudi Alsina、Roger B. Nelsen | 几何图示证明与数学可视化 | 20章正文、158道挑战题与158道解答已初译；参考文献160条及作者简介入稿，原书索引经双栏勘误为354条并已完成中英对照首轮翻译；正式中文版页码索引待完成。 |
| [《数学小品（第一卷、第二卷合订本）》](books/mathematical-tapas-zh/) | *Mathematical Tapas: Volume 1 (for Undergraduates) and Volume 2 (From Undergraduate to Graduate Level)* | Jean-Baptiste Hiriart-Urruty | 数学分析、线性代数、凸分析与最优化 | 两卷563道编号题已有中文初译，第一卷168条提示及234条答案评注按题号收录。第二卷本轮按原书物理201—206页进一步修复第196—200题：196—198的三份独立严格证明和原著评论/反例，199—200原版公式编号及扩展实值具体反例。全部两卷逐页终审、整书ElegantBook PDF及复编仍未完成。 |
| [《数学太空漫游：21世纪的立体几何》](books/mathematical-space-odyssey-zh/) | *A Mathematical Space Odyssey: Solid Geometry in the 21st Century* | Claudi Alsina、Roger B. Nelsen | 立体几何与数学可视化 | 十章正文、挑战题及129道解答的中文文字初译完成；88条参考文献、390个原著页码索引条目和两位作者简介均已录入；复杂原图、数学及PDF终审仍待完成。 |
| [《数学证明：向高等数学过渡》](books/mathematical-proofs-transition-zh/) | *Mathematical Proofs: A Transition to Advanced Mathematics* | Gary Chartrand、Albert D. Polimeni、Ping Zhang | 数学逻辑、集合论与证明方法 | 第10轮书末材料已初录：前言及第0—19章正文中文初译、567条原著奇数题答案/提示已接入；16条参考文献、33条出处、80条符号索引及原著5页主题索引已录入。全书数学与PDF终审仍未通过。 |

## 二、逐书介绍与资源

### 1. 《数学可视化：用图像理解数学》

**英文原名：** *Math Made Visual: Creating Images for Understanding Mathematics*（2006）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 数学可视化与几何

**内容简介：** 借助几何图像、拼图、空间想象和直观构造理解数学。含20章主体内容、课堂可视化专题、挑战题提示与解答、参考文献和索引。

**翻译进度：** 正文与附录译排已完成；新一组六轮严格复核进行到第3/6轮。

**质检说明：** 已完成上一组六轮专项检查；新一组第1—3轮完成，第4—6轮尚未开始。250组图形的中文版PDF逐像素核对尚未全部完成。

**源文件：** [本书工程](books/math-made-visual-cn/) · [进度台账](books/math-made-visual-cn/progress.md) · [质检记录](books/math-made-visual-cn/quality-check.md)
**PDF：** [已发布版本（私有仓库，需有访问权限）](https://github.com/jackxiang0329-source/math_tran/releases/tag/book-math-made-visual-cn-latest)
**说明：** Release PDF 对应已发布版本；具体构建状态以 Actions 为准。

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

**质检说明：** 原著481组图片六批裁切审核覆盖完成，数学挑战题专项已有40道实质补强。本次按出版要求增强纯LaTeX/TikZ蓝金几何封面，扫描20章正文+20份挑战题+20章解答明确草稿残留，清理第1、6章初译类注释；第5章“等轴双曲线”统一为“直角双曲线”，在定义处保留同义词。新增全项目中文出版静态一致性脚本并接入GitHub CI，沿用官方ElegantBook4.7/A4/缺图硬阻断。**未完成完整481图PDF三遍真实编译及逐页出版级视觉/术语/版权终验，不得视为正式可发行版本。**

**源文件：** [本书工程](books/icons-of-mathematics-zh/) · [进度台账](books/icons-of-mathematics-zh/progress.md) · [质检记录](books/icons-of-mathematics-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [GitHub Actions](https://github.com/jackxiang0329-source/math_tran/actions)。
**说明：** 2026-10-23私有GitHub main已更新frontmatter/cover-tikz.tex、ch01/ch05/ch06.tex、tools/audit_chinese_publication.py、check-icons-backmatter.yml及出版规范报告qa/publication-polish-2026-10-23.md；只把有证据的过程性文字清除，保留原作者引文和数学题目中的正常表述。仍须解决481原图接入与实际XeLaTeX、索引及全书人工逐页审读。

### 6. 《数学小品（第一卷、第二卷合订本）》

**英文原名：** *Mathematical Tapas: Volume 1 (for Undergraduates) and Volume 2 (From Undergraduate to Graduate Level)*  
**原著作者：** Jean-Baptiste Hiriart-Urruty  
**学科方向：** 数学分析、线性代数、凸分析与最优化

**内容简介：** 合订2016年本科篇和2017年进阶篇，第一卷333题，第二卷222道常规题及8道开放问题；采用官方ElegantBook 4.7中文排版、可复编TikZ原创封面，保留两卷各自题号及原文提示、答案、评注。

**翻译进度：** 两卷563道编号题已有中文初译，第一卷168条提示及234条答案评注按题号收录。第二卷本轮按原书物理201—206页进一步修复第196—200题：196—198的三份独立严格证明和原著评论/反例，199—200原版公式编号及扩展实值具体反例。全部两卷逐页终审、整书ElegantBook PDF及复编仍未完成。

**质检说明：** 2026-10-24第196—200题：196一维凸包可微及二维|x|反例，197恢复原式(1)(2)和作者非光滑例并证全局极小充要性，198恢复投影可微性全部推导及Bunt–Motzkin作者文献、保留原版内点误答边界勘误；199恢复原著(1)(2)、译者Hessian另标199.A；200恢复(1)(2)、实值/扩展实值范围及原作者F=0或+∞的实际反例。两套本地有限数学回归通过，196—198局部A4 XeLaTeX双遍通过且哈希一致。GitHub Actions步骤前失败，整书Q5/Q6仍未验收。

**源文件：** [本书工程](books/mathematical-tapas-zh/) · [进度台账](books/mathematical-tapas-zh/progress.md) · [质检记录](books/mathematical-tapas-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [GitHub Actions](https://github.com/jackxiang0329-source/math_tran/actions)。
**说明：** 新增chapters/volume2-supplement-196.tex、197.tex、198.tex，均已由chapters/volume2-problems-196-208.tex接入；qa/verify_196_198.py、qa/verify_199_200.py已实跑并加入build-pdf.yml数学预检，qa/smoke_196_198.tex双遍XeLaTeX成功。原著源页、原印勘误、六类QA证据见original-coverage.md、errata.md、qa-six-dimensions.md及quality-check.md。下轮按原版物理207页起检查201—218长答案与评注。

### 7. 《数学太空漫游：21世纪的立体几何》

**英文原名：** *A Mathematical Space Odyssey: Solid Geometry in the 21st Century*（2015）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 立体几何与数学可视化

**内容简介：** 以计数、表示、剖分、平面截面、相交、迭代、运动、投影及折叠与展开为主线，研究多面体、棱柱、棱锥、圆柱、圆锥和球的几何性质，附挑战题、解答、文献及索引。

**翻译进度：** 十章正文、挑战题及129道解答的中文文字初译完成；88条参考文献、390个原著页码索引条目和两位作者简介均已录入；复杂原图、数学及PDF终审仍待完成。

**质检说明：** 八轮后续源码质检已覆盖第1—10章、129道挑战题与解答，以及参考文献和原著索引；修订10处例题环境与1处原著年代误记。原著插图逐幅、中文版页码索引和整书XeLaTeX/PDF终审仍未完成，不能宣告出版级合格。

**源文件：** [本书工程](books/mathematical-space-odyssey-zh/) · [进度台账](books/mathematical-space-odyssey-zh/progress.md) · [质检记录](books/mathematical-space-odyssey-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [GitHub Actions](https://github.com/jackxiang0329-source/math_tran/actions)。
**说明：** 源码存于私有仓库，保留原始来源；当前无核实的正式PDF Release，未表示取得公开出版授权。

### 8. 《数学证明：向高等数学过渡》

**英文原名：** *Mathematical Proofs: A Transition to Advanced Mathematics*（2018）  
**原著作者：** Gary Chartrand、Albert D. Polimeni、Ping Zhang  
**学科方向：** 数学逻辑、集合论与证明方法

**内容简介：** 2018年第四版，涵盖数学交流、集合与逻辑、各种证明方法、等价关系、函数、集合基数、数论、组合数学、微积分、群论，以及补充的环论、线性代数、实复数与拓扑章节。

**翻译进度：** 第10轮书末材料已初录：前言及第0—19章正文中文初译、567条原著奇数题答案/提示已接入；16条参考文献、33条出处、80条符号索引及原著5页主题索引已录入。全书数学与PDF终审仍未通过。

**质检说明：** 原书567条奇数题答案/提示及参考文献16、出处33、符号索引80、主题索引407主词/349分项已录入。第10轮逐项复核：订正18.10关键非严格不等号；对原书19.26假命题提供可追溯反例与正确版本，修复19.29(b)记号；又发现并补严原书18.65对空紧集遗漏的证明。新增17.17线性组合、17.30矩阵复合、18.37二次复根、19.13四点拓扑等精算，项目专属Python回归已扩至12组。Actions仍在Runner步骤前失败，12组测试与XeLaTeX尚无CI通过证据；全书数学、插图、排版终审未完成。 本轮又补严原书18.27 Heine–Borel证明的空集/空子覆盖情形，且17.25求导算子对零次多项式的公式补独立译校注；第16—19章94条在线答案题号逐号匹配，回归由12组增至14组（仅源码提交、未实跑CI）。 最新第10轮专项审校确认原著19.7(a)的min-距离除M2外也违背三角公理M4，译稿保留原作者原答并把完整公理判定单标为译校补充；17.17/17.30测试增加TeX公式锚点，19.6度量变换样本网格及18.52有限开子覆盖漏点加入，项目回归现为17组。仍缺少CI实跑与整书PDF终验。 本轮第18.11定理完善非零有理数的选择步骤；19.5题保留原书提示，并以独立译校补证严格分类讨论三角不等式，证明题设函数确为度量。对四元素样本穷举64组三点组合，回归脚本扩为19组，新增源码内容关联检查；尚无CI测试及XeLaTeX实际通过证据。

**源文件：** [本书工程](books/mathematical-proofs-transition-zh/) · [进度台账](books/mathematical-proofs-transition-zh/progress.md) · [质检记录](books/mathematical-proofs-transition-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [GitHub Actions](https://github.com/jackxiang0329-source/math_tran/actions)。
**说明：** 基于用户上传的622页第四版PDF；原著译稿仅存放私有仓库，不上传原书PDF；第16—19章为本PDF所附在线章节。

## 三、后续新增图书的维护方法

1. 每本新书继续使用 `books/<book-id>/`，英文短目录名不必改成中文。保存 `README.md`、`main.tex`、`progress.md` 和 `quality-check.md`。
2. 在 [`books/catalog.json`](books/catalog.json) 的 `books` 数组新增一条记录，填写中文名、英文原名、原著作者、学科、内容简介、进度及可信的文件链接；未核实的出版年、PDF 和 PR 填 `null`，**不要臆测**。
3. 运行 `python3 scripts/update_book_catalog.py` 重新生成本页；运行 `python3 scripts/update_book_catalog.py --check` 检查有无遗漏、重复书目和过期目录。
4. 更新每本书自己的进度台账后，及时同步索引中的 `status`、`qa`；本目录仅为索引，**以对应项目最新 `progress.md`、`quality-check.md` 和 GitHub Actions 为准**。

**版权提醒：** 这个目录仅索引私有仓库内源码与已授权可访问的构建产物，不表示译稿或原书已经取得对外公开出版、转载或商业使用的许可。

