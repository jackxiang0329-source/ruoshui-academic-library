# 《数学太空漫游：21世纪的立体几何》

原著 *A Mathematical Space Odyssey: Solid Geometry in the 21st Century*（Claudi Alsina、Roger B. Nelsen，MAA Press，2015），Dolciani Mathematical Expositions 第50册。

- 项目：官方 ElegantBook 4.7 中文翻译与数学插图校对；A4、XeLaTeX。
- 翻译计划：10轮，原PDF共288页；十章及挑战题解答、文献、索引逐步译录。
- 译稿进度：前言、第1—10章完整文字初译；第1章原PDF第17—41页（印刷1—25页），第2章原PDF第43—59页（印刷27—43页），包括第2章全部13道挑战题；第1—10章正文及题目已初译；第1—10章挑战题解答129题已完成中文文字初译，部分原版图仍待复绘；参考文献、原著页码索引与作者简介已经完成中文文字初译（插图、数学及全书排版待严格终审）。
- 状态：前十章文字初译已入库，第2章已有5组TikZ矢量示意，第3章已有6组；仍有许多复杂数学图、摄影照片及第一章图形待处理，未完成数学终审和整书PDF质量验收；相关事实见 progress.md、quality-check.md。
- 构建：`latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex`。源代码使用本项目内官方 ElegantBook 4.7 类文件；封面为专属 TikZ 矢量图。
- 原版 PDF 不纳入仓库；当前译稿仅供有权访问该私有仓库的人内部校订，未取得公开传播或商业出版授权。

## 第2章独立数学回归

`python3 qa/verify_chapters_02_06_archive.py verify_ch02.py` 可在本项目目录中执行，用标准库核验主要计数公式、题号和本章源文件结构；它不检查原著插图是否忠实，也不代替 XeLaTeX/PDF 实际编译验收。

## 第3章专项核验

从本书工程目录运行 `python3 qa/verify_chapters_02_06_archive.py verify_ch03.py`，可检查编号公式、13道挑战题及部分代数、数值不等式。与第二章一样，这类脚本仅作辅助，不代替原图逐幅对照、XeLaTeX三轮编译和源码独立复编。

## 第4章数学核验

从项目根目录运行 `python3 qa/verify_chapters_02_06_archive.py verify_ch04.py`，可重复抽核第4章主要多面体体积公式、棱锥台恒等式和整数立方数分解；此脚本不能证实具体小立方体的三维无重叠装箱，亦不代替TikZ/PDF编译。

## 第5章专项核验

`python3 qa/verify_chapters_02_06_archive.py verify_ch05.py` 可核对第5章主要公式和源文件结构、全部18道挑战题以及8组图形的引用关系。此脚本不能代替原著逐图校对或出版级数学终审。

## 第6章独立数学与结构检查

`python3 qa/verify_chapters_02_06_archive.py verify_ch06.py`：按固定种子验证三圆柱体积、球面几何公式、球径仪半径、球面轨迹和鲁珀特立方体长度关系，及正式公式(6.1)、6.1—6.10的题号与新增TikZ引用。它只验证数学表达与LaTeX结构，并不证明复杂三维装配及插图与原著逐线一致。

## 第7章专项核验

`python3 qa/verify_chapters_07_10_archive.py verify_ch07.py` 检查门格尔海绵、施瓦茨灯笼、完全不全等长方体体积表、第7章9道挑战题及8组TikZ引用；不能据此宣布复杂立体原图或整本PDF完成审核。

## 第8章数学及源文件独立检查

在本书工程根目录运行 `python3 qa/verify_chapters_07_10_archive.py verify_ch08.py`，可核验塑性数、帕多万数列、立方体最少切割次数、圆锥旋转坐标方程、Instant Insanity编码和本章9道挑战题、10组TikZ引用及公式(8.1)。脚本不等同于正文/图像的出版级逐行校验或整书XeLaTeX成品验收。

## 第9章数学与源文件核验

在书籍工程根目录运行 `python3 qa/verify_chapters_07_10_archive.py verify_ch09.py`，可复验5000组方位投影面积、球面余弦、Loomis–Whitney离散引理、随机四面体上界以及本章10节、17道挑战题、两条正式公式和10组TikZ源文件引用。此脚本不代替原书插图逐图质量审查或XeLaTeX整书编译。

## 第10章及十轮正文初译完成

第10章《折叠与展开》10.1—10.12已按原书初译；包括19道挑战题、原版两张分类表、公式(10.1)与19组TikZ示意。运行 `python3 qa/verify_chapters_07_10_archive.py verify_ch10.py` 可重算19种顶点分类、双/三圆柱面积、螺旋线、球冠不等式、纸张对折公式，并检查本章全部章节、图形、题号和引用。**十轮完成的是十章正文与对应挑战题，并非原著288页全部内容；243—288页解答与后附内容仍须补译。**

## 挑战题解答附录第1—3章

原书PDF第243—252页的1.1—3.13共37题解答已初译并接入`main.tex`，对应 `solutions/solutions-01.tex`—`solutions-03.tex`。数学数列公式和图S1.2(b)的4×4×2八块全等铺法使用 `python3 qa/verify_solutions_archive.py verify_solutions_01_03.py` 检验。**仍缺S1.1等多幅原书解答图，因此这批解答尚未完成图文逐题验收。**

## 挑战题解答附录第4—6章

原书PDF第253—261页、第4—6章的38道解答已完整录入 `solutions/solutions-04.tex`—`solutions-06.tex` 并接入主文件。附录现已有第1—6章合计75道解答的中文文字初译。新增图 S4.3、S5.1、S6.1 的3组TikZ示意和 `qa/verify_solutions_04_06.py`；仍缺S4.1、S4.2、S4.4、S6.2等准确原图，不能认定全部解答具备完整图文证明。

## 挑战题解答第7—10章与129题文字初译

原PDF261—274页第7—10章54道解答已录入 `solutions/solutions-07.tex`—`solutions-10.tex`，十章129道解答文字均已接入main.tex。新增9组解答TikZ图，包括11种立方体展开图。运行 `python3 qa/verify_solutions_archive.py verify_solutions_07_10.py` 可核查题号、数学公式和图形。第8.4题原书编码900的组合实际上有两组，已在译稿与质检台账校勘。原版复杂解答图、文献、索引、作者简介和整书XeLaTeX/PDF终审尚未完成。

## 原著参考文献、索引与作者简介

英文原版PDF第275—288页的14页书后内容已完成：88条参考文献逐条保留原文出版信息并附中文题名译释，已合并为 `backmatter/references.tex`（保留3段原始页组标记）；七页索引390个条目/子条目译为中文，保留英文原版印刷页码，已合并为 `backmatter/index.tex`（保留7段原始页组标记）；两位作者简介见 `backmatter/about-authors.tex`。以上3份文件已在 `main.tex` 的 `\backmatter` 中依原书顺序接入。结构核验脚本为 `python3 qa/verify_backmatter.py`。

**重要**：索引保留2015年英文原著的印刷页码，不是中文版重排后的页码。前言、十章正文与全部挑战题、129道解答及书后文字初译虽已全部入库，但多幅原著复杂插图和解答图仍未完整复绘，整书三轮XeLaTeX、PDF逐页审校与出版级索引重建仍须后续严格质检。

## 数学解答图第1轮复绘：S1/S2

原书PDF第243—248页的S1.1、S1.2(a)、S1.4、S1.5、S1.6、S2.1、S2.3、S2.4，合计8幅可编辑TikZ图，已入 `figures/` 并链接到解答1.3、1.4、1.8、1.9、1.11、2.1、2.2、2.5、2.7。本书此前的S1.2(b)保持不变。图S2.1依据原PDF矢量记录逐个确认61个圆，颜色30灰/30白/1黑，不再使用估算数。图S1.2(a)按原版四连方轮廓还原。图S1.5、S2.4等仍属于可编辑原理示意，不能视为图像最终验收。专项脚本 `qa/verify_solutions_figures_early_archive.py verify_solutions_figures_s1_s2.py`（可选 `--source-pdf`）支持PDF原图矢量坐标比较。原著PDF不入库，整书三轮编译/出版级终审仍待完成。

## 数学解答图第2轮：S1.3／S2.2／S2.5／S2.6／S3.1

从原书PDF物理245、247、248、250、252页新增并接入5份可编辑TikZ图，位于`figures/sol-s1-3.tex`、`sol-s2-2.tex`、`sol-s2-5.tex`、`sol-s2-6.tex`、`sol-s3-1.tex`。其中**S3.1按英文PDF矢量对象完整重建27个矩形**（3层×9块，原版矩形位置/尺寸/灰度一一对应）；S2.2建立25根格柱、55个单位立方体的高度计数，S2.6呈现12个相切邻球。S1.3、S2.2和S2.5部分采用原理/二维投影示意，不应冒充原版透视完全一致。

运行 `python3 qa/verify_solutions_figures_early_archive.py verify_solutions_figures_round02.py` 可检查每幅插图的源码、唯一label与解答引用、矩形几何、立方体计数和近邻球数；提供合法的原书路径时可加 `--source-pdf <original.pdf>` 自动比较S3.1的27个源矢量矩形。本轮S3.1、S2.2、S2.6同源小样XeLaTeX编译成功；**完整ElegantBook全书编译/出版级终审仍未完成。**

## S系列解答插图严格质检第3轮：第4章与第6章

本轮原书依据PDF物理253、255、260页，为解答4.1、4.2、4.10及6.8新增4幅独立TikZ图：`figures/sol-s4-1.tex`、`sol-s4-2.tex`、`sol-s4-4.tex`、`sol-s6-2.tex`，均已通过`\input`插入对应解答。重点是S4.2：六块`1×2×2`长方体与三块`1×1×1`小立方体在三张3×3整点格上的27位置均经实际三维精确覆盖验证，无重叠、无空缺；这是一套与原著目标等价的合法装箱，但并非英文原著爆炸视角的逐线复刻。S6.2根据原图矢量顶点和不共点延长线绘成。S4.1还原原书两构件的主要轮廓，**S4.4内部剖分的完整三维棱对应仍待终审**。

运行 `python3 qa/verify_solutions_figures_early_archive.py verify_solutions_figures_round03.py` 可重复检查四图及引用和3D装箱；可选 `--source-pdf <original.pdf>` 对照用户持有的原著PDF矢量图。S4.2及S6.2已通过独立A4 XeLaTeX小样编译与页面检查，其他新图仅完成静态检查；整本ElegantBook编译、数学公式、图像及PDF最终出版质检仍未完成。

## 数学解答插图第4轮：第7—8章

新增可编辑TikZ图S7.1（前三次分形星形迭代）、S7.2（七立方体缺角空间自相似）、S8.1（帕多万砖块归纳）、S8.2（圆环面切割）和S8.3（扭转切缝/套连环的拓扑示意），全部分别接入解答7.6、7.9、8.3、8.5、8.6。

其中S8.2已用几何分块算法核对：单个U形部分切成3份、四份共12份；三条指定切线使圆环截面分成9个区域。S7.1绘制51个迭代灰星，S7.2给出7个子立方体逐级填入缺角的构造，S8.1原著Padovan尺寸标注全保留。原著S8.3是照片，译稿图为示意而非原版摄影逐点复刻，S8.1的完整立体装箱归纳仍待严格三维检验。

回归脚本为`python3 qa/verify_solutions_figures_early_archive.py verify_solutions_figures_round04.py`，可选`--source-pdf`核对原书图号、`--smoke`从仓库真实图文件运行XeLaTeX。已做同源数学算法的局部A4 XeLaTeX编译与PDF视觉检查；**整本ElegantBook尚未通过完整编译与逐页终审**。

## 解答S系列插图第5轮：第9章三幅关键图

本轮新增原书图S9.1、S9.2、S9.6的可编辑TikZ，并接入第9章解答9.1、9.3、9.17；独立核验圆周角`π/4−λ/2`、五边形底棱锥截角使棱数从10变成13，以及三个骨架图`(V,E,F)=(5,8,5),(5,9,6),(6,9,5)`的正确性。运行`python3 qa/verify_solutions_figures_late_archive.py verify_solutions_figures_round05.py --source-pdf <local-original.pdf> --smoke`可检查原图标签、图论计数、源文件引用及本地真实XeLaTeX小样。现有第9章S9.3、S9.4和第10章S10.3、S10.5、S10.8、S10.10仍未补齐，整书A4排版/数学和图形终审未完成。

## 2026-10-28：挑战题、解答按章合订（PR #43）

- 第一至十章挑战题各自从 `chapters/NN-challenges.tex` 原样合入 `chapters/NN-main.tex`；正文、公式、图号、题号均不改。全部10个原挑战题源与Git原Blob逐字符回比 **10/10一致**，挑战题 **129/129** 按原顺序保留。
- 十章书末题解原 `solutions-01.tex`—`solutions-10.tex` 无损合为 `solutions/solutions-01.tex`（第1—5章）与 `solutions/solutions-06.tex`（第6—10章）。旧10份源逐字符回比 **10/10一致**，编号解答 **129/129** 无删减。
- 源码注释记录每个旧分段的原Git Blob SHA、BEGIN/END LEGACY边界；`qa/merged_challenges.py` 与 `qa/merged_solutions.py` 提供按旧章节取回并核验SHA的入口，原有数学/插图专项QA全部指向相应逻辑段。
- 本轮物理TeX **165→147（净减18）**，此前整理分支的1—10章正文合并一起累计 **212→147（净减65）**。独立的 **129份TikZ图文件**、参考文献、索引和作者信息继续保留，不为了减少文件数合并可编辑插图。
- 从Git远端源码树检查：`main.tex` **17/17** 处直接引用存在且不重复；十章正文及两份解答中的 **129/129** 处图形 `\\input` 引用目标存在且各出现一次。
- **质量边界**：以上是Git内容逐段一致性、编号及路径静态核对；新分支完整Python数学QA、XeLaTeX实际编译、PDF逐页视觉验收和原图逐图检查尚未取得新的PASS证据。继续保留Draft，主分支未合入。

## 2026-10-28：书末三件套源码无损合订

将 `backmatter/references.tex`、`index.tex`、`about-authors.tex` 三份连续 TeX 保留原始字节及 Git Blob SHA，合并为唯一可编译的 `backmatter/book-endmatter-combined.tex`。书籍 TeX **147→145**；主稿输入 **17→15**。原始三份的顺序、88条文献、390条索引、两位作者简介、11段PDF物理页审计标记均保持。既有 `qa/verify_backmatter.py` 和 `qa/verify_eight_rounds.py` 均改为通过 `qa/merged_backmatter.py` 逐段恢复并验证 SHA 后检查；129份独立TikZ图稿不动。此为源码审计，不是完整XeLaTeX/PDF或原图逐张视觉验收。


## 2026-10-29：第2—10章与129道挑战题解答 Python QA 无损归并

原第2—10章九份数学回归与三份解答回归，按章节与解答分为三个可逆文件：`qa/verify_chapters_02_06_archive.py`、`qa/verify_chapters_07_10_archive.py`、`qa/verify_solutions_archive.py`，原12份程序净减少9份物理文件。每份原始源内容、UTF-8字节数和 Git Blob SHA 均在归档中保留；归档程序先验证完整性，再以独立子进程按原顺序运行原测试，重建 `__file__` 及模块导入路径；共享 `merged_solutions.py` 等工具保持原貌。

```sh
python3 qa/verify_chapters_02_06_archive.py --verify-only
python3 qa/verify_chapters_02_06_archive.py
python3 qa/verify_chapters_07_10_archive.py
python3 qa/verify_solutions_archive.py
```

GitHub Actions 已将这三份数学专项入口与 `verify_eight_rounds.py` 共同放在 XeLaTeX 前执行；图片 `--source-pdf` 专项脚本依旧独立，旧文件名的历史内容可从 Git 记录提取。本次没有改动数学原文、译稿、插图、主TeX或旧数学断言。最新数学运行、XeLaTeX 三轮与 PDF 视觉验收需凭真实成功日志确认。


### 2026-10-29 补充：第一章及解答插图 QA 的可逆合并

第一章第8、9、10轮插图源检查 3→1，解答插图 S1/S2 和第2—4轮 4→1，第5—7轮 3→1，合计 **10→3、净减7份Python文件**。分别使用 `qa/verify_ch01_figures_archive.py`、`qa/verify_solutions_figures_early_archive.py`、`qa/verify_solutions_figures_late_archive.py`。每份原脚本的完整原始内容、Git Blob SHA-1 与UTF-8字节长度已纳入归档并由 `--verify-only` 回比，逐份以独立Python子进程运行。原 `--source-pdf` 和部分插图的 `--smoke` 可指定原旧文件名转发参数；原著 PDF 仍不上传。

```sh
python3 qa/verify_ch01_figures_archive.py --verify-only
python3 qa/verify_ch01_figures_archive.py
python3 qa/verify_solutions_figures_early_archive.py
python3 qa/verify_solutions_figures_late_archive.py
python3 qa/verify_solutions_figures_late_archive.py verify_solutions_figures_round05.py --smoke
```

已同步构建前的 QA 命令，但完整仓库执行、图片原版逐页对照、XeLaTeX全书和PDF逐页审查仍需有效运行环境证据，不得把源码无损回比说成数学、原图或正式出版通过。
