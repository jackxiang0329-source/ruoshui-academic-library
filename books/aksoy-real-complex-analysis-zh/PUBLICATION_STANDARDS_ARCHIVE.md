# Aksoy 中文出版规范与编辑风格历史归档

> 2026-10-29：三份原有出版规范文档按原文件顺序无损合订；每节标注旧路径、Git Blob SHA-1 和原始 UTF-8 字节长度。旧文件可由本仓库历史恢复；`qa_verify_audit_archives.py` 将反向复原并校验。仅调整文件组织，不改变数学陈述、出版版权要求或质量门禁。

## publication-editorial-standard

<!-- AKSOY_PUB_BEGIN name=PUBLICATION_EDITORIAL_STANDARD.md sha=bc60626bab39712f2f0070a1f033936f66d0b6a1 bytes=6000 -->
# 《实分析与复分析基础》中文版编辑统一规范

本规范适用于全部面向读者的 LaTeX 正文、封面、前言、图注、定理、习题、解答、索引及书末资料；编辑审校文档和自动化报告保存在仓库，但绝不进入读者版正文。

## 一、译名统一

以 `TERMS.csv` 为主要术语权威表，首次遇到有歧义的专名可在中文后括注原文，之后只用统一中文译名。常用核心术语：

| English | 正式中文 | 禁用/需视上下文辨析 |
| --- | --- | --- |
| real analysis / complex analysis | 实分析／复分析 | 不把实分析统称“微积分” |
| measurable set / measurable function | 可测集／可测函数 | “可测量集”等自由变体 |
| characteristic function of a set / indicator function | 指示函数 | 集合的特征函数为同义旧称；不可与概率论中随机变量的特征函数混淆 |
| Ostrowski's theorem | 奥斯特洛夫斯基定理 | “奥斯特罗夫斯基”在本书不另用 |
| almost everywhere | 几乎处处 | 不随意缩为“处处” |
| Lebesgue measure / integral | 勒贝格测度／勒贝格积分 | 勒伯格、勒贝克 |
| Lebesgue dominated convergence theorem | 勒贝格控制收敛定理 | 区别于有界收敛定理 |
| bounded convergence theorem | 有界收敛定理 | 不能当作控制收敛定理 |
| monotone convergence theorem | 单调收敛定理 | 注意本书同名的数列命题与积分定理语境 |
| Fatou's lemma | 法图引理 | 不省略关键非负性 |
| Riemann–Lebesgue lemma | 黎曼—勒贝格引理 | 与黎曼积分不同 |
| Fourier series / transform | 傅里叶级数／傅里叶变换 | 傅立叶 |
| Fubini's theorem / Tonelli's theorem | 富比尼定理／托内利定理 | 傅比尼；前者需注意可积条件，后者适用于非负可测函数 |
| Fourier inversion | 傅里叶反演 | 须注明收敛意义 |
| Fejér kernel / theorem | 费耶核／费耶定理 | 费杰 |
| Parseval's identity | 帕塞瓦尔恒等式 | 不直接等同于 Plancherel |
| Plancherel theorem | 普朗歇雷尔定理 | 与周期级数 Parseval 辨析 |
| convolution | 卷积 | 记号和积分定义一致 |
| norm / seminorm | 范数／半范数 | 不把半范数说成范数 |
| locally absolutely continuous | 局部绝对连续 | 不可仅替换成“几乎处处可微” |
| holomorphic / analytic | 全纯／解析 | 对复可微术语按定理的定义说明 |
| isolated singularity / pole | 孤立奇点／极点 | 区别可去奇点与本性奇点 |
| essential singularity | 本性奇点 | 本质奇点 |
| residue / residue theorem | 留数／留数定理 | 避免同一章节另用“剩余数” |
| conformal mapping | 共形映射 | 不滥用“保角”混称 |
| uniform convergence | 一致收敛 | 区别逐点收敛 |
| Lebesgue point | 勒贝格点 | 不把“几乎处处”为已证事实，若未证明微分定理 |

## 二、中文数学叙述

1. 优先采用“设……则……”“若……，则……”“反之……”“因此……”“由……可得……”等紧凑、自然的数学汉语。避免英语逐词映射与冗长嵌套定语。
2. 定义中先写对象和范围，再写符号。命题必须保留全部量词、非负性、连续性、紧性、可积性、绝对收敛及“几乎处处”等条件；不得为了行文简练删除条件。
3. 证明按“命题条件—关键构造—估计或逻辑推导—结论”组织，不在读者正文讨论作者工作流程、GitHub提交、核验轮次、哪一模块新增。
4. 人名、专有定理和记号服从术语表。公式编号、图号与书内交叉引用采用 TeX 自动引用；不向读者输出原书 PDF 物理页或内部工单号。
5. 数学原著确有疑误的地方，正文直接给出正确、可检验的表述；必要的历史性说明可作正式“译者注”，但必须由编辑单独审定，不输出内部草稿批注。
6. 中文使用全角逗号、句号、分号和引号；英文文献题名、DOI、ISBN和公式中的字母照原有规范。中文与数学公式之间保持一致空隙，避免数学环境前后出现悬空标点。

## 三、出版排版

裁切成品为 170 mm × 240 mm，双面排印，章从奇数页开始；页边内侧留装订量，正文11pt，中文宋体、数学西文衬线体。段首缩进两字，行距、图表浮动、章节间距、孤行与寡行抑制、目录书签、页眉和页码统一由 `aksoy_publication_style.tex` 控制。封面使用 `aksoy_cover.tex` 的 TikZ 矢量绘图；裁切区内保留安全边距。

书籍封面、扉页、版权页、前言、正文、习题、解答、参考文献与索引都必须在最终 PDF 中检查；警告日志中的溢出盒子、缺字、缺图、未解析引用和跨页断式必须逐项处理，不能仅以“xelatex exit=0”认定可出版。商业出版前还需落实译作授权和版权页的真实署名信息。

## 四、草稿语言剔除

**面向读者的 PDF 中禁止出现：** “本轮质检”“第N阶段”“M-07”“post8_gate”“仓库”“提交”“初译稿”“草稿”“上一版译稿”“本模块补证”“待核验”“后续再补”等工作流术语。源代码中的注释与审校档案可保留这些词，但不能被输出到正文。

`\sourcepage`、历史 `\transnote` 为编辑后台元数据，当前主稿的出版模式不显示。**不应通过关闭译者注来掩盖正文里已经被确认的数学疑误**：数学订正应融入正文；确需解释原著差异的注释必须另行编审、改写成面向读者的正式译者注。

## 五、验收标准

每次提交运行 `node qa_publication_gate13.js --strict` 与 `node qa_post8_build_gate12.js`。只有完整 TeX 编译、PDF 逐页视觉检查、术语跨模块一致性检查和英汉逐句校对实际通过后，才可标记为“出版定稿”。当前标准是必须达到的门槛，而不是已完成的验收声明。

<!-- AKSOY_PUB_END name=PUBLICATION_EDITORIAL_STANDARD.md -->

## publication-style

<!-- AKSOY_PUB_BEGIN name=PUBLICATION_STYLE.md sha=8b0fac8bdfa993e6b6805c9fef3f60a8df14db3c bytes=4128 -->
# 《实分析与复分析基础》中文出版编辑规范

适用范围：简体中文读者版。本文件仅供内部编辑，不进入书内正文。必须正确保留原著版权信息，不得虚构翻译授权、译者署名或新出版社。

## 数学术语和符号

| 英文 | 全书统一写法 | 不采用的混用写法 |
|---|---|---|
| Fourier transform | 傅里叶变换 | 傅立叶变换 |
| Fourier inversion | 傅里叶反演 | 傅立叶反演 |
| Plancherel theorem | 普朗歇雷尔定理 | 将其与周期级数帕塞瓦尔混为一谈 |
| Parseval identity | 帕塞瓦尔恒等式 | 不区分变换与级数的不同归一化 |
| Fejer theorem / kernel | 费耶定理／费耶核 | 费杰 |
| Lebesgue measure / point | 勒贝格测度／勒贝格点 | 勒伯格、勒贝克 |
| dominated convergence | 控制收敛定理 | 支配收敛定理（作为全书异译） |
| almost everywhere | 几乎处处 | 对多数点 |
| holomorphic / entire | 全纯／整函数 | 不声明含义就将解析函数与全纯函数混写 |
| conformal mapping | 共形映射 | 同章节中无解释地交替用保角映射 |
| conformal equivalence | 共形等价 | 无解释地交替用保角等价 |
| locally absolutely continuous | 局部绝对连续 | 几乎处处可微（并不等价） |
| pole / essential singularity | 极点／本性奇点 | 本质奇点与本性奇点随意混用 |

一般数字序列称“数列”，抽象空间中的序列可以称“序列”，函数序列称“函数列”。L¹、L²、C_c^∞ 等空间名在书内使用 LaTeX 数学模式，频域微分、空间微分、变换反演的归一化必须始终声明。禁止省略测度有限、可积、连续点、几乎处处、局部绝对连续等实质性条件。全书优先遵从 TERMS.csv 的唯一英文→中文映射。

## 中文表达

先明确对象和条件，再说明结论和证明。语言应符合现代中文数学教材的行文习惯，消除英文直译、重复赘语、词序失衡、长串并列从句。叙述以“由……可得”“因此”“另一方面”“反过来”等明确逻辑关系为主；正文标点使用规范中文标点。保留作者论述语气，但不要将编辑行为和原作者陈述混在一起。

读者版禁止出现“本轮质检”“第N阶段”“本次提交”“补证模块”“已推送仓库”“原稿漏证”“下一轮”“待核验”“初译稿”“正式接入源码”“M-07”一类工作过程用语。正确做法是直接把必要的严谨条件和数学论证写进正文，确需指出原书印刷错误时使用经核实的正式译者注，而不是显示内部质检记录。

## 出版版式

- 采用确定的 ctexbook 双面文类、A4纵向、书脊与切口不同页边距；中文 Noto Serif CJK SC，西文 Liberation Serif。
- 中文章节自动生成目录，正文从阿拉伯数字第一页起，书前使用罗马页码。绝不可把英文原书印刷页码冒充中文排版页码。
- 严控寡行、孤行、公式超宽、分页和图题位置；正文段落首行缩进2字，无额外段间距；链接在印刷版中不使用高饱和色。
- 封面完全使用 aksoy_cover.tex 的 TikZ 矢量路径，不包含生成图片、臆造的出版社LOGO及版权标记。
- GitHub 阅读记录、术语质检、原书页码的源码标记只能留在仓库内部，不得混入最终书页。

## 发布门禁

1. TERM：统一术语索引、英文到中文对应及变体检验。
2. LANG：按章节人工逐句阅读，确保条件无漏译、汉语自然连贯。
3. CLEAN：将内部审校说明与读者正文剥离；历史 transnote 和 sourcepage 默认不排印，必要数学更正应从注释合并入正文。
4. TYPE：三轮 XeLaTeX 全书编译、目录引用、页面溢出、字体嵌入、图表分页、矢量封面实际渲染逐项核验。
5. RIGHTS：核查翻译授权、署名与版权页；未取得出版授权不得自称正式出版社出版。

本规范及自动脚本只提供可重复门禁，不能取代人工对完整原书的逐句对照和出版物逐页人工审校。

<!-- AKSOY_PUB_END name=PUBLICATION_STYLE.md -->

## publication-style-guide

<!-- AKSOY_PUB_BEGIN name=PUBLICATION_STYLE_GUIDE.md sha=fa5b024ed4ca072a66375ba31e6fd43b3b52b342 bytes=4365 -->
# 《实分析与复分析基础》出版排印与术语规范

本规范用于面向读者的中文正文、定理、证明、习题、图注与卷首。质量台账、QA脚本和原版页码对照保留在仓库内部，不进入正文。

## 一、装帧与排印

- 成品开本170 mm × 240 mm，双面排印；内边距23 mm、外边距18 mm、上边距19 mm、下边距21 mm。
- 封面由 aksoy_cover.tex 的 TikZ 矢量图绘成，所有文字可选择、可搜索，不嵌入位图，不杜撰出版社、丛书、版权许可或译者姓名。
- 中文采用 Noto Serif CJK SC，西文采用 Liberation Serif；字重、页眉、章节层级、行距、图表浮动、公式间距统一集中于 aksoy_publication_style.tex。
- 章标题、页码、目录、公式及图号由三轮 XeLaTeX 正式产生，不复制原著印刷页码。封面、扉页与章节首页不得显示工作状态说明。
- 交付前需审查字体嵌入、页面裁切、目录超链接、数学公式溢出、连行、空白页、插图图注及索引。

## 二、中文行文原则

1. 先写数学对象与假设，再写结论；以“设……”“由……可得……”“因此……”“反之……”等标准数学教材句式组织论证。
2. 将英语多重从句适度拆成中文短句，避免机械的英语词序。保留必要的定义、量词、条件和公式编号，绝不为文风删减数学假设。
3. 符号、变量、数学断句和中文标点一致。叙述用中文全角标点，公式由 AMS 环境统一处理；微分符号优先用正体数学符号。
4. 发现数学原意与原著文字冲突，给出严谨可核验的正文表述，把勘误证据留在 ERRATA.md，不在读者版展示审校过程。
5. 不把数学含义有别的词强制统一，例如“几乎处处”与“依测度”、“贝塞尔不等式”与“帕塞瓦尔恒等式”。

## 三、规范术语表

所有438项原有中英术语与新添的10项专题术语在 TERMS.csv 中维护。优先使用以下表达：

| 概念 | 规范中文 |
|---|---|
| compact set / sequential compactness | 紧集／序列紧性 |
| pointwise / uniform convergence | 逐点收敛／一致收敛 |
| almost everywhere / in measure | 几乎处处／依测度 |
| holomorphic / conformal mapping | 全纯／共形映射 |
| Lebesgue measure / outer measure | 勒贝格测度／勒贝格外测度 |
| Fatou lemma | 法图引理 |
| dominated / bounded convergence theorem | 控制收敛定理／有界收敛定理 |
| Fourier series Parseval | 傅里叶级数帕塞瓦尔恒等式 |
| Fourier transform Plancherel | 傅里叶变换普朗歇雷尔恒等式 |
| Fourier inversion / convolution | 傅里叶反演／卷积 |
| Fejér / Egorov / Lusin | 费耶／叶戈罗夫／卢津 |
| Fubini / Tonelli | 富比尼／托内利 |
| Carathéodory criterion | 卡拉泰奥多里可测性判据 |
| Riesz–Fischer theorem | 里斯—费舍尔定理 |
| absolute continuity | 绝对连续性 |

对上下文相关的英文术语仍需人工逐句复核；TERMS.csv为规范用词基线，但自动检测不能替代判断。

## 四、读者版禁用稿务语言

实际排印的内容禁止出现生产状态：本轮、本阶段、八轮后、上一轮、M-07、POST8、QA、GitHub、译校补证、原稿、译稿、待补、待核验、草稿、测试通过、源码、版本回读等。

定理及证明不以“完整证明”“严格证明”作自我评价，改为“证明”“另一证明”等正常学术结构。原版索引若保留英文原著的页码，必须独立题为“原著主题索引”，并明确区别于中文版实际分页。

源文件中的 LaTeX 注释、默认不排印的历史审校注记与内部 QA Markdown 报告保留追溯价值，但不应出现在读者版 PDF。

## 五、出版终验门禁

- 递归源码与图片依赖检查：qa_post8_build_gate12.js。
- 出版语言与术语检查：qa_publication_gate13.js --strict。
- 完整三轮 XeLaTeX，逐项处理数学公式、字体嵌入、索引及目录。
- 逐页视觉验收封面、扉页、正文、证明、习题、插图、图注和分页。
- 完整英汉逐句翻译和全书数学逐式终校，出版前另行确认译介许可和出版社技术要求。

以上任何一项未实测通过时，项目不得宣称已达到正式出版成品验收。

<!-- AKSOY_PUB_END name=PUBLICATION_STYLE_GUIDE.md -->

