# 《证明：一本长篇数学教科书》中文译稿

- 原著：Jay Cummings，*Proofs: A Long-Form Mathematics Textbook*。
- 输入：用户提供的 330 页 PDF（扉页和目录占 4 页，正文从 PDF 第 5 页开始）。
- 结构：A4、官方 ElegantBook 4.7（2026-05-01）字体适配版、XeLaTeX；图形以可编辑的 TikZ 为主。保留 `elegantbook_upstream_original.cls` 作为未修改的官方原件，`elegantbook_legacy_compat.cls` 用于回滚，`elegant_proofs_compat.tex` 用于数学结果共享编号。
- 主文件：`main.tex`；章节：`chapters/`；图形：`figures/`。
- 进度与质检：见 `progress.md`、`quality-check.md`。
- 此仓库为 Private，不上传原著 PDF 或编译出的 PDF/ZIP。编译产物交由仓库 GitHub Actions 管理。
- 版权与使用：译稿用于私人研读、校勘与排版；不宣称拥有原书的公开发行或商业利用授权。

### 翻译原著对照与数学审读

本书此前的 main 基线已有官方 ElegantBook 4.7 云端编译与静态核验记录；本次六轮新增修订汇集在尚未合并的 PR #28，不能沿用历史成功状态视作最新源码已验收。第一、二章的增量校勘见 [校勘报告](qa/editorial_ch01_ch02_report.md)，相应数学检查运行 `python3 qa/verify_ch01_ch02_editorial.py`。

### 逐章出版前校勘进度

前两章增量校勘参见 [第一、二章报告](qa/editorial_ch01_ch02_report.md)，第三、四章参见 [第三、四章报告](qa/editorial_ch03_ch04_report.md)。本轮增加独立数学回归 `python3 qa/verify_ch03_ch04_editorial.py`，并修复归纳法章原书三角形骨牌及凹多边形剖分的图义缺漏。数学有限验证、完整 PDF 编译与原文逐句人工终审是不同的验收层次。


### 逐章严格数学与原著对照（第三批）

第五、六章（PDF 159—215页）的来源数学错误与中文误译，现已专门登记在 [第五、六章校勘报告](qa/editorial_ch05_ch06_report.md)，可复验数学及真值表检查入口为 `python3 qa/verify_ch05_ch06_editorial.py`。此次只在 GitHub 维护 LaTeX、源码质检及 CI，不在用户本地生成 PDF/ZIP。


### 《证明》六轮出版前终审：第 4/6 轮

第七、八章在保留未合并 PR #21 的已复核插图、习题勘误基础上，修正习题8.12(a)错误的 `x/5+2` 为英文原著 `x^5+2`，以及第七章Chomp示意的行列定位错误。详见 [第七八章校勘报告](qa/editorial_ch07_ch08_report.md)；验证入口 `python3 qa/verify_ch07_ch08_editorial.py`。当前为堆叠PR，整书GitHub构建及独立ZIP复编待成功日志，未本地生成文件。


### 《证明》六轮出版前终审：第 5/6 轮

第九章与群论导论核对原著PDF第295—330页，继承PR #22的六幅关系图及群图纠错；新增标准右向左群复合顺序的具体错误勘误、模6加法零元的正确解释、完整S3置换运算回归。报告见 [第九章和群论终审核验](qa/editorial_ch09_report.md)，QA入口为 qa/verify_ch09_editorial.py。源码仅维护在私有GitHub上；整书XeLaTeX与独立源码ZIP需实际CI成功记录。

### 六轮终审第 6/6 轮全书总报告

第六轮全书质检源码、整合PR#28与真实Actions无步骤失败说明详见 [六轮全书总报告](qa/final_review_round06.md)。重要：源码和QA脚本已提交，整书XeLaTeX/A4/ZIP独立复编的当前CI成功日志尚未取得，且本地不生成PDF、ZIP。


### 插图六轮原著视觉质检（第1/6轮）

另外开展独立于六轮数学质检的**全书图片严格校勘**，第1轮恢复第一章英文原著插图中的删角、抽屉、九宫格十点、图论多布局、橙子五态与俄罗斯方块原顺序。详见 [第一轮图像质检报告](qa/figure_audit_round01.md)；数学/TikZ回归入口 `python3 qa/verify_figure_round01.py`。其余章节仍按六轮计划逐图检查，整书PDF视觉验收尚未通过。


### 插图专审第2/6轮：第二、三章

直接对照英文原著第二章取球/时钟/四平均数及第三章集合盒子、文氏图、笛卡儿积、整数格点与习题3.13三阴影图，恢复遗漏的模4四盒和集合四种盒子、积表，纠正不应出现的Venn全集框及补集多画集合B的错误。真实范围、对照页码与未处理的非数学摄影素材见 [第2轮图片报告](qa/figure_audit_round02.md)；可重算源级检查见 qa/verify_figure_round02.py。XeLaTeX/PDF最终视觉检查未完成。


### 插图专项质检第 3/6 轮：第四、五章

按英文原著逐图恢复归纳法竖立骨牌和25点分层、三幅4×4 L形三连方铺法、巧克力六态、帕斯卡双三角图、曼特尔对照图、第五章逻辑文氏图和ε-N收敛过程图，并修正图中c零点标注。原版物理页与已知未验收项见 [第3轮图片校勘报告](qa/figure_audit_round03.md)；可复验数学回归入口 qa/verify_figure_round03.py。GitHub源码更改和脚本提交不等于XeLaTeX/PDF成品已验收。


### 插图独立严格质检第 4/6 轮：第六、七章

第六章卡片与第七章原著几何/Chomp逐图对照、高清原稿状态逐格恢复与数学回归已提交。原著Chomp单步示意和策略窃取棋盘的形状/尺寸错误已修正，确认六步棋盘7态与原版逐行格数一致；尚有九幅数学立体模型与若干非数学历史/漫画素材未复刻。详细证据：[第四轮图片核验报告](qa/figure_audit_round04.md)，数学回归 `qa/verify_figure_round04.py`。云端PDF逐页视觉与独立复编仍待真实成功日志。


### 六轮插图原著对照第 5/6 轮：函数与基数

已逐图核对并直接修复第八章（原著PDF物理251—293页）的函数箭头图、单射/满射/双射、4种x²曲线、复合/逆函数6图及基数导论11间客房、整数配对、8×8分数斜线与康托尔对角线。新增可编辑图源 figures/ch08-figures.tex 和 qa/verify_figure_round05.py。按原稿逐页的保真度与未复刻的照片/图标详见 [第5轮图片报告](qa/figure_audit_round05.md)。本轮图源尚未完成实际XeLaTeX成品图形逐页验收。



### 全书原著图片六轮专项核查第6/6轮（源码阶段完成）

已按原著330页PDF逐章完成六轮图像数学内容审读、确定勘误的TikZ修订及累积脚本；第九章补连续群论三角变换图，修复第七章九幅正多面体遗漏（5种准确TikZ凸立体+4种原著星形体小图裁切）。全部六轮各有独立报告：qa/figure_audit_round01.md至[最终第六轮报告](qa/figure_audit_round06.md)，脚本qa/verify_figure_round01.py至verify_figure_round06.py。**整书编译、成品PDF逐页视检与源码ZIP独立复编仍受GitHub Actions零步骤失败影响，尚未取得验收；请勿将源码审阅与成品验证混同。**非数学人物摄影/漫画亦未全部原样复刻，四种正星形体保留了原图栅格参考而非精确可编辑非凸TikZ网格。


## 出版前语言与版式修订（2026-10-23）

- 添加可编辑TikZ原创封面 cover/proof-cover.tex，已替代main.tex旧封面。
- 建立 qa/publication_style_guide.md 术语表，规范逆否证明/反证法、定义域/陪域/值域、单射/满射/双射与群论术语。
- 按全书55个章节源分批扫描读者正文，修改已确定的质检台账/校勘流程残留，探索标注改为“分析”，保留有数学必要性的原稿异文说明。
- 调整A4中文阅读书排：正文段落间距、1.20行距、孤行与中英混排弹性，并更新扉页说明。
- 新增 qa/verify_publication_copy.py 接入整书QA，修正旧封面和Chomp回归断言；记录见 qa/publication_polish_20261023.md。
- **未达成终验**：GitHub Actions暂无可信最新版整书XeLaTeX三轮成功日志，未取得全部页面PDF目检、独立ZIP复编或发行授权证据。任何项目台账不得将本轮源码修订写成整书已经达到印刷出版验收标准。
