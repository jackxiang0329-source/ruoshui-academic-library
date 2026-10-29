> **出版质检最新状态（2026-10-25）**：已提交完整 LaTeX/TikZ 深蓝金色学术封面并接入 `main.tex`；从 172 份读者版章节/索引 TeX 开展工程草稿语言筛查，直接修订 19 份章节源码，统一里德—所罗门码、霍夫曼最优码、斯特林公式等跨目录/索引/词表用语，并新增 `qa/verify_publication_language.py` 全书源级质量门禁。独立封面样张经两轮 XeLaTeX、PNG 视觉和字体嵌入检查通过；**这不是完整中文PDF通过出版验收**。正式验收五项标准与必要运行证据参见 [qa/PUBLICATION_STANDARD.md](qa/PUBLICATION_STANDARD.md)。完整数学/GAP回归、整书PDF多轮编译、两份洁净复编、所有中文版实页视觉以及必要发行授权仍须核验；GitHub Actions运行器阻塞见 [Issue #38](https://github.com/jackxiang0329-source/math_tran/issues/38)。

# 《应用代数：密码学、秘密共享、纠错、数字指纹与压缩》中文译本


> **新一轮权威质检顺序（2026-10-25）：从原书物理 PDF 第1页起严格分8轮，每轮47页。第1/8轮已顺序核验第1—47页的原文与中文TeX文本及核心数学，并将已知原印错误从单纯脚注正式修入章节正文；下轮唯一连续起点为第48页，终点为第94页。** 逐页明细与后续七轮固定计划参见 qa/EIGHT_PASS_AUDIT.md；独立数学回归参见 qa/verify_eight_pass_round1.py。**不要把源级文本与数学核验错误称为已完成中文版PDF视觉终验，GitHub Actions/完整PDF构建与洁净复编仍待真实成功。**

> **第2/8轮已接续完成：物理第48—94页**。第1.5节、第2章和第3章第94页以前的原文/译稿数学源码已逐页登记；修复进制唯一性证明、大O与大Theta界、斐波那契M205及伪素性检验169计数；专项验算录入 qa/verify_eight_pass_round2.py。**第三轮固定从原PDF物理第95页开始，到第141页结束。** 编译/PDF排版仍待实际验收。

> **第3/8轮已连续审校原PDF物理第95—141页**：置换、群论与椭圆曲线章节的数学正文已据实修订，47条逐页记录位于 qa/EIGHT_PASS_AUDIT.md，专项验证源码为 qa/verify_eight_pass_round3.py。累计从头顺序审校141/376页。**第4轮只检查142—188页**。GitHub Actions、整书XeLaTeX与中译PDF视觉验收仍未实际通过。

> **第4/8轮原PDF第142—188页已顺序源级核查**：有限域乘法群与离散对数、首一多项式算术及Shamir门限的定理边界完成正文级修订。逐页台账见 qa/EIGHT_PASS_AUDIT.md，数学回归源码见 qa/verify_eight_pass_round4.py。累计顺序审校188/376页，**第5轮唯一范围189—235页**。真实整书PDF与视觉校验尚未完成。

> **第5/8轮源级数学严审：原著PDF物理页189—235** 已逐页登记并实际订正第6章线性秘密共享边界和第7章二元/非二元单错校验矩阵的非零列条件；Golay及BCH数学枚举见 qa/verify_eight_pass_round5.py。当前从头连续源级复核235/376页，**第6轮只核查236—282页**。完整版XeLaTeX/PDF视觉与远端CI验收仍待证据。

> **第6/8轮原PDF第236—282页源文/数学/LaTeX审校已提交**：新增M206纠正Gcdex贝祖系数与齐次系数的混淆；另已直接订正RS码参数范围、5000素数循环和椭圆曲线GAP示例变量。第六轮专项脚本 qa/verify_eight_pass_round6.py 与47页台账已入库。累计282/376页，**第7轮唯一范围为283—329页**；未取得成功完整中文PDF的排版终审依据。

> **第7/8轮源文与数学质量审核已推进至英文原PDF物理第329页**（本轮283—329页）。已订正习题集中答案的斐波那契严格不等式、GAP FactorsInt大写变量和GF2初始化，以及区分十五数码两题图示。逐页台账见 qa/EIGHT_PASS_AUDIT.md，本轮新增回归见 qa/verify_eight_pass_round7.py。**第8轮唯一范围330—376页**。完整中译PDF编译、逐页视觉及独立复编仍未验收。

> **八轮自原著PDF第1页起的数学源码顺序质检已经登记完毕，累计376/376页。** 最后一轮330—376页涵盖习题答案、参考文献和索引，修正椭圆曲线GAP缺初始化、ElGamal模逆表达及Huffman叙述矛盾，并新增qa/verify_eight_pass_round8.py。详细记录请见qa/EIGHT_PASS_AUDIT.md。**当前仅为原著—译稿源级QA阶段性完成；完整中文版PDF的三轮XeLaTeX、全页实际视觉及洁净复编和GitHub Actions真实执行仍未验收，不得标记为出版定稿。**



> **最新权威状态（2026-10-25）：原著 PDF 全 376 页已完成中文 LaTeX 源级覆盖。** 卷首、正文第 1—10 章、第 11 章原印习题解答、26 条参考文献及 304 条双语索引均已接入 main.tex；本书**没有剩余待初译原著页码**。此前写着“第 9 章/第 11 章/索引下一断点”的段落全部属于历史批次，请勿当作当前断点。

> **最新数学二审：勘误 M001—M205（新增斐波那契习题的严格不等式反例）。** 第 5 章 M200—M204 将零多项式次数、不可约定义、欧几里得算法的首一归一化、最小多项式非零条件及复合逆多项式标准代表的唯一性直接修入数学正文；第 6 章 M195—M199 订正 Shamir 与理想秘密共享方案的条件；第 7—8 章 M188—M194 校正指纹码量词、Huffman 归约和压缩边界。详见 QUALITY_CONTROL.md、progress.md 和 quality-check.md。

> **验收边界：** 376 页仅表示原著内容有对应中文源文件；Q2 全文数学终审、Q3 全图视觉、Q4 中文出版级终校、Q5 三轮 XeLaTeX 实编和 PDF 逐页检查、Q6 GitHub Actions 与独立洁净复编尚未全部通过。当前 Actions 在执行具体步骤前失败，不能称构建或脚本已远端全绿。用户指定直接向私有 GitHub 提交源码与审校资料，不在聊天或 Git 树另行提交 PDF/ZIP。

---

原著：Arkadii Slinko，*Algebra for Applications: Cryptography, Secret Sharing, Error-Correcting, Fingerprinting, Compression*，第二版，Springer，2020；电子版 ISBN 978-3-030-44074-9；原 PDF 共 376 页。

**第 5/6 轮源码阶段已完成**：卷首、完整第 1—8 章，原著正文至印刷第 **255 页**（PDF 物理第 **266 页**）。本轮新增 21 个逐节 LaTeX 文件、第 7—8 章原有习题及 3 幅可编辑 TikZ 数学图；**这不代表全书已译完**，更不代表全部数学/排版/插图完成出版验收。

**准确下一断点**：第 9 章《附录 A：GAP》的 9.1.1 节，原印第 **257 页** / PDF 第 **267 页**。后续第 9—10 章、集中习题解答、文献、索引等仍需按原著原序继续完成。

## 权威工程资料

- `main.tex`：唯一 XeLaTeX 主入口，按原书连续顺序引入 `chapters/` 源稿。
- `chapters/ch7_1_1.tex` 至 `ch7_3_3.tex`：完整第 7 章，包括纠错与 BCH/RS、数字指纹和相关原书习题。
- `chapters/ch8_1_1.tex` 至 `ch8_3.tex`：完整第 8 章，包括 Kraft 不等式、Huffman、Fitingof、信息熵及相关原书习题。
- `figures/binary_symmetric_channel.tex`、`figures/prefix_code_tree.tex`、`figures/huffman_tree_example8_1_6.tex`：本轮新增的可编辑 TikZ 源图。
- `TERMS.csv`：统一规范简体中文数学术语；`QUALITY_CONTROL.md`：原书源页对应的逐项勘误（本轮新增 M088—M108）。
- `figure-audit.md`、`quality-check.md`：图表逐项核验与 Q1—Q6 独立质量状态；`progress.md`：唯一准确的下一断点和覆盖范围。
- `qa/verify_round5_6.py`：本轮 Golay/BCH/RS、数字指纹、Huffman/Fitingof 等数学样例回归脚本；已加入 `.github/workflows/build-pdf.yml` 的 Slinko 数学检查步骤。前几轮脚本保留。

## 注意

本轮的关键数值已独立验证，但**尚无经确认的 GitHub Actions 全部成功、三轮 XeLaTeX、逐页 PDF 视觉审校及整书独立复编证据**。原书例 7.3.6 的指纹码字表数学结论不成立，译稿忠实保留原印数字并标明反例；不能把有问题的教材数据默默改成自造“正确”数据。

应继续只把权威源码、质检记录和可重建脚本存入 GitHub 私有仓库，不向聊天或 Git 树额外交付原书 PDF、成品 PDF 或 ZIP。


## 最新续译状态（第 6/6 轮）

第 9 章与第 10 章的正文初译现已依序写入主稿，覆盖至原书印刷第 279 页、PDF 第 289 页。下一断点是第 11 章《习题解答》（PDF 第 290 页）。图 10.1 尚未忠实重绘，习题解答、参考文献与索引仍未完成。PDF 编译、数学终审和逐页视觉检查尚未验收。此节优先于上方历史进度表述。


## 最新续译进度（第 11 章书末答案）

目前已从原书 PDF 第 290 页连续翻译至第 310 页前半部（印刷第 281—301 页）：第 11.1 节《第 1 章习题解答》及第 11.2 节中第 2.1.1—2.1.3 节全部**原印**答案，共 12 个新 TeX 文件、76 道有原著答案的主习题。原书未提供答案的习题明确标记，没有补造并假称原作者作答。新增严重勘误包括 CRT 错误答案 4429、二进制转换 99/101、希尔两次加密的 14/52 组错误和原书程序缺失的五个密文分组，见 QUALITY_CONTROL.md M116—M129。

**下一断点：** 第 11.2 节第 2.3.1 节习题解答第 1 题，原著 PDF 第 310 页下半部。第 11 章其余答案和 PDF 第 376 页以前的后置材料尚未完成；仍缺三轮 XeLaTeX、全书数学/图示视觉终审及洁净复编证据。本段进度高于 README 上方旧历史描述。


## 最新进度：书末习题解答第二批（2026-10-24）

已从 PDF 第 310 页下半部继续至**第 325 页末**：原印第 2.3.1、2.3.2、2.4.1、2.4.2、2.4.3、2.5、3.1.1、3.1.3、3.1.4、3.1.5、3.1.6、3.1.7 节作者实际给出的共 **55 道编号主习题答案**，新增 12 份 LaTeX 章节文件并全部接入 `main.tex`。关键数学勘误 M130—M141 已登记，专项算术 QA 已写入仓库构建工作流。

**下一断点**：原书印刷第 317 页／PDF 第 326 页，**第 11.3 节《第 3.2.1 节习题解答》**。整书仍有后续约 51 页未译；三轮 XeLaTeX、PDF 逐页视觉、独立洁净复编及完整数学终检均未取得验收通过的证据。本段为最新状态，覆盖 README 前文历史断点。


## 最新进度：第 11.3 节完整原著答案

本轮继续完成原书第 11.3 节《第 3 章习题解答》的最后部分：第 3.2.1—3.2.4、3.3.1—3.3.3、3.4.1—3.4.2 节，原印第 317—326 页／PDF 第 326—335 页。新增并接入主稿 **9 份 LaTeX 文件、37 道作者实际提供的编号主习题答案**。独立核查模 5 椭圆曲线加法表全部 36 格、12 组椭圆曲线加密与解密、大素数上的平方根；新勘误记录 M142—M151，并把专项独立算术 QA 纳入工作流。

**下一断点：** 第 11.4 节《第 4 章习题解答》第 4.1.1 节，原书印刷第 326 页下半／PDF 第 335 页下半。剩余约 41 页未译至结束；全书 XeLaTeX 三轮编译、PDF 实页视觉、六类独立终检和洁净复编尚未核实通过。本节是最新状态，覆盖上方历史断点。


## 最新进度：第 4 章全部题解及第 5.1 节

已对照原书 PDF 第 **335—343** 页，完成第 11.4 节《第 4 章习题解答》的全部原印答案，以及第 11.5 节《第 5.1.1—5.1.4 节习题解答》：新增 **11 份 LaTeX 源码、33 道编号主习题的实质答案，另有 1 条原印 `Omitted` 缺答记录**，均按原书顺序接入 `main.tex`。新增勘误 M152—M162，包括有限域子域闭合性证明的实质错误、模 7 插值错误等；数学复核脚本 `qa/verify_ch11_fields_polynomials.py` 已入库并加入工作流。

**下一断点：** 原著第 11.5 节《第 5.2.1 节习题解答》，原书印刷第 **335** 页、PDF 第 **344** 页。后续仍约 33 页未完成；全书三轮 XeLaTeX、逐页 PDF 视觉、全部插图质检与洁净独立复编尚无最终通过证据。以此处为最新进度，上方旧断点仅保留历史参考。


## 最新：第 5 章和第 6 章书末答案已译入

已将第 11.5 节其余 5.2.1、5.2.2、5.3.2 节，及第 11.6 节《第 6 章习题解答》的全部原印集中答案直接提交 GitHub；覆盖原书 PDF 第 **344—354** 页，新增 **9 份 LaTeX 文件、27 条原印编号题目答复**（含作者第 6.2.2(3) 题“参见下一题”的指引）。GF(9)、GF(16) 表格，Shamir 插值和线性秘密共享已开展独立数学核验。数学勘误新增 M163—M171，尤其确认原著第 6.2.2(9) 题的条件 `n>2` 有反例 `n=3`，必须改为 `n≥4`；原题所在正文及答案均已加勘误。专项 QA 已加入工作流。

**最新断点：** 原书 PDF 第 **355 页**、印刷第 **346 页**，第 11.7 节《第 7 章习题解答》第 7.1.1 节。剩余约 22 页及整书数学出版终检未完成。GitHub Actions 远端通过、XeLaTeX 三轮编译及 PDF 逐页视觉、洁净复编尚无最终验收证据。


## 最新：第7—8章全部原印答案与26条参考文献已入库

本次从原书 PDF 第 **355页**续译至 **372页**，新增并接入主稿 **20份 LaTeX 源码**：完成第11.7节《第7章习题解答》全部原印答复、第11.8节《第8章习题解答》全部原印答复，共 **51条编号答题记录（50条有实质内容，1条作者明确 Omitted）**；并忠实重录原著的 **26条参考文献**。数学重大勘误新增 **M172—M183**，重点纠正第7.1.5节不满足 `H G^T=0` 的错误生成矩阵及误算伴随式，以及第7.1.7节漏一次项造成的错误码字、第7.1.8节BCH最小多项式错误。新增专项Python回归，并纳入CI工作流。

**下一准确断点：原著 Index（索引），PDF第373页，原印365页。** 原始376页PDF仅剩最后4页英文索引尚待准确重建为中文出版用索引。当前正文和作者书末答案、参考文献均已入库，但全书三轮XeLaTeX、图示逐图重绘、PDF逐页视觉、远端CI全绿与独立洁净复编均未验收。不得把此进度记录视为最终出版验收通过。


## 全376页原书源级收口：英汉索引与图10.1已完成

已直接从原著376页PDF的最后四页（物理PDF第 **373—376页**，印刷第365—368页）编订完整**英汉对照术语索引**，以中文主题为主、英文原词对照，包含 **304 条索引记录与 11 个可跳转至译稿章首的主题标题**。所有数字均明确标作**英文原书印刷页码**，绝不冒充尚未生成的中文版页码；中文读者可使用主题跳转及原词全文搜索辅助定位。新增主索引 `chapters/index_zh.tex` 及九份索引分部，已在26条参考文献之后接入 `main.tex`。

另外按原书PDF第288页忠实重绘了**原图10.1 斯特林公式积分比较图**，使用可编辑TikZ、保留双对数曲线与阶梯矩形。校订原文积分上界的放宽步骤；新勘误 **M184—M187**，已加入专项 `qa/verify_index_zh.py` 至 CI。隔离临时目录的双栏索引语法和图形XeLaTeX小样均通过编译，图形也已目视比对。

**进度结论：** 原书全 **376** 个物理PDF页面在中文版LaTeX工程中均已得到源级覆盖，且作者实际给出的集中习题答案与参考文献已登记。**这不等于已达到正式出版验收标准**：全书三轮XeLaTeX、真实完整PDF、逐页视觉检查、全部数学终检、远端Actions全绿、洁净独立复编以及真正基于中文版排版的页码索引仍未核实完成。以本段为最新状态，覆盖前面的“索引尚余4页”历史进度。


## 全书构建质量门禁已补强（最新）

当前不再存在尚待翻译的原著页码。本次对`main.tex`的**161个章节引用**和`chapters/`目录内**171份TeX源文件**逐项核对，确认所有直接引用存在，附录GF(64)数据表与九份英汉索引分部由上层文件继续包含。另分批对**108份互不重复源文件**进行了TeX环境、正确区分行距与显示公式的数学定界符及`\\boxed`形式检查。

新增`qa/verify_complete_source.py`：在GitHub checkout后检查完整171份源码的递归引用闭包、重复引用、孤儿文件、数学定界符、环境与标签；新增`qa/verify_compiled_pdf.py`：在实际XeLaTeX之后核查A4 PDF、文本可提取性、中文正文、参考文献、英汉索引、缺字与空白页，并报告Overfull hbox。两者均加入`.github/workflows/build-pdf.yml`；构建容器也已为本书加上`fonts-noto-cjk`、`fonts-liberation`与`fonts-dejavu-core`字体安装配置。

**需要注意：** [最新Slinko构建运行40162940215](https://github.com/jackxiang0329-source/math_tran/actions/runs/40162940215) 的`discover`未启动任何执行步骤、未分配运行器即告失败，`build`被跳过，因此完整源码门禁和PDF后验门禁\textbf{尚未实际在远端执行通过}。这并不是已经查明的TeX编译错误。仍待GitHub端恢复运行器/Actions执行后进行真实整书构建、逐页视觉终审与独立洁净复编。

## 八轮后遗留问题的五次专项修复

当前已进入 **第1/5次**：直接修复附录A的GAP内置 `List` 名称冲突、原版缺失的外部字母数字转换辅助文件，并为`CNtoL1`两位编码加入非法输入检查。配套可读取程序为 `gap/letter_number.g`，回归为 `qa/verify_remediation_gap_round1.py`。本项的五次安排和具体完成/未验证状态统一见 `qa/FIVE_PASS_REMEDIATION.md`。尚无真正的GAP解释器端到端执行或全书编译验收通过的证据。

> **八轮后遗留问题第2/5次实际修复已提交。** `qa/FIVE_PASS_REMEDIATION.md` 按五次追踪；第2次直接修订Shamir门限完美保密、线性共享均匀性、最近邻/最大似然、欧几里得与位长复杂度、RS取值码和Singleton前提。新增 `qa/verify_remediation_math_round2.py` 并纳入数学CI。剩余第3—5次分别处理数值/矩阵/密码/习题、语言/索引/排版源码以及实际工具链与PDF出版验收。**当前数学源码修复≠整书PDF已构建通过。**

> **五次遗留问题修复现推进至第3/5次。** 本批直接修正 `chapters/ch4_3.tex` 第4.3节ElGamal星号题不规范超大密文的模约化和正确解密（英文“ALAS, POOR YORICK! I KNEW HIM. HORATIO.”）、`chapters/ch7_3_3.tex` 错误2-IPP例子的正式反例，以及 `chapters/ch11_7_1_4.tex` Golay系统码证明。回归 `qa/verify_remediation_data_round3.py` 已接入工作流；详情见 `qa/FIVE_PASS_REMEDIATION.md`。剩余4/5术语/TeX源质检及5/5工具链/完整PDF实际验收，不以源级通过冒称已出版定稿。


> **八轮后第4/5次遗留修复已实际推送**：正式译稿6处目录/章名一致性、230条规范三列双语术语、305条中文索引、两处出版脚注/最近邻术语、可编辑椭圆曲线图题自动编号；`qa/verify_complete_source.py`不再把5幅引用的TikZ图片误计为章节，新增`qa/verify_remediation_editorial_round4.py`进入工作流。独立一页XeLaTeX小样验证图题不重复，**不等于完整译稿XeLaTeX/PDF逐页视觉及洁净复编通过**。第5/5次留待真实工具链、全部脚本、CI与全书出版验收。详情见`qa/FIVE_PASS_REMEDIATION.md`。

> **五次遗留专项修复已完成第5/5次源码改动，但出版级验收仍阻塞。** 本轮修复了缺少中文版真实页码目录的问题，强化成品PDF的XeLaTeX日志、交叉引用和目录必备检查，新增`qa/run_publication_acceptance.py`，用于从具有权限的仓库检出中执行所有QA并在两份独立洁净源码目录各运行三次XeLaTeX；两份PDF还要经过真实提取文本与页数一致性核对。独立4页ctexbook目录小样已完成实际三轮XeLaTeX验证。当前私有仓库无法在本次工作容器检出、没有GAP、GitHub Actions在实际runner步骤前失败（包括主动重试），因此整书测试/双清洁构建/完整中文PDF视觉没有通过；完整证据与阻塞见`qa/FIVE_PASS_REMEDIATION.md`。本项目未交付本地PDF/ZIP。

> **五次源码修复完成后的继续验收改进**：已在 `.github/workflows/build-pdf.yml` 使用统一的 `qa/run_publication_acceptance.py --qa-only --require-gap` 数学门禁，并安装真实GAP；所有检查结果保存为Actions可下载的JSON报告。`qa/run_publication_acceptance.py`现在明确区分GAP跳过和真实通过；`qa/verify_compiled_pdf.py`增加PDF全部字体嵌入及≥1pt的严重Overfull拒绝条件。本书未通过整书视觉终验前，不再自动发布固定名称的latest Release。**GitHub Actions目前仍在分配运行器前失败（0ms、无steps）；完整中文版PDF实编及双洁净复编未通过**，详见`qa/FIVE_PASS_REMEDIATION.md`。

## TeX 精简维护（2026-10-27）

附录 B（原 `ch10_1.tex`、`ch10_2.tex`、`ch10_3.tex`）现归并到 `chapters/ch10_1.tex`，仍保留三节各自的原始标题和正文顺序。三个源文件的合并位置在 TeX 注释中标注，原版可通过 Git 历史追溯。已同步调整依赖旧路径的三份 Python 质量检查；本项只改变源码目录结构，不构成全书编译或数学验收。

第 11 章§8解答原六份短篇 TeX 已归并为 `chapters/ch11_8.tex`，源码以 BEGIN/END ORIGINAL 注释保留旧文件的精确段落边界；`qa/merged_tex.py` 可供原有分节数学质检定位。对应主入口、QA 和源文件完整性检查已同步迁移。

第 11 章§7的13个 TeX 分节源文件已合并为 `chapters/ch11_7.tex`，§8的6个分节合并为 `chapters/ch11_8.tex`。两份文件均有原小节 BEGIN/END 注释；`qa/merged_tex.py` 按旧分片名称提取精确段落，确保已有数学检查不因源码归并而丢失定位精度。后续新增内容尽量以本书原章节为单位编辑，不再创建按页拆分的 TeX 文件。

附录A（原章节 11.1 的 9 个分节）已统一到 `chapters/ch11_1.tex`，其原始边界由 `qa/merged_tex.py` 保留。章节完整性检查现在以统一入口为准，原有题目与公式仍位于对应原始段落中。

第 11 章§2 的9个独立 TeX 文件已合并为 `chapters/ch11_2.tex`；旧分节完整保留在 BEGIN/END ORIGINAL 标记之间，原有 QA 通过 `qa/merged_tex.py` 精确读取。

第11章§3原15个习题解答分节已经集中为 `chapters/ch11_3.tex`，保留原文件正文和两端来源标记；五类回归检验分别从统一入口取回原小节并核查计算和公式。GitHub Actions 未验收前不宣称新PDF已编译通过。

第 11 章§4—§6亦已分别归并为 `chapters/ch11_4.tex`、`ch11_5.tex`、`ch11_6.tex`。至此§1—§8都有唯一的源码入口，旧小节由 `% --- BEGIN/END ORIGINAL ... ---` 注释保护；`qa/verify_complete_source.py` 会逐组检查原始分节的完整性和排序，而非按拆分文件数量判定质量。

## 2026-10-28：第11章八段解答合为一份（整理 PR #47）

- `chapters/ch11_1.tex`—`ch11_8.tex` → `chapters/ch11.tex`（8→1，净减少7份）；内容仍按原书第1—8章集中解答的先后顺序排列，主文件仅引入一次。
- 新文件以 `BEGIN/END SOURCE` 和原始Git Blob SHA保留8段边界，段内72个原 `BEGIN/END ORIGINAL` 小节边界保持原样。整理后已从Git读取旧8份源码逐字符回比8/8一致、72/72原小节边界存在。
- `qa/merged_tex.py` 继续按旧文件名提取精确文本，并强制核验8段Git Blob SHA；六项专项QA与主入口/源码门禁同步适配。
- 尚未取得GitHub Actions脚本完整执行、三轮XeLaTeX、PDF逐页视觉或GAP实测的成功证据。PR保持草稿，不解除出版门禁。

### 2026-10-28：第1、2章也按章合订

- 第1章：原 `ch1.tex`、`ch1_3.tex`、`ch1_4.tex`、`ch1_5.tex` 四份 → `chapters/ch1.tex` 一份（净减3）。
- 第2章：原 `ch2_1.tex`、`ch2_1_hill.tex`、`ch2_2.tex`、`ch2_3_1.tex`、`ch2_3_2.tex`、`ch2_4_1.tex`、`ch2_4_2.tex`、`ch2_4_3.tex`、`ch2_5.tex` 九份 → `chapters/ch2_1.tex` 一份（净减8）。
- 合订时13段原文以当前前一提交为权威基线逐字符核对，**13/13完全一致**。原 `BEGIN/END SOURCE`、Git Blob SHA保存在章内；`qa/merged_tex.py` 对旧文件名提供取回和原Blob SHA校验。
- 联动维护 `verify_complete_source.py` 和三项依赖分节文件的Python专项QA；主文件直接 `\\input` 路径静态核对34/34存在且无重复。与第11章一并计本轮净减少 **18份TeX**。
- **远端完整Git Tree统计本整理分支本书41份TeX**（此前主分支112份，累计净减少71份）。此统计是整理分支，不是 `main` 已合入；Python/GAP、XeLaTeX、PDF发布前仍须取得真实验收。

### 2026-10-28：第3—9章无损合订（当前分支累计112→22份TeX）

- 第3章4→1，第4章3→1，第5章3→1，第6章3→1，第7章3→1，第8章3→1，第9章7→1；本批26份章节源合为7份，**新增净减19份TeX**，结合此前分支整理，全书由主分支112份降为整理分支**22份，累计净减90份**。
- 26段旧节级源码与Git先前版本逐字符回比 **26/26一致**；原 `BEGIN/END SOURCE` 注释保留文件名及原Git Blob SHA，`qa/merged_tex.py` 继续按旧文件名定位，SHA校验及原分页子片段边界检查保持启用。
- 仅第9章 `chapters/ch9_4_4_gf64_list.tex` 因被正文 `\\input` 嵌套引用、代表独立大段GAP程序输出而保留。其余第3—9章各有唯一章级主源。
- `main.tex` 直接输入改为15处章节/前后附文入口，远端树静态核对15/15目标存在；16份 `chapters/*.tex` 中6处嵌套引用全部存在（5幅TikZ独立插图+GF(64)列表）。
- 已适配 `qa/verify_complete_source.py` 的历史逻辑片段计数和源SHA检查，修复GAP附录脚本旧路径（`verify_remediation_gap_round1.py`、`verify_appendix_gap_listings.py`）；此次是**远端Git源码结构与字节一致性静态核验**，未获得GitHub Actions完整Python/GAP、XeLaTeX三轮或PDF逐页视觉通过证据，PR继续Draft，不直接合并main或发布PDF。

## 2026-10-29：参考文献与原著页码索引可逆合订

原 `chapters/ch11_references.tex`（原著26条文献）与 `chapters/index_zh.tex`（中英双语305条以上，索引仍指向原著印刷页码）连续归入 `chapters/book-endmatter-combined.tex`，各原始字节、SHA-1 Git Blob 和先后顺序均保存。`qa/merged_tex.py` 为旧路径及 `index_zh_*.tex` 历史分组提供带 SHA 校验的读取接口；`qa/verify_index_zh.py`、`qa/verify_complete_source.py`、`qa/verify_ch11_codes_compression.py`、`qa/verify_remediation_editorial_round4.py` 同步改用旧片段恢复读取。本书 TeX **22→21**，仓库 TeX **580→579**。这是源码结构与历史来源的无损整理，不宣称已通过Python全套数学测试、GAP、XeLaTeX或实际PDF逐页终验。


## 2026-10-29：Python 数学 QA 三组合订（独立18项质量门禁不变）

为控制大量小脚本碎片，将旧有八轮全书顺序QA、六组原始翻译/第11章习题QA、四组第11章专题QA分别归入：

- `qa/audit_eight_pass_archive.py`：原 `verify_eight_pass_round1.py`—`round8.py` 八轮（1—376页，**8→1**）。
- `qa/audit_six_round_archive.py`：六组 `verify_round*.py`（包括第11章后续习题，**6→1**）。
- `qa/audit_ch11_math_archive.py`：四组第11章 `verify_ch11_*.py`（有限域、多项式、编码压缩、密码学，**4→1**）。

以上 **18份完整Python原始源码→3份可执行归档，净减15份物理文件**。每项原始脚本的历史 Git Blob SHA-1、原始 UTF-8 字节数、完整源代码保存在各归档内；可按旧文件名恢复并独立执行。源码归档校验及定点回归示例：

```sh
python3 qa/audit_eight_pass_archive.py --verify-only
python3 qa/audit_six_round_archive.py --verify-only
python3 qa/audit_ch11_math_archive.py --verify-only
python3 qa/audit_eight_pass_archive.py verify_eight_pass_round3.py
python3 qa/audit_ch11_math_archive.py verify_ch11_groups_ecc.py
python3 qa/run_publication_acceptance.py --qa-only --require-gap --report acceptance-source-qa.json
```

重要：`qa/run_publication_acceptance.py` 仍对 **34项逻辑源/数学 QA** 逐项核验语法与运行并单独记载 PASS/SKIP/FAIL，维持“至少28项”的旧门槛；归档后的18项由对应 SHA 预检和独立 Python 子进程执行，未因物理文件减少而失去测试或异常记录。新补的 `verify_acceptance_runner_reporting.py` 模拟场景核验一、二、三个归档分别保留 8、14、18 项逻辑记录的调度规则，但这些新模拟测试尚无真实 runner PASS 记录。原有 GAP 必须执行的要求、两份干净源码各三遍 XeLaTeX、两个 PDF 实际核验及人工逐页检查均保持，绝不以归档的静态核验冒充正式出版验收。原历史台账中旧脚本路径仅用于溯源，当前可运行入口见本节。
