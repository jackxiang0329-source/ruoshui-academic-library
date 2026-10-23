# 《证明》中文数学术语与出版体例规范

2026-10-23。本规范适用于 \`main.tex\` 及 55 个 \`chapters/*.tex\` 文件；有实质性数学意义的原著异文、译注和文字幽默，在不改变数学含义前提下处理，不把编辑工作记录印进读者书页。

## 核心术语统一表

| 英文 | 本书统一中文 | 排版与使用说明 |
|---|---|---|
| proof | 证明 | proof environment 的证明结束符按 ElegantBook 原样 |
| direct proof | 直接证明 | 不随意换为“正面证明” |
| proof by contrapositive | 逆否命题证明 / 逆否证明 | 与“反证法”严格区分 |
| proof by contradiction | 反证法 | 不等同于逆否证明 |
| mathematical induction | 数学归纳法 | base case 为“基础步骤”、inductive step 为“归纳步骤” |
| strong induction | 强归纳法 | 与普通数学归纳法区分 |
| pigeonhole principle | 抽屉原理 | 初见可说明“鸽巢原理”，正文统一抽屉原理 |
| set, subset, empty set | 集合、子集、空集 | \`\\varnothing\` 表空集；\`\\{\\varnothing\\}\` 非空 |
| Cartesian product | 笛卡儿积 | 有序对先后次序不交换 |
| power set | 幂集 | \`\\mathcal P(A)\` |
| function, domain, codomain, range | 函数、定义域、陪域、值域 | 陪域不可混同值域 |
| injective / one-to-one | 单射 | 不能据此推出满射 |
| surjective / onto | 满射 | 相对所声明陪域 |
| bijective | 双射 | 同时单射且满射 |
| inverse function | 反函数 | 仅对双射存在全域反函数 |
| composition | 复合（函数复合） | \`f\\circ g\` 表先 \`g\` 后 \`f\` |
| cardinality | 基数 / 集合的基数 | 与序数区分 |
| countable / uncountable | 可数 / 不可数 | 必要时说明可数无限 |
| truth table | 真值表 | 不写“真假表” |
| equivalence relation / class | 等价关系 / 等价类 | 自反、对称、传递 |
| partition | 划分 | 非空、两两不交、并为全集 |
| partial order / Hasse diagram | 偏序关系 / 哈斯图 | 图中仅画覆盖关系 |
| group / identity / inverse | 群 / 单位元 / 逆元 | 群的逆元不等于反函数术语 |
| dihedral group / symmetric group | 二面体群 / 对称群 | 原书 \`D_6\` 六阶约定，注明与 \`D_3\` 的不同记法 |
| Abelian group | 阿贝尔群 | 交换群首次出现时可说明 |

## 中文书面体与版式

- 简体中文，中文陈述优先用全角标点；公式前后补足自然的语义连接，不作逐词英译。
- 定义、定理、命题、引理、推论、例、说明、证明思路、分析、解、习题的层级固定；\`\\scratch\` 统一排“分析”，不能印“草稿／探索日志”。
- 不为了消除“错误”的字样而隐瞒原著确有错误之处；只保留对解题必要的数学辨析，以脚注或“题意说明”简要呈现，详细勘误过程入 \`qa/\`，不入正文。
- 删除内部词语：“本轮、待质检、待修订、质检台账、旧译、原译、线上编译、草稿”及发布口号。涉及原作者写作“初稿”的正常叙述不是编辑残留。
- A4 单面，内侧 26 mm/外侧 23 mm，上 27 mm/下 25 mm；ElegantBook 4.7、XeLaTeX、正文行距1.20，中文首行缩进2字，去掉额外段前空白，避免中间意外大段留白。
- 优先以 TikZ 重绘数学示意；对非凸星形体的原著参考缩图保持真实来源，不擅称其为可编辑网格。图表需有确切中文图注，遵守页面宽度与可读字体下限。
- 新设计的封面以 \`cover/proof-cover.tex\` 作为完整可编辑 TikZ 唯一入口；不把“A4、XeLaTeX、质检”等制作工艺用作封面主要视觉文字。

## 出版级验收条件

必须实际运行所有 QA、三次 XeLaTeX 编译、A4 纸张识别、字体缺字/Overfull hbox 检查，并审阅最新PDF全书每页的文字、图注、图形裁切、引用、分页。随后从干净ZIP独立复编。如 CI 作业步骤为空或没有日志，应记录为“未验收”而不是“通过”。正式公开发行必须另行核实原著与图片的翻译、再发行授权。
