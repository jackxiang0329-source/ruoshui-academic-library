# 本书统一术语表（逐章扩充）

| 英文 | 中文 | 说明 |
|---|---|---|
| proof | 证明 | 本书标题亦用“证明” |
| intuitive proof | 直观的证明 | 第 1 章 |
| direct proof | 直接证明 | 第 2 章 |
| perfect cover | 完美覆盖 | $2\times1$ 骨牌无重叠、无缺漏的覆盖 |
| pigeonhole principle | 抽屉原理（鸽巢原理） | 章内首现列两种名称，后用“抽屉原理” |
| theorem | 定理 | 与命题、引理、推论区分 |
| proposition | 命题 | 结果重要性弱于定理 |
| lemma | 引理 | 为后续证明服务 |
| corollary | 推论 | 从定理或命题立即推出 |
| conjecture | 猜想 | 尚未证明 |
| counterexample | 反例 | 用于证伪 |
| odd / even | 奇数 / 偶数 | 注意奇偶性 |
| divisibility | 整除 | $a\mid b$ 代表 $a$ 整除 $b$ |
| vertex / edge | 顶点 / 边 | 图论 |
| degree | 顶点的度 | 适用简单无向图 |
| isolated vertex | 孤立顶点 | 零度顶点 |
| great circle | 大圆 | 球面与过球心平面相交所得圆 |
| relatively prime / coprime | 互素 | 习题 1.15 |
| magic square / antimagic square | 幻方 / 反幻方 | 习题 1.28 |


## 第二章新增术语

| 英文术语 | 标准中文译法 | 备注 |
|---|---|---|
| direct proof | 直接证明 | 从前提逐步推出结论 |
| proof by cases | 分类证明 | 分情形逐个覆盖全部可能 |
| proof by exhaustion | 穷尽证明（穷举证明） | 有限种情况逐一查验 |
| integer | 整数 | 包括零和负整数 |
| even / odd | 偶数 / 奇数 | 明确包含零、负数 |
| implies | 蕴涵 | $P\Rightarrow Q$ |
| divisibility | 整除 | $a\mid b$；不能当作数值除法 |
| quotient / remainder | 商 / 余数 | 对负除数需额外约定 |
| division algorithm | 带余除法定理 | 有时原文称“除法算法” |
| common divisor | 公因数 | 正、负因数均可 |
| greatest common divisor (gcd) | 最大公因数 | 按原书，$\gcd(0,0)$ 未定义 |
| Bézout's identity | 贝祖等式 | $\gcd(a,b)=ak+b\ell$ |
| congruent modulo $m$ | 模 $m$ 同余 | $a\equiv b\pmod m$ |
| prime / composite | 素数 / 合数 | 均要求整数不小于 $2$ |
| cancellation law | 消去律 | 需要互素条件 |
| Fermat's little theorem | 费马小定理 | $p\nmid a$ 时 $a^{p-1}\equiv1\pmod p$ |
| arithmetic mean / geometric mean | 算术平均数 / 几何平均数 | AM--GM |
| necessary and sufficient condition | 充要条件 | “当且仅当” |
| without loss of generality | 不失一般性 | 仅在情形具有对称性时合法 |
| irreducible element / prime element | 不可约元 / 素元 | 环论中不同概念 |


## 第三章《集合》统一术语

| 原文 | 译名 | 约定与注意 |
|---|---|---|
| set / element | 集合 / 元素 | 集合由互异对象构成且无序 |
| natural numbers | 自然数 | 本书不含 $0$，$\mathbb N=\{1,2,\ldots\}$ |
| integers / rational / real | 整数 / 有理数 / 实数 | $\mathbb Z,\mathbb Q,\mathbb R$ |
| empty set | 空集 | $\varnothing$，与 $\{\varnothing\}$ 不同 |
| set-builder notation | 集合描述法 | 形如 $\{x\in S:P(x)\}$ |
| subset / proper subset | 子集 / 真子集 | $\subseteq$；原书用 $\subset$ 表示真子集 |
| subset inclusion | 集合包含关系 | 证明 $A\subseteq B$ |
| vacuously true | 空真 | 空集是任意集合的子集 |
| union / intersection | 并集 / 交集 | $\cup,\cap$ |
| set difference | 差集 | $A\setminus B$ |
| complement / universal set | 补集 / 全集 | $A^c$ 相对于指定 $U$ |
| power set | 幂集 | $\mathcal P(A)$；它的元素都是集合 |
| cardinality | 基数 | $|A|$，有限集合的元素个数 |
| Cartesian product | 笛卡儿积 | $A\times B$，有序对 |
| ordered pair | 有序对 | $(a,b)$ 与 $(b,a)$ 通常不同 |
| Venn diagram | 文氏图 | 阴影区域表达集合关系 |
| De Morgan's law | 德摩根律 | 补集与并、交互换 |
| indexed family of sets | 带指标的集合族 | $\bigcup_{i}A_i,\bigcap_{i}A_i$ |
| symmetric difference | 对称差 | $A\triangle B=(A\cup B)\setminus(A\cap B)$ |
| set equality | 集合相等 | 常用双向包含法 |


## 第四章《数学归纳法》术语

| 英文术语 | 统一中文译名 | 使用说明 |
|---|---|---|
| mathematical induction / induction | 数学归纳法 / 归纳法 | 严格的演绎证明方法 |
| base case | 基础情形 | 起点可为 0、1 或其他整数 |
| inductive hypothesis | 归纳假设 | 固定但任意的先前情形 |
| induction step | 归纳步骤 | 推出后继情形 |
| strong induction | 强归纳法 | 可假设此前全部情形成立 |
| multiple base cases | 多个基础情形 | 适于多项递推 |
| triangular number | 三角数 | 前 n 个正整数之和 |
| factorial | 阶乘 | n!，并规定 0!=1 |
| tromino / L-tromino | 三连方 / L 形三连方 | 三个单位方格组成 |
| tiling / perfect covering | 铺砌 / 完美覆盖 | 延续前三章译法 |
| fundamental theorem of arithmetic | 算术基本定理 | 本章先证分解存在性 |
| prime factorization | 素因数分解 | 唯一性见习题 4.23 |
| recursive sequence | 递归数列 | 由前几项定义 |
| fake proof | 伪证明 | 包含逻辑漏洞的教学反例 |
| harmonic series | 调和级数 | 与有限调和和区别 |
| binary representation | 二进制表示 | 互异二的幂之和 |
| binomial theorem | 二项式定理 | 及其归纳证明提要 |
| binomial coefficient | 二项式系数 | 与选取方法数对应 |
| Pascal's triangle | 帕斯卡三角形 | 二项式系数三角表 |
| complete bipartite graph | 完全二部图 | K_{n,n} |
| Mantel's theorem | 曼特尔定理 | 三角形存在性的边数阈值 |
| vacuously true | 空真 | 无满足前提对象时 |
| transfinite induction | 超限归纳法 | 扩展阅读 |
| backwards induction | 反向归纳法 | 从大指标向下推进 |
| double induction | 双重归纳法 | 分别对两个变量归纳 |
| strengthened induction hypothesis | 加强归纳假设 | 用更强命题完成归纳步骤 |


## 第五章《逻辑》统一术语

| 英文 | 中文标准译名 | 使用约定 |
|---|---|---|
| logic | 逻辑 | 区分有效推理与真实陈述 |
| statement / proposition (logic) | 命题 | 明确真或假；数学结果的“命题”依语境区别 |
| truth value | 真值 | 真（T）、假（F） |
| open sentence | 开放语句 | 指含有待指定对象而无确定真值的陈述 |
| conjunction | 合取 | P 且 Q；符号 ∧ |
| disjunction / inclusive or | 析取 / 包含式或 | 符号 ∨，允许两项都真 |
| exclusive or | 排他式或 | 恰好一个为真 |
| negation | 否定 | 统一使用 ¬P，原书也用 ~P |
| implication | 蕴涵 | P ⇒ Q；有条件命题性质 |
| biconditional | 双条件 | P ⇔ Q；当且仅当 |
| sufficient / necessary condition | 充分条件 / 必要条件 | P⇒Q：P充分、Q必要 |
| converse | 逆命题 | Q ⇒ P，不一定与原命题等价 |
| contrapositive | 逆否命题 | ¬Q ⇒ ¬P；与原蕴涵等价 |
| logically equivalent | 逻辑等价 | 两表达式真值表最后一列相同 |
| truth table | 真值表 | 穷举各种真假组合 |
| tautology | 重言式 | 在全部赋值中为真 |
| universal quantifier | 全称量词 | ∀；对所有/每一个 |
| existential quantifier | 存在量词 | ∃；存在至少一个 |
| vacuously true | 空真 | 与第三章译法一致 |
| De Morgan's laws for logic | 逻辑德摩根律 | 否定合取、析取的对应公式 |
| existential / universal proof | 存在性证明 / 全称性证明 | 全称证明任取对象 |
| constructive proof | 构造性证明 | 明确构造满足条件的实例 |
| non-constructive proof | 非构造性证明 | 证明存在性但未给出具体构造 |
| intermediate value theorem | 介值定理 | 连续函数变号则存在零点 |
| paradox | 悖论 | 与仅仅反直觉的现象区分 |
| Russell's paradox | 罗素悖论 | 关于无约束集合描述的矛盾 |
| Simpson's paradox | 辛普森悖论 | 分组合并导致的统计反转 |
| Grelling–Nelson paradox | 格雷林—纳尔逊悖论 | 词语自指悖论 |
| sequence / convergence | 数列 / 收敛 | 统一极限符号 a_n→a |
| limit | 极限 | 采用 ε–N 量词定义 |
| epsilon–N proof | ε–N 证明 | 先任取 ε，再选取合适 N |


## 第六章《逆否命题》新增和复核术语

| 英文 | 统一中文译名 | 与前五章的一致性要求 |
|---|---|---|
| the contrapositive | 逆否命题 | P⇒Q 的逆否为 ¬Q⇒¬P |
| proof by contraposition | 逆否证明法 | 区分“逆否命题”的陈述和证明技巧 |
| converse | 逆命题 | Q⇒P，不能误认为逆否 |
| inverse (of implication) | 否命题 | ¬P⇒¬Q，不一定与原命题逻辑等价 |
| logically equivalent | 逻辑等价 | 逆否命题与原蕴涵同真同假 |
| Wason selection task | 沃森选择任务 | 卡片 3、8、T、H |
| without loss of generality (WLOG) | 不失一般性 | 只有真正对称的情形才能略去 |
| symmetry | 对称性 | 为省略完全相同的第二情形提供依据 |
| prime / divisibility | 素数 / 整除 | p∤a 为“不整除”，不是 p/a 的除法 |
| proof sketch / proof idea | 证明提要 / 证明思路 | 统一前三章已有译法 |
| quadratic formula | 一元二次方程求根公式 | 可作为探索思路，不必硬塞入证明 |
| mathematical statement | 数学命题 | 可真可假，区别结果环境“命题” |
| pigeonhole principle | 抽屉原理 | 与第 1 章一致 |
| corollary | 推论 | 定理直接推得的新结果 |
| named theorem | 有专门名称的定理 | 保留原著定理名称对照 |
| proof by contradiction | 反证法 | 第 7 章主题，不与逆否证明法混淆 |
| proof self-review | 证明自我审查 | 数学检查用语，非数学结构术语 |


## 第七章《反证法》与博弈论专题统一术语

| 英文 | 中文统一译名 | 用法与边界 |
|---|---|---|
| contradiction / proof by contradiction | 矛盾 / 反证法 | 反设前提与结论的否定，推出无法成立的事实 |
| reductio ad absurdum | 归谬法 | 拉丁语“归结为荒谬” |
| minimal counterexample | 最小反例 | 与第四章强归纳法有密切关系 |
| well-ordering principle | 良序原理 | 非空自然数子集存在最小元素 |
| direct proof | 直接证明法 | 区分逆否证明法及反证法 |
| proof by contrapositive | 逆否证明法 | 直接证明 ¬Q⇒¬P |
| infinite primes | 素数有无穷多个 | 欧几里得的经典证明 |
| Pythagorean theorem | 勾股定理 | 又称毕达哥拉斯定理 |
| irrational / algebraic / transcendental | 无理数 / 代数数 / 超越数 | Liouville 常数译“刘维尔常数” |
| halting problem | 停机问题 | 程序对给定输入是否终止 |
| undecidability | 不可判定性 | 不存在对全部输入都正确并停机的判定算法 |
| diagonal argument | 对角线论证 | 本章 T(T) 的核心自指结构 |
| division algorithm | 除法算法 | 存在唯一 q,r，0≤r<m |
| game theory | 博弈论 | 与数学证明技巧衔接的专题 |
| rational actor | 理性行为人 | 按所给偏好排序选择策略 |
| payoff matrix / normal form | 收益矩阵 / 策略式博弈 | 本章修复了原稿非对角的收益错误 |
| cooperative / non-cooperative | 合作博弈 / 非合作博弈 | 非合作不一定禁止沟通，重在策略及约束模型 |
| extensive form | 扩展式博弈 | 常用博弈树 |
| sequential / simultaneous | 序贯博弈 / 同时博弈 | 决策顺序、信息结构不同 |
| zero-sum / non-zero-sum | 零和 / 非零和 | 零和指玩家收益总和为零 |
| symmetric game | 对称博弈 | 交换玩家身份后收益结构一致 |
| Nash equilibrium | 纳什均衡 | 无人可单方改变策略来严格提高自己的收益 |
| pure / mixed strategy | 纯策略 / 混合策略 | 有限博弈的存在定理一般需允许混合策略 |
| minimax theorem | 极小极大定理 | 有限双人零和博弈、允许混合策略 |
| game value | 博弈的值 | 均衡期望收益的特征值 |
| prisoner's dilemma | 囚徒困境 | 理性个体策略与整体更优结果的冲突 |
| Chomp / strategy-stealing argument | 吃巧克力（Chomp）/ 策略窃取论证 | 毒块在左上角、非毒块行列删除 |
| nonconstructive proof | 非构造性证明 | 证明策略存在但不一定给出具体做法 |
| pairwise coprime | 两两互素 | 严格区分“所有项共同互素” |
| magic square | 幻方 | 习题 7.15 按 PDF 原图复原 |


## 第八章《函数》与《基数导论》术语

| English | 统一中文 | 严格用法 |
|---|---|---|
| function / map | 函数 / 映射 | 每个定义域元素恰有一个陪域输出 |
| domain | 定义域 | 有效输入的集合 |
| codomain | 陪域 | 函数定义中明确声明的目标集合 |
| range / image | 值域 / 像 | 实际命中的输出集合；集合的像 f(X) 更一般 |
| existence and uniqueness | 存在性与唯一性 | 区分输入端与输出端条件 |
| floor function | 下取整函数 | 记作 ⌊x⌋ |
| injective / injection / one-to-one | 单射 / 单射函数 / 一一映射 | 不同输入不同输出；不能简写为双射 |
| surjective / surjection / onto | 满射 / 满射函数 / 映上 | 陪域每一元素都有原像 |
| bijective / bijection | 双射 / 双射函数 | 同时单射、满射；集合元素一一配对 |
| Cartesian product | 笛卡尔积 | A×B |
| functional pigeonhole principle | 函数形式的抽屉原理 | 8.10，原著俏皮称 func-y |
| composition | 复合函数 | (f∘g)(x)=f(g(x))，先 g 后 f |
| corollary | 推论 | 本章 8.15 与定理共享编号 |
| identity function | 恒等函数 | i_A(x)=x |
| inverse function | 逆函数 | 必须满足两方向复合均为恒等函数 |
| invertibility | 可逆性 | 可逆当且仅当双射 |
| arctangent | 反正切函数 | arctan |
| natural logarithm | 自然对数函数 | ln |
| lossless compression | 无损压缩 | 恢复原文件且不产生歧义 |
| cardinality | 基数 | 用集合等势讨论无限规模 |
| bijection principle | 双射原理 | 两集合等势当且仅当存在双射 |
| countably infinite / uncountable | 可数无限 / 不可数 | 一般“可数”也可能包括有限集 |
| Hilbert's Hotel | 希尔伯特旅馆 | 无限集合的经典思想实验 |
| Cantor's diagonal argument | 康托尔对角线论证 | 逐位构造列表之外的实数 |
| permutation | 置换 | 必须是 A→A 的双射；原稿遗漏双射条件 |
| image of subset | 子集的像 | f(X) |
| preimage / inverse image | 原像 / 逆像 | f^{-1}(Y) 不要求逆函数存在 |
| type mismatch / ill-posed expression | 类型不匹配 / 表达式不适定 | 习题 8.9、8.30(d) |


## 第九章《关系》术语（2026-10-22）

| 英文 | 标准中文 | 说明 |
|---|---|---|
| relation | 关系、二元关系 | 集合 A×B 的任意子集；一般不要求输出存在或唯一 |
| ordered pair | 有序对 | (a,b) 与 (b,a) 一般不同 |
| partition | 划分 | 非空子集覆盖全集且两两不交 |
| equivalence relation | 等价关系 | 自反、对称、传递 |
| reflexive | 自反性 | 对所有 a，有 a∼a |
| symmetric | 对称性 | a∼b 蕴涵 b∼a |
| transitive | 传递性 | a∼b、b∼c 蕴涵 a∼c |
| equivalence class | 等价类 | [a]={b:a∼b} |
| class (general relation) | 类 | 不一定为等价类，不必包含代表元 |
| well-defined | 良定义 | 相关规则须有严格类型与输入条件 |
| modulo-5 equivalence | 模5同余 | 5 个类恰好划分整数 |
| floor function | 下取整函数 | [n,n+1) 是相应等价类 |
| abstraction and generalization | 抽象与一般化 | 忽略非本质细节，保留结构公理 |
| function graph | 函数图像、有序对图像 | {(a,f(a)):a∈A} |
| relation from A to B | 从 A 到 B 的关系 | 允许任意子集 R⊆A×B |
| partial order / poset | 偏序关系 / 偏序集 | 自反、反对称、传递 |
| antisymmetric | 反对称性 | a≲b 且 b≲a 推出 a=b；不同于“不对称” |
| incomparable | 不可比较 | a≲b 与 b≲a 均不成立 |
| Hasse diagram | 哈斯图 | 表示有限偏序的覆盖关系 |
| cover relation | 覆盖关系 | 无严格中间元素的偏序比较 |
| empty truth / vacuous truth | 空真 | 条件句前提失败时仍可真 |
| congruence class | 同余类 | 等价类的整除特例 |
| relation intersection / union | 关系交集 / 并集 | 交保留等价关系；并不一定保留传递性 |
| source theorem correction | 原著定理校勘 | 9.5 严格表述须加入 a∈[a] 条件 |
| mathematician Évariste Galois | 埃瓦里斯特·伽罗瓦 | 作者介绍群论史时提及 |


## 群论导论（第 10 轮）术语

| English | 中文标准译法 | 用法与条件 |
|---|---|---|
| group | 群 | 集合配二元运算，满足封闭、单位元、逆元、结合律 |
| binary operation | 二元运算 | 从 G×G 到 G 的运算 |
| closure | 封闭性 | a,b∈G 则 a*b∈G |
| identity element | 单位元 | 双侧单位元，原著命题 9.18 证明其唯一 |
| inverse element | 逆元 | a*b=b*a=e |
| associativity | 结合律 | (a*b)*c=a*(b*c) |
| commutativity | 交换律 | 并非一般群的公理 |
| abelian group | 阿贝尔群 | 额外满足交换律 |
| integers under addition | 整数加法群 | Z 与加法 |
| nonzero reals under multiplication | 非零实数乘法群 | R 去掉零与乘法 |
| integers modulo six | 模 6 加法群 | Z_6，元素 1 可以生成全群 |
| invertible 2×2 matrices | 可逆实 2×2 矩阵群 | GL_2(R)，行列式不为零 |
| dihedral group | 二面体群 | 原著以 D_6 表示六阶正三角形对称群；部分教材采用 D_3 |
| rigid motion | 刚性变换 | 三角形旋转与翻转 |
| symmetric group | 对称群 | S_3 是三个元素的六种置换 |
| permutation | 置换 | 自身集合上的双射 |
| composition | 函数复合 | 必须明确先后施加顺序 |
| isomorphism | 同构 | 存在保持运算的双射 |
| cyclic group / generator | 循环群 / 生成元 | 某个元素反复组合生成全部元素 |
| order of a group | 群的阶 | 群的元素总数；区别单个群元的阶 |
| identity matrix | 单位矩阵 | I_2 |
| determinant | 行列式 | det(AB)=det(A)det(B) |

本节属于原著第九章附录；结果编号为 **9.17—9.18**，不新开第十章。保留作者的 D_6 命名，说明另一种 D_3 记法。
