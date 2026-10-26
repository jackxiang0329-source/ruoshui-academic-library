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
