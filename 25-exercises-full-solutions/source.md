今天所做的事，
勿候明天，
自己所做的事，
勿候别人。

——歌德

# 第一章 复数与复变函数

生命，那是自然付给人类去雕琢的宝石。

——诺贝尔

## 导学

复变函数就是自变量为复数的函数。本课程研究的主要对象是在某种意义之下可导的复变函数，通常称为解析函数。为建立这种解析函数的理论基础，在这一章中，首先引入复数的代数运算及其多种表示法；其次介绍复平面上的区域以及复变函数的极限与连续性等概念，这些概念及性质与一元或二元微积分中相应概念及性质在形式上几乎完全相同，但本质上却有很大差别，应当特别给以关注。

每学一个概念、定理，均要与高等数学中相应部分进行对照，尤其要记住差别。 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ 是联系高等数学与复变函数的重要桥梁，全书许多定理的表述或证明均须借助于 $u(x,y),v(x,y)$ 。

## 习题全解

1. 求下列复数 z 的实部与虚部，共轭复数，模与辐角主值
(1) $\frac{1}{3+2i}$ ; (2) $\frac{1}{i}-\frac{3i}{1-i}$ ;
(3) $\frac{(3+4i)(2-5i)}{2i}$；(4) $i^{8}-4i^{21}+i$ 解 (1) $\frac{1}{3+2i}=\frac{3-2i}{(3+2i)(3-2i)}=\frac{3}{13}+\left(\frac{-2}{13}\right)i$ $\mathrm{Re}(z)=\frac{3}{13};\mathrm{Im}(z)=\frac{-2}{13};\overline{z}=\frac{3}{13}+\frac{2}{13}\mathrm{i};$ 

$$
| z | = \frac {1}{\sqrt {1 3}}; \arg z = - \operatorname{arctg} \left(\frac {2}{3}\right)
$$

$$
\frac {1}{i} - \frac {3 i}{1 - i} = - i - \frac {3 i - 3}{2} = \frac {3}{2} + \left(\frac {- 5}{2}\right) i
$$

$$
\operatorname{Re} (z) = \frac {3}{2}; \operatorname{Im} (z) = - \frac {5}{2}; \overline {{z}} = \frac {3}{2} + \frac {5}{2} \mathrm{i};
$$

$$
| z | = \frac {\sqrt {3 4}}{2}; \arg (z) = - \operatorname{arctg} \left(\frac {5}{3}\right)
$$

(3) $\frac{(3 + 4\mathrm{i})(2 - 5\mathrm{i})}{2\mathrm{i}} = \frac{(-4 + 3\mathrm{i})}{-2}(2 - 5\mathrm{i}) = -\frac{7}{2} -13\mathrm{i}$ $\operatorname {Re}(z) = -\frac{7}{2};\operatorname {Im}(z) = -13;\overline{z} = -\frac{7}{2} +13\mathrm{i};$ $|z| = \frac{5}{2}\sqrt{29};\arg z = \operatorname {arctg}\left(\frac{26}{7}\right) - \pi$ 

(4) $i^{8}-4i^{21}+i=1-4i+i=1-3i$ $\mathrm{Re}(z)=1;\mathrm{Im}(z)=-3;\bar{z}=1+3i;|z|=\sqrt{10};$ $\arg z = -\arctg 3$ 

2. 当 $x, y$ 等于什么实数时，等式 $\frac{x + 1 + \mathrm{i}(y - 3)}{5 + 3\mathrm{i}} = 1 + \mathrm{i}$ 成立？

解 由 $\frac{x + 1 + \mathrm{i}(y - 3)}{5 + 3\mathrm{i}} = 1 + \mathrm{i}$ 可得

$$
(x + 1) + \mathrm{i} (y - 3) = 2 + 8 \mathrm{i}
$$

因此 $\left\{ \begin{array}{l} x + 1 = 2 \\ y - 3 = 8 \end{array} \right. \Rightarrow \left\{ \begin{array}{l} x = 1 \\ y = 11 \end{array} \right.$ 时等式成立。

3. 证明虚单位 i 有这样的性质: $-i = i^{-1} = \bar{i}$ 

证明 $\mathrm i^{-1}=1/\mathrm i=-\mathrm i=\overline{\mathrm i}$。

因此 $-\mathrm{i} = \mathrm{i}^{-1} = \bar{\mathrm{i}}$ 

4. 证明：

(1) $|z|^2 = z\overline{z}$ ; 

(2) $\overline{z_1 \pm z_2} = \overline{z_1} \pm \overline{z_2}$ ; 

$$
\overline {{{z _ {1} z _ {2}}}} = \overline {{{z _ {1}}}} \overline {{{z _ {2}}}};
$$

(4) $\overline{\left(\frac{z_1}{z_2}\right)} = \frac{\overline{z}_1}{\overline{z}_2}, z_2 \neq 0;$ 

(5) $\overline{\bar z}=z$；

(6) $\operatorname{Re}(z) = \frac{1}{2} (\bar{z} + z), \operatorname{Im}(z) = \frac{1}{2i} (z - \bar{z})$ 

证明 (1) $|z|^2 = z \cdot \overline{z}$ 由 $z = x + yi$ ，得 $|z|^2 = x^2 + y^2$ $z \cdot \overline{z} = (x + yi)(x - yi) = x^2 + y^2$ 等式成立。

(2) 设 $z_{1} = x_{1} + y_{1}\mathrm{i}, z_{2} = x_{2} + y_{2}\mathrm{i}$ 

则左式 $= \overline{z_1 + z_2} = \overline{(x_1 + y_1\mathrm{i})\pm(x_2 + y_2\mathrm{i})} = \overline{(x_1\pm x_2) + (y_1\pm y_2)\mathrm{i}}$ $= (x_{1}\pm x_{2}) - (y_{1}\pm y_{2})\mathrm{i}$ 

右式 $= \overline{z_1} \pm \overline{z_2} = \overline{(x_1 + y_1i)} \pm \overline{(x_2 + y_2i)} = (x_1 - y_1i) \pm (x_2 - y_2i)$ $= (x_{1} \pm x_{2}) - (y_{1} \pm y_{2})i$ $\therefore$ 左 $=$ 右

(3) $\overline{z_1z_2} = \overline{z}_1 \cdot \overline{z}_2$ 

设 $z_{1} = x_{1} + y_{1}\mathrm{i},z_{2} = x_{2} + y_{2}\mathrm{i}$ 

$$
\begin{array}{r l} \overline {{z _ {1} z _ {2}}} & = \overline {{(x _ {1} x _ {2} - y _ {1} y _ {2}) + (x _ {1} y _ {2} + x _ {2} y _ {1}) \mathrm{i}}} \\ & = (x _ {1} x _ {2} - y _ {1} y _ {2}) - (x _ {1} y _ {2} + x _ {2} y _ {1}) \mathrm{i} \end{array}
$$

$$
\begin{array}{r l} \overline {{z}} _ {1} \cdot \overline {{z}} _ {2} & = (x _ {1} - y _ {1} \mathrm{i}) (x _ {2} - y _ {2} \mathrm{i}) \\ & = (x _ {1} x _ {2} - y _ {1} y _ {2}) - (x _ {1} y _ {2} + x _ {2} y _ {1}) \mathrm{i} \end{array}
$$

$$
\overline {{\left(\frac {z _ {1}}{z _ {2}}\right)}} = \frac {\overline {{z _ {1}}}}{\overline {{z _ {2}}}}, z _ {2} \neq 0; \tag {4}
$$

设 $z_{1} = x_{1} + y_{1}\mathrm{i},z_{2} = x_{2} + y_{2}\mathrm{i},$ 

$$
\overline {{\left(\frac {z _ {1}}{z _ {2}}\right)}} = \overline {{\left(\frac {x _ {1} + y _ {1} \mathrm{i}}{x _ {2} + y _ {2} \mathrm{i}}\right)}} = \overline {{\frac {(x _ {1} x _ {2} + y _ {1} y _ {2}) + (x _ {2} y _ {1} - x _ {1} y _ {2}) \mathrm{i}}{(x _ {2} ^ {2} + y _ {2} ^ {2})}}}
$$

$$
\frac {\overline {{z}} _ {1}}{\overline {{z}} _ {2}} = \frac {x _ {1} - y _ {1} \mathrm{i}}{x _ {2} - y _ {2} \mathrm{i}} = \frac {(x _ {1} x _ {2} + y _ {1} y _ {2}) - (x _ {2} y _ {1} - x _ {1} y _ {2}) \mathrm{i}}{x _ {2} ^ {2} + y _ {2} ^ {2}}
$$

$$
(5)\quad\overline{\bar z}=z
$$

设 $z=x+yi$，则 $\bar z=x-yi$，故 $\overline{\bar z}=x+yi=z$。

$$
\mathrm{Re} (z) = \frac {1}{2} (\bar {z} + z), \mathrm{Im} (z) = \frac {1}{2 \mathrm{i}} (z - \bar {z})
$$

设 $z = x + yi$ 则 $\overline{z} = x - yi$ 

$$
\frac {1}{2} (\bar {z} + z) = \frac {1}{2} (x - y i + x + y i) = x = \operatorname{Re} (z)
$$

$$
\frac {1}{2 \mathrm{i}} (x + y \mathrm{i} - x + y \mathrm{i}) = y = \operatorname{Im} (z)
$$

5. 对任何 $z, z^2 = |z|^2$ 是否成立？如果是，就给出证明，如果不是，对哪些 $z$ 值才成立？

答: 不成立, 例如 $z = \mathrm{i}, z^2 = \mathrm{i}^2 = -1$ , 而 $|z|^2 = 1 = 1, z^2 \neq |z|^2$ 。只有 $z$ 为实数时, 等式 $z^2 = |z|^2$ 才成立。

6. 当 $|z| \leqslant 1$ 时，求 $|z^n + a|$ 的最大值，其中 $n$ 为正整数， $a$ 为复数。

解：$|z^n+a|\le |z|^n+|a|\le1+|a|$。若 $a\ne0$，取 $z^n=a/|a|$ 的任一单位模根即达等号；若 $a=0$，任取 $|z|=1$ 即可。因此最大值为 $1+|a|$。

7. 判定下列命题的真假：

(1) 若 $c$ 为实常数, 则 $\bar{c} = \bar{c}$ ;

(2) 若 $z$ 为纯虚数, 则 $z \neq \overline{z}$ ;

(3) i < 2i; 

(4) 零的辐角是零；

(5) 仅存在一个数 $z$ ，使得 $\frac{1}{z} = -z$ ;

(6) $|z_1 + z_2| = |z_1| + |z_2|$ ; 

$$
\frac {1}{i} \overline {{z}} = \overline {{i z}}
$$

解 （1）真命题； （2）真命题； （3）假命题； （4）假命题； （5）假命题； （6）一般不真； （7）真命题

8. 将下列复数化为三角表示式和指数表示式：
(1) i; (2) -1;
(3) $1 + i \sqrt{3}$ ; (4) $1 - \cos\varphi + i\sin\varphi \quad (0 \leqslant \varphi \leqslant \pi)$ ;
(5) $\frac{2i}{-1+i};$ (6) $\frac{(\cos5\varphi+\mathrm{i}\sin5\varphi)^{2}}{(\cos3\varphi-\mathrm{i}\sin3\varphi)^{3}}$ 

解 (1) i

$$
\begin{array}{r l} \mathrm{i} & = \cos \frac {\pi}{2} + \mathrm{i} \sin \frac {\pi}{2} \\ & = \mathrm{e} ^ {\mathrm{i} \frac {\pi}{2}} \end{array}
$$

(2) - 1 

$$
- 1 = \cos \pi + \mathrm{i} \sin \pi = \mathrm{e} ^ {\mathrm{i} \pi}
$$

(3) $1+i\sqrt3=2(\cos(\pi/3)+i\sin(\pi/3))=2e^{i\pi/3}$。

(4) $1 - \cos \varphi + \mathrm{i}\sin \varphi$ （ $0 \leqslant \varphi \leqslant \pi$ ) 

$$
= 2 \sin \frac {\varphi}{2} \left[ \cos \left(\frac {\pi}{2} - \frac {\varphi}{2}\right) + \mathrm{i} \sin \left(\frac {\pi}{2} - \frac {\varphi}{2}\right) \right] = 2 \sin \frac {\varphi}{2} \mathrm{e} ^ {(\frac {\pi}{2} - \frac {\varphi}{2}) i}
$$

$$
\frac{2i}{-1+i}=\sqrt2(\cos(-\pi/4)+i\sin(-\pi/4))=\sqrt2 e^{-i\pi/4}
$$

$$
\frac {(\cos 5 \varphi + \mathrm{i} \sin 5 \varphi) ^ {2}}{(\cos 3 \varphi - \mathrm{i} \sin 3 \varphi) ^ {3}} = \frac {(\mathrm{e} ^ {\mathrm{i} 5 \varphi}) ^ {2}}{(\mathrm{e} ^ {- \mathrm{i} 3 \varphi}) ^ {3}} = \mathrm{e} ^ {\mathrm{i} 1 9 \varphi} = \cos 1 9 \varphi + \mathrm{i} \sin 1 9 \varphi
$$

9. 将下列坐标变换公式写成复数的形式：

(1) 平移公式: $\left\{ \begin{array}{l} x = x_{1} + a_{1} \\ y = y_{1} + b_{1} \end{array} \right.$ 

(2) 旋转公式: $\left\{ \begin{array}{l} x = x_{1} \cos \alpha - y_{1} \sin \alpha \\ y = x_{1} \sin \alpha + y_{1} \cos \alpha \end{array} \right.$ 

解 (1) 平移公式: $\left\{ \begin{array}{l} x = x_{1} + a_{1} \\ y = y_{1} + b_{1} \end{array} \right.$ 

$$
\begin{array}{r l} z & = x + y \mathrm{i} = (x _ {1} + a _ {1}) + (y _ {1} + b _ {1}) \mathrm{i} \\ & = (x _ {1} + y _ {1} \mathrm{i}) + (a _ {1} + b _ {1} \mathrm{i}) = z _ {1} + A \end{array}
$$

(其中 $A = a_{1} + ib_{1}$ )

(2) 旋转公式: $\left\{\begin{aligned} x &= x_{1}\cos\alpha - y_{1}\sin\alpha \\ y &= x_{1}\sin\alpha + y_{1}\cos\alpha \\ z &= x + yi, \quad z_{1} = x_{1} + y_{1}i \end{aligned}\right.$ $z = (x_{1}\cos\alpha - y_{1}\sin\alpha) + i(x_{1}\sin\alpha + y_{1}\cos\alpha)$ $= (\cos\alpha)(x_{1} + iy_{1}) + (-y_{1} + ix_{1})\sin\alpha$ $= (\cos\alpha)z_{1} + i(\sin\alpha)z_{1}$ $= z_{1}(\cos\alpha + i\sin\alpha)$ $= z_{1}e^{i\alpha}$ 

10. 一个复数乘以 -i, 它的模与辐角有何改变?

答：模不变；若 $z\ne0$，辐角模 $2\pi$ 减去 $\pi/2$，主辐角须重新归入约定区间；$z=0$ 无辐角。

11. 证明： $|z_{1} + z_{2}|^{2} + |z_{1} - z_{2}|^{2} = 2(|z_{1}|^{2} + |z_{2}|^{2})$ 并说明其几何意义。

$$
\begin{array}{r l} {\text {左} = (z _ {1} + z _ {2}) \overline {{{(z _ {1} + z _ {2})}}} + (z _ {1} - z _ {2}) \overline {{{(z _ {1} - z _ {2})}}}} \\ & {= (z _ {1} + z _ {2}) (\overline {{{z _ {1}}}} + \overline {{{z _ {2}}}}) + (z _ {1} - z _ {2}) (\overline {{{z _ {1}}}} - \overline {{{z _ {2}}}})} \\ & {= | z _ {1} | ^ {2} + z _ {1} \cdot \overline {{{z _ {2}}}} + z _ {2} \overline {{{z _ {1}}}} + | z _ {2} | ^ {2} + | z _ {1} | ^ {2} - z _ {1} \overline {{{z _ {2}}}} - z _ {2} \overline {{{z _ {1}}}}} \\ & {\quad + | z _ {2} | ^ {2}} \\ & {= 2 (| z _ {1} | ^ {2} + | z _ {2} | ^ {2}) = \text {右}} \end{array}
$$

几何意义: 平行四边形两条对角线的平方和等于平行四边形相邻两边平方和的两倍。

12. 证明下列问题：

(1) 任何有理分式函数 $R(z) = \frac{P(z)}{Q(z)}$ 可以化为 $X + iY$ 的形式, 其中 $X$ 与 $Y$ 为具有实系数的 $x$ 与 $y$ 的有理分式函数;

(2) 如果 $R(z)$ 为(1)中的有理分式函数,但具有实系数,那末 $R(\widetilde{z}) = X - \mathrm{i}Y$ ;

(3) 如果复数 $a + ib$ 是实系数方程

$$
a _ {0} z ^ {n} + a _ {1} z ^ {n - 1} + \dots + a _ {n - 1} z + a _ {n} = 0
$$

的根,那末 a - ib 也是它的根。

证明 (1) 令 $z=x+iy$，$P(z)=P_1(x,y)+iP_2(x,y)$，$Q(z)=Q_1(x,y)+iQ_2(x,y)$，其中 $P_j,Q_j$ 均为实系数多项式（即使 $P,Q$ 的系数为复数）。在 $Q(z)\ne0$ 的定义域内，

则

$$
R (z) = \frac {P (z)}{Q (z)} = \frac {P (z) \overline {{Q (z)}}}{| Q (z) | ^ {2}}
$$

而

$$
P(z)\overline{Q(z)}=P_1Q_1+P_2Q_2+i(P_2Q_1-P_1Q_2).
$$

令

$$
X=\frac{P_1Q_1+P_2Q_2}{Q_1^2+Q_2^2},\qquad Y=\frac{P_2Q_1-P_1Q_2}{Q_1^2+Q_2^2}.
$$

则

$$
R (z) = X + Y \mathrm{i}
$$

(2) $R(\overline{z}) = \frac{P(\overline{z})}{Q(\overline{z})} = \frac{P(\overline{z})Q(z)}{|Q(z)|^2}$ 由上面所证，类似可得

$$
\frac {P (\bar {z}) Q (z)}{| Q (z) | ^ {2}} = X - Y \mathrm{i}
$$

(3) 令 $R(z) = a_0z^n + \cdots + a_n$ 

当 $z = a + ib$ 时 $R(z) = 0$ ，(将0看做 $0 + \mathrm{i}0)$ 

由(1)(2)可得 $\overline{z}$ 使得

$$
R (\overline {{z}}) = a _ {0} (\overline {{z}}) ^ {n} + \dots + a _ {n - 1} \overline {{z}} + a _ {n} = 0 - \mathrm{i} 0 = 0
$$

因此 $a - \mathrm{i}b$ 也是它的根。

13. 如果 $z = \mathrm{e}^{\mathrm{i}t}$ , 证明:

(1) $z^{2}+\frac{1}{z^{2}}=2\cos nt;$ 

(2) $z^n - \frac{1}{z^n} = 2\mathrm{i}\sin nt$ 

证明 由于 $z = \mathrm{e}^{\mathrm{i}t}$ 故可得 $z = \cos t + \mathrm{i}\sin t$ 

$$
\begin{array}{r l} (1) z ^ {n} + \frac {1}{z ^ {n}} & = (\cos n t + \mathrm{i} \sin n t) + \frac {1}{(\cos n t + \mathrm{i} \sin n t)} \\ & = \cos n t + \mathrm{i} \sin n t + \cos n t - \mathrm{i} \sin n t \\ & = 2 \cos n t \end{array}
$$

$$
\begin{array}{r l} (2) z ^ {n} - \frac {1}{z ^ {n}} & = (\cos n t + \mathrm{i} \sin n t) - \frac {1}{(\cos n t + \mathrm{i} \sin n t)} \\ & = \cos n t + \mathrm{i} \sin n t - \cos n t + \mathrm{i} \sin n t \\ & = 2 \mathrm{i} \sin n t \end{array}
$$

14. 求下列各式的值：

(1) $(\sqrt{3} - i)^{5}$ ; 

(2) $(1 + \mathrm{i})^6$ 

(3) $\sqrt[6]{-1}$ ; 

(4) $(1 - i)^{1 / 3}$ 

$$
\begin{array}{r l} (\sqrt {3} - \mathrm{i}) ^ {5} & = \left[ 2 (\cos \left(\frac {\pi}{- 6}\right) + \mathrm{i} \sin \left(- \frac {\pi}{6}\right)) \right] ^ {5} \\ & = 3 2 \times \left(- \frac {\sqrt {3}}{2} - \frac {\mathrm{i}}{2}\right) = - 1 6 \sqrt {3} - 1 6 \mathrm{i} \end{array}
$$

$$
\begin{array}{r l} (2) (1 + \mathrm{i}) ^ {6} & = \left[ \sqrt {2} (\cos \frac {\pi}{4} + \mathrm{i} \sin \frac {\pi}{4}) \right] ^ {6} \\ & = 8 (\cos \frac {3}{2} \pi + \mathrm{i} \sin \frac {3}{2} \pi) = - 8 \mathrm{i} \end{array}
$$

(3) $\sqrt[6]{-1} = (\cos \pi + i\sin \pi)\frac{1}{6}$ 

$$
w _ {k} = \cos \frac {\pi + 2 k \pi}{6} + \mathrm{isin} \frac {\pi + 2 k \pi}{6} \quad k = 0, 1, 2, 3, 4, 5
$$

$$
w _ {0} = \frac {\sqrt {3}}{2} + \frac {\mathrm{i}}{1} w _ {1} = \mathrm{i} w _ {2} = - \frac {\sqrt {3}}{2} + \frac {\mathrm{i}}{2} w _ {3} = - \frac {\sqrt {3}}{2} - \frac {\mathrm{i}}{2}
$$

$$
w _ {4} = - \mathrm{i} w _ {5} = \frac {\sqrt {3}}{2} - \frac {1}{2} \mathrm{i}
$$

$$
(4) (1 - \mathrm{i}) ^ {\frac {1}{3}} = \sqrt [ 6 ]{2} (\cos (- \frac {\pi}{4}) + \mathrm{i} \sin (- \frac {\pi}{4})) ^ {\frac {1}{3}}
$$

$$
w _ {k} = \sqrt [ 6 ]{2} \left(\cos \frac {- \frac {\pi}{4} + 2 k \pi}{3} + \mathrm{i} \sin \frac {- \frac {\pi}{4} + 2 k \pi}{3}\right) \quad k = 0, 1, 2
$$

$$
w _ {0} = \sqrt [ 6 ]{2} (\cos - \frac {\pi}{1 2} + \mathrm{i} \sin - \frac {\pi}{1 2}) = \sqrt [ 6 ]{2} (\cos \frac {\pi}{1 2} - \mathrm{i} \sin \frac {\pi}{1 2})
$$

$$
\begin{array}{r l} w _ {1} & = \sqrt [ 4 ]{2} (\cos \frac {7}{1 2} \pi + \mathrm{i} \sin \frac {7}{1 2} \pi) \\ w _ {2} & = \sqrt [ 6 ]{2} (\cos \frac {1 5}{1 2} \pi + \mathrm{i} \sin \frac {1 5}{1 2} \pi) \\ & = \sqrt [ 6 ]{2} (\cos \frac {5}{4} \pi + \mathrm{i} \sin \frac {5}{4} \pi) \end{array}
$$

15. 若 $(1 + \mathrm{i})^n = (1 - \mathrm{i})^n$ ，试求 $n$ 的值。

解 由 $(1 + \mathrm{i})^{n} = (1 - \mathrm{i})^{n}$ 可得

$$
2 ^ {\frac {n}{2}} \left(\cos \frac {n \pi}{4} + \mathrm{isin} \frac {n \pi}{4}\right) = 2 ^ {\frac {n}{2}} \left(\cos \frac {n \pi}{4} + \mathrm{isin} \frac {- n \pi}{4}\right)
$$

即 $\sin \frac{n\pi}{4} = \sin \frac{-n\pi}{4}$ $\frac{n\pi}{4} = -\frac{n\pi}{4} + 2k\pi$ $n = 4k, k$ 为整数

16.(1) 求方程 $z^{3} + 8 = 0$ 的所有根；

(2) 求微分方程 $y'' + 8y = 0$ 的一般解。

解 (1) $z^3 = 8(\cos \pi +\mathrm{i}\sin \pi)$ 

$$
z _ {k} = 2 (\cos \frac {\pi + 2 k \pi}{3} + \mathrm{i} \sin \frac {\pi + 2 k \pi}{3}) (k = 0, 1, 2)
$$

$$
z _ {0} = 1 + \sqrt {3} i z _ {1} = - 2 z _ {2} = 1 - \sqrt {3} i
$$

(2) 求微分方程 $y'' + 8y = 0$ 的一般解。

特征方程为 $\lambda^3 + 8 = 0$ 由上式可知特征根为 $\lambda_1 = -2$ ， $\lambda_{2,3} = 1 \pm \sqrt{3}$ 。因此一般解为 $y = c_1 e^{-2t} + e^t (c_2 \cos \sqrt{3} t + c_3 \sin \sqrt{3} t)$ ，其中 $c_1, c_2, c_3$ 为任意常数。

17. 在平面上任意选一点 $z$ ，然后在复平面上画出下列各点的位置： $-z, \overline{z}, -\overline{z}, \frac{1}{\overline{z}}, -\frac{1}{\overline{z}}$ 解设 $z = 1 + i$ 则 $-z = -1 - i$ ， $\overline{z} = 1 - i, -\overline{z} = -1 + i$ $\frac{1}{\overline{z}} = \frac{1}{1 - i} = \frac{1}{2} + \frac{1}{2}i$ ， $-\frac{1}{\overline{z}} = -\frac{1}{2} - \frac{1}{2}i$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/a46167d176bd7d84ffb16ca1b3020f653dcc2fe1424109476a69656ec7820207.jpg)



图1-1


18. 已知两点 $z_{1}$ 与 $z_{2}$ (或已知三点 $z_{1}, z_{2}$ ,

$z_{3})$ ，问下列各点 $z$ 位于何处？

(1) $z = \frac{1}{2} (z_1 + z_2)$ ; (2) $z = \lambda z_1 + (1 - \lambda)z_2$ , 其中 $\lambda$ 为实数;

(3) $z = \frac{1}{3} (z_{1} + z_{2} + z_{3})$ 

解 (1) $z = \frac{1}{2} (z_1 + z_2)$ ; 位于 $z_1$ 与 $z_2$ 连线中点上;

(2) $z = \lambda z_{1} + (1 - \lambda)z_{2}(\lambda$ 为实数):位于 $z_{1},z_{2}$ 连线上;

(3) $z = \frac{1}{3} (z_{1} + z_{2} + z_{3})$ ；位于三角形 $z_{1}, z_{2}, z_{3}$ 重心。

19. 设 $z_{1}, z_{2}, z_{3}$ 三点适合条件: $z_{1} + z_{2} + z_{3} = 0, |z_{1}| = |z_{2}| = |z_{3}| = 1$ . 证明: $z_{1}, z_{2}, z_{3}$ 是内接于单位圆 $|z| = 1$ 的一个正三角形的顶点。

证明

$$
\begin{array}{r l} & \because z _ {1} + z _ {2} + z _ {3} = 0 \\ & \therefore z _ {3} = - (z _ {1} + z _ {2}) \\ & \overline {{z _ {3}}} = - (\overline {{z _ {1}}} + \overline {{z _ {2}}}) \\ | z _ {3} | ^ {2} = z _ {3} \overline {{z _ {3}}} = (z _ {1} + z _ {2}) (\overline {{z _ {1}}} + \overline {{z _ {2}}}) \\ & = | z _ {1} | ^ {2} + | z _ {2} | ^ {2} + (z _ {1} \overline {{z _ {2}}} + \overline {{z _ {1}}} z _ {2}) \end{array}
$$

$$
\begin{array}{r l} \because | z _ {1} | & = | z _ {2} | = | z _ {3} | = 1 \\ \therefore (z _ {1} \overline {{z _ {2}}} + \overline {{z _ {1}}} z _ {2}) & = - 1 \end{array}
$$

$$
\begin{array}{r l} | z _ {1} - z _ {2} | ^ {2} & = (z _ {1} - z _ {2}) (\overline {{z _ {1} - z _ {2}}}) \\ & = | z _ {1} | ^ {2} + | z _ {2} | ^ {2} - (z _ {2} \overline {{z _ {2}}} + \overline {{z _ {1}}} z _ {2}) \\ & = 1 + 1 - (- 1) = 3 \end{array}
$$

$|z_{1}-z_{3}|=\sqrt{3}$ 同理 $|z_{1}-z_{2}|=|z_{2}-z_{3}|=\sqrt{3}$ 

∴ $z_{1},z_{2},z_{3}$ 为正三角形。

20. 如果复数 $z_{1}, z_{2}, z_{3}$ 满足等式 $\frac{z_{2} - z_{1}}{z_{3} - z_{1}} = \frac{z_{1} - z_{3}}{z_{2} - z_{3}}$ ，证明 $|z_{2} - z_{1}| = |z_{3} - z_{1}| = |z_{2} - z_{3}|$ ，并说明这些等式的几何意义。

证明

$$
= \frac {z _ {2} - z _ {3}}{z _ {2} - z _ {1}} \left(\because \frac {\left(z _ {2} - z _ {1}\right) + \left(z _ {1} - z _ {3}\right)}{\left(z _ {3} - z _ {1}\right) + \left(z _ {2} - z _ {3}\right)} = \frac {z _ {2} - z _ {3}}{z _ {2} - z _ {1}}\right)
$$

$$
\left| z _ {2} - z _ {1} \right| ^ {2} = \left| z _ {3} - z _ {1} \right| \left| z _ {2} - z _ {3} \right|\tag{1}
$$

$$
\left| z _ {3} - z _ {1} \right| ^ {2} = \left| z _ {2} - z _ {1} \right| \left| z _ {2} - z _ {3} \right|\tag{2}
$$

$\frac{(1)}{(2)}$ 得

$$
\frac {\left| z _ {2} - z _ {1} \right| ^ {2}}{\left| z _ {3} - z _ {1} \right| ^ {2}} = \frac {\left| z _ {3} - z _ {1} \right|}{\left| z _ {2} - z _ {1} \right|}
$$

∴ $\left|z_{2}-z_{1}\right|=\left|z_{3}-z_{1}\right|$ ，同理 $\left|z_{1}-z_{2}\right|=\left|z_{2}-z_{3}\right|$ 这几个式子表明 $z_{1}, z_{2}, z_{3}$ 构成一个正三角形。

21. 指出下列各题中点 z 的轨迹或所在范围，并作图：
(1) $|z - 5| = 6;$ (2) $|z + 2i| \geqslant 1$ (3) $\mathrm{Re}(z + 2) = -1;$ (4) $\mathrm{Re}(\overline{\mathrm{i}z}) = 3$ (5) $|z + i| = |z - i|;$ (6) $|z + 3| + |z + 1| = 4$ (7) $\mathrm{Im}(z) \leqslant 2;$ (8) $\left|\frac{z - 3}{z - 2}\right| \geqslant 1$ (9) $0 < \arg z < \pi;$ (10) $\arg(z - i) = \frac{\pi}{4}$ 

解 (1) $|z - 5| = 6$ 以5为圆心，以6为半径的圆（作图略，下同）

(2) $|z + 2\mathrm{i}| \geqslant 1$ 在复平面上以 $(0, -2)$ 为圆心，以1半径的圆及圆外部区域

(3) $\operatorname{Re}(z + 2) = -1$ 直线 $x = -3$ 

(4) $\operatorname{Re}(\overline{\mathrm{i}z}) = 3$ 直线 $y = 3$ 

(5) $|z + \mathrm{i}| = |z - \mathrm{i}|$ 实轴

(6) $|z + 3| + |z + 1| = 4$ 以 $(-3,0), (-1,0)$ 为焦点，以4为长轴的椭圆

(7) $\operatorname{Im}(z) \leqslant 2$ $y = 2$ 直线及其下方区域

(8) $\left|\frac{z-3}{z-2}\right|\geqslant1$ 直线 $x=\frac{5}{2}$ 及其左方区域

(9) $0 < \arg z < \pi$ 不包括实轴的上半平面

(10) $\arg(z-i)=\frac{\pi}{4}$ 以 $(0,i)$ 为起始点的y-x=1的射线 $(x>0)$ 

22. 描出下列不等式所确定的区域或闭区域，并指明它是有界的还是无界的，单连通的还是多连通的：
(1) $\mathrm{Im}(z)>0;$ (2) $|z-1|>4$ (3) $0<\mathrm{Re}(z)<1;$ (4) $2\leqslant|z|\leqslant3$ (5) $|z-1|<|z+3|;$ (6) $-1<\arg z<-1+\pi$ (7) $|z-1|<4|z+1|;$ (8) $|z-2|+|z+2|\leqslant6$ (9) $|z-2|-|z+2|>1;$ (10) $z\overline{z}-(2+i)z-(2-i)\overline{z}\leqslant4$ 

解 本题的解法, 是将条件转化为直角坐标。(1) $\operatorname{Im}(z) > 0$ 无界, 单连通域。不包括实轴的上半平面。

(2) $|z - 1| > 4$ 无界, 多连通, 圆周 $(x - 1)^{2} + y^{2} = 16$ 的外部区域 (不包括圆周)。

(3) $0 < \operatorname{Re}(z) < 1$ 无界, 单连通。由直线 $x = 0$ 及 $x = 1$ 所构成的带形区域, 不包括两直线在内。

(4) $2 \leqslant |z| \leqslant 3$ 有界, 多连通, 闭。由 $x^{2} + y^{2} = 4$ 与 $x^{2} + y^{2} = 9$ 所围的圆环域:

(5) $|z - 1| < |z + 3|$ 无界, 单连通. 直线 $x = -1$ 右边的平面区域, 不包括直线在内。

(6) $-1 < \arg z < -1 + \pi$ 无界, 单连通。由射线 $\theta = -1$ 及 $\theta = -1 + \pi$ 构成的角形域, 不包括两射线在内。

(7) $|z - 1| < 4|z + 1|$ 无界, 单连通。中心在 $z = -\frac{17}{15}$ , 半径为 $\frac{8}{15}$ 的圆周的外部区域 (不包括圆周)。

(8) $|z - 2| + |z + 2| \leqslant 6$ 有界, 单连通, 闭. $\frac{x^2}{9} + \frac{y^2}{5} = 1$ 及其围成区域。

(9) $|z - 2| - |z + 2| > 1$ 无界，单连通。双曲线 $4x^{2} - \frac{4}{15} y^{2} = 1$ 的左边分支的内部(含焦点 z = -2 的那部分)区域。

(10) $z\overline{z}-(2+i)z-(z-i)\overline{z}\leqslant4$ 有界,单连通,闭。 $(x-2)^{2}+(y+1)^{2}=9$ 及其内部区域。

23. 证明复平面上的直线方程可写成：

$\alpha\overline{z}+\overline{\alpha}z=c,(a\neq0$ 为复常数，c为实常数）。

证明 设 $a = a + bi$ $z = x + yi$ $(a + bi)(x - yi) + (a - bi)(x + yi)$ $= ax - ayi + bxi + by + ax + ayi - bxi + by$ $= 2(ax + by) = c$ 以上每步均可倒推，得证。

24. 证明复平面上的圆的方程可写成： $z\overline{z} + a\overline{z} + \overline{a}x + c = 0$ ，(其中 $\alpha$ 为复常数，c 为实常数)。
证明 设 $z = x + yi \quad \alpha = a + bi$ $\overline{zz} + a\overline{z} + \overline{az} + c = 0$ $x^{2} + y^{2} + (a + bi)(x - yi) + (a - bi)(x + yi) + c = 0$ $x^{2} + y^{2} + ax - ayi + bx_i + by + ax + ayi - bx_i + by + c = 0$ $x^{2} + y^{2} + 2(ax + by) + c = 0$ $(x + a)^{2} + (y + b)^{2} = a^{2} + b^{2} - c$ 以上每步均可倒推，得证。

25. 将下列方程 (t 为实参数) 给出的曲线用一个实直角坐标方程表出:
(1) $z = t(1 + \mathrm{i})$ ; (2) $z = a\cos t + i b\sin l$ , ( $a, b$ 为实常数)
(3) $z = t + \frac{\mathrm{i}}{t}$ ; (4) $z = t^2 + \frac{\mathrm{i}}{t^2}$ (5) $z = a\mathrm{ch}t + i b\mathrm{s}h t$ , ( $a, b$ 为实常数);
(6) $z = a\mathrm{e}^{\mathrm{i}t} + b\mathrm{e}^{-\mathrm{i}t}$ ;
(7) $z = \mathrm{e}^{a} (a = a + b\mathrm{i} \text{为复数})$ 解 (1) $z = t(1 + \mathrm{i})$ 设 $z = x + y\mathrm{i}$ 则 $\left\{\begin{aligned}x &= t \\ y &= t\end{aligned}\right.\Rightarrow x = y$ (2) $z = a\cos t + i b\sin t$ 设 $z = x + y\mathrm{i}$ 则 $\left\{\begin{aligned}x &= a\cos t \\ y &= b\sin t\end{aligned}\right.\quad \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ (3) $z = t + \frac{\mathrm{i}}{t}$ 

$$
\left\{ \begin{array}{l l} x = t \\ y = \frac {1}{t} \end{array} \right. \quad x y = 1 \Rightarrow y = \frac {1}{x}
$$

$$
(4) z = t ^ {2} + \frac {1}{t ^ {2}} \mathrm{i} \left\{ \begin{array}{l l} x = t ^ {2} \\ y = \frac {1}{t ^ {2}} \end{array} \right. \tag {4}
$$

则

$$
x y = 1 \quad (x > 0, y > 0)
$$

$$
z = a \mathrm{ch} t + \mathrm{i} b \mathrm{ch} t \tag {5}
$$

$$
x = a c h t = \frac {a \left(\mathrm{e} ^ {t} + \mathrm{e} ^ {- t}\right)}{2}
$$

$$
y = b c h t = \frac {b (\mathrm{e} ^ {t} - \mathrm{e} ^ {- t})}{2}
$$

$$
\frac {x ^ {2}}{a ^ {2}} - \frac {y ^ {2}}{b ^ {2}} = 1
$$

$$
\begin{array}{r l} z & = a \mathrm{e} ^ {i t} + b \mathrm{e} ^ {- i t} \\ & = a \cos t + \mathrm{i} a \sin t + b \cos t - b \mathrm{i} \sin t \\ & = (a + b) \cos t + (a - b) \sin t \\ & \left\{ \begin{array}{l l} x = (a + b) \cos t & x ^ {2} \\ y = (a - b) \sin t & \frac {(a + b) ^ {2}}{(a + b) ^ {2}} + \frac {y ^ {2}}{(a - b) ^ {2}} = 1 \end{array} \right. \end{array} \tag {6}
$$

$$
\begin{array}{r l} (7) z & = \mathrm{e} ^ {a t} (a = a + b \mathrm{i} \text {为复数}) \\ & = \mathrm{e} ^ {(a + b \mathrm{i}) t} = \mathrm{e} ^ {a t} \cdot \mathrm{e} ^ {b \mathrm{i}} \\ & = \mathrm{e} ^ {a t} \cdot (\cos b t + \mathrm{i} \sin b t) \\ & \left\{ \begin{array}{l l} x = \cos b t \mathrm{e} ^ {a t} & \frac {y}{x} = \mathrm{tg} b t \quad t = (\arctan \frac {y}{x}) / b \\ y = \sin b t \mathrm{e} ^ {a t} & x ^ {2} + y ^ {2} = \mathrm{e} ^ {a t} = \mathrm{e} ^ {\frac {2 x}{b} \cdot \arctan \frac {y}{x}} \end{array} \right. \end{array}
$$

26. 函数 $w = \frac{1}{z}$ 把下列 $z$ 平面上的曲线映射成 $w$ 平面上怎样的曲线？(1) $x^2 + y^2 = 4$ ; (2) $y = x$ (3) $x = 1$ ; (4) $(x - 1)^2 + y^2 = 1$ 

解 设 z 平面上为 $z = x + iy, w$ 平面上点为 $w = a + bi$ (1) $x^{2}+y^{2}=4$ 

$$
\begin{array}{r l} a + b \mathrm{i} & = \frac {1}{x + y \mathrm{i}} = \frac {x}{x ^ {2} + y ^ {2}} - \frac {y \mathrm{i}}{x ^ {2} + y ^ {2}} = \frac {x}{4} - \frac {y \mathrm{i}}{4} \\ & = 4 a \quad x ^ {2} + y ^ {2} = (4 a) ^ {2} + (- 4 b) ^ {2} = 1 6 a ^ {2} + 1 6 b ^ {2} = 4 \end{array}
$$

$$
\left\{ \begin{array}{l l} x = 4 a & x ^ {2} + y ^ {2} = (4 a \\ y = - 4 b & a ^ {2} + b ^ {2} = \frac {1}{4} \end{array} \right.
$$

$$
\begin{array}{c} \frac {1}{2} \end{array}
$$

$$
a + b \mathrm{i} = \frac {x}{x ^ {2} + y ^ {2}} - \frac {y \mathrm{i}}{x ^ {2} + y ^ {2}} = \frac {1}{2 x} - \frac {1}{2 y} \mathrm{i}
$$

$\left\{ \begin{array}{l} a = \frac{1}{2x} \\ b = -\frac{1}{2y} \end{array} \right.$ $\left\{ \begin{array}{l} x = \frac{1}{2a} \\ y = -\frac{1}{2b} \end{array} \right.$ $x = y \Rightarrow \frac{1}{2a} = -\frac{1}{2b}$ $a = -b$ 为直线

(3) $x = 1$ 设 $z = x + yi$ 

$$
\left\{ \begin{array}{l l} a = \frac {x}{x ^ {2} + y ^ {2}} & \left\{ \begin{array}{l l} a = \frac {1}{1 + y ^ {2}} \\ b = \frac {- y}{x ^ {2} + y ^ {2}} \end{array} \right. \\ b = \frac {- y}{1 + y ^ {2}} & a ^ {2} + b ^ {2} = \frac {1}{1 + y ^ {2}} = a \end{array} \right.
$$

$(a - \frac{1}{2})^2 + b^2 = \frac{1}{4}$ 以 $(\frac{1}{2}, 0)$ 为圆心，以 $\frac{1}{2}$ 为半径的圆

(4) $(x - 1)^2 + y^2 = 1$ 设 $z = x + yi$ 

$$
\begin{array}{r l} {\left\{ \begin{array}{l l} {a =  \frac {x}{x ^ {2} + y ^ {2}}} & {a ^ {2} + b ^ {2} =  \frac {1}{x ^ {2} + y ^ {2}} \quad x = (x ^ {2} + y ^ {2}) a =  \frac {a}{a ^ {2} + b ^ {2}}} \\ {b =  \frac {- y}{x ^ {2} + y ^ {2}}} & {x ^ {2} - 2 x + 1 + y ^ {2} = 1} \\ & {x ^ {2} + y ^ {2} = 2 x} \end{array} \right.} \\ & {\quad  \frac {1}{a ^ {2} + b ^ {2}} =  \frac {2 a}{a ^ {2} + b ^ {2}} \quad a =  \frac {1}{2}   \text {为直线}} \end{array}
$$

27. 已知映射 $w = z^3$ ，求：

(1) 点 $z_{1} = \mathrm{i}, z_{2} = 1 + \mathrm{i}, z_{3} = \sqrt{3} + \mathrm{i}$ 在 $w$ 平面上的象；

(2) 区域 $0 < \arg z < \frac{\pi}{3}$ 在 $w$ 平面上的象

解 (1) 设 $z = r(\cos \theta + \mathrm{i}\sin \theta)$ $w = r^3 (\cos 3\theta + \mathrm{i}\sin 3\theta)$ $\cos \frac{\pi}{2} + \mathrm{i}\sin \frac{\pi}{2}$ 在 $w$ 上的象为 $\cos \frac{3}{2}\pi + \mathrm{i}\sin \frac{3}{2}\pi = -\mathrm{i}$ 

同理 $z_{2}$ 象为 $-2 + 2\mathrm{i} z_{3}$ 的象为8i

(2) 区域 $0 < \arg z < \frac{\pi}{3}$ 在 $w$ 平面上的象 $0 < \arg w < \pi$ 28. 证明 §6 定理二与定理三。

证明 (1) 证定理二

$$
\text {设} \quad f (z) = u (x, y) + \mathrm{i} v (x, y) \quad A = u _ {0} + \mathrm{i} v _ {0} \quad z _ {0} = x _ {0} + \mathrm{i} y _ {0}
$$

$$
g (z) = m (x, y) + \mathrm{i} n (x, y) B = m _ {0} + \mathrm{i} n _ {0} z _ {0} = x _ {0} + \mathrm{i} y _ {0}
$$

因为由 $\lim_{z\to z_0}f(z) = A$ $\lim_{z\to z_0}g(z) = B$ ，根据定理一，可得

$$
\begin{array}{l l} \lim _ {x \to x _ {0}} u (x, y) = u _ {0} & \lim _ {x \to x _ {0}} v (x, y) = v _ {0} \\ y \to y _ {0} & y \to y _ {0} \\ \lim _ {x \to x _ {0}} m (x, y) = m _ {0} & \lim _ {x \to x _ {0}} n (x, y) = n _ {0} \\ y \to y _ {0} & y \to y _ {0} \end{array}
$$

1) 则 $\lim_{\substack{x\to x_{0}\\ y\to y_{0}}}\left[u(x,y)\pm m(x,y)\right]=u_{0}\pm m_{0}\quad\lim_{\substack{x\to x_{0}\\ y\to y_{0}}}\left[v(x,y)\pm n(x,y)\right]=v_{0}\pm$ 

$n_0$ 根据定理一， $\lim_{z\to z_0}[f(z)\pm g(z)] = A\pm B$ 

$$
\begin{array}{r l} 2) \lim _ {z \to z _ {0}} f (z) g (z) & = \lim _ { \begin{array}{c} z \to x _ {0} \\ y \to y _ {0} \end{array} } (u + \mathrm{i} v) (m + \mathrm{i} n) \\ & = u _ {0} m _ {0} - v _ {0} n _ {0} + (m _ {0} v _ {0} + u _ {0} n _ {0}) \mathrm{i} = A B \end{array}
$$

$$
\begin{aligned} 3) \lim_{z\to z_{0}}\frac{f(z)}{g(z)} & = \lim_{\substack{x\to x_{0}\\ y\to y_{0}}}\frac{(u + \mathrm{i}v)}{(m + \mathrm{i}n)}\\ & = \lim_{\substack{x\to x_{0}\\ y\to y_{0}}}\frac{um + un - (un + vm)\mathrm{i}}{m^{2} + n^{2}} = \frac{A}{B} (B\neq 0) \end{aligned}
$$

(2) 证定理三 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在 $z_0 = x_0 + \mathrm{i}y_0$ 处连续，

由连续定义可知： $\lim_{z\to z_0}f(z) = A$ $A = u_0 + \mathrm{i}v_0$ $z_0 = x_0 + \mathrm{i}y_0$ 

根据定理一， $\lim_{x\to x_{0}}u(x,y)=u_{0}\quad\lim_{x\to x_{0}}v(x,y)=v_{0}$ 

则 $u(x,y)$ 和 $v(x,y)$ 在 $(x_0,y_0)$ 连续，必要性得证。

由题意,充分性显然成立,所以定理三成立。

29. 设函数 $f(z)$ 在 $z_0$ 连续且 $f(z_0) \neq 0$ , 那末可找到 $z_0$ 的小邻域, 在这邻域内 $f(z) \neq 0$ .

证明 $f(z)$ 在 $z_0$ 连续，设 $\lim_{z\to z_0}f(z_0) = A(A\neq 0)$ ，不妨设 $A > 0$ 

由极限定义, 取 $\varepsilon_{0}=\frac{|A|}{2}$ , 必存在一正数 $\delta(\varepsilon_{0})$ , 使得当 $0<|z-z_{0}|<\delta(\varepsilon_{0})$ 时有 $|f(x)-A|<\varepsilon_{0}$ .

即 $f(z) - A| < \frac{A}{2} \Rightarrow 0 < \frac{A}{2} < |f(z)| < \frac{3}{2} A. A < 0$ 情形，类似可证。得证

30. 设 $\lim_{z \to z_0} f(z) = A$ ，证明 $f(z)$ 在 $z_0$ 的某一去心邻域内是有界的，即存在一个实常数 $M > 0$ ，使在 $z_0$ 的某一去心邻域内有 $|f(z)| \leqslant M$ 。

证明 由 $\lim_{z\to z_0}f(z) = A$ ，根据极限定义，（如上题所证）可得 $|f(x)| < \frac{3}{2}|A|$ 在某一 $0 < |z - z_0| < \delta$ 邻域内， $f(x) \leqslant M$ 取 $M = \frac{3}{2}|A|$ 

31. 设

$$
f (z) = \frac {1}{2 \mathrm{i}} \left(\frac {z}{\overline {{{z}}}} - \frac {\overline {{{z}}}}{z}\right), (z \neq 0)
$$

试证: 当 $z \to 0$ 时, $f(z)$ 的极限不存在.

证明 设 $z = x + yi$ 

$$
\begin{array}{r l} \frac {1}{2 \mathrm{i}} \left(\frac {z}{\overline {{z}}} - \frac {\overline {{z}}}{z}\right) & = \frac {1}{2 \mathrm{i}} \left(\frac {x + y \mathrm{i}}{x - y \mathrm{i}} - \frac {x - \mathrm{i} y}{x + \mathrm{i} y}\right) \\ & = \frac {1}{2 \mathrm{i}} \left(\frac {x ^ {2} + 2 x y \mathrm{i} - y ^ {2} - x ^ {2} + 2 x y \mathrm{i} + y ^ {2}}{x ^ {2} + y ^ {2}}\right) \\ & = \frac {2 x y}{x ^ {2} + y ^ {2}} \end{array}
$$

$\because \lim_{\substack{x\to 0\\ y\to 0}}\frac{2xy}{x^2 + y^2}$ 极限不存在（由高等数学下册知）

∴ $\lim_{z\to0}f(z)$ 不存在。

32. 试证 $\arg z$ 在原点与负实轴上不连续。

证明 (1) $\arg z$ 在原点未定义, 故不连续。

(2) 在负实轴上取一点 $P(x,0)(x < 0)$ 

当 $z$ 在上半平面上时 $z \to P$ , $\lim_{y \to 0^{+}} (\arg z) = \pi$ 

当 $z$ 在下半平面 $z \to P$ , $\lim_{y \to 0^{-}} (\arg z) = -\pi$ 

$\therefore \arg (z)$ 在 $P(x,0)(x < 0)$ 处不连续

由 $x < 0$ 的任意性知， $\arg z$ 在原点与负实轴上不连续。

流线方程 $x(y + 1) = c_{1}$ 即 $y = \frac{c_1}{x} - 1$ 

势函数 $\varphi (x,y) = x^{2} - (y + 1)^{2}$ 

等势线方程 $x^{2} - (y + 1)^{2} = c_{2}$ 

$$
\begin{array}{r l} f (z) & = x ^ {3} = (x + y \mathrm{i}) ^ {3} = (x ^ {2} - y ^ {2} + 2 x y \mathrm{i}) (x + y \mathrm{i}) \\ & = x ^ {3} - 3 x y ^ {2} + \mathrm{i} (3 x ^ {2} y - y ^ {3}) \end{array} \tag {2}
$$

$$
f ^ {\prime} (z) = 3 z ^ {2} = 3 \left(x ^ {2} - y ^ {2} + 2 x y i\right)
$$

$$
v = \overline {{{f ^ {\prime} (z)}}} = 3 \bar {z} ^ {2} = 3 (x ^ {2} - y ^ {2} - 2 x y i)
$$

流函数 $\Psi (x,y) = 3x^{2}y - y^{3}$ 

流线方程 $(3x^{2} - y^{2})y = c_{1}$ 

势函数 $\varphi (x,y) = x(x^{2} - 3y^{2})$ 

等势线方程 $x(x^{2} - 3y^{2}) = c_{2}$ 

$$
f (z) = \frac {1}{z ^ {2} + 1} = \frac {x ^ {2} - y ^ {2} - 2 x y i}{(x ^ {2} - y ^ {2} + 1) ^ {2} + 4 x ^ {2} y ^ {2}} \tag {3}
$$

$$
f ^ {\prime} (z) = - \frac {2 z}{(z ^ {2} + 1) ^ {2}}
$$

$$
v = \overline {{f ^ {\prime} (z)}} = \frac {2 x ^ {3} + 2 x y ^ {2} + 2 x + (2 x ^ {2} y + 2 y ^ {3} - 2 y) \mathrm{i}}{(x ^ {2} + y ^ {2} + 1) ^ {2} + 4 x ^ {2} y ^ {2}}
$$

流函数 $\Psi (x,y) = \frac{-2xy}{(x^2 - y^2 + 1)^2 + 4x^2y^2}$ 

流线方程 $(x^{2} - y^{2} + 1)^{2} + 4x^{2}y^{2} = c_{1}xy$ 

势函数 $\varphi (x,y) = \frac{x^2 - y^2 + 1}{(x^2 - y^2 + 1) + 4x^2y^2}$ 

等势线方程 $\frac{x^2 - y^2 + 1}{(x^2 - y^2 + 1) + 4x^2y^2} = c_2$ 

## 第三章 复变函数的积分

古往今来人们开始探索，都应起源于对自然万物的惊异。

——亚里士多德

## 导学

学习本章, 核心是掌握复积分的计算。后面第四章用级数求积分, 第五章用留数计算积分, 均是这一问题的发展。在本章习题中, 编排了相当比例的复积分计算题。您随意抽取一份复变函数的考试试卷, 其中定会有一定分数的考题来测试复积分计算的能力。

本章介绍的复积分计算，一分为三：其一，与《高等数学》中曲线积分的计算公式类似，将曲线的参数方程代入，化为定积分计算；其二，求不定积分，再用牛顿-莱布尼兹公式计算；其三，用公式： $f^{(n)}(z_0) = \frac{n!}{2\pi i} \oint_{C} \frac{f(z)}{(z - z_0)^{n+1}} dz (n = 0, 1, 2, \cdots)$ 计算。 $n = 0$ ，即柯西积分公式； $n = 1, 2, \cdots$ 即高阶导数公式。

另外，已知解析函数的实部或虚部，求解析函数的方法有三种：①偏积分法；②不定积分法；③线积分法。可在演算题目的过程中，对比掌握。

柯西-古萨基本定理有极高的理论价值。

## 习题全解

1. 沿下列路线计算积分 $\int_0^{3 + i} z^2 \mathrm{d}z$ 

(1) 自原点至 $3 + i$ 的直线段；

(2) 自原点沿实轴至 3, 再由 3 铅直向上至 $3 + i$ ;

(3) 自原点沿虚轴至 i，再由 i 沿水平方向向右至 $3 + i$ 。

## 第二章 解析函数

任何节约归根到底是时间的节约。

——马克思

## 导学

解析函数是复变函数研究的主要对象,在理论和实践中有着广泛的应用。本章首先引入复变函数导数概念和求导法则,在此基础上定义了解析函数的概念,并着重介绍了判断函数可导和解析的判别方法;其次,把我们熟知的初等函数推广到复数域上来,并研究其解析性;最后以平面流速场和静电场的复势为例,说明解析函数在研究平面场问题中的应用。

学习本章的主要手段是“推导”。本章习题中证明题所占的比例高居全书各章之首。对初等函数的有效把握，须建立在熟练推导之上。比如，三角函数、双曲函数及其反函数，是一个“关系网”，自己拿笔推导数遍后，“自然”就掌握了。

柯西-黎曼方程： $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y},\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ ，是全书最重要的公式之一。第三章还会回头研究本公式。

## 习题全解

1. 利用导数定义推出：

(1) $(z^n)' = nz^{n-1}(n$ 为正整数); (2) $\left(\frac{1}{z}\right)' = -\frac{1}{z^2}$ 

证明 (1) 令 $f(z) = z^n$ 

$$
f ^ {\prime} (z) = \lim _ {\Delta z \rightarrow 0} \frac {(z + \Delta z) ^ {n} - z ^ {n}}{\Delta z}
$$

当 $n = 1$ 时，

即

$$
\begin{array}{r l}f ^ {\prime} (z)&= \lim _ {\Delta z \rightarrow 0} \frac {(z + \Delta z) - z}{\Delta z} = \lim _ {\Delta z \rightarrow 0} \frac {\Delta z}{\Delta z} = 1 = 1 \cdot z ^ {1 - 1}\\&(z ^ {1}) ^ {\prime} = 1 \times z ^ {1 - 1}\end{array}
$$

设当 $n = k$ 时，有 $(z^{k})^{\prime} = kz^{k - 1}$ 

则 $n = k + 1$ 时

$$
\begin{array}{r l} (z ^ {n}) ^ {\prime} & = (z ^ {k + 1}) ^ {\prime} = (z \cdot z ^ {k}) ^ {\prime} = z ^ {\prime} \cdot z ^ {k} + z (z ^ {k}) ^ {\prime} \\ & = 1 \cdot z ^ {k} + z \cdot k \cdot z ^ {k - 1} \\ & = z ^ {k} (k + 1) = n z ^ {n - 1} \end{array}
$$

由数学归纳法原理知：

$(z^{n}) = nz^{n - 1}$ （ $n$ 为正整数）

(2) $(\frac{1}{z})' = -\frac{1}{z^2}$ 

证明 令 $f(z) = \frac{1}{z}$ 

$$
\begin{array}{r l}f ^ {\prime} (z)&= \lim _ {\Delta z \rightarrow 0} \frac {\frac {1}{z + \Delta z} - \frac {1}{z}}{\Delta z} = \lim _ {\Delta z \rightarrow 0} \frac {\frac {- \Delta z}{z ^ {2} + \Delta z \cdot z}}{\Delta z}\\&= \lim _ {\Delta z \rightarrow 0} \frac {- 1}{z ^ {2} + \Delta z \cdot z} = - \frac {1}{z ^ {2}}\end{array}
$$

2. 下列函数何处可导? 何处解析?

(1) $f(z) = x^{2} - \mathrm{i}y;$ 

(2) $f(z) = 2x^{3} + 3y^{3}i$ 

$$
f (z) = x y ^ {2} + \mathrm{i} x ^ {2} y; \tag {3}
$$

(4) $f(z) = \sin x\mathrm{ch}y + \mathrm{i}\cos x\mathrm{sh}y$ 

解 (1) $f(z) = x^{2} - \mathrm{i}y$ 

令 $u = x^2, v = -y$ 

满足

$$
\begin{array}{r l} \frac {\partial u}{\partial x} = 2 x, & \frac {\partial u}{\partial y} = 0, \quad \frac {\partial v}{\partial x} = 0, \quad \frac {\partial v}{\partial y} = - 1 \\ & \frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} \\ & 2 x = - 1 \Rightarrow x = - \frac {1}{2} \end{array}
$$

即

只在直线 $x = -\frac{1}{2}$ 上可导，而在复平面上处处不解析。

(2) $f(z) = 2x^{3} + \mathrm{i}3y^{3}$ 

$$
u = 2 x ^ {3}, v = 3 y ^ {3}
$$

$$
\frac {\partial u}{\partial x} = 6 x ^ {2}, \quad \frac {\partial u}{\partial y} = 0, \quad \frac {\partial v}{\partial x} = 0, \quad \frac {\partial v}{\partial y} = 9 y ^ {2}
$$

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

$$
6 x ^ {2} = 9 y ^ {2}
$$

$$
\sqrt {2} x = \pm \sqrt {3} y
$$

即只在 $\sqrt{2} \pm \sqrt{3} y = 0$ 上可导，但在复平面上处处不解析。

(3) $f(z) = xy^{2} + \mathrm{i}x^{2}y$ 

$$
u = x y ^ {2}, v = x ^ {2} y
$$

$$
\frac {\partial u}{\partial x} = y ^ {2}, \quad \frac {\partial u}{\partial y} = 2 x y, \frac {\partial v}{\partial x} = 2 x y, \frac {\partial v}{\partial y} = x ^ {2}
$$

满足

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

即 $y^{2} = x^{2}$ $2xy = -2xy \Rightarrow y = \pm x, x = 0$ 或 $y = 0 \Rightarrow x = 0, y = 0$ 即只在 $z = 0$ 处可导，在复平面上处处不解析。  
(4) $f(z) = \sin x\mathrm{ch}y + \mathrm{i}\cos x\mathrm{sh}y$ $u = \sin x\mathrm{ch}y, v = \cos x\mathrm{sh}y$ $\frac{\partial u}{\partial x} = \cos x\mathrm{ch}y, \quad \frac{\partial u}{\partial y} = \sin x\mathrm{sh}y, \quad \frac{\partial v}{\partial x} = -\sin x\mathrm{sh}y,$ $\frac{\partial v}{\partial y} = \cos x\mathrm{ch}y, \quad \frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \quad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 

∴ $f(z)$ 在复平面上处处可导，处处解析。

3. 指出下列函数 $f(z)$ 的解析性区域，并求出其导数：
(1) $(z-1)^{5}$ ; (2) $z^{3}+2iz$ (3) $\frac{1}{z^{2}-1}$ ; (4) $\frac{az+b}{cz+d}(c,d$ 中至少有一个不为0

解 (1) $(z - 1)^{5}$ 

$f^{\prime}(z) = 5(z - 1)^{4}, f(z)$ 在复平面内处处解析。

(2) $z^3 + 2\mathrm{i}z$ 

$f^{\prime}(z) = 3z^{2} + 2\mathrm{i}, f(z)$ 在复平面内处处解析。

(3) $\frac{1}{z^2 - 1}$ 

$$
f ^ {\prime} (z) = \frac {- 2 z}{(z ^ {2} - 1) ^ {2}}, \quad z ^ {2} - 1 = 0, z = \pm 1
$$

除 $z = \pm 1$ 点外， $f(z)$ 在复平面上处处解析。

(4) $\frac{az + b}{cz + d} (c, d$ 中至少有一个不为0)

$$
f ^ {\prime} (z) = \frac {a (c z + d) - (a z + b) \cdot c}{(c z + d) ^ {2}} = \frac {a d - b c}{(c z + d) ^ {2}}
$$

若 $c = 0$ ，则处处解析，若 $c \neq 0, cz + d = 0, z = -\frac{d}{c}$ 故除 $z = -\frac{d}{c}$ 点外， $f(z)$ 在复平面上处处解析。

4. 求下列函数的奇点：

$$
\frac {z + 1}{z \left(z ^ {2} + 1\right)};
$$

(2) $\frac{z - 2}{(z + 1)^2 (z^2 + 1)}$ 

解 (1) 由 $z(z^2 + 1) = 0$ 得 $z = 0, z = \pm i$ 

奇点:0, ±i

(2) 由 $(z + 1)^{2}(z^{2} + 1) = 0$ ，得 $z = \pm i, z = -1$ 

奇点：±i，-1

5. 复变函数的可导性与解析性有什么不同? 判断函数的解析性有哪些方法?

答: 复变函数的可导性与解析性在区域内一致。在某一点不一致, 解析一定可导, 但在某一点可导, 不一定解析。

三种方法:①定义法;②定理一;③定理三。

6. 判断下列命题的真假。若真，请给以证明；若假，请举例说明。

(1) 如果 $f(z)$ 在 $z_0$ 连续, 那末 $f'(z_0)$ 存在;

命题为假。

例如， $f(z) = x + 2yi$ 

(2) 如果 $f'(z_0)$ 存在, 那末 $f(z)$ 在 $z_0$ 解析;

命题为假。

例如， $f(z) = |z|^2$ 在 $z = 0$ 可导，但不解析。

(3) 如果 $z_0$ 是 $f(z)$ 的奇点, 那么 $f(z)$ 在 $z_0$ 不可导;

命题为假。

例如，见上例，不解析的点叫奇点，但可能有导数。

(4) 如果 $z_0$ 是 $f(z)$ 和 $g(z)$ 的一个奇点, 那末 $z_0$ 也是 $f(z) + g(z)$ 和 $f(z) / g(z)$ 的奇点;

命题为假。

例如， $f(z) = \frac{1}{z - 1}, g(z) = \frac{-1}{z - 1}$ 

$z_0 = 1$ 为 $f(z)$ 和 $g(z)$ 的一奇点，但不是 $f(z) + g(z) = 0$ 和 $f(z) / g(z) = -1$ 的奇点。

(5) 如果 $u(x, y)$ 和 $v(x, y)$ 可导（指偏导数存在），那末 $f(z) = u + \mathrm{i}v$ 亦可

$$
\frac {\partial u}{\partial y} = \frac {\partial u}{\partial r} \cdot \frac {\partial r}{\partial y} + \frac {\partial u}{\partial \theta} \cdot \frac {\partial \theta}{\partial y} = \frac {\partial u}{\partial r} \cdot \frac {y}{r} + \frac {\partial u}{\partial \theta} \cdot \frac {x}{r ^ {2}}
$$

$$
\frac {\partial v}{\partial x} = \frac {\partial v}{\partial r} \cdot \frac {\partial r}{\partial x} + \frac {\partial v}{\partial \theta} \cdot \frac {\partial \theta}{\partial x} = \frac {\partial v}{\partial r} \cdot \frac {x}{r} - \frac {\partial v}{\partial \theta} \cdot \frac {y}{r ^ {2}}
$$

由 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}$ 得

$$
\frac {\partial u}{\partial r} \cdot \frac {x}{r} - \frac {\partial u}{\partial \theta} \cdot \frac {y}{r ^ {2}} = \frac {\partial v}{\partial r} \cdot \frac {y}{r} + \frac {\partial v}{\partial \theta} \cdot \frac {x}{r ^ {2}}
$$

即

$$
x \frac {\partial u}{\partial r} - y \frac {\partial v}{\partial r} = \frac {x}{r} \cdot \frac {\partial \theta}{\partial r} + \frac {y}{r} \cdot \frac {\partial u}{\partial \theta}\tag{1}
$$

由 $\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 

$$
\frac {\partial u}{\partial r} \cdot \frac {y}{r} + \frac {\partial u}{\partial \theta} \cdot \frac {x}{r ^ {2}} = - \frac {\partial v}{\partial r} \cdot \frac {x}{r} + \frac {\partial v}{\partial \theta} \cdot \frac {y}{r ^ {2}}
$$

即

$$
y \frac {\partial u}{\partial r} + x \cdot \frac {\partial v}{\partial r} = \frac {y}{r} \cdot \frac {\partial v}{\partial \theta} - \frac {x}{r} \frac {\partial u}{\partial \theta}\tag{2}
$$

仅将 $\frac{\partial u}{\partial r}$ 及 $\frac{\partial v}{\partial r}$ 看做线性方程组中的 $x_{1}, x_{2}$ , 其余看做系数 $a_{11}, a_{12}$ 等, 联立求解(1)(2)得

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \frac {\partial v}{\partial \theta}
$$

$$
\frac {\partial v}{\partial r} = \frac {- 1}{r} \frac {\partial u}{\partial \theta}
$$

10. 证明: 如果函数 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内解析, 并满足下列条件之一, 那末 $f(z)$ 是常数。

(1) $f(z)$ 恒取实值；

(2) $\overline{f(z)}$ 在 $D$ 内解析；

(3) $|f(z)|$ 在 $D$ 内是一个常数； (4) $\arg f(z)$ 在 $D$ 内是一个常数；

(5) $au + bv = c$ , 其中 $a, b$ 与 $c$ 为不全为零的实常数

证明 (1) $f(z)\equiv u(x,y)$ 即 $\pmb {v}(x,y)\equiv 0$ 

于是， $\frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} = 0$ 

$f(z)$ 解析则 $f'(z) = \frac{\partial u}{\partial x} + i\frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} - i\frac{\partial u}{\partial y}$ , 且满足 $C - R$ 方程:

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = 0 \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = 0
$$

$$
\therefore f ^ {\prime} (z) = 0, \quad f (z) \equiv C
$$

(2) $\overline{f(z)}$ 在 $D$ 内解析

题设 $f(z) = u + \mathrm{i}v$ 在 $D$ 内解析，

有

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}\tag{1}
$$

又 $\overline{f(z)} = u - \mathrm{i}v$ 在 $D$ 内解析得

$$
\frac {\partial u}{\partial x} = - \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = \frac {\partial v}{\partial x}\tag{2}
$$

由(1)(2)得

$$
\frac {\partial u}{\partial x} = \frac {\partial u}{\partial y} = \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} = 0
$$

$$
\therefore u \equiv C _ {1}, v = C _ {2}
$$

$$
\therefore f (z) = C _ {1} + \mathrm{i} C _ {2}
$$

(3) $|f(z)|$ 在D内为一常数，

证法一 若 $|f(z)| \equiv C = 0$ 则 $f(z) = 0$ 成立

若 $|f(z)| \equiv C \neq 0$ 则 $f(z) \neq 0$ 

且有

$$
f (z) \cdot \overline {{f (z)}} = C ^ {2}
$$

即

$\overline{f(z)} = \frac{C^2}{f(z)}$ 也解析

于是由(2)知

$$
f (z) \equiv C
$$

证法二 由 $f(z) = u + \mathrm{i}v$ 

得

$$
| f (z) | = \sqrt {u ^ {2} + v ^ {2}} = C \neq 0
$$

上式两边分别对 $x, y$ 求偏导

$$
\frac {2 u \frac {\partial u}{\partial x} + 2 v \frac {\partial v}{\partial x}}{2 \sqrt {u ^ {2} + v ^ {2}}} = 0
$$

$$
\frac {2 u \frac {\partial u}{\partial y} + 2 v \frac {\partial v}{\partial y}}{2 \sqrt {u ^ {2} + v ^ {2}}} = 0
$$

即

$$
\left\{ \begin{array}{l} u \frac {\partial u}{\partial x} + v \frac {\partial v}{\partial x} = 0 \\ u \frac {\partial u}{\partial y} + v \frac {\partial v}{\partial y} = 0 \end{array} \right.
$$

题设 $f(z)$ 在 $D$ 内解析，

则满足 $C - R$ 方程：

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

即

$$
\int u \frac {\partial u}{\partial x} + v \frac {\partial v}{\partial x} = 0\tag{1}
$$

$$
\left\{v \frac {\partial u}{\partial x} - u \frac {\partial v}{\partial x} = 0 \right.\tag{2}
$$

仅将 $\frac{\partial u}{\partial x}, \frac{\partial v}{\partial x}$ 看成线性方程组中的 $x_{1}, x_{2}$ , 其余看成 $a_{11}, a_{12}$ 等系数

系数矩阵： $\left| \begin{array}{cc}u & v\\ v & -u \end{array} \right| = -(u^2 +v^2) = -C^2\neq 0$ 

由克莱姆法则有 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial x} = 0.$ 

即

$$
\frac {\partial u}{\partial y} = \frac {\partial v}{\partial y} = 0 \Rightarrow u \equiv c _ {1}, v \equiv c _ {2} \Rightarrow f (z) \equiv c _ {1} + i c _ {2}
$$

(4) $\arg f(z)$ 在 $D$ 内为一常数  
证明 设 $\arg f(z) = \theta \equiv c$ ，  
则 $\frac{v}{u} = \operatorname{tg}\theta = \operatorname{tgc} = c'$ $v = u \cdot c'$ $\therefore \frac{\partial u}{\partial x} = \frac{\partial v}{\partial y} = c' \frac{\partial u}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x} = -c' \frac{\partial u}{\partial x}$ 即 $\left\{ \begin{array}{l} \frac{\partial u}{\partial x} - c' \frac{\partial u}{\partial y} = 0 \\ c' \frac{\partial u}{\partial x} + \frac{\partial u}{\partial y} = 0 \end{array} \right.$ 系数矩阵 $\left| \begin{array}{cc}1 & -c'\\ c' & 1 \end{array} \right| = 1 + c'^2\neq 0$ 由克莱姆法则知： $\frac{\partial u}{\partial x} = \frac{\partial u}{\partial y} = 0$ ，再由 $C - R$ 方程得 $\frac{\partial v}{\partial x} = \frac{\partial u}{\partial y} = 0$ 于是， $u\equiv c_1,v\equiv c_2$ 即， $f(z) = c_{1} + \mathrm{i}c_{2}$ (5) $au + bv = c$ 

证明 若 $a = 0$ ，则 $bv = c, v$ 为实常数；由 $f(z)$ 解析，满足 $C - R$ 方程，可知 $u$ 可为定常数；于是 $f(z)$ 为常数。

若 $a \neq 0$ ，由 $au + bv = c$ 得 $u = \frac{c - bv}{a}$ 

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = - \frac {b}{a} \frac {\partial v}{\partial x}
$$

$$
\frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - \frac {b}{a} \frac {\partial v}{\partial y}
$$

于是 $\frac{\partial v}{\partial y} = -\left(\frac{b}{a}\right)^2\frac{\partial v}{\partial y}$ 

即 $\left[\left(\frac{b}{a}\right)^2 + 1\right]\frac{\partial v}{\partial y} = 0$ 

$$
\Rightarrow \frac {\partial v}{\partial y} = 0 \Rightarrow \frac {\partial u}{\partial x} = \frac {\partial u}{\partial y} = \frac {\partial v}{\partial y} = \frac {\partial v}{\partial x} = 0
$$

$$
\therefore u \equiv c _ {1}, v = c _ {2}
$$

$$
\therefore f (z) = c _ {1} + \mathrm{i} c _ {2}
$$

11. 下列关系是否正确？

(1) $\overline{\mathbf{e}^x} = \overline{\mathbf{e}^x}$ ; 

(2) $\overline{\cos z} = \cos \overline{z}$ 

(3) $\overline{\sin z} = \sin \overline{z}$ 

解 (1) $\overline{\mathrm{e}^z} = \mathrm{e}^{\overline{z}}$ 正确。因为：

$$
\mathrm{e} ^ {x} = \mathrm{e} ^ {x + \mathrm{i} y} = \mathrm{e} ^ {x} \mathrm{e} ^ {\mathrm{i} y} = \mathrm{e} ^ {x} (\cos y + \mathrm{i} \sin y)
$$

$$
\overline {{{e ^ {x}}}} = e ^ {x} (\cos y - i \sin y)
$$

$$
\begin{array}{r l} \mathrm{e} ^ {\overline {{x}}} & = \mathrm{e} ^ {\overline {{x + \mathrm{i} y}}} = \mathrm{e} ^ {x - \mathrm{i} y} = \mathrm{e} ^ {x} \cdot \mathrm{e} ^ {- \mathrm{i} y} \\ & = \mathrm{e} ^ {x} [ \cos (- y) + \mathrm{i} \sin (- y) ] \\ & = \mathrm{e} ^ {x} (\cos y - \mathrm{i} \sin y) \end{array}
$$

$\overline{\mathrm{e}^z} = \mathrm{e}^{\overline{z}} = \mathrm{e}^x (\cos y - \mathrm{i}\sin y)$ 

(2) $\overline{\cos z} = \cos \overline{z}$ 正确。因为：

$$
\cos z = \cos (x + i y) = \cos x \cdot c h y - i \sin x \operatorname{sh} y
$$

$$
\cos \overline {{z}} = \cos (\overline {{x + i y}}) = \cos (x - i y) = \cos x \mathrm{sh} y + \mathrm{i} \sin x \mathrm{sh} y
$$

$$
\overline {{\cos z}} = \cos \bar {z} = \cos x \mathrm{sh} y + \mathrm{i} \sin x \mathrm{sh} y
$$

(3) $\overline{\sin z} = \sin \overline{z}$ 正确。因为： $\overline{\sin z} = \overline{\sin (x + iy)} = \overline{\sin x \operatorname{ch} y + \operatorname{icos} x \operatorname{sh} y}$ $= \sin x \operatorname{ch} y - \operatorname{icos} x \operatorname{sh} y$ $\sin \overline{z} = \sin (\overline{x + iy}) \doteq \sin (x - iy)$ $= \sin x \operatorname{ch} (-y) + \operatorname{icos} x \operatorname{sh} (-y)$ $= \sin x \operatorname{ch} y - \operatorname{icos} x \operatorname{sh} y$ 

$\overline{\sin z} = \sin \overline{z} = \sin x\mathrm{ch}y - \mathrm{icosxsh}y$ 

12. 找出下列方程的全部解：

(1) $\sin z = 0$ ; (2) $\cos z = 0$ ; 

(3) $1 + \mathrm{e}^{x} = 0$ ; 

(4) $\sin z + \cos z = 0$ 

解 (1) $\sin z = 0$ 

即

$$
\sin x = \sin (x + \mathrm{i} y) = \sin x \mathrm{ch} y + \mathrm{i} \cos x \mathrm{sh} y = 0
$$

$$
\left\{ \begin{array}{l} \sin x \operatorname{ch} y = 0 \\ \cos x \operatorname{sh} y = 0 \end{array} \right.\tag{1}
$$

(2) 

$\because \mathrm{ch}y \neq 0$ 由(1)式：

得 $\sin x = 0 \Rightarrow x = k\pi$ $(k = 0, \pm 1, \pm 2\cdots)$ 

代入(2)式得

$$
\cos k \pi \mathrm{sh} y = 0
$$

$$
\because \cos k \pi = \pm 1 \neq 0 (k = 0, \pm 1 \dots)
$$

$$
\therefore \mathrm{sh} y = 0 \Rightarrow y = 0
$$

$$
\therefore z _ {k} = x + \mathrm{i} y = k \pi , (k = 0, \pm 1, \pm 2 \dots)
$$

(2) $\cos z = 0$ 

设 $z = x + \mathrm{i}y$ ，则

$$
\begin{array}{r l} \cos (x + \mathrm{i} y) & = \cos x \mathrm{ch} y - \mathrm{i} \sin x \mathrm{sh} y = 0 \\ & \left\{ \begin{array}{l} \cos x \mathrm{ch} y = 0 \\ \sin x \mathrm{sh} y = 0 \end{array} \right. \end{array}\tag{1}
$$

(2) 

$\because \mathrm{ch}y \neq 0$ ，由(1)式得

$$
\cos x = 0 \Rightarrow x = k \pi + \frac {\pi}{2}, (k = 0, \pm 1, \pm 2 \dots)
$$

代入(2)式得

$$
\sin (k \pi + \frac {\pi}{2}) \mathrm{sh} y = 0
$$

$$
\because \sin (k \pi + \frac {\pi}{2}) = \pm 1 \neq 0, (k = 0, \pm 1, \pm 2 \dots)
$$

$$
\therefore z _ {k} = x + \mathrm{i} y = k \pi + \frac {\pi}{2} (k = 0, \pm 1, \pm 2 \dots)
$$

$$
(3) 1 + \mathrm{e} ^ {z} = 0
$$

$$
\because 1 + e ^ {x} = 0 \Rightarrow e ^ {z} = - 1
$$

$$
\begin{array}{r l} \therefore z _ {k} & = \mathrm{Ln} (- 1) = \ln 1 + \mathrm{i} [ \arg (- 1) + 2 k \pi ] = \mathrm{i} (\pi + 2 k \pi) \\ & = (2 k + 1) \pi \mathrm{i} (k = 0, \pm 1, \pm 2 \dots) \end{array}
$$

$$
\begin{array}{r l} \cos z & = - \sin z \Rightarrow \operatorname{tg} z = - 1 \\ z _ {k} & = \operatorname{Arctg} (- 1) = - \frac {\mathrm{i}}{2} \ln \frac {1 - \mathrm{i}}{1 + \mathrm{i}} \\ & = - \frac {\mathrm{i}}{2} [ \ln (1 - \mathrm{i}) - \ln (1 + \mathrm{i}) ] \\ & = - \frac {\mathrm{i}}{2} [ (\ln 2 - \frac {\pi}{4} \mathrm{i}) - (\ln 2 + \frac {\pi}{4} \mathrm{i}) + 2 k \pi \mathrm{i} ] \end{array}
$$

$$
= - \frac {\pi}{4} + k \pi (k = 0, \pm 1, \pm 2 \dots)
$$

13. 证明：

$$
\begin{array}{r l} \cos (z _ {1} + z _ {2}) & = \cos z _ {1} \cos z _ {2} - \sin z _ {1} \sin z _ {2}; \\ \sin (z _ {1} + z _ {2}) & = \sin z _ {1} \cos z _ {2} + \cos z _ {1} \sin z _ {2}; \end{array} \tag {1}
$$

(2) $\sin^2 z + \cos^2 z = 1$ ; 

(3) $\sin 2z = 2\sin z\cos z;$ 

(4) $\operatorname{tg} 2z = \frac{2\operatorname{tg} z}{1 - \operatorname{tg}^2 z}$ ; 

(5) $\sin \left(\frac{\pi}{2} - z\right) = \cos z, \cos (z + \pi) = -\cos z;$ 

(6) $|\cos z|^2 = \cos^2 x + \sin^2 y, |\sin z|^2 = \sin^2 x + \sin^2 y$ 

证明

$$
\begin{array}{r l} & \text {(1)} \cos z _ {1} \cos z _ {2} - \sin z _ {1} \sin z _ {2} \\ & = \frac {\mathrm{e} ^ {\mathrm{i} x _ {1}} + \mathrm{e} ^ {- \mathrm{i} x _ {1}}}{2} \cdot \frac {\mathrm{e} ^ {\mathrm{i} x _ {2}} + \mathrm{e} ^ {- \mathrm{i} x _ {2}}}{2} - \frac {\mathrm{e} ^ {\mathrm{i} x _ {1}} - \mathrm{e} ^ {- \mathrm{i} x _ {1}}}{2 \mathrm{i}} \cdot \frac {\mathrm{e} ^ {\mathrm{i} x _ {2}} - \mathrm{e} ^ {- \mathrm{i} x _ {2}}}{2 \mathrm{i}} \\ & = \frac {\mathrm{e} ^ {\mathrm{i} (x _ {1} + x _ {2})} + \mathrm{e} ^ {- \mathrm{i} (x _ {1} + x _ {2})}}{2} \end{array}
$$

$$
\cos \left(z _ {1} + z _ {2}\right) = \frac {\mathrm{e} ^ {\mathrm{i} \left(z _ {1} + z _ {2}\right)} + \mathrm{e} ^ {- \mathrm{i} \left(z _ {1} + z _ {2}\right)}}{2}
$$

$$
\therefore \cos (z _ {1} + z _ {2}) = \cos z _ {1} \cos z _ {2} - \sin z _ {2} \sin z _ {2}
$$

同理

$$
\sin \left(z _ {1} + z _ {2}\right) = \sin z _ {1} \cos z _ {2} + \cos z _ {1} \sin z _ {2}
$$

(2) 左边 $= \left(\frac{\mathrm{e}^{\mathrm{i}x} - \mathrm{e}^{-\mathrm{i}x}}{2\mathrm{i}}\right)^2 + \left(\frac{\mathrm{e}^{\mathrm{i}x} + \mathrm{e}^{-\mathrm{i}x}}{2}\right)^2 = 1 =$ 右边

(3) 证法一

$$
\begin{array}{r l} \text {右边} & = 2 \cdot \frac {\mathrm{e} ^ {\mathrm{i} z} - \mathrm{e} ^ {- \mathrm{i} z}}{2 \mathrm{i}} \cdot \frac {\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}}{2} \\ & = \frac {\mathrm{e} ^ {\mathrm{i} 2 z} - \mathrm{e} ^ {- 2 z i}}{2 \mathrm{i}} = \sin 2 z = \text {左边} \end{array}
$$

证法二 在 $(1)\sin (z_{1} + z_{2}) = \sin z_{1}\cos z_{2} + \cos z_{1}\sin z_{2}$ 中令 $z_{1} = z_{2} = z$ 可得(2).

$$
\begin{array}{r l} (4) \text {右边} & = \frac {2 \sin z / \cos z}{1 - \sin^ {2} z / \cos^ {2} z} = \frac {2 \sin z \cdot \cos z}{\cos^ {2} z - \sin^ {2} z} \\ & = \frac {2 \left(\frac {\mathrm{e} ^ {\mathrm{i} x} - \mathrm{e} ^ {- \mathrm{i} x}}{2 \mathrm{i}}\right) \cdot \left(\frac {\mathrm{e} ^ {\mathrm{i} x} + \mathrm{e} ^ {- \mathrm{i} x}}{2}\right)}{\left(\frac {\mathrm{e} ^ {\mathrm{i} x} + \mathrm{e} ^ {- \mathrm{i} x}}{2}\right) ^ {2} - \left(\frac {\mathrm{e} ^ {\mathrm{i} x} - \mathrm{e} ^ {\mathrm{i} x}}{2 \mathrm{i}}\right) ^ {2}} \\ & = \frac {\overline {{\mathrm{e} ^ {2 \mathrm{i} x} - \mathrm{e} ^ {- 2 \mathrm{i} x}}}}{\frac {2 \mathrm{i}}{\mathrm{e} ^ {\mathrm{i} 2 x} + \mathrm{e} ^ {- 2 \mathrm{i} x}}} = \frac {\sin 2 z}{\cos 2 z} = \operatorname{tg} 2 z = \text {左边} \end{array}
$$

$$
\begin{array}{r l} {(5) \text {左边} = \sin {\frac {\pi}{2}} \cos (- z) + \cos {\frac {\pi}{2}} \sin (- z)} \\ & {= \cos z = \text {右边}} \end{array}
$$

$$
\begin{array}{r l} (6) | \cos z | ^ {2} & = | \cos x \mathrm{ch} y + \mathrm{i} \sin x \mathrm{sh} y | ^ {2} \\ & = (\cos x \mathrm{ch} y) ^ {2} + (\sin x \mathrm{sh} y) ^ {2} \\ & = \cos^ {2} x \mathrm{ch} ^ {2} y + \sin^ {2} x \mathrm{sh} ^ {2} y \\ & = \cos^ {2} x (1 + \mathrm{sh} ^ {2} y) + (1 - \cos^ {2} x) \mathrm{sh} ^ {2} y \\ & = \cos^ {2} x + \mathrm{sh} ^ {2} y \\ & | \sin z | ^ {2} = \sin^ {2} x + \mathrm{sh} ^ {2} y \end{array}
$$

同理

14. 说明：

(1) 当 $y \to \infty$ 时, $|\sin(x + iy)|$ 和 $|\cos(x + iy)|$ 趋于无穷大;

(2) 当 $t$ 为复数时, $|\sin t| \leqslant 1$ 和 $|\cos t| \leqslant 1$ 不成立

$$
\begin{array}{r l} \cos (x + \mathrm{i} y) & = \cos x \mathrm{ch} y - \mathrm{i} \sin x \mathrm{sh} y \\ | \cos (x + \mathrm{i} y) | & = \sqrt {\cos^ {2} x \mathrm{ch} ^ {2} y + \sin^ {2} x \mathrm{sh} ^ {2} y} \\ & = \sqrt {(1 - \sin^ {2} x) (1 + \mathrm{sh} ^ {2} y) + \sin^ {2} x \mathrm{sh} ^ {2} y} \\ & = \sqrt {\cos^ {2} x + \mathrm{sh} ^ {2} y} \geqslant | \mathrm{sh} y | \end{array}
$$

shy 为奇函数, 只须证: y > 0 时, shy > y, 则有 $|shy| > |y|$ , 从而得

即得

$$
\begin{array}{r l} & {| \cos (x + \mathrm{i} y) | > | y |} \\ & {y \to \infty \text {时}, | \cos (x + \mathrm{i} y) | \to \infty} \end{array}
$$

下证: y > 0 时, shy > y

而这是个高等数学问题。

$$
\begin{array}{r l} & {\text {令} f (y) = \mathrm{sh} y - y, f ^ {\prime} (y) = \mathrm{ch} y - 1 > 0} \\ & {\therefore f (y) \uparrow (\text {当} y > 0 \text {时})} \end{array}
$$

而

$$
f (0) = \mathrm{sh} 0 - 0 = 0
$$

$$
\therefore f (y) > f (0) = 0
$$

即

$$
\mathrm{sh} y > y \quad (\text {当} y > 0 \text {时})
$$

关于 $|\sin (x + iy)|$ 为无穷大（当 $y\to \infty$ ），也可类似证明。

(2) 当 $t$ 为复数时, $|\sin t| \leqslant 1$ 和 $|\cos t| \leqslant 1$ 不成立, 以 $\cos z$ 为例

: 

$$
\begin{array}{r l} \cos z | _ {z = i} & = \frac {\mathrm{e} ^ {i \cdot i} + \mathrm{e} ^ {- i \cdot i}}{2} = \frac {\mathrm{e} ^ {- 1} + \mathrm{e}}{2} \approx 1. 5 4 7 1 \\ & | \cos z | _ {z = i} > 1 \end{array}
$$

15. 求 $\operatorname{Ln}(-\mathrm{i}), \operatorname{Ln}(-3 + 4\mathrm{i})$ 和它们的主值。

解

$$
\begin{array}{r l} \mathrm{Ln} (- \mathrm{i}) & = \ln | - \mathrm{i} | + \mathrm{iarg} (- \mathrm{i}) + \mathrm{i} (2 k \pi) \\ & = 0 - \frac {\pi}{2} \mathrm{i} + 2 k \pi \mathrm{i} \\ & = (2 k - \frac {1}{2}) \pi \mathrm{i} \quad (k = 0, \pm 1, \pm 2, \dots) \end{array}
$$

∴ 主值为： $-\frac{\pi}{2}i$ 

$$
\begin{array}{r l} \mathrm{Ln} (- 3 + 4 \mathrm{i}) & = \ln | - 3 + 4 \mathrm{i} | + \mathrm{iArg} (- 3 + 4 \mathrm{i}) \\ & = \ln 5 + \mathrm{iarctg} (- \frac {4}{3}) + 2 k \pi \mathrm{i} \\ & = \ln 5 + \mathrm{i} (\pi - \mathrm{arctg} \frac {4}{3}) + 2 k \pi \mathrm{i} \\ & (k = 0, \pm 1, \pm 2, \dots) \end{array}
$$

∴ 主值为: $\ln5 + i(\pi - \arctg \frac{4}{3})$ 。

16. 证明对数的下列性质：

(1) $\mathrm{Ln}(z_1z_2) = \mathrm{Ln}z_1 + \mathrm{Ln}z_2$ ; 

$$
\mathrm{Ln} \left(\frac {z _ {1}}{z _ {2}}\right) = \mathrm{Ln} z _ {1} - \mathrm{Ln} z _ {2} \tag {2}
$$

证明

$$
\begin{array}{r l} \ln (z _ {1} z _ {2}) & = \ln | z _ {1} z _ {2} | + \mathrm{iarg} (z _ {1} ^ {\prime}, z _ {2}) + 2 k \pi \mathrm{i} \\ & = \ln | z _ {1} | + \ln | z _ {2} | + \mathrm{iarg} z _ {1} + 2 l \pi \mathrm{i} + \mathrm{iarg} z _ {2} + 2 m \pi \mathrm{i} \\ & = \mathrm{Ln} z _ {1} + \mathrm{Ln} z _ {2} \end{array} \tag {1}
$$

$$
\begin{array}{r l} \ln \left(\frac {z _ {1}}{z _ {2}}\right) & = \ln \left| \frac {z _ {1}}{z _ {2}} \right| + \mathrm{iarg} \left(\frac {z _ {1}}{z _ {2}}\right) + 2 k ^ {\prime} \pi \mathrm{i} \\ & = \ln | z _ {1} | - \ln | z _ {2} | + \mathrm{iarg} z _ {1} - \mathrm{iarg} z _ {2} + 2 k \pi \mathrm{i} \\ & = \mathrm{Ln} z _ {1} - \mathrm{Ln} z _ {2} \end{array} \tag {2}
$$

等式成立。

17. 说明下列等式是否正确：

$$
\mathrm{Ln} z ^ {2} = 2 \mathrm{Ln} z;
$$

(2) $\mathrm{Ln}\cdot \sqrt{z} = \frac{1}{2}\mathrm{Ln}z$ 

解 (1) 不正确。因为：

由

$$
\begin{array}{r l} & z = r \mathrm{e} ^ {\mathrm{i} \theta}, z ^ {2} = r ^ {2} \mathrm{e} ^ {\mathrm{i} 2 \theta} \\ & \mathrm{Ln} z ^ {2} = \ln | z ^ {2} | + \mathrm{i} (2 \theta + 2 k \pi) \\ & \quad = 2 \ln | z | + \mathrm{i} (2 \theta + 2 k \pi) (k = 0, \pm 1, \pm 2, \dots) \\ & \mathrm{Ln} z = \ln | z | + \mathrm{i} (\theta + 2 k \pi) \end{array}\tag{1}
$$

$$
2 \mathrm{Ln} z = 2 \ln | z | + \mathrm{i} (2 \theta + 4 k \pi) (k = 0, \pm 1, \pm 2, \dots)\tag{2}
$$

比较(1)式与(2)式发现：

(1) 式的值比(2)式的值要多一些。

(2) 不正确。因为

$$
\begin{array}{r l} \mathrm{Ln} \sqrt {z} & = \ln | \sqrt {z} | + \mathrm{i} (\arg \sqrt {z} + 2 k \pi) \\ & = \frac {1}{2} \ln | z | + \mathrm{i} (\frac {\theta}{2} + 2 k \pi) \\ & (k = 0, \pm 1, \pm 2, \dots) \end{array}\tag{1}
$$

$$
\begin{array}{r l} \frac {1}{2} \mathrm{Ln} z & = \frac {1}{2} \ln | z | + \frac {1}{2} \mathrm{i} (\theta + 2 k \pi) \\ & = \frac {1}{2} \ln | z | + \mathrm{i} (\frac {\theta}{2} + k \pi) \\ & (k = 0, \pm 1, \pm 2, \dots) \end{array}\tag{2}
$$

(2) 式比(1)式取值要多一些。

18. 求 $e^{1 - i\frac{\pi}{2}}$ , $\exp[(1 + i\pi)/4]$ , $3^i$ 和 $(1 + i)^i$ 的值。

解 (1) $\mathrm{e}^{1 - \mathrm{i}\frac{\pi}{2}} = \mathrm{e}\cdot \mathrm{e}^{-\mathrm{i}\frac{\pi}{2}} = \mathrm{e}\left[\cos \left(-\frac{\pi}{2}\right) + \mathrm{i}\sin \left(-\frac{\pi}{2}\right)\right] = -\mathrm{i}\mathrm{e}$ 

(2) $\exp [(1 + \mathrm{i}\pi) / 4]$ $\because \exp (x + \mathrm{i}y) = \mathrm{e}^{x}(\cos y + \mathrm{i}\sin y)$ $\therefore \exp [(1 + \mathrm{i}\pi) / 4] = \exp \left(\frac{1}{4} +\frac{\pi}{4}\mathrm{i}\right)$ $= \mathrm{e}^{\frac{1}{4}}\left(\cos \frac{\pi}{4} +\mathrm{i}\sin \frac{\pi}{4}\right)$ $= \mathrm{e}^{\frac{1}{4}}\left(\frac{\sqrt{2}}{2} +\mathrm{i}\frac{\sqrt{2}}{2}\right)$ $= \frac{\sqrt{2}}{2}\mathrm{e}^{\frac{1}{4}}(1 + \mathrm{i})$ 

(3) $3^{i}=e^{iLn3}$ , 

面

$$
\mathrm{Ln} 3 = \ln | 3 | + \mathrm{i} [ \arg (3) + 2 k \pi ] = \ln 3 + 2 k \pi \mathrm{i}
$$

$$
\begin{array}{r l} \therefore & 3 ^ {i} = e ^ {i [ \ln 3 + 2 k \pi i ]} = e ^ {i \ln 3 - 2 k \pi} \\ & = e ^ {- 2 k \pi} e ^ {i \ln 3} = e ^ {- 2 k \pi} (\cos \ln 3 + i \sin \ln 3) \end{array}
$$

$$
\begin{array}{r l} (4) (1 + \mathrm{i}) ^ {\mathrm{i}} & = \mathrm{e} ^ {\mathrm{i} \ln (1 + \mathrm{i})} = \mathrm{e} ^ {\mathrm{i} (\ln | 1 + \mathrm{i} | + \mathrm{i} [ \arg (1 + \mathrm{i}) + 2 k \pi ])} \\ & = \mathrm{e} ^ {\mathrm{i} (\ln \sqrt {2} + \mathrm{i} \frac {\pi}{4} + \mathrm{i} 2 k \pi)} = \mathrm{e} ^ {\mathrm{i} \ln \sqrt {2} + \mathrm{i} ^ {2} (\frac {\pi}{4} + 2 k \pi)} \\ & = \mathrm{e} ^ {\mathrm{i} \ln \sqrt {2} - (\frac {\pi}{4} + 2 k \pi)} = \mathrm{e} ^ {- (\frac {\pi}{4} + 2 k \pi)} \cdot \mathrm{e} ^ {\mathrm{i} \ln \sqrt {2}} \\ & = \mathrm{e} ^ {- (\frac {\pi}{4} + 2 k \pi)} (\cos \frac {\ln 2}{2} + \mathrm{i} \sin \frac {\ln 2}{2}) \end{array}
$$

19. 证明: $(z^{a})' = az^{a-1}$ , 其中 $a$ 为实数。

证明 $(z^{a})^{\prime} = (\mathrm{e}^{a\mathrm{Ln}z})^{\prime} = \mathrm{e}^{a\mathrm{Ln}z}\frac{\mathrm{d}}{\mathrm{d}z} (a\mathrm{Ln}z)$ $= z^{a}\cdot a\cdot \frac{1}{z} = az^{a - 1}$ 

20. 证明：

(1) $\mathrm{ch}^2 z - \mathrm{sh}^2 z = 1$ ; 

(2) $\mathrm{sh}^2 z + \mathrm{ch}^2 z = \mathrm{ch}2z;$ 

$$
\begin{array}{r l} & (3) \mathrm{sh} (z _ {1} + z _ {2}) = \mathrm{sh} z _ {1} \mathrm{ch} z _ {2} + \mathrm{ch} z _ {1} \mathrm{sh} z _ {2}, \\ & \quad \mathrm{ch} (z _ {1} + z _ {2}) = \mathrm{ch} z _ {1} \mathrm{ch} z _ {2} + \mathrm{sh} z _ {1} \mathrm{sh} z _ {2} \end{array}
$$

证明

$$
\begin{array}{r l} (1) \mathrm{ch} ^ {2} z - \mathrm{sh} ^ {2} z & = \left(\frac {\mathrm{e} ^ {- z} + \mathrm{e} ^ {z}}{2}\right) ^ {2} - \left(\frac {\mathrm{e} ^ {- z} - \mathrm{e} ^ {z}}{2}\right) ^ {2} \\ & = \frac {\mathrm{e} ^ {- 2 z} + \mathrm{e} ^ {2 z} + 2}{4} - \frac {\mathrm{e} ^ {- 2 z} + \mathrm{e} ^ {2 z} - 2}{4} = 1 \end{array}
$$

$$
\begin{array}{r l} \text {(2)} \mathrm{sh} ^ {2} z + \mathrm{ch} ^ {2} z & = \left(\frac {\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}}{2}\right) ^ {2} + \left(\frac {\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}}{2}\right) ^ {2} \\ & = \frac {\mathrm{e} ^ {2 z} + \mathrm{e} ^ {- 2 z} - 2}{4} + \frac {\mathrm{e} ^ {2 z} + \mathrm{e} ^ {- 2 z} + 2}{4} \\ & = \frac {\mathrm{e} ^ {2 z} + \mathrm{e} ^ {- 2 z}}{2} \\ & = \mathrm{ch} 2 z \end{array}
$$

$$
\begin{array}{r l} \text {(3)} \mathrm{sh} z _ {1} \mathrm{ch} z _ {2} + \mathrm{ch} z _ {1} \mathrm{sh} z _ {2} & = \frac {\mathrm{e} ^ {z _ {1}} - \mathrm{e} ^ {- z _ {1}}}{2} \frac {\mathrm{e} ^ {z _ {2}} + \mathrm{e} ^ {- z _ {2}}}{2} + \frac {\mathrm{e} ^ {z _ {1}} + \mathrm{e} ^ {- z _ {1}}}{2} \cdot \frac {\mathrm{e} ^ {z _ {2}} - \mathrm{e} ^ {- z _ {2}}}{2} \\ & = \frac {2 \mathrm{e} ^ {z _ {1}} \mathrm{e} ^ {z _ {2}} - 2 \mathrm{e} ^ {- (z _ {1} + z _ {2})}}{4} \\ & = \frac {\mathrm{e} ^ {z _ {1} + z _ {2}} - \mathrm{e} ^ {- (z _ {1} + z _ {2})}}{2} = \mathrm{sh} (z _ {1} + z _ {2}) \end{array}
$$

$$
\begin{array}{r l} \mathrm{ch} z _ {1} \mathrm{ch} z _ {2} + \mathrm{sh} z _ {1} \mathrm{sh} z _ {2} & = \frac {\mathrm{e} ^ {z _ {1}} + \mathrm{e} ^ {- z _ {1}}}{2} \cdot \frac {\mathrm{e} ^ {z _ {2}} + \mathrm{e} ^ {- z _ {2}}}{2} + \frac {\mathrm{e} ^ {z _ {1}} - \mathrm{e} ^ {- z _ {1}}}{2} \cdot \frac {\mathrm{e} ^ {z _ {2}} - \mathrm{e} ^ {- z _ {2}}}{2} \\ & = \frac {\mathrm{e} ^ {z _ {1} + z _ {2}} + \mathrm{e} ^ {- (z _ {1} + z _ {2})}}{2} \\ & = \mathrm{ch} (z _ {1} + z _ {2}) \end{array}
$$

21. 解下列方程：

(1) $\mathrm{sh}z = 0$ ; 

(2) $\operatorname{ch} z = 0$ ; 

(3) $\mathrm{sh}z = \mathrm{i}$ 

解 (1) $\because \mathrm{sh}z = \frac{1}{i}\sin i z = -i\sin i z$ 

$\therefore \mathrm{sh}z = 0$ 即 $\sin i z = 0$ 

由

$$
\begin{array}{r l} \sin i z & = \sin [ i (x + i y) ] = \sin (- y + i x) \\ & = \sin (- y) \mathrm{ch} x + \mathrm{i} \cos y \mathrm{sh} x = 0 \end{array}
$$

$$
\Rightarrow \left\{ \begin{array}{l} \sin (- y) \mathrm{ch} x = 0 \\ \cos y \mathrm{sh} x = 0 \end{array} \right.\tag{1}
$$

(2) 

由(1) $\operatorname{ch}x\neq0\Rightarrow\sin y=0\Rightarrow y=k\pi(k=0,\pm1,\cdots)$ 代入

(2) $\cos (k\pi)\mathrm{sh}x = 0, (\pm 1)\mathrm{sh}x = 0$ 

$\Rightarrow \mathrm{sh}x = 0 \Rightarrow x = 0$ 

$$
\therefore z _ {k} = x + \mathrm{i} y = 0 + \mathrm{i} k \pi = k \pi \mathrm{i} \quad k = 0, \pm 1, \dots
$$

(2) $\because \mathrm{ch}z = \cos (\mathrm{i}z) = 0$ 

而

$$
\begin{array}{r l} \cos (\mathrm{i} z) & = \cos [ \mathrm{i} (x + \mathrm{i} y) ] \\ & = \cos (- y + \mathrm{i} x) = \cos (- y) \mathrm{ch} x - \mathrm{i} \sin (- y) \mathrm{sh} x \\ & = \cos y \mathrm{ch} x + \mathrm{i} \sin y \mathrm{sh} x = 0 \\ & \Rightarrow \left\{ \begin{array}{l l} \mathrm{ch} x \cos y = 0 \\ \sin y \mathrm{sh} x = 0 \end{array} \right. \end{array} \tag {2}\tag{1}
$$

(2) 

$\because \mathrm{ch}x \neq 0$ ，由(1)式 $\Rightarrow \cos y = 0$ 

$$
\Rightarrow y = k \pi + \frac {\pi}{2}, k = 0, \pm 1, \dots
$$

代入(2)，得 $\sin\left(k\pi+\frac{\pi}{2}\right)\mathrm{sh}x=0$ $\Rightarrow(\pm1)\mathrm{sh}x=0\Rightarrow\mathrm{sh}x=0\Rightarrow x=0$ $\therefore z_{k}=x+iy=0+i\left(\frac{\pi}{2}+k\pi\right)$ $=i\frac{\pi+2k\pi}{2}$ $=\frac{2k+1}{2}\pi i$ $(k=0,\pm1,\cdots)$ 

(3) 由(1)的推导过程知 $\mathrm{sh}z = -\mathrm{i}\sin \mathrm{i}z$ $= (-\mathrm{i})(-\sin \mathrm{ych}x + \mathrm{i}\cos \mathrm{ysh}x)$ $= \mathrm{i}$ 

$$
\Rightarrow \left\{ \begin{array}{l} \sin y \operatorname{ch} x = 1 \\ \cos y \operatorname{sh} x = 0 \end{array} \right.\tag{1}
$$

(2) 

由(2)式,若 $\operatorname{sh}x = 0$ , 得 $\frac{e^{-x} - e^{x}}{2} = 0 \Rightarrow x = 0$ 

将 $x = 0$ 代入(1)得 $1 \cdot \sin y = 1 \Rightarrow y = 2k\pi + \frac{\pi}{2}$ 

若 $\cos y = 0$ 得 $y = k\pi + \frac{\pi}{2}$ , 代入(1)得

$$
\sin (k \pi + \frac {\pi}{2}) \mathrm{ch} x = 1
$$

$$
\therefore \operatorname{ch} x = \pm 1
$$

又 $\because \mathrm{ch}x > 0$ 恒成立，舍去 $\mathrm{ch}x = -1$ 

$$
\therefore \mathrm{ch} x = 1 \quad \therefore x = 0, y = 2 k \pi + \frac {\pi}{2}
$$

$$
\therefore z _ {k} = x + \mathrm{i} y = (2 k \pi + \frac {\pi}{2}) \mathrm{i} (k = 0, \pm 1, \pm 2 \dots)
$$

22. 证明：(2.3.19) 与 (2.3.20)。

证明

$$
\operatorname{chi} y = \frac {\mathrm{e} ^ {\mathrm{i} y} + \mathrm{e} ^ {- \mathrm{i} y}}{2} = \frac {\cos y + \mathrm{i} \sin y + \cos y - \mathrm{i} \sin y}{2} = \cos y
$$

$$
\mathrm{shi} y = \frac {\mathrm{e} ^ {\mathrm{i} y} - \mathrm{e} ^ {- \mathrm{i} y}}{2} = \frac {\cos y + \mathrm{i} \sin y - \cos y + \mathrm{i} \sin y}{2} = \mathrm{i} \sin y
$$

即: $\dot{chi}y = \cos y, \dot{shi}y = \mathrm{i} \sin y$ (2.3.19)

$$
\begin{array}{r l} \mathrm{ch} (x + \mathrm{i} y) & = \cos (\mathrm{x} + \mathrm{i} y) = \cos (- \mathrm{y} + \mathrm{i} x) \\ & = \cos (- \mathrm{y}) \cos \mathrm{i} x - \sin (- \mathrm{y}) \sin \mathrm{i} x \\ & = \cos \mathrm{ych} x + \sin \mathrm{ysh} x \end{array}
$$

$$
\begin{array}{r l} \mathrm{sh} (x + \mathrm{i} y) & = \mathrm{isin} [ (x + \mathrm{i} y) (- \mathrm{i}) ] = \mathrm{isin} (y - \mathrm{i} x) \\ & = \mathrm{isinycosix} - \mathrm{icosysinix} \\ & = \mathrm{shxcosy} + \mathrm{ichxsiny} (2, 3, 2 0) \text {得证。} \end{array}
$$

23. 证明: shz 的反函数 Arshz = Ln(z + $\sqrt{z^2 + 1}$ )。

证明 $\because z = \mathrm{sh}w = \mathrm{i}\sin (-\mathrm{i}w)$ 

$$
\begin{array}{r l} \therefore - \mathrm{i} w & = \arcsin (- \mathrm{i} z) \\ w & = \mathrm{i} \arcsin (- \mathrm{i} z) \\ & = \mathrm{i} \left[ - \mathrm{i} \ln (\mathrm{i} \cdot (- \mathrm{i} z) + \sqrt {1 - (- \mathrm{i} z) ^ {2}}) \right] \\ & = \mathrm{Ln} (z + \sqrt {z ^ {2} + 1}) \end{array}
$$

*24. 已知平面流速场的复势 $f(z)$ 为
(1) $(z + i)^{2}$ ; (2) $z^{3}$ ; (3) $\frac{1}{z^{2} + 1}$ 求流动的速度以及流线和等势线的方程。

解 (1) $f(z) = (z + \mathrm{i})^2 = (x + y\mathrm{i} + \mathrm{i})^2$ $= x^{2} - (y + 1)^{2} + 2x(y + 1)\mathrm{i}$ 

$$
f ^ {\prime} (z) = 2 (z + \mathrm{i}) v = \overline {{{f ^ {\prime} (z)}}} = 2 (\bar {z} - \mathrm{i}) = 2 x - 2 (y + 1) \mathrm{i}
$$

流函数 $\Psi (x,y) = 2x(y + 1)$ 

流线方程 $x(y + 1) = c_{1}$ 即 $y = \frac{c_1}{x} - 1$ 

势函数 $\varphi (x,y) = x^{2} - (y + 1)^{2}$ 

等势线方程 $x^{2} - (y + 1)^{2} = c_{2}$ 

$$
\begin{array}{r l} f (z) & = x ^ {3} = (x + y \mathrm{i}) ^ {3} = (x ^ {2} - y ^ {2} + 2 x y \mathrm{i}) (x + y \mathrm{i}) \\ & = x ^ {3} - 3 x y ^ {2} + \mathrm{i} (3 x ^ {2} y - y ^ {3}) \end{array} \tag {2}
$$

$$
f ^ {\prime} (z) = 3 z ^ {2} = 3 \left(x ^ {2} - y ^ {2} + 2 x y i\right)
$$

$$
v = \overline {{{f ^ {\prime} (z)}}} = 3 \bar {z} ^ {2} = 3 (x ^ {2} - y ^ {2} - 2 x y i)
$$

流函数 $\Psi (x,y) = 3x^{2}y - y^{3}$ 

流线方程 $(3x^{2} - y^{2})y = c_{1}$ 

势函数 $\varphi (x,y) = x(x^{2} - 3y^{2})$ 

等势线方程 $x(x^{2} - 3y^{2}) = c_{2}$ 

$$
f (z) = \frac {1}{z ^ {2} + 1} = \frac {x ^ {2} - y ^ {2} - 2 x y i}{(x ^ {2} - y ^ {2} + 1) ^ {2} + 4 x ^ {2} y ^ {2}} \tag {3}
$$

$$
f ^ {\prime} (z) = - \frac {2 z}{(z ^ {2} + 1) ^ {2}}
$$

$$
v = \overline {{f ^ {\prime} (z)}} = \frac {2 x ^ {3} + 2 x y ^ {2} + 2 x + (2 x ^ {2} y + 2 y ^ {3} - 2 y) \mathrm{i}}{(x ^ {2} + y ^ {2} + 1) ^ {2} + 4 x ^ {2} y ^ {2}}
$$

流函数 $\Psi (x,y) = \frac{-2xy}{(x^2 - y^2 + 1)^2 + 4x^2y^2}$ 

流线方程 $(x^{2} - y^{2} + 1)^{2} + 4x^{2}y^{2} = c_{1}xy$ 

势函数 $\varphi (x,y) = \frac{x^2 - y^2 + 1}{(x^2 - y^2 + 1) + 4x^2y^2}$ 

等势线方程 $\frac{x^2 - y^2 + 1}{(x^2 - y^2 + 1) + 4x^2y^2} = c_2$ 

## 第三章 复变函数的积分

古往今来人们开始探索，都应起源于对自然万物的惊异。

——亚里士多德

## 导学

学习本章, 核心是掌握复积分的计算。后面第四章用级数求积分, 第五章用留数计算积分, 均是这一问题的发展。在本章习题中, 编排了相当比例的复积分计算题。您随意抽取一份复变函数的考试试卷, 其中定会有一定分数的考题来测试复积分计算的能力。

本章介绍的复积分计算，一分为三：其一，与《高等数学》中曲线积分的计算公式类似，将曲线的参数方程代入，化为定积分计算；其二，求不定积分，再用牛顿-莱布尼兹公式计算；其三，用公式： $f^{(n)}(z_0) = \frac{n!}{2\pi i} \oint_{C} \frac{f(z)}{(z - z_0)^{n+1}} dz (n = 0, 1, 2, \cdots)$ 计算。 $n = 0$ ，即柯西积分公式； $n = 1, 2, \cdots$ 即高阶导数公式。

另外，已知解析函数的实部或虚部，求解析函数的方法有三种：①偏积分法；②不定积分法；③线积分法。可在演算题目的过程中，对比掌握。

柯西-古萨基本定理有极高的理论价值。

## 习题全解

1. 沿下列路线计算积分 $\int_0^{3 + i} z^2 \mathrm{d}z$ 

(1) 自原点至 $3 + i$ 的直线段；

(2) 自原点沿实轴至 3, 再由 3 铅直向上至 $3 + i$ ;

(3) 自原点沿虚轴至 i，再由 i 沿水平方向向右至 $3 + i$ 。

解(1) $\left\{ \begin{array}{l} x = 3t \\ y = t \end{array} \right.$ $0 \leqslant t \leqslant 1$ 

故写为

$$
\begin{array}{r l} & z = 3 t + \mathrm{i} t \quad 0 \leqslant t \leqslant 1 \\ & \therefore \mathrm{d} z = (3 + \mathrm{i}) \mathrm{d} t \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/77a867b76bc1527101601d64805e023880c561fd2b5862fd3471495cbcb04c4d.jpg)


$$
\begin{array}{r l} \therefore \int_ {0} ^ {3 + i} z ^ {2} \mathrm{d} z & = \int_ {0} ^ {1} (3 t + i t) ^ {2} (3 + i) \mathrm{d} t \\ & = (3 + i) ^ {3} \int_ {0} ^ {1} t ^ {2} \mathrm{d} t \\ & = (3 + i) ^ {3} \frac {1}{3} t ^ {3} \Bigg | _ {0} ^ {1} \\ & = \frac {1}{3} (3 + i) ^ {3} = 6 + \frac {2 6}{3} i \end{array}
$$

图3-1

(2) $\int_{0}^{3 + i}z^{2}\mathrm{d}z = \int_{(0,0)}^{(3,0)}z^{2}\mathrm{d}z + \int_{(3,0)}^{(3,1)}z^{2}\mathrm{d}z = \int_{c_1}z^2\mathrm{d}z + \int_{c_2}z^2\mathrm{d}z$ 

$c_{1}$ 的参数方程为 $\left\{ \begin{array}{ll}x = 3t\\ y = 0 \end{array} \right.$ $(0\leqslant t\leqslant 1)$ 

$c_{2}$ 的参数方程为 $\left\{ \begin{array}{ll}x = 3\\ y = t \end{array} \right.$ $(0\leqslant t\leqslant 1)$ 

代入原式 $\int_0^{3 + i}z^2\mathrm{d}z = \int_0^1\cdot 9t^2\cdot 3\mathrm{d}t + \int_0^1 (3 + \mathrm{i}t)^2\cdot \mathrm{id}t$ $= 6 + \frac{26}{3}\mathrm{i}$ 

$$
\int_ {0} ^ {3 + \mathrm{i}} z ^ {2} \mathrm{d} z = \int_ {(0, 0)} ^ {(0, 1)} z ^ {2} \mathrm{d} z + \int_ {(0, 1)} ^ {(3, 1)} z ^ {2} \mathrm{d} z = \int_ {c _ {1}} z ^ {2} \mathrm{d} z + \int_ {c _ {2}} z ^ {2} \mathrm{d} z
$$

$c_{1}$ 的参数方程为 $\left\{ \begin{array}{l}x = 0\\ y = t \end{array} \right.\quad (0\leqslant t\leqslant 1)$ $c_{2}$ 的参数方程为 $\left\{ \begin{array}{ll}x = 3t\\ y = 1 \end{array} \right.\quad (0\leqslant t\leqslant 1)$ 

代入原式 $\int_0^{3 + i}z^2\mathrm{d}z = \int_0^1 -t^2\cdot \mathrm{id}t + \int_0^1 (3t + 1)^2\cdot 3\mathrm{d}t$ $= 6 + \frac{26}{3}\mathrm{i}$ 

2. 分别沿 $y = x$ 与 $y = x^2$ 算出积分 $\int_{0}^{1 + i}(x^2 + iy)dz$ 的值。

解 (1) $y = x$ 

参数方程 $\left\{ \begin{array}{l} x = t \\ y = t \end{array} \right.$ $0 \leqslant t \leqslant 1$ $\therefore z = t + \mathrm{i}t = t(1 + \mathrm{i})(0 \leqslant t \leqslant 1)$ 

$$
\therefore \mathrm{d} z = (1 + \mathrm{i}) \mathrm{d} t
$$

$$
\begin{array}{r l} \therefore \int_ {0} ^ {1 + i} (x ^ {2} + i y) \mathrm{d} z & = \int_ {0} ^ {1} (t ^ {2} + i t) (1 + i) \mathrm{d} t \\ & = (1 + i) \left[ \int_ {0} ^ {1} (t ^ {2} + i t) \mathrm{d} t \right] \\ & = (1 + i) \left[ \frac {1}{3} t ^ {3} + i \frac {1}{2} t ^ {2} \right] _ {0} ^ {1} \\ & = (1 + i) \left(\frac {1}{3} + \frac {i}{2}\right) \\ & = - \frac {1}{6} + \frac {5}{6} i \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/e033c3f99e4e4e20af02d851812507592350a300abed7e13283cd07ec56fb8f7.jpg)



图3-2


(2) $y = x^{2}$ 

参数方程 $\left\{ \begin{array}{l} x = t \\ y = t^2 \end{array} \right.$ $0 \leqslant t \leqslant 1$ 

∴ 复参数方程 $z = t + it^{2} (0 \leqslant t \leqslant 1)$ $\mathrm{d}z=(1+\mathrm{i}2t)\mathrm{d}t$ 

$\therefore \int_{0}^{1 + i}(x^2 +iy)dz = \int_0^1 (t^2 +it^2)(1 + i2t)dt$ $= (1 + i)\int_0^1 t^2 (1 + i2t)dt$ $= (1 + i)\int_0^1 (t^2 +i2t^3)dt$ $= (1 + i)\left(\frac{1}{3} t^3 +i\frac{1}{2} t^4\right)\Bigg|_0^1$ $= (1 + i)\left(\frac{1}{3} +\frac{i}{2}\right)$ $= -\frac{1}{6} +\frac{5}{6} i$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/ea8174ed961ac6945e081621e73313443bfd82c9a0d6b377637efb3b6ec0957a.jpg)



图3-3


3. 设 $f(z)$ 在单连通域 $B$ 内处处解析, $C$ 为 $B$ 内任何一条正向简单闭曲线, 问

$$
\oint_ {c} \mathrm{Re} [ f (z) ] \mathrm{d} z = 0, \oint_ {c} \mathrm{Im} [ f (z) ] \mathrm{d} z = 0
$$

是否成立?如果成立,给出证明;如果不成立,举例说明。

解 不一定成立。

令 $f(z) = z$ $C:|z| = 1$ 

$$
z = r e ^ {i \theta} = e ^ {i \theta}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/b92e6a6d1beb4895cec4d50e2d1fc937cf5fa5c05d56cc076a881f22cd03661e.jpg)



图3-4


$$
\begin{array}{l} = \cos \theta + \mathrm{i} \sin \theta \\ = x + \mathrm{i} y \end{array}
$$

即

$$
\begin{array}{r l} & {\mathrm{Re} [ f (z) ] = x = \cos \theta} \\ & {\mathrm{Im} [ f (z) ] = y = \sin \theta} \\ & {\mathrm{d} z = (- \sin \theta + \mathrm{i} \cos \theta) \mathrm{d} \theta} \end{array}
$$

$$
\begin{array}{r l} \therefore \oint_ {c} \mathrm{Re} [ f (z) ] \mathrm{d} z & = \int_ {0} ^ {2 \pi} \cos \theta (- \sin \theta + \mathrm{i} \cos \theta) \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} (- \sin \theta \cos \theta + \mathrm{i} \cos^ {2} \theta) \mathrm{d} \theta \\ & = \frac {1}{2} \int_ {0} ^ {2 \pi} (- \frac {1}{2} \sin 2 \theta + \mathrm{i} \frac {1 + \cos 2 \theta}{2}) \mathrm{d} (2 \theta) \\ & = \left. \frac {1}{2} \left[ - \frac {1}{2} (- \cos 2 \theta) + \frac {1}{2} \mathrm{i} \sin 2 \theta + \frac {\mathrm{i}}{2} 2 \theta \right] \right| _ {0} ^ {2 \pi} \\ & = \left. \frac {\mathrm{i}}{2} \theta \right| _ {0} ^ {2 \pi} = \frac {\mathrm{i}}{2} 2 \pi = \mathrm{i} \pi \neq 0 \end{array}
$$

$$
\begin{array}{r l} \oint_ {c} \mathrm{Im} [ f (z) ] \mathrm{d} z & = \int_ {0} ^ {2 \pi} \sin \theta (- \sin \theta + \mathrm{i} \cos \theta) \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} (\frac {\mathrm{i}}{2} \sin 2 \theta - \sin^ {2} \theta) \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} \left[ \frac {\mathrm{i}}{2} \sin 2 \theta - \frac {1}{2} (1 - \cos 2 \theta) \right] \mathrm{d} \theta \\ & = \left. \frac {1}{2} \left[ \frac {\mathrm{i}}{2} (- \cos 2 \theta) - \frac {1}{2} \sin 2 \theta - \frac {1}{2} 2 \theta \right] \right| _ {0} ^ {2 \pi} \\ & = - \left. \frac {1}{2} \theta \right| _ {0} ^ {2 \pi} = - \pi \neq 0 \end{array}
$$

但 $\oint_{|z|=1} z dz = \oint_{|z|=1} \operatorname{Re}[f(z)] dz + i \oint_{|z|=1} \operatorname{Im}[f(z)] dz = i \pi + (-i \pi) = 0$ 

$f(z)$ 在 $|z| = 1$ 上及内处处解析。

4. 利用在单位圆上 $\overline{z} = \frac{1}{z}$ 的性质，及柯西积分公式说明 $\oint_{C} \overline{z} \mathrm{d}z = 2\pi$ ，其中 $C$ 为正向单位圆周 $|z| = 1$ 。

解 $\because \overline{z} = \frac{1}{z} (|z| = 1, z\overline{z} = 1)$ 

$$
\therefore \oint_ {c} \overline {{z}} \mathrm{d} z = \oint_ {| z | = 1} \frac {1}{z - 0} \mathrm{d} z = 1 \cdot 2 \pi \mathrm{i} = 2 \pi \mathrm{i}
$$

(柯西积分公式的变形 $\oint_{C}\frac{f(z)}{z-z_{0}}dz=2\pi\mathrm{i}f(z_{0})$ 而此题中 $f(z)=1$ )

5. 计算积分 $\oint_{C}\frac{\overline{z}}{|z|}dz$ 的值，其中 C 为正向圆周；
(1) $|z| = 2;$ (2) $|z| = 4$ 

解 (1) $|z| = 2$ 方法一

$$
\because z \cdot \overline {{z}} = | z | ^ {2} = 4, \therefore \overline {{z}} = \frac {4}{z}
$$

$$
\begin{array}{r l} \therefore \oint_ {C} \frac {\overline {{z}}}{| z |} \mathrm{d} z & = \oint_ {| z | = 2} \frac {\frac {4}{z}}{2} \mathrm{d} z \\ & = \oint_ {| z | = 2} \frac {2}{z - 0} \mathrm{d} z = 2 \times 2 \pi \mathrm{i} = 4 \pi \mathrm{i} \end{array}
$$

方法二

$$
\because | z | = 2
$$

$$
\therefore z = 2 \mathrm{e} ^ {\mathrm{i} \theta}, \quad \mathrm{d} z = 2 \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta
$$

$$
\overline {{{z}}} = 2 \mathrm{e} ^ {- i \theta}, \theta : 0 \rightarrow 2 \pi
$$

$$
\begin{array}{r l} \therefore \oint_ {| z | = 2} \frac {\overline {{{z}}}}{| z |} \mathrm{d} z & = \int_ {0} ^ {2 \pi} \frac {2 \mathrm{e} ^ {- \mathrm{i} \theta}}{2} 2 \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta \\ & = 2 \mathrm{i} \int_ {0} ^ {2 \pi} \mathrm{d} \theta = 2 \mathrm{i} \cdot 2 \pi = 4 \pi \mathrm{i} \end{array}
$$

(2) $|z| = 4$ 

同理

$$
\begin{array}{r l} \oint_ {| z | = 4} \frac {\overline {{z}}}{| z |} \mathrm{d} z & = \oint_ {| z | = 4} \frac {\frac {1 6}{z}}{4} \mathrm{d} z = \oint_ {| z | = 4} \frac {4}{z} \mathrm{d} z \\ & = 4 \times 2 \pi \mathrm{i} = 8 \pi \mathrm{i} \end{array}
$$

6. 试用观察法得出下列积分的值，并说明观察时所依据的是什么？C 是正向的圆周 $|z| = 1$ 。

(1) $\oint_{c} \frac{dz}{z - 2}$ ;

(2) $\oint_{c} \frac{dz}{z^2 + 2z + 4}$ (3) $\oint_{c} \frac{dz}{\cos z}$ ;

(4) $\oint_{c} \frac{dz}{z - \frac{1}{2}}$ (5) $\oint_{c} x e^2 dz$ ;

(6) $\oint_{c} \frac{dz}{\left(z - \frac{i}{2}\right)(z + 2)}$ 

解 (1) $\oint_{C} \frac{\mathrm{d}z}{z - 2} = 0$ 

因奇点 $z = 2$ 在 $|z| = 1$ 之外，利用柯西-古萨定理即得。

(2) $\oint_{C} \frac{\mathrm{d}z}{z^2 + 2z + 4} = \oint_{C} \frac{\mathrm{d}z}{(z + 1)^2 + 3} = 0$ 

奇点 $z + 1 = 3\mathrm{i}, z = -1 + 3\mathrm{i}$ 均在 $|z| = 1$ 之外。

$$
\oint_ {c} \frac {\mathrm{d} z}{\cos z} = 0
$$

奇点 $\cos z = 0,\quad z = (k + \frac{1}{2})\pi, k = 0, \pm 1, \pm 2, \cdots$ 均在 $|z| = 1$ 之外。

(4) $\oint_{c} \frac{\mathrm{d}z}{z - \frac{1}{2}} = 2\pi \mathrm{i} \cdot 1 = 2\pi \mathrm{i}$ 

$\because z = \frac{1}{2}$ 是奇点, $z_0 = \frac{1}{2} \in \{z \| z| \leqslant 1\}$ $f(z) = 1$ 在 $|z| = 1$ 内解析 $\therefore$ 可用柯西积分公式。

(5) $\oint_{C} z e^{2} \mathrm{d}z = 0$ $f(z) = z e^{2}$ 在 $|z| = 1$ 内处处解析，由柯西一古萨定理即得。

$$
\oint_ {c} \frac {\mathrm{d} z}{(z - \frac {\mathrm{i}}{2}) (z + 2)} = \frac {2}{4 + \mathrm{i}} \left[ \oint_ {c} \frac {1}{z - \frac {\mathrm{i}}{2}} \mathrm{d} z - \oint_ {c} \frac {\mathrm{d} z}{z + 2} \right]
$$

由于 $\frac{\mathrm{i}}{2}$ 在 $C:|z| = 1$ 内，从而 $\oint_{c}\frac{\mathrm{d}z}{z - \frac{\mathrm{i}}{2}} = 2\pi \mathrm{i}$ ，而-2不在 $C:|z| = 1$ 内，从而 $\oint_{c}\frac{\mathrm{d}z}{z + 2} = 0$ 

因此

$$
\oint_ {c} \frac {\mathrm{d} z}{(2 - \frac {\mathrm{i}}{2}) (z + 2)} = \frac {2}{4 + \mathrm{i}} \cdot 2 \pi \mathrm{i} = \frac {4 \pi \mathrm{i}}{4 + \mathrm{i}}
$$

7. 沿指定曲线的正向计算下列各积分：

(1) $\oint_{C} \frac{e^{z}}{z - 2} dz, C: |z - 2| = 1$ ; 

解 由柯西积分公式 $f(z) = \mathbf{e}^{*}$ 在 $C$ 上及内解析

∴ 原式 = $2\pi i \cdot e^{z} \bigg|_{z=2} = 2\pi e^{2}i$ 

(2) $\oint_{C} \frac{\mathrm{d}z}{z^2 - a^2}, C: |z - a| = a;$ 

解 方法一 原式 $= \oint_{c} \frac{\frac{1}{z + a}}{z - a} \mathrm{d}z = 2\pi i \times \frac{1}{z + a} \Big|_{z = a}$ $= \frac{\pi i}{a}$ (柯西-积分公式)

方法二 原式 $= \frac{1}{2a}\left[\oint_{c}\frac{1}{z - a}\mathrm{d}z - \oint_{c}\frac{1}{z + a}\mathrm{d}z\right]$ $= \frac{1}{2a}[2\pi i - 0]$ $= \frac{\pi i}{a}$ (8) $\oint_{c}\frac{\mathrm{e}^{\mathrm{i}z}\mathrm{d}z}{z^2 + 1}, C: |z - 2\mathrm{i}| = \frac{3}{2};$ 

解 $z = \pm i$ 是奇点，但是 $C$ 内只有一个奇点 $z = i$ ，如图3-5： $C_{1}$ 是包围 $z = i$ 的正向圆周。

$$
C _ {1}: | z - i | = r
$$

∴ 由复合闭路定理

原式 $= \oint_{c_1} \frac{e^{iz}}{z^2 + 1} dz$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/4c16a3592c3285cf82d97f9b38458c6a92ca661fb6c0e3e395a459643f63e0c0.jpg)


柯西积分公式 $= \oint_{c_1} \frac{\mathrm{e}^{\mathrm{i}z}}{z + \mathrm{i}} \mathrm{d}z$ $= 2\pi \mathrm{i} \frac{\mathrm{e}^{\mathrm{i}i}}{\mathrm{i} + \mathrm{i}} = \frac{\pi}{\mathrm{e}}$ 

图3-5

(4) $\oint_{C} \frac{z \, \mathrm{d}z}{z - 3}, C: |z| = 2,$ 

解 原式 = 0(用柯西 - 古萨定理)

∵ 奇点 z = 3 在 C : $|z| = 2$ 之外。

(5) $\oint_{C} \frac{\mathrm{d}z}{(z^2 - 1)(z^3 - 1)}, C: |z| = r < 1$ ; 

解 原式 $= 0$ (用柯西-古萨定理)

$$
\because z = \pm 1, z = 1, z = - \frac {1}{2} + \mathrm{i} \frac {\sqrt {3}}{2}, z = - \frac {1}{2} - \frac {\sqrt {3}}{2} \mathrm{i}
$$

均在 $C: |z| = r < 1$ 之外。

(6) $\oint_{C} z^{3} \cos z \, dz, C$ 为包围 $z = 0$ 的闭曲线；

解 原式 $= 0$ (用柯西-古萨定理)

(7) $\oint_{C} \frac{\mathrm{d}z}{(z^2 + 1)(z^2 + 4)}, C: |z| = \frac{3}{2}$ ; 

解 由复合闭路定理,及柯西积分公式

$$
\begin{array}{r l} \text {原式} & = \oint_ {| z - | z | = z} \frac {\mathrm{d} z}{\frac {(z ^ {2} + 4) (z + \mathrm{i})}{z - \mathrm{i}}} + \oint_ {| z + \mathrm{i} | = z} \frac {\mathrm{d} z}{\frac {(z ^ {2} + 4) (z - \mathrm{i})}{(z + \mathrm{i})}} \\ & = 2 \pi \mathrm{i} \left[ \frac {1}{2 \mathrm{i} (4 - 1)} + \frac {1}{- 2 \mathrm{i} (4 - 1)} \right] = 0 \\ & (z = \pm 2 \mathrm{i} \text {在} C \text {之外}) \end{array}
$$

(8) $\oint_{C} \frac{\sin z dz}{z}, C: |z| = 1$ ; 

解 原式 $= 2\pi \mathrm{i}\cdot \sin z|_{z = 0} = 0$ （柯西积分公式）

(9) $\oint_{C} \frac{\sin z \, dz}{\left(z - \frac{\pi}{2}\right)^{2}}, C: |z| = 2;$ 

解 $f(z) = \sin z$ 

由解析函数求导公式

原式 $= 2\pi \mathrm{i}(\sin z)'|_{z = \frac{\pi}{2}} = 2\pi \mathrm{icos}\frac{\pi}{2} = 0$ 

(10) $\oint_{C} \frac{e^{z} dz}{z^5}, C: |z| = 1$ 

解 原式 $= \frac{2\pi\mathrm{i}}{4!}(\mathrm{e}^{x})^{(4)}\Bigg|_{x=0} = \frac{\pi\mathrm{i}}{12}$ 

8. 计算下列各题：

(1) $\int_{-\pi i}^{3\pi i}\mathrm{e}^{2z}\mathrm{d}z;$ 原式 $= \frac{1}{2}\int_{-\pi i}^{3\pi i}\mathrm{e}^{2z}\mathrm{d}(2z)$ $= \frac{1}{2}\mathrm{e}^{2z}\bigg|_{\pi i}^{3\pi i} = \frac{1}{2}\left[\mathrm{e}^{8\pi i} - \mathrm{e}^{-2\pi i}\right] = 0$ 

(2) $\int_{\frac{\pi}{6} i}^{0} \mathrm{ch}3z \, \mathrm{d}z$ ; 

原式 $= \frac{1}{3}\int_{\frac{\pi}{6}\mathrm{i}}^{0}\mathrm{ch}(3z)\mathrm{d}(3z)$ $= \frac{1}{3}\mathrm{sh}3z\Bigg|_{\frac{\pi}{6}\mathrm{i}}^{0} = \frac{1}{3}\left[\mathrm{sh}0 - \mathrm{sh}\frac{\pi}{2}\mathrm{i}\right]$ 

$$
= - \frac {1}{3} \mathrm{sh} \frac {\pi}{2} \mathrm{i} = - \frac {1}{3} \frac {\mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}} - \mathrm{e} ^ {- \frac {\pi}{2} \mathrm{i}}}{2} = - \frac {1}{3} \mathrm{i}
$$

(3) $\int_{-\pi}^{\pi}\sin^2 z\mathrm{d}z;$ 

$$
\begin{array}{r l} \text {原式} & = \int_ {- \pi i} ^ {\pi} \frac {1 - \cos 2 z}{2} \mathrm{d} z \\ & = \frac {1}{2} \left[ z - \frac {1}{2} \sin 2 z \right] \Bigg | _ {- \pi i} ^ {\pi i} \\ & = \pi i - \frac {1}{2} \sin 2 \pi i \\ & = \pi i - \frac {i}{2} \mathrm{sh} 2 \pi = (\pi - \frac {1}{2} \mathrm{sh} 2 \pi) i \end{array}
$$

(4) $\int_0^1 x\sin xdz;$ 

$$
\begin{array}{r l} \int_ {0} ^ {1} z \sin x \mathrm{d} z & = - \int_ {0} ^ {1} z \mathrm{d} (\cos z) \\ & = - [ z \cos z | _ {0} ^ {1} - \int_ {0} ^ {1} \cos z \mathrm{d} z ] \\ & = - [ z \cos z - \sin z ] \Bigg | _ {0} ^ {1} \\ & = - (\cos 1 - \sin 1) = \sin 1 - \cos 1 \end{array}
$$

(5) $\int_0^1 (z - 1)\mathrm{e}^{-z}\mathrm{d}z;$ 

$$
\begin{array}{r l} \int_ {0} ^ {1} (z - 1) e ^ {- z} d z & = - \int_ {0} ^ {1} (z - 1) d (e ^ {- z}) \\ & = - \left[ (z - 1) e ^ {- z} \bigg | _ {0} ^ {i} - \int_ {0} ^ {1} e ^ {- z} d z \right] \\ & = - \left[ (z - 1) e ^ {- z} \bigg | _ {0} ^ {i} + \int_ {0} ^ {1} e ^ {- z} d (- z) \right] \\ & = - \left[ (z - 1) e ^ {- z} + e ^ {- z} \right] \bigg | _ {0} ^ {i} \\ & = - \left\{\left[ (i - 1) e ^ {- i} + e ^ {- i} \right] - (- 1 + 1) \right\} = - i e ^ {- i} \\ & = - i [ \cos (- 1) + i \sin (- 1) ] = - \sin 1 - i \cos 1 \end{array}
$$

(6) $\int_{1}^{c}\frac{1 + \operatorname{tg}z}{\cos^2z}\mathrm{d}z$ (沿1到i的直线段)

原式 $= \int_{1}^{1}(1 + \mathrm{tg}z)\sec^2 z\mathrm{d}z$ $= \int_{1}^{1}(1 + \mathrm{tg}z)\mathrm{d}\mathrm{tg}z$ 

$$
\begin{array}{r l} & = \left[ \mathrm{tg} z + \frac {1}{2} (\mathrm{tg} z) ^ {2} \right] \Bigg | _ {1} ^ {\mathrm{i}} \\ & = \mathrm{tgi} + \frac {1}{2} (\mathrm{tgi}) ^ {2} - \left[ \mathrm{tg} 1 + \frac {1}{2} \mathrm{tg} ^ {2} 1 \right] \\ & = - (\mathrm{tg} 1 + \frac {1}{2} \mathrm{tg} ^ {2} 1 + \frac {1}{2} \mathrm{th} ^ {2} 1) - \mathrm{ith} 1 \\ & (\because \mathrm{tgi} = \frac {\sin i}{\cos i} = \frac {\frac {\mathrm{e} ^ {- 1} - \mathrm{e} ^ {+ 1}}{2 \mathrm{i}}}{\frac {\mathrm{e} ^ {- 1} + \mathrm{e} ^ {+ 1}}{2}} = \frac {\mathrm{e} ^ {- 1} - \mathrm{e} ^ {+ 1}}{\mathrm{i} (\mathrm{e} ^ {- 1} + \mathrm{e} ^ {+ 1})} = \frac {- \mathrm{ish} 1}{\mathrm{ch} 1} = - \mathrm{ith} 1) \\ & (\mathrm{tgi}) ^ {2} = (\mathrm{ith} 1) ^ {2} = - \mathrm{th} ^ {2} 1 \end{array}
$$

9. 计算下列积分：

(1) $\oint_{C} \left( \frac{4}{z + 1} + \frac{3}{z + 2i} \right) \mathrm{d}z$ ，其中 $C$ ：

$|z|=4$ 为正向；

解 设 $C_1, C_2$ 是 $C$ 内二个互不包含不相交的正向圆周，而各包围 $z = -1$ 与 $z = -2i$ 由复合闭路定理及柯西积分公式

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/1dc2f9d81c659a4643233e60b07d72510f3712d177a0f99fb0005b2245db083b.jpg)


$$
\begin{array}{r l} \text {原式} & = \oint_ {c _ {1}} + \oint_ {c _ {2}} \\ & = \oint_ {c _ {1}} \left(\frac {4}{z + 1} + \frac {3}{z + 2 \mathrm{i}}\right) \mathrm{d} z + \oint_ {c _ {2}} \left(\frac {4}{z + 1} + \frac {3}{z + 2 \mathrm{i}}\right) \mathrm{d} z \\ & = 2 \pi \mathrm{i} \cdot 4 + 0 + 0 + 2 \pi \mathrm{i} \cdot 3 \\ & = 1 4 \pi \mathrm{i} \end{array}
$$

图3-6

(2) $\oint \frac{2\mathrm{i}}{z^2 + 1}\mathrm{d}z$ ，其中 $C: |z - 1| = 6$ 为正向；

解 $z = \pm i$ 为奇点, $C_1, C_2$ 为包含 $i, -i$ 的圆周且它们是互不相交正向圆周, 都位于 $|z + 1| = 6$ 内部

$$
\begin{array}{r l} \text {原式} & = \oint_ {c} \Big (\frac {1}{z - \mathrm{i}} - \frac {1}{z + \mathrm{i}} \Big) \mathrm{d} z \\ & = (\oint_ {c _ {1}} + \oint_ {c _ {2}}) \Big (\frac {1}{z - \mathrm{i}} - \frac {1}{z + \mathrm{i}} \Big) \mathrm{d} z \\ & = 2 \pi \mathrm{i} - 0 + 0 - 2 \pi \mathrm{i} = 0 \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/721a4d65feb4a537e1aa15354e2c0b9a55ae16469d758e80a9f7637bb772caa7.jpg)



图3-7


(3) $\oint_{C = C_1 + C_2} \frac{\cos z}{z^3} \mathrm{d}z$ ，其中 $C_1: |z| = 2$ 为正向， $C_2: |z| = 3$ 为负向；

解 原式 $= \oint_{c_1} + \oint_{c_2} = \oint_{c_1} - \oint_{c_2}^{-}$ （ $z = 0$ 为奇点， $f(z) = \cos z, f'(z) = -\sin z$ ） $f''(z) = -\cos z$ 由解析函数求导公式 $= \frac{2\pi i}{2!} (\cos z)^n \bigg|_{z=0} - \frac{2\pi i}{2!} (\cos z)^n \bigg|_{z=0}$ $= 0$ 

(4) $\oint_{C} \frac{dz}{z - i}$ , 其中 $C$ 为以 $\pm \frac{1}{2}$ , $\pm \frac{6}{5}i$ 为顶点的正向菱形;

解 取 $C_{1}$ 为 $C$ 内只含 $z = \mathrm{i}$ 的正向小圆周，则

$$
\text {原式} = \oint_ {c _ {1}} \frac {\mathrm{d} z}{z - i} = 2 \pi \mathrm{i} \cdot 1 = 2 \pi \mathrm{i}
$$

(5) $\oint_{C} \frac{e^{z}}{(z - a)^{3}} dz$ ，其中 $a$ 为 $|a| \neq 1$ 的任何复数， $C: |z| = 1$ 为正向。解 1) 当 $|a| > 1$ 。 $z = a$ 在 $C$ 之外，由柯西-古萨定理，原式 $= 0$ 

2) 当 $|\alpha| < 1$ ，由解析函数求导公式 $f(z) = e^z$ 

$$
\text { 原式 } = \frac {2 \pi \mathrm{i}}{2 !} (\mathrm{e} ^ {z}) ^ {\eta} \Big | _ {z = a} = \pi \mathrm{ie} ^ {a}
$$

10. 证明: 当 C 为任何不通过原点的简单闭曲线时, $\oint_{C}\frac{1}{z^{2}}dz=0$ 。

证明 (1) 若 $z = 0$ 在 $C$ 之外, 由柯西-古萨定理有 $\oint_{C} \frac{1}{z^2} \mathrm{d}z = 0$ 

(2) 若 $z = 0$ 在 $C$ 之内, 作 $C_{1}$ : 中心在原点, 半径足够小的正向圆周。则由复合闭路定理有

$$
\begin{array}{l} \oint_ {c} \frac {1}{z ^ {2}} \mathrm{d} z = \oint_ {c _ {1}} \frac {1}{z ^ {2}} \mathrm{d} z = 0 \\ \left(\because \oint_ {c _ {1}} \frac {\mathrm{d} z}{(z - z _ {0}) ^ {n + 1}} = \left\{ \begin{array}{l l} 2 \pi \mathrm{i} & n = 0 \\ 0 & n \neq 0 \end{array} \right.\right) \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/1d025a67474b6dc2b42e29208558c486afc5958004fbd199ae55c739ffb1bf94.jpg)


11. 下列两个积分的值是否相等? 积分(2)的值能否利用闭路变形原理从(1)的值得到? 为什么?


图3-8


(1) $\oint_{|z|=2}\frac{\overline{z}}{z}dz;$ (2) $\oint_{|z|=4}\frac{\overline{z}}{z}dz.$ 

$$
(1) z = 2 \mathrm{e} ^ {\mathrm{i} \theta}
$$

$$
\overline {{z}} = 2 \mathrm{e} ^ {- i \theta}
$$

$$
\theta : 0 \rightarrow 2 \pi
$$

$$
\therefore \mathrm{d} z = 2 \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta
$$

$$
\therefore
$$

$$
\begin{array}{l} = \oint_ {| z | = 2} \frac {\bar {z}}{z} \mathrm{d} z = \int_ {0} ^ {2 \pi} \frac {2 \mathrm{e} ^ {- i \theta}}{2 \mathrm{e} ^ {i \theta}} \cdot 2 \mathrm{ie} ^ {i \theta} \mathrm{d} \theta \\ = \int_ {0} ^ {2 \pi} 2 \mathrm{ie} ^ {- i \theta} \mathrm{d} \theta = - 2 \mathrm{e} ^ {- i \theta} \Bigg | _ {0} ^ {2 \pi} \\ = - 2 (1 - 1) = 0 \end{array}
$$

(2) 可以利用闭路变形定理从(1)值得到: 由于(1)(2)上只都有一个奇点 $z = 0$ , 且当利用闭路变形定理时, 在变形过程中曲线不经过函数 $f(z) = \frac{\overline{z}}{z}$ 点 $z = 0$ 。

12. 设区域 $D$ 为右半平面, $z$ 为 $D$ 内圆周 $|z| = 1$ 上的任意一点, 用在 $D$ 内的任意一条曲线 $C$ 连结原点与 $z$ , 证明 $\operatorname{Re}\left[\int_{0}^{z} \frac{1}{1 + \zeta^2} \mathrm{d}\zeta\right] = \frac{\pi}{4}$ 。[提示: 可取从原点沿实轴到 1, 再从 1 沿圆周 $|z| = 1$ 到 $z$ 的曲线作为 $C$ .]

$$
C: \overline {{O A}} + \hat {A B} 0 \rightarrow z
$$

$$
\begin{array}{r l} \int_ {C} f (z) \mathrm{d} z & = \int_ {\overline {{O A}}} + \int_ {\widehat {A B}} \\ & = \int_ {\overline {{O A}}} \frac {\mathrm{d} \zeta}{1 + \zeta^ {2}} + \int_ {\overline {{A B}}} \frac {\mathrm{d} \zeta}{1 + \zeta^ {2}} \\ & = \int_ {0} ^ {1} \frac {\mathrm{d} x}{1 + x ^ {2}} + \int_ {0} ^ {\theta} \frac {\mathrm{i} e ^ {\mathrm{i} \theta} \mathrm{d} \theta}{1 + e ^ {\mathrm{i} 2 \theta}} \\ & = \operatorname{arctg} x \Big | _ {0} ^ {1} + \int_ {0} ^ {\theta} \frac {\mathrm{i} e ^ {\mathrm{i} \theta} \mathrm{d} \theta}{1 + e ^ {\mathrm{i} (2 \theta)}} \\ & = \frac {\pi}{4} + \int_ {0} ^ {\theta} \frac {\mathrm{i} e ^ {\mathrm{i} \theta} \mathrm{d} \theta}{1 + e ^ {\mathrm{i} (2 \theta)}} \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/35ba3ca916b2482705076fa4ecadcae39bf8fd583f690cf18252420774465c67.jpg)



图3-9


$$
\begin{array}{r l} \mathrm{Re} \left[ \int_ {c} f (z) \mathrm{d} z \right] & = \mathrm{Re} \left[ \frac {\pi}{4} + \int_ {0} ^ {\theta} \frac {\mathrm{i} e ^ {i \theta} \mathrm{d} \theta}{1 + e ^ {2 \theta}} \right] \\ & = \frac {\pi}{4} + \mathrm{Re} \left[ \int_ {0} ^ {\theta} \frac {\mathrm{i} e ^ {i \theta} \mathrm{d} \theta}{1 + e ^ {i 2 \theta}} \right] \\ & = \mathrm{Re} \left[ \int_ {0} ^ {\theta} \frac {\mathrm{i} e ^ {i \theta} \mathrm{d} \theta}{1 + e ^ {i 2 \theta}} \right] = 0 \end{array}
$$

下证：

$\int_{0}^{\theta}\frac{\mathrm{i}\mathrm{e}^{i\theta}\mathrm{d}\theta}{1 + \mathrm{e}^{i2\theta}} = \mathrm{i}\int_{0}^{\theta}\frac{\cos\theta + \mathrm{i}\sin\theta}{1 + \cos 2\theta + \mathrm{i}\sin 2\theta}\mathrm{d}\theta$ $\frac{\text{分母有理化}}{\text{并整理}}\mathrm{i}\int_{0}^{\theta}\frac{(\cos\theta + \cos\theta\cos 2\theta + \sin\theta\sin 2\theta) + \mathrm{i}(-\cos\theta\sin 2\theta + \sin\theta + \sin\theta(\cos 2\theta))}{(1 + \cos 2\theta)^2 + (\sin 2\theta)^2}\mathrm{d}\theta$ 实部分子：-cosθsin2θ+sinθ+sinθcos2θ $= -\cos \theta \sin 2\theta + \sin \theta + \sin \theta \cos 2\theta$ $= -\cos \theta \sin 2\theta + \sin \theta (1 + \cos 2\theta)$ $= -\cos \theta \sin 2\theta + \sin \theta \cdot 2\cos^2\theta$ $= -\cos \theta \sin 2\theta + \cos \theta \sin 2\theta = 0$ $\therefore \operatorname {Re}\left[\int_{0}^{\theta}\frac{\mathrm{i}\mathrm{e}^{i\theta}\mathrm{d}\theta}{1 + \mathrm{e}^{i2\theta}}\right] = 0$ 得证。

13. 设 $C_1$ 与 $C_2$ 为相交于 $M, N$ 两点的简单闭曲线，它们所围的区域分别为 $B_1$ 与 $B_2, B_1$ 与 $B_2$ 的公共部分为 $B$ ，如果 $f(z)$ 在 $B_1 - B$ 与 $B_2 - B$ 内解析，在 $C_1, C_2$ 上也解析，

证明： $\oint_{c_1}f(z)\mathrm{d}z = \oint_{c_2}f(z)\mathrm{d}z.$ 

$$
\because f (z)
$$

$$
B _ {1} - B, B _ {2} - B
$$

在 $C_1, C_2$ 上解析。

$C_1 = L_1 + L_1', C_2' = L_2 + L_2'$ 即在 $L_1, L_1', L_2, L_2'$ 上也解析。

$\therefore f(z)$ 在 $B_{1} - B$ 上及边界 $L_{1} + L_{2}^{\prime}$ 也解析，在 $B_{2} - B$ 上及边界 $L_{2} + L_{1}^{\prime}$ 也解析

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/9aac0f7e42fb4eb9fe4c8f58dfe00bb6d150c7d303e1999e995816bec8da0caa.jpg)


∴ 由柯西 - 古萨定理


图3-10


$$
\begin{array}{r l} \oint_ {L _ {1} + L _ {2} ^ {\prime -}} f (z) \mathrm{d} z & = 0 \\ \oint_ {L _ {2} + L _ {1} ^ {\prime -}} f (z) \mathrm{d} z & = 0 \\ \therefore \oint_ {L _ {1} + L _ {2} ^ {\prime -}} & = \oint_ {L _ {2} + L _ {1} ^ {\prime -}} \end{array}
$$

即

$$
\int_ {L _ {1}} + \int_ {L _ {2} ^ {\prime -}} = \int_ {L _ {2}} + \int_ {L _ {1} ^ {\prime -}}
$$

$$
\int_ {L _ {1}} - \int_ {L _ {1} ^ {\prime -}} = \int_ {L _ {2}} - \int_ {L _ {2} ^ {\prime -}}
$$

即

$$
\int_ {L _ {1}} + \int_ {L _ {1} ^ {\prime}} = \int_ {L _ {2}} + \int_ {L _ {2} ^ {\prime}}
$$

$$
\oint_ {c _ {1}} f (z) \mathrm{d} z = \oint_ {c _ {2}} f (z) \mathrm{d} z
$$

14. 设 $C$ 为不经过 $\alpha$ 与 $-\alpha$ 的正向简单闭曲线, $\alpha$ 为不等于零的任何复数, 试就 $\alpha$ 与 $-\alpha$ 跟 $C$ 的各种不同位置, 计算积分 $\oint_{C} \frac{z}{z^2 - \alpha^2} dz$ 的值。

解 (1) 当 $C$ 包括 $\alpha$ , 而不包括 $-\alpha$ 

$$
\oint_ {c} \frac {z}{z ^ {2} - a ^ {2}} \mathrm{d} z = \oint_ {c} \frac {\frac {z}{z + a}}{z - a} \mathrm{d} z = 2 \pi \mathrm{i} \frac {\alpha}{a + a} = \pi \mathrm{i}
$$

(2) 当 $C$ 包括 $-\alpha$ , 而不包括 $\alpha$ 

$$
\oint_ {c} \frac {z}{z ^ {2} - \alpha^ {2}} \mathrm{d} z = \oint_ {c} \frac {\frac {z}{z - \alpha}}{z + \alpha} \mathrm{d} z = 2 \pi \mathrm{i} \frac {- \alpha}{- \alpha - \alpha} = \pi \mathrm{i}
$$

(3) 当 $C$ 包括 $\alpha, -\alpha$ 

设 $C_1, C_2$ 为两个互不相交且互不包含的正向小圆周且各自包含自己的奇点 $\alpha, -\alpha$ 。

$$
\oint_ {C} \frac {z}{z ^ {2} - \alpha^ {2}} \mathrm{d} z = (\oint_ {C _ {1}} + \oint_ {C _ {2}}) \frac {z}{z ^ {2} - \alpha^ {2}} \mathrm{d} z = \pi \mathrm{i} + \pi \mathrm{i} = 2 \pi \mathrm{i}
$$

(4) 当 $C$ 不包括 $\alpha$ , 又不包括 $-\alpha$ , 则由柯西-古萨定理知,

$$
\oint_ {C} \frac {z \mathrm{d} z}{z ^ {2} - a ^ {2}} = 0
$$

15. 设 $C_1$ 与 $C_2$ 为两条互不包含，也不相交的正向简单闭曲线，证明：

$$
\frac {1}{2 \pi \mathrm{i}} \bigg [ \oint_ {c _ {1}} \frac {z ^ {2} \mathrm{d} z}{z - z _ {0}} + \oint_ {c _ {2}} \frac {\sin z \mathrm{d} z}{z - z _ {0}} \bigg ] = \left\{ \begin{array}{l l} z _ {0} ^ {2}, & \text {当} z _ {0} \text {在} C _ {1} \text {内时} \\ \sin z _ {0}, & \text {当} z _ {0} \text {在} C _ {2} \text {内时} \end{array} \right.
$$

证明 (1) 当 $z_0$ 在 $C_1$ 内时，

$$
\frac {1}{2 \pi \mathrm{i}} \left[ \oint_ {c _ {1}} \frac {z ^ {2}}{z - z _ {0}} \mathrm{d} z + \oint_ {c _ {2}} \frac {\sin z}{z - z _ {0}} \right] \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} [ 2 \pi \mathrm{i} \cdot z ^ {2} \Big | _ {z = z _ {0}} + 0 ] = z _ {0} ^ {2}
$$

(2) 当 $z_0$ 在 $C_2$ 内时，

$$
\text {原式} = \frac {1}{2 \pi \mathrm{i}} [ 0 + 2 \pi \mathrm{i} \cdot \sin z \Big | _ {z = z _ {0}} ] = \sin z _ {0}
$$

16. 设函数 $f(z)$ 在 $0 < |z| < 1$ 内解析，且沿任何圆周 $C: |z| = r, 0 < r$ <1 的积分等于零, 问 $f(x)$ 是否必需在 $z = 0$ 处解析? 试举例说明之。解 不一定, 如: $\oint_{C} \frac{1}{z^n} dz = 0 (n \geqslant 2)$ 

17. 设 $f(z)$ 与 $g(z)$ 在区域 $D$ 内处处解析, $C$ 为 $D$ 内的任何一条简单闭曲线, 它的内部全含于 $D$ . 如果 $f(z) = g(z)$ 在 $C$ 上所有的点处成立, 试证在 $C$ 内所有的点处 $f(z) = g(z)$ 也成立。

证明 由于 $f(z), g(z)$ 在内处处解析故在 $C$ 内及 $C$ 上也处处解析，设 $z_0$ 为 $C$ 内任一点，由于 $\oint_{C} \frac{f(z)}{z - z_0} \mathrm{d}z = 2\pi \mathrm{i} f(z_0)$ 

又

$$
\begin{array}{r l} & {\oint_ {C} \frac {g (z)}{z - z _ {0}} \mathrm{d} z = 2 \pi \mathrm{i} g (z _ {0})} \\ & {\therefore \text {在} C \text {上}, f (z) = g (z)} \\ & {\therefore \oint_ {C} \frac {f (z)}{z - z _ {0}} \mathrm{d} z = \oint_ {C} \frac {g (z)}{z - z _ {0}} \mathrm{d} z} \\ & {\therefore 2 \pi \mathrm{i} f (z _ {0}) = 2 \pi \mathrm{i} g (z _ {0})} \\ & {\therefore f (z _ {0}) = g (z _ {0})} \end{array}
$$

由 $z_0$ 的任意性，在 $C$ 内的所有点有

$$
f (z) = g (z)
$$

18. 设区域 $D$ 是圆环域, $f(z)$ 在 $D$ 内解析, 以圆环的中心为中心作正向圆周 $K_{1}$ 与 $K_{2}, K_{2}$ 包含 $K_{1}, z_{0}$ 为 $K_{1}, K_{2}$ 之间任一点, 试证 (3.5.1) 仍成立, 但 $C$ 要换成 $K_{1} + K_{2}$ (见图)。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/6be6297eca9aad62e97562ee213ed5e77c8cee5e81d4179cdc7ddc614f36553c.jpg)


证明 如右图，在 $K_{1}$ 和 $K_{2}$ 组成的圆环内，做包含 $z_{0}$ 的一个圆周，然后作连线 $AB$ ， $CD, EF$ ，这样，此图形被分成若干段孤 $C_{1}, C_{2}, C_{3}, C_{4}, C_{5}, C_{6}$ 

图3-11

从而就得 AFEDCBA 和 ABCDEFA 形成两条全在 D 内的简单闭曲线，从而知

$$
\oint_ {A F E D C B A} f (z) \mathrm{d} z = \oint_ {A B C D E F A} f (z) \mathrm{d} z = 0
$$

将上面两式相加，由于各个连线分别走两次且方向相反，因而积分值相抵消

$$
\oint_ {c _ {1} + c _ {5} ^ {-} + c _ {3} ^ {-}} f (z) \mathrm{d} z + \oint_ {c _ {4} ^ {-} + c _ {6} ^ {-} + c _ {2}} f (z) \mathrm{d} z = 0
$$

$$
= \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} [ u (x _ {0} + r \cos \theta , y _ {0} + r \sin \theta) + i v (x _ {0} + r \cos \theta , y _ {0} + r \sin \theta) ] d \theta
$$

等式两边实部相等,即有

$$
u (x _ {0}, y _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (x _ {0} + r \cos \varphi , y _ {0} + r \sin \varphi) d \varphi
$$

(2) 由(1)结论, 对于任意 $r, 0 \leqslant r \leqslant r_0$ , 都有

从而

$$
\begin{array}{r l} u (x _ {0}, y _ {0}) & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (x _ {0} + r \cos \varphi , y _ {0} + r \sin \varphi) d \varphi \\ \frac {1}{\pi r _ {0} ^ {2}} \int_ {0} ^ {r _ {0}} \int_ {0} ^ {2 \pi} u (x _ {0} + r \cos \varphi , y _ {0} + r \sin \varphi) r d \varphi d r & = \frac {1}{\pi r _ {0} ^ {2}} \int_ {0} ^ {r _ {0}} r \left[ \int_ {0} ^ {2 \pi} u (x _ {0} + r \cos \varphi , y _ {0} + r \sin \varphi) d \varphi \right] d r \\ & = \frac {2 \pi}{\pi r _ {0} ^ {2}} \int_ {0} ^ {r _ {0}} r u (x _ {0}, y _ {0}) d r \\ & = \frac {2 \pi}{\pi r _ {0} ^ {2}} u (x _ {0}, y _ {0}) \cdot \frac {r _ {0} ^ {2}}{2} = u (x _ {0}, y _ {0}) \end{array}
$$

因此 $u(x_0,y_0) = \frac{1}{\pi r_0^2}\int_0^{r_0}\int_0^{2\pi}u(x_0 + r\cos \varphi ,y_0 + r\sin \varphi)r\mathrm{d}\varphi \mathrm{d}r$ 

33. 如果 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内处处解析, $C$ 为 $D$ 内的正向圆周: $|z| = R$ , 它的内部全含于 $D$ 。设 $z$ 为 $C$ 内一点, 并令 $\tilde{z} = R^2 / \overline{z}$ , 试证

$$
\oint_ {c} \frac {f (\zeta)}{\zeta - \bar {z}} \mathrm{d} \zeta = \oint_ {c} \frac {\bar {z} f (\zeta)}{\zeta \bar {z} - R ^ {2}} \mathrm{d} \zeta = 0
$$

证明 由于 $\tilde{z} = \frac{R^2}{z}, |\overline{z}| = |z| < R$ 

所以 $|\tilde{z}| > R$ 

$f(z)$ 在 $D$ 内处处解析，正向圆周 $C$ 含于 $D$ 中，从而 $f(\zeta) / \zeta -\tilde{z}$ 在 $C$ 上和其内部解析，再根据柯西积分定理，得

$$
\oint_ {c} \frac {f (\zeta)}{\zeta - \tilde {z}} \mathrm{d} \zeta = \oint_ {c} \frac {\bar {z} f (\zeta)}{\zeta \bar {z} - R ^ {2}} \mathrm{d} \zeta = 0
$$

*34. 根据柯西积分公式与习题 33 的结果, 证明

$$
\begin{array}{r l} f (z) & = \frac {1}{2 \pi \mathrm{i}} \oint_ {\zeta} \left[ \frac {1}{\zeta - z} + \frac {\overline {{z}}}{R ^ {2} - \zeta z} \right] f (\zeta) \mathrm{d} \zeta \\ & = \frac {1}{2 \pi \mathrm{i}} \oint_ {\zeta} \frac {(R ^ {2} - z \overline {{z}}) f (\zeta)}{(\zeta - z) (R ^ {2} - \zeta \overline {{z}})} \mathrm{d} \zeta \end{array}
$$

其中 C 为 $|z| = R$ 。

证明 根据柯西积分公式有

$$
f (z) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (\zeta)}{\zeta - z} \mathrm{d} \zeta \quad (\text {其中} z \text {为} C \text {内一点})
$$

又由上题结论：

$$
\oint_ {c} \frac {\overline {{z}} f (\zeta)}{\zeta \overline {{z}} - R ^ {2}} \mathrm{d} \zeta = 0 \Rightarrow \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {\overline {{z}} f (\zeta)}{R ^ {2} - \zeta \overline {{z}}} \mathrm{d} \zeta = 0
$$

两式相加，得

$$
\begin{array}{r l} f (z) & = \frac {1}{2 \pi \mathrm{i}} \left[ \oint_ {c} \frac {f (\zeta)}{\zeta - z} \mathrm{d} \zeta + \oint_ {c} \frac {\bar {z} f (\zeta)}{R ^ {2} - \zeta \bar {z}} \mathrm{d} \zeta \right] \\ & = \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \left(\frac {f (\zeta)}{\zeta - z} + \frac {\bar {z} f (\zeta)}{R ^ {2} - \zeta \bar {z}}\right) \mathrm{d} \zeta \\ & = \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \left[ \frac {1}{\zeta - z} + \frac {\bar {z}}{R ^ {2} - \zeta \bar {z}} \right] f (\zeta) \mathrm{d} \zeta \\ & = \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {(R ^ {2} - z \bar {z}) f (\zeta)}{(\zeta - z) (R ^ {2} - \zeta \bar {z})} \mathrm{d} \zeta \end{array}
$$

*35. 如果令 $\zeta = Re^{i\theta}, z = re^{i\varphi}$ , 验证

$$
\frac {\mathrm{d} \zeta}{(\zeta - z) (R ^ {2} - \zeta \overline {{z}})} = \frac {\mathrm{d} \zeta / \zeta}{(\zeta - z) (\overline {{\zeta}} - \overline {{z}})} = \frac {\mathrm{id} \theta}{R ^ {2} - 2 R r \cos (\theta - \varphi) + r ^ {2}}
$$

并由34题的结果，证明

$$
f (z) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {(R ^ {2} - r ^ {2}) f (R e ^ {i \theta})}{R ^ {2} - 2 R r \cos (\theta - \varphi) + r ^ {2}} d \theta
$$

取其实部,得

$$
\begin{array}{r l} u (x, y) & = u (r \cos \varphi , r \sin \varphi) \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {(R ^ {2} - r ^ {2}) u (R \cos \theta , R \sin \theta)}{R ^ {2} - 2 R r \cos (\theta - \varphi) + r ^ {2}} d \theta \end{array}
$$

这个积分称为泊松(Poisson)积分。通过这个公式，一个调和函数在一个圆内的值可用它在圆周上的值来表示。

证明

$$
\frac {\mathrm{d} \zeta}{(\zeta - z) (R ^ {2} - \zeta \overline {{z}})} = \frac {\mathrm{d} \zeta / \zeta}{(\zeta - z) (\frac {R ^ {2}}{\zeta} - \overline {{z}})} = \frac {\mathrm{d} \zeta / \zeta}{(\zeta - z) (\overline {{\zeta}} - \overline {{z}})}
$$

根据题意 $\zeta = Re^{\mathrm{i}\theta}, z = r\mathrm{e}^{\mathrm{i}\varphi}$ 得

$$
\mathrm{d} \zeta = \mathrm{iRe} ^ {\mathrm{i} \theta} \mathrm{d} \theta
$$

从而

$$
\frac {\mathrm{d} \zeta}{(\zeta - z) (R ^ {2} - \zeta \bar {z})} = \frac {\mathrm{d} \zeta / \zeta}{(\zeta - z) (\bar {\zeta} - \bar {z})} = \frac {\frac {\mathrm{i} R e ^ {\mathrm{i} \theta} \mathrm{d} \theta}{R e ^ {\mathrm{i} \theta}}}{(R e ^ {\mathrm{i} \theta} - r e ^ {\mathrm{i} \varphi}) (R e ^ {- \mathrm{i} \theta} - r e ^ {- \mathrm{i} \varphi})}
$$

$$
\int_ {L _ {1}} + \int_ {L _ {1} ^ {\prime}} = \int_ {L _ {2}} + \int_ {L _ {2} ^ {\prime}}
$$

$$
\oint_ {c _ {1}} f (z) \mathrm{d} z = \oint_ {c _ {2}} f (z) \mathrm{d} z
$$

14. 设 $C$ 为不经过 $\alpha$ 与 $-\alpha$ 的正向简单闭曲线, $\alpha$ 为不等于零的任何复数, 式就 $\alpha$ 与 $-\alpha$ 跟 $C$ 的各种不同位置, 计算积分 $\oint_{C} \frac{z}{z^2 - a^2} dz$ 的值。

解 (1) 当 $C$ 包括 $\alpha$ , 而不包括 $-\alpha$ 

$$
\oint_ {c} \frac {z}{z ^ {2} - \alpha^ {2}} \mathrm{d} z = \oint_ {c} \frac {\overline {{z + a}}}{z - a} \mathrm{d} z = 2 \pi \mathrm{i} \frac {a}{a + a} = \pi \mathrm{i}
$$

(2) 当 $C$ 包括 $-\alpha$ , 而不包括 $\alpha$ 

$$
\oint_ {c} \frac {z}{z ^ {2} - a ^ {2}} \mathrm{d} z = \oint_ {c} \frac {\frac {z}{z - a}}{z + a} \mathrm{d} z = 2 \pi \mathrm{i} \frac {- a}{- a - a} = \pi \mathrm{i}
$$

(3) 当 $C$ 包括 $\alpha, -\alpha$ 

设 $C_1, C_2$ 为两个互不相交且互不包含的正向小圆周且各自包含自己的奇点 $\alpha, -\alpha$ 。

$$
\oint_ {c} \frac {z}{z ^ {2} - a ^ {2}} \mathrm{d} z = (\oint_ {c _ {1}} + \oint_ {c _ {2}}) \frac {z}{z ^ {2} - a ^ {2}} \mathrm{d} z = \pi \mathrm{i} + \pi \mathrm{i} = 2 \pi \mathrm{i}
$$

(4) 当 $C$ 不包括 $\alpha$ , 又不包括 $-\alpha$ , 则由柯西-古萨定理知,

$$
\oint_ {C} \frac {z \mathrm{d} z}{z ^ {2} - a ^ {2}} = 0
$$

15. 设 $C_1$ 与 $C_2$ 为两条互不包含，也不相交的正向简单闭曲线，证明：

$\frac{1}{2\pi \mathrm{i}}\left[\oint_{c_1}\frac{z^2\mathrm{d}z}{z - z_0} +\oint_{c_2}\frac{\sin z\mathrm{d}z}{z - z_0}\right] = \left\{ \begin{array}{ll}z_0^2, & \text{当} z_0\text{在} C_1\text{内时}\\ \sin z_0, & \text{当} z_0\text{在} C_2\text{内时} \end{array} \right.$ 

证明 (1) 当 $z_0$ 在 $C_1$ 内时，

$$
\frac {1}{2 \pi \mathrm{i}} \left[ \oint_ {c _ {1}} \frac {z ^ {2}}{z - z _ {0}} \mathrm{d} z + \oint_ {c _ {2}} \frac {\sin z}{z - z _ {0}} \right] \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} [ 2 \pi \mathrm{i} \cdot z ^ {2} | _ {z = z _ {0}} + 0 ] = z _ {0} ^ {2}
$$

(2) 当 $z_0$ 在 $C_2$ 内时，

$$
\text {原式} = \frac {1}{2 \pi \mathrm{i}} [ 0 + 2 \pi \mathrm{i} \cdot \sin z \Big | _ {z \neq z _ {0}} ] = \sin z _ {0}
$$

16. 设函数 $f(z)$ 在 $0 < |z| < 1$ 内解析，且沿任何圆周 $C: |z| = r, 0 < r$ . 142.

<1 的积分等于零, 问 $f(z)$ 是否必需在 $z = 0$ 处解析? 试举例说明之。

解 不一定, 如: $\oint_{C} \frac{1}{z^n} \mathrm{d}z = 0 (n \geqslant 2)$ 

17. 设 $f(z)$ 与 $g(z)$ 在区域 $D$ 内处处解析, $C$ 为 $D$ 内的任何一条简单闭曲线, 它的内部全含于 $D$ 。如果 $f(z) = g(z)$ 在 $C$ 上所有的点处成立, 试证在 $C$ 内所有的点处 $f(z) = g(z)$ 也成立。

证明 由于 $f(z), g(z)$ 在内处处解析故在 $C$ 内及 $C$ 上也处处解析，设 $z_0$ 为 $C$ 内任一点，由于 $\oint_{\xi} \frac{f(z)}{z - z_0} \mathrm{d}z = 2\pi \mathrm{i} f(z_0)$ 

$$
\begin{array}{r l} & {\oint_ {c} \frac {g (z)}{z - z _ {0}} \mathrm{d} z = 2 \pi \mathrm{i} g (z _ {0})} \\ & {\therefore \text {在} C \text {上}, f (z) = g (z)} \\ & {\therefore \oint_ {c} \frac {f (z)}{z - z _ {0}} \mathrm{d} z = \oint_ {c} \frac {g (z)}{z - z _ {0}} \mathrm{d} z} \\ & {\therefore 2 \pi \mathrm{i} f (z _ {0}) = 2 \pi \mathrm{i} g (z _ {0})} \\ & {\therefore f (z _ {0}) = g (z _ {0})} \end{array}
$$

由 $z_0$ 的任意性，在 $C$ 内的所有点有

$$
f (z) = g (z)
$$

18. 设区域 $D$ 是圆环域, $f(z)$ 在 $D$ 内解析, 以圆环的中心为中心作正向圆周 $K_{1}$ 与 $K_{2}, K_{2}$ 包含 $K_{1}, z_{0}$ 为 $K_{1}, K_{2}$ 之间任一点, 试证 (3.5.1) 仍成立, 但 $C$ 要换成 $K_{1} + K_{2}$ (见图)。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/5584acd0e7ac6daba181f3b06342786a6d70048e447b4cfcf2227d215c98abf6.jpg)


证明 如右图，在 $K_{1}$ 和 $K_{2}$ 组成的圆环内，做包含 $z_{0}$ 的一个圆周，然后作连线 $AB$ ， $CD, EF$ ，这样，此图形被分成若干段弧 $C_{1}, C_{2}, C_{3}, C_{4}, C_{5}, C_{6}$ 

图3-11

从而就得 AFEDCBA 和 ABCDEFA 形成两条全在 D 内的简单闭曲线，从而知

$$
\oint_ {A F E D C B A} f (z) \mathrm{d} z = \oint_ {A B C D E F A} f (z) \mathrm{d} z = 0
$$

将上面两式相加，由于各个连线分别走两次且方向相反，因而积分值相抵消

$$
\oint_ {c _ {1} + c _ {5} ^ {-} + c _ {3} ^ {-}} f (z) \mathrm{d} z + \oint_ {c _ {4} ^ {-} + c _ {6} ^ {-} + c _ {2}} f (z) \mathrm{d} z = 0
$$

$$
\oint_ {c _ {1} + c _ {2}} + \oint_ {c _ {3} ^ {-} + c _ {4} ^ {-}} + \oint_ {c _ {5} ^ {-} + c _ {6} ^ {-}} = 0
$$

$$
\oint_ {\kappa_ {1}} f (z) \mathrm{d} z - \oint_ {\kappa_ {2}} f (z) \mathrm{d} z - \oint_ {c} f (z) \mathrm{d} z = 0
$$

从而 $\oint_{C} f(z) \mathrm{d}z = \oint_{K_1} f(z) \mathrm{d}z - \oint_{K_2} f(z) \mathrm{d}z = \oint_{K_1 + K_2} f(z) \mathrm{d}z$ 

把 $\frac{f(z)}{z - z_0} \cdot \frac{1}{2\pi i}$ 代入 $f(z)$ 等式也成立。

因而 $\frac{1}{2\pi\mathrm{i}}\oint_{C}\frac{f(z)}{z - z_0}\mathrm{d}z = \frac{1}{2\pi\mathrm{i}}\oint_{K_1 + K_2}\frac{f(z)}{z - z_0}\mathrm{d}z,$ 又 $f(z_0) = \frac{1}{2\pi\mathrm{i}}\oint_{C}\frac{f(z)}{z - z_0}\mathrm{d}z$ 

综上有

$$
f (z _ {0}) = \frac {1}{2 \pi \mathrm{i}} \oint_ {K _ {1} + K _ {2}} \frac {f (z)}{z - z _ {0}} \mathrm{d} z
$$

19. 设 $f(z)$ 在单连通域 $B$ 内处处解析，且不为零。 $C$ 为 $B$ 内任何一条简单闭曲线，问积分

$$
\oint_ {C} \frac {f ^ {\prime} (z)}{f (z)} d z
$$

是否等于零?为什么?

解 等于零， $\because f(z)$ 在 $B$ 内处处解析

∴ 由有关定理知, $f(z)$ 有各阶导数,且仍为解析函数

$\therefore f^{\prime}(z)$ 在 $B$ 内处处解析

$\frac{f'(z)}{f(z)}$ 在 $B$ 内处处解析

∴ 由柯西 - 古萨定理， $\oint_{C}\frac{f'(z)}{f(z)}\mathrm{d}z=0$ 

20. 试说明柯西-古萨基本定理中的 $C$ 为什么可以不是简单闭曲线？

解 若 $C$ 不是简单闭曲线, 如打结有交点即 $C = C_{1}^{-} + C_{2}$ , 其中 $C_{1}^{-}, C_{2}$ 如图3-12 $\because C$ 在 $B$ 内, $f(z)$ 在 $B$ 内解析 $\therefore f(z)$ 在 $C_{1}, C_{2}$ 上及内均解析

∴ 由柯西 - 古萨定理

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/e9c859e274a8c5426f5a623573a4bd20b373e51c8b3f2a5047301b1fdf260a8b.jpg)


$$
\oint_ {c _ {1} ^ {-}} f (z) \mathrm{d} z = 0
$$

图3-12

$$
\oint_ {c _ {2}} f (z) \mathrm{d} z = 0
$$

$$
\therefore \oint_ {c} = \oint_ {c _ {1} ^ {-}} + \oint_ {c _ {2}} = 0
$$

$$
\therefore \oint_ {c} f (z) \mathrm{d} z = 0
$$

21. 设 $f(z)$ 在区域 $D$ 内解析, $C$ 为 $D$ 内的任意一条正向简单闭曲线, 证明: 对在 $D$ 内但不在 $C$ 上的任意一点 $z_0$ , 等式

$$
\oint_ {c} \frac {f ^ {\prime} (z)}{z - z _ {0}} \mathrm{d} z = \oint_ {c} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z
$$

成立。

证明 $\because f(z)$ 在 $D$ 内解析

$\therefore f'(z)$ 在 $D$ 内解析

$\because C$ 为 $D$ 内任一正向简单曲线，任取 $z_0 \in D$ ，且 $z_0$ 在 $C$ 内由柯西积分公式：

$$
f ^ {\prime} (z _ {0}) = \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {f ^ {\prime} (z)}{z - z _ {0}} \mathrm{d} z
$$

由有关定理

$$
\begin{array}{r l} f ^ {\prime} (z _ {0}) & = \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z \\ & \Rightarrow \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {f ^ {\prime} (z)}{z - z _ {0}} \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z \\ & \Rightarrow \oint_ {c} \frac {f ^ {\prime} (z)}{z - z _ {0}} \mathrm{d} z = \oint_ {c} \frac {f (z) \mathrm{d} z}{(z - z _ {0}) ^ {2}}. \end{array}
$$

22. 如果 $\varphi(x, y)$ 和 $\psi(x, y)$ 都具有二阶连续偏导数，且适合拉普拉斯方程，而 $s = \varphi_y - \psi_x, t = \varphi_x + \psi_y$ ，那末 $s + it$ 是 $x + iy$ 的解析函数。

证明 $\because s = \varphi_y - \psi_x t = \varphi_x + \psi_y$ 

$$
\begin{array}{r l} \therefore \frac {\partial s}{\partial x} & = \varphi_ {y x} - \psi_ {x x}, \frac {\partial s}{\partial y} = \varphi_ {y y} - \psi_ {x y} \\ \frac {\partial t}{\partial x} & = \varphi_ {z z} + \psi_ {y z}, \frac {\partial t}{\partial y} = \varphi_ {x y} + \psi_ {y y} \end{array}
$$

$\because \varphi, \psi$ 都具有二阶连续偏导数，且满足 Laplace 方程

$$
\begin{array}{r l} & {\therefore \text {有} \varphi_ {y x} = \varphi_ {x y}, \psi_ {x y} = \psi_ {y z}} \\ & {\qquad \varphi_ {z x} + \varphi_ {y y} = 0, \psi_ {z x} + \psi_ {y y} = 0} \\ & {\therefore \frac {\partial s}{\partial x} = \frac {\partial t}{\partial y}, \frac {\partial s}{\partial y} = - \frac {\partial t}{\partial x}} \end{array}
$$

又 $\because s, t$ 具有一阶连续偏导数

$\therefore s + it$ 是 $x + iy$ 解析函数。

23. 设 $u$ 为区域 $D$ 内的调和函数及 $f = \frac{\partial u}{\partial x} - i\frac{\partial u}{\partial y}$ , 问 $f$ 是不是 $D$ 内的解析函数? 为什么?

解 是， $\because f = \frac{\partial u}{\partial x} -\mathrm{i}\frac{\partial u}{\partial y} = U + \mathrm{i}V$ 

$$
\therefore \frac {\partial U}{\partial x} = u _ {x x}, \frac {\partial U}{\partial y} = u _ {x y}
$$

$$
\frac {\partial V}{\partial x} = - u _ {y x}, \frac {\partial V}{\partial y} = - u _ {y y}
$$

又由 $u_{xx} + u_{yy} = 0$ 

$$
\therefore \frac {\partial U}{\partial x} = \frac {\partial V}{\partial y}, \frac {\partial U}{\partial y} = - \frac {\partial V}{\partial x}
$$

$\therefore f$ 是 $D$ 内的解析函数。

24. 函数 $v = x + y$ 是 $u = x + y$ 的共轭调和函数吗？为什么？

解 不是，∵u,v为调和函数。

但 $f(z) = (x + y) + \mathrm{i}(x + y)$ 并不解析

$$
\begin{array}{r l} & \because u = v = x + y \\ & u _ {x} = 1, u _ {x x} = 0, u _ {y} = 1, u _ {y y} = 0 \\ & \therefore u _ {x x} + u _ {y y} = v _ {x x} + v _ {y y} = 0. \end{array}
$$

$\therefore u, v$ 为调和函数，

但 $f(z) = (x + y) + \mathrm{i}(x + y) = u + \mathrm{i}v$ 

$$
\frac {\partial u}{\partial x} = 1 = \frac {\partial v}{\partial y} \quad \frac {\partial u}{\partial y} = 1 = \frac {\partial v}{\partial x}
$$

不同时满足 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \quad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 即 $f(z)$ 不解析

$\therefore u, v$ 不是共轭调和函数。

25. 设 $u$ 和 $v$ 都是调和函数, 如果 $v$ 是 $u$ 的共轭调和函数, 那末 $u$ 也是 $v$ 的共轭调和函数。这句话对吗? 为什么?

解 不对，∵u,v都调和。

$$
\therefore u _ {x x} + u _ {y y} = v _ {x x} + v _ {y y} = 0.
$$

$\because v$ 是 $u$ 的共轭调和函数

$$
\therefore u _ {x} = v _ {y}, u _ {y} = - v _ {x}
$$

但若 $u$ 也是 $\pmb{v}$ 的共轭调和函数，

$$
v _ {x} = u _ {y}, v _ {y} = - u _ {x}
$$

由此得 $u_{x} = u_{y} = 0 \Rightarrow u = C_{1}$ $v_{x} = v_{y} = 0 \Rightarrow v = C_{2}$ 

即当 u, v 为常数时，互为共轭，除此情况则命题不成立。

26. 证明: 一对共轭调和函数的乘积仍为调和函数。

证明 设 $u, v$ 是一对共轭调和函数：

$$
\therefore u _ {x x} + u _ {y y} = v _ {x x} + v _ {y y} = 0
$$

$$
\text {且} u _ {x} = v _ {y}, u _ {y} = - v _ {x}
$$

$$
\because (u v) _ {x} = u _ {x} v + u v _ {x}
$$

$$
\begin{array}{r l} (u v) _ {x x} & = u _ {x x} v + u _ {x} v _ {x} + u _ {x} v _ {x} + u v _ {x x} \\ & = u _ {x x} v + 2 u _ {x} v _ {x} + u v _ {x x} \end{array}
$$

同理 $(uv)_{yy} = u_{yy}v + 2u_yv_y + uv_{yy}$ 

$$
\begin{array}{r l} & {\therefore (u v) _ {x x} + (u v) _ {y y}} \\ & {\quad = u _ {x x} v + 2 u _ {x} v _ {x} + u v _ {x x} + u _ {y y} v + 2 u _ {y} v _ {y} + u v _ {y y}} \\ & {\quad = v (u _ {x x} + u _ {y y}) + 2 (u _ {x} v _ {x} + u _ {y} v _ {y}) + v (v _ {x x} + v _ {y y})} \\ & {\quad = 0} \end{array}
$$

$$
\therefore (u v) _ {x x} + (u v) _ {y y} = 0
$$

$\therefore(uv)$ 仍为调和函数。

27. 如果 $f(z) = u + \mathrm{i}v$ 是一解析函数，试证：

(1) $\overline{\mathrm{i}f(z)}$ 也是解析函数；

证明 $\because \overline{\mathrm{i}f(z)} = \overline{\mathrm{i}(u + \mathrm{i}v)} = \overline{\mathrm{i}(u - \mathrm{i}v)} = \overline{v + \mathrm{i}u} = v - \mathrm{i}u$ 

$$
\because f (z) = u + \mathrm{i} v \text {解析}
$$

$$
\therefore \frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

$$
\therefore \frac {\partial v}{\partial x} = \frac {\partial (- u)}{\partial y}
$$

$$
\frac {\partial v}{\partial y} = - \frac {\partial (- u)}{\partial x}
$$

∴ $\overline{if(z)}$ 也是解析函数。

(2) $-u$ 是 $v$ 的共轭调和函数；

$\because f(z) = u + \mathrm{i}v$ 是解析函数

$\therefore u, v$ 均为调和函数

$\therefore -u, v$ 也是调和函数

为证 $-u$ 是 $v$ 的共轭调和函数

只须证: $f(z)=v-iu$ 是解析函数

由(1)可知 $f(z) = v - \mathrm{i}u = \overline{\mathrm{i}f(z)}$ 解析

$\therefore -u$ 是 $v$ 的共轭调和函数.

$$
\frac {\partial^ {2} | f (z) | ^ {2}}{\partial x ^ {2}} + \frac {\partial^ {2} | f (z) | ^ {2}}{\partial y ^ {2}} = 4 (u _ {x} ^ {2} + v _ {x} ^ {2}) = 4 | f ^ {\prime} (z) | ^ {2}
$$

设 $f(z) = u + \mathrm{i}v$ 则 $|f(z)|^2 = u^2 + v^2$ 

$\because f(z)$ 在 $D$ 内解析

$\therefore f(z)$ 在 $D$ 内任意阶导数存在

于是 $\frac{\partial}{\partial x} |f(z)|^2 = 2u\frac{\partial u}{\partial x} + 2v\frac{\partial v}{\partial x}$ 

$$
\frac {\partial^ {2}}{\partial x ^ {2}} | f (z) | ^ {2} = 2 u \frac {\partial^ {2} u}{\partial x ^ {2}} + 2 v \frac {\partial^ {2} v}{\partial x ^ {2}} + 2 \left(\frac {\partial u}{\partial x}\right) ^ {2} + 2 \left(\frac {\partial v}{\partial x}\right) ^ {2}
$$

同理 $\frac{\partial^2}{\partial y^2} |f(z)|^2 = 2u\frac{\partial^2u}{\partial y^2} + 2v\frac{\partial^2v}{\partial y^2} + 2\left(\frac{\partial u}{\partial y}\right)^2 + 2\left(\frac{\partial v}{\partial y}\right)^2$ 

$\because f(z)$ 在 $D$ 内解析

$\therefore u, v$ 均为调和函数，即 $u_{xx} + u_{yy} = v_{xx} + v_{yy} = 0$ 

且满足柯西-黎曼方程， $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y},\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 

$$
\begin{array}{r l} & {\therefore \left(\frac {\mathcal {F}}{\partial x ^ {2}} + \frac {\mathcal {F}}{\partial y ^ {2}}\right) | f (z) | ^ {2}} \\ & {\qquad = 2 u \left(\frac {\mathcal {F} u}{\partial x ^ {2}} + \frac {\mathcal {F} u}{\partial y ^ {2}}\right) + 2 v \left(\frac {\mathcal {F} v}{\partial x ^ {2}} + \frac {\mathcal {F} v}{\partial y ^ {2}}\right) + 2 \left[ \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial u}{\partial y}\right) ^ {2} \right]} \\ & {\qquad + 2 \left[ \left(\frac {\partial v}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial y}\right) ^ {2} \right]} \\ & {\qquad = 2 \left[ \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2} + \left(\frac {\partial u}{\partial x}\right) ^ {2} \right]} \\ & {\qquad = 4 \left[ \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2} \right]} \\ & {\because f ^ {\prime} (z) = u _ {x} + i v _ {x} \quad | f ^ {\prime} (z) | ^ {2} = u _ {x} ^ {2} + v _ {x} ^ {2}} \\ & {\therefore \left(\frac {\mathcal {F}}{\partial x ^ {2}} + \frac {\mathcal {F}}{\partial y ^ {2}}\right) ^ {2} | f (z) | ^ {2} = 4 | f ^ {\prime} (z) | ^ {2}} \end{array}
$$

28. 证明: $u = x^{2} - y^{2}$ 和 $v = \frac{y}{x^{2} + y^{2}}$ 都是调和函数, 但是 $u + iv$ 不是解机函数。

证明 $\because \frac{\partial u}{\partial x} = 2x$ 

$$
\frac {\partial v}{\partial y} = \frac {(x ^ {2} + y ^ {2}) - 2 y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

$$
\frac {\partial u}{\partial x ^ {2}} = 2, \frac {\partial v}{\partial y ^ {2}} = \frac {- 2 y ^ {3}}{(x ^ {2} + y ^ {2}) ^ {3}}
$$

$$
\frac {\partial u}{\partial y} = - 2 y, \frac {\partial v}{\partial x} = \frac {- 2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

$$
\frac {\partial^ {2} u}{\partial y ^ {2}} = - 2, \frac {\partial^ {2} v}{\partial x ^ {2}} = \frac {2 y ^ {3}}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

$$
\because \frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = \frac {\partial^ {2} v}{\partial y ^ {2}} + \frac {\partial^ {2} v}{\partial x ^ {2}} = 0
$$

$\therefore u$ 是 $z$ 平面上的调和函数

$v$ 是 $z$ 平面上除去 $z \neq 0$ 的调和函数。

但 $\frac{\partial u}{\partial x} \neq \frac{\partial v}{\partial y}$ 

$\therefore f(z) = u + \mathrm{i}v$ 不是解析函数。

29. 求具有下列形式的所有调和函数 $u$ :

(1) $u = f(ax + by), a$ 与 $b$ 为常数；

(2) $u = f\left(\frac{y}{x}\right)$ . [提示: (1) 令 $t = ax + by$ , 因 $u_{xx} + u_{yy} = 0$ , 从而有 $f''(t) = 0$ ; (2) 令 $t = \frac{y}{x}]$ 

$$
\begin{array}{r l} & {\text {解} \quad (1) u = f (a x + b y)} \\ & {\text {设} t = a x + b y} \\ & {\therefore u = f (t)} \\ & {\qquad u _ {x} = f ^ {\prime} (t) a, u _ {x x} = a ^ {2} f ^ {\prime \prime} (t)} \\ & {\qquad u _ {y} = f ^ {\prime} (t) b, u _ {y y} = b ^ {2} f ^ {\prime \prime} (t)} \end{array}
$$

$\because u$ 为调和函数 $\therefore u_{xx} + u_{yy} = 0$ 

$$
f ^ {\prime \prime} (t) a ^ {2} + f ^ {\prime \prime} (t) b ^ {2} = 0 \quad f ^ {\prime \prime} (t) (a ^ {2} + b ^ {2}) = 0
$$

$$
\therefore f ^ {\prime \prime} (t) = 0, \quad f ^ {\prime} (t) = C _ {1}, \quad f (t) = C _ {1} t + C _ {2}
$$

$$
\therefore u = f (t) = f (a x + b y) = C _ {1} (a x + b y) + C _ {2}
$$

$$
(2) u = f (\frac {y}{x}), \quad \text { 设 } t = \frac {y}{x} \quad u = f (t)
$$

$$
u _ {x} = - f ^ {\prime} (t) \frac {y}{x ^ {2}}, u _ {x x} = f ^ {\prime \prime} (t) (- \frac {y}{x ^ {2}}) (- \frac {y}{x ^ {2}}) + f ^ {\prime} (t) \frac {2 y}{x ^ {2}}
$$

$$
u _ {y} = f ^ {\prime} (t) \frac {1}{x}, \quad u _ {y y} = f ^ {\prime \prime} (t) \frac {1}{x} \frac {1}{x} = f ^ {\prime \prime} (t) \frac {1}{x ^ {2}}
$$

$\because u$ 为调和函数

$$
\begin{array}{l} \therefore u _ {x x} + u _ {y y} = 0 \\ \therefore f ^ {\prime \prime} (t) \left(\frac {- y}{x ^ {2}}\right) ^ {2} + f ^ {\prime} (t) \frac {2 y}{x ^ {3}} + f ^ {\prime \prime} (t) \frac {1}{x ^ {2}} = 0 \end{array}
$$

$$
\begin{array}{l} {f ^ {\prime \prime} (t) [ y ^ {2} + x ^ {2} ] + f ^ {\prime} (t) 2 x y = 0} \\ {\therefore y = t x} \\ {\therefore f ^ {\prime \prime} (t) [ (t x) ^ {2} + x ^ {2} ] + f ^ {\prime} (t) \cdot (x t) \cdot 2 x = 0} \\ {f ^ {\prime \prime} (t) (t ^ {2} + 1) + f ^ {\prime} (t) 2 t = 0} \\ {\frac {f ^ {\prime \prime} (t)}{f ^ {\prime} (t)} = - \frac {2 t}{t ^ {2} + 1}.} \end{array}
$$

两边取不定积分：

$$
\begin{array}{l} \int \frac {f ^ {\prime \prime} (t)}{f ^ {\prime} (t)} \mathrm{d} t = - \int \frac {2 t}{t ^ {2} + 1} \mathrm{d} t \\ \ln f ^ {\prime} (t) = - \ln (t ^ {2} + 1) + \ln C _ {1} = \ln \frac {1}{t ^ {2} + 1} + \ln C _ {1} \\ f ^ {\prime} (t) = \frac {C _ {1}}{t ^ {2} + 1} \\ \int f ^ {\prime} (t) \mathrm{d} t = \int C _ {1} \frac {1}{t ^ {2} + 1} \mathrm{d} t \\ f (t) = C _ {1} \mathrm{arctg} t + C _ {2} \\ \therefore u = f (\frac {y}{x}) = C _ {1} \mathrm{arctg} \frac {y}{x} + C _ {2} \end{array}
$$

30. 由下列各已知调和函数求解析函数 $f(z) = u + \mathrm{i}v$ .

(1) $u = (x - y)(x^2 + 4xy + y^2)$ ; 

解 方法一

$$
\begin{array}{r l} & u _ {x} = x ^ {2} + 4 x y + y ^ {2} + (x - y) (2 x + 4 y) \\ & u _ {y} = - (x ^ {2} + 4 x y + y ^ {2}) + (x - y) (4 x + 2 y) \\ & u _ {x x} = 2 x + 4 y + 2 x + 4 y + (x - y) \cdot 2 = 6 (x + y) \\ & u _ {y y} = - (4 x + 2 y) + (- 1) (4 x + 2 y) + (x - y) \cdot 2 \\ & = - 6 (x + y) \end{array}
$$

$$
\therefore u _ {x x} + u _ {y y} = 0
$$

即 $u(x,y)$ 是 $z$ 平面上的调和函数

$\because f(z)=u+iv$ 为解析函数

$$
\begin{array}{r l} & \therefore \frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} \\ & d v = \frac {\partial v}{\partial x} d x + \frac {\partial v}{\partial y} d y \end{array}
$$

$$
\begin{array}{r l} \therefore v (x, y) & = \int_ {(0, 0)} ^ {(x, y)} \left(\frac {\partial v}{\partial x} \mathrm{d} x + \frac {\partial v}{\partial y} \mathrm{d} y\right) + C \\ & = \int_ {(0, 0)} ^ {(x, y)} \left(- \frac {\partial u}{\partial y} \mathrm{d} x + \frac {\partial u}{\partial x} \mathrm{d} y\right) + C \\ & = \int_ {(0, 0)} ^ {(x, y)} - [ - (x ^ {2} + 4 x y + y ^ {2}) + (x - y) (4 x + 2 y) ] \mathrm{d} x \\ & \quad + [ (x ^ {2} + 4 x y + y ^ {2}) + (x - y) (2 x + 4 y) ] \mathrm{d} y + C \\ & = \int_ {0} ^ {x} 3 x ^ {2} \mathrm{d} x + \int_ {0} ^ {y} (3 x ^ {2} + 6 x y - 3 y ^ {2}) \mathrm{d} y + C \\ & = - x ^ {3} + 3 x ^ {2} y + 3 x y ^ {2} - y ^ {3} + C \end{array}
$$

$$
\begin{array}{r l} \therefore f (z) & = u + \mathrm{i} v \\ & = (x - y) (x ^ {2} + 4 x y + y ^ {2}) \\ & \quad + \mathrm{i} (- x ^ {3} + 3 x ^ {2} y + 3 x y ^ {2} - y ^ {3} + C) \\ & = (x ^ {3} + 3 x ^ {2} y - 3 x y ^ {2} - y ^ {3}) \\ & \quad + \mathrm{i} (- x ^ {3} + 3 x ^ {2} y + 3 x y ^ {2} - y ^ {3}) + \mathrm{i} C \\ & = (1 - \mathrm{i}) (x + \mathrm{i} y) ^ {3} + \mathrm{i} C \\ & = (1 - \mathrm{i}) z ^ {3} + \mathrm{i} C \end{array}
$$

方法二

$$
\begin{array}{r l} f ^ {\prime} (z) & = u _ {x} - \mathrm{i} u _ {y} \\ & = (x ^ {2} + 4 x y + y ^ {2} + 2 x ^ {2} + 4 x y - 2 x y - 4 y ^ {2}) \\ & \quad - \mathrm{i} (- x ^ {2} - 4 x y - y ^ {2} + 4 x ^ {2} - 4 x y + 2 x y - 2 y ^ {2}) \\ & = (3 x ^ {2} - 3 y ^ {2} + 6 x y) - \mathrm{i} (3 x ^ {2} - 3 y ^ {2} - 6 x y) \\ & = (3 x ^ {2} + 6 x y \mathrm{i} - 3 y ^ {2}) - \mathrm{i} (3 x ^ {2} + 6 x y \mathrm{i} - 3 y ^ {2}) \\ & = 3 (x ^ {2} + 2 x y \mathrm{i} - y ^ {2}) - 3 \mathrm{i} (x ^ {2} + 2 x y \mathrm{i} - y ^ {2}) \\ & = 3 (x + \mathrm{i} y) ^ {2} - 3 \mathrm{i} (x + \mathrm{i} y) ^ {2} \\ & = 3 (1 - \mathrm{i}) (x + \mathrm{i} y) ^ {2} \end{array}
$$

$$
\therefore f (z) = (1 - \mathrm{i}) z ^ {3} + \mathrm{i} C
$$

$$
(2) v = \frac {y}{x ^ {2} + y ^ {2}}, f (2) = 0;
$$

解 方法一

$$
\begin{array}{l} \frac {\partial v}{\partial x} = y \frac {- 2 x}{(x ^ {2} + y ^ {2}) ^ {2}} = - \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}} \\ \frac {\partial v}{\partial y} = \frac {(x ^ {2} + y ^ {2}) - y \cdot 2 y}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} \\ \because \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}} \end{array}
$$

$$
\begin{array}{r l} \therefore u (x, y) & = \int \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}} \mathrm{d} y = x \int \frac {\mathrm{d} (x ^ {2} + y ^ {2})}{(x ^ {2} + y ^ {2}) ^ {2}} \\ & = - \frac {x}{x ^ {2} + y ^ {2}} + g (x) \end{array}
$$

$$
\because \frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}
$$

$$
\begin{array}{r l} \therefore \frac {\partial u}{\partial x} & = - \frac {(x ^ {2} + y ^ {2}) - x \cdot 2 x}{(x ^ {2} + y ^ {2}) ^ {2}} + g ^ {\prime} (x) \\ & = - \frac {y ^ {2} - x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} + g ^ {\prime} (x) = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} + g ^ {\prime} (x) \end{array}
$$

即

$$
\begin{array}{r l} \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} + g ^ {\prime} (x) & = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} \\ & \Rightarrow g ^ {\prime} (x) = 0 \Rightarrow g (x) = C \end{array}
$$

$$
\begin{array}{r l} \therefore f (z) & = u + \mathrm{i} v \\ & = - \frac {x}{x ^ {2} + y ^ {2}} + C + \mathrm{i} \frac {y}{x ^ {2} + y ^ {2}} \\ & = C + \frac {- x + \mathrm{i} y}{x ^ {2} + y ^ {2}} = C - \frac {1}{z} \end{array}
$$

$$
\because f (2) = 0 \Rightarrow C = \frac {1}{2}
$$

$$
\therefore f (z) = \frac {1}{2} - \frac {1}{z}
$$

方法二

$$
\begin{array}{r l} & \because v _ {x} = - \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}, \quad v _ {y} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} \\ & f ^ {\prime} (z) = v _ {y} + \mathrm{i} v _ {x} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} - \mathrm{i} \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}} \\ & \qquad = \frac {x ^ {2} - 2 x y \mathrm{i} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {(- x + \mathrm{i} y) ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {1}{z ^ {2}} \end{array}
$$

$$
\therefore f (z) = - \frac {1}{z} + C
$$

$$
\because f (2) = 0 \Rightarrow C = \frac {1}{2}
$$

$$
\therefore f (z) = \frac {1}{2} - \frac {1}{z}
$$

$$
(3) u = 2 (x - 1) y, f (2) = - i;
$$

解 方法一

$$
\because u _ {x} = 2 y, u _ {y} = 2 (x - 1)
$$

$$
u _ {x x} = 0, u _ {y y} = 0
$$

$$
\therefore u _ {x x} + u _ {y y} = 0
$$

$\therefore u$ 是 $z$ 平面上的调和函数

由 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 

∴ 其共轭调和函数为

$$
v = \int 2 y \mathrm{d} y = y ^ {2} + g (x)\tag{1}
$$

而

$$
v _ {x} = - u _ {y} = - 2 (x - 1)\tag{2}
$$

由(1)得

$$
v _ {x} = g ^ {\prime} (x)\tag{3}
$$

由(2)(3)得

$$
g ^ {\prime} (x) = 2 - 2 x
$$

$\therefore g(x) = 2x - x^2 + C$ 代入(1)

$$
v = y ^ {2} + 2 x - x ^ {2} + C
$$

$$
\begin{array}{r l} \therefore f (z) & = u + \mathrm{i} v \\ & = 2 (x - 1) y + \mathrm{i} (y ^ {2} + 2 x - x ^ {2} + C) \\ & = - \mathrm{i} [ \mathrm{i} 2 x y - \mathrm{i} 2 y + x ^ {2} - 2 x - y ^ {2} - C ] \\ & = - \mathrm{i} [ (x + \mathrm{i} y) ^ {2} - 2 (x + \mathrm{i} y) - C ] \\ & = - \mathrm{i} [ (z - 1) ^ {2} ] + (1 + C) \mathrm{i} \end{array}
$$

$$
\because f (2) = - \mathrm{i}
$$

$$
\therefore - \mathrm{i} (2 - 1) ^ {2} + (1 + C) \mathrm{i} = - \mathrm{i} \Rightarrow C = - 1
$$

$$
\therefore f (z) = - \mathrm{i} (z - 1) ^ {2}
$$

方法二 $u_{x} = 2y, u_{y} = 2(x - 1)$ 

$$
\begin{array}{r l} \therefore f ^ {\prime} (z) & = u _ {z} - \mathrm{i} u _ {y} = 2 y - \mathrm{i} [ 2 (x - 1) ] \\ & = - \mathrm{i} (2 x + 2 y \mathrm{i}) + \mathrm{i} \\ & = - 2 \mathrm{i} (x + \mathrm{i} y) + \mathrm{i} \\ & = - \mathrm{i} 2 z + 2 \mathrm{i} \end{array}
$$

$$
\therefore f (z) = - \mathrm{i} z ^ {2} + 2 \mathrm{i} z + C
$$

$$
\because f (2) = - \mathrm{i}, \therefore C = - \mathrm{i}
$$

$$
\begin{array}{r l} \therefore f (z) & = - \mathrm{i} z ^ {2} + 2 \mathrm{i} z - \mathrm{i} \\ & = - \mathrm{i} (z ^ {2} - 2 z + 1) \\ & = - \mathrm{i} (z - 1) ^ {2} \end{array}
$$

$$
(4) v = \operatorname{arctg} \frac {y}{x}, x > 0
$$

解

$$
\because v _ {x} = \frac {- \frac {y}{x ^ {2}}}{1 + (\frac {y}{x}) ^ {2}} = - \frac {y}{x ^ {2} + y ^ {2}}
$$

$$
v _ {y} = \frac {\frac {1}{x}}{1 + (\frac {y}{x}) ^ {2}} = \frac {x}{x ^ {2} + y ^ {2}}
$$

由

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = \frac {x}{x ^ {2} + y ^ {2}}
$$

$$
\therefore u = \int \frac {x}{x ^ {2} + y ^ {2}} \mathrm{d} x = \frac {1}{2} \int \frac {\mathrm{d} (x ^ {2} + y ^ {2})}{x ^ {2} + y ^ {2}} = \frac {1}{2} \ln (x ^ {2} + y ^ {2}) + g (y)
$$

又由

$$
\frac {\partial v}{\partial x} = - \frac {\partial u}{\partial y}
$$

$$
\begin{array}{l} \frac {\partial u}{\partial y} = \frac {1}{2} \cdot \frac {2 y}{x ^ {2} + y ^ {2}} + g ^ {\prime} (y) = \frac {y}{x ^ {2} + y ^ {2}} + g ^ {\prime} (y) \\ \therefore - \frac {y}{x ^ {2} + y ^ {2}} = - \left[ \frac {y}{x ^ {2} + y ^ {2}} + g ^ {\prime} (y) \right] \\ \therefore g ^ {\prime} (y) = 0 \Rightarrow g (y) = C \\ \therefore u (x, y) = \frac {1}{2} \ln (x ^ {2} + y ^ {2}) + C \end{array}
$$

$$
\begin{array}{r l} \therefore f (z) & = u + \mathrm{i} v \\ & = \frac {1}{2} \ln (x ^ {2} + y ^ {2}) + C + \operatorname{iarctg} \frac {y}{x} \\ & = \ln (x ^ {2} + y ^ {2}) ^ {\frac {1}{2}} + C + \operatorname{iarctg} \frac {y}{x} \\ & = \ln | z | + \operatorname{iarctg} z + C = \operatorname{Ln} z + C \end{array}
$$

31. 设 $v = \mathrm{e}^{px}\sin y$ ，求 $p$ 的值使 $v$ 为调和函数，并求出解析函数 $f(z) = u + iv$ 

解 $v$ 为调和函数 $\therefore \frac{\partial^2 v}{\partial x^2} + \frac{\partial^2 v}{\partial y^2} = 0$ 

$$
\frac {\partial v}{\partial x} = p \mathrm{e} ^ {p x} \sin y, \frac {\partial^ {2} v}{\partial x ^ {2}} = p ^ {2} \mathrm{e} ^ {p x} \sin y.
$$

$$
\frac {\partial v}{\partial y} = \mathrm{e} ^ {p x} \cos y, \frac {\partial^ {2} v}{\partial y ^ {2}} = - \mathrm{e} ^ {p x} \sin y
$$

$$
\begin{array}{l} \frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = p ^ {2} \mathrm{e} ^ {p x} \sin y - \mathrm{e} ^ {p x} \sin y = 0 \\ (p ^ {2} - 1) \mathrm{e} ^ {p x} \sin y = 0 \end{array}
$$

$p^2 = 1$ ，即当 $p = \pm 1$ 时， $\pmb{v}$ 为调和函数

(1) 当 $p = 1$ 时, $v = \mathrm{e}^{x}\sin y$ $v_{x} = \mathrm{e}^{x}\sin y, v_{y} = \mathrm{e}^{x}\cos y$ $\therefore f'(z) = v_{y} + \mathrm{i}v_{z}$ $= \mathrm{e}^{x}\cos y + \mathrm{i}e^{x}\sin y = \mathrm{e}^{x}(\cos y + \mathrm{i}\sin y)$ $= \mathrm{e}^{x} \cdot \mathrm{e}^{\mathrm{i}y} = \mathrm{e}^{x + \mathrm{i}y} = \mathrm{e}^{z}$ $\therefore f(z) = \mathrm{e}^{z} + C_{1}$ 

(2) 当 $p = -1$ 时, $v = \mathrm{e}^{-x}\sin y$ $v_y = \mathrm{e}^{-x}\cos y = u_x$ $\therefore u = \int u_x \mathrm{d}x = \int \mathrm{e}^{-x}\cos y \mathrm{d}x = -\mathrm{e}^{-x}\cos y + C_2(y)$ $u_y = \mathrm{e}^{-x}\sin y + C_2'(y) = -v_x = \mathrm{e}^{-x}\sin y$ $\therefore C_2'(y) = 0 \Rightarrow C_2(y) = C_2$ $\therefore u = -\mathrm{e}^{-x}\cos y + C_2$ $\therefore f(z) = u + \mathrm{i}v = -\mathrm{e}^{-x}\cos y + C_2 + \mathrm{i}\mathrm{e}^{-x}\sin y$ $= -\mathrm{e}^{-x} (\cos (-y) + \mathrm{i}\sin (-y)) + C_2$ $= -\mathrm{e}^{-(x + \mathrm{i}y)} + C_2 = -\mathrm{e}^{-x} + C_2$ $\therefore f(z) = -\mathrm{e}^{-x} + C_2$ 

32. 如果 $u(x, y)$ 是区域 $D$ 内的调和函数， $C$ 为 $D$ 内以 $z_0$ 为中心的任何一个正向圆周： $|z - z_0| = r$ ，它的内部全含于 $D$ 。试证：

(1) $u(x,y)$ 在 $(x_0,y_0)$ 的值等于 $u(x,y)$ 关圆周 $C$ 上的平均值，即

$$
u (x _ {0}, y _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (x _ {0} + r \cos \varphi , y _ {0} + r \sin \varphi) \mathrm{d} \varphi ;
$$

(2) $u(x,y)$ 在 $(x_0,y_0)$ 的值等于 $u(x,y)$ 在圆域 $|z - z_0|\leqslant r_0$ 上的平均值。

即

$$
u (x _ {0}, y _ {0}) = \frac {1}{\pi r _ {0} ^ {2}} \int_ {0} ^ {r _ {0}} \int_ {0} ^ {2 \pi} u (x _ {0} + r \cos \varphi , y _ {0} + r \sin \varphi) r d \varphi d r
$$

提示: 利用平均值公式(3.5.3)。

证明 (1) 令 $z = z_0 + \mathrm{re}^{i\theta}$ , 利用柯西积分公式

$$
\begin{array}{r l} f (z _ {0}) & = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {f (z _ {0} + r e ^ {\mathrm{i} \theta})}{r e ^ {\mathrm{i} \theta}} r e ^ {\mathrm{i} \theta} \cdot \mathrm{id} \theta \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + r e ^ {\mathrm{i} \theta}) \mathrm{d} \theta \end{array}
$$

从而 $u(x_0,y_0) + \mathrm{i}v(x_0,y_0)$ 

$$
\begin{array}{l} = \frac {\mathrm{id} \theta}{R ^ {2} - R r e ^ {\mathrm{i} (\theta - \varphi)} - R r e ^ {\mathrm{i} (\varphi - \theta)} + r ^ {2}} \\ = \frac {\mathrm{id} \theta}{R ^ {2} - 2 R r \cos (\theta - \varphi) + r ^ {2}} \end{array}
$$

由上题结论

$$
\begin{array}{r l} f (z) & = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {(R ^ {2} - z \overline {{z}}) f (\zeta)}{(\zeta - z) (R ^ {2} - \zeta \overline {{z}})} \mathrm{d} \zeta \\ f (z) & = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} (R ^ {2} - r ^ {2}) f (R e ^ {\mathrm{i} \theta}) \cdot \frac {\mathrm{id} \theta}{R ^ {2} - 2 R r \cos (\theta - \varphi) + r ^ {2}} \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {(R ^ {2} - r ^ {2}) f (R e ^ {\mathrm{i} \theta})}{R ^ {2} - 2 R r \cos (\theta - \varphi) + r ^ {2}} \mathrm{d} \theta \end{array}
$$

令 $f(z) = u(x,y) + iv(x,y)$ ，对上式两边做比较，取其实部

$$
\begin{array}{r l} u (x, y) & = u (r \cos \varphi , r \sin \varphi) \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {(R ^ {2} - r ^ {2}) u (R \cos \theta , R \sin \theta)}{R ^ {2} - 2 R r \cos (\theta - \varphi) + r ^ {2}} d \theta \end{array}
$$

*36. 设 $f(z)$ 在简单闭曲线 $C$ 内及 $C$ 上解析，且不恒为常数， $n$ 为正整数。

(1) 试用柯西积分公式证明：

$$
[ f (z) ] ^ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {[ f (\zeta) ] ^ {n}}{\zeta - z} \mathrm{d} \zeta
$$

(2) 设 $M$ 为 $f(\zeta)$ 在 $C$ 上的最大值, $L$ 为 $C$ 的长, $d$ 为 $z$ 到 $C$ 的最短距离, 试用积分估值公式 (3.1.10) 于 (1) 中的等式, 证明不等式:

$$
\left| f (z) \right| \leqslant M \left(\frac {L}{2 \pi d}\right) ^ {\frac {1}{n}}
$$

(3) 令 $n \to +\infty$ , 对 (2) 中的不等式取极限, 证明: $|f(z)| \leqslant M$ 。这个结果表明: 在闭区域内不恒为常数的解析函数的模的最大值只能在区域的边界上取得 (最大模原理)。

根据这一结果可知:在无源无旋的平面稳定非等速的流速场中的流速最大值,即它的复势 $f(z)$ 的模 $|f'(z)|$ ,不能在场的内部取得,只能在场的边界上取得。

证明 (1) 由于 $f(z)$ 在 $C$ 内及 $C$ 上解析, 由解析函数性质知

$g(z) = [f(z)]^{\bullet}$ 在 $C$ 内及 $C$ 上也解析，从而根据柯西积分公式，得

即

$$
\begin{array}{r l} g (z) & = [ f (z) ] ^ {n} = \frac {1}{2 \pi i} \oint_ {c} \frac {g (\zeta)}{\zeta - z} \mathrm{d} \zeta = \frac {1}{2 \pi i} \oint_ {c} \frac {[ f (\zeta) ] ^ {n}}{\zeta - z} \mathrm{d} \zeta \\ & [ f (z) ] ^ {n} = \frac {1}{2 \pi i} \oint_ {c} \frac {[ f (\zeta) ] ^ {n}}{\zeta - z} \mathrm{d} \zeta \end{array}
$$

(2) 由(1)的结论有

$$
\begin{array}{r l} | [ f (z) ] ^ {n} | & = | f (z) | ^ {n} \\ & = \frac {1}{2 \pi} \left| \oint_ {c} \frac {[ f (\zeta) ] ^ {n}}{\zeta - z} d \zeta \right| \leqslant \frac {1}{2 \pi} \oint_ {c} \left| \frac {[ f (\zeta) ] ^ {n}}{\zeta - z} \right| d \zeta \\ & = \frac {1}{2 \pi} \oint_ {c} \frac {| f (\zeta) | ^ {n}}{| \zeta - z |} d \zeta \\ & \leqslant \frac {1}{2 \pi} \cdot \frac {M ^ {n} + L}{d} \quad (| f (\zeta) | \leqslant M, | \zeta - z | \geqslant d) \end{array}
$$

两边开 $n$ 次方， $|f(z)| \leqslant M\left(\frac{L}{2\pi d}\right)^{\frac{1}{n}}$ 

(3) 由于 $\lim_{n\to \infty}\sqrt[n]{a} = 1(a > 0)$ , 从而对 (2) 中不等式两边取极限, 有

$$
\left| f (z) \right| \leqslant M \quad (n \rightarrow \infty)
$$

[Illegible] 

$\lim_{n\to \infty}\cos \frac{n\pi}{2},\lim_{n\to \infty}\sin \frac{n\pi}{2}$ 均不存在 $\therefore \{\alpha_n\}$ 发散  
(5) $a_{n} = \frac{1}{n}\mathrm{e}^{-\frac{n\pi i}{2}}$ $\alpha_{n} = \frac{1}{n}\Big[\cos \Big(-\frac{n\pi}{2}\Big) + \mathrm{i}\sin \Big(-\frac{n\pi}{2}\Big)\Big]$ $= \frac{1}{n}\Big(\cos \frac{n\pi}{2} -\mathrm{i}\sin \frac{n\pi}{2}\Big)$ $\because \left|\sin \frac{n\pi}{2}\right|\leqslant 1,\quad \left|\cos \frac{n\pi}{2}\right|\leqslant 1,\quad \lim_{n\to \infty}\frac{1}{n} = 0$ $\therefore \lim_{n\to \infty}\frac{1}{n}\sin \frac{n\pi}{2} = 0,\quad \lim_{n\to \infty}\frac{1}{n}\cos \frac{n\pi}{2} = 0$ $\therefore \{\alpha_n\}$ 收剑于0

2. 证明：

$$
\lim _ {n \rightarrow \infty} \alpha^ {n} = \left\{\begin{array}{l l}0,&| \alpha | <   1,\\\infty ,&| \alpha | > 1,\\1,&\alpha = 1,\\\text {不存在,} | \alpha | = 1, \alpha \neq 1\end{array}\right.
$$

证明 令 $\alpha = r\mathrm{e}^{\mathrm{i}\theta} = r(\cos \theta +\mathrm{i}\sin \theta)$ 

(1) $|\alpha| < 1$ ，即 $r < 1$ $\alpha^n = r^n (\cos n\theta + \mathrm{i}\sin n\theta)$ $\therefore 0 \leqslant |\alpha^n| \leqslant r^n (|\cos n\theta| + |\mathrm{i}\sin n\theta|) \leqslant 2r^n$ $\lim_{n \to \infty} r^n = 0 \quad (r < 1)$ .

∴ 由两边夹定理， $\lim_{n\to\infty}\left|\alpha^{n}\right|=0$ ，则 $\lim_{n\to\infty}\alpha^{n}=0$ 

(2) $|\alpha| > 1$ ，即 $r > 1$ $\alpha^n = r^n (\cos n\theta + \mathrm{i}\sin n\theta)$ $\lim_{n \to \infty} r^n = \infty (r > 1)$ $\therefore \lim_{n \to \infty} |\alpha^n| = \lim_{n \to \infty} r^n = \infty$ $\therefore \lim_{n \to \infty} \alpha^n = \infty$ 

(3) $\alpha = 1 \Rightarrow r = 1$ ，即 $\alpha = \cos 0 + \mathrm{i}\sin 0$ $\therefore \alpha^{n} = \cos 0n + \mathrm{i}\sin 0n = \cos 0 = 1, \quad \therefore \lim_{n \to \infty} \alpha^{n} = 1$ 

(4) $|\alpha| = 1$ ，但 $\alpha \neq 1$ ，即 $r = 1$ $\alpha = \cos \theta +\mathrm{i}\sin \theta (\theta \neq 0)$ $\therefore \alpha^{*} = \cos n\theta +\mathrm{i}\sin n\theta$ 

但 $\lim_{n\to \infty}\cos n\theta ,\lim_{n\to \infty}\sin n\theta$ 均不存在 $\therefore \lim_{n\to \infty}a^n$ 不存在。

3. 判别下列级数的绝对收敛性与收敛性：
(1) $\sum_{n=1}^{\infty}\frac{i^{n}}{n};$ (2) $\sum_{n=2}^{\infty}\frac{i^{n}}{\ln n};$ (3) $\sum_{n=0}^{\infty}\frac{(6+5i)^{n}}{8^{n}};$ (4) $\sum_{n=0}^{\infty}\frac{\cos in}{2^{n}}$ 

解 (1) $z_{n} = \frac{\mathrm{i}^{n}}{n} = \frac{1}{n}\left(\cos \frac{\pi}{2} +\mathrm{i}\sin \frac{\pi}{2}\right)^{n}$ $= \frac{1}{n}\cdot \left(\cos \frac{n\pi}{2} +\mathrm{i}\sin \frac{n\pi}{2}\right)$ $= \frac{1}{n}\cos \frac{n\pi}{2} +\mathrm{i}\frac{1}{n}\sin \frac{n\pi}{2}$ $\sum_{n = 1}^{\infty}\frac{1}{n}\cos \frac{n\pi}{2} = \sum_{k = 1}^{\infty}\frac{1}{2k} (-1)^{k}$ $\sum_{n = 1}^{\infty}\frac{1}{n}\sin \frac{n\pi}{2} = \sum_{k = 0}^{\infty}\frac{1}{2k + 1}\cdot (-1)^{k}$ 

## 以上两级数均为收敛的交错级数。

## ∴ 原级数收敛

又 $\sum_{n=1}^{\infty}\left|\frac{\mathrm{i}^{n}}{n}\right|=\sum_{n=1}^{\infty}\frac{1}{n}$ , 为调和级数, 发散 $\therefore \sum_{n=1}^{\infty}\frac{\mathrm{i}^{n}}{n}$ 为条件收敛。
(2) $\sum_{n=2}^{\infty}\frac{\mathrm{i}^{n}}{\ln n}$ 令 $z_{n}=\frac{\mathrm{i}^{n}}{\ln n}=\frac{1}{\ln n}\left(\cos\frac{\pi}{2}+\mathrm{i}\sin\frac{\pi}{2}\right)^{n}$ $=\frac{1}{\ln n}\left(\cos\frac{n\pi}{2}+\mathrm{i}\sin\frac{n\pi}{2}\right)$ $\sum_{n=2}^{\infty}\frac{1}{\ln n}\cos\frac{n\pi}{2}=\sum_{k=1}^{\infty}\frac{1}{\ln(2k)}\cdot(-1)^{k}$ $\sum_{n=2}^{\infty}\frac{1}{\ln n}\sin\frac{n\pi}{2}=\sum_{k=1}^{\infty}\frac{1}{\ln(2k+1)}\cdot(-1)^{k}$ 

以上两级数均为收敛的交错级数。

∴ 原级数收敛

又 $\sum_{n = 2}^{\infty}\left|\frac{\mathrm{i}^{n}}{\ln n}\right| = \sum_{n = 2}^{\infty}\frac{1}{\ln n}$ 

$$
\ln n = \ln (1 + n - 1) <   n - 1. (n - 1 > 0)
$$

$$
\therefore \frac {1}{\ln n} > \frac {1}{n - 1}
$$

而 $\sum_{n=2}^{\infty} \frac{1}{n-1}$ 为调和级数, 发散

由比较判别法知： $\sum_{n = 2}^{\infty}\frac{1}{\ln n}$ 发散

∴ $\sum_{n=2}^{\infty}\frac{i^{n}}{\ln n}$ 条件收敛

(3) $\sum_{n=0}^{\infty} \frac{(6 + 5i)^n}{8^n}$ 

令 $z_{n} = \frac{(6 + 5\mathrm{i})^{n}}{8^{n}}$ $\because 6 + 5\mathrm{i} = \sqrt{61} (\cos \theta +\mathrm{i}\sin \theta),\quad \theta = \operatorname {arctg}\frac{5}{6}.$ $\therefore z_n = \left(\frac{\sqrt{61}}{8}\right)^n (\cos n\theta +\mathrm{i}\sin n\theta)$ 

$$
\because | z _ {n} | = \left(\frac {\sqrt {6 1}}{8}\right) ^ {n}
$$

$$
\left| \frac {\sqrt {6 1}}{8} \right| <   1
$$

$\therefore \sum_{n=0}^{\infty}|z_n|$ 收敛

$\therefore \sum_{n=0}^{\infty} \frac{(6 + 5i)^n}{8^n}$ 绝对收敛，因而也收敛。

(4) $\sum_{n=0}^{\infty} \frac{\cos n}{2^n}$ 

令 $z_{n} = \frac{\cos in}{2^{n}} = \frac{1}{2^{n}}\frac{e^{n} + e^{-n}}{2} = \frac{e^{n} + e^{-n}}{2^{n + 1}}$ $= \frac{1}{2}\cdot (\frac{e}{2})^n +\frac{1}{2} (\frac{1}{2e})^n$ ∴ $\sum_{n = 0}^{\infty}\frac{1}{2} (\frac{e}{2})^n$ 发散 $\sum_{n = 0}^{\infty}\frac{1}{2} (\frac{1}{2e})^n$ 收敛

∴ 原级数发散。

4. 下列说法是否正确?为什么?

(1) 每一个幂级数在它的收敛圆周上处处收敛；

(2) 每一个幂级数的和函数在收敛圆内可能有奇点；

(3) 每一个在 $z_0$ 连续的函数一定可以在 $z_0$ 的邻域内展开成泰勒级数。解 (1) 不正确。

在收敛圆内的点处处收敛，而收敛圆周上的点可能收敛，也可能发散。

(2) 不正确。

和函数在收敛圆内处处解析。

(3) 不正确。

每一个在 $z_0$ 解析的函数才一定可以在 $z_0$ 的邻域内展开成泰勒级数。

5. 幂级数 $\sum_{n=0}^{\infty} c_n (z - 2)^n$ 能否在 $z = 0$ 收敛而在 $z = 3$ 发散？

解 不能。

令 $z - 2 = y \Rightarrow \sum_{n=0}^{\infty} c_n y^n$ 

∵ 在 z = 0 收敛 ∴ 在 y = -2 处收敛

即在 $|y| < 2$ 内均绝对收敛

当 $z = 3$ 时， $\because z - 2 = y = 1$ 

$$
\therefore | y | <   2
$$

∴ 在 z = 3 处一定绝对收敛。

6. 求下列幂级数的收敛半径：

(1) $\sum_{n=1}^{\infty} \frac{z^n}{n^p}$ ( $p$ 为正整数);

(2) $\sum_{n=1}^{\infty} \frac{(n!)^{2}}{n^{n}} z^{n}$ 

(3) $\sum_{n=0}^{\infty}(1 + i)^{n}z^{n}$ ; 

(4) $\sum_{n=1}^{\infty} e^{i \frac{\pi}{n}} z^n$ 

(5) $\sum_{n=1}^{\infty} \mathrm{ch}\left(\frac{\mathrm{i}}{n}\right)(z - 1)^n$ ; 

(6) $\sum_{n=1}^{\infty}\left(\frac{z}{\ln i n}\right)^n$ 

解 (1) $c_{n} = \frac{1}{n^{p}}$ 

$$
\therefore \lambda = \lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right| = \lim _ {n \rightarrow \infty} \left(\frac {n}{n + 1}\right) ^ {p} = \lim _ {n \rightarrow \infty} \frac {1}{(1 + \frac {1}{n}) ^ {p}}
$$

$$
\therefore R = \frac {1}{\lambda} = 1
$$

(2) $\sum_{n=1}^{\infty} \frac{(n!)^{2}}{n^{n}} z^{n}$ . 

$$
c _ {n} = \frac {(n !) ^ {2}}{n ^ {n}}
$$

$$
\begin{array}{r l}\lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right|&= \lim _ {n \rightarrow \infty} \frac {[ (n + 1) ! ] ^ {2}}{(n + 1) ^ {n + 1}} \cdot \frac {n ^ {n}}{(n !) ^ {2}}\\&= \lim _ {n \rightarrow \infty} \frac {(n + 1) ^ {2} (n !) ^ {2}}{(n + 1) ^ {n} (n + 1)} \cdot \frac {n ^ {n}}{(n !) ^ {2}}\\&= \lim _ {n \rightarrow \infty} \frac {n + 1}{(\frac {n + 1}{n}) ^ {n}} = \lim _ {n \rightarrow \infty} \frac {(n + 1)}{(1 + \frac {1}{n}) ^ {n}}\\&= \infty \left(\lim _ {n \rightarrow \infty} (n + 1) = \infty , \lim _ {n \rightarrow \infty} (1 + \frac {1}{n}) ^ {n} = e\right)\end{array}
$$

$$
\therefore R = 0
$$

$$
1 + \mathrm{i} = \sqrt {2} \left(\cos \frac {\pi}{4} + \mathrm{i} \sin \frac {\pi}{4}\right) = \sqrt {2} \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}}
$$

$$
c _ {n} = (1 + \mathrm{i}) ^ {n} = (\sqrt {2}) ^ {n} \mathrm{e} ^ {\frac {n \pi}{4} \mathrm{i}}
$$

$$
\lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right| = \lim _ {n \rightarrow \infty} \frac {(\sqrt {2}) ^ {n + 1}}{(\sqrt {2}) ^ {n}} = \sqrt {2}
$$

$$
\therefore R = \frac {1}{\sqrt {2}} = \frac {\sqrt {2}}{2}
$$

$$
\lim _ {n \rightarrow \infty} e ^ {i \frac {\pi}{n}} \cdot z ^ {n} \tag {4}
$$

$$
c _ {n} = \mathrm{e} ^ {\mathrm{i} \frac {\pi}{n}} \quad | c _ {n} | = 1
$$

$$
\lim _ {n \rightarrow \infty} \sqrt [ n ]{| c _ {n} |} = 1
$$

$$
\therefore R = 1
$$

$$
\sum_ {n = 1} ^ {\infty} \mathrm{ch} \left(\frac {\mathrm{i}}{n}\right) (z - 1) ^ {n} \tag {5}
$$

$$
\begin{array}{r l} c _ {n} & = \operatorname{ch} \left(\frac {\mathrm{i}}{n}\right) = \frac {\mathrm{e} ^ {\frac {\mathrm{i}}{n}} + \mathrm{e} ^ {- \frac {\mathrm{i}}{n}}}{2} \\ & = \frac {\cos \frac {1}{n} + \mathrm{i} \sin \frac {1}{n} + \cos (- \frac {1}{n}) + \mathrm{i} \sin (- \frac {1}{n})}{2} \\ & = \cos \frac {1}{n} \\ | c _ {n} | & = | \cos \frac {1}{n} | \end{array}
$$

$$
\therefore \lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right| = \lim _ {n \rightarrow \infty} \left| \frac {\cos \frac {1}{n + 1}}{\cos \frac {1}{n}} \right| = \frac {1}{1} = 1
$$

$$
\therefore R = 1
$$

(6) $\sum_{n=1}^{\infty}\left(\frac{z}{\ln i n}\right)^{n}$ 

$$
\mathrm{Lnin} = \ln | \mathrm{in} | + \mathrm{i} (\operatorname{argin}) = \ln n + \frac {\pi}{2} \mathrm{i}
$$

$$
\therefore | \mathrm{Lnin} | = \left(\ln^ {2} n + \frac {\pi^ {2}}{4}\right) ^ {\frac {1}{2}}
$$

$$
\therefore | c _ {n} | = \frac {1}{| \mathrm{Lnin} | ^ {n}} = \left(\frac {1}{\ln^ {2} n + \frac {\pi^ {2}}{4}}\right) ^ {\frac {n}{2}}
$$

$$
\therefore \lim _ {n \rightarrow \infty} \sqrt [ n ]{\left| c _ {n} \right|} = \lim _ {n \rightarrow \infty} \sqrt [ n ]{\left(\frac {1}{\ln^ {2} n + \frac {\pi^ {2}}{4}}\right) ^ {\frac {n}{2}}} = \lim _ {n \rightarrow \infty} \left(\frac {1}{\ln^ {2} n + \frac {\pi^ {2}}{4}}\right) ^ {\frac {1}{3}} = 0
$$

$$
\therefore R = \infty
$$

7. 如果 $\sum_{n=0}^{\infty} c_n z^n$ 的收敛半径为 $R$ , 证明 $\sum_{n=0}^{\infty} (\operatorname{Rec}_n) z^n$ 的收敛半径 $\geqslant R$ 。

(提示 $|(\operatorname{Rec}_n) z^n| < |c_n||z|^n$ )

证明 $\because \sum_{n=0}^{\infty} c_n z^n$ 收敛

$$
\left| \left[ \operatorname{Re} (c _ {n}) \right] z ^ {n} \right| = \left| \operatorname{Re} (c _ {n}) \right| | z ^ {n} | \leqslant \left| c _ {n} \right| | z | ^ {n}
$$

∴ 由比较判别法知： $\sum_{n=0}^{\infty}\mathrm{Re}(c_{n})z^{n}$ 收敛

$\because \sum_{n=0}^{\infty} c_n z^n$ 的收敛半径为 $R$ 。 $\left|\operatorname{Re}(c_n)\right| \leqslant \left|c_n\right|$ 

$\sum_{n=0}^{\infty} (\mathrm{Re}c_n) z^n$ 的收敛半径为 $R'$ 

$$
\therefore \frac {1}{R} = \lim _ {n \rightarrow \infty} \sqrt [ n ]{| c _ {n} |} \geqslant \lim _ {n \rightarrow \infty} \sqrt [ n ]{| \operatorname{Re} (c _ {n}) |} = \frac {1}{R ^ {\prime}}
$$

$$
\therefore R ^ {\prime} \geqslant R
$$

即 $\sum_{n=0}^{\infty} \mathrm{Re}(c_n) z^n$ 的收敛半径 $R' \geqslant R$ 

8. 证明如果 $\lim_{n\to \infty}\frac{c_{n + 1}}{c_n}$ 存在 $(\neq \infty)$ ，则下列三个幂级数有相同的收敛半径：

$$
\sum_ {n = 0} ^ {\infty} c _ {n} z ^ {n}; \quad \sum_ {n = 0} ^ {\infty} \frac {c _ {n}}{n + 1} z ^ {n + 1}; \quad \sum_ {n = 0} ^ {\infty} n c _ {n} z ^ {n - 1}
$$

证明 (1) $\sum_{n=0}^{\infty} c_n z^n$ 

$\because \lim_{n\to \infty}\left|\frac{c_{n + 1}}{c_n}\right|$ 存在 $\therefore \lambda_1 = \lim_{n\to \infty}\left|\frac{c_{n + 1}}{c_n}\right|$ 

(2) $\sum_{n=0}^{\infty} \frac{c_n}{n+1} z^{n+1}$ 

$$
\begin{array}{r l}\because \lambda_ {2}&= \lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{n + 2} \cdot \frac {n + 1}{c _ {n}} \right|\\&= \lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right| = \lambda_ {1}\\\therefore \lambda_ {1}&= \lambda_ {2}\end{array}
$$

(3) $\sum_{n=0}^{\infty} n c_n z^{n-1}$ 

$$
\begin{array}{r l}\because \lambda_ {3}&= \lim _ {n \rightarrow \infty} \left| \frac {(n + 1) c _ {n + 1}}{n c _ {n}} \right|\\&= \lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1}}{c _ {n}} \right| = \lambda_ {1}.\end{array}
$$

∴ 由(1)、(2) 和(3) 知: $\lambda_{1} = \lambda_{2} = \lambda_{3}$ 

综上可得 $R_{1} = \frac{1}{\lambda_{1}} = R_{2} = \frac{1}{\lambda_{2}} = R_{3} = \frac{1}{\lambda_{3}}$ 

即三个幂级数有相同的收敛半径。

9. 设级数 $\sum_{n=0}^{\infty} c_n$ 收敛，而 $\sum_{n=0}^{\infty} |c_n|$ 发散，证明 $\sum_{n=0}^{\infty} c_n z^n$ 的收敛半径为 1。

$$
\lim _ {n \rightarrow \infty} \left| \frac {c _ {n + 1} z ^ {n + 1}}{c _ {n} z ^ {n}} \right| = \lambda | z | = 1
$$

$$
\therefore | z | = \frac {1}{\lambda}
$$

(1) 若 $0 < \lambda < 1$ 

此时 $|z| > 1 \therefore \lim_{n \to \infty} \left| \frac{c_{n+1}}{c_n} \right| = \lambda < 1$ 

∴ 由判别法知： $\sum_{n=0}^{\infty}|c_{n}|$ 收敛

这与已知 $\sum_{n=0}^{\infty}|c_n|$ 发散矛盾(2)若 $\lambda > 1$ 

$$
\therefore | z | = \frac {1}{\lambda} <   1
$$

又已知 $\sum_{n=0}^{\infty} c_n$ 收敛

∴ $\sum_{n=0}^{\infty}c_{n}z^{n}$ 在 z = 1 处收敛

∴ 在单位圆处仍有收敛点，这与收敛半径相矛盾。

综上可知必有 $\lambda = 1$ 

$$
\therefore R = \frac {1}{\lambda} = 1
$$

10. 如果级数 $\sum_{n=0}^{\infty} c_n z^n$ 在它的收敛圆的圆周上一点 $z_0$ 处绝对收敛，证明它在收敛圆所围的闭区域上绝对收敛。

证明 设 $z$ 为级数 $\sum_{n=0}^{\infty} c_n z^n$ 收敛圆周上的一点，由于在此圆周上点 $z_0$ 绝对收敛，且又有

$$
\left| c _ {n} z ^ {n} \right| = \left| c _ {n} \right| \left| z ^ {n} \right| = \left| c _ {n} \right| \left| z _ {0} ^ {n} \right|
$$

所以，此级数在其收敛圆周上绝对收敛。根据阿贝尔定理可知，满足 $|z| < |z_0|$ 的 $z$ ，此级数必绝对收敛。

综上可知， $\sum_{n = 0}^{\infty}c_nz^n$ 在其收敛圆所围成的闭区域上，绝对收敛。

11. 把下列各函数展开成 z 的幂级数，并指出它们的收敛半径：
(1) $\frac{1}{1+z^{3}}$ ; (2) $\frac{1}{(1+z^{2})^{2}}$ ; (3) $\cos z^{2}$ ;
(4) shz; (5) chz; (6) $e^{z^{2}}\sin z^{2}$ ;

(7) $\mathrm{e}^{\frac{z}{z - 1}};$ (8) $\sin \frac{1}{1 - z}$ 

(提示 $\sin\frac{1}{1-z}=\sin\left(1+\frac{z}{1-z}\right)=\sin1\cos\frac{z}{1-z}+\cos1\sin\frac{z}{1-z})$ 解 (1) $\because\frac{1}{1+z}=1-z+z^{2}-z^{3}+\cdots,|z|<1$ $\therefore\frac{1}{1+z^{3}}=1-z^{3}+z^{6}-z^{9}+\cdots+(-1)^{n}z^{3n}+\cdots$ $|z^{3}|<1$ ∴ $|z|<1$ ∴ R = 1

(2) $\frac{1}{(1+z^{2})^{2}}$ $\because\frac{1}{1+z}=1-z+z^{2}-z^{3}+\cdots,|z|<1$ $\therefore\frac{1}{1+z^{2}}=1-z^{2}+z^{4}+\cdots+(-1)^{n}z^{2n}+\cdots$ $|z^{2}|<1$ 即 $|z|<1$ $\therefore\left(\frac{1}{1+z^{2}}\right)'=\frac{-2z}{(1+z^{2})^{2}}$ $\therefore\frac{1}{(1+z^{2})^{2}}=-\frac{1}{2z}\left(\frac{1}{1+z^{2}}\right)'$ $=1-2z^{2}+3z^{4}-4z^{6}+\cdots$ 

且 $|z| < 1$ 

$R = 1$ 

(3) $\cos z^2$ 

$$
\because \cos z = 1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} - \frac {z ^ {6}}{6 !} + \dots , | z | <   + \infty
$$

(4) shz 

$$
\because \mathrm{sh} z = \frac {\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}}{2}
$$

$$
e ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots , R = + \infty
$$

$$
\mathrm{e} ^ {- z} = 1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {2}}{3 !} + \dots , R = + \infty
$$

$$
\begin{array}{r l} \mathrm{sh} z & = \frac {1}{2} \left[ \left(1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots\right) - \left(1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {3}}{3 !} + \dots\right) \right] \\ & = z + \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} + \dots , R = + \infty \end{array}
$$

(5) chz 

$$
\because \mathrm{ch} z = \frac {\mathrm{e} ^ {x} + \mathrm{e} ^ {- x}}{2}
$$

$$
\begin{array}{r l} \therefore \operatorname{ch} z & = \frac {1}{2} \left[ \left(1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots\right) + \left(1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {3}}{3 !} + \dots\right) \right] \\ & = 1 + \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} + \dots \end{array}
$$

且 $R = +\infty$ 

(6) $\mathbf{e}^{z^2}\sin z^2$ 

$$
\because \mathrm{e} ^ {z ^ {2}} = 1 + z ^ {2} + \frac {z ^ {4}}{2 !} + \frac {z ^ {6}}{3 !} + \dots , (R = + \infty)
$$

$$
\sin z ^ {2} = z ^ {2} - \frac {z ^ {6}}{3 !} + \frac {z ^ {1 0}}{5 !} + \dots
$$

$$
\begin{array}{r l} \therefore \mathrm{e} ^ {z ^ {2}} \sin z ^ {2} & = (1 + z ^ {2} + \frac {z ^ {4}}{2 !} + \frac {z ^ {6}}{3 !} + \dots) \times (z ^ {2} - \frac {z ^ {6}}{3 !} + \frac {z ^ {1 0}}{5 !} - \dots) \\ & = z ^ {2} + z ^ {4} + \frac {z ^ {6}}{3} + \dots \end{array}
$$

且 $R = +\infty$ 

(7) $\mathrm{e}^{\frac{z}{z - 1}}$ 

$$
\begin{array}{r l} \because \frac {z}{z - 1} & = - \frac {z}{1 - z} \\ & = - (z + z ^ {2} + z ^ {3} + \dots) \\ & = - z \sum_ {n = 0} ^ {\infty} z ^ {n} \\ & = - \sum_ {n = 0} ^ {\infty} z ^ {n + 1}, \quad | z | <   1 \end{array}
$$

$$
\begin{array}{r l} & {\therefore \mathrm{e} ^ {\frac {z}{z - 1}} = \mathrm{e} ^ {- (z + z ^ {2} + z ^ {3} + \dots)}} \\ & {\quad = 1 - (z + z ^ {2} + z ^ {3} + \dots) + \frac {1}{2 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {2}} \\ & {\qquad - \frac {1}{3 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {3} + \dots} \\ & {\quad = 1 - z - \frac {1}{2} z ^ {2} - \frac {1}{6} z ^ {3} + \dots , \quad | z | <   1, \text {即} R = 1} \end{array}
$$

(8) $\sin \frac{1}{1 - z}$ 

$$
\begin{array}{r l} \sin \frac {1}{1 - z} & = \sin \left(1 + \frac {z}{1 - z}\right) \\ & = \sin 1 \cos \frac {z}{1 - z} + \cos 1 \sin \frac {z}{1 - z} \end{array}
$$

$$
\because \frac {z}{1 - z} = z + z ^ {2} + z ^ {3} + \dots = \sum_ {n = 0} ^ {\infty} z ^ {n - 1}
$$

且 $|z| < 1$ 

$$
\begin{array}{r l} \therefore \sin \frac {z}{1 - z} & = (z + z ^ {2} + z ^ {3} + \dots) - \frac {1}{3 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {3} \\ & + \frac {1}{5 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {5} + \dots \end{array}
$$

$$
= z + z ^ {2} + \frac {5}{6} z ^ {3} + \dots , | z | <   1
$$

$$
\begin{array}{r l} \cos \frac {z}{1 - z} & = 1 - \frac {1}{2 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {2} \\ & \quad + \frac {1}{4 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {4} + \dots \\ & = 1 - \frac {1}{2} z ^ {2} - z ^ {3} + \dots , | z | <   1. \end{array}
$$

$$
\begin{array}{r l} \therefore \sin \frac {1}{1 - z} & = \sin 1 (1 - \frac {1}{2} z ^ {2} - z ^ {3} + \dots) + \cos 1 (z + z ^ {2} - \frac {5}{6} z ^ {3} + \dots) \\ & = \sin 1 + \cos 1 \cdot z + (\cos 1 - \frac {1}{2} \sin 1) z ^ {2} + (\frac {5}{6} \cos 1 - \sin 1) z ^ {3} \\ & + \dots , | z | <   1, \text {即} R = 1 \end{array}
$$

12. 求下列函数在指定点 $z_0$ 处的泰勒展开式，并指出它们的收敛半径：(1) $\frac{z - 1}{z + 1}, z_0 = 1$ ; (2) $\frac{z}{(z + 1)(z + 2)}, z_0 = 2$ ; (3) $\frac{1}{z^2}, z_0 = -1$ ; (4) $\frac{1}{4 - 3z}, z_0 = 1 + i$ ; (5) $\operatorname{tg} z, z_0 = \frac{\pi}{4}$ ; (6) $\operatorname{arctg} z, z_0 = 0$ 

$$
\because \frac {z - 1}{z + 1} = (z - 1) \frac {1}{(z - 1 + 2)} = \frac {z - 1}{2} \frac {1}{1 + \frac {z - 1}{2}}.
$$

$$
\frac {1}{1 + z} = 1 - z + z ^ {2} - z ^ {3} + \dots , | z | <   1
$$

$$
\begin{array}{r l} \therefore \frac {z - 1}{z + 1} & = \frac {z - 1}{2} \left[ 1 - \frac {z - 1}{2} + \left(\frac {z - 1}{2}\right) ^ {2} - \dots \right. \\ & \quad \left. + (- 1) ^ {n - 1} \left(\frac {z - 1}{2}\right) ^ {n - 1} + \dots \right] \\ & = \frac {z - 1}{2} - \left(\frac {z - 1}{2}\right) ^ {2} + \dots + (- 1) ^ {n - 1} \left(\frac {z - 1}{2}\right) ^ {n} + \dots \\ & = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} \left(\frac {z - 1}{2}\right) ^ {n} = \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n - 1}}{2 ^ {n}} (z - 1) ^ {n} \end{array}
$$

$$
\left| \frac {z - 1}{2} \right| <   1 \Rightarrow | z - 1 | <   2, R = 2
$$

$$
\frac {z}{(z + 1) (z + 2)}, \quad z _ {0} = 2
$$

$$
\frac {z}{(z + 1) (z + 2)} = \frac {1}{2} \left(\frac {4}{z + 2} - \frac {2}{z + 1}\right) = \frac {2}{z + 2} - \frac {1}{z + 1}
$$

$$
\because \frac {1}{z + 2} = \frac {1}{4 + (z - 2)} = \frac {1}{4} \frac {1}{1 + \frac {z - 2}{4}}
$$

$$
= \frac {1}{4} \left[ 1 - \frac {z - 2}{4} + \left(\frac {z - 2}{4}\right) ^ {2} - \dots \right], \left| \frac {z - 2}{4} \right| <   1
$$

$$
\begin{array}{r l} \frac {1}{z + 1} & = \frac {1}{3 + z - 2} = \frac {1}{3} \frac {1}{1 + \frac {z - 2}{3}} \\ & = \frac {1}{3} \left[ 1 - \frac {z - 2}{3} + \left(\frac {z - 2}{3}\right) ^ {2} - \dots \right], \left| \frac {z - 2}{3} \right| <   1 \end{array}
$$

$$
\begin{array}{r l} \therefore \text {原式} & = \frac {2}{4} (1 - \frac {z - 2}{2 ^ {2}} + \frac {1}{2 ^ {2 \cdot 2}} (z - 2) ^ {2} + \dots) \\ & \quad - \frac {1}{3} (1 - \frac {z - 2}{3} + \frac {(z - 2) ^ {2}}{3 ^ {2}} - \dots) \\ & = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (z - 2) ^ {n}}{2 ^ {2 n}} - \frac {1}{3} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (z - 2) ^ {n}}{3 ^ {n}} \\ & = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{2 ^ {2 n + 1}} (z - 2) ^ {n} - \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{3 ^ {n + 1}} (z - 2) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \left(\frac {1}{2 ^ {2 n + 1}} - \frac {1}{3 ^ {n + 1}}\right) (z - 2) ^ {n} \end{array}
$$

$\left|\frac{z - 2}{4}\right| < 1$ 且 $\left|\frac{z - 2}{3}\right| < 1 \Rightarrow |z - 2| < 3$ ，即 $R = 3$ 

$$
\frac {1}{z ^ {2}}, z _ {0} = - 1
$$

$$
\because \left(\frac {1}{z}\right) ^ {\prime} = - \frac {1}{z ^ {2}}
$$

$$
\begin{array}{r l} \therefore \left(\frac {1}{z}\right) ^ {\prime} & = - [ 1 + 2 (z + 1) + 3 (z + 1) ^ {2} \\ & + \dots + n (z + 1) ^ {n - 1} + \dots ], | z + 1 | <   1 \end{array}
$$

$$
\begin{array}{r l} \therefore \frac {1}{z ^ {2}} & = 1 + 2 (z + 1) + \dots + n (z + 1) ^ {n - 1} + \dots \\ & = \sum_ {n = 0} ^ {\infty} (n + 1) (z + 1) ^ {n} \quad \text {且} R = 1 \end{array}
$$

$$
\frac {1}{4 - 3 z}, z _ {0} = 1 + \mathrm{i}
$$

$$
\begin{array}{r l} \because \frac {1}{4 - 3 z} & = \frac {1}{4 - 3 [ z - (1 + i) ] - 3 - 3 i} \\ & = \frac {1}{1 - 3 i - 3 [ z - (1 + i) ]} \end{array}
$$

$$
\begin{array}{l} = \frac {1}{1 - 3 \mathrm{i}} \cdot \frac {1}{1 - \frac {3}{1 - 3 \mathrm{i}} [ z - (1 + \mathrm{i}) ]} \\ = \frac {1}{1 - 3 \mathrm{i}} \left\{1 + \frac {3}{1 - 3 \mathrm{i}} [ z - (1 + \mathrm{i}) ] \right. \\ \left. + \left(\frac {3}{1 - 3 \mathrm{i}}\right) ^ {2} [ z - (1 + \mathrm{i}) ] ^ {2} + \dots \right\} \end{array}
$$

$$
\begin{array}{r l} & {\text {时} \left| \frac {3}{1 - 3 \mathrm{i}} [ z - (1 + \mathrm{i}) ] \right| <   1} \\ & {\therefore \frac {1}{4 - 3 z} = \sum_ {n = 0} ^ {\infty} \frac {3 ^ {n}}{(1 - 3 \mathrm{i}) ^ {n + 1}} [ z - (1 + \mathrm{i}) ] ^ {n}} \\ & {\because \left| \frac {3}{1 - 3 \mathrm{i}} [ z - (1 + \mathrm{i}) ] \right| <   1} \\ & {\Rightarrow | z - (1 + \mathrm{i}) | <   \frac {| 1 - 3 \mathrm{i} |}{3} = \frac {\sqrt {1 0}}{3}} \\ & {\therefore R = \frac {\sqrt {1 0}}{3}} \end{array}
$$

$$
\operatorname{tg} z, z _ {0} = \frac {\pi}{4}
$$

令

$$
\begin{array}{l} f (z) = \operatorname{tg} z, \quad c _ {n} = \frac {f ^ {(n)} (z _ {0})}{n !} \\ \operatorname{tg} \frac {\pi}{4} = 1 \quad (\operatorname{tg} z) ^ {\prime} = \sec^ {2} z \quad (\operatorname{tg} z) ^ {\prime} \Big | _ {\frac {\pi}{4}} = 2 \\ (\operatorname{tg} z) ^ {n} = 2 \sec z \cdot \sec z \cdot \operatorname{tg} z = 2 \sec^ {2} z \operatorname{tg} z \\ (\operatorname{tg} z) ^ {n} \Big | _ {\frac {\pi}{4}} = 4 \\ \therefore c _ {0} = 1, c _ {1} = \frac {2}{1 !} = 2, c _ {2} = \frac {4}{2 !} = 2, \dots \\ (\operatorname{tg} z) ^ {m} = 2 (2 \sec^ {2} z \operatorname{tg} ^ {2} z + \sec^ {4} z) \\ (\operatorname{tg} z) ^ {(3)} \Big | _ {\frac {\pi}{4}} = 2 (4 + 4) = 1 6 \\ \therefore c _ {3} = \frac {1 6}{3 !} = \frac {8}{3} \\ \therefore \operatorname{tg} z = 1 + 2 \left(z - \frac {\pi}{4}\right) + 2 \left(z - \frac {\pi}{4}\right) ^ {2} \\ \qquad + \frac {8}{3} \left(z - \frac {\pi}{4}\right) ^ {3} + \dots \left(R = \frac {\pi}{4}\right) \end{array}
$$

$$
(6) \operatorname{arctg} z, z _ {0} = 0
$$

$$
\because (\operatorname{arctg} z) ^ {\prime} = \frac {1}{1 + z ^ {2}}.
$$

$$
\therefore \operatorname{arctg} z = \int_ {0} ^ {z} \frac {\mathrm{d} z}{1 + z ^ {2}}
$$

$$
\begin{array}{r l} & {\because \frac {1}{1 + z ^ {2}} = 1 - z ^ {2} + z ^ {4} - z ^ {6} + \dots , | z ^ {2} | <   1 \text {即} | z | <   1} \\ & {\therefore \operatorname{arctg} z = \int_ {0} ^ {z} \frac {\mathrm{d} z}{1 + z ^ {2}}} \\ & {\qquad = z - \frac {z ^ {3}}{3} + \frac {z ^ {5}}{5} - \frac {z ^ {7}}{7} + \dots} \\ & {\qquad = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} \frac {z ^ {2 n - 1}}{2 n - 1}, | z | <   1 \therefore R = 1} \end{array}
$$

13. 为什么在区域 $|z| < R$ 内解析且在区间 $(-R, R)$ 取实数值的函数 $f(z)$ 展开成 $z$ 的幂级数时，展开式的系数都是实数？

解 由解析函数展开为泰勒级数的唯一性得: $f(z)$ 在 $|z| < R$ 内的展开式应与 $f(x)$ 在 $|x| < R$ 内展开式一致。 $f(x)$ 在 $|x| < R$ 内展开式的系数是实数。于是, $f(z)$ 在 $|z| < R$ 内展开式系数都是实数。

14. 证明在 $f(z) = \cos \left(z + \frac{1}{z}\right)$ 以 $z$ 的各幂表出的洛朗展开式中的各系数为

$$
c _ {n} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) \cos n \theta d \theta , (n = 0, \pm 1, \pm 2, \dots)
$$

[提示 在对应教材公式(4.4.8)中,取C为 $|z|=1$ ,在此圆上设积分变量 $\zeta=e^{i\theta}$ ,然后证明 $c_{n}$ 的积分的虚部等于零]

证明 $f(z) = \cos \left(z + \frac{1}{z}\right)$ 

$$
\begin{array}{r l}&{c _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {\zeta} \frac {f (\zeta)}{(\zeta - z _ {0}) ^ {n + 1}} \mathrm{d} \zeta}\\&{\text {令} z = \mathrm{e} ^ {\mathrm{i} \theta}}\\&{\mathrm{d} z = \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta}\\&{\theta : 0 \rightarrow 2 \pi}\\&{z _ {0} = 0}\\&{= \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {\cos (\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta})}{(\mathrm{e} ^ {\mathrm{i} \theta}) ^ {n + 1}} \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta}\\&{= \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {\cos (2 \cos \theta)}{\mathrm{e} ^ {\mathrm{i} n \theta}} \mathrm{id} \theta}\\&{= \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) [ \cos n \theta - \mathrm{i} \sin n \theta ] \mathrm{d} \theta}\end{array}
$$

其虚部

由于

$$
- \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) \sin n \theta d \theta
$$

$$
\cos [ 2 \cos (\theta + 2 \pi) ] = \cos (2 \cos \theta)
$$

令

$$
\sin n (\theta + 2 \pi) = \sin (n \theta + 2 n \pi) = \sin n \theta
$$

$$
g (\theta) = \cos (2 \cos \theta) \sin n \theta
$$

$$
\begin{array}{r l} g (\theta + 2 \pi) & = \cos [ 2 \cos (\theta + 2 \pi) ] \sin n (\theta + 2 \pi) \\ & = \cos (2 \cos \theta) \sin n \theta \\ & = g (\theta) \end{array}
$$

$g(\theta)$ 以 $2\pi$ 为周期

又

$$
\begin{array}{r l} g (- \theta) & = \cos [ 2 \cos (- \theta) ] \sin n (- \theta) \\ & = \cos (2 \cos \theta) (- \sin n \theta) \\ & = - \cos (2 \cos \theta) \cdot \sin n \theta \\ & = - g (\theta) \end{array}
$$

$\therefore g(\theta)$ 为奇函数

$\therefore$ 虚部 $= -\frac{1}{2\pi}\int_{0}^{2\pi}g(\theta)\mathrm{d}\theta$ $= -\frac{1}{2\pi}\int_{-\pi}^{\pi}g(\theta)\mathrm{d}\theta = 0$ 

$$
\therefore c _ {n} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) \cos n \theta d \theta \quad (n = 0, \pm 1, \dots)
$$

15. 下列结论是否正确？

用长除法得

$$
\frac {z}{1 - z} = z + z ^ {2} + z ^ {3} + z ^ {4} + \dots ,
$$

$$
\frac {z}{z - 1} = 1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots
$$

因为

$$
\frac {z}{1 - z} + \frac {z}{z - 1} = 0
$$

所以

$$
\dots + \frac {1}{z ^ {3}} + \frac {1}{z ^ {2}} + \frac {1}{z} + 1 + z + z ^ {2} + z ^ {3} + z ^ {4} + \dots = 0.
$$

解 不正确。

$$
\frac {z}{1 - z} = z + z ^ {2} + z ^ {3} + \dots , | z | <   1
$$

$$
\frac {z}{z - 1} = 1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots , | z | > 1
$$

用长除法所得到的两式的取值范围不同,故不能相加。

16. 把下列各函数在指定的圆环域内展开成洛朗级数：

(1) $\frac{1}{(z^2 + 1)(z - 2)}, 1 < |z| < 2$ ; 

(2) $\frac{1}{z(1 - z)^2}, 0 < |z| < 1; 0 < |z - 1| < 1;$ 

(3) $\frac{1}{(z - 1)(z - 2)}, 0 < |z - 1| < 1; 1 < |z - 2| < +\infty;$ 

(4) $\frac{1}{\mathrm{e}^{1 - s}}, 1 < |z| < +\infty$ ; 

(5) $\frac{1}{z^2(z - i)}$ ，在以 $i$ 为中心的圆环域内；

(6) $\sin \frac{1}{1 - z}$ , 在 $z = 1$ 的去心邻域内;

(7) $\frac{(z - 1)(z - 2)}{(z - 3)(z - 4)}, 3 < |z| < 4; 4 < |z| < +\infty$ 

解 (1) $\frac{1}{(z^2 + 1)(z - 2)}, 1 < |z| < 2,$ 

$$
\frac {1}{(z ^ {2} + 1) (z - 2)} = \frac {a}{z + i} + \frac {b}{z + i} + \frac {c}{z - 2}
$$

$$
1 = a (z - \mathrm{i}) (z - 2) + b (z + \mathrm{i}) (z - 2) + c (z ^ {2} + 1)
$$

令 $z = \mathrm{i}$ 则 $1 = 2\mathrm{i}\cdot b(\mathrm{i} - 2)$ 

$$
b = \frac {1}{2 \mathrm{i} (\mathrm{i} - 2)} = \frac {- 1 + 2 \mathrm{i}}{1 0}
$$

$$
z = 2 \Rightarrow 1 = 5 c \quad c = \frac {1}{5}
$$

$$
z = - \mathrm{i} \Rightarrow 1 = - 2 \mathrm{i} (- \mathrm{i} - 2) a
$$

$$
a = \frac {1}{2 \mathrm{i} (\mathrm{i} + 2)} = \frac {- 1 - 2 \mathrm{i}}{1 0}
$$

∴ 当 $1 < |z| < 2$ 时

$$
\begin{array}{r l} \frac {1}{(z ^ {2} + 1) (z - 2)} & = \frac {- 1 - 2 \mathrm{i}}{1 0} \frac {1}{(z + \mathrm{i})} + \frac {- 1 + 2 \mathrm{i}}{1 0} \frac {1}{z - \mathrm{i}} + \frac {1}{5} \frac {1}{z - 2} \\ & = \frac {- 1 - 2 \mathrm{i}}{1 0} \frac {1}{z (1 + \frac {\mathrm{i}}{z})} + \frac {- 1 + 2 \mathrm{i}}{1 0} \frac {1}{z (1 - \frac {\mathrm{i}}{z})} \\ & + \frac {1}{5} (- \frac {1}{2}) \frac {1}{1 - \frac {z}{2}} \\ & = \frac {- 1 - 2 \mathrm{i}}{1 0} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} \mathrm{i} ^ {n}}{z ^ {n + 1}} + \frac {- 1 + 2 \mathrm{i}}{1 0} \sum_ {n = 0} ^ {\infty} \frac {\mathrm{i} ^ {n}}{z ^ {n + 1}}. \end{array}
$$

$$
\begin{array}{r l} & - \frac {1}{1 0} \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}} \\ & = \sum_ {n = 0} ^ {\infty} \left[ \left(\frac {- 1 - 2 i}{1 0}\right) (- 1) ^ {n} + \left(\frac {- 1 + 2 i}{1 0}\right) \right] \frac {i ^ {n}}{z ^ {n + 1}} \\ & - \frac {1}{1 0} \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}} \\ & = \frac {1}{5} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n + 1}}{z ^ {2 n + 1}} + \frac {2}{5} \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n}}{z ^ {2 n + 1}} - \frac {1}{1 0} \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}} \\ & = \frac {1}{5} \left(\dots + \frac {2}{z ^ {4}} + \frac {1}{z ^ {3}} - \frac {2}{z ^ {2}} - \frac {1}{z} - \frac {1}{2} - \frac {z}{4} \right. \\ & \left. - \frac {z ^ {2}}{8} - \frac {z ^ {3}}{1 6} - \dots\right) \end{array}
$$

$$
\frac {1}{z (1 - z) ^ {2}}, \quad 0 <   | z | <   1; \quad 0 <   | z - 1 | <   1
$$

① $0 < |z| < 1$ 

$$
\frac {1}{z (1 - z) ^ {2}} = \frac {1}{z} \frac {1}{(1 - z) ^ {2}}
$$

$$
\begin{array}{r l} \because \frac {1}{1 - z} & = \sum_ {n = 0} ^ {\infty} z ^ {n} = 1 + z + z ^ {2} + \dots , | z | <   1 \\ \therefore \left(\frac {1}{1 - z}\right) ^ {\prime} & = - \frac {- 1}{(1 - z) ^ {2}} = \frac {1}{(1 - z) ^ {2}} \\ & = 1 + 2 z + 3 z ^ {2} + \dots + n z ^ {n - 1} + \dots \\ & = \sum_ {n = 1} ^ {\infty} n z ^ {n - 1} \end{array}
$$

$$
\begin{array}{r l} \therefore \frac {1}{z (1 - z) ^ {2}} & = \sum_ {n = 1} ^ {\infty} \frac {1}{z} n z ^ {n - 1} \\ & = \sum_ {n = 1} ^ {\infty} n z ^ {n - 2} \\ & = \sum_ {n = - 1} ^ {\infty} (n + 2) z ^ {n}, \quad 0 <   | z | <   1 \end{array}
$$

② $0 < |z - 1| < 1$ 

$$
\frac {1}{z (1 - z) ^ {2}} = \frac {1}{(1 - z) ^ {2}} \cdot \frac {1}{z}
$$

$$
\begin{array}{l} \because \frac {1}{1 + z} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} x ^ {n}, \quad | z | <   1 \\ \therefore \frac {1}{z} = \frac {1}{1 + z - 1} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {n}, \quad | z - 1 | <   1 \end{array}
$$

$$
\begin{array}{r l} \therefore \frac {1}{z (1 - z) ^ {2}} & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {- 2} (z - 1) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {n - 2} \\ & = \sum_ {n = - 2} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {n}, \quad 0 <   | z - 1 | <   1 \end{array}
$$

$$
\frac {1}{(z - 1) (z - 2)} \quad 0 <   | z - 1 | <   1; \quad 1 <   | z - 2 | <   + \infty
$$

① $0 < |z - 1| < 1$ 

$$
\begin{array}{r l} \frac {1}{(z - 1) (z - 2)} & = \frac {- 1}{z - 1} + \frac {1}{z - 2} \\ & = - \frac {1}{z - 1} + \frac {1}{(z - 1) - 1} \\ & = - \frac {1}{z - 1} - \frac {1}{1 - (z - 1)} \\ & = - \frac {1}{z - 1} - \sum_ {n = 0} ^ {\infty} (z - 1) ^ {n} = - \sum_ {n = - 1} ^ {\infty} (z - 1) ^ {n} \end{array}
$$

② $1 < |z - 2| < +\infty$ 

则

$$
\begin{array}{r l} & {\left| \frac {1}{z - 2} \right| <   1} \\ & {\frac {1}{(z - 1) (z - 2)} = \frac {1}{z - 2} - \frac {1}{z - 1}} \\ & {\qquad = \frac {1}{z - 2} - \frac {1}{1 + (z - 2)}} \\ & {\qquad = \frac {1}{z - 2} - \frac {1}{z - 2} \frac {1}{1 + \frac {1}{z - 2}}} \\ & {\qquad = \frac {1}{z - 2} - \frac {1}{z - 2} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{(z - 2) ^ {n}}} \\ & {\qquad = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{(z - 2) ^ {n + 2}}} \end{array}
$$

(4) $\mathrm{e}^{\frac{1}{1 - z}}, 1 < |z| < +\infty$ 

$$
\because 1 <   | z | <   + \infty
$$

$$
\therefore \frac {1}{| z |} <   1
$$

$$
\frac {1}{1 - z} = \frac {- 1}{z (1 - \frac {1}{z})} = - \frac {1}{z} \left(1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots\right)
$$

$$
\begin{array}{r l} & = - \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) \\ \mathrm{e} ^ {\frac {1}{1 - z}} & = 1 - \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) \\ & + \frac {1}{2 !} \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) ^ {2} \\ & - \frac {1}{3 !} \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) ^ {3} + \dots \\ & = 1 - \frac {1}{z} - \frac {1}{2 ! z ^ {2}} - \frac {1}{3 ! z ^ {3}} + \frac {1}{4 ! z ^ {4}} + \dots \end{array}
$$

(5) $\frac{1}{z^2(z - i)}$ ，在以 $i$ 为中心的圆环域内

① $0 < |z - i| < 1$ 

$$
\begin{array}{r l} \frac {1}{z ^ {2} (z - \mathrm{i})} & = \frac {1}{z - \mathrm{i}} \cdot \frac {1}{z ^ {2}} \\ & = \frac {1}{z - \mathrm{i}} \frac {1}{(z - \mathrm{i} + \mathrm{i}) ^ {2}} \\ & = \frac {1}{z - \mathrm{i}} \frac {1}{\mathrm{i} ^ {2} [ 1 + \frac {(z - \mathrm{i})}{\mathrm{i}} ] ^ {2}} \\ & = \frac {- 1}{z - \mathrm{i}} \frac {1}{[ 1 - \mathrm{i} (z - \mathrm{i}) ] ^ {2}}. \end{array}
$$

$$
\because \frac {1}{(1 - \zeta) ^ {2}} = \sum_ {n = 1} ^ {\infty} n \zeta^ {n - 1}, | \zeta | <   1
$$

$\therefore |i(z - i)| < 1$ 即 $|z - i| < 1$ 

$$
\begin{array}{r l} \frac {1}{[ 1 - \mathrm{i} (z - \mathrm{i}) ] ^ {2}} & = \sum_ {n = 1} ^ {\infty} n \mathrm{i} ^ {n - 1} (z - \mathrm{i}) ^ {n - 1} \\ \therefore \frac {1}{z ^ {2} (z - \mathrm{i})} & = - \sum_ {n = 1} ^ {\infty} n \mathrm{i} ^ {n - 1} (z - \mathrm{i}) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n \cdot \mathrm{i} ^ {2} \cdot \mathrm{i} ^ {n - 1} (z - \mathrm{i}) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n \mathrm{i} ^ {n + 1} (z - \mathrm{i}) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n \cdot \frac {\mathrm{i} ^ {n + 1} \cdot \mathrm{i} ^ {n + 1}}{\mathrm{i} ^ {n + 1}} (z - \mathrm{i}) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n \cdot \frac {\mathrm{i} ^ {2 (n + 1)}}{\mathrm{i} ^ {n + 1}} (z - \mathrm{i}) ^ {n - 2} \\ & = \sum_ {n = 1} ^ {\infty} n \frac {(\mathrm{i} ^ {2}) ^ {n + 1}}{\mathrm{i} ^ {n + 1}} (z - \mathrm{i}) ^ {n - 2} \end{array}
$$

$$
= \sum_ {n = 1} ^ {\infty} (- 1) ^ {n + 1} \frac {n (z - \mathrm{i}) ^ {n - 2}}{\mathrm{i} ^ {n + 1}}, 0 <   | z - \mathrm{i} | <   1
$$

② $1 < |z - i| < +\infty$ 

$$
\frac {1}{(z - \mathrm{i} + \mathrm{i}) ^ {2}} = \frac {1}{(z - \mathrm{i}) ^ {2}} \frac {1}{\left(1 + \frac {\mathrm{i}}{z - \mathrm{i}}\right) ^ {2}}
$$

$$
\because \frac {1}{1 + \zeta} = 1 - \zeta + \zeta^ {2} - \zeta^ {3} + \dots , | \zeta | <   1
$$

$$
\therefore \left(\frac {1}{1 + \zeta}\right) ^ {\prime} = - \frac {1}{(1 + \zeta) ^ {2}} = - (- 1 + 2 \zeta - 3 \zeta^ {2} + \dots)
$$

$$
\begin{array}{r l} \therefore \frac {1}{\left(1 + \frac {\mathrm{i}}{z - \mathrm{i}}\right) ^ {2}} & = 1 - 2 \left(\frac {\mathrm{i}}{z - \mathrm{i}}\right) ^ {2} + 3 \left(\frac {\mathrm{i}}{z - \mathrm{i}}\right) ^ {3} - 4 \left(\frac {\mathrm{i}}{z - \mathrm{i}}\right) ^ {4} + \dots \\ & = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n + 1} n \left(\frac {\mathrm{i}}{z - \mathrm{i}}\right) ^ {n - 1} \end{array}
$$

$$
\begin{array}{r l} \therefore \frac {1}{z ^ {2} (z - \mathrm{i})} & = \frac {1}{(z - \mathrm{i}) ^ {3}} \sum_ {n = 1} ^ {\infty} (- 1) ^ {n + 1} n \left(\frac {\mathrm{i}}{z - \mathrm{i}}\right) ^ {n - 1} \\ & = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n + 1} n \frac {\mathrm{i} ^ {n - 1}}{(z - \mathrm{i}) ^ {n + 2}} \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {(n + 1) \mathrm{i} ^ {n}}{(z - \mathrm{i}) ^ {n + 3}}, 1 <   | z - \mathrm{i} | <   \infty \end{array}
$$

(6) $\sin \frac{1}{1 - z}$ , 在 $z = 1$ 的去心邻域内

在 $0 < |z - 1| < +\infty$ 

$$
\because \sin z = z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots , | z | <   + \infty
$$

$$
\begin{array}{r l} \therefore \sin \frac {1}{1 - x} & = - \sin \frac {1}{x - 1} \\ & = - \left[ \frac {1}{x - 1} - \frac {1}{3 ! (x - 1) ^ {3}} + \frac {1}{5 ! (x - 1) ^ {5}} - \dots \right] \\ & = - \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{(2 n + 1) !} \frac {1}{(x - 1) ^ {2 n + 1}}, 0 <   | z - 1 | <   + \infty \end{array}
$$

$$
(7) \frac {(z - 1) (z - 2)}{(z - 3) (z - 4)} \quad 3 <   | z | <   4; 4 <   | z | <   + \infty
$$

$$
\frac {(z - 1) (z - 2)}{(z - 3) (z - 4)} = 1 - \frac {6}{4 - z} - \frac {2}{z - 3}
$$

$$
\begin{array}{l} = 1 - \frac {6}{4} \frac {1}{1 - \frac {z}{4}} - \frac {2}{z} \frac {1}{1 - \frac {3}{z}} \\ = 1 - \frac {3}{2} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{4}\right) ^ {n} - \frac {2}{z} \sum_ {n = 0} ^ {\infty} \left(\frac {3}{z}\right) ^ {n} \\ = 1 - \frac {3}{2} \sum_ {n = 0} ^ {\infty} \frac {1}{4 ^ {n}} z ^ {n} - 2 \sum_ {n = - 1} ^ {- \infty} \frac {1}{3 ^ {n + 1}} z ^ {n}, 3 <   | z | <   4 \end{array}
$$

② $4 < |z| < +\infty$ 

$$
\begin{array}{r l} \frac {(z - 1) (z - 2)}{(z - 3) (z - 4)} & = 1 - \frac {6}{4 - z} - \frac {2}{z - 3} \\ & = 1 + \frac {6}{z - 4} - \frac {2}{z - 3} \\ & = 1 + \frac {6}{z} \frac {1}{1 - \frac {4}{z}} - \frac {2}{z} \frac {1}{1 - \frac {3}{z}} \\ & = 1 + \frac {6}{z} \sum_ {n = 0} ^ {\infty} \left(\frac {4}{z}\right) ^ {n} - \frac {2}{z} \sum_ {n = 0} ^ {\infty} \left(\frac {3}{z}\right) ^ {n} \\ & = 1 + \sum_ {n = 1} ^ {\infty} (3 \cdot 2 ^ {2 n - 1} - 2 \cdot 3 ^ {n - 1}) x ^ {- n}, 4 <   | z | <   \infty \end{array}
$$

17. 函数 $\operatorname{tg} \frac{1}{z}$ 能否在圆环域 $0 < |z| <$ 

$R$ $(0 < R < +\infty)$ 内展开成洛朗级数？为什么？

解 $f(z) = \operatorname{tg}\frac{1}{z}$ 

令

$$
z _ {k} = \frac {1}{k \pi + \frac {\pi}{2}}, \quad k = 0, \pm 1, \dots
$$

$$
\mathrm{tg} \frac {1}{z _ {k}} = \infty
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/341ae52d994bb88ea033dceb83530ac1a3808f2c089a6758cb067ee9062dbcd2.jpg)



图4-1


$\therefore z_{k} = \frac{1}{k\pi + \frac{\pi}{2}}$ 是 $f(z) = \operatorname{tg}\frac{1}{z}$ 的不解析点，即奇点。

又 $\because \lim_{k\to \infty}z_k = 0$ 

$\therefore \{z_k\}$ 以 $z = 0$ 为极限

即 $f(z) = \operatorname{tg}\frac{1}{z}$ 在 $z = 0$ 处的任意小的去心邻域内，总有不可导的点 $z_{k}$ ，故不能保证 $f(z) = \operatorname{tg}\frac{1}{z}$ 在 $0 < |z| < R$ 内处处解析。 $\therefore f(z) = \operatorname{tg}\frac{1}{z}$ 不可以在 $0 < |z| < R$ 内展开为洛朗级数。

18. 如果 $k$ 为满足关系 $k^2 < 1$ 的实数，证明：

$$
\begin{array}{l} \sum_ {n = 0} ^ {\infty} k ^ {n} \sin (n + 1) \theta = \frac {\sin \theta}{1 - 2 k \cos \theta + k ^ {2}}; \\ \sum_ {n = 0} ^ {\infty} k ^ {n} \cos (n + 1) \theta = \frac {\cos \theta - k}{1 - 2 k \cos \theta + k ^ {2}}. \end{array}
$$

（提示 对 $|z| > k$ 展开 $(z - k)^{-1}$ 成洛朗级数，并在展开式的结果中置 $z = \mathrm{e}^{i\theta}$ ，再令两边的实部与实部相等，虚部与虚部相等。）

证明 在 $|z| > k$ 时

$$
\frac {1}{z - k} = \frac {1}{z (1 - \frac {k}{z})} = \sum_ {n = 0} ^ {\infty} \frac {k ^ {n}}{z ^ {n + 1}} \quad (k ^ {2} <   1)
$$

令 $z = \mathrm{e}^{\mathrm{i}\theta}$ 

则

$$
\begin{array}{r l} \frac {1}{z - k} & = \frac {1}{\cos \theta - k + \mathrm{i} \sin \theta} = \frac {\cos \theta - k - \mathrm{i} \sin \theta}{(\cos \theta - k) ^ {2} + \mathrm{i} \sin^ {2} \theta} \\ & = \frac {\cos \theta - k - \mathrm{i} \sin \theta}{1 - 2 k \cos \theta + k ^ {2}}. \end{array}\tag{1}
$$

$$
\begin{array}{r l} \sum_ {n = 0} ^ {\infty} \frac {k ^ {n}}{z ^ {n + 1}} & = \sum_ {n = 0} ^ {\infty} k ^ {n} \mathrm{e} ^ {- (n + 1) \theta} \\ & = \sum_ {n = 0} ^ {\infty} k ^ {n} [ \cos (n + 1) \theta - \mathrm{i} \sin (n + 1) \theta ] \end{array}\tag{2}
$$

(1) $=(2)\Rightarrow$ 两边的实部相等、虚部相等，得证。

19. 如果 C 为正向圆周 $|z|=3$ ，求积分 $\int_{c} f(z) dz$ 的值。设 $f(z)$ 为：
(1) $\frac{1}{z(z+2)}$ ; (2) $\frac{z+2}{(z+1)z}$ ;
(3) $\frac{1}{z(z+1)^{2}};$ $\cdot(4)\frac{z}{(z+1)(z+2)}$ 

解 (1) $\because \frac{1}{z(z + 2)} = \frac{1}{2z} \cdot \frac{1}{1 + \frac{z}{2}}$ $= \frac{1}{2z}\left(1 - \frac{z}{2} + \frac{z^2}{4} - \cdots\right)$ 

$$
\because \left| \frac {z}{2} \right| <   1, \quad \therefore | z | <   2
$$

故 $f(z) = \frac{1}{z(z + 2)}$ 在域 $C:|z| = 3$ 内不全解析。

设 $C_1, C_2$ 为两两互不相交，互不包含之圆周，且各自包围奇点 $z = 0$ 

$$
z = - 2
$$

$$
\begin{array}{r l} \therefore & \oint_ {c} f (z) \mathrm{d} z = (\oint_ {c _ {1}} + \oint_ {c _ {2}}) f (z) \mathrm{d} z = \oint_ {c _ {1}} \frac {1}{z (z + 2)} \mathrm{d} z + \oint_ {c _ {2}} \frac {1}{z (z + 2)} \mathrm{d} z \\ & = \frac {1}{2} \cdot 2 \pi \mathrm{i} + \frac {1}{- 2} \cdot 2 \pi \mathrm{i} = 0 \end{array}
$$

$$
\because \frac {z + 2}{(z + 1) z} = \frac {1}{z} \left(1 + \frac {1}{1 + z}\right) \tag {2}
$$

故在 $C:|z| = 3$ 内 $f(z)$ 不全解析

设 $C_1, C_2$ 为既不相交又不包含且各自包含奇点 $z = 0$ ,

$z = -1$ 的小圆周。

由柯西积分公式

$$
\begin{array}{r l} \oint_ {c} \frac {z + 2}{z (z + 1)} \mathrm{d} z & = (\oint_ {c _ {1}} + \oint_ {c _ {2}}) f (z) \mathrm{d} z \\ & = 2 \cdot 2 \pi \mathrm{i} - 2 \pi \mathrm{i} = 2 \pi \mathrm{i} \end{array}
$$

(3) $\frac{1}{z(z + 1)^2}$ 

设 $C_1, C_2$ 为互不相交，又互不包含的两小圆域，且各自包含着奇点 $z = 0$ ， $z = -1$ 

$$
\begin{array}{r l} \therefore \oint_ {c} f (z) \mathrm{d} z & = (\oint_ {c _ {1}} + \oint_ {c _ {2}}) f (z) \mathrm{d} z \\ & = \oint_ {c _ {1}} \left(\frac {1}{z} - \frac {1}{z + 1} - \frac {1}{(z + 1) ^ {2}}\right) \mathrm{d} z \\ & + \oint_ {c _ {2}} \left(\frac {1}{z} - \frac {1}{z + 1} - \frac {1}{(z + 1) ^ {2}}\right) \mathrm{d} z \\ & = 2 \pi \mathrm{i} - 2 \pi \mathrm{i} = 0 \end{array}
$$

(4) 方法一 设 $C_{1}, C_{2}$ 为互不相交且互不包含的两小圆域，且各自包围着奇点 z = -1, z = -2

$$
\begin{array}{r l} \therefore \oint_ {c} \frac {z}{(z + 1) (z + 2)} \mathrm{d} z & = (\oint_ {c _ {1}} + \oint_ {c _ {2}}) f (z) \mathrm{d} z \\ & = \frac {- 1}{- 1 + 2} 2 \pi \mathrm{i} + \frac {- 2}{- 2 + 1} 2 \pi \mathrm{i} \\ & = 2 \pi \mathrm{i} \\ \text {方法二} & \frac {z}{(z + 1) (z + 2)} = z \left(\frac {1}{z + 1} - \frac {1}{z + 2}\right) \end{array}
$$

$\because z = -1, -2$ 为奇点， $|z| = 3$ 以0为中心

∴展开为z的幂级数， $f(z)$ 中的z不动

在 $1 < |z| < 2$ 及 $2 < |z| < +\infty$ 内 $f(z)$ 解析

而 $|z| = 3$ 在 $2 < |z| < +\infty$ 内

∴ 将 $\frac{1}{z+1}, \frac{1}{z+2}$ 在 $2 < |z| < +\infty$ 内展为点于 z 的洛朗级数。

$$
\begin{array}{r l} \frac {1}{z + 1} & = \frac {1}{z (1 + \frac {1}{z})} = \frac {1}{z} \left(1 - \frac {1}{z} + \frac {1}{z ^ {2}} - \dots\right) \\ & = \frac {1}{z} - \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} - \dots , \left| \frac {1}{z} \right| <   1 \Rightarrow | z | > 1 \end{array}
$$

$$
\frac {1}{z + 2} = \frac {1}{z (1 + \frac {2}{z})} = \frac {1}{z} \left(1 - \frac {2}{z} + \frac {4}{z ^ {2}} - \dots\right)
$$

$$
= \frac {1}{z} - \frac {2}{z ^ {2}} + \frac {4}{z ^ {3}} - \dots , \left| \frac {2}{z} \right| <   1 \Rightarrow | z | > 2
$$

$$
\begin{array}{r l} \therefore \frac {1}{z + 1} - \frac {1}{z + 2} & = \left(\frac {1}{z} - \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} - \dots\right) \\ & - \left(\frac {1}{z} - \frac {2}{z ^ {2}} + \frac {4}{z ^ {3}} - \dots\right) \\ & = \frac {1}{z ^ {2}} - \frac {3}{z ^ {3}} + \dots \end{array}
$$

$$
\therefore \frac {z}{(z + 2) (z + 1)} = \frac {1}{z} - \frac {3}{z ^ {2}} + \dots
$$

$$
\therefore \oint_ {c} \frac {z}{(z + 1) (z + 2)} d z = 2 \pi i c _ {- 1} = 2 \pi i \cdot 1 = 2 \pi i
$$

20. 试求积分 $\oint_{C} \left( \sum_{n=-2}^{\infty} z^n \right) \mathrm{d}z$ 的值, 其中 $C$ 为单位圆 $|z| = 1$ 内的任何一条不经过原点的简单闭曲线。

解

$$
\sum_ {n = - 2} ^ {\infty} z ^ {n} = z ^ {- 2} + z ^ {- 1} + \sum_ {n = 0} ^ {\infty} z ^ {n}
$$

$\because \sum_{n=0}^{\infty} z^n$ 在 $|z| < 1$ 内收敛，

∴ 可对其逐项积分：

$$
\oint_ {C} \left(\sum_ {n = - 2} ^ {\infty} z ^ {n}\right) d z = \oint_ {C} \left(z ^ {- 2} + z ^ {- 1} + \sum_ {n = 0} ^ {\infty} z ^ {n}\right) d z
$$

$$
\begin{array}{l} = \oint_ {c} z ^ {- 2} \mathrm{d} z + \oint_ {c} z ^ {- 1} \mathrm{d} z + \sum_ {n = 0} ^ {\infty} \oint_ {c} z ^ {n} \mathrm{d} z \\ = 0 + 2 \pi \mathrm{i} + 0 = 2 \pi \mathrm{i} \end{array}
$$

已知： $\oint_{c} \frac{\mathrm{d}z}{(z - z_0)^{n+1}} = \begin{cases} 0 & n \neq 0 \\ 2\pi i & n = 0 \end{cases}$ 

$f(z) = z^n$ 在 $|z| < 1$ 内解析

## 第五章 留数

领悟音乐的人，能从一切世俗的烦恼中超脱出来。
——贝多芬

## 导学

留数理论是复积分和复级数理论相结合的产物，除提供了计算积分的新方法外，本身也是复变函数论的重要理论。本章以洛朗级数为工具，对解析函数的孤立奇点进行分类研究。然后介绍留数定理，应用留数定理可把计算沿闭曲线的积分转化为计算在孤立奇点处的留数，应用留数定理还可计算一些定积分和广义积分。

而算留数无非是算算导数及极限, 这就容易多了。高等数学中一些复杂难解的积分, 用留数就很快地解了, 这表明, 学新东西后要善于回头。

## 习题全解

1. 下列函数有些什么奇点？如果是极点，指出它的级：

(1) $\frac{1}{z(z^2 + 1)^2}$ 

解 方法一 $\frac{1}{f(z)} = z(z - i)^2 (z + i)^2$ 

当 $z = 0$ 时是 $\frac{1}{f(z)}$ 的一级零点。

当 $z = \pm i$ 时是 $\frac{1}{f(z)}$ 的二级零点。

$\therefore z = 0$ 是 $f(z)$ 的一级极点。

$z = \pm i$ 是 $f(z)$ 的二级极点。

## 第四章 级数

受苦的人没有悲观的权利。

——尼采

## 导学

这一章我们将介绍复数项级数。在学习高等数学时，已经知道级数和数列的关系。在本章，我们将看到，关于复数项的级数和复变函数项级数的某些概念和定理都是实数域内的相应内容在复数域内的直接推广。本章介绍了复数项和复变函数项级数的基本概念与性质，然后主要讨论了泰勒级数和罗伦级数，并围绕如何将解析函数展开成泰勒级数或罗伦级数这一中心内容进行展开，这两类级数都是研究解析函数的重要工具。

要在对比中学习:①将复变函数与高等数学中的级数部分进行对比;②在复变函数中将泰勒展开与洛朗展开进行对比。

级数展开时应优先考虑用间接展开法。即：借助一些已知函数（如 $e^z, \sin z, \cos z, \ln (1 + z)$ 等）的展开式，利用级数的四则运算性质和逐项导数微分性质来求某函数的展开式。

## 习题全解

1. 下列数列 $\{\alpha_{n}\}$ 是否收敛? 如果收敛, 求出它们的极限:

$$
\alpha_ {n} = \frac {1 + n i}{1 - n i};
$$

$$
\alpha_ {n} = \left(1 + \frac {\mathrm{i}}{2}\right) ^ {- n};
$$

解 (1) $\alpha_{n} = \frac{1 + ni}{1 - ni}$ 

$$
= \frac {(1 + n i) ^ {2}}{1 + n ^ {2}} = \frac {1 - n ^ {2}}{1 + n ^ {2}} + \frac {2 n}{1 + n ^ {2}} i
$$

$$
\lim _ {n \rightarrow \infty} \frac {1 - n ^ {2}}{1 + n ^ {2}} = - 1, \lim _ {n \rightarrow \infty} \frac {2 n}{1 + n ^ {2}} = 0
$$

$\therefore \{\alpha_{n}\}$ 收敛于-1

$$
(2) \alpha_ {n} = (1 + \frac {\mathrm{i}}{2}) ^ {- n}
$$

令 $x = 1, y = \frac{1}{2}, \varphi = \operatorname{arctg} \frac{1}{2}$ 

$$
\text { 则 } r = \sqrt {1 ^ {2} + (\frac {1}{2}) ^ {2}} = \frac {\sqrt {5}}{2}
$$

$$
\begin{array}{r l} 1 + \frac {\mathrm{i}}{2} & = \frac {\sqrt {5}}{2} (\frac {2}{\sqrt {5}} + \mathrm{i} \frac {1}{\sqrt {5}}) \\ & = \frac {\sqrt {5}}{2} (\cos \varphi + \mathrm{i} \sin \varphi) = \frac {\sqrt {5}}{2} \mathrm{e} ^ {\mathrm{i} \varphi}. \end{array}
$$

$$
\begin{array}{r l}\alpha_ {n}&= \left(1 + \frac {\mathrm{i}}{2}\right) ^ {- n} = \left(\frac {\sqrt {5}}{2}\right) ^ {- n} \mathrm{e} ^ {- \mathrm{i} n \varphi}\\&= \left(\frac {\sqrt {5}}{2}\right) ^ {- n} (\cos n \varphi - \mathrm{i} \sin n \varphi)\\&= \left(\frac {2}{\sqrt {5}}\right) ^ {n} (\cos n \varphi - \mathrm{i} \sin n \varphi)\\&\because \left| \frac {2}{\sqrt {5}} \right| <   1 \quad | \cos n \varphi | \leqslant 1 \quad | \sin n \varphi | \leqslant 1\\&\therefore \lim _ {n \rightarrow \infty} \left(\frac {2}{\sqrt {5}}\right) ^ {n} \cos n \varphi = 0 \quad \lim _ {n \rightarrow \infty} \left(\frac {2}{\sqrt {5}}\right) ^ {n} \sin n \varphi = 0.\end{array}
$$

$\therefore \{a_{n}\}$ 收剑于0

$$
a _ {n} = (- 1) ^ {n} + \frac {\mathrm{i}}{n + 1} \tag {3}
$$

$\lim_{n\to \infty}(-1)^{n}$ 不存在， $\lim_{n\to \infty}\frac{1}{n + 1} = 0$ 

$\therefore \{\alpha_{n}\}$ 发散

$$
\begin{array}{r l} a _ {n} & = \mathrm{e} ^ {- \frac {n \pi i}{2}} \\ & = \cos \left(- \frac {n \pi}{2}\right) + \mathrm{i} \sin \left(- \frac {n \pi}{2}\right) \\ & = \cos \frac {n \pi}{2} - \mathrm{i} \sin \frac {n \pi}{2} \end{array} \tag {4}
$$

$$
\begin{array}{r l} & {\underset {z \to a} {\lim} \frac {1}{(z - b) ^ {2 n - 1}} = \frac {(- n) (- n - 1) (- n - 2) \cdots (- 2 n + 2)}{(n - 1) !} \frac {1}{(a - b) ^ {2 n - 1}}} \\ & {\quad \mathrm{Res} [ f (z), b ] = \frac {1}{(n - 1) !} \underset {z \to b} {\lim} \frac {\mathrm{d} ^ {n - 1}}{\mathrm{d} z ^ {n - 1}} [ (z - b) ^ {n} \frac {1}{(z - a) ^ {n} (z - b) ^ {n}} ]} \\ & {\quad = \frac {1}{(n - 1) !} \underset {z \to b} {\lim} [ (z - a) ^ {- n} ] ^ {(n - 1)}} \\ & {\quad = \frac {1}{(n - 1) !} (\dots n) (- n - 1) (- n - 2) \dots [ - n - (n - 2) ]} \end{array}
$$

$$
\begin{array}{r l} \lim _ {x \to b} \frac {1}{(z - a) ^ {2 n - 1}} & = \frac {(- n) (- n - 1) (- n - 2) \cdots (- 2 + 2)}{(n - 1) !} \frac {1}{(b - a) ^ {2 n - 1}} \\ & = \frac {(- n) (- n - 1) (- n - 2) \cdots (- 2 n + 2)}{(n - 1) !} \frac {(- 1) ^ {2 n - 1}}{(a - b) ^ {2 n - 1}} \\ & = - \frac {(- n) (- n - 1) \cdots (- 2 n + 2)}{(n - 1) !} \frac {1}{(a - b) ^ {2 n - 1}} = - \operatorname{Res} [ f (z), a ] \end{array}
$$

$$
\therefore \oint_ {c} f (z) \mathrm{d} z = 2 \pi \mathrm{i} 0 = 0
$$

③当 $|a|<1<|b|$ 

则 $f(z) = \frac{1}{(z - a)^n (z - b)^n}$ 在 $|z| = 1$ 内只有 $z = a$ 是其 $n$ 级极点

$$
\begin{array}{r l} & {\therefore \oint_ {| z | = 1} f (z) \mathrm{d} z = 2 \pi \mathrm{iRes} [ f (z), a ]} \\ & {\mathrm{Res} [ f (z), a ] = \frac {1}{(n - 1) !} \lim _ {z \to a} \frac {\mathrm{d} ^ {n - 1}}{\mathrm{d} z ^ {n - 1}} [ (z - a) ^ {n} \frac {1}{(z - a) ^ {n} (z - b) ^ {n}} ]} \\ & {= \frac {1}{(n - 1) !} \lim _ {z \to a} [ (z - b) ^ {- n} ] ^ {(n - 1)}} \\ & {= \frac {(- n) (- n - 1) \cdots (- 2 n + 2)}{(n - 1) !} \frac {1}{(a - b) ^ {2 n - 1}}} \\ & {= \frac {(n - 1) ! (- n) (- n - 1) \cdots (- 2 n + 2)}{(n - 1) ! (n - 1) !} \frac {1}{(a - b) ^ {2 n - 1}}} \\ & {= \frac {1 \cdot 2 \cdots (n - 1) (- n) (- n - 1) \cdots (- 2 n + 2)}{[ (n - 1) ! ] ^ {2}} \frac {1}{(a - b) ^ {2 n - 1}}} \\ & {= (- 1) ^ {n - 1} \frac {1 \cdot 2 \cdots (n - 1) n (n + 1) \cdots (2 n - 2)}{[ (n - 1) ! ] ^ {2}} \frac {1}{(a - b) ^ {2 n - 1}}} \\ & {= (- 1) ^ {n - 1} \frac {(2 n - 2) !}{[ (n - 1) ! ] ^ {2}} \frac {1}{(a - b) ^ {2 n - 1}}} \\ & {\therefore \oint_ {| z | = 1} f (z) \mathrm{d} z = 2 \pi \mathrm{iRes} [ f (z), a ]} \\ & {\qquad = 2 \pi \mathrm{i} (- 1) ^ {n - 1} \frac {(2 n - 2) !}{[ (n - 1) ! ] ^ {2}} \frac {1}{(a - b) ^ {2 n - 1}}} \\ & {\qquad = (- 1) ^ {n - 1} \frac {2 \pi (2 n - 2) !}{[ (n - 1) ! ] ^ {2}} \frac {1}{(a - b) ^ {2 n - 1}} \mathrm{i}.} \end{array}
$$

10. 判定 $z=\infty$ 是下列各函数的什么奇点？并求出在 $\infty$ 的留数：
(1) $\exp\left(\frac{1}{z^{2}}\right)$ ;
解 $\because\lim_{z\to\infty}\exp\left(\frac{1}{z^{2}}\right)=0$ ∴z=∞是可去奇点 $\exp\left(\frac{1}{z^{2}}\right)=1+\frac{1}{z^{2}}+\frac{1}{2!z^{4}}+\frac{1}{3!}\frac{1}{z^{6}}+\cdots,c<|z|<+\infty$ $\therefore C_{-1}=0$ $\therefore\operatorname{Res}[f(z),\infty]=-C_{-1}=0$ (2) $\cos z-\sin z$ 

解

$\lim_{z \to \infty} [\cos z - \sin z]$ 不存在。

$\therefore z = \infty$ 是本性奇点

$$
\begin{array}{l} \cos z - \sin z = (1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} - \dots) - (z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots) 0 <   | z | <   + \infty \\ = 1 - z - \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} - \dots + (- 1) ^ {n} \frac {z ^ {2 n}}{(2 n) !} - (- 1) ^ {n} \frac {z ^ {2 n + 1}}{(2 n + 1) !} + \dots \end{array}
$$

$$
\therefore C _ {- 1} = 0
$$

$$
\therefore \operatorname{Res} [ f (z), \infty ] = - C _ {- 1} = 0
$$

$$
\frac {2 z}{3 + z ^ {2}}
$$

$$
\lim _ {z \rightarrow \infty} \frac {2 z}{3 + z ^ {2}} = 0
$$

∴z=∞是可去奇点。

$$
3 + z ^ {2} = 0 \Rightarrow z = \pm \sqrt {3} i
$$

在 $\sqrt{3} < |z| < +\infty$ 内

$$
\begin{array}{r l} \frac {2 z}{3 + z ^ {2}} & = 2 z \frac {1}{z ^ {2} (1 + \frac {3}{z ^ {2}})} = \frac {2}{z} \frac {1}{1 + \frac {3}{z ^ {2}}} \\ & = \frac {2}{z} (1 - \frac {3}{z ^ {2}} + \frac {9}{z ^ {4}} - \dots) \\ & = \frac {2}{z} - \frac {6}{z ^ {3}} + \dots \end{array}
$$

$$
\therefore \operatorname{Res} [ f (z), \infty ] = - C _ {- 1} = - 2
$$

11. 求 $\operatorname{Res}[f(z), \infty]$ 的值

(1) $f(z)=\frac{e^{z}}{z^{2}-1}$ ; 

解 方法一

$f(z)$ 在扩充复平面上有奇点 $z = \pm 1, z = \infty$ 

$$
\therefore \operatorname{Res} [ f (z), 1 ] + \operatorname{Res} [ f (z), - 1 ] + \operatorname{Res} [ f (z), \infty ] = 0
$$

而 $z = \pm 1$ ，是 $f(z)$ 的一级极点

$$
\therefore \operatorname{Res} [ f (z), 1 ] = \lim _ {z \rightarrow 1} (z - 1) \frac {\mathrm{e} ^ {z}}{(z + 1) (z - 1)} = \frac {\mathrm{e}}{1 + 1} = \frac {\mathrm{e}}{2}
$$

$$
\operatorname{Res} [ f (z), - 1 ] = \lim _ {z \rightarrow 1} (z + 1) \frac {\mathrm{e} ^ {z}}{(z + 1) (z - 1)} = \frac {\mathrm{e} ^ {- 1}}{- 1 - 1} = - \frac {\mathrm{e} ^ {- 1}}{2}
$$

$$
\therefore \operatorname{Res} [ f (z), \infty ] = - (\frac {e}{2} - \frac {e ^ {- 1}}{2}) = - \frac {e - e ^ {- 1}}{2} = - s h 1
$$

方法二

$f(z) = \frac{\mathrm{e}^z}{z^2 - 1}$ 在 $1 < |z| < +\infty$ 展开

$$
e ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \frac {z ^ {4}}{4 !} + \dots
$$

$$
\frac {1}{z ^ {2} - 1} = \frac {1}{z ^ {2}} \frac {1}{1 - \frac {1}{z ^ {2}}} = \frac {1}{z ^ {2}} (1 + \frac {1}{z ^ {2}} + \frac {1}{z ^ {4}} + \dots)
$$

$$
\begin{array}{r l} \therefore \frac {e ^ {z}}{z ^ {2} - 1} & = (1 + z + \frac {z ^ {2}}{2 !} + \frac {3 ^ {3}}{3 !} + \dots) (\frac {1}{z ^ {2}} + \frac {1}{z ^ {4}} + \frac {1}{z ^ {6}} + \dots) \\ & = \dots + (\frac {1}{z} + \frac {1}{3 !} \frac {1}{z} + \frac {1}{5 !} \frac {1}{z} + \frac {1}{7 !} \frac {1}{z} + \dots) + \dots \\ & = \dots + \frac {1}{z} (1 + \frac {1}{3 !} + \frac {1}{5 !} + \frac {1}{7 !} + \dots) + \dots \end{array}
$$

$$
\therefore C _ {- 1} = 1 + \frac {1}{3 !} + \frac {1}{5 !} + \frac {1}{7 !} + \dots
$$

$$
\because \mathrm{e} = 1 + 1 + \frac {1}{2 !} + \frac {1}{3 !} + \frac {1}{4 !} + \frac {1}{5 !} + \dots
$$

$$
\mathrm{e} ^ {- 1} = 1 - 1 + \frac {1}{2 !} - \frac {1}{3 !} + \frac {1}{4 !} - \frac {1}{5 !} + \dots
$$

$$
\therefore \frac {e ^ {1} - e ^ {- 1}}{2} = s h 1 = 1 + \frac {1}{3 !} + \frac {1}{5 !} + \frac {1}{7 !} + \dots
$$

$$
\therefore \operatorname{Res} [ f (z), \infty ] = - C _ {- 1} = - \mathrm{sh} 1
$$

$$
(2) f (z) = \frac {1}{z (z + 1) ^ {4} (z - 4)}
$$

解 方法一

$f(z)$ 在扩充复平面上有奇点 $z = 0, -1,4,\infty$ 

将 $f(z)$ 在 $4 < |z| < +\infty$ 上展为洛朗级数

$$
\begin{array}{r l} f (z) & = \frac {1}{z (z + 1) ^ {4} (z - 4)} = \frac {1}{z} \frac {1}{z ^ {4} (1 + \frac {1}{z}) ^ {4}} \frac {1}{z (1 - \frac {4}{z})} \\ & = \frac {1}{z ^ {6}} (1 + \frac {1}{z}) ^ {- 4} (1 - \frac {4}{z}) ^ {- 1} \end{array}
$$

$$
\because C _ {- 1} = 0, \therefore \operatorname{Res} [ f (z), \infty ] = - C _ {- 1} = 0
$$

方法二

$$
\operatorname{Res} [ f (z), 0 ] + \operatorname{Res} [ f (z), - 1 ] + \operatorname{Res} [ f (z), 4 ] + \operatorname{Res} [ f (z), \infty ] = 0
$$

$z = 0, z = 4$ 是 $f(z)$ 的一级极点

$$
\therefore \operatorname{Res} [ f (z), 0 ] = \lim _ {z \rightarrow 0} z \frac {1}{z (z + 1) ^ {4} (z - 4)} = - \frac {1}{4}
$$

$$
\operatorname{Res} [ f (z), 4 ] = \lim _ {z \rightarrow 4} (z - 4) \frac {1}{z (z + 1) ^ {4} (z - 4)} = \frac {1}{2 ^ {2}} \frac {1}{5 ^ {4}}
$$

$z = -1$ 是 $f(z)$ 的4级极点

$$
\begin{array}{r l}\therefore \operatorname{Res} [ f (z), - 1 ]&= \frac {1}{3 !} \lim _ {z \rightarrow - 1} \left[ \frac {1}{z (z - 4)} \right] ^ {(3)}\\&= \frac {1}{3 !} \lim _ {z \rightarrow - 1} \frac {1}{4} \left[ \frac {1}{z - 4} - \frac {1}{z} \right] ^ {(3)}\\&= \frac {1}{3 !} \lim _ {z \rightarrow - 1} \frac {1}{4} \left[\left(\frac {1}{z - 4}\right) ^ {(3)} - \left(\frac {1}{z}\right) ^ {(3)} \right]\\&= \frac {1}{2 \cdot 3 \cdot 4} \lim _ {z \rightarrow - 1} \left[ \frac {- 6}{(z - 4) ^ {4}} - \frac {- 6}{z ^ {4}} \right]\\&= - \frac {1}{4 \cdot 5 ^ {4}} + \frac {1}{4}\\&= - \frac {1}{2 ^ {2}} \frac {1}{5 ^ {4}} + \frac {1}{4}\end{array}
$$

$$
\begin{array}{r l} & \therefore \operatorname{Res} [ f (z), 0 ] + \operatorname{Res} [ f (z), - 1 ] + \operatorname{Res} [ f (z), 4 ] \\ & = - \operatorname{Res} [ f (z), \infty ] = 0 \end{array}
$$

12. 计算下列各积分, C 为正向圆周:

(1) $\oint_{C} \frac{z^{15}}{(z^2 + 1)^2 (z^4 + 2)^3} \mathrm{d}z, C: |z| = 3$ 

$$
\begin{array}{r l} {\text {解}} & {\text {令} z ^ {4} + 2 = 0 \Rightarrow z _ {k} = \sqrt [ 4 ]{- 2}} \\ & {= 2 ^ {\frac {1}{4}} (\cos \frac {\pi + 2 k \pi}{4} + \mathrm{i} \sin \frac {\pi + 2 k \pi}{4}) \quad k = 0, 1, 2, 3} \\ & {z _ {0} = 2 ^ {\frac {1}{4}} (\cos \frac {\pi}{4} + \mathrm{i} \sin \frac {\pi}{4})} \\ & {z _ {1} = 2 ^ {\frac {1}{4}} (\cos \frac {\pi + 2 \pi}{4} + \mathrm{i} \sin \frac {\pi + 4 \pi}{4}) = 2 ^ {\frac {1}{4}} (\cos \frac {3}{4} \pi + \mathrm{i} \sin \frac {3 \pi}{4})} \end{array}
$$

$$
z _ {2} = 2 ^ {\frac {1}{4}} \left(\cos \frac {\pi + 4 \pi}{4} + \mathrm{isin} \frac {\pi + 4 \pi}{4}\right) = - 2 ^ {\frac {1}{4}} \left(\cos \frac {\pi}{4} + \mathrm{isin} \frac {\pi}{4}\right)
$$

$$
z _ {3} = 2 ^ {\frac {1}{4}} \left(\cos \frac {\pi + 6 \pi}{4} + \mathrm{isin} \frac {\pi + 6 \pi}{4}\right) = - 2 ^ {\frac {1}{4}} \left(\cos \frac {3 \pi}{4} + \mathrm{isin} \frac {3 \pi}{4}\right)
$$

可见 $z = z_{k}$ $k = 0,1,2,3$ 均在 $|z| = 3$ 内且均为 $f(z)$ 的3级极点又 $z^2 +1 = 0,z_{4,5} = \pm i$ ，在 $|z| = 3$ 内，且均为2级极点

即这6个极点均在 $|z| = 3$ 内

$$
\therefore \oint_ {c} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 0} ^ {5} \operatorname{Res} [ f (z), z _ {k} ]
$$

但在整个扩充复平面上有奇点为 $z_{k}, (k = 0, \cdots 5)$ 及 $z = \infty$ 

$$
\begin{array}{l} \therefore \sum_ {k = 0} ^ {5} \operatorname{Res} [ f (z), z _ {k} ] + \operatorname{Res} [ f (z), \infty ] = 0 \\ \therefore \sum_ {k = 0} ^ {5} \operatorname{Res} [ f (z), z _ {k} ] = - \operatorname{Res} [ f (z), \infty ] = (- C _ {- 1}) = C _ {- 1} \end{array}
$$

为了求 $\operatorname{Res}[f(z),\infty]$ 在 $3 < |z| < \infty$ 内将 $f(z)$ 展为 $z$ 的洛朗级数

$$
\begin{array}{r l} f (z) & = \frac {z ^ {1 5}}{(z ^ {2} + 1) ^ {2} (z ^ {4} + 2) ^ {3}} = \frac {z ^ {1 5}}{z ^ {4} (1 + \frac {1}{z ^ {2}}) ^ {2} z ^ {1 2} (1 + \frac {2}{z ^ {4}}) ^ {3}} \\ & = \frac {z ^ {1 5}}{z ^ {1 6}} \frac {1}{(1 + \frac {1}{z ^ {2}}) ^ {2}} \frac {1}{(1 + \frac {2}{z ^ {4}}) ^ {3}} \\ & = \frac {1}{z} (1 + \frac {1}{z ^ {2}}) ^ {- 2} (1 + \frac {2}{z ^ {4}}) ^ {- 3} \\ & = \frac {1}{z} (1 - \frac {1}{z ^ {2}} + \frac {1}{z ^ {4}} - \frac {1}{z ^ {6}} + \dots) ^ {2} (1 - \frac {2}{z ^ {4}} + \frac {4}{z ^ {8}} - \frac {8}{z ^ {1 2}} + \dots) ^ {3} \\ & = \frac {1}{z} + \dots \end{array}
$$

$$
\therefore C _ {- 1} = 1, \operatorname{Res} [ f (z), \infty ] = - C _ {- 1} = - 1
$$

$$
\begin{array}{r l} \therefore & \oint_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 0} ^ {5} \operatorname{Res} [ f (z), z _ {k} ] \\ & = 2 \pi \mathrm{i} \{- \operatorname{Res} [ f (z), \infty ] \} = 2 \pi \mathrm{i} [ - (- C _ {- 1}) ] = 2 \pi \mathrm{i} \end{array}
$$

$$
\oint_ {C} \frac {z ^ {3}}{1 + z} \mathrm{e} ^ {\frac {1}{\varepsilon}} \mathrm{d} z, C: | z | = 2 \tag {2}
$$

解

$\because |z| = 2$ 内有两个奇点 $z = 0, z = -1$ 

$$
\therefore \oint_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \{\operatorname{Res} [ f (z), 0 ] + \operatorname{Res} [ f (z), - 1 ] \}
$$

在 $z = -1$ 处，令 $P(z) = z^3\mathrm{e}^{1 / x},Q(z) = 1 + z$ 

$$
P (- 1) = - \mathrm{e} ^ {- 1} \neq 0
$$

$$
Q (- 1) = 0 \quad Q ^ {\prime} (z) | _ {z = - 1} = 1 \neq 0
$$

$\because z = -1$ 是 $f(z)$ 的一级极点

$$
\therefore \operatorname{Res} [ f (z), - 1 ] = \frac {P (z)}{Q ^ {\prime} (z)} | _ {z = - 1} = \frac {- e ^ {- 1}}{1} = - \frac {1}{e}
$$

$\because z = 0$ 是奇点

∴在 z=0 的环域 $0<|z|<1$ 内将 $f(z)$ 展开为关于 z 的洛朗级数

$$
e ^ {\frac {1}{z}} = 1 + \frac {1}{z} + \frac {1}{2 ! z ^ {2}} + \frac {1}{3 ! z ^ {3}} + \frac {1}{4 ! z ^ {4}} + \frac {1}{5 ! z ^ {5}} + \dots
$$

$$
\begin{array}{l} \frac {1}{1 + z} = 1 - z + z ^ {2} - z ^ {3} + z ^ {4} - z ^ {5} + z ^ {6} - \dots \\ \therefore f (z) = \frac {z ^ {3} e ^ {1 / z}}{1 + z} = z ^ {3} (1 + \frac {1}{z} + \frac {1}{2 ! z ^ {2}} + \frac {1}{3 ! z ^ {3}} + \frac {1}{4 ! z ^ {4}} + \frac {1}{5 ! z ^ {5}} + \dots) \\ (1 - z + z ^ {2} - z ^ {3} + z ^ {4} - z ^ {5} + z ^ {6} - \dots) \\ = z ^ {3} (1 - \frac {1}{z} + \frac {1}{2 ! z ^ {2}} - \frac {1}{3 ! z ^ {3}} + \frac {1}{4 ! z ^ {4}} + \frac {1}{5 ! z ^ {5}} + \dots \\ - z - 1 - \frac {1}{2 ! z} - \frac {1}{3 ! z ^ {2}} - \frac {1}{4 ! z ^ {3}} - \frac {1}{5 ! z ^ {4}} - \frac {1}{6 ! z ^ {5}} - \dots \\ + z ^ {2} + z + \frac {1}{2 !} + \frac {1}{3 ! z} + \frac {1}{4 ! z ^ {2}} + \frac {1}{5 ! z ^ {3}} + \frac {1}{6 ! z ^ {4}} + \dots \\ - z ^ {3} - z ^ {2} - \frac {z}{2 !} - \frac {1}{3 !} - \frac {1}{4 ! z} - \frac {1}{5 ! z ^ {2}} - \frac {1}{6 ! z ^ {3}} - \dots + \dots) \\ = z ^ {3} [ \dots + \frac {1}{z ^ {4}} [ \frac {1}{4 !} - \frac {1}{5 !} + \frac {1}{6 !} - \frac {1}{7 !} + \dots ] \\ = \dots + \frac {1}{z} (\frac {1}{4 !} - \frac {1}{5 !} + \frac {1}{6 !} - \frac {1}{7 !} + \dots) + \dots \end{array}
$$

∵含无穷多项负幂项

$\therefore z = 0$ 是本性奇点。且

$$
\begin{array}{l} C _ {- 1} = \frac {1}{4 !} - \frac {1}{5 !} + \frac {1}{6 !} - \frac {1}{7 !} + \dots \\ \because e ^ {- z} = 1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {3}}{3 !} + \frac {z ^ {4}}{4 !} - \frac {z ^ {5}}{5 !} + \dots \\ \therefore e ^ {- 1} = 1 - 1 + \frac {1}{2 !} - \frac {1}{3 !} + \frac {1}{4 !} - \frac {1}{5 !} + \dots \\ \therefore \frac {1}{4 !} - \frac {1}{5 !} + \frac {1}{6 !} - \frac {1}{7 !} + \dots = e ^ {- 1} - (\frac {1}{2 !} - \frac {1}{3 !}) = e ^ {- 1} - \frac {1}{3} \\ \therefore C _ {- 1} = \frac {1}{e} - \frac {1}{3} \end{array}
$$

$$
\therefore \operatorname{Res} [ f (z), 0 ] + \operatorname{Res} [ f (z), - 1 ] = \frac {1}{e} - \frac {1}{3} + (- \frac {1}{e}) = - \frac {1}{3}
$$

∴原式= $2\pi i(-\frac{1}{3})=-\frac{2}{3}\pi i$ 

(3) $\oint \frac{z^{2n}}{1 + z^n}\mathrm{d}z$ ( $n$ 为一正整数), $C:|z| = r > 1$ 

解：

① 当 $n = 1$ 时， $\oint_{c} \frac{z^{2n}}{1 + z^n} \mathrm{d}z = \oint_{c} \frac{z^2}{1 + z} \mathrm{d}z = 2\pi \mathrm{i}$ 

② 当 $n \neq 1$ 时，令 $1 + z^{n} = 0, z_{k} = \sqrt[n]{-1} = \mathrm{e}^{\frac{(2k+1) \pi i}{n}} (k = 0, 1, \cdots, n-1)$ 共有 $n$ 个一级极点 $z_{k}$ 全在 $|z| = r > 1$ 内

$$
\therefore \oint_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 0} ^ {n - 1} \operatorname{Res} [ f (z), z _ {k} ]
$$

$$
\lim _ {z \rightarrow \infty} \frac {z ^ {2 n}}{1 + z ^ {n}} = \infty
$$

$\therefore z = \infty$ 为奇点

∴在整个扩充复平面上有 $(n+1)$ 个奇点：

$$
\begin{array}{r l} & z _ {k}, k = 0, 1, \dots , n - 1, z = \infty \\ & \sum_ {k = 0} ^ {n - 1} \mathrm{Res} [ f (z), z _ {k} ] + \mathrm{Res} [ f (z), \infty ] = 0 \\ & \Rightarrow \sum_ {k = 0} ^ {n - 1} \mathrm{Res} [ f (z), z _ {k} ] = - \mathrm{Res} [ f (z), \infty ] \\ & \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad = - (- C _ {- 1}) = C _ {- 1} \end{array}
$$

以下求 $C_{-1}$ : 将 $f(z)$ 在 $1 < |z| < +\infty$ 内展开为洛朗级数

$$
\begin{array}{r l} f (z) & = \frac {z ^ {2 n}}{1 + z ^ {n}} = z ^ {2 n} \frac {1}{1 + z ^ {n}} = z ^ {2 n} \frac {1}{z ^ {n} (1 + \frac {1}{z ^ {n}})} \\ & = z ^ {n} (1 - \frac {1}{z ^ {n}} + \frac {1}{z ^ {2 n}} - \frac {1}{z ^ {3 n}} + \dots) \\ & = z ^ {n} - 1 + \frac {1}{z ^ {n}} - \frac {1}{z ^ {2 n}} + \dots \end{array}
$$

∵最高次正幂为 $z^{n},\therefore z=\infty$ 为 $f(z)$ 的n级极点，且 $C_{-1}=0$ 

$$
\therefore \operatorname{Res} [ f (z), \infty ] = - C _ {- 1} = 0
$$

$$
\begin{array}{r l} \therefore & \oint_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {n = 0} ^ {n - 1} \operatorname{Res} [ f _ {(} z), z _ {k} ] = 2 \pi \mathrm{i} \{- \operatorname{Res} [ f (z), \infty ] \} \\ & = 2 \pi \mathrm{i} [ - (- C _ {- 1}) ] = 0 \end{array}
$$

13. 计算下列积分：

(1) $\int_{0}^{2\pi}\frac{1}{5 + 3\sin\theta}\mathrm{d}\theta ;$ 

解 令 $z = \mathrm{e}^{\mathrm{i}\theta}$ 则 $\mathrm{dz} = \mathrm{i}z\mathrm{d}\theta$ $\mathrm{d}\theta = \frac{\mathrm{dz}}{\mathrm{i}z}$ 

$$
\sin \theta = \frac {1}{2 \mathrm{i}} (\mathrm{e} ^ {\mathrm{i} \theta} - e ^ {- \mathrm{i} \theta}) = \frac {z ^ {2} - 1}{2 \mathrm{i} z}
$$

$$
\begin{array}{r l} \text {原式} & = \oint_ {| z | = 1} \frac {1}{5 + 3 \frac {z ^ {2} - 1}{2 i z}} \frac {\mathrm{d} z}{i z} = \oint_ {| z | = 1} \frac {2}{1 0 i z + 3 z ^ {2} - 3} \mathrm{d} z \\ & = \oint_ {| z | = 1} \frac {2}{(\sqrt {3} z + \frac {5}{\sqrt {3}} i) ^ {2} + (\frac {4}{\sqrt {3}}) ^ {2}} d z \\ & = \oint_ {| z | = 1} \frac {2}{(\sqrt {3} z + \frac {5}{\sqrt {3}} i - \frac {4}{\sqrt {3}} i) (\sqrt {3} z + \frac {5}{\sqrt {3}} i + \frac {4}{\sqrt {3}} i)} \mathrm{d} z \\ & = \oint_ {| z | = 1} \frac {2}{\sqrt {3} (z + \frac {i}{3}) \sqrt {3} (z + 3 i)} \mathrm{d} z \\ & = 2 \pi i (\frac {2}{3} \frac {1}{z + 3 i}) | z = - \frac {i}{3} \\ & = \frac {\pi}{2} \end{array}
$$

(2) $\int_{0}^{2\pi}\frac{\sin^{2}\theta}{a+b\cos\theta}\mathrm{d}\theta(a>b>0)$ 解

$$
\because z ^ {2} + \frac {2 a}{b} z + 1 = \{z - (\frac {- a}{b} + \sqrt {\frac {a ^ {2}}{b ^ {2}} - 1}) \} \{z - (- \frac {a}{b} - \sqrt {\frac {a ^ {2}}{b ^ {2}} - 1}) \}
$$

$$
0 <   \left| - \frac {a}{b} + \sqrt {\frac {a ^ {2}}{b ^ {2}} - 1} \right| = \frac {1}{1 - \frac {a}{b} - \sqrt {\frac {a ^ {2}}{b ^ {2}} - 1}} <   1 (a > b > 0)
$$

∴ 原式 = $-\frac{\pi}{b}$ {Res[ $\frac{(z^{2}-1)^{2}}{z^{2}(z^{2}+\frac{2a}{b}z+1)}$ , 0]

$$
\begin{array}{l} + \operatorname{Res} \left[ \frac {(z ^ {2} - 1) ^ {2}}{z ^ {2} (z ^ {2} + \frac {2 a}{b} z + 1)}, (- \frac {a}{b} + \sqrt {\frac {a ^ {2}}{b ^ {2}} - 1}) \right] \\ = \frac {- \pi}{b} (- \frac {2 a}{b} + \frac {2}{b} \sqrt {a ^ {2} + b ^ {2}}) \\ = \frac {2 \pi}{b ^ {2}} (a - \sqrt {a ^ {2} - b ^ {2}}) \end{array}
$$

(3) $\int_{-\infty}^{+\infty} \frac{1}{(1 + x^2)^2} \, \mathrm{d}x$ 

解

如图5-1，当 $r > 1$ 时，由留数定理知：

$$
\begin{array}{r l} \int_ {0} ^ {r} \frac {\mathrm{d} x}{(1 + x ^ {2}) ^ {2}} & = \frac {1}{2} \int_ {- r} ^ {r} \frac {\mathrm{d} x}{(1 + x ^ {2}) ^ {2}} \\ & = - \frac {1}{2} \int_ {r _ {r}} \frac {\mathrm{d} z}{(1 + z ^ {2}) ^ {2}} \\ & + \pi \mathrm{iRes} [ \frac {1}{(1 + z ^ {2}) ^ {2}}, \mathrm{i} ] \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/c87baf03b0adb59b617cf6eb0afeba26e7d096dff1fcfba055a28320c3b2decc.jpg)


$$
\because \left| \int_ {\Gamma_ {r}} \frac {\mathrm{d} z}{(1 + z ^ {2}) ^ {2}} \right| \leqslant \frac {\pi r}{(r ^ {2} - 1)} \rightarrow 0 (r \rightarrow + \infty)
$$


图5-1


$$
\operatorname{Res} \left[ \frac {1}{(1 + z ^ {2}) ^ {2}}, i \right]
$$

$$
= \frac {1}{(2 - 1) !} [ (z + i) ^ {- 2} ] ^ {(2 - i)} | _ {z = i} = - \frac {i}{4}
$$

$$
\begin{array}{r l}\therefore \int_ {- \infty} ^ {+ \infty} \frac {1}{(1 + x ^ {2}) ^ {2}} \mathrm{d} x&= 2 \int_ {0} ^ {+ \infty} \frac {1}{(1 + x ^ {2}) ^ {2}} \mathrm{d} x = 2 \lim _ {r \rightarrow + \infty} \int_ {0} ^ {r} \frac {\mathrm{d} x}{(1 + x ^ {2}) ^ {2}}\\&= 2 \pi \mathrm{i} \frac {- \mathrm{i}}{4} = \frac {\pi}{2}\end{array}
$$

$$
\int_ {0} ^ {+ \infty} \frac {x ^ {2}}{1 + x ^ {4}} \mathrm{d} x
$$

解 设 $f(z) = \frac{z^2}{1 + z^4}$ 它在上半平面内有两个一级极点

$$
z _ {1} = \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}} \quad z _ {2} = \mathrm{e} ^ {\frac {3}{4} \pi \mathrm{i}} \quad 1 + z ^ {4} = 0 \quad z = \sqrt [ 4 ]{- 1} = \mathrm{e} ^ {\frac {\pi + 2 k \pi}{4} \mathrm{i}} \quad k = 0, 1, 2, 3
$$

$$
\begin{array}{r l} \operatorname{Res} [ f (z), z _ {1} ] & = \frac {z ^ {2}}{(1 + z ^ {4}) ^ {\prime}} \Bigg | _ {z = e ^ {\frac {\pi}{4} i}} = \frac {z ^ {2}}{4 z ^ {3}} | _ {z = e ^ {\frac {\pi}{4} i}} \\ & = \frac {1}{4 z} | _ {z = e ^ {\frac {\pi}{4} i}} = \frac {1}{4} e ^ {- \frac {\pi}{4} i} \end{array}
$$

$$
\begin{array}{r l} \operatorname{Res} [ f (z), z _ {2} ] & = \frac {z ^ {2}}{(1 + z ^ {4}) ^ {j}} \Bigg | _ {z = e ^ {\frac {3}{4} \mathrm{xi}}} = \frac {z ^ {2}}{4 z ^ {3}} \bigg | _ {z = e ^ {\frac {3}{4} \mathrm{xi}}} \\ & = \frac {1}{4 z} \big | _ {z = e ^ {\frac {3}{4} \mathrm{xi}}} = \frac {1}{4} \mathrm{e} ^ {- \frac {3}{4} \mathrm{xi}} \end{array}
$$

$$
\begin{array}{r l} \therefore \int_ {- \infty} ^ {+ \infty} \frac {x ^ {2}}{1 + x ^ {4}} \mathrm{d} x & = 2 \pi \mathrm{i} \{\operatorname{Res} [ f (z), z _ {1} ] + \operatorname{Res} [ f (z), z _ {2} ] \} \\ & = 2 \pi \mathrm{i} (\frac {1}{4} \mathrm{e} ^ {- \frac {\pi}{4} \mathrm{i}} + \frac {1}{4} \mathrm{e} ^ {- \frac {3}{4} \pi \mathrm{i}}) \\ & = 2 \pi \mathrm{i} \frac {1}{4} (- \sqrt {2} \mathrm{i}) = \frac {\sqrt {2}}{2} \pi \end{array}
$$

$$
\therefore \int_ {0} ^ {+ \infty} \frac {x ^ {2}}{1 + x ^ {4}} \mathrm{d} x = \frac {\sqrt {2}}{4} \pi
$$

$$
\int_ {- \infty} ^ {+ \infty} \frac {\cos x}{x ^ {2} + 4 x + 5} \mathrm{d} x \tag {5}
$$

解 设 $r > 3$ ，由留数定理

$$
\begin{array}{l} \int_ {- r} ^ {r} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x ^ {2} + 4 x + 5} \mathrm{d} x \\ = 2 \pi \mathrm{iRes} \left[ \frac {\mathrm{e} ^ {\mathrm{i} x}}{z ^ {2} + 4 z + 5}, - 2 + \mathrm{i} \right] \\ - \int_ {r _ {r}} \frac {\mathrm{e} ^ {\mathrm{i} x}}{z ^ {2} + 4 z + 5} \mathrm{d} z \end{array}
$$

当 $z = z + \mathrm{i}y\in \Gamma ,$ 时

$$
\left| \mathrm{e} ^ {\mathrm{i} z} \right| = \mathrm{e} ^ {y} \leqslant 1
$$

$$
\therefore \left| \int_ {r _ {r}} \frac {e ^ {i y}}{y ^ {2} + 4 y + 5} d y \right|
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/1aa6ac14ccdf8ddc82e79c319bc6d1ec23bf11eb553ae725693538d8df1c9083.jpg)


$$
\leqslant \frac {\pi r}{r ^ {2} - 4 r - 5} \rightarrow 0 (r \rightarrow + \infty)
$$


图5-2


$$
\begin{array}{r l} & \because \operatorname{Res} [ \frac {\mathrm{e} ^ {\mathrm{i} z}}{z ^ {2} + 4 z + 5}, - 2 + \mathrm{i} ] \\ & = \frac {\mathrm{e} ^ {\mathrm{i} z}}{2 z + 4} | _ {z = - 2 + i} = \frac {\mathrm{e} ^ {- 1 - 2 \mathrm{i}}}{2 \mathrm{i}} \end{array}
$$

$$
\begin{array}{r l}\therefore \int_ {- \infty} ^ {+ \infty} \frac {\cos x}{x ^ {2} + 4 x + 5} d x&= \lim _ {r \rightarrow + \infty} \operatorname{Re} [ \int_ {- r} ^ {r} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x ^ {2} + 4 x + 5} d x ]\\&= \operatorname{Re} (\pi \mathrm{e} ^ {- 1 - 2 i})\\&= \frac {\pi \cos 2}{\mathrm{e}}\end{array}
$$

$$
\int_ {- \infty} ^ {+ \infty} \frac {x \sin x}{1 + x ^ {2}} \mathrm{d} x \tag {6}
$$

解 这里 $m = 2, n = 1$ 

$$
\therefore m - n = 1
$$

$\therefore R(z)$ 在实轴上无孤立奇点

故所求积分存在

$$
R (z) = \frac {z}{1 + z ^ {2}}
$$

在上半平面内有一级极点 $z = \mathrm{i}$ 

故

$$
\int_ {- \infty} ^ {+ \infty} \frac {x}{1 + x ^ {2}} \mathrm{e} ^ {\mathrm{i} x} \mathrm{d} x = 2 \pi \mathrm{i} \operatorname{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} z}, \mathrm{i} ] = 2 \pi \mathrm{i} \frac {\mathrm{e} ^ {- 1}}{2} = \pi \mathrm{ie} ^ {- 1}
$$

$$
\therefore \int_ {- \infty} ^ {+ \infty} \frac {x \sin x}{1 + x ^ {2}} \mathrm{d} x = \pi \mathrm{e} ^ {- 1}
$$

14. 试用下图中的积分路线，求 $\int_0^{+\infty} \frac{\sin x}{x} \, \mathrm{d}x$ 

解 $\int_0^{+\infty}\frac{\sin x}{x}\mathrm{d}x = \frac{1}{2}\int_{-\infty}^{+\infty}\frac{\sin x}{x}\mathrm{d}x$ 

由柯西-古萨基本定理有：

$$
\int_ {- R} ^ {- r} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x} \mathrm{d} x + \int c _ {r} \frac {\mathrm{e} ^ {\mathrm{i} x}}{z} \mathrm{d} z + \int_ {r} ^ {R} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x} \mathrm{d} x
$$

$$
\begin{array}{l} + \mathrm{i} \int_ {0} ^ {\pi} \frac {\mathrm{e} ^ {\mathrm{i} (R + \mathrm{i} y)}}{R + \mathrm{i} y} \mathrm{d} y \\ + \int_ {R} ^ {- R} \frac {\mathrm{e} ^ {\mathrm{i} (x + \pi)}}{x + \pi \mathrm{i}} \mathrm{d} x + \mathrm{i} \int_ {\pi} ^ {0} \frac {\mathrm{e} ^ {\mathrm{i} (- R + \mathrm{i} y)}}{- R + \mathrm{i} y} \mathrm{d} y = 0 \end{array}
$$

令 $x = -t$ ，有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/4632195d3efb39ea151db1db2c825815a514daf184bf4503e755a9c3bbf29c73.jpg)


$$
\int_ {- R} ^ {- r} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x} \mathrm{d} x = \int_ {R} ^ {r} \frac {\mathrm{e} ^ {- \mathrm{i} t}}{t} \mathrm{dt} = - \int_ {r} ^ {R} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x} \mathrm{dx}
$$

图5-3

故 $\int_{-R}^{-r}\frac{\mathrm{e}^{\mathrm{i}x}}{x}\mathrm{d}x + \int_{r}^{R}\frac{\mathrm{e}^{\mathrm{i}x}}{x}\mathrm{d}x = 2\mathrm{i}\int_{r}^{R}\frac{\sin x}{x}\mathrm{d}x$ 

$$
\int_ {0} ^ {\pi} \frac {\mathrm{e} ^ {\mathrm{i} (R + \mathrm{i} y)}}{R + \mathrm{i} y} \mathrm{d} y = \int_ {0} ^ {\pi} \frac {\mathrm{e} ^ {- y} \mathrm{e} ^ {\mathrm{i} R}}{R + \mathrm{i} y} \mathrm{d} y = \mathrm{e} ^ {\mathrm{i} R} \int_ {0} ^ {\pi} \frac {\mathrm{e} ^ {- y}}{R + \mathrm{i} y} \mathrm{d} y \xrightarrow {R \to \infty} 0
$$

同理

$$
\int_ {\pi} ^ {0} \frac {e ^ {i (- R + i y)}}{- R + i y} \stackrel {R \rightarrow \infty} {\rightarrow} 0
$$

又

$$
\int_ {R} ^ {- R} \frac {\mathrm{e} ^ {\mathrm{i} (x - \pi)}}{x - \pi} \mathrm{d} x = \int_ {R} ^ {- R} \frac {\mathrm{e} ^ {\mathrm{i} x} \cdot \mathrm{e} ^ {- \mathrm{i} \pi}}{x - \pi} \mathrm{d} x \stackrel {R \rightarrow \infty} {\rightarrow} 0
$$

由例4知 $\lim_{r\to \infty}\int_{C_r}\frac{\mathrm{e}^{\mathrm{i}z}}{z}\mathrm{d}z = -\pi \mathrm{i}$ 

故

$$
2 \mathrm{i} \int_ {0} ^ {+ \infty} \frac {\sin x}{x} \mathrm{d} x = \pi \mathrm{i}
$$

即

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x} \mathrm{d} x = \frac {\pi}{2}
$$

*15. 利用公式(5·4·1)计算下列积分

$$
\oint_ {| z | = 3} \frac {1}{z} \mathrm{d} z; (2) \oint_ {| z | = 3} \frac {z}{z ^ {2} - 1} \mathrm{d} z; (3) \oint_ {| z | = 3} \operatorname{tg} z \mathrm{d} z; (4) \oint_ {| z | = 3} \frac {1}{z (z + 1)} \mathrm{d} z
$$

解

已知 $\oint_{c=3}^{f'(z)}\frac{f(z)}{f(z)}\mathrm{d}z = 2\pi i(N - P)(N:\text{零点个数},P:\text{极点个数})$ 

(1) 设 $f(z) = z$ ，则 $f(z)$ 在 $|z| = 3$ 内只有一个 1 级零点故

$$
\oint_ {| z | = 3} \frac {1}{z} = 2 \pi i
$$

(2) 设 $f(z) = z^2 - 1$ 则 $z = \pm 1$ 是 $f(z)$ 的 1 级零点

$$
\oint_ {| z | = 3} \frac {z}{z ^ {2} - 1} \mathrm{d} z = \frac {1}{2} \oint_ {| z | = 3} \frac {2 z}{z ^ {2} - 1} \mathrm{d} z = \frac {1}{2} 2 \pi \mathrm{i} \cdot 2 = 2 \pi \mathrm{i}
$$

(3) 设 $f(z) = \cos z$ 则 $f(z)$ 在 $|z| = 3$ 内有两个零点

$$
\oint_ {| z | = 3} \operatorname{tg} z \mathrm{d} z = - \oint_ {| z | = 3} \frac {- \sin z}{\cos z} \mathrm{d} z = - 2 \pi \mathrm{i} \cdot 2 = - 4 \pi \mathrm{i}
$$

$$
(4) \oint_ {| z | = 3} \frac {1}{z (z + 1)} \mathrm{d} z = \oint_ {| z | = 3} \left(\frac {1}{z} - \frac {1}{z + 1}\right) \mathrm{d} z - \oint_ {| z | = 3} \frac {1}{z} \mathrm{d} z - \oint_ {| z | = 3} \frac {1}{z + 1} \mathrm{d} z
$$

而 $z$ 和 $z + 1$ 在 $|z| = 3$ 内分别只有一个零点故

$$
\oint_ {| z | = 3} \frac {1}{z} \mathrm{d} z = 2 \pi \mathrm{i} \quad \oint_ {| z | = 3} \frac {1}{z + 1} \mathrm{d} z = 2 \pi \mathrm{i}
$$

故 $\oint_{|z|=3} \frac{1}{z(z+1)} dz = 0$ 

16. 设 $C$ 为正向分段光滑简单闭曲线，$f$ 在 $C$ 及其内部的邻域解析，在 $C$ 上无零点，在内部恰有一个单零点 $z_0$。试证：

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {z f ^ {\prime} (z)}{f (z)} \mathrm{d} z = z _ {0}
$$

证明 因为 $z_0$ 是 $f(z)$ 的一阶 0 点，故存在 $R_p > 0$ 当 $0 < |z - z_0| < R_p$ 时

$$
f (z) = (z - z _ {0}) g _ {p} (z)
$$

其中 $g_{p}(z)$ 是 $\vert z - z_0\vert < R_p$ 内无零点的解析函数，从而

$$
\frac {f ^ {\prime} (z)}{f (z)} = \frac {1}{z - z _ {0}} + \frac {g _ {p} ^ {\prime} (z)}{g _ {p} (z)} \quad (0 <   | z - z _ {0} | <   R _ {p})
$$

故

$$
\operatorname{Res} (z \frac {f ^ {\prime} (z)}{f (z)}, z _ {0}) = z _ {0}
$$

又 $\frac{zf'(z)}{f(z)}$ 在 $C$ 内只有奇点 $z_0$ ，故由留数定理有

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {z f ^ {\prime} (z)}{f (z)} \mathrm{d} z = \operatorname{Res} (\frac {z f ^ {\prime} (z)}{f (z)}, z _ {0}) = z _ {0}
$$

*17. 设 $\varphi(z)$ 在 $C: |z| = 1$ 上及其内部解析, 且在 $C$ 上 $|\varphi(z)| < 1$ , 证明: 在 $C$ 内只有一个 $z_0$ 使 $\varphi(z_0) = z_0$ 。

证明 设 $f(z) = -z, g(z) = \varphi(z)$ 则

当 $|z| = 1$ 时 $|f(z)| = |z| = 1$ $|g(z)| = |\varphi (z)| <   1$ 

故 $\varphi(z) - z$ 在 $|z| < 1$ 内的零点个数与 $-z$ 相同。即有一个，从而在 $C$ 内只有一点 $z_0$ 使 $\varphi(z_0) = z_0$ 

*18. 证明: 当 $|a| > e$ 时, 方程 $\mathbf{e}^z - az^n = 0$ 在单位圆 $|z| = 1$ 内有 $n$ 个根。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/295c2d87cd92468da226c4a272e3a3c3acfad075cf6a3c788f422d931c2140e3.jpg)


证明 设 $f(z) = az^n$ $g(z) = -\mathrm{e}^{z}$ 

当 $|z| = 1$ 时 $|f(z)| = |a||z|^n = |a| > \mathrm{e}, |g(z)| = \mathrm{e}^{\cos \theta} \leqslant \mathrm{e}$ 

故 $e^{z} - az^{n}$ 在 $|z| < 1$ 内的零点的个数与 $az^{n}$ 相同，即有 $n$ 个。

*19. 证明: 方程 $z^7 - z^3 + 12 = 0$ 的根都在 $1 \leqslant |z| \leqslant 2$ 内

证明 (1) 设 $f(z) = z^7 \quad g(z) = -z^3 + 12$ 

当 $|z|=2$ 时，$|f(z)|=128$，$|g(z)|=|-z^3+12|\le8+12=20<128$，故

$z^7 - z^3 + 12$ 在 $|z| < 2$ 内的零点个数与 $z^7$ 相同即7个

(2) 设 $f(z) = 12$ , $g(z) = z^7 - z^3$ 

当 $|z| = 1$ 时 $|f(z)| = 12, |g(z)| \le |z^7| + |z^3| = 2$ 

从而 $z^7 - z^3 + 12$ 在 $|z| < 1$ 零点个数为0

由①②可知方程 $z^7 - z^3 + 12 = 0$ 的根都在圆环域 $1<|z|<2$ 内。

## 第六章 共形映射

有规则必有例外。

——塞万提斯

## 导学

共形映射是从几何的角度对解析函数的性质和应用进行讨论,它在流体力学、电磁学、热传导理论等领域有广泛的应用,它能把在比较复杂区域上所讨论的问题转化到比较简单区域上讨论。本章先介绍共形映射的概念和性质,然后进一步研究分式线性函数和几个初等函数所构成的共形映射的性质。

## 习题全解

1. 求 $w = z^2$ 在 $z = i$ 处的伸缩率和旋转角。问： $w = z^2$ 将经过点 $z = i$ 且平行于实轴正向的曲线的切线方向映射成 $w$ 平面上那一个方向？并作图。

解 $\because w' = 2z; w'|_{z=i} = 2i$ 

$\therefore |w^{\prime}(\mathrm{i})| = |2\mathrm{i}| = 2$ 伸缩率

$\arg w^{\prime}(i) = \arg (2i) = \frac{\pi}{2}$ 旋转角（即转动角）


图6-1


$$
\begin{array}{l} = \oint_ {c} z ^ {- 2} \mathrm{d} z + \oint_ {c} z ^ {- 1} \mathrm{d} z + \sum_ {n = 0} ^ {\infty} \oint_ {c} z ^ {n} \mathrm{d} z \\ = 0 + 2 \pi \mathrm{i} + 0 = 2 \pi \mathrm{i} \end{array}
$$

已知： $\oint_{c} \frac{\mathrm{d}z}{(z - z_0)^{n+1}} = \begin{cases} 0 & n \neq 0 \\ 2\pi i & n = 0 \end{cases}$ 

$f(z) = z^n$ 在 $|z| < 1$ 内解析

## 第五章 留数

领悟音乐的人，能从一切世俗的烦恼中超脱出来。
——贝多芬

## 导学

留数理论是复积分和复级数理论相结合的产物，除提供了计算积分的新方法外，本身也是复变函数论的重要理论。本章以洛朗级数为工具，对解析函数的孤立奇点进行分类研究。然后介绍留数定理，应用留数定理可把计算沿闭曲线的积分转化为计算在孤立奇点处的留数，应用留数定理还可计算一些定积分和广义积分。

而算留数无非是算算导数及极限, 这就容易多了。高等数学中一些复杂难解的积分, 用留数就很快地解了, 这表明, 学新东西后要善于回头。

## 习题全解

1. 下列函数有些什么奇点？如果是极点，指出它的级：

(1) $\frac{1}{z(z^2 + 1)^2}$ 

解 方法一 $\frac{1}{f(z)} = z(z - i)^2 (z + i)^2$ 

当 $z = 0$ 时是 $\frac{1}{f(z)}$ 的一级零点。

当 $z = \pm i$ 时是 $\frac{1}{f(z)}$ 的二级零点。

$\therefore z = 0$ 是 $f(z)$ 的一级极点。

$z = \pm i$ 是 $f(z)$ 的二级极点。

方法二 $f(z) = \frac{1}{z}\frac{1}{(z^2 + 1)^2} = \frac{1}{z}\varphi (z)$ 且 $\varphi (z)\neq 0$ ，当 $z = 0$ 时 $\therefore z = 0$ 是 $f(z)$ 的一级极点。

$f(z) = \frac{1}{(z - \mathrm{i})^2} \cdot \frac{1}{z(z + \mathrm{i})^2} = \frac{1}{(z - \mathrm{i})^2}\varphi (z)$ 且 $\varphi (z) \neq 0$ ，当 $z = \mathrm{i}$ 时 $\therefore z = \mathrm{i}$ 是 $f(z)$ 的二级极点。

同理 $z = -\mathrm{i}$ 是 $f(z)$ 的二级极点。

(2) $\frac{\sin z}{z^3}$ 

解 $z = 0$ 是奇点。

$$
\begin{array}{r l} \frac {\sin z}{z ^ {3}} & = \frac {1}{z ^ {3}} (z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} \dots) \\ & = \frac {1}{z ^ {2}} - \frac {1}{3 !} + \frac {z ^ {2}}{5 !} \dots \end{array}
$$

∴ z = 0 是 $f(z)$ 的二级极点。

(3) $\frac{1}{z^3 - z^2 - z + 1}$ 

$$
\begin{array}{r l} \frac {1}{z ^ {3} - z ^ {2} - z + 1} & = \frac {1}{z ^ {2} (z - 1) - (z - 1)} = \frac {1}{(z ^ {2} - 1) (z - 1)} \\ & = \frac {1}{(z + 1) (z - 1) ^ {2}} \end{array}
$$

∴ z = -1 是 $f(z)$ 的一级极点。

$z = 1$ 是 $f(z)$ 的二级极点。

(4) $\frac{\ln(z + 1)}{z}$ 

解 $\frac{\ln(z + 1)}{z} = \frac{1}{z} (z - \frac{z^2}{2} +\frac{z^3}{3} -\dots) = 1 - \frac{z}{2} +\frac{z^2}{3} -\dots$ 

∴ 不包括负幂项

$z = 0$ 为可去奇点。

$z = -1$ 也是奇点，但它不是孤立奇点。

$\because \ln z$ 在 $z = 0$ 及负实轴上处处不解析，

$\therefore \ln (z + 1)$ 在 $z = -1$ 及此外的负实轴上也是处处不解析。

即 $z = -1$ 不是孤立奇点。

(5) $\frac{z}{(1+z^{2})(1+e^{\pi z})}$ ; 

解 方法一

$1 + z^{2} = 0 \Rightarrow z = \pm i$ ，故 $z = \pm i$ 是 $1 + z^{2}$ 的一级零点。

$$
1 + e ^ {x x} = 0 \Rightarrow e ^ {x x} = - 1
$$

$$
\therefore \pi z = \mathrm{Ln} (- 1) = \ln | - 1 | + \mathrm{i} (\pi + 2 \pi k) = \mathrm{i} \pi (2 k + 1)
$$

$$
\therefore z = \mathrm{i} (2 k + 1)
$$

当 $k = 0, z = \mathrm{i}, k = -1, z = -\mathrm{i}$ 

$$
\because (1 + e ^ {x}) \mid_ {x = i (2 k + 1)} = 0
$$

$$
\begin{array}{r l} (1 + \mathrm{e} ^ {\pi x}) ^ {\prime} | _ {z = \mathrm{i} (2 k + 1)} & = \pi \mathrm{e} ^ {\pi x} | _ {z = \mathrm{i} (2 k + 1)} \\ & = \pi [ \cos \pi (2 k + 1) + \mathrm{i} \sin \pi (2 k + 1) ] \\ & = - \pi \neq 0 \end{array}
$$

$\therefore z_{k}=i(2k+1)$ $k=0,\pm1,\cdots$ 是 $1+e^{xz}$ 的一级零点。

综上可知：

$z = \pm i$ 为 $f(z)$ 的二级极点。

$z_{k}=i(2k+1), k=1, \pm 2\cdots$ 为 $f(z)$ 的一级极点

方法二

$$
\begin{array}{r l} 1 + \mathrm{e} ^ {\pi x} & = 1 + \mathrm{e} ^ {\pi x - (2 k + 1) \pi i + (2 k + 1) \pi i} \\ & = 1 - \mathrm{e} ^ {x [ z - (2 k + 1) \mathrm{i} ]} \\ & = 1 - \{1 + \pi [ z - (2 k + 1) \mathrm{i} ] + \frac {1}{2 !} [ \pi (z - 2 k + 1) \mathrm{i} ] ^ {2} + \dots \} \\ & = - \pi [ z - (2 k + 1) \mathrm{i} ] - \frac {\pi^ {2}}{2 !} [ z - (2 k + 1) \mathrm{i} ] ^ {2} - \dots \\ & = - [ z - (2 k + 1) \mathrm{i} ] \{\pi + \frac {\pi^ {2}}{2 !} [ z - (2 k + 1) \mathrm{i} ] + \dots \} \end{array}
$$

∴ 可知: $z_{k}=(2k+1)\mathrm{i}\quad k=0,\pm1,\cdots$ 是 $1+\mathrm{e}^{*}$ 的一级零点

$\therefore z_{k} = (2k + 1)\mathrm{i}$ 为 $\frac{1}{1 + \mathrm{e}^{\pi x}}$ 的一级极点。

$$
(6) \frac {1}{\mathrm{e} ^ {x - 1}}
$$

解 方法一

$$
\lim _ {x \to 1 ^ {-}} e ^ {\frac {1}{x - 1}} = 0 \quad \lim _ {x \to 1 ^ {+}} e ^ {\frac {1}{x - 1}} = + \infty
$$

$\therefore \lim_{z \to 1} \frac{1}{z-1}$ 不存在。

∴z=1 为 $f(z)$ 的本性奇点。

方法二

$$
e ^ {\frac {1}{z - 1}} = 1 + \frac {1}{z - 1} + \frac {1}{2 !} \frac {1}{(z - 1) ^ {2}} + \dots
$$

含无穷多个负幂项

$\therefore z = 1$ 是 $f(z)$ 的本性奇点。

(7) $\frac{1}{z^2(e^x - 1)}$ 

解 方法一

$$
\mathrm{e} ^ {x} - 1 = 0 \Rightarrow \mathrm{e} ^ {x} = 1
$$

$$
z = \mathrm{Ln} 1 = \ln | 1 | + \mathrm{i} (0 + 2 k \pi) = 2 k \pi \mathrm{i} \quad k = 0, \pm 1, \dots
$$

$$
\because \left(\mathrm{e} ^ {z} - 1\right) \mid_ {z = 2 k \pi i} = 0
$$

$$
\left(\mathrm{e} ^ {z} - 1\right) ^ {\prime} \mid_ {z = 2 k \pi i} = \mathrm{e} ^ {z} \mid_ {z = 2 k \pi i} = 1 \neq 0
$$

∴z=2kπi 是 $e^{z}-1$ 的一级零点。

$\therefore z = 0$ 是 $f(z)$ 的三级极点。

$z_{k}=2k\pi i,k=\pm1,\cdots$ 为 $f(z)$ 的一级极点。

方法二

$$
\begin{array}{r l} \mathrm{e} ^ {z} - 1 & = (1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots) - 1 \\ & = z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots \\ & = z (1 + \frac {z}{2 !} + \frac {z ^ {2}}{3 !} + \dots) \end{array}
$$

∴z=0 是 $e^{x}-1$ 的一级零点。

$$
\begin{array}{r l} \mathrm{e} ^ {z} - 1 & = \mathrm{e} ^ {z - 2 k \pi \mathrm{i} + 2 k \pi \mathrm{i}} - 1 \\ & = \mathrm{e} ^ {z - 2 k \pi \mathrm{i}} - 1 \\ & = (1 + (z - 2 k \pi \mathrm{i}) + \frac {(z - 2 k \pi \mathrm{i}) ^ {2}}{2 !} + \dots) - 1 \\ & = (z - 2 k \pi \mathrm{i}) [ 1 + \frac {z - 2 k \pi \mathrm{i}}{2 !} + \frac {(z - 2 k \pi \mathrm{i}) ^ {2}}{3 !} + \dots ] \end{array}
$$

∴ $z_{k}=2k\pi i$ 是 $e^{z}-1$ 的一级零点。

(8) $\frac{z^{2n}}{1+z^{n}}$ (n为正整数)

解 方法一

$$
\begin{array}{r l} & z ^ {n} + 1 = 0 \Rightarrow z ^ {n} = - 1 \\ \therefore z _ {k} = \sqrt [ n ]{- 1} = \cos \frac {\pi + 2 k \pi}{n} + \mathrm{i} \sin \frac {\pi + 2 k \pi}{n}, k = 0, 1, \dots , n - 1 \\ \because \lim _ {z \to z _ {k}} \frac {z ^ {2 n}}{1 + z ^ {n}} = \infty \end{array}
$$

∴ $z=z_{k}$ 是 $f(z)$ 的极点。

$z_{k}(k=0,1,\cdots,n-1)$ 是 $z^{*}+1=0$ 的所有根。

$$
\therefore z ^ {n} + 1 = (z - z _ {0}) \dots (z - z _ {n - 1}) = 0
$$

∴ $z = z_{k}$ 是 $f(z)$ 的一级极点。

方法二

令 $P(z) = z^{2n}$ $Q(z) = 1 + z^n$ 

$P(z), Q(z)$ 在 $z_k$ 解析，且 $P(z_k) \neq 0, Q(z_k) = 0$ 

$$
Q ^ {\prime} (z _ {k}) = n z _ {k} ^ {n - 1} \neq 0
$$

$\therefore z = z_{k}$ 是 $f(z)$ 的一级极点。

(9) $\frac{1}{\sin z^2}$ 

解 $\sin z^{2}=z^{2}-\frac{(z^{2})^{3}}{3!}+\cdots=z^{2}(1-\frac{z^{4}}{3!}+\cdots)$ 

∴z=0 是 $\sin z^{2}$ 的二级零点。

∴z=0 是 $f(z)$ 的二级极点。

$$
\because \sin z ^ {2} = 0 \Rightarrow z ^ {2} = \pm k \pi , k = 1, 2, \dots
$$

$$
① z ^ {2} = k \pi \Rightarrow z _ {k} = \pm \sqrt {k \pi}, k = 1, 2, \dots
$$

$$
② z ^ {2} = - k \pi = \mathrm{i} ^ {2} k \pi \Rightarrow z _ {k} = \pm \mathrm{i} \sqrt {k \pi}, k = 1, 2, \dots
$$

$$
\left(\sin z ^ {2}\right) \mid_ {z = x _ {k}} = 0
$$

$$
(\sin z ^ {2}) ^ {\prime} \mid_ {z = z _ {k}} \neq 0
$$

∴ 可知: $z_{k}=\pm\sqrt{k\pi}, z_{k}=\pm i\sqrt{k\pi}(k=1,2,\cdots)$ 均为 $f(z)$ 的一级极点。

2. 求证: 如果 $z_0$ 是 $f(z)$ 的 $m (m > 1)$ 级零点, 那末 $z_0$ 是 $f'(z)$ 的 $m - 1$ 级零点。

证明 $\because z_0$ 是 $f(z)$ 的 $m$ 级零点

$$
\begin{array}{r l} & {\therefore f (z) = (z - z _ {0}) ^ {m} \varphi (z), \varphi (z) \text {在} z _ {0} \text {解析且} \varphi (z _ {0}) \neq 0} \\ & {\because f ^ {\prime} (z) = m (z - x _ {0}) ^ {m - 1} \varphi (z) + (z - z _ {0}) ^ {m} \dot {\varphi} (z)} \\ & {\qquad = (z - z _ {0}) ^ {m - 1} [ m \varphi (z) + (z - z _ {0}) \varphi^ {\prime} (z) ]} \end{array}
$$

$\varphi(z)$ 在 $z_0$ 解析

令 $g(z) = m\varphi (z) + (z - z_0)\phi (z)$ 

则 $g(z)$ 在 $z_0$ 解析，且 $g(z_0) \neq 0$ 

$\therefore z_0$ 是 $f'(z)$ 的 $m - 1$ 级零点。

3. 验证: $z = \frac{\pi}{2} \mathrm{i}$ 是 $\operatorname{ch} z$ 的一级零点

证明 方法一

$$
\mathrm{ch} z = \frac {\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}}{2}
$$

chz 在 $z=\frac{\pi}{2}i$ 解析

$$
\mathrm{ch} \frac {\pi}{2} \mathrm{i} = \frac {\mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}} + \mathrm{e} ^ {- \frac {\pi}{2} \mathrm{i}}}{2} = \frac {1}{2} [ \cos \frac {\pi}{2} + \mathrm{i} \sin \frac {\pi}{2} + \cos \frac {\pi}{2} - \mathrm{i} \sin \frac {\pi}{2} ] = 0
$$

$$
\begin{array}{r l} (\mathrm{ch} z) ^ {\prime} \mid_ {z = \frac {\pi}{2} i} & = (\mathrm{sh} z) \mid_ {z = \frac {\pi}{2} i} = \frac {\mathrm{e} ^ {\frac {\pi}{2} i} - \mathrm{e} ^ {- \frac {\pi}{2} i}}{2} \\ & = \frac {1}{2} (\cos \frac {\pi}{2} + \mathrm{i} \sin \frac {\pi}{2} - \cos \frac {\pi}{2} + \mathrm{i} \sin \frac {\pi}{2} ] \\ & = \mathrm{i} \neq 0 \end{array}
$$

∴ $\frac{\pi}{2}i$ 是 chz 的一级零点

方法二

$$
\begin{array}{r l} \mathrm{e} ^ {z} & = \mathrm{e} ^ {z - \frac {\pi}{2} \mathrm{i} + \frac {\pi}{2} \mathrm{i}} = \mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}} \mathrm{e} ^ {z - \frac {\pi}{2} \mathrm{i}} = \mathrm{ie} ^ {z - \frac {\pi}{2} \mathrm{i}} \\ & = \mathrm{i} [ 1 + (z - \frac {\pi}{2} \mathrm{i}) + \frac {1}{2 !} (z + \frac {\pi}{2} \mathrm{i}) ^ {2} + \dots ] \end{array}
$$

$$
\begin{array}{r l} \mathrm{e} ^ {- z} & = \mathrm{e} ^ {- z + \frac {\pi}{2} \mathrm{i} - \frac {\pi}{2} \mathrm{i}} = \mathrm{e} ^ {- \frac {\pi}{2} \mathrm{i}} \mathrm{e} ^ {- (z - \frac {\pi}{2} \mathrm{i})} = - \mathrm{ie} ^ {- (z - \frac {\pi}{2} \mathrm{i})} \\ & = - \mathrm{i} [ 1 - (z - \frac {\pi}{2} \mathrm{i}) + \frac {1}{2 !} (z - \frac {\pi}{2} \mathrm{i}) ^ {2} - \dots ] \end{array}
$$

$$
\begin{array}{r l} \therefore e ^ {x} + e ^ {- x} & = 2 i \left[ (z - \frac {\pi}{2} i) + \frac {1}{3 !} (z - \frac {\pi}{2} i) ^ {3} + \dots \right] \\ & = 2 i (z - \frac {\pi}{2} i) \left[ 1 + \frac {1}{3 !} (z - \frac {\pi}{2} i) ^ {2} + \dots \right] \end{array}
$$

$$
\therefore \frac {e ^ {z} + e ^ {- z}}{2} = i (z - \frac {\pi}{2} i) [ 1 + \frac {1}{3 !} (z - \frac {\pi}{2} i) ^ {2} + \dots ]
$$

$$
\therefore \mathrm{ch} z = (z - \frac {\pi}{2} \mathrm{i}) \mathrm{i} \left[ 1 + \frac {1}{3 !} (z - \frac {\pi}{2} \mathrm{i}) ^ {2} + \dots \right]
$$

$\therefore z = \frac{\pi}{2}\mathrm{i}$ 是 $\operatorname {ch}z$ 的一级零点

4. $z = 0$ 是函数 $(\sin z + \mathrm{sh}z - 2z)^{-2}$ 的几级极点？

解 方法一

$$
\mathrm{sh} z = \frac {\mathrm{e} ^ {x} - \mathrm{e} ^ {- x}}{2}
$$

$$
\sin z = z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots
$$

$$
e ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \frac {z ^ {4}}{4 !} + \frac {z ^ {5}}{5 !} + \dots
$$

$$
e ^ {- z} = 1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {3}}{3 !} + \frac {z ^ {4}}{4 !} - \frac {z ^ {5}}{5 !} + \dots
$$

$$
\therefore \mathrm{e} ^ {z} - \mathrm{e} ^ {- z} = 2 z + 2 \frac {z ^ {3}}{3 !} + 2 \frac {z ^ {5}}{5 !} + \dots
$$

$$
\therefore \mathrm{sh} z = \frac {\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}}{2} = z + \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} + \dots
$$

$$
\begin{array}{r l} \therefore \sin z + \operatorname{sh} z - 2 z & = z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} + \dots - 2 z \\ & = 2 \frac {z ^ {5}}{5 !} + \dots = z ^ {5} (\frac {2}{5 !} + \dots) \end{array}
$$

$$
\therefore (\sin z + \operatorname{sh} z - 2 z) ^ {2} = z ^ {1 0} \left(\frac {2}{5 !} + \dots\right) ^ {2}
$$

∴z=0 是 $\frac{1}{f(z)}$ 的 10 级零点。

故 $z = 0$ 为 $f(z)$ 的10级极点。

方法二

$$
\begin{array}{r l r} {\text {令} f (z) = (\sin z + \mathrm{sh} z - 2 z)} & & {f (0) = 0} \\ {f ^ {\prime} (z) = \cos z + \mathrm{ch} z - 2} & & {f ^ {\prime} (0) = 0} \\ {f ^ {\prime \prime} (z) = - \sin z + \mathrm{sh} z} & & {f ^ {\prime \prime} (0) = 0} \\ {f ^ {\prime \prime \prime} (z) = - \cos z + \mathrm{ch} z} & & {f ^ {\prime \prime \prime} (0) = 0} \\ {f ^ {(4)} (z) = \sin z + \mathrm{sh} z} & & {f ^ {(4)} (0) = 0} \\ {f ^ {(5)} (z) = \cos z + \mathrm{ch} z} & & {f ^ {(5)} (0) \neq 0} \end{array}
$$

∴z=0 是 $f(z)$ 的 5 级零点。

令 $f(z) = z^5 g(z)$ $\because g(0) \neq 0$ 且 $g(z)$ 在0点解析

即 $z = 0$ 是 $\frac{1}{\sin z + \operatorname{sh}z - 2z}$ 的5级极点

$\therefore z = 0$ 为 $\frac{1}{(\sin z + \mathrm{sh}z - 2z)^2}$ 的10级极点

5. 如果 $f(z)$ 和 $g(z)$ 是以 $z_0$ 为零点的两个不恒等于零的解析函数，那末 $\lim_{z \to z_0} \frac{f(z)}{g(z)} = \lim_{z \to z_0} \frac{f'(z)}{g'(z)}$ （或两端均为 $\infty$ ）

证明

$$
\because f (z _ {0}) = g (z _ {0}) = 0 \quad (f (z), g (z) \text {以} z _ {0} \text {为零点})
$$

$f(z), g(z)$ 解析且不恒为 0。

$$
\therefore \frac {f (z)}{g (z)} = \frac {f (z) - f (z _ {0})}{g (z) - g (z _ {0})} = \frac {\frac {f (z) - f (z _ {0})}{z - z _ {0}}}{\frac {g (z) - g (z _ {0})}{z - z _ {0}}}
$$

两边取极限

$$
\begin{array}{r l}\lim _ {z \rightarrow z _ {0}} \frac {f (z)}{g (z)} =&\lim _ {z \rightarrow z _ {0}} \frac {\frac {f (z) - f (z _ {0})}{z - z _ {0}}}{\frac {g (z) - g (z _ {0})}{z - z _ {0}}}\\=&\frac {\lim _ {z \rightarrow z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}}}{\lim _ {z \rightarrow z _ {0}} \frac {g (z) - g (z _ {0})}{z - z _ {0}}}\\=&\frac {f ^ {\prime} (z _ {0})}{g ^ {\prime} (z _ {0})} = \lim _ {z \rightarrow z _ {0}} \frac {f ^ {\prime} (z)}{g ^ {\prime} (z)}\end{array}
$$

(由 $f'(z)$ , $g'(z)$ 也解析 $\Rightarrow$ 连续)。

6. 设函数 $\varphi(z)$ 与 $\psi(z)$ 分别以 $z = a$ 为 $m$ 级与 $n$ 级极点（或零点），那末下列三个函数：

(1) $\varphi(z)\psi(z)$ ; (2) $\frac{\varphi(z)}{\psi(z)}$ ; (3) $\varphi(z)+\psi(z)$ 在 z=a 处各有什么性质?

解

$\because z = a$ 是 $\varphi (z)$ 的 $m$ 级极点

$\therefore \varphi (z) = \frac{1}{(z - a)^m} g_\varphi (z),g_\varphi (z)$ 在 $a$ 点解析且 $g_{\varphi}(a)\neq 0$ 

$\therefore z = a$ 是 $\psi (z)$ 的 $n$ 级极点。

$\therefore \psi (z) = \frac{1}{(z - a)^n} g_\psi (z),g_\psi (z)$ 在 $a$ 点解析且 $g_{\phi}(a)\neq 0$ 

$$
(1) \varphi (z) \psi (z) = \frac {1}{(z - a) ^ {m + n}} g _ {\varphi} (z) g _ {\psi} (z)
$$

$g_{\varphi}(z)g_{\varphi}(z)$ 在 $a$ 解析，且 $g_{\varphi}(a)g_{\varphi}(a)\neq 0$ 

∴z=a 是 $\varphi(z)\psi(z)$ 的 $m+n$ 级极点。

$$
\frac {\varphi (z)}{\psi (z)} = \frac {1}{(z - a) ^ {m - n}} \frac {g _ {\varphi} (z)}{g _ {\phi} (z)} \tag {2}
$$

当 $m > n$ 时， $a$ 是 $m - n$ 级极点

当 $m < n$ 时， $a$ 是 $n - m$ 级极点

当 $m = n$ 时， $a$ 是可去奇点

$$
(3) \varphi (z) + \psi (z) = \frac {1}{(z - a) ^ {m}} g _ {\varphi} (z) + \frac {1}{(z - a) ^ {n}} g _ {\phi} (z)
$$

①当 $m > n$ 则为 $m$ 级极点

②当 $n > m$ 则为 $n$ 级极点（取 $m, n$ 最大者）

③当 $m = n$ 时若 $g_{\varphi}(a) + g_{\phi}(a) \neq 0$ 则 $a$ 为 $n$ 级极点

若 $g_{\varphi}(a) + g_{\psi}(a) = 0$ 则 $a$ 为低于 $n$ 级极点或可去奇点

如 $\varphi(z) = \frac{z}{z - a},\psi(z) = -\frac{a}{z - a},\varphi(z) + \psi(z) = 1$ 

∴z=a 也可能为可去奇点。

7. 函数 $f(z) = \frac{1}{z(z - 1)^2}$ 在 $z = 1$ 处有一个二级极点；这个函数又有下列洛朗展开式：

$$
\frac {1}{z (z - 1) ^ {2}} = \dots + \frac {1}{(z - 1) ^ {5}} - \frac {1}{(z - 1) ^ {4}} + \frac {1}{(z - 1) ^ {3}}, | z - 1 | > 1,
$$

所以“ $z = 1$ 又是 $f(z)$ 的本性奇点”，又其中不含 $(z - 1)^{-1}$ 幂，因此 $\operatorname{Res}[f(z), 1] = 0$ ，这些说法对吗？

解 不对。

$$
f (z) = \frac {1}{z (z - 1) ^ {2}}
$$

$\therefore z = 1$ 是 $f(z)$ 的二级极点

洛朗展开式应在 $0 < |z - 1| < 1$ 内展开

$$
\begin{array}{r l} \frac {1}{z (z - 1) ^ {2}} & = \frac {1}{z} - \frac {1}{z - 1} + \frac {1}{(z - 1) ^ {2}} \\ & = \frac {1}{1 + z - 1} - \frac {1}{z - 1} + \frac {1}{(z - 1) ^ {2}} \\ & = 1 - (z - 1) + (z - 1) ^ {2} - (z - 1) ^ {3} + \dots - \frac {1}{z - 1} + \frac {1}{(z - 1) ^ {2}} \\ & = \frac {1}{(z - 1) ^ {2}} - \frac {1}{z - 1} + 1 - (z - 1) + (z - 1) ^ {2} - (z - 1) ^ {3} + \dots \end{array}
$$

可知: z=1 是 $f(z)$ 的二级极点

且 $\operatorname{Res}[f(z), 1] = C_{-1} = -1$ 

因为孤立奇点的分类必须根据在这个邻域内的洛朗展开式来决定，题中洛朗展开式是在 $|z - 1| > 1$ 展开的，故不符合要求。

8. 求下列各函数 $f(z)$ 是有限奇点处的留数：

$$
(1) \frac {z + 1}{z ^ {2} - 2 z}
$$

解

$z = 0, z = 2$ 均是一级极点

$$
\therefore \operatorname{Res} [ f (z), 0 ] = \frac {z + 1}{z - 2} | _ {z = 0} = - \frac {1}{2}
$$

$$
\operatorname{Res} [ f (z), 2 ] = \frac {z + 1}{z} | _ {z = 2} = \frac {3}{2}
$$

$$
(2) \frac {1 - e ^ {2 z}}{z ^ {4}}
$$

解 方法一

$$
\begin{array}{r l} \frac {1 - e ^ {2 z}}{z ^ {4}} & = \frac {1}{z ^ {4}} \left\{1 - [ 1 + 2 z + \frac {(2 z) ^ {2}}{2 !} + \frac {(2 z) ^ {3}}{3 !} + \dots ] \right\} \\ & = \frac {1}{z ^ {4}} \left[ - 2 z - \frac {2 ^ {2} z ^ {2}}{2 !} - \frac {2 ^ {3} z ^ {3}}{3 !} - \frac {2 ^ {4} z ^ {4}}{4 !} \dots \right] \\ & = - \frac {2}{z ^ {3}} - \frac {2}{z ^ {2}} - \frac {4}{3} \frac {1}{z} - \frac {2}{3} \dots \end{array}
$$

$\therefore z = 0$ 是 $f(z)$ 的三级极点

$$
\therefore \operatorname{Res} [ \frac {1 - e ^ {2 z}}{z ^ {4}}, 0 ] = - \frac {4}{3}
$$

方法二

$$
\frac {1 - \mathrm{e} ^ {2 x}}{z ^ {4}}
$$

$z^4 = 0$ $\therefore z = 0$ 是 $z^4$ 的4级零点

又 $(1 - \mathrm{e}^{2z})|_{z = 0} = 0$ 而 $(1 - \mathrm{e}^{2z})'|_{z = 0} = -2\mathrm{e}^{2z}|_{z = 0}\neq 0$ 

故 $z = 0$ 是 $1 - \mathrm{e}^{2z}$ 的1级零点，从而 $z = 0$ 是 $f(z)$ 的三级极点。

$$
\begin{array}{r l}\therefore \operatorname{Res} [ f (z), 0 ]&= \lim _ {z \rightarrow 0} \frac {\mathrm{d} ^ {3}}{\mathrm{d} z ^ {3}} \left[ z ^ {4} \frac {1 - \mathrm{e} ^ {2 z}}{z ^ {4}} \right] \frac {1}{3 !}\\&= \frac {1}{3 !} \lim _ {z \rightarrow 0} (- 8 \mathrm{e} ^ {2 z}) = - \frac {4}{3}\end{array}
$$

(3) $\frac{1 + z^4}{(z^2 + 1)^3}$ 

解

$z = \pm i$ 是 $f(z)$ 的三级极点

$$
\begin{array}{r l}\therefore \operatorname{Res} [ f (z), i ]&= \frac {1}{2 !} \lim _ {z \rightarrow i} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left[ (z - i) ^ {3} \frac {1 + z ^ {4}}{(z - i) ^ {3} (z + i) ^ {3}} \right]\\&= \frac {1}{2 !} \lim _ {z \rightarrow i} \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {z ^ {4} + 4 z ^ {3} i - 3}{(z + i) ^ {4}} \right]\\&= \frac {1}{2 !} \lim _ {z \rightarrow i} \frac {- 1 2 z ^ {2} + 1 2}{(z + i) ^ {5}}\\&= - \frac {3}{8} i\end{array}
$$

同理可得: $\mathrm{Res}[f(8), -i]=\frac{3}{8}i$ 

(4) $\frac{z}{\cos z}$ 

解 $\cos z=0\Rightarrow z=k\pi+\frac{\pi}{2}\quad(k=0,\pm1,\pm2,\cdots)$ 

令 $P(z) = z, Q(z) = \cos z$ 

$P(z), Q(z)$ 在 $z = k\pi + \frac{\pi}{2}$ 均解析

$$
P (z) \mid_ {z = k \pi + \frac {\pi}{2}} \neq 0 \quad Q (z) \mid_ {z = k \pi + \frac {\pi}{2}} = 0
$$

$Q'(z)\big|_{z=k\pi+\frac{\pi}{2}}=-\sin z\big|_{z=k\pi+\frac{\pi}{2}}=-(-1)^{k}=(-1)^{k+1}\neq0$ 

$\therefore z_{k} = k\pi + \frac{\pi}{2}$ 是 $f(z)$ 的一级极点。

$$
\therefore \operatorname{Res} [ f (z), z _ {k} ] = \frac {P (z)}{Q ^ {\prime} (z)} \mid_ {z = k \pi + \frac {\pi}{2}} = (- 1) ^ {k + 1} (k \pi + \frac {\pi}{2}), (k = 0, \pm 1, \pm 2, \dots)
$$

(5) $\cos \frac{1}{1 - z}$ 

解 $\cos\frac{1}{1-z}=1-\frac{1}{2!}\frac{1}{(1-z)^{2}}+\frac{1}{4!}\frac{1}{(1-z)^{4}}\cdots$ 

∵不含正幂项,含无穷多负幂项

$\therefore z = 1$ 是本性奇点

且 $\operatorname{Res}[f(z), 1] = C_{-1} = 0$ 

$$
(6) z ^ {2} \sin \frac {1}{z}
$$

$$
\begin{array}{r l} z ^ {2} \sin \frac {1}{z} & = z ^ {2} (\frac {1}{z} - \frac {1}{3 !} \frac {1}{z ^ {3}} + \frac {1}{5 !} \frac {1}{z ^ {5}} - \dots) \\ & = z - \frac {1}{3 !} \frac {1}{z} + \frac {1}{5 !} \frac {1}{z ^ {3}} - \dots \end{array}
$$

含无穷多负幂项

$\therefore z = 0$ 是本性奇点

$$
\operatorname{Res} [ f (z), 0 ] = - \frac {1}{3 !} = C _ {- 1} = - \frac {1}{6}
$$

$$
(7) \frac {1}{z \sin z}
$$

解

$$
\begin{array}{r l} z \sin z & = z (z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} \dots) \\ & = z ^ {2} (1 - \frac {z ^ {2}}{3 !} + \frac {z ^ {4}}{5 !} \dots) \end{array}
$$

$\therefore z = 0$ 是 $f(z)$ 的二级极点

$$
\sin z = 0 \Rightarrow z = k \pi \quad k = \pm 1, \pm 2, \dots
$$

$$
\because (z \sin z) | _ {z = k} = 0
$$

$$
\begin{array}{r l} (z \sin z) ^ {\prime} | _ {z = k \pi} & = (\sin z + z \cos z) | _ {z = k \pi} \\ & = \sin k \pi + k \pi \cos k \pi = k \pi (- 1) ^ {k} \neq 0 \end{array}
$$

$\therefore z=k\pi,k=\pm1,\cdots$ 是 $f(z)$ 的一级极点

$$
\begin{array}{r l}\operatorname{Res} [ f (z), k \pi ]&= \lim _ {z \rightarrow k \pi} (z - k \pi) \frac {1}{z \sin z}\\&= \lim _ {z \rightarrow k \pi} \frac {z - k \pi}{z \sin z}\\&= \lim _ {z \rightarrow k \pi} \frac {1}{\sin z + z \cos z} = \frac {1}{\sin k \pi + k \pi \cos k \pi}\\&= \frac {1}{k \pi (- 1) ^ {k}} = \frac {(- 1) ^ {k}}{k \pi}\end{array}
$$

$$
(z \sin z) | _ {z = 0} = 0
$$

$$
(z \sin z) ^ {\prime} \mid_ {z = 0} = (\sin z + z \cos z) \mid_ {z = 0} = 0
$$

$$
(z \sin z) ^ {n} | _ {z = 0} = (\cos z + z \sin z - z ^ {2} \sin z) | _ {z = 0} = 2 \neq 0
$$

$\therefore z = 0$ 是 $z \sin z$ 的二级零点

$z = 0$ 是 $f(z)$ 的二级极点

$$
\begin{array}{r l} \mathrm{Res} [ f (z), 0 ] & = \frac {1}{(2 - 1) !} \lim _ {z \to 0} \frac {\mathrm{d}}{\mathrm{d} z} [ z ^ {2} \frac {1}{z \sin z} ] \\ & = \lim _ {z \to 0} \frac {\mathrm{d}}{\mathrm{d} z} [ \frac {z}{\sin z} ] \\ & = \lim _ {z \to 0} \frac {\sin z - z \cos z}{\sin^ {2} z} \\ & = \lim _ {z \to 0} \frac {\sin z - z \cos z}{z ^ {2}} \\ & = \lim _ {z \to 0} \frac {\cos z - \cos z + z \sin z}{2 z} = \lim _ {z \to 0} \frac {\sin z}{2} = 0 \end{array}
$$

$$
\therefore \operatorname{Res} [ f (z), 0 ] = 0
$$

(8) $\frac{\mathrm{sh}z}{\mathrm{ch}z}$ 

解 令 $P(z) = \mathrm{sh}z$ $Q(z) = \mathrm{ch}z$ ，取 $z_{k} = (k + \frac{1}{2})\pi \mathrm{i}$ $P(z), Q(z)$ 在 $z_{k}$ 解析

$$
P (z _ {k}) = \mathrm{sh} z _ {k} = \mathrm{sh} \left[ (k + \frac {1}{2}) \pi \mathrm{i} \right]
$$

$$
Q (z _ {k}) = 0
$$

$$
Q ^ {\prime} (z) \mid_ {i = z _ {k}} = \mathrm{sh} z \mid_ {z = z _ {k}} = \mathrm{sh} [ (k + \frac {1}{2}) \pi \mathrm{i} ] \neq 0
$$

$\therefore z_{k} = (k + \frac{1}{2})\pi i$ 是 $f(z)$ 的一级极点

$$
\therefore \operatorname{Res} [ f (z), (k + \frac {1}{2}) \pi \mathrm{i} ] = \frac {P (z)}{Q ^ {\prime} (z)} | _ {z = z _ {k}}
$$

$$
\stackrel {\cdot} {=} \frac {\operatorname{sh} \left[ (k + \frac {1}{2}) \pi \mathrm{i} \right]}{\operatorname{sh} \left[ (k + \frac {1}{2}) \pi \mathrm{i} \right]} = 1
$$

9. 计算下列各积分(利用留数;圆周均取正向):

(1) $\oint_{|\varepsilon| = \frac{3}{2}}\frac{\sin z}{z}\mathrm{d}z$ 

解

$$
\because \lim _ {z \rightarrow 0} \frac {\sin z}{z} = 1
$$

$\therefore z = 0$ 是 $f(z)$ 的可去奇点

$$
\therefore \operatorname{Res} [ f (z), 0 ] = 0
$$

∴由留数定理得

$$
\begin{array}{r l} \text {原式} & = 2 \pi \mathrm{i} \{\operatorname{Res} [ f (z), 0 ] \} \\ & = 2 \pi \mathrm{i} 0 \\ & = 0 \\ (2) & \oint_ {| z | = 2} \frac {\mathrm{e} ^ {2 z}}{(z - 1) ^ {2}} \mathrm{d} z \end{array}
$$

解

$\because z = 1$ 是 $f(z)$ 的二级极点

$$
\begin{array}{r l}\therefore \operatorname{Res} [ \frac {\mathrm{e} ^ {2 x}}{(z - 1) ^ {2}}, 1 ]&= \frac {1}{(2 - 1) !} \lim _ {x \rightarrow 1} \frac {\mathrm{d} ^ {2 - 1}}{\mathrm{d} z ^ {2 - 1}} [ (z - 1) ^ {2} \frac {\mathrm{e} ^ {2 x}}{(z - 1) ^ {2}} ]\\&= \lim _ {x \rightarrow 1} 2 \mathrm{e} ^ {2 x} = 2 \mathrm{e} ^ {2}\end{array}
$$

$$
\begin{array}{r l} \therefore \text {   原式   } & = 2 \pi \mathrm{i} \{\operatorname{Res} [ f (z), 1 ] \} \\ & = 2 \pi \mathrm{i} 2 \mathrm{e} ^ {2} \\ & = 4 \mathrm{e} ^ {2} \pi \mathrm{i} \end{array}
$$

(3) $\oint_{|z| = \frac{3}{2}}\frac{1 - \cos z}{z^m}\mathrm{d}z$ (其中 $m$ 为整数）

解

$$
\begin{array}{l} \therefore \cos z = 1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} - \dots + (- 1) ^ {n} \frac {z ^ {2 n}}{(2 n) !} + \dots \\ \therefore 1 - \cos z = \frac {z ^ {2}}{2 !} - \frac {z ^ {4}}{4 !} + \dots + (- 1) ^ {n - 1} \frac {z ^ {2 n}}{(2 n) !} + \dots \\ \frac {1 - \cos z}{z ^ {m}} = \frac {1}{2 !} z ^ {2 - m} - \frac {1}{. 4 !} z ^ {4 - m} + \dots + (- 1) ^ {n - 1} \frac {z ^ {2 n - m}}{(2 n) !} + \dots \end{array}
$$

①当 $m=3,5,7,\cdots$ 时， $C_{-1}$ 分别为上式中第一项系数，第二项系数，第三项

系数…，此时，设 $m = 2k + 1$ ，则 $k = 1,2,3,\dots$ 

$$
C _ {- 1} = (- 1) ^ {\frac {m - 3}{2}} \frac {1}{(m - 1) !}
$$

原式 $= 2\pi \mathrm{i}C_{-1} = (-1)^{\frac{m - 3}{2}}\frac{2\pi\mathrm{i}}{(m - 1)!}$ 

② 当 $m$ 为偶数或小于3的奇数时， $\frac{1 - \cos z}{z^m}$ 的展开式中，不含 $\frac{1}{z}$ 项，即 $C_{-1} = 0$ 

∴此时,原式=0

$$
(4) \oint_ {| z - 2 | = 1} \mathrm{th} z \mathrm{d} z;
$$

解

$\mathrm{th}z = \frac{\mathrm{sh}z}{\mathrm{ch}z}$ 由 $\mathrm{ch}z = 0$ 即 $\frac{\mathrm{e}^{-z} + \mathrm{e}^z}{2} = 0$ 

$$
\Rightarrow z _ {k} = (k + \frac {1}{2}) \pi \mathrm{i} \quad k \in N
$$

令 $P(z) = \mathrm{sh}z$ $Q(z) = \mathrm{ch}z$ 

$$
\therefore P (z _ {k}) = \mathrm{sh} z _ {k} \neq 0 \quad Q (z _ {k}) = \mathrm{ch} z _ {k} = 0
$$

$$
Q ^ {\prime} (z _ {k}) = \mathrm{sh} z _ {k} \neq 0.
$$

∴ 可知 $z_{k}=(k+\frac{1}{2})\pi i$ 是它的一级极点

$$
C: | z - 2 \mathrm{i} | = \mathrm{i}
$$

只有取 $k = 0$ ，即 $z = \frac{\pi\mathrm{i}}{2}$ 在 $c:|z - 2\mathrm{i}| < 1$ 内

$$
\therefore \operatorname{Res} [ f (z), \frac {\pi}{2} \mathrm{i} ] = \frac {P (z)}{Q ^ {\prime} (z)} | _ {z = \frac {\pi}{2} \mathrm{i}} = \frac {\operatorname{sh} z}{\operatorname{sh} z} | _ {z = \frac {\pi}{2}} = 1
$$

$$
\therefore \oint_ {| z - 2 i | = 1} \operatorname{th} z \mathrm{d} z = 2 \pi \mathrm{iRes} [ f (z), - \frac {\pi}{2} \mathrm{i} ] = 2 \pi \mathrm{i} 1 = 2 \pi \mathrm{i}
$$

(5) $\oint_{|x| = 3} \mathrm{tg}\pi z\mathrm{d}z;$ 

解 $\operatorname{tg}\pi z = \frac{\sin\pi z}{\cos\pi z}$ 

$$
\cos \pi z = 0 \Rightarrow \pi z = k \pi + \frac {\pi}{2}
$$

$$
z _ {k} = k + \frac {1}{2} \quad k = 0, \pm 1 \dots
$$

令 $P(z) = \sin \pi z$ $Q(z) = \cos \pi z$ 

$$
Q ^ {\prime} (z _ {k}) = - \pi \sin (z _ {k}) \neq 0
$$

$\therefore z_{k} = k + \frac{1}{2}$ 是 $f(z)$ 的一级极点

$$
\begin{array}{r l} \therefore \operatorname{Res} [ f (z), z _ {k} ] & = \frac {P (z)}{Q ^ {\prime} (z)} | _ {z = z _ {k}} \\ & = \frac {\sin \pi z}{- \pi \sin \pi z} | _ {z = z _ {k}} = - \frac {1}{\pi} \end{array}
$$

$$
\because | z | = 3
$$

$\therefore z_{k} = k + \frac{1}{2}, k = 0, \pm 1, \pm 2, -3,$ 在 $|z| = 3$ 内，

即 $z = \pm \frac{1}{2}, z = \pm \frac{3}{2}, z = \pm \frac{5}{2}$ 

$$
\therefore \oint_ {| z | = 3} \mathrm{tg} \pi z \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k} 6 \mathrm{Res} [ f (z), z _ {k} ] = 2 \pi \mathrm{i} 6 (- \frac {1}{\pi}) = - 1 2 \mathrm{i}
$$

(6) $\oint_{|z|=1} \frac{1}{(z-a)^n (z-b)^n} dz; (n$ 为正整数，且 $|a| \neq 1, |b| \neq 1, |a| < |b|)$ 

[提示 试就 $|a|, |b|$ 与1的大小关系分别进行讨论]

解

$$
f (z) = \frac {1}{(z - a) ^ {n} (z - b) ^ {n}}
$$

$\therefore z = a, b$ 均为 $f(z)$ 的 $n$ 级极点

①当 $1 < |a| < |b|$ 时

则 $f(z)$ 在 $|z| = 1$ 内无奇点

即 $f(z)$ 在 $|z| = 1$ 内处处解析

∴由柯西一古萨定理 $\oint_{|z|=1}f(z)\mathrm{d}z=0$ 

②当 $|a|<|b|<1$ 

则 $f(z)$ 在 $|z| = 1$ 内有两个 $\pmb{n}$ 级极点 $z = a, z = b$ 

$$
\begin{array}{r l}&{\therefore \oint_ {| z | = 1} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \{\operatorname{Res} [ f (z), a ] + \operatorname{Res} [ f (z), b ] \}}\\&{\operatorname{Res} [ f (z), a ] = \frac {1}{(n - 1) !} \lim _ {z \rightarrow a} \frac {\mathrm{d} ^ {n - 1}}{\mathrm{d} z ^ {n - 1}} \left[ \frac {1}{(z - a) ^ {n}} \frac {1}{(z - b) ^ {n}} (z - a) ^ {n} \right]}\\&{\qquad = \frac {1}{(n - 1) !} \lim _ {z \rightarrow a} \frac {\mathrm{d} ^ {n - 1}}{\mathrm{d} z ^ {n - 1}} \left[ \frac {1}{(z - b) ^ {n}} \right]}\\&{\qquad = \frac {1}{(n - 1) !} \lim _ {z \rightarrow a} [ (z - b) ^ {- n} ] ^ {(n - 1)}}\\&{\qquad = \frac {1}{(n - 1) !} (- n) (- n - 1) (- n - 2) \dots [ - n - (n - 2) ] \cdot}\end{array}
$$

