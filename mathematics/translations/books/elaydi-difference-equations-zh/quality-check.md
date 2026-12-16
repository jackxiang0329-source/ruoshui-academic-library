# 首批译稿校核

范围为三版前言、符号表与 §1.1–§1.2。原印页、PDF 页序与断点见[进度台账](progress.md)。

| 类别 | 本批检查 |
|---|---|
| Q1 原著覆盖 | 对照前言、符号表和两节正文，核对 14 个编号公式、4 道例题、2 张表及习题 1–15 的编号与小问。 |
| Q2 数学 | 归纳核对一阶方程的乘积和公式，以精确有理数抽查变系数递推、例 1.1–1.3、四次幂和与加权几何和。复核分期偿还方程的本金更新和期数约定。 |
| Q3 图表 | 对照前言图的 10 个节点、9 条有向边，以及表 1.1 的 7 行公式与表 1.2 的 11 项数值。表 1.2 保留原印精度。 |
| Q4 语言术语 | 对照原著校读。各版前言保留该版章号，主要译名见[术语表](terminology.md)。 |
| Q5 版式 | 使用 ElegantBook 4.7、A4、XeLaTeX，检查 13 页 PDF 的封面、章节、目录、公式、页码及版面。 |
| Q6 构建 | [编译入口](main.tex)经三遍 XeLaTeX 稳定交叉引用，并在不含辅助文件的目录中独立复编。 |

## 原印与译排说明

- 印页 3 的公式 (1.2.4) 由 \(n=n_0\) 起证，译文明确使用 \(n\geq n_0\)。保留空积、空和及原书归纳步骤。式 (1.2.3) 前多余的右括号随中间式整理去除。
- 印页 4 例 1.1 题面原印 \(n>0\)，但例解的非齐次和从 \(k=0\) 开始。正文注明递推起点 \(n=0\)。
- 印页 6 例 1.3 的极限式要求 \(0<p\le1\)，计算采用表中隐含的初值 \(D(0)=D_0\)。例 1.4 保留递推式的 \(g(n)\)，中文明确其支付时点为第 \(n+1\) 次结算。
- 印页 8 习题 5(c) 的 Gamma 比值按题给积分定义要求 \(x>n-1\)。习题 6 保留原题并加译校注。平面 \(x=0,\ y=0,\ x+y=1\) 把空间分成 7 个区域，三个坐标平面分成 8 个区域，却都符合原题条件。

## 首批 PDF

- [预发布下载](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-01/elaydi-difference-equations-zh.pdf)
- 对应源码提交 `5103144d8979ed38a7b39bc797625a0aaf641602`，PDF 的摘要为 `sha256:74edfd44ec981b03c290155536a9c3f43d230cfcdf25c5bc34a82a5ddeba380b`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44442595459) 在进入 XeLaTeX 前失败。经独立复编的 PDF 通过私有仓库预发布交付，已核对远端附件摘要。

## 第二批译稿校核

| 类别 | 本批检查 |
|---|---|
| Q1 原著覆盖 | 原印 pp. 9–20 的 §1.3 全节，含两小节、定义 1.5、1.6、1.8、例 1.7、1.9、1.10、公式 (1.3.1)–(1.3.9)、图 1.1–1.11、习题 1–15 及题内插图。 |
| Q2 数学 | 核对平衡点方程、稳定性的量词、Logistic 归一化及价格递推的闭式解。对 \(-1<A<0\)、\(A=-1\)、\(A<-1\) 代入有理数递推核对三种行为，枚举分母至 \(2^7\) 的正二进有理数核对帐篷与 Baker 映射的端点分支。 |
| Q3 图表 | 重绘图 1.1–1.11 及习题 1(b) 的插图，按顺序核查离散时刻、平衡点、阈值线和迭代方向。三幅价格图保留各自的收敛、二周期和发散行为。 |
| Q4 语言术语 | 统一平衡点、不动点、最终不动点、稳定、吸引、渐近稳定及蛛网图的译法。 |
| Q5 版式与 Q6 复编 | 沿用 ElegantBook 4.7，以 XeLaTeX 复编累积译稿。检查图号、公式号、A4 页型、目录跳转、图注及公式边界。 |

- 印页 9 比较差分方程与常微分方程时，译校注明确给出常微分方程初值解唯一性的前提。
- 图 1.4 的原图注误把比较的中心写成 \(x(n)\)，按图和定义改为 \(x^*\)。图 1.5 的图注按不稳定定义表明每个足够小邻域中存在反例初值。
- 例 1.9 的指数增长需要正初值，且 \(\mu=1\) 时列出的两个代数平衡值重合。习题 10(b) 补出 \(p_0\ne p^*\)，以排除常值解。
- 习题 12 原印同时给 \(k>0\) 与 \(0\le k\)。按定义 1.6，端点 \(0,1\) 均已是不动点；小题 (ii) 的二进有理数应位于 \((0,1)\)。

### 第二批 PDF

- [累积译稿（20 页）](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-02/elaydi-difference-equations-zh.pdf)。
- 对应源码提交 `bfc0329e15d181f7223fccdfc0f9de38d46fd68a`。远端附件已核对摘要 `sha256:8acdf053ebed7491d532ae01f179ade3a5d28c2fa40ecd5ff9c560514dd605e6`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44448534644) 的发现步骤失败，编译步骤跳过。经独立复编的 PDF 已上传至私有预发布。

## 第三批译稿校核

| 类别 | 本批检查 |
|---|---|
| Q1 原著覆盖 | 原印 pp. 20–35 的 §1.4–§1.5，4 个例题、3 条定理、8 个编号公式、表 1.3、图 1.12–1.24 及两组习题共 27 题。 |
| Q2 数学 | 以有理数复算两组 Euler 迭代，核对精确解与图表数据。验证非标准格式中 \(1/x(n)-1\) 按 \(1/(1+ha)\) 缩放。以符号展开复核二重迭代三阶导数与 Schwarzian 导数的关系。 |
| Q3 图表 | 13 幅图用 TikZ 重绘。表 1.3 保留原表，Euler 数值与逐步采用全精度的计算最多相差约 0.00125，并在表下注明。无明确数值参数的示意图使用同类映射重绘，检验切线交点、迭代方向和稳定性。 |
| Q4 语言术语 | 统一时间节点、Euler 法、非标准格式、双曲平衡点、Schwarzian 导数和单侧稳定的译法。 |
| Q5 版式与 Q6 复编 | ElegantBook 4.7、XeLaTeX 独立编译。核对 A4、目录、图表和公式编号、图注、习题的连续编号及跨页衔接。 |

- 式 (1.4.3) 明确以时间节点 \(t_0+nh\) 代入自治或非自治方程，随后关于平衡点保留于自治情形。例 1.12 中，平衡点及趋近结论补出相应参数和初值范围。超过混沌起始阈值时仍有周期窗口。图 1.24 左侧初值按横轴和迭代方向标成 \(-2.9\)。
- 定理 1.13 的稳定性证明令 \(\delta\) 同时不超过 \(J\) 的半径，使归纳收缩成立。第（ii）部分的题号应为 §1.5 第 10 题。定理 1.15、1.16 明确采用邻域内的三阶连续可微性。
- §1.5 第 9 题的二重根须作连续延拓，第 11 题的第二个式号应为 (1.5.4)。第 15 题按邻域定义说明单侧初值和对所有迭代步的要求。

### 第三批 PDF

- [累积译稿（27 页）](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-03/elaydi-difference-equations-zh.pdf)。
- 对应源码提交 `e0e7c6c88593b0297aa4a7a142adedc209dc21f2`。远端附件已核对摘要 `sha256:cd83254490c775a3491b0f3867b2931d5076aa5c4d6848f203af9a1be7f551ec`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44450936614) 的发现步骤失败，编译步骤跳过。经独立复编的 PDF 已上传至私有预发布。

## 第四批译稿校核

- 原印第 35–55 页 §1.6–§1.8 已译，含 49 道习题、15 个编号公式、图 1.25–1.37 及表 1.4。第一章正文及习题齐备。
- 重绘了周期点、迭代轨道、分岔与吸引盆图。图 1.35 从初值 \(1/2\) 迭代，在参数步长 \(1/500\) 下保留第 200–500 次迭代。表 1.4 按周期轨道的乘子等于 \(-1\) 重新计算分岔参数与相邻差值之比。
- 用符号展开核对二次迭代的因式分解、2 周期乘子及 Logistic 映射与二次族的共轭。用 7 个参数点的内部初值网格核查吸引盆收敛，译文给出不变区间上的证明。
- 译注说明了例图中渐近趋近与有限步进入周期的差别、倍周期分岔的索引、第 1.7 节习题的公式引用和参数方向，以及定理 1.30 的局部吸引假设。
- 用 ElegantBook 4.7、XeLaTeX 和 A4 版式复编为 38 页累积译稿。检查了新增页的图表、编号和版面，编译日志无缺字、未解析或重复定义的引用及盒溢出。

### 第四批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-04/elaydi-difference-equations-zh.pdf)，SHA-256 为 `b746ba00658917767229001eeda1898130d60d70a8cfff2e7589a5c1ec831aa5`。仓库预发布附件的摘要与本地成品一致。
- [发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-04) 对应源码提交 `4dd6ccc216f6f2ae731f8a28b0333f2cf595bca7`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44453402139) 的 `discover` 作业没有执行步骤记录，结论为失败，`build` 被跳过。预发布附件来自上述本地 XeLaTeX 编译。

## 第五批译稿校核

- 原印第 57–82 页的第 2 章导言与 §§2.1–2.3 已译，含 55 个编号公式、8 个例题、55 道习题、图 2.1、表 2.1–2.2。
- 代入核对下降阶乘降阶公式、第二类 Stirling 数、Fibonacci 表和例 2.6 的各项。用行列式直接重算例 2.12、2.17，并用三组重根与重数核验式 (2.3.9) 的归一化。
- 将反差分的线性明确为固定零初值时的性质。例 2.16 按系数无奇点的区间 \(n\ge2\) 检验基本解组。式 (2.2.18) 保留任意初值对应的常数，再说明原式的归一化。
- 引理 2.22 的由同一特征根构造的行列式矩阵按二项式系数还原为单位下三角矩阵，式 (2.3.9) 的乘积取不同根的指标。习题 2.3 第 13 题的参数符号按归一化方程订正。
- ElegantBook 4.7 与 XeLaTeX 的 A4 累积稿为 52 页。核对新增公式、图表编号及新增页版面，最终日志无缺字、未解析引用、重复锚点与溢出。

### 第五批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-05/elaydi-difference-equations-zh.pdf)，SHA-256 为 `d83c8e769294b06a377151db37af94cd24f8ac94f2569b70f64f47b691006062`，与发布附件的摘要一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-05) 对应源码提交 `4a9d1a7bd5b283834076e01843109bb6619dc834`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44455711089) 中 `discover` 失败且未记录作业步骤，`build` 被跳过。附件由本地 XeLaTeX 编译并核验。

## 第六批译稿校核

- 原印第 83–116 页 §§2.4–2.7 已译，含 80 个编号公式、69 道习题、图 2.2–2.10 和表 2.3。第 2 章齐备。
- 以代入检验核对待定系数法的三个例题。第 2.4 节第 19 题补上求和式中漏印的强迫项，第 20 题恢复指数因子所乘的括号。
- 核对二阶稳定性判据与特征根位置。振荡按两种符号均反复出现理解，区别于逐项交替。Riccati 变换注明分母的适用区间，Pielou 例题区分正初值、零初值及参数范围。
- 对赌徒破产概率、国民收入递推和信道容量作精确递推或符号核验。第 2.7 节习题 5 恢复期望局数递推的常数项，习题 18 恢复中点差商的分母 \(2h\)。消息计数注明空前缀对初值的影响。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 67 页 A4 PDF，核查新增公式、图表、习题及版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第六批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-06/elaydi-difference-equations-zh.pdf)，SHA-256 为 `24c75a4b3915bba47f788b9fe34840d56512c3b11fc943d5b1bc77e350790efe`，与发布附件的摘要一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-06) 对应源码提交 `4fd33566515146ae9a70e2f1418ed83b1810867c`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44458586899) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。附件由本地 XeLaTeX 编译并核验。

## 第七批译稿校核

- 对照原印第 117–135 页，校核第 3 章导言、§§3.1–3.2、38 个编号公式、例 3.2、3.3、3.19，图 3.1 和 34 道习题。
- 用精确矩阵幂核对例 3.2。依递推重算第 3.1 节第 15 题图中的两个迭代点。第 10 题订正 Putzer 系数的上界，说明非正特征值间可能相消。
- 按有序乘积核对状态转移矩阵与 Abel 公式。定义 3.14 纳入零解。重算例 3.19 的有限和，并将结果代回递推式核验。
- 使用 ElegantBook 4.7 和 XeLaTeX 编译为 76 页 A4 PDF，逐页查看新增内容。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第七批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-07/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `9c117c120fc03c0a9d8a201118b73edd7230f6dd5a81adeede6759ee40d3aca5`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-07) 指向编译所用源码提交 `284a3a22ef307f3a1d431777d8cc577305bea40b`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44460692401) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。两册附件均由本地 XeLaTeX 独立编译和核验。

## 第八批译稿校核

- 对照原印第 135–159 页，核查 §§3.3–3.4、28 个编号公式、6 个例题、32 道习题及子题。
- 用精确矩阵计算核对例 3.21 的逆矩阵、例 3.22 的特征向量、例 3.25 的 Jordan 链和例 3.26 的显式递推解。引理 3.27 写明另一块不含同一特征值的条件，习题 3.3 第 23 题明确广义 Vandermonde 矩阵的归一化。
- 重算例 3.34–3.35 的单周期矩阵和乘子。引理 3.32 区分固定的矩阵开方与所有可能的 Floquet 指数。推论 3.33 及习题 3.4 第 8 题补明反周期条件。
- 使用 ElegantBook 4.7 和 XeLaTeX 编译为 84 页 A4 PDF，检查新增页的公式、交叉引用和版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第八批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-08/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `27365ff9c99fe339450eca25e2fe119a8ba5244a9b0434cc4c98a8eef376b2ec`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-08) 指向编译所用源码提交 `fa8d1daf7559b6e3e866040e27293b9d28ae85b2`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44463230687) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。两册附件均由本地 XeLaTeX 编译和核验。

## 第九批译稿校核

- 对照原印第 159–176 页，核查 §3.5、第 4 章导言与 §4.1，含 26 个编号公式、21 道习题、图 3.2–3.5、图 4.1 及表 4.1。
- 核算例 3.37 的转移矩阵、平稳分布及例 3.38 的吸收概率。列随机约定下用列和确定两国贸易模型的稳定性，并补明条件。
- 重算例 3.40 的三对角矩阵特征值与稳定参数范围，订正逆矩阵末行首项，核验稳态温度为 12.5、15、17.5 摄氏度。对习题 3.5 第 13 题保留任意初始内点温度。
- 核对上传 PDF 的实际页序，订正进度表中第 2 章起的页序。用 ElegantBook 4.7 和 XeLaTeX 编译为 91 页 A4 PDF，检查新增页的图表、公式和版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第九批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-09/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `5551ed8cebc53bb6b38cee779871dbb45f075667396250712b2261d365123b72`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-09) 指向编译所用源码提交 `8cd164406a38bf4aa51145bbf8fbe35032eb0174`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44525932116) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。两册附件均由本地 XeLaTeX 编译和核验。

## 第十批译稿校核

- 对照原印第 176–194 页中 §§4.2–4.3，核对 28 个编号公式、26 道习题和图 4.2–4.7。用 TikZ 重绘六幅示意图。
- 区分吸引半径与进入时间的一致性，在定理 4.3 的证明中用紧性和稳定性建立统一进入时间，并补明例 4.5 的收敛时间为何不一致。
- 核对线性系统稳定性判据与矩阵乘积。重算例 4.17 的单周期矩阵，订正其对角元为 1/4 和 9/4。标注习题 4.3 第 5 题中周期判据的适用范围。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 100 页 A4 PDF，检查新增页的公式、交叉引用和版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-10/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `0dc1e06602cb7873571878c41118d5e06636473e19fd87ab8ab0c7a612e04009`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-10) 指向编译所用源码提交 `74e62a91e36e44c19f8b37132eb952743f6cf856`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44528689773) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。两册附件均由本地 XeLaTeX 编译和核验。

## 第十一批译稿校核

- 对照原印第 194–218 页，核对 18 个编号公式、24 道习题、图 4.8–4.26。按原书编号重绘插图，离散相图的圆点为实际迭代点。
- 精确计算例 4.18、4.19 的相似变换，订正例 4.19 原坐标初值的符号。核对例 4.26、4.28 的 Lyapunov 变差，例 4.28 改用两步严格变差。
- 用轨道相邻两步的同极限论证补足定理 4.20。为定理 4.24 补明轨道闭包须留在定义域的条件。
- 给出无理角倍增轨道不稠密的二进制反例和稠密判据，对应修订习题 4.5 第 8 题。第 13 题用趋向非零平衡点的反例检验原题假设。通过相邻幂的望远镜求和建立 Lyapunov 方程解的唯一性，修正推论 4.31 的存在条件及第 15 题的谱上界。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 110 页 A4 PDF，检查新增页的公式、交叉引用和版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十一批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-11/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `c6991f243515ab1aef98158c57f06690649b785498b8e0cdda832256eee25b51`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-11) 指向编译所用源码提交 `7f95f3ec46670447a3801dd001764a2b74577e1f`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44536566741) 的 `discover` 作业失败，未记录作业步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译和核验。

## 第十二批译稿校核

- 对照原印第 219–243 页，核对 62 个编号公式、13 道习题、两个开放问题及图 4.27–4.33。图 4.31 按两个单位圆不等式绘出。
- 区分逐时刻可微与一致小量，补回离散 Gronwall 估计和定理 4.33 的前因子 M，补充首次离开球的论证。定理 4.38(ii) 使用膨胀子空间及锥不变性，消除对 Lyapunov 方程可解性的依赖。
- 精确复核例 4.39 和 Nicholson–Bailey 模型的 Jacobian、两年龄组模型的二次型变差及经济周期模型的缩放和线性稳定区域。
- 由 LPA 模型复合三次核对同步平面映射，据正平衡点的 Jacobian 给出近分岔的两种严格条件，并区分完全同步轨道的吸引性与坐标平面内的横向稳定性。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 122 页 A4 PDF。逐页查看新增部分，并检查公式、图号及交叉引用。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十二批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-12/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `4a9139f03aad9e86662249638a0f78b0ac7b4254e31e7900685592b88fd40beb`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-12) 指向编译所用源码提交 `0ed6aa7ff2ed873953282e7c92cf29335c370396`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44543420043) 的 `discover` 作业失败，未记录作业步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译和核验。

## 第十三批译稿校核

- 对照原印第 245–261 页，核对 59 个编号公式、22 道习题及图 5.1–5.2。以 5600 个数值样本将 Schur–Cohn 判据的内层行列式条件与直接求根比较，并校验 Levin–May 临界根。
- 订正例 5.7 的特征多项式中间项指数及约化后的方程，用原式与约化式的特征根核对稳定区间。订正习题 5.1、5.2 第 4 题的参数上界。
- 说明线性化在单位圆边界上不能判定非线性稳定性。给出习题 5.3 第 10 题在 a=0、A>b>1 时不存在正下界的反例。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 131 页 A4 PDF。查看新增页并核对公式、图号和交叉引用，最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十三批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-13/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `9513cb9adbe65b99b706f65c328425af78d96858f4781433087af9144dc3ca14`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-13) 指向编译所用源码提交 `61c31f9ee42c21c4e7fec2d2cebca312a8b99322`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44549461740) 的 `discover` 作业失败，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第十四批译稿校核

- 对照原印第 261–282 页，核对 34 个编号公式、41 道编号习题及图 6.1–6.3。图 6.3 的 12 个离散取值逐点对照原书。
- 按证明所需的不等式方向订正定理 5.17 的非减条件，为定理 5.20 补明连续自映射及紧区间条件。以凸组合计算修正 Beverton–Holt 模型在 $r>1$ 且 $rlpha\le1$ 时的全局收敛，直接核验例 5.21 不穿过平衡点的误差恒等式及定理 5.27 的 Jury 条件。
- 订正 $Z[na^n]$ 的收敛域及正弦的指数表达式，用 Abel 定理补全终值公式的适用条件。用 Laurent 系数检查习题 6.1 第 8、9、14 和 22 题的起始项、求和边界和初值提取式。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 140 页 A4 PDF。查看全部新增页面，核对公式编号、图号和引用。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十四批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-14/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `2e7e8989ea150eb1ae3cfd5c05027d034f27cb034551fca2b466ffcc48ec293b`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-14) 指向编译所用源码提交 `66f2b42ba3c4bb35ae76258011b15fdef0e0a8e7`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44560502012) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件已由本地 XeLaTeX 编译和核验。

## 第十五批译稿校核

- 对照原印第 282–299 页，核对 32 个编号公式、35 道编号习题和图 6.4–6.6。以长除法核对例 6.6 的系数，按题定初值重算例 6.8 的部分分式，以符号计算代回递推；核对例 6.9 的复系数相位和例 6.10 两处极点的留数。
- 从网孔电流方程核对梯形电路的首端符号和末端条件。订正定理 6.14 中关于解析域和模上界的表述，在定理 6.16、6.17 补明留数论证所用的核收敛半径条件及余项，给出仅有绝对可和条件时边界零点仍可伴随解趋零的反例。
- 核对定理 6.19 的 Rouché 圆盘与定理 6.20 的历史项消去。用二阶特征根检验习题 6.4 第 11 题的反例。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 148 页 A4 PDF。查看新增页面，核对公式、图号和交叉引用。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十五批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-15/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `9786f9caf9c30b516d8c76b7318f1635d44533dd4fd1a608c36068d9063fc517`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-15) 指向编译所用源码提交 `631c079a87ad1f027f1a85ebda4b5e4cfcc4d96e`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44566476677) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。两份发布附件由本地 XeLaTeX 编译并核验。

## 第十六批译稿校核

- 对照原印第 299–311、313–319 页，核对 37 个编号公式、35 道编号习题、表 6.1 的 27 项变换对及图 6.7。以逐项求导查验表中的立方幂序列与降阶乘，以特征多项式核验正、负时滞指标下的临界值。
- 定理 6.21 区分只假设绝对可和时的充分性与核在单位圆邻域内解析时的必要性。订正定理 6.24 的列和及求和指标，核对例 6.25 的分母 z−1 和定理 6.26 中的历史泛函差分。
- 给出基本矩阵逐时刻可能奇异的反例，订正常数变易公式的右移因子为 z 的负一次幂，并用不交换的矩阵核逐步复核。习题 6.6 第 11 题的三分量强迫项与二维矩阵不相容，译稿注明保留前两项。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 158 页 A4 PDF。查看新增页面，核对公式、图表编号与交叉引用。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十六批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-16/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `09fc8b1901f67eafdce323fb0c707833187e72843a102480c40ccc82b04543fc`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-16) 指向编译所用源码提交 `bb29cd56e749c108356cd8f0a57e1378cb410df8`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44574809602) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第十七批译稿校核

- 对照原印第 320–333、335–340 页，核对 32 个编号公式与 40 道编号习题。逐项代回自伴方程的 Riccati 变换和例 7.17 的系数乘积。
- 为定理 7.16 补明 b 最终恒正，附常系数反例。订正引理 7.11 关于 Riccati 正解的量词。对习题 7.2 第 11 题用精确有理数检验两个交替比值给出的反例，并把上极限条件改为下极限条件。
- 核对引理 7.20 的乘积恰有与时滞相同的因子数，补上取上极限所用的尾部估计及定理 7.19 排除正特征根的论证。
- 订正习题 8.1 第 10 题中的量级界，明列第 12 题所需的右连续性，并把第 15 题的指数由常数改为积分变量。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 166 页 A4 PDF。检查新增页面和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十七批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-17/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `cda08ba3ee592a96f2ded4315b07d8b79203b3073abf9b34842269896c78fa0b`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-17) 指向编译所用源码提交 `7c38a995d13b2501609ce9f055d36b5cddc0ec42`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44579529386) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第十八批译稿校核

- 对照原印第 340–360 页，校核 §§8.2–8.3 的 45 个公式编号和 34 道习题。区分庞加莱定理的最终零解、两个佩龙定理的假设，以及同模根时两支相邻项比值。
- 用代换 z(n)=ny(n) 和符号代入核实例 8.16 的第二个解为 (−2)^n/n。核实习题 8.2 第 8 题的两个解，订正第 11 题下界的减号及第 18 题的渐近关系。
- 核对普通二分性的前向、后向估计及常数变易公式的压缩条件。例 8.22 用每两步乘积 3/4 更正原书两处极限。对照页图确认例 8.24 的扰动矩阵元为 2^(−n)。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 175 页 A4 PDF。检查新增页面、图注和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十八批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-18/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `dacfa45cd4d0d12d822bf35a9ad4dc0d33437458724c1610ea6dde46cf04af5a`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-18) 指向编译所用源码提交 `312d807ab57adaf52cf1b1eac7beeff758780a91`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44582984726) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第十九批译稿校核

- 对照原印第 360–382 页，核对 §§8.4–8.6 的 69 个公式编号、33 道习题和图 8.1–8.2。保留例 8.26 所印的递推，按实际极限矩阵复算其特征多项式与特征向量。
- 验证式 (8.4.22) 的乘积上限、式 (8.4.25) 的相似变换、定理 8.34 中平方根的符号，以及式 (8.5.16) 的整数计数。对习题 8.5 第 10 题按常值解反例订正结论。
- 从 Birkhoff–Adams 定理的系数比较重新求出 c_i(1)，用符号展开验证两种 Apéry 渐近解的一次项。逐项检查 Laguerre 共轭解的组合和共同前因子。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 187 页 A4 PDF。核对新增页面、图表和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十九批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-19/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `208711b7cabbec7c7ae0fd6722aa3689697479ae6f12717b288f57f87fc0bee7`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-19) 指向编译所用源码提交 `20acb6936f0d4fba564cd1ebaa8676ba4fb7da56`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44588826552) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十批译稿校核

- 对照原印第 382–395、397–400 页，核对 33 个公式编号、14 道习题和 3 道专题。用压缩条件核对定理 8.40，逆向构造在和式中使用给定解。定理 8.41 保留绝对误差结论，推论 8.43 补充按特征根模缩放所需的加权可和条件。
- 代入例 8.50 的两个特征方向，核实矩阵左上元应为 −1。核查引理 8.54–8.55 的固定最大分量与上极限论证，并用伴随矩阵特征向量的首分量恢复定理 8.9 中带符号的标量比值。
- 用 Möbius 矩阵乘积及有理数样例验证连分数分子分母递推、行列式恒等式和望远镜求和。区分迭代中间分母为零和最终极限的定义。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 195 页 A4 PDF。核对新增页面、数学公式和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-20/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `32eb365290a45fee0c8f74301595b71e983b1b08b2b0a818b66d23397e281c11`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-20) 指向编译所用源码提交 `c6657e873d189536adda8eca6377574a0020bb69`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44621507552) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十一批译稿校核

- 对照原印第 400–421 页，核对 57 个公式编号与 42 道习题，按等价变换的系数规范核对收敛分式及其行列式恒等式。
- 按广义连分数分子分母的索引核实 Pincherle 定理的非零初值条件与极小解的构造，核对尾连分数公式的分母条件。
- 核对无穷级数与连分数之间的符号、偶次 zeta 级数的权重，以及丢番图方程的同余式。用低次多项式验证 Jacobi 端点与递推系数、Gegenbauer 归一化及 Christoffel–Darboux 公式。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 204 页 A4 PDF。核对新增页面、数学公式和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十一批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-21/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `40ea074416c14d17d454952b1693591a792ad4e9d6db2661382e20e593a156ce`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-21) 指向编译所用源码提交 `6311ea25554a4b5956a82df728eb446b27c40839`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44624885920) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十二批译稿校核

- 对照原印第 421–445 页，核对 43 个公式编号、33 道习题和 5 幅重绘图。由伴随多项式的初值核对极小解的符号，用 Rodrigues 公式与 Beta 积分推导 Gegenbauer 的正则化超几何表达。以有理数与复数取值对照原积分。
- 检查 Chebyshev 特征根的分支和归一化，并用低次多项式核对 Hermite–Laguerre 关系及生成函数。在零阶保持下从常数变易公式重算精确输入矩阵、直流电动机的系数和弹簧小车的能控行列式。
- 核对能控矩阵的输入维数和伴随标准形。按最小多项式、状态反馈的矩阵维数及同一特征值的左特征空间修订习题 16–19。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 214 页 A4 PDF。核对新增页面、数学公式和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十二批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-22/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `f80b445a23fca9c65e0efb8a8d3c79cad109d188d161fc470aba0cfe72455080`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-22) 指向编译所用源码提交 `5d73c9e6046a7563bc36e139b4415cdc948c56ae`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44634873969) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十三批译稿校核

- 原著覆盖与术语。对照原印第 446–456 页，核对 12 个公式编号、16 道习题、定义与定理序列。统一能观性、能观标准形、对偶系统与可构造性。
- 数学核对。定理 10.13 改为满列秩的单射论证。按矩阵指数复算例 10.15 增广模型的第三列和能观行列式，并核对例 10.14 的两个秩判据。由核与像的对偶关系验证可构造性判据。核对习题 7、11、12、16 的多输出和可逆性条件。
- 图形核对。逐一对应图 10.6–10.10 与原书第 446–452 页，复核延迟、反馈、输出分支、对偶箭头和正文交叉引用。用 TikZ 重绘并检查编译图题与跨页位置。
- 排版与构建。对应源码在清洁构建目录经 ElegantBook 4.7 与 XeLaTeX 多轮编译为 219 页 A4 PDF。逐页检查本批译入页面，核对中文、公式、图号与页码。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十三批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-23/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `d5aae7a5653a1ac6d99b23d5adc7bead9d1595bd3032f638ce9f124930f5fbb4`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-23) 指向编译所用源码提交 `cbea1e8fefb6950298bdfa7b5d9942a8c96289dd`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44641014290) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十四批译稿校核

- 原著覆盖与术语。对照原印第 457–475 页，核对 §§10.4–10.5 的 26 个公式编号和 24 道习题，统一极点配置、可镇定性、全阶与降阶观测器、特征值分离定理。
- 数学核对。验证能控标准形的坐标变换，补足引理 10.21 的逐步构造，代入核对例 10.20 和 10.25 的闭环极点。根据误差坐标复核分离矩阵的非对角块，复算例 10.29 磁悬浮模型的线性化、零阶保持输入矩阵以及控制与观测极点。
- 图形核对。按原图重绘图 10.11–10.14，检查状态反馈符号、观测器的校正通道、延迟和电磁铁示意图。
- 排版与构建。对应源码在清洁构建目录经 ElegantBook 4.7 与 XeLaTeX 多轮编译为 226 页 A4 PDF。逐页检查本批译入页面，核对中文、公式、图号与页码。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十四批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-24/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `ea6db053e3dfdcc7e0171808906cfdb41468009de38330d6b208495a3b1ca0b0`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-24) 指向编译所用源码提交 `ca7734f68f067b6398c3f34a2b3e8be20ace09d2`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44717298879) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十五批译稿校核

- 原著覆盖与术语。对照原印第 477–501 页的附录 A–G，核对 25 个公式编号、四幅图和一张八行递推系数表。结合第 1、4、5、9 章统一术语与引用。
- 数学核对。用交换关系证明二次迭代首个非线性项为奇数阶，复算 May 模型的三阶导数、例 A.6 的一阶导数与广义 Vandermonde 行列式。用端点二周期反例修正定理 C.3，补足推论 C.4 及定理 4.8 的不变区间证明。复核 Levin–May 判据的单位圆穿越方向，并验证 Gegenbauer、Laguerre 递推与 Leibniz 展开。
- 图表核对。按原图重绘图 D.1–D.3 与 E.1，核对不变流形的切向关系、箭头、共轭交换图、根的位置和交叉引用。附录 F 表中校正 Laguerre 的系数分拆和 Charlier 的离散正交支撑。
- 排版与构建。对应源码在清洁构建目录经 ElegantBook 4.7 与 XeLaTeX 多轮编译为 237 页 A4 PDF。逐页检查本批译入页面，核对中文、公式、图号与页码。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十五批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-25/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `76811daa61de1f4e88817024fb820e3bfab942fc9b1ecc8a026a6b8ff4d70258`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-25) 指向编译所用源码提交 `9dff3bc84ae4da19510d1e7d7a7e5bf7af85b718`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44722386094) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十六批译稿校核

- 原著覆盖与术语。逐组对照原印第 503–516 页、上传 PDF 第 511–524 页的选答与提示，按原题号匹配 46 组共 194 条，核对第 1–10 章的公式和术语。
- 数学核对。复算逐月利息、Casoratian 行列式、非齐次递推特解及矩阵幂，检验例题的初值。用部分分式和回代核查逆 Z 变换与 Volterra 方程，复算状态能观矩阵、逆向求得的初态和观测器极点。明确非线性二次分支、二周期乘子的临界情形和 Pell 方程解的取法。
- 版面范围。原书本部分无图表。检查答案分组、矩阵和含多个小问的跨页位置，保留原题号，译文中标明经回代证实的原印差异。
- 排版与构建。对应源码在清洁构建目录经 ElegantBook 4.7 与 XeLaTeX 多轮编译为 248 页 A4 PDF。逐页检查本批译入页面，核对中文、公式、图号与页码。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十六批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-26/elaydi-difference-equations-zh.pdf) 的 SHA-256 为 `b3ebf50438221045827bfa9681bee404569d63dc00f0b3fcf44750a7ecba0b86`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-26) 指向编译所用源码提交 `f91eee14b2a4f66b2a7c418f67d50a16d2e77db3`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44726520061) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十七批新增内容（2026-11-21）

- 原著范围：印页 517–522 / 上传PDF 525–530，Maple 程序的四组示例。保留原始数学模型，整理为独立程序，并标明与原印之间的差异。
- 质检：精确回代三条 rsolve 结果；纠正蛛网图的缺失参数、括号和迭代起点；分岔图采用绝对参数步长并明确与原印相对步长的不同；四初值相图按照13位置参数调用。
- 已知限制：未安装 Maple，未能实际执行绘图；本地独立增量校阅稿已用 XeLaTeX 编译，但它使用临时 ctexbook 入口而非仓库原版 ElegantBook 类。GitHub Actions 正稿构建与累积PDF尚未验证，不得宣称本批已完成全书出版验收。

第二十七批书目核验：原印 523–529 页编号 [1]–[148] 连续且无缺号。本阶段引用题名未意译；依据 PDF 文本层自动合并断行（可能误合并复合词），应在出版终审时逐条对照原书修正。增量 ctexbook PDF 15 页经 XeLaTeX 两遍编译，文件摘要见进度记录；仓库原 ElegantBook 完整编译未验证。


## 第二十八批主题索引首轮校核（2026-11-21）

- 原书范围：印页 531–539（上传 PDF 第 538–546 页），从「∼」至「zeros of the polynomial」。按页双栏还原、剔除一个误识别的正文页码 531 后，录入 702 条原索引词目，按原英文顺序保留原著印页引用。页码与译稿页码不同，须在排版中明确标注。
- 术语初译：645 条有中文对应项，57 条仍以原英文呈现等待译校。只对有把握的词汇给出译名；保留英文原词利于终审溯源。专有名词、原图中带指数的周期项、Unicode 数学符号及异常抽取词（如“positive innerwise”）仍应对照原书页面人工复验。
- Q1 原著内容覆盖：原书索引条目已建立全量初始映射，仍需逐条图像复核；Q4 语言术语：部分完成；Q5/Q6 ElegantBook 全书编译、PDF 逐页视觉与远端 Actions：尚未验收。不得以生成 TeX 替代 PDF 验收。


## 2026-11-21，第29批：索引人名与前置版次信息
- Q1：复核第三版版权页（PDF 第 1–3 页），新增出版信息专页；索引中文标注从 645 增至 684 条，余 18 条保留原语种专名待定稿审查。
- Q4：保留原英文词目而不凭空创造生僻人名音译；索引公式的二幂与变换符号须继续逐项与原版页面核对。
- Q5/Q6：已编写两书专用的 ElegantBook/XeLaTeX 构建发布工作流，但只有远端实际成功时才可视为通过；此前工作流失败不能作为通过证据。


### 第29批提交后的实际 CI 状态（2026-11-21）

- 专用工作流运行 `44835686726` 的 Elaydi、Mickens 两个 `compile` 作业均显示 `failure`；GitHub 作业 API 返回 `steps=null`，未提供可解读的编译日志或生成 PDF。通用 `build-pdf.yml` 的发现任务在同一提交亦失败。不能据此判断具体 TeX 编译报错，也不能宣称成功发布。
- 追加独立源结构检查器以逐项检索两书 `\\input` 路径、索引/图表目录计数；另修订工作流构建入口检测和 Release SHA-256 文件名。此类静态检查不能代替 XeLaTeX 实际运行。


### 第30批目录翻译与符号表质量检查

- 结构核验：Elaydi 原著 PDF 第 12–16 页提取一级节 **61 个**，依节号排序且连续；题名翻译保留英文与原印页。原始 PDF 自动提取有原著正文的拼写错误（如 `Undetermind Coefficeints`），本批中文按数学术语规范修正，英文对照采用正字法，不冒称完全按字母逐字保留错误。
- 排版风险：符号表由 `tabular` 转为跨页 `longtable`；该变更目前是源码级检查，XeLaTeX 成功和视觉验收须另有证据。

- 第30批追加原著公式节名视觉核查：Mickens §2.3（印页 50）及 §2.4（印页 53）原版书页图确认上下标与乘积形式，所对应的英汉章节对照已改为真正的 LaTeX 数学模式；§2.6、§8.10 的目录公式同样用数学模式排版。


### 第30批完整 PDF 可复现编译后备方案

- 新增 `scripts/build_difference_books.py`：利用仓库既有 ElegantBook 4.7 类文件和 XeLaTeX 复编两书，核验 PDF 完整性、最小页数、A4 页面尺寸及 SHA-256，必要时经明确 `--push` 将两本 PDF 及校验和提交并推送 GitHub。
- 源码构建工具已推送，但当前连接未实际产生完整 PDF；此前 Actions 作业执行步骤为空且状态失败，故不得把后备编译脚本的存在写作 PDF 已发布。


### 第31批参考文献质检（初审；待 PDF 实编）

- 按原著参考文献顺序逐条增加中文题名，源码应有 148 条 `\\item` 与 148 条中文检索译名；保留全部英文原始条目，避免改变学术引文可追溯性。
- 对所有条目的中文题名和数学式做 LaTeX 静态检查（项目脚本），与对原文文献中的拼写、年份、出版社逐字人工终审是两个不同层级，后者尚未完成。
- 已提供 ElegantBook 4.7 的第31批独立书目校阅入口；没有实际成功的 XeLaTeX 作业或 PDF 文件前，不认定 PDF 编译完成。


### 第31批术语对照抽核（2026-11-21）

- 对照原著第 5.1 节印页 246–247，`positive innerwise` 的定义是方阵逐层内核矩阵的行列式均为正；中文索引此前译为“内正的”，与正文“内核行列式全正”不一致。本批改为“内核行列式全正”，对应 `chapters/chapter-05.tex` 的定义与 Schur--Cohn 判据，修复术语追踪偏差。
- 索引中的 Casoratian `W(n)` 与 Weierstrass `M` 判别法在中文行采用数学模式；该局部校正仍须与第31批全书 XeLaTeX PDF 实编核查相区分。


### 第32批索引终补初审

- 内容层面索引英汉配对 702/702，新增的 17 项人名为带“暂译”标记的拼音/音译候选，未通过既有中文学术文献权威译名检查。
- 索引原始英文、印页、数学符号不更动；不得把“英汉配对全覆盖”当作索引版面或全书数学正确性已经最终验收。


### 第32批可复算数学回归检查

- 在独立 Python 环境用精确有理数和数值残差核查了 **9 组测试**：Elaydi 差分二项式公式 (2.1.1)；Mickens Bernoulli 多项式 §§2.3 的 (2.55)、(2.61)、特解 (2.64)，Gamma 乘积解 (2.72)，Logistic 二周期与乘子 (7.289)、(7.290) 及 \(\mu=3\) 的双迭代展开，Logistic 保正离散格式，以及 Michaelis–Menten 精确递推 (9.70)、(9.78)。
- 本地标准库版 9 个单元测试运行均成功；脚本 `scripts/test_difference_math_batch32.py` 已添加到 ElegantBook 工作流及本地全书编译脚本的前置质检步骤。测试属于抽查与回归，不替代每道习题逐项的严谨证明和全书 PDF 编译视觉验收。


### 第32批原著题录外部交叉核验（3 项，更正原印误差）

- 原书文献 [15] 在印页 523 将 `Epidemiology` 错印为 `Eqidemiology`。Springer 原书出版页面（https://link.springer.com/book/10.1007/978-1-4757-3516-1）核定正式书名为 `Mathematical Models in Population Biology and Epidemiology`，故正文题录更正，年份 2001 不变。
- 原书文献 [21] 把 Clark (1976) 文章标题误引为 `A delay recruitement ... whale population`；PubMed 记录 https://pubmed.ncbi.nlm.nih.gov/1022837/ 核定为 `A delayed-recruitment model of population dynamics, with an application to baleen whale populations`。据数据库恢复准确标题，卷页与引文作者沿用原著。
- 原书文献 [40] 把 `On a converse of Sharkovsky’s theorem 423` 误印了后缀 `423`；出版商 DOI https://doi.org/10.1080/00029890.1996.12004757 的论文正式标题为 `On a Converse of Sharkovsky's Theorem`。去掉多余数字和标题大小写；这是纠正书目误印，非删去差分方程数学条件。
- 参考文献仍为原始 148 条，双语中文检索译名仍为 148 条。更正是书目准确性校核，不宣称所有其他书目已完成权威数据库交叉核验。


## 第33批完整 ElegantBook 实编校阅（2026-11-21）

- 独立 XeLaTeX 三遍及 PDF 实测：**270 页**，全页 A4（595.28 × 841.89 pt），PDF 1.7，字节数 2049104，SHA-256 `543aa9c7c6b136a8e8846a903b54da75c0e9cf5c9e95f73fea27dc5b30b1ee18`。
- 最终 `main.log` 中未定义交叉引用为 0；字体已经嵌入。仍存在 3 处 overfull hbox，后续需图文逐页质检。
- PDF 已在独立沙箱实际编出并以签名临时链接供下载，但二进制文件尚未推送 GitHub；不标作仓库发行完成。动作权限与 Runner 阻塞见 `docs/difference-equations-compile-status.md`。


## 第37批：章节并档静态质检（2026-11-21）

- 本书 10 章已合并为每章一份 `chapter-XX.tex`，共保留 18 个 TeX 文件；原来拆分源按 `BEGIN/END` 注释逐块保留，可在 Git 历史恢复。
- 全书 `\\input` 依赖、全部 PNG 图片引用及公式 `\\label` 静态核对未发现缺失或重复；此项不是 XeLaTeX 成品与公式内容终审。
- 下次编译需重点检查 TikZ 图位置、书前目录分页、长公式及章节连续性。旧版独立沙箱的 270/325 页 PDF 属合并前生成，不应作为本次合并后的编译验收依据。

## 2026-12-16 公共排版依赖治理

原 `elegantbook.cls` 改用相对 Git 符号链接 `../../../../vendor/shared-book-assets/elegantbook-36338145.cls`，目标文件 SHA 为 `3633814560a556495f637f70b01be07f93cb12d0`，原类文件字节内容保持一致。独立打包须解引用。未实际复编整书，本项仅为结构治理，不改变既有出版验收结论。
