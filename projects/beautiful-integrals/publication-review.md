# 《积分之美》出版级终审入口

## 基线

- 正文：1000 个连续编号，240 章，968 个 proof 环境，1000 处 Source 标注。
- 索引：1000 条登记，1225 条初步同源关系。关系条数不是重复专题数，不能直接相减。
- 本轮对正文编号执行逐项连续性检查；专项脚本实际执行 1001 项精确有理数断言。未对全书逐条证明进行终审。

## 第一轮优先任务

1. 逐项建立终审台账：公式与假设、收敛性、证明完整性、来源可追溯性、同源性、版面状态。明确通过、需修订、合并候选和未审。
2. 先复核 I516/I992/I996：CRPS 缺口与能量距离/负阶对偶的等价关系，判断应用型条目是否有独立教学价值；不得未经审查删编号。
3. 复核 I989/I993/I994/I995 的阈值指标与损失公式，区分同一表示的简单推论和具有独立结论的条目。
4. 修复 ElegantBook 与 XeLaTeX 的可复现构建，保留真实日志；CI 未通过时不得宣称 PDF 已验收。
5. 分批复核文献与公式引用，明确经典定理来源；内部关联与“本文推导”不是外部文献终审。
6. 全书编译后逐页检查长公式、中文断行、目录、页眉、超宽盒及字体嵌入；必要时拆分卷册，但不擅自改动正文编号。

## 验收门槛

独立性、数学、文献与版面分别记录；所有阻断性问题关闭后才能称出版验收通过。若独立专题不足1000，应优先合并重复、以真正独立内容替补，而非机械扩号。

## 第一轮实际终审记录

- 2026-12-13：复核 I516、I989、I992、I993、I994、I995、I996 共7条，另993条本轮未审；详见 [review-ledger.tsv](review-ledger.tsv)。该台账与1000个编号逐一对应，不表示外部文献、排版或全书独立性已经审核。
- I989 澄清复合桥核，I992 统一分布函数与能量距离记号；I996 原期望缺口与 I516 等价，作为背景保留，核心重写为有限样本 CRPS 的无偏 U 统计量、经验评分偏差与精确方差分解。未增加编号。有限样本结论的165项精确有理数穷举通过（中心化15、退化核15、无偏45、偏差45、方差45）；本地脚本 blob a56a74d996465329c5349f8a0fdfc4efc78272cc。仅测试有限离散分布与 n=2,3,4，连续情形由解析证明覆盖。
- 最新既有 CI 49097136193 的 build/audit 均失败，步骤为空，两个 job 日志下载均返回404 BlobNotFound。已确认仓库 templates/elegantbook/elegantbook.cls 存在（v4.7），本地 XeLaTeX 与 latexmk 可用，但本地独立环境 kpsewhich 未找到类文件；不得将本地未挂载仓库的类文件诊断误当远端缺失。未得到实际编译失败根因，未改模板或声称修复。

## 第二轮实际终审记录

- 定向复核 I01—I20、I997—I1000 共24条，累计31/1000条，修订 I10、I18、I997、I998、I999 共5条。数学复核不等于独立性、外部来源或版面验收。
- I998 从分区估计加强到 W1²≤osc(D)≤2ε；用 Fubini 直接覆盖原子与端点，偶数网格奇偶质量锐例给出振幅系数一与指数 1/2 最优。I997 补充差分归纳与独立符号噪声界锐性；I10、I18、I999 补齐条件与等号说明。
- 本地运行 audit-publication-round02.py，771项精确有理数断言通过：I01 169，I03/I13/I15/I20 各30，I998 185项分部积分、185项振幅界、20项锐例质量、20项锐例等号，I997 36项移位差分与36项噪声界。脚本 blob ac7a0ee5e024c999b47cefb6eb4e794d03b40df9。其余条目为解析复核，不宣称全面数值覆盖。
- 第1轮 CI 49097347301 最终失败；尚未完成全书构建或定位根因。本轮不更换 ElegantBook 模板，不宣称 PDF 已验收。

## 第三轮实际终审记录

- 逐条审阅 I21—I60 共40条：39条解析复核（7条修订），I46 核对 NIST DLMF 乘积定理，仍不宣称自足证明。累计解析复核70条，单独文献定理核对1条。未完成全书独立性、来源、版面终审。
- 修订 I22（Re(s)>0 控制收敛），I33（代换），I34、I41（整数参数），I50（一般阶数边界项），I54（负端点），I60（先证可积性和等号条件）。
- 实际执行 audit-publication-round03.js：BigInt 精确整数运算，997项断言：{"I40 Legendre":81,"I43 Laguerre":81,"I44 Hermite":81,"I45 convolution":729,"I58 Andreief":25}。通过。覆盖所列有限阶多项式积分、卷积系数及有限测度行列式；其余解析复核不等于数值覆盖。
- 外部来源定点核对：https://dlmf.nist.gov/18.17.E2 （I45），https://dlmf.nist.gov/18.17.E5 与 https://dlmf.nist.gov/18.17.E6 （I46），https://dlmf.nist.gov/5.13.E3 （I59）。I46 引用的原书未直接核读。
- CI 49097940218 的 build/audit 失败且步骤为空；本地 xelatex、latexmk、ctex.sty 可用，未挂载模板时 kpsewhich 找不到 elegantbook.cls。未定位 CI 根因，不宣称编译修复。

## 第四轮实际终审记录

- 审阅 I61—I100 共40条；36条解析复核、4条文献依赖定理单独登记。累计解析复核106条，文献依赖定理5条。修订12条，其中 I70 原直接换元核心重写为正积分余项及双侧误差证书；I88 与 I242 的依赖关系暂保留，I238 未完成逐条终审。I100 仅检索摘要交叉核对，未直接核读 do Carmo 原书。
- 补不等式等号/锐性（I62、I63、I67、I68、I79），明确变换与整数参数（I82、I87、I89、I90），完善几何正则性（I96、I100）。保持1000编号与240章。
- 实际执行 audit-publication-round04.js：1656项精确有理数断言通过，{"I62 covariance":198,"I62 monotone sign":198,"I67 weighted bound":60,"I67 sharpness":1,"I70 positive trapezoid remainder":100,"I87 simplex":384,"I88 Selberg gamma=1":80,"I89 Mehta gamma=1":10,"I95 rectangle moment":625}。I70 通过有限项 atanh 级数的严格有理数上下界核查局部余项，不是对无限级数误差界的独立认证；I88/I89 仅检验 gamma=1；I95 只检验矩形。一般情形由正文解析论证或已登记文献依赖承担。
- 定点来源：https://dlmf.nist.gov/4.36.E3、https://dlmf.nist.gov/10.22.E41、https://dlmf.nist.gov/5.14.E4、https://dlmf.nist.gov/5.14.E6、https://dlmf.nist.gov/5.14.E7；Gauss–Bonnet 检索摘要来源 Encyclopedia of Mathematics 及 Shifrin, Differential Geometry, Theorem 1.8，未直接核读全书。
- 第3轮 CI 已失败（49098348550），未完成全书编译，仍不宣称定位根因或出版验收。外部文献全面核验、版面和独立性终审未完成。

## 第五轮实际终审记录

- 审阅 I101—I140 共40条；36条解析复核、4条文献依赖定理单独登记。累计解析复核142条，文献依赖定理9条。修订15条，I122 新增完整 Beta 积分证明，I137 新增显式周期余项界，I112/I124 确认同源并列合并候选，I110 与 I11/I174 的重叠单独记录；不删编号，不把合并候选计作已认证独立专题。
- 实际执行 audit-publication-round05.js：4999项精确整数/有理数断言通过，{"I122 Saalschutz finite sum":675,"I122 reflected rising factorial":3375,"I124 Dixon alternating sum":343,"I126 q-binomial coefficient":198,"I126 Jackson polynomial integral":33,"I109 parallel body coefficient":375}。I109 仅验多项式系数，I122 仅验有限整数参数，I124 有限非负整数，I126 有限 q 与次数；一般结论依赖正文解析证明，未独立检验 I137 复参数界。
- 来源：NIST DLMF https://dlmf.nist.gov/16.4.E3、https://dlmf.nist.gov/16.4.E4、https://dlmf.nist.gov/25.11.E29 已核对公式；Fenchel 定理检索摘要与 Guo 2003 书目信息/摘要核对，未直接核读原文全文。I124 内部证明依赖 I260，尚未终审 I260。
- 第4轮 CI 查询结果：[{"id":49098872185,"status":"completed","conclusion":"failure"}]。本轮未定位全书编译根因、未声称完成 PDF、版面、文献或全书独立性终审。

## 第六轮实际终审记录

- 审阅 I141—I180 共40条，39条解析复核、1条文献依赖定理核验；累计解析复核181条，文献依赖定理10条。修订16条。I141补精确余项及显式上界，I144补移位有限均值与p进收敛速率，I161扩展单位双圆盘，I174列为合并候选。保持1000编号，不认定为1000个已认证独立专题。
- 实际执行 audit-publication-round06.js，2147项BigInt精确有理数断言通过：{"I144 Bernoulli difference":91,"I144 finite shifted mean":546,"I147 Bernoulli convolution":300,"I157 finite geometric identity":660,"I166 partial fraction":400,"I159 shuffle coefficient":150}。I144只验有限均值与差分公式，p进速率由正文证明；I159只验交错组合系数，I157与I166只验有限代数核，不替代无限级数收敛证明。
- 核对 NIST DLMF 4.22.1、4.22.3、25.12.6、25.12.9、25.12.11；I178 直接核对 Kwan (2026) 期刊PDF第2278页 Lemma 3.1 (3.1)，DOI 10.1017/S1474748026101844，未直接核读其引用的 Bailey 证明。
- 第5轮 CI 49099232167 已失败；本轮未定位全书编译根因，未宣称PDF、版面、文献全面或独立性终审完成。

## 第七轮实际终审记录

- 审阅 I181—I220 共40条，38条解析复核、2条文献定理核验；累计解析复核219条，文献依赖定理12条。修订16条。I198 原第二类 Beta 归一化直接换元作背景，新增矩阵均值、逆矩与发散条件；I201 直接形状参数平移列合并候选。I191 增加显式热迹误差，I217 补非零函数不取等号。保持1000编号，独立性终审未完成。
- 实际执行 audit-publication-round07.js：617项BigInt精确断言通过，{"I198 scalar direct moment":121,"I198 scalar inverse moment":121,"I194 Cholesky Jacobian":20,"I219 Fredholm principal minors":320,"I208 Gaussian pairings":35}。I198 数值测试仅为标量整数形状特例，一般矩阵与发散条件由解析证明；I194 验有限维整数 Jacobian，I219 验离散主子式，I208 验一维配对计数，不是一般性证明的替代。
- 实际核对 NIST DLMF https://dlmf.nist.gov/10.9.E8 与 https://dlmf.nist.gov/10.22.E56；文献求值仍单独登记。
- 第6轮 CI 49099690146 已失败。未定位全书编译根因，未更改模板，不宣称 PDF、版面或全书文献验收完成。

## 第八轮实际终审记录

- 审阅 I221—I260 共40条；39条解析复核（I235、I222等经典定理依赖仍须文献核查），I247 的推导条件复核并单列 Eisenstein Fourier 展开待核，不计为已核验外部文献。累计解析复核258条、此前文献依赖定理核验12条，新增条件复核1条；合计271条有定向审校记录。修订7条，标记 I231/I241/I244/I255 为合并候选，I242 为 I88 内部证明链、I237/I259/I260 同源联合审查；保留1000编号。
- I234、I249 补收敛必要性；I258 新增有限高度能量余项、最优常数与锐性证明；I221、I228、I239、I260 补参数或插值细节。
- 实际执行 audit-publication-round08.js，398项 BigInt 精确断言通过：{"I252 spanning tree":48,"I260 Laurent constant":150,"I239 first moment":100,"I239 second moment":100}。I239 只验 n=2、gamma=1 的整数参数，I252 限完整图小维带权枚举，I260 限2、3变量小指数；不代替一般解析证明。
- 第7轮提交 6db4303 对应 CI 49099992904 已失败。未取得成功全书编译、外部文献全量核验、全书独立性或版面验收；未改模板。

## 第九轮实际终审记录

- 审阅 I261—I300 共40条，33条解析复核、6条文献公式核对（I261、I262、I263、I265、I283、I288）、1条条件复核（I286，原书未直接核读）。累计解析复核291条、文献定理/公式定点核对18条、条件复核2条，合计311条定向审校；修订12条，保留1000个编号。I264、I266、I281、I300 列合并候选；其他同源关系按台账保留，不认定独立专题数。
- I269 补 Brownian bridge 平方泛函指数矩的精确存在阈值及谱截断对数误差界，I270 补最优方差界，I284/I285 补收敛必要性，I296 将余项明确为 O(lambda^-1)，其余补测度、参数、支路、连续性及换序依据。
- 实际执行 audit-publication-round09.js：2240项 BigInt 精确有理数断言通过：{"I287 Toeplitz determinant":384,"I270 Green energy":256,"I277 geometric inner product":1600}。I287 限有限 Toeplitz 行列式，I270 限多项式单项式对的 Green 双线性能量，I277 限有限几何和系数；不替代一般证明，也未独立数值检验新增 I269 的无穷乘积误差界。
- 定点核对 https://dlmf.nist.gov/17.8.E1、https://dlmf.nist.gov/17.8.E2、https://dlmf.nist.gov/18.28.E2、https://dlmf.nist.gov/18.28.E4、https://dlmf.nist.gov/18.25.E4、https://dlmf.nist.gov/18.25.E5、https://dlmf.nist.gov/10.43.E30、https://dlmf.nist.gov/10.43.E31 及 https://terrytao.wordpress.com/2013/02/08/the-harish-chandra-itzykson-zuber-integral-formula/ 开篇公式；I286 Meckes 定理3.1 检索摘要及 https://pmc.ncbi.nlm.nih.gov/articles/PMC6560678/ 公式3.2 交叉核对，未直接核读原书。
- 第八轮提交 ac90e88 的 CI 查询：[{"id":49100423232,"status":"completed","conclusion":"failure"}]。本轮未完成全书编译、版面、全书独立性或全面外部文献验收，未改模板。

## 第十轮实际终审记录

- 审阅 I301—I340 共40条，36条解析复核、3条文献公式定点核对（I315、I330、I337）、1条条件复核（I321 原文主定理未直接核读）。累计解析复核327条、文献定理/公式21条、条件复核3条，合计351条定向审校；修订13条，保留1000编号。I310、I313、I316 为合并候选；I327/I329 保留为受控替代，不认定原 C046/N054 已解决。
- I302 补谱缺口稳定性及不取等号，I303/I304 补等号，I306 补锐常数证明，I314 补望远镜首矩，I331 补零质量迹，I334 补二阶离散误差、严格低估与正系数公式，I338 补收敛必要性。
- 实际执行 audit-publication-round10.js：773项 BigInt 精确断言通过：{"I309 Picard-Fuchs coefficients":100,"I334 path determinant":252,"I334 positive coefficient expansion":252,"I302 Hermite orthogonality":169}。I309 检验有限级数系数，I302 有限阶 Hermite 正交，I334 有限整数对角参数的行列式和正系数展开；不替代解析证明，未独立数值检验 I334 的渐近余项。
- I315 核对 arXiv:1303.2259v2 第1页式(1)、第3页定理1式(6)；I337 核对 arXiv:0903.5084v1 第3页定理3.1(i)；I330 核对 https://dlmf.nist.gov/25.11.E13 与 https://dlmf.nist.gov/25.11.E18 。I321 仅检索书目与摘要、解析复核常数，不作原文核验。
- 第九轮 CI 49100947355 已失败，build 151038688936 与 audit 151038689147 步骤均为空，两项日志下载均为404 BlobNotFound。核读现有 workflow 与 build.sh，已有模板路径及预检、失败日志采集机制；无真实 TeX 错误日志，未定位根因，未擅改模板或构建参数。全书 PDF、版面、独立性及全面文献验收尚未完成。

## 第十一轮实际终审记录

- 审阅 I341—I380 共40条，34条解析复核、5条文献公式定点核对（I350、I355、I356、I370、I371）、1条条件复核（I344，Lieb 1983 主定理未直接核读）。累计解析复核361条、文献定点核对26条、条件复核4条，合计391条定向审校；修订10条，保留1000编号。I362/I372 为合并候选，其余同源关系登记于台账。
- I342/I348/I374/I377 补边界发散，I352 补唯一极小元，I365 补协方差严格正定性，I366 补总指数必要条件，I378/I380 补有限截断定量证书；I369 补参数范围。
- 实际执行 audit-publication-round11.js：810项 BigInt 精确断言通过：{"I361 Narayana coefficients":630,"I368 banana polynomial":100,"I380 finite Cauchy sum":80}。I361 仅验有限多项式系数，I368 限小维正整数边权，I380 限有限截断及整数指数的代数恒等式；不替代一般证明，不宣称已独立检验 I378 的所有误差项。
- 文献核对：Schwarz--Christoffel 定理10.9.1（https://complexanalysis.org/web/sec_schwarz-christoffel-transformation.html）；Miller--Schmid PDF第2页式(1.6)（https://sites.math.rutgers.edu/~sdmiller/voronoi/miller-schmid-expos.pdf）；Suzuki doi:10.1112/jlms.12785 式(5.15)；https://link.springer.com/article/10.1007/s00365-025-09705-8 式(4.1)、(4.2)。I344 仅核对 Annals 书目信息并解析复核极值比，不作原始证明核验。
- 第十轮 CI 查询：[{"id":49101255076,"status":"completed","conclusion":"failure"}]。本轮未完成全书编译、版面、全面文献或全书独立性验收，未改模板。

## 第十二轮实际终审记录

- 审阅 I381—I420 共40条，34条解析复核、5条文献公式定点核对（I382、I384、I401、I403、I407）、1条条件复核（I398 所引 Speicher 第4节原文未直接核读）。累计解析复核395条、文献定点核对31条、条件复核5条，合计431条定向审校；修订13条，保留1000编号。I385/I395/I413 列合并候选，未直接删改编号。
- I381 补 Gaussian 平滑有限截断证书，I386 补精确收敛域，I387 补非退化外部 Abel 值，I388 补显式均值速率，I391 补球面热迹 t/15 项及 O(t²) 余项，I392 补指数尾双侧界，I399 补锐点值界，I403/I404 补 Mellin 收敛必要性，I418 补迹的单调凸性，其他补参数和边界条件。
- 实际执行 audit-publication-round12.js：527项 BigInt 精确断言通过：{"I382 q-Dyson constant term":128,"I403 four squares":300,"I420 tau recurrence":99}。I382 限3变量、0至3的整数指数、q=1/2与1/3的有限 Laurent 常数项；I403 限1至300的格点表示数；I420 限2至100的有限乘积系数。未独立数值检验热迹渐近余项及一般积分求值；有限测试不代替一般证明。
- 来源：Zeilberger–Bressoud 期刊重刊摘要 https://www.sciencedirect.com/science/article/pii/S0012365X06001518；Spiridonov https://arxiv.org/pdf/0805.3135 第9页定理1式(3.1)直接核对；DLMF https://dlmf.nist.gov/20.2.E1、https://dlmf.nist.gov/20.4.E2、https://dlmf.nist.gov/27.13（第(iv)节）；Chafaï https://djalil.chafai.net/blog/2021/05/22/the-funk-hecke-formula/（概率归一化公式，Dai–Xu 原书未直接核读）。I398 仅核对 Speicher 加法性检索摘要，保留条件复核。
- 第十一轮 CI 查询：[{"id":49101572228,"status":"completed","conclusion":"failure"}]。未改模板、未取得全书 PDF、版面、实质去重及全面文献验收。

## 第十三轮实际终审记录

- 审阅 I421—I460 共40条，34条解析复核、6条文献公式定点核对（I432、I440、I445、I452、I453、I454）。累计解析复核429条、文献定点核对37条、此前条件复核5条，合计471条定向审校；修订9条，保留1000编号。I427/I429/I441/I450 列合并候选；经典定理依赖仍待全面核源。
- I422 将绝对收敛域扩大为 Re s>1，I426 补负参数精确正定阈值，I428/I429/I453/I455 补收敛必要性，I437 明确逆矩阵三对角条目，I449 补大带宽对数渐近，I456 补参数。
- 实际执行 audit-publication-round13.js：4299项 BigInt 精确断言通过：{"I432 Gaunt integral":729,"I436 massless Green determinant":100,"I460 projection variance":3306,"I446 local Euler coefficients":164}。I432 限0至8阶的 Legendre 多项式积分，I436 限无质量 Green 核与有限整数间距，I446 限指定奇素数的有限局部系数，I460 限2至20维的秩计数代数；不替代一般证明，I422、I449 的新增解析估计未独立数值抽检。
- 文献定点核对 NIST DLMF https://dlmf.nist.gov/34.3.E5、https://dlmf.nist.gov/34.3.E21、https://dlmf.nist.gov/16.12.E2、https://dlmf.nist.gov/27.13.E7、https://dlmf.nist.gov/16.4.E6、https://dlmf.nist.gov/16.4.E7；Burtscher–Heckman 2021 https://link.springer.com/article/10.1007/s12220-021-00707-z 引言及 Corollary 4.2。
- 第十二轮 CI 查询：[{"id":49101967301,"status":"completed","conclusion":"failure"}]。本轮未改模板，未取得全书 PDF、版面、实质去重及全面文献验收。

## 第十四轮实际终审记录

- 审阅 I461—I500 共40条，39条解析复核、1条文献公式定点核对（I463）。累计解析复核468条、文献定点核对38条、此前条件复核5条，合计511条定向审校；修订14条，保留1000编号。I462/I465/I470/I471 列合并候选。经典定理依赖仍待全面核源。
- I465 补高阶完全单调性，I467 扩大固定 Y 的精确收敛域，I468/I469 补对数行列式的独立指数和分布与累积量，I478 扩至半正定相关矩阵，I485/I486 补完全单调性及 Stirling 双侧界，I490 补 Gram 因子独立与必要性，I491 扩负参数及临界发散，I495 扩复参数，I498 补精确收敛域，I499 补最大带宽锐上界及充要等号条件。
- 实际执行 audit-publication-round14.js：1554项 BigInt 精确断言通过：{"I462 pentagonal coefficients":181,"I480 Jacobi orthogonality":1024,"I491 square lattice returns":25,"I482 Bernoulli B1 correlation":324}。I462 验有限 Euler 乘积系数0至180，I480 验0至7阶、整数参数0至3的 Jacobi 正交，I491 验0至24步有限格点返回计数，I482 验无相移 r=s=1、尺度1至18的分片精确积分；不代替一般证明，新增概率分布及无穷积分误差未独立数值抽检。
- 定点核对 NIST DLMF https://dlmf.nist.gov/17.8.E1、https://dlmf.nist.gov/17.8.E3（五重乘积）；https://dlmf.nist.gov/5.9.E10（Binet 第二积分）。I462/I486 自有推导仍计入解析复核，Jacobi 表18.3.1 为原文已有参照。
- 第十三轮 CI 查询：[{"id":49102229897,"status":"completed","conclusion":"failure"}]。本轮未改模板，未完成全书 PDF 编译、实质去重、全面文献核验或版面验收。

## 第十五轮实际终审记录

- 审阅 I501—I540 共40条，40条解析复核；累计解析复核508条、此前文献定点核对38条、条件复核5条，合计551条定向审校；修订19条，保留1000编号。I503/I513/I517/I535 列合并候选。外部经典定理依赖仍待全面核源。
- I502 扩复参数，I503 补密度正则性，I505 补锐界，I506 扩半正定序，I509 补 Dickman 分布固定点，I510/I511 补锐点值及单位圆边界收敛，I514 补指定单项式无限族逼近判据，I520 补奇阶 Bures 积分，I521 补 Mellin 全收敛半平面及 s=2 特值，I524 去掉密度比的有界限制，I525—I527 扩阶数至 nu>-1，I536/I537 补锐 L1 范数与共轭 Lp 对偶，I539/I540 补实阶矩及必要条件。
- 实际执行 audit-publication-round15.js：1315项 BigInt 精确断言通过：{"I502 divided difference coefficients":1040,"I513 Hilbert determinant":7,"I519 Schur Pfaffian":168,"I516 discrete energy distance":100}。I502 限有限节点及多项式差商系数，I513 限1至7阶 Hilbert 矩阵，I519 限1至7个整数节点（含奇阶增广），I516 限有限离散分布。有限测试不代替一般证明，未独立数值验证新增 Bessel、Brownian 或 Bures 连续积分。
- 文献参照：NIST DLMF https://dlmf.nist.gov/10.22（Bessel 积分）；Dickman 分布相关期刊 https://link.springer.com/article/10.1007/s13540-024-00289-x 与 Lagarias Euler 常数综述检索摘要；de Bruijn 相关期刊 https://doi.org/10.1093/imrn/rnv251。正文已有推导，本轮不另记为文献公式定点核验，不声称直接核验全部外部定理。
- 第十四轮 CI 查询：[{"id":49102541034,"status":"completed","conclusion":"failure"}]。本轮未改模板，未取得全书 PDF 编译、实质去重、全面文献核验或版面验收。

## 第十六轮实际终审记录

- 审阅 I541—I580 共40条，40条解析复核（I560 同时核对所用 Gauss 乘法公式，未重复计数）；累计解析复核548条、此前文献定点核对38条、条件复核5条，合计591条定向审校；修订15条，保留1000编号。I549/I554/I557/I580 列合并候选。经典定理依赖仍待全面核源。
- I547 补 Fisher 信息锐界及等号，I548 补复参数和 Möbius 截断误差，I551/I552 补完整谱、谱隙与迹渐近，I554 扩至实 L2 零均值空间，I557/I558/I560/I561/I563 扩阶矩或指数矩，I569 补等号充要条件，I576/I578 补退出时间的指数矩与实阶矩精确阈值，I579/I580 明确最小 Gamma 变量负阶矩与原尾积分的不同收敛域。
- 实际执行 audit-publication-round16.js：1938项 BigInt 精确断言通过：{"I572 Dedekind reciprocity":555,"I573 Hermite triple moments":729,"I575 Laguerre overlap":324,"I560 Fuss-Catalan moment ratio":330}。I572 限1至30的互素整数对，I573 限0至8阶 Hermite 三重积，I575 限0至8阶及指定正整数尺度，I560 限2至12的整数 m、0至29的相邻矩比。有限测试不代替一般证明；未独立数值验证新增 Brownian 或连续概率积分。
- I560 定点核对 NIST DLMF https://dlmf.nist.gov/5.5.E6 的 Gauss 乘法公式；本条保留解析推导计数。未把其余已有定理引用视作重新核验。
- 第十五轮 CI 49102986335 已失败。build 151045120714、audit 151045121266 步骤均为空；两项日志下载均返回404 BlobNotFound。缺少实际 TeX 错误记录，未定位编译根因。未改模板、未取得全书 PDF、实质去重、全面文献或版面验收。

## 第十七轮实际终审记录

- 审阅 I581—I620 共40条，40条解析复核；累计解析复核588条、此前文献定点核对38条、条件复核5条，合计631条定向审校；修订17条，保留1000编号。I600/I605/I615/I617 列合并候选，未删除。经典定理依赖仍待全面核源。
- I581 补差商锐界，I585 扩阶数至 nu>-1，I588/I591/I594/I610 扩复参数，I590 补严格完全单调与各阶长时间渐近，I593 补二阶 Jackson 逼近，I597 补能量缺口，I600 补锐误差常数，I602 补空集概率界，I607 补左区间符号及首个未精确矩，I611/I616 补精确收敛范围，I618—I620 扩非有界 Poisson 积分条件。
- 实际执行 audit-publication-round17.js：1635项 BigInt 精确断言通过：{"I581 monomial simplex difference":936,"I592 Fejer mass":120,"I593 Jackson chord moment":120,"I598 orthogonal quotient":210,"I599 monic error norm":60,"I619 Poisson partition coefficients":189}。I581 限有限节点单项式，I592/I593 限 N=1至120 的整数谱卷积，I598/I599 限有限离散测度的正交余式及首个误差矩（未直接求全部节点），I619 限同函数计数分拆系数。有限测试不代替一般证明，未独立数值核验新增连续核渐近。
- 文献交叉参照 NIST DLMF https://dlmf.nist.gov/3.5.v 式(3.5.18)–(3.5.20_1)；Mainardi 2014 https://www.aimsciences.org/article/doi/10.3934/dcdsb.2014.19.2267 期刊摘要。均按正文解析推导计数，不声称对 Mainardi 全文重新核验。
- 第十六轮 CI 49103408468 已完成且失败。读取主分支时发现高数及几何项目并行更新，基于最新提交保留其他项目文件。未改模板，尚未取得全书 PDF、实质去重、全面文献或版面验收。

## 第十八轮实际终审记录

- 审阅 I621—I660 共40条，40条解析复核（I660 同时参照期刊摘要，不重复计数）；累计解析复核628条、此前文献定点核对38条、条件复核5条，合计671条定向审校；修订14条，保留1000编号。I621/I631/I641/I657 列合并候选，未删除。
- I621/I622 扩指数及复阶矩参数，I626 补半正定秩阈值，I629/I630 补迹凹性与相对熵定量界，I634/I635 补严格正定及相邻区间，I643 补所有正指数矩，I647 补混合矩收敛，I648 补有限迹误差，I651 补临界半正权行列式及对数修正，I653 补 L2 边界速率与极限，I659/I660 补误差导数下界及互信息严格凹性。
- 实际执行 audit-publication-round18.js：1015项 BigInt 精确断言通过：{"I638 Eulerian spline nodes":91,"I640 partition of unity":96,"I640 first moment":96,"I640 second moment":96,"I648 closed walk trace":216,"I651 tridiagonal determinant":360,"I651 critical determinant":60}。I638 限阶数2至14的整数节点；I640 限阶数3至10、12点有理网格的前三个矩；I648 限指定整数带宽2、矩阵阶数1至9、幂次1至6；I651 限指定整数三对角权、矩阵阶数1至10（含临界值）。有限测试不代替一般证明；新增连续积分未全部独立数值验证。
- I660 文献参照 Guo–Shamai–Verdú, IEEE Trans. Inf. Theory 51(4), 1261–1282 (2005), https://doi.org/10.1109/TIT.2005.844072，期刊摘要核对 I-MMSE 结论，不声称重审全文。
- 第十七轮 CI 49103760919 失败，audit 151047563554、build 151047563662 的 steps 均为空；两项 check-run 注释接口均拒绝访问（400）。未定位编译根因。基于最新主分支保留几何项目并行更新；未改模板，尚未取得全书 PDF、实质去重、全面文献或版面验收。

## 第十九轮实际终审记录

- 审阅 I661—I700 共40条，40条解析复核；累计解析复核668条、此前文献定点核对38条、条件复核5条，合计711条定向审校；修订16条，保留1000编号。I661/I669/I700 列合并候选，未删除。本轮未新增外部文献定点核验。
- I661 补熵积分指数尾界，I662 补熵功率严格凹性，I663/I665/I673 补精确参数边界，I674/I676 补独立级数尾界和尺度余项方差，I680—I682 补谱隙、等号、逆能量锐界，I686/I687 补最大相关等号及半群生成元，I689/I691 补多方向微分及 Hessian 方差比较，I697 补首个遗漏矩，I700 补最小能量及极限核。
- 实际执行 audit-publication-round19.js：2883项 BigInt 精确断言通过：{"I695 Catalan spectral moment":243,"I697 truncated spectral moment":1176,"I698 point mass Hankel ratio":168,"I678 beta monomial energy":1296}。I695 限整数 h=-4至4、0至26阶矩；I697 限 h=-3至3、1至12阶截断；I698 限有限整数支撑、1至6阶矩矩阵、整数原子及质量；I678 限整数形状1至4、0至8阶单项式。有限测试不代替一般证明，新增连续积分未全部独立数值验证。
- 第十八轮 CI 49104082776 已失败，未定位编译根因。未改模板，尚未取得全书 PDF、实质去重、全面文献或版面验收。

## 第二十轮实际终审记录

- 定向解析复核 I701—I740 共40条，累计751条（解析708、此前文献定点核对38、条件复核5）；修订9条，保留1000编号。I701/I703/I708/I709/I736列合并候选，不删除。既有经典定理依赖未重新独立核源。
- I702/I704补严格主子式与秩判据；I706/I710补固定次数下惩罚极限的定量核误差；I716/I717补统一截断速率；I730补完整实谱域及倒数严格凹性；I731补有限 Taylor 余项；I740补固定总迹负协方差。
- 实际执行 audit-publication-round20.js 同源函数：2382 项 BigInt 精确有限断言通过：{"I711 finite difference expansion":945,"I740 fixed trace sign":192,"I740 covariance numerator":192,"I731 finite geometric identity":1053}。检查有限差分单项式展开（节点-3至3、次数0至8、整数步长1至3）、协方差代数与正性（N=1至12、S=1至16）、有限几何恒等式（非负整数分子0至8、分母1至9、阶0至12）；不代替解析证明，不称连续积分数值验收。
- 未取得完整 PDF 或编译错误根因；模板不变，外部文献、实质去重及视觉终审仍待完成。基线 e612accf1179a226fabbb890f6517b469acdce1a。

## 第二十一轮实际终审记录

- 定向解析复核 I741—I780 共40条，累计791条（解析748、此前文献定点核对38、条件复核5）；修订15条，保留1000编号。I742/I743/I764/I776列合并候选，不删除。依赖的经典定理及文献未重新独立核源。
- I741/I743/I744补 Jensen 下界、严格对数凸性及任意增量相对误差；I747补四阶势核系数；I752补指数底数锐性；I755补 Newton 尾界；I762补完全单调矩差分；I765/I767补亚纯延拓与完整局部展开；I770补谱尾界；I774/I775补均方和特征函数截断误差；I779/I780补小球显式余项与指数矩锐阈值；I754修正指标叙述。
- 实际执行 audit-publication-round21.js 同源函数：3944 项 BigInt/整数精确有限断言通过：{"I751 J rational denominator":1496,"I751 K rational denominator":1496,"I751 total denominator":16,"I751 diagonal coefficients":16,"I770 alternating permutation count":10,"I741 finite remainder":810,"I779 spectral gap":100}。I751 限0至15阶整数系数及有理公分母，I770 限0至9元交错排列穷举与秩动态规划，I741 限整数尺度1至9、参数0至9、阶0至8，I779 限1至100谱间距。有限测试不代替一般证明，不称连续核数值验收。
- 第二十轮 CI 49104968920 的 audit/build 均失败，日志下载均404 BlobNotFound；缺少实际编译错误。模板不变，完整 PDF、实质去重、全面文献及视觉终审仍未验收。基线 7be528ad27ece4f6cb93907de0f24d3364f92562。

## 第二十二轮实际终审记录

- 定向解析复核 I781—I820 共40条，累计831条（解析788、此前文献定点核对38、条件复核5）；修订15条，保留1000编号。4条列合并候选，2条标同源联合审查；不删除。经典定理和外部来源未重新独立核源。
- I781补反平方指数矩阈值及临界发散系数；I783/I784补随机谱及 Fourier 截断；I785/I787扩复参数；I791/I795补严格凹性与相对迹积分；I797/I800/I802补有限尺寸误差；I804补相位严格凹性；I808/I812补锐渐近；I814补严格行列式下界及等号条件；I818补显式逆及行列式。
- 实际执行 audit-publication-round22.js 同源函数：11827 项 BigInt 精确有限断言通过：{"I798 zero mean":62,"I799 polynomial sums":62,"I798 discrete Poisson":2077,"I799 squared trace":62,"I818 inverse multiplication":5964,"I814 Jordan Gram factor":3600}。I798/I799 限周期长度3至64的差分、幂和及平方迹；I818 限有理 q=u/v（2≤v≤7，1≤u<v）、K=1至8的逆矩阵乘法；I814 限整数尺度1至30、偶指数2至8的 Jordan 分层。有限断言不代替一般证明；连续积分与新增渐近未逐项独立数值验证。
- 第二十一轮 CI 49105293584 已失败；未定位编译错误。模板不变，尚未取得完整 PDF、全面文献核验、实质去重和视觉终审。基线 5e41d33baee1867f50080c48afd365bae7498634。

## 第二十三轮实际终审记录

- 定向解析复核 I821—I860 共40条，累计871条（解析828、此前文献定点核对38、条件复核5）；修订16条，保留1000编号。4条列合并候选，2条标同源联合审查；不删除。经典定理和外部来源未重新独立核源。
- I821补精确 Mellin 域及留数；I823补二阶对数矩；I825补乘法公式；I830/I832补凹性及临界常数；I838/I839补非共振扩域与完整归一化极部；I843/I844补定量余项及稳定性；I845/I849补低阶密度系数；I852补固定算术均值极大值；I853/I854补精确有限部余量；I858/I860补对数比显式分布及截断误差。
- 实际执行 audit-publication-round23.js 同源函数：26437 项 BigInt 精确有限断言通过：{"I821 finite cancellation":2080,"I849 first density coefficient":120,"I849 second density coefficient":120,"I839 diagonal polynomial":19845,"I838 finite common-point multiplicity":4272}。I821 限有限差分阶1至10、节点及步长整数；I849 限维数1至6、整数尺度等差网格的前两阶有理系数；I839 限指定整数权重及对数形式变量的二次多项式；I838 限尺度1至12、最小公倍数网格的共同点计数。有限断言不代替一般证明；连续积分与新增渐近未逐项独立数值验证。
- 第二十二轮 CI 49105667605 已失败；未定位编译错误。模板不变，完整 PDF、全面文献核验、实质去重和视觉终审仍未验收。基线 186e8ebdb319af537cb3b885ec13e99f88a1ef2e。

## 第二十四轮实际终审记录

- 定向解析复核 I861—I900 共40条，累计911条（解析868、此前文献定点核对38、条件复核5）；修订16条，保留1000编号。4条列合并候选，2条标同源联合审查；不删除。经典定理和外部来源未重新独立核源。
- I861/I862/I864补 Lévy 矩域、余项及退出时间指数矩；I866/I868补秩、尾率；I869/I871补偶矩及有限部；I875/I876补临界截断周期及非恒定性；I879/I880补对数常数及端点余项；I883/I885/I888补小球定量误差及局部亚纯延拓；I898/I900补 Sobolev 正则化有限部及临界参数常数。
- 实际执行 audit-publication-round24.js 同源函数：640 项 BigInt 精确有限断言通过：{"I869 variance":72,"I869 fourth moment":72,"I869 cumulant check":72,"I866 covariance row sum":170,"I897 equal lengths":10,"I897 positive mean":30,"I897 nonresonant lengths":10,"I889 constrained determinant":204}。I869 限分母3至18的正有理收缩率小于1/2；I866 限单纯形维数2至18的协方差行和；I897 限步数1至10的等长、二进制及连续整数步长的有限符号频率分组；I889 限步数3至6、指定整数权和符号的约束二次型行列式。有限断言不代替一般证明；连续积分与新增渐近未逐项独立数值验证。
- 第二十三轮 CI 49106232216 已失败；未定位编译错误。模板不变，完整 PDF、全面文献核验、实质去重和视觉终审仍未验收。基线 eaa9a503c3ff557ebd2af7978eacb6ea06d9287f。

- 并行提交保护：首次提交 ffc05ff919f1be516a210176aa123d2384e9bf09 因主分支推进未写入；比较基线至 e41703b2ce1b7bcb28963024a504a6ad08218a32 的变更文件，确认本轮七个文件均无冲突，再原子提交，保留几何项目更新。

## 第二十五轮实际终审记录

- 定向解析复核 I901—I940 共40条，累计951条（解析908、此前文献定点核对38、条件复核5；本轮其中4条另定点核对 DLMF，不重复计数）；修订15条，保留1000编号。4条合并候选，2条同源联合审查，不删除。其他经典定理与来源未重新独立核源。
- I901/I903 补热 Mellin 端点极点与 Richardson 全频率界；I904/I906/I908 补定量余项及有限部；I909/I910 补光滑截断分数阶误差；I918/I921 补权重稳定性与级数余项；I924 核对 DLMF 10.17(iii) 正实轴零阶偶奇截断下限（https://dlmf.nist.gov/10.17，2026-12-13）；I927/I929 补锐扰动与低频留数；I933 补核心对数 Lipschitz；I938/I940 补任意阶 Abel 余项与精确临界对数首项。
- 实际执行 audit-publication-round25.js 同源函数：3810 项 BigInt 精确有限断言通过：{"I905 finite difference":440,"I903 interpolation moment":2600,"I929 second low-frequency coefficient":210,"I929 first low-frequency coefficient":210,"I934 tail Taylor coefficient":325,"I934 harmonic coefficient":25}。I905 限阶数1至20的有限差分；I903 限1至10个等差整数节点、首节点1至10、步长1至4；I929 限5至10步、整数等差步长的前两阶系数；I934 限1至25阶的 Taylor/调和系数。有限断言不代替一般证明，连续积分及新增渐近未逐项独立数值验证。
- 第二十四轮 CI 49106739210 的 build（151057000428）及 audit（151057000833）均失败，日志读取均404 BlobNotFound，未定位根因。模板不变，完整 PDF、全面文献、实质去重及视觉终审仍未验收。基线 e3905f22fb7c835659c838639e8c71e321017b34。
