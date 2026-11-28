# 第四章

## 级数

## 内容提要

## 一、复数项级数

## 1. 复数列的极限

复数列极限与实数列极限的定义形式上相同，复数列 $\{a_{n}\} = \{\alpha_{n} + i\beta_{n}\} (n = 1,2,\dots)$ 收敛于复数 $a = \alpha +i\beta$ 的充要条件为

$$
\lim _ {n \rightarrow \infty} \alpha_ {n} = \alpha , \quad \lim _ {n \rightarrow \infty} \beta_ {n} = \beta .
$$

因此，复数列极限的性质也与实数列极限的性质相似，并且可将复数列极限的计算问题转化为实数列极限的计算问题.

## 2. 复数项级数

(1) 复数项级数敛散性与和的定义形式上也与实数项级数的相应概念相同.

(2) 复数项级数 $\sum_{n=1}^{\infty} \alpha_n (\alpha_n = a_n + ib_n)$ 收敛的充要条件是级数 $\sum_{n=1}^{\infty} a_n$ 与 $\sum_{n=1}^{\infty} b_n$ 同时收敛；级数 $\sum_{n=1}^{\infty} \alpha_n$ 收敛的必要条件是 $\lim_{n \to \infty} \alpha_n = 0$ .

(3) 若级数 $\sum_{n=1}^{\infty}\left|\alpha_{n}\right|$ 收敛，则称 $\sum_{n=1}^{\infty}\alpha_{n}$ 绝对收敛。若级数 $\sum_{n=1}^{\infty}\alpha_{n}$ 绝对收敛，则级数 $\sum_{n=1}^{\infty}\alpha_{n}$ 收敛（称之为绝对收敛准则）； $\sum_{n=1}^{\infty}\alpha_{n}$ 绝对收敛的充要条件是 $\sum_{n=1}^{\infty}a_{n}$ 与 $\sum_{n=1}^{\infty}b_{n}$ 同时绝对收敛。
结论(2)与(3)将判定复数项级数敛散性问题转化为判定实数项级数的敛散性问题。因此可以用实数项级数的各种收敛准则（例如，比值法与根值法等）来判定复数项级数的敛散性。

## 二、幂级数

## 1. 函数项级数与幂级数

设 $\{f_n(z)\}$ 为定义在区域 $D$ 内的复函数列

表达式

$$
\sum_ {n = 1} ^ {\infty} f _ {n} (z) = f _ {1} (z) + f _ {2} (z) + \dots + f _ {n} (z) + \dots
$$

称为复变函数项级数，

$$
S _ {n} (z) = f _ {1} (z) + f _ {2} (z) + \dots f _ {n} (z)
$$

称为级数部分和.

若 $z_0 \in D$ ，极限 $\lim_{n \to \infty} S_n(z_0) = S(z_0)$ 存在，则称函数项级数在点 $z_0$ 收敛。 $S(z_0)$ 称为它的和。如果级数在 $D$ 内处处收敛，那么它的和一定是 $z$ 的一个函数 $S(z)$ 

$$
S (z) = f _ {1} (z) + f _ {2} (z) + \dots + f _ {n} (z) + \dots
$$

$S(z)$ 称为级数 $\sum_{n=1}^{\infty} f_{n}(z)$ 的和函数. 当

$$
f _ {n} (z) = c _ {n - 1} (z - a) ^ {n - 1}
$$

或

$$
f _ {n} (z) = c _ {n - 1} z ^ {n - 1}
$$

时,函数项级数为

$$
\begin{array}{r l} \sum_ {n = 0} ^ {\infty} c _ {n} (z - a) ^ {n} & = c _ {0} + c _ {1} (z - a) + c _ {2} (z - a) ^ {2} + \dots \\ & + c _ {n} (z - a) ^ {n} + \dots \end{array}
$$

或

$$
\sum_ {n = 0} ^ {\infty} c _ {n} z ^ {n} = c _ {0} + c _ {1} z + c _ {2} z ^ {2} + \dots + c _ {n} z ^ {n} + \dots
$$

这种级数称为幂级数,其中 a 为定复数.

(1) 若 $\sum_{n=0}^{\infty} c_n z^n$ 在 $z_0 \neq 0$ 点收敛, 则 $\sum_{n=0}^{\infty} c_n z^n$ 在 $|z| < |z_0|$ 内绝对收敛——阿贝尔定理.

(2) 若 $\sum_{n=0}^{\infty}c_{n}z^{n}$ 在 $z_{1}\neq0$ 点发散；则必在圆 $|z|>|z_{1}|$ 外发散.

（3）任何幂级数 $\sum_{n = 0}^{\infty}c_nz^n$ 必出现且只出现以下三种情形之一：

①仅在 z=0 收敛；

②在整个 z 平面收敛；

③存在 R>0，当 $|z|<R$ 时收敛，当 $|z|>R$ 时发散.

称 $R$ 为幂级数 $\sum_{n=0}^\infty c_nz^n$ 的收敛半径；$0<R<\infty$ 时 $|z|=R$ 为收敛圆。

前两种情形的收敛半径分别为 $0$ 和 $+\infty$。

综上,我们有:幂级数 $\sum_{n=0}^{\infty}c_{n}z^{n}$ 在收敛圆 $|z|=R$ 内不仅收敛而且绝对收敛,在收敛圆外发散,在收敛圆 $|z|=R$ 上则不一定.

## 2. 收敛半径的求法

设幂级数 $\sum_{n=0}^{\infty} c_n (z - a)^n$ 的和函数为 $f(z)$ , 其收敛半径为 $R$ , 我们有

(1) 比值法(D'Alembert)

若 $\lim_{n\to \infty}\left|\frac{c_{n + 1}}{c_n}\right| = \lambda \neq 0$ ，则 $R = \frac{1}{\lambda}$ 

## (2) 根值法(Cauchy)

若 $\lim_{n\to \infty}\sqrt[n]{|c_n|} = \mathrm{e}\neq 0$ ，则 $R = \frac{1}{\mathrm{e}}.$ 

## (3)柯西—阿达玛(Cauchy—Hadamard)定理

若 $\lim_{n\to \infty}\sqrt[n]{|c_n|} = e\neq 0$ ，则 $R = \frac{1}{e}$ 

当 e=0 时, $R=\infty$ ; 当 e=∞ 时, R=0.

(4) 设 b 是 $f(z)$ 的奇点中距离 a 最近的一个奇点，则 $\left|a-b\right|=R$ 即为 $\sum_{n=0}^{\infty}c_{n}(z-a)^{n}$ 的收敛半径.

## 3. 幂级数的运算性质

## (1)代数运算性质

设幂级数 $\sum_{n=0}^{\infty} a_n z^n$ 与 $\sum_{n=0}^{\infty} b_n z^n$ 的收敛半径分别为 $R_1$ 与 $R_2$ , 令 $R = \min(R_1, R_2)$ , 则当 $|z| < R$ 时,

$\sum_{n=0}^{\infty} (\alpha a_n + \beta b_n) z^n = \alpha \sum_{n=0}^{\infty} a_n z^n + \beta \sum_{n=0}^{\infty} b_n z^n$ (线性运算)

$\left(\sum_{n=0}^{\infty}a_{n}z^{n}\right)\left(\sum_{n=0}^{\infty}b_{n}z^{n}\right)=\sum_{n=0}^{\infty}(a_{n}b_{0}+a_{n-1}b_{1}+\cdots+a_{0}b_{n})z^{n}$ （乘积运算）

## (2) 复合运算性质

设当 $|\zeta| < r$ 时， $f(\zeta) = \sum_{n=0}^{\infty} a_n \zeta^n$ ，当 $|z| < R$ 时， $\zeta = g(z)$ 解析且 $|g(z)| < r$ ，则当 $|z| < R$ 时， $f[g(z)] = \sum_{n=0}^{\infty} a_n [g(z)]^n$ .

## (3) 分析运算性质

设幂级数 $\sum_{n=0}^{\infty} a_n z^n$ 的收敛半径为 $R \neq 0$ , 则

① 它的和函数 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 是收敛圆 $|z| < R$ 内的解析函数；

② 在收敛圆内可逐项求导, 即

$$
\begin{array}{r l} f ^ {\prime} (z) & = \sum_ {n = 0} ^ {\infty} n a _ {n} z ^ {n - 1} \\ & = a _ {1} + 2 a _ {2} z + 3 a _ {3} z ^ {2} + \dots + n a _ {n} z ^ {n - 1} + \dots , | z | <   R; \end{array}
$$

③ 在收敛圆内可逐项积分, 即

$$
\int_ {0} ^ {z} f (z) \mathrm{d} z = \sum_ {n = 0} ^ {\infty} \int_ {0} ^ {z} a _ {n} z ^ {n} \mathrm{d} z = \sum_ {n = 0} ^ {\infty} \frac {a _ {n}}{n + 1} z ^ {n + 1}, | z | <   R.
$$

其中，z 为收敛圆中任意一点.

## 三、泰勒(Taylor)级数

## 1. 泰勒展开定理

如果函数 $f(z)$ 在圆域 $|z-\alpha|<R$ 内解析, 那么在此圆内 $f(z)$ 可以展开成幂级数:

$$
f (z) = \sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} (\alpha)}{n !} (z - \alpha) ^ {n}
$$

而且展开式是惟一的.

应该指出,如果 $f(z)$ 在点 $\alpha$ 解析,那么使 $f(z)$ 在 $\alpha$ 的泰勒展开式成立的圆域半径等于点 $\alpha$ 到 $f(z)$ 的奇点之间的最短距离.此外幂级数的和函数在收敛圆周上至少有一个奇点.函数 $f(z)$ 在点 $\alpha$ 解析等价于 $f(z)$ 在 $\alpha$ 的邻域内可以展开成幂级数 $\sum_{n=0}^{\infty}\frac{f^{(n)}(\alpha)}{n!}(z-\alpha)^{n}.$ 

## 2. 函数展开成泰勒级数的方法

直接法(直接用泰勒定理)与间接法.所谓间接法就是根据函数的幂级数展开式的惟一性,利用一些已知函数的幂级数展开式[如 $\frac{1}{1-z},e^{z},\sin z,\cos z,\ln(1+z),(1+z)^{\alpha}(\alpha$ 为复数)等函数的幂级数展开式],通过对幂级数进行变量代换,四则运算和分析运算(逐项求导,逐项积分等),求出所给函数的幂级数展开式.

## 四、洛朗(Laurent)级数

1. 双边幂级数 $\sum_{n = -\infty}^{\infty} c_n (z - \alpha)^n$ 

双边幂级数的收敛域为圆环 $r < |z - \alpha| < R$ ，其内外半径 $r$ 与 $R$ 可分别由幂级数 $\sum_{n=0}^{\infty} c_{-n}(z - \alpha)^{-n}$ 与 $\sum_{n=0}^{\infty} c_n(z - \alpha)^n$ 的收敛半径来确定。在收敛圆环内，双边幂级数具有与幂级数一样的运算和性质。

## 2. 洛朗展开定理

在圆环 $r < |z - \alpha| < R (r \geqslant 0, R \leqslant +\infty)$ 内解析的函数 $f(z)$ 必可展开成如下的双边幂级数（称为洛朗级数）

$$
f (z) = \sum_ {n = - \infty} ^ {\infty} c _ {n} (z - \alpha) ^ {n}
$$

其中

$$
c _ {n} = \frac {1}{2 \pi i} \oint_ {\Gamma} \frac {f (z)}{(z - \alpha) ^ {n + 1}} \mathrm{d} z (n = 0, \pm 1, \pm 2, \dots)
$$

$\Gamma$ 为圆环内绕 $\alpha$ 的任何一条正向简单闭曲线，并且展开式是惟一的.

## 3. 函数展开成洛朗级数的方法

洛朗级数是泰勒级数的推广. 圆环内解析函数展开成洛朗级数的一般方法并不是按照上面公式计算洛朗系数 $c_{n}$ 进行, 而主要是根据洛朗级数展开式的惟一性, 利用已知的幂级数展开式去求所需要的洛朗展开式.

## 典型例题与解题技巧

【例 1】 考察下列级数是否收敛？是否绝对收敛？

(1) $\sum_{n=1}^{\infty}\left(1 - \frac{1}{n^2}\right)\mathrm{e}^{i\frac{\pi}{n}};$ (2) $\sum_{n=1}^{\infty}\frac{1+(-i)^{2n+1}}{n};$ (3) $\sum_{n=1}^{\infty}\frac{n^2}{5^2}(1+2i)^n;$ (4) $\sum_{n=1}^{\infty}\frac{(1+i)^n}{2^{\frac{n}{2}}\cos in}.$ 

## 解题分析 此题考察级数收敛、发散、绝对收敛的判别方法.

(1) 由于 $\alpha_{n} = (1 - \frac{1}{n^{2}})\mathrm{e}^{i\frac{\pi}{n}} = \left(1 - \frac{1}{n^{2}}\right)\left(\cos \frac{\pi}{n} + \mathrm{i}\sin \frac{\pi}{n}\right)$ , 所以 $a_{n} = (1 - \frac{1}{n^{2}})\cos \frac{\pi}{n}, b_{n} = (1 - \frac{1}{n^{2}})\sin \frac{\pi}{n}$ 从而有 $\lim_{n\to \infty}a_n = 1, \lim_{n\to \infty}b_n = 0$ ，因 $\lim_{n\to \infty}a_n = 1 \neq 0$ ，故该级数发散.

(2) 显然 $\lim_{n\to\infty}\alpha_{n}=0$ . 但是, 由于

$$
\alpha_ {n} = \frac {1 + (- i) ^ {2 n + 1}}{n} = \frac {1 - (- 1) ^ {n} i}{n}
$$

级数 $\sum_{n=1}^{\infty} a_n = \sum_{n=1}^{\infty} \frac{1}{n}$ 发散，级数 $\sum_{n=1}^{\infty} b_n = \sum_{n=1}^{\infty} (-1)^n \frac{1}{n}$ 收敛，故原级数必发散.

(3)由于很难分离出 $\alpha_{n} = \frac{n^{2}}{5^{n}} (1 + 2\mathrm{i})^{n}$ 的实部与虚部，故采用绝对收敛准则. 易见 $|\alpha_{n}| = n^{2}\left(\frac{1}{\sqrt{5}}\right)^{n}$ ，且

$$
\lim _ {n \rightarrow \infty} \sqrt [ n ]{| \alpha_ {n} |} = \lim _ {n \rightarrow \infty} \sqrt [ n ]{n ^ {2}} \cdot \frac {1}{\sqrt {5}} = \frac {1}{\sqrt {5}} <   1
$$

## 根据正项级数的根值法, 故知原级数收敛, 而且绝对收敛.

(4) 由于 $|\alpha_{n}| = \left|\frac{(1 + i)^{n}}{2^{\frac{n}{2}}\cos in}\right| = \frac{2^{n / 2}}{2^{n / 2}\mathrm{ch}n} = \frac{2}{\mathrm{e}^{n} + \mathrm{e}^{-n}} < \frac{2}{\mathrm{e}^{n}}$ ，而级数 $\sum_{n=1}^{\infty} \frac{2}{\mathrm{e}^{n}}$ 是一收敛的等比级数，根据正项级数的比较准则，故知原级数绝对收敛.

【例2】设 $\sum_{n=1}^{\infty} C_n z^n$ 的收敛半径为 $R > 0$ ，并且在收敛圆周上一点绝对收敛。试证明这个级数对于所有的点 $z(|z| \leqslant R)$ 为绝对收敛。

分析 此题需分情况讨论.

证明 (1) 当 $|z| < R$ 时, 设 $z_0$ 是圆周 $|z| = R$ 上一点, $|z_0| = R$ , 且在 $z_0$ 点 $\sum_{n=1}^{\infty} C_n z^n$ 绝对收敛, 即级数 $\sum_{n=1}^{\infty} |C_n| \cdot |z_0|^n$ 收敛.

由于 $|z| < R$ ，所以 $|z / z_0| < 1.$ 于是有

$$
\begin{array}{r l} \sum_ {n = 1} ^ {\infty} | C _ {n} z ^ {n} | & = \sum_ {n = 1} ^ {\infty} | C _ {n} | \bullet | z ^ {n} | \\ & = \sum_ {n = 1} ^ {\infty} | C _ {n} | \bullet | z _ {0} | ^ {n} \bullet | z / z _ {0} | ^ {n} \\ & \leqslant \sum_ {n = 1} ^ {\infty} | C _ {n} | \bullet | z _ {0} | ^ {n} \end{array}
$$

由于 $\sum_{n=1}^{\infty}\left|C_n\right|\cdot\left|z_0\right|^n$ 收敛, 所以 $\sum_{n=1}^{\infty}\left|C_n z^n\right|$ 收敛. 故得级数 $\sum_{n=1}^{\infty}C_n z^n$ 绝对收敛.

(2) 当 $|z|=R$ 时, 由于 $|z_{0}|=R$ , 故对于满足条件 $|z|=R$ 的点 z 而言, 级数

$$
\begin{array}{r l} \sum_ {n = 0} ^ {\infty} | C _ {n} z ^ {n} | & = \sum_ {n = 0} ^ {\infty} | C _ {n} | | z | ^ {n} = \sum_ {n = 0} ^ {\infty} | C _ {n} | | R | ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} | C _ {n} | | z _ {0} | ^ {n} \end{array}
$$

而 $\sum_{n=0}^{\infty}|C_n||z_0|^n$ 收敛. 所以 $\sum_{n=0}^{\infty}|C_n z^n|$ 收敛, 从而 $\sum_{n=0}^{\infty} C_n z^n$ 绝对收敛.

【例 3】设 m 为非负整数,试证对所有的 z,幂级数

$$
1 + \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n ! \prod_ {j = 1} ^ {n} (m + j)}
$$

的和函数 $w(z)$ 满足如下微分方程

$$
z \frac {\mathrm{d} ^ {2} w}{\mathrm{d} z ^ {2}} + (1 + m) \frac {\mathrm{d} w}{\mathrm{d} z} - w = 0
$$

分析 按题意,首先要验证所给幂级数的收敛半径 $R=+\infty$ (以保证对所有的z,和函数存在),其次证明对所有的z,和函数 $w(z)$ 满足所给的方程.而这一点只需要利用幂级数的逐项求导性以及幂级数的运算性质即可完成.

证明 由比值法可知所给幂级数的收敛半径 $R$ 为

$$
\begin{array}{l}R = \lim _ {n \rightarrow \infty} \frac {(n + 1) ! \prod_ {j = 1} ^ {n + 1} (m + j)}{n ! \prod_ {j = 1} ^ {n} (m + j)}\\= \lim _ {n \rightarrow \infty} (n + 1) (m + n + 1) = + \infty\end{array}
$$

所以和函数 $w(z)$ 在 $|z| < +\infty$ 内解析，且

$$
\begin{array}{r l} \frac {\mathrm{d} w}{\mathrm{d} z} & = \sum_ {n = 1} ^ {\infty} \frac {n z ^ {n - 1}}{n ! \prod_ {j = 1} ^ {n} (m + j)} \\ & = \frac {1}{m + 1} + \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n ! \prod_ {j = 1} ^ {n + 1} (m + j)} \end{array}
$$

$$
\frac {\mathrm{d} ^ {2} w}{\mathrm{d} z ^ {2}} = \sum_ {n = 1} ^ {\infty} \frac {n z ^ {n - 1}}{n ! \prod_ {j = 1} ^ {n + 1} (m + j)}
$$

于是由幂级数的运算易知,对所有 $z(\text{即}|z|<+\infty)$ 

$$
\begin{array}{l} z \frac {\mathrm{d} ^ {2} w}{\mathrm{d} z ^ {2}} + (1 + m) \frac {\mathrm{d} w}{\mathrm{d} z} - w \\ = \sum_ {n = 1} ^ {\infty} \frac {n z ^ {n}}{n ! \prod_ {j = 1} ^ {n + 1} (m + j)} + 1 + (1 + m) \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n ! \prod_ {j = 1} ^ {n + 1} (m + j)} \\ - 1 - \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n ! \prod_ {j = 1} ^ {n} (m + j)} \end{array}
$$

$$
= \sum_ {n = 1} ^ {\infty} \frac {n + (m + 1) - (m + n + 1)}{n ! \prod_ {j = 1} ^ {n + 1} (m + j)} z ^ {n} = 0
$$

## 【例4】将下例函数在指定圆环内展成洛朗级数

(1) $\frac{z+1}{z^{2}(z-1)}$ , 0<|z|<1, 1<|z|<+\infty; 

$$
(2) \frac {z ^ {2} - 2 z + 5}{(z - 2) (z ^ {2} + 1)}, \quad 1 <   | z | <   2.
$$

解题分析 利用级数展开的基本方法.

解题过程 (1) 当 $0 < |z| < 1$ 时

$$
\begin{array}{r l} \frac {z + 1}{z ^ {2} (z - 1)} & = \frac {z - 1 + 2}{z ^ {2} (z - 1)} = \frac {1}{z ^ {2}} (1 + \frac {2}{z - 1}) \\ & = \frac {1}{z ^ {2}} (1 - \frac {2}{1 - z}) = \frac {1}{z ^ {2}} (1 - 2 \sum_ {n = 0} ^ {\infty} z ^ {n}) \\ & = \frac {1}{z ^ {2}} - 2 \sum_ {n = 0} ^ {\infty} z ^ {n - 1} \end{array}
$$

当 $1 < |z| < +\infty$ 时， $|\frac{1}{z}| < 1$ 

$$
\begin{array}{r l} \frac {z + 1}{z ^ {2} (z - 1)} & = \frac {1}{z ^ {2}} \left[ 1 + \frac {2}{z} \cdot \frac {1}{1 - \frac {1}{z}} \right] \\ & = \frac {1}{z ^ {2}} \left[ 1 + \frac {2}{z} \sum_ {\mathrm{n} = 0} ^ {\infty} (\frac {1}{z}) ^ {\mathrm{n}} \right] \\ & = \frac {1}{z ^ {2}} + 2 \sum_ {\mathrm{n} = 0} ^ {\infty} \frac {1}{z ^ {n + 3}} \end{array}
$$

$$
(2) \frac {z ^ {2} - 2 z + 5}{(z - 2) (z ^ {2} + 1)} = \frac {1}{z - 2} - \frac {2}{z ^ {2} + 1}
$$

当 $1 < |z| < 2$ 时

$$
\mid \frac {1}{z} \mid <   1 \quad \text {且} \quad \left| \frac {z}{2} \right| <   1
$$

$$
\therefore \frac {1}{z - 2} = - \frac {\frac {1}{2}}{1 - \frac {z}{2}} = - \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{2 ^ {n + 1}}
$$

$$
\begin{array}{r l} \frac {2}{z ^ {2} + 1} & = \frac {2}{z ^ {2}} \cdot \frac {1}{1 + \frac {1}{z ^ {2}}} = \frac {2}{z ^ {2}} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{z ^ {2 n}} \\ & = 2 \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{z ^ {2 n + 2}} \\ \therefore \frac {z ^ {2} - 2 z + 5}{(z - 2) (z ^ {2} + 1)} & = 2 \sum_ {n = 0} ^ {\infty} (- 1) ^ {n + 1} \frac {1}{z ^ {2 n + 2}} - \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{2 ^ {n + 1}} \end{array}
$$

【例 5】 求下列幂级数的收敛半径.

(1) $\sum_{n=1}^{\infty}(1 - \mathrm{i})^{n-1}\frac{(2n-1)}{2^n}z^{2n-1}$ ; 

(2) $\sum_{n=1}^{\infty}\left(\frac{\mathrm{i}}{n}\right)^{n}(z-1)^{n(n+1)}$ . 

解题分析 本题有 $a_{n} = 0$ 的情形, 不能套用公式

$$
R = \lim _ {n \to \infty} \left| \frac {a _ {n}}{a _ {n + 1}} \right| \quad \text {或} \quad \frac {1}{R} = \lim _ {n \to \infty} \sqrt [ n ]{| a _ {n} |}.
$$

但仍可用比值收敛法或根值收敛法求收敛半径.

解题过程 (1) 记 $f_{n}(z) = (1 - \mathrm{i})^{n - 1}\frac{(2n - 1)}{2^{n}} z^{2n - 1}$ , 则

$$
\lim _ {n \rightarrow \infty} \left| \frac {f _ {n + 1} (z)}{f _ {n} (z)} \right| = \lim _ {n \rightarrow \infty} \sqrt {2} \frac {(2 n + 1) 2 ^ {n} | z | ^ {2 n + 1}}{(2 n - 1) 2 ^ {n + 1} | z | ^ {2 n - 1}} = \frac {\sqrt {2}}{2} | z | ^ {2}
$$

当 $\frac{1}{\sqrt{2}} |z|^2 < 1$ 即 $|z| < \sqrt[4]{2}$ 时，幂级数绝对收敛；当 $\frac{\sqrt{2}}{2}$ 

$$
\mid z \mid^ {2} > 1
$$

$$
| z | > \sqrt [ 4 ]{2}
$$

敛半径为 $R = \sqrt[4]{2}$ .

(2) 记 $f_{n}(z) = \left(\frac{\mathrm{i}}{n}\right)^{n}(z - 1)^{n(n + 1)}$ ，则

$$
\begin{array}{r l} {\underset {n \to \infty} {\lim} \sqrt [ n ]{\left| f _ {n} (z) \right|}} & {= \underset {n \to \infty} {\lim} \sqrt [ n ]{\left| \frac {(z - 1) ^ {n (n + 1)}}{n ^ {n}} \right|}} \\ & {= \underset {n \to \infty} {\lim} \frac {\mid z - 1 \mid^ {n + 1}}{n}} \\ & {= \left\{ \begin{array}{l l} {0, \text {若} \mid z - 1 \mid \leqslant 1} \\ {\infty , \text {若} \mid z - 1 \mid > 1} \end{array} \right.} \end{array}
$$

所以，当且仅当 $|z - 1| \leqslant 1$ 时幂数级数绝对收敛. 故该幂级数的收敛半径 $R = 1$ .

## 历年考研真题评析

【题1】求洛朗级数 $\sum_{n = -\infty}^{+\infty}4^{-|n|}(z - 1)^n$ 的收敛域.（东北大学2005年）.

解题分析 先把该洛朗级数分为两部分,再求收敛域的交集.

解题过程

$$
\sum_ {n = - \infty} ^ {+ \infty} 4 ^ {- | n |} (z - 1) ^ {n}
$$

$$
= \sum_ {n = 1} ^ {\infty} \left[ \frac {1}{4 (z - 1)} \right] ^ {n} + \sum_ {n = 0} ^ {\infty} \left(\frac {z - 1}{4}\right) ^ {n}
$$

而 $\sum_{n=1}^{\infty}\left[\frac{1}{4(z-1)}\right]^n$ 的收敛域为

$$
\left| \frac {\left[ \frac {1}{4 (z - 1)} \right] ^ {n + 1}}{\left[ \frac {1}{4 (z - 1)} \right] ^ {n}} \right| <   1
$$

即

$$
\mid z - 1 \mid > \frac {1}{4}
$$

$\sum_{n=0}^{\infty}\left(\frac{z-1}{4}\right)^{n}$ 的收敛域为

$$
\left| \frac {\left(\frac {z - 1}{4}\right) ^ {n + 1}}{\left(\frac {z - 1}{4}\right) ^ {n}} \right| <   1
$$

即

$$
\mid z - 1 \mid > 4
$$

故原级数收敛域为 $\frac{1}{4} < |z - 1| < 4$ .

【题2】将 $f(z) = \frac{1}{(z - a)(z - b)} (|b| > |a| > 0)$ 按下例指定区域 $G$ 展成洛朗级数.（上海交大2006年）

(1) $G:0<|a|<|z|<|b|$ ; (2) $G:|z|>|b|$ . 

解题分析 此题仍是基本方法的考查.

解题过程 $\frac{1}{(z - a)(z - b)} = \frac{1}{b - a}\left(\frac{1}{z - b} -\frac{1}{z - a}\right)$ 

(1) 当 $0 < |a| < |z| < |b|$ 时, $\left|\frac{a}{z}\right| < 1, \left|\frac{z}{b}\right| < 1$ .

所以

$$
\begin{array}{l} \frac {1}{(z - a) (z - b)} \\ = \frac {1}{b - a} \left[ - \frac {1}{b} \frac {1}{1 - \frac {z}{b}} - \frac {1}{z} \cdot \frac {1}{1 - \frac {a}{z}} \right] \\ = \frac {1}{b - a} \left[ - \frac {1}{b} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{b}\right) ^ {n} - \frac {1}{z} \sum_ {n = 0} ^ {\infty} \left(\frac {a}{z}\right) ^ {n} \right] \\ = \frac {1}{a - b} \left(\sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{b ^ {n + 1}} + \sum_ {n = 0} ^ {\infty} \frac {a ^ {n}}{z ^ {n + 1}}\right) \end{array}
$$

(2) 当 $|z| > |b|$ 时， $\left|\frac{b}{z}\right| < 1, \left|\frac{a}{z}\right| < 1$ 

所以 $\frac{1}{(z - a)(z - b)}$ 

$$
\begin{array}{l} = \frac {1}{b - a} \left(\frac {1}{z} \frac {1}{1 - \frac {b}{z}} - \frac {1}{z} \frac {1}{1 - \frac {a}{z}}\right) \\ = \frac {1}{b - a} \left[ \frac {1}{z} \sum_ {n = 0} ^ {\infty} \left(\frac {b}{z}\right) ^ {n} - \frac {1}{z} \sum_ {n = 0} ^ {\infty} \left(\frac {a}{z}\right) ^ {n} \right] \\ = \frac {1}{b - a} \sum_ {n = 0} ^ {\infty} \frac {b ^ {n} - a ^ {n}}{z ^ {n + 1}} \end{array}
$$

【题3】 $f(z) = \frac{1}{z^2 - 2z + 2}$ 在 $z = 0$ 解析，可展成 $f(z) = \sum_{k=0}^{\infty} C_k z^k$ 

## 求 $C_{k}$ 及收敛半径. (北京大学 2006 年)

解题分析 级数展开的考查.

解题过程 $f(z) = \frac{1}{z^2 - 2z + 2}$ $= \frac{1}{2\mathrm{i}}\left[\frac{1}{z - (1 + i)} -\frac{1}{z - (1 - i)}\right]$ 

$$
\begin{array}{l} = \frac {1}{2 i} \left[ \frac {1}{1 - i} \cdot \frac {1}{1 - \frac {z}{1 - i}} - \frac {1}{1 + i} \cdot \frac {1}{1 - \frac {z}{1 + i}} \right] \\ = \frac {1}{2 i} \left[ \frac {1}{1 - i} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{1 - i}\right) ^ {n} - \frac {1}{1 + i} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{1 + i}\right) ^ {n} \right] \\ = \frac {1}{2 i} \sum_ {n = 0} ^ {\infty} \left[ \frac {1}{(1 - i) ^ {n + 1}} - \frac {1}{(1 + i) ^ {n + 1}} \right] z ^ {n} \\ = \sum_ {n = 0} ^ {\infty} \frac {\sin \frac {(n + 1) \pi}{4}}{2 \frac {n + 1}{2}} z ^ {n} \end{array}
$$

故 $C_{k}=\frac{\sin\frac{(k+1)\pi}{4}}{2\frac{k+1}{2}},k=0,1,2\cdots$ 

又 $\lim_{k\to \infty}\sqrt[k]{|C_k|} = \frac{1}{\sqrt{2}}$ 故收敛半径为 $R = \sqrt{2}$ 

【题4】（1）求函数 $\frac{z^3 + 2z - 1}{z^2 - 4}$ 分别在区域 $0 < |z + 2| < 4$ 及 $|z - 2| > 4$ 的洛朗级数展开式；

(2) 求函数 $\frac{\ln z}{1-z^{2}}$ 在 $0<|z-1|<1$ 的洛朗级数展开式.
(浙江大学 2005 年)

解题分析 洛朗级数展开的考查.

解题过程 (1) $\frac{z^{3}+2z-1}{z^{2}-4}=z+\frac{13}{4(z+2)}+\frac{11}{4(z-2)}$ 

① 在区域 $0 < |z + 2| < 4$ 内， $0 < \frac{|z + 2|}{4} < 1$ 

$$
\frac {1}{z - 2} = - \frac {1}{4} \sum_ {k = 0} ^ {\infty} \left(\frac {z + 2}{4}\right) ^ {k},
$$

所以

$$
\frac {z ^ {3} + 2 z - 1}{z ^ {2} - 4} = z + \frac {1 3}{4 (z + 2)} - \frac {1 1}{4 ^ {2}} \sum_ {\mathrm{k} = 0} ^ {\infty} \left(\frac {\mathrm{z} + 2}{4}\right) ^ {\mathrm{k}}
$$

$$
\begin{array}{r l} & = \frac {1 3}{4 (z + 2)} - \frac {4 3}{4 ^ {2}} + \frac {5 3 (z + 2)}{4 ^ {3}} \\ & \quad - \frac {1 1 (z + 2) ^ {2}}{4 ^ {4}} \left[ 1 + \frac {z + 2}{4} + \frac {(z + 2) ^ {2}}{4 ^ {2}} + \dots \right] \end{array}
$$

② 在区域 $\left| z-2 \right| > 4$ 内， $\left| \frac{4}{z-2} \right| < 1$ ，

$$
\frac {1}{z + 2} = \frac {1}{z - 2} \sum_ {k = 0} ^ {\infty} \left(\frac {- 4}{z - 2}\right) ^ {k}
$$

所以 $\frac{z^{3}+2z-1}{z^{2}-4}=z+\frac{13}{4(z-2)}\sum_{k=0}^{\infty}\left(\frac{-4}{z-2}\right)^{k}+\frac{11}{4(z-2)}$ 

$$
\begin{array}{r l} & {(2) \frac {\ln z}{1 - z ^ {2}} = \frac {1}{2} \ln z \left(\frac {1}{z + 1} - \frac {1}{z - 1}\right)} \\ & {\ln z = \int_ {1} ^ {z} \frac {1}{z} \mathrm{d} z = \int_ {1} ^ {z} \frac {1}{1 + (z - 1)} \mathrm{d} z} \\ & {\quad = \int_ {1} ^ {z} \sum_ {k = 0} ^ {+ \infty} (- 1) ^ {k} (z - 1) ^ {k} \mathrm{d} z} \\ & {\quad = (z - 1) - \frac {(z - 1) ^ {2}}{2} + \frac {(z - 1) ^ {3}}{3} - \dots \frac {1}{z + 1}} \\ & {\quad = \frac {1}{(z - 1) + 2} = \frac {1}{2} \cdot \frac {1}{1 + \frac {z - 1}{2}}} \\ & {\quad = \frac {1}{2} \sum_ {k = 0} ^ {\infty} (- 1) ^ {k} \left(\frac {z - 1}{2}\right) ^ {k}} \end{array}
$$

$$
\begin{array}{r l} & {\text {所以} \frac {\ln z}{1 - z ^ {2}} = \frac {1}{2} \Big [ (z - 1) - \frac {(z - 1) ^ {2}}{2} + \frac {(z - 1) ^ {3}}{3} - \dots \Big ] \cdot} \\ & {\Big [ - \frac {1}{z - 1} + \frac {1}{2} - \frac {z - 1}{2 ^ {2}} + \frac {(z - 1) ^ {2}}{2 ^ {3}} - \frac {(z - 1) ^ {3}}{2 ^ {4}} - \dots \Big ]} \\ & {= \frac {1}{2} \Big [ - 1 + (z - 1) - \frac {5}{6} (z - 1) ^ {2} + \frac {2}{3} (z - 1) ^ {3} + \dots \Big ]} \end{array}
$$

【题 5】设函数 $f(z)$ 在区域 D 内解析, 证明: 如果对某一点 $z_{0} \in D$ 有 $f^{(n)}(z_{0}) = 0 \quad (n = 1, 2, \cdots)$ , 那么 $f(z)$ 在 D 内为常数. (东北大学 2005 年)

分析 利用解析及 Taylor 定理解题.

证明 $f(z)$ 在 $z_0$ 点解析，由定义， $\exists z_0$ 的某个邻域 $D$ ，使 $f(z)$ 在 $D$ 上处处解析.

由邻域的性质， $\exists \delta > 0$ ，使 $U_{\delta}(z_0) = \{z: |z - z_0| < \delta\} \subset D$ ，故 $f(z)$ 在

$U_{\delta}(z_{0})$ 内解析. 从而由 Taylor 定理有

$$
f (z) = \sum_ {k = 0} ^ {+ \infty} \frac {f ^ {(k)} \left(z _ {0}\right)}{k !} \left(z - z _ {0}\right) ^ {k}
$$

因为 $f^{(k)}(z_{0})=0(k=1,2,\cdots)$ 

所以 $f(z)=f(z_{0})$ ，命题得证.

## 课后习题全解

☐ 1. 下列数列 $\{\alpha_{n}\}$ 是否收敛? 如果收敛, 求出它们的极限:

1) $\alpha_{n}=\frac{1+ni}{1-ni};$ 

$$
2) \alpha_ {n} = \left(1 + \frac {i}{2}\right) ^ {- n};
$$

$$
3) \alpha_ {n} = (- 1) ^ {n} + \frac {i}{n + 1}; \quad 4) \alpha_ {n} = \mathrm{e} ^ {- n \pi i / 2};
$$

5) $\alpha_{n} = \frac{1}{n}\mathrm{e}^{-n\pi i / 2}$ . 

分析 充分掌握数列收敛的充分条件,以及发散的充分条件.

解 $1)\alpha_{n}=\frac{1+ni}{1-ni}=\frac{(1+ni)^{2}}{1+n^{2}}=\frac{1-n^{2}}{1+n^{2}}+\frac{2n}{1+n^{2}}i=a_{n}+b_{n}i$ 

$$
\lim _ {n \rightarrow \infty} a _ {n} = \lim _ {n \rightarrow \infty} \frac {1 - n ^ {2}}{1 + n ^ {2}} = - 1, \lim _ {n \rightarrow \infty} b _ {n} = \lim _ {n \rightarrow \infty} \frac {2 n}{1 + n ^ {2}} = 0
$$

所以 $\{\alpha_{n}\}$ 收敛于-1.

2）令 $x = 1, y = \frac{1}{2}, \varphi = \operatorname{arctg} \frac{1}{2}$ ，则

$$
r = \sqrt {1 ^ {2} + \left(\frac {1}{2}\right) ^ {2}} = \frac {\sqrt {5}}{2}
$$

$$
1 + \frac {i}{2} = \frac {\sqrt {5}}{2} \left(\frac {2}{\sqrt {5}} + i \frac {1}{\sqrt {5}}\right) = \frac {\sqrt {5}}{2} (\cos \varphi + \mathrm{i} \sin \varphi) = \frac {\sqrt {5}}{2} \mathrm{e} ^ {i \varphi}
$$

$$
\begin{array}{r l} \alpha_ {n} & = \left(1 + \frac {i}{2}\right) ^ {- n} = \left(\frac {\sqrt {5}}{2}\right) ^ {- n} \mathrm{e} ^ {- i n \varphi} \\ & = \left(\frac {\sqrt {5}}{2}\right) ^ {- n} (\cos n \varphi - \mathrm{i} \sin n \varphi) = \left(\frac {2}{\sqrt {5}}\right) ^ {n} (\cos n \varphi - \mathrm{i} \sin n \varphi) \end{array}
$$

因为 $\left|\frac{2}{\sqrt{5}}\right|<1,\quad\left|\cos n\varphi\right|\leqslant1,\quad\left|\sin n\varphi\right|\leqslant1$ 

所以 $\lim_{n\to \infty}a_n = \lim_{n\to \infty}\left(\frac{2}{\sqrt{5}}\right)^n\cos n\varphi = 0$ 

$$
\lim _ {n \rightarrow \infty} b _ {n} = \lim _ {n \rightarrow \infty} \left(\frac {2}{\sqrt {5}}\right) ^ {n} \sin n \varphi = 0
$$

所以 $\{\alpha_{n}\}$ 收敛于0.

3) $\lim_{n\to\infty}(-1)^{n}$ 不存在, $\lim_{n\to\infty}\frac{1}{n+1}=0$ 

根据数列收敛的充要条件知 $\{\alpha_{n}\}$ 发散.

$$
4) \alpha_ {n} = \mathrm{e} ^ {- \frac {n \pi i}{2}} = \cos \left(- \frac {n \pi}{2}\right) + \mathrm{i} \sin \left(- \frac {n \pi}{2}\right) = \cos \frac {n \pi}{2} - \mathrm{i} \sin \frac {n \pi}{2}
$$

$\lim_{n\to\infty}\cos\frac{n\pi}{2},\lim_{n\to\infty}\sin\frac{n\pi}{2}$ 均不存在,根据数列收敛的充要条件知 $\{\alpha_{n}\}$ 发散.

$$
\begin{array}{r l} 5) \alpha_ {n} & = \frac {1}{n} \mathrm{e} ^ {- \frac {n \pi i}{2}} \\ & = \frac {1}{n} \left[ \cos \left(- \frac {n \pi}{2}\right) + \mathrm{i} \sin \left(- \frac {n \pi}{2}\right) \right] \\ & = \frac {1}{n} \left(\cos \frac {n \pi}{2} - \mathrm{i} \sin \frac {n \pi}{2}\right) \end{array}
$$

因为 $\left|\sin \frac{n\pi}{2}\right| \leqslant 1, \left|\cos \frac{n\pi}{2}\right| \leqslant 1, \lim_{n\to \infty}\frac{1}{n} = 0$ 

所以

$$
\lim _ {n \rightarrow \infty} \frac {1}{n} \sin \frac {n \pi}{2} = 0, \lim _ {n \rightarrow \infty} \frac {1}{n} \cos \frac {n \pi}{2} = 0
$$

根据数列收敛的充要条件知 $\{\alpha_{n}\}$ 收敛于0.

○ 2. 证明：

$$
\lim _ {n \rightarrow \infty} \alpha^ {n} = \left\{\begin{array}{l l}0,&| \alpha | <   1,\\\infty ,&| \alpha | > 1,\\1,&\alpha = 1,\\\text {不存在,}&| \alpha | = 1, \alpha \neq 1\end{array}\right.
$$

证明 令 $\alpha = r e^{i\theta} = r(\cos \theta + \mathrm{i}\sin \theta)$ 

1) $|\alpha| < 1$ ，即 $r < 1$ 

$$
a ^ {n} = r ^ {n} (\cos n \theta + \mathrm{i} \sin n \theta)
$$

所以 $0 \leqslant |\alpha^n| \leqslant r^n (|\cos n\theta | + |\mathrm{i}\sin n\theta |) \leqslant 2r^n$ 

$$
\lim _ {n \rightarrow \infty} r ^ {n} = 0 (r <   1)
$$

所以由两边夹法则， $\lim_{n\to \infty}|\alpha^n| = 0$ ，于是

$$
\lim _ {n \to \infty} \alpha^ {n} = 0
$$

2) $|\alpha| > 1$ ，即 $r > 1$ 

$$
\alpha^ {n} = r ^ {n} (\cos n \theta + \mathrm{i} \sin n \theta)
$$

$$
\lim _ {n \rightarrow \infty} r ^ {n} = \infty (r > 1)
$$

所以

$$
\lim _ {n \rightarrow \infty} | \alpha^ {n} | = \lim _ {n \rightarrow \infty} r ^ {n} = \infty
$$

所以 $\lim_{n\to \infty}\alpha^n = \infty$ 

3) $\alpha = 1 \Rightarrow r = 1$ ，即

$$
\alpha = \cos 0 + \mathrm{i} \sin 0
$$

所以 $\alpha^n = \cos 0n + \mathrm{i}\sin 0n = \cos 0 = 1$ 所以 $\lim_{n\to \infty}\alpha^n = 1$ 

4) $|\alpha| = 1$ ，但 $\alpha \neq 1$ ，即

$$
r = 1 \quad \alpha = \cos \theta + \mathrm{i} \sin \theta (\theta \neq 0)
$$

所以

$$
\alpha^ {n} = \cos n \theta + \mathrm{i} \sin n \theta
$$

但 $\lim_{n\to \infty}\cos n\theta ,\lim_{n\to \infty}\sin n\theta$ 均不存在，根据数列收敛的充要条件知 $\lim_{n\to \infty}\alpha^n$ 不存在.

◎ 3. 判别下列级数的绝对收敛性与收敛性：

1) $\sum_{n=1}^{\infty} \frac{i^n}{n}$ ; 2) $\sum_{n=2}^{\infty} \frac{i^n}{\ln n}$ ; 3) $\sum_{n=0}^{\infty} \frac{(6+5i)^n}{8^n}$ ; 4) $\sum_{n=0}^{\infty} \frac{\cos i n}{2^n}$ . 

分析 主要是对收敛和绝对收敛概念的考查严格把握定义即可.

解

$$
\begin{array}{r l} 1) z _ {n} & = \frac {i ^ {n}}{n} = \frac {1}{n} \left(\cos \frac {\pi}{2} + \mathrm{i} \sin \frac {\pi}{2}\right) ^ {n} \\ & = \frac {1}{n} \cdot \left(\cos \frac {n \pi}{2} + \mathrm{i} \sin \frac {n \pi}{2}\right) \\ & = \frac {1}{n} \cos \frac {n \pi}{2} + i \frac {1}{n} \sin \frac {n \pi}{2} \\ & \sum_ {n = 1} ^ {\infty} \frac {1}{n} \cos \frac {n \pi}{2} = \sum_ {k = 1} ^ {\infty} \frac {1}{2 k} (- 1) ^ {k} \\ & \sum_ {n = 1} ^ {\infty} \frac {1}{n} \sin \frac {n \pi}{2} = \sum_ {k = 0} ^ {\infty} \frac {1}{2 k + 1} \cdot (- 1) ^ {k} \end{array}
$$

以上两级数均为收敛的交错级数,所以原级数收敛.

又

$$
\sum_ {n = 1} ^ {\infty} \left| \frac {i ^ {n}}{n} \right| = \sum_ {n = 1} ^ {\infty} \frac {1}{n}
$$

为调和级数, 发散, 所以 $\sum_{n=1}^{\infty}\frac{i^{n}}{n}$ 为条件收敛.

2) 令 $z_{n}=\frac{i^{n}}{\ln n}=\frac{1}{\ln n}\left(\cos\frac{\pi}{2}+\mathrm{i}\sin\frac{\pi}{2}\right)^{n}$ $=\frac{1}{\ln n}\left(\cos\frac{n\pi}{2}+\mathrm{i}\sin\frac{n\pi}{2}\right)$ 

$$
\sum_ {n = 2} ^ {\infty} \frac {1}{\ln n} \cos \frac {n \pi}{2} = \sum_ {k = 1} ^ {\infty} \frac {1}{\ln (2 k)} \cdot (- 1) ^ {k}
$$

$$
\sum_ {n = 2} ^ {\infty} \frac {1}{\ln n} \sin \frac {n \pi}{2} = \sum_ {k = 1} ^ {\infty} \frac {1}{\ln (2 k + 1)} \cdot (- 1) ^ {k}
$$

以上两级数均为收敛的交错级数,所以原级数收敛.

又

$$
\sum_ {n = 2} ^ {\infty} \left| \frac {i ^ {n}}{\ln n} \right| = \sum_ {n = 2} ^ {\infty} \frac {1}{\ln n}
$$

$$
\ln n = \ln (1 + n - 1) <   n - 1 (n - 1 > 0)
$$

所以

$$
\frac {1}{\ln n} > \frac {1}{n - 1}
$$

而 $\sum_{n=2}^{\infty} \frac{1}{n-1}$ 为调和级数, 发散.

由比较判别法知： $\sum_{n = 2}^{\infty}\frac{1}{\ln n}$ 发散.

所以 $\sum_{n=2}^{\infty} \frac{i^n}{\ln n}$ 条件收敛.

3) 令 $z_{n} = \frac{(6 + 5i)^{n}}{8^{n}}$ 

因为 $6 + 5i = \sqrt{61} (\cos \theta +\mathrm{i}\sin \theta),\theta = \operatorname {arctg}\frac{5}{6}$ 

所以 $z_{n} = \left(\frac{\sqrt{61}}{8}\right)^{n}(\cos n\theta +\mathrm{i}\sin n\theta)$ 

又因为 $|z_n| = \left(\frac{\sqrt{61}}{8}\right)^n$ 且 $\left|\frac{\sqrt{61}}{8}\right| < 1$ 

所以 $\sum_{n=0}^{\infty}|z_n|$ 收敛.

所以 $\sum_{n=0}^{\infty}\frac{(6+5i)^{n}}{8^{n}}$ 绝对收敛, 因而也收敛.

4) 令 $z_{n}=\frac{\cos i n}{2^{n}}=\frac{1}{2^{n}}\frac{e^{n}+e^{-n}}{2}=\frac{e^{n}+e^{-n}}{2^{n+1}}$ $=\frac{1}{2}\cdot\left(\frac{e}{2}\right)^{n}+\frac{1}{2}\left(\frac{1}{2e}\right)^{n}$ 

因为 $\sum_{n=0}^{\infty}\frac{1}{2}\left(\frac{e}{2}\right)^{n}$ 发散， $\sum_{n=0}^{\infty}\frac{1}{2}\left(\frac{1}{2e}\right)^{n}$ 收敛.
所以原级数发散.

◎4. 下列说法是否正确？为什么？

1) 每一个幂级数在它的收敛圆周上处处收敛；

2) 每一个幂级数的和函数在收敛圆内可能有奇点；

3) 每一个在 $z_0$ 连续的函数一定可以在 $z_0$ 的邻域内展开成泰勒级数.

分析 主要是举反例,掌握收敛概念,并熟悉一些特殊函数和点.

解 1) 不正确.

在收敛圆内的点处处收敛,而收敛圆周上的点可能收敛,也可能发散.

例如，幂级数 $\sum_{n=1}^{\infty} \frac{(z-1)^n}{n}$ 的收敛圆为 $|z-1|=1$ ，在收敛圆 $|z-1|=1$ 上不一定收敛。当 $z=0$ 时，原级数成为 $\sum_{n=1}^{\infty} (-1)^n \frac{1}{n}$ ，收敛；当 $z=2$ 时，原级数成为 $\sum_{n=1}^{\infty} \frac{1}{n}$ ，发散。

2) 不正确.

和函数在收敛圆内处处解析.

3) 不正确.

每一个在 $z_0$ 解析的函数才一定可以在 $z_0$ 的邻域内展开成泰勒级数.例如， $f(z) = \overline{z}$ 在 $z_0$ 连续，但不可导，故不能在 $z_0$ 点展开成泰勒级数.

○5. 幂级数 $\sum_{n=0}^{\infty}c_{n}(z-2)^{n}$ 能否在 z=0 收敛而在 z=3 发散?

解 不能.

令 $z - 2 = y$ 

$\Rightarrow$ 因为 $\sum_{n=0}^{\infty} c_n y^n$ 在 $z = 0$ 收敛, 所以在 $y = -2$ 处收敛, 由阿贝尔定理知 $\sum_{n=0}^{\infty} c_n y^n$ 在 $|y| < 2$ 内均绝对收敛. 当 $z = 3$ 时, 因为 $z - 2 = y = 1$ , 所以 $|y| < 2$ . 所以在 $z = 3$ 处一定绝对收敛.

○ 6. 求下列幂级数的收敛半径：

1) $\sum_{n=1}^{\infty} \frac{z^n}{n^p}$ (p 为正整数); 2) $\sum_{n=1}^{\infty} \frac{(n!)^2}{n^n} z^n$ ; 3) $\sum_{n=0}^{\infty} (1+i)^n z^n$ ; 4) $\sum_{n=1}^{\infty} \mathrm{e}^{i\frac{\pi}{n}} z^n$ ; 5) $\sum_{n=1}^{\infty} \mathrm{ch}\left(\frac{i}{n}\right)(z-1)^n$ ; (6) $\sum_{n=1}^{\infty} \left(\frac{z}{\mathrm{Ln} in}\right)^n$ .

解 1) $c_{n}=\frac{1}{n^{p}}$ 

所以 $\lambda = \lim_{n\to \infty}\left|\frac{c_{n + 1}}{c_n}\right| = \lim_{n\to \infty}\left(\frac{n}{n + 1}\right)^p = \lim_{n\to \infty}\frac{1}{\left(1 + \frac{1}{n}\right)^p}$ 

所以收敛半径 $R = \frac{1}{\lambda} = 1$ 

2) $c_{n} = \frac{(n!)^{2}}{n^{n}}$ 

$$
\begin{array}{r l}\lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right|&= \lim _ {n \rightarrow \infty} \frac {[ (n + 1) ! ] ^ {2}}{(n + 1) ^ {n + 1}} \cdot \frac {n ^ {n}}{(n !) ^ {2}}\\&= \lim _ {n \rightarrow \infty} \frac {(n + 1) ^ {2} (n !) ^ {2}}{(n + 1) ^ {n} (n + 1)} \cdot \frac {n ^ {n}}{(n !) ^ {2}}\\&= \lim _ {n \rightarrow \infty} \frac {n + 1}{\left(\frac {n + 1}{n}\right) ^ {n}} = \lim _ {n \rightarrow \infty} \frac {(n + 1)}{\left(1 + \frac {1}{n}\right) ^ {n}}\\&= \infty , \left(\lim _ {n \rightarrow \infty} (n + 1) = \infty , \lim _ {n \rightarrow \infty} \left(1 + \frac {1}{n}\right) ^ {n} = e\right)\end{array}
$$

所以收敛半径 R = 0.

3) 

$$
\begin{array}{c}1 + i = \sqrt {2} \left(\cos \frac {\pi}{4} + \mathrm{i} \sin \frac {\pi}{4}\right) = \sqrt {2} \mathrm{e} ^ {\frac {\pi}{4} i}\\c _ {n} = (1 + i) ^ {n} = (\sqrt {2}) ^ {n} \mathrm{e} ^ {\frac {n \pi}{4} i}\\\lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right| = \lim _ {n \rightarrow \infty} \frac {(\sqrt {2}) ^ {n + 1}}{(\sqrt {2}) ^ {n}} = \sqrt {2}\end{array}
$$

所以收敛半径 $R = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$ .

$$
4) c _ {n} = \mathrm{e} ^ {i \frac {\pi}{n}}, | c _ {n} | = 1, \lim _ {n \rightarrow \infty} \sqrt [ n ]{| c _ {n} |} = 1
$$

所以收敛半径 R = 1.

$$
\begin{array}{r l} 5) c _ {n} & = \operatorname{ch} \left(\frac {i}{n}\right) = \frac {\mathrm{e} ^ {\frac {i}{n}} + \mathrm{e} ^ {- \frac {i}{n}}}{2} \\ & = \frac {\cos \frac {1}{n} + \mathrm{i} \sin \frac {1}{n} + \cos \left(- \frac {1}{n}\right) + \mathrm{i} \sin \left(- \frac {1}{n}\right)}{2} \\ & = \cos \frac {1}{n} \end{array}
$$

$$
\left| c _ {n} \right| = \left| \cos \frac {1}{n} \right|
$$

所以

$$
\lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right| = \lim _ {n \rightarrow \infty} \left| \frac {\cos \frac {1}{n + 1}}{\cos \frac {1}{n}} \right| = \frac {1}{1} = 1
$$

所以收敛半径 R=1.

6) $\mathrm{Lnin} = \ln |in| + i(\mathrm{Argin}) = \ln n + \frac{\pi}{2} i$ 

所以

$$
\left| \operatorname{Lnin} \right| = \left(\ln^ {2} n + \frac {\pi^ {2}}{4}\right) ^ {\frac {1}{2}},
$$

所以

$$
\left| c _ {n} \right| = \frac {1}{\left| \operatorname{Lnin} \right| ^ {n}} = \left(\frac {1}{\ln^ {2} n + \frac {\pi^ {2}}{4}}\right) ^ {\frac {n}{2}},
$$

所以 $\lim_{n\to \infty}\sqrt[n]{|c_n|}$ 

$$
= \lim _ {n \rightarrow \infty} \sqrt [ n ]{\left(\frac {1}{\ln^ {2} n + \frac {\pi^ {2}}{4}}\right) ^ {\frac {\mathrm{n}}{2}}} = \lim _ {n \rightarrow \infty} \left(\frac {1}{\ln^ {2} n + \frac {\pi^ {2}}{4}}\right) ^ {\frac {1}{2}} = 0.
$$

所以收敛半径 $R=\infty$ .

⑦ 7. 如果 $\sum_{n=0}^{\infty} c_n z^n$ 的收敛半径为 $R$ , 证明 $\sum_{n=0}^{\infty} (\operatorname{Rec}_n) z^n$ 的收敛半径 $\geqslant R$ . [提示 | (Rec_n) $z^n$ | < | c_n || z|^n]

分析 用提示公式即可证明.

证明 $|\left(\mathrm{Re}c_{n}\right)z^{n}| = |\left(\mathrm{Re}c_{n}\right)||z^{n}| \leqslant |c_{n}||z|^{n}$ 

$$
\sum_ {n = 0} ^ {\infty} \mid (\operatorname{Re} c _ {n}) z ^ {n} \mid \leqslant \sum_ {n = 0} ^ {\infty} \mid c _ {n} z ^ {n} \mid
$$

设 $\sum_{n=0}^{\infty} c_n z^n$ 的收敛半径为 $R$ ，即级数 $\sum_{n=0}^{\infty} c_n z^n$ 在 $(-R, R)$ 内绝对收敛，由上式知 $\sum_{n=0}^{\infty} (\operatorname{Re} c_n) z^n$ 的收敛半径 $\geqslant R$ .

8. 证明: 如果 $\lim_{n\to\infty}\frac{c_{n+1}}{c_n}$ 存在 ( $\neq\infty$ ), 则下列三个幂级数有相同的收

敛半径： $\sum_{n = 0}^{\infty}c_nz^n;\sum_{n = 0}^{\infty}\frac{c_n}{n + 1} z^{n + 1};\sum_{n = 0}^{\infty}nc_nz^{n - 1}.$ 

## 分析 主要是收敛半径的计算方法,分别算出比较即可.

证明 1) $\sum_{n=0}^{\infty} c_n z^n$ 因为 $\lim_{n \to \infty} \left| \frac{c_{n+1}}{c_n} \right|$ 存在，设 $\lambda_1 = \lim_{n \to \infty} \left| \frac{c_{n+1}}{c_n} \right|$ .

2) $\sum_{n=0}^{\infty} \frac{c_n}{n+1} z^{n+1}$ 因为 $\lambda_2 \triangleq \lim_{n \to \infty} \left| \frac{c_{n+1}}{n+2} \cdot \frac{n+1}{c_n} \right| = \lim_{n \to \infty} \left| \frac{c_{n+1}}{c_n} \right| = \lambda_1$ ，所以 $\lambda_1 = \lambda_2$ .

3) $\sum_{n=0}^{\infty} nc_n z^{n-1}$ 因为 $\lambda_3 \triangleq \lim_{n \to \infty} \left| \frac{(n+1)c_{n+1}}{nc_n} \right| = \lim_{n \to \infty} \left| \frac{c_{n+1}}{c_n} \right| = \lambda_1$ ，所以 $\lambda_3 = \lambda_1$ .

所以由 1)、2) 和 3) 知： $\lambda_1 = \lambda_2 = \lambda_3$ 综合可得，当 $\lambda_1 \neq 0$ 时， $R_1 = \frac{1}{\lambda_1} = R_2 = \frac{1}{\lambda_2} = R_3 = \frac{1}{\lambda_3}$ 当 $\lambda_1 = 0$ 时， $R_1 = R_2 = R_3 = +\infty$ 即三个幂级数有相同的收敛半径.

9. 设级数 $\sum_{n=0}^{\infty} c_n$ 收敛, 而 $\sum_{n=0}^{\infty} |c_n|$ 发散, 证明 $\sum_{n=0}^{\infty} c_n z^n$ 的收敛半径为 1.
分析 用反证法.
证明 已知 $\sum_{n=0}^{\infty} c_n$ 收敛, 则 $\sum_{n=0}^{\infty} c_n z^n$ 在 $z = 1$ 处收敛, 由阿贝尔定理, 对 $|z| < 1$ 的 $z$ , 级数 $\sum_{n=0}^{\infty} c_n z^n$ 必绝对收敛, 从而 $R \geqslant 1$ .
以下证明 $R > 1$ 不对. 反设 $R > 1$ , 则 $\sum_{n=0}^{\infty} c_n z^n$ 在收敛圆 $|z| < R$ 内绝对收敛, 特别地在 $z = 1 (|z| < R)$ 处也绝
对收敛, 即 $\sum_{n=0}^{\infty} |c_n|$ 收敛, 与题设矛盾, 只有 $R = 1$ , 得证.

○10. 如果级数 $\sum_{n=0}^{\infty} C_n z^n$ 在它的收敛圆的圆周上一点 $z_0$ 处绝对收敛, 证明它在收敛圆所围着闭区域上绝对收敛.

证明 设级数 $\sum_{n=0}^{\infty} C_n z^n$ 的收敛半径为 $R, z_0$ 是收敛圆的圆周上的一点，且级数 $\sum_{n=0}^{\infty} C_n z^n$ 在 $z_0$ 点处绝对收敛. $\forall z \in \{z \mid |z| \leqslant R\}$ ，有 $|C_n z^n| = |C_n||z|^n \leqslant |C_n||z_0|^n = |C_n z_0^n|$ $\sum_{n=0}^{\infty} |C_n z_0^n|$ 收敛 $\Rightarrow \sum_{n=0}^{\infty} |C_n z^n|$ 收敛. 得证.

○ 11. 把下列各函数展开成 z 的幂级数，并指出它们的收敛半径：
1) $\frac{1}{1+z^{3}}$ ; 2) $\frac{1}{(1+z^{2})^{2}}$ ; 3) $\cos z^{2}$ ; 4) shz;
5) chz; 6) $e^{x^{2}}\sin z^{2}$ ; 7) $e^{\frac{z}{z-1}}$ ; 8) $\sin\frac{1}{1-z}$ ,

[提示 $\sin \frac{1}{1 - z} = \sin \left(1 + \frac{z}{1 - z}\right)$ $= \sin \mathrm{l}\cos \left(\frac{z}{1 - z}\right) + \cos \mathrm{l}\sin \left(\frac{z}{1 - z}\right)]$ 

解 1) 已知 $\frac{1}{1 + z} = 1 - z + z^2 - z^3 + \cdots, (|z| < 1)$ 

上式中的 $z$ 用 $z^3$ 置换：

$$
\frac {1}{1 + z ^ {3}} = 1 - z ^ {3} + z ^ {6} - \dots + (- 1) ^ {n} z ^ {3 n} - \dots , \quad | z ^ {3} | <   1
$$

$$
\mid z ^ {3} \mid <   1 \Rightarrow \mid z \mid <   1
$$

收敛半径 R = 1.

2) 已知 $\frac{1}{1 + z} = 1 - z + z^2 - z^3 + \dots, |z| < 1$ 

上式中的 $z$ 用 $z^2$ 置换：

$$
\frac {1}{1 + z ^ {2}} = 1 - z ^ {2} + z ^ {4} - \dots + (- 1) ^ {n} z ^ {2 n} - \dots , \quad | z ^ {2} | <   1
$$

$$
\mid z ^ {2} \mid <   1 \Rightarrow \mid z \mid <   1
$$

$$
\text {又} \left(\frac {1}{1 + z ^ {2}}\right) ^ {\prime} = \frac {- 2 z}{(1 + z ^ {2}) ^ {2}}
$$

$$
\begin{array}{r l} \frac {1}{(1 + z ^ {2}) ^ {2}} & = - \frac {1}{2 z} \left(\frac {1}{1 + z ^ {2}}\right) ^ {\prime} \\ & = - \frac {1}{2 z} (1 - z ^ {2} + z ^ {4} - \dots + (- 1) ^ {n} z ^ {2 n} - \dots) ^ {\prime} \\ & = 1 - 2 z ^ {2} + 3 z ^ {4} - 4 z ^ {6} + \dots , \quad | z | <   1 \end{array}
$$

收敛半径 R = 1.

3) 已知 $\cos z = 1 - \frac{z^{2}}{2!} + \frac{z^{4}}{4!} - \frac{z^{6}}{6!} + \cdots, |z| < +\infty$ 

上式中的 $z$ 用 $z^2$ 置换：

$$
\cos z ^ {2} = 1 - \frac {z ^ {4}}{2 !} + \frac {z ^ {8}}{4 !} - \frac {z ^ {1 2}}{6 !} + \dots , | z ^ {2} | <   + \infty
$$

$$
\mid z ^ {2} \mid <   + \infty \Rightarrow \mid z \mid <   + \infty
$$

收敛半径 $R = +\infty$ .

$$
4) \mathrm{sh} z = \frac {\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}}{2}
$$

$$
\mathrm{e} ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots , | z | <   + \infty
$$

$$
\mathrm{e} ^ {- z} = 1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {3}}{3 !} + \dots , | z | <   + \infty
$$

shz 

$$
\begin{array}{l} = \frac {1}{2} \left[ \left(1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots\right) - \left(1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {3}}{3 !} + \dots\right) \right] \\ = z + \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} + \dots , | z | <   + \infty \end{array}
$$

收敛半径 $R = +\infty$ .

5）与上题推导类似：

$$
\mathrm{ch} z = \frac {\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}}{2}
$$

chz 

$$
\begin{array}{l} = \frac {1}{2} \left[ \left(1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots\right) + \left(1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {3}}{3 !} + \dots\right) \right] \\ = 1 + \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} + \dots , | z | <   + \infty \end{array}
$$

收敛半径 $R = +\infty$ .

$$
6) \mathrm{e} ^ {z ^ {2}} = 1 + z ^ {2} + \frac {z ^ {4}}{2 !} + \frac {z ^ {6}}{3 !} + \dots , | z | <   + \infty
$$

$$
\sin z ^ {2} = z ^ {2} - \frac {z ^ {6}}{3 !} + \frac {z ^ {1 0}}{5 !} - \dots , | z | <   + \infty
$$

$$
\begin{array}{r l} \Rightarrow \mathrm{e} ^ {2} \sin z ^ {2} & = (1 + z ^ {2} + \frac {z ^ {4}}{2 !} + \frac {z ^ {6}}{3 !} + \dots) \times (z ^ {2} - \frac {z ^ {6}}{3 !} + \frac {z ^ {1 0}}{5 !} - \dots) \\ & = z ^ {2} + z ^ {4} + \frac {z ^ {6}}{3} + \dots , | z | <   + \infty \end{array}
$$

收敛半径 $R = +\infty$ .

7）因为 $\frac{z}{z-1}=-\frac{z}{1-z}=-z+z^{2}+z^{3}+\cdots$ $=-z\sum_{n=0}^{\infty}z^{n}=-\sum_{n=0}^{\infty}z^{n+1},|z|<1$ 

所以 $e^{\frac{z}{z-1}} = e^{-z+z^{2}+z^{3}+\cdots}$ 

$$
\begin{array}{l} = 1 - (z + z ^ {2} + z ^ {3} + \dots) + \frac {1}{2 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {2} \\ - \frac {1}{3 !} z + z ^ {2} + z ^ {3} + \dots^ {3} \dots \\ = 1 - z - \frac {1}{2 !} z ^ {2} - \frac {1}{3 !} z ^ {3} + \dots , | z | <   1 \end{array}
$$

收敛半径 R = 1.

$$
\begin{array}{r l} 8) \sin \frac {1}{1 - z} & = \sin \left(1 + \frac {z}{1 - z}\right) \\ & = \sin 1 \cos \frac {z}{1 - z} + \cos 1 \sin \frac {z}{1 - z} \end{array}
$$

因为 $\frac{z}{1-z}=z+z^{2}+z^{3}+\cdots=\sum_{n=0}^{\infty}z^{n+1},|z|<1$ 

所以 $\sin\frac{z}{1-z}=(z+z^{2}+z^{3}+\cdots)-\frac{1}{3!}(z+z^{2}+z^{3}+\cdots)^{3}$ 

$$
\begin{array}{l} + \frac {1}{5 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {5} - \dots \\ = z + z ^ {2} + \frac {5}{6} z ^ {3} + \dots , | z | <   1 \end{array}
$$

$$
\begin{array}{r l} \cos \frac {z}{1 - z} & = 1 - \frac {1}{2 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {2} \\ & + \frac {1}{4 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {4} \\ & - \dots = 1 - \frac {1}{2} z ^ {2} - z ^ {3} + \dots , | z | <   1 \end{array}
$$

所以 $\sin\frac{1}{1-z}=\sin1\left(1-\frac{1}{2}z^{2}-z^{3}+\cdots\right)$ $+\cos1\left(z+z^{2}+\frac{5}{6}z^{3}+\cdots\right)$ $=\sin1+\cos1\cdot z+\left(\cos1-\frac{1}{2}\sin1\right)z^{2}$ $+\left(\frac{5}{6}\cos1-\sin1\right)z^{3}+\cdots,|z|<1$ 

收敛半径 R = 1.

☐12. 求下列函数在指定点 $z_{0}$ 处的泰勒展开式，并指出它们的收敛半径：
1) $\frac{z-1}{z+1}, z_{0}=1;$ 2) $\frac{z}{(z+1)(z+2)}, z_{0}=2;$ 3) $\frac{1}{z^{2}}, z_{0} = -1;$ 4) $\frac{1}{4-3z}, z_{0} = 1 + i;$ 5) $\operatorname{tgz}, z_{0} = \frac{\pi}{4};$ 6) $\operatorname{arctgz}, z_{0} = 0.$ 

## 分析 这几题都是较为基本的题型,思路的疗法都一样,唯一要注题的就是计算技巧.

解 1) $\frac{z - 1}{z + 1} = (z - 1)\frac{1}{(z - 1 + 2)} = \frac{z - 1}{2}\frac{1}{1 + \frac{z - 1}{2}}$ $\frac{1}{1 + z} = 1 - z + z^2 - z^3 + \dots, |z| < 1$ 

上式两边的 $z$ 用 $\left(\frac{z - 1}{2}\right)$ 置换：

$$
\frac {1}{1 + \frac {z - 1}{2}} = 1 - \frac {z - 1}{2} + \left(\frac {z - 1}{2}\right) ^ {2} - \left(\frac {z - 1}{2}\right) ^ {3} + \dots
$$

$$
\left| \frac {z - 1}{2} \right| <   1
$$

$$
\frac {z - 1}{z + 1} = \frac {z - 1}{2}
$$

$$
\left[ 1 - \frac {z - 1}{2} + \left(\frac {z - 1}{2}\right) ^ {2} - \dots + (- 1) ^ {n - 1} \left(\frac {z - 1}{2}\right) ^ {n - 1} + \dots \right]
$$

$$
= \frac {z - 1}{2} - \left(\frac {z - 1}{2}\right) ^ {2} + \dots + (- 1) ^ {n - 1} \left(\frac {z - 1}{2}\right) ^ {n} + \dots
$$

$$
= \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} \left(\frac {z - 1}{2}\right) ^ {n} = \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n - 1}}{2 ^ {n}} (z - 1) ^ {n},
$$

$$
\left| \frac {z - 1}{2} \right| <   1 \Rightarrow | z - 1 | <   2
$$

收敛半径 R = 2.

2) $\frac{z}{(z + 1)(z + 2)} = \frac{1}{2}\left(\frac{4}{z + 2} -\frac{2}{z + 1}\right) = \frac{2}{z + 2} -\frac{1}{z + 1}$ 

$$
\begin{array}{r l} \frac {1}{z + 2} & = \frac {1}{4 + (z - 2)} = \frac {1}{4} \frac {1}{1 + \frac {z - 2}{4}} \\ & = \frac {1}{4} \left[ 1 - \frac {z - 2}{4} + \left(\frac {z - 2}{4}\right) ^ {2} - \dots \right], \\ & \left(\left| \frac {z - 2}{4} \right| <   1\right) \\ & \frac {1}{z + 1} = \frac {1}{3 + z - 2} \\ & = \frac {1}{3} \frac {1}{1 + \frac {z - 2}{3}} \\ & = \frac {1}{3} \left[ 1 - \frac {z - 2}{3} + \left(\frac {z - 2}{3}\right) ^ {2} - \dots \right], \end{array}
$$

$$
\left| \frac {z - 2}{3} \right| <   1
$$

所以

$$
\begin{array}{r l} \text {原式} & = \frac {2}{4} \left(1 - \frac {z - 2}{2 ^ {2}} + \frac {1}{2 ^ {2 \cdot 2}} (z - 2) ^ {2} + \dots\right) \\ & \quad - \frac {1}{3} \left(1 - \frac {z - 2}{3} + \frac {(z - 2) ^ {2}}{3 ^ {2}} - \dots\right) \\ & = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (z - 2) ^ {n}}{2 ^ {2 n}} - \frac {1}{3} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (z - 2) ^ {n}}{3 ^ {n}} \\ & = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{2 ^ {2 n + 1}} (z - 2) ^ {n} - \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{3 ^ {n + 1}} (z - 2) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \left(\frac {1}{2 ^ {2 n + 1}} - \frac {1}{3 ^ {n + 1}}\right) (z - 2) ^ {n} \\ & \left| \frac {z - 2}{4} \right| <   1 \text {且} \left| \frac {z - 2}{3} \right| <   1 \Rightarrow | z - 2 | <   3 \end{array}
$$

收敛半径 R = 3.

$$
3) \left(\frac {1}{z}\right) ^ {\prime} = - \frac {1}{z ^ {2}}
$$

$$
\begin{array}{r l} \frac {1}{z} & = - \frac {1}{1 - (z + 1)} \\ & = - [ 1 + (z + 1) + (z + 1) ^ {2} + \dots ], \quad | z + 1 | <   1 \end{array}
$$

上式两边求导：

$$
\begin{array}{r l} \left(\frac {1}{z}\right) ^ {\prime} = & - [ 1 + 2 (z + 1) + 3 (z + 1) ^ {2} + \dots \\ & + n (z + 1) ^ {n - 1} + \dots ] \quad (| z + 1 | <   1), \end{array}
$$

所以

$$
\begin{array}{r l} \frac {1}{z ^ {2}} & = 1 + 2 (z + 1) + \dots + n (z + 1) ^ {n - 1} + \dots \\ & = \sum_ {n = 0} ^ {\infty} (n + 1) (z + 1) ^ {n}, | z + 1 | <   1, \end{array}
$$

收敛半径 R = 1.

$$
4) \frac {1}{4 - 3 z} = \frac {1}{4 - 3 [ z - (1 + i) ] - 3 - 3 i}
$$

$$
\begin{array}{l} = \frac {1}{(1 - 3 i) - 3 [ z - (1 + i) ]} \\ = \frac {1}{1 - 3 i} \cdot \frac {1}{1 - \frac {3}{1 - 3 i} [ z - (1 + i) ]} \\ = \frac {1}{1 - 3 i} \left\{1 + \frac {3}{1 - 3 i} [ z - (1 + i) ] + \left(\frac {3}{1 - 3 i}\right) ^ {2} [ z - (1 + i) ] ^ {2} + \dots \right\} \\ \sum_ {n = 0} ^ {\infty} \frac {3 ^ {n}}{(1 - 3 i) ^ {n + 1}} [ z - (1 + i) ] ^ {n} \\ \left| \frac {3}{1 - 3 i} [ z - (1 + i) ] \right| <   1 \\ \Rightarrow | z - (1 + i) | <   \frac {| 1 - 3 i |}{3} = \frac {\sqrt {1 0}}{3} \end{array}
$$

收敛半径 $R = \frac{\sqrt{10}}{3}$ .

(5) 令 $f(z)=\operatorname{tg}z,\operatorname{tg}\frac{\pi}{4}=1,$ 

$$
(\operatorname{tg} z) ^ {\prime} = \sec^ {2} z, (\operatorname{tg} z) ^ {\prime} \Big | _ {\frac {\pi}{4}} = 2,
$$

$$
(\operatorname{tg} z) ^ {\prime \prime} = 2 \sec^ {2} z \operatorname{tg} z, (\operatorname{tg} z) ^ {\prime \prime} \Big | _ {\frac {\pi}{4}} = 4,
$$

$$
(\operatorname{tg} z) ^ {\prime \prime \prime} = 2 (2 \sec^ {2} z \operatorname{tg} ^ {2} z + \sec^ {4} z), (\operatorname{tg} z) ^ {\prime \prime \prime} \Big | _ {\frac {\pi}{4}} = 2 (4 + 4) =
$$

16… 

由 $c_{n} = \frac{f^{(n)}(z_{0})}{n!}$ 得 $c_{0} = 1, c_{1} = \frac{2}{1!}, c_{2} = \frac{4}{2!} = 2,$ 

$$
c _ {3} = \frac {1 6}{3 !} = \frac {8}{3}, \dots
$$

所以 $\operatorname{tg}z = 1 + 2\left(z - \frac{\pi}{4}\right) + 2\left(z - \frac{\pi}{4}\right)^{2} + \frac{8}{3}\left(z - \frac{\pi}{4}\right)^{3} + \cdots, |z| < \frac{\pi}{4}$ 

收敛半径 $R = \frac{\pi}{4}$ .

6）因为

$$
(\operatorname{arctg} z) ^ {\prime} = \frac {1}{1 + z ^ {2}}
$$

又 $\frac{1}{1+z^{2}}=1-z^{2}+z^{4}-z^{6}+\cdots,\mid z^{2}\mid<1$ 即 $\mid z\mid<1$ 

所以 $\operatorname{arctg}z=\int_{0}^{z}\frac{\mathrm{d}z}{1+z^{2}}=\int_{0}^{z}(1-z^{2}+z^{4}-z^{6}+\cdots)\mathrm{d}z$ $=z-\frac{z^{3}}{3}+\frac{z^{5}}{5}-\frac{z^{7}}{7}+\cdots=\sum_{n=1}^{\infty}(-1)^{n-1}\frac{z^{2n-1}}{2n-1}$ 

$|z|<1$ , 收敛半径 R=1.

☐ 13. 为什么在区域 $\left| z \right| < R$ 内解析且在区间 $(-R, R)$ 取实数值的函数 $f(z)$ 展开成 z 的幂级数时，展开的系数都是实数？

分析 主要是泰勒级数的性质的应用.

解 由解析函数展开为泰勒级数的惟一性得: $f(z)$ 在 $|z| < R$ 内的展开式应与 $f(x)$ 在 $|x| < R$ 内展开式一致. $f(x)$ 在 $|x| < R$ 内展开式的系数是实数. 于是, $f(x)$ 在 $x = 0$ 处的展开式的系数 $C_n = \frac{f^{(n)}(0)}{n!}, C_n$ 均为实数.

◎14. 证明 $f(z) = \cos\left(z + \frac{1}{z}\right)$ 以 $z$ 的各次幂表出的洛朗展开式中各系数为 $c_n = \frac{1}{2\pi} \int_{0}^{2\pi} \cos(2\cos\theta) \cos n\theta \, \mathrm{d}\theta, (n=0, \pm 1, \pm 2, \cdots)$ .

[提示 在对应教材公式(4.4.8)中,取 C 为 $\left|z\right|=1$ , 在此圆上设积分变量 $\zeta=e^{i\theta}$ , 然后证明: $c_{n}$ 的积分的虚部等于零.] 分析 本题对计算技巧和几个常用公式要求较多,有一定难度.

证明 $f(z) = \cos \left(z + \frac{1}{z}\right)$ 

$$
\begin{array}{r l}c _ {n}&= \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (\xi)}{(\zeta - z _ {0}) ^ {n + 1}} \mathrm{d} \zeta\\&\quad (令 \xi = \mathrm{e} ^ {i \theta}, \mathrm{d} \xi = i \mathrm{e} ^ {i \theta} \mathrm{d} \theta , \theta : 0 \rightarrow 2 \pi ,\\&\quad z _ {0} = 0)\end{array}
$$

$$
\begin{array}{l} = \frac {1}{2 \pi i} \int_ {0} ^ {2 \pi} \frac {\cos \left(e ^ {i \theta} + e ^ {- i \theta}\right)}{\left(e ^ {i \theta}\right) ^ {n + 1}} i e ^ {i \theta} d \theta = \frac {1}{2 \pi i} \int_ {0} ^ {2 \pi} \frac {\cos (2 \cos \theta)}{e ^ {i n \theta}} i d \theta \\ = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) [ \cos n \theta - i \sin n \theta ] d \theta \end{array}
$$

其虚部为： $-\frac{1}{2\pi}\int_{0}^{2\pi}\cos (2\cos \theta)\sin n\theta \mathrm{d}\theta$ 

令 $g(\theta) = \cos (2\cos \theta)\sin n\theta$ 

由于

$$
\sin n (\theta + 2 \pi) = \sin (n \theta + 2 n \pi) = \sin n \theta
$$

所以 $g(\theta+2\pi)=\cos[2\cos(\theta+2\pi)]\sin n(\theta+2\pi)$ $=\cos(2\cos\theta)\sin n\theta=g(\theta)$ ，以 $2\pi$ 为周期

$$
\begin{array}{r l} \text {又} g (- \theta) & = \cos [ 2 \cos (- \theta) ] \sin n (- \theta) \\ & = \cos (2 \cos \theta) (- \sin n \theta) \\ & = - \cos (2 \cos \theta) \cdot \sin n \theta = - g (\theta) \end{array}
$$

$g(\theta)$ 为奇函数，

于是虚部 $= -\frac{1}{2\pi}\int_{0}^{2\pi}g(\theta)\mathrm{d}\theta = -\frac{1}{2\pi}\int_{-\pi}^{\pi}g(\theta)\mathrm{d}\theta = 0$ 

故 $c_{n}=\frac{1}{2\pi}\int_{0}^{2\pi}\cos(2\cos\theta)\cos n\theta d\theta,\quad(n=0,\pm1,\cdots)$ 

## ○ 15. 下列结论是否正确？

用长除法得

$$
\frac {z}{1 - z} = z + z ^ {2} + z ^ {3} + z ^ {4} + \dots
$$

$$
\frac {z}{z - 1} = 1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots
$$

因为

$$
\frac {z}{1 - z} + \frac {z}{z - 1} = 0
$$

所以 $\cdots +\frac{1}{z^3} +\frac{1}{z^2} +\frac{1}{z} +1 + z + z^2 +z^3 +z^4 +\dots = 0$ 

解 不正确.

$$
\frac {z}{1 - z} = z + z ^ {2} + z ^ {3} + \dots , | z | <   1
$$

$$
\frac {z}{z - 1} = 1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots , | z | > 1
$$

用长除法所得到的两式的取值范围的交集为空集, 故不能相加.

◎ 16. 把下列各函数在指定的圆环域内展开成洛朗级数：

1) $\frac{1}{(z^2 + 1)(z - 2)}, 1 < |z| < 2$ ; 

2) $\frac{1}{z(1 - z)^2}, 0 < |z| < 1; 0 < |z - 1| < 1$ ; 

$$
\frac {1}{(z - 1) (z - 2)}, 0 <   | z - 1 | <   1; 1 <   | z - 2 | <   + \infty ;
$$

4) $\mathrm{e}^{\frac{1}{1 - z}}, 1 < |z| < +\infty$ ; 

5) $\frac{1}{z^2(z - i)}$ 在以 $i$ 为中心的圆环域内；

6) $\sin \frac{1}{1 - z}$ , 在 $z = 1$ 的去心邻域内;

$$
\frac {(z - 1) (z - 2)}{(z - 3) (z - 4)}, 3 <   | z | <   4; 4 <   | z | <   + \infty .
$$

## 分析 注意计算的技巧.

解 1）先用待定系数法将上式拆开：

$$
\text { 令 } \frac {1}{(z ^ {2} + 1) (z - 2)} = \frac {a}{z + i} + \frac {b}{z - i} + \frac {c}{z - 2}
$$

$$
1 = a (z - i) (z - 2) + b (z + i) (z - 2) + c \left(z ^ {2} + 1\right)
$$

上式恒成立. z 取一些特殊值, 可分别得 a, b, c.

$$
\begin{array}{r l} & {\text {令} z = i \Rightarrow 1 = 2 i \cdot b (i - 2) \Rightarrow b = \frac {1}{2 i (i - 2)} = \frac {- 1 + 2 i}{1 0};} \\ & {z = 2 \Rightarrow 1 = 5 c \Rightarrow c = \frac {1}{5};} \\ & {z = - i \Rightarrow 1 = - 2 i (- i - 2) a \Rightarrow a} \\ & {\qquad = \frac {1}{2 i (i + 2)} = \frac {- 1 - 2 i}{1 0};} \end{array}
$$

$$
\begin{array}{r l} & {\text {于是} \quad \frac {1}{(z ^ {2} + 1) (z - 2)}} \\ & {= \frac {- 1 - 2 i}{1 0} \frac {1}{(z + i)} + \frac {- 1 + 2 i}{1 0} \frac {1}{z - i} + \frac {1}{5} \frac {1}{z - 2}} \end{array}
$$

$$
\begin{array}{l} = \frac {- 1 - 2 i}{1 0} \frac {1}{z \left(1 + \frac {i}{z}\right)} + \frac {- 1 + 2 i}{1 0} \frac {1}{z \left(1 - \frac {i}{z}\right)} \\ + \frac {1}{5} \left(- \frac {1}{2}\right) \frac {1}{1 - \frac {z}{2}} \\ = \frac {- 1 - 2 i}{1 0} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} i ^ {n}}{z ^ {n + 1}} + \frac {- 1 + 2 i}{1 0} \sum_ {n = 0} ^ {\infty} \frac {i ^ {n}}{z ^ {n + 1}} - \frac {1}{1 0} \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}} \\ = \frac {1}{5} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n + 1}}{z ^ {2 n + 1}} + \frac {1}{5} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{z ^ {2 n}} - \frac {1}{1 0} \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}} \\ = \frac {1}{5} \left(\dots + \frac {2}{z ^ {4}} + \frac {1}{z ^ {3}} - \frac {2}{z ^ {2}} - \frac {1}{z} - \frac {1}{2} - \frac {z}{4} - \frac {z ^ {2}}{8} - \frac {z ^ {3}}{1 6} - \dots\right) \end{array}
$$

$$
1 <   | z | <   2
$$

2)① 0 < |z| < 1 

$$
\frac {1}{z (1 - z) ^ {2}} = \frac {1}{z} \frac {1}{(1 - z) ^ {2}}
$$

因为 $\frac{1}{1-z}=\sum_{n=0}^{\infty}z^{n}=1+z+z^{2}+\cdots,\mid z\mid<1$ 

所以

$$
\begin{array}{r l} \left(\frac {1}{1 - z}\right) ^ {\prime} & = - \frac {- 1}{(1 - z) ^ {2}} = \frac {1}{(1 - z) ^ {2}} \\ & = 1 + 2 z + 3 z ^ {2} + \dots + n z ^ {n - 1} + \dots \\ & = \sum_ {n = 1} ^ {\infty} n z ^ {n - 1} \end{array}
$$

所以

$$
\begin{array}{r l} \frac {1}{z (1 - z) ^ {2}} & = \sum_ {n = 1} ^ {\infty} \frac {1}{z} n z ^ {n - 1} = \sum_ {n = 1} ^ {\infty} n z ^ {n - 2} \\ & = \sum_ {n = - 1} ^ {\infty} (n + 2) z ^ {n} \quad 0 <   | z | <   1 \end{array}
$$

② 0 < |z - 1| < 1 

$$
\frac {1}{z (1 - z) ^ {2}} = \frac {1}{(1 - z) ^ {2}} \cdot \frac {1}{z}
$$

因为

$$
\frac {1}{1 + z} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} z ^ {n}, | z | <   1
$$

$$
\text {所以} \frac {1}{z} = \frac {1}{1 + z - 1} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {n}, \quad | z - 1 | <   1
$$

$$
\begin{array}{r l} \text {所以} \frac {1}{z (1 - z) ^ {2}} & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {- 2} (z - 1) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {n - 2} \\ & = \sum_ {n = - 2} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {n}, \quad 0 <   | z - 1 | <   1 \end{array}
$$

3)① 0 < |z - 1| < 1 

$$
\begin{array}{r l} \frac {1}{(z - 1) (z - 2)} & = \frac {- 1}{z - 1} + \frac {1}{z - 2} = - \frac {1}{z - 1} + \frac {1}{(z - 1) - 1} \\ & = - \frac {1}{z - 1} - \frac {1}{1 - (z - 1)} \\ & = - \frac {1}{z - 1} - \sum_ {n = 0} ^ {\infty} (z - 1) ^ {n} = - \sum_ {n = - 1} ^ {\infty} (z - 1) ^ {n} \end{array}
$$

② $1 < |z - 2| < +\infty$ 

则

$$
\begin{array}{r l} \frac {1}{(z - 1) (z - 2)} & = \frac {1}{z - 2} - \frac {1}{z - 1} = \frac {1}{z - 2} - \frac {1}{1 + (z - 2)} \\ & = \frac {1}{z - 2} - \frac {1}{z - 2} \frac {1}{1 + \frac {1}{z - 2}} \\ & = \frac {1}{z - 2} - \frac {1}{z - 2} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{(z - 2) ^ {n}} \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{(z - 2) ^ {n + 2}} \end{array}
$$

4) 因为 $1 < |z| < +\infty$ ，所以 $\frac{1}{|z|} < 1$ 

$$
\frac {1}{1 - z} = \frac {- 1}{z \left(1 - \frac {1}{z}\right)} = - \frac {1}{z} \left(1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots\right)
$$

$$
\begin{array}{r l} & = - \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) \\ \mathrm{e} ^ {\frac {1}{1 - z}} & = 1 - \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) + \frac {1}{2 !} \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) ^ {2} \\ & - \frac {1}{3 !} \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) ^ {3} + \dots \\ & = 1 - \frac {1}{z} - \frac {1}{2 ! z ^ {2}} - \frac {1}{3 ! z ^ {3}} + \dots \end{array}
$$

$$
5) ① \quad 0 <   | z - i | <   1
$$

$$
\begin{array}{r l} \frac {1}{z ^ {2} (z - i)} & = \frac {1}{z - i} \cdot \frac {1}{z ^ {2}} = \frac {1}{z - i} \frac {1}{(z - i + i) ^ {2}} \\ & = \frac {1}{z - i} \frac {1}{i ^ {2} \left[ 1 + \frac {(z - i)}{i} \right] ^ {2}} = \frac {- 1}{z - i} \frac {1}{[ 1 - i (z - i) ] ^ {2}} \end{array}
$$

因为

$$
\frac {1}{(1 - \xi) ^ {2}} = \sum_ {n = 1} ^ {\infty} n \xi^ {n - 1}, | \xi | <   1
$$

所以 $|i(z - i)| < 1$ 即 $|z - i| < 1$ 

$$
\frac {1}{[ 1 - i (z - i) ] ^ {2}} = \sum_ {n = 1} ^ {\infty} n i ^ {n - 1} (z - i) ^ {n - 1}
$$

$$
\begin{array}{r l} \text {所以} \frac {1}{z ^ {2} (z - i)} & = - \sum_ {n = 1} ^ {\infty} n i ^ {n - 1} (z - i) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n \cdot i ^ {2} \cdot i ^ {n - 1} (z - i) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n i ^ {n + 1} (z - i) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n \cdot \frac {i ^ {n + 1} \cdot i ^ {n + 1}}{i ^ {n + 1}} (z - i) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n \cdot \frac {i ^ {2 (n + 1)}}{i ^ {n + 1}} (z - i) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n \frac {(i ^ {2}) ^ {n + 1}}{i ^ {n + 1}} (z - i) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} \frac {n (z - i) ^ {n - 2}}{i ^ {n + 1}}, \quad 0 <   | z - i | <   1 \end{array}
$$

② $1 < |z - i| < +\infty$ 

$$
\frac {1}{(z - \mathrm{i} + \mathrm{i}) ^ {2}} = \frac {1}{(z - i) ^ {2}} \frac {1}{\left(1 + \frac {i}{z - i}\right) ^ {2}}
$$

因为 $\frac{1}{1+\xi}=1-\xi+\xi^{2}-\xi^{3}+\cdots,\mid\xi|<1$ 

所以 $\left(\frac{1}{1+\xi}\right)^{\prime}=-\frac{1}{(1+\xi)^{2}}=-(-1+2\xi-3\xi^{2}+\cdots)$ 

所以 $\frac{1}{\left(1 + \frac{i}{z - i}\right)^2} = 1 - 2\left(\frac{i}{z - i}\right) + 3\left(\frac{i}{z - i}\right)^2$ $= -4\left(^2\frac{i}{z - i}\right)^3 +\dots$ $= \sum_{n = 1}^{\infty}(-1)^{n + 1}n\left(\frac{i}{z - i}\right)^{n - 1}$ 

所以 $\frac{1}{z^2(z - i)} = \frac{1}{(z - i)^3}\sum_{n = 1}^{\infty}(-1)^{n + 1}n\left(\frac{i}{z - i}\right)^{n - 1}$ $= \sum_{n = 1}^{\infty}(-1)^{n + 1}n\frac{i^{n - 1}}{(z - i)^{n + 2}}$ $= \sum_{n = 0}^{\infty}(-1)^{n}\frac{(n + 1)i^{n}}{(z - i)^{n + 3}},1 <   |z - i| <   + \infty$ 

6) 在 $0 < |z - 1| < +\infty$ 

因为 $\sin z = z - \frac{z^{3}}{3!} + \frac{z^{5}}{5!} - \cdots, |z| < +\infty$ 所以 $\sin\frac{1}{1-z}=-\sin\frac{1}{z-1}$ $=-\left[\frac{1}{z-1}-\frac{1}{3!(z-1)^{3}}+\frac{1}{5!(z-1)^{5}}-\cdots\right]$ $=-\sum_{n=0}^{\infty}(-1)^{n}\frac{1}{(2n+1)!}\frac{1}{(z-1)^{2n+1}}$ $0<|z-1|<+\infty$ 

7)① 3 < |z| < 4 

$$
\frac {(z - 1) (z - 2)}{(z - 3) (z - 4)} = 1 - \frac {6}{4 - z} - \frac {2}{z - 3}
$$

$$
\begin{array}{l} = 1 - \frac {6}{4} \frac {1}{1 - \frac {z}{4}} - \frac {2}{z} \frac {1}{1 - \frac {3}{z}} \\ = 1 - \frac {3}{2} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{4}\right) ^ {n} - \frac {2}{z} \sum_ {n = - 1} ^ {\infty} \left(\frac {3}{z}\right) ^ {n} \\ = 1 - \frac {3}{2} \sum_ {n = 0} ^ {\infty} \frac {1}{4 ^ {n}} z ^ {n} - 2 \sum_ {n = - 1} ^ {\infty} \frac {3 ^ {n}}{z ^ {n + 1}} \end{array}
$$

$$
3 <   | z | <   4
$$

② $4 < |z| < +\infty$ 

$$
\begin{array}{r l} \frac {(z - 1) (z - 2)}{(z - 3) (z - 4)} & = 1 - \frac {6}{4 - z} - \frac {2}{z - 3} = 1 + \frac {6}{z - 4} - \frac {2}{z - 3} \\ & = 1 + \frac {6}{z} \frac {1}{1 - \frac {4}{z}} - \frac {2}{z} \frac {1}{1 - \frac {3}{z}} \\ & = 1 + \frac {6}{z} \sum_ {n = 0} ^ {\infty} \left(\frac {4}{z}\right) ^ {n} - \frac {2}{z} \sum_ {n = 0} ^ {\infty} \left(\frac {3}{z}\right) ^ {n} \\ & = 1 + \sum_ {n = 1} ^ {\infty} (3 \cdot 2 ^ {2 n - 1} - 2 \cdot 3 ^ {n - 1}) z ^ {- n}, \end{array}
$$

$$
4 <   | z | <   + \infty
$$

○17. 函数 $\operatorname{tg} \frac{1}{z}$ 能否在圆环域 $0 < |z| < R (0 < R < +\infty)$ 内展开成洛朗级数？为什么？

解 $f(z) = \operatorname{tg}\frac{1}{z}$ 

令

$$
z _ {k} = \frac {1}{k \pi + \frac {\pi}{2}}, k = 0, \pm 1, \dots
$$

有 $\operatorname{tg} \frac{1}{z_k} = \infty$ 

所以 $z_{k} = \frac{1}{k\pi + \frac{\pi}{2}}$ 是 $f(z) = \operatorname{tg}\frac{1}{z}$ 的奇点.

又因为 $\lim_{k\to \infty}z_k = 0$ ，所以 $\{z_k\}$ 以 $z = 0$ 为极限，即 $f(z) = \mathrm{tg}\frac{1}{z}$ 在 $z = 0$ 处的任意小的去心邻域内，总有不可导的点 $z_{k}$ 故不能保证 $f(z) = \operatorname{tg} \frac{1}{z}$ 在 $0 < |z| < R$ 内处处解析.所以 $f(z) = \operatorname{tg} \frac{1}{z}$ 不可以在 $0 < |z| < R$ 内展开为洛朗级数.如果 $k$ 为满足关系 $k^2 < 1$ 的实数，证明：

$$
\begin{array}{l} \sum_ {n = 0} ^ {\infty} k ^ {n} \sin (n + 1) \theta = \frac {\sin \theta}{1 - 2 k \cos \theta + k ^ {2}}; \\ \sum_ {n = 0} ^ {\infty} k ^ {n} \cos (n + 1) \theta = \frac {\cos \theta - k}{1 - 2 k \cos \theta + k ^ {2}}. \end{array}
$$

[提示 对 $|z| > k$ 展开 $(z - k)^{-1}$ 的洛朗级数，并在展开式的结果中令 $z = e^{i\theta}$ ，再令两边的实部与实部相等，虚部与虚部相等.]

证明 在 $|z| > k$ 时

$$
\frac {1}{z - k} = \frac {1}{z \left(1 - \frac {k}{z}\right)} = \sum_ {n = 0} ^ {\infty} \frac {k ^ {n}}{z ^ {n + 1}} \left(k ^ {2} <   1\right)
$$

令 $z = \mathrm{e}^{i\theta}$ 

则

$$
\begin{array}{r l} \frac {1}{z - k} & = \frac {1}{\cos \theta - k + \mathrm{i} \sin \theta} = \frac {\cos \theta - k - \mathrm{i} \sin \theta}{(\cos \theta - k) ^ {2} + \sin^ {2} \theta} \\ & = \frac {\cos \theta - k - \mathrm{i} \sin \theta}{1 - 2 k \cos \theta + k ^ {2}} \end{array}\tag{①}
$$

$$
\begin{array}{r l} \sum_ {n = 0} ^ {\infty} \frac {k ^ {n}}{z ^ {n + 1}} & = \sum_ {n = 0} ^ {\infty} k ^ {n} e ^ {- (n + 1) \theta i} \\ & = \sum_ {n = 0} ^ {\infty} k ^ {n} [ \cos (n + 1) \theta - \mathrm{i} \sin (n + 1) \theta ] \end{array}\tag{②}
$$

① = ② $\Rightarrow$ 两边的实部相等、虚部相等，得证.

○ 19. 如果 C 为正向圆周 $\left| z \right| = 3$ ，求积分 $\oint_{C} f(z) dz$ 的值。设 $f(z)$ 为
1) $\frac{1}{z(z+2)}$ ; 2) $\frac{z+2}{(z+1)z}$ ;

3) $\frac{1}{z(z + 1)^2}$ ; 4) $\frac{z}{(z + 1)(z + 2)}$ . 

解 1) 因为 $\frac{1}{z(z + 2)} = \frac{1}{2z} \cdot \frac{1}{1 + \frac{z}{2}} = \frac{1}{2z}\left(1 - \frac{z}{2} + \frac{z^2}{4} - \cdots\right)$ 

因为 $\left|\frac{z}{2}\right|<1$ , 所以 $\left|z\right|<2$ 

故 $f(z) = \frac{1}{z(z + 2)}$ 在域 $C: |z| = 3$ 内不全解析.

设 $C_{1}, C_{2}$ 为两两互不相交，互不包含的圆周，且各自包围奇点 z = 0, z = -2

$$
\begin{array}{r l} \oint_ {C} f (z) \mathrm{d} z & = \left(\oint_ {C _ {1}} + \oint_ {C _ {2}}\right) f (z) \mathrm{d} z \\ & = \oint_ {C _ {1}} \frac {1}{z (z + 2)} \mathrm{d} z + \oint_ {C _ {2}} \frac {1}{z (z + 2)} \mathrm{d} z \\ & = \frac {1}{2} \cdot 2 \pi \mathrm{i} + \frac {1}{- 2} \cdot 2 \pi \mathrm{i} = 0 \end{array}
$$

2) 因为 $\frac{z+2}{(z+1)z}=\frac{1}{z}\left(1+\frac{1}{1+z}\right)$ 

故在 C: $|z|=3$ 内 $f(z)$ 不全解析.

设 $C_{1}, C_{2}$ 为既不相交又不包含且各自包含奇点 z = 0, z

## $= -1$ 的小圆周.

由柯西积分公式

$$
\oint_ {C} \frac {z + 2}{z (z + 1)} \mathrm{d} z = \left(\oint_ {C _ {1}} + \oint_ {C _ {2}}\right) f (z) \mathrm{d} z = 2 \cdot 2 \pi \mathrm{i} - 2 \pi \mathrm{i} = 2 \pi \mathrm{i}
$$

3）设 $C_1, C_2$ 为互不相交，又互不包含的两小圆域，且各自包含着奇点 $z = 0, z = -1$ 

所以 $\oint_{C}f(z)\mathrm{d}z = \left(\oint_{C_1} + \oint_{C_2}\right)f(z)\mathrm{d}z$ $= \oint_{C_1}\Bigl (\frac{1}{z} -\frac{1}{z + 1} -\frac{1}{(z + 1)^2}\Bigr)\mathrm{d}z$ 

$$
\begin{array}{l} + \oint_ {C _ {2}} \left(\frac {1}{z} - \frac {1}{z + 1} - \frac {1}{(z + 1) ^ {2}}\right) d z \\ = 2 \pi \mathrm{i} - 2 \pi \mathrm{i} = 0. \end{array}
$$

4）设 $C_{1}, C_{2}$ 为互不相交且互不包含的两小圆域，且各自包围着奇点 z = -1, z = -2，

$$
\begin{array}{r l} \oint_ {C} \frac {z}{(z + 1) (z + 2)} \mathrm{d} z & = \left(\oint_ {C _ {1}} + \oint_ {C _ {2}}\right) f (z) \mathrm{d} z \\ & = \frac {- 1}{- 1 + 2} 2 \pi \mathrm{i} + \frac {- 2}{- 2 + 1} 2 \pi \mathrm{i} \\ & = 2 \pi i \end{array}
$$

☐ 20. 试求积分 $\oint_{C}\left(\sum_{n=-2}^{\infty}z^{n}\right)\mathrm{d}z$ 的值, 其中 C 为单位圆 $|z|=1$ 内的任何一条不经过原点的简单闭曲线.

分析 考查级数积分的求值方法,先利用级数展开,逐项积分即可.

解 $\sum_{n = -2}^{\infty}z^{n} = z^{-2} + z^{-1} + \sum_{n = 0}^{\infty}z^{n}$ 

因为 $\sum_{n=0}^{\infty} z^n$ 在 $|z| < 1$ 内收敛, 所以可对其逐项积分:

$$
\begin{array}{r l} \oint_ {C} (\sum_ {n = - 2} ^ {\infty} z ^ {n}) \mathrm{d} z & = \oint_ {C} (z ^ {- 2} + z ^ {- 1} + \sum_ {n = 0} ^ {\infty} z ^ {n}) d z \\ & = \oint_ {C} z ^ {- 2} \mathrm{d} z + \oint_ {C} z ^ {- 1} \mathrm{d} z + \sum_ {n = 0} ^ {\infty} \oint_ {C} z ^ {n} \mathrm{d} z \\ & = 0 + 2 \pi \mathrm{i} + 0 = 2 \pi \mathrm{i}. \end{array}
$$

$\left[\begin{array}{l}\text{已知}:\oint_{C}\frac{\mathrm{d}z}{(z - z_0)^{n + 1}} = \left\{ \begin{array}{ll}0 & n\neq 0\\ 2\pi \mathrm{i} & n = 0 \end{array} \right.,f(z) = z^n \text{在}|z| <   1\right.$ 内解析]

# 第五章

## 留数

## 内容提要

## 一、解析函数在孤立奇点邻域内的性态

## 1. 孤立奇点的定义

如果 $z_{0}$ 是 $f(z)$ 的奇点，且存在 $z_{0}$ 的某邻域， $f(z)$ 在此邻域内除了 $z_{0}$ 点外再无其它奇点，那么称 $z_{0}$ 为 $f(z)$ 的孤立奇立.

2. 解析函数在有限远奇点邻域内的性态

若 $z_0$ 为 $f(z)$ 的孤立奇点，则必存在 $\delta > 0$ ，使得 $f(z)$ 于圆环 $0 < |z - z_0| < \delta$ 内解析，由第四章可知 $f(z)$ 在此圆环内可展成洛朗级数：

$$
f (z) = \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} + \sum_ {n = 1} ^ {+ \infty} C _ {- n} (z - z _ {0}) ^ {- n}\tag{①}
$$

若式 ① 中不含, 只含有限个、含无穷多个 $z - z_0$ 的负幂项, 那么分别称 $z_0$ 为 $f(z)$ 的可去奇点、极点、本性奇点.

(1) 如果 $z_{0}$ 为 $f(z)$ 的孤立奇点，则下列三条是等价的。因此每一条都是可去奇点的特征。

① $f(z)$ 在 $z_{0}$ 点的洛朗展式中不含 $z-z_{0}$ 的负幂项，即

$$
f (z) = C _ {0} + C _ {1} \left(z - z _ {0}\right) + \dots + C _ {n} \left(z - z _ {0}\right) ^ {n} + \dots
$$

② $\lim_{z\to z_{0}}f(z)=C_{0}\quad(\neq\infty)$ 

③ $f(z)$ 在 $z_{0}$ 点的某去心邻域内有界.

此性质再次反映了解析函数函数值之间深刻的内在联系. 因为在实函数中, 函数在某点邻域内有界显然不能保证在该点可微, 也不能保证在该点连续.

(2) 如果 $z_{0}$ 为 $f(z)$ 的孤立奇点, 则下列三条中的每一条都是 m 级极点的特征.

① $f(z)$ 在 $z_{0}$ 点的洛朗展式为

$$
\begin{array}{r l} f (z) & = \frac {C _ {- m}}{(z - z _ {0}) ^ {m}} + \dots + \frac {C _ {- 1}}{z - z _ {0}} + \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} \\ & (C _ {- m} \neq 0, m > 0) \end{array}
$$

② $f(z)$ 在 $z_{0}$ 的某去心领域内能表示成

$$
f (z) = \frac {\lambda (z)}{(z - z _ {0}) ^ {m}}
$$

或

$$
\lim _ {z \rightarrow z _ {0}} (z - z _ {0}) ^ {m} f (z) = \lambda (z _ {0}) (\neq \infty)
$$

其中， $\lambda(z)$ 在 $z_0$ 的邻域内解析，且 $\lambda(z_0) \neq 0$ ；

③ $g(z)=\frac{1}{f(z)}$ 以 $z_{0}$ 为 m 级零点（可去奇点当做解析点看）.

下述定理也能说明极点的特征,其缺点是不可能指明极点的级;

$f(z)$ 的孤立奇点 $z_0$ 为极点 $\Leftrightarrow \lim_{z\to z_0}f(z) = \infty$ 

(3) 如果 $z_{0}$ 为 $f(z)$ 的孤立奇点, 则下列二条中每一条都是本性奇点的特征:

① $f(z)$ 在 $z_0$ 点的洛朗展式中含有无穷多 $z - z_0$ 的负幂项；

② $\lim_{z\to z_{0}}f(x)$ 不存在.

利用极限判断奇点的类型,当极限是 $\left(\frac{0}{0}\right)$ 型时,可以像在

《高等数学》中那样用 L'Hospital 法则来求.

如果 $f(z)$ 与 $g(z)$ 是以 $z_0$ 为零点的两个不恒等于零的解析函数，那么

$$
\lim _ {z \rightarrow z _ {0}} \frac {f (z)}{g (z)} = \lim _ {z \rightarrow z _ {0}} \frac {f ^ {\prime} (z)}{g ^ {\prime} (z)}
$$

## 3. 解析函数在无穷远点的性态

无穷远点 $\infty$ 总是复变函数的奇点.  
若 $f(z)$ 在无穷远点 $\infty$ 的去心领域 $R < |z| < +\infty$ 内解析，则称 $z = \infty$ 为 $f(z)$ 是孤立奇点.  
通过变换 $t = \frac{1}{z}$ ，将研究 $f(z)$ 在孤立奇点 $z = \infty$ 处的分类与性态转化为研究函数 $f(\frac{1}{t})$ 在孤立奇点 $t = 0$ 处的分类与性态. 若 $t = 0$ 为 $f(\frac{1}{t})$ 的可去奇点、极点、本性奇点，则 $z = \infty$ 就是 $f(z)$ 的可去奇点、极点、本性奇点. $z = \infty$ 为 $f(z)$ 的可去奇点、极点、本性奇点的充要条件分别是 $\lim_{z \to \infty} f(z)$ 存在且有限、 $\lim_{z \to \infty} f(z) = \infty, \lim_{z \to \infty} f(z)$ 不存在.  
若 $f(z)$ 在 $z = \infty$ 的去心领域 $R < |z| < +\infty$ 内的洛朗级数中不含 $z$ 的正幂项、含有限多个 $z$ 的正幂项，且最高正幂项为 $z^m$ 、含无限多个 $z$ 的正幂项，则 $z = \infty$ 为 $f(z)$ 的可去奇点、 $m$ 级极点、本性奇点.

## 二、留数的定义及留数定理

## 1. 留数及其计算

设 $a(\neq \infty)$ 为 $f(z)$ 的孤立奇点，那么 $f(z)$ 在 $a$ 的留数 $\operatorname{Res}[f(z), a] = \frac{1}{2\pi i} \oint_{c} f(z) \, \mathrm{d}z = c_{-1}$ ，其中 $c$ 是 $a$ 的去心邻域内围绕 $a$ 的任意一条正向简单闭曲线.

计算留数最基本的方法就是求洛朗展开式中负幂项 $c_{-1}(z -$ $a)^{-1}$ 的系数 $c_{-1}$ . 但是如果知道奇点 $a$ 的类型, 那么留数的计算也许稍简便些. 例如当 $a (\neq \infty)$ 为可去奇点时 $\operatorname{Res}[f(z), a] = 0$ . 对于极点处留数的计算, 有如下公式或规则:

(1) 如果 a 为 $f(z)$ 的 m 级极点, 那么

$$
\operatorname{Res} [ f (z), a ] = \frac {1}{(m - 1) !} \lim _ {z \rightarrow a} \frac {\mathrm{d} ^ {m - 1}}{\mathrm{d} z ^ {m - 1}} [ (z - a) ^ {m} f (z) ].
$$

特别地, 如果 a 为 $f(z)$ 的简单极点 $(m=1)$ , 则 $\operatorname{Res}[f(z), a] = \lim_{z \to a} (z - a)f(z)$ .

注 如果极点 a 的实际级数比 m 低时, (1) 仍然有效.

(2) 设 $a$ 为 $f(z) = \frac{P(z)}{Q(z)}$ 的一级极点（只要 $P(z)$ 与 $Q(z)$ 在点 $a$ 解析且 $P(a) \neq 0, Q(a) = 0, Q'(a) \neq 0$ ），那么

$$
\operatorname{Res} \left[ \frac {P (z)}{Q (z)}, a \right] = \frac {P (a)}{Q ^ {\prime} (a)}.
$$

注 如果 $P(z)$ 与 $Q(z)$ 在 $a$ 点解析， $a$ 为 $Q(z)$ 的一级零点，则同样有 $\operatorname{Res}\left[\frac{P(z)}{Q(z)}, a\right] = \frac{P(a)}{Q'(a)}$ 。如果 $z = \infty$ 为 $f(z)$ 的孤立奇点，那么 $f(z)$ 在 $z = \infty$ 的留数 $\operatorname{Res}[f(z), \infty] = \frac{1}{2\pi i} \oint_{c} - f(z) \, \mathrm{d}z = -c_{-1}$ ，其中 $c$ 为 $r < |z| < +\infty$ 内绕原点的任意一条正向简单闭曲线。函数在 $\infty$ 处的留数就是洛朗展开式负幂项 $c_{-1} z^{-1}$ 前系数的相反数： $-c_{-1}$ 。当 $z = \infty$ 为 $f(z)$ 的可去奇点时，按定义 $\operatorname{Res}[f(z), \infty]$ 可以不等于零。

2. 留数定理

设函数 $f(z)$ 在区域 D 内除有限个孤立奇点 $z_{1}, z_{2}, \cdots, z_{n}$ 外处处解析，C 是 D 内包围诸奇点的一条正向简单闭曲线，那么

$$
\oint_ {C} f (z) \mathrm{d} z = 2 \pi i \sum_ {k = 1} ^ {n} \operatorname{Res} [ f (z), z _ {k} ].
$$

由柯西定理极易得到以上的留数定理,更确切地说,留数定理是柯西定理的一个直接应用,它把计算封闭曲线积分的整体问题,化为计算各孤立奇点处留数的局部问题,即利用留数计算积分. 因此, 有必要专门研究留数的计算.

## 三、用留数定理计算定积分

1. 形如 $\int_{0}^{2\pi} R(\cos \theta, \sin \theta) \, \mathrm{d}\theta$ 的定积分的计算其中 $R(\cos \theta, \sin \theta)$ 为 $\cos \theta$ 与 $\sin \theta$ 的有理函数.

作变换,令

$$
z = \mathrm{e} ^ {i \theta}, \mathrm{d} z = i z \mathrm{d} \theta = i \mathrm{e} ^ {i \theta} \mathrm{d} \theta
$$

$$
\mathrm{d} \theta = \frac {\mathrm{d} z}{i z}
$$

$$
\sin \theta = \frac {1}{2 i} \left(\mathrm{e} ^ {i \theta} - \mathrm{e} ^ {- i \theta}\right) = \frac {z ^ {2} - 1}{2 i z}
$$

$$
\cos \theta = \frac {1}{2} \left(\mathrm{e} ^ {i \theta} + \mathrm{e} ^ {- i \theta}\right) = \frac {z ^ {2} + 1}{2 z}
$$

则

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} R (\cos \theta , \sin \theta) \mathrm{d} \theta & = \oint_ {| z | = 1} R \left[ \frac {z ^ {2} + 1}{2 z}, \frac {z ^ {2} - 1}{2 i z} \right] \frac {\mathrm{d} z}{i z} \\ & = \oint_ {| z | = 1} f (z) \mathrm{d} z \end{array}
$$

其中

$$
f (z) = R \left[ \frac {z ^ {2} + 1}{2 z}, \frac {z ^ {2} - 1}{2 \mathrm{i} z} \right] \frac {1}{\mathrm{i} z}
$$

然后由留数定理求得积分值为 $2\pi i \sum_{k=1}^{n} \operatorname{Res}[f(z), z_k]$ 其中 $z_k (k = 1, 2, \cdots, n)$ 为 $f(z)$ 在单位圆周内的所有孤立奇点.

2. 形如 $\int_{-\infty}^{+\infty} R(x) \, \mathrm{d}x$ 的积分的计算

其中 $R(x)$ 为 $x$ 的有理函数，且分母的次数比分子的次数至少高二次， $R(z)$ 在实轴上无孤立奇点.则

$$
\int_ {- \infty} ^ {+ \infty} R (x) \mathrm{d} x = 2 \pi \mathrm{i} \sum \operatorname{Res} [ R (z), z _ {k} ],
$$

其中 $z_{k}$ 为 $R(z)$ 在上半平面内的极点.

3. 形如 $\int_{-\infty}^{+\infty} R(x) e^{ia x} dx (a > 0)$ 的积分的计算
其中 $R(x)$ 是 x 的有理函数, 分母的次数比分子次数至少高一次, 且 $R(z)$ 在实轴上无孤立奇点. 则

$$
\int_ {- \infty} ^ {+ \infty} R (x) \mathrm{e} ^ {i a x} \mathrm{d} x = 2 \pi i \sum \operatorname{Res} [ R (z) \mathrm{e} ^ {i a z}, z _ {k} ],
$$

其中 $z_{k}$ 为 $R(z)$ 在上半平面内的极点.

## 典型例题与解题技巧

## 【例 1】试求下列函数的所有有限孤立奇点,并判断它们的类型

(1) $f(z)=\frac{\operatorname{tg}z}{z^{2}-\frac{\pi}{6}z};$ 

(3) $f(z)=\frac{\sin3z-3\sin z}{\sin z(z-\sin z)}$ ; 

(2) $f(z)=\frac{z^{2}}{\sin\frac{1}{z+1}};$ 

(4) $f(z)=\frac{z-\frac{\pi}{4}}{z(\sin z-\cos z)}.$ 

## 解题分析 为了求出函数的孤立奇点,首先必须求出它的所有奇点,其次要判定它们是否孤立,最后再选择适当的方法判断奇点的类型.

解题过程 (1) 显然, $z = 0$ 与 $z = \frac{\pi}{6}$ 是 $f(z)$ 的奇点. 又由于 $\cos z$ 的零点为 $z_{k} = k\pi + \frac{\pi}{2} (k = 0, \pm 1, \pm 2, \dots)$ , 所以 $z_{k}$ 都是 $f(z)$ 的奇点. 容易看出 $0, \frac{\pi}{6}$ 及 $z_{k}$ 都是有限孤立奇点. 因为 $z = 0$ 是分子 $\operatorname{tg} z$ 的一级零点, 也是分母的一级零点, 所以它是 $f(z)$ 的可去奇点. 其余奇点都是 $f(z)$ 的一级极点.

(2) 由于 z = -1 与 $z_{k} = \frac{1}{k\pi} - 1 (k = \pm 1, \pm 2, \cdots)$ 都是 $f(z)$ 的有限奇点，并且 $z_{k} \rightarrow -1 (k \rightarrow \infty)$ ，故 z = -1
不是孤立奇点．因此， $f(z)$ 的有限孤立奇点为 $z_{k}=$ $\frac{1}{k\pi}-1(k=\pm1,\pm2,\cdots)$ ，并且，它们都是一级极点.

(3) 易见 $z = k\pi (k = 0, \pm 1, \pm 2, \cdots)$ 都是 $f(z)$ 的奇点，并且是孤立的．下面判断它们的类型．由于

$$
\begin{array}{r l} z - \sin z & = z - \left(z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots\right) \\ & = z ^ {3} \left(\frac {1}{3 !} - \frac {z ^ {2}}{5 !} + \dots\right) = z ^ {3} \varphi (z), \end{array}
$$

其中 $\varphi(z)=\frac{1}{3!}-\frac{z^{2}}{5!}+\cdots$ 是解析函数，且 $\varphi(0)=\frac{1}{3!}\neq0$ ，所以 z=0 是 $z-\sin z$ 的三级零点，因而是分母的四级零点．又因为

$$
\begin{array}{r l} \sin 3 z - 3 \sin z & = \left[ 3 z - \frac {1}{3 !} (3 z) ^ {3} + \frac {1}{5 !} (3 z) ^ {5} - \dots \right] \\ & - 3 \left(z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots\right) \\ & = - \frac {3 ^ {3} - 3}{3 !} z ^ {3} + \frac {3 ^ {5} - 3}{5 !} z ^ {5} - \dots \\ & = z ^ {3} \psi (z) \end{array}
$$

其中 $\psi(z) = -\frac{3^{3}-3}{3!} + \frac{3^{5}-3}{5!} z^{2} - \cdots$ 是解析函数，且 $\psi(0) \neq 0$ ，所以 z = 0 是分子的三级零点，从而知 z = 0 是 $f(z)$ 的一级极点。

根据极限的有理运算法则和洛必达法则，

$$
\begin{array}{r l}\lim _ {z \rightarrow k \pi} \frac {\sin 3 z - 3 \sin z}{(z - \sin z) \sin z}&= \frac {1}{k \pi} \lim _ {z \rightarrow k \pi} \frac {\sin 3 z - 3 \sin z}{\sin z}\\&= \frac {1}{k \pi} \lim _ {z \rightarrow k \pi} \frac {3 \cos 3 z - 3 \cos z}{\cos z}\\&= 0\end{array}
$$

所以 $z = k\pi (k = \pm 1, \pm 2, \cdots)$ 是 $f(z)$ 的可去奇点。此题中，为了判定奇点 z = 0 的类型，将分子与分母分别展开为洛朗级数，判断它的级数，需利用零用与极点的关系。对于 $z = k\pi (k = \pm 1, \pm 2, \cdots)$ ，用求$f(z)$ 的极限的方法来判定.

(4) 容易看出, z = 0 是 $f(z)$ 的奇点, 分母 $\sin z - \cos z$ 的零点也是 $f(z)$ 的奇点. 由于

$$
\sin z - \cos z = \sqrt {2} \sin \left(z - \frac {\pi}{4}\right)
$$

所以 $\sin z - \cos z$ 的零点是 $z = k\pi + \frac{\pi}{4} (k = 0, \pm1, \pm2, \cdots)$ ，并且都是一级的，从而得知 z = 0 与 $z = k\pi + \frac{\pi}{4} (k = \pm1, \pm2, \cdots)$ 都是 $f(z)$ 的一级极点。又因 $z = \frac{\pi}{4}$ 也是分子的一级零点，所以 $z = \frac{\pi}{4}$ 是它的可去奇点。

【例 2】求下列函数在所有孤立奇点处的留数：
(1) $\frac{z^{2}}{\cos z-1}$ ; (2) $\frac{1}{\sin\frac{1}{z}}$ .

解题分析 求出函数的奇点(不解析点,无穷远点也应考虑在内),找出孤立奇点(注意:并非所有奇点都是孤立的),然后根据每一类孤立奇点的特征来判定类型,明确计算留数的方法,即用公式或规则(特别适合于极点的情形)还是用洛朗展开式求 $c_{-1}$ (一般方法).

解题过程 (1) 函数 $f(z) = \frac{z^2}{\cos z - 1}$ 有奇点: $2k\pi (k = 0, \pm 1, \pm 2, \dots)$ (分母的零点) 与 $\infty$ . 显然当 $k \to \infty$ 时 $2k\pi$ 以 $\infty$ 为极限点, $\infty$ 为非孤立奇点. 又 $\cos z - 1$ 以 $2k\pi$ 为二级零点, $z = 0$ 为分子的二级零点, 所以 $z = 0$ 为 $f(z)$ 的可去奇点 [也可由 $\lim_{z \to 0} f(z) = -2$ 推知], $2k\pi (k = \pm 1, \pm 2, \dots)$ 为 $f(z)$ 的二级极点. 由公式 $\operatorname{Res}[f(z), 0] = 0$ 

$$
\operatorname{Res} [ f (z), 2 k \pi ] = \lim _ {z \rightarrow 2 k \pi} \left[ (z - 2 k \pi) ^ {2} \frac {z ^ {2}}{\cos z - 1} \right] ^ {\prime}
$$

$$
(k = \pm 1, \pm 2, \dots \dots)
$$

注意到 $\cos z - 1 = \cos(z - 2k\pi) - 1 = (z - 2k\pi)^{2}\varphi(z)$ ，其中 $\varphi(z) = -\frac{1}{2!} + \frac{1}{4!}(z - 2k\pi)^{2} - \frac{1}{6!}(z - 2k\pi)^{4} + \cdots.$ 

$$
\begin{array}{r l}\operatorname{Res} [ f (z), 2 k \pi ]&= \lim _ {z \rightarrow 2 k \pi} \left(\frac {z ^ {2}}{\varphi (z)}\right) ^ {\prime}\\&= \lim _ {z \rightarrow 2 k \pi} \frac {2 z \varphi (z) - z ^ {2} \varphi^ {\prime} (z)}{\varphi^ {2} (z)}\\&= \frac {4 k \pi \left(- \frac {1}{2 !}\right) - 0}{\left(- \frac {1}{2 !}\right) ^ {2}}\\&= - 8 k \pi , (k = \pm 1, \pm 2, \dots)\end{array}
$$

(2) 函数 $f(z)=\frac{1}{\sin\frac{1}{z}}$ 有奇点: $0,\infty,\frac{1}{k\pi}(k=\pm1,\pm2,$ …). 显然 0 为非孤立奇点, $\frac{1}{k\pi}$ 为 $\sin\frac{1}{z}$ 的一级零点,
所以 $\frac{1}{k\pi}$ 为 $f(z)$ 的一级极点.由公式

$$
\operatorname{Res} \left[ f (z), \frac {1}{k \pi} \right] = \left. \frac {1}{(\sin \frac {1}{z}) ^ {\prime}} \right| _ {z = \frac {1}{k \pi}} = \frac {(- 1) ^ {k + 1}}{k ^ {2} \pi^ {2}}   (k = \pm 1, \pm 2, \dots)
$$

$$
\begin{array}{r l} \operatorname{Res} [ f (z), \infty ] & = - \operatorname{Res} \left[ \frac {1}{z ^ {2}} f \left(\frac {1}{z}\right), 0 \right] \\ & = - \operatorname{Res} \left[ \frac {1}{z ^ {2} \sin z}, 0 \right] \\ & = - \left. \frac {1}{2 !} \left(\frac {z}{\sin z}\right) ^ {\prime \prime} \right| _ {z = 0} \end{array}
$$

这里 $\frac{1}{z^{2}\sin z}$ 以z=0为三级极点.令 $\frac{1}{\varphi(z)}=\frac{z}{\sin z}$ ，易知 $\varphi(z)=1-\frac{1}{3!}z^{2}+\frac{1}{4!}z^{4}-\cdots$ .故

$$
\begin{array}{r l} \operatorname{Res} [ f (z), \infty ] & = - \left. \frac {1}{2 !} \left(\frac {1}{\varphi (z)}\right) ^ {\prime \prime} \right| _ {z = 0} \\ & = \frac {1}{2} \frac {\varphi^ {\prime \prime} (0) \varphi (0) - 2 (\varphi^ {\prime} (0)) ^ {2}}{(\varphi (0)) ^ {3}} = - \frac {1}{6} \end{array}
$$

## 【例3】 计算下列积分

(1) $\oint_{|z|=2} \frac{2z-1}{z(z-1)^2} \mathrm{d}z$ ; 

$$
(2) \oint_ {C} \frac {\mathrm{d} z}{(z - 1) ^ {2} (z ^ {2} + 1)}, \quad C: x ^ {2} + y ^ {2} = 2 (x + y);
$$

(3) $\int_{|z|=n}\operatorname{tg}\pi z\mathrm{d}z(n$ 为正整数 $)$ ;

(4) $\int_{|z - 2\pi| = 2\pi}\frac{1}{\mathrm{e}^z - i^i}\mathrm{d}z;$ 

(5) $\int_{c}\frac{1}{1+z^{4}}dz$ ，其中C为正向椭圆： $x^{2}-xy+y^{2}+x+y=0(z=x+iy)$ .

解题分析 利用留数定理计算复积分,一般先要求出被积函数在积分路径内部的孤立奇点,判断类型,计算出奇点处的留数,应用留数定理便可以得到所求的积分值.如果积分路径内部孤立奇点处的留数计算比较困难时,也可以类似地考查被积函数在积分路径外部孤立奇点处的留数计算.

解题过程 (1) 令

$$
f (z) = \frac {2 z - 1}{z (z - 1) ^ {2}}
$$

$f(z)$ 在圆周 $|z| = 2$ 内只有二个极点， $z = 0$ 为一级极点， $z = 1$ 为二级极点，由留数计算规则知

$$
\underset {z = 0} {\operatorname{Res}} f (z) = \frac {2 z - 1}{(z - 1) ^ {2}} \mid_ {z = 0} = - 1
$$

$$
\underset {z = 1} {\operatorname{Res}} f (z) = \left(\frac {2 z - 1}{z}\right) ^ {\prime} | _ {z = 1} = 1
$$

## 由留数定理得

$$
\oint_ {| z | = 2} \frac {2 z - 1}{z (z - 1) ^ {2}} \mathrm{d} z = 2 \pi i (- 1 + 1) = 0
$$

(2) 由线 C 为圆周

$$
(x - 1) ^ {2} + (y - 1) ^ {2} = 2
$$

被积函数

$$
f (z) = \frac {1}{(z - 1) ^ {2} (z ^ {2} + 1)}
$$

有两个一级极点 $z = \pm i$ ，一个二级极点 $z = 1$ ，只有 $z = 1,z = i$ 在 $C$ 的内部， $z = -i$ 在 $C$ 的外部.

$$
\begin{array}{r l} \underset {z = i} {\operatorname{Res}} f (z) & = \left[ \frac {1}{\frac {(z - 1) ^ {2}}{(z ^ {2} + 1) ^ {\prime}}} \right] _ {z = i} = \frac {1}{(z - 1) ^ {2}} \cdot \frac {1}{2 z} | _ {z = i} \\ & = \frac {1}{4} \end{array}
$$

$$
\begin{array}{r l} \underset {z = 1} {\operatorname{Res}} f (z) & = \left[ \frac {1}{(z ^ {2} + 1)} \right] _ {z = 1} ^ {\prime} \\ & = - \frac {2 z}{(z ^ {2} + 1) ^ {2}} | _ {z = 1} = - \frac {1}{2} \end{array}
$$

由留数定理知

$$
\begin{array}{r l} \oint_ {C} \frac {\mathrm{d} z}{(z - 1) ^ {2} (z ^ {2} + 1)} & = 2 \pi i \left[ \underset {z = i} {\operatorname{Res}} f (z) + \underset {z = 1} {\operatorname{Res}} f (z) \right] \\ & = 2 \pi i \left[ \frac {1}{4} - \frac {1}{2} \right] = - \frac {\pi \mathrm{i}}{2} \end{array}
$$

(3) 被积函数 $\operatorname{tg}\pi z = \frac{\sin\pi z}{\cos\pi z}$ 在 $|z| = n$ 内有孤立奇点： $k+\frac{1}{2}(k=0,\pm1,\pm2,\cdots,\pm(n-1),-n)$ ，均为

一阶极点．由公式

$$
\operatorname{Res} \left[ \operatorname{tg} \pi z, k + \frac {1}{2} \right] = \left. \frac {\sin \pi z}{(\cos \pi z) ^ {\prime}} \right| _ {z = k + \frac {1}{2}} = - \frac {1}{\pi}
$$

于是由留数定理

$$
\int_ {| z | = n} \operatorname{tg} \pi z \mathrm{d} z = 2 \pi i \sum_ {\left| k + \frac {1}{2} \right| <   n} \operatorname{Res} \left[ \operatorname{tg} \pi z, k + \frac {1}{2} \right]
$$

$$
= 2 \pi i \left(2 n \frac {- 1}{\pi}\right) = - 4 n i
$$

(4) 由 $i^i = \mathrm{e}^{i\ln i} = \mathrm{e}^{-(\frac{\pi}{2} + 2k\pi)}$ 可知被积函数 $f(z) = \frac{1}{\mathrm{e}^z - i^i}$ 以 $z_k = -\left(\frac{\pi}{2} + 2k\pi\right)(k = 0, \pm 1, \pm 2, \dots)$ 为一阶极点，其中 $z_{-1} = 2\pi - \frac{\pi}{2}$ 与 $z_{-2} = 4\pi - \frac{\pi}{2}$ 包含在 $|z - 2\pi| = 2\pi$ 内部。由公式，

$$
\begin{array}{r l} \operatorname{Res} [ f (z), z _ {k} ] & = \frac {1}{(\mathrm{e} ^ {z} - i ^ {i}) ^ {\prime}} \Bigg | _ {z = z _ {k}} = \mathrm{e} ^ {\frac {\pi}{2} + 2 k \pi} \\ & (k = 0, \pm 1, \pm 2, \dots) \end{array}
$$

以按 $i^{i} = e^{z-1}$ 理解为例,由留数定理

$$
\begin{array}{r l} \int_ {| z - 2 \pi | = 2 \pi} \frac {1}{\mathrm{e} ^ {z} - i ^ {i}} \mathrm{d} z & = 2 \pi i \operatorname{Res} [ f (z), z _ {- 1} ] \\ & = 2 \pi i \mathrm{e} ^ {- \frac {3 \pi}{2}} \end{array}
$$

其余情况类似.

(5) 所给椭圆的内部由不等式 $x^{2}-xy+y^{2}+x+y<0$ 来描述, 被积函数 $\frac{1}{1+z^{4}}$ 的 4 个一阶极点 $\pm\frac{1}{\sqrt{2}}\pm\frac{1}{\sqrt{2}}i$ 中只有一个即 $z_{0}=-\frac{1}{\sqrt{2}}-\frac{1}{\sqrt{2}}i$ 位于椭圆 C 的内部. 所以由留数定理

$$
\begin{array}{r l} \int_ {C} \frac {\mathrm{d} z}{1 + z ^ {4}} & = 2 \pi i \operatorname{Res} \left[ \frac {1}{1 + z ^ {4}}, z _ {0} \right] \\ & = 2 \pi i \frac {1}{4 z _ {0} ^ {3}} = \frac {\pi}{2 \sqrt {2}} (- 1 + i) \end{array}
$$

【例4】指出下列函数在零点 $z = 0$ 的级：

(1) $z^{2}(e^{z^{2}}-1)$ ; (2) $6\sin z^{3}+z^{3}(z^{6}-6)$ . 

解题分析 利用导数或展开式验证.

解题过程 （1）用求导数验证：记 $f(z)=z^{2}(e^{z^{2}}-1)$ ， $f(0)=0$ ，不难计算

$$
f ^ {\prime} (z) = - 2 z + 2 \left(z ^ {3} + z\right) \mathrm{e} ^ {z ^ {2}}, \quad f ^ {\prime} (0) = 0,
$$

$$
f ^ {\prime \prime} (z) = \left(4 z ^ {4} + 1 0 z ^ {2} + 2\right) \mathrm{e} ^ {z ^ {2}} - 2, \quad f ^ {\prime \prime} (0) = 0,
$$

$$
f ^ {\prime \prime \prime} (z) = \left(8 z ^ {5} + 3 6 z ^ {3} + 2 4 z\right) \mathrm{e} ^ {z ^ {2}}, \quad f ^ {\prime \prime \prime} (0) = 0,
$$

$$
f ^ {(4)} (z) = \left(1 6 z ^ {6} + 1 1 2 z ^ {4} + 1 5 6 z ^ {2} + 2 4\right) \mathrm{e} ^ {z ^ {2}}, f ^ {(4)} (0) = 2 4.
$$

即

$$
f (0) = f ^ {\prime} (0) = f ^ {\prime \prime} (0) = f ^ {\prime \prime \prime} (0) = 0, \quad f ^ {(4)} (0) \neq 0,
$$

故 $z = 0$ 为函数 $z^2 (\mathrm{e}^{z^2} - 1)$ 的四阶零点.

## 用泰勒展式:由展开式

$$
\mathrm{e} ^ {z ^ {2}} = 1 + z ^ {2} + \frac {1}{2 !} z ^ {4} + \dots + \frac {1}{n !} z ^ {2 n} + \dots , | z | <   + \infty
$$

可知

$$
z ^ {2} \left(\mathrm{e} ^ {z ^ {2}} - 1\right) = z ^ {2} \left(z ^ {2} + \frac {1}{2 !} z ^ {4} + \dots\right) = z ^ {4} \varphi (z)
$$

其中 $\varphi(z)=1+\frac{1}{2!}z^{2}+\cdots+\frac{1}{n!}z^{2n-2}+\cdots$ 在 $|z|<+\infty$ 

内解析, $\varphi(0)=1$ .

故 z = 0 为函数 $z^{2}(e^{z^{2}} - 1)$ 的 4 阶零点.

(2) 由展开式

$$
\begin{array}{l} \sin z ^ {3} = z ^ {3} - \frac {1}{3 !} z ^ {9} + \frac {1}{5 !} z ^ {1 5} - \dots + (- 1) ^ {n} \frac {z ^ {6 n + 3}}{(2 n + 1) !} \\ + \dots , | z | <   + \infty \end{array}
$$

可知

$$
\begin{array}{l} 6 \sin z ^ {3} + z ^ {3} (z ^ {6} - 6) \\ = 6 \left(z ^ {3} - \frac {1}{3 !} z ^ {9} + \frac {1}{5 !} z ^ {1 5} - \dots + (- 1) ^ {n} \frac {z ^ {6 n + 3}}{(2 n + 1) !} + \dots\right) \\ + z ^ {9} - 6 z ^ {3} = z ^ {1 5} \varphi (z) \end{array}
$$

其中

$$
\varphi (z) = 6 \left(\frac {1}{5 !} - \frac {1}{7 !} z ^ {6} + \dots + (- 1) ^ {n} \frac {z ^ {6 n - 1 2}}{(2 n + 1) !} + \dots\right)
$$

在 $|z| < +\infty$ 内解析， $\varphi(0) = \frac{6}{5!} \neq 0$ 。故 $z = 0$ 是函数 $6\sin z^3 + z^3 (z^6 - 6)$ 的15阶零点。

【例5】设 $n$ 为整数，计算积分 $\int_0^{2\pi}\mathrm{e}^{\cos \varphi}\cos (n\varphi -\sin \varphi)\mathrm{d}\varphi$ 

$$
\text {及} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\cos \varphi} \sin (n \varphi - \sin \varphi) \mathrm{d} \varphi .
$$

解题分析 把如上两个积分视为一个复积分的实部与虚部,再用留数定理求积.

解题过程 设 $I_{1} = \int_{0}^{2\pi}\mathrm{e}^{\cos \varphi}\cos (n\varphi -\sin \varphi)\mathrm{d}\varphi$ 

$$
I _ {2} = \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\cos \varphi} \sin (n \varphi - \sin \varphi) \mathrm{d} \varphi
$$

则

$$
I = I _ {1} + i I _ {2} = \int_ {0} ^ {2 \pi} \mathrm{e} ^ {e ^ {- i \varphi}} \mathrm{e} ^ {i n \varphi} \mathrm{d} \varphi .
$$

令

$\mathrm{e}^{i\varphi} = z$ ，则 $\mathrm{d}\varphi = \frac{1}{iz}\mathrm{d}z$ 

$$
I = \frac {1}{I} \oint_ {| z | = 1} z ^ {n - 1} \mathrm{e} ^ {\frac {1}{z}} \mathrm{d} z = 2 \pi \operatorname{Res} \left[ z ^ {n - 1} \mathrm{e} ^ {\frac {1}{z}}, 0 \right]
$$

由于

$$
z ^ {n - 1} \mathrm{e} ^ {\frac {1}{z}} = z ^ {n - 1} \left(1 + \frac {1}{z} + \frac {1}{2 ! z ^ {2}} + \dots + \frac {1}{n ! z ^ {n}} + \dots\right)
$$

故

$$
\operatorname{Res} \left[ z ^ {n - 1} \mathrm{e} ^ {\frac {1}{z}}, 0 \right] = c _ {- 1} = \left\{ \begin{array}{l l} \frac {1}{n !}, & n \geqslant 0 \\ 0, & n <   0 \end{array} \right.
$$

所以

$$
I = \left\{ \begin{array}{l l} \frac {2 \pi}{n !}, & n \geqslant 0 \\ 0, & n <   0 \end{array} \right.
$$

比较等式两边的实部和虚部即得题中所要证明的两个结论.

【例6】设函数 $f(z)$ 与 $g(z)$ 分别以 $z = a$ 为 $m$ 级与 $n$ 阶极点，那么下列三个函数：(1) $f(z) + g(z)$ ; (2) $f(z)g(z)$ ; (3) $\frac{f(z)}{g(z)}$ 

在 $z = a$ 处各有什么性质？

解题分析 由极点的特征, z = a 分别是 $f(z)$ 与 $g(z)$ 的 m 级与 n 阶极点 $\Leftrightarrow$ 在 a 的去心邻域内

$$
f (z) = \frac {\varphi (z)}{(z - a) ^ {m}}, \quad g (z) = \frac {\psi (z)}{(z - a) ^ {n}}
$$

其中 $\varphi(z)$ 与 $\psi(z)$ 在 $a$ 的邻域内解析， $\varphi(a) \neq 0, \psi(a) \neq 0$ ，利用此表示式考查所给的三个函数。

解题过程 (1) 不难看出

$$
f (z) + g (z) = \left\{ \begin{array}{l l} \frac {\varphi (z) + (z - a) ^ {m - n} \psi (z)}{(z - a) ^ {m}}, & m > n \\ \frac {(z - a) ^ {n - m} \varphi (z) + \psi (z)}{(z - a) ^ {n}}, & m <   n \\ \frac {\varphi (z) + \psi (z)}{(z - a) ^ {m}}, & m = n \end{array} \right.
$$

其中当 m > n 时, 分子以 z = a 代入得 $\varphi(a) \neq 0$ ; 当 m < n 时分子以 z = a 代入得 $\psi(a) \neq 0$ ; 当 m = n 时分子以 z = a 代入得 $\varphi(a) + \psi(a)$ . 又显然各个分子在 a 的邻域内解析, 所以有结论:

当 $m \neq n$ 时，点 a 是 $f(z) + g(z)$ 的 $\max\{m, n\}$ 阶极点；

当 m=n 时, 若 $\varphi(a)+\psi(a)\neq0$ , 点 a 是 $f(z)+g(z)$ 的 n 阶极点; 若 $\varphi(a)+\psi(a)=0$ , 点 a 是 $f(z)+g(z)$ 的低于 n 级的极点或可去奇点.

(2) $f(z)g(z) = \frac{\varphi(z)\psi(z)}{(z - a)^{m + n}}$ ，因 $\varphi (z)\psi (z)$ 在 $a$ 的邻域内解析且 $\varphi (a)\psi (a)\neq 0$ ，所以 $z = a$ 是 $f(z)g(z)$ 的 $m$ $+n$ 阶极点.

$\left\{\frac{1}{(z - a)^{m - n}}\frac{\varphi(z)}{\psi(z)},m > n,a\right.$ 是 $m - n$ 阶极点

(3) $\frac{f(z)}{g(z)} = \left\{ \begin{array}{ll}(z - a)^{n - m}\frac{\varphi(z)}{\psi(z)}, & m < n, a \text{ 是 } n - m \text{ 阶零点} \\ \frac{\varphi(z)}{\psi(z)}, & m = n, a \text{ 是可去奇点 (解析点)} \end{array} \right.$ 

## 历年考研真题评析

【题 1】设 L 表示以原点为中心的正向单位圆周, 求下列积分.

(1) $\int_{L}\frac{e^{z}\sin z}{(z-2)^{3}}dz;$ (2) $\int_{L}z^{-2}\operatorname{sh}z\operatorname{d}z;$ 

(3) $\int_{L}\ln\left|\frac{z-\pi}{\pi z}\right|\left|dz\right|$ . (兰州大学2005年)

解题分析 可利用解析函数的性质及留数定理等计算.

解题过程 (1) 因为 $\frac{\mathrm{e}^z\sin z}{(z - 2)^3}$ 在 $|z|\leqslant 1$ 上解析, 故

$$
\int_ {L} \frac {\mathrm{e} ^ {z} \sin z}{(z - 2) ^ {3}} \mathrm{d} z = 0
$$

(2) $z^{-2}\mathrm{sh}z$ 在 $|z|\leqslant 1$ 内有一个一级极点 $z = 0$ ，据留数

定理及 $\operatorname{Res}[f(z), z_0] = \lim_{z \to z_0} (z - z_0) f(z)$ 有

$$
\int_ {L} z ^ {- 2} \mathrm{sh} z \mathrm{d} z = 2 \pi i \lim _ {z \rightarrow 0} z \frac {\mathrm{sh} z}{z ^ {2}} = 2 \pi i \mathrm{ch} 0 = 2 \pi i
$$

$$
\begin{array}{r l} & {(3) \int_ {L} \ln \left| \frac {z - \pi}{\pi z} \right| \bullet | \mathrm{dz} |} \\ & {\quad = \int_ {L} \ln | \pi - z | \bullet | \mathrm{dz} | - \int_ {L} 1 \ln | \pi z | \bullet | \mathrm{dz} |} \\ & {\quad = \int_ {0} ^ {2 \pi} 1 \mathrm{n} [ (\cos \theta - \pi) ^ {2} + \sin^ {2} \theta ] ^ {\frac {1}{2}} \mathrm{d} \theta - 2 \pi \mathrm{ln} \pi} \\ & {\quad = \frac {1}{2} \int_ {0} ^ {2 \pi} \ln (1 - 2 \pi \cos \theta + \pi^ {2}) \mathrm{d} \theta - 2 \pi \mathrm{ln} \pi} \\ & {\quad = \frac {1}{2} \bullet 2 \pi \mathrm{ln} \pi^ {2} - 2 \pi \mathrm{ln} \pi = 0} \end{array}
$$

【题2】（1）函数 $\frac{1}{\mathrm{e}^z + i}$ 有哪些孤立奇点？各属何种类型？无穷远点是否为孤立奇点？

(2) $\frac{1}{(1+z)^{3}}\sin\frac{1}{1-z}$ 在扩充复平面上有哪些孤立奇点？各属何种类型？（浙江大学2005年）

解题分析 此题考查如何寻找奇点及奇点类型的判断.

解题过程 (1) 显然 $z_{k} = i\left(\frac{3}{2}\pi + 2k\pi\right), (k = 0, \pm 1, \pm 2, \dots)$ 是分母的零点，又 $(\mathrm{e}^{z} + i)'|_{z = z_k} = -i \neq 0$ （ $k = 0, \pm 1, \pm 2, \dots$ ）所以 $z_{k} = i\left(\frac{3}{2}\pi + 2k\pi\right)$ 是 $\frac{1}{\mathrm{e}^z + i}$ 的一级极点，又 $\lim_{k \to \infty} z_{k} = \infty$ ，故 $z = \infty$ 是极点的极限点，不是孤立奇点.

(2) 因为 $\lim_{z\to-1}(1+z)^{3}\cdot\frac{1}{(1+z)^{3}}\sin\frac{1}{1-z}=\sin\frac{1}{2}\neq0$ 故 $z_{1}=-1$ 是 $f(z)$ 的三级极点. $\lim_{z\to1}(z-1)\cdot\frac{1}{(1+z)^{3}}\sin\frac{1}{1-z}=-\frac{1}{8}\neq0$ 故 $z_{2}=1$ 是 $f(z)$ 的一级极点.
又 $\lim_{z\to\infty}\frac{1}{(1+z)^{3}}\cdot\sin\frac{1}{1-z}=0$ $\therefore z_{3}=\infty$ 是可去奇点，
所以在扩充复平面上， $f(z)$ 有一个三级极点 $z_{1}=-1$ ，
一个一级极点 $z_{2}=1$ 和一个可去奇点 $z_{3}=\infty$ .

【题 3】（1）求 $\frac{1}{\cos z-\cos\alpha}$ 在扩充复平面上各孤立奇点的留数， $\alpha$ 为一固定复数；

(2) 若 $\varphi(z)$ 在 $z = a$ 解析, $\varphi'(a) \neq 0$ , 又函数 $f(\zeta)$ 以 $\zeta_0 = \varphi(a)$ 为简单极点, 且 $\operatorname{Res}[f, \varphi(a)] = A$ , 试求 $\operatorname{Res}[f(\varphi(z)), a]$ . (浙江大学 2005 年)

解题分析 此题是关于留数计算的考查,要求对留数有深刻的认识.

解题过程 (1) 设 $f(z) = \frac{1}{\cos z - \cos \alpha}$ ，因为 $\cos z - \cos \alpha$ 仅以 $z_k = 2k\pi$ 

$\pm\alpha\quad(k=0,\pm1,\cdots)$ 为孤立零点,又因为

$$
\left. \left(\cos z - \cos \alpha\right) ^ {\prime} \right| _ {z = z _ {k}} = - \sin (2 k \pi \pm_ {\alpha}) = \mp \sin \alpha
$$

$$
(\cos z - \cos \alpha) ^ {\prime \prime} | _ {z = z _ {k}} = - \cos (2 k \pi \pm \alpha) = - \cos \alpha
$$

所以，当 $\sin\alpha\neq0$ 时， $z_{k}=2k\pi\pm\alpha(k=0,\pm1,\cdots)$ 各为 $f(z)=\frac{1}{\cos z-\cos\alpha}$ 的一级极点，此时

$$
\operatorname{Res} [ f (z), z _ {k} ] = \lim _ {z \rightarrow z _ {k}} \frac {1}{(\cos z - \cos \alpha) ^ {\prime}} = \mp \frac {1}{\sin \alpha}
$$

当 $\sin\alpha=0$ 时, 必须 $\cos\alpha\neq0$ , 因而 $z_{k}=2k\pi\pm\alpha(k=0,\pm1,\cdots)$ 各为 $f(z)=\frac{1}{\cos z-\cos\alpha}$ 的二级极点. 此时可

以算得

$$
\operatorname{Res} [ f (z), z _ {k} ] = 0
$$

在扩充复平面上,因为

$$
\lim _ {k \rightarrow \infty} z _ {k} = \lim _ {k \rightarrow \infty} (2 k \pi \pm \alpha) = \infty
$$

故 $z=\infty$ 为非孤立奇点.

(2)由 $\varphi (z)$ 在 $a$ 点解析且 $\varphi^{\prime}(a)\neq 0$ ，可知

$$
\begin{array}{r l} \varphi (z) & = \varphi (a) + \varphi^ {\prime} (a) (z - a) + \frac {\varphi^ {\prime \prime} (a)}{2 !} (z - a) ^ {2} + \dots \\ & + \frac {\varphi^ {(n)} (a)}{n !} (z - a) ^ {n} + \dots \end{array}
$$

若记 $\varphi(z)-\varphi(a)=(z-a)h(z)$ ，则

$$
\begin{array}{l} h (z) = \varphi^ {\prime} (a) + \frac {\varphi^ {\prime \prime} (a)}{2 !} (z - a) + \dots + \frac {\varphi^ {(n)} (a)}{n !} (z - a) ^ {n - 1} \\ + \dots \end{array}
$$

$h(a)=\varphi'(a)\neq0\Rightarrow$ 在 a 的邻域内， $h(z)\neq0$ .

函数 $f(\zeta)$ 以 $\zeta_0 = \varphi(a)$ 为简单极点且 $\operatorname{Res}[f(\zeta), \zeta_0] = A \Leftrightarrow f(\zeta)$ 在 $\zeta_0$ 的去心邻域内洛朗展式的负幂项只有 $\frac{c_{-1}}{\zeta - \zeta_0}$ ，而且 $c_{-1} = A \neq 0$ 故可设 $f(\zeta)$ 在 $\zeta_0$ 的去心邻域的洛朗展式为

$$
f (\zeta) = \frac {A}{\zeta - \zeta_ {0}} + c _ {0} + c _ {1} \left(\zeta - \zeta_ {0}\right) + \dots \triangleq \frac {g (\zeta)}{\zeta - \zeta_ {0}}
$$

其中 $g(\zeta)$ 在 $\zeta_0$ 的邻域内解析且 $g(\zeta_0) = A \neq 0$ （从而在 $\zeta_0$ 的邻域内 $g(\zeta) \neq 0$ ），于是

$$
f [ \varphi (z) ] = \frac {g [ \varphi (z) ]}{\varphi (z) - \varphi (a)} = \frac {g [ \varphi (z) ]}{(z - a) h (z)}
$$

以 $a$ 为一级极点，

$$
\begin{array}{r l}\operatorname{Res} \{f [ \varphi (z) ], a \}&= \lim _ {z \rightarrow a} (z - a) f [ \varphi (z) ]\\&= \lim _ {z \rightarrow a} \frac {g [ \varphi (z) ]}{h (z)} = \frac {g [ \varphi (a) ]}{h (a)} = \frac {A}{\varphi^ {\prime} (a)}\end{array}
$$

【题4】用复变函数沿闭曲线积分的方法计算

$$
I = \int_ {0} ^ {\infty} \frac {x ^ {2} + 1}{x ^ {4} + 1} \mathrm{d} x.
$$

(浙江大学 2005 年)

解题分析 先找出 $f(z)$ 的孤立奇点再计算留数.

解题过程 设 $f(z)=\frac{z^{2}+1}{z^{4}+1}$ ，则 $f(z)$ 的孤立奇点为 $z_{k}=e^{\frac{\pi+2k\pi}{4}i}$ （ $k=0,1,2,3$ ），且都是 $f(z)$ 的一级极点，其中 $z_{0}$ 与 $z_{1}$ 在上半平面.

$$
\begin{array}{r l}\operatorname{Res} [ f (z), z _ {0} ]&= \lim _ {z \rightarrow z _ {0}} \frac {z ^ {2} + 1}{(z ^ {4} + 1) ^ {\prime}} = \frac {z _ {0} ^ {2} + 1}{4 z _ {0} ^ {3}} = - \frac {\sqrt {2}}{4} i\\\operatorname{Res} [ f (z), z _ {1} ]&= \frac {z _ {1} ^ {2} + 1}{4 z _ {1} ^ {3}} = - \frac {\sqrt {2}}{4} i\end{array}
$$

所以 $I=\int_{0}^{+\infty}\frac{x^{2}+1}{x^{4}+1}dx=\frac{1}{2}\int_{-\infty}^{+\infty}\frac{x^{2}+1}{x^{4}+1}dx$ $=\frac{1}{2}\cdot2\pi i\sum_{k=0,1}\mathrm{Res}[f(z),z_{k}]$ $=\pi i\left[-\frac{\sqrt{2}}{4}i-\frac{\sqrt{2}}{4}i\right]$ $=\frac{\sqrt{2}}{2}\pi$ 

【题5】 利用留数计算下列积分：

(1) $\int_{0}^{\infty}\frac{x^{2}}{(1 + x^{2})^{2}}\mathrm{d}x;$ 

(2) $\int_{0}^{\infty}\frac{\sin x}{x}dx.$ (东北大学2006年)

解题分析 这又是一道用留数计算积分的题目,是对基本知识基本方法的考查.

解题过程 (1) $R(z) = \frac{z^2}{(1 + z^2)^2}$ 在上半平面有一个二级极点 $z = i$ ，且 $\operatorname{Res}[R(z), i] = -\frac{i}{4}$ 

易得：

$$
\begin{array}{r l} \int_ {0} ^ {\infty} \frac {x ^ {2}}{(1 + x ^ {2}) ^ {2}} \mathrm{d} x & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x ^ {2}}{(1 + x ^ {2}) ^ {2}} \mathrm{d} x \\ & = \pi i \operatorname{Res} [ R (z), \mathrm{i} ] = \frac {\pi}{4} \end{array}
$$

(2) 采用以下积分路径：

$C:C_{R}+[-R,-r]+C_{r}+[r,R](0<r<R)$ ，来绕

开奇点 Z = 0，如图 5-1 所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/326930ea08417444dafdc6f67882f4968ebd1be8519fc81012308365e4e7c7e3.jpg)



图5-1


令 $f(z) = \frac{\mathrm{e}^{iz}}{z}$ , 则 $f(z)$ 在 $C$ 内有奇点 $z = 0$ , 据留数

定理有

$$
\begin{array}{r l} \oint_ {C} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z & = \int_ {C _ {R}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + \int_ {- R} ^ {- r} \frac {\mathrm{e} ^ {i x}}{x} \mathrm{d} x + \int_ {C _ {r}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + \int_ {r} ^ {R} \frac {\mathrm{e} ^ {i x}}{x} \mathrm{d} x \\ & = \int_ {C _ {R}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + \int_ {C _ {r}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + 2 i \int_ {r} ^ {R} \frac {\sin x}{x} \mathrm{d} x \end{array}
$$

$$
= 2 \pi i \operatorname{Res} \left(\frac {\mathrm{e} ^ {i z}}{z}, 0\right) = 2 \pi i\tag{①}
$$

课本中已证明 $\lim_{R\to +\infty}\int_{C_R}\frac{\mathrm{e}^{iz}}{z}\mathrm{d}z = 0$ 

② 

又 $\frac{e^{iz}}{z}=\frac{1}{z}+i-\frac{z}{2!}-\frac{iz^{2}}{3!}+\cdots=\frac{1}{z}+\varphi(z)$ 

其中 $\varphi(z)$ 在 $z = 0$ 解析，且 $\varphi(0) = i$ ，故当 $|z|$ 充分小时，可使

$$
\mid \varphi (z) \mid \leqslant 2
$$

所以 $|\int_{C_r}\varphi (z)\mathrm{d}z|\leqslant \int_{C_r}|\varphi (z)|\mathrm{d}s\leqslant 2\pi r$ 

$$
\lim _ {r \rightarrow 0} \int_ {C _ {r}} \varphi (z) d z = 0\tag{③}
$$

而

$$
\int_ {C _ {r}} \frac {1}{z} \mathrm{d} z = \pi i\tag{④}
$$

将式 ① 两端令 $r \to 0, R \to +\infty$ 取极限，并将式 ②、

③、④ 代入, 得 $\pi i + 2i\int_{0}^{+\infty}\frac{\sin x}{x}dx = 2\pi i$ 

所以

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x} \mathrm{d} x = \frac {\pi}{2}
$$

## 课后习题全解

○ 1. 下列函数有些什么奇点? 如果是极点, 指出它的级:

1) $\frac{1}{z(z^2 + 1)^2}$ ; 2) $\frac{\sin z}{z^3}$ ; 3) $\frac{1}{z^3 - z^2 - z + 1}$ ; 4) $\frac{\ln (z + 1)}{z}$ ; 5) $\frac{z}{(1 + z^2)(e^{\pi z} + 1)}$ ; 6) $\frac{1}{e^{z - 1}}$ ; 

7) $\frac{1}{z^2(e^z - 1)}$ ; 8) $\frac{z^{2n}}{1 + z^n}$ ( $n$ 为正整数); 9) $\frac{1}{\sin z^2}$ .

解 1) 令 $f(z) = \frac{1}{z(z^2 + 1)^2}$ ，则 $\frac{1}{f(z)} = z(z - i)^2 (z + i)^2$ 以 $z =$ 

0 为一级零点, $z=\pm i$ 为二级零点. 所以 $f(z)$ 有奇点: 0, $\pm i$ , 并且由零点与极点的关系可知: z=0 为 $f(z)$ 的一级极点, $z=\pm i$ 为 $f(z)$ 的二级极点.

2) z = 0 为 $\frac{\sin z}{z^{3}}$ 的奇点，又在 z = 0 的去心邻域 $0 < |z| < +\infty$ 内 $\frac{\sin z}{z^{3}} = \frac{1}{z^{3}} \left( z - \frac{1}{3!} z^{3} + \frac{1}{5!} z^{5} - \cdots \right) = \frac{1}{z^{2}} - \frac{1}{3!} + \frac{1}{5!} z^{2} - \cdots$ ，所以 z = 0 为 $\frac{\sin z}{z^{3}}$ 的二级极点.

$$
\begin{array}{r l} 3) \frac {1}{z ^ {3} - z ^ {2} - z + 1} & = \frac {1}{z ^ {2} (z - 1) - (z - 1)} \\ & = \frac {1}{(z + 1) (z - 1) ^ {2}} \end{array}
$$

有奇点: -1, 1. z = -1 为一级极点, z = 1 为二级极点.

4) 由 $\ln (z + 1) = \ln |z + 1| + i\arg (z + 1)$ 结合第一章习题中32题的结论可知 $\ln (z + 1)$ 在负实轴上区间 $(- \infty, -1]$ 中每一点不连续，因而也不解析. 除此之外是解析函数. 显然 $(- \infty, -1]$ 上的点都是 $\ln (z + 1)$ 的非孤立奇点，也是 $\frac{\ln(z + 1)}{z}$ 的非孤立奇点. 又 $z = 0$ 为 $\frac{\ln(z + 1)}{z}$ 的奇点，且在其去心邻域 $0 < |z| < 1$ 内

$$
\begin{array}{r l} \frac {\ln (z + 1)}{z} & = \frac {1}{z} \left(z - \frac {1}{2} z ^ {2} + \frac {1}{3} z ^ {3} - \dots\right) \\ & = 1 - \frac {1}{2} z + \frac {1}{3} z ^ {2} - \dots \end{array}
$$

所以 z = 0 为 $\frac{\ln(z + 1)}{z}$ 的可去奇点.

5）分母的零点：±i及方程 $e^{\pi z}+1=0$ 的根 $z_{k}=(2k+1)i$ （ $k=0,\pm1,\pm2,\cdots$ ），均为函数的奇点。注意 $e^{\pi z}+1=0\Leftrightarrow e^{\pi z}=-1\Leftrightarrow\pi z=\ln(-1)=\ln|-1|+i(\pi+2k\pi)=(2k+1)\pi i$ ，即 $z=(2k+1)i$ ，又 $(e^{\pi z}+1)'\bigg|_{z=z_k}=\pi e^{\pi z_k}\neq0,z_k$ 为 $e^{\pi z}+1$ 的一级零点，且当k=0,-1时， $z_{0}=i,z_{-1}=-i$ 。这样±i为函数 $(1+z^{2})(e^{\pi z}+1)$ 的二级零点。故±i 为 $\frac{z}{(1+z^{2})(e^{\pi z}+1)}$ 的二级极点, $z_{k}=(2k+1)i$ (k=1, ±2, ±3, …) 为此函数的一级极点.

6) z = 1 为 $e^{\frac{1}{z-1}}$ 的奇点，又在 z = 1 的去心邻域 0 < |z - 1| < +∞ 内 $e^{\frac{1}{z-1}} = 1 + \frac{1}{z - 1} + \frac{1}{2!} \frac{1}{(z - 1)^2} + \cdots$ 含有无穷多个 z - 1 的负幂项，因此 z = 1 为本性奇点.

7) 分母的零点: 0 及方程 $e^{z}-1=0$ 的根 $z_{k}=2\pi ik (k=0, \pm1, \pm2, \cdots)$ ，均为函数的奇点. 又 $(\mathrm{e}^{z}-1)^{\prime}\bigg|_{z=z_{k}}=\mathrm{e}^{z_{k}}\neq0, z_{k}=2k\pi i$ 为 $e^{z}-1$ 的一级零点，且当 k=0 时 $z_{0}=0$ . 这样 z=0 为函数 $z^{2}(e^{z}-1)$ 的三级零点. 故 z=0 为 $\frac{1}{z^{2}(e^{z}-1)}$ 的三级极点， $z_{k}=2k\pi i (k=\pm1, \pm2, \cdots)$ 为此函数的一级极点.

8) 由分母为零得 $z^n + 1 = 0 \Leftrightarrow z = \sqrt[n]{-1} = \mathrm{e}^{\frac{\pi + 2k\pi i}{n}} (k = 0, 1, 2, \dots, n - 1)$ , 且 $(z^n + 1)' \bigg|_{z = \mathrm{e}^{\frac{\pi + 2k\pi i}{n}} \neq 0}$ 即 $z = \mathrm{e}^{\frac{(2k + 1)\pi i}{n}}$ 为 $z^n + 1$ 的一级零点. 因而 $z = \mathrm{e}^{\frac{(2k + 1)\pi i}{n}} (k = 0, 1, 2, \dots, n - 1)$ 为函数 $\frac{z^{2n}}{1 + z^n}$ 的一级极点.

9) 由 $\sin z^2 = z^2 - \frac{1}{3!} z^6 + \frac{1}{5!} z^{10} - \dots = z^2\left(1 - \frac{1}{3!} z^4 + \dots\right)$ 知 $z = 0$ 是 $\sin z^2$ 的二级零点，从而 $z = 0$ 为 $\frac{1}{\sin z^2}$ 的二级极点. 又 $\sin z^2 = 0 \Leftrightarrow z^2 = k\pi$ （ $k = 0, \pm 1, \pm 2, \dots$ ）当 $k = 1, 2, 3, \dots$ 时， $z^2 = k\pi$ 给出 $z = \pm \sqrt{k\pi}$ . 当 $k = -1, -2, -3, \dots$ 时， $z^2 = k\pi$ 给出 $z = \pm \sqrt{|k|\pi}i$ . 而 $(\sin z^2)' = 2z\cos z^2$ 在 $\pm \sqrt{k\pi}, \pm \sqrt{k\pi}i (k = 1, 2, \dots)$ 点处不为零，所以 $\pm \sqrt{k\pi}, \pm \sqrt{k\pi}i$ 均为 $\sin z^2$ 的一级零点.

综上所述,函数 $\frac{1}{\sin z^{2}}$ 有奇点:0,± $\sqrt{k\pi}$ ,± $\sqrt{k\pi}i(k=1,2,3,\cdots)$ ,其中0为二级极点,± $\sqrt{k\pi}$ ,± $\sqrt{k\pi}i$ 均为一级极点.

○ 2. 求证: 如果 $z_{0}$ 是解析函数 $f(z)$ 的 $m(m > 1)$ 级零点. 那么 $z_{0}$ 是 $f'(z)$ 的 m - 1 级零点.

证明 $z_0$ 是 $f(z)$ 的 $m$ 级零点 $\Leftrightarrow f(z) = (z - z_0)^m\varphi (z),\varphi (z)$ 在 $z_0$ 解析且 $\varphi (z_0)\neq 0.$ 而 $f^{\prime}(z) = m(z - z_0)^{m - 1}\varphi (z) + (z-$ $z_0)^m\varphi '(z) = (z - z_0)^{m - 1}[m\varphi (z) + (z - z_0)\varphi '(z)]\stackrel {\mathrm{def}}{=}(z-$ $z_0)^{m - 1}g(z),g(z) = m\varphi (z) + (z - z_0)\varphi '(z)$ 在 $z_0$ 解析， $g(z_0) = m\varphi (z_0)\neq 0.$ 所以又由 $f^{\prime}(z) = (z - z_0)^{m - 1}g(z),$ $g(z)$ 在 $z_0$ 解析且 $g(z_0)\neq 0$ 可得 $z_0$ 是 $f^{\prime}(z)$ 的 $m - 1$ 级零点.

○ 3. 验证: $z = \frac{\pi i}{2}$ 是 chz 的一级零点.

证明 由 $\operatorname{ch} z = \frac{1}{2} (\mathrm{e}^z + \mathrm{e}^{-z})$ 得

$$
\operatorname{ch} \frac {\pi i}{2} = \frac {1}{2} \left(\mathrm{e} ^ {\pi i / 2} + \mathrm{e} ^ {- \pi i / 2}\right) = \frac {1}{2} (i - i) = 0
$$

$$
\begin{array}{r l} \left(\operatorname{ch} z\right) ^ {\prime} \Big | _ {z = \frac {\pi i}{2}} & = \operatorname{sh} \frac {\pi i}{2} = \frac {1}{2} \left(\mathrm{e} ^ {\pi i / 2} - \mathrm{e} ^ {- \pi i / 2}\right) = \frac {1}{2} (i + i) \\ & = i \neq 0 \end{array}
$$

所以 $z = \frac{\pi i}{2}$ 是 chz 的一级零点.

① 4. z = 0 是函数 $(\sin z + \operatorname{sh} z - 2z)^{-2}$ 的几级极点？

分析 确定一个点是函数的几级极点,先确定逆函数的零点即可求出.

解 $z = 0$ 是 $(\sin z + \mathrm{sh}z - 2z)^{-2}$ 的10级极点.因为

$$
\begin{array}{c} \sin z + \operatorname{sh} z - 2 z = \left(z - \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} - \dots\right) + \\ \left(z + \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} + \dots \right. \end{array}
$$

$$
\begin{array}{l} + \frac {1}{(2 n + 1) !} z ^ {2 n + 1} + \dots) - 2 z \\ = z ^ {5} \left(\frac {2}{5 !} + \frac {2}{9 !} z ^ {4} + \dots\right) \end{array}
$$

以 z=0 为 5 级零点, 所以 z=0 是 $(\sin z+\operatorname{sh}z-2z)^{2}$ 的 10 级零点, 结合零点与极点的关系, z=0 是函数 $(\sin z+\operatorname{sh}z-2z)^{-2}$ 的 10 级极点.

○5. 如果 $f(z)$ 和 $g(z)$ 是以 $z_0$ 为零点的两个不恒等于零的解析函数, 那么

$\lim_{z\to z_{0}}\frac{f(z)}{g(z)}=\lim_{z\to z_{0}}\frac{f'(z)}{g'(z)}$ （或两端均为 $\infty$ ）.

证明 设 $z_{0}$ 分别为 $f(z)$ 与 $g(z)$ 的 m 级零点与 n 级零点，则在 $z_{0}$ 的邻域内，

$$
f (z) = \left(z - z _ {0}\right) ^ {m} \varphi_ {1} (z), \quad g (z) = \left(z - z _ {0}\right) ^ {n} \varphi_ {2} (z)
$$

其中 $\varphi_{1}(z)$ 与 $\varphi_{2}(z)$ 在 $z_{0}$ 解析, $\varphi_{1}(z_{0}) \neq 0$ , $\varphi_{2}(z_{0}) \neq 0$ .
于是

$$
\frac {f (z)}{g (z)} = \left(z - z _ {0}\right) ^ {m - n} \frac {\varphi_ {1} (z)}{\varphi_ {2} (z)}\tag{①}
$$

$$
\frac {f ^ {\prime} (z)}{g ^ {\prime} (z)} = \left(z - z _ {0}\right) ^ {m - n} \frac {m \varphi_ {1} (z) + \left(z - z _ {0}\right) \varphi_ {1} ^ {\prime} (z)}{n \varphi_ {2} (z) + \left(z - z _ {0}\right) \varphi_ {2} ^ {\prime} (z)}\tag{②}
$$

由式 ① 和式 ② 可知

当 m > n 时， $\lim_{z \to z_{0}} \frac{f(z)}{g(z)} = 0 = \lim_{z \to z_{0}} \frac{f'(z)}{g'(z)}$ ;

当 m = n 时， $\lim_{z \to z_0} \frac{f(z)}{g(z)} = \frac{\varphi_1(z_0)}{\varphi_2(z_0)} = \lim_{z \to z_0} \frac{f'(z)}{g'(z)}$ ;

当 m < n 时， $\lim_{z \to z_{0}} \frac{f(z)}{g(z)} = \infty = \lim_{z \to z_{0}} \frac{f'(z)}{g'(z)}$ ，结论得证.

设函数 $\varphi(z)$ 与 $\psi(z)$ 分别以 $z = a$ 为 $m$ 级与 $n$ 级极点（或零点），那么下列三个函数： $1) \varphi(z) \psi(z)$ ; $2) \frac{\varphi(z)}{\psi(z)}$ ; $3) \varphi(z) + \psi(z)$ 

在 $z = a$ 处各有什么性质？

分析 函数的乘积、商、和等的零点与极点的性质, 主要是要明确概念及极点的基本性质.

解 函数 $\varphi(z)$ 与 $\psi(z)$ 分别以 $z = a$ 为 $m$ 级与 $n$ 级极点相当于在 $a$ 的去心邻域内：

$$
\varphi (z) = \frac {\varphi_ {1} (z)}{(z - a) ^ {m}}, \psi (z) = \frac {\psi_ {1} (z)}{(z - a) ^ {n}}\tag{①}
$$

其中 $\varphi_{1}(z)$ 与 $\psi_{1}(z)$ 在 $a$ 点解析且 $\varphi_{1}(a) \neq 0, \psi_{1}(a) \neq 0$ 1）由式 ① 可知

$$
\varphi (z) \psi (z) = \frac {\varphi_ {1} (z) \psi_ {1} (z)}{(z - a) ^ {m + n}}
$$

其中 $\varphi_{1}(z)\psi_{1}(z)$ 在 a 点解析, $\varphi_{1}(a)\psi_{1}(a) \neq 0$ , 故 a 为 $\varphi(z)\psi(z)$ 的 $m + n$ 级极点.

2) 由式 ① 可知

$$
\frac {\varphi (z)}{\psi (z)} = \frac {\frac {\varphi_ {1} (z)}{\psi_ {1} (z)}}{(z - a) ^ {m - n}}
$$

其中 $\frac{\varphi_{1}(z)}{\psi_{1}(z)}$ 在a点解析(这要用到第一章习题29的结论,得出在a的邻域内 $\psi_{1}(z)\neq0$ ), $\frac{\varphi_{1}(a)}{\psi_{1}(a)}\neq0$ .于是当m>n时,a为 $\frac{\varphi(z)}{\psi(z)}$ 的m-n级极点;当m=n时,a为 $\frac{\varphi(z)}{\psi(z)}$ 的可去奇点(解析点);当m<n时,a为 $\frac{\varphi(z)}{\psi(z)}$ 的n-m级零点.

3) 由式 ① 可知

$$
\varphi (z) + \psi (z) = \left\{ \begin{array}{l l} \frac {\varphi_ {1} (z) + (z - a) ^ {m - n} \psi_ {1} (z)}{(z - a) ^ {m}}, & \text {当} m > n \text {时} \\ \frac {\varphi_ {1} (z) + \psi_ {1} (z)}{(z - a) ^ {m}}, & \text {当} m = n \text {时} \\ \frac {(z - a) ^ {n - m} \varphi_ {1} (z) + \psi_ {1} (z)}{(z - a) ^ {n}}, & \text {当} m <   n \text {时} \end{array} \right.
$$

当 $m > n$ 时， $\varphi(z) + \psi(z)$ 表达式的分子在 $a$ 点解析且当 $z = a$ 时，分子 $= \varphi_1(a) \neq 0$ ，从而 $a$ 为 $\varphi(z) + \psi(z)$ 的 $m$ 级极点。当 $m = n$ 时， $\varphi(z) + \psi(z)$ 表达式的分子 $\varphi_1(z) + \psi_1(z)$ 在 $a$ 点解析，当且 $z = a$ 时，分子 $= \varphi_1(a) + \psi_1(a)$ 。若 $\varphi_1(a) + \psi_1(a) \neq 0$ ，则 $a$ 为 $\varphi(z) + \psi(z)$ 的 $m$ 级极点；若 $\varphi_1(a) + \psi_1(a) = 0$ ，则 $a$ 为 $\varphi(z) + \psi(z)$ 的低于 $m$ 级的极点或可去奇点[此时，要根据 $a$ 为 $\varphi_1(z) + \psi_1(z)$ 的多少级零点来判断。设 $a$ 为 $\varphi_1(z) + \psi_1(z)$ 的 $l$ 级零点，等价地 $\varphi_1(z) + \psi_1(z) = (z - a)^l h(z), h(z)$ 在 $a$ 解析且 $h(a) \neq 0$ ，则 $\varphi(z) + \psi(z) = \frac{\varphi_1(z) + \psi_1(z)}{(z - a)^m} = \frac{h(z)}{(z - a)^{m - l}}$ 。当 $l < m$ 时 $a$ 为 $\varphi(z) + \psi(z)$ 的 $m - l$ 级极点；当 $l > m$ 时 $a$ 为 $\varphi(z) + \psi(z)$ 的 $l - m$ 级零点（解析点）；当 $l = m$ 时 $a$ 为 $\varphi(z) + \psi(z)$ 的可去奇点（解析点），所以当 $\varphi_1(a) + \psi_1(a) = 0$ 时 $a$ 为 $\varphi(z) + \psi(z) = \frac{\varphi_1(z) + \psi_1(z)}{(z - a)^m}$ 的低于 $m$ 级的极点或可去奇点（解析点）]。当 $m < n$ 时， $\varphi(z) + \psi(z)$ 表达式的分子在 $a$ 点解析，且当 $z = a$ 时，分子 $= \psi_1(a) \neq 0$ 。从而 $a$ 为 $\varphi(z) + \psi(z)$ 的 $n$ 级极点。在 $a$ 分别为 $\varphi(z)$ 与 $\psi(z)$ 的 $m$ 级与 $n$ 级零点的情形，只要在 $a$ 的邻域内用

$$
\varphi (z) = (z - a) ^ {m} \varphi_ {1} (z), \quad \psi (z) = (z - a) ^ {n} \psi_ {1} (z)
$$

代替式 ①, 类似讨论即可.

7. 函数 $f(z) = \frac{1}{z(z - 1)^2}$ 在 $z = 1$ 处有一个二级极点；这个函数又有下列罗朗展开式：

$$
\frac {1}{z (z - 1) ^ {2}} = \dots + \frac {1}{(z - 1) ^ {5}} - \frac {1}{(z - 1) ^ {4}} + \frac {1}{(z - 1) ^ {3}},
$$

$$
\mid z - 1 \mid > 1
$$

所以“z=1 又是 $f(z)$ 的本性奇点”; 又其中不含 $(z-1)^{-1}$ 幂,
因此 $\operatorname{Res}[f(z),1]=0$ , 这些说法对吗?

分析 极点的级数,罗朗展开式,本性奇点等的概念与性质,考查知识是否牢固.

解 这些说法不对. 利用罗朗展开式判定奇点 z = 1 的类型及确定 $\operatorname{Res}[f(z), 1]$ 时, 只能用函数 $f(z)$ 在 z = 1 的去心邻域内的罗朗展开式. 对 $f(z) = \frac{1}{z(z - 1)^2}$ 而言, 应考虑在 $0 < |z - 1| < 1$ 内的罗朗展开式: $\frac{1}{z(z - 1)^2} = \frac{1}{(z - 1) + 1} - \frac{1}{z - 1} + \frac{1}{(z - 1)^2} = \frac{1}{(z - 1)^2} - \frac{1}{z - 1} + 1 - (z - 1) + (z - 1)^2 - \cdots, \quad 0 < |z - 1| < 1$ 这样才有正确的结论: z = 1 为 $\frac{1}{z(z - 1)^2}$ 的二级极点, $\operatorname{Res}\left[\frac{1}{z(z - 1)^2}, 1\right] = -1$ . 此题中依据 $|z - 1| > 1$ 内的罗朗展开式得到的结论是不正确的.

○ 8. 求下列函数 $f(z)$ 在有限奇点处的留数：
1) $\frac{z+1}{z^2-2z}$ ; 2) $\frac{1-\mathrm{e}^{2z}}{z^4}$ ; 3) $\frac{1+z^4}{(z^2+1)^3}$ ;
4) $\frac{z}{\cos z}$ ; 5) $\cos\frac{1}{1-z}$ ; 6) $z^2\sin\frac{1}{z}$ ;
7) $\frac{1}{z\sin z}$ ; 8) $\frac{\operatorname{sh}z}{\operatorname{ch}z}$ .

解 1) 函数 $f(z) = \frac{z + 1}{z^2 - 2z} = \frac{z + 1}{z(z - 2)}$ 有一级极点: 0, 2, 其留数分别为
Res[f(z),0] = lim_{z→0} zf(z) = lim_{z→0} (z+1)/z-2 = -1/2
Res[f(z),2] = lim_{z→2}(z-2)f(z) = lim_{z→2}\frac{z+1}{z} = \frac{3}{2}

2）在 $z = 0$ 的去心邻域 $0 < |z| < +\infty$ 内，由展开式

$$
\begin{array}{r l} \frac {1 - \mathrm{e} ^ {2 z}}{z ^ {4}} & = \frac {1}{z ^ {4}} \left\{1 - \left[ 1 + 2 z + \frac {1}{2 !} (2 z) ^ {2} + \frac {1}{3 !} (2 z) ^ {3} + \dots \right] \right\} \\ & = - \frac {2}{z ^ {3}} - \frac {2}{z ^ {2}} - \frac {4}{3} \frac {1}{z} - \frac {2}{3} - \dots \end{array}
$$

易知 z = 0 为 $\frac{1 - e^{2z}}{z^{4}}$ 的三级极点且 $\operatorname{Res}[f(z), 0] = -\frac{4}{3}$ .

3) 函数 $f(z)=\frac{1+z^{4}}{(z^{2}+1)^{3}}=\frac{1+z^{4}}{(z-i)^{3}(z+i)^{3}}$ 有三级极点：

±i,其留数分别为

$$
\begin{array}{r l}\operatorname{Res} [ f (z), i ]&= \frac {1}{2 !} \lim _ {z \rightarrow i} [ (z - i) ^ {3} f (z) ] ^ {\prime \prime}\\&= \frac {1}{2 !} \lim _ {z \rightarrow i} \left[ \frac {1 + z ^ {4}}{(z + i) ^ {3}} \right] ^ {\prime \prime}\\&= \frac {1}{2} \lim _ {z \rightarrow i} \frac {- 1 2 z ^ {2} + 1 2}{(z + i) ^ {5}} = - \frac {3}{8} i\end{array}
$$

$$
\begin{array}{r l}\operatorname{Res} [ f (z), - i ]&= \frac {1}{2 !} \lim _ {z \rightarrow - i} [ (z + i) ^ {3} f (z) ] ^ {\prime \prime}\\&= \frac {1}{2 !} \lim _ {z \rightarrow - i} \left[ \frac {1 + z ^ {4}}{(z - i) ^ {3}} \right] ^ {\prime \prime}\\&= \frac {1}{2} \lim _ {z \rightarrow - i} \frac {- 1 2 z ^ {2} + 1 2}{(z - i) ^ {5}} = \frac {3}{8} i\end{array}
$$

4) 函数 $f(z) = \frac{z}{\cos z}$ 有一级极点 $z_{k} = k\pi + \frac{\pi}{2} (k = 0, \pm 1,$ 

$\pm2,\cdots)$ (分母的一级零点),其留数分别为

$$
\begin{array}{r l} \operatorname{Res} \left[ \frac {z}{\cos z}, k \pi + \frac {\pi}{2} \right] & = \left. \frac {z}{(\cos z) ^ {\prime}} \right| _ {z = k \pi + \frac {\pi}{2}} \\ & = \frac {k \pi + \frac {\pi}{2}}{- \sin \left(k \pi + \frac {\pi}{2}\right)} \\ & = (- 1) ^ {k + 1} \left(k \pi + \frac {\pi}{2}\right) \\ & (k = 0, \pm 1, \pm 2, \dots) \end{array}
$$

5）在 $z = 1$ 的去心邻域 $0 < |z - 1| < +\infty$ 内，由展开式

$$
\begin{array}{r l} \cos \frac {1}{1 - z} & = \cos \frac {1}{z - 1} \\ & = 1 - \frac {1}{2 !} \frac {1}{(z - 1) ^ {2}} + \frac {1}{4 !} \frac {1}{(z - 1) ^ {4}} - \dots \end{array}
$$

可知 $z = 1$ 为 $\cos \frac{1}{1 - z}$ 的本性奇点且

$$
\operatorname{Res} \left[ \cos \frac {1}{1 - z}, 1 \right] = 0.
$$

6）在 $z = 0$ 的去心邻域 $0 < |z| < +\infty$ 内，由展开式

$$
\begin{array}{c} z ^ {2} \sin \frac {1}{z} = z ^ {2} \left(\frac {1}{z} - \frac {1}{3 !} \frac {1}{z ^ {3}} + \frac {1}{5 !} \frac {1}{z ^ {5}} - \dots\right) \\ = z - \frac {1}{3 !} \frac {1}{z} + \frac {1}{5 !} \frac {1}{z ^ {3}} - \dots \end{array}
$$

可知 $z = 0$ 为 $z^2\sin \frac{1}{z}$ 的本性奇点且

$$
\operatorname{Res} \left[ z ^ {2} \sin \frac {1}{z}, 0 \right] = - \frac {1}{3 !} = - \frac {1}{6}.
$$

7) 函数 $z \sin z$ 以 z = 0 为二级零点，以 $z_{k} = k\pi$ 为一级零点，所以函数 $\frac{1}{z \sin z}$ 有二级极点 z = 0 及一级极点 $z_{k} = k\pi (k = \pm 1, \pm 2, \cdots)$ ，其留数分别为

$$
\begin{array}{r l} \operatorname{Res} \left[ \frac {1}{z \sin z}, k \pi \right] & = \left. \frac {\frac {1}{z}}{(\sin z) ^ {\prime}} \right| _ {z = k \pi} \\ & = \frac {1}{k \pi \cos k \pi} = \frac {(- 1) ^ {k}}{k \pi} \\ & (k = \pm 1, \pm 2, \dots) \end{array}
$$

$$
\begin{array}{r l}\operatorname{Res} \left[ \frac {1}{z \sin z}, 0 \right]&= \lim _ {z \rightarrow 0} \left(z ^ {2} \cdot \frac {1}{z \sin z}\right) ^ {\prime}\\&= \lim _ {z \rightarrow 0} \frac {\sin z - z \cos z}{z ^ {2}} \cdot \left(\frac {z}{\sin z}\right) ^ {2}\\&= \lim _ {z \rightarrow 0} \frac {\sin z - z \cos z}{z ^ {2}} \left(\frac {0}{0}\right)\end{array}
$$

$$
= \lim _ {z \rightarrow 0} \frac {z \sin z}{2 z} = 0
$$

8) 函数 $\frac{shz}{chz}$ 以 $z_{k} = \left(k + \frac{1}{2}\right)\pi i$ 为一级极点（因为 chz 以 $z_{k}$ 为一级零点，且 $shz_{k} \neq 0$ ）( $k = 0, \pm 1, \pm 2, \cdots$ )，其留数分别为 $\mathrm{Res}\left[\frac{\mathrm{sh}z}{\mathrm{ch}z}, \left(k + \frac{1}{2}\right)\pi i\right] = \frac{\mathrm{sh}z}{(\mathrm{ch}z)^{\prime}}\bigg|_{x = (k + \frac{1}{2})\pi i} = 1$ $(k = 0, \pm 1, \pm 2, \cdots)$ 

9. 计算下列积分（利用留数，圆周均取正向）：
1) $\oint_{|z|= \frac{3}{2}} \frac{\sin z}{z} dz;$ 2) $\oint_{|z|=2} \frac{e^{2z}}{(z-1)^{2}} dz;$ 

3) $\oint_{|z|= \frac{3}{2}} \frac{1 - \cos z}{z^{m}} dz$ (其中 m 为整数);
4) $\int_{|z-2i|=1}thzdz;$ 5) $\oint_{|z|=3}tg\pi zdz;$ 

6) $\oint_{|z| = 1} \frac{1}{(z - a)^n (z - b)^n} \mathrm{d}z$ (其中 $n$ 为正整数，且 $|a| \neq 1$ , $|b| \neq 1, |a| < |b|$ ). [提示: 试就 $|a|$ , $|b|$ 与 1 的大小关系分别进行讨论].

## 分析 利用留数求积分,留数定理的内容只要掌握,求解较简单.

解 1) 由留数定理 $\oint_{|z| = \frac{3}{2}} \frac{\sin z}{z} dz = 2\pi i \operatorname{Res}\left[\frac{\sin z}{z}, 0\right]$ . 而 $z = 0$ 为 $\frac{\sin z}{z}$ 的可去奇点, $\operatorname{Res}\left[\frac{\sin z}{z}, 0\right] = 0$ , 所以积分值为零.

2）由留数定理

$$
\begin{array}{l}\oint_ {| z | = 2} \frac {\mathrm{e} ^ {2 z}}{(z - 1) ^ {2}} \mathrm{d} z = 2 \pi i \operatorname{Res} \left[ \frac {\mathrm{e} ^ {2 z}}{(z - 1) ^ {2}}, 1 \right]\\= 2 \pi i \cdot \frac {1}{(2 - 1) !} \cdot \lim _ {z \rightarrow 1} \left[ (z - 1) ^ {2} \cdot \frac {\mathrm{e} ^ {2 z}}{(z - 1) ^ {2}} \right] ^ {\prime}\end{array}
$$

$$
= 2 \pi i \lim _ {z \rightarrow 1} 2 e ^ {2 z} = 4 \pi i e ^ {2}
$$

3) 由

$$
\begin{array}{l} \frac {1 - \cos z}{z ^ {m}} \\ = \frac {1}{z ^ {m}} \left[ 1 - \left(1 - \frac {1}{2 !} z ^ {2} + \frac {1}{4 !} z ^ {4} - \dots + \frac {(- 1) ^ {n}}{(2 n) !} z ^ {2 n} + \dots\right) \right] \\ = \frac {1}{z ^ {m}} \left(\frac {1}{2 !} z ^ {2} - \frac {1}{4 !} z ^ {4} + \dots + \frac {(- 1) ^ {n + 1}}{(2 n) !} z ^ {2 n} + \dots\right) \end{array}
$$

$$
0 <   | z | <   + \infty
$$

易知，当 $m$ 为偶数时，上式中不含 $z^{-1}$ 项，即 $c_{-1} = 0$ ；当 $m$ 为奇数，即 $m = 2n + 1$ 时，上式中 $c_{-1} = \frac{(-1)^{n + 1}}{(2n)!}$ ，而当 $m \leqslant 2$ 时，上式无负幂项， $c_{-1} = 0$ 。故 $\operatorname{Res}\left[\frac{1 - \cos z}{z^m}, 0\right]$ $= \begin{cases} \frac{(-1)^{n + 1}}{(2n)!}, & \text{当 } m = 2n + 1, n = 1, 2, 3, \cdots \text{时} \\ 0, & \text{当 } m \text{ 为其它整数或 } 0 \text{ 时} \end{cases}$ 

## 再由留数定理得

$\oint_{|z| = \frac{3}{2}} \frac{1 - \cos z}{z^m} \mathrm{d}z = 2\pi i \operatorname{Res}\left[\frac{1 - \cos z}{z^m}, 0\right]$ $= \begin{cases} \frac{2\pi i(-1)^{n+1}}{(2n)!}, & \text{当 } m = 2n + 1, n = 1, 2, 3, \cdots \text{时} \\ 0, & \text{当 } m \text{为其它整数或 } 0 \text{时} \end{cases}$ 

4) 由第8题8)小题可知函数 $\mathrm{th}z = \frac{\mathrm{sh}z}{\mathrm{ch}z}$ 有一级极点 $z_{k} = (k + \frac{1}{2})\pi i (k = 0, \pm 1, \pm 2, \dots)$ 且 $\operatorname{Res}[\mathrm{th}z, z_{k}] = \operatorname{Res}[\frac{\mathrm{sh}z}{\mathrm{ch}z}, z_{k}] = 1$ . 而 $z_{0} = \frac{\pi i}{2}$ 在 $|z - 2i| = 1$ 内，所以由留数定理 $\oint_{|z - 2i| = 1} \mathrm{th}z \mathrm{d}z = 2\pi i \operatorname{Res}[\mathrm{th}thz, z_{0}] = 2\pi i \cdot 1 = 2\pi i$ 

5) 函数 $\mathrm{tg}\pi z = \frac{\sin\pi z}{\cos\pi z}$ 有一级极点 $z_{k} = k + \frac{1}{2} (k = 0, \pm 1, \pm 2, \dots)[\cos\pi z_{k} = 0$ 且 $(\cos\pi z)'|_{z=z_{k}} \neq 0$ 即 $z_{k}$ 为 $\cos\pi z$ 的一级零点且 $\sin\pi z_{k} \neq 0]$ 且 $\operatorname{Res}[\mathrm{tg}\pi z, z_{k}] = \left.\frac{\sin\pi z}{(\cos\pi z)'|_{z=z_{k}}} - \frac{1}{\pi}\right.$ . 而 $k = 0, \pm 1, \pm 2, -3$ 时， $z_{0} = \frac{1}{2}, z_{1} = \frac{3}{2}, z_{-1} = -\frac{1}{2}, z_{2} = \frac{5}{2}, z_{-2} = -\frac{3}{2}, z_{-3} = -\frac{5}{2}$ ，这6个极点在 $|z| = 3$ 内，所

以由留数定理

$$
\begin{array}{r l} \oint_ {| z | = 3} \mathrm{tg} \pi z \mathrm{d} z & = 2 \pi i \left\{\sum_ {k = - 2} ^ {2} \operatorname{Res} [ \mathrm{tg} \pi z, z _ {k} ] + \operatorname{Res} [ \mathrm{tg} \pi z, z _ {- 3} ] \right\} = 2 \pi i \cdot 6 \cdot \frac {- 1}{\pi} = - 1 2 i \end{array}
$$

6）函数 $f(z)=\frac{1}{(z-a)^{n}(z-b)^{n}}$ 有两个 n 级极点 a 与 b，其

留数分别为

$$
\begin{array}{l}\operatorname{Res} [ f (z), a ] = \frac {1}{(n - 1) !} \lim _ {z \rightarrow a} [ (z - a) ^ {n} f (z) ] ^ {(n - 1)}\\= \frac {1}{(n - 1) !} \lim _ {z \rightarrow a} \left[ \frac {1}{(z - b) ^ {n}} \right] ^ {(n - 1)}\\= \frac {1}{(n - 1) !} \lim _ {z \rightarrow a} \frac {(- 1) ^ {n - 1} n (n + 1) \cdots (2 n - 2)}{(z - b) ^ {2 n - 1}}\\= \frac {(- 1) ^ {n - 1} n (n + 1) \cdots (2 n - 2)}{(n - 1) ! (a - b) ^ {2 n - 1}}\end{array}
$$

$$
\begin{array}{r l}\operatorname{Res} [ f (z), b ]&= \frac {1}{(n - 1) !} \lim _ {z \rightarrow b} [ (z - b) ^ {n} f (z) ] ^ {(n - 1)}\\&= \frac {(- 1) ^ {n - 1} n (n + 1) \cdots (2 n - 2)}{(n - 1) ! (b - a) ^ {2 n - 1}}\end{array}
$$

(只须在上式中把 a, b 互换)

① 当 $1 < |a| < |b|$ 时，极点 $a, b$ 均在 $|z| = 1$ 的外部，即 $f(z)$ 在 $|z| = 1$ 上及其内部解析，故积分 $\oint_{|z| = 1} f(z) \mathrm{d}z = 0$ .

② 当 $|a| < 1 < |b|$ 时， $f(z)$ 在 $|z| = 1$ 内只有极点 $a$ ，由留数定理 $\oint_{|z| = 1} \frac{1}{(z - a)^n (z - b)^n} \mathrm{d}z = 2\pi i \operatorname{Res}[f(z), a]$ $= \frac{(-1)^{n-1} 2\pi i(2n - 2)!}{[(n - 1)!]^2 (a - b)^{2n-1}}$ 

③ 当 $|a| < |b| < 1$ 时， $f(z)$ 在 $|z| = 1$ 内有极点 $a$ 与 $b$ . 由留

数定理 $\oint_{|z| = 1}\frac{\mathrm{d}z}{(z - a)^n(z - b)^n}$ $= 2\pi i\{\operatorname {Res}[f(z),a] + \operatorname {Res}[f(z),b]\}$ $= 2\pi i\left\{\frac{(-1)^{n - 1}n(n + 1)\cdots(2n - 2)}{(n - 1)!(a - b)^{2n - 1}} + \right.$ $\frac{(-1)^{n - 1}n(n + 1)\cdots(2n - 2)}{(n - 1)!(b - a)^{2n - 1}}\} = 0$ 

10. 判断 $z = \infty$ 是下列函数的什么奇点？并求出在 $\infty$ 的留数：1) $\mathrm{e}^{1 / z^2}$ ；2) $\cos z - \sin z$ ；3) $\frac{2z}{3 + z^2}$ .

分析 判断函数的奇点,并求留数,利用留数定理即可.

解 1) 在 $\infty$ 的去心邻域 $0 < |z| < +\infty$ 内

$$
\mathrm{e} ^ {1 / z ^ {2}} = 1 + \frac {1}{z ^ {2}} + \frac {1}{2 !} \frac {1}{z ^ {4}} + \dots + \frac {1}{n !} \frac {1}{z ^ {2 n}} + \dots
$$

展开式中无 z 的正幂项也无 $\frac{1}{z}$ 项, 所以 $z = \infty$ 是函数 $e^{1/z^{2}}$ 的可去奇点且 $\operatorname{Res}[e^{1/z^{2}}, \infty] = -c_{-1} = 0$ .

2) 在 $\infty$ 的去心邻域 $R < |z| < +\infty$ 内

$$
\begin{array}{r l} \cos z - \sin z & = \left(1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} - \dots\right) - \\ & \left(z - \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} - \dots\right) \\ & = 1 - z - \frac {1}{2 !} z ^ {2} + \frac {1}{3 !} z ^ {3} \\ & + \dots + \frac {(- 1) ^ {n}}{(2 n) !} z ^ {2 n} + \frac {(- 1) ^ {n + 1}}{(2 n + 1) !} z ^ {2 n + 1} + \dots \end{array}
$$

展开式中有无穷多个 $z$ 的正幂项而无 $\frac{1}{z}$ 项，所以 $z = \infty$ 是 $\cos z - \sin z$ 的本性奇点且 $\operatorname {Res}[\cos z - \sin z,\infty ] = -c_{-1} = 0.$ 

3) 在 $\infty$ 的去心邻域 $\sqrt{3} < |z| < +\infty$ 内

$$
\frac {2 z}{3 + z ^ {2}} = \frac {2}{z} \frac {1}{1 + \frac {3}{z ^ {2}}} = \frac {2}{z} \left(1 - \frac {3}{z ^ {2}} + \dots\right) = \frac {2}{z} - \frac {6}{z ^ {3}} + \dots
$$

展开式中无 z 的正幂项且 $c_{-1}=2$ ，所以 $z=\infty$ 是 $\frac{2z}{3+z^{2}}$ 的可

去奇点且 $\operatorname{Res}\left[\frac{2z}{3 + z^2},\infty\right] = -c_{-1} = -2.$ 

○ 11. 求 $\operatorname{Res}[f(z),\infty]$ 的值, 如果

$$
1) f (z) = \frac {\mathrm{e} ^ {z}}{z ^ {2} - 1}; \quad 2) f (z) = \frac {1}{z (z + 1) ^ {4} (z - 4)}.
$$

解 1) 函数 $f(z) = \frac{\mathrm{e}^z}{z^2 - 1}$ 在扩充复平面上有奇点: $\pm 1, \infty$ , 而 $\pm 1$ 为 $f(z)$ 的一级极点且

$$
\operatorname{Res} [ f (z), 1 ] = \lim _ {z \rightarrow 1} (z - 1) f (z) = \lim _ {z \rightarrow 1} \frac {\mathrm{e} ^ {z}}{z + 1} = \frac {1}{2} \mathrm{e}
$$

$$
\begin{array}{r l}\operatorname{Res} [ f (z), - 1 ]&= \lim _ {z \rightarrow - 1} (z + 1) f (z)\\&= \lim _ {z \rightarrow - 1} \frac {\mathrm{e} ^ {z}}{z - 1} = - \frac {1}{2} \mathrm{e} ^ {- 1}\end{array}
$$

所以由 $\mathrm{Res}[f(z),\infty]+\mathrm{Res}[f(z),1]+\mathrm{Res}[f(z),-1]=$ 

0 得

$$
\begin{array}{r l} \operatorname{Res} [ f (z), \infty ] & = - \{\operatorname{Res} [ f (z), 1 ] + \operatorname{Res} [ f (z), - 1 ] \} \\ & = \frac {1}{2} (\mathrm{e} ^ {- 1} - \mathrm{e}) = - \mathrm{sh} 1 \end{array}
$$

2）由公式 $\operatorname{Res}[f(z),\infty] = -\operatorname{Res}\left[\frac{1}{z^2} f\left(\frac{1}{z}\right),0\right]$ ，而

$$
\frac {1}{z ^ {2}} f \left(\frac {1}{z}\right) = \frac {z ^ {4}}{(1 + z) ^ {4} (1 - 4 z)}
$$

以 $z = 0$ 为可去奇点. 所以

$$
\operatorname{Res} [ f (z), \infty ] = - \operatorname{Res} \left[ \frac {1}{z ^ {2}} f \left(\frac {1}{z}\right), 0 \right] = 0
$$

○12. 计算下列各积分, C 为正向圆周:

1) $\oint_{C} \frac{z^{15}}{(z^2 + 1)^2 (z^4 + 2)^3} \, \mathrm{d}z,\quad C: |z| = 3;$ 

2) $\oint_{C} \frac{z^{3}}{1+z} \mathrm{e}^{\frac{1}{z}} \mathrm{d}z, C: |z| = 2$ ; 

3) $\oint_{C}\frac{z^{2n}}{1+z^{n}}\mathrm{d}z(n \text{为一正整数}),C:|z|=r>1.$ 

解 1) 函数 $f(z) = \frac{z^{15}}{(z^2 + 1)^2 (z^4 + 2)^3}$ 在圆周 $C: |z| = 3$ 的内部有 6 个孤立奇点： $\pm i, \sqrt[4]{2} \mathrm{e}^{\frac{\pi + 2k\pi}{4} i} (k = 0, 1, 2, 3)$ （均为分母的零点），而在 $C$ 外部仅有孤立奇点 $z = \infty$ . 由函数在扩充复平面上这 7 个奇点处留数之和为零及留数定理可知 $\oint_c \frac{z^{15}}{(z^2 + 1)^2 (z^4 + 2)^3} \mathrm{d}z = -2\pi i \operatorname{Res}[f(z), \infty]$ $= 2\pi i \operatorname{Res}\left[\frac{1}{z^2} f\left(\frac{1}{z}\right), 0\right] = 2\pi i \operatorname{Res}\left[\frac{1}{z(1 + z^2)^2 (1 + 2z^4)^3}, 0\right]$ $= 2\pi i \lim_{z \to 0} z \cdot \frac{1}{z(1 + z^2)^2 (1 + 2z^4)^3} = 2\pi i$ 

2）与上题1）类似，

$$
\begin{array}{r l}\oint_ {C} \frac {z ^ {3}}{1 + z} \mathrm{e} ^ {\frac {1}{z}} \mathrm{d} z&= - 2 \pi i \operatorname{Res} [ f (z), \infty ]\\&= 2 \pi i \operatorname{Res} \left[ \frac {1}{z ^ {2}} f \left(\frac {1}{z}\right), 0 \right]\\&= 2 \pi i \operatorname{Res} \left[ \frac {\mathrm{e} ^ {z}}{z ^ {4} (1 + z)}, 0 \right]\\&= 2 \pi i \cdot \frac {1}{(4 - 1) !} \lim _ {z \rightarrow 0} \left[ z ^ {4} \cdot \frac {\mathrm{e} ^ {z}}{z ^ {4} (1 + z)} \right] ^ {\prime \prime}\\&= 2 \pi i \cdot \frac {1}{3 !} \cdot (- 2) = \frac {- 2 \pi i}{3}\end{array}
$$

3）与1）题解答类似

$$
\oint_ {C} \frac {z ^ {2 n}}{1 + z ^ {n}} \mathrm{d} z = - 2 \pi i \operatorname{Res} \left[ \frac {z ^ {2 n}}{1 + z ^ {n}}, \infty \right]
$$

而在 $\infty$ 的去心邻域 $1 < |z| < +\infty$ 内

$$
\begin{array}{r l} \frac {z ^ {2 n}}{1 + z ^ {n}} & = z ^ {n} \frac {1}{1 + \frac {1}{z ^ {n}}} = z ^ {n} \left(1 - \frac {1}{z ^ {n}} + \frac {1}{z ^ {2 n}} - \frac {1}{z ^ {3 n}} + \dots\right) \\ & = z ^ {n} - 1 + \frac {1}{z ^ {n}} - \frac {1}{z ^ {2 n}} + \dots \end{array}
$$

展开式中正幂项最高次幂为 $z^n$ ，且 $\frac{1}{z}$ 项的系数

$C_{-1}=\left\{\begin{aligned}&1,& 当 n=1 时,\\ &0,& 当 n\neq1 时,\end{aligned}\right.$ 所以 $\infty$ 为 $\frac{z^{2n}}{1+z^{n}}$ 的n级极点.

且 $\operatorname{Res}\left[\frac{z^{2n}}{1+z^{n}},\infty\right]=-C_{-1}=\begin{cases}-1,& 当 n=1 时\\0,& 当 n\neq1 时\end{cases}$ 

故

$\oint_{C}\frac{z^{2n}}{1+z^{n}}dz=-2\pi i\cdot(-C_{-1})=\begin{cases}2\pi i, & \text{当 } n=1 \text{ 时}\\0, & \text{当 } n\neq1 \text{ 时}\end{cases}$ 

○13. 计算下列积分：

1) $\int_{0}^{2\pi}\frac{1}{5 + 3\sin\theta}\mathrm{d}\theta ;$ 2) $\int_0^{2\pi}\frac{\sin^2\theta}{a + b\cos\theta}\mathrm{d}\theta (a > b > 0);$ 

3) $\int_{-\infty}^{+\infty}\frac{1}{(1 + x^2)^2}\mathrm{d}x;\quad 4)\int_{0}^{+\infty}\frac{x^2}{1 + x^4}\mathrm{d}x;$ 

5) $\int_{-\infty}^{+\infty} \frac{\cos x}{x^2 + 4x + 5} \, \mathrm{d}x$ ; 6) $\int_{-\infty}^{+\infty} \frac{x \sin x}{1 + x^2} \, \mathrm{d}x$ . 

解 1) 令 $z = \mathrm{e}^{i\theta}$ , 则 $\mathrm{dz} = \mathrm{i}\mathrm{e}^{i\theta}\mathrm{d}\theta = iz\mathrm{d}\theta, \mathrm{d}\theta = \frac{\mathrm{dz}}{iz}$ . 于是

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{5 + 3 \sin \theta} & = \oint_ {| z | = 1} \frac {1}{5 + 3 \frac {z ^ {2} - 1}{2 i z}} \frac {\mathrm{d} z}{i z} \\ & = \oint_ {| z | = 1} \frac {2}{3 z ^ {2} + 1 0 i z - 3} \mathrm{d} z \\ & = \frac {2}{3} \oint_ {| z | = 1} \frac {\mathrm{d} z}{\left(z + \frac {i}{3}\right) (z + 3 i)} \end{array}
$$

$$
= \frac {2}{3} \cdot 2 \pi i \cdot \left. \frac {1}{z + 3 i} \right| _ {z = - \frac {i}{3}} = \frac {\pi}{2}
$$

2）令 $z = \mathrm{e}^{i\theta}$ ，则 $\mathrm{d}\theta = \frac{\mathrm{d}z}{iz}, \sin \theta = \frac{z^2 - 1}{2iz}, \cos z = \frac{z^2 + 1}{2z}$ . 于是 $\int_0^{2\pi} \frac{\sin^2\theta}{a + b\cos\theta} \mathrm{d}\theta = \frac{i}{2} \oint_{|z|=1} \frac{(z^2 - 1)^2}{z^2(bz^2 + 2az + b)} \mathrm{d}z.$ 函数 $f(z) = \frac{(z^2 - 1)^2}{z^2(bz^2 + 2az + b)}$ 在 $|z| = 1$ 内有一个二级极点0及一个一级极点 $z_1 = \frac{-a + \sqrt{a^2 - b^2}}{b}$ ，其留数分别为

$$
\begin{array}{r l}\operatorname{Res} [ f (z), 0 ]&= \lim _ {z \rightarrow 0} (z ^ {2} f (z)) ^ {\prime} = \lim _ {z \rightarrow 0} \left[ \frac {(z ^ {2} - 1) ^ {2}}{b z ^ {2} + 2 a z + b} \right] ^ {\prime}\\&= - \frac {2 a}{b ^ {2}}\end{array}
$$

$$
\operatorname{Res} [ f (z), z _ {1} ] = \frac {\frac {(z ^ {2} - 1) ^ {2}}{z ^ {2}}}{(b z ^ {2} + 2 a z + b) ^ {\prime}} \Big | _ {z = z _ {1}} = \frac {2 \sqrt {a ^ {2} - b ^ {2}}}{b ^ {2}}
$$

从而由留数定理得

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {\sin^ {2} \theta}{a + b \sin \theta} \mathrm{d} \theta & = \frac {i}{2} \cdot 2 \pi i \{\operatorname{Res} [ f (z), 0 ] + \operatorname{Res} [ f (z), z _ {1} ] \} \\ & = \frac {2 \pi}{b ^ {2}} (a - \sqrt {a ^ {2} - b ^ {2}}) \end{array}
$$

3) 函数 $\frac{1}{(1 + x^2)^2}$ 分母的次数比分子的次数高四次，且在实轴上不为零，而 $\frac{1}{(1 + z^2)^2}$ 在上半平面有二级极点 $i$ ，由公式

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {1}{(1 + x ^ {2}) ^ {2}} \mathrm{d} x & = 2 \pi \mathrm{iRes} \left[ \frac {1}{(1 + z ^ {2}) ^ {2}}, i \right] \\ & = 2 \pi \mathrm{i} \cdot \left[ (z - i) ^ {2} \cdot \frac {1}{(1 + z ^ {2}) ^ {2}} \right] ^ {\prime} \Big | _ {z = i} \\ & = 2 \pi \mathrm{i} \left[ \frac {1}{(z + i) ^ {2}} \right] ^ {\prime} \Big | _ {z = i} \\ & = 2 \pi \mathrm{i} \cdot \frac {- i}{4} = \frac {\pi}{2} \end{array}
$$

4) 在上半平面上, 函数 $f(z) = \frac{z^2}{1 + z^4}$ 有两个一级极点: $z_0 = \mathrm{e}^{\frac{\pi}{4} i}$ 与 $z_1 = \mathrm{e}^{\frac{3\pi}{4} i}$ (均为 $z^4 + 1 = 0$ 的根, 即 $z_k = \sqrt[4]{-1} = \mathrm{e}^{\frac{\pi + 2k\pi}{4} i} (k = 0, 1, 2, 3)$ ), 其留数分别为

$$
\begin{array}{r l} \operatorname{Res} [ f (z), z _ {0} ] & = \frac {z ^ {2}}{(1 + z ^ {4}) ^ {\prime}} \Big | _ {z = z _ {0}} = \frac {z ^ {2}}{4 z ^ {3}} \Big | _ {z = z _ {0}} \\ & = \frac {1}{4 z _ {0}} = \frac {1}{4} \mathrm{e} ^ {- \frac {\pi}{4} i} \end{array}
$$

$$
\operatorname{Res} [ f (z), z _ {1} ] = \left. \frac {z ^ {2}}{\left(1 + z ^ {4}\right) ^ {\prime}} \right| _ {z = z _ {1}} = \frac {1}{4 z _ {1}} = \frac {1}{4} \mathrm{e} ^ {- \frac {3 \pi}{4} i}
$$

由公式

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {x ^ {2}}{1 + x ^ {4}} \mathrm{d} x & = 2 \pi i \left\{\operatorname{Res} [ f (z), z _ {0} ] + \operatorname{Res} [ f (z), z _ {1} ] \right\} \\ & = 2 \pi i \left\{\frac {1}{4} \mathrm{e} ^ {- \frac {\pi}{4} i} + \frac {1}{4} \mathrm{e} ^ {- \frac {3 \pi}{4} i} \right\} = \frac {\sqrt {2}}{2} \pi \end{array}
$$

注意到被积函数为偶函数, 可知

$$
\int_ {0} ^ {+ \infty} \frac {x ^ {2}}{1 + x ^ {4}} \mathrm{d} x = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x ^ {2}}{1 + x ^ {4}} \mathrm{d} x = \frac {\sqrt {2}}{4} \pi
$$

5）函数 $\frac{\mathrm{e}^{iz}}{z^2 + 4z + 5}$ 在上半平面有一级极点： $-2 + i$ （分母的一级零点）且

$$
\begin{array}{r l} \operatorname{Res} \left[ \frac {\mathrm{e} ^ {i z}}{z ^ {2} + 4 z + 5}, - 2 + i \right] & = \left. \frac {\mathrm{e} ^ {i z}}{(z ^ {2} + 4 z + 5) ^ {\prime}} \right| _ {z = - 2 + i} \\ & = \frac {\mathrm{e} ^ {- 1 - 2 i}}{2 i} = \frac {1}{2 i} \cdot \frac {1}{\mathrm{e}} (\cos 2 - \mathrm{i} \sin 2) \end{array}
$$

由公式

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {i x}}{x ^ {2} + 4 x + 5} \mathrm{d} x & = 2 \pi i \operatorname{Res} \left[ \frac {\mathrm{e} ^ {i z}}{z ^ {2} + 4 z + 5}, - 2 + i \right] \\ & = 2 \pi i \cdot \frac {1}{2 i} \cdot \frac {1}{\mathrm{e}} (\cos 2 - i \sin 2) \\ & = \frac {\pi}{\mathrm{e}} (\cos 2 - \mathrm{i} \sin 2) \end{array}
$$

两边取实部得

$$
\int_ {- \infty} ^ {+ \infty} \frac {\cos x}{x ^ {2} + 4 x + 5} \mathrm{d} x = \frac {\pi}{\mathrm{e}} \cos 2
$$

6）由公式

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {x \mathrm{e} ^ {i x}}{1 + x ^ {2}} \mathrm{d} x & = 2 \pi i \operatorname{Res} \left[ \frac {z \mathrm{e} ^ {i z}}{1 + z ^ {2}}, i \right] \\ & = 2 \pi i \cdot \left. \frac {z \mathrm{e} ^ {i z}}{(1 + z ^ {2}) ^ {\prime}} \right| _ {z = i} = \pi \mathrm{ie} ^ {- 1} \end{array}
$$

两边取虚部得

$$
\int_ {- \infty} ^ {+ \infty} \frac {x \sin x}{1 + x ^ {2}} \mathrm{d} x = \frac {\pi}{\mathrm{e}}
$$

● 14. 试用图 5-2 中的积分路线, 求积分 $\int_{0}^{+\infty}\frac{\sin x}{x}dx$ 的值.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/03caa0076d3834a59247ea7890432d7060e65d1a1dbd8ed6b62e24d126b06493.jpg)



图 5-2


分析 沿指定路径求积分,一般分段求,由复积分计算公式及积分不等式即可求出.

解 函数 $\frac{e^{iz}}{z}$ 在如图5-2的路线 $\overline{AB}+\overline{BC}+\overline{CD}+\overline{DE}+C_{r}+\overline{FA}$ 上及其内部解析,由柯西—古萨定理

$$
\begin{array}{r l} \int_ {\overline {{{A B}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + \int_ {\overline {{{B C}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + \int_ {\overline {{{C D}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + \int_ {\overline {{{D E}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + \\ & \int_ {C _ {r}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + \int_ {\overline {{{F A}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z = 0 \end{array}\tag{①}
$$

由复积分计算公式

$\int_{\overline{AB}}\frac{\mathrm{e}^{iz}}{z}\mathrm{d}z=\int_{0}^{\pi}\frac{\mathrm{e}^{\mathrm{i}(R+iy)}}{R+iy}(R+iy)^{\prime}\mathrm{d}y,$ 再由积分不等式，

$$
\left| \int_ {\overline {{{A B}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z \right| \leqslant \int_ {0} ^ {\pi} \left| \frac {\mathrm{e} ^ {- y + R i}}{R + i y} i \right| \mathrm{d} y
$$

$$
\begin{array}{r l}&{= \int_ {0} ^ {\pi} \frac {\mathrm{e} ^ {- y}}{\sqrt {R ^ {2} + y ^ {2}}} \mathrm{d} y \leqslant \int_ {0} ^ {\pi} \frac {\mathrm{e} ^ {- y}}{R} \mathrm{d} y}\\&{= \frac {1 - \mathrm{e} ^ {- \pi}}{R} \rightarrow 0 (\text {当} R \rightarrow + \infty)}\end{array}\tag{②}
$$

同样

$$
\begin{array}{r l} \left| \int_ {\overline {{{C D}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z \right| & = \left| \int_ {\pi} ^ {0} \frac {\mathrm{e} ^ {i (- R + i y)}}{- R + i y} (- R + i y) ^ {\prime} \mathrm{d} y \right| \\ & \leqslant \int_ {0} ^ {\pi} \left| \frac {\mathrm{e} ^ {- y - R i}}{- R + i y} \right| \mathrm{d} y \\ & = \int_ {0} ^ {\pi} \frac {\mathrm{e} ^ {- y}}{\sqrt {R ^ {2} + y ^ {2}}} \mathrm{d} y \xrightarrow {R \to + \infty} 0 \end{array}\tag{③}
$$

又

$$
\begin{array}{r l} \int_ {\overline {{{B C}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z & = \int_ {R} ^ {- R} \frac {\mathrm{e} ^ {i (x + \pi i)}}{x + \pi i} (x + \pi i) ^ {\prime} \mathrm{d} x \\ & = - \int_ {- R} ^ {R} \frac {\mathrm{e} ^ {- \pi + x i}}{x + \pi i} \mathrm{d} x \\ & = - \mathrm{e} ^ {- \pi} \left\{\int_ {- R} ^ {R} \frac {x \mathrm{e} ^ {i x}}{x ^ {2} + \pi^ {2}} \mathrm{d} x - \pi i \int_ {- R} ^ {R} \frac {\mathrm{e} ^ {i x}}{x ^ {2} + \pi^ {2}} \mathrm{d} x \right\} \end{array}\tag{④}
$$

而由公式

$$
\int_ {- \infty} ^ {+ \infty} \frac {x \mathrm{e} ^ {i x}}{x ^ {2} + \pi^ {2}} \mathrm{d} x = 2 \pi i \operatorname{Res} \left[ \frac {z \mathrm{e} ^ {i z}}{z ^ {2} + \pi^ {2}}, \pi i \right] = \pi i \mathrm{e} ^ {- \pi}
$$

$$
\int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {i x}}{x ^ {2} + \pi^ {2}} \mathrm{d} x = 2 \pi i \operatorname{Res} \left[ \frac {\mathrm{e} ^ {i z}}{z ^ {2} + \pi^ {2}}, \pi i \right] = \mathrm{e} ^ {- \pi}
$$

代入式 ④ 即知

$$
\int_ {\overline {{B C}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z \xrightarrow {R \to + \infty} 0\tag{⑤}
$$

再注意到

$$
\begin{array}{r l} \int_ {\overline {{{D E}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z + \int_ {\overline {{{F A}}}} \frac {\mathrm{e} ^ {i z}}{z} \mathrm{d} z & = \int_ {- R} ^ {- r} \frac {\mathrm{e} ^ {i x}}{x} \mathrm{d} x + \int_ {r} ^ {R} \frac {\mathrm{e} ^ {i x}}{x} \mathrm{d} x \\ & = - \int_ {r} ^ {R} \frac {\mathrm{e} ^ {- i x}}{x} \mathrm{d} x + \int_ {r} ^ {R} \frac {\mathrm{e} ^ {i x}}{x} \mathrm{d} x \\ & = 2 i \int_ {r} ^ {R} \frac {\sin x}{x} \mathrm{d} x \end{array}\tag{⑥}
$$

$\lim_{r\to 0^{+}}\int_{C_r}\frac{\mathrm{e}^{iz}}{z}\mathrm{d}z = -\pi i[\text{教材例}4\text{中}(5.3.5)\text{式}]$ 

⑦ 

在式 ① 中令 $R \to +\infty, r \to 0^{+}$ , 并利用式 ②, ③, ⑤ $\sim$ ⑦ 可得

$$
2 i \int_ {0} ^ {+ \infty} \frac {\sin x}{x} \mathrm{d} x - \pi i = 0,
$$

即

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x} \mathrm{d} x = \frac {\pi}{2}
$$

## 小结 掌握沿指定路径求积分的方法.

○ * 15. 利用公式 $\frac{1}{2\pi i}\oint_{C} \frac{f'(z)}{f(z)} dz = N - P$ ，计算下列积分：1） $\oint_{|z|=3} \frac{1}{z} dz$ ；2） $\oint_{|z|=3} \frac{z}{z^2 - 1} dz$ ；3） $\oint_{|z|=3} \operatorname{tg} z dz$ ；4） $\oint_{|z|=3} \frac{1}{z(z + 1)} dz.$ 

解 1) 设 $f(z) = z$ ，则 $f(z)$ 在 $|z| = 3$ 内零点总个数 $N = 1$ ，极点总个数 $P = 0$ . 所以 $\oint_{|z|=3} \frac{1}{z} dz = 2\pi i \cdot \frac{1}{2\pi i} \oint_{|z|=3} \frac{f'(z)}{f(z)} dz$ $= 2\pi i (N - P) = 2\pi i (1 - 0) = 2\pi i$ 

2）设 $f(z)=z^{2}-1$ ，则 $f(z)$ 在 $|z|=3$ 内有一级零点 $\pm1$ ，无极点，即 N=2, P=0。所以

$$
\begin{array}{r l} \oint_ {| z | = 3} \frac {z}{z ^ {2} - 1} \mathrm{d} z & = \frac {1}{2} \oint_ {| z | = 3} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = \frac {1}{2} \cdot 2 \pi i (N - P) \\ & = \frac {1}{2} \cdot 2 \pi i (2 - 0) = 2 \pi i \end{array}
$$

3）设 $f(z) = \cos z$ ，则 $f(z)$ 在 $|z| = 3$ 内有两个一级零点 $\pm \frac{\pi}{2}$ ，无极点，即 $N = 2, P = 0$ .

所以

$$
\oint_ {| z | = 3} \operatorname{tg} z \mathrm{d} z = - \oint_ {| z | = 3} \frac {- \sin z}{\cos z} \mathrm{d} z = - \oint_ {| z | = 3} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z
$$

$$
= - 2 \pi i (N - P) = - 4 \pi i
$$

4) $\oint_{|z|=3} \frac{1}{z(z+1)} \mathrm{d}z = \oint_{|z|=3} \frac{1}{z} \mathrm{d}z - \oint_{|z|=3} \frac{1}{z+1} \mathrm{d}z$ , 而 $z$ 和 $z$ 

+1 在 $\left|z\right|=3$ 内分别只有一个零点而无极点, 故

$$
\oint_ {| z | = 3} \frac {1}{z} \mathrm{d} z = 2 \pi i, \quad \oint_ {| z | = 3} \frac {1}{z + 1} \mathrm{d} z = 2 \pi i
$$

从而

$$
\oint_ {| z | = 3} \frac {1}{z (z + 1)} \mathrm{d} z = 0
$$

$\bullet \times 16.$ 设 $C$ 为区域 $D$ 内的一条正向简单闭曲线，它的内部全含于 $D$ ， $z_0$ 为 $C$ 内一点.如果 $f(z)$ 在 $D$ 内解析，且 $f(z_0) = 0, f'(z_0) \neq 0.$ 在 $C$ 内 $f(z)$ 无其它零点.试证： $\frac{1}{2\pi i}\oint_{C} \frac{zf'(z)}{f(z)} \mathrm{d}z = z_0.$ 

分析 解析函数的积分问题, 分析积分函数的点, 再利用留数定理, 即可解决.

证明 被积函数 $\frac{zf'(z)}{f(z)}$ 在 $C$ 内仅有一个一级极点 $z_0$ （因 $z_0$ 为分母的一级零点），而由分式给出的函数 $\frac{P(z)}{Q(z)}$ ，当 $P(z)$ 与 $Q(z)$ 在 $z_0$ 点解析且 $z_0$ 为 $Q(z)$ 的一级零点时， $\operatorname{Res}\left[\frac{P(z)}{Q(z)}, z_0\right] = \frac{P(z_0)}{Q'(z_0)}$ 成立. 注意：当 $P(z_0) \neq 0$ 时， $z_0$ 为 $\frac{P(z)}{Q(z)}$ 的一级极点，此公式在书上被列为留数的计算规则Ⅲ，当 $P(z_0) = 0$ 时， $z_0$ 为 $\frac{P(z)}{Q(z)}$ 的可去奇点， $\operatorname{Res}\left[\frac{P(z)}{Q(z)}, z_0\right] = 0$ ，此规则Ⅲ同样成立. 于是由留数定理

$$
\begin{array}{r l} \frac {1}{2 \pi i} \oint_ {C} \frac {z f ^ {\prime} (z)}{f (z)} \mathrm{d} z & = \operatorname{Res} \left[ \frac {z f ^ {\prime} (z)}{f (z)}, z _ {0} \right] \\ & = \frac {z f ^ {\prime} (z)}{(f (z)) ^ {\prime}} \Big | _ {z = z _ {0}} = z _ {0} \end{array}
$$

小结 解析函数的积分问题,要熟练掌握留数定理.

○ *17. 设 $\varphi(z)$ 在 $C: |z| = 1$ 上及其内部解析, 且在 $C$ 上 $|\varphi(z)| <$ 

1. 证明 C 内只有一个点 $z_{0}$ 使 $\varphi(z_{0}) = z_{0}$ .
证明 设 $f(z) = -z, g(z) = \varphi(z)$ ，则在 C 上： $|g(z)| = |\varphi(z)| < 1 = |-z| = |f(z)|$ 由儒歇(Rouche)定理， $f(z)$ 与 $f(z) + g(z) = \varphi(z) - z$ 在 C 内零点个数相同。而 $f(z) = -z$ 在 C: $|z| = 1$ 内只有一个零点，所以 $f(z) + g(z) = \varphi(z) - z$ 在 C 内只有一个零点记为 $z_{0}$ 。即 C 内只有一个点 $z_{0}$ 使 $\varphi(z_{0}) - z_{0} = 0$ 或 $\varphi(z_{0}) = z_{0}$ .
◎ *18. 证明：当 $|a| > e$ 时，方程 $e^{z} - az^{n} = 0$ 在单位圆 $|z| = 1$ 内有 n 个根。
分析 方程的根与区域的关系，主要考查对儒歇定理的掌握程度。
证明 设 $f(z) = -az^{n}, g(z) = e^{z}, C: |z| = 1$ ，则在 C 上： $|g(z)| = |e^{z}| \leqslant e^{|z|} = e < |a| = |-az^{n}| = |f(z)|$ ，即 $|g(z)| < |f(z)|$ 。由儒歇定理， $f(z) = -az^{n}$ 与 $f(z) + g(z)$ 在 C 内零点个数相同。而 $f(z)$ 在 C 内有 n 个零点，所以 $f(z) + g(z) = e^{z} - az^{n}$ 在 C 内有 n 个零点，即方程 $e^{z} - az^{n} = 0$ 在 $|z| = 1$ 内有 n 个根。
◎ *19. 证明方程 $z^{7}-z^{3}+12=0$ 的根都在圆环域 $1<|z|<2$ 内。
分析 方程的根与区域的关系，主要考查对儒歇定理的掌握程度。
证明 设 $f(z) = z^{7}, g(z) = -z^{3} + 12$ ，则在圆周 $|z| = 2$ 上： $|f(z)| = 2^{7} = 128, |g(z)| = |-z^{3} + 12| \leqslant |z|^{3} + 12 = 2^{3} + 12 = 20.$ 即在 $|z| = 2$ 上， $|f(z)| > |g(z)|$ ，由儒歇定理， $f(z) = z^{7}$ 与 $f(z)+g(z)=z^{7}-z^{3}+12$ 在 $|z|=2$ 内零点个数相同，即方程 $z^{7}-z^{3}+12=0$ 在 $|z|=2$ 内有7个零点。
又当 $|z| \leqslant 1$ 时 $|z^{7}-z^{3}+12| \geqslant 12 - |z^{7}-z^{3}| \geqslant 12 - |z|^{7} - |z|^{3} \geqslant 12 - 1 - 1 = 10 > 0$ ，即当 $|z| \leqslant 1$ 时方程 $z^{7}-z^{3}+12=0$ 无根。故此方程的根都是在圆环域1<|z|<2内。

# 第六章

# 共形映射

## 内容提要

## 一、解析函数的导数的几何意义

## 1. 两条曲线在交点的夹角

曲线 $C: z = z(t), \alpha \leqslant t \leqslant \beta$ ，若 $\alpha < t_0 < \beta$ ，且 $z'(t_0) \neq 0$ ，那么向量 $z'(t_0)$ 与曲线 $C$ 相切于点 $z_0 = z(t_0)$ ，而 $\operatorname{Arg} z'(t_0)$ 表示这条切线的正向与 $x$ 轴正向之间的夹角，若曲线 $C_1$ 与 $C_2$ 相交一点，它们正向的夹角定义为此两条曲线在交点处的两条切线正向之间的夹角。

## 2. 导数的几何意义

设 $f(z)$ 为区域 $D$ 的解析函数， $C$ 为 $D$ 内的一条光滑曲线，设 $f(z)$ 把 $C$ 映为一条光滑曲线 $\Gamma$ .

(1) $z_{0}\in C$ 若导数 $f^{\prime}(z_{0})\neq0$ ，则导数的辐角 $\mathrm{Arg}f^{\prime}(z_{0})$ 是曲线C经过 $w=f(z)$ 映射成 $\Gamma$ 后，在 $z_{0}$ 处的转动角．这个转动角的大小跟曲线C的形状与方向无关．

(2) 若 $w = f(z)$ 为复映射, $C_1, C_2$ 为任何相交于 $z_0$ 的两条曲线, 经过映射 $w = f(z), C_1, C_2$ 变为 $\Gamma_1, \Gamma_2$ , 若 $C_1$ 与 $C_2$ 在 $z_0$ 的夹角等于 $\Gamma_{1}$ 与 $\Gamma_{2}$ 在 $f(z_0)$ 的夹角，则称映射在点 $z_0$ 具有保角性.

(3)导数的模 $\left|f^{\prime}(z_{0})\right|$ 表示曲线C经过 $\omega=f(z)$ 映射成 $\Gamma$ 后在点 $z_{0}$ 的伸缩率,它与线C的形态及方向无关,我们说这种映射具有伸缩率不变性.

## 二、共形映射

若 $w = f(z)$ 在区域 $D$ 内是一一的（称为单叶的）保角的，则称 $w = f(z)$ 是 $D$ 内的共形（或保形）映射.

定理 设 $w=f(z)$ 为区域 D 内的解析函数, $z_{0}\in D$ .

(1) 若 $f'(z_{0}) \neq 0$ ，则 $w = f(z)$ 在 $z_{0}$ 处是保角的.

(2) 若 $w = f(z)$ 在 $D$ 内是一一的, 则 $w = f(z)$ 将区域 $D$ 共形映射为区域 $G = \{w \mid w = f(z), z \in D\} = f(D)$ , 并且它的反函数 $z = f^{-1}(w)$ 在 $G$ 内是一一的解析函数, 因而将区域 $G$ 共形映射到区域 $D$ .

## 三、分式线性映射

## 1. 分式线性映射

由

$$
w = \frac {a z + b}{c z + d} \quad \left(\left| \begin{array}{c c} a & b \\ c & d \end{array} \right| \neq 0\right)\tag{①}
$$

确定的映射称为分式线性映射.

因为 $w=\frac{az+b}{cz+d}$ 有单值的反函数 $z=\frac{-dw+b}{cw-a}$ ，且 $\left|\begin{matrix}-d&b\\ c&-a\end{matrix}\right|=\left|\begin{matrix}a&b\\ c&d\end{matrix}\right|\neq0$ ，故式①的逆映射 $z=\frac{-dw+b}{cw-a}$ 也是分式线性映射.

## 2. 分式线性映射的分解

$$
w = \frac {a z + b}{c z + d} = \frac {a}{c} + \frac {b c - a d}{c (c z + d)}
$$

$$
= \frac {b c - a d}{c} \cdot \frac {1}{c z + d} + \frac {a}{c}
$$

故分式线性映射可以分解为以下四种基本映射的复合：

(1) 平移 $w = z + b.$ 

(2) 旋转 $w = e^{ia} z$ .

(3)伸缩 $w=rz(r>0)$ .

(4) 反演 $w=\frac{1}{z}.$ 

## 3. 分式线性映射的性质

(1) 保角性: 如果我们规定两条伸向无穷远的曲线在 $z = \infty$ 处的夹角, 等于它们在映射 $\xi = \frac{1}{z}$ 下所映成的通过原点 $\xi = 0$ 的两条象曲线的夹角, 则分式线性映射是保角的.

(2) 保圆性: 如果我们把直线看做是经过无穷远点的圆周, 则分式线性映射将圆周映射成圆周.

(3) 保对称性: 设 $z_{1}, z_{2}$ 是关于圆周 $C$ 的一对称点, 分式线性映射把它们分别映成点 $w_{1}, w_{2}$ 与圆周 $\Gamma$ , 则 $w_{1}, w_{2}$ 关于 $\Gamma$ 对称.

## (4) 保交比性

## 4. 惟一决定分式线性映射的条件

在 $z$ 平面上任意给定三个相异的点 $z_{1}, z_{2}, z_{3}$ ，同样在 $\omega$ 平面上任意给定三个相异的点 $w_{1}, w_{2}, w_{3}$ ，则存在惟一的分式线性映射把 $z_{k} (k = 1, 2, 3)$ 依次映成 $w_{k} (k = 1, 2, 3)$ ，其表示式为

$$
\frac {w - w _ {1}}{w - w _ {2}} \cdot \frac {w _ {3} - w _ {2}}{w _ {3} - w _ {1}} = \frac {z - z _ {1}}{z - z _ {2}} \cdot \frac {z _ {3} - z _ {2}}{z _ {3} - z _ {1}}
$$

## 四、几个初等函数所构成的映射

## 1. 幂函数及其反函数——根式函数

(1) 幂函数 $w = z^{n} (n \geqslant 2 \text{ 为正整数})$ 在复平面上除去原点 z = 0

外处处保角;它将 z 平面上以 z=0 为顶点的角形域 $0<\arg z$ $<\theta_{0}$ ，映成 w 平面上 w=0 为顶点的角形域 $0<\arg w<n\theta_{0}\left(\theta_{0}<\frac{2\pi}{n}\right)$ ，张角为原来的 n 倍；它在角形域 $0<\arg z<\frac{2\pi}{n}$ 内是共形的。

(2) 幂函数 $w = z^{n} (n \geqslant 2$ 为正整数) 的功能是将角形域映成角形域, 且张角扩大为原来的 n 倍.

(3) 根式函数 $z=\sqrt[n]{w}$ (一个单值分支) 的性质与功能同幂函数 $w=z^{n}$ 完全相反.

## 2. 指数函数及其反函数——对数函数

(1) 指数函数 $w = e^{z}$ 在复平上处处保角；它将 z 平面上的水平带形域 $0 < \operatorname{Im}(z) < a (a \leqslant 2\pi)$ 映成 w 平面上角形域 $0 < \arg w < a$ ; 它在水平带形域 $0 < \operatorname{Im}(z) < 2\pi$ 内是共形的；它的功能是将水平带形域映成角形域.

(2) 对数函数的性质与功能同指数函数相反.

## 典型例题与解题技巧

【例 1】求将上半平面 $\mathrm{Im}(z)>0$ 保形映射为圆 $|w-2i|<2$ . 内部的分式线性映射 $w=f(z)$ ，使它满足：
(1) $f(2i)=2i;$ (2) $\arg f'(2i)=-\frac{\pi}{2}.$ 

解题分析 我们知道,分式线性映射 $\zeta=e^{i\theta}\frac{z-2i}{z+2i}$ 就可将上半平面映为单位圆 $|\zeta|=1$ 的内部,并且将 2i 映为 $\zeta=0$ ,其中 $\theta$ 为待定实常数.只要再将单位圆 $|\zeta|=1$ 的圆心平移至 w=2i,半径伸长为原来的 2 倍,该单位圆内部就映为圆 $|w-2i|<2$ 的内部.最后利用条件(2)确定 $\theta$ 的值,就可得到所求的映射 $w=f(z)$ .

解题过程 由于分式线性映射 $\zeta = \mathrm{e}^{\mathrm{i}\theta}\frac{z - 2i}{z + 2i}$ 将上半平面 $\operatorname{Im}(z) > 0$ 映为单位圆 $|\zeta| = 1$ 的内部，且 $z = 2i$ 映为 $\zeta = 0$ ；而 $w = 2(\zeta)$ 

+ i) 将 $\left|\zeta\right|<1$ 映为 $\left|w-2i\right|<2$ ，故分式线性映射

$$
\mathrm{w} = 2 \left(\mathrm{e} ^ {\mathrm{i} \theta} \frac {z - 2 i}{z + 2 i} + i\right)
$$

( $\theta$ 为待定实数)

将上半平面 $\operatorname{Im}(z) > 0$ 映为圆 $|w - 2i| < 2$ 内部，并且满足条件(1)(图6-1).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/e29566a4c603c5423cec70ab7cb006d3bb533ac98b83e7c6df0bf3acc1ef8610.jpg)



图6-1


又因为

$$
\begin{array}{r l} f ^ {\prime} (2 i) & = 2 \left(\mathrm{e} ^ {i \theta} \frac {z - 2 i}{z + 2 i}\right) ^ {\prime} \Bigg | _ {z = 2 i} = 2 \mathrm{e} ^ {i \theta} \frac {4 i}{(z + 2 i) ^ {2}} \Bigg | _ {z = 2 i} \\ & = - \frac {1}{2} i \mathrm{e} ^ {i \theta}, \end{array}
$$

所以 $\arg f'(2i)=\theta-\frac{\pi}{2}.$ 

代入条件(2)得 $\theta=0$ ，故 $w=2\left(i+\frac{z-2i}{z+2i}\right)$ 即为所求的分式线性映射。

【例2】求下列各区域到上半平面的一个共形互为单值映射.

(1) $|z+i|<2,\quad\operatorname{Im}z>0;$ 

(2) $|z+i|>\sqrt{2},\quad|z-i|<\sqrt{2}.$ 

解题分析 这道题是基本的题型,但需要对各种变换几何意义的深刻理解.

解题过程 （1）先将区间 $[- \sqrt{3}, \sqrt{3}]$ 映成正实轴使 $-\sqrt{3}$ 映成 $0, \sqrt{3}$ 映成 $\infty, 0$ 映为 1，见图 6-2(a). 此映射为

$$
\zeta = - \frac {z + \sqrt {3}}{z - \sqrt {3}}
$$

它把如图阴影域映为角形域,夹角为 $\frac{\pi}{3}$ . 见图 6-2
(b).

$$
w = \zeta^ {3}
$$

则 $w = \zeta^3$ 把如图角形域映为上半平面．所以所求映射为

$$
w = \zeta^ {3} = - \left(\frac {z + \sqrt {3}}{z - \sqrt {3}}\right) ^ {3}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/769070679c5d9cd04fc45b209500a6ac180cc03ebc724eb03479c78f632deef9.jpg)



图6-2(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/3c458560dcd1e11bbc1dd1a27535250e7f14ba02f173a38f4cef278505f94730.jpg)



图6-2(b)


(2)先将区间 $[-1,1]$ 映成正实轴：

$$
- 1 \rightarrow 0, 0 \rightarrow 1, 1 \rightarrow \infty
$$

此映射为

$$
w _ {1} = - \frac {z + 1}{z - 1}
$$

它将如图 6-2(c) 阴影部分映成角形区域, 其张角为 $\pi / 2$ .

再作映射 $w_{2} = w_{1}^{2}$ 将上述角形区域映射左半平面，再作映射 $w = -i w_{2}$ ，将左半平面映成上半平面。如图6-2(d)所示。所以所求映射为

$$
w = - i w _ {2} = - i w _ {1} ^ {2} = - i \left(- \frac {z + 1}{z - 1}\right) ^ {2} = - i \left(\frac {z + 1}{z - 1}\right) ^ {2}
$$

【例3】求出将圆 $|z - 4i| < 2$ 映射成半平面 $\operatorname{Im}(w) > \operatorname{Re}(w)$ 的共形

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/42692599d2cd761b2de86ec2fca699544da742fda96785be751a3ff7bed26c5b.jpg)



图6-2(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/1586602719ed35b684ef964327783d8dcc9bdf7b88606a7fe9b0c52f46d7a04e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/9d7a6081fc48906791ba6598dab4e28964f69abdfb4973b80f87fd6d22e12173.jpg)



图6-2(d)


映射 $w=f(z)$ ，且满足 $f(4i)=-4, f(2i)=0.$ 

解题分析 在 z 平面与 w 平面间插入两个“中间”平面, 分别将 $\left|z-4i\right|<2$ 和 $\mathrm{Im}(w)>\mathrm{Re}(w)$ 映射成典型区域——单位圆和上半平面, 以便利用公式, 如图 6-3.

解题过程 设 $w_{1} = \frac{z - 4i}{2}$ , 则映射 $w_{1}$ 将 $z$ 平面上圆 $|z - 4i| < 2$ 映射

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/b5ffc96508d046c7685154b9bd02681bf61a5a7672ed60a4ad0d620c0873d29a.jpg)



图6-3


成 $w_{1}$ 平面上单位圆 $\left|w_{1}\right|<1$ , 且 $w_{1}(4i)=0$ .

设 $w_{2}=e^{-\frac{\pi}{4}i}w$ ，则映射 $w_{2}$ 将 w 平面上的半平面 $\mathrm{Im}(w)>\mathrm{Re}(w)$ 映射成 $w_{2}$ 平面上的上半平面 $\mathrm{Im}(w_{2})>0$ ，且 $w_{2}(-4)=-4e^{-\frac{\pi}{4}i}$ .

再作从上半平面 $\operatorname{Im}(w_2) > 0$ 到单位圆 $|w_1| < 1$ 的共形映射，且将 $-4\mathrm{e}^{-\frac{\pi}{4} t}$ 映射为坐标原点. 显然此映射为

$$
w _ {1} = \mathrm{e} ^ {\mathrm{i} \varphi} \frac {w _ {2} + 4 \mathrm{e} ^ {- \frac {\pi}{4} i}}{w _ {2} + 4 \mathrm{e} ^ {\frac {\pi}{4} i}}
$$

将 $w_{1}=\frac{z-4i}{2},w_{2}=e^{-\frac{\pi}{4}i}w$ 代入上式,得

$$
\frac {z - 4 i}{2} = \mathrm{e} ^ {\mathrm{i} \varphi} \frac {\mathrm{e} ^ {- \frac {\pi}{4} i} w + 4 \mathrm{e} ^ {- \frac {\pi}{4} i}}{\mathrm{e} ^ {- \frac {\pi}{4} i} w + 4 \mathrm{e} ^ {\frac {\pi}{4} i}}
$$

即

$$
\frac {z - 4 i}{2} = \mathrm{e} ^ {\mathrm{i} \varphi} \frac {w + 4}{w + 4 i}
$$

又 $f(2i)=0$ ，故 $e^{i\varphi}=1$ 

所以 $\frac{z - 4i}{2} = \frac{w + 4}{w + 4i}$ 即 $w = -4i\frac{z - 2i}{z - 2(1 + 2i)}$ 

为所求的共形映射.

【例 4】求一共形映射, 将单位圆周 $\left|z\right|=1$ 内部在第一象限内的部分映射为单位圆内部.

解题分析 有人认为这个题很简单, $w=z^{4}$ 就是所求的映射.这是不对的,因为 $w=z^{4}$ 将题中给定的区域映射成沿正实轴的半径剪开后的单位圆内部．很多初学者容易犯这样的错误！为了将已知区域映射为单位圆内部,只要能将它映射成上半平面就行了．因此,只要先将它映射成第一象限．上半单位圆可以通过分式线性映射映成第一象限,因此,只要将已知区域映成上半单位圆就可以了,这件事可以利用幂 $w=z^{2}$ 来完成．下面我们沿着分析过程相反的程序一步一步地做,并将完成各步的映射复合起来,就可得到所求的映射．

解题过程 第一步,通过映射 $z_{1}=z^{2}$ 将已知区域映为上半单位圆;第二步,通过映射 $z_{2}=-\frac{z_{1}+1}{z_{1}-1}$ 将上半单位圆映为第一象限;第三步,通过映射 $z_{3}=z_{2}^{2}$ 将第一象限映成上半平面;最后,通过分式线性映射 $w=\frac{z_{3}-i}{z_{3}+i}$ 将上半平面映成单位圆内部(图6-4).因此,所求的映射为

$$
w = \frac {\left(\frac {z ^ {2} + 1}{z ^ {2} - 1}\right) ^ {2} - i}{\left(\frac {z ^ {2} + 1}{z ^ {2} - 1}\right) ^ {2} + i} = \frac {(z ^ {2} + 1) ^ {2} - i (z ^ {2} - 1) ^ {2}}{(z ^ {2} + 1) ^ {2} + i (z ^ {2} - 1) ^ {2}}
$$

【例5】求把 $z$ 平面上的区域 $D = \{z:|z| < 1,|z + \sqrt{3}| > 2\}$ 映为 $\omega$ 平面上的单位圆的一个保角映射.

解题分析 注意本题只需求出满足题目要求的某个保角映射,而不是求把 D 映为 $\left|w\right|<1$ 的所有保角映射.

解题过程 由 $|z| = 1$ 有 $|x + iy| = 1$ ，从而有 $x^{2} + y^{2} = 1$ ，关于 $x$ 求导，得

$$
2 x + 2 y y ^ {\prime} = 0
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/d48bd4e9bb4aa0ab891ee7e290451081ea8255a375b22fc1312ea059118fcbd9.jpg)



图6-4


故

$$
k _ {1} = y ^ {\prime} = - x / y \mid_ {(0, 1)} = 0
$$

同理，由 $|z + \sqrt{3}| = 2$ 有 $k_{2} = -\sqrt{3}$ ，于是

$$
\mathrm{tg} a = \frac {k _ {2} - k _ {1}}{1 + k _ {1} k _ {2}} = \frac {- \sqrt {3} - 0}{1 + 0 \cdot (- \sqrt {3})} = - \sqrt {3}
$$

所

$$
\text { 以 } a = - \pi / 3
$$

即 $D$ 是在 $z = -i, i$ 处张角为 $\pi / 3$ 的月牙形区域．利用

$$
\zeta = \frac {z - i}{z + i}
$$

能把 $D$ 映为 $\zeta$ 平面上开度为 $\pi /3$ 的顶点在原点的角域．适当旋转后可使此角域以正实轴为一边，另一边在第一象限内．利用幂函数可使它变为上半平面．最后把上半平面变到单位圆，把各个映射顺次复合，即得待求之映射（如图6-5所示）．最后有

$$
\begin{array}{r l} w & = \frac {\eta - i}{\eta + i} = \frac {\zeta^ {3} - i}{\zeta^ {3} + i} = \frac {\mathrm{e} ^ {\mathrm{i} \frac {5}{2} \pi} \zeta^ {3} - i}{\mathrm{e} ^ {\mathrm{i} \frac {5}{2} \pi} \zeta^ {3} + i} = \frac {\zeta^ {3} - 1}{\zeta^ {3} + 1} \\ & = \frac {\left(\frac {z - i}{z + i}\right) ^ {3} - 1}{\left(\frac {z - i}{z + i}\right) ^ {3} + 1} = \frac {(z - i) ^ {3} - (z + i) ^ {3}}{(z - i) ^ {3} + (z + i) ^ {3}} \end{array}
$$

## 此类题的解不是唯一的,还可从不同角度得到不同答案.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/89892435650e0ac0c5aa583fb9b4a64a29c4c6da3545c36a130b9fdc3442dac2.jpg)



图6-5


## 历年考研真题评析

【题1】求一个共形映射 $w = f(z)$ ，它把 $z$ 平面上的区域 $D$ ： $\left\{ \begin{array}{l} \frac{1}{2} + 1 < 2 \\ \frac{1}{2} - 3 < 2\sqrt{3} \end{array} \right.$ 映射为 $w$ 平面的上半平面。（吉林大学2005年）

解题分析 本题的解法是一种比较通用的解法, 先把区域 D 映射为角形域, 再射到第 I 象限, 最后映射到上半平面.

解题过程 圆周 $\left|z+1\right|=2$ 与圆周 $\left|z-3\right|=2\sqrt{3}$ 的交点是 $z_{1}=-\sqrt{3}i$ 和 $z_{2}=\sqrt{3}i$ ，因此分式线性映射

$$
w _ {1} = \frac {z + \sqrt {3} i}{z - \sqrt {3} i}
$$

$$
\left(w _ {1} (- \sqrt {3} i) = 0, w _ {1} (1) = \frac {- 1 + \sqrt {3} i}{2}, w _ {1} (\sqrt {3} i) = \infty\right)
$$

把区域 $D$ 共形映射为 $\omega_{1}$ 平面的角形域：

$$
\frac {2}{3} \pi <   \arg w _ {1} <   \frac {7}{6} \pi
$$

设

$$
w _ {2} = \mathrm{e} ^ {- \frac {2}{3} \pi i} w _ {1}
$$

$w_{2}$ 又将角形域 $\frac{2}{3}\pi < \arg w_{1} < \frac{7}{6}\pi$ 映射为第 I 象限：0 < $\arg w_{2} < \frac{\pi}{2}$ ，再将第 I 象限 $0 < \arg w_{2} < \frac{\pi}{2}$ 映射为上半平面 $0 < \arg w < \pi$ ，从而

$$
w = w _ {2} ^ {2} = \left(\mathrm{e} ^ {- \frac {2}{3} \pi \mathrm{i}} \mathrm{w} _ {1}\right) ^ {2} = e ^ {- \frac {4}{3} \pi i} \left(\frac {z + \sqrt {3} i}{z - \sqrt {3} i}\right) ^ {2}
$$

即为所求的一个共形映射,如图 6-6.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/75615b20cc4342b048c721d615a1da7694d5e56b2aa7ef0c1847d7483d13ab0f.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/1e1032915116962d8f848ec3d8fc6a48daf9f137641a8db85f42942016159f15.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/36c5aa22a4deb18cf4a7f92a1615ac0345f69511f45ba5363cd3b642b3cafe38.jpg)



图6-6


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/e02c7a18e0ef5a59e4ec23c048d856efefe97197e91b88520d80ef903b76372c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/eabed9f6b78b92eb803025a130963649a8e286475f65bf2de8707a99b500a80b.jpg)


【题 2】求一单叶共形映射 $w=f(z)$ ，将圆盘 $|z|<1$ 变为角形域 $\frac{\pi}{3}<argw<\frac{2}{3}\pi.$ （浙江大学 2005 年）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/7c083107d275550c678cfabccfebaadfcabe2e31a7214a9eb975e7b2823837a0.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/ad4ddd6ce9c1da48d7a7e442d2b6cc51bb2ac21b9af94890f6c0f1604e90e3cf.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/4d1ec09d762809857cd9c0d18049caad663b811458bb2733cecce871b42af533.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/e7c63171ed120c9eda61f9d665c372008dffdc3a0984c653086162c80b44be82.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/6674da29d556f6eb1a43aed1c0f148f586c4777ff3fc5399fae7c1c1a396b112.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/57d6ef8bfc6697184b00c9e6aae56f3d4b0afb0140c88d2a576a445a433ed1c7.jpg)



图6-7


解题分析 本题的解法是先把单位圆映射到左半平面,再映射到上半平面,继而映射到第Ⅰ象限,最后映射到角形域.

解题过程 如图 6-7 所示.

【题3】试作一单叶解析函数 $w = f(z)$ ，把 $|z| < 1$ 映射成 $|w| < 1$ 

并且使 $f(0)=\frac{1}{2}, f'(0)>0.$ (东北大学 2005 年)

解题分析 这里提供以下两种方法供参考,请体会它们的不同思路.

解题过程 解法1 分式线性映射

$$
w = \mathrm{e} ^ {\mathrm{i} \theta} \frac {z - \alpha}{1 - \alpha z}
$$

将单位圆 $|z| < 1$ 映射成单位圆 $|w| < 1$ ，因为 $f(0) = \frac{1}{2}$ 

所以

$$
\frac {1}{2} = - \alpha \mathrm{e} ^ {\mathrm{i} \theta}\tag{①}
$$

又 $f^{\prime}(0) > 0$ ，所以

$$
\mathrm{e} ^ {\mathrm{i} \theta} (1 - | \alpha | ^ {2}) > 0\tag{②}
$$

由式②得, $\theta=2k\pi$ ,将 $\theta=2k\pi$ 代入式①: $\alpha=-\frac{1}{2}$ 

故

$$
w = \frac {z + \frac {1}{2}}{1 + \frac {1}{2} z} = \frac {2 z + 1}{2 + z}
$$

为所求的单叶解析函数.

解法2 先求出将 $|w| < 1$ 映射为 $|z| < 1$ 的分式线性映射 $z = f^{-1}(w)$ ，满足 $f^{-1}\left(\frac{1}{2}\right) = 0$ ，再求其逆映射 $w = f(z)$ .

因为

$$
f ^ {- 1} \left(\frac {1}{2}\right) = 0
$$

所以 $z=e^{i\theta}\frac{w-\frac{1}{2}}{1-\frac{1}{2}w}=e^{i\theta}\frac{2w-1}{2-w}, w=\frac{1+2ze^{-i\theta}}{2+ze^{-i\theta}},$ 

$$
w ^ {\prime} (0) = \frac {3}{4} \mathrm{e} ^ {- \mathrm{i} \theta} > 0
$$

$$
\theta = 2 k \pi \quad (k = 0, \pm 1, \pm 2, \dots)
$$

故 $w=\frac{1+2z}{2+z}$ 为所求的单叶解析函数.

【题4】设在 $|z| < 1$ 内， $f(z)$ 解析，并且 $|f(z)| < 1$ ，但 $f(\alpha) = 0$ ，其中 $|\alpha| < 1$ . 证明：在 $|z| < 1$ 内，有不等式

$$
| f (z) | \leqslant \left| \frac {z - \alpha}{1 - \overline {{\alpha}} z} \right|
$$

(东北大学 2005 年)

分析 分式线性映射 $w=\frac{z-\alpha}{1-\alpha z}$ 在 $|z|<1$ 内解析，且将 $|z|<1$ 共形映射成 $|w|<1$ ，且 $w(\alpha)=0$ 。其反函数 $z=\varphi^{-1}(w)$ 在 $|w|<1$ 内解析，将 $|w|<1$ 共形映射成 $|z|<1$ ，且 $\varphi^{-1}(0)=\alpha$ 。

证明 作复合函数 $\varphi(w) = f[\varphi^{-1}(w)]$ ，则 $\varphi(w)$ 在 $|w| < 1$ 内解析，且 $\varphi(0) = f(\alpha) = 0$ 

$$
\mid \varphi (w) \mid = \mid f (\varphi^ {- 1} (w)) \mid = \mid f (z) \mid <   1
$$

故 $\varphi(w)$ 满足施瓦兹引理的条件,由该引理得

$$
| \varphi (w) | \leqslant | w | \quad (| w | <   1)
$$

即

$$
| f (z) | \leqslant \left| \frac {z - \alpha}{1 - \bar {\alpha} z} \right| \quad (| z | <   1)
$$

施瓦兹引理 如果函数 $f(z)$ 在单位圆 $|z|<1$ 内解析，并且满足条件 $f(0)=0, |f(z)|<1 (|z|<1)$ ，则在单位圆 $|z|<1$ 内恒有 $|f(z)|\leqslant|z|$ 。且有 $|f'(0)|\leqslant1$ 。

## 课后习题全解

○1. 求 $w = z^{2}$ 在 z = i 处的伸缩率和旋转角. 问: $w = z^{2}$ 将经过点 z = i 且平行于实轴正向的曲线的切线方向映射成 w 平面上哪一个方向? 并作图.

解 因为 $w' = 2z, w' \bigg|_{z=i} = 2i$ 

所以伸缩率 $|\omega'(i)| = |2i| = 2$ 

旋转角(即转动角) $\mathrm{Argw}^{\prime}(i)=\mathrm{Arg}(2i)=\frac{\pi}{2}$ 

因为 $w=z^{2}$ 且 $z_{0}=i$ 

所以 $w(i) = -1$ ，并由旋转角意义可知：

过 z=i 且平行于实轴正向的曲线的切线方向 $\xrightarrow{w=z^{2}}$ 过 u=-1 平行于虚轴的正向，如图 6-8.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/279764ab28e44c3679246ba86a0648772804d8576b8d779294a8ba1c01b27d0b.jpg)



图6-8


☐2. 一个解析函数所构成的映射在什么条件下具有伸缩率和旋转角的不变性？映射 $w = z^{2}$ 在 z 平面上每一点都具有这个性质吗？分析 映射的伸缩率与旋转角的不变性，以及具备这些性质的区域.

解 1)由第六章 §1 节定理 1 知条件为:该解析函数的导数不等于 0;

2) 因为 $w = z^{2}$ 所以 $w' = 2z$ 

由使 $w' \bigg|_{z=0}=2z \bigg|_{z=0}=0$ 的点不具有该性质可得：

$w=z^{2}$ 在 $z\neq0$ 处具有伸缩率与旋转角的不变性.

○3. 设 $w = f(z)$ 在 $z_{0}$ 解析，且 $f'(z_{0}) \neq 0$ . 为什么说：曲线 C 经过映射 $w = f(z)$ 后在 $z_{0}$ 的转动角与伸缩率跟曲线 C 的形状和方向无关？

解 因为曲线 C 经过映射 $w = f(z)$ 后在 $z_{0}$ 的转动角和伸缩率分别为 $\operatorname{Arg}(f'(z_{0}))$ 、 $|f'(z_{0})|$ ，只与 $w = f(z)$ 有关，所以与经过 $z_{0}$ 的曲线 C 的形状及方向无关.

④4. 在映射 $w = iz$ 下, 下列图形映射成什么图形?

1) 以 $z_{1} = i, z_{2} = -1, z_{3} = 1$ 为顶点的三角形；

2) 圆域 $|z - 1| \leqslant 1$ .

分析 图形在已知映射下映射成什么样的新图形,还是考查伸缩

## 率与旋转问题.

解 1) 分别将 $z_{1} = i, z_{2} = -1, z_{3} = 1$ 代入 $w = iz$ 得

$$
w _ {1} = - 1, w _ {2} = - i, w _ {3} = i
$$

因为 $w' = i \neq 0, |w'| = |i| = 1$ 

所以 $w = iz$ 是整个复平面上的分式线性共形映射，具有保角性及保伸缩性， $|w| = |iz| = |z|$ ， $\mathrm{Arg}w = \mathrm{Arg}z + \frac{\pi}{2}$ ，辐角增加 $\frac{\pi}{2}$ .

直线上的无穷远点会被映射成无穷远点.

$w = iz$ 将直线映射为直线.

映射成的图形是以 $w_{1} = -1, w_{2} = -i, w_{3} = i$ 为顶点的三角形. 如图 6-9(a).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/b417de8c528c95db3016858c28d7647e70ff491d2c5a51888db64002c0ef5cdd.jpg)



图6-9(a)


2) 设 $z = x + iy, w = u + iv$ , 则 $w = iz$ 

即

$$
u + i v = i (x + i y)
$$

$$
u + i v = - y + i x
$$

所以

$$
u = - y, v = x
$$

$|z-1|\leqslant1$ 即 $(x-1)^{2}+y^{2}\leqslant1\xrightarrow{w=iz}u^{2}+(v-1)^{2}\leqslant1$ 

即

$$
| w - i | \leqslant 1
$$

映射成如图 6—9(b).

○5. 证明: 映射 $w = z + \frac{1}{z}$ 把圆周 $|z| = c$ 映射成椭圆：

$$
u = \left(c + \frac {1}{c}\right) \cos \theta , v = \left(c - \frac {1}{c}\right) \sin \theta .
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/c8c34e6cce7878e34216555d5c77fa9cded39911bdbe93a7245c3c836550ebe0.jpg)



图6-9(b)


证明 $|z| = c \Rightarrow z = ce^{i\theta} = c(\cos \theta + i\sin \theta)$ 

则

$$
\begin{array}{r l} \frac {1}{z} & = \frac {1}{c} \mathrm{e} ^ {- i \theta} = \frac {1}{c} [ \cos (- \theta) + \mathrm{i} \sin (- \theta) ] \\ & = \frac {1}{c} (\cos \theta - \mathrm{i} \sin \theta) \end{array}
$$

设 $w = u + iv$ ，则

$$
\begin{array}{r l} w & = z + \frac {1}{z} = c (\cos \theta + \mathrm{i} \sin \theta) + \frac {1}{c} (\cos \theta - \mathrm{i} \sin \theta) \\ & = \left(c + \frac {1}{c}\right) \cos \theta + i \left(c - \frac {1}{c}\right) \sin \theta \end{array}
$$

所以 $u=\left(c+\frac{1}{c}\right)\cos\theta,v=\left(c-\frac{1}{c}\right)\sin\theta$ 得证.

6. 证明: 在映射 $w = e^{iz}$ 下, 互相正交的直线族 $\mathrm{Re}(z) = c_{1}$ 与 $\mathrm{Im}(z) = c_{2}$ 依次映射成互相正交的直线族 $v = utgc_{1}$ 与圆族 $u^{2} + v^{2} = e^{-2c_{2}}$ .

分析 图形在已知映射下映射成什么样的新图形,还是考查率与旋转问题.

证明 设 $z = x + iy, w = u + iv$ 

由 $\operatorname{Re}(z) = c_1$ 可得

$$
w = u + i v = \mathrm{e} ^ {i (c _ {1} + i y)} = \mathrm{e} ^ {- y} (\cos c _ {1} + \mathrm{i} \sin c _ {1})
$$

则

$$
u = \mathrm{e} ^ {- y} \cos c _ {1}, v = \mathrm{e} ^ {- y} \sin c _ {1}
$$

得

$v=utgc_{1}$ 为一直线族

由 $\operatorname{Im}(z) = c_2$ 得

$$
w = u + i v = \mathrm{e} ^ {i z} = \mathrm{e} ^ {i (x + i c _ {2})} = \mathrm{e} ^ {- c _ {2}} (\cos x + \mathrm{i} \sin x)
$$

得

$$
u = \mathrm{e} ^ {- c _ {2}} \cos x, v = \mathrm{e} ^ {- c _ {2}} \sin x
$$

$u^{2}+v^{2}=(\mathrm{e}^{-c_{2}})^{2}=\mathrm{e}^{-2c_{2}}$ ，为一圆族.

因为 $w' = i e^{iz} \neq 0$ 且 $w = e^{iz}$ 为解析函数，故 $w = e^{iz}$ 是共形映射，有保角性.

已知 $\mathrm{Re}(z)=c_{1}$ 与 $\mathrm{Im}(z)=c_{2}$ 相互正交，故 $v=utgc_{1}$ 与 $u^{2}+v^{2}=e^{-2c_{2}}$ 也相互正交.

◎7. 映射 $w=z^{2}$ 把上半个圆域： $|z|<R, \operatorname{Im}(z)>0$ 映射成什么？
分析 图形在已知映射下映射成什么样的新图形, 还是考查伸缩率与旋转问题.

解 上半个圆域： $|z| < R, \operatorname{Im}(z) > 0$ 

设 $w=re^{i\varphi}$ ，则当 z 在圆周上时， $w=z^{2}=R^{2}e^{i2\theta}$ 

故 $r = R^2$ ， $\varphi = 2\theta \Rightarrow 0 <   \varphi <  2\pi$ 

即 $w = z^{2}$ 把上半个圆域映射成圆心在原点，半径为 $R^{2}$ ，且沿由 0 到 $R^{2}$ 的半径有割痕的圆域，见图 6-10.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/bb9448bd5e67109405cec3c5a175344aba30a6cf3cc389809362b5902f977465.jpg)



图6-10


○8. 下列区域在指定的映射下映射成什么？

1) $\mathrm{Re}(z)>0, w=i z+i;$ 

2) $\mathrm{Im}(z)>0, w=(1+i)z;$ 

3) $0 < \operatorname{Im}(z) < \frac{1}{2}, w = \frac{1}{z}$ ; 

4) $\operatorname{Re}(z) > 1, \operatorname{Im}(z) > 0, w = \frac{1}{z}$ ; 

5) $\operatorname{Re}(z) > 0, 0 < \operatorname{Im}(z) < 1, w = \frac{i}{z}$ . 

解 设 $z = x + iy, w = u + iv$ 

1) 由 $w = u + iv = iz + i = i(x + iy) + i = -y + i(1 + x)$ 

知

$$
\left\{ \begin{array}{l} u = - y \\ v = x + 1 \end{array} \right.
$$

$$
\operatorname{Re} (z) = x > 0
$$

$$
v = x + 1 > 1
$$

即

$$
\operatorname{Im} (w) > 1
$$

## 2) 映射成图 6-11(a).

由 $w = u + iv = (1 + i)z = (1 + i)(x + iy)$ $=(x - y) + i(x + y)$ 

知

$$
\left\{ \begin{array}{l} u = x - y \\ v = x + y \end{array} \right.
$$

故

$$
\left\{ \begin{array}{l} x = \frac {u + v}{2} \\ y = \frac {v - u}{2} \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/40b04b7c4d17497899a722f1ef2073ca29d2c0be4cd400b374b10dd460f830e5.jpg)



图6-11(a)


因为 $\mathrm{Im}(z)=y>0$ ，所以 $\frac{v-u}{2}>0$ 即 v>u， $\mathrm{Im}(w)>\mathrm{Re}(w)$ ，映射成图 6-11(b).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/02cc7abc6d2e4468e895f12b1b22e3c1f71bad0af182f4735cd513316a8c39c9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/ad1707b6632316ee36249ed6c9319bc572105ee7a84e4d4d3552b7b51f219f00.jpg)



图6-11(b)


3) 由 $z = \frac{1}{w} = \frac{1}{u + iv} = \frac{u - iv}{u^2 + v^2} = x + iy$ 知

$$
x = \frac {u}{u ^ {2} + v ^ {2}}, y = \frac {- v}{u ^ {2} + v ^ {2}}
$$

因为 $0 < \mathrm{Im}(z) < \frac{1}{2}$ ，所以 $0 < \frac{-v}{u^{2} + v^{2}} < \frac{1}{2}$ 

由 $\frac{-v}{u^2 + v^2} > 0 \Rightarrow v < 0$ 即 $\operatorname{Im}(w) < 0$ 

由 $\frac{-v}{u^2 + v^2} < \frac{1}{2} \Rightarrow u^2 + v^2 + 2v > 0$ 

即 $u^2 + (v + 1)^2 > 1$ （以 $(0, -1)$ 为圆心，1为半径的圆的外部，且 $\operatorname{Im}(w) < 0$ ）

即 $|w + i| > 1$ 且 $\operatorname{Im}(w) < 0$ 

映射成图 6-11(c).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/7aa3cad6b5bdb366493027bc5cbdcecf541e00eb1ad961dc860549ec0eca33ff.jpg)



图6-11(c)


4) 由 $z = x + iy = \frac{1}{w} = \frac{1}{u + iv} = \frac{u - iv}{u^2 + v^2}$ 知

$$
x = \frac {u}{u ^ {2} + v ^ {2}}, y = \frac {- v}{u ^ {2} + v ^ {2}}
$$

因为 $\operatorname{Re}(z) > 1, \operatorname{Im}(z) > 0$ 

所以 $\left\{ \begin{array}{l} \frac{u}{u^2 + v^2} > 1 \\ \frac{-v}{u^2 + v^2} > 0 \end{array} \right. \Rightarrow \left\{ \begin{array}{l} \left(u - \frac{1}{2}\right)^2 + v^2 < \left(\frac{1}{2}\right)^2 \\ v < 0 \end{array} \right.$ 

即 $|w - \frac{1}{2}| < \frac{1}{2}$ 且 $\operatorname{Im}(w) < 0$ 

映射成图 6-11(d).

5) 由 $z = x + iy = \frac{i}{w} = \frac{i}{u + iv} = \frac{v + iu}{u^2 + v^2}$ 知，

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/6645d7bd1b0fd3b9836029d41489dda4ff9cbea72aff4a4e079f659624b50fa9.jpg)



图6-11(d)


$$
x = \frac {v}{u ^ {2} + v ^ {2}}, y = \frac {u}{u ^ {2} + v ^ {2}}
$$

因为 $\mathrm{Re}(z)>0,0<\mathrm{Im}(z)<1$ 

所以 $\left\{ \begin{array}{l} \frac{v}{u^2 + v^2} > 0 \\ 0 < \frac{u}{u^2 + v^2} < 1 \end{array} \right. \Rightarrow \left\{ \begin{array}{l} u > 0 \\ v > 0 \\ \left(u - \frac{1}{2}\right)^2 + v^2 > \left(\frac{1}{2}\right)^2 \end{array} \right.$ 

即 $\left|w - \frac{1}{2}\right| > \frac{1}{2}$ , 且 $\left\{ \begin{array}{l} \mathrm{Im}(w) > 0 \\ \mathrm{Re}(w) > 0 \end{array} \right.$ 

映射成图 6-11(e).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/ab607f28641d16716b9223a540c1366adace27215366c08e8a47e7f891127e4a.jpg)



图6-11(e)


⑨. 如果分式线性映射 $w = \frac{az + b}{cz + d}$ 将上半平面 $\operatorname{Im}(z) > 0$ ，(1) 映射成上半平面 $\operatorname{Im}(w) > 0$ ; (2) 映射成下半平面 $\operatorname{Im}(w) < 0$ ，那么它的系数满足什么条件？

分析 已知两图形,求它们之间的映射,可以分情况考虑.

解 对 $w = \frac{az + b}{cz + d}$ , 取 $z_{k} \in R$ , 即实轴上的点, $a, b, c, d$ 均为实数时,

$w_{k}=\frac{az_{k}+b}{cz_{k}+d}$ 也为实数，故w必将实轴仍映射为实轴.

$$
w ^ {\prime} = \frac {a d - b c}{(c z + d) ^ {2}}
$$

1) 当 $ad - bc > 0$ ，即 $w' > 0 (a, b, c, d$ 均为实数， $z$ 也在实轴上变）时，取 $z_k$ 沿着增大的方向走时， $w_k$ 也沿着增大的方向走，由于在前进方向左侧的区域始终在前进的方向左侧。 $w$ 将 $\operatorname{Im}(z) > 0$ 映射成 $\operatorname{Im}(w) > 0$ ，如图6-12(a).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/5f28fbfb53ed0284dd8b88316c5c30dead3277d45c7a3f87c5eacf4ff1d89f89.jpg)



图6-12(a)


2) 当 $ad - bc < 0$ 即 $w' < 0 (a, b, c, d$ 均为实数， $z$ 也在实轴上变)时取 $z_k$ 沿增大方向走时， $w_k$ 沿减小方向走，由于在前进方向左侧的区域始终在前进方向的左侧，且实轴经 $w = \frac{az + b}{cz + d}$ 映射后，前进方向变反（即与 $u$ 轴反向）.

故 w 将 $\mathrm{Im}(z)>0$ ，映射成 $\mathrm{Im}(z)<0$ ，如图 6-12(b).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/b5b465bb37882fc04e1e3783603cb5f866f16f053e2cd6daf3b4e27210d1a697.jpg)



图6-12(b)


◎10. 如果分式线性映射 $w=\frac{az+b}{cz+d}$ 能将 z 平面上的某条直线映射成 w 平面上的单位圆, 那么它的系数应满足什么条件?
分析 已知两图形, 求它们之间的映射, 可以分情况考虑.

解 如果 $w = \frac{az + b}{cz + d}$ 将直线映射成单位圆, 则直线上的 $z = \infty$ 点必被映射到单位圆 $|w| = 1$ 上, 故将 $z = \infty$ 代入 $|w| = \left|\frac{az + b}{cz + d}\right|$ 有

$|w|_{z=\infty}=\left|\frac{a+\frac{b}{z}}{c+\frac{d}{z}}\right|_{z=\infty}=|\frac{a}{c}|=1$ ，即 $|a|=|c|$ 

而 $wi'=\frac{ad-bc}{(cz+d)^{2}}\neq0$ 即 $ad-bc\neq0$ 

所以条件为 $|a| = |c|$ 且 $ad - bc \neq 0$ 

○11. 试证: 对任何一个分式线性映射 $w=\frac{az+b}{cz+d}$ 都可以认为 ad-bc =1.

证明 在 $w = \frac{az + b}{cz + d}$ 中由于 $ad - bc \neq 0$ 故可变为

$$
w = \frac {\frac {a}{(a d - b c) ^ {\frac {1}{2}}} z + \frac {b}{(a d - b c) ^ {\frac {1}{2}}}}{\frac {c}{(a d - b c) ^ {\frac {1}{2}}} z + \frac {d}{(a d - b c) ^ {\frac {1}{2}}}}\tag{①}
$$

式①与原式是等价的. 设 $w = \frac{a'z + b'}{c'z + d'}$ 

② 

在式②中 $a'd'-b'c'=\frac{ad}{ad-bc}-\frac{bc}{ad-bc}=1$ 

故对任何一个分式线性映射 $\omega=\frac{az+b}{cz+d}$ 都可认为

$$
a d - b c = 1
$$

◎12. 试求将 $|z| < 1$ 映射成 $|w - 1| < 1$ 的分式线性映射.

分析 已知两图形,求它们之间的映射,可以分情况考虑.

解 由教材 P204 例 4 知, 将 $|z| < 1$ 映射成 $|\omega| < 1$ 的分式线性映

射的表式为

$$
w _ {1} = \mathrm{e} ^ {i \varphi} \left(\frac {z - \alpha}{1 - \bar {\alpha} z}\right), | \alpha | <   1
$$

$|w_{1}|<1$ 向右平移一个单位, 即得 $|w-1|<1$ , 如图 6-13.

即 $w = 1 + w_{1} = 1 + \mathrm{e}^{i\varphi}\left(\frac{z - \alpha}{1 - \overline{\alpha}z}\right),|\alpha| <   1$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/14bc2fba3b0dbf467ea73a259f10818f9ed9b83d70d4692df7a950e0a9bcb8e3.jpg)



图6-13


○13. 设 $w=e^{i\varphi}\left(\frac{z-\alpha}{1-\bar{\alpha}z}\right)$ ，试证： $\varphi=\arg w'(\alpha)$ .

证明 因为 $w' = \mathrm{e}^{i\varphi}\frac{(1 - \overline{\alpha}z) - (z - \alpha)(-\overline{\alpha})}{(1 - \overline{\alpha}z)^2} = \mathrm{e}^{i\varphi}\frac{1 - \overline{\alpha}\overline{\alpha}}{(1 - \overline{\alpha}z)^2}$ 

所以 $w'(\alpha)=\mathrm{e}^{i\varphi}\frac{1-\overline{\alpha\alpha}}{(1-\overline{\alpha\alpha})^{2}}=\mathrm{e}^{i\varphi}\frac{1}{1-\overline{\alpha\alpha}}$ 

由于 $1-\alpha\bar{\alpha}$ 是正实数，故 $\varphi=\arg w'(\alpha)$ .

◎14. 试求将圆域 $|z| < R$ 映射成圆域 $|w| < 1$ 的分式线性映射. 分析 已知两图形, 求它们之间的映射, 可以分情况考虑.

解 1) 先把 $|z| < R$ 映射成 $|\xi| < 1$ 作 $\xi = \frac{z}{R}$ , 因为 $|z| < R$ , 所以 $|\xi| < 1$ .

2) 再把 $|\xi| < 1$ 映射到 $|w| < 1$ 

$$
w = \mathrm{e} ^ {i \varphi} \left(\frac {\xi - \alpha}{1 - \overline {{\alpha}} \xi}\right) = \mathrm{e} ^ {i \varphi} \left(\frac {\frac {z}{R} - \alpha}{1 - \overline {{\alpha}} \frac {z}{R}}\right) = \mathrm{e} ^ {i \varphi} \left(\frac {z - R \alpha}{R - \overline {{\alpha}} z}\right), \quad | \alpha | <   1
$$

映射成图 6—14.

- 15. 求把上半平面 $\operatorname{Im}(z) > 0$ 映射成单位圆 $|w| < 1$ 的分式线性映射 $w = f(z)$ ，并满足条件：

1) $f(i)=0, f(-1)=1;$ 2) $f(i)=0, \operatorname{Arg} f'(i)=0;$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/befc7816302bf7e9a61eea60d9cc145f5c2f37dd7163f010ed3ee7aad2954e89.jpg)



图6-14


3) $f(1)=1,f(i)=\frac{1}{\sqrt{5}}.$ 

分析 先设分式线性映射的一般形式,再根据具体情况求解.

解 把上半平面 $\operatorname{Im}(z) > 0$ 映射成 $|w| < 1$ 的分式线性映射的一般形式为

$$
w = \mathrm{e} ^ {i \theta} \left(\frac {z - \lambda}{z - \bar {\lambda}}\right), \operatorname{Im} (\lambda) > 0, \theta \in R
$$

1) $f(i)=0,f(-1)=1$ 

因为 $f(i)=0$ 表示 $i\xrightarrow{w}0$ 即将 i 变换为 w 面上的原点，所以 $\lambda=i,\bar{\lambda}=-i$ 故 $w=e^{i\theta}\left(\frac{z-i}{z+i}\right)$ 

由 $f(-1)=1$ 可得

$$
1 = \mathrm{e} ^ {i \theta} \left(\frac {- 1 - i}{- 1 + i}\right) = \mathrm{e} ^ {i \theta} \frac {(- 1 - i) ^ {2}}{(- 1 + i) (- 1 - i)} = \mathrm{e} ^ {i \theta} \cdot \frac {2 i}{2} = \mathrm{e} ^ {i \theta} \cdot i
$$

故 $e^{i\theta}=-i=e^{i(-\frac{\pi}{2})}$ 所以 $w=-i\frac{z-i}{z+i}$ 

2) $f(i)=0,\mathrm{Arg}f'(i)=0$ 

因 $f(i)=0$ ，所以 $\lambda=i,\bar{\lambda}=-i$ 

所以

$$
w = \mathrm{e} ^ {i \theta} \left(\frac {z - i}{z + i}\right)
$$

则

$$
w ^ {\prime} = \mathrm{e} ^ {i \theta} \frac {(z + i) - (z - i)}{(z + i) ^ {2}} = \mathrm{e} ^ {i \theta} \frac {2 i}{(z + i) ^ {2}}
$$

故 $w^{\prime}(i) = \mathrm{e}^{\mathrm{i}\theta}\frac{2i}{(\mathrm{i} + \mathrm{i})^{2}} = \mathrm{e}^{\mathrm{i}\theta}\left(-\frac{i}{2}\right)$ 

$$
= \frac {1}{2} \mathrm{e} ^ {\mathrm{i} \theta} \cdot \mathrm{e} ^ {i} \left(^ {- \frac {\pi}{2}}\right) = \frac {1}{2} \mathrm{e} ^ {i} \left(^ {\theta - \frac {\pi}{2}}\right)
$$

因为 $\operatorname{Arg} f'(i) = 0$ 所以 $\theta - \frac{\pi}{2} = 0$ 

即

$$
\theta = \frac {\pi}{2}, \quad w = i \frac {z - i}{z + i}
$$

3) 设 $\lambda = x + iy$ 

由 $f(1) = 1, f(i) = \frac{1}{\sqrt{5}}$ 可得

$$
\left\{ \begin{array}{l} 1 = \mathrm{e} ^ {i \theta} \left(\frac {1 - \lambda}{1 - \bar {\lambda}}\right) \\ \frac {1}{\sqrt {5}} = \mathrm{e} ^ {i \theta} \left(\frac {i - \lambda}{i - \bar {\lambda}}\right) \end{array} \right.\tag{①}
$$

② 

① ÷ ② 得 $\sqrt{5} = \left(\frac{1 - \lambda}{1 - \bar{\lambda}}\right)\left(\frac{i - \bar{\lambda}}{i - \lambda}\right)$ $= \left(\frac{1 - x - iy}{1 - x + iy}\right)\left(\frac{i - x + iy}{i - x - iy}\right)$ 

③ 

整理 ③ 得

$$
\left\{ \begin{array}{l} \sqrt {5} (x ^ {2} + y ^ {2} - x - y) = x ^ {2} + y ^ {2} - x + y \\ \sqrt {5} (1 - y - x) = 1 + y - x \end{array} \right.\tag{④}
$$

⑤ 

由 ④⑤ 相减得 $x^{2} + y^{2} - 1 = 0$ 

即 $x^{2} + y^{2} = 1$ 

⑥ 

由 ⑤⑥ 得 $\left\{ \begin{array}{l} x = 1 \\ y = 0 \end{array} \right.$ (舍去, 因 $w = e^{i\theta}$ 不合题意) 及 $\left\{ \begin{array}{l} y = \frac{2}{3} \\ x = -\frac{\sqrt{5}}{3} \end{array} \right.$ 将 $x, y$ 值代入 ① 得 $e^{i\theta} = \frac{\sqrt{5} + 2i}{3}$ 所以 $w = \frac{\sqrt{5} + 2i}{3} \left[ \frac{z + \frac{\sqrt{5}}{3} - \frac{2}{3}i}{z + \frac{\sqrt{5}}{3} + \frac{2}{3}i} \right] = \frac{3z + (\sqrt{5} - 2i)}{(\sqrt{5} - 2i)z + 3}$ 

## 小结 掌握这类给出附加条件的求分式线性映射的方法.

● 16. 求把单位圆映射成单位圆的分式线性映射，并满足条件：

1) $f\left(\frac{1}{2}\right)=0,f(-1)=1;$ 

2) $f\left(\frac{1}{2}\right) = 0, \arg f'\left(\frac{1}{2}\right) = \frac{\pi}{2};$ 

3) $f\left(\frac{1}{2}\right) = 0, \arg f'\left(\frac{1}{2}\right) = 0;$ 

4) $f(a)=a$ , $\operatorname{Arg}f'(a)=\varphi.$ 

## 分析 先设分式线性映射的基本形式,再由具体要求求解.

解 将 $|z| < 1$ 映射成 $|\omega| < 1$ 的映射的一般形式：

$$
w = \mathrm{e} ^ {i \varphi} \left(\frac {z - \alpha}{1 - \bar {\alpha} z}\right), (| \alpha | <   1, \varphi \in R)
$$

1) 由 $f\left(\frac{1}{2}\right) = 0$ 知, 所求映射将 $|z| < 1$ 内的点 $z = \frac{1}{2}$ 映射成 $|w| < 1$ 的中心, 可得 $\alpha = \frac{1}{2}$ 

所以

$$
w = \mathrm{e} ^ {i \varphi} \left(\frac {z - \frac {1}{2}}{1 - \frac {1}{2} z}\right) = \mathrm{e} ^ {i \varphi} \left(\frac {2 z - 1}{2 - z}\right)
$$

由此并结合 $f(-1)=1$ 得

所以

$$
\begin{array}{c} \mathrm{e} ^ {i \varphi} \left[ \frac {- 2 - 1}{2 - (- 1)} \right] = 1 \\ \mathrm{e} ^ {i \varphi} = - 1 \end{array}
$$

即

$$
\varphi = \pi
$$

所以

$$
w = - \frac {2 z - 1}{2 - z} = \frac {2 z - 1}{z - 2}
$$

2) 由 $f\left(\frac{1}{2}\right) = 0$ 知, 所求映射将 $|z| < 1$ 内的点 $z = \frac{1}{2}$ 映射成 $|w| < 1$ 的中心

所以

$$
w = \mathrm{e} ^ {i \varphi} \left[ \frac {z - \frac {1}{2}}{1 - \frac {1}{2} z} \right] = \mathrm{e} ^ {i \varphi} \left(\frac {2 z - 1}{2 - z}\right)
$$

由此并结合 $\arg f^{\prime}\left(\frac{1}{2}\right) = \frac{\pi}{2}$ 得

$$
\begin{array}{r l} w ^ {\prime} \left(\frac {1}{2}\right) & = \mathrm{e} ^ {i \varphi} \frac {2 (2 - z) + (2 z - 1)}{(2 - z) ^ {2}} \Bigg | _ {z = \frac {1}{2}} \\ & = \frac {4}{3} \mathrm{e} ^ {i \varphi} \Rightarrow \arg w ^ {\prime} \left(\frac {1}{2}\right) = \arg (\mathrm{e} ^ {i \varphi}) = \varphi \end{array}
$$

所以

$$
\varphi = \frac {\pi}{2}
$$

$$
w = \mathrm{e} ^ {i \frac {\pi}{2}} \left(\frac {2 z - 1}{2 - z}\right) = i \frac {2 z - 1}{2 - z}
$$

3）由2）可知 $\arg w^{\prime}\left(\frac{1}{2}\right) = \arg (\mathrm{e}^{i\varphi}) = \varphi = 0$ 所以 $w = \mathrm{e}^{0}\left(\frac{2z - 1}{2 - z}\right) = \frac{2z - 1}{2 - z}$ 

4）将大问题化解为两个易于解决的小问题：

$1^{\circ}$ 先将 $|z| < 1$ 映射到 $|\xi| < 1$ ，并使 $\xi(a) = 0, \operatorname{Arg} \xi'(a) = \varphi$ ; $2^{\circ}$ 再将 $|w| < 1$ 映射到 $|\xi| < 1$ ，并使 $\xi(a) = 0, \operatorname{Arg} \xi'(a) = 0$ .

由于分式线性映射的逆存在，且也为分式线性映射，设 $\xi = f_{1}(z) = f_{2}(w)$ ，记 $f_{2}^{-1} = f$ ，则从 $|\xi| < 1$ 到 $|w| < 1$ 的映射为 $w = f(\xi)$ ，故 $w = f[f_{1}(z)]$ .

$w = f(\xi)$ 将 $|\xi| < 1$ 内的 $\xi = 0$ 映射到 $|w| < 1$ 内的 $w = a$ ，由于 $w \to \xi$ 在 $a$ 点的旋转角为0，故从 $\xi \to w$ ，在0点的旋转角也为0，则

$$
\begin{array}{r l} \operatorname{Arg} w ^ {\prime} (a) & = \operatorname{Arg} f ^ {\prime} (\xi_ {0} = 0) + \operatorname{Arg} \xi^ {\prime} (z _ {0} = a) \\ & = 0 + \varphi = \varphi \end{array}
$$

这样以 $|\xi| < 1$ 为中介，建立起满足题意从 $|z| < 1$ 到 $|w| < 1$ 的映射 $w$ .

① 求将 $|z| < 1$ 映到 $|\xi| < 1$ ，并使 $\xi(a) = 0, \operatorname{Arg} \xi'(a) = \varphi$ 的映射 $\xi = f_1(z)$ ，由3）可知， $\xi = \mathrm{e}^{i\varphi} \left( \frac{z - a}{1 - \overline{az}} \right)$ 

② 求将 $|w| < 1$ 映到 $|\xi| < 1$ , 并使 $\xi(a) = 0, \operatorname{Arg} \xi'(a)$ 

$= 0$ 的映射

$$
\xi = f _ {2} (w)
$$

由2）可知

$$
\xi = \frac {w - a}{1 - \overline {{a}} w}
$$

故由 $1^{\circ}, 2^{\circ}$ 得 $\frac{w - a}{1 - \overline{a}w} = \mathrm{e}^{i\varphi}\left(\frac{z - a}{1 - \overline{a}z}\right)$ 且 $|a| < 1$ 

见图6-15.

小结 主要掌握此类题目的方法步骤.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/a498781306a4156aa96bdc81a1ad03cbbe113ef0286d68b633cd95559a952348.jpg)



图6-15


☐17. 把点 z = 1, i, -i 分别映射成点 w = 1, 0, -1 的分式线性映射把单位圆 $\left| z \right| < 1$ 映射成什么? 并求出这个映射.

分析 已知两图，求出分式线性映射后，再分析此映射会把 $|z| < 1$ 映射成什么.

解 将 $\left\{ \begin{array}{l} z_{1} = 1 \\ w_{1} = 1 \end{array} \right.$ $\left\{ \begin{array}{l} z_{2} = i \\ w_{2} = 0 \end{array} \right.$ $\left\{ \begin{array}{l} z_{3} = -i \\ w_{3} = -1 \end{array} \right.$ 代入

$$
\frac {w - w _ {1}}{w - w _ {2}} \cdot \frac {w _ {3} - w _ {2}}{w _ {3} - w _ {1}} = \frac {z - z _ {1}}{z - z _ {2}} \cdot \frac {z _ {3} - z _ {2}}{z _ {3} - z _ {1}}
$$

得

$$
\frac {w - 1}{w - 0} \cdot \frac {- 1 - 0}{- 1 - 1} = \frac {z - 1}{z - i} \cdot \frac {- i - i}{- i - 1}
$$

整理得

$$
w = \frac {(1 + i) (z - i)}{(1 + z) + 3 i (1 - z)}
$$

因为 $|z| = 1$ 上的点 $z = \frac{4}{5} -\frac{3}{5} i$ 被 $\omega$ 映射成 $\infty$ ，所以 $|z| = 1$ 被 $\omega$ 映射成直线，并由 $z = 1,i, - i$ 分别映射成 $\omega$ $= 1,0, - 1$ 可知， $|z| = 1$ 映射成实轴的负向.

因为 $z = 0$ 被 $\omega$ 映射成 $\omega = -\frac{1}{5} -\frac{2}{5} i$ 

所以 $|z| < 1$ 反映成下半平面，见图6-16.

○ 18. 求出一个把右半面 $\operatorname{Re}(z) > 0$ 映射成单位圆 $|\omega| < 1$ 的映射.

解 任取 $\operatorname{Re}(z) > 0$ 内的一点 $\alpha$ ，作映射 $w$ 使之对应 $w = 0$ ，则根据分式线性映射的保对称点的性质，点 $\alpha$ 关于虚轴的对称点 $-\overline{\alpha}$ 应对应 $w = 0$ 关于单位圆周的对称点 $\infty$ ，

因此 $\omega$ 应具有形式：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/b7026292f78c7aa8d33475326f148696e5f5c88f4747e85b7c08ff64a8fb569d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/7fe9a8c99bf04885d7d7a5a348654716dacd270b5c09c1e695cff789f1b38b2b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/f80bbbc8afd219d188f2a071a037a55d87d9e141f18f3e5d52dc882d1bc3113a.jpg)



图6-16


$w = k \frac{z - \bar{\alpha}}{z - (-\bar{\alpha})} = k \frac{z - \bar{\alpha}}{z + \bar{\alpha}}$ ，其中 k 为常数

因为 $z = 0$ 对应着 $|\omega| = 1$ 上的一点

所以由 $|w|=|k|\cdot\left|\frac{0-\alpha}{0+\overline{\alpha}}\right|=|k|\cdot\left|\frac{\alpha}{\overline{\alpha}}\right|=1$ 

可知 $|k| = 1$ ，可以令 $k = \mathrm{e}^{i\theta}(\theta \in R)\Rightarrow w = \mathrm{e}^{i\theta}\frac{z - \alpha}{z + \overline{\alpha}}$ 

☐19. 把图 6-17(a)～(j) 中阴影部分所示(边界为直线段或圆弧)的域共形地且互为单值地映射成上半平面, 求出实现各映射的任一个函数:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/bd94c25f915a96e903a0b4870004cf7ae805e34ab4ee15ef9aa8860ed5fed51b.jpg)



图6-17(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/f48c4243257c8f2894f451a5a8f8be14dc6f0fa812e9d284ea20607508d6fe17.jpg)



图6-17(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/ce7654211f775a3db75ef20602ef2a2b495b1349c8c75d291223883b1570c265.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/73735f882ecd98360755fdcd91afbfb8a8541977352d0727d3ee686a867b561a.jpg)



(d)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/c0bf797e2e9d025b0d7cfc6fec9c79ac81674699bdd378c5139b8a383b0ebaee.jpg)



(e)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/41539ba4ef8fa1b87742298ad2e7ee13b6029b9ea38a1f82e77e21d3c26acc5b.jpg)



(f)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/24a5bb0bf66eed5fde335a3bd521ad35ef5deb094975dabaf6acac6528282fc7.jpg)



(g)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/00afc17f17d2fa158e5c057b22cd229ee39f3913297b3954029738a78b0821a8.jpg)



(h)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/73c451325598c49cf8097d25d0ff057026f21121da8612605c2f2b932595e834.jpg)



(i)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/c04a232d7988db74dd8240898fe7f1a20e696d927959b0fefcf5685786d0e689.jpg)



(j)



图6-17


1) $\operatorname{Im}(z) > 1, |z| < 2$ ; 

2) $|z| > 2$ , $|z - \sqrt{2}| < \sqrt{2}$ ; 

3) $|z| > 2,0 <   \mathrm{Arg}z <   \frac{\pi}{4};$ 

4) $|z| > 2,0 < \operatorname{Arg} z < \frac{3\pi}{2}$ ; 

5）沿连结点 z = 0 和 z = ai 的线段有割痕上半平面；

6）单位圆的外部，且沿虚轴由 $i$ 到 $\infty$ 有割痕；

7）单位圆的内部，且沿由0到1的半径有割痕的域；

8) $|z| < 2, |z - 1| > 1;$ 

9) $a < \operatorname{Re}(z) < b$ ; 

10) $\operatorname{Re}(z) > 0, 0 < \operatorname{Im}(z) < a$ . 

解 (1) 如图 6-18(a) 所示, 由已知可解出 $C_1$ 与 $C_2$ 的交角 $\alpha = \frac{\pi}{3}$ . 先将 $C_1$ 与 $C_2$ 交点 $(- \sqrt{3}, i), (\sqrt{3}, i)$ 分别映射成 $\xi$ 平面中的 $\xi = 0$ 与 $\xi = \infty$ , 并使所围区域映射成角形域 $0 < \operatorname{Arg} \xi < \frac{\pi}{3}$ , 可得

$\xi = k\left[\frac{z - (-\sqrt{3} + i)}{z - (\sqrt{3} + i)}\right], k$ 为常数

$\xi$ 应把 $C_1$ 上的 $z = i$ 映射到实轴的正半轴上，

$$
\xi = k \left[ \frac {i - (- \sqrt {3} + i)}{i - (\sqrt {3} + i)} \right] = - k
$$

$$
k = - 1
$$

$$
\xi = 1
$$

再通过 $w = \xi^{3}$ 将角形域 $0 < \operatorname{Arg}\xi < \frac{\pi}{3}$ 映成上半平面，故所求映射为

$$
w = - \left(\frac {z + \sqrt {3} - i}{z - \sqrt {3} - i}\right) ^ {3}
$$

2) 如图 6-18(b) 所示, 由已知可解得 $C_1$ 与 $C_2$ 交点是 $(\sqrt{2}, -\sqrt{2}i)$ , $(\sqrt{2}, \sqrt{2}i)$ . 在 $(\sqrt{2}, -\sqrt{2}i)$ , $C_1$ 与 $C_2$ 交角为 $\frac{\pi}{4}$ ,

作映射 $\xi = k\left[\frac{z - (\sqrt{2} - \sqrt{2}i)}{z - (\sqrt{2} + \sqrt{2}i)}\right]$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/f3cb811ca0633f63b1cec819fa45d07a62b18a0f929657b3f2a415b5d27e1854.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/dc80b31d47c8eb8e17289cfd6a7a077dc4b30ea85bbfe6034fd891b51529291d.jpg)



图6-18(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/9e9108a1fc16a5816c37b989e64d9ed24a45b72e25e5b68800b7b15aecec2a2a.jpg)


$= k\frac{z - \sqrt{2}(1 - i)}{z - \sqrt{2}(1 + i)},(k$ 为常数）

该映射将 z 平面上的 $(\sqrt{2}, -\sqrt{2}i)$ ， $(\sqrt{2}, \sqrt{2}i)$ 分别映到 $\xi$ 平面上的 $0, \infty$ ，将所围区域映射到角形域 $0 < \operatorname{Arg}\xi < \frac{\pi}{4}$ ，则 $C_{2}$ 上的点于 $z = 2\sqrt{2}$ 应映射成 $\xi = k \frac{\sqrt{2} - \sqrt{2}(1 - i)}{\sqrt{2} - \sqrt{2}(1 + i)} = ki$ 应落在正实轴上，故取 k = -i，

再通过 $w = \xi^{4}$ 将角形域 $0 < \operatorname{Arg}\xi < \frac{\pi}{4}$ 映射成上半平面，最终得到

$$
w = \xi^ {4} = \left[ - i \frac {z - \sqrt {2} (1 - i)}{z - \sqrt {2} (1 + i)} \right] ^ {4} = \left[ \frac {z - \sqrt {2} (1 - i)}{z - \sqrt {2} (1 + i)} \right] ^ {4}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/495d20b308aed71973c5c31e4d63f6efb536239eb8fb61f3a2f63a7691f37d12.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/23a2a70f1d5e37f143b1bea87ce96513e3555c56f228f1eb68d86a59774b4bc0.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/fc4c02ac251e0a293a44f58bf029b4c982c8db91be757837c99248b3c053627a.jpg)



图6-18(b)


3）如图6-18(c)所示，先作映射 $\xi = z^4$ 将扇形域变成上半圆域，再作 $\zeta = k\frac{\xi + 16}{\xi - 16}$ 将 $C_1, C_2$ 的交点 $(-16,0), (16,0)$ 分别映射成 $\zeta$ 平面上的 $0, \infty$ ，把上半圆域映射成角形域0

$$
<   \operatorname{Arg} \zeta <   \frac {\pi}{2}.
$$

$\zeta$ 应将 $C_1$ 上的点 $\xi = 0$ 映射成：

$\zeta = k \frac{0 + 16}{0 - 16} = -k$ 正实轴上一点, 故可取 $k = -1$ 

最后作 $\omega = \zeta^{2}$ 将角形域 $0 < \operatorname{Arg} \zeta < \frac{\pi}{2}$ 映射为上半平面.
所以所求映射为

$$
w = \zeta^ {2} = \left(- \frac {\xi + 1 6}{\xi - 1 6}\right) ^ {2} = \left(\frac {z ^ {4} + 1 6}{z ^ {4} - 1 6}\right) ^ {2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/8f76f98f350f600d2edd8c2b4a534d6aac3e338587eac8272643d8a2d5fe0c67.jpg)



图6-18(c)


4) 如图 6-18(d) 所示, 先作映射 $\xi = z^{\frac{2}{3}}$ . 将区域 $|z| > 2$ , $0 < \operatorname{Arg} z < \frac{3}{2}\pi$ 映射成上半圆的外域 $|\xi| > 2^{\frac{2}{3}}, 0 < \operatorname{Arg} \xi < \pi$ , 再作映射 $\eta = k \frac{\xi + 2^{\frac{2}{3}}}{\xi - 2^{\frac{2}{3}}}, k$ 为常数, 将 $C_1$ 与 $C_2$ 的交点 $\xi_1 = -2^{\frac{2}{3}}, \xi_2 = 2^{\frac{2}{3}}$ 分别映射成 $\eta$ 面上的 $0, \infty$ . 把上半圆的外域映射成角形域 $0 < \operatorname{Arg} \eta < \frac{\pi}{2}$ 把 $C_1$ 上的点 $2^{\frac{2}{3}}i$ 映射成 $\eta$ 面上正实轴上一点, 则 $\eta = k \frac{2^{\frac{2}{3}}i + 2^{\frac{2}{3}}}{2^{\frac{2}{3}}i - 2^{\frac{2}{3}}}$ 取 $k = i$ 使 $\eta = 1$ 

最后作映射 $w = \eta^2$ 将角形域 $0 < \mathrm{Arg}\eta < \frac{\pi}{2}$ 映射成上半平面. 故所求映射为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/ed4f0f7bd7ed3d8b2241bc555ce36eb2c1384c6f0a422bcf0fba485245be8ac4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/ed3cda5b8730c9b91396bfc7c113a81b36c9ecdc438c52c57ff633d7a7a3fff9.jpg)



图6-18(d)


5) 如图 6-18(e) 所示, 先应用映射 $\xi = z^2$ , 便得到一个具有割痕 $-a^2 \leqslant \operatorname{Re}(\xi) < +\infty$ , $\operatorname{Im}(\xi) = 0$ 的 $\xi$ 平面, 再把 $\xi$ 平面向右作一距离为 $a^2$ 的平移: $\zeta = \xi + a^2$ , 便得到了去掉正实轴的 $\zeta$ 平面, 最后通过映射 $w = \sqrt{\zeta}$ , 便得到上半 $w$ 平面. 故所求映射为 $w = \sqrt{\zeta} = \sqrt{\xi + a^2} = \sqrt{z^2 + a^2}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/24c18293cf546e67a9391bd1a89fc14e2e5039cad241396f9d4414d848fef932.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/6e2cc4ca99b60f5524f25ea49ae17ec03cc2ff538d58bd2b9dec7f39cfb6612d.jpg)



图6-18(e)


6) 如图 6-18(f) 所示, 首先, 通过映射 $z_{1} = i \frac{z - i}{z + i}$ 将已知区域映射成一个具有割痕 $\operatorname{Re}(z_1) = 0, 0 \leqslant \operatorname{Im}(z_1) \leqslant 1$ 的上半平面, 再应用映射 $z_{2} = z_{1}^{2}$ , 便得到一个具有割痕 $-1 \leqslant \operatorname{Re}(z_{2}) < +\infty$ , $\operatorname{Im}(z_{2}) = 0$ 的 $z_{2}$ 平面, 把 $z_{2}$ 平面向右作一距离为 1 的平移: $z_{3} = z_{2} + 1$ , 便得到去掉了正实轴的 $z_{3}$ 平面, 最后通过 $z_{4} = \sqrt{z_{3}}$ , 便得到上半 $z_{4}$ 平面.

故所求映射为

$$
z _ {4} = \sqrt {z _ {3}} = \sqrt {1 + z _ {2}} = \sqrt {1 + z _ {1} ^ {2}} = \sqrt {1 - \left(\frac {z - i}{z + i}\right) ^ {2}}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/986843150be51d235995a017035fe50cf1a1148da44845aebbbfbaca2a35bb01.jpg)



图6-18(f)


7) 如图 6-18(g) 所示, 首先通过 $z_{1} = z^{\frac{1}{2}}$ 将已知域映射成 $z_{1}$ 平面上的上半单位圆, 再应用 $z_{2} = -\frac{z_{1} + 1}{z_{1} - 1}$ 将上半单位圆映射成角形域 $0 < \operatorname{Arg} z_{2} < \frac{\pi}{2}$ , 最后用 $z_{3} = z_{2}^{2}$ 将角形域 $0 < \operatorname{Arg} z_{2} < \frac{\pi}{2}$ 映射成上半平面, 故所求映射为

$$
w = z _ {3} = z _ {2} ^ {2} = \left(- \frac {z _ {1} + 1}{z _ {1} - 1}\right) ^ {2} = \left(\frac {\sqrt {z} + 1}{\sqrt {z} - 1}\right) ^ {2}
$$

8) 如图 6-18(h) 所示, ① 应用 $z_{1} = \frac{1}{z - 2}$ 将切点 $z = 2, z = 0, z = -2$ 分别映射成 $\infty, -\frac{1}{2}, -\frac{1}{4}$ , 则 $|z| < 2$ , $|z - 1| < 1$ 映射成带形域 $-\frac{1}{2} < \operatorname{Re}(z) < -\frac{1}{4}$ ;

② 平移: $z_{2}=z_{1}+\frac{1}{2}$ ;

③ 旋转: $z_{3} = \mathrm{e}^{\frac{\pi}{2} i} z_{2} = i z_{2}$ ;

④ 放大: $z_{4} = 4\pi z_{3}$ ;

⑤ 应用 $z_{5} = \mathrm{e}^{z_{4}}$ 将水平带形域 $0 < \mathrm{Im}(z_{4}) < \pi$ 映射成角形域 $0 < \mathrm{Arg}(z_{5}) < \pi$ 即上半平面.

## 综上得

$$
z _ {5} = \mathrm{e} ^ {z _ {4}} = \mathrm{e} ^ {4 \pi z _ {3}} = \mathrm{e} ^ {4 \pi \mathrm{i} z _ {2}} = \mathrm{e} ^ {4 \pi \mathrm{i} (z _ {1} + \frac {1}{2})} = \mathrm{e} ^ {4 \pi i (\frac {1}{z - 2} + \frac {1}{2})} =
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/ce2efadeab837ede093ae316e8b2cccdffdb58c7f4628562a06e01f36d7757bf.jpg)



图6-18(g)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/ea3a7535f489d8f946030d93a0c102448a23bed7f719e69dd50ce7fd137a01d9.jpg)



图6-18(h)


9) 如图 6-18(i) 所示, ① 向左平移 $a$ 个单位: $z_{1} = z - a$ ;

② 旋转: $z_{2}=iz_{1}$ ;

③ 放大(缩小): $z_{3} = \frac{\pi}{b - a}z_{2}$ ;

④ 应用 $z_{4} = e^{z_{3}}$ 将水平带形域: $0 < \mathrm{Im}(z_{3}) < \pi$ 映射成上半平面.

综上可得 $z_{4}=e^{z_{3}}=e^{\frac{\pi}{b-a}z_{2}}=e^{\frac{\pi}{b-a}iz_{1}}=e^{\frac{\pi i(z-a)}{b-a}}$ 

10）如图 6-18(j) 所示，① 放缩： $z_{1}=\frac{\pi}{a}z$ ;

② $z_{2}=-e^{-z_{1}}$ 将 $\mathrm{Re}(z_{1})>0,0<\mathrm{Im}(z_{1})<\pi$ 映射成上半单位圆；

③ 应用 $z_{3} = -\frac{z_{2} + 1}{z_{2} - 1}$ 便得到角形域 $0 < \mathrm{Arg}z_{3} < \frac{\pi}{2}$ ;

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/58e0468ddea18124e548fdab1baa3c46cb4a41285ecf946f88e331a702c1ecf0.jpg)



图6-18(i)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/80d445b6e400890c2cdf3f6898caf15ee74408ca6c0d667e3cf638c0d418e6ab.jpg)



图6-18(j)


④ 应用 $z_{4} = z_{3}^{2}$ 便得到上半平面.

综上得 $z_{4} = z_{3}^{2} = \left(-\frac{z_{2} + 1}{z_{2} - 1}\right)^{2} = \left(\frac{\mathrm{e}^{-\frac{\pi}{a}z} - 1}{\mathrm{e}^{-\frac{\pi}{a}z} + 1}\right)^{2}$ 

$\bullet \times 20$ 求把上半 $z$ 平面映射成 $w$ 平面中如图6-19(a)所示的阴影部分的映射，并使 $x = 0$ 对应于 $A$ 点， $x = -1$ 对应于 $B$ 点.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/276c04d53ab8afff7ae9689c2fdf9bfd3e85e9a2475f59c783cb8f650877131f.jpg)



图6-19(a)


分析 先根据要求列表,然后计算出映射后的图形,再求解.

解 作 $z_{i}$ 与 $\omega_{i}$ 的对应如表6-1：


表6-1


<table><tr><td>i</td><td><eq>z_i</eq></td><td><eq>w_i</eq></td><td><eq>\alpha_i</eq></td></tr><tr><td>1</td><td>0</td><td><eq>\infty</eq></td><td>0</td></tr><tr><td>2</td><td><eq>x_2</eq></td><td>0</td><td><eq>\pi</eq></td></tr><tr><td>3</td><td><eq>\infty</eq></td><td><eq>\infty</eq></td><td><eq>-\frac{\pi}{2}</eq></td></tr><tr><td>4</td><td>-1</td><td><eq>\pi i</eq></td><td><eq>\frac{3}{2}\pi</eq></td></tr></table>

## 因此

$$
\begin{array}{l} w = k \int (z - 0) ^ {\frac {0}{\pi} - 1} \cdot (z - x _ {2}) ^ {\frac {\pi}{\pi} - 1} \times (z + 1) ^ {\frac {3}{2 \pi} - 1} \mathrm{d} z + c \\ = k \int \frac {1}{z} (z + 1) ^ {\frac {1}{2}} \mathrm{d} z + c = k \left[ 2 \sqrt {z + 1} + \ln \frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1} \right] + c \\ = k \left[ 2 \sqrt {z + 1} + \ln \left| \frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1} \right| + \mathrm{iArg} \left(\frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1}\right) \right] + c \end{array}
$$

为了确定常数 $k$ 与 $c$ ，把上式改写成

$$
\begin{array}{l} u + i v = \left(k _ {1} + i k _ {2}\right) \left\{2 \sqrt [ 4 ]{(x + 1) ^ {2} + y ^ {2}} \cdot \right. \\ \left[ \cos \left(\frac {\operatorname{Arg} z + 2 j \pi}{2}\right) + i \sin \left(\frac {\operatorname{Arg} z + 2 j \pi}{2}\right) \right] + \\ \ln \left| \frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1} \right| + i \operatorname{Arg} \left[ \frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1} \right] \Bigg \} + c _ {1} \\ + i c _ {2} (j = 0, 1) \end{array}
$$

即 $u = c_{1} + 2\cdot \sqrt[4]{(x + 1)^{2} + y^{2}}$ 

$$
\begin{array}{l} \left[ k _ {1} \cos \left(\frac {\operatorname{Arg} z + 2 j \pi}{2}\right) - k _ {2} \sin \left(\frac {\operatorname{Arg} z + 2 j \pi}{2}\right) \right] + \\ k _ {1} \ln \left| \frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1} \right| - k _ {2} \operatorname{Arg} \left(\frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1}\right) (j = 0, 1) \end{array}
$$

$$
v = c _ {2} + 2 \cdot
$$

$$
\begin{array}{l} \sqrt [ 4 ]{(x + 1) ^ {2} + y ^ {2}} \left[ k _ {1} \sin \left(\frac {\operatorname{Arg} z + 2 j \pi}{2}\right) + k _ {2} \cos \left(\frac {\operatorname{Arg} z + 2 j \pi}{2}\right) \right] \\ + k _ {2} \ln \left| \frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1} \right| + k _ {1} \operatorname{Arg} \left(\frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1}\right) (j = 0, 1) \end{array}
$$

当 w 沿实轴上的 $OC \rightarrow \infty$ 时，z 沿 $OC' \rightarrow \infty$ ， $\operatorname{Arg} z = 0, y =$ 

0, 得到

$$
\begin{array}{l}v = 0 = c _ {2}\\\quad + \lim _ {x \rightarrow \infty} \left\{2 ^ {4} \sqrt {(x + 1) ^ {2} + 0 ^ {2}} \left[ k _ {1} \sin \left(\frac {2 j \pi}{2}\right) + k _ {2} \cos \left(\frac {2 j \pi}{2}\right)\right]\right.\\\quad + k _ {2} \ln \left| \frac {\sqrt {x + 1} - 1}{\sqrt {x + 1} + 1} \right| + k _ {1} \operatorname{Arg} \left(\frac {\sqrt {x + 1} - 1}{\sqrt {x + 1} + 1}\right) \Bigg \}\\= c _ {2} + \infty \cdot k _ {2} + 0 \cdot k _ {2} + k _ {1} \cdot 0 \cdot \infty + k _ {1} \cdot 0\\= c _ {2} + \infty \cdot k _ {2}\end{array}
$$

所以 $c_{2}=k_{2}=0$ 

当 $\omega$ 沿 $CB \rightarrow \pi i$ 时，z 沿 $C'B' \rightarrow -1, \operatorname{Arg} z = \pi, y = 0$ 

$$
\begin{array}{l}u = 0 = c _ {1} + \lim _ {x \rightarrow - 1} \left\{2 \sqrt [ 4 ]{(x + 1) ^ {2} + 0 ^ {2}} \left[ k _ {1} \cos \left(\frac {\pi + 2 j \pi}{2}\right) - k _ {2} \sin \left(\frac {\pi + 2 j \pi}{2}\right)\right] + k _ {1} \ln \left| \frac {\sqrt {x + 1} - 1}{\sqrt {x + 1} + 1} \right| - k _ {2} \operatorname{Arg} \left[ \frac {\sqrt {x + 1} - 1}{\sqrt {x + 1} + 1} \right]\right\}\\= c _ {1} - k _ {2} \pi = c _ {1}\end{array}
$$

$v = \pi = c_{2} + k_{1}\pi = k_{1}\pi,$ 即 $k_{1} = 1$ 

所以

$$
k = 1, c = 0
$$

所求映射为 $w = 2\sqrt{z + 1} + \ln \frac{\sqrt{z + 1} - 1}{\sqrt{z + 1} + 1}$ 

见图 6-19(b).

## 小结 求点点对应的映射,要掌握求解步骤.

● * 21. 求把图 6-20(a) 所示的阴影部分映射成上半平面的映射，

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/00c3e1c4e7547457ab2eca718cf4e81bde4118741e37246a7387ee47eea1e5b9.jpg)



图6-19(b)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/94d3012c593e78b80f2bcc1cc2d2cd010784ff70298d90f8cf651fa3b7ced8a5.jpg)



图6-20(a)


并使 A 点对应 x = -1, O 点对应于 x = 1.
分析 先根据题目要求列出对应的表再求出映射.
解 作 $z_{i}$ 与 $w_{i}$ 的对应如表 6-2:

故可得

$$
\begin{array}{r l} w & = k \int (z + 1) ^ {\frac {\pi}{2}} \frac {1}{\pi^ {- 1}} (z - 1) ^ {\frac {\pi}{2}} \mathrm{d} z + c = k \int \frac {1}{\sqrt {z ^ {2} - 1}} \mathrm{d} z + c \\ & = k \ln (z + \sqrt {z ^ {2} - 1}) + c \\ & = k \ln | z + \sqrt {z ^ {2} - 1} | + i k \operatorname{Arg} (z + \sqrt {z ^ {2} - 1}) + c \end{array}
$$


表6-2


<table><tr><td>i</td><td>zi</td><td>wi</td><td>ai</td></tr><tr><td>1</td><td>-1</td><td>πi</td><td><eq>\frac{\pi}{2}</eq></td></tr><tr><td>2</td><td>1</td><td>0</td><td><eq>\frac{\pi}{2}</eq></td></tr><tr><td>3</td><td>∞</td><td>∞</td><td>0</td></tr></table>

$$
\begin{array}{r l} u + i v & = (k _ {1} + k _ {2} i) \ln | z + \sqrt {z ^ {2} - 1} | + \\ & i (k _ {1} + i k _ {2}) \operatorname{Arg} (z + \sqrt {z ^ {2} - 1}) + c _ {1} + i c _ {2} \end{array}
$$

即

$$
u = c _ {1} + k _ {1} \ln \left| z + \sqrt {z ^ {2} - 1} \right| - k _ {2} \operatorname{Arg} (z + \sqrt {z ^ {2} - 1})
$$

$$
v = c _ {2} + k _ {2} \ln | z + \sqrt {z ^ {2} - 1} | + k _ {1} \operatorname{Arg} (z + \sqrt {z ^ {2} - 1})
$$

当 $w$ 沿 $BA \to \pi i, z$ 沿 $B'A' \to -1, \operatorname{Arg} z = \pi, y = 0$ 所以

$$
\begin{array}{l}u = 0\\\quad = \lim _ {x \rightarrow - 1 ^ {-}} \left\{c _ {1} + k _ {1} \ln \left| x + \sqrt {x ^ {2} - 1} \right| - k _ {2} \operatorname{Arg} (x + \sqrt {x ^ {2} - 1}) \right\}\\\quad = c _ {1} + k _ {1} \ln 1 - k _ {2} \pi = c _ {1} - k _ {2} \pi\\v = \pi\\\quad = \lim _ {x \rightarrow - 1 ^ {-}} \left\{c _ {2} + k _ {2} \ln \left| x + \sqrt {x ^ {2} - 1} \right| + k _ {1} \operatorname{Arg} (x + \sqrt {x ^ {2} - 1}) \right\}\\\quad = c _ {2} + k _ {2} \cdot \ln 1 + k _ {1} \pi = c _ {2} + k _ {1} \pi\end{array}
$$

再考虑, 当 w 从 A 向 O 移动时, z 从 -1 向 1 逼近, $y = 0, x \rightarrow$ 

$1^{-}$ , 于是, $u = 0 = \lim_{x \to 1^{-}} \{c_1 + k_1 \ln | x + \sqrt{x^2 - 1} - k_2 \text{Arg}(x +$ 

$$
\begin{array}{r l} & {\sqrt {x ^ {2} + 1}) \}} \\ & {\qquad = c _ {1} + k _ {1} \bullet 0 - k _ {2} \bullet 0 = c _ {1}} \\ & {v = 0 = \lim _ {x \to 1 ^ {-}} \left\{c _ {2} + k _ {2} \ln | x + \sqrt {x ^ {2} - 1} | + k _ {1} \operatorname{Arg} (x + \right.} \\ & {\left. \sqrt {x ^ {2} - 1}) \right\}} \\ & {\qquad = c _ {2} + k _ {2} \bullet 0 + k _ {1} \bullet 0 = c _ {2}} \end{array}
$$

即 $c_{1} = c_{2} = 0$ ，故 $c = 0$ .代回刚才得到的两个式子，可得 $k_{1}$ $= 1,k_{2} = 0$ ，即 $k = 1$ 

所以 $w = \ln (z + \sqrt{z^2 - 1})$ 

由上式整理得

$$
\begin{array}{l} z + \sqrt {z ^ {2} - 1} = e ^ {w} \\ z ^ {2} - 1 = \mathrm{e} ^ {2 w} + z ^ {2} - 2 \mathrm{e} ^ {w} z \\ z = \frac {1 + \mathrm{e} ^ {2 w}}{2 \mathrm{e} ^ {w}} = \frac {\mathrm{e} ^ {w} + \mathrm{e} ^ {- w}}{2} = \operatorname{ch} w \end{array}
$$

见图 6-20(b).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/f08b4295e39446afaa1f6c267979e1a99f8d8d638e794fe6611ae4419cc6fbd9.jpg)



图6-20(b)


小结 此类题目的方法步骤比较重要,主要是掌握方法.

○ * 22. 求出附录中 6,9 与 12 三个关于区域变换的映射
1)6. $w = \sin z;$ 2)9. $w = \frac{i - z}{i + z};$ 

3)12. $w = \ln \frac{z - 1}{z + 1}.$ 

解 1) ① 旋转: $z_{1} = (-i)z$ , 得到区域 $\operatorname{Re}(z_{i}) > 0, -\frac{\pi}{2} < \operatorname{Im}(z_{i}) < \frac{\pi}{2}$ ;

② 上移: $z_{2}=z_{1}+\frac{\pi}{2}i$ 得到区域 $\mathrm{Re}(z_{2})>0,0<\mathrm{Im}(z_{2})<\pi;$ 

③ 由上题知 $w = \mathrm{ch}z_{2}$ ，将区域 $\operatorname{Re}(z_2) > 0, 0 < \operatorname{Im}(z_2) < \pi$ 映射成上半平面.

综上得 $w = \operatorname{ch}z_{2} = \frac{\mathrm{e}^{z_{2}} + \mathrm{e}^{-z_{2}}}{2} = \frac{\mathrm{e}^{z_{1}}\cdot\mathrm{e}^{\frac{\pi}{2}i} + \mathrm{e}^{-z_{1}}\cdot\mathrm{e}^{-\frac{\pi}{2}i}}{2}$ $= \frac{\mathrm{e}^{-z_1} - \mathrm{e}^{z_1}}{2i} = \frac{\mathrm{e}^{iz} - \mathrm{e}^{-iz}}{2i} = \sin z$ 

见图 6-21(a).

2）将上半平面映射成单位圆内部的映射的一般形式为

$$
w = \mathrm{e} ^ {i \theta} \left(\frac {z - \lambda}{z - \bar {\lambda}}\right), \theta \in \mathrm{R}
$$

将 $\left\{ \begin{array}{l} z_{1} = \infty \\ w_{1} = -1 \end{array} \right.$ $\left\{ \begin{array}{l} z_{2} = 0 \\ w_{2} = 1 \end{array} \right.$ $\left\{ \begin{array}{l} z_{3} = 1 \\ w_{3} = i \end{array} \right.$ 分别代入上式可得

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/255640a47692cccfbdd1833730707ba497e672976b0d40f114719f60a28e8c7f.jpg)



图6-21(a)


$$
- 1 = \mathrm{e} ^ {i \theta} \left(\frac {\infty - \lambda}{\infty - \overline {{\lambda}}}\right) = \mathrm{e} ^ {i \theta}\tag{①}
$$

$$
1 = \mathrm{e} ^ {i \theta} \left(\frac {\lambda}{\overline {{\lambda}}}\right) = \frac {- \lambda}{\overline {{\lambda}}}\tag{②}
$$

$$
i = \mathrm{e} ^ {i \theta} \left(\frac {1 - \lambda}{1 - \bar {\lambda}}\right) = - \frac {1 - \lambda}{1 - \bar {\lambda}}\tag{③}
$$

设 $\lambda = x + iy$ ，由式②可得 $x - iy = -(x + iy)$ 

即 $x = 0, \lambda = iy$ 

将 $\lambda = iy$ 代入式 ③ 得 $i = -\frac{1 - iy}{1 + iy}$ 

即
即

$$
i - y = - 1 + i y
$$

$$
y = 1, \lambda = i
$$

所以所求映射为

$$
w = (- 1) \frac {z - i}{z + i} = \frac {i - z}{i + z}
$$

见图 6-21(b).

(3) 作 $z_{i}$ 与 $w_{i}$ 对应如表 6-3:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/6090752ff1264b2647211e1afd3883bdead82fa798059289ee90894e67c20fd1.jpg)



图6-21(b)



表6-3


<table><tr><td>i</td><td>zi</td><td>wi</td><td>ai</td></tr><tr><td>1</td><td>∞</td><td>0</td><td>π</td></tr><tr><td>2</td><td>-1</td><td>∞</td><td>0</td></tr><tr><td>3</td><td>1</td><td>∞</td><td>0</td></tr></table>

所以

$$
\begin{array}{r l} w & = k \int (z + 1) ^ {\frac {0}{\pi} - 1} \cdot (z - 1) ^ {\frac {0}{\pi} - 1} \mathrm{d} z + c \\ & = k \int \frac {1}{z ^ {2} - 1} \mathrm{d} z + c = \frac {k}{2} \ln \left(\frac {z - 1}{z + 1}\right) + c \\ & = \frac {k}{2} \ln \left| \frac {z - 1}{z + 1} \right| + i \frac {k}{2} \operatorname{Arg} \left(\frac {z - 1}{z + 1}\right) + c \end{array}
$$

w = 0 时, z = ∞,

$$
\begin{array}{r l} \text {因此} & 0 = \frac {k}{2} \ln \left| \frac {\infty - 1}{\infty + 1} \right| + i \frac {k}{2} \mathrm{Arg} \left(\frac {\infty - 1}{\infty + 1}\right) + c \\ & = \frac {k}{2} \ln 1 + i \frac {k}{2} \mathrm{Arg} 1 + c = c \end{array}
$$

$w = \pi i$ 时, z = 0, 因此

$$
\begin{array}{l} \pi i = \frac {k}{2} \ln \left| \frac {0 - 1}{0 + 1} \right| + i \frac {k}{2} \operatorname{Arg} \left(\frac {0 - 1}{0 + 1}\right) + c \\ = \frac {k}{2} \ln 1 + i \frac {k}{2} \operatorname{Arg} (- 1) + 0 \\ = i \frac {k}{2} \pi \end{array}
$$

所以， $k = 2, w = \ln \left(\frac{z - 1}{z + 1}\right)$ 

见图 6-21(c).


(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/bd87d03e170a8aaa91b36657ee10edb13969312a926af2a455ea20630251f314.jpg)



图6-21(c)


$\odot *23.$ 求出在 $\omega$ 平面中第一象限外部的等温线方程.已知在正实轴上的温度 $T = 100^{\circ}\mathrm{C}$ ，在正虚轴上的温度 $T = 0^{\circ}\mathrm{C}$ （图6-22）.

分析 应用实例,求解 $\omega$ 平面中第一象限外的等温线方程,应用等温方程的性质分别给出映射前的图与映射后的图,然后再求出映射即得 $\omega$ 平面的等温线方程.

解 所求的等温方程必满足拉普拉斯方程: $\frac{\partial^2 T}{\partial u^2} + \frac{\partial^2 T}{\partial v^2} = 0$ ，满足二、三、四象限边界上的条件. 为便于求解，用 $z = e^{-\frac{\pi}{3} i} w^{\frac{2}{3}}$ 将 $w$ 平面的二、三、四象限变为 $z$ 平面中的上半平面，这使问题变为在 $z$ 平面中的上半平面内，按新的边界条件解拉普拉斯方程.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/e07f2e3af3e9e6c44678e48bdedc48eada288f4ed277c41b173d3462ed5675bd.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/c70b136da058dffd381a3da96704565bc980b80c70d8f8b20aa1498c4fffb8fd.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/91fefdff119cb6612e61e504fb272c9c0827070373954502c32dea14bdffc7a8.jpg)



图6-22


由图 6-22(a) 可知, $z$ 的极角 $\varphi$ 满足 $0 < \varphi < \pi$ , 不难看出

$$
T = T _ {0} + \frac {1}{\pi} (T _ {1} - T _ {0}) \varphi\tag{①}
$$

当 z 取实数值时, 显然取得边值, 它可看做是函数

$$
i T _ {0} + \frac {1}{\pi} (T _ {1} - T _ {0}) \ln w\tag{②}
$$

的虚部,而这函数在上半平面是处处解析的,所以由①得

$$
T = 0 + \frac {1}{\pi} (1 0 0 - 0) \varphi = \frac {1 0 0}{\pi} \varphi\tag{③}
$$

这里 $0 < \varphi < \pi$ ，为了回到 $\omega$ 平面，设 $\omega = r\mathrm{e}^{i\theta}$ ，由 $z = e^{\frac{\pi}{3} i}\omega^{\frac{2}{3}}$ 

可知， $\varphi = \frac{4}{3} k\pi - \frac{\pi}{3} + \frac{2\theta}{3}$ ，注意到 $0 < \varphi < \pi$ 和 $-\frac{3}{2}\pi < \theta <$ 

0, 故 $k$ 应取 1. 将之代入 ③ 整理得

$T = \frac{100}{\pi} (\frac{2}{3}\theta + \pi)$ θ 是 w 的极角， $-\frac{3}{2}\pi < \theta < 0$ 

