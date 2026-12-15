# 《应用代数》八轮质检遗留问题：五次实际修复台账

开始日期：2026-10-25；只修改 GitHub main 上的编译与QA源码，不交付本地PDF/ZIP。

八轮审校台账覆盖原著376个物理页，并不代表所有正文缺陷和可运行程序均已修复，更不代表完整中文版PDF已通过构建、视觉和独立复编。本台账单独追踪八轮发现但当时只写在译注中的问题、未同步的源稿代码与未执行的验收步骤。

## 分五次关闭

| 次数 | 工作范围 | 当前状态 |
|---|---|---|
| 1/5 | 附录A GAP程序、缺失函数脚本、字符编码输入边界 | 正式源码已提交；GAP执行需有解释器的环境复验 |
| 2/5 | 定义/定理/证明条件及题干—答案跨章同步：Shamir、线性秘密共享、译码、复杂度、RS | **已直接修订5份正式章节源码并增加独立数学回归；远端CI/成品PDF验收未通过** |
| 3/5 | 数值题与矩阵：ElGamal星号题规范剩余元与解密、错误2-IPP指纹码的正式反例、Golay系统码证明；BCH/Huffman/Fitingof回归 | **已修订3份数学TeX、入库专项数据回归；远端CI与出版级编译仍未验收** |
| 4/5 | 原著页码目录与正文章名、严格三列双语术语CSV、最近邻/似然索引、书内过程性译注、章节+TikZ递归检查器 | **已直接修订正式TeX、CSV及源级QA并纳入工作流；完整版XeLaTeX/PDF视觉仍待第5次实际验收** |
| 5/5 | 出版验收工具链、中文版自动目录、两份洁净三轮编译及PDF核验；GitHub Actions重试及阻塞登记 | **第五次已实施源码修订和三轮XeLaTeX目录小样实测；全书QA/GAP/整书PDF/独立复编仍因私库下载与运行器问题未通过，必须保留阻塞** |

## 第1次已经实改的未修正文问题

**GAP-01：内置操作名冲突。** chapters/ch9_4_3.tex原用GAP内置List作为变量List:=Elements(F)，其只读全局操作不能重新赋值。现改fieldElems:=Elements(F)，并将循环Int(List[i])同步改成Int(fieldElems[i])；数学表的内容不变。

**GAP-02：未附带的外部辅助文件。** chapters/ch9_2_3.tex原代码用Read读取LettertoNumber和NumbertoLetter，但仓库未提供原作者的对应文件。现提交gap/letter_number.g（含LtoN、NtoL、LtoN1、NtoL1、CNtoL1），正式示例改成Read("gap/letter_number.g")，从书籍目录可加载。脚本末有正反映射和A—Z的自检。

**GAP-03：两位编码无效输入静默映射。** 原NtoL1对任意整数按模26回绕，CNtoL1缺少正整数和每两位11—36范围的输入约束。现正式TeX代码与同仓库GAP辅助代码采用一致的显式区间检验，非法输入报错，避免静默得到错误字母；保留对通用密文流还需长度帧的注意事项。

**新测试。** qa/verify_remediation_gap_round1.py已进入.github/workflows/build-pdf.yml。静态检查GAP源码、26字母映射和合法两位完整示例。若存在GAP解释器，还实跑Read和函数自检；若缺少GAP，明确打印SKIP，不能记作GAP已经运行成功。

## 共同验收保留项

先前GitHub Actions的discover/catalog作业在runner和steps均不存在时失败，不应臆断是Python或XeLaTeX源代码错误；新提交需再次核查运行实际状态。完整中文PDF三轮XeLaTeX、逐页实景数学/图像/标点检查、参考文献/索引链接、洁净源码复编目前尚无成功验收报告。

既有数学原著勘误M001—M206不因这次修译稿程序而增加M编号。原著明确Omitted的答案不是遗漏译文，除非原书确有答而本译稿丢失；后续对其核对，不伪造原书答案。


## 第2/5次：数学定义、定理和证明的正文级补修（2026-10-25）

本轮对八轮审校中已发现却仍留在注释内的前提，以及修订后仍不足以支撑结论的正式表述，逐项移动到数学正文、正式证明和定理适用域。修复发生在以下5份原有LaTeX章节，**不是只给QA加说明**。先前M001—M206原著错误号不重复增加；此轮还包含译稿自身数学严谨性补修。

### 已直接写回正文的事项

- **MATH-01，`chapters/ch6_1_2.tex`，Shamir门限方案**：此前只有译注指出编号取值`p>n`，却在算法正文只写“取足够大的素数”。正式叙述现明确素数`p>n`及整数秘密`0≤s<p`，随机项`t_1,...,t_{k-1}`相互独立并均匀分布；对`r<k`个份额，新增范德蒙德行秩`r`和每个秘密恰有`p^(k−1−r)`组相容系数的完整证明。消除原来仅以“存在某多项式”便直接推出完美保密的逻辑断层。
- **MATH-02，`chapters/ch6_2_2.tex`，一般线性秘密共享**：定理6.2.2原来仅写“随机选择”系数向量，条件均匀性和预先给定秘密的仿射超平面选择只在注释中。现在正式算法主体写出全域均匀抽样，和`h0·t=s`的条件均匀抽样两个场景；本节例6.2.5的`-1`与`1`区分需要奇特征，将“足够大的素数域”明确为奇素数`p≥3`。
- **MATH-03，`chapters/ch7_1_2.tex`，最大似然解码**：原定义把“最近邻”无条件叫最大似然，实际需假设信道各位独立、二元对称、翻转概率`0≤ε<1/2`。现在用正式定义和条件概率公式区分最近邻、最大似然与最大后验；后者另需先验码字等可能。输出“错误”与强制最近邻也明确区分。
- **MATH-04，`chapters/ch2_3_2.tex`，数论算法复杂度**：旧正文用`f(n)=N−1≈2^n−1`混淆单个整数N所需模乘和相同二进制位数n对应的最坏情形。现在给出精确`T_1(n)=max(N−1)=2^n−2=Θ(2^n)`；推论2.3.1明确本处证明的是`O(n)`上界，未仅凭大O证明相应Θ下界。
- **MATH-05，`chapters/ch7_2_2.tex`，RS取值码/Singleton界**：原取值码假定n≤q−1但未限制消息维数，导致k>n时可出现非零多项式在全部n个坐标都取0、编码不单射。正式取值码参数改`1≤k≤n≤q−1`，在证明文字给出非零根多项式`∏(x−β_i)`的精确反例。Singleton界对通常非零维线性码写明`1≤m≤n`，不把零维边界混入最小非零码字重量论证。

### 本轮独立有限数学核验与回归代码

新增`qa/verify_remediation_math_round2.py`，已接入`.github/workflows/build-pdf.yml`的Slinko门禁。独立标准库穷举复算：GF(5)/GF(7)上Shamir 64个非授权联盟情形，2912类份额观测，对每个秘密的原像计数都等于`p^(k−1−r)`；二元对称信道0.05/0.2/0.49误码率下最近邻与最大似然一致，并给出不均匀先验下最大后验可以不同的构造；对位长1—12检验逐次模乘最坏次数`2^n−2`；240×240=57600组Euclidean算法输入核查上界；GF(5)/GF(7)中24种RS取值码参数、总计7032个码字全枚举并核验距离`n−k+1`，另给出k=n+1时非单射反例。

对GitHub最终源码已回读核实关键TeX锚点和数学公式，修正了测试脚本初稿中LaTeX单反斜杠匹配误写两次反斜杠的问题。**以上算术独立复核与源码静态断言不能替代完整脚本在GitHub Actions上的成功运行，也不能称为完整版中文PDF已经编译或逐页视觉验收通过。**

### 保留并进入第3次的事项

第3次专门检查未改完的算术数值、书末答案、有限域幂表、BCH/Golay矩阵、原印ElGamal数据与指纹/压缩例子；既有“原书明确省略作答”的题目不擅自编造答案。第4次处理中文术语、图像排版源和索引；第5次以真实工具链/CI/全书PDF洁净复编证据收口。第1次GAP解释器实跑尚无PASS；本次也没有新增本地PDF/ZIP交付。

### 第2次提交后的真实远端执行证据

- [Build changed math books #40182809823](https://github.com/jackxiang0329-source/math_tran/actions/runs/40182809823)：discover作业在runner=null、steps=null的情况下直接failure，依赖的build作业skipped。新回归脚本虽然已入工作流，本次**没有实际运行**它，不能记作CI PASS，亦没有执行XeLaTeX。
- [Check book catalog #40183012909](https://github.com/jackxiang0329-source/math_tran/actions/runs/40183012909)：catalog作业failure，但无runner与步骤，不能将其简单判为目录数据脚本存在逻辑错误。已分别从GitHub回读确认5个数学源文件、专项Python回归与工作流入口存在，并完成关键公式和文字锚点的静态核查。
- 独立标准库数值复核确实执行的范围：GF5/GF7 Shamir共64个未授权联盟、2912种观测模式；GF5/GF7的24组RS参数7032个码字；57600组欧几里得输入；BSC非均匀码字先验下ML/MAP分离实例。独立有限演算不等于完整Python专项回归或CI全套运行成功。


## 第3/5次：数值、有限域/矩阵、密文、指纹与压缩题解（2026-10-25）

原则：前八轮数学错误不再重复编新M号；若原著数据可解释为非规范剩余代表元，不以主观推断擅改原印数字；对确实错误的数学例子不继续在正式正文中暗示正确。优先修源码内可被严格独立整数算术验证的缺陷。

### 本轮已经直接修入正式LaTeX的事项

- **DATA-01｜`chapters/ch4_3.tex`，ElGamal星号题3（原著M068）**：原题模数`p=112211293740262525327`，四组密文第二分量均远大于p，前稿仅译注怀疑。现保留作者全部四组原始数据，在数学正文补出规范化的四个第二分量`90821926899215064920`、`25353549035696229105`、`74650552054684204136`、`46138243617784248021`。独立求离散对数`k_B=39337370770196487501`，直接验证`3^k_B≡2014 mod p`；四组模幂解密得到明文整数`11221129374026252528`、`40352528191321394019`、`40212415334018192338`、`401825281130192538`。依据题目A=11…Z=36及标点37—40逐两位译出`ALAS, POOR YORICK! I KNEW HIM. HORATIO.`，末组为九个字符。**可确认原大整数模约化后仍然是相容密文，不能直接判为坏数据**。答案明确标作译校独立补证、非原书第11章附的作者答案。
- **DATA-02｜`chapters/ch7_3_3.tex`，指纹码例7.3.6（原著M101）**：前稿将“原印表存在重复行、实际最小距离2、不是2-IPP”的重要数学纠错仅藏在译注；正文仍只说原书声称。现在在正式教材正文明确反证：`c12=c13`（15行仅14个不同码字），`d(c6,c7)=2`而非4。后代`u=(2,1,1,4,3)`可同时由不相交的`{c1,c6}`及`{c7,c9}`二人联盟产生，故违反2-IPP的共同亲本要求。保留原印表作为错误数据的教学反例，指向正确的GF17 RS(4,16)理论构造；未据猜想捏造某一行替换值。
- **DATA-03｜`chapters/ch11_7_1_4.tex`，Golay(12,24)习题2**：此前答案只说原书“直接观察”并笼统援引单位子矩阵，没有验证书中指定坐标。现在写出正式证明：教材12×24生成矩阵的前12位为I12，故G=[I12|A]，每个消息行向量a的码字为(a,aA)，正好满足系统码定义7.1.9；并明确这依赖本书坐标顺序。

### 独立有限算术与新增门禁

`qa/verify_remediation_data_round3.py`（纯Python标准库）已新增到`.github/workflows/build-pdf.yml`的Slinko数学门禁：直接读取书稿中原印ElGamal密文、15行指纹码表和Golay的12×24二进制矩阵；核对规范剩余代表、4组密码明文/英语标点和私钥指数；指纹14个不同码字中91个无序不同码字对的距离分布为`2:1、3:2、4:84、5:4`，且构造共同后代的两组亲本不相交；Golay全部4096个码字重量分布`0:1、8:759、12:2576、16:759、24:1`。此外独立推导BCH(5,15)的生成多项式、检验全部32码字的最小距离7；三元BCH(4,8)的81码字最小距离4；三元H2的12个不同非零单错伴随式、系统生成矩阵的9个正交行对；Fitingof长度15的两个编码序数30与183。上述数值采用直接整数/有限域运算交叉核查，代码留在仓库供完整运行。

**真实验收边界**：当前只保证源码已提交、部分独立有限算术已运行并记录；不将新增的整份Python文件误说成已由远端Actions成功执行，更不宣称全书中文版PDF已编译及逐页视觉验收。第4次处理中文、术语、图/表排版残留和索引；第5次处理CI、全部专项脚本真实执行、三轮XeLaTeX和独立洁净复编。没有创建或交付本地PDF/ZIP。

### 第3/5次源码数据的实际独立读取与远端Actions状态（2026-10-25）

- 已直接从GitHub的`chapters/ch4_3.tex`抓取**四组原印密文的全部8个坐标整数**，按精确BigInt模幂与扩展欧几里得乘法逆元解密，得到四个规范化第二坐标及英文原文`ALAS, POOR YORICK! I KNEW HIM. HORATIO.`；不是只核对硬编码答案。
- 已直接从`chapters/ch7_3_3.tex`解析15行原著五元指纹，确认实际14个不同码字；91个无序不同码字对的汉明距离分布精确为`2:1,3:2,4:84,5:4`；确认书稿新增的反例确实显示无共同亲本。
- 已直接从`chapters/ch7_1_4.tex`解析12条24位二元Golay生成行，穷举4096个码字；重量分布为`0:1,8:759,12:2576,16:759,24:1`。相应系统码证明已写回书末解答。
- [Build changed math books #40184085720](https://github.com/jackxiang0329-source/math_tran/actions/runs/40184085720)：discover作业failure、runner=null、steps=null，build skipped；新增`verify_remediation_data_round3.py`没有在此次远端job中实际运行，不得标记CI PASS。
- [Check book catalog #40184283785](https://github.com/jackxiang0329-source/math_tran/actions/runs/40184283785)：catalog作业failure、runner=null、steps=null。不能把没有执行步骤的失败简单归咎于目录脚本或本书数学问题。XeLaTeX/PDF视觉及洁净复编仍未验收。


## 第4/5次：术语、源图、索引、中文行文和LaTeX结构（2026-10-25）

本轮修订的是影响最终书稿阅读和能否被质检器正确接受的实际缺陷；不是只重写台账。明确区分发布文字与工程内的QA追踪文字，保留原著页码性质的索引不伪装成动态中文页码。

### 已在正式源文件完成的修订

- **EDIT-01｜`qa/verify_complete_source.py`真实假失败问题。** 原检查器递归遍历`main.tex`及二级input（章节+5个独立TikZ图），却将其总数与仅`chapters/*.tex`章节数量比较，存在176个合法被引文件对171个章节文件的误拒绝。现拆分`CHAPTER_DIR`和`FIGURE_DIR`，分别检查未引用章节与未引用插图，比较合集`all_chapter_tex|all_figure_tex`的准确总数，并在结果中分别报告章节/插图数量。另禁止跳转到未知目录源文件，不再把正常独立插图误记为异常。
- **EDIT-02｜`chapters/prelims.tex`原书页码目录。** 原目录仍沿用早期译稿的6处旧标题，与现有实际章节不一致。已逐项同步：6.1.2 Shamir门限方案、7.1.4矩阵编码技术、7.3.1数字指纹的基础、7.3.2防诬陷码、7.3.3具有可识别亲本性质的码、8.1.3 Huffman最优码。原书印刷页码没有更动，仍清楚区别于中文重排页码。
- **EDIT-03｜`TERMS.csv`格式与含义。** 233条原始术语记录存在3条重复英文词条（One-Time Pad、Affine Cryptosystem、Digital Signature）、7行只有2列、另2行备注中的字面逗号未经引号保护造成严格CSV多列。已移除重复并合并有价值备注，补齐空备注字段，将含逗号的备注加合法双引号，成为**230条互不重复、全部3列的合法UTF-8 CSV**。最大似然定义备注改成二元对称信道各位独立、翻转概率小于1/2时才等价于最近邻，最大后验另需码字先验假设。
- **EDIT-04｜`chapters/index_zh_code.tex`英汉索引。** 修正第2次已正式区分最近邻和最大似然、但书末索引仍只有后者的前后不一致：新增`最近邻解码 (Nearest-neighbour decoding)`的原著印刷页196词条，索引现为**305个中文/英文主题词条**。母索引仍以可点章节标题跳转，条目数字明确为原著印刷页，不能冒充中文版准确页面位置。
- **EDIT-05｜出版正文过程性残留。** `chapters/ch7_3_3.tex`曾把“先前译稿……本次将……”这样的工程修订过程写入书内脚注，现改为仅说明原著错误表格的数学证据；该节还将无信道模型的`最大似然`追踪说法换成`最近邻`（二者不可无条件混称）。`chapters/ch11_3_4_2.tex`删去“本轮另行实现……”一类过程叙述，保留椭圆曲线密文的可逐点计算结论。

### 插图/索引与自动守护

现有5幅独立可编辑TikZ图分别位于`figures/{elliptic_types,elliptic_addition,binary_symmetric_channel,prefix_code_tree,huffman_tree_example8_1_6}.tex`，源码中由相关章节独立input；附录斯特林图10.1在`chapters/ch10_3.tex`内由TikZ实现并有有效`\label{fig:stirling-step-bounds}`与`\ref{fig:stirling-step-bounds}`配对。无需插入图片文件或改变已核验数值。

新增标准库Python脚本`qa/verify_remediation_editorial_round4.py`并接入`.github/workflows/build-pdf.yml`：校验CSV严格三列与英文字段唯一性、6处目录与章名、5个插图引用及章节/图片源级闭包修正、11个双语索引主题和至少305项索引、26条文献及选定发布章节的过程性语言。该脚本已入库，**并不意味着远端runner成功执行、全书XeLaTeX或PDF逐页视觉通过**。

### 第5次保留事项

第5次需要实际执行全部八轮和五次新增的Python数学/编辑回归、可用时GAP解释器自检、完整书稿三轮XeLaTeX、真实PDF逐页中文字体/插图/矩阵/页眉/引用/索引检查、独立洁净复编，并按实际作业步骤排查GitHub Actions在runner尚未分配时的失败。缺乏工具运行证据的项目继续标为未通过。第4次未创建本地PDF/ZIP，也未借改措辞新增原著数学M号。

### 第4次补充：对可确认的图题排版与目录/词条进行实际复检

- **EDIT-06｜`figures/elliptic_types.tex`**：原图标题已经由ctexbook的`\caption`自动编号，却又在标题字符串开头手写“图3.1”，会显示重复图号。现在删掉手写“图3.1：”，交由`\caption`自动生成图号；`qa/verify_remediation_editorial_round4.py`添加防止重复编号的断言。
- **EDIT-07｜`chapters/ch6_1_2.tex`**：原目录统一为规范“Shamir门限方案”后，检测到实际章节标题仍写“Shamir门限访问方案”。已直接同步改为“Shamir 门限方案”；重新从Github对照验证全部6处修订标题的原著页码目录与实际`\subsection`完全匹配。
- **EDIT-08｜`qa/verify_index_zh.py`**：原索引QA尚以初版304条注释与宽松`>=300`作为通过标准。现同步新增的“最近邻解码”索引条目，把下界改为至少305条，要求英文`Nearest-neighbour decoding`实际出现，杜绝未来遗漏新增区别关键概念的索引词。
- **已实际执行的小样排版核验（不是整书）**：在独立临时目录用安装的XeLaTeX编译ctexbook+pgfplots最小测试页，并用pdftotext及PNG渲染检视两幅实椭圆曲线与中文图题，确认图号只出现一次、无字体缺字和该页横向溢出。测试页所用TikZ曲线表达式来自图3.1源文件，但独立测试文件并不是仓库完整书稿；临时测试PDF不作为任何出版交付或整书编译验收证据。
- **从GitHub实际重新读取的结果**：`TERMS.csv`是230条无重复英文规范词条，每行恰为3个CSV字段；6处原书目录与正文六个节标题全部对应；英汉索引有11个主题组、305个条目；参考文献仍为26条。剩余完整pdf字体/公式/插图页内位置的逐页视觉与XeLaTeX稳定编译，专由第5次实测。

### 第4次提交后的远端Actions核对（2026-10-25）

- 构建作业 [Build changed math books #40186817133](https://github.com/jackxiang0329-source/math_tran/actions/runs/40186817133)：discover=failure，runner=null，steps=null；build=skipped。此次没有真正执行新加入的`verify_remediation_editorial_round4.py`或整书XeLaTeX。
- 目录作业 [Check book catalog #40186969294](https://github.com/jackxiang0329-source/math_tran/actions/runs/40186969294)：catalog=failure，runner=null，steps=null；不能因尚未分配执行器的失败把修订的CSV、数学源码或索引逻辑记为测试失败，也不能标记为CI通过。
- 与上述不同的是已确实本地运行独立XeLaTeX/ctexbook/TikZ微型样例并经PNG可视检查，图题自动编号和双椭圆曲线小样无异常；全部六对目录标题及230个CSV术语/305索引词条已由GitHub最终内容读取复核。真实全书三轮编译与逐页验收严格留待第5次。


## 第5/5次：实际质量验收、工具链修订和未解除的阻塞（2026-10-25）

**本次已实施且推送正式GitHub源码，不仅是文档更新：**

- **PUB-01：真实中文版目录缺失。** 原`main.tex`只有按英文原著印刷页码抄录的手工目录`chapters/prelims.tex`，没有随新版中文排版变化的`\tableofcontents`，使新版真实页码不可检索。现于`\frontmatter`末保留原书目录，再加入`\renewcommand{\contentsname}{中文版目录}`与`\tableofcontents`，进入`\mainmatter`前清页。`qa/verify_complete_source.py`新增断言保证中文版目录存在一次、位于前言/原版目录后及正文之前。此修改不会把原著索引页码错称为中文版页码。
- **PUB-02：PDF预检原本缺少目录、日志及引用稳定性强制证据。** `qa/verify_compiled_pdf.py`现在要求真实提取文本中存在“中文版目录”，XeLaTeX对应`.log`文件必须存在；若出现`There were undefined references`、`Rerun to get cross-references right`等未完成交叉引用警告则禁止PASS，保留既有A4、正文、参考文献、索引及缺字检查。这是可执行的保守验收边界，不能单凭输出了PDF文件便标定稿。
- **PUB-03：新增可重复执行的完整验收命令。** `qa/run_publication_acceptance.py`逐一`ast.parse`并执行所有`qa/verify_*.py`（成品PDF脚本在编译后单独运行）；真实调用GAP时才执行GAP辅助脚本，没有解释器就明确报告不可用，启用`--require-gap`可使缺失GAP成为阻塞；在两个独立`TemporaryDirectory`书籍源码副本中分别运行3次XeLaTeX、运行成品PDF预检、用`pdfinfo`比较实际页数并用`pdftotext`文本SHA256比较不同洁净复编产物。任何非零退出都会报错，终端若通过仅宣称*自动/机械*质量门禁满足，**仍不冒充已由人工逐页审阅PDF**。用法：从书籍目录运行`python3 qa/run_publication_acceptance.py --require-gap --report acceptance.json`；仅看数学源级可用`--qa-only`。

### 真正执行过的内容及结果

- 当前工具环境装有`xelatex`、`latexmk`、`pdfinfo`、`pdftoppm`、`pdftotext`；本次在与正式`ctexbook`前言/目录命令一致的独立四页测试稿上**真实连续执行了3次XeLaTeX，三次成功**。`pdfinfo`返回A4大小595.28×841.89pt及4页，`pdftotext`显示原著页码静态目录、标题“中文版目录”和正确的新章/节/小节页码；末轮日志没有未解析交叉引用。`pypdf`实际检出5个书签层级元素和中文版目录页6个内部链接注释。这是**目录机制的独立局部样张测试**，不是全书171个章节源文件的真实编译验收，也不是原书376页的中文版逐页视觉核查。
- 整书源代码保存在**私有**GitHub仓库；当前模型本地工作容器的`git ls-remote`因域名无法解析而失败，无法将整个私库检出到本地编译运行。因而本次新增`qa/run_publication_acceptance.py`的**整份回归/两份洁净全书PDF流程尚未执行**，已入库供具有仓库访问及工具链的本地/远端运行。
- 该环境检测到`gap`命令不存在，故第1次新增的GAP端到端运行仍属SKIP，而不是PASS。
- [Build changed math books #40189783532](https://github.com/jackxiang0329-source/math_tran/actions/runs/40189783532)在最新代码提交之后首次`discover`失败；本次又通过GitHub连接器实际触发 **rerun failed jobs**，GitHub确认重新尝试成功发出（attempt=2），但第二次仍为`discover=failure`、`build=skipped`、`runner=null`、`steps=null`。因此这并不能证明源码Python/LaTeX有错，也不能证明通过；应由仓库管理员检查GitHub Actions启用/权限、运行器分配与账户限制等配置，再在有runner的环境实际运行。

### 五次源码修订与出版验收必须分开定性

| 项目 | 真实性状态 |
|---|---|
| 原著376页八轮英文/中文LaTeX源级核查 | 台账已登记，源级项目完成 |
| 五次已确认遗留错误的正式源码修订 | 1—5次的具体修订已推送GitHub |
| 自动中文版目录 | 正式源已修，局部三轮XeLaTeX实测通过 |
| 全部旧回归和新回归Python脚本逐个真实运行 | **未完成**：私有仓库无法在本次工作容器检出，Actions未分配runner |
| GAP正式解释器连续运行 | **未完成**：本地无GAP、Actions无runner |
| 完整中文版XeLaTeX三轮编译 | **未完成**：无实际整书输出与日志 |
| 两份独立干净源码复编及其PDF比较 | **未完成**：验收器已提交，但没有实际输出 |
| 完整中文版PDF逐页文字、公式、插图、目录/索引视觉验收 | **未完成**：完整译稿PDF不存在可用的新构建版本 |
| GitHub Actions构建及目录CI | **阻塞**：重新运行attempt=2仍无runner/steps |

**总评：用户指定的五次遗留问题源码修复行动均已执行，但第五次要求的完整出版验收因独立运行依赖条件受阻，不能标为“出版完成”或“全部问题已无遗留”。待GitHub Actions真实获得运行器，必须执行全套脚本并把真实失败堆栈回填至此，再继续修复至最终验收通过。**

## 五次修复完成后继续消除出版验收假通过风险（2026-10-25）

本阶段没有改变原著376页数学审校结论或M001—M206原错误统计，而是继续实改工作流/出版验收门禁：

1. **统一真实源码QA并强制GAP**：`.github/workflows/build-pdf.yml`的Slinko回归由旧逐条列出的约30个命令更新为`qa/run_publication_acceptance.py --qa-only --require-gap`；在此之前安装真实Ubuntu GAP解释器。未来新增的所有`qa/verify_*.py`自动纳入同一门禁，若任一脚本失败则阻止XeLaTeX，不允许无GAP却将整套回归写作PASS。
2. **防止未经人工审阅就发布正式版**：同工作流Slinko构建保留待审PDF的Workflow Artifact上传，但自动`Publish fixed-name PDF to book release`步骤对本书设置跳过；整个中文译本逐页视觉终验前不能自动上传至latest正式Release。
3. **统一入口修正跳过状态**：`qa/run_publication_acceptance.py`现在对没有GAP的代码检查报告`SKIP: GAP runtime not installed`而非PASS；完整出版验收即使调用者忘记传`--require-gap`，也会因真实GAP运行缺失而退出非零。普通`--qa-only`可如实报告部分数学源码通过及GAP跳过。
4. **真正的PDF机械拒绝条件**：`qa/verify_compiled_pdf.py`现在检查所有PDF字体均嵌入（`pdffonts`），并在最后一次XeLaTeX日志出现≥1pt的Overfull hbox时拒绝机械通过；配合此前已有中文自动目录、A4、缺字、未稳定引用/参考文献/索引前后文检查。没有生成整书PDF时不可标记测试结果PASS。
5. **CI可下载实测报告**：新Slinko门禁带`--report books/slinko-algebra-for-applications-zh/acceptance-source-qa.json`；`always()`的upload-artifact步骤将此真实JSON文件保存14天，方便追踪哪一项在运行器上实际失败（无报告时仅warn）。

**本地确实执行的局部验算**：从此前通过三轮XeLaTeX的四页ctexbook目录样稿`/mnt/data/_slinko_stage5_toc/main.pdf`运行系统`pdffonts`，看到4种字体现为emb=yes；实际读取其XeLaTeX日志没有超过版心警告；使用10pt超出版心的合成日志行验证新增正则判据会拒绝。它不是出版全书PDF的验收结果，也不构成私人GitHub源完整检出的证明。

**最新远端GitHub证据**：[Build changed math books 40191728640](https://github.com/jackxiang0329-source/math_tran/actions/runs/40191728640)的discover job runner_id=0、steps=[]，UBUNTU执行时长0ms，结论failure，build被skipped。GitHub日志服务返回BlobNotFound，没有该作业的执行日志。说明代码没有开始运行，不能把这些平台级阻塞误写成数学测试或XeLaTeX错误；GitHub账户需检查Actions许可/配额/计费/运行器策略等状态（当前证据不能判定具体哪一种原因）。

**仍未达成**：完整私有仓库的本地检出、所有旧新专项脚本逐个真实执行、正式GAP示例在解释器下验证、整书三轮编译、两份洁净源码复编与整本中文版PDF全部页面视觉。状态保持“改进后的源码与自动门禁已提交，出版验收继续阻塞”，不转为“已通过”。

### 2026-10-25：Actions阻塞正式建单与验收门禁细化

- 已创建跨仓库跟踪问题 [#38：私有仓库GitHub Actions在runner_id=0、steps=[]、0ms时失败](https://github.com/jackxiang0329-source/math_tran/issues/38)。Issue载明run40191728640的实际数据以及Actions预算/计费、运行策略和GitHub支持的排查路线；**账单是待排查的候选原因，尚未被证实**。
- 真正的源码修订仍为`run_publication_acceptance.py`、`verify_compiled_pdf.py`与`.github/workflows/build-pdf.yml`，现在PDF成品检查需要`pdffonts`实际可执行，因此统一验收器也已把它纳入`ensure_programs`的前置依赖检查。
- 以上改动确实推送`main`，但由于私有库尚无可执行runner，完整验收命令和GitHub数学/密码/GAP复测仍没有端到端PASS证据；该Issue不应在恢复runner之前关闭。


## 五次修复之后：验收脚本失败证据不丢失（2026-10-25）

本次继续工作着眼于**验收失败时可复核地定位具体检查项**，而非重复翻译或将状态伪标为出版通过。

1. `qa/run_publication_acceptance.py` 已修正报告延迟赋值的缺陷：原实现只有全部 `verify_*.py` 运行成功后才把 `checks` 列表写进 `report`，中途语法错误/实际执行失败时 `acceptance-source-qa.json` 会缺失先前成功结果和失败项。现在每项 PASS/SKIP/FAIL 即时加入同一个 JSON 列表，失败项包含文件名、失败阶段和截断输出；`current_check` 记录阻塞点。两个独立洁净构建的结果也逐个写入 `builds`，即使第二份失败，第一份成功的机械验证数据仍有迹可查。
2. 严格 GAP 模式额外用 `shutil.which("gap")` 实际检查可执行文件存在，防止某个回归改变 SKIP 消息格式后出现假阳性；GAP 缺失时源码质量状态不得被误判完整通过。
3. 新增 `qa/verify_acceptance_runner_reporting.py` 并自动由统一 `verify_*.py` 枚举纳入质量门禁。它以28个临时脚本/模拟命令检查「第11项失败保留前10项结果且含SKIP」「第8项语法失败」「全28项通过清理当前步骤」三种报告行为；已在**独立本地合成测试环境**执行通过。这是验收器逻辑的自测，**不是实际跑完《应用代数》的30余个数学QA或中文整书编译**。
4. 直接关联提交：[22b6db1](https://github.com/jackxiang0329-source/math_tran/commit/22b6db1ff5bb0e2ba30b31b14a0be317032b5cd7)（即时失败留证）及 [6c85c3a](https://github.com/jackxiang0329-source/math_tran/commit/6c85c3ad3ddc6f97da35dc0cd1bfcf3fc1ab9d9d)（模拟故障回归）。

**GitHub实时核验：**[Build changed math books #40194375347](https://github.com/jackxiang0329-source/math_tran/actions/runs/40194375347) 于本批次推送后依旧显示 `discover=failure`、`runner_id=0`、`steps=[]`，依赖的 `build=skipped`。这份报告代表**实际程序未运行**，并非新增测试失败证据。此阻塞已在 [Issue #38](https://github.com/jackxiang0329-source/math_tran/issues/38) 跟踪，账户/工作流管理员需先检查 Actions 运行权限、用量限制和相关错误提示；具体根因仍未确认。

**未获通过的验收项保持不变：**整套数学/源码QA的私库实跑、真实GAP、整书三轮XeLaTeX、两份完整洁净PDF复编、中文全部实页逐页视觉。恢复runner后须下载保存的JSON报告，对照具体 `FAIL` 或 `SKIP` 逐项修订；不得将此次合成自测或提交本身标记为整书质量通过。


## 第九章书内 GAP 程序与随书辅助脚本一致性修复（2026-10-25）

本次发现八轮之后仍有一处**正式出版正文与可运行辅助脚本脱节**：第9.2.3节的三个 verbatim 代码样例仍采用 INT_CHAR、CHAR_INT 等历史写法，而此前已修的随书辅助文件 gap/letter_number.g 使用 IntChar、CharInt。读者照书本代码手动输入，与直接 Read("gap/letter_number.g") 的成功路径不一致，属于书内实际可运行性缺陷，不可仅以辅助脚本正确判正文已修。

- **正文实际改动**：chapters/ch9_2_3.tex 的 LtoN、NtoL、LtoN1 三段代码改为 IntChar / CharInt，统一整数/字符类型检查、非法字母返回值和取模括号；其他两段 NtoL1、CNtoL1 保持与辅助脚本同一规则。书内新增针对GAP标准接口的译校注，不修改原书加密计算结论。
- **新增源级和运行级回归**：qa/verify_appendix_gap_listings.py 只从**真实书稿 TeX 的五个 verbatim 定义**逐一提取源码，不以随书辅助文件代替；强制恰有5个定义、无旧名称、输入类型/编码范围一致。若有真正 GAP 解释器，直接在单次 gap -q 会话执行五段书中定义，并核验全部26个 A=0/A=11 往返、负数模26、两位块完整示例；没有GAP时明确SKIP且只标记静态检查。
- **验收器阻止虚假 GAP PASS**：qa/run_publication_acceptance.py 对 verify_remediation_gap_round1.py 和新 verify_appendix_gap_listings.py 分别要求来自实际解释器路径的特定成功标识；Python进程退出码为0但未获得标识、也未明确输出SKIP时，记录FAIL并拒绝继续。qa/verify_acceptance_runner_reporting.py 已加入“模拟零退出但没有GAP执行证明必须失败”的回归案例。
- **已从GitHub回读静态核验**：五个书内函数代码块各出现且仅出现一次，合规接口和输入检查存在，旧命令已从正式程序中清除；新增QA源码和验收器两种真实执行标识均在main可读。**这一结论不是在真实GAP中执行完毕的凭证**。

对应提交：[1be8c9f](https://github.com/jackxiang0329-source/math_tran/commit/1be8c9f0efd09d7a546eebb13b2d4c253fa9a48f)、
[cc869c9](https://github.com/jackxiang0329-source/math_tran/commit/cc869c95353bc3c311b56184898fc408ce422069)、
[dbf96eb](https://github.com/jackxiang0329-source/math_tran/commit/dbf96eb3fbf9d87cfff77dc18e63ee99d91488d4)、
[a8b8a1f](https://github.com/jackxiang0329-source/math_tran/commit/a8b8a1f494a0b4482ac73d61ff47c737e4bb53a6)。

截至此批次 [Build changed math books #40195165027](https://github.com/jackxiang0329-source/math_tran/actions/runs/40195165027)：discover=failure、runner_id=0、steps=[]，build=skipped；无法凭此认定 GAP、全套Python数学脚本或XeLaTeX已执行。Issue [#38](https://github.com/jackxiang0329-source/math_tran/issues/38) 仍跟踪。**整书3轮XeLaTeX、两份洁净复编、完整中文PDF全页视觉与正式出版签署继续未完成**。本批不提供额外PDF/ZIP、不改原书数学勘误M001—M206的累计编号。
