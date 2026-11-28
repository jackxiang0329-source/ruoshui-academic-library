# 0502572

# 第一章 复数及平面点集

1. 计算：

(1) $(1 + i)$ (1-2i) (并作图, $j^{\prime}$ )

(2) $\overline{(i-1)(i-2)(i-3)}$ : 

(3) $\sqrt{2} (\cos \alpha + i\sin \alpha)(\cos \beta + i\sin \beta)$ 

其中： $0 < \alpha, \beta < \frac{\pi}{2}, \alpha = \operatorname{arctg} 2, \beta = \operatorname{arctg} 3$ 。

解：（1） $(1 + i) + (1 - 2i) = 2 - i;$ 

$$
(1 + i) - (1 - 2 i) = 3 i \text {(图} 1. 1).
$$

(2) $\ddot{(i-1)(i-2)(i-3)} = \frac{\cdots i}{(1-i)(2-i)(3-i)}$ . 

$$
\begin{array}{r l} & = \frac {- i (1 + i) (2 + i) (3 + i)}{(1 + 1) (2 ^ {2} + 1) (3 ^ {2} + 1)} \\ & = \frac {- 1 0 i ^ {2}}{1 0 0} = \frac {1}{1 0}. \end{array}
$$

$$
\text { (3) } \quad \because \quad \operatorname{tg} \alpha = 2, \quad \operatorname{tg} \beta = 3;
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/7121752ffa66ae32d55434142efcb0fdd5971f5a0596a8bee793ced74cb54c67.jpg)


$$
\therefore \operatorname{tg} (\alpha + \beta) = \frac {2 + 3}{1 - 2 \cdot 3} = - 1.
$$

(图1.1)

又 $0 < \alpha, \beta < \frac{\pi}{2} \quad \therefore \quad \alpha + \beta = \frac{3}{4}\pi.$ 从而

$$
\cos (\alpha + \beta) = - \frac {\sqrt {2}}{2}, \sin (\alpha + \beta) = \frac {\sqrt {2}}{2}.
$$

故 原式 $= \sqrt{2} [\cos (\alpha +\beta) + i\sin (\alpha +\beta)] = -1 + i.$ 

2、证明：
(1) $z_{1}+(z_{2}+z_{3})$ = $(z_{1}+z_{2})+z_{3}$ （并作图）；
(2) $z_{1}(z_{2}+z_{3})$ = $z_{1}z_{2}+z_{1}z_{3}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/6478e212-f2ae-41e7-95ed-d155528d0032/dfc7c7b3f17d7bc10bab69ba0d2108c28f8220ddc247c7ced269ccee82205782.jpg)


$$
z _ {h} = x _ {h} + i y _ {h} (k = 1, 2, 3).
$$


(图1.2)


左端 $= (x_{1} + iy_{1}) + [(x_{2} + iy_{2}) + (x_{3} + iy_{3})]$ $= (x_{1} + iy_{1}) + [(x_{2} + x_{3}) + i(y_{2} + y_{3})]$ $= [x_{1} + (x_{2} + x_{3})] + i[y_{1} + (y_{2} + y_{3})]$ $= [(x_{1} + x_{2}) + x_{3}] + i[(y_{1} + y_{2}) + y_{3}]$ $= [(x_{1} + x_{2}) + i(y_{1} + y_{2})] + (x_{3} + iy_{3})$ $= (z_{1} + z_{2}) + z_{3}$ .

（2）假设同（1）。
左端 $= (x_{1} + iy_{1})[(x_{2} + iy_{2}) + (x_{3} + iy_{3})]$ $= (x_{1} + iy_{1})[(x_{2} + x_{3}) + i(y_{2} + y_{3})]$ $= [x_{1}(x_{2}, x_{3}) - y_{1}(y_{2}, y_{3})] + i[x_{1}(y_{2} + y_{3}) + y_{1}(x_{2} + x_{3})]$ $= [(x_{1}x_{2} - y_{1}y_{2}) + (x_{1}x_{3} - y_{1}y_{3})] +$ $+i[(x_1y_2 + y_1x_2) + (x_1y_3 + y_1x_3)]$ $= [(x_1x_2 - y_1y_2) + i(x_1y_2 + y_1x_2)] +$ $+[(x_1x_3 - y_1y_3) + i(x_1y_3 + y_1x_3)]$ $= z_1z_2 + z_1z_3$ 所以原等式成立。

证明：（i）当且仅当 $z = \tilde{z}$ 时，复数 $\pmb{z}$ 为实数。

) 设 $z_{1}$ 及 $z_{2}$ 是两复数，如果 $z_{1} + z_{2}$ 和 $z_{1}z_{2}$ 都是实 $z_{1}$ 和 $z_{2}$ 或者都是实数，或者是一对共轭复数。

(1) 设 $z = x + iy$ 则 $\overline{z} = x - iy$ 

若 $z = z$ 则 $x + iy = x - iy$ 故有 $y = -y$ 即 $y = 0, \therefore z$ 为实数。反之，若 $z$ 为实数，则 $y = 0$ ，故有 $z = \overline{z}$ 

2）设 $z_{1} = x_{1} + iy_{1}, z_{2} = x_{2} + iy_{2}$ 

若 $z_{1}z_{2}$ 相 $z_{1} + z_{2}$ 都是实数，则有

$x_{1}y_{2} + x_{2}y_{1} = 0$ 及 $y_{1} + y_{2} = 0$ (1)

当 $y_{1} = 0$ 时，那么 $y_{2} = 0$ ，故 $z_{1}, z_{2}$ 都是实数；

当 $y_{1} \neq 0$ 时，则由（1）可得 $x_{1} = x_{2}, -y_{1} = y_{2}, z_{1} = x_{1} + iy_{1}, z_{2} = x_{1} - iy_{1}$ 。

故 $z_{1}, z_{2}$ 为一对共轭复数。

求复数 $\frac{z-1}{z+1}$ 的实部及虚部。

解：设 $z = x + iy,$ 

则 $\frac{z-1}{z+1}=\frac{(x-1)+iy}{(x+1)+iy}=\frac{x^{2}+y^{2}-1+2iy}{(x+1)^{2}+y^{2}}$ 

$\operatorname{Re}\frac{z-1}{z+1} = \frac{x^2 + y^2 - 1}{(x+1)^2 + y^2}, \operatorname{Im}\frac{z-1}{z+1} = \frac{2y}{(x+1)^2 + y^2}$ 

5. 设 $z_{1}$ 及 $z_{2}$ 是两复数，求证：

(1) $|z_1 - z_2|^2 = |z_1|^2 + |z_2|^2 - 2 \operatorname{Re}(z_1\bar z_2)$ ; 

(2) $|z_1 - z_2| \geqslant |z_1| - |z_2|$ ; 

(3) $|z_1 + z_2|^2 + |z_1 - z_2|^2 = 2(|z_1|^2 + |z_2|^2)$ ，并其几何意义。
证：（1）$|z_1-z_2|^2=(z_1-z_2)(\bar z_1-\bar z_2)=|z_1|^2+|z_2|^2-2\operatorname{Re}(z_1\bar z_2)$。

(2) 由(1)题知:

$$
\left| z _ {1} - z _ {2} \right| ^ {2} = \left| z _ {1} \right| ^ {2} + \left| z _ {2} \right| ^ {2} - 2 \operatorname{Re} (z _ {1} \bar {z _ {2}}),
$$

$$
\begin{array}{r l} & {\text {又} \mid | z _ {1} | - | z _ {2} | \mid^ {2} = | z _ {1} | ^ {2} - 2 | z _ {1} | | z _ {2} | + | z _ {2} | ^ {2}} \\ & {\qquad = | z _ {1} | ^ {2} + | z _ {2} | ^ {2} - 2 | z _ {1} | | z _ {2} |} \\ & {\qquad = | z _ {1} | ^ {2} + | z _ {2} | ^ {2} - 2 | z _ {1} z _ {2} |.} \end{array}
$$

即 $|z_1-z_2|^2\ge (|z_1|-|z_2|)^2$。

两边开平方得 $|z_1-z_2|\ge\big||z_1|-|z_2|\big|$。

$$
\begin{array}{r l} (3) \because & | z _ {1} + z _ {2} | ^ {2} = | z _ {1} | ^ {2} + | z _ {2} | ^ {2} + 2 \mathrm{Re} (z _ {1} \overline {{z _ {2}}}) \\ & | z _ {1} - z _ {2} | ^ {2} = | z _ {1} | ^ {2} + | z _ {2} | ^ {2} - 2 \mathrm{Re} (z _ {1} \overline {{z _ {2}}}) \end{array}
$$

两式相加得： $|z_1 + z_2|^2 + |z_1 - z_2|^2 = 2(|z_1|^2 + |z_2|^2)$ 。

其几何意义是：平行四边形两对角线长的平方和等于邻边平方和的两倍。

6. 设 $z = x + iy$ ，证明： $\frac{|x| + |y|}{\sqrt{2}} \leqslant |z| \leqslant |x| + |y|$ 。

$$
\begin{array}{r l} & {\because \quad | z | = \sqrt {| x | ^ {2} + | y | ^ {2}} \leqslant \sqrt {(| x | + | y |) ^ {2}}} \\ & {\qquad = | x | + | y |,} \\ & {2 | x y | \leqslant | x | ^ {2} + | y | ^ {2}.} \\ & {\therefore 2 | z | ^ {2} = 2 (\sqrt {| x | ^ {2} + | y | ^ {2}}) ^ {2} = 2 (| x | ^ {2} + | y | ^ {2})} \\ & {\qquad \geqslant | x | ^ {2} + 2 | x | | y | + | y | ^ {2} = (| x | + | y |) ^ {2},} \end{array}
$$

两边开平方并除以 $\sqrt{2}$ 得： $|z|\geqslant \frac{1}{\sqrt{2}} (|x| + |y|),$ 

$$
\therefore \quad \frac {| x | + | y |}{\sqrt {2}} \leqslant | z | \leqslant | x | + | y |.
$$

7. 试证：分别以 $z_{1}, z_{2}, z_{3}$ ，及 $w_{1}, w_{2}, w_{3}$ 为顶点的两个三角形同向相似的必要与充分条件是：

$$
\left| \begin{array}{c c c} 1 & 1 & 1 \\ z _ {1} & z _ {2} & z _ {3} \\ w _ {1} & w _ {2} & w _ {3} \end{array} \right| = 0
$$

证：由复数的几何意义及平面几何学中关于相似三角形的判定定理和性质定理，可知这两个三角形同向相似的必要与充分条件是：

$$
\begin{array}{r l} & \frac {\left| z _ {3} - z _ {1} \right|}{\left| z _ {2} - z _ {1} \right|} = \frac {\left| w _ {3} - w _ {1} \right|}{\left| w _ {2} - w _ {1} \right|} \\ & \mathrm{arg} (z _ {3} - z _ {1}) - \mathrm{arg} (z _ {2} - z _ {1}) \\ & = \mathrm{arg} (w _ {3} - w _ {1}) - \mathrm{arg} (w _ {2} - w _ {1}) \end{array}
$$

也就是： $\frac{z_3 - z_1}{z_2 - z_1} = \frac{w_3 - w_1}{w_2 - w_1}$ 

又由

$$
\left| \begin{array}{c c c} 1 & 1 & 1 \\ z _ {1} & z _ {2} & z _ {3} \\ w _ {1} & w _ {2} & w _ {3} \end{array} \right| = \left| \begin{array}{c c c} 1 & 0 & 0 \\ z _ {1} & z _ {2} - z _ {1} & z _ {3} - z _ {1} \\ w _ {1} & w _ {2} - w _ {1} & w _ {3} - w _ {1} \end{array} \right| =
$$

$$
= \left(z _ {2} - z _ {1}\right) \left(w _ {3} - w _ {1}\right) - \left(z _ {3} - z _ {1}\right) \left(w _ {2} - w _ {1}\right).
$$

及 $(\ast)$ 式与 $(z_{2} - z_{1})(w_{3} - w_{1}) - (z_{3} - z_{1})(w_{2} - w_{1}) = 0$ 等价，知 $(\ast)$ 式与

$$
\left| \begin{array}{c c c} 1 & 1 & 1 \\ z _ {1} & z _ {2} & z _ {3} \\ w _ {1} & w _ {2} & w _ {3} \end{array} \right| = 0
$$

等价。故得题中的结论。

8. 如果 $|z_1| = |z_2| = |z_3| = 1$ ，且 $z_1 + z_2 + z_3 = 0$ ，证明 $z_1, z_2, z_3$ 是内接于单位圆的一个正三角形的顶点。

证法一：设 $z_{k} = x_{k} + iy_{k}(k = 1,2,3)$ ，由已知条件可知：

$$
\left\{ \begin{array}{l} x _ {1} + x _ {2} + x _ {3} = 0 \\ y _ {1} + y _ {2} + y _ {3} = 0 \end{array} \right.
$$

(1) 

$$
\left\{ \begin{array}{l} x _ {1} ^ {2} + y _ {1} ^ {2} = 1 (2) \\ x _ {2} ^ {2} + y _ {2} ^ {2} = 1 (3) \\ x _ {3} ^ {2} + y _ {3} ^ {2} = 1 (4) \end{array} \right.
$$

由(1)解出 $x_{1},y_{1}$ 代入(2)得： $2x_{2}x_{3}+2y_{2}y_{3}=-1,(5)-1\times(5)+(3)+(4)$ 得： $(x_{2}-x_{3})^{2}+(y_{2}-y_{3})^{2}=3;$ 即： $|z_{2}-z_{3}|=\sqrt{3}$ 

同理可得： $|z_{1} - z_{3}| = |z_{1} - z_{2}| = \sqrt{3}$ ，故 $z_{1}, z_{2}, z_{3}$ 正三角形的顶点。

又由已知条件知： $z_{1}, z_{2}, z_{3}$ 都是单位圆上的点，故 $z_{1}, z_{2}$ 和 $z_{3}$ 是内接于单位圆的正三角形的顶点。

证法二：

由 $z_{1} + z_{2} + z_{3} = 0$ ，得 $z_{3} = -(z_{1} + z_{2})$ 

取共轭复数 $\bar{z}_{3} = -(\bar{z}_{1} + \bar{z}_{2})$ 

$$
\therefore z _ {3} \overline {{z}} _ {3} = z _ {1} \overline {{z}} _ {1} + z _ {2} \overline {{z}} _ {2} + z _ {1} \overline {{z}} _ {2} + \overline{z_1}z_2
$$

又 $|z_1|^2 = |z_2|^2 = |z_3|^2 = 1,$ 

$$
\begin{array}{r l} & \therefore z _ {1} \overline {{z _ {2}}} + \overline {{z _ {1}}} z _ {2} = - 1, \\ & \therefore \left| z _ {1} - z _ {2} \right| ^ {2} = (z _ {1} - z _ {2}) (\overline {{z _ {1}}} - \overline {{z _ {2}}}) \\ & = \left| z _ {1} \right| ^ {2} + \left| z _ {2} \right| ^ {2} - (\overline {{z _ {1}}} z _ {2} + z _ {1} \overline {{z _ {2}}}) = 1 + 1 - (- 1) = 3, \end{array}
$$

故 $|z_1 - z_2| = \sqrt{3}$ .

同理可证： $|z_{1} - z_{3}| = |z_{2} - z_{3}| = \sqrt{3}$ 

∴ $z_{1}$ ， $z_{2}$ 和 $z_{3}$ 是内接于单位圆的正三角形的顶点。

证法三：

考虑方程 $(z - z_{1})(z - z_{2})(z - z_{3}) = 0$ ，显然它的三个根就是 $z_{1}, z_{2}, z_{3}$ 

设多项式

$$
(z - z _ {1}) (z - z _ {2}) (z - z _ {3}) \equiv z ^ {3} + a _ {1} z ^ {2} + a _ {2} z + a _ {3},
$$

比较系数得： $a_1 = -(z_1 + z_2 + z_3) = 0,$ 

$$
\begin{array}{r l} \because & | z _ {k} | = 1, \therefore z _ {k} ^ {- 1} = \overline {{z}} _ {k} (k = 1, 2, 3), \\ \therefore & a _ {2} = z _ {1} z _ {2} + z _ {2} z _ {3} + z _ {3} z _ {1} = z _ {1} z _ {2} z _ {3} (\overline {{z}} _ {1} + \overline {{z}} _ {2} + \overline {{z}} _ {3}) \\ & = 0. \end{array}
$$

因此所考虑的方程变为： $z^{3} + a_{3} = 0$ (1)

由于 $z_{1}^{3} + a_{3} = 0$ 知 $\left|\alpha_{3}\right| = \left[-z_{1}^{3}\right] = 1,$ 

因此（1）的三个根 $z_{1}, z_{2}, z_{3}$ 满足关系式：

$$
c z _ {1} = z _ {2}, c ^ {2} z _ {1} = z _ {3}.
$$

其中 $c = \cos 120^{\circ} + i\sin 120^{\circ}$ 

从而 $z_{1}, z_{2}$ 和 $z_{3}$ 是内接于单位圆的正三角形的顶点。

9. 求证： $(1 + \cos \theta + i\sin \theta)^n$ 

$$
= 2 ^ {n} \cos^ {n} \frac {\theta}{2} \cdot (\cos \frac {n \theta}{2} + i \sin \frac {n \theta}{2})
$$

证：左端 $= (2\cos^2\frac{\theta}{2} + i2\sin \frac{\theta}{2}\cos \frac{\theta}{2})^n$ $= \left(2\cos \frac{\theta}{2}\left(\cos \frac{\theta}{2} + i\sin \frac{\theta}{2}\right)\right)^n$ $= 2^{n}\cos^{n}\frac{\theta}{2} (\cos \frac{n\theta}{2} + i\sin \frac{n\theta}{2}) =$ 右端。

10. 解方程： $z^{2}-3iz-(3-i)=0$ 

解法一：由求根公式 $z=(3i\pm\sqrt{3-4i})/2$。令 $a+bi$ 为 $3-4i$ 的一个平方根，则 $a^2-b^2=3,\,2ab=-4$。

比较系数得： $\left\{ \begin{array}{l}a^2 -b^2 = 3\\ 2ab = -4. \end{array} \right.$ 

解得 $(a,b)=(2,-1)$ 或 $(-2,1)$。

因此 $3-4i$ 的两个平方根为 $\pm(2-i)$，代入求根公式得：

$$
z _ {1} = \frac {3 i + (- 2 + i)}{2} = - 1 + 2 i,
$$

$$
z _ {2} = \frac {3 i - (- 2 + i)}{2} = 1 + i.
$$

解法二：$z=(3i\pm\sqrt{3-4i})/2$。

设 $3-4i=5(\cos\theta+i\sin\theta)$，取 $-\pi/2<\theta<0$。

$r=5,\ \tan\theta=-4/3,\ \cos\theta=3/5$。

两个平方根为 $\sqrt5[\cos((\theta+2k\pi)/2)+i\sin((\theta+2k\pi)/2)]$，$k=0,1$。

当 $k = 0$ 时

$$
\sqrt5(\cos(\theta/2)+i\sin(\theta/2))=\sqrt5\left(\sqrt{\frac{1+\cos\theta}{2}}-i\sqrt{\frac{1-\cos\theta}{2}}\right)=2-i.
$$

当 $k = 1$ 时，

$$
\sqrt5[\cos(\theta/2+\pi)+i\sin(\theta/2+\pi)]=-(2-i)=-2+i.
$$

故方程组的解为：

$$
z _ {1} = - 1 + 2 i, z _ {2} = 1 + i.
$$

11. 求： $\frac{1}{2}(\sqrt{2}+i\sqrt{2})$ 的三次方根。

解： $\because \frac{1}{2} (\sqrt{2} + i\sqrt{2}) = \cos \frac{\pi}{4} + i \sin \frac{\pi}{4}$ ，

$$
\therefore \sqrt [ 3 ]{\frac {1}{2} (\sqrt {2} + i \sqrt {2})} = \cos \frac {\frac {\pi}{4} + 2 k \pi}{3} + i \sin \frac {\frac {\pi}{4} + 2 k \pi}{3}
$$

$$
(k = 0, 1, 2)
$$

所求的三次方根为：

$$
w _ {1} = \cos \frac {\pi}{1 2} + i \sin \frac {\pi}{1 2};
$$

$$
\begin{array}{r l} w _ {2} & = \cos \frac {9 \pi}{1 2} + i \sin \frac {9 \pi}{1 2} = \cos \frac {3 \pi}{4} + i \sin \frac {3 \pi}{4} \\ & = - \frac {\sqrt {2}}{2} + i \frac {\sqrt {2}}{2}, \end{array}
$$

$$
w _ {3} = \cos \frac {1 7}{1 2} \pi + i \sin \frac {1 7}{1 2} \pi .
$$

12. 设 $|z_0| < 1$ ，证明：

如果 $|z|=1$，那么 $\left|\frac{z-z_0}{1-\bar z_0 z}\right|=1$；

如果 $|z|<1$，那么 $\left|\frac{z-z_0}{1-\bar z_0 z}\right|<1$。

证：若 $|z| = 1$ ，则有：

$$
|z-z_0|=|z||\bar z-\bar z_0|=|1-z\bar z_0|\quad(|z|=1).
$$

若 $|z|<1$ ，则 $|z|^2 (1 - |z_0|^2) < 1 - |z_0|^2$ .

$$
\therefore | z | ^ {2} + \left| z _ {0} \right| ^ {2} <   1 + \left| z \right| ^ {2} \left| z _ {0} \right| ^ {2},
$$

$$
\left| z - z _ {0} \right| ^ {2} = \left| z \right| ^ {2} + \left| z _ {0} \right| ^ {2} - 2 \operatorname{Re} (z \overline {{z _ {0}}})
$$

$$
<1+|z|^2|z_0|^2-2\operatorname{Re}(z\bar z_0)=|1-z\bar z_0|^2.
$$

$$
\therefore\quad\left|\frac{z-z_0}{1-z\bar z_0}\right|^2<1.
$$

由于复数模非负，两边开平方即得：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/357fb13ef016be6a9e50ba761de9924c76d3de19e9f7d9331b1bc8ea0182607f.jpg)


13. 设有限复数 $z_{1}$ 及 $z_{2}$ 在复球面上表示为 $P_{1}$ 及 $P_{2}$ 两点。求证 $P_{1}$ 及 $P_{2}$ 的距离是：

$$
\frac {2 \left| z _ {1} - z _ {2} \right|}{\sqrt {\left(1 + \left| z _ {1} \right| ^ {2}\right) \left(1 + \left| z _ {2} \right| ^ {2}\right)}}
$$

证：如(图1.3)，设复球面上的两点 $P_{1}, P_{2}$ 的坐标分别为 $(\xi_{1}, \eta_{1}, \xi_{1}), (\xi_{2}, \eta_{2}, \zeta_{2})$ ，球极为 $N(0, 0, 1)$ 。

又设复平面上与 $P_{1}P_{2}$ 对应的点分别为 $z_{1}(x_{1},y_{1},0)$ ， $z_{2}(x_{2},y_{2},0)$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/b8c41bc1c2aca4c090fd83aa44d4fd26cf93d63ee0512abce55234c38b03eb8b.jpg)



(图 1.3)


由于 $P_{1}, P_{2}$ 在球面上，

$$
\therefore \xi_ {1} ^ {2} + \eta_ {1} ^ {2} + \zeta_ {1} ^ {2} = 1, \quad \xi_ {2} ^ {2} + \eta_ {2} ^ {2} + \zeta_ {2} ^ {2} = 1.
$$

又由于 $N, P_{1}, z_{1}$ 在一条直线上

$$
\therefore \frac {\xi_ {1} - 0}{x _ {1} - 0} = \frac {\eta_ {1} - 0}{y _ {1} - 0} = \frac {\xi_ {1} - 1}{0 - 1},
$$

故 $x_{1} = \frac{\xi}{1 - \xi_{1}},\quad y_{1} = \frac{\eta_{1}}{1 - \xi_{1}}.$ 

又因 $|z_{1}|^{2} = x_{1}^{2} + y_{1}^{2} = \frac{\xi_{1}^{2} + \eta_{1}^{2}}{(1 - \xi_{1})^{2}} = \frac{1 - \xi_{1}^{2}}{(1 - \xi_{1})^{2}}$ $= \frac{1 + \xi_{1}}{1 - \xi_{1}},$ 

$$
\therefore \quad \zeta_ {1} = \frac {\left| z _ {1} \right| ^ {2} - 1}{1 + \left| z _ {1} \right| ^ {2}}.
$$

故可求得： $\xi_{1} = \frac{2x_{1}}{1 + |z_{1}|^{2}},\quad \eta_{1} = \frac{2y_{1}}{1 + |z_{1}|^{2}}.$ 

同理可求得：

$$
\xi_ {2} = \frac {2 x _ {2}}{1 + | z _ {2} | ^ {2}}, \quad \eta_ {2} = \frac {2 y _ {2}}{1 + | z _ {2} | ^ {2}},
$$

$$
\zeta_ {2} = \left| \frac {z _ {2}}{z _ {2}} \right| ^ {2} - 1 + 1.
$$

由两点间的距离公式得；

$$
\begin{array}{r l} \left| P _ {1} P _ {2} \right| & = \sqrt {\left(\xi_ {2} - \xi_ {1}\right) ^ {2} + \left(\eta_ {2} - \eta_ {1}\right) ^ {2} + \left(\zeta_ {2} - \zeta_ {1}\right) ^ {2}} \\ & = \sqrt {2 \left(- \xi_ {1} \xi_ {2} - \eta_ {1} \eta_ {2} - \zeta_ {1} \zeta_ {2}\right)} \\ & = \sqrt {\frac {4 \left[ \left| z _ {1} \right| ^ {2} + \left| z _ {2} \right| ^ {2} - 2 \operatorname{Re} (z _ {1} z _ {2}) \right]}{\left(1 + \left| z _ {1} \right| ^ {2}\right) \left(1 + \left| z _ {2} \right| ^ {2}\right)}} \\ & = \sqrt {\frac {2 ^ {2} \left| z _ {1} - z _ {2} \right| ^ {2}}{\left(1 + \left| z _ {1} \right| ^ {2}\right) \left(1 + \left| z _ {2} \right| ^ {2}\right)}} \\ & = \frac {2 \left| z _ {1} - z _ {2} \right|}{\sqrt {(1 + \left| z _ {1} \right|) ^ {2} (1 + \left| z _ {2} \right| ^ {2})}}. \end{array}
$$

14. 满足下列条件的点 $z$ 所组成的点集是什么？如果是区域，是单连通区域还是多连通区域？

(1) $\operatorname{Im} z = 3$ . 

解：满足条件的一切点 $z$ 所组成的点集是过点3i且平行于实轴的一条直线（图1.4）。它不是区域。

(2) $\operatorname{Re} z > \frac{1}{2}$ . 

解：满足条件的一切点 $z$ 所组成的点集是以直线

$\mathrm{Re}z = \frac{1}{2}$ 为左界的半平面（不包括 $\mathrm{Re}z = \frac{1}{2}$ ）它是单连

通区域(图1.5)

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/bf118690cf950c0035c2e0b912de56c86a56001aa22ff9fdf5a01d036df0972f.jpg)



(图1.4)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/63fb25d3d45c685ce3e8b8723debac432a720bdfb78b8cbb3079e9556be015a5.jpg)



(图1.5)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/e9688d0201a2889c74ff6743ba257f78db847e7e66edb6918e4e8b2502c24f7e.jpg)



(图1.6)


$$
(3) \quad | z - i | \leqslant | 2 + i |.
$$

解：上式即 $|z - i| \leqslant \sqrt{5}$ 因此满足条件的一切点 $z$ 所组成的点集是以点 $i$ 为圆心， $\sqrt{5}$ 为半径的闭圆盘（图1.6），它不是区域，而是一个闭区域。

$$
(4) \quad | z - 2 | + | z + 2 | = 5.
$$

解：根据复数差的模的几何意义和椭圆的定义，立即可知满足上式的一切点 $z$ 所组成的点集是以点 $\pm 2$ 为焦点， $\frac{5}{2}$ 为长半轴的椭圆（图1.7）。它不是区域。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/9e6727144705197d582d7451c656e03345fe0f7acdd4c008e636bf421c5687af.jpg)



(图1.7)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/df90e0f066abbe72441f1f47e7408424a8da15c3fc993db8d75eaf8a461de546.jpg)



(图1.8)


(5) $arg(z - i) = \frac{\pi}{4}$ 

解：满足上式的一切点 z 所组成的点集是以点 i 为端点，斜率为1的半射线（不包括端点 i）（图1.8）。它不是区域。

$$
(6) | z | <   1, \quad \mathrm{Re} z \leqslant \frac {1}{2}
$$

解：满足条件的一切点z所组成的点集是以原点为圆心
1 为半径的圆盘和以直线 Rez = $\frac{1}{2}$ 为右边界的区域（包于

$\mathrm{Re}z = \frac{1}{2}$ 的公共部分（图1.9）又因位于圆盘内的直线 $\mathrm{Re}z = \frac{1}{2}$ 上的点不是内点，故它不是区域。

$$
(7) 0 <   | z + 1 + i | <   2.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/e0f1974c4c41a123d1f6de55a5cbdc3ecbd6fd4e79327f77b6112faf2bec6bf5.jpg)


解：满足条件的一切点 $z$ 所组成的点集是以 $-(1 + i)$ 为圆心，2为半径去掉圆心的圆盘(图1.10)。它是多连通区域。


图 (1.9)


(8) $\left|\begin{array}{l}z+1\\z-1\end{array}\right|\leqslant2$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/6ea39aea02a08b5a6d05e75fc46221b7d585d7ff67345026acfac01553307f85.jpg)


解：上式可化为 $|z - 1| \leqslant \frac{1}{2} |z + 1|$ ，由此可得： $(x + \frac{5}{3})^2 + y^2 \geqslant (\frac{4}{3})^2$ 。


图 (1.10)


因此满足条件的一切点 $z$ 所组成的点集是以 $-\frac{5}{3}$ 为圆心， $\frac{4}{3}$ 为半径的圆盘外所有点的集合(图1.11)。它是闭区域。

$$
0 <   a r g (z - 1) <   \frac {\pi}{4},
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/be1c062e3a92d053935e40a38cebaa8ce4b638c0d3edeb114511d80c219e91f3.jpg)



图 (1,11)


解：满足条件的一切点所组成的点集是以直线 $Rez = 2$ ， $Rez = 3$ 为左、右底，以直线 $\arg (z - 1) = \frac{\pi}{4}$ 和实轴为上、下腰的一个梯形(不包括周界)(图1.12)

它是单连通区域。

区域是不集

$$
(1 0) 0 <   a r g \frac {z - i}{z + i} <   \frac {\pi}{4}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/65a22ee104be4e0137ee221f25e84d525e2dc64a0b5e38ad259883abca316fed.jpg)


解：

(图1.12)

$$
+ i \frac {- 2 x}{x ^ {2} + (y + 1) ^ {2}} \times 0 <   a r g \frac {z - i}{z + i} <   \frac {\pi}{4}
$$

$$
\therefore \quad \begin{array}{l} x ^ {2} + y ^ {2} - 1 \\ x ^ {2} + (y + 1) ^ {2} \end{array} > \begin{array}{l} - 2 x \\ x ^ {2} + (y + 1) ^ {2} \end{array} > 0,
$$

于是有

$$
\left\{ \begin{array}{l} - 2 x > 0, \\ x ^ {2} + y ^ {2} - 1 > 0, \\ - 2 x <   x ^ {2} + y ^ {2} - 1 \end{array} \right.
$$

$$
\therefore \left\{ \begin{array}{l} x <   0, \\ x ^ {2} + y ^ {2} > 1, \\ (x + 1) ^ {2} + y ^ {2} > 2. \end{array} \right.
$$

它表示在圆 $(x + 1)^2 + y^2 = (\sqrt{2})^2$ 外且属于左半平面的所有点的集合(图1.13)，它是单连通区域。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/27c35178a278e62cce648abd0472f7e530d4c2e58664c4535cf711030d3dbf83.jpg)



图 (1.13)


## 第二章 复变函数

1. 试问函数 $\frac{1}{1 + z^2}$ 在圆盘 $|z| < 1$ （称为单位圆盘）内是否连续？是否一致连续？

解： $f(z) = \frac{1}{1 + z^2}$ 在 $|z| < 1$ 内是连续的。根据教材

p.22最后三行所述性质，可得这一结论。但也可证明如下：

设 $z_0$ 是 $|z| < 1$ 内任一点，取 $\delta_0 > 0$ ，使 $z_0$ 的 $\delta_0$ 邻域

$|z-z_{0}|<\delta_{0}$ 完全包含在 $|z|<1$ 内（图2.1）

显然对该邻域内任一点 $z$ 都有：

$$
\vert z \vert <   \vert z _ {0} \vert + \delta_ {0} <   1.
$$

$$
\therefore \quad | 1 + z ^ {2} | \geqslant 1 - | z | ^ {2}
$$

$$
\geqslant 1 - | z | > 1 - (| z _ {0} | + \delta_ {0}) > 0,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/7bafeb8ee6d43003902c1b9112b87f8340c65830c5678a1bd9793f9a7ea7faf4.jpg)


$$
\therefore \quad \frac {1}{| 1 + z ^ {2} |} <   _ {1 -} \frac {1}{(| z _ {0} | + d _ {0})}.
$$

图 (2.1):

从而 $|f(z) - f(z_0)| = \frac{|z_0^2 - z^2|}{|1 + z_0^2||1 + z^2|}$ 

$$
\leqslant \frac {2 | z - z _ {0} |}{| 1 + z _ {0} ^ {2} | | 1 + z ^ {2} |} <   \frac {2 | z - z _ {0} |}{| 1 + z _ {0} ^ {2} | (1 - | z _ {\theta} | - \delta_ {0})}
$$

由此可见，若取

$$
\delta \leqslant \min \left[ \delta_ {0}, \frac {\left| 1 + z _ {0} ^ {2} \right| (1 - | z _ {0} | - \delta_ {0}) \varepsilon}{2} \right]
$$

则对预先任意给定的 $\mathfrak{e} > 0$ ，只要 $|z - z_0| < \delta$ ，就有

$$
\left| f (z) - f \in_ {0}\right) | <   \delta ,
$$

∴ $f(z)=\frac{1}{1+z^{2}}$ 在 $z=z_{0}$ 处连续。

由于 $z_0$ 的任意性可知 $f|z|$ 在 $|z| < 1$ 内连续。

但 $f(z)$ 在 $|z| < 1$ 内不一致连续。因为，若取

$z_{1} = \frac{n}{n + 1} i, \quad z_{2} = \frac{n - 1}{n} i,$ 则 $|z_{1} - z_{2}| = \frac{1}{n(n + 1)}$ 

可见只要 $\lambda$ 充分大时， $|z_1 - z_2|$ 就可以任意小。而

$$
\begin{array}{r l}&{\left| \frac {1}{1 + z _ {1}} ^ {2} - \frac {1}{1 + z _ {2}} ^ {2} \right| = \left| \frac {1}{1 - \frac {n ^ {2}}{(n + 1) ^ {2}}} - \frac {1}{1 - \frac {(n - 1) ^ {2}}{n ^ {2}}} \right|}\\&{\qquad = \left| \frac {(n + 1) ^ {2}}{2 n + 1} - \frac {n ^ {2}}{2 n - 1} \right| = \left| \frac {2 n ^ {2} - 1}{4 n ^ {2} - 1} \right|}\\&{\qquad = \frac {1 - \frac {1}{2 n ^ {2}}}{2 - \frac {1}{2 n ^ {2}}} \rightarrow \frac {1}{2} \neq 0 (\text {当} n \rightarrow \infty \text {时}) 。}\end{array}
$$

2. 证明函数 $f(z) = |z|^2$ 除去在 $z = 0$ 外，处处不可微。

证：当 $z_{0} = 0$ 时，

$$
\lim _ {z \rightarrow z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} = \quad \lim _ {z \rightarrow 0} \frac {| z | ^ {2}}{z} = \lim _ {z \rightarrow 0} z = 0.
$$

即 $f(z)$ 在 $z = 0$ 可微。

但当 $z_0 \neq 0$ 时是不可微的，证明如下：

证法一，设 $z = x + iy, f(z) = u + iv,$ 

由 $f(z) = |z|^2 = x^2 + y^2$ 有

$$
u = x ^ {2} + y ^ {2}, \quad v = 0; \left[ \frac {\partial u}{\partial x} \right] _ {(x _ {0}, y _ {0})} = 2 x _ {0},
$$

$$
\left( \begin{array}{l} \partial u \\ \partial y \end{array} \right) (x _ {0}, y _ {0}) = 2 y _ {0};
$$

$$
\frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} = 0.
$$

由于 $z_0 \neq 0$ ，故在 $z_0 = x_0 + iy_0$ 中， $x_0, y_0$ 不能同时为 0。可见， $C - R$ 条件不满足，所以 $f(z) = |z|^2$ 在 $z_0 \neq 0$ 不可微。

证法二：设 $z_0 = x_0 + iy_0$ 若取 $z = x + iy_0$ ，则

$$
\begin{array}{r l} \lim _ {z \to x _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} & = \lim _ {z \to x _ {0}} \frac {x ^ {2} + y _ {0} ^ {2} - x _ {0} ^ {2 z} - y _ {0} ^ {2}}{x + i y _ {0} - x _ {0} - i y _ {0}} \\ & = \lim _ {x \to x _ {0}} (x + x _ {0}) = 2 x _ {0}. \end{array}
$$

若取 $z = x_0 + iy$ ，则

$$
\begin{array}{r l} \lim _ {x \to x _ {0}} & f (z) - f (z _ {0}) = \lim _ {y \to y _ {0}} \frac {x _ {0} ^ {2} + y ^ {2} - x _ {0} ^ {2} - y _ {0} ^ {2}}{x _ {0} + i y - x _ {0} - i y _ {0}} \\ & = \lim _ {y \to y _ {0}} [ - i (y + y _ {0}) ] = - 2 y _ {0} i. \end{array}
$$

由于 $x_{0}$ ， $y_{0}$ 不能同时为0，所以当z分别沿平行于x轴和y轴的两个方向趋于 $z_{0}$ 时， $\frac{f(z)-f(z_{0})}{z-z_{0}}$ 趋于不同的极限值，所以 $f(z)$ 在 $z_{0}\neq0$ 不可微。

3. 设 $f(z)$ 在区域 $D$ 内解析，证明：如果对每一点， $z \in D$ ，有 $f'(z) = 0$ ，那么 $f(z)$ 在 $D$ 内为常数。

证：因 $f(z)$ 在 $D$ 内解析，对任意 $z \in D$ 有， $f'(z) = 0$ 

故 $f^{\prime}(z) = \frac{\partial u}{\partial x} + i\cdot \frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} -i\frac{\partial u}{\partial y} = 0.$ 

于是对任意 $z \in D$ 

有 $\begin{array}{r}\partial u\\ \partial x \end{array} = \begin{array}{r}\partial u\\ \partial y \end{array} = 0,\quad \begin{array}{r}\partial v\\ \partial x \end{array} = \begin{array}{r}\partial v\\ \partial y \end{array} = 0.$ 从而，在 $D$ 内恒

有 $u(x, y) = c_1, v(x, y) = c_2 (c_1, c_2$ 为任意常数）。所以在 $I$ 内， $f(z) = c_1 + ic_2$ 。

4. 设函数 $f(z)$ 在区域 $D$ 内解析，证明：如果 $f(z)$ 满足下列条件之一，那么它在 $D$ 内为常数

(1) $\operatorname{Re}f(z)$ 或 $\operatorname{Im}f(z)$ 在 D 内为常数；

(2) $|f(z)|$ 在D内为常数。

证：（1）设 $f(z) = u + iv$ 。则由条件得：

$u = \operatorname{Re}f(z) = c$ （常数）。故 $\begin{array}{c}\partial u\\ \partial x \end{array} = \begin{array}{c}\partial u\\ \partial y \end{array} = 0.$ 

由于 $f(z)$ 在 $D$ 内解析，可得：

$\frac{\partial u}{\partial y}=0,\quad\frac{\partial v}{\partial x}=-\frac{\partial u}{\partial y}=0,$ 因此 $v=c_{1}$ (常数)。

$$
\therefore f (z) = c + i c _ {1}
$$

同样可证：当 $\operatorname{Im} f(z) = c$ 时， $f(z)$ 在 $D$ 内为常数。

（2）设 $f(z) = u + iv$ ，则由条件可知，在 $\pmb{D}$ 内有 $u^{2} + v^{2} = c_{\bullet}$ 

若 $c = 0$ ，则 $\mu = v = 0$ ， $f(z) = 0$ ，结论显然成立。

若 $c \neq 0$ ，将 $u^2 + v^2 = c$ 的两边分别对 $x, y$ 求偏导数

得： $2u\frac{\partial u}{\partial x}+2v\frac{\partial v}{\partial x}=0\cdots\cdots①$ 

$$
2 u \frac {\partial u}{\partial y} + 2 v - \frac {\partial v}{\partial y} = 0 \dots \dots ②
$$

由于 $f(z)$ 在 $D$ 内解析，故有：

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

代入②式得：

$$
2 v \frac {\partial u}{\partial x} - 2 u \frac {\partial v}{\partial x} = 0 \dots \tag {3}
$$

$$
\because \quad \begin{array}{l l} 2 u & 2 v \\ 2 v & - 2 u \end{array} = - 4 (u ^ {2} + v ^ {2}) = - 4 c \neq 0
$$

∴由①和③得： $\frac{\partial u}{\partial x}=0,\frac{\partial v}{\partial x}=0.$ 

并立即可得： $\frac{\partial u}{\partial y} = \frac{\partial v}{\partial y} = 0.$ 

∴ $u = c_{1}$ , $v = c_{2}$ ( $c_{1}$ , $c_{2}$ 都是常数)。

$$
\therefore f (z) = c _ {1} + i c _ {2}.
$$

5. 证明：若函数 $f(z)$ 在上半平面解析，那么函数 $f(\overline{z})$ 在下半平面解析。

证法一：设 $f(z) = u(x,y) + iv(x,y)$ （ $y > 0$ ）.

∵ $f(z)$ 在上半面解析，

∴ $u(x,y)$ , $v(x,y)$ 在上半平而可微，且

$$
\frac {\partial u (x , y)}{\partial x} = \frac {\partial v (x , y)}{\partial y}, \quad \frac {\partial u (x , y)}{\partial y} = - \frac {\partial v (x , y)}{\partial x} \dots 1
$$

而 $f(\overline{z}) = u(x, -y) - iv(x, -y)$ 

作为定义在下半平面的函数，应有 $y < 0$ 。 $f(z)$ 的实部 $u(x, -y)$ 可视作两个可微函数 $u(x, Y)$ 和 $Y = -y$ 的复合函数，因而在下半平面可微；同理 $f(\overline{z})$ 的虚部 $-v(x, -y)$ 

也在下半平面可微，并且根据①有

$$
\begin{array}{r l} \frac {\partial u (x , - y)}{\partial x} & = \frac {\partial u (x , Y)}{\partial x} = \frac {\partial v (x , Y)}{\partial Y} = \frac {\partial v (x , Y)}{\partial y} \cdot \frac {\partial y}{\partial Y} \\ & = \frac {\partial v (x , - y)}{\partial y} \cdot (- 1) = \frac {\partial [ - v (x , - y) ]}{\partial y}, \end{array}
$$

类似地可推得： $\frac{\partial u(x, - y)}{\partial y} = -\frac{\partial[-v(x, - y)]}{\partial x}$ 

$\therefore f(z)$ 在下半平面内解析。

证法二：设 $F(z) = f(\overline{z})$ ，在下半平面内任取一点 $z_0$ ， $z$ 是下半平面内异于 $z_0$ 的点，则由 $\left(-\frac{\alpha}{\beta}\right) = \frac{\overline{\alpha}}{\overline{\beta}}$ 可得：

$$
\begin{array}{r l} F ^ {\prime} (z _ {0}) & = \lim _ {z \to z _ {0}} \frac {F (z) - F (z _ {0})}{z - z _ {0}} \\ & = \lim _ {z \to z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} \\ & = \lim _ {z \to z _ {0}} \left(\frac {f (z) - f (z _ {0})}{z - z _ {0}}\right) \\ & = \left(\frac {\lim _ {z \to z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}}}{z - z _ {0}}\right) \end{array}
$$

其中 $z_{0}$ 、z在上半平面内，由于 $f(z)$ 在上半平面内解析，因此有：

$F^{\prime}(z_{0}) = f^{\prime}(\overline{z_{0}})$ 故 $F(z) = f(\overline{z})$ 在下半平面内解析。

6. 试利用 $C - R$ 条件，证明下列函数在复平面上解析：

$$
z ^ {2}, e ^ {z}, \sin z, \cos z;
$$

而下列函数不解析：

$$
\overline {{z}}, e ^ {\overline {{z}}}, \sin z, \cos z.
$$

证：设 $z = x + iy$ ，则

$$
z ^ {2} = x ^ {2} - y ^ {2} + i 2 x y, \quad u = x ^ {2} - y ^ {2}, \quad v = 2 x y.
$$

在复平面上： $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y} = 2x,$ $\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x} = -2y.$ 

显然偏导数均连续，因此 $u = x^2 - y^2$ ， $v = 2xy$ 可微且满足 $C - R$ 条件，故 $z^2$ 在复平面上解析。

$$
e ^ {z} = e ^ {x} (\cos y + i \sin y), u = e ^ {x} \cos y, v = e ^ {x} \sin y.
$$

在复平面上：

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = e ^ {x} \cos y, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - e ^ {x} \sin y.
$$

由此可见： $u$ ， $v$ 可微且满足 $C - R$ 条件，故 $e^z$ 在复平面上解析。

$$
\begin{array}{l} \sin z = \sin x \cos h y + i \sin h y \cos x, \\ u = \sin x \cos h y, v = \cos x \sin h y. \end{array}
$$

$$
\frac {\partial u}{\partial x} = - \frac {\partial v}{\partial y} = \cos x \cos h y, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = \sin x \sin h y
$$

由此可见：u, v 可微且满足 C-R 条件，故 $\sin z$ 在复平面上解析。

$$
\begin{array}{l} \cos z = \cos x \cos h y - i \sin x \sin h y, \\ u = \cos x \cos h y, v = \sin x \sin h y, \end{array}
$$

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = - \sin x \cosh y,
$$

$$
\frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = \cos x \sinh y.
$$

由此可见：u, v 可微且满足 C-R 条件。故 $\cos z$ 在复平面上解析。

$$
\overline {{z}} ^ {2} = x ^ {2} + y ^ {2} - i 2 x y, u = x ^ {2} + y ^ {2}, v = - 2 x y.
$$

$$
\frac {\partial u}{\partial x} = 2 x, \quad \frac {\partial v}{\partial y} = - 2 x.
$$

可见： $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}$ 在复平面上除 $x = 0$ 外均不成立，故 $\frac{z^{2}}{z}$ 在复平面上不解析。

$$
\begin{array}{l} e ^ {\overline {{z}}} = e ^ {x} (\cos y - i \sin y) \quad u = e ^ {x} \cos y, v = - e ^ {x} \sin y, \\ \frac {\partial u}{\partial x} = e ^ {x} \cos y, \frac {\partial v}{\partial y} = e ^ {x} \cos y. \end{array}
$$

只当 $y = k\pi + \frac{\pi}{2} (k = 0, \pm1, \pm2, \cdots)$ 时才有 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}$ .
由此可见： $e^{\bar{z}}$ 在复平面上不解析。

$$
\sin z = \sin x \cos h y - i \cos x \sin h y,
$$

$$
\frac {\partial u}{\partial x} = \cos x \cos h y, \quad \frac {\partial v}{\partial y} = - \cos x \cos h y.
$$

只当 $x=k\pi+\frac{\pi}{2}(k=0,\pm1,\pm2,\cdots)$ 时才有 $\frac{\partial u}{\partial x}=\frac{\partial v}{\partial y}$ ，可见 $\sin z$ 在复平面上不解析。

$\cos z = \cos x \cosh y + i \sin x \sin h y.$ 

$u = \cos x\cos h y, v = \sin x\sin h y,$ 

$$
\frac {\partial u}{\partial x} = - \sin x \cosh y, - \frac {\partial v}{\partial y} = \sin x \cosh y.
$$

可见： $\frac{\partial u}{\partial x}=\frac{\partial v}{\partial y}$ 在 z 平面上除 $x=k\pi(k=0,\pm1,\pm2,\cdots)$ 

外都不成立，故 $\cos z$ 在复平面上不解析。

7. 证明在极坐标下的柯西一黎曼条件是：

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \frac {\partial v}{\partial \theta}, \frac {\partial u}{\partial \theta} = - r \frac {\partial v}{\partial r}.
$$

证：设 $f(z) = u(x,y) + iv(x,y),$ $x = r\cos \theta ,\qquad y = r\sin \theta .$ 

$$
\begin{array}{r l} & {\text {则} \quad \frac {\partial u}{\partial r} = - \frac {\partial u}{\partial x} \cos \theta + \frac {\partial u}{\partial y} \sin \theta ,} \\ & {\quad \frac {1}{r} \frac {\partial v}{\partial \theta} = \frac {\partial v}{\partial y} \cos \theta - \frac {\partial v}{\partial x} \sin \theta} \\ & {\quad \frac {\partial u}{\partial \theta} = - \frac {\partial u}{\partial x} r \sin \theta + \frac {\partial u}{\partial y} r \cos \theta ;} \\ & {\quad - r \frac {\partial u}{\partial r} = - r \Big (\frac {\partial v}{\partial x} \cos \theta + \frac {\partial v}{\partial y} \sin \theta \Big)} \end{array}
$$

因此由在直角坐标下的 $C - R$ 条件可得：

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \cdot \frac {\partial v}{\partial \theta}, \quad \frac {\partial u}{\partial \theta} = - r \cdot \frac {\partial v}{\partial r}.
$$

反之，由 $\frac{\partial u}{\partial r} = \frac{1}{r}\frac{\partial v}{\partial\theta},\quad \frac{\partial u}{\partial\theta} = -r\frac{\partial v}{\partial r},$ 

并利用（ $\bullet$ ）可得：

$$
\begin{array}{l} \underset {\partial x} {\partial u} \cos \theta + \underset {\partial y} {\partial u} \sin \theta = \frac {\partial v}{\partial y} \cos \theta - \frac {\partial v}{\partial x} \sin \theta , \\ - \underset {\partial x} {\partial u} r \sin \theta + \underset {\partial y} {\partial u} r \cos \theta \\ = - r \left(\underset {\partial x} {\partial v} \cos \theta + \underset {\partial y} {\partial v} \sin \theta\right), \end{array}
$$

即： $\left(-\frac{\partial u}{\partial x} -\frac{\partial v}{\partial y}\right)\cos \theta +\left(\frac{\partial u}{\partial y} +\frac{\partial v}{\partial x}\right)\sin \theta = 0,$ 

$$
\left(\frac {\partial u}{\partial y} + \frac {\partial v}{\partial x}\right) \cos \theta - \left(\frac {\partial u}{\partial x} - \frac {\partial v}{\partial y}\right) \sin \theta = 0.
$$

$\cos \theta$ 与 $\sin \theta$ 不能同时为0.

即：

$$
\begin{array}{r l} & {\left| \frac {\partial u}{\partial x} - \frac {\partial v}{\partial y} \right. \quad \left. \frac {\partial u}{\partial y} + \frac {\partial v}{\partial x} \right.} \\ & {\left| \frac {\partial u}{\partial y} + \frac {\partial v}{\partial x} \right. \quad \left. - \left(\frac {\partial u}{\partial x} - \frac {\partial v}{\partial y}\right) \right| = 0} \\ & {\left(\frac {\partial u}{\partial x} - \frac {\partial u}{\partial y}\right) ^ {2} + \left(\frac {\partial u}{\partial y} + \frac {\partial v}{\partial x}\right) ^ {2} = 0.} \\ & {\therefore \quad \frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}.} \end{array}
$$

由此可知，在极坐标下的 $C - R$ 条件为：

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \quad \frac {\partial v}{\partial \theta}, \quad \frac {\partial u}{\partial \theta} = - r, \frac {\partial v}{\partial r}.
$$

8. 下章将要证明：在任何区域 $D$ 内解析函数 $f(z)$ 一定有任意阶导数。由此证明：

(1) $f(z)$ 的实部和虚部在D内也有任意阶导数，并且满足拉普拉斯方程：

$$
\frac {\partial^ {2} U}{\partial x ^ {2}} + \frac {\partial^ {2} U}{\partial y ^ {2}} = 0;
$$

(2) 在 $D$ 内， $\left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2}\right)|f(z)|^2 = 4|f'(z)|^2.$ 

证：(1) $\because f(z) = u(x, y) + i v(x, y)$ 在 $D$ 内有导数， $\therefore f(z)$ 的实部 $u(x, y)$ 和虚部 $v(x, y)$ 的偏导数存在，

且 $f^{\prime}(z) = \frac{\partial u}{\partial x} + i\frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} - i\frac{\partial u}{\partial y}$ . 又 $f^{\prime}(z)$ 在 $D$ 内有导数，而 $\frac{\partial u}{\partial x}, \frac{\partial v}{\partial y}, \frac{\partial v}{\partial x}, -\frac{\partial v}{\partial y}$ 分别为 $f^{\prime}(z)$ 的实部和虚部。所以 $\frac{\partial u}{\partial x}, \frac{\partial v}{\partial y}, \frac{\partial v}{\partial x}, -\frac{\partial u}{\partial y}$ 均有偏导数，这就表明 $f(z)$ 的实部和虚部有二阶偏导数。

因为 $f(z)$ 在 $D$ 内有任意阶偏导数，故可类似推出 $f(z)$ 的实部和虚部在 $D$ 内也有任意阶偏导数。

$$
\begin{array}{r l} f ^ {\prime \prime} (z) & = - \frac {\partial}{\partial x} \left(\frac {\partial u}{\partial x}\right) + i \frac {\partial}{\partial x} \left(\frac {\partial v}{\partial x}\right) \\ & = \frac {\partial}{\partial y} \left(- \frac {\partial u}{\partial y}\right) - i \frac {\partial}{\partial y} \left(\frac {\partial u}{\partial y}\right), \end{array}
$$

比较上式的实部和虚部得到：

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} = - \frac {\partial^ {2} u}{\partial y ^ {2}},
$$

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0.
$$

$$
\frac {\partial^ {2} v}{\partial x ^ {1}} = - \frac {\partial^ {2} v}{\partial y ^ {1}},
$$

$$
\frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = 0.
$$

(2) 令 $f(z) = u + iv$ ，则 $|f(z)|^2 = u^2 + v^2$ .

$$
\begin{array}{r l} \text {左端} & = \frac {\partial^ {2}}{\partial x ^ {2}} (u ^ {2} + v ^ {2}) + \frac {\partial^ {2}}{\partial y ^ {2}} (u ^ {2} + v ^ {2}) \\ & = - \frac {\partial}{\partial x} \left(2 u \frac {\partial u}{\partial x} + 2 v \frac {\partial v}{\partial x}\right) + \end{array}
$$

$$
\begin{array}{r l} & {+ \frac {\partial}{\partial y} \left(2 u \cdot \frac {\partial u}{\partial y} + 2 v \frac {\partial v}{\partial y}\right)} \\ & {= 2 \left(\frac {\partial u}{\partial x}\right) ^ {2} + 2 u \frac {\partial^ {2} u}{\partial x ^ {2}} + 2 \left(\frac {\partial v}{\partial x}\right) ^ {2} +} \\ & {+ 2 v \frac {\partial^ {2} v}{\partial x ^ {2}} + 2 \left(\frac {\partial u}{\partial y}\right) ^ {2} + 2 u \frac {\partial^ {2} u}{\partial y ^ {2}} +} \\ & {+ 2 \left(\frac {\partial v}{\partial y}\right) ^ {2} + 2 u \frac {\partial^ {2} v}{\partial y ^ {2}}} \\ & {= 2 \left(\frac {\partial u}{\partial x}\right) ^ {2} + 2 \left(\frac {\partial u}{\partial x}\right) ^ {2} + 2 \left(\frac {\partial u}{\partial y}\right) ^ {2} +} \\ & {+ 2 \left(- \frac {\partial u}{\partial y}\right) ^ {2} + 2 u \left(\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}}\right) +} \\ & {+ 2 v \left(- \frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}}\right)} \\ & {= 4 \left[ \left(- \frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2} \right],} \\ & {= 4 | f ^ {\prime} (z) | ^ {2} = \text {右端}.} \end{array}
$$

故原等式成立。

9. 求出 $e^{2+1}, Ln(1+i), i^{i}, 1^{\sqrt{2}}, (-2)^{\sqrt{2}}$ 的值。

解： $e^{2 + i} = e^{2}(\cos 1 + i\sin 1)$ 

$$
\begin{array}{r l} & {L n (1 + i) = 1 n | 1 + i | + i [ \arg (1 + i) + 2 k \pi ]} \\ & {\qquad = \frac {1}{2} 1 n 2 + i \left(\frac {\pi}{4} + 2 k \pi\right) (k = 0, \pm 1, \pm 2, \dots)} \\ & {i ^ {i} = e ^ {i L n 1} = e ^ {i [ | 1 n i + i (\frac {\pi}{2} + 2 k \pi) ]}} \\ & {\qquad = e ^ {- (\frac {\pi}{2} + 2 k \pi)} \qquad (k = 0, \pm 1, \pm 2, \dots).} \end{array}
$$

$$
\begin{array}{r l} 1 ^ {\sqrt {2}} & = e ^ {\sqrt {2} L ^ {n - 1}} = e ^ {\sqrt {2} (1 n + i 2 k \pi)} = e ^ {1 2 \sqrt {2} k \pi} \\ & = \cos (2 \sqrt {2} k \pi) + i \sin (2 \sqrt {2} k \pi) \\ & (k = 0, \pm 1, \pm 2, \dots), \\ (- 2) ^ {\sqrt {2}} & = e ^ {\sqrt {2} L ^ {n} (- 2)} = e ^ {\sqrt {2} [ 1 n 2 + i (\pi + 2 k \pi) ]} \\ & = e ^ {\sqrt {2} 1 n 2} \left\{\cos [ \sqrt {2} (2 k + 1) \pi ] + i [ \sin \sqrt {2} (2 k + 1) \pi ] \right\} (k = 0, \pm 1, \pm 2, \dots). \end{array}
$$

10. 由 $z = \sin w$ 及 $z = \cos w$ 所定义的函数 $\pmb{w}$ 分别称为 $z$ 的反正弦函数及反余弦函数，求出它们的解析表达式（利用对数函数）。

解：已知 $z = \sin w = \frac{e^{1w} - e^{-1w}}{2i}$ 

$$
\therefore e ^ {2 i w} - 2 i z e ^ {i w} - 1 = 0.
$$

利用一元二次方程求根公式解得：

$$
\begin{array}{r l} & {e ^ {i w} = i z + \sqrt {1 - z ^ {2}} \quad \text {即} \quad i w = \mathrm{Ln} (i z + \sqrt {1 - z ^ {2}}),} \\ & {\therefore \quad w = \arcsin z = - i \mathrm{Ln} (i z + \sqrt {1 - z ^ {2}}).} \end{array}
$$

利用同样的方法解得：

$$
w = \operatorname{arc} \cos z = - i \ln (z + \sqrt {z ^ {2}} - 1),
$$

11. 由 $\sin h z = \frac{e^z - e^{-z}}{2}$ 及 $\cos h z = \frac{e^z + e^{-z}}{2}$ 所定义的

函数分别称为双曲正弦函数和双曲余弦函数。证明：

$$
\sin h z = - i \sin i z _ {1} \cos h z = \cos i z _ {0}
$$

由此从关于三角函数的有关公式导出：

$$
\begin{array}{l} \cosh^ {2} z - \sinh^ {2} z = 1, \\ \sinh (z _ {1} + z _ {2}) = \sinh z _ {1} \cosh z _ {2} + \cosh z _ {1} \sinh z _ {2}, \\ \cosh (z _ {1} + z _ {2}) = \cosh z _ {1} \cosh z _ {2} + \sinh z _ {1} \sinh z _ {2}, \end{array}
$$

$$
\frac {d}{d z} \sin h z = \cos h z, \quad \frac {d}{d z} \cos h z = \sin h z.
$$

证： $\sin h z = \frac{e^z - e^{-z}}{2} = i\frac{e^{-i(iz)} - e^{i(iz)}}{2i}$ $= -i\sin (iz).$ 

$$
\cos h z = \frac {e ^ {z} + e ^ {- z}}{2} = \frac {e ^ {- 1 (i z)} + e ^ {1 (i z)}}{2} = \cos i z.
$$

$$
\cosh^ {2} z - \sinh^ {2} z = \cos^ {2} i z + \sin^ {2} i z = 1.
$$

$$
\begin{array}{r l} \sinh (z _ {1} + z _ {2}) & = - i \sin (i z _ {1} + i z _ {2}) \\ & = - i (\sin i z _ {1} \cos i z _ {2} + \cos i z _ {1} \sin i z _ {2}) \\ & = \sinh z _ {1} \cosh z _ {2} + \sinh z _ {2} \cosh z _ {1} \end{array}
$$

$$
\begin{array}{r l} \cosh (z _ {1} + z _ {2}) & = \cos i (z _ {1} + z _ {2}) \\ & = \cos i z _ {1} \cos i z _ {2} - \sin i z _ {1} \sin i z _ {2} \\ & = \cosh z _ {1} \cosh z _ {2} + \sinh z _ {1} \sinh z _ {2}. \end{array}
$$

$$
\begin{array}{r l} \sin (x + i y) & = \sin x \cos i y + \cos x \sin i y \\ & = \sin x \cosh y + i \cos x \sinh y. \\ \cos (x + i y) & = \cos x \cos i y - \sin x \sin i y. \\ & = \cos x \cosh y - i \sin x \sinh y. \end{array}
$$

$$
\sin h z = \frac {e ^ {z} - e ^ {- z}}{2},
$$

$$
\therefore \quad \frac {d}{d z} \sin h z = \frac {d}{d z} \frac {e ^ {z} - e ^ {- z}}{2} = \frac {e ^ {z} + e ^ {- z}}{2} = \cosh z.
$$

又 $\cosh z = \frac{e^z + e^{-z}}{2},$ 

$$
\therefore \quad \frac {d}{d z} \cosh z = \frac {d}{d z} \frac {e ^ {z} + e ^ {- z}}{2} = \frac {e ^ {z} - e ^ {- z}}{2} = \sinh z.
$$

12. 设两个实变数的函数 $u(x, y)$ 有偏导数，这一函数可写成 $z = x + iy$ 及 $\overline{z}$ 的函数

$$
u = u \left( \begin{array}{c c} z + z & z - \bar {z} \\ - 2 & 2 i \end{array} \right),
$$

再把 z 和 $\bar{z}$ 看作是相互独立的，证明：

$$
\frac {\partial u}{\partial z} = \frac {1}{2} \left(\frac {\partial u}{\partial x} - i \frac {\partial u}{\partial y}\right),
$$

$$
\frac {\partial u}{\partial \bar {z}} = \frac {1}{2} \left(\frac {\partial u}{\partial x} + i \frac {\partial u}{\partial y}\right).
$$

设复变函数 $f(z)$ 的实部及虚部分别是 $u(x, y)$ 及 $v(x, y)$ ，并且它们都有偏导数。求证：对于 $f(z)$ ，柯西黎曼条件可写成

$$
\frac {\partial f}{\partial z} = \frac {\partial u}{\partial z} + i \frac {\partial v}{\partial z} = 0.
$$

证：由于 $x = \frac{z + \bar{z}}{2}, y = \frac{z - z}{2i}$ 。

根据复合函数求偏导数法则，有：

$$
\frac {\partial u}{\partial z} = \frac {\partial u}{\partial x} \frac {\partial x}{\partial z} + \frac {\partial u}{\partial y} \frac {\partial y}{\partial z} = \frac {1}{2} \frac {\partial u}{\partial x} - \frac {i}{2} \frac {\partial u}{\partial y}.
$$

$$
\frac {\partial u}{\partial \bar {z}} = \frac {\partial u}{\partial x} \cdot \frac {\partial x}{\partial \bar {z}} + \frac {\partial u}{\partial y} \cdot \frac {\partial y}{\partial \bar {z}} = \frac {1}{2} \frac {\partial u}{\partial x} + \frac {i}{2} \frac {\partial u}{\partial y}.
$$

设 $f(z)=u(x,y)+iv(x,y)$ ，由于 $f(z)$ 的实部 $u(x,y)$ ，虚部 $v(x,y)$ 都有偏导数，故由方才所证知：

$$
\frac {\partial f}{\partial \bar {z}} = - \frac {\partial u}{\partial z} + i \frac {\partial v}{\partial \bar {z}}
$$

$$
\begin{array}{l} = \frac {1}{2} \frac {\partial u}{\partial x} + \frac {i}{2} \frac {\partial u}{\partial y} + i \left(\frac {1}{2} \frac {\partial v}{\partial x} + \frac {i}{2} \frac {\partial v}{\partial y}\right) \\ = \frac {1}{2} \left(\frac {\partial u}{\partial x} - \frac {\partial v}{\partial y}\right) + \frac {i}{2} \left(\frac {\partial u}{\partial y} + \frac {\partial v}{\partial x}\right). \end{array}
$$

按 $C - R$ 条件 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ ，故对 $f(z)$ ， $C - R$ 条件可写成： $\frac{\partial f}{\partial z} = \frac{\partial u}{\partial z} + i \frac{\partial v}{\partial z} = 0.$ 

13. 设函数 $f\left(\frac{1}{z}\right)$ 在 $z = 0$ 解析, 那么我们说 $f(z)$ 在 $z = \infty$ 解析。下列函数中, 那些在无穷远点解析?

$$
e ^ {z}, \quad L n \binom {z + 1} {z - 1}, \frac {a _ {0} + a _ {1} z + \cdots + a _ {m} z ^ {m}}{b _ {0} + b _ {1} z + \cdots + b _ {n} z ^ {n}}, \frac {\sqrt {z}}{1 + \sqrt {z}}
$$

解：设 $f(z) = e^{z}$ ，则 $f\left(\frac{1}{z}\right) = e^{\frac{1}{z}}$ ，取 $z = x$ 

$$
\lim _ {z \rightarrow 0} f \left(\frac {1}{z}\right) = \lim _ {x \rightarrow 0} e ^ {\frac {1}{x}} = \infty , \quad (x > 0)
$$

$$
\lim _ {z \rightarrow 0} f \left(\frac {1}{z}\right) = \lim _ {x \rightarrow 0} e ^ {\frac {1}{x}} = 0, \quad (x <   0)
$$

∴ $\lim_{z\to0}e^{-\frac{1}{z}}$ 不存在.

故 $e^{-\frac{1}{z}}$ 在 $z = 0$ 处不解析，即 $e^{\pi}$ 在 $z = \infty$ 处不解析。

$$
\begin{array}{r l} \text {设} f \left(\frac {1}{z}\right) & = L n \frac {\frac {1}{z} + 1}{\frac {1}{z} - 1} = L n \frac {1 + z}{1 - z} \\ & = L n (1 + z) - L n (1 - z). \end{array}
$$

因为 $L\mathfrak{n}(1+z)$ 与 $L\mathfrak{n}(1-z)$ 都是多值解析函数，z=0不是枝点， $f\left(\frac{1}{z}\right)$ 的每一个单值分枝在z=0处是解析的。

故 $f(z) = L\mathfrak{n}\left(\frac{z + 1}{z - 1}\right)$ 的每一个单值分枝在 $z = \infty$ 是解析的。

$$
\begin{array}{r l} \text {设} f \left(- \frac {1}{z}\right) & = \frac {a _ {0} + a _ {1} \frac {1}{z} + \cdots + a _ {m} \frac {1}{z ^ {\overline {{m}}}}}{b _ {0} + b _ {1} \frac {1}{z} + \cdots + b _ {n} \frac {1}{z ^ {n}}} \\ & = z ^ {n - m} \frac {a _ {0} z ^ {- n} + a _ {1} z ^ {m - 1} + \cdots + a _ {m}}{b _ {0} z ^ {n} + b _ {1} z ^ {n - 1} + \cdots + b _ {n}}. \end{array}
$$

当 $m \leqslant n$ 时， $f\left(\frac{1}{z}\right)$ 在 $z = 0$ 处是解析的，故所给有理函数在 $z = \infty$ 处是解析的；当 $m > n$ 时， $f\left(\frac{1}{z}\right)$ 在 $z = 0$ 处不解析，故所给的有理函数在 $z = \infty$ 处不解析。

$f\left(\frac{1}{z}\right) = \frac{\sqrt{\frac{1}{z}}}{1 + \sqrt{\frac{1}{z}}} = \frac{1}{1 + \sqrt{z}}$ 在 $z$ 平面上是双值函数，

z = 0 为枝点，它的两个单值分枝在 z = 0 不解析。

∴ $f(z)=\frac{\sqrt{z}}{1+\sqrt{z}}$ 在 $z=\infty$ 处不解析.

三建

14. 在复平面上取上半虚轴作割线。试在所得区域内分别取定函数 $\sqrt{z}$ 和 $Lnz$ 在正实轴分别取正实值和实值的一个解析分枝，并求它们在上半虚轴左沿的点及右沿的点 $z = i$ 处的值。

解： $\sqrt{z}=\sqrt{|z|}e^{i\frac{\arg z+2h\pi}{2}}$ 在正实轴上取正实值的一个解析分枝为：

$$
\sqrt {z} = \sqrt {| z |} e ^ {i \frac {\arg z}{2}} \left(\frac {\pi}{2} - 2 \pi <   \arg z <   \frac {\pi}{2}\right).
$$

在右沿点 $z = i$ 处， $\sqrt{i} = e^{i\frac{\pi}{4}} = \frac{\sqrt{2}}{2} (1 + i)$ 

在左沿点 $z = i$ 处， $\sqrt{i} = e^{-\frac{i3\pi}{4}} = -\frac{\sqrt{2}}{2}(1 + i)$ 。

$L_{n}z=1n|z|+i\arg z+2k\pi i$ ，在正实轴取实值的一个解析分枝为：

$$
\ln z = 1 \ln | z | + i \arg z \quad \left(\frac {\pi}{2} - 2 \pi <   \arg z <   \frac {\pi}{2}\right).
$$

在左沿点 $z = i$ 处， $\ln i = \ln 1 + i\left(-\frac{3\pi}{2}\right) = -\frac{3}{2}\pi i.$ 

在右沿点 $z = i$ 处， $\operatorname{In}i = 1\ln 1 + i\frac{\pi}{2} = \frac{\pi}{2} i.$ 

15. 在复平面上取正实轴作割线，试在所得区域内：

(1) 取定函数 $z^{\alpha}(-1 < a < 0)$ 在正实轴上沿取正实值的一个解析分枝，并求这一分枝在 $z = -1$ 处的值；在正实轴下沿的值。(2) 取定函数 $\ln z$ 在正实轴上沿取实值的一个解析分枝，并求这一分枝在 $z = -1$ 处的值；在正实轴下沿

的值.

$$
\begin{array}{r l} \text { 解: } (1) z ^ {a} & = e ^ {a L * z} = e ^ {a [ 1 a | z | + i (\arg z + 2 k ^ {x}) ]} \\ & = e ^ {a 1 a | z | *} e ^ {i a (\arg z + 2 k ^ {x})} \quad (k = 0, \pm 1, \pm 2 \dots). \end{array}
$$

在正实轴上沿取实值的一个解析分枝为：

$$
z ^ {a} = e ^ {a 1 a | z |} e ^ {i a \arg z} \quad (0 <   \arg z <   2 \pi).
$$

此分枝在 $z = -1$ 处：

$$
(- 1) ^ {a} = e ^ {a \ln | - 1 |} e ^ {i a \pi} = \cos a \pi + i \sin a \pi .
$$

在正实轴下沿点 $z = x$ 处的值为：

$$
x ^ {a} = e ^ {a \ln x} e ^ {i 2 a \pi} = e ^ {a \ln x} (\cos 2 a \pi + i \sin 2 a \pi).
$$

（2）因为 $L\mathrm{~n}z = 1\mathrm{~n}\left|z\right| + i\arg z + 2k\pi i$ ，所以 $L\mathrm{~n}z$ 在正实轴上沿取实值的解析分枝为：

$$
\ln z = \ln | z | + i \arg z (0 <   \arg z <   2 \pi).
$$

此分枝在 $z = -1$ 处， $1n(-1) = 1n| - 1| + i\pi = \pi i$ 。

在正实轴下沿点z=x处的值为：

$$
1 \mathrm{n} x = 1 \mathrm{n} | x | + 2 \pi i = 1 \mathrm{n} x + 2 \pi i.
$$

16. 求函数 $\sqrt{(1 - z)^{2}(1 - k^2z^2)}$ （ $0 < k < 1$ ）的枝点。

证明它在线段：

$$
- \frac {1}{k} \leqslant x \leqslant - 1, \quad 1 \leqslant x \leqslant \frac {1}{k}
$$

的外部，能分成解析分枝，并求在z=0取正值的那个分枝。

解：

$$
\begin{array}{r l} w & = f (z) = \sqrt {(1 - z ^ {2}) (1 - k ^ {2} z ^ {2})} \\ & = \sqrt {(1 - z) (1 + z) (1 - k z) (1 + k z)} \\ & = k \sqrt {(z - 1) (z + 1) \left(z - \frac {1}{k}\right) \left(z + \frac {1}{k}\right)} \\ & \quad (0 <   k <   1). \end{array}
$$

设在 $z_{1}$ 处有起始值：

$$
z _ {1} - 1 = r _ {1} e ^ {i \theta_ {1}}, \quad z _ {1} + 1 = r _ {2} e ^ {i \theta_ {2}}
$$

$$
z _ {1} - \frac {1}{k} = r _ {3} e ^ {i \theta_ {3}} \quad z _ {1} + \frac {1}{k} = r _ {4} e ^ {i \theta_ {4}}.
$$

从而 $f(z) = \sqrt{(1 - z^2)(1 - k^2z^2)}$ 的起始值 $\pmb{w}_1$ 为：

$$
k \sqrt {r _ {1} r _ {2} r _ {3} r _ {4}} e ^ {i \frac {\theta_ {1} + \theta_ {2} + \theta_ {3} + \theta_ {4}}{z}} = w _ {1}.
$$

下面求枝点：由于 $\sqrt{z}$ 的枝点是 $0$ 和 $\infty$ ，所以所给函数可能有枝点 $\pm 1$ ， $\pm \frac{1}{k}$ 和 $\infty$ 。

当 $z$ 依逆时针方向沿任一条不经过 $\pm 1, \pm \frac{1}{k}$ ，并在其内部包含点 $z = 1$ 而不包含其它三点的简单闭曲线连续变动回到原来位置时， $\theta_{1}$ 变为 $\theta_{1} + 2\pi, \theta_{2}, \theta_{3}, \theta_{4}$ 不变。起始值 $w_{1}$ 变为

$$
k \sqrt {r _ {1} r _ {2} r _ {3} r _ {4}} e ^ {i \frac {\theta_ {1} + \theta_ {2} + \theta_ {3} + \theta_ {4} + 2 \pi}{2}} = - w _ {1}.
$$

所以 z=1 是 w 的枝点，

类似地，可以说明 $z = -1, z = \pm \frac{1}{k}$ 也是 $w = f(z)$ 的枝点。

又当 $z$ 依逆时针方向沿任一条不经过 $\pm 1, \pm \frac{1}{k}$ ，但其内部包含这四个枝点的简单闭曲线连续变动回到原来位置时， $\theta_1, \theta_2, \theta_3$ 和 $\theta_4$ 的值都增加 $2\pi$ 。

因此

$$
i \boldsymbol {w} = k \sqrt {r _ {1} r _ {2} r _ {3} r _ {4}} e ^ {i \frac {\theta_ {1} + \theta_ {2} + \theta_ {3} + \theta_ {4} + 8 \pi}{2}} = w _ {1.}
$$

故 $z = \infty$ 不是 $w = f(z)$ 的枝点。

类似地，可以证明：若简单闭曲线内部恰含两个枝点，则点 $z$ 依逆时针方向沿曲线连续变动一周时，函数值也不改变。

所以在复平面上作割线：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/22aa45479bccbc8d73843ad8fbc02589c7c7e5e11eda976697b2bca1d85e2c49.jpg)


$$
- \frac {1}{k} \leqslant x \leqslant - 1, \quad 1 \leqslant x \leqslant \frac {1}{k},
$$

(图2.2)

如图2.2，在所得的区域内，可把 $w=f(z)$ 分成连续分枝，而这些分枝又都是解析的。因此在 $-\frac{1}{k}\leqslant x\leqslant1,\quad1\leqslant x\leqslant\frac{1}{k}$ 的外部（记作D），所给函数能分成两个解析分枝：

即

$$
\begin{array}{r l} w _ {1} & = k \sqrt {r _ {1} r _ {2} r _ {3} r _ {4}} e ^ {i \frac {\theta_ {1} + \theta_ {2} + \theta_ {3} + \theta_ {4} + 2 1 \pi}{2}} (l = 0, 1). \\ w _ {1} & = \left| (1 - z ^ {2}) (1 - k ^ {2} z ^ {2}) \right| ^ {\frac {1}{2}}. \\ e ^ {i \frac {1}{2} [ \arg (1 - z ^ {2}): \arg (1 - k ^ {2} z ^ {2}) + 2 l \pi ]} & (z \in D). \end{array}
$$

已知z=0时，w为正值。

$$
\begin{array}{r l} \text {即} \quad w _ {1} & = \left| (1 - 0) (1 - 0) \right| ^ {\frac {1}{2}} e ^ {i \frac {\arg (1 - 0) + \arg (1 - 0) + 2 I x}{2}} \\ & = e ^ {1 I x} = \text {正值} \therefore l = 0. \end{array}
$$

故在 $z = 0$ 取正值的那个分枝为：

$$
w _ {0} = \left| (1 - z ^ {2}) (1 - k ^ {2} z ^ {2}) \right| ^ {\frac {1}{2}} e ^ {i \frac {1}{2} [ \arg (1 - z ^ {2}) + \arg (1 - k ^ {2} z ^ {2}) ]}.
$$

17. 研究函数

$w = \sqrt[3]{\frac{(z+1)(z-1)(z-2)}{z}}$ 的枝点，并在割线；

$-1 \leqslant x \leqslant 2 (y = 0)$ 及 $y > 0 (x = 0)$ 的外部区域内，求解析分枝 $(z = 3, w > 0)$ 在上半虚轴右沿点和左沿点 $z = i$ 处的值。

解：我们知道：

$$
\begin{array}{l} w = \left| \frac {(z + 1) (z - 1) (z - 2)}{z} \right| ^ {\frac {1}{3}} \\ e ^ {\frac {i}{3} \left[ A \operatorname{rg} (z + 1) - A \operatorname{rg} z + A \operatorname{rg} (z - 1) + A \operatorname{rg} (z - 2) \right]}. \end{array}
$$

先求支点。任作一条简单连续闭曲线 $C$ ，使其不经过 $-1, 0, 1$ 及 $2$ ，并使其内区域含 $1$ ，但不含 $-1, 0$ 及 $2$ 。设 $z_1$ 是 $C$ 上一点。取定 $\operatorname{Arg}(z + 1)$ ， $\operatorname{Arg} z$ ， $\operatorname{Arg}(z - 1)$ 及 $\operatorname{Arg}(z - 2)$ 在这点的值 $\arg(z_1 + 1)$ ， $\arg z_1$ ， $\arg(z_1 - 1)$ 及 $\arg(z_1 - 2)$ （图2.3）。当 $z$ 从 $z_1$ 按反时针方向沿 $C$ 连续变动一周

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/0ba1084826fa33661d8c10788e04630c17078db3defd00beb938ecae0127ba25.jpg)



(图2.3)


时，通过连续变动， $\arg (z_1 + 1)$ ， $\arg z_1$ 及 $\arg (z_1 - 2)$ 没有变化， $\arg (z_1 - 1)$ 增加了 $2\pi$ 。于是 $\pmb{w}$ 在 $z_1$ 的值就从

$$
\left| \frac {(z _ {1} + 1) (z _ {1} - 1) (z _ {1} - 2)}{z _ {1}} \right| ^ {\frac {1}{8}} e ^ {\frac {i}{3} \left[ \arg (z _ {1} + 1) - \arg z _ {1} + \arg (z _ {1} - 1) + \arg (z _ {1} - 2) \right]} = w _ {1}
$$

连续变动到

$$
\left| \frac {(z _ {1} + 1) (z _ {1} - 1)}{z _ {1}} \frac {(z _ {1} - 2)}{} \right| ^ {\frac {1}{3}} e ^ {\frac {i}{3} \left[ \arg (z _ {1} + 1) - \arg z _ {1} + \arg (z _ {1} - 1) + 2 \pi + \arg (z _ {1} - 2) \right] \neq w _ {1}}.
$$

因此1是函数w的支点；同样可证明-1，0及2也是它的支点。任作一条简单连续闭曲线，使其内区域含-1,0,1及2，可证明 $\infty$ 是函数 $\pmb{w}$ 的支点。

因此，在复平面上沿实轴作割线 $-1 \leqslant x \leqslant 2 (y = 0)$ 和沿虚轴作割线 $y > 0 (x = 0)$ ，如图(2.3)，则在所得区域 $D$ 内，可把 $\pmb{w}$ 分成解析分支。

在 $z = 3$ ，取 $\arg (z + 1) = 0$ ， $\arg z = 0$ ， $\arg (z - 1) = 0$ ， $\arg (z - 2) = 0$ 。于是在 $D$ 内， $\pmb{w}$ 可分成三个解析分支：

$$
w = \left| \frac {(z + 1) (z - 1) (z - 2)}{z} \right| ^ {\frac {1}{3}}.
$$

$$
e ^ {\frac {i}{2} \left[ \arg (z + 1) - \arg z + \arg (z - 1) + \arg (z - 2) + 2 k ^ {n} \right]} (k = 0, 1, 2).
$$

由假设 $z = 3$ 处， $w > 0$ ，可见这一分支是

$$
w = \left| \frac {(z + 1) (z - 1) (z - 2)}{z} \right| ^ {\frac {1}{3}}.
$$

$$
e ^ {\frac {i}{8} \left[ \arg (z + 1) - \arg z + \arg (z - 1) + \arg (z - 2) \right]}
$$

$$
\vec {r} \quad \vec {r} _ {i}
$$

在区域D内，如图（2.4），当z从3沿曲线 $c_{1}$ 连续变动到上半虚轴右沿点之时， $\arg(z+1)$ 增加了 $\frac{\pi}{4}$ ， $\arg z$ 增加了 $\frac{\pi}{2}$ ， $\arg(z-1)$ 增加了 $\frac{3\pi}{4}$ ， $\arg(z-2)$ 增加了 $\pi-\operatorname{arctg}\frac{1}{2}$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/7f8b74f87cbdff9c26fd021e6133207be38e9b06e1fcb1483350947340065ec7.jpg)



(图2.4)


故在上半虚轴右沿点之处， $\arg (z + 1) = \frac{\pi}{4}$ 

$$
\arg z = \frac {\pi}{2}, \quad \arg (z - 1) = \frac {3 \pi}{4}, \arg (z - 2)
$$

$= \pi - arc \operatorname{tg} \frac{1}{2}$ . 因此 $w$ 的所求分支在上半虚轴右沿点 $i$ 处的值是

$$
\begin{array}{l} \sqrt [ 3 ]{\sqrt {2} \cdot \sqrt {2} \cdot \sqrt {5}} e ^ {\frac {i}{3} \left(\frac {\pi}{4} - \frac {\pi}{2} + \frac {3 \pi}{4} + \pi - a r c t g \frac {1}{2}\right)} \\ = \sqrt [ 6 ]{2 0} e ^ {\frac {i}{3} \left(\pi + \left(\frac {\pi}{2} - a r c t g \frac {1}{2}\right)\right)} = \sqrt [ 6 ]{2 0} e ^ {\frac {i}{3} \left(\pi + a r c c t g \frac {1}{2}\right)}. \end{array}
$$

依上述同样的方法，可得在上半虚轴左沿点处，

$$
\begin{array}{l} \text { arg } (z + 1) = - \frac {7 \pi}{4}, \quad \text { arg } z = - \frac {3 \pi}{2}, \quad \text { arg } (z - 1) = - \frac {5 \pi}{4}, \\ \text { arg } (z - 2) = - \pi - \operatorname{arctg} \frac {1}{2}. \end{array}
$$

因此w的所求分支在上半虚轴左沿点i处的值是

$$
\begin{array}{l} \sqrt {2 0} e ^ {\frac {i}{3}} \left(- \frac {7 \pi}{4} + \frac {3 \pi}{2} - \frac {5 \pi}{4} - \pi - a r c t g _ {2} ^ {1}\right) \\ = \sqrt {2 0} e ^ {\frac {i}{3}} \left(- 3 \pi + \frac {\pi}{2} - a r c t g _ {2} ^ {1}\right) = - \sqrt [ 6 ]{2 0} e ^ {\frac {i}{3}} a r c c t g _ {2} ^ {1}. \end{array}
$$

18. 找出下列推理的错误：因为 $(-z)^{2} = z^{2}$ ，所以 $2Ln(-z) = 2Lnz$ 。因此 $Ln(-z) = Lnz$ 。

解：此结论是错误的。

$$
\begin{array}{l} \because L n z = | n | z | + i (\arg z + 2 k \pi), \\ L n (- z) = | n | - z | + i [ \arg z + (2 k + 1) \pi ]. \end{array}
$$

显然， $Lnz$ 与 $Ln(-z)$ 的值没有一个对应相等。推论的错误在于：由 $(-z)^2 = z^2$ ，按对数函数的性质，固然可以推出 $Ln(-z)^2 = Lnz^2$ ，但 $Lnz^2 = 2Lnz$ 。因而不能由此推出： $2Ln(-z) = 2Lnz$ 。

## 第三章 复变函数的积分

1. 分别计算沿着（1）直线段；（2）单位圆 $(|z| = 1)$ 的左半圆；（3）单位圆的右半圆的下列积分：

$$
I = \int_ {- i} ^ {i} | z | d z.
$$

解：如图3.1。

（1）把从- $i$ 到 $i$ 的直线方程写作 $z = it, -1 \leqslant t \leqslant 1$ ，则

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/5ad903b363c7c94428151c800b5d80d8045cb6ad61c0256900fe28484bf9942d.jpg)


$$
\begin{array}{r l} {| z | = | t | = \left\{ \begin{array}{l l} {- t,} & {- 1 \leqslant t <   0 \text {时};} \\ {t,} & {0 \leqslant t \leqslant 1 \text {时}.} \end{array} \right.} \\ {d z = i d t _ {\bullet}} \end{array}
$$

图3-1

图3.1

所以 $\mathbf{I} = \underbrace{\int_{-i}^{0}|z|dz + \int_{0}^{t}|z|dz}_{\substack{= \int_{-1}^{0}(-t)idt + \int_{0}^{1}ti\cdot dt = 2i\int_{0}^{1}tdt\\ = it^2\Big|_0^1 = i.}}$ 

（2）把单位圆的左半圆的方程写作 $z = e^{i\theta}$ $\frac{\pi}{2} \leqslant \theta \leqslant \frac{3\pi}{2}$ . 则 $dz = ie^{i\theta}d\theta$ ，而 $|z| = 1$ .

所以

$$
I = \int_ {\frac {3 n}{2}} ^ {\frac {\pi}{2}} i e ^ {1 \theta} d \theta = e ^ {1 \theta} \left| \begin{array}{l} \frac {\pi}{2} \\ \frac {3 n}{2} \end{array} \right. = 2 i.
$$

（3）把单位圆的右半圆的方程写作 $z = e^{i\theta}$ $-\frac{\pi}{2} \leqslant \theta \leqslant \frac{\pi}{2}$ ，则 $dz = ie^{i\theta}d\theta$ ，而 $|z| = 1$ 。

所以 $I=\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}ie^{i\theta}d\theta=e^{1\theta}\left|\begin{array}{c}\frac{\pi}{2}\\-\frac{\pi}{2}\end{array}\right|=2i.$ 

2. 计算积分：

$$
I = \int_ {L} R e z d z,
$$

在这里L分别表示：(1)单位圆（按反时针方向从1到1取积分）；(2)从 $z_{1}$ 沿直线段到 $z_{2}$ 。

解：（1）如图3.2，

令 $z = \cos \theta + i\sin \theta, 0 \leqslant \theta \leqslant 2\pi.$ 

则 $\operatorname{Re} z = \cos \theta$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/5780bc0667eaef59d9cff799da05fe051cd3c179c9161dcd0595edc5eb612db4.jpg)


$$
d z = (- \sin \theta + i \cos \theta) d \theta .
$$

所以

$$
\begin{array}{r l} I & = \int_ {0} ^ {2 \pi} \cos \theta (- \sin \theta + i \cos \dot {\theta}) d \theta \\ & = \int_ {0} ^ {2 \pi} (- \cos \theta \sin \theta + i \frac {1 + \cos 2 \theta}{2}) d \theta \\ & = \left[ - \frac {\sin^ {2} \theta}{2} + i (\frac {\theta}{2} + \frac {\sin 2 \theta}{4}) \right] _ {0} ^ {2 \pi} = \pi i. \end{array}
$$

图3.2

(2) 设连接 $z_{1} = x_{1} + iy_{1}, z_{2} = x_{2} + iy_{2}$ 两点的直线段方程是：

$$
z = z _ {1} + (z _ {2} - z _ {1}) t, 0 \leqslant t \leqslant 1.
$$

则 $\operatorname{Re} z = x_1 + (x_2 - x_1)t, dz = (z_2 - z_1)dt.$ 

所以

$$
\begin{array}{r l} I & = \int_ {0} ^ {1} \left(x _ {1} + (x _ {2} - x _ {1}) t\right) (z _ {2} - z _ {1}) d t \\ & = \frac {1}{2} (z _ {2} - z _ {1}) (x _ {2} + x _ {1}). \end{array}
$$

3. 设函数 $f(z)$ 当 $|z - z_0| > r_0 (0 < r_0 < r)$ 时是连续的，令 $M(r)$ 表示 $|f(z)|$ 在 $|z - z_0| = r > r_0$ 上的最大值，并且假定，

$$
\lim _ {r \rightarrow + \infty} r M (r) = 0.
$$

试证明，

$$
\lim _ {r \rightarrow + \infty} \int_ {\mathbf {k} _ {r}} f (z) d z = 0.
$$

在这里 $\mathbf{k}_{r}$ 是圆 $\left|z - z_0\right| = r$ 

证： $\because f(z)$ 在 $|z - z_0| > r_0$ 内连续，又 $\mathbf{k}_r$ 的半径 $r > r_0$ 。

∴ 积分 $\int_{k_{r}}f(z)dz$ 存在.

于是根据积分的基本性质（5），有：

$$
\left| \int_ {k _ {1}} f (z) d z \right| \leqslant M (r) \cdot 2 \pi r = 2 \pi [ r M (r) ]
$$

而 $\lim_{r\to +\infty}rM(r) = 0$ ，故由上式即得：

$$
\lim _ {r \rightarrow + \infty} \int_ {k _ {1}} f (z) d z = 0.
$$

4. 如果满足上题中条件的函数 $f(z)$ 还在 $|z - z_0| > r_0$ 内

解析，那么对任何 $r > r_0$ 

$$
\int_ {k _ {r}} f (z) d z = 0.
$$

证：任取 $r_1, r$ ，使 $r_1 > r > r_0 > 0$ 。由假设可知 $f(z)$ 在 $k_{r_1}$ 与 $k_r$ 所围成的闭圆环域上解析，故由多连通区域的柯西定理，得：

$$
\int_ {k _ {\mathrm{r}}} f (z) d z = \int_ {k _ {\mathrm{r} _ {1}}} f (z) d z.
$$

令 $r_1 \to \infty$ ，则由上题的结果可得：

$$
\int_ {k _ {1}} f (z) d z = \lim _ {r \rightarrow + \infty} \int_ {k _ {1}} f (z) d z = 0.
$$

即对任何 $r > r_0$ ，有：

$$
\int_ {k _ {\mathrm{r}}} f (z) d z = 0.
$$

5. 计算积分：

$$
\int_ {1: z = 1 - 2} \frac {d z}{z ^ {4} - 1}.
$$

解法一（利用上题结果），显然 $f(z) = \frac{1}{z^4 - 1}$ 

在 $|z| > 1$ 内解析，且在圆 $k_{r}$ ： $\vert z\vert = r > 1$ 上有：

$$
\left| f (z) \right| = \frac {1}{\left| z ^ {4} - 1 \right|} \leqslant \frac {1}{\left| z ^ {4} \right| - 1} = \frac {1}{r ^ {4} - 1}.
$$

$$
\therefore 0 \leqslant M (r) \leqslant \frac {1}{r ^ {4} - 1}, 0 \leqslant \lim _ {r \rightarrow + \infty} r M (r) \leqslant \lim _ {r \rightarrow + \infty} \frac {r}{r ^ {4} - 1} = 0.
$$

利用第4题的结果，即得，

$$
\int_ {| z | = 2} \frac {d z}{z ^ {4} - 1} = 0.
$$

解法二（利用多连通区域的柯西定理和柯西公式），方程 $z^4 - 1 = 0$ 的根为 $z_1 = 1, z_2 = i, z_3 = -1, z_4 = -i$ .

如图3.3，取r使分别作出的互不相交的小圆 $k_{n}$ ： $|z-z_{n}|=r$ $(n=1,2,3,4)$ ，都包含在 $|z|=2$ 内。
显然， $f(z)=\frac{1}{z^{4}-1}$ 在由 $|z|=2$ 和 $k_{n}(n=1,2,3,4)$ 为边界的闭区域上解析，故得：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/7657bea242568433db20a4df922d3acc8b56585c666427e1a05e099bfc8abcb1.jpg)



图3.3


$$
\int_ {| z | = 2} \frac {d z}{z ^ {4} - 1} = \sum_ {n = 1} ^ {4} \int_ {k _ {n}} \frac {d z}{z ^ {4} - 1}. \tag {1}
$$

因为 $\frac{1}{(z - z_2)(z - z_3)(z - z_4)}$ 在闭圆盘 $k_{1}:|z - z_{1}|\leqslant r$ 上解析，故由柯西公式，得：

$$
\begin{array}{r l} \int_ {k _ {1}} \frac {d z}{z ^ {4} - 1} & = \int_ {k _ {1}} \frac {1}{\frac {(z - z _ {2}) (z - z _ {3}) (z - z _ {4})}{z - z _ {1}}} d z \\ & = \frac {2 \pi i}{(z _ {1} - z _ {2}) (z _ {1} - z _ {3}) (z _ {1} - z _ {4})} \\ & = \frac {2 \pi i}{(1 - i) (1 + 1) (1 + i)} = \frac {\pi i}{2}. \end{array}
$$

同样求得：

$$
\begin{array}{l} \int_ {k _ {2}} \frac {d z}{z ^ {4} - 1} = - \frac {\pi}{2}, \\ \int_ {k _ {3}} \frac {d z}{z ^ {4} - 1} = - \frac {\pi i}{2}. \end{array}
$$

代入（1）式，得：

$$
\int_ {| z | = 2} \frac {d z}{z ^ {4} - 1} = 0.
$$

6. 设 $f(z)$ 及 $g(z)$ 在单连通区域 $D$ 内解析， $\alpha$ 及 $\beta$ 是 $D$ 内两点，证明：

$$
\int_ {a} ^ {\beta} f (z) g ^ {\prime} (z) d z = f (z) g (z) \Bigg | _ {a} ^ {\beta} - \int_ {a} ^ {\beta} f ^ {\prime} (z) g (z) d z
$$

（分部积分公式），在这里从 $\alpha$ 到 $\beta$ 的积分是沿 $D$ 内连接 $\alpha$ 及 $\beta$ 的一条简单曲线取的。

证：∵ $f(z)$ 及 $g(z)$ 在单连通区域 D 内解析，
∴ $f(z) \cdot g(z)$ 和 $[f(z) \cdot g(z)]'$ 也都在单连通域 D 内解析，且有：

$$
[ f (z) \cdot g (z) ] ^ {\prime} = f ^ {\prime} (z) \cdot g (z) + f (z) \cdot g ^ {\prime} (z).
$$

根据用原函数求解析函数的积分公式和积分的性质，得：

所以

$$
\begin{array}{r l} & \int_ {a} ^ {\beta} f ^ {\prime} (z) \cdot g (z) d z + \int_ {a} ^ {\beta} f (z) \cdot g ^ {\prime} (z) d z \\ & = \int_ {a} ^ {\beta} [ f (z) \cdot g (z) ] ^ {\prime} d z = f (z) \cdot g (z) \Bigg | _ {a} ^ {\beta} \\ & \int_ {a} ^ {\beta} f (z) \cdot g ^ {\prime} (z) d z = f (z) \cdot g (z) \Bigg | _ {a} ^ {\beta} - \\ & - \int_ {a} ^ {\beta} f ^ {\prime} (z) \cdot g (z) d z. \end{array}
$$

## 7. 计算积分

(1) $I = \int_{C} \frac{dz}{\sqrt{z}}$ ; (2) $I = \int_{C} \ln z dz$ . 

在这里用 C 表示单位圆（按反时针方向从 1 到 1 取积分），而波积函数分别取为按下列条件决定的解析分枝：

(1) $\sqrt{1} = 1$ 及 $\sqrt{1} = -1$ :

(2) $\ln 1 = 0$ 及 $\ln 1 = 2\pi i$ .

解：（1）按条件 $\sqrt{1} = 1$ 及所规定的积分路线，取如下的解析分枝：

$$
\sqrt {z} = \sqrt {| z |} e ^ {i \frac {\pi r}{2} z} \text {其中} 0 \leqslant \arg z <   2 \pi .
$$

在单位圆上，令 $z = e^{i\theta}, 0 \leqslant 0 \leqslant 2\pi.$ 

于是 $I = \int_{C}\frac{dz}{\sqrt{z}} = \int_{C}\frac{dz}{e^{i\frac{x}{2}}} = \int_{0}^{2\pi}\frac{i e^{1\theta}}{e^{i\frac{\theta}{2}}} d\theta$ 

$$
= \int_ {0} ^ {2 \pi} i e ^ {i \frac {\theta}{2}} d \theta = 2 e ^ {i \frac {\theta}{2}} \Big | _ {0} ^ {2 \pi} = - 4.
$$

按条件 $\sqrt{1} = -1$ 及所规定的积分路线，取如下的解析分枝：

$\sqrt{z} = \sqrt{|z|} e^{i\frac{\arctan z + 2\pi}{2}}$ 其中 $0 \leqslant \arg z < 2\pi$ .

在单位圆上，令 $z = e^{i\theta}, 0 \leqslant \theta \leqslant 2\pi$ 

于是 $I = \int_{\mathbb{C}}\frac{dz}{\sqrt{z}} = \int_{\mathbb{C}}\frac{dz}{e^{i\frac{\pi r g z + 2\pi}{2}}} = \int_0^{2\pi}\frac{i e^{i\theta}}{e^{i\frac{\theta + 2\pi}{2}}} d\theta$ 

$$
= \int_ {0} ^ {2 \pi} i e ^ {i \frac {\theta - 2 \pi}{2}} d \theta = - \int_ {0} ^ {2 \pi} i e ^ {i \frac {\theta}{2}} d \theta = 4.
$$

（2）按条件 $\ln 1 = 0$ 及所规定的积分路线，取如下的解析分枝：

$$
\ln z = \ln | z | + i a r g z
$$

$$
0 \leqslant \arg z <   2 \pi
$$

在单位圆上，令 $z = e^{i\theta}, 0 \leqslant \theta \leqslant 2\pi$ 。

于是 $1 = \int_{c} \ln z dz = \int_{0}^{2\pi} (i\theta) ie^{i\theta} d\theta = -\int_{0}^{2\pi} \theta e^{i\theta} d\theta$ $= e^{i\theta} (i\theta - 1) \bigg|_{0}^{2\pi} = 2\pi i.$ 

按条件 $\ln1=2\pi i$ 及所规定的积分路线，取如下的解析分枝：

$\ln z = \ln |z| + i\arg z + 2\pi i,$ 其中 $0 \leqslant \arg z < 2\pi.$ 

在单位圆上，令 $z = e^{i\theta}, 0 \leqslant \theta \leqslant 2\pi.$ 

于是 $\mathrm{I} = \int_{\mathbf{c}}\ln zdz = \int_{0}^{2\pi}(i\theta +2\pi i)ie^{1\theta}d\theta$ $= \int_{0}^{2\pi}(-\theta e^{i\theta} - 2\pi e^{i\theta})d\theta$ $= [e^{i\theta}(i\theta -1) + 2\pi ie^{i\theta}]_0^{2\pi} = 2\pi i.$ 

8. 如果积分路线不经过点 $\pm i$ ，那么 $i$ 

$$
\int_ {0} ^ {1} \frac {d z}{1 + z ^ {2}} = \frac {\pi}{4} + k \pi \quad (k = 0, \pm 1, \pm 2, \dots).
$$

证：设积分路线是依正方向环绕点 $i$ 而不环绕点 $-i$ ，绕行一次的简单闭曲线 $C_1$ ，则：

$$
\int_ {C _ {1}} \frac {d z}{1 + z ^ {2}} = \pi .
$$

设积分路线是依正方向环绕点-i而不环绕i，绕行一次的简单闭曲线 $C_{2}$ ，则：

$$
\int_ {c _ {2}} \frac {d z}{1 + z ^ {2}} = - \pi .
$$

设积分路线是依正方向同时环绕点i和点-i一次的简单闭曲线 $C_{3}$ ，则：

$$
\int_ {c _ {3}} \frac {d z}{1 + z ^ {2}} = 0.
$$

因此，如积分路线环绕点i或点-i依正方向或负方向绕行k次时，积分值应为 $\pm k\pi$ 。而积分路线同时环绕点i和点-i时，不论绕行多少次，积分值总为零。

设积分路线是连接0及1但不通过也不环绕±i简单的曲线γ，则：

$$
\int_ {\gamma} \frac {d z}{1 + z ^ {2}} = \int_ {0} ^ {1} \frac {d z}{1 + z ^ {2}} = \operatorname{arctg} z \left| _ {0} ^ {1} = \frac {\pi}{4}. \right.
$$

设积分路线是连接0及1但不通过±i的简单曲线Γ，则Γ可看做是绕行 $C_{1}$ 这样的曲线 $k_{1}$ 次，绕行 $C_{2}$ 这样的曲线 $k_{2}$ 次，绕行 $C_{3}$ 这样的曲线 $k_{3}$ 次，然后再沿γ这样的曲线进行的路线，因此：

$$
\begin{array}{r l} {\int_ {r} \frac {d z}{1 + z ^ {2}}} & {= \int_ {c _ {1}} \frac {d z}{1 + z ^ {2}} + \int_ {c _ {2}} \frac {d z}{1 + z ^ {2}} +} \\ & {(^ {k} _ {1} \text {次}) \qquad (^ {k} _ {2} \text {次})} \\ & {+ \int_ {c _ {3}} \frac {d z}{1 + z ^ {2}} + \int_ {\gamma} \frac {d z}{1 + z ^ {2}}} \\ & {(^ {k} _ {3} \text {次})} \\ & {= \frac {\pi}{4} + k \pi (k = 0, \pm 1, \pm 2, \dots).} \end{array}
$$

9. 证明：

(1) $\left|\int_{\mathbb{C}} (x^2 + iy^2) dz\right| \leqslant 2, C$ 为联- $i$ 到 $i$ 的线段，

(2) $\left|\int_{c}(x^{2}+iy^{2})dy\right| \leqslant \pi, C$ 为右半单位圆 $|z|=1,$ Rez≥0;

(3) $\left|\int_{c}\frac{dz}{z^2}\right| \leqslant 2, C$ 为联 $i$ 到 $i + 1$ 的线段.

证：(1) 在 C 上，z = iy， - 1 ≤ y ≤ 1，即 |y| ≤ 1，
dz = idy。于是有：

$$
\begin{array}{r l} \left| \int_ {c} (x ^ {2} + i y ^ {2}) d z \right| & = \left| \int_ {- 1} ^ {1} i y ^ {2} i d y \right| \leqslant \int_ {- 1} ^ {1} | y | ^ {2} d y \\ & \leqslant \int_ {- 1} ^ {1} d y = 2. \end{array}
$$

(2) 在 $C$ 上，令 $z = e^{i\theta}$ ， $-\frac{\pi}{2} \leqslant \theta \leqslant \frac{\pi}{2}$ ，则

$x = \cos \theta, y = \sin \theta, dy = \cos \theta d\theta.$ 于是有：

$$
\begin{array}{l} \left| \int_ {c} (x ^ {2} + i y ^ {2}) d y \right| = \left| \int_ {\frac {- \pi}{2}} ^ {\frac {\pi}{2}} (\cos^ {2} \theta + i \sin^ {2} \theta) \cos \theta d \theta \right. \\ \leqslant \int_ {\frac {- \pi}{2}} ^ {\frac {\pi}{2}} | \cos^ {2} \theta + i \sin^ {2} \theta | | \cos \theta | d \theta \end{array}
$$

$$
\leqslant \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \sqrt {\cos^ {4} \theta + \sin^ {4} \theta} d \theta
$$

$$
\leqslant \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \sqrt {\cos^ {4} \theta + 2 \sin^ {2} \theta \cos^ {2} \theta + \sin^ {4} \theta} d \theta
$$

$$
= \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} (\cos^ {2} \theta + \sin^ {2} \theta) d \theta = \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} d \theta = \pi .
$$

(3) 在 $C$ 上，令 $z = x + i, \quad 0 \leqslant x \leqslant 1$ ，则 $dz = dx$ 。于是有：

$$
\begin{array}{r l} \left| \int_ {z} \frac {d z}{z ^ {2}} \right| & = \left| \int_ {0} ^ {1} \frac {d x}{(x + i) ^ {2}} \right| \leqslant \int_ {- 1} ^ {1} \frac {d x}{| x + i | ^ {2}} \\ & = \int_ {0} ^ {1} \frac {d x}{1 + x ^ {2}} = \frac {\pi}{2} <   2. \end{array}
$$

10. 设 $f(z)$ 在原点的邻域内连续。那么

$$
\lim _ {r \rightarrow 0} \int_ {0} ^ {2 \pi} f (r e ^ {1 \theta}) d \theta = 2 \pi f (0).
$$

证：因 $f(z)$ 在原点的邻域内连续，故对任给的 $\varepsilon > 0$ ，存在 $\delta > 0$ ，使当 $|z| < \delta$ 时，有：

$$
\left| f (z) - f (0) \right| <   \varepsilon .
$$

今取 $r < \delta, z = re^{1\theta}$ ，则由 $|z| = |re^{1\theta}| = r < \delta$ ，可得：

$$
\begin{array}{l} \left| \int_ {0} ^ {2 \pi} f (r e ^ {i \theta}) d \theta - 2 \pi f (0) \right| \leqslant \int_ {0} ^ {2 \pi} \left| f (r e ^ {i \theta}) - f (0) \right| d \theta \\ <   \epsilon \int_ {0} ^ {2 \pi} d \theta = 2 \pi \varepsilon . \end{array}
$$

由于 $\pmb{e}$ 是任意小的正数，故有：

$$
\lim _ {r \rightarrow 0} \int_ {0} ^ {2 \pi} f (r e ^ {1 \theta}) d \theta = 2 \pi f (0).
$$

11. 计算积分

(1) $\int_{|z| = 1}\frac{e^Z}{z} dz,$ (2) $\int_{|z| = 2}\frac{dz}{z^2 + 2};$ 

(3) $\int_{|z|=1} - \frac{dz}{z^2 + 2},$ (4) $\int_{|z|=1} \frac{zdz}{(2z+1)(z-2)}$ 

解：(1)由柯西公式，得：

$$
\int_ {| z | = 1} \frac {e ^ {z}}{z} d z = \int_ {| z | = 1} \frac {e ^ {z}}{z - 0} d z = \left. 2 \pi i e ^ {z} \right| _ {z = 0} = 2 \pi i.
$$

(2) 函数 $\frac{1}{z^2 + 2}$ 在 $z = \pm \sqrt{2} i$ 处不解析，如图3.4，在 $|z| = 2$ 的内区域分别以 $\pm \sqrt{2} i$ 为心作两个圆 $c_1$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/46ac6d73d2d899d342205418f148b2b77c8aa93f2d2cbcb3e3014366343193d8.jpg)


$c_{2}$ , 那么函数 $\frac{1}{z^{2} + 2}$ 在由 $|z| = 2$ , $c_{1}$ 和 $c_{2}$ 所围成的闭区域上解析, 根据关于多连通区域的柯西定理, 得:

$$
\int_ {| z | - 2} \frac {d z}{z ^ {2} + 2} = \int_ {C _ {1}} \frac {d z}{z ^ {2} + 2} + \int_ {C _ {2}} \frac {d z}{z ^ {2} + 2}\tag{★}
$$

又由柯西公式，得：

$$
\int_ {c _ {1}} \frac {d z}{z ^ {2} + 2} = \int_ {c _ {1}} \frac {\overline {{z + \sqrt {2 i}}} d z}{z - \sqrt {2 i}} = \left. \frac {2 \pi i}{z + \sqrt {2 i}} \right| _ {z = \sqrt {2 i}}
$$

$$
= \frac {\pi}{\sqrt {2}}.
$$

同理可得： $\int_{c_2}\frac{dz}{z^2 + 2} = -\frac{\pi}{\sqrt{2}}.$ 

故由（ $\bullet$ ）式，得：

$$
\int_ {| z | = 2} \frac {d z}{z ^ {2} + 2} = 0.
$$

(3) 因 $\frac{1}{z^{2}+2}$ 在 $|z|\leqslant1$ 上解析，故由柯西定理，得： $\int_{|z|=1}\frac{dz}{z^{2}+2}=0.$ 

(1) 山柯西公式，得：

$$
\begin{array}{r l} \int_ {| z | = 1} \frac {z d z}{(2 z + 1) (z - 2)} & = \int_ {| z | = 1} \frac {\frac {z}{2 (z - 2)}}{z - \left(- \frac {1}{2}\right)} d z \\ & = 2 \pi i \frac {z}{2 (z - 2)} \Bigg \| _ {z = - \frac {1}{2}} = \frac {1}{5} \pi i. \end{array}
$$

12. 证明：

$$
\left(\frac {z ^ {n}}{n !}\right) ^ {2} = \frac {1}{2 \pi i} \int_ {\mathrm{c}} \frac {z ^ {n} e ^ {z \xi}}{n ! \zeta^ {n}} \frac {d \zeta}{\zeta}.
$$

在这里 $C$ 是围绕原点的一条简单闭曲线

证：若令 $f(\zeta) = \frac{z^n}{n!} e^{z\zeta}$ ，则 $f(\zeta)$ 在 $\zeta$ 平面上解析，由解析函数的高阶导数公式，对于 $z = 0$ ，有：

$$
f ^ {(n)} (0) = \frac {n !}{2 \pi i} \int_ {\mathbf {c}} \frac {z ^ {n}}{n !} e ^ {z \xi} \frac {d \xi}{\xi^ {n + 1}}
$$

即

$$
f ^ {(n)} (0) = \frac {n !}{2 \pi i} \int_ {\mathrm{c}} \frac {z ^ {n} e ^ {z \xi}}{n ! \zeta^ {n}} \frac {d \zeta}{\zeta}\tag{1}
$$

这里 C 是一条绕原点的简单闭曲线。

由设 $f^{(n)}(\zeta) = \frac{z^n}{n!} z^n e^{z\zeta}$ ，故又有：

$$
f ^ {(n)} (0) = \frac {\left(z ^ {n}\right) ^ {2}}{n !}
$$

从而由（1）和（2），得：

$$
\left(\frac {z ^ {n}}{n !}\right) ^ {2} = \frac {1}{2 \pi i} \int_ {\mathrm{C}} \frac {z ^ {n} e ^ {z ^ {n} \xi} d \xi}{n ! \xi^ {n} \xi}.
$$

13. 设 $f(z) = \int_{|\zeta| = 3} \frac{3\zeta^2 + 7\zeta + 1}{\zeta - z} - d\zeta$ . 求 $f'(1 + i)$ .

解：设 $g(z) = 3z^2 + 7z + 1$ ，显然它在整个平面上解析，从而由柯西公式得：

$$
\begin{array}{l} g (z) = \frac {1}{2 \pi i} \int_ {| \xi | = 3} \frac {3 \xi^ {2} + 7 \xi + 1}{\xi - z} d \xi = \frac {1}{2 \pi i} f (z). \\ \therefore \quad \underbrace {f (z) = 2 \pi i g (z)} _ {f ^ {\prime} (z) = 2 \pi i g ^ {\prime} (z)}. \end{array}
$$

而 $g^{\prime}(1 + i) = 6(1 + i) + 7 = 13 + 6i,$ $\therefore f^{\prime}(1 + i) = 2\pi i(13 + 6i) = 2\pi (-6 + 13i).$ 

14. 通过计算 $\int_{|z| = 1}\left(z + \frac{1}{z}\right)^n\frac{dz}{z},$ 

证明 $\int_{0}^{2\pi}\cos^{n}\theta d\theta=\left\{\begin{aligned}&2\pi\frac{1\cdot3\cdot5\cdots(2k-1)}{2\cdot4\cdot6\cdots(2k)} 当 n=2k 时,\\ &0\end{aligned}\right.$ 当 $n=2k+1 时.$ 

证：设 $z = e^{i\theta}$ $(0\leqslant \theta \leqslant 2\pi)$ ，则：

$$
\begin{array}{r l} \int_ {| z | = 1} \left(z + \frac {1}{z}\right) ^ {n} \frac {d z}{z} & = \int_ {0} ^ {2 \pi} (e ^ {i \theta} + e ^ {- i \theta}) ^ {n} i d \theta \\ & = 2 ^ {\pi} i \int_ {0} ^ {2 \pi} \cos^ {n} \theta d \theta \end{array} \tag {1}
$$

又由解析函数的高阶导数公式，得：

$$
\begin{array}{r l} \int_ {| z | = 1} \left(z + \frac {1}{z}\right) ^ {n} \frac {d z}{z} & = \int_ {| z | = 1} \frac {(z ^ {2} + 1) ^ {n}}{z ^ {n + 1}} d z \\ & = \frac {2 \pi i}{n !} \left[ (z ^ {2} + 1) ^ {n} \right] _ {z = 0} ^ {(n)} \end{array} \tag {2}
$$

由（1）和（2），得：

$$
\int_ {0} ^ {2 \pi} \cos^ {n} \theta d \theta = \frac {2 \pi}{2 ^ {n} \cdot n !} [ (z ^ {2} + 1) ^ {n} ] _ {z = 0} ^ {(n)}\tag{3}
$$

记 $f(z) = (1 + z^2)^n$ ，需要计算

$$
f ^ {(n)} (0) = [ (z ^ {2} + 1) ^ {n} ] _ {z = 0} ^ {(n)}
$$

因为.

$$
\begin{array}{r l} & {f (z) = \left\{ \begin{array}{l l} & z ^ {2 n} + c _ {n} ^ {1} z ^ {2 n - 2} + \dots + c _ {n} ^ {k} z ^ {n} + c _ {n} ^ {k - 1} z ^ {n - 2} + \dots + \\ & + c _ {n} ^ {n}; \end{array} \right. \quad \text {当} n = 2 k;} \\ & {\qquad z ^ {2 n} + c _ {n} ^ {1} z ^ {2 n - 2} + \dots + c _ {n} ^ {\frac {n - 1}{2}} z ^ {n + 1} + c _ {n} ^ {\frac {n + 1}{2}} z ^ {n - 1}} \\ & {\qquad + \dots + c _ {n} ^ {n}; \quad \text {当} n = 2 k + 1} \end{array}
$$

（此处 $k$ 为自然数）。它的展式的各项在 $z = 0$ 处的 $n$ 阶导数除了：

$$
\left(c _ {n} ^ {k} z ^ {n}\right) _ {z = 0} ^ {(*)} = \frac {n (n - 1) \cdots (n - k + 1)}{k !} \cdot n!
$$

外，均等于零，所以有：

$$
f ^ {(n)} (0) = \left\{ \begin{array}{c c} \frac {2 k (2 k - 1) \cdots (k + 1)}{k !} & n!, n = 2 k; \\ 0, & n = 2 k + 1. \end{array} \right.
$$

把 $f^{(n)}(0)$ 代入（3），则当n=2k时，得：

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \cos^ {n} \theta d \theta & = \frac {2 \pi}{2 ^ {n} \cdot n !} \frac {2 k (2 k - 1) \cdots (k + 1)}{k !} (n)! \\ & = 2 \pi \cdot \frac {(2 k) !}{2 ^ {n k} (k !) ^ {2}} = 2 \pi \cdot \frac {1 \cdot 3 \cdot 5 \cdots (2 k - 1)}{2 \cdot 4 \cdot 6 \cdots (2 k)} \end{array}
$$

而当 $n = 2k + 1$ 时，得： $\int_0^{2\pi}\cos^n\theta d\theta = 0.$ 

15. 如果在 $|z| < 1$ 内， $f(z)$ 解析，并且 $|f(z)| \leqslant \frac{1}{1 - |z|}$ 证明： $f^{(n)}(0) \leqslant (n + 1)! \left(1 + \frac{1}{n}\right)^n < e(n + 1)!$ （ $n = 1, 2, \cdots$ ).

证：由于 $f(z)$ 在 $|z| < 1$ 内解析，取积分路线 $C$ ；

$|z|=\frac{n}{n+1}$ ，则由解析函数的高阶导数公式，得：

$$
f ^ {(n)} (0) = \frac {n !}{2 \pi i} \int_ {\mathbb {C}} \frac {f (z)}{z ^ {n + 1}} d z
$$

从而由条件 $|f(z)| \leqslant \frac{1}{1 - |z|}$ ，并利用积分基本性质（5），得：

$$
\begin{array}{r l} & {\left| f ^ {(n)} (0) \right| = \frac {n !}{2 \pi i} \int_ {C} \frac {f (z)}{z ^ {n + 1}} d z} \\ & {\leqslant \frac {n !}{2 \pi} \cdot \frac {1}{1 - \frac {n}{n + 1}} \cdot \left(\frac {n + 1}{n}\right) ^ {n + 1} \cdot 2 \pi \cdot \frac {n}{n + 1}} \\ & {= (n + 1)! \frac {(n + 1) ^ {n}}{n ^ {n}} = (n + 1)! \left(1 + \frac {1}{n}\right) ^ {n}} \\ & {<   e (n + 1)! \quad (n = 1, 2, \dots).} \end{array}
$$

16. 证明：设 $\varphi(\zeta)$ 在一条简单曲线 $C$ 上连续，这里 $C$ 不一定是闭的，那么在不含 $C$ 上的点的任何区域 $D$ 内，函数

$$
\phi (z) = \frac {1}{2 \pi i} \int_ {\mathbb {C}} \frac {\varphi (\xi)}{\xi - z} d \xi
$$

解析，并且有任意阶导数：

$$
\Phi^ {(n)} (z) = \frac {n !}{2 \pi i} \int_ {\mathrm{C}} \frac {\varphi (\zeta)}{(\zeta - z) ^ {n + 1}} d \zeta \quad (n = 1, 2, \dots).
$$

确定 $\Phi(z)$ 的积分称为柯西型积分，在这里即使 $C$ 是闭的，沿 $C$ 的积分也不一定是按反时针方向取的。

证：用数学归纳法，证明

(1) 当 $n = 1$ 时， $\Phi'(z) = \frac{1}{2\pi i} \int_{C} \frac{\varphi(\zeta)}{(\zeta - z^2)} d\zeta$ .

设 z 是 D 内任意取定的一点， $z + h$ 表示 D 内另一点，依定义，就是要证明：

$$
\lim _ {h \rightarrow 0} \frac {\Phi (z + h) - \Phi (z)}{h} = \frac {1}{2 \pi i} \int_ {C} \frac {\varphi (\zeta)}{(\zeta - z) ^ {2}} d \zeta .
$$

取差的绝对值：

$$
\begin{array}{l} \left| \frac {\Phi (z + h) - \Phi (z)}{h} - \frac {1}{2 \pi i} \int_ {C} \frac {\varphi (\zeta)}{(\zeta - z) ^ {2}} d \zeta \right| \\ = \left| \frac {1}{2 \pi i} \int_ {C} \frac {\varphi (\zeta) d \zeta}{(\zeta - z - h) (\zeta - z)} - \frac {1}{2 \pi i} \int_ {C} \frac {\varphi (\zeta)}{(\zeta - z) ^ {2}} d \zeta \right| \\ = \left| \frac {1}{2 \pi i} \int_ {C} \frac {h \varphi (\zeta) d \zeta}{(\zeta - z - h) (\zeta - z) ^ {2}} \right| \quad (1) \end{array}
$$

$\because \varphi (\zeta)$ 在 $C$ 上连续， $\therefore |\varphi (\zeta)| < M,$ 用 $2d(d > 0)$ 表示曲线 $C$ 到点 $z$ 的距离（就是 $C$ 上所有的点与点 $z$ 的距离的最小值），于是对于 $C$ 上的任意一点 $\zeta$ ，只要取 $\zeta +h$ ，使 $|h| < d$ 就有 $|\zeta - z| > d$ ， $|\zeta - z - h| > d$ ，于是有：

$$
\left| \frac {1}{2 \pi i} \int_ {C} \frac {h \varphi (\xi) d \xi}{(\xi - z - h) (\xi - z) ^ {2}} \right| \leqslant \begin{array}{l l} | h | & M l \\ 2 n & d ^ {3} \end{array}\tag{2}
$$

其中 l 为曲线 C 的长度。

从而(2)式的右边随 $h \to 0$ 而趋于零，于是(1)式右边的积分也随 $h$ 一起趋于零。故当 $n = 1$ 时，结论成立。从而 $\Phi(z)$ 在 $D$ 内解析。

(2) 假设 $n = k$ 时，有：

$$
\phi^ {(k)} (z) = \frac {k !}{2 \pi i} \int_ {C} \frac {\varphi (\zeta)}{(\zeta - z) ^ {k + 1}} d \zeta .
$$

证明 $n = K + 1$ 时，有：

$$
\Phi^ {(k + 1)} (z) = \frac {(k + 1) !}{2 \pi i} \int_ {C} \frac {\varphi (\xi)}{(\xi - z) ^ {k + 2}} d \xi .
$$

也就是要证明：

$$
\begin{array}{r l} & {\underset {h \to 0} {\lim} \frac {\Phi^ {(k)} (z + h) - \Phi^ {(k)} (z)}{h} = \frac {(k + 1) !}{2 \pi i} \int_ {C} \frac {\varphi (\xi)}{(\xi - z) ^ {k + 2}} d \xi} \\ & {\quad \because \Phi^ {(k)} (z + h) - \Phi^ {(k)} (z)} \\ & {\quad = \frac {k !}{2 \pi i} \int_ {C} \varphi (\xi) \left[ \frac {1}{(\xi - z - h) ^ {k + 1}} - \frac {1}{(\xi - z) ^ {k + 1}} \right] d \xi} \\ & {\quad = \frac {k !}{2 \pi i} \int_ {C} \varphi (\xi) h \cdot \frac {1}{(\xi - z - h) ^ {k + 1} (\xi - z) ^ {k + 1}} \cdot} \\ & {\quad \cdot [ (\xi - z) ^ {k} + (\xi - z) ^ {k - 1} (\xi - z - h) +} \\ & {\quad + \dots + (\xi - z - h) ^ {k} ] d \xi} \\ & {\therefore \left| \frac {\Phi^ {(k)} (z + h) - \Phi^ {(k)} (z)}{h} - \frac {(K + 1) !}{2 \pi i} \int_ {C} \frac {\varphi (\xi) d \xi}{(\xi - z) ^ {k + 2}} \right|} \end{array}
$$

$$
\begin{array}{r l} & = \left| \frac {k !}{2 \pi i} \int_ {\mathbb {C}} \varphi (\xi) \left[ \frac {1}{(\xi - z) ^ {k + 1}} \frac {1}{(\xi - z - h) ^ {k + 1}} \cdot [ (\xi - z) ^ {k} + \right. \right. \\ & \left. + (\xi - z) ^ {k - 1} (\xi - z - h) + \dots + (\xi - z - h) ^ {k} ] - \frac {k + 1}{(\xi - z) ^ {k + 2}} \right] d \xi \Bigg | \\ & \quad = \left| \frac {k !}{2 \pi i} \int_ {\mathbb {C}} \varphi (\xi) \frac {1}{(\xi - z) ^ {k + 2} (\xi - z - h) ^ {k + 1}} \cdot \right. \\ & \quad \cdot [ (\xi - z) ^ {k + 1} + (\xi - z) ^ {k} (\xi - z - h) + \dots + \\ & \quad + (\xi - z) (\xi - z - h) ^ {k} - (k + 1) (\xi - z - h) ^ {k + 1} ] d \xi \Bigg | (3) \end{array}
$$

估计（3）式右端中被积函数的值。首先，和 $n = 1$ 时一样，有 $|\varphi(\zeta)| < M, |\zeta - z| > d, |\zeta - z - h| > d$ 。其次，以原点为心作一个包含积分路线 $C$ 及点 $z, z + h$ 的圆盘 $|z| \leqslant R$ ，则有 $|\zeta - z| \leqslant 2R, |\zeta - z - h| \leqslant 2R$ 。

再把分子中的 $-(k + 1) \cdot (\zeta - z - h)^{k + 1}$ 拆成 $k + 1$ 个 $-( \zeta - z - h)^{k + 1}$ 配到前面的 $k + 1$ 项上去，从而估计分子的值：

$$
\begin{array}{r l} & {\left| \left[ (\zeta - z) ^ {k + 1} - (\zeta - z - h) ^ {k + 1} \right] + \left[ (\zeta - z) ^ {k} (\zeta - z - h) \right. \right.} \\ & {\qquad \left. - (\zeta - z - h) ^ {k + 1} \right] + \dots + \left[ (\zeta - z) (\zeta - z - h) ^ {k} \right.} \\ & {\qquad \left. - (\zeta - z - h) ^ {k + 1} \right] |} \\ & {\qquad = | h | \left| \left[ (\zeta - z) ^ {k} + (\zeta - z) ^ {k - 1} (\zeta - z - h) + \dots + \right. \right.} \\ & {\qquad \left. + (\zeta - z - h) ^ {k} \right] + (\zeta - z - h) \left[ (\zeta - z) ^ {k - 1} + (\zeta - z) ^ {k - 2}. \right.} \\ & {\qquad \cdot (\zeta - z - h) + \dots + (\zeta - z - h) ^ {k - 1} ] + \dots + (\zeta - z - h) ^ {k} |} \\ & {\left. \zeta | h | [ (k + 1) + k + \dots + 1 ] (2 R) ^ {k} = | h | \frac {(k + 1) (k + 2)}{2} (2 R) ^ {k} \right.} \end{array}
$$

因此，（3）式右端中被积函数的绝对值不超过

$$
M \cdot | h | \cdot \frac {(k + 1) (k + 2) (2 R) ^ {k}}{2 d ^ {2 k + 3}}.
$$

从而（3）式右端不超过

$\frac{k!}{2\pi} \cdot M \cdot |h|l \cdot \frac{(k+1)(k+2)(2R)^{k}}{2 \cdot d^{2k+8}}$ 显然，它

随 $h \to 0$ 而趋于零。从而得：

$$
\lim _ {h \rightarrow 0} \frac {\Phi^ {(k)} (z + h) - \Phi^ {(k)} (z)}{h}
$$

$= \frac{(k + 1)!}{2\pi i}\int_{C} \frac{\varphi(\zeta)}{(\zeta - z)^{\frac{1}{n + 2}}} d\zeta.$ 这就是所要证明的.

因此，有：

$$
\Phi^ {(n)} (z) = \frac {n !}{2 \pi i} \int_ {\mathbb {C}} \frac {\varphi (\xi)}{(\xi - z) ^ {n + 1}} d \xi \quad (n = 1, 2, \dots).
$$

17. 如果 $f(z)$ 在 $\left|z - z_0\right| > r_0$ 内解析，并且 $\lim_{z \to \infty} z f(z) = A$ ，那么对任何正数 $r > r_0$ ，

$$
\frac {1}{2 \pi i} \int_ {k _ {\mathrm{r}}} f (z) d z = A,
$$

$2\pi i \int R_{r} = r,$ 在这里 $kr$ 是园 $|z - z_0| = r$ ，积分是按反时针方向取的。

证：利用 $\int_{k_r^2}\frac{dz}{z - z_0} = 2\pi i$ ，得：

$$
\begin{array}{r l} & \frac {1}{2 \pi i} \int_ {k _ {\mathrm{r}}} f (z) d z - A = \frac {1}{2 \pi i} \int_ {k _ {\mathrm{r}}} \left[ f (z) - \frac {A}{z - z _ {0}} \right] d z \\ & = \frac {1}{2 \pi i} \int_ {k _ {\mathrm{r}}} \left[ \frac {z f (z) - A - z _ {0} f (z)}{z - z _ {0}} \right] d z \end{array}
$$

由

$\lim_{z \to \infty} zf(z) = A$ 得 $\lim_{z \to \infty} f(z) = 0$ ，从而得：

$$
\lim _ {z \rightarrow \infty} [ z f (z) - A - z _ {0} f (z) ] = 0.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/e9445a4e69ae9d4ccbdb2639b8cd3aa76991be4a96fb114532825f1b593d2cd9.jpg)


因此，对任给的 $\varepsilon > 0$ ，存在 $R > r_0 + |z_0|$ ，使当 $|z| > R$ 时，有：

$$
\left| z f (z) - A - \dot {z} _ {0} f (z) \right| <   \varepsilon .
$$

于是，当 $r' > |z_0| + R$ 即当 $r' > r_0 + 2|z_0|$ 时，有：

$$
\left| \frac {1}{2 \pi i} \int_ {k _ {r}} f (z) d z - A \right|
$$

$$
\begin{array}{r l} & = \left| \frac {1}{2 \pi i} \int_ {\mathbf {k}, ^ {\prime}} \left(\frac {z f (z) - A - z _ {0} f (z)}{z - z _ {0}}\right) d z \right| \\ & <   \frac {1}{2 \pi} \cdot \frac {\varepsilon}{r ^ {\prime}} \cdot 2 \pi r ^ {\prime} = \varepsilon \end{array}
$$

故 $\lim_{r' \to +\infty} \frac{1}{2\pi i} \int k_r, f(z) dz = A.$ 

任意取定 r 使 $r > r_{0}$ ，则按多连通区域的柯西定理，有：

$$
\frac {1}{2 \pi i} \int_ {\mathbf {k} _ {r ^ {\prime}}} f (z) d z = \int_ {\mathbf {k} _ {r ^ {\prime}}} f (z) d z.
$$

令 $r'\rightarrow+\infty$ ，两边取极限，得：

$$
\frac {1}{2 \pi i} \int k _ {r ^ {\prime}} f (z) d z = \lim _ {r ^ {\prime} \rightarrow + \infty} \int k _ {r ^ {\prime}} f (z) d z = A.
$$

18. 如果函数 $f(z)$ 在简单闭曲线 $C$ 的外区域 $D$ 内及 $C$ 上每一点解析，且

$\lim_{z \to \infty} f(z) = a$ ，那么

$\frac{1}{2\pi i}\int_{C} \frac{f(\zeta)}{\zeta - z} d\zeta = \left\{ \begin{array}{l} -f(z) + a \text{(当} z \in D \text{时)}, \\ a \quad (\text{当} z \in C \text{的内区域时}) \end{array} \right.$ 

这里沿 $C$ 的积分是按反时针方向取的。

证：对于任意取定的 $z \in D$ ，取充分大的正数 $R_0$ ，作圆周 $K_{R_0}$ ： $|z| = R_0$ ，包含曲线 $C$ 及点 $z$ ，如图3.6，则依假设条件知 $f(z)$ 在 $C$ 与 $K_{R_0}$ 所围的多连通区域 $G$ 内及其边界上解析，根据柯西公式，得：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/1447470d31ffd4b4e501d3963cddc1bde4e652cc58c26774e564d6aa0f4c48ef.jpg)


$$
f (z) = \frac {1}{2 \pi i} \int_ {\mathbb {C} ^ {-}} \frac {f (\xi)}{\xi - z} d \xi + \frac {1}{2 \pi i} \int_ {K _ {R _ {0}}} \frac {f (\xi)}{\xi - z} d q
$$

$$
\therefore \quad \frac {1}{2 \pi i} \int_ {\mathbb {C} ^ {+}} \frac {f (\zeta)}{\zeta - z} d \zeta = - f (z) + \frac {1}{2 \pi i} \int_ {K _ {R _ {0}}} \left| \frac {f (\zeta)}{\zeta - z} \right| d \zeta \tag {1}
$$

设 $F(\xi) = \frac{f(\xi)}{\xi - z}$ , 则 $F(\xi)$ . 在 $|\xi| \geqslant R_0$ 上解析,

$$
\because \lim _ {z \rightarrow \infty} f (z) = a, \quad \therefore \lim _ {\zeta \rightarrow \infty} F (\zeta) = \lim _ {\zeta \rightarrow \infty} \frac {f (\zeta)}{1 - \left(\frac {\xi}{\zeta}\right)} = a
$$

故根据第17题证得的结果，对任何 $R \geqslant R_0$ ，有：

$\frac{1}{2\pi i}\int_{K_R}F(\zeta)d\zeta = a,$ 其中 $K_{Ri}\mid \zeta \mid = R$ 

再由柯西定理有

$\int_{K_{R_0}} F(\zeta) d\zeta = \int_{K_R} F(\zeta) d\zeta.$ 因此，由（1）

式得： $\frac{1}{2\pi i}\int_{C}\frac{f(\zeta)}{\zeta - z} d\zeta = -f(z) + a.$ 

又若 $z \in C$ 的内区域，则 $\frac{f(\xi)}{\xi - z}$ 在 $\overline{G}$ 上解析，从而根据多连

通区域的柯西定理，有：

$$
\frac {1}{2 \pi i} \int_ {\mathrm{C}} \frac {f (\zeta)}{\zeta - z} d \zeta = \frac {1}{2 \pi i} \int_ {K _ {\mathrm{R} _ {0}}} \frac {f (\zeta)}{\zeta - z} d \zeta = a\tag{2}
$$

由（1）和（2）即得求证的结果。

## 第四章 级数

1. 设已给复数序列 $\{z_{n}\}$ ，如果 $\lim_{n\to +\infty}z_n = \zeta$ ，其中 $\zeta$ 是一有限复数，那么 $\lim_{n\to +\infty}\frac{z_1 + z_2 + \cdots + z_n}{n} = \zeta$ 。

证法一：任给 $\varepsilon > 0$ 。因 $\lim_{n \to +\infty} z_n = \zeta$ ，故存在正整数 $N_1 = N_1(\varepsilon)$ ，使当 $n \geqslant N_1$ 时，有 $|z_n - \zeta| < \frac{\varepsilon}{2}$ ，从而

$$
\left| \frac {z _ {1} + z _ {2} + \cdots + z _ {n}}{n} - \zeta \right| =
$$

$$
\begin{array}{l} = \left| \frac {(z _ {1} - \xi) + \cdots + (z _ {N _ {1}} - \xi)}{n} + \frac {(z _ {N _ {1} + 1} - \xi) + \cdots + (z _ {n} - \xi)}{n} \right| \\ \leqslant \frac {| z _ {1} - \xi | + \cdots + | z _ {N _ {1}} - \xi |}{n} + \frac {| z _ {N _ {1} + 1} - \xi | + \cdots + | z _ {n} - \xi |}{n} \\ \leqslant \frac {| z _ {1} - \xi | + \cdots + | z _ {N _ {1}} - \xi |}{n} + \frac {n - N _ {1}}{n} \cdot \frac {\varepsilon}{2} \end{array}
$$

$\leqslant\frac{|z_{1}-\xi|+\cdots+|z_{N_{1}}-\xi|}{n}+\frac{\varepsilon}{2}$ ，对上述的 $\varepsilon>0$ ，总可找到 $N \geqslant N_{1}$ ，使当 $n \geqslant N$ 时， $\frac{|z_{1}-\xi|+\cdots+|z_{N_{1}}-\xi|}{n}<\frac{\varepsilon}{2}$ 由此可知，当 $n \geqslant N$ 时，就有

$$
\left| \frac {z _ {1} + z _ {2} + \cdots + z _ {N _ {1}} + z _ {N _ {1} + 1} + \cdots + z _ {n}}{n} - \xi \right| <   \varepsilon
$$

∴ $\lim_{n\to+\infty}\frac{z_{1}+z_{2}+\cdots+z_{n}}{n}=\zeta$ 

证法二：设 $z_{n}=x_{n}+iy_{n}\quad(n=1,2,\cdots)$ ， $\zeta=x+iy$ $\because\lim_{n\to+\infty}z_{n}=\zeta,\therefore\lim_{n\to+\infty}x_{n}=x,\lim_{n\to+\infty}y_{n}=y,$ 于是有（参

见吉林大学编《数学分析》中册 p. 16):

$$
\begin{array}{r l}\lim _ {n \rightarrow + \infty} \frac {x _ {1} + x _ {2} + \cdots + x _ {n}}{n}&= x,\\\lim _ {n \rightarrow + \infty} \frac {y _ {1} + y _ {2} + \cdots + y _ {n}}{n}&= y.\end{array}
$$

$$
\begin{array}{r l} {\text {从而}} & {\underset {n \to + \infty} {\lim} \frac {z _ {1} + z _ {2} + \cdots + z _ {n}}{n}} \\ & {= \underset {n \to + \infty} {\lim} \frac {(x _ {1} + i y _ {1}) + (x _ {2} + i y _ {2}) + \cdots + (x _ {n} + i y _ {n})}{n}} \\ & {= \underset {n \to + \infty} {\lim} \frac {x _ {1} + x _ {2} + \cdots + x _ {n}}{n} + i \underset {n \to + \infty} {\lim} \frac {y _ {1} + y _ {2} + \cdots + y _ {n}}{n}} \\ & {= x + i y = \xi_ {\circ}} \end{array}
$$

2. 证明任何有界的复数序列一定有一个收敛的子序列。

$$
z _ {n} = x _ {n} + i y _ {n}, \quad | z _ {n} | \leqslant M (n = 1, 2, \dots)
$$

因 $|x_{n}|$ 及 $|y_{n}|\leqslant|z_{n}|\leqslant M$ ，故 $\{x_{n}\}$ 和 $\{y_{n}\}$ 都有界。根据关于实数列的致密性定理，可知 $\{x_{n}\}$ 有收敛于某一常数a的子序列 $\{x_{n_{k}}\}$ ，相应地，在 $z_{n_{k}}=x_{n_{k}}+iy_{n_{k}}(k-1,2,\cdots)$ 中 $\{y_{n_{k}}\}$ 仍有界，因而 $\{y_{n_{k}}\}$ 也有一收敛于某一常数b的子序列 $\{y_{n_{k_{1}}}\}$ ，又在 $z_{n_{k_{j}}}=x_{n_{k_{j}}}+iy_{n_{k_{j}}}(j=1,2,\cdots)$ 中，$\{x_{n_{k_{1}}}\}$ 仍收敛于 a，因此所设序列有一收敛于 $a+ib$ 的子序列 $\{z_{n_{k_{1}}}\}$ 。

3. 如果复数项级数 $\sum_{n=1}^{+\infty} z_n'$ (1) 及 $\sum_{n=1}^{+\infty} z_n^p$ (2) 绝对收敛，并且它的和分别是 $\sigma'$ 及 $\sigma''$ ，那么级数

$$
\sum_ {n = 1} ^ {+ \infty} (z _ {1} ^ {\prime} z _ {n} ^ {\prime \prime} + z _ {2} ^ {\prime} z _ {n - 1} ^ {\prime \prime} + \dots + z _ {n} ^ {\prime} z _ {1} ^ {\prime \prime})\tag{3}
$$

也绝对收敛，并且它的和是 $\sigma^{\prime} \cdot \sigma^{\prime \prime}$ 

证：作级数（1）和（2）的所有各项中各取一项的乘积，如：

$$
z _ {1} ^ {\prime} z _ {1} ^ {\prime \prime}, z _ {1} ^ {\prime} z _ {2} ^ {\prime \prime}, z _ {2} ^ {\prime} z _ {1} ^ {\prime \prime}, z _ {1} ^ {\prime} z _ {8} ^ {\prime \prime}, z _ {2} ^ {\prime} z _ {2} ^ {\prime \prime}, \dots ,
$$

$z_{h}^{\prime}z_{s}^{\prime\prime},\cdots$ ，设按某种次序排列 $z_{k}^{\prime}z_{s}^{\prime\prime}(k,s=1,2\cdots)$ 所成
的一个数列为： $w_{1},w_{2},\cdots,w_{n},\cdots$ ，其中 $w_{k}=z_{n}^{\prime}\cdot z_{m}^{\prime\prime}$ 考虑级数 $\left|w_{1}\right|+\left|w_{2}\right|+\cdots+\left|w_{n}\right|+\cdots,$ 

设 $s_n^*$ 为它的部分和： $S_n^* = \sum_{k=1}^{n} |w_k| = \sum_{k=1}^{n} |z_n'_{k} z_m''_k|$ 

记 $v = \max(n_{1}, m_{1}, n_{2}, m_{2}, \cdots, n_{n}, m_{n})$ .

$$
\sigma_ {v} ^ {*} = \left| z _ {1} ^ {\prime} \right| + \left| z _ {2} ^ {\prime} \right| + \dots + \left| z _ {p} ^ {\prime} \right|,
$$

$$
\sigma_ {y} ^ {\text { 令   命 }} = \left| z _ {1} ^ {\prime \prime} \right| + \left| z _ {2} ^ {\prime \prime} \right| + \dots + \left| z _ {y} ^ {\prime \prime} \right|.
$$

因 $\sum_{n=1}^{+\infty} z_n'$ 和 $\sum_{n=1}^{+\infty} z_n''$ 绝对收敛，所以 $\sigma_{\nu}^{*}$ 和 $\sigma_{\nu}^{**}$ 均为有界，

而

$$
\begin{array}{r l} s _ {n} ^ {*} & = \left| z _ {n} ^ {\prime} \right. _ {1} z _ {m} ^ {\prime \prime} | + \left| z _ {n} ^ {\prime} \right. _ {2} z _ {m} ^ {\prime \prime} | + \dots + \left| z _ {n} ^ {\prime} \right. _ {n} z _ {m} ^ {\prime \prime} | \\ & \leqslant (| z _ {1} ^ {\prime} | + | z _ {2} ^ {\prime} | + \dots + | z _ {v} ^ {\prime} |) \cdot \\ & \cdot (| z _ {1} ^ {\prime \prime} | + | z _ {2} ^ {\prime \prime} | + \dots + | z _ {v} ^ {\prime \prime} |) = \sigma_ {y} ^ {*} \sigma_ {v} ^ {* *} \end{array}
$$

由此可知 $s_{n}^{*}$ 也为有界，所以级数 $\sum_{n=1}^{\infty} w_{n}$ 也绝对收敛，从而由 $z_{k}^{\prime} z_{s}^{\prime\prime} (k, s = 1, 2 \cdots)$ ，按照任何方式排列所构成的级数当然也包括级数(3)都绝对收敛，并且都收敛于同一和数。

为了要证明级数（3）的和为 $\sigma^{\prime}\sigma^{\prime\prime}$ ，考虑由正方形法排列所构成的级数，并加括号如下：

$$
\begin{array}{l} z _ {1} ^ {\prime} z _ {1} ^ {\prime \prime} + (z _ {1} ^ {\prime} z _ {2} ^ {\prime \prime} + z _ {2} ^ {\prime} z _ {2} ^ {\prime \prime} + z _ {2} ^ {\prime} z _ {1} ^ {\prime \prime}) + \\ + (z _ {1} ^ {\prime} z _ {3} ^ {\prime \prime} + z _ {2} ^ {\prime} z _ {3} ^ {\prime \prime} + z _ {3} ^ {\prime} z _ {3} ^ {\prime \prime} + z _ {3} ^ {\prime} z _ {2} ^ {\prime \prime} + z _ {3} ^ {\prime} z _ {1} ^ {\prime \prime}) + \dots , \end{array} \tag {4}
$$

若记级数（1）与（2）的部分和为 $\sigma_{n}^{\prime}$ ，和 $\sigma_{n}^{\prime \prime}$ ，级数（4）的部分和为 $A_{n}$ ，则有 $A_{n} = \sigma_{n}^{\prime} \sigma_{n}^{\prime \prime}$ ，于是

$$
\lim _ {n \rightarrow \infty} A _ {n} = \lim _ {n \rightarrow \infty} \left(\sigma_ {n} ^ {\prime} \sigma_ {n} ^ {\prime \prime}\right) = \lim _ {n \rightarrow \infty} \sigma_ {n} ^ {\prime} \cdot \lim _ {n \rightarrow \infty} \sigma_ {n} ^ {\prime \prime} = \sigma^ {\prime} \sigma^ {\prime \prime}.
$$

由以上讨论可知级数（3）的和是 $\sigma^{\prime} \cdot \sigma_{\mathrm{p}}^{\prime \prime}$ 。

4. 试证明：

$1^{0}$ 。设复平面点集 $E$ 表示区域、闭区域或简单曲线。

设 $f_{n}(z)$ 在集 $E$ 上连续 $(n = 1,2,\dots)$ ，并且级数 $\sum_{n=1}^{\infty} f_{n}(z)$ 

在 $E$ 上一致收敛于 $f(z)$ ，那末 $f(z)$ 在 $E$ 上连续。

$2^{\circ}$ 设 $f_{n}(z)$ 在简单曲线 $C$ 上连续 $(n = 1,2,\dots)$ ，并且级数 $\sum_{n=1}^{\infty} f_{n}(z)$ 在 $C$ 上一致收敛于 $f(z)$ ，那末

$$
\sum_ {n = 1} ^ {+ \infty} \int_ {C} f _ {n} (z) d z = \int_ {C} f (z) d z.
$$

证： $1^{0}$ 任意取定 $z_{0} \in E$ ，记 $S_{n}(z) = \sum_{k=1}^{\infty} f_{k}(z)$ ，由于 $\sum_{n=1}^{\infty} f_{n}(z)$ 在 $E$ 上一致收敛于 $f(z)$ ，故对于任给 $\varepsilon > 0$ 可以找到一个与 $z$ 无关的正整数 $N = N(\varepsilon)$ ，当 $n \geqslant N(\varepsilon)$ ， $z \in E$ 时，有 $|f(z) - S_{n}(z)| < \frac{\varepsilon}{3}$ ，对于这个确定的 $N$ ， $S_{N}(z) = \sum_{k=1}^{N} f_{k}(z)$ 是有限多个在点 $z_{0}$ 处连续函数之和，因而它在 $z_{0}$ 处也连续，所以对上述 $\varepsilon > 0$ ，必有 $\delta > 0$ ，使当 $|z - z_{0}| < \delta$ 时，不等式 $|S_{N}(z) - S_{N}(z_{0})| < \frac{\varepsilon}{3}$ (2) 恒成立。

由（1）和（2）可知，当 $|z - z_0| < \delta$ 时，

$$
\begin{array}{l} \left| f (z) - f \left(z _ {0}\right) \right| \leqslant \left| f (z) - S _ {N} (z) \right| + \left| S _ {N} (z) - S _ {N} \left(z _ {0}\right) \right| + \\ + \left| S _ {N} \left(z _ {0}\right) - f \left(z _ {0}\right) \right| > \frac {\varepsilon}{3} + \frac {\varepsilon}{3} + \frac {\varepsilon}{3} = \varepsilon . \end{array}
$$

所以 $f(z)$ 在 $z_0$ 连续，由于 $z_0$ 是 $E$ 上任意一点，所以 $f(z)$ 在 $E$ 上连续。

$2^{0}$ 。记 $S_{n}(z) = \sum_{k=1}^{n} f_{k}(z)$ ，由于 $\sum_{n=1}^{\infty} f_{n}(z)$ 在 $C$ 上一致收敛于 $f(z)$ ，所以任给 $\varepsilon > 0$ ，必有 $N = N(\varepsilon)$ ，使当 $n \geqslant N$ ， $z \in C$ 时， $|f(z) - S_{n}(z)| < \varepsilon$ ，从而

$$
\begin{array}{r l} & {\left| \int_ {c} f (z) d z - \int_ {c} S _ {n} (z) d z \right| =} \\ & {\quad = \left| \int_ {c} [ f (z) - S _ {n} (z) ] d z \right| \leqslant \varepsilon \cdot L,} \end{array}
$$

其中 $L$ 为曲线 $C$ 的长度，于是有。

$$
\begin{array}{r l}&{\int_ {c} f (z) d z = \lim _ {n \rightarrow \infty} \int_ {C} S _ {n} (z) d z = \lim _ {n \rightarrow \infty} \left\{\int_ {C} \left(\sum_ {k = 1} ^ {n} f _ {k} (z)\right) d z \right\}}\\&{\qquad = \lim _ {n \rightarrow \infty} \left[ \sum_ {k = 1} ^ {n} \int_ {C} f _ {s} (z) d z \right] = \sum_ {n = 1} ^ {\infty} \int_ {C} f _ {n} (z) d z.}\end{array}
$$

5. 试求下列幂级数的收敛半径：

(1) $\sum_{n=0}^{\infty} q^{n/2} z^n$ , 其中 $|q| < 1$ .

解： $\because J=\lim_{n\to\infty}|q|^{n}=0,\therefore R=+\infty$ (2) $\sum_{n=1}^{\infty}z^{n!}$ 

解：级数的系数 $a_{k}=\left\{\begin{aligned}&1,& 当 k=n!\\ &0,& 当 k=n!\end{aligned}\right.$ $(k=1,2,\cdots)$ 

$$
\therefore I = \lim _ {n \rightarrow \infty} \sqrt [ n ]{\left| a _ {n} \right|} = 1, \quad \therefore R = 1. - -
$$

(3) $\sum_{n=0}^{\infty} n^{p} z^{n}$ , 其中 $p$ 是一正整数;

解： $\because l = \lim_{n\to \infty}\sqrt[n]{n^p} = \lim_{n\to \infty}(n^p)^{\frac{1}{n}} = \lim_{n\to \infty}(n^{\frac{1}{n}})^p = 1$ 

∴ R = 1. 

(4) $\sum_{n=1}^{\infty}\left[3+(-1)^{n}\right]^{n}z^{n}$ ; 

解： $\because l = \lim_{n\to \infty}\sqrt[n]{[3 + (-1)^{n}]^{n}} = \lim_{n\to \infty}[3 + (-1)^{n}] = 4$ $\therefore R = \frac{1}{4}.$ 

(5) $\sum_{n=1}^{\infty} \frac{n!}{n^n} z^n$ , 

解： $\because l = \lim_{n\to \infty}\frac{(n + 1)!}{(n + 1)^{n + 1}} = \lim_{n\to \infty}\frac{n^n}{(n + 1)^n} = \frac{1}{e}$ 

$$
\therefore R = e,
$$

(6) $1 + \frac{ab}{c} z + \frac{a(a + 1)b(b + 1)}{2!c(c + 1)} z^2 +\dots +$ $+ \frac{a(a + 1)\cdots(a + n - 1)b(b + 1)\cdots(b + n - 1)}{n!c(c + 1)\cdots(c + n - 1)} z^n +\dots$ 

其中 $a, b, c$ 是复数，但 $c$ 不是零或负整数。

解：∵ $I=\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|=\lim_{n\to\infty}\frac{(a+n)(b+n)}{(n+1)(c+n)}=$ $=\lim_{n\to\infty}\frac{(1+\frac{a}{n})}{(1+\frac{1}{n})}\frac{(1+\frac{b}{n})}{(1+\frac{c}{n})}=1,\quad\therefore R=1.$ 

6. 设在 $|z| < R$ 内解析的函数 $f(z)$ 有泰勒展式： $\pmb{y}(z) = a_0 + a_1 z + a_2 z^2 + \dots + a_n z^n + \dots.$ 

试证：（1）令 $M(r) = \max |f(re^{1\theta})|$ （ $0 \leqslant \theta \leqslant 2\pi$ ），我们有：

$\left|a_{n}\right|\leqslant\frac{M(r)}{r^{n}}$ （柯西不等式），

在这里 $n = 0, 1, 2, \cdots, 0 < r < R$ .

(2) 由 (1) 证明刘维尔定理。

(3) 当 $0 \leqslant r < R$ 时，

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (r e ^ {1 \theta}) | ^ {2} d \theta = \sum_ {n = 0} ^ {\infty} | a _ {n} | ^ {2} r ^ {2 n}.
$$

证：（1）∵ $a_{n}=\frac{1}{2\pi i}\int_{c}\frac{f(\zeta)}{\zeta^{n+1}}d\zeta,\quad n=0,\quad1,\quad2,\quad\cdots$ 其中 $C_{1}|z|=r<R$ ，在 C 上， $\left|f(re^{i\theta})\right|\leqslant M(r)$ ，
于是有：

$$
\left| a _ {n} \right| = \left| \frac {1}{2 \pi i} \int_ {c} \frac {f (\zeta)}{\zeta^ {n + 1}} d \zeta \right| \leqslant \frac {M (r)}{2 \pi r ^ {n + 1}} \cdot 2 \pi r = \frac {M (r)}{r ^ {n}},
$$

（2）证法一（利用（1）中柯西不等式）.

设 $f(z)$ 在 $z$ 平面上解析，则泰勒展式

$$
f (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots
$$

对于 z 平面上每一点 z 都成立，又因为 $f(z)$ 有界，所以存在常数 M > 0，使 $|f(z)| \leqslant M$ ，于是由（1）中的柯西不等式，得 $|a_{n}| \leqslant \frac{M}{R^{n}}$ $(n = 0, 1, 2\cdots)$ 

因为R可以任意大，故当 $n \geqslant 1$ 时，令 $R \to +\infty$ ，对上式两边取极限，即有 $|a_n| \leqslant 0$ ，所以 $a_n = 0$ ，从而 $f(z) = a_0'$ ，即 $f(z)$ 为常数。

证法二：在 $z$ 平面任取 $z_{1}, z_{2}$ ，作以原点为心以大于 $|z_{1}|$ 与 $|z_{2}|$ 的 $R$ 为半径的圆 $C$ ，则由柯西公式可得：

$$
\begin{array}{r l} \left| f (z _ {1}) - f (z _ {2}) \right| & = \left| \frac {1}{2 \pi i} \int_ {\mathrm{c}} \frac {f (z)}{z - z _ {1}} d z - \frac {1}{2 \pi i} \int_ {\mathrm{c}} \frac {f (z)}{z - z _ {2}} d z \right| \\ & = \left| \frac {1}{2 \pi i} \int_ {\mathrm{c}} \frac {z _ {1} - z _ {2}}{(z - z _ {1}) (z - z _ {2})} f (z) d z \right| \leqslant \\ & \leqslant \frac {| z _ {1} - z _ {2} | M R}{(R - | z _ {1} |) (R - | z _ {2} |)} \end{array}
$$

右方随 $R \to \infty$ 而趋于零，故 $f(z_{1}) = f(z_{2})$ ，由 $z_{1}, z_{2}$ 的任意性，可知 $f(z)$ 为常数。

（3）在圆盘 $|z| < R$ 内作圆 $C: z = r e^{1\theta}$ ，其中 $0 \leqslant \theta \leqslant 2\pi, 0 < r < R$ ，于是

$$
\begin{array}{l} f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} = \sum_ {n = 0} ^ {\infty} a _ {n} r ^ {n} e ^ {i n \theta} \\ \overline {{f (z)}} = \sum_ {m = 0} ^ {\infty} \overline {{a _ {m}}} \quad \overline {{z ^ {m}}} = \sum_ {m = 0} ^ {\infty} \overline {{a}} _ {m} r ^ {m} e ^ {- i m \theta} \\ \left| f (z) \right| ^ {2} = f (z) \overline {{f (z)}} = \sum_ {n = 0} ^ {\infty} a _ {n} r ^ {n} e ^ {i n \theta} \sum_ {n = 0} ^ {\infty} \overline {{a _ {m}}} r ^ {m} e ^ {- i m \theta}. \end{array} \tag {1}
$$

因为（1）（2）两式右端的级数都绝对一致收敛，故可按任意规则相乘，乘积级数在 $0 \leqslant \theta \leqslant 2\pi$ 上一致收敛，故可在此区间上逐项积分。注意到对应于 $m \neq n$ 的各项积分都等于零，故有

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \left| f (r e ^ {1 \theta}) \right| ^ {2} d \theta = \frac {1}{2 \pi} \sum_ {n = 0} ^ {\infty} a _ {n} \overline {{a _ {n}}} r ^ {2 n} \int_ {0} ^ {2 \pi} d \theta
$$

$$
= \sum_ {n = 0} ^ {\infty} \left| a _ {n} \right| ^ {2} r ^ {2 n}.
$$

7. 证明：如果 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在 $|z| \leqslant r$ 上绝对一致收敛， $g(z) = \sum_{n=0}^{\infty} b_n z^n$ 在 $|z| < \rho$ 内收敛，其中 $0 < r$ 及 $\rho < +\infty$ ，那么在 $|z| < \rho r$ 内，

$$
\sum_ {n = 0} ^ {\infty} a _ {n} b _ {n} z ^ {n} = \frac {1}{2 \pi i} \int_ {| \zeta | = r} f (\zeta) g \left(\frac {z}{\zeta}\right) \frac {d \zeta}{\zeta}.
$$

证：由条件可知， $\sum_{n = 0}a_n\zeta^n$ 在 $|\xi | = r$ 上绝对一致收敛，又当 $|z| < \rho r$ 时。在 $|\xi | = r$ 上， $\left|\frac{z}{\xi}\right| < \rho .$ 

故对于满足上条件的确定的 $z$ ， $g\left(\frac{z}{\zeta}\right) = \sum_{k=0}^{\infty} b_k\left(\frac{z}{\zeta}\right)^k$ 

在 $|\zeta| = r$ 上绝对一致收敛，故以上两级数的乘积在 $|\zeta| = r$ 上可逐项积分，又注意到 $n \neq k$ 时，对应的各项积分都等于零，则有：

$$
\begin{array}{l} \frac {1}{2 \pi i} \int_ {| \zeta | = r} f (\zeta) g \left(\frac {z}{\xi}\right) \frac {d \zeta}{\xi} \\ = \frac {1}{2 \pi i} \int_ {| \zeta | = r} \sum_ {n = 0} ^ {\infty} a _ {n} \zeta^ {n} \sum_ {k = 0} ^ {\infty} b _ {k} \left(\frac {z}{\xi}\right) ^ {k} \frac {d \zeta}{\xi} \\ = \frac {1}{2 \pi i} \int_ {| \zeta | = r} \sum_ {n = 0} ^ {\infty} \sum_ {k = 0} ^ {\infty} a _ {n} \zeta^ {n} b _ {1} \frac {z ^ {k}}{\xi^ {k}} \frac {d \zeta}{\xi} \end{array}
$$

$$
\begin{array}{l} = \frac {1}{2 \pi i} \sum_ {n = 0} ^ {\infty} \sum_ {k = 0} ^ {\infty} a _ {n} b _ {k} z ^ {k} \int_ {| \zeta | = r} \zeta^ {n - k - 1} d \zeta \\ = \sum_ {n = 0} ^ {\infty} a _ {n} b _ {n} z ^ {n}. \end{array}
$$

即在 $|z| < \rho r$ 内，有

$$
\sum_ {n = 0} ^ {\infty} a _ {n} b _ {n} z ^ {n} = \frac {1}{2 \pi i} \int_ {| \zeta | = 1} f (\zeta) g \binom{z}{\bar {\zeta}} d \zeta .
$$

8. 设 $z$ 是任一复数，证明 $\left|e^{z} - 1\right| \leqslant e^{|z|} - 1 \leqslant |z|e^{|z|}$ .

证：

$$
\begin{array}{l} \left| e ^ {z} - 1 \right| = \left| z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots \right| \\ \leqslant | z | + \frac {| z | ^ {2}}{2 !} + \frac {| z | ^ {3}}{3 !} + \dots \\ = \left(1 + | z | + \frac {| z | ^ {2}}{2 !} + \frac {| z | ^ {3}}{3 !} + \dots\right) - 1 \\ = e ^ {| z | - 1} \end{array}\tag{1}
$$

$$
\begin{array}{r l} e ^ {| z |} - 1 & = | z | + \frac {| z | ^ {2}}{2 !} + \frac {| z | ^ {8}}{3 !} + \dots \\ & = | z | \left(1 + \frac {| z |}{2 !} + \frac {| z | ^ {2}}{3 !} + \dots\right). \\ & \leqslant | z | \left(1 + | z | + \frac {| z | ^ {2}}{2 !} + \frac {| z | ^ {8}}{3 !} + \dots\right) \\ & = | z | e ^ {| z |} \end{array}\tag{2}
$$

由（1）和（2）即得： $\left|e^{z}-1\right|\leqslant e^{\left|z\right|}-1\leqslant\left|z\right|e^{\left|z\right|}$ 

9. 求下列解析函数或多值函数的解析分枝在 $z = 0$ 的泰勒展式：

(1) $\sin^2 z; \sqrt{2} e^2 \cos z; (3) \frac{1}{2} \left( L_n \frac{1}{1 - z} \right)^2;$ (4) $(2 - z)^4, (5) \operatorname{tg} z$ （计算到 $z^5$ 的系数）.

解：(1) $\sin^2 z = \frac{1 - \cos 2z}{2} = \frac{1}{2} - \frac{1}{2} \sum_{n=0}^{\infty} (-1)^n \frac{(2z)^{2n}}{(2n)!}$ 

$$
= \sum_ {n = 1} ^ {\infty} (- 1) ^ {n + 1} \frac {2 ^ {2 n - 1} z ^ {2 n}}{(2 n) !}, \quad (| z | <   \infty).
$$

$$
\begin{array}{r l} (2) e ^ {2} \cos z & = \frac {1}{2} [ e ^ {(1 + i) z} - e ^ {(1 - i) z} ] \\ & = \frac {1}{2} \left[ 1 + \frac {(1 + i) z}{1 !} + \frac {(1 + i) ^ {2} z ^ {2}}{2 !} + \dots + \right. \\ & \left. + \frac {(1 + i) ^ {n} z ^ {n}}{n !} + \dots \right] + \frac {1}{2} \left[ 1 + \frac {(1 - i) z}{1 !} + \right. \\ & \left. + \frac {(1 - i) ^ {2} z ^ {2}}{2 !} + \dots + \frac {(1 - i) ^ {n} z ^ {n}}{n !} + \dots \right] \\ & = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \frac {1}{n !} [ (1 + i) ^ {n} + (1 - i) ^ {n} ] z ^ {n} \end{array}
$$

$$
(| z | <   \infty) .
$$

（3）多值函数 $\ln \frac{1}{1 - z}$ 在 $z = 0$ 的邻域内可分出单值解析分枝，取当 $z = 0$ 时它的值为0的那个分枝，并且记作 $\ln \frac{1}{1 - z}$ ，则

$$
\begin{array}{l} \frac {1}{2} \left(\ln \frac {1}{1 - z}\right) ^ {2} = \frac {1}{2} [ \ln (1 - z) ] ^ {2} \\ = \frac {1}{2} \left(z + \frac {z ^ {2}}{2} + \dots + \frac {z ^ {n}}{n} + \dots\right) \cdot (z + \end{array}
$$

$$
\left. + \frac {z ^ {2}}{2} + \dots + \frac {z ^ {2}}{n} + \dots\right)
$$

$$
= \frac {1}{2} \sum_ {k = 2} ^ {\infty} \left(\sum_ {k = 1} ^ {n - 1} k (n - k)\right) z ^ {n}
$$

$$
= \sum_ {n = 2} ^ {\infty} \left[ \frac {1}{2} \sum_ {k = 1} ^ {n - 1} \frac {1}{n} \left(\frac {1}{k} + \frac {1}{n - k}\right) \right] z ^ {n}
$$

$$
= \sum_ {n = 2} ^ {\infty} \frac {1}{n} \left(\sum_ {k = 1} ^ {n - 1} \frac {1}{k}\right) z ^ {n}.
$$

$$
(| z | <   1)
$$

(4) 

$$
(2 - z) ^ {\frac {8}{4}} = 2 ^ {\frac {8}{4}} \left(1 - \frac {z}{2}\right) ^ {\frac {8}{4}}
$$

$$
\begin{array}{r l} & = 2 ^ {\frac {3}{4}} \left[ 1 + \frac {3}{4} \left(- \frac {z}{2}\right) + \frac {3}{4} \left(\frac {3}{4} - 1\right) \left(- \frac {z}{2}\right) ^ {2} + \right. \\ & \quad + \frac {3}{4} \left(\frac {3}{4} - 1\right) \left(\frac {3}{4} - 2\right) \left(- \frac {z}{2}\right) ^ {3} + \dots + \\ & \quad + \frac {3}{4} \left(\frac {3}{4} - 1\right) \left(\frac {3}{4} - 2\right) \left(\frac {3}{4} - 3\right) \dots \left(\frac {3}{4} - (n - 1)\right) \left(- \frac {z}{2}\right) ^ {n} + \dots ] \\ & = 2 ^ {\frac {3}{4}} \left[ 1 + \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \frac {3}{4} \left(\frac {3}{4} - 1\right) \left(\frac {3}{4} - 2\right) \dots \left(\frac {3}{4} - n + 1\right) z ^ {n} \right], \end{array}\tag{\((|z| < \dot{2})\}
$$

(5) 解法一:

$$
(\operatorname{tg} z) _ {z = 0} = 0,
$$

$$
a _ {0} = 0,
$$

$$
(\operatorname{tg} z) _ {z = 0} ^ {\prime} = 1,
$$

$$
a _ {1} = 1,
$$

$$
(\operatorname{tg} z) _ {z = 1} ^ {\mu} = 0,
$$

$$
a _ {2} = 0;
$$

$$
(\operatorname{tg} z) _ {z = 0} ^ {\text { 时 }} = 2,
$$

$$
a _ {3} = \frac {1}{3};
$$

$$
(\operatorname{tg} z) _ {z = 0} ^ {(4)} = 0,
$$

$$
a _ {4} = 0;
$$

$$
(\operatorname{tg} z) _ {z = 0} ^ {(5)} = 1 6,
$$

$$
a _ {5} = \frac {2}{1 5};
$$

$$
\therefore \quad \operatorname{tg} z = z + \frac {1}{3} z ^ {3} + \frac {2}{1 5} z ^ {5} + \dots \quad \left(| z | <   \frac {\pi}{2}\right)
$$

解法二： $\operatorname {tg}z = \frac{\sin z}{\cos z} = \frac{z - \frac{z^3}{3!} + \frac{z^5}{5!} - \cdots}{1 - \frac{z^2}{2!} + \frac{z^4}{4!} - \cdots}$ 

$$
= z + \frac {1}{3} z ^ {8} + \frac {2}{1 5} z ^ {6} + \dots
$$

10. 设 $f(z)$ 是一整函数，并且假定存在着一个正整数 $n$ ，以及两个正数 $R$ 及 $M$ ，使得当 $|z| \geqslant R$ 时， $|f(z)| \leqslant M |z|^n$ 。证明 $f(z)$ 是一个至多 $n$ 次的多项式或一常数。

证：∵ $f(z)$ 是整函数，

$$
\therefore f (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {k} z ^ {k} + \dots ,
$$

$$
(| z | <   + \infty).
$$

由假定，存在正整数 $n$ 和两个正数 $R$ 及 $M$ ，使当 $|z|\geqslant R$ 时， $|f(z)\leqslant M|z|^n$ 。

任取 $R_{1} \geqslant R$ ，作圆 $C R_{1}: |z| = R_{1}$ ，于是：

$$
\left| a _ {k} \right| = \left| \frac {1}{2 \pi i} \int_ {c _ {R _ {1}}} f (\zeta) d \zeta \right| \leqslant - \frac {1}{2 \pi} \frac {M \cdot R _ {1} ^ {n}}{R _ {1} ^ {k + 1}} \cdot 2 \pi R _ {1}
$$

$$
= M R _ {1} ^ {n - k}.
$$

当 $k > n$ 时，令 $R_{1} \to +\infty$ ，有 $\lim_{R_{1} \to \infty} M R_{1}^{n - R} = 0.$ 

从而 $a_{k}=0,\quad(k=n+1,\quad n+2,\quad\cdots)$ 。因此

$$
f (z) = a _ {0} + a _ {1} z + \dots + a _ {n} z ^ {n}.
$$

其中 $n$ 是一正整数，这就表明， $f(z)$ 是一个至多 $n$ 次的多项式或一常数。

11. 求下列解析函数或多值函数的解析分枝在指定区域内的罗朗展式：

(1) $\frac{e^z}{\bar{z}(z^2 + 1)}$ 在 $0 < |z| < 1$ 内；

(2) $\frac{1}{(z^6 - 1)(z - 3)}$ 在 $1 < |z| < 3$ 内；

(3) $\sin \frac{z}{z - 1}$ 在 $0 < |z - 1| < 1$ 内，

(4) $e^{\frac{z}{z + 2}}$ 在 $2 < |z| < +\infty$ 内；

(5) $\frac{1}{z^{\alpha}(1 + z)}$ 在 $0 < |z + 1| < 1$ 内，其中 $0 < \alpha < 1$ ,

(6) $\frac{Lnz}{z^2 - 1}$ 在 $0 < |z - 1| < 1$ 及 $0 < |z + 1|$ < 1 内.

解：（1）在 $0 < |z| < 1$ 内，

$$
\frac {e ^ {z}}{z (z ^ {2} + 1)} = \frac {1}{z} \left(\sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !}\right) \left(\sum_ {n = 0} ^ {\infty} (- 1) ^ {n} z ^ {2 n}\right)
$$

$$
= \frac {1}{z} \left(\sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !}\right) \left\{\sum_ {n = 0} ^ {\infty} (- 1) ^ {\frac {n}{2}} \left(\frac {1 + (- 1) ^ {n}}{2}\right) z ^ {n} \right\}
$$

$$
= \sum_ {n = 0} ^ {\infty} \left\{\sum_ {k = 0} ^ {n} (- 1) ^ {\frac {k}{2}} \left[ \begin{array}{c} 1 + (- 1) ^ {k} \\ 2 \end{array} \right] \begin{array}{c} 1 \\ (n - k)! \end{array} \right\} z ^ {n - 1}
$$

(2) 在 $1 < |z| < 3$ 内， $\frac{1}{(z^5 - 1)(z - 3)}$ 

$$
\begin{array}{r l} & = \frac {- 1}{3 z ^ {5}} \left(1 - \frac {1}{z ^ {5}}\right) \left(1 - \frac {z}{3}\right) \\ & = \frac {- 1}{3 z ^ {5}} \left(1 + \frac {1}{z ^ {5}} + \frac {1}{z ^ {1 0}} + \dots + \frac {1}{z ^ {\bar {6} n}} + \dots\right) \cdot \\ & \cdot \left(1 + \frac {z}{3} + \frac {z ^ {2}}{3 ^ {2}} + \dots + \frac {z ^ {n}}{3 ^ {n}} + \dots\right) \\ & = \frac {- 1}{3 z ^ {5}} \left(\dots + \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {6 1}} + \dots\right) \frac {1}{z ^ {\bar {6} n}} + \right. \\ & \quad + \frac {1}{3} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {6 1}} + \dots\right) \frac {1}{z ^ {\bar {6} n - 1}} + \\ & \quad + \frac {1}{3 ^ {2}} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {6 1}} + \dots\right) \frac {1}{z ^ {\bar {6} n - 2}} + \\ & \quad + \frac {1}{3 ^ {8}} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {6 1}} + \dots\right) \frac {1}{z ^ {\bar {6} n - 3}} + \\ & \quad + \frac {1}{3 ^ {4}} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {6 1}} + \dots\right) \frac {1}{z ^ {\bar {6} n - 4}} + \dots + \\ & \quad + \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {\bar {6} 1}} + \dots\right) \frac {1}{z ^ {\bar {6}}} + \\ & \quad + \frac {1}{3} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {\bar {6} 1}} + \dots\right) - \frac {1}{z ^ {\bar {6} - 1}} + \\ & \quad + \frac {1}{3 ^ {2}} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {\bar {6} 1}} + \dots\right) - \frac {1}{z ^ {\bar {6} - 2}} + \end{array}
$$

$$
\begin{array}{l} + \frac {1}{3 ^ {3}} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {5 1}} + \dots\right) \frac {1}{z ^ {5 - 3}} + \\ + \frac {1}{3 ^ {4}} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {5 1}} + \dots\right) \frac {1}{z ^ {5 - 4}} + \\ + \left(1 + \frac {1}{3 ^ {6}} + \dots + \frac {1}{3 ^ {6 1}} + \dots\right) + \\ + \frac {1}{3} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {5 1}} + \dots\right) z + \\ + \frac {1}{3 ^ {2}} \left(1 + \frac {1}{3 ^ {6}} + \dots + \frac {1}{3 ^ {5 1}} + \dots\right) z ^ {2} + \dots + \\ + \frac {1}{3 ^ {n}} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {5 1}} + \dots\right) z ^ {n} + \dots \\ = - \frac {- 1}{3 z ^ {5}} \left(1 + \frac {1}{3 ^ {5}} + \dots + \frac {1}{3 ^ {5 1}} + \dots\right). \\ \cdot \left[ \dots + \frac {1}{z ^ {5 n}} + \frac {1}{3} \cdot \frac {1}{z ^ {5 n - 1}} + \frac {1}{3 ^ {2}} \cdot \frac {1}{z ^ {5 n - 2}} + \right. \\ + \frac {1}{3 ^ {3}} \cdot \frac {1}{z ^ {5 n - 3}} + \frac {1}{3 ^ {4}} \cdot \frac {1}{z ^ {5 n - 4}} + \dots + \\ + \frac {1}{z ^ {5}} + \frac {1}{3} \cdot \frac {1}{z ^ {5 - 1}} + \frac {1}{3 ^ {2}} \cdot \frac {1}{z ^ {5 - 2}} + \frac {1}{3 ^ {3}} \cdot \frac {1}{z ^ {6 - 8}} \\ + \frac {1}{3 ^ {4}} \cdot \frac {1}{z ^ {5 - 4}} + 1 + \frac {z}{3} + \frac {z ^ {2}}{3 ^ {2}} + \dots + \frac {z ^ {n}}{3 ^ {n}} + \dots \\ = - \frac {8 1}{2 4 2 z ^ {4}} \left[ \dots + \left(\sum_ {\mathrm{k=0}} ^ {4} \frac {1}{3 ^ {\mathrm{k}}} * z ^ {\frac {1}{5 n - k}}\right) + \dots + \right. \\ + \left(\sum_ {\mathrm{k=0}} ^ {4} \frac {1}{3 ^ {\mathrm{k}}} * z ^ {\frac {1}{5 n - k}}\right) + \sum_ {\mathrm{n=0}} ^ {\infty} z ^ {\mathrm{n}} \\ = - \frac {8 1}{2 4 2 z ^ {5}} \left[ \sum_ {\mathrm{n=1}} ^ {\infty} \left(\sum_ {\mathrm{k=0}} ^ {4} z _ {\mathrm{k}} ^ {\prime} 1 * z _ {\mathrm{k}} ^ {\prime} z _ {\mathrm{k}} ^ {\prime}\right) + \sum_ {\mathrm{n=0}} ^ {\infty} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\prime} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\gamma} z _ {\mathrm{n}} ^ {\delta^ {- 2}}, \\ = - \frac {- 8 1}{2 4 2 z ^ {5}} \left[ \sum_ {\mathrm{n=1}} ^ {\infty} \left(\sum_ {\mathrm{k=0}} ^ {4} z _ {\mathrm{k}} ^ {\prime} 1 * z _ {\mathrm{k}} ^ {\prime} z _ {\mathrm{k}} ^ {\prime}\right) + \sum_ {\mathrm{n=0}} ^ {\infty} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2, n - k}}\right) ] \\ = - \frac {- 8 1}{2 4 2 z ^ {5}} \left[ \sum_ {\mathrm{n=1}} ^ {\infty} \left(\sum_ {\mathrm{k=0}} ^ {4} z _ {\mathrm{k}} ^ {\prime} 1 * z _ {\mathrm{k}} ^ {\prime} z _ {\mathrm{k}} ^ {\prime}\right) + \sum_ {\mathrm{n=0}} ^ {- 8} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2}, k} ^ {\gamma} z _ {\delta^ {- 2, n - k}}, \\ = - \frac {- 8 1}{2 4 2 z ^ {5}} [ - Z (\sum_ {\mathrm{n=1}}) ] (Z (\sum_ {\mathrm{k=0}}) ] (Z (\sum_ {\mathrm{k=0}}) ] (Z (\sum_ {\mathrm{k=0}}) ] (Z (\sum_ {\mathrm{k=0}}) ] (Z (\sum_ {\mathrm{k=0}}) ] (Z (\sum_ {\mathrm{k=0}}) ] (Z (\sum_ {\mathrm{k=0}}) ] (Z (\sum_ {\mathrm{k=0}}) ] (Z (\sum_ \bf r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f f r e f l u t h e r m a x i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i s t i o n d i S T M I N D A S E M O L I N D A S E M O L I N D A S E M O L I N D A S E M O L I N D A S E M O L I N D A S E M O L I N D A S E M O L I N D A S E M O L I N D A S E M O L I N D A S E M O L I N D A S E M O L I N D A S E M O L | I N D A S E M O L | I N D A S E M O L | I N D A S E M O L | I N D A S E M O L | I N D A S E M O L | I N D A S E M O L | I N D A S E M O L | I N D A S E M O L | I N D A S E M O L | I N D A S E M O L |
$$

$$
= - \frac {8 1}{2 4 2} \left(\sum_ {n = 0} ^ {\infty} \left(\sum_ {k = 0} ^ {4} \frac {1}{3 ^ {k}} - \frac {1}{z ^ {6 (n + 1)} - k}\right) + \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{3 ^ {n + 6}}\right).
$$

(3) 在 $0 < |z - 1| < 1$ 内

$$
\begin{array}{r l} \sin \frac {z}{z - 1} & = \sin \left(1 + \frac {1}{z - 1}\right) \\ & = \sin 1 \cdot \cos \frac {1}{z - 1} + \cos 1 \cdot \sin \frac {1}{z - 1} \\ & = \sum_ {n = 0} ^ {\infty} \left(\frac {(- 1) ^ {n} \sin 1}{(2 n) ! (z - 1) ^ {2 n}} + \frac {(- 1) ^ {n} \cos 1}{(2 n + 1) ! (z - 1) ^ {2 n + 1}}\right) \\ & = \sum_ {n = 0} ^ {\infty} \left((- 1) ^ {\frac {n}{2}} \frac {1 + (- 1) ^ {n}}{2} \sin 1 + \right. \\ & \left. + (- 1) ^ {\frac {n - 1}{2}} \frac {1 + (- 1) ^ {n - 2}}{2} \cos 1\right) \cdot \frac {1}{n ! (z - 1) ^ {n}}. \end{array}
$$

(4) 在 $\overline{0} < |z| < +\infty$ 内， $e^{\frac{1}{2} + \frac{1}{2}} = e^{1 + \frac{1}{2}} = e^{(\frac{1}{2} + \frac{2}{2})^{-1}}$ 

$$
= \sum_ {n = 0} ^ {\infty} \frac {1}{n !} \left(1 + \frac {2}{z}\right) ^ {- n},
$$

$$
\text { 而 } \left(1 + \frac {2}{z}\right) ^ {- n} = 1 - C _ {n} ^ {1} \frac {2}{z} + C _ {n + 1} ^ {2} \frac {2 ^ {2}}{z ^ {2}} +
$$

$$
+ \dots + (- 1) ^ {k} C _ {n + k} ^ {h} \frac {2 ^ {k}}{z ^ {k}} + \dots
$$

$$
\begin{array}{r l} \text {故} \sum_ {n = 0} ^ {\infty} \frac {1}{n !} \left(1 + \frac {2}{z}\right) ^ {- n} & = 1 + \frac {1}{1 !} - \frac {1}{1 !} \cdot \frac {2}{z} + \frac {1}{1 !} \cdot \frac {2 ^ {2}}{z ^ {2}} \\ & - \dots + (- 1) ^ {k} \frac {1}{1 !} \cdot \frac {2 ^ {k}}{z ^ {k}} + \dots + \end{array}
$$

$$
\begin{array}{l} + \frac {1}{2 !} - \frac {1}{2 !} C ^ {\frac {1}{2}} \frac {2}{z} + \frac {1}{2 !} C ^ {\frac {2}{3}} \frac {2 ^ {2}}{z ^ {2}} - \dots + (- 1) ^ {k} \frac {1}{2 !} C _ {k + 1} ^ {k} \frac {2 ^ {k}}{z ^ {k}} \\ + \dots + \frac {1}{3 !} - \frac {1}{3 !} C ^ {\frac {1}{3}} \frac {2}{z} + \frac {1}{3 !} C ^ {\frac {2}{4}} \frac {2 ^ {2}}{z ^ {2}} + \dots + (- 1) ^ {k} \frac {1}{3 !} C _ {k + 2} ^ {k} \frac {z ^ {k}}{2 ^ {k}} + \dots \\ + \frac {1}{n !} - \frac {1}{n !} C ^ {\frac {1}{n}} \frac {2}{z} + \frac {1}{n !} C ^ {\frac {2}{n + 1}} \frac {2 ^ {2}}{z ^ {2}} - \\ - \dots + (- 1) ^ {k} \frac {1}{n !} C _ {n + k - 1} ^ {k} \frac {2 ^ {k}}{z ^ {k}} + \dots \\ = 1 + \sum_ {k = 0} ^ {\infty} \left[ (- 1) ^ {k} 2 ^ {k} \left(\sum_ {n = 1} ^ {\infty} \frac {1}{n !} C _ {n + k - 1} ^ {k}\right) \right] \frac {1}{z ^ {k}}. \end{array}
$$

（5）多值函数 $z^{\alpha}$ 在 $|z + 1| < 1$ 的邻域内可分出解析分枝，取 $z = -1$ 时，它为 $e^{-a x_1}$ 的那一枝，并记为 $(z^{\alpha})_{0}$ ，则在 $0 < |z + 1| < 1$ 内 $(0 < a < 1)$ 有

$$
\begin{array}{r l} & {\frac {1}{(z ^ {a}) _ {0} (1 + z)} = \frac {(- 1) ^ {- a}}{z + 1} \cdot \frac {1}{[ 1 - (1 + z) ] ^ {a}}} \\ & {= \frac {e ^ {- a x i}}{z + 1} [ 1 - (1 + z) ] ^ {- a}} \\ & {= \frac {e ^ {- a x i}}{z + 1} \left[ 1 + (- a) (z + 1) + \frac {(- a) (- a - 1)}{2 !} (z + 1) ^ {2} + \dots + \frac {(- a) (- a - 1) \cdots (- a - n + 1)}{n !} (z + 1) ^ {n} + \dots \right]} \\ & {= \frac {e ^ {- a x i}}{z + 1} \left[ a ^ {0} + a e ^ {- k i} (z + 1) + \frac {a (a + 1)}{2 !} e ^ {- k x i} \cdot (z + 1) ^ {2} + \dots + \frac {a (a + 1) \cdots (a + n - 1)}{n !} e ^ {- n x i} \cdot (z + 1) ^ {n} + \dots \right]} \end{array}
$$

$$
\begin{array}{r l} & = \frac {e ^ {- a \pi i}}{z + 1} + \frac {a}{1 !} e ^ {(- a - 1) \pi i} + \frac {a (a + 1)}{2 !} e ^ {(- 3 - 2) \pi i} (z + 1) + \dots + \\ & \quad + \frac {a (a + 1) \cdots (a + n - 1)}{n !} e ^ {(- a - n) \pi i} (z + 1) ^ {n - 1} + \dots \\ & = \frac {e ^ {- a \pi i}}{z + 1} + \frac {a}{1 !} e ^ {- (a + 1) \pi i} + \frac {a (a + 1)}{2 !} e ^ {- (a + 2) \pi i} (z + 1) + \\ & \quad + \dots + \frac {a (a + 1) \cdots (a + n - 1)}{n !} e ^ {- (a + n) \pi i} (z + 1) ^ {n - 1} + \dots \\ & = \frac {e ^ {- a \pi i}}{z + 1} + \sum_ {n = 1} ^ {\infty} \frac {a (a + 1) \cdots (a + n - 1)}{n !} e ^ {- (a + n) \pi i} (z + 1) ^ {n - 1} \end{array}
$$

（6）多值函数 $\mathrm{Ln}z$ 在 $|z - 1| < 1$ 内可分出解析函数分枝，取 $\mathrm{Ln}1 = 0$ 那一分枝，并记此分枝为 $\ln z$ ，则当 $0 < |z - 1| < 1$ 时，

$$
\begin{array}{r l} & {\frac {\ln z}{z ^ {2} - 1} = \frac {1}{z - 1} \ln [ 1 + (z - 1) ] \cdot \frac {1}{2 (1 + \frac {z - 1}{2})}} \\ & {\qquad = \frac {1}{2 (z - 1)} \left[ (z - 1) + (- 1) \frac {(z - 1) ^ {2}}{2} + \dots + (- 1) ^ {n - 1} \frac {(z - 1) ^ {n}}{n} + \dots \right] \cdot \left[ 1 + (- 1) \frac {z + 1}{2} + \dots + (- 1) ^ {n} \frac {(z - 1) ^ {n}}{2 ^ {2}} + \dots + (- 1) ^ {n} \frac {(z - 1) ^ {n}}{2 ^ {n}} + \dots \right]} \\ & {\qquad = \frac {1}{2} \left[ 1 + (- 1) \frac {z - 1}{2} + \frac {(- 1) ^ {2} (z - 1) ^ {2}}{3} + \dots + (- 1) ^ {n - 1} \frac {(z - 1) ^ {n}}{n + 1} + \dots \right] \cdot \left[ 1 + (- 1) ^ {n - 1} \frac {(z - 1) ^ {n - 1}}{n} + (- 1) ^ {n - 1} \frac {(z - 1) ^ {n}}{n + 1} + \dots \right]} \end{array}
$$

$$
\begin{array}{l} + (- 1) \frac {z - 1}{2} + (- 1) ^ {2} \frac {(z - 1) ^ {2}}{2 ^ {2}} + \dots + (- 1) ^ {n} \frac {(z - 1) ^ {n}}{2 ^ {n}} + \dots \\ = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \left[ \sum_ {k = 0} ^ {n} \frac {(- 1 ^ {k}) (z - 1) ^ {k}}{k + 1} \frac {(- 1) ^ {n - k} (z - 1) ^ {n - k}}{2 ^ {n - k}} \right] \\ = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \left[ \sum_ {k = 0} ^ {n} \frac {(- 1) ^ {n} 2 ^ {k}}{k + 1} \right] \frac {(z - 1) ^ {n}}{2 ^ {n}}. \end{array}
$$

多值函数 $\mathrm{Ln}z$ 在 $|z + 1| < 1$ 内可分出解析函数分枝，取 $\mathrm{Ln}(-1) = \pi i$ 的那一分枝，并记此枝为 $\ln z$ ，则当 $0 < |z + 1| < 1$ 时，

$$
\begin{array}{r l} & \frac {\ln z}{z ^ {2} - 1} \\ & = \frac {1}{z + 1} \left\{\ln (- 1) + \ln [ 1 - (z + 1) ] \right\} \frac {1}{(- 2) (1 - \frac {z - 1}{2})} \\ & = \frac {- 1}{2 (z + 1)} \left[ \pi i - (z + 1) - \frac {1}{2} (z + 1) ^ {2} - \dots - \right. \\ & \quad \left. - \frac {1}{n} (z + 1) ^ {n} - \dots \right] \cdot \left[ 1 + \frac {z + 1}{2} + \dots + \frac {(z + 1) ^ {n}}{2 ^ {n}} + \dots \right] \\ & = \frac {1}{2} \left[ \frac {- \pi i}{z + 1} + 1 + \frac {1}{2} (z + 1) + \dots + \frac {1}{n} (z + 1) ^ {n - 1} + \right. \\ & \quad \left. + \frac {1}{n + 1} (z + 1) ^ {n} + \dots \right] \cdot \left[ 1 + \frac {z + 1}{2} + \dots + \frac {(z + 1) ^ {n}}{2 ^ {n}} + \dots \right] \\ & = - \frac {1}{2} \left\{\pi i \sum_ {n = 0} ^ {\infty} \frac {(z + 1) ^ {n - 1}}{2 ^ {n}} - \sum_ {n = 0} ^ {\infty} \left[ \sum_ {k = 0} ^ {n} \frac {(z + 1) ^ {n}}{(k + 1) 2 ^ {n - k}} \right] \right\}. \end{array}
$$

12. 问下列各函数有那些孤立奇点？各属于哪一种类型？

(1) $\frac{z-1}{z(z^{2}+4)^{2}}$ ; (2) $\cot z$ ; (3) $\frac{2}{\sin z-\sin a}$ (a为常数);

-885 

(4) $\frac{e^{\frac{1}{2 - 1}}}{e^{\frac{1}{2 - 1}}},$ (5) $\sin \frac{1}{1 - z}$ . 

解：（1） $z = 0$ ， $\pm 2i$ 和 $\infty$ 是函数的孤立奇点， $z = 0$ 是一阶极点， $z = \pm 2i$ 都是二阶极点， $z = \infty$ 是可去奇点。

(2) $z = n\pi (n = 0, \pm 1, \pm 2, \cdots)$ 是函数的孤立奇点，是一阶极点， $z = \infty$ 是极点的极限点。

(3) $\sin|z - \sin a$ 的 n 阶零点就是所给函数 n 阶极点。由三角函数的有关性质可知它的零点是：

$$
z k _ {1} = 2 k _ {1} \pi + a, \quad z k _ {2} = (2 k _ {2} + 1) \pi - a
$$

$$
(k _ {1}, k _ {2} = 0, \pm 1, \dots)
$$

它在 $z_{k_1}$ 和 $z_{k_2}$ 的泰勒展式分别是：

$$
\cos a (z - z _ {k _ {1}}) - \frac {\sin a}{2 !} (z - z _ {k _ {1}}) ^ {2} + \dots ,
$$

$$
- \cos a (z - z _ {k _ {2}}) - \frac {\sin a}{2 !} (z - z _ {k _ {2}}) ^ {2} + \dots .
$$

因此，当 $a = k\pi \pm \frac{\pi}{2}$ 时， $z_{k_1}$ 和 $z_{k_2}$ 是 $\sin z - \sin a$ 的二阶零点，从而是所给函数的二阶极点。当 $a \neq k\pi \pm \frac{\pi}{2}$ 时， $z_{k_1}$ 和 $z_{k_2}$ 是 $\sin z - \sin a$ 的简单零点，从而是所给函数的简单极点。

$z = \infty$ 是极点的极限点。

(4) z=1 是本性奇点， $z=2n\pi i$ ( $n=0,\pm1,\pm2,\cdots$ ) 是一阶极点； $z=\infty$ 是极点的极限点。

(5) z = 1 是本性奇点， $z = \infty$ 是可去奇点。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/473398aeb3cd32cc3fac7422a09a0b6733a3ceabd7854a51be765d7635db62d1.jpg)


13. 证明：在扩充复平面上只有一个一阶极点的解析函数 $f(z)$ 必有下面的形式：

$$
f (z) = \frac {a z + \beta}{\gamma z + \delta}, a \delta - \beta \gamma \neq 0.
$$

证： $1^{\circ}$ ，设有限点 $z_{0}$ 是 $f(z)$ 的唯一的一阶极点，则 $f(z)$ 在 $0 <   |z - z_0| <   \infty$ 内有如下罗朗展式：

$$
f (z) = \frac {C _ {- 1}}{z - z _ {0}} + C _ {0} + C _ {1} (z - z _ {0}) \div \dots + C _ {n} (z - z _ {0}) ^ {n} + \dots
$$

$(C_{1}\neq0)$ ，由于 $f(z)$ 在 $z=\infty$ 解析，故 $\lim_{z\to\infty}f(z)=A$ (A为有限数) 从而有:

$$
\lim _ {z \rightarrow \infty} \left[ \sum_ {n = 0} ^ {\infty} C _ {n} (z - z _ {0}) ^ {n} \right] = \lim _ {z \rightarrow \infty} \left[ f (z) - \frac {C _ {- 1}}{z - z _ {0}} \right] = A
$$

$(C_{-1} \neq 0)$ ，因此 $f(z) - \frac{C_{-1}}{z - z_0}$ 在扩充复平面上解析且有界，根据刘维尔定理， $f(z) - \frac{C_{-1}}{z - z_0} \equiv C$ （ $C$ 为常数），

于是 $f(z) = C + \frac{C_{-1}}{z - z_0} = \frac{Cz + (C_{-1} - Cz_0)}{z - z_0}$ ，且

$$
\alpha \delta - \beta \gamma = - C z - (C _ {- 1} - C z _ {0}) \cdot 1 = - C _ {- 1} \neq 0.
$$

$2^{\circ}$ 设 $z = \infty$ 是 $f(z)$ 的一阶极点，则在 $|z| < \infty$ 内有如下罗朗展式：

$$
f (z) = c _ {1} z + c _ {0} + \frac {c _ {- 1}}{z ^ {2}} - + \frac {c _ {- 2}}{z ^ {2}} - + \dots (c _ {1} \neq 0)
$$

由于 $\lim_{z\to \infty}[f(z) - c_1z] = \lim_{z\to \infty}(c_0 + \frac{c_{-1}}{z} +\frac{c_{-2}}{z^2} +\dots) = c_0,$ 此处 $c_{q}$ 为有限复数，故 $f(z) - c_{1}z$ 在扩充复平面上解析且有界，根据刘维尔定理，有

$f(z) - c_{1}z = c$ （ $c$ 为常数）。从而

$f(z) = c_{1}z + c$ ，且 $a\delta -\beta \gamma = c_1\neq 0.$ 

14. 设函数 $f(z)$ 在 $z = z_0$ 解析，并且不恒等于一常数。试证 $z = z_0$ 是 $f(z)$ 的 $m$ 阶零点的必要与充分条件是：

$z = z_0$ 是 $-\frac{1}{f(z)}$ 的 $m$ 阶极点。

证：必要性：设 $z = z_0$ 是 $f(z)$ 的 $m$ 阶零点，则 $f(z)$ 在 $z_0$ 的一个邻域内有如下的级数展式：

$$
f (z) = C _ {m} \left(z - z _ {0}\right) ^ {m} + C _ {m + 1} \left(z - z _ {0}\right) ^ {m + 1} + \dots \quad \left(c _ {m} \neq 0\right).
$$

$$
\varphi (z) = C _ {m} + C _ {m + 1} \left(z - z _ {0}\right) + C _ {m + 2} \left(z - \dot {z} _ {0}\right) ^ {2} + \dots
$$

则 $\varphi(z)$ 在 $z_0$ 解析，且 $\varphi(z_0) = 0$ ，于是有：

$$
\frac {1}{f (z)} = \frac {1}{(z - z) ^ {\mathrm{m}} \varphi (z)} = \frac {\psi (z)}{(z - z _ {0}) ^ {\mathrm{m}}}.
$$

其中 $\psi (z) = \frac{1}{\Phi(z)}$ 在 $z_0$ 解析，且 $\psi (z_0)\neq 0$ ，设 $\psi (z)$ 在 $z_{0}$ 的幂级数展式为：

$$
\psi (z) = \psi (z _ {0}) + \psi (z _ {0}) (z - z _ {0}) + \dots
$$

则 $\frac{1}{f(z)} = \frac{\psi(z_0)}{(z - z_0)^m} +\frac{\psi'(z_0)}{(z - z_0)^{m - 1}} +\dots .$ 

由于 $\psi (z_0)\neq 0,\quad \therefore z = z_0$ 是 $-\frac{1}{f(z)}$ 的 $m$ 阶极点。

充分性：设 $z = z_0$ 是 $\frac{1}{f(z)}$ 的 $m$ 阶极点，则 $\frac{1}{f(z)}$ 

在 $z_{0}$ 的某一个邻域内的罗朗展式为：

$$
\begin{array}{r l} \frac {1}{f (z)} & = \frac {c _ {- m}}{(z - z _ {0}) ^ {m}} + \frac {c _ {- (m - 1)}}{(z - z _ {0}) ^ {m - 1}} + \dots = \\ & = \frac {1}{(z - z _ {0}) ^ {m}} [ c _ {- m} + c _ {- m + 1} (z - z _ {0}) + \dots ], \end{array}
$$

其中 $c_{-m} \neq 0$ 。设 $\varphi(z) = c_{-m} + c_{-m+1}(z - z_0) + \cdots$ 。显然 $\varphi(z)$ 在 $z_0$ 解析，且 $\varphi(z_0) \neq 0$ ，于是

$$
f (z) = \left(z - z _ {0}\right) ^ {\mathrm{m}} \frac {1}{\varphi (z)} = \left(z - z _ {0}\right) ^ {\mathrm{m}} \psi (z).
$$

其中 $\psi(z) = \frac{1}{\varphi(z)}$ 。显然 $\psi(z)$ 在 $z_0$ 也解析，且 $\psi(z_0) \neq 0$ 。则 $\psi(z)$ 在 $z_0$ 的某个邻域内有如下的幂级数展式：

$\psi(z)=\psi(z_{0})+\psi'(z_{0})(z-z_{0})+\cdots$ 从而有：

$$
f (z) = \psi (z _ {0}) (z - z _ {0}) ^ {\mathrm{m}} + \psi^ {*} (z _ {0}) (z - z _ {0}) ^ {\mathrm{m} + 1} + \dots
$$

由于 $\psi (z_0)\neq 0$ ，故 $z = z_{0}$ 是 $f(z)$ 的 $m$ 阶零点。

15. 设 $f(z)$ 及 $y(z)$ 满足下列条件之一：

(1) $f(z)$ 及 $g(z)$ 在 $z_0$ 分别有 $m$ 阶及 $n$ 阶零点；

(2) $f(z)$ 及 $g(z)$ 在 $z_0$ 分别有 $m$ 阶及 $n$ 阶极点；

(3) $f(z)$ 在 $z_0$ 解析或有极点， $g(z)$ 在 $z_0$ 有孤立本性奇点。试问： $f(z) + g(z)$ ， $f(z) \cdot g(z)$ 及 $\frac{g(z)}{f(z)}$ 在 $z_0$ 具有什么性质？

解：（1）∵ $z_{0}$ 分别是 $f(z)$ 和 $g(z)$ 的m阶及n阶零点，
∴ 在 $z_{0}$ 的某个邻域内，有：

$$
f (z) = (z - z _ {0}) ^ {m} \varphi (z), \varphi (z _ {0}) \neq 0.
$$

$$
g (z) = (z - z _ {0}) ^ {*} \psi (z), \quad \psi (z _ {0}) \neq 0.
$$

其中 $\varphi(z)$ 和 $\psi(z)$ 都在 $z_0$ 的某个邻域内解析。

I. $f(z) + g(x)$ 

$$
= \left\{ \begin{array}{l l} (z - z _ {0}) ^ {m} [ \varphi (z) + (z - z _ {0}) ^ {n - m} \psi (z) ], & n > n; \\ (z - z _ {0}) ^ {n} [ \psi (z) + (z - z _ {0}) ^ {m - n} \varphi (z) ], & m > n; \end{array} \right.
$$

当 $n > m$ 时， $\varphi (z_0) + (z_0 - z_0)^{n - m}\psi (z_0) = \varphi (z_0)\neq 0;$ 

当 $m > n$ 时， $\psi (z_0) + (z_0 - z_0)^{m - n}\varphi (z_0) = \psi (z_0)\neq 0,$ 

故 $z_{0}$ 是 $f(z) + g(z)$ 的 $\min \{m, n\}$ 阶零点，

当 $m = n$ 时， $f(z) + g(z) = (z - z_0)^n [\varphi(z) + \psi(z)]$ ，在 $z_0$ 有不低于 $n$ 阶的零点。

$$
\mathbf {I} \cdot f (z) \cdot g (z) = (z - z _ {0}) ^ {m + n} \varphi (z) \cdot \psi (z),
$$

$\varphi(z_0)\psi(z_0) \neq 0$ ，故 $z_0$ 是 $f(z)g(z)$ 的 $m + n$ 阶零点。

$$
\cdot \mathbf {I}: \frac {g (z)}{f (z)} = (z - z _ {0}) ^ {n - m} \frac {\psi (z)}{\varphi (z)}, \frac {\psi (z _ {0})}{\varphi (z _ {0})} \neq 0.
$$

当 $n > m$ 时， $z_{0}$ 是它的 $n - m$ 阶零点；

当 $n < m$ 时， $z_0$ 是它的 $m - n$ 阶极点；

当 $n = m$ 时， $z_0$ 是它的可去奇点。

(2) $\because z_0$ 分别是 $f(z)$ 及 $\dot{g}(z)$ 的 $m$ 阶及 $n$ 阶极点， $\therefore$ 在 $z_0$ 的某个邻域内，有：

$$
f (z) = \frac {1}{(z - z _ {0}) ^ {\mathrm{m}}} \varphi (z), \varphi (z _ {0}) \neq 0.
$$

$$
g (z) = \frac {1}{(z - z _ {0}) ^ {n}} \psi (z), \quad \psi (z _ {0}) \neq 0
$$

其中 $\varphi(z)$ 和 $\psi(z)$ 在 $z_{\phi}$ 的某个邻域内解析，由此可见：

. $\Gamma \cdot f(z) + g(z)$ 

$$
\frac {g (z)}{f (z)} = \left\{ \begin{array}{l l} - \frac {1}{(z - z _ {0}) ^ {m}} \left[ \varphi (z) + (z - z _ {0}) ^ {m - n} \psi (z) \right], & m > n \\ - \frac {1}{(z - z _ {0}) ^ {n}} \left[ \psi (z) + (z - z _ {0}) ^ {n - m} \varphi (z) \right], & n > m \end{array} \right.
$$

其中当 $m > n$ 时， $\varphi (z_0) + (z_0 - z_0)^{m - n}\psi (z_0) = \varphi (z_0)\neq 0,$ 当 $n > m$ 时， $\psi (z_0) + (z_0 - z_0)^{n - m}\varphi (z_0) = \psi (z_0)\neq 0.$ 

故当 $m \neq n$ 时， $z_0$ 是 $f(z) + g(z)$ 的 $\max\{m, n\}$ 阶极点，

当 $m = n$ 时， $f(z) + g(z) = \frac{1}{(z - z_0)^m} \left[ \varphi(z) + \psi(z) \right]$ ， $z_0$ 是不高于 $m$ 阶的极点或可去奇点

当 $\varphi(z_0) + \psi(z_0) \neq 0$ 时，是 $m$ 阶极点，

当 $\varphi(z_{0}) + \psi(z_{0}) = 0$ 时，是低于 m 阶极点或可去奇点。

Ⅱ. $f(z)g(z) = \frac{1}{(z - z_0)^{m + n}}\varphi (z)\psi (z),$ 

$\varphi(z_0)\psi(z_0) \neq 0$ ，故 $z_0$ 是 $f(z) \cdot g(z)$ 的 $m + n$ 阶极点。

$$
\mathbf {I} \cdot \frac {g (z)}{f (z)} = \left\{ \begin{array}{l l} \frac {1}{(z - z _ {0}) ^ {n - m}} \frac {\psi (z)}{\varphi (z)}, & n > m, \\ (z - z _ {0}) ^ {m - n} \frac {\psi (z)}{\varphi (z)}, & n <   m \end{array} \right. - \frac {\psi (z _ {0})}{\varphi (z _ {0})} \neq 0.
$$

故当 $n > m$ 时， $z_0$ 是 $n - m$ 阶极点；

当 $n < m$ 时， $z_0$ 是 $m - n$ 阶零点；

当 $n = m$ 时， $z_0$ 是可去奇点。

（3）设 $z_0$ 是 $f(z)$ 的解析点，则 $\lim_{z\to z_0}f(z) = f(z_0)$ ，而 $\lim_{z\to z_0}g(z)$ 不存在有限或无限的极限，因此，

$f(z)+g(z)$ ， $f(z)\cdot g(z)$ 和 $\frac{g(z)}{f(z)}$ 在 $z_{0}$ 也不存在有限或无限的极限，所以它们都以 $z_{0}$ 为本性奇点。

设 $z_0$ 是 $f(z)$ 的 $m$ 阶极点，则有：

$$
f (z) = \frac {1}{(z - z _ {0}) ^ {\mathrm{m}}} \varphi (z).
$$

其中 $\varphi(z)$ 在 $z_0$ 解析且 $\varphi(z_0) \neq 0$ ，又由于 $z_0$ 是 $g(z)$ 的本性奇点，故可设：

$$
\pmb {g} (z) = \sum_ {n = 0} ^ {\infty} b _ {n} (z - z _ {0}) ^ {n} + \sum_ {n = 1} ^ {\infty} b _ {- n} (z - z _ {0}) ^ {- n}.
$$

I. $f(z) + g(z)$ ，易见 $z_0$ 是它的本性奇点。

1. $f(z) \cdot g(z)$ . 

$$
\begin{array}{r l} \therefore & - \frac {1}{(z - z _ {0}) ^ {m}} g (z) = \sum_ {n = 0} ^ {\infty} b _ {n} (z - z _ {0}) ^ {n - m} + \\ & + \sum_ {n = 1} ^ {\infty} b _ {n} (z - z _ {0}) ^ {- (n + m)}, \end{array}
$$

∴ $\frac{g(z)}{(z-z_{0})^{m}}$ 在点 $z_{0}$ 的罗朗展式有无穷多个负幂项，

从而 $z_{0}$ 是它的本性奇点，因此

$$
f (z) \cdot g (z) = \varphi (z) \cdot \frac {g (z)}{\left(z - z _ {0}\right) ^ {\mathrm{m}}}
$$

以 $z_{0}$ 为本性奇点。

1. $-\frac{g(z)}{f(z)}$ 

$$
\begin{array}{r l} \because & (z - z _ {0}) ^ {\mathrm{in}} g (z _ {0}) = \sum_ {n = 0} ^ {\infty} b _ {n} (z - z _ {0}) ^ {n + n} + \\ & + \sum_ {n = 1} ^ {\infty} b _ {- n} (z - z _ {0}) ^ {- n + m}. \end{array}
$$

∴ $(z-z_{0})^{\mathrm{m}}g(z)$ 在 $z_{0}$ 的罗朗展式中含有无穷多个负幂项，从而 $z_{0}$ 是它的本性奇点，因此

$$
\frac {g (z)}{f (z)} = \frac {(z - z _ {0}) ^ {\mathrm{m}} g (z)}{\varphi (z)}.
$$

以 $z_0$ 为本性奇点。

16. 设函数 $f(z)$ 在区域 $D$ 内解析，证明：如果对某一点 $z_0 \in D$ 有：

$$
f ^ {(n)} \left(z _ {0}\right) = 0, n = 1, 2, \dots ,
$$

那末， $f(z)$ 在 $\pmb{D}$ 内为常数.

证：已知 $f(z)$ 在 $D$ 内解析， $z_0 \in D$ ，则在 $z_0$ 的一个含在 $D$ 内的邻域 $|z - z_0| < r$ 内有：

$$
f (z) = \sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} (z _ {0})}{n !} (z - z _ {0}) ^ {n}.
$$

又由于 $f^{(n)}(z_0) = 0 (n = 1,2,\dots)$ ，从而在 $|z - z_0| < r$ 内有 $f(z) \equiv f(z_0)$ ，又根据解析函数唯一性定理，知在 $D$ 内恒有 $f(z) = f(z_0)$ ，即 $f(z)$ 在 $D$ 内为常数。

17. 问是否存在着满足下列条件，并且在原点解析的函数 $f(z)$ ?

(1) $f(\frac{1}{2n - 1}) = 0, f(-\frac{1}{2n}) = \frac{1}{2n};$ 

(2) $f\left(\frac{1}{n}\right) = -\frac{1}{n + 1}$ 

(3) $f(\frac{1}{2n-1}) = f(\frac{1}{2n}) = -\frac{1}{2n}$ . 

在这里 $n=1,2,3,\cdots$ 

解：（1）由于 $\left\{\begin{aligned}-1\\2n-1\end{aligned}\right\}$ 及 $\left\{\begin{aligned}1\\2n\end{aligned}\right\}(n=1,2,\cdots)$ 都以零为聚点，由解析函数的唯一性定理， $f(z)=z$ 是在原点解析并满足 $f(\frac{1}{2n})=\frac{1}{2n}$ 的唯一函数；但这函数不满足条件 $f(\frac{1}{2n-1})=0(n=1,2,\cdots)$ 。因此在原点解析并满足所给条件的函数不存在。

(2) $\left\{\frac{1}{n}\right\}$ 以z=0为聚点，又

$$
f \left(\frac {1}{n}\right) = \frac {1}{n + 1} = \frac {\frac {1}{n}}{1 + \frac {1}{n}},
$$

由解析函数的唯一性定理， $f(z)=\frac{z}{1^{3}+z}$ 是在原点解析并满足所给条件的唯一函数。

（3）由于 $\left\{\frac{1}{2n}\right\}$ 和 $\left\{\frac{1}{2n+1}\right\}(n=1,2,\cdots)$ 都以z=0为聚点，根据解析函数的唯一性定理， $f(z)=z$ 是在原点解析并满足 $f(\frac{1}{2n})=\frac{1}{2n}$ 的唯一函数，但这函数不满足条件$f(\frac{1}{2n - 1}) = \frac{1}{2n}$ ，因此在原点解析并满足所给条件的函数不存在。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/353b1ad2d454b4cc345812354a8cd27178e212c81edc6d6a6bdd800502bd07d3.jpg)


18. 函数 $\sin\frac{1}{1-z}$ 的零点 $1-\frac{1}{n\pi}$ ( $n=\pm1,\pm2,\cdots$ ) 所成的集有聚点 1，但这函数不恒等于零，问这与解析函数的唯一性是否相矛盾？

解：虽然 $\sin\frac{1}{1-z}$ 在点集 $\left\{1-\frac{1}{n\pi}\mid n=\pm1,\pm2,\cdots\right\}$ 上取值为零，且这点集有唯一的聚点1，但点1并不在 $\sin\frac{1}{1-z}$ 的解析区域内；而根据解析函数的唯一性定理，
点集的聚点在函数的解析区域内时，才能由这点集上的值确定函数在整个解析区域内的值，因此 $\sin\frac{1}{1-z}$ 不恒等于零，与解析函数唯一性不矛盾。

19. 设区域 $D$ 内含有一段实轴，又设函数 $u(x, y) + iv(x, y)$ 及 $u(z, 0) + iv(z, 0)$ 都在 $D$ 内解析。求证在 $D$ 内： $u(x, y) + iv(x, y) = u(z, 0) + iv(z, 0)$ .

证：在区域D内，令 $f_{1}(z)=u(x,y)+iv(x,y)$ ， $f_{2}(z)=u(z,0)+iv(z,0)$ 。对于D内含有的一段实轴上的每一点z=x，有 $f_{1}(x)=f_{2}(x)=u(x,0)+iv(x,0)$ 。故依解析函数的唯一性定理知对于 $z\in D$ ，有

$$
f _ {1} (z) = f _ {2} (z),
$$

即 $u(x,y) + iv(x,y) = u(z,0) + iv(z,0)$ .

20. 见第六章习题

## 第五章 留 数

1. 试求下列解析函数或多值函数的解析分枝在指定各点的留数：

(1) $\frac{z^2}{(z^2 + 1)^2}$ ，在 $z = \pm i$ ;

(2) $\frac{1}{1 - e^z}$ , 在 $z = 2n\pi i, n$ 为整数，

(3) $\frac{\sqrt{z}}{1-z}$ ，在 z=1;

(4) $\sin\frac{1}{z-1}$ ，在z=1。

解：（1） $z = \pm i$ 是 $f(z) = -\frac{z^2}{(z^2 + 1)^2}$ 的二阶极点， $Res(f, i) = \lim_{z \to i} \frac{d}{dz} \left[ (z - i)^2 \cdot \frac{z^2}{(z^2 + 1)^2} \right]$ $= \lim_{z \to i} \frac{d}{dz} \left[ \frac{z^2}{(z + i)^2} \right] = -\frac{i}{4}$ ， $Res(f, -i) = \lim_{z \to -i} \frac{d}{dz} \left[ (z + i)^2 \cdot \frac{z^2}{(z^2 + 1)^2} \right]$ $= \lim_{z \to -i} \frac{d}{dz} \left[ \frac{z^2}{(z - i)^2} \right] = \frac{i}{4}$ .

(2) $z = 2n\pi i$ 是 $f(z) = \frac{1}{1 - e^z}$ 的一阶极点，

$$
R \text { es } (f, 2 n \pi i) = \left. \frac {1}{(1 - e ^ {\bar {z}}) ^ {\prime}} \right| _ {z = 2 n \pi i} = - 1.
$$

(3) z=1 是 $f(z)=\frac{\sqrt{z}}{1-z}$ 的一阶极点，

$$
\operatorname{Res} (f, 1) = \frac {\sqrt {z}}{(1 - z) ^ {\prime}} \Big | _ {z = 1} = \mp 1
$$

(取 $\sqrt{1}=1$ 的那个分枝时， $Res(f,1)=-1$ )，
取 $\sqrt{1}=-1$ 的那个分枝时， $Res(f,1)=1$ ).

(4) z=1 是 $\sin\frac{1}{z-1}$ 的本性奇点，又 $\sin\frac{1}{z-1}$ 在 z=1 的邻域内的罗朗展式为：

$$
\sin \frac {1}{z - 1} = \frac {1}{z - 1} - \frac {1}{3 !} \left(\frac {1}{z - 1}\right) ^ {3} + \frac {1}{5 !} \left(\frac {1}{z - 1}\right) ^ {5} - \dots
$$

$$
\therefore \quad R e s \left(\sin \frac {1}{z - 1}, 1\right) = C _ {- 1} = 1.
$$

2. 函数 $\frac{L_{n}z}{z^2 - 1}$ 的各解析分枝在 $z = \pm 1$ 各有怎样的独立奇点？求它们在这些点的留数。

解：在 $z = 1$ 的邻域 $|z - 1| < 1$ 内多值函数 $\operatorname{Ln} z$ 的各解析分枝为：

$$
(L \mathrm{n} z) _ {k} = \ln | z | + i (\arg z + 2 k \pi),
$$

$$
(k = 0, \pm 1, \pm 2, \dots , a r g 1 = 0).
$$

当 $k = 0$ 时， $z = 1$ 是 $\frac{(\mathrm{Ln}z)_0}{z^2 - 1}$ 的可去奇点；

$k=\pm1,\pm2,\cdots$ 时，z=1是 $\frac{(\ln z)_{k}}{z^{2}-1}$ 的一阶极点。

$$
\begin{array}{r l}R e s \left(\frac {(L n z) _ {k}}{z ^ {2} - 1}, 1\right)&= \lim _ {z \rightarrow 1} (z - 1) \frac {\ln | z | + i (\arg z + 2 k \pi)}{z ^ {2} - 1}\\&= k \pi i,\end{array}
$$

在 $z = -1$ 的邻域 $|z + 1| < 1$ 内多值函数 $\mathcal{L}nz$ 的各解析分枝为：

$$
(L n z) _ {k} = \ln | z | + i (\arg z + 2 k \pi) \quad (k = 0, \pm 1, \pm 2, \dots
$$

$\arg(-1)=\pi$ . z=-1 是各解析分枝的一阶极点。

$$
\operatorname{Res} \left[ - \frac {(\mathrm{Ln} z) _ {k}}{z ^ {2} - 1}, - 1 \right] = \lim _ {z \rightarrow - 1} (z + 1) ^ {\ln | z |} + i (\arg z + 2 k \pi)
$$

$$
= - (k + \frac {1}{2}) \pi i.
$$

3. 计算下列积分：

(1) $\int_{\mathbb{C}}\frac{zdz}{(z-1)(z-2)^{\frac{3}{2}}}$ ，其中 C 是 $|z-2|=\frac{1}{2}$ ;

(2) $\int_{C} \frac{e^{x} dz}{z^{2}(z^{2}-9)}$ ，其中 $C$ 是 $|z|=1$ ;

(3) $\int_{C}tg\pi zdz,$ 其中 C 是 $|z|=n(n=1,2,3,\cdots)$ .

解（1） $f(z) = \frac{z}{(z - 1)(z - 2)^2}$ 在 $C:|z - 2| = \frac{1}{2}$ 

内只有二阶极点 $z = 2$ ，而 $\operatorname{Res}(f,2) = -1$ 。于是由留数定

理得： $\int_{\mathbb{C}}\frac{zdz}{(z - 1)(z - 2)^2} = 2\pi iRe s(f,2) = -2\pi i.$ 

(2) $f(z) = \frac{e^z}{z^2(z^2 - 9)}$ 在 $C: |z| = 1$ 内有二阶极点 $z = 0$ . 而 $\operatorname{Res}(f, 0) = -\frac{1}{9}$ . 故由留数定理得：

$$
\int_ {C} \frac {e ^ {z} d z}{z ^ {2} (z ^ {2} - 9)} = 2 \pi i R e s (f, 0) = - \frac {2}{9} \pi i.
$$

(3) $f(z)=\operatorname{tg}\pi z$ 在C: $|z|=n$ 内包含有2n个-阶极

点： $\pm \frac{1}{2},\pm \frac{3}{2},\dots \pm \frac{2n - 1}{2}$ ，而

$$
\operatorname{Res} \left(\operatorname{tg} \pi z, \pm \frac {2 k - 1}{2}\right) = \frac {\sin \pi z}{(\cos \pi z)}, \quad z = \pm \frac {2 k - 1}{2} = - \frac {1}{\pi}.
$$

故由留数定理，得：

$$
\int_ {C} \operatorname{tg} \pi z d z = 2 \pi i \cdot 2 n (- \frac {1}{\pi}) = - 4 n i.
$$

4. 设函数 $f(z)$ 在区域 $r_0 < |z| < \infty$ 内解析， $C$ 表示圆 $|z| = r$ ( $0 < r_0 < r$ )。我们把积分

$$
\frac {1}{2 \pi i} \int_ {c} - f (z) d z
$$

定义作为函数 $f(z)$ 在无穷远点的留数，记作 $\operatorname{Res}(f, \infty)$ ，在这里积分中的 $C^{-}$ 表示积分是沿着 $C$ 按顺时针方向取的。试证明：如果 $\alpha_{-1}$ 表示 $f(z)$ 在 $r_0 < |z| < +\infty$ 的罗朗展式中 $\frac{1}{z}$ 的系数，那末 $\operatorname{Res}(f, \infty) = -\alpha_{-1}$ 。

证：在扩充的复平面上，因为 $f(z)$ 在 $r_0 < |z| < \infty$ 内解析，故 $z = \infty$ 是 $f(z)$ 的孤立奇点.设 $C:|z| = r(0 < r_0 < r)$ 则在 $r < |z| < \infty$ 内 $f(z)$ 有罗朗展式

$$
f (z) = \sum_ {n = 1} ^ {\infty} a _ {- n} z ^ {- n} + \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}.
$$

由于它的右端的两个极数在 $C$ 上一致收敛，故可沿 $C^{-}$ 逐项积分，而得

$$
\int_ {\mathbb {C} ^ {-}} f (z) d z = \alpha_ {- 1} \int_ {\mathbb {C} ^ {-}} \frac {d z}{z} = - \alpha_ {- 1} \cdot 2 \pi i.
$$

$$
\therefore \quad R e s (f, \infty) = \frac {1}{2 \pi i} \int_ {\mathbf {C} ^ {-}} f (z) d z = - \alpha_ {- 1}.
$$

5. 试求下列函数在无穷远点的留数：

(1) $\frac{1}{z}$ ; (2) $e^{\frac{1}{z}}$ ; (3) $\frac{1}{(z^6 - 1)(z - 3)}$ . 

解：（1） $\alpha_{-1}=1,\quad\mathrm{Res}\left(\frac{1}{z},\infty\right)=-1.$ 

(2) $\because e^{\frac{1}{z}} = 1 + \frac{1}{z} + \frac{1}{2!} - \frac{1}{z^2} + \cdots + \frac{1}{n!} - \frac{1}{z^n} + \cdots$ . 

$$
\therefore a _ {- 1} = 1, \quad R e s \left(e ^ {\frac {1}{2}}, \infty\right) = - 1.
$$

(3) $\frac{1}{(z^5 - 1)(z - 3)} = \frac{1}{z^6 (1 - \frac{1}{z^6})(1 - \frac{3}{z})} = \frac{1}{z^6} [1 + \frac{1}{z^5} + (\frac{1}{z^6})^2 + \cdots] [1 + \frac{3}{z} + (\frac{3}{z})^2 + \cdots]$ 

显然 $a_{-1}=0,\quad\therefore\quad Res\left(-\frac{1}{(z^{5}-1)(z-3)},\quad\infty\right)=0.$ 

6. 试把关于留数的基本定理 $1 \cdot 1$ 转移到 $D$ 是扩充复平面上含无穷远点区域情形。

解：定理 $1 \cdot 1'$ ，设 $D$ 是复平面上含无穷远点的区域，其边界 $C$ 是由有限条互不包含也互不相交的简单闭曲线 $c_{1}, c_{2}, \cdots, c_{m}$ 组成的： $c = c_{1} + c_{2} + \cdots + c_{m}$ .

又设 $f(z)$ 在 D 上除去孤立奇点 $z_{1}, z_{2}, \cdots, z_{n}$ 及无穷远点外解析，则

$$
\int_ {C ^ {-}} f (z) d z = 2 \pi i \left[ \sum_ {k = 1} ^ {n} R e s (f, z _ {k}) + R e s (f, \infty) \right].
$$

证：设 $c_{0}$ 是一个以原点为心的充分大的圆，使得 $f(z)$ 的所有有限奇点 $z_{1}, z_{2}, \cdots, z_{n}$ 以及边界 $C$ 都在 $c_{0}$ 的内区域内，于是由留数基本定理1.1，得：

$$
\int_ {C _ {0} + C ^ {-}} f (z) d z = 2 \pi i \sum_ {k = 1} ^ {n} R e s (f, z _ {k}).
$$

即有 $\int_{C_0} f(z) dz + \int_{C^-} f(z) dz = \sum_{i=1}^{n} R e s(f, z_i)$ .

又∵ $\text{Res}(f,\infty)=-\frac{1}{2\pi i}\int_{c_{0}^{-}}f(z)dz=-\frac{1}{2\pi i}\int_{c_{0}}f(z)dz$ 

$$
\therefore \int_ {C ^ {-}} f (z) d z = 2 \pi i \left[ \sum_ {k = 1} ^ {n} R e s (f, z _ {k}) + R e s (f, \infty) \right].
$$

7. 证明：如果 $f(z)$ 在复平面上除了有限个奇点外，在每一点解析，那末这函数在所有奇点上的留数（包括在无穷远点的留数）之和是零。

用此结果计算积分

$$
\frac {1}{2 \pi i} \int_ {| z | = 2} \frac {d z}{(z ^ {5} - 1) (z - 3)}.
$$

证：以原点为心作任意大圆 C，使 $f(z)$ 的所有奇点 $z_{1}, z_{2}, \cdots, z_{k}$ （除 $\infty$ 外）都包含在这个大圆 C 的内区域内，根据留数定理得：

$$
\frac {1}{2 \pi i} \int_ {\mathbf {C}} f (z) d z = \sum_ {n - 1} ^ {k} R e s (f, z _ {n}).
$$

又 $\frac{1}{2\pi i} \int_{C^{-}} f(z) dz = R \Theta s(f, \infty)$ ,

而 $\int_{\mathbf{C}}f(z)dz + \int_{\mathbf{C}^{-}}f(z)dz = 0.$ 

因此 $\sum_{n=1}^{k} R\mathrm{es}(f, z_n) + \mathrm{Res}(f, \infty) = 0.$ 

$$
\text {记} \quad I = - \frac {1}{2 \pi i} \int_ {| z | = 2} \frac {1}{(z ^ {5} - 1) (z - 3)},
$$

则 $I$ 等于 $\frac{1}{(z^5 - 1)(z - 3)}$ 在 $|z| = 2$ 内的所有奇点的留数之和。但它在 $|z| = 2$ 外还有一阶极点 $z = 3$ 和可去奇点 $z = \infty$ 故有： $I + \operatorname{Res}\left[\frac{1}{(z^5 - 1)(z - 3)}, 3\right] + \operatorname{Res}\left[\frac{1}{(z^5 - 1)(z - 3)}, \infty\right] = 0.$ 

显然 $\operatorname{Res}\left[\frac{1}{(z^5 - 1)(z - 3)}, 3\right] = \frac{1}{3^5 - 1}$ 又由题5（3）知-100-

$$
\operatorname{Res} \left(\frac {1}{(z ^ {5} - 1) (z - 3)}, \infty\right) = 0
$$

$$
\therefore I = \frac {1}{2 \pi i} \int_ {| z | = 2} \frac {d z}{(z ^ {5} - 1) (z - 3)} = - \frac {1}{3 ^ {5} - 1} = - \frac {1}{2 4 2}.
$$

8. 求下列各积分：

(1) $\int_{0}^{+\infty}\frac{x^2dx}{(x^2 + 1)^2},$ 

解：这一积分显然收敛，函数 $f(z) = \frac{z^2}{(z^2 + 1)^2}$ 在上半平面只有一个极点 $z = i$ ，由题1（1）知：

$$
\operatorname{Res} (f, i) = - \frac {i}{4}
$$

作以 O 为圆心，r 为半径的圆盘，考虑这一圆盘在上半平面的部分，设其边界为 $C_{1}$ （如图5.1）。

取 $r > 1$ ，那么 $z = i$ 包含在 $C_{\mathrm{r}}$ 的内区域内，沿 $C_{\mathrm{r}}$ 取 $\frac{z^2}{(z^2 + 1)^2}$ 的积分，根据窗数定理，有：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/5604859d4d5028a64a7206d501528960a62c4a5b9d8674f04e074f333613fbd2.jpg)


$$
\int_ {- r} ^ {r} \frac {x ^ {2} d x}{(x ^ {2} + 1) ^ {2}} + \int_ {1} ^ {1} \Gamma_ {r} \frac {z ^ {2} d z}{(z ^ {2} + 1) ^ {2}}
$$

图5.1

$$
= 2 \pi i \operatorname{Res} (f, i) = 2 \pi i (- \frac {i}{4}) = \frac {\pi}{2}.
$$

其中 $\Gamma_{\mathrm{r}}$ 表示 $C_{\mathrm{r}}$ 上的圆弧部分，沿它的积分是按幅角增加的方向取的。

现在估计（*）式左边第二个积分，我们有

$$
\left| \int_ {\Gamma_ {1}} \frac {z ^ {2} d z}{(z ^ {2} + 1) ^ {2}} \right| \leqslant \frac {r ^ {2}}{(r ^ {2} - 1) ^ {2}} \cdot \pi r
$$

因此 $\lim_{r\to \infty}\int_{\Gamma_r} - \frac{z^2dz}{(z^2 + 1)^2} = 0.$ 

在（ $\bullet$ ）式中令 $r \to \infty$ ，就得到：

$$
\int_ {- \infty} ^ {+ \infty} \frac {x ^ {2}}{\left(x ^ {2} + 1\right) ^ {2}} d x = \frac {\pi}{2}
$$

从而有： $\int_0^{+\infty}(\overline{x^2}\frac{x^2}{+1})^2 dx = \frac{\pi}{4}$ 

(2) $\int_{0}^{2\pi}\frac{d\theta}{1 - 2a\cos\theta + a^2}$ ，其中 $0 < a < 1$ 。

解：由于 $0 < a < 1$ ，被积函数的分母

$$
1 - 2 a \cos \theta + a ^ {2} = (1 - a) ^ {2} + 2 a (1 - \cos \theta)
$$

在 $0 \leqslant \theta \leqslant 2\pi$ 内不为零，因而积分是有意义的。

令 $z = e^{1\theta}$ ，则 $\cos \theta = \frac{1}{2} (e^{1\theta} + e^{-1\theta}) = \frac{z + z^{-1}}{2}$ ，

$d\theta=\frac{dz}{iz}$ 。当 $\theta$ 由0变到 $2\pi$ 时，z按反时针方向绕圆 $C_{i,n}\left|\dot{\xi}\right|=1$ 一周，因此：

$$
\begin{array}{r l} & \int_ {0} ^ {2 \pi} \frac {d \theta}{1 - 2 a \cos \theta + a ^ {2}} \\ & = \int_ {| z | = 1} \frac {1}{1 - 2 a \cdot \frac {z + z ^ {- 1}}{2} + a ^ {2}} \cdot \frac {d z}{i z} \\ & = \int_ {| z | = 1} \frac {d z}{i (z - a z ^ {2} - a + a ^ {2} z)} \\ & = \int_ {| z | = 1} \frac {d z}{i (1 - a z) (z - a)}. \end{array}
$$

被积函数的两个极点 $z = a$ ， $\frac{1}{a}$ 中，只有 $z = a$ 在 $|z| = 1$ 内，它是一阶极点，而

$$
\begin{array}{l}\text { Res } \left[ i (1 - a z) (z - a), a \right]\\= \lim _ {z \rightarrow a} \left[ (z - a) \cdot \frac {1}{i (1 - a z) (z - a)} \right] = \frac {1}{i (1 - a ^ {2})}\end{array}
$$

因此由留数定理，得：

$$
\int_ {0} ^ {2 \pi} \frac {d \theta}{i (1 - 2 a \cos \theta) + a ^ {2}} = 2 \pi i \cdot \frac {1}{i (1 - a ^ {2})} = \frac {2 \pi}{1 - a ^ {2}}.
$$

(3) $\int_{0}^{\frac{\pi}{2}} \frac{dx}{a + \sin^{2}x}$ ，其中 $a > 0$ .

解： $\int_{0}^{-\frac{\pi}{2}}\frac{dx}{a + \sin^2x} = \frac{1}{2}\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\frac{dx}{a + \sin^2x}$ 

$$
= \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \frac {d x}{(1 + 2 a) - \cos 2 x} = \frac {1}{2} \int_ {- \pi} ^ {\pi} \frac {d \theta}{(1 + 2 a) - \cos \theta}
$$

令 $z = e^{i\theta}$ ，则 $\cos \theta = \frac{z + z^{-1}}{2}, dz = \frac{dz}{iz}$ 当 $\theta$ 由 $-\pi$ 变到 $\pi$ 。时， $z$ 依反时针方向绕圆 $C: |z| = 1$ 一周，从而有：

$$
\frac {1}{2} \int_ {- \pi} ^ {\pi} \frac {d \theta}{(1 + 2 a) - \cos \theta} = i \int_ {C} \frac {d z}{z ^ {2} - 2 (2 a + 1) z + 1}
$$

$= i\int_{C}\frac{dz}{(z - a)(z - \beta)}\cdot$ 其中 $a = (2a + 1) + \sqrt{(2a + 1)^2 - 1}$ $\beta = (2a + 1) - \sqrt{(2a + 1)^2 - 1}$ 是被积函数的一阶极点，显然 $a > 1$ ， $\beta < 1$ ，故被积函数的两个极点中只有 $\beta$ 在 $C$ 内，而

$$
\operatorname{Res} \left[ \begin{array}{c c} 1 & \\ (z - \alpha) (z - \beta) & \beta \end{array} \right] = \frac {1}{\beta - \alpha} = - \frac {1}{4 \sqrt {a (a + 1)}}
$$

因此由留数定理得：

$$
\int_ {0} ^ {\frac {\pi}{2}} \frac {d x}{a + \sin^ {2} x} = i \int_ {\mathrm{C}} \frac {d z}{(z - \alpha) (z - \beta)}
$$

$$
= i \cdot 2 \pi i \left(- \frac {1}{4 \sqrt {a (a + 1)}}\right) = \frac {\pi}{2 \sqrt {a (a + 1)}}.
$$

(4) $\int_{0}^{+\infty}\frac{x\sin x}{x^2 + 1} dx;$ 

解：此积分显然收敛，取 $r > 0$ 我们有：

$$
\begin{array}{l} \int_ {0} ^ {\mathrm{r}} - \frac {x \sin x}{x ^ {2} + 1} d x = \int_ {0} ^ {\mathrm{r}} \frac {x (e ^ {\mathrm{i} x} - e ^ {- \mathrm{i} x})}{2 \mathrm{i} (x ^ {2} + 1)} d x \\ = \frac {1}{2 \mathrm{i}} \int_ {- \mathrm{r}} ^ {\mathrm{r}} \frac {x ^ {1 x}}{x ^ {2} + 1} d x \end{array} \tag {*}
$$

函数 $f(z) = \frac{ze^{1z}}{z^2 + 1}$ 在 $y \geqslant 0$ 上除去有一阶极点 $z = i$ 外，在其它每一点都解析，而 $\operatorname{Res}(f, i) = \frac{ze^{1z}}{(z^2 + 1)^r} \bigg|_{z = i} = \frac{1}{2e}$ 取 $r > 1$ ，作如图5.1中那样的区域，于是根据留数定理，有：

$$
\int_ {- r} ^ {r} \frac {x e ^ {1 x}}{x ^ {2} + 1} d x + \int_ {\Gamma_ {r}} \frac {z e ^ {1 z}}{z ^ {2} + 1} d z = 2 \pi i \operatorname{Res} (f, i) \Bigg \}
$$

$$
\text {即} \quad \int_ {- r} ^ {r} \frac {x e ^ {\mathrm{i} z}}{x ^ {2} + 1} d x + \int_ {\Gamma_ {r}} \frac {z e ^ {\mathrm{i} z}}{z ^ {2} + 1} d z = \frac {\pi i}{e} \tag {**}
$$

其中 $\Gamma_{\mathbf{r}}$ 的意义及沿它的积分方向都同题8（1）中所述.

取 $g(z) = \frac{z}{z^2 + 1}, \theta_1 = 0, \theta_2 = \pi, r_0 = 2,$ 那末在引

理3.1中所设条件显然满足，从而

$$
\lim _ {r \rightarrow + \infty} \int_ {\Gamma_ {1}} z e ^ {i z} z ^ {2} + 1 d z = 0
$$

在（**）式中令 $r \to +\infty$ 得：

$$
\lim _ {x \rightarrow \infty} \int_ {- 1} ^ {r} - \frac {x e ^ {i x}}{x ^ {2} + 1} d x = \frac {\pi i}{e}.
$$

从而由（*）式有：

$$
\int_ {0} ^ {+ \infty} \frac {x \sin x}{x ^ {2} + 1} d x = \frac {1}{2 i} \frac {\pi i}{e} = \frac {\pi}{2 e}.
$$

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x (x ^ {2} + 1)} d x; \tag {5}
$$

解：此积分显然收敛。

解法一：取 $e$ 及 $\pmb{r}$ ，使 $r > e > 0$ ，有：

$$
\begin{array}{l} \int_ {e} ^ {r} \frac {\sin x}{x (x ^ {2} + 1)} d x \\ = - \frac {t}{2} \left[ \int_ {e} ^ {r} \frac {e ^ {i x}}{x (x ^ {2} + 1)} d x + \int_ {- r} ^ {- s} \frac {e ^ {i x}}{x (x ^ {2} + 1)} d x \right] (*) \end{array}
$$

函数 $f(z) = \frac{e^{iz}}{z(z^2 + 1)}$ 在 $y \geqslant 0$ 上除去有一阶极点 $z = 0$ 和 $z = i$ 外，在其它每一点都解析，而

$$
\operatorname{Res} (f, i) = - \frac {e ^ {i z} / z}{(z ^ {2} + 1) ^ {j}} \Bigg | _ {z = i} = - \frac {1}{2 e}.
$$

作如图5.2所示的区域，其中 $r > 1$ ，于是根据留数定理有：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/da59ebbdd1f1f9b175efde6af068136d98d76bbff9c88c338e6c8080312b340e.jpg)


$$
\begin{array}{r l} & {\int_ {e} ^ {x} \frac {e ^ {i x}}{x (x ^ {2} + 1)} d x +} \\ & {+ \int_ {\Gamma_ {r}} \frac {e ^ {i z}}{z (z ^ {2} + 1)} d z +} \\ & {+ \int_ {- r} ^ {- z} \frac {e ^ {i x}}{x (x ^ {2} + 1)} d x + \int_ {\Gamma_ {s}} \frac {e ^ {i z}}{z (z ^ {2} + 1)} d z} \\ & {= 2 \pi i \operatorname{Res} \left[ \frac {e ^ {i z}}{z (z ^ {2} + 1)}, i \right] = 2 \pi i \left(- \frac {1}{2 e}\right)} \\ & {= - \frac {\pi i}{e}.} \end{array}
$$

图5.2

在这里沿 $\Gamma_{s}$ 及 $\Gamma_{r}$ 的积分分别是按幅角减小及增加方向取的，

$$
\begin{array}{l} \int_ {\Gamma_ {e}} \frac {e ^ {1 z}}{z (z ^ {2} + 1)} d z = \int_ {\Gamma_ {e}} \left(\frac {1}{z} + h (z)\right) d z \\ = \int_ {\Gamma_ {e}} \frac {d z}{z} + \int_ {\Gamma_ {e}} h (z) d z = - \pi i + \int_ {\Gamma_ {e}} h (z) d z. \end{array}
$$

其中 $h(z)$ 在 $z = 0$ 解析，因而在 $z = 0$ 的一个邻域内 $\lceil h\rceil$ 有上界 $M$ ，于是当 $\varepsilon$ 充分小时，有：

$$
\left| \int_ {\Gamma_ {s}} h (z) d z \right| \leqslant M \cdot 2 \pi \varepsilon .
$$

因此有

$$
\lim _ {z \rightarrow 0} \int_ {\Gamma_ {z}} \frac {e ^ {1 z}}{z} - d z = 0.
$$

应用引理 3·1，知 $\lim_{r\to+\infty}\int_{\Gamma_{r}}\frac{e^{iz}}{z(z^{2}+1)}\cdot dz=0$ 。在（**）

式中，令 $\varepsilon\to0$ 及 $r\to\infty$ ，结合（*）式可见：

$$
\int_ {0} ^ {+ \infty} - \frac {\sin x}{x (x ^ {2} + 1)} d x = - \frac {i}{2} \left(- \frac {\pi i}{e} + \pi i\right)
$$

$$
= \frac {\pi}{2} \left(1 - \frac {1}{e}\right).
$$

解法二： $\frac{\sin x}{x(x^{2}+1)}=\frac{\sin x}{x}-\frac{x\sin x}{x^{2}+1}$ 

由书中 $P_{\bullet}117$ 例4: $\int_0^\infty \frac{\sin x}{x} dx = \frac{\pi}{2}$ .

又由8（4）题： $\int_0^{+\infty}\frac{x\sin x}{x^2 + 1} dx = \frac{\pi}{2e}$ 

$$
\therefore \int_ {0} ^ {+ \infty} \frac {\sin x}{x (x ^ {2} + 1)} d x = \frac {\pi}{2} \left(1 - \frac {1}{e}\right).
$$

(6) $\int_{0}^{+\infty}\frac{1n x}{(x^2 + 1)^2} dx.$ 

解法一：考虑多值函数 $\frac{\ln z}{(z^2 + 1)^2}$ ，在复平面上取正实轴作割线得一个区域，在这一区域内，除去 $z = \pm i$ ，在所得区域内，这函数可以分成解析分枝，取在割线上沿取实值的一枝，并且用 $f(z) = \frac{\ln z}{(z^2 + 1)^2}$ 表示它。

把 $f(z)$ 沿着如图5.2所示的一条闭曲线 $c(r, e)$ 积分，在 $c(r, e)$ 的内区域内， $f(z)$ 只有一个二阶极点 $z = i$ 

且 $\operatorname{Res}(f, i) = \lim_{z \to 1} \frac{d}{dz} \left[ \frac{\ln z}{(z + i)^2} \right] = \frac{1}{4} \left( \frac{\pi}{2} + i \right)$ .

根据留数定理，得；

$\int_{z}^{r}\frac{\ln x}{(x^{2}+1)^{2}}dx+\int_{\Gamma_{r}}\frac{\ln z}{(z^{2}+1)^{2}}dz+$ $+\int_{-r}^{-c}\frac{\ln|\lambda|+\pi i}{(x^{2}+1)^{2}}dx+\int_{\Gamma_{e}}-\frac{\ln z}{(z^{2}+1)^{2}}dz$ $= 2:i\operatorname{Res}(f,i)=\frac{\pi}{2}\left(\frac{\pi i}{2}-1\right)$ . (•) 

考虑（ $\ast$ ）式内第二个和第四个积分，我们有： $\left|\int_{\Gamma_{x}} \frac{\ln z}{(z^{2} + 1)^{2}} dz\right| \leqslant \frac{\ln r + \pi}{(r^{2} - 1)^{2}} \pi r, (r > 1)$ $\left|\int_{\Gamma_{e}} \frac{\ln z}{(z^{2} + 1)^{2}} dz\right| \leqslant \frac{-\ln e + \pi}{(1 - e^{2})^{2}} \pi e, (0 < e < 1)$ . 故 $\lim_{z \to \infty} \int_{\Gamma_{1}} \frac{\ln z}{(z^{2} + 1)^{2}} dz = 0, \lim_{e \to 0} \int_{\Gamma_{e}} \frac{\ln z}{(z^{2} + 1)^{2}} dz = 0$ 

再考虑 $(\ast)$ 式内第三个积分，这积分经实数代换 $x = -t$ 后变为 $\int_{\varepsilon}^{1}\frac{\ln t + i\pi}{(t^2 + 1)^2} dt$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/b07c9579d35f5b8b382446188330c46e5deb143618dd600d0be04016066a5bc1.jpg)


于是，在 $(*)$ 式内令 $r \to \infty, e \to 0$ 即得：

图3.5

$$
\begin{array}{l} 2 \int_ {0} ^ {+ \infty} \frac {\ln x}{(x ^ {2} + 1) ^ {2}} d x + i \pi \int_ {0} ^ {+ \infty} \frac {d x}{(x ^ {2} + 1) ^ {2}} \\ = \frac {\pi}{2} \left(\frac {\pi i}{2} - 1\right), \end{array}
$$

但由书中 $P_{\bullet}114$ 例2，已知 $\int_0^{+\infty}\frac{dx}{(x^2 + 1)^2} = \frac{\pi}{4}$ 

故最后得： $\int_0^{+\infty}\frac{\ln x}{(x^2 + 1)^2} dx = -\frac{\pi}{4}$ 

解法二：考虑多值函数 $\frac{(\ln z)^2}{(z^2 + 1)^2}$ ，取正实轴作割线，用 $f(z) = \frac{(\ln z)^2}{(z^2 + 1)^2}$ 表示在割线上沿取实值的那个分枝，选取积分闭围线 $c(r, e) (0 < e < 1, r > 1)$ 如图5.3所示， $f(z)$ 在 $c(r, e)$ 内有二阶极点 $z = \pm i$ ，且

$$
\operatorname{Res} (f, i) = \lim _ {z \rightarrow i} \frac {d}{d z} \left[\begin{array}{l}(\ln z) ^ {2}\\(z + i) ^ {2}\end{array}\right] = \frac {\pi^ {2} i - 4 \pi}{1 6},
$$

$$
\operatorname{Res} (f, - i) = \lim _ {z \rightarrow - 1} \frac {d}{d z} \left[\begin{array}{l}(\ln z) ^ {2}\\(z - i) ^ {2}\end{array}\right] = \frac {1 2 \pi - 9 \pi^ {2} i}{1 6}
$$

根据留数定理，得：

$$
\begin{array}{r l} & \int_ {e} ^ {r} \frac {(\ln x) ^ {2}}{(x ^ {2} + 1) ^ {2}} d x + \int_ {\Gamma_ {1}} \frac {(\ln z) ^ {2}}{(z ^ {2} + 1) ^ {2}} d z + \\ & \quad + \int_ {1} ^ {e} \frac {(\ln x + 2 \pi i) ^ {2}}{(x ^ {2} + 1) ^ {2}} d x + \int_ {\Gamma_ {e}} \frac {(\ln z) ^ {2}}{(z ^ {2} + 1) ^ {2}} d z \\ & = 2 \pi i [ \text { Res } (f, i) + \text { Res } (f, - i) ] \\ & = 2 \pi i \left(\frac {\pi^ {2} i - 4 \pi}{1 6} + \frac {1 2 \pi - 9 \pi^ {2} i}{1 6}\right). \end{array}
$$

即

$$
\begin{array}{l} - 4 \pi i \int_ {e} ^ {x} \frac {\ln x}{(x ^ {2} + 1) ^ {2}} d x + 4 \pi^ {2} \int_ {e} ^ {r} \frac {d x}{(x ^ {2} + 1) ^ {2}} + \\ + \left(\int_ {\Gamma_ {r}} + \int_ {\Gamma_ {e}}\right) \frac {(\ln z) ^ {2}}{(z ^ {2} + 1) ^ {2}} d z = \pi^ {2} i + \pi^ {3}. \end{array}
$$

又 $\lim_{z\to \infty}\int_{\Gamma_{1}}\frac{(\ln z)^{2}}{(z^{2} + 1)^{2}} dz = 0.$ 

$$
\lim _ {z \rightarrow 0} \int \Gamma_ {z} \frac {(\ln z) ^ {2}}{(z ^ {2} + 1) ^ {2}} d z = 0,
$$

从而在（*）式中令 $r \to \infty, e \to 0$ ，则有：

$$
\begin{array}{r l} - 4 \pi i & \int_ {0} ^ {\infty} \frac {\ln x}{(x ^ {2} + 1) ^ {2}} d x + 4 \pi^ {2} \int_ {0} ^ {\infty} \frac {d x}{(x ^ {2} + 1) ^ {2}} \\ & = \pi^ {2} i + \pi^ {3}. \end{array}
$$

比较虚部即得： $\int_0^\infty -\frac{\ln x}{(x^2 + 1)^2} dx = -\frac{\pi}{4}$ 

(7) $\int_{0}^{\infty} \frac{x^{1-a}}{1 + x^2} dx,$ 其中 $0 < a < 2$ .

解：考虑多值函数： $\frac{z^{1-a}}{1+z^{2}}$ ，在复平面上取正实轴作割线得一区域，在这区域里除去 $z=\pm i$ 后所得区域内，这函数可分成解析分枝；取在割线上沿取正实值的那枝，并用 $f(z)=\frac{(z^{1-a})_{0}}{1+z^{2}}$ 表示它。

把 $f(z)$ 沿着如图5.3所示的闭曲线 $\dot{c}(r, e)$ 积分， $(0 < e < 1, r > 1)$ ， $f(z)$ 在 $c(r, e)$ 内区域有两个一阶极点 $z = \pm i$ ，且

$$
\operatorname{Res} (f, i) = \lim _ {z \rightarrow i} (z - i) \frac {(z ^ {1 - a}) _ {0}}{(z - i) (z + i)} = \frac {e ^ {\frac {\pi}{2} i (1 - a)}}{2 i};
$$

$$
\operatorname{Res} (f, - i) = \lim _ {z \rightarrow - 1} (z + i) \frac {(z ^ {1 - a}) _ {0}}{(z + i) (z - i)} = \frac {e ^ {\frac {3}{2} z - 1 (1 - a)}}{- 2 i}
$$

又在正实轴的下沿， $f(z) = e^{2\pi i(1 - a)}|z|^{1 - a}$ 。根据留数定理，显然有：

$$
\begin{array}{r l} & {\left[ 1 - e ^ {2 \pi i (1 - a)} \right] \int_ {a} ^ {r} \frac {x ^ {1 - a}}{1 + x ^ {2}} d x + \int_ {\Gamma_ {r}} \frac {(z ^ {1 - a}) _ {0}}{1 + z ^ {2}} d z +} \\ & {+ \int_ {\Gamma_ {s}} \frac {(z ^ {1 - a}) _ {0}}{1 + z ^ {2}} d z = 2 \pi i [ R e s (f, i) + R e s (f, - i) ]} \\ & {\qquad = \pi e ^ {(1 - a)} \frac {\pi}{2} i [ 1 - e ^ {(1 - a) \pi i} ]} \\ & {\text {又} \left| \int_ {\Gamma_ {r}} \frac {(z ^ {1 - a}) _ {0}}{1 + z ^ {2}} d z \right| \leqslant \frac {r ^ {1 - a}}{r ^ {2 - a}} \cdot 2 \pi r = \frac {r ^ {- a}}{1 - \frac {1}{r ^ {2}}} \cdot 2 \pi ,} \\ & {\qquad \int_ {\Gamma_ {s}} \frac {(z ^ {1 - a}) _ {0}}{1 + z ^ {2}} d z | \leqslant \frac {\varepsilon^ {1 - a}}{1 - \varepsilon^ {2}} \cdot 2 \pi \varepsilon = \frac {\varepsilon^ {2 - a}}{1 - \varepsilon^ {2}} \cdot 2 \pi ,} \end{array} (\ast\tag{*}
$$

由于 $0 < a < 2$ ，故得：

$$
\lim _ {r \rightarrow \infty} \int_ {\Gamma^ {r}} \frac {(z ^ {1 - a}) _ {0}}{1 + z ^ {2}} d z = 0, \quad \lim _ {s \rightarrow 0} \int_ {\Gamma_ {s}} \frac {(z ^ {1 - a}) _ {0}}{1 + z ^ {2}} d z = 0,
$$

于是在（*）式中令 $r \to \infty, \varepsilon \to 0$ ，则有：

$$
\begin{array}{r l} & {\left[ 1 - e ^ {2 \pi i (1 - a)} \right] \int_ {0} ^ {\infty} \frac {x ^ {1 - a}}{1 + x ^ {2}} d x} \\ & {\qquad = \pi e ^ {(1 - a) \frac {\pi i}{2}} \left[ 1 - e ^ {(1 - a) \pi i} \right]} \end{array}
$$

$$
\begin{array}{r l} \text {因此} & \int_ {0} ^ {\infty} \frac {x ^ {1 - a}}{1 + x ^ {2}} d x = \frac {\pi e ^ {(1 - a) \frac {\pi i}{2}}}{1 - e ^ {2 \pi i (1 - a)}} = \\ & = \frac {\pi e ^ {(1 - a) \frac {\pi i}{2}}}{1 + e ^ {\pi i (1 - a)}} = \frac {\pi}{2 \cos \frac {(1 - a) \pi}{2}} = \frac {\pi}{2 \sin \frac {a \pi}{2}}. \end{array}
$$

(8) $\int_{0}^{+\infty} \frac{e^{ax} - e^{-ax}}{e^{\pi x} - e^{-\pi x}} dx$ ，其中 $-\pi < a < \pi$ .

解：此积分收敛，考虑函数

$$
f (z) = \frac {e ^ {\pi z}}{e ^ {- \pi z} - e ^ {- \pi z}}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/da6a166b99d5b9869e69b8313b2c9b977d3cb6e3696fe486cb28c37118b297d2.jpg)


并取积分路线 $c$ 如图5.4

$(0 < \varepsilon', \varepsilon' < \frac{1}{2})$ 因它在 $c$ 的

图5.4

内区域解析，故依柯西定理有：

$$
\begin{array}{r l} & {\int_ {- \varepsilon} ^ {- \varepsilon} f (x) d x + \int_ {\varepsilon} ^ {\alpha} f (x) d x + \int_ {a} ^ {\sigma /} f (x + i) d x +} \\ & {\qquad + \int_ {- \varepsilon /} ^ {- \alpha} f (x + i) d x + i \int_ {0} ^ {1} f (\alpha + i y) d y +} \end{array}
$$

由 $\int_{-a}^{-a}\frac{e^{ax}}{e^{\pi x} - e^{-\pi x}} dx = \int_{a}^{a}\frac{-e^{-ax}}{e^{\pi x} - e^{-\pi x}} dx,$ 得：

$$
\left(\int_ {- a} ^ {- b} + \int_ {c} ^ {a}\right) f _ {1} (x) d x = \int_ {c} ^ {a} \frac {e ^ {a x} - e ^ {- a x}}{e ^ {\pi x} - e ^ {- \pi x}} d x,
$$

$$
\left(\int_ {- \varepsilon^ {\prime}} ^ {- a} + \int_ {a} ^ {\varepsilon^ {\prime}}\right) f (x + i) d x = e ^ {a i} \int_ {\varepsilon^ {\prime}} ^ {a} \frac {e ^ {a x} - e ^ {- a x}}{e ^ {\pi x} - e ^ {- \pi x}} d x.
$$

$$
\begin{array}{r l} \int_ {C _ {\varepsilon}} f (z) d z & = \int_ {C _ {\varepsilon}} \left[ \frac {1}{2 \pi z} + h (z) \right] d z \\ & = - \frac {1}{2} i + \int_ {C _ {\varepsilon}} h (z) d z. \end{array}
$$

$$
\begin{array}{r l} \int_ {C _ {\varepsilon^ {\prime}}} f (z) d z & = \int_ {C _ {\varepsilon^ {\prime}}} \left[ - \frac {e ^ {\alpha i}}{2 \pi} \cdot \frac {1}{z - i} + k (z) \right] d z \\ & = \frac {e ^ {\alpha i}}{2} i + \int_ {C _ {\varepsilon^ {\prime}}} k (z) d z. \end{array}
$$

其中 $h(z)$ 和 $k(z)$ 分别在点0和点i的充分小的邻域内解析。

当 $\alpha \to +\infty$ 时， $e^{(\pi - a)} - e^{-(k - a)} =$ 和

$e^{(n + a)a} - e^{-(n - a)a}$ 都趋于0；

当 $\varepsilon \to 0$ 时， $\int_{C_{\varepsilon}} h(z) dz$ 和 $\int_{C_{\varepsilon}} k(z) dz$ 都趋于0，因此在 $(*)$ 

式中令 $\varepsilon \rightarrow 0$ ， $a\to +\infty$ 时得：

$$
= \int_ {0} ^ {\infty} e ^ {a x} - e ^ {- a x} d x + e ^ {a x} \int_ {0} ^ {\infty} e ^ {a x} - e ^ {- a x} d x -
$$

$$
- \frac {1}{2} i + \frac {e ^ {a j}}{2} i = 0,
$$

即 $(1 + \cos a + i\sin a)\int_{0}^{\infty}\frac{e^{ax} - e^{-ax}}{e^{\pi x} - e^{-\pi x}} dx$ 

$$
= \frac {1}{2} \sin a + \frac {i}{2} (1 - \cos a).
$$

比较虚部得：

$$
\sin a \int_ {0} ^ {\infty} - \frac {e ^ {a x} - e ^ {- a x}}{e ^ {\pi x} - e ^ {- \pi x}} d x = \frac {1}{2} (1 - \cos a).
$$

因此

$$
\int_ {a} ^ {+ \infty} e ^ {a x} - e ^ {- a z} d x = \frac {1}{2} t g \frac {a}{2}.
$$

(9) $\int_{0}^{\infty} e^{\pi x} - e^{-\pi x} dx.$ 

解：此积分显然收敛。

考虑 $f(z) = \frac{z}{e^{\pi z} - e^{-\pi z}}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/8adc9ed45596fab8907df36b62d8e332c1fbd670e9be5e717276bc1baa8c74e2.jpg)


$z = 0$ 是 $f(z)$ 的可去奇点，从而

(图5.5)

适当补充 $f(0)$ 的定义后， $f(z)$ 

在如图5·5所示的闭矩形上解析。根据柯西定理得：

$$
\begin{array}{l} \int_ {- r} ^ {r} f (x) d x + i \int_ {0} ^ {\frac {1}{2}} f (r + i y) d y + \\ + \int_ {c} ^ {- r} f \left(x + \frac {1}{2} i\right) d x + i \int_ {\frac {1}{2}} ^ {0} f (- r + i y) d y = 0 \quad (\bullet) \end{array}
$$

类似于题8（8）有：

$$
\lim _ {r \rightarrow + \infty} \left[ i \int_ {0} ^ {\frac {1}{2}} f (r + i y) d y \right] = 0,
$$

$$
\lim _ {1 \rightarrow + \infty} \left[ i \int_ {\frac {1}{2}} ^ {0} f (- r + i y) d y \right] = 0,
$$

又 $\int_{-x}^{x}f\Big(x + \frac{i}{2}\Big)dx =$ 

$$
\begin{array}{l} = \int_ {- \pi} ^ {1} e ^ {\pi x + \frac {1}{2} x} - e ^ {- \pi x - \frac {1}{2} \pi i} d x \\ = \frac {1}{i} \int_ {- 1} ^ {1} e ^ {\pi x} + e ^ {- \pi x} d x \\ = \frac {1}{i} \int_ {- 1} ^ {1} e ^ {\pi x} + e ^ {- \pi x} d x + \frac {1}{2} \int_ {- 1} ^ {1} e ^ {\pi x} + e ^ {- \pi x}. \end{array}
$$

$$
- 0 + \frac {1}{2} \int_ {- \infty} ^ {\pi} \frac {e ^ {\pi x}}{1 + e ^ {2 \pi x}} d x = \frac {1}{4 \pi} \int_ {- 2 \pi 1} ^ {2 \pi 1} \frac {e ^ {\frac {t}{2}}}{1 + e ^ {t}} d t.
$$

由书中 $P.119(4.1')$ ,

$\int_{-\infty}^{\infty}\frac{e^{b u}}{1 + u} du = \frac{\pi}{\sin\pi b}$ 知：

$$
\lim _ {r \rightarrow + \infty} \int_ {- 2 \pi r} ^ {2 \pi r} \frac {e ^ {t}}{1 + e ^ {t}} d t = - \frac {\pi}{\sin \frac {\pi}{2}} \stackrel {:} {=} \pi .
$$

从而

$$
\lim _ {x \rightarrow + \infty} \int_ {- r} ^ {r} f (x + \frac {i}{2}) d x = \frac {1}{4}.
$$

因此在 $(\ast)$ 式中令 $r \to +\infty$ ，则有 $\int_{-\infty}^{+\infty} \frac{x}{e^{\pi x} - e^{-\pi x}} dx = \frac{1}{4}$ .

又由于 $e^{\pi x}-e^{-\pi x}$ 是偶函数，

故得： $\int_{0}^{+\infty}\frac{x}{e^{\pi x} - e^{-\pi x}} dx = \frac{1}{8}$ 

$$
\int_ {0} ^ {+ \infty} \frac {\sin^ {2} x}{x ^ {2}} d x.\tag{10}
$$

解：此积分显然收敛。

解法…：

$$
\begin{array}{l} \int_ {0} ^ {\infty} \sin^ {2} x d x = \int_ {0} ^ {\infty} 1 - \cos 2 x d x \\ = \int_ {0} ^ {\infty} 1 - \cos x d x. \end{array}\tag{:(*}
$$

令 $f(z)=\frac{1-e^{i z}}{z^{2}}$ ，考虑它沿如图5.2所示的闭围线积分。
由于 $f(z)$ 在所围区域上解析，故由柯西定理得：

$$
\begin{array}{l} \int_ {z} ^ {r} 1 - e ^ {- x} d x + \int_ {\Gamma_ {r}} 1 - e ^ {i z} d z + \\ + \int_ {- r} ^ {- z} 1 - e ^ {- x} d x + \int_ {\Gamma_ {z}} 1 - e ^ {i z} d z = 0 \end{array} \tag {*}
$$

在这里沿 $\Gamma$ 。及沿 $\Gamma_{\mathrm{r}}$ 的积分分别是按幅角减小及增加的方向取的。

考虑（ $\star \star$ ）式中第一个和第三个积分之和：

$$
\begin{array}{r l} \therefore & \int_ {- r} ^ {- s} \frac {1 - e ^ {i x}}{x ^ {2}} d x = \left| \int_ {c} ^ {r} \frac {1 - e ^ {- i x}}{x ^ {2}} d x, \right. \\ \therefore & \int_ {e} ^ {1} \frac {1 - e ^ {i x}}{x ^ {2}} d x + \int_ {- r} ^ {- s} \frac {1 - e ^ {i x}}{x ^ {2}} d x = \\ & = \int_ {s} ^ {s} 2 - (e ^ {i x} + e ^ {- i x}) d x = \end{array}
$$

$$
= 2 \int_ {a} ^ {r} \frac {1 - \cos x}{x ^ {2}} d x.
$$

现在求（ $*\ast$ ）式中第二个积分当 $r \to \infty$ 时的极限：

$$
\because \quad \left| \int_ {\Gamma_ {r}} \frac {d z}{z ^ {2}} \right| \leqslant \frac {\pi r}{r ^ {2}} = \frac {\pi}{r}, \quad \therefore \lim _ {r \rightarrow \infty} \int_ {\Gamma_ {r}} \frac {d z}{z ^ {2}} = 0;
$$

又依引理3.1。 $\lim_{z\to \infty}\int_{\Gamma_{\mathbf{r}}z^{2}}e^{\mathrm{i}z}dz = 0,$ 

故 $\lim_{r\to \infty}\int_{\Gamma_r}1 - e^{\frac{i}{z}}dz = 0.$ 

再求当 $\varepsilon \to 0$ 时 $\int_{\Gamma_e} \frac{1 - e^{1z}}{z^2} dz$ 的极限。当 $z \neq 0$ 时，

$$
\frac {1 - e ^ {1 z}}{z ^ {2}} = - \frac {i}{z} + \frac {1}{2 !} + \frac {1}{3 !} i z - \dots = - \frac {i}{z} + h (z),
$$

其中 $h(z)$ 在 $z = 0$ 解析。

故 $\int_{\Gamma_{\varepsilon}}\frac{1 - e^{i z}}{z^{2}} dz = \int_{\Gamma_{\varepsilon}}\left(-\frac{i}{z}\right)dz +$ $+\int_{\Gamma_{\varepsilon}}h(z)dz = -\pi +\int_{\Gamma_{\varepsilon}}h(z)dz.$ 

由于 $h(z)$ 在 $z = 0$ 解析，故在 $z = 0$ 的一个邻域内 $\left|h(z)\right| \leqslant M$ 

于是当 $\varepsilon$ 充分小时， $\left|\int_{\Gamma_{\varepsilon}}h(z)dz\right| \leqslant M\pi\varepsilon.$ 

从而 $\lim_{z\to 0}\int_{\Gamma_z}h(z)dz = 0.$ 于是在（**）式中令 $\varepsilon \rightarrow 0$ 

$r \rightarrow \infty$ 得;

$2\int_{0}^{\infty}\frac{1 - \cos x}{x^{2}} dx - \pi = 0$ ，即 $\int_0^\infty \frac{1 - \cos x}{x^2} dx = \frac{\pi}{2}$ 

故由（*）式得： $\int_{0}^{\infty}\sin^{2}x - dx = \frac{\pi}{2}$ 

解法二：考虑函数 $f(z) = \frac{\sin z}{z^2} e^{1z}$ ，积分路径仍如图5.2所示，由于 $f(z)$ 在所围的区域上解析，故由柯西定理得：

$$
\begin{array}{l} \int_ {e} ^ {r} \frac {\sin x}{x ^ {2}} e ^ {i x} d x + \int_ {\Gamma_ {r}} \frac {\sin z}{z ^ {2}} e ^ {i z} d z + \\ + \int_ {- 1} ^ {- r} \frac {\sin x}{x ^ {2}} e ^ {i x} d x + \int_ {\Gamma_ {e}} \frac {\sin z}{z ^ {2}} e ^ {i z} d z = 0. \end{array}
$$

$$
\begin{array}{r l} \int_ {e} ^ {x} \frac {\sin x}{x ^ {2}} e ^ {- x} d x + & \int_ {- \infty} ^ {- e} \frac {\sin x}{x ^ {2}} e ^ {! x} d x \\ = & 2 i \int_ {s} ^ {x} \frac {\sin x}{x ^ {2}} * e ^ {[ x - e ^ {- 1 x}}{2 i} d x \\ = & 2 i \int_ {s} ^ {x} \frac {\sin^ {2} x}{x ^ {2}} d x. \end{array}
$$

类似于解法一，有：

$$
\lim _ {t \rightarrow \infty} \int_ {\Gamma_ {1}} \frac {\sin z}{z ^ {2}} e ^ {1 z} d z
$$

$$
= \lim _ {r \rightarrow \infty} \frac {1}{2 i} \int_ {\Gamma_ {r}} \frac {e ^ {2 i z} - 1}{z ^ {2}} d z = 0.
$$

再求当 $\varepsilon \to 0$ 时， $\int \Gamma_{e} \frac{\sin z}{z^{2}} e^{i z} dz$ 的极限：

当 $z \neq 0$ 时， $\frac{\sin z}{z^2} e^{iz} = \frac{1}{z^2}\left(z - \frac{z^3}{3!} + \right.$ 

$$
\left. + \frac {z ^ {5}}{5 !} - \dots\right) \left(1 + i z + \frac {(i z) ^ {2}}{2 !} + \dots\right) = \frac {1}{z} + h (z),
$$

其中 $h(z)$ 在 $z = 0$ 解析，故类似于解法一，有：

$$
\lim _ {z \rightarrow 0} \int_ {\Gamma_ {z}} \sin z e ^ {i z} d z = - \pi i.
$$

于是在（*）式中令 $e \to 0$ ， $r \to \infty$ ，则得：

$$
2 i \int_ {0} ^ {\infty} \frac {\sin^ {2} x}{x ^ {2}} d x - \pi i = 0, \quad \therefore \int_ {0} ^ {\infty} \frac {\sin^ {2} x}{x ^ {2}} d x = \frac {\pi}{2}.
$$

(11) $\int_0^\infty \frac{\cos x - e^{-x}}{x} dx.$ 

解：考虑 $f(z) = \frac{e^{1z} - e^{-z}}{z}$ ， $z = 0$ 是 $f(z)$ 的可去奇点，从而适当补充 $f(0)$ 的定义后， $f(z)$ 在全平面解析，选择如图5.6所示的积分围线，则由柯西定理，得：

$$
\begin{array}{l} \int_ {0} ^ {\tau} \frac {e ^ {1 x} - e ^ {- x}}{x} d x + \int_ {\Gamma_ {r}} \frac {e ^ {1 z} - e ^ {- z}}{z} d z + \\ + \int_ {\tau} ^ {0} \frac {e ^ {- y} - e ^ {- i y}}{y} d y = 0. \end{array} \tag {*}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/51ac574c043b1b9767c969e6a1e3bcbb253d7a1738b8f34b4a56c88e39aee18e.jpg)


考虑 $(\ast)$ 式中第一个和第三个积分之和：


图5.6


$$
\begin{array}{l} \int_ {0} ^ {1} \frac {e ^ {1 x} - e ^ {- x}}{x} d x + \\ + \int_ {1} ^ {0} \frac {e ^ {- y} - e ^ {- i y}}{y} d y = \\ = 2 \int_ {0} ^ {1} \frac {\cos x - e ^ {- x}}{x} d x. \end{array}
$$

再估计第二个积分：

利用引理3.1即得 $\lim_{r\to \infty}\int_{r_1}e^{Iz}dz = 0.$ 

再作代换 $z_{1} = iz$ ，并利用引理3.1，得：

$$
\lim _ {r \rightarrow \infty} \int_ {\Gamma_ {1}} e ^ {- z} d z = \lim _ {r \rightarrow \infty} \int_ {\Gamma_ {1}, z _ {1}} e ^ {z _ {1}} d z _ {1} = 0,
$$

其中 $\Gamma_{\mathrm{r}}$ ，和 $\Gamma_{\mathrm{r}}$ 关于虚轴对称。

于是在 $(\ast)$ 式中令 $r \to \infty$ ，则有 $\int_{0}^{\infty} \frac{\cos x - e^{-x}}{x} dx = 0.$ 

(12) $\int_{0}^{\infty} \frac{dx}{1 + x^n}$ ，其中整数 $n \geqslant 2$ .

解. 当 $n \geqslant 2$ 时, 积分收敛。取积分围线如图5.7所示

$(r > 1). f(z) = \frac{1}{1 + z^n}$ 在扇形区域内有一阶极点 $e^{\frac{n}{n} i}$ , 且

$$
\operatorname{Res} (f, e ^ {\pi i}) = - \frac {1}{(1 + z ^ {n}) ^ {\prime}} \left| _ {i} = e ^ {\pi n} i = - \frac {e ^ {\pi n}}{n} \right.
$$

当 $argz = 0$ 时， $z = x (0 \leqslant x < \infty)$ ；

当 $argz = \frac{2\pi}{n}$ 时，令 $|z| = x$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/0afe2320719aa0a0c5f5b2dc5cf017c32416a35955837cb7b75ddc1d5effac85.jpg)


则 $z = xe^{\frac{2\pi i}{n}}(0 \leqslant x < \infty)$ ，由留数定

理有：

$$
\begin{array}{r l} & \int_ {0} ^ {r} \frac {d x}{1 + x ^ {n}} + \int_ {\Gamma_ {r}} \frac {d z}{1 + z ^ {n}} + \int_ {r} ^ {0} \frac {e ^ {- 2 \pi i}}{1 + x ^ {n}} e ^ {\overline {{z}} \pi i} d x = \\ & = 2 \pi i \operatorname{Res} (f, e ^ {- \frac {\pi}{n} i}) = - \frac {2 \pi i}{n} e ^ {- \frac {\pi}{n} i} \end{array}
$$

由此有： $\left(1 - e^{\frac{2\pi i}{n}}\right)\int_{0}^{r}\frac{dx}{1 + x^n} +\int \Gamma_r\frac{dz}{1 + z^n} =$ $= -\frac{2\pi i}{n} e^{\frac{\pi}{n} i}$ （*）

又 $\left|\int_{\Gamma_{r}}\frac{dz}{1 + z^{n}}\right| \leqslant \lim_{r^n - 1}^{2\pi r}$ ，而 $n \geqslant 2$ ， $\therefore \lim_{r \to \infty} \int_{\Gamma_r} \frac{dz}{1 + z^n} = 0.$ 故在（*）式中令 $r \to \infty$ ，则有

$$
\left(1 - e ^ {\frac {2 \pi i}{n}}\right) \int_ {0} ^ {\infty} \frac {d x}{1 + x ^ {n}} = - \frac {2 \pi i}{n} e ^ {\pi i}.
$$

从而 $\int_{0}^{\infty}\frac{dx}{1 + x^n} = \frac{-2\pi i}{n}\frac{e^{n}i}{n} = \frac{\pi}{n}\cdot \frac{2i}{n}$ $= \frac{\pi}{n}\sin \frac{\pi}{n}\cdot \frac{\pi}{n}$ 

$$
\int_ {0} ^ {\infty} \frac {\ln x}{x ^ {2} - 1} d x.
$$

解：考虑多值函数 $\frac{(\mathrm{Ln}z)^2}{z^2 - 1}$ ，取正实轴作割线，用 $f(z) = \frac{(\ln z)^2}{z^2 - 1}$ 表示在割线上沿取实值（即在正实轴上沿 $\arg z = 0$ ）的那个分枝，选取积分围线 $C(R, \bullet)$ ，

如图5.8所示， $f(z)$ 在 $C(R,\varepsilon ,\varepsilon^{\prime})$ $(0 <   \varepsilon ,\varepsilon^{\prime} <   \frac{1}{2},R > 1)$ 的内区域内有极点 $z = -1$ ，且 $\operatorname {Res}(f, - 1) =$ $= \lim_{z\to -1}[ (z + 1)f(z)] = \frac{\pi^2}{2}$ ，在割线上沿 $x = 1$ 是 $f(z)$ 的可去奇点，此外

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/c5e6fb8c8cc9d787a960846a8092b320ff0bc237010adf3b29e298c69b7f1859.jpg)


$f(z)$ 再无其它奇点。根据留数定理，得： 图5.8

$$
\begin{array}{r l} & {\int_ {a} ^ {R} f (x) d x + \int_ {C _ {R}} f (z) d z + \int_ {R} ^ {1 + s ^ {\prime}} f (x) d x +} \\ & {\qquad + \int_ {C _ {s ^ {\prime}}} f (z) d z + \int_ {1 - s ^ {\prime}} ^ {c} f (x) d x + \int_ {C _ {s}} f (z) d z =} \end{array}\tag{*}
$$

又当 $z \in C_{\varepsilon}$ , 时, 因为在正实轴下沿 $\arg z = 2\pi$ , $\ln z = 2\pi i + \lambda (\varepsilon')$ , 其中 $\lambda (\varepsilon') \to 0$ , 当 $\varepsilon' \to 0$ 时. 于是, 注意到在 $C_{\varepsilon}$ , 上, $z = \varepsilon' e^{1\theta} + 1$ , 故有

$$
\begin{array}{r l} & {\underset {e ^ {\prime} \to 0} {\lim} \int_ {C _ {e}} f (z) d z = \underset {s ^ {\prime} \to 0} {\lim} \int_ {C _ {e}} \frac {(\ln z) ^ {2}}{(z - 1) (z + 1)} d z} \\ & {\qquad = \underset {e ^ {\prime} \to 0} {\lim} \int_ {2 \pi} ^ {\pi} \frac {[ 2 \pi i + \lambda (s ^ {\prime}) ] ^ {2} i}{2 + e ^ {\prime} e ^ {i \theta}} d \theta = 2 \pi^ {3} i,} \end{array}
$$

故由（*）式得：

$$
\begin{array}{l} \int_ {e} ^ {R} \frac {\ln^ {2} x}{x ^ {2} - 1} d x - \int_ {e} ^ {R} \frac {(\ln x + 2 \pi i) ^ {2}}{x ^ {2} - 1} d x + 2 \pi^ {3} i + \\ + \left(\int_ {C _ {R}} + \int_ {C _ {i}}\right) f (z) d z = \pi^ {3} i \end{array}
$$

（* *）. 

又易知： $\lim_{z\to 0}\int_{C_e}f(z)dz = 0,\lim_{R\to \infty}\int_{C_R}f(z)dz = 0.$ 

故在（ $*\ast$ ）式中，令 $\varepsilon \to 0$ ， $R \to +\infty$ ，得：

$$
2 \pi^ {3} i - 4 \pi i \int_ {0} ^ {+ \infty} \frac {1 n ^ {2} x}{x ^ {2} - 1} d x = \pi^ {3} i.
$$

因此

$$
\int_ {0} ^ {+ \infty} \frac {1 n ^ {2} x}{x ^ {2} - 1} d x = \frac {\pi^ {2}}{4}.
$$

(14) 

$$
\int_ {- 1} ^ {1} \frac {d x}{\sqrt [ 3 ]{(1 - x) (1 + x) ^ {2}}}.
$$

解：考虑多值函数 $g(z)=\sqrt[3]{(1-z)(1+z)^{2}}$ ，显然它有枝点z=1和z=-1，而 $z=\infty$ 不是枝点，故在复平面上取线段 $[-1,1]$ 为割线，得一区域。在此区域内，可以把 $g(z)$ 分成解析分枝，取在割线的上沿为正值那一枝，此时规定在割线上沿取 $\arg(1+x)=0,\quad\arg(1-x)=0$ 。

作闭围线如图5.9所示，其中 $\Gamma_{z}$ 和 $\Gamma_{r}$ 分别是以-1和1为圆心，s为半径的圆， $\Gamma_{r}$ 是以0为圆心， $r$ 为半径的圆，在这里 $0 <   s <   1,r > 2$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/e3c540522fbe502525fecec12a7cb90a59cd43e405c8823f9edecd70f15d5a46.jpg)


如图5.9，当 $z$ 从上沿沿 $\Gamma_{\mathrm{e}}$ ，按顺时针方向转到下沿时， $\arg (1 - z)$ 减少 $2\pi$ ， $\arg (1 + z)$ 不变。因此 $g(z)$ 的幅角增加 $-\frac{2\pi}{3}$ ，故在割线的下沿：

图5.9

$$
g (x) = e ^ {- \frac {2 x}{8} i} \sqrt [ 3 ]{(1 - x) (1 + x) ^ {2}}.
$$

根据柯内定理，得

$$
\begin{array}{l} \left(1 - e ^ {2 x _ {i}}\right) \int_ {- 1 + \varepsilon} ^ {1 - \varepsilon} \frac {d x}{\sqrt [ 3 ]{(1 - x) (1 + x) ^ {2}}} + \left(\Gamma_ {r} + \right. \\ + \int_ {\Gamma_ {c}} + \int_ {\Gamma_ {e f}} \frac {d z}{g (z)} = 0. \end{array}\tag{*}
$$

其中沿 $\Gamma_{e}$ 及沿 $\Gamma_{s}$ ，的积分是按顺时针方向取的。沿 $\Gamma_{r}$ 的积分是按反时针方向取的。

$$
\left| \int_ {\Gamma_ {e ^ {\prime}}} \frac {d z}{g (z)} \right| \leqslant 2 \pi \varepsilon^ {3}, \quad \left| \int_ {\Gamma_ {e}} \frac {d z}{g (z)} \right| \leqslant 2 \pi \varepsilon^ {1}.
$$

所以当 $\varepsilon \to 0$ 时，上述两个积分都趋于零，故在（*）式中，令 $\varepsilon \mapsto 0$ ，得：

$$
\begin{array}{r l} & {\left(1 - e ^ {\frac {2 \pi i}{3}}\right) \int_ {- 1} ^ {1} \underbrace {\frac {d x}{3 ^ {\prime} (1 - x) (1 + x) ^ {2}}} _ {\text {现在计算}} = \int_ {\Gamma_ {1}} \frac {d z}{g (z)} (\ast \ast)} \\ & {\quad \text {现在计算} \int_ {\Gamma_ {1}} \frac {d z}{g (z)}.} \end{array}
$$

由于 $z = \infty$ 是 $\frac{1}{g(z)}$ 的一阶零点，故其留数为

$-\lim_{z\to\infty}\frac{z}{g(z)}$ ，于是显然有：

$$
\begin{array}{l}\int_ {\Gamma_ {1}} \frac {1}{g (z)} d z = 2 \pi i \operatorname{Res} \left[ \frac {1}{g (z)}, \infty \right]\\= 2 \pi i \left[ - \lim _ {z \rightarrow \infty} \frac {z}{g (z)} - \right] = - 2 \pi i \lim _ {x \rightarrow + \infty} \frac {x}{g (x)}.\end{array}
$$

现在来求 $g(x)$ 在正实轴上 $x > 1$ 处的表达式，由于在割线 $[-1, 1]$ 的上沿， $\arg(1 - x) = \arg(1 + x) = 0$ 。故在 $x > 1 - 124$ —

处， $\arg (1 - x) = -\pi$ ， $\arg (1 + x) = 0$ ，从而

$$
\begin{array}{r l} q (x) & = \frac {3}{\sqrt {1}} \left| (1 - x) (1 + x) ^ {2} \right| e ^ {i \frac {- a \cdot 8 (1 - x) + 2 a \cdot 8 (1 + x)}{3}} \\ & - \frac {3}{\sqrt {1}} (1 - x) (1 + x ^ {2}) e ^ {- \frac {\pi i}{3}}. \end{array}
$$

$$
\therefore \int_ {1 ^ {-}} \frac {1}{g (z)} d z = - 2 \pi i \lim _ {x \rightarrow + \infty} \frac {x}{g (x)} = - 2 \pi i e ^ {\pi i}
$$

于是由（ $*$ ）式得：

$\int_{-1}^{1}\frac{dx}{\sqrt[3]{(1 - x)(1 + x)^2}} = \frac{-2\pi ie^{\pi i}}{1 - e^{\frac{2\pi i}{3}}} = \frac{1}{\sqrt[3]{3}}.$ 

$$
\int_ {- 1} ^ {1} (x - \frac {d x}{2}) \sqrt {1 - x ^ {2}}. \tag {15}
$$

解：考虑多值函数 $g(z) = (z - 2)\sqrt{1 - z^2}$ 。在复平面上取线段[-1,1]作为割线，得一区域。在此区域内，可以把 $g(z)$ 分成解析分枝。取在割线上沿 $\sqrt{1 - x^2}$ 为正值的那枝，可规定 $\arg(1 - x) = 0$ ， $\arg(1 + x) = 0$ 。

取积分围线如图5.9所示。当 $z$ 从上沿沿 $\Gamma_{z}$ ，按顺时针方向转到下沿时， $\arg (1 - z)$ 减少 $2\pi$ ， $\arg (1 + z)$ 不变，因此 $g(z)$ 的幅角增加 $-\pi$ ，故在割线的下沿

$$
g (z) = (x - 2) \sqrt {1 - x ^ {2}} e ^ {- \pi i} = - (x - 2) \sqrt {1 - x ^ {2}}.
$$

根据留数定理，得：

$$
\int_ {- 1 + \varepsilon} ^ {1 - \varepsilon} \frac {d x}{(x - 2) \sqrt {1 - x ^ {2}}} + \int_ {1 - \varepsilon} ^ {- 1 + \varepsilon} \frac {d x}{(x - 2) \sqrt {1 - x ^ {2}}} +
$$

$$
\begin{array}{l} + \left(\int_ {\Gamma_ {e}} + \int_ {\Gamma_ {e ^ {\prime}}} + \int_ {\Gamma_ {r}}\right) - \frac {d z}{g (z)} \\ = 2 \pi i \operatorname{Res} \left[ - \frac {1}{g (z)}, 2 \right]. \end{array}\tag{*}
$$

|fū 

$$
\operatorname{Res} \left(- \frac {1}{g (z)}, 2\right) = \lim _ {z \rightarrow 2, \sqrt {1 - z ^ {2}}} \frac {1}{1 - z ^ {2}} = \frac {1}{\sqrt {3} e ^ {- \frac {\pi i}{2}}} = \frac {i}{\sqrt {3}}
$$

$$
\begin{array}{r l} & \int_ {- 1 + \varepsilon} ^ {1 - \varepsilon} \frac {d x}{(x - 2) \sqrt {1 - x ^ {2}}} + \int_ {1 - \varepsilon} ^ {- 1 + \varepsilon} - (x - 2) \frac {d x}{\sqrt {1 - x ^ {2}}} \\ & = 2 \int_ {- 1 + \varepsilon} ^ {1 - \varepsilon} \frac {d x}{(x - 2) \sqrt {1 - x ^ {2}}}. \end{array}
$$

因此，在（ $\ast$ ）式中，令 $\epsilon \to 0$ ，得：

$$
2 \int_ {- 1} ^ {1} \frac {d x}{(x - 2) \sqrt {1 - x ^ {2}}} = 2 \pi i \left(\frac {t}{\sqrt {3}}\right),
$$

即 $\int_{-1}^{1}\frac{dx}{(x - 2)\sqrt{1 - x^2}} = -\frac{\pi}{\sqrt{3}}.$ 

(16) $\int_{C} \frac{dz}{\sqrt{1 + z + z^2}}$ ，其中被积函数是有关多值函数的任一解析分枝，并且积分是沿圆 $|z| = 2$ 按反时针方向取的。

解：令 $f(z) = (1 + z + z^2)^{-\frac{1}{2}}$ ，在 $|z| < 2$ 内， $f(z)$ 有两个枝点 $z_1, z_2 = -\frac{1}{2} \pm \sqrt[3]{2} i$ 。作割线连结这两枝点，如图5.10 在割线的外部可以取解析分枝，在 $x > 2$ 时，若取 $\arg (1 + z + z^2) = 0$ 的那一解析分枝，则有

$$
\begin{array}{r l} \operatorname{Res} (f, \infty) & = - \lim _ {x \to + \infty} \frac {\dot {x}}{\sqrt [ 3 ]{1 + x ^ {2} + \frac {1}{2}}} e ^ {i \frac {\ar g (1 + k + \frac {k}{2})}{2 ^ {(n - 1)}}} \\ & \therefore \int_ {C} f (z) d z - 2 \pi i. \end{array}
$$

在 $x > 2$ 时，若取 $\arg (1 + x + x^2) = 2\pi$ 的那一解析分枝，则依同样方法，有 $\int_{C}f(z)dz = -2\pi i.$ 

9. 试由 $\int_{0}^{\infty} e^{-x^2} dx = \frac{1}{2}\pi$ . 证明：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/7bd54c93bc688b63622eb7d3c05446f91612924b26a4c9dfe588afaabb553e96.jpg)



图5.10


$$
\int_ {0} ^ {\infty} \cos r ^ {2} d r = \int_ {0} ^ {\infty} \sin r ^ {2} d r = \frac {\sqrt {2 \pi}}{4}, \tag {1}
$$

(2) $\int_{0}^{\infty} e^{-x^2} \cos 2h x dx = \frac{1}{2} \frac{\pi}{2} e^{-h^2}$ ，其中 $h > 0$ .

证：考虑 $e^{-z^2}$ ，取积分围线如图5.11所示，由柯西定理得： $\left(\int_{OA} + \int_{\Gamma_i} + \int_{B(0)} e^{-z^2} d\bar{z} \equiv 0\right)$ （*）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/02a8ed3b1c09491274027d7f274aad006399fad19edaabbe4d1fb9fc8ce58900.jpg)


$$
\begin{array}{r l} {\text {已知}} & {\underset {R \to \infty} {\lim}    \int_ {0} ^ {R} e ^ {- \frac {1}{\pi^ {2}}}   d x} \\ & {=  \int_ {0} ^ {\infty} e ^ {- x ^ {2}}   d x = \frac {\sqrt {\pi}}{2},} \end{array}
$$


图5.11


其次令 $z = \mathrm{Re}^{1\theta}, 0 \leqslant \theta \leqslant \frac{\pi}{4}$ ,

则 $\int_{R} = \int_{0}^{4} e^{-R^2} (\cos 2\theta + \sin 2\theta) i e^{i\theta} d\theta$ 

$$
\therefore \quad \left| \int_ {R} \right| \leqslant \int_ {0} ^ {4} e ^ {- R ^ {2}} \cos 2 \theta d \theta .
$$

作变换 $2\theta = \frac{\pi}{2} -\varphi$ ，则

$$
\begin{array}{l} \int_ {0} ^ {\pi} e ^ {- R ^ {\prime}} \text {   i.v.   } 2 \theta d \bar {\theta} = - \int_ {\frac {\pi}{2}} ^ {\pi} e ^ {- R ^ {2}} \text {   sin   } \varphi d \left( \begin{array}{c} \varphi \\ 2 \end{array} \right) \\ = \frac {1}{2} \int_ {0} ^ {\frac {\pi}{2}} e ^ {- R ^ {2}} \text {   sin   } \varphi d \varphi \leqslant \frac {1}{2} \int_ {0} ^ {\pi} e ^ {- 2 R ^ {2}} \varphi d \varphi \\ = \frac {\pi}{4 R ^ {2}} (1 - e ^ {- R ^ {2}}). \\ \therefore \lim _ {R \to \infty} \int_ {\Gamma_ {R}} e ^ {- z ^ {2}} d z = 0. \end{array}
$$

最后，设 $z$ 在BO上变动，令 $|z| = r$ ，则

$$
\begin{array}{l} z = r \left(\cos \frac {\pi}{4} + i \sin \frac {\pi}{4}\right) = \frac {1 + i}{\sqrt {2}} r, z ^ {2} = i r ^ {2}, \\ \therefore \int_ {B C} = \int_ {R} ^ {0} e ^ {- i r ^ {2}} \frac {1 + i}{\sqrt {2}} d r \\ = - \frac {1 + i}{\sqrt {2}} \int_ {0} ^ {R} (\cos r ^ {2} - i \sin r ^ {2}) d r. \end{array}
$$

故在（*）式中，令 $R \to \infty$ ，则有

$$
\frac {\sqrt {\pi}}{2} - \frac {1 + i}{\sqrt {2}} \left(\int_ {0} ^ {\infty} \cos r ^ {2} d r - i \int_ {0} ^ {\infty} \sin r ^ {2} d r\right) = 0
$$

即 $\int_0^\infty \cos r^2 dr - i\int_0^\infty \sin r^2 \mathrm{d}r = \frac{\sqrt{2}\tau}{4}(1 - i)$ .

比较两端的实部和虚部，得：

$$
\int_ {0} ^ {\infty} \cos r ^ {2} d r = \int_ {0} ^ {\infty} \sin r ^ {2} d r = \frac {\sqrt {2 \pi}}{4}.
$$

（2）考虑 $f(z) = e^{-\lambda^2}$ ，取如图5.12所示的矩形的边界作为积分围线，根据柯西定理，得：

$$
\begin{array}{r l} & \int_ {- R} ^ {R} e ^ {- x ^ {2}} d x + \int_ {R} ^ {- R} e ^ {- (x + n i) ^ {2}} d x + \\ & \quad + \left(\int_ {S _ {1}} + \int_ {S _ {2}}\right) e ^ {- z ^ {2}} d z = 0. \end{array}
$$

( * ) 

又 $\int_{-R}^{R} e^{-x^2} dx = 2 \int_{0}^{R} e^{-x^2} dx,$ 

故令 $R \to \infty$ ，并利用

$$
\int_ {0} ^ {\infty} e ^ {- x ^ {2}} d x = \frac {\sqrt {\pi}}{2},
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/a2765633de5161bf33ec73cc53ed08a4d0416ad5b593588150fb7d9ee04cd326.jpg)


得： $\lim_{R\to \infty}\int_{-R}^{R}e^{-x^2}dx = \sqrt{\pi}.$ 

图5.12

其次 $\int_{R}^{-R}e^{-(z + \mathrm{i}\mathrm{i})^2}dz = -\int_{-R}^{R}e^{-(x + \mathrm{i}\mathrm{i})^2}dx.$ 

$$
= - e ^ {h ^ {2}} \int_ {- R} ^ {R} e ^ {- x ^ {2}} e ^ {- 2 h l x} d x.
$$

故 $\lim_{R\to \infty}\int_{R}^{-R}e^{-z^2}dz = -e^{h^2}\int_{-\infty}^{\infty}e^{-x^2}e^{-2h|x}dx.$ 

另外在线段 $s_{1}$ 和 $s_{2}$ 上， $z=\pm R+iy\quad(0\leqslant y\leqslant h)$ 。

$\left|e^{-\angle 2}\right| = e^{-(R^2 - y^2)} \leqslant e^{h^2} e^{-R^2}$ （将 $y$ 换为它的最大值 $h$ ）.

故 $\lim_{R\to \infty}\int_{S_1}e^{-z^2}dz = \lim_{R\to \infty}\int_{S_2}e^{-z^2}dz = 0.$ 

从而在（ $*$ ）式中令 $R \to \infty$ ，则有

$$
\sqrt {\pi} - e ^ {h ^ {2}} \int_ {- \infty} ^ {\infty} e ^ {- x ^ {2}} e ^ {- 2 h! x} d x = 0.
$$

比较实部，得 $\int_{-\infty}^{\infty} e^{-x^2} \cos 2h \cdot dx = \sqrt{\pi} e^{-h^2}$ .

于是得 $\int_0^\infty e^{-x^2}\cos 2hxd x = \frac{\sqrt{\pi}}{2} e^{-h^2}.$ 

10. 试证：在定理5.1的条件下，如果 $\varphi(z)$ 在闭区域 $D$ 上解析，并且 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 及 $\beta_{1}, \beta_{2}, \cdots, \beta_{n}$ 分别是 $f(z)$ 在 $D$ 内的零点和极点，而其阶数分别是 $k_{1}, k_{2}, \cdots, k_{n}$ 及 $l_{1}, l_{2} \cdots l_{n}$ ，那么：

$$
\frac {1}{2 \pi i} \int_ {\mathrm{c}} \varphi (z) \frac {f ^ {\prime} (z)}{f (z)} d z = \sum_ {p = 1} ^ {m} k _ {p} \varphi (\alpha_ {p}) - \sum_ {q = 1} ^ {n} l _ {q} \varphi (\beta_ {q}).
$$

证：由于 $\alpha_{\mathfrak{p}}$ 为 $f(z)$ 的 $k_{\mathfrak{p}}$ 阶零点，故 $f(z)$ 在 $\alpha_{\mathfrak{p}}$ 的邻域内可写成

$$
f (z) = \left(z - \alpha_ {p}\right) ^ {k _ {p}} \cdot g (z), \quad \left(g \left(\alpha_ {p}\right) \neq 0, g (z) \right.
$$

从而 $\varphi(z)\frac{f'(z)}{f(z)} = \varphi(z)\left(\frac{k_{\mathrm{p}}}{z - \alpha_{\mathrm{p}}} +\frac{g'(z)}{g(z)}\right)$ ，其中

$g(\alpha_{\mathrm{p}}) \neq 0, \quad \frac{g'(z)}{g(z)}$ 在 $\alpha_{\mathrm{p}}$ 的邻域内解析。故点 $\alpha_{\mathrm{p}}$ 是函数

$\frac{f'(z)}{f(z)}$ 的一阶极点，显然 $\varphi(z)\frac{f'(z)}{f(z)}$ 在 $a_{p}$ 的留数等于 $k^{\mathrm{p}}\varphi(a^{p})$ 。

其次，由于 $\beta_{q}$ 为 $f(z)$ 的 $l_{1}$ 阶反点，故在 $\beta_{q}$ 的邻域内，有：

$$
f (z) = \frac {\Psi (z)}{(z - \beta_ {q}) ^ {- 1 q}} \quad (\Psi (\beta_ {1}) \neq 0, \Psi (z) \text {解析}),
$$

从而 $\varphi(z) - \frac{f'(z)}{f(z)} = \varphi(z)\left(-\frac{l_{q}}{z - \beta_{q}} + \frac{\Psi'(z)}{\Psi(z)}\right)$ ，其中 $\Psi(\beta_{q}) \neq 0$ ， $\frac{\Psi'(z)}{\Psi(z)}$ 在 $\beta_{q}$ 的邻域内解析，故点 $\beta_{q}$ 是函数 $\varphi(z)\frac{f'(z)}{f(z)}$ 的一阶极点，显然留数等于 $-l_{q}\varphi(\beta_{q})$ 。于是根据留数定理，得：

$$
\begin{array}{l} \frac {1}{2 \pi i} \int_ {\mathbb {Z}} \varphi (z) \frac {f ^ {\prime} (z)}{f (z)} d z \\ = \sum_ {p = 1} ^ {\infty} k _ {i} \varphi (\alpha_ {p}) - \sum_ {q = 1} ^ {n} l _ {q} \sum l _ {q} \varphi (\beta_ {q}). \end{array}
$$

11. 应用儒歇定理, 求下列方程在 $|z| < 1$ 内根的个数:

(1) $z^{8}-4\dot{z}^{6}+z^{2}-1=0;$ 

(2) $z^4 - 5z + 1 = 0$ ; 

(3) $z = \varphi(z)$ , 在这里 $\varphi(z)$ 在 $|z| \leqslant 1$ 上解析, 并且 $|\varphi(z)| < 1$ .

解（1）令 $f(z) = z^8 - 4z^5$ ， $g(z) = z^2 - 1$ ，在 $|z| = 1$ 上， $|f(z)| \geqslant |4z^5| - |z^8| = 3$ ， $|g(z)| \leqslant 2$ ，故所给方程在 $|z| < 1$ 内根的个数与方程 $f(z) = 0$ 在 $|z| < 1$ 内根的个数相同。而 $z^8 - 4z^5 = z^5 (z^3 - 4) = 0$ 在 $|z| < 1$ 内有五个根。（ $z = 0$ 是五重根），故原方程在 $|z| < 1$ 内有五个根。

(2) 令 $f(z) = -5z$ , $g(z) = z^4 - 1$ , 在 $|z| = 1$ 上,$|f(z)|=5,\quad|g(z)|\leqslant2$ ，故所给方程在 $|z|<1$ 内根的个数与 $f(z)=0$ 在 $|z|<1$ 内根的个数相同，而 $f(z)=0$ 在 $|z|<1$ 内只有一个根，故原方程在 $|z|<1$ 内有一个根。

（3）令 $f(z) = z$ ，则在 $|z| = 1$ 上， $|f(z)| = 1$ ，而 $|\varphi(z)| < 1$ ，故方程 $z = \varphi(z)$ 与方程 $f(z) = 0$ 在 $|z| < 1$ 内有相同个数的根。从而 $z = \varphi(z)$ 在 $|z| < 1$ 内有一个根。

12. 试用高歇定理证明代数基本定理：每一个 $n$ 次多项式都有 $n$ 个等点。

证：设多项式为

$$
F (z) = a _ {0} + a _ {-} z + \dots + a _ {n - 1} z ^ {n - 1} + a _ {n} z ^ {n}, \quad n > 0.
$$

$a_{n} \neq 0$ ，及 $f(z) = a_{n}z^{n}$ .

$$
g (z) = a _ {0} + a _ {1} z + \dots + a _ {n - 1} z ^ {n - 1}.
$$

首先， $f(z)$ 有 $\pmb{n}$ 个零点，以原点为心， $R > 1$ 为半径的圆，作为儒歇定理中的闭围线 $c$ ，则在 $c$ 上：

$$
\begin{array}{r l} & {\mid f (z) \mid = \mid a _ {n} \mid R ^ {n}.} \\ & {\mid g (z) \mid \leqslant \mid a _ {0} \mid + \mid a _ {1} \mid R + \dots + \mid a _ {n - 1} \mid R ^ {n - 1}} \\ & {\quad <   (\mid a _ {0} \mid + \mid a _ {1} \mid + \dots + \mid a _ {n - 1} \mid) R ^ {n - 1},} \end{array}
$$

取 R，使 $R > \frac{|a_{0}| + |a_{1}| + \cdots + |a_{n-1}|}{|a_{n}|}$ ，则在 c 上有 $|g(z)| < |f(z)|$ 。所以由儒歇定理，知 $F(z) = f(z) + g(z)$ 有 n 个零点。

## 第六章 保形映照

1. 如果单叶解析函数 $w = f(z)$ 把 $z$ 平面上可求面积的区域 $D$ 映照成 $w$ 平面上的区域 $D^{*}$ ，证明 $D^{*}$ 的面积是

$$
A = \iint_ {C} | f ^ {\prime} (z) | ^ {2} d x d y _ {\circ}
$$

证：∵ $f(z)$ 是单叶解析函数，∴ $f'(z) \neq 0$ ，

从而 $|f'(z)| \neq 0 (Z \in \overline{D})$ ， $C - R$ 条件，得：

$$
\begin{array}{r l} \frac {\partial (u , v)}{\partial (x , y)} & = \left| \begin{array}{l l} \frac {\partial u}{\partial x} & \frac {\partial u}{\partial y} \\ \frac {\partial v}{\partial x} & \frac {\partial v}{\partial y} \end{array} \right| = \left| \begin{array}{l l} \frac {\partial u}{\partial x} & \frac {\partial u}{\partial y} \\ - \frac {\partial u}{\partial y} & \frac {\partial u}{\partial x} \end{array} \right| \\ & = \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial u}{\partial y}\right) ^ {2} = | f ^ {\prime} (z) | ^ {2} \neq 0 \end{array}
$$

于是按二重积分的变量替换公式，可得 $D^{*}$ 的面积

$$
A = \int_ {D} \int d u d v = \int_ {D} \frac {\partial (u , v)}{\partial (x , y)} d x d y = \int_ {D} \int | f ^ {\prime} (z) | ^ {2} d x d y.
$$

2. 如果函数 $f(z)$ 在可求面积的区域 $D$ 内单叶解析，并且满足条件 $|f(z)| \leqslant 1$ ，证明： $\iint_{D} |f'(z)|^2 dx dy \leqslant \pi$ .

证：设 $w = f(z)$ 将 $\pmb{z}$ 平面上区域 $D$ 映照成 $\pmb{w}$ 平面上的区域 $D^{*}$ ，由于 $|w| \leqslant 1$ ，故 $D^{*}$ 的面积 $A \leqslant \pi$ ，因此由上题知：

$$
\iint_ {D} | f ^ {\prime} (z) | ^ {2} d x d y \leqslant \pi .
$$

3. 如果函数 $f(z)$ 在 $z = 0$ 解析，并且， $f'(0) \neq 0$ ，证明 $f(z)$ 在 $z = 0$ 的一个邻域内单叶。

证法一：不妨假定 $f(0) = 0$ （如 $f(0) = a$ ，而 $a \neq 0$ ，可令 $F(z) = f(z) - a$ ，于是 $F(z)$ 满足题中所设条件，且 $F(z)$ 和 $f(z)$ 同时具备或同时不具备单叶性），因 $f'(0) \neq 0$ ，故 $z = 0$ 是 $f(z)$ 的一阶零点，由零点的孤立性，必可找到一个以 $z = 0$ 为心以 $\rho$ 为半径的圆 $C$ ，其内区域为 $G$ ，使得在圆 $C$ 上 $f(z) \neq 0$ ，在闭区域 $\hat{G}$ 上 $f(z)$ 解析，在 $G$ 内 $f(z)$ 除 $z = 0$ 外无其它零点。用 $m$ 表示 $|f(z)|$ 在 $C$ 上的下确界，显然 $m > 0$ 。

因 $f(z)$ 在 $z = 0$ 连续，且 $f(0) = 0$ ，故存在 $\rho'$ ，使当 $|z| < \rho'$ 时，有 $|f(z)| < m$ ，选取 $\rho'' < min(\rho, \rho')$ ，则在 $D: |z| \leqslant \rho''$ 上， $|f(z)| < m$ 。

我们来证明 $w = f(z)$ 在 $D$ 内单叶，令 $D_{1} = f(D)$ ，任取 $w_{1} \in D_{1}$ ，必有 $w_{1} = f(z_{1}), z_{1} \in D, |w_{1}| < m$ 。则在圆 $C$ 上， $|f(z)| \geqslant m > |w_{1}|$ ，而 $f(z) - w_{1}$ 和 $f(z)$ 都在闭区域 $\overline{G}$ 上解析，故由儒歇定理，在 $G$ 内 $f(z) - w_{1}$ ，和 $f(z)$ 的零点个数相同。因而 $f(z) - w_{1}$ 在 $D$ 内只有一个零点 $z_{1}$ ，也就是说，对于每一个 $w_{1} \in D_{1}$ 有唯一的 $z_{1} \in D$ 与其对应，所以 $w = f(z)$ 在 $D: |z| \leqslant \rho^{n}$ 内单叶。

证法二：∵ $f(z)$ 在 z=0 解析，且不妨假设 $f(0)=0$ .
∴ 在 $|z| < r$ 内有 $f(z) = \sum_{n=1}^{\infty} a_n z^n$ ,

且 $f^{\prime}(z) = \sum_{n = 1}^{\infty}na_{n}z^{n - 1}$ 在 $|z| < r$ 内绝对收敛，因此当 $0 < \rho < r$ 

时， $\sum_{n = 1}^{\infty}n|a_n|\rho^{n - 1} = |a_1| + \sum_{n = 2}^{\infty}n|a_n|\rho^{n - 1}$ 收敛。

又∵ $f'(0)\neq0,\quad\therefore a_{1}\neq0$ ，于是存在充分小的 $\rho_{0}>0$ 使得 $\sum_{n=2}^{m}n|a_{n}|\rho_{0}^{n-1}<|a_{1}|$ 

从而对于在 $|z| < \rho_0$ 内任意两个不同的点 $z_1$ 和 $z_2$ ，均有

$$
\left| f \left(z _ {1}\right) - f \left(z _ {2}\right) \right| = \left| \sum_ {n = 0} ^ {\infty} a _ {n} \left(z _ {1} ^ {n} - z _ {2} ^ {n}\right) \right|
$$

$$
= \left| z _ {1} - \dot {z} _ {2} \right| \left| a _ {1} + \sum_ {n = 2} ^ {\infty} a _ {n} \left(z _ {1} ^ {n - 1} + z _ {1} ^ {n - 2} z _ {2} + \dots + z _ {1} ^ {n - 1}\right) \right|
$$

$$
\geqslant \left| z _ {1} - z _ {2} \right| \left[ \left| a _ {1} \right| - \sum_ {n = 2} ^ {\infty} \left| a _ {n} \right| n \rho_ {0} ^ {n - 1} \right] > 0,
$$

即 $f(z_{1}) \neq f(z_{2})$ ，故 $f(z)$ 在 $z = 0$ 的一个邻域 $|z| < \rho_{0}$ 内单叶。

4. 如果 $f(z)$ 在区域 $D$ 内解析，不为常数，且没有零点，证明 $|f(z)|$ 不可能在 $D$ 内达到最小值。

证：由于 $f(z)$ 在 $D$ 内解析，且无零点，故 $g(z) = \frac{1}{f(z)}$ 在区域 $D$ 内解析，假定 $|f(z)|$ 在区域 $D$ 内达到最小值，则 $|g(z)| = \frac{1}{|f(z)|}$ 在区域 $D$ 内必达到最大值，因此由最大模原理， $g(z)$ 在 $D$ 内恒为常数，从而 $f(z) = \frac{1}{g(z)}$ 在 $D$ 内也恒为常数，这与已知条件矛盾，因此 $|f(z)|$ 在 $D$ 内不可能达到最小值。

5. 设 $f(z)$ 在 $|z| \leqslant a$ 上解析，在圆 $|z| = a$ 上有 $|f(z)| > m$ ，并且 $|f(0)| < m$ ，其中 $a$ 及 $m$ 都是有限正数，证明 $f(z)$ 在 $|z| < a$ 内至少有一零点。

证：反证法，假定 $f(z)$ 在 $|z| < a$ 内无零点，由于 $f(z)$ 在 $|z| \leqslant a$ 上解析，故 $|f(z)|$ 在其上连续，从而 $|f(z)|$ 在其上可达到最小值，又由于在 $|z| = a$ 上 $|f(z)| > m$ ，而 $|f(0)| < m$ ，故 $f(z)$ 不为常数且 $|f(z)|$ 在 $|z| < a$ 内达到最小值，但这与4题结果矛盾，因此 $f(z)$ 在 $|z| < a$ 内至少有一个零点。

6. 设在 $|z| < 1$ 内， $f(z)$ 解析，并且 $|f(z)| < 1$ ，但 $f(a) = 0$ ，其中 $|a| < 1$ 。证明：在 $|z| < 1$ 内，有不等式

$$
\left| f (z) \right| \leqslant \left| \frac {z - a}{1 - a z} \right|.
$$

证：考虑函数 $w=\varphi(z)=\frac{z-\alpha}{1-\alpha z}$ ，它在 $|z|<1$ 内解析，
把 $|z|<1$ 保形映照为 $|w|<1$ ，且 $\varphi(\alpha)=0$ ，其反函数 $z=\varphi^{-1}(w)$ 在 $|w|<1$ 内解析，把 $|w|<1$ 映照成 $|z|<1$ ，且有 $\varphi^{-1}(0)=\alpha$ ，考虑 $|w|<1$ 内的复合函数 $F(w)\equiv f[\varphi^{-1}(w)]$ ，它是解析的，并且， $F(0)\equiv f[\varphi^{-1}(0)]=f(\alpha)=0$ ，当 $|w|<1$ 时， $|F(w)|=|f[\varphi^{-1}(w)]|=|f(z)|<1$ ，由希瓦尔兹引理，可知 $|F(w)|\leqslant|w|$ ，从而 $|f(z)|\leqslant\left|\frac{z-\alpha}{1-\alpha z}\right|$ 

7. 应用希瓦尔兹引理，证明：把 $|z| < 1$ 变为 $|\omega| < 1$ ，且把 $\alpha$ 变为0的双方单值保形映照一定有下列形状

$$
w = e ^ {1 \theta} \frac {z - a}{1 - a z},
$$

这里 $\theta$ 是实常数， $\alpha$ 是满足 $|\alpha| < 1$ 的复常数。

证：设所求的满足条件的映照为 $f(z)$ 作映照 $w = \varphi (z) = \frac{z - \alpha}{1 - a z}$ ，由书中P.147(2)可知，它将 $|z| <   1$ 双方单值保形映照为 $|w| <   1$ ，且 $\varphi (\alpha) = 0$ ，因此它的逆映照 $z = \varphi^{-1}(w)$ 将 $|w| <   1$ 双方单值保形映照为 $|z| <   1$ ，且 $\varphi^{-1}(\alpha) = 0.$ 作 $\xi = F(w) = f[\varphi^{-1}(w)]$ ，它将 $|w| <   1$ 双方单值保形地映照成 $|\xi | <   1$ ，且 $F(0) = 0$ ，故由希瓦尔兹引理可知，当 $|w| <   1$ 时，有：

$$
\mid F (w) \mid \leqslant \mid w \mid\tag{1}
$$

又 $w = F^{-1}(\zeta)$ 将 $|\zeta| < 1$ 双方单值保形地映照为 $|w| < 1$ ，且 $F^{-1}(0) = 0$ ，故由希瓦尔兹引理可知，当 $|\zeta| < 1$ 时，有 $|F^{-1}(\zeta)| \leqslant |\zeta|$ ，于是，相应地，当 $|w| < 1$ 时，有

$$
| w | \leqslant | F (w) |\tag{2}
$$

由（1）和（2）得：当 $|w| < 1$ 时， $|F(w)| = |w|$ 。从而由希瓦尔兹引理得 $F(w) = e^{1\theta}w$ ，换为变量 $z$ ，即得 $f(z) = e^{1\theta}\frac{z - \alpha}{1 - \alpha z}$ 它就是所求的映照。

8. 试作保形映照：

（1）把带形区域 $\pi<y<2\pi$ 映照成上半平面；

（2）把去掉上半虚轴的复平面映照成上半平面。解：（1）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/a1d8313cab0261a698051fa7ff83805137d38dbcca882214a582bde2de4d81e5.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/9c85d9d022c44a5d9a8e53efc1a48288fff8c7922fffe8a6259cce3fe0697ba0.jpg)



图6.1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/f098114b247a892e7a4ed2149713683c718da571dc375ed4084b9e8e4a7e063b.jpg)


故 $w - e^{1} = e^{n - \pi i} = -e^{\pi}$ 即为所求。

(2) 下图中 $z_{1}$ 改成 $z_{1} = e^{-\frac{\pi}{2} i} z, \frac{\pi}{2} < \arg z < \frac{5\pi}{2} + 2\pi$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/271925d7186603f4764ce0c060080b255f76567ee40778eb8a02653b235fc531.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/df9c6767702c9efaa0f055563072ac020a14fd891b526d7b2c86c4cd372497b9.jpg)



图6.2


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/be49ff7c3b10b57cb46065565d5d59f30d7fe8b9fb4481084f166c72c58f850d.jpg)


故 $w = e^{-\frac{\pi}{4} i}(\sqrt{z})_0$ 即为所求，其中 $(\sqrt{z})_0$ 取当 $z = 1$ 时 $(\sqrt{1})_0 = 1$ 的那一枝。

9. 函数 $w = z^2$ 及 $z = \sqrt{w}$ 分别把 $x = c_1, y = c_2$ 及 $u = c_3, v = c_4$ 映照成 $z$ 平面及 $w$ 平面上的什么曲线？这里 $u$ 及 $v$ 是 $w$ 的实部及虚部， $c_1, c_2, c_3$ 及 $c_4$ 是实常数。

$$
\begin{array}{r l} \text { 解: } & w = u + i v = (x + i y) ^ {2} = x ^ {2} - y ^ {2} + 2 i x y \\ & \therefore u = x ^ {2} - y ^ {2}, \qquad v = 2 x y. \end{array}
$$

从而

$$
x = c _ {1} \xrightarrow {\boldsymbol {w} = z ^ {2}} \left\{ \begin{array}{l l} v ^ {2} - = 4 c _ {1} ^ {2} (u - c _ {1} ^ {2}), & c _ {1} \neq 0, \\ u \leqslant 0, & v = 0, \quad c _ {1} = 0. \end{array} \right.
$$

$$
\begin{array}{r l} & y = c _ {2} \xrightarrow {w = z ^ {2}} \left\{ \begin{array}{l l} v ^ {2} = 4 c _ {2} ^ {2} (u + c _ {2} ^ {2}), & c _ {2} \neq 0; \\ u \geqslant 0, & v = 0, \quad c _ {3} = 0. \end{array} \right. \\ & u = c _ {3} \xrightarrow {z = \sqrt {w}} \left\{ \begin{array}{l l} x ^ {2} - y ^ {2} = c _ {3}, & c _ {3} \neq 0; \\ x ^ {2} - y ^ {2} = 0, & c _ {3} = 0. \end{array} \right. \\ & u = c _ {4} \xrightarrow {z = \sqrt {w}} \left\{ \begin{array}{l l} 2 x y = c _ {4}, & c _ {4} \neq 0; \\ x y = 0, & c _ {4} = 0. \end{array} \right. \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/24f62ad304cf90a9c1f806d8b10059fda11f373d94d18e32d4ba6c4dd61bb49c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/20669b1ffa78a889d5e868fb57c2bd60428dd45fc8a6c292ca2ef158e764fde5.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/a3b70ac3463f983df6edd72e583c95ff773298f0035d80af7c806535d99256f2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/444dc8df37fb30f02cf0e570cd700e8ce51c372613ec94e86f51d846e5cea642.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/aaad696328c27846c110fedacc418e631b8c5ec48c70b54c0106eaf27e6ba7b6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/4bf0b6e3366df743a93734550cccb5721a7640a7e2d789ddbab7fb031433b623.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/7c56ffcd1e6937f321d733afb5fc94ee49899ba5adb54a299ccea3d5fd3ee1fb.jpg)



图6.3


10. 试作保形映照：

（1）把双曲线 $x^{2} - y^{2} = 1$ 两枝之间的区域映照成上半平面；

(2) 把抛物线 $v^{*}=4(u+1)$ 左方的区域映照成上半平面，

解：（1）见图6.3

故

$w = -i\left(\frac{z}{\sqrt{2}} + \sqrt{\frac{z^2}{2} - 1}\right)^2$ 即为所求：

(2) 见图6.4.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/c3e8015cabea90bc4203739180173c427a8d82d5b599378b08296152b814b77a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/9c97fadb4083041744b2b9b57fcbc2419bc5abb6705975e3ee144cf0c853c3f7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/b1ff034e89bb64ab71dc9bbb25b8839bb9e18de3db9c3d70f3297bed76d331ab.jpg)



图6.4


故 $z = z_{1} - i = (\sqrt{w})_0 - i$ 即为所求 $(0 < \arg w < 2\pi)$ .

11. 试把圆盘 $|z| < 1$ 保形映照成半平面 $\operatorname{Im} w > 0$ ，并且将点 $-1, 1, i$ 映照成 $(1) \infty, 0, 1$ ；或 $(2) - 1, 0, 1$ .

解：(1) $w=k\frac{z-1}{z+1}$ 把 $1\to0,-1\to\infty$ ，故它把单位圆周映照成实轴。又按 $i\to1$ 来选择k，则必把 $|z|<1$ 映照为 $1mw>0$ 由 $1=k\frac{i-1}{i+1}$ ，得k=-i，故 $w=i\frac{1-z}{1+z}$ 即为所求。

(2) $\because (-1, 1, z, i) = (-1, 0, w, 1)$ . 

$$
\therefore \frac {z + 1}{z - 1}: \frac {i + 1}{i - 1} = \frac {w + 1}{w}: \frac {1 + 1}{1}.
$$

由此得 $w=\frac{z-1}{(2i-1)z+(2i+1)}$ ，此即为所求。

12. 试把 $\operatorname{Im} z > 0$ 保形映照成 $\operatorname{Im} w > 0$ ，并且把点

(1) -1, 0, 1; 或 (2) ∞, 0, 1 映照成 0, 1, ∞.

解：（1）∵ $(-1,0,z,1)=(0,1,w,\infty)$ 

$$
\therefore \quad \frac {z + 1}{z}: \frac {1 + 1}{1} = \frac {w}{w - 1}.
$$

由此得 $w = \frac{z + 1}{-z + 1}$ ，此即为所求。

(2) $\because (\infty, 0, z, 1) = (0, 1, w, \infty)$ . 

∴ $\frac{1}{z} = -\frac{w}{w-1}$ ，∴ $w = \frac{1}{1-z}$ 此即为所求。

13. 试作一单叶解析函数 $w = f(z)$ 把 $|z| < 1$ 映照成 $|w| < 1$ ，并且使 $f(0) = \frac{1}{2}$ ， $f'(0) > 0$ .

解：设 $w = f(z) = e^{i\theta}\frac{z - a}{1 - az} (|a| < 1)$ ，将 $|z| < 1$ 映照成 $|w| < 1$ ，由 $f(0) = \frac{1}{2}$ 得 $\frac{1}{2} = -ae^{i\theta}$ ，又 $f'(z) = e^{i\theta}\frac{1 - |a|^2}{(1 - az)^2}$ 。故由 $f'(0) > 0$ ，得 $e^{i\theta}(1 - |a|^2) > 0$ 。但已知 $|a| < 1$ ，故 $e^{i\theta} = 1$ 。从而 $\theta = 0$ ，因此， $a = -\frac{1}{2}$ ，故 $w = \frac{2z + 1}{z + 2}$ 即为所求。

14. 证明 $z_{1}$ 及 $z_{2}$ 是关于圆 $C: \left|\frac{z - z_{1}}{z - z_{2}}\right| = k.$ $(0 < k \neq 1)$ 的对称点。

证法一：参见书 $P$ ，146例.

证法二，令 $z = x + iy, z_n = x_n + iy_n, (n = 1,2)$ 代入圆方程 $\left|\frac{z - z_1}{z - z_2}\right| = k$ （ $0 < k \neq 1$ ）得：

$$
\left(x - \frac {x _ {1} - k ^ {2} x _ {2}}{1 - k ^ {2}}\right) ^ {2} + \left(y - \frac {y _ {1} - k ^ {2} y _ {2}}{1 - k ^ {2}}\right) ^ {2} =
$$

$$
= \frac {k ^ {2} \left[ (x _ {1} - x _ {2}) ^ {2} + (y _ {1} - y _ {2}) ^ {2} \right]}{(1 - k ^ {2}) ^ {2}}
$$

即 $|z - z_0| = \rho$ ，其中 $z_0 = \frac{z_1 - k^2z_2}{1 - k^2}, \rho = \frac{k|z_1 - z_2|}{1 - k^2}$ 因为

$$
\left| z _ {1} - z _ {0} \right| = z _ {1} - \frac {z _ {1} - k ^ {2} z _ {2}}{1 - k ^ {2}} = \frac {k ^ {2} z _ {2} - k ^ {2} z _ {1}}{1 - k ^ {2}} = \frac {k ^ {2} (z _ {2} - z _ {1})}{1 - k ^ {2}}
$$

$$
\left| z _ {2} - z _ {0} \right| = z _ {2} - \frac {z _ {1} - k ^ {2} z _ {2}}{1 - k ^ {2}} = \frac {z _ {2} - z _ {1}}{1 - k ^ {2}}
$$

所以， $|z_1 - z_0|\cdot |z_2 - z_0| = \frac{k^2}{(1 - k^2)^2}|z_2 - z_1|^2 = \rho^2$ 因此 $z_{1}$ 和 $z_{2}$ 是关于圆

$\left| \begin{array}{l} z - z_{1} \\ z - z_{2} \end{array} \right| = k (0 < k \neq 1)$ 的对你点。

15. 在圆盘 $|z| < 1$ 中除去实轴上的半闭区间 $\left(\frac{1}{2}, 1\right)$ 得一区域，试把这一区域保形映照成圆盘 $|w| < 1$ 。

解：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/7ef3e3abba6a3dfc8687a12af47f088bedd1ec90362d3ae0f378e330d7763f88.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/b80fa58fd8cfa1b58404f553fb5fb7f1a96c9f39e5153f290da81235d5fa8be4.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/7a8f9d7194212fb1f9223a20568e989bd4aec52a586bff6f5684e52f6fea90f8.jpg)


图6.5.（图中的 $\sqrt{1} = 1$ 应为 $\sqrt{-1} = i$ ）

故 $w = \frac{(z_2 + 1)^2 - (z_2 - 1)i}{(z_2 + 1)^2 + (z_2 - 1)i}$ 即为所求，其中 $z_{2} = \sqrt{\frac{2z - 1}{2 - z}}$ 

16. 试作保形映照：

(1) 把 $|z| < 1$ 及 $|z - 1| < 1$ 的公共部分映照成 $|w| < 1$ ;

(2) 把扇形 $0 < \operatorname{Arg} z < a (< 2\pi)$ , $|z| < 1$ 映照成 $|w| < 1$ ;

(3) 把圆环 $0 < a < |z| < b$ 除去实轴上的区间 $(a, b)$ . 而得的区域映照成 $|w| < 1$ ;

(4) 把圆 $\left|z\right|=2$ 及 $\left|z-1\right|=1$ 所夹的区域映照成 $\left|w\right|<1$ ;

(5) 把圆 $|z| < 1$ 映照成带形 $0 < v < 1$ ，并把 $-1, 1, i$ 映照成 $\infty, \infty, i$ .

解（1）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/c11375e1f96cd3ef7cb5bc8c5aae8585b17a3c709dd27573c5b3c005b43dbde9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/21dde4d5db357486b0b93ad3263d5d30f03ce3ea5e162fc066678dfca7ef9983.jpg)


$$
\begin{array}{r l} & {\text {取} z _ {2} = 1 \text {时，对应}} \\ & {z _ {3} = 1 \text {的那一枝}} \end{array}
$$

图6.6

故 $w = \frac{z_1^{\frac{3}{2}} + i}{z_1^{\frac{3}{2}} - i}$ 即为所求，其中 $z_{1} = \frac{z - \left(\frac{1}{2} - \frac{i\sqrt{3}}{2}\right)}{z - \left(\frac{1}{2} + \frac{i\sqrt{3}}{2}\right)}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/c99f76ece9e6fbc81a6ab98e3746ac9ebe6d7c94485e86fcd0cea6aed037a0bd.jpg)



图6.7


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/2a51784f898a4be7c8ae1fa7ad70f4aaba74bc28e9cd8d9a7b1508430ebfc1bf.jpg)



图6.8


(2) 见图6.7

故 $w=\frac{\left(z^{\alpha}+1\right)^{2}-i\left(z^{\alpha}-1\right)^{2}}{\pi}$ 即为所求。

（3）见第七章解答。

(4) 见图 6.8

故 $w = \begin{array}{l} e^{\frac{2\pi i z}{z - 2}} - i \\ e^{\frac{2\pi i z}{z - 2}} + i \end{array}$ 即为所求。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/62861fd29c69aae851a758476f55b69736aa9bcb5a7fdf6a310bb698b9403a22.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/491a8c819ceec9b3951bf97d52f7abca59df0ec9c46e47e616a7402867e54857.jpg)


$\frac{z_{2}=l_{0}z_{1}}{r^{2}\text{主变}}$ $\left( \begin{array}{c}0\rightarrow \infty \\ 0\rightarrow \infty \\ -1\rightarrow \infty \end{array} \right)$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/56e639e83901fa8d897be9a2db347a8355c016740e7ccefa3dfb0c63f388a596.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/786be6cd45a5d46f69cff49714052212a2760754ad0d1b59e0399816a218992c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/fd61ea085f91df8af6d47925b6ab80c68204f01ab48d4aca989a8f6572819b05.jpg)


在以正实轴作割线的区 图6.9 上图一排中式子改为
域内分成的解析分枝中，点
1 上沿取 $\ln 1 = 0$ 的分枝 $z_{1}=e^{-\frac{\pi}{2}}i\quad z+1$ z-1

综合得 $w = \frac{1}{\pi}\ln \left(-i\frac{z + 1}{z - 1}\right)$ ，容易验证它把-1、1，

i 变为 $\infty$ ， $\infty$ ，i，故它即为所求的保形映照。

17（第四章第20题）设 $D$ 是一有界区域，其边界为简单曲线 $C$ 。设函数 $f(z)$ 在闭区域 $D$ 上解析，并且不恒等于一常数。试证：如果 $|f(z)|$ 在 $C$ 上是常数，那么 $f(z)$ 在 $D$ 内至少有一零点。

证：用反证法。假设 $f(z)$ 在 $D$ 内没有零点，又由条件容易推得 $f(z)$ 在 $D$ 内不为常数。于是根据最大模原理和第四题的结果可知 $|f(z)|$ 不能在 $D$ 内达到最大值和最小值。

另一方面，因为 $f(z)$ 在闭区域 $\overline{D}$ 上解析，所以 $|f(z)|$ 在 $\overline{D}$ 上连续，故在 $\overline{D}$ 上必可达到最大值和最小值。

由此可见， $|f(z)|$ 必在边界 $C$ 上达到最大值和最小值。但 $|f(z)|$ 在 $C$ 上是常数，从而 $|f(z)|$ 在 $\overline{D}$ 上也为常数，与题设矛盾，因此 $f(z)$ 在 $D$ 内至少有一零点。

## 第七章 解析开拓

1. 证明对称原理的推广

推广到任意直线

设 $D$ 是在 $z$ 平面上位于直线 $L$ 某一边的区域，其边界是一分段光滑简单闭曲线，其中有一段是 $L$ 上一个线段 $I$ （不包含端点）。设函数 $W = f(z)$ 在 $D \cup I$ 连续，在 $D$ 内解析，而且 $J = f(I)$ 在 $W$ 平面的某一直线 $L_{1}$ 上。考虑与区域 $D$ 关于 $L$ 为对称的区域 $D^{*}$ ，并且把函数 $W = f(z)$ 的定义扩充到 $D^{*}$ ，如果 $z^{*} \in D^{*}$ ，并且 $z(\in D)$ 与 $z^{*}$ 是关于 $L$ 对称的，那么 $f(z^{*})$ 与 $f(z)$ 是关于 $L_{1}$ 的对称点。在这些条件下， $W = f(z)$ 在 $D^{*} \cup I$ 上是解析的。

证法一：设 $Z = az + b$ 将 $L$ 变为 $Z$ 平面上的实轴，则区域 $D$ 和 $D^{*}$ 分别映照为 $D_{1}$ 和 $D_{1}^{*}, I$ 映照为 $I_{1}$ ，而 $I_{1}$ 在实轴上，且 $D_{1}$ 和 $D_{1}^{*}$ 关于实轴对称，它的逆映照 $z = \frac{Z}{a} - \frac{b}{a}$ 则将 $D_{1}, D_{1}^{*}$ 和 $I_{1}$ 分别映照为 $D, D^{*}$ 和 $I$ 。（见图7.1）

同样地，有 $W = c\omega + d$ 将 $L_{1}$ 变为 $W$ 平面上的实轴，此时区域 $G$ 和 $G^{*}$ 分别映照为 $G_{1}$ 和 $G_{1}^{*}$ 。 $J$ 映照为 $J_{1}$ 而 $J_{4}$ 在实轴上，且 $G_{1}$ 和 $G_{1}^{*}$ 关于实轴对称。它的逆变换 $\omega = \frac{W}{c} - \frac{d}{d}$ 将 $G_{1}, G_{1}^{*}$ 和 $J_{1}$ 分别映照为 $G, G^{*}$ 和 $J$ 。

考虑复合函数 $W = cf\left(\frac{Z}{a} - \frac{b}{a}\right) + d = F(Z)$ ，它是 $D_{1}$ 上的解析函数，在 $D_{1} \cup I_{1}$ 上满足对称原理的所有条件，因此它可开拓到关于 $I_{1}$ 对称的区域 $D_{1}^{*}$ 上去，成为 $D_{1} \cup I_{1} \cup D_{1}^{*}$ 上的解析函数，且当 $Z \in D_{1}$ ， $Z^{*} \in D_{1}^{*}$ 时， $Z$ 和 $Z^{*}$ 关于实轴对称， $F(Z)$ 、 $F(Z^{*})$ 关于 $W$ 平面上的实轴对称。当 $z \in D^{*}$ 时，对应的 $Z (= az + b) \in D_{1}^{*}$ ，若补充规定 $f(z) = \frac{1}{c} F (az + b) - \frac{d}{c}$ ，则 $f(z)$ 在 $D^{*} \cup D \cup I$ 上解析，且当 $z \in D$ ， $z^{*} \in D^{*}$ ， $z$ 和 $z^{*}$ 关于 $L$ 对称时， $f(z^{*})$ 和 $f(z)$ 关于 $L_{1}$ 对称。由于变换 $z = \frac{Z}{a} - \frac{b}{a}$ 把 $D_{1}$ ， $I_{1}$ ， $D_{1}^{*}$ 映照到 $D, I$ ， $D^{*}$ ，可知复合函数 $W = F(az + b) = cf(z) + d$ 在 $D \cup I \cup D^{*}$ 上解析，因此 $w = \frac{W}{c} - \frac{d}{c} = \frac{1}{c} \left[ cf(z) + d \right] - \frac{d}{c} = f(z)$ 在 $D \cup D^{*} \cup I$ 上解析。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/cdf744651141741e72d2bd6fd17dcd3c88b5e0eaf976052655f0b284b9f707b2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/ccd62b9fac32b82cc1c8846b4b3891f113571ba578ba30dc231d23b304babac5.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/31651b44c6b1b49ae89409064bd58849de06c0b00bf140f04de832364b8a501a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/ae27b58baab3eb17212a0f49faad78b30c8bad863a57ee89020ce612307a3a86.jpg)



(图7.1)


证法二：作变换 $Z = az + b$ ，它将 $I$ 变为 $Z$ 平面上的实轴。将 $I$ 变为 $I_1$ ，而 $I_1$ 在 $Z$ 平面的实轴上，将区域 $D$ 和 $D^*$ 分别变为关于 $Z$ 平面上实轴对称的 $D_1$ 和 $D_1^*$ ，而关于 $L$ 对称的点 $z$ 和 $z^*$ 分别变为 $Z$ 平面上关于实轴对称的点 $Z$ 和 $\overline{Z}$ 。

作 $W = c w + d$ ，它将 $L_{1}$ 变为 $W$ 平面上的实轴，将 $J$ 变为 $J_{1}$ 而 $J_{1}$ 在 $W$ 平面的实轴上，又由于 $w = f(z)$ 在 $D$ 内及 $I$ 上所有点的集合上连续，在 $D$ 内解析，可知

$$
W = \Phi (Z) = c f \left(\frac {Z}{a} - \frac {b}{a}\right) + d
$$

在 $D_{1}$ 内及 $J_{1}$ 上所有点的集合上满足本章定理1.1的条件，因此 $W=\Phi(Z)$ 的定义域能扩充到 $D_{1}$ 上；

$$
W = \left\{ \begin{array}{l l} \Phi (Z), & \text {当} Z \in D _ {1} \\ \Phi (Z), & \text {当} Z \in D _ {1} ^ {*} \end{array} \right.\tag{1}
$$

并且它在 $D_{1} \cup D_{1}^{*} \cup I_{1}$ 上是解析的，它将 $Z$ 平面上关于实轴对称的点 $Z$ 和 $Z$ 变为 $W$ 平面上关于实轴对称的点 $W$ 和 $\overline{W}$ 。我们把（1）仍记作 $W = \Phi(Z)$ 。

变换（1）经过 $W = cw + d$ 的逆变换 $\pmb{w} = \frac{\pmb{W}}{\pmb{c}} -\frac{\pmb{d}}{\pmb{c}}$ 及变换 $Z = nz + b$ ，得

$$
w = \frac {1}{c} \Phi (a z + b) - \frac {d}{c}\tag{2}
$$

它把 $I$ 变为 $J$ ，把关于 $L$ 对称的 $z$ 和 $z^{*}$ 变成关于 $L_{1}$ 的对称点，并且它在 $D \cup D^{*} \cup I$ 上解析。

变换（2）即

$$
w = \left\{ \begin{array}{l} f (z), z \in D; \\ \frac {c}{c} f \left(\frac {a}{a} z + \frac {b - b}{a}\right) + \frac {d - d}{c}, z \in D ^ {*}. \end{array} \right.\tag{3}
$$

因此 $\boldsymbol{w} = f(z)$ 的定义域能根据(3)扩充到 $D^{*}$ ，且扩充定义后满足结论中所述的各条件。

在上面的推广中，若将直线 $L$ 、 $L_{1}$ 改为圆周时，上述证明中若将 $Z = az + b$ 和 $W = cw + d$ 改为分式线性变换 $Z = \frac{a_1z + b_1}{c_1z + d_1}$ 和 $W = \frac{a_2w + b_2}{c_2w + d_2}$ 它们分别将圆周 $L$ 和 $L_{1}$ 变为 $Z$ 平面和 $W$ 平面上的实轴，则知最后结论不变。

2. 设函数 $w = f(z)$ 在 $\operatorname{Im} z \geqslant 0$ 上单叶解析，并且把 $\operatorname{Im} z > 0$ 保形映照成 $|w| < 1$ ，把 $\operatorname{Im} z = 0$ 映照成 $|w| = 1$ . 证明 $f(z)$ 一定是分式线性函数。

证：因为 $w = f(z)$ 把 $\operatorname{Im} z = 0$ 映照成 $|w| = 1$ ，所以存在 $w_0: |w_0| = 1$ ，使 $f(\infty) = w_0$ ，考虑 $w = f(z)$ 的反函数 $\dot{z} = g(w)$ ，由于它在 $|w| \leqslant 1$ 上除 $w = w_0$ 外是单叶解析的，且在 $|w| = 1$ 上（除 $w = w_0$ 外）取实值，故由推广的对称原理， $z = g(w)$ 可经 $|w| = 1$ （除去 $w = w_0$ ）解析开拓到圆外，得到在扩充的 $w$ 平面上除 $w = w_0$ 外的单叶解析函数。

另外易知 $w_{0}$ 是函数 $G(w)=\frac{1}{g(w)}$ 的可去奇点，规定 $G(w_{0})=0$ ，则 $G(w)$ 在 $w_{0}$ 的邻域内单叶解析，从而 $G'(w_{0})\neq0$ 。因此 $w_{0}$ 是 $G(w)$ 的一阶零点，故在扩充的 w 平面上 $w_{0}$ 是 $g(w)$ 的唯一的奇点——一阶极点。由第四章第13题的结果，可知 $g(w)$ 为分式线性函数，由此可知 $f(z)$ 必为分式线性函数。

3. 级数 $-\frac{1}{z}-1-z-z^{2}-\cdots$ 在 $0<|z|<1$ 内所定义的函数是否可以解析开拓为级数 $\frac{1}{z^{2}}+\frac{1}{z^{3}}+\frac{1}{z^{4}}+\cdots$ 在 $|z|>1$ 内所定义的函数？

解：

$$
\begin{array}{r l} & - \frac {1}{z} - 1 - z - z ^ {2} - \dots = - \frac {1}{z} (1 + z + z ^ {2} + \dots) \\ & = - \frac {1}{z} \frac {1}{1 - z} = \frac {- 1}{z (1 - z)} \quad 0 <   | z | <   1 \end{array}\tag{1}
$$

$$
\begin{array}{r l} & \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \frac {1}{z ^ {4}} + \dots = \frac {1}{z ^ {2}} (1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots) \\ & = \frac {1}{z ^ {2}} \cdot \frac {1}{1 - \frac {1}{z}} = \frac {- 1}{z (1 - z)} \quad | z | > 1 \end{array}\tag{2}
$$

又函数 $\frac{-1}{z(1 - z)}$ 在复平面上除 $z = 0$ 和 $z = 1$ 外处处解析，故这一函数元素既是函数元素(1)，又是函数元素(2)的直接解析开拓。因此第一个级数在 $0 < |z| < 1$ 内所定义的函数可以解析开拓为第二个级数在 $|z| > 1$ 内所定义的函数。

4. 证明：级数 $f_{1}(z) = z - \frac{1}{2} z^{2} + \frac{1}{3} z^{3} \cdots$ 与

$$
f _ {1} (z) = 1 \ln 2 - \frac {1 - z}{2} - \frac {(1 - z) ^ {2}}{2 \cdot 2 ^ {2}} - \frac {(1 - z) ^ {3}}{3 \cdot 2 ^ {3}} - \dots \text {在}
$$

$|z|<1$ 与 $|z-1|<2$ 内所定义的函数互为直接解析开拓。

证：

$$
\because f _ {1} (z) = z - \frac {1}{2} z ^ {2} + \frac {1}{3} z ^ {3} - \dots = 1 n (1 + z),
$$

$$
f _ {2} (z) = 1 \mathrm{n} 2 - \frac {1 - z}{2} - \frac {(1 - z) ^ {2}}{2 \cdot 2 ^ {2}} - \frac {(1 - z) ^ {3}}{3 \cdot 2 ^ {3}} - \dots
$$

$$
\text { 并   用 } n 2 + \frac {z - 1}{2} - \frac {1}{2} \left(\frac {z - 1}{2}\right) ^ {2} + \frac {1}{3} \left(\frac {z - 1}{2}\right) ^ {3} \div \dots .
$$

$$
\lim _ {z \to 4} = 1 n 2 + 1 n \left(1 + \frac {z - 1}{2}\right) = 1 n (1 + z).
$$

$$
\vert z - 1 \vert <   2,
$$

又在 $|z| < 1$ 与 $|z - 1| < 2$ 的公共部分 $|z| < 1$ 内 $f_{1}(z) = f_{2}(z)$ ，所以两个级数所定义的函数互为直接解析开拓。

5. 证明级数 $f(z) = \sum_{n=0}^{\infty} \left( \frac{1 + z}{1 - z} \right)^n$ 所定义的函数在左半平面内解析，并可解析开拓到除掉点 $z = 0$ 外的整个复平面。

证：在级数的收敛区域内，

$$
f (z) = \sum_ {n = 0} ^ {\infty} \binom{1 + z}{1 - z} ^ {n} = \frac {1}{1 - \frac {1 + z}{1 - z}}
$$

其收敛区域为 $\left|\frac{1 + z}{1 - z}\right| < 1$ 。而根据模的几何意义知收敛区域即 $x < 0$ ，故该级数所定义的函数在左半平面内解析。

又因 $\frac{1}{1 - \frac{1 + z}{1 - z}} = \frac{z - 1}{2z}$ 显然 $z = 0$ 为它的奇点，而在 $z \neq 0$ 处它是解析的。因此该级数所定义的函数元素可以解析开拓到除点 $z \neq 0$ 外的整个复平面。

6. 证明：如果整函数 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在实轴上取实值，那么系数 $a_n$ 都是实的。

证法一：因为整函数 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在复平面上解析，且在实轴上取实值，根据唯一性定理，可以把下半平面上的 $f(z)$ 看作上半平面上的 $f(z)$ 由对称原理解析开拓而得到的，—152—

于是在下半平面应有： $f(\overline{z}) = f(z)$ 

即 $\overline{f(z)} = \sum_{n=0}^{\infty} a_n \overline{z_n} = \sum_{n=0}^{\infty} \overline{a_n} z^n = \sum_{n=0}^{\infty} a_n z^n$ 

因此 $\overline{a}_{n}=a_{n}$ ，这就表示 $a_{n}$ 是实的 $(n=0,1,2,\cdots)$ 。

证法二：整函数 $f(z)=\sum_{n=0}^{\infty}a_{n}z^{n}$ 在复平面上解析，故在每一点各阶导数都存在，且 $a_{n}=f^{(n)}(0)\quad(n=0,1,\cdots)$ 

因为 $f(z)$ 在实轴上取实值，即当 $z = x$ 时， $f(z) = f(x)$ 为实数，从而对任意实数 $x_0, f'(x_0) = \lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0}$ .

是实数。一般地，对任意正整数 $n$ ，

$f^{(n)}(x_0) = 1\lim_{x\to x_0}\frac{f^{(n - 1)}(x) - f^{(n - 1)}(x_0)}{x - x_0}$ 也是实数，

于是 $a_{n}=\frac{f(n)(0)}{n!},\quad(n=0,1,2,\cdots)$ 均为实数 $(f^{(0)}(0)=f(0))$ 。

7. 试问下列实变数实值函数能否解析开拓到复平面上：
(1) $f(x)=|x|$ ;

(2) $f(x)=\left\{\begin{aligned}e^{-\frac{1}{x^{2}}}&(\text{当}x\neq0\text{时}),\\ 0&(\text{当}x=0\text{时});\end{aligned}\right.$ 

(3) $f(x)$ 在 $[a, b]$ 上任一点可展开成实幂级数。

解：定义于区间I上的实值函数 $f(x)$ 解析开拓到复平面上的意义是：如果存在包含I的区域D上的解析函数 $\dot{F}(z)$ ，使当 $z = x \in I$ 时， $F(x) = f(x)$ .

(1) $f(x) = |x|$ 不能解析开拓到复平面上。因为 $f(x) = |x|$ 在 $x = 0$ 处不可导。

（2）所给函数 $f(x)$ 不能解析开拓到复平面上，因为 $f(x)$ 在 $x = 0$ 的邻域内不能展开成幂级数。

（3）在 $[a,b]$ 上取点 $x_{1}$ ，作幂级数

$f(x)=\sum_{n}^{\infty}(1)(x-x_{1})^{n}$ 在 $I_{1}:|x-x_{1}|<r_{1}$ 收敛， $r_{1}$ 为收敛半径。将级数中的 x 换成 z 得级数 $\sum_{0}^{\infty}a_{n}(z-x_{1})^{n}$ 在 $c_{1}:|z-x_{1}|<r_{1}$ 收敛， $c_{1}$ 是收敛圆。设其和为 $f_{1}(z)=\sum_{0}^{\infty}a_{n}(z-x_{1})^{n}$ 。在 $[a,b]$ 上每一点都能作上述幂级数。根据有限覆盖定理，存在有限个点 $x_{1},x_{2}\cdots x_{m}$ 。而相应地得有限个幂级数 $f_{i}(z)=\sum_{0}^{\infty}a_{n}(z-x_{i})^{n}$ ，在 $c_{i}:|z-x_{1}|<r_{i}$ 收敛， $c_{i}$ 是收敛圆 $(i=1,\cdots,m)$ 。令 $D=\bigcup_{1}^{m}c_{i}$ 显然 $D\supset I$ 。则得到在 D 内单值解析函数 $F(z)$ 。在 $c_{i}$ 内 $F(z)=f_{i}(z)$ ；在 $[a,b]$ 上 $F(x)=f(x)$ 即 $f(x)$ 可开拓到复平面。

8. 证明 $f(z) = \sum_{n=1}^{\infty} z^{n!}$ 的自然边界是 $|z| = 1$ .

证：先证单位圆 $|z| = 1$ 上形如： $z_0 = e^{2\pi i\frac{p}{q}}$ ( $p, q$ 为正整数，且互质）的每一点都是 $f(z)$ 的奇点。

为此令 $z = rz_0 = re^{2\pi i\frac{p}{q}}$ $(0 < r < 1)$ 

$$
f (z) = \sum_ {n = 1} ^ {1 - 1} z ^ {n!} + \sum_ {n = 0} ^ {\infty} z ^ {n!}
$$

当 $n \geqslant q$ 时， $z^{n!} = (rz_0)^{n!} = r^n$ 。对于 $M = 2q + N$ ，其中 $N$ 是任意大的正整数，有：

$$
\left| f (z) \right| = \left| \sum_ {n = 1} ^ {q - 1} z ^ {n!} + \sum_ {n = q} ^ {\infty} r ^ {n!} \right| > \sum_ {n = 0} ^ {M} r ^ {n!} - \sum_ {n = 1} ^ {q} | z | ^ {q!}
$$

$$
> \sum_ {n = q} ^ {M} r ^ {M!} - \sum_ {n = 1} ^ {q - 1} I ^ {n!} = r ^ {M!} (M - q + 1) - (q - 1)
$$

令 $r \to 1 - 0$ ，就有 $|f(z)| \geqslant N + 2$ ，亦即可找到 $r_0 (0 < r_0 < 1)$ 使得当 $r_0 < r < 1$ 时， $|f(z)| > N$ ，由于 $N$ 是任意大的正整数，所以有 $\lim_{z \to 1 - 0} |f(z)| = \infty$ ，因此 $z_0$ 是 $f(z)$ 的奇点。

其次，设 $z = e^{2\pi i a}(a \neq \frac{q}{p})$ 是单位圆上异于 $z_0$ 的任一点。由于在点 $z$ 的任何邻域内总有形如 $z_0$ 的点，所以， $\hat{z} = e^{2\pi i a}$ 是形如 $z_0$ 点的聚点，从而是 $f(z)$ 的奇点。

所以，单位圆上的每一点都是 $f(z)$ 的奇点，从而 $|z| = 1$ 是 $f(z)$ 的自然边界。

9. 函数 $w^1 = \sqrt{e^2}$ 是否是多值解析函数？

设： $z = x + iy$ ，则 $\pmb{w}_{k} = e^{2},e^{i(\frac{1}{2} y + k\pi)}$ （ $k = 0,1)$ 它们都定义在复平面 $\pmb{p}$ 上。

显然，点 $z$ 沿任一闭曲线绕行复回原处时， $w_0$ 与 $w_1$ 都分别取其各自的确定值，因此由函数元素 $(w_0, P)$ 和 $(w_1, P)$ 中的任何一个都不能借助于解析开拓而得到另一个，所以函数$w=\sqrt{e^{2}}$ 不是多值解析函数，而是代表两个不同的单值解析
析函数： $e^{\frac{z}{2}}$ 和 $e^{-\frac{z}{2}}$ 

10. 试作函数 $f(z) = \sqrt{z + 1}$ 的黎曼面。

解：我们依次取 $w = \sqrt{z + 1}$ 在下半平面、右半平面 $(x > -1)$ ，上半平面及左半平面 $(x < -1)$ 内的解析分枝如下：

$$
g _ {h} (z) = \sqrt {| z + 1 |} e ^ {i \frac {1}{2} \arg (z + 1)}
$$

$$
\left(- \pi + k \cdot \frac {\pi}{2} <   \arg (z + 1) <   k \cdot \frac {\pi}{2}\right)
$$

并且把这些函数的定义域分别记作 $G_{k}$ :

$$
- \pi + k \cdot \frac {\pi}{2} <   \arg (z + 1) <   k \cdot \frac {\pi}{2} \quad (k = 0, \pm 1, \pm 2, \dots),
$$

考虑函数元素链

$$
(g _ {- 1}, G _ {- 1}), (g _ {0}, G _ {0}),
$$

$$
(g _ {1}, G _ {1}), \dots , (g _ {8}, G _ {8}) \dots
$$

凡两函数元素标号彼此相差为8的倍数时，为相同函数元素。因此与上列各解析分枝相对应，只有8个不同的函数元素：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/078dfa7e2543adca3eee4a7f59aafb9770c730e99188ccc7fc38a5ee1b1fa37b.jpg)



(图7.2)


$$
(g _ {0}, G _ {0}), (g _ {1}, G _ {1}), \dots (g _ {7}, G _ {7}).
$$

在（*）中，每个函数元素是它相邻的函数元素的直接解析开拓；而（*）中所有函数元素确定一个一般解析函数，即 $w = \sqrt{z + 1}$ ，它是一个双值函数，

把函数元素 $(g_{k}, G_{k})$ 和 $(g_{k+1}, G_{k+1})$ 

$(k=0,1,2,3)$ 的定义区域看作在不同平面上，并用纸片作出它们的模型，分别粘连 $G_{k}$ 与 $G_{k+1}$ $(k=0,1,2\cdots,6)$ 的公共区域，并且最后粘连 $G_{7}$ 与 $G_{8}$ 的公共区域，于是最后得到一个有 2 叶的面，即 $w=\sqrt{z+1}$ 的黎曼面（图7.2）.

-1相 $\infty$ 不在上述黎曼面内，它们都是双值函数 $f(z) = \sqrt{z^2 + 1}$ 的枝点。

11. 试用对称原理把下列图形所示的区域分别保形映照为上半平面：

解（1）见图7.3

沿（-1，1）作辅助割线，考虑上半个带形 $D$ 。 $z_{2} = f(z) = \frac{e^{2z} - \mathrm{ch}2}{\mathrm{sh}2}$ 把区域映照成上半平面 $D_{2}$ 。

则 $I = f(I) = (-1, 1)$ ( $z_2$ 平面的实轴上区间) 且 $f(z)$ 在 $D$ 内单叶，在 $D + I$ 上连续，因此可将 $f(z)$ 解析开拓到区域 $G$ 上，且 $f(z)$ 把 $G$ 保形映照为 $D_2'$ ，然后利用儒可夫斯基函数的反函数 $w = z_2 + \sqrt{z_2^2 - 1}$ （取当 $z_2 = 0$ 时 $w = i$ 的那一解析分枝）将 $D_2'$ 映照为上半平面 $G_1$ ，综合得函数

$$
\begin{array}{r l} w & = \frac {e ^ {2 z} - \operatorname{ch} 2}{\operatorname{sh} 2} + \sqrt {\frac {(e ^ {2 z} - \operatorname{ch} 2) ^ {2}}{\operatorname{sh} ^ {2} 2}} - 1 \\ & = \frac {e ^ {2 z} - \operatorname{ch} 2}{\operatorname{sh} 2} + \frac {\sqrt {e ^ {4 z} - 2 e ^ {2 z} \operatorname{ch} 2} + 1}{\operatorname{sh} 2}, \end{array}
$$

它把 $G$ 保形映照为上半平面 $G_{1}$ 。

解（2）见图7.4

沿 $(- \infty, -1)$ ， $(1, +\infty)$ 作辅助割线，考虑上半平面 $D_{1}^{\prime}$ ，函数 $z_{3}=\sqrt{z_{1}^{2}+1}$ ，在 $D_{1}^{\prime}$ 符合对称原理条件，故它可通过实轴上区间 $I=(-\infty,-1)\cup(1,\infty)$ 解析开拓到区域 $D_{1}$ 上，并将 $D_{1}$ 映照为 $D_{3}$ ，令 $z_{4}=\frac{\sqrt{2}-z_{3}}{\sqrt{2}+z_{3}}$ ，它把 $D_{9}$ 映照成 $D_{4}$ ， $w=\sqrt{z_{4}}$ 将 $D_{4}$ 映照成上半平面G，最后得 $w=\sqrt{\frac{\sqrt{2}z-\sqrt{1+z^{2}}}{\sqrt{2}z+\sqrt{1+z^{2}}}}$ ，它把D保形映照为上半平面G.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/f290fc5940d6c7b8bf8c6b18f7b8030789eb340f103eb213174e3b95b49ac996.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/6b59701c60cd7ee4caf296d4bde8a8d9c881bda72ad33cace0d00c8152d46253.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/48637e042a21fc6e52b6fdb5e546697c9a4d5adc90f28ea9093275f587d4a8f8.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/a03d58ee9560a5fcad5130d9caf74e94b400fe1449acbe2be7a8287391d12e98.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/1ecf49234d226ec1230c8b951cbf17d49a214aa1fb22fca59345c348c5492827.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/cf6dbf912380648b679cf83fe76f7f3ba6bb0146de3992b02c2d7d10f4a66407.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/42256cb58d891508bbd8faeec8b26a55b9c2ffb79fdda5677b095c479e3f772c.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/87a49614a06b575ff7f502b77b3c8258a5a6f8689bbef1289aa75ed4562ea201.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/0a687d54008887cb0170f1a3d799349f2be33838ba5067809ca16455abf29c48.jpg)



图7.3


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/9dec24f1d3cb741305bd4c401f41947c7a595a43077b99a351835c267c82e31f.jpg)


12. 证明: 把 z 平面上的单位圆盘双方单值保形映照成 w 平面上多角形 p 的映照公式是

$$
w = C \int_ {z _ {0}} ^ {z} \prod_ {k = 1} ^ {n} (z - z _ {k}) ^ {\beta_ {k} - 1} d z + C ^ {\prime}
$$

其中 $\beta_{h}$ 是p的各顶角的弧度， $z_{h}$ 是 $|z|=1$ 上与p的各顶点相对应的点， $z_{0}, C, C'$ 是复常数。

证：设 $\zeta = \frac{z - i}{z + i}$ 将单位圆盘 $|z|\leqslant 1$ 双方单值地保形映照成上半平面 $\operatorname {Im}\zeta \geqslant 0$ ，且

$$
\alpha_ {h} = \frac {z _ {h} - i}{z _ {h} + i}, (k = 1, 2, \dots , n).
$$

已知将 $\operatorname{Im} \zeta \geqslant 0$ 双方单值保形映照成 $w$ 平面上多角形 $p$ 的映照是

$$
w = C _ {0} \int_ {\zeta} ^ {\zeta} \prod_ {k = 1} ^ {n} (\zeta - a k) ^ {\frac {\beta_ {k}}{\pi} - 1} d \zeta + C _ {1},
$$

式中 $\zeta_0, C_0$ 及 $C_1$ 是常数。

将 $\zeta = \frac{z - i}{z - i}, a_k = \frac{z_k - i}{z_k - i}$ 代入上式，得

$$
w = C _ {0} \int_ {z _ {0}} ^ {z} \left\{\prod_ {k = 1} ^ {n} \left(\frac {z - i}{z + i} - \frac {z _ {k} - i}{z _ {k} + i}\right) ^ {\frac {\beta_ {k}}{x} - 1} \right\} \frac {2 i}{(z + i) ^ {2}} d z + C _ {1}
$$

$$
= C _ {0} \int_ {z 0} ^ {z} \left\{\prod_ {k = 1} ^ {n} \left(\frac {2 i (z - z _ {k})}{(z + i) (z _ {k} + i)}\right) ^ {\frac {\beta_ {k}}{n} - 1} \right\} \frac {2 i}{(z + i) ^ {2}} d z + C _ {1}
$$

由于 $\beta_{1} + \beta_{2} + \dots +\beta_{n} = (n - 2)\pi$ ，所以 $\sum_{k = 1}^{n}\binom{\beta_k}{\pi} - 1) = -2,$ 

故 $w = C\int_{z_0}^{z}\sum_{k = 1}^{n}(z - z_k)^{\frac{\beta_k}{\pi} -1}dz + C'$ ，其中

$$
C = 2 i C _ {0} \prod_ {k = 1} ^ {n} \left(\frac {2 i}{z _ {k} + i} \frac {\beta_ {k} - 1}{\pi}\right), C ^ {\prime} = C _ {1}.
$$

13. 求作把单位园盘映照成正方形内部的单叶函数。

解：将正方形放在如图7.5所示的位置上，依黎曼存在

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/e35f86efd27bf15fd7654bb24fd4e2e948ae483c2b918960a116d99c087c56fb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/227fb590bbf785d5605106d8f28faf8d8a6e00155cb74b414dfc40d93781122c.jpg)



图7.5


定理，必存在单叶函数 $w = f(z)$ 把 $z$ 平面上第一象限的园域 $\triangle_{1}$ 映照为 $w$ 平面上第一象限的三角形域 $\triangle^{\prime}_{1}$ ，且把三点 $O$ $z_{1}, z_{2}$ 分别映照为三点 $O, w_{1}, w_{2}$ 。利用对称原理， $\omega = f(z)$ 将单位园盘映照为所述的正方形内部，且分别把 $z_{1}, z_{2}, z_{3}$ 和 $z_{4}$ 映照为 $w_{1}, w_{2}, w_{3}$ 和 $w_{4}$ 。

利用第12题的公式，有：

$$
\begin{array}{r l} w & = C \int_ {0} ^ {z} (z - 1) ^ {- \frac {1}{2}} (z - i) ^ {- \frac {1}{2}} (z + 1) ^ {- \frac {1}{2}} (z + i) ^ {- \frac {1}{2}} d z + C _ {1} \\ & = C \int_ {0} ^ {z} \frac {d z}{\sqrt {z ^ {4} - 1}} + C _ {1} = \frac {C}{i} \int_ {0} ^ {z} \frac {d z}{\sqrt {1 - z ^ {4}}} + C _ {1} \end{array}
$$

此处 $\sqrt{1 - z^4}$ 在单位园 $|z| < 1$ 内解析，取 $\sqrt{1 - z^4}|_{z=0} = 1^-$ 的那个解析分枝。

z=1时，w=a，从而 $a=\frac{C}{t}\int_{0}^{1}\frac{dz}{\sqrt{1-z^{4}}}$ ，利用推广的柯西定理，可证积分与路径无关，故可取实轴上区间 $[0,1]$ 作为积分路径。作变量代换，设 $z^{4}=t,\quad dz=\frac{dt}{4t^{\frac{3}{4}}}$ ，

z=1时，t=1 从而 $a=\frac{C}{l}\int_{0}^{1}\frac{dt}{4t^{\frac{3}{2}}\sqrt{1-t}}=$ 

$= \frac{C^{\prime}}{4}\int_{0}^{1}t^{-\frac{3}{4}}(1 - t)^{-\frac{1}{2}}dt.$ 此处 $C^\prime = \frac{C}{i}$ .

利用公式 $\int_0^1 x^{m - 1}(1 - x)^{n - 1}dx = \frac{\Gamma(m)\Gamma(n)}{\Gamma(m + n)}$ ，得：

$$
a = \frac {C ^ {\prime}}{4} \int_ {0} ^ {1} t ^ {- \frac {3}{4}} (1 - t) ^ {- \frac {1}{2}} d t = \frac {C ^ {\prime} \Gamma \left(\frac {1}{4}\right) \Gamma \left(\frac {1}{2}\right)}{4 \Gamma \left(\frac {3}{4}\right)},
$$

$$
\therefore C ^ {\prime} = \frac {4 a \Gamma \left(\frac {3}{4}\right)}{\Gamma \left(\frac {1}{4}\right) \Gamma \left(\frac {1}{2}\right)}
$$

又由 $\Gamma\left(\frac{1}{2}\right)=\sqrt{\pi},\quad\Gamma(n)\Gamma(1-n)=\frac{\pi}{\sin n\pi},$ 

取 $n = \frac{3}{4}$ ，得 $\Gamma\left(\frac{3}{4}\right)\Gamma\left(\frac{1}{4}\right) = -\frac{\pi}{\sin\frac{\pi}{4}} = \sqrt{2}\pi,$ 

$$
\text { 故 } \Gamma \left(\frac {3}{4}\right) = \frac {\sqrt {2} \pi}{\Gamma \left(\frac {1}{4}\right)}. \quad \therefore C ^ {\prime} = \frac {4 a \sqrt {2} \pi}{\Gamma^ {2} \left(\frac {1}{4}\right)}.
$$

$$
\therefore \quad w = \frac {4 a \sqrt {2 \pi}}{\Gamma^ {2} \left(\frac {1}{4}\right)} \int_ {0} ^ {z} - \frac {d z}{\sqrt {1 - z ^ {4}}}.
$$

14. 用多角形映照公式，把扩充 $z$ 平面上单位园的外部 $[z] > 1$ 映照成扩充 $\omega$ 平面上去掉割线 $-1 \leqslant \operatorname{Re} \omega \leqslant 1, \operatorname{Im} \omega = 0$ 而得的部分。

解：把单位园的外部映照为多角形的外部（ $z = \infty$ 对应于 $w = \infty$ ）的映照公式*为：

$$
w = c \int_ {z} ^ {z} (z - a _ {1}) ^ {\alpha_ {1} - 1} (z - a _ {2}) ^ {\alpha_ {2} - 1} \dots (z - a _ {n}) ^ {\alpha_ {n} - 1} \frac {d z}{z ^ {2}} + c _ {1}.
$$

式中 $a_{k} = -\frac{\beta_{k}}{\pi} (k = 1, 2, \cdots n)$ ， $a_{k}$ 为单位园周上对应于多角形顶点的哪些点，c 和 $c_{1}$ 为常数。

由于w平面的多角形可看作一个两边形，顶点为1和-1，且 $\beta_{1}=\beta_{2}=2\pi$ 。

在单位园上取 $a_{1}=-1,\quad a_{2}=1$ ，相应于 $w_{1}=-1$ ，

$w_{2} = 1$ ，则有：

$$
\begin{array}{r l} w & = c \int_ {i} ^ {\zeta} (\zeta + 1) (\zeta - 1) \frac {d \zeta}{\zeta^ {2}} + c _ {1} \\ & = c \int_ {i} ^ {\zeta} \left(1 - \frac {1}{\zeta^ {2}}\right) d \zeta + c _ {1} = c \left(\zeta + \frac {1}{\zeta}\right) + c _ {1} \end{array}
$$

利用关系 $-1 \longrightarrow -1, 1 \longrightarrow 1,$ 可得 $c_{1} = 0, c = \frac{1}{2}$ ,

$$
\therefore \quad w = \frac {1}{2} \left(\xi + \frac {1}{\xi}\right).
$$

15. [第六章第16（3）题] 试作保形映照：把园环 $\cdot 0 < a < |z| < b$ 除去实轴上的区间 $(a, b)$ 而得的区域映照成 $|z| < 1$ 。

解：见图7.6。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/f3b4e2d18e92dc8623edcdfbf68b6ee5d5f9ae38777956b33f437daf8cdcb3aa.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/0efbe9878110c1bd604470bd8f33080a92defd3dcaeb6c5e65a61fd5ecf99276.jpg)


$$
z _ {1} = \sqrt {z} \downarrow 0 <   a r g z _ {1} <   2 \pi
$$

$$
\uparrow w = \frac {z - i}{z + i}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/d105f1f28ffb823f945c073a583076e64cd40618608ee716fca7c02ffd2505b6.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/be2b6b5db4d19fce441feb0a257d165e9658a73c61fb37ae7e884affa376034e.jpg)


$$
z _ {2} = \ln z _ {1} \downarrow 0 <   a r g z _ {1} <   \pi
$$

$$
z _ {4} = s n z _ {8}
$$

↑参见书 P.183例 2

$$
\begin{array}{l} k = \frac {1}{4} \ln \frac {b}{a} \\ k ^ {\prime} = \pi \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/54203d228cbd059d58bbf946ede2679c2fe168c5a188b1f322f8c6afdf4defb8.jpg)



图7.6


## 第八章 调和函数

1. 设函数 $f(z)$ 在区域 $D$ 内解析，而且不等于零。直接计算证明：在 $D$ 内， $\Delta \ln |f(z)| = 0$ ，若补充规定 $|f'(z)| = 0$ 则 $\Delta |f(z)| > 0$ 。

证：因为 $f(z) = u + iv$ 在 $D$ 内解析，所以 $u, v$ 满足 $C - R$ 条件： $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 和拉普拉斯方程 $\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = 0, \frac{\partial^2 v}{\partial x^2} = \frac{\partial v^2}{\partial y^2} = 0.$ 

在 $D$ 内由 $f(z) \neq 0$ ，可设

$$
F (x, y) \equiv 1 n | f (z) | = \frac {1}{2} \ln (u ^ {2} + v ^ {2}),
$$

于是： $\frac{\partial F}{\partial x} = \frac{1}{u^2 + v^2}\left(u\frac{\partial u}{\partial x} +v\frac{\partial v}{\partial x}\right),$ 

$$
\begin{array}{l} \frac {\partial^ {2} F}{\partial x ^ {2}} = \frac {1}{u ^ {2} + v ^ {2}} \left[ u - \frac {\partial^ {2} u}{\partial x ^ {2}} + v \frac {\partial^ {2} v}{\partial x ^ {2}} + \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2} \right] - \\ - \frac {2}{(u ^ {2} + v ^ {2}) ^ {2}} \left[ u ^ {2} \left(\frac {\partial u}{\partial x}\right) ^ {2} + v ^ {2} \left(\frac {\partial v}{\partial x}\right) ^ {2} + 2 u v \frac {\partial u}{\partial x} \frac {\partial v}{\partial x} \right] \end{array}
$$

同理可得：

$$
\begin{array}{l} \frac {\partial^ {2} F}{\partial y ^ {2}} = - \frac {1}{u ^ {2} + v ^ {2}} \left[ u \frac {\partial^ {2} u}{\partial y ^ {2}} + v \frac {\partial^ {2} v}{\partial y ^ {2}} + \left(\frac {\partial u}{\partial y}\right) ^ {2} + \left(\frac {\partial v}{\partial y}\right) ^ {2} \right] - \\ - \frac {2}{(u ^ {2} + v ^ {2}) ^ {2}} \left(u ^ {2} \left(\frac {\partial u}{\partial y}\right) ^ {2} + v ^ {2} \left(\frac {\partial v}{\partial y}\right) ^ {2} + 2 u v \frac {\partial u}{\partial y} \frac {\partial v}{\partial y} \right], \end{array}
$$

从而 $\Delta \ln |f(z)| = \frac{\partial^2F}{\partial x^2} +\frac{\partial^2F}{\partial y^2} = 0$ 

设 $E(x,y)\equiv |f(z)| = \sqrt{u^2 + v^2}$ ，则

$$
\begin{array}{r l} \frac {\partial E}{\partial x} & = \frac {1}{\sqrt {u ^ {2}} + v ^ {2}} \left(u \frac {\partial u}{\partial x} + v \frac {\partial v}{\partial x}\right), \\ \frac {\partial^ {2} F}{\partial x ^ {2}} & = \frac {1}{\sqrt {u ^ {2} + v ^ {2}}} - \left(u \frac {\partial^ {2} u}{\partial x ^ {2}} + v \frac {\partial^ {2} v}{\partial x ^ {2}} + \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2}\right) - \\ & - \frac {1}{(\sqrt {u ^ {2} + v ^ {2}}) ^ {3}} \cdot \left(u ^ {2} \left(\frac {\partial u}{\partial x}\right) ^ {2} + v ^ {2} \left(\frac {\partial v}{\partial x}\right) ^ {2} + 2 u v \frac {\partial u}{\partial x} \frac {\partial v}{\partial x}\right), \end{array}
$$

类似地有：

$$
\begin{array}{l} \frac {\partial^ {2} E}{\partial y ^ {2}} = \sqrt [ 1 ]{u ^ {2} + v ^ {2}} - \left[ u \frac {\partial^ {2} u}{\partial y ^ {2}} + v \frac {\partial^ {2} v}{\partial y ^ {2}} + \left(\frac {\partial u}{\partial y}\right) ^ {2} + \left(\frac {\partial v}{\partial y}\right) ^ {2} \right] - \\ - \frac {1}{(\sqrt {u ^ {2} + v ^ {2}}) ^ {3}} - \cdot \left[ u ^ {2} \left(\frac {\partial u}{\partial y}\right) ^ {2} + v ^ {2} \left(\frac {\partial v}{\partial y}\right) ^ {2} + 2 u v \frac {\partial u}{\partial y} \frac {\partial v}{\partial y} \right], \end{array}
$$

于是由 $f(z) \neq 0$ 和 $f'(z) \neq 0$ 可得：

$$
\Delta | f (z) | = \frac {\partial^ {2} E}{\partial x ^ {2}} + \frac {\partial^ {2} E}{\partial y ^ {2}} = \frac {| f ^ {\prime} (z) | ^ {2}}{| f (z) |} > 0.
$$

2. 求一解析函数，使其实部为 $e^{x}(x\cos y - y\sin y)$ .

解：设 $u(x, y) = e^{x} (x \cos y - y \sin y)$ ，在整个复平面上，经过简单计算容易得出，它的一阶二阶偏导数连续，且适合拉普拉斯方程，故知它为调和函数。

下求与 $u(x,y)$ 共轭的调和函数 $v(x,y)$ 。取自 $(x_0, y_0)$ 到 $(x, y_0)$ ，及由 $(x, y_0)$ 到 $(x, y)$ 的直线段作为积分路线，得：

$$
\begin{array}{r l} v (x, y) & = \int_ {(x _ {0}, y _ {0})} ^ {(x + y)} - \frac {\partial u}{\partial y} d x + \frac {\partial u}{\partial x} d y \\ & = \int_ {x _ {0}} ^ {x} e ^ {x} (x \sin y + \sin y + y \cos y) d x + \end{array}
$$

$$
\begin{array}{r l} & {+ \int_ {y _ {0}} ^ {y} e ^ {*} (x \cos y - y \sin y + \cos y) d y + c} \\ & {\qquad = e ^ {*} (x \sin y + y \cos y) + c _ {1},} \\ & {\therefore f (z) = u + i v = e ^ {z} (x + i y) (\cos y + i \sin y) + i c _ {1}} \\ & {\qquad = z e ^ {z} + i c _ {1}.} \end{array}
$$

即为所求解析函数，其中 $c_{1}$ 是实常数。

3. 试求形如 $ax^3 + bx^2y + cxy^2 + dy^3$ 的最一般的调和函数，其中 $a, b, c$ 及 $d$ 是实常数。

解：设 $u = ax^3 + bx^2y + cxy^2 + dy^3$ 

按条件要求，应有 $\triangle u = 0$ ，即

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 2 x (3 a + c) + 2 y (b + 3 d) = 0
$$

故得， $c = -3a, b = -3d.$ 

故所求的最一般的调和函数是：

$$
a \left(x ^ {3} - 3 x y ^ {2}\right) + d \left(y ^ {3} - 3 x ^ {2} y\right) = a \operatorname{Re} \left(z ^ {3}\right) + i d \operatorname{Im} \left(z ^ {3}\right)
$$

其中 $a, d$ 为任意实常数。

4. 设实变数实值函数 $u(x, y)$ 是在 $0 < |z| < p (< +\infty)$ 内的有界调和函数，证明适当定义 $u(0, 0)$ 后， $u(x, y)$ 是在 $|z| < \rho$ 内的调和函数。

证法一：研究 $u(z)$ 在 $D: 0 < |z| < \rho$ 内的共轭调和函数 $v(z)$ ，

$$
v (z) = \int_ {z 0} ^ {z} - \frac {\partial u}{\partial y} d x + \frac {\partial u}{\partial x} d y + c\tag{*}
$$

上式中的 $c$ 是某一确定的复常量，积分路线是联结 $z_0$ 和 $z$ 且在 $D$ 内的任一简单逐段光滑曲线。设 $\gamma$ 是在 $D$ 内的逐段光滑的简单闭曲线，则当 $z$ 沿 $\gamma$ 的正向绕行一周时， $v(z)$ 有增量

$$
\Gamma = \int_ {\gamma} - \frac {\partial u}{\partial y} d x + \frac {\partial u}{\partial x} d y,
$$

于是（ $\star$ ）式可写或 $v(z) = v_0(z) + k\Gamma + c$ 

其中 $v_{0}(z)$ 是（*）中积分的某一枝。k为任意整数。

当 $\Gamma = 0$ 时， $v(z)$ 是 $D$ 内的单值调和函数，从而

$f(z)=u(z)+iv(z)$ 是D内的单值解析函数，于是

$g(z)=e^{\Gamma(z)}=e^{u(z)+1V(z)}$ 也是D内的单值解析函数。又由 $u(z)$ 在D内有界知 $g(z)$ 也在D内有界，因此z=0是 $g(z)$ 的可去奇点。规定 $g(0)=\lim_{z\to0}g(z)$ ，相应地就规定了 $u(0,0)=\lim_{z\to0}u(z)$ 。作了这样的规定后， $g(z)$ 在 $|z|<\rho$ 内解析，因而 $f(z)$ 在 $|z|<\rho$ 内解析。从而 $u(z)$ 在 $|z|<\rho$ 内调和。

当 $\Gamma \neq 0$ 时， $f(z) = u(z) + iv(z) - \frac{\Gamma}{2\pi} \ln z$ 在 $D$ 内单值解析。这是因为当 $z$ 沿 $\gamma$ 正向（负向）绕行一周时， $iv$ 有增量 $i\Gamma(-\Gamma)$ ，而 $-\frac{\Gamma}{2\pi} \ln z$ 有增量 $-i\Gamma(i\Gamma)$ ，从而 $f(z)$ 无增量，并且 $f(z)$ 的实部与虚部互为共轭调和函数。令

$$
g (z) = e ^ {\frac {2 \pi}{\Gamma} (u + i v)} = z e ^ {- \frac {2 \pi}{\Gamma} f (z)}.
$$

它也是 $D$ 内的单值解析函数。又 $\left|g(z)\right| = \left|z\right|e^{\frac{2\pi}{T} u(z)}$ 可知 $g(z)$ 在 $D$ 内有界，因此 $z = 0$ 是 $g(z)$ 的可去奇点。仿照上面的讨论，可证得：适当规定 $u(0,0)$ 后， $u(z)$ 在 $|z| < 1$ 内调和。

证法二：设 $u_{1}(x,y) = u_{1}(r,\theta)$ ，它是在 $0 < |z| < \rho$ 内的单值调和函数，相应地有共轭调和函数 $v(x,y) = v_{1}(r,\theta)$ 

及解析函数 $f(z) = u + iv$ 。于是 $f'(z) = \frac{\partial u}{\partial x} - i\frac{\partial u}{\partial y}$ 显然是单值解析函数，从而在 $0 < |z| < \rho$ 内可展为罗朗级数：

$$
f ^ {\prime} (z) = \sum_ {- \infty} ^ {\infty} A _ {n} z ^ {n}.
$$

由此得： $f(z) = A + A_{-1}\mathrm{Ln}z + \sum_{-\infty}^{+\infty}\frac{A_n z^{n + 1}}{n + 1},\quad (n\neq -1)$ 

从而 $u_{1}(r,\theta) = a + \alpha_{-1}\ln r - \beta_{-1}Argz+$ 

$$
+ \sum_ {- \infty} ^ {\infty} \left[ - \frac {\alpha_ {n}}{n + 1} \cos (n + 1) \theta - \frac {\beta_ {n}}{n + 1} \sin (n + 1) \theta \right] r ^ {n + 1} (\text {   等   })
$$

其中 $n \neq -1, \alpha = \operatorname{Re} A, A_n = a_n + i \beta_n,$ 

$$
z = r (\cos \theta + i \sin \theta).
$$

由 $u_{1}(r,\theta)$ 的单值性可知 $\beta_{-1} = 0$ ，而由 $u_{1}(r,\theta)$ 的有界性可推得 $a_{-1} = 0$ ，把 $(*)$ 式两端同乘以 $\cos m\theta$ ，（ $m$ 为大于 1 的正整数）并在 $[0,2\pi]$ 上积分，则有

$$
\int_ {0} ^ {2 \pi} u _ {1} (r, \theta) \cos m \theta d \theta = \pi \frac {\alpha_ {m - 1}}{m} r ^ {m} + \pi \frac {\alpha_ {- (m - 1)}}{m} r ^ {- m}.
$$

对于每个确定的 $m$ ，以上等式左端始终是有界的，而右端当 $r$ 充分小时，第一项有界，第二项可变得住意大，因此要使等式成立，必有： $\alpha_{-(m-1)} = 0 \quad (m = 2,3\dots)$ 。

同样，等式 $(\ast)$ 两端乘以 $\sin m\theta$ ，并作类似的讨论，即得： $\beta_{-(m - 1)} = 0$ （ $m = 2,3\dots)$ 

可见 $u_{1}(r,\theta) = \alpha +\sum_{n = 0}^{\infty}\left[\frac{\alpha_{n}}{n + 1}\cos (n + 1)\theta -\right.$ 

$-\frac{\beta_n}{n+1}\sin(n+1)\theta \Biggr\rbrack r^{n+1}$ 因此，若规定 $u(0,0) = \alpha$ 

则显见 $u(x,y) = u_{1}(r,\theta)$ 就是在 $|z| < \rho$ 内的调和函数。

5. 试用调和函数的中值公式，证明

$$
\int_ {0} ^ {x} \ln (1 - 2 r \cos \theta + r ^ {2}) d \theta = 0, (- 1 <   r <   1).
$$

证：当 $0 \leqslant r < 1$ 时，考虑函数 $\ln(1 - z)$ 在 $|z| < 1$ 内的一个解析分枝，记为 $\ln(1 - z)$ ，显然 $u(z) = \operatorname{Re}[\ln(1 - z)]$ 在 $|z| < 1$ 内调和，且有 $u(0) = \operatorname{Re}[\ln 1] = 0$ 。

在圆 $|z| = r < 1$ 上，有：

$$
\begin{array}{r l} u (r e ^ {1 \theta}) & = \operatorname{Re} [ \ln (1 - z) ] = \ln | 1 - r e ^ {1 \theta} | \\ & = \frac {1}{2} \ln (1 - 2 r \cos \theta + r ^ {2}). \end{array}
$$

应用调和函数的中值公式，可得：

$$
u (0) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (r e ^ {i \theta}) d \theta .
$$

即

$$
\begin{array}{r l} 0 & = \frac {1}{4 \pi} \int_ {0} ^ {2 \pi} \ln (1 - 2 r \cos \theta + r ^ {2}) d \theta \\ & = \frac {2}{4 \pi} \int_ {0} ^ {\pi} \ln (1 - 2 r \cos \theta + r ^ {2}) d \theta \end{array}
$$

于是当 $0 \leqslant r < 1$ 时， $\int_{0}^{\pi} \ln (1 - 2r \cos \theta + r^2) d\theta = 0$ 

当 $-1 < r \leqslant 0$ 时，可考虑 $\ln (1 + z)$ 在 $|z| < 1$ 内的一个解析分枝，在 $|z| = r_1 < 1$ 上作类似于上述的讨论，即可证得：

$$
\int_ {0} ^ {a} \ln (1 + 2 r _ {1} \cos \theta + r _ {1} ^ {2}) d \theta = 0, \quad (0 \leqslant r _ {1} <   1).
$$

于是当 $-1 < r \leqslant 0$ 时，

$$
\begin{array}{r l} \int_ {0} ^ {x} & \ln (1 - 2 r \cos \theta + r ^ {2}) d \theta \\ & = \int_ {0} ^ {x} \ln [ 1 + 2 (- r) \cos \theta + (- r) ^ {2} ] d \theta \end{array}
$$

$$
r _ {1} = - r \int_ {0} ^ {\pi} \ln (1 + 2 r _ {1} \cos \theta + r _ {1} ^ {2}) d \theta = 0
$$

故由以上讨论可知：

$$
\int_ {0} ^ {\pi} \ln (1 - 2 r \cos \theta + r ^ {2}) d \theta = 0, \quad (- 1 <   r <   1).
$$

6. 证明：如果在整个 $z$ 平面的调和函数 $u(z)$ 是有界的那么 $u(z)$ 恒等于常数。

证法一：在复平面上任取一点 $z_{1} = r e^{1 / \theta}$ 使 $0\leqslant r < \rho$ 显然 $u(z)$ 是在 $|z|\leqslant \rho (0 <   \rho < + \infty)$ 上的调和函数，并且 $|u(z)|\leqslant M$ （常数）。

由普阿松公式，可知：

$$
\begin{array}{r l} u (z _ {1}) & = u (r e ^ {i \theta}) = \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (\rho e ^ {i \varphi}) \frac {\rho^ {2} - r ^ {2}}{\rho^ {2} - 2 \rho r \cos (\varphi - \theta) + r ^ {2}} d \varphi . \\ & = \left| u (z _ {1}) - u (0) \right| = \\ & = \left| \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (\rho e ^ {i \varphi}) \left(\frac {\rho^ {2} - r ^ {2}}{\rho^ {2} - 2 \rho r \cos (\varphi - \theta) + r ^ {2}} - 1\right) d \varphi \right| \\ & \leqslant \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \left| \frac {2 \rho r \cos (\varphi - \theta) - 2 r ^ {2}}{\rho^ {2} + r ^ {2} - 2 \rho r \cos (\varphi - \theta)} u (\rho e ^ {i \varphi}) \right| d \varphi \\ & \leqslant M \cdot \frac {2 p r + 2 r ^ {2}}{(\rho - r) ^ {2}}. \end{array}
$$

令 $\rho \to +\infty$ ，立即可得 $u(z_1) = u(0)$ ，由于 $z_1$ 的任意性，故 $f(z)$ 恒等于常数 $u(0)$ 。

证法二：因为 $u(z)$ 是在整个平面上调和的函数，所以存在一个函数 $f(z)$ ，它在整个平面上解析，并且 $\operatorname{Re} f(z) = u(z)$ ，又 $|u(z)| \leqslant M(M$ 是正的常数。

考虑函数 $e^{1(z)}$ ，显然它也在整个 $z$ 平面上解析，并且$\left|e^{1(z)}\right|=e^{0(z)}\leqslant e^{M}$ 。因此，根据刘维尔定理，可知 $e^{j(z)}$ 是常数，从而 $u(z)$ 也是常数。

7. 试求在单位圆盘内的调和函数，使其在单位圆的一段弧上取值1，而在圆上其余部分取值0。

解：设 $u(e^{i\varphi}) = \left\{ \begin{array}{ll}1, & 0 < \alpha < \varphi < \beta < 2\pi \\ 0, & 0 \leqslant \varphi \leqslant \alpha, \end{array} \right.$ 或 $\beta \leqslant \varphi \leqslant 2\pi$ 

由单位圆盘的普瓦松公式得：

$$
\begin{array}{r l} u (r e ^ {1 \theta}) & = \frac {1}{2 \pi} \int_ {\alpha} ^ {\beta} \frac {1 - r ^ {2}}{1 - 2 r \cos (\varphi - \theta) + r ^ {2}} d \varphi \\ & = \frac {1}{2 \pi (1 + r ^ {2})} \int_ {\alpha} ^ {\beta} \frac {(1 - r ^ {2}) d \varphi}{1 - \frac {2 r}{1 + r ^ {2}} \cos (\varphi - \theta)} \\ & = \frac {1}{2 \pi (1 + r ^ {2})} \int_ {\alpha} ^ {\beta} \frac {(1 - r ^ {2}) d \varphi}{1 + \frac {2 r}{1 + r ^ {2}} \cos (\varphi - \theta - \pi)} \\ & = \frac {1 - r ^ {2}}{2 \pi (1 + r ^ {2})} \cdot \frac {2}{\sqrt {1 - \left(\frac {2 r}{1 - r ^ {2}}\right) ^ {2}}} \cdot \\ & \cdot \operatorname{arctg} \left(\sqrt {\frac {1 - \frac {2 r}{1 - r ^ {2}}}{1 + \frac {r ^ {2}}{1 + r ^ {2}}}} \operatorname{tg} \frac {\varphi - \theta - \pi}{2}\right) _ {\alpha} ^ {\beta} \\ & = \frac {1}{\pi} \left[ \operatorname{arctg} \frac {(1 - r) \operatorname{tg} \frac {\beta - \theta - \pi}{2}}{1 + r} - \operatorname{arctg} \frac {(1 - r) \operatorname{tg} \frac {\alpha - \theta - \pi}{2}}{1 + r} \right] \\ & = \frac {1}{\pi} \left[ \operatorname{arctg} \frac {(1 - r) \operatorname{ctg} \frac {\alpha - \theta}{2}}{1 + r} - \operatorname{arctg} \frac {(1 - r) \operatorname{ctg} \frac {\beta - \theta}{2}}{1 + r} \right]. \end{array}
$$

8. 试求在上半平面内的调和函数 $u(z)$ ，使其在实轴上取值如下：

$$
u (t) = \left\{ \begin{array}{l l} 0 & , (\text {当} t <   - 1 \text {时}), \\ v & , (\text {当} - 1 <   t <   0 \text {时}), \\ (v _ {2} - v _ {1}) t + v _ {1}, & (\text {当} 0 <   t <   1 \text {时}), \\ 0 & , (\text {当} t > 1 \text {时}), \end{array} \right.
$$

解：由上半平面的普瓦松公式

$$
\begin{array}{r l} u (x, y) & = \frac {1}{\pi} \left[ \int_ {- 1} ^ {0} - \frac {v y d t}{(t - x) ^ {2} + y ^ {2}} + \right. \\ & \quad \left. + \int_ {0} ^ {1} \frac {\left[ (v _ {2} - v _ {1}) t + v _ {1} \right] y}{(t - x) ^ {2} + y ^ {2}} d t \right] \\ & = \frac {1}{\pi} \left[ \int_ {- 1} ^ {0} \frac {v y d t}{(t - x) ^ {2} + y ^ {2}} + \right. \\ & \left. + \int_ {0} ^ {1} \frac {\left[ (v _ {2} - v _ {1}) (t - x) + x (v _ {2} - v _ {1}) + v _ {1} \right] y}{(t - x) ^ {2} + y ^ {2}} d t \right] \\ & = \frac {1}{\pi} \left\{v (\operatorname{arctg} \frac {- x}{y} - \operatorname{arctg} \frac {- 1 - x}{y}) + \right. \\ & \left. + \frac {y (v _ {2} - v _ {1})}{2} [ \ln ((1 - x) ^ {2} + y ^ {2}) - \ln (x ^ {2} + y ^ {2}) ] + \right. \\ & \left. + [ x (v _ {2} - v _ {1}) + v _ {1} ] (\operatorname{arctg} \frac {1 - x}{y} - \operatorname{arctg} \frac {- x}{y}) \right\} \\ & = \frac {1}{\pi} \left\{v \operatorname{arctg} \frac {- x}{y ^ {2} + (1 + x) x} + \right. \\ & \left. + \frac {y}{2} (v _ {2} - v _ {1}) \ln \frac {(1 - x) ^ {2} + y ^ {2}}{x ^ {2} + y ^ {2}} + \right. \\ & \left. + [ x (v _ {2} - v _ {1}) + v _ {1} ] \operatorname{arctg} \frac {y}{y ^ {2} - (1 - x) x} \right\}. \end{array}
$$

# 第九章 解析函数对平面场的应用

1. 研究以下列各函数作为复势的平面稳定流动：

(1) $w = z^2$ 

解：在任一点 $z\neq0$ 的速度是 $\overline{f'(z)}=\overline{2z}$ 

流函数是 $\psi (x,y) = 2xy,$ 

所以流线是曲线 $xy = \dot{c}_1$ 

势函数是 $\varphi(x, y) = x^2 - y^2$ 

所以等势线是曲线

$$
x ^ {2} - y ^ {2} = c _ {2}.
$$

流体分别从平面上下两方用相同的速度流动，而在实轴相遇（图9.1），

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/b0f8f3b1ccc4f161a9b02196c55787a8056ae4ccddbe6e22182008d9265d8bc1.jpg)


原点是临界点。速度等于零。（图9.1）

(2) $w = \sqrt{z}$ . 

解：用极坐标表示为： $\sqrt{z} = \rho^{\frac{1}{2}}e^{\frac{t\theta}{2}}$ 

故流函数是 $\psi = \rho^{\frac{1}{2}}\sin \frac{\theta}{2}$ ，流线的方程是 $\rho = \frac{c_1}{\sin^2\frac{\theta}{2}}$ 。

势函数是 $\varphi = \rho \frac{1}{2} \cos \frac{\theta}{2}$ ，等势线的方程为 $\rho = \frac{c_2}{\cos^2 \frac{\theta}{2}}$ 

(3) $w = z + \frac{1}{z}$ . 

解：在任一点 $(z\neq0)$ 的速度是 $\overline{f'(z)}=1-\frac{y}{z^{2}}=1-\frac{1}{z^{2}}$ $=1+\frac{(y^{2}-x^{2})-i2xy}{(x^{2}+y^{2})^{2}}$ 流函数是 $\psi(x,y)=$ $=y-\frac{y}{x^{2}+y^{2}}$ ，流线的

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/18a9d0ab384f7ce1d7956144b3685f706e9192a3b4681809d90b53b2d03dd391.jpg)



图9.2


方程为 $y - \frac{y}{x^2 + y^2} = c_1$ ，当 $c_1 = 0$ 时，它由圆周 $x^2 + y^2 = 1$ 

势函数是 $\varphi (x,y) = x + \frac{x}{x^2 + y^2}$ 等势线为 $x + \frac{x}{x^2 + y^2} = c_2$ （4） $\omega = -\frac{1}{z^2}$ 

解：在任一点 $(z\neq0)$ 的速度是 $f'(z)=-\frac{2}{z^{3}}$ 。

流函数是 $\psi (x,y) = \frac{-2xy}{(x^2 + y^2)^2}$ ，流线方程是

$$
\frac {x y}{(x ^ {2} + y ^ {2}) ^ {2}} = c _ {1}
$$

势函数是 $\varphi(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2}$ ，等势线方程是

$$
\frac {x ^ {2} - y ^ {2}}{\left(x ^ {2} + y ^ {2}\right) ^ {2}} = c _ {3}.
$$

2. 求速度为 $f(z)$ 的平面稳定流动沿圆 $c$ 的环量，在这里我们分别设：

(1) $f(z) = \operatorname{tg} \pi z, c$ 为 $|z| = n$ ，其中 $n$ 是正整数；

(2) $f(z) = \frac{z^2 - 1}{(z^2 - R^2)^2}, c$ 为 $|z| = R + 1$ ，其中 $R > 0$ .

解：(1) $\int_{c} f(z) dz = \int_{c} \operatorname{tg} \pi z dz = \int_{c} \frac{\sin \pi z}{\cos \pi z} dz$ 

cosπz 在 c 内有 2n 个简单零点，即

$z = -n + \frac{1}{2}, -n + \frac{3}{2}, \cdots = \frac{1}{2}, \frac{1}{2}, \cdots, n - \frac{3}{2}, n - \frac{1}{2};$ 

因 $\cos \pi z$ 的 $2n$ 个简单零点是 $\operatorname{tg} \pi z$ 的简单极点，且 $\operatorname{tg} \pi z$ 再无其它奇点，而每一极点处的留数为 $\frac{\sin \pi z}{(\cos \pi z)'} = -\frac{1}{\pi}$ .

故 $\int_{c} \mathrm{tg}\pi z dz = 2\pi i \cdot 2n \cdot (-\frac{1}{\pi}) = -4n i.$ 

因此 $\mathrm{J}=\mathrm{Re}(-4\pi i)=0.$ 

$$
\int_ {c} ^ {\cdot} \frac {z ^ {2} - 1}{(z ^ {2} - R ^ {2}) ^ {2}} d t z = \int_ {c} ^ {\cdot} \frac {z ^ {2} - 1}{(z - R) ^ {2} (z + R) ^ {2}} d z, \tag {2}
$$

$c:|z| = R + 1, z = \pm R$ 为 $f(z) = \frac{z^2 - 1}{(z - R)^2 (z + R)^2}$ 的二阶极

$$
\begin{array}{r l}\operatorname{Res} (f, R)&= \lim _ {z \rightarrow R} \frac {d}{d z} \left[ (z - R) ^ {2} f (z) \right]\\&= \lim _ {z \rightarrow R} \frac {d}{d z} \left[ \frac {z ^ {2} - 1}{(z + R) ^ {2}} \right],\end{array}
$$

$$
= \lim _ {z \rightarrow R} \frac {2 (z R + 1)}{(z + R) ^ {8}} = \frac {2 (R ^ {2} + 1)}{(2 R) ^ {8}} \times \frac {1}{4 R} + \frac {1}{4 R ^ {3}}
$$

$$
\begin{array}{r l} \operatorname{Res} [ f, - R ] & = \lim _ {z \to - R} \frac {d}{d z} - [ (z + R) ^ {2} f (z) ] \\ & = \lim _ {z \to - R} \frac {d}{d z} - \left[ \frac {z ^ {2} - 1}{(z - R) ^ {2}} \right] = \lim _ {z \to - R} \frac {2 (1 - R z)}{(z - R) ^ {3}} \\ & = \frac {2 (1 + R ^ {2})}{(- 2 R) ^ {3}} = - \left(\frac {1}{4 R} + \frac {1}{4 R ^ {3}}\right). \end{array}
$$

从而 $\Gamma = 0$ 

$$
+ \operatorname{Res} [ f (z), - R ] \} = 0
$$

3. 平面静电场的势函数是 $v = \arctan \frac{tg\pi y}{\text{th}\pi x}$ ，试求电力线的方程与复势。

解：

$$
\begin{array}{r l} \therefore \frac {\partial u}{\partial y} & = - \frac {\partial v}{\partial x} = \frac {- 1}{1 + \left(\frac {t g \pi y}{t h \pi x}\right) ^ {2}} \left(- \frac {\pi t g \pi y}{s h ^ {2} \pi x}\right) \\ & = \frac {1}{1 + \frac {\sin^ {2} \pi y c h ^ {2} \pi x}{s h ^ {2} \pi x \cos^ {2} \pi y}} \left(\frac {\pi \sin \pi y}{s h ^ {2} \pi x \cos \pi y}\right) \\ & = \frac {\pi \cos \pi y \sin \pi y}{s h ^ {2} \pi x \cos^ {2} \pi y + s i n ^ {2} \pi y c h ^ {2} \pi x} \\ & = \frac {\pi \cos \pi y \sin \pi y}{s h ^ {2} \pi x + s i n ^ {2} \pi y}. \end{array}
$$

同样可求得： $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y} = \frac{\pi \sin x \sin x}{\sin^2 x + \sin^2 \pi y}$ 

$$
\begin{array}{r l} & {\therefore d u = \frac {\partial u}{\partial x} d x + \frac {\partial u}{\partial y} d y} \\ & {= - \frac {\pi s h \pi x c h \pi x}{s h ^ {2} \pi x + s i n ^ {2} \pi y} d x + \frac {\pi s i n \pi x \cos \pi y}{s h ^ {2} \pi x + s i n ^ {2} \pi y} d y} \\ & {\qquad = d \ln \sqrt {s h ^ {2} \pi x + s i n ^ {2} \pi y}} \\ {\text {又}} & {s h \pi z = s h (\pi x + i \pi y) = s h \pi x c h i \pi y + c h \pi x s h i \pi y} \\ & {\qquad = s h \pi x \cos \pi y + i c h \pi x \sin \pi y} \\ & {\therefore | s h \pi z | = \sqrt {s h ^ {2} \pi x \cos^ {2} \pi y + c h ^ {2} \pi x \sin^ {2} \pi y}} \\ & {\qquad = \sqrt {s h ^ {2} \pi x + s i n ^ {2} \pi y}} \end{array}
$$

从而 $du = d\ln |\operatorname{sh}\pi z|$ ，由此推得电力线的方程为：

$u = \ln |\operatorname{sh}\pi z| + c_1$ ，即 $|\operatorname{sh}\pi z| = c_2$ ，复势为 $\Phi (z) = \ln \operatorname {sh}\pi z + c_{0}$ 

4. 平面静电场的等势线为圆周 $x^{2} + y^{2} = 2ax$ ，其中 $a$ 为一实数，求在 $(2a, 0)$ 与 $(a, a)$ 的电场强度大小的比。

解： $\because$ 等势线为 $x^{2} + y^{2} = 2ax,$ 

故势函数为 $v = \frac{x^2 + y^2}{2x}$ 。

$$
\begin{array}{r l} & {\text {但} E = \sqrt {\left(\frac {\partial v}{\partial x}\right) ^ {2} + \left(\frac {\partial y}{\partial y}\right) ^ {2}},} \\ & {\therefore - \frac {\partial v}{\partial x} = \frac {1}{2} - \frac {y ^ {2}}{2 x ^ {2}}, \frac {\partial v}{\partial y} = \frac {y}{x}.} \\ & {\therefore E = \sqrt {\left(\frac {1}{2} - \frac {y ^ {2}}{2 x ^ {2}}\right) ^ {2} + \left(\frac {y}{x}\right) ^ {2}}} \\ & {\qquad = \frac {1}{2} \left(1 + \frac {y ^ {2}}{x ^ {2}}\right)} \\ & {\qquad E _ {1} = \frac {1}{2} \left(1 + \frac {y ^ {2}}{x ^ {2}}\right) _ {x = 2 a} = \frac {1}{2}} \end{array}
$$

$$
E _ {2} = \frac {1}{2} \left(1 + \frac {y ^ {2}}{x ^ {2}}\right) _ {x = y = a} = 1 \therefore E _ {1} = \frac {1}{2} = \frac {1}{2}.
$$

5. 设在射线 $x = 0, y \geqslant a (>0)$ 上，电势为 $V_{0}$ ，而在实轴上为零，求所产生的静电场。

解：求静电场的复势就是找一函数 $w = f(z)$ ，使已知区域 $D$ 保形映照成 $w$ -平面上的带形 $0 < \operatorname{Im} w < V_0$ ，而使射线，实轴分别与 $\operatorname{Im} w^2 = V_0$ ， $\operatorname{Im} w = 0$ 相对应。按下面的映照（图9.3）来完成，

∴ $w = \frac{V_{0}}{\pi} \ln \frac{\sqrt{z^{2} + a^{2} - az}}{\sqrt{z^{2} + a^{2} + az}}$ 为所求复势，它是区域 D 内单值函数，用它可求出静电场中的各量。

6. 试求垂直于 $z$ 平面且与 $z$ 平面交于圆 $|z| = 1$ 及 $|z - 1| = \frac{5}{2}$ 的两个柱面之间的静电场，设两柱面之间的电势差为1。

解：首先作分式线性映射 $w_{1}$ 与 $\frac{z - z_{1}}{z - z_{2}}, z_{1}, z_{2}$ 是关于 $c_{1}: |z| = 1$ 和 $c_{2}: |z - 1| = \frac{5}{2}$ 对称的两点。把 $\overline{c}_{1}$ 和 $c_{2}$ 映照为 $w_{1}$ 平面上的 $c_{1}'$ 和 $c_{2}'$ , $z_{1}$ 和 $z_{2}$ 映照为 $w_{1} = 0$ , $w_{1} = \infty$ 。由于 $w_{1} = 0$ 和 $w_{1} = \infty$ 是关于 $c_{1}'$ 和 $c_{2}'$ 对称的，故 $c_{1}', c_{2}'$ 为中心在 $w_{1} = 0$ 处的两个同心圆。（图9.4）

由于 $c_{1}, c_{2}$ 的中心均在实轴上，所以点 $z_{1}$ 和 $z_{2}$ 也应该在实轴上，于是可设 $z_{1} = x_{1}, z_{2} = x_{2}$ ，

$\because x_{1}, x_{2}$ 关于 $c_{1}$ 对称，故有 $x_{1}x_{2}=1$ ，又 $x_{1}, x_{2}$ 关于 $c_{2}$ 对称，故也有 $(x_{1}-1)(x_{2}-1)=\left(\frac{5}{2}\right)^{2}$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/769216657f1ecc590a1489c4dc1379a2d69b186d3c0e01b9fd63091cbdc51fb4.jpg)


解上面两式可得： $x_{1} = -\frac{1}{4}, x_{2} = -4,$ 故 $w = \frac{z + \frac{1}{4}}{z + 4}$ 

由于实轴上的点映照到实轴，边界映照到边界，那么 $c_{1}^{\prime}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/07ddc6c0f4dcfa21d7bcb3e101efbdce3823528db334a0a7774213faca485cd4.jpg)


的半径 $r_{1}=\frac{1}{1+4}\frac{1}{4}=1$ ，$c_{2}^{\prime}$ 的半径 $r_2 = \frac{7}{2} + \frac{1}{4} = \frac{1}{2}$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/86e2a6cad88ada4d7f2bfdd74f9b648219c9dde939bf9692ecc4f19f0dec755e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/8d125cf33f7359674ea66c637467196e944d7bcab771f7d4b9b8e3a6c07d61cd.jpg)



图9.4


故按 §2 第四段例 1 的结果得：

$$
\begin{array}{r l} \Phi (z) & = \frac {i}{2} \ln \frac {1}{2} - \ln \frac {1}{4} \left(2 \ln \left(\frac {z + \frac {1}{4}}{z + 4}\right) - \ln \frac {1}{2} \ln \frac {1}{2} + \ln \frac {1}{4}\right) \\ & = \frac {i}{2 \ln 2} \left(2 \ln \frac {1}{4} + 2 \ln \left(\frac {4 z + 1}{z + 4}\right) + \ln 8\right). \end{array}
$$

此即为所求复势。有了复势，该静电场中各量即可求得。这个函数是多值解析函数，它的实部即力函数 $\psi(x, y)$ 是多值的。

$$
\therefore \quad \bullet \{r, 1, - 1 \}
$$

