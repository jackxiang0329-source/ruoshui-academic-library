# 三千弱水 · 数学译著总目录 / Mathematics Translation Catalog

> 最后核对：2026-12-15。本目录列出仍在此仓库维护的图书工程。数学分析译著见[数学分析仓库](https://github.com/jackxiang0329-source/ruoshui-academic-library/tree/main/mathematics/analysis/translations)。表格所列翻译或质检进度来自书籍台账；**未合并 PR 与 main 分支、源码录入与完整数学质检、Release 与最新工作稿，均不可混为一谈**。

**当前收录：20 本**。按 `Ctrl+F` 可搜索中文书名、英文原名、作者或学科。所有英文项目目录名保持不变，以免影响旧链接与自动构建。

## 一、图书速查

| 中文书名（点击进入工程） | 英文原名 | 原著作者 | 领域 | 当前阶段 |
|---|---|---|---|---|
| [《数学可视化：用图像理解数学》](books/math-made-visual-cn/) | *Math Made Visual: Creating Images for Understanding Mathematics* | Claudi Alsina、Roger B. Nelsen | 数学可视化与几何 | 正文与附录译排已完成；新一组六轮严格复核进行到第3/6轮。 |
| [《四边形的宝库》](books/cornucopia-quadrilaterals-zh/) | *A Cornucopia of Quadrilaterals* | Claudi Alsina、Roger B. Nelsen | 平面几何 | main 仅收录前言、第1章及第2章部分初译；工作PR #5 已推进到原PDF物理第271页（第5/6批），尚未合并。 |
| [《证明：一本长篇数学教科书》](books/proofs-long-form-zh/) | *Proofs: A Long-Form Mathematics Textbook* | Jay Cummings | 证明方法与数学基础 | 九章248题完整书稿及出版修订源码已纳入私有主线；待最新整书验收。 |
| [《数学图标：二十个关键图像的探索》](books/icons-of-mathematics-zh/) | *Icons of Mathematics: An Exploration of Twenty Key Images* | Claudi Alsina、Roger B. Nelsen | 几何图示证明与数学可视化 | 20章正文、158道挑战题与158道解答已初译；参考文献160条及作者简介入稿，原书索引经双栏勘误为354条并已完成中英对照首轮翻译；正式中文版页码索引待完成。 |
| [《数学小品（第一卷、第二卷合订本）》](books/mathematical-tapas-zh/) | *Mathematical Tapas: Volume 1 (for Undergraduates) and Volume 2 (From Undergraduate to Graduate Level)* | Jean-Baptiste Hiriart-Urruty | 数学分析、线性代数、凸分析与最优化 | 两卷563个编号题已完成中文初译，第一卷333题、168提示、234个不同答案/评注题号的源结构已核对。第一卷全卷严审本轮将第317题凸C²整平面Monge–Ampère方程的二维Jörgens刚性证明补齐；使用全局Lewy坐标、Cauchy–Riemann方程、Liouville定理并给出全平面条件必要的严格凸半平面反例。第318、319题此前已补完整证明。整卷逐式、XeLaTeX及PDF出版级终验尚未完成。 |
| [《数学太空漫游：21世纪的立体几何》](books/mathematical-space-odyssey-zh/) | *A Mathematical Space Odyssey: Solid Geometry in the 21st Century* | Claudi Alsina、Roger B. Nelsen | 立体几何与数学可视化 | 十章正文、挑战题及129道解答的中文文字初译完成；88条参考文献、390个原著页码索引条目和两位作者简介均已录入；复杂原图、数学及PDF终审仍待完成。 |
| [《数学证明：向高等数学过渡》](books/mathematical-proofs-transition-zh/) | *Mathematical Proofs: A Transition to Advanced Mathematics* | Gary Chartrand、Albert D. Polimeni、Ping Zhang | 数学逻辑、集合论与证明方法 | 第10轮书末材料已初录：前言及第0—19章正文中文初译、567条原著奇数题答案/提示已接入；16条参考文献、33条出处、80条符号索引及原著5页主题索引已录入。全书数学与PDF终审仍未通过。 |
| [《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》](books/slinko-algebra-for-applications-zh/) | *Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression* | Arkadii Slinko | 应用代数、数论与信息安全 | 第6/6轮源级覆盖已完成：376页原著卷首、正文、作者原印题解、26条参考文献及4页术语索引均已录入中文LaTeX工程；正式出版终验仍待完成。 |
| [《一学期概率论教程》](books/misiewicz-probability-zh/) | *A One-Semester Course on Probability* | Jolanta Misiewicz | 概率论、测度论与随机变量 | 第6/6批源码初译已入库：第1—9章、习题题干至375、作者提示及书后资料。PDF尚未验收。 |
| [《伽罗瓦理论导论》](books/hernandez-laszlo-galois-theory-zh/) | *Introduction to Galois Theory* | David Hernandez、Yves Laszlo | 抽象代数、域论与伽罗瓦理论 | 旧译著库的78个原始源码文件已完整迁入主分支 main（未验收）；全书数学终审与正式PDF验收仍未完成。 |
| [《哥德巴赫猜想：选论》](books/goldbach-conjecture-essays-zh/) | *Goldbach's Problem: Selected Topics* | Michael Th. Rassias | 解析数论与哥德巴赫问题 | 18/19 份原始文件已复制并逐项验证 Git SHA；大 PDF 仍留旧仓库，未完成全部文件迁移。 |
| [《数论中未解决的问题》](books/unsolved-number-theory-problems-zh/) | *Unsolved Problems in Number Theory* | Richard K. Guy | 数论、开放问题 | 旧库 29 份原始文件中 28 份已在主分支 main（未验收）按 SHA 核验；1份历史 PDF 仍留源仓库。 |
| [《未解决的数学问题选编》](books/unsolved-mathematical-problems-zh/) | *A Selection of Unsolved Problems in Mathematics: A Compendium of Open Questions* | 编选者待核实 | 数学开放问题、研究题选编 | 旧库 6 份原始文件中 5 份已在主分支 main（未验收）按 SHA 核验；1份历史 PDF 仍留源仓库。 |
| [《未解决的数论及几何问题》](books/unsolved-number-theory-geometry-zh/) | *Old and New Unsolved Problems in Plane Geometry and Number Theory* | Victor Klee、Stan Wagon | 平面几何、数论、开放问题 | 旧库 53 份原始文件中 52 份已在主分支 main（未验收）按 SHA 核验；1份历史 PDF 仍留源仓库。 |
| [《大学生数学奥林匹克竞赛题集》](books/berkovich-math-olympiad-zh/) | *Задачи студенческих математических олимпиад с указаниями и решениями* | 贝尔科维奇、费季、什雷科夫 | 大学数学竞赛、俄语译稿 | 旧库 30 份原始文件中 29 份已在主分支 main（未验收）按 SHA 核验；1份历史 PDF 仍留源仓库。 |
| [《差分方程导论》](books/elaydi-difference-equations-zh/) | *An Introduction to Difference Equations* | Saber Elaydi | 差分方程、离散动力学与数学建模 | 第三版第 1–10 章、附录 A–G 和部分习题的答案与提示已译完。第二十六批译入 46 组选答与提示共 194 条，累积 PDF 248 页。 |
| [《差分方程：理论、应用与进阶专题》](books/mickens-difference-equations-zh/) | *Difference Equations: Theory, Applications and Advanced Topics* | Ronald E. Mickens | 差分方程、离散动力学与数学建模 | 第三版第 1–9 章正文、章末习题和文献说明已译完。第二十六批译入 §§9.5.3–9.7、43 道题和 33 条参考文献，累积 PDF 318 页。 |
| [《差分方程及其应用》](books/raffoul-difference-equations-applications-zh/) | *Difference Equations and Applications* | Youssef N. Raffoul | 差分方程、有限差分、离散动力系统与稳定性 | Raffoul原书第1—7章、附录A、参考文献45条和原书索引243项已有连续中文初译TeX；用户要求的八份续译8/8已实际推送GitHub main，源PDF翻译推进至第544物理页。下一阶段是全书严格质检与PDF编译验收。 |
| [《差分方程：导论与应用》](books/kelley-peterson-difference-equations-zh/) | *Difference Equations: An Introduction with Applications* | Walter G. Kelley、Allan C. Peterson | 差分方程、线性递推、离散动力学及应用 | 仅建成第二版独立ElegantBook项目；上传DjVu在本执行环境无法解码，尚无可追溯的正文译文。 |
| [《数学不可思议的优雅》](books/steinerberger-unreasonable-elegance-zh/) | *The Unreasonable Elegance of Mathematics* | Stefan Steinerberger | 数学文化、数论趣题、数学思想史、数学方法 | 全19章、125题及书末材料文字初译已覆盖；私有主线源码收敛，尚未达到出版验收。 |

## 二、逐书介绍与资源

### 1. 《数学可视化：用图像理解数学》

**英文原名：** *Math Made Visual: Creating Images for Understanding Mathematics*（2006）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 数学可视化与几何

**内容简介：** 借助几何图像、拼图、空间想象和直观构造理解数学。含20章主体内容、课堂可视化专题、挑战题提示与解答、参考文献和索引。

**翻译进度：** 正文与附录译排已完成；新一组六轮严格复核进行到第3/6轮。

**质检说明：** 已完成上一组六轮专项检查；新一组第1—3轮完成，第4—6轮尚未开始。250组图形的中文版PDF逐像素核对尚未全部完成。

**源文件：** [本书工程](books/math-made-visual-cn/) · [进度台账](books/math-made-visual-cn/progress.md) · [质检记录](books/math-made-visual-cn/quality-check.md)
**PDF：** [已发布版本（私有仓库，需有访问权限）](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/book-math-made-visual-cn-latest)
**说明：** Release PDF 对应已发布版本；具体构建状态以 Actions 为准。

### 2. 《四边形的宝库》

**英文原名：** *A Cornucopia of Quadrilaterals*（2020）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 平面几何

**内容简介：** 以四边形为主线，研究内接、外切、双心四边形、梯形、平行四边形、矩形、正方形、特殊构型及数论关联，含定理证明、插图和挑战题。

**翻译进度：** main 仅收录前言、第1章及第2章部分初译；工作PR #5 已推进到原PDF物理第271页（第5/6批），尚未合并。

**质检说明：** 工作分支存在待复绘插图、待核验数学推导和未完成的全书ElegantBook编译；不得把PR进度视为正式Release进度。

**源文件：** [本书工程](books/cornucopia-quadrilaterals-zh/) · [进度台账](books/cornucopia-quadrilaterals-zh/progress.md) · [质检记录](books/cornucopia-quadrilaterals-zh/quality-check.md)
**PDF：** [已发布版本（私有仓库，需有访问权限）](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/book-cornucopia-quadrilaterals-zh-latest)
**尚未合并的续译：** [工作 PR](https://github.com/jackxiang0329-source/ruoshui_math_tran/pull/5)
**说明：** Release 是 main 的历史构建；第5/6批初译只在未合并的PR #5中，下一断点为原PDF物理第272页。

### 3. 《证明：一本长篇数学教科书》

**英文原名：** *Proofs: A Long-Form Mathematics Textbook*  
**原著作者：** Jay Cummings  
**学科方向：** 证明方法与数学基础

**内容简介：** 循序讲解数学证明的直观、直接证明、集合、归纳法、逻辑、逆否命题、反证法、函数、关系与群论初步，并配有练习。

**翻译进度：** 九章248题完整书稿及出版修订源码已纳入私有主线；待最新整书验收。

**质检说明：** 保留既有章节回归与原出版专项检查；最新 XeLaTeX、独立复编、逐页审校及版权尚未验收。

**源文件：** [本书工程](books/proofs-long-form-zh/) · [进度台账](books/proofs-long-form-zh/progress.md) · [质检记录](books/proofs-long-form-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 保留 .migration-pending 发布阻断；不将源码合并视为正式出版。

### 4. 《数学图标：二十个关键图像的探索》

**英文原名：** *Icons of Mathematics: An Exploration of Twenty Key Images*（2011）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 几何图示证明与数学可视化

**内容简介：** 通过二十个具有代表性的平面几何图标探索几何定理、整数、均值不等式、三角恒等式、微积分与趣味数学，含挑战题、解答、参考文献和索引。

**翻译进度：** 20章正文、158道挑战题与158道解答已初译；参考文献160条及作者简介入稿，原书索引经双栏勘误为354条并已完成中英对照首轮翻译；正式中文版页码索引待完成。

**质检说明：** 原著481组图片六批裁切审核覆盖完成，数学挑战题专项已有40道实质补强。本次按出版要求增强纯LaTeX/TikZ蓝金几何封面，扫描20章正文+20份挑战题+20章解答明确草稿残留，清理第1、6章初译类注释；第5章“等轴双曲线”统一为“直角双曲线”，在定义处保留同义词。新增全项目中文出版静态一致性脚本并接入GitHub CI，沿用官方ElegantBook4.7/A4/缺图硬阻断。**未完成完整481图PDF三遍真实编译及逐页出版级视觉/术语/版权终验，不得视为正式可发行版本。**

**源文件：** [本书工程](books/icons-of-mathematics-zh/) · [进度台账](books/icons-of-mathematics-zh/progress.md) · [质检记录](books/icons-of-mathematics-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 2026-10-23私有GitHub main已更新frontmatter/cover-tikz.tex、ch01/ch05/ch06.tex、tools/audit_chinese_publication.py、check-icons-backmatter.yml及出版规范报告qa/publication-polish-2026-10-23.md；只把有证据的过程性文字清除，保留原作者引文和数学题目中的正常表述。仍须解决481原图接入与实际XeLaTeX、索引及全书人工逐页审读。

### 5. 《数学小品（第一卷、第二卷合订本）》

**英文原名：** *Mathematical Tapas: Volume 1 (for Undergraduates) and Volume 2 (From Undergraduate to Graduate Level)*  
**原著作者：** Jean-Baptiste Hiriart-Urruty  
**学科方向：** 数学分析、线性代数、凸分析与最优化

**内容简介：** 合订2016年本科篇和2017年进阶篇，第一卷333题，第二卷222道常规题及8道开放问题；采用官方ElegantBook 4.7中文排版、可复编TikZ原创封面，保留两卷各自题号及原文提示、答案、评注。

**翻译进度：** 两卷563个编号题已完成中文初译，第一卷333题、168提示、234个不同答案/评注题号的源结构已核对。第一卷全卷严审本轮将第317题凸C²整平面Monge–Ampère方程的二维Jörgens刚性证明补齐；使用全局Lewy坐标、Cauchy–Riemann方程、Liouville定理并给出全平面条件必要的严格凸半平面反例。第318、319题此前已补完整证明。整卷逐式、XeLaTeX及PDF出版级终验尚未完成。

**质检说明：** 2026-10-24第一卷第317题：直接对照英文原PDF物理105页题干和165页评论，严格证明在全R²凸C²及det Hessian=1前提下Hessian必为常数。Phi=x+grad f通过强凸最小化为全局C¹同胚，w的Cayley矩阵对称零迹且谱范数<1，w1−iw2导数有界，Liouville得到全部二次解。半平面g(s,t)=s³/6+t²/(2s)严格凸det Hessian=1但非二次，确认全平面条件不能删。25组精确有理SPD矩阵和20组半平面样本在容器独立核验通过；qa/verify_volume1_317.py已加入Actions，源文关键锚点可远端回读。未取得Actions整套通过及完整XeLaTeX/PDF终验。

**源文件：** [本书工程](books/mathematical-tapas-zh/) · [进度台账](books/mathematical-tapas-zh/progress.md) · [质检记录](books/mathematical-tapas-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 本轮推送chapters/volume1-problems-315-333.tex第317题完整Lewy–Liouville证明和局部反例，更新chapters/volume1-original-answers-296-319.tex作者Comment，新增qa/verify_volume1_317.py并接入.github/workflows/build-pdf.yml，且更新quality-check.md、errata.md、progress.md、qa-six-dimensions.md和README。此项是证明债务结清，不是新增原书作者错误；下一优先事项为真实Actions日志、PDF构建、长证明及图形综合验收。

### 6. 《数学太空漫游：21世纪的立体几何》

**英文原名：** *A Mathematical Space Odyssey: Solid Geometry in the 21st Century*（2015）  
**原著作者：** Claudi Alsina、Roger B. Nelsen  
**学科方向：** 立体几何与数学可视化

**内容简介：** 以计数、表示、剖分、平面截面、相交、迭代、运动、投影及折叠与展开为主线，研究多面体、棱柱、棱锥、圆柱、圆锥和球的几何性质，附挑战题、解答、文献及索引。

**翻译进度：** 十章正文、挑战题及129道解答的中文文字初译完成；88条参考文献、390个原著页码索引条目和两位作者简介均已录入；复杂原图、数学及PDF终审仍待完成。

**质检说明：** 八轮后续源码质检已覆盖第1—10章、129道挑战题与解答，以及参考文献和原著索引；修订10处例题环境与1处原著年代误记。原著插图逐幅、中文版页码索引和整书XeLaTeX/PDF终审仍未完成，不能宣告出版级合格。

**源文件：** [本书工程](books/mathematical-space-odyssey-zh/) · [进度台账](books/mathematical-space-odyssey-zh/progress.md) · [质检记录](books/mathematical-space-odyssey-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 源码存于私有仓库，保留原始来源；当前无核实的正式PDF Release，未表示取得公开出版授权。

### 7. 《数学证明：向高等数学过渡》

**英文原名：** *Mathematical Proofs: A Transition to Advanced Mathematics*（2018）  
**原著作者：** Gary Chartrand、Albert D. Polimeni、Ping Zhang  
**学科方向：** 数学逻辑、集合论与证明方法

**内容简介：** 2018年第四版，涵盖数学交流、集合与逻辑、各种证明方法、等价关系、函数、集合基数、数论、组合数学、微积分、群论，以及补充的环论、线性代数、实复数与拓扑章节。

**翻译进度：** 第10轮书末材料已初录：前言及第0—19章正文中文初译、567条原著奇数题答案/提示已接入；16条参考文献、33条出处、80条符号索引及原著5页主题索引已录入。全书数学与PDF终审仍未通过。

**质检说明：** 原著第四版全部章节与567条原书答案/提示已录入；书末参考文献16条、图文出处33条、符号索引80条、主题索引407主词/349分项。第10轮已按专项要求改为固定可编辑的A4 TikZ学术封面，统一中文术语表，扫描146份排印章节/答案源码并清理确定的编辑状态语及8.45错误提示，保留原著原有填空和可追溯勘误；术语和行文仍须逐句复核。项目静态/数学自动回归为23组，GitHub Actions在步骤运行前失败，真实XeLaTeX构建、PDF视觉验收、全书数学逐题终审及独立复编均未通过。

**源文件：** [本书工程](books/mathematical-proofs-transition-zh/) · [进度台账](books/mathematical-proofs-transition-zh/progress.md) · [质检记录](books/mathematical-proofs-transition-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 基于用户上传的622页第四版PDF；原著译稿仅存放私有仓库，不上传原书PDF；第16—19章为本PDF所附在线章节。

### 8. 《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》

**英文原名：** *Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression*（2020）  
**原著作者：** Arkadii Slinko  
**学科方向：** 应用代数、数论与信息安全

**内容简介：** 以整数与素数、密码学、群、有限域和多项式为数学基础，介绍秘密共享、纠错码、数字指纹与信息压缩；第二版含 GAP 计算实例、附录和习题解答。

**翻译进度：** 第6/6轮源级覆盖已完成：376页原著卷首、正文、作者原印题解、26条参考文献及4页术语索引均已录入中文LaTeX工程；正式出版终验仍待完成。

**质检说明：** 原著376/376物理PDF页已完成八轮源级数学审校台账，原著数学勘误M001—M206；八轮后五次遗留问题的具体LaTeX/GAP/术语/图题/索引源码修订已全部推送（5/5）。第五次新添按中文重排真实页码自动生成的中文版目录、编译日志/引用稳定性强制PDF预检及qa/run_publication_acceptance.py逐份数学回归与双份洁净源码各三轮XeLaTeX可执行验收程序。ctexbook双目录四页小样实际三次XeLaTeX成功、A4及链接检查通过，但完整译稿因私有仓库在当前容器无法检出、GAP缺失及GitHub Actions无runner失败（重试attempt2）仍未运行全部Python回归/整书XeLaTeX/真正整书PDF逐页视觉或洁净复编。最终状态：五次修复源码改动已完成，出版级真实验收未完成且明确阻塞。

**源文件：** [本书工程](books/slinko-algebra-for-applications-zh/) · [进度台账](books/slinko-algebra-for-applications-zh/progress.md) · [质检记录](books/slinko-algebra-for-applications-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 原著Springer 2020年第二版、376页PDF；源文件位于私有仓库，未提交受版权保护的原版PDF。PDF以远端Actions实际结果为准。

### 9. 《一学期概率论教程》

**英文原名：** *A One-Semester Course on Probability*（2025）  
**原著作者：** Jolanta Misiewicz  
**学科方向：** 概率论、测度论与随机变量

**内容简介：** 以单学期为目标介绍组合计数、概率空间、离散与连续分布、数学期望、随机变量参数、特征函数、极限定理以及测度扩张、条件期望；包含习题提示与答案。

**翻译进度：** 第6/6批源码初译已入库：第1—9章、习题题干至375、作者提示及书后资料。PDF尚未验收。

**质检说明：** 已建立跨章数学质检清单；编译与完整数学终审尚未通过。

**源文件：** [本书工程](books/misiewicz-probability-zh/) · [进度台账](books/misiewicz-probability-zh/progress.md) · [质检记录](books/misiewicz-probability-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 私有ElegantBook研读译稿；需进一步核验公式、排版与授权。

### 10. 《伽罗瓦理论导论》

**英文原名：** *Introduction to Galois Theory*（2024）  
**原著作者：** David Hernandez、Yves Laszlo  
**学科方向：** 抽象代数、域论与伽罗瓦理论

**内容简介：** 原著第1—13章中文译排工程，含前言、习题与解答、书后资料、分章节 TeX 和出版级质量审核台账。

**翻译进度：** 旧译著库的78个原始源码文件已完整迁入主分支 main（未验收）；全书数学终审与正式PDF验收仍未完成。

**质检说明：** 78个文件的目标目录Git Tree SHA与来源目录完全相同；不代表图形、XeLaTeX整书构建、全书数学证明和版权许可已通过终验。

**源文件：** [本书工程](books/hernandez-laszlo-galois-theory-zh/) · [进度台账](books/hernandez-laszlo-galois-theory-zh/progress.md) · [质检记录](books/hernandez-laszlo-galois-theory-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 历史来源：math-book-translations/图书翻译/伽罗瓦理论导论【Hernandez-Laszlo】；原版源目录Git Tree为18e749ea20dc7ae5e7dfa080cbb8fd3a2bd9b513；原仓库保持不变。

### 11. 《哥德巴赫猜想：选论》

**英文原名：** *Goldbach's Problem: Selected Topics*（2017）  
**原著作者：** Michael Th. Rassias  
**学科方向：** 解析数论与哥德巴赫问题

**内容简介：** 哥德巴赫猜想选论的中文译排源码，保留 LaTeX、图片和历史排版文件。

**翻译进度：** 18/19 份原始文件已复制并逐项验证 Git SHA；大 PDF 仍留旧仓库，未完成全部文件迁移。

**质检说明：** 迁入文件 SHA 一致；数学推导、出版用 XeLaTeX 编译、PDF 视觉校验及公开授权均未验收。

**源文件：** [本书工程](books/goldbach-conjecture-essays-zh/) · [进度台账](books/goldbach-conjecture-essays-zh/progress.md) · [质检记录](books/goldbach-conjecture-essays-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 原项目位于 math-book-translations/图书翻译/哥德巴赫猜想：选论，旧 PDF 原样留存；受 .migration-pending 门禁保护。

### 12. 《数论中未解决的问题》

**英文原名：** *Unsolved Problems in Number Theory*  
**原著作者：** Richard K. Guy  
**学科方向：** 数论、开放问题

**内容简介：** Guy 著作的中文译排工程，包含论题、章节内容、图示与索引。

**翻译进度：** 旧库 29 份原始文件中 28 份已在主分支 main（未验收）按 SHA 核验；1份历史 PDF 仍留源仓库。

**质检说明：** 目前仅通过源码和素材 Git SHA 校验；全书数学、中文、图片、XeLaTeX、PDF视觉与授权审查仍待完成。

**源文件：** [本书工程](books/unsolved-number-theory-problems-zh/) · [进度台账](books/unsolved-number-theory-problems-zh/progress.md) · [质检记录](books/unsolved-number-theory-problems-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 源目录：math-book-translations/图书翻译/数论中未解决的问题；旧仓库和完整 Git 历史暂保留，迁入工程设置发布门禁。

### 13. 《未解决的数学问题选编》

**英文原名：** *A Selection of Unsolved Problems in Mathematics: A Compendium of Open Questions*  
**原著作者：** 编选者待核实  
**学科方向：** 数学开放问题、研究题选编

**内容简介：** 数学开放问题选编工程，保留原稿正文、文献和相应排版配置。

**翻译进度：** 旧库 6 份原始文件中 5 份已在主分支 main（未验收）按 SHA 核验；1份历史 PDF 仍留源仓库。

**质检说明：** 目前仅通过源码和素材 Git SHA 校验；全书数学、中文、图片、XeLaTeX、PDF视觉与授权审查仍待完成。

**源文件：** [本书工程](books/unsolved-mathematical-problems-zh/) · [进度台账](books/unsolved-mathematical-problems-zh/progress.md) · [质检记录](books/unsolved-mathematical-problems-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 源目录：math-book-translations/图书翻译/未解决的数学问题；旧仓库和完整 Git 历史暂保留，迁入工程设置发布门禁。

### 14. 《未解决的数论及几何问题》

**英文原名：** *Old and New Unsolved Problems in Plane Geometry and Number Theory*  
**原著作者：** Victor Klee、Stan Wagon  
**学科方向：** 平面几何、数论、开放问题

**内容简介：** 按照来源目录保留原始 LaTeX 文稿、48幅图形和对应排版配置。

**翻译进度：** 旧库 53 份原始文件中 52 份已在主分支 main（未验收）按 SHA 核验；1份历史 PDF 仍留源仓库。

**质检说明：** 目前仅通过源码和素材 Git SHA 校验；全书数学、中文、图片、XeLaTeX、PDF视觉与授权审查仍待完成。

**源文件：** [本书工程](books/unsolved-number-theory-geometry-zh/) · [进度台账](books/unsolved-number-theory-geometry-zh/progress.md) · [质检记录](books/unsolved-number-theory-geometry-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 源目录：math-book-translations/图书翻译/未解决的数论及几何问题；旧仓库和完整 Git 历史暂保留，迁入工程设置发布门禁。

### 15. 《大学生数学奥林匹克竞赛题集》

**英文原名：** *Задачи студенческих математических олимпиад с указаниями и решениями*  
**原著作者：** 贝尔科维奇、费季、什雷科夫  
**学科方向：** 大学数学竞赛、俄语译稿

**内容简介：** 保留俄语原书的中文译排章稿、提示、解答、书目、双语标题和插图素材。

**翻译进度：** 旧库 30 份原始文件中 29 份已在主分支 main（未验收）按 SHA 核验；1份历史 PDF 仍留源仓库。

**质检说明：** 目前仅通过源码和素材 Git SHA 校验；全书数学、中文、图片、XeLaTeX、PDF视觉与授权审查仍待完成。

**源文件：** [本书工程](books/berkovich-math-olympiad-zh/) · [进度台账](books/berkovich-math-olympiad-zh/progress.md) · [质检记录](books/berkovich-math-olympiad-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 源目录：math-book-translations/图书翻译/贝尔科维奇大学生数学奥林匹克竞赛题集（俄语翻译）；旧仓库和完整 Git 历史暂保留，迁入工程设置发布门禁。

### 16. 《差分方程导论》

**英文原名：** *An Introduction to Difference Equations*（2005）  
**原著作者：** Saber Elaydi  
**学科方向：** 差分方程、离散动力学与数学建模

**内容简介：** 以一阶差分方程和离散动力系统为起点，讨论线性方程、稳定性、振荡、渐近分析、控制理论与应用。

**翻译进度：** 第三版第 1–10 章、附录 A–G 和部分习题的答案与提示已译完。第二十六批译入 46 组选答与提示共 194 条，累积 PDF 248 页。

**质检说明：** 已核对第二十六批原文、公式与版面，ElegantBook 与 XeLaTeX 构建成功，私有预发布附件 SHA-256 与成品一致。

**源文件：** [本书工程](books/elaydi-difference-equations-zh/) · [进度台账](books/elaydi-difference-equations-zh/progress.md) · [质检记录](books/elaydi-difference-equations-zh/quality-check.md)
**PDF：** [已发布版本（私有仓库，需有访问权限）](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-26/elaydi-difference-equations-zh.pdf)
**说明：** 第三版，Springer。从原印第 517 页「Maple 程序」续译。

### 17. 《差分方程：理论、应用与进阶专题》

**英文原名：** *Difference Equations: Theory, Applications and Advanced Topics*（2015）  
**原著作者：** Ronald E. Mickens  
**学科方向：** 差分方程、离散动力学与数学建模

**内容简介：** 从差分学与常差分方程出发，介绍线性与非线性递推、偏差分方程、模型应用及进阶专题。

**翻译进度：** 第三版第 1–9 章正文、章末习题和文献说明已译完。第二十六批译入 §§9.5.3–9.7、43 道题和 33 条参考文献，累积 PDF 318 页。

**质检说明：** 已核对第二十六批原文、公式与版面，ElegantBook 与 XeLaTeX 构建成功，私有预发布附件 SHA-256 与成品一致。

**源文件：** [本书工程](books/mickens-difference-equations-zh/) · [进度台账](books/mickens-difference-equations-zh/progress.md) · [质检记录](books/mickens-difference-equations-zh/quality-check.md)
**PDF：** [已发布版本（私有仓库，需有访问权限）](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-26/mickens-difference-equations-zh.pdf)
**说明：** 第三版，CRC Press。从原印第 515 页附录「常用数学关系式」续译。

### 18. 《差分方程及其应用》

**英文原名：** *Difference Equations and Applications*（2025）  
**原著作者：** Youssef N. Raffoul  
**学科方向：** 差分方程、有限差分、离散动力系统与稳定性

**内容简介：** 研究差分演算、线性差分方程、Z 变换、差分系统、稳定性、Lyapunov 函数和参数变分法，附 Banach 空间基础。

**翻译进度：** Raffoul原书第1—7章、附录A、参考文献45条和原书索引243项已有连续中文初译TeX；用户要求的八份续译8/8已实际推送GitHub main，源PDF翻译推进至第544物理页。下一阶段是全书严格质检与PDF编译验收。

**质检说明：** 原PDF物理第9—544页的前言、七章、附录A、45条书目和243项双语词条已有初译源码。原书数学疑点经局部核查并记录；但所有习题严格求解、逐句逐式校勘、旧图2.4与5.1—5.7准确复绘、XeLaTeX成功构建、PDF视觉及CI均未最终验收。

**源文件：** [本书工程](books/raffoul-difference-equations-applications-zh/) · [进度台账](books/raffoul-difference-equations-applications-zh/progress.md) · [质检记录](books/raffoul-difference-equations-applications-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 用户提供Raffoul 2025版544物理页；PDF第1—8页版权/出版信息等非正文材料未完整逐页翻译；索引保留原版印刷页码，尚未映射中文PDF新页码。8份逐批状态见books/raffoul-difference-equations-applications-zh/translation-batches-8.md。另一本Kelley–Peterson DjVu当前未可靠解码，正文0页。

### 19. 《差分方程：导论与应用》

**英文原名：** *Difference Equations: An Introduction with Applications*（2001）  
**原著作者：** Walter G. Kelley、Allan C. Peterson  
**学科方向：** 差分方程、线性递推、离散动力学及应用

**内容简介：** 第二版差分方程教材；书目已核实，源文件章节、公式、图形与习题须待逐页读取后完整记录。

**翻译进度：** 仅建成第二版独立ElegantBook项目；上传DjVu在本执行环境无法解码，尚无可追溯的正文译文。

**质检说明：** 本轮再次尝试PyMuPDF、ImageMagick及文件阅读服务，源DjVu仍无可核实页面；翻译正文0页，六类质量与编译均未验收。

**源文件：** [本书工程](books/kelley-peterson-difference-equations-zh/) · [进度台账](books/kelley-peterson-difference-equations-zh/progress.md) · [质检记录](books/kelley-peterson-difference-equations-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 第二版，Academic Press，2001；作者依据公开书目确认，仍需与上传 DjVu 扉页交叉验证。

### 20. 《数学不可思议的优雅》

**英文原名：** *The Unreasonable Elegance of Mathematics*（2025）  
**原著作者：** Stefan Steinerberger  
**学科方向：** 数学文化、数论趣题、数学思想史、数学方法

**内容简介：** 以数学的优美与形式结构为主线，介绍帕斯卡三角形、整数谜题、元胞自动机、公理与证明、无穷级数、不同的无穷、蒙特卡罗方法、混沌、概率与博弈、匹配及知识边界。原著19章，239页PDF，另有前言、文献和索引。

**翻译进度：** 全19章、125题及书末材料文字初译已覆盖；私有主线源码收敛，尚未达到出版验收。

**质检说明：** 全书文字初译已覆盖，开始第一轮源文对照出版级二校；已记录E001—E037原著/排印/原文OCR问题。第3章Collatz图已由精确大整数轨迹TikZ重绘，第59/114/115/288/289条书目数学标题已修；其他原图、逐页双语数学终校及XeLaTeX/PDF正式验收仍未完成。

**源文件：** [本书工程](books/steinerberger-unreasonable-elegance-zh/) · [进度台账](books/steinerberger-unreasonable-elegance-zh/progress.md) · [质检记录](books/steinerberger-unreasonable-elegance-zh/quality-check.md)
**PDF：** 暂无已核实的正式 Release，需查看 [综合学术文库 Actions（历史子项目工作流须另行启用）](https://github.com/jackxiang0329-source/ruoshui-academic-library/actions)。
**说明：** 原PR #39固定提交 69dd10960f0d057be4b63a403bcc3fc01127b44c 的完整私有书稿；.migration-pending 阻止通用Release构建，独立预览仅供审校。保留英文原书索引页码，不代表中文索引或版权通过。

## 三、后续新增图书的维护方法

1. 每本新书继续使用 `books/<book-id>/`，英文短目录名不必改成中文。保存 `README.md`、`main.tex`、`progress.md` 和 `quality-check.md`。
2. 在 [`books/catalog.json`](books/catalog.json) 的 `books` 数组新增一条记录，填写中文名、英文原名、原著作者、学科、内容简介、进度及可信的文件链接；未核实的出版年、PDF 和 PR 填 `null`，**不要臆测**。
3. 运行 `python3 scripts/update_book_catalog.py` 重新生成本页；运行 `python3 scripts/update_book_catalog.py --check` 检查有无遗漏、重复书目和过期目录。
4. 更新每本书自己的进度台账后，及时同步索引中的 `status`、`qa`；本目录仅为索引，**以对应项目最新 `progress.md`、`quality-check.md` 和 GitHub Actions 为准**。

**版权提醒：** 这个目录仅索引私有仓库内源码与已授权可访问的构建产物，不表示译稿或原书已经取得对外公开出版、转载或商业使用的许可。

