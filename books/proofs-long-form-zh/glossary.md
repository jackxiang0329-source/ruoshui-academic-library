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
