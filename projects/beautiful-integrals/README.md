# 积分之美

署名：三千弱水杂谈。

以积分连接数学分支，目标选编1000个独立专题，不强制每篇数量相等。

## 当前进度

- 最新正文：486个连续编号专题（I01—I486），104章、454处证明环境；本批 I480—I486 为 Jacobi 正交范数及 Cauchy 变换、带相移周期 Bernoulli 积分、对数正弦相关、Raabe 平均及两种 Binet 余项。已同步去重索引486条、235条初步关联，I486 与 I485 是同一余项的等价表示，不重复计为独立母式。
- 本批会话内执行 588 组数值抽查，最大尺度归一化误差 2.557e-12；Jacobi 检查限非负整数参数，Bernoulli 检查按跳跃点分割，I483 使用 Abel 正则化的有限参数检验而非直接验证奇点积分，Raabe/Binet 与 Lanczos 数值对照。可复跑函数追加至既有 audit-hua-robin.mjs。未确认全书 CI 和 PDF 编译成功。

### I479 时的历史进度记录

- 最新正文：479个连续编号专题（I01—I479），101章、447处证明环境；上一批 I466—I473 与本批 I474—I479 已同步索引。新增内容包括二维正态阈值积分、绝对矩与三维象限积分，以及带域 Poisson 核的 Fourier 表示。编号不等同独立母式数。
- 最新索引：479条专题、225条初步关联；补齐此前正文与索引不一致的问题。会话内新旧批次补测 158 组，最大尺度归一化误差 3.914e-11；新增抽检函数加入既有 CI 脚本 audit-hua-robin.mjs。抽检范围为 I471—I474、I476—I477、I479 的有限数值样例，不替代一般证明。I475、I478 按符号展开审查，未作独立数值验证。尚未确认全书 CI、XeLaTeX 和 PDF 成功。

### I465 时的历史进度记录

- 原始候选编号：500（组合C、数论N、代数A、分析F、几何G，各100）。
- 原始500条候选均已登记处理意见（五类各100）。此前已隔离 C046、N054 两条定义不足、未核实的原式；I327–I329 是替代积分，不代表原等式已证。
- 正文：465个编号专题（I01—I465），本批新增13个、433处证明环境。新增专题均附证明或基于明确注明定理的推导；Watson、Whipple 和五重乘积采用文献定理，I462 为三重乘积的特例，不直接计作独立母公式。历史I279标题与实际内容统一；N013审校台账修正绝对收敛范围，I136正文原条件正确。
- 本批范围：Watson与Whipple的Beta权超几何积分、复矩阵球与第二类Hua积分、随机复子空间图坐标密度、Grassmann Kähler体积、Haar四阶矩及投影交叠方差、射影空间乘积Chern交数、Euler五边形与Jacobi五重乘积Fourier谱、指数协方差Robin逆核与Fredholm对数微分。
- 已通过结构检查：500个候选编号唯一、465个正文编号连续、465处来源标注、LaTeX环境配对。本批1763项抽检（1355项精确代数、408项浮点等式），最大浮点尺度归一化误差2.360e-13，阈值1e-9；历次共11191项检查（含7313项精确代数检查，含复查而非独立公式计数）。Watson与Whipple抽检比较单位参数级数与Gamma比；Hua精确检查为转置对称性，直接径向积分限单行特例；Haar检查为精确配对计数，非随机抽样；五重乘积采用有限截断圆周数值投影；Grassmann一般体积和Chern交数未独立数值复算。有限样例不替代一般证明。
- 源码静态审校：本批复核花括号、行内及显示数学定界符、环境配对及单行来源标签特殊字符，均通过；此为适用于现有文稿的词法子集检查，不是TeX解析或编译。
- 同源索引：dedup-index.json 登记465个编号及211条初步关联（涉及256个编号），本批新增19条。正文编号、标题、关联端点及无重复关系检查通过。关系不自动代表删除。
- 尚未完成：C046、N054 原式出处与定义核验（已隔离）、全文独立性终审、完整文献核查、XeLaTeX 成功编译、千条选编。第二十四批最终提交 47d2320 对应运行 48945860549 返回 failure；任务步骤为空；日志接口均返回404；构建产物列表为空。本地有 XeLaTeX，但当前容器无法连接 GitHub 获取完整仓库与 ElegantBook 模板，尚未取得成功编译证明。本批审校已接入CI，会话内抽检不等于CI或PDF编译通过。

## 文件

- main.tex：中文 ElegantBook 正文及封面。
- audit-ledger.json：候选编号与审校记录，初审不等于终审。
- build.sh：使用仓库既有 ElegantBook 模板编译，执行 bash build.sh；需 XeLaTeX、latexmk、中文字体与 pdfinfo。
- audit-mzv.mjs：可通过 Node.js 运行的第七批结构与数学抽检脚本。
- audit-elliptic-heat.mjs：第八批椭圆积分及热核数值检查，可通过 Node.js 独立复跑，已加入 CI。
- audit-matrix-probability.mjs：第九批矩阵概率精确整数与数值积分检查，可通过 Node.js 独立复跑，已加入 CI。
- audit-operators-radon.mjs：第十批积分算子、谱行列式、Radon 与格点Theta数值检查，可通过 Node.js 独立复跑，已加入 CI。
- audit-selberg-feynman.mjs：第十一批 Selberg/Aomoto 精确有理数检查、交错积分、Feynman、生成树、分数能量与特殊函数补测；已加入 CI。
- audit-q-bridge.mjs：第十二批 Dyson 常数项、Askey–Wilson、Ramanujan 双侧和、随机桥和圆周谱数值检查；已加入 CI。
- audit-hankel-haar.mjs：第十三批 Toeplitz 精确行列式、Weber/Bickley、二阶 HCIZ、Mahler 与 Watson 检查；已加入 CI。
- audit-mehler-periods.mjs：第十四批 Mehler、Hermite、周期方程、特征Theta、Appell、Jackson整数矩及椭圆三次矩检查；已加入 CI。
- audit-hahn-sobolev.mjs：第十五批连续 Hahn 精确有理数正交求和、Gamma Fourier、Talenti 泡、q-Zeta Lambert 展开、eta 商及 eta 反演检查；已加入 CI。
- audit-spectral-roots.mjs：第十六批谱行列式、根系、超椭圆周期及Riesz位势复跑检查；已加入 CI。
- audit-schur-conformal.mjs：第十七批 Schur 精确矩、椭圆矩形边长、Blaschke 面积、Gaussian Poisson 检查及索引一致性检查；已接入 CI。
- audit-free-multiloop.mjs：第十八批 Narayana 精确系数、谱测度积分、对数势、Cauchy 卷积及香蕉图精确行列式检查；已接入 CI。
- audit-jack-bessel-means.mjs：第十九批 Jack 与 Selberg 矩、Bessel 积分、加权 Dirichlet 均值及历史半圆势加密复查；已接入 CI。
- audit-elliptic-curvature.mjs：第二十批 q 常数项、Bessel 矩、曲率、谱测度、圆盘势及球面热迹渐近检查；已接入 CI。
- audit-eta-sphere.mjs：第二十一批eta Mellin、四平方系数、Bessel三次矩、球谐谱、Newton势及球面管体积检查；已接入 CI。
- audit-airy-modular-green.mjs：第二十二批 Airy、tau系数、格点Zeta、eta对数与Green能量检查，含源码静态检查及去重索引一致性检查；已接入 CI。
- audit-whittaker-schur-tube.mjs：第二十三批 Gaunt 精确系数、Mehler–Dirichlet、Tricomi特例、Appell F2、Haar相关及多点Green能量检查；已接入 CI。
- audit-clausen-kronecker-fredholm.mjs：第二十四批超几何精确系数、格点平方系数、Beta与Gamma积分、eta模不变性、Fredholm矩阵外推、正弦核方差及四维球壳检查；已接入 CI。
- audit-hua-robin.mjs：第二十五批超几何求和、Hua常数与径向积分、Haar配对计数、q乘积及Robin谱微分的可复跑审校；已接入 CI。
- dedup-index.json：465个专题的初步同源关系索引，211条关系，尚未终审。
- 仓库 .github/workflows/beautiful-integrals.yml：构建及中文文本检测、上传 PDF 和诊断日志。

## 去重与终审说明

I70 是 I39 的直接换元形式，保留历史编号但不重复计数。I174 与 I110 的椭圆特值、I175 与 I171 的 AGM 递推、I191 与 I78 的 Theta 对偶均在正文标注同源关联；保留有独立解释价值的专题编号，最终统计不重复计算相同恒等式。后续继续筛查 I09/I61、I11/I110、I22/I167、I56/I69 等同源族，区别实质推广与简单变形；I198 与 I197 的两个矩阵 Beta 坐标版本归并；I201、I202、I211 等母公式的概率或 Gram 应用保留交叉说明，最终核查实质独立性。I218 是 I216 的加权推广，I231 是 I229 的热谱尺度形式，不另计作独立母公式；I236/I237 的 Gamma 乘积推广关系须合并审查。I241 是 I240 的根系坐标形式，I242 是 I88 的内部证明链，I244、I255 分别是 I243、I254 的推论；I259 与 I250 的卷积关系联合核验，不重复计数。I260 与 I90 的整数等指数情形同源，但保留非等指数推广；I264/I263、I266/I265 为移参矩与母公式关系，I271 的零初值情形与 I222 同源，I274 与 I168 的边界极限及 I277 与 I02 的有限几何和联合审查。I281 为 I280 的等距反演推论；I289 是 I288 的二阶自证；I290 为 I273 的多项式边界推论，I291/I292 则保留不同二元多项式的具体 Mahler 求值，I294 是 I293 的 Dirichlet 级数应用。I300 为 I299 的迹及 I134 的谱解释，I310 与 I173 同源，I313 与 I05/I139 同源，I314 包含 I129 的整数首矩；I307/I308 联合审查多变量超几何积分家族。I316 是 I59 的升阶矩，I321 依赖文献定理及 I320 的极值常数，I322 的面积特例与 I111 同源，I325 与 I324 的顶次幂有关，I326 为 I100 的次数解释，I327/I328 是定义明确的替代与推论；终审时核查独立性。本批新增 I330–I344 的同源关系及以前的重点关系已汇入 dedup-index.json；此文件只是初步索引，不将未登记关系的专题视为独立性已验证。未完成全书去重前不宣称独立公式数量。新增多重 Zeta 采用降序指标，避免与升序文献记号混淆。

## 审校规则

1. 保留原始编号；纠错、合并、淘汰记录原因，不重复计数。
2. 完整给出定义域、参数、积分方向、收敛条件；交换求和、积分与极限须有依据。
3. 每个正式专题需要证明或权威文献的精确引用；数值反例仅用于排错。
4. 参考文献逐项核对公式号、定理号或页码；候选文本不作为权威来源。
5. 独立复核、全文无错误编译后方可标记终审。
6. 正文与待审台账分离，不为凑数收录基础变形。

## 规划方向

组合、数论、代数、分析、几何、概率、特殊函数、数学物理、多重积分与矩阵、无穷级数。
