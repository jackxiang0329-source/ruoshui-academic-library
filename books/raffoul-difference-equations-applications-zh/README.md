# 《差分方程及其应用》中文译稿


> **P0源书页码核验警示（第25轮，2026-11-22）：** 出版社官方ISBN **9780443314926** 版本标为**338页**，其中第6章印刷页**235—284**；本仓库历史记载“原PDF物理第544页”及第6章“原PDF物理445—453页”。**印刷页与PDF物理页可以不同，这不构成不同书的直接证明**，但在实际取得源PDF、核扉页/版权页/ISBN/总物理页并建立逐章双向页码映射前，仓库各处“原PDF物理页”只能视为**legacy_unmapped（历史来源页码待核）**，不能当成当前可审计的Q1原文逐页一致性证据。数学独立Q2证明与现有TeX继续保留。详见[第25轮来源审计](../../qa/2026-11-22-raffoul-source-identity-round25.md)及[机器可核登记](../../qa/raffoul-source-provenance.json)。历史“270道不同编号题”的台账是源码内去重追踪材料，不等于270道已完成同版英文原页核验。


原著：**Youssef N. Raffoul**, *Difference Equations and Applications*, first edition, Academic Press / Elsevier, 2025。

当前初译：**献辞、前言、第1—7章、附录A、全书参考文献与索引**，均已有TeX源码正式接入`main.tex`。用户指定的`translation-batches-8.md`八份续译现为**8/8份全部初译入库**，原PDF已推进到最后**第544页**；新增原书书目45条及双语索引243项。下一阶段转入严谨数学二校、全文文字/公式对照、旧图TikZ复绘、XeLaTeX成功编译与PDF视觉终验，不再以“待译八份”记进度。源书前置版权等非正文第1—8页未逐页正式译入。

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

**原著仅用于用户授权的内部翻译与核验**，不提交原始PDF，不公开发布版权受限书稿。八份计划全部初译入库：原PDF物理第544页书末索引已完成录入，现需严格质量复查而非继续无新页码翻译。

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

## 2026-11-22 新增：第4章后半 + 第5章§5.1（原PDF 247—295页）

- `chapters/chapter-04-part-42-cont.tex`：§4.2重特征值、广义特征向量及例4.4；
- `chapters/chapter-04-part-43-putzer.tex`：Putzer算法、Cayley--Hamilton和例4.5；
- `chapters/chapter-04-part-43-diagonalization.tex`：对角化理论、例4.6—4.7；
- `chapters/chapter-04-part-43-exercises.tex`：习题4.2—4.11；
- `chapters/chapter-04-part-44.tex`：变系数系统、定理4.4.1—4.4.4、例4.8；
- `chapters/chapter-04-part-45.tex`：非齐次系统和矩阵参数变分法、例4.9；
- `chapters/chapter-04-part-45-exercises.tex`：习题4.12—4.16；
- `chapters/chapter-05.tex`：第五章§5.1标量平衡解稳定性、定理与例5.1—5.5；
- `chapters/chapter-05-part-51-exercises.tex`：习题5.1—5.11。

本批累计49个源PDF物理页、26道原书编号习题、11个原书例题，均已在主TeX入口列入；不能将GitHub源码提交等同PDF构建成功或出版级终验。

## 最新50页增量：原书物理第296—345页

- `chapters/chapter-05-part-52.tex`、`chapter-05-part-52-exercises.tex`：§5.2系统稳定性、例5.6—5.12、习题5.12—5.14；
- `chapters/chapter-05-part-53.tex`、`chapter-05-part-53-exercises.tex`：§5.3基本矩阵与一致稳定、例5.13—5.14、习题5.15—5.17；
- `chapters/chapter-05-part-54.tex`、`chapter-05-part-54-exercises.tex`：§5.4常系数谱判据、习题5.18—5.19；
- `chapters/chapter-05-part-55.tex`、`chapter-05-part-55-exercises.tex`：§5.5离散Gronwall、可和扰动、例5.15、习题5.20—5.25；
- `chapters/chapter-05-part-56.tex`、`chapter-05-part-56-exercises.tex`：§5.6二维相平面、原图5.4—5.7对应文字、习题5.26—5.29。

本批新增原编号习题18题、原著例题10例，已直连`main.tex`并推送原GitHub私有仓库；原书印误经局部独立验算后明确区分原印与修正。原图仍待TikZ逐幅绘制，未经工作流或XeLaTeX真实编译通过的源码不得当作已验收PDF。

## 2026-11-22 分八份翻译第一、二份已入库

- `translation-batches-8.md`：用户要求的剩余内容8份连续计划、逐份页码边界与状态；
- `chapters/chapter-05-part-57a.tex`、`chapter-05-part-57b.tex`、`chapter-05-part-57-exercises.tex`：第1份§5.7线性化、例5.16—5.19、习题5.30—5.39；
- `chapters/chapter-05-part-58a.tex`、`chapter-05-part-58b.tex`、`chapter-05-part-58-exercises.tex`、`chapter-05-bibliography.tex`：第2份§5.8 Floquet理论、例5.20—5.23、习题5.40—5.51及参考文献。

本轮新增46个源PDF物理页、22道编号习题和8个原著例题。全部新增TeX按原书顺序从main.tex引用，原书不同命题错误已分开记录在errata.md。初译完成不等于章节通过Q1—Q6终审，也不等于出版级PDF成功构建。

## 第3份（3/8）原PDF391—414页已初译入库

- `chapters/chapter-06.tex`：第6章引言、§6.1前段、定义6.1.1—6.1.3、定理6.1.1—6.1.2、例6.1—6.3；
- `chapters/chapter-06-part-61b.tex`：§6.1后段、定义6.1.4—6.1.7、定理6.1.3—6.1.4、例6.4—6.10；
- `chapters/chapter-06-part-61-exercises.tex`：§6.1.2所有习题6.1—6.13及数学源印问题标注。

新增24个源PDF物理页、13道习题、10个原著例题；并入main.tex。章6§6.2及后续尚未译。完整原书图、数学逐题终审和可编译PDF不作已通过声明。

## 用户八份计划第4—5份已初译推送（2026-11-22）

- 第4份，PDF物理414—436页§6.4之前：`chapters/chapter-06-part-62.tex`、`chapter-06-part-62-exercises.tex`、`chapter-06-part-63a.tex`、`chapter-06-part-63b.tex`、`chapter-06-part-63-exercises.tex`，包含习题6.14—6.29、例6.11—6.15。
- 第5份，PDF物理436页§6.4起—470：`chapters/chapter-06-part-64.tex`、`chapter-06-part-64-exercises.tex`、`chapter-06-part-65a.tex`、`chapter-06-part-65b.tex`、`chapter-06-part-65-exercises.tex`、`chapter-06-part-66.tex`、`chapter-06-part-66-exercises.tex`，包含习题6.30—6.38、例6.16—6.19。

两份合计57物理页、25道原编号习题、9个原著例题，全部通过main.tex顺序接入；源印数学问题见errata.md，未经过完整逐题证明和可验证XeLaTeX/PDF视觉质检。

## 八份连续续译执行完毕（2026-11-22）

- **6/8**：原PDF物理第471—494页；第七章§7.1—§7.2.2、新参数变分与周期系统：`chapters/chapter-07.tex`、`chapter-07-part-721.tex`、`chapter-07-part-722.tex`。
- **7/8**：第495—524页；第七章§7.2.3余下及习题7.1—7.5、项目、附录A定义定理与例A.1—A.8：`chapter-07-part-723.tex`、`chapter-07-part-724-exercises.tex`、`chapter-07-bibliography.tex`、`appendix-a-part1.tex`、`appendix-a-part2.tex`、`appendix-a-part3.tex`。
- **8/8**：第525—544页；45条总参考文献、243项中英双语主题索引：`book-bibliography.tex`、`book-index.tex`。

**本轮补充结果**：74个PDF物理页、5道原编号习题、3个第7章例题、8个附录例题、新增11份正式TeX文件。所有文件已接入主稿并直接推送GitHub主分支。总参考文献保留英文正式题名，索引保留`原著印刷页码`，未自动替换为中文重排页码。Q1—Q6终审全部仍需可验证的独立验收。


## 第二轮严格质检（2026-11-22）

已对97个正式输入文件进行全书标签、交叉引用、TeX环境静态审查，并修正第六章习题6.1及第七章参数变分/固定点定理中的多项严重数学问题。具体反例、数学核算与未完成的六维验收见[严格质检报告](qa/2026-11-22-strict-qa-round2.md)，过程数据见[静态检查记录](qa/2026-11-22-cross-reference-checkpoint.json)。新增仓库根目录脚本scripts/test_raffoul_math_qa.py（16项精确测试，在本轮工作容器全部通过）与scripts/check_raffoul_tex_integrity.py（全书TeX静态图检查器）。仍需逐题数学总审、XeLaTeX真实编译、图形与成品PDF视觉检查；现有GitHub Actions由于无runner和执行步骤，不能算通过。



## 第三轮第一至第四章逐题QA增量（2026-11-22）

本轮新增8份源码并直接接入main.tex，覆盖**99个原编号习题**（第一章1.1—1.35、第二章2.4—2.20及2.49—2.67选题、第三章3.5—3.23、第四章4.1—4.11）。部分题目原书存在条件不足或函数分支待验，不计全数终审通过。细节见[独立逐题报告](qa/2026-11-22-strict-qa-round3-exercise-audit.md)。

已重新冻结全书**105份输入文件**，静态核查313标签/370引用无异常，详细数据：[105文件全书引用审查](qa/2026-11-22-cross-reference-round3.json)。新增脚本scripts/test_raffoul_ch1_ch2.py（32测试方法，等价逻辑在工作容器32/32通过）、scripts/test_raffoul_ch3_ch4.py（25方法上传，整套执行状态尚未核实），并新增.github/workflows/raffoul-strict-qa.yml作为后续远端回归入口。**无有效GitHub Runner日志、无完整XeLaTeX通过、无PDF视觉全书验收**，Q1—Q6出版级终审仍未完成。


### 第一至第四章数学质量复核增量（2026-11-22）

已对原书第一章35个、第二章67个、第三章3.5—3.23共19个、第四章4.1—4.11共11个编号习题建立独立题解、计算证明或原印错误核验，合计**132个不同编号**。源PDF逐页核查、严解证明与仍需二校处见[第三轮详细题解复核报告](qa/2026-11-22-strict-qa-round3-exercise-audit.md)。

最新main.tex直接输入**108份TeX**，较早105份完整静态扫描及后续新增3份源码和2份改动的差异复核详见[增量结构核验](qa/2026-11-22-cross-reference-round3-incremental-108.json)。数学测试脚本已扩充，但完整远端CI仍未分配runner并执行步骤；此处不声称全书Q1—Q6终验已通过。


**本日最新严格质检覆盖：** 第一章35题、第二章67题、第三章23题、第四章11题，共136个编号习题有可追踪题解/复核材料，详见[第三轮详细报告](qa/2026-11-22-strict-qa-round3-exercise-audit.md)。109个main.tex直接输入路径均存在；本结论不意味着全部题目终验、XeLaTeX或GitHub CI通过。


### 第六轮：原著第六章38道习题独立数学质检

[第六轮正式严格质检报告](qa/2026-11-22-strict-qa-round6.md)：依据Raffoul (2025)原PDF物理第409—470页，新增第六章6.1—6.38全部38个编号的独立证明/错误反例/边界核验材料；五份chapter-06-qa-solutions-*.tex已接入main.tex，严格纠错台账同步更新。前六章累计225个不同编号题有QA材料，但其中6.6完整全局吸引域等仍待二校，并不意味着225题终审全通过。

本轮新增scripts/test_raffoul_ch6_round6.py的31个数学回归方法，\emph{在独立Python环境实测31/31通过}；另20个符号、340个参数检查通过。整个仓库现有226个测试方法定义，没有全套远端成功记录。当前main.tex直接输入120条，GitHub完整树路径缺失0。XeLaTeX整书编译、PDF视觉、原图复刻与Q1—Q6出版验收仍未通过。Kelley–Peterson第二版没有可读同版次原页，数学核验维持0页。


### 第六轮续：第七章5题与(7.2.18)原印恢复

在第六章38题的同轮严审之上，继续第七章7.1—7.5五题，新增独立严解并已接入正式主稿，补录原PDF物理第481页此前漏译的原印式(7.2.18)和数学上等价的(7.2.18*)，明确原印辅助项符号与两处时间索引问题。本轮共43题新增QA材料，累计1—7章**230个编号**有可追踪Q2证据。Ch6新31项及Ch7新9项均在独立Python环境实际运行通过（40/40）；仓库共**235个测试方法定义**但不能称235/235远端通过。主稿目前121个input存在121个，尚无整书XeLaTeX成功构建或PDF视觉终验。完整细节参见[第六轮质量报告](qa/2026-11-22-strict-qa-round6.md)。


### 第七轮：7.3原印不等式、6.6非轴周期与非线性变时滞

[第七轮严格数学审校报告](qa/2026-11-22-strict-qa-round7.md)：新一轮并非重复初译或堆积题数，而是纠正源例7.3的错误核估计$1/6$，用$2/3$给出真实压缩界、直接证全局一致指数稳定；为6.6证明一个真正非轴开楔形初值族收敛至非零二周期；针对引理7.4的变时滞漏项构造独立补充定理，并把原著非线性式(7.2.47)扩展为严格的Lipschitz充分条件，提供核界$19/75$的实证例。新两份脚本本轮实际**22/22测试通过**。仓库共有**257个测试方法定义**；主稿**122/122输入路径存在**。没有完整远端Runner/XeLaTeX/PDF视觉通过，不标Q1—Q6出版终验完成；已有230个编号题的QA覆盖统计不重复计数。


### 第八轮：第三章与第四章遗漏习题独立严审

[第八轮完整数学质检报告](qa/2026-11-22-strict-qa-round8.md)依据Raffoul (2025)原PDF真实页，完成**Ch3 3.24—3.58（35道）+Ch4 4.12—4.16（5道）**共40个新原编号的数学严解/反例/待验登记；四份新增TeX已全部接入主稿。**3.30原印$n!$符号不明仍未解消，不能算已求解。**原印3.35、3.51、4.13确定性错误与3.58缺初值已按来源分开核验。本轮新两份数学回归脚本实测**55/55通过**，仓库现**312项测试方法定义**但未取得全套远端成功运行记录；main.tex现126/126条直接输入路径存在，XeLaTeX整书及PDF视觉验收仍未通过。此前1—7章共230个编号，本轮新增40个编号的材料，累计270个Q2可追踪条目；不等于270题都完成出版级终审。


### 第九轮：源图数值复绘与真实XeLaTeX验证

[第九轮严格质检报告](qa/2026-11-22-strict-qa-round9.md)：依据Raffoul (2025)原PDF物理79、81、290—291页，用真实Logistic及余弦递推重绘原图2.4、5.1—5.3，修正旧图2.1—2.6正式caption/自动编号、图5.1—5.3输入顺序，以及2.6旧指数模型误替代有理函数的问题。2.4初版18,021数据点真实XeLaTeX溢出，降至2,161点后真实独立XeLaTeX单页PDF成功；5.1—5.3两页图形烟测和2.6曲线烟测同样成功；**这不是全书ElegantBook编译通过**。直接GitHub数据和TikZ执行1,049条坐标/递推断言通过；新增Python脚本16方法入CI，全仓库**328项方法定义**，未宣称全量通过。前七章数学题QA覆盖270个原编号沿用，不重复增加；Kelley–Peterson第二版仍缺可靠同版次可读原件，未造假录入。


### 第九轮续：图5.4—5.7离散相图源码

继续[第九轮详细报告](qa/2026-11-22-strict-qa-round9.md)：原PDF物理337—341页图5.4—5.7四组图已用明确二维实矩阵的真实整数迭代轨道重绘，按顺序接入正式章节。图5.5含六种谱类型子图，图5.6含四种焦点/Jordan/平衡线，图5.7含两种横向稳定性；本轮从GitHub源码独立执行784项数学坐标/结构断言全部通过，新增13项Python回归方法并接CI。全仓库共有341项unittest方法定义，但仍无完整CI成功记录；本批图件尚待实际整书XeLaTeX成品PDF视觉核验，Q1—Q6不提前标通过。


### 第十轮：修复原图5.6(d)源图假阳性、推进5.39真实边界

[第十轮严格质检报告](qa/2026-11-22-strict-qa-round10.md)及[最新勘误](errata.md)：按Raffoul原PDF物理339页发现上轮Figure5.6(d)因错误自选矩阵被画成竖直收缩，尽管旧测试通过却与原图水平扩张相反。已在GitHub按源图水平动态重建10条轨道，**285项实际源码数学断言通过**并修正此前回归测试。此外严格证明既有习题5.39的q=1临界参数在允许的生物正参数下真实存在，构造单位模复特征根族，未冒称高阶局部AS已解决。修复一项Python手动直接运行的import问题，但它不是已证明的GitHub Actions失败原因。新增14项方法定义并入CI，累计**355个方法定义**（非355/355真实通过），整书XeLaTeX/PDF Q1—Q6未终验。Kelley第2版原文核验仍0页。


### 第十一轮：源图5.6(d)两次假阳性纠正、原题精确二审

[第十一轮完整报告](qa/2026-11-22-strict-qa-round11.md)依据用户Raffoul原PDF物理339页确证，图5.6(d)不是第9轮竖直收缩，也不是第10轮对角左右向外，真实方向是**上方整行向右、下方整行向左、横轴全固定**。已用单位Jordan剪切真轨道重绘，并修复正文、第9/10轮测试、历史QA报告。最新版GitHub图件经**330项独立方向/坐标断言通过**，同代表数据独立单图XeLaTeX预览成功，但正式全书PDF不冒称通过。另按原PDF物理193、212、214、218页复核3.26/3.30/3.39/3.58，独立**1,036项精确断言通过**，10项新标准库unittest实际本地10/10通过。新增16项源图防假阳性测试定义，总方法定义**381**，未取得全套CI成功日志。历史270道Q2编号覆盖不增，Kelley–Peterson第2版原文仍0页可可靠校对。


### 第十二轮：第5章原点唯一性/平衡点线数学纠错与原图5.6(c)降级

[第十二轮质检报告](qa/2026-11-22-strict-qa-round12.md)对照Raffoul原PDF物理334、339、340页，纠正“$A$可逆即原点唯一平衡”的原印错误（正确为$\det(I-A)\ne0$），分清单位特征值下的**单点Lyapunov稳定**与**平衡点线吸引性**，并因源图5.6(c)S形跨轴线与现有正Jordan数值模型第二坐标符号不变发生差异，将该子图保真Q1/Q3保持待验。本轮**8743项精确有理数断言PASS、399项Github图形数学检查PASS、22/22新标准库Python测试实际通过**；另14个新图形源约束方法加入CI。仓库现19份脚本、417项方法定义，未取得全套Runner通过；XeLaTeX局部数学烟测成功不代表整书通过。两书仍Q1—Q6未全部出版级验收，Kelley–Peterson第2版原文0页可可靠对校。


### 第十三轮：原第338—343页鞍点、反射与Jordan错印

[第十三轮严格报告](qa/2026-11-22-strict-qa-round13.md)以用户原PDF实页为依据，证实第5.6节原印错误：稳定$w_1$轴误判发散、负特征根奇偶象限与反射轴说错、$\lambda_1=1$时漏掉整条不动轴、单Jordan块的第二递推式错误和通解漏系数$n$。尤以$\lambda=3/4,W_0=(8,3)$的$W_1=(9,9/4),W_2=(9,27/16)$反驳原印普适对数轨道公式。图5.5(f)目前正特征值普通鞍点并不验证原文的负特征值反射，Q1/Q3保留待验。

本轮独立Fraction精确断言**67,560条实际PASS**，新建48个unittest方法定义并入CI，累计**465个方法定义**（不等于465项全量通过）；原270个不同原编号习题历史质量材料不重复加数。整书XeLaTeX/PDF与Q1—Q6仍未出版终验；Kelley第2版可信原文核验仍为0页。


### 第十四轮：来源5.7节错误与非双曲时间1映射反例

[第十四轮严格数学质检报告](qa/2026-11-22-strict-qa-round14.md)直接核对Raffoul原PDF物理346—356页：纠正346页平衡点第二分量错写$f_1$、核对347页缺一阶微扰乘子、以二维光滑同Jacobian异稳定性反例推翻非线性Schur“iff”、由幂零非正规矩阵反例发现原印Gronwall漏$G$，再以**LaSalle全局AS的光滑连续流时间1离散映射**严格推翻原书354页定理5.7.3“任何不稳定线性部分使非线性也不稳定”的无条件命题。例5.17另由精确能量差分证明**局部AS**。全部正式证明已推送§5.7译稿。

本轮新增42个Python方法定义，线性化数学26项本地真实26/26 PASS、例5.17 12/12 PASS、GitHub源码独立8/8 PASS；累计**507个数学测试方法定义**（不是507/507正式Runner全跑）、23份脚本，所有新脚本已入CI。270道不同原编号题历史Q2审校覆盖不重复计数。两本书完整Q1—Q6出版终验仍缺，Kelley第2版当前源页核验0页。
