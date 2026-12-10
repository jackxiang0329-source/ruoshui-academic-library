# ABC 猜想的等价形式

三千弱水杂谈 · 中文数学专题讲义。复用仓库 ElegantBook 4.7 模板，与黎曼猜想专题并列。主稿：[main.tex](main.tex)。

## 当前状态（全十章首轮数学复核完成）

100个专题已完成首轮分章数学复核，进入出版级综合验收。最终登记为1基准、44等价表达、39条件推导、16其他专题；等价表达包括同族改写和外引定理，并非44个独立研究方法。详见[全书分类表](classification.md)与[验收清单](acceptance-checklist.md)。旧版本曾实际编译，但本次扩写主稿尚未成功全书联编，不是出版定稿。

## 首批内容（2026-12-10，历史记录）

| 编号 | 内容 | 状态 |
|---|---|---|
| 001 | 基准命题 | 统一记号 |
| 002–015 | 初等算术、高度、素数集合、限制条件、射影直线 | 14条双向推导 |
| 016–018 | 二元型、同余ABC、修正Szpiro | 3条文献型双向关系，深层定理未独立重证 |
| 019–020 | 渐近费马与互素情形弱Hall界 | 2条单向推论 |

20个专题中含1个基准、17个等价表达、2个推论；等价表达不代表17个彼此独立的证明方法。001–020已提交并回读编号与方向段落。尚未取得实际XeLaTeX成功记录，尚未独立专家终审。

## 后续编排与质量控制

目标为100个专题，不预先承诺100个不同的严格等价命题。分五批，每批20个；逐条登记等价、加强、推广、推论或类比。后续逐项核查模度数、椭圆曲线局部估计等原始文献。若逆向不能证明，必须明确分类，不以符号改写冒充新定理。深层引用需定位原始定理；当前016、018的引用仍须补充原始论文定位。

## 编译

在本目录中，使用完整TeX Live、XeLaTeX与Noto CJK或Fandol字体：

```sh
python3 -m pip install sympy==1.14.0  # 建议在已激活的虚拟环境中执行
bash audit.sh
bash build.sh --compile-only
```

默认 `bash build.sh` 先运行数学审计再编译；`--compile-only` 单独执行编译，不代表数学审计通过。两个阶段均通过才满足构建验收条件。构建脚本启用 Biber，检查实际生成的书目键、日志及源码与 PDF 的 SHA-256；不要使用 `-bibtex-` 禁用书目后端。封面以TikZ自绘，正文水印为“三千弱水杂谈”。未编译或未视觉核验的版本不作出版定稿声明。

## 本轮质检记录

- 主稿提交：[79cc1a8](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/79cc1a864205dd708056cc6f92ba71e0f0947f27)。远端回读20条连续编号、正反向各17段；提交前环境配对检查通过。
- [audit.py](audit.py)已提交；独立等价整数算法实测831组完全幂变换（2≤c≤30，2≤k≤4），恒等式、互素性和根基上界全部通过。这不是ABC猜想的证明。
- [独立构建工作流](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/workflows/abc-equivalents-build.yml)已提交，运行48493133459返回completed/failure；未定位失败原因，未取得PDF编译成功证据。

## 第二批（021–040，2026-12-10）

主稿提交：[a54308e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a54308e17f1da5fbf65c81a828874533024c8339)。

| 范围 | 数量 | 逻辑性质 |
|---|---:|---|
| 021、025、035、036、038、039 | 6 | 等价；其中021依赖曲线高度与Belyi定理，039涉及标准局部约化结果 |
| 022–024 | 3 | 受限数域归约、数域推广、有效加强 |
| 026–034 | 9 | 条件推论（包含同族应用） |
| 037 | 1 | 已证明的函数域类比 |
| 040 | 1 | 原始Szpiro及弱反向界 |

累计40个专题：1个基准、23个严格等价表达（含同族改写与外引定理）、11个单向推论、5个其他关系专题。并非40个彼此独立的等价判据。

- 017补全初等双向证明；022明确van Frankenhuijsen定理7.6和推论7.7的数域与次数条件，不把单纯整数的非高度整除限制当成已证严格等价。
- 039补写Frey曲线不变量、奇素数乘法约化和2处极小化上界；040区分原始与修正Szpiro。
- 远端回读40条连续编号、23组双向段落；提交前LaTeX环境配对与全部8个书目键检查通过。
- 独立等价整数算法实际验证8310组固定同余变换（1≤D≤30，2≤c≤30，互素），全部通过；相应Python脚本已更新，CI实际运行未确认。有限验证不等于无限证明。
- 主稿对应构建运行48493738074返回completed/failure，原因未定位，尚无PDF编译成功及视觉终检证据。
- 下一批041–060重点是模度数、椭圆曲线算术高度、更多丢番图方程与函数域类比；须先定位原始定理，不强行计入等价条数。

## 第三批（041–060，2026-12-10）

主稿提交：[c904ca8](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c904ca8d2b0a1366996164c69fd6c10488e2ec0e)。

| 编号 | 数量 | 分类 |
|---|---:|---|
| 041–043、053、059–060 | 6 | 等价表达（含同族改写） |
| 045–048、050–052、054–055 | 9 | 条件推论（部分另有无条件证明） |
| 049、056–058 | 4 | 无条件对照及函数域类比 |
| 044 | 1 | 模度数相关猜想，未建立双向蕴涵 |

累计60个专题：1个基准、29个等价表达、20个单向推论、10个其他关系专题。等价表达不是彼此独立的定理数量。

- 041–042通过Frey曲线的显式有理参数、约分控制证明j高度判据；043给出修正Szpiro的加权归一化。
- 044据Pasten论文第3节区分模度数猜想的不同版本；未独立重证深层模形式估计。050引用Granville定理1，明确有限筛与无限筛尾的区别。
- 045给出指数倒数和至多41/42的全分类；051给出ABC到Roth型逼近的条件推导，052及051已有无条件理论；057给出不可分反例。
- 059只对带符号三元组、固定素数幂的指定坐标证明等价，不冒称任意合数或正加数的限制均成立。
- 远端回读60个连续编号，正反向各29段，11项参考文献；提交前环境及引用键检查通过。独立等价整数算法实际验证3043组Frey曲线（2≤c≤100），全部通过；对应Python检验已提交，尚未确认CI运行。有限检验不是无限命题证明。
- 主稿构建运行48494328202返回completed/failure，未定位故障，没有成功PDF或逐页视觉终检证据。
- 下一批061–080将优先补充根基损失、局部高度、算术动力系统及其他有精确文献依据的专题；同时继续检查原有引文和编译故障。

## 第四批（061–080，2026-12-10）

主稿提交：[bef3124](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/bef31241322ea371c817fc25583cfdf049574b8c)，书目核准：[bc2aa9c](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/bc2aa9c53d79b9fc5fb1c2342de838fffc19e1fe)。

| 编号 | 数量 | 分类 |
|---|---:|---|
| 061–064、072–073、076、078 | 8 | 双向等价表达（含同族归一化） |
| 065–070、074–075、077、079–080 | 11 | 条件推论与具体应用 |
| 071 | 1 | Baker 显式加强，未证明逆向 |

累计80个专题：1个基准、37个等价表达、31个条件推论、11个其他关系专题。不是80个严格等价命题。

- 066–067核对Gratton–Nguyen–Tucker定理1.1、1.2，保留非单项式和动态非分歧条件；070给出临界轨道的显式例子。
- 071补写Baker显式式子推出经典ABC的渐近证明；核准2019年Chim、Shorey、Sinha书目和DOI。
- 078给出单位分数和的本原分母参数化及双向证明。独立等价整数算法实际检验3043组（2≤c≤100），全部通过；对应Python检验已提交，CI执行尚未证实。累计分组检验15227组，含同一输入的不同性质检验，非独立数学证明。
- 远端回读80条连续编号、正反向各37段、13项参考文献、34192字符；环境及引用键静态核查通过。
- 查询上一批构建48494328202的audit、compile任务，两者均failure；两份日志下载返回404 BlobNotFound，无法定位原因。最新主稿构建48494996498同样failure；尚无成功PDF及视觉终检证据。
- 下一批081–100为收束批次；随后须进行全书严格审校，包括原始引文与所有深层定理的适用条件、术语排版及实际编译。未满足出版级验收条件。

## 第五批（081–100，2026-12-10）

主稿提交：[05257a3](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/05257a30f8b0e3a630a85a59b4f93fc586d1c692)，书目与反例修订：[03acbc9](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/03acbc99050a1f9625d3dee23613acc8d385df9b)。

| 编号 | 数量 | 分类 |
|---|---:|---|
| 081–083、100 | 4 | 双向等价表达 |
| 084–092、097–098 | 11 | 条件推导 |
| 093–096、099 | 5 | 概念边界、无条件对照或反例 |

另将前批048、077、079由单向推论修订为双向等价；079是048特例。累计100个专题的分类以[全书登记](classification.md)为准，而非历史批次统计。主稿43,327字符、16项书目、44组双向段落，编号、环境及引用键静态检查通过，远端回读确认。新增勾股参数化1521组、奇次幂和554组、四项恒等式999组，共3074组独立等价整数算法实测通过；累计18301组分组检查，不等同于独立证明。Python脚本已追加，CI未确认通过。

最新主稿构建48495907475为completed/failure，未取得PDF。后续按[验收清单](acceptance-checklist.md)开展全书严格审校，不将100个专题写成100个严格等价命题。

## 严格审校第一轮（001–050）

[逐条审校记录](review-round-01.md)；[主稿提交](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a27f8aeb555bc8819f94c46ba270dd59c8c47fac)。

前50条已通读，20条修订，30条本轮保留。018重构一般曲线修正Szpiro的局部公因子估计与零不变量情形，核对Oesterlé原文169–170页；021补齐Belyi拉回及多余除子的高度消去；050核对Granville第992页定理1；八条条件结论明确ABC前提。远端100编号、44组双向段落、17项参考文献、45572字符。新增6312组整数代数检验（225赋值组合，6087个Frey参数；部分与历史输入重叠），已在连接器计算环境实测，Python脚本已更新但未确认CI执行。构建48496705397仍failure，无成功PDF。前50条深层文献逐条终审及后50条全面审校仍未完成。

## 严格审校第二轮（051–100）

[逐条审校记录](review-round-02.md)；[主稿提交](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/65671f8a549c6128c27fea3d6f03ffdfb14c4230)。

后50条已通读，28条修订、22条保留，关联修订021的零除子约定。066修正原始素因子定理的非例外目标点条件并给出原条件反例；067、070补齐动力非分歧及起点条件；090推广到任意次数至少2的整系数多项式，包括重根；077、084、100补全参数化、局部乘积与级数收敛证明。远端100编号、44组双向段落、17项书目、47851字符。新增6554组整数代数有限检验（12步倒数轨道、3043组勾股、499个高度计数、3000组局部剥离），累计31167组分组检验，输入存在重复，非独立数学证明。Python脚本已更新但未确认CI执行。构建48497527266仍failure。前后100条完成编者数学通读，原始文献全文终核、依赖审计、实际编译与独立专家审查未完成。下一轮逐项核准原始文献。

## 严格审校第三轮（原始文献）

[19项文献核查登记](review-round-03.md)；[主稿提交](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e9b089a2d6c3bb479e8f9adae94aa369dbfdb05b)。现有17项逐一登记，新增Langevin1999、Baker2004原始研究。11项取得关键页PDF视觉证据（GNT仅早期预印本），8项网页/书目/摘要级核查；尚不等于全文终审。修订016几何归约、022受限数域的精确量词、040原始Szpiro弱界、044模度数版本、066/067预印本与正式版差异、071显式常数及其他定位；分类表同步090题名。最终远端100编号、44组双向段落、19个引用键均实际使用、50553字符；构建48498484489仍failure。下轮证明依赖与循环论证审计，继续保留文献全文未核事项。

## 严格审校第四轮（证明依赖）

[审计记录](review-round-04.md)、[依赖矩阵](proof-dependency-matrix.md)、[机器可读登记](proof-dependencies.json)、[独立路径检查脚本](audit_dependencies.py)。100条分类齐备，127条规则、17类外部输入。实际运行44条正向、44条反向及39条条件推论的结构可达性检验，88条见证序列远端回读核验通过；空前提不产生登记猜想。018、021、039、042、059及前言消除前提歧义，将Frey局部引理独立。此非形式化数学证明，外部定理及隐含假设仍需审查。主稿51041字符，19项书目，构建48499658855 failure。下一轮同族精简与章节重构，保留编号及分类历史。

## 严格审校第五轮（章节重构与同族精简）

[十章阅读索引](chapter-index.md) · [章节映射](chapter-layout.json) · [第五轮记录](review-round-05.md)。19章重组为10章，保留100个永久专题编号及逻辑分类，正文阅读顺序不再数值递增。45个基准/等价表达按9组同族标记（非独立方法计数）。252处专题引用改为标签超链接，100处分类标识；精简061、073、079等重复论证并写全039受限界。两份自动审计脚本适配章节映射，CI增加方向依赖检查。远端100条、10章、252引用目标、19书目、88条依赖见证结构检查通过。主稿提交 [91eb69c](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/91eb69cad01cc320c9577abac58d57155a8767d5)，56561字符；构建48500458202失败，未取得PDF，实际目录与超链接未验证。下一轮统一术语、前言、封面及排版。

## 严格审校第六轮（文字与版式）

[审校记录](review-round-06.md) · [独立参考文献数据库](references.bib)。完成简洁封面、六段学术前言、11组符号说明、目录和证明样式配置、术语统一与草稿式措辞清理。保留三千弱水杂谈署名和内页水印。ElegantBook类内置biblatex，故将19项书目迁移到references.bib，CI启用Biber并增加后端日志。远端回读100条、10章、44对双向段落、248处专题引用、19项已使用书目，54966字符。主稿 [7926fc4](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7926fc4229f6a3e63cf6cc494099f0899473c1b0)，构建48501342464仍失败，尚未取得PDF，不能确认视觉排版和编译根因。第七轮实际编译及逐页核查。

## 严格审校第七轮（构建诊断，未完成）

[构建诊断记录](review-round-07.md) · [实际编译脚本](build.sh)。隔离环境实际通过4页组件样例的XeLaTeX/Biber编译；修复Fandol回退文件名、中文等宽族及书签间距警告，更新工作流诊断和字体依赖。此样例不是全书。新运行48502289256仍failure，两个任务无步骤、日志404、无产物；未得到完整ElegantBook PDF。可在具备仓库访问与TeX依赖的环境运行 `bash projects/abc-conjecture-equivalents/build.sh`。第七轮实际全书编译及逐页验收保持未完成，第八轮暂不标记通过。

## 第七轮续审（全公式及书目实编译）

[续审记录](review-round-07-continuation.md) · [独立组件测试脚本](audit_components.py) · [单文件离线入口](portable/abc-portable.tex)。945个不同公式（82行间、863行内）逐个实编译通过，19项完整书目Biber/XeLaTeX联编通过；校验值与远端源码一致。最小运行器探针48503996036同样失败且日志不可用，说明阻塞不限于TeX构建。单文件内嵌原版类、书目与100专题，已回读对比，尚未实际编译。完整ElegantBook及逐页PDF验收仍未完成。

## 第七轮全书实际编译成功（2026-12-10）

[完整编译与PDF检查记录](review-round-07-full-build.md) · [已修订主稿](main.tex) · [单文件离线入口](portable/abc-portable.tex)。用户上传源码后，以原版ElegantBook实际XeLaTeX/Biber联编成功，修复061超宽、039疏松排版，优化目录和中文字体面。最终38页A4、19项文献、113个书签、510个内部命名链接无失效目标，23种字体全部嵌入及Unicode映射，末轮指定错误/警告模式无匹配；38页缩略图总览通过。远端主稿blob与本地实编译源码一致。完整PDF在对话交付，未上传仓库二进制；GitHub Actions阻塞未解决，原件待核及独立专家终审尚未完成。

## 阅读重排版

[新版阅读索引](chapter-index.md) · [版式验收记录](review-layout-redesign.md) · [单文件源码](portable/abc-portable.tex)。正文和目录统一001–100连续印刷编号，历史审校使用永久源标识，映射见 chapter-layout.json。原版ElegantBook实际编译45页，512个内部链接有效，19项文献保留，末轮无超宽、缺字及未定义引用，有5处轻微行间疏松提示。PDF已在对话交付。主稿提交 b550f46c8da283ddbaea5b6766e20c6aa4d48cc8。

## 深度扩写第一批（印刷001–020）

[扩写记录](expansion-batch-01.md)。以45页重排版为基础，保留所有专题及连续印刷编号，前20条补充完整引理、双向归约、参数常数及算例，合并短证明。正文50007→61690字符，行间公式84→128，文献19→21。实际完成91895组有限代数检验（部分与历史重合），不是猜想证明；远端静态核查通过。主稿提交453df5cc3481d9ebe92f7932fb258b4769cb083b，单文件入口已同步。扩写版尚未实际联编；45页PDF属于上一版本。下一批印刷021–040。

## 深度扩写第二批（印刷021–040）

[扩写记录](expansion-batch-02.md)。累计40条完成深度扩写；本批完整重写局部赋值、非Wieferich素数定量下界、固定差、Belyi曲线高度归约与固定标记点判据。正文76423字符，196处行间公式，23项参考文献。79857组有限构造检查及88条登记方向见证回读通过；非形式化证明。主稿提交 00d479870676a5a99eb9f25c9ffdd52056b0d7b9，单文件入口同步；新扩写版实际联编与PDF验收未完成。第三批印刷041–060。

## 深度扩写第三批（印刷041–060）

[扩写记录](expansion-batch-03.md)。累计60条完成深度扩写；重点重构整点高度、Granville–Langevin二元型、完全幂及平方自由值、Roth/Ridout型逼近和二次扭曲参数。正文92416字符、268处行间公式、27项文献。49630组有限构造检查、88条登记方向见证通过；Granville大素数筛尾仍明确依赖外部条件定理。主稿提交 55d4a75bfe284cedf95cd893533a5194219c069d，单文件入口回读一致。扩写版实际联编及PDF视觉验收未完成。下一批印刷061–080。

## 深度扩写第四批（印刷061–080）

[扩写记录](expansion-batch-04.md)。累计80条已扩写；正文104693字符、316处行间公式、28项文献。补全Fermat–Catalan签名、Hall与阶乘方程、Frey局部引理、修正Szpiro逐素数归约及j高度。47173组有限算术检查、88条登记方向见证与39项条件推论闭包通过。主稿提交 b3f62caf462af635047247c36d943722ed4b5699；单文件入口回读一致。尚未运行完整新稿联编或Tate算法，外部局部定理精确出处及专家审查仍待核。下一批印刷081–100。

## 深度扩写第五批（印刷081–100）

[扩写记录](expansion-batch-05.md)。100/100专题首轮扩写完成，保留1基准、44双向表达、39条件推论及16其他专题。正文117935字符、356处行间公式、30项文献。新增动力原始素因子有理数域详细归约、Mason–Stothers、正特征、显式加强及级数矩判据。6263组有限检查、88条登记方向见证、39项条件推论可达性通过。主稿提交 d839fe1ed97ef0f4ecce2fec8ca037cdc785cb3c，完整单文件入口已同步。仍需核心二次深化、原始文献终审、实际全书联编和视觉验收；未达到20万正文字符/150–250页/60–100项文献目标，历史45页PDF不代表新版。

## 核心理论二次深化第一专项

[专项记录](deepening-special-01.md)。新增独立章内辅助编号13项（8项原有结论、5项新增结论），详证品质下极限1/3、计数渐近、最优常数凸性、预算极限和临界传递定理。正文123171字符、369处行间公式、33项文献。88802组有限代数检查、88条登记方向见证回读通过。主稿提交 d113207d678e7115ffa3f64eb12f2ce6079fec71，单文件入口同步。尚未实际联编新版，下一专项Belyi映射与Vojta高度理论。

## 核心理论二次深化第二专项

[专项记录](deepening-special-02.md)。几何高度部分新增15个独立辅助编号（8项原有、7项新增），累计28项；正文129477字符、383处行间公式、35项文献。补全显式局部Weil函数、对数分歧余项、截断计数拉回、标记点消除、齐次型高度、有理映射双边高度及正次数高度比较。29462组有限回归、88条登记方向见证及单文件回读通过。主稿提交 bb6266506ef44b25622417d540038de8e30aa9ab。外部深层定理与全文编译、视觉验收未完成；下一专项Granville–Langevin与平方自由筛法。

## 核心理论二次深化第三专项

[专项记录](deepening-special-03.md)。新增13个辅助编号（5项原有、8项新增），累计41项；正文135658字符、399处行间公式、35项文献。补全结果式、判别式、Hensel提升、临界根基指数、任意幂部分及大素数平方筛尾的一元分块证明，扩展Thue增长与局部联合逼近。103403组有限回归、88条登记双向路径及单文件回读通过。主稿提交 5e423669d9b683374db848f65b5c1f1c615ad84b。二维筛法、实际全书联编及视觉验收仍未完成；下一专项Frey曲线、Tate算法与Szpiro理论。

## 核心理论二次深化第四专项

[专项记录](deepening-special-04.md)。累计52项编号辅助结论、37项书目，正文140920字符、415处行间公式。补全Frey极小化有限搜索、半稳定修正Szpiro等价性、小素数赋值界与精确j高度。实际运行[audit_elliptic_local.py](audit_elliptic_local.py)：1965条曲线的2处极小化及6472次奇素数局部计算，1098条完整导子确定，867条后续加性分支未判定。[PARI校验入口](audit_elliptic_pari.gp)尚未运行。主稿提交 84e3570e1e0b7fc923ca345df105115e8dbf4445，单文件回读一致。新版全书联编与外部文献终审仍待完成。下一专项算术动力系统、数域与函数域。

## 核心理论二次深化第五专项

[专项记录](deepening-special-05.md)。累计69个编号辅助结论、39项书目，正文148750字符、431处行间公式。补全动力典范高度尾界、原始素因子权重、临界轨道无条件普通原始素因子、扩域根基与判别式、Fermat提升局部非分歧、Wronskian重数及Frobenius剥离。25363组有限回归与88条登记方向见证通过，主稿提交 5ba88bbc5fc1884411a35d333d27ab1d0a280310；单文件入口回读一致。完整Tate/PARI交叉校验仍受环境限制。下一专项为文献终审、全书联编及出版排版。

## 核心理论深化补充（单临界整数轨道）

保持十章、100个专题及原分类，新增2个辅助定理，累计71项。第070专题推广至固定整数次数 d≥2、正整数常数 b 的单临界多项式，证明刚性整除、Möbius反演、普通原始部分两两互素与每个 n≥2 均有普通原始素因子；进一步在ABC前提下，利用固定次迭代多项式无重根及旧素因子权重剥离，证明一次原始素因子的乘积占近满对数高度。主稿提交 [13808eb](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/13808eb7a72fe24a23a200d008a71733c83bfbc4)，单文件提交 [b1a1efb](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b1a1efb1631ecae641d3639d72e88a4bdadffdc8)，回归脚本 [c583f42](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c583f42e95058112bf3f32e7785d2e1ca84d65f9)。连接器计算环境实际完成1488组精确整数检查（864强整除、144反演、360互素、120增长），非无限定理的替代证明；远端回读主稿及内嵌书目一致，专题顺序、辅助引用和引用键检查通过。Python脚本已同步，未确认CI执行。当前新版未取得全书XeLaTeX/Biber成功构建及逐页PDF视觉验收，不能声称出版定稿。普通原始因子存在性无条件，近满高度的一次原始素因子结论以ABC为前提，不新增严格等价专题。

## 数域理论深化补充（Fermat提升及不同指数）

保持十章100专题及44组双向证明，新增3项独立编号辅助结论，累计74项，书目39项。证明提升在p不整除n时的精确分歧指数 n/gcd(n,s,t)，给出局部不同指数的 Eisenstein 导数上界，进而获得 D(L)+r_L(Q)-D(K)-r_K(P) 介于0和仅依赖n的显式常数之间。三项均无条件，不宣称推出受限数域ABC或证明Vojta猜想。局部非分歧、驯分歧背景核对 [Sharifi 局部类域论第9章](https://math.ucla.edu/~sharifi/notes/algnum-ch09.html) 与 [局部域Kummer扩张讲义](https://openmaths.org/courses/NT-LOC/NT-LOC-12.html)，正文给出独立推导并明确使用标准局部域结构及不同理想导数公式。实际完成27869组循环群计算、125120组野分歧上界整数代入，共152989组有限回归（不是实际局部域枚举或定理证明）。SymPy实数域/数域判别式交叉计算遇到整数基算法ClosureFailure，重试超时，未形成可认证结果；PARI/GP不在当前环境。主稿提交 [1db3b3e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/1db3b3e19d1d6e0414d4a737c03e4b1cb0a286a7)，离线入口 [c6f61b1](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c6f61b11e564b651c68c514d337efab5f0089e3d)，回归脚本 [2626d8d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/2626d8d9258228a95ba00c2b2909cfd94cdc6fc2)。主稿、单文件内嵌书目及专题顺序回读一致；新版全书联编、Python CI执行与逐页视觉终验未确认。

## 有界次数强ABC与曲线Vojta截断高度深化

保留十章100专题及44组经典双向证明，新增3项编号辅助结论，累计77项、41项书目，主稿168149个JavaScript UTF-16代码单元。新增固定模型坏素数统一误差、有限覆盖下判别式和截断计数组合的显式双边界、强ABC与光滑射影曲线截断高度猜想的双向归约。原始依据：Vojta 2011年综述[第219–221页，定理31.1、命题31.2](https://math.berkeley.edu/~vojta/cime/cime.pdf#page=107)，本轮已核对三页图像；新增1998年广义ABC论文书目，尚未逐页终审全文。证明明确最小定义域、相对次数上界、野分歧、附加标记点消除与高维例外集的逻辑限制。不声称经典整数ABC推出有界次数强ABC，也不声称证明任一未解决猜想。实际完成21450组局部不同指数代数上界和1600组误差参数有理换算，合计23050组有限检查，非真实局部域计算或形式化证明。远端回读确认专题顺序、辅助标签、书目键、单文件正文及书目一致。提交：主稿 [8c67fd9](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8c67fd98029a231c1802a01e8b73c2f9dca99a30)，书目 [ab7920f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ab7920f6958bce1056252f68d4fe1e2bb0036040)，单文件 [183d8ff](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/183d8ff88ac8a9bce17ba6296fdb5d33cb76b879)，质检 [953e658](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/953e6588ccff904066cd84dd7c172b9b230a2086)。未实际运行完整Python审计或新版XeLaTeX/Biber联编，未进行PDF逐页验收，未达到出版定稿条件。

## 函数域对数Hurwitz与Nevanlinna截断计数深化

在原十章100专题及44组经典双向证明框架内，新增4项编号辅助定理，累计81项、44项参考文献，主稿172651个JavaScript UTF-16代码单元。证明任意标记除子上的对数Hurwitz公式（含野分歧余项）、最低分歧重数约束下的次数障碍、固定标记集可分非恒定S单位解数的显式有限界、有理函数解析截断计数与紧曲线次数的精确渐近关系。补充解析第一、第二基本定理及亏值限制，区分紧曲线和复平面无穷远贡献。解析定理作为外部输入，不冒称由解析或函数域证明整数ABC。新增Cherry–Ye、Hayman专著和Pasten–Wang论文；核查Springer出版社书目、Hayman书目、期刊DOI及[Pasten–Wang预印本第5页定理2.2–2.3](https://people.math.harvard.edu/~hpasten/preprints/anaGCD.pdf#page=5)页面图像；专著全文尚未核查。实际以SymPy在有理数域精确计算81个非恒定有理映射、810组三点目标的截断数及分歧余项，全部通过；[audit_nevanlinna.py](audit_nevanlinna.py)为对应可复现脚本（独立依赖SymPy，尚未加入CI）。主稿 [5411ee9](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5411ee990207454acd863397b1851a7c7454ccb7)，书目 [35d429a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/35d429a661731969d119cef3c9c598acd62287f3)，单文件 [b59a0af](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b59a0af1c97ad9411da8b79a320d8421eeb66fd7)，回归 [37fc783](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/37fc783fda9e8df3a8679eb7bd8d812cade83080)，书目计数断言 [ec562fc](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ec562fc6111cba6e820a2db34eb7fa56fc1343e9)。远端回读确认单文件内嵌书目、正文和专题布局一致。有限回归不是形式化证明；完整Python审计、CI及全书XeLaTeX/Biber联编和逐页验收仍未确认，不标记为出版定稿。

## 高维Vojta与广义单位方程深化

保持十章100专题、44组经典双向证明；新增4项编号辅助定理，累计85项、45项书目，主稿177271个JavaScript UTF-16代码单元。补写高维截断猜想的精确量词与非截断版本之间的全范围条件归约，证明多项和泛型ABC界、非线性二次例外曲线、非退化射影单位解数上界及退化零和分块参数化。核查[Vojta 1998年预印本](https://arxiv.org/pdf/math/9806171)第6、7、9页图像，定位猜想2.1、2.3、定理3.1；核查[ESS原论文第808页定理1.1](https://arxiv.org/pdf/math/0409604#page=2)图像及Annals出版记录。原文的深层覆盖与定量子空间定理作为外部输入，未独立重证；不把固定S的有限性当成变化S的统一高度估计，不从整数ABC推出高维猜想。连接器计算环境实际完成511组二次曲线恒等式、7154组真子和非零检查、114组归一化条件检查及114组极小零和分块检查，共7893组。对应Python脚本已写入仓库，但未运行全套Python/CI。主稿 [d0d751e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d0d751ea3baf59a355ec37cb7a251255c5a390e1)，书目 [90a6212](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/90a621203c8bb5ec3cf90e3e4063486d0a422fe0)，单文件 [71e2cb7](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/71e2cb79bf3af96969c4b998de7ba10bb945de90)，回归 [e3f4bff](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e3f4bff7b1f25e3c2e6fda947340311d9fab8d87)。远端回读确认正文、书目、专题顺序及标签一致。未完成新版全书XeLaTeX/Biber联编与PDF逐页验收，不标记出版定稿。

## Darmon–Granville下降与广义Fermat变签名深化

保留十章100专题、44组经典双向证明；新增5项独立编号辅助结论，累计90项、46项参考文献，主稿181878个JavaScript UTF-16代码单元。展开三点签名覆盖的亏格公式、球面/欧氏/双曲签名分类、本原加权幂值射影比值的有限纤维、有界次数与固定分歧支集的数域有限性，以及固定系数变双曲签名的ABC条件统一上界。核查[Darmon–Granville原文](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)第515、518、525–527页图像，定位定理2、第1.1节、命题3.1、3.2和下降论证。三点覆盖存在性、Beckmann专门化分歧结论及Faltings定理作为外部输入；不把固定签名无条件有限性误当成变签名的统一有限性，亦明确底数为±1时幂值有限不等于指数元组有限。实际在连接器计算环境完成35990组排序签名分类及次数条件、38375组固定系数公因子界、11645组本原加权射影幂值检查，共86010组精确整数回归；不是实际代数覆盖枚举或无限命题证明。主稿 [8195b7d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8195b7dcf640d4b98bbe0ef8985374149c58461b)，书目 [309ccac](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/309ccac6e0ff598d80e83dcd41a69180fafedfee)，单文件 [e4f8192](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e4f81924e78c7574f1cd99b220c5d9f721105c37)，回归 [a634203](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a634203f3aeceac0ab7a735af4e011cd61918078)。远端回读正文、内嵌书目、专题布局及标签一致。全套Python/CI、完整新版XeLaTeX/Biber编译与PDF逐页审校尚未执行，不标记为出版定稿。

## 显式ABC常数、极端根基亏损与次指数上界深化

保持十章100专题、44组经典双向证明；新增5项独立编号辅助结论，累计95项、48项参考文献，主稿186789个JavaScript UTF-16代码单元。补写Baker显式加强的有限素数截断常数、固定素因子数量的最优对数因子吸收、抽屉原理同余碰撞产生的极端亏损、最优ABC常数随误差趋零的上极限增长限制、次指数上界的逆向根基估计。核查[Bright 2024年期刊原文](https://doi.org/10.4153/S0008439523000784)及[预印本第1、8页](https://arxiv.org/pdf/2301.11056)图像，定位定理3.1及常数6.563；van Frankenhuysen的6.068由该文引言交叉核对，未独立审完2000年原论文。新增[Pasten预印本arXiv:2612.02284v1](https://arxiv.org/pdf/2612.02284)（2026年12月1日提交）第1页定理1.1图像核对，明确尚未审完其全文或确认同行评审，不把次指数上界当成ABC证明。实际完成21组精确整数同余碰撞构造（访问2231个枚举候选）及常数6.563平方除16的精确换算；不将有限检查说成渐近定理证明。主稿 [b2699ca](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b2699ca84cd9c9019bbe0ada3951b8ab0c92c9fb)，书目 [6d780fd](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6d780fd8777cbdca7799369408896eb445ee7163)，单文件 [9566b66](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9566b66d5eec5941389613a637eb6e76f2ee135d)，回归 [c4bac98](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c4bac98c0f3224685e2a8370ea33d6223f90d2c6)。远端回读确认正文、内嵌书目、专题布局及标签一致。完整Python/CI和新版全书XeLaTeX/Biber联编、PDF逐页检查仍未执行；不标记为出版定稿。

## 实与p进对数线性形式、有效单位方程及Pasten预印本局部审查

保持十章100专题、44组经典双向证明；新增4项编号辅助结论，累计99项、51项参考文献，主稿190879个JavaScript UTF-16代码单元。新增固定支集实位置间隔估计、对数不等式显式反演、固定支集局部到整体有效高度界、赋值乘积上界与大指数稀疏性，并独立验证Pasten预印本第5节的模数构造。核查Matveev 2000年出版记录及[Bugeaud–Mignotte–Siksek作者稿](https://arxiv.org/pdf/math/0403046)第16页定理9.4图像；Yu 2007年出版摘要支持固定参数赋值估计，尚未逐项复核通用显式系数。核查[Pasten arXiv:2612.02284v1](https://arxiv.org/pdf/2612.02284)第5–6页图像，明确未逐行验证第2–4节及Shimura曲线赋值乘积输入；记录凸组合的双边范围控制条件，非声称发现反例。未重证Stewart–Yu的1/3指数。连接器计算环境实际通过8564组局部赋值、11988组模数分解、77922组模数幂整除，共98474组有限精确整数回归；不替代深层外部定理或全套Python审计。主稿 [3619918](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/3619918d48d43d95ba443d5c12a051ca0e58d7cf)，书目 [10f4154](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/10f41542060253c84e0709f887c60d2bb8ef2fc2)，单文件 [cfc9a03](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/cfc9a03b5a9557ad88656c59861611a7b40f2216)，回归 [d776c1b](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d776c1b89284cac46f5f725321a20c7b30b11a19)。远端回读确认正文、内嵌书目、专题布局及标签一致。新版全书XeLaTeX/Biber联编、完整Python/CI及PDF逐页视觉验收仍未确认，不标记为出版定稿。

## 赋值乘积、Pasten注入性与ABC例外集计数深化

保留十章100专题、44组经典双向证明；新增6项独立编号辅助结论，累计105项、54项书目，主稿196616个JavaScript UTF-16代码单元。补写赋值乘积与约数函数指数等价、加权评价注入性、同箱差向量双边范围、根基倒数幂截断和、例外集初等计数界及品质依密度趋于1/3。核查[Pasten 2018年7月作者稿第8页定理1.10](https://people.math.harvard.edu/~hpasten/preprints/ShABC.pdf#page=8)原始图像（指数8/3而非文本提取误值3/8），补足R^3输入来源；核查[Pasten 2026年12月预印本第2–6页](https://arxiv.org/pdf/2612.02284v1)图像，展开第2节注入性及第5.4节区间范围的独立证明，尚未重证第3–4节全部行列式及差异度估计、Shimura曲线深层输入或预印本主定理全链。核查[Bernert–Browning–Lichtman–Teräväinen修订版](https://arxiv.org/pdf/2410.12234v2#page=2)定理1.3的3/5+epsilon界及适用范围，明确不使用行列式法，不称为当下最优记录；另补Lichtman 2025与Robert–Stewart–Tenenbaum 2014书目。实际完成6个整数评价矩阵的模1009满列秩回归（秩34、34、72、72、200、200）和12231组根基数对比较，非无限命题证明。主稿 [39c446a](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/39c446ad38eb919c47d54d0d9fc8bd8fd5b124c7)、修订说明 [7d8f01d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7d8f01d51a0f32f2c8c79ab12b78ec087e8c1f10)，书目 [9a90c9e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9a90c9ebbc5868875aa92ba5868670a050989816)，单文件 [4a4a5cb](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/4a4a5cbf70a9dac1e57651c74d736012f9112701)，回归 [c56ca8f](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c56ca8f7bff84cbe8b17532e0c4bfb262bdefa75)。远端回读正文、内嵌书目、专题布局及标签一致。实际检查[GitHub Actions运行48530196390](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48530196390)：compile与audit均为failure，两项日志下载返回404 BlobNotFound，未能定位失败原因；不得宣称新版实际编译或全套Python审计通过。未作新版PDF逐页验收，不标记出版定稿。

## 加权行列式高度与圆弧分布深化（20万源码字符、60项书目阶段）

继续保留十章100专题、44组经典双向证明。新增3项编号结论，累计108项辅助引理与定理、60项参考文献、201304个JavaScript UTF-16源码代码单元（并非20万纯中文正文字符，未据此推算页数）。依据[Pasten 2026年12月预印本v1](https://arxiv.org/pdf/2612.02284v1)第3–4页原始图像，补全局部化整数整除、加权插值行列式高度下界及异常乘子圆弧分布证明，区分消元前Hadamard范数估计和消元后整除性，并将原文末段N!按求和指标校读为N1项。新增Erdős–Turán、Murty–Pasten、Stewart–Tijdeman、Stewart–Yu 1991、Kuipers–Niederreiter及Horn–Johnson六项文献；核对书目和原文参考文献页，未宣称读完六部原始资料。外部Erdős–Turán不等式及Shimura曲线赋值估计仍按已发表输入使用，预印本第5节全部参数匹配尚待独立终审。实际执行Python有限回归：Q=2,4,6、各两组v，均取得40阶非零整数子式且Q^28整除；另1440组有限群正交数对比较通过。脚本已推送并接入audit.py，实际运行的是相同算法的独立Python测试，不是整套audit.py已通过。主稿 [2661e64](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/2661e64c90223b6a06936434dadd29c735044dc7)，书目 [5eb73d7](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5eb73d745ba97e9329648ec18ab8a2c8fe811c99)，单文件 [12b8467](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/12b8467521a2e0c56d616a0c39d9fb608144436d)，独立测试 [bfe4239](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/bfe42390c4227949f87195ff27836f27113c13ee)，审计接入 [b7d8fff](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b7d8fff54e273def7cdfe6f937dc0bd87a2ceeda)。远端回读正文、书目、专题布局、辅助标签、LaTeX环境及44组方向段落结构一致。实际检查[CI运行48531392653](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48531392653)，audit和compile均为failure，日志下载均返回404 BlobNotFound。当前容器虽有XeLaTeX、Biber、latexmk，但git远端主机无法解析，未取得完整源码进行本地编译，失败根因尚未定位；不宣称新版全书编译、完整审计或PDF逐页验收成功。阶段规模目标达到，尚非出版定稿，更非ABC猜想证明。

## 出版终审第1批：第一、二章（20个专题）

本批逐条阅读并复核第1章8个专题、第2章12个专题，其中基准命题1项、经典等价表达19项。检查有限例外量词、正指数反演、品质极限、根基预算、符号归一化、单位方程、幂映射临界指数、固定同余及系数公因子、等差数列、勾股和单位分数双向推导。实际进行10处正文修订：补写完全幂归约的显式误差参数及正指数条件，说明Ellenberg原文互异三元组限制仅遗漏(1,1,2)，简化非空根基预算定义与有限最大值论证，校正正数高度比较条件、计数用语及文献归约说明。复核[Oesterlé 1988年原文第169页](https://www.numdam.org/item/SB_1987-1988__30__165_0.pdf#page=6)猜想3及式(14?)，及[Ellenberg 1999年预印本](https://arxiv.org/pdf/math/9909098)第2–3页定理3、引理4、5原始页面；原文的互异约定另见第1页。对所有100专题逐项核对方向宏：44项各含一正一反，其余56项均无方向宏，不能仅以全书总数相等代替。连接器计算环境实际通过11600组误差参数、3043组单位分数和6086组符号归一化有限回归，共20729组。对应Python代码已加入audit.py，但未宣称运行了完整Python脚本。主稿 [302c130](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/302c1306e180edbbac1097e2759ea04eb9338b50)，单文件 [1fc1738](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/1fc17382be583ff10fd435dad30c9018cf9046ab)，质检 [10ca6ed](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/10ca6edb063515b56c95b846c1f9c40ecf2cac33)。当前100专题、109项辅助结论、60项书目，205595个JavaScript UTF-16源码代码单元。远端回读确认正文、书目、辅助标签、专题顺序一致。最新[CI运行48533935806](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48533935806)仍失败，未完成全书编译、全套Python审计或PDF逐页验收。本批为前两章人工复核与结构/有限检查，非独立专家认证；余下八章待分批终审。此前第五节参数链重构已在主稿提交1e2e41a、单文件1370f7c、回归25d4ada记录，不代表经典ABC得到证明。

## 出版终审第2批：第三、四章（累计42个专题）

本批逐条阅读第三章12个专题及第四章10个专题，含12个经典等价表达；连同第1批共42个专题、31个经典等价表达已经人工复核。实施12处正文修订：明确非Wieferich定量结果的条件性、固定素数集合为空的边界、固定负平移的正值定义域、有限呈示模型及局部Weil函数单边下界、标记点集合有限性、射影变换算例、交叉乘积公因子整除固定行列式、双仿射Bezout恒等式给出的可计算高度下界、几何整曲线假设及负高度情形误差吸收。核对[Surroca 2004年原文第325–327页](https://www.rivmat.unipr.it/fulltext/2004-3s/pdf/22.pdf#page=3)图像（定理1、定理3、引理1），Silverman 1988年书目及后续文献对数下界；未重证一般Belyi存在性及高度机器。实际在连接器计算环境执行5130组交叉乘积、20520组齐次型Bezout高度与公因子、1345组一次赋值非Wieferich、100组Pell恒等式检查，共27095组。对应Python脚本已加入audit.py，未宣称完整Python运行成功。主稿 [76bd5c4](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/76bd5c4c39fc5492023e265a1bc4fcb3a2ad9d66)，质检 [3dfe309](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/3dfe3090f9136b2a7e99d11e2d92c878c24b1b44)，单文件 [c414e4c](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c414e4c1d79850ec9128caa2167a1489b0c279b6)。远端回读确认100专题、109辅助标签、60项书目、206434个JavaScript UTF-16源码代码单元，正文与便携版一致，LaTeX环境配对、逐专题正反方向检查通过。最新[CI运行48534702505](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48534702505)仍为failure，未完成全书XeLaTeX/Biber编译、全套Python运行及PDF逐页验收。其余六章待终审；人工复核与有限检查不等于独立专家认证，也不构成ABC证明。

## 出版终审第3批：第五、六章（累计73个专题）

本批人工复核第五章19个专题及第六章12个专题，其中6个经典等价表达；累计73个专题、37个经典等价表达。实施12处既有正文修订，明确二元型不可约性、判别式根重数、平方自由筛尾先固定分块长度再取极限的量词顺序、固定因子归一化、Hooley三次无条件结果的文献范围、奇偶次数的仿射扭曲参数、三角覆盖光滑性及基域分歧素数的排除、单位底数导致的无限指数表示、Pell与混合满数的边界。新增固定系数固定非零差的变指数统一高度界，利用所有非欧氏二指数签名倒数和至多5/6，导出 M≤(rad(ABk)k^(11/12)/C_(1/12))^12，明确为ABC条件结论。核对[Granville原文](https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf)第992、994、995、1001页图像（定理1、5、6、8及推论1），[Darmon–Granville原文](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)第515、526–527页图像（定理2、命题3.2及下降论证）。未在本书重证Faltings、Beckmann、Belyi及Hooley的外部定理。实际在连接器计算环境执行840组二指数签名、13610组固定差归一化、10250组固定因子、870组扭曲分解及有理交叉相乘有限检查，共25570组（扭曲的重复交叉乘积确认不重复计数）。对应Python脚本已加入audit.py，但未实际运行全套Python。主稿 [6f3feb2](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6f3feb240f37db0be0229bc60efc64810ad11b43)，质检 [a264b01](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a264b01a8c563b0c3128c4fbcbbe943b740b25fc)，单文件 [d0c4e41](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d0c4e4130771b99af8d0455701b0ca0539344ba5)。远端回读确认100专题、110辅助标签、60项书目、207767个JavaScript UTF-16源码代码单元；正文、内嵌书目、布局、标签、专题引用、LaTeX环境配对及44组逐专题正反方向检查均通过。最新[CI运行48535709662](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48535709662)仍失败，未定位根因，未完成全书XeLaTeX/Biber编译、全套Python及PDF逐页验收。余下四章27个专题待分批终审；本批人工复核不等于独立专家认证或经典ABC证明。

## 出版终审第4批：第七、八章（累计86个专题）

本批人工复核第七章8个专题及第八章5个专题，其中5个经典等价表达；累计86个专题、42个经典等价表达。实施10处既有正文修订，明确整体极小模型的同构范围、零不变量赋值、带符号三元组的最大绝对值、j高度单边常数、模度数数量级与精确Szpiro指数的区别、GNT引述范围、首次到达层及简单逆像的临界点条件、一次赋值参数与临界轨道指数换算。新增定理szpiro-six-fifths：直接构造 Y²=X³+2(a−b)X²+c²X，判别式−256abc⁴（此处为−256·a·b·c⁴），证明所有奇坏素数为极小乘法约化，2处c4赋值至多9，故极小判别式绝对值至少2^(-16)ab c⁴≥2^(-17)c⁵，从原始Szpiro推出统一弱ABC指数6/5+epsilon；不声称推出经典ABC。核对[GNT 2012预印本](https://arxiv.org/pdf/1208.2989)第1–2页定理1.1、1.2图像及期刊出版记录，保留非例外目标条件，不将预印本的单项式排除条件直接当作本书假设；核对[Pasten 2018年作者稿](https://people.math.harvard.edu/~hpasten/preprints/ShABC.pdf#page=16)第16页式(5)、(6)、猜想3.1、3.2及注3.3。未重证完整Tate算法、Ogg公式及模性等外部理论。实际在连接器计算环境执行12231组替代模型不变量及2处赋值、46558项奇素数局部单位性、180组临界轨道刚性及原始部分互素检查，共58969项。对应Python代码加入audit.py，未实际执行全套Python。主稿 [aa2cc51](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/aa2cc51bdaa73dcce1268e8f42f884241d330dcb)，质检 [b7c750e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b7c750e5688d83a9570dd89639238367459b58d0)，单文件 [c2f7ca8](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c2f7ca847bc3a9ff4cea780678cb59e8a4480cc4)。远端回读确认100专题、111辅助标签、60项书目、209304个JavaScript UTF-16源码代码单元；正文、内嵌书目、布局、标签、专题引用、LaTeX环境配对及44组逐专题正反方向检查均通过。最新[CI运行48536551637](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48536551637)仍失败，未定位根因，未完成全书XeLaTeX/Biber编译、全套Python及PDF逐页验收。余下两章14个专题待终审，本批人工复核不等于独立专家认证或经典ABC证明。

## 出版终审第5批：第九、十章（第一轮人工复核覆盖100个专题）

本批逐条复核最后14个专题（其中2个经典等价表达），累计覆盖十章100专题及44个经典等价表达。修订15处既有正文：归一化判别式与截断根基损失的等号充要条件、模型与支集适用范围、次数1覆盖、误差函数局部有界性、几何整曲线、正特征纤维长度及野分歧严格性、Nevanlinna有限逆像计数、凸组合及分箱的非空条件、校正后模数必大于1、预印本日期及已发表外部输入说明。新增sharp-asymptotic-inversion定理，在假设 log log c≤κ log R/log log R 下，通过重复代入严格推出 liminf log R/(log log c·log log log c)≥1/κ；该反演以预印本陈述为前提，不等于经典ABC。复核[Pasten v1](https://arxiv.org/pdf/2612.02284v1)第1、5、6页原始图像（arXiv提交12月1日，PDF署12月2日）及[Vojta 1998](https://arxiv.org/pdf/math/9806171)第6页猜想2.1、2.3；复查例外集论文arXiv:2410.12234的v2版本记录。van Frankenhuijsen 2020年原PDF此次访问未成功，未冒称重新核对其原页。实际在连接器计算环境执行3440项局部不同指数代数比较、3160项校正因子互素检查、377项有限域Frobenius恒等式，共6977项精确有限检查，以及539项浮点标量反演检验；浮点检查不计为精确整数证明，也不构造真实局部域扩张。对应Python代码已提交，但未运行全套Python。主稿 [685bb26](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/685bb2613f455cc61c3deb3c00fee0297a24c74c)，质检 [6960ce7](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6960ce7eafb8217d681914a50bb263f2bd8e9832)，单文件 [af676af](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/af676af76911dd1102dc800e1e8174630d413d81)。远端回读：100专题（基准1、等价44、条件推论39、其他16），112辅助标签，60项书目，210662个JavaScript UTF-16源码代码单元；正文、书目、布局、标签、专题引用、LaTeX环境配对及44组逐专题正反方向均一致。最新[CI运行48537362891](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48537362891)的compile及audit均failure，两个日志接口实际返回404 BlobNotFound，根因未定位。第一轮分章数学人工复核覆盖全部专题，不是全部外部定理重证、独立专家认证或出版定稿。下一阶段优先解除编译阻塞、执行全套审计、核对所有原始文献及统一符号术语，再以真实PDF逐页视觉验收；不宣称经典ABC已证明。


## 出版级综合验收第1批：构建及审计入口修复

当前正文未改动：100专题、112项辅助结论、60个书目键全部被引用；主稿210662个JavaScript UTF-16源码单元，全文源码包含64577个Han脚本字符（含前言、标题及注释，不是纯正文净字数）。20万源码规模目标已达成，不得宣称20万中文正文已经达成。

确认README旧命令的 -bibtex- 禁用了书目后端；在隔离环境用最小BibLaTeX样例实际复现：退出码0但无bbl、引用未定义，改用 -bibtex 后实际调用Biber 2.20且产生bbl。旧CI的compile任务重复执行audit.py、audit_dependencies.py，可能在XeLaTeX启动前因审计失败退出；但现有CI未提供步骤或日志，不能据此认定远端失败根因。

新build.sh支持独立编译，清理旧PDF、bbl、blg和log，启用Biber、校验实际bbl书目键全集及blg警告、最终引用及缺字，生成源码和PDF哈希。新audit.sh依次运行audit.py（含audit_height.py）、audit_dependencies.py、audit_nevanlinna.py、audit_elliptic_local.py，分别保留日志及退出码；任何脚本失败整体非零且不跳过后续测试。CI审计使用隔离venv固定SymPy 1.14.0，编译和审计任务彼此独立。audit_elliptic_local.py仍为部分Tate分支，未判定者不视为已完成完整导子验证。

实际将audit.sh及audit_nevanlinna.py复原到临时环境，并用git hash-object核对分别为6f0ea5dc2091c729b5bfd504b7f4b6cab24d5403及dee3977babea683ac4b4ff97a32b171a6ea08d63，与远端完全一致。原版Nevanlinna脚本实际执行：81个有理映射、810组精确检查通过。audit.sh以该真实脚本和另外三个测试占位脚本测试：全成功时返回0，注入首项退出7时仍执行后续全部脚本、记录7、整体退出1。此为入口控制流测试，不是完整全书审计通过。当前容器git ls-remote仍报Could not resolve host: github.com，未取得完整主稿本地编译。

提交： [build.sh](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/fa7a3146819eba3c9d9cc58e1c476e755169dcc8)、[audit.sh](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/c0fd518764fcc59445817f8e63f311c1aca6bb91)、[CI](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e0d1adbdf0365150bf20e2eacd28b0214896eb36)。新工作流[48538330144](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48538330144)仍failure；构建故障根因未定位。未生成新版全书PDF，不标记出版定稿。

## 出版级综合验收第2批：PDF结构预检及源码快照校验

正文未改动，仍为主稿blob 70a714561564ef4cf8086e762fda6cfd7d9fd646、100专题、112辅助结论、60书目。连接器远端回读逐字比较便携版正文、内嵌书目和模板（封装允许补末尾换行），并核对三项来源Git blob标记，全部一致。新增audit_snapshot.py并接入audit.sh，检查实际原件字节哈希和便携版封装内容。临时独立测试：正常快照通过，篡改正文、书目、模板、来源标记四个反例全部拒绝；测试脚本Git blob b957314ee33eec1a623ce28c6248c6128038fea5与远端完全一致。

新增audit_pdf.py（PyMuPDF 1.26.7、Poppler）：根据源稿专题数量检查Hyperref的section.N命名书签顺序及实际页目标、内部GoTo与已解析命名链接、A4页面尺寸、中文署名和参考文献可提取文本、字体嵌入，并记录每页文本量、外链数、缺ToUnicode警告、PDF与源稿SHA256及JSON报告。实际使用XeLaTeX/latexmk编译三页独立book类样本；发现默认书签标题无编号、合法命名链接可能被标为LINK_NAMED，已依据真实命名目标修正算法。正常样本3专题书签、7内部链接、7种字体均嵌入，0错误、2个Fandol字体无ToUnicode映射警告（文本仍可提取）；故意增加一个源稿专题、故意破坏一个PDF链接目标的两次负向测试均返回非零。远端脚本Git blob 46532cdfe845fd30479ad196bf704b4bf70befab与本地实测代码一致。此为三页测试样本，不是当前全书PDF；警告须人工核查，不以结构通过代替视觉校样。CI编译后增加独立PDF预检步骤，JSON纳入诊断产物。

提交：[PDF预检](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7a9b8311d32f5e413e168a11be9aa4c8cb44d2d3)、[CI接入](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/16385baa6b50cb8fbe445723d2e916f52b23a485)、[快照校验](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6e1ddf398111feed3ccfc96252b9e8d716b9f65d)、[审计入口](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/607397b0118f51b2e5dbfc55680c1c02e903f23b)。最新[CI 48539527328](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48539527328)仍失败；此前48538330144产物列表为空。当前容器git ls-remote实际仍报Could not resolve host，未取得新版全书PDF，未运行全套Python审计。可在能访问仓库的环境运行构建，或将当前单文件源码作为附件提供给隔离TeX环境。仍不标记出版定稿。


## 出版级综合验收第3批：依赖分类与条件隔离

正文未改动，主稿blob 70a714561564ef4cf8086e762fda6cfd7d9fd646。对100个正文专题逐项核对逻辑分类与登记编号，而不只对比类别数量。新增规则类型约束：正向只允许基准/等价输入并得到等价结论；反向只允许等价输入并得到基准/等价结论；条件推论只允许基准、等价或已登记条件推论输入，不得作为双向等价见证的输入。拒绝自依赖、重复前提、重复外部输入、未被任何见证采用的双向规则以及重复条件结论。禁止GRANVILLE、GNT1、GNT2及受限/有效ABC等条件性外部输入进入双向见证；VF2020、VF2002的额外输入当前规则模型尚未表示，因此拒绝在现有规则中使用。

实际在连接器JavaScript计算环境对当前远端原件运行对应新增约束：100项分类、127条规则（44正向、44反向、39条件）通过；七项故障注入（正文误分类、条件推论混入反向、自依赖、外部条件泄漏、未登记见证、重复条件结论、未建模受限假设）均拒绝。另对原件重新计算88条见证与闭包，正向可达45项，正向及条件合计可达84项，空前提闭包为空；100专题顺序与布局登记一致。GNT1、GNT2、PELL、STEWART、VF2020、VF2002六个外部节点没有出现在当前规则中，不代表已完成这些外部定理的验证；规则图不等于全文证明依赖。Python新增脚本已提交并远端回读确认blob 3c74de0a7bdc674476d32a776312ea12e19b5055，尚未实际运行其完整Python版本。

提交：[依赖审计强化](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5352d1f3fc9dbe409fdbcd3ac18d036aba4bb2a3)。[CI 48540534606](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48540534606)仍失败；任务步骤数量为audit 0、compile 0，不能定位远端根因。当前源码快照的完整Python审计及XeLaTeX/Biber联编仍未确认，不继承历史校样验收，不标记出版定稿。此为人工登记的结构审计及故障注入，不是ABC猜想证明或独立专家审查。


## 出版级综合验收第4批：完整导子交叉验证入口

主稿及编号未改动。原GP仅输出七个样例，现覆盖正整数互素参数a+b≤80的1965组有序参数及一个带符号样例(-1,32)，共1966组；不将有序参数计为互不相同的同构类。使用PARI的ellminimalmodel、ellglobalred、elllocalred获取极小判别式、导子及每个坏素数（另包括2）的局部数据，参照[PARI官方函数手册](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html)。Python入口核对样本完整性、极小判别式、Kodaira型、Tamagawa数、Ogg公式、局部导子乘积和此前已判定分支；缺少GP、异常输出、重复或漏项、不一致均判失败。完整报告包含逐曲线数据，执行诊断保留标准输出和标准错误。

实际在隔离Python环境对校验器运行一个预设样例（a=b=1，判别式64、导子32、2处III型与Tamagawa数2），并注入八种故障：缺结束标记、重复记录、错误局部指数、错误全局导子、错误Tamagawa数、意外素数、缺失素数、结束后额外输出，均拒绝。样本枚举实测1966组；Python语法检查通过，校验器和GP脚本Git blob分别为f8f765aff197ea7d9564da9b43e9522a0843bd66及4e2c82869c240b28acfb73cc170912c807adaaf0，与远端一致。样例使用预设参考数据，不是实际PARI调用；当前容器无GP/Sage，未执行完整交叉验证，原867组未判定参数仍不得视为解决。CI已安装pari-gp并将交叉验证列为第六项强制审计；对应运行48541150912：completed/failure。仍无新全书PDF，文献终审和独立专家审核未完成。

提交：[GP覆盖扩展](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/07108987edbb9a4abe1b4cb811db0e5da571afbf)、[交叉校验器](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/4704daf136838fe0a3c8d72292da4c79951c236a)、[审计接入](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ccff3f4453b79e55520ef8ebdcd78eb4db4e45f0)、[CI依赖](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/3d659fa6ae719e05ca5a350f30c2c5b2462b2ee0)。未宣称出版定稿或证明ABC。


## 出版级综合验收第5批：外部定理原件定位及正文修订

本轮修订066、067、071、095四个专题的文献定位和适用范围，并补入Stewart–Yu定理2的分布敏感界及其弱化推导。正式2001年论文[作者公开PDF](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf)第170、171页图像已实际核对：定理1式(5)覆盖所有正整数本原三元组，定理2式(6)要求c>2，最大素因子对1的约定为1。用根基R与最小最大素因子P_*换写；由两两互素得P_*³≤R，再由迭代对数比趋零得到有效的弱化形式。未重证原论文的深层p进线性形式。

[GNT 2013期刊先行版](https://people.math.rochester.edu/faculty/ttucker/Papers.dir/Prim.pdf#page=1)实际取得可读全文文本，第2页定理1.1、1.2及推论1.3、1.4、第13页注5.5已核对；截图接口失败，不能记为视觉核验。区分数域ABC条件、函数域Yamanoi输入、正典范高度、非例外目标、动态非分歧。原第066、067专题的有理域证明保留，不将外引定理作为经典ABC的反向见证。[Baker显式猜想MPIM 18-51研究稿](https://pure.mpg.de/pubman/item/item_3189879_3/component/file_3189880/Chim-Shorey-Sinha_On%20Bakers%20explicit%20abc-conjecture_oa_2019.pdf#page=6)文本第2页猜想1.2、式(1.3)及第3页定理1.3、1.4已核查；截图失败，不混用期刊页码，不把条件界当无条件定理。vf2002与vf2007仅再次核对出版社摘要，未取得全文。其余未核外引仍保留。

正文、书目、便携源码已同步提交并远端回读逐字核对内嵌模板、书目及正文与三项Git blob标记。100专题、112辅助编号、60书目键不变，60键均有引用且无未知键；主稿211387个UTF-16代码单元、64905个Han脚本字符（不是正文净字数）。此次未完整执行Python审计或XeLaTeX/Biber，新版构建48541710401为completed/failure；未生成新PDF。尚有完整Tate/PARI计算、外部全文复审及独立专家复核待完成。

提交：[主稿](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7e16664d6e8c2a5f4d37bad6473f8d10dea6b0c0)、[书目](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/325ebf2840e2f806b66dc0ecae899b1c0d231187)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/477346e0dbf8563631e8835ef9d13afa07e09f23)。


## 出版级综合验收第6批：几何原件核对、记号与有效性专项

实际查看[Vojta综述](https://math.berkeley.edu/~vojta/cime/cime.pdf#page=107)正式第219–221页图像，核对带标记点Belyi定理31.1、命题31.2及式(31.2.1)–(31.2.5)中的对数典范除子、截断计数及不同指数比较。明确有界次数时的误差控制和强ABC假设，不将它当成整数ABC的无条件推广。实际复查[Luca原文](https://hrcak.srce.hr/file/7833#page=2)第270页图像的式(3)及命题1；Overholt原文仅取得出版社书目信息，vf2002/vf2007仅有出版社摘要，不把综述或转述视为原论文全文审查。

主稿修订九处定点内容：记号表补最大素因子在单位上的约定、一次赋值部分和判别式归一化；统一素因子、平展术语，将数域专题中的15处误差符号epsilon统一为varepsilon（保留后文指数向量的epsilon）；更正024零标记除子与典范除子高度的区分，展开有效常数传递，明确所需的四个误差常数、Belyi映射及有限例外点的有效计算仍是额外算法输入；补充001、021、023、089的引用与边界。不是独立重证外部定理，也未宣称得到有效ABC。

三份源码远端回读核对主稿、内嵌书目、模板及Git blob标记一致；100专题、112辅助结论、60书目键全部引用且无未知键；180处专题引用及52处辅助引用均有目标，88条方向见证重新通过JavaScript结构检查；主稿212585个UTF-16代码单元、65362个Han脚本字符（非正文净字数）。本轮未执行全套Python、PARI/GP或完整XeLaTeX/Biber联编，构建48542493794为completed/failure。仍无新版PDF；最终视觉校样和专家终审待完成。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b94e799d000c3c0b17dd1c24ff50a2296fed8655)、[书目](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/be412dd53d706e76eea013c558f436829179a634)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/51ba9931ed66364105b0f0b95b9ed3fe49722265)。


## 出版级综合验收第7批：实际组件编译及终稿日志门禁

远端上轮构建48542620961的compile与audit两项任务均failure、steps为空，产物总数0；两条任务日志接口均返回404 BlobNotFound，无法由此确定远端失败原因。隔离环境实际git ls-remote报无法解析github.com；有XeLaTeX（TeX Live 2025/dev Debian）、Biber 2.20、latexmk、Fandol字体，但无PARI/GP，未能将完整仓库主稿导入该编译环境。

新增audit_tex_log.py：最终日志出现未定义引用、重复标签/目标、缺字、要求重新编译或Biber、严重错误、横向或纵向Overfull盒子时判失败；记录行号、点数及其他警告。实际运行latexmk -gg -xelatex -bibtex联编独立book类中文样本（含第024专题有效高度常数传递的两条公式、平展术语、交叉引用和一条样例书目）：生成3页PDF，最终日志0硬错误、0溢出、0其他警告；实际查看第1页渲染。第一次门禁误把latexmk的XDV输出当作未生成PDF，已修正为允许PDF或XDV日志记录，并由build.sh另行检查真实PDF非空。另实际编译带重复标签、缺失引用和刻意过宽盒子的反例，门禁拒绝（4条硬错误记录、1个130.15001pt溢出）。在正常日志上注入缺字、重复目标、Biber重跑、引用重跑、纵向溢出以及空日志6种反例，均被拒绝。远端脚本blob 259fd412d5d2d992042964d1b4070c5e77e88e28与本地实测完全一致。上述是独立组件、故障样例与日志检测测试，不是全书编译。门禁已接入build.sh，并清理上一轮PDF/XDV、书目及验收报告；尚未在全书环境实测。

上一轮第024专题新增高度常数传递已代数复查：将高度加法性单边上界与截断高度上界、N-h_D'上界相加，再取delta=1/(2t)即可；结论仍依赖所列四个可计算常数及有限例外点处理，不冒称给出全部有效算法。主稿未修改；远端回读确认主稿、书目、模板、便携源码一致，保留100专题、112辅助结论、60项参考文献。工作流48543351231状态completed/failure；当前全书PDF及完整数学审计均未完成，不标记出版定稿。

提交：[终稿日志审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6390af223a911429d38d8cc910eea30f49230897)、[构建入口强化](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/f73ec5330cb49b2aace53ef972709451a26cec72)。


## 出版级综合验收第8批：Frey曲线2处极小化的闭式充要判据

主稿039专题将原64种整变换枚举化简为三个互斥同余条件：b偶时16|b且a≡−1(mod 4)；a偶时16|a且b≡1(mod 4)；c偶时16|c且a≡1(mod 4)。用判别式赋值及五项系数整性证明第一种充要性，再通过交换非零根及整平移推导其余情形。获得精确极小判别式及c4公式；尺度2可行时确定2处良好或乘法约化及全局导子。尺度不可行时仍需完整Tate算法。此为无条件局部论证，不依赖ABC或Szpiro。

独立JavaScript及隔离Python整数实现对照全部模64的3072类至少一个参数为奇数的余数组合（192类可缩放），以及区间[-128,128]内40170组非零且和非零的带符号互素有序参数（2614组可缩放），均无不一致；原正整数c≤80的1965组在JS中仍有127组可缩放。余数检查覆盖五条整性条件依赖的模数；有序参数并非互异同构类。已将闭式判据断言及3072类回归写入原Python脚本，未实际执行该脚本的全套测试。此前867组后续加性分支未解决，PARI未运行。

远端回读主稿与便携正文一致，100专题、112辅助结论编号保持，180处专题引用及53处辅助引用目标存在；书目未修改。主稿213912个UTF-16代码单元、65822个Han脚本字符，非正文净字数。隔离环境git ls-remote仍无法解析github.com，完整联编未完成；上轮构建48543351231失败，本轮最新状态未取得。原始文献全文、全书PDF与独立专家复核仍待完成。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7624109a724d1a8400e28c49860d64818ae6c666)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/47ff9d007e19109c40b94d9b52ba8f7154368ef0)、[交叉断言](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a082026c471587bd865dbc0c2a961795d2a8ae65)、[余数回归](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/8ce31ea4c8e89980ea78689e7bc3759f02a095df)。


## 出版级综合验收第9批：Frey完整导子及几何约化类型

取得Diamond–Kramer 1995正式原文可读文本（MRL 2, 299–304，第300页引理2及第301–302页引理3；DOI 10.4310/MRL.1995.v2.n3.a6），原PDF截图请求失败，不记为视觉核验；Dieulefait–Soto arXiv:1811.05957v2第14页图像复核了归一化导子表。原曲线先经不改变同构类的交换根与平移归一化成B偶、A奇，再区分A模4；A≡−1时直接调用原文局部分类，A≡1时用−1二次扭曲、上编号断点和Swan导子计算（e=1另用Tate早期分支）。对扭曲的e=3,4分支，用Tate三次辅助式排除Ogg分支数可能重合的星型例外。获得所有本原参数的导子及几何Kodaira类型；并未重证原文全部局部分类及Tate算法，也不计算未知Tamagawa数。

实际在JavaScript中枚举1965组有序正整数参数c≤80，得到类型分布：III 971、I1* 248、I0* 248、III* 122、I2* 122、I0 71、I4* 71、I2 32、I6* 32、I4 24、I8* 24。全部通过极小判别式赋值和Ogg公式的一致性核算。原867组未判定者现有闭式几何类型和导子，Tamagawa数仍保留None；原1098组早期分支由新增断言保留，实际完整Python和PARI运行未完成。本轮数字为依据定理计算的结果，不是独立PARI验证。PARI校验器对全部几何类型和导子硬比较，仅在先前Tamagawa未知时允许由GP补齐；未知值不得当成已验证数据。

039正文更新算例(1,8,9)的2处I2*、全局导子48，原粗界收紧为R/2≤N≤16R。新增原始文献1项，书目合计61；审计脚本书目计数同步修改。远端回读确认主稿、便携正文及书目一致，100专题、112辅助编号不变，61书目键均引用，无未知引用，180处专题及53处辅助引用目标存在。主稿215762个UTF-16代码单元、66470个Han脚本字符。工作流48545489560状态completed/failure；未生成新版全书PDF，独立专家终审尚未完成。

提交：[数学正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a0eade223ac74e7ed6c5e963ba5b285d56e166c0)、[书目](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/cf9daacfe0e52cf14e74f01795a6dfac71b9761a)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/65cb00a1164b57830812ceec8e2322d7c4481976)、[局部公式](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/eb3dbbf81886e390b5dc9799b3ec7fa848332de5)、[PARI交叉核验](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/f1f95bf104e5f24741b58979220075a53d486f0a)、[书目门禁](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/61cb260ea6d6f71dbfd3fa3c7c975e9f0a408fb0)。


## 出版级综合验收第10批：Frey全部局部Tamagawa数及独立文献复核

新增Barrios–Roy（Pacific J. Math. 318 (2022), 1–42，DOI 10.2140/pjm.2022.318.1）作者稿，实际查看第4、19、20、21页图像，核对引理2.1、2.2及定理3.7证明。作者稿表(3.19)的I0*一行与第20页Case 2的论证存在冲突：表列f2=2、t2=4，而该参数的原极小判别式赋值为8，三次式T(T²+T+1)只有一个F2根，因此Ogg及Tate给出f2=4、t2=2。书稿明示这一差别并采用可核验的计算，不声称已确认正式版是否已修正。对I1*给出简洁整变换(x,y)=(X+2,Y+X+2)并计算终止二次式；对偶数星型I_n*直接计算终止二次式T²+T；对乘法类型计算切锥。III*的类型与分支群仍调用局部分类定理。奇素数处使用Legendre符号统一计算Tamagawa数。全部属于Frey族的局部分类，不等于通用Tate算法实现。

本轮在隔离Python实际运行两套2处判定（闭式余数及Tate辅助多项式，III/III*等共同使用外部已知分类）：c≤80的1965组本原正整数有序参数全部一致，原867组未知Tamagawa中495组为2、372组为4；[-128,128]内40170组非零互素且和非零的带符号参数全部一致。另实际用奇素数Legendre符号与直接枚举奇点、节点切锥对照6472次，分裂3241次、非分裂3231次，无不一致。两套计算共享理论输入，不是独立PARI或专家证明。远端局部Python脚本更新了闭式判据、辅助式交叉断言和小素数旧实现比对；完整远端脚本尚未原样运行。PARI交叉门禁现要求每个局部数据与本地三元组严格一致，不接受未知Tamagawa值。隔离环境无GP、Sage、cypari2，GitHub克隆报DNS失败，尚未执行全套PARI或全书联编。

039正文、便携源码及书目同步；远端回读主稿及书目与便携内嵌文本一致。100专题、112辅助编号、62书目键全部引用且无未知键，180处专题、53处辅助引用目标均存在。主稿218264个UTF-16代码单元、67036个Han脚本字符，非正文净字数。工作流48546506360状态completed/failure；未生成新版全书PDF，独立专家终审仍待完成。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6eebc8a1df2544a60434f9ea7e3fe96b4f64ec38)、[书目](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/f22094d0da5c276c7968b5b8b2a5a91722fa2164)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d3ee3209522ebaba5e2472062a96011d43e51c62)、[局部数据](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/132193d9594e7c2860aa2f57eb4f1d500b25c5dd)、[PARI门禁](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9f403d54746c872ae90440cd2a3eb5fe2dcb3b0c)、[书目数量](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5bacd9ad0fe34ee1ae1baf75f0aa23ef5eee4db8)。


## 出版级综合验收第11批：修正Szpiro及半稳定子族归约

实际查看[Oesterlé 1988原文](https://www.numdam.org/article/SB_1987-1988__30__165_0.pdf)第168–170页图像，核对猜想2（半稳定原始Szpiro）、猜想3、4、4'、式(12?)、(13?)、(14?)、(16?)、(17?)；原文更精细局部整除界为6，本书仅独立推导较粗但改进的432。对非零不变量，m=min(3u,2v)，q为截断根基指数，m+q-u-v-f≤floor(m/6)+1；结合2、3处m≤21、16，局部指数上界分别为4、3，从而gQ≤432|c4c6|N。保留零不变量分支的独立界，并给出从ABC常数到修正Szpiro常数的显式传递。反向保留无条件粗导子上界，不依赖第9、10批尚未经PARI独立复核的精确表。

半稳定逆向由16次幂改为4次幂：(A,B,C)=(c^4-b^4,b^4,c^4)，R'≤4Rc³，必有16|ABC。重新排列零和参数并整体变号得到偶数b'及a'≡−1(mod4)，使用显式半稳定模型。若偶数赋值为4，2处良好、N=R'/2；更大时为乘法、N=R'；两者皆满足所需N≤R'。参数δ=ε/(4+3ε)，显式误差常数及仅半稳定Frey族的修正Szpiro、j高度受限形式已补入，不增加44项专题编号。040区别原文半稳定原始Szpiro的更弱前提与书稿自证的全体曲线前提。

实际JS整数计算在u,v=0..100的保守局部赋值范围内检查2处3662、3处2738、p≥5代表1971个组合（最后一组排除u=v=0、q=1的坏约化特例，该特例直接由f≥1处理），最大余量4、3、0。另实际对1965组c≤80的本原正整数有序参数验证四次幂归约、根基上界、归一化及c4下界，全部通过，2处良好971组、乘法994组。新增同类Python回归入口，完整Python脚本尚未原样运行。上述有限检查与理论证明分开，不是证明ABC或独立专家复核。

主稿与便携内嵌正文、书目回读一致；100专题、112辅助编号、62书目键全部引用；180处专题、53处辅助引用目标均存在。主稿219974个UTF-16代码单元、67703个Han脚本字符（非正文净字数）。工作流48547370238状态completed/failure；完整PARI及XeLaTeX/Biber尚未通过，未生成新版全书PDF，不标记出版定稿。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/23140e505f957fd487547fce7387a0f3c4a820e1)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/45092eeb078ae3f76e7e8c242366c964d24ba8d4)、[回归审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7a14046767bc2d90678e326ab0b16215074e4407)。


## 出版级综合验收第12批：固定非分裂三次型、截断计数及曲线拉回

复审016、021、025、026、027、053、081、083专题，实质修订016、081、083。016补充本原齐次型在P¹_Z上的固定闭包规范：去除系数内容c_F后，截断计数精确等于log rad(F_0(x,y))，与原型对数根基之差介于0和log rad(c_F)；坏素数上仍不主张未截断交数有界。083补充一般充分条件：若固定约化除子D的支集包含某个有理映射的全部分歧值，且其约化逆像D'至少含三个有理点，则固定D的精确高度判据蕴含ABC。利用无条件的高度函子性及截断拉回，误差参数取ε/k；无外部分歧时deg D'−2=k(deg D−2)，若有外部分歧则直接消去后仅余1−r_out−kη的高度系数，不能直接恢复ABC。

081给出明确例子F_0(U,V)=V(U²−3UV+9V²)，仅一个有理零点。令P=X³−3XY²+Y³，Q=XY(X−Y)，W=X²−XY+Y²，精确恒等式P²−3PQ+9Q²=W³。对本原坐标及Q非零，逐素数取模证明gcd(P,Q)=1；H=max(|P|,|Q|)≥M³/8，W≤3M²。仅假设该固定F_0的根基估计，以η=ε/3代入即恢复标准三点根基估计。另独立说明三次映射的两处三重分歧耗尽总分歧次数4，约化逆像QW有5个几何点及3个有理点，符合083的一般判据。两处交叉引用只作解释，直接整数证明不依赖083逆向，避免循环论证。不声称该例为文献原创或任意固定二元型均等价。

实际JS BigInt整数回归检查[-128,128]内40170组本原有序坐标（排除xy(x−y)=0，含1965组0<y<x≤80的正整数子集），恒等式、互素性及高度上下界全部一致；另检查6个内容因子、[-20,20]内本原坐标与6个小素数的36792项整除指示关系，无不一致。新增对应固定三次型Python回归入口，完整脚本尚未原样运行。有限计算不是无限命题的证明；一般结论以正文代数及几何推导为依据。公开文献检索仅确认Granville–Langevin全称形式的背景，本轮没有新增外引文献或声称再次完成原始PDF视觉核验。

主稿、内嵌正文、书目远端回读一致；100专题、112辅助编号不变，62书目键均引用，185处专题、56处辅助引用目标有效，LaTeX环境配对通过。主稿222793个UTF-16代码单元、68655个Han脚本字符，非正文净字数。工作流48548154443状态completed/failure；完整PARI、全书编译及专家独立复核仍未完成，不标记出版定稿。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/56e69ef95395abe5dea2e3975875d87101c274ab)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/d04dc5c66856d5f2796104f138ab70047e570208)、[回归审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6739a5c6e88dbb63de13155d6fbdc5aff91acea3)。


## 出版级综合验收第13批：低重数根基、幂自由值密度及射影同步逼近

复审028、034、046、047、050、051、052、084专题，实质修订028、050、084。实际查看[Granville 1998原文](https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf)第992页定理1、1001页定理8及式(4)图像，核对固定因子归一化、Euler乘积、平移积筛尾及二维证明边界。Ridout原文仅核对出版社摘要，未登记为全文核验；没有新增书目。

028：定义低重数根基L_k(N)=∏_{1≤v_p(N)<k}p，证明rad(N)^k整除|N|L_k(N)^(k−1)，由一元根基界得去掉固定S后仍有指数d−k/(k−1)−ε的下界；k=2恢复一次赋值结论，d=2且k≥3也有正指数，但不保证赋值恰为1。050：将大平方筛尾阈值推广为任意固定X^θ（θ>0）；固定J使Jθ>1，再固定块长L，通过J个平方事件与一元根基下界矛盾，按先X后L的极限顺序获得o(X)。补充任意固定k≥2的幂自由值密度，固定因子归一化B_k=∏p^max(v_p(B)−k+1,0)，局部因子1−ρ_f(p^(k+q_p))/p^(k+q_p)。k≥3时以最大幂因子估计将候选素数限制在O(X^β)，β=(1+η)/(k−1)<1，直接得筛尾O(X/Y^(k−1)+X^β/log X)，明确这不是密度主项的误差项；k≥deg f时初等值上界即可无条件完成密度论证。

084：以归一化行列式距离统一实位置及有限位置，允许不同最小多项式的目标、非整p进根、无穷远点。选择固定无重齐次型G包含所有目标，通过单项式差分证明|G(x,y)|≤d A_G M^d d_∞及|G(x,y)|_p≤d_p，乘积公式和二元型根基估计给出全部局部距离乘积的M^(−2−ε)下界。排除G的有限有理零点，不宣称对所有一般子空间定理情形有效，不作为ABC逆向证据。

实际JS整数回归：1≤n≤10000、2≤k≤8的70000组低重数根基整除关系；两种示例齐次型、[-30,30]内本原坐标及选定有理目标的11094项实位置交叉乘积估计与44376项p=2,3,5,7的局部赋值检查，均通过。新增对应Python回归入口，尚未执行完整远端脚本。有限测试不证明筛尾渐近或一般逼近命题，后者由正文推导给出。

远端回读确认主稿与便携内嵌正文、书目一致；100专题、112辅助编号、62书目键保持不变，186处专题、58处辅助引用目标存在，LaTeX环境配对通过。主稿226821个UTF-16代码单元、69859个Han脚本字符，非正文净字数。工作流48549127824状态completed/failure；完整PARI、全书XeLaTeX/Biber联编及独立专家审校仍未完成，不能标记出版定稿。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/9a77c69caf603bc99508687d2adede496fae125f)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/62d6d7db4acd73979ec2644fa6043d609acc1ece)、[回归审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/879cd480c9cb13b6e5c2b924353e564b3a9b8461)。


## 出版级综合验收第14批：非本原Hall间隔、双曲签名及阶乘小平移

复审020、029、045、030、031、055、080、088、089、091、092共11专题，修订020、031、045、055、080、088、089共7专题。实际查看[Darmon–Granville 1995原文](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf)第515页定理2及Fermat–Catalan猜想，区分固定签名无条件有限性与变签名的条件统一界。本轮未新增书目，不声称其他外引原文已完成终审。

031在固定正系数A,B、任意p,q≥2及非本原底数下令U=Ax^p,V=By^q,M=max(U,V),D=|U−V|>0,g=gcd(U,V)，由归一化根基R'≤rad(AB)xyD/g，得到D≥C_η g^η M^(1−1/p−1/q−η)/rad(AB)。补足020不要求底数互素的弱Hall下界，055新增统一高度界M≤(k rad(AB)/C_(1/12))^12。045排除无序签名(2,3,7)后，第二大双曲倒数和为23/24，仅(2,3,8)达到，可用θ=1/24及δ=1/46得Z≤K_(1/46)^48；不比较未知的不同误差常数数值。080从根基平方整除关系推出正、负Pell解的两坐标一次赋值素因子乘积均至少为常数乘x^(1−ε)，允许除去固定有限素数集合。088、089由阶乘平移的公因子抵消证明对固定0≤θ<1及1≤|k|≤(n!)^θ的全部正值n!+k，rad(n!+k)≫(n!)^(1−θ−ε)；θ<1/2时充分大n不存在该范围的完全幂或强力数，仍为ABC条件结论。

实际JS整数回归：36510组固定系数及幂值归一化（26270组g>1），166545组双曲签名（排除极端签名后166544组），87组正负Pell样本，426组阶乘平移样本，共203568项有限检查，无不一致。对应幂值归一化和签名的Python回归已登记，完整远端脚本尚未原样运行；有限测试不证明ABC及依赖它的渐近或有限性结论。

主稿与便携内嵌正文、书目远端回读一致；100专题、112辅助编号、62书目键不变，194处专题及58处辅助引用目标存在，LaTeX环境配对通过。主稿229539个UTF-16代码单元、70715个Han脚本字符，非正文净字数。工作流48549989014状态completed/failure；完整PARI、全书XeLaTeX/Biber联编及独立专家审校仍未完成，不标记出版定稿。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/1d7fa9ef57cb43683091d058f629d96076d4b1cc)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7f55042731d51833a2c6a1494d1bdbdf96c4476d)、[回归审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6166c8136f5d218c27716e353993e5dd2dd61c9d)。


## 出版级综合验收第15批：动态非分歧必要性与原始素因子权重极限

复审066–070五专题，实质修订066、067、068。重新读取[GNT 2013期刊先行版](https://people.math.rochester.edu/faculty/ttucker/Papers.dir/Prim.pdf)第12–13页定理1.2证明及注5.4、5.5的文本，确认动态非分歧必要性的表述；第13页PDF截图接口失败，未登记为视觉核验。未新增书目。066由首次到达层最终无临界点及r_(i+1)=d r_i证明稳定比例κ=r_i/d^i>0，并给出原始素因子总对数权重除以普通射影高度的下极限至少为κ。067补足动态非分歧必要性的有理数域独立证明：若简单逆像点有限，固定N大于其首次到达时间；A_N的一次不可约因子H也在更早A_j中恰出现一次。在排除固定有限坏素数后，v_p(P_n)=1必传递为较早的同一次赋值，递降至有限初始项，故整个轨道中出现一次赋值的素数集合有限。无须ABC；与原条件充分性合并，仍只在ABC假设下得到充要刻画。

若0不在后临界集中，所有迭代逆像非分歧；0非周期时r_i=d^i，最小周期为ℓ时i≥ℓ有r_i=d^i−d^(i−ℓ)。用定量权重下界先令轨道指标趋于无穷再令固定逆像层指标增长，得到一次原始素因子权重下极限分别为1及1−d^(−ℓ)。周期情形另由总分子根基权重T_n/h(P_n)→1及好素数回返包含关系W_n≤T_n−T_(n−ℓ)+O(1)证明匹配的上界。因此普通与一次原始素因子总对数权重的归一化极限相同，分别为1或1−d^(−ℓ)。明确该精确比例不适用于任意后临界目标、不代表素数个数比例、仍依赖ABC。068补足整数逃逸轨道在非后临界目标条件下rad(x_n)及s_1(x_n)的近满高度增长。069、070保留原证明及边界。

实际JS回归：对p=5,7,11,13,17,19,23,29,31的二次多项式有限域映射检查885628项周期回返包含关系、164230项首次到达关系；另对整数映射f(T)=T(T−1)^2、八个素数及99个初始值的前三步检查2376项一次赋值下降关系，全部通过。合计1052234项（含重复类型的有限组合检查，不能作为特征零分歧或ABC证明）。后者已登记Python回归入口，未原样执行完整远端脚本。

主稿与便携内嵌正文、书目回读一致；100专题、112辅助编号、62书目键不变，196处专题及60处辅助引用目标存在，LaTeX环境配对通过，重新执行88条方向见证检查通过。主稿233053个UTF-16代码单元、71782个Han脚本字符，非正文净字数。工作流48550850742状态completed/failure；完整PARI、全书XeLaTeX/Biber联编及独立专家审校仍未完成，不标记出版定稿。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/3b966f8fd5d71daccd0a6bce76750a4b195b9264)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/7502039ff9bdde71f32a3f1909c19c6447e10996)、[回归审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/87a80203715c830ca42cb91dcd47dc4767f2756e)。


## 出版级综合验收第16批：相对判别式误差与函数域单位方程

复审022–024、037、056–058共七专题，修订023、056、057、058。023由局部不同指数上界推出归一化相对判别式在有理素数p处贡献至多(1−1/q+floor(log_p q))log p（[L:K]≤q），将固定覆盖坏素数误差收紧q^(-1)∑_{p∈S}log p；不要求Galois扩张，不限制基域次数，不混同相对与绝对判别式。056利用单位方程u+v=1的共同极点和互斥三纤维结构，按度数m、三个有序支集大小及正整数重数组合计数，得到有限可分有序解数上界；亏格0、三点标记时为6且达到。057给出正特征非恒定单位方程的Frobenius归类：有限多个可分代表，各自的共同Frobenius幂族互不相交；不计常数解。058证明任意正特征本原多项式幂值在剥离最大共同p^s次幂后的次数上界M/p^s≤r−1；p不整除uvw时可对底数同时取根，恢复严格倒数和大于1的障碍。保留纯不可分反例，未将函数域定理写成整数ABC证明。对照Stacks Project 53.12（https://stacks.math.columbia.edu/tag/0C1B）及函数域单位方程文献摘要；没有新增书目或声称完成原始专著逐页核验。022、024的外引及有效常数算法边界仍保留。

实际JavaScript整数检查：p=2,3,5,7,11,13、1≤q≤64、1≤e≤q、1≤e0≤16的199680项不同指数上界数值包络（不是199680个实际数域）；s=3..6、m=1..4的16组有序支集及重数公式与直接枚举一致。两类共199696项检查。新增前一类Python回归入口，完整远端Python脚本未原样运行。有限计算不是对一般局部不同指数定理或函数域解数界的替代证明。

远端回读主稿与便携内嵌正文、书目一致；100专题、112辅助编号、62书目键保持不变，197处专题引用、61处辅助引用有效，LaTeX环境配对通过，88条登记双向见证重新检查通过。主稿235197个UTF-16代码单元、72630个Han脚本字符，非正文净字数。工作流48551561376状态completed/failure；完整PARI、全书XeLaTeX/Biber联编及独立专家审校仍未完成，不能标记出版定稿。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/01c36fde4d78b5c28eeb75a9072380062c368d66)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/4897283badef9106541544a5c273954ceb1c2900)、[回归审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e49f1f7bbeb0d5d40a1dd90b166bd540f6d71042)。


## 出版级综合验收第17批：显式Baker误差、Stewart–Yu原文及根基分层矩判据

复审071、095、099、100相关段落，实质修订071、095、100。实际查看[Stewart–Yu 2001正式论文](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf)第170–171页图像，定理1式(5)、定理2式(6)的指数、最大素因子约定、R*=max(R,16)与分母log₂R均核对一致；补录式(7)最大素因子下界及由定理2与Chebyshev界推出其量级的证明。正式论文的有效性不等于已计算出常数。实际查看[Chim–Shorey–Sinha MPIM 18-51研究稿](https://archive.mpim-bonn.mpg.de/id/eprint/3173/1/preprint_2018_51.pdf)第2–3页图像，核对猜想1.2式(1.3)、定理1.3及1.4，正式2019年PDF链接无法完整打开，未登记为正式版视觉核验。明确c<R^1.72、c<10R^1.62991及c<32R^1.6均以Baker显式猜想为前提。071补充不依赖素数定理的初等显式误差：L=log R、B=log L−log log L−1，当log L≥4时，log(L^k/k!)≤L(1+log B)/B，由阶乘积分界和单调性证明，Baker条件下由此导出递减误差；不声称优于原文精细界或证明Baker猜想。

100按根基预算而非粗略高度计数：ABC条件下B(Y)≪_ξ Y^(2/3+ξ)，用099的两两根基乘积最小值及加权整数和证明。根基级数∑R^(−t)在t>2/3时条件收敛，在0<t≤2/3时由R<c³及本原三元组计数无条件发散，故ABC假设下其收敛横坐标恰为2/3。比值矩∑(c/R^(1+ε))^m在ABC条件下mε>2/3即收敛，因此可把原等价判据的整数矩阶固定为floor(2/(3ε))+1；逆向仍由非负项有界性推出ABC。无条件发散门槛m(2+3ε)≤2与该充分门槛不同，不声称比值矩已具有最优阈值；亦不声称仅根基级数的收敛横坐标为2/3即可反推ABC。

实际JavaScript回归：c≤400的48677组本原三元组检查最小根基数对立方≤R²及R<c³；9个根基预算的有限截断数对计数上界；10000组正有理误差p/q的指定矩阶整数不等式；620组符合阶乘门槛的Baker因子浮点数值对照（非区间算术认证）。共59306项（含浮点对照）。新增Python整数回归入口，完整远端Python脚本尚未原样运行；有限计算不是无限级数收敛、猜想或外部定理的证明。

远端回读主稿与便携内嵌正文、书目一致；100专题、112辅助编号、62书目键保持不变，199处专题引用、63处辅助引用有效，LaTeX环境配对及88条登记双向见证检查通过。主稿238038个UTF-16代码单元、73357个Han脚本字符，非正文净字数。工作流48552512835状态completed/failure；完整PARI、全书XeLaTeX/Biber联编、其余原始文献终审及独立专家审校仍未完成，不能标记出版定稿。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/cfc40aa15655050ecf4eac78eda4d51c5e6dfbb7)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/86c70e82a3aa6626461554ad5165ce3da4a22be0)、[回归审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/e2fbbc7c4a4bf0014aa6b0a51ce9437447e5ece0)。


## 出版级综合验收第18批：Pasten次指数界的精确行列式常数

2026-12-10重新核对[arXiv:2612.02284](https://arxiv.org/abs/2612.02284)，仍显示2026-12-01提交的v1。实际查看[PDF](https://arxiv.org/pdf/2612.02284)第2–7页图像，复审引理2.1、3.1、4.1与第5节分箱、选素数和高度参数链。第4页原文为N_1而非N!，删去先前误读为排印问题的说法。第095专题新增第二族精确行数N1=binom(L+m,m)、L=ceil(D/2)−1及整除指数J=N1(D−mL/(m+1))，第一族行数N0=sum_{r=0}^m binom(D−1−qr+m,m)。证明Hadamard总误差可取5ND log 2，得到系数1−mL/((m+1)D)的精细高度下界，优于原粗系数1/2。另以已给Erdős–Turán常数C≥1推出异常乘子数的显式上界32C²(2C+1)(X+A)/(Nξ³)。未计算外部输入的实际常数，也未宣称整个次指数主定理完成独立专家认证或已获最终有效数值界。

实际JavaScript BigInt回归：m=2..20、q为2至31的11个素数，共209组组合计数及包络验证。另实际构造m=2、q=2,3、v=(0,1),(0,−1)、Q=4,6的8组矩阵，取z=1+Q^q、w=(1+Q,1+2Q)、校正因子均为1，采用模1000003消元选择满秩列子式，再用整数Bareiss法计算精确非零行列式，均满足Q^J整除；q=2时40行135列、J=28，q=3时87行273列、J=95。这些是有限实例，不替代一般性注入性或高度引理证明。已登记209组Python计数回归，未原样执行完整远端Python脚本。

主稿与便携内嵌正文、书目回读一致；100专题、112辅助编号、62书目键不变，199处专题引用及63处辅助引用有效，LaTeX环境配对与88条登记双向见证检查通过。主稿239431个UTF-16代码单元、73707个Han脚本字符（非正文净字数）。工作流48553420054状态completed/failure；audit和compile任务均无可见步骤，audit任务149176155077、compile任务149176155364均返回steps空列表，不能由此推断具体编译错误；完整PARI、全书XeLaTeX/Biber及独立专家终审未完成，仍不标记出版定稿。

提交：[正文](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/15ef491b6e6c9cf6db5e18bc030b12b494ec7e9f)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/268211e98a2ad8e3817a3c61274da18fb4ff9467)、[回归审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/119abfcf597787c501671b19658ba06515ec0a47)。


## 出版级综合验收第19批：根基预算无条件上界与混合高度矩

接续第18批而非重新编号。深化100：由已登记的Evertse–Schlickewei–Schmidt定理（ess2002，第808页定理1.1），固定根基r的标准三元组注入秩2ω(r)的正有理S-单位方程，解数≤exp(12^6(2ω(r)+1))。逐素数吸收固定指数因子，证明无条件Y^(2/3)≪B(Y)≪_ξ Y^(1+ξ)（Y≥6，上界亦对Y≥2成立）。根基级数Z(t)无条件在t>1收敛、0<t≤2/3发散；ABC条件下收敛横坐标为2/3，不宣称计数结论本身反推ABC。

新增混合高度矩F(s,t)=∑c^s/R^t（s≥0,t>0）：3t≤s+2时无条件发散；ABC条件下t>s+2/3时收敛。固定偏移族F(k,k+1)<∞（所有正整数k）与经典ABC等价，逆向用非负项有界并选择1/k≤ε；没有声称混合矩在s>0时的充分门槛最优。使用既有书目和本原三元组渐近式，未新增外部文献或宣称原始论文重新视觉核验。

实际JavaScript整数回归：c≤400的48677组标准三元组、17647种根基，检查既约比例注入及R<c³；57个根基预算下界及10000组正有理误差的整数偏移选择。共58734组/项有限检查（不同根基数为统计值，不另计）。同步Python回归入口，未执行完整Python/PARI审计。主稿与便携版正文、模板、书目和三项blob指纹回读一致；100专题、112辅助编号、62书目键保持不变，199处专题引用、65处辅助引用目标有效，LaTeX环境配对及引文键检查通过。主稿241454个UTF-16代码单元、74291个Han脚本字符（非正文净字数）。

数学代码提交对应工作流[48554267812](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/runs/48554267812)仍为completed/failure；本轮未实际通过全书XeLaTeX/Biber或完整Python/PARI，不继承历史PDF验收，不标记出版定稿。

提交：[主稿及精确范围](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/a8eee29a0b38c128e6e64bf04ebcd09a810cdfcb)、[便携源码](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/63bef18e1dfcc0210982008e617e049879560293)、[回归审计](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/6b0de073f33e2de7677b9b5027167b5e1a9e0d97)。
