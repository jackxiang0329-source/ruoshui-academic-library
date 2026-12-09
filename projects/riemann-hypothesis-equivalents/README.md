# 黎曼猜想的等价形式精选（100 条）

中文原创研究讲义，复用仓库的 ElegantBook 4.7 模板。主稿：[main.tex](main.tex)。

| 判据编号 | 主题 | 条数 |
| --- | --- | ---: |
| 001–011 | 零点、整函数与复分析 | 11 |
| 012–026 | 素数分布与显式误差 | 15 |
| 027–038 | 算术抵消与离散结构 | 12 |
| 039–051 | 约数不等式与极值数列 | 13 |
| 052–066 | 级数、逼近、积分及热流 | 15 |
| 067–100 | 现代判据及进一步的独立等价表达 | 34 |
| 合计 | | 100 |

每条包含命题、文献定位、双向证明及引用边界。书目基于 Broughan 三卷（2017、2017、2024），保留原定理的量词及条件；独立推论与同族表达明确说明。不是原书逐字翻译，也不声称是 RH 的证明。

## 编译

在本目录中使用仓库已有模板，建议完整 TeX Live、XeLaTeX 及 Noto CJK 或 Fandol 字体。

```sh
TEXINPUTS='.:../../templates/elegantbook//:' latexmk -xelatex -bibtex- -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

## 五批重构进度

| 批次 | 范围 | 状态 |
| --- | --- | --- |
| 1 | 001–020 | 双向证明扩写已提交，含经典定理外部引用 |
| 2 | 021–040 | 双向证明扩写已提交，含经典定理外部引用 |
| 3 | 041–060 | 双向证明扩写已提交，含经典定理外部引用 |
| 4 | 061–080 | 双向证明扩写已提交，含经典定理外部引用 |
| 5 | 081–100 | 双向证明扩写已提交；结构总复核通过 |

第一批修订提交：[40f0b6d](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/40f0b6dd6f73d383fdaac4b181cfc3c959af4b47)。
第一批重点修正 Dixon–Spira 的区域为开半临界带，补充成对 Hadamard 乘积、Jensen 多项式局部一致极限、素数幂差值、Abel 求和与 Mellin 解析延拓证明。Speiser、Schoenfeld、Jensen、Landau 振荡等经典结果仍作为引用输入；未宣称独立重证。该批记录为历史阶段。尚无实际 XeLaTeX 编译结果。

第二批修订提交：[5f70df4](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5f70df452c09e8bfcc2074e909f950129d0c616c)。

第二批重点：核对 Nicolas 原论文定理1.1及推论1.1，明确归一化上界需要 Robin 正向振荡（第三卷定理1.16仅展开负向）；补写 Möbius/Liouville 反演、Dirichlet 级数与尾和的 Abel 求和、Farey 平方偏差的精确积分恒等式、Redheffer 行列式及整除图的常数项、Shapiro 整数积定义和显式积分界、Robin 与 Lagarias 的定量超额关系。原论文、显式有限区间计算及 Littlewood 倒数估计等引用输入未独立重证。前40条各有正反向证明段落；尚无实际 XeLaTeX 编译结果。

第三批修订提交：[fbf0cd2](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/fbf0cd272b21ec38b2ec83f0bfb36a2b440938d9)。

第三批重点：核对 Nicolas 第二定理的四种形式及反向双向振荡，补齐超丰数最小反例与有限区间依赖、极丰数纪录值逻辑、对称群阶数的组合表达；给出 Riesz 与 Hardy–Littlewood 级数的 Abel/Mellin 推导、Nyman 常数逼近的伸缩不变性、Báez-Duarte 正半轴与约束版本的联系、Li 生成函数和 Pringsheim 论证、Balazard–Saias–Yor 积分的正项分解、Volchkov 分部积分符号、Salem 核 Fourier 变换和右半临界带限制。原书显式数值核验、部分深层定理及原始轮廓积分证明尚未独立重证。该批结束时累计60条有双向扩写。尚无实际 XeLaTeX 编译结果。

第四批修订提交：[5045caf](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5045caf3b641b7f342c2f97e4a6526f9af55bce0)。

第四批重点：Levinson 完备性与量词、Weil 二次型收敛及奇偶局部化、Verjovsky 测度的 Mellin 留数、Hildebrand 统一参数范围、de Bruijn–Newman 常数归一化、Bagchi 回归时刻密度及 Rouché 论证、离散 Riesz 数列的 Newton 展开、分圆多项式 Fourier 平方均值、Báez-Duarte 卷积及指数核、Bagchi 加权序列等距映射、Poisson–Jensen 零点贡献与复对数割线积分。Levinson、Hildebrand、Habsieger、一般卷积反向、热流阈值及部分深层积分定理仍依赖外部文献，未独立重证。该批结束时累计80条完成双向证明扩写；尚无实际 XeLaTeX 编译或全书独立审查结果。

第五批修订提交：[4d036d5](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/4d036d5a4a237bc1993c417b11377f83628608df)。

第五批重点：第081条按原书证明中的尺度保留显式约数界，印刷差异待专家复核；第082条算术谓词的误差及量词；第083条按 Matiyasevich 2020 年原论文式(26)将右端改为 (2n+3)!!/15，修复第三卷定义处的错误，并以精确整数运算验证 n=1..29；第084条指数方程组的双向构造；第085条停机逻辑；加权素数估计、指数平滑和、平方可积性、全纯对数、广义 Laguerre 不等式及压缩 Jensen 多项式。第086条明确为弱谱表述，非独立构造统一谱算子。

## 可复现检查

- 运行 `python3 audit.py`：复核编号、唯一标签、引用目标、环境配对、双向段落数量及第083条前29项。
- 新增仅针对本专题及模板变更触发的 [XeLaTeX 工作流](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/workflows/rh-equivalents-build.yml)，可检查 PDF 与日志构建产物。工作流已提交，不能在未取得成功运行记录前声称编译通过。
- 远端源文件重新读取验证：100条连续编号、全部标签唯一、交叉引用目标存在、LaTeX begin/end 环境配对正确、正反向各100段、无遗留“证明路线”占位。源码约90,350字符。

## 审核状态

- 100 个连续编号、100 个唯一标签、100 处文献定位、100 处双向证明扩写、100 处正向段落、100 处反向段落：已通过远端源码结构核查。
- 第 084 条已按第三卷印刷页 431–433 的定理 11.2 核对整数指数方程组。
- 复杂定理的完整证明重写、外部独立审查、实际 XeLaTeX 构建及 PDF 视觉检查尚未完成，不将结构检查等同于编译或数学认证。
- 未收入单重零点附加假设、单向推论、GRH 专有命题；同族判据不主张相互独立。
