## 目录

第一章 复数与复变函数 …… 1
一、典型题分析 …… 1
二、习题一 …… 17
第二章 解析函数 …… 20
一、典型题分析 …… 20
二、习题二 …… 33
第三章 复变函数的积分 …… 37
一、典型题分析 …… 37
二、习题三 …… 56
第四章 级数 …… 59
一、典型题分析 …… 59
二、习题四 …… 85
第五章 留数 …… 90
一、典型题分析 …… 90
二、习题五 …… 122
第六章 共形映射 …… 127
一、典型题分析 …… 127

二、习题六……153
第七章 傅里叶变换……157
一、典型题分析……157
二、习题七……177
第八章 拉普拉斯变换……181
一、典型题分析……181
二、习题八……206
习题答案与提示……211

## 第一章 复数与复变函数

## 一、典型题分析

例1.1 求复数 $\frac{\eta\cos\theta-1}{\eta\cos\theta+1}$ 的实部与虚部，其中 $\eta=e^{i\varphi}$，$\theta,\varphi$ 为实数，且 $\eta\cos\theta+1\ne0$。

【分析】欧拉公式给出 $e^{i\varphi} = \cos \varphi + i \sin \varphi$ ，利用复数的除法，便可求出复分式的实部与虚部。

$$
\frac {\eta \cos \theta - 1}{\eta \cos \theta + 1} = \frac {\cos \varphi \cos \theta - 1 + \mathrm{i} \sin \varphi \cos \theta}{\cos \varphi \cos \theta + 1 + \mathrm{i} \sin \varphi \cos \theta}
$$

给分子与分母同乘以分母的共轭复数可知

$$
\begin{array}{r l} \frac {\eta \cos \theta - 1}{\eta \cos \theta + 1} & = \frac {\cos^ {2} \varphi \cos^ {2} \theta - 1 + \sin^ {2} \varphi \cos^ {2} \theta + 2 \mathrm{i} \sin \varphi \cos \theta}{(\cos \varphi \cos \theta + 1) ^ {2} + \sin^ {2} \varphi \cos^ {2} \theta} = \\ & \frac {\cos^ {2} \theta - 1 + 2 \mathrm{i} \sin \varphi \cos \theta}{1 + 2 \cos \varphi \cos \theta + \cos^ {2} \theta} \end{array}
$$

故实、虚部分别为

$$
\frac {- \sin^ {2} \theta}{1 + 2 \cos \varphi \cos \theta + \cos^ {2} \theta} \quad \frac {2 \sin \varphi \cos \theta}{1 + 2 \cos \varphi \cos \theta + \cos^ {2} \theta}
$$

例1.2 若 $x, y, \xi, \eta$ 都是实数，试解方程组

$$
\left\{ \begin{array}{l} (1 + \mathrm{i}) x + (1 + 2 \mathrm{i}) y + (1 + 3 \mathrm{i}) \xi + (1 + 4 \mathrm{i}) \eta = 1 + 5 \mathrm{i} \\ (3 - \mathrm{i}) x + (4 - 2 \mathrm{i}) y + (1 + \mathrm{i}) \xi + 4 \mathrm{i} \eta = 2 - \mathrm{i} \end{array} \right.
$$

【分析】每个复系数方程可拆成实部与虚部两个实方程；本题的四个实未知量由四个实方程确定。

解 所给的方程组可写为

$$
\left\{ \begin{array}{l} (x + y + \xi + \eta) + \mathrm{i} (x + 2 y + 3 \xi + 4 \eta) = 1 + 5 \mathrm{i} \\ (3 x + 4 y + \xi) + \mathrm{i} (- x - 2 y + \xi + 4 \eta) = 2 - \mathrm{i} \end{array} \right.
$$

利用复数相等的概念可知

$$
x + y + \xi + \eta = 1\tag{1}
$$

$$
x + 2 y + 3 \xi + 4 \eta = 5\tag{2}
$$

$$
3 x + 4 y + \xi = 2\tag{3}
$$

$$
- x - 2 y + \xi + 4 \eta = - 1\tag{4}
$$

由式(3)+式(4)得

$$
x + y + \xi + 2 \eta = \frac {1}{2}\tag{5}
$$

式(5)-式(1)得 $\eta = -\frac{1}{2}$ ; 式(2)+式(4)得 $\xi = 1 - 2\eta = 2$ ; 式(1)+式(4)得 $y = \frac{3}{2}$ , 再由式(1)得 $x = -2$ . 故方程组的解为 $x = -2, y = \frac{3}{2}, \xi = 2, \eta = -\frac{1}{2}$ .

例1.3 试将复数 $1 - \cos \theta + \mathrm{i}\sin \theta (0 \leqslant \theta \leqslant \pi)$ 化为三角形式与指数形式.

【分析】复数 $z = a + \mathrm{i}b$ 的三角与指数表示式分别为 $z = r(\cos \varphi +\mathrm{i}\sin \varphi)$ 与 $z = r\mathrm{e}^{\mathrm{i}\varphi}$ ，其中 $r = \sqrt{a^2 + b^2},\varphi = \arg z.$ 一般地给定复数 $z$ 后，模 $\pmb{r}$ 的计算比较简单，关键是求 $\arg z$ .复数 $z$ 的辐角主值可按下面公式计算：

$$
\operatorname{Arg}(a+ib)=\begin{cases}\arctan(b/a),&a>0,\\ \pi/2,&a=0,\ b>0,\\ -\pi/2,&a=0,\ b<0,\\ \arctan(b/a)+\pi,&a<0,\ b\ge0,\\ \arctan(b/a)-\pi,&a<0,\ b<0.\end{cases}
$$

其中

解法1 由上面公式

$$
r = \sqrt {(1 - \cos \theta) ^ {2} + \sin^ {2} \theta} = \sqrt {4 \sin^ {2} \frac {\theta}{2}} =
$$

$$
2 \sin {\frac {\theta}{2}} (\text {注意}, 0 \leqslant \theta \leqslant \pi)
$$

$$
\arg z=\arctan\frac{\sin\theta}{1-\cos\theta}=\frac{\pi-\theta}{2}\quad(0<\theta\le\pi);\quad \theta=0\text{ 时 }z=0\text{，辐角未定义。}
$$

故

$$
\begin{array}{r l} {1 - \cos \theta + \mathrm{i} \sin \theta =} \\ & {2 \sin {\frac {\theta}{2}} \Big (\cos {\frac {\pi - \theta}{2}} + \mathrm{i} \sin {\frac {\pi - \theta}{2}} \Big) (\text {三角表示式}) =} \\ & {2 \sin {\frac {\theta}{2}} \mathrm{e} ^ {\mathrm{i} {\frac {\pi - \theta}{2}}} (\text {指数表示式})} \end{array}
$$

解法 2 利用三角公式, 不难看出

$$
\begin{array}{l} 1 - \cos \theta + i \sin \theta = \\ 2 \sin^ {2} \frac {\theta}{2} + 2 i \sin \frac {\theta}{2} \cos \frac {\theta}{2} = 2 \sin \frac {\theta}{2} \left(\sin \frac {\theta}{2} + i \cos \frac {\theta}{2}\right) = \end{array}
$$

$$
2 \sin \frac {\theta}{2} \left(\cos \frac {\pi - \theta}{2} + \mathrm{isin} \frac {\pi - \theta}{2}\right) (\text {三角表示式}) =
$$

$2\sin \frac{\theta}{2}\mathrm{e}^{\mathrm{i}\frac{\pi - \theta}{2}}$ （指数表示式）

例1.4 设 $n$ 为正整数，$\theta\in\mathbb R$ 且 $\sin\theta\ne-1$，证明等式

$$
\left(\frac {1 + \sin \theta + \mathrm{i} \cos \theta}{1 + \sin \theta - \mathrm{i} \cos \theta}\right) ^ {n} = \cos n \left(\frac {\pi}{2} - \theta\right) + \mathrm{i} \sin n \left(\frac {\pi}{2} - \theta\right)
$$

【分析】利用棣莫弗公式 $(\cos\varphi+i\sin\varphi)^n=\cos(n\varphi)+i\sin(n\varphi)$。

证 令 $\theta = \frac{\pi}{2} - \varphi$ ，可知

$$
\frac {1 + \sin \theta + \mathrm{i} \cos \theta}{1 + \sin \theta - \mathrm{i} \cos \theta} = \frac {1 + \cos \varphi + \mathrm{i} \sin \varphi}{1 + \cos \varphi - \mathrm{i} \sin \varphi} =
$$

$$
\frac {2 \cos^ {2} \frac {\varphi}{2} + 2 \mathrm{i} \sin \frac {\varphi}{2} \cos \frac {\varphi}{2}}{2 \cos^ {2} \frac {\varphi}{2} - 2 \mathrm{i} \sin \frac {\varphi}{2} \cos \frac {\varphi}{2}} =
$$

$$
\frac {\cos \frac {\varphi}{2} + \mathrm{i} \sin \frac {\varphi}{2}}{\cos \frac {\varphi}{2} - \mathrm{i} \sin \frac {\varphi}{2}} =
$$

$$
\left(\cos \frac {\varphi}{2} + \mathrm{i} \sin \frac {\varphi}{2}\right) ^ {2} = \cos \varphi + \mathrm{i} \sin \varphi .
$$

故

$$
\left(\frac {1 + \sin \theta + \mathrm{i} \cos \theta}{1 + \sin \theta - \mathrm{i} \cos \theta}\right) ^ {n} = \cos n \varphi + \mathrm{i} \sin n \varphi =
$$

$$
\cos n \left(\frac {\pi}{2} - \theta\right) + \mathrm{i} \sin n \left(\frac {\pi}{2} - \theta\right)
$$

例1.5 若 $n\ge1$ 为整数，且 $x_k+iy_k=(1+i\sqrt3)^k$（$k\ge0$），求证

$$
x _ {n - 1} y _ {n} - x _ {n} y _ {n - 1} = 4 ^ {n - 1} \sqrt {3}
$$

【分析】复数 $n$ 次幂的实部 $x_{n}$ 与虚部 $y_{n}$ ，可以通过将复数化为三角形式，利用棣莫弗公式得到。求出 $x_{n}$ 与 $y_{n}$ 后只须验证结论。

证 由 $x_{n} + \mathrm{i}y_{n} = (1 + \mathrm{i}\sqrt{3})^{n} = 2^{n}\left(\cos \frac{\pi}{3} +\mathrm{i}\sin \frac{\pi}{3}\right)^{n} =$ $2^{n}\left(\cos \frac{n\pi}{3} +\mathrm{i}\sin \frac{n\pi}{3}\right)$ ，利用复数相等可得

$$
x _ {n} = 2 ^ {n} \cos \frac {n \pi}{3}, \quad y _ {n} = 2 ^ {n} \sin \frac {n \pi}{3}
$$

于是

$$
\begin{aligned}x_{n-1}y_n-x_ny_{n-1}&=2^{2n-1}\left(\cos\frac{(n-1)\pi}{3}\sin\frac{n\pi}{3}-\cos\frac{n\pi}{3}\sin\frac{(n-1)\pi}{3}\right)\\&=2^{2n-1}\sin\frac{\pi}{3}=\end{aligned}
$$

$$
2 ^ {2 n - 1} \frac {\sqrt {3}}{2} = 4 ^ {n - 1} \sqrt {3}
$$

例1.6 求证：三个两两不同的复数 $z_1,z_2,z_3$ 成为等边三角形顶点的充要条件是它们满足等式

$$
z _ {1} ^ {2} + z _ {2} ^ {2} + z _ {3} ^ {2} = z _ {1} z _ {2} + z _ {2} z _ {3} + z _ {3} z _ {1}
$$

证法1 $\triangle z_{1}z_{2}z_{3}$ 是等边三角形的充要条件为：向量 $\overrightarrow{z_1z_2}$ 绕 $z_{1}$ 旋转 $\frac{\pi}{3}$ 或 $-\frac{\pi}{3}$ 即得向量 $\overrightarrow{z_1z_3}$ ，也就是 $z_{3} - z_{1} = (z_{2} - z_{1})\mathrm{e}^{\pm \frac{\pi}{3} i}$ 或

$$
\frac {z _ {3} - z _ {1}}{z _ {2} - z _ {1}} = \frac {1}{2} \pm \frac {\sqrt {3}}{2} \mathrm{i}, \quad \frac {z _ {3} - z _ {1}}{z _ {2} - z _ {1}} - \frac {1}{2} = \pm \frac {\sqrt {3}}{2} \mathrm{i}
$$

两边平方化简,可得

$$
z _ {1} ^ {2} + z _ {2} ^ {2} + z _ {3} ^ {2} = z _ {1} z _ {2} + z _ {2} z _ {3} + z _ {3} z _ {1}
$$

证法2 等式 $z_{1}^{2} + z_{2}^{2} + z_{3}^{2} = z_{1}z_{2} + z_{2}z_{3} + z_{3}z_{1}$ 可写成

$$
\frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}} = \frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}}\tag{1}
$$

若复数 $z_{1}, z_{2}, z_{3}$ 满足式(1)时，则有

$$
\left| z _ {3} - z _ {1} \right| ^ {2} = \left| z _ {1} - z _ {2} \right| \left| z _ {2} - z _ {3} \right|\tag{2}
$$

$$
\dot {\mathrm{了}} _ {i}.
$$

$$
\frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}} - 1 = \frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}} - 1
$$

或

$$
\frac {z _ {2} - z _ {3}}{z _ {3} - z _ {1}} = \frac {z _ {1} - z _ {2}}{z _ {2} - z _ {3}}\tag{3}
$$

式(3)两边取绝对值又可得

$$
\left| z _ {2} - z _ {3} \right| ^ {2} = \left| z _ {1} - z _ {2} \right| \left| z _ {3} - z _ {1} \right|\tag{4}
$$

式(2)与式(4)相除得到 $|z_3-z_1|^3=|z_2-z_3|^3$；代入式(2)即得 $|z_3-z_1|=|z_2-z_3|=|z_1-z_2|$，且三边均非零。反之，若三角形等边，则

$$
\left| \frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}} \right| = \left| \frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}} \right| = 1
$$

$$
\left\{ \begin{array}{l} \arg \left(\frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}}\right) = \arg (z _ {2} - z _ {1}) - \arg (z _ {3} - z _ {1}) = \pm \frac {\pi}{3} \\ \arg \left(\frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}}\right) = \arg (z _ {1} - z _ {3}) - \arg (z _ {2} - z _ {3}) = \pm \frac {\pi}{3} \end{array} \right.
$$

且正负号取法相同，

故

$$
\frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}} = \frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}}
$$

例1.7 设 $z_{1}$ 与 $z_{2}$ 为任意复数， $a_{1}$ 与 $a_{2}$ 为实数且 $a_{1}^{2} + a_{2}^{2} \neq 0$ ，试证明不等式

$$
\begin{array}{r l} & {| z _ {1} | ^ {2} + | z _ {2} | ^ {2} - | z _ {1} ^ {2} + z _ {2} ^ {2} | \leqslant 2 \frac {| a _ {1} z _ {1} + a _ {2} z _ {2} | ^ {2}}{a _ {1} ^ {2} + a _ {2} ^ {2}} \leqslant} \\ & {\quad \quad \quad \quad \quad \quad \quad \quad \quad | z _ {1} | ^ {2} + | z _ {2} | ^ {2} + | z _ {1} ^ {2} + z _ {2} ^ {2} |} \end{array}
$$

【分析】在证明有关复数模(或绝对值)的等式或不等式时，常用公式 $|z|^2 = zz^*$ ， $|z_1 \pm z_2|^2 = |z_1|^2 + |z_2|^2 \pm 2\mathrm{Re}(z_1z_2^*)$ 以及三角不等式 $||z_1| - |z_2|| \leqslant |z_1 \pm z_2| \leqslant |z_1| + |z_2|$ 。由于所证的不等式两边均与 $a_1, a_2$ 无关，并且 $2\frac{|a_1z_1 + a_2z_2|^2}{a_1^2 + a_2^2} = 2\left|\frac{a_1}{\sqrt{a_1^2 + a_2^2}} z_1 + \frac{a_2}{\sqrt{a_1^2 + a_2^2}} z_2\right|^2$ ，我们可以引进辅助角 $\alpha$ 使 $\tan \alpha = \frac{a_1}{a_2}$ （或 $\frac{a_2}{a_1}$ ）来考虑此式的最大值与最小值。

证 令 $\tan \alpha = \frac{a_1}{a_2}$ , 则

$$
\begin{array}{r l} \frac {2 | a _ {1} z _ {1} + a _ {2} z _ {2} | ^ {2}}{a _ {1} ^ {2} + a _ {2} ^ {2}} & = 2 | z _ {1} \sin \alpha + z _ {2} \cos \alpha | ^ {2} = \\ & 2 \{| z _ {1} | ^ {2} \sin^ {2} \alpha + | z _ {2} | ^ {2} \cos^ {2} \alpha + \\ & 2 \mathrm{Re} (z _ {1} z _ {2} ^ {*}) \sin \alpha \cos \alpha \} = \\ & | z _ {1} | ^ {2} + | z _ {2} | ^ {2} + (| z _ {2} | ^ {2} - | z _ {1} | ^ {2}) \cos 2 \alpha + \\ & 2 \mathrm{Re} (z _ {1} z _ {2} ^ {*}) \sin 2 \alpha = \\ & | z _ {1} | ^ {2} + | z _ {2} | ^ {2} + A \cos 2 \alpha + B \sin 2 \alpha \end{array} \tag {1}
$$

其中 $A = |z_2|^2 - |z_1|^2, B = 2\mathrm{Re}(z_1z_2^*)$ 均为实数.

由三角函数的知识可得

$$
- \sqrt {A ^ {2} + B ^ {2}} \leqslant A \cos 2 \alpha + B \sin 2 \alpha \leqslant \sqrt {A ^ {2} + B ^ {2}}\tag{2}
$$

事实上，利用等式 $A\cos 2\alpha + B\sin 2\alpha = \sqrt{A^2 + B^2}\sin (2\alpha + \gamma)$ ，其中 $\tan \gamma = \frac{A}{B}$ ，易知(2)式成立。

又因为

$$
\begin{array}{r l} \sqrt {A ^ {2} + B ^ {2}} & = \sqrt {| z _ {1} | ^ {4} + | z _ {2} | ^ {4} - 2 | z _ {1} ^ {2} z _ {2} ^ {2} | + 4 \{\mathrm{Re} (z _ {1} z _ {2} ^ {*}) \} ^ {2}} = \\ & \sqrt {| z _ {1} | ^ {4} + | z _ {2} | ^ {4} - 2 \mathrm{Re} (z _ {1} ^ {2} z _ {2} ^ {* 2})} = \\ & \sqrt {| z _ {1} ^ {2} + z _ {2} ^ {2} | ^ {2}} = | z _ {1.} ^ {2} + z _ {2} ^ {2} | \end{array}
$$

所以由式(1)式(2)即得要证明的不等式.

例1.8 若 $a, b$ 为两个复数，且 $|a| < 1, |b| < 1$ ，证明

$$
\frac {| a | - | b |}{1 - | a | | b |} \leqslant \left| \frac {a + b}{1 + a ^ {*} b} \right| \leqslant \frac {| a | + | b |}{1 + | a | | b |}
$$

【分析】上面涉及到复数绝对值的不等式,我们可以应用例1.7中提到的常用公式考虑其平方构成的不等式.

证因

$$
\left| \frac {a + b}{1 + a ^ {*} b} \right| ^ {2} = \frac {| a | ^ {2} + | b | ^ {2} + 2 \operatorname{Re} (a ^ {*} b)}{1 + | a ^ {*} b | ^ {2} + 2 \operatorname{Re} (a ^ {*} b)} \stackrel {\text { def }} {=} \frac {m + t}{n + t}
$$

其中 $m = |a|^2 + |b|^2, n = 1 + |a^*b|^2, t = 2\mathrm{Re}(a^*b)$ .

考察实变量函数 $\varphi(x) = \frac{m + x}{n + x}$ . 因 $\varphi'(x) = \frac{n - m}{(n + x)^2} = \frac{(1 - |a|^2)(1 - |b|^2)}{(n + x)^2} > 0, \varphi(x)$ 是 $x$ 的增函数，而

$$
- 2 | a | | b | \leqslant t = 2 \mathrm{Re} (a ^ {*} b) \leqslant 2 | a ^ {*} b | = 2 | a | | b |
$$

所以

$$
\varphi (- 2 | a | | b |) \leqslant \varphi (t) \leqslant \varphi (2 | a | | b |)
$$

或

$$
\left(\frac {| a | - | b) |}{1 - | a | | b |}\right) ^ {2} \leqslant \left| \frac {a + b}{1 + a ^ {*} b} \right| ^ {2} \leqslant \left(\frac {| a | + | b |}{1 + | a | | b |}\right) ^ {2}
$$

由此即得要证明的不等式，

另法 因

$$
\begin{array}{r l} \left(\frac {1 \pm | a | | b |}{| a | \pm | b |}\right) ^ {2} - 1 & = \frac {(1 \pm | a | | b |) ^ {2} - (| a | \pm | b |) ^ {2}}{(| a | \pm | b |) ^ {2}} = \\ & \frac {(1 - | a | ^ {2}) (1 - | b | ^ {2})}{(| a | \pm | b |) ^ {2}} \end{array} \tag {1}
$$

于是由 $|a + b|^2 \leqslant (|a| + |b|)^2, |a| < 1$ 及 $|b| < 1$ 可知

$$
\begin{array}{r l} \frac {(1 - | a | ^ {2}) (1 - | b | ^ {2})}{(| a | + | b |) ^ {2}} & \leqslant \frac {(1 - | a | ^ {2}) (1 - b | ^ {2})}{| a + b | ^ {2}} = \\ \frac {(1 + a ^ {*} b) (1 + a b ^ {*}) - (a + b) (a ^ {*} + b ^ {*})}{(a + b) (a ^ {*} + b ^ {*})} & = \\ \left| \frac {1 + a ^ {*} b}{a + b} \right| ^ {2} - 1 \end{array}
$$

结合式(1)即得要证的第二个不等式．同理由 $(|a|-b|)^{2}\leqslant|a+b|^{2},|a|<1$ 及 $|b|<1$ 可知

$$
\frac {(1 - | a | ^ {2}) (1 - | b | ^ {2})}{(| a | - | b |) ^ {2}} \geqslant \frac {(1 - | a | ^ {2}) (1 - | b | ^ {2})}{| a + b | ^ {2}} = \left| \frac {1 + a ^ {*} b}{a + b} \right| ^ {2} - 1
$$

结合式(1)即得要证的第一个不等式.

例1.9 证明方程 $\left|\frac{z - z_1}{z - z_2}\right| = k (0 < k \neq 1, z_1 \neq z_2)$ 表示 $z$ 平面上一个圆周，其圆心为 $z_0$ ，半径为 $\rho$ ，且

$$
z _ {0} = \frac {z _ {1} - k ^ {2} z _ {2}}{1 - k ^ {2}}, \quad \rho = \frac {k | z _ {1} - z _ {2} |}{| 1 - k ^ {2} |}
$$

证 圆周

$$
\begin{array}{r l} & {| z - z _ {0} | = \rho \frac {\text {将} z _ {0} , \rho \text {代入}}{\overbrace {1 - k ^ {2}}} \left| \frac {z - z _ {1} - k ^ {2} (z - z _ {2})}{1 - k ^ {2}} \right| =} \\ & {\qquad \frac {k | z _ {1} - z _ {2} |}{| 1 - k ^ {2} |} \xrightarrow {\text {同除} | z - z _ {3} |} \left| \frac {z - z _ {1}}{z - z _ {2}} - k ^ {2} \right| =} \end{array}
$$

$$
\begin{array}{r l} & {k \left| \frac {z - z _ {1}}{z - z _ {2}} - 1 \right| \xrightarrow {\text {令} w = \frac {z - z _ {1}}{z - z _ {2}}} | w - k ^ {2} | =} \\ & {k | w - 1 | \xrightarrow {\text {两边平方}} | w - k ^ {2} | ^ {2} = k ^ {2} | w - 1 | ^ {2} \Leftrightarrow} \\ & {| w | ^ {2} = k ^ {2} \Leftrightarrow | w | = k \Leftrightarrow \left| \frac {z - z _ {1}}{z - z _ {2}} \right| = k.} \end{array}
$$

从分析结果即得要证明的论断.

注 此题也可将 $z = x + \mathrm{i}y, z_1 = x_1 + \mathrm{i}y_1, z_2 = x_2 + \mathrm{i}y_2$ 代入方程，两边平方后，化为 $x$ 与 $y$ 的二次方程，证明它代表圆心为 $z_{\parallel}$ 半径为 $\rho$ 的圆周.

例 1.10 如果复数 $a + ib$ 是实系数方程 $a_{0}z^{n} + a_{1}z^{n-1} + \cdots + a_{n-1}z + a_{n} = 0$ 的根，那么 a - ib 也是它的根。

【分析】注意到 $a_0, a_1, \cdots, a_n$ 为实数，即 $a_k = a_k^*(k = 0, 1, 2, \cdots, n), a - ib$ 为 $a + ib$ 的共轭复数，我们可利用复数的共轭运算与根的定义证明。

证 如果复数 $a + ib$ 是所给实系数方程的根，则

$$
a _ {0} (a + \mathrm{i} b) ^ {n} + a _ {1} (a + \mathrm{i} b) ^ {n - 1} + \dots + a _ {n - 1} (a + \mathrm{i} b) + a _ {n} = 0
$$

上式两边取共轭运算可知

$$
\begin{array}{l} a _ {0} [ (a + \mathrm{i} b) ^ {n} ] ^ {*} + a _ {1} [ (a + \mathrm{i} b) ^ {n - 1} ] ^ {*} + \\ \dots + a _ {n - 1} (a + \mathrm{i} b) ^ {*} + a _ {n} = 0 \end{array}
$$

进而

$$
\begin{array}{l} a _ {0} (a - \mathrm{i} b) ^ {n} + a _ {1} (a - \mathrm{i} b) ^ {n - 1} + \\ \dots + a _ {n - 1} (a - \mathrm{i} b) + a _ {n} = 0 \end{array}
$$

这说明 $a - \mathrm{i}b$ 也是所给方程的根，

例1.11 解方程 $z^{*} = z^{\pi -1}(n$ 为自然数).

【分析】如果令 $z = r\mathrm{e}^{\mathrm{i}\theta}$ 将方程 $z^{*} = z^{n - 1}$ 或 $r\mathrm{e}^{-i\theta} = r^{n - 1}\mathrm{e}^{\mathrm{i}(n - 1)\theta}$ 利用实虚部相等化为二个实方程 $r\cos \theta = r^{n - 1}\cos (n - 1)\theta$ 与 $-r\sin \theta = r^{n - 1}\sin (n - 1)\theta$ ，那么从此实方程解出 $r,\theta$ 是比较困难的，但给方程两边取绝对值可知 $|z^{*}| = |z|^{n - 1}$ ，注意到 $|z^{*}| = |z|$ ，我们可先求出 $|z|$ ，然后再通过 $z^{*} = \frac{|z|^{2}}{z}$ 解出 $z$ 。另外，由于不同的自然数 $n$ 可给出不同的解，这也同时需要对 $n$ 加以讨论.

解 (1) 当 $n = 1$ 时, 方程变为 $z^{*} = 1$ , 此时解为 $z = 1$ .

(2) 当 $n = 2$ 时, 方程变为 $z^{*} = z, z$ 为全体实数.

(3) 当 $n \geqslant 3$ 时, 由 $z^{*} = z^{n-1}$ 得 $|z^{*}| = |z^{n-1}|$ 或 $|z| = |z|^{n-1}$ . 于是 $|z| = 0$ 或 $|z| = 1$ . 显然 $|z| = 0$ 给出 $z = 0$ , 当 $z \neq 0$ 时, 满足方程 $z^{*} = z^{n-1}$ 的复数模等于 1, 即 $|z| = 1$ . 由于 $zz^{*} = |z|^{2} = 1$ , 给方程两边同乘以 $z$ 可知

$$
z z ^ {*} = z ^ {n} \quad \text {或} \quad z ^ {n} = 1
$$

从而 $z = \sqrt[n]{1} = e^{i\frac{2k\pi}{n}} (k = 0, 1, 2, \cdots, n - 1)$ . 显然当 k = 0 时此解也包含了当 n = 1 时的解.

故方程的解当 n=2 时为全体实数；当 $n\neq2$ 时为 z=0 或 $z=e^{\frac{2k\pi}{n}}(k=0,1,2,\cdots,n-1)$ .

例1.12 对于映射 $w = z + \frac{1}{z}$ ，求出圆周 $|z| = 2$ 的像。

【分析】由函数 $w = f(z)$ 构成的映射，只要求出 $f(z)$ 的实部 $u(x, y)$ 的与虚部 $v(x, y)$ ，就相当于 $xoy$ 平面到 $uv$ 平面的变换： $u = u(x, y), v = v(x, y)$ . 对于 $z$ 平面上的曲线，写出其参数方程后，便容易得到像曲线的参数方程.

解 记 $z = x + \mathrm{i}y, w = u + \mathrm{i}v$ ，则映射 $w = z + \frac{1}{z}$ 相当于 $u + \mathrm{i}v = x + \mathrm{i}y + \frac{x - \mathrm{i}y}{x^2 + y^2}$ ，或

$$
\left. \begin{array}{l} u = x + \frac {x}{x ^ {2} + y ^ {2}} \\ v = y - \frac {y}{x ^ {2} + y ^ {2}} \end{array} \right\}\tag{1}
$$

对于圆周 $|z| = 2$ ，其参数方程为

$$
\left\{ \begin{array}{l l} x = 2 \cos \theta \\ y = 2 \sin \theta \end{array} \right. 0 \leqslant \theta \leqslant 2 \pi
$$

代入式(1)可得其像的参数方程为

$$
\left\{ \begin{array}{l l} u = \frac {5}{2} \cos \theta \\ v = \frac {3}{2} \sin \theta \end{array} , 0 \leqslant \theta \leqslant 2 \pi \right.
$$

这表示 $w$ 平面上的椭圆

$$
\frac {u ^ {2}}{\left(\frac {5}{2}\right) ^ {2}} + \frac {v ^ {2}}{\left(\frac {3}{2}\right) ^ {2}} = 1
$$

例1.13 设 $f(z) = \frac{z}{z^*} (z \neq 0)$ , 试证当 $z \to 0$ 时 $f(z)$ 的极限不存在.

【分析】复变函数的极限问题可转化为实函数的二重极限问题，也可类似于高等数学中的方法去讨论。

证 令 $f(z) = u + \mathrm{i}v, z = x + \mathrm{i}y$ ，可知复变函数 $f(z) = \frac{z}{z^*}$ 相当于两个二元实函数：

$$
u (x, y) = \frac {x ^ {2} - y ^ {2}}{x ^ {2} + y ^ {2}}, v (x, y) = \frac {2 x y}{x ^ {2} + y ^ {2}}
$$

不难看出，当点 $(x, y)$ 沿直线 $y = kx$ 趋于 $(0, 0)$ 时， $v(x, y) = \frac{2xy}{x^2 + y^2} \to \frac{2k^2}{1 + k^2}$ 随 $k$ 变化，故二重极限 $\lim_{\substack{x \to 0 \\ y \to 0}} v(x, y)$ 不存在。从而当 $z \to 0$ 时 $f(z)$ 的极限不存在。

另法 对于复变函数 $f(z) = \frac{z}{z^*}$ ，不难看出

当 $z$ 沿实轴趋于0时， $\frac{z}{z^*} = 1$ ，极限值为1；

当 $z$ 沿虚轴趋于0时， $\frac{z}{z^*} = -1$ ，极限值为-1，

故当 $z \to 0$ 时, $f(z) = \frac{z}{z^*}$ 的极限不存在.

例1.14 设函数 $f(z)$ 在 $z_0$ 连续且 $f(z_0) \neq 0$ , 那么可找到 $z_0$ 

的一个邻域, 在这个邻域内 $f(z) \neq 0$ .

【分析】此题可借助于高等数学中类似结论的证明方法，也可直接利用那里的结论。

证法1 由已知 $\lim_{z\to z_0}f(z) = f(z_0)\neq 0$ ，可得对于 $\varepsilon = |f(z_0)|$ $>0$ ，相应地存在 $\delta >0$ ，当 $|z - \bar{z}_0| <   \delta$ 时 $|f(z) - f(z_0)| <   \varepsilon =$ $|f(z_0)|$ ，而由三角不等式

$$
\left| f (z) - f \left(z _ {0}\right) \right| \geqslant \left| f \left(z _ {0}\right) \right| - \left| f (z) \right|
$$

便知当 $|z - z_0| < \delta$ 时

$$
\left| f (z _ {0}) \right| - \left| f (z) \right| \leqslant \left| f (z) - f (z _ {0}) \right| <   \varepsilon = \left| f (z _ {0}) \right|
$$

即有 $|f(z)| > 0$ . 故在 $z_0$ 的 $\delta$ 邻域内 $f(z) \neq 0$ .

证法2 设 $z = x + \mathrm{i}y, z_0 = x_0 + \mathrm{i}y_0, f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，则 $f(z)$ 在 $z_0$ 连续 $\Leftrightarrow u(x, y)$ 与 $v(x, y)$ 在 $(x_0, y_0)$ 连续。由 $f(z_0) = u(x_0, y_0) + \mathrm{i}v(x_0, y_0) \neq 0$ 可知 $u(x_0, y_0)$ 与 $v(x_0, y_0)$ 之中必有一个不为零，不妨设 $u(x_0, y_0) \neq 0$ 。于是 $u(x_0, y_0) > 0$ （或 $< 0$ ），由高等数学中连续函数的保号定理可知，必有 $(x_0, y_0)$ 的一个邻域，在此邻域内 $u(x, y) > 0$ （或 $< 0$ ）。从而在 $z_0 = x_0 + \mathrm{i}y_0$ 的这个邻域内 $f(z) \neq 0$ 。

例1.15 试证 $\arg z$ 在原点与负实轴上不连续.

证 令 $f(z) = \arg z$ ，由于 $f(0)$ 无定义，所以 $f(z) = \arg z$ 在原点不连续。

设 $z_0 \neq 0$ 为负实轴上任意一点，则 $f(z_0) = \arg z_0 = \pi$ 。不难看出（图1(a))当 $z$ 从上半平面趋于 $z_0$ 时， $f(z) = \arg z \to \pi$ ，即

$$
\lim _ {\begin{array}{c}x \rightarrow z _ {0}\\\operatorname{Im} z > 0\end{array}} f (z) = \lim _ {\begin{array}{c}x \rightarrow z _ {0}\\\operatorname{Im} z > 0\end{array}} \arg z = \pi
$$

当 $z$ 从下半平面趋于 $z_0$ 时， $f(z) = \arg z \to -\pi$ ，即

$$
\lim _ {\begin{array}{c}x \rightarrow z _ {0}\\\operatorname{Im} x <   0\end{array}} f (z) = \lim _ {\begin{array}{c}x \rightarrow z _ {0}\\\operatorname{Im} x <   0\end{array}} \arg z = - \pi
$$

故 $\lim_{z\to z_0}f(z)$ 不存在， $f(z)$ 在 $z_0$ 点不连续。再由 $z_0$ 的任意性可知结

论成立，

注1 此题若将 $f(z)$ 的连续性问题转化为实虚部二元实函数的连续性问题，则论证过程比较复杂。

注2 函数 $f(z) = \arg z$ 在除去原点与负实轴的 $z$ 平面上处处连续。事实上，任取 $z_{1} \neq 0$ 且不在负实轴上，对于任意给定的 $\varepsilon > 0$ ，取 $\delta = |z_{1}| \sin \varepsilon > 0$ ，当 $|z - z_{1}| < \delta$ 时总有不等式 $|\arg z - \arg z_{1}| < \varepsilon$ （参见图1(b)）。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/ae3b901942c205fbab095831e75682b33c2a9bcfca8633da47c8dc6c513beaac.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/5eaf6ae49e90d2a08df88da964c11fd54115fe4c18c1506a4cdae98644d0a506.jpg)



(b)



图1


例1.16 试讨论下式定义的函数的连续性：

$$
f (z) = \left\{ \begin{array}{l l} \frac {1}{2 \varphi}, & \text {当} z = r (\cos \varphi + \mathrm{i} \sin \varphi), r > 0, 0 <   \varphi \leqslant 2 \pi ; \\ 2 \pi , & \text {当} z = 0 \end{array} \right.
$$

【分析】对于实变量分段函数的连续性问题,一般是用定义讨论它在分段点处的连续性,而在分段点外只须考虑每段上相应函数的连续性.复变量的分段函数也不例外,这里的分段点相当于z=0及 $\varphi=0$ ,即原点与正实轴.

解 首先, 容易看出 $z = 0$ 是 $f(z)$ 的不连续点. 因为 $f(0) = 2\pi$ , 当 $z$ 沿着正虚轴趋于原点时恒有

$$
\begin{array}{r l} | f (z) - f (0) | & = \left| \frac {1}{2 \varphi} - 2 \pi \right| = \\ & \left| \frac {1}{\pi} - 2 \pi \right| = 2 \pi - \frac {1}{\pi} \end{array}
$$

不能任意地小。

其次，正实轴上的每一点 $z_0$ 也是 $f(z)$ 的不连续点，因为 $z_0 = z_0(\cos 2\pi + \mathrm{i}\sin 2\pi)$ ， $f(z_0) = \frac{1}{4\pi}$ ，当 $z = r(\cos \varphi + \mathrm{i}\sin \varphi)$ 从第一象限内趋向于 $z_0$ 时， $0 < \varphi < \frac{\pi}{2}$ ， $\varphi \to 0$ 并且

$$
\begin{array}{r l}| f (z) - f (z _ {0}) |&= \left| \frac {1}{2 \varphi} - \frac {1}{4 \pi} \right| =\\&\frac {2 \pi - \varphi}{4 \pi \varphi} > \frac {1}{4 \varphi} \rightarrow \infty\end{array}
$$

除了上述两种情况外， $f(z)$ 处处连续。事实上，若以 $z_{1} = r_{1}(\cos \varphi_{1} + \mathrm{i}\sin \varphi_{1})$ 表示任何非原点，非正实轴上的点，即 $r_1 > 0$ 且 $0 < \varphi_{1} < 2\pi$ ，那么

$$
\left| f (z) - f \left(z _ {1}\right) \right| = \left| \frac {1}{2 \varphi} - \frac {1}{2 \varphi_ {1}} \right| = \frac {\left| \varphi - \varphi_ {1} \right|}{2 \varphi \varphi_ {1}}
$$

如图1(b)所示，考虑 $|z - z_1| < \delta, OA$ 与 $OB$ 是圆周 $|\zeta - z_1| = \delta$ 的两条切线。显然有 $|\varphi - \varphi_1| < \arcsin \frac{\delta}{r_1}$ ，而且可以选取 $\delta > 0$ 使得 $\varphi > \frac{\varphi_1}{2}$ 。因为，由 $|\varphi - \varphi_1| < \arcsin \frac{\delta}{r_1}$ 可知

$\varphi_{1} - \varphi < \arcsin \frac{\delta}{r_{1}}$ 或 $\varphi > \varphi_{1} - \arcsin \frac{\delta}{r_{1}}$ 

注意到 $\arcsin \frac{\delta}{r_1} \to 0 (\delta \to 0)$ , 只要 $0 < \arcsin \frac{\delta}{r_1} < \frac{\varphi_1}{2}$ 或 $0 < \delta < r_1 \sin \frac{\varphi_1}{2}$ , 便有 $\varphi > \varphi_1 - \frac{\varphi_1}{2} = \frac{\varphi_1}{2}$ .

于是当 $0 < \delta < r_{1}\sin \frac{\varphi_{1}}{2}$ 时

$$
\left| f (z) - f \left(z _ {1}\right) \right| = \frac {\left| \varphi - \varphi_ {1} \right|}{2 \varphi \varphi_ {1}} <   \frac {\arcsin \frac {\delta}{r _ {1}}}{\varphi_ {1} ^ {2}}
$$

令 $\frac{\arcsin\frac{\delta}{r_1}}{\varphi_1^2} < \varepsilon$ (任意给定的正数), 得 $\delta < r_1\sin (\varepsilon \varphi_1^2)$ . 取 $\delta' =$ $\min \left\{r_1 \sin \frac{\varphi_1}{2}, r_1 \sin (\varepsilon \varphi_1^2)\right\}$ , 可知对于任意给定的正数 $\varepsilon > 0$ , 总存在正数 $\delta'$ , 当 $|z - z_1| < \delta'$ 时有

$$
\left| f (z) - f \left(z _ {1}\right) \right| <   \varepsilon
$$

这就是我们所要证明的。

例 1.17 若以 $1, \omega_{1}, \omega_{2}, \cdots, \omega_{n-1}$ 表示 1 的 n 个 n 次根，试从

$$
z ^ {n - 1} + z ^ {n - 2} + \dots + z + 1 = (z - \omega_ {1}) (z - \omega_ {2}) \dots (z - \omega_ {n - 1})
$$

两端令 $z \to 1$ ，证明 $2^{n-1} \sin \frac{\pi}{n} \sin \frac{2\pi}{n} \cdots \sin \frac{(n-1)\pi}{n} = n$ .

【分析】1的n次根为 $\sqrt[n]{1}=\mathrm{e}^{\frac{2k\pi}{n}}(k=0,1,2,\cdots,n-1)$ ，这样 $\omega_{k}=\mathrm{e}^{\frac{2k\pi}{n}}$ ，而且不难看出 $1,\omega_{1},\omega_{2},\cdots,\omega_{n-1}$ 也是方程 $z^{n}-1=0$ 的n个根，所以

$$
z ^ {n} - 1 = (z - 1) (z - \omega_ {1}) \dots (z - \omega_ {n - 1})
$$

两边同除以 $(z - 1)$ 便得

$$
z ^ {n - 1} + z ^ {n - 2} + \dots + z + 1 =
$$

$$
(z - \omega_ {1}) (z - \omega_ {2}) \dots (z - \omega_ {n - 1})
$$

上式左边当 $z \to 1$ 时极限为 $n$ , 而右端当 $z \to 1$ 时极限为 $(1 - \omega_1)(1 - \omega_2) \cdots (1 - \omega_{n-1})$ . 我们只须利用复数的乘法验证 $(1 - \omega_1)(1 - \omega_2)$ 

$$
\omega_ {2}) \dots (1 - \omega_ {n - 1}) = 2 ^ {n - 1} \sin \frac {\pi}{n} \sin \frac {2 \pi}{n} \dots \sin \frac {(n - 1) \pi}{n}.
$$

证 从等式

$$
z ^ {n - 1} + z ^ {n - 2} + \dots + z + 1 = (z - \omega_ {1}) (z - \omega_ {2}) \dots (z - \omega_ {n - 1})
$$

两端令 $z \to 1$ 并利用多项式的连续性，可知

$$
n = (1 - \omega_ {1}) (1 - \omega_ {2}) \dots (1 - \omega_ {n - 1})
$$

因

$$
1 - \omega_ {k} = 1 - e ^ {\frac {2 k \pi}{n}} = 1 - \cos \frac {2 k \pi}{n} - i \sin \frac {2 k \pi}{n} =
$$

$2\sin^{2}\frac{k\pi}{n}-2\sin\frac{k\pi}{n}\cos\frac{k\pi}{n}$ （参见例1.3和例1.4）=

$$
2 \sin \frac {k \pi}{n} \left(\sin \frac {k \pi}{n} - \mathrm{icos} \frac {k \pi}{n}\right) =
$$

$$
2 \sin \frac {k \pi}{n} \left[ \cos \left(\frac {k \pi}{n} - \frac {\pi}{2}\right) + \mathrm{isin} \left(\frac {k \pi}{n} - \frac {\pi}{2}\right) \right]
$$

$$
(\text {三角表示式}) = 2 \sin \frac {k \pi}{n} \mathrm{e} ^ {\mathrm{i} \left(\frac {k \pi}{n} - \frac {\pi}{2}\right)}
$$

$(k=1,2,\cdots,n-1)$ (指数表示式)

所以

$$
(1 - \omega_ {1}) (1 - \omega_ {2}) \dots (1 - \omega_ {n - 1}) =
$$

$$
2 ^ {n - 1} \sin \frac {\pi}{n} \sin \frac {2 \pi}{n} \dots \sin \frac {(n - 1) \pi}{n} e ^ {i \left\{\frac {\pi}{n} (1 + 2 + \dots + n - 1) - (n - 1) \frac {\pi}{2} \right\}} =
$$

$$
2 ^ {n - 1} \sin \frac {\pi}{n} \sin \frac {2 \pi}{n} \dots \sin \frac {(n - 1) \pi}{n}
$$

故

$$
2 ^ {n - 1} \sin \frac {\pi}{n} \sin \frac {2 \pi}{n} \dots \sin \frac {(n - 1) \pi}{n} = n
$$

例 1.18 若 $p_{1}, p_{2}, \cdots, p_{n}$ 是不全为零的非负实数，试证明方程

$$
z ^ {n} - p _ {1} z ^ {n - 1} - p _ {2} z ^ {n - 2} - \dots - p _ {n - 1} z - p _ {n} = 0
$$

恰有一个正的实根.

【分析】由于 $p_1, p_2, \cdots, p_n$ 为不全为零的非负实数，而且结论要证明的是正实根的惟一存在性，我们可以把复数 $z$ 看作实变量，利用高等数学中连续函数的零点定理（或根的存在性定理）去证明。此时，若令 $g(z) = z^n - p_1 z^{n-1} - p_2 z^{n-2} - \cdots - p_{n-1} z - \cdots - p_n$ ，则必须找两实数 $a$ 与 $b$ 使连续函数 $g(z)$ 满足 $g(a) g(b) < 0 (g(a)$ 与 $g(b)$ 异号 $\Rightarrow a$ 与 $b$ 之间至少有一根）。而且 $g(z)$ 具有单调性（用来证明只有一个根），这样做不难看出，直接考察 $g(z)$ 是比较困难的。将 $g(z) = 0$ 稍作变形（两边同除以 $z^n$ ），我们可考虑函数

$$
f (z) = \frac {p _ {1}}{z} + \frac {p _ {2}}{z ^ {2}} + \dots + \frac {p _ {n}}{z ^ {n}}
$$

把 $g(z) = 0$ 转化为 $f(z) - 1 = 0$ .

证 令 $f(z) = \frac{p_1}{z} + \frac{p_2}{z^2} + \cdots + \frac{p_n}{z^n}$ ，注意到 $p_1, p_2, \cdots, p_n$ 是不全为零的非负实数，不难推知，函数 $f(z)$ 在正实轴 $0 < z < +\infty$ 上的函数值从 $+\infty$ 严格单调下降到 0，即 $f(z)$ 在 $(0, +\infty)$ 上单调递减且

$$
\lim _ {\begin{array}{c}z \rightarrow 0\\z > 0\end{array}} f (z) = + \infty , \quad \lim _ {\begin{array}{c}x \rightarrow + \infty\\t > 0\end{array}} f (z) = 0
$$

所以， $f(z) - 1$ 在 $(0, +\infty)$ 上的函数值从 $+\infty$ 严格单调下降到-1.故 $f(z) - 1 = 0$ 恰有一个正的实根 $\xi$ .由于

$$
z ^ {n} - p _ {1} z ^ {n - 1} - p _ {2} z ^ {n - 2} - \dots - p _ {n - 1} z - p _ {n} = z ^ {n} [ 1 - f (z) ]
$$

从而方程

$$
z ^ {n} - p _ {1} z ^ {n - 1} - p _ {2} z ^ {n - 2} - \dots - p _ {n - 1} z - p _ {n} = 0
$$

恰有一个正的实根 $\xi$ ，而且

$$
z ^ {n} - p _ {1} z ^ {n - 1} - p _ {2} z ^ {n - 2} - \dots - p _ {n - 1} z - p _ {n} \left\{ \begin{array}{l l} > 0, & \text {当} z > \xi \\ = 0, & \text {当} z = \xi \\ <   0, & \text {当} z <   \xi \end{array} \right.
$$

结论得证.

## 二、习题一

1. 求下列复数的实部与虚部：

(1) $\frac{\eta - \cos\theta}{\eta + \cos\theta}$ , 其中 $\eta = e^{i\varphi}$ ;

(2) $\left(\frac{1-\mathrm{i}}{1+\mathrm{i}}\right)^{2n}$ ，其中n为自然数。

2. 设 $n$ 为自然数, 证明等式:

$$
(1) (1 + \cos \theta + \mathrm{i} \sin \theta) ^ {n} = 2 ^ {n} \cos^ {n} \left(\frac {\theta}{2}\right) \left(\cos \frac {n \theta}{2} + \mathrm{i} \sin \frac {n \theta}{2}\right);
$$

(2) $\left(\frac{1 + \mathrm{i}\tan\theta}{1 - \mathrm{i}\tan\theta}\right)^n = \frac{1 + \mathrm{i}\tan n\theta}{1 - \mathrm{i}\tan n\theta} (\theta \neq k\pi + \frac{\pi}{2}, k$ 为整数）

3. 设 $|z| = 1$ ，试证 $\left|\frac{az + b}{b^*z + a^*}\right| = 1$ .

4. 解下列方程：
(1) $z^{2}-4iz-(4-9i)=0;$ (2) $(1+z)^{5}=(1-z)^{5}.$ 

5. 证明恒等式

$\left|1 - z_1^* z_2\right|^2 - \left|z_1 - z_2\right|^2 = (1 - |z_1|^2)(1 - |z_2|^2)$ . 

6. 证明不等式：

(1) $|z_1 + z_2| \geqslant \frac{1}{2} (|z_1| + |z_2|)\left|\frac{z_1}{|z_1|} + \frac{z_2}{|z_2|}\right|$ ; 

(2) $\left|\frac{z}{|z|}-1\right|\leqslant|\arg z|$ ; 

(3) $|z - 1| \leqslant ||z| - 1| + |z||\arg z|$ . 

7. 指出下列各题中点 $z$ 的轨迹或所在范围，并作图。

(1). $|z - 2| + |z + 2| = 5$ ; (2) $|z - 2| - |z + 2| > 3$ ; (3) $|z| = \operatorname{Re}(z) + 1$ ; (4) $|2z| > |1 + z^2|$ ; (5) $0 < \arg \frac{z - 1}{z + 1} < \frac{\pi}{6}$ ; (6) $\left|\frac{z - 2}{z + 2}\right| < 3$ . 

8. 试证明以 $z_{1}, z_{2}, z_{3}$ 为顶点的三角形面积等于

$$
\frac {1}{2} \left| z _ {2} - z _ {3} \right| ^ {2} \operatorname{Im} \left\{\frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}} \right\}
$$

的绝对值，

9. 证明满足下述条件

$$
z _ {1} + z _ {2} + z _ {3} + z _ {4} = 0, | z _ {1} | = | z _ {2} | = | z _ {3} | = | z _ {4} | = 1
$$

的四点 $z_{1}, z_{2}, z_{3}, z_{4}$ 是内接于单位圆周上的一个矩形的顶点，或者两两重合。

10. 证明复平面上的圆周方程可写成

$$
\alpha z z ^ {*} + \beta z ^ {*} + \beta^ {*} z + \gamma = 0
$$

其中 $\alpha, \gamma$ 为实数， $\alpha \neq 0, \beta$ 为复数，且 $|\beta|^2 > \alpha \gamma$ .

11. 对于映射 $w = \frac{1}{z}$ , 求出

(1) 曲线 $x = C, y = C, |z| = R, \arg z = \alpha, |z - 1| = 1$ 的像；

(2) 直线 u = C, v = C 的原像.

12. 对于映射 $w = z - \frac{1}{z}$ , 求出圆周 $|z| = R(R > 0)$ 的象.

13. 试证两向量 $\overrightarrow{oz_1}(z_1 = x_1 + \mathrm{i}y_1)$ 与 $\overrightarrow{oz_2}(z_2 = x_2 + \mathrm{i}y_2)$ 互相垂直的充要条件是 $z_1z_2^* + z_1^* z_2 = 0$ .

14. 讨论下列函数在原点的连续性.

(1) $f(z) = \begin{cases} \frac{xy}{x^2 + y^2}, & z \neq 0 \\ 0, & z = 0; \end{cases}$ 

(2) $f(z) = \begin{cases} \frac{z\operatorname{Re}(z)}{|z|}, & z \neq 0 \\ 0, & z = 0. \end{cases}$ 

15. 试证明连续函数 $f(z)$ 的模也是连续的。

16. 试讨论下列(定义的)函数的连续性：

$$
(1) f (z) = \left\{ \begin{array}{l l} 0, & \text {当} z = 0, \\ \varphi , & \text {当} z = r (\cos \varphi + \mathrm{i} \sin \varphi), r > 0, 0 \leqslant \varphi <   2 \pi ; \end{array} \right.
$$

(2) $f(z) = \begin{cases} 0, & \text{当 } z = 0 \\ \sin \varphi, & \text{当 } z = r(\cos \varphi + \mathrm{i}\sin \varphi), \\ r > 0, & 0 \leqslant \varphi < 2\pi. \end{cases}$ 

17. 若 $z_0$ 是方程

$$
z ^ {n} + a _ {1} z ^ {n - 1} + a _ {2} z ^ {n - 2} + \dots + a _ {n - 1} z + a _ {n} = 0
$$

的根，试证明 $|z_0|$ 不大于方程

$$
z ^ {n} - | a _ {1} | z ^ {n - 1} - | a _ {2} | z ^ {n - 2} - \dots - | a _ {n - 1} | z - | a _ {n} | = 0
$$

的正实根.

18. 若 $p_0 > p_1 > \dots > p_n > 0$ ，试证方程

$$
p _ {0} + p _ {1} z + p _ {2} z ^ {2} + \dots + p _ {n} z ^ {n} = 0
$$

的根是分布在单位闭圆 $|z| \leqslant 1$ 以外.

## 第二章 解析函数

## 一、典型题分析

例 2.1 下列函数在何处可导?何处解析?

(1) $f(z) = 2x^{3} + 3y^{3}i;$ 

(2) $f(z) = \sin x\cosh y + \mathrm{icos}x\sinh y$ 

【分析】利用函数可导与解析的充要条件，注意可导与解析之间的关系．常记 $z = x + \mathrm{i}y$ ， $f(z) = u(x,y) + \mathrm{i}v(x,y)$ 

解（1）因 $u = 2x^3, v = 3y^3$ 在复平面上可微且 $\frac{\partial u}{\partial x} = 6x^2$ ， $\frac{\partial u}{\partial y} = 0, \frac{\partial v}{\partial x} = 0, \frac{\partial v}{\partial y} = 9y^2$ ，从而当且仅当 $6x^2 = 9y^2$ 或 $\sqrt{2}x \pm \sqrt{3}y = 0$ 时，柯西一黎曼方程 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 成立。故函数 $f(z) = 2x^3 + 3y^3\mathrm{i}$ 在直线 $\sqrt{2}x \pm \sqrt{3}y = 0$ 上每一点都可导，但在复平面上处处不解析。

(2) 由于 $u = \sin x\cosh y, v = \cos x\sinh y$ 且 $\frac{\partial u}{\partial x} = \cos x\cosh y,$ $\frac{\partial u}{\partial y} = \sin x\sinh y, \frac{\partial v}{\partial x} = -\sin x\sinh y, \frac{\partial v}{\partial y} = \cos x\cosh y$ 均为连续函数，所以 $u, v$ 可微而且不难看出柯西一黎曼方程 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 在复平面上处处成立。故函数 $f(z) = \sin x\cosh y + i\cos x\sinh y$ 在复平面上处处可导，处处解析。

例2.2 设 $f(x) = \frac{z}{1 - z}$ ，试证当 $|z| < 1$ 时

$$
\operatorname{Re} \left\{1 + \frac {z f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \right\} > 0.
$$

【分析】容易看出，函数 $f(z) = \frac{z}{1 - z}$ 在圆 $|z| < 1$ 内解析，并且

$$
f ^ {\prime} (z) = \frac {1}{(1 - z) ^ {2}} \neq 0, f ^ {\prime \prime} (z) = \frac {2}{(1 - z) ^ {3}}
$$

这样只须求出 $1 + z\frac{f''(z)}{f'(z)}$ 的实部验证结论.

证 当 $|z| < 1$ 时 $f'(z) = \frac{1}{(1 - z)^2} \neq 0$ 且 $1 + z\frac{f''(z)}{f'(z)} = \frac{1 + z}{1 - z}$ . 于是

$$
\begin{array}{r l} \operatorname{Re} \left\{1 + z \frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \right\} & = \operatorname{Re} \left\{\frac {1 + z}{1 - z} \right\} = \operatorname{Re} \left\{\frac {(1 + z) (1 - z ^ {*})}{| 1 - z | ^ {2}} \right\} = \\ & \frac {\operatorname{Re} \left\{1 + z - z ^ {*} - z z ^ {*} \right\}}{| 1 - z | ^ {2}} = \\ & \frac {1 - | z | ^ {2}}{| 1 - z | ^ {2}} > 0 \quad (| z | <   1) \end{array}
$$

若利用三角不等式 $|1 - z| \leqslant 1 + |z|$ ，则有较强的结论：当 $z| < 1$ 时 $\operatorname{Re}\left\{1 + \frac{zf''(z)}{f'(z)}\right\} \geqslant \frac{1 - |z|}{1 + |z|} > 0.$ 

例 2.3 证明函数 $f(z)=z\mathrm{Re}(z)$ 仅在点 z=0 可导，并求 $f'(0)$ .

证法1（利用可导的充要条件）由于 $f(z) = (x + \mathrm{i}y)x = x^2$ + $xy\mathrm{i}$ ，于是 $u = x^2, v = xy$ ，并且

$$
\frac {\partial u}{\partial x} = 2 x, \quad \frac {\partial u}{\partial y} = 0, \quad \frac {\partial v}{\partial x} = y, \quad \frac {\partial v}{\partial y} = x
$$

由此易知， $u, v$ 在复平面上处处可微并且柯西一黎曼方程仅在点 $z = 0$ 处成立，所以 $f(z) = z\mathrm{Re}(z)$ 仅在点 $z = 0$ 可导。再由公式 $f'(0) = u_x(0, 0) + \mathrm{i}v_x(0, 0)$ 可知 $f'(0) = 0$ 。

证法2（用定义）因 $\lim_{z\to 0}\frac{f(z) - f(0)}{z - 0} = \lim_{z\to 0}\frac{z\mathrm{Re}(z)}{z} =$ $\lim_{z\to 0}\mathrm{Re}(z) = 0$ ，所以 $f(z) = z\mathrm{Re}(z)$ 在点 $z = 0$ 可导并且 $f^{\prime}(0)$ $= 0.$ 

但当 $z_0 \neq 0$ 时

$$
\begin{array}{r l} \frac {f (z) - f (z _ {0})}{z - z _ {0}} & = \frac {z \mathrm{Re} (z) - z _ {0} \mathrm{Re} (z _ {0})}{z - z _ {0}} = \\ & \mathrm{Re} (z) + z _ {0} \frac {\mathrm{Re} (z) - \mathrm{Re} (z _ {0})}{z - z _ {0}} \end{array}
$$

而 $\lim_{z\to x_0}\frac{\operatorname{Re}(z) - \operatorname{Re}(z_0)}{z - z_0}$ 不存在（因为当 $z$ 沿直线 $\operatorname{Re}(z) = \operatorname{Re}(z_0)$ 与 $\operatorname{Im}(z) = \operatorname{Im}(z_0)$ 趋于 $z_0$ 时，相应的极限值分别为0和1），所以当 $z\to z_0$ 时 $\frac{f(z) - f(z_0)}{z - z_0}$ 的极限不存在．这说明 $f(z) = z\mathrm{Re}(z)$ 仅在点 $z = 0$ 可导．

例2.4 证明函数 $f(z) = \sqrt{|xy|}$ 在点 $z = 0$ 满足柯西一黎曼方程但在点 $z = 0$ 不可导，

证 函数 $f(z) = \sqrt{|xy|}$ 的实、虚部分别为 $u(x, y) = \sqrt{|xy|}$ , $v(x, y) = 0$ . 因为

$$
\begin{array}{l}u _ {x} (0, 0) = \lim _ {x \rightarrow 0} \frac {u (x , 0) - u (0 , 0)}{x - 0} = 0 = v _ {y} (0, 0)\\u _ {y} (0, 0) = \lim _ {y \rightarrow 0} \frac {u (0 , y) - u (0 , 0)}{y - 0} = 0 = - v _ {x} (0, 0)\end{array}
$$

所以柯西一黎曼方程在点 $z = 0$ 成立。但是当 $z$ 沿第一象限内的射线 $y = kx$ 趋于零时

$$
\frac {f (z) - f (0)}{z - 0} = \frac {\sqrt {| x y |}}{x + \mathrm{i} y} \rightarrow \frac {\sqrt {k}}{1 + \mathrm{i} k}
$$

随 $k$ 变化，故 $\lim_{z\to 0}\frac{f(z) - f(0)}{z - 0}$ 不存在，函数 $f(z) = \sqrt{|xy|}$ 在点 $z = 0$ 不可导.

例2.5 设 $f(z) = my^3 + nx^2y + \mathrm{i}(x^3 + lxy^2)$ 为解析函数，

试确定 $l, m, n$ 的值.

解 [利用函数解析的充要条件] 由于 $u = my^3 + nx^2y, v = x^3 + lxy^2$ 在复平面上可微且 $\frac{\partial u}{\partial x} = 2nxy, \frac{\partial u}{\partial y} = 3my^2 + nx^2,$ $\frac{\partial v}{\partial x} = 3x^2 + ly^2, \frac{\partial v}{\partial y} = 2lxy.$ 从而要使 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x},$ 只需

$$
2 n x y = 2 l x y, 3 m y ^ {2} + n x ^ {2} = - 3 x ^ {2} - l y ^ {2}
$$

因此当 $n = l, n = -3, 3m = -l$ ，或 $l = n = -3, m = 1$ 时 $f(z)$ 为解析函数。

注 本题的函数 $f(z) = y^3 - 3x^2y + \mathrm{i}(x^3 - 3xy^2) = \mathrm{i}x^3$ .

例2.6 设 $D$ 是关于实轴对称的区域，证明函数 $f(z)$ 与 $f^{*}(z^{*})$ 在 $D$ 内是同时解析的。

【分析】由于区域 $D$ 关于实轴对称，则 $z \in D \Leftrightarrow z^{*} \in D$ . 我们可分别利用函数解析的充要条件与定义给出二种证明.

证法1 设 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，则 $f^{*}(z^{*}) = u(x, -y) - \mathrm{i}v(x, -y) \stackrel{\text{def}}{=} \varphi(x, y) + \mathrm{i}\psi(x, y)$ 

$f(z)$ 在 $D$ 内解析 $\Leftrightarrow u(x, y), v(x, y)$ 在 $D$ 内可微且

$$
u _ {x} (x, y) = v _ {y} (x, y),
$$

$$
u _ {y} (x, y) = - v _ {x} (x, y)
$$

由于 $\varphi(x, y) = u(x, -y)$ , $\psi(x, y) = -v(x, -y)$ 并且

$$
\frac {\partial \varphi}{\partial x} = u _ {x} (x, - y), \quad \frac {\partial \varphi}{\partial y} = - u _ {y} (x, - y)
$$

$$
\frac {\partial \psi}{\partial x} = - v _ {x} (x, - y), \quad \frac {\partial \psi}{\partial y} = v _ {y} (x, - y)
$$

不难推知，当 $f(z)$ 在 $D$ 内解析时， $\varphi(x, y), \psi(x, y)$ 在 $D$ 内也可微且 $\frac{\partial \varphi}{\partial x} = \frac{\partial \psi}{\partial y}, \frac{\partial \varphi}{\partial y} = -\frac{\partial \psi}{\partial x}$ ，即 $f^*(z^*)$ 在 $D$ 内解析，反之亦然。

证法2 令 $g(z) = f^{*}(z^{*})$ ，则

$$
\begin{array}{r l} \lim _ {z \to z _ {0}} \frac {g (z) - g (z _ {0})}{z - z _ {0}} & = \lim _ {z \to z _ {0}} \frac {f ^ {*} (z ^ {*}) - f ^ {*} (z _ {0} ^ {*})}{z - z _ {0}} = \\ & \quad \lim _ {z \to z _ {0}} \left(\frac {f (z ^ {*}) - f (z _ {0} ^ {*})}{z ^ {*} - z _ {0} ^ {*}}\right) ^ {*} \end{array}
$$

若 $f(z)$ 在 $z_0$ 点可导，则由上式可知 $g(z) = f^*(z^*)$ 在点 $z_0$ 可导并且 $g'(z_0) = (f'(z_0^*))^*$ . 反之若 $g(z)$ 在点 $z_0$ 可导，则 $f(z) = g^*(z^*)$ 在点 $z_0$ 可导，再利用解析函数的定义可知 $f(z)$ 与 $f'(z^*)$ 在 $D$ 内是同时解析的。

例2.7 若函数 $f(z)$ 在区域 $D$ 内解析且 $|f(z)|$ 在 $D$ 内为常数，试证 $f(z)$ 在 $D$ 内必为常数。

【分析】设 $f(z) = u + \mathrm{i}v$ ，由题设条件 $\left|f(z)\right|^2 = u^2 + v^2 =$ 常数出发，应用柯西-黎曼方程证明 $u$ 是常数， $v$ 也是常数。

证 设 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ , 则 $f(z)$ 在 $D$ 内解析 $\Leftrightarrow u$ , $v$ 在 $D$ 内可微且满足柯西一黎曼方程 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ . 再若 $|f(z)| = C$ (常数) $(z \in D)$ , 则有 $u^2 + v^2 = C^2$ , 两边分别对 $x, y$ 求偏导得

$$
\left\{ \begin{array}{l} u \frac {\partial u}{\partial x} + v \frac {\partial v}{\partial x} = 0 \\ u \frac {\partial u}{\partial y} + v \frac {\partial v}{\partial y} = 0 \end{array} \right.
$$

结合柯西－黎曼方程知

$$
\left\{ \begin{array}{l} u \frac {\partial u}{\partial x} + v \frac {\partial v}{\partial x} = 0 \\ - u \frac {\partial v}{\partial x} + v \frac {\partial u}{\partial x} = 0 \end{array} \right.
$$

此方程组的系数行列式为 $\left| \begin{array}{cc}u & v\\ v & -u \end{array} \right| = -(u^2 +v^2).$ 

若 $u^2 + v^2 = C^2 = 0$ ，则 $u = v \equiv 0$ ，即 $f(z) \equiv 0 (z \in D)$ ；

若 $u^2 + v^2 = C^2 \neq 0$ ，则上面方程组只有零解，即 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial x} = 0$ 。再结合柯西—黎曼方程得 $\frac{\partial u}{\partial x} = \frac{\partial u}{\partial y} = \frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} = 0$ 。又因 $u, v$ 在 $D$ 内可微，故在 $D$ 内有

$$
\mathrm{d} u = \frac {\partial u}{\partial x} \mathrm{d} x + \frac {\partial u}{\partial y} \mathrm{d} y = 0,
$$

$$
\mathrm{d} v = \frac {\partial v}{\partial x} \mathrm{d} x + \frac {\partial v}{\partial y} \mathrm{d} y = 0
$$

从而在 $D$ 内 $\pmb{u}$ 与 $\pmb{v}$ 均为常数，这样 $f(z)$ 在 $D$ 内也必为常数。

例2.8 若 $f(z) = u + \mathrm{i}v$ 为解析函数， $s$ 与 $n$ 是两个互相垂直的单位向量，从 $s$ 按逆时针方向旋转 $\frac{\pi}{2}$ 能重合于 $n$ ，则有

$$
\frac {\partial u}{\partial s} = \frac {\partial v}{\partial n}, \quad \frac {\partial u}{\partial n} = - \frac {\partial v}{\partial s}
$$

$\left(\frac{\partial}{\partial s}\right.$ 与 $\frac{\partial}{\partial n}$ 分别表示沿 $s, n$ 的方向导数）.

【分析】我们知道复数可以用向量表示，单位向量就是模为1的复数。这样可设 $s=e^{i\alpha}=\cos\alpha+i\sin\alpha$ （向量s与实轴正向之间的夹角为 $\alpha$ ），则由题意， $n=e^{i\alpha}\cdot e^{\frac{\pi}{2}i}=-\sin\alpha+icos\alpha$ 。 $f(z)=u+iv$ 解析 $\Leftrightarrow u,v$ 可微且满足柯西—黎曼方程。于是，只须利用高等数学中方向导数的计算公式验证结论即可。

证 函数 $f(z) = u + \mathrm{i}v$ 解析 $\Leftrightarrow u, v$ 可微且满足

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

设 $s = \mathrm{e}^{\mathrm{i}\alpha} = \cos \alpha +\mathrm{i}\sin \alpha$ ，则 $n = \mathrm{e}^{\mathrm{i}\alpha}\cdot \mathrm{e}^{\frac{\pi}{2}\mathrm{i}} = -\sin \alpha +\mathrm{i}\cos \alpha .$ 由方向导数的计算公式可知

$$
\frac {\partial u}{\partial s} = \frac {\partial u}{\partial x} \cos \alpha + \frac {\partial u}{\partial y} \sin \alpha , \quad \frac {\partial u}{\partial n} = - \frac {\partial u}{\partial x} \sin \alpha + \frac {\partial u}{\partial y} \cos \alpha
$$

$$
\frac {\partial v}{\partial s} = \frac {\partial v}{\partial x} \cos \alpha + \frac {\partial \dot {v}}{\partial y} \sin \alpha , \quad \frac {\partial v}{\partial n} = - \frac {\partial v}{\partial x} \sin \alpha + \frac {\partial v}{\partial y} \cos \alpha
$$

再结合柯西 — 黎曼方程便有

$$
\frac {\partial u}{\partial s} = \frac {\partial v}{\partial n}, \quad \frac {\partial u}{\partial n} = - \frac {\partial v}{\partial s}
$$

例 2.9 证明柯西—黎曼方程的极坐标形式是

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \frac {\partial v}{\partial \theta}, \frac {\partial v}{\partial r} = - \frac {1}{r} \frac {\partial u}{\partial \theta}
$$

【分析】直角坐标系下的柯西一黎曼方程是 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ . 要证明此题，很自然地必须利用直角坐标与极坐标的关系： $x = r\cos \theta, y = r\sin \theta.$ 

证 因为

$$
\frac {\partial u}{\partial r} = \frac {\partial u}{\partial x} \frac {\partial x}{\partial r} + \frac {\partial u}{\partial y} \frac {\partial y}{\partial r} = \cos \theta \frac {\partial u}{\partial x} + \sin \theta \frac {\partial u}{\partial y}\tag{1}
$$

$$
\frac {\partial u}{\partial \theta} = \frac {\partial u}{\partial x} \frac {\partial x}{\partial \theta} + \frac {\partial u}{\partial y} \frac {\partial y}{\partial \theta} = - r \sin \theta \frac {\partial u}{\partial x} + r \cos \theta \frac {\partial u}{\partial y}\tag{2}
$$

$$
\frac {\partial v}{\partial r} = \frac {\partial v}{\partial x} \frac {\partial x}{\partial r} + \frac {\partial v}{\partial y} \frac {\partial y}{\partial r} = \cos \theta \frac {\partial v}{\partial x} + \sin \theta \frac {\partial v}{\partial y}\tag{3}
$$

$$
\frac {\partial v}{\partial \theta} = \frac {\partial v}{\partial x} \frac {\partial x}{\partial \theta} + \frac {\partial v}{\partial y} \frac {\partial y}{\partial \theta} = - r \sin \theta \frac {\partial v}{\partial x} + r \cos \theta \frac {\partial v}{\partial y}\tag{4}
$$

利用 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ ，比较上面的式(1)、式(4)和式(2)、式(3)，即得极坐标形式的柯西—黎曼方程

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \frac {\partial v}{\partial \theta}, \quad \frac {\partial v}{\partial r} = - \frac {1}{r} \frac {\partial u}{\partial \theta}
$$

例 2.10 试利用极坐标形式的柯西—黎曼方程,证明

$$
f ^ {\prime} (z) = \frac {r}{z} \left(\frac {\partial u}{\partial r} + i \frac {\partial v}{\partial r}\right)
$$

【分析】在直角坐标系下， $f'(z)=\frac{\partial u}{\partial x}+i\frac{\partial v}{\partial x}$ . 要证明结论，只须利用直角坐标与极坐标的关系.

证 我们知道 $u, v$ 的一阶偏导数满足例2.9解答中的关系式．由式(1)、式(2)可解出 $\frac{\partial u}{\partial x}$ 

$$
\frac {\partial u}{\partial x} \left(= \frac {\partial v}{\partial y}\right) = \cos \theta \frac {\partial u}{\partial r} - \frac {1}{r} \sin \theta \frac {\partial u}{\partial \theta}
$$

(利用极坐标形式的柯西－黎曼方程)=

$$
\cos \theta \frac {\partial u}{\partial r} + \sin \theta \frac {\partial v}{\partial r}
$$

同样由式(3)、式(4)可解出 $\frac{\partial v}{\partial x}$ 

$$
\frac {\partial v}{\partial x} \left(= - \frac {\partial u}{\partial y}\right) = \cos \theta \frac {\partial v}{\partial r} - \frac {1}{r} \sin \theta \frac {\partial v}{\partial \theta}
$$

(利用极坐标形式的柯西－黎曼方程)=

$$
\cos \theta \frac {\partial v}{\partial r} - \sin \theta \frac {\partial u}{\partial r}
$$

于是

$$
\begin{array}{r l} {f ^ {\prime} (z) = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} =} \\ & {\left(\cos \theta   \frac {\partial u}{\partial r} + \sin \theta   \frac {\partial v}{\partial r}\right) +} \\ & {\mathrm{i} \left(\cos \theta   \frac {\partial v}{\partial r} - \sin \theta   \frac {\partial u}{\partial r}\right) =} \\ & {(\cos \theta - \mathrm{i} \sin \theta)   \frac {\partial u}{\partial r} + (\sin \theta + \mathrm{i} \cos \theta)   \frac {\partial v}{\partial r} =} \\ & {\frac {r}{z}   \frac {\partial u}{\partial r} + \frac {\mathrm{i} r}{z}   \frac {\partial v}{\partial r} (\text {注意} z = r (\cos \theta + \mathrm{i} \sin \theta)) =} \\ & {\frac {r}{z} \left(\frac {\partial u}{\partial r} + \mathrm{i}   \frac {\partial v}{\partial r}\right)} \end{array}
$$

例2.11 如果 $f(z) = u + \mathrm{i}v$ 是 $z$ 的解析函数，证明

$$
\left(\frac {\partial | f (z) |}{\partial x}\right) ^ {2} + \left(\frac {\partial | f (z) |}{\partial y}\right) ^ {2} = | f ^ {\prime} (z) | ^ {2}
$$

证 因 $f(z) = u + \mathrm{i}v$ 是 $z$ 的解析函数，所以 $u, v$ 可微且 $u_{x} = v_{y}, u_{y} = -v_{x}, f'(z) = u_{x} + \mathrm{i}v_{x} = u_{x} - \mathrm{i}u_{y}$ .

由 $|f(z)| = \sqrt{u^2 + v^2}$ 得

$$
\frac {\partial | f (z) |}{\partial x} = \frac {u u _ {x} + v v _ {x}}{\sqrt {u ^ {2} + v ^ {2}}}, \frac {\partial | f (z) |}{\partial y} = \frac {u u _ {y} + v v _ {y}}{\sqrt {u ^ {2} + v ^ {2}}}
$$

于是

$$
\left(\frac {\partial | f (z) |}{\partial x}\right) ^ {2} + \left(\frac {\partial | f (z) |}{\partial y}\right) ^ {2} =
$$

$$
\frac {u ^ {2} \left(u _ {x} ^ {2} + u _ {y} ^ {2}\right) + v ^ {2} \left(v _ {x} ^ {2} + v _ {y} ^ {2}\right) + 2 u v \left(u _ {x} v _ {x} + u _ {y} v _ {y}\right)}{u ^ {2} + v ^ {2}} =
$$

$$
\frac {u ^ {2} (u _ {x} ^ {2} + u _ {y} ^ {2}) + v ^ {2} (v _ {x} ^ {2} + v _ {y} ^ {2})}{u ^ {2} + v ^ {2}} = u _ {x} ^ {2} + u _ {y} ^ {2} = | f ^ {\prime} (z) | ^ {2}
$$

例2.12 若 $w = f(z) = R(\cos \Phi + \mathrm{i}\sin \Phi)$ 是 $z = x + \mathrm{i}y$ 的解析函数，试证明

$$
\frac {\partial R}{\partial x} = R \frac {\partial \Phi}{\partial y}, \frac {\partial R}{\partial y} = - R \frac {\partial \Phi}{\partial x}
$$

【分析】若令 $w = f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，则 $u = u(x, y) = R\cos \Phi, v = v(x, y) = R\sin \Phi$ ，且 $R$ 与 $\Phi$ 都是 $x, y$ 的函数。于是只要利用函数 $f(z)$ 解析的充要条件及复合函数的求导法则便可得到结论。

证 令 $f(z) = u + \mathrm{i}v$ ，则 $u = R\cos \Phi, v = R\sin \Phi$ 。由已知， $f(z)$ 解析 $\Leftrightarrow u, v$ 可微且满足柯西一黎曼方程：

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

于是利用复合函数的求导法则得

$$
\frac {\partial u}{\partial x} = \frac {\partial u}{\partial R} \frac {\partial R}{\partial x} + \frac {\partial u}{\partial \Phi} \frac {\partial \Phi}{\partial x} = \cos \Phi \frac {\partial R}{\partial x} - R \sin \Phi \frac {\partial \Phi}{\partial x}\tag{1}
$$

$$
\frac {\partial u}{\partial y} = \frac {\partial u}{\partial R} \frac {\partial R}{\partial y} + \frac {\partial u}{\partial \Phi} \frac {\partial \Phi}{\partial y} = \cos \Phi \frac {\partial R}{\partial y} - R \sin \Phi \frac {\partial \Phi}{\partial y}\tag{2}
$$

$$
\frac {\partial v}{\partial x} = \frac {\partial v}{\partial R} \frac {\partial R}{\partial x} + \frac {\partial v}{\partial \Phi} \frac {\partial \Phi}{\partial x} = \sin \Phi \frac {\partial R}{\partial x} + R \cos \Phi \frac {\partial \Phi}{\partial x}\tag{3}
$$

$$
\frac {\partial v}{\partial y} = \frac {\partial v}{\partial R} \frac {\partial R}{\partial y} + \frac {\partial v}{\partial \Phi} \frac {\partial \Phi}{\partial y} = \sin \Phi \frac {\partial R}{\partial y} + R \cos \Phi \frac {\partial \Phi}{\partial y}\tag{4}
$$

由式(1)、式(3)式可知

$$
\frac {\partial R}{\partial x} = \frac {\partial u}{\partial x} \cos \Phi + \frac {\partial v}{\partial x} \sin \Phi
$$

$$
R \frac {\partial \Phi}{\partial x} = - \frac {\partial u}{\partial x} \sin \Phi + \frac {\partial v}{\partial x} \cos \Phi
$$

由式(2)、式(4)可知

$$
\frac {\partial R}{\partial y} = \frac {\partial u}{\partial y} \cos \Phi + \frac {\partial v}{\partial y} \sin \Phi
$$

$$
R \frac {\partial \Phi}{\partial y} = - \frac {\partial u}{\partial y} \sin \Phi + \frac {\partial v}{\partial y} \cos \Phi
$$

再结合柯西一黎曼方程便有 $\frac{\partial R}{\partial x} = R\frac{\partial\Phi}{\partial y},\frac{\partial R}{\partial y} = -R\frac{\partial\Phi}{\partial x}.$ 

例 2.13 设 $z = x + iy$ ，试求（1） $|e^{i-2z}|$ ；（2） $|e^{z^2}|$ ；(3) $\mathrm{Re}(e^{\frac{1}{z}})$ .

【分析】由指数函数的定义, $e^{z}=e^{x+iy}=e^{x}(\cos y+\mathrm{i}\sin y)$ ，其模 $|e^{z}|=e^{x}$ ，实部 $\mathrm{Re}(e^{z})=e^{x}\cos y$ .

解 (1) 由 $\mathrm{e}^{\mathrm{i} - 2x} = \mathrm{e}^{\mathrm{i} - 2(x + \mathrm{i}y)} = \mathrm{e}^{-2x + \mathrm{i}(1 - 2y)}$ 得 $|\mathrm{e}^{\mathrm{i} - 2x}| = \mathrm{e}^{-2x}$ .

(2) 由 $\mathrm{e}^{x^2} = \mathrm{e}^{(x + \mathrm{i}y)^2} = \mathrm{e}^{x^2 - y^2 + 2xy}$ 得 $|\mathrm{e}^{x^2}| = \mathrm{e}^{x^2 - y^2}$ .

(3) 由 $\mathrm{e}^{1 / x} = \mathrm{e}^{\frac{1}{x + iy}} = \mathrm{e}^{\frac{x}{x^2 + y^2} + i\frac{-y}{x^2 + y^2}}$ 得

$$
\operatorname{Re} \left(\mathrm{e} ^ {\frac {1}{z}}\right) = \mathrm{e} ^ {\frac {x}{x ^ {2} + y ^ {2}}} \cos \frac {y}{x ^ {2} + y ^ {2}}.
$$

例2.14 求出下列复数的辐角主值：

(1) $\mathrm{e}^{2 + \mathrm{i}}$ ; (2) $\mathrm{e}^{2 - 3\mathrm{i}}$ ; (3) $\mathrm{e}^{3 + 4\mathrm{i}}$ ; (4) $\mathrm{e}^{-3 - 4\mathrm{i}}$ ; 

(5) $\mathrm{e}^{\mathrm{i}\alpha} - \mathrm{e}^{\mathrm{i}\beta}(0 \leqslant \beta < \alpha \leqslant 2\pi)$ . 

【分析】指数函数 $e^{x}=e^{x+iy}=e^{x}(\cos y+\mathrm{i}\sin y)$ 的辐角为 $Arge^{x}=y+2k\pi(k$ 为整数 $)$ ，其辐角主值 $arge^{x}$ 为区间 $(-π,π]$ 内的一个辐角。

解 (1) $\operatorname{Arge}^{2 + i} = 1 + 2k\pi, \operatorname{arge}^{2 + i} = 1$ 

(2) $\operatorname{Arge}^{2-3i} = -3 + 2k\pi, \operatorname{arge}^{2-3i} = -3$ 

(3) $\operatorname{Arge}^{3+4i} = 4 + 2k\pi, \operatorname{arge}^{3+4i} = 4 - 2\pi$ 

(4) $\operatorname{Arge}^{-3 - 4i} = -4 + 2k\pi, \operatorname{arge}^{-3 - 4i} = 2\pi - 4$ 

(5) 由于 $e^{i\alpha}-e^{i\beta}=\cos\alpha+i\sin\alpha-(\cos\beta+i\sin\beta)=$ 

$$
\begin{array}{l} (\cos \alpha - \cos \beta) + i (\sin \alpha - \sin \beta) = \\ - 2 \sin \frac {\alpha - \beta}{2} \sin \frac {\alpha - \beta}{2} + \\ 2 \mathrm{i} \cos \frac {\alpha + \beta}{2} \sin \frac {\alpha - \beta}{2} = \\ 2 \sin \frac {\alpha - \beta}{2} \left(- \sin \frac {\alpha + \beta}{2} + \mathrm{i} \cos \frac {\alpha + \beta}{2}\right) = \\ 2 \sin \frac {\alpha - \beta}{2} \left(\cos \frac {\pi + \alpha + \beta}{2} + \mathrm{i} \sin \frac {\pi + \alpha + \beta}{2}\right) \end{array}
$$

并且 $0 \leqslant \beta < \alpha \leqslant 2\pi, \sin \frac{\alpha - \beta}{2} > 0$ ，上式就是复数 $e^{i\alpha} - e^{i\beta}$ 的三角表示式。所以

$$
\operatorname{Arg} \left(\mathrm{e} ^ {\mathrm{i} \alpha} - \mathrm{e} ^ {\mathrm{i} \beta}\right) = \frac {\pi + \alpha + \beta}{2} + 2 k \pi
$$

当 $\alpha +\beta \leqslant \pi$ 时， $\arg (\mathrm{e}^{\mathrm{i}\alpha} - \mathrm{e}^{\mathrm{i}\beta}) = \frac{\pi + \alpha + \beta}{2}$ 

$$
\alpha + \beta > \pi
$$

$$
\arg \left(\mathrm{e} ^ {\mathrm{i} \alpha} - \mathrm{e} ^ {\mathrm{i} \beta}\right) = \frac {\pi + \alpha + \beta}{2} - 2 \pi =
$$

$$
\frac {\alpha + \beta - 3 \pi}{2}
$$

例2.15 试确定 $\tan z$ 的实部与虚部.

解 令 $z = x + \mathrm{i}y$ ，则

$$
\begin{array}{r l} \tan z & = \frac {\sin z}{\cos z} = \frac {\sin (x + \mathrm{i} y)}{\cos (x + \mathrm{i} y)} = \\ & \frac {\sin x \cosh y + \mathrm{i} \cos x \sinh y}{\cos x \cosh y - \mathrm{i} \sin x \sinh y} = \\ & \frac {\sin x \cos x + \mathrm{i} \sinh y \cosh y}{\cos^ {2} x \cosh^ {2} y + (1 - \cos^ {2} x) \sinh^ {2} y} = \\ & \frac {1}{2} \frac {\sin 2 x + \mathrm{i} \sinh 2 y}{\cos^ {2} x + \sinh^ {2} y} \end{array}
$$

故

$$
\operatorname{Re} (\tan z) = \frac {\sin 2 x}{2 (\cos^ {2} x + \sinh^ {2} y)}
$$

$$
\operatorname{Im} (\tan z) = \frac {\sinh 2 y}{2 \left(\cos^ {2} x + \sinh^ {2} y\right)}
$$

注 此解答用到了复三角和双曲函数的关系式以及与实三角和双曲函数类似的公式.

例 2.16 指出下面论断中的错误(贝努利(Bernoulli)悖论).

$$
\text { 命题 } \quad \text { 对于任意复数的   } z \neq 0, \infty , \mathrm{Ln} (- z) = \mathrm{Ln} z.
$$

$$
\text { 证明 } \quad \text { 因 } (- z) ^ {2} = z ^ {2}, \text { 所以 } \mathrm{Ln} (- z) ^ {2} = \mathrm{Ln} z ^ {2}\tag{1}
$$

$$
\text { 于是 } \quad \mathrm{Ln} (- z) + \mathrm{Ln} (- z) = \mathrm{Ln} z + \mathrm{Ln} z\tag{2}
$$

$$
\text { 所以 } \quad 2 \mathrm{Ln} (- z) = 2 \dot {\mathrm{Ln}} z\tag{3}
$$

$$
\text { 故得 } \quad \mathrm{Ln} (- z) = \mathrm{Ln} z\tag{4}
$$

解 这个命题不成立．因为若令 $\arg z = \varphi$ ，则当 $-\pi < \varphi \leqslant 0$ 时， $\arg (-z) = \varphi + \pi$ ；当 $0 < \varphi \leqslant \pi$ 时， $\arg (-z) = \varphi - \pi$ 。于是由对数函数的表达式可知

$$
\mathrm{Ln} z = \ln | z | + \mathrm{i} (\varphi + 2 k \pi)
$$

$$
\ln (- z) = \ln | z | + i [ \varphi + (2 k + 1) \pi ]
$$

其中 $k = 0, \pm 1, \pm 2, \cdots$ ，所以 $\mathrm{Ln}(-z) \neq \mathrm{Ln}z.$ 

上面证明步骤中(1)与(2)都正确,但(2)⇒(3)是错误的.因为Lnz可以看作一个集合 $G=\{\ln|z|+\mathrm{i}(\arg z+2k\pi);k=0,\pm1,\pm2,\cdots\}$ ，2Lnz则是由G中每个元素的2倍形成的集合 $2G=\{2[\ln|z|-\mathrm{i}(\arg z+2k\pi)]:k=0,\pm1,\pm2,\cdots\}$ ，而 $\mathrm{Ln}z+\mathrm{Ln}z$ 则是由两个相同集合G中各取一个元素相加所得的集合 $G+G=\{2\ln|z|+\mathrm{i}(\arg z+2k\pi)+\mathrm{i}(\arg z+2k_{1}\pi):k=0,\pm1,\pm2,\cdots,k_{1}=0,\pm1,\pm2,\cdots\}$ .显然集合2G是G+G的一个真子集合，所以 $\mathrm{Ln}z+\mathrm{Ln}z\neq2\mathrm{Ln}z$ .同理 $\mathrm{Ln}(-z)+\mathrm{Ln}(-z)\neq2\mathrm{Ln}(-z)$ .因此不能推导出2Lnz和 $2\mathrm{Ln}(-z)$ 相等.

例2.17 求下列各式的值：

(1) $1^{i}$ ; (2) $(-2)^{\sqrt{2}+i}$ ; (3) $(1-i)^{1+i}$ . 

【分析】 乘幂 $a^h$ 的值可按公式

$$
a ^ {b} = \mathrm{e} ^ {b \ln a} = \mathrm{e} ^ {b [ \ln | a | + \mathrm{i} (\arg a + 2 k \pi) ]} \quad (k = 0, \pm 1, \pm 2, \dots)
$$

求出．这个公式是由乘幂的定义与对数函数的表达式得到的．

解 (1) $1^{\mathrm{i}} = \mathrm{e}^{\mathrm{i}\mathrm{Ln}1} = \mathrm{e}^{\mathrm{i}[\ln 1 + \mathrm{i}(0 + 2k\pi)]} = \mathrm{e}^{\mathrm{i}(2k\pi)} = \mathrm{e}^{-2k\pi}$ 

$$
\begin{array}{r l} & \text {(2)} (- 2) ^ {\sqrt {2} + i} = e ^ {(\sqrt {2} + i) \ln (- 2)} = e ^ {(\sqrt {2} + i) [ \ln 2 + i (\pi + 2 k \pi) ]} = \\ & \quad \mathrm{e} ^ {\sqrt {2} \ln 2 - (2 k + 1) \pi + i [ \ln 2 + \sqrt {2} (2 k + 1) \pi ]} = \\ & \quad \mathrm{e} ^ {\sqrt {2} \ln 2 - (2 k + 1) \pi} \{\cos [ \ln 2 + \\ & \quad \sqrt {2} (2 k + 1) \pi ] + \mathrm{i} \sin [ \ln 2 + \\ & \quad \sqrt {2} (2 k + 1) \pi ] \} \\ & \text {(3)} (1 - i) ^ {1 + i} = e ^ {(1 + i) \ln (1 - i)} = e ^ {(1 + i) [ \ln \sqrt {2} + i (- \frac {\pi}{4} + 2 k \pi) ]} = \\ & \quad \mathrm{e} ^ {\ln \sqrt {2} + \frac {\pi}{4} - 2 k \pi + i [ \ln \sqrt {2} + 2 k \pi - \frac {\pi}{4} ]} = \\ & \quad \mathrm{e} ^ {\ln \sqrt {2} + \frac {\pi}{4} - 2 k \pi} \left\{\cos \left(\ln \sqrt {2} - \frac {\pi}{4}\right) + \right. \\ & \quad \left. \mathrm{i} \sin \left(\ln \sqrt {2} - \frac {\pi}{4}\right) \right\} \end{array}
$$

例2.18 解下列方程：

(1) $\sin z - \cos z = 2$ ; (2) $\sinh z = i$ ; (3) $|\tanh z| = 1$ . 

解 (1) 由于 $\sin z - \cos z = \sqrt{2} (\sin z\cos \frac{\pi}{4} -\cos z\sin \frac{\pi}{4})$ $= \sqrt{2}\sin \left(z - \frac{\pi}{4}\right)$ ，所以方程 $\sin z - \cos z = 2$ 等价于 $\sin \left(z - \frac{\pi}{4}\right) = \sqrt{2}$ 或 $z - \frac{\pi}{4} = \mathrm{Arcsin}\sqrt{2}$ .再由 $\operatorname {Arcsin}z =$ $-\mathrm{iLn(iz + \sqrt{1 - z^2})}$ 可知

$$
\begin{array}{r l} z & = \frac {\pi}{4} + \operatorname{Arcsin} \sqrt {2} = \\ & \frac {\pi}{4} - \mathrm{iLn} (\sqrt {2} \mathrm{i} \pm \mathrm{i}) = \\ & \frac {\pi}{4} - \mathrm{i} \left[ \ln (\sqrt {2} \pm 1) + \mathrm{i} \left(\frac {\pi}{2} + 2 k \pi\right) \right] = \end{array}
$$

$$
\frac {3 \pi}{4} + 2 k \pi - \mathrm{i} \ln (\sqrt {2} \pm 1), k = 0, \pm 1, \pm 2, \dots
$$

故方程 $\sin z - \cos z = 2$ 的解为 $z = \frac{3\pi}{4} + 2k\pi - \mathrm{i}\ln(\sqrt{2} \pm 1)$ , $(k=0,\pm1,\pm2,\cdots)$ .

(2) 方程 $\sinh z = i$ 等价于 $\frac{e^z - e^{-z}}{2} = i$ 或 $(e^z)^2 - 2ie^z - 1 = 0$ , 它的根为 $e^z = i$ 或 $z = \ln i = \left(\frac{\pi}{2} + 2k\pi\right)i (k = 0, \pm 1, \pm 2, \dots)$ . 故方程 $\sinh z = i$ 的解为 $z = \left(\frac{\pi}{2} + 2k\pi\right)i, (k = 0, \pm 1, \pm 2, \dots)$ .

## (3) 由双曲正切函数的定义

$$
\tanh z = \frac {\sinh z}{\cosh z} = \frac {e ^ {z} - e ^ {- z}}{e ^ {z} + e ^ {- z}} = \frac {e ^ {z z} - 1}{e ^ {z z} + 1}
$$

于是方程 $|\tanh z| = 1$ 等价于 $|\mathrm{e}^{2z} - 1| = |\mathrm{e}^{2z} + 1|$ . 两边平方并令 $\mathrm{e}^{2z} = u + \mathrm{i}v$ , 可知

$$
(u - 1) ^ {2} + v ^ {2} = (u + 1) ^ {2} + v ^ {2} \text {或} u = 0
$$

因 $u = \mathrm{Re}(\mathrm{e}^{2z}) = \mathrm{e}^{2\mathrm{Re}(z)}\cos [2\mathrm{Im}(z)]$ ，所以

$$
u = 0 \Leftrightarrow \cos [ 2 \operatorname{Im} (z) ] = 0 \Leftrightarrow \operatorname{Im} (z) = \frac {\pi}{4} + \frac {k \pi}{2}
$$

其中 $k=0,\pm1,\pm2,\cdots.$ 

故方程 $\left|\tanh z\right|=1$ 的解为 $\mathrm{Im}(z)=\frac{\pi}{4}+\frac{k\pi}{2}(k=0,\pm1,\pm2,\cdots)$ 的所有复数 z.

## 二、习题二

1. 试证下列函数在 $z$ 平面上解析，并分别求出其导数，

(1) $f(z) = x^{3} + 3x^{2}yi - 3xy^{2} - y^{3}i;$ 

(2) $f(z) = \mathrm{e}^{z}(x\cos y - y\sin y) + \mathrm{i}\mathrm{e}^{z}(y\cos y + x\sin y).$ 

## 2. 设

$$
f (z) = \left\{ \begin{array}{l l} \frac {x ^ {3} - y ^ {3} + i (x ^ {3} + y ^ {3})}{x ^ {2} + y ^ {2}}, & z \neq 0 \\ 0, & z = 0 \end{array} \right.
$$

试证 $f(z)$ 在原点满足柯西一黎曼方程但却不可导，

3. 求出常数 $a, b, c$ 使下列函数 $f(z)$ 解析：

(1) $f(z) = x + ay + \mathrm{i}(bx + cy)$ ; 

(2) $f(z) = \cos x(\cosh y + a\sinh y) + i\sin x(\cosh y + b\sinh y).$ 

4. 求出使函数 $f(z) = |x^2 - y^2| + \mathrm{i} |xy|$ 为解析的区域.

5. 若 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内解析且 $v = u^2$ ，试证 $f(z)$ 在 $D$ 内为一常数。

6.（形式导数）(1) 设二元实函数 $u(x, y)$ 有偏导数。此函数可以写成 $z = x + \mathrm{i}y$ 及 $z^{*} = x - \mathrm{i}y$ 的函数 $u = u\left(\frac{z + z^{*}}{2}, \frac{z - z^{*}}{2\mathrm{i}}\right)$ 。试证

$$
\frac {\partial u}{\partial z} = \frac {1}{2} \left(\frac {\partial u}{\partial x} - \mathrm{i} \frac {\partial u}{\partial y}\right), \frac {\partial u}{\partial z ^ {*}} = \frac {1}{2} \left(\frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial u}{\partial y}\right).
$$

(2) 设复变函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，且 $u(x, y)$ 和 $v(x, y)$ 都有偏导数，试证：对于 $f(z)$ ，柯西一黎曼方程可以写成

$$
\frac {\partial f}{\partial z ^ {*}} = \frac {\partial u}{\partial z ^ {*}} + i \frac {\partial v}{\partial z ^ {*}} = 0
$$

7. 试证明 $u(x, y)$ 与 $v(x, y)$ 的柯西一黎曼方程等价于

$$
\operatorname{grad} u \cdot \operatorname{grad} v = 0, \quad | \operatorname{grad} u | = | \operatorname{grad} v |
$$

8. 在例 2.8 题的条件下, 试证

$$
\begin{array}{r l} f ^ {\prime} (z) & = (\cos \alpha - \mathrm{i} \sin \alpha) \left(\frac {\partial u}{\partial s} + \mathrm{i} \frac {\partial v}{\partial s}\right) = \\ & (\cos \beta - \mathrm{i} \sin \beta) \left(\frac {\partial u}{\partial n} + \mathrm{i} \frac {\partial v}{\partial n}\right) \end{array}
$$

其中 $\alpha$ 与 $\beta$ 分别是向量 $s$ 和 $n$ 与实轴正向之间的夹角.

9. 若 $w = f(z) = R(\cos \Phi + \mathrm{i}\sin \Phi)$ 是 $z = r(\cos \varphi + \mathrm{i}\sin \varphi)$ 的解析函数，试证明

$$
\frac {\partial R}{\partial r} = \frac {R}{r} \frac {\partial \Phi}{\partial \varphi}, \quad \frac {\partial R}{\partial \varphi} = - r R \frac {\partial \Phi}{\partial r}
$$

10. 设函数 $f(z) = u + \mathrm{i}v = Re^{\mathrm{i}\Phi}$ 为解析函数。证明：若函数 $u, v, \Phi$ 之一恒等于常数，则函数 $f(z)$ 亦为常数。

11. 若 $u, v$ 都是 $x, y$ 的有理函数，而且 $u + \mathrm{i}v = f(z)$ 是 $z$ 的解析函数。试证 $f(z)$ 是 $z$ 的有理函数，并且可以表示成

$$
f (z) = u (z, 0) + \mathrm{i} v (z, 0) =
$$

$$
u \left(0, \frac {z}{\mathrm{i}}\right) + \mathrm{i} v \left(0, \frac {z}{\mathrm{i}}\right)
$$

并用例子 $u = x^{2} - y^{2} - 3x + 2, v = 2xy - 2y$ 验证之.

12. 设 $z = r\mathrm{e}^{\mathrm{i}\theta}$ , 试证

(1) $\operatorname{Re}\{\ln (z - 1)\} = \frac{1}{2}\ln (1 + r^2 - 2r\cos \theta)$ ; 

(2) $\operatorname{Re}\left\{\frac{z - 1}{z + 1}\right\} = \frac{r^2 - 1}{1 + r^2 + 2r\cos\theta}$ . 

13. 试证 (1) $|y| \leqslant |\sin(x + iy)| \leqslant e^{y!}$ ; (2) $|\sinh y| \leqslant |\cos(x + iy)| \leqslant \cosh y$ . 从而说明当 $y \to \infty$ 时 $|\sin(x + iy)|$ 和 $|\cos(x + iy)|$ 趋于无穷大.

14. 求出下列复数的实部与虚部：

(1) $\sin(1 + 2i)$ ; (2) $\cos(5 - i)$ ; 

(3) $\coth (2 + i)$ ; (4) $\tanh \left(\ln 3 + \frac{\pi}{4} i\right)$ . 

15. 求出下列各式的值：

(1) i; (2) $1^{a}$ ( $\alpha$ 为任意实数);

(3) $\left(\frac{1 - i}{\sqrt{2}}\right)^{1 + i}$ ; (4) $\ln (-3 + 4i)$ ; (5) $\ln (2 - 3i)$ . 

16. 在什么条件下， $(a^b)^c = a^{bc}$ 是正确的？

17. 求出满足 $|\tan z| = 1$ 的一切 $z$ 值，

18. 求下列复数的辐角主值：

(1) $-a\mathrm{e}^{\mathrm{i}\varphi}(a > 0, |\varphi| \leqslant \pi)$ ; (2) $\mathrm{e}^{-\mathrm{i}\varphi}(|\varphi| \leqslant \pi)$ . 

19. 解下列方程：

(1) $\sin z + \cos z = 2$ ; (2) $\sin z - \cos z = 3$ ; 

(3) $\tan z - 1 - 2\mathrm{i} = 0$ ；(4) $\mathrm{e}^z - 1 - \mathrm{i}\sqrt{3} = 0$ 

(5) $\sinh z - \cosh z = 2\mathrm{i}$ ; (6) $\cos z - \mathrm{i}\sinh 2z = 0$ . 

20. 证明：(1) $(1 + i)\cot (\alpha + i\beta) + (1 - i)\cot (\alpha - i\beta) = 2\frac{\sin 2\alpha + \sinh 2\beta}{\cosh 2\beta - \cos 2\alpha};$ 

(2) $\operatorname{Re}(z^{\lambda}) \geqslant \{\operatorname{Re}(z)\}^{\lambda}$ , 其中 $\lambda \in [0,1]$ , $\operatorname{Re}(z) > 0$ , $z^{\lambda}$ 取主值.

## 第三章 复变函数的积分

## 一、典型题分析

例3.1 求积 $\int_{C} (2z^2 + 8z + 1) \mathrm{d}z$ 的值，其中积分路径 $C$ 是连接0到 $2\pi a$ 的摆线： $x = a(\theta - \sin \theta)$ ， $y = a(1 - \cos \theta)$ .

【分析】若用复积分计算公式求积分的值,则应先写出C的参数方程: $z=z(\theta)=a(\theta-\sin\theta)+ia(1-\cos\theta)$ ,确定起点参数 $\theta=0$ ,终点参数 $\theta=2\pi$ ,然后用公式: $\int_{c}f(z)\mathrm{d}z=\int_{0}^{2\pi}f[z(\theta)]z'(\theta)\mathrm{d}\theta$ 计算定积分即可.但是,只要注意到被积函数 $f(z)=2z^{2}+8z+1$ 在复平面内处处解析,积分与路径无关.我们可用复积分的牛顿--莱不尼兹公式做简单计算.

解

$$
\begin{array}{r l} \int_ {C} (2 z ^ {2} + 8 z + 1) \mathrm{d} z & = \int_ {0} ^ {2 \pi a} (2 z ^ {2} + 8 z + 1) \mathrm{d} z = \\ & \left[ \frac {2}{3} z ^ {3} + 4 z ^ {2} + z \right] _ {0} ^ {2 \pi a} = \\ & \frac {1 6}{3} \pi^ {3} c ^ {3} + 1 6 \pi^ {2} a ^ {2} + 2 \pi a \end{array}
$$

例3.2 计算积分 $\int_{C}(|z| - \mathrm{e}^{z}\sin z)\mathrm{d}z$ ，其中 $C$ 为正向圆周 $|z| = a > 0$ .

解 $\int_{c}(|z| - \mathrm{e}^{z}\sin z)\mathrm{d}z = \int_{c}|z|\mathrm{d}z - \int_{c}\mathrm{e}^{z}\sin z\mathrm{d}z$ 

显然函数 $e^z\sin z$ 在复平面内处处解析，由积分基本定理 $\int_{C} e^z\sin^2 dz$ 

$= 0$ ，而 $\int_{C}|z|\mathrm{d}z = \int_{C}a\mathrm{d}z = a\int_{C}\mathrm{d}z = 0$ ，故 $\int_{C}(|z| - \mathrm{e}^{z}\sin z)\mathrm{d}z = 0.$ 

注 此题若用复积分计算公式求积分值,则运算十分复杂,甚至得不到结果.

例3.3 计算积分 $\frac{1}{2\pi\mathrm{i}}\int_{c}\frac{\mathrm{e}^{z}}{z(1 - z)^{2}}\mathrm{d}z$ ，其中 $C$ 为不经过点0与1的正向简单闭曲线。

【分析】此题由于没有明确给出积分路径 $C$ ，我们必须就点0,1跟 $C$ 的各种不同位置关系，利用积分基本定理与柯西积分公式来计算。

解 (1) 若点 0,1 均不在 $C$ 内部时, 则被积函数 $f(z) = \frac{e^2}{z(1 - z)^3}$ 在以 $C$ 为边界的有界闭区域 $\overline{D}$ 上解析, 由积分基本定理

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z = 0.
$$

(2) 若点 0 在 C 内而点 1 在 C 外部时, 则在 C 内挖去点 0 的邻域由多连域上的积分基本定理与柯西积分公式得

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{i}} \int_ {C _ {0}} \frac {\overline {{(1 - z) ^ {3}}}}{z} \mathrm{d} z = \\ & \quad \left. \frac {\mathrm{e} ^ {z}}{(1 - z) ^ {3}} \right| _ {z = 0} = 1 \end{array}
$$

其中 $C_0$ 是以点0为中心而包含在 $C$ 内部的圆周.

(3) 若点 1 在 C 内而点 0 在 C 外部时, 则同上可知

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{i}} \int_ {c _ {1}} \frac {\frac {- \mathrm{e} ^ {z}}{z}}{(z - 1) ^ {3}} \mathrm{d} z = \\ & = \left. \frac {- 1}{2 !} \left(\frac {\mathrm{e} ^ {z}}{z}\right) ^ {\prime \prime} \right| _ {z - 1} = - \frac {\mathrm{e}}{2} \end{array}
$$

其中 $C_1$ 是以点1为中心而包含在 $C$ 内部的圆周.

(4) 若点 0,1 均在 C 内部时，在 C 内作上述互不相交且互不包含的圆周 $C_{0}$ 与 $C_{1}$ ，则由多连通域上的积分基本定理与柯西积分公

式得

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{i}} \int_ {c _ {0}} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z + \\ & \quad \frac {1}{2 \pi \mathrm{i}} \int_ {c _ {1}} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z = 1 - \frac {\mathrm{e}}{2} \end{array}
$$

故

$\frac{1}{2\pi\mathrm{i}}\int_{C}\frac{\mathrm{e}^{z}}{z(1 - z)^{3}}\mathrm{d}z = \left\{ \begin{array}{ll}0, & \text{当} 0\overline{\in} D, 1\overline{\in} D,\\ 1, & \text{当} 0\in D, 1\overline{\in} D,\\ -\frac{\mathrm{e}}{2}, & \text{当} 0\overline{\in} D, 1\in D\\ 1 - \frac{\mathrm{e}}{2}, & \text{当} 0\in D, 1\in D, \end{array} \right.$ 

其中 $D$ 为 $C$ 所围成的区域.

例3.4 计算积分 $\int_{|z| = \rho} \frac{|\mathrm{d}z|}{|z - a|^2}$ , 其中 $a \neq 0, |a| \neq \rho, \rho > 0$ .

【分析】若令 $z = x + \mathrm{i}y$ ，则此积分实际上是二元实函数 $\frac{1}{|z - a|^2} = \frac{1}{(x - \operatorname{Re}(a))^2 + (y - \operatorname{Im}(a))^2}$ 沿圆周 $x^{2} + y^{2} = \rho^{2}$ 对弧长 $|\mathrm{dz}| = \sqrt{(\mathrm{dx})^2 + (\mathrm{dy})^2} = \mathrm{ds}$ 的曲线积分，可用其公式计算之．但是，注意到若令 $z = \rho \mathrm{e}^{\mathrm{i}\theta}$ ，则 $zz^{*} = \rho^{2},|\mathrm{dz}| = \mathrm{ds} = \rho \mathrm{d}\theta$ $= -\mathrm{i}\rho \frac{\mathrm{dz}}{z}$ ，此积分也可用柯西积分公式计算.

解

$$
\begin{array}{r l} \int_ {| z | = \rho} \frac {| \mathrm{d} z |}{| z - a | ^ {2}} & = \int_ {| z | = \rho} \frac {- \mathrm{i} \rho}{(z - a) (z ^ {*} - a ^ {*})} \frac {\mathrm{d} z}{z} = \\ & - \mathrm{i} \rho \int_ {| z | = \rho} \frac {\mathrm{d} z}{(z - a) (\rho^ {2} - a ^ {*} z)} \end{array}
$$

若 $|a| < \rho$ ，则 $\frac{1}{\rho^2 - a^*z}$ 在 $|z| \leqslant \rho$ 上解析，由柯西积分公式

$$
\int_ {z = - \rho} \frac {| \mathrm{d} z |}{| z - a | ^ {2}} = - \mathrm{i} \rho \int_ {| z | = \rho} \frac {\overline {{\rho^ {2} - a ^ {*} z}}}{z - a} \mathrm{d} z =
$$

$$
\begin{array}{l} - \mathrm{i} \rho \cdot 2 \pi \mathrm{i} \frac {1}{\rho^ {2} - a ^ {*} z} \Big | _ {z = a} = \\ \frac {2 \pi \rho}{\rho^ {2} - | a | ^ {2}} \end{array}
$$

若 $|a| > \rho$ ，则同上有

$$
\int_ {| z | = \rho} \frac {| \mathrm{d} z |}{| z - a | ^ {2}} = \frac {\mathrm{i} \rho}{a ^ {*}} \int_ {| z | = \rho} \frac {\frac {1}{z - a}}{z - \frac {\rho^ {2}}{a ^ {*}}} \mathrm{d} z = \frac {\mathrm{i} \rho}{a ^ {*}} \cdot 2 \pi \mathrm{i} \left. \frac {1}{z - a} \right| _ {z = \frac {\rho^ {2}}{a ^ {*}}} = \frac {2 \pi \rho}{| a | ^ {2} - \rho^ {2}}
$$

故

$$
\int_ {| z | = \rho} \frac {| \mathrm{d} z |}{| z - a | ^ {2}} = \left\{ \begin{array}{l l} \frac {2 \pi \rho}{\rho^ {2} - | a | ^ {2}}, & \text {若} | a | <   \rho \\ \frac {2 \pi \rho}{| a | ^ {2} - \rho^ {2}}, & \text {若} | a | > \rho \end{array} \right.
$$

例3.5（复积分中值定理）设 $f(z)$ 在连接点 $A$ 与 $B$ 的线段 $\overline{AB}$ 上连续， $|A| < |B|$ ， $g(x)$ 是区间 $[|A|, |B|]$ 上连续的非负实函数。试证在线段 $\overline{AB}$ 上存在一点 $\xi$ 使

$$
\int_ {\overline {{{A B}}}} f (z) g (\vert z \vert) \mathrm{d} z = \lambda f (\xi) \int_ {\overline {{{A B}}}} g (\vert z \vert) \vert \mathrm{d} z \vert
$$

其中 $|\lambda| \leqslant 1$ .

【分析】利用复积分计算公式与积分不等式，可将复积分化为实积分，然后用高等数学中实积分中值定理去证明 $\left|\int_{AB}f(z)g(|z|)\mathrm{d}z\right| \leqslant |f(\xi)|\int_{AB}g(|z|)|\mathrm{d}z|$ （因为 $|\lambda |\leqslant 1,g(x)$ 非负）.

证 线段 $\overline{AB}$ 的参数方程为: $z = z(t) = (1 - t)A + tB, 0 \leqslant t \leqslant 1$ . 由复积分计算公式及积分不等式

$$
I \stackrel {\text { def }} {=} \int_ {\overline {{A B}}} f (z) g (\mid z) \mid \mathrm{d} z =
$$

$$
\begin{array}{r l} & {\int_ {0} ^ {1} f [ z (t) ] g (| z (t) |) z ^ {\prime} (t) \mathrm{d} t =} \\ & {(B - A) \int_ {0} ^ {1} f [ z (t) ] g (| z (t) |) \mathrm{d} t} \\ & {| I | \leqslant | B - A | \int_ {0} ^ {1} | f [ z (t) ] | g (| z (t) |) \mathrm{d} t} \end{array}\tag{1}
$$

由实积分的中值定理可知，存在 $t_0 \in [0,1]$ 使

$$
\int_ {0} ^ {1} | f [ z (t) ] | g (| z (t) |) \mathrm{d} t = | f [ z (t _ {0}) ] | \int_ {0} ^ {1} g (| z (t) |) \mathrm{d} t
$$

令 $\xi = z(t_0)$ ，则 $\xi$ 在线段 $\overline{AB}$ 上，于是由式(1)

$$
\begin{array}{r l} & {| I | \leqslant | B - A |   | f (\xi) | \int_ {0} ^ {1} g (| z (t) |) \mathrm{d} t =} \\ & {\quad | f (\xi) | \int_ {\overline {{{A B}}}} g (| z |) | \mathrm{d} z |} \\ & {\quad (\text {此处利用了实积分计算公式})} \end{array}
$$

即

$$
\left| \int_ {\overline {{{A B}}}} f (z) g (\mid z \mid) \mathrm{d} z \right| \leqslant | f (\xi) | \int_ {\overline {{{A B}}}} g (\mid z \mid) | \mathrm{d} z |\tag{2}
$$

如果 $f(\xi) = 0$ ，则 $|f(\xi)| = 0$ 推得 $|I|\leqslant 0,I = 0$ 要证结论显然成立.

如果 $f(\xi) \neq 0$ ，则由式(2)令

$$
\lambda = \frac {\int_ {\overline {{{A B}}}} f (z) g (\mid z \mid) \mathrm{d} z}{f (\xi) \int_ {\overline {{{A B}}}} g (\mid z \mid) \mid \mathrm{d} z \mid}
$$

测

$$
\int_ {\overline {{{A B}}}} f (z) g (\mid z \mid) \mathrm{d} z = \lambda f (\xi) \int_ {\overline {{{A B}}}} g (\mid z \mid) \mid \mathrm{d} z \mid
$$

其中

$$
| \lambda | = \frac {\left| \int_ {\overline {{A B}}} f (z) g (| z |) \mathrm{d} z \right|}{| f (\xi) | \int_ {\overline {{A B}}} g (| z |) | \mathrm{d} z |} \leqslant 1
$$

这就证明了与实积分相似的复积分中值定理.

例3.6 设 $f(z)$ 与 $g(z)$ 在区域 $D$ 内处处解析, $C$ 为 $D$ 内的任一条简单闭曲线, 它的内部全含于 $D$ , 如果 $f(z) = g(z)$ 在 $C$ 上所有的点处成立, 试证在 $C$ 内所有的点处 $f(z) = g(z)$ 也成立.

【分析】解析函数在 $C$ 内部任一点的值可以用它在边界 $C$ 上的值来表示，这是柯西积分公式的一个重要应用。函数在边界 $C$ 上值相等必然导致在 $C$ 内部的函数值也相等的结论可用柯西积分公式证明之。

证 设 a 为 C 内任一点, 由柯西积分公式

$$
f (a) = \frac {1}{2 \pi i} \int_ {C} \frac {f (z)}{z - a} \mathrm{d} z, \quad g (a) = \frac {1}{2 \pi i} \int_ {C} \frac {g (z)}{z - a} \mathrm{d} z
$$

由题设，当 $z \in C$ 时 $f(z) = g(z)$ ，所以

$$
\frac {1}{2 \pi i} \int_ {c} \frac {f (z)}{z - a} d z = \frac {1}{2 \pi i} \int_ {c} \frac {g (z)}{z - a} d z
$$

即有 $f(a) = g(a)$ . 再由 $a$ 的任意性可知结论成立，

例3.7 若 $f(z)$ 在由简单闭曲线 $C$ 所围成的闭区域 $\overline{D}$ 上解析，试证在 $C$ 内部处处有

$$
| f (z) | \leqslant M \quad (M = \max _ {\xi \in C} | f (\xi) |) \quad (\text { 最   大   模   原   理 })
$$

【分析】若 $n$ 是任一自然数，对 $[f(z)]^n$ 运用柯西积分公式和积分不等式，估计 $|f(z)|^n$ ，从而得到 $|f(z)|$ 的估值

证 设 $n$ 是自然数, 对函数 $[f(z)]^n$ 运用柯西积分公式, 可知在 $C$ 内任一点 $z$ 处都有

$$
[ f (z) ] ^ {n} = \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {[ f (\xi) ] ^ {n}}{\xi - z} \mathrm{d} \xi
$$

于是由积分不等式

$$
\begin{array}{r l} | f (z) | ^ {n} & \leqslant \frac {1}{2 \pi} \int_ {c} \frac {| f (\xi) | ^ {n}}{| \xi - z |} | d \xi | \leqslant \\ & \quad \frac {1}{2 \pi} \int_ {c} \frac {M ^ {n}}{| \xi - z |} | d \xi | = K M ^ {n} \end{array}
$$

即

$\frac{|f(z)|}{M} \leqslant K^{\frac{1}{n}}$ ，其中 $K = \frac{1}{2\pi}\int_{C} \frac{|\mathrm{d}\xi|}{|\xi - z|}$ 与 $n$ 无关。

令 $n \to \infty$ 得 $\frac{|f(z)|}{M} \leqslant 1$ , 故 $|f(z)| \leqslant M$ .

例3.8 若 $n$ 为自然数，试证明

$$
\begin{array}{r l} & \int_ {0} ^ {2 \pi} \mathrm{e} ^ {r \cos \theta} \cos (r \sin \theta - n \theta) \mathrm{d} \theta = \frac {2 \pi}{n !} r ^ {n}; \\ & \int_ {0} ^ {2 \pi} \mathrm{e} ^ {r \cos \theta} \sin (r \sin \theta - n \theta) \mathrm{d} \theta = 0 \end{array}
$$

【分析】观察上面两个定积分的被积函数,不难看出,利用欧拉公式 $e^{i\theta} = \cos\theta + i\sin\theta$ ,

$$
\begin{array}{l} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {r \cos \theta} \cos (r \sin \theta - n \theta) \mathrm{d} \theta + \mathrm{i} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {r \cos \theta} \sin (r \sin \theta - n \theta) \mathrm{d} \theta = \\ \int_ {0} ^ {2 \pi} \mathrm{e} ^ {r \cos \theta} \mathrm{e} ^ {(r \sin \theta - n \theta) i} \mathrm{d} \theta = \int_ {0} ^ {2 \pi} \mathrm{e} ^ {r e ^ {i \theta}} \cdot \mathrm{e} ^ {- n \theta i} \mathrm{d} \theta = \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {r e ^ {i \theta}}}{(\mathrm{e} ^ {i \theta}) ^ {n}} \mathrm{d} \theta \end{array}
$$

这样令 $z = \mathrm{e}^{\mathrm{i}\theta}$ , 用复积分计算公式可将此积分化为沿圆周 $|z| = 1$ 上的复积分, 然后用柯西积分公式计算积分值, 验证结论.

证 若以 $I_{1}$ ， $I_{2}$ 分别表示上述二等式左端的积分值，则

$$
\begin{array}{r l} I _ {1} + \mathrm{i} I _ {2} & = \int_ {0} ^ {2 x} \mathrm{e} ^ {r \cos \theta} \mathrm{e} ^ {(r \sin \theta - n \theta) \mathrm{i}} \mathrm{d} \theta = \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {r z ^ {\mathrm{i} \theta}}}{(\mathrm{e} ^ {\mathrm{i} \theta}) ^ {n}} \mathrm{d} \theta = \\ & \int_ {| z | = 1} \frac {\mathrm{e} ^ {r z}}{z ^ {n}} \frac {\mathrm{d} z}{\mathrm{i} z} (\text {由复积分计算公式得到}) = \\ & \frac {1}{\mathrm{i}} \int_ {| z | = 1} \frac {\mathrm{e} ^ {r z}}{z ^ {n + 1}} \mathrm{d} z (\text {由柯西积分公式}) = \\ & \left. \frac {1}{\mathrm{i}} \cdot 2 \pi \mathrm{i} \cdot \frac {1}{n !} (\mathrm{e} ^ {r z}) ^ {(n)} \right| _ {z = 0} = \frac {2 \pi}{n !} r ^ {n} \end{array}
$$

比较两端的实部与虚部即得要证明的两个等式，

注 此题中要证明的第二个等式可利用被积函数是以 $2\pi$ 为周期的奇函数这一特点简单得到，因为 $\int_{0}^{2\pi}\mathrm{e}^{r\cos \theta}\sin (r\sin \theta -n\theta)\mathrm{d}\theta = \int_{-\pi}^{\pi}\mathrm{e}^{r\cos \theta}\sin (r\sin \theta -n\theta)\mathrm{d}\theta = 0.$ 但第一个等式用高等数学中的方法是很难证明的。

例3.9 试证明

$$
2 \pi \mathrm{i} \frac {2 n (2 n - 1) \cdots [ 2 n - (n - 1) ]}{n !};
$$

$$
\int_ {0} ^ {2 \pi} (\cos \theta) ^ {2 n} d \theta = 2 \pi \frac {(2 n - 1) ! !}{(2 n) ! !}. \tag {ii}
$$

【分析】 $\int_{|z| = 1}\left(z + \frac{1}{z}\right)^{2n}\frac{\mathrm{d}z}{z} = \int_{|z| = 1}\frac{(z^2 + 1)^{2n}}{z^{2n + 1}}\mathrm{d}z$ ，函数 $f(z)$ $= (z^2 + 1)^{2n}$ 在复平面上处处解析．此时用柯西积分公式与复积分计算公式求积分值时，便可以同时得到结论(i)和(ii).

证 (i) 令 $f(z) = (1 + z^2)^{2n}$ ，由柯西积分公式

$$
\int_ {| z | = 1} \left(z + \frac {1}{z}\right) ^ {2 n} \frac {\mathrm{d} z}{z} = \frac {2 \pi \mathrm{i}}{(2 n) !} f ^ {(2 n)} (0)
$$

而二项式公式给出

$$
\begin{array}{r l} f (z) & = 1 + 2 n z ^ {2} + \frac {2 n (2 n - 1)}{2 !} z ^ {4} + \\ & \dots + \frac {2 n (2 n - 1) \cdots [ 2 n - (n - 1) ]}{n !} z ^ {2 n} + \\ & \dots + z ^ {4 n}, \end{array}
$$

$$
f ^ {(2 n)} (0) = \frac {2 n (2 n - 1) \cdots [ 2 n - (n - 1) ]}{n !} (2 n)!
$$

故有结论

$$
\int_ {| z | = 1} \left(z + \frac {1}{z}\right) ^ {2 n} \frac {\mathrm{d} z}{z} = 2 \pi \mathrm{i} \frac {2 n (2 n - 1) \cdots [ 2 n - (n - 1) ]}{n !}
$$

(ii) 在结论(i) 中令 $z = \mathrm{e}^{\mathrm{i}\theta}$ 并用复积分计算公式得

$$
\int_ {| z | = 1} \left(z + \frac {1}{z}\right) ^ {2 n} \frac {\mathrm{d} z}{z} = 2 ^ {2 n} \mathrm{i} \int_ {0} ^ {2 n} (\cos \theta) ^ {2 n} \mathrm{d} \theta =
$$

$$
2 \pi \mathrm{i} \frac {2 n (2 n - 1) \cdots [ 2 n - (n - 1) ]}{n !}
$$

故

$$
\int_ {0} ^ {2 \pi} (\cos \theta) ^ {2 n} \mathrm{d} \theta = 2 \pi \frac {(2 n) !}{(2 ^ {n} n !) (2 ^ {n} n !)} = 2 \pi \frac {(2 n - 1) ! !}{(2 n) ! !}
$$

例3.10 设 $f(z)$ 在 $|z| < R(R > 1)$ 内解析且 $f(0) = 1$ ，试计算积分

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \left[ 2 \pm \left(z + \frac {1}{z}\right) \right] f (z) \frac {\mathrm{d} z}{z}
$$

并由此证明

$$
\frac {2}{\pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \cos^ {2} \left(\frac {\theta}{2}\right) \mathrm{d} \theta = 2 + f ^ {\prime} (0); \tag {i}
$$

(ii) $\frac{2}{\pi}\int_{0}^{2\pi}f(\mathrm{e}^{\mathrm{i}\theta})\sin^2\left(\frac{\theta}{2}\right)\mathrm{d}\theta = 2 - f^I (0);$ 

(iii) 再若 $\operatorname{Re}\{f(z)\} \geqslant 0$ ，则 $|\operatorname{Re}\{f'(0)\}| \leqslant 2$ .

【分析】用柯西积分公式与复积分计算公式求此积分值时，可同时给出所需要的结论：

解 由柯西积分公式

$$
\begin{array}{l} \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \left[ 2 \pm \left(z + \frac {1}{z}\right) \right] f (z) \frac {\mathrm{d} z}{z} = \\ \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \frac {2 f (z)}{z} \mathrm{d} z \pm \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \frac {(z ^ {2} + 1) f (z)}{z ^ {2}} \mathrm{d} z = \\ 2 f (0) \pm [ (z ^ {2} + 1) f (z) ] ^ {\prime} | _ {x = 0} = 2 \pm f ^ {\prime} (0) \end{array}
$$

利用此积分值,可证明结论(i),(ii),(iii).事实上,由复积分计算公式

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \left[ 2 \pm \left(z + \frac {1}{z}\right) \right] f (z) \frac {\mathrm{d} z}{z} =
$$

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} [ 2 \pm (\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta} ] f (\mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{id} \theta =
$$

$$
\frac {1}{\pi} \int_ {0} ^ {2 \pi} (1 \pm \cos \theta) f (\mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{d} \theta
$$

即有

$$
\frac {1}{\pi} \int_ {0} ^ {2 \pi} (1 \pm \cos \theta) f (\mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{d} \theta = 2 \pm f ^ {\prime} (0)
$$

注意到 $1 + \cos \theta = 2\cos^2\left(\frac{\theta}{2}\right), 1 - \cos \theta = 2\sin^2\left(\frac{\theta}{2}\right)$ ，上式立即给出结论(i)与(ii). 再若 $\operatorname{Re}(f(z)) \geqslant 0$ ，则在结论(i)与(ii)两边取实部，可知

$$
2 + \operatorname{Re} \{f ^ {\prime} (0) \} = \frac {2}{\pi} \int_ {0} ^ {2 \pi} \operatorname{Re} \{f (\mathrm{e} ^ {\mathrm{i} \theta}) \} \cos^ {2} \left(\frac {\theta}{2}\right) \mathrm{d} \theta \geqslant 0
$$

$$
2 - \operatorname{Re} \left\{f ^ {\prime} (0) \right\} = \frac {2}{\pi} \int_ {0} ^ {2 \pi} \operatorname{Re} \left\{f \left(\mathrm{e} ^ {\mathrm{i} \theta}\right) \right\} \sin^ {2} \left(\frac {\theta}{2}\right) \mathrm{d} \theta \geqslant 0
$$

此即给出 $-2 \leqslant \operatorname{Re}\{f'(0)\} \leqslant 2$ 或 $|\operatorname{Re}\{f'(0)\}| \leqslant 2$ .

例3.11 若 $f(z)$ 在 $|z - a| < R$ 内解析，试证明对任一 $r(0 < r < R)$ 都有

$$
f ^ {\prime} (a) = \frac {1}{\pi r} \int_ {0} ^ {2 \pi} \mathrm{Re} \left\{f (a + r e ^ {i \theta}) \right\} e ^ {- i \theta} d \theta
$$

【分析】高阶导数的柯西积分公式表明， $f^{(n)}(z)$ 在 $|z-a|<r$ 内任一点 $z_{0}$ 处的函数值可以用 $f(z)$ 在边界 $|z-a|=r$ 上的函数值 $f(a+re^{\theta})$ 来表示。这里所需要的是 n=1 与 $z_{0}=a$ ，以及复积分的基本定理。

证 令 $f(a + r\mathrm{e}^{\mathrm{i}\theta}) = u(r,\theta) + \mathrm{i}v(r,\theta)$ ，由柯西积分公式

$$
\begin{array}{r l} {f ^ {\prime} (a) = \frac {1}{2 \pi \mathrm{i}}    \int_ {| z - a | = r} \frac {f (z)}{(z - a) ^ {2}} \mathrm{d} z (\text {用复分计算公式}) =} \\ & {\frac {1}{2 \pi \mathrm{r}}    \int_ {0} ^ {2 \pi} f (a + r e ^ {\mathrm{i} \theta}) e ^ {- \mathrm{i} \theta} \mathrm{d} z =} \\ & {\frac {1}{2 \pi \mathrm{r}}    \int_ {0} ^ {2 \pi} (u (r,   \theta) + \mathrm{i} v (r,   \theta)) e ^ {- \mathrm{i} \theta} \mathrm{d} \theta} \end{array}\tag{1}
$$

另一方面，由积分基本定理

$$
0 = \frac {1}{2 \pi \mathrm{i} r ^ {2}} \int_ {| z - a | = r} f (z) \mathrm{d} z = \frac {1}{2 \pi r} \int_ {0} ^ {2 \pi} f (a + r \mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta =
$$

$$
\frac {1}{2 \pi r} \int_ {0} ^ {2 \pi} (u (r, \theta) + i v (r, \theta)) e ^ {i \theta} d \theta
$$

取两端的共轭复数得

$$
0 = \frac {1}{2 \pi r} \int_ {0} ^ {2 \pi} (u (r, \theta) - i v (r, \theta)) e ^ {- i \theta} d \theta\tag{2}
$$

由式(1) + 式(2) 可知

$$
\begin{array}{r l} f ^ {\prime} (a) & = \frac {1}{\pi r} \int_ {0} ^ {2 \pi} u (r, \theta) e ^ {- i \theta} d \theta = \\ & \frac {1}{\pi r} \int_ {0} ^ {2 \pi} R e \left\{f (a + r e ^ {i \theta}) \right\} e ^ {- i \theta} d \theta \end{array}
$$

结论得证.

例3.12 如果在 $|z| < 1$ 内 $f(z)$ 解析并且 $|f(z)| \leqslant \frac{1}{1 - |z|}$ , 证明

$$
\left| f ^ {(n)} (0) \right| \leqslant (n + 1)! \left(1 + \frac {1}{n}\right) ^ {n} <   \mathrm{e} (n + 1)!
$$

$$
(n = 1, 2, \dots)
$$

证 由柯西积分公式

$$
f ^ {(n)} (0) = \frac {n !}{2 \pi \mathrm{i}} \int_ {| z | = r} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z, \text {其中} 0 <   r <   1
$$

于是利用积分不等式

$$
\begin{array}{r l} | f ^ {(n)} (0) | & \leqslant \frac {n !}{2 \pi} \int_ {| z | = r} \frac {| f (z) |}{| z | ^ {n + 1}} | \mathrm{d} z | \leqslant \\ & \frac {n !}{2 \pi} \int_ {| z | = r} \frac {| \mathrm{d} z |}{(1 - | z |) | z | ^ {n + 1}} = \frac {n !}{(1 - r) r ^ {n}} \end{array}
$$

与要证明的结论作比较,我们可取 $r=\frac{n}{n+1}$ , 这样便有

$$
\left| f ^ {(n)} (0) \right| \leqslant (n + 1)! \left(1 + \frac {1}{n}\right) ^ {n} <   \mathrm{e} (n + 1)! \quad (n = 1, 2, \dots)
$$

例3.13 若 $f(z)$ 在 $|z| \leqslant 1$ 上解析，试证明

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {f ^ {*} (\xi)}{\xi - z} \mathrm{d} \xi = \left\{ \begin{array}{l l} f ^ {*} (0), & \text {当} | z | <   1; \\ f ^ {*} (0) - f ^ {*} \left(\frac {1}{z ^ {*}}\right), & \text {当} | z | > 1. \end{array} \right.
$$

【分析】当 $|\xi| = 1$ 时， $\xi = \mathrm{e}^{\mathrm{i}\theta}, 0 \leqslant \theta \leqslant 2\pi.$ 于是就有

$$
\xi^ {*} = \mathrm{e} ^ {- i \theta}, \mathrm{d} \xi = \mathrm{ie} ^ {i \theta} \mathrm{d} \theta , \mathrm{d} \xi^ {*} = - \mathrm{ie} ^ {- i \theta} \mathrm{d} \theta = (\mathrm{d} \xi) ^ {*}
$$

$$
\mathrm{d} \xi = \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta = \frac {\mathrm{ie} ^ {- \mathrm{i} \theta} \mathrm{d} \theta}{\mathrm{e} ^ {- 2 \mathrm{i} \theta}} = \frac {- 1}{(\xi^ {*}) ^ {2}} (\mathrm{d} \xi) ^ {*}
$$

又注意到 $\xi \xi^{*} = |\xi|^{2} = 1$ ，我们可把被积函数中的共轭符号移至积分号外，使得

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {f ^ {*} (\xi)}{\xi - z} \mathrm{d} \xi & = \frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \left(\frac {f (\xi)}{\xi^ {*} - z ^ {*}}\right) ^ {*} \left[ \frac {- 1}{(\xi^ {*}) ^ {2}} \right] (\mathrm{d} \xi) ^ {*} = \\ & \left[ \frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {f (\xi)}{(\xi^ {*} - z ^ {*}) \xi^ {2}} \mathrm{d} \xi \right] ^ {*} = \\ & \left[ \frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {f (\xi)}{\xi (1 - z ^ {*} \xi)} \mathrm{d} \xi \right] ^ {*} \end{array}\tag{1}
$$

然后用柯西积分公式计算积分 $\frac{1}{2\pi i}\int_{|\xi| = 1}\frac{f(\xi)}{\xi(1 - z^*\xi)} d\xi$ ，验证结论。证 当 $|z| < 1$ 时， $\left|\frac{1}{z}\right| > 1$ ，则式(1)右端被积函数的奇点 $\xi = 0$ 在圆周 $|\xi| = 1$ 的内部，奇点 $\xi = \frac{1}{z^*}$ 在其外部，由柯西积分公式得

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {f (\xi)}{\xi (1 - z ^ {*} \xi)} \mathrm{d} \xi & = \frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {\frac {f (\xi)}{1 - z ^ {*} \xi}}{\xi - 0} \mathrm{d} \xi = \\ & \quad \left. \frac {f (\xi)}{1 - z ^ {*} \xi} \right| _ {\xi = 0} = f (0) \end{array}
$$

所以由式(1)

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {f ^ {*} (\xi)}{\xi - z} \mathrm{d} \xi = f ^ {*} (0) \quad (| z | <   1)
$$

当 $|z| > 1$ 时， $\left|\frac{1}{z^*}\right| < 1$ ，则式(1)右端被积函数的两个奇点0及 $\frac{1}{z^*}$ 都在圆周 $|\xi| = 1$ 的内部，为此，我们将被积函数分成两项，再应用柯西积分公式

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {f (\xi)}{\xi (1 - z ^ {*} \xi)} \mathrm{d} \xi & = \frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \left[ \frac {1}{\xi} - \frac {1}{\xi - \frac {1}{z ^ {*}}} \right] f (\xi) \mathrm{d} \xi = \\ & f (0) - f \left(\frac {1}{z ^ {*}}\right) \end{array}
$$

所以由(1)式

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {f ^ {*} (\xi)}{\xi - z} \mathrm{d} \xi = f ^ {*} (0) - f ^ {*} \left(\frac {1}{z ^ {*}}\right)
$$

例3.14 如果 $f(z) = u + \mathrm{i}v$ 是 $z$ 的解析函数，证明

$$
\frac {\partial^ {2} | f (z) | ^ {2}}{\partial x ^ {2}} + \frac {\partial^ {2} | f (z) | ^ {2}}{\partial y ^ {2}} = 4 | f ^ {\prime} (z) | ^ {2}
$$

证 由 $|f(z)|^2 = u^2 + v^2$ 得

$$
\frac {\partial | f (z) | ^ {2}}{\partial x} = 2 u \frac {\partial u}{\partial x} + 2 v \frac {\partial v}{\partial x}
$$

$$
\frac {\partial^ {2} | f (z) | ^ {2}}{\partial x ^ {2}} = 2 u \frac {\partial^ {2} u}{\partial x ^ {2}} + 2 \left(\frac {\partial u}{\partial x}\right) ^ {2} + 2 \left(\frac {\partial v}{\partial x}\right) ^ {2} + 2 v \frac {\partial^ {2} v}{\partial x ^ {2}}
$$

同理(事实上只须将 x 换为 y)

$$
\frac {\partial^ {2} | f (z) | ^ {2}}{\partial y ^ {2}} = 2 u \frac {\partial^ {2} u}{\partial y ^ {2}} + 2 \left(\frac {\partial u}{\partial y}\right) ^ {2} + 2 \left(\frac {\partial v}{\partial y}\right) ^ {2} + 2 v \frac {\partial^ {2} v}{\partial y ^ {2}}
$$

由假设可知

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0, \quad \frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = 0 (u, v \text {调和})
$$

$\frac{\partial u}{\partial x}=\frac{\partial v}{\partial y},\frac{\partial u}{\partial y}=-\frac{\partial v}{\partial x}$ (柯西—黎曼方程)

$$
f ^ {\prime} (z) = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial u}{\partial x} - \mathrm{i} \frac {\partial u}{\partial y}
$$

于是

$$
\begin{array}{l} \frac {\partial^ {2} | f (z) | ^ {2}}{\partial x ^ {2}} + \frac {\partial^ {2} | f (z) | ^ {2}}{\partial y ^ {2}} = 2 u \left(\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}}\right) + \\ 2 \left[ \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2} + \left(\frac {\partial u}{\partial y}\right) ^ {2} + \left(\frac {\partial v}{\partial y}\right) ^ {2} \right] + \\ 2 v \left(\frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}}\right) = 4 \left[ \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2} \right] = 4 | f ^ {\prime} (z) | ^ {2} \end{array}
$$

例3.15 试证明关于无界区域的柯西积分公式.

设 $C$ 为一条正向简单闭曲线，它所包围的有限区域为 $G$ 。若函数 $f(z)$ 在 $G$ 的外部及 $C$ 上解析，并且 $\lim_{z\to \infty}f(z) = A\neq \infty$ ，则

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = \left\{ \begin{array}{l l} - f (z) + A, & \text {当} z \in \overline {{G}} \text {时}; \\ A, & \text {当} z \in G \text {时}. \end{array} \right.
$$

【分析】无界区域的柯西积分公式，可由有界区域的相应公式通过取极限的方式得到。例如就给定的点 $z \in G$ 来说，以 $z$ 为心作充分大的圆周 $\Gamma_z: |\xi - z| = R$ ，使 $C$ 及其内部 $G$ 都含于 $\Gamma_z$ 的内部。于是 $\Gamma_z + C^-$ 围成一有界多连通区域，应用有界区域的柯西积分公式可知

$$
f (z) = \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi - \frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi
$$

然后结合 $\lim_{\xi \to \infty}f(\xi) = A$ 考虑上式当 $R\to +\infty$ 时的极限即可，

证 当 $z \in \overline{G}$ 时，作圆周 $\Gamma_z: |\xi - z| = R$ ，使 $C$ 及其区域 $G$ 均在 $\Gamma_z$ 的内部（如图2），则由多连通区域上的柯西积分公式可知

$$
\begin{array}{r l} f (z) & = \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z} + c} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = \\ & \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi - \\ & \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/991493b0b73b07eeea727a45e9c34202a9f50c70c946a831b1ed0d1f73bac41a.jpg)


(1) 


图2


因 $\lim_{\xi \to \infty}f(\xi) = A$ ，所以当 $R$ 充分大时有

$$
\left| f (\xi) - A \right| <   \varepsilon
$$

其中 $\xi = z + Re^{\mathrm{i}\theta},\varepsilon$ 为任意给定的正数.

于是

$$
\left| \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi - A \right| \left(\text {用} \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z}} \frac {A}{\xi - z} \mathrm{d} \xi = A\right) =
$$

$\left|\frac{1}{2\pi\mathrm{i}}\int_{\Gamma_{z}}\frac{f(\xi)-A}{\xi-z}\mathrm{d}\xi\right|$ (用积分不等式及 $|\xi - z| = R) \leqslant$ 

$$
\frac {1}{2 \pi} \int_ {\Gamma_ {z}} \frac {| f (\xi) - A |}{R} | d \xi | \leqslant \frac {\epsilon}{2 \pi R} \int_ {\Gamma_ {z}} | d \xi | = \epsilon
$$

所以

$$
\lim _ {R \rightarrow + \infty} \frac {1}{2 \pi \mathrm{i}} \int_ {r _ {z}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = A
$$

故由式(1)两边令 $R \to +\infty$ 可得

$$
f (z) = A - \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi
$$

或

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = - f (z) + A
$$

当 $z \in G$ 时，函数 $\frac{f(\xi)}{\xi - z}$ 在 $\Gamma_z + C^-$ 所围成的有界多连通区域及其边界上解析。由积分基本定理可知

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z} + C ^ {-}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi - \frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = 0
$$

同样令 $R \to +\infty$ ，上式两边取极限得

$$
A - \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = 0 \text {或} \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = A
$$

这就完成了结论的证明。

例3.16 如果 $u(x, y)$ 是单连通区域 $D$ 内的调和函数， $C$ 为 $D$ 内以 $z_0 = x_0 + \mathrm{i}y_0$ 为中心的任一正向圆周： $|z - z_0| = r$ ，它的内部全含于 $D$ 。试证 $u(x, y)$ 在圆心 $(x_0, y_0)$ 的值等于 $u(x, y)$ 在圆周 $C$ 上的平均值，即

$$
u (x _ {0}, y _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (x _ {0} + r \cos \theta , y _ {0} + r \sin \theta) d \theta
$$

【分析】我们知道一个解析函数在圆心处的值等于它在圆周上的平均值，即若 $f(z)$ 在 $D$ 内解析，则

$$
f (z _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + r e ^ {i \theta}) d \theta
$$

那么要证明题目中关于调和函数的类似性质,很自然地必须想到用解析函数与调和函数的关系.

证 对于区域 $D$ 内的调和函数 $u(x, y)$ , 总存在函数 $v(x, y)$ 使 $u(x, y) + \mathrm{i}v(x, y) = f(z)$ 在 $D$ 内解析. 于是对 $f(z)$ 应用平均值公式可知

$$
\begin{array}{r l} & u (x _ {0}, y _ {0}) + \mathrm{i} v (x _ {0}, y _ {0}) = \\ & \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (x _ {0} + r \cos \theta , y _ {0} + r \sin \theta) \mathrm{d} \theta + \\ & \mathrm{i} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} v (x _ {0} + r \cos \theta , y _ {0} + r \sin \theta) \mathrm{d} \theta \end{array}
$$

两边复数的实、虚部对应相等即得结论，

例3.17 已知 $u + v = (x - y)(x^2 + 4xy + y^2) - 2(x + y)$ ，试确定解析函数 $f(z) = u + \mathrm{i}v$ .

【分析】由题意必有 $v$ 为 $u$ 的共轭调和函数。将 $u, v$ 满足的关系式分别对 $x, y$ 求一阶偏导数，然后结合柯西一黎曼方程，求出 $u, v$ 即可。

解 因为

$$
\begin{array}{l} u _ {x} + v _ {x} = (x ^ {2} + 4 x y + y ^ {2}) + (x - y) (2 x + 4 y) - 2 \\ u _ {y} + v _ {y} = - (x ^ {2} + 4 x y + y ^ {2}) + (x - y) (4 x + 2 y) - 2 \end{array}
$$

且 $u_{x} = v_{y}, u_{y} = -v_{x}$ ，所以上面两式分别相加减可得

$$
v _ {y} = 3 x ^ {2} - 3 y ^ {2} - 2\tag{1}
$$

$$
v _ {x} = 6 x y\tag{2}
$$

由式(1)得

$$
v = \int (3 x ^ {2} - 3 y ^ {2} - 2) d y = 3 x ^ {2} y - y ^ {3} - 2 y + g (x)
$$

代入式(2)得

$$
6 x y + g ^ {\prime} (x) = 6 x y \Rightarrow g (x) = C (\text { 实常数 })
$$

因此

$$
\begin{array}{r l} & v (x, y) = 3 x ^ {2} y - y ^ {3} - 2 y + C \\ u (x, y) = & (x - y) (x ^ {2} + 4 x y + y ^ {2}) - \\ & 2 (x + y) - v (x, y) = \\ & x ^ {3} - 3 x y ^ {2} - 2 x - C \end{array}
$$

所确定的解析函数 $f(z) = u + \mathrm{i}v$ 为

$$
\begin{array}{r l} {f (z) = (x ^ {3} - 3 x y ^ {2} - 2 x - C) + \mathrm{i} (3 x ^ {2} y - y ^ {3} - 2 y + C) =} \\ {z ^ {3} - 2 z + k, k = (- 1 + i) C, C \text {为任意实常数}} \end{array}
$$

例3.18 确定形如 $u = f\left(\frac{y}{x}\right)$ 的所有调和函数.

【分析】利用调和函数的定义，令 $t=\frac{y}{x}$ ，可得到 $f(t)$ 满足的微分方程，解此方程即可。

解. 令 $t = \frac{y}{x}$ 可知

$$
\begin{array}{r l} u _ {x} & = f ^ {\prime} (t) \frac {- y}{x ^ {2}}, u _ {x x} = f ^ {\prime \prime} (t) \frac {y ^ {2}}{x ^ {4}} + f ^ {\prime} (t) \frac {2 y}{x ^ {3}} \\ & u _ {y} = f ^ {\prime} (t) \frac {1}{x}, u _ {y y} = f ^ {\prime \prime} (t) \frac {1}{x ^ {2}} \end{array}
$$

由 $u_{xx} + \dot{u}_{yy} = 0$ 得

$$
f ^ {\prime \prime} (t) \frac {x ^ {2} + y ^ {2}}{x ^ {4}} + f ^ {\prime} (t) \frac {2 y}{x ^ {3}} = 0
$$

或

$$
f ^ {\prime \prime} (t) (1 + t ^ {2}) + 2 t f ^ {\prime} (t) = 0
$$

于是

$$
\frac {\mathrm{d} f ^ {\prime} (t)}{f ^ {\prime} (t)} = \frac {- 2 t}{1 + t ^ {2}} \mathrm{d} t \Rightarrow f ^ {\prime} (t) = \frac {C _ {1}}{1 + t ^ {2}}
$$

进而 $f(t) = C_{1}\arctan t + C_{2}$ . 故形如 $u = f\left(\frac{y}{x}\right)$ 的调和函数为 $u = C_{1}\arctan \frac{y}{x} + C_{2}$ , 其中 $C_{1}, C_{2}$ 为任意常数.

例3.19 若调和函数 $u(x, y)$ 的自变量替换成 $x = \varphi(\xi, \eta)$ , $y = \psi(\xi, \eta)$ , 其中 $\psi(\xi, \eta)$ 为 $\varphi(\xi, \eta)$ 的共轭调和函数, 试证明替换后的函数为调和函数.

【分析】 $u(x, y)$ 为调和函数 $\Leftrightarrow u(x, y)$ 有二阶连续偏导数且 $\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = 0$ . $\psi(\xi, \eta)$ 为 $\varphi(\xi, \eta)$ 的共轭调和函数 $\Leftrightarrow \varphi(\xi, \eta)$ 与 $\psi(\xi, \eta)$ 均为调和函数且满足柯西—黎曼方程: $\frac{\partial \varphi}{\partial \xi} = \frac{\partial \psi}{\partial \eta}, \frac{\partial \varphi}{\partial \eta} = -\frac{\partial \psi}{\partial \xi} \Leftrightarrow \varphi(\xi, \eta) + i \psi(\xi, \eta) \xlongequal{\text{记}} g(\xi + i \eta)$ 为 $\xi + i \eta$ 的解析函数. 要证明自变量替换后的函数 $u[\varphi(\xi, \eta), \psi(\xi, \eta)]$ 为调和函数, 我们可以用调和函数的定义及复合函数求导法则验证, 也可以利用调和函数与解析函数的关系结合解析函数的复合函数也是解析函数这一结论证明.

证法1 记 $H(\xi, \eta) = u[\varphi((\xi, \eta), \psi(\xi, \eta)]$ 。不难看出， $H(\xi, \eta)$ 具有二阶连续的偏导数，而且

$\frac{\partial H}{\partial\xi} = \frac{\partial u}{\partial x}\frac{\partial x}{\partial\xi} +\frac{\partial u}{\partial y}\frac{\partial y}{\partial\xi},$ 其中 $x = \varphi (\xi ,\eta),y = \psi (\xi ,\eta)$ 

$$
\begin{array}{r l} \frac {\partial^ {2} H}{\partial \xi^ {2}} & = \left(\frac {\partial^ {2} u}{\partial x ^ {2}} \frac {\partial x}{\partial \xi} + \frac {\partial^ {2} u}{\partial x \partial y} \frac {\partial y}{\partial \xi}\right) \frac {\partial x}{\partial \xi} + \frac {\partial u}{\partial x} \frac {\partial^ {2} x}{\partial \xi^ {2}} + \\ & \left(\frac {\partial^ {2} u}{\partial y \partial x} \frac {\partial x}{\partial \xi} + \frac {\partial^ {2} u}{\partial y ^ {2}} \frac {\partial y}{\partial \xi}\right) \frac {\partial y}{\partial \xi} + \frac {\partial u}{\partial y} \frac {\partial^ {2} y}{\partial \xi^ {2}}. \end{array}
$$

同理(只须将ξ换为η)

$$
\frac {\partial^ {2} H}{\partial \eta^ {2}} = \left(\frac {\partial^ {2} u}{\partial x ^ {2}} \frac {\partial x}{\partial \eta} + \frac {\partial^ {2} u}{\partial x \partial y} \frac {\partial y}{\partial \eta}\right) \frac {\partial x}{\partial \eta} + \frac {\partial u}{\partial x} \frac {\partial^ {2} x}{\partial \eta^ {2}} +
$$

$$
\left(\frac {\partial^ {2} u}{\partial y \partial x} \frac {\partial x}{\partial \eta} + \frac {\partial^ {2} u}{\partial y ^ {2}} \frac {\partial y}{\partial \eta}\right) \frac {\partial y}{\partial \eta} + \frac {\partial u}{\partial y} \frac {\partial^ {2} y}{\partial \eta^ {2}}
$$

于是

$$
\frac {\partial^ {2} H}{\partial \xi^ {2}} + \frac {\partial^ {2} H}{\partial \eta^ {2}} =
$$

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} \left[ \left(\frac {\partial x}{\partial \xi}\right) ^ {2} + \left(\frac {\partial x}{\partial \eta}\right) ^ {2} \right] + \frac {\partial^ {2} u}{\partial x \partial y} \left(\frac {\partial y}{\partial \xi} \frac {\partial x}{\partial \xi} + \frac {\partial y}{\partial \eta} \frac {\partial x}{\partial \eta}\right) +
$$

$$
\frac {\partial u}{\partial x} \left(\frac {\partial^ {2} x}{\partial \xi^ {2}} + \frac {\partial^ {2} x}{\partial \eta^ {2}}\right) + \frac {\partial^ {2} u}{\partial y \partial x} \left(\frac {\partial x}{\partial \xi} \frac {\partial y}{\partial \xi} + \frac {\partial x}{\partial \eta} \frac {\partial y}{\partial \eta}\right) +
$$

$$
\frac {\partial^ {2} u}{\partial y ^ {2}} \left[ \left(\frac {\partial y}{\partial \xi}\right) ^ {2} + \left(\frac {\partial y}{\partial \eta}\right) ^ {2} \right] + \frac {\partial u}{\partial y} \left[ \frac {\partial^ {2} y}{\partial \xi^ {2}} + \frac {\partial^ {2} y}{\partial \eta^ {2}} \right]
$$

因

$$
\frac {\partial^ {2} x}{\partial \xi^ {2}} + \frac {\partial^ {2} x}{\partial \eta^ {2}} = 0, \frac {\partial^ {2} y}{\partial \xi^ {2}} + \frac {\partial^ {2} y}{\partial \eta^ {2}} = 0
$$

$$
(x = \varphi (\xi , \eta), y = \psi (\xi , \eta)) \text {为调和函数})
$$

$\frac{\partial x}{\partial \xi} = \frac{\partial y}{\partial \eta}, \frac{\partial x}{\partial \eta} = -\frac{\partial y}{\partial \xi} (\psi (\xi, \eta)$ 为 $\varphi (\xi, \eta)$ 的共轭调和函数）

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0 (u (x, y) \text {为调和函数})
$$

所以

$$
\frac {\partial^ {2} H}{\partial \xi^ {2}} + \frac {\partial^ {2} H}{\partial \eta^ {2}} =
$$

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} \left[ \left(\frac {\partial x}{\partial \xi}\right) ^ {2} + \left(\frac {\partial x}{\partial \eta}\right) ^ {2} \right] + \frac {\partial^ {2} u}{\partial y ^ {2}} \left[ \left(- \frac {\partial x}{\partial \eta}\right) ^ {2} + \left(\frac {\partial x}{\partial \xi}\right) ^ {2} \right] =
$$

$$
\left[ \left(\frac {\partial x}{\partial \xi}\right) ^ {2} + \left(\frac {\partial x}{\partial \eta}\right) ^ {2} \right] \left(\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}}\right) = 0
$$

这就证明了函数 $H(\xi, \eta) = u[\varphi(\xi, \eta), \psi(\xi, \eta)]$ 为调和函数.

证法2 对于调和函数 $u(x, y)$ ，总存在函数 $v(x, y)$ 使 $u(x, y) + \mathrm{i}v(x, y) \stackrel{\mathrm{def}}{=} f(x + \mathrm{i}y) = f(z)$ 为 $z$ 的解析函数。又由 $y =$ $\psi (\xi ,\eta)$ 为 $x = \varphi (\xi ,\eta)$ 的共轭调和函数可知， $x + \mathrm{i}y = \varphi (\xi ,\eta) +$ $\mathrm{i}\psi (\xi ,\eta)\stackrel {\mathrm{def}}{=}g(\xi +\mathrm{i}\eta)$ 是复变量 $\xi +\mathrm{i}\eta$ 的解析函数．于是复合函数 $f[g(\xi +\mathrm{i}\eta)]$ 是复变量 $\xi +\mathrm{i}\eta$ 的解析函数，而

$f[\xi (\xi +\mathrm{i}\eta)] = u[\varphi (\xi ,\eta),\psi (\xi ,\eta)] + \mathrm{i}v[\varphi (\xi ,\eta),\psi (\xi ,\eta)]$ 故 $f[g(\xi +\mathrm{i}\eta)]$ 的实部 $u[\varphi (\xi ,\eta),\psi (\xi ,\eta)]$ 为调和函数.

## 二、习题三

1. 求积分 $\int_{|z|=1} \frac{1}{z+2} dz$ ，从而证明 $\int_0^\pi \frac{1+2\cos\theta}{5+4\cos\theta} d\theta = 0$ .

2. 计算下列积分：

(1) $\int_{C} \frac{\mathrm{d}z}{z(z^2 - 1)}$ ，其中 $C$ 为不经过点0,1与-1的正向简单闭曲线；

(2) $\int_{|z|=R} \frac{\mathrm{d} z}{z^3 (z + 1)(z - 2)}$ , 其中 $R > 0, R \neq 1$ 且 $R \neq 2$ ;

(3) $\int_{|z| = \rho} \frac{|\mathrm{d}z|}{|z - a|^4}$ , 其中 $\rho > 0, |a| \neq \rho$ .

3. 若 $F(z)$ 在区域 $D$ 内解析, $C$ 是 $D$ 内以 $A, B$ 为端点的直线段, 试证明存在数 $\lambda(|\lambda| \leqslant 1)$ 与 $\xi \in C$ , 使得

$F(B)-F(A)=\lambda(B-A)F'(\xi)$ (Darboux 中值定理)

4. 证明

$$
\left(\frac {z ^ {n}}{n !}\right) ^ {2} = \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {z ^ {n} \mathrm{e} ^ {z t}}{n ! t ^ {n}} \frac {\mathrm{d} t}{t}
$$

其中 $C$ 是围绕原点的一条正向简单闭曲线.

5. 设 $C$ 表示正向圆周 $x^{2} + y^{2} = 3, f(z) = \int_{c} \frac{3\xi^{2} + 7\xi + 1}{\xi - z} \mathrm{d}\xi$ , 求 $f'(1 + i)$ .

6. 设 $f(z)$ 在区域 $D$ 内解析, $C$ 为 $D$ 内的正向圆周: $|z| = R$ ,

它的内部全含于 $D$ 。设 $a$ 为 $C$ 内一点，试证

$$
f (a) = \frac {1}{2 \pi i} \int_ {c} \frac {(R ^ {2} - a a ^ {*}) f (z)}{(z - a) (R ^ {2} - a ^ {*} z)} d z
$$

7. 设 $f(z)$ 在 $|z| \leqslant 1$ 上解析，在圆周 $|z| = 1$ 上的函数值为 $f(\mathrm{e}^{\mathrm{i}\theta}) = \frac{a - \cos\theta + \mathrm{i}\sin\theta}{a^2 - 2a\cos\theta + 1}, 0 \leqslant \theta \leqslant 2\pi, a > 1$ ，试求这个函数。

8. 设 $f(z)$ 在由简单闭曲线 C 所围成的闭区域上解析, $z_{1}, z_{2}, \cdots, z_{n}$ 是 C 内不同的点, 令 $\omega_{n}(z) = (z - z_{1})(z - z_{2}) \cdots (z - z_{n})$ . 证明积分

$$
P (z) = \frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\omega_ {n} (\xi)} \frac {\omega_ {n} (\xi) - \omega_ {n} (z)}{\xi - z} \mathrm{d} \xi
$$

为在点 $z_{1}, z_{2}, \cdots, z_{n}$ 与 $f(z)$ 相等的n-1次多项式(多项式 $P(z)$ 称为拉格朗日(Lagrange)插值多项式).

9. 若 $f(z)$ 在 $|z - a| \leqslant R$ 上解析，且 $|\operatorname{Re}\{f(z)\}| \leqslant M$ ，证明 $|f(a)| \leqslant \frac{2M}{R}$ .

10. 若 $f(z)$ 在 $|z - a| < R$ 内解析，试证明对任一 $r(0 < r < R)$ 都有

$$
f ^ {\prime} (a) = \frac {\mathrm{i}}{\pi r} \int_ {0} ^ {2 \pi} \operatorname{Im} \left\{f (a + \tau \mathrm{e} ^ {\mathrm{i} \theta}) \right\} \mathrm{e} ^ {- \mathrm{i} \theta} \mathrm{d} \theta
$$

11. 若 $f(z) = u + \mathrm{i}v$ 是 $z$ 的解析函数，证明

(1) $\frac{\partial^2|f(z)|}{\partial x^2} + \frac{\partial^2|f(z)|}{\partial y^2} = \frac{|f'(z)|^2}{|f(z)|}$ (其中 $f(z) \neq 0$ );

$$
\begin{array}{r l} (2) & \frac {\partial^ {2} \ln (1 + | f (z) | ^ {2})}{\partial x ^ {2}} + \frac {\partial^ {2} \ln (1 + | f (z) | ^ {2})}{\partial y ^ {2}} = \\ & \frac {4 | f ^ {\prime} (z) | ^ {2}}{(1 + | f (z) | ^ {2}) ^ {2}}. \end{array}
$$

12. 若 $f(z) = u + \mathrm{i}v$ 是 $z$ 的解析函数而且 $u - v = (x - y)(x^2 + 4xy + y^2)$ ，试求 $u(x, y)$ 与 $v(x, y)$ .

13. 求具有下列形式的所有调和函数 u:

(1) $u = f(xy)$ ; (2) $u = f(x^2 + y^2)$ ; 

(3) $u = f\left(\frac{x^2 + y^2}{x}\right)$ ; (4) $u = f(x + \sqrt{x^2 + y^2})$ . 

14. 若 $u = u(x^2 - y^2)$ , 试求解析函数 $f(z) = u + \mathrm{i}v$ .

15. 设 $u = u(x, y)$ 为调和函数，试问对于什么函数 $f(u)$ ， $f[u(x, y)]$ 也为调和函数？

16. 如果 $\varphi(x, y)$ 和 $\psi(x, y)$ 都是调和函数，而 $s = \varphi_y - \psi_x$ ， $t = \varphi_z + \psi_y$ ，证明 $s + it$ 是 $x + iy$ 的解析函数。

## 第四章 级数

## 一、典型题分析

例 4.1 设复数 $z_{1}, z_{2}, \cdots, z_{n}, \cdots$ 全部位于半平面 $\mathrm{Re}(z) \geqslant 0$ 上，且级数 $\sum_{n=1}^{\infty} z_{n}$ 和 $\sum_{n=1}^{\infty} z_{n}^{2}$ 都收敛，证明级数 $\sum_{n=1}^{\infty} |z_{n}|^{2}$ 也收敛。

【分析】对于复数项级数 $\sum_{n=1}^{\infty} z_n$ ，若令 $z_n = x_n + \mathrm{i}y_n$ ，则 $\sum_{n=1}^{\infty} z_n$ 收敛的充要条件是实级数 $\sum_{n=1}^{\infty} x_n$ 与 $\sum_{n=1}^{\infty} y_n$ 收敛。这样复级数的敛散性问题就转化为实级数的敛散性问题，我们可借助于高等数学中有关实级数的结论去证明此题。

证 令 $z_{n} = x_{n} + \mathrm{i}y_{n}$ ，由题设

$\sum_{n=1}^{\infty} z_n$ 收敛 $\Leftrightarrow \sum_{n=1}^{\infty} x_n$ 收敛且 $\sum_{n=1}^{\infty} y_n$ 收敛；

$\sum_{n=1}^{\infty} z_n^2$ 收敛 $\Leftrightarrow \sum_{n=1}^{\infty} (x_n^2 - y_n^2)$ 收敛且 $\sum_{n=1}^{\infty} x_n y_n$ 收敛

注意到 $\operatorname{Re}(z_n) = x_n \geqslant 0$ ，利用正项级数比较审敛法，由 $\sum_{n=1}^{\infty} x_n$ 收敛可推出 $\sum_{n=1}^{\infty} x_n^2$ 收敛（因为当 $n$ 充分大时 $x_n \to 0$ ，便有 $0 \leqslant x_n^2 \leqslant x_n$ ），于是由 $|z_n|^2 = x_n^2 + y_n^2 = 2x_n^2 - (x_n^2 - y_n^2)$ 可知级数 $\sum_{n=1}^{\infty} |z_n|^2 =$ 

$2\sum_{n = 1}^{\infty}x_n^2 -\sum_{n = 1}^{\infty}(x_n^2 -y_n^2)$ 收敛.

例 4.2 假定复数 $z_{1}, z_{2}, \cdots, z_{n}, \cdots$ 全部位于扇形 $-\alpha \leqslant \arg z \leqslant \alpha \left(0 < \alpha < \frac{\pi}{2}\right)$ 内，证明级数 $\sum_{n=1}^{\infty} z_{n}$ 与 $\sum_{n=1}^{\infty} |z_{n}|$ 为同时收敛或同时发散。

【分析】令 $z_{n} = x_{n} + \mathrm{i}y_{n}$ ，由 $-\alpha \leqslant \arg z_n \leqslant \alpha$ 且 $0 < \alpha < \frac{\pi}{2}$ 可知 $x_{n} \geqslant 0$ 且

$$
x _ {n} = | z _ {n} | \cos (\arg z _ {n}) \geqslant | z _ {n} | \mathrm{cso} \alpha
$$

然后利用实级数的有关结论.

证 令 $z_{1} = x_{n} + \mathrm{i}y_{n}$ , 若 $\sum_{n=1}^{\infty} z_{n}$ 收敛, 则 $\sum_{n=1}^{\infty} x_{n}$ 收敛. 于是由 $|z_{n}| \leqslant \frac{x_{n}}{\cos\alpha}$ 及正项级数的比较审敛法可知 $\sum_{n=1}^{\infty} |z_{n}|$ 收敛. 反之由 $\sum_{n=1}^{\infty} |z_{n}|$ 收敛易知 $\sum_{n=1}^{\infty} z_{n}$ 收敛. 若 $\sum_{n=1}^{\infty} |z_{n}|$ 发散, 则由 $|z_{n}| \leqslant \frac{x_{n}}{\cos\alpha}$ 及正项级数的比较审敛法可知 $\sum_{n=1}^{\infty} x_{n}$ 发散, 从而 $\sum_{n=1}^{\infty} z_{n}$ 发散. 反之由 $\sum_{n=1}^{\infty} z_{n}$ 发散易知 $\sum_{n=1}^{\infty} |z_{n}|$ 发散. 故在所给条件下级数 $\sum_{n=1}^{\infty} z_{n}$ 与 $\sum_{n=1}^{\infty} |z_{n}|$ 是同时收敛或同时发散的.

例4.3 设级数 $\sum_{n=1}^{\infty} c_n$ 收敛, 而级数 $\sum_{n=1}^{\infty} |c_n|$ 发散, 证明幂级数 $\sum_{n=1}^{\infty} c_n z^n$ 的收敛半径为 1.

证 级数 $\sum_{n=1}^{\infty} c_n$ 收敛相当于幂级数 $\sum_{n=1}^{\infty} c_n z^n$ 在 $z = 1$ 处收敛. 于是由阿贝尔(Abel)定理, 对于满足 $|z| < 1$ 的 $z$ , 级数 $\sum_{n=1}^{\infty} c_n z^n$ 必绝对收敛．从而该级数的收敛半径 $R \geqslant 1$ ．但若 $R > 1$ 时，幂级数 $\sum_{n=1}^{\infty} c_n z^n$ 在收敛圆 $|z| < R$ 内绝对收敛，特别地在 $z = 1 (< R)$ 处也绝对收敛，即 $\sum_{n=1}^{\infty} |c_n|$ 收敛，这显然与已知矛盾．故幂级数 $\sum_{n=1}^{\infty} c_n z^n$ 的收敛半径 $R = 1$ ．

例4.4 求幂级数 $\sum_{n=1}^{\infty} (-i)^n \left(1 + \sin \frac{1}{n}\right)^{-n^2} z^n$ 的收敛半径.

【分析】此题应用公 $R = \lim_{n\to +\infty}\left|\frac{a_n}{a_{n+1}}\right|$ 求收敛半径比较困难，而 $a_{n}$ 具有 $(b_{n})^{n}$ 的形式，所以应考虑用公式： $\frac{1}{R} = \lim_{n\to \infty}\sqrt[n]{|a_n|}$ 

解 因 $\lim_{n\to \infty}\sqrt[n]{|(-i)^n)\left(1 + \sin\frac{1}{n}\right)^{-n^2}} =$ $\lim_{n\to \infty}\left(1 + \sin \frac{1}{n}\right)^{-n} =$ $\lim_{n\to \infty}\left[\left(1 + \sin \frac{1}{n}\right)^{\frac{1}{\sin\frac{1}{n}}}\right]^{-\frac{\sin\frac{1}{n}}{\frac{1}{n}}} = e^{-1}$ 

故所求的收敛半径为 R = e.

例4.5 求幂级数 $\sum_{n=1}^{\infty} \frac{z^n}{a^n + \mathrm{i}b^n} (a > 0, b > 0)$ 的收敛半径.

解 用公式 $\frac{1}{R} = \lim_{n\to \infty}\sqrt[n]{|a_n|}$ 可知

$$
R = \lim _ {n \rightarrow \infty} \sqrt [ n ]{| a ^ {n} + i b ^ {n} |} = \lim _ {n \rightarrow \infty} (a ^ {2 n} + b ^ {2 n}) ^ {\frac {1}{2 n}}
$$

因

$$
\max \{a, b \} \leqslant (a ^ {2 n} + b ^ {2 n}) ^ {\frac {1}{2 n}} \leqslant 2 ^ {\frac {1}{2 n}} \max \{a, b \}
$$

故 $\lim_{n\to \infty}(a^{2n} + b^{2n})^{\frac{1}{2n}} = \max \{a,b\}$ 。该级数的收敛半径 $R = \max \{a, b\}$ 。

例 4.6 求下列幂级数的收敛半径：

(1) $\sum_{n=1}^{\infty} (-i)^{n-1} \frac{(2n-1)}{2^n} z^{2n-1}$ ; 

(2) $\sum_{n=1}^{\infty}\left(\frac{\mathrm{i}}{n}\right)^{n}(z - 1)^{n(n+1)}$ . 

【分析】本题有 $a_{n} = 0$ 的情形，不能套用公式 $R = \lim_{n\to \infty}\left|\frac{a_n}{a_{n + 1}}\right|$ 或 $\frac{1}{R} = \lim_{n\to \infty}\sqrt[n]{|a_n|}$ . 但仍可用比值审敛法或根值审敛法求收敛半径.

解 (1) 记 $f_{n}(z) = (-\mathrm{i})^{n-1} \frac{(2n-1)}{2^n} z^{2n-1}$ , 则 $\lim_{n \to \infty} \left| \frac{f_{n+1}(z)}{f_n(z)} \right| = \lim_{n \to \infty} \frac{(2n+1) 2^n |z|^2 n+1}{(2n-1) 2^{n+1} |z|^2 n-1} = \frac{1}{2} |z|^2$ 当 $\frac{1}{2} |z|^2 < 1$ 即 $|z| < \sqrt{2}$ 时, 原级数绝对收敛; 当 $\frac{1}{2} |z|^2 > 1$ 即 $|z| > \sqrt{2}$ 时, 原级数发散. 故原级数的收敛半径为 $R = \sqrt{2}$ .

(2) 记 $f_{n}(z) = \left(\frac{\mathrm{i}}{n}\right)^{n}(z - 1)^{s(n + 1)}$ ，则

$$
\begin{array}{r l} {\underset {n \to \infty} {\lim} \sqrt [ n ]{| f _ {n} (z) |} = \underset {n \to \infty} {\lim} \sqrt [ n ]{\left| \frac {(z - 1) ^ {n (n + 1)}}{n ^ {n}} \right|} =} \\ & {\underset {n \to \infty} {\lim} \frac {| z - 1 | ^ {n + 1}}{n} =} \\ & {\quad \left| 0, \quad \text {若} | z - 1 | \leqslant 1; \right.} \\ & {\quad \left| \infty , \quad \text {若} | z - 1 | > 1 \right.} \end{array}
$$

所以，当且仅当 $|z - 1| \leqslant 1$ 时级数绝对收敛。故该级数的收敛半径 $R = 1$ 。

注1 在第(1)小题中, 若套用公式 $R = \lim_{n \to \infty} \left| \frac{a_n}{a_{n+1}} \right|$ , 将会得到 $R = 2$ 的错误结果.

注2 求形如 $\sum_{n=0}^{\infty} a_n z^{2n}$ 或 $\sum_{n=0}^{\infty} a_n z^{2n+1} (a_n \neq 0)$ 缺项级数的收敛半径时，若先求出极限 $\lim_{n \to \infty} \left| \frac{a_n}{a_{n-1}} \right| = r$ ，则它们的收敛半径 $R = \sqrt{r}$ . 一般地，对于级数$\sum_{n=0}^{\infty} a_n z^{kn+l} (a_n \neq 0, k$ 及 $l$ 均为正整数). 若 $\lim_{n \to \infty} \left| \frac{a_n}{a_{n+1}} \right| = r$ , 则比级数的收敛半径 $R = \sqrt[k]{r}$ .

注3 级数 $\sum_{n=1}^{\infty} a_n (z - 1)^{n(x+1)}$ 或类似形式的缺项级数的收敛半径也可用公式: $\frac{1}{R} = \lim_{n \to \infty} |a_n|^{\frac{1}{n(n+1)}}$ 或相应的公式确定.

例4.7 求罗朗级数 $\sum_{n = -\infty}^{\infty}c_n(z - 2)^n$ 的收敛圆环，其中

$$
c _ {0} = 1, c _ {n} = \frac {n !}{n ^ {n}}, c _ {n} = 1 + \frac {1}{2} + \dots + \frac {1}{n}, (n = 1, 2, \dots)
$$

【分析】罗朗级数 $\sum_{n = -\infty}^{\infty}c_n(z - a)^n$ 的收敛区域是圆环： $r < |z - a| < R$ 。其内、外半径 $r$ ， $R$ 分别由幂级数 $\sum_{n=1}^{\infty}c_{-n}\xi^n$ （其中 $\xi = \frac{1}{z - a}$ ）与 $\sum_{n=0}^{\infty}c_n(z - a)^n$ 的收敛半径来确定。

解 对于罗朗级数 $\sum_{n = -\infty}^{\infty}c_n(z - 2)^n =$ 

$\sum_{n=1}^{\infty}\left(1+\frac{1}{2}+\cdots+\frac{1}{n}\right)\frac{1}{(z-2)^{n}}+1+\sum_{n=1}^{\infty}\frac{n!}{n^{n}}(z-2)^{n}$ ,幂级数 $\sum_{n=1}^{\infty}\left(1+\frac{1}{2}+\cdots+\frac{1}{n}\right)\xi^{n}$ 的系数 $a_{n}=1+\frac{1}{2}+\cdots+\frac{1}{n}$ , 因 $\left|\frac{a_{n+1}}{a_n}\right|=1+\frac{\frac{1}{n+1}}{1+\frac{1}{2}+\cdots+\frac{1}{n}}, 1 \leqslant \left|\frac{a_{n+1}}{a_n}\right| \leqslant 1+\frac{1}{n+1}$ , 当 $n \to \infty$ 时, $\left|\frac{a_{n+1}}{a_n}\right| \to 1$ , 收敛半径 $R_{1}=1$ .

幂级数 $\sum_{n=1}^{\infty} \frac{n!}{n^n}(z-2)^n$ 的系数 $a_n = \frac{n!}{n^n}$ , 因 $\left|\frac{a_n}{a_{n+1}}\right| = \left(1 + \frac{1}{n}\right)^n \to e (n \to \infty)$ , 收敛半径 $R_2 = e$ .

故所求的收敛圆环为 $1 = \frac{1}{R_1} < |z - 2| < R_2 = e$ 或 $1 < |z|$ 

-2|<e. 

例4.8 将函数 $f(z) = \left(3 + \frac{z^2}{2}\right)\sin z$ 展开成 $z$ 的幂级数至含 $z^5$ 的项.

解法1 (直接法) $f(z) = \left(3 + \frac{z^2}{2}\right)\sin z, f(0) = 0$ 

$$
f ^ {\prime} (z) = z \sin z + \left(3 + \frac {z ^ {2}}{2}\right) \cos z, f ^ {\prime} (0) = 3
$$

$$
f ^ {\prime \prime} (z) = 2 z \cos z - 2 \sin z - \frac {z ^ {2}}{2} \sin z, f ^ {\prime \prime} (0) = 0
$$

$$
f ^ {\prime \prime} (z) = - 3 z \sin z - \frac {z ^ {2}}{2} \cos z, f ^ {\prime \prime} (0) = 0
$$

$$
f ^ {(4)} (z) = - 3 \sin z - 4 z \cos z + \frac {z ^ {2}}{2} \sin z, f ^ {(4)} (0) = 0
$$

$$
f ^ {(5)} (z) = - 7 \cos z + 5 z \sin z + \frac {z ^ {2}}{2} \cos z, f ^ {(5)} (0) = - 7
$$

展开式为

$$
\left(3 + \frac {z ^ {2}}{2} \right\rvert \sin z = 3 z - \frac {7}{5 !} z ^ {5} + \dots (| z | <   + \infty)
$$

解法 2 （间接法） 利用展开式

$$
\begin{array}{r l} & \sin z = z - \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} - \dots + (- 1) ^ {n} \frac {z ^ {2 n + 1}}{(2 n + 1) !} + \dots (| z | \\ & <   + \infty) \\ & f (z) = 3 \sin z + \frac {z ^ {2}}{2} \sin z = \\ & \quad 3 \left\{z - \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} - \dots \right\} + \\ & \quad \frac {z ^ {2}}{2} \left\{z - \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} - \dots \right\} = \\ & \quad 3 z - \frac {7}{5 !} z ^ {5} + \dots (| z | <   + \infty) \end{array}
$$

注 对于一般的函数 $f(z)$ , 求其 $n$ 阶导数的通式是比较困难的, 因此用直接展开法求函数的幂级数展开式是比较复杂的. 往往采用所谓间接法, 就是根据函数的幂级数展开式的唯一性, 利用一些已知的函数的幂级数展开式：再通过对幂级数进行变量代换，四则运算和分析运算（逐项微分，逐项积分等）求出所给函数的幂级数展开式．为此必须掌握一些基本函数（如 $e^{z}$ ， $\sin z$ ， $\cos z$ ， $\ln(1+z)$ ， $(1+z)^{n}$ 等）的幂级数展开式．

例4.9 写出下列函数关于 $z$ 的幂级数展开式：

(1) $\sin^3 z$ ; (2) $\frac{z\cos\theta - z^2}{1 - 2z\cos\theta + z^2}$ ; (3) $e^z\sin z$ . 

解

$$
\begin{array}{r l} (1) \sin^ {3} z & = \frac {3}{4} \sin z - \frac {1}{4} \sin 3 z = \\ & \frac {3}{4} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {2 n + 1}}{(2 n + 1) !} - \\ & \frac {1}{4} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {3 ^ {2 n + 1} z ^ {2 n + 1}}{(2 n + 1) !} = \\ & \frac {3}{4} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n + 1} \frac {3 ^ {2 n} - 1}{(2 n + 1) !} z ^ {2 n + 1} \\ & (| z | <   + \infty) \end{array}
$$

$$
\begin{array}{r l} \frac {z \cos \theta - z ^ {2}}{1 - 2 z \cos \theta + z ^ {2}} & = - 1 - \frac {1}{2} \left[ \frac {\cos \theta + i \sin \theta}{z - (\cos \theta + i \sin \theta)} + \right. \\ & \left. \frac {\cos \theta - i \sin \theta}{z - (\cos \theta - i \sin \theta)} \right] = \\ & - 1 + \frac {1}{2} \left[ \frac {1}{1 - z e ^ {- i \theta}} + \frac {1}{1 - z e ^ {i \theta}} \right] = \\ & - 1 + \frac {1}{2} \left[ \sum_ {n = 0} ^ {\infty} e ^ {- i n \theta} z ^ {n} + \sum_ {n = 0} ^ {\infty} e ^ {i n \theta} z ^ {n} \right] = \end{array}
$$

$$
\sum_ {n = 1} ^ {\infty} \cos n \theta z ^ {n} \quad (| z | <   1)
$$

(3) 解法 1

$$
\begin{array}{r l} \mathrm{e} ^ {z} \sin z & = \mathrm{e} ^ {z} \frac {\mathrm{e} ^ {z i} - \mathrm{e} ^ {- z i}}{2 \mathrm{i}} = \frac {1}{2 \mathrm{i}} \left\{\mathrm{e} ^ {(i + \mathrm{i}) z} - \mathrm{e} ^ {(1 - \mathrm{i}) z} \right\} = \\ & \frac {1}{2 \mathrm{i}} \left\{\sum_ {n = 0} ^ {\infty} \frac {(1 + \mathrm{i}) ^ {n}}{n !} z ^ {n} - \sum_ {n = 0} ^ {\infty} \frac {(1 - \mathrm{i}) ^ {n}}{n !} z ^ {n} \right\} = \\ & \frac {1}{2 \mathrm{i}} \sum_ {n = 0} ^ {\infty} \frac {(1 + \mathrm{i}) ^ {n} - (1 - \mathrm{i}) ^ {n}}{n !} z ^ {n} = \end{array}
$$

$$
\frac {1}{2 \mathrm{i}} \sum_ {n = 0} ^ {\infty} \frac {2 \mathrm{i} 2 ^ {\frac {n}{2}} \sin \frac {n \pi}{4}}{n !} z ^ {n} = \sum_ {n = 0} ^ {\infty} \frac {2 ^ {\frac {n}{2}} \sin \frac {n \pi}{4}}{n !} z ^ {n} (| z | <   + \infty)
$$

解法2 $f(z) = \mathrm{e}^{z}\sin z$ 在复平面上解析，其幂级数展开式的收敛半径 $R = +\infty$ 。又因为

$$
f ^ {\prime} (z) = \mathrm{e} ^ {z} \sin z + \mathrm{e} ^ {z} \cos z = \sqrt {2} \mathrm{e} ^ {z} \sin \left(z + \frac {\pi}{4}\right)
$$

$$
\begin{array}{r l} f ^ {\prime \prime} (z) & = \sqrt {2} \left[ e ^ {z} \sin \left(z + \frac {\pi}{4}\right) + e ^ {z} \cos \left(z + \frac {\pi}{4}\right) \right] = \\ & (\sqrt {2}) ^ {2} e ^ {z} \sin \left(z + \frac {2 \pi}{4}\right) \end{array}
$$

$$
f ^ {(n)} (z) = (\sqrt {2}) ^ {n} \mathrm{e} ^ {z} \sin \left(z + \frac {n \pi}{4}\right)
$$

故 $f^{(n)}(0) = (\sqrt{2})^n\sin \frac{n\pi}{4}$ ，从而

$$
\mathrm{e} ^ {z} \sin z = \sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} (0)}{n !} z ^ {n} = \sum_ {n = 0} ^ {\infty} \frac {(\sqrt {2}) ^ {n} \sin \frac {n \pi}{4}}{n !} z ^ {n} (| z <   + \infty)
$$

解法3 因为

$$
\begin{array}{r l} & {\mathrm{e} ^ {z} = 1 + z + \frac {1}{2 !} z ^ {2} + \frac {1}{3 !} z ^ {3} + \dots + \frac {1}{n !} z ^ {n} + \dots (| z | <   + \infty)} \\ & {\sin z = z - \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} -} \\ & {\qquad \dots + (- 1) ^ {n} \frac {1}{(2 n + 1) !} z ^ {2 n + 1} + \dots (| z | <   + \infty)} \end{array}
$$

故由幂级数的乘法法则得

$$
\begin{array}{r l} \mathrm{e} ^ {z} \sin z & = \left(1 + z + \frac {1}{2 !} z ^ {2} + \dots + \frac {1}{n !} z ^ {n} + \dots\right) \times \\ & \left(z - \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} - \dots + \right. \\ & \left. (- 1) ^ {n} \frac {z ^ {2 n + 1}}{(2 n + 1) !} + \dots\right) = \end{array}
$$

$$
\begin{array}{l} z + z ^ {2} - \frac {1}{3} z ^ {3} - \frac {1}{3 0} z ^ {5} + \\ \dots + \frac {(- 4) ^ {n} z ^ {4 n + 1}}{(4 n + 1) !} + \frac {2 (- 4) ^ {n} z ^ {4 n + 2}}{(4 n + 2) !} + \\ \frac {2 (- 4) ^ {n} z ^ {4 n + 3}}{(4 n + 3) !} + \dots (| z | <   + \infty) \end{array}
$$

例4.10 写出函数 $\mathrm{e}^z\ln (1 + z)$ 的幂级数展式至含 $z^5$ 项为止，并指明其收敛范围。

解 由 $\epsilon^z$ 与 $\ln (1 + z)$ 的展开式

$$
\begin{array}{r l} \mathrm{e} ^ {z} & = 1 + z + \frac {1}{2 !} z ^ {2} + \dots + \frac {1}{n !} z ^ {n} + \dots \quad (| z | <   + \infty) \\ \ln (1 + z) & = z - \frac {1}{2} z ^ {2} + \frac {1}{3} z ^ {3} - \dots + \\ & (- 1) ^ {n - 1} \frac {1}{n} z ^ {n} + \dots \quad (| z | <   1) \end{array}
$$

利用级数的乘法可知

$$
\begin{array}{r l} \mathrm{e} ^ {z} \ln (1 + z) & = \left(1 + z + \frac {1}{2 !} z ^ {2} + \dots + \frac {1}{n !} z ^ {n} + \dots\right) \times \\ & \left(z - \frac {1}{2} z ^ {2} + \frac {1}{3} z ^ {3} - \dots + (- 1) ^ {n - 1} \frac {1}{n} z ^ {n} + \dots\right) = \\ & z + \frac {1}{2} z ^ {2} + \frac {1}{3} z ^ {3} + \frac {3}{4 0} z ^ {5} + \dots \quad (| z | <   1) \end{array}
$$

例4.11 写出函数 $\frac{\mathrm{e}^{z^2}}{\cos z}$ 与 $\sin \frac{z}{1 - z}$ 的幂级数展开式至含 $z^1$ 项为止，并指明其收敛范围，

解（1）函数 $\frac{\mathrm{e}^{z^2}}{\cos z}$ 距原点最近的奇点是 $\pm \frac{\pi}{2}$ ，其距离就是函数在原点处幂级数展式的收敛半径，即 $R = \frac{\pi}{2}$ ，收敛范围为 $|z| < \frac{\pi}{2}$ .

由

$$
\mathrm{e} ^ {z ^ {2}} = 1 + z ^ {2} + \frac {1}{2 !} z ^ {4} + \dots + \frac {1}{n !} z ^ {2 n} + \dots (| z | <   + \infty)
$$

$$
\cos z = 1 - \frac {1}{2 !} z ^ {2} + \frac {1}{4 !} z ^ {4} - \dots + \frac {(- 1) ^ {n}}{(2 n) !} z ^ {2 n} + \dots (| z | <   + \infty)
$$

及幂级数的除法,可设

$$
\frac {\mathrm{e} ^ {z ^ {2}}}{\cos z} = c _ {0} + c _ {1} z + c _ {2} z ^ {2} + \dots + c _ {n} z ^ {n} + \dots \quad (| z | <   \frac {\pi}{2})
$$

注意到 $e^{z^{2}}$ 与 $\cos z$ 均为偶函数，其展开式中不含 $z^{2n+1}$ 项，可知 $c_{1}=c_{3}=c_{5}=\cdots=0$ ，于是

$$
\begin{array}{r l} \left(1 + z ^ {2} + \frac {1}{2 !} z ^ {4} + \dots\right) & = (c _ {0} + c _ {2} z ^ {2} + c _ {4} z ^ {4} + \dots) \times \\ & \left(1 - \frac {1}{2 !} z ^ {2} + \frac {1}{4 !} z ^ {4} - \dots\right) = \\ & c _ {0} + \left(c _ {2} - \frac {c _ {0}}{2}\right) z ^ {2} + \\ & \left(c _ {4} - \frac {c _ {2}}{2 !} + \frac {c _ {0}}{4 !}\right) z ^ {4} + \dots \end{array}
$$

比较同幂项系数得

$$
c _ {0} = 1, \quad c _ {2} = \frac {3}{2}, c _ {4} = \frac {2 9}{2 4}, \dots
$$

故

$$
\frac {\mathrm{e} ^ {z ^ {2}}}{\cos z} = 1 + \frac {3}{2} z ^ {2} + \frac {2 9}{2 4} z ^ {4} + \dots (| z | <   \frac {\pi}{2})
$$

(2) 将函数 $\sin z$ 与 $\frac{z}{1 - z}$ 的展开式作复合运算并利用幂级数的乘法运算可知当 $|z| < 1$ 时

$$
\begin{array}{r l} \sin \frac {z}{1 - z} & = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(2 n + 1) !} \left(\frac {z}{1 - z}\right) ^ {2 n + 1} = \\ & \left(\frac {z}{1 - z}\right) - \frac {1}{3 !} \left(\frac {z}{1 - z}\right) ^ {3} + \dots = \\ & (z + z ^ {2} + z ^ {3} + \dots) - \\ & \frac {1}{3 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {3} + \dots = \end{array}
$$

$$
z + z ^ {2} + \left(1 - \frac {1}{3 !}\right) z ^ {3} +
$$

$$
\left(1 - 3 \frac {1}{3 !}\right) z ^ {4} + \dots =
$$

$$
z + z ^ {2} + \frac {5}{6} z ^ {3} + \frac {1}{2} z ^ {4} + \dots
$$

故

$$
\sin \frac {z}{1 - z} = z + z ^ {2} + \frac {5}{6} z ^ {3} + \frac {1}{2} z ^ {4} + \dots \quad (| z | <   1)
$$

例 4.12 菲波那契(Fibonacci)数列 $\{c_{n}\}$ 定义为 $c_{c}=0, c_{1}=1, c_{n}=c_{n-1}+c_{n-2}(n=2,3,\cdots)$ ，求证 $c_{n}$ 是一有理函数的泰勒系数，并确定 $c_{n}$ 的表达式。

【分析】不妨先设 $c_{n}$ 为函数 $f(z)$ 的泰勒系数，则 $f(z) = \sum_{n=0}^{\infty} c_{n} z^{n}$ . 于是由 $c_{n} = c_{n-1} + c_{n-2}$ 可确定出 $f(z)$ 满足的关系式，求出 $f(z)$ . 再将 $f(z)$ 展开为泰勒级数，其系数就是 $c_{n}$ 的表达式.

证 不难验证数列 $\{c_{n}\}$ 是单调递增的且 $c_{n} \leqslant 2c_{n-1}(n \geqslant 2)$ , 于是

$$
\begin{array}{r l} 0 <   c _ {n} \leqslant 2 c _ {n - 1} \leqslant 2 ^ {2} c _ {n - 2} \leqslant \dots \leqslant 2 ^ {n - 1} c _ {1} = 2 ^ {n - 1} & (n > 1) \\ \sqrt [ n ]{| c _ {n} |} \leqslant 2 \end{array}
$$

以 $c_{n}$ 为系数的幂级数 $\sum_{n=0}^{\infty} c_{n} z^{n}$ 的收敛半径 $R \geqslant \frac{1}{2}$ . 设

$$
f (z) = \sum_ {n = 0} ^ {\infty} c _ {n} z ^ {n} \quad (| z | <   R)
$$

由 $c_{n}=c_{n-1}+c_{n-2}(n=2,3,\cdots)$ 可得 $\sum_{n=2}^{\infty}c_{n}z^{n}=\sum_{n=2}^{\infty}c_{n-1}z^{n}+\sum_{n=2}^{\infty}c_{n-2}z^{n}$ ，而

$$
\sum_ {n = 2} ^ {\infty} c _ {n} z ^ {n} = \sum_ {n = 0} ^ {\infty} c _ {n} z ^ {n} - (c _ {0} + c _ {1} z) = f (z) - z
$$

$$
\sum_ {n = 2} ^ {\infty} c _ {n - 1} z ^ {n} = z \sum_ {n = 2} ^ {\infty} c _ {n - 1} z ^ {n - 1} = z \sum_ {n = 0} ^ {\infty} c _ {n} z ^ {n} = z f (z)
$$

$$
\sum_ {n = 2} ^ {\infty} c _ {n - 2} z ^ {n} = z ^ {2} \sum_ {n = 2} ^ {\infty} c _ {n - 2} z ^ {n - 2} = z ^ {2} \sum_ {n = 0} ^ {\infty} c _ {n} z ^ {n} = z ^ {2} f (z)
$$

所以 $f(z) - z = zf(z) + z^2 f(z)$ ，即 $f(z) = \frac{z}{1 - z - z^2}$ 为有理函数。

又因为

$$
\begin{array}{r l} f (z) & = \frac {z}{\left[ 1 - \frac {(1 + \sqrt {5}) z}{2} \right] \left[ 1 - \frac {(1 - \sqrt {5}) z}{2} \right]} = \\ & \frac {1}{\sqrt {5}} \left[ \frac {1}{1 - \frac {(1 + \sqrt {5}) z}{2}} - \frac {1}{1 - \frac {(1 - \sqrt {5}) z}{2}} \right] = \\ & \frac {1}{\sqrt {5}} \sum_ {n = 0} ^ {\infty} \left[ \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n} - \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n} \right] z ^ {n} \end{array}
$$

收敛半径为 $f(z)$ 的奇点距原点的最短距离，即 $R = \frac{\sqrt{5} - 1}{2}$ . 故

$$
c _ {n} = \frac {1}{\sqrt {5}} \left[ \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n} - \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n} \right] (n = 0, 1, 2, \dots)
$$

例4.13 设解析函数 $f(z)$ 在圆 $|z| < R$ 内的泰勒展开式为 $\sum_{n=0}^{\infty} a_n z^n$ ，且 $S_n(z) = \sum_{k=0}^{n} a_k z^k$ ，试证明

$$
S _ {n} (z) = \frac {1}{2 \pi i} \int_ {| \xi | = r} f (\xi) \frac {\xi^ {n + 1} - z ^ {n + 1}}{\xi - z} \frac {\mathrm{d} \xi}{\xi^ {n + 1}} \quad (| z | <   r <   R)
$$

【分析】利用泰勒系数的计算公式，将 $a_{k} = \frac{1}{2\pi\mathrm{i}}\int_{|\xi| = r}$ $\frac{f(\xi)}{\xi^{k + 1}}\mathrm{d}\xi (k = 0,1,2,\dots)$ 代入 $S_{n}(z) = \sum_{k = 0}^{n}a_{k}z^{k}$ 即可．另外，注意到

$$
\frac {1}{\xi^ {n}} \frac {\xi^ {n + 1} - z ^ {n + 1}}{\xi - z} = \sum_ {k = 0} ^ {n} \left(\frac {z}{\xi}\right) ^ {k}
$$

我们也可以要证等式的右边出发，证明结论：

证

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = r} f (\xi) \frac {\xi^ {n + 1} - z ^ {n + 1}}{\xi - z} \frac {\mathrm{d} \xi}{\xi^ {n + 1}} =
$$

$$
\frac {1}{2 \pi i} \int_ {| \xi | = r} \frac {f (\xi)}{\xi} \sum_ {k = 0} ^ {n} \left(\frac {z}{\xi}\right) ^ {k} d \xi =
$$

$\sum_{k=0}^{n}\left(\frac{1}{2\pi\mathrm{i}}\int_{|\xi|=r}\frac{f(\xi)}{\xi^{k+1}}\mathrm{d}\xi\right)z^{k}$ (由泰勒系数公式) =

$$
\sum_ {k = 0} ^ {n} a ^ {k} z ^ {k} = S _ {n} (z)
$$

例4.14 试证明当 $0 < |z| < 1$ 时

$$
\frac {1}{4} | z | <   \left| e ^ {z} - 1 \right| <   \frac {7}{4} | z |
$$

【分析】由展开式 $e^{z}=1+z+\frac{1}{2!}z^{2}+\cdots$ 可知 $|e^{z}-1|=|z|\left|\left(1+\frac{1}{2!}z+\cdots+\frac{1}{n!}z^{n-1}+\cdots\right)\right|$ 。注意到 $|z|<1$ ，只须利用三角不等式即可。

## 证 不难看出

$|e^{x}-1|=|z|\left|\left(1+\frac{1}{2!}z+\cdots+\frac{1}{n!}z^{n-1}+\cdots\right)\right|$ . 当 0<

$|z|<1$ 时, 利用三角不等式可知

$$
\begin{array}{r l} & {| \mathrm{e} ^ {x} - 1 | \leqslant | z | \left(1 + \frac {1}{2 !} | z | + \dots + \frac {1}{n !} | z | ^ {n - 1} + \dots\right) \leqslant} \\ & {\quad | z | \left(1 + \frac {1}{2 !} + \dots + \frac {1}{n !} + \dots\right) =} \\ & {\quad | z | (\mathrm{e} - 1) <   \frac {7}{4} | z |} \end{array}
$$

$$
\begin{array}{r l} & {| \mathrm{e} ^ {z} - 1 | \geqslant | z | \left(1 - \frac {1}{2 !} | z | - \dots - \frac {1}{n !} | z | ^ {n - 1} - \dots\right) \geqslant} \\ & {\quad | z | \left(1 - \frac {1}{2 !} - \dots - \frac {1}{n !} - \dots\right) =} \end{array}
$$

$$
| z | (3 - e) > \frac {1}{4} | z |
$$

故当 $0 < |z| < 1$ 时， $\frac{1}{4} |z| < |\mathrm{e}^z - 1| < \frac{7}{4} |z|$ .

例4.15 对任一复数 $z$ ，证明 $\lim_{n\to \infty}\left(1 + \frac{z}{n}\right)^n = e^z.$ 

【分析】二项式公式及 $\mathbf{e}^{\varepsilon}$ 的展开式分别给出

$$
\begin{array}{r l} & {\left(1 + \frac {z}{n}\right) ^ {n} = 1 + z + \frac {1}{2 !} \left(1 - \frac {1}{n}\right) z ^ {2} +} \\ & {\qquad \dots + \frac {1}{k !} \left(1 - \frac {1}{n}\right) \left(1 - \frac {2}{n}\right) \dots \times} \\ & {\qquad \left(1 - \frac {k - 1}{n}\right) z ^ {k} + \dots + \frac {z ^ {n}}{n ^ {n}}} \\ & {\mathrm{e} ^ {z} = 1 + z + \frac {1}{2 !} z ^ {2} + \dots + \frac {1}{k !} z ^ {k} + \dots (| z | <   + \infty)} \end{array}
$$

且 $\left(1 + \frac{z}{n}\right)^n$ 展式中各项系数不超过 $\mathbf{e}^x$ 展开式中对应项的系数. 于是我们可用高等数学中的方法与结论从考虑 $\left|\left(1 + \frac{z}{n}\right)^n -\mathrm{e}^x\right|$ 出发证明结论.

证 令 $|z| = r$ ，不难推知，

$$
\begin{array}{l} \left| \left(1 + \frac {z}{n}\right) ^ {n} - e ^ {x} \right| = \\ \left| \sum_ {k = 2} ^ {n} \frac {1}{k !} \left[ 1 - \left(1 - \frac {1}{n}\right) \left(1 - \frac {2}{n}\right) \dots \left(1 - \frac {k - 1}{n}\right) \right] z ^ {k} + \right. \\ \left. \sum_ {k = n + 1} ^ {\infty} \frac {z ^ {k}}{k !} \right| \leqslant \sum_ {k = 2} ^ {n} \frac {1}{k !} \left[ 1 - \left(1 - \frac {1}{k}\right) \left(1 - \frac {2}{n}\right) \dots \times \right. \\ \left. \left(1 - \frac {k - 1}{n}\right) \right] r ^ {k} + \sum_ {k = n + 1} ^ {\infty} \frac {1}{k !} r ^ {k} \stackrel {\text {def}} {=} E (n) \end{array}
$$

由于 $\lim_{n\to \infty}\sum_{k = 0}^{n}\frac{r^k}{k!} = \mathrm{e}^r,\forall \epsilon >0$ ，必存在自然 $p$ ，使

$$
\left| \sum_ {k = 0} ^ {p} \frac {r ^ {k}}{k !} - \mathrm{e} ^ {r} \right| = \sum_ {k = p + 1} ^ {\infty} \frac {r ^ {k}}{k !} <   \frac {\epsilon}{2}
$$

取 $n > p$ ，可知

$$
\begin{array}{l} E (n) \leqslant \sum_ {k = 2} ^ {p} \frac {1}{k !} \left[ 1 - \left(1 - \frac {1}{n}\right) \left(1 - \frac {2}{n}\right) \dots \left(1 - \frac {k - 1}{n}\right) \right] r ^ {k} + \\ \left(\sum_ {k = p + 1} ^ {n} \frac {1}{k !} r ^ {k} + \sum_ {k = n + 1} ^ {\infty} \frac {r ^ {k}}{k !}\right) \leqslant \\ \sum_ {k = 2} ^ {p} \frac {1}{k !} \left[ 1 - \left(1 - \frac {1}{n}\right) \left(1 - \frac {2}{n}\right) \dots \left(1 - \frac {k - 1}{n}\right) \right] r ^ {k} + \\ \frac {\epsilon}{2} \end{array}
$$

而当 $n \to \infty$ 时，有限项之和

$$
\sum_ {k = 2} ^ {p} \frac {1}{k !} \left[ 1 - \left(1 - \frac {1}{n}\right)\left(1 - \frac {2}{n}\right) \dots \left(1 - \frac {k - 1}{n}\right)\right] r ^ {k} \rightarrow 0,
$$

即存在自然数 $p_1$ ，当 $n > p_1$ 时

$$
\sum_ {k = 2} ^ {p} \frac {1}{k !} \left[ 1 - \left(1 - \frac {1}{n}\right) \left(1 - \frac {2}{n}\right) \dots \left(1 - \frac {k - 1}{n}\right) \right] r ^ {k} <   \frac {\varepsilon}{2}
$$

因此，存在自然数 $N = \max \{p, p_1\}$ ，当 $n > N$ 时便有

$$
\left| \left(1 + \frac {z}{n}\right) ^ {n} - e ^ {z} \right| \leqslant E (n) <   \frac {\varepsilon}{2} + \frac {\varepsilon}{2} = \varepsilon
$$

这就是我们要证明的。

例4.16 设在 $|z| < R$ 内解析函数 $f(z)$ 有泰勒展开式 $f(z)$ $= \sum_{n=0}^{\infty} a_n z^n$ , 令 $M(r) = \max_{0 \leqslant \theta \leqslant 2\pi} |f(re^{i\theta})|$ , $0 < r < R$ . 试证明

$$
\left| a _ {n} \right| \leqslant \frac {M (r)}{r ^ {n}} \quad (n = 0, 1, 2, \dots)
$$

【分析】由泰勒系数 $a_{n}$ 的计算公式出发，用积分不等式估计 $\left|a_{n}\right|$ （参见例3.7与例3.12）.

证 由泰勒系数 $a_{n}$ 的计算公式与复积分的计算公式可知

$$
\begin{array}{r l} a _ {n} & = \frac {f ^ {(n)} (0)}{n !} = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = r} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z = \\ & \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {f (r e ^ {i \theta})}{r ^ {n}} \mathrm{e} ^ {- i n \theta} \mathrm{d} \theta \quad (n = 0, 1, 2, \dots) \end{array}
$$

于是由积分不等式得

$$
\begin{array}{r l} | a _ {n} | & \leqslant \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {| f (r e ^ {i \theta}) |}{r ^ {n}} d \theta \leqslant \\ & \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {M (r)}{r ^ {n}} d \theta = \frac {M (r)}{r ^ {n}} \end{array}
$$

故

$$
\left| a _ {n} \right| \leqslant \frac {M (r)}{r ^ {n}} \quad (n = 0, 1, 2, \dots)
$$

注 此题中的不等式通常称为柯西不等式, 它给出了解析函数的泰勒系数或导数的估计式.

例4.17 设 $f(z) = \sum_{n=0}^{\infty} a_n z^n (a_0 \neq 0)$ 的收敛半径 $R > 0$ ，且 $M = \max_{0 \leqslant \theta \leqslant 2\tau} |f(\rho e^{i\theta})| (0 < \rho < R)$ ，试证明在圆 $|z| < \frac{|a_0|}{|a_0| + M}\rho$ 内 $f(z)$ 无零点。

证 由例4.16中的柯西不等式， $|a_{n}|\leqslant\frac{M}{\rho^{n}}(n=0,1,2,\cdots)$ .
于是不难推知当 $|z| < \rho$ 时

$$
\begin{array}{r l} | f (z) - a _ {0} | & \leqslant | a _ {1} | | z | + | a _ {2} | | z | ^ {2} + \dots + | a _ {n} | | z | ^ {n} + \dots \leqslant \\ & M \left(\frac {| z |}{\rho} + \frac {| z | ^ {2}}{\rho^ {2}} + \dots + \frac {| z | ^ {n}}{\rho^ {n}} + \dots\right) = \\ & M \frac {| z |}{\rho - | z |} \end{array}
$$

从而在圆 $|z| < \frac{|a_0|}{|a_0| + M}\rho (< \rho)$ 内就有

$$
| f (z) - a _ {0} | <   M \frac {\frac {| a _ {0} |}{| a _ {0} | + M ^ {\rho}}}{\rho - \frac {| a _ {0} |}{| a _ {0} | + M ^ {\rho}}} = | a _ {0} |
$$

再由 $|a_0| - |f(z)| \leqslant |f(z) - a_0|$ （三角不等式），即知

$$
| a _ {0} | - | f (z) | <   | a _ {0} | \quad \text {或} \quad | f (z) | > 0
$$

这就证明了在圆 $|z| < \frac{|a_0|}{|a_0| + M}\rho$ 内 $f(z)$ 无零点.

例4.18 证明解析函数 $f(z)$ 的泰勒系数 $a_{n}$ 可以通过 $f(z)$ 的实部或虚部来计算。即若 $f(z) = \sum_{n=0}^{\infty} a_{n} z^{n}$ 在 $|z| < R$ 内解析， $f(re^{i\theta}) = u(r, \theta) + \mathrm{i}v(r, \theta) (r < R)$ ，则

$$
a _ {n} = \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} u (r, \theta) \mathrm{e} ^ {- \mathrm{i} n \theta} \mathrm{d} \theta
$$

或

$$
a _ {n} = \frac {\mathrm{i}}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} v (r, \theta) \mathrm{e} ^ {- \mathrm{i} n \theta} \mathrm{d} \theta \quad (n = 1, 2, \dots)
$$

证法1 类似于第三章例3.11的方法．利用泰勒系数与复积分的计算公式可知，当 $n \geqslant 1$ 时

$$
\begin{array}{r l} a _ {n} & = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = r} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z = \\ & \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} [ u (r, \theta) + \mathrm{i} v (r, \theta) ] \mathrm{e} ^ {- \mathrm{i} n \theta} \mathrm{d} \theta \end{array}\tag{1}
$$

而由积分基本定理与复积分计算公式可得

$$
\begin{array}{r l} 0 & = \frac {1}{2 \pi \mathrm{i} r ^ {2 n}} \int_ {| z | = r} z ^ {n - 1} f (z) \mathrm{d} z = \\ & \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} [ u (r, \theta) + \mathrm{i} v (r, \theta) ] \mathrm{e} ^ {\mathrm{i} n \theta} \mathrm{d} \theta \end{array}
$$

两边取共轭复数得

$$
0 = \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} [ u (r, \theta) - i v (r, \theta) ] e ^ {- i n \theta} d \theta \quad (n \geqslant 1)\tag{2}
$$

式(1)与式(2)分别相加减即得要证明的结果.

证法2 令 $z = r\mathrm{e}^{\mathrm{i}\theta}, a_n = x_n + \mathrm{i}y_n$ ，则由 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 得

$$
\begin{array}{r l} f (r \mathrm{e} ^ {\mathrm{i} \theta}) & = u (r, \theta) + \mathrm{i} v (r, \theta) = \\ & \sum_ {n = 0} ^ {\infty} (x _ {n} + \mathrm{i} y _ {n}) r ^ {n} (\cos n \theta + \mathrm{i} \sin n \theta) \end{array}
$$

比较实、虚部可知

$$
\begin{array}{l} {u (r, \theta) = x _ {0} + \sum_ {n = 1} ^ {\infty} r ^ {n} (x _ {n} \mathrm{cos} n \theta - y _ {n} \mathrm{sin} n \theta)} \\ {v (r, \theta) = y _ {0} + \sum_ {n = 1} ^ {\infty} r ^ {n} (y _ {n} \mathrm{cos} n \theta + x _ {n} \mathrm{sin} n \theta)} \end{array}
$$

这是关于 $\theta$ 的函数 $u(r, \theta)$ 与 $v(r, \theta)$ 的傅里叶展开式，其系数可用如下公式计算

$$
\begin{array}{r l} & r ^ {n} x _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} u (r, \theta) \cos n \theta \mathrm{d} \theta , \\ & - r ^ {n} y _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} u (r, \theta) \sin n \theta \mathrm{d} \theta \\ & r ^ {n} y _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} v (r, \theta) \cos n \theta \mathrm{d} \theta , \\ & r ^ {n} x _ {n} = \frac {1}{\pi} \int_ {0} ^ {2 \pi} v (r, \theta) \sin n \theta \mathrm{d} \theta \end{array}\tag{\( (n=1,2,3,\cdots) \}
$$

于是由 $a_{n} = x_{n} + \mathrm{i}y_{n}$ 得

$$
\begin{array}{r l} a _ {n} & = \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} u (r, \theta) (\cos n \theta - i \sin n \theta) d \theta = \\ & \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} u (r, \theta) e ^ {- i n \theta} d \theta \end{array}
$$

或

$$
\begin{array}{r l} a _ {n} & = \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} v (r, \theta) (\sin n \theta + i \cos n \theta) d \theta = \\ & \frac {i}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} v (r, \theta) e ^ {- i n \theta} d \theta \end{array}
$$

$$
(n = 1, 2, \dots)
$$

例 4.19 若 $f(z)=\sum_{n=0}^{\infty}a_{n}z^{n}$ 在 $|z|<1$ 内解析，而且 $\mathrm{Re}\{f(z)\}>0$ ，证明 $|a_{n}|\leqslant2\mathrm{Re}\{a_{0}\},(n=1,2,\cdots)$ 

证 函数 $f(z)$ 的泰勒系数 $a_{n}$ 可以用其实部 $\operatorname{Re}\{f(re^{i\theta})\}$ 表示如下(见例4.18):

$$
a _ {n} = \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} \operatorname{Re} \left\{f (r e ^ {i \theta}) \right\} e ^ {- i n \theta} d \theta \quad (n = 1, 2, 3, \dots , 0 <   r <   1))
$$

注意到 $\operatorname{Re}\{f(re^{i\theta})\} > 0$ ，便有

$$
\left| a _ {n} \right| \leqslant \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} \left| \operatorname{Re} \left\{f (r e ^ {- i \theta}) \right\} e ^ {- i n \theta} \right| d \theta = \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} \operatorname{Re} \left\{f (r e ^ {i \theta}) \right\} d \theta
$$

而泰勒系数 $a_0$ 为

$$
\begin{array}{r l} a _ {0} & = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = r} \frac {f (z)}{z} \mathrm{d} z = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (r e ^ {\mathrm{i} \theta}) \mathrm{d} \theta \\ & \quad \operatorname{Re} \{a _ {0} \} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \operatorname{Re} \{f (r e ^ {\mathrm{i} \theta}) \} \mathrm{d} \theta \end{array}
$$

所以 $\left|a_{n}\right|\leqslant\frac{2}{r^{n}}\mathrm{Re}\left\{a_{0}\right\}(n=1,2,\cdots)$ ，令 $r\to1$ 即得要证明的结论.

例4.20 将函数 $\cos \frac{z}{z - 1}$ 在圆环 $0 < |z - 1| < +\infty$ 内展开成罗朗级数.

【分析】在圆环内解析的函数展开成罗朗级数的一般方法并不是按照罗朗定理去计算罗朗系数进行，而主要是利用已知的幂级数展式去求所需要的罗朗展式。

解 由 $\cos \frac{z}{z - 1} = \cos \left(1 + \frac{1}{z - 1}\right) =$ 

$$
\cos 1 \cos \frac {1}{z - 1} - \sin 1 \sin \frac {1}{z - 1}
$$

可知

$$
\begin{array}{l} \cos \frac {z}{z - 1} = \cos 1 \left\{1 - \frac {1}{2 ! (z - 1) ^ {2}} + \dots + \right. \\ \left. \frac {(- 1) ^ {n}}{(2 n) ! (z - 1) ^ {2 n}} + \dots \right\} - \sin 1 \left\{\frac {1}{z - 1} - \frac {1}{3 ! (z - 1) ^ {3}} + \right. \\ \left. \dots + \frac {(- 1) ^ {n}}{(2 n + 1) ! (z - 1) ^ {2 n + 1}} + \dots \right\} = \\ \cos 1 - \frac {\sin 1}{z - 1} - \frac {\cos 1}{2 ! (z - 1) ^ {2}} + \\ \frac {\sin 1}{3 ! (z - 1) ^ {3}} + \dots + \frac {(- 1) ^ {n} \cos 1}{(2 n) ! (z - 1) ^ {2 n}} \\ + (- 1) ^ {n + 1} \frac {\sin 1}{(2 n + 1) ! (z - 1) ^ {2 n + 1}} + \dots \end{array}
$$

$$
(0 <   | z - 1 | <   + \infty)
$$

例4.21 将函数 $\frac{\ln(2 - z)}{z^2(z - 1)}$ 在 $0 < |z - 1| < 1$ 内展开成罗朗级数.

解 由 $\frac{1}{z} = \frac{1}{1 + (z - 1)} = \sum_{n=0}^{\infty} (-1)^n (z - 1)^n$ ,

$(|z - 1| < 1)$ 

$$
\frac {1}{z ^ {2}} = - \left(\frac {1}{z}\right) ^ {\prime} = - \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} n (z - 1) ^ {n - 1} =
$$

$$
\sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (n + 1) (z - 1) ^ {n}
$$

$$
\begin{array}{r l} \ln (2 - z) & = \ln [ 1 - (z - 1) ] = - \sum_ {n = 0} ^ {\infty} \frac {1}{n + 1} (z - 1) ^ {n + 1} \\ & \quad (| z - 1 | <   1) \end{array}
$$

可知，当 $0 < |z - 1| < 1$ 时

$$
\begin{array}{r l} \frac {\ln (2 - z)}{z ^ {2} (z - 1)} & = \frac {1}{z - 1} \cdot \frac {1}{z ^ {2}} \cdot \ln (2 - z) = \\ & \frac {1}{z - 1} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (n + 1) (z - 1) ^ {n} \times \\ & \sum_ {n = 0} ^ {\infty} \frac {- 1}{n + 1} (z - 1) ^ {n + 1} = \\ & - \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (n + 1) (z - 1) ^ {n} \times \\ & \sum_ {n = 0} ^ {\infty} \frac {1}{n + 1} (z - 1) ^ {n} = \\ & - \sum_ {n = 0} ^ {\infty} \left[ \sum_ {k = 0} ^ {n} (- 1) ^ {k} (k + 1) \frac {1}{n - k + 1} \right] \times \\ & (z - 1) ^ {n} \end{array}
$$

这里用到了幂级数的乘法公式

$$
\sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} \sum_ {n = 0} ^ {\infty} b _ {n} z ^ {n} = \sum_ {n = 0} ^ {\infty} \left[ \sum_ {k = 0} ^ {n} a _ {k} b _ {n - k} \right] z ^ {n}
$$

故

$$
\frac {\ln (2 - z)}{z ^ {2} (z - 1)} = \sum_ {n = 0} ^ {\infty} \left[ \sum_ {k = 0} ^ {n} (- 1) ^ {k + 1} \frac {k + 1}{n - k + 1} \right] (z - 1) ^ {n},   (0 <   | z - 1 | <   1)
$$

例4.22 将函数 $\frac{z}{\sin z}$ 在圆环 $0 < |z| < \pi$ 内展开成罗朗级数

解 设 $f(z) = \frac{z}{\sin z}$ , 因 $\lim_{z \to 0} \frac{z}{\sin z} = 1$ , 所以补充定义 $f(0) = 1$ 可知 $\lim_{z \to 0} \frac{f(z) - f(0)}{z - 0} = \lim_{z \to 0} \frac{z - \sin z}{z \sin z} = 0, f'(0) = 0$ 存在, $f(z) = \frac{z}{\sin z}$ 在圆 $|z| < \pi$ 内解析. 所求的罗朗展式其实就是泰勒展式. 又因 $f(z)$ 为偶函数, 其泰勒系数中奇数次幂前系数均为零, 故可设

$$
\frac {z}{\sin z} = a _ {0} + a _ {2} z ^ {2} + a _ {4} z ^ {4} + \dots (a _ {0} = f (0) = 1)
$$

于是

$$
\begin{array}{r l} z & = \sin z (a _ {0} + a _ {2} z ^ {2} + a _ {4} z ^ {4} + \dots) = \\ & \left(z - \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} - \dots\right) \times \\ & (a _ {0} + a _ {2} z ^ {2} + a _ {4} z ^ {4} + \dots) = \\ & a _ {0} z + \left(a _ {2} - \frac {a _ {0}}{6}\right) z ^ {3} + \left(\frac {a _ {0}}{1 2 0} - \frac {a _ {2}}{6} + a _ {4}\right) z ^ {5} + \dots \end{array}
$$

比较两端同次幂系数得

$$
a _ {0} = 1, a _ {2} = \frac {a _ {0}}{6} = \frac {1}{6}, a _ {4} = - \frac {a _ {0}}{1 2 0} + \frac {a _ {2}}{6} = \frac {7}{3 6 0}, \dots
$$

从而所求的罗朗级数为

$$
\frac {z}{\sin z} = 1 + \frac {1}{6} z ^ {2} + \frac {7}{3 6 0} z ^ {4} + \dots (0 <   | z | <   \pi)
$$

例4.23 证明在 $0 < |z| < +\infty$ 内下列展开式成立

$$
\cosh \left(z + \frac {1}{z}\right) = c _ {0} + \sum_ {n = 1} ^ {\infty} c _ {n} \left(z ^ {n} + \frac {1}{z ^ {n}}\right)
$$

其中

$$
c _ {n} = \frac {1}{\pi} \int_ {0} ^ {\pi} \cosh (2 \cos \theta) \cos n \theta d \theta \quad (n = 0, 1, 2, \dots)
$$

证 因函数 $\cosh \left(z + \frac{1}{z}\right)$ 在复平面内除去点 $z = 0$ 外解析，所以在 $0 < |z| < +\infty$ 内可展开成罗朗级数

$$
\cosh \left(z + \frac {1}{z}\right) = \sum_ {n = - \infty} ^ {\infty} c _ {n} z ^ {n}
$$

其中

$$
\begin{array}{l} c _ {n} = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = r} \frac {\cosh \left(z + \frac {1}{z}\right)}{z ^ {n + 1}} \mathrm{d} z \\ (n = 0, \pm 1, \pm 2, \dots , 0 <   r <   + \infty) \end{array}
$$

与要证明式子中 $c_{n}$ 的表示式相比较，我们取 $r = 1$ ，并利用复积分计算公式可得

$$
\begin{array}{r l} c _ {n} & = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \frac {\cosh \left(z + \frac {1}{z}\right)}{z ^ {n + 1}} \mathrm{d} z = \\ & \frac {1}{2 \pi} \int_ {- x} ^ {x} \frac {\cosh \left(\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}\right)}{\mathrm{e} ^ {\mathrm{i} n \theta}} \mathrm{d} \theta = \\ & \frac {1}{2 \pi} \int_ {- x} ^ {x} \cosh (2 \cos \theta) \cos n \theta \mathrm{d} \theta - \\ & \frac {\mathrm{i}}{2 \pi} \int_ {- x} ^ {x} \cosh (2 \cos \theta) \sin n \theta \mathrm{d} \theta . \end{array}
$$

因 $\cosh (2\cos \theta)\cos n\theta$ 是偶函数， $\cosh (2\cos \theta)\sin n\theta$ 是奇函数，所以由奇偶函数的积分性质

$$
c _ {n} = \frac {1}{\pi} \int_ {0} ^ {\pi} \cosh (2 \cos \theta) \cos n \theta d \theta \quad (n = 0, \pm 1, \pm 2, \dots)
$$

并且 $c_{-n}=c_{n}(n=0,1,2,\cdots)$ 

于是

$$
\sum_ {n = - \infty} ^ {\infty} c _ {n} z ^ {n} = \sum_ {n = 1} ^ {\infty} c _ {n} z ^ {- n} + c _ {0} + \sum_ {n = 1} ^ {\infty} c _ {n} z ^ {n} =
$$

$$
\sum_ {n = 1} ^ {\infty} c _ {n} \frac {1}{z ^ {n}} + c _ {0} + \sum_ {n = 1} ^ {\infty} c _ {n} z ^ {n} = c _ {0} + \sum_ {n = 1} ^ {\infty} c _ {n} \left(z ^ {n} + \frac {1}{z ^ {n}}\right)
$$

故在 $0 < |z| < +\infty$ 内

$$
\cosh \left(z + \frac {1}{z}\right) = c _ {0} + \sum_ {n = 1} ^ {\infty} c _ {n} \left(z ^ {n} + \frac {1}{z ^ {n}}\right)
$$

其中

$$
c _ {n} = \frac {1}{\pi} \int_ {0} ^ {\pi} \cosh (2 \cos \theta) \cos n \theta d \theta \quad (n = 0, 1, 2, \dots)
$$

例 4.24 若 $f(z)$ 在 $0 < \rho \leqslant |z| \leqslant 1$ 上解析, $\operatorname{Re}\{f(z)\} \geqslant 0$ , 而且在圆环内的罗朗展式是

$$
f (z) = \sum_ {n = 1} ^ {\infty} \frac {a _ {- n}}{z ^ {n}} + 1 + \sum_ {n = 1} ^ {\infty} a _ {n} z ^ {n}
$$

试证明：

$$
(i) 2 - a _ {n} - a _ {- \pi} = \frac {2}{\pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \sin^ {2} \left(\frac {n \theta}{2}\right) \mathrm{d} \theta ;
$$

$$
(\mathrm{ii}) 2 \rho^ {n} + a _ {- n} + a _ {n} \rho^ {2 n} = \frac {2 \rho^ {n}}{\pi} \int_ {0} ^ {2 \pi} f (\rho e ^ {i \theta}) \cos^ {2} \left(\frac {n \theta}{2}\right) d \theta ;
$$

$$
\text {(iii)} | \operatorname{Re} \{a _ {n} \} | \leqslant \frac {2}{1 - \rho^ {n}}, | \operatorname{Re} \{a _ {- n} \} | \leqslant \frac {2 \rho^ {n}}{1 - \rho^ {n}};
$$

其中 $n=1,2,3,\cdots$ 

【分析】 根据罗朗系数的计算公式

$$
a _ {n} = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = r} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z (n = 0, \pm 1, \pm 2, \dots , \rho <   r <   1)
$$

注意到 $f(z)$ 在闭圆环 $\rho \leqslant |z| \leqslant 1$ 上解析以及其展式中常数项为1，由积分基本定理可知

$$
a _ {n} = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = \rho} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z
$$

$$
(n = 0, \pm 1, \pm 2, \dots)
$$

并且

$$
a _ {0} = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = \rho} \frac {f (z)}{z} \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \frac {f (z)}{z} \mathrm{d} z = 1
$$

然后再逐个验证结论.

证 (i) 由 $a_{n} = \frac{1}{2\pi\mathrm{i}}\int_{|z|=1}\frac{f(z)}{z^{n+1}}\mathrm{d}z$ 及复积分计算公式，

$$
a _ {n} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{e} ^ {- \mathrm{i} n \theta} \mathrm{d} \theta \quad (n = \pm 1, \pm 2, \dots)
$$

并且

$$
a _ {0} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (e ^ {i \theta}) d \theta = 1
$$

于是

$$
\begin{array}{r l} 2 - a _ {n} - a _ {- n} & = 2 - \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{e} ^ {- \mathrm{i} n \theta} \mathrm{d} \theta - \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{e} ^ {\mathrm{i} n \theta} \mathrm{d} \theta = \\ & 2 \left\{1 - \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \cos n \theta \mathrm{d} \theta \right\} = \\ & 2 \left\{\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) (1 - \cos n \theta) \mathrm{d} \theta \right\} = \\ & \frac {2}{\pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \sin^ {2} \left(\frac {n \theta}{2}\right) \mathrm{d} \theta \end{array}
$$

(ii) 由 $a_{n} = \frac{1}{2\pi\mathrm{i}}\int_{|z| = \rho}\frac{f(z)}{z^{n + 1}}\mathrm{d}z$ 及复积分计算公式，

$$
a _ {n} = \frac {1}{2 \pi \rho^ {n}} \int_ {0} ^ {2 \pi} f (\rho e ^ {i \theta}) e ^ {- i n \theta} d \theta (n = \pm 1, \pm 2, \pm 3, \dots)
$$

并且

$$
a _ {0} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\rho e ^ {i \theta}) d \theta = 1
$$

于是

$$
2 \rho^ {n} + a _ {- n} + \rho^ {2 n} a _ {n} =
$$

$$
2 \rho^ {n} + \frac {\rho^ {n}}{2 \pi} \int_ {0} ^ {2 \pi} f (\rho e ^ {i \theta}) e ^ {i n \theta} d \theta + \rho^ {2 n} \frac {1}{2 \pi \rho^ {n}} \int_ {0} ^ {2 \pi} f (\rho e ^ {i \theta}) e ^ {- i n \theta} d \theta =
$$

$$
2 \rho^ {n} \left\{1 + \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\rho e ^ {i \theta}) \cos n \theta d \theta \right\} =
$$

$$
2 \rho^ {n} \left\{\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (\rho e ^ {i \theta}) (1 + \cos n \theta) d \theta \right\} =
$$

$$
\frac {2 \rho^ {n}}{\pi} \int_ {0} ^ {2 \pi} f (\rho e ^ {i \theta}) \cos^ {2} \left(\frac {n \theta}{2}\right) d \theta
$$

(iii) 在结论(i)与(ii)两边分别取实部得

$$
2 - \operatorname{Re} \left\{a _ {n} \right\} - \operatorname{Re} \left\{a _ {- n} \right\} = \frac {2}{\pi} \int_ {0} ^ {2 \pi} \operatorname{Re} \left\{f (\mathrm{e} ^ {\mathrm{i} \theta}) \right\} \sin^ {2} \left(\frac {n \theta}{2}\right) \mathrm{d} \theta
$$

$$
2 \rho^ {n} + \operatorname{Re} \left\{a _ {- n} \right\} + \rho^ {2 n} \operatorname{Re} \left\{a _ {n} \right\} = \frac {2 \rho^ {n}}{\pi} \int_ {0} ^ {2 x} \operatorname{Re} \left\{f (\rho e ^ {i \theta}) \right\} \cos^ {2} \left(\frac {n \theta}{2}\right) d \theta
$$

在 $a_0 = 1 = \frac{1}{2\pi}\int_{0}^{2\pi}f(\mathrm{e}^{\mathrm{i}\theta})\mathrm{d}\theta = \frac{1}{2\pi}\int_{0}^{2\pi}f(\rho \mathrm{e}^{\mathrm{i}\theta})\mathrm{d}\theta$ 两边取实部得

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \mathrm{Re} \left\{f (\mathrm{e} ^ {\mathrm{i} \theta}) \right\} \mathrm{d} \theta = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \mathrm{Re} \left\{f (\rho \mathrm{e} ^ {\mathrm{i} \theta}) \right\} \mathrm{d} \theta = 1
$$

利用 $\operatorname{Re}\{f(z)\} \geqslant 0, \sin^2\left(\frac{n\theta}{2}\right) \leqslant 1, \cos^2\left(\frac{n\theta}{2}\right) \leqslant 1$ 可知

$$
0 \leqslant 2 - \operatorname{Re} \left\{a _ {n} \right\} - \operatorname{Re} \left\{a _ {- n} \right\} \leqslant \frac {2}{\pi} \int_ {0} ^ {2 \pi} \operatorname{Re} \left\{f (\mathrm{e} ^ {\mathrm{i} \theta}) \right\} \mathrm{d} \theta = 4\tag{1}
$$

$$
0 \leqslant 2 \rho^ {n} + \operatorname{Re} \left\{a _ {- n} \right\} + \rho^ {2 n} \operatorname{Re} \left\{a _ {n} \right\} \leqslant \frac {2 \rho^ {n}}{\pi} \int_ {0} ^ {2 \pi} \operatorname{Re} \left\{f (\rho c ^ {i \theta}) \right\} d \theta = 4 \rho^ {n}\tag{2}
$$

式(1) + 式(2) 可得

$$
0 \leqslant 2 (1 + \rho^ {n}) + \operatorname{Re} \{a _ {n} \} (\rho^ {2 n} - 1) \leqslant 4 (1 + \rho^ {n})
$$

或

$$
\frac {- 2}{1 - \rho^ {n}} \leqslant \operatorname{Re} \left\{a _ {n} \right\} \leqslant \frac {2}{1 - \rho^ {n}} \Leftrightarrow | \operatorname{Re} \left\{a _ {n} \right\} | \leqslant \frac {2}{1 - \rho^ {n}}
$$

用 $\rho^{2n}$ 乘以(1)式再与(2)式相加得

$$
0 \leqslant 2 \rho^ {n} (\rho^ {n} + 1) + \operatorname{Re} \left\{a _ {- n} \right\} (1 - \rho^ {2 n}) \leqslant 4 \rho^ {n} (\rho^ {n} + 1)
$$

或

$$
\frac {- 2 \rho^ {n}}{1 - \rho^ {n}} \leqslant \operatorname{Re} \left\{a _ {- n} \right\} \leqslant \frac {2 \rho^ {n}}{1 - \rho^ {n}} \Leftrightarrow | \operatorname{Re} \left\{a _ {- n} \right\} | \leqslant \frac {2 \rho^ {n}}{1 - \rho^ {n}}
$$

故

$$
\left| \operatorname{Re} \left\{a _ {n} \right\} \right| \leqslant \frac {2}{1 - \rho^ {r}}, \left| \operatorname{Re} \left\{a _ {- n} \right\} \right| \leqslant \frac {2 \rho^ {r}}{1 - \rho^ {r}} (n = 1, 2, 3, \dots)
$$

例4.25 设 $t$ 为实数，试证明当 $0 < |z| < +\infty$ 时

$$
\mathrm{e} ^ {\frac {1}{2} t \left(z - \frac {1}{z}\right)} = \sum_ {n = - \infty} ^ {\infty} J _ {n} (t) z ^ {n}
$$

其中 $J_{n}(t)$ 由下式确定

$$
\begin{array}{r l} J _ {n} (t) = (- 1) ^ {n} J _ {- n} (t) & = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) \mathrm{d} \theta \\ & \quad (n = 0, 1, 2, \dots) \end{array}
$$

【分析】由罗朗定理，只须利用罗朗系数公式验证结论.

证 对于实数 $t$ ，因函数 $\mathrm{e}^{\frac{1}{2} t\left(z - \frac{1}{z}\right)}$ 在 $z$ 平面内除去点 $z = 0$ 外解析，所以（由罗朗定理）在 $0 < |z| < +\infty$ 内可展开成罗朗级数

$$
\mathrm{e} ^ {\frac {1}{2} t \left(x - \frac {1}{z}\right)} = \sum_ {n = - \infty} ^ {\infty} c _ {n} z ^ {n}
$$

其中

$$
\begin{array}{r l} c _ {n} & = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = r} \frac {\mathrm{e} ^ {\frac {1}{2} t \left(z - \frac {1}{z}\right)}}{z ^ {n + 1}} \mathrm{d} z \\ & (n = 0, \pm 1, \pm 2, \dots , 0 <   r <   + \infty) \end{array}
$$

不难看出 $c_{n}$ 是与 $t$ 有关的，记 $c_{n} = J_{n}(t)$ ，下面只须证明

$$
c _ {n} = (- 1) ^ {n} c _ {- n} = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) d \theta \quad (n = 0, 1, 2, \dots)
$$

取 $r = 1$ 并由复积分计算公式可得

$$
\begin{array}{r l} J _ {n} (t) & = c _ {n} = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \mathrm{e} ^ {\frac {1}{2} t (e ^ {\mathrm{i} \theta} - e ^ {- \mathrm{i} \theta})} \mathrm{e} ^ {- \mathrm{i} n \theta} \mathrm{d} \theta = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \mathrm{e} ^ {\mathrm{i} t \sin \theta - \mathrm{i} n \theta} \mathrm{d} \theta = \\ & \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \cos (t \sin \theta - n \theta) \mathrm{d} \theta + \\ & \frac {\mathrm{i}}{2 \pi} \int_ {- \pi} ^ {\pi} \sin (t \sin \theta - n \theta) \mathrm{d} \theta \end{array}
$$

由于 $\cos (t\sin \theta - n\theta)$ 与 $\sin (t\sin \theta - n\theta)$ 分别是 $\theta$ 的偶函数与奇函数，所以

$$
J _ {n} (t) = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) d \theta , \quad n = 0, \pm 1, \pm 2, \dots
$$

但若令 $\theta = \pi -\varphi$ ，则

$$
\begin{array}{r l} J _ {- \pi} (t) & = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta + n \theta) \mathrm{d} \theta = \\ & \quad - \frac {1}{\pi} \int_ {\pi} ^ {0} \cos [ t \sin (\pi - \varphi) + n (\pi - \varphi) ] \mathrm{d} \varphi = \\ & \quad \frac {1}{\pi} \int_ {0} ^ {\pi} \cos [ (t \sin \varphi - n \varphi) + n \pi ] \mathrm{d} \varphi = \\ & \quad \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \varphi - n \varphi) (- 1) ^ {n} \mathrm{d} \varphi = (- 1) ^ {n} J _ {n} (t) \end{array}
$$

故

$$
J _ {n} (t) = (- 1) ^ {n} J _ {- n} (t) = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) d \theta ,
$$

$$
(n = 0, 1, 2, \dots)
$$

要证明的结论成立.

注1 在用复积分计算公式求函数沿正向圆周上的积分时, 通常取积分限为 0 到 $2\pi$ , 但有时为了利用奇偶函数的积分性质, 也可取积分限为 $-\pi$ 到 $\pi$ .

注2 此题中 $J_{n}(t)$ 通常称为 $n$ 阶的第一类贝塞尔(Bessel)函数，函数 $\mathrm{e}^{\frac{t}{2}\left(-\frac{1}{z}\right)}$ 称为 $J_{n}(t)$ 的母函数（或生成函数）.

## 二、习题四

1. 判别下列级数的绝对收敛性与收敛性：

(1) $\sum_{n=2}^{\infty} \frac{i^n}{\ln n}$ ; (2) $\sum_{n=1}^{\infty} \frac{(3-5i)^n}{n!}$ ; (3) $\sum_{n=0}^{\infty} \frac{\sin(in)}{2^n}$ . 

2. 幂级数 $\sum_{n=0}^{\infty} c_n (z - i)^n$ 能否在 $z = -2i$ 处收敛而在 $z = 2 + 3i$ 处发散？

3. 求下列幂级数的收敛半径：

(1) $\sum_{n=0}^{\infty} \frac{z^n}{3^n + (-1)^n i}$ ; (2) $\sum_{n=1}^{\infty} \frac{(-i)^n}{\sqrt[n]{n!}} z^n$ ; (3) $\sum_{n=0}^{\infty} 2^n z^{n!}$ ; (4) $\sum_{n=0}^{\infty} \cos(in) z^n$ . 

4. 试确定罗朗级数 $\sum_{n=1}^{\infty}(-1)^{n}\frac{1}{(z-2)^{n}}+\sum_{n=1}^{\infty}(-1)^{n}\left(1-\frac{z}{2}\right)^{n}$ 

的收敛域.

5. 将下列函数展开成 z 的幂级数，并指出展开式成立的范围：
(1) $3\cos^{2}z - \sin^{2}z;$ (2) $\frac{e^{z}}{1-z};$ (3) $\frac{1}{(1-z)^{3}};$ (4) $e^{z^{2}}\cos z^{2}.$ 

6. 设级数 $\sum_{n=0}^{\infty} 2^{n} c_{n}$ 收敛, 而 $\sum_{n=0}^{\infty} 2^{n} |c_{n}|$ 发散, 证明幂级数 $\sum_{n=0}^{\infty} c_{n} z^{n}$ 的收敛半径为 2.

7. 写出函数 $f(z) = \tan z$ 在点 $z_0 = \frac{\pi}{4}$ 处的泰勒级数至含 $\left(z - \frac{\pi}{4}\right)^s$ 项为止，并指明其收敛范围。

8. 把函数 $\tan z$ 展开成 $z$ 的幂级数至含有 $z^7$ 项为止，并指明其收敛范围。

9. 把级数 $\sum_{n=1}^{\infty} (-1)^{n-1} \frac{z^{2n-1}}{4^{2n-2}(2n-1)!}$ 的和函数展开成 $(z - 1)$ 的幂级数。

10. 求下列级数的和函数：

$$
f (z) = 1 + \frac {\cos z}{1 !} + \frac {\cos 2 z}{2 !} + \dots + \frac {\cos n z}{n !} + \dots ;
$$

$$
g (z) = \frac {\sin z}{1 !} + \frac {\sin 2 z}{2 !} + \dots + \frac {\sin n z}{n !} + \dots .
$$

11. 求下列幂级数的和函数 $f(z)$ :

(1) $\sum_{n=0}^{\infty} \frac{nz^{2n-1}}{(2n-1)!}$ ; (2) $\sum_{n=0}^{\infty} \frac{z^{4n}}{(4n)!}$ ; (3) $\sum_{n=0}^{\infty} \frac{n^2 + 1}{2^n n!} z^n$ . 

## 12. 对任一复数 $z$ ，证明

$$
\left| \mathrm{e} ^ {z} - 1 \right| \leqslant \mathrm{e} ^ {| z |} - 1 \leqslant | z | \mathrm{e} ^ {| z |}
$$

13. 设 $f(z)$ 在复平面内处处解析，且存在一个正整数 $n$ 及两个正数 $R$ 与 $M$ ，使当 $|z| \geqslant R$ 时， $|f(z)| \leqslant M |z|^n$ ，试证明 $f(z)$ 是一个至多 $n$ 次的多项式或一常数。

14. 设 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在 $|z| < 1$ 内解析，而且 $\operatorname{Im}\{f(z)\} > 0$ ，证明 $|a_n| \leqslant 2\operatorname{Im}\{a_0\} (n = 1, 2, \cdots)$ .

15. 设 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在 $|z| < R$ 内解析， $f(r e^{i\theta}) = u(r, \theta) + iv(r, \theta) (0 < r < R)$ . 若 $f(0)$ 为实数，试证明当 $|\xi| < r$ 时

$$
f (\xi) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (r, \theta) \frac {r + \xi \mathrm{e} ^ {- \mathrm{i} \theta}}{r - \xi \mathrm{e} ^ {- \mathrm{i} \theta}} \mathrm{d} \theta \quad (\text {   Schwarz   公式  )   }
$$

16. 若 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在复平面内处处解析，而且对一切 $r < R$ (R 是任意给定的有限正数)， $\operatorname{Re}\{f(r e^{i\theta})\} \leqslant M$ ，试证明

$$
\left| a _ {n} \right| \leqslant \frac {2 (M - \alpha_ {0})}{R ^ {n}} \quad (n = 1, 2, \dots)
$$

其中 $\alpha_{0}=\mathrm{Re}(a_{0})=\frac{1}{2\pi}\int_{0}^{2\pi}\mathrm{Re}\left\{f(re^{i\theta})\right\}\mathrm{d}\theta.$ 

17. 设 $f(z)$ 在复平面内处处解析, 若存在两个正数 $\mu$ 与 $r_0$ 使得当 $r > r_0$ 时

$$
\operatorname{Re} \left\{f (r e ^ {i \theta}) \right\} \leqslant r ^ {\mu}
$$

试证明 $f(z)$ 是不高于 $[\mu]$ 次的多项式（此处 $[\mu]$ 表示 $\mu$ 的整数部分）.

18. 若 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在 $|z| \leqslant r$ 上解析，试证级数

$$
\varphi (z) = \sum_ {n = 0} ^ {\infty} \frac {a _ {n}}{n !} z ^ {n}
$$

在 $|z| < +\infty$ 内处处收敛，而且

$$
\left| \varphi (z) \right| <   M \mathrm{e} ^ {\frac {| z |}{r}}, \quad \left| \varphi^ {(k)} (z) \right| <   \frac {M}{r ^ {k}} \mathrm{e} ^ {\frac {| z |}{r}}
$$

其中 M 为正的常数, k 为自然数.

19. 若 $k$ 为实数, $k^2 < 1$ , 试在 $k < |z| < +\infty$ 内将函数 $\frac{1}{z - k}$ 展开成罗朗级数, 并证明

$$
\sum_ {n = 0} ^ {\infty} k ^ {n} \sin (n + 1) \theta = \frac {\sin \theta}{1 + k ^ {2} - 2 k \cos \theta}
$$

$$
\sum_ {n = 0} ^ {\infty} k ^ {n} \cos (n + 1) \theta = \frac {\cos \theta - k}{1 + k ^ {2} - 2 k \cos \theta}
$$

20. 把下列各函数在指定的圆环内展开成罗朗级数：

(1) $\frac{z^2 - 2z + 5}{(z - 2)(z^2 + 1)}, 1 < |z| < 2;$ 

(2) $\frac{\mathrm{e}^z}{z(z^2 + 1)}, 0 < |z| < 1$ ，只要含 $\frac{1}{z}$ 至 $z^2$ 各项；

(3) $\mathrm{e}^{\frac{1}{1 - z}}, 1 < |z| < +\infty$ ，只要含常数到 $\frac{1}{z^5}$ 各项；

(4) $\sin \frac{z}{z - 1}, 0 < |z - 1| < +\infty$ ; 

(5) $\cos \frac{x^2 - 4z}{(z - 2)^2}, 0 < |z - 2| < +\infty.$ 

21. 试证对数函数 $f(z) = \ln \frac{1}{z - 1}$ (主值支) 在 $z = \infty$ 的去心邻域内不能展开成罗朗级数。

22. 试证

$$
\sin \left[ t \left(z + \frac {1}{z}\right) \right] = c _ {0} + \sum_ {n = 1} ^ {\infty} c _ {n} (z ^ {n} + z ^ {- n}), 0 <   | z | <   + \infty
$$

其中 t 为与 z 无关的实参数，

$$
c _ {n} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \sin (2 t \cos \theta) \cos n \theta d \theta , (n = 0, 1, 2, \dots)
$$

23. 设 $-1 \leqslant t \leqslant 1$ , 函数 $f(z) = \frac{4 - z^2}{4 - 4tz + z^2}$ 展开为 $z$ 的幂级数时， $z$ 的 $n$ 次幂的系数叫做切比雪夫(Chebyshev)多项式记为 $T_{n}(t)$ ，试证

(i) $T_{n}(t)=\frac{1}{2^{n-1}}\cos(n\arccos t), n=1,2,3,\cdots$ 

(ii) 当 $n \geqslant 2$ 时, $4T_{n+1}(t) - 4tT_n(t) + T_{n-1}(t) = 0$ .

24. 若将函数 $\frac{z}{\mathrm{e}^x - 1}$ 展开为如下的级数

$$
\frac {z}{\mathrm{e} ^ {z} - 1} = \sum_ {n = 0} ^ {\infty} \frac {B _ {n}}{n !} z ^ {n}
$$

其中 $B_{n}$ 称为贝努利(Bernoulli）数，试证明数 $B_{n}$ 满足

$$
B _ {0} = 1, \binom {n + 1} {0} B _ {0} + \binom {n + 1} {1} B _ {t} + \dots +
$$

$$
\binom {n + 1} {n} B _ {n} = 0
$$

(ii) $B_{1} \neq 0, B_{2n+1} = 0 (n = 1, 2, 3, \cdots)$ . 

25. 贝努利多项式 $\varphi_{n}(t)$ 按下述展开式定义

$$
z \frac {\mathrm{e} ^ {t z} - 1}{\mathrm{e} ^ {z} - 1} = \sum_ {n = 1} ^ {\infty} \frac {\varphi_ {n} (t)}{n !} z ^ {n}
$$

试证明

(i) $\varphi_{n}(t + 1) - \varphi_{n}(t) = nt^{n - 1}$ ; 

(ii) $\frac{\varphi_{n+1}(m)}{n+1} = 1 + 2^n + 3^n + \cdots + (m-1)^n$ , 其中 $m$ 为自

然数；

(iii) $\varphi_{n}(t) = \sum_{k=0}^{n-1}\binom{n}{k}B_{k}t^{n-k}$ , 其中 $B_{k}$ 为贝努利数.

## 第五章 留数

## 一、典型题分析

例5.1 证明不恒为零的解析函数的零点是孤立的。即若不恒为零的函数 $f(z)$ 在 $|z - a| < R$ 内解析， $f(a) = 0$ ，则必有 $a$ 的一个邻域，使得 $f(z)$ 在其中无异于 $a$ 的零点（解析函数零点的孤立性）。

【分析】由于解析函数 $f(z)$ 不恒为零且 $f(a) = 0$ ，所以利用 $f(z)$ 在 $a$ 点的泰勒展开式可知总存在自然数 $m \geqslant 1$ 使 $f(a) = f'(a) = \cdots = f^{(m-1)}(a) = 0, f^{(m)}(a) \neq 0$ （否则对所有 $m, f^{(m)}(a) = 0$ ，由泰勒定理 $f(z) = \sum_{m=0}^{\infty} \frac{f^{(m)}(a)}{m!} (z - a)^m \equiv 0$ 矛盾）。于是可设 $a$ 为 $f(z)$ 的 $m$ 级零点，然后由零点的特征来讨论。

证（不妨设） $a$ 为 $f(z)$ 的 $m$ 级零点 $\Leftrightarrow f(z) = (z - a)^m\varphi (z)$ 其中 $\varphi (z)$ 在 $|z - a| < R$ 内解析， $\varphi (a) \neq 0$ 。于是由表示式 $f(z) = (z - a)^m\varphi (z)$ ，对函数 $\varphi (z)$ 应用例1.14的结论即可。

例5.2 指出下列函数在零点 $z = 0$ 的级：

(1) $z^2 (\mathrm{e}^{x^2} - 1)$ ; (2) $6\sin z^3 + z^3 (z^6 - 6)$ . 

解 (1) 用求导数验证: 记 $f(z) = z^2(\mathrm{e}^{z^2} - 1)$ , $f(0) = 0$ , 不难计算

$$
f ^ {\prime} (z) = - 2 z + 2 \left(z ^ {3} + z\right) \mathrm{e} ^ {z ^ {2}}, \quad f ^ {\prime} (0) = 0
$$

$$
f ^ {\prime \prime} (z) = (4 z ^ {4} + 1 0 z ^ {2} + 2) \mathrm{e} ^ {z ^ {2}} - 2, \quad f ^ {\prime \prime} (0) = 0
$$

$$
f ^ {\prime \prime} (z) = (8 z ^ {5} + 3 6 z ^ {3} + 2 4 z) \mathrm{e} ^ {z ^ {2}}, f ^ {\prime \prime \prime} (0) = 0
$$

$$
f ^ {(4)} (z) = (1 6 z ^ {5} + 1 1 2 z ^ {4} + 1 5 6 z ^ {2} + 2 4) \mathrm{e} ^ {z ^ {2}}, f ^ {(4)} (0) = 2 4
$$

即 $f(0) = f'(0) = f''(0) = f'''(0) = 0, f^{(4)}(0) \neq 0$ ，故 $z = 0$ 为函数 $z^2(\mathrm{e}^{z^2} - 1)$ 的4级零点。

用泰勒展式:由展开式

$$
\mathrm{e} ^ {z ^ {2}} = 1 + z ^ {2} + \frac {1}{2 !} z ^ {4} + \dots + \frac {1}{n !} z ^ {2 n} + \dots \quad (| z | <   + \infty)
$$

可知

$$
z ^ {2} \left(\mathrm{e} ^ {z ^ {2}} - 1\right) = z ^ {2} \left(z ^ {2} + \frac {1}{2 !} z ^ {4} + \dots\right) = z ^ {4} \varphi (z)
$$

其中 $\varphi(z)=1+\frac{1}{2!}z^{2}+\cdots+\frac{1}{n!}z^{2n-2}+\cdots$ 在 $|z|<+\infty$ 内解析， $\varphi(0)=1$ . 故 z=0 为函数 $z^{2}(e^{z^{2}}-1)$ 的 4 级零点.

(2) 由展开式

$$
\begin{array}{r l} \sin z ^ {3} & = z ^ {3} - \frac {1}{3 !} z ^ {9} + \frac {1}{5 !} z ^ {1 5} - \dots + \\ & (- 1) ^ {n} \frac {z ^ {6 n + 3}}{(2 n + 1) !} + \dots (| z | <   + \infty) \end{array}
$$

可知

$$
\begin{array}{l} 6 \sin z ^ {3} + z ^ {3} (z ^ {6} - 6) = \\ 6 \left(z ^ {3} - \frac {1}{3 !} z ^ {9} + \frac {1}{5 !} z ^ {1 5} - \dots + (- 1) ^ {n} \frac {z ^ {6 n + 3}}{(2 n + 1) !} + \dots\right) + \\ z ^ {9} - 6 z ^ {3} = z ^ {1 5} \varphi (z) \end{array}
$$

其中 $\varphi(z)=6\left(\frac{1}{5!}-\frac{1}{7!}z^{6}+\cdots+(-1)^{n}\frac{z^{6n-12}}{(2n+1)!}+\cdots\right)$ 在 $|z|<+\infty$ 内解析， $\varphi(0)=\frac{6}{5!}\neq0$ ，故 z=0 是函数 $6\sin z^{3}+z^{3}(z^{6}-6)$ 的 15 级零点。

例5.3 函数

$$
f (z) = \frac {\left(\mathrm{e} ^ {z} - 1\right) ^ {3} (z - 3) ^ {4}}{(\sin \pi z) ^ {4}}
$$

在扩充复平面内有些什么类型的奇点？如果是极点，指出它的级。

【分析】考察函数的奇点类型，一般先求出函数的奇点（不

解析点), 然后根据每一类孤立奇点的特征来判定类型.

解 易知函数 $f(z)$ 除使分母为零的点 $z = 0, \pm 1, \pm 2, \cdots$ 外，在 $|z| < +\infty$ 内解析。由于 $(\sin \pi z)' = \pi \cos \pi z$ 在 $0, \pm 1, \pm 2, \cdots$ 处均不为零，因此这些点都是 $\sin \pi z$ 的一级零点。从而是 $(\sin \pi z)^4$ 的四级零点，所以这些点中除去 $0,3$ 外（因 $0,3$ 也是分子的零点）都是 $f(z)$ 的四级极点。

因 $z = 0$ 是 $\mathbf{e}^z - 1$ 的一级零点，从而是 $(\mathbf{e}^z - 1)^3$ 的三级零点。所以 $z = 0$ 是 $f(z)$ 的一级极点。

至于 $z = 3$ ，因为

$$
\begin{array}{r l} {\underset {z \to 3} {\lim} f (z) = \underset {z \to 3} {\lim} (\mathrm{e} ^ {z} - 1) ^ {3} \Big (\frac {z - 3}{\sin \pi z} \Big) ^ {4} =} \\ & {(\mathrm{e} ^ {3} - 1) ^ {3} \underset {\xi \to 0} {\lim} \Big (\frac {\pi \xi}{\sin \pi \xi} \Big) ^ {4} \frac {1}{\pi^ {4}} (\text {令} \xi = z - 3) =} \\ & {\frac {(\mathrm{e} ^ {3} - 1) ^ {3}}{\pi^ {4}}} \end{array}
$$

所以 $z = 3$ 是 $f(z)$ 的可去奇点.

关于 $z = \infty$ ，因为 $f(z)$ 的四级极点 $\pm k (k = 4, 5, \cdots)$ 以 $\infty$ 为极限（当 $k \to \infty$ 时），所以 $\infty$ 不是 $f(z)$ 的孤立奇点。也可通过考察 $f\left(\frac{1}{t}\right)$ 在 $t = 0$ 点的性态得到 $f(z)$ 在 $\infty$ 的性态。

综上所述，函数 $f(z)$ 有如下类型的奇点：

0(1级极点),3(可去奇点),±1,±2,-3,±4,±5,…(均为4级极点),∞(非孤立奇点).

例5.4 设函数 $f(z)$ 与 $g(z)$ 分别以 $z = a$ 为 $m$ 级与 $n$ 级极点，那么下列三个函数：

(1) $f(z) + g(z)$ ; (2) $f(z)g(z)$ ; (3) $\frac{f(z)}{g(z)}$ 

在 $z = a$ 处各有什么性质？

【分析】由极点的特征, z = a 分别是 $f(z)$ 与 $g(z)$ 的 m 级与 n 级极点 $\Leftrightarrow$ 在 a 的去心邻域内

$$
f (z) = \frac {\varphi (z)}{(z - a) ^ {m}}, \quad g (z) = \frac {\psi (z)}{(z - a) ^ {n}}
$$

其中 $\varphi(z)$ 与 $\psi(z)$ 在 $a$ 的邻域内解析， $\varphi(a) \neq 0, \psi(a) \neq 0$ ，利用此表示式考察所给的三个函数。

解 (1) 不难看出

$$
f (z) + g (z) = \left\{ \begin{array}{l l} \frac {\varphi (z) + (z - a) ^ {m - n} \psi (z)}{(z - a) ^ {m}}, & (m > n) \\ \frac {(z - a) ^ {n - m} \varphi (z) + \psi (z)}{(z - a) ^ {n}}, & (m <   n) \\ \frac {\varphi (z) + \psi (z)}{(z - a) ^ {m}}, & (m = n) \end{array} \right.
$$

其中当 $m > n$ 时，分子以 $z = a$ 代入得 $\varphi(a) \neq 0$ ；当 $m < n$ 时分子以 $z = a$ 代入得 $\psi(a) \neq 0$ ；当 $m = n$ 时分子以 $z = a$ 代入得 $\varphi(a) + \psi(a)$ 。又显然各个分子在 $a$ 的邻域内解析，所以有结论：

当 $m \neq n$ 时，点 $a$ 是 $f(z) + g(z)$ 的 $\max \{m, n\}$ 级极点；

当 $m = n$ 时，若 $\varphi(a) + \psi(a) \neq 0$ ，点 $a$ 是 $f(z) + g(z)$ 的 $n$ 级极点；若 $\varphi(a) + \psi(a) = 0$ ，点 $a$ 是 $f(z) + g(z)$ 的低于 $n$ 级的极点或可去奇点（参见例5.5证明中的后半部分）.

(2) 

$$
f (z) g (z) = \frac {\varphi (z) \psi (z)}{(z - a) ^ {m + n}}
$$

因 $\varphi(z)\psi(z)$ 在 $a$ 的邻域内解析且 $\varphi(a)\psi(a) \neq 0$ , 所以 $z = a$ 是 $f(z)g(z)$ 的 $m + n$ 级极点.

(3) 

$\frac{f(z)}{g(z)} = \left\{ \begin{array}{ll} \frac{1}{(z - a)^{m - n}}\frac{\varphi(z)}{\psi(z)}, & (m > n), a \text{是} m - n \text{级极点} \\ (z - a)^{n - m}\frac{\varphi(z)}{\psi(z)}, & (m < n), a \text{是} n - m \text{级零点} \\ \frac{\varphi(z)}{\psi(z)}, & (m = n), a \text{是可去奇点(解析点)} \end{array} \right.$ 

这里利用了例1.14的结论得到 $\frac{\varphi(z)}{\psi(z)}$ 在 $a$ 的邻域内解析且

$$
\frac {\varphi (z)}{\psi (z)} \neq 0.
$$

例 5.5 若 a 为 $f(z)$ 的孤点奇点， $(z - a)^{k}f(z)$ (k 为正整数) 在点 a 的去心邻域内有界，试证：a 是 $f(z)$ 的不高于 k 级的极点或可去奇点。

【分析】令 $g(z) = (z - a)^k f(z)$ ，则 $g(z)$ 在点 $a$ 的去心邻域 $0 < |z - a| < R$ 内解析且有界 $|g(z)| \leqslant M$ （常数）。我们知道罗朗级数是研究函数孤立奇点的主要工具，对于此题可利用罗朗定理讨论。

证 由题意, 函数 $(z - a)^k f(z) \stackrel{\mathrm{def}}{=} g(z)$ 在 $0 < |z - a| < R$ 内解析 $\Leftrightarrow$ 在 $0 < |z - a| < R$ 内 $g(z) = \sum_{n=-\infty}^{\infty} c_n (z - a)^n$ , 其中

$$
c _ {n} = \frac {1}{2 \pi \mathrm{i}} \int_ {| z - a | = r} \frac {g (z)}{(z - a) ^ {n + 1}} \mathrm{d} z
$$

$$
(n = 0, \pm 1, \pm 2, \dots , 0 <   r <   R)
$$

再由 $|g(z)| \leqslant M$ (有界) 又知

$$
\begin{array}{r l} | c _ {n} | & \leqslant \frac {1}{2 \pi} \int_ {| z - a | = r} \left| \frac {g (z)}{(z - a) ^ {n + 1}} \right| | \mathrm{d} z | \leqslant \frac {M}{r ^ {n}} \\ & (n = 0, \pm 1, \pm 2, \dots , 0 <   r <   R) \end{array}
$$

于是对于负幂项的系数

$$
| c _ {- n} | \leqslant M r ^ {n} \rightarrow 0 (\text {当} r \rightarrow 0, n = 1, 2, 3, \dots)
$$

即 $c_{-n} = 0 (n = 1,2,3,\dots)$ ，从而 $a$ 为 $g(z)$ 的可去奇点，补充定义可使 $g(z)$ 在 $a$ 点解析。又因为

$$
f (z) = \frac {g (z)}{(z - a) ^ {*}}
$$

所以(i) 当 $g(a) \neq 0$ 时, $a$ 为 $f(z)$ 的 $k$ 级极点;

(ii) 当 $g(a)=0$ , $g'(a)=\cdots=g^{(l-1)}(a)=0$ , $g^{(l)}(a)\neq0(1\leqslant l<k)$ 时, a 为 $f(z)$ 的 k-l 级极点;

(iii) 当 $g(a) = g'(a) = \cdots = g^{(k)}(a) = 0$ 时， $a$ 为 $f(z)$ 的

去奇点(解析点).

总之， $a$ 是 $f(z)$ 的不高于 $k$ 级的极点或可去奇点。

例5.6 设幂级数 $\sum_{n=0}^{\infty} a_n z^n$ 所表示的和函数 $f(z)$ 在其收敛圆周上只有惟一的一级极点 $z_0$ ，试证明 $\frac{a_n}{a_{n+1}} \to z_0 (n \to \infty)$ ，因而 $\left|\frac{a_n}{a_{n+1}}\right| \to |z_0|(n \to \infty, |z_0| = r$ 是收敛半径).

【分析】由题意， $f(z)$ 在收敛圆 $|z| < r$ 内解析。在收敛圆周 $|z| = r$ 上 $f(z)$ 只有惟一的一级极点 $z_0 \Rightarrow f(z)$ 在 $|z| \leqslant r$ 上除 $\gamma_0$ 外解析，且在 $z_0$ 在去心邻域内有罗朗展式

$$
f (z) = \frac {c _ {- 1}}{z - z _ {0}} + \sum_ {n = 0} ^ {\infty} c _ {n} (z - z _ {0}) ^ {n} \quad (c _ {- 1} \neq 0)
$$

这样我们可以从考察函数 $f(z) - \frac{c_{-1}}{z - z_0}$ 的解析性出发，求出 $\frac{a_n}{a_{n+1}}$ 的表达式，完成要证结论。

证 由题意, $f(z)$ 在 $z_{0}$ 的去心邻域内的罗朗展开式可设为

$$
f (z) = \frac {c _ {- 1}}{z - z _ {0}} + \sum_ {n = 0} ^ {\infty} c _ {n} (z - z _ {0}) ^ {n} \quad (c _ {- 1} \neq 0)\tag{1}
$$

令 $g(z) = f(z) - \frac{c_{-1}}{z - z_0}$ , 因 $f(z)$ 与 $\frac{c_{-1}}{z - z_0}$ 在 $|z| \leqslant r$ 上除去 $z_0$ 外解析, 所以 $g(z)$ 在 $|z| \leqslant r$ 上除去 $z_0$ 外解析. 又由式(1)可知, $(z) = \sum_{n=0}^{\infty} c_n (z - z_0)^n$ 在 $z_0$ 的邻域内解析. 故 $g(z)$ 在 $|z| \leqslant r$ 上解析.

函数 $g(z)$ 在 $|z| < r$ 内的泰勒展开式为（间接法，利用 $f(z)$ 与 $\frac{c_{-1}}{z - z_0}$ 的展开式）：

2.41 

$$
g (z) = \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} + c _ {- 1} \sum_ {n = 0} ^ {\infty} \frac {1}{z _ {0} ^ {n + 1}} z ^ {n}
$$

而直接法又给出

$$
g (z) = \sum_ {n = 0} ^ {\infty} \frac {g ^ {(n)} (0)}{n !} z ^ {n} \stackrel {\text { def }} {=} \sum_ {n = 0} ^ {\infty} b _ {n} z ^ {n}
$$

从而

$$
b _ {n} = a _ {n} + \frac {c _ {- 1}}{z _ {0} ^ {n + 1}} \quad \text {或} \quad a _ {n} = b _ {n} - \frac {c _ {- 1}}{z _ {0} ^ {n + 1}}
$$

$$
\frac {a _ {n}}{a _ {n + 1}} = z _ {0} \left[ \frac {b _ {n} z _ {0} ^ {n} - \frac {c _ {- 1}}{z _ {0}}}{b _ {n + 1} z _ {0} ^ {n + 1} - \frac {c _ {- 1}}{z _ {0}}} \right]\tag{2}
$$

因为 $g(z) = \sum_{n=0}^{\infty} b_n z^n$ 在 $|z| \leqslant r$ 上解析，所以当 $z = z_0$ 时，级数 $\sum_{n=0}^{\infty} b_n z_0^n$ 是收敛的，一般项 $b_n z_0^n \to 0 (n \to \infty)$ ，故由（2）即知 $\lim_{n \to \infty} \frac{a_n}{a_{n+1}} = z_0$ .

注 函数 $g(z)$ 在闭区域 $|z| \leqslant r$ 上解析的意思是指 $g(z)$ 在 $|z| \leqslant r$ 上每一点都解析或者 $g(z)$ 在包含闭圆 $|z| \leqslant r$ 的某区域如 $|z| < R_1(R_1 > r)$ 内解析，这样就不难推知 $g(z)$ 的泰勒展式 $\sum_{n=0}^{\infty} b_n z^n$ 的收敛半径 $R > r$ ，收敛圆包含 $|z| \leqslant r$ 。级数 $\sum_{n=0}^{\infty} b_n z^n$ 在圆周 $|z| = r (< R)$ 上每一点都绝对收敛。

例5.7 如果函数 $f(z)$ 在单位圆 $|z| < 1$ 内解析，并且满足条件 $f(0) = 0, |f(z)| < 1 (|z| < 1)$ ，则在单位圆内恒有

$$
| f (z) | \leqslant | z | \text {且} | f ^ {\prime} (0) | \leqslant 1, (\text {Schwarz引理})
$$

证 函数 $f(z)$ 在 $|z| < 1$ 内解析且 $f(0) = 0 \Leftrightarrow$ 

$$
f (z) = c _ {1} z + c _ {2} z ^ {2} + \dots + c _ {n} z ^ {n} + \dots (| z | <   1)
$$

令 $\varphi(z) = \frac{f(z)}{z} (z \neq 0)$ , 易知 $\varphi(z)$ 在 $0 < |z| < 1$ 内解析, 即 $z = 0$ 是 $\varphi(z)$ 的孤立奇点. 当 $0 < |z| < 1$ 时, $\varphi(z)$ 有罗朗展式

$$
\varphi (z) = \frac {1}{z} f (z) = c _ {1} + c _ {2} z + \dots + c _ {n} z ^ {n - 1} + \dots
$$

由此不难看出， $z = 0$ 是 $\varphi(z)$ 的可去奇点，定义 $\varphi(0) = c_1 = f'(0)$ ，则 $\varphi(z)$ 在 $|z| < 1$ 内解析。

考虑 $\varphi(z)$ 在 $|z| < 1$ 内任一点 $z_0$ 处的函数值，如果 $r$ 满足条件 $|z_0| < r < 1$ ，则由已知 $|f(z)| < 1(|z| < 1)$ 及例3.7的结论，可知

$$
\left| \varphi (z _ {0}) \right| \leqslant \max _ {| z | = r} \left| \varphi (z) \right| = \max _ {| z | = r} \left| \frac {f (z)}{z} \right| \leqslant \frac {1}{r}
$$

让 $r \to 1$ 即得

$$
\left| \varphi (z _ {0}) \right| \leqslant 1
$$

于是 $|f'(0)| = |\varphi(0)| \leqslant 1$ ，且当 $z_0 \neq 0$ 时，有

$\left|\varphi(z_{0})\right|=\left|\frac{f(z_{0})}{z_{0}}\right|\leqslant1$ 或 $\left|f(z_{0})\right|\leqslant\left|z_{0}\right|$ 

再由 $z_0$ 的任意性即知结论.

例5.8若 $m, n$ 为自然数且 $a \neq b$ , 试求函数 $f(z) = \frac{1}{(z - a)^m (z - b)^n}$ 在 $a$ 与 $b$ 处的留数.

解 不难看出, $a$ 与 $b$ 分别是函数 $f(z) = \frac{1}{(z - a)^m (z - b)^n}$ 的 $m$ 级与 $n$ 级极点. 于是由公式

$$
\begin{array}{r l}\operatorname{Res} [ f (z), a ]&= \frac {1}{(m - 1) !} \lim _ {x \rightarrow a} \frac {\mathrm{d} ^ {m - 1}}{\mathrm{d} z ^ {m - 1}} [ (z - a) ^ {m} f (z) ] =\\&\frac {1}{(m - 1) !} \lim _ {x \rightarrow a} \frac {(- 1) ^ {m - 1} n (n + 1) \cdots (n + m - 2)}{(z - b) ^ {n + m - 1}} =\\&\frac {(- 1) ^ {m - 1} n (n + 1) \cdots (n + m - 2)}{(m - 1) ! (a - b) ^ {n + m - 1}}\end{array}
$$

类似地(实际上只须将 a 与 b, m 与 n 互换).

$$
\operatorname{Res} [ f (z), b ] = \frac {(- 1) ^ {n - 1} m (m + 1) \cdots (m + n - 2)}{(n - 1) ! (b - a) ^ {m + n - 1}}
$$

例5.9 求下列函数在所有孤立奇点处的留数：

(1) $z^2\sin \frac{1}{z}$ ; (2) $\mathrm{e}^{z + \frac{1}{z}}$ ; 

(3) $\frac{1}{\sin \frac{1}{z}}$ ; (4) $\frac{z^{2n}}{1 - z^n}$ ( $n$ 为自然数).

【分析】对于有限的孤立奇点 $a$ ，计算留数 $\operatorname{Res}[f(z), a]$ 最基本的方法就是寻求罗朗展式中负幂项 $c_{-1}(z - a)^{-1}$ 的系数 $c_{-1}$ ，但是如果能知道孤立奇点的类型，那么留数的计算也许稍简便些。例如当 $a$ 为可去奇点时， $\operatorname{Res}[f(z), a] = 0$ （切记当 $a = \infty$ 时此结论不成立）。对于极点处留数的计算，我们有相应的规则或公式

对于无穷远点的留数 $\mathrm{Res}[f(z),\infty]$ ，一般是寻求 $f(z)$ 在 $R<|z|<+\infty$ 内罗朗展式中负幂项 $c_{-1}z^{-1}$ 的系数变号 $-c_{-1}$ ，也可转变为求函数 $-\frac{1}{z^{2}}f\left(\frac{1}{z}\right)$ 在 z=0 处的留数，还可以用公式 $\mathrm{Res}[f(z),\infty]=-\sum_{k=1}^{n}\mathrm{Res}[f(z),a_{k}]$ ，其中 $a_{1},a_{2},\cdots,a_{n}$ 为 $f(z)$ 的有限个奇点。

解 (1) 函数 $f(z) = z^2 \sin \frac{1}{z}$ 有孤立奇点 0 与 $\infty$ ，而且易知在 $0 < |z| < +\infty$ 内有罗朗展开式

$$
\begin{array}{r l} z ^ {2} \sin \frac {1}{z} & = z ^ {2} \left(\frac {1}{z} - \frac {1}{3 !} \frac {1}{z ^ {3}} + \frac {1}{5 !} \frac {1}{z ^ {5}} - \dots\right) = \\ & z - \frac {1}{3 !} \frac {1}{z} + \frac {1}{5 !} \frac {1}{z ^ {3}} - \dots \end{array}
$$

这既可以看成是函数 $z^2\sin \frac{1}{z}$ 在 $z = 0$ 的去心邻域内的罗朗展式，也可以看成是函数 $z^2\sin \frac{1}{z}$ 在 $z = \infty$ 的去心邻域内的罗朗展式。所以

$$
\operatorname{Res} \left[ z ^ {2} \sin \frac {1}{z}, 0 \right] = \frac {- 1}{3 !}, \operatorname{Res} \left[ z ^ {2} \sin \frac {1}{z}, \infty \right] = \frac {1}{3 !}
$$

(2) 函数 $f(z) = \mathrm{e}^{z + \frac{1}{z}}$ 有孤立奇点 0 与 $\infty$ ，而且在 $0 < |z| < +\infty$ 内有如下罗朗展式：

$$
\begin{array}{r l} \mathrm{e} ^ {z + \frac {1}{z}} & = \mathrm{e} ^ {z} \mathrm{e} ^ {\frac {1}{z}} = \\ & \left(1 + z + \frac {1}{2 !} z ^ {2} + \frac {1}{3 !} z ^ {3} + \dots\right) \times \\ & \left(1 + \frac {1}{z} + \frac {1}{2 !} \frac {1}{z ^ {2}} + \frac {1}{3 !} \frac {1}{z ^ {3}} + \dots\right) = \\ & \dots + \left\{1 + \frac {1}{2 !} + \frac {1}{2 !} \frac {1}{3 !} + \frac {1}{3 !} \frac {1}{4 !} + \dots \right\} \frac {1}{z} + \dots \end{array}
$$

这里用到了罗朗级数的乘法,它类似于数的乘法,但我们关心的只是 $\frac{1}{z}$ 项的系数 $c_{-1}$ .

故

$$
\begin{array}{r l} & \mathrm{Res} \left[ \mathrm{e} ^ {z + \frac {1}{z}}, 0 \right] = \sum_ {k = 0} ^ {\infty} \frac {1}{k ! (k + 1) !} \\ & \mathrm{Res} \left[ \mathrm{e} ^ {z + \frac {1}{z}}, \infty \right] = - \sum_ {k = 0} ^ {\infty} \frac {1}{k ! (k + 1) !} \end{array}
$$

(3) 函数 $f(z) = \frac{1}{\sin \frac{1}{z}}$ 有奇点: $0, \infty, \frac{1}{k\pi} (k = \pm 1, \pm 2, \dots)$ . 显然 0 为非孤立奇点, $\frac{1}{k\pi}$ 为 $\sin \frac{1}{z}$ 的一级零点, 所以 $\frac{1}{k\pi}$ 为 $\frac{1}{\sin \frac{1}{z}}$ 的一级极点. 由公式

$$
\operatorname{Res} \left[ \frac {1}{\sin \frac {1}{z}}, \frac {1}{k \pi} \right] = \left. \frac {1}{\left(\sin \frac {1}{z}\right) ^ {\prime}} \right| _ {z = \frac {1}{k \pi}} = \frac {(- 1) ^ {k + 1}}{k ^ {2} \pi^ {2}}
$$

$$
(k = \pm 1, \pm 2, \dots)
$$

由公式 $\operatorname{Res}[f(z),\infty] = -\operatorname{Res}\left[\frac{1}{z^2} f\left(\frac{1}{z}\right),0\right]$ 

$$
\operatorname{Res} \left[ \frac {1}{\sin \frac {1}{z}}, \infty \right] = - \operatorname{Res} \left[ \frac {1}{z ^ {2} \sin z}, 0 \right] =
$$

$(z^{2}\sin z$ 以 $z = 0$ 为三级零点） $= -\frac{1}{2!}\left(\frac{z}{\sin z}\right)^{\prime \prime}\Bigg|_{z = 0} =$ 

$$
\begin{array}{r l} & {\left(\text {令} \frac {1}{\varphi (z)} = \frac {z}{\sin z},   \varphi (z) = 1 - \frac {1}{3 !} z ^ {2} + \frac {1}{5 !} z ^ {4} - \dots\right) =} \\ & {\qquad \frac {1}{2 !} \Big [ \frac {\varphi^ {\prime} (0) \varphi (0) - 2 (\varphi^ {\prime} (0)) ^ {2}}{\varphi^ {3} (0)} \Big ] = - \frac {1}{6}} \end{array}
$$

注 由分式给出的函数 $\frac{P(z)}{Q(z)}$ ，其中 $P(z)$ 与 $Q(z)$ 在 $z_0 (\neq \infty)$ 都解析。若 $z_0$ 为 $Q(z)$ 的一级零点，那么当 $P(z_0) \neq 0$ 时 $z_0$ 是 $\frac{P(z)}{Q(z)}$ 的简单极点，当 $P(z_0) = 0$ 时 $z_0$ 是 $\frac{P(z)}{Q(z)}$ 的可去奇点，不管那一类点都有 $\operatorname{Res}\left[\frac{P(z)}{Q(z)}, z_0\right] = \frac{P(z_0)}{Q'(z_0)}$ 。

(4) 函数 $f(z)=\frac{z^{2n}}{1+z^{n}}$ 以 $\infty$ 及方程 $1+z^{n}=0$ 的根 $a_{k}=e^{i\frac{2k+1}{n}x}(k=0,1,2,\cdots,n-1)$ 为孤立奇点. $a_{k}$ 为 $1+z^{n}$ 的一级零点 (方程 $1+z^{n}=0$ 的单根). 由公式

$$
\begin{array}{r l} \mathrm{Res} \left[ \frac {z ^ {2 n}}{1 + z ^ {n}}, a _ {k} \right] & = \frac {z ^ {2 n}}{(1 + z ^ {n}) ^ {\prime}} \Big | _ {z = a _ {k}} = - \frac {1}{n} a _ {k} \\ & (k = 0, 1, 2, \dots , n - 1) \\ \mathrm{Res} \left[ \frac {z ^ {2 n}}{1 + z ^ {n}}, \infty \right] & = - \sum_ {k = 0} ^ {n - 1} \mathrm{Res} \left[ \frac {z ^ {2 n}}{1 + z ^ {n}}, a _ {k} \right] = \\ & \frac {1}{n} \sum_ {k = 0} ^ {n - 1} a _ {k} = \left\{ \begin{array}{l l} - 1, n = 1 \\ 0, n > 1 \end{array} \right. \end{array}
$$

例5.10 设 $f(z)$ 与 $g(z)$ 在点 $a$ 的邻域内解析并且 $f(a) \neq 0$ , 证明

(i) 若 $a$ 是 $g(z)$ 的二级零点，则

$$
\operatorname{Res} \left[ \frac {f (z)}{g (z)}, a \right] = \frac {6 f ^ {\prime} (a) g ^ {\prime \prime} (a) - 2 f (a) g ^ {\prime \prime \prime} (a)}{3 g ^ {\prime \prime} (a) ^ {2}}
$$

(ii) 若 $a$ 是 $g(z)$ 的简单零点，则

$$
\operatorname{Res} \left[ \frac {f (z)}{g (z) ^ {2}}, a \right] = \frac {f ^ {\prime} (a) g ^ {\prime} (a) - f (a) g ^ {\prime \prime} (a)}{g ^ {\prime} (a) ^ {3}}
$$

【分析】函数 $f(z)$ 与 $g(z)$ 在点 $\alpha$ 的邻域内可用其泰勒级数表示，再结合零点的特征，零点与极点的关系，先判断 $a$ 为函数 $\frac{f(z)}{g(z)}$ 或 $\frac{f(z)}{g(z)^2}$ 的极点，然后用公式计算留数验证结论。

证 由题设, 在点 a 的邻域内有表示式

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} (z - a) ^ {n} \quad (\neq 0),
$$

$$
g (z) = \sum_ {n = 0} ^ {\infty} \beta_ {n} (z - a) ^ {n}
$$

其中 $a_{n}=\frac{f^{(n)}(a)}{n!},\alpha_{0}\neq0;\beta_{n}=\frac{g^{(n)}(a)}{n!},(n=0,1,2,\cdots).$ 

(i) 若 $a$ 是 $g(z)$ 的二级零点，则 $\beta_0 = \beta_1 = 0, \beta_2 \neq 0$ . 令 $g(z) = (z - a)^2 \varphi(z)$ ，易知

$$
\begin{array}{r l} \varphi (z) & = \beta_ {2} + \beta_ {3} (z - a) + \dots + \beta_ {n + 2} (z - a) ^ {n} + \dots \\ & \varphi (a) \neq 0 \Rightarrow \text {在} a \text {的邻域内} \varphi (z) \neq 0 \end{array}
$$

此时

$$
\frac {f (z)}{g (z)} = \frac {f (z)}{(z - a) ^ {2} \varphi (z)} \text {以} a \text {为二级极点}
$$

由公式

$$
\begin{array}{r l}\operatorname{Res} \left[ \frac {f (z)}{g (z)}, a \right]&= \lim _ {z \rightarrow a} \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - a) ^ {2} \frac {f (z)}{g (z)} \right] =\\&\quad \lim _ {z \rightarrow a} \frac {f ^ {\prime} (z) \varphi (z) - f (z) \varphi^ {\prime} (z)}{\varphi (z) ^ {2}} =\\&\quad \frac {f ^ {\prime} (a) \varphi (a) - f (a) \varphi^ {\prime} (a)}{\varphi (a) ^ {2}}\end{array}
$$

将 $\varphi(a) = \beta_2 = \frac{g''(a)}{2}, \varphi(a) = \beta_3 = \frac{g''(a)}{6}$ 代入上式即知结论.

(ii) 若 $a$ 是 $g(z)$ 的简单零点，则 $\beta_0 = 0, \beta_1 \neq 0$ . 令 $g(z) = (z - a)\varphi(z)$ , 易知

$$
\varphi (z) = \beta_ {1} + \beta_ {2} (z - a) + \dots + \beta_ {n + 1} (z - a) ^ {n} + \dots
$$

$\varphi(a) \neq 0 \Rightarrow$ 在 $a$ 的邻域内 $\varphi(z) \neq 0$ 

此时

$\frac{f(z)}{g(z)^2} = \frac{f(z)}{(z - a)^2\varphi(z)^2}$ 以 $a$ 为二级极点

于是

$$
\begin{array}{r l}\mathrm{Res} \left[ \frac {f (z)}{g (z) ^ {2}}, a \right]&= \lim _ {z \rightarrow a} \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - a) ^ {2} \frac {f (z)}{g (z)} \right] =\\&\frac {f ^ {\prime} (a) \varphi (a) ^ {2} - 2 f (a) \varphi (a) \varphi^ {\prime} (a)}{\varphi (a) ^ {4}}\end{array}
$$

将 $\varphi(a) = \beta_1 = g'(a), \varphi'(a) = \beta_2 = \frac{1}{2} g''(a)$ 代入上式化简即知结论.

例 5.11 设 $\varphi(z)$ 在 a 点的邻域内解析, $\varphi(a) \neq 0$ , $f(\xi)$ 以 $\xi_{0} = \varphi(a)$ 为简单极点且 $\operatorname{Res}[f(\xi), \xi_{0}] = A$ , 试求复合函数 $f[\varphi(z)]$ 在 a 点的留数 $\operatorname{Res}[f[\varphi(z)], a]$ .

解 由 $\varphi(z)$ 在 $a$ 点解析且 $\phi(a) \neq 0$ , 可知

$$
\begin{array}{r l} \varphi (z) & = \varphi (a) + \varphi^ {\prime} (a) (z - a) + \frac {\varphi^ {\prime \prime} (a)}{2 !} (z - a) ^ {2} + \\ & \dots + \frac {\varphi^ {(n)} (a)}{n !} (z - a) ^ {n} + \dots \end{array}
$$

且若记 $\varphi(z) = \varphi(a) + (z - a)h(z)$ , 则

$$
h (z) = \varphi^ {\prime} (a) + \frac {\varphi^ {\prime \prime} (a)}{2 !} (z - a) + \dots + \frac {\varphi^ {(n)} (a)}{n !} (z - a) ^ {n - 1} + \dots
$$

$h(a) = \varphi (a)\neq 0\Rightarrow$ 在 $a$ 的邻域内 $h(z)\neq 0$ 

函数 $f(\xi)$ 以 $\xi_0$ 为简单极点且 $\operatorname{Res}[f(\xi), \xi_0] = A \Leftrightarrow f(\xi)$ 在 $\xi_0$ 的去心邻域内罗朗展式的负幂项只有 $\frac{c_{-1}}{\xi - \xi_0}$ ，而且 $c_{-1} = A \neq 0$ 。因此可设 $f(\xi)$ 在 $\xi_0$ 的去心邻域内的罗朗展式为

$$
f (\xi) = \frac {A}{\xi - \xi_ {0}} + c _ {0} + c _ {1} (\xi - \xi_ {0}) + \dots \stackrel {\text { def }} {=} \frac {g (\xi)}{\xi - \xi_ {0}}
$$

其中 $g(\xi)$ 在 $\xi_0$ 的邻域内解析且 $g(\xi_0) = A \neq 0$ (从而在 $\xi_0$ 的邻域内 $g(\xi) \neq 0$ ). 于是

$$
f [ \varphi (z) ] = \frac {g [ \varphi (z) ]}{\varphi (z) - \varphi (a)} = \frac {g [ \varphi (z) ]}{(z - a) h (z)}
$$

以 $a$ 为简单极点，由公式

$$
\begin{array}{r l}\operatorname{Res} [ f [ \varphi (z) ], a ]&= \lim _ {z \rightarrow a} (z - a) f [ \varphi (z) ] =\\&\lim _ {z \rightarrow a} \frac {g [ \varphi (z) ]}{h (z)} = \frac {g [ \varphi (a) ]}{h (a)} =\\&\frac {A}{\phi (a)}\end{array}
$$

故

$$
\operatorname{Res} [ f [ \varphi (z) ], a ] = \frac {A}{\varphi^ {\prime} (a)}
$$

## 例5.12 利用留数计算下列各积分

(1) $\int_{|z|=n} \tan \pi z \, dz (n$ 为正整数);

(2) $\int_{|z| = 3} \frac{z^{15}}{(z^2 + 1)^2 (z^4 + 2)^3} \mathrm{d}z$ ; 

(3) $\int_{|z|=2} \frac{\sin(z+i)}{z(z+i)^8} dz$ ; 

(4) $\int_{|z - 2\pi| = 2\pi} \frac{1}{e^z - i^2} dz;$ 

(5) $\int_{c} \frac{1}{1 + z^4} dz$ ，其中 $C$ 为正向椭圆： $x^2 - xy + y^2 + x + y = 0 (z = x + iy)$ .

【分析】利用留数计算复积分，一般先要求出被积函数在积分路径内部的孤立奇点．判定类型，计算出奇点处的留数，然后应用留数定理便可得到所求的积分值．

解 （1）被积函数 $\tan\pi z=\frac{\sin\pi z}{\cos\pi z}$ 在 $|z|=n$ 内有孤立奇点： $k+\frac{1}{2}(k=0,\pm1,\pm2,\cdots,\pm(n-1),--n)$ ，均为一级极点，
由公式

$$
\operatorname{Res} \left[ \tan \pi z, k + \frac {1}{2} \right] = \left. \frac {\sin \pi z}{(\cos \pi z) ^ {\prime}} \right| _ {z = k + \frac {1}{2}} = - \frac {1}{\pi}
$$

于是由留数定理

$$
\begin{array}{r l} \int_ {| z | = n} \tan \pi z \mathrm{d} z & = 2 \pi \mathrm{i} \sum_ {\left| k + \frac {1}{2} \right| <   n} \operatorname{Res} \left[ \tan \pi z, k + \frac {1}{2} \right] = \\ & 2 \pi \mathrm{i} \left(2 n \frac {- 1}{\pi}\right) = - 4 n \mathrm{i} \end{array}
$$

(2) 被积函数 $f(z) = \frac{z^{15}}{(z^2 + 1)^2 (z^4 + 2)^3}$ 一共有七个孤立奇点：±i， $\sqrt[4]{2} e^{i\frac{x + 2k\pi}{4}} (k = 0, 1, 2, 3), \infty$ . 前六个奇点均包含在 $|z| = 3$ 内部。要计算这六个奇点的留数之和是十分麻烦的，所以由函数 $f(z)$ 在这七个奇点处留数之和为零可知

$$
\begin{array}{r l} \int_ {| z | = 3} \frac {z ^ {1 5}}{(z ^ {2} + 1) ^ {2} (z ^ {4} + 2) ^ {3}} \mathrm{d} z & = - 2 \pi \mathrm{iRes} [ f (z), \infty ] = \\ & 2 \pi \mathrm{iRes} \left[ \frac {1}{z ^ {2}} f \left(\frac {1}{z}\right), 0 \right] = \\ & 2 \pi \mathrm{iRes} \left[ \frac {1}{z (1 + z ^ {2}) ^ {2} (1 + 2 z ^ {4}) ^ {3}}, 0 \right] \\ & = 2 \pi \mathrm{i} \end{array}
$$

(3) 被积函数 $f(z) = \frac{\sin (z + \mathrm{i})}{z (z + \mathrm{i})^8}$ 在 $|z| = 2$ 内有孤立奇点：0（一级极点），-i（7级极点），由公式

$$
\operatorname{Res} [ f (z), 0 ] = \lim _ {z \rightarrow 0} z f (z) = \lim _ {z \rightarrow 0} \frac {\sin (z + i)}{(z + i) ^ {8}} = \text { sini }
$$

又

$$
\begin{array}{r l} f (z) & = \frac {\sin (z + \mathrm{i})}{(z + \mathrm{i}) ^ {8}} \frac {1}{(z + \mathrm{i}) - \mathrm{i}} = \\ & \left\{\frac {1}{(z + \mathrm{i}) ^ {7}} - \frac {1}{3 ! (z + \mathrm{i}) ^ {5}} + \frac {1}{5 ! (z + \mathrm{i}) ^ {3}} - \right. \\ & \left. \frac {1}{7 ! (z + \mathrm{i})} + \dots \right\} \mathrm{i} \left\{1 + \frac {1}{\mathrm{i}} (z + \mathrm{i}) + \right. \\ & \left. \frac {1}{\mathrm{i} ^ {2}} (z + \mathrm{i}) ^ {2} + \frac {1}{\mathrm{i} ^ {3}} (z + \mathrm{i}) ^ {3} + \dots \right\} = \end{array}
$$

$$
\dots + \mathrm{i} \left\{\frac {- 1}{7 !} + \frac {- 1}{5 !} + \frac {- 1}{3 !} + \frac {- 1}{1 !} \right\} \frac {1}{z + \mathrm{i}} + \dots
$$

即有

$$
\operatorname{Res} [ f (z), - \mathrm{i} ] = - \left(1 + \frac {1}{3 !} + \frac {1}{5 !} + \frac {1}{7 !}\right) \mathrm{i}
$$

由留数定理

$$
\int_ {| z | = 2} \frac {\sin (z + i)}{z (z + i) ^ {8}} d z = 2 \pi i \left\{\sin i - \left(1 + \frac {1}{3 !} + \frac {1}{5 !} + \frac {1}{7 !}\right) i \right\}
$$

(4) 由 $i^i = e^{iLni} = e^{-\left(\frac{\pi}{2} + 2k\pi\right)}$ 可知被积函数 $f(z) = \frac{1}{e^x - i^i}$ 以 $z_k = -\left(\frac{\pi}{2} + 2k\pi\right) (k = 0, \pm 1, \pm 2, \dots)$ 为一级极点，其中 $z_{-1} = 2\pi - \frac{\pi}{2}$ 与 $z_{-2} = 4\pi - \frac{\pi}{2}$ 包含在 $|z - 2\pi| = 2\pi$ 内部。由公式

$$
\operatorname{Res} [ f (z), z _ {k} ] = \frac {1}{(\mathrm{e} ^ {z} - \mathrm{i} ^ {\mathrm{i}}) ^ {\prime}} \Bigg | _ {z = z _ {k}} = \mathrm{e} ^ {\frac {\pi}{2} + 2 k z}
$$

$$
(k = 0, \pm 1, \pm 2, \dots)
$$

再由留数定理

$$
\begin{array}{r l} \int_ {| z - 2 \pi | = 2 \pi} \frac {1}{\mathrm{e} ^ {*} - \mathrm{i} ^ {\mathrm{j}}} \mathrm{d} z & = 2 \pi \mathrm{i} \left\{\operatorname{Res} [ f (z), z _ {- 1} ] + \right. \\ & \left. \operatorname{Res} [ f (z), z _ {- 2} ] \right\} = \\ & 2 \pi \mathrm{i} \left(\mathrm{e} ^ {- \frac {3 \pi}{2}} + \mathrm{e} ^ {- \frac {7 \pi}{2}}\right) \end{array}
$$

(5) 所给椭圆的内部由不等式 $x^{2} - xy + y^{2} + x + y < 0$ 来描述, 被积函数 $\frac{1}{1 + z^{\prime}}$ 的四个一级极点 $\pm \frac{1}{\sqrt{2}} \pm \frac{1}{\sqrt{2}}\mathrm{i}$ 中只有一个即 $z_{0} = -\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}}\mathrm{i}$ 位于椭圆 $C$ 的内部. 所以由留数定理

$$
\int_ {c} \frac {\mathrm{d} z}{1 + z ^ {4}} = 2 \pi \mathrm{iRes} \left[ \frac {1}{1 + z ^ {4}}, z _ {0} \right] =
$$

$$
2 \pi \mathrm{i} \frac {1}{4 z _ {0} ^ {3}} = \frac {\pi}{2 \sqrt {2}} (- 1 + \mathrm{i})
$$

例5.13 设 $0 < |a| < r < |b|$ ， $C$ 为正向圆周： $|z| = r$ ，证明

$$
\int_ {C} (z ^ {*} - a) ^ {- 1} (b - z ^ {*}) ^ {- 1} (z ^ {2} + z ^ {- 2}) \mathrm{d} z = 2 \pi \mathrm{i} \frac {r ^ {8} + b ^ {4}}{b ^ {4} r ^ {2} (b - a)}
$$

【分析】由于复积分把被积函数限制在积分路径 $C$ 上，在 $C$ 上 $zz^{*} = r^{2}$ 。于是被积函数中 $z^{*}$ 可以用 $\frac{r^2}{z}$ 代替而转化为 $z$ 的函数，然后用留数定理计算积分值，验证结论。

证 在积分路径 $C$ 上, $zz^{*} = r^{2}$ , $z^{*} = \frac{r^{2}}{z}$ , 于是

$$
\int_ {C} (z ^ {*} - a) ^ {- 1} (b - z ^ {*}) ^ {- 1} (z ^ {2} + z ^ {- 2}) \mathrm{d} z = \int_ {C} f (z) \mathrm{d} z
$$

其中

$$
f (z) = \frac {z ^ {4} + 1}{(r ^ {2} - a z) (b z - r ^ {2})}
$$

函数 $f(z)$ 有两个简单极点： $\frac{r^2}{a},\frac{r^2}{b}$ ，只有 $\frac{r^2}{b}$ 在 $C$ 内．由留数定理

$$
\begin{array}{r l} \int_ {c} f (z) \mathrm{d} z & = 2 \pi \mathrm{iRes} \left[ f (z), \frac {r ^ {2}}{b} \right] = \\ & 2 \pi \mathrm{i} \lim _ {z \to \frac {r ^ {2}}{b}} \left(z - \frac {r ^ {2}}{b}\right) f (z) = \\ & 2 \pi \mathrm{i} \lim _ {z \to \frac {r ^ {2}}{b}} \frac {z ^ {4} + 1}{b (r ^ {2} - a z)} = 2 \pi \mathrm{i} \frac {r ^ {8} + b ^ {4}}{b ^ {4} r ^ {2} (b - a)} \end{array}
$$

故结论成立，

例5.14 设 $C$ 为正向圆周: $|z| = \left(n + \frac{1}{2}\right)\pi$ , 其中 $n$ 为非负整数, 证明

$$
\int_ {C} \cosh z \cot z \mathrm{d} z = 2 \pi \mathrm{i} \frac {\sinh \left(n + \frac {1}{2}\right) \pi}{\sinh \frac {\pi}{2}}
$$

证 被积分函数 $f(z)=\cosh z \cot z=\frac{\cosh z \cos z}{\sin z}$ 有简单极点: $k\pi(k=0,\pm1,\pm2,\cdots)$ . 由公式

$$
\operatorname{Res} [ f (z), k \pi ] = \lim _ {z \rightarrow k \pi} \frac {\cosh z \cos z}{(\sin z) ^ {\prime}} = \cosh k \pi
$$

在 C 内 $f(z)$ 有简单极点: $k\pi(k=0, \pm1, \pm2, \cdots, \pm n)$ . 于是由留数定理

$$
\int_ {C} \cosh z \cot z \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = - n} ^ {n} \cosh k \dot {\pi} = 2 \pi \mathrm{i} (1 + 2 \sum_ {k = 1} ^ {n} \cosh k \pi) = 2 \pi \mathrm{i} \frac {\sinh \left(n + \frac {1}{2}\right) \pi}{\sinh \frac {1}{2} \pi}
$$

故结论成立.

例5.15 计算 $I = \int_{0}^{\frac{\pi}{2}}\frac{1}{a + \sin^2x}\mathrm{d}x (a > 0).$ 

解 由三角函数公式

$$
\begin{array}{r l} I & = \int_ {0} ^ {\frac {\pi}{2}} \frac {\mathrm{d} x}{a + \frac {1}{2} (1 - \cos 2 x)} \xlongequal {\text {令} t = 2 x} \\ & \int_ {0} ^ {\pi} \frac {\mathrm{d} t}{2 a + 1 - \cos t} = \frac {1}{2} \int_ {- \pi} ^ {\pi} \frac {\mathrm{d} t}{2 a + 1 - \cos t} \end{array}
$$

(因被积函数是以 $2\pi$ 为周期的偶函数) =

$$
\frac {1}{2} \int_ {0} ^ {2 \pi} \frac {\mathrm{d} t}{2 a + 1 - \cos t}
$$

令 $z = \mathrm{e}^{iz}$ ，则 $\mathrm{dt} = \frac{\mathrm{dz}}{\mathrm{j}z},\cos t = \frac{z^2 + 1}{2z}$ ，于是

$$
\begin{array}{r l} I & = \frac {1}{2} \int_ {| z | = 1} \frac {1}{(2 a + 1) - \frac {z ^ {2} + 1}{2 z}} \frac {\mathrm{d} z}{\mathrm{i} z} = \\ & \quad \mathrm{i} \int_ {| z | = 1} \frac {1}{z ^ {2} - 2 (2 a + 1) z + 1} \mathrm{d} z \end{array}
$$

被积函数 $f(z) = \frac{1}{z^2 - 2(2a + 1)z + 1}$ 在 $|z| = 1$ 内只有一级极点 $z_0 = (2a + 1) - \sqrt{(2a + 1)^2 - 1}$ . 由公式

$$
\begin{array}{r l}\operatorname{Res} [ f (z), z _ {0} ]&= \lim _ {z \rightarrow z _ {0}} \frac {1}{(z ^ {2} - 2 (2 a + 1) z + 1) ^ {\prime}} =\\&\frac {- 1}{4 \sqrt {a (a + 1)}}\end{array}
$$

故由留数定理

$$
I = \mathrm{i} 2 \pi \mathrm{i} \frac {- 1}{4 \sqrt {a (a + 1)}} = \frac {\pi}{2 \sqrt {a (a + 1)}}
$$

例5.16 计算积分 $I = \int_{0}^{x}\frac{\cos mx}{5 - 4\cos x}\mathrm{d}x$ ，其中 $m$ 为正整数。解因被积函数为 $x$ 的偶函数，所以 $I = \frac{1}{2}\int_{-\pi}^{\pi}\frac{\cos mx}{5 - 4\cos x}\mathrm{d}x$ 。令 $I_{1} = \frac{1}{2}\int_{-\pi}^{\pi}\frac{\sin mx}{5 - 4\cos x}\mathrm{d}x$ （事实上，被积函数的为奇函数， $I_{1} = 0$ ），则

$$
I + \mathrm{i} I _ {1} = \frac {1}{2} \int_ {- \pi} ^ {\pi} \frac {\mathrm{e} ^ {\mathrm{i} m x}}{5 - 4 \cos x} \mathrm{d} x
$$

设 $z = \mathrm{e}^{\mathrm{i}x},\mathrm{d}x = \frac{\mathrm{d}z}{\mathrm{i}z},\cos x = \frac{z^2 + 1}{2z}$ ，则

$$
\begin{array}{r l} I + \mathrm{i} I _ {1} & = \frac {1}{2} \int_ {| z | = 1} \frac {z ^ {m}}{5 - 4 \left(\frac {1 + z ^ {2}}{2 z}\right)} \frac {\mathrm{d} z}{\mathrm{i} z} = \\ & \frac {1}{2 \mathrm{i}} \int_ {| z | = 1} \frac {z ^ {m}}{5 z - 2 (1 + z ^ {2})} \mathrm{d} z \end{array}
$$

被积函数 $f(z) = \frac{z^m}{5z - 2(1 + z^2)}$ 在 $|z| = 1$ 内只有一个简单极点 $z = \frac{1}{2}$ ，并且

$$
\operatorname{Res} \left[ f (z), \frac {1}{2} \right] = \lim _ {z \rightarrow \frac {1}{2}} \frac {x ^ {m}}{\left[ 5 z - 2 (1 + z ^ {2}) \right] ^ {\prime}} = \frac {1}{3 \cdot 2 ^ {m}}
$$

故由留数定理

$$
I + \mathrm{i} I _ {1} = \frac {1}{2 \mathrm{i}} 2 \pi \mathrm{i} \frac {1}{3 (2 ^ {m})} = \frac {\pi}{3 (2 ^ {m})}
$$

再取实部便得

$$
I = \int_ {0} ^ {\pi} \frac {\cos m x}{5 - 4 \cos x} d x = \frac {\pi}{3 (2 ^ {m})}
$$

注1 在此题中，可以不引进积分 $I_{1}$ ，而只须将 $\cos mx = \frac{1}{2} \left(z^{m} + \frac{1}{z^{m}}\right)$ 代入后用留数定理计算积分值。

注2 用留数定理计算区间 $[0, 2\pi]$ 上实三角有理函数积分的方法是：令 $z = e^{i\pi}$ 利用欧拉公式，将它转化为沿闭路径 $|z| = 1$ 上的复积分，然后用留数定理计算之。对于不满足条件的实三角有理函数积分，可利用一些结论使其符合条件（如例5.15），或者直接用此方法去完成（见例5.17与例5.18）。

例5.17 计算积分 $I = \int_{0}^{\pi}\cot (x - a)\mathrm{d}x$ ，其中 $\operatorname {Im}(a) > 0.$ 

解 由于 $\cot (x - a) = \frac{\cos(x - a)}{\sin(x - a)} =$ 

$$
\mathrm{i} \frac {\mathrm{e} ^ {(x - a) \mathrm{i}} + \mathrm{e} ^ {- (x - a) \mathrm{i}}}{\mathrm{e} ^ {(x - a) \mathrm{i}} - \mathrm{e} ^ {- (x - a) \mathrm{i}}} =
$$

$$
\mathrm{i} \frac {\mathrm{e} ^ {2 (x - a) \mathrm{i}} + 1}{\mathrm{e} ^ {2 (x - a) \mathrm{i}} - 1}
$$

令 $z = \mathrm{e}^{2(x - a)\mathrm{i}} = \mathrm{e}^{2\mathrm{Im}(a)}\mathrm{e}^{2[x - \mathrm{Re}(a)]\mathrm{i}}$ ，则

$$
\mathrm{d} x = \frac {\mathrm{d} z}{2 \mathrm{i} z}, \quad \cot (x - a) = \mathrm{i} \frac {z + 1}{z - 1}
$$

并且当 $x$ 从0变到 $\pi$ 时， $z$ 绕圆周 $|z| = e^{2\ln (a)}$ 正向一周，从而

$$
I = \int_ {0} ^ {\pi} \cot (x - a) d x = \int_ {| z | = e ^ {2 i m (x)}} i \frac {z + 1}{z - 1} \frac {d z}{2 i z}
$$

注意到 $\operatorname{Im}(a) > 0$ ，被积函数 $\frac{z + 1}{2z(z - 1)}$ 在 $|z| = \mathrm{e}^{2\operatorname{Im}(a)}$ 内有二个简单极点0与1，故由留数定理

$$
I = 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {z + 1}{2 z (z - 1)}, 0 \right] + \operatorname{Res} \left[ \frac {z + 1}{2 z (z - 1)}, 1 \right] \right\} =
$$

$$
2 \pi \mathrm{i} \left\{\frac {- 1}{2} + 1 \right\} = \pi \mathrm{i}
$$

注 由 $\cot (x - a) = i\frac{e^{2xi} + e^{2ai}}{e^{2xi} - e^{2ai}}$ ，也可以令 $z = e^{2xi}$ ，这样便有

$$
\mathrm{d} x = \frac {\mathrm{d} z}{2 \mathrm{i} z}, \quad \cot (x - a) = \mathrm{i} \frac {z + \mathrm{e} ^ {2 a}}{z - \mathrm{e} ^ {2 a}}
$$

且当 $x$ 从0变到 $\pi$ 时， $z$ 绕圆周 $|z| = 1$ 正向一周。于是

$$
I = \int_ {c} ^ {a} \cot (x - a) d x = \int_ {| z | = 1} i \frac {z + e ^ {2 a i}}{z - e ^ {2 a i}} \frac {d z}{2 i z}
$$

注意到 $\operatorname{Im}(a) > 0$ ，被积函数 $\frac{z + e^{2\alpha i}}{2z(z - e^{2\alpha i})}$ 在 $|z| = 1$ 内部有简单极点 0 与 $e^{2\alpha i}$ ，故同样由留定理可得

$$
\begin{array}{r l} I & = 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {z + \mathrm{e} ^ {2 a i}}{2 z (z - \mathrm{e} ^ {2 a i})}, 0 \right] + \operatorname{Res} \left[ \frac {z + \mathrm{e} ^ {2 a i}}{2 z (z - \mathrm{e} ^ {2 a i})}, \mathrm{e} ^ {2 a i} \right] \right\} = \\ & 2 \pi \mathrm{i} \left\{- \frac {1}{2} + 1 \right\} = \pi \mathrm{i} \end{array}
$$

例5.18 计算积分 $I = \int_{0}^{x}\tan (\theta +\mathrm{i}a)\mathrm{d}\theta (a$ 为实数且 $a\neq 0)$ 

解 由于 $\tan (\theta +\mathrm{i}a) = \frac{\sin(\theta + \mathrm{i}a)}{\cos(\theta + \mathrm{i}a)} =$ 

$$
\frac {\mathrm{e} ^ {\mathrm{i} (\theta + \mathrm{i} a)} - \mathrm{e} ^ {- \mathrm{i} (\theta + \mathrm{i} a)}}{\mathrm{i} [ \mathrm{e} ^ {\mathrm{i} (\theta + \mathrm{i} a)} + \mathrm{e} ^ {- \mathrm{i} (\theta + \mathrm{i} a)} ]} =
$$

$$
\frac {\mathrm{e} ^ {2 \mathrm{i} (\theta + \mathrm{i} a)} - 1}{\mathrm{i} [ \mathrm{e} ^ {2 \mathrm{i} (\theta + \mathrm{i} a)} + 1 ]}
$$

令 $z = \mathrm{e}^{2\mathrm{i}(\theta +\mathrm{i}a)}$ ，则 $\mathrm{d}\theta = \frac{\mathrm{d}z}{2\mathrm{i}z},\tan (\theta +\mathrm{i}a) = \frac{z - 1}{\mathrm{i}(z + 1)}$ ，并且当 $\theta$ 从0变到 $\pi$ 时， $z$ 绕圆周 $|z| = \mathrm{e}^{-2a}$ 正向一周．于是

$$
I = \int_ {0} ^ {\pi} \tan (\theta + \mathrm{i} a) \mathrm{d} \theta = - \frac {1}{2} \int_ {| z | = e ^ {- 2 a}} \frac {z - 1}{z (z + 1)} \mathrm{d} z
$$

当 $a > 0$ 时，被积函数 $f(z) = \frac{z - 1}{z(z + 1)}$ 在 $|z| = \mathrm{e}^{-2a}$ 内只有一个简单极点 $z = 0$ ，故

$$
I = - \frac {1}{2} 2 \pi \mathrm{iRes} [ f (z), 0 ] = - \frac {1}{2} 2 \pi \mathrm{i} (- 1) = \pi \mathrm{i}
$$

当 $a < 0$ 时，被积函数 $f(z) = \frac{z - 1}{z(z + 1)}$ 在 $|z| = e^{-2a}$ 内有二个简单极点 $z = 0$ 与 $z = -1$ . 故

$$
\begin{array}{r l} I = & - \frac {1}{2} 2 \pi \mathrm{i} \{\operatorname{Res} [ f (z), 0 ] + \operatorname{Res} [ f (z), - 1 ] \} = \\ & - \frac {1}{2} 2 \pi \mathrm{i} \{- 1 + 2 \} = - \pi \mathrm{i} \end{array}
$$

总之

$I = \int_{0}^{\pi}\tan (\theta +\mathrm{i}a)\mathrm{d}\theta = \left\{ \begin{array}{ll}\pi \mathrm{i}, & \text{当} a > 0\text{时，}\\ -\pi \mathrm{i}, & \text{当} a <   0\text{时} \end{array} \right.$ 

例 5.19 计算积分 $I_{n}=\int_{0}^{+\infty}\frac{\mathrm{d}x}{(1+x^{2})^{n+1}}(n=0,1,2,\cdots)$ .

解 注意到被积函数是 $x$ 的偶函数

$$
I _ {n} = \int_ {0} ^ {+ \infty} \frac {\mathrm{d} x}{(1 + x ^ {2}) ^ {n + 1}} = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{d} x}{(1 + x ^ {2}) ^ {n + 1}}
$$

函数 $f(z) = \frac{1}{(1 + z^2)^{n + 1}}$ 在上半平面内只有 $(n + 1)$ 级极点i，而且

$$
\begin{array}{r l}\operatorname{Res} [ f (z), i ]&= \frac {1}{n !} \lim _ {z \rightarrow i} \frac {\mathrm{d} ^ {n}}{\mathrm{d} z ^ {n}} [ (z - i) ^ {n + 1} f (z) ] =\\&\frac {1}{n !} \lim _ {z \rightarrow i} \frac {\mathrm{d} ^ {n}}{\mathrm{d} z ^ {n}} \frac {1}{(z + i) ^ {n + 1}} =\\&\frac {1}{n !} \frac {(- 1) ^ {n} (n + 1) (n + 2) \cdots (2 n)}{(2 i) ^ {2 n + 1}} =\\&\frac {(2 n) !}{2 ^ {2 n + 1} (n !) ^ {2 i}}\end{array}
$$

由公式

$$
\begin{array}{r l} I _ {n} & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{d} x}{(1 + x ^ {2}) ^ {n + 1}} = \frac {1}{2} 2 \pi \mathrm{iRes} [ f (z), i ] = \\ & \left\{ \begin{array}{l l} \frac {\pi}{2}, & \text {当} n = 0 \\ \frac {\pi}{2} \frac {(2 n - 1) ! !}{(2 n) ! !}, & \text {当} n > 0 \end{array} \right. \end{array}
$$

注 若 $P(x)$ 与 $Q(x)$ 均为多项式, $Q(x)$ 的次数 $\geqslant 2 + P(x)$ 的次数, 并且 $Q(x) \neq 0$ , 则有公式

$$
\int_ {- \infty} ^ {+ \infty} \frac {P (x)}{Q (x)} \mathrm{d} x = 2 \pi \mathrm{i} \sum_ {\operatorname{Im} (a _ {k}) > 0} \operatorname{Res} \left[ \frac {P (z)}{Q (z)}, a _ {k} \right]
$$

其中 $a_{k}$ 为 $\frac{P(z)}{Q(z)}$ 在上半平面内的孤立奇点.

例5.20 计算积分 $I = \int_{0}^{+\infty}\frac{\sin^2x}{(x^2 + a^2)(x^2 + b^2)}\mathrm{d}x$ ，其中 $a>$ $0,b > 0,a\neq b.$ 

解 不难看出

$$
\begin{array}{r l} I = & \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {\frac {1}{2} (1 - \cos 2 x)}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x = \\ & \frac {1}{4} \left\{\int_ {- \infty} ^ {+ \infty} \frac {1}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x - \right. \\ & \left. \int_ {- \infty} ^ {+ \infty} \frac {\cos 2 x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x \right\} \end{array}
$$

括号内的积分都是熟悉的积分类型,可以用留数定理计算.

$$
\begin{array}{l} \int_ {- \infty} ^ {+ \infty} \frac {1}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x = \\ 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {1}{(z ^ {2} + a ^ {2}) (z ^ {2} + b ^ {2})}, a \mathrm{i} \right] + \right. \\ \operatorname{Res} \left[ \frac {1}{(z ^ {2} + a ^ {2}) (z ^ {2} + b ^ {2})}, b \mathrm{i} \right] = \\ 2 \pi \mathrm{i} \left\{\frac {1}{2 a \mathrm{i} (b ^ {2} - a ^ {2})} + \frac {1}{2 b \mathrm{i} (a ^ {2} - b ^ {2})} \right\} = \frac {\pi}{a b (a + b)}; \\ \int_ {- \infty} ^ {+ \infty} \frac {\cos 2 x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x = \\ \operatorname{Re} \left\{\int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {2 i x}}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x \right\} = \\ \operatorname{Re} \left\{2 \pi \mathrm{i} \left| \operatorname{Res} \left[ \frac {\mathrm{e} ^ {2 i x}}{(z ^ {2} + a ^ {2}) (z ^ {2} + b ^ {2})}, a \mathrm{i} \right] + \right. \right. \\ \left. \operatorname{Res} \left[ \frac {\mathrm{e} ^ {2 i x}}{(z ^ {2} + a ^ {2}) (z ^ {2} + b ^ {2})}, b \mathrm{i} \right]\right) = \\ \operatorname{Re} \left\{2 \pi \mathrm{i} \left(\frac {\mathrm{e} ^ {- 2 a}}{2 a \mathrm{i} (b ^ {2} - a ^ {2})} + \frac {\mathrm{e} ^ {- 2 b}}{2 b \mathrm{i} (a ^ {2} - b ^ {2})}\right) \right\} = \\ \end{array}
$$

$$
\frac {\pi (a \mathrm{e} ^ {- 2 b} - b \mathrm{e} ^ {- 2 a})}{a b (a ^ {2} - b ^ {2})}
$$

故

$$
\begin{array}{r l} I & = \int_ {0} ^ {- \infty} \frac {\sin^ {2} x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x = \\ & \frac {1}{4} \left\{\frac {\pi}{a b (a + b)} - \frac {\pi (a e ^ {- 2 b} - b e ^ {- 2 a})}{a b (a ^ {2} - b ^ {2})} \right\} = \\ & \frac {\pi}{4 a b (a + b)} \left(1 - \frac {a e ^ {- 2 b} - b e ^ {- 2 a}}{a - b}\right) \end{array}
$$

注 若 $\alpha > 0, P(x)$ 与 $Q(x)$ 均为多项式， $Q(x)$ 的次数 $\geqslant 1 + P(x)$ 的次数，并且 $Q(x) \neq 0$ ，则有公式

$$
\int_ {- \infty} ^ {+ \infty} \frac {P (x)}{Q (x)} \mathrm{e} ^ {\mathrm{i} a x} \mathrm{d} x = 2 \pi \mathrm{i} \sum_ {\operatorname{Im} \left(a _ {k}\right) > 0} \operatorname{Res} \left[ \frac {P (z)}{Q (z)} \mathrm{e} ^ {\mathrm{i} a z}, a _ {k} \right]
$$

其中 $a_{k}$ 为 $\frac{P(z)}{Q(z)}\mathrm{e}^{\mathrm{i}z z}$ 在上半平面内的孤立奇点.

例5.21 设 $0 < a < 1$ ，求 $I = \int_{-\infty}^{+\infty} \frac{\mathrm{e}^{ax}}{1 + \mathrm{e}^x} \mathrm{d}x$ .

【分析】利用留数定理计算实积分, 是一个有效的方法, 特别当被积函数的原函数不易求出时更显得有用. 其要点是作适当的辅助积分路径将它化为沿闭路径的积分, 然后考察辅助路径上函数的积分.

解 首先广义积分 $\int_{-\infty}^{+\infty} \frac{e^{ax}}{1 + e^x} dx$ 是存在的。事实上，对于 $\int_{0}^{+\infty} \frac{e^{ax}}{1 + e^x} dx$ ，因为 $0 \leqslant \frac{e^{ax}}{1 + e^x} \leqslant e^{ax} e^{-x} = e^{(a - 1)x}$ ，且 $0 < a < 1$ ， $\int_{0}^{+\infty} e^{(a - 1)x} dx = \frac{1}{1 - a}$ 收敛，所以由广义积分的比较审敛原理可知 $\int_{0}^{+\infty} \frac{e^{ax}}{1 + e^x} dx$ 收敛。对于 $\int_{-\infty}^{0} \frac{e^{ax}}{1 + e^x} dx$ ，因为 $0 \leqslant \frac{e^{ax}}{1 + e^x} \leqslant e^{ax}$ 且 $0 < a < 1$ ， $\int_{-\infty}^{0} e^{ax} dx = \frac{1}{a}$ 收敛。同样由广义积分的比较审敛原理可知 $\int_{-\infty}^{0} \frac{e^{ax}}{1 + e^x} dx$ 收敛。故 $\int_{-\infty}^{-\infty} \frac{e^{ax}}{1 + e^x} dx = \int_{-\infty}^{0} \frac{e^{ax}}{1 + e^x} dx +$ 

$\int_0^{+\infty}\frac{\mathrm{e}^{ax}}{1 + \mathrm{e}^x}\mathrm{d}x$ 收敛.于是

$$
\begin{array}{r l}I&= \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {a x}}{1 + \mathrm{e} ^ {x}} \mathrm{d} x =\\&\lim _ {R \rightarrow + \infty} \int_ {- R} ^ {+ R} \frac {\mathrm{e} ^ {a x}}{1 + \mathrm{e} ^ {x}} \mathrm{d} x = \lim _ {R \rightarrow + \infty} \int_ {A B} \frac {\mathrm{e} ^ {a x}}{1 + \mathrm{e} ^ {x}} \mathrm{d} x\end{array}
$$

其中 $AB$ 是实轴上从 $-R$ 到 $R$ 的线段或区间 $[-R, R]$ .

令 $f(z) = \frac{\mathrm{e}^{az}}{1 + \mathrm{e}^z}$ , 考察函数 $f(z)$ 沿如图3(a)所示矩形ABEF边界 $\Gamma$ 的积分 $\int_{\Gamma} f(z) \mathrm{d}z$ . $f(z)$ 在 $\Gamma$ 内仅有一个简单极点 $z = \pi i$ , 由留数定理

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/21b5fc3d1413ee4396aadab7e4f4827f8aa04ec85c8503b9106a5a0c5f810823.jpg)



图 3(a)


$$
\int_ {\Gamma} f (z) \mathrm{d} z = 2 \pi \mathrm{iRes} [ f (z), \pi \mathrm{i} ] = 2 \pi \mathrm{i} \frac {\mathrm{e} ^ {a x}}{(1 + \mathrm{e} ^ {x}) ^ {t}} \Bigg | _ {x = \pi \mathrm{i}} = - 2 \pi \mathrm{i} \mathrm{e} ^ {a \pi \mathrm{i}}
$$

于是

$$
\begin{array}{r l} & \int_ {A B} f (z) \mathrm{d} z + \int_ {B E} f (z) \mathrm{d} z + \\ & \int_ {E F} f (z) \mathrm{d} z + \int_ {F A} f (z) \mathrm{d} z = - 2 \pi \mathrm{i} \mathrm{e} ^ {a \pi \mathrm{i}} \end{array}\tag{1}
$$

下面分别考察辅助路径上函数 $f(z)$ 的积分.

$$
\begin{array}{r l}&{\int_ {E F} f (z) \mathrm{d} z = \int_ {+ R} ^ {- R} \frac {\mathrm{e} ^ {a (x + 2 \pi i)}}{1 + \mathrm{e} ^ {x + 2 \pi i}} \mathrm{d} x =}\\&{\qquad - \mathrm{e} ^ {2 a \pi i} \int_ {- R} ^ {+ R} \frac {\mathrm{e} ^ {a x}}{1 + \mathrm{e} ^ {x}} \mathrm{d} x}\\&{\left| \int_ {B E} f (z) \mathrm{d} z \right| = \left| \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {a (R + i y)}}{1 + \mathrm{e} ^ {R + i y}} \mathrm{id} y \right| \leqslant}\\&{\qquad \int_ {0} ^ {2 \pi} \frac {| \mathrm{e} ^ {a (R + i y)} |}{| 1 + \mathrm{e} ^ {R + i y} |} \mathrm{d} y \leqslant}\\&{\qquad \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {a R}}{\mathrm{e} ^ {R} - 1} \mathrm{d} y =}\\&{\qquad \frac {2 \pi \mathrm{e} ^ {a R}}{\mathrm{e} ^ {R} - 1} \frac {R \rightarrow + \infty}{\text {因} 0 <   a <   1} 0}\end{array}
$$

这里常用复积分计算公式与三角不等式，同样

$$
\begin{array}{r l} \left| \int_ {F A} f (z) \mathrm{d} z \right| & = \left| \int_ {2 \pi} ^ {0} \frac {\mathrm{e} ^ {a (- R + \mathrm{i} y)}}{1 + \mathrm{e} ^ {- R + \mathrm{i} y}} \mathrm{id} y \right| \\ & \leqslant \\ & \int_ {0} ^ {2 \pi} \frac {| \mathrm{e} ^ {a (- R + \mathrm{i} y)} |}{| 1 + \mathrm{e} ^ {- R + \mathrm{i} y} |} \mathrm{d} y \\ & \leqslant \\ & \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {- a R}}{1 - \mathrm{e} ^ {- R}} \mathrm{d} y = \\ & \frac {2 \pi \mathrm{e} ^ {- a R}}{1 - \mathrm{e} ^ {- R}} \xrightarrow [ (a > 0) ]{R \to + \infty} 0 \end{array}
$$

在式(1)的两端令 $R \to +\infty$ ，即得

$$
\int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {a x}}{1 + \mathrm{e} ^ {x}} \mathrm{d} x + 0 - \mathrm{e} ^ {2 a \pi i} \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {a x}}{1 + \mathrm{e} ^ {x}} \mathrm{d} x + 0 = - 2 \pi \mathrm{i} \mathrm{e} ^ {a \pi i}
$$

故

$$
\begin{array}{r l} I & = \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {a x}}{1 + \mathrm{e} ^ {x}} \mathrm{d} x = \frac {- 2 \pi \mathrm{i} \mathrm{e} ^ {a \pi i}}{1 - \mathrm{e} ^ {2 \pi a i}} = \\ & \pi \frac {2 \mathrm{i}}{\mathrm{e} ^ {a \pi i} - \mathrm{e} ^ {- a \pi i}} = \frac {\pi}{\sin a \pi} \end{array}
$$

例5.22 试求函数 $f(z) = \frac{\mathrm{e}^{az}}{z^2}$ 沿直线 $z = \beta + \mathrm{i}y (-\infty < y < +\infty)$ 的积分 $\int_{\beta - i\infty}^{\beta + i\infty} \frac{\mathrm{e}^{az}}{z^2} \, \mathrm{d}z$ ，其中 $\alpha > 0, \beta > 0$ .

解 在直线 $z = \beta + \mathrm{i}y (-\infty < y < +\infty)$ 上， $|f(\beta + \mathrm{i}y)| = \frac{\mathrm{e}^{\alpha\beta}}{\beta^2 + y^2}, \int_{-\infty}^{+\infty} |f(\beta + \mathrm{i}y)| \, \mathrm{d}y$ 收敛，所以积分 $\int_{\beta - \mathrm{i}\infty}^{\beta + \mathrm{i}\infty} f(z) \, \mathrm{d}z$ 是存在的，并且

$$
\begin{array}{r l}\int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} f (z) \mathrm{d} z&= \lim _ {R \rightarrow + \infty} \int_ {\beta - \mathrm{i} R} ^ {\beta + \mathrm{i} R} f (z) \mathrm{d} z =\\&\quad \lim _ {R \rightarrow + \infty} \int_ {A B} f (z) \mathrm{d} z\end{array}
$$

其中 $AB$ 为复平面内从 $\beta -\mathrm{i}R$ 到 $\beta +\mathrm{i}R$ 的线段.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/1e36b784fbcbcd5c44d3cb55ff6594f8a396eea17e11e889772c181f0ed09980.jpg)



图 3(b)


考虑函数 $f(z)$ 沿长方形： $-R\leqslant x\leqslant \beta , - R\leqslant y\leqslant R$ 周界（见图3(b))的积分．因 $f(z)$ 在其内仅有一个二级极点 $z = 0$ 而且

$$
\operatorname{Res} [ f (z), 0 ] = \lim _ {z \rightarrow 0} (z ^ {2} f (z)) ^ {\prime} = \lim _ {z \rightarrow 0} \alpha \mathrm{e} ^ {z z} = a
$$

所以由留数定理

$$
\int_ {A B} f (z) \mathrm{d} z + \int_ {B E} f (z) \mathrm{d} z + \int_ {E F} f (z) \mathrm{d} z + \int_ {F A} f (z) \mathrm{d} z = 2 \pi \mathrm{i} a\tag{1}
$$

下面分别考察辅助路径上函数 $f(z)$ 的积分，

$$
\left| \int_ {B E} f (z) \mathrm{d} z \right| = \left| \int_ {\beta} ^ {- R} \frac {\mathrm{e} ^ {\alpha (x + R i)}}{(x + R i) ^ {2}} \mathrm{d} x \right| \leqslant \int_ {- R} ^ {\beta} \frac {\mathrm{e} ^ {\alpha x}}{x ^ {2} + R ^ {2}} \mathrm{d} x \leqslant
$$

$$
\begin{array}{r l} & {\int_ {- R} ^ {\beta} \frac {\mathrm{e} ^ {\alpha \beta}}{R ^ {2}} \mathrm{d} x = \frac {\mathrm{e} ^ {\alpha \beta} (\beta + R)}{R ^ {2}} \xrightarrow {R \to + \infty} 0} \\ & {\Big | \int_ {F A} f (z) \mathrm{d} z \Big | = \Big | \int_ {- R} ^ {\beta} \frac {\mathrm{e} ^ {\alpha (x - R \mathrm{i})}}{(x - R \mathrm{i}) ^ {2}} \mathrm{d} x \Big | \leqslant} \\ & {\int_ {- R} ^ {\beta} \frac {\mathrm{e} ^ {\alpha x}}{x ^ {2} + R ^ {2}} \mathrm{d} x \xrightarrow {\text {同上}} 0 (R \to + \infty)} \end{array}
$$

这里用到复积分计算公式与积分不等式．同样

$$
\begin{array}{r l} \left| \int_ {E F} f (z) \mathrm{d} z \right| & = \left| \int_ {R} ^ {- R} \frac {\mathrm{e} ^ {\alpha (- R + \mathrm{i} y)}}{(- R + \mathrm{i} y) ^ {2}} \mathrm{id} y \right| \leqslant \\ & \int_ {- R} ^ {R} \frac {\mathrm{e} ^ {- \alpha R}}{R ^ {2} + y ^ {2}} \mathrm{d} y \leqslant \frac {2 R \mathrm{e} ^ {- \alpha R}}{R ^ {2}} \xrightarrow [ (\alpha > 0) ]{R \to + \infty} 0 \end{array}
$$

在(1)式的两端令 $R \to +\infty$ ，即得

$$
\int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} \frac {\mathrm{e} ^ {\alpha z}}{z ^ {2}} \mathrm{d} z = 2 \pi \mathrm{i} \alpha
$$

例5.23 已知 $\int_0^{+\infty}\mathrm{e}^{-x^2}\mathrm{d}x = \frac{\sqrt{\pi}}{2}$ ，证明当 $0\leqslant \alpha \leqslant \frac{\pi}{4}$ 时

$$
\begin{array}{l} \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- x ^ {2} \cos 2 \alpha} \cos (x ^ {2} \sin 2 \alpha) \mathrm{d} x = \\ \frac {\sqrt {\pi}}{2} \cos \alpha \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/dab5be1967421dff6dad19a2ad839bd7c338ffc4d3b5a1069c0c488f0bbc4ff6.jpg)



图 3(c)


证 考察函数 $f(z) = \mathrm{e}^{-x^2}$ 沿如图3(c)扇形边界路径 $\Gamma$ 的积分．由积分基本定理

$$
\int_ {[ 0, R ]} \mathrm{e} ^ {- x ^ {2}} \mathrm{d} z + \int_ {\Gamma_ {R}} \mathrm{e} ^ {- x ^ {2}} \mathrm{d} z + \int_ {C _ {\alpha}} \mathrm{e} ^ {- x ^ {2}} \mathrm{d} z = 0\tag{1}
$$

而

$$
\int_ {[ 0, R ]} \mathrm{e} ^ {- x ^ {2}} \mathrm{d} x = \int_ {0} ^ {R} \mathrm{e} ^ {- x ^ {2}} \mathrm{d} x \xrightarrow {R \to + \infty} \frac {\sqrt {\pi}}{2}.
$$

而 $\Gamma_{R}$ 上， $z = Re^{i\theta}(0 \leqslant \theta \leqslant \alpha)$ . 由复积分计算公式与积分不等式

$$
\begin{array}{r l} {\left| \int_ {P _ {R}} \mathrm{e} ^ {- z ^ {2}} \mathrm{d} z \right| =} & {\left| \int_ {0} ^ {\alpha} \mathrm{e} ^ {- R ^ {2} e ^ {2 \theta i}} R \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta \right| \leqslant} \\ & {\int_ {0} ^ {\alpha} \mathrm{e} ^ {- R ^ {2} \cos 2 \theta} R \mathrm{d} \theta \leqslant} \\ & {\int_ {0} ^ {\frac {\pi}{4}} \mathrm{e} ^ {- R ^ {2} \cos 2 \theta} R \mathrm{d} \theta (\text {令} 2 \theta = \frac {\pi}{2} - t) =} \\ & {\frac {R}{2} \int_ {0} ^ {\frac {\pi}{2}} \mathrm{e} ^ {- R ^ {2} \sin t} \mathrm{d} t (\text {因} \sin t \geqslant \frac {2}{\pi} t) \leqslant} \\ & {\frac {R}{2} \int_ {0} ^ {\frac {\pi}{2}} \mathrm{e} ^ {- R ^ {2} \frac {2}{\pi} t} \mathrm{d} t =} \\ & {\frac {\pi}{4 R} (1 - \mathrm{e} ^ {- R ^ {2}}) \xrightarrow {R \to +   \infty} 0} \end{array}
$$

在 $C_{\bullet}$ 上， $z = r\mathrm{e}^{\mathrm{i}\alpha}(0 \leqslant r \leqslant R)$ . 由复积分计算公式

$$
\int_ {C _ {a}} \mathrm{e} ^ {- x ^ {2}} \mathrm{d} x = \mathrm{e} ^ {\mathrm{i} a} \int_ {R} ^ {0} \mathrm{e} ^ {- r ^ {2} (\cos 2 a + \mathrm{i} \sin 2 a)} \mathrm{d} r
$$

于是，在式(1)两端令 $R \to +\infty$ 即得

$$
\frac {\sqrt {\pi}}{2} - \mathrm{e} ^ {\mathrm{i} \alpha} \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- r ^ {2} (\cos 2 \alpha + \mathrm{i} \sin 2 \alpha)} \mathrm{d} r = 0
$$

或

$$
\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- x ^ {2} (\cos 2 a + \mathrm{i} \sin 2 a)} \mathrm{d} x = \frac {\sqrt {\pi}}{2} \mathrm{e} ^ {- \mathrm{i} a}\tag{2}
$$

在式(2)两边取实部便有

$$
\int_ {0} ^ {+ \infty} e ^ {- x ^ {2} \cos 2 a} \cos (x ^ {2} \sin 2 \alpha) d x = \frac {\sqrt {\pi}}{2} \cos \alpha
$$

注 若在式(2)两边取虚部,即有

$$
\int_ {0} ^ {+ \infty} e ^ {- x ^ {2} \cos 2 \alpha} \sin (x ^ {2} \sin 2 \alpha) d x = \frac {\sqrt {\pi}}{2} \sin \alpha
$$

特别地，令 $\alpha = \frac{\pi}{4}$ ，则有

$$
\int_ {0} ^ {+ \infty} \cos x ^ {2} \mathrm{d} x = \int_ {0} ^ {+ \infty} \sin x ^ {2} \mathrm{d} x = \frac {\sqrt {\pi}}{2 \sqrt {2}}
$$

例5.24 计算积分 $\int_0^{+\infty} \frac{x^{2p} - x^{2q}}{1 - x^{2r}} \mathrm{d}r$ ，其中 $p, q, r$ 为非负整数，且 $p < r, q < r$ .

解 设 $f(z) = \frac{z^{2p} - z^{2q}}{1 - z^{2r}}$ ，则

$$
z _ {k} = \mathrm{e} ^ {\frac {k \pi}{r}} \quad (k = 1, 2, \dots , r - 1, r + 1, \dots , 2 r - 1)
$$

为函数 $f(z)$ 的简单极点，因为 $f(z)$ 在分子与分母有公因子 $1 - z^2$ ，所以 $z = \pm 1$ 不是 $f(z)$ 的极点。若 $p - q$ 和 $r$ 不互质，则上述形如 $\mathrm{e}^{\frac{|z|}{r}}$ 的某些极点不是 $f(z)$ 的极点（事实上为可去奇点，这些点处留数为零，不影响结果。我们不妨把它们都看作简单极点，留数的计算公式对它们也适合（参见例5.9(3)中的注））。所有这些简单极点中，只有

$$
z _ {1} = \mathrm{e} ^ {\frac {k n}{r}} (k = 1, 2, \dots , r - 1)
$$

位于上半平面 $I_{m}(z) > 0$ 内，所以由公式(见例5.19)

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {x ^ {2 p} - x ^ {2 q}}{1 - z ^ {2 r}} \mathrm{d} x & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x ^ {2 p} - x ^ {2 q}}{1 - x ^ {2 r}} \mathrm{d} x = \\ & \frac {1}{2} \cdot 2 \pi \mathrm{i} \sum_ {k = 1} ^ {r - 1} \operatorname{Res} [ f (z), z _ {k} ] = \\ & \pi \mathrm{i} \sum_ {k = 1} ^ {r - 1} \frac {z ^ {2 p} - z ^ {2 q}}{(1 - z ^ {2 r}) ^ {\prime}} \Bigg | _ {z = z _ {k}} = \\ & \pi \mathrm{i} \sum_ {k = 1} ^ {r - 1} \frac {1}{2 r} \left[ \mathrm{e} ^ {(2 q + 1) \frac {k \pi}{r}} - \mathrm{e} ^ {(2 p + 1) \frac {k \pi}{r}} \right] = \\ & \frac {\pi}{2 r} \left[ \cot \left(\frac {2 p + 1}{2 r} \pi\right) - \cot \left(\frac {2 q + 1}{2 r} \pi\right) \right] \end{array}
$$

特别地，当 $r = 2n, q = p + n, (p < n, n$ 为自然数）时

$$
\int_ {0} ^ {+ \infty} \frac {x ^ {2 p}}{1 + x ^ {2 n}} \mathrm{d} x =
$$

$$
\frac {\pi}{4 n} \left[ \cot \left(\frac {2 p + 1}{4 n} \pi\right) - \cot \left(\frac {2 p + 2 n + 1}{4 n} \pi\right) \right] =
$$

$$
\frac {\pi}{2 n \sin \left(\frac {2 p + 1}{2 n} \pi\right)}
$$

例5.25 设 $\varphi(z)$ 在简单闭曲线 $C$ 所围成的闭区域 $\overline{D} = D + C$ 上解析，函数 $f(z)$ 满足条件：

(i) $f(z)$ 在区域 D 内除可能有的有限个极点 $b_{1}, b_{2}, \cdots, b_{k}$ 外是解析的，极点 $b_{j}$ 的极为 $m_{j}(j = 1, 2, \cdots, k)$ ;

(ii) $f(z)$ 在 C 上解析且不为零，在 D 内有有限个零点 $a_{1}, a_{2}, \cdots, a_{m}$ ，零点 $a_{j}$ 的极为 $n_{j} (j = 1, 2, \cdots, m)$ 。试证明

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \varphi (z) \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = \sum_ {j = 1} ^ {m} n _ {j} \varphi (a _ {j}) - \sum_ {j + 1} ^ {k} m _ {j} \varphi (b _ {j})
$$

【分析】易知被积函数 $\varphi(z)\frac{f'(z)}{f(z)}$ 在 C 内有孤立奇点: $a_{j}$ $(j=1,2,\cdots,m)$ , $b_{j}(j=1,2,\cdots,k)$ . 利用计算留数的一般方法可求出这些孤立奇点处的留数, 然后用留数定理证明结论.

证 由 $\varphi(z)$ 在 $a_{j}$ 点解析以及点 $a_{j}$ 为 $f(z)$ 的 $n_{j}$ 级零点可知，在 $a_{j}$ 的邻域内

$$
\begin{array}{r l} \varphi (z) & = \varphi (a _ {j}) + \varphi^ {\prime} (a _ {j}) (z - a _ {j}) + \frac {\varphi^ {\prime} (a _ {j})}{2 !} (z - a _ {j}) ^ {2} + \dots = \\ & \varphi (a _ {j}) + (z - a _ {j}) h (z) \\ & f (z) = (z - a _ {j}) ^ {n _ {j}} \psi (z) \end{array}
$$

其中 $h(z)$ 与 $\psi (z)$ 在 $a_{j}$ 的邻域内解析，且 $\psi (a_j)\neq 0$ 

于是在 $a_{j}$ 的去心邻域内

$$
\begin{array}{r l} \varphi (z) \frac {f ^ {\prime} (z)}{f (z)} & = \frac {n _ {j} \varphi (z)}{z - a _ {j}} + \frac {\varphi (z) \psi^ {\prime} (z)}{\psi (z)} = \\ & \frac {n _ {j} \varphi (a _ {j})}{z - a _ {j}} + \left\{n _ {j} h (z) + \frac {\varphi (z) \psi^ {\prime} (z)}{\psi (z)} \right\} \end{array}\tag{1}
$$

注意到 $\psi(a_j) \neq 0$ ，利用例1.14的结论可知在 $a_j$ 的邻域内 $\psi(z) \neq 0$ ，从而在此邻域内 $n_j h(z) + \frac{\varphi(z)\psi'(z)}{\psi(z)}$ 解析进而可用 $(z - a_j)$ 的幂级数(泰勒级数)表示, 那么由式(1), 在 $a_{j}$ 的去心邻域内 $\varphi(z)\frac{f'(z)}{f(z)}$ 的罗朗展式中负幂项仅有一项 $\frac{n_j\varphi(a_j)}{z - a_j}$ (但这不能说明 $a_{j}$ 为函数 $\varphi(z)\frac{f'(z)}{f(z)}$ 的一级极点, 因为 $\varphi(a_{j})$ 可以为零), 其系数 $n_j\varphi(a_j)$ 就是所求的留数:

$$
\operatorname{Res} \left[ \varphi (z) \frac {f ^ {\prime} (z)}{f (z)}, a _ {j} \right] = n _ {j} \varphi (a _ {j}) \quad (j = 1, 2, \dots , m)
$$

同样，由 $\varphi(z)$ 在 $b_{j}$ 点解析以及 $b_{j}$ 为 $f(z)$ 的 $m_{j}$ 级极点可知，在 $b_{j}$ 的邻域内

$$
\begin{array}{r l} \varphi (z) & = \varphi (b _ {j}) + \varphi^ {\prime} (b _ {j}) (z - b _ {j}) + \frac {\varphi^ {\prime \prime} (b _ {j})}{2 !} (z - b _ {j}) ^ {2} + \dots = \\ & \varphi (b _ {j}) + (z - b _ {j}) g (z) \end{array}
$$

在 $b_{j}$ 的去心邻域内 $f(z) = \frac{R(z)}{(z - b_j)^{m_j}}$ 

其中 $g(z)$ 与 $R(z)$ 在 $b_{j}$ 的邻域内解析，且 $R(b_{j}) \neq 0$ .

于是在 $b_{j}$ 的去心邻域内

$$
\begin{array}{r l} \varphi (z) \frac {f ^ {\prime} (z)}{f (z)} & = \frac {- m _ {i} \varphi (z)}{z - b _ {j}} + \frac {\varphi (z) R ^ {\prime} (z)}{R (z)} = \\ & \frac {- m _ {j} \varphi (b _ {j})}{z - b _ {j}} + \left\{- m _ {j} g (z) + \frac {\varphi (z) R ^ {\prime} (z)}{R (z)} \right\} \end{array}\tag{2}
$$

注意到 $R(b_{j}) \neq 0$ ，利用例1.14的结论可知在 $b_{j}$ 的邻域内 $R(z) \neq 0$ 。从而在此邻域内 $-m_{j} g(z) + \frac{\varphi(z) R'(z)}{R(z)}$ 解析进而可用 $(z - b_{j})$ 的幂级数（泰勒级数）表示，那么由(2)式，在 $b_{j}$ 的去心邻域内 $\varphi(z) \frac{f'(z)}{f(z)}$ 的罗朗展式中负幂项仅有一项 $\frac{-m_{j} \varphi(b_{j})}{z - b_{j}}$ （但 $b_{j}$ 不一定是此函数的一级极点，因为 $\varphi(b_{j})$ 可以为零），其系数 $-m_{j} \varphi(b_{j})$ 就是所求的留数

$$
\operatorname{Res} \left[ \varphi (z) \frac {f ^ {\prime} (z)}{f (z)}, b _ {j} \right] = - m _ {j} \varphi (b _ {j}) \quad (j = 1, 2, \dots , k)
$$

所以，由留数定理

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {C} \varphi (z) \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z & = \sum_ {j = 1} ^ {m} \operatorname{Res} \left[ \varphi (z) \frac {f ^ {\prime} (z)}{f (z)}, a _ {j} \right] + \\ & \quad \sum_ {j = 1} ^ {k} \operatorname{Res} \left[ \varphi (z) \frac {f ^ {\prime} (z)}{f (z)}, b _ {j} \right] = \\ & \quad \sum_ {j = 1} ^ {m} n _ {j} \varphi (a _ {j}) - \sum_ {j = 1} ^ {k} m _ {j} \varphi (b _ {j}) \end{array}
$$

注 若在此题中令 $\varphi(z) = 1$ ，则有公式

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = N (f, C) - P (f, C)
$$

其中 $N(f, C)$ 与 $P(f, C)$ 分别表示 $f(z)$ 在 $C$ 内部的零点与极点的个数。在计算零点与极点的个数时， $n$ 级的零点或极点算作 $n$ 个零点或极点。

## 二、习题五

1. 设(i) $f_{1}(z)$ 与 $f_{2}(z)$ 在区域 $D$ 内解析；(ii) $D$ 内有收敛于 $a \in D$ 的点列 $\{z_{n}\} (z_{n} \neq a)$ 使 $f_{1}(z_{n}) = f_{2}(z_{n}) (n = 1, 2, 3, \cdots)$ ，证明 $f_{1}(z)$ 与 $f_{2}(z)$ 在 $D$ 内恒相等（解析函数惟一性定理）.

2. 下列函数有些什么奇点？如果是极点，指出它的级：

(1) $\frac{z - 2}{z(z^2 + 4)^2}$ ; (2) $\frac{1}{\mathrm{e}^z - 1} - \frac{1}{z}$ ; (3) $\frac{1}{\sin z - \sin a}$ . 

3. 设 $f(z)$ 在复平面内处处解析，试证

$$
g (z) = \left\{ \begin{array}{l l} \frac {f (z) - f (0)}{z}, & \text {当} z \neq 0 \\ f ^ {\prime} (0), & \text {当} z = 0 \end{array} \right.
$$

也在复平面内处处解析。

4. 设 $f(z)$ 在单位圆 $|z| < 1$ 内解析, 如果原点是函数 $f(z)$ 的 $m$ 级零点, 并且 $|f(z)| < 1 (|z| < 1)$ , 证明在 $|z| < 1$ 内恒有 $|f(z)| \leqslant |z|^m$ (Schwarz 引理).

5. 表达式

$$
\begin{array}{r l} \{f (z), z \} & = \frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} - \frac {3}{2} \left(\frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)}\right) ^ {2} = \\ & \left(\frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)}\right) ^ {\prime} - \frac {1}{2} \left(\frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)}\right) ^ {2} \end{array}
$$

称为 $f(z)$ 的 Schwarz 导数。若 $f(z)$ 具有一个 $m$ 级的零点（或极点） $z_0$ 。其中 $m > 1$ ，试求 $\{f(z), z\}$ 的引朗展式中负幂项 $(z - z_0)^{-2}$ 前的系数 $c_{-2}$ 。

6. 设幂级数 $\sum_{n=0}^{\infty} a_n z^n$ 所表示的和函数 $f(z)$ 在其收敛圆周上只有惟一的奇点 $z_0$ , 而且是极点, 试证明

$$
\lim _ {n \rightarrow \infty} \frac {a _ {n}}{a _ {n + 1}} = z _ {0}
$$

7. 若函数 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在其收敛圆周 $|z| = 1$ 上只有两个简单极点 $z_1$ 与 $z_2$ (没有其它奇点)，试证明系数数列 $\{a_n\}$ 有界。

8. 求下列函数在所有孤立奇点处的留数：

(1) $\mathrm{e}^{x^2 +\frac{1}{x^2}};$ (2) $\mathrm{e}^{\frac{1}{1 - z}};$ 

(3) $z^3 \cos \frac{1}{z - 2}$ ; (4) $\sin \frac{z}{z + 1}$ . 

9. 若 $\varphi(z)$ 在 $a$ 点解析, $f(z)$ 以 $a$ 为 $k$ 级极点, 并且在 $a$ 的去心邻域内有罗朗展式

$f(z) = \frac{c_{-k}}{(z - a)^k} +\dots +\frac{c_{-1}}{(z - a)} +c_0 + c_1(z - a) + \dots$ 试求 $\operatorname {Res}[\varphi (z)f(z),a]$ 

10. 设 $f(z)$ 以 $a$ 为简单极点，且在 $a$ 处的留数等于 $c_{-1}$ ，证明： $\lim_{z \to a} \frac{|f'(z)|}{1 + |f(z)|^2} = \frac{1}{|c_{-1}|}$ .

11. 若 $n$ 为自然数, 函数 $\frac{z^n e^{\frac{1}{z}}}{1 + z}$ 在 $z = 0$ 与 $z = \infty$ 处的留数各为 $A$ 与 $B$ , 试证

$$
A = (- 1) ^ {n + 1} \frac {1}{\mathrm{e}} + \frac {1}{n !} - \frac {1}{(n - 1) !} + \dots + (- 1) ^ {n} \frac {1}{2 !}
$$

$$
A + B + (- 1) ^ {n} \frac {1}{\mathrm{e}} = 0
$$

12. 若 $f(z)$ 在复平面内处处解析，而且 $\left|f(z)\right| \leqslant M$ （常数），试证明

(i) $\operatorname{Rcs}\left[\frac{f(z)}{(z - a)(z - b)}, \infty\right] = 0$ (其中 $a, b$ 是任意给定的两个复数);

(ii) 根据(i) 推出 $f(a) = f(b)$ (刘维尔定理).

13. 计算下列有理函数的积分.

(1) $\int_{z - 1! = \sqrt{3}}\frac{z}{(z^2 - 1)^2(z^2 + 1)}\mathrm{d}z;$ 

(2) $\int_{|z| = \frac{3}{2}}\frac{1}{z^n - 1}\mathrm{d}z$ （ $n$ 为自然数）；

(3) $\int_{|z|=2} \frac{1}{(z-3)(z^5-1)} dz$ ; 

(4) $\int_{|z|=2} \frac{1}{(z+i)^{10}(z-1)(z-3)} dz.$ 

14. 设 $C$ 为正向圆周: $|z| = r$ , 其中 $n < r^3 < n + 1, n$ 为自然数, 计算积分

$$
\int_ {C} \frac {z ^ {2}}{\mathrm{e} ^ {2 \pi i z ^ {3}} - 1} \mathrm{d} z.
$$

15. 若 $f(z)$ 与 $g(z)$ 在 $|z| \leqslant R$ 上都解析， $g(z)$ 除了在 $|z| < R$ 内以 $a_{1}, a_{2}, \cdots, a_{n}$ 为简单零点外在 $|z| \leqslant R$ 上处处不为零而且 $g(0) \neq 0$ ，试求：

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {| z | = R} \frac {f (z)}{z g (z)} \mathrm{d} z
$$

16. 设 $m$ 为实数， $-1 < a < 1$ ，试证明

$$
\int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {m \cos \theta}}{1 - 2 a \sin \theta + a ^ {2}} [ \cos (m \sin \theta) - a \sin (m \sin \theta + \dot {\theta}) ] \mathrm{d} \theta = 2 \pi \cos m a
$$

$$
\int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {m \cos \theta}}{1 - 2 a \sin \theta + a ^ {2}} [ \sin (m \sin \theta) + a \cos (m \sin \theta + \theta) ] \mathrm{d} \theta =
$$

2πsinma 

17. 计算下列积分：

$$
\int_ {0} ^ {2 \pi} \frac {(\cos 3 \theta) ^ {2}}{1 - 2 a \cos \theta + a ^ {2}} \mathrm{d} \theta (| a | <   1); \tag {1}
$$

$$
\int_ {0} ^ {\pi} \cot (x - a) \mathrm{d} x (\operatorname{Im} (a) <   0); \tag {2}
$$

$$
\int_ {0} ^ {+ \infty} \frac {x \sin a x}{x ^ {2} + b ^ {2}} \mathrm{d} x (a > 0, b > 0); \tag {3}
$$

$$
\int_ {0} ^ {+ \infty} \frac {\cos^ {2} x}{x ^ {2} + a ^ {2}} \mathrm{d} x (a > 0). \tag {4}
$$

18. 若 $f(z)$ 在 $|z| \leqslant r$ 上解析而且在边界上处处不为零，试证明

$$
\max _ {| z | = r} \mathrm{Re} \left\{\frac {z f (z)}{f (z)} \right\} \geqslant N
$$

其中 $N$ 是 $f(z)$ 在 $|z| < r$ 内零点的个数.

19. 设 $f(z)$ 在简单闭曲线 $C$ 所围成的闭区域 $\overline{D}$ 上解析, 若 $f(z)$ 在 $\overline{D}$ 上惟一的一级零点 $a$ 位于 $C$ 的内部, 试证明

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {\mathrm{C}} \frac {z f ^ {\prime} (z)}{f (z)} \mathrm{d} z = a
$$

20. 利用例 5.25 的结论进一步证明: 若 $f(z)$ 满足 5.25 题的条件 (i) 与 (ii), 则 $f(z)$ 在 $C$ 内部的零点个数与极点个数之差等于当 $z$ 沿 $C$ 正向绕行一周后 $f(z)$ 的辐角的改变量除以 $2\pi$ (辐角原理).

21. 设 $C$ 是一条简单闭曲线, 若函数 $f(z)$ 与 $\varphi(z)$ 满足:

(i) 在 C 内部除可能有极点外解析；

(ii) 在 $C$ 上解析且沿 $C$ 有 $|f(z)| > |\varphi(z)|$ 

证明： $N(f(z) + \varphi (z),C) - P(f(z) + \varphi (z),C) = N(f(z),C)$ $= P(f(z),C).$ 

22. 若 $f(z)$ 在简单闭曲线 $C$ 所围成的区域 $D$ 内除可能有极点

外，在 $\overline{D} = D + C$ 上解析，试证明下列各命题：

(1) 若在 $D$ 的边界 $C$ 上 $|f(z)| < 1$ , 则方程 $f(z) = 1$ 在 $D$ 内根的个数等于 $f(z)$ 在 $D$ 内极点的个数;

(2) 若在 $D$ 的边界 $C$ 上 $|f(z)| > 1$ , 则方程 $f(z) = 1$ 在 $D$ 内根的个数等于 $f(z)$ 在 $D$ 内零点的个数;

(3) 若将方程 $f(z) = 1$ 改成 $f(z) = \alpha$ ，那么命题(1)当 $|\alpha| \geqslant 1$ 时，命题(2)当 $|\alpha| \leqslant 1$ 时，仍然正确。

## 第六章 共形映射

## 一、典型题分析

例6.1 求映射 $w = f(z) = z^2 + 4z$ 在点 $z_0 = -1 + i$ 处的伸缩率和旋转角，并说明它将 $z$ 平面的哪一部分放大？哪一部分缩小？

【分析】解析函数 $w = f(z)$ 的导数的几何意义表明：导数 $f^{\prime}(z_0)\neq 0$ 的辐角 $\arg f'(z_0)$ 是过点 $z_{0}$ 的曲线 $C$ 经 $w = f(z)$ 映射后在 $z_{0}$ 处的转动角（或旋转角）， $|f'(z_0)|$ 是经映射 $w = f(z)$ 后曲线 $C$ 在 $z_{0}$ 的伸缩率，而且此映射具有转动角与伸缩率的不变性．利用此性质，我们只须求出 $\arg f'(z_0)$ 与 $|f'(z_0)|$ 即可.

解 因 $f'(z) = 2z + 4$ , $f'(z_0) = f'(-1 + i) = 2(-1 + i) + 4 = 2(1 + i)$ , 故在点 $z_0 = -1 + i$ 处的旋转角 $= \arg f'(-1 + i) = \frac{\pi}{4}$ , 伸缩率 $= |f'(-1 + i)| = 2\sqrt{2}$ .

又因 $|f'(z)| = 2|x + 2| = 2\sqrt{(x + 2)^2 + y^2}$ ，这里 $z = x + iy$ ，而 $|f'(z)| < 1$ 的充要条件是 $(x + 2)^2 + y^2 < \frac{1}{4}$ 。故映射 $w = f(z) = z^2 + 4z$ 把以点 $z = -2$ 为中心， $\frac{1}{2}$ 为半径的圆周内部缩小，外部放大。

例6.2 证明: 在映射 $w = \mathrm{e}^{\mathrm{i}z}$ 下, 互相正交的直线族 $\operatorname{Re}(z) = c_1$ 与 $\operatorname{Im}(z) = c_2$ 依次映射成互相正交的直线族 $v = u \tan c_1$ 与圆周

族 $u^2 + v^2 = \mathrm{e}^{-2c_2}$ .

证 正交直线族 $\operatorname{Re}(z) = c_1$ 与 $\operatorname{Im}(z) = c_2$ 在映射 $w = \mathrm{e}^{\mathrm{i}z}$ 下，有

$$
u + \mathrm{i} v = w = \mathrm{e} ^ {\mathrm{i} z} = \mathrm{e} ^ {\mathrm{i} (c _ {1} + i c _ {2})} = \mathrm{e} ^ {- c _ {2}} \mathrm{e} ^ {i c _ {1}}
$$

即得像曲线族(见例1.12):

$$
\arctan {\frac {v}{u}} = c _ {1} \quad \text {与} \quad u ^ {2} + v ^ {2} = \mathrm{e} ^ {- 2 c _ {2}}
$$

由于在 $z$ 平面上 $\mathrm{e}^{\mathrm{i}z}$ 处处解析且 $\frac{\mathrm{d}w}{\mathrm{d}z} = \mathrm{i}\mathrm{e}^{\mathrm{i}z} \neq 0, w = \mathrm{e}^{\mathrm{i}z}$ 在复平面内是保角映射，所以在 $w$ 平面上直线族 $v = u\tan c_1$ 与圆周族 $u^2 + v^2 = \mathrm{e}^{-2c_2}$ 也是互相正交的。

注 解析函数 $f(z)$ 构成的映射在导数不为零的点处具有保角性，但若 $f'(z_0) = 0$ ，则此性质不成立．例如 $f(z) = z^2$ 在点 $z_0 = 0$ 处就不具有保角性

例6.3 若点 $z$ 沿圆周 $|z| = r$ 运动，角速度为1，试证明在解析函数 $\omega = f(z)$ 的映射之下，像点 $\omega$ 的速度向量可用 $\mathrm{i}zf'(z)$ 表示.

【分析】角速度的大小就是角度 $\theta$ (其中 $z = r\mathrm{e}^{\mathrm{i}\theta}$ ) 对时间 $t$ 的变化率 $\frac{\mathrm{d}\theta}{\mathrm{d}t}$ . 复数可以看作一个向量(复数的向量表示), 当 $z$ 沿圆周 $|z| = r$ 或 $z = r\mathrm{e}^{\mathrm{i}\theta}(0 \leqslant \theta \leqslant 2\pi)$ 运动时, 像点 $w$ 沿曲线 $w = f(re^{\mathrm{i}\theta})$ 运动, 其速度就是 $\frac{\mathrm{d}w}{\mathrm{d}t}$ . 我们可用复合函数的求导法则证明此题.

证 设 $z = r e^{i\theta}$ , 由题设 $\frac{d\theta}{dt} = 1$ , 角速度符号为正, $\theta$ 随时间 $t$ 是增加的, 即 $z$ 按正方向描绘圆周 $|z| = r$ , 从而像点 $\omega$ 的速度向量为

$$
\frac {\mathrm{d} w}{\mathrm{d} t} = \frac {\mathrm{d} w}{\mathrm{d} z} \frac {\mathrm{d} z}{\mathrm{d} \theta} \frac {\mathrm{d} \theta}{\mathrm{d} t} = f ^ {\prime} (z) \mathrm{i} r e ^ {\mathrm{i} \theta} 1 = \mathrm{i} z f ^ {\prime} (z)
$$

例6.4 若 $w = f(z)$ 在单位圆 $|z| < 1$ 内解析，导数处处不为零，试证明圆周 $|z| = r(r < 1)$ 在映射 $w = f(z)$ 下，像曲线 $L$ 

的曲率等于

$$
k = \frac {\left| 1 + \operatorname{Re} \left\{\frac {z f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \right\} \right|}{\left| z f ^ {\prime} (z) \right|}
$$

【分析】按定义，像曲线 $L$ 的曲率 $k = \left|\frac{\mathrm{d}\alpha}{\mathrm{d}\gamma}\right|$ ，其中 $\gamma, \alpha$ 分别是曲线 $L$ 上点对应的弧长与切线的倾角。利用导数的模与辐角的几何意义，我们可将 $\mathrm{d}\alpha$ 与 $\mathrm{d}\gamma$ 分别用函数 $f(z)$ 的导数表示出来，然后再证明结论。另外，也可写出曲线 $L$ 的参数方程 $w = f(re^{i\theta})(0 \leqslant \theta \leqslant 2\pi)$ 或实参数形式：

$$
\left\{ \begin{array}{l l} u = \varphi (\theta), \\ v = \psi (\theta), \end{array} \right. 0 \leqslant \theta \leqslant 2 \pi
$$

用曲率公式

$$
k = \frac {\left| \varphi^ {\prime} (\theta) \psi^ {\prime \prime} (\theta) - \varphi^ {\prime \prime} (\theta) \psi^ {\prime} (\theta) \right|}{\left[ (\varphi (\theta)) ^ {2} + (\psi^ {\prime} (\theta)) ^ {2} \right] ^ {\frac {3}{2}}}
$$

结合 $f(z) = u + \mathrm{i}v$ 的解析性， $f'(z) = u_x + \mathrm{i}v_x, f''(z) = u_{xx} + \mathrm{i}v_{xx}$ ，来验证结论。

证法1 不难看出， $w = f(z)$ 在圆 $|z| < 1$ 内是一个保角映射。若以 $\mathrm{ds}, \mathrm{d}\gamma$ 分别表示 $z$ 平面内圆周 $|z| = r$ 上的弧微分与 $w$ 平面内像曲线 $L$ 上的弧微分，则由导数模的几何意义。

$\mathrm{d}\gamma = |f'(z)| \mathrm{d}s$ ，又 $\mathrm{d}s = r \mathrm{d}\theta$ （见图4）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/c26d360da5f8ff63151478ee1f373fd6dd41d12e7aa44d86eb4008699c78a821.jpg)



图4


所以 $\frac{\mathrm{d}\gamma}{\mathrm{d}\theta} = |zf'(z)|$ ，其中 $z = r\mathrm{e}^{\mathrm{i}\theta}$ .

由曲率的定义

$$
k = \left| \frac {\mathrm{d} \alpha}{\mathrm{d} \gamma} \right| = \frac {\left| \frac {\mathrm{d} \alpha}{\mathrm{d} \theta} \right|}{\left| \frac {\mathrm{d} \gamma}{\mathrm{d} \theta} \right|} = \frac {\left| \frac {\mathrm{d} \alpha}{\mathrm{d} \theta} \right|}{\left| z f ^ {\prime} (z) \right|}
$$

但

$\alpha = t + \operatorname{Arg} f'(z)$ (导数辐角的几何意义) =

$$
\frac {\pi}{2} + \theta + \operatorname{Arg} f ^ {\prime} (z)
$$

$$
\frac {\mathrm{d} \alpha}{\mathrm{d} \theta} = 1 + \frac {\mathrm{d}}{\mathrm{d} \theta} \operatorname{Arg} f ^ {\prime} (z)
$$

注意到 $\operatorname{Arg} f'(z)$ 是对数函数 $\operatorname{Ln} f'(z)$ 的虚部，不难推知

$$
\frac {1}{i} \frac {\mathrm{d}}{\mathrm{d} \theta} \mathrm{Ln} f ^ {\prime} (z) = \frac {1}{i} \frac {\mathrm{d}}{\mathrm{d} z} \mathrm{Ln} f ^ {\prime} (z) \frac {\mathrm{d} z}{\mathrm{d} \theta} =
$$

$$
\frac {1}{i} \frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} r i e ^ {i \theta} = \frac {z f ^ {\prime \prime} (z)}{f ^ {\prime} (z)}
$$

比较两边实部便得

$$
\frac {\mathrm{d} \operatorname{Arg} f ^ {\prime} (z)}{\mathrm{d} \theta} = \operatorname{Re} \left\{\frac {z f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \right\}
$$

所以

$$
\frac {\mathrm{d} \alpha}{\mathrm{d} \theta} = 1 + \operatorname{Re} \left\{\frac {z f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \right\}
$$

$$
k = \frac {\left| 1 + \operatorname{Re} \left\{\frac {z f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \right\} \right|}{\left| z f ^ {\prime} (z) \right|}
$$

证法2 设 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，圆周 $z = r\mathrm{e}^{\mathrm{i}\theta}(0 \leqslant \theta \leqslant 2\pi)$ 在映射 $w = f(z)$ 下，像曲线的参数方程为 $w = f(re^{\mathrm{i}\theta})(0 \leqslant \theta \leqslant 2\pi)$ ，其实参数形式为

$$
\left\{ \begin{array}{l l} u = u (r \cos \theta , r \sin \theta) \stackrel {\text { def }} {=} \varphi (\theta) \\ v = v (r \cos \theta , r \sin \theta) \stackrel {\text { def }} {=} \psi (\theta) \end{array} \right. 0 \leqslant \theta \leqslant 2 \pi
$$

若用 $f(z) = u + \mathrm{i}v$ 的解析性， $f'(z) = u_x + \mathrm{i}v_x, f''(z) = u_{xx} + \mathrm{i}v_{xx}$ 来直接求 $\varphi'(\theta), \varphi''(\theta), \psi'(\theta), \psi''(\theta)$ ，然后代入曲率公式验证结论，那么运算过程比较复杂。注意到

$$
\varphi (\theta) = \frac {\partial u}{\partial \theta}, \varphi^ {\prime} (\theta) = \frac {\partial^ {2} u}{\partial \theta^ {2}},
$$

$$
\psi^ {\prime} (\theta) = \frac {\partial v}{\partial \theta}, \psi^ {\prime \prime} (\theta) = \frac {\partial^ {2} v}{\partial \theta^ {2}}
$$

以及 $f'(z)$ 的极坐标表示形式（见例2.10与例2.9）：

$$
f ^ {\prime} (z) = \frac {1}{z} \left(\frac {\partial v}{\partial \theta} - \mathrm{i} \frac {\partial u}{\partial \theta}\right)\tag{1}
$$

我们可简证如下：

对解析函数 $zf'(z) = \frac{\partial v}{\partial \theta} - \mathrm{i}\frac{\partial u}{\partial \theta}$ 运用公式(1)求导数得

$$
(z f ^ {\prime} (z)) ^ {\prime} = \frac {1}{z} \left[ \frac {\partial}{\partial \theta} \left(- \frac {\partial u}{\partial \theta}\right) - i \frac {\partial}{\partial \theta} \left(\frac {\partial v}{\partial \theta}\right) \right]
$$

或

$$
z (f ^ {\prime} (z) + z f ^ {\prime \prime} (z)) = - \left(\frac {\partial^ {2} u}{\partial \theta^ {2}} + i \frac {\partial^ {2} v}{\partial \theta^ {2}}\right)\tag{2}
$$

于是由式(1)和式(2)可知

$$
\begin{array}{l} \operatorname{Re} \left\{\left(z f ^ {\prime} (z)\right) ^ {*} z \left(f ^ {\prime} (z) + z f ^ {\prime \prime} (z)\right) \right\} = \\ \operatorname{Re} \left\{- \left(\frac {\partial v}{\partial \theta} + i \frac {\partial u}{\partial \theta}\right) \left(\frac {\partial^ {2} u}{\partial \theta^ {2}} + i \frac {\partial^ {2} v}{\partial \theta^ {2}}\right) \right\} = \\ \frac {\partial u}{\partial \theta} \frac {\partial^ {2} v}{\partial \theta^ {2}} - \frac {\partial v}{\partial \theta} \frac {\partial^ {2} u}{\partial \theta^ {2}} \end{array}\tag{3}
$$

所以由曲率公式及式(1)与式(3)可得

$$
k = \frac {\left| \frac {\partial u}{\partial \theta} \frac {\partial^ {2} v}{\partial \theta^ {2}} - \frac {\partial v}{\partial \theta} \frac {\partial^ {2} u}{\partial \theta^ {2}} \right|}{\left[ \left(\frac {\partial u}{\partial \theta}\right) ^ {2} + \left(\frac {\partial v}{\partial \theta}\right) ^ {2} \right] ^ {\frac {3}{2}}} =
$$

$$
\begin{array}{l} \frac {\left| \operatorname{Re} \left\{\left(z f ^ {\prime} (z)\right) ^ {*} z \left(f ^ {1} (z) + z f ^ {\prime \prime} (z)\right) \right\} \right|}{\left[ \left| z f ^ {\prime} (z) \right| ^ {2} \right] ^ {\frac {3}{2}}} = \\ \frac {\left| \operatorname{Re} \left\{\frac {\left(z f ^ {\prime} (z)\right) ^ {*} z \left(f ^ {\prime} (z) + z f ^ {\prime \prime} (z)\right)}{z f ^ {\prime} (z) \left(z f ^ {\prime} (z)\right) ^ {*}} \right\} \right|}{\left| z f ^ {\prime} (z) \right|} = \\ \frac {\left| 1 + \operatorname{Re} \left\{\frac {z f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \right\} \right|}{\left| z f ^ {\prime} (z) \right|} \end{array}
$$

例6.5 试证明任何一个分式线性变换 $w = \frac{az + b}{cz + d}$ 都可认为 $ad - bc = 1$ .

【分析】由于分式 $\frac{az+b}{cz+d}$ 的分子与分母同乘以(或同除以)非零复数后,其值不改变,我们可以调整系数a,b,c,d使ad-bc=1.

证 对于分式线性变换 $w = \frac{az + b}{cz + d} (ad - bc \neq 0)$ , 因为任意的非零复数 $\lambda$ 都使

$$
w = \frac {a z + b}{c z - d} = \frac {(\lambda a) z + (\lambda b)}{(\lambda c) z + (\lambda d)}
$$

所以系数 $a, b, c, d$ 不是惟一的。但可选 $\lambda$ 使

$$
(\lambda a) (\lambda d) - (\lambda b) (\lambda c) = \lambda^ {2} (a d - b c) = 1
$$

因 $ad - bc \neq 0$ ，这样的 $\lambda$ 是存在的。事实上，取 $\lambda = (\sqrt{ad - bc})^{-1}$ 即可。故任何一个分式线性变换 $w = \frac{az + b}{cz + d}$ 都可认为 $ad - bc = 1$ 。

例6.6 如果 $w(z) = \frac{az + b}{cz + d} (ad - bc \neq 0)$ , 证明: 当且仅当可以选取 $a, b, c, d$ 为实数时 $w(z)$ 将实轴 $\operatorname{Im}(z) = 0$ 映射为实轴 $\operatorname{Im}(w) = 0$ .

【分析】不难看出，当 $a, b, c, d$ 为实数时，实数 $z$ 对应的函数值 $\omega(z)$ 为实数， $\omega(z)$ 将实轴映射为实轴。反之，在实轴 $\operatorname{Im}(z)$ 

=0上选取三个不同的点,如0,1, $\infty$ ,由它们的像为实数,我们可以选取系数a,b,c,d为实数,或者证明写出的分式线性变换 $w(z)$ 中系数均为实数.

证 在实轴 $\operatorname{Im}(z) = 0$ 上取 $z_{1} = 0, z_{2} = 1, z_{3} = \infty$ ，在分式线性变换

$$
w (z) = \frac {a z + b}{c z + d} (a d - b c \neq 0)
$$

之下，设它们的像分别为 $w_{1}, w_{2}, w_{3}$ ，即

$$
w _ {1} = \frac {b}{d}, w _ {2} = \frac {a + b}{c + d}, w _ {3} = \frac {a}{c}\tag{1}
$$

注意到 $ad - bc \neq 0$ ，我们分别就 $d = 0$ 与 $d \neq 0$ 二种情形，由 $w_1, w_2, w_3$ 为实数来证明 $w(z)$ 的表达式中系数均为实数。

(i) 若 $d = 0$ ，则 $c \neq 0$ （否则 $ad - bc = 0$ 矛盾），于是由(1)式得

$$
\begin{array}{r l} & a = c w _ {3} \\ b = c w _ {2} - a = c w _ {2} - c w _ {3} = c (w _ {2} - w _ {3}) \end{array}
$$

此时

$$
\begin{array}{r l} w (z) & = \frac {a z + b}{c z + d} = \frac {c w _ {3} z + c (w _ {2} - w _ {3})}{c z + 0} = \\ & \frac {w _ {3} z + (w _ {2} - w _ {3})}{z}. \end{array}
$$

系数均为实数.

(ii) 若 $d \neq 0$ , 则由式(1)得

$$
\begin{array}{l} b = d w _ {1}, \quad a = c w _ {3} \\ a + b = (c + d) w _ {2} \end{array}
$$

其中 $c \neq 0 (c = 0$ 时只须考虑式(1)的前两式类似(i)证明).

于是

$$
c w _ {3} + d w _ {1} = (c + d) w _ {2} \Rightarrow c = \frac {w _ {2} - w _ {1}}{w _ {3} - w _ {2}} d \stackrel {\text { def }} {=} k d
$$

其中 $k$ 为实数

此时

$$
w (z) = \frac {a z + b}{c z + d} = \frac {k d w _ {3} z + d w _ {1}}{k d z + d} = \frac {k w _ {3} z + w _ {1}}{k z + 1}
$$

系数均为实数.

故把实轴 $\operatorname{Im}(z) = 0$ 映射为实轴 $\operatorname{Im}(w) = 0$ 的分式线性变换 $w(z)$ 的系数可以取为实数，反之显然。

例6.7 如果分式线性变换 $w = \frac{az + b}{cz + d}$ 将上半平面 $\operatorname{Im}(z) > 0$ ，(1) 映射成上半平面 $\operatorname{Im}(w) > 0$ ; (2) 映射成下半平面 $\operatorname{Im}(w) < 0$ ，那么它的系数满足什么条件？

【分析】上半平面可以看成是半径为无穷大的圆域, 实轴就相当于圆域的边界圆周, 利用分式线性变换的保圆性可以讨论此题.

解（1）将上半平面 $\operatorname{Im}(z) > 0$ 映射成上半平面 $\operatorname{Im}(w) > 0$ 的分式线性变换具有如下性质：

(a) 将实轴 $\operatorname{Im}(z) = 0$ 映射为实轴 $\operatorname{Im}(w) = 0$ ;

(b) 当 $z$ 沿实轴正向绕行围成上半平面 $\operatorname{Im}(z) > 0$ 时, 其像 $\omega$ 也沿实轴正向绕行围成上半平面 $\operatorname{Im}(\omega) > 0$ (见图5).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/9fad8bf031e222be9e4b8d90bd8a3b96b4b50bd01120ea6d10c2989e3dd6c626.jpg)



图5


性质(a)成立 $\Leftrightarrow$ 可以选取 $a, b, c, d$ 为实数(见例6.6)，而性质(b)说明当 $z$ 为实数时，实轴映射成实轴是同向的，即

$$
\frac {\mathrm{d} w}{\mathrm{d} z} = \frac {a d - b c}{(c z + d) ^ {2}} > 0 (z \text {为实数})
$$

所以将上半平面映射成上半平面的分式线性变换可写成

$$
w = \frac {a z + b}{c z + d}
$$

其中系数 $a, b, c, d$ 都是实数且满足 $ad - bc > 0$ .

注 满足条件 $ad - bc > 0(a, b, c, d$ 为实数) 的分式线性变换也将下半平面映射成下半平面.

(2) 与上面类似, 将上半平面 $\operatorname{Im}(z) > 0$ 映射成下半平面 $\operatorname{Im}(w) < 0$ 的分式线性变换具有性质 $(a)$ 与 $(b')$ :

$(b')$ 当 z 沿实轴正向绕行围成上半平面 $\mathrm{Im}(z)>0$ 时, 其像 w 沿实轴负向绕行围成下半平面 $\mathrm{Im}(w)<0$ .

也就是当 $z$ 为实数时 $w = \frac{az + b}{cz + d}$ 为实数，而且实轴映射成实轴是反向的，即

$$
\frac {\mathrm{d} w}{\mathrm{d} z} = \frac {a d - b c}{(c z + d) ^ {2}} <   0 (z \text {为实数})
$$

所以可选系数 $a, b, c, d$ 都是实数且满足 $ad - bc < 0$ .

例6.8 试证将同心圆周 $l_{j}: |z - z_{0}| = r_{j} (j = 1,2, r_{1} \neq r_{2})$ 映射成同心圆周 $\Gamma_{j}: |w - w_{0}| = R_{j} (j = 1,2, R_{1} \neq R_{2})$ 的分式线性变换只有两种形式：或者 $w - w_{0} = A(z - z_{0})$ ，或者 $w - w_{0} = \frac{A}{z - z_{0}}$ .

【分析】由同心圆周的特点可知圆心 $z_0$ 与 $\infty$ 是关于圆周 $l_{1}$ 和 $l_{2}$ 都对称的一对点，那么根据分式线性变换的保对称性，它们的像关于圆周 $\Gamma_{1}$ 与 $\Gamma_{2}$ 都对称。然后利用对称点的定义讨论即可。

证 设分式线性变换 $w = \frac{az + b}{cz + d} (ad - bc \neq 0)$ 将同心圆周 $l_{j}$ 映射成同心圆周 $\Gamma_{j}(j = 1,2)$ ，由于 $z_{0}$ 与 $\infty$ 是关于圆周 $l_{1}$ 和 $l_{2}$ 都对称的一对点，设映射后它们的像为 $w_{1}$ 和 $w_{2}$ ，则根据分式线性变换的保对称性， $w_{1}$ 和 $w_{2}$ 必关于圆周 $\Gamma_{1}$ 和 $\Gamma_{2}$ 都对称，即有

$$
w _ {2} - w _ {0} = \frac {R _ {1} ^ {2}}{w _ {1} ^ {*} - w _ {0} ^ {*}}, \quad w _ {2} - w _ {0} = \frac {R _ {2} ^ {2}}{w _ {1} ^ {*} - w _ {0} ^ {*}}
$$

于是

$$
\frac {R _ {1} ^ {2}}{w _ {1} ^ {*} - w _ {0} ^ {*}} = \frac {R _ {2} ^ {2}}{w _ {1} ^ {*} - w _ {0} ^ {*}}
$$

因为 $R_{1}^{2} \neq R_{2}^{2}$ , 所以必有 $w_{1} = w_{0}$ 或者 $w_{1} = \infty$ .

(i) 若 $w_{1} = w_{0}$ , 则此分式线性变换 $w = \frac{az + b}{cz + d}$ 将圆心 $z_{0}$ 映射为圆心 $w_{0}$ , 而圆心 $w_{0}$ 关于圆周 $\Gamma_{j}$ 的对称点是 $\infty$ . 所以 $w_{2} = \infty$ , 即此变换也将 $\infty$ 映射为 $\infty$ , 从而系数应该满足

$$
c = 0, \quad d \neq 0
$$

故

$$
w = \frac {a}{d} z + \frac {b}{d} \quad \text {且} \quad w _ {0} = \frac {a}{d} z _ {0} + \frac {b}{d}
$$

分式线性变换具有如下形式：

$$
w - w _ {0} = \frac {a}{d} (z - z _ {0})
$$

(ii) 若 $w_{1} = \infty$ ，则此分式线性变换 $w = \frac{az + b}{cz + d}$ 将圆心 $z_{0}$ 映射为 $\infty$ ，而 $\infty$ 关于圆周 $\Gamma_{j}$ 的对称点是圆心 $w_{0}$ ，所以 $w_{2} = w_{0}$ ，即此变换将 $z_{0}$ 映射为 $\infty$ ，而将 $\infty$ 映射为 $w_{0}$ ，从而系数应该满足

$$
- \frac {d}{c} = z _ {0}, \quad \frac {a}{c} = w _ {0} (c \neq 0)
$$

于是

$$
w = \frac {a z + b}{c z + d} = \frac {\frac {a}{c} z + \frac {b}{c}}{z + \frac {d}{c}} = w _ {0} + \frac {w _ {0} z _ {0} + \frac {b}{c}}{z - z _ {0}}
$$

或者

$$
w - w _ {0} = \frac {\frac {b c - a d}{c ^ {2}}}{z - z _ {0}} = \frac {A}{z - z _ {0}}
$$

例6.9 试求将圆域 $|z| < R$ 映射成圆域 $|w| < 1$ 的分式线性变换.

解 我们知道单位圆 $|\xi| < 1$ 映射成单位圆 $|w| < 1$ 的分式线性变换的一般表示式是

$w = \mathrm{e}^{\mathrm{i}\varphi}\left(\frac{\xi - \alpha}{1 - \alpha^{*}\xi}\right)$ （其中 $|\alpha| < 1$ ， $\varphi$ 为实数）

对于此题, 易知变换

$$
\xi = \frac {z}{R}
$$

将圆域 $|z| < R$ 共形映射成圆域 $|\xi| < 1$ . 于是复合上述两个变换得

$$
w = \mathrm{e} ^ {\mathrm{j} \varphi} \left[ \frac {\frac {z}{R} - \alpha}{1 - \alpha^ {*} \frac {z}{R}} \right] =
$$

$e^{i\varphi}\left(\frac{z_1 - Ra}{R - a^*z}\right) (|\alpha| < 1, \varphi$ 为实数）

或(只须令 $\beta = R\alpha$ )

$$
w = \mathrm{e} ^ {\mathrm{i} \varphi} \frac {R (z - \beta)}{R ^ {2} - \beta^ {*} z} (| \beta | <   R, \varphi \text {为实数})
$$

这就是所求的将圆域 $|z| < R$ 映射为圆域 $|w| < 1$ 的分式线性变换.

例6.10 试求以下区域到上半平面的一个映射：

(1) $|z| < 1$ 且 $\operatorname{Im}(z) > 0$ ;

(2) $|z + \mathrm{i}| > \sqrt{2}$ 且 $|z - \mathrm{i}| < \sqrt{2}$ ;

(3) $|z| < 2$ 且 $|z - 1| > 1$ ;

(4) $\operatorname{Re}(z) > 0$ 且 $0 < \operatorname{Im}(z) < a$ .

【分析】在处理边界由圆周、圆弧、直线、直线段所围成的区域的共形映射问题时，分式线性变换起着十分重要的作用。这样的区域（例如由两个相交圆弧所围成的区域）映射成上半平面的一般方法就是:利用分式线性变换的性质,先将其中一个交点映射成无穷远点,另一交点映射为原点,于是相应的区域也就映射成角形域,其次再利用幂函数的映射特点将角形域映射成所需要的上半平面.若只有一个交点,则先将此交点映射成无穷远点,这时相应的区域就映射成带形区域,再利用指数函数的映射特点将带形区域映射成上半平面.

解（1）上半单位圆 $|z| < 1$ 且 $\operatorname{Im}(z) > 0$ 可以看成是圆周 $|z| = 1$ 与实轴（半径为无穷大的圆周）所围成的区域（上半部分），交点是-1与1.变换 $z_{1} = \frac{z - 1}{z + 1}$ 将上半圆周映射为正虚轴（因为上半圆周上三点1，i，-1依次映射为0,i，∞），线段[-1,1]映射为负实轴（因为线段[-1,1]上三点1,0，-1依次映射为0，-1，∞），上半单位圆内一点如 $z = \frac{\mathrm{i}}{2}$ 映射为 $z_{1} = -\frac{3}{5} + \frac{4}{5}\mathrm{i}$ ，所以变换 $z_{1} = \frac{z - 1}{z + 1}$ 将上半单位圆映射成第二象限．于是

$$
w = - z _ {1} ^ {2} = - \left(\frac {z - 1}{z + 1}\right) ^ {2}
$$

就是所求的一个映射(如图6).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/d29967b163451e4821463a19cd9cf5e4929dff49c63fb516d2494415284a76dd.jpg)



图：6


(2) 复合图 7 中所示的三个变换, 即得所要求的映射为

$$
w = - \mathrm{i} \left(\frac {z + 1}{z - 1}\right) ^ {2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/8e3fadf55533ca0520448dd938365d5053a3ace03f74f70c2e6d20d909f0ac15.jpg)



图7


(3) 复合图 8 中所示的三个变换, 即得所要求的映射为

$$
w = \mathrm{e} ^ {2 \pi \mathrm{i} \frac {x}{x - 2}}
$$

(4) 复合图 9 中所示的五个变换, 即得所要求的映射为

$$
w = - \left(\frac {e ^ {- \frac {\pi}{a} z} + 1}{e ^ {- \frac {\pi}{a} z} - 1}\right) ^ {2}
$$

例6.11 求把具有割痕: $z = t + it (1 \leqslant t \leqslant 2)$ 的扩充 $z$ 平面映射成上半平面 $\operatorname{Im}(w) > 0$ 的一个映射.

解 具有割痕: $z = t + \mathrm{i}t (1 \leqslant t \leqslant 2)$ 的扩充 $z$ 平面也就是扩充 $z$ 平面上以 $1 + \mathrm{i}$ 到 $2 + 2\mathrm{i}$ 的线段为边界的区域. 分式线性变换

$$
z _ {1} = \frac {z - 2 (1 + i)}{z - (1 + i)}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/4fe274eb210df6644b9dc787f4eafe1d70dbe79b663b2d98eddae41db27866b0.jpg)



图8


将 $1 + \mathrm{i}$ 到 $2 + 2\mathrm{i}$ 的线段映射成负实轴 $\operatorname{Im}(z_1) = 0$ 且 $\operatorname{Re}(z_1) \leqslant 0$ ，将以此线段为边界的区域映射成以负实轴为边界的区域（这是一个角形域： $-\pi < \arg z_1 < \pi$ ），幂函数 $z_2 = z_1^{1/2}$ 所构成的映射将角形域 $-\pi < \arg z < \pi$ 映射为右半平面 $-\frac{\pi}{2} < \arg z_2 < \frac{\pi}{2}$ ，再旋转一个角度 $\frac{\pi}{2}$ ，便得到所需的上半平面（如图10所示）。复合这些映射，即得所求的映射为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/9b94164c392388617f9cc1c90ee2345b8c7cb08ac0d2f332f6bab027cc23b5f4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/fb9a431ebe216e6e68febe8b6404b7d67d96918278e542db94ecd96b34725a7a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/0fa228b6392321f6e01831d44b0c96b64f830af3754a3dcedad38d18bade65dc.jpg)


$$
\begin{array}{r l} & \text {   1   } = \frac {\text {   2   }}{\text {   3   }} \\ & \text {   4   } = \frac {\text {   5   }}{\text {   6   }} \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/3e0e31ef78697e26fcb2a9a8874f394037a3c0aa7a90285e5aca5c78b918d2b6.jpg)


$$
z _ {1} = z _ {3} e ^ {\pi}
$$

$$
w = \mathrm{i} \sqrt {\frac {z - 2 (1 + \mathrm{i})}{z - (1 + \mathrm{i})}}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/98c040f429b6ac4545bb0f9b1330a627ec8d418c78e8bbe46d6ef73fee2c81ad.jpg)



图10


例6.12 设 $0 < R|\beta| < 1, \alpha \neq \beta$ 试证分式线性变换 $w = \frac{1 + \alpha z}{1 + \beta z}$ 将圆域 $|z| < R$ 映射成中心为 $c$ , 半径为 $p$ 的圆域, 其中

$$
c = \frac {1 - \alpha \beta^ {*} R ^ {2}}{1 - R ^ {2} | \beta | ^ {2}}, \quad \rho = \frac {R | \alpha - \beta |}{1 - R ^ {2} | \beta | ^ {2}}
$$

【分析】由分式线性变换的保圆性：我们只须证明分式线性变换 $w=\frac{1+\alpha z}{1+\beta z}$ 将圆周 $|z|=R$ 映射为圆周 $|w-c|= \rho$ ，并将圆域 $|z|<R$ 内一点映射为圆域 $|w-c|<\rho$ 内一点。

证 由 $w = \frac{1 + \alpha z}{1 + \beta z}$ 可知 $z = \frac{w - 1}{\alpha - \beta w}$ . 于是圆周 $|z| = R$ 在分式线性变换 $w = \frac{1 + \alpha z}{1 + \beta z}$ 下的像满足方程

$$
\left| \frac {w - 1}{\alpha - \beta w} \right| = R \quad \text {或} \quad \left| \frac {w - 1}{w - \frac {\alpha}{\beta}} \right| = R | \beta |
$$

由例1.9的结果可知方程 $\left|\frac{w - 1}{w - \frac{\alpha}{\beta}}\right| = R|\beta|$ 表示 $w$ 平面上一个圆周，其圆心为 $c$ ，半径为 $\rho$ 。故此分式线性变换将圆周 $|z| = R$ 映射为圆周 $|w - c| = \rho$ 

其次，圆域 $|z| < R$ 内一点 $z = 0$ 在映射 $w = \frac{1 + \alpha z}{1 + \beta z}$ 下的像为 $w = 1$ ，而由 $0 < R|\beta| < 1$ 得

$$
| 1 - c | = \frac {R ^ {2} | \beta | | \alpha - \beta |}{1 - R ^ {2} | \beta | ^ {2}} <   \frac {R | \alpha - \beta |}{1 - R ^ {2} | \beta | ^ {2}} = \rho
$$

即圆心 $z = 0$ 的像 $w = 1$ 在圆 $|w - c| < \rho$ 内部，故分式线性变换 $w = \frac{1 + \alpha z}{1 + \beta z}$ 将圆域 $|z| < R$ 映射为圆域 $|w - c| < \rho$ .

例6.13 设函数 $w = f(z)$ 在单位圆 $|z| < 1$ 内解析，并且满足 $|f(z)| < 1$ ( $|z| < 1$ )，则在 $|z| < 1$ 内恒有

(i) $\left|\frac{f(z) - f(z_0)}{1 - f^*(z_0)f(z)}\right| \leqslant \left|\frac{z - z_0}{1 - z_0^*z}\right|$ , 其中 $|z_0| < 1$ ;

(ii) $\frac{|f'(z)|}{1 - |f(z)|^2} \leqslant \frac{1}{1 - |z|^2}$ (Schwarz-Pick定理)

【分析】注意到单位圆映射成单位圆的分式线性变换的一般形式(见例6.9)，不难看出，若令

$$
w _ {1} = \frac {f (z) - f (z _ {0})}{1 - f ^ {*} (z _ {0}) f (z)}\tag{1}
$$

$$
z _ {1} = \frac {z - z _ {0}}{1 - z _ {0} ^ {*} z}\tag{2}
$$

则当 $|z| < 1$ 时， $|z_1| < 1$ ，并且由假设 $|f(z)| < 1$ 可知

$$
\left| w _ {1} \right| = \left| \frac {f (z) - f (z _ {0}) ^ {i}}{1 - f ^ {*} (z _ {0}) f (z)} \right| <   1 \quad (\left| z \right| <   1)
$$

此时要证明的结论(i)等价于 $|w_1| \leqslant |z_1|$ . 而由式(2)解出 $z = \frac{z_1 + z_0}{1 + z_0^* z_1}$ 代入式(1)便可建立起 $w_1$ 与 $z_1$ 的函数关系式: $w_1 = F(z_1)$ . 此函数满足 $|F(z_1)| < 1(|z_1| < 1)$ , 且 $F(0) = 0$ , 于是利用例5.7的结论可证明结论(i). 其次由结论(i)可证结论(ii).

证 (i) 考虑函数

$$
w _ {1} = \frac {f \left(\frac {z _ {1} + z _ {0}}{1 + z _ {0} ^ {*} z _ {1}}\right) - f (z _ {0})}{1 - f ^ {*} (z _ {0}) f \left(\frac {z _ {1} + z _ {0}}{1 + z _ {0} ^ {*} z _ {1}}\right)} \stackrel {\text { def }} {=} F (z _ {1})
$$

注意到单位圆映射成单位圆的分式线性变换的一般形式，不难推知，当 $|z_1| < 1$ 时 $\left|\frac{z_1 + z_0}{1 + z_0^*z_1}\right| < 1$ ，从而由假设 $|f(z)| < 1$ 可得函数 $F(z_{1})$ 在 $|z_{1}| < 1$ 内解析且满足

$$
\left| F (z _ {1}) \right| <   1, \quad F (0) = 0
$$

于是由 Schwarz 引理(见例 5.7 或习题五第 4 题)便知, 当 $|z_1| < 1$ 时, $|F(z_1)| \leqslant |z_1|$ , 等价地当 $|z| < 1$ 时结论(i)成立.

(ii) 由结论(i) 可知, 当 $z \neq z_0$ 时

$$
\left| \frac {f (z) - f \left(z _ {0}\right)}{z - z _ {0}} \right| \leqslant \left| \frac {1 - f ^ {*} \left(z _ {0}\right) f (z)}{1 - z _ {0} ^ {\prime} z} \right|
$$

两边令 $z \to z_0$ 取极限可得

$$
| f ^ {\prime} (z _ {0}) | \leqslant \frac {1 - | f (z _ {0}) | ^ {2}}{1 - | z _ {0} | ^ {2}} \text {或} \frac {| f ^ {\prime} (z _ {0}) |}{1 - | f (z _ {0}) | ^ {2}} \leqslant \frac {1}{1 - | z _ {0} | ^ {2}}
$$

此即要证明的结论(ii).

例6.14 设函数 $w = f(z)$ 在单位圆 $|z| < 1$ 内解析，并且满足 $|f(z)| < 1 (|z| < 1)$ ，则在 $|z| < 1$ 内恒有

$$
\frac {| f (0) | - | z |}{1 - | f (0) | | z |} \leqslant | f (z) | \leqslant \frac {| f (0) | + | z |}{1 + | f (0) | | z |}
$$

证 不难看出, 当 $f(0) = 0$ 时; 此题即为所谓的 Schwarz 引理 (见例 5.7), 也是例 6.13 结论 (i) 中 $z_0 = 0$ 的情况, 以下不妨设 $f(0) \neq 0$ .

在例6.13结论(i)中取 $z_0 = 0$ 可知

$$
\left| \frac {f (z) - f (0)}{1 - f ^ {*} (0) f (z)} \right| \leqslant | z | \text {或} \left| \frac {f (z) - f (0)}{f (z) - \frac {1}{f ^ {*} (0)}} \right| \leqslant | z | | f (0) |
$$

再由例 1.9 与例 6.12 可知, 满足

$$
\left| \frac {f (z) - f (0)}{f (z) - \frac {1}{f ^ {*} (0)}} \right| \leqslant | z | | f (0) |
$$

的函数 $f(z)$ 位于以 $c$ 为中心， $\rho$ 为半径的闭圆上，其中

$$
c = \frac {f (0) (1 - | z | ^ {2})}{1 - | f (0) | ^ {2} | z | ^ {2}}, \quad \rho = \frac {| z | (1 - | f (0) | ^ {2})}{1 - | f (0) | ^ {2} | z | ^ {2}}
$$

也就是说 $|f(z) - c| \leqslant \rho$ 于是当 $|z| < 1$ 时

$$
\frac {| f (0) | - | z |}{1 - | f (0) | | z |} = | c | - \rho \leqslant | f (z) | \leqslant
$$

$$
\left| c \right| + \rho = \frac {\left| f (0) \right| + \left| z \right|}{1 + \left| f (0) \right| \left| z \right|}.
$$

例6.15 设函数 $w = f(z)$ 在 $|z| < 1$ 内解析，并且满足 $|f(z)| < 1(|z| < 1)$ ，试证明当 $|z| < 1$ 时恒有

$$
\left| f (z) - f (0) \right| \leqslant | z | \frac {1 - | f (0) | ^ {2}}{1 - | f (0) | | z |}
$$

【分析】题目的条件相当于解析函数 $f(z)$ 构成的映射 $\omega = f(z)$ 把单位圆 $|z| < 1$ 映射为单位圆 $|w| < 1$ 的内部，而映射 $\omega_{1} = \frac{w - \alpha}{1 - \alpha^{*}w} (|\alpha| < 1)$ 将 $|w| < 1$ 映射成 $|w_{1}| < 1$ ，所以复合映射

$$
w _ {1} = \frac {f (z) - \alpha}{1 - \alpha^ {*} f (z)} \quad (| \alpha | <   1)
$$

将单位圆 $|z| < 1$ 映射为 $|w_1| < 1$ 的内部. 取 $\alpha = f(0)$ 可知函数

$$
F (z) = \frac {f (z) - f (0)}{1 - f ^ {*} (0) f (z)}\tag{1}
$$

在 $|z| < 1$ 内解析且满足 $|F(z)| < 1, F(0) = 0$ . 又由式(1)

$$
f (z) = \frac {F (z) + f (0)}{1 + f ^ {*} (0) F (z)}
$$

那么从 $F(z)$ 具有的性质（如 Schwarz 引理的结论 $\left|F(z)\right| \leqslant |z|$ 等）可相应地推出 $f(z)$ 所具有的特性。另外，若取 $\alpha = f(z_0)$ ，则 $w_1 = \frac{f(z) - f(z_0)}{1 - f^*(z_0)f(z)}$ 就是例6.13证明中所考虑的函数。

证 令 $F(z) = \frac{f(z) - f(0)}{1 - f^*(0)f(z)}$ ，则由题设， $F(z)$ 在 $|z| < 1$ 内解析且满足 $|F(z)| < 1, F(0) = 0$ 。于是由 Schwarz 引理（例5.7）可知 $|F(z)| \leqslant |z| (|z| < 1)$ 。

又 $f(z) = \frac{F(z) + f(0)}{1 + f^*(0)F(z)}$ ，所以当 $|z| < 1$ 时

$$
\begin{array}{r l} | f (z) - f (0) | & = \frac {| F (z) | (1 - | f (0) | ^ {2})}{| 1 + f ^ {*} (0) F (z) |} \leqslant \\ & \frac {| z | (1 - | f (0) | ^ {2})}{| 1 + f ^ {*} (0) F (z) |} \end{array}
$$

而由三角不等式得

$$
\begin{array}{r l} & {| 1 + f ^ {*} (0) F (z) | \geqslant 1 - | f ^ {*} (0) F (z) | \geqslant} \\ & {\quad 1 - | f (0) | | z | > 0 \quad (| z | <   1)} \end{array}
$$

故当 $|z| < 1$ 时

$$
\left| f (z) - f (0) \right| \leqslant \frac {\left| z \right| \left(1 - \left| f (0) \right| ^ {2}\right)}{1 - \left| f (0) \right| \left| z \right|}
$$

例6.16 设函数 $w = f(z)$ 在单位圆 $|z| < 1$ 内解析且满足 $\operatorname{Im}(f(z)) > 0 (|z| < 1)$ ，如果 $f(0) = i$ ，则在 $|z| < 1$ 内恒有

(i) $\frac{1 - |z|}{1 + |z|} \leqslant |f(z) \leqslant \frac{1 + |z|}{1 - |z|}$ ; 

(ii) $|f'(z)| \leqslant \frac{2}{(1 - |z|)^2}$ . 

证法1 我们知道上半平面 $\operatorname{Im}(z) > 0$ 映射成单位圆 $|w| < 1$ 的分式线性变换的一般表示式是

$w = \mathrm{e}^{\mathrm{i}\theta}\frac{z - \lambda}{z - \lambda^{*}}$ （其中 $\theta$ 为实数， $\operatorname{Im}(\lambda) > 0$ ）

对于满足 $\operatorname{Im}(f(z)) > 0$ 的解析函数 $f(z)$ , 我们可通过上述变换转化为满足 $|F(z)| < 1$ 的解析函数 $F(z)$ . 事实上, 函数 $w = f(z)$ 将 $|z| < 1$ 映射为 $\operatorname{Im}(w) > 0$ 的内部, 而 $w_1 = \mathrm{e}^{\mathrm{i}\theta} \frac{w - \lambda}{w - \lambda^*}$ 将 $\operatorname{Im}(w) > 0$ 映射为 $|w_1| < 1$ . 于是复合映射

$$
w _ {1} = \mathrm{e} ^ {\mathrm{i} \theta}   \frac {f (z) - \lambda}{f (z) - \lambda^ {*}} \quad (\theta_ {\text {实数}}, \mathrm{Im} (\lambda) > 0)
$$

将单位圆 $|z| < 1$ 映射为 $|w_{1}| < 1$ 的内部，取 $\theta = 0, \lambda = i$ 可知函数

$$
F (z) = \frac {f (z) - \mathrm{i}}{f (z) + \mathrm{i}}\tag{1}
$$

当 $\operatorname{Im}(f(z)) > 0, f(0) = \mathrm{i}$ 时在 $|z| < 1$ 内解析且满足

$$
| F (z) | <   1 (| z | <   1), \quad F (0) = 0
$$

利用 Schwarz-Pick 定理(例 6.13)，当 $|z| < 1$ 时恒有

$$
| F (z) | \leqslant | z | \quad \text {且} \quad | F ^ {\prime} (z) | \leqslant \frac {1 - | F (z) | ^ {2}}{1 - | z | ^ {2}}\tag{2}
$$

由式(1)得

$$
f (z) = \frac {\mathrm{i} (1 + F (z))}{1 - F (z)}, \quad | f (z) | = \frac {| 1 + F (z) |}{| 1 - F (z) |}
$$

$$
f ^ {\prime} (z) = \frac {2 i F ^ {\prime} (z)}{(1 - F (z)) ^ {2}}, \quad | f ^ {\prime} (z) | = \frac {2 | F ^ {\prime} (z) |}{| 1 - F (z) | ^ {2}}
$$

(i) 由式(2)及三角不等式可知, 当 $|z| < 1$ 时

$$
\frac {1 - | z |}{1 + | z |} \leqslant \frac {1 - | F (z) |}{1 + | F (z) |} \leqslant | f (z) | \leqslant
$$

$$
\frac {1 + | F (z) |}{1 - | F (z) |} \leqslant \frac {1 + | \dot {z} |}{1 - | z |}
$$

即结论(i) 成立

(ii) 同样由式(2)及三角不等式可知, 当 $|z| < 1$ 时

$$
\begin{array}{r l} | f ^ {\prime} (z) | & \leqslant \frac {2}{| 1 - F (z) | ^ {2}} \frac {1 - | F (z) | ^ {2}}{1 - | z | ^ {2}} = \\ & \frac {2}{1 - | z | ^ {2}} \frac {1 - | F (z) |}{| 1 - F (z) |} \frac {1 + | F (z) |}{| 1 - F (z) |} \leqslant \\ & \frac {2}{1 - | z | ^ {2}} \frac {1 + | F (z) |}{1 - | F (z) |} \leqslant \\ & \frac {2}{1 - | z | ^ {2}} \frac {1 + | z |}{1 - | z |} = \frac {2}{(1 - | z |) ^ {2}} \end{array}
$$

即结论(ii) 成立.

证法2 用幂级数展式结合习题四第14题的结论证明.

由 $f(z)=\sum_{n=0}^{\infty}a_{n}z^{n}$ 在 $|z|<1$ 内解析且满足条件 $\mathrm{Im}(f(z))>0$ ， $f(0)=a_{0}=i$ ，可知泰勒系数 $a_{n}$ 满足不等式 $|a_{n}|\leqslant2\mathrm{Im}(a_{c})=2(n=1,2,3,\cdots)$ 。于是当 $|z|<1$ 时

$$
\begin{array}{r l} | f (z) | & \leqslant \sum_ {n = 0} ^ {\infty} | a _ {n} | | z | ^ {n} \leqslant 1 + \sum_ {n = 1} ^ {\infty} 2 | z | ^ {n} = \frac {1 + | z |}{1 - | z |} \\ | f ^ {\prime} (z) | & = \left| \sum_ {n = 1} ^ {\infty} n a _ {n} z ^ {n - 1} \right| \leqslant \sum_ {n = 1} ^ {\infty} n | a _ {n} | | z | ^ {n - 1} \leqslant \\ & 2 \sum_ {n = 1} ^ {\infty} n | z | ^ {n - 1} = \frac {2}{(1 - | z |) ^ {2}} \end{array}\tag{1}
$$

此外由 $\operatorname{Im}(f(z)) > 0$ 可知函数

$$
F (z) = \frac {- 1}{f (z)} \quad (| z | <   1)
$$

在 $|z| < 1$ 内也解析，并且满足条件

$$
\begin{array}{r l} \operatorname{Im} (F (z)) & = \frac {\operatorname{Im} (f (z))}{| f (z) | ^ {2}} > 0 \quad (| z | <   1) \\ F (0) & = \frac {- 1}{f (0)} = \frac {- 1}{i} = i \end{array}
$$

于是对函数 $F(z)$ 应用不等式(1)便知

$$
\left| \frac {- 1}{f (z)} \right| = | F (z) | \leqslant \frac {1 + | z |}{1 - | z |} \quad (| z | <   1)
$$

或

$$
| f (z) | \geqslant \frac {1 - | z |}{1 + | z |} \quad (| z | <   1)
$$

从而结论得证.

注 方法二的证明中得到不等式(1)以后, 只须注意到要证结论(i)的左边正好是右边的倒数, 那么作辅助函数 $F(z)$ 证明结论(i)的第一个不等式是可以预料的.

例6.17 设函数 $w = f(z)$ 在单位圆 $|z| < 1$ 内解析，并且满足 $|\operatorname{Re}(f(z))| < 1$ ， $f(0) = 0$ ，试证明在 $|z| < 1$ 内恒有

(i) $|\operatorname{Re}(f(z))| \leqslant \frac{4}{\pi} \arctan |z|$ ; 

(ii) $|\operatorname{Im}(f(z))| \leqslant \frac{2}{\pi} \ln \frac{1 + |z|}{1 - |z|}$ ; 

(iii) $|f'(z)| \leqslant \frac{4}{\pi} \frac{1}{1 - |z|^2}$ . 

【分析】题目的条件等价于解析函数 $f(z)$ 构成的映射 $\omega = f(z)$ 把单位圆 $|z| < 1$ 映射为带形区域 $-1 < \operatorname{Re}(w) < 1$ 的内部，而且 $f(0) = 0$ 。对于带形区域 $-1 < \operatorname{Re}(w) < 1$ ，我们可作变换

$$
\xi = \frac {\mathrm{e} ^ {\frac {x}{2} \mathrm{i} w} - 1}{\mathrm{e} ^ {\frac {x}{2} \mathrm{i} w} + 1}
$$

将其映射为单位圆 $|\xi| < 1$ (如图11). 于是通过上述变换, 我们可将满足条件 $|\operatorname{Re}(f(z))| < 1$ 的解析函数 $f(z)$ 转化为满足条件 $|F(z)| < 1$ 的解析函数 $F(z)$ , 然后利用一些已知的结果证明此题.

证令

$$
F (z) = \frac {\mathrm{e} ^ {\frac {\pi}{2} \mathrm{i} f (z)} - 1}{\mathrm{e} ^ {\frac {\pi}{2} \mathrm{i} f (z)} - 1} \quad (| z | <   1)\tag{1}
$$

当 $|z| < 1$ 时，由 $\left|\operatorname{Re}(f(z))\right| < 1$ 可推知 $F(z)$ 在 $|z| < 1$ 内解析

并满足条件： $|F(z)| < 1 (|z| < 1)$ ， $F(0) = 0$ .

利用 Schwarz-Pick 定理(例 6.13)，当 $|z| < 1$ 时恒有

$|F(z)| \leqslant |z|$ 且 $|F'(z)| \leqslant \frac{1 - |F(z)|^{2}}{1 - |z|^{2}}$ 

(2) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/da81026e21b93965a2191e791e3a9f8ef725d9362cbb8223322f508dd8a658a2.jpg)


$$
w _ {1} = \frac {\pi}{2} i w
$$

(旋转与伸缩)

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/1d199774e40931aa05b44cd131d733022f2344ec93a322128480cfb62f3917bb.jpg)


$$
- 1 <   \operatorname{Re} (w) <   1
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/16cc10d1a09cff90f68b4fbcf5b974d449db3b6b8d4bb9345e93f9c4b84d47ff.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/e34c1b54b9834648749f9019b445d61c44cf2afd4b374c4529e5fb3c4184c190.jpg)



图11


$$
\operatorname{Im} \left(w _ {2}\right) > 0
$$

由式(1)得

$f(z) = \frac{-2\mathrm{i}}{\pi}\ln \frac{1 + F(z)}{1 - F(z)}$ 进而 $f^{\prime}(z) = \frac{-4\mathrm{i}}{\pi}\frac{F^{\prime}(z)}{1 - (F(z))^{2}}$ 

$$
\operatorname{Re} (f (z)) = \frac {2}{\pi} \arg \frac {1 + F (z)}{1 - F (z)} =
$$

$$
\frac {2}{\pi} \arctan \frac {2 \mathrm{Im} (F (z))}{1 - | F (z) | ^ {2}} \quad (\text { 见   例 } 1. 3)
$$

$$
\operatorname{Im} (f (z)) = \frac {- 2}{\pi} \ln \left| \frac {1 + F (z)}{1 - F (z)} \right|
$$

这里对数函数取主值分支是由 $f(0) = 0$ 确定的.

(i) 由式(2)可知, 当 $|z| < 1$ 时

$$
\begin{array}{r l} & {| \mathrm{Re} (f (z)) | = \frac {2}{\pi} \left| \arctan \frac {2 \mathrm{Im} (F (z))}{1 - | F (z) | ^ {2}} \right| =} \\ & {\qquad \frac {2}{\pi} \mathrm{arctan} \frac {2 | \mathrm{Im} (F (z)) |}{1 - | F (z) | ^ {2}} (\text {因} \arctan x \text {为奇函数})} \\ & {\qquad \leqslant \frac {2}{\pi} \mathrm{arctan} \frac {2 | z |}{1 - | z | ^ {2}}} \\ & {\qquad (\text {因} | \mathrm{Im} (F (z)) | \leqslant | F (z) | \leqslant | z |, \mathrm{arctan} x \text {为增}} \\ & {\qquad \text {函数}) = \frac {4}{\pi} \mathrm{arctan} | z |} \\ & {\qquad \left(\text {因} \arctan \frac {2 x}{1 - x ^ {2}} = 2 \mathrm{arctan} x, | x | <   1\right)} \end{array}
$$

故 $|\operatorname{Re}(f(z))| \leqslant \frac{4}{\pi} \arctan |z| (|z| < 1)$ , 结论 (i) 成立.

(ii) 由式(2)及三角不等式可得, 当 $|z| < 1$ 时

$$
\begin{array}{r l} \left| \operatorname{Im} (f (z)) \right| & = \frac {2}{\pi} \left| \ln \left| \frac {1 + F (z)}{1 - F (z)} \right| \right| \leqslant \\ & \frac {2}{\pi} \ln \frac {1 + | F (z) |}{1 - | F (z) |} \leqslant \frac {2}{\pi} \ln \frac {1 + | z |}{1 - | z |} \end{array}
$$

结论(ii) 成立.

(iii) 由式(2)及三角不等式可知, 当 $|z| < 1$ 时

$$
\begin{array}{r l} | f ^ {\prime} (z) | & = \frac {4}{\pi} \frac {| F ^ {\prime} (z) |}{| 1 - (F (z)) ^ {2} |} \leqslant \\ & \frac {4}{\pi} \frac {1}{1 - | z | ^ {2}} \frac {1 - | F (z) | ^ {2}}{| 1 - (F (z)) ^ {2} |} \leqslant \frac {4}{\pi} \frac {1}{1 - | z | ^ {2}} \end{array}
$$

结论(iii) 得证.

例6.18 设函数 $w = g(z)$ 在单位圆 $|z| < 1$ 内解析，并且满足条件 $\operatorname{Re}(g(z)) < A(|z| < 1)$ ，试证明在 $|z| < 1$ 内恒有

$$
\vert g (z) - g (0) \vert \leqslant \frac {2 \vert z \vert \operatorname{Re} (A - g (0))}{1 - \vert z \vert}
$$

【分析】利用分式线性变换,可以把满足条件 $\mathrm{Re}(g(z))<A$ 的函数 $g(z)$ 转化为满足条件 $|F(z)|<1$ 的函数 $F(z)$ ,然后由 $F(z)$ 的性质来推导 $g(z)$ 所具有的特征,也可直接利用一些结论.

事实上，当 $|z| < 1$ 时

$$
\operatorname{Re} (g (z)) <   A \Leftrightarrow \operatorname{Re} (A - g (z)) > 0 \Leftrightarrow \operatorname{Im} \left\{\mathrm{i} (A - g (z)) \right\} > 0
$$

这样我们可类似于例6.16，用两种方法证明此题。

证法1 令 $f(z) = \mathrm{i}(A - g(z))$ ，当 $|z| < 1$ 时由 $\operatorname{Re}(g(z)) < A$ 可知

$\operatorname{Im}(f(z)) > 0, f(0) = \mathrm{i}(A - g(0)), A$ 为实数

于是(参见例 6.16 证明中的证法 1)

$$
w _ {1} = \mathrm{e} ^ {\mathrm{i} \theta} \frac {f (z) - \lambda}{f (z) - \lambda_ {z} ^ {*}} (\theta \text {为实数，} \operatorname{Im} (\lambda) > 0)
$$

将单位圆 $|z| < 1$ 映射为 $|\omega_1| < 1$ 的内部.

取 $\theta = 0, \lambda = \mathrm{i}(A - g(0))$ ，可知函数

$$
F (z) = \frac {f (z) - \mathrm{i} (A - g (0))}{f (z) + \mathrm{i} (A - g ^ {*} (0))} = \frac {g (0) - g (z)}{2 A - g (z) - g ^ {*} (0)}\tag{1}
$$

当 $\operatorname{Re}(g(z)) < A$ 时在 $|z| < 1$ 内解析且满足

$$
| F (z) <   1 \quad (| z | <   1), \quad F (0) = 0
$$

利用 Schwarz 引理(见例 5.7 或例 6.13)，当 $|z| < 1$ 时恒有

$$
\vert F (z) \vert \leqslant \vert z \vert\tag{2}
$$

由式(1)解出 $g(z)$ 得

$$
g (z) = \frac {(2 A - g ^ {*} (0)) F (z) - g (0)}{F (z) - 1}
$$

$$
g (z) - g (0) = \frac {(2 A - g ^ {*} (0) - g (0)) F (z)}{F (z) - 1}
$$

由(2)及三角不等式可知，当 $|z| < 1$ 时

$$
\begin{array}{r l} | g (z) - g (0) | & = \frac {2 [ A - \operatorname{Re} (\bar {g} (0)) ] | F (z) |}{| 1 - F (z) |} \leqslant \\ & \frac {2 \operatorname{Re} (A - g (0)) | z |}{1 - | z |} \end{array}
$$

证法2 令 $f(z) = A - g(z)$ ，易知 $f(z)$ 在 $|z| < 1$ 内解析，等价地

$$
f (z) = \sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} (0)}{n !} z ^ {n} \stackrel {\text { def }} {=} \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} \quad (| z | <   1)
$$

当 $|z| < 1$ 时，由于 $\operatorname{Re}(g(z)) < A \Leftrightarrow \operatorname{Re}(f(z)) > 0$ ，那么由例4.19的结论可知泰勒系数 $a_n$ 满足不等式

$$
\left| a _ {n} \right| \leqslant 2 \mathrm{Re} (a _ {0}) = 2 \mathrm{Re} (A - g (0)), (n = 1, 2; 3, \dots)
$$

于是当 $|z| < 1$ 时

$$
\begin{array}{r l} | g (z) - g (0) | & = | f (z) - f (0) | = \left| \sum_ {n = 1} ^ {\infty} a _ {n} z ^ {n} \right| \leqslant \\ & \sum_ {n = 1} ^ {\infty} | a _ {n} | | z | ^ {n} \leqslant 2 \mathrm{Re} (A - g (0)) \sum_ {n = 1} ^ {\infty} | z | ^ {n} = \\ & \frac {2 \mathrm{Re} (A - g (0)) | z |}{1 - | z |} \end{array}
$$

## 二、习题六

1. 求映射 $w = \frac{1}{z}$ 与 $w = e^z$ 在点 $z_0 = 1 + i$ 处的伸缩率和旋转角，并说明它们将 $z$ 平面的哪一部分放大？哪一部分缩小？

2. 试证明在映射 $w = \cos z$ 之下，互相正交的直线族 $\operatorname{Re}(z) = c_1$ 与 $\operatorname{Im}(z) = c_2$ 依次映射成互相正交的双曲线族 $\frac{u^2}{\cos^2 c_1} - \frac{v^2}{\sin^2 c_1} = 1$ 与椭圆族 $\frac{u^2}{\cosh^2 c_2} + \frac{v^2}{\sinh^2 c_2} = 1.$ 

3. 若点 $z$ 沿着圆周 $|z| = r$ 运动，角速度为1，试证明在解析函数 $w = f(z)$ 的映射之下， $w$ 平面上的向径 $\overrightarrow{ow}$ 的角速度为 $\operatorname{Re}\left\{\frac{zf'(z)}{f(z)}\right\}$ .

4. 设 $w_{1}(z) = \frac{a_{1}z + b_{1}}{c_{1}z + d_{1}}, w_{2}(z) = \frac{a_{2}z + b_{2}}{c_{2}z + d_{2}}$ ，试证明当且仅当存在非零复数 $\lambda$ ，使 $a_{2} = \lambda a_{1}, b_{2} = \lambda b_{1}, c_{2} = \lambda c_{1}, d_{2} = \lambda d_{1}$ 时 $w_{1}(z) = w_{2}(z)$ .

5. 下列各题中，给出了三对对应点 $z_{1} \leftrightarrow w_{1}, z_{2} \leftrightarrow w_{2}, z_{3} \leftrightarrow w_{3}$ 的具体数值，试写出相应的分式线性变换，并指出此变换把通过 $z_{1}, z_{2}, z_{3}$ 的圆周的内部，或直线左边（顺着 $z_{1}, z_{2}, z_{3}$ 观察）变成什么区域。

(1) $1 \leftrightarrow 1, i \leftrightarrow 0, -i \leftrightarrow -1;$ 

(2) $1 \leftrightarrow \infty, i \leftrightarrow -1, -1 \leftrightarrow 0$ ; 

(3) $\infty \leftrightarrow 0, i \leftrightarrow i, 0 \leftrightarrow \infty$ ; 

(4) $\infty \leftrightarrow 0, 0 \leftrightarrow 1, 1 \leftrightarrow \infty$ . 

6. 如果分式线性变换 $w = \frac{az + b}{cz + d}$ 将单位圆周 $|z| = 1$ 映射为直线，那么系数 $a, b, c, d$ 应满足什么条件？

7. 根据例 1.9, 证明 $z_{1}$ 与 $z_{2}$ 是关于圆周

$$
\left| \frac {z - z _ {1}}{z - z _ {2}} \right| = k \quad (0 <   k \neq 1)
$$

的对称点.

8. 试求将圆域 $|z| < \rho$ 映射成圆域 $|w| < R$ 的分式线性变换。

9. 求将上半平面 $\operatorname{Im}(z) > 0$ 映射成圆域 $|w - w_0| < R$ 且满足条件 $w(i) = w_0, w'(i) > 0$ 的分式线性变换 $w(z)$ .

10. 求把圆域 $|z - 4\mathrm{i}| < 2$ 映射成半平面 $v > u$ 且满足条件 $w(4\mathrm{i}) = -4, w(2\mathrm{i}) = 0$ 的分式线性变换 $w(z)$ .

11. 试求以下区域到上半平面的一个映射：

(1) $|z| > 1$ 且 $\operatorname{Im}(z) < 1$ ;

(2) $|z| < 1$ 且 $|z - 1| < 1$ ;

(3) $|z| > 2$ 且 $|z - 3| > 1$ ;

(4) $|z| > 2$ 且 $0 < \mathrm{Arg}z < \frac{3\pi}{2}$ 

12. 求把具有割痕: $z = t + t\mathrm{i}(|t| \geqslant 1)$ 的扩充 $z$ 平面映射成上半平面 $\operatorname{Im}(w) > 0$ 的一个映射.

13. 在映射 $w = \frac{\mathrm{i}}{z}$ 之下，试求半带形区域： $\operatorname{Re}(z) > 0, 0 < \operatorname{Im}(z) < 1$ 的像。

14. 变换 $w = \frac{4z^2}{(1 + z^2)^2}$ 是由下列三种特殊的变换复合而成：

$$
z _ {1} = - \frac {1}{2} \left(z + \frac {1}{z}\right), z _ {2} = \frac {1}{z _ {1}}, w = z _ {2} ^ {2}
$$

试证此变换将上半单位圆： $|z| < 1$ 且 $\operatorname{Im}(z) > 0$ 映射成除去正实轴的 $w$ 平面，而 $z = 0,1,i$ 与 $w = 0,1,\infty$ 分别相对应。

15. 称数值

$$
\frac {(z _ {1} - z _ {2}) (z _ {3} - z _ {4})}{(z _ {1} - z _ {3}) (z _ {2} - z _ {4})}
$$

为4个相异点 $z_{1}, z_{2}, z_{3}, z_{4}$ 的交比，记为 $(z_{1}, z_{2}, z_{3}, z_{4})$ 。试证明

(i) 任意变更它们的次序, 但只有6个不同的交比. 若 $\lambda$ 是其中的一个, 那么其余的是 $\frac{1}{\lambda}, 1 - \lambda, \frac{1}{1 - \lambda}, \frac{\lambda}{\lambda - 1}, \frac{\lambda - 1}{\lambda}$ ,

(ii) 作两个圆周 $|z| = 1$ 与 $|z - 1| = 1$ , 令其交点为 $z_{1}$ 和 $z_{2}$ (如图12), 试由反演变换说明, 若 $\lambda$ 位于区域 $A$ , 则其余5个交比分别位于区域 $B, C, D, E, F$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/1d9660b26289fca238e573cb2a7a7fce3bd30f84fd1a9fce9b0061071e41f61c.jpg)



图 12


(iii) 在分式线性变换下, 4 个点的交比不变 (保交比性).

16. 适合方程 $f(z) = z$ 的点 $z_0$ 称为映射 $w = f(z)$ 的不动点。设 $z_1 \neq z_2, z_1 \neq \infty, z_2 \neq \infty$ ，试证以 $z_1$ 与 $z_2$ 为不动点的分式线性变换可以写成。

$$
\frac {w - z _ {1}}{w - z _ {2}} = k \frac {z - z _ {1}}{z - z _ {2}}
$$

其中 $k$ 是非零复常数，

17. 设函数 $w = f(z)$ 在 $|z| < 1$ 内解析且满足 $\operatorname{Re}(f(z)) > 0(|z| < 1)$ ，如果 $f(0)$ 为实数，证明在 $|z| < 1$ 内恒有

$$
f (0) \frac {1 - | z |}{1 + | z |} \leqslant \operatorname{Re} (f (z)) \leqslant f (0) \frac {1 + | z |}{1 - | z |}
$$

(ii) $|\operatorname{Im}(f(z))| \leqslant \frac{2f(0)|z|}{1 - |z|^2}$ 

$$
f (0) \frac {1 - | z |}{1 + | z |} \leqslant | f (z) | \leqslant f (0) \frac {1 + | z |}{1 - | z |}
$$

18. 设函数 $w = f(z)$ 在 $|z| < 1$ 内解析，并且满足 $|f(z)| < 1(|z| < 1)$ ， $f(0) = 0$ ，试证明在 $|z| < 1$ 内恒有

$$
| f ^ {\prime} (z) | \leqslant \left\{ \begin{array}{l l} 1, & \text {当} | z | \leqslant \sqrt {2} - 1 \\ \frac {(1 + | z | ^ {2}) ^ {2}}{4 | z | (1 - | z | ^ {2})}, & \text {当} \sqrt {2} - 1 \leqslant | z | <   1 \end{array} \right.
$$

## 第七章 傅里叶变换

## 一、典型题分析

例7.1 设 $f(t)$ 满足傅氏积分定理的条件，试证明：

$$
f (t) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t d \omega + \frac {2}{\pi} \int_ {0} ^ {+ \infty} b (\omega) \sin \omega t d \omega
$$

其中

$$
a (\omega) = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} f (r) \cos \omega r d \tau , b (\omega) = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} f (\tau) \sin \omega r d \tau
$$

(ii) 再若 $f(t)$ 为奇函数，则有（正弦傅氏积分公式）

$$
f (t) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} b (\omega) \sin \omega t d \omega
$$

其中

$$
b (\omega) = \int_ {0} ^ {+ \infty} f (\tau) \sin \omega \tau d \tau
$$

(iii) 再若 $f(t)$ 为偶函数, 则有 (余弦傅氏积分公式)

$$
f (t) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t d \omega
$$

其中

$$
a (\omega) = \int_ {0} ^ {+ \infty} f (\tau) \cos \omega \tau d \tau
$$

【分析】在傅氏积分定理的条件下，有重要的傅氏积分公式：

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) e ^ {- i \omega \tau} d \tau \right] e ^ {i \omega t} d \omega\tag{1}
$$

其中左端的 $f(t)$ 在它的间断点 $t$ 处应该用 $\frac{1}{2}\{f(t + 0) + f(t - 0)\}$ 来代替，利用欧拉公式以及奇偶函数的积分性质，上面复数形式的傅氏积分公式(1)还可写成三角形式：

$$
f (t) = \frac {1}{\pi} \int_ {0} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) \cos \omega (t - \tau) d \tau \right] d \omega\tag{2}
$$

由此公式容易得到要证结论.

证 (i) 利用差角余弦公式, 式(2) 还可写成

$$
\begin{array}{r l} f (t) & = \frac {1}{\pi} \int_ {0} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) (\cos \omega t \cos \omega \tau + \sin \omega t \sin \omega \tau) d \tau \right] d \omega = \\ & \frac {1}{\pi} \left\{\int_ {0} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) \cos \omega \tau d \tau \right] \cos \omega t d \omega + \right. \\ & \left. \int_ {0} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) \sin \omega \tau d \tau \right] \sin \omega t d \omega \right\} = \\ & \frac {2}{\pi} \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t d \omega + \frac {2}{\pi} \int_ {0} ^ {+ \infty} b (\omega) \sin \omega t d \omega \end{array} \tag {3}
$$

其中

$$
a (\omega) = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} f (\tau) \cos \omega \tau \mathrm{d} \tau , b (\omega) = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} f (\tau) \sin \omega \tau \mathrm{d} \tau\tag{4}
$$

(ii) 当 $f(t)$ 为奇函数时，(4) 式的第一式中被积函数为奇函数，第二式中被积函数为偶函数，于是由奇偶函数的积分性质可得

$$
a (\omega) = 0, b (\omega) = \int_ {0} ^ {+ \infty} f (\tau) \sin \omega \tau d \tau
$$

从而由式(3)即知结论(ii).

(iii) 当 $f(t)$ 为偶函数时, 则同上由式(4)可知

$$
a (\omega) = \int_ {0} ^ {+ \infty} f (\tau) \cos \omega \tau \mathrm{d} \tau , b (\omega) = 0
$$

从而由式(3)即得结论(iii).

注 从上面证明过程不难看出, 结论(i)、(ii)及(iii)中左端的函数 $f(t)$ 在它的间断点 $t$ 处, 应该用 $\frac{f(t+0)+f(t-0)}{2}$ 来代替, 这一点我们要多加

注意.

例7.2 求函数 $f(t) = \mathrm{e}^{-|t|}\cos t$ 的傅氏变换，并证明

$$
\int_ {0} ^ {+ \infty} \frac {\omega^ {2} + 2}{\omega^ {4} + 4} \cos \omega t d \omega = \frac {\pi}{2} e ^ {- | t |} \cos t
$$

【分析】利用傅氏积分公式,可以建立函数 $f(t)$ (像原函数)与其傅氏变换 $F(\omega)$ (像函数)的相互表达式(或说 $F(\omega)$ 与 $f(t)$ 构成一个傅氏变换对):

$$
F (\omega) = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t\tag{1}
$$

$$
f (t) = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {i \omega t} d \omega\tag{2}
$$

若由式(1)求出了函数 $f(t)$ 的傅氏变换, 那么式(2)也就给出了 $f(t)$ 的傅氏积分表达式或一个含参变量广义积分的结果.

解 由式(1)，函数 $f(t) = \mathrm{e}^{-|t|}\cos t$ 的傅氏变换为

$$
\begin{array}{r l} F (\omega) & = \int_ {- \infty} ^ {+ \infty} e ^ {- | t |} \cos t e ^ {- i \omega t} d t = \\ & \int_ {- \infty} ^ {+ \infty} e ^ {- | t |} \frac {e ^ {i t} + e ^ {- i t}}{2} e ^ {- i \omega t} d t = \\ & \frac {1}{2} \left\{\int_ {- \infty} ^ {0} e ^ {[ 1 + i (1 - \omega) ] t} d t + \int_ {- \infty} ^ {0} e ^ {[ 1 - i (1 + \omega) ] t} d t + \right. \\ & \left. \int_ {0} ^ {+ \infty} e ^ {[ - 1 + (1 - \omega) i ] t} + \int_ {0} ^ {+ \infty} e ^ {- [ 1 + (1 + \omega) i ] t} d t \right\} = \\ & \frac {1}{2} \left\{\frac {1}{1 + i (1 - \omega)} + \frac {1}{1 - i (1 + \omega)} + \right. \\ & \left. \frac {1}{1 - (1 - \omega) i} + \frac {1}{1 + (1 + \omega) i} \right\} = \\ & \frac {1}{1 + (1 - \omega) ^ {2}} + \frac {1}{1 + (1 + \omega) ^ {2}} = \frac {2 (\omega^ {2} + 2)}{\omega^ {4} + 4} \end{array}
$$

再由式(2)，注意到 $f(t) = \mathrm{e}^{-|t|}\cos t$ 是 $t$ 的连续偶函数，可得

$$
\mathrm{e} ^ {- \mathrm{i} t} \cos t = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {2 (\omega^ {2} + 2)}{\omega^ {4} + 4} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega =
$$

$$
\frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\omega^ {2} + 2}{\omega^ {4} + 4} \cos \omega t d \omega
$$

故

$$
\int_ {0} ^ {+ \infty} \frac {\omega^ {2} + 2}{\omega^ {4} + 4} \cos \omega t d \omega = \frac {\pi}{2} e ^ {- | t |} \cos t
$$

注1 由公式(1)与(2)计算广义积分时, 常用到欧拉公式, 奇偶函数的积分性质以及指数函数的极限如 $\lim_{t \to -\infty} e^{(a + ib)t} = 0 (a, b, t$ 为实数且 $a > 0$ , $\lim_{t \to +\infty} e^{(a + ib)t} = 0 (a, b, t$ 为实数且 $a < 0$ ) 等.

注2 对于具有奇偶性的函数 $f(t)$ , 类似地可利用正弦或余弦傅氏积分公式建立相应的正弦或余弦傅氏变换. 例如由例7.1结论(ii)与(iii)可知: 若 $f(t)$ 为奇函数, 则有(正弦傅氏变换对).

$$
F _ {s} (\omega) = \int_ {0} ^ {+ \infty} f (t) \sin \omega t \mathrm{d} t (\text {奇函数})\tag{3}
$$

$$
f (t) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} F _ {t} (\omega) \sin \omega t d \omega\tag{4}
$$

若 $f(t)$ 为偶函数，则有（余弦傅氏变换对）

$$
F _ {c} (\omega) = \int_ {0} ^ {+ \infty} f (t) \mathrm{cos} \omega t \mathrm{d} t (\text {偶函数})\tag{5}
$$

$$
f (t) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} F _ {r} (\omega) \cos \omega t d \omega\tag{6}
$$

比较像函数 $F(\omega), F_{t}(\omega)$ 及 $F_{c}(\omega)$ 可知：当 $f(t)$ 为奇函数时 $F(\omega) = -2\mathrm{i}F_{t}(\omega)$ ，而当 $f(t)$ 的偶函数时 $F(\omega) = 2F_{c}(\omega)$ . 若 $f(t)$ 只在 $(0, +\infty)$ 上有定义，且满足傅氏积分定理的条件，则只要作偶式（或奇式）延拓，便可得到 $f(t)$ 的余弦（或正弦）傅氏变换。7.2题也可用公式(5)与(6)去完成。

例7.3 设

$$
f (t) = \left\{ \begin{array}{l l} 1, & | t | \leqslant 1 \\ 0, & | t | > 1 \end{array} \right.
$$

试求 $f(t)$ 的傅氏变换，并推证

$$
\int_ {0} ^ {+ \infty} \frac {\sin \omega \cos \omega t}{\omega} d \omega = \left\{ \begin{array}{l l} \frac {\pi}{2}, & | t | <   1 \\ \frac {\pi}{4}, & | t | = 1 \\ 0, & | t | > 1 \end{array} \right.
$$

解 不难看出 $f(-t) = f(t)$ ，函数 $f(t)$ 是 $t$ 的偶函数。于是

$$
\begin{array}{r l} {F (\omega) = \mathcal {F} [ f (t) ] = 2 F _ {c} (\omega) = 2 \int_ {0} ^ {+ \infty} f (t) \mathrm{cos} \omega t \mathrm{d} t =} & \\ {2 \int_ {0} ^ {1} \mathrm{cos} \omega t \mathrm{d} t = \frac {2 \mathrm{sin} \omega}{\omega} (\text {偶函数})} & \end{array}
$$

即 $f(t)$ 的傅氏变换为 $\frac{2\sin\omega}{\omega}$ , 再由傅氏逆变换公式

$$
\begin{array}{r l} f (t) & = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {i \omega t} d \omega = \\ & \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {2 \sin \omega}{\omega} e ^ {i \omega t} d \omega = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega}{\omega} \cos \omega t d \omega \end{array}\tag{1}
$$

也可直接用例7.2中式(6). 注意到 $t_0 = \pm 1$ 为 $f(t)$ 的间断点，并且 $\frac{1}{2}\{f(t_0 + 0) + f(t_0 - 0)\} = \frac{1}{2}$ ，由(1)式可得

$$
\frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega \cos \omega t}{\omega} \mathrm{d} \omega = \left\{ \begin{array}{l l} 1, & | t | <   1 \\ \frac {1}{2}, & | t | = 1 \\ 0, & | t | > 1 \end{array} \right.
$$

或者

$$
\int_ {0} ^ {+ \infty} \frac {\sin \omega \cos \omega t}{\omega} \mathrm{d} w = \left\{ \begin{array}{l l} \frac {\pi}{2}, & | t | <   1 \\ \frac {\pi}{4}, & | t | = 1 \\ 0, & | t | > 1 \end{array} \right.
$$

例7.4 设 $\mathcal{F}[f(t)] = F(\omega)$ , $a$ 为非零常数, 试证明:

(i) $\mathcal{F}[f(at - t_0)] = \frac{1}{|a|} F\left(\frac{\omega}{a}\right)e^{-i\frac{\omega}{a} t_0};$ 

(ii) $\mathcal{F}[f(t_0 - at)] = \frac{1}{|a|} F\left[\frac{-\omega}{a}\right)\mathrm{e}^{-i\frac{\omega}{a} t_0}$ 

证 (i) 按傅氏变换的定义

$$
\mathcal {F} [ f (a t - t _ {0}) ] = \int_ {- \infty} ^ {+ \infty} f (a t - t _ {0}) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t
$$

作积分变量代换 $x = at - t_0$ 可知，当 $a > 0$ 时

$$
\begin{array}{r l} \mathcal {F} [ f (a t - t _ {0}) ] & = \int_ {- \infty} ^ {+ \infty} f (x) e ^ {- i \omega \frac {x + t _ {0}}{a}} \frac {\mathrm{d} x}{a} = \\ & \frac {e ^ {- i \frac {\omega t _ {0}}{a}}}{a} \int_ {- \infty} ^ {+ \infty} f (x) e ^ {- i (\frac {\omega}{a}) x} \mathrm{d} x = \\ & \frac {1}{a} F \left(\frac {\omega}{a}\right) e ^ {- i \frac {\omega}{a} t _ {0}}. \end{array}
$$

当 $a < 0$ 时

$$
\begin{array}{r l} \mathcal {F} [ f (a t - t _ {0}) ] & = \int_ {+ \infty} ^ {- \infty} f (x) \mathrm{e} ^ {- \mathrm{i} \omega \frac {x + t _ {0}}{a}} \frac {\mathrm{d} x}{a} (\text {交换积分限后同上}) = \\ & - \int_ {- \infty} ^ {+ \infty} f (x) \mathrm{e} ^ {- \mathrm{i} \omega \frac {x + t _ {0}}{a}} \frac {\mathrm{d} x}{a} = \\ & - \frac {1}{a} F \left(\frac {\omega}{a}\right) \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{a} t _ {0}} \end{array}
$$

故

$$
\mathcal {F} [ f (a t - t _ {0}) ] = \frac {1}{| a |} F \left(\frac {\omega}{a}\right) \mathrm{e} ^ {- i \frac {\omega}{a} t _ {0}}
$$

(ii) 与(i) 类似, 作变量代换 $x = t_0 - at$ , 当 $a > 0$ 时

$$
\begin{array}{r l} \mathcal {F} [ f (t _ {0} - a t) ] & = \int_ {- \infty} ^ {+ \infty} f (t _ {0} - a t) e ^ {- i \omega t} d t = \\ & - \int_ {+ \infty} ^ {- \infty} f (x) e ^ {- i \omega \frac {t _ {0} - x}{a}} \frac {d x}{a} = \\ & \frac {e ^ {- i \frac {\omega}{a} t _ {0}}}{a} \int_ {- \infty} ^ {+ \infty} f (x) e ^ {- i (\frac {- \omega}{a}) ^ {2}} d x = \\ & \frac {1}{a} F \left(\frac {- \omega}{a}\right) e ^ {- i (\frac {\omega}{a}) t _ {0}} \end{array}
$$

当 $a < 0$ 时

$$
\begin{array}{r l} \mathcal {F} [ f (t _ {0} - a t) ] & = \int_ {- \infty} ^ {+ \infty} f (t _ {0} - a t) e ^ {- i \omega t} d t = \\ & - \int_ {- \infty} ^ {+ \infty} f (x) e ^ {- i \omega \frac {t _ {0} - x}{a}} \frac {d x}{a} = \\ & - \frac {1}{a} F \left(\frac {- \omega}{a}\right) e ^ {- i \frac {\omega}{a} t _ {0}}. \end{array}
$$

故：

$$
\mathcal {F} [ f (t _ {0} - a t) ] = \frac {1}{| a |} F \left(- \frac {\omega}{a}\right) e ^ {- i \frac {\omega}{a} t _ {0}}
$$

注 上述结论(i)隐含着傅氏变换的拉移性质 $(a=1)$ 及相似性质 $(t_{0}=0)$ ，而结论(ii)隐含着傅氏变换的翻转性质 $(a=1,t_{0}=0)$ .

例7.5 若 $F(\omega) = \mathcal{F}[f(t)]$ ，证明：

(i) $\mathcal{F}[f(1)\cos\omega_0t] = \frac{1}{2} [F(\omega - \omega_0) + F(\omega + \omega_0)]$ ; 

(ii) $\mathcal{F}[f(t)\sin\omega_0t] = \frac{1}{2k} [F(\omega - \omega_0) - F(\omega + \omega_0)]$ 

证 由欧拉公式及像函数的位移性质

$$
\begin{array}{r l} & {\mathcal {F} [ f (t) \mathrm{cos} \omega_ {0} t ] = \mathcal {F} \Big [ f (t) \frac {\mathrm{e} ^ {\mathrm{i} \omega_ {0} t} + \mathrm{e} ^ {- \mathrm{i} \omega_ {0} t}}{2} \Big ] (\text {用线性性质}) =} \\ & {\qquad \frac {1}{2} \{\mathcal {F} [ f (t) \mathrm{e} ^ {\mathrm{i} \omega_ {0} t} ] + \mathcal {F} [ f (t) \mathrm{e} ^ {- \mathrm{i} \omega_ {0} t} ] \} =} \\ & {\qquad \frac {1}{2} \{F (\omega - \omega_ {0}) + F (\omega + \omega_ {0}) \}} \end{array}
$$

同理

$$
\begin{array}{r l} \mathcal {F} [ f (t) \sin \omega_ {0} t ] & = \mathcal {F} \left[ f (t) \frac {\mathrm{e} ^ {\mathrm{i} \omega_ {0} t} - \mathrm{e} ^ {- \mathrm{i} \omega_ {0} t}}{2 \mathrm{i}} \right] = \\ & \frac {1}{2 \mathrm{i}} \left\{\mathcal {F} [ f (t) \mathrm{e} ^ {\mathrm{i} \omega_ {0} t} ] - \mathcal {F} [ f (t) \mathrm{e} ^ {- \mathrm{i} \omega_ {0} t} ] \right\} = \\ & \frac {1}{2 \mathrm{i}} \left\{F (\omega - \omega_ {0}) - F (\omega + \omega_ {0}) \right\} \end{array}
$$

注 此题的结论将求函数 $f(t)\cos \omega_0 t$ 与 $f(t)\sin \omega_0 t$ 的傅氏变换问题转化为求函数 $f(t)$ 的傅氏变换问题。例如由 $\mathcal{F}[u(t)] = \frac{1}{i\omega} + \pi \delta(\omega)$ 及上面结论(ii)可知

$$
\begin{array}{r l} \mathcal {P} [ u (t) \sin \omega_ {0} t ] & = \frac {1}{2 \mathrm{i}} \left\{\frac {1}{\mathrm{i} (\omega - \omega_ {0})} + \pi \delta (\omega - \omega_ {0}) - \right. \\ & \left[ \frac {1}{\mathrm{i} (\omega + \omega_ {0})} + \pi \delta (\omega + \omega_ {0}) \right] \Bigg \} = \\ & \frac {\omega_ {0}}{\omega_ {0} ^ {2} - \omega^ {2}} + \frac {\pi}{2 \mathrm{i}} [ \delta (\omega - \omega_ {0}) - \delta (\omega + \omega_ {0}) ] \end{array}
$$

例7.6 设 $F_{1}(\omega) = \mathcal{F}[f_{1}(t)], F_{2}(\omega) = \mathcal{F}[f_{2}(t)]$ ，证明

$$
\mathcal {F} \left[ f _ {1} (t) f _ {2} (t) \right] = \frac {1}{2 \pi} F _ {1} (\omega) * F _ {2} (\omega)
$$

【分析】不难看出，要证明 $\mathcal{F}[f_1(t) f_2(t)] = \frac{1}{2\pi} F_1(\omega) * F_2(\omega)$ ，只需证明

$$
\frac {1}{2 \pi} \mathcal {F} ^ {- 1} \left[ (F _ {1} \omega) * F _ {2} (\omega) \right] = f _ {1} (t) f _ {2} (t)
$$

这样可参考卷积定理的证明方法完成此题.

证 由傅氏逆变换的公式及卷积的定义得

$$
\begin{array}{r l} \frac {1}{2 \pi} \mathcal {F} ^ {- 1} [ F _ {1} (\omega) * F _ {2} (\omega) ] & = \frac {1}{(2 \pi) ^ {2}} \int_ {- \infty} ^ {+ \infty} [ F _ {1} (\omega) * F _ {2} (\omega) ] e ^ {i \omega t} d \omega = \\ & \quad \frac {1}{(2 \pi) ^ {2}} \int_ {- \infty} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} F _ {1} (\tau) F _ {2} (\omega - \tau) d \tau \right] e ^ {i \omega t} d \omega \end{array}
$$

将累次积分化为重积分

$$
\text {上式} = \frac {1}{(2 \pi) ^ {2}} \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} F _ {1} (\tau) \mathrm{e} ^ {\mathrm{i} \pi t} F _ {2} (\omega - \tau) \mathrm{e} ^ {\mathrm{i} (\omega - \tau) t} \mathrm{d} \tau \mathrm{d} \omega
$$

变形后再化为累次积分，并令 $x = \omega -\tau$ 

$$
\begin{array}{r l} \text {上式} & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {1} (\tau) \mathrm{e} ^ {\mathrm{i} \alpha t} \left[ \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {2} (\omega - \tau) \mathrm{e} ^ {\mathrm{i} (\omega - \tau) t} \mathrm{d} \omega \right] \mathrm{d} \tau = \\ & \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {1} (\tau) \mathrm{e} ^ {\mathrm{i} x t} \mathrm{d} \tau   \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {2} (x) \mathrm{e} ^ {\mathrm{i} x t} \mathrm{d} x = \\ & f _ {1} (t)   f _ {2} (t) \end{array}
$$

结论成立：

例 7.7 求下列函数的傅氏变换：

(1) 符号函数 $\mathrm{sign}(t)=\frac{t}{|t|}=\left\{\begin{aligned}-1,t&<0\\ 1,t&>0\end{aligned}\right.$ ;

(2) $f(t) = \sin^3 t;$ 

$$
\begin{array}{r l} f (t) & = \frac {1}{2} \left[ \delta (t + a) + \delta (t - a) + \right. \\ & \left. \delta \left(t + \frac {a}{2}\right) + \delta \left(t - \frac {a}{2}\right) \right]; \end{array} \tag {3}
$$

(4) $f(t) = \mathrm{e}^{\mathrm{i}\omega_0t}u(t - t_0)$ . 

【分析】求函数傅氏变换(或傅氏逆变换)的方法,一是用傅氏变换的定义(直接法),二是用傅氏变换的性质(间接法),间接法要求掌握傅氏变换的几个重要性质(包括卷积定理)以及一些常见函数(如 $u(t)$ , $\delta(t)$ 等)的傅氏变换.

解 (1) 解法 1 利用 $\mathcal{F}[u(t)] = \frac{1}{\mathrm{i}\omega} + \pi \delta(\omega)$ . 把函数 $\operatorname{sign}(t)$ 与 $u(t)$ 作比较, 不难看出

$$
\operatorname{sign} (t) = u (t) - u (- t)
$$

于是利用单位阶跃函数的傅氏变换可知

$\mathcal{F}[\mathrm{sign}(t)] = \mathcal{F}[u(t)] - \mathcal{F}[u(-t)]$ （线性性质） $= \frac{1}{\mathrm{i}\omega} + \pi \delta (\omega) - \left[\frac{1}{\mathrm{i}(-\omega)} + \right.$ $\pi \delta (-\omega)]$ （翻转性质） $= \frac{2}{\mathrm{i}\omega} + \pi [\delta (\omega) - \delta (-\omega)] = \frac{2}{\mathrm{i}\omega} (\delta (\omega)$ 为偶函数）

解法2 注意到 $t = 0$ 是 $f(t) = \mathrm{sign}(t)$ 的间断点， $f(0 - 0) = -1, f(0 + 0) = 1$ ，若记 $\mathcal{F}[\mathrm{sign}(t)] = F(\omega)$ ，那么 $f(t) = \mathrm{sign}(t) = \mathcal{F}^{-1}[F(\omega)]$ 在 $t = 0$ 点的值应理解为 $\frac{1}{2}\{f(0 - 0) + f(0 + 0)\} = 0$ 。于是当 $t = 0$ 时令 $f(0) = 0$ ，即令

$$
\operatorname{sign} (t) = \left\{ \begin{array}{c c} - 1, & t <   0 \\ 0, & t = 0 \\ 1, & t > 0 \end{array} \right.
$$

这样函数 $\delta(t)$ 在 $t = 0$ 处跳跃2个单位，并且不难验证

$$
\frac {\mathrm{d} \operatorname{sign} (t)}{\mathrm{d} t} = 2 \delta (t)
$$

即符号函数对 $t$ 的导数等于 $2\delta(t)$ ，利用微分性质及 $\delta(t)$ 的傅氏变

换得

$$
\mathcal {F} \left[ \frac {\mathrm{d}}{\mathrm{d} t} \mathrm{sign} (t) \right] = \mathrm{i} \omega \mathcal {F} [ \mathrm{sign} (t) ] = \mathcal {F} [ 2 \delta (t) ] = 2
$$

故

$$
\mathcal {F} [ \operatorname{sign} (t) ] = \frac {2}{\mathrm{i} \omega}
$$

(2) 由 $\mathcal{F}[1] = 2\pi \delta(\omega)$ 及例7.5结论(ii)可知

$$
\mathcal {F} [ \sin \omega_ {0} t ] = \pi \mathrm{i} [ \delta (\omega + \omega_ {0}) - \delta (\omega - \omega_ {0}) ]
$$

再由三角公式 $\sin^3 t = \frac{3}{4}\sin t - \frac{1}{4}\sin 3t$ 可得

$$
\begin{array}{r l} \mathcal {F} [ \sin^ {3} t ] & = \frac {3}{4} \mathcal {F} [ \sin t ] - \frac {1}{4} \mathcal {F} [ \sin 3 t ] = \\ & \frac {3 \pi i}{4} [ \delta (\omega + 1) - \delta (\omega - 1) ] - \\ & \frac {\pi i}{4} [ \delta (\omega + 3) - \delta (\omega - 3) ] \end{array}
$$

故

$$
\begin{array}{r l} \mathcal {F} [ \sin^ {3} t ] & = \frac {\pi \mathrm{i}}{4} [ \delta (\omega - 3) - 3 \delta (\omega - 1) + \\ & \quad 3 \delta (\omega + 1) - \delta (\omega + 3) ] \end{array}
$$

(3) 由傅氏变换的定义及单位脉冲函数 $\delta(t)$ 的性质

$$
\int_ {- \infty} ^ {+ \infty} \delta (t - t _ {0}) f (t) \mathrm{d} t = f (t _ {0})
$$

可知

$$
\begin{array}{r l} \mathcal {F} [ f (t) ] & = \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t = \\ & \frac {1}{2} \left\{\int_ {- \infty} ^ {+ \infty} \delta (t + a) e ^ {- i \omega t} d t + \int_ {- \infty} ^ {+ \infty} \delta (t - a) e ^ {- i \omega t} d t + \right. \\ & \left. \int_ {- \infty} ^ {+ \infty} \delta \left(t + \frac {a}{2}\right) e ^ {- i \omega t} d t + \int_ {- \infty} ^ {+ \infty} \delta \left(t - \frac {a}{2}\right) e ^ {- i \omega t} d t \right\} = \\ & \frac {1}{2} \left\{e ^ {- i \omega t} | _ {t - a} + e ^ {- i \omega t} | _ {t = a} + \right. \end{array}
$$

$$
\mathrm{e} ^ {- \mathrm{i} \omega t} \left| _ {t = - \frac {\alpha}{2}} + \mathrm{e} ^ {- \mathrm{i} \omega t} \right| _ {t = \frac {\alpha}{2}} =
$$

$$
\frac {1}{2} \left\{\mathrm{e} ^ {\mathrm{i} \omega a} + \mathrm{e} ^ {- \mathrm{i} \omega a} + \mathrm{e} ^ {\mathrm{i} \omega \frac {a}{2}} + \mathrm{e} ^ {- \mathrm{i} \omega \frac {a}{2}} \right\} =
$$

$$
\cos \omega a + \cos \frac {\omega a}{2}
$$

此题也可以用傅氏变换的线性性质、位移性质及 $\delta(t)$ 的傅氏变换去完成。

(4) 由 $\mathcal{F}[u(t)] = \frac{1}{\mathrm{i}\omega} + \pi \delta (\omega)$ 及位移性质可得

$$
\mathcal {F} [ u (t - t _ {0}) ] = \mathrm{e} ^ {- \mathrm{i} \omega t _ {0}} \mathcal {F} [ u (t) ] = \mathrm{e} ^ {- \omega t _ {0}} \left[ \frac {1}{\mathrm{i} \omega} + \pi \delta (\omega) \right]
$$

再按像函数的位移性质可知

$$
\mathcal {F} \left[ e ^ {i \omega_ {0} t} u (t - t _ {c}) \right] = e ^ {- i (\omega - \omega_ {0}) t _ {0}} \left[ \frac {1}{i (\omega - \omega_ {0})} + \pi \delta (\omega - \omega_ {0}) \right]
$$

注 这里必须指出：以上各函数的傅氏变换其实是它们的广义傅氏变换。（古典意义下）傅氏变换的一些性质，对于广义傅氏变换来说，除了积分性质的结果稍有不同外（广义傅氏变换的积分性质应包括一个脉冲函数），其它性质在形式上都相同。这些性质各有特点，如像原函数若能写成 $f(t \pm t_0), f(t) e^{\pm i\omega_0 t}$ 或 $f^{(n)}(t), t^n f(t)$ 的形式，那么求傅氏变换时就要分别考虑用位移性质与微分性质（求傅氏逆变换也同样）。掌握这些性质的特点，对于傅变换的应用也很重要。

例 7.8 求下列函数的傅氏逆变换：

(1) $F(\omega)=\frac{\mathrm{i}\omega}{\beta+\mathrm{i}\omega}$ ( $\beta>0$ ); (2) $F(\omega)=\omega\sin\omega t_{0}$ ; 

解（1）解法1 利用已知函数的傅氏变换

$$
\begin{array}{r l} \mathcal {F} ^ {- 1} [ F (\omega) ] & = \mathcal {F} ^ {- 1} \left[ \frac {\mathrm{i} \omega + \beta + \beta}{\beta + \mathrm{i} \omega} \right] = \\ & \mathcal {F} ^ {- 1} [ 1 ] - \beta \mathcal {F} ^ {- 1} \left[ \frac {1}{\beta + \mathrm{i} \omega} \right] = \\ & \delta (t) - \beta g (t) \end{array}
$$

其中

$$
g (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ \frac {1}{2}, & t = 0 \\ \mathrm{e} ^ {- \beta t}, & t > 0 \end{array} \right.
$$

为指数衰减函数

解法2 用公式 $\mathcal{F}^{-1}[F(\omega)] = \frac{1}{2\pi}\int_{-\infty}^{+\infty}F(\omega)\mathrm{e}^{\mathrm{i}\omega t}\mathrm{d}\omega$ 

$$
\begin{array}{r l} \mathcal {F} ^ {- 1} [ F (\omega) ] & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{i} \omega}{\beta + \mathrm{i} \omega} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega = \\ & \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega - \frac {\beta}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} \omega t}}{\beta + \mathrm{i} \omega} \mathrm{d} \omega = \\ & \delta (t) - \frac {\beta}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\beta - i \omega}{\mathrm{j} ^ {2} + \beta^ {2}} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega = \\ & \delta (t) - \frac {\beta}{2 \pi} \left\{\beta \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} \omega t}}{\omega^ {2} + \beta^ {2}} \mathrm{d} \omega - \right. \\ & \left. \mathrm{i} \int_ {- \infty} ^ {+ \infty} \frac {\omega e ^ {\mathrm{i} \omega t}}{\omega^ {2} + \beta^ {2}} d \omega \right\} \end{array}\tag{1}
$$

下面分3种情况，用留数定理计算上面的广义积分.

(i) 当 $t > 0$ 时，由例5.20后的公式得

$$
\begin{array}{l} \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} \omega t}}{\omega^ {2} + \beta^ {2}} \mathrm{d} \omega = 2 \pi \mathrm{iRes} \left[ \frac {\mathrm{e} ^ {\mathrm{i} z t}}{z ^ {2} + \beta^ {2}}, \beta \mathrm{i} \right] = \frac {\pi}{\beta} \mathrm{e} ^ {- \beta t} \\ \int_ {- \infty} ^ {+ \infty} \frac {\omega \mathrm{e} ^ {\mathrm{i} z t}}{\omega^ {2} + \beta^ {2}} \mathrm{d} \omega = 2 \pi \mathrm{iRes} \left[ \frac {z \mathrm{e} ^ {\mathrm{i} z t}}{z ^ {2} + \beta^ {2}}, \beta \mathrm{i} \right] = \pi \mathrm{i} \mathrm{e} ^ {- \beta t} \end{array}
$$

代入式(1)后得

$$
\mathcal {F} ^ {- 1} [ F (\omega) ] = \delta (t) - \beta \mathrm{e} ^ {- \beta t}
$$

(ii) 当 $t < 0$ 时，令 $\omega = -x$ 后再由例5.20题后的公式得

$$
\begin{array}{r l} & \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} \alpha t}}{\omega^ {2} + \beta^ {2}} \mathrm{d} \omega = \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} x (- t)}}{x ^ {2} + \beta^ {2}} \mathrm{d} x = \frac {\pi}{\beta} \mathrm{e} ^ {\beta x} \\ & \int_ {- \infty} ^ {+ \infty} \frac {\omega \mathrm{e} ^ {\mathrm{i} \alpha t}}{\omega^ {2} + \beta^ {2}} \mathrm{d} \omega = - \int_ {- \infty} ^ {+ \infty} \frac {x \mathrm{e} ^ {\mathrm{i} x (- t)}}{x ^ {2} + \beta^ {2}} \mathrm{d} x = - \pi \mathrm{i} \mathrm{e} ^ {\beta x} \end{array}
$$

代入式(1)后得

$$
\mathcal {F} ^ {- 1} [ F (\omega) ] = \delta (t)
$$

(iii) 当 $t = 0$ 时, $\int_{-\infty}^{+\infty} \frac{1}{\omega^2 + \beta^2} \mathrm{d}\omega = \frac{1}{\beta} \arctan \left. \frac{\omega}{\beta} \right|_{-\infty}^{+\infty} = \frac{\pi}{\beta},$ $\int_{-\infty}^{+\infty} \frac{\omega}{\omega^2 + \beta^2} \mathrm{d}\omega = 0$ (被积函数为奇函数; 积分取其主值),

代入式(1)后得

$$
\mathcal {F} ^ {- 1} [ F (\omega) ] = \delta (t) - \frac {1}{2} \beta
$$

故

$$
\mathcal {F} ^ {- 1} [ F (\omega) ] = \delta (t) - \beta g (t)
$$

其中

$$
g (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ \frac {1}{2}, & t = 0 \\ e ^ {- \beta t}, & t > 0 \end{array} \right.
$$

(2) 由 $\mathcal{F}^{-1}[\sin \omega t_0] = \frac{1}{2\mathrm{i}} [\delta (t + t_0) - \delta (t - t_0)]$ 以及微分性质 $\mathcal{F}^{-1}[(\mathrm{i}\omega)^n F(\omega)] = \frac{\mathrm{d}^n}{\mathrm{d}t^n}\mathcal{F}^{-1}[F(\omega)]$ 可知（事实上，令 $n = 1$ ， $F(\omega) = \sin \omega t_0$ 即知）

$$
\begin{array}{r l} \mathcal {F} ^ {- 1} [ \omega \sin \omega t _ {0} ] & = \frac {1}{i} \frac {\mathrm{d}}{\mathrm{d} t} \left\{\frac {1}{2 i} [ \delta (t + t _ {0}) - \delta (t - t _ {0}) ] \right\} = \\ & \frac {1}{2} [ \delta^ {\prime} (t - t _ {0}) - \delta^ {\prime} (t + t _ {0}) ] \end{array}
$$

例7.9 求积分方程

$$
\int_ {0} ^ {+ \infty} f (\dot {x}) \cos \omega x \mathrm{d} x = \left\{ \begin{array}{l l} 1 - \omega , & 0 \leqslant \omega \leqslant 1 \\ 0, & \omega > 1 \end{array} \right.
$$

的解 $f(x)$ .

解法1 容易看出来知函数 $f(x)$ 定义在区间 $(0, +\infty)$ 上，只要将 $f(x)$ 作偶式延拓（图像关于纵轴对称）便可得到 $(- \infty, + \infty)$ 上的偶函数 $f(x)$ ，此时 $f(x)$ 的傅氏变换具有积分方程左边的形式，因为当 $f(x)$ 为偶函数时

$$
\begin{array}{l} F (\omega) = \mathcal {F} [ f (x) ] = \int_ {- \infty} ^ {+ \infty} f (x) e ^ {i \omega x} d x = \\ 2 \int_ {0} ^ {+ \infty} f (x) \cos \omega x d x. \end{array}
$$

且 $F(\omega)$ 也是偶函数。于是未知函数 $f(x)$ 的傅氏变换 $F(\omega)$ 当 $\omega \geqslant 0$ 时为已知的（因 $F(\omega)$ 为偶函数，所以当 $\omega < 0$ 时 $F(\omega)$ 也是已知的），即

$$
F (\omega) = 2 \int_ {0} ^ {+ \infty} f (x) \cos \omega x \mathrm{d} x = \left\{ \begin{array}{l l} 2 (1 - \omega), 0 \leqslant \omega \leqslant 1 \\ 0, & \omega > 1 \end{array} \right.
$$

从而解积分方程的问题, 就转化为求傅氏逆变换的问题. 由傅氏逆变换公式

$$
\begin{array}{r l} {f (x) = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi}    \int_ {- \infty} ^ {+ \infty} F (\omega) \mathrm{e} ^ {\mathrm{i} \omega x} \mathrm{d} \omega =} \\ & {\quad \frac {1}{\pi}    \int_ {0} ^ {+ \infty} F (\omega) \cos \omega x \mathrm{d} \omega (\text {因} F (\omega) \text {为偶函数}) =} \\ & {\quad \frac {1}{\pi}    \int_ {0} ^ {1} 2 (1 - \omega) \cos \omega x \mathrm{d} \omega = \frac {2 (1 - \cos x)}{\pi x ^ {2}}} \end{array}
$$

故所给积分方程的解为

$$
f (x) = \frac {2 (1 - \cos x)}{\pi x ^ {2}} \quad (x > 0)
$$

解法2 把所给的积分方程与例7.2中的式(5)作比较, 可以看出, 这里的未知函数 $f(x)$ 的余弦傅氏变换 $F_{c}(\omega)$ 为已知的, 即

$$
F _ {c} (\omega) = \int_ {0} ^ {+ \infty} f (x) \cos \omega x \mathrm{d} x = \left\{ \begin{array}{l l} 1 - \omega , & 0 \leqslant \omega \leqslant 1 \\ 0, & \omega > 0 \end{array} \right.
$$

于是解积分方程的问题, 就是求余弦傅氏逆变换的问题. 由例 7.2

$$
\begin{array}{r l} \text {中的(6)式得} f (x) & = \frac {2}{\pi} \int_ {0} ^ {+ \infty} F _ {c} (\omega) \cos \omega x \mathrm{d} \omega = \\ & \frac {2}{\pi} \int_ {0} ^ {1} (1 - \omega) \cos \omega x \mathrm{d} \omega = \\ & \frac {2 (1 - \cos x)}{\pi x ^ {2}} (x > 0) \end{array}
$$

1 

例7.10 求积分方程

$$
\int_ {0} ^ {+ \infty} g (\omega) \sin \omega t \mathrm{d} \omega = \left\{ \begin{array}{l l} \frac {\pi}{2} \sin t, & 0 <   t \leqslant \pi \\ 0, & t > \pi \end{array} \right.
$$

的解 $g(\omega)$ .

【分析】把所给的积分方程与例7.2中的(4)式作比较，可以看出（只须令 $F_{s}(\omega)=g(\omega)$ ），这里的未知函数 $g(\omega)$ 的正弦傅氏逆变换 $f(t)$ 是已知的，于是利用正弦傅氏变换可求出 $g(\omega)$ .

解因

$$
f (t) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} g (\omega) \sin \omega t d \omega = \left\{ \begin{array}{l l} \sin t, & 0 <   t \leqslant \pi \\ 0, & t > \pi \end{array} \right.
$$

所以解积分方程的问题就是求 $f(t)$ 的正弦傅氏变换问题，由例7.2中的式(3)得

$$
\begin{array}{r l} g (\omega) & = \int_ {0} ^ {+ \infty} f (t) \sin \omega t \mathrm{d} t = \int_ {0} ^ {2} \sin t \sin \omega t \mathrm{d} t = \\ & \frac {1}{2} \int_ {0} ^ {x} [ \cos (1 - \omega) t - \cos (1 + \omega) t ] \mathrm{d} t = \\ & \frac {\sin \pi \omega}{1 - \omega^ {2}} (\omega > 0) \end{array}\tag{∴ 1 ∴}
$$

故所给积分方程的解为

$$
g (\omega) = \frac {\sin \pi \omega}{1 - \omega^ {2}} \quad (\omega > 0)
$$

例7.11 求积分方程

$$
\int_ {- \infty} ^ {+ \infty} \frac {y (\tau)}{(t - \tau) ^ {2} + a ^ {2}} \mathrm{d} \tau = \frac {1}{t ^ {2} + b ^ {2}} (0 <   a <   b)
$$

的解 $y(t)$ .

解 不难看出, 方程的左端是未知函数 $y(t)$ 与 $\frac{1}{t^2 + a^2}$ 的卷积, 即 $y(t) * \frac{1}{t^2 + a^2}$ . 那么对方程两边取傅氏变换, 并记 $\mathcal{F}[y(t)] = Y(\omega)$ , 可得

$\mathcal{F}\left[y(t)*\frac{1}{t^2 + a^2}\right] = \mathcal{F}\left[\frac{1}{t^2 + b^2}\right]$ （由卷积定理）

$$
\mathcal {F} [ y (t) ] \mathcal {F} \left[ \frac {1}{t ^ {2} + a ^ {2}} \right] = \mathcal {F} \left[ \frac {1}{t ^ {2} + b ^ {2}} \right]
$$

即

$$
Y (\omega) = \frac {\mathcal {F} \left[ \frac {1}{t ^ {2} + b ^ {2}} \right]}{\mathcal {F} \left[ \frac {1}{t ^ {2} + a ^ {2}} \right]}
$$

而

$$
\begin{array}{r l} \mathcal {F} \Big [ \frac {1}{t ^ {2} + a ^ {2}} \Big ] & = \int_ {- \infty} ^ {+ \infty} \frac {1}{t ^ {2} + a ^ {2}} \mathrm{e} ^ {- i \omega t} \mathrm{d} t = \\ & 2 \int_ {0} ^ {+ \infty} \frac {\cos \omega t}{t ^ {2} + a ^ {2}} \mathrm{d} t = \\ & \frac {\pi}{a} \mathrm{e} ^ {- a | \omega |} (\text {见例5.20或例7.8}) \end{array}
$$

即

$$
\mathcal {F} \left[ \frac {1}{t ^ {2} + a ^ {2}} \right] = \frac {\pi}{a} \mathrm{e} ^ {- a | \omega |}\tag{1}
$$

同理 $\mathcal{F}\left[\frac{1}{t^2 + b^2}\right] = \frac{\pi}{b}\mathrm{e}^{-b|\omega|}$ ，所以

$$
Y (\omega) = \frac {\frac {\pi}{b} \mathrm{e} ^ {- b | \alpha |}}{\frac {\pi}{a} \mathrm{e} ^ {- a | \alpha |}} = \frac {a}{b} \mathrm{e} ^ {- (b - a) | \alpha |}
$$

再取傅氏逆变换得

$$
y (t) = \mathcal {F} ^ {- 1} [ Y (\omega) ] = \frac {a}{b} \mathcal {F} ^ {- 1} [ e ^ {- (b - a) | \omega |} ]
$$

利用(1)式可知

$$
\begin{array}{r l} y (t) & = \frac {a}{b} \frac {b - a}{\pi} \mathcal {F} ^ {- 1} \left[ \frac {\pi}{b - a} e ^ {- (b - a) | \omega |} \right] = \\ & \frac {a (b - a)}{b \pi} \frac {1}{t ^ {2} + (b - a) ^ {2}} \end{array}
$$

故所给积分方程的解为

$$
y (t) = \frac {a (b - a)}{b \pi} \frac {1}{t ^ {2} + (b - a) ^ {2}}
$$

例7.12 求微分积分方程

$$
x ^ {\prime} (t) - 4 \int_ {- \infty} ^ {t} x (t) \mathrm{d} t = \mathrm{e} ^ {- | t |}
$$

的解，其中 $-\infty < t < +\infty$ 

【分析】这是一个含有未知函数 $x(t)$ 的微分与积分的方程，运用傅氏变换的线性性质、微分性质以及积分性质，可以把此方程转化为像函数 $X(\omega) = \mathcal{F}[x(t)]$ 的代数方程，通过解代数方程与求傅氏逆变换就可以得到所求的解。

解 在方程两边取傅氏变换, 设 $\mathcal{F}[x(t)] = X(\omega)$ , 由线性性质、微分性质与积分性质可得

$$
\mathrm{i} \omega X (\omega) - \frac {4}{\mathrm{i} \omega} X (\omega) = \mathcal {F} [ \mathrm{e} ^ {- | t |} ]
$$

而

$$
\begin{array}{r l} \mathcal {F} [ e ^ {- | t |} ] & = \int_ {- \infty} ^ {+ \infty} e ^ {- | t |} e ^ {- i \omega t} d t = \\ & \int_ {- \infty} ^ {0} e ^ {(1 - i \omega) t} d t + \int_ {0} ^ {+ \infty} e ^ {- (1 + i \omega) t} d t = \\ & \frac {1}{1 - i \omega} + \frac {1}{1 + i \omega} = \frac {2}{1 + \omega^ {2}} \end{array}
$$

所以

$$
\mathrm{i} \left(\omega + \frac {4}{\omega}\right) X (\omega) = \frac {2}{1 + \omega^ {2}}
$$

解之得

$$
X (\omega) = \frac {- 2 \omega \mathrm{i}}{(\omega^ {2} + 1) (\omega^ {2} + 4)}
$$

取傅氏逆变换

$$
x (t) = \mathcal {F} ^ {- 1} [ X (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {- 2 \omega \mathrm{i}}{(\omega^ {2} + 1) (\omega^ {2} + 4)} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega =
$$

$$
\frac {- \mathrm{i}}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {\omega \mathrm{e} ^ {\mathrm{i} \omega t}}{(\omega^ {2} + 1) (\omega^ {2} + 4)} \mathrm{d} \omega
$$

当 $t > 0$ 时，由例5.20中给出的公式得

$$
\begin{array}{r l} x (t) & = \frac {- \mathrm{i}}{\pi} 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {z e ^ {\mathrm{i} z t}}{(z ^ {2} + 1) (z ^ {2} + 4)}, \mathrm{i} \right] + \right. \\ & \left. \operatorname{Res} \left[ \frac {z e ^ {\mathrm{i} z t}}{(z ^ {2} + 1) (z ^ {2} + 4)}, 2 \mathrm{i} \right] \right\} = \\ & 2 \left\{\frac {\mathrm{e} ^ {- t}}{6} - \frac {1}{6} \mathrm{e} ^ {- 2 t} \right\} = \frac {1}{3} (\mathrm{e} ^ {- t} - \mathrm{e} ^ {- 2 t}) \end{array}
$$

当 $t < 0$ 时，令 $\omega = -\tau$ 可知

$$
\begin{array}{r l} x (t) & = \frac {- \mathrm{i}}{\pi} \int_ {+ \infty} ^ {- \infty} \frac {\tau \mathrm{e} ^ {- \mathrm{i} z t}}{(\tau^ {2} + 1) (\tau^ {2} + 4)} \mathrm{d} \tau = \\ & \frac {\mathrm{i}}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {\tau \mathrm{e} ^ {\mathrm{i} (- t) \tau}}{(\tau^ {2} + 1) (\tau^ {2} + 4)} \mathrm{d} \tau \\ & (\text {用例5.20中给出的公式}) = \\ & \frac {\mathrm{i}}{\pi} 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {z \mathrm{e} ^ {\mathrm{i} (- t) z}}{(z ^ {2} + 1) (z ^ {2} + 4)}, \mathrm{i} \right] + \right. \\ & \left. \operatorname{Res} \left[ \frac {z \mathrm{e} ^ {\mathrm{i} (- t) z}}{(z ^ {2} + 1) (z ^ {2} + 4)}, 2 \mathrm{i} \right] \right\} = \\ & - 2 \left\{\frac {\mathrm{e} ^ {t}}{6} - \frac {\mathrm{e} ^ {2 t}}{6} \right\} = \frac {1}{3} (\mathrm{e} ^ {2 t} - \mathrm{e} ^ {t}) \end{array}
$$

当 $t = 0$ 时，由例5.19中给出的公式

$$
\begin{array}{r l} x (t) & = \frac {- \mathrm{i}}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {\omega}{(\omega^ {2} + 1) (\omega^ {2} + 4)} \mathrm{d} \omega = \\ & \frac {- \mathrm{i}}{\pi} 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {z}{(z ^ {2} + 1) (z ^ {2} + 4)}, \mathrm{i} \right] + \right. \\ & \left. \operatorname{Res} \left[ \frac {z}{(z ^ {2} + 1) (z ^ {2} + 4)}, 2 \mathrm{i} \right] \right\} = \\ & 2 \left\{\frac {1}{6} - \frac {1}{6} \right\} = 0 \end{array}
$$

这一结果也可由被积分函数为奇函数而直接得到.

故所求的解为

$$
x (t) = \left\{ \begin{array}{l l} \frac {1}{3} (\mathrm{e} ^ {2 t} - \mathrm{e} ^ {t}), & \text {当} t <   0 \text {时} \\ 0, & \text {当} t = 0 \text {时} \\ \frac {1}{3} (\mathrm{e} ^ {- t} - \mathrm{e} ^ {- 2 t}), & \text {当} t > 0 \text {时} \end{array} \right.
$$

例 7.13 求当 $-\infty < x < +\infty, t > 0$ 时，偏微分方程

$$
\frac {\partial^ {2} u (x , t)}{\partial t ^ {2}} = a ^ {2} \frac {\partial^ {2} u (x , t)}{\partial x ^ {2}} \quad (a > 0)
$$

满足边界条件

$$
\lim _ {| x | \rightarrow + \infty} u (x, t) = 0, \quad \lim _ {| x | \rightarrow + \infty} u _ {x} (x, t) = 0
$$

以及初始条件

$$
u (x, 0) = f (x), \quad u _ {t} (x, 0) = 0
$$

的解 $u(x, t)$ , (这是一个无界弦振动方程的初值问题)

解 分以下几步进行；

第一步:先把自变量 t 看作常数. 设关于变量 x 的函数 $u(x, t)$ 的傅氏变换为 $U(\omega, t)$ ，即

$$
U (\omega , t) = \mathcal {F} [ u (x, t) ] = \int_ {- \infty} ^ {+ \infty} u (x, t) \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x\tag{1}
$$

它显然是 $\omega, t$ 的二元函数。由傅氏变换的微分性质及边界条件可得

$$
\begin{array}{r l} & {\mathcal {F} \left[ \frac {\partial^ {2} u (x , t)}{\partial x ^ {2}} \right] = \mathcal {F} \left[ \frac {\mathrm{d} ^ {2} u (x , t)}{\mathrm{d} x ^ {2}} \right] =} \\ & {\quad (\mathrm{i} \omega) ^ {2} \mathcal {F} [ u (x, t) ] = - \omega^ {2} U (\omega , t)} \end{array}\tag{2}
$$

第二步：对初始条件 $u(x,0) = f(x)$ 两边取傅氏变换得

$$
\mathcal {F} [ u (x, 0) ] = \int_ {- \infty} ^ {+ \infty} u (x, 0) e ^ {- i \omega x} d x = \mathcal {F} [ f (x) ] \stackrel {\text { def }} {=} F (\omega)
$$

与式(1)作比较可知这个初始条件取傅氏变换后为

$$
U (\omega , t) \mid_ {t = 0} = U (\omega , 0) = F (\omega)\tag{3}
$$

而另一初始条件 $u_{i}(x,0) = 0$ 两边取傅氏变换后为

$$
\mathcal {F} [ u _ {t} (x, 0) ] = \int_ {- \infty} ^ {+ \infty} u _ {t} (x, 0) \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x = 0\tag{4}
$$

第三步:由式(1)两边对t求导数(此时 $\omega$ 看作是固定的,求导运算不妨设可以在积分号下进行)得

$$
\frac {\partial U (\omega , t)}{\partial t} = \int_ {- \infty} ^ {+ \infty} u _ {t} (x, t) e ^ {- i \omega x} d x.
$$

与式(4)作比较可知,初始条件 $u_{t}(x,0)=0$ 两边取拉氏变换后为

$$
\left. \frac {\partial U (\omega , t)}{\partial t} \right| _ {t = 0} = 0\tag{5}
$$

此外

$$
\frac {\partial^ {2} U (\omega , t)}{\partial t ^ {2}} = \int_ {- \infty} ^ {+ \infty} \frac {\partial^ {2} u (x , t)}{\partial t ^ {2}} \mathrm{e} ^ {- \mathrm{i} \alpha x} \mathrm{d} x\tag{6}
$$

右边正是关于 $x$ 的函数 $\frac{\partial^2 u(x, t)}{\partial t^2}$ 的傅氏变换.

第四步: 将所给的偏微分方程两边对自变量 x 取傅氏变换, 并由式(2)与式(6)得

$$
\frac {\partial^ {2} U (\omega , t)}{\partial t ^ {2}} = - a ^ {2} \omega^ {2} U (\omega , t)
$$

若把 $\omega$ 暂时看作常数, 那么此式就是以 $t$ 为自变量的常微分方程 (二阶常系数齐次线性微分方程), 可写为

$$
\frac {\mathrm{d} ^ {2} U (\omega , t)}{\mathrm{d} t ^ {2}} + a ^ {2} \omega^ {2} U (\omega , t) = 0
$$

其特征方程 $r^2 + a^2\omega^2 = 0$ 有两根 $r_1 = a\omega i, r_2 = -a\omega i$ ，通解为

$$
U (\omega , t) = C _ {1} \mathrm{e} ^ {\alpha \omega t i} + C _ {2} \mathrm{e} ^ {- \alpha \omega t i}
$$

而由条件式(3)与式(5)可知

$$
\left\{ \begin{array}{l} C _ {1} + C _ {2} = F (\omega) \\ C _ {1} - C _ {2} = 0 \end{array} \Rightarrow C _ {1} = C _ {2} = \frac {1}{2} F (\omega) \right.
$$

所以

$U(\omega, t) = F(\omega)\cos a\omega t$ ，其中 $F(\omega) = \mathcal{F}[f(x)]$ .

第五步：求像函数 $U(\omega, t)$ 关于 $\omega$ 的傅氏逆变换 $u(x, t)$ ，由公

式

$$
\begin{array}{r l} {u (x, t) = \mathcal {F} ^ {- 1} [ U (\omega , t) ] =} \\ & {\frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \cos (a \omega t) \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega =} \\ & {\frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \frac {\mathrm{e} ^ {\mathrm{i} \omega t} + \mathrm{e} ^ {- \mathrm{i} \omega t}}{2} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega =} \\ & {\frac {1}{2} \left\{\frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \mathrm{e} ^ {\mathrm{i} \omega (x + a t)} \mathrm{d} \omega + \right.} \\ & {\left. \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \mathrm{e} ^ {\mathrm{i} \omega (x - a t)} \mathrm{d} \omega \right\} =} \\ & {\frac {1}{2} \{f (x + a t) + f (x - a t) \}} \\ & {(\text {注意} f (x) = \mathcal {F} ^ {- 1} [ F (\omega) ])} \end{array}
$$

故所求的解为

$$
u (x, t) = \frac {1}{2} (f (x + a t) + f (x - a t))
$$

注 上面解答过程中, 第一步是设出关于自变量 $x$ 的函数 $u(x, t)$ 的傅氏变换 $U(\omega, t)$ , 然后用微分性质结合边界条件得到关于 $x$ 的偏导数的傅氏变换. 第二步是考虑初始条件的傅氏变换, 把初始条件转化为 $U(\omega, t)$ 满足的条件. 第三步是考察 $U(\omega, t)$ 对 $t$ 的偏导数 (只须在积分号下求导数), 把它看作函数 $u(x, t)$ 对 $t$ 的偏导数的傅氏变换. 第四步将所给的偏微分方程两边对自变量 $x$ 取傅氏变换, 把方程转化为 $U(\omega, t)$ 关于变量 $t$ 的常微分方程, 求出 $U(\omega, t)$ . 第五步是求 $U(\omega, t)$ 关于 $\omega$ 的傅氏逆变换, 得到所求的解 $u(x, t)$ .

## 二、习题七

1. 求下列函数的傅氏积分.

$$
(1) f (t) = \left\{ \begin{array}{l l} \mathrm{e} ^ {a t}, & t <   0 \\ \mathrm{e} ^ {- a t}, & t > 0 \end{array} \right. (a > 0);
$$

(2) $f(t) = \begin{cases} \cos t, & t^2 < \frac{\pi^2}{4}, \\ 0, & t^2 > \frac{\pi^2}{4}. \end{cases}$ ; 

(3) $f(t) = \begin{cases} 0, & t < 0 \\ \mathrm{e}^{-t}\sin t\cos t, & t \geqslant 0 \end{cases}$ ; 

(4) $f(t) = \begin{cases} t^2 - 1, & t^2 < 1 \\ 0, & t^2 > 1 \end{cases}$ 

2. 求下列函数的傅氏变换，并推证相应的积分结果。

(1) $f(t) = \mathrm{e}^{-\beta t}(\beta > 0)$ , 证明 $\int_{0}^{+\infty} \frac{\cos \omega t}{\beta^2 + \omega^2} \, \mathrm{d}\omega = \frac{\pi}{2\beta} \, \mathrm{e}^{-\beta t}$ ;

(2) $f(t) = t\mathrm{e}^{-t^2}$ , 证明 $\int_0^{+\infty}\omega \mathrm{e}^{-\frac{\omega^2}{4}}\sin \omega t\mathrm{d}\omega = 2\sqrt{\pi} t\mathrm{e}^{-t^2}$ .

3. 已知 $\mathcal{F}[f(t)] = F(\omega)$ ，利用傅氏变换的性质求下列函数的傅氏变换。

(1) $tf(2t)$ ; (2) $(t - 2)f(t)$ ; (3) $(t - 2)f(-2t)$ ; 

(4) $tf^{\prime}(t)$ ; (5) $f(1 - t)$ ; (6) $(1 - t)f(1 - t)$ ; 

4. 设 $\mathcal{F}[f(t)] = F(\omega)$ , $f(t) = f_1(t) + \mathrm{i}f_2(t)$ , 其中 $f_1(t)$ 与 $f_2(t)$ 都是实变量 $t$ 的实函数, 试证明

$$
\operatorname{Re} \{F (\omega) \} = \int_ {- \infty} ^ {+ \infty} (f _ {1} (t) \cos \omega t + f _ {2} (t) \sin \omega t) \mathrm{d} t;
$$

$$
\operatorname{Im} \{F (\omega) \} = - \int_ {- \infty} ^ {+ \infty} (f _ {1} (t) \sin \omega t - f _ {2} (t) \cos \omega t) \mathrm{d} t;
$$

$$
f _ {1} (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left\{\operatorname{Re} (F (\omega)) \cos \omega t - \operatorname{Im} (F \omega)) \sin \omega t \right\} \mathrm{d} \omega ;
$$

$$
f _ {2} (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left\{\operatorname{Re} (F (\omega)) \sin \omega t + \operatorname{Im} (F (\omega)) \cos \omega t \right\} d \omega
$$

5. 试证明

(i) 像原函数 $f(t)$ 是实值函数的充要条件是它的像函数 $F(\omega)$ 满足 $F(-\omega) = F^{*}(\omega)$ ;

(ii) 像原函数 $f(t)$ 是纯虚值函数的充要条件是它的像函数 $F(\omega)$ 满足 $F(-\omega) = -F^{*}(\omega)$ .

6. 证明: 若 $\mathcal{F}[\mathrm{e}^{\mathrm{i}\varphi(t)}] = F(\omega)$ , 其中 $\varphi(t)$ 为一实函数, 则

$$
\mathcal {F} [ \cos \varphi (t) ] = \frac {1}{2} [ F (\omega) + \dot {F} ^ {*} (- \omega) ];
$$

$$
\mathcal {F} [ \sin \varphi (t) ] = \frac {1}{2 i} [ F (\omega) - F ^ {*} (- \omega) ]
$$

7. 求下列函数的傅氏变换。

(1) $f(t) = \begin{cases} e^{i\omega_0 t}, & a < t < b \\ 0, & t < a, t > b \end{cases}$ ; 

(2) $f(t) = \sin\left(2t + \frac{\pi}{6}\right)$ . 

(3) $f(t) = \cos^3 t$ ; (4) $f(t) = tu(t)\mathrm{e}^{\mathrm{i}\omega_0t}$ . 

8. 求下列函数的傅氏逆变换.

(1) $F(\omega) = \frac{1}{\mathrm{i}\omega}\mathrm{e}^{-i\omega} + \pi \delta (\omega);$ 

(2) $F(\omega) = \frac{\sin\omega}{\omega}$ . 

9. 设 $f(x)$ 是实值函数, 又设 $\mathcal{F}[f(t)] = F(\omega), \mathcal{F}^{-1}[f(\omega)] = \varphi(t)$ , 试证明函数 $f(t)$ 的像函数 $F(\omega)$ 与像原函数 $\varphi(t)(\varphi(t))$ 的像函数为 $f(\omega)$ 之间有关系

$$
F (\omega) = 2 \pi \varphi^ {*} (\omega)
$$

10. 利用傅氏变换, 解下列积分方程.

$$
(1) \int_ {0} ^ {+ \infty} g (\omega) \sin \omega t \mathrm{d} t = \left\{ \begin{array}{l l} 1, & 0 \leqslant t <   1 \\ 2, & 1 \leqslant t <   2; \\ 0, & t \geqslant 2 \end{array} \right.
$$

(2) $\int_{0}^{+\infty} g(\omega) \cos \omega t \, dt = \frac{\sin t}{t}$ ; 

(3) $\int_{-\infty}^{+\infty} e^{-|t - \tau|} g(\tau) \, \mathrm{d}\tau = \sqrt{2\pi} e^{-\frac{1}{2} t^2}$ . 

11. 求微分积分方程

$$
2 x ^ {\prime} (t) - 6 \int_ {- \infty} ^ {t} x (t) \mathrm{d} t = \mathrm{e} ^ {- \beta | t |}
$$

的解，其中 $-\infty < t < +\infty, \beta > 0.$ 

12. 求当 $-\infty < x < +\infty, t > 0$ 时，偏微分方程

$$
\frac {\partial u (x , t)}{\partial t} = a ^ {2} \frac {\partial^ {2} u (x , t)}{\partial x ^ {2}}
$$

满足边界条件

$$
\lim _ {| x | \rightarrow + \infty} u (x, t) = 0, \quad \lim _ {| x | \rightarrow + \infty} u _ {x} (x, t) = 0
$$

以及初始条件

$$
u (x, 0) = f (x)
$$

的解 $u(x, t)$ (这是一个热传导方程的初值问题).

## 第八章 拉普拉斯变换

## 一、典型题分析

例8.1 求下列函数的拉氏变换：

(1) $\delta(t)\cos t - u(t)\sin t$ ; (2) $|\sin t|$ : 

(3) $te^{-at}\cos bts\sinh ct;$ (4) $t^2 u(t - 2)$ . 

【分析】求函数拉氏变换(或拉氏逆变换)的方法,一是用拉氏变换的定义(直接法),二是用拉氏变换的性质(间接法).间接法要求掌握拉氏变换的几个重要性质(包括卷积定理)以及一些常见函数(如 $u(t)$ , $\delta(t)$ , $\sin kt$ , $\cos kt$ , $e^{at}$ 等)的拉氏变换.拉氏变换的性质各有特点,如函数若能写成 $t^n f(t)$ 或 $e^{at}f(t)$ 的形式,那么求拉氏变换时就要考虑用微分性质或位移性质(求拉氏逆变换也同样).熟悉这引起性质的特点,对于拉氏变换的应用也很重要.

解（1）用直接法及单位脉冲函数的性质

$$
\begin{array}{r l} & {\int_ {- \infty} ^ {+ \infty} f (t) \delta (t) \mathrm{d} t = f (0)} \\ & {\mathcal {L} [ \delta (t) \cos t - u (t) \sin t ] = \int_ {0} ^ {+ \infty} [ \delta (t) \cos t - u (t) \sin t ] \mathrm{e} ^ {- s t} \mathrm{d} t =} \\ & {\quad \int_ {- \infty} ^ {+ \infty} \delta (t) \cos t \mathrm{e} ^ {- s t} \mathrm{d} t -} \\ & {\quad \int_ {0} ^ {+ \infty} u (t) \sin t \mathrm{e} ^ {- s t} \mathrm{d} t =} \\ & {\quad \left. \cos t \mathrm{e} ^ {- s t} \right| _ {t = 0} -} \\ & {\quad \left. \frac {\mathrm{e} ^ {- s t}}{s ^ {2} + 1} (- s \sin t - \cos t) \right| _ {0} ^ {+ \infty} =} \end{array}
$$

$$
1 - \frac {1}{s ^ {2} + 1} = \frac {s ^ {2}}{s ^ {2} + 1}
$$

(2) 容易看出, $|\sin t|$ 是以 $\pi$ 为周期的函数. 而以 $T$ 为周期的函数 $f(t)$ , 当 $f(t)$ 在一个周期上分段连续时, 其拉氏变换为

$$
\mathcal {L} [ f (T) ] = \frac {1}{1 - \mathrm{e} ^ {- s T}} \int_ {0} ^ {T} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \quad (\operatorname{Re} (s) > 0)
$$

于是由此公式

$$
\begin{array}{r l} \mathcal {L} [ | \sin t | ] & = \frac {1}{1 - e ^ {- s \pi}} \int_ {0} ^ {\pi} | \sin t | e ^ {- s t} d t = \\ & \frac {1}{1 - e ^ {- s \pi}} \int_ {0} ^ {\pi} \sin t e ^ {- s t} d t = \\ & \frac {1}{1 - e ^ {- s \pi}} \left[ \frac {e ^ {- s t}}{1 + s ^ {2}} (- s \sin t - \cos t) \right] _ {0} ^ {\pi} = \\ & \frac {1}{1 - e ^ {- s \pi}} \frac {e ^ {- s \pi} + 1}{s ^ {2} + 1} = \frac {1}{s ^ {2} + 1} \coth \frac {\pi s}{2} \end{array}
$$

(3) 因

$$
\begin{array}{r l} t \mathrm{e} ^ {- a t} \cos b t \sinh c t & = t \mathrm{e} ^ {- a t} \cos b t \frac {\mathrm{e} ^ {c t} - \mathrm{e} ^ {- c t}}{2} = \\ & \frac {1}{2} (t \mathrm{e} ^ {- (a - c) t} \cos b t - t \mathrm{e} ^ {- (a + c) t} \cos b t) \end{array}
$$

由 $\mathcal{L}[\cos bt] = \frac{s}{s^2 + b^2}$ 及位移性质可知

$$
\mathcal {L} [ \mathrm{e} ^ {- (a - c) t} \cos b t ] = \frac {s + (a - c)}{[ s + (a - c) ] ^ {2} + b ^ {2}}
$$

再由微分性质

$$
\begin{array}{r l} \mathcal {L} [ t e ^ {- (s - c) t} \cos b t ] & = (- 1) \frac {\mathrm{d}}{\mathrm{d} s} \mathcal {L} [ e ^ {- (a - c) t} \cos b t ] = \\ & - \left(\frac {s + a - c}{(s + a - c) ^ {2} + b ^ {2}}\right) ^ {\prime} = \\ & \frac {(s + a - c) ^ {2} - b ^ {2}}{[ (s + a - c) ^ {2} + b ^ {2} ] ^ {2}} \end{array}
$$

同理(只须将 c 换为 -c)

$$
\mathcal {L} [ t e ^ {- (a + c) t} \cos b t ] = \frac {(s + a + c) ^ {2} - b ^ {2}}{[ (s + a + c) ^ {2} + b ^ {2} ] ^ {2}}
$$

所以

$$
\begin{array}{r l} \mathcal {L} [ t e ^ {- a t} \cos b t \sinh c t ] & = \frac {1}{2} \left\{\frac {(s + a - c) ^ {2} - b ^ {2}}{[ (s + a - c) ^ {2} + b ^ {2} ] ^ {2}} - \right. \\ & \left. \frac {(s + a + c) ^ {2} - b ^ {2}}{[ (s + a + c) ^ {2} + b ^ {2} ] ^ {2}} \right\} \end{array}
$$

(4) 由 $\mathcal{L}[u(t)] = \frac{1}{s}$ 及延迟性质可知

$$
\mathcal {L} [ u (t - 2) ] = \frac {1}{s} \mathrm{e} ^ {- 2 s}
$$

再由微分性质得

$$
\mathcal {L} [ t ^ {2} u (t - 2) ] = (- 1) ^ {2} \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} \left(\frac {\mathrm{e} ^ {- 2 s}}{s}\right) = \frac {4 s ^ {2} + 4 s + 2}{s ^ {3}} \mathrm{e} ^ {- 2 s}
$$

例 8.2 设 $f(t)$ 满足拉氏变换存在性定理的条件．若 $\mathcal{L}[f(t)] = F(s)$ ，试证明

$$
\mathcal {L} \left[ \frac {f (t)}{t} \right] = \int_ {s} ^ {\infty} F (s) \mathrm{d} s
$$

其中右边的积分路径在半平面 $\operatorname{Re}(s) > C$ 内，利用此结论：

(i) 求 $\mathcal{L}\left[\int_{0}^{t}\frac{\mathrm{e}^{-3t}\sin2t}{t}\mathrm{d}t\right]$ ;

(ii) 计算积分 $\int_{0}^{+\infty}\frac{e^{-at}\cos bt-e^{-mt}\cos nt}{t}dt$ 

【分析】由拉氏变换的存在定理，广义积分 $\int_0^{+\infty}f(t)\mathrm{e}^{-st}\mathrm{d}t$ 在 $\operatorname {Re}(s)\geqslant C_1 > C$ 上绝对且一致收敛，而且 $F(s) = \int_{0}^{+\infty}f(t)\mathrm{e}^{-st}\mathrm{d}t$ 在半平面 $\operatorname {Re}(s) > C$ 内解析，其关于 $s$ 的积分与路径无关．这样对函数 $F(s)$ 的积分 $\int_s^\infty F(s)\mathrm{d}s = \int_s^\infty \left[\int_0^{+\infty}f(t)\mathrm{e}^{-st}\mathrm{d}t\right]\mathrm{d}s$ ，只须交换积分次序以后便知结论.

证 $\int_{s}^{\infty}F(s)\mathrm{d}s = \int_{s}\left[\int_{0}^{+\infty}f(t)\mathrm{e}^{-st}\mathrm{d}t\right]\mathrm{d}s$ （交换积分次序） $=$ 

$$
\int_ {0} ^ {+ \infty} \left[ \int_ {s} ^ {\infty} f (t) e ^ {- s t} d s \right] d t =
$$

$$
\int_ {0} ^ {+ \infty} \left[ - \frac {1}{t} \mathrm{e} ^ {- s t} \right] _ {s} ^ {\infty} f (t) \mathrm{d} t
$$

注意到 $t > 0, \operatorname{Re}(s) > C, \lim_{s \to \infty} e^{-st} = 0$ ，上式给出

$$
\int_ {s} ^ {\infty} F (s) \mathrm{d} s = \int_ {0} ^ {+ \infty} \frac {1}{t} \mathrm{e} ^ {- u} f (t) \mathrm{d} t = \mathcal {L} \left[ \frac {f (t)}{t} \right]
$$

此即要证明的结论.

注 上述结论把求函数 $\frac{f(t)}{t}$ 的拉氏变换问题转化为求积分 $\int_{s}^{\infty} F(s) \, \mathrm{d}s$ 的问题，而且取 $s = 0$ 时，给出一个计算广义积分的公式：

$$
\int_ {0} ^ {+ \infty} \frac {f (t)}{t} d t = \int_ {0} ^ {\infty} F (s) d s
$$

(i) 由拉氏变换的积分性质及上述结论，

$$
\begin{array}{r l} \mathcal {L} \left[ \int_ {0} ^ {t} \frac {\mathrm{e} ^ {- 3 t} \sin 2 t}{t} \mathrm{d} t \right] & = \frac {1}{s} \mathcal {L} \left[ \frac {\mathrm{e} ^ {- 3 t} \sin 2 t}{t} \right] = \\ & \frac {1}{s} \int_ {s} ^ {\infty} \mathcal {L} [ \mathrm{e} ^ {- 3 t} \sin 2 t ] \mathrm{d} s \end{array}
$$

而 $\mathcal{L}[\sin bt] = \frac{b}{s^2 + b^2}$ 及位移性质给出

$$
\mathcal {L} \left[ e ^ {- a t} \sin b t \right] = \frac {b}{(s + a) ^ {2} + b ^ {2}}
$$

所以

$$
\begin{array}{r l} \mathcal {L} \left[ \int_ {0} ^ {t} \frac {\mathrm{e} ^ {- 3 t} \sin 2 t}{t} \mathrm{d} t \right] & = \frac {1}{s} \int_ {s} ^ {\infty} \frac {2}{(s + 3) ^ {2} + 2 ^ {2}} \mathrm{d} s = \\ & \frac {1}{s} \left[ \arctan \frac {s + 3}{2} \right] _ {s} ^ {\infty} = \\ & \frac {1}{s} \left(\frac {\pi}{2} - \arctan \frac {s + 3}{2}\right) = \\ & \frac {1}{s} \operatorname{arccot} \frac {s + 3}{2} \end{array}
$$

(ii) 由上面给出的计算广义积分的公式得

$$
\begin{array}{l} \int_ {0} ^ {+ \infty} \frac {\mathrm{e} ^ {- a t} \cos b t - \mathrm{e} ^ {- m t} \cos n t}{t} \mathrm{d} t = \\ \int_ {0} ^ {\infty} \{\mathcal {L} [ \mathrm{e} ^ {- a t} \cos b t ] - \mathcal {L} [ \mathrm{e} ^ {- m t} \cos n t ] \} \mathrm{d} s = \\ \int_ {0} ^ {\infty} \left\{\frac {s + a}{(s + a) ^ {2} + b ^ {2}} - \frac {s + m}{(s + m) ^ {2} + n ^ {2}} \right\} \mathrm{d} s = \\ \frac {1}{2} \ln \frac {(s + a) ^ {2} + b ^ {2}}{(s + m) ^ {2} + n ^ {2}} \Big | _ {0} ^ {\infty} = \frac {1}{2} \ln \frac {m ^ {2} + n ^ {2}}{a ^ {2} + b ^ {2}} \end{array}
$$

例8.3 证明

$$
\begin{array}{r l} \mathcal {L} \left[ \int_ {a} ^ {t} \left(\int_ {a} ^ {t} f (t) \mathrm{d} t\right) \mathrm{d} t \right] & = \frac {1}{s ^ {2}} \mathcal {L} [ f (t) ] + \frac {1}{s ^ {2}} \int_ {a} ^ {0} f (t) \mathrm{d} t + \\ & \quad \frac {1}{s} \int_ {a} ^ {0} \left(\int_ {a} ^ {t} f (t) \mathrm{d} t\right) \mathrm{d} t \end{array}
$$

【分析】拉氏变换的积分性质表明：

$$
\mathcal {L} \left[ \int_ {0} ^ {t} f (t) \mathrm{d} t \right] = \frac {1}{s} \mathcal {L} [ f (t) ]
$$

这一结论很容易被推广为

$$
\mathcal {L} \left[ \int_ {a} ^ {t} f (t) \mathrm{d} t \right] = \frac {1}{s} \mathcal {L} [ f (t) ] + \frac {1}{s} \int_ {a} ^ {0} f (t) \mathrm{d} t
$$

事实上与积分性质的证明相同，只要令 $h(t) = \int_{a}^{t} f(t) \, \mathrm{d}t$ ，那么用微分性质就得到此公式。连续应用这个公式两次即得要证结论。

证 令 $h(t) = \int_{a}^{t} f(t) \mathrm{d}t$ ，则 $h'(t) = f(t)$ 且 $h(0) = \int_{a}^{0} f(t) \mathrm{d}t$ ，由微分性质得

$$
\mathcal {L} [ h ^ {\prime} (t) ] = s \mathcal {L} [ h (t) ] - h (0)
$$

或

$$
\mathcal {L} [ f (t) ] = s \mathcal {L} [ h (t) ] - \int_ {a} ^ {0} f (t) \mathrm{d} t
$$

即有

$$
\mathcal {L} \left[ \int_ {a} ^ {t} f (t) \mathrm{d} t \right] = \mathcal {L} [ h (t) ] = \frac {1}{s} \mathcal {L} [ f (t) ] + \frac {1}{s} \int_ {a} ^ {0} f (t) \mathrm{d} t\tag{1}
$$

重复应用(1)式,或把 $f(t)$ 换为 $\int_{a}^{t}f(t)\mathrm{d}t$ 可知

$$
\begin{array}{r l} \mathcal {L} \left[ \int_ {a} ^ {t} \left(\int_ {a} ^ {t} f (t) \mathrm{d} t\right) \mathrm{d} t \right] & = \frac {1}{s} \mathcal {L} \left[ \int_ {a} ^ {t} f (t) \mathrm{d} t \right] + \\ & \quad \frac {1}{s} \int_ {a} ^ {0} \left(\int_ {a} ^ {t} f (t) \mathrm{d} t\right) \mathrm{d} t = \\ & \quad \frac {1}{s ^ {2}} \mathcal {L} [ f (t) ] + \frac {1}{s ^ {2}} \int_ {a} ^ {0} f (t) \mathrm{d} t + \\ & \quad \frac {1}{s} \int_ {a} ^ {0} \left(\int_ {a} ^ {t} f (t) \mathrm{d} t\right) \mathrm{d} t \end{array}
$$

例8.4 已知 $\mathcal{L}[f(t)] = F(s)$ 且 $m \geqslant n$ ，试求下列函数的拉氏变换：(1) $t^m f^{(n)}(t)$ ; (2) $\frac{\mathrm{d}^n}{\mathrm{d}t^n}[t^m f(t)]$ .

【分析】我们知道拉氏变换的微分性质将求函数 $f^{(n)}(t)$ 与 $t^n f(t)$ 的拉氏变换问题转化求函数 $f(t)$ 的拉氏变换问题，若已知 $\mathcal{L}[f(t)] = F(s)$ ，那么利用微分性质可求函数 $t^m f^{(n)}(t)$ 与 $\frac{\mathrm{d}^n}{\mathrm{d}t^n}[t^m f(t)]$ 的拉氏变换。

解 (1) 由 $\mathcal{L}[f(t)] = F(s)$ 及微分性质可知

$$
\mathscr {L} [ f ^ {(n)} (t) ] = s ^ {n} F (s) - \sum_ {k = 0} ^ {n - 1} s ^ {n - k - 1} f ^ {(k)} (0) \stackrel {\text { def }} {=} G (s)
$$

再由像函数的微分性质得

$$
\begin{array}{r l} \mathcal {L} [ t ^ {m} f ^ {(n)} (t) ] & = (- 1) ^ {m} G ^ {(m)} (s) = \\ & (- 1) ^ {m} \left\{\frac {\mathrm{d} ^ {m}}{\mathrm{d} s ^ {m}} (s ^ {n} F (s)) - \frac {\mathrm{d} ^ {m}}{\mathrm{d} s ^ {m}} \sum_ {k = 0} ^ {n - 1} s ^ {n - k - 1} f ^ {(k)} (0) \right\} \end{array}
$$

因 $m \geqslant n$ ，所以 $\frac{\mathrm{d}^m}{\mathrm{d}s^m} \sum_{k=0}^{n-1} s^{k-k-1} f^{(k)}(0) = 0.$ 故

$$
\mathcal {L} \left[ t ^ {m} f ^ {(n)} (t) \right] = (- 1) ^ {m} \frac {\mathrm{d} ^ {m}}{\mathrm{d} s ^ {m}} (s ^ {a} F (s))
$$

(2) 令 $g(t) = t^{m}f(t)$ , 则由像函数的微分性质及 $m \geqslant n$ 可知 -186 -

$\mathcal{L}[g(t)] = (-1)^{m}F^{(m)}(s)$ ，并且 $g(0) = g'(0) = \cdots = g^{(n-1)}(0) = 0$ 

再由微分性质可得

$$
\begin{array}{r l} & \mathcal {L} \left[ \frac {\mathrm{d} ^ {n}}{\mathrm{d} t ^ {n}} (t ^ {m} f (t)) \right] = \mathcal {L} [ g ^ {(n)} (t) ] = s ^ {n} \mathcal {L} [ g (t) ] = \\ & (- 1) ^ {m} s ^ {n} F ^ {(m)} (s) \end{array}
$$

例8.5 设 $\mathcal{L}[f(t)] = F(s), a > 0, b \geqslant 0$ ，试证明

$$
\mathcal {L} [ f (a t - b) u (a t - b) ] = \frac {1}{a} F \left(\frac {s}{a}\right) \mathrm{e} ^ {- \frac {b}{a}},
$$

并根据此性质求 $\mathcal{L}[\sin (\omega t + \varphi)u(\omega t + \varphi)]$ ， $(\omega >0,\varphi <  0)$ 

证 不难看出, 若令 $g(t) = f(t)u(t)$ , 则函数 $f(at - b)u(at - b)$ 是由 $t$ 的函数 $g(t)$ 经过延迟与相似变换得到的. 而 $\mathcal{L}[g(t)] = \mathcal{L}[f(t)u(t)] = F(s)$ , 所以利用延迟性质可知

$$
\mathcal {L} [ g (t - b) ] = F (s) \mathrm{e} ^ {- b s}
$$

令 $h(t) = g(t - b)$ ，则 $h(at) = g(at - b)$ 且 $\mathcal{L}[h(t)] = F(s)e^{-bs}$ . 由相似性质得

$$
\mathcal {L} [ g (a t - b) ] = \mathcal {L} [ h (a t) ] = \frac {1}{a} F \left(\frac {s}{a}\right) e ^ {- b \frac {s}{a}}
$$

故

$$
\mathcal {L} [ f (a t - b) u (a t - b) ] = \frac {1}{a} F \left(\frac {s}{a}\right) e ^ {- \frac {b}{a} s}
$$

注 此结论推广了拉氏变换的延迟性质 $(a = 1$ 与相似性质 $(b = 0)$ 

若令 $f(t) = \sin t, a = \omega, b = -\varphi,$ 并注意到 $\mathcal{L}[\sin t] = \frac{1}{s^2 + 1}$ , 则由上面公式可知

$$
\begin{array}{r l} \mathcal {L} [ \sin (\omega t + \varphi) u (\omega t + \varphi) ] & = \frac {1}{\omega} \frac {1}{\left(\frac {s}{\omega}\right) ^ {2} + 1} e ^ {\frac {\varphi_ {s}}{\omega}} = \\ & \frac {\omega e ^ {\frac {\varphi_ {s}}{\omega}}}{s ^ {2} + \omega^ {2}} \end{array}
$$

例8.6 求下列函数的拉氏逆变换：(1) $\frac{2s + 5}{s^2 + 4s + 13}$ ; (2) $\frac{s}{(s^2 + a^2)^2}$ ; (3) $\frac{\mathrm{e}^{-5s}}{s^2 - 9}$ ; (4) $\ln \frac{s^2 - 1}{s^2}$ .

【分析】求函数 $F(s)$ 拉氏逆变换的一般方法，一是用公式 $\mathcal{L}^{-1}[F(s)] = \sum_{k=1}^{n}\mathrm{Res}[F(s)\mathrm{e}^{st}, s_k] (t > 0)$ 

其中 $s_{1}, s_{2}, \cdots, s_{n}$ 是 $F(s)$ 的所有奇点。二是用拉氏变换的性质（包括卷积定理），见例 8.1 中的分析说明。

解（1）用拉氏变换的性质：

由 $\frac{2s + 5}{s^2 + 4s + 13} = 2\frac{s + 2}{(s + 2)^2 + 3^2} + \frac{1}{3}\frac{3}{(s + 2)^2 + 3^2}$ 以及 $\mathcal{L}[\sin 3t] = \frac{3}{s^2 + 3^2}, \mathcal{L}[\cos 3t] = \frac{s}{s^2 + 3^2}$ , 结合位移性质可得 $\mathcal{L}^{-1}\left[\frac{2s + 5}{s^2 + 4s + 13}\right] = 2\mathcal{L}^{-1}\left[\frac{s + 2}{(s + 2)^2 + 3^2}\right] + \frac{1}{3}\mathcal{L}^{-1}\left[\frac{3}{(s + 2)^2 + 3^2}\right] = 2e^{-2t}\cos 3t + \frac{1}{3} e^{-2t}\sin 3t$ 

注 利用位移性质求像原函数 $f(t) = \mathcal{L}^{-1}[F(s)]$ ，一方面要将 $F(s)$ 写成 $F_{1}(s - a)$ 的形式，另一方面 $F_{1}(s)$ 的像原函数 $\mathcal{L}^{-1}[F_{1}(s)] = f_{1}(t)$ 要求是已知的或容易求出。

用公式: 函数 $F(s)=\frac{2s+5}{s^{2}+4s+13}$ 有两个简单极点: -2-3i, -2+3i, 且 $\lim_{s\to\infty}F(s)=0$ . 由公式

$$
\begin{array}{r l} \mathcal {L} ^ {- 1} [ F (s) ] & = \operatorname{Res} \left[ \frac {2 s + 5}{s ^ {2} + 4 s + 1 3} e ^ {u}, - 2 - 3 i \right] + \\ & \quad \operatorname{Res} \left[ \frac {2 s + 5}{s ^ {2} + 4 s + 1 3} e ^ {u}, - 2 + 3 i \right] = \\ & \quad \left. \frac {(2 s + 5) e ^ {s t}}{(s ^ {2} + 4 s + 1 3) ^ {\prime}} \right| _ {s = - 2, 3 i} + \end{array}
$$

$$
\begin{array}{l} \frac {(2 s + 5) e ^ {s t}}{(s ^ {2} + 4 s + 1 3) ^ {\prime}} \Big | _ {s = - 2 + 3 i} = \\ \left(1 + \frac {1}{6} i\right) e ^ {- 2 t - 3 i t} + \left(1 - \frac {1}{6} i\right) e ^ {- 2 t + 3 i t} = \\ e ^ {- 2 t} \left(2 \cos 3 t + \frac {1}{3} \sin 3 t\right) \end{array}
$$

(2) 用卷积定理：

由 $\frac{s}{(s^2 + a^2)^2} = \frac{s}{s^2 + a^2}\frac{1}{s^2 + a^2} = F_1(s)F_2(s)$ ，其中 $F_{1}(s) =$ $\frac{s}{s^{2} + a^{2}},F_{2}(s) = \frac{1}{s^{2} + a^{2}}.$ 不难看出

$$
\mathcal {L} ^ {- 1} \big [ F _ {1} (s) \big ] = f _ {1} (t) = \cos a t
$$

$$
\mathcal {L} ^ {- 1} \left[ F _ {2} (s) \right] = f _ {2} (t) = \frac {1}{a} \sin a t
$$

于是由卷积定理

$$
\begin{array}{r l} \mathcal {L} ^ {- 1} \left[ \frac {s}{(s ^ {2} + a ^ {2}) ^ {2}} \right] & = \mathcal {L} ^ {- 1} \left[ F _ {1} (s) F _ {2} (s) \right] = f _ {1} (t) * f _ {2} (t) = \\ & \frac {1}{a} \int_ {0} ^ {t} \cos a x \sin a (t - x) d x = \frac {t}{2 a} \sin a t \end{array}
$$

注 此题也可用公式求拉氏逆变换，利用卷积定理求 $F(s)$ 的拉氏逆变换，要求将 $F(s)$ 写成 $F_{1}(s)F_{2}(s)$ 的形式，而且 $F_{1}^{\prime}(s)$ 与 $F_{2}(s)$ 的拉氏逆变换是已知的或容易求出。

(3) 注意到 $\frac{e^{-5s}}{s^{2}-9}$ 中有函数 $e^{-5s}$ ，可利用延迟性质：

$$
\mathcal {L} ^ {- 1} \big [ \mathrm{e} ^ {- a s} F (s) \big ] = f (t - a) u (t - a) \quad (\text { 见   例 } 8. 5)
$$

此时只须求出函数 $F(s)$ 的拉氏逆变换 $\mathcal{L}^{-1}[F(s)] = f(t)$ 即可.

因

$$
\mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} - 9} \right] = \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} - 9}, 3 \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} - 9}, - 3 \right] =
$$

$$
\frac {1}{6} \mathrm{e} ^ {3 t} - \frac {1}{6} \mathrm{e} ^ {- 3 t} = \frac {1}{3} \sinh 3 t
$$

所以由延迟性质可知

$$
\mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- 5 s}}{s ^ {2} - 9} \right] = \frac {1}{3} \sinh 3 (t - 5) u (t - 5)
$$

(4) 注意到函数 $\ln \frac{s^{2}-1}{s^{2}}$ 中有对数符号, 可利用微分性质:

$$
\mathcal {L} ^ {- 1} [ F (s) ] = \frac {(- 1) ^ {n}}{t ^ {n}} \mathcal {L} ^ {- 1} [ F ^ {(n)} (s) ]
$$

求其导数 $F^{(n)}(s)$ 的拉氏逆变换

令 $F(s) = \ln \frac{s^2 - 1}{s^2}$ , 则 $F'(s) = \frac{2s}{s^2 - 1} - \frac{2}{s}$ , 而且

$$
\begin{array}{r l} \mathcal {L} ^ {- 1} [ F ^ {\prime} (s) ] & = 2 \mathcal {L} ^ {- 1} \left[ \frac {s}{s ^ {2} - 1} \right] - 2 \mathcal {L} ^ {- 1} \left[ \frac {1}{s} \right] = \\ & 2 \mathrm{cosh} t - 2 u (t) \end{array}
$$

所以由微分性质可知

$$
\begin{array}{r l} \mathcal {L} ^ {- 1} \left[ \ln \frac {s ^ {2} - 1}{s ^ {2}} \right] & = \frac {(- 1)}{t} \mathcal {L} ^ {- 1} [ F ^ {\prime} (s) ] = \\ & \frac {2}{t} (u (t) - \cosh (t)) \end{array}
$$

例8.7 利用卷积定理证明

$$
\mathcal {L} ^ {- 1} \left[ \frac {1}{\sqrt {s} (s - 1)} \right] = \frac {2}{\sqrt {\pi}} e ^ {t} \int_ {0} ^ {\sqrt {t}} e ^ {- \tau^ {2}} d \tau
$$

并利用此结论：

(i) 求 $\mathscr{L}^{-1}\left[\frac{1}{s\sqrt{s+1}}\right]$ ;

(ii) 计算积分 $\int_{0}^{+\infty} e^{-t} \operatorname{erf} \sqrt{t} \, \mathrm{d}t$ ，其中 $\operatorname{erf} \sqrt{t} = \frac{2}{\sqrt{\pi}} \int_{0}^{\sqrt{t}} e^{-u^2} \, \mathrm{d}u$ 称为误差函数。

【分析】利用卷积定理证明此题，要求将 $F(s) = \frac{1}{\sqrt{s}(s - 1)}$ 写成 $F_{1}(s)F_{2}(s)$ 的形式，而且 $\mathcal{L}^{-1}[F_1(s)] = f_1(t)$ 

与 $\mathcal{L}^{-1}[F_2(s)] = f_2(t)$ 容易求出，不难看出，若令 $F_{1}(s) = \frac{1}{\sqrt{s}}$ $F_{2}(s) = \frac{1}{s - 1}$ ，则由公式

$$
\mathcal {L} [ t ^ {m} ] = \frac {\Gamma (m + 1)}{s ^ {m + 1}} \quad (\mathrm{Re} (s) > 0, m > - 1 \text {为实数})
$$

取 $m = -\frac{1}{2}$ 可知

$$
f _ {1} (t) = \mathcal {L} ^ {- 1} \left[ \frac {1}{\sqrt {s}} \right] = \frac {1}{\Gamma \left(\frac {1}{2}\right)} \frac {1}{\sqrt {t}} = \frac {1}{\sqrt {\pi}} \frac {1}{\sqrt {t}}
$$

而 $f_{2}(t) = \mathcal{L}^{-1}\left[\frac{1}{s - 1}\right] = \mathrm{e}^{t}$ 是已知的。于是只须用卷积定理及卷积的定义验证此题。

证 由卷积定理及卷积的定义可知

$$
\begin{array}{r l} \mathcal {L} ^ {- 1} \left[ \frac {1}{\sqrt {s} (s - 1)} \right] & = \mathcal {L} ^ {- 1} \left[ \frac {1}{\sqrt {s}} \frac {1}{s - 1} \right] = \\ & \mathcal {L} ^ {- 1} \left[ \frac {1}{\sqrt {s}} \right] * \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 1} \right] = \\ & \frac {1}{\sqrt {\pi}} \left(\frac {1}{\sqrt {t}} * e ^ {t}\right) = \\ & \frac {1}{\sqrt {\pi}} \int_ {0} ^ {t} \frac {1}{\sqrt {x}} e ^ {t - x} d x = \\ & \frac {2}{\sqrt {\pi}} e ^ {t} \int_ {0} ^ {t} e ^ {- x} d \sqrt {x} (\text {令} \sqrt {x} = \tau) = \\ & \frac {2}{\sqrt {\pi}} e ^ {t} \int_ {0} ^ {\sqrt {\tau}} e ^ {- \tau^ {2}} d \tau \end{array}
$$

结论成立.

(i) 利用上述结论容易看出, 若记 $F(s) = \frac{1}{\sqrt{s}(s - 1)}$ , 则 $\frac{1}{s\sqrt{s + 1}} = F(s + 1)$ . 那么用位移性质可知

$$
\begin{array}{r l} {\mathcal {L} ^ {- 1} \Big [ \frac {1}{s \sqrt {s + 1}} \Big ] = \mathcal {L} ^ {- 1} \big [ F (s + 1) \big ] =} & \\ & {\mathrm{e} ^ {- t} \mathcal {L} ^ {- 1} \big [ F (s) \big ] (\text {用上面得到的结论}) =} \\ & {\frac {2}{\sqrt {\pi}} \int_ {0} ^ {\sqrt {t}} \mathrm{e} ^ {- r ^ {2}} \mathrm{d} r (= \mathrm{erf} \sqrt {t})} \end{array}
$$

(ii) 利用例 8.2 的注给出的公式：

$$
\int_ {0} ^ {+ \infty} \frac {f (t)}{t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \mathcal {L} [ f (t) ] \mathrm{d} s
$$

得

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} e ^ {- t} \operatorname{erf} \sqrt {t} d t & = \int_ {0} ^ {+ \infty} \frac {t e ^ {- t} \operatorname{erf} \sqrt {t}}{t} d t = \\ & \int_ {0} ^ {\infty} \mathscr {L} [ t e ^ {- t} \operatorname{erf} \sqrt {t} ] d s \end{array}
$$

由结论(i)， $\mathcal{L}\left[\frac{2}{\sqrt{\pi}}\int_{0}^{\sqrt{t}}e^{-r^{2}}dr\right]=\frac{1}{s\sqrt{s+1}}$ ，结合位移性质得

$$
\begin{array}{r l} \mathcal {L} [ \mathrm{e} ^ {- t} \operatorname{erf} \sqrt {t} ] & = \mathcal {L} \left[ \mathrm{e} ^ {- t} \frac {2}{\sqrt {\pi}} \int_ {0} ^ {\sqrt {t}} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} \tau \right] = \\ & \frac {1}{(s + 1) \sqrt {s + 2}} \end{array}
$$

再由微分性质可知

$$
\mathcal {L} [ t \mathrm{e} ^ {- t} \operatorname{erf} \sqrt {t} ] = (- 1) \frac {\mathrm{d}}{\mathrm{d} s} \left(\frac {1}{(s + 1) \sqrt {s + 2}}\right)
$$

于是

$$
\int_ {0} ^ {+ \infty} e ^ {- t} \operatorname{erf} \sqrt {t} d t = \int_ {0} ^ {\infty} (- 1) \frac {d}{d s} \left(\frac {1}{(s + 1) \sqrt {s + 2}}\right) d s = - \left. \frac {1}{(s + 1) \sqrt {s + 2}} \right| _ {0} ^ {\infty} = \frac {1}{\sqrt {2}}
$$

注 由拉氏变换的定义及上面结论(i)也可推知 $\int_{0}^{\infty}\mathrm{e}^{-t}\mathrm{erf}\sqrt{t}\mathrm{d}t =$ $\mathcal{L}[\operatorname {erf}\sqrt{t}] \bigg|_{s = 1} = \frac{1}{s\sqrt{s + 1}}\bigg|_{s = 1} = \frac{1}{\sqrt{2}}.$ 

例8.8 设 $\mathcal{L}[f(t)] = F(s)$ , $\mathcal{L}[g(t)] = G(s)$ , 试证明

$$
s F (s) G (s) = \mathscr {L} \left[ f (0) g (t) + \int_ {0} ^ {t} f ^ {\prime} (\tau) g (t - \tau) \mathrm{d} \tau \right]
$$

证 不难看出 $\int_0^t f'(\tau)g(t - \tau)\mathrm{d}\tau = f'(t)*g(t)$ 

于是

$$
\mathcal {L} \Big [ f (0) g (t) + \int_ {0} ^ {t} f ^ {\prime} (\tau) g (t - \tau) \mathrm{d} \tau \Big ] (\text {由线性性质}) =
$$

$$
f (0) \mathcal {L} [ g (t) ] + \mathcal {L} \left[ \int_ {0} ^ {t} f ^ {\prime} (\tau) g (t - \tau) \mathrm{d} \tau \right] =
$$

$f(0)G(s) + \mathcal{L}[f'(t)*g(t)]$ （由卷积定理） $=$ 

$f(0)G(s) + \mathcal{L}[f'(t)]\mathcal{L}[g(t)]$ （由微分性质） $=$ 

$$
f (0) G (s) + (s F (s) - f (0)) G (s) = s F (s) G (s)
$$

例8.9 求解变系数二阶线性微分方程

$$
t y ^ {\prime \prime} + 2 (t - 1) y ^ {\prime} + (t - 2) y = 0
$$

【分析】用拉氏变换求解微分方程,主要是利用拉氏变换的微分性质,将方程化为易求出像函数的方程.然后解出像函数,再取拉氏逆变换即可.

解 对方程的两边取拉氏变换，并设 $\mathcal{L}[y(t)] = \varphi(s)$ ，由拉氏变换的线性性质与微分性质（见例8.4）可知

$$
\begin{array}{r l} & {\mathcal {L} [ t y ^ {\prime \prime} ] + 2 \mathcal {L} [ t y ^ {\prime} ] - 2 \mathcal {L} [ y ^ {\prime} ] + \mathcal {L} [ t y ] - 2 \mathcal {L} [ y ] = 0} \\ & {- (s ^ {2} \varphi (s) - s y (0) - y ^ {\prime} (0)) ^ {\prime} - 2 (s \varphi (s) - y (0)) ^ {\prime} -} \\ & {2 (s \varphi (s) - y (0)) - \phi^ {\prime} (s) - 2 \varphi (s) = 0} \end{array}
$$

或

$$
(s + 1) ^ {2} \varphi (s) + 4 (s + 1) \varphi (s) = 3 y (0)
$$

这是一个关于像函数 $\varphi(s)$ 的一阶线性微分方程, 可用常数变易法求出其通解为

$$
\varphi (s) = \frac {y (0)}{s + 1} + \frac {c}{(s + 1) ^ {4}} \quad (c \text {为任意常数})
$$

取拉氏逆变换可得原二阶线性微分方程的解为

$$
\begin{array}{r l} y (t) & = \mathcal {L} ^ {- 1} [ \varphi (s) ] = \mathcal {L} ^ {- 1} \Big [ \frac {y (0)}{s + 1} + \frac {c}{(s + 1) ^ {4}} \Big ] = \\ & y (0) \mathcal {L} ^ {- 1} \Big [ \frac {1}{s + 1} \Big ] + c \mathcal {L} ^ {- 1} \Big [ \frac {1}{(s + 1) ^ {4}} \Big ] = \\ & y (0) e ^ {- t} + c _ {1} t ^ {3} e ^ {- t} (c _ {1} \text {为任意常数}) \end{array}
$$

例8.10 求方程组

$$
\left\{ \begin{array}{l} y ^ {\prime} + 2 y + 6 \int_ {0} ^ {t} z \mathrm{d} t = - 2 u (t) \\ y ^ {\prime} + z ^ {\prime} + z = 0 \end{array} \right.
$$

满足初始条件 $y(0) = -5$ 及 $z(0) = 6$ 的解.

【分析】这是一个含有未知函数 $y(t)$ 与 $z(t)$ 微分与积分的方程组。通过对每个方程两边取拉氏变换并运用其微分与积分性质，可将方程组化为未知函数的像函数的代数方程组，求出像函数，然后取拉氏逆变换即可。

解 对方程组中的每个方程两边取拉氏变换, 设 $\mathcal{L}[y(t)] = Y(s)$ , $\mathcal{L}[z(t)] = Z(s)$ , 并考虑到初始条件 $y(0) = -5$ 及 $z(0) = 6$ , 由微分性质与积分性质可得像函数满足的方程组为

$$
\left\{ \begin{array}{l} s \mathcal {L} [ y ] + 5 + 2 \mathcal {L} [ y ] + \frac {6}{s} \mathcal {L} [ z ] = - \frac {2}{s} \\ s \mathcal {L} [ y ] + 5 + s \mathcal {L} [ z ] - 6 + \mathcal {L} [ z ] = 0 \end{array} \right.
$$

或

$$
\left\{ \begin{array}{l} (s ^ {2} + 2 s) Y (s) + 6 Z (s) = - 2 - 5 s \\ s X (s) + (s + 1) Z (s) = 1 \end{array} \right.
$$

解此代数方程组可知

$$
Y (s) = \frac {- 5 s ^ {2} - 7 s - 8}{s (s ^ {2} + 3 s - 4)}, \quad Z (s) = \frac {2 (3 s + 2)}{s ^ {2} + 3 s - 4}
$$

对每一像函数取拉氏逆变换可得所求的解为

$$
\begin{array}{r l} y (t) & = \mathcal {L} ^ {- 1} \left[ \frac {- 5 s ^ {2} - 7 s - 8}{s (s ^ {2} + 3 s - 4)} \right] = \\ & \mathcal {L} ^ {- 1} \left[ \frac {2}{s} - \frac {4}{s - 1} - \frac {3}{s + 4} \right] = \end{array}
$$

$$
\begin{array}{r l} & 2 u (t) - 4 \mathrm{e} ^ {t} - 3 \mathrm{e} ^ {- 4 t} \\ z (t) = & \mathcal {L} ^ {- 1} \left[ \frac {2 (3 s + 2)}{s ^ {2} + 3 s - 4} \right] = \\ & \mathcal {L} ^ {- 1} \left[ \frac {2}{s - 1} + \frac {4}{s + 4} \right] = 2 \mathrm{e} ^ {t} + 4 \mathrm{e} ^ {- 4 t} \end{array}
$$

例8.11 求微分方程组

$$
\left\{ \begin{array}{l} x ^ {\prime} + y + z ^ {\prime} = 1 \\ x + y ^ {\prime} + z = 0 \\ y + 4 z ^ {\prime} = 0 \end{array} \right.
$$

满足 $x(0) = 0, y(0) = 0, z(0) = 0$ 的解.

解 对方程组中的每个方程两边取拉氏变换, 设 $\mathcal{L}[x(t)] = X(s)$ , $\mathcal{L}[y(t)] = Y(s)$ , $\mathcal{L}[z(t)] = Z(s)$ , 并考虑到初始条件 $x(0) = y(0) = z(0) = 0$ , 由微分性质可得像函数满足的方程组为

$$
\left\{ \begin{array}{l} s X (s) + Y (s) + s Z (s) = \frac {1}{s} \\ X (s) + s Y (s) + Z (s) = 0 \\ Y (s) + 4 s Z (s) = 0 \end{array} \right.
$$

解此代数方程组, 得

$$
X (s) = \frac {4 s ^ {2} - 1}{4 s ^ {2} (s ^ {2} - 1)}, \quad Y (s) = \frac {- 1}{s (s ^ {2} - 1)}, \quad Z (s) = \frac {1}{4 s ^ {2} (s ^ {2} - 1)}
$$

对每一像函数取拉氏逆变换,可得

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} \left[ \frac {4 s ^ {2} - 1}{4 s ^ {2} (s ^ {2} - 1)} \right] = \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \frac {3}{s ^ {2} - 1} + \frac {1}{s ^ {2}} \right] = \\ & \frac {1}{4} (3 \sinh t + t) \\ y (t) & = \mathcal {L} ^ {- 1} \left[ \frac {- 1}{s (s ^ {2} - 1)} \right] = \mathcal {L} ^ {- 1} \left[ \frac {1}{s} - \frac {s}{s ^ {2} - 1} \right] = \\ & 1 - \cosh t \\ z (t) & = \mathcal {L} ^ {- 1} \left[ \frac {1}{4 s ^ {2} (s ^ {2} - 1)} \right] = \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} - 1} - \frac {1}{s ^ {2}} \right] = \\ & \frac {1}{4} (\sinh t - t) \end{array}
$$

故所给微分方程组满足 $x(0) = y(0) = z(0) = 0$ 的解为

$$
x (t) = \frac {1}{4} (3 \sinh t + t), y (t) = 1 - \cosh t, z (t) = \frac {1}{4} (\sinh t - t)
$$

例8.12 求解积分方程

$$
f (t) = a t + \int_ {0} ^ {t} \sin (t - \tau) f (\tau) \mathrm{d} \tau
$$

【分析】观察方程中的定积分, 可知方程右边的积分是未知函数 $f(t)$ 与 $\sin t$ 的卷积, 那么通过对方程两边取拉氏变换并应用卷积定理可解出未知函数的像函数, 然后取拉氏逆变换即得 $f(t)$ .

解 对方程两边取拉氏变换, 并记 $\mathcal{L}[f(t)] = F(s)$ , 可得像函数 $F(s)$ 满足的方程为

$$
\mathcal {L} [ f (t) ] = a \mathcal {L} [ t ] + \mathcal {L} [ f (t) * \sin t ] (\text {由卷积定理})
$$

$$
F (s) = a \frac {1}{s ^ {2}} + F (s) \frac {1}{s ^ {2} + 1}
$$

解此代数方程得

$$
F (s) = \frac {a (s ^ {2} + 1)}{s ^ {4}}
$$

取拉氏逆变换可知

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \Big [ \frac {a (s ^ {2} + 1)}{s ^ {4}} \Big ] (\text {用公式}) = \mathrm{Res} \Big [ \frac {a (s ^ {2} + 1) \mathrm{e} ^ {u}}{s ^ {4}}, 0 \Big ] = \\ & \frac {a}{3 !} \{(s ^ {2} + 1) \mathrm{e} ^ {u} \} ^ {(3)} \big | _ {s = 0} = a \Big (t + \frac {t ^ {3}}{6} \Big) \end{array}
$$

例 8.13 质量为 m 的物体挂在弹性系数为 k 的弹簧一端(如图 13)，作用在物体上有外力 $f(t)$ 及与瞬时速度成正比的阻力。若物体自静止平衡位置 x=0 开始运动，求该物体的运动规律 $x=x(t)$ ，其中 t 表示时间。

【分析】 分析物体的受力情况, 注意到物体运动的速度(瞬时速度)为 $x'(t)$ , 加速度为 $x''(t)$ , 利用牛顿定理可得一微分方程, 然后用拉氏变换解此方程即可.

解 由虎克(Hooke)定律,在时刻 t 使物体回到平衡位置的

弹簧的恢复力是 $-kx(t)$ ，设与瞬时速度 $x'(t)$ 成正比的阻力为 $-\beta x'(t)$ . 根据牛顿(Newton)定理

$$
m x ^ {\prime \prime} (t) = - \beta x ^ {\prime} (t) - k x (t) + f (t)
$$

或

$$
m x ^ {\prime \prime} (t) + \beta x ^ {\prime} (t) + k x (t) = f (t)\tag{1}
$$

其初始条件为 $x(0) = 0, x'(0) = 0$ .

下面用拉氏变换求解此初值问题.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/26148fa5-bce3-4ea0-ab72-accdf170a120/3c2491350d756b6d0a18aab636ef389a2fa257e1df0fe2c9b6f1d6e1321c7bf1.jpg)


对方程(1)两边取拉氏变换,设 $\mathcal{L}[x(t)]=X(s),\mathcal{L}[f(t)]=F(s),$ 

图13

并考虑到初始条件 $x(0) = x'(0) = 0$ ，由微分性质可得像函数满足的代数方程为

$$
m s ^ {2} X (s) + \beta s X (s) + k X (s) = F (s)
$$

或

$$
(m s ^ {2} + \beta s + k) X (s) = F (s)
$$

解之得

$$
X (s) = \frac {F (s)}{m s ^ {2} + \beta s + k} = \frac {F (s)}{m \left[ \left(s + \frac {\beta}{2 m}\right) ^ {2} + R \right]}\tag{2}
$$

其中 $R = \frac{k}{m} - \frac{\beta^{2}}{4m^{2}}$ .

下面根据 R 的正负分三种情况求 $X(s)$ 的拉氏逆变换.

(1) 当 R > 0 时(即小阻尼时), 令 $R = \omega^{2}$ , 因为

$$
\mathcal {L} ^ {- 1} \left[ \frac {1}{\left(s + \frac {\beta}{2 m}\right) ^ {2} + \omega^ {2}} \right] = e ^ {- \frac {\beta}{2 m t}} \frac {\sin \omega t}{\omega}
$$

利用卷积定理,由(2)式得

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] = \frac {1}{m} \left(\mathrm{e} ^ {- \frac {\beta}{2 m} t} \frac {\sin \omega t}{\omega}\right) * f (t) = \\ & \frac {1}{\omega m} \int_ {0} ^ {t} f (\tau) \mathrm{e} ^ {- \frac {\beta}{2 m} (t - \tau)} \sin \omega (t - \tau) \mathrm{d} \tau \end{array}
$$

(2) 当 R = 0 时(即临界阻尼时), 因为

$$
\mathcal {L} ^ {- 1} \left[ \frac {1}{\left(s + \frac {\beta}{2 m}\right) ^ {2}} \right] = t e ^ {- \frac {\beta}{2 m} t}
$$

利用卷积定理,由式(2)得

$$
\begin{array}{r l} x (t) & = \frac {1}{m} \left(t e ^ {- \frac {\beta}{2 m} t}\right) * f (t) = \\ & \frac {1}{m} \int_ {0} ^ {t} f (\tau) (t - \tau) e ^ {- \frac {\beta}{2 m} (t - \tau)} d \tau \end{array}
$$

(3) 当 $R < 0$ 时 (即大阻尼时), 我们令 $R = -\alpha^2$ , 则有

$$
\begin{array}{r l} \mathcal {L} ^ {- 1} \left[ \frac {1}{\left(s + \frac {R}{2 m}\right) ^ {2} + R} \right] & = \mathcal {L} ^ {- 1} \left[ \frac {1}{\left(s + \frac {\beta}{2 m}\right) ^ {2} - \alpha^ {2}} \right] = \\ & \mathrm{e} ^ {- \frac {\beta}{2 m} t} \frac {\sinh \alpha t}{\alpha} \end{array}
$$

于是利用卷积定理,由式(2)得

$$
\begin{array}{r l} x (t) & = \frac {1}{m} \left(\mathrm{e} ^ {- \frac {\beta}{2 m} t} \frac {\sinh \alpha t}{\alpha}\right) * f (t) = \\ & \frac {1}{\alpha m} \int_ {0} ^ {t} \mathrm{e} ^ {- \frac {\beta (t - \tau)}{2 m}} \sinh \alpha (t - \tau) f (\tau) \mathrm{d} \tau \end{array}
$$

由上可知, 对任意的外力 $f(t)$ 来说, 求该物体的运动规律问题. 变成了仅计算一个定积分的问题. 在推算过程中, 卷积定理起了关键的作用, 当 $f(t)$ 是某些特殊类型的函数时, 方程的解 $x(t)$ 可由(2)式直接求出或查拉氏变换表得到.

例 8.14 已知电路的有关数据如图 14 所示, 且初始电流为 0, 试求各支路上的电流 $i_{1}(t)$ 及 $i_{2}(t)$ .

【分析】考虑各元件两端的电压，用一些熟悉的关系式．如
对一个RLC串联电路，若回路中电流为 $i(t)$ ，那么电阻 $R$ 两端电压 $u_{R} = Ri(t)$ ，线圈 $L$ 两端电压为 $u_{L} = L\frac{\mathrm{d}i(t)}{\mathrm{d}t}$ ，而电容器 $C$ 两端电压 $u_{C}$ 由关系式 $i(t) = C\frac{\mathrm{d}u_{C}}{\mathrm{d}t}$ 确定。根据基尔霍夫(Kirchhoff)定律可得一微分（或积分）方程，然后用拉氏变换解此方程即可。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/9c1e270408aa8a093fde1452aaa1a6e35252b0930682b0a8cafb140a0dd65bdf.jpg)



图14


解 设 NPJK 中电流为 $i(t)$ , $i(t)$ 在节点 K 处分为 $i_{1}$ 与 $i_{2}$ ，所以 $i = i_{1} + i_{2}$ .

在 JKNPJ 与 KLMNK 回路中, 分别应用基尔霍尔定律, 得

$$
\left\{ \begin{array}{l} 2 0 i + 2 i _ {1} ^ {\prime} + 1 0 i _ {1} = 1 2 0 \\ 4 i _ {2} ^ {\prime} + 2 0 i _ {2} - 1 0 i _ {1} - 2 i _ {1} ^ {\prime} = 0 \end{array} \right.
$$

其中 $i = i_{1} + i_{2}$ ，初始条件为 $i_{1}(0) = i_{2}(0) = 0$ 。

下面用拉氏变换求解此初值问题.

对方程组中每个方程两边取拉氏变换，设 $\mathcal{L}[i_1] = I_1(s)$ ， $\mathcal{L}[i_2] = I_2(s)$ ，并考虑到初始条件 $i_1(0) = i_2(0) = 0$ ，由微分性质可得

$$
\left\{ \begin{array}{l} (3 0 + 2 s) I _ {1} + 2 0 I _ {2} = \frac {1 2 0}{s} \\ - (1 0 + 2 s) I _ {1} + (4 s + 2 0) I _ {2} = 0 \end{array} \right.
$$

解之得

$$
I _ {1} = \frac {6 0}{s (s + 2 0)} = 3 \left(\frac {1}{s} - \frac {1}{s + 2 0}\right)
$$

$$
I _ {2} = \frac {3 0}{s (s + 2 0)} = \frac {3}{2} \left(\frac {1}{s} - \frac {1}{s + 2 0}\right)
$$

对每一像函数取拉氏逆变换可得

$$
i _ {1} (t) = 3 \left(1 - e ^ {- 2 0 t}\right)
$$

$$
i _ {2} (t) = \frac {3}{2} (1 - e ^ {- 2 0 t})
$$

例8.15 求当 $x > 0, t > 0$ 时，偏微分方程

$$
\frac {\partial^ {2} u (x , t)}{\partial t ^ {2}} = a ^ {2} \frac {\partial^ {2} u (x , t)}{\partial x ^ {2}} \quad (a > 0)
$$

满足边界条件

$$
u (0, t) = \varphi (t), \quad \lim _ {x \rightarrow + \infty} u (x, t) = 0
$$

以及初始条件

$$
u(x,0)=0,\quad u_t(x,0)=0
$$

的解 $u(x, t)$ .

【分析】所给的方程是由未知函数 $u(x, t)$ 偏导数构成的（称为偏微分方程）。注意到偏导数如 $\frac{\partial u(x, t)}{\partial t}$ 其实就是把 $x$ 看作常数（固定）时 $u(x, t)$ 对 $t$ 的导数，我们可用拉氏变换求解此问题。

解 分以几步进行.

第一步:先把x看作常数,设关于变量t的函数 $u(x,t)$ 的拉氏变换为 $U(x,s)$ ,即

$$
U(x,s)=\mathcal L[u(x,t)]=\int_0^\infty u(x,t)e^{-st}\,dt.\tag{1}
$$

它显然是 $x, s$ 的二元函数。由拉氏变换的微分性质及初始条件可得

$$
\begin{array}{r l} \mathcal {L} \Big [ \frac {\partial^ {2} u (x , t)}{\partial t ^ {2}} \Big ] & = \mathcal {L} \Big [ \frac {\mathrm{d} ^ {2} u (x , t)}{\mathrm{d} t ^ {2}} \Big ] = \\ & s ^ {2} U (x, s) - s u (x, 0) - \\ & u _ {t} (x, 0) = s ^ {2} U (x, s) \end{array}\tag{2}
$$

第二步:对边界条件 $u(0,t)=\varphi(t)$ 两边取拉氏变换得

$$
\mathcal {L} [ u (0, t) ] = \int_ {0} ^ {+ \infty} u (0, t) \mathrm{e} ^ {- s t} \mathrm{d} t = \mathcal {L} [ \varphi (t) ] \stackrel {\text { def }} {=} \Phi (s)
$$

与式(1)作比较可知此边界条件取拉氏变换后为

$$
U (x, s) \mid_ {x = 0} = U (0, s) = \Phi (s)\tag{3}
$$

又 $\lim_{x\to +\infty}u(x,t) = 0$ ，可知当 $x$ 充分大时，对所有 $t > 0$ 

$$
\vert u (x, t) - 0 \vert = \vert u (x, t) \vert <   \varepsilon
$$

其中 $\varepsilon$ 为任意给定的正数．所以

$$
\begin{array}{r l} | U (x, s) - 0 | & = \left| \int_ {0} ^ {+ \infty} u (x, t) e ^ {- s t} d t \right| \leqslant \\ & \varepsilon \int_ {0} ^ {+ \infty} | e ^ {- s t} | d t = \frac {\varepsilon}{\operatorname{Re} (s)} \quad (\operatorname{Re} (s) > 0) \end{array}
$$

即

$$
\lim _ {x \rightarrow + \infty} U (x, s) = 0\tag{4}
$$

第三步:由式(1)两边对 x 求导数(此时 s 看作是固定的,求导运算不妨设可以在积分号下进行)得.

$$
\frac{\partial^2 U(x,s)}{\partial x^2}=\int_0^\infty\frac{\partial^2u(x,t)}{\partial x^2}e^{-st}\,dt.\tag{5}
$$

不难看出，式(5)右边正是关于 $t$ 的函数 $\frac{\partial^2 u(x, t)}{\partial x^2}$ 的拉氏变换。

第四步: 将所给的偏微分方程两边对自变量 t 取拉氏变换, 并由式(2)与式(5)得

$$
s ^ {2} U (x, s) = a ^ {2} \frac {\partial^ {2} U (x , s)}{\partial x ^ {2}}\tag{6}
$$

若把 $s$ 暂时看作常数, 那么式(6)就是以 $x$ 为自变量的常微分方程 (二阶常系数线性微分方程), 其通解为

$$
U (x, s) = c _ {1} \mathrm{e} ^ {\frac {s}{a} x} + c _ {2} \mathrm{e} ^ {- \frac {s}{a} x}
$$

而由条件式(4)可知 $c_{1} = 0$ ，由条件式(3)中知 $c_{2} = \Phi (s)$ ，故

$$
U (x, s) = \Phi (s) \mathrm{e} ^ {- \frac {s}{a} x}
$$

第五步:由 $U(x,s)=\Phi(s)e^{-\frac{s}{a}x}$ ，求关于 s 的函数的拉氏逆变换得

$$
u (x, t) = \mathscr {L} ^ {- 1} \left[ \Phi (s) e ^ {- \frac {s}{a} x} \right]
$$

注意到 $\mathcal{L}[\varphi(t)] = \Phi(s)$ ，那么由拉氏变换的延迟性质（见例8.6(3))可知所给问题的解为

$$
u(x,t)=\varphi(t-x/a)H(t-x/a),\quad H\text{ 为单位阶跃函数。}
$$

注1 把 $s$ 看作常数时, 方程(6)可写为

$$
\frac {\mathrm{d} ^ {2} U (x , s)}{\mathrm{d} x ^ {2}} - \left(\frac {s}{a}\right) ^ {2} U (x, s) = 0
$$

其特征方程为

$$
r ^ {2} - \left(\frac {s}{a}\right) ^ {2} = 0
$$

特征根 $r_1=s/a,r_2=-s/a$，通解为 $U(x,s)=c_1(s)e^{sx/a}+c_2(s)e^{-sx/a}$（$\operatorname{Re}s>0$）。

注2 边界条件 $\lim_{x\to +\infty}u(x,t) = 0$ 应理解为：对于任意给定的 $\varepsilon >0$ ，总存在正数 $M = M(\varepsilon)$ ，当 $x > M$ 时不等式

$$
\left| u (x, t) - 0 \right| <   \varepsilon
$$

对一切 $t>0$ 成立（这里明确采用关于时间的一致衰减假设；仅逐点衰减时须另有支配条件）。

例8.16 求当 $0 < x < l, t > 0$ 时，偏微分方程

$$
\frac {\partial u (x , t)}{\partial t} = a ^ {2} \frac {\partial^ {2} u (x , t)}{\partial x ^ {2}} \quad (a > 0)
$$

满足边界条件

$$
u _ {x} (0, t) = 0, \quad u (l, t) = u _ {1} (\text {常数})
$$

以及初始条件

$$
u (x, 0) = u _ {0} (\text {常数})
$$

的解 $u(x, t)$ .

解 分以下几步进行.

第一步:先把x看作常数,设关于变量t的函数 $u(x,t)$ 的拉氏变换为 $U(x,s)$ ,即

$$
U (x, s) = \mathcal {L} [ u (x, t) ] = \int_ {0} ^ {+ \infty} u (x, t) \mathrm{e} ^ {- s t} \mathrm{d} t\tag{1}
$$

它显然是 $x, s$ 的二元函数。由拉氏变换的微分性质及初始条件可得

$$
\begin{array}{r l} \mathcal {L} \Big [ \frac {\partial u (x , t)}{\partial t} \Big ] & = \mathcal {L} \Big [ \frac {\mathrm{d} u (x , t)}{\mathrm{d} t} \Big ] = \\ & s U (x, s) - u (x, 0) = \\ & s U (x, s) - u _ {0} \end{array}\tag{2}
$$

第二步:对边界条件 $u(l, t) = u_{1}$ 两边取拉氏变换得

$$
\mathcal {L} [ u (l, t) ] = \int_ {0} ^ {+ \infty} u (l, t) \mathrm{e} ^ {- s t} \mathrm{d} t = \mathcal {L} [ u _ {1} ] = \frac {u _ {1}}{s}
$$

与式(1)作比较可知此边界条件取拉氏变换后为

$$
U (x, s) \mid_ {x = l} = U (l, s) = \frac {u _ {1}}{s}\tag{3}
$$

而另一边界条件 $u_{x}(0,t) = 0$ 两边取拉氏变换后给出

$$
\mathcal {L} [ u _ {x} (0, t) ] = \int_ {0} ^ {+ \infty} u _ {x} (0, t) \mathrm{e} ^ {- s t} \mathrm{d} t = 0\tag{4}
$$

第三步:由式(1)两边对 x 求导数(此时 s 看作是固定的,求导运算不妨设可以在积分号下进行)得

$$
\frac {\partial U (x , s)}{\partial x} = \int_ {0} ^ {+ \infty} u _ {x} (x, t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

与式(4)作比较可知,边界条件 $u_{x}(0,t)=0$ 两边取拉氏变换后为

$$
\left. \frac {\partial U (x , s)}{\partial x} \right| _ {x = 0} = 0\tag{5}
$$

此外

$$
\frac {\partial^ {2} U (x , s)}{\partial x ^ {2}} = \int_ {0} ^ {+ \infty} \frac {\partial^ {2} u (x , t)}{\partial x ^ {2}} \mathrm{e} ^ {- s t} \mathrm{d} t\tag{6}
$$

这个式子的右边正是关于 $t$ 的函数 $\frac{\partial^2 u(x, t)}{\partial x^2}$ 的拉氏变换.

第四步: 将所给的偏微分方程两边对自变量 t 取拉氏变换, 并由式(2)与式(6)得

$$
s U (x, s) - u _ {0} = a ^ {2} \frac {\partial^ {2} U (x , s)}{\partial x ^ {2}}
$$

若把 $s$ 暂时看作常数, 那么此式就是以 $x$ 为自变的常微分方程 (二阶常系数非齐次线性微分方程), 可写为

$$
\frac {\mathrm{d} ^ {2} U (x , s)}{\mathrm{d} x ^ {2}} - \frac {s}{a ^ {2}} U (x, s) = - \frac {u _ {0}}{a ^ {2}}
$$

用高等数学中的方法求得它的通解为

$$
U (x, s) = C _ {1} \mathrm{e} ^ {- \frac {\sqrt {s}}{a} x} + C _ {2} \mathrm{e} ^ {- \frac {\sqrt {s}}{a} x} + \frac {u _ {0}}{s}
$$

而由条件式(3)与式(5)可知

$$
\left\{ \begin{array}{l} C _ {1} \mathrm{e} ^ {- \frac {\sqrt {s}}{a} t} + C _ {2} \mathrm{e} ^ {- \frac {\sqrt {s}}{a} t} = \frac {u _ {1} - u _ {0}}{s} \\ C _ {1} = C _ {2} \end{array} \right.
$$

解之得

$$
C _ {1} = C _ {2} = \frac {u _ {1} - u _ {0}}{2 s \cosh \frac {\sqrt {s}}{a} l}
$$

故

$$
U (x, s) = \frac {(u _ {1} - u _ {0}) \cosh \frac {\sqrt {s}}{a} x}{s \cosh \frac {\sqrt {s}}{a} l} + \frac {u _ {0}}{s}\tag{7}
$$

第五步：求像函数 $U(x, s)$ 关于 $s$ 的拉氏逆变换。对于复数 $s$ ，因 $\sqrt{s}$ 的两个值彼此相差一个正负号，而且双曲余弦函数为偶函数，所以像函数 $U(x, s)$ 实际上是 $s$ 的一个单值函数，它的全体奇点为

$$
s _ {0} = 0, s _ {k} = \frac {- \pi^ {2} a ^ {2} \left(k - \frac {1}{2}\right) ^ {2}}{l ^ {2}}, (k = 1, 2, 3, \dots)
$$

因为函数 $\cosh\frac{\sqrt{s}}{a}l$ 以 $-\frac{\pi^{2}a^{2}\left(k+\frac{1}{2}\right)^{2}}{l^{2}},(k=0,\pm1,\pm2,\cdots)$ 为一级零点，且 k 取 0, $\pm1,\pm2,\cdots$ 时，这些零点均包含在 $s_{k}(k=1,2,\cdots)$ 中，所以上述点均是函数 $U(x,s)$ 的一级极点．函数 $U(x,s)e^{st}$ 在这些极点的留数分别是

$$
\begin{array}{r l} & {\mathrm{Res} [ U (x, s) \mathrm{e} ^ {s t}, s _ {0} ] = (u _ {1} - u _ {0}) + u _ {0} = u _ {1}} \\ & {\mathrm{Res} [ U (x, s) \mathrm{e} ^ {s t}, s _ {k} ] =} \\ & {\mathrm{Res} \left[ \frac {(u _ {1} - u _ {0}) \cosh \frac {\sqrt {s}}{a} x}{s \cosh \frac {\sqrt {s}}{a} l} \mathrm{e} ^ {s t}, s _ {k} \right] + \mathrm{Res} \left[ \frac {u _ {0} \mathrm{e} ^ {s t}}{s}, s _ {k} \right] =} \\ & {\frac {(u _ {1} - u _ {0}) \cosh \frac {\sqrt {s}}{a} x}{s} \mathrm{e} ^ {s t}} \\ & {\frac {(u _ {1} - u _ {0}) \cosh \frac {\sqrt {s}}{a} x}{(c o s h \frac {\sqrt {s}}{a} l) !}} \\ & {\frac {(u _ {1} - u _ {0}) \cosh \frac {\sqrt {s}}{a} x}{l \sqrt {s _ {k}}} \frac {\mathrm{e} ^ {s t}}{\sinh \frac {\sqrt {s _ {k}}}{a} l}} \\ & {\frac {2 a (u _ {1} - u _ {0})}{l \sqrt {s _ {k}}} \frac {\cosh \frac {\sqrt {s _ {k}}}{a} x}{\sinh \frac {\sqrt {s _ {k}}}{a} l}} \\ & {\frac {2 (- 1) ^ {k} (u _ {1} - u _ {0})}{\pi (k - \frac {1}{2})} \cos \left[ (k - \frac {1}{2}) \frac {\pi x}{l} \right] c ^ {- \frac {\pi^ {2} a ^ {2}}{l ^ {2}} (k - \frac {1}{2}) ^ {2}},} \end{array}
$$

类似于拉氏逆变换公式的证明可得

$$
u (x, t) = \mathcal {L} ^ {- 1} [ U (x, s) ] =
$$

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} U (x, s) \mathrm{e} ^ {s t} \mathrm{d} s =
$$

$$
u _ {1} + \frac {2 (u _ {1} - u _ {0})}{\pi} \sum_ {k = 1} ^ {\infty} \frac {(- 1) ^ {k}}{k - \frac {1}{2}} \times
$$

$$
\cos \left[ \left(k - \frac {1}{2}\right) \frac {\pi x}{l} \right] e ^ {- \frac {\pi^ {2} a ^ {2}}{l ^ {2}} (k - \frac {1}{2}) ^ {2} t} (\beta > 0)
$$

注 上面解答过程中, 第一步是设出关于 $t$ 的函数 $u(x, t)$ 的拉氏变换 $U(x, s)$ , 然后用微分性质结合初始条件得到对 $t$ 的偏导数的拉氏变换. 第二步是考虑边界条件的拉氏变换. 把边界条件转化为 $U(x, s)$ 满足的条件, 第三步是考虑 $U(x, s)$ 对 $x$ 的偏导数 (只须在积分号下求导数), 把它看作函数 $u(x, t)$ 对 $x$ 的偏导函数的拉氏变换. 第四步对偏微分方程两边给自变量 $t$ 取拉氏变换, 把方程转化为 $U(x, s)$ 关于 $x$ 的常微分方程, 求出 $U(x, s)$ . 第五步是求 $U(x, s)$ 关于 $s$ 的拉氏逆变换, 得到所求的解 $u(x, t)$ .

## 二、习题八

1. 求下列函数的拉氏变换.

$$
(1) f (t) = \left\{ \begin{array}{l l} \sin t, & 0 <   t <   \pi \\ 0, & t > \pi \end{array} ; \right.
$$

$$
(2) f (t) = \left\{ \begin{array}{l l} t, & 0 <   t <   2 \\ 2, & t > 2 \end{array} ; \right.
$$

(3) $f(t) = \begin{cases} t, & 0 < t < b \\ 2b - t, & b \leqslant t < 2b \end{cases}$ ; 且 $f(t + 2b) = f(t)$ ;

(4) $f(t) = t\sinh t;$ 

(5) $f(t) = (t - 1)[u(t - 1) - u(t - 2)]$ ; 

(6) $f(t) = t^n\mathrm{e}^{at} + 5\delta (t)$ ; 

(7) $f(t) = tu(t - a)\mathrm{e}^{bt}(a > 0)$ ; 

(8) $f(t) = (1 - at)^{2}e^{-at}$ ; 

(9) $f(t) = \cos \alpha t\cos \beta t;$ (10) $f(t) = \sin^3 t;$ (11) $f(t) = \frac{\mathrm{e}^{-\alpha t}\sin bt\cosh ct}{t};$ (12) $f(t) = \frac{\mathrm{e}^{at} - \mathrm{e}^{bt}}{t};$ (13) $f(t) = \mathrm{e}^{-3t}\int_{0}^{t}t\sin 2t\mathrm{d}t;$ (14) $\bar{f} (t) = \mathrm{e}^{-5t}\int_{0}^{t}\frac{\sin 2t}{t}\mathrm{d}t.$ 

2. 计算下列积分.
(1) $\int_{0}^{+\infty}\frac{e^{-t}\sin^{2}t}{t}dt;$ (2) $\int_{0}^{+\infty}\frac{\sin^{2}t}{t^{2}}dt;$ (3) $\int_{0}^{+\infty}\frac{e^{-t}-e^{-2t}}{t}dt;$ (4) $\int_{0}^{+\infty}t^{3}e^{-t}\sin tdt.$ 

3. 利用延迟性质，求下列函数的拉氏逆变换：
(1) $F(s)=\frac{se^{-5s+1}}{s^{2}+4};$ (2) $F(s)=\frac{s^{2}+s+2}{s^{3}}e^{-s};$ (3) $F(s)=\frac{2e^{-s}-e^{-2s}}{(s+1)^{3}};$ (4) $F(s)=\frac{e^{-s}+e^{-2s}}{s^{2}-3s+2}$ 

## 4. 试利用卷积定理证明：

(1) $\mathcal{L}^{-1}\left[\frac{1}{(s^2 + a^2)^3}\right] = \frac{3}{8a^5} (\sin at - at\cos at) - \frac{1}{8a^3} t^2\sin at;$ 

(2) $\mathcal{L}^{-1}\left[\frac{s^2}{(s^2 + a^2)^2}\right] = \frac{1}{2a} (at\cos at + \sin at)$ . 

5. 求下列函数的拉氏逆变换.
(1) $F(s)=\frac{s^{2}}{(s^{2}+a^{2})(s^{2}+b^{2})}(a^{2}\neq b^{2})$ ;
(2) $F(s)=\frac{s+1}{(s+2)^{4}}$ ;
(3) $F(s)=\frac{s^{3}+8s^{2}+26s+22}{s^{3}+7s^{2}+14s+8}$ ;
(4) $F(s)=\ln\frac{s+a}{s+b};$ 

(5) $F(s) = \ln \frac{s^2 + 1}{s(s + 1)}$ ; 

(6) $F(s) = \arctan \frac{1}{s}$ 

6. 解下列积分方程：

(1) $y(t) + \int_{0}^{t} y(\tau) \, \mathrm{d}\tau = \mathrm{e}^{-t};$ 

(2) $y(t) = at - a^2 \int_{0}^{t} (t - \tau) y(\tau) \, \mathrm{d}\tau;$ 

(3) $y(t) = a \sin bt + c \int_{0}^{t} y(\tau) \sin b(t - \tau) \, \mathrm{d}\tau, (b > c > 0);$ 

(4) $1 - 2\sin t = y(t) + \int_0^t\mathrm{e}^{2(t - \tau)}y(\tau)\mathrm{d}\tau .$ 

7. 求解变系数二阶线性微分方程：

$$
t y ^ {\prime \prime} (t) - 2 y ^ {\prime} (t) + t y (t) = 0
$$

8. 设 $f(t)$ 为已知函数，试证微分方程组

$$
\left\{ \begin{array}{l} y ^ {\prime} (t) - 2 z ^ {\prime} (t) = f (t) \\ y ^ {\prime \prime} (t) - z ^ {\prime \prime} (t) + z (t) = 0 \end{array} \right.
$$

满足初始条件 $y(0) = y'(0) = z(0) = z'(0) = 0$ 的解是

$$
y (t) = \int_ {0} ^ {t} f (t) \mathrm{d} t - 2 \cos t * f (t), z (t) = - \cos t * f (t)
$$

9. 解下列方程及方程组：

$$
(1) y ^ {\prime} (t) - 4 y (t) + 4 \int_ {0} ^ {t} y (t) \mathrm{d} t = \frac {t ^ {3}}{3}, y (0) = 0;
$$

$$
(2) y ^ {\prime} (t) + 3 y (t) + 2 \int_ {0} ^ {t} y (t) \mathrm{d} t = 2 (u (t - 1) - u (t - 2)),
$$

(3) $\left\{ \begin{array}{l} x'' + 2x' + \int_0^t y \, \mathrm{d}t = 0 \\ 4x'' - x' + y = \mathrm{e}^{-t}, x(0) = 0, x'(0) = -1 \end{array} \right.$ 

10. 求解下列微分方程及微分方程组：

(1) $y'' + 4y' + 4y = (t - 2)e^{-(t-2)}u(t - 2), y(0) = 1,$ $y'(0) = -2;$ 

(2) $y'' + \omega^2 y = a[u(t) - u(t - b)], y(0) = y'(0) = 0;$ 

(3) $y'' + 3y'' + 3y' + y = 6e^{-t}, y(0) = y'(0) =$ 

$$
y ^ {(4)} + 2 y ^ {\prime \prime} + y = t \cos t, y (0) = 0, y ^ {\prime} (0) = 1, y ^ {\prime \prime} (0) =
$$

2, $y''(0) = \frac{1}{4}$ ; 

$$
\left\{ \begin{array}{l} x ^ {\prime \prime} - x + y + z = 0 \\ x + y ^ {\prime \prime} - y + z = 0 \\ x + y + z ^ {\prime \prime} - z = 0 \end{array} \right. \tag {5}
$$

$$
x (0) = 1, y (0) = z (0) = 0, x ^ {\prime} (0) = y ^ {\prime} (0) = z ^ {\prime} (0) = 0
$$

$$
\left\{ \begin{array}{l} (2 x ^ {\prime \prime} - x ^ {\prime} + 9 x) - (y ^ {\prime \prime} + y ^ {\prime} + 3 y) = 0 \\ (2 x ^ {\prime \prime} + x ^ {\prime} + 7 x) - (y ^ {\prime \prime} - y ^ {\prime} + 5 y) = 0 \end{array} \right. \tag {6}
$$

$$
x (0) = x ^ {\prime} (0) = 1, y (0) = y ^ {\prime} (0) = 0
$$

11. 求当 $x > 0, t > 0$ 时，偏微分方程

$$
\frac {\partial^ {2} u (x , t)}{\partial t ^ {2}} = a ^ {2} \frac {\partial^ {2} u (x , t)}{\partial x ^ {2}} + \cos \omega t \quad (a > 0, \omega \text {为常数})
$$

满足边界条件

$$
u (0, t) = 0, \quad \lim _ {x \rightarrow + \infty} u (x, t) = 0
$$

以及初始条件

$$
u (x, 0) = 0, \quad u _ {i} (x, 0) = 0
$$

的解 $u(x, t)$ .

12. 求当 $x > 0, t > 0$ 时，偏微分方程

$$
\frac {\partial u (x , t)}{\partial t} = a \frac {\partial^ {2} u (x , t)}{\partial x ^ {2}} - b u (x, t) \quad (a > 0)
$$

满足边界条件

$$
u (0, t) = 0, \quad \lim _ {x \rightarrow + \infty} u _ {x} (x, t) = 0
$$

以及初始条件

$$
u (x, 0) = u _ {0} (\text {常数})
$$

的解 $u(x, t)$ .

13. 求当 $x > 0, t > 0$ 时，偏微分方程

$$
\frac {\partial^ {2} u (x , t)}{\partial x ^ {2}} = a \frac {\partial^ {2} u (x , t)}{\partial t ^ {2}} + b \frac {\partial u (x , t)}{\partial t} + c u (x, t)
$$

满足边界条件

$$
u (0, t) = \varphi (t), \quad \lim _ {x \rightarrow + \infty} u (x, t) = 0
$$

以及初始条件

$$
u (x, 0) = 0, \quad u _ {t} (x, 0) = 0
$$

的解 $u(x, t)$ . 此处 $b^2 = ac, a > 0$ .

# 习题答案与提示

## 习题一

1.(1) 类似例 1.1 或直接由 $\frac{\eta - \cos\theta}{\eta + \cos\theta} = -\frac{\eta^{-1}\cos\theta - 1}{\eta^{-1}\cos\theta + 1}$ 用例
1.1 的结论，实部 $\frac{\sin^2\theta}{1 + 2\cos\varphi\cos\theta + \cos^2\theta}$ ，虚部 $\frac{2\sin\varphi\cos\theta}{1 + 2\cos\varphi\cos\theta + \cos^2\theta}$ ; (2) 由 $\left(\frac{1 - i}{1 + i}\right)^{2n} = (-i)^{2n}$ 得，实部 $= \begin{cases} -1, n \text{为奇数} \\ 1, n \text{为偶数} \end{cases}$ ，虚部 $= 0$ .

## 2. 参考例 1.4.

3. 由 $zx^{*} = |z|^{2} = 1$ 可知分母为分子的共轭复数除以 $z^{*}$ , 即得结论.

4.(1) 用求根公式，方程有两解 $z_{1} = \frac{3\sqrt{2}}{2} + \left(2 - \frac{3\sqrt{2}}{2}\right)\mathrm{i}, z_{2} = -\frac{3\sqrt{2}}{2} + \left(2 + \frac{3\sqrt{2}}{2}\right)\mathrm{i};$ (2) 令 $w = \frac{1 + z}{1 - z}$ ，方程变为 $w^{5} = 1$ ，解出 $w$ 再代入 $z = \frac{w - 1}{w + 1}$ 可得原方程的根为 $z = \mathrm{i}\tan \frac{\alpha}{2}$ ，其中 $\alpha = 0, \frac{2\pi}{5}, \frac{4\pi}{5}, \frac{6\pi}{5}, \frac{8\pi}{5}$ .

## 5. 参考例 1.7.

6.(1) 参考例 1.7 与例 1.8; (2) 与 (3) 可用复数的几何表示证明或从 $z = |z| \mathrm{e}^{\mathrm{i} \arg z}$ 出发证明.

7. 先由已给的复数关系(等式或不等式)直接看它表示什么轨迹，如果看不出，就将复数关系转化为 $x, y$ 间的关系后再观察。（1）焦点在 $z = -2$ ，长半轴为 $\frac{5}{2}$ 的椭圆；（2）焦点在 $z = \pm 2$ ，实半轴为 $\frac{3}{2}$ 的双曲线左枝的内部；（3）抛物线 $y^2 = 2x + 1$ ；（4）圆周 $|z - i| = \sqrt{2}$ 与 $|z + i| = \sqrt{2}$ 的内部，其公共部分除外；（5）上半平面内圆周 $|z - \sqrt{3}i| = 2$ 的外部；（6）圆周 $\left|z + \frac{5}{2}\right| = \frac{3}{2}$ 的外部。

8. 令 $z_{j} = x_{j} + \mathrm{i}y_{j}(j = 1,2,3)$ , 用三角形面积计算公式验证. 也可以令 $z_{1} - z_{3} = r_{1}\mathrm{e}^{\mathrm{i}\theta_{1}}, z_{2} - z_{3} = r_{2}\mathrm{e}^{\mathrm{i}\theta_{2}}$ , 代入 $\frac{1}{2}|z_2 - z_3|^2 \cdot \operatorname{Im}\left\{\frac{z_1 - z_3}{z_2 - z_3}\right\}$ 以后, 验证其绝对值就是 $\triangle z_{1}z_{2}z_{3}$ 的面积. 此时只须注意到 $|\sin (\theta_1 - \theta_2)| = \sin \angle z_3$ .

9. 利用复数的几何表示．由 $z_{1} + z_{2} = -(z_{3} + z_{4})$ 易知 $z_{1}z_{2} // z_{3}z_{4}$ ，同理 $z_{2}z_{3} // z_{1}z_{4}$ ，即得结论．

10. $xoy$ 平面上圆周一般方程为 $A(x^{2} + y^{2}) + Bx + Cy + D = 0$ . 其中 $A \neq 0, B^{2} + C^{2} > 4AD$ . 令 $z = x + iy$ , $x = \frac{z + z^{*}}{2}$ , $y = \frac{z - z^{*}}{2i}$ 即知复平面上圆周的一般方程. 也可由 $|z - z_{0}| = r$ 的两边平方后验证.

11.(1) 直接 $x = c$ 的像为圆周 $u^2 + v^2 - \frac{u}{c} = 0 (c = 0$ 时为轴 $u = 0)$ ; 直线 $y = c$ 的像为圆周 $u^2 + v^2 + \frac{v}{c} = 0 (c = 0$ 时为轴 $v = 0)$ ; 圆周 $|z| = R$ 的像为圆周 $|w| = \frac{1}{R}$ ; 射线 $\arg z = \alpha$ 的像为射线 $\arg w = -\alpha$ ; 圆周 $|z - 1| = 1$ 的像为直线 $u = \frac{1}{2}$ ; (2) 直线 $u = c$ 的原像为圆周 $x^2 + y^2 - \frac{x}{c} = 0 (c = 0$ 时为轴 $x = 0)$ ;

直线 $v = c$ 的原像为圆周 $x^{2} + y^{2} + \frac{y}{c} = 0 (c = 0$ 时为轴 $y = 0)$ (参考例1.12). 12. 函数 $w = z - \frac{1}{z}$ 将圆周 $|z| = R \neq 1$ 映射为椭圆： $\frac{u^2}{(R - \frac{1}{R})^2} + \frac{v^2}{(R + \frac{1}{R})^2} = 1$ ，圆周 $|z| = 1$ 映射为线段 $u = 0$ ， $-2 \leqslant v \leqslant 2$ (参见1.12).

13. 利用复数的向量表示, 验证两向量的点积为零. 或者验证 $\overrightarrow{oz_1} \perp \overrightarrow{oz_2} \Leftrightarrow |z_1 - z_2|^2 = |z_1|^2 + |z_2|^2 \Leftrightarrow \operatorname{Re}(z_1 z_2^*) = 0$ .

14. 由连续性定义讨论并参考例 1.13, (1) 在原点不连续; (2) 在原点连续, 因为当 $z \neq 0$ 时 $|f(z) - f(0)| = |\operatorname{Re}(z)| \leqslant |z|$ .

15. 从不等式 $|f(z)| - |f(z_0)| \leqslant |f(z) - f(z_0)|$ 即知.

16. 参考例 1.16. (1) 除了正实轴上的点 (包括 $z = 0$ ) 外, 处处连续; (2) 除了原点外, 处处连续.

17. 因 $|z_0|^n = |-(a_1 z_0^{n-1} + \cdots + a_n)| \leqslant |a_1||z_0|^{n-1} + |a_2||z_0|^{n-2} + \cdots + |a_n|$ , 即 $|z_0|^n - |a_1||z_0|^n - \cdots - |a_n| \leqslant 0$ , 所以利用例 1.18 证明后面中的结论, 便有 $|z_0| \leqslant \xi$ , 其中 $\xi$ 是方程 $z^n - |a_1| z^{n-1} - |a_2| z^{n-2} - \cdots - |a_n| = 0$ 的正实根 (其实也是唯一的正实根).

18. 显然正实数 $z \geqslant 0$ 不是方程 $p_0 + p_1 z + \cdots + p_n z^n = 0$ 的根。当 $|z| \leqslant 1$ 时 $|(1 - z)(p_0 + p_1 z + \cdots + p_n z^n)| = |p_0 - (p_0 - p_1) z - \cdots (p_{n-1} - p_n) z^n - p_n z^{n+1}| \geqslant p_0 - |(p_0 - p_1) z + (p_1 - p_2) z^2 + \cdots + (p_{n-1} - p_n) z^n + p_n z^{n+1}| > p_0 - [(p_0 - p_1) + (p_1 - p_2) + \cdots + (p_{n-1} - p_n) + p_n] = 0$ ，这里用到三角不等式 $||z_1| - |z_2|, \leqslant |z_1 \pm z_2| \leqslant |z_1| + |z_2|$ ，以及第二个不等式中等号成立的充要条件是复数 $z_1$ 与 $z_2$ 的辐角相等。因为 $(p_0 - p_1) z$ ，$(p_{1}-p_{2})z^{2},\cdots,(p_{n-1}-p_{n})z^{n},p_{n}z^{n+1}$ 的辐角不能都相等(除非 $z\geqslant0$ ,在此情形下结论显然成立).于是易知结论成立.

## 习题二

1. 参考例 2.1. 先用解析的充要条件验证, 再用公式 $f'(z) = u_x + \mathrm{i}v_x$ 求导数. (1) $f'(z) = 3z^2$ ; (2) $f'(z) = (z + 1)\mathrm{e}^z$ .

2. 参考例 2.4.

3. 参考例 2.5. (1) c = 1, b = -a, $f(z) = (1 - a\mathrm{i})z$ ;

$$
(2) a = b = - 1, f (z) = \mathrm{e} ^ {\mathrm{i} z}.
$$

4. 直线 $y = \pm x$ 及坐标轴把复平面分为八部分，在第一部分可去掉绝对值符号进行讨论。当 $0 < \arg z < \frac{\pi}{4}, -\pi < \arg z < \frac{-3\pi}{4}$ ，函数解析 $(f(z) = z^2)$ ，当 $\frac{\pi}{2} < \arg z < \frac{3\pi}{4}, -\frac{\pi}{2} < \arg z < -\frac{\pi}{4}$ ，函数亦解析 $(f(z) = -z^2)$ 。

## 5. 参考例 2.7.

6.(1) 用复合法则求偏导即知；(2) 由(1)题分开实虚部验证即可.

7. 由梯度的定义 $\operatorname{grad} u = \left\{\frac{\partial u}{\partial x}, \frac{\partial u}{\partial y}\right\}$ 及点积的坐标表示验证即可.

8. 参考例 2.8, 利用其证明中的关系式解出 $\frac{\partial u}{\partial x}$ 与 $\frac{\partial v}{\partial x}$ , 再由例 2.8 的结论用公式 $f'(z) = \frac{\partial u}{\partial x} + i\frac{\partial v}{\partial x}$ 即知结果.

9. 由例2.12的结论，及 $x = r\cos \varphi, y = r\sin \varphi$ ，用复合函数求导法则验证。

10. 参考例 2.7.

11. 令 $f(z) = u(x, y) + \mathrm{i}v(x, y) = F(x, y)$ ，则 $F(x, y)$ 是 $x, y$ 的有理函数。因 $y = \mathrm{i}(x - z)$ 是 $x, z$ 的有理函数，那么 $F(x, y)$ 

$y) = F[x, i(x - z)] \stackrel{\text{def}}{=} \phi(x, z)$ 是 $x, z$ 的有理函数，而且 $\frac{\partial \phi}{\partial x} = \frac{\partial F}{\partial x} + \frac{\partial F}{\partial y} \frac{\partial y}{\partial x} = \left(\frac{\partial u}{\partial x} + i \frac{\partial v}{\partial x}\right) + \left(\frac{\partial u}{\partial y} + i \frac{\partial v}{\partial y}\right) i = \left(\frac{\partial u}{\partial x} - \frac{\partial v}{\partial y}\right) + i \left(\frac{\partial u}{\partial y} + \frac{\partial v}{\partial x}\right) = 0.$ 由此可见 $\phi(x, z)$ 不含 $x$ ，仅是 $z$ 的有理函数。从而 $f(z) = F(x, y)$ 仅是 $z (z = x + iy)$ 的有理函数，由于 $\phi(x, z) = F(x, y) = F[x, i(x - z)]$ 中不含 $x$ ，所以在 $F(x, y)$ 中令 $x = z, y$ 换为 $0, F$ 不变；或者令 $x = 0, y$ 换为 $-iz = \frac{z}{i}, F$ 也不变，即 $f(z) = u(z, 0) + iv(z, 0) = u \left(0, \frac{z}{i}\right) + iv \left(0, \frac{z}{i}\right)$ .

12.(1) 由 $\operatorname{Re}\{\ln (z - 1)\} = \ln |z - 1|$ 可得结论；(2) 参考例2.2.

13.(1) 由 $|\sin (x + \mathrm{i}y)| = |\sin x\cosh y + \mathrm{i}\cos x\sinh y| = \sqrt{\sin^2x + \sinh^2y} \leqslant \sqrt{1 + \sinh^2y} = \cosh y \leqslant \mathrm{e}^{|y|}, |\sin (x + \mathrm{i}y)| \geqslant |\sinh y| \geqslant |y|$ 即知结论；(2) 由 $|\cos (x + \mathrm{i}y)| = \left|\sin \left(x + \frac{\pi}{2} +\mathrm{i}y\right)\right|$ 利用(1)即可.

14. 用定义及三角公式，(1) 实部 = cosh2sin1，虚部 = sinh2cos1；(2) 实部 = cosh1cos5，虚部 = sinh1sin5；(3) 实部 = $\frac{\sinh 4}{\cosh 4 - \cos 2}$ ，虚部 = $\frac{-\sin 2}{\cosh 4 - \cos 2}$ ；(4) 实部 = $\frac{40}{21}$ ，虚部 = $\frac{9}{41}$ .

15. 参考例 2.17.(1) $e^{-\left(\frac{\pi}{2}+2k\pi\right)}$ ; (2) $\cos(2k\pi\alpha)_{-}+\sin(2k\pi\alpha)$ ; (3) $\frac{1-i}{\sqrt{2}}e^{\left(2k+\frac{1}{4}\right)\pi}$ ; (4) $\ln 5+\mathrm{i}\left[(2k+1)\pi-\arctan\frac{4}{3}\right]$ ; (5) $\frac{1}{2}\ln 13+\left(2k\pi-\arctan\frac{3}{2}\right)\mathrm{i}$ .

16. 利用幂的定义, 只有当 $c$ 为整数时, 才有 $(a^b)^c = a^{bc}$ .

17. 参考 2.18(3). 满足 $|\tan z| = 1$ 的一切 $z$ 为 $\operatorname{Re}(z) = \frac{\pi}{4} + \frac{k\pi}{2}, k = 0, \pm 1, \pm 2, \dots$ . 也可直接用等式 $|\tanh(iz)| = |\tan z|$ .

18. 参考例 2.14. (1) 当 $\varphi > 0$ 时辐角主值为 $\varphi - \pi$ , 当 $\varphi \leqslant 0$ 时为 $\varphi + \pi$ ; (2) 当 $|\varphi| < \pi$ 时为 $-\varphi$ , 当 $|\varphi| = \pi$ 时为 $\pi$ .

19. 参考例 2.18. (1) $z = \frac{\pi}{4} + 2k\pi - \mathrm{i}\ln (\sqrt{2} \pm 1)$ ;

(2) $z = \frac{3\pi}{4} + 2k\pi - \mathrm{i}\ln \frac{3 \pm \sqrt{7}}{\sqrt{2}};$ 

(3) $z = \frac{1}{2}\left[\arctan \frac{1}{2} + (2k + 1)\pi\right] + \frac{\mathrm{i}}{4}\ln 5;$ 

(4) $z = \ln 2 + \left(\frac{\pi}{3} + 2k\pi\right)\mathrm{i}$ ; 

(5) $z = -\ln 2 + (2k\pi + 1)\pi \mathrm{i}$ ; 

(6) $z = \frac{(4k + 1)\pi}{2(1 + 2\mathrm{i})}$ 与 $z = \frac{(4k - 1)\pi}{2(1 - 2\mathrm{i})}, k$ 处处为整数.

20. (1) 直接验证, ; (2) 令 $z = r e^{i \theta}$ , 则 $\theta \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ , $\operatorname{Re}(z^{\lambda}) = r^{\lambda} \cos \lambda \theta, \{\operatorname{Re}(z)\}^{\lambda} = r^{\lambda} \cos^{\lambda} \theta$ . 记 $g(\theta) = \cos \lambda \theta - \cos^{\lambda} \theta$ , 可知 $g(\theta) = g(-\theta)$ 且当 $\theta \in \left(0, \frac{\pi}{2}\right)$ , $\lambda \in (0, 1)$ 时 $g'(\theta) > 0$ . 故当 $\theta \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ 时 $g(\theta) \geqslant g(0) = 0$ . 结论成立.

## 习题三

1. 利用积分基本定理与复积分计算公式.

2.(1) 参考例 3.3; (2) 分别就 $0 < R < 1, 1 < R < 2$ 及 $2 < R < +\infty$ 与例 3.3 类似进行讨论; (3) 参考例 3.4.

3. 例参考3.5. 事实上在例3.5中令 $g(x) = 1$ , $f(z) = F'(z)$ 即得结论．也可由 $F(B) - F(A) = \int_{A}^{B} F'(z)$ 区类似例3.5去

证明.

4. 利用柯西积分公式.

5. 由柯西积分公式易知，当 $z$ 在 $C$ 内时， $f(z) = 2\pi \mathrm{i}(3z^2 + 7z + 1)$ ， $f'(z) = 2\pi \mathrm{i}(6z + 7)$ ，而 $1 + \mathrm{i}$ 在 $C$ 内，故 $f'(1 + \mathrm{i}) = 2\pi (-6 + 13\mathrm{i})$ 。

6. 注意 $\frac{(R^2 - aa^*)f(z)}{R^2 - a^*z}$ 在 $|z| \leqslant R$ 上解析，用柯西积分公式即知结论。

7. 参考例 3.6，并注意到 $f(\mathrm{e}^{\mathrm{i}\theta}) = \frac{1}{a - \mathrm{e}^{\mathrm{i}\theta}}$ ，可知 $f(z) = \frac{1}{a - z}$ .

8. 将被积函数的分母分解成部分分式后, 再用柯西积分公式证明.

9. 利用例 3.11 的结论.

10. 参考例 3.11. 事实上, 由例 3.11 题解答中式(1) 减去式 (2) 即知结论.

11. 参考例 3.14.

12. 参考例 3.17, $u = 3x^{2}y - y^{3} + c$ , $v = 3y^{2}x - x^{3} + c$ .

13. 参考例 3.18. (1) $u = c_{1}xy + c_{2}$ ; (2) $u = c_{1}\ln(x^{2} + y^{2}) + c_{2}$ ; (3) $u = \frac{c_{1}x}{x^{2} + y^{2}} + c_{2}$ ; (4) $u = c_{1}\sqrt{x + \sqrt{x^{2} + y^{2}}} + c_{2}$ .

14. 先类似 13 题求形如 $u = u(x^2 - y^2)$ 的调和函数，再确定 $f(z) = c_1z + c_2$ ，此处同上 $c_1$ 与 $c_2$ 为任意常数。

15. $f(u) = au + b.$ 

16. 用调和函数的定义及函数解析的充要条件验证.

## 习题四

1. (1) 由 $\mathrm{i}^n = \cos \frac{n\pi}{2} + \mathrm{i}\sin \frac{n\pi}{2}, \sum_{n=2}^{\infty} \frac{\cos \frac{n\pi}{2}}{\ln n}$ 与 $\sum_{n=2}^{\infty} \frac{\sin \frac{n\pi}{2}}{\ln n}$ 为收敛的交错实级数，所以 $\sum_{n=2}^{\infty} \frac{\mathrm{i}^n}{\ln n}$ 收敛。但 $\left|\frac{\mathrm{i}^n}{\ln n}\right| = \frac{1}{\ln n} \geqslant \frac{1}{n} (n \geqslant 2)$ ，级数 $\sum_{n=2}^{\infty} \left|\frac{\mathrm{i}^n}{\ln n}\right|$ 发散，原级数条件收敛；（2）绝对收敛；（2）发散 $\left(-\text{一般项} \frac{\sin(in)}{2^n} = i \frac{\sinh n}{2^n}\right)$ 。

2. 否(利用 Abel'定理).

3.(1) 参考例 4.5, R = 3; (2) 利用 $(n + 1)^{\frac{-1}{n+1}} \leqslant \left|\frac{a_{n+1}}{a_n}\right| \leqslant n^{\frac{1}{n}}(n + 1)^{\frac{-1}{n+1}}$ 知 $\lim_{n \to \infty} \left|\frac{a_{n+1}}{a_n}\right| = 1, R = 1$ ; (3) 参考例 4.6, R = 1;
(4) 注意 $\cos(in)=\cosh n,\sqrt[n]{|\cos(in)|}=e\left(\frac{1+e^{-2n}}{2}\right)^{\frac{1}{n}}\rightarrow e,$ $R=\frac{1}{e}.$ 

4. 参考例 4.7. 收敛域为 $1 < |z - 2| < 2$ .

5.(1) 由 $3\cos^2 z - \sin^2 z = 1 + 2\cos 2z$ 利用 $\cos z$ 的展开式即可；(2) 用幂级数的乘法运算 $\frac{\mathrm{e}^z}{1 - z} = \mathrm{e}^z\frac{1}{1 - z} = \sum_{n=0}^{\infty}\left(\sum_{k=0}^{n}\frac{1}{k!}\right)z^n (|z| < 1)$ ; (3) 由 $\frac{1}{1 - z}$ 的展开式逐项求导二次即知；(4) 参考例 4.9(3)，也可用幂级数的乘法运算， $\mathrm{e}^{x^2}\cos z^2 = 1 + \left(\sqrt{2}\cos \frac{\pi}{4}\right)z^2 + \sum_{n=2}^{\infty}\frac{(\sqrt{2})^n\cos\frac{n\pi}{4}}{n!}z^{2n}(|z| < +\infty)$ .

6. 参考例 4.3.

7. 参考例 4.8 或例 4.11, $\tan z = 1 + 2\left(z - \frac{\pi}{4}\right) + 2\left(z - \frac{\pi}{4}\right)^2 + \frac{8}{3}\left(z - \frac{\pi}{4}\right)^3 + \frac{10}{3}\left(z - \frac{\pi}{4}\right)^4 + \frac{64}{15}\left(z - \frac{\pi}{4}\right)^5 + \cdots\left(|z - \frac{\pi}{4}| < \frac{\pi}{4}\right)$ .

8. 参考例 4.11. $\tan z = z + \frac{1}{3} z^3 + \frac{2}{15} z^5 + \frac{17}{312} z^7 + \cdots\left(|z| < \frac{\pi}{2}\right)$ .

9. 和函数为 $4 \sin \frac{z}{4}$ , 再利用 $4 \left[ \sin \frac{1}{4} \cos \frac{z - 1}{4} + \cos \frac{1}{4} \sin \frac{z - 1}{4} \right]$ 及 $\sin z$ 与 $\cos z$ 的展开式即知, $4 \sin \frac{z}{4} = \sum_{n=0}^{\infty} \frac{(-1)^n \sin \frac{1}{4}}{4^{2n-1}(2n)!} (z - 1)^{2n} + \sum_{n=0}^{\infty} \frac{(-1)^n \cos \frac{1}{4}}{4^{2n}(2n+1)!} (z - 1)^{2n+1} (|z - 1| < +\infty)$ .

10. $f(z) + \mathrm{i}g(z) = \mathrm{e}^{\mathrm{i}z} = \mathrm{e}^{\cos z}[\cos (\sin z) + \mathrm{i}\sin (\sin z)]$ ，同理 $f(z) - \mathrm{i}g(z) = \mathrm{e}^{\cos z}[\cos (\sin z) - \mathrm{i}\sin (\sin z)]$ ，两式分别相加减便得 $f(z) = \mathrm{e}^{\cos z}\cos (\sin z),g(z) = \mathrm{e}^{\cos z}\sin (\sin z).$ 

11. (1) 把级数从 0 到 z 逐项积分得 $\int_{0}^{x} f(z) \mathrm{d}z = \frac{1}{2} x \sin z$ ，和函数 $f(z) = \frac{1}{2} (z \cos z + \sin z)$ ; (2) 逐项求导四次可知 $f^{(4)}(z) - f(z) = 0$ , $f(0) = 1$ , $f'(0) = f''(0) = f'''(0) = f^{(4)}(0) = 0$ , 解方程可得和函数 $f(z) = \frac{1}{4} (\mathrm{e}^z + \mathrm{e}^{-z} + 2 \cos z)$ ; (3) 级数可写为 $f(z) = \sum_{n=1}^{\infty} \frac{n}{(n-1)!} \left(\frac{z}{2}\right)^n + \sum_{n=0}^{\infty} \frac{1}{n!} \left(\frac{z}{2}\right)^n = 2 \left[\frac{z}{2} \sum_{n=1}^{\infty} \frac{1}{(n-1)!} \left(\frac{z}{2}\right)^{n-1}\right]' + \mathrm{e}^{\frac{z}{2}} = \left(\frac{z^2}{4} + \frac{z}{2} + 1\right) \mathrm{e}^{\frac{z}{2}}$ .

12. 参考例 4.14.

13. 利用例 4.16 的结论, $|a_{k}| \leqslant M r^{n - k} (r > R)$ , 令 $r \to +\infty$ 可知当 $k > n$ 时 $a_{k} = 0$ , 从而 $f(z) = \sum_{k=0}^{n} a_{k} z^{k}$ 的结论成立.

14. 类似于例 4.19, 利用例 4.18 的结论. 也可对函数 $F(z) = -\mathrm{i}f(z)$ 直接利用例 4.19 的结论 (因 $\operatorname{Re}(F(z)) = \operatorname{Im}(f(z))$ 

>0). 

15. 利用例 4.18 的结论， $\frac{1}{2\pi}\int_{0}^{2\pi}u(r,\theta)\frac{r+\xi e^{-i\theta}}{r-\xi e^{-i\theta}}d\theta=\frac{1}{2\pi}\int_{0}^{2\pi}\left[u(r,\theta)+2\sum_{n=1}^{\infty}\frac{e^{-in\theta}}{r^{n}}u(r,\theta)\xi^{n}\right]d\theta=\frac{1}{2\pi}\int_{0}^{2\pi}u(r,\theta)d\theta+\sum_{n=1}^{\infty}a_{n}\xi^{n}$ . 又 $a_{0}=f(0)=\frac{1}{2\pi}\int_{0}^{2\pi}f(re^{i\theta})d\theta$ 为实数， $a_{0}=\frac{1}{2\pi}\int_{0}^{2\pi}u(r,\theta)d\theta$ ，所以结论成立.

16. 注意到 $\operatorname{Re}\{M - f(re^{\mathrm{i}\theta})\} \geqslant 0 (r < R)$ ，对函数 $g(z) = M - f(z)$ 在 $|z| < R$ 内应用例4.18的结论可得到 $|\alpha_n|$ 的估计式（参考例4.19）.

17. 设 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ ，利用例4.18的结论可知，当 $r > r_0$ 时 $|a_n| = \left|\frac{1}{\pi r^n} \int_{0}^{2\pi} \mathrm{Re}\{f(re^{i\theta})\} e^{-i n\theta} \mathrm{d}\theta\right| \leqslant \frac{1}{\pi r^n} \int_{0}^{2\pi} |\mathrm{Re}\{f(re^{i\theta})\}| \mathrm{d}\theta \leqslant \frac{2\pi r^\mu}{\pi r^n}$ $= 2 \frac{r^\mu}{r^n} \to 0$ （当 $r \to +\infty, n > [\mu]$ 时），所以当 $n > [\mu]$ 时 $a_n = 0$ ， $f(z)$ 为不高于 $[\mu]$ 次的多项式。

18. 由 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在 $|z| \leqslant r$ 上解析可知 $\sum_{n=0}^{\infty} a_n r^n$ 收敛（见例5.6后面的注），从而一般项 $a_n r^n \to 0 (n \to \infty)$ ，由此可知数列 $a_n r^n$ 有界，即 $|a_n r^n| \leqslant M (n = 0, 1, 2, \cdots)$ . 于是 $\left|\frac{a_n}{n!} z^n\right| \leqslant \frac{M}{n!} \left|\frac{z}{r}\right|^n (n = 0, 1, 2, \cdots)$ . 显然对所有的 $z(|z| < +\infty) \sum_{n=0}^{\infty} \frac{M}{n!} \left|\frac{z}{r}\right|^n$ 收敛于 $Me^{\frac{|z|}}$ ，所以由比较审敛法可知级数 $\sum_{n=0}^{\infty} \frac{a_n}{n!} z^n$ 在 $|z| < +\infty$ 内绝对收敛且 $|\varphi(z)| \leqslant \sum_{n=0}^{\infty} \left|\frac{a_n}{n!} z^n\right| \leqslant \sum_{n=0}^{\infty} \frac{M}{n!} \left|\frac{z}{r}\right|^n = Me^{\frac{z!}{r}}$ 。对于 $|\varphi^{(k)}(z)|$ 的估计也类似。

19. 当 $k < |z| < +\infty$ 时, $\frac{1}{z - k} = \sum_{n=0}^{\infty} \frac{k^n}{z^{n+1}}$ . 取 $z = e^{i\theta}$ 并比较展式两端的实虚部即得要证明的等式.

20. (1) $2\sum_{n=1}^{\infty}(-1)^{n}\frac{1}{z^{2n}} - \sum_{n=0}^{\infty}\frac{z^{n}}{2^{n+1}}$ ; (2) $\frac{1}{z} + 1 - \frac{z}{2} - \frac{5}{6}z^{2} + \cdots$ ; (3) $1 - \frac{1}{z} - \frac{1}{2z^{2}} - \frac{1}{6z^{3}} + \frac{1}{24z^{4}} - \frac{19}{120z^{5}} + \cdots$ ; (4) 参考例 4.20, $\sin 1 + \frac{\cos 1}{z-1} - \frac{\sin 1}{2!(z-1)^{2}} - \frac{\cos 1}{3!(z-1)^{3}} + \cdots + \frac{(-1)^{n}\sin 1}{(2n)!(z-1)^{2n}} + \frac{(-1)^{n}\cos 1}{(2n+1)!(z-1)^{2n+1}} + \cdots$ ; (5) 由 $\cos \frac{z^{2}-4z}{(z-2)^{2}} = \cos 1\cos \frac{4}{(z-1)^{2}} + \sin 1\sin \frac{4}{(z-1)^{2}}$ 利用 $\sin z$ 与 $\cos z$ 的展开式.

21. 此题等价于函数 $\varphi(z) = f\left(\frac{1}{z}\right) = \ln \frac{z}{1 - z}$ 在 $z = 0$ 的去心邻域内不能展开成罗朗级数，(由罗朗定理)也等价于 $\varphi(z)$ 在原点的去心邻域内不解析。因 $\varphi(z) = \ln \left|\frac{z}{1 - z}\right| + i[\arg z - \arg (1 - z)]$ ， $\arg z$ 在负实轴上不连续（见例1.15）， $\arg (1 - z)$ 在负实轴连续 $(\arg (1 - z)$ 在实轴上区间 $[1, +\infty)$ 内不连续），所以 $\varphi(z)$ 的虚部 $\arg z - \arg (1 - z)$ 在负实轴上不连续， $\varphi(z)$ 在 $z = 0$ 的任何去心邻域内不解析。

22. 参考例 4.23.

23. 参考例 4.25, (i) 记 $t = \cos \theta$ , $\frac{4 - z^2}{4 - 4tz + z^2} = -1 + \frac{1}{1 - \frac{z}{2} e^{-i\theta}} + \frac{1}{1 - \frac{z}{2} e^{i\theta}} = 1 + \sum_{n=1}^{\infty} \frac{\cos n\theta}{2^{n-1}} z^n$ , 即知结论·(ii) 利用泰勒系数的积分公式验证, 也可用例 4.12 的方法验证以 $4T_{n+1}(t) - 4tT_n(t) + T_{n-1}(t)$ 为系数的幂级数的和函数恒等于 0.

24. (i) 参考例 4.22, 由 $\frac{z}{\mathrm{e}^z - 1} = \frac{1}{1 + \frac{1}{2!} z + \cdots + \frac{1}{n!} z^{n-1} + \cdots}$ $\stackrel{\text{def}}{=} a_0 + a_1 z + a_2 z^2 + \cdots (|z| < 2\pi)$ 得 $\sum_{n=0}^{\infty} a_n z^n \sum_{n=0}^{\infty} \frac{1}{(n+1)!} z^n = 1$ . 令 $a_n = \frac{B_n}{n!}$ 用级数的乘法即知结论: (ii) 利用等式 $\frac{z}{\mathrm{e}^z - 1} - \frac{-z}{\mathrm{e}^{-z} - 1} = -z$ 比较两边展式的系数即可.

25. (i) 由等式 $z \frac{\mathrm{e}^{(t+1) z}}{\mathrm{e}^z - 1} - z \frac{\mathrm{e}^{tz} - 1}{\mathrm{e}^z - 1} = z \mathrm{e}^{tz}$ 即知. (ii) 在结论 (i) 中令 $t = k - 1 (k = 1, 2, \cdots)$ , 然后两边对 $k$ 从 1 到 $m$ 求和即可. (ii) 参考 24 题, 由 $z \frac{\mathrm{e}^{tx} - 1}{\mathrm{e}^z - 1} = \frac{z}{\mathrm{e}^z - 1} (\mathrm{e}^{tz} - 1) = \sum_{n=0}^{\infty} \frac{B_n}{n!} x^n \sum_{n=1}^{\infty} \frac{t^n}{n!} z^n$ 用级数的乘法, 再比较系数便得结论.

## 习题五

1. (反证法) 对函数 $f(z) = f_{1}(z) - f_{2}(z)$ 应用例5.1的结论

2. (1) 奇点: 0(一级极点), $\pm 2\mathrm{i}$ (二级极点), $\infty$ (可去奇点); (2) 函数可写为 $\frac{z + 1 - \mathrm{e}^z}{z(\mathrm{e}^z - 1)}$ , 奇点: 0(可去奇点), $2k\pi \mathrm{i}(k = \pm 1, \pm 2, \dots)$ (一级极点), $\infty$ (非孤立奇点); (3) 分母的零点是函数的奇点——极点. 因 $\sin z - \sin a = 2\sin \frac{z - a}{2}\cos \frac{z + a}{2}$ , 分三种情况讨论: (i) 当 $a \neq m\pi + \frac{\pi}{2} (m = 0, \pm 1, \pm 2, \dots)$ 时, $\sin \frac{z - a}{2}$ 以 $z = 2k\pi + a$ 为一级零点, $\cos \frac{z + a}{2}$ 以 $z = (2k + 1)\pi - a$ 为一级零点, 此处 $k = 0, \pm 1, \pm 2, \dots$ 在这两类点处 $\sin \frac{z - a}{2}$ 与 $\cos \frac{z + a}{2}$ 不同时为零, 因此这两类点都是 $\frac{1}{\sin z - \sin a}$ 的一级极点(ii) 当 $a = 2m\pi + \frac{\pi}{2}$ 时, $z = 2k\pi + \frac{\pi}{2}$ 同时是 $\sin \frac{z - a}{2}$ 与 $\cos \frac{z + a}{2}$ 的一级零点, 因此这些点是 $\frac{1}{\sin z - \sin a}$ 的二级极点. (iii) 当 $a = (2m + 1)\pi + \frac{\pi}{2}$ 时, $z = (2k + 1)\pi + \frac{\pi}{2}$ 也同时是 $\sin \frac{z - a}{2}$ 与 $\cos \frac{z + a}{2}$ 的一级零点, 因此这些点也是函数的二级极点. $\infty$ 为非孤立奇点.

3. 当 $0 < |z| < +\infty$ 时 $g(z) = \frac{f(z) - f(0)}{z}$ 解析，又 $\lim_{z \to 0} g(z) = f'(0)$ ， $z = 0$ 为可去奇点，而 $g(0) = f'(0)$ ，所以 $g(z)$ 在复平面内处处解析。

4. 参考例 5.7. 令 $\varphi(z) = \frac{f(z)}{z^m}$ 可知 $z = 0$ 为 $\varphi(z)$ 的可去奇点。对 $\varphi(z)$ 应用例 3.7 的结论得，当 $|z_0| < r < 1$ 时， $|\varphi(z_0)| \leqslant \max_{|z| = r} |\varphi(z)| \leqslant \frac{1}{r^m}$ ，让 $r \to 1$ 即得结论。还可进一步证明等号成立的充要条件是 $f(z) = \mathrm{e}^{\mathrm{i}\theta} z^m (\theta$ 为实数）。

5. 由表达式 $f(z) = (z - z_0)^m \varphi(z) = \frac{f^{(m)}(z_0)}{m!} (z - z_0)^m + \cdots$ （泰勒级数），求导数可得 $\{f(z), z\} = \frac{1}{2} (1 - m^2)(z - z_0)^{-2} + \cdots$ 。对于极点，由相应的罗朗展式同样可得 $c_{-2} = \frac{1}{2} (1 - m^2)$ .

6. 参考例 5.6. 不妨设 $z_0$ 为 $f(z)$ 的 $m$ 级极点, 则在 $z_0$ 的去心邻域内 $f(z) = \frac{c_{-m}}{(z - z_0)^m} + \cdots + \frac{c_{-1}}{z - z_0} + c_0 + c_1 (z - z_0) + \cdots (c_{-m} \neq 0)$ . 类似例 5.6, 考虑函数 $g(z) = f(z) - \left[\frac{c_{-m}}{(z - z_0)^m} + \cdots + \frac{c_{-1}}{z - z_0}\right]$ 可得结论.

7. 参考例5.6. 令 $g(z) = f(z) - \frac{A_1}{z - z_1} - \frac{A_2}{z - z_2}$ , 其中 $A_1$ $= \operatorname{Res}[f(z), z_1], A_2 = \operatorname{Res}[f(z), z_2]$ ，则 $g(z)$ 在 $|z| \leqslant 1$ 上解析，并且 $a_n = -\frac{A_1}{z_1^{n+1}} - \frac{A_2}{z_2^{n+1}} + \frac{g^{(n)}(0)}{n!}$ . 由 $\sum_{n=0}^{\infty} \frac{g^{(n)}(0)}{n!}$ 收敛可知 $\left|\frac{g^{(n)}(0)}{n!}\right|$ 有界，从而可得结论。

8. (1) 参考例 5.9(2). $\operatorname{Res}\left[\mathrm{e}^{x^2 + \frac{1}{x^2}}, 0\right] = \operatorname{Res}\left[\mathrm{e}^{x^2 + \frac{1}{x^2}}, \infty\right] = 0$ ; (2) $\operatorname{Res}\left[\mathrm{e}^{\frac{1}{1 - x}}, 1\right] = -1$ , $\operatorname{Res}\left[\mathrm{e}^{\frac{1}{1 - x}}, \infty\right] = 1$ ;

(3) $\operatorname{Res}\left[z^3\cos \frac{1}{z - 2}, 2\right] = -\operatorname{Res}\left[z^3\cos \frac{1}{z - 2}, \infty\right] = -\frac{143}{24}$ (由展开式，只须注意到 $z^3 = [(z - 2) - 2]^3$ ); (4) $\operatorname{Res}\left[\sin \frac{z}{z + 1}, -1\right] = -\operatorname{Res}\left[\sin \frac{z}{z + 1}, \infty\right] = -\cos 1.$ 

9. 用 $\varphi(z)$ 在 $a$ 点处的泰勒级数乘以 $f(z)$ 的罗朗级数，只须找出 $\frac{1}{z - a}$ 项前的系数。 $\operatorname{Res}[\varphi(z)f(z), a] = c_{-1}\varphi(a) + \frac{c_{-2}\varphi'(a)}{1!} + \cdots + \frac{c_{-k}\varphi^{(k-1)}(a)}{(k - 1)!}$ 。

10. 由题意，在 $a$ 的去心邻域内 $f(z) = \frac{c_{-1}}{z - a} + c_0 + c_1 (z - a) + \cdots = \frac{\varphi(z)}{z - a}$ , 其中 $\varphi(z)$ 在 $a$ 点解析, $\varphi(a) = c_{-1} \neq 0$ (注意 $c_{-1} = \operatorname{Res}[f(z), a]$ ). 于是 $\lim_{z \to a} \frac{|f'(z)|}{1 + |f(z)|^2} = \lim_{z \to a} \frac{|\varphi'(z)(z - a) - \varphi(z)|}{|z - a|^2 + |\varphi(z)|^2} = \frac{1}{|\varphi(a)|} = \frac{1}{|c_{-1}|}$ .

11. 由 $\frac{z^n\mathrm{e}^{\frac{1}{z}}}{1 + z} = z^n\frac{1}{z + 1}\mathrm{e}^{\frac{1}{z}}$ ，用 $\frac{1}{1 + z}$ 的泰勒展式及 $\mathbf{e}^{\frac{1}{z}}$ 在 $z = 0$ 的去心邻域内的罗朗展式相乘，寻找 $\frac{1}{z^{n + 1}}$ 项前系数得 $A = \frac{1}{(n + 1)!} -\frac{1}{(n + 2)!} +\frac{1}{(n + 3)!} -\dots$ ，再利用 $\frac{1}{\mathrm{e}} = \mathrm{e}^{-1} = \sum_{k = 0}^{\infty}$ -224-

$\frac{(-1)^k}{k!}$ 即得 $A$ 的值. 又因 $\operatorname{Res}\left[\frac{z^n e^{\frac{1}{z}}}{1 + z}, -1\right] = (-1)^n \frac{1}{e}$ 以及函数在所有奇点处留数之和等于零即得要证明的结论.

12. 由公式 $\operatorname{Res}\left[\frac{f(z)}{(z - a)(z - b)}, \infty\right] = -\operatorname{Res}\left[\frac{f\left(\frac{1}{z}\right)}{(1 - az)(1 - bz)}, 0\right]$ ，而函数 $g(z) = \frac{f\left(\frac{1}{z}\right)}{(1 - az)(1 - bz)}$ 在 $z = 0$ 的去心邻域内有界，所以 $z = 0$ 为 $g(z)$ 的可去奇点（参考例5.5的证明过程）， $\operatorname{Res}[g(z), 0] = 0$ ，即得(i). 又 $\operatorname{Res}\left[\frac{f(z)}{(z - a)(z - b)}, a\right] = \frac{f(a)}{a - b}, \operatorname{Res}\left[\frac{f(z)}{(z - a)(z - b)}, b\right] = \frac{f(b)}{b - a}$ ，所以由函数在所有奇点处留数之和为零即得(ii).

13.(1) $\frac{\pi\mathrm{i}}{4}$ ; (2) 由留数定理, 积分值 $= 2\pi \mathrm{i}\sum_{k=0}^{n-1}\operatorname{Res}\left[\frac{1}{z^n - 1}, \mathrm{e}^{\frac{2k\pi i}{n}}\right] = \frac{2\pi\mathrm{i}}{n}\sum_{k=0}^{n-1}\mathrm{e}^{\frac{2k\pi i}{n}} = \begin{cases} 2\pi i, & n = 1 \\ 0, & n > 1 \end{cases}$ ; (3) $-\frac{\pi\mathrm{i}}{121}$ ; (4) 参考例5.12(2), $\frac{-\pi\mathrm{i}}{(3 + \mathrm{i})^{10}}$ .

14. 被积函数以方程 $e^{2\pi i z^3} = 1$ 或 $z^3 = k (k = 0, \pm 1, \pm 2, \dots)$ 的根为简单极点。在 $c$ 内有 $6n + 1$ 个简单极点， $\operatorname{Res}\left[\frac{z^2}{e^{2\pi i z^3} - 1}, 0\right] = \frac{1}{2\pi i}$ ，在其它点处的留数都等于 $\frac{1}{6\pi i}$ ，所以由留数定理，积分值 $= 2n - 1$ 。

15. $\frac{f(0)}{g(0)} + \sum_{k=1}^{n} \frac{f(a_k)}{a_k g^j (a_k)}$ . 

16. 参考例 3.8 与例 5.16.

17.(1) 参考例 5.16, $\frac{\pi(a^6 + 1)}{1 - a^2}$ ; (2) 参考例 5.17, $-\pi i$ ; (3) $\frac{\pi}{2} e^{-ab}$ ; (4) 参考例 5.20, $\frac{\pi}{4a}(1 + e^{-2a})$ .

18. 由例5.25的结论， $N = \frac{1}{2\pi\mathrm{i}} \int_{|z|=r} \frac{f'(z)}{f(z)} \mathrm{d}z = \frac{1}{2\pi} \int_{0}^{2\pi} \frac{f'(re^{\mathrm{i}\theta})}{f(re^{\mathrm{i}\theta})} r e^{\mathrm{i}\theta} \mathrm{d}\theta$ ，令 $z = r e^{\mathrm{i}\theta}$ 并两边取实部得 $N = \frac{1}{2\pi} \int_{0}^{2\pi} \operatorname{Re}\left\{ z \frac{f'(z)}{f(z)} \right\} \mathrm{d}\theta \leqslant \max_{|z|=r} \operatorname{Re}\left\{ \frac{zf'(z)}{f(z)} \right\}$ .

19. 参考例 5.25. 事实上在例 5.25 中取 $\varphi(z) = z$ 即知结论.

20. 由 $N(f, c) - P(f, c) = \frac{1}{2\pi\mathrm{i}} \int_{c} \frac{f'(z)}{f(z)} \mathrm{d}z$ 及复积分计算公式讨论可得结论(参考例5.25).

21. 利用上题的结论证明。

22. 利用上题的结论验证.

## 习题六

1. 参考例 6.1. $w = \frac{1}{z}$ 在 $z_0$ 的伸缩率 $= \frac{1}{2}$ ，旋转角 $= \frac{\pi}{2}$ ，将 $|z| < 1$ 放大， $|z| > 1$ 缩小； $w = e^z$ 在 $z_0$ 的伸缩率 $= e$ ，旋转角 $= 1$ ，将 $\operatorname{Re}(z) > 0$ 放大， $\operatorname{Re}(z) < 0$ 缩小。

2. 参考例 6.2. 由 $u = \cosh y\cos x, v = -\sinh y\sin x$ 即知.

3. 参考例6.3. 所求的角速度 $= \frac{\mathrm{d}}{\mathrm{d}t}\arg w = \frac{\mathrm{d}}{\mathrm{d}\theta}\operatorname{Im}(\ln f(z))\frac{\mathrm{d}\theta}{\mathrm{d}t}$ $= \operatorname{Im}\left\{\frac{\mathrm{d}}{\mathrm{d}\theta}\ln f(z)\right\} = \operatorname{Im}\left\{\frac{\mathrm{d}}{\mathrm{d}z}\ln f(z)\frac{\mathrm{d}z}{\mathrm{d}\theta}\right\} = \operatorname{Re}\left\{\frac{zf'(z)}{f(z)}\right\}.$ 

4. 由 $w_{1}(z) = w_{2}(z)$ 比较同次幂系数得 $a_{1}c_{2} = a_{2}c_{1}, b_{1}d_{2} = b_{2}d_{1}, a_{1}d_{2} + b_{1}c_{2} = a_{2}d_{1} + b_{2}c_{1}$ , 进而 $\frac{a_2}{a_1} = \frac{c_2}{c_1} \stackrel{\text{def}}{=} k_1, \frac{b_2}{b_1} = \frac{d_2}{d_1} \stackrel{\text{def}}{=} k_2$ , 代入后一式得 $k_{1} = k_{2}$ , 从而 $\frac{a_2}{a_1} = \frac{b_2}{b_1} = \frac{c_2}{c_1} = \frac{d_2}{d_1} \stackrel{\text{def}}{=} \lambda$ 即可, 反之显然.

5. (1) $w = \frac{(1 + \mathrm{i})(z - \mathrm{i})}{1 + z + 3\mathrm{i}(1 - z)}$ ; (2) $w = \frac{\mathrm{i}(z + 1)}{1 - z}$ ; 

(3) $w = -\frac{1}{z}$ ; (4) $w = \frac{1}{1 - z}$ . 

6. 由保圆性可知，圆周上必定有一点映射为无穷远点，即必定有 $\left| -\frac{d}{c} \right| = 1$ 或 $|c| = |d|$ . 反之若 $|c| = |d|$ ，则圆周 $|z| = 1$ 上必定有一点 $z_0$ 使 $cz_0 + d = 0$ ，此点 $z_0$ 被映射为无穷远点，圆周 $|z| = 1$ 被映射为直线.

7. 由例1.9及对称点定义验证.

8. 参考例 6.9. $w = R\rho \mathrm{e}^{i\theta}\frac{z - a}{\rho^2 - a^*z} (\theta$ 为实数， $|a| < \rho).$ 

9. $w = R\mathrm{i}\frac{z - \mathrm{i}}{z + \mathrm{i}} + w_0.$ 

10. 半平面 $v > u$ 旋转 $-\frac{\pi}{4}$ 即为上半平面. $w = -4i\frac{z - 2i}{z - 2(1 + 2i)}$ .

11. 参考例 6.10. (1) $w = e^{n\frac{z+1}{z-1}}$ ; (2) $w = -\left(\frac{2z - 1 + i\sqrt{3}}{2z - 1 - i\sqrt{3}}\right)^{\frac{3}{2}}$ ; (3) $w = e^{\frac{2}{3}n\frac{z-4}{z-2}}$ ; (4) $w = -\left(\frac{z^{\frac{2}{3}} + 2^{\frac{2}{3}}}{z^{\frac{2}{3}} - 2^{\frac{2}{3}}}\right)^{2}$ .

12. 参考例 6.11. $w = \sqrt{\frac{z - 1 - i}{z + 1 + i}}$ .

$$
1 3. u > 0, v > 0, \left(u - \frac {1}{2}\right) ^ {2} + v ^ {2} > \frac {1}{4}.
$$

14. 变换 $z_{1} = -\frac{1}{2}\left(z + \frac{1}{z}\right)$ 将上半单位圆映射为上半平面 $\operatorname{Im}(z_1) > 0$ ，再由变换 $z_{2}$ 与 $w$ 的性质可得结论。

15. (i) 4个点的排列有 $4! = 24$ 个, 任意变更它们的次序可得 24 个交比. 若记 $\lambda = (z_{1}, z_{2}, z_{3}, z_{4})$ , 则由分式的特点可知, 每 4 个交比是相同的, 如将任意两点互换位置可得

$$
\begin{array}{r l} \lambda = & \frac {(z _ {1} - z _ {2}) (z _ {3} - z _ {4})}{(z _ {1} - z _ {3}) (z _ {2} - z _ {4})} = \frac {(z _ {2} - z _ {1}) (z _ {4} - z _ {3})}{(z _ {2} - z _ {4}) (z _ {1} - z _ {3})} = \\ & \frac {(z _ {3} - z _ {4}) (z _ {1} - z _ {2})}{(z _ {3} - z _ {1}) (z _ {4} - z _ {2})} = \frac {(z _ {4} - z _ {3}) (z _ {2} - z _ {1})}{(z _ {4} - z _ {2}) (z _ {3} - z _ {1})} \end{array}
$$

此即

$$
\begin{array}{r l} (z _ {1}, z _ {2}, z _ {3}, z _ {4}) & = (z _ {2}, z _ {1}, z _ {4}, z _ {3}) = \\ & (z _ {3}, z _ {4}, z _ {1}, z _ {2}) = \\ & (z _ {4}, z _ {3}, z _ {2}, z _ {1}) \end{array}
$$

又 $\frac{1}{\lambda} = \frac{(z_1 - z_3)(z_2 - z_4)}{(z_1 - z_2)(z_3 - z_4)} = (z_1, z_3, z_2, z_4)$ 可同上处理得到 4 个相等的交比．其余的 $1 - \lambda$ ， $\frac{1}{1 - \lambda}$ ， $\frac{\lambda - 1}{\lambda}$ 也可写成分式（交比），将每个分式表示成 4 个相等的交比后，即知结论．(ii) 由反演变换的特点，由 $\lambda \in A$ 可确定出 $\frac{1}{\lambda} \in B$ 以及 $1 - \lambda \in C$ ，而由 $1 - \lambda \in C$ 可同样确定出 $\frac{1}{1 - \lambda} \in D$ 以及 $\frac{\lambda}{\lambda - 1} = 1 - \frac{1}{1 - \lambda} \in E$ ，再由 $\frac{\lambda}{\lambda - 1} \in E$ 确定出 $\frac{\lambda - 1}{\lambda} = \frac{1}{\left(\frac{\lambda}{\lambda - 1}\right)} \in F$ 或由 $\frac{1}{\lambda} \in B$ 确定出 $\frac{\lambda - 1}{\lambda} = 1 - \frac{1}{\lambda} \in F$ ．(iii) 设四点 $z_1, z_2, z_3, z_4$ 在分式线性变换下的像分别为 $w_1, w_2, w_3, w_4$ ，即

$$
w _ {j} = \frac {a z _ {j} + b}{c z _ {j} + d} (a d - b c \neq 0, j = 1, 2, 3, 4)
$$

则

$$
\begin{array}{r l} w _ {k} - w _ {j} & = \frac {(a d - b c) (z _ {k} - z _ {j})}{(c z _ {k} + d) (c z _ {j} + d)} \\ \frac {(w _ {1} - w _ {2}) (w _ {3} - w _ {4})}{(w _ {1} - w _ {3}) (w _ {2} - w _ {4})} & = \frac {(z _ {1} - z _ {2}) (z _ {3} - z _ {4})}{(z _ {1} - z _ {3}) (z _ {2} - z _ {4})} \end{array}
$$

即有 $(w_{1}, w_{2}, w_{3}, w_{4}) = (z_{1}, z_{2}, z_{3}, z_{4})$ 交比不变．其它方式排列的交比也同样可验证不变．

16. 选与 $z_{1}$ 和 $z_{2}$ 不同的一点 $z_{3}$ ，设以 $z_{1}$ 与 $z_{2}$ 为不动点的分式线性变换将 $z_{3}$ 映射为 $\omega_{3}$ 。于是此变换将 $z_{1} \leftrightarrow z_{1}, z_{2} \leftrightarrow z_{2}, z_{3} \leftrightarrow \omega_{3}$ ，分式线性变换可以写成

$$
\frac {w - z _ {1}}{w - z _ {2}} \frac {w _ {3} - z _ {2}}{w _ {3} - z _ {1}} = \frac {z - z _ {1}}{z - z _ {2}} \frac {z _ {3} - z _ {2}}{z _ {3} - z _ {1}}
$$

令 $k = \frac{\frac{z_3 - z_2}{z_3 - z_1}}{\frac{w_3 - z_2}{w_3 - z_1}}$ ，可知 $\frac{w - z_1}{w - z_2} = k\frac{z - z_1}{z - z_2}$ .

17. 参考例 6.16. 也可直接对函数 $F(z) = \mathrm{i}\frac{f(z)}{f(0)}$ 应用例 6.16 的结论.

18. 对于 $|z| < 1$ 内一点 $z_0$ ，令 $g(z) = \frac{f(z) - f(z_0)}{1 - f^*(z_0)f(z)} \frac{1 - z_0^*z}{z - z_0}$ . 由 $\lim_{z \to z_0} g(z) = \frac{f'(z_0)(1 - |z_0|^2)}{1 - |f(z_0)|^2} \stackrel{\text{def}}{=} g(z_0)$ 知 $g(z)$ 在 $|z| < 1$ 内解析且由例6.13结论(i)得 $|g(z)| \leqslant 1$ . 注意到 $f(z_0) = z_0 g(0)$ ，由例6.14的结论， $|f'(z_0)| = \frac{1 - |f(z_0)|^2}{1 - |z_0|^2} |g(z_0)| \leqslant \frac{(1 - a|z_0|)(a + |z_0|)}{1 - |z_0|^2}$ ，其中 $a = |g(0)|$ . 右边作为 $a$ 的函数求其最大值可得结论.

## 习题七

$$
f (t) = \frac {2 a}{\pi} \int_ {0} ^ {+ \infty} \frac {\cos \omega t}{a ^ {2} + \omega^ {2}} \mathrm{d} \omega ;
$$

$$
f (t) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\cos \frac {\omega \pi}{2} \cos \omega t}{1 - \omega^ {2}} \mathrm{d} \omega ; \tag {2}
$$

$$
f (t) = \frac {1}{\pi} \int_ {0} ^ {+ \infty} \frac {(5 - \omega^ {2}) \cos \omega t + 2 \omega \sin \omega t}{2 5 - 6 \omega^ {2} + \omega^ {4}} \mathrm{d} \omega ; \tag {3}
$$

$$
f (t) = \frac {4}{\pi} \int_ {0} ^ {+ \infty} \frac {\omega \cos \omega - \sin \omega}{\omega^ {3}} \cos \omega t d \omega . \tag {4}
$$

2. 参考例 7.2 与例 7.3. (1) $F(\omega) = \frac{2\beta}{\beta^2 + \omega^2}$ ; (2) 由 $\mathcal{F}[e^{-t^2}] = \sqrt{\pi} e^{-\frac{\omega^2}{4}}$ (见钟形脉冲函数) 及微分性质可得 $F(\omega) =$ 

$\mathcal{F}[te^{-t^2}] = \frac{\sqrt{\pi}\omega}{2i} e^{-\frac{\omega^2}{4}}.$ 

3. (1) $\frac{\mathrm{d}}{\mathrm{d}\omega}\left[\frac{\mathrm{i}}{2} F\left(\frac{\omega}{2}\right)\right]$ ; (2) $\mathrm{i}F'(\omega) - 2F(\omega)$ ; 

(3) $\frac{\mathrm{d}}{\mathrm{d}\omega}\left[\frac{\mathrm{i}}{2} F\left(-\frac{\omega}{2}\right)\right] - F\left(-\frac{\omega}{2}\right)$ ; 

(4) $-F(\omega) - \omega F'(\omega)$ ; (5) $\mathrm{e}^{-\mathrm{i}\omega}F(-\omega)$ ; 

(6) $-\mathrm{i}\mathrm{e}^{-\mathrm{i}\omega}\frac{\mathrm{d}}{\mathrm{d}\omega} F(-\omega)$ ; (7) $\frac{1}{2}\mathrm{e}^{-\frac{5}{2}\mathrm{i}\omega}F\left(\frac{\omega}{2}\right)$ . 

4. 用定义比较实、虚部即知。

5. 用定义验证,也可用第4题结论证明.

6. 由 $\mathcal{F}[\mathrm{e}^{\mathrm{i}\varphi(t)}] = F(\omega)$ 及定义可知 $\mathcal{F}[\mathrm{e}^{-\mathrm{i}\varphi(t)}] = F(-\omega)$ ，再用欧拉公式即得结论。

7. (1) $\frac{\mathrm{i}}{\omega - \omega_0} [\mathrm{e}^{-\mathrm{i}\theta (\omega - \omega_0)} - \mathrm{e}^{-\mathrm{i}\theta (\omega - \omega_0)}]$ ; 

(2) $\frac{\pi}{2}\left\{(1 + \sqrt{3}i)\delta (\omega +2) + (1 - \sqrt{3}i)\delta (\omega -2)\right\}$ 

（用到公式 $\sin \left(2t + \frac{\pi}{6}\right) = \frac{\sqrt{3}}{2}\sin 2t + \frac{1}{2}\cos 2t$ ）；

(3) 用公式 $\cos^3 t = \frac{3}{4} \cos t + \frac{1}{4} \cos 3t$ 或直接利用例7.7(2)的结论与位移性质. $\frac{\pi}{4} \left\{\delta (\omega - 3) + 3 \delta (\omega - 1) + 3 \delta (\omega + 1) + \delta (\omega + 3)\right\}$ ; (4) 利用位移及微分性质. $\frac{-1}{(\omega - \omega_0)^2} + \pi \mathrm{i} \delta' (\omega - \omega_0)$ .

8.(1) 利用例 7.7(1) 的结论. $\mathcal{F}^{-1}\left[\frac{1}{\mathrm{i}\omega}\mathrm{e}^{-\mathrm{i}\omega} + \pi \delta (\omega)\right] = \frac{1}{2}[u(t - 1) - u(1 - t)] + \frac{1}{2} = u(t - 1)$ ; (2) 利用例 7.3 题的结论 $\mathcal{F}^{-1}\left[\frac{\sin\omega}{\omega}\right] = \begin{cases} \frac{1}{2}, & |t| < 1 \\ \frac{1}{4}, & |t| = 1 \\ 0, & |t| > 1 \end{cases}$ 

9. 用定义验证。

10.(1) 参考例 7.10. $g(\omega) = \frac{2(1 + \cos\omega - 2\cos2\omega)}{\pi\omega}$ ; (2)
参考例 7.9 及例 7.3, $g(\omega) = \begin{cases} 1, & 0 < \omega < 1 \\ \frac{1}{2}, & \omega = 1 \\ 0, & \omega > 1 \end{cases}$ ; (3) 参考例 7.11. $g(\tau) = \sqrt{2\pi}\left(1 - \frac{\tau^2}{2}\right)\mathrm{e}^{-\frac{1}{2}\tau^2}.$ 

11. 参考例 7.12.

12. 参考例 7.13. $u(x, t) = \frac{1}{2a\sqrt{\pi t}} \int_{-\infty}^{+\infty} f(\tau) e^{-\frac{(x - \tau)^2}{4a^2 t}} \mathrm{d}\tau$ ，这里第五步要用到卷积定理。

## 习题八

1. 参考例 8.1. (1) 用定义, $\frac{1 + e^{-ns}}{1 + s^2}$ ; (2) 用定义, $\frac{1 - e^{-2s}}{s^2}$ ; (3) 参考例 8.1 (2), $\frac{1}{s^2} \tanh \frac{bs}{2}$ ; (4) 用微分或位移性质, $\frac{2s}{(s^2 - 1)^2}$ ; (5) 用微分与延迟性质, $\frac{1}{s^2} e^{-s} - \frac{1}{s} e^{-2s} \left( \frac{1}{s} + 1 \right)$ ; (6) 用微分或位移性质, $\frac{n!}{(s - a)^{n+1}} + 5$ ; (7) 用延迟与位移或微分性质, $e^{a(b - t)} \left[ \frac{a}{s - b} + \frac{1}{(s - b)^2} \right]$ ; (8) 用微分与位移性质, $\frac{s^2 + a^2}{(s + a)^3}$ ; (9) 用积化和差公式可知. $\frac{s}{2} \left[ \frac{1}{s^2 + (a + \beta)^2} + \frac{1}{s^2 + (\alpha - \beta)^2} \right]$ ; (10) 用公式 $\sin^3 t = \frac{3}{4} \sin t - \frac{1}{4} \sin 3t$ 可知, $\frac{3}{4} \left( \frac{1}{s^2 + 1} - \frac{1}{s^2 + 9} \right)$ ; (11) 参考例 8.2 (i), $\frac{1}{2} \left( \operatorname{arccot} \frac{s + a - c}{b} + \operatorname{arccot} \frac{s + a + c}{b} \right)$ ; (12) 参考例 8.2(i), $\ln \frac{s - b}{s - a}$ ; (13) 用位移及积分性质, $\frac{4}{[(s + 3)^2 + 4]^2}$ ; (14) 参考例 8.2(i), 用位移性质. $\frac{1}{s + 5} \operatorname{arccot} \frac{s + 5}{2}$ .

2. 参考例 8.2(ii)·(1) $\frac{1}{4} \ln 5$ ; (2) 分部积分后 $= \int_{0}^{+\infty} \frac{\sin 2t}{t} \mathrm{d}t = \frac{\pi}{2}$ ; (3) $\ln 2$ ; (4) 由拉氏变换的定义, 积分值 $= \mathcal{L}[t^3 \sin t] |_{s=1} = 0$ .

3. 参考例 8.6(3). (1) $\mathrm{e}\cos2(t-5)u(t-5)$ ; (2) $(1-t+t^{2})u(t-1)$ ; (3) $(t-1)^{2}\mathrm{e}^{-(t-1)}u(t-1)-\frac{1}{2}(t-2)^{2}\mathrm{e}^{-(t-2)}u(t-2)$ ; (4) $(\mathrm{e}^{2(t-1)}-\mathrm{e}^{(t-1)})u(t-1)+(\mathrm{e}^{2(t-2)}-\mathrm{e}^{(t-2)})u(t-2)$ .

4. 参考例 8.6(2).

5. 参考例 8.6·(1) $\frac{1}{a^{2}-b^{2}}(asinat-bsinbt)$ ; (2) $\frac{1}{2}t^{2}e^{-2t}-\frac{1}{6}t^{3}e^{-2t}$ ; (3) $\delta(t)+e^{-t}+3e^{-2t}-3e^{-4t}$ ; (4) 参考例 8.6(4), $\frac{1}{t}(e^{-bt}-e^{-at})$ ; (5) 参考例 8.6(4), $\frac{1}{t}\left(t+e^{-t}-\frac{1}{2}\cos t\right)$ ; (6) 参考例 8.6(4), $\frac{\sin t}{t}$ .

6. 参考例 8.12. (1) $y(t) = (1 - t)e^{-t}$ ; (2) $y(t) = \sin t$ ; (3) $y(t) = \frac{ab}{\sqrt{b^2 - bc}}\sin \sqrt{b^2 - bc}t$ ; (4) $y(t) = \frac{1}{2} + \frac{1}{10}e^{2t} - \frac{3}{5}\cos t - \frac{1}{5}\sin t$ .

7. 参考例 8.9, $y(t) = y(0)(\cos t + t\sin t) + \frac{c}{2} (\sin t - t\cos t)$ .

8. 用拉氏变换解方程组并验证，

9. 参考例 8.10 的方法. (1) $y(t) = \frac{3}{8} + \frac{1}{2} t + \frac{1}{4} t^2 - \frac{3}{8} e^{2t}$ 

$$
+ \frac {1}{4} t e ^ {2 t}; (2) y (t) = (2 e ^ {- 2 t} - e ^ {- t}) + 2 (e ^ {- (t - 1)} - e ^ {- 2 (t - 1)}) u (t - 1)
$$

$$
- 2 \left(\mathrm{e} ^ {- (t - 2)} - \mathrm{e} ^ {- 3 (t - 2)}\right) u (t - 2); (3) x (t) = 3 + \frac {1}{4} \mathrm{e} ^ {- t} - \frac {1 3}{4} \mathrm{e} ^ {t} +
$$

$$
\frac {5}{2} t \mathrm{e} ^ {t}, y (t) = - \frac {1}{4} \mathrm{e} ^ {- t} - \frac {1 5}{2} t \mathrm{e} ^ {t} - \frac {1 3}{4} \mathrm{e} ^ {t}.
$$

$$
1 0. (1) y (t) = [ t \mathrm{e} ^ {- 2 (t - 2)} + (t - 4) \mathrm{e} ^ {- (t - 2)} ] u (t - 2) + \mathrm{e} ^ {- 2 t};
$$

$$
y (t) = \frac {2 a}{\omega^ {2}} \sin^ {2} \frac {\omega t}{2} - \frac {a}{\omega^ {2}} [ 1 - \cos \omega (t - b) ] u (t - b); \tag {2}
$$

(3) $y(t) = t^3\mathrm{e}^{-t}$ ; 

$$
y (t) = - \frac {t}{8} \cos t + t \sin t + \frac {9}{8} \sin t - \frac {t ^ {2}}{2 4} \cos t + \frac {t ^ {2}}{8} \sin t; \tag {4}
$$

$$
(5) x (t) = \frac {2}{3} \cosh (\sqrt {2} t) + \frac {1}{3} \cos t,
$$

$$
y (t) = z (t) = - \frac {1}{3} \cosh (\sqrt {2} t) + \frac {1}{3} \cos t;
$$

$$
x (t) = \frac {2}{3} \cos 2 t + \frac {1}{3} \sin 2 t + \frac {1}{3} e ^ {i}, \tag {6}
$$

$$
y (t) = - \frac {2}{3} \cos 2 t - \frac {1}{3} \sin 2 t + \frac {2}{3} e ^ {t}.
$$

11. 参考例 8.15,

$$
u (x, t) = \left\{ \begin{array}{l} \frac {2}{\omega^ {2}} \left[ \sin^ {2} \frac {\omega t}{2} - \sin^ {2} \frac {\omega}{2} \left(t - \frac {x}{a}\right) \right], t \geqslant \frac {x}{a} \\ \frac {2}{\omega^ {2}} \sin^ {2} \frac {\omega t}{2}, 0 <   t <   \frac {x}{a} \end{array} \right.
$$

12. 参考例 8.16,

$$
u (x, t) = u _ {0} \mathrm{e} ^ {- b t} \left\{1 - \frac {1}{2} \left[ \operatorname{erfc} \left(\frac {- x}{2 \sqrt {a t}}\right) + \operatorname{erfc} \left(\frac {x}{2 \sqrt {a t}}\right) \right] \right\}
$$

13. 参考例 8.15,

$$
u (x, t) = \mathrm{e} ^ {\frac {- b}{2 \sqrt {a}} x} \varphi (t - \sqrt {a} x) u (t - \sqrt {a} x)
$$

