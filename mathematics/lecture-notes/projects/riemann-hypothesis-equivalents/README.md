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

第五批重点：第081条当时按原书证明中的尺度保留显式约数界，已于严格审校第一轮以原论文解决排印差异；第082条算术谓词的误差及量词；第083条按 Matiyasevich 2020 年原论文式(26)将右端改为 (2n+3)!!/15，修复第三卷定义处的错误，并以精确整数运算验证 n=1..29；第084条指数方程组的双向构造；第085条停机逻辑；加权素数估计、指数平滑和、平方可积性、全纯对数、广义 Laguerre 不等式及压缩 Jensen 多项式。第086条明确为弱谱表述，非独立构造统一谱算子。

## 可复现检查

- 运行 `python3 audit.py`：复核编号、唯一标签、引用目标、环境配对、双向段落数量及第083条前29项。
- 新增仅针对本专题及模板变更触发的 [XeLaTeX 工作流](https://github.com/jackxiang0329-source/ruoshui-math-notes/actions/workflows/rh-equivalents-build.yml)，可检查 PDF 与日志构建产物。工作流已提交，不能在未取得成功运行记录前声称编译通过。
- 远端源文件重新读取验证：100条连续编号、全部标签唯一、交叉引用目标存在、LaTeX begin/end 环境配对正确、正反向各100段、无遗留“证明路线”占位。源码现为91,662字符。

## 严格审校第一轮（2026-12-09）

主稿提交 [2de05df](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/2de05dfb734fcb43e61ce82c20bd34c5db5fa5d8)、[348a87e](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/348a87e2c8964bb46cb2a60ff3b5e128d758408e)；核查脚本 [5d508ff](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/5d508ff69e00e09e3b01df2e6416c13add84e698)。

- 第081条：核对 Nicolas 原论文推论1.2、式(1.10)的常数及阈值，使用式(4.23)--(4.24)的两种正向振荡补齐逆向证明。原书排印差异解决，但显式计算及深层振荡未独立重证。[论文 PDF](https://wwwhomes.uni-bielefeld.de/achim/HCN/hcnHR.pdf)。
- 第070条：补齐无条件 L1 可积性、虚轴 Fubini、边界连续性、Schwarz 反射与恒等定理论证，避免在未知公共收敛带直接相乘；无条件零点自由区域估计仍为引用输入。
- 第062、076、077条：统一用零点局部化引理和平方可和范数连续性构造负值，奇偶正向均由平方和直接推出，避免严格正性与非严格正性的混淆及循环引用。
- 第083条：重核 Matiyasevich 2020 年原论文式(20)--(26)；双阶乘与误差常数保持正确。
- 第016--018条与100条：抽查原书精确阈值及偶阶导数正性出处，保持现有表述。
- 远端主稿结构复读：100连续编号、标签唯一、正反向各100段、行内数学定界符及环境配对、交叉引用和书目键检查通过。
- 另以精确有理/整数算术独立运行有限回归检验：第034条 Farey 1..30（30项）、第035条 Redheffer 1..20（20项）、第083条整数不等式1..29（29项），均通过；对应 Python 检验已加入 audit.py，Python CI 运行尚未确认。有限检验不是无限命题的证明。
- 首批 GitHub Actions 运行仍处于 queued；没有成功编译记录或 PDF 产物视觉审查，不作通过声明。
- 这是第一轮风险导向审校，不是逐条最终认证；后续仍需核查所有引用定理、统一文献格式、完整依赖关系、消除残余数学及排版风险。

## 严格审校第二轮（前50条）

- [修改记录表](review-round-02.md)：28处修改，保留原文、修改后、理由与本轮复核结果。
- [数学推导专项复核表](math-review-001-050.md)：001–050的正反向依赖及无条件预备引理，未将外部引用定理视为已重证。
- [有限检验脚本](audit_finite.py)：Lagarias 5040项、Robin 5040项、10080超丰数10079项，共20159项，以定点整数下界与精确交叉相乘验证。等价整数算法实测通过；Python CI尚待确认。Lagarias最小严格下界余量大于0.317，Robin最小下界余量大于563.52。
- [终检验收清单](acceptance-checklist.md)：未满足全部验收条件，不标为出版定稿。
- 第004条纠正原书引理10.17与定理10.18的高度范围差异，增加 Trudgian 2015 定理1和推论1；第041–042条精确区分对数振荡及素数端点转换；第035条修正非整除时 Möbius 函数未定义问题；第027条补写截断 Perron 误差估计。
- 主稿提交 [2c985b2](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/2c985b2da704d4d32bb3113bff3f2e04b5d80ac3)，当前93174字符；回读确认100条编号、正反向各100段、标签和引用及数学定界符均通过静态检查。
- 实际编译工作流尚排队，051–100的全面逻辑审校及PDF逐页终检未完成。

## 严格审校第三轮（051—100）

- 主稿修订提交 [0404366](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/040436628bbdc38dee73404bfd16fee306085be0)，共42处修改，最新源码96588字符。
- [第三轮修改记录](review-round-03.md)：逐处原文、改后、理由及本轮复核结果。
- [后50条数学复核表](math-review-051-100.md)：与前50条复核表合计覆盖全部100条的方向性逻辑、条件和依赖，尚非独立专家终审。
- 第061条构造零点诱导的L²正交函数；第068–069条用一阶Fourier系数直接控制Mertens函数；第075条在周期子空间构造Mellin连续泛函。均补写反向推导。
- 第063条显式补全任意ε量词（全书基本记号中已有总约定）；第052–054、067、070条补强收敛与解析论证；第083条补全整数到实变量转换；第086条明确弱谱表述；081、096长公式断行。第059条补录Volchkov原论文。
- 远端主稿静态检查：100条连续编号、200段双向论证、100处文献定位、标签及书目键唯一、交叉引用、数学定界符和LaTeX环境全部通过。
- [终检清单](acceptance-checklist.md)已更新。实际构建最新查询：48299779415 queued/无结论。本轮未新增有限算术实验，不重复累计历史检验为新成果。
- 下一阶段：统一全书符号及术语、逐项原始文献与外部定理审校、实际XeLaTeX编译和PDF逐页视觉终检。尚未满足出版级最终验收。

## 严格审校第四轮

- [第四轮修改记录](review-round-04.md)：统一100处证明标题、100处正式引文，集中基本记号，修正075及081书目卷年和卷号，参考文献7→23项，11处数学标题增加PDF书签备用文本；保留原书及原论文的适用边界。
- [方向依赖审校](dependency-review.md)、[机器可读登记图](proof-dependencies.json)、[检查脚本](audit_dependencies.py)：200方向节点、111登记边无环，17项辅助输入另列。等价算法实测通过；不代表全部数学依赖认证。
- 主稿 [2b7c6d8](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/2b7c6d80708d3d5ea4fa1721616d7fd694e38944)，100918字符；远端回读静态检查通过。
- [验收清单](acceptance-checklist.md)更新；构建流程已包含方向依赖检查，当前查询 48301095317 queued/无结论。尚无成功编译及PDF逐页终检，不能发布为出版定稿。

## 严格审校第五轮

- [第五轮修改与检验证书](review-round-05.md)：第048条完整补写全倍数、小除因子及有限候选证明，纠正1、2的集合定义；新增046、048、080原始文献，核对064参数范围及082、084中间推导。
- [严格整数检验](audit_finite.py)扩大Robin区间至35280，新增25200项严格不等式、5038项双侧分类、23项左丰性排除、26项11r比较及3项常数界，共30290项；等价整数算法实测通过，Python CI尚待确认。
- 主稿 [0f4cff6](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/0f4cff6e10683178274e60720a8751d892e3debc)，103053字符、26项书目；远端结构回读通过。
- 最新构建：48302023826 queued/无结论；[终检清单](acceptance-checklist.md)更新。仍未取得实际成功编译及逐页PDF证据，深层外部定理全文终审也未结束。

## 严格审校第六轮

- [第六轮记录](review-round-06.md)与[10处数学修改对照](math-review-round-06.md)：按II引理11.2完整重构零点局部化辅助证明、补齐Weil二次型连续性与四点互异性，严格说明Nicolas相位回归。
- [Nicolas有限证书](audit_nicolas.py)：p≤100000共9592个素数连乘数，19182项非平凡上下界比较实测通过；完整p≤10^9区间及043阈值仍未认证。
- 主稿 [cb09a48](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/cb09a48dc99321e7d2a38ed27f2c8017029314c7)，104731字符。远端结构回读及登记图无环检查通过。
- 真实构建运行48302271675失败、日志404、无产物；已拆分audit与compile，并新增日志保留，新工作流查询48303485446 completed/failure。出版终检未通过。

## 严格审校第七轮

- [第七轮记录](review-round-07.md)：041–045共9处修订，展开I引理5.26的无条件一般整数比较，修正045端点条件，明确043阈值附近及剩余范围。
- [Nicolas证书](audit_nicolas.py)：实际Python运行通过，p≤2000000，148933个连乘数；新增455985项比较操作（不重计上轮两组已检比较，逻辑相关的检查不视为独立证据）。120569≤k≤148933的28365项严格通过，前一项超过常数界；未覆盖p≤10^9全范围。
- 主稿 [b2c7301](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/b2c73010e88e5031b5f688234811c28874a818c7)，105913字符，远端静态回读通过。
- 新构建独立执行audit和compile，最新查询48307302757 completed/failure；compile:failure，audit:failure，没有成功PDF证据；出版级最终验收仍未通过。

## 严格审校第八轮

- [第八轮记录](review-round-08.md)：重构023、025、026的有限与条件尾部证明，核对024原始依据，其他高风险抽查未认证。
- [对数积分证书](audit_log_integral.py)：实际Python执行通过、远端全文指纹一致；1272项新增分组比较操作，覆盖x≤10000有限最大值及局部下界。III引理1.13内部证明与大区间仍外引。
- 主稿 [0164136](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/0164136f9dd1c99988d99d7db2bbc297488321a4)，106914字符；远端静态检查通过。辅助输入分列后登记图200节点、111边、19辅助输入，无环检查通过。
- 构建48308286306失败且日志404；新增无检出运行器探针，查询48308601329 completed/failure；runner_probe:failure，audit:failure，compile:failure。未取得成功PDF，出版级终检不通过。

## 审核状态

- 100 个连续编号、100 个唯一标签、100 处文献定位、100 处双向证明扩写、100 处正向段落、100 处反向段落：已通过远端源码结构核查。
- 第 084 条已按第三卷印刷页 431–433 的定理 11.2 核对整数指数方程组。
- 复杂定理的完整证明重写、外部独立审查、实际 XeLaTeX 构建及 PDF 视觉检查尚未完成，不将结构检查等同于编译或数学认证。
- 未收入单重零点附加假设、单向推论、GRH 专有命题；同族判据不主张相互独立。

## 正式书稿编排与封面

- 全书改为13个主题章节，保留001–100的固定判据编号、原有公式标签、26项书目及200段双向证明；新增完整前言、术语对照表、100条可点击的编号索引。
- `book-style.tex` 采用 ElegantBook 4.7 上的独立排版配置：A4、11pt、单栏目录、青墨色标题、可分页命题框、统一页眉页脚；纯 TikZ 封面仅保留书名、副标题、署名，使用临界带示意作为视觉元素，不表示实测零点。
- 封面署名及卷首至卷末的浅色背景水印统一为“三千弱水杂谈”，封面无叠加水印。正文清除阶段性开发措辞，保留引用定理、适用条件和有限证书范围；少见术语附英文及定义。
- `chapter-plan.json` 与 `audit.py` 对主题章序及永久编号进行检查。远端回读通过13章、100个唯一编号、100个命题框、100个索引链接、正反向各100段、引用键及环境配对等静态检查；未发现规定的草稿标记。
- 主稿提交 [49a63c1](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/49a63c1775a8575f5d541a744ed782d9d4920070)，样式提交 [ef48741](https://github.com/jackxiang0329-source/ruoshui-math-notes/commit/ef48741cef2e68039ad02bedde1df52105a5d6dc)。构建运行48311031752失败，尚无可验证PDF。封面实际效果、目录页码、公式溢出、水印浓淡和全书排版仍须编译后逐页核对。此轮为书稿体例修订，不等于数学终审或出版验收通过。

## ElegantBook 正文与封面修订

- 主稿实际编译三轮成功，77页A4；前言仅一页。改用原生蓝色章节与正文风格，无浅绿色命题框；封面采用白底深蓝文字与极简线条，水印为4%浅灰“三千弱水杂谈”。
- 13章、100条等价形式按阅读顺序连续显示001–100；正文引用、目录和编号索引同步。历史审校编号及内部标签保持原样，见 `number-map.json`，此前审校记录所列数字为历史编号。
- 已核验100条PDF书签按序排列，26项书目保留；修复长公式及索引溢出，最后编译日志无Overfull、未定义引用或重复锚点警告。
- 与实际编译源文件一致的Git对象哈希：main.tex `15bddea642caf844998a1e699da5f10f9f566b29`，book-style.tex `301f51ac510878d97215f3caec05adf760945b7a`。编译使用局部兼容性调整的原ElegantBook模板，未修改共享模板；数学终审仍未全部通过。

## 167年历史前言版（2026年12月9日）

前言由一页扩展为五页，八节系统梳理1859年前史、1859—2026年研究里程碑及2026年形式化证明与学术认定的区别。主稿提交 `458878ae5d01fba953a0d2e341f023e5a138ced7`；三轮XeLaTeX编译成功，全文81页，100条连续PDF书签和26项原有书目保持不变。与上版对比确认正文提取文本一致；编译日志无Overfull或未定义引用警告。前言的历史综述以主要里程碑为限，不声称穷尽全部研究论文。

## 最新编译源码与复现方法（2026年12月10日）

81页历史前言版的全部编译输入已提交至 `main`。主稿、封面样式和公共模板原始 Git blob 分别为 `c73d586aee7f9c03d0eeb5163ca29039fe4c1ba3`、`421a93c0ec72ccd5671575d8712622460ed03f21`、`53b8cc06cca83a24c131ea1f5b35b804d2ce3ca2`。

在安装 XeLaTeX、TeX Live 中文及扩展宏包、Noto CJK 字体后，从仓库根目录执行：

```bash
cd projects/riemann-hypothesis-equivalents
python3 audit.py
python3 audit_dependencies.py
python3 compile_book.py
```

编译程序只在临时目录处理 ElegantBook 默认 biblatex 与手写参考文献的兼容性问题，不修改公共模板。执行三轮 XeLaTeX，输出 `main.pdf`、`main.log`，并在 `build-diagnostics/` 留存三轮日志与源码哈希清单。自动构建已改为调用同一入口。

本次使用从 GitHub 读取且逐文件核验哈希的源码实际执行上述三条命令，均通过。生成81页 A4 PDF，标题正确，100个判据书签连续；与上一版81页 PDF 逐页提取的文字完全一致。末轮日志未出现 Overfull、未定义引用、重复链接锚点或缺字警告。PDF 字节哈希可能随编译环境和日期变化，不以二进制相同为复编条件。上述证据为临时环境本次实测，GitHub Actions 运行结果另行核验；未宣称全书数学终审完成。
