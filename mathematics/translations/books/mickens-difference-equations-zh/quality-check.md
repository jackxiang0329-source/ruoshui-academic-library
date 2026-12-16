# 首批译稿校核

范围为献辞、第三版前言与 §1.1–§1.5。原印页、PDF 页序与断点见[进度台账](progress.md)。

| 类别 | 本批检查 |
|---|---|
| Q1 原著覆盖 | 对照献辞、前言、5 节及 14 个分节例题、3 条定理及证明。公式编号核至 (1.97)，含 (1.35a)–(1.35f)。 |
| Q2 数学 | 核查三角递推、可去点极限、幂级数系数换标和消元法，用精确有理数抽查差分算子二项式、两条二阶递推及幂级数系数递推。 |
| Q3 图表 | 本批范围内无编号图表。 |
| Q4 语言术语 | 对照原著检查下标、定义与语义。主要译名见[术语表](terminology.md)。 |
| Q5 版式 | 使用 ElegantBook 4.7、A4、XeLaTeX，检查 14 页 PDF 的封面、章节、目录、公式、页码及版面。 |
| Q6 构建 | [编译入口](main.tex)经三遍 XeLaTeX 稳定交叉引用，并在不含辅助文件的目录中独立复编。 |

## 原印与译排说明

- 印页 2 式 (1.8) 的例 B 把可去点的极限一律写成 \(k^2\)。当 \(\sin\phi\ne0\) 时，导数比为 \(k\sin(k\phi)/\sin\phi\)。在 \(\phi=0,\pi\) 处分别展开二阶项，所得为 \(k^2\) 和 \((-1)^{k-1}k^2\)（\(k\ge1\)）。式 (1.10) 的小写 \(c\) 统一为 \(C\)，式 (1.12) 左端按算子作用对象写为 \(L\cos(k\phi)\)。
- 印页 4 式 (1.20) 最后一个分母印作 \(\Delta\)。相邻式 (1.23) 和数值格式都使用 \(\Delta t\)，本稿据此写为 \(\Delta t\)。
- 印页 8 式 (1.48) 的末项应为 \(y_{k+n}\)。译校注也说明消元所得关系须非平凡且确实包含首尾两项，方能定为 \(n\) 阶。
- 印页 13 式 (1.85)、(1.86)、(1.91) 原印漏写任意多项式的首项系数 \(a_0\)。若 \(f(r)=2r+2\)，乘积 \(r+1\) 就少了因子 2。译文恢复系数并作注。

## 首批 PDF

- [预发布下载](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-01/mickens-difference-equations-zh.pdf)
- 对应源码提交 `5103144d8979ed38a7b39bc797625a0aaf641602`，PDF 的摘要为 `sha256:f4ca117dcd7274ef14620a83a00d3a5d1a8633961405bf04697b099f047d3703`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44442595459) 在进入 XeLaTeX 前失败。经独立复编的 PDF 通过私有仓库预发布交付，已核对远端附件摘要。

## 第二批译稿校核

| 类别 | 本批检查 |
|---|---|
| Q1 原著覆盖 | 原印 pp. 14–27 的 §1.6–§1.7，含 10 个分节例题及公式 (1.98)–(1.213)，保留 (1.115a)、(1.115b)。 |
| Q2 数学 | 核对乘积、商、有限和、高阶差分、下降阶乘、Newton 展开和两类 Stirling 数。用符号多项式展开复核式 (1.132)、(1.167)、(1.201)，用正负整数阶的有理数代入核查式 (1.144) 的适用域。 |
| Q3 图表 | 本批范围内无编号图表。 |
| Q4 语言术语 | 统一零的差分、下降阶乘、阶乘多项式、第一类与第二类 Stirling 数的译法。 |
| Q5 版式与 Q6 复编 | 沿用 ElegantBook 4.7，以 XeLaTeX 复编累积译稿。检查式号、A4 页型、目录跳转、例题层级及公式边界。 |

- 印页 17 式 (1.119) 右侧首因子应为 \(x_{k+1}\)。印页 18 式 (1.132) 中 \((2k+1)\) 前补系数 \(n\)，该系数来自 \(\binom n1\)，也与随后的特例一致。商的差分公式补出分母非零条件。
- 印页 19 式 (1.135) 的末因子改为 \(k-n+1\)。\(n>k\ge0\) 时，下降阶乘为零是因为乘积含零因子。负阶表达式与差分运算须在相应分母非零的范围内使用。
- 印页 21 式 (1.159) 的首下标按式 (1.158) 改为 \(-m\)。印页 23 式 (1.175) 的 \(a-bk\) 改为 \(a+bk\)，使被减项等于原序列在 \(k\) 处的值。
- 印页 22 式 (1.167) 中，\(k^4\) 展开式的 \(k^{(3)},k^{(2)}\) 系数应为 \(6,7\)，\(k^5\) 展开式的 \(k^{(4)},k^{(2)}\) 系数应为 \(10,15\)。相应更正例 1.7.3 的两处计算，式 (1.201) 经重新展开为 \(k^{(5)}+6k^{(4)}+3k^{(3)}-8k^{(2)}-k^{(1)}+10\)。同时删去式 (1.200) 误印的额外因子 \(k\)。
- 印页 26–27 式 (1.206) 的末下标改为 \(i\)，式 (1.208) 的求和下标改为 \(i\)。两处均可由比较同次幂系数直接核验。

### 第二批 PDF

- [累积译稿（24 页）](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-02/mickens-difference-equations-zh.pdf)。
- 对应源码提交 `bfc0329e15d181f7223fccdfc0f9de38d46fd68a`。远端附件已核对摘要 `sha256:af61bf79d6a093390016d71c182fc4bae6fd3d371bac506313796c868b7b2e4a`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44448534644) 的发现步骤失败，编译步骤跳过。经独立复编的 PDF 已上传至私有预发布。

## 第三批译稿校核

| 类别 | 本批检查 |
|---|---|
| Q1 原著覆盖 | 原印 pp. 27–43。§1.8 含定理 1.4–1.6、8 个例题、式 (1.214)–(1.281) 和表 1.1–1.2。完成第一章 20 道章末习题及章末注释和参考文献。 |
| Q2 数学 | 核对反差分常数、分部求和、Abel 变换、Montmort 变换与定和。以有理数代入检查 Abel 公式、四次幂和及负阶下降阶乘的下端点，以三角和直接累加复核正弦与余弦两行。 |
| Q3 图表 | 重排表 1.1 的 7 项和表 1.2 的 10 项，逐行核对算子、分母条件、上下限及三角函数。 |
| Q4 语言术语 | 统一反差分、不定和、定和、分部求和、移位算子的术语。 |
| Q5 版式与 Q6 复编 | ElegantBook 4.7、XeLaTeX 独立编译。核对 A4、目录、表号和式号，以及章末练习题和小问。 |

- 式 (1.226) 的求和项用 \(r\) 而非 \(k\)，式 (1.238) 第一行的端点系数用 \(x_{n+1}\)。式 (1.249) 的二次项分母为 \((\lambda-1)^2\)，与式 (1.253) 一致。式 (1.268) 的零端点项沿用同一系数 \(1/3\)。
- 定理 1.5 原假设不足以保证级数变换收敛。译校注给出 \(a_k=(-1)^k,\ x=1/2\) 的反例及绝对换序的充分条件。
- 表 1.2 第 5 项补出下端点，因为负阶时该项可以非零。第 9 项把误印的两个余弦改为两个正弦。表 1.1 的分母条件以及第 1.20 题的收敛范围已补明。
- 第 1.1 题补出交圆的一般位置条件，第 1.11 题说明 Taylor 展开的适用性，第 1.16(b) 的求和下标由 \(1\) 改为 \(i\)。

### 第三批 PDF

- [累积译稿（35 页）](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-03/mickens-difference-equations-zh.pdf)。
- 对应源码提交 `e0e7c6c88593b0297aa4a7a142adedc209dc21f2`。远端附件已核对摘要 `sha256:1450a51af1983c8e4d06907382546c7a3202ffa3826dd1960d89855cc7692b7f`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44450936614) 的发现步骤失败，编译步骤跳过。经独立复编的 PDF 已上传至私有预发布。

## 第四批译稿校核

- 第 2 章 §§2.1–2.7 正文已译至原印第 64 页，图 2.4 跨原印第 65–66 页。完成 18 个分节例题和图 2.1–2.4，核对式 (2.1)–(2.122) 及 (2.85)、(2.86) 各自的子式 a、b。
- 核对 Bernoulli 定义差分与幂的展开，修正 \(k^3\) 和 \(k^4\) 展开的常数项。核查变系数递推在零系数下的有限和形式，并说明 Gamma 表达式与原递推式在奇异指标的适用范围。
- 用递推代入核查连分式例 B、Prym 函数级数及右端为多项式时的阶乘幂化简。第 2.7 节几何作法中的水平移线仍给出 \(y_1\)，须再向曲线作竖线得到 \(y_2\)，已按递推关系改正。
- 用 ElegantBook 4.7、XeLaTeX 和 A4 版式复编为 49 页累积译稿。检查了新增页的公式、阶梯图、编号和版面，编译日志无缺字、未解析或重复定义的引用及盒溢出。

### 第四批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-04/mickens-difference-equations-zh.pdf)，SHA-256 为 `95b306eb43f139e03eb2f70e72c6a13ffc968bd8bc737cf93f774fbb1a4b3358`。仓库预发布附件的摘要与本地成品一致。
- [发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-04) 对应源码提交 `4dd6ccc216f6f2ae731f8a28b0333f2cf595bca7`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44453402139) 的 `discover` 作业没有执行步骤记录，结论为失败，`build` 被跳过。预发布附件来自上述本地 XeLaTeX 编译。

## 第五批译稿校核

- 原印第 64–82 页的 §2.8、例 A–E、式 (2.123)–(2.219)、图 2.5–2.11、24 道章末习题及注释与参考文献已译。第 2 章完整。
- 将展开代回函数方程，符号核查式 (2.140) 的二至四阶系数、式 (2.153) 的三阶系数及例 A、D、E 的渐近式。校正 (2.153) 的三阶系数和例 D 式 (2.198) 的末项幂次。
- 例 C 用 \(y_k^2\) 的精确递推核查对数修正项，同时给出余项阶数与负初值情况。例 D 判别正初值大于 1 的收敛轨道，并以 \(y_0=1/2\) 展示可能进入负分支。例 E 按 \(2v_{k+1}=v_k\) 统一解的下标。
- 图 2.5–2.11 按方程用 TikZ 重绘，标示实分支、渐近线或示例迭代，保留原图号。
- ElegantBook 4.7 与 XeLaTeX 的 A4 累积稿为 60 页。核对新增公式、图号及新增页版面，最终日志无缺字、未解析引用、重复锚点与溢出。

### 第五批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-05/mickens-difference-equations-zh.pdf)，SHA-256 为 `769669d817b832d8aadd81320dec861eba814271aca78bbbe8f28471fd31b690`，与发布附件的摘要一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-05) 对应源码提交 `4a9d1a7bd5b283834076e01843109bb6619dc834`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44455711089) 中 `discover` 失败且未记录作业步骤，`build` 被跳过。附件由本地 XeLaTeX 编译并核验。

## 第六批译稿校核

- 原印第 83–104 页 §§3.1–3.5 已译，含式 (3.1)–(3.168)、定理 3.1–3.12 和 12 个分节例题。另译原印第 111–114 页中与已译分节对应的习题 3.1–3.11。
- 定理 3.6 对任意函数的逆命题不成立。译稿保留编号，给出错开支集的两个线性无关序列，并证明对同一齐次方程的解成立的判据。
- 用不同起始指标核查 Casoratian 行列式的递推与符号。核对常数变易法各例的递推残差，重算例 A 的有限和及例 C 的求和端点。
- 从式 (3.121) 独立解出降阶后的一阶方程，订正式 (3.122)–(3.125) 的归一化因子与乘积下标。连分式从比值递推重建，注明遇零时回到原方程。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 77 页 A4 PDF，核查新增公式、定理、习题及版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第六批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-06/mickens-difference-equations-zh.pdf)，SHA-256 为 `44aa45053a69409cb8dac096dac1b1eed2cc6d4c60dd154fed57426b5df8d111`，与发布附件的摘要一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-06) 对应源码提交 `4fd33566515146ae9a70e2f1418ed83b1810867c`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44458586899) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。附件由本地 XeLaTeX 编译并核验。

## 第七批译稿校核

- 对照原印第 105–115、117–127 页，校核 §3.6、习题 3.12–3.14、章末注释与参考文献及 §§4.1–4.2。检查式 (3.169)–(3.218)、(4.1)–(4.90)（含 4.15、4.33 各两条子式）、定理 4.1–4.3 和 15 个例题。
- §3.6 引入逐点乘子，订正相关系数与下标，并写明保证权内积正定、边界值可消去的条件。用有限三对角矩阵验证例 A 的特征值及例 B、C 的离散正弦正交性与归一化。
- §4.2 补足重根组间独立性的论证。订正例 J 的四次方程根并逐一代入验证，例 K 的条件改为保证两特征根互异的条件。
- 使用 ElegantBook 4.7 和 XeLaTeX 编译为 90 页 A4 PDF，逐页查看新增内容。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第七批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-07/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `8c2e7b553ab233ac0a44e6641e279964052d486c10d87ef89129975f186044fe`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-07) 指向编译所用源码提交 `284a3a22ef307f3a1d431777d8cc577305bea40b`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44460692401) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。两册附件均由本地 XeLaTeX 独立编译和核验。

## 第八批译稿校核

- 对照原印第 127–146 页正文及第 160–163 页相关习题和注释，核查式 (4.91)–(4.246)（含 4.131、4.239 各两条子式）、定理 4.4–4.9′、18 个例题和习题 4.1–4.10。
- §4.3 补明 Casoratian 行列式非零的适用区间。§4.5 按各底数的重数选择共振因子，订正例 D 的符号和近似系数，并将重算的特解代入原方程。
- §4.6 核对下降阶乘差分并订正式 (4.200)–(4.201) 的分母，明确算子逆表示选取特解。在例 E 中将原印的 `-7/9` 改为 `-7/18`，并用符号运算核对该例及其余算子法例题的递推残差。
- 使用 ElegantBook 4.7 和 XeLaTeX 编译为 105 页 A4 PDF，检查新增页的定理、公式、习题和版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第八批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-08/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `8b9b42a7f4907507b32e2114c96ff48dc0e5991868d28246bd510b15d0492708`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-08) 指向编译所用源码提交 `fa8d1daf7559b6e3e866040e27293b9d28ae85b2`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44463230687) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。两册附件均由本地 XeLaTeX 编译和核验。

## 第九批译稿校核

- 对照原印第 146–165、167–169 页，核查 §§4.7–4.8、§5.1、定理 4.10–4.18、习题 4.11–4.18、10 个例题和表 4.1。
- 以正负指标移位核对单边变换的初值项。用交错序列说明原印终值定理的条件不足，改用差分绝对可和的条件；最小递推阶数由约分后的 F(z)/z 的分母判定。订正表 4.1 第一行和习题 4.15 的指数。
- 对例 E、F 的部分分式和例 4.8.2、4.8.4 的联立方程做符号代入，订正例 4.8.2 中 v_k 的常数项并补录例 4.8.4 的共振情形。核对第 5 章两个移位算子及原书的带撇号公式。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 116 页 A4 PDF，检查新增页的公式、交叉引用和版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第九批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-09/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `8723c963195c0933b11804cf8f275f1f6f5fffae29940afc57c719a2d87bf774`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-09) 指向编译所用源码提交 `8cd164406a38bf4aa51145bbf8fbe35032eb0174`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44525932116) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。两册附件均由本地 XeLaTeX 编译和核验。

## 第十批译稿校核

- 对照原印第 169–184 页的 §§5.2–5.4 和第 191 页的习题 5.1–5.12。核对公式 (5.16)–(5.151)，其中 (5.128) 分为两个子式。
- 核对移位算子的分解条件、半整数格线上的取值范围及分离解的适用范围。订正式 (5.23)、(5.31) 的幂次和式 (5.92) 的二次项。
- 用符号回代检验代表性递推和格线解，在变量分离法与 Laplace 变换法中补齐 p = q 时的二重根通解。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 128 页 A4 PDF，检查新增页的公式、交叉引用和版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-10/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `258ab881824d77ca72e5b8d37cab00ec2e5cd65ea09684791907a50d7e396f21`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-10) 指向编译所用源码提交 `74e62a91e36e44c19f8b37132eb952743f6cf856`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44528689773) 中 `discover` 失败，未记录作业步骤，`build` 被跳过。两册附件均由本地 XeLaTeX 编译和核验。

## 第十一批译稿校核

- 对照原印第 184–193 页及第 195–196 页，核对 (5.152)–(5.215)、(6.1)–(6.12)、10 个例题及 4 道新增编号习题。将先前录入的习题 5.1–5.12 移到原书对应的第 5 章章末。
- 用多项式精确回代验证 §5.5 例 A–C，并说明多项式逆算子成立的非零常数项条件。例 E 按输入与输出所在的两条格线订正 (5.193)–(5.195)，习题 5.15 按实际递推订正求和式。
- 在 §5.6 例 A、B 中将解代回两条原方程。例 B 的 (5.213) 右端订正为 k+2，(5.215) 的 v 补入常数 −7/9。§6.2 补明非线性齐次方程的乘子可逐步选择及零值分支。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 136 页 A4 PDF，检查新增页的公式、交叉引用和版面。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十一批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-11/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `96b8732ab3aaff8f6a09495c3b72c7f65ed0964f263e49b2e19f474bdeac9434`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-11) 指向编译所用源码提交 `7f95f3ec46670447a3801dd001764a2b74577e1f`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44536566741) 的 `discover` 作业失败，未记录作业步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译和核验。

## 第十二批译稿校核

- 对照原印第 196–212 页，核对 (6.13)–(6.146)，其中 (6.85) 和 (6.86) 各有两个子式。核对 15 个例题、第 6 章 21 道习题及注释。
- 用精确回代检验 Riccati 线性化与二根公式，订正式 (6.37) 分母，列出重根、降阶和原分式分母为零时的适用条件。Clairaut 例题补明逐步分支的解。
- 补明非线性代换的值域、平方根符号与各步选支条件，订正式 (6.105) 的正弦项。偏差分 Riccati 型方程组用齐次坐标幂与逐步归一化比较，核对格线解和退化情形。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 147 页 A4 PDF。逐页查看新增部分，并检查公式、图号及交叉引用。最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十二批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-12/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `c30bcff0393db1f29d0e251dc67607c7a217d205c026ea93dd412c39f34e4e29`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-12) 指向编译所用源码提交 `0ed6aa7ff2ed873953282e7c92cf29335c370396`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44543420043) 的 `discover` 作业失败，未记录作业步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译和核验。

## 第十三批译稿校核

- 对照原印第 213–234 页，核对 (7.1)–(7.148)，其中 (7.17) 有四个子式。核对参考书目、图 7.1–7.3，用精确分数和递推核验循环小数及 Fibonacci 恒等式。
- 通过特征方程、递推和符号展开核对 Chebyshev 多项式的归一化与例题，订正 (7.63)–(7.64)、(7.75)–(7.76)。逐阶核验 Stirling 除法公式及系数，补足比值极限与幂因子的推导。
- 逐步检查 Newton 倒数迭代的精确误差公式及端点、定点、发散初值。补足平方根迭代对正负初值的单调收敛论证。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 160 页 A4 PDF。查看新增页并核对公式、图号和交叉引用，最终日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十三批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-13/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `c9ea0e0ac5882ede57829b406895f11d116f3ef32eeb414692b7bc4fe08587dd`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-13) 指向编译所用源码提交 `61c31f9ee42c21c4e7fec2d2cebca312a8b99322`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44549461740) 的 `discover` 作业失败，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第十四批译稿校核

- 对照原印第 234–250 页，核对式 (7.149)–(7.268) 及其子编号，共 124 个显示公式编号，重绘图 7.4–7.6。
- 依据谐波对差分算子的特征值，代回三次振子的一阶修正，订正式 (7.183) 的双曲余弦为余弦，并明确形式展开所需的非共振条件。
- 以符号求导核验 van der Pol 模型的振幅方程解，将式 (7.215) 写成主阶振幅的极限与相应振荡表达式。用二次复合展开核验乘子为 $-1$ 时的三阶判别式。用 Cayley–Hamilton 定理核对耦合系统的标量递推。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 170 页 A4 PDF。查看全部新增页面，核对公式编号、图号和引用。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十四批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-14/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `3f7d97464ed02e53173a1cc2d81abf849dc300aa2118748900c9542ba083e11a`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-14) 指向编译所用源码提交 `66f2b42ba3c4bb35ae76258011b15fdef0e0a8e7`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44560502012) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件已由本地 XeLaTeX 编译和核验。

## 第十五批译稿校核

- 对照原印第 250–265 页，核对 39 个编号公式、图 7.7–7.14 和 6 条参考资料。精确展开二次迭代，核对正不动点在参数为 3 时的偏差方程及 2 周期乘子。
- 以 100 位十进制精度计算到第 6000 步，核对图 7.10、7.13 的示例周期。对图 7.12 的参数 3.58，最后 1000 步内间隔 16 步的最大绝对差约为 0.1184，译稿按数值观察表述。图 7.11 用 361 个参数重算分岔点云，图 7.14 的两条轨道从给定初值重算。
- 对照 [Li 与 Yorke 的论文](https://doi.org/10.1080/00029890.1975.11994008) 订正周期三定理的下极限条件。由三角恒等式订正式 (7.300)，以帐篷映射的满射区间论证 Logistic 映射在参数为 4 时的初值敏感性。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 178 页 A4 PDF。查看新增页面，核对公式、图号和交叉引用。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十五批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-15/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `35750965e529d7100434bd941e092b1cfc717f3691e3cc264b41605553b96ed4`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-15) 指向编译所用源码提交 `631c079a87ad1f027f1a85ebda4b5e4cfcc4d96e`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44566476677) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。两份发布附件由本地 XeLaTeX 编译并核验。

## 第十六批译稿校核

- 对照原印第 265–288 页，核对 114 个编号公式、图 7.15–7.23 和两节共 24 条参考资料。重算衰减方程的中心差分轨道，图 7.17 采用正文的步长 0.1，并明确启动值恰消去发散模态的例外。
- 图 7.19 从同一启动值重算双精度与 110 位十进制轨道。在步长 0.1 时，第 400 步的高精度值仍近于 1，双精度轨道已出现明显的交替偏差。关于混沌轨道的证明见 [Ushiki 的论文](https://doi.org/10.1016/0167-2789(82)90044-6)。
- 核对非局部 Logistic 格式的闭式解与一致误差估计、式 (7.372) 的指数及迎风格式的网格平移。复核二级反应、溶解递推的不变区间，校验固定端温条件下热格式的正弦模态放大因子。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 191 页 A4 PDF。查看新增页面，核对公式、图表编号与交叉引用。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十六批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-16/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `548806a90c2bdc3815c4f0463730fe9a2dfb6fa633603a7ac9172ba1cae1456c`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-16) 指向编译所用源码提交 `bb29cd56e749c108356cd8f0a57e1378cb410df8`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44574809602) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第十七批译稿校核

- 对照原印第 288–302 页正文及印页 303–304 上的图 7.26，核对 64 个编号公式、表 7.1–7.2 与图 7.24–7.26。用十进制逐行复算两张金额表，按分结算摊还，末期调为 2,638.00 美元以结清本金。
- 从付款递推核对式 (7.427) 的负号，从初值核对式 (7.444)–(7.446) 的谈判系数。用精确有理数逐步代入衰减、等幅及扩张三类递推，核验式 (7.456) 的常数项是均衡价。
- 独立复算 Samuelson 的收入、投资与消费数据，使用模型可确定的最早时点分别开始作图。核对式 (7.477) 在给出 M0、M1 后从 k=0 起递推。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 198 页 A4 PDF。检查新增页面和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十七批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-17/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `03c3eaf817fe1a2621eb64afc4b0b520db11977bcda567bf047f9b1b58eead76`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-17) 指向编译所用源码提交 `7c38a995d13b2501609ce9f055d36b5cddc0ec42`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44579529386) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第十八批译稿校核

- 对照原印第 303–322 页，核对式 (7.486)–(7.559)（含 7.488a、7.488b）及图 7.27–7.33。用初值和平衡方程核实 Richardson 模型，并把离散轨道的退出条件表述为首次出现非正分量。
- 用符号运算验证双曲线、直线及抛物线三个不变量。图 7.27 按式 (7.501)、(7.505) 标出整数步点，图 7.28–7.33 按方程重绘。
- 订正式 (7.537) 中 b/h 的不等号。用对称性和 Logistic 共轭核实式 (7.558)–(7.559) 的上界为 1−F̄⁽¹⁾(h)，并补明临界捕捞量的单侧稳定性和区间端点。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 208 页 A4 PDF。检查新增页面、图注和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十八批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-18/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `22ec4d9e50bad6af591b855ab285fd4e2fb4e434945b2f0cee953de49b0f6f53`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-18) 指向编译所用源码提交 `312d807ab57adaf52cf1b1eac7beeff758780a91`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44582984726) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第十九批译稿校核

- 对照原印第 322–348 页，核对式 (7.560)–(7.667)（原书跳过 7.599，7.629 含 a、b）、图 7.34–7.35、表 7.3–7.4。按前两式补回红细胞递推式 (7.563) 的 f，并由 Jacobian 复算通气反馈及流行波的特征方程。
- 按离散轨道核对简单流行病模型的峰值位置，区分流行波线性化的等幅振荡与非线性稳定性。复算城乡迁移矩阵的总量与偏差模态。
- 用有理数验证破产概率的边界条件和递推式，复算表 7.3 全部 25 个概率及公平游戏的精确期望 0。独立枚举表 7.4 的全部信号串。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 220 页 A4 PDF。核对新增页面、图表和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第十九批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-19/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `b979754ee24004538fa603630a80568e8d57ca93fa616ecb493cea45e6a71390`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-19) 指向编译所用源码提交 `20acb6936f0d4fba564cd1ebaa8676ba4fb7da56`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44588826552) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十批译稿校核

- 对照原印第 348–369、371–376 页，验证习题 7.1–7.177 的编号和章内引用，核对式 (8.1)–(8.50)，含子式 8.5a、8.5b。
- 用二阶 Taylor 多项式核实习题 7.26 的 Newton 修正式，用精确有理数核实习题 7.163 的比较方向。捕食–猎物习题 7.128、接种习题 7.148 和期望局数习题 7.165 的符号或缺项均在正文注明依据。
- 用特征方程验证两个离散分离解及常系数重根项。对带混合偏导的波动方程作符号代入，校正式 (8.46) 的线性项与式 (8.49) 的时间指数。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 234 页 A4 PDF。核对新增页面、数学公式和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-20/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `36365596e3e987f82a64a82f41672eaa61ae0f0ffc40c5988a220010251f6b53`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-20) 指向编译所用源码提交 `c6657e873d189536adda8eca6377574a0020bb69`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44621507552) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十一批译稿校核

- 对照原印第 377–394 页，核对式 (8.51)–(8.202) 及子式，共 160 个公式锚点。
- 将 Gamma 比值代回 Cauchy–Euler 递推和离散 Black–Scholes 稳态方程，核对 Beta 函数递推。用有限乘积和控制收敛补足 Gamma 函数 Euler 乘积的证明。
- 重建 Digamma 求和示例的部分分式并验证相等。核对 Lambert W 的 Taylor 系数与实分支，用代入检查隐式方程的两个实根。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 246 页 A4 PDF。核对新增页面、数学公式和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十一批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-21/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `a851737d463a7f5fab3866c514b3b386e1576c3a7351f2b36e5998ebc5f65a7f`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-21) 指向编译所用源码提交 `6311ea25554a4b5956a82df728eb446b27c40839`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44624885920) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十二批译稿校核

- 对照原印第 394–415 页，核对 180 个公式锚点和表 8.1–8.2。验证第二类 Stirling 数给出的差分算子幂展开，核对差分原函数的周期自由项及有理函数算例。
- 将五个混合方程例题的解代回核验。补出例 A 的共振情形、例 B 的 Clairaut 包络解、例 C 的二重根解，并按初值和原递推校核例 D、E。
- 用平均算子定义核对 Euler 多项式和交错和式，经分部积分恢复 Fourier 展开的反周期、归一化和相位。由对数幂级数验证原书 Euler 数显式公式，复算到 E18。
- 用 ElegantBook 4.7 和 XeLaTeX 编译为 258 页 A4 PDF。核对新增页面、数学公式和跨页位置。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十二批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-22/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `311a78820c44b00b305e5c4a55eff3057eac4a7db686bf45546b2277a472d40c`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-22) 指向编译所用源码提交 `5d73c9e6046a7563bc36e139b4415cdc948c56ae`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44634873969) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十三批译稿校核

- 原著覆盖与术语。对照原印第 415–435 页，核对 §§8.9–8.10 共 19 个小节及 201 个公式锚点。统一平移不变性、尺度不变性、相位函数与第一类完全椭圆积分。
- 数学核对。检查反射方程的退化条件、复合方程定义域、Pexider 族的常值与零解、积分型方程的符号及 D’Alembert 连续解的光滑性。对复合、反射、倒数、中点和积分方程逐式代入。
- 数学核对。对照 Jacobi 函数微分恒等式，区分 cn 与 sn 的方程，按链式法则复核相位变量方程。用正负 Fourier 频率重新推导 Bessel 展开并用多个参数代入核对，订正式 (8.537) 奇谐波的系数符号。
- 排版与构建。对应源码在清洁构建目录经 ElegantBook 4.7 与 XeLaTeX 多轮编译为 271 页 A4 PDF。逐页检查本批译入页面，核对中文、公式、图号与页码。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十三批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-23/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `cba1699f145ba4b937b7a77ff33e3566636bc4827f6fd56c4af0bf00f31a77f7`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-23) 指向编译所用源码提交 `cbea1e8fefb6950298bdfa7b5d9942a8c96289dd`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44641014290) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十四批译稿校核

- 原著覆盖与术语。对照原印第 435–458 页，核对 §8.11 的 8 个小节和 97 个公式编号、文献说明及习题 8.1–8.66。统一精确差分格式、分母函数及非标准有限差分格式。
- 数学核对。用精确流映射检查 Logistic 步进式和输运反应项，区分简谐振子共振取样时的相容初值与一般差分解。用欠阻尼、临界阻尼和过阻尼三个情形的矩阵指数复算式 (8.588)，并核对非线性扩散的有理解族。
- 习题核对。检查原有章节的公式交叉引用，复核习题 8.40(b) 的阶乘、8.46(d) 的行列式下标和 8.62 的分母函数极限。
- 排版与构建。对应源码在清洁构建目录经 ElegantBook 4.7 与 XeLaTeX 多轮编译为 283 页 A4 PDF。逐页检查本批译入页面，核对中文、公式、图号与页码。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十四批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-24/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `3aa1a27c02a474da5efcb8de4f52772d65cddd70ad2fe76d6c2f0cb2284893f4`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-24) 指向编译所用源码提交 `ca7734f68f067b6398c3f34a2b3e8be20ace09d2`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44717298879) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十五批译稿校核

- 原著覆盖与术语。对照原印第 459–479 页，核对第 9 章引言、§§9.1–9.4 及 §9.5 至 §9.5.2 的 178 个公式标号（含带字母的子式编号）。统一分数幂阻尼、保非负格式与离散 Hamilton 函数。
- 数学核对。以符号展开验证 Reluga 矩阵行列式、非负伴随矩阵和总量精确更新。核算分数幂的前三个奇谐波及有限步长的包络衰减，把平均停止时刻与原始差分轨道区分。代入 Lambert W 定义检查 Michaelis–Menten 的流映射及其极限。
- 数学核对。通过 Jacobi 加法公式和数值采样检查两种 Duffing 递推，补正原印时间缩放与正弦加法式。以符号因式分解核查保能量格式、反演对称和高次势能差分，说明转向点情形。
- 排版与构建。对应源码在清洁构建目录经 ElegantBook 4.7 与 XeLaTeX 多轮编译为 298 页 A4 PDF。逐页检查本批译入页面，核对中文、公式、图号与页码。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十五批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-25/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `71fff357f1649c0f9533f622a5922d10e6d7f8db05b7e46f0cad33032b73bf02`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-25) 指向编译所用源码提交 `9dff3bc84ae4da19510d1e7d7a7e5bf7af85b718`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44722386094) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十六批译稿校核

- 原著覆盖与术语。对照原印第 480–514 页、上传 PDF 第 504–538 页，核对 211 个公式标号、习题 9.1–9.43 及 33 条参考文献，统一离散 Euler–Lagrange 方程、辛积分和子方程术语。
- 数学核对。重新推导三种非多项式势能的差商，对终点求导核查 Duffing 型和 Hénon–Heiles 系统的动量，区分辛结构与能量守恒。用链式法则验证 Airy 变换，逐阶回代复核 Schrödinger 型差分方程的渐近系数与组合格式。
- 数学核对。用定常基本解验证变系数与常系数 Black–Scholes 空间格式，计算 Taylor 极限，修正全离散常系数更新中两个含 G1 项的符号，并检验周期网格交替模态的放大因子。本批原书范围无插图、表格。
- 排版与构建。对应源码在清洁构建目录经 ElegantBook 4.7 与 XeLaTeX 多轮编译为 318 页 A4 PDF。逐页检查本批译入页面，核对中文、公式、图号与页码。最终 XeLaTeX 日志无缺字、未解析引用、重复锚点或盒溢出。

### 第二十六批 PDF

- [累积译稿 PDF](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/download/difference-equations-zh-batch-26/mickens-difference-equations-zh.pdf) 的 SHA-256 为 `44fe615943261e14a8fbdc8f0267ece0638665f4b44ab94500ba9f2758862451`，与发布附件一致。
- [预发布标签](https://github.com/jackxiang0329-source/ruoshui_math_tran/releases/tag/difference-equations-zh-batch-26) 指向编译所用源码提交 `f91eee14b2a4f66b2a7c418f67d50a16d2e77db3`。
- [GitHub Actions](https://github.com/jackxiang0329-source/ruoshui_math_tran/actions/runs/44726520061) 的 `discover` 作业失败，未记录步骤，`build` 被跳过。发布附件由本地 XeLaTeX 编译并核验。

## 第二十七批新增内容（2026-11-21）

- 原著范围：印页 515–522 / 上传PDF 539–546，附录 A–H 的全部数学关系与说明。
- 核心勘误：A.2 最后一条三次和差因式分解，B.1 正弦指数分子，C.1 Taylor 展开缺少解析/余项假设，C.3 比值判别缺少绝对值与非零条件，D 简单根指标及 G(ix) 排印差异。
- 数学核验：二项式展开、和差角公式、三角降幂、部分分式重根求导、Vandermonde 行列式的符号、Gamma 延拓区间等按标准恒等式重算。
- 限制：本地增量校阅PDF XeLaTeX 编译通过，但使用临时 ctexbook 入口。仓库 ElegantBook 4.7 全书构建及GitHub Actions 尚未复验，仍属未终审译稿。

第二十七批书目核验：原印 523–526 页的 57 条，分组为16+41。与附录译稿合并为12页 A4 XeLaTeX 增量 ctexbook PDF；无数学证明的出版级终验结论。书目中的作者名、英文题名与出版社按原著保留，断行恢复还应人工复审，仓库 ElegantBook 全书PDF尚未重新编译。


## 第二十八批构建前结构核验（2026-11-21）

- 实际核对 `main.tex` 与 `chapters/chapter-03.tex`：Sturm--Liouville §3.6 由章节内嵌套 `\\input` 接入，未发现该节因入口遗漏而脱离整书。
- 用户提供的原著末尾为 57 条参考文献，没有另行列出的主题索引。当前终审重点为前置信息、数学抽查、语言与 XeLaTeX 全书复编；既有 GitHub Actions 失败，未取得本批新的正式 PDF 通过证据。


## 2026-11-21，第29批：原著图表目录与版次信息
- Q1：原版 PDF 第 19–21 页的图目录 54 条及表目录 9 条建立一一对照，来源页码全部指英文原著印页；另复核丛书编辑与出版/ISBN 信息。
- Q3：完成原著图表标题的目录层面对照，但不是所有 54 幅原图都已视觉逐幅重绘核查，因此本类仍处于进行中。
- Q5/Q6：新增独立 ElegantBook/XeLaTeX 构建工作流并要求 A4、校验和与授权 Release；若 GitHub Actions 未成功，则不得标记整书 PDF 已交付。


### 第29批提交后的实际 CI 状态（2026-11-21）

- 专用工作流运行 `44835686726` 的 Elaydi、Mickens 两个 `compile` 作业均显示 `failure`；GitHub 作业 API 返回 `steps=null`，未提供可解读的编译日志或生成 PDF。通用 `build-pdf.yml` 的发现任务在同一提交亦失败。不能据此判断具体 TeX 编译报错，也不能宣称成功发布。
- 追加独立源结构检查器以逐项检索两书 `\\input` 路径、索引/图表目录计数；另修订工作流构建入口检测和 Release SHA-256 文件名。此类静态检查不能代替 XeLaTeX 实际运行。


### 第30批目录翻译质量检查

- 来源：用户提供的 Mickens 第三版 PDF 第 9–18 页，译录一级节 **71 个**，目录行节号逐章连续；对提取丢失的 §4.6、§7.10、§7.11、§8.10、§8.11 逐项回看原 PDF 后补齐。
- 原著 §2.3/§2.4/§2.6/§8.10 是公式式节标题；中英目录采用可读线性转写，数学上下标以对应正文为准，不把文本抽取自动重构冒充公式终审。
- Q5/Q6：当前 Actions 构建仍需以 PDF 实物和编译日志为验收，不以目录 TeX 新增视为 PDF 成功。


### 第30批完整 PDF 可复现编译后备方案

- 新增 `scripts/build_difference_books.py`：利用仓库既有 ElegantBook 4.7 类文件和 XeLaTeX 复编两书，核验 PDF 完整性、最小页数、A4 页面尺寸及 SHA-256，必要时经明确 `--push` 将两本 PDF 及校验和提交并推送 GitHub。
- 源码构建工具已推送，但当前连接未实际产生完整 PDF；此前 Actions 作业执行步骤为空且状态失败，故不得把后备编译脚本的存在写作 PDF 已发布。


### 第31批参考文献质检（初审；待 PDF 实编）

- 按原著参考文献顺序逐条增加中文题名，源码应有 57 条 `\\item` 与 57 条中文检索译名；保留全部英文原始条目，避免改变学术引文可追溯性。
- 对所有条目的中文题名和数学式做 LaTeX 静态检查（项目脚本），与对原文文献中的拼写、年份、出版社逐字人工终审是两个不同层级，后者尚未完成。
- 已提供 ElegantBook 4.7 的第31批独立书目校阅入口；没有实际成功的 XeLaTeX 作业或 PDF 文件前，不认定 PDF 编译完成。


### 第32批 57 条英文原著参考书目断行复核

- PDF 印页 523–526 核对并恢复 12 个跨行拆分英文单词，特别区分断词 `Dif- ference` 与真实复合出版社名 `Wiley-Interscience`。保留全部引文其他元数据及中文检索译名。
- 已加静态检查禁止类似字母—空格—字母的残留，仍需 XeLaTeX 编译和书目页面视觉校验。


### 第32批可复算数学回归检查

- 在独立 Python 环境用精确有理数和数值残差核查了 **9 组测试**：Elaydi 差分二项式公式 (2.1.1)；Mickens Bernoulli 多项式 §§2.3 的 (2.55)、(2.61)、特解 (2.64)，Gamma 乘积解 (2.72)，Logistic 二周期与乘子 (7.289)、(7.290) 及 \(\mu=3\) 的双迭代展开，Logistic 保正离散格式，以及 Michaelis–Menten 精确递推 (9.70)、(9.78)。
- 本地标准库版 9 个单元测试运行均成功；脚本 `scripts/test_difference_math_batch32.py` 已添加到 ElegantBook 工作流及本地全书编译脚本的前置质检步骤。测试属于抽查与回归，不替代每道习题逐项的严谨证明和全书 PDF 编译视觉验收。


### 第32批数学目录订正

- 依 Mickens 原著目录 §2.4（上传 PDF 前置目录）的大写 \(Y_k\) 和原著正文式 (2.69)–(2.72) 的小写 \(y_k\) 逐项核对，确认目录为单处大小写不一致；英汉对照目录统一写作 \(y_{k+1}=R_k y_k\)，并留下明确译校注。避免保留导致递推未知函数被误读成两个不同量的印误。


## 第33批完整 ElegantBook 实编校阅（2026-11-21）

- 独立 XeLaTeX 三遍及 PDF 实测：**325 页**，全页 A4（595.28 × 841.89 pt），PDF 1.7，字节数 1797586，SHA-256 `de2a121e4a765e4a6f85cde3eafb5fb20b384f8c6cd429ef06ae1260dfef8024`。
- 最终 `main.log` 中未定义交叉引用为 0；字体已嵌入。仍有约 5 处 overfull hbox/vbox 与一处较长的原著图表目录分页警告，后续应进行专项视觉复核。
- PDF 已在独立沙箱编出并以签名临时链接供下载，GitHub 尚无本批完整 PDF 二进制成品；不冒称已发布。


## 第37批：章节并档静态质检（2026-11-21）

- 本书 9 章已合并为每章一份 `chapter-XX.tex`，共保留 14 个 TeX 文件；原来拆分源按 `BEGIN/END` 注释逐块保留，可在 Git 历史恢复。
- 全书 `\\input` 依赖、全部 PNG 图片引用及公式 `\\label` 静态核对未发现缺失或重复；此项不是 XeLaTeX 成品与公式内容终审。
- 下次编译需重点检查 TikZ 图位置、书前目录分页、长公式及章节连续性。旧版独立沙箱的 270/325 页 PDF 属合并前生成，不应作为本次合并后的编译验收依据。

## 2026-12-16 公共排版依赖治理

原 `elegantbook.cls` 改用相对 Git 符号链接 `../../../../vendor/shared-book-assets/elegantbook-36338145.cls`，目标文件 SHA 为 `3633814560a556495f637f70b01be07f93cb12d0`，原类文件字节内容保持一致。独立打包须解引用。未实际复编整书，本项仅为结构治理，不改变既有出版验收结论。
