## 编者的话

复变函数与拉普拉斯变换 $^{[1]}$ 是工程技术中常用的数学工具，在很多高校中作为一门独立的课程开设。由浙江大学出版社出版的《复变函数与拉普拉斯变换》一书（在本书中简称参考书目 $^{[1]}$ ），由于其内容简洁，篇幅适中，并结合一些工程实际，自1988年第1版问世以来，已修订了3次，重印了12次。本书作为一本教学与习题辅导书，主要以该教材为蓝本，参考了国内外相关课程的教材，旨在帮助读者理清思路，明晰概念，提高解题能力。为此，本书从读者认知的实际过程出发，在每一章中均按照基本要求、基本概念、思考题及解答、习题及解答循序渐进地设置了模块。如在基本要求中，对每一章应该掌握的内容作了提纲挈领式的描述，使读者能在几百字的篇幅中对学习的目标和任务有一个明确的认识和回顾。在[基本概念]中，对该章必须了解的核心概念和知识点，通过一些精选的例题加深并拓宽了认识，至于参考书目 $^{[1]}$ 中的例题则不再重复列举。书中省略了一些超出教育部大纲要求的内容与证明 $^{[2]}$ 。[思考题及解答]不仅能帮助读者加深理解课程内容，还能为独立完成习题作一些铺陈。[习题及解答]除了介绍基本的解题方法，有的还对其他解题思路作了提示。

为了方便读者在工程技术实践中的应用,有关留数计算公式、拉氏变换公式及保角映射的一些图示等仍然作为一些简单的附表放在本书的末尾,以供参考、备查.

本书力求行文通顺,推理清楚透彻,希望它能成为读者学习复变函数理论与方法时的有益的补充读物.

在此要特别感谢责任编辑陈晓嘉女士. 在本书的编写过程中，她自始至终给了我许多很好的建议与热情的支持；同时也衷心地感谢我的许多从事“复变函数”教学的同行，与他们经常不断地交流看法，也督促和帮助我不断地更新内容、改正谬误、精益求精.

由于作者水平有限，错误与不妥之处敬请广大读者批评指教。

编者于求是园

2004年8月

## 目录

第一章 复数的预备知识 …… 1
[基本要求] …… 1
[基本概念] …… 1
[思考题及解答] …… 12
[习题及解答] …… 15
第二章 解析函数 …… 23
[基本要求] …… 23
[基本概念] …… 24
[思考题及解答] …… 39
[习题及解答] …… 44
第三章 复变函数积分 …… 59
[基本要求] …… 59
[基本概念] …… 60
[思考题及解答] …… 80
[习题及解答] …… 84
第四章 台劳(Taylor)级数与罗朗(Laurent)级数 …… 94
[基本要求] …… 94
[基本概念] …… 94
[思考题及解答] …… 114
[习题及解答] …… 120
第五章 留数 …… 135
[基本要求] …… 135

[基本概念] …… 136
[思考题及解答] …… 165
[习题及解答] …… 173
第六章 保角映射…… 196
[基本要求] …… 196
[基本概念] …… 196
[思考题及解答] …… 221
[习题及解答] …… 228
第七章 拉普拉斯变换…… 250
[基本要求] …… 250
[基本概念] …… 250
[习题及解答] …… 261
附表Ⅰ 某些保角映射及其示意图…… 281
附表Ⅱ 留数公式表…… 283
附表Ⅲ 某些定积分的计算公式…… 285
附表Ⅳ 拉普拉斯变换主要公式表…… 287
附表Ⅴ 拉普拉斯变换简表…… 288
参考书目…… 298

# 第一章 复数的预备知识

## 【基本要求】

（1）能根据复数的定义及复平面的建立，将复数用不同的方式（代数形式、三角函数形式、指数形式）表示出来并互相转化.

(2) 掌握复数的四则运算, 了解复数的模与辐角的意义, 会进行复数的乘积与商、乘幂与方根的运算, 会选取适当的复数表示式简化复数的运算.

(3) 掌握扩充复平面上无穷远点 $(\infty)$ 的概念.

(4) 了解复平面上点集的概念(特别是光滑曲线与区域的定义),会判断平面图形与其复数表示之间的关系.

## 【基本概念】

## 1. 复数

## (1) 复数的定义与共轭复数

复数 $z = x + \mathrm{i}y$ ， $x$ 和 $y$ 为实数，i为虚数单位， $\mathrm{i}^2 = -1$ 

实部 $x = \operatorname{Re}(z)$ ，虚部 $y = \operatorname{Im}(z)$ .

两复数相等：当且仅当它们的实部与虚部分别相等.

记复数 $z = x + \mathrm{i}y$ 的共轭复数为 $\overline{z} = x - \mathrm{i}y$ ，它具有性质：

$$
\overline{\bar z}=z,\quad z+\bar z=2\operatorname{Re}z,\quad z-\bar z=2i\operatorname{Im}z.\tag{1.1}
$$

(2) 模与辐角

复数 $z = x + \mathrm{i}y$ 的模

$$
r = \mid z \mid = \sqrt {x ^ {2} + y ^ {2}} \geqslant 0\tag{1.2}
$$

显然有

$$
\mid z \mid^ {2} = z \overline {{{z}}}, \mid \overline {{{z}}} \mid = \mid z \mid\tag{1.3}
$$

$$
\begin{array}{r l} \mid y \mid & = \mid \operatorname{Im} (z) \mid \leqslant \mid z \mid \leqslant \mid \operatorname{Re} (z) \mid + \mid \operatorname{Im} (z) \mid \\ & = \mid x \mid + \mid y \mid \end{array}\tag{1.4}
$$

(1.5) 

$$
\mid z _ {1} + z _ {2} \mid \leqslant \mid z _ {1} \mid + \mid z _ {2} \mid\tag{1.6}
$$

$$
\mid z _ {1} - z _ {2} \mid \geqslant \mid \mid z _ {1} \mid - \mid z _ {2} \mid \mid\tag{1.7}
$$

例1 利用共轭复数与模的性质证明复数的三角形不等式(1.6):

$$
\begin{array}{r l} & {\mid z _ {1} + z _ {2} \mid \leqslant \mid z _ {1} \mid + \mid z _ {2} \mid} \\ {\text {证}} & {\mid z _ {1} + z _ {2} \mid^ {2} = (z _ {1} + z _ {2})   \overline {{{(z _ {1} + z _ {2})}}}} \\ & {= (z _ {1} + z _ {2}) (\overline {{{z}}} _ {1} + \overline {{{z}}} _ {2})} \\ & {= z _ {1} \overline {{{z}}} _ {1} + z _ {1} \overline {{{z}}} _ {2} + z _ {2} \overline {{{z}}} _ {1} + z _ {2} \overline {{{z}}} _ {2}} \\ & {= \mid z _ {1} \mid^ {2} + z _ {1} \overline {{{z}}} _ {2} + (\overline {{{z _ {1} \overline {{{z}}} _ {2}}}}) + \mid z _ {2} \mid^ {2}} \\ & {= \mid z _ {1} \mid^ {2} + 2 \mathrm{Re} (z _ {1} \overline {{{z}}} _ {2}) + \mid z _ {2} \mid^ {2}} \\ & {\leqslant \mid z _ {1} \mid^ {2} + 2 \mid z _ {1} \overline {{{z}}} _ {2} \mid + \mid z _ {2} \mid^ {2}} \\ & {= \mid z _ {1} \mid^ {2} + 2 \mid z _ {1} \mid \mid z _ {2} \mid + \mid z _ {2} \mid^ {2}} \\ & {= (\mid z _ {1} \mid + \mid z _ {2} \mid) ^ {2}} \end{array}
$$

当 $z \neq 0$ 时，实轴正向与复数 $z$ 所表示的向量之间的夹角

$$
\theta = \operatorname{Arg} z
$$

称为复数 $z$ 的辐角，按模 $2\pi$ 确定；当 $x\ne0$ 时 $\tan\theta=y/x$，计算主值必须判断象限。

满足条件 $-\pi < \theta_0 \leqslant \pi$ 的辐角 $\theta_0$ 称为 $\operatorname{Arg} z$ 的主值，记为

$$
\theta_ {0} = \arg z (- \pi <   \theta_ {0} \leqslant \pi)\tag{1.8}
$$

于是

$$
\operatorname{Arg} z = \arg z + 2 k \pi (k = 0, \pm 1, \pm 2, \dots)\tag{1.9}
$$

## (3) 三角函数与指数表示

如果称 $z = x + \mathrm{i}y$ 为复数的代数表示形式，那么由 $x = r\cos \theta$ 与 $y = r\sin \theta$ 得复数的三角函数表示式

$$
z = r \cos \theta + i r \sin \theta = r (\cos \theta + i \sin \theta)\tag{1.10}
$$

利用欧拉(Euler)公式 $\mathrm{e}^{\mathrm{i}\theta} = \cos \theta +\mathrm{i}\sin \theta$ ，可将复数 $z$ 转化为指数表示式

$$
z = r e ^ {i \theta}\tag{1.11}
$$

其中 $r = |z|$ ， $\theta = \mathrm{Arg}z$ 

复数的上述三种表示形式可互相转换，而当 $x = x + \mathrm{i}y$ 已知时转换成其他形式的关键是需要计算复数 $z$ 的模 $|z|$ 与辐角的主值 $\theta_0 = \arg z$ .

对复数 $z = x + \mathrm{i}y$ ，模 $r = |z| = \sqrt{x^2 + y^2} \geqslant 0.$ 其辐角的主值 $\arg z \in (-\pi, \pi]$ 与 $\tan \theta$ 的反正切主值 $\arctan \frac{y}{x} \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ 之间有如下的关系：

$$
\operatorname * {a r g} _ {(z \neq 0)} = \left\{ \begin{array}{l l} \arctan \frac {y}{x}, & x > 0; (\mathrm{I、IV象限与正实轴}) \\ \frac {\pi}{2}, & x = 0, y > 0; (\text {正虚轴}) \\ \arctan \frac {y}{x} + \pi , & x <   0, y \geqslant 0; (\text {II象限与负实轴}) \\ \arctan \frac {y}{x} - \pi , & x <   0, y <   0; (\text {III象限}) \\ - \frac {\pi}{2}, & x = 0, y <   0. (\text {负虚轴}) \end{array} \right.\tag{1.12}
$$

## 2. 复数的运算,复数的乘积与商,乘幂与方根

用代数表达式表示的两个复数 $z_{1} = x_{1} + \mathrm{i}y_{1}, z_{2} = x_{2} + \mathrm{i}y_{2}$ 在进行加减乘除的四则运算时与两实数的四则运算并无多大区别，只需在运算过程中将 $\mathbf{i}^2 = -1$ 代入，且将实部与实部、虚部与虚部分别归并即可。两复数的商 $\frac{z_1}{z_2} (z_2 \neq 0)$ 的运算可先将分母实数化（即分子分母同乘以分母的共轭复数 $\overline{z}_2$ ）再运算之。

利用复数的三角表达式或指数表达式来对两个复数(或多个复数)相乘或相除, 特别是一个复数的乘幂与开方运算, 就要简捷得多.

(1) 两个复数的乘积与商在指数形式下的运算

设 $z_{1} = r_{1}\mathrm{e}^{\mathrm{i}\theta_{1}}$ ， $z_{2} = r_{2}\mathrm{e}^{\mathrm{i}\theta_{2}}$ ，则

$$
z _ {1} z _ {2} = r _ {1} \mathrm{e} ^ {\mathrm{i} \theta_ {1}} \cdot r _ {2} \mathrm{e} ^ {\mathrm{i} \theta_ {2}} = r _ {1} r _ {2} \mathrm{e} ^ {\mathrm{i} (\theta_ {1} + \theta_ {2})}\tag{1.13}
$$

所以有

$$
\mid z _ {1} z _ {2} \mid = r _ {1} r _ {2} = \mid z _ {1} \mid \mid z _ {2} \mid\tag{1.14}
$$

$$
\operatorname{Arg} (z _ {1} - z _ {2}) = \operatorname{Arg} z _ {1} + \operatorname{Arg} z _ {2} \tag {①}\tag{1.15}
$$

(1.14)式说明两个复数乘积的模等于这两个复数的模的乘积.当 $z_{2} \neq 0$ 时，有

$$
\left| \frac {z _ {1}}{z _ {2}} \right| = \frac {r _ {1}}{r _ {2}} = \frac {\mid z _ {1} \mid}{\mid z _ {2} \mid}\tag{1.16}
$$

$$
\operatorname{Arg} \left(\frac {z _ {1}}{z _ {2}}\right) = \operatorname{Arg} z _ {1} - \operatorname{Arg} z _ {2} \tag {②}\tag{1.17}
$$

(1.16)式说明两个复数的商的模等于这两个复数的模的商.

## (2) 复数的乘幂与方根

设 $z = r\mathrm{e}^{\mathrm{i}\theta}$ ，利用公式(1.13)，可得它的 $n$ 次幂

$$
z ^ {n} = r ^ {n} \cdot \mathrm{e} ^ {\mathrm{i} n \theta} = r ^ {n} (\cos n \theta + \mathrm{i} \sin n \theta) (n \geqslant 2)\tag{1.18}
$$

又因为

$$
z ^ {n} = \left[ r (\cos \theta + \mathrm{i} \sin \theta) \right] ^ {n} = r ^ {n} (\cos \theta + \mathrm{i} \sin \theta) ^ {n}\tag{1.19}
$$

在(1.18)与(1.19)式中取 $r = |z| = 1$ 得到棣莫佛(de Moivre)公式

$$
(\cos \theta + \mathrm{i} \sin \theta) ^ {n} = \cos n \theta + \mathrm{i} \sin n \theta\tag{1.20}
$$

从(1.18)式可知

$$
\mid z ^ {n} \mid = r ^ {n} = \mid z \mid^ {n}\tag{1.21}
$$

复数的 $n$ 次方根是复数 $n$ 次乘幂的逆运算.

设 $z = r\mathrm{e}^{\mathrm{i}\theta}$ 为已知复数， $n$ 为整数，且 $n \geqslant 2$ ，则称满足方程

$$
w ^ {n} = z
$$

的所有 w 的值为 z 的 n 次方根，记为

$$
w = \sqrt [ n ]{z} \quad \text {或} \quad w = z ^ {\frac {1}{n}}
$$

设 $w = \rho \mathrm{e}^{\mathrm{i}\varphi}$ ，由 $w^n = z$ 得 $(\rho \mathrm{e}^{\mathrm{i}\varphi})^n = r\mathrm{e}^{\mathrm{i}\theta},\theta = \operatorname {Arg}z.$ 再设 $\theta_0 =$ argz，则有

$$
\rho^ {n} = r, n \varphi = \theta_ {0} + 2 k \pi (k = 0, \pm 1, \pm 2, \dots)
$$

解之得

$$
\rho = \sqrt [ n ]{r}, \varphi = \frac {\theta_ {0} + 2 k \pi}{n} (k = 0, \pm 1, \pm 2, \dots)\tag{1.22}
$$

$$
w _ {k} = (\sqrt [ n ]{z}) _ {k} = \sqrt [ n ]{r} \mathrm{e} ^ {\mathrm{i} \frac {\theta_ {0} + 2 k \pi}{n}} (k = 0, 1, 2, \dots , n - 1)\tag{1.23}
$$

例 2 利用两种方法计算 $(- \sqrt{3}-i)^{3}$ .

解（a）用复数的代数表示式运算：

$$
\begin{array}{r l} (- \sqrt {3} - \mathrm{i}) ^ {3} & = (- \sqrt {3}) ^ {3} + 3 (- \sqrt {3}) ^ {2} (- \mathrm{i}) + 3 (- \sqrt {3}) (- \mathrm{i}) ^ {2} + (- \mathrm{i}) ^ {3} \\ & = - 3 \sqrt {3} - 9 \mathrm{i} + 3 \sqrt {3} + \mathrm{i} = - 8 \mathrm{i} \end{array}
$$

(b) 转化为指数形式运算：

因为 $|\sqrt{3} - \mathrm{i}| = 2$ 

$$
\begin{array}{r l} \arg (- \sqrt {3} - \mathrm{i}) & = \arctan \left(\frac {- 1}{- \sqrt {3}}\right) - \pi = \frac {\pi}{6} - \pi = - \frac {5 \pi}{6} \\ (- \sqrt {3} - \mathrm{i}) ^ {3} & = (2 \mathrm{e} ^ {- \frac {5}{6} \pi \mathrm{i}}) ^ {3} = 8 \mathrm{e} ^ {- \frac {1 5}{6} \pi \mathrm{i}} = 8 \cdot \mathrm{e} ^ {- \frac {\pi}{2} \mathrm{i}} = - 8 \mathrm{i} \end{array}
$$

显然, 当幂次不是很高时用上述两种方法计算复数的乘幂, 工作量的差别不大, 但如果上题改为求 $(- \sqrt{3} - i)^{11}$ 的话, 那么用方法 (b) 显然比用方法 (a) 便捷.

## 3. 复球面、扩充复平面与无穷远点

用三维空间中的球面投影法来引进扩充的复平面 $\mathfrak{S}$ 与无穷远点 $(\infty)$ 概念.

设 $S$ 是三维空间中以 $(0, 0, \frac{1}{2})$ 为中心、直径为 1 的球面； $N(0, 0, 1)$ 为球的北极， $O(0, 0, 0)$ 是球的南极，复平面 $\mathfrak{C}$ 与球面 $S$ 在 $O$ 点相切。球面 $S$ 上的点的坐标由 3 个实数 $(x, y, \xi)$ 确定，其中复数 $z = x + iy$ 被认为是点 $(x, y, 0)$ ，见图 1-1。设复平面 $\mathfrak{C}$ 上点 $z(x, y, 0)$ ，考虑三维空间中连结 $z$ 与 $S$ 上的北极点 $N$ 的线段 $L$ ，则 $L$ 与 $S$ 的交点只有一点为 $P$ ，反之，对于 $S$ 上的一点 $P_i$ ，就有 $\mathfrak{C}$ 上的 $z_i$ 与之对应，这就建立了复平面 $\mathfrak{C}$ 与球面除 $N$ 以外的一一对应 $z \leftrightarrow P$ 。复平面上模为 1 的点

$$
z = x + \mathrm{i} y, z \in \{z; x ^ {2} + y ^ {2} = 1 \}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/5bcc38f9bea9cf0206fcd60a5c85e59f73b0c2d7eb28cb45ec430e5d27560ca1.jpg)



图1-1 复球面


对应了球面 S 上的点 $P\left(\frac{x}{2}, \frac{y}{2}, \frac{1}{2}\right)$ .

设 $z = x + \mathrm{i}y$ 是模大于1的点，则对应的 $P$ 点落在上半球面内，此时 $P$ 点的竖坐标 $\xi >\frac{1}{2}$ 

设 $z = x + \mathrm{i}y$ 的模小于1，则对应的 $P$ 点落在下半球面内，此时 $P$ 点的竖坐标 $\xi < \frac{1}{2}$ 

复数 $z = 0$ 对应了南极点 $O$ , 当 $|z| \to +\infty$ 时的 $z$ 所对应的 $P \to N$ . 复平面 $\mathfrak{C}$ 上与球面 $S$ 的北极点 $N$ 相对应的点为无穷远点, 记 $z = \infty$ , 它是模为 $+\infty$ 的点. 有限复平面 $\mathfrak{C}$ 加上无穷远点“ $\infty$ ”, 称为扩充的复平面. 记 $\bar{\mathfrak{C}} = \mathfrak{C} \cup \{\infty\}$ , 与扩充复平面 $\bar{\mathfrak{C}}$ 相对应的球面 $S$ 称为复球面.

## 4. 复平面上的点集概念, 平面图形的复数表示

## (1) 曲线的概念

设 $x(t)$ 与 $y(t)$ 是实变量 $t$ 的实值函数，它们在闭区间 $[\alpha, \beta]$ 上连续，则由方程组

$$
\left\{ \begin{array}{l l} x = x (t) \\ y = y (t) \end{array} \right. \quad (\alpha \leqslant t \leqslant \beta)\tag{1.24}
$$

或由定义在区间 $[\alpha, \beta]$ 上的连续复值函数

$$
z (t) = x (t) + \mathrm{i} y (t) \quad (\alpha \leqslant t \leqslant \beta)\tag{1.25}
$$

所描绘的点集 C，称为复平面上的一条有向曲线，(1.25)式也称为曲线 C 的参数表示式.

$A = z(\alpha) = x(\alpha) + \mathrm{i}y(\alpha)$ 为曲线 $C$ 的起点； $B = z(\beta) = x(\beta) +$ $\mathrm{i}y(\beta)$ 为曲线 $C$ 的终点.

如果一条曲线以 B 为起点、A 为终点，且逆着 C 的方向变化，则称它为 C 的反向曲线，记为 $C^{-}$ .

设 $z_0 = x_0 + \mathrm{i}y_0$ 与 $z_{1} = x_{1} + \mathrm{i}y_{1}$ 是复平面上两个给定的点，则连接 $z_0$ 与 $z_{1}$ 的直线段 $C$ 的参数方程为：

$$
C: z (t) = [ x _ {0} + (x _ {1} - x _ {0}) t ] + \mathrm{i} [ y _ {0} + (y _ {1} - y _ {0}) t ] \quad (0 \leqslant t \leqslant 1)
$$

或

$$
\begin{array}{r l} C: z (t) & = z _ {0} + (z _ {1} - z _ {0}) t \\ & (0 \leqslant t \leqslant 1) \end{array}\tag{1.26}
$$

见图1-2.

显然， $C$ 的逆向曲线 $C^{-}$ 的参数方程为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/31a809b69b18fcafd578891c8e0a266b0eaad86e27f4a58a847b3aedb88732f5.jpg)


$$
\begin{array}{r l} C ^ {-}: \gamma (t) & = z _ {1} + (z _ {0} - z _ {1}) t \\ & = z (1 - t) \quad (0 \leqslant t \leqslant 1) \end{array}
$$


图1-2


(1.27) 

一般情况下,如果曲线 C 的参数方程已知为

$$
C: z = z (t) \quad (\alpha \leqslant t \leqslant \beta)
$$

则 $C^{-}$ 的参数方程为

$$
C ^ {-}: \gamma (t) = z (\alpha + \beta - t) \quad (\alpha \leqslant t \leqslant \beta)\tag{1.28}
$$

如果一条曲线具有性质 $z(\alpha) = z(\beta)$ ，则称它为闭曲线。

对于曲线 $C: z(t) = x(t) + \mathrm{i}y(t) (\alpha \leqslant t \leqslant \beta)$ ，当 $\alpha \leqslant t_1 \leqslant \beta$ ， $\alpha < t_2 \leqslant \beta, t_1 \neq t_2$ 时有 $z(t_1) \neq z(t_2)$ ，则称 $C$ 为简单曲线。（直观上

说简单曲线没有纽结）

如果曲线 $C: z(t) = x(t) + \mathrm{i}y(t) (\alpha \leqslant t \leqslant \beta), x(t)$ 与 $y(t)$ 在 $[\alpha, \beta]$ 上可微，且 $[x'(t)]^2 + [y'(t)]^2 \neq 0$ ，则称 $C$ 为光滑曲线； $x(t)$ 与 $y(t)$ 在 $[\alpha, \beta]$ 内除有限个点外可微，则称 $C$ 为分段光滑曲线。今后如无特别说明，曲线都是指光滑曲线或分段光滑曲线。

例 3 找出下列直线段的参数表达式：

(a) 连结原点 $z_{0}=0$ 到点 $z_{1}=1+i$ 的直线段；

(b) 连结点 $z_0 = 2$ 到 $z_1 = 1 + \mathrm{i}$ 的直线段.

解 (a) $z_0 = 0, z_1 = 1 + \mathrm{i}$ , 由(1.26)式,

$$
\begin{array}{r l} C _ {1}: z (t) & = z _ {0} + (z _ {1} - z _ {0}) t = (1 + \mathrm{i}) t \\ & (0 \leqslant t \leqslant 1) \quad (\text {见图} 1 - 3) \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/b41d090c70e4eac38616a1bd33ade9be630aa07e951258f32ad0111acd4954f4.jpg)



图1-3


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/36265b07f9a51fc2dbb23d9dc191762f6bdaba39222e012f4fb5187d45142534.jpg)



图1-4


(b) $z_0 = 2, z_1 = 1 + \mathrm{i}$ , 由(1.26)式,

$$
C _ {2}: z (t) = 2 + (1 + \mathrm{i} - 2) t = 2 + (\mathrm{i} - 1) t (0 \leqslant t \leqslant 1)
$$

(见图 1-4)

例4 找出抛物线 $y = x^{2}$ 上部分曲线的参数表达式：

(a) 抛物线上连结原点 $z_{0}=0$ 到点 $z_{1}=2+4i$ 的曲线段；

(b) 抛物线上连结点 $1+i$ 到原点的曲线段.

解 设 $x(t) = t, y(t) = t^2 (-\infty < t < +\infty)$ 为抛物线 $y = x^2$ 的参数表示式，即

$$
z (t) = t + t ^ {2} \mathrm{i} (- \infty <   t <   + \infty)
$$

$$
(a) t \in [ 0, 2 ]: z (0) = 0, z _ {1} = z (2) = 2 + 4 i.
$$

所以

$$
C _ {1}: z (t) = t + t ^ {2} \mathrm{i} \quad (0 \leqslant t \leqslant 2) \quad (\text { 见   图 } 1 - 5)
$$

(b) 设以 $z_0 = z(0) = 0$ 为起点, $z_1 = z(1) = 1 + \mathrm{i}$ 为终点的抛物线上一部分是 $C_2: z(t) = t + t^2\mathrm{i} (0 \leqslant t \leqslant 1)$ , 则所求曲线即是 $C_2$ 的逆向曲线

$$
\begin{array}{r l} C _ {2} ^ {-}: \gamma (t) & = z (1 - t) \\ & = (1 - t) + (1 - t) ^ {2} \mathrm{i} \quad (0 \leqslant t \leqslant 1) \quad (\text {见图} 1 - 6) \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/37cdf66b274c7001ceb1d62bfa34e4adef44213e92a0a30dab97a3a2ed0df299.jpg)



图1-5


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/47425c29aa9bb5f19bff0c7bdc42bb9e473e795bb0592c88ac00234b19666abe.jpg)



图1-6


例5 找出沿着圆周曲线 $|z| = R$ 的逆时针方向以 $-\mathrm{i}R$ 为起点、iR为终点的曲线的参数方程.

$$
\text { 解 } \quad C: z (t) = R \mathrm{e} ^ {\mathrm{i} t} = R (\cos t + \mathrm{i} \sin t) \quad (- \frac {\pi}{2} \leqslant t \leqslant \frac {\pi}{2})
$$

(见图 1-7)

(2) 点 $z_{0}$ 的邻域

满足 $|z - z_0| < \varepsilon$ 的所有的点的集合 $\{z; |z - z_0| < \varepsilon\}$ 称为 $z_0$ 的 $\varepsilon$ -邻域，记为

$$
D (z _ {0}, \varepsilon) = \{z; | z - z _ {0} | <   \varepsilon \}\tag{1.29}
$$

$D(z_0, \varepsilon) \setminus \{z_0\}$ 称为 $z_0$ 的去心邻域.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/bf617c7ed110c2fcd968cbf37963d257de42f15b3e157b53174524761a7bf943.jpg)



图1-7


(3) 区域

内点：设有集合 $E$ ，对于 $z_0 \in E$ ，存在着包含于 $E$ 内的 $z_0$ 的一个 $\varepsilon-$ 邻域，则称 $z_0$ 为 $E$ 的一个内点.

外点：设集合 $E$ ，对于 $z_0$ ，存在着不包含于 $E$ 内的一个 $\varepsilon-$ 邻域，则称 $z_0$ 为 $E$ 的外点.

边界点：设集合 $E$ 如果 $z_0$ 既不是内点，也不是外点，则称 $z_0$ 是 $E$ 的一个边界点（即 $z_0$ 的任一个 $\varepsilon-$ 邻域中既有 $E$ 内的点，也有不是 $E$ 内的点）.

开集：若点集 E 的点皆为内点，则称 E 为开集.

闭集：一个集合 $E$ 包含了它所有的边界点，则称 $E$ 为闭集.

连通集：如果对于集合 E 内的任意两点都可以用 E 内的一条折线连接起来，则称 E 为连通集.

区域：连通的开集.

闭区域：区域连同它的边界称为闭区域.

有界区域：如果对于区域 $D$ 内的每一点 $z$ ，存在 $R > 0$ ，使得 $|z| \leqslant R$ 成立，则称 $D$ 为有界区域，否则为无界区域。

单连通区域：对于区域 $D$ ，若在 $D$ 内的任意闭曲线的内部仍属于 $D$ ，则称 $D$ 为单连通区域，否则为多连通区域.从直观上讲，单连通区域内部没有洞而多连通区域内部有洞.

对区域 $D$ 的边界曲线 $C$ 的正向作如下规定：当点在边界 $C$ 上运动时，区域 $D$ 始终在它的左边。例如，对于区域 $D = \{z; |z| < 1\}$ ，其边界曲线 $C = \{z; |z| = 1\}$ 的正向为逆时针方向；对于区域 $D = \{z; \operatorname{Im} z > 0\}$ （上半平面），其边界曲线 $C = \{z; \operatorname{Im}(z) = 0\}$ 的正向为正实轴方向。

例 6 指出下列点集所确定的复平面上的图形.

(a) $D_{1} = \{z; - 1\leqslant \operatorname {Im}(z) <   2\}$ 

(b) $D_{2} = \left\{r\mathrm{e}^{\mathrm{i}\theta}; r > 1 \text{与} \frac{\pi}{4} < \theta < \frac{\pi}{3}\right\}$ ; 

$$
(c) D _ {3} = \{z; | z - 2 - i | \leqslant 2 \}.
$$

解 (a) $D_{1} = \{z; - 1\leqslant \operatorname {Im}(z) <   2\}$ 为无界的半开半闭带域（见图1-8(a)).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/ecffdee603c57bff3f8cbd76eceb0f811f3e48d48352931e9f2ec4422087ea76.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/81d13cab50a9e51fa6c646f25221ad4b310d9701d00e33e9a1199dd47ec51119.jpg)



(b)



图1-8


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/f33240565512d76ab7f898858a3dd80cd6ec66d7fd82e40364df2d696cd5ee64.jpg)



(c)


(b) $D_{2} = \left\{z = r\mathrm{e}^{\mathrm{i}\theta};r > 1\text{与}\frac{\pi}{4} <  \theta <  \frac{\pi}{3}\right\}$ 为无界区域.它的边界由 $\left\{r\mathrm{e}^{\mathrm{i}\theta};r = 1\text{与}\frac{\pi}{4}\leqslant \theta \leqslant \frac{\pi}{3}\right\}$ 与 $\left\{r\mathrm{e}^{\mathrm{i}\theta};r > 1\text{且}\theta = \frac{\pi}{4}\right\}$ 与 $\left\{r\mathrm{e}^{\mathrm{i}\theta};r > 1\text{且}\theta = \frac{\pi}{3}\right\}$ 三部分构成(见图1-8(b)).

(c) $D_{3} = \{z; |z - 2 - i| \leqslant 2\}$ 是有界闭区域, $D_{3}$ 亦可写为 $D_{3} = \{z; |z - 2 - i| \leqslant 2\} = \{z; |z - (2 + i)| \leqslant 2\}$ . 所以它是以 $2 + i$ 为中心、半径为 2 的闭圆盘, 边界曲线: $C = \{z; |z - (2 + i)| = 2\}$ , 逆时针方向为曲线的正向(见图 1-8(c)).

## 【思考题及解答】

1. 对于复数 $z_{1}, z_{2}$ , 下述关系式成立吗?

(1) $\operatorname{Re}(z_1 + z_2) = \operatorname{Re}(z_1) + \operatorname{Re}(z_2)$ ; 

(2) $\operatorname{Im}(z_1 + z_2) = \operatorname{Im}(z_1) + \operatorname{Im}(z_2)$ ; 

(3) $|z_{1}+z_{2}|=|z_{1}|+|z_{2}|$ ; 

(4) $\operatorname{Re}(z_1 z_2) = \operatorname{Re}(z_1) \operatorname{Re}(z_2)$ ; 

(5) $\operatorname{Re}(\mathrm{i}z) = -\operatorname{Im}(z)$ ; $\operatorname{Im}(\mathrm{i}z) = \operatorname{Re}(z)$ . 

解 设 $z_{1} = x_{1} + \mathrm{i}y_{1}, z_{2} = x_{2} + \mathrm{i}y_{2}, z = x + \mathrm{i}y.$ 

(1) 成立.

$$
\because z _ {1} + z _ {2} = x _ {1} + \mathrm{i} y _ {1} + x _ {2} + \mathrm{i} y _ {2} = (x _ {1} + x _ {2}) + \mathrm{i} (y _ {1} + y _ {2})
$$

$$
\therefore \mathrm{Re} (z _ {1} + z _ {2}) = x _ {1} + x _ {2} = \mathrm{Re} z _ {1} + \mathrm{Re} z _ {2}
$$

(2) 成立.

$$
\because z _ {1} + z _ {2} = (x _ {1} + x _ {2}) + \mathrm{i} (y _ {1} + y _ {2})
$$

$$
\therefore \operatorname{Im} (z _ {1} + z _ {2}) = y _ {1} + y _ {2} = \operatorname{Im} (z _ {1}) + \operatorname{Im} (z _ {2})
$$

(3) 一般不成立, 除非 $z_{1}, z_{2}$ 在复平面上所表示的向量具有相同的方向, 即 $\overrightarrow{Oz_2} = \lambda \overrightarrow{Oz_1} (\lambda > 0$ 实数).

(4) 一般不成立.

$$
\because z _ {1} z _ {2} = (x _ {1} + \mathrm{i} y _ {1}) (x _ {2} + \mathrm{i} y _ {2}) = x _ {1} x _ {2} - y _ {1} y _ {2} + (x _ {1} y _ {2} + x _ {2} y _ {1}) \mathrm{i}
$$

$$
\therefore \operatorname{Re} (z _ {1} z _ {2}) = x _ {1} x _ {2} - y _ {1} y _ {2}
$$

而 $\operatorname{Re}(z_1)\operatorname{Re}(z_2) = x_1x_2$ ，当 $y_{1}y_{2}\neq 0$ 时， $\operatorname {Re}(z_1z_2)\neq \operatorname {Re}(z_1)\operatorname {Re}(z_2).$ 

(5) 成立.

$$
\because \mathrm{i} z = \mathrm{i} (x + \mathrm{i} y) = - y + \mathrm{i} x
$$

∴ 有 $\mathrm{Re}(\mathrm{i}z) = -y = -\mathrm{Im}(z) \quad \mathrm{Im}(\mathrm{i}z) = x = \mathrm{Re}(z)$ 

2. 对于任意整数 $k, i^{4k}, i^{4k+1}, i^{4k+2}$ 和 $i^{4k+3}$ 的值各是多少？

答 $\mathrm{i}^{4k} = (\mathrm{i}^4)^k = 1;\mathrm{i}^{4k + 1} = \mathrm{i}^{4k}\cdot \mathrm{i} = \mathrm{i};$ 

$$
\mathrm{i} ^ {4 k + 2} = \mathrm{i} ^ {4 k} \cdot \mathrm{i} ^ {2} = - 1; \mathrm{i} ^ {4 k + 3} = \mathrm{i} ^ {4 k} \cdot \mathrm{i} ^ {3} = - \mathrm{i}.
$$

3. 由指数形式表示的复数 $e^{\frac{3}{2}i}, e^{\pi i}, e^{\frac{3}{2}\pi i}, e^{2\pi i}$ 的值各是多少？

答 $\mathrm{e}^{\frac{\pi}{2}\mathrm{i}} = \cos \frac{\pi}{2} +\mathrm{i}\sin \frac{\pi}{2} = \mathrm{i};\mathrm{e}^{\pi \mathrm{i}} = \cos \pi +\mathrm{i}\sin \pi = -1;$ 

$$
e ^ {\frac {3}{2} \pi i} = \cos \frac {3 \pi}{2} + i \sin \frac {3 \pi}{2} = - i; e ^ {2 \pi i} = \cos 2 \pi + i \sin 2 \pi = 1.
$$

4. 验证共轭复数的下列性质：若 $z_{1}, z_{2}$ 为两复数，则有

(1) $\overline{z_1 + z_2} = \overline{z}_1 + \overline{z}_2$ ; 

(2) $\overline{z_1 z_2} = \overline{z}_1 \cdot \overline{z}_2$ ; 

$$
(3) \left(\frac {\overline {{z _ {1}}}}{z _ {2}}\right) = \frac {\overline {{z _ {1}}}}{\overline {{z _ {2}}}} (z _ {2} \neq 0);
$$

(4) $(\overline{z}) = z;$ 

$$
(5) z + \overline {{z}} = 2 \mathrm{Re} (z); \quad z - \overline {{z}} = 2 \mathrm{iIm} (z);
$$

(6) $z = \overline{z}$ 当且仅当 $z$ 是实数；

(7) $z\overline{z} = |z|^2$ ，因此当 $z \neq 0$ 时有 $z^{-1} = \frac{\overline{z}}{|z|^2}$ ，试描述 $z^{-1}$ 的几何意义.

解 设 $z_{1} = x_{1} + \mathrm{i}y_{1}, z_{2} = x_{2} + \mathrm{i}y_{2}, z = x + \mathrm{i}y$ 

(1) $z_{1} + z_{2} = (x_{1} + x_{2}) + \mathrm{i}(y_{1} + y_{2})$ 

$$
\begin{array}{r l} \overline {{z _ {1} + z _ {2}}} & = (x _ {1} + x _ {2}) - \mathrm{i} (y _ {1} + y _ {2}) = (x _ {1} - \mathrm{i} y _ {1}) + (x _ {2} - \mathrm{i} y _ {2}) \\ & = \overline {{z}} _ {1} + \overline {{z}} _ {2}; \end{array}
$$

$$
\begin{array}{r l} z _ {1} z _ {2} & = (x _ {1} x _ {2} - y _ {1} y _ {2}) + (x _ {1} y _ {2} + x _ {2} y _ {1}) \mathrm{i} \\ \overline {{z _ {1} z _ {2}}} & = (x _ {1} x _ {2} - y _ {1} y _ {2}) - (x _ {1} y _ {2} + x _ {2} y _ {1}) \mathrm{i} \\ & = (x _ {1} - \mathrm{i} y _ {1}) (x _ {2} - \mathrm{i} y _ {2}) = \overline {{z}} _ {1} \cdot \overline {{z}} _ {2}; \end{array}
$$

$$
\begin{array}{r l} \frac {z _ {1}}{z _ {2}} & = \frac {x _ {1} + \mathrm{i} y _ {1}}{x _ {2} + \mathrm{i} y _ {2}} = \frac {1}{x _ {2} ^ {2} + y _ {2} ^ {2}} [ (x _ {1} + \mathrm{i} y _ {1}) (x _ {2} - \mathrm{i} y _ {2}) ] (z _ {2} \neq 0) \\ & = \frac {1}{x _ {2} ^ {2} + y _ {2} ^ {2}} [ (x _ {1} x _ {2} + y _ {1} y _ {2}) + \mathrm{i} (y _ {1} x _ {2} - x _ {1} y _ {2}) ] \end{array} \tag {3}
$$

$$
\begin{array}{r l} \therefore & \left(\frac {\overline {{z _ {1}}}}{z _ {2}}\right) = \frac {1}{x _ {2} ^ {2} + y _ {2} ^ {2}} [ (x _ {1} x _ {2} + y _ {1} y _ {2}) - \mathrm{i} (y _ {1} x _ {2} - x _ {1} y _ {2}) ] \\ & = \frac {(x _ {1} - \mathrm{i} y _ {1}) (x _ {2} + \mathrm{i} y _ {2})}{x _ {2} ^ {2} + y _ {2} ^ {2}} = \frac {x _ {1} - \mathrm{i} y _ {1}}{x _ {2} - \mathrm{i} y _ {2}} = \frac {\overline {{z}} _ {1}}{\overline {{z}} _ {2}}; \end{array}
$$

(4) $\overline{(\overline{z})} = \overline{(x - \mathrm{i}y)} = x + \mathrm{i}y = z;$ 

(5) $z + \overline{z} = (x + \mathrm{i}y) + (x - \mathrm{i}y) = 2x = 2\mathrm{Re}(z)$ ; 

(6) $z = \overline{z} \Leftrightarrow x + \mathrm{i}y = x - \mathrm{i}y \Leftrightarrow 2\mathrm{i}y = 0 \Leftrightarrow y = 0$ ，即 $z$ 为实数；

(7) 设 $z = r\mathrm{e}^{\mathrm{i}\theta}$ , 其中 $r = |z| \neq 0, \theta = \operatorname{Arg} z$ ,

$$
\overline {{{z}}} = r \mathrm{e} ^ {- \mathrm{i} \theta}, z \overline {{{z}}} = r ^ {2} = | z | ^ {2}
$$

令

$$
w = z ^ {- 1} = \frac {1}{z} = \frac {\bar {z}}{z \bar {z}} = \frac {\bar {z}}{| z | ^ {2}} = \frac {1}{r} e ^ {- i \theta}
$$

它说明了 $|z^{-1}| = \left|\frac{1}{z}\right| = \frac{1}{r},\mathrm{Arg}(z^{-1}) = -\theta .$ 

注：关于映射 $w = \frac{1}{z}$ ，详见本书207页内容，映射 $w = \frac{1}{z}$ 称为倒置映射或倒数映射，它可看成是 $\zeta = \frac{z}{|z|^2}$ 与 $w = \bar{\zeta}$ 两个映射的复合映射（如图1-9所示）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/ee1b65a40db7356aecad956615b5ff1ec212bfff6f6a0aec9c6583b42c645211.jpg)



图1-9 倒置映射


5. 试将复平面上的上半平面和第一象限用复数的点集表示.

解 上半平面： $\{z = r\mathrm{e}^{\mathrm{i}\theta};r > 0$ 且 $0 <   \theta <  \pi \}$ ，或

$$
\{z = x + \mathrm{i} y; y > 0 \} = \{z; \operatorname{Im} (z) > 0 \}
$$

第一象限： $\{z = r\mathrm{e}^{\mathrm{i}\theta};r > 0$ 且 $0 <   \theta <  \frac{\pi}{2}\}$ ，或

$\{z = x + \mathrm{i}y; x > 0 \text{且} y > 0\} = \{z; \operatorname{Re}(z) > 0 \text{且} \operatorname{Im}(z) > 0\}$ 

6. 试将复平面上以 $z_0 = 8 + 5\mathrm{i}$ 为中心、半径为3的圆周曲线用复数的点集表示.

解 以 $z_0 = 8 + 5\mathrm{i}$ 为中心、半径为3的圆周曲线为

$$
\{z; \mid z - (8 + 5 \mathrm{i}) \mid = 3 \}
$$

或

$$
\{z = x + \mathrm{i} y; (x - 8) ^ {2} + (y - 5) ^ {2} = 9 \}
$$

## 【习题及解答】

1. 用 $a + \mathrm{i}b$ 的形式表示下列复数.

(1) $\frac{1 + \mathrm{i}}{1 - \mathrm{i}}$ ; (2) $(1 + \mathrm{i})^3$ ; (3) $\frac{1}{\mathrm{i}} + \frac{3}{1 + \mathrm{i}}$ ; (4) $(2 + 3\mathrm{i})(4 + \mathrm{i})$ . 

解 (1) $\frac{1 + \mathrm{i}}{1 - \mathrm{i}} = \frac{(1 + \mathrm{i})^2}{2} = \mathrm{i};$ 

(2) $(1 + \mathrm{i})^3 = (1 + \mathrm{i})^2 (1 + \mathrm{i}) = 2\mathrm{i}(1 + \mathrm{i}) = -2(1 - \mathrm{i})$ 

(3) $\frac{1}{i} + \frac{3}{1 + i} = -i + \frac{3(1 - i)}{2} = \frac{3}{2} - \frac{5}{2}i;$ 

(4) $(2 + 3\mathrm{i})(4 + \mathrm{i}) = 8 - 3 + 14\mathrm{i} = 5 + 14\mathrm{i}$ . 

2. 求出下列复数的实部与虚部(其中 $z = x + iy$ ).
(1) $\frac{1}{z}$ ; (2) $\frac{z+1}{3z+2}$ ; (3) $z^{3}$ .

解 (1) $\frac{1}{z} = \frac{1}{x + iy} = \frac{x - iy}{x^2 + y^2}$ 

$\therefore \operatorname{Re}\left(\frac{1}{z}\right) = \frac{x}{x^2 + y^2}, \operatorname{Im}\left(\frac{1}{z}\right) = \frac{-y}{x^2 + y^2}.$ 

$$
\begin{array}{r l} \frac {z + 1}{3 z + 2} & = \frac {x + \mathrm{i} y + 1}{3 (x + \mathrm{i} y) + 2} = \frac {(x + 1) + \mathrm{i} y}{(3 x + 2) + \mathrm{i} 3 y} \\ & = \frac {[ (x + 1) + \mathrm{i} y ] [ (3 x + 2) - \mathrm{i} 3 y ]}{(3 x + 2) ^ {2} + (3 y) ^ {2}} \\ & = \frac {1}{(3 x + 2) ^ {2} + (3 y) ^ {2}} [ (3 x ^ {2} + 5 x + 2 + 3 y ^ {2}) - \mathrm{i} y ] \end{array} \tag {2}
$$

$\therefore \operatorname{Re}\left(\frac{z + 1}{3z + 2}\right) = \frac{3x^2 + 5x + 2 + 3y^2}{(3x + 2)^2 + (3y)^2}, \operatorname{Im}\left(\frac{z + 1}{3z + 2}\right) = \frac{-y}{(3x + 2)^2 + (3y)^2}.$ (3) $z^3 = (x + \mathrm{i}y)^3 = x^3 + 3x^2(\mathrm{i}y) + 3x(\mathrm{i}y)^2 + (\mathrm{i}y)^3$ $= x^3 - 3xy^2 + \mathrm{i}(3x^2y - y^3),$ $\operatorname{Re}(z^3) = x^3 - 3xy^2, \operatorname{Im}(z^3) = 3x^2y - y^3.$ 

3. 将下列复数表示为指数形式(或三角形式).

(1) $-1 + \sqrt{3}\mathrm{i};$ (2) i; 

(3) $(1 + \cos \theta) + \mathrm{i}\sin \theta (0\leqslant \theta \leqslant \pi)$ ; (4) -1. 

解 (1) $z = -1 + \sqrt{3}\mathrm{i}, |z| = \sqrt{(-1)^2 + (\sqrt{3})^2} = 2,$ 

由(1.12)式， $\arg z = \arg (-1 + \sqrt{3}\mathrm{i}) = \arctan \frac{\sqrt{3}}{-1} +\pi$ $= -\arctan \sqrt{3} +\pi = -\frac{\pi}{3} +\pi = \frac{2\pi}{3},$ 

$\therefore -1 + \sqrt{3}\mathrm{i} = 2\mathrm{e}^{\frac{2}{3}\pi \mathrm{i}}$ 或 $-1 + \sqrt{3}\mathrm{i} = 2\left(\cos \frac{2\pi}{3} +\mathrm{i}\sin \frac{2\pi}{3}\right).$ 

(2) $|i|=1,\arg i=\frac{\pi}{2},$ 

∴ $i = e^{\frac{\pi}{2}i}$ 或 $i = \cos \frac{\pi}{2} + i \sin \frac{\pi}{2}.$ 

(3) $|(1+\cos\theta)+\mathrm{i}\sin\theta|=\sqrt{(1+\cos\theta)^{2}+\sin^{2}\theta}=\sqrt{2(1+\cos\theta)}$ $=2\sqrt{\cos^{2}\frac{\theta}{2}}=2\cos\frac{\theta}{2}(0\leqslant\theta\leqslant\pi),$ 

$$
\begin{array}{r l} \arg [ (1 + \cos \theta) + i \sin \theta ] & = \arctan \frac {\sin \theta}{1 + \cos \theta} = \arctan \frac {2 \sin \frac {\theta}{2} \cos \frac {\theta}{2}}{2 \cos^ {2} \frac {\theta}{2}} \\ & = \arctan \left(\tan \frac {\theta}{2}\right) = \frac {\theta}{2} (0 \leqslant \theta \leqslant \pi), \end{array}
$$

$$
\therefore (1 + \cos \theta) + i \sin \theta = 2 \cos \frac {\theta}{2} \cdot e ^ {\frac {\theta}{2} i}.
$$

或 $(1 + \cos \theta) + \mathrm{i}\sin \theta = 2\cos \frac{\theta}{2}\left(\cos \frac{\theta}{2} +\mathrm{i}\sin \frac{\theta}{2}\right).$ 

(4) $\{-1\}=1,\arg(-1)=\pi,$ ∴ $-1 = e^{x^i}$ 或 $-1 = \cos\pi + i\sin\pi.$ 

4. 设 $z_{1} = \frac{1 + \mathrm{i}}{\sqrt{2}}, z_{2} = \sqrt{3} -\mathrm{i}$ ，试用指数形式表示复数 $z_{1}z_{2}$ 与 $\frac{z_1}{z_2}$ 

解 $|z_1| = \left|\frac{1 + i}{\sqrt{2}}\right| = \frac{1}{\sqrt{2}} |1 + i| = 1, \arg z_1 = \arg \left(\frac{1 + i}{\sqrt{2}}\right) = \frac{\pi}{4},$ 

$$
\therefore z _ {1} = \frac {1 + i}{\sqrt {2}} = e ^ {\frac {\pi}{4} i},
$$

$$
\mid z _ {2} \mid = \mid \sqrt {3} - i \mid = \sqrt {(\sqrt {3}) ^ {2} + (- 1) ^ {2}} = 2.
$$

$$
\arg z _ {2} = \arg (\sqrt {3} - i) = \arctan \frac {- 1}{\sqrt {3}} = - \arctan \frac {1}{\sqrt {3}} = - \frac {\pi}{6},
$$

$$
z _ {2} = \sqrt {3} - i = 2 e ^ {- \frac {\pi}{6} i},
$$

$$
\therefore z _ {1} z _ {2} = \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}} \cdot 2 \mathrm{e} ^ {- \frac {\pi}{6} \mathrm{i}} = 2 \mathrm{e} ^ {\frac {\pi}{1 2} \mathrm{i}}, \quad \frac {z _ {1}}{z _ {2}} = \frac {\mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}}}{2 \mathrm{e} ^ {- \frac {\pi}{6} \mathrm{i}}} = \frac {1}{2} \mathrm{e} ^ {\frac {5}{1 2} \mathrm{xi}}.
$$

5. 求下列各式的值.

(1) $\sqrt[3]{i}$ ; (2) $(\sqrt{3} - i)^5$ ; (3) $\sqrt{1 + i}$ . 

解 (1) $\because i = e^{\frac{\pi}{2} i}, \therefore \sqrt[3]{i} = e^{\frac{\frac{\pi}{2} + 2k\pi}{3} i} (k = 0, 1, 2)$ .

(2) $\because \sqrt{3} - i = 2e^{-\frac{\pi}{6}i}, \therefore (\sqrt{3} - i)^{5} = (2e^{-\frac{\pi}{6}i})^{5} = 2^{5} \cdot e^{-\frac{5}{6} \pi i}$ . 

$$
\begin{array}{r l} (\sqrt {3} - \mathrm{i}) ^ {5} & = 2 ^ {5} \cdot \left[ \cos \left(- \frac {5}{6} \pi\right) + \mathrm{i} \sin \left(- \frac {5}{6} \pi\right) \right] \\ & = 2 ^ {5} \left(- \frac {\sqrt {3}}{2} - \frac {\mathrm{i}}{2}\right) = - 1 6 (\sqrt {3} + \mathrm{i}). \end{array}
$$

(3) $\because 1 + i = \sqrt{2} e^{\frac{\pi}{4} i}, \therefore \sqrt{1 + i} = \sqrt[4]{2} e^{\frac{\frac{\pi}{4} + 2k\pi}{2} i} (k = 0, 1)$ . 

6. 证明在闭单位圆盘 $D = \{z; |z| \leqslant 1\}$ 上函数 $z^2 + 1$ 的最大模为2.

证 $\because z\in D = \{z;|z|\leqslant 1\} ,\quad \therefore |z^2 +1|\leqslant |z|^2 +1\leqslant 1 + 1 = 2.$ 

7. 利用棣莫佛(de Moivre)公式(1.2.11)，用 $\cos\theta$ 与 $\sin\theta$ 来表示 $\cos3\theta$ .

解 由(1.20)式，

$$
(\cos \theta + \mathrm{i} \sin \theta) ^ {n} = \cos n \theta + \mathrm{i} \sin n \theta ,
$$

当 $n = 3$ 时， $(\cos \theta +\mathrm{i}\sin \theta)^{3} = \cos 3\theta +\mathrm{i}\sin 3\theta .$ 

$$
\begin{array}{r l} (\text {左式}) (\cos \theta + \mathrm{i} \sin \theta) ^ {3} & = \cos^ {3} \theta + 3 \cos^ {2} \theta (\mathrm{i} \sin \theta) + 3 \cos \theta (\mathrm{i} \sin \theta) ^ {2} + (\mathrm{i} \sin \theta) ^ {3} \\ & = \cos^ {3} \theta - 3 \cos \theta \sin^ {2} \theta + \mathrm{i} (3 \cos^ {2} \theta \sin \theta - \sin^ {3} \theta) \\ & = \cos 3 \theta + \mathrm{i} \sin 3 \theta (\text {右式}). \end{array}
$$

等式两边的实部相等，得

$$
\cos 3 \theta = \cos^ {3} \theta - 3 \cos \theta \sin^ {2} \theta .
$$

8. 如果 $a, b \in \mathfrak{C}$ , 证明 $|a - b|^2 + |a + b|^2 = 2(|a|^2 + |b|^2)$ , 并说明其几何意义.

证 由共轭复数的性质(见本章“思考题及解答”第4题)可知

$$
\begin{array}{r l} \mid a - b \mid^ {2} & = (a - b) \overline {{(a - b)}} = (a - b) (\overline {{a}} - \overline {{b}}) = a \overline {{a}} + b \overline {{b}} - (\overline {{a}} b + a \overline {{b}}) \\ & = \mid a \mid^ {2} + \mid b \mid^ {2} - [ \overline {{a}} b + (\overline {{a}} \overline {{b}}) ] = \mid a \mid^ {2} + \mid b \mid^ {2} - 2 \mathrm{Re} (\overline {{a}} b), \end{array}
$$

同理 $|a + b|^2 = |a|^2 + |b|^2 + 2\mathrm{Re}(\overline{ab})$ 

$$
\therefore | a - b | ^ {2} + | a + b | ^ {2} = 2 (| a | ^ {2} + | b | ^ {2}).
$$

如果用向量表示两个复数时, 复数的加(减)法用向量的加(减)法表示. 由右图可见上述等式的几何意义是: 平行四边形对角线的平方和等于两邻边平方和的两倍(见图1-10).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/9feb5d7b5f502c2c2dd961757561fe3124d135b402e5eff206e1a2d89f2ef939.jpg)


9. 设 $P(z) = a_{0} + a_{1}z + a_{2}z^{2} + \cdots + a_{n}z^{n}$ 为实系数多项式，若复数 $z_{0}$ 是方程 $P(z) = 0$ 的一个根，则 $\overline{z_{0}}$ 也是方程的根.

$$
\begin{array}{r l} {\text {图} 1 - 1 0} & {(a - b) ^ {2} + (a + b) ^ {2}} \\ & {= 2 (| a | ^ {2} + | b | ^ {2})} \end{array}
$$

证 因为 $z_0$ 是方程 $P(z) = a_0 + a_1z +$ 

$a_{2}z^{2}+\cdots+a_{n}z^{n}=0$ 的一个根，其中 $a_{k}(k=0,1,2,\cdots,n)$ 为实系数，所以有

$$
P (z _ {0}) = a _ {0} + a _ {1} z _ {0} + a _ {2} z _ {0} ^ {2} + \dots + a _ {n} z _ {0} ^ {n} = 0.
$$

而

$$
\begin{array}{r l} P (\overline {{{z}}} _ {0}) & = a _ {0} + a _ {1} \overline {{{z}}} _ {0} + a _ {2} (\overline {{{z}}} _ {0}) ^ {2} + \dots + a _ {n} (\overline {{{z}}} _ {0}) ^ {n} \\ & = a _ {0} + a _ {1} \overline {{{z}}} _ {0} + a _ {2} \overline {{{z}}} _ {0} ^ {2} + \dots + a _ {n} \overline {{{z}}} _ {0} ^ {\overline {{{n}}}} \\ & = \overline {{{a _ {0} + a _ {1} z _ {0} + a _ {2} z _ {0} ^ {2} + \cdots + a _ {n} z _ {0} ^ {n}}}} = \overline {{{P (z _ {0})}}} = 0, \end{array}
$$

∴ $\overline{z}_{0}$ 亦为 $P(z)=0$ 的根.

10. 解下列方程：

(1) $z^{4}+1=0;$ (2) $(z+i)^{5}=1.$ 

解 (1) $z^4 + 1 = 0, z^4 = -1 = \mathrm{e}^{(2k\pi + \pi)i}$ （ $k = 0, \pm 1, \pm 2, \dots)$ ，

$$
\therefore z _ {k} = \mathrm{e} ^ {\frac {2 k + 1}{4} \pi \mathrm{i}} (k = 0, 1, 2, 3).
$$

(2) $(z+i)^{5}=1=e^{2k\pi i}\quad(k=0,\pm1,\pm2,\cdots),$ 

$$
\therefore z _ {k} + \mathrm{i} = \mathrm{e} ^ {\frac {2 k \pi \mathrm{i}}{5}} (k = 0, 1, 2, 3, 4), \quad z _ {k} = \mathrm{e} ^ {\frac {2 k \pi \mathrm{i}}{5}} - \mathrm{i} (k = 0, 1, 2, 3, 4).
$$

11. 令 $w$ 是 1 的 $n$ 次方根的一个根 $(w \neq 1)$ , 证明

$$
1 + w + w ^ {2} + \dots + w ^ {n - 1} = 0.
$$

证 已知 $w$ 是1的 $n$ 次方根的一个根，所以有

$$
w ^ {n} = 1, 1 + w + w ^ {2} + \dots + w ^ {n - 1} = \frac {1 - w ^ {n}}{1 - w} = 0 (w \neq 1).
$$

12. 如果复数 $z_{1}, z_{2}, z_{3}$ 满足等式 $\frac{z_2 - z_1}{z_3 - z_1} = \frac{z_1 - z_3}{z_2 - z_3}$ , 求证 $|z_2 - z_1| = |z_3 - z_1| = |z_2 - z_3|$ .

证 已知 $z_{1}, z_{2}, z_{3}$ 满足等式

$$
\frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}} = \frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}},\tag{1}
$$

• • 

$$
\left| \frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}} \right| = \left| \frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}} \right|.
$$

即

$$
\mid z _ {3} - z _ {1} \mid^ {2} = \mid z _ {2} - z _ {3} \mid \mid z _ {1} - z _ {2} \mid .\tag{2}
$$

由(1)式两边同时减1,即

$$
\frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}} - 1 = \frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}} - 1,
$$

得

$$
\frac {z _ {2} - \lambda_ {1} - z _ {3} + \lambda_ {1}}{z _ {3} - z _ {1}} = \frac {z _ {1} - \lambda_ {3} - z _ {2} + \lambda_ {3}}{z _ {2} - z _ {3}}.\tag{3}
$$

: 

$$
\left| \frac {z _ {2} - z _ {3}}{z _ {3} - z _ {1}} \right| = \left| \frac {z _ {1} - z _ {2}}{z _ {2} - z _ {3}} \right|.
$$

即

$$
\mid z _ {2} - z _ {3} \mid^ {2} = \mid z _ {1} - z _ {2} \mid \mid z _ {3} - z _ {1} \mid .\tag{4}
$$

(2)、(4)式相除，得 $|z_3 - z_1|^3 = |z_2 - z_3|^3,$ 

即

$$
\mid z _ {3} - z _ {1} \mid = \mid z _ {2} - z _ {3} \mid .\tag{5}
$$

(2)、(4)式相乘，得

$$
\left| z _ {1} - z _ {2} \right| ^ {2} = \left| z _ {2} - z _ {3} \right| \left| z _ {3} - z _ {1} \right|,\tag{6}
$$

由(5)、(6)式知

$$
\mid z _ {1} - z _ {2} \mid = \mid z _ {2} - z _ {3} \mid ,\tag{7}
$$

∴ 由(5)与(7)式得 $\left|z_{2}-z_{1}\right|=\left|z_{3}-z_{1}\right|=\left|z_{2}-z_{3}\right|$ .

[或从证明连结三点 $z_{1}, z_{2}, z_{3}$ 的三角形为等边三角形着手证明.

提示：由(1)知 $\angle z_{2}z_{1}z_{3} = \angle z_{1}z_{3}z_{2}$ ，由(3)知 $\angle z_2z_3z_1 = \angle z_1z_2z_3$ 

$\therefore \angle z_{2}z_{3}z_{1} = \angle z_{1}z_{2}z_{3} = \angle z_{2}z_{1}z_{3}, z_{1}, z_{2}, z_{3}$ 三点构成一个等边三角形.

13. 或者 $|z| = 1$ ，或者 $|w| = 1$ ，证明

$$
\left| \frac {z - w}{1 - \bar {z} w} \right| = 1 (\bar {z} w \neq 1).
$$

证 因为当 $|z| = 1$ 时，有 $z\bar{z} = 1$ 

$$
\therefore \quad \left| \frac {z - w}{1 - \bar {z} w} \right| = \left| \frac {z - w}{z \bar {z} - \bar {z} w} \right| = \left| \frac {z - w}{\bar {z} (z - w)} \right| = \frac {1}{| \bar {z} |} = 1.
$$

同理可证，当 $|w| = 1$ 时，有 $w\overline{w} = 1$ 

$$
\left| \frac {z - w}{1 - \overline {{z}} w} \right| = \left| \frac {z - w}{w   \overline {{w}} - \overline {{z}} w} \right| = \frac {1}{| w |} \frac {| z - w |}{| \overline {{w}} - \overline {{z}} |} = \frac {| z - w |}{| \overline {{z}} - \overline {{w}} |} = 1.
$$

14. 指出下列各式中点 $z$ 所确定的平面图形，并作出草图.

(1) $\arg z = \pi$ ; 

(2) $|z - 1| = |z|$ ; 

$$
\left| \frac {z - 1}{z + 1} \right| <   1; \tag {3}
$$

(4) $1 < |z + i| < 2$ ; 

(5) $\operatorname{Im} z > 1$ 且 $|z| < 2$ ;

(6) $|z| > 2$ 且 $|z - 3| > 1$ ;

(7) $0 < \arg (z - 1) < \frac{\pi}{4}$ 且 $|z - 1| < 2$ ;

(8) $\operatorname{Re} z > \operatorname{Im} z$ . 

解（1） $\{z;\arg z = \pi \}$ 是由原点出发(不包含原点)辐角为 $\pi$ 的半射线(负实轴)(见图1-11).

(2) 令 $z = x + \mathrm{i}y$ 

$$
\begin{array}{r l} \mid z - 1 \mid^ {2} & = \mid x + \mathrm{i} y - 1 \mid^ {2} \\ & = (x - 1) ^ {2} + y ^ {2} \\ & = x ^ {2} - 2 x + 1 + y ^ {2}, \end{array}
$$

$$
\mid z \mid^ {2} = x ^ {2} + y ^ {2},
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/c6dd57d61eb85ba3c4a52ff119c6cac822f7bb6db8f6b2351aabeaef5ec4ba77.jpg)



图1-11 $\{z;\arg z = \pi \}$


$$
\mid z - 1 \mid = \mid z \mid \Leftrightarrow \mid z - 1 \mid^ {2} = \mid z \mid^ {2} \Leftrightarrow
$$

$$
x ^ {2} - 2 x + 1 + y ^ {2} = x ^ {2} + y ^ {2} \Leftrightarrow x = \frac {1}{2},
$$

∴ $\{z; |z-1|=|z|\}$ 表示直线 $\left\{x+iy; x=\frac{1}{2}\right\}$ .

事实上从模的几何意义可知， $\{z; |z - 1| = |z|\}$ 表示一个到点(1,0)的距离与到原点 $O$ 的距离相等的点的集合，所以它是连结原点 $O(0,0)$ 与点(1,0)的线段的中垂线 $x = \frac{1}{2}$ （见图1-12）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/866cbcf3834d358e164eace007c3836794f938562122817de7bb7cf8d67bf662.jpg)



图1-12 $\{z;|z - 1| = |z|\}$


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/0d5f13d0af7bc7b9ee860a13e54f31c5012c02f22e9f08558a42104896319d39.jpg)



图1-13 $\left\{z;\left|\frac{z - 1}{z + 1}\right| <   1\right\}$


(3) $\left\{z; \left|\frac{z - 1}{z + 1}\right| < 1\right\}$ 即为 $\{z; |z - 1| < |z + 1|\}$ ，表示点 $z$ 到 $(-1, 0)$ 的距离大于点 $z$ 到 $(1, 0)$ 的距离的集合，所以是右半平面 $\{z; \operatorname{Re} z > 0\}$ ，如图1-13所示；或满足模的不等式

$$
\left| x + \mathrm{i} y - 1 \right| ^ {2} <   \left| x + \mathrm{i} y + 1 \right| ^ {2} \Leftrightarrow (x - 1) ^ {2} + y ^ {2} <   (x + 1) ^ {2} + y ^ {2} \Leftrightarrow x > 0
$$

表示为右半平面 $\{x+iy; x>0\}$ .

(4) $\{z; 1 < |z + i| < 2\}$ 表示以 -i 为中心、半径在 1 与 2 之间的圆环，如图 1-14 所示；或

$1 < |x + \mathrm{i}y + \mathrm{i}|^{2} < 4 \Leftrightarrow 1 < x^{2} + (y + 1)^{2} < 4,$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/2619a33562e51f92bd2ad92c86a021620c69282bd3d19b60eb8d6eb7b7686df3.jpg)


∴ 是圆环 $\{x + iy; 1 < (x - 0)^{2} + (y + 1)^{2} < 2^{2}\}$ .

图1-14 $\{1 < |z + i| < 2\}$ 

(5) $\{z; \operatorname{Im} z > 1$ 且 $|z| < 2\}$ 表示以原点 $O$ 为中

心、2为半径的圆内部属于虚部大于1的弓形部分(见图1-15).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/c861abe449278dc29d6fb254ef9ea8f383f9781ed2c652d24cab6ff86f60ac73.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/797282105057acc6e3f79bf024ebbd9a5ba1115b78b9bf0c61afa80cd6a78b6e.jpg)



图1-15 $\{z;\mathrm{Im}z > 1$ 且 $|z| <   2\}$ 图1-16 $\{z;|z| > 2$ 且 $|z - 3| > 1\}$


(6) $\{z; |z| > 2$ 且 $|z - 3| > 1\}$ 表示以原点 $O$ 为中心、2为半径的圆外部与以(3,0)为中心、1为半径的圆外部之交集(见图1-16).

(7) $\left\{z; 0 < \arg (z - 1) < \frac{\pi}{4} \text{且} |z - 1| < 2\right\}$ 表示以(1,0)为中心、2为半径的圆内部与自(1,0)出发辐角的主值为0与 $\frac{\pi}{4}$ 的两半射线所夹的角域的交集（见图1-17）.

(8) $\{z; \operatorname{Re}(z) > \operatorname{Im}(z)\}$ 表示复平面第一、三象限分角线的右下方（见图1-18），或 $z = x + \mathrm{i}y$ ， $\operatorname{Re}(z) > \operatorname{Im}(z) \Leftrightarrow \operatorname{Re}(x + \mathrm{i}y) > \operatorname{Im}(x + \mathrm{i}y) \Leftrightarrow x > y$ 是集合 $\{x + \mathrm{i}y; x > y\}$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/4649d87a2c4477605d7306e7ee503e747bd814a679428427c6eca9c4a320d4b2.jpg)


图1-17 $\left\{z;0 <   \arg (z - 1)\right.$ $<  \frac{\pi}{4}$ 且 $|z - 1| <   2\bigg\}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/dab6f18071af44d4173faab9cce21980f211a566980e09c63580b11c5255e36a.jpg)



图1-18 $\{z;\operatorname {Re}(z) > \operatorname {Im}(z)\}$


## 第二章 解析函数

## 【基本要求】

(1) 理解复变函数(包括反函数与复合函数)的概念, 了解复变函数的单射、满射、双射的对应关系.

(2) 了解极限的 $\varepsilon - \delta$ 定义与函数连续的意义, 了解函数 $w = f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在一点 $(x_0, y_0)$ 处极限存在或连续的一些等价性定理, 掌握自变量增量与函数增量的表示方法; 从而理解函数连续的本质.

（3）了解复变函数在一点处极限存在、连续、可导及解析的联系与区别，从而加深对解析函数的理解.

(4) 知道一个函数 $w = f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在一点 $(x, y)$ 处（或在一个区域内）可导的有效验证方法，即函数 $f(z)$ 在点 $(x, y)$ 处可导的充要条件是其实部 $u(x, y)$ 与虚部 $v(x, y)$ 在 $(x, y)$ 处可微，且满足柯西-黎曼条件.

(5) 了解解析函数与调和函数的关系,会从已知解析函数的实部(或虚部)求该解析函数.

(6) 理解各基本初等函数的定义, 了解其性质及映射关系, 会进行基本初等函数的简单数值运算.

## 【基本概念】

## 1. 复变函数的概念

定义2.1 设 $D$ 是复变数 $z$ 的一个集合, 对于 $D$ 中的每一个值 $z$ , 按照一定的规律, 有一个或多个复数 $w$ 的值与之对应, 则称 $w$ 为定义在 $D$ 上的复变函数, 记作

$$
w = f (z)
$$

$D$ 称为 $f$ 的定义域, $G = \{w; w = f(z), z \in D\}$ 称为 $f$ 的值域. 设 $z = x + \mathrm{i}y$ , 函数 $w$ 记为 $w = u + \mathrm{i}v$ , 其中 $u, v$ 是 $w$ 的实部与虚部. 它们是实变量 $x, y$ 的实二元函数 $u = u(x, y)$ 与 $v = v(x, y)$ , 因此, 复变函数

$$
f (z) = f (x + \mathrm{i} y) = u (x, y) + \mathrm{i} v (x, y)\tag{2.1}
$$

描述了从 $Z$ 平面定义域 $D$ 到 $\pmb{W}$ 平面上值域 $G$ 的一个映射.

例1 验证函数 $w = f(z) = \mathrm{i}z$ 将 $Z$ 平面上直线 $y = x + 1$ 映射到 $W$ 平面上的直线 $v = -u - 1$ .

解设

$$
z = x + \mathrm{i} y, w = u + \mathrm{i} v, u + \mathrm{i} v = \mathrm{i} (x + \mathrm{i} y) = - y + \mathrm{i} x
$$

所以有

$$
u = - y, v = x \quad \text {即} \quad x = v, y = - u
$$

代入方程 $y = x + 1$ 中得 $-u = v + 1$ ，即 $v = -u - 1$ ，所以 $w = \mathrm{i}z$ 将 $Z$ 平面上直线 $\{x + \mathrm{i}y; y = x + 1\}$ 映射到 $W$ 平面的直线 $\{u + \mathrm{i}v; v = -u - 1\}$ .

如果将 $z$ 写成指数形式 $z = r\mathrm{e}^{\mathrm{i}\theta}$ ，则函数 $w = f(re^{\mathrm{i}\theta})$ 又可表示为

$$
\begin{array}{r l} w & = f (r \mathrm{e} ^ {\mathrm{i} \theta}) = u (r \cos \theta , r \sin \theta) + \mathrm{i} v (r \cos \theta , r \sin \theta) \\ & = P (r, \theta) + \mathrm{i} \theta (r, \theta) \end{array}\tag{2.2}
$$

定义2.2 设 $f$ 是区域 $D$ 到值域 $G$ 的单值函数，

(1) 如果对于任意 $z_{1}, z_{2} \in D$ 且 $z_{1} \neq z_{2}$ ，有 $f(z_{1}) \neq f(z_{2})$ ，则称 f 是一对一的映射，或称单射.

(2) 如果 $f(D)=G$ ，则称 f 为从 D 到 G 的满射.

(3) 如果 f 既是 D 到 G 的单射又是满射, 则称 f 为 D 到 G 的双向映射, 或双射, 它是一个一一对应的映射.

(4) 如果 f 是 D 到 G 的双射, 对于每个 $w \in G$ , 只有一个 $z \in D$ 使 $w = f(z)$ , 则存在着反函数 $z = f^{-1}(w)$ 将 G 映射到 D, 即 $f^{-1}: G \to D$ .

(5) 如果 $\zeta = g(z)$ 是 $D$ 到 $D_{1}$ 的双射, $w = f(\zeta)$ 是 $D_{1}$ 到 $G$ 的双射, 则复合函数 $w = f[g(z)]$ 是 $D$ 到 $G$ 的双射.

## 2. 极限与连续

定义2.3 设 $w = f(z)$ 在 $\{z; 0 < |z - z_0| < \rho\}$ 中有定义， $A$ 为已知复常数。如果对于预先给定的 $\varepsilon > 0$ ，存在着 $\delta > 0 (\delta \leqslant \rho)$ ，使得当 $z \in \{z; 0 < |z - z_0| < \delta\}$ 时 $|f(z) - A| < \varepsilon$ 成立，则称当 $z \to z_0$ 时 $f(z)$ 的极限存在，且等于 $A$ ，记为

$$
\lim _ {z \rightarrow z _ {0}} f (z) = A = u _ {0} + \mathrm{i} v _ {0}\tag{2.3}
$$

其中 $u_{0} = \mathrm{Re}(A)$ , $v_{0} = \mathrm{Im}(A)$ .

定理2.1 设 $w = f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在 $\{z; 0 < |z - z_0| < \rho\}$ 中有定义，则

$$
\lim _ {z \rightarrow z _ {0}} f (z) = w _ {0} = u _ {0} + \mathrm{i} v _ {0}
$$

当且仅当

$$
\lim _ {(x, y) \to (x _ {0}, y _ {0})} u (x, y) = u _ {0}   \text {与}   \lim _ {(x, y) \to (x _ {0}, y _ {0})} v (x, y) = v _ {0}\tag{2.4}
$$

定理2.2 极限 $\lim_{z\to z_0}f(z) = A$ 存在的充要条件是 $f(z)$ 可表示为

$$
f (z) = A + \alpha (z), \quad \text {其中} \lim _ {z \to z _ {0}} \alpha (z) = 0
$$

定理2.3 设 $\lim_{z\to z_0}f(z) = A$ 与 $\lim_{z\to z_0}g(z) = B$ ，则

(1) $\lim_{z\to z_0}[k_1f(z) + k_2g(z)] = k_1A + k_2B$ ，其中 $k_{1}, k_{2}$ 为复常数.

(2) $\lim_{z\to z_0}[f(z)\cdot g(z)] = AB.$ 

(3) 当 $B \neq 0$ 时, $\lim_{z \to z_0} \frac{f(z)}{g(z)} = \frac{A}{B}$ .

定义2.4 如果 $f(z)$ 在 $z_0$ 点的一个邻域内有定义， $\lim_{z \to z_0} f(z)$ 存在且等于 $f(z)$ 在 $z_0$ 点的值，即

$$
\lim _ {z \rightarrow z _ {0}} f (z) = f \left(z _ {0}\right)\tag{2.5}
$$

则称函数 $f(z)$ 在 $z_0$ 点连续.

定理2.4 设 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在 $z_0$ 点的某个邻域内有定义，则 $f(z)$ 在 $z_0 = x_0 + \mathrm{i}y_0$ 连续的充要条件是 $u(x, y)$ 与 $v(x, y)$ 在 $(x_0, y_0)$ 处连续（由定理2.1可证）.

定理2.5 设函数 $f(z)$ 与函数 $g(z)$ 在点 $z_0$ 处连续，则

(1) $f(z)\pm g(z)$ 

(2) $f(z)g(z)$ ; 

(3) $\frac{f(z)}{g(z)} (g(z_0) \neq 0)$ ; 

(4) $f[g(z)]$ (当 $f(z)$ 在点 $g(z_0)$ 的一个邻域中连续)在 $z_0$ 点是连续的.

## 3. 解析函数

定义2.5 设函数 $f(z)$ 在 $z_0$ 的某个邻域 $D(z_0, \delta)$ 中有定义，对于 $z \in D(z_0, \delta) \setminus \{z_0\}$ ，如果 $\frac{f(z) - f(z_0)}{z - z_0}$ 当 $z \to z_0$ 时极限存在，则称函数 $f(z)$ 在 $z_0$ 点可导，称此极限是 $f(z)$ 在 $z_0$ 点的导数，记为 $f'(z_0)$ 或 $\left.\frac{\mathrm{d}w}{\mathrm{d}z}\right|_{z = z_0}, \left.\frac{\mathrm{d}f(z)}{\mathrm{d}z}\right|_{z = z_0}$ ，即

$$
f ^ {\prime} (z _ {0}) = \lim _ {z \rightarrow z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}}\tag{2.6}
$$

令 $w = f(z), w_0 = f(z_0), \Delta w = w - w_0 = f(z) - f(z_0)$ 

$\Delta z = z - z_0$ ，当 $z\to z_0$ 时， $\Delta z\rightarrow 0$ 

此时(2.6)式可改写为

$$
f ^ {\prime} (z _ {0}) = \lim _ {\Delta z \rightarrow 0} \frac {\Delta w}{\Delta z}\tag{2.7}
$$

由定理2.2知 $\frac{\Delta w}{\Delta z} = f'(z_0) + \alpha (\Delta z)$ ，其中 $\lim_{\Delta z \to 0} \alpha (\Delta z) = 0$ ，所以有

$$
\begin{array}{l} {\Delta w = f ^ {\prime} (z _ {0}) \bullet \Delta z + \alpha (\Delta z) \bullet \Delta z} \\ {\lim _ {\Delta z \to 0} \Delta w = \lim _ {z \to z _ {0}} [ f (z) - f (z _ {0}) ] = 0} \end{array}
$$

这说明函数在一点处导数存在则必连续,反之未必成立,请读者自己举例.

复变函数的导数运算法则与微积分学中实函数的导数运算法则相类似,此处只用定理叙述而不再作证明.

定理2.6 设函数 $f(z)$ 与 $g(z)$ 在 $z_0$ 点可导，则

(1) $\left[cf(z)\right]'=cf'(z)$ ，c为复常数；

(2) $[f(z)\pm g(z)]' = f'(z)\pm g'(z);$ 

(3) $[f(z)g(z)]' = f'(z)g(z) + f(z)g'(z)$ ; 

(4) $\left[\frac{f(z)}{g(z)}\right]' = \frac{g(z)f'(z) - f(z)g'(z)}{\left[g(z)\right]^2} \quad (g(z) \neq 0)$ ; 

(5) $\{f[g(z)]\}' = f'[g(z)] \cdot g'(z)$ ( $g(z)$ 在 $z_0$ 点可导, $f(\zeta)$ 在 $g(z_0)$ 可导);

(6) $\left(\frac{1}{z^n}\right)' = -\frac{n}{z^{n+1}}$ ( $z \neq 0, n$ 为正整数);

(7) $\{[f(z)]^n\}' = n[f(z)]^{n-1} \cdot f'(z)$ ( $n$ 为正整数).

还可以证明复 n 次多项式 $P(z)=a_{0}+a_{1}z+\cdots+a_{n}z^{n}$ 在整个复平面上可导. 其中 $a_{k}(k=0,1,\cdots,n)$ 是复常数, n 为正整数.

定义2.6 如果存在着 $z_0$ 的某个邻域，在该邻域中的每个点 $z$ 处，函数 $f(z)$ 的导数存在，则称函数 $f(z)$ 在 $z_0$ 点解析；如果 $f(z)$ 在整个复平面 $\mathfrak{C}$ 上解析，则称 $f(z)$ 为整函数或全纯函数。使函数 $f(z)$ 不解析的点，称为解析函数的奇点（或简称奇点）。

由导数的定义出发去具体讨论一个复变函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 的解析性，是比较困难的，此处我们设法将其转化为对复变函数的实部 $u(x, y)$ 与虚部 $v(x, y)$ 的可微性及它们的一阶偏导数所满足的条件来讨论，这就是下面的定理.

定理2.7 设 $D$ 是函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 的定义域， $z = x + \mathrm{i}y$ 是 $D$ 内一点，则 $f(z)$ 在点 $z$ 可导的充分必要条件是 $u(x, y)$ 和 $v(x, y)$ 在点 $(x, y)$ 处可微，且满足柯西-黎曼(Cauchy-Riemann)方程

$$
\left\{ \begin{array}{l} \frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} \\ \frac {\partial v}{\partial x} = - \frac {\partial u}{\partial y} \end{array} \right.\tag{2.8}
$$

(2.9) 

此时

$$
f ^ {\prime} (z) = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} \text {或} f ^ {\prime} (z) = \frac {\partial v}{\partial y} - \mathrm{i} \frac {\partial u}{\partial y}\tag{2.10}
$$

(证明见参考书目[1]定理2.3.1)

定理2.8 函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在区域 $D$ 内解析的充分必要条件是 $u(x, y)$ 和 $v(x, y)$ 在区域 $D$ 内可微，且满足柯西-黎曼条件（简称C-R条件）.

例1 讨论函数 $f(z) = x^{3} + 3xy^{2} + \mathrm{i}(y^{3} + 3x^{2}y)$ 的可导性.

解 $f(z) = x^{3} + 3xy^{2} + \mathrm{i}(y^{3} + 3x^{2}y)$ 

$$
u (x, y) = x ^ {3} + 3 x y ^ {2}, v (x, y) = y ^ {3} + 3 x ^ {2} y
$$

$$
u _ {x} = 3 x ^ {2} + 3 y ^ {2}, u _ {y} = 6 x y
$$

$$
v _ {y} = 3 y ^ {2} + 3 x ^ {2}, v _ {x} = 6 x y
$$

可见 $u_{x}, u_{y}, v_{x}$ 与 $v_{y}$ 都是连续的.

对于所有的 $(x, y)$ , 显然有 $u_x = v_y$ , 但若要 $u_y = -v_x$ 成立当且仅当 $6xy = -6xy$ 即 $12xy = 0$ , 因此C-R条件只有当 $x = 0$ 或 $y = 0$ 时才能成立. 由定理2.7知函数 $f(z)$ 只在坐标轴 $x = 0$ 或 $y = 0$ 上时是可导的, 由定义2.6知函数 $f(z)$ 在 $\mathfrak{C}$ 上处处不解析.

例2 找出常数 $a$ 与 $b$ , 使函数 $f(z) = (2x - y) + \mathrm{i}(ax + by)$ 对所有 $z$ 是可导的.

解 $f(z) = (2x - y) + \mathrm{i}(ax + by)$ 

$$
u (x, y) = 2 x - y, v (x, y) = a x + b y
$$

由 C-R 条件，

$$
\frac {\partial u}{\partial x} = 2 = \frac {\partial v}{\partial y} = b,
$$

$$
\frac {\partial u}{\partial y} = - 1 = - \frac {\partial v}{\partial x} = - a
$$

所以得

$$
a = 1, b = 2
$$

$$
f (z) = 2 x - y + \mathrm{i} (x + 2 y) = 2 (x + \mathrm{i} y) + \mathrm{i} (x + \mathrm{i} y) = 2 z + \mathrm{i} z
$$

在 $\mathfrak{C}$ 上处处可导，即为整函数.

例3 证明 $f(z) = |z|^2$ 只在 $z = 0$ 处可导.

证 设 $z = x + \mathrm{i}y$ ，则 $|z|^2 = x^2 + y^2$ 

$$
f (z) = x ^ {2} + y ^ {2}, u (x, y) = x ^ {2} + y ^ {2} \text {与} v (x, y) = 0
$$

$$
\left\{ \begin{array}{l} \frac {\partial u}{\partial x} = 2 x = \frac {\partial v}{\partial y} = 0 \\ \frac {\partial u}{\partial y} = 2 y = - \frac {\partial v}{\partial x} = 0 \end{array} \Rightarrow \left\{ \begin{array}{l} x = 0 \\ y = 0 \end{array} \right. \right.
$$

即只在点(0, 0)满足 C-R 条件. 所以 $f(z)$ 除了在 $z = 0$ 处可导外，在全平面 $\mathfrak{C}$ 处处不解析.

## 4. 解析函数与调和函数的关系

设 $U(x, y)$ 是两个实变量 $x$ 与 $y$ 的实值函数，它的二阶偏导数

连续且满足拉普拉斯(Laplace)方程

$$
U _ {x x} + U _ {y y} = 0
$$

则称 $U(x, y)$ 为调和函数.

定理2.9 设 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在区域 $D$ 上解析，如果 $u, v$ 的所有二阶偏导数连续，则 $u$ 与 $v$ 为 $D$ 内的调和函数.

另一方面，如果在区域 $D$ 内给出一个调和函数 $u(x, y)$ ，而且我们能找到一个函数 $v(x, y)$ ，它与 $u(x, y)$ 的一阶偏导数满足C-R条件，则称 $v(x, y)$ 为 $u(x, y)$ 的共轭调和函数。由它们构成的复变函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在 $D$ 内是解析的。如何构造 $v(x, y)$ 由下面定理给出。

定理2.10 设 $u(x, y)$ 是点 $z_0(x_0, y_0)$ 的一个邻域中的调和函数，则存在一个定义在这个邻域中的共轭调和函数 $v(x, y)$ ，使 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在 $z_0$ 点解析.

证 因 $u(x, y)$ 和由 $u(x, y)$ 构造的共轭调和函数 $v(x, y)$ 必须满足 C-R 条件，我们分两步来构造 $v(x, y)$ .

第一步：因为 $v_{y} = u_{x}$ ，所以两边对 $y$ 积分，得

$$
v (x, y) = \int u _ {x} (x, y) \mathrm{d} y + c (x)\tag{2.11}
$$

其中 $c(x)$ 是只与 x 有关的待定函数，它关于 y 的偏导数为零.

第二步：对(2.11)式两边关于 $x$ 求偏导数

$$
- u _ {y} (x, y) = v _ {x} (x, y) = \frac {\partial}{\partial x} \int u _ {x} (x, y) \mathrm{d} y + c ^ {\prime} (x)\tag{2.12}
$$

比较等式(2.12)两边,解出单变量函数 $c'(x)$ 的表达式,然后求其不定积分得出 $c(x)$ 的表达式,再由(2.11)式即得 $v(x,y)$ .

例4 已知函数 $u(x, y) = xy^3 - x^3y$ ，证明它是一个调和函数且求出其共轭调和函数 $v(x, y)$ .

解 $u(x,y) = xy^3 -x^3 y$ 

$$
u _ {x} = y ^ {3} - 3 x ^ {2} y, u _ {x x} = - 6 x y, u _ {x y} = 3 y ^ {2} - 3 x ^ {2}
$$

$$
u _ {y} = 3 x y ^ {2} - x ^ {3}, u _ {y y} = 6 x y, u _ {y x} = 3 y ^ {2} - 3 x ^ {2}
$$

因为 $u$ 是二阶连续可微的，且 $u_{xx} + u_{yy} = -6xy + 6xy = 0$ ，所以 $u(x,y) = xy^3 -x^3 y$ 在全平面调和.设 $v(x,y)$ 为 $u$ 的共轭调和函数.由(2.11)式知

$$
\begin{array}{r l} v (x, y) & = \int u _ {x} \mathrm{d} y + c (x) \\ & = \int (y ^ {3} - 3 x ^ {2} y) \mathrm{d} y + c (x) \\ & = \frac {y ^ {4}}{4} - \frac {3}{2} x ^ {2} y ^ {2} + c (x). \end{array}
$$

由(2.12)式 $-u_{y}=-3xy^{2}+x^{3}=v_{x}(x,y)=-3xy^{2}+c'(x)$ ，
所以

$$
c ^ {\prime} (x) = x ^ {3}, c (x) = \int x ^ {3} \mathrm{d} x = \frac {x ^ {4}}{4} + c
$$

因此 $u(x, y)$ 的共轭调和函数为

$$
v (x, y) = \frac {y ^ {4}}{4} - \frac {3}{2} x ^ {2} y ^ {2} + \frac {x ^ {4}}{4} + c
$$

其中 $c$ 为不定常数.

例5 设 $v$ 是 $u$ 的共轭调和函数, 证明 $h = u^2 - v^2$ 是调和函数.

证 因为 $u, v$ 是调和函数，所以有

$$
u _ {x x} + u _ {y y} = 0, v _ {x x} + v _ {y y} = 0
$$

又因为 v 是 u 的共轭调和函数, 所以满足 C-R 条件, 即

$$
u _ {x} = v _ {y}, u _ {y} = - v _ {x}, \quad \text {所以} \quad u _ {x} ^ {2} = v _ {y} ^ {2}, u _ {y} ^ {2} = v _ {x} ^ {2}
$$

而 $h = u^{2} - v^{2}$ 的二阶偏导数连续，且

$$
h _ {x} = 2 u u _ {x} - 2 v v _ {x}
$$

$$
h _ {x x} = 2 \left[ u _ {x} ^ {2} + u u _ {x x} - v _ {x} ^ {2} - v w _ {x x} \right]
$$

同样有

$$
h _ {y y} = 2 \left[ u _ {y} ^ {2} + u u _ {y y} - v _ {y} ^ {2} - v v _ {y y} \right]
$$

所以

$$
\begin{array}{r l} h _ {x x} + h _ {y y} & = 2 \left[ u _ {x} ^ {2} + u _ {y} ^ {2} + u (u _ {x x} + u _ {y y}) \right. \\ & \left. - (v _ {x} ^ {2} + v _ {y} ^ {2}) - v (v _ {x x} + v _ {y y}) \right] = 0 \end{array}
$$

## 5. 初等解析函数

下面将对复变函数的初等函数作出定义，并且将讨论它们的解析性。复变函数的基本初等函数实际上是微积分中基本初等函数在复域中的推广，因此任何合理的定义应遵循下面两个准则：

（1）当变量 $z$ 是实数时，复初等函数与之对应的实函数定义应是一致的；

(2) 这些新定义的复初等函数的性质当变量是实数的情况下也应该成立.

## (1) 复指数函数

定义2.7 设 $z = x + \mathrm{i}y$ ，则由 $\mathrm{e}^x (\cos y + \mathrm{i}\sin y)$ 定义了复指数函数，记

$$
\exp (z) = \mathrm{e} ^ {x} (\cos y + \mathrm{i} \sin y) \quad \text {或} \quad \mathrm{e} ^ {z} = \mathrm{e} ^ {x} (\cos y + \mathrm{i} \sin y)\tag{2.13}
$$

因为在 $Z$ 平面上有 $(\mathrm{e}^z)' = \mathrm{e}^z$ 所以它是整函数，

$$
\operatorname{Re} \left(\mathrm{e} ^ {x}\right) = \mathrm{e} ^ {x} \cos y, \operatorname{Im} \left(\mathrm{e} ^ {x}\right) = \mathrm{e} ^ {x} \sin y
$$

$$
\left| \mathrm{e} ^ {x} \right| = \mathrm{e} ^ {x} > 0, \operatorname{Arg} \left(\mathrm{e} ^ {x}\right) = y + 2 k \pi (k = 0, \pm 1, \pm 2, \dots)\tag{2.14}
$$

定理2.11 $\mathbf{e}^z$ 为指数函数，则

(1) $e^{z+w}=e^{z}\cdot e^{w}$ 对所有 $z,w\in\mathfrak{C}$ 成立；

$(e^{z})^{n}=e^{nx}$ (n为整数);

(2) $e^{z} \neq 0, z \in C;$ 

(3) $\mathbf{e}^z$ 是周期函数, 其周期为 $2n\pi \mathrm{i}$ ( $n$ 为整数 $n \neq 0$ ), 即有 $\mathrm{e}^{z + 2n\pi \mathrm{i}} = \mathrm{e}^z$ ;

(4) $e^{z}=1$ ，当且仅当 $z=2n\pi i$ （n为整数）时成立.

证略.

例6 证明 $|\mathrm{e}^{-z}| < 1$ 的充要条件是 $\operatorname{Re}(z) > 0$ .

证 设 $z = x + \mathrm{i}y$ 

$$
\left| \mathrm{e} ^ {- z} \right| = \left| \mathrm{e} ^ {- x - \mathrm{i} y} \right| = \mathrm{e} ^ {- x} <   1 \Rightarrow - x <   0 \Rightarrow x > 0
$$

反之，若 $\operatorname{Re}(z) > 0$ ，即 $x > 0$ ，必有 $-x < 0$ ，所以

$\left|e^{-z}\right|=e^{-x}<1$ 成立.

例7 在映射 $w = \mathrm{e}^{\varepsilon}$ 下，水平半直线 $l = \left\{x + \mathrm{i}y; x > 0, y = \frac{\pi}{3}\right\}$ 的象曲线是什么？

解 设 $z = x + \mathrm{i}y$ ， $w = \rho \mathrm{e}^{\mathrm{i}\varphi}$ ，由 $w = \mathrm{e}^{z}$ ， $\rho \mathrm{e}^{\mathrm{i}\varphi} = \mathrm{e}^{x + \mathrm{i}y} = \mathrm{e}^{x} \cdot \mathrm{e}^{\mathrm{i}y}$ . 所以 $\rho = \mathrm{e}^{x}$ ，当 $x > 0$ 时 $\rho > 1$ 

$$
\varphi = y = \frac {\pi}{3}
$$

所以 $l = \left\{x + \mathrm{i}y; x > 0, y = \frac{\pi}{3}\right\}$ 的象曲线为 $L = \left\{\rho \mathrm{e}^{\mathrm{i}\varphi}; \rho > 1 \text{且} \varphi = \frac{\pi}{3}\right\}$ 的半射线（见图2-1）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/8bc82e295d2fd6c264f2b1ba6f0e91ae2e694a0813c1529b64f4de14426fe796.jpg)



图2-1 映射 $w = \mathrm{e}^z$ 将 $l$ 映射到 $L$


(2) 复对数函数

定义2.8 满足方程 $\mathbf{e}^w = z (z \neq 0)$ 的函数 $w = f(z)$ ，称为 $z$ 的对数函数，记

$$
w = \mathrm{Ln} z = \ln | z | + \mathrm{iArg} z = \ln | z | + \mathrm{i} (\arg z + 2 k \pi)
$$

$$
= (\ln | z | + \mathrm{i} \arg z) + \mathrm{i} 2 k \pi (k = 0, \pm 1, \pm 2, \dots)\tag{2.15}
$$

记

$$
\ln z = \ln | z | + \operatorname{iarg} z\tag{2.16}
$$

(2.16)式称为对数函数(2.15)的主支,简称对数主支,它是Z平面上 $\mathfrak{C}\backslash\{0\}$ 到带域 $\{u+iv;u\in\mathbb{R},-\pi<v\leqslant\pi\}$ 的双射.

(2.15)式中,对于某个确定的 k,称之为对数函数的第 k 个分支,是 Z 平面上 $\mathfrak{C}\setminus\{0\}$ 到 W 平面上的带域

$A_{y_{k}}=\{u+\mathrm{i}v;u\in\mathbb{R},(2k-1)\pi<v\leqslant(2k+1)\pi\}(k=0,\pm1,\cdots)$ 的一一映射. 对应 k=0 的那个分支就是对数函数主支.

定理2.12 对数主支 $\ln z = \ln |z| + \mathrm{iarg}z$ 在区域 $\mathfrak{C} \setminus \{x + \mathrm{i}y; y = 0$ 与 $x \leqslant 0\}$ 上解析，且

$$
(\ln z) ^ {\prime} = \frac {1}{z}\tag{2.17}
$$

证略.

例8 证明 $f(z) = \ln (\mathrm{i}z)$ 在区域 $\mathfrak{C} \setminus \{x + \mathrm{i}y; y \geqslant 0 \text{且 } x = 0\}$ 上处处解析，且有 $f'(z) = \frac{1}{z}$ .

证 由定理2.12知 $w = u + \mathrm{i}v$ , $\ln w$ 在 $\mathfrak{C} \setminus \{u + \mathrm{i}v; v = 0$ 与 $u \leqslant 0\}$ 上解析. 令

$$
w = \mathrm{i} z = \mathrm{i} (x + \mathrm{i} y) = - y + \mathrm{i} x = u + \mathrm{i} v
$$

所以有

$$
y = - u, x = v, u \leqslant 0, v = 0 \Rightarrow y \geqslant 0, x = 0.
$$

所以 $\operatorname{Ln}(\mathrm{i}z)$ 在 $\mathfrak{C} \setminus \{x + \mathrm{i}y; y \geqslant 0$ 与 $x = 0\}$ 上解析.

由复合函数求导的链法则，

$$
f ^ {\prime} (z) = \left[ \ln (\mathrm{i} z) \right] ^ {\prime} = \ln^ {\prime} (\mathrm{i} z) \cdot (\mathrm{i} z) ^ {\prime} = \frac {1}{\mathrm{i} z} \cdot \mathrm{i} = \frac {1}{z}.
$$

例9 已知 $\mathrm{Ln}z = 1 - \frac{\pi}{4}\mathrm{i}$ , 求 $z$ 的值.

解 $\mathrm{Ln}z = \ln |z| + \mathrm{i}(\arg z + 2k\pi) = 1 - \frac{\pi}{4}\mathrm{i}.$ 

由实部与实部相等，虚部与虚部相等，得

$$
\ln | z | = 1
$$

所以 $|z| = \mathrm{e}, k = 0, \arg z = -\frac{\pi}{4}$ ，所以有

$$
z = \mathrm{e} \cdot \mathrm{e} ^ {- \frac {\pi}{4} \mathrm{i}} = \frac {\sqrt {2} \mathrm{e}}{2} (1 - \mathrm{i})
$$

## (3) 复幂函数

定义2.9 设 $\mu$ 是一个复数，由

$$
z ^ {\mu} = \exp [ \mu \mathrm{Ln} z ] = e ^ {\mu \mathrm{l}. n z}\tag{2.18}
$$

定义了复幂函数.

该定义是有意义的, 如果 $z$ 与 $\mu$ 是实数 $(z > 0)$ , 等式(2.18)给出了实的幂函数的定义.

因为 $\mathrm{Ln}z$ 是多值的，所以 $z^{\mu}$ 一般来讲也是多值的.由 $f(z) = \mathrm{e}^{\mu \ln z}$ 给出的复幂函数称为 $z^{\mu}$ 的主支，它是由

$$
z ^ {\mu} = \mathrm{e} ^ {\mu \ln z} = \mathrm{e} ^ {\mu [ \ln z + \mathrm{i} 2 k \pi ]} = \mathrm{e} ^ {\mu \ln z} \cdot \mathrm{e} ^ {\mathrm{i} 2 k \pi \mu} (k = 0, \pm 1, \pm 2, \dots)\tag{2.19}
$$

中取 $k = 0$ 的那个分支. 对应于不同的 $k$ , 即得到复幂函数的 $k$ 个不同分支.

从公式(2.19)可见：

(i) 如果 $\mu = n$ (整数), $z = r\mathrm{e}^{\mathrm{i}\theta}$ ,

$$
\begin{array}{r l} z ^ {n} & = \mathrm{e} ^ {n \ln z} = \mathrm{e} ^ {n \ln r + \mathrm{i} n (\theta + 2 k \pi)} \quad (k = 0, \pm 1, \dots) \\ & = r ^ {n} \cdot \mathrm{e} ^ {\mathrm{i} n \theta} = r ^ {n} (\cos n \theta + \mathrm{i} \sin n \theta) \end{array}
$$

它是 $z$ 的单值函数.

(ii) 如果 $\mu = \frac{1}{n}$ ( $n$ 为 $\geqslant 2$ 的整数), $z = r\mathrm{e}^{\mathrm{i}\theta}$ , 则由

$$
z ^ {\frac {1}{n}} = \mathrm{e} ^ {\frac {1}{n} L n z} = \mathrm{e} ^ {\frac {1}{n} \ln r + \frac {\mathrm{i} (\theta + 2 k \pi)}{n}} (k = 0, 1, 2, \dots , n - 1)
$$

$$
= r ^ {\frac {1}{n}} \cdot \left[ \cos \left(\frac {\theta + 2 k \pi}{n}\right) + \mathrm{i} \sin \left(\frac {\theta + 2 k \pi}{n}\right) \right]
$$

得到 n 个不同的根值(为有限多值).

一般, 如果 $\mu$ 为有理数 $\mu = \frac{p}{q}$ (其中 $p, q$ 为正整数, 且没有公共因子), 此时同样有

$$
z ^ {\frac {p}{q}} = r ^ {\frac {p}{q}} \left[ \cos \frac {(\theta + 2 k \pi) p}{q} + \mathrm{i} \sin \frac {(\theta + 2 k \pi) p}{q} \right] (k = 0, 1, 2, \dots , q - 1)
$$

它有 q 个根值.

(iii) $\mu$ 不是有理数时， $z^{\mu}$ 就有无穷多个值.

复幂函数具有如下性质： $(z\neq0$ 时）

(1°) $z^{-\mu} = \frac{1}{z^{\mu}}$ ; 

$(2^{\circ})z^{\mu_{1}}\cdot z^{\mu_{2}}=z^{\mu_{1}+\mu_{2}};$ 

$$
(3 ^ {\circ}) \frac {z ^ {\mu_ {1}}}{z ^ {\mu_ {2}}} = z ^ {\mu_ {1} - \mu_ {2}};
$$

$(4^{\circ})(z^{\mu})^{b} = z^{b\mu}$ ，当 $b$ 为整数时.

如果 $b$ 不是整数而是一个任意复数时，等式 $(4^{\circ})$ 一般不成立. 对此，我们举例来说明.

例如 $(\mathrm{i}^2)^{\mathrm{i}}\neq \mathrm{i}^{2\mathrm{i}}$ ，但 $(\mathrm{i}^{\mathrm{i}})^{2} = \mathrm{i}^{2\mathrm{i}}$ .因为

$$
\left(\mathrm{i} ^ {2}\right) ^ {\mathrm{i}} = (- 1) ^ {\mathrm{i}} = \mathrm{e} ^ {\mathrm{i} \ln (- 1)} = \mathrm{e} ^ {\mathrm{i} [ (2 k + 1) \pi \mathrm{i} ]} = \mathrm{e} ^ {- (2 k + 1) \pi}
$$

其中 $k$ 为整数. 而

$$
\mathrm{i} ^ {2 \mathrm{i}} = \mathrm{e} ^ {2 \mathrm{iLni}} = \mathrm{e} ^ {2 \mathrm{i} \left[ \frac {\pi}{2} + 2 k \pi \right] \mathrm{i}} = \mathrm{e} ^ {- (4 k + 1) \pi}
$$

其中 $k$ 为整数，即当 $b = \mathrm{i}$ 为复数时有

$$
\left(\mathrm{i} ^ {2}\right) ^ {\mathrm{i}} \neq \mathrm{i} ^ {2 \mathrm{i}}
$$

但如果 $(\mathrm{i}^{\mathrm{i}})^{2} = \mathrm{e}^{2\mathrm{Ln}(\mathrm{i}^{\mathrm{i}})} = \mathrm{e}^{2\mathrm{i}\mathrm{L}\cdot \mathrm{n}\mathrm{i}} = \mathrm{e}^{-(4k + 1)\pi} = \mathrm{i}^{2\mathrm{i}}$ ，即当 $b = 2$ 为整数时

$$
(i ^ {i}) ^ {2} = i ^ {2 i}
$$

例10 设 $\alpha$ 是一个实数, 证明 $z^{\alpha}$ 的主支是由等式

$$
z ^ {\alpha} = r ^ {\alpha} \cos \alpha \theta + \mathrm{i} r ^ {\alpha} \sin \alpha \theta (- \pi <   \theta \leqslant \pi)
$$

给出，求 $\frac{\mathrm{d}}{\mathrm{d}z}[z^{\alpha}]$ 

$$
\begin{array}{r l} {\text {解}} & {\text {由定义} \quad z ^ {\alpha} = \mathrm{e} ^ {\alpha \ln z} = \mathrm{e} ^ {\alpha [ \ln r + \mathrm{i} \theta ]} \quad (- \pi <   \theta \leqslant \pi)} \\ & {\qquad \qquad = \mathrm{e} ^ {\ln r ^ {\alpha} + \mathrm{i} \alpha \theta} = r ^ {\alpha} \mathrm{e} ^ {\mathrm{i} \alpha \theta} = r ^ {\alpha} (\cos \alpha \theta + \mathrm{i} \sin \alpha \theta)} \end{array}
$$

$$
\frac {\mathrm{d}}{\mathrm{d} z} \left[ z ^ {\alpha} \right] = \frac {\mathrm{d}}{\mathrm{d} z} \left[ \mathrm{e} ^ {\alpha \ln z} \right] = \mathrm{e} ^ {\alpha \ln z} \cdot (\alpha \ln z) ^ {\prime} = \mathrm{e} ^ {\alpha \ln z} \cdot \alpha \cdot \frac {1}{z} = \alpha z ^ {\alpha - 1}
$$

例11 举例说明 $(z_{1}z_{2})^{\frac{1}{3}}$ 的主支不等于 $(z_{1})^{\frac{1}{3}}$ 与 $(z_{2})^{\frac{1}{3}}$ 的主支之积.

解 设 $z_{1} = \mathrm{i}, z_{2} = -1$ ，则

$$
(z _ {1} z _ {2}) ^ {\frac {1}{3}} = (- \mathrm{i}) ^ {\frac {1}{3}} = \mathrm{e} ^ {\frac {1}{3} (- \frac {\pi}{2} \mathrm{i})} = \mathrm{e} ^ {- \frac {\pi}{6} \mathrm{i}}
$$

$$
(z _ {1}) ^ {\frac {1}{3}} = \mathrm{i} ^ {\frac {1}{3}} = \mathrm{e} ^ {\frac {1}{3} (\frac {\pi}{2} \mathrm{i})} = \mathrm{e} ^ {\frac {\pi}{6} \mathrm{i}}
$$

$$
(z _ {2}) ^ {\frac {1}{3}} = (- 1) ^ {\frac {1}{3}} = \mathrm{e} ^ {\frac {1}{3} (\pi \mathrm{i})} = \mathrm{e} ^ {\frac {\pi}{3} \mathrm{i}}
$$

所以 $(z_{1})^{\frac{1}{3}}\cdot (z_{2})^{\frac{1}{3}} = \mathrm{e}^{\frac{\pi}{6}\mathrm{i} + \frac{\pi}{3}\mathrm{i}} = \mathrm{e}^{\frac{\pi}{2}\mathrm{i}}$ ，显然，

$$
(z _ {1} z _ {2}) ^ {\frac {1}{3}} \neq (z _ {1}) ^ {\frac {1}{3}} \cdot (z _ {2}) ^ {\frac {1}{3}}
$$

(4) 三角函数与双曲函数

定义2.10 定义

$$
\left. \begin{array}{l} {\text {余弦函数} \cos z = \frac {1}{2} (e ^ {i z} + e ^ {- i z})} \\ {\text {正弦函数} \sin z = \frac {1}{2 i} (e ^ {i z} - e ^ {- i z})} \end{array} \right\}\tag{2.20}
$$

设 $z = x + \mathrm{i}y$ ，则

$$
\begin{array}{r l} \cos z & = \cos (x + \mathrm{i} y) = \cos x \cdot \cos \mathrm{i} y - \sin x \sin \mathrm{i} y \\ & = \cos x \frac {\mathrm{e} ^ {\mathrm{i} (\mathrm{i} y)} + \mathrm{e} ^ {- \mathrm{i} (\mathrm{i} y)}}{2} - \sin x \frac {\mathrm{e} ^ {\mathrm{i} (\mathrm{i} y)} - \mathrm{e} ^ {- \mathrm{i} (\mathrm{i} y)}}{2 \mathrm{i}} \end{array}
$$

$$
= \cos x \frac {\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}}{2} - \mathrm{i} \sin x \frac {\mathrm{e} ^ {y} - \mathrm{e} ^ {- y}}{2}
$$

同理有

$$
\sin z = \sin x \frac {\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}}{2} + \mathrm{i} \cos x \frac {\mathrm{e} ^ {y} - \mathrm{e} ^ {- y}}{2}
$$

定义 2.11 定义双曲正弦函数 $\mathrm{sh}z=\frac{1}{2}(\mathrm{e}^{z}-\mathrm{e}^{-z})$ 定义双曲余弦函数 $\mathrm{ch}z=\frac{1}{2}(\mathrm{e}^{z}+\mathrm{e}^{-z})$ 

(2.21) 

所以有

$$
\left. \begin{array}{l} \sin z = \sin x \text {   chy } + \text {   icosx   shy   } \\ \cos z = \cos x \text {   chy } - \text {   isinx   shy   } \end{array} \right\}\tag{2.22}
$$

由于 $\mathbf{e}^{\pm z}$ , $\mathbf{e}^{\pm iz}$ 在 $\mathfrak{C}$ 上解析, 所以 $\sin z$ , $\cos z$ , $\operatorname{sh} z$ 与 $\operatorname{ch} z$ 在全平面 $\mathfrak{C}$ 上解析 (都为整函数), 且有

$$
\left. \begin{array}{l} (\sin z) ^ {\prime} = \cos z, (\cos z) ^ {\prime} = - \sin z \\ (\operatorname{sh} z) ^ {\prime} = \operatorname{ch} z, (\operatorname{ch} z) ^ {\prime} = \operatorname{sh} z \end{array} \right\}\tag{2.23}
$$

由于 $\mathbf{e}^{\pm \mathrm{i}z}$ 是以 $2\pi$ 为周期的函数，所以 $\sin z$ 与 $\cos z$ 也是以 $2\pi$ 为周期的函数. $\mathbf{e}^{\pm z}$ 是以 $2\pi \mathrm{i}$ 为周期的函数，所以 $\operatorname{sh} z$ 与 $\operatorname{ch} z$ 也是以 $2\pi \mathrm{i}$ 为周期的函数.

在实的三角函数中有关和角公式、倍角公式、和差化积与积化和差等等一系列恒等式均可推广到复三角函数中来，此处不再一一列举(见本章思考题及解答第5题).

但 $|\sin z|$ 与 $|\cos z|$ 并不是有界函数，这是因为

$$
\left. \begin{array}{l} | \sin z | ^ {2} = \sin^ {2} x + \mathrm{sh} ^ {2} y \\ | \cos z | ^ {2} = \mathrm{ch} ^ {2} y - \cos^ {2} x \end{array} \right\}\tag{2.24}
$$

(请读者自己验证).

易得有关 $\sin z, \cos z$ 与 shz, chz 之间的另外一些互换公式：

$$
\begin{array}{l} \mathrm{ch} ^ {2} z - \mathrm{sh} ^ {2} z = 1, \mathrm{ch} ^ {2} z + \mathrm{sh} ^ {2} z = \mathrm{ch} 2 z; \\ \cos (\mathrm{i} z) = \mathrm{ch} z, \sin (\mathrm{i} z) = \mathrm{ish} z; \\ \mathrm{sh} (\mathrm{i} z) = \mathrm{isin} z, \mathrm{ch} (\mathrm{i} z) = \cos z. \end{array}
$$

(详见本章思考题及解答第6题题解).

例12 解方程 $\cos z = \mathrm{ch}2$ 

解 由(2.22)式知

$$
\cos z = \cos x \text {   chy   } - \text {   isin   } x \text {   shy   } = \text {   ch2   }
$$

所以

$$
\left\{ \begin{array}{l} \cos x \operatorname{ch} y = \operatorname{ch} 2 \\ \sin x \operatorname{sh} y = 0 \end{array} \right.
$$

由第二个等式可知，或 $x = n\pi$ （ $n$ 为整数）或 $y = 0$ .

如果选择 $y = 0$ ，则由第一个等式可得 $\cos x = \mathrm{ch}2 > 1$ ，显然不成立，舍去 $y = 0$ ，所以有 $x = n\pi$ .又因为对所有 $y$ 有 $\mathrm{ch}y\geqslant 1$ ，所以第一个等式中 $\cos x$ 必须大于零.取 $x = 2k\pi$ （ $k$ 为整数）， $\cos 2k\pi$ · $\mathrm{ch}y = \mathrm{ch}2$ 得 $y = \pm 2$ ，所以此方程的解

$$
z = 2 k \pi \pm 2 \mathrm{i} (k \text {为整数})
$$

例13 证明 $|\mathrm{shy}| \leqslant |\sin z| \leqslant \mathrm{ch}y$ 

证 由(2.24)式

$$
\left| \sin z \right| ^ {2} = \sin^ {2} x + \mathrm{sh} ^ {2} y \geqslant \mathrm{sh} ^ {2} y
$$

$$
\left| \sin z \right| ^ {2} = \mathrm{ch} ^ {2} y - \cos^ {2} x \leqslant \mathrm{ch} ^ {2} y
$$

所以

$$
\mathrm{sh} ^ {2} y \leqslant | \sin z | ^ {2} \leqslant \mathrm{ch} ^ {2} y
$$

$$
\mid \mathrm{shy} \mid \leqslant \mid \sin z \mid \leqslant \mid \mathrm{chy} \mid = \mathrm{chy}
$$

## 【思考题及解答】

1. 复变函数 $w = f(z)$ 在一点处的极限存在、连续、可导和解析的意义是什么？它们之间的关系如何？函数在一点处可导是否必定在该点解析？

答 (1) 函数 $w = f(z)$ 在 $z_0$ 点极限存在的定义.

函数 $w = f(z)$ 在 $z_0$ 点的去心邻域 $D = \{z; 0 < |z - z_0| < \rho\}$ 内有意义（注意：函数可以在 $z_0$ 点没有定义），即如果存在一个确定的复数 $A$ ，对于任意预先给定的 $\varepsilon > 0$ ，找得到正数 $\delta = \delta(\varepsilon) > 0 (0 < \delta \leqslant \rho)$ ，使得当 $0 < |z - z_0| <$ 
$\delta$ 时，有

$$
\mid f (z) - A \mid <   \varepsilon
$$

成立，则称 $A$ 是函数 $w = f(z)$ 当 $z$ 趋向于 $z_0$ 时的极限，记作

$$
\lim_{z\to z_0}f(z)=A
$$

(2) 函数 $w = f(z)$ 在点 $z_{0}$ 处连续的定义.

首先，函数 $w = f(z)$ 必须在 $z_0$ 点有定义（即 $f(z_0)$ 有意义）；其次，函数在 $z_0$ 点的极限是存在的，如果其极限值等于函数在该点的函数值，即

$$
\lim _ {z \rightarrow z _ {0}} f (z) = f (z _ {0})
$$

则称函数 $w = f(z)$ 在点 $z_0$ 处连续.

由上可见，函数在 $z_0$ 点连续，则在该点处极限必存在，反之则不然.

(3) 函数在一点处的导数是由极限形式定义的. 即

$$
f ^ {\prime} (z _ {0}) = \lim _ {z \to z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}}
$$

或

$$
f ^ {\prime} (z _ {0}) = \lim _ {\Delta z \rightarrow 0} \frac {f (z _ {0} + \Delta z) - f (z _ {0})}{\Delta z}
$$

由定理2.2，上式可改写成

$$
f (z) - f \left(z _ {0}\right) = f ^ {\prime} \left(z _ {0}\right) \left(z - z _ {0}\right) + a (z) \left(z - z _ {0}\right)
$$

其中 $\lim_{z\to z_0}\alpha (z) = 0$ ，所以

$$
\lim _ {z \rightarrow z _ {0}} [ f (z) - f (z _ {0}) ] = 0.
$$

可见，一个函数在一点处可导必在该点连续；反之则不然。

(4) 函数在一点处解析的定义.

如果函数 $w = f(z)$ 在点 $z_0$ 的某个邻域内每一点可导，则称函数 $w = f(z)$ 在 $z_0$ 点解析。由此可见，一个函数在一点处解析则必为可导。反之，函数在一点处可导未必在该点解析（见习题二第8题(1))。

2. 区域内的连续函数是否必是有界函数？请举例说明.

答 在一个区域内的连续函数未必是有界函数.

例如函数 $f(z) = \frac{1}{z}$ 在区域 $D = \{z; |z - 1| < 1\}$ 内是连续的，但 $|f(z)|$ 

在 $D$ 内无界.

3. 复变函数 $w = f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在点 $z(x, y)$ 处可导的等价条件是什么？试用极限 $\lim_{\Delta z \to 0} \frac{f(z + \Delta z) - f(z)}{\Delta z}$ 存在与 $\Delta z \to 0$ 的方式无关性来验证 $C - R$ 条件成立.

答 函数 $w = f(z) = u(x, y) + iv(x, y)$ 在点 $z(x, y)$ 处可导的充要条件是 $u(x, y)$ 和 $v(x, y)$ 在点 $z(x, y)$ 处可微，且满足 C-R 条件，

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial v}{\partial x} = - \frac {\partial u}{\partial y}
$$

且

$$
f ^ {\prime} (z) = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} \text {或} f ^ {\prime} (z) = \frac {\partial v}{\partial y} - \mathrm{i} \frac {\partial u}{\partial y}.
$$

设 $w = f(z)$ 在 $z(x, y)$ 可导，由定义可知，极限

$$
f ^ {\prime} (z) = \lim _ {\Delta z \rightarrow 0} \frac {f (z + \Delta z) - f (z)}{\Delta z}
$$

存在(不管 $\Delta z \rightarrow 0$ 的方式如何). 令

$$
\Delta z = \Delta x + \mathrm{i} \Delta y, f (z) = u (x, y) + \mathrm{i} v (x, y)
$$

$$
\begin{array}{r l} f (z + \Delta z) & = u (x + \Delta x, y + \Delta y) + \mathrm{i} v (x + \Delta x, y + \Delta y) \\ f (z + \Delta z) - f (z) & = \Delta u + \mathrm{i} \Delta v \\ & = u (x + \Delta x, y + \Delta y) - u (x, y) \\ & + \mathrm{i} [ v (x + \Delta x, y + \Delta y) - v (x, y) ] \end{array}
$$

$$
\therefore f ^ {\prime} (z) = \lim _ {\Delta x + \mathrm{i} \Delta y \rightarrow 0} \frac {u (x + \Delta x , y + \Delta y) - u (x , y) + \mathrm{i} [ v (x + \Delta x , y + \Delta y) - v (x , y) ]}{\Delta x + \mathrm{i} \Delta y}
$$

由于 $f(z)$ 在 $z$ 点可导，所以其实部 $\pmb{u}$ 与虚部 $\pmb{v}$ 在点 $(x, y)$ 处必可微；极限 $f'(z)$ 存在与 $\Delta z \to 0$ 的方式无关。如果取两条不同路径分别讨论时，其极限值应是相同的。

(i) 取 $\Delta y = 0, \Delta x \to 0$ （即沿着水平方向令 $z \to z_0$ ），此时

$$
f'(z)=\lim_{\Delta x\to0}\frac{u(x+\Delta x,y)-u(x,y)+i[v(x+\Delta x,y)-v(x,y)]}{\Delta x}=u_x+iv_x.\tag{1}
$$

(ii) 取 $\Delta x = 0, \Delta y \to 0$ （即沿着铅直方向令 $z \to z_0$ ），此时

$$
\begin{array}{r l}f ^ {\prime} (z)&= \lim _ {\Delta y \rightarrow 0} \frac {u (x , y + \Delta y) - u (x , y) + \mathrm{i} [ v (x , y + \Delta y) - v (x , y) ]}{\mathrm{i} \Delta y}\\&= \frac {1}{\mathrm{i}} \frac {\partial u}{\partial y} + \frac {\partial v}{\partial y} = \frac {\partial v}{\partial y} - \mathrm{i} \frac {\partial u}{\partial y}\end{array}\tag{2}
$$

由(1)，(2)得

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial v}{\partial x} = - \frac {\partial u}{\partial y}.
$$

4. 如果在区域 $D$ 内任意给出两个调和函数 $u(x, y)$ 与 $v(x, y)$ ，那么由它们分别作为实部与虚部所构成的复变函数 $w = u(x, y) + \mathrm{i}v(x, y)$ 在 $D$ 内是否一定是解析函数？请举例说明。

答 不是. 除非给出的两个调和函数 $u(x, y)$ 与 $v(x, y)$ 满足 C-R 条件. 例如, 设 $u(x, y) = x^2 - y^2$ , $v(x, y) = y$ . 显然 $u(x, y)$ 与 $v(x, y)$ 在全平面 $\mathfrak{C}$ 上是调和的. 但是 $f(z) = x^2 - y^2 + \mathrm{i}y$ , 只在点 $\left(\frac{1}{2}, 0\right)$ 可导, 而在全平面 $\mathfrak{C}$ 上处处不解析.

5. 验证三角恒等式.

(1) $\sin (z_{1} + z_{2}) = \sin z_{1}\cdot \cos z_{2} + \cos z_{1}\cdot \sin z_{2};$ 

(2) $\sin^2 z + \cos^2 z = 1$ ; 

(3) $\sin \left(\frac{\pi}{2} - z\right) = \cos z;$ 

(4) $\cos (z + \pi) = -\cos z.$ 

证 由定义 $\cos z = \frac{e^{iz} + e^{-iz}}{2}, \sin z = \frac{e^{iz} - e^{-iz}}{2i}$ .

$$
\begin{array}{r l} \sin (z _ {1} + z _ {2}) & = \frac {1}{2 i} [ e ^ {i (z _ {1} + z _ {2})} - e ^ {- i (z _ {1} + z _ {2})} ] \\ \sin z _ {1} \cdot \cos z _ {2} & = \frac {1}{4 i} [ (e ^ {i x _ {1}} - e ^ {- i x _ {1}}) \cdot (e ^ {i x _ {2}} + e ^ {- i x _ {2}}) ] \\ & = \frac {1}{4 i} [ e ^ {i (z _ {1} + z _ {2})} - e ^ {i (z _ {2} - z _ {1})} + e ^ {i (z _ {1} - z _ {2})} - e ^ {- i (z _ {1} + z _ {2})} ] \\ \cos z _ {1} \cdot \sin z _ {2} & = \frac {1}{4 i} [ (e ^ {i x _ {1}} + e ^ {- i x _ {1}}) (e ^ {i x _ {2}} - e ^ {- i x _ {2}}) ] \\ & = \frac {1}{4 i} [ e ^ {i (z _ {1} + z _ {2})} + e ^ {i (z _ {2} - z _ {1})} - e ^ {i (z _ {1} - z _ {2})} - e ^ {- i (z _ {1} + z _ {2})} ] \end{array} \tag {1}
$$

$$
\begin{array}{r l} \therefore \sin z _ {1} \cos z _ {2} + \cos z _ {1} \cdot \sin z _ {2} & = \frac {1}{2 i} [ e ^ {i (z _ {1} + z _ {2})} - e ^ {- i (z _ {1} + z _ {2})} ] \\ & = \sin (z _ {1} + z _ {2}); \end{array}\tag{2}
$$

$$
\begin{array}{r l} \sin^ {2} z + \cos^ {2} z & = \frac {- 1}{4} (\mathrm{e} ^ {\mathrm{i} z} - \mathrm{e} ^ {- \mathrm{i} z}) ^ {2} + \frac {1}{4} (\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}) ^ {2} \\ & = \frac {- 1}{4} (\mathrm{e} ^ {\mathrm{i} 2 z} + \mathrm{e} ^ {- \mathrm{i} 2 z} - 2) + \frac {1}{4} (\mathrm{e} ^ {\mathrm{i} 2 z} + \mathrm{e} ^ {- \mathrm{i} 2 z} + 2) = 1; \end{array}\tag{3}
$$

$$
\begin{array}{r l} \sin \left(\frac {\pi}{2} - z\right) & = \frac {1}{2 \mathrm{i}} \left[ \mathrm{e} ^ {\mathrm{i} (\frac {\pi}{2} - z)} - \mathrm{e} ^ {- \mathrm{i} (\frac {\pi}{2} - z)} \right] \\ & = \frac {1}{2 \mathrm{i}} \left[ \mathrm{ie} ^ {- \mathrm{i} z} + \mathrm{ie} ^ {\mathrm{i} z} \right] = \frac {1}{2} (\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}) = \cos z; \end{array} \tag {3}
$$

$$
\begin{array}{r l} \cos (z + \pi) & = \frac {1}{2} [ e ^ {i (z + \pi)} + e ^ {- i (z + \pi)} ] \\ & = \frac {1}{2} (- e ^ {i z} - e ^ {- i z}) = - \frac {1}{2} (e ^ {i z} + e ^ {- i z}) = - \cos z. \end{array} \tag {4}
$$

注：该题还可用解析函数的唯一性定理证明，见参考书目[1].

6. 验证.

(1) $\mathrm{ch}^2 z - \mathrm{sh}^2 z = 1, \mathrm{ch}^2 z + \mathrm{sh}^2 z = \mathrm{ch}2z;$ 

(2) $\cos (iz) = chz, \sin (iz) = ishz.$ 

证 由定义 $\operatorname{ch} z = \frac{\mathrm{e}^z + \mathrm{e}^{-z}}{2}, \operatorname{sh} z = \frac{\mathrm{e}^z - \mathrm{e}^{-z}}{2}$ .

$$
\begin{array}{r l} \mathrm{ch} ^ {2} z - \mathrm{sh} ^ {2} z & = \frac {1}{4} (\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}) ^ {2} - \frac {1}{4} (\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}) ^ {2} \\ & = \frac {1}{4} (\mathrm{e} ^ {2 z} + 2 + \mathrm{e} ^ {- 2 z} - \mathrm{e} ^ {2 z} + 2 - \mathrm{e} ^ {- 2 z}) = 1, \end{array}\tag{1}
$$

$$
\begin{array}{r l} \mathrm{ch} ^ {2} z + \mathrm{sh} ^ {2} z & = \frac {1}{4} (\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}) ^ {2} + \frac {1}{4} (\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}) ^ {2} \\ & = \frac {1}{4} (\mathrm{e} ^ {2 z} + 2 + \mathrm{e} ^ {- 2 z} + \mathrm{e} ^ {2 z} - 2 + \mathrm{e} ^ {- 2 z}) \\ & = \frac {1}{2} (\mathrm{e} ^ {2 z} + \mathrm{e} ^ {- 2 z}) = \mathrm{ch} 2 z; \end{array}\tag{2}
$$

$$
\cos (i z) = \frac {1}{2} \left(e ^ {i (i z)} + e ^ {- i (i z)}\right) = \frac {1}{2} \left(e ^ {- z} + e ^ {z}\right) = c h z,
$$

$$
\sin (i z) = \frac {1}{2 i} [ e ^ {i (i z)} - e ^ {- i (i z)} ] = \frac {1}{2 i} [ e ^ {- z} - e ^ {z} ]
$$

$$
= \frac {\mathrm{i}}{2} \left(\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}\right) = \mathrm{ish} z.
$$

7. $|z^b| = |z|^b$ ( $b$ 为复数)成立否？

答 一般不成立，设 $b = \beta_{1} + \mathrm{i}\beta_{2} (\beta_{2} \neq 0)$ ，由定义

$$
\begin{array}{r l} z ^ {b} & = \mathrm{e} ^ {b \ln x} = \mathrm{e} ^ {(\beta_ {1} + i \beta_ {2}) [ \ln | z | + i (\arg z + 2 k \pi) ]} \\ & = \mathrm{e} ^ {\beta_ {1} \ln | z | - \beta_ {2} (\arg z + 2 k \pi)} \cdot \mathrm{e} ^ {i [ \beta_ {2} \ln | z | + \beta_ {1} (\arg z + 2 k \pi) ]} \\ & \therefore | z ^ {b} | = \mathrm{e} ^ {\beta_ {1} \ln | z | - \beta_ {2} (\arg z + 2 k \pi)} (k = 0, \pm 1, \pm 2, \dots) \\ & = | z | ^ {\beta_ {1}} \cdot \mathrm{e} ^ {- \beta_ {2} (\arg z + 2 k \pi)} (k = 0, \pm 1, \pm 2, \dots) \end{array}
$$

而 $|z|^b = |z|^{\beta_1 + \mathrm{i}\beta_2} = |z|^{\beta_1}\cdot \mathrm{e}^{\mathrm{i}\beta_2\mathrm{Ln}|z|}$ $= |z|^{\beta_1}\cdot \mathrm{e}^{\mathrm{i}\beta_2[\ln |z| + 2k\pi i]}$ （ $k = 0, \pm 1, \pm 2, \dots)$ 

$\therefore \beta_{2} \neq 0$ 时， $|z^{b}| \neq |z|^{b}$ .

8. 一个解析函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，如果恒有 $\frac{\partial u}{\partial x} = 0, \frac{\partial v}{\partial y} = 0$ ，能否得出 $u, v$ 为常数的结论？请举例说明。

答 不能.例如 $f(z) = \mathrm{i}z$ 在全平面 $\mathfrak{C}$ 上解析，

$$
\begin{array}{r l} & f (z) = \mathrm{i} z = \mathrm{i} (x + \mathrm{i} y) = - y + \mathrm{i} x \\ & u (x, y) = - y, v (x, y) = x \end{array}
$$

恒有 $\frac{\partial u}{\partial x} = 0, \frac{\partial v}{\partial y} = 0$ ，但是 $u, v$ 不为常数.

## 【习题及解答】

1. 试问函数 $w = \mathrm{e}^{\frac{\pi}{2} i}z$ 将 $Z$ 平面上的上半平面映射为 $W$ 平面上的什么区域？

答 函数 $w = \mathrm{e}^{\frac{\pi}{2}\mathrm{i}}z$ 将 $Z$ 平面上的上半平面 $D = \{z; \operatorname{Im}(z) > 0\}$ 映射为 $W$ 平面上的左半平面 $G = \{w; \operatorname{Re}(w) < 0\}$ . 这是因为

$$
u + \mathrm{i} v = w = \mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}} z = \mathrm{i} (x + \mathrm{i} y) = - y + \mathrm{i} x
$$

$\therefore u = -y$ ，当 $z \in D = \{z; \operatorname{Im}(z) > 0\}$ 即 $D = \{x + \mathrm{i}y; y > 0\}$ 时 $u < 0$ ， $\therefore w \in G = \{u + \mathrm{i}v; u < 0\}$ ，即 $G = \{w; \operatorname{Re}(w) < 0\}$ .

可见,这是一个旋转 $\frac{\pi}{2}$ 角的映射.

2. 试问函数 $w = 4z$ 将 $Z$ 平面上的带形区域 $D = \{z = x + \mathrm{i}y; 0 < y < 2\}$ 

映射为 $W$ 平面上的什么区域？

答 函数 $w = 4z$ 将 $Z$ 平面上的带域 $D = \{x + \mathrm{i}y;0 < y < 2\}$ 映射为 $W$ 平面上的带域 $G = \{u + \mathrm{i}v;0 < v < 8\}$ . 这是因为

$$
u + \mathrm{i} v = w = 4 z = 4 (x + \mathrm{i} y) = 4 x + \mathrm{i} 4 y
$$

$v = 4y$ ，当 $z\in D = \{x + \mathrm{i}y;0 <   y <   2\}$ 时， $0 <   v <   8,$ 

$$
\therefore w \in G = \{u + \mathrm{i} v; 0 <   v <   8 \}.
$$

可见,这是一个放大4倍的映射(伸缩映射).

3. 试问函数 $w = z + 3$ 将圆域 $D = \{z; |z| < r\}$ 映射到 $W$ 平面上的什么区域？

答 函数 $w = z + 3$ 将圆域 $D = \{z; |z| < r\}$ 映射为 $W$ 平面上的圆域 $G = \{w; |w - 3| < r\}$ . 这是因为

$$
w = z + 3, z = w - 3, \quad | z | = | w - 3 | <   r
$$

所以，当 $z \in D = \{z; |z| < r\}$ 时，

$$
w \in G = \{w; | w - 3 | <   r \}
$$

可见,这是一个平移映射.

4. 证明：若 $f(z)$ 和 $g(z)$ 在点 $z_0$ 解析，且

$$
f (z _ {0}) = g (z _ {0}) = 0, g ^ {\prime} (z _ {0}) \neq 0
$$

则有

$$
\lim _ {z \rightarrow z _ {0}} \frac {f (z)}{g (z)} = \frac {f ^ {\prime} \left(z _ {0}\right)}{g ^ {\prime} \left(z _ {0}\right)}
$$

证 它类似于实分析中的洛必达法则(L' Hopital's Rule). 设 $z$ 为 $z_0$ 点近旁的点 $(z \neq z_0)$ , 已知 $f(z_0) = g(z_0) = 0$ ,

$$
\begin{array}{r l} {\underset {z \to z _ {0}} {\lim} \frac {f (z)}{g (z)} = \underset {z \to z _ {0}} {\lim} \frac {\frac {f (z) - f (z _ {0})}{z - z _ {0}}}{\underbrace {g (z) - g (z _ {0})} _ {z - z _ {0}}} \quad (\text {由商的极限性质})} \\ & {= \underset {z \to z _ {0}} {\lim} \frac {f (z) - f (z _ {0})}{z - z _ {0}} \quad (\because f (z) \text {与} g (z) \text {在} z _ {0} \text {点解析},} \\ & {= \underset {z \to z _ {0}} {\lim} \frac {g (z) - g (z _ {0})}{z - z _ {0}} \quad \therefore \text {在} z _ {0} \text {点可导,且} g ^ {\prime} (z _ {0}) \neq 0)} \\ & {= \frac {f ^ {\prime} (z _ {0})}{g ^ {\prime} (z _ {0})}} \end{array}
$$

5. 下面各式的极限是否存在？如果存在，求其值.
(1) $\lim_{z\to0}\frac{e^{z}-1}{z}$ ; (2) $\lim_{z\to0}\frac{z-z\cos z}{z-\sin z}$ ; (3) $\lim_{z\to0}\frac{\sin|z|}{z}$ .

解 (1) $\lim_{z\to 0}\frac{\mathrm{e}^z - 1}{z} = \lim_{z\to 0}\frac{\mathrm{e}^z}{1} = 1.$ （按上题方法做）

$$
\begin{array}{r l}\lim _ {z \rightarrow 0} \frac {z - z \cos z}{z - \sin z}&= \lim _ {z \rightarrow 0} \frac {1 - \cos z + z \sin z}{1 - \cos z}\\&= 1 + \lim _ {z \rightarrow 0} \frac {z \sin z}{1 - \cos z} = 1 + \lim _ {z \rightarrow 0} \frac {z \sin z}{2 \sin^ {2} \frac {z}{2}}\\&= 1 + \lim _ {z \rightarrow 0} \frac {z ^ {2}}{2 \cdot \left(\frac {z}{2}\right) ^ {2}} = 1 + 2 = 3.\end{array}
$$

(3) $\lim_{z\to 0}\frac{\sin|z|}{z}$ : 取

$$
z = x \rightarrow 0 ^ {+}, \lim _ {z \rightarrow 0} \frac {\sin | z |}{z} = \lim _ {x \rightarrow 0 ^ {+}} \frac {\sin x}{x} = 1
$$

$$
z = x \rightarrow 0 ^ {-}, \lim _ {z \rightarrow 0} \frac {\sin | z |}{z} = \lim _ {x \rightarrow 0 ^ {-}} \frac {- \sin x}{x} = - 1
$$

∴ $\lim_{z\to0}\frac{\sin|z|}{z}$ 不存在.

6. 求下列函数的奇点.
(1) $\frac{z+1}{z(z^{2}+1)}$ ; (2) $\frac{1}{z^{4}+a^{4}}(a>0)$ ; (3) $e^{\frac{1}{z}+z}$ ; (4) $\frac{1}{shz}$ .

解（1）对于函数 $f(z) = \frac{z + 1}{z(z^2 + 1)}$ ，使分母为零的是奇点. $z(z^2 + 1) = 0 \Rightarrow z = 0, z = \pm i.$ $\therefore z_1 = 0, z_2 = i, z_3 = -i$ 为函数的3个奇点.

(2) 对于函数 $f(z) = \frac{1}{z^4 + a^4}$ ，使 $z^4 + a^4 = 0$ 的点，即 $z^4 = -a^4 = a^4 e^{zi}$ ( $a > 0$ ) 为 $f(z)$ 的奇点.

$\therefore z_{k} = ae^{\frac{2k + 1}{4} \pi i}$ ( $k = 0, 1, 2, 3$ ) 是 $f(z) = \frac{1}{z^{4} + a^{4}}$ 的 4 个奇点.

(3) 对于函数 $e^{\frac{1}{z}+z}=e^{\frac{1}{z}}\cdot e^{z}$ ,

∴ $z_{1}=0$ 与 $z_{2}=\infty$ 为它的 2 个奇点.

(4) 对于函数 $f(z)=\frac{1}{\mathrm{sh}z}=\frac{2}{\mathrm{e}^{z}-\mathrm{e}^{-z}}$ ，使 $e^{z}-e^{-z}=0$ ，即 $e^{2z}=1$ 的点，

$$
2 z _ {k} = 2 k \pi \mathrm{i} \quad z _ {k} = k \pi \mathrm{i} (k = 0, \pm 1, \pm 2, \dots)
$$

为函数 $f(z) = \frac{1}{\mathrm{sh}z}$ 的无穷多个奇点.

7. 证明：若 $f(z) = u(r, \theta) + \mathrm{i}v(r, \theta)$ ( $z = r\mathrm{e}^{\mathrm{i}\theta}$ )，则其C-R条件的极坐标形式为

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \frac {\partial v}{\partial \theta}, \frac {\partial v}{\partial r} = - \frac {1}{r} \frac {\partial u}{\partial \theta}
$$

且有

$$
f ^ {\prime} (z) = (\cos \theta - \mathrm{i} \sin \theta) \left(\frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r}\right)
$$

证 设 $z = r\mathrm{e}^{\mathrm{i}\theta} = r(\cos \theta +\mathrm{i}\sin \theta)$ 

$$
\left\{ \begin{array}{l} x = r \cos \theta \\ y = r \sin \theta \end{array} \right.
$$

$$
\frac {\partial u}{\partial r} = \frac {\partial u}{\partial x} \frac {\partial x}{\partial r} + \frac {\partial u}{\partial y} \frac {\partial y}{\partial r} = \frac {\partial u}{\partial x} \cos \theta + \frac {\partial u}{\partial y} \sin \theta\tag{1}
$$

$$
\frac {\partial v}{\partial \theta} = \frac {\partial v}{\partial x} \frac {\partial x}{\partial \theta} + \frac {\partial v}{\partial y} \frac {\partial y}{\partial \theta} = \frac {\partial v}{\partial x} (- r \sin \theta) + \frac {\partial v}{\partial y} (r \cos \theta)\tag{2}
$$

$\because f(z)$ 解析， $\therefore u, v$ 满足 C-R 条件：

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial v}{\partial x} = - \frac {\partial u}{\partial y}
$$

$$
\therefore \frac {\partial u}{\partial r} = \frac {\partial u}{\partial x} \cos \theta - \frac {\partial v}{\partial x} \sin \theta\tag{3}
$$

$$
\frac {\partial v}{\partial \theta} = \frac {\partial v}{\partial x} (- r \sin \theta) + \frac {\partial u}{\partial x} r \cos \theta = r \left(\frac {\partial u}{\partial x} \cos \theta - \frac {\partial v}{\partial x} \sin \theta\right)
$$

$$
\therefore \frac {\partial u}{\partial r} = \frac {1}{r} \frac {\partial v}{\partial \theta}
$$

同理可证得 $\frac{\partial v}{\partial r} = -\frac{1}{r}\frac{\partial u}{\partial\theta},$ 

$$
\frac {\partial v}{\partial r} = \frac {\partial v}{\partial x} \frac {\partial x}{\partial r} + \frac {\partial v}{\partial y} \frac {\partial y}{\partial r} = \frac {\partial v}{\partial x} \cos \theta + \frac {\partial u}{\partial x} \sin \theta\tag{4}
$$

(3) $\times \cos \theta + (4) \times \sin \theta$ 得

$$
\frac {\partial u}{\partial x} = \cos \theta \frac {\partial u}{\partial r} + \sin \theta \frac {\partial v}{\partial r}
$$

(4) $\times \cos \theta - (3) \times \sin \theta$ 得

$$
\frac {\partial v}{\partial x} = \cos \theta \frac {\partial v}{\partial r} - \sin \theta \frac {\partial u}{\partial r}
$$

$$
\begin{array}{r l} \therefore f ^ {\prime} (z) & = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \cos \theta \frac {\partial u}{\partial r} + \sin \theta \frac {\partial v}{\partial r} + \mathrm{i} \left(\cos \theta \frac {\partial v}{\partial r} - \sin \theta \frac {\partial u}{\partial r}\right) \\ & = (\cos \theta - \mathrm{i} \sin \theta) \left(\frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r}\right) \end{array}
$$

8. 讨论下列函数的可导性与解析性.

(1) $f(z) = x^{2} + \mathrm{i}xy;$ (2) $f(z) = x^{2} + \mathrm{i}y^{2};$ (3) $f(z) = \sin x\mathrm{ch}y + \mathrm{i}\cos x\mathrm{sh}y;$ (4) $f(z) = \frac{z}{z - \mathrm{i}}.$ 

解（1）因为 $u(x, y) = x^2, v(x, y) = xy$ ，显然 $u, v$ 在 $\mathfrak{C}$ 上可微.

$\frac{\partial u}{\partial x} = 2x, \frac{\partial v}{\partial y} = x$ ，由 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}$ ，则 $2x = x \Rightarrow x = 0$ 

$\frac{\partial u}{\partial y}=0,\quad\frac{\partial v}{\partial x}=y,$ 由 $\frac{\partial u}{\partial y}=-\frac{\partial v}{\partial x},$ 则 y=0.

∴ 只有当 x = 0, y = 0 时才满足 C-R 条件.

∴ 函数 $f(z)=x^{2}+ixy$ 只在点 $(x,y)=(0,0)$ 时可导，而在全平面 C 上处处不解析.

(2) 因为 $u(x, y) = x^2$ , $v(x, y) = y^2$ , 显然 $u, v$ 在 $\mathfrak{C}$ 上可微,

$$
\frac {\partial u}{\partial x} = 2 x, \frac {\partial v}{\partial y} = 2 y, \text {由} \frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} \Rightarrow y = x,
$$

$\frac{\partial u}{\partial y} = 0, \frac{\partial v}{\partial x} = 0$ ，则 $\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 成立.

∴ 只有当 y = x 时才满足 C - R 条件.

∴ 函数 $f(z) = x^{2} + iy^{2}$ 只在直线 $\{x + iy; y = x\}$ 上可导，而在全平面⑤上处处不解析.

(3) 因为 $u(x, y) = \sin x \operatorname{ch} y, v(x, y) = \cos x \operatorname{sh} y$ 在全平面上可微.

$$
\frac {\partial u}{\partial x} = \cos x \operatorname{ch} y = \frac {\partial u}{\partial y}
$$

$$
\frac {\partial u}{\partial y} = \sin x \mathrm{shy} = - \frac {\partial v}{\partial x}
$$

满足 C-R 条件, 所以 $f(z)$ 在全平面 S 上处处解析.

(4) 函数 $f(z)=\frac{z}{z-i}$ 在全平面 C 上除奇点 z=i 外解析.

9. 如果函数 $f(z)$ 在区域 $D$ 内解析，且满足下列条件之一，求证 $f(z)$ 在 $D$ 内必为常数.

(1°) $\overline{f(z)}$ 在 D 内解析；

$(2^{\circ})|f(z)|$ 或 $\arg f(z)$ 在 $D$ 内恒为常数；

(3°) $\mathrm{Re}f(z)$ 或 $\mathrm{Im}f(z)$ 在 D 内恒为常数；

$(4^{\circ})f(z)$ 为实值函数.

解 设 $f(z) = u + \mathrm{i}v$ 在 $D$ 内解析，

∴ u, v 满足 C-R 条件 $\left\{\begin{aligned}\frac{\partial u}{\partial x}&=\frac{\partial v}{\partial y}\\ \frac{\partial u}{\partial y}&=-\frac{\partial v}{\partial x}\end{aligned}\right.$ 

(1) 

(2) 

(1°) 如果 $\overline{f(z)} = u - \mathrm{i}v = U + \mathrm{i}V$ 也在 D 内解析，则 U = u, V = -v 在 D 内也满足 C-R 条件.

$$
\therefore \frac {\partial U}{\partial x} = \frac {\partial V}{\partial y} \qquad \text {即} \qquad \frac {\partial u}{\partial x} = - \frac {\partial v}{\partial y}\tag{3}
$$

$$
\frac {\partial U}{\partial y} = - \frac {\partial V}{\partial x} \quad \text {即} \quad \frac {\partial u}{\partial y} = \frac {\partial v}{\partial x}\tag{4}
$$

由(1)、(3) 得 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y} = 0$ ∴ $f(z)$ 在 D 内恒为常数.
由(2)、(4) 得 $\frac{\partial u}{\partial y} = \frac{\partial v}{\partial x} = 0$ 

(2°) 证 (i) 设 $|f(z)| = k, k$ 为复常数. $k = 0$ 时, 因为 $|f(z)|^2 = 0$ , $f(z) = u + \mathrm{i}v$ , 即 $u^2 + v^2 = 0$ , 所以有 $u \equiv 0, v \equiv 0$ , 即 $f(z) \equiv 0 (z \in D)$ .

(ii) $k \neq 0$ 时， $|f(z)|^2 = u^2 + v^2 = k^2$ ，两边关于 $x, y$ 求偏导数，得

$$
\left. \begin{array}{l} 2 u u _ {x} + 2 v v _ {x} = 0 \\ 2 u u _ {y} + 2 v v _ {y} = 0 \end{array} \right\}
$$

因为 $f(z)$ 在 $D$ 内解析，所以 $u, v$ 满足C-R条件，上式可改写为

$$
\left\{ \begin{array}{l} u u _ {x} - v u _ {y} = 0 \\ v u _ {x} + u u _ {y} = 0 \end{array} \right.
$$

解之得

$$
u _ {x} = \frac {\left| \begin{array}{c c} 0 & - v \\ 0 & u \end{array} \right|}{\left| \begin{array}{c c} u & - v \\ v & u \end{array} \right|} = \frac {0}{u ^ {2} + v ^ {2}} = 0 \quad u _ {y} = \frac {\left| \begin{array}{c c} u & 0 \\ v & 0 \end{array} \right|}{\left| \begin{array}{c c} u & - v \\ v & u \end{array} \right|} = \frac {0}{u ^ {2} + v ^ {2}} = 0
$$

所以得 $u \equiv c_1$ 常数，同理可得 $v \equiv c_2$ （常数）.

∴ $f(z) = c_{1} + ic_{2}$ 为常数.

[注：亦可利用本题(1)的结论证，因为 $|f(z)|^2 \equiv c (c \neq 0)$ ，即为

$$
f (z) \cdot \overline {{f (z)}} \equiv c, \overline {{f (z)}} = \frac {| f (z) | ^ {2}}{f (z)} = \frac {c}{f (z)} ].
$$

如果 $\arg f(z)$ 在 $D$ 内恒为常数 $c_{1}(f(z) \neq 0$ , 否则 $\arg f(z)$ 不定),

$$
\because \arg f (z) = \arctan \frac {v}{u} + k \pi \quad (k = 0, \pm 1)
$$

$$
\therefore \arctan \frac {v}{u} = c
$$

两边关于 $x, y$ 求偏导数

$$
\frac {\partial}{\partial x} \left[ \arctan \frac {v}{u} \right] = \frac {u v _ {x} - v u _ {x}}{\left[ 1 + \left(\frac {v}{u}\right) ^ {2} \right] u ^ {2}} = 0
$$

$$
\frac {\partial}{\partial y} \left[ \arctan \frac {v}{u} \right] = \frac {u v _ {y} - v u _ {y}}{\left[ 1 + \left(\frac {v}{u}\right) ^ {2} \right] u ^ {2}} = 0
$$

得

$$
\left\{ \begin{array}{l} u v _ {x} - v u _ {x} = 0 \\ u v _ {y} - v u _ {y} = 0 \end{array} \right.
$$

利用 C-R 条件即得

$$
\left\{ \begin{array}{l} v u _ {x} + u u _ {y} = 0 \\ u u _ {x} - v u _ {y} = 0 \end{array} \right.
$$

因为 $u^2 + v^2 \neq 0$ 所以必有

$$
u _ {x}, u _ {y}, v _ {x}, v _ {y} = 0
$$

所以 $f(z)$ 在 $D$ 内恒为常数.

(3°) 如果 $\mathrm{Re}f(z)=u\equiv c(z\in D)$ ，则

$\frac{\partial u}{\partial x}=\frac{\partial u}{\partial y}=0\Rightarrow\frac{\partial v}{\partial y},\quad\frac{\partial v}{\partial x}=0$ （由 C-R 条件）

∴ $f(z)$ 在 D 内恒为常数.

如果 $\operatorname{Im} f(z) = v \equiv c (z \in D)$ ，则

$$
\frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} = 0 \Rightarrow \frac {\partial u}{\partial y} = 0, \frac {\partial u}{\partial x} = 0
$$

∴ $f(z)$ 在 D 内恒为常数.

(4°) 如果 $f(z)$ 恒为实数，即 $f(z) \equiv u, v = 0 (z \in D)$ . 由(3)可知， $f(z)$ 在 D 内恒为常数.

10. 如果二元函数 $u(x, y)$ 与 $v(x, y)$ 是区域 $D$ 内的调和函数，问

(1) $u(x, y) + v(x, y)$ 是否仍是 $D$ 内的调和函数？

(2) $u(x, y) \cdot v(x, y)$ 是否仍是 D 内的调和函数？

答（1）是.因为当 $u, v$ 是区域 $D$ 内的调和函数时，在 $D$ 内有

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0, \frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = 0
$$

$$
\because \frac {\partial^ {2}}{\partial x ^ {2}} [ u + v ] = \frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial x ^ {2}} \quad \frac {\partial^ {2}}{\partial y ^ {2}} [ u + v ] = \frac {\partial^ {2} u}{\partial y ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}}
$$

从而

$$
\frac {\partial^ {2}}{\partial x ^ {2}} [ u + v ] + \frac {\partial^ {2}}{\partial y ^ {2}} [ u + v ] = \frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = 0
$$

在 $D$ 内成立，所以 $u(x, y) + v(x, y)$ 仍是 $D$ 内的调和函数.

(2) 否. 已知 u, v 是区域 D 内的调和函数, 所以在 D 内有

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0, \frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = 0
$$

$$
\because \frac {\partial}{\partial x} (u \cdot v) = v \frac {\partial u}{\partial x} + u \frac {\partial v}{\partial x}
$$

$$
\frac {\partial^ {2}}{\partial x ^ {2}} (u \cdot v) = \frac {\partial}{\partial x} \left[ v \frac {\partial u}{\partial x} + u \frac {\partial v}{\partial x} \right] = v \frac {\partial^ {2} u}{\partial x ^ {2}} + 2 \frac {\partial u}{\partial x} \frac {\partial v}{\partial x} + u \frac {\partial^ {2} v}{\partial x ^ {2}}
$$

同样， $\because \frac{\partial^2}{\partial y^2} (u \cdot v) = v \frac{\partial^2 u}{\partial y^2} + 2 \frac{\partial u}{\partial y} \frac{\partial v}{\partial y} + u \frac{\partial^2 v}{\partial y^2}$ ，

$$
\begin{array}{r l} \therefore \frac {\partial^ {2}}{\partial x ^ {2}} (u \cdot v) + \frac {\partial^ {2}}{\partial y ^ {2}} (u \cdot v) & = v \left(\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}}\right) + 2 \left(\frac {\partial u}{\partial x} \frac {\partial v}{\partial x} + \frac {\partial u}{\partial y} \frac {\partial v}{\partial y}\right) \\ & + u \left(\frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}}\right) = 2 \left(\frac {\partial u}{\partial x} \frac {\partial v}{\partial x} + \frac {\partial u}{\partial y} \frac {\partial v}{\partial y}\right) \end{array}
$$

不一定为 $0, u \cdot v$ 在 $D$ 内未必调和. 只有当 $u$ 为常数 (或 $v$ 为常数) 时, $u \cdot v$ 才是 $D$ 内的调和函数.

11. 设在区域 $D$ 内有 $F'(z) = \Phi'(z)$ 成立，证明：在 $D$ 内 $F(z) = \Phi(z) + c$ 其中 $c$ 是复常数。

证 令 $G(z) = F(z) - \Phi(z) (z \in D)$ . 因为 $F(z)$ 与 $\Phi(z)$ 在 $D$ 内解析, 所以 $G(z)$ 在 $D$ 内解析, 且有

$$
G ^ {\prime} (z) = F ^ {\prime} (z) - \Phi^ {\prime} (z) = 0 (z \in D)
$$

设 $G(z) = u + \mathrm{i}v (z \in D)$ ，由于

$$
G ^ {\prime} (z) = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} + \mathrm{i} \left(- \frac {\partial u}{\partial y}\right) = 0
$$

$$
\therefore \frac {\partial u}{\partial x} = \frac {\partial u}{\partial y} = \frac {\partial v}{\partial x}, \frac {\partial v}{\partial y} = 0.
$$

由此得到 $u \equiv c_1$ 常数， $v \equiv c_2$ 常数。 $G(z)$ 在 $D$ 内必恒为常数 $c_1 + c_2 = c$ ，即 $G(z) = F(z) - \Phi(z) \equiv c$ ，

$$
\therefore F (z) = \Phi (z) + c \quad (\text { 其中 } c \text { 是复常数 })
$$

12. 设 $u$ 为 $D$ 内的调和函数，令 $f = \frac{\partial u}{\partial x} - \mathrm{i}\frac{\partial u}{\partial y}$ ，问 $f(z)$ 是否在 $D$ 内解析？

答 是. 设 $f = \frac{\partial u}{\partial x} - \mathrm{i}\frac{\partial u}{\partial y} = U + \mathrm{i}V$ ，则 $U = \frac{\partial u}{\partial x}, V = -\frac{\partial u}{\partial y}$ . 因为 $u$ 在 $D$ 内调和，所以 $u, v$ 关于 $x, y$ 的二阶偏导数存在且在 $D$ 内连续，且有

$$
\begin{array}{r l} & {\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0, \quad \frac {\partial^ {2} u}{\partial x \partial y} = \frac {\partial^ {2} u}{\partial y \partial x}} \\ & {\because \frac {\partial U}{\partial x} = \frac {\partial^ {2} u}{\partial x ^ {2}}, \quad \frac {\partial V}{\partial y} = - \frac {\partial^ {2} u}{\partial y ^ {2}}, \quad \therefore \frac {\partial U}{\partial x} = \frac {\partial V}{\partial y}} \\ & {\because \frac {\partial V}{\partial x} = - \frac {\partial^ {2} u}{\partial y \partial x}, \quad \frac {\partial U}{\partial y} = \frac {\partial^ {2} u}{\partial x \partial y}, \quad \therefore \frac {\partial V}{\partial x} = - \frac {\partial U}{\partial y}} \end{array}
$$

即 U, V 在 D 内满足 C-R 条件, 所以 f 在 D 内解析.

13. 如果函数 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内解析，且在 $D$ 内有 $au + bv = c$ ，其中 $a, b, c$ 是不全为零的复常数，证明 $f(z)$ 在 $D$ 内恒为常数。

证 已知 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内解析，所以在 $D$ 内 $u, v$ 可微，且满足 C-R 条件： $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial v}{\partial x} = -\frac{\partial u}{\partial y}$ . 已知在 $D$ 内有 $au + bv = c$ ，等式两边关于 $x, y$ 求偏导数，

$$
\left\{ \begin{array}{l l} {a   \frac {\partial u}{\partial x} + b   \frac {\partial v}{\partial x} = 0} \\ {a   \frac {\partial u}{\partial y} + b   \frac {\partial v}{\partial y} = 0} \end{array} \right. \quad \text {即} \quad \left\{ \begin{array}{l l} {a   \frac {\partial u}{\partial x} - b   \frac {\partial u}{\partial y} = 0} \\ {b   \frac {\partial u}{\partial x} + a   \frac {\partial u}{\partial y} = 0} \end{array} \right.
$$

$\because a^{2} + b^{2} \neq 0$ （已知 $a, b, c$ 不同时为零，如果 $a, b$ 为0，则 $c$ 也必为0）， $\therefore$ 必有 $\frac{\partial u}{\partial x} = \frac{\partial u}{\partial y} = 0$ ，亦有 $\frac{\partial v}{\partial x}, \frac{\partial v}{\partial y}$ 为零.

∴ u, v 恒为常数, $f(z)$ 在 D 内恒为常数.

14. 已知解析函数 $f(z) = u + \mathrm{i}v$ 的实部（或虚部），求该解析函数，已知：

(1) $v = \frac{y}{x^2 + y^2}, f(2) = 0;$ (2) $v = 4xy, f(0) = 1;$ 

(3) $u = \mathrm{e}^{x}\sin y;$ 

$$
v = \arctan \frac {y}{x} (x > 0).
$$

解（1）已知 $v = \frac{y}{x^2 + y^2}$ ，因为 $f(z) = u + \mathrm{i}v$ 在 $D$ 内解析，

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}}\tag{i}
$$

$$
\frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - \frac {- 2 x y}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}\tag{ii}
$$

由(ii)式

$$
u (x, y) = \int \frac {2 x y}{\left(x ^ {2} + y ^ {2}\right) ^ {2}} d y = \frac {- x}{x ^ {2} + y ^ {2}} + \varphi (x)\tag{iii}
$$

将(iii)式两边对 $x$ 求导，则

$$
\frac {\partial u}{\partial x} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} + \varphi^ {\prime} (x)\tag{iv}
$$

比较(i)，(iv)得 $\varphi^{\prime}(x) = 0$ 

$$
\therefore \varphi (x) \equiv c, \therefore u (x, y) = - \frac {x}{x ^ {2} + y ^ {2}} + c.
$$

$$
f (z) = - \frac {x}{x ^ {2} + y ^ {2}} + c + \mathrm{i} \frac {y}{x ^ {2} + y ^ {2}}
$$

已知 $f(2) = 0$ 

$$
\therefore 0 = f (2) = - \frac {2}{2 ^ {2} + 0} + c + 0 = - \frac {1}{2} + c, \therefore c = \frac {1}{2}
$$

$$
\therefore f (z) = \frac {1}{2} - \frac {x - \mathrm{i} y}{x ^ {2} + y ^ {2}} = \frac {1}{2} - \frac {1}{x + \mathrm{i} y} = \frac {1}{2} - \frac {1}{z}.
$$

(2) 已知 v = 4xy，

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = 4 x\tag{i}
$$

$$
\frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - 4 y\tag{ii}
$$

由(i)式，

$$
u (x, y) = \int 4 x \mathrm{d} x = 2 x ^ {2} + \varphi (y)
$$

$$
\frac {\partial u}{\partial y} = \varphi^ {\prime} (y) = - 4 y, \therefore \varphi (y) = - 2 y ^ {2} + c
$$

$$
u (x, y) = 2 x ^ {2} - 2 y ^ {2} + c, f (z) = 2 \left(x ^ {2} - y ^ {2}\right) + c + \mathrm{i} 4 x y
$$

$$
\because 1 = f (0) = c
$$

$$
\therefore f (z) = 2 \left(x ^ {2} - y ^ {2}\right) + 1 + \mathrm{i} 4 x y = 2 \left[ x ^ {2} - y ^ {2} + \mathrm{i} 2 x y \right] + 1 = 2 z ^ {2} + 1.
$$

(3) 已知 $u = e^{x} \sin y$ ,

$$
\frac {\partial v}{\partial x} = - \frac {\partial u}{\partial y} = - e ^ {x} \cos y\tag{i}
$$

$$
\frac {\partial v}{\partial y} = \frac {\partial u}{\partial x} = e ^ {x} \sin y\tag{ii}
$$

由(ii)式，

$$
v (x, y) = \int \mathrm{e} ^ {x} \sin y \mathrm{d} y = - \mathrm{e} ^ {x} \cos y + \varphi (x)
$$

$$
\frac {\partial v}{\partial x} = - \mathrm{e} ^ {x} \cos y + \varphi^ {\prime} (x)\tag{iii}
$$

由(i)，(iii)式，

$$
\begin{array}{r l} \varphi^ {\prime} (x) & = 0, \varphi (x) \equiv c, v (x, y) = - e ^ {x} \cos y + c \\ f (z) & = e ^ {x} \sin y + i [ - e ^ {x} \cos y + c ] \\ & = - i [ e ^ {x} \cos y + i e ^ {x} \sin y ] + i c = - i e ^ {z} + i c. \end{array}
$$

(4) 已知 $v(x, y) = \arctan \frac{y}{x} (x > 0)$ ,

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = \frac {\frac {1}{x}}{1 + \left(\frac {y}{x}\right) ^ {2}} = \frac {x}{x ^ {2} + y ^ {2}}\tag{i}
$$

$$
\frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - \frac {- \frac {y}{x ^ {2}}}{1 + \left(\frac {y}{x}\right) ^ {2}} = \frac {y}{x ^ {2} + y ^ {2}}\tag{ii}
$$

由(i)式，

$$
u (x, y) = \int \frac {x}{x ^ {2} + y ^ {2}} \mathrm{d} x = \frac {1}{2} \ln (x ^ {2} + y ^ {2}) + \varphi (y)\tag{iii}
$$

$$
\frac {\partial u}{\partial y} = \frac {y}{x ^ {2} + y ^ {2}} + \varphi^ {\prime} (y)\tag{iv}
$$

比较(ii)，(iv)式得 $\varphi'(y) = 0$ 

$$
\therefore \varphi (y) \equiv c \quad \therefore u (x, y) = \frac {1}{2} \ln (x ^ {2} + y ^ {2}) + c
$$

$$
f (z) = \frac {1}{2} \ln (x ^ {2} + y ^ {2}) + c + \mathrm{i} \arctan \frac {y}{x}
$$

或

$$
\begin{array}{r l} f (z) & = \ln \sqrt {x ^ {2} + y ^ {2}} + c + \mathrm{i} \arctan \frac {y}{x} \quad (x > 0) \\ & = \ln | z | + \mathrm{i} \arg z + c \quad (z = x + \mathrm{i} y) \\ & = \ln z + c. \end{array}
$$

15. 设函数 $f(z) = x^{2} + axy + by^{2} + \mathrm{i}(cx^{2} + dxy + y^{2})$ ，试问当实数 $a, b, c, d$ 取何值时， $f(z)$ 在 $Z$ 平面上处处解析。

解 函数 $f(z) = x^{2} + axy + by^{2} + \mathrm{i}(cx^{2} + dxy + y^{2})$ 

$$
u (x, y) = x ^ {2} + a x y + b y ^ {2}
$$

$v(x,y)=cx^{2}+dxy+y^{2}(a,b,c,d$ 均为实数 $)$ 

在 $\mathfrak{G}$ 上可微. 要 $u, v$ 满足 C-R 条件, 即

$$
\frac {\partial u}{\partial x} = 2 x + a y = \frac {\partial v}{\partial y} = d x + 2 y
$$

$$
\frac {\partial u}{\partial y} = a x + 2 b y = - \frac {\partial v}{\partial x} = - (2 c x + d y)
$$

此时必须有

$$
a = 2, d = 2, c = - \frac {a}{2} = - 1, b = - \frac {d}{2} = - 1
$$

所以要使 $f(z)$ 在 $Z$ 平面上解析，必须取

$$
a = 2, b = - 1, c = - 1, d = 2
$$

16. 试给出满足下列条件的函数：

(1) 在 Z 平面上处处连续, 但处处不可导的函数.

(2) 在 Z 平面上只有一点处可导, 但处处不解析的函数.

解 (1) 函数 $f(z) = \overline{z} = x - \mathrm{i}y$ .

$u(x,y) = x,v(x,y) = -y$ 在 $Z$ 平面上处处连续，

$$
\frac {\partial u}{\partial x} = 1, \frac {\partial v}{\partial y} = - 1, \frac {\partial u}{\partial x} \neq \frac {\partial v}{\partial y}
$$

∴ $f(z)$ 在 Z 平面上处处连续，但处处不可导.

(2) 函数 $f(z)=|z|^{2}=x^{2}+y^{2}$ .

$u(x,y) = x^{2} + y^{2},v(x,y) = 0$ 在 $Z$ 平面上可微，

$$
\frac {\partial u}{\partial x} = 2 x, \frac {\partial v}{\partial y} = 0; \frac {\partial u}{\partial y} = 2 y, \frac {\partial v}{\partial x} = 0
$$

只有当 $\left\{ \begin{array}{l} x = 0 \\ y = 0 \end{array} \right.$ 时满足 C-R 条件，所以函数只在 $(0,0)$ 点可导，但在全平面 $\mathfrak{C}$ 上处处不解析.

17. 求下列各值：

(1) $i^{1+i}$ ; (2) $\cos(2-i)$ ; (3) $\ln(-3+4i)$ ; (4) $(1-i)^{i}$ ; 

(5) $\left|e^{r_{0}e^{i\theta_{0}}}\right|$ . 

解 (1) $\mathrm{i}^{1 + \mathrm{i}} = \mathrm{e}^{(1 + \mathrm{i})\mathrm{Lni}} = \mathrm{e}^{(1 + \mathrm{i})[\ln |\mathrm{i}| + \mathrm{i}(2k + \frac{1}{2}\pi)]} = \mathrm{e}^{(1 + \mathrm{i})(2k + \frac{1}{2})\pi \mathrm{i}}$ $= \mathrm{e}^{-(2k + \frac{1}{2})\pi}\cdot \mathrm{e}^{(2k + \frac{1}{2})\pi \mathrm{i}}$ （ $k = 0, \pm 1, \pm 2, \dots)$ 

(2) $\cos (2 - i) = \cos 2\cdot \cos i + \sin 2\cdot \sin i = \cos 2\cdot \mathrm{ch}1 + \mathrm{i}\sin 2\cdot \mathrm{sh}1$ 

$$
\begin{array}{r l} \mathrm{Ln} (- 3 + 4 \mathrm{i}) & = \ln | - 3 + 4 \mathrm{i} | + \mathrm{i} [ \arg (- 3 + 4 \mathrm{i}) + 2 k \pi ] \\ & = \ln 5 + \mathrm{i} \left[ \arctan \frac {4}{- 3} + (2 k + 1) \pi \right] \\ & = \ln 5 + \mathrm{i} \left[ - \arctan \frac {4}{3} + (2 k + 1) \pi \right] \\ & (k = 0, \pm 1, \pm 2, \dots) \end{array}
$$

$$
\begin{array}{r l} (1 - \mathrm{i}) ^ {\mathrm{i}} & = \mathrm{e} ^ {\mathrm{i} \ln (1 - \mathrm{i})} = \mathrm{e} ^ {\mathrm{i} [ \ln (1 - \mathrm{i}) + \mathrm{i} (2 k - \frac {1}{4}) \pi ]} \\ & = \mathrm{e} ^ {\mathrm{i} [ \ln \sqrt {2} + \mathrm{i} (2 k - \frac {1}{4}) \pi ]} = \mathrm{e} ^ {(\frac {1}{4} - 2 k) \pi} \cdot \mathrm{e} ^ {\frac {\mathrm{i}}{2} \ln 2} \quad (k = 0, \pm 1, \pm 2, \dots) \end{array}
$$

(5) $|\mathrm{e}^{r_0\mathrm{e}^{\mathrm{i}\theta_0}}| = |\mathrm{e}^{r_0(\cos \theta_0 + \mathrm{i}\sin \theta_0)}| = \mathrm{e}^{r_0\cos \theta_0}$ 

18. 写出下列函数的实部与虚部：

(1) $e^{3x+2}$ ; (2) $\sin(e^x+1)$ ; (3) $e^{i-2x}$ ; (4) $e^{\frac{1}{x}}$ . 

解 设 $z = x + \mathrm{i}y$ 

$$
\mathrm{e} ^ {3 z + 2} = \mathrm{e} ^ {3 (x + \mathrm{i} y) + 2} = \mathrm{e} ^ {3 x + 2} \cdot \mathrm{e} ^ {\mathrm{i} 3 y} = \mathrm{e} ^ {3 x + 2} [ \cos (3 y) + \mathrm{i} \sin (3 y) ]
$$

$$
\operatorname{Re} \left(\mathrm{e} ^ {3 x + 2}\right) = \mathrm{e} ^ {3 x + 2} \cos (3 y), \operatorname{Im} \left(\mathrm{e} ^ {3 x + 2}\right) = \mathrm{e} ^ {3 x + 2} \sin (3 y).
$$

$$
\begin{array}{r l} \sin (e ^ {x} + 1) & = \sin [ e ^ {x} (\cos y + i \sin y) + 1 ] \\ & = \sin [ (e ^ {x} \cos y + 1) + i (e ^ {x} \sin y) ] \\ & = \sin (e ^ {x} \cos y + 1) \cdot \cos [ i (e ^ {x} \sin y) ] \\ & + \cos (e ^ {x} \cos y + 1) \cdot \sin [ i (e ^ {x} \sin y) ] \\ & = \sin (e ^ {x} \cos y + 1) \cdot c h (e ^ {x} \sin y) \\ & + i \cos (e ^ {x} \cos y + 1) \cdot s h (e ^ {x} \sin y) \end{array} \tag {2}
$$

$$
\therefore \operatorname{Re} [ \sin (e ^ {x} + 1) ] = \sin (e ^ {x} \cos y + 1) \operatorname{ch} (e ^ {x} \sin y)
$$

$$
\operatorname{Im} \left[ \sin \left(\mathrm{e} ^ {z} + 1\right) \right] = \cos \left(\mathrm{e} ^ {x} \cos y + 1\right) \operatorname{sh} \left(\mathrm{e} ^ {x} \sin y\right)
$$

$$
\begin{array}{r l} \mathrm{e} ^ {\mathrm{i} - 2 z} & = \mathrm{e} ^ {\mathrm{i} - 2 (x + \mathrm{i} y)} = \mathrm{e} ^ {- 2 x + \mathrm{i} (1 - 2 y)} \\ & = \mathrm{e} ^ {- 2 x} [ \cos (1 - 2 y) + \mathrm{i} \sin (1 - 2 y) ] \end{array}
$$

$$
\therefore \mathrm{Re} (\mathrm{e} ^ {\mathrm{i} - 2 z}) = \mathrm{e} ^ {- 2 x} \cos (1 - 2 y),
$$

$$
\operatorname{Im} \left(\mathrm{e} ^ {\mathrm{i} - 2 z}\right) = \mathrm{e} ^ {- 2 x} \sin (1 - 2 y).
$$

$$
\begin{array}{r l} \mathrm{e} ^ {\frac {1}{z}} & = \mathrm{e} ^ {\frac {1}{x + \mathrm{i} y}} = \exp \left(\frac {x - \mathrm{i} y}{x ^ {2} + y ^ {2}}\right) = \exp \left(\frac {x}{x ^ {2} + y ^ {2}}\right) \cdot \exp \left(\frac {- \mathrm{i} y}{x ^ {2} + y ^ {2}}\right) \\ & = \exp \left(\frac {x}{x ^ {2} + y ^ {2}}\right) \left(\cos \frac {y}{x ^ {2} + y ^ {2}} - \mathrm{i} \sin \frac {y}{x ^ {2} + y ^ {2}}\right) \end{array} \tag {4}
$$

$$
\therefore \operatorname{Re} \left(\mathrm{e} ^ {\frac {1}{\tau}}\right) = \exp \left(\frac {x}{x ^ {2} + y ^ {2}}\right) \cos \frac {y}{x ^ {2} + y ^ {2}},
$$

$$
\operatorname{Im} \left(\mathrm{e} ^ {\frac {1}{z}}\right) = - \exp \left(\frac {x}{x ^ {2} + y ^ {2}}\right) \sin \frac {y}{x ^ {2} + y ^ {2}}.
$$

19. 下列各关系式是否成立？

(1) $(\overline{\mathrm{e}^z}) = \overline{\mathrm{e}^z}$ ; (2) $(\overline{\ln z}) = \ln \overline{z}$ ; (3) $(\overline{\cos z}) = \cos \overline{z}$ . 

解 设 $z = x + iy$ 

$$
\mathrm{e} ^ {z} = \mathrm{e} ^ {x + \mathrm{i} y} = \mathrm{e} ^ {x} \cos y + \mathrm{i} \mathrm{e} ^ {x} \sin y \tag {1}
$$

$$
(\overline {{\mathrm{e} ^ {x}}}) = \mathrm{e} ^ {x} \cos y - \mathrm{i} \mathrm{e} ^ {x} \sin y
$$

$$
\mathrm{e} ^ {\bar {z}} = \mathrm{e} ^ {x - \mathrm{i} y} = \mathrm{e} ^ {x} \cos y - \mathrm{i} \mathrm{e} ^ {x} \sin y
$$

$$
\therefore (\overline {{e ^ {z}}}) = e ^ {\overline {{z}}}.
$$

(2) 只有当 $\arg z \neq \pi$ 时成立, 这是因为

$$
\ln z = \ln | z | + \operatorname{iarg} z (- \pi <   \arg z \leqslant \pi)
$$

(i) 当 $\arg z = \pi$ 时, $\ln z = \ln |z| + i\pi$ , $(\overline{\ln z}) = \ln |z| - i\pi$ . 又因为此时 $z$ 落在负实轴上, 所以有

$$
\overline {{{z}}} = z, \ln \overline {{{z}}} = \ln | \overline {{{z}}} | + \mathrm{iarg} \overline {{{z}}} = \ln | z | + \mathrm{i} \pi .
$$

$\therefore (\overline{\ln z}) \neq \ln \overline{z}.$ 

(ii) 当 $\arg z \neq \pi$ 时，有 $\arg \overline{z} = -\arg z, \therefore (\overline{\ln z}) = \ln \overline{z}$ .

$$
\begin{array}{r l} \cos z & = \cos (x + \mathrm{i} y) = \cos x \cdot \cos \mathrm{i} y - \sin x \sin \mathrm{i} y \\ & = \cos x \operatorname{ch} y - \mathrm{i} \sin x \operatorname{sh} y \\ (\overline {{\cos z}}) & = \cos x \operatorname{ch} y + \mathrm{i} \sin x \operatorname{sh} y \end{array} \tag {3}
$$

$$
\begin{array}{r l} \cos \overline {{{z}}} & = \cos (x - \mathrm{i} y) = \cos x \cos (\mathrm{i} y) + \sin x \sin (\mathrm{i} y) \\ & = \cos x \operatorname{ch} y + \mathrm{i} \sin x \operatorname{sh} y \end{array}
$$

$$
\therefore (\overline {{\cos z}}) = \cos \bar {z}.
$$

20. 求解方程：

(1) $e^{z}=1+\sqrt{3}i;$ (2) shz=i; (3) $\ln z=\frac{\pi}{2}i.$ 

解 (1) $\mathrm{e}^{\varepsilon} = 1 + \sqrt{3}\mathrm{i}$ :

$$
\begin{array}{r l} \therefore z _ {k} & = \mathrm{Ln} (1 + \sqrt {3} \mathrm{i}) = \ln | 1 + \sqrt {3} \mathrm{i} | + \mathrm{i} [ \arg (1 + \sqrt {3} \mathrm{i}) + 2 k \pi ] \\ & = \ln 2 + \mathrm{i} (\arctan \sqrt {3} + 2 k \pi) \\ & = \ln 2 + \mathrm{i} \left(\frac {\pi}{3} + 2 k \pi\right) (k = 0, \pm 1, \pm 2, \dots) \end{array}
$$

(2) shz = i: 

$$
\because \sin (i z) = \mathrm{ish} z = \mathrm{i} \cdot \mathrm{i} = - 1, \quad \therefore \mathrm{i} z _ {k} = - \frac {\pi}{2} + 2 k \pi ,
$$

$$
z _ {k} = \Big (\frac {\pi}{2} - 2 k \pi \Big) \mathrm{i} (k = 0, \pm 1, \pm 2, \dots)
$$

(3) $\ln z = \frac{\pi}{2}\mathrm{i}$ : 

$$
\because \ln z = \ln | z | + \operatorname{iarg} z = \frac {\pi}{2} \mathrm{i}, \quad \therefore | z | = 1, \arg z = \frac {\pi}{2}, z = \mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}}.
$$

## 第三章 复变函数积分

【基本要求】

(1) 理解复积分的概念. 它是一个和式的极限. 知道一个函数 $f(z)$ 在光滑曲线 $C$ 上连续时, 它是可积的. 掌握曲线参数化方法, 以此将复积分计算转化为一元复值函数的定积分计算.

(2) 掌握复积分的性质. 如复积分的线性性质、积分曲线为分段光滑曲线上的积分和的性质、反向曲线上的复积分性质等, 特别是积分的模的估计式.

(3) 理解柯西积分定理, 了解多连通区域边界上的柯西积分定理的意义. 理解积分的形变定理 (它常常是把函数在一般曲线上的复积分转化为可参数化曲线上的复积分, 从而用来简化复积分的计算), 为第五章留数定理作理论准备.

(4) 理解原函数定理, 知道一个单连通区域 D 内的解析函数, 在连结 D 内两点 $z_{1}$ 与 $z_{2}$ 的曲线 C 上的积分, 只与 $z_{1}$ 与 $z_{2}$ 有关而与路径 C 无关.

（5）理解柯西积分公式与高阶导数的柯西积分公式. 由高阶导数的柯西积分公式可知，在一个区域内解析的函数是无穷阶可微的，同时会利用柯西积分公式与高阶导数的柯西积分公式计算某些类型的复积分.

(6) 从柯西不等式、柳维尔定理与代数学基本定理的讨论中了解如何运用复变函数的方法解决其他数学领域中的问题, 从而拓宽思路, 扩大知识领域.

## 【基本概念】

## 1. 复积分的定义及其性质

定义3.1 设有向曲线 $C$ 

$$
z = z (t) = x (t) + \mathrm{i} y (t) (\alpha \leqslant t \leqslant \beta)
$$

以 $a = z(\alpha)$ 为起点, $b = z(\beta)$ 为终点. $f(z)$ 在 C 上有定义. 将 C 任意分割成 n 个子弧段(见图3-1)，分点为 $a = z_{0}, z_{1}, z_{2}, \cdots, z_{k-1}, z_{k}, \cdots, z_{n} = b.$ 

在子弧段 $C_{k} = \widehat{z_{k-1}z_{k}} (k = 1, 2, \cdots, n)$ 上任取一点 $\zeta_{k} (k = 1, 2, \cdots, n)$ 作出和式

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/7299e52e1b3302feb631847534c0ec723d0c7c565094b787170a3082da7ecb91.jpg)



图3-1 有向曲线 $C$ 的分割


$$
\zeta_ {n} = \sum_ {k = 1} ^ {n} f (\zeta_ {k}) \Delta z _ {k}
$$

其中 $\Delta z_{k}=z_{k}-z_{k-1}=z(t_{k})-z(t_{k-1})\quad(k=1,2,\cdots,n)$ 

$$
\zeta_ {k} = z (\tau_ {k}) (t _ {k - 1} \leqslant \tau_ {k} \leqslant t _ {k}) (k = 1, 2, \dots , n)
$$

如果记 $\Delta s_k$ 是 $C_k$ 的长度，令 $\delta = \max_{1\leqslant k\leqslant n}\Delta s_k$ ，当分点无限增多， $n\to \infty$ 且 $\delta \rightarrow 0$ 时，上述和式极限存在，且为 $S$ ，则称函数 $f(z)$ 在 $C$ 上可积，记为

$$
\begin{array}{l}S = \int_ {C} f (z) \mathrm{d} z = \lim _ {\substack {n \rightarrow \infty\\\delta \rightarrow 0}} \sum_ {k = 1} ^ {n} f (\zeta_ {k}) \Delta z _ {k}\\= \lim _ {\substack {n \rightarrow \infty\\\rho \rightarrow 0}} \sum_ {k = 1} ^ {n} f [ z (\tau_ {k}) ] \frac {z (t _ {k}) - z (t _ {k - 1})}{t _ {k} - t _ {k - 1}} (t _ {k} - t _ {k - 1})\end{array}\tag{3.1}
$$

(3.2) 

(其中 $\rho = \max |\Delta t_{k}|$ ，当 $\delta \to 0$ 时 $\rho \to 0, \tau_{k} \to t_{k}$ )

定理 3.1 设函数 $f(z)$ 在光滑曲线 C 上连续, C 的参数表示式为 $z(t) = x(t) + \mathrm{i}y(t)$ ( $\alpha \leqslant t \leqslant \beta$ ), 则 $f(z)$ 在 $C$ 上可积, 由(3.2)式可知

$$
\int_ {C} f (z) \mathrm{d} z = \int_ {a} ^ {\beta} f [ z (t) ] z ^ {\prime} (t) \mathrm{d} t\tag{3.3}
$$

(立即可得复积分的计算公式——复值函数的定积分计算方法)

如果 $C$ 是闭曲线，积分记号亦可写为 $\oint_{C} f(z) \mathrm{d}z$ .

如果 $C$ 的表达式比较简单，积分记号下的 $C$ 也可直接标出，例如当 $C$ 是逆时针方向的单位圆周 $\{z; |z| = 1\}$ 时， $f(z)$ 在 $C$ 上的复积分不妨写成 $\oint_{|z| = 1} f(z) \mathrm{d}z.$ 

例 1 给出图 3-2 中曲线 $C_{1}$ 与 $C_{2}$ 的参数表示式.

解 $C_{1}:z_{1}(t) = 2\mathrm{e}^{\mathrm{i}t},$ 

$$
0 \leqslant t \leqslant \frac {\pi}{2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/bb2212b7616137415535c52025d0fb9522ea1e2bc4a601f90b5725b653dfc5c0.jpg)


$$
\because C _ {2} ^ {-}: z _ {2} (t) = t - 2 + t \mathrm{i}
$$

图3-2 $C_1$ 与 $C_2$ 

$$
0 \leqslant t \leqslant 2
$$

$$
\begin{array}{r l} \therefore C _ {2}: \gamma (t) & = z _ {2} (\alpha + \beta - t) = z _ {2} (2 - t) = 2 - t - 2 + (2 - t) \mathrm{i} \\ & = - t + (2 - t) \mathrm{i} \quad (0 \leqslant t \leqslant 2) \end{array}
$$

或用

$$
\begin{array}{r l} & z (t) = z _ {0} + (z _ {1} - z _ {0}) t (0 \leqslant t \leqslant 1) \\ & C _ {2}: z (t) = 2 \mathrm{i} + (- 2 - 2 \mathrm{i}) t \\ & \qquad = - 2 t + 2 \mathrm{i} (1 - t) (0 \leqslant t \leqslant 1) \end{array}
$$

例2 计算 $\int_{C} |z - 1|^2 \mathrm{d}z$ ，其中 $C$ 是上半单位圆 $|z| = 1$ （逆时针方向）.

解 设 $C: z(t) = \mathrm{e}^{\mathrm{i}t}$ （ $0 \leqslant t \leqslant \pi$ ）， $z'(t) = \mathrm{i}\mathrm{e}^{\mathrm{i}t}$ 

$$
\begin{array}{r l} \int_ {C} | z - 1 | ^ {2} \mathrm{d} z & = \int_ {0} ^ {\pi} | e ^ {i t} - 1 | ^ {2} i e ^ {i t} \mathrm{d} t \\ & = \int_ {0} ^ {\pi} [ (\cos t - 1) ^ {2} + \sin^ {2} t ] i e ^ {i t} \mathrm{d} t \\ & = 2 i \int_ {0} ^ {\pi} (1 - \cos t) (\cos t + i \sin t) \mathrm{d} t \\ & = 2 i \int_ {0} ^ {\pi} [ \cos t - \cos^ {2} t + i (\sin t - \sin t \cos t) ] \mathrm{d} t \\ & = - i \pi - 4 = - 4 - i \pi \end{array}
$$

公式(3.3)对于计算复积分的值是非常重要的.首先,它使复变函数沿曲线C的复积分转化为在实区间上求一个复值函数(实部与虚部均为实值函数)的定积分;其次,不管我们如何选择曲线C的参数表示式,由定理(3.1)知,只要 $f(z)$ 在C上连续,则其结果相同.

例3 求 $\int_{C} \frac{1}{z - 2} \mathrm{d}z$ ，其中 $C$ 是中心在2、半径为1的上半圆周（逆时针方向）.

解 (i) 设 $C: z(t) = 2 + \mathrm{e}^{it}(0 \leqslant t \leqslant \pi)$ ，由定理3.1

$$
\because f (z) = \frac {1}{z - 2}
$$

$$
\begin{array}{r l} \therefore f [ z (t) ] & = \frac {1}{z (t) - 2} = \frac {1}{2 + \mathrm{e} ^ {\mathrm{i} t} - 2} = \mathrm{e} ^ {- \mathrm{i} t}, z ^ {\prime} (t) = \mathrm{i} \mathrm{e} ^ {\mathrm{i} t} \\ & \therefore \int_ {c} \frac {1}{z - 2} \mathrm{d} z = \int_ {0} ^ {\pi} \mathrm{e} ^ {- \mathrm{i} t} \cdot \mathrm{i} \mathrm{e} ^ {\mathrm{i} t} \mathrm{d} t = \pi \mathrm{i} \end{array}
$$

(ii) 如果 $C$ 的参数表示式选为

$$
C: z (t) = 2 + \mathrm{e} ^ {\mathrm{i} \pi t} \quad (0 \leqslant t \leqslant 1)
$$

此时 $\int_{C} \frac{1}{z - 2} \mathrm{d}z = \int_{0}^{1} \frac{1}{z(t) - 2} z'(t) \mathrm{d}t = \int_{0}^{1} \mathrm{e}^{-\mathrm{i}\pi t} \cdot \mathrm{i}\pi \mathrm{e}^{\mathrm{i}\pi t} \mathrm{d}t = \pi \mathrm{i}$ 

可见，(i)与(ii)结果是相同的.

复积分的性质

(1) 如果 $f(z)$ 与 $g(z)$ 在曲线 C 上可积，则它们的和在 C 上也可积，且

$$
\int_ {C} [ f (z) + g (z) ] \mathrm{d} z = \int_ {C} f (z) \mathrm{d} z + \int_ {C} g (z) \mathrm{d} z
$$

(2) 设 k 为复常数, $f(z)$ 在 C 上可积, 则常数可以提到积分记号外面, 即

$$
\int_ {C} k f (z) \mathrm{d} z = k \int_ {C} f (z) \mathrm{d} z
$$

(3) 设 $C = C_{1} + C_{2}(C_{1}$ 的终点是 $C_{2}$ 的起点), $f(z)$ 在 $C$ 上可积, 则

$$
\int_ {C} f (z) \mathrm{d} z = \int_ {C _ {1}} f (z) \mathrm{d} z + \int_ {C _ {2}} f (z) \mathrm{d} z
$$

且可推广到 C 是由有限段分段光滑曲线构成的情况.

(4) 设 $f(z)$ 在 C 上可积, $C^{-}$ 是 C 的反向曲线, 则

$$
\int_ {C ^ {-}} f (z) \mathrm{d} z = - \int_ {C} f (z) \mathrm{d} z
$$

(5) C 若有两种形式的参数化表示, $f(z)$ 在 C 上可积,

$$
\begin{array}{l l} {C: z = z _ {1} (t)} & {(\alpha_ {1} \leqslant t \leqslant \beta_ {1})} \\ {C: z = z _ {2} (t)} & {(\alpha_ {2} \leqslant t \leqslant \beta_ {2})} \end{array}
$$

则

$$
\int_ {a _ {1}} ^ {\beta_ {1}} f [ z _ {1} (t) ] z _ {1} ^ {\prime} (t) \mathrm{d} t = \int_ {a _ {2}} ^ {\beta_ {2}} f [ z _ {2} (t) ] z _ {2} ^ {\prime} (t) \mathrm{d} t
$$

(6) 如果 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在 $C$ 上连续（由定理3.1知， $f(z)$ 在 $C$ 上可积），则

$$
\left| \int_ {C} f (z) \mathrm{d} z \right| \leqslant M L
$$

其中 $L$ 是曲线 $C$ 的长度， $M = \max_{z \in C} |f(z)|$ .

例4 利用性质(6)，证明 $\left|\int_{C} \frac{1}{z^2 + 1} \mathrm{d}z\right| \leqslant \frac{1}{2\sqrt{5}}$ ，其中 $C$ 是 2 到

$2 + i$ 的直线段.

解 $|z^2 + 1| = |z - i| \cdot |z + i|$ , $|z - i|$ 与 $|z + i|$ 表示了曲线上的点 $z$ 分别到 $i$ 与 $-i$ 的距离（见图3-3）.

从几何上观察：当 $z \in C$ 时， $|z - i| \geqslant 2, |z + i| \geqslant \sqrt{5}$ ，因此有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/4ee1c937e8775389ded0f43d85866731285e2f8cab4ae5e1c38fbd1a26c6969b.jpg)



图3-3 $|z - i|$ 与 $|z + i|$


$$
\mid f (z) \mid = \left| \frac {1}{z ^ {2} + 1} \right| = \frac {1}{\mid z - i \mid \mid z + i \mid} \leqslant \frac {1}{2 \sqrt {5}} (= M), z \in C
$$

曲线长 $L = |2 + \mathrm{i} - 2| = 1$ ，所以

$$
\left| \int_ {c} \frac {1}{x ^ {2} + 1} d z \right| \leqslant M L = \frac {1}{2 \sqrt {5}} \cdot 1 = \frac {1}{2 \sqrt {5}}
$$

例5 证明 $\int_{C_1} z \mathrm{d}z = \int_{C_2} z \mathrm{d}z$ . 其中 $C_1$ 为连结 $-(1 + i)$ 到 $3 + i$ 的直线段（见图3-4）. $C_2$ 为连结 $-(1 + i)$ 到 $3 + i$ 的抛物线 $x = y^2 + 2y$ 上的一部分（见图3-5）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/37a097fd6d21e910bdc152501ef7b061624f4ecb1b4deb065fe871bd469fa3b3.jpg)



图3-4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/85abfcac970961a6ffce3365688e94ba84b89ea3af274f860f9f4464c5975ab9.jpg)



图3-5


证 $C_1$ 是连接 $-(1 + \mathrm{i})$ 与 $3 + \mathrm{i}$ 的直线段，它可在直线 $y = \frac{1}{2} x -$ 

$\frac{1}{2} (-1 \leqslant x \leqslant 3)$ 上截取而得，它的参数表示式

$$
C _ {1} \left\{ \begin{array}{l l} x (t) = t \\ y (t) = \frac {1}{2} (t - 1) \end{array} \right. (- 1 \leqslant t \leqslant 3)
$$

或 $C_1: z_1(t) = t + \frac{1}{2} (t - 1)\mathrm{i}\quad (-1 \leqslant t \leqslant 3)^{[\text{注} ]}$ 

$$
z _ {1} ^ {\prime} (t) = 1 + \frac {1}{2} \mathrm{i}
$$

$$
\begin{array}{r l} \int_ {C _ {1}} z \mathrm{d} z & = \int_ {- 1} ^ {3} \left[ t + \frac {1}{2} (t - 1) \mathrm{i} \right] \left(1 + \frac {1}{2} \mathrm{i}\right) \mathrm{d} t \\ & = \frac {1}{4} \int_ {- 1} ^ {3} [ (3 t + 1) + \mathrm{i} (4 t - 2) ] \mathrm{d} t = 4 + 2 \mathrm{i} \end{array}
$$

同理， $C_2$ 是以抛物线 $x = y^{2} + 2y$ 上截取 $-1\leqslant x\leqslant 3$ 上半段曲线，令 $y = t$ ， $x = t^2 +2t$ （ $-1\leqslant t\leqslant 1)$ 

$$
\begin{array}{r l} C _ {2}: z _ {2} (t) & = t ^ {2} + 2 t + \mathrm{i} t (- 1 \leqslant t \leqslant 1) \\ z _ {2} ^ {\prime} (t) & = 2 t + 2 + \mathrm{i} \\ \therefore \int_ {C _ {2}} z \mathrm{d} z & = \int_ {- 1} ^ {1} (t ^ {2} + 2 t + \mathrm{i} t) (2 t + 2 + \mathrm{i}) \mathrm{d} t \\ & = \int_ {- 1} ^ {1} [ (2 t ^ {3} + 6 t ^ {2} + 3 t) + \mathrm{i} (3 t ^ {2} + 4 t) ] \mathrm{d} t \\ & = \frac {1 2}{3} + \frac {6}{3} \mathrm{i} = 4 + 2 \mathrm{i} \end{array}
$$

所以有 $\int_{C_1} z \mathrm{d}z = \int_{C_2} z \mathrm{d}z$ ，得证.

例6 计算积分 $\int_{C} \overline{z} dz$ ，其中 $C: (i)$ 上半单位圆周（顺时针方向）（见图3-6(a)）；(ii) 是连接 $-1, -1 + i, 1 + i$ 与1的矩形的一部分（见图3-6(b)).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/c0b4b6e98e0065d6f6a6e0c56783ed97749f7b6668ef85361ad3b39808e48e7d.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/25a076775166a6c2dc6869c589043dba787dabce05b3fe01509d437e83534043.jpg)



(b)



图3-6 $C_1$ 与 $C_2$


解 $\because C^{-}_{1}:z_{1}(t) = \mathrm{e}^{\mathrm{i}t},0\leqslant t\leqslant \pi$ 

$$
\begin{array}{r l} \therefore C _ {1}: z (t) & = z _ {1} (\pi - t) = \mathrm{e} ^ {\mathrm{i} (\pi - t)} \\ & = - \cos t + \mathrm{i} \sin t (0 \leqslant t \leqslant \pi) \end{array}
$$

$$
\overline {{{z}}} (t) = - \cos t - \mathrm{i} \sin t, z ^ {\prime} (t) = \sin t + \mathrm{i} \cos t
$$

$$
\begin{array}{r l} \int_ {C _ {1}} \overline {{{z}}} \mathrm{d} z & = \int_ {0} ^ {\pi} \overline {{{z}}} (t) z ^ {\prime} (t) \mathrm{d} t = \int_ {0} ^ {\pi} (- \cos t - \mathrm{i} \sin t) (\sin t + \mathrm{i} \cos t) \mathrm{d} t \\ & = - \mathrm{i} \int_ {0} ^ {\pi} (\cos^ {2} t + \sin^ {2} t) \mathrm{d} t = - \pi \mathrm{i} \end{array}
$$

而 $C_2 = I_1 + I_2 + I_3$ ，其中

$$
\begin{array}{r l} {I _ {1}: z _ {1} (t) = - 1 + \mathrm{i} t} & {(0 \leqslant t \leqslant 1),} \\ {z _ {1} ^ {\prime} (t) = \mathrm{i},} \\ {\overline {{{z}}} _ {1} (t) = - 1 - \mathrm{i} t} \end{array}
$$

$$
I _ {2}: z _ {2} (t) = t + \mathrm{i} (- 1 \leqslant t \leqslant 1), z _ {2} ^ {\prime} (t) = 1, \overline {{{z}}} _ {2} (t) = t - \mathrm{i}
$$

$$
\begin{array}{r l} I _ {3}: z _ {3} (t) & = 1 + (1 - t) \mathrm{i} \quad (0 \leqslant t \leqslant 1), z _ {3} ^ {\prime} (t) = - \mathrm{i} \\ \overline {{{z}}} _ {3} (t) & = 1 - \mathrm{i} (1 - t) \end{array}
$$

$$
\begin{array}{r l} \therefore \int_ {C _ {2}} \overline {{z}} \mathrm{d} z & = \sum_ {k = 1} ^ {3} \int_ {I _ {k}} \overline {{z}} \mathrm{d} z = \int_ {0} ^ {1} - (1 + \mathrm{i} t) \cdot \mathrm{i} \mathrm{d} t + \int_ {- 1} ^ {1} (t - \mathrm{i}) \mathrm{d} t \\ & + \int_ {0} ^ {1} [ 1 - \mathrm{i} (1 - t) ] (- \mathrm{i}) \mathrm{d} t \\ & = \int_ {0} ^ {1} [ - \mathrm{i} + t - \mathrm{i} - (1 - t) ] \mathrm{d} t - 2 \mathrm{i} \\ & = \int_ {0} ^ {1} (- 2 \mathrm{i} + 2 t - 1) \mathrm{d} t - 2 \mathrm{i} = - 4 \mathrm{i} \end{array}
$$

由例5与例6可见，一个函数 $f(z)$ 在起点与终点相同的两曲线 $C_1$ 与 $C_2$ 上的积分值可以相等也可以不等.那么被积函数究竟要满足什么条件，才能使它在曲线上的积分值只与起点、终点有关而与路径无关呢？下面的柯西积分定理将回答这个问题.

## 2. 柯西(Cauchy)积分定理

定理3.2 柯西积分定理 设 $f(z)$ 在单连通区域 $D$ 内解析, $C$ 是 $D$ 内的一条简单闭曲线, 则

$$
\oint_ {c} f (z) \mathrm{d} z = 0\tag{3.4}
$$

如果附加条件： $f'(z)$ 在 C 及其内部是连续的，则定理的证明比较直接（可见参考书目[1]58页），更严格的证明不在这里介绍（可见参考书目[2]的古萨(Goursat)证明）.

由第二章知函数 $e^z, \sin z, \cos z, \operatorname{sh} z, \operatorname{ch} z$ 与 $z^n$ ( $n$ 为正整数) 及复多项式 $P_n(z)$ 都是整函数，它们具有连续的导数，所以在复平面 $\mathfrak{C}$ 上的任何简单闭曲线 $C$ 上的积分均为零，即

$$
\oint_ {C} \mathrm{e} ^ {z} \mathrm{d} z = 0, \oint_ {C} P _ {n} (z) \mathrm{d} z = 0, \dots
$$

推论1 如果函数 $f(z)$ 在单连通区域 $D$ 内解析, 则 $f(z)$ 在 $D$ 内的任意分段光滑曲线 $C$ 上的积分与路径无关, 只与 $C$ 的起点、终

点有关.

推论2（柯西定理推广到多连通区域上）设函数 $f(z)$ 在多连通区域 $D$ 及其边界曲线 $C$ 上解析，则

$$
\int_ {C} f (z) \mathrm{d} z = 0\tag{3.5}
$$

其中 C 是多连通区域 D 的边界. 设 $C_{0}, C_{1}, C_{2}, \cdots, C_{n}$ 均为逆时针方向闭曲线， $C_{k}(k=1,2,\cdots,n)$ 在 $C_{0}$ 的内部，且 $C_{k}(k=1,2,\cdots,n)$ 互不包含、互不相交，则 D 的边界为 $C = C_{0} + C_{1}^{-} + C_{2}^{-} + \cdots + C_{n}^{-}$ （见图 3-7）. 那么 (3.5) 式即为

$$
\begin{array}{r l} 0 & = \int_ {C} f (z) \mathrm{d} z \\ & = \oint_ {C _ {0}} f (z) \mathrm{d} z + \sum_ {k = 1} ^ {n} \oint_ {C _ {k} ^ {-}} f (z) \mathrm{d} z \\ & = \oint_ {C _ {0}} f (z) \mathrm{d} z - \sum_ {k = 1} ^ {n} \oint_ {C _ {k}} f (z) \mathrm{d} z \\ & \therefore \oint_ {C _ {0}} f (z) \mathrm{d} z = \sum_ {k = 1} ^ {n} \oint_ {C _ {k}} f (z) \mathrm{d} z \end{array} \tag {3-7}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/e6eaffa71d339200e2f8f7f9cddcfec639af492a14d90333d5ec09e681cfc893.jpg)



图3-7 多连通区域 $D$ ，边界曲线


$$
C = C _ {0} + \sum_ {k = 1} ^ {n} C _ {k} ^ {-}\tag{3.6}
$$

当 $k = 1$ 时，有形变公式

$$
\oint_ {C _ {0}} f (z) \mathrm{d} z = \oint_ {C _ {1}} f (z) \mathrm{d} z\tag{3.7}
$$

例7 设 $f(z) = u(r, \theta) + \mathrm{i}v(r, \theta)$ 对所有 $z \in \mathfrak{C}(z = r\mathrm{e}^{\mathrm{i}\theta})$ 解析，证明

$$
\int_ {0} ^ {2 \pi} [ u (r, \theta) \cos \theta - v (r, \theta) \sin \theta ] \mathrm{d} \theta = 0
$$

证 设 $f(z)$ 沿着闭曲线 $|z|=1$ 的积分, $C: |z|=1$ 的参数表

示式

$$
C: z (t) = \mathrm{e} ^ {\mathrm{i} \theta} \quad 0 \leqslant \theta \leqslant 2 \pi
$$

由柯西积分定理知

$$
\begin{array}{r l} 0 & = \oint_ {| z | = 1} f (z) \mathrm{d} z = \int_ {0} ^ {2 \pi} [ u (r, \theta) + \mathrm{i} v (r, \theta) ] \mathrm{i} [ \cos \theta + \mathrm{i} \sin \theta ] \mathrm{d} \theta \\ & = \mathrm{i} \int_ {0} ^ {2 \pi} [ u (r, \theta) \cos \theta - v (r, \theta) \sin \theta ] \mathrm{d} \theta \\ & - \int_ {0} ^ {2 \pi} [ u (r, \theta) \sin \theta + v (r, \theta) \cos \theta ] \mathrm{d} \theta \\ & \therefore \int_ {0} ^ {2 \pi} [ u (r, \theta) \cos \theta - v (r, \theta) \sin \theta ] \mathrm{d} \theta = 0 \end{array}
$$

定理3.3（原函数定理）设 $f(z)$ 在单连通区域 $D$ 内解析， $z_0$ 是 $D$ 内一个固定点， $C$ 是 $D$ 内以 $z_0$ 为起点、 $z$ 为终点的任意曲线，则由

$$
F (z) = \int_ {C} f (\zeta) \mathrm{d} \zeta = \int_ {z _ {0}} ^ {z} f (\zeta) \mathrm{d} \zeta\tag{3.8}
$$

给出的函数 $F(z)$ 在 $D$ 内解析，且有

$$
F ^ {\prime} (z) = f (z) (z \in D)\tag{3.9}
$$

证 由定理3.2(柯西积分定理)推论1可知 $f(z)$ 在 $C$ 上的积分与路径无关，只与起点、终点有关，所以 $F(z)$ 是积分上限 $z$ 的函数

$$
F (z) = \int_ {z _ {0}} ^ {z} f (\zeta) \mathrm{d} \zeta
$$

设 z 为 D 内任取的一点，选取 $\Delta z$ 充分小，使点 $z + \Delta z \in D$ ，

$$
\begin{array}{r l} F (z + \Delta z) - F (z) & = \int_ {z _ {0}} ^ {z + \Delta z} f (\zeta) \mathrm{d} \zeta - \int_ {z _ {0}} ^ {z} f (\zeta) \mathrm{d} \zeta \\ & = \int_ {C _ {2}} f (\zeta) \mathrm{d} \zeta - \int_ {C _ {1}} f (\zeta) \mathrm{d} \zeta \end{array}
$$

$$
= \int_ {C} f (\zeta) \mathrm{d} \zeta = \int_ {z} ^ {z + \Delta z} f (\zeta) \mathrm{d} \zeta
$$

其中 C 是连接 z 与 $z + \Delta z$ 的直线段，且落在 D 内； $C_{1}$ 与 $C_{2}$ 分别是 D

内连接 $z_0$ 到 $z$ 与 $z_0$ 到 $z + \Delta z$ 的曲线，

见图3-8.

因为 $f(z)$ 在 $z$ 点连续，所以对于任意给定的 $\varepsilon > 0$ ，存在 $\delta > 0$ ，使当 $|\zeta - z| < \delta$ 时， $|f(\zeta) - f(z)| < \varepsilon$ 成立. 取 $|\Delta z| < \delta$ ，则有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/b0726949074744d6d42309448144b833775ebab9b799417f339bde53daa3d0e2.jpg)


$$
C ^ {-}, C _ {1} ^ {-}
$$

$$
\begin{array}{r l} & {\left| \frac {F (z + \Delta z) - F (z)}{\Delta z} - f (z) \right| \qquad \text {图3-8} C _ {2} \text {与} C ^ {-}} \\ & {\qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \text {形成一个}} \\ & {= \left| \int_ {z} ^ {z + \Delta z} f (\zeta) \mathrm{d} \zeta - \int_ {z} ^ {z + \Delta z} f (z) \mathrm{d} \zeta \right| \frac {1}{| \Delta z |}} \\ & {= \frac {1}{| \Delta z |} \left| \int_ {z} ^ {z + \Delta z} [ f (\zeta) - f (z) ] \mathrm{d} \zeta \right| \leqslant \frac {1}{| \Delta z |} \cdot \varepsilon \cdot | \Delta z | = \varepsilon} \\ & {\text {即} F ^ {\prime} (z) = f (z) (z \in D)} \end{array}
$$

如果在区域 $D$ 内有 $G'(z) = f(z)$ , 则称 $G(z)$ 为 $f(z)$ 的一个原函数, 所以由(3.8)式定义的变上限函数 $F(z)$ 也是 $f(z)$ 在 $D$ 内的一个原函数.

推论1 $f(z)$ 的任意原函数 $G(z)$ 与(3.8)式定义的变上限函数 $F(z)$ 只差一个常数，即

$$
G (z) = F (z) + C = \int_ {z _ {0}} ^ {z} f (\zeta) \mathrm{d} \zeta + C\tag{3.10}
$$

推论2 设 $f(z)$ 在单连通区域 $D$ 内解析, $G(z)$ 是 $f(z)$ 的一个原函数, 则

$$
\int_ {C} f (z) \mathrm{d} z = G (z _ {1}) - G (z _ {0})\tag{3.11}
$$

其中 C 是连接 D 内 $z_{0}$ 和 $z_{1}$ 的且落在 D 内的光滑曲线.

例8 设 $f'(z)$ 与 $g'(z)$ 对所有的 $z$ 解析，证明：

$$
\int_ {z _ {1}} ^ {z _ {2}} f (z) g ^ {\prime} (z) \mathrm{d} z = f (z _ {2}) g (z _ {2}) - f (z _ {1}) g (z _ {1}) - \int_ {z _ {1}} ^ {z _ {2}} f ^ {\prime} (z) g (z) \mathrm{d} z
$$

证 因为 $f'(z), g'(z)$ 在全平面解析，所以

$$
F (z) = f (z) g (z)
$$

在 $\mathfrak{C}$ 上解析，且

$$
F ^ {\prime} (z) = [ f (z) g (z) ] ^ {\prime} = f (z) g ^ {\prime} (z) + f ^ {\prime} (z) g (z)
$$

由定理3.3推论2的公式(3.11)

$$
\begin{array}{r l} \int_ {z _ {1}} ^ {z _ {2}} [ f (z) g ^ {\prime} (z) + f ^ {\prime} (z) g (z) ] \mathrm{d} z & = [ f (z) g (z) ] _ {z _ {1}} ^ {z _ {2}} \\ & = f (z _ {2}) g (z _ {2}) - f (z _ {1}) g (z _ {1}) \end{array}
$$

所以有

$$
\int_ {z _ {1}} ^ {z _ {2}} f (z) g ^ {\prime} (z) \mathrm{d} z = f (z _ {2}) g (z _ {2}) - f (z _ {1}) g (z _ {1}) - \int_ {z _ {1}} ^ {z _ {2}} f ^ {\prime} (z) g (z) \mathrm{d} z
$$

例9 设 $D = \{r\mathrm{e}^{\mathrm{i}\theta}; r > 0$ 与 $-\pi < \theta < \pi\}$ 是单连通区域， $C$ 是连接 $D$ 内两点 $z_{1}$ 到 $z_{2}$ 的光滑曲线，求 $\int_{C} \frac{1}{z} dz$ 的值.

解 因为对数主支 $F(z) = \ln z$ 在 $D$ 内解析，且 $F'(z) = (\ln z)' = \frac{1}{z}$ ，所以有

$$
\int_ {C} \frac {1}{z} d z = (\ln z) \left| _ {z _ {1}} ^ {z _ {2}} = \ln z _ {2} - \ln z _ {1} \right.
$$

## 3. 柯西积分公式与高阶导数的柯西积分公式

复变函数理论中的重要结果之一就是著名的“柯西积分公式”，它是解析函数的一种积分表达式，也是求围道积分的一个有力工具.

定理3.4（柯西积分公式）设 $f(z)$ 在单连通区域 $D$ 内解析， $C$ 是 $D$ 内的简单闭曲线， $z_0$ 在 $C$ 内部，则

$$
f (z _ {0}) = \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {f (z)}{z - z _ {0}} \mathrm{d} z\tag{3.12}
$$

或

$$
\oint_ {C} \frac {f (z)}{z - z _ {0}} \mathrm{d} z = 2 \pi \mathrm{i} f (z _ {0})\tag{3.12)'}
$$

(证明见参考书目[1])

例10 计算积分 $\oint_{C} \frac{\sin z}{4z + \pi} dz$ ，其中 $C$ 是 $|z| = 1$ 逆时针方向.

解

$$
\begin{array}{r l} \oint_ {C} \frac {\sin z}{4 z + \pi} \mathrm{d} z & = \frac {1}{4} \oint_ {| z | = 1} \frac {\sin z}{z - \left(- \frac {\pi}{4}\right)} \mathrm{d} z \\ & = \frac {1}{4} \cdot 2 \pi \mathrm{i} \sin \left(- \frac {\pi}{4}\right) = - \frac {\sqrt {2}}{4} \pi \mathrm{i} \end{array}
$$

例11 计算积分 $\oint_{C} \frac{1}{4z^2 + 4z - 3} \mathrm{d}z$ ，其中 $C$ 为

(a) $|z| = 1$ ，逆时针方向；

(b) $\left|z + \frac{3}{2}\right| = 1$ ，逆时针方向；

(c) $|z| = 3$ ，逆时针方向.

解

$$
\begin{array}{r l} \frac {1}{4 z ^ {2} + 4 z - 3} & = \frac {1}{(2 z - 1) (2 z + 3)} \\ & = \frac {1}{4} \frac {1}{(z - 1 / 2) (z + 3 / 2)} \\ & = \frac {1}{8} \left(\frac {1}{z - 1 / 2} - \frac {1}{z + 3 / 2}\right) \end{array}
$$

$$
\begin{array}{r l} \oint_ {| z | = 1} \frac {1}{4 z ^ {2} + 4 z - 3} \mathrm{d} z & = \frac {1}{8} \left(\oint_ {| z | = 1} \frac {1}{z - 1 / 2} \mathrm{d} z - \oint_ {| z | = 1} \frac {1}{z + 3 / 2} \mathrm{d} z\right) \\ & = \frac {1}{8} \cdot 2 \pi \mathrm{i} = \frac {\pi \mathrm{i}}{4}; \end{array} \tag {a}
$$

$$
\begin{array}{r l} \oint_ {| z + \frac {3}{2} | = 1} \frac {1}{4 z ^ {2} + 4 z - 3} \mathrm{d} z & = \frac {1}{8} \left[ \oint_ {| z + \frac {3}{2} | = 1} \frac {1}{z - 1 / 2} \mathrm{d} z \right. \\ & \left. - \oint_ {| z + \frac {3}{2} | = 1} \frac {1}{z + 3 / 2} \mathrm{d} z \right] \\ & = - \frac {1}{8} 2 \pi \mathrm{i} = - \frac {\pi \mathrm{i}}{4}; \end{array}\tag{b}
$$

$$
\begin{array}{r l} \oint_ {| z | = 3} \frac {1}{4 z ^ {2} + 4 z - 3} \mathrm{d} z & = \frac {1}{8} \left[ \oint_ {| z | = 3} \frac {1}{z - 1 / 2} \mathrm{d} z - \oint_ {| z | = 3} \frac {1}{z + 3 / 2} \mathrm{d} z \right] \\ & = \frac {1}{8} (2 \pi \mathrm{i} - 2 \pi \mathrm{i}) = 0. \end{array} \tag {c}
$$

下面的引理是关于含参变量的积分如何在积分符号下求导的一般性结果,这在微积分中已作介绍,此处不再证明.

引理 设 $D$ 是一个单连通区域， $I: \alpha \leqslant t \leqslant \beta$ 是一个实数区间， $f(z, t)$ 与 $f_z(z, t)$ 在 $D$ 内与 $I$ 上关于 $z$ 与 $t$ 连续，则

$$
F (z) = \int_ {a} ^ {\beta} f (z, t) \mathrm{d} t
$$

在 $D$ 内解析，且有

$$
F ^ {\prime} (z) = \int_ {a} ^ {\beta} f _ {z} (z, t) \mathrm{d} t
$$

下面用引理来证明 $f(z)$ 关于 n 阶导数的积分表达式.

定理3.5（高阶导数的柯西积分公式）设 $f(z)$ 在单连通区域 $D$ 内解析， $C$ 是 $D$ 内的简单闭曲线。如果 $z$ 是 $C$ 内部的一点，则

$$
f ^ {(n)} (z) = \frac {n !}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (\zeta)}{(\zeta - z) ^ {n + 1}} \mathrm{d} \zeta \quad (n = 1, 2, \dots)\tag{3.13}
$$

或

$$
\oint_ {C} \frac {f (\zeta)}{(\zeta - z) ^ {n + 1}} \mathrm{d} \zeta = \frac {2 \pi \mathrm{i}}{n !} f ^ {(n)} (z)\tag{3.13)'}
$$

证 我们只证 $n = 1$ 的情况. 将曲线 $C$ 以参数化表示

$$
C: \zeta = \zeta (t) \quad (\alpha \leqslant t \leqslant \beta)
$$

$$
\mathrm{d} \zeta = \zeta^ {\prime} (t) \mathrm{d} t
$$

由定理3.4，

$$
f (z) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (\zeta)}{\zeta - z} \mathrm{d} \zeta = \frac {1}{2 \pi \mathrm{i}} \int_ {a} ^ {\beta} \frac {f [ \zeta (t) ]}{\zeta (t) - z} \zeta^ {\prime} (t) \mathrm{d} t
$$

记右边被积函数是两个变量 $z$ 与 $t$ 的函数：

$$
f (z, t) = \frac {f [ \zeta (t) ] \zeta^ {\prime} (t)}{\zeta (t) - z}, f _ {z} (z, t) = \frac {f [ \zeta (t) ] \zeta^ {\prime} (t)}{(\zeta (t) - z) ^ {2}}
$$

利用引理

$$
f ^ {\prime} (z) = \frac {1}{2 \pi i} \int_ {a} ^ {\beta} \frac {f [ \zeta (t) ] \zeta^ {\prime} (t)}{[ \zeta (t) - z ] ^ {2}} d \zeta = \frac {1}{2 \pi i} \oint_ {C} \frac {f (\zeta)}{(\zeta - z) ^ {2}} d \zeta
$$

由 $n = 1$ 的情况, 可对 $f'$ 用同样的推断得出 $n = 2$ 时的表达式 (3.13); 然后利用数学归纳法可证明对于任何 $n$ , 公式 (3.13) 都成立.

推论 1 设 $f(z)$ 在区域 D 内解析，则 $f'$ ， $f''$ ，…， $f^{(n)}$ 存在，且在 D 中解析.

推论2 设 $u$ 是 $D$ 内的调和函数, 则 $u$ 关于 $x, y$ 的各级偏导数 $u_x, u_y, u_{xx}, u_{yy}$ 与 $u_{xy}$ 存在, 且也在 $D$ 内调和.

例 12 勒让德(Legendre)多项式由

$$
P _ {n} (z) = \frac {1}{2 ^ {n} n !} \frac {\mathrm{d} ^ {n}}{\mathrm{d} z ^ {n}} [ (z ^ {2} - 1) ^ {n} ]
$$

定义,利用高阶导数的柯西积分公式证明

$$
P _ {n} (z) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {(\zeta^ {2} - 1) ^ {n}}{2 ^ {n} (\zeta - z) ^ {n + 1}} \mathrm{d} \zeta
$$

其中 C 是复平面 $\mathfrak{C}$ 上的简单闭曲线，z 在 C 的内部.

证 设 $f(\zeta) = (\zeta^2 - 1)^n$ 是一个整函数, $C$ 是复平面 $\mathfrak{C}$ 上的简单闭曲线, $z$ 为 $C$ 内一点, 则由公式(3.13)知

$$
f ^ {(n)} (z) = \frac {n !}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (\zeta)}{(\zeta - z) ^ {n + 1}} \mathrm{d} \zeta = \frac {n !}{2 \pi \mathrm{i}} \oint_ {C} \frac {(\zeta^ {2} - 1) ^ {n}}{(\zeta - z) ^ {n + 1}} \mathrm{d} \zeta
$$

而等式左边

$$
f ^ {(n)} (z) = \frac {\mathrm{d} ^ {n}}{\mathrm{d} z ^ {n}} [ (z ^ {2} - 1) ^ {n} ] = 2 ^ {n} \cdot n! P _ {n} (z)
$$

: 

$$
2 ^ {n} \cdot n! P _ {n} (z) = \frac {n !}{2 \pi \mathrm{i}} \oint_ {C} \frac {(\zeta^ {2} - 1) ^ {n}}{(\zeta - z) ^ {n + 1}} \mathrm{d} \zeta
$$

$$
P _ {n} (z) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {(\zeta^ {2} - 1) ^ {n}}{2 ^ {n} (\zeta - z) ^ {n + 1}} \mathrm{d} \zeta
$$

## 4. 莫累拉(Morera)定理与柳维尔(Liouville)定理及其应用

定理3.6（Morera定理）设 $f(z)$ 在单连通区域 $D$ 内连续，如果对于 $D$ 内任意闭曲线 $C$ 上有

$$
\oint_ {c} f (z) \mathrm{d} z = 0
$$

则 $f(z)$ 在 $D$ 内解析.

证 先证明由(3.8)式所定义的积分 $F(z) = \int_{z_0}^z f(\zeta)\mathrm{d}\zeta$ (其中 $z_0$ 是 $D$ 内固定点， $z \in D$ ) 与路径的无关性.

如果 $C_1$ 与 $C_2$ 是任意两条具有同样起点 $z_0$ 与终点 $z$ 的 $D$ 内曲线，那么 $C_1$ 与 $C_2^-$ 便形成一条 $D$ 内的闭曲线 $C = C_1 + C_2^-$ .

由已知条件

即

$$
\begin{array}{r l} 0 = \oint_ {C} f (\zeta) \mathrm{d} \zeta & = \int_ {C _ {1}} f (\zeta) \mathrm{d} \zeta + \int_ {C _ {2} ^ {-}} f (\zeta) \mathrm{d} \zeta = \int_ {C _ {1}} f (\zeta) \mathrm{d} \zeta - \int_ {C _ {2}} f (\zeta) \mathrm{d} \zeta \\ & \quad \int_ {C _ {1}} f (\zeta) \mathrm{d} \zeta = \int_ {C _ {2}} f (\zeta) \mathrm{d} \zeta \end{array}
$$

这说明积分 $F(z) = \int_{z_0}^{z}f(\zeta)\mathrm{d}\zeta$ 与路径无关，它是积分上限的函数.

又因为已知 $f(z)$ 在 $D$ 内解析，所以必连续.那么对于预先任意给定的 $\varepsilon >0$ ，存在 $\delta >0$ ，当 $|\zeta -z| <   \delta$ 时， $|f(\zeta) - f(z)| <   \varepsilon$ 成立.

与定理3.3的证明一样，可以证得 $F^{\prime}(z) = f(z)(z\in D)$ ，因此 $F(z)$ 在 $D$ 内解析.由定理3.5推论1知 $F''(z)$ 在 $D$ 内也解析，而 $F''(z) = f'(z)(z\in D)$ ，证明了 $f(z)$ 在 $D$ 内的解析性.

定理3.7（积分平均值定理）设 $f(z)$ 在包含闭圆 $C = \{z; |z - z_0| = R\}$ 的单连通区域 $D$ 内解析，则

$$
f (z _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + R e ^ {i \theta}) d \theta\tag{3.14}
$$

定理3.8（最大模原理）设 $f(z)$ 是 $D$ 内不恒为常数的解析函数，则 $\left|f(z)\right|$ 的最大值不能在 $D$ 内取到.

证 假设存在点 $z_0 \in D$ ，使得

$$
\mid f (z) \mid \leqslant \mid f (z _ {0}) \mid\tag{i}
$$

对所有 $z \in D$ 成立（即 $|f(z)|$ 的最大值在 $z_0 \in D$ 点取到）.

设 $C_0 = \{z; |z - z_0| = R\} \subset D$ ，由定理3.7有

$$
\begin{array}{r l} | f (z _ {0}) | = & \left| \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + r e ^ {i \theta}) d \theta \right| \leqslant \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (z _ {0} + r e ^ {i \theta}) | d \theta \\ & (0 \leqslant r \leqslant R) \end{array}\tag{ii}
$$

我们可以把 $f(z) = f(z_0 + r\mathrm{e}^{\mathrm{i}\theta})$ 看作实变量 $\theta$ 的实值函数，由(i)知

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (z _ {0} + r e ^ {i \theta}) | d \theta \leqslant \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (z _ {0}) | d \theta = | f (z _ {0}) |\tag{iii}
$$

联合(ii)与(iii)得等式

$$
\mid f (z _ {0}) \mid = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \mid f (z _ {0} + r e ^ {i \theta}) \mid d \theta \quad (0 \leqslant r \leqslant R)
$$

亦即

$$
\int_ {0} ^ {2 \pi} (| f (z _ {0}) | - | f (z _ {0} + r e ^ {i \theta}) |) d \theta = 0 \quad (0 \leqslant r \leqslant R)\tag{iv}
$$

在实函数理论中,如果一个非负连续函数在一个区间上的积分

值是零,则该函数必恒为零,因此由(iv)式可知

$$
\mid f (z _ {0}) \mid = \mid f (z _ {0} + r e ^ {i \theta}) \mid
$$

对于 $0 \leqslant r \leqslant R, 0 \leqslant \theta \leqslant 2\pi$ 成立.

如果一个函数的模为常数,则表明了该函数为常数[见第二章习题解答第9题(2)],即

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/991b74a1f078438fda0d82adca5c5a6623132412c7deaca9c945211c16d3d560.jpg)



图 3-9 覆盖曲线 C 的圆盘 $D_{k}(k=0,1,2,\cdots,n)$ 链


$$
f (z) = f (z _ {0}) \quad z = \{z; | z - z _ {0} | \leqslant R \} \in D _ {0}\tag{v}
$$

设 z 是 D 内的任意点，C 是 D 内连接 $z_{0}$ 与 z 的光滑曲线。记 C 到 D 的边界为 2d，于是在 C 上嵌入分点 $z_{0}, z_{1}, z_{2}, \cdots, z_{n-1}, z_{n} = z$ ，使 $\left|z_{k} - z_{k-1}\right| < d (k = 1, 2, \cdots, n)$ ，以 $z_{k} (k = 0, 1, 2, \cdots, n)$ 为中心、d 为半径作圆 $C_{k} = \{z; \left|z - z_{k}\right| = d\}$ ，此时圆盘 $D_{k} = \{z; \left|z - z_{k}\right| \leqslant d\} (k = 0, 1, 2, \cdots, n)$ 落在 D 内且全部覆盖曲线 C（它是一个有限覆盖）（见图 3-9）。因为每个 $D_{k-1}$ 包含了下一个圆盘 $D_{k}$ 的中心 $z_{k}$ ，即 $z_{1}$ 落在 $D_{0}$ 内， $z_{2}$ 落在 $D_{1}$ 内……由上面已证得(v)

$$
f (z) = f (z _ {0}) \quad (z \in D _ {0})
$$

因为 $z_{1} \in D_{0}$ , 所以 $f(z_{1}) = f(z_{0})$ , 即最大模 $|f(z)|$ 在 $z_{1} \in D_{1}$ 处达到.

与上面同样方法可证得 $f(z) = f(z_{1}) = f(z_{0})(z\in D_{1})$ ，依此类推有限次得

$$
f (z) = f \left(z _ {k}\right) = f \left(z _ {k - 1}\right) (k = 1, 2, \dots , n) \quad \left(z \in D _ {k}\right)
$$

因此 $f(z_{n}) = f(z) = f(z_{0})$ ，由于 $\pmb{z}$ 的任意性，所以 $f(z)$ 在 $D$ 内恒为常数.这与定理的假设矛盾，证毕．最大模原理有时也可叙述成下面较弱的形式.

定理 3.7' （最大模原理）设 $f(z)$ 在有界区域 D 上解析且不恒为常数。如果 $f(z)$ 在 $\overline{D}$ 上连续，设 M 是 $|f(z)|$ 在 $\overline{D}$ 上的最大值，则它只能在边界上达到。

（最小模原理）设 $f(z)$ 是 $D$ 内不恒为常数的解析函数，如果对于所有的 $z \in D$ 有 $|f(z)| \geqslant m (m > 0)$ ，则 $|f(z)|$ 在 $D$ 内任何点处都不能达到最小值 $m$ 。

例13 设 $f(z) = az + b$ ，其中区域 $D = \{z; |z| < 1\}$ ，于是 $f(z)$ 在闭圆 $\overline{D} = \{z; |z| \leqslant 1\}$ 上连续，证明

$$
\max _ {| z | \leqslant 1} | f (z) | = | a | + | b |
$$

并找出在 $D$ 的边界 $C = \{z; |z| = 1\}$ 上取到 $|f(z)|$ 最大值的点.

解 由定理 $3.7'$ 知 $|f(z)|$ 的最大值在 $D$ 的边界 $C = \{z; |z| = 1\}$ 上一点处达到，设这点为 $z_0 = \mathrm{e}^{\mathrm{i}\theta_0}$ . 在 $z \in \overline{D} = \{z; |z| \leqslant 1\}$ 时， $|f(z)| = |az + b| \leqslant |az| + |b| = |a| + |b|$ ，即 $M = |a| + |b|$ .

选取 $z_0 = \mathrm{e}^{\mathrm{i}\theta_0}$ ，其中取 $\theta_0 = \mathrm{Arg}b - \mathrm{Arg}a$ .此时

$$
\operatorname{Arg} \left(a z _ {0}\right) = \operatorname{Arg} a + \operatorname{Arg} z _ {0} = \operatorname{Arg} a + (\operatorname{Arg} b - \operatorname{Arg} a) = \operatorname{Arg} b
$$

所以，当向量 $az_0$ 与向量 $b$ 落在过原点的同一射线上时，有

$$
\mid a z _ {0} + b \mid = \mid a z _ {0} \mid + \mid b \mid = \mid a \mid + \mid b \mid .
$$

定理3.8（柯西不等式）设 $f(z)$ 在包含圆 $C = \{z; |z - z_0| = R\}$ 的单连通区域 $D$ 内解析，如果对于所有的 $z \in C$ 有 $|f(z)| \leqslant M$ ，则

$$
\mid f ^ {(n)} (z _ {0}) \mid \leqslant \frac {n ! M}{R ^ {n}} \quad (n = 1, 2, \dots)\tag{3.15}
$$

定理 3.9 （柳维尔定理）有界整函数必为常数.

定理 3.10 （代数学基本定理）设 $P(z)$ 是 z 的 n 次多项式 $P(z) = a_{0} + a_{1}z + \cdots + a_{n}z^{n}$ ，其中 $a_{k}(k = 0, 1, \cdots, n)$ 为复常数， $a_{n} \neq 0$ (n 为正整数)，则 $P(z)$ 至少有一个零点.

(定理 3.8,3.9,3.10 的证明见参考书目[1])

推论 设 $P(z)$ 为一个 $n$ 次多项式, 则 $P(z)$ 能够被表示成 $n$ 个线性因子的乘积, 即

$$
P (z) = A (z - z _ {1}) (z - z _ {2}) \dots (z - z _ {n})
$$

其中 $z_{1}, z_{2}, \cdots, z_{n}$ 是 $P(z)$ 的零点，A 为复常数.

例14 求 $F(z) = \sin z$ 在矩形闭区域

$$
R = \left\{z = x + \mathrm{i} y; 0 \leqslant x \leqslant {\frac {\pi}{2}} \text {与} 0 \leqslant y \leqslant 2 \right\}
$$

上的最大模.

解 因为 $F(z) = \sin z$ 在 $\mathfrak{C}$ 上解析, 所以在 $R$ 上解析.

由(2.24)式知 $|\sin z|^2 = \sin^2 x + \mathrm{sh}^2 y$ ，因为 $\mathrm{sh}y = \frac{\mathrm{e}^y - \mathrm{e}^{-y}}{2}$ ， $(\mathrm{sh}y)' = \mathrm{ch}y > 0$ ，所以 $\mathrm{sh}y$ 为单调增函数，则

$$
\mathrm{sh} ^ {2} y \leqslant \mathrm{sh} ^ {2} 2 \quad (0 \leqslant y \leqslant 2)
$$

又因为

$$
\sin^ {2} x \leqslant 1 (0 \leqslant x \leqslant \frac {\pi}{2})
$$

所以

$$
\max _ {z \in R} | \sin z | = \sqrt {1 + \mathrm{sh} ^ {2} 2}
$$

例15 设 $f(z)$ 在圆 $D = \{z; |z| < 5\}$ 内解析，在圆周曲线 $C = \{z; |z - 1| = 3\}$ 上 $|f(z)| < 10$ ，求 $|f^{(3)}(1)|$ 的最大值.

解 因为 $C$ 及其内部区域 $R = \{z; |z - 1| \leqslant 3\} \subset D$ , 所以 $f(z)$ 在 $R$ 上解析, 当 $z \in C = \{z; |z - 1| = 3\}$ 时, $|f(z)| < 10$ . 由于 $|f(z)|$ 的最大值必在边界上达到, 那么对于 $\zeta \in C$ , 必有 $|f(\zeta)| \leqslant 10$ . 由高阶导数的柯西积分公式 (3.13) 知

$$
f ^ {(3)} (1) = \frac {3 !}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (\zeta)}{(\zeta - 1) ^ {4}} \mathrm{d} \zeta
$$

C 的参数表示式为： $\zeta(\theta)=1+3\mathrm{e}^{\mathrm{i}\theta}(0\leqslant\theta\leqslant2\pi)$ ,

$$
\begin{array}{r l} | f ^ {(3)} (1) | & = \left| \frac {3 !}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {f (1 + 3 \mathrm{e} ^ {\mathrm{i} \theta})}{(3 \mathrm{e} ^ {\mathrm{i} \theta}) ^ {4}} \cdot 3 \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta \right| \\ & = \frac {3}{\pi} \left| \int_ {0} ^ {2 \pi} \frac {f (1 + 3 \mathrm{e} ^ {\mathrm{i} \theta})}{3 ^ {3} \mathrm{e} ^ {3 \mathrm{i} \theta}} \mathrm{d} \theta \right| \leqslant \frac {3}{\pi} \frac {1 0}{3 ^ {3}} \cdot 2 \pi = \frac {2 0}{9} \end{array}
$$

例16 设 $f(z)$ 是整函数且对所有 $z$ , 有 $|f(z)| \leqslant M |z|$ 成立, 证明 $f''(z) = 0 (z \in \mathfrak{C})$ , 其中 $M$ 为正实数.

证 对于任意的 $z \in \mathfrak{C}$ , 作 $C_R = \{\zeta; |\zeta - z| = R\} (R > 0)$ , 其参数表示式为 $C_R: \zeta(\theta) = z + Re^{i\theta} (0 \leqslant \theta \leqslant 2\pi)$ , 则 $f(z)$ 在 $C_R$ 及其内部解析. 由定理3.5的(3.13)式

$$
\begin{array}{r l}| f ^ {\prime \prime} (z) |&= \left| \frac {2}{2 \pi \mathrm{i}} \oint_ {C _ {R}} \frac {f (\zeta)}{(\zeta - z) ^ {3}} \mathrm{d} \zeta \right| = \frac {1}{\pi} \left| \int_ {0} ^ {2 \pi} \frac {f (z + R e ^ {\mathrm{i} \theta})}{(R e ^ {\mathrm{i} \theta}) ^ {3}} R i e ^ {\mathrm{i} \theta} \mathrm{d} \theta \right|\\&\leqslant \frac {1}{\pi} \int_ {0} ^ {2 \pi} \left| \frac {f (z + R e ^ {\mathrm{i} \theta})}{(R e ^ {\mathrm{i} \theta}) ^ {3}} \cdot R e ^ {\mathrm{i} \theta} \right| \mathrm{d} \theta\\&\leqslant \frac {1}{\pi} \frac {M | z + R e ^ {\mathrm{i} \theta} |}{R ^ {2}} \cdot 2 \pi \rightarrow 0 (R \rightarrow + \infty)\end{array}
$$

由于 z 的任意性, 所以有 $f''(z) = 0 (z \in \mathfrak{C})$ .

## 【思考题及解答】

1. 复积分 $\int_{C} f(z) \mathrm{d}z$ 中, $C$ 是连接 $a, b$ 两点的有向曲线, 我们能否把积分写成 $\int_{a}^{b} f(z) \mathrm{d}z$ 的形式? 为什么? 什么情况下可以用这样的写法来代替?

答 不能. 只有当 $f(z)$ 在包含有向曲线 $C$ (连接 $a, b$ 两点的有向曲线) 的单连通区域 $D$ 内解析时, 才能把积分 $\int_{C} f(z) \mathrm{d}z$ 写成 $\int_{a}^{b} f(z) \mathrm{d}z$ 的形式. 因为此时该积分值只与曲线 $C$ 的起点 $a$ 、终点 $b$ 有关, 而与它的路径无关.

2. 若用参数方程 $z = z(t), \alpha \leqslant t \leqslant \beta$ 来表示曲线 $C$ , 那么如何利用 $z(t)$ 来表示它的反向曲线?

答 若 $C: z = z(t), \alpha \leqslant t \leqslant \beta$ ，用 $C^{-}$ 表示 $C$ 的反向曲线，则 $C^{-}$ 的参数方

程可表示为

$$
C ^ {-}: \widetilde {z} = \widetilde {z} (t) = z (\alpha + \beta - t) (\alpha \leqslant t \leqslant \beta)
$$

当 $t = \alpha$ 时 $\tilde{z} (\alpha) = z(\beta), C^{-}$ 的起点为 $C$ 的终点；当 $t = \beta$ 时， $\tilde{z} (\beta) = z(\alpha), C^{-}$ 的终点为 $C$ 的起点.

当 $t$ 由 $\alpha$ 变到 $\beta$ 时， $\tilde{z}(t)$ 在 $C$ 的逆向曲线 $C^{-}$ 上变动（见图3-10）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/2750e50897d31269e975cf0707f93b98aa53c24add2a857749f0bb18945edff4.jpg)


3. 如果有 $\oint_{C} f(z) \mathrm{d}z = 0$ ，那么是否一定有结

图3-10

论： $f(z)$ 在 $C$ 及其内部区域 $D$ 上解析？请举例说明.

答 否. 因为当 $\oint_{C} f(z) \mathrm{d}z = 0, f(z)$ 在 $C$ 及其内部区域 $D$ 上未必是解析的. 例如 $f(z) = \frac{1}{(z - a)^n} (n \geqslant 2), C$ 是包含 $a$ 点的闭光滑曲线, $D$ 是 $C$ 的内部区域. 显然 $f(z)$ 在 $D$ 内不解析 ( $z = a \in D$ 为 $f(z)$ 在 $D$ 内的奇点), 但是有 $\oint_{C} \frac{1}{(z - a)^n} \mathrm{d}z = 0 (n \geqslant 2)$ .

4. 若函数 $f(z)$ 在单连通区域 $D$ 内解析, $C$ 为 $D$ 内任意一条闭光滑曲线, 则由柯西定理知 $\oint_{C} f(z) \mathrm{d}z = 0$ , 而 $f(z) = \operatorname{Re} f(z) + \mathrm{i}\operatorname{Im} f(z)$ , 问是否必有 $\oint_{C} \operatorname{Re} f(z) \mathrm{d}z = 0$ , $\oint_{C} \operatorname{Im} f(z) \mathrm{d}z = 0$ ? 如果成立, 试给出证明; 如果不成立, 试举反例说明.

答 不成立. 例如 $f(z) = z$ 在 $\mathfrak{C}$ 上解析, 当然在区域 $D = \{z; |z| < 1\}$ 内及其边界曲线 $C = \{z; |z| = 1\}$ 上解析, 所以

$$
\begin{array}{l} {\oint_ {| z | = 1} z \mathrm{d} z = 0, \text {设}   z = x + \mathrm{i} y} \\ {\operatorname{Re} [ f (z) ] = \operatorname{Re} (z) = x,   \operatorname{Im} [ f (z) ] = \operatorname{Im} (z) = y} \end{array}
$$

设 $C$ 的参数方程 $z = z(t) = \cos t + \mathrm{i}\sin t (0 \leqslant t \leqslant 2\pi)$ ，则

$$
z ^ {\prime} (t) = - \sin t + \mathrm{icost}
$$

而

$$
\oint_ {| z | = 1} \operatorname{Re} (z) \mathrm{d} z = \oint_ {| z | = 1} x \mathrm{d} z = \int_ {0} ^ {2 \pi} \cos t [ - \sin t + \mathrm{i} \cos t ] \mathrm{d} t
$$

$$
\begin{array}{l} = - \int_ {0} ^ {2 \pi} \sin t \cos t d t + i \int_ {0} ^ {2 \pi} \cos^ {2} t d t \\ = - \frac {1}{2} \int_ {0} ^ {2 \pi} \sin 2 t d t + \frac {i}{2} \int_ {0} ^ {2 \pi} (1 + \cos 2 t) d t \\ = 0 + \frac {i}{2} \cdot 2 \pi = \pi i \neq 0 \end{array}
$$

$$
\begin{array}{r l} \oint_ {| z | = 1} \mathrm{Im} (z) \mathrm{d} z & = \oint_ {| z | = 1} y \mathrm{d} z = \int_ {0} ^ {2 \pi} \sin t [ - \sin t + \mathrm{i} \cos t ] \mathrm{d} t \\ & = - \frac {1}{2} \int_ {0} ^ {2 \pi} (1 - \cos 2 t) \mathrm{d} t = - \pi \neq 0 \end{array}
$$

5. 下列各组中的积分值是否相等？

$$
\int_ {I} \frac {\mathrm{d} z}{z - a}, \int_ {\mathbb {I}} \frac {\mathrm{d} z}{z - a}, \int_ {\mathbb {I I}} \frac {\mathrm{d} z}{z - a};
$$

$$
\int_ {\mathrm{I}} \frac {\mathrm{d} z}{(z - a) ^ {2}}, \int_ {\mathrm{II}} \frac {\mathrm{d} z}{(z - a) ^ {2}}, \int_ {\mathrm{III}} \frac {\mathrm{d} z}{(z - a) ^ {2}}. \tag {2}
$$

其中Ⅰ，Ⅱ，Ⅲ是起点同为A、终点同为B的三条不相交的光滑曲线，a点在曲线Ⅱ与Ⅲ所围成的区域内部(如图3-11所示).

答 (1) $\int_{1}^{\infty}\frac{\mathrm{d}z}{z - a} = \int_{\mathbb{I}}\frac{\mathrm{d}z}{z - a}\neq \int_{\mathbb{III}}\frac{\mathrm{d}z}{z - a}.$ 

这是因为

$$
\begin{array}{r l} & \int_ {I + \mathbb {I} ^ {-}} \frac {\mathrm{d} z}{z - a} = \int_ {I - \mathbb {I}} \frac {\mathrm{d} z}{z - a} = 0 \\ & \therefore \int_ {I} \frac {\mathrm{d} z}{z - a} = \int_ {\mathbb {I}} \frac {\mathrm{d} z}{z - a} \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/e48518bba29d2312d5d530a8a15a61786b853f6c1773ca6d37031fe7f63d5e28.jpg)



图3-11


而

$$
\int_ {\mathbb {H} + \mathbb {I} ^ {-}} \frac {\mathrm{d} z}{z - a} = \int_ {\mathbb {H} - \mathbb {I}} \frac {\mathrm{d} z}{z - a} = 2 \pi \mathrm{i}, \therefore \int_ {\mathbb {I}} \frac {\mathrm{d} z}{z - a} = \int_ {\mathbb {I}} \frac {\mathrm{d} z}{z - a} + 2 \pi \mathrm{i}
$$

即

$$
\int_ {\mathbb {I}} \frac {\mathrm{d} z}{z - a} \neq \int_ {\mathbb {I}} \frac {\mathrm{d} z}{z - a}
$$

$$
\int_ {\mathbb {I}} \frac {\mathrm{d} z}{(z - a) ^ {2}} = \int_ {\mathbb {I}} \frac {\mathrm{d} z}{(z - a) ^ {2}} = \int_ {\mathbb {I}} \frac {\mathrm{d} z}{(z - a) ^ {2}}. \tag {2}
$$

这是因为

$$
\int_ {\mathrm{I} - \mathrm{II}} \frac {\mathrm{d} z}{(z - a) ^ {2}} = 0, \int_ {\mathrm{II} - \mathrm{III}} \frac {\mathrm{d} z}{(z - a) ^ {2}} = 0
$$

即

$$
\int_ {1} \frac {\mathrm{d} z}{(z - a) ^ {2}} = \int_ {\mathbb {I}} \frac {\mathrm{d} z}{(z - a) ^ {2}} = \int_ {\mathbb {I I}} \frac {\mathrm{d} z}{(z - a) ^ {2}}
$$

6. 什么样的分段光滑闭曲线 $C$ 能使积分 $\oint_{C} \frac{1}{z^2 - a^2} \mathrm{d}z$ 等于零？(其中 $a$ 为不等于零的复数，且点 $a$ 与 $-a$ 不在曲线 $C$ 上)

答 因为 $\frac{1}{z^2 - a^2} = \frac{1}{2a}\left(\frac{1}{z - a} -\frac{1}{z + a}\right)$ ，所以

$\oint_{C} \frac{1}{z^2 - a^2} \mathrm{d}z = \frac{1}{2a} \left[ \oint_{C} \frac{1}{z - a} \mathrm{d}z - \oint_{C} \frac{1}{z + a} \mathrm{d}z \right]$ $= \begin{cases} \frac{1}{2a} (0 + 0) = 0, & \text{当 } a \text{ 与 } -a \text{ 同时不在 } C \text{ 内部时;} \\ \frac{1}{2a} (2\pi i - 2\pi i) = 0, & \text{当 } a \text{ 与 } -a \text{ 同时在 } C \text{ 内部时;} \\ \frac{\pi i}{a}, & \text{当 } a \text{ 在 } C \text{ 内，} -a \text{ 不在 } C \text{ 内部时;} \\ \frac{-\pi i}{a}, & \text{当 } -a \text{ 在 } C \text{ 内，} a \text{ 不在 } C \text{ 内部时.} \end{cases}$ 

从而可见，当点 $a$ 与点 $-a$ 同时在 $C$ 内部时或同时不在 $C$ 内部时，

$$
\oint_ {c} \frac {1}{z ^ {2} - a ^ {2}} \mathrm{d} z = 0
$$

7. 形变定理的方法对于计算复积分有什么好处？试举例说明.

答 形变定理的方法能将一个函数在一般光滑闭曲线 $C$ (不易参数化表示的曲线)上的复积分, 转化为该函数在可参数化的曲线 $C_{1}$ 上的复积分, 这样便于复积分的计算.

例如， $C$ 是一条闭光滑曲线（不易参数化），如果 $C$ 的内部区域为 $D, f(z)$ 在 $\overline{D} \backslash \{a\}$ 上解析，求复积分 $\oint_{C} f(z) \mathrm{d}z$ 时，我们可以作一个以 $a$ 为中心、 $R$ 为半径的圆 $C_R = \{z; |z| = R\}$ ，取 $R$ 适当小，使 $C_R$ 落在 $D$ 内，则 $f(z)$ 在 $C$ 及 $C_R$ 上以及它们所围的多连通区域内解析(见图3-12).由形变公式(3.7)可知

$$
\oint_ {C} f (z) \mathrm{d} z = \oint_ {C _ {R}} f (z) \mathrm{d} z = \int_ {0} ^ {2 \pi} f (a + \mathrm{Re} ^ {\mathrm{i} \theta}) R \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta
$$

而右边的复积分比原积分容易计算.

8. 在第3题中, 如果我们对于曲线 $C$ 及函数 $f(z)$ 给出一定的假设, 那么我们可以利用原函数定理来证明下面的莫累拉(Morera)定理(也可看作为柯西积分定理的逆定理).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/64ccb07f91a622c5ddbf0b94073c66aac1fdcc9c0f6d80df76606f8bd9e55f41.jpg)


*莫累拉(Morera)定理 设 $f(z)$ 在单连通


图3-12


区域 $D$ 内连续，且对于 $D$ 内任意闭曲线 $C$ 有 $\oint_{C} f(z) \mathrm{d}z = 0$ ，则 $f(z)$ 在 $D$ 内解析，证明见本章定理3.6.

## 【习题及解答】

1. 求下列积分.

(1) $\int_{C} y \, \mathrm{d}z$ ，其中 $C$ 是连接 0 到 i 再到 $2 + i$ 的折线段.

(2) $\int_{C} \overline{z} \mathrm{d}z$ ，其中 $C$ 是：(a) 逆时针方向单位圆周；(b) 连接 0 到 $1 + i$ 的直线段.

(3) $\int_{C} (x^{2} - y^{2}) \mathrm{d}z$ ，其中 $C$ 是连接 0 到 i 的直线段.

解（1）设连接0到i的直线段为

$$
C _ {1}: z _ {1} = z _ {1} (t) = \mathrm{i} t (0 \leqslant t \leqslant 1), y (t) = t, z _ {1} ^ {\prime} (t) = \mathrm{i}
$$

连接 i 到 $2+i$ 的直线段为

$$
C _ {2}: z _ {2} = z _ {2} (t) = t + \mathrm{i} (0 \leqslant t \leqslant 2), y (t) = 1, z _ {2} ^ {\prime} (t) = 1
$$

则 $\int_{C} y \mathrm{d}z = \int_{C_1 + C_2} y \mathrm{d}z = \int_{C_1} y \mathrm{d}z + \int_{C_2} y \mathrm{d}z = \int_{0}^{1} t \cdot \mathrm{id}t + \int_{0}^{2} 1 \cdot 1 \mathrm{d}t = \frac{i}{2} + 2$ 

(见图 3-13).

(2) $\int_{C} \overline{z} \, \mathrm{d}z$ 

(a) $C: z = z(t) = \mathrm{e}^{\mathrm{i}t}(0 \leqslant t \leqslant 2\pi)$ 

$$
\overline {{{z}}} (t) = \mathrm{e} ^ {- \mathrm{i} t}, z ^ {\prime} (t) = \mathrm{ie} ^ {\mathrm{i} t}
$$

$$
\therefore \int_ {C} \overline {{z}} \mathrm{d} z = \int_ {0} ^ {2 \pi} \mathrm{e} ^ {- \mathrm{i} t} \cdot \mathrm{ie} ^ {\mathrm{i} t} \mathrm{d} t = 2 \pi \mathrm{i};
$$

(b) $C: z = z(t) = (1 + \mathrm{i})t$ ( $0 \leqslant t \leqslant 1$ ) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/fd6c14f13380450ce09a18374db4ef1160633e19eb4f345e3ac30b61aa5b0a33.jpg)


$$
\overline {{{z}}} (t) = (1 - \mathrm{i}) t, z ^ {\prime} (t) = 1 + \mathrm{i}
$$

图3-13

$$
\therefore \int_ {C} \overline {{{z}}} \mathrm{d} z = \int_ {0} ^ {1} (1 - \mathrm{i}) t \cdot (1 + \mathrm{i}) \mathrm{d} t = 2 \int_ {0} ^ {1} t \mathrm{d} t = 1.
$$

(3) $C: z = z(t) = \mathrm{i}t (0 \leqslant t \leqslant 1)$ 

$$
x (t) = 0, y (t) = t, z ^ {\prime} (t) = \mathrm{i}
$$

$$
\therefore \int_ {C} (x ^ {2} - y ^ {2}) \mathrm{d} z = \int_ {0} ^ {1} (- t ^ {2}) \mathrm{i} \mathrm{d} t = - \mathrm{i} \int_ {0} ^ {1} t ^ {2} \mathrm{d} t = - \frac {\mathrm{i}}{3}.
$$

2. 估计积分 $\int_{C} \frac{1}{2 + z^2} \mathrm{d}z$ 的模, 其中 $C$ 是上半单位圆周 (沿逆时针方向) 曲线.

解 $C = \{z; |z| = 1, \operatorname{Im}(z) \geqslant 0\}$ 

∴ 当 $z \in C$ 时有

$$
\mid z \mid = 1, \mid 2 + z ^ {2} \mid \geqslant 2 - \mid z \mid^ {2} = 2 - 1 = 1 (z \in C)
$$

$$
\therefore \left| \frac {1}{2 + z ^ {2}} \right| \leqslant 1 (z \in C), \left| \int_ {C} \frac {1}{2 + z ^ {2}} \mathrm{d} z \right| \leqslant 1 \cdot \pi = \pi .
$$

3. 计算积分 $\int_{C} \cos \left(3 + \frac{1}{z - 3}\right) \mathrm{d}z, C$ 是具有角点 $0, 1, 1 + i, i$ 的单位正方形，逆时针方向为正向.

解 因为被积函数 $f(z) = \cos \left(3 + \frac{1}{z - 3}\right)$ 在 $\mathfrak{C} \setminus \{3\}$ 上解析，所以它在以角点0, 1, 1+i, i的单位正方形曲线及其内部是解析的，由柯西积分定理（定理3.2）知 $\int_{C} \cos \left(3 + \frac{1}{z - 3}\right) dz = 0$ .

4. 设 $f(z)$ 是整函数，求积分 $\int_{0}^{2\pi} f(z_0 + r\mathrm{e}^{\mathrm{i}\theta})\mathrm{e}^{\mathrm{i}k\theta}\mathrm{d}\theta.$ 其中 $k \geqslant 1$ 整数。（提示：令 $z = z_0 + r\mathrm{e}^{\mathrm{i}\theta}, 0 \leqslant \theta \leqslant 2\pi)$ 

解 设 C 是以 $z_{0}$ 为中心、r 为半径的圆周曲线（逆时针方向），C 的参数方程为

$$
C _ {1} z = z (\theta) = z _ {0} + r \mathrm{e} ^ {\mathrm{i} \theta} (0 \leqslant \theta \leqslant 2 \pi)
$$

$$
\mathrm{e} ^ {\mathrm{i} \theta} = \frac {z - z _ {0}}{r}, \mathrm{e} ^ {\mathrm{i} k \theta} = \frac {(z - z _ {0}) ^ {k}}{r ^ {k}}
$$

$$
\mathrm{d} z = z ^ {\prime} (\theta) \mathrm{d} \theta = r \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta , \mathrm{d} \theta = \frac {1}{\mathrm{i} r \mathrm{e} ^ {\mathrm{i} \theta}} \mathrm{d} z = \frac {1}{\mathrm{i}} \frac {\mathrm{d} z}{z - z _ {0}}
$$

$$
\int_ {0} ^ {2 \pi} f (z _ {0} + r e ^ {i \theta}) e ^ {i k \theta} d \theta = \oint_ {C} f (z) \cdot \frac {(z - z _ {0}) ^ {k - 1}}{i r ^ {k}} d z = \frac {1}{i r ^ {k}} \oint_ {C} f (z) (z - z _ {0}) ^ {k - 1} d z
$$

其中 $C = \{z; |z - z_0| = r\}$ . 当 $k \geqslant 1$ 时, 被积函数 $f(z)(z - z_0)^{k-1}$ 在闭曲线 $C$ 及其内部解析

$$
\therefore \oint_ {c} f (z) (z - z _ {0}) ^ {k - 1} \mathrm{d} z = 0,
$$

即

$$
\int_ {0} ^ {2 \pi} f (z _ {0} + r e ^ {i \theta}) e ^ {i k \theta} d \theta = 0.
$$

5. 设 $f(z)$ 在单连通区域 $D$ 内解析，且不为零， $C$ 是 $D$ 内任意简单闭曲线，试问积分 $\oint_{C} \frac{f'(z)}{f(z)} \mathrm{d}z$ 是否等于零？为什么？

答 是. 这是因为当 $f(z) \neq 0 (z \in D)$ 时, $\frac{f'(z)}{f(z)}$ 在 $D$ 内解析, $D$ 是单连通区域, $C$ 是 $D$ 内的任意简单闭曲线, 所以 $C$ 所围的内部区域也必属于 $D$ ; 而 $\frac{f'(z)}{f(z)}$ 在 $C$ 及其内部解析, 由柯西积分定理知必有 $\oint_{C} \frac{f'(z)}{f(z)} \mathrm{d}z = 0$ .

6. 试问下列各式是否成立？（不必计算出值）

(1) $\oint_{|z|=1} \frac{1}{z^3(z-3)} dz = \oint_{|z|=2} \frac{1}{z^3(z-3)} dz;$ 

$$
\oint_ {| z | = 1} \frac {1}{z ^ {3} (z - 3)} \mathrm{d} z = \oint_ {| z | = 4} \frac {1}{z ^ {3} (z - 3)} \mathrm{d} z. \tag {2}
$$

答（1）等式成立.因为被积函数在闭环域： $\{z;1\leqslant |z|\leqslant 2\}$ 上解析，由形变定理可知该等式成立.

(2) 等式不成立. 因为在环域: $\{z; 1 < |z| < 4\}$ 中包含了被积函数

$\frac{1}{z^3(z - 3)}$ 的另一奇点 $z = 3$ ，所以形变定理不成立.

7. 求下列各积分值(用最简单的方法).

(1) $\oint_{C} \frac{1}{z} \mathrm{d}z$ 其中 $C: z(t) = \cos t + \mathrm{i}2\sin t (0 \leqslant t \leqslant 2\pi)$ ;

(2) $\oint_{C} \frac{1}{z^2} \mathrm{d}z$ 其中 $C$ 与 (1) 同；

(3) $\oint_{C} \frac{e^{z}}{z} dz$ 其中 $C: z(t) = 2 + e^{it} (0 \leqslant t \leqslant 2\pi)$ ;

(4) $\oint_{C} \frac{1}{z^2 - 1} \mathrm{d}z$ 其中 $C: |z - 1| = 1$ ;

(5) $\oint_{C} z^{2} \sin z \, dz$ 其中 $C: |z| = r > 0$ ;

(6) $\oint_{C} \frac{1}{(1 - z)^3} \mathrm{d}z$ 其中 $C: |z + 1| = \frac{1}{2}$ .

解 (1) $\oint_{C} \frac{1}{z} \mathrm{d}z = 2\pi \mathrm{i}$ . 其中 $C: z(t) = \cos t + 2\mathrm{i}\sin t$ . 这是因为被积函数 $f(z) = \frac{1}{z}$ 的奇点 $z = 0$ 在 $C$ 的内部. 由

$\oint_{C} \frac{1}{(z - a)^n} dz = \begin{cases} 2\pi i, & a \text{在闭曲线 } C \text{ 内部且 } n = 1 \text{ 时;} \\ 0, & a \text{ 在闭曲线 } C \text{ 外部或 } n \neq 1 \text{ 时.} \end{cases}$ 

立即可得.(参见参考书目[1]第三章例5)

(2) $\oint_{C} \frac{1}{z^2} \mathrm{d}z = 0$ . 理由同上 $(n = 2)$ .

$$
\oint_ {C} \frac {\mathrm{e} ^ {z}}{z} \mathrm{d} z = 0.
$$

$$
z (\theta) = 2 + \mathrm{e} ^ {\mathrm{i} \theta} (0 \leqslant \theta \leqslant 2 \pi)
$$

$$
f (z) = \frac {\mathrm{e} ^ {z}}{z}
$$

(4) $\oint_{C} \frac{1}{z^2 - 1} \mathrm{d}z = \pi \mathrm{i}$ . 其中 $C: |z - 1| = 1$ (逆时针方向). 这是因为被积函数 $\frac{1}{z^2 - 1} = \frac{1}{2} \left( \frac{1}{z - 1} - \frac{1}{z + 1} \right)$ , 奇点 $z = 1$ 在 $C$ 的内部, $z = -1$ 不在 $C$ 内部, 所以

$$
\oint_ {c} \frac {1}{z ^ {2} - 1} \mathrm{d} z = \frac {1}{2} \left[ \oint_ {c} \frac {1}{z - 1} \mathrm{d} z - \oint_ {c} \frac {1}{z + 1} \mathrm{d} z \right] = \frac {1}{2} \cdot 2 \pi \mathrm{i} = \pi \mathrm{i}.
$$

(5) $\oint_{C} z^{2} \sin z \, \mathrm{d}z = 0$ . 其中 $C: |z| = r > 0$ (逆时针方向). 这是因为被积函数 $f(z) = z^{2} \sin z$ 在 $\mathfrak{C}$ 上解析, 所以在 $C$ 及其内部解析. 由柯西积分定理知, 其积分值为零.

(6) $\oint_{C} \frac{1}{(1 - z)^3} \mathrm{d}z = 0$ . 其中 $C: |z + 1| = \frac{1}{2}$ (逆时针方向). 因为被积函数 $f(z) = \frac{1}{(1 - z)^3}$ 在 $C$ 及其内部解析. 由柯西积分定理知, 其积分值为零.

8. 计算下列各积分值.
(1) $\oint_{|z|=3}\frac{z^{2}}{z-2i}dz;$ (2) $\oint_{|z|=1}\frac{z^{2}+e^{z}}{z(z-3)}dz;$ (3) $\oint_{|z|=2}\frac{z^{2}-1}{z^{2}+1}dz;$ (4) $\oint_{\left|z-\frac{3}{2}\right|=1}\frac{1}{(z^{2}-1)(z^{3}-8)}dz.$ 

解 利用柯西积分公式: $\oint_{C}\frac{f(z)}{z-z_{0}}\mathrm{d}z=2\pi\mathrm{i}f(z_{0})$ ，其中 $f(z)$ 在 C 及其内部区域 D 上解析， $z_{0}\in D$ .

(1) $\oint_{|z|=3} \frac{z^2}{z-2\mathrm{i}} \mathrm{d}z = 2\pi \mathrm{i}(z^2)_{z=2\mathrm{i}} = -8\pi \mathrm{i}$ .

(2) $\oint_{|z|=1} \frac{z^2 + \mathrm{e}^z}{z(z-3)} \mathrm{d}z = \oint_{|z|=1} \frac{\frac{z^2 + \mathrm{e}^z}{z-3}}{z} \mathrm{d}z = 2\pi \mathrm{i}\left(\frac{z^2 + \mathrm{e}^z}{z-3}\right)_{z=0} = -\frac{2\pi \mathrm{i}}{3}$ .

(3) $\oint_{|z|=2} \frac{z^2 - 1}{z^2 + 1} \mathrm{d}z = \frac{1}{2\mathrm{i}}\left(\oint_{|z|=2} \frac{z^2 - 1}{z - \mathrm{i}} \mathrm{d}z - \oint_{|z|=2} \frac{z^2 - 1}{z + \mathrm{i}} \mathrm{d}z\right)$ $= \frac{1}{2\mathrm{i}} \cdot 2\pi \mathrm{i}\left[(z^2 - 1)_{z=\mathrm{i}} - (z^2 - 1)_{z=-\mathrm{i}}\right] = 0.$ 

(4) 被积函数 $f(z) = \frac{1}{(z^2 - 1)(z^3 - 8)}$ 的奇点只有 $z = 1, z = 2$ 落在曲线 $C = \left\{z; \left|z - \frac{3}{2}\right| = 1\right\}$ 内部，作 $C_1 = \left\{z; |z - 1| = \frac{1}{4}\right\}, C_2 = \left\{z; |z - 2| = \frac{1}{4}\right\}$ ，此时 $f(z)$ 在 $C$ 与 $C_1, C_2$ 构成的多连通区域及边界上解析，所以

$$
\begin{array}{r l} \oint_ {| z - \frac {3}{2} | = 1} \frac {1}{(z ^ {2} - 1) (z ^ {3} - 8)} \mathrm{d} z & = \oint_ {| z - 1 | = \frac {1}{4}} \frac {\frac {1}{(z + 1) (z ^ {3} - 8)}}{z - 1} \mathrm{d} z \\ & + \oint_ {| z - 2 | - \frac {1}{4}} \frac {\frac {1}{(z ^ {2} - 1) (z ^ {2} + 2 z + 4)}}{z - 2} \mathrm{d} z \\ & = 2 \pi \mathrm{i} \left(\frac {1}{(z + 1) (z ^ {3} - 8)}\right) _ {z = 1} \\ & + 2 \pi \mathrm{i} \left(\frac {1}{(z ^ {2} - 1) (z ^ {2} + 2 z + 4)}\right) _ {z = 2} \\ & = 2 \pi \mathrm{i} \left(- \frac {1}{1 4}\right) + 2 \pi \mathrm{i} \cdot \frac {1}{3 6} = \left(- \frac {1}{7} + \frac {1}{1 8}\right) \pi \mathrm{i} \\ & = - \frac {1 1}{1 2 6} \pi \mathrm{i}. \end{array}
$$

9. 设 $f(z)$ 在整个复平面上解析， $z_0$ 不在曲线上，证明

$$
\oint_ {C} \frac {f ^ {\prime} (z)}{z - z _ {0}} \mathrm{d} z = \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z
$$

试推出一般结果.

证 由柯西积分公式可知, 当 $z_{0}$ 在 C 内部时

$$
f ^ {\prime} (z _ {0}) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f ^ {\prime} (z)}{z - z _ {0}} \mathrm{d} z
$$

又由高阶导数的柯西积分公式知

$$
f ^ {\prime} (z _ {0}) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z
$$

所以

$$
\oint_ {C} \frac {f ^ {\prime} (z)}{z - z _ {0}} \mathrm{d} z = \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z
$$

一般有

$$
\oint_ {C} \frac {f ^ {(n)} (z)}{z - z _ {0}} \mathrm{d} z = n! \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} \mathrm{d} z (n = 1, 2, \dots)
$$

当 $z_0$ 在 $C$ 外部时，两边积分均为零，等式当然成立.

10. 如果函数 $f(z)$ 在简单闭曲线 $C$ 及其内部解析且在 $C$ 上有 $f(z) = 0$ ，证明在 $C$ 内部， $f(z) = 0$ .

证 已知 $f(z)$ 在简单闭曲线 $C$ 及其内部解析，设 $C$ 的内部区域为 $D$ . 由柯西积分公式知，对于 $\forall z \in D$ ，有

$$
f (z) = \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {f (\zeta)}{\zeta - z} \mathrm{d} \zeta
$$

已知 $\zeta \in C$ 时有 $f(\zeta) = 0$ ，所以 $f(z) = 0$ ，再由 $z$ 在 $D$ 内的任意性知

$$
f (z) \equiv 0 (z \in D)
$$

11. 由复积分 $\oint_{|z|=1} \frac{e^z}{z} dz$ 的值, 证明积分 $\int_{0}^{\pi} e^{\cos \theta} \cos (\sin \theta) d\theta = \pi$ .

$$
\begin{array}{r l} \text {积分} \oint_ {| z | = 1} \frac {\mathrm{e} ^ {z}}{z} \mathrm{d} z & = \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {\mathrm{i} \theta}}{\mathrm{e} ^ {\mathrm{i} \theta}} \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta \quad (z = \mathrm{e} ^ {\mathrm{i} \theta}, 0 \leqslant \theta \leqslant 2 \pi) \\ & = \mathrm{i} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\cos \theta + \mathrm{i} \sin \theta} \mathrm{d} \theta \\ & = \mathrm{i} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\cos \theta} [ \cos (\sin \theta) + \mathrm{i} \sin (\sin \theta) ] \mathrm{d} \theta \end{array}\tag{1}
$$

又由柯西积分公式知

$$
\oint_ {| z | = 1} \frac {\mathrm{e} ^ {z}}{z} \mathrm{d} z = 2 \pi \mathrm{i} \cdot \mathrm{e} ^ {z} | _ {z = 0} = 2 \pi \mathrm{i}\tag{2}
$$

由(1)，(2)式得

$$
\begin{array}{r l} 2 \pi & = \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\cos \theta} \cos (\sin \theta) \mathrm{d} \theta \\ & = \int_ {0} ^ {\pi} \mathrm{e} ^ {\cos \theta} \cos (\sin \theta) \mathrm{d} \theta + \int_ {\pi} ^ {2 \pi} \mathrm{e} ^ {\cos \theta} \cos (\sin \theta) \mathrm{d} \theta \\ & = I _ {1} + I _ {2}. \end{array}
$$

在 $I_{2}$ 中令 $\theta = 2\pi - t$ ，所以 $\theta = 2\pi$ 时 $t = 0; \theta = \pi$ 时 $t = \pi$ 

$$
\begin{array}{l} \therefore I _ {2} = \int_ {\pi} ^ {0} \mathrm{e} ^ {\cos t} [ \cos (- \sin t) ] (- \mathrm{d} t) = \int_ {0} ^ {\pi} \mathrm{e} ^ {\cos t} \cos (\sin t) \mathrm{d} t = I _ {1} \\ \therefore I _ {1} = \int_ {0} ^ {\pi} \mathrm{e} ^ {\cos \theta} \cos (\sin \theta) \mathrm{d} \theta = \pi . \end{array}
$$

12. 计算下列各积分

(1) $\oint_{|z|=1} \frac{\sin(e^z)}{z^2} dz$ ; (2) $\oint_{|z|=2} \frac{\sin z}{\left(z - \frac{\pi}{2}\right)^2} dz$ ; 

(3) $\oint_{C} \frac{\sin \pi z}{(z - 1)^{4}} \mathrm{d} z$ ，其中 $C: |z| = r > 1$ ;

(4) $\oint_{C} \frac{c^{tz}}{z^3} dz$ ，其中 $C$ 是包含原点 $O$ 的光滑闭曲线（ $t$ 为实数，且 $t \neq 0$ ）；

(5) $\oint_{C} \frac{1}{(z^2 + 9)^2} \mathrm{d}z$ ，其中 $C: |z + 2\mathrm{i}| = 2$ ;

(6) $\oint_{|z|=2} \frac{5z^2 - 3z + 2}{(z - 1)^3} dz$ ; 

(7) $\oint_{C} \frac{\mathrm{e}^{-z} \sin z}{z^2} \mathrm{d}z$ ，其中 $C: |z - i| = 2$ .

解 利用高阶导数的柯西积分公式求解. 设 $f(z)$ 在闭区域 $\overline{D}$ 上解析, 则 $f(z)$ 在 $D$ 内的任意阶导数存在, 且

$$
f ^ {(n)} (z _ {0}) = \frac {n !}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} \mathrm{d} z (n = 1, 2, \dots)
$$

其中 C 为 D 的边界， $z_{0} \in D$ .

$$
\oint_ {| z | = 1} \frac {\sin \left(e ^ {z}\right)}{z ^ {2}} d z = 2 \pi i [ \sin \left(e ^ {z}\right) ] _ {z = 0} ^ {\prime} = 2 \pi i [ \cos \left(e ^ {z}\right) \cdot e ^ {z} ] _ {z = 0} = 2 \pi i \cos 1.
$$

$$
\oint_ {| z | = 2} \frac {\sin z}{\left(z - \frac {\pi}{2}\right) ^ {2}} \mathrm{d} z = 2 \pi \mathrm{i} (\sin z) _ {z = \frac {\pi}{2}} ^ {\prime} = 2 \pi \mathrm{i} \cos \frac {\pi}{2} = 0.
$$

(3) $\oint_{C} \frac{\sin\pi z}{(z-1)^{4}} dz = \frac{2\pi i}{3!} (\sin\pi z)_{z=1}^{(3)}$ (其中 $C: |z| = r > 1$ ) $= \frac{\pi i}{3}\pi^{3} \cdot (-\cos\pi z)_{z=1} = \frac{\pi^{4}i}{3}.$ 

(4) $\oint_{C} \frac{e^{tz}}{z^3} dz = \frac{2\pi i}{2!} (e^{tz})_{z=0}'' = \pi t^2 i$ 

(其中 C 是包含原点 O 的光滑闭曲线, t 为实数, $t \neq 0$ )

(5) 因为曲线 $C: |z + 2i| = 2$ ，所以 z = -3i 在 C 内部，

$$
\oint_ {C} \frac {1}{(z ^ {2} + 9) ^ {2}} \mathrm{d} z = \oint_ {C} \frac {\frac {1}{(z - 3 \mathrm{i}) ^ {2}}}{(z + 3 \mathrm{i}) ^ {2}} \mathrm{d} z = 2 \pi \mathrm{i} \left[ \frac {1}{(z - 3 \mathrm{i}) ^ {2}} \right] _ {z = - 3 \mathrm{i}} ^ {\prime}
$$

$$
= 2 \pi \mathrm{i} \frac {- 2}{(z - 3 \mathrm{i}) ^ {3}} \Bigg | _ {z = - 3 \mathrm{i}} = - \frac {\pi}{5 4}.
$$

(6) $\oint_{|z|=2} \frac{5z^2 - 3z + 2}{(z - 1)^3} dz = \frac{2\pi i}{2}(5z^2 - 3z + 2)_{z=1}'' = \pi i \cdot 10 = 10\pi i.$ 

(7) 因为曲线 $C: |z - i| = 2$ ，所以点 z = 0 在 C 内部，

$$
\begin{array}{r l} \oint_ {C} \frac {\mathrm{e} ^ {- z} \sin z}{z ^ {2}} \mathrm{d} z & = 2 \pi \mathrm{i} (\mathrm{e} ^ {- z} \sin z) _ {z = 0} ^ {\prime} \\ & = 2 \pi \mathrm{i} (- \mathrm{e} ^ {- z} \sin z + \mathrm{e} ^ {- z} \cos z) _ {z = 0} = 2 \pi \mathrm{i}. \end{array}
$$

13. 已知 $f(z)$ 是整函数, 如果在整个复平面上有 $|f(z)| \geqslant 1$ , 证明 $f(z)$ 必为常数.

证 已知 $f(z)$ 为整函数，且当 $z \in \mathfrak{C}$ 时 $|f(z)| \geqslant 1$ 。所以，在 $\mathfrak{C}$ 上 $f(z) \neq 0$ ，作 $g(z) = \frac{1}{f(z)}$ ，它必在 $\mathfrak{C}$ 上解析，即亦为整函数，且有 $|g(z)| = \left|\frac{1}{f(z)}\right| = \frac{1}{|f(z)|} \leqslant 1 (z \in \mathfrak{C})$ ，所以 $g(z)$ 是全平面上有界函数。由柳维尔（Liouville）定理（定理3.9）可知， $g(z)$ 必为常数，所以 $f(z)$ 必为常数。

14. 已知 $f(z)$ 是整函数，且存在着实数 $M$ ，使 $\operatorname{Re} f(z) < M (z \in \mathfrak{C})$ 成立，试证明 $f(z)$ 必为常数.

证 已知 $f(z)$ 为整函数，且存在着实数 $M$ 使 $\operatorname{Re} f(z) < M (z \in \mathfrak{C})$ 。作函数 $F(z) = \mathrm{e}^{f(z)}$ ，显然它在 $\mathfrak{C}$ 上解析，且 $|F(z)| = |e^{f(z)}| = e^{\operatorname{Re} f(z)} < e^M$ 在全平面上有界。所以由柳维尔定理可知， $F(z)$ 恒为常数 $(z \in \mathfrak{C})$ ，亦即 $f(z)$ 在 $\mathfrak{C}$ 上恒为常数。

15. 如果 $f(z)$ 在闭圆盘 $\{z; |z| \leqslant 1\}$ 上解析，试证明

$$
f (r \mathrm{e} ^ {\mathrm{i} \theta}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {f (\mathrm{e} ^ {\mathrm{i} \theta})}{1 - r \mathrm{e} ^ {\mathrm{i} (\varphi - \theta)}} \mathrm{d} \theta \quad (r <   1)
$$

(提示：设 $z_{0}=re^{i\varphi}\in\{z;\mid z\mid<1\}$ )

证 设 $z_0 = r\mathrm{e}^{\mathrm{i}\varphi}\in \{z;|z| < 1\} (r < 1,0 < \varphi \leqslant 2\pi)$ 

$$
C: \{z; | z | = 1 \} \text {即} z = z (\theta) = \mathrm{e} ^ {\mathrm{i} \theta} (0 \leqslant \theta \leqslant 2 \pi)
$$

因为 $f(z)$ 在 $\{z; |z| \leqslant 1\}$ 上解析，对于 $z_0 \in \{z; |z| < 1\}$ 由柯西积分公式有

$$
\begin{array}{r l} f (z _ {0}) & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \frac {f (z)}{z - z _ {0}} \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {f (\mathrm{e} ^ {\mathrm{i} \theta})}{\mathrm{e} ^ {\mathrm{i} \theta} - r \mathrm{e} ^ {\mathrm{i} \varphi}} \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {f (\mathrm{e} ^ {\mathrm{i} \theta})}{1 - r \mathrm{e} ^ {\mathrm{i} (\varphi - \theta)}} \mathrm{d} \theta \quad (r <   1) \end{array}
$$

16. 设 $f(z)$ 在单连通区域 $D$ 内除点 $z_0$ 外解析, 但在 $z_0$ 点的近旁有界. 证明: 对于 $D$ 内包含 $z_0$ 的任何简单闭曲线 $C$ , 有 $\oint_{C} f(z) \mathrm{d} z = 0$ .

(提示：利用形变公式，作中心在 $z_{0}$ 、半径充分小的圆周 $C_{\delta}$ )

证 已知 $f(z)$ 在 $D \setminus \{z_0\}$ 内解析（其中 $D$ 为单连通区域， $z_0$ 为 $D$ 内一点），又知 $f(z)$ 在 $z_0$ 近旁有界，亦即存在 $M > 0$ 与 $\rho > 0$ ，使当 $z \in \{z; 0 < |z - z_0| < \rho\}$ 时，有 $|f(z)| \leqslant M$ 成立.

任取 $D$ 内包含 $z_0$ 的一条简单闭曲线 $C$ , 因为 $D$ 是单连通区域, 所以 $C$ 的内部全属于 $D$ .

对于预先任意给定的 $\varepsilon > 0$ ，可以取 $\delta$ 充分小 $(\delta < \rho)$ ，使闭曲线 $C_{\delta} = \{z; |z - z_0| = \delta\}$ 落在 $C$ 的内部。所以， $f(z)$ 在 $C$ 与 $C_{\delta}$ 上及它们所围的多连通区域上解析（图3-14），由形变公式(3.7）可知：

$$
\begin{array}{r l} & \oint_ {C} f (z) \mathrm{d} z = \oint_ {C _ {\delta}} f (z) \mathrm{d} z \\ & \therefore \left| \oint_ {C} f (z) \mathrm{d} z \right| = \left| \oint_ {C _ {\delta}} f (z) \mathrm{d} z \right| \leqslant M 2 \pi \delta \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/6dfc8c94d1c4f567dbbf7987180da4d762691a32c75b6012053187f82e6e07b6.jpg)


我们只须取 $\delta = \min \left(\rho, \min_{\zeta \in C} |\zeta - z_0|, \frac{\epsilon}{2\pi M}\right)$ ,


图3-14


此时就有 $\left|\oint_{C} f(z) \mathrm{d}z\right| < \epsilon$ 成立，即 $\oint_{C} f(z) \mathrm{d}z = 0$ 。由于 $C$ 的任意性，对于 $D$ 内包含 $z_0$ 的任何简单闭曲线 $C$ ，有 $\oint_{C} f(z) \mathrm{d}z = 0$ 。

# 第四章 台劳(Taylor)级数与 罗朗(Laurent)级数

## 【基本要求】

(1) 联系复数序列与复函数序列的讨论, 理解复数项级数与复函数项级数的收敛、发散概念, 知道复函数项级数 (特别是幂级数) 在收敛域 (圆域) 内的和函数所具有的三个性质: 逐项可导性、解析性和逐项可积性.

(2) 理解台劳定理(幂级数展开式的存在性与唯一性定理); 熟练掌握基本初等函数的麦克劳林展开式, 掌握函数间接展开成幂级数的方法. 例如利用基本初等函数的麦克劳林公式及等比级数的求和公式, 通过代换、逐项求导、逐项积分等方法经过代数运算求出给定函数的台劳展开式(由唯一性知这是可行的).

(3) 理解罗朗定理, 掌握一些简单的函数在解析环域 (或去心邻域) 中罗朗展开的方法. 注意: 一个在去心邻域中解析的函数, 其罗朗展开式具有特别重要的意义, 由它可判断函数在孤立奇点的性态.

## 【基本概念】

## 1. 序列与级数

(1) 复数序列与复数项级数

一个正整数 $n$ 的复函数序列的值域是复数的一个子集.例如

$$
(1 ^ {\circ}) f (n) = \left(1 - \frac {1}{n}\right) + \left(2 + \frac {1}{n}\right) \mathrm{i} (n = 1, 2, \dots)
$$

$$
(2 ^ {\circ}) g (n) = \mathrm{e} ^ {\mathrm{i} (\frac {n \pi}{4})} \quad (n = 1, 2, \dots)
$$

$$
(3 ^ {\circ}) h (n) = \left(\frac {1}{4} + \frac {\mathrm{i}}{2}\right) ^ {n} (n = 1, 2, \dots)
$$

为方便起见，通常用 $z_{1}, z_{2}, \cdots$ 表示复数序列（或数列），也可用 $\{z_{n}\}$ 表示.

定义4.1 如果复数序列 $\{z_{n}\}$ 对于预先给定的 $\varepsilon > 0$ 与已知复数 $s$ ，存在正整数 $N(\varepsilon)$ （与 $\varepsilon$ 有关），使当 $n > N(\varepsilon)$ 时， $|z_{n} - s| < \varepsilon$ 成立，则称数列 $\{z_{n}\}$ 收敛（否则称为发散），且收敛于 $s$ ，记为

$$
\lim _ {n \rightarrow \infty} z _ {n} = s
$$

定理 4.1 设 $z_{n}=x_{n}+iy_{n}\quad(n=1,2,\cdots)$ ， $s=u+iv$ ，则

$$
\lim _ {n \rightarrow \infty} z _ {n} = s\tag{4.1}
$$

当且仅当 $\lim_{n\to \infty}x_n = u$ 与 $\lim_{n\to \infty}y_n = v$ 时成立.

（证明提示：利用 $|x_{n} - u|\leqslant |z_{n} - s|$ 和 $|y_{n} - v|\leqslant |z_{n} - s|$ 及 $|z_{n} - s|\leqslant |x_{n} - u| + |y_{n} - v|)$ 

例1 证明 $\{(1 + \mathrm{i})^n\}$ 是发散的.

解 事实上 $z_{n} = (1 + \mathrm{i})^{n} = (\sqrt{2})^{n}\left(\cos \frac{n\pi}{4} +\mathrm{i}\sin \frac{n\pi}{4}\right)$ 。这是因为 $\left\{(\sqrt{2})^n\cos \frac{n\pi}{4}\right\}$ 与 $\left\{(\sqrt{2})^n\sin \frac{n\pi}{4}\right\}$ 是发散的实数序列，所以 $\{(1 + \mathrm{i})^n\}$ 是发散的。

定义4.2 如果对于预先任意给定的 $\varepsilon > 0$ ，存在正整数 $N = N(\varepsilon)$ ，当 $n, m > N$ 时有 $|z_n - z_m| < \varepsilon$ 成立，则称 $\{z_n\}$ 是一个柯西序列。

定理4.2 如果 $\{z_{n}\}$ 是柯西序列，则 $\{z_{n}\}$ 必是收敛序列.

（这是因为，如果 $\{z_{n}\}$ 是柯西序列，那么由 $z_{n}=x_{n}+iy_{n}\quad(n=1,2,\cdots),\{x_{n}\}$ 与 $\{y_{n}\}$ 必为实柯西序列，所以实数序列是收敛序列.由

定理4.1知 $\{z_{n}\}$ 也收敛.)

设 $\{z_{n}\}$ 为复数序列，构造一个新的序列 $\{S_n\}$ 

$$
S _ {1} = z _ {1}, S _ {2} = z _ {1} + z _ {2}, \dots ,
$$

$$
S _ {n} = z _ {1} + z _ {2} + \dots + z _ {n} = \sum_ {k = 1} ^ {n} z _ {k}\tag{4.2}
$$

称它为复数项级数

$$
\sum_ {k = 1} ^ {\infty} z _ {k} = z _ {1} + z _ {2} + \dots + z _ {n} + \dots\tag{4.3}
$$

的部分和序列 $\{S_n\}, z_n$ 称为级数(4.3)的一般项.

如果存在复数 $S$ ，有

$$
S = \lim _ {n \rightarrow \infty} S _ {n} = \lim _ {n \rightarrow \infty} \sum_ {k = 1} ^ {n} z _ {k}
$$

则称级数(4.3)收敛,其和为 S,记 $S=\sum_{k=1}^{\infty}z_{k}$ .

如果对 $\sum_{n=1}^{\infty} z_n$ 的每一项取模作出的新级数 $\sum_{n=1}^{\infty} |z_n|$ （为实数项级数）收敛，则称 $\sum_{n=1}^{\infty} z_n$ 为绝对收敛；如果 $\sum_{n=1}^{\infty} z_n$ 收敛，但 $\sum_{n=1}^{\infty} |z_n|$ 发散，则称 $\sum_{n=1}^{\infty} z_n$ 为条件收敛级数。易证，绝对收敛的级数必收敛。

定理4.3 级数 $\sum_{n=1}^{\infty} z_n$ 收敛于 $S$ , 即

$$
S = \sum_ {n = 1} ^ {\infty} z _ {n} = \sum_ {n = 1} ^ {\infty} (x _ {n} + \mathrm{i} y _ {n})
$$

当且仅当 $\sum_{n=1}^{\infty} x_n = U$ 与 $\sum_{n=1}^{\infty} y_n = V$ (其中 $S = U + iV$ ).

定理4.4 $\sum_{n=1}^{\infty} z_n$ 收敛, 则必有 $\lim_{n \to \infty} z_n = 0$ .

定义4.3 设 $\sum_{n=0}^{\infty} a_n$ 与 $\sum_{n=0}^{\infty} b_n$ 是收敛的, 两级数的柯西乘积定义了级数

$$
\sum_ {n = 0} ^ {\infty} C _ {n}
$$

其中

$$
C _ {n} = \sum_ {k = 0} ^ {n} a _ {k} b _ {n - k}.\tag{4.4}
$$

定理 4.5 如果柯西乘积(4.4)收敛,则

$$
\sum_ {n = 0} ^ {\infty} C _ {n} = \left(\sum_ {n = 0} ^ {\infty} a _ {n}\right) \left(\sum_ {n = 0} ^ {\infty} b _ {n}\right)
$$

定理 4.6 （比较判别法） 设 $\sum_{n=1}^{\infty}M_{n}$ 是实的非负级数，如果复数序列 $\{z_{n}\}$ 的每一项有 $\left|z_{n}\right|\leqslant M_{n}\quad(n=1,2,\cdots)$ ，则

$$
\sum_ {n = 1} ^ {\infty} z _ {n} = \sum_ {n = 1} ^ {\infty} (x _ {n} + \mathrm{i} y _ {n})
$$

收敛.

(这是因为： $|x_{n}|\leqslant|z_{n}|\leqslant M_{n},|y_{n}|\leqslant|z_{n}|\leqslant M_{n}$ )

(2) 复函数序列与复函数项级数

定义 4.4 设 $\{f_{n}(z)\}$ 是定义在区域 D 上的复函数序列, $f(z)$ 是定义在 D 上的一个复变函数. 对于 $\varepsilon > 0$ , 存在正整数 $N = N(z, \varepsilon)$ , 使当 n > N 时有

$$
\mid f _ {n} (z) - f (z) \mid <   \varepsilon
$$

成立，则称复函数序列 $\{f_n(z)\}$ 在 $D$ 内一点 $z$ 处收敛，且收敛于 $f(z)$ ，记

$$
\lim _ {n \rightarrow \infty} f _ {n} (z) = f (z).\tag{4.5}
$$

定义 4.5 如果在 $\{f_{n}(z)\}$ 中， $f_{n}(z)$ 与 $f(z)$ 在 D 上有定义 $(n=1,2,\cdots)$ ，对于 $\varepsilon>0$ ，存在一个只依赖于 $\varepsilon$ 的正整数 $N=N(\varepsilon)$ ，使 n>N 时

$$
\mid f _ {n} (z) - f (z) \mid <   \varepsilon
$$

对所有 $z \in D$ 都成立，则称 $\{f_n(z)\}$ 在 $D$ 内收敛于 $f(z)$ .

定义 4.6 设 $\{f_{n}(z)\}$ 是定义在区域 D 上的函数序列，称

$$
\sum_ {n = 1} ^ {\infty} f _ {n} (z) = f _ {1} (z) + f _ {2} (z) + \dots + f _ {n} (z) + \dots\tag{4.6}
$$

为函数项级数,它的前 n 项之和

$$
\begin{array}{r l} S _ {n} (z) & = \sum_ {k = 1} ^ {n} f _ {k} (z) \\ & = f _ {1} (z) + f _ {2} (z) + \dots + f _ {n} (z) (n = 1, 2, \dots) \end{array}\tag{4.7}
$$

称为级数(4.6)的部分和函数序列 $\{S_{n}(z)\}$ .

如果对于 D 内某一点 $z_{0}$ ，极限

$$
\lim _ {n \to \infty} S _ {n} (z _ {0}) = S (z _ {0}) \quad (z _ {0} \in D)
$$

存在, 则称级数(4.6)在 $z_0$ 点收敛, 其和为 $S(z_0)$ , 记 $\sum_{n=1}^{\infty} f_n(z_0) = S(z_0)$ , 如果在 $D$ 内级数(4.6)处处收敛于 $S(z)$ , 则称 $S(z)$ 为级数在 $D$ 内的和函数.

$$
\lim _ {n \rightarrow \infty} S _ {n} (z) = S (z) \quad (z \in D)\tag{4.8}
$$

记为

$$
\sum_ {n = 1} ^ {\infty} f _ {n} (z) = S (z) (z \in D).
$$

例2 证明级数 $\sum_{n=0}^{\infty} \mathrm{e}^{\mathrm{i}nx}$ 当 $\operatorname{Im}(z) > 0$ 时收敛.

证 设 $z = x + \mathrm{i}y$ , $\operatorname{Im}(z) = y > 0$ , $|\mathrm{e}^{\mathrm{i}nx}| = |\mathrm{e}^{\mathrm{i}n(x + \mathrm{i}y)}| = \mathrm{e}^{-ny}$ . 由实数分析中的比较判别法可知, $\frac{\mathrm{e}^{-(n + 1)y}}{\mathrm{e}^{-ny}} = \mathrm{e}^{-y} < 1$ , 由此得 $\sum_{n=0}^{\infty} \mathrm{e}^{-ny}$ 收敛. 由定理4.6知, 有 $\sum_{n=0}^{\infty} \mathrm{e}^{\mathrm{i}nx}$ 收敛.

下面我们只讨论 $f_{n}(z)$ ( $n=1,2,\cdots$ ) 是复幂函数的情况.

定理4.7（几何级数）级数 $\sum_{n=0}^{\infty} z^n$ 当 $|z| < 1$ 时收敛于和函数 $S(z) = \frac{1}{1 - z}$ ，即

$$
\sum_ {n = 0} ^ {\infty} z ^ {n} = \frac {1}{1 - z} (| z | <   1)\tag{4.9}
$$

当 $|z|\geqslant 1$ 时， $\sum_{n = 0}^{\infty}z^{n}$ 发散.

推论 级数 $\sum_{n=0}^{\infty} \frac{1}{z^n}$ 当 $|z| > 1$ 时收敛于和函数 $S(z) = \frac{z}{z - 1}$ , 即 $\sum_{n=0}^{\infty} \frac{1}{z^n} = \frac{z}{z - 1} (|z| > 1)$ ; 当 $0 < |z| \leqslant 1$ 时 $\sum_{n=0}^{\infty} \frac{1}{z^n}$ 发散.

定理4.8 假设幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ ，它的收敛性有以下几种情况：

(1) 只在 z = a 处收敛；

(2) 在圆内 $D(a, R) = \{z; |z - a| < R, R > 0\}$ 绝对收敛；在圆外发散；而在圆周 $C_R = \{z; |z - a| = R\}$ 上幂级数或收敛或发散，或某些点处收敛，情况较为复杂。 $R$ 被称为幂级数的收敛半径。

(3) 在整个复平面 $\mathfrak{C}$ 上收敛.

以上第(1)种情况为 $R = 0$ ; (3) 为 $R = +\infty$ ; (2) 为 $0 < R < +\infty$ , 此时 $D(a, R) = \{z; |z - a| < R\}$ 称为幂级数 $\sum_{n=0}^{\infty} C_n(z - a)^n$ 的收敛域.

定理4.9 幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ 的收敛半径为

(1) $R = \frac{1}{\lim_{n\to\infty}|C_n|^{\frac{1}{n}}}$ 

(4.10) 

$$
(2) R = \lim _ {n \rightarrow \infty} \left| \frac {C _ {n}}{C _ {n + 1}} \right|\tag{4.11}
$$

例3 求级数 $\sum_{n=0}^{\infty}\left(\frac{n+2}{3n+1}\right)^{n}(z-4)^{n}$ 的收敛半径.

解 因为 $\lim_{n\to \infty}|C_n|^{\frac{1}{n}} = \lim_{n\to \infty}\frac{n + 2}{3n + 1} = \frac{1}{3}$ ，所以由（4.10）式知 $R = 3$ 

例4 求 $\sum_{n=0}^{\infty} \frac{2^n}{1+3^n} z^n$ 的收敛半径.

$$
C _ {n} = \frac {2 ^ {n}}{1 + 3 ^ {n}} = \frac {2 ^ {n}}{3 ^ {n}} \cdot \frac {1}{1 + \left(\frac {1}{3}\right) ^ {n}} = \left(\frac {2}{3}\right) ^ {n} \frac {1}{1 + \left(\frac {1}{3}\right) ^ {n}},
$$

$$
C _ {n + 1} = \left(\frac {2}{3}\right) ^ {n + 1} \frac {1}{1 + \left(\frac {1}{3}\right) ^ {n + 1}}
$$

$$
R = \lim _ {n \rightarrow \infty} \frac {C _ {n}}{C _ {n + 1}} = \frac {3}{2}
$$

定理4.10 假设幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ 有收敛半径 $R$ , 设在 $\{z; |z - a| < R\}$ 中幂级数收敛于和函数

$$
f (z) = \sum_ {n = 0} ^ {\infty} C _ {n} (z - a) ^ {n} \quad (\mid z - a \mid <   R)
$$

则 $f(z)$ 具有以下性质：

(1) (逐项求导性) 对所有的 $k$ , 有

$$
f ^ {(k)} (z) = \sum_ {n = k} ^ {\infty} n (n - 1) \dots (n - k + 1) C _ {n} (z - a) ^ {n - k}\tag{4.12}
$$

成立，其中

$$
C _ {k} = \frac {f ^ {(k)} (a)}{k !} (k = 0, 1, 2, \dots) \quad \text { 规定 } f ^ {(0)} (z) = f (z)\tag{4.13}
$$

(2) 在收敛圆域 $D(a, R) = \{z; |z - a| < R\}$ 内解析；

(3) (逐项可积性) 对于 $D(a, R)$ 中的任意光滑曲线 $C$ 

$$
\int_ {C} f (z) \mathrm{d} z = \sum_ {n = 0} ^ {\infty} C _ {n} \int_ {C} (z - a) ^ {n} \mathrm{d} z\tag{4.14}
$$

当 $C$ 是连接 $a$ 与 $D(a, R)$ 内一点 $z$ 的光滑曲线 $C$ 时

$$
\int_ {C} f (z) \mathrm{d} z = \sum_ {n = 0} ^ {\infty} \frac {C _ {n}}{n + 1} (z - a) ^ {n + 1}\tag{4.15}
$$

(证略)

例 5 零阶贝塞尔(Bessel)函数为

$$
\begin{array}{r l} J _ {0} (z) & = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(n !) ^ {2}} \left(\frac {z}{2}\right) ^ {2 n} \\ & = 1 - \frac {z ^ {2}}{2 ^ {2}} + \frac {z ^ {4}}{2 ^ {2} \cdot 4 ^ {2}} - \frac {z ^ {6}}{2 ^ {2} \cdot 4 ^ {2} \cdot 6 ^ {2}} + \dots \end{array}\tag{4.16}
$$

求满足方程 $J_{1}(z) = -J_{0}^{\prime}(z)$ 的函数，此处 $J_{1}(z)$ 称为一阶贝塞尔函数.

解 对于

$$
J _ {0} (z) = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(n !) ^ {2}} \left(\frac {z}{2}\right) ^ {2 n}
$$

$$
R = \lim _ {n \rightarrow \infty} \left| \frac {C _ {n}}{C _ {n + 1}} \right| = \lim _ {n \rightarrow \infty} \frac {\frac {1}{(n !) ^ {2}} \frac {1}{2 ^ {2 n}}}{\frac {1}{[ (n + 1) ! ] ^ {2}} \frac {1}{2 ^ {2 n + 2}}} = + \infty
$$

所以幂级数(4.16)在 $|z| < +\infty$ 中收敛于 $J_0(z)$ ，可逐项求导

$$
\begin{array}{r l} J _ {0} ^ {\prime} (z) & = \left[ \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(n !) ^ {2} 2 ^ {2 n}} z ^ {2 n} \right] ^ {\prime} = \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n}}{(n !) ^ {2} 2 ^ {2 n}} (2 n) z ^ {2 n - 1} \\ & = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n + 1}}{[ (n + 1) ! ] ^ {2}} \cdot \frac {(n + 1)}{2 ^ {2 n + 1}} z ^ {2 n + 1} \\ & = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n + 1}}{n ! (n + 1) !} \left(\frac {z}{2}\right) ^ {2 n + 1} \\ & = - \frac {z}{2} + \frac {1}{1 ! 2 !} \left(\frac {z}{2}\right) ^ {3} - \frac {1}{2 ! 3 !} \left(\frac {z}{2}\right) ^ {5} + \dots \\ & \therefore J _ {1} (z) = - J _ {0} ^ {\prime} (z) = \frac {z}{2} - \frac {1}{1 ! 2 !} \left(\frac {z}{2}\right) ^ {3} + \frac {1}{2 ! 3 !} \left(\frac {z}{2}\right) ^ {5} + \dots \end{array}
$$

在 $|z| < +\infty$ 中亦收敛.

例6 验证在 $D(0,1) = \{z; |z| < 1\}$ 中 $\sum_{n=0}^{\infty}(n+1)z^n = \frac{1}{(1-z)^2}$ .

解 由(4.9)式知 $\sum_{n=0}^{\infty} z^n = \frac{1}{1-z}$ ( $|z| < 1$ ), 再由逐项可导性知

$$
\left(\frac {1}{1 - z}\right) ^ {\prime} = \left(\sum_ {n = 0} ^ {\infty} z ^ {n}\right) ^ {\prime} = \sum_ {n = 1} ^ {\infty} n z ^ {n - 1} \quad (| z | <   1)
$$

即

$$
\frac {1}{(1 - z) ^ {2}} = \sum_ {n = 0} ^ {\infty} (n + 1) z ^ {n} \quad (| z | <   1)
$$

## 2. 台劳级数

定义4.7 如果 $f(z)$ 在 $z = a$ 解析，则

$$
\begin{array}{r l} & f (a) + f ^ {\prime} (a) (z - a) + \frac {f ^ {\prime \prime} (a)}{2 !} (z - a) ^ {2} + \dots + \frac {f ^ {(k)} (a)}{k !} (z - a) ^ {k} + \dots \\ & = \sum_ {k = 0} ^ {\infty} \frac {f ^ {(k)} (a)}{k !} (z - a) ^ {k} \end{array} \tag {4.1}
$$

称为 $f(z)$ 在点 a 的台劳级数. $C_{k}=\frac{f^{(k)}(a)}{k!}\quad(k=0,1,2,\cdots)$ 称为
台劳系数. 如果 a = 0, 有

$$
\begin{array}{l} f (0) + f ^ {\prime} (0) z + \frac {f ^ {\prime \prime} (0)}{2 !} z ^ {2} + \dots + \frac {f ^ {(k)} (0)}{k !} z ^ {k} + \dots \\ = \sum_ {k = 0} ^ {\infty} \frac {f ^ {(k)} (0)}{k !} z ^ {k} \end{array}\tag{4.18}
$$

称为 $f(z)$ 的麦克劳林 (Maclaurin) 级数.

定理 4.11 （台劳定理） 假设 $f(z)$ 在区域 D 内解析， $D(a, R) = \{z; |z - a| < R\} \subset D$ ，则 $f(z)$ 在 $D(a, R)$ 中可展开成台劳
· 102 ·

级数，在 $D(a, R)$ 中级数收敛于 $f(z)$ ，即

$$
f (z) = \sum_ {k = 0} ^ {\infty} \frac {f ^ {(k)} (a)}{k !} (z - a) ^ {k} \quad (z \in \{z; | z - a | <   R \})\tag{4.19}
$$

且展开式是唯一的.

(证明见参考书目[1]91页)

推论1 假设 $f(z)$ 在区域 $D$ 内解析， $a \in D$ ，令 $z_0$ 是 $f(z)$ 的一个与 $a$ 距离最小的奇点，如果 $|z_0 - a| = R$ ，则

(1) 在 $\{z; |z-a| < R\}$ 中， $f(z)$ 的台劳级数 (4.17) 式收敛于 $f(z)$ ;

(2) 如果 $R_{1} > R$ ，则 $f(z)$ 的台劳级数 (4.17) 式在 $\{z; |z - a| < R_{1}\}$ 中不收敛.

事实上，如果 $f(z)$ 的台劳级数(4.17)式在 $\{z; |z - a| < R_1\}$ 中收敛 $(R_1 > R)$ ，则有 $z_0 \in \{z; |z - a| < R_1\}$ . 由定理4.10性质(1)知 $f(z)$ 在 $z_0$ 点解析，这与 $z_0$ 为 $f(z)$ 的奇点矛盾.

推论2 假设 $f(z)$ 在 $D(a, R) = \{z; |z - a| < R\}$ 中解析，所以可展开成台劳级数 $f(z) = \sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!}(z - a)^k (|z - a| < R)$ ，则由定理4.10知， $f(z)$ 在 $D(a, R)$ 中可以逐项求导、逐项积分。

我们必须熟记下列基本初等函数的麦克劳林展开式：

$$
(1) \mathrm{e} ^ {z} = \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !} \quad (| z | <   + \infty)\tag{4.20}
$$

$$
\sin z = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {2 n + 1}}{(2 n + 1) !} \quad (| z | <   + \infty)\tag{4.21}
$$

$$
(3) \cos z = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {2 n}}{(2 n) !} \quad (| z | <   + \infty)\tag{4.22}
$$

$$
(4) \mathrm{sh} z = \sum_ {n = 0} ^ {\infty} \frac {z ^ {2 n + 1}}{(2 n + 1) !} \quad (| z | <   + \infty)\tag{4.23}
$$

$$
\mathrm{ch} z = \sum_ {n = 0} ^ {\infty} \frac {z ^ {2 n}}{(2 n) !} \tag {5}
$$

$$
(| z | <   + \infty)\tag{4.24}
$$

$$
\frac {1}{1 - z} = \sum_ {n = 0} ^ {\infty} z ^ {n} \tag {6}
$$

$$
(| z | <   1)\tag{4.25}
$$

$$
\frac {1}{1 - u (z)} = \sum_ {n = 0} ^ {\infty} [ u (z) ] ^ {n} \qquad (\text {当} z \in D \text {时有} | u (z) | <   1)\tag{4.26}
$$

其中(4.26)式为(4.25)式的推广形式.

$$
(7) \ln (1 + z) = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{n + 1} z ^ {n + 1} \quad (| z | <   1)\tag{4.27}
$$

$$
\ln (1 - z) = - \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n} \quad (| z | <   1)\tag{4.28}
$$

这些公式的导出并不难(参见参考书目[1]95页).

对于一般初等函数的台劳展开, 如果用计算 $f(z)$ 的各阶导数的方法来求出台劳展开式中的系数, 有时是比较麻烦的. 我们可以利用基本初等函数的台劳公式及几何级数的求和公式 (4.26), 经过代换逐项求导、逐项积分等方法去求台劳展开式. 由定理11(台劳定理)台劳展开式的唯一性知, 这样得到的台劳展开式与利用系数公式求得的结果是一致的.

例 7 求 $\sin^{3}z$ 的麦克劳林级数.

解 利用三角恒等式 $\sin^3 z = \frac{3}{4}\sin z - \frac{1}{4}\sin 3z^{[\text{注} ]}$ 得

$$
\begin{array}{r l} \sin^ {3} z & = \frac {3}{4} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} z ^ {2 n + 1}}{(2 n + 1) !} - \frac {1}{4} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (3 z) ^ {2 n + 1}}{(2 n + 1) !} \quad (| z | <   + \infty) \\ & = \frac {3}{4} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} z ^ {2 n + 1}}{(2 n + 1) !} - \frac {3}{4} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} \cdot 9 ^ {n} z ^ {2 n + 1}}{(2 n + 1) !} \end{array}
$$

$$
\begin{array}{r l} {\sin^ {3} z = \sin z (1 - \cos^ {2} z) = \sin z \left(1 - \frac {\cos 2 z + 1}{2}\right) = \frac {1}{2} \sin z - \frac {1}{2} \sin z \cos 2 z} \\ & {= \frac {1}{2} \sin z - \frac {1}{2} [ \sin 3 z - \cos z \sin 2 z ] = \frac {1}{2} \sin z - \frac {1}{2} [ \sin 3 z - 2 \cos^ {2} z \sin z ]} \\ & {= \frac {3}{2} \sin z - \frac {1}{2} \sin 3 z - \sin^ {3} z, \text {所以} \sin^ {3} z = \frac {3}{4} \sin z - \frac {1}{4} \sin 3 z} \end{array}
$$

$$
= \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} 3 (1 - 9 ^ {n})}{4 (2 n + 1) !} z ^ {2 n + 1} \quad (| z | <   + \infty)
$$

例8 将函数 $f(z) = \frac{1}{1 - z}$ 在 $z = \mathrm{i}$ 点展开台劳级数.

$$
\begin{array}{r l} \frac {1}{1 - z} & = \frac {1}{1 - \mathrm{i} - (z - \mathrm{i})} \\ & = \frac {1}{1 - \mathrm{i}} \cdot \frac {1}{1 - \frac {z - \mathrm{i}}{1 - \mathrm{i}}} \left(\left| \frac {z - \mathrm{i}}{1 - \mathrm{i}} \right| <   1\right) \\ & = \frac {1}{1 - \mathrm{i}} \sum_ {n = 0} ^ {\infty} \left(\frac {z - \mathrm{i}}{1 - \mathrm{i}}\right) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} \frac {1}{(1 - \mathrm{i}) ^ {n + 1}} (z - \mathrm{i}) ^ {n} \quad (| z - \mathrm{i} | <   \sqrt {2}) \end{array}
$$

例9 将函数 $f(z) = \mathrm{e}^z\cos z$ 展开麦克劳林级数.

解 由 $\cos z = \frac{1}{2} (\mathrm{e}^{\mathrm{i}z} + \mathrm{e}^{-\mathrm{i}z})$ ，得

$$
\begin{array}{r l} f (z) & = \mathrm{e} ^ {z} \cdot \cos z = \mathrm{e} ^ {z} \cdot \frac {1}{2} (\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}) = \frac {1}{2} [ \mathrm{e} ^ {(1 + \mathrm{i}) z} + \mathrm{e} ^ {(1 - \mathrm{i}) z} ] \\ & = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \frac {1}{n !} [ (1 + \mathrm{i}) z ] ^ {n} + \frac {1}{2} \sum_ {n = 0} ^ {\infty} \frac {1}{n !} [ (1 - \mathrm{i}) z ] ^ {n} \quad (| z | <   + \infty) \\ & = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \frac {1}{n !} [ (1 + \mathrm{i}) ^ {n} + (1 - \mathrm{i}) ^ {n} ] z ^ {n} \\ & = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \left[ \frac {1}{n !} (\sqrt {2} \mathrm{e} ^ {\mathrm{i} \frac {\pi}{4}}) ^ {n} + (\sqrt {2} \mathrm{e} ^ {- \frac {\pi}{4} \mathrm{i}}) ^ {n} \right] z ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} \frac {(\sqrt {2}) ^ {n}}{2 \cdot n !} 2 \cdot \cos \frac {n \pi}{4} z ^ {n} = \sum_ {n = 0} ^ {\infty} \frac {(\sqrt {2}) ^ {n}}{n !} \cos \frac {n \pi}{4} z ^ {n} \quad (| z | <   + \infty) \end{array}
$$

例10 已知 $f(z) = \sum_{n=1}^{\infty} \frac{(1 + \mathrm{i})^n}{n} z^n$ ，求 $f^{(3)}(0)$ .

解 $\sum_{n=1}^{\infty} \frac{(1 + \mathrm{i})^n}{n} z^n$ 的收敛半径

$$
R = \lim _ {n \rightarrow \infty} \left| \frac {\frac {(1 + i) ^ {n}}{n}}{\frac {(1 + i) ^ {n + 1}}{n + 1}} \right| = \frac {1}{| 1 + i |} = \frac {1}{\sqrt {2}}
$$

所以在 $D\left(0, \frac{1}{\sqrt{2}}\right)$ 中级数收敛. 设收敛于

$$
f (z) = \sum_ {n = 1} ^ {\infty} \frac {(1 + \mathrm{i}) ^ {n}}{n} z ^ {n} \quad \left(| z | <   \frac {1}{\sqrt {2}}\right)
$$

由性质(4.13)式知 $C_3 = \frac{f^{(3)}(0)}{3!}$ ，所以

$$
f ^ {(3)} (0) = 3! \cdot C _ {3} = 3! \cdot \frac {(1 + \mathrm{i}) ^ {3}}{3} = 4 (- 1 + \mathrm{i})
$$

在该题中,我们没有用先求出幂级数 $\sum_{n=1}^{\infty} \frac{(1+i)^n}{n} z^n$ 的和函数 $f(z)$ ,再对其求三次导数的方法得到它在 $z = 0$ 点的值,而是用收敛幂级数的和函数在收敛域中的性质(4.13)式求得.

例11 已知菲涅耳(Fresnel)积分 $C(z)$ 与 $S(z)$ :

$$
\begin{array}{r l} & {C (z) = \int_ {0} ^ {z} \cos (\zeta^ {2}) \mathrm{d} \zeta} \\ & {S (z) = \int_ {0} ^ {z} \sin (\zeta^ {2}) \mathrm{d} \zeta , \text {且} F (z) = C (z) + \mathrm{i} S (z)} \end{array}
$$

(1) 求证： $F(z)=\int_{0}^{z}\mathrm{e}^{\mathrm{i}\zeta^{2}}\mathrm{d}\zeta.$ 

(2) 给出 $F(z)$ 的幂级数表示式.

解（1）因为 $\mathrm{e}^{\mathrm{i}\zeta^2} = \cos (\zeta^2) + \mathrm{i}\sin (\zeta^2)$ ，所以

$$
F (z) = C (z) + S (z) = \int_ {0} ^ {z} \cos (\zeta^ {2}) \mathrm{d} \zeta + \mathrm{i} \int_ {0} ^ {z} \sin (\zeta^ {2}) \mathrm{d} \zeta
$$

$$
= \int_ {0} ^ {z} [ \cos (\zeta^ {2}) + \mathrm{i} \sin (\zeta^ {2}) ] \mathrm{d} \zeta = \int_ {0} ^ {z} \mathrm{e} ^ {\mathrm{i} \zeta^ {2}} \mathrm{d} \zeta
$$

$$
\begin{array}{r l} F (z) & = \int_ {0} ^ {z} \left[ \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (\zeta^ {2}) ^ {2 n}}{(2 n) !} + \mathrm{i} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (\zeta^ {2}) ^ {2 n + 1}}{(2 n + 1) !} \right] \mathrm{d} \zeta \\ & = \int_ {0} ^ {z} \left[ \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} \zeta^ {4 n}}{(2 n) !} + \mathrm{i} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} \zeta^ {4 n + 2}}{(2 n + 1) !} \right] \mathrm{d} \zeta \\ & = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} z ^ {4 n + 1}}{(4 n + 1) (2 n) !} + \mathrm{i} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} z ^ {4 n + 3}}{(4 n + 3) (2 n + 1) !} \end{array} \tag {2}
$$

## 3. 解析函数零点的孤立性及唯一性定理

定义4.8 设 $f(z)$ 在解析区域 $D$ 内一点 $z_0$ 处的值为零，即 $f(z_0) = 0$ ，则称 $z_0$ 为解析函数 $f(z)$ 的零点；如果 $f(z)$ 在 $z_0$ 点的某个邻域 $D(z_0, \delta) = \{z; |z - z_0| < \delta\}$ 中解析， $f(z_0) = 0$ ，但在 $D(z_0, \delta)$ 中除 $z_0$ 外， $f(z)$ 处处不为零，则称 $z_0$ 为 $f(z)$ 的孤立零点。

定义4.9 设 $f(z)$ 在 $D(z_0, R) = \{z; |z - z_0| < R\}$ 中解析，若 $f(z)$ 在 $D(z_0, R)$ 中台劳展开式的系数

$$
\left. \begin{array}{l} f (z _ {0}) = 0, f ^ {\prime} (z _ {0}) = 0, \dots \\ f ^ {(k - 1)} (z _ {0}) = 0 \quad f ^ {(k)} (z _ {0}) \neq 0 \quad (k \geqslant 1) \end{array} \right\}\tag{4.29}
$$

则称 $z_0$ 为 $f(z)$ 的 $k$ 级零点， $k = 1$ 时 $z_0$ 也称为 $f(z)$ 的单零点.

定理 4.12 不恒为零的解析函数, 它的零点必是孤立的.

证 设函数 $f(z)$ 在 $z_0$ 点的一个邻域 $D(z_0, \rho)$ 中解析，且 $f(z_0) = 0, f(z)$ 在 $D(z_0, \rho)$ 内的台劳展开式是

$$
\begin{array}{r l} f (z) & = C _ {1} (z - z _ {0}) + C _ {2} (z - z _ {0}) ^ {2} + \dots + C _ {n} (z - z _ {0}) ^ {n} \\ & + \dots \quad (\mid z - z _ {0} \mid <   \rho) \end{array}
$$

因为 $f(z)$ 不恒为零，所以 $C_{1}, C_{2}, \cdots$ 不全为零 $^{[注]}$ . 设 $z_{0}$ 为 $f(z)$ 的 m 级

零点 $(m\geqslant 1)$ ，有 $C_m\neq 0$ ，而 $n <   m$ 时， $C_n = 0$ ，则 $f(z)$ 又可表示为

$$
\begin{array}{r l} f (z) & = C _ {m} (z - z _ {0}) ^ {m} + C _ {m + 1} (z - z _ {0}) ^ {m + 1} + \dots \\ & = (z - z _ {0}) ^ {m} [ C _ {m} + C _ {m + 1} (z - z _ {0}) + \dots ] \\ & = (z - z _ {0}) ^ {m} \varphi (z) \end{array}
$$

其中 $\varphi(z)$ 在 $D(z_0, \rho)$ 中解析，也必为连续，且 $\varphi(z_0) = C_m \neq 0$ ，所以必可找到 $\delta > 0 (\delta \leqslant \rho)$ ，使当 $0 < |z - z_0| < \delta$ 时， $\varphi(z) \neq 0$ ，即在 $D(z_0, \delta)$ 中除了 $z_0$ 外， $f(z)$ 没有其他零点。所以，不恒为零的解析函数，其零点是孤立的。

推论1 假设 $f(z)$ 在区域 $D$ 内解析， $z_0 \in D$ ，如果存在 $D$ 内的一个点列 $\{z_n\} (n = 1, 2, \dots)$ ， $f(z_n) = 0 (n = 1, 2, \dots)$ ，且 $z_n \to z_0 (n \to \infty)$ ，则 $f(z) \equiv 0 (z \in D)$ .

推论2 假设 $f(z)$ 与 $g(z)$ 在区域 $D$ 内解析， $z_0 \in D$ ，如果存在 $D$ 内的一个点列 $\{z_n\} (n = 1, 2, \cdots)$ 有 $f(z_n) = g(z_n) (n = 1, 2, \cdots)$ ，当 $m \neq n$ 时， $z_m \neq z_n$ ，且 $z_n \to z_0 (n \to \infty)$ ，则 $f(z) \equiv g(z) (z \in D)$ .

推论3 洛必达法则(L'Hopital's Rule)假设 $f(z)$ 与 $g(z)$ 在 $z = z_0$ 处解析， $f(z_0) = g(z_0) = 0$ ，而 $g'(z_0) \neq 0$ ，则

$$
\lim _ {z \rightarrow z _ {0}} \frac {f (z)}{g (z)} = \frac {f ^ {\prime} \left(z _ {0}\right)}{g ^ {\prime} \left(z _ {0}\right)}\tag{4.30}
$$

该法则还可连续多次使用, 如果 $z_{0}$ 是 $f(z)$ 与 $g(z)$ 的 $k (k \geqslant 1)$ 级零点, 且 $g^{(k)}(z_{0}) \neq 0$ , 则

$$
\lim _ {z \rightarrow z _ {0}} \frac {f (z)}{g (z)} = \frac {f ^ {(k)} \left(z _ {0}\right)}{g ^ {(k)} \left(z _ {0}\right)}
$$

(证明见本章习题9)

例12 求极限：(1) $\lim_{z\to i}\frac{1 + z^6}{1 + z^2},$ (2) $\lim_{z\to 0}\frac{\sin z + \mathrm{sh}z - z^2}{z^5}.$ 

解 (1) $\lim_{z\to i}\frac{1 + z^6}{1 + z^2} = \lim_{z\to i}\frac{6z^5}{2z} = 3.$ 

$$
\begin{array}{r l} & (2) \lim _ {z \to 0} \frac {\sin z + \operatorname{sh} z - 2 z}{z ^ {5}} = \lim _ {z \to 0} \frac {\cos z + \operatorname{ch} z - 2}{5 z ^ {4}} \\ & \quad = \lim _ {z \to 0} \frac {- \sin z + \operatorname{sh} z}{2 0 z ^ {3}} = \lim _ {z \to 0} \frac {- \cos z + \operatorname{ch} z}{6 0 z ^ {2}} = \lim _ {z \to 0} \frac {\sin z + \operatorname{sh} z}{1 2 0 z} \\ & \quad = \lim _ {z \to 0} \frac {\cos z + \operatorname{ch} z}{1 2 0} = \frac {1}{6 0}. \end{array}
$$

或用台劳展开式

$$
\begin{array}{r l} \sin z + \operatorname{sh} z - 2 z & = \left(z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} + \dots\right) + \left(z + \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} + \dots\right) - 2 z \\ & = 2 \left(\frac {z ^ {5}}{5 !} + \frac {z ^ {9}}{9 !} + \dots + \frac {z ^ {4 n + 1}}{(4 n + 1) !} + \dots\right) \\ & (\mid z \mid <   + \infty) \\ \frac {\sin z + \operatorname{sh} z - 2 z}{z ^ {5}} & = 2 \left(\frac {1}{5 !} + \frac {z ^ {4}}{9 !} + \dots + \frac {z ^ {4 (n - 1)}}{(4 n + 1) !} + \dots\right) \\ & (\mid z \mid <   + \infty) \end{array}
$$

得

$$
\lim _ {z \rightarrow 0} \frac {\sin z + \operatorname{sh} z - 2 z}{z ^ {5}} = \frac {2}{5 !} = \frac {1}{6 0}
$$

定理4.13 设 $f(z)$ 在 $D(z_0, R) = \{z; |z - z_0| < R\}$ 中解析，则 $z_0$ 为 $f(z)$ 的 $k$ 级 $(k \geqslant 1)$ 零点的充分必要条件是 $f(z)$ 能表示成下面的形式

$$
f (z) = (z - z _ {0}) ^ {k} \varphi (z) \quad (k \text {为正整数})\tag{4.31}
$$

其中 $\varphi(z)$ 在 $z_0$ 点解析，且 $\varphi(z_0) = \frac{f^{(k)}(z_0)}{k!} \neq 0.$ 

推论 设 $f(z)$ 与 $g(z)$ 在 $z_0$ 点解析，且 $z_0$ 分别是 $f(z)$ 与 $g(z)$ 的 $m$ 与 $n$ 级零点 $(m, n$ 为正整数），则 $z_0$ 是 $f(z) \cdot g(z)$ 的 $m + n$ 级零点.

## 4. 罗朗级数

定义 4.10 设 $C_{n}$ 是复常系数 $(n=0, \pm1, \pm2, \cdots)$ ，双边级数

$$
\sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - a) ^ {n} = \sum_ {n = 1} ^ {\infty} C _ {- n} (z - a) ^ {- n} + \sum_ {n = 0} ^ {\infty} C _ {n} (z - a) ^ {n}\tag{4.32}
$$

若等式右边两级数收敛，则称 $\sum_{n = -\infty}^{+\infty}C_n(z - a)^n$ 为收敛级数，称为罗朗级数.

定理4.14 设罗朗级数 $\sum_{n=-\infty}^{+\infty} C_n(z-a)^n$ 在圆环 $D(a, r, R) = \{z; r < |z - a| < R\}$ 内收敛于和函数 $f(z)$ ，则在该圆环内 $f(z)$ 解析.

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - a) ^ {n} \quad (0 \leqslant r <   | z - a | <   R)
$$

且可逐项求导、逐项积分.

定理4.15（罗朗定理）设 $f(z)$ 在环域 $D(a, r, R) = \{z; r < |z - a| < R\}$ 内解析 $(0 \leqslant r < R)$ ，则在此圆环内，函数可展开成罗朗级数

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - a) ^ {n} \quad (r <   | z - a | <   R)\tag{4.33}
$$

其中系数

$$
C _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {\rho}} \frac {f (\zeta)}{(\zeta - z _ {0}) ^ {n + 1}} d \zeta (n = 0, \pm 1, \dots)\tag{4.34}
$$

$C_{\rho} = \{z; |z - a| = \rho\} (r < \rho < R)$ 沿逆时针方向，且其展开式是唯一的.

(证明见参考书目[1]定理4.4.1)

例13 求函数 $f(z) = \frac{3}{2 + z - z^2}$ 在以奇点 $z_0 = -1$ 与 $z_1 = 2$ 的各解析环域中的罗朗展开式.

解 因为 $f(z) = \frac{3}{2 + z - z^2} = \frac{1}{2 - z} + \frac{1}{z + 1}$ ，解析函数的奇点为 $z_0 = -1, z_1 = 2$ ，则以 $z_0 = -1$ 为中心的解析环域为（见图4-1(a))

$$
D _ {1} = \{z; 0 <   | z + 1 | <   3 \};
$$

$$
D _ {2} = \{z; 3 <   | z + 1 | <   + \infty \}.
$$

以 $z_{1} = 2$ 为中心的解析环域为（见图4-1(b))

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/24533f8484b7e73ffed5031a7a763b9690a5fe098bd0cbf53516ec271291ba85.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/f8bc8bd0aaff694f100d75352cbc6794ec9a8bcfe9ff95dfb5e90e1399f45f76.jpg)



(b)



图4-1


$$
D _ {3} = \{z; 0 <   | z - 2 | <   3 \};
$$

$$
D _ {4} = \{z; 3 <   | z - 2 | <   + \infty \}.
$$

(1) 因为 $f(z)=\frac{3}{2+z-z^{2}}$ 在 $D_{1}=\{z;0<|z+1|<3\}$ 中解析, 而

$$
\begin{array}{r l} \frac {1}{2 - z} & = \frac {1}{3 - (z + 1)} = \frac {1}{3} \frac {1}{1 - \frac {z + 1}{3}} \\ & = \sum_ {n = 0} ^ {\infty} \frac {(z + 1) ^ {n}}{3 ^ {n + 1}} \quad (| z + 1 | <   3) \end{array}
$$

所以

$$
\begin{array}{r l} f (z) & = \frac {1}{2 - z} + \frac {1}{z + 1} \\ & = \frac {1}{z + 1} + \sum_ {n = 0} ^ {\infty} \frac {(z + 1) ^ {n}}{3 ^ {n + 1}} \quad (0 <   | z + 1 | <   3) \end{array}
$$

(2) 因为 $f(z) = \frac{3}{2 + z - z^2}$ 在 $D_2 = \{z; 3 < |z + 1| < +\infty\}$ 中解析，且

$$
\begin{array}{r l} \frac {1}{2 - z} & = \frac {1}{3 - (z + 1)} = \frac {- 1}{z + 1} \frac {1}{1 - \frac {3}{z + 1}} \\ & = - \sum_ {n = 0} ^ {\infty} \frac {3 ^ {n}}{(z + 1) ^ {n + 1}} \quad (| z + 1 | > 3) \end{array}
$$

所以

$$
\begin{array}{r l} f (z) & = \frac {1}{2 - z} + \frac {1}{z + 1} \\ & = \frac {1}{z + 1} - \sum_ {n = 0} ^ {\infty} \frac {3 ^ {n}}{(z + 1) ^ {n + 1}} \quad (3 <   | z + 1 | <   + \infty) \end{array}
$$

同理可推得

(3) 

$$
\begin{array}{r l} f (z) & = - \frac {1}{z - 2} + \frac {1}{z + 1} = - \frac {1}{z - 2} + \frac {1}{z - 2 + 3} \\ & = - \frac {1}{z - 2} + \frac {1}{3} \frac {1}{1 + \frac {z - 2}{3}} \\ & = - \frac {1}{z - 2} + \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {(z - 2) ^ {n}}{3 ^ {n + 1}} (0 <   | z - 2 | <   3) \end{array}
$$

$$
\begin{array}{r l} f (z) & = - \frac {1}{z - 2} + \frac {1}{z + 1} = - \frac {1}{z - 2} + \frac {1}{z - 2 + 3} \\ & = - \frac {1}{z - 2} + \frac {1}{z - 2} \cdot \frac {1}{1 + \frac {3}{z - 2}} \\ & = - \frac {1}{z - 2} + \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {3 ^ {n}}{(z - 2) ^ {n + 1}} \end{array}
$$

$$
(3 <   | z - 2 | <   + \infty)
$$

例14 证明 $\operatorname{ch}\left(z + \frac{1}{z}\right) = \sum_{n=-\infty}^{+\infty} C_n z^n$ ，其中

$$
C _ {n} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos n \theta \mathrm{ch} (2 \cos \theta) \mathrm{d} \theta
$$

证 因为 $\operatorname{ch}\left(z + \frac{1}{z}\right)$ 在 $0 < |z| < +\infty$ 中解析，取 $C = \{z; |z| = 1\}$ ， $\operatorname{ch}\left(z + \frac{1}{z}\right)$ 在 $0 < |z| < +\infty$ 中的罗朗展开式为

$$
\operatorname{ch} \left(z + \frac {1}{z}\right) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} z ^ {n}
$$

由罗朗定理(定理 4.15)知,系数

$$
\begin{array}{r l} & {C _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z \quad (n = 0, \pm 1, \pm 2, \dots)} \\ & {\qquad = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \frac {\operatorname{ch} \left(z + \frac {1}{z}\right)}{z ^ {n + 1}} \mathrm{d} z} \\ & {\qquad = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \frac {\frac {1}{2} \left(\mathrm{e} ^ {z + \frac {1}{z}} + \mathrm{e} ^ {- z - \frac {1}{z}}\right)}{z ^ {n + 1}} \mathrm{d} z \quad (\text {令} C: z (\theta) = \mathrm{e} ^ {\mathrm{i} \theta}, 0 \leqslant \theta \leqslant 2 \pi ,} \\ & {\qquad \qquad z (\theta) = \cos \theta + \mathrm{i} \sin \theta)} \end{array}
$$

$$
\begin{array}{r l} & {= \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {1}{2} \frac {\mathrm{e} ^ {2 \cos \theta} + \mathrm{e} ^ {- 2 \cos \theta}}{\mathrm{e} ^ {\mathrm{i} n \theta}} \mathrm{d} \theta} \\ & {= \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \mathrm{ch} (2 \cos \theta) (\cos n \theta - \mathrm{i} \sin n \theta) \mathrm{d} \theta} \\ & {= \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos n \theta \mathrm{ch} (2 \cos \theta) \mathrm{d} \theta \quad \left(\text {因为} \int_ {0} ^ {2 \pi} \sin n \theta \mathrm{ch} (2 \cos \theta) \mathrm{d} \theta = 0\right)} \end{array}
$$

## 【思考题及解答】

1. 对于一般形式的幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ ( $a \neq 0$ ), 阿贝尔 (Abel) 定理[注1]应如何叙述?试证明阿贝尔定理的后半部分.

答（1）对于幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ ( $a \neq 0$ ) 的阿贝尔定理：如果幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ 在 $z = z_0$ ( $z_0 \neq a$ ) 处收敛，那么当 $z \in \{z; |z - a| < |z_0 - a|\}$ 时，幂级数绝对收敛；如果幂级数在 $z = z_1$ 处发散，那么当 $z \in \{z; |z - a| > |z_1 - a|\}$ 时，幂级数发散.

(2) 证 如果当幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ 在 $z = z_1$ 处发散时定理的结论不成立，即假设点 $z_2 \in \{z; |z - a| > |z_1 - a|\}$ 在 $z_2$ 处的幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ 是收敛的。（此时因为 $z_1 \in \{z; |z - a| < |z_2 - a|\}$ ）由定理的前半部分可知，此时幂级数在 $\{z; |z - a| < |z_2 - a|\}$ 中必绝对收敛，即幂级数在 $z_1$ 点也是收敛的，这与我们的假设矛盾。证毕。

2. 对于定理 4.1.8 $^{[注2]}$ ，请用幂级数的一般形式 $\sum_{n=0}^{n} C_{n}(z-a)^{n} (a \neq 0)$ 写出相应的结论.

解 对于幂级数的一般形式 $\sum_{n=0}^{\infty} C_n (z - a)^n$ ( $a \neq 0$ ) 的结论, 请详见本章定理 4.10; 而 [注 2] 所述结论, 即为本章定理 4.10 中 $a = 0$ 时的情况.

3. 若幂级数 $\sum_{n=0}^{\infty} C_n (z-1)^n$ 在点 $z = 0$ 处收敛，在点 $z = 2$ 处发散，试问幂级数在 $z = \frac{1}{2}$ 与 $z = 3$ 处的敛散性.

答 已知幂级数 $\sum_{n=0}^{\infty} C_n (z-1)^n$ 在 $z = 0$ 处收敛, 由题1(阿贝尔定理)的前

[注2] 定理 设幂级数 $\sum_{n=0}^{\infty} C_n z^n$ 的收敛半径为 $R$ , 并设在收敛圆 $\{z; |z| < R\}$ 内幂级数 $\sum_{n=0}^{\infty} C_n z^n$ 收敛于和函数 $f(z)$ , 则

(1°) 在收敛圆 $\{z; |z| < R\}$ 内，幂级数可以逐项求导直至任意阶，即

$$
f ^ {\prime} (z) = \left(\sum_ {n = 0} ^ {\infty} C _ {n} z ^ {n}\right) ^ {\prime} = \sum_ {n = 0} ^ {\infty} \left(C _ {n} z ^ {n}\right) ^ {\prime} = \sum_ {n = 0} ^ {\infty} n C _ {n} z ^ {n - 1}.\tag{1}
$$

一般有

$$
\begin{array}{r l} f ^ {(n)} (z) & = n! C _ {n} + \frac {(n + 1) !}{1 !} C _ {n + 1} z + \dots + \frac {(n + k) !}{k !} C _ {n + k} z ^ {k} + \dots \\ & (n = 1, 2, \dots) \quad (| z | <   R), \end{array}\tag{2}
$$

且上式右边的级数与原级数有相同的收敛半径 $R$ ，收敛圆亦为 $\{z; |z| < R\}$ ，同时有 $f^{(n)}(0) = n!$ $C_n$ ，所以

$$
C _ {n} = \frac {f ^ {(n)} (0)}{n !} \quad (n = 0,   1,   2,   \dots ,   \text {记}   0! = 1).\tag{3}
$$

(2°) 由(2)式可见, 幂级数 $\sum_{n=0}^{\infty} C_n z^n$ 的和函数在 $|z| < R$ 内解析.

(3°) 对于收敛圆 $\{z; |z| < R\}$ 内的任意分段光滑曲线 C，幂级数可以逐项求积分

$$
\int_ {C} f (z) \mathrm{d} z = \int_ {C} \left(\sum_ {n = 0} ^ {\infty} C _ {n} z ^ {n}\right) \mathrm{d} z = \sum_ {n = 0} ^ {\infty} C _ {n} \int_ {C} z ^ {n} \mathrm{d} z \quad (| z | <   R).\tag{4}
$$

如果 $C$ 是连接原点到 $|z| < R$ 内一点 $z$ 的分段光滑曲线，则

$$
\int_ {C} f (z) \mathrm{d} z = \sum_ {n = 0} ^ {\infty} \frac {C _ {n}}{n + 1} z ^ {n + 1} \quad (\mid z \mid <   R).\tag{5}
$$

等式右边的级数与原级数具有相同的收敛半径 R.

半部分可知，当 $z \in \{z; |z - 1| < |0 - 1|\}$ 时，幂级数绝对收敛， $z = \frac{1}{2}$ 处有 $\frac{1}{2} \in \{z; |z - 1| < 1\}$ 成立，所以幂级数在 $z = \frac{1}{2}$ 处收敛；又已知幂级数 $\sum_{n=0}^{\infty} C_n(z - 1)^n$ 在 $z = 2$ 处发散。同样，由题1（阿贝尔定理）的后半部分可知，当 $z \in \{z; |z - 1| > |2 - 1|\}$ 时，幂级数发散，而在 $z = 3$ 处有 $3 \in \{z; |z - 1| > 1\}$ 成立，所以幂级数在 $z = 3$ 处发散。

4. 下列结论是否必然正确？为什么？请举例说明：

(1) 幂级数在它的收敛圆上处处收敛；

(2) 幂级数在它的收敛圆上处处不收敛.

答 否. 幂级数在它的收敛圆上未必处处收敛或处处不收敛, 因为幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ 的收敛半径 $R$ ( $0 \leqslant R \leqslant +\infty$ ) 求得后, 只能说明在 $\{z; |z - a| < R\}$ 内幂级数是收敛的; 在 $\{z; |z - a| > R\}$ 中幂级数是发散的.

至于在收敛圆 $\{z; |z - a| = R\}$ 上, 幂级数的收敛与否视系数 $C_n$ 的情况来确定. 例如, 幂级数 $\sum_{n=1}^{\infty} \frac{(z - 1)^n}{n}$ 的收敛半径为 1, 其收敛圆为 $\{z; |z - 1| = 1\}$ , 在收敛圆上的点 $z = 0$ 处, 幂级数 $\sum_{n=1}^{\infty} \frac{(-1)^n}{n}$ 是收敛的; 在收敛圆上另一点 $z = 2$ 处幂级数 $\sum_{n=1}^{\infty} \frac{1}{n}$ 是发散的.

当然, 幂级数 $\sum_{n=0}^{\infty} C_n (z - a)^n$ 在收敛圆上也可能处处收敛或处处不收敛. 例如, 幂级数 $\sum_{n=0}^{\infty} z^n$ 的收敛半径为 1, 它在收敛圆 $\{z; |z| = 1\}$ 上处处不收敛 (因为一般项 $z^n$ 当 $n \to \infty$ 时不趋于零); 幂级数 $\sum_{n=1}^{\infty} \frac{z^n}{n^2}$ 的收敛半径亦为 1, 但它在收敛圆上处处收敛. 事实上, 当幂级数 $\sum_{n=1}^{\infty} \frac{z^n}{n^2}$ 在收敛圆 $\{z; |z| = 1\}$ 上时, 级数的一般项 $\left|\frac{z^n}{n^2}\right| = \frac{|z|^n}{n^2} = \frac{1}{n^2}$ , 因为 $\sum_{n=1}^{\infty} \frac{1}{n^2}$ 收敛, 所以 $\sum_{n=1}^{\infty} \left|\frac{z^n}{n^2}\right|$ 在 $\{z; |z| = 1\}$ 上收敛, 因此 $\sum_{n=1}^{\infty} \frac{z^n}{n^2}$ 在 $\{z; |z| = 1\}$ 上处处收敛.

5. 如果 $\lim_{n\to \infty}\left|\frac{C_{n + 1}}{C_n}\right|$ 存在 $(\neq \infty)$ ，问下列三个幂级数 $\sum_{n = 0}^{\infty}C_nz^n,\sum_{n = 0}^{\infty}\frac{C_n}{n + 1} z^{n + 1},\sum_{n = 1}^{\infty}n\cdot C_nz^{n - 1}$ 

是否有相同的收敛半径？

答 是具有相同的收敛半径. 因为 $\lim_{n\to \infty}\left|\frac{C_{n + 1}}{C_n}\right|$ 存在 $(\neq \infty)$ , 对于幂级数 $\sum_{n = 0}^{\infty}C_nz^n$ ，其收敛半径为 $R = \lim_{n\to \infty}\left|\frac{C_n}{C_{n + 1}}\right| = \frac{1}{\lim_{n\to \infty}\left|\frac{C_{n + 1}}{C_n}\right|}\neq 0$ 存在且不为0. 此时，幂级数 $\sum_{n = 0}^{\infty}\frac{C_n}{n + 1} z^{n + 1}$ 的收敛半径 $R_{1} = \lim_{n\to \infty}\left|\frac{\frac{C_n}{n + 1}}{\frac{C_{n + 1}}{n + 2}}\right| = \lim_{n\to \infty}\left|\frac{C_n}{C_{n + 1}}\right| = R$ ，同时亦有幂级数 $\sum_{n = 1}^{\infty}nC_nz^{n - 1}$ 的收敛半径 $R_{2} = \lim_{n\to \infty}\left|\frac{nC_{n + 1}}{(n + 1)C_{n + 2}}\right| = \lim_{n\to \infty}\left|\frac{C_{n + 1}}{C_{n + 2}}\right| = R$ ，所以三者的收敛半径相同.

6. 试问函数 $f(z) = \frac{\mathrm{e}^z}{(z - 1)(z - 2)(z + 1)}$ 在 $z = \mathbf{i}$ 处展开的台劳级数的收敛半径是什么？

解 因为函数 $f(z) = \frac{\mathrm{e}^z}{(z - 1)(z - 2)(z + 1)}$ 在复平面 $\mathfrak{C}$ 上的奇点为

$$
z _ {1} = 1, z _ {2} = 2, z _ {3} = - 1
$$

开的台劳(Taylor)级数 $\sum_{n=0}^{\infty} C_n (z - i)^n$ 的收敛半径 $R$ 应为

$R = \min_{1\leqslant k\leqslant 3}\{|z_k - i|\} = \sqrt{2}$ （见图4-2）

7. 函数 $f(z) = \frac{1}{\cos z}$ 在 $z = 0$ 处的麦克劳林级数的收敛半径是什么？

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/600545895b048637cd15b66f9cee6582092db7256e9b2be42b29d8dff452a11f.jpg)


解 $f(z) = \frac{1}{\cos z}$ 在全平面 $\mathfrak{G}$ 上的奇点为


图4-2


$$
z _ {k} = \left(k + \frac {1}{2}\right) \pi (k = 0, \pm 1, \pm 2, \dots)
$$

所以 $f(z)$ 在 z=0 处展开的麦克劳林 (Maclaurin)

级数 $\sum_{n = 0}^{+\infty}C_nz^n$ 的收敛半径 $R$ 为：

$$
R = \min _ {- \infty <   k <   + \infty} | z _ {k} | = \frac {\pi}{2} (\text {见图4 - 3})
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/1716f0721e584e13e7706f8291be5c70b578eba0d1021a58a294b45f19ef0c7e.jpg)


10. 试问函数 $f(z) = \frac{1}{z(z^2 - 1)}$ 可以在 $z = 0$ ，

图4-3

$z = 1, z = -1$ 为中心的哪些环域中展开成罗朗级数，它们的罗朗级数各具什么形式？（只须指出环域及级数形式，不必具体写出罗朗展开式）

解 函数 $f(z) = \frac{1}{z(z^2 - 1)}$ 在 $\mathfrak{G} \setminus \{0, 1, -1\}$ 上解析.

（1）在以 $z = 0$ 为中心的环域： $\{z;0 < |z| < 1\}$ 与 $\{z;0 < |z| < +\infty \}$ 中展开的罗朗级数形式为：

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} z ^ {n} (\text { 见   图 } 4 - 4)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/af9245df38e83d749ca09954a3b94b1b697e4a125082308e6cd6eff77642a62d.jpg)



图4-4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/c007bd1e074855cfec98c8706830d5402b41d547a56dfd1045d66c6048289e43.jpg)



图4-5


(2) 在以 $z = 1$ 为中心的环域: $\{z; 0 < |z - 1| < 1\}$ 与 $\{z; 1 < |z - 1| < 2\}$ 与 $\{z; 2 < |z - 1| < +\infty\}$ 中展开的罗朗级数形式为

$f(z) = \sum_{n = -\infty}^{+\infty}C_n(z - 1)^n$ （见图4-5）

(3) 在 z = -1 为中心的环域：

$$
\{z; 0 <   | z + 1 | <   1 \}
$$

$$
\{z; 1 <   | z + 1 | <   2 \}
$$

$$
\{z; 2 <   | z + 1 | <   + \infty \}
$$

中展开的罗朗级数形式为：

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z + 1) ^ {n} (\text {见图4-6})
$$

11. 罗朗定理中的罗朗系数公式

$$
C _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {R}} \frac {f (\zeta)}{(\zeta - z _ {0}) ^ {n + 1}} \mathrm{d} \zeta (n = 0, \pm 1, \dots)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/6a09e969a948c5016ff3cbf0e89d3fd88f61838a539976d24da2923314907fbf.jpg)


是否可用高阶导数的柯西积分公式写为 $C_n = \frac{1}{n!} f^{(n)}(z_0)$ ? 为什么?

图4-6

答 不可以. 这是因为由罗朗定理的条件知 $f(z)$ 只在环域 $\{z; R_1 < |z - z_0| < R_2\}$ 内解析. 罗朗系数公式 $C_n = \frac{1}{2\pi i} \oint_{C_R} \frac{f(\zeta)}{(\zeta - z_0)^{n+1}} \mathrm{d}\zeta (n = 0, \pm 1, \dots)$ , 其中 $C_R = \{z; |z - z_0| = R\} (R_1 < R < R_2)$ , 所以该积分式中的 $f(\zeta)$ 在 $C_R$ 及其内部并非解析, 该复积分不符合高阶导数柯西积分公式的条件, 所以不能写为 $C_n = \frac{1}{n!} f^{(n)}(z_0)$ 的形式.

12. 在幂级数 $\cdots + \frac{1}{z^3} + \frac{1}{z^2} + \frac{1}{z} + 1 + z + z^2 + \cdots$ 中，由于

$$
\begin{array}{l} z + z ^ {2} + \dots + z ^ {n} + \dots = \frac {z}{1 - z} \\ 1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots + \frac {1}{z ^ {n}} + \dots = \frac {1}{1 - \frac {1}{z}} = \frac {- z}{1 - z} \end{array}
$$

所以其和函数为 $f(z) = \frac{z}{1 - z} -\frac{z}{1 - z} = 0.$ 试问该结论是否正确？

答 不正确. 因为幂级数

$$
\begin{array}{r l} & {\sum_ {n = - \infty} ^ {+ \infty} z ^ {n} = \dots + \frac {1}{z ^ {3}} + \frac {1}{z ^ {2}} + \frac {1}{z} + 1 + z + z ^ {2} + \dots = \sum_ {n = - \infty} ^ {0} z ^ {n} + \sum_ {n = 1} ^ {\infty} z ^ {n}} \\ & {\sum_ {n = 1} ^ {\infty} z ^ {n} = z + z ^ {2} + \dots = z (1 + z + \dots + z ^ {n - 1} + \dots) = \frac {z}{1 - z} (\mid z \mid <   1)} \\ {\text {而}} & {\sum_ {n = - \infty} ^ {0} z ^ {n} = 1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots = \frac {1}{1 - \frac {1}{z}} = - \frac {z}{1 - z} (\left| \frac {1}{z} \right| <   1 \text {即} \mid z \mid > 1)} \end{array}
$$

所以上面两个级数的收敛域是不同的，因而不可能有 $f(z) = \sum_{n=-\infty}^{+\infty} z^n = \frac{z}{1-z} - \frac{z}{1-z} = 0$ 成立的结论.

## 【习题及解答】

1. 判断下列级数的敛散性.
(1) $\sum_{n=1}^{\infty}\frac{i^{n}}{n};$ (2) $\sum_{n=1}^{\infty}\left(\frac{1-3i}{2}\right)^{n}.$ 

$$
\begin{array}{r l} \text {解} & (1) \sum_ {n = 1} ^ {\infty} \frac {\mathrm{i} ^ {n}}{n} = \frac {\mathrm{i}}{1} + \frac {\mathrm{i} ^ {2}}{2} + \frac {\mathrm{i} ^ {3}}{3} + \frac {\mathrm{i} ^ {4}}{4} + \dots \\ & \qquad + \frac {\mathrm{i} ^ {4 k + 1}}{4 k + 1} + \frac {\mathrm{i} ^ {4 k + 2}}{4 k + 2} + \frac {\mathrm{i} ^ {4 k + 3}}{4 k + 3} + \frac {\mathrm{i} ^ {4 k + 4}}{4 k + 4} + \dots \\ & = \mathrm{i} - \frac {1}{2} - \frac {\mathrm{i}}{3} + \frac {1}{4} + \dots + \frac {\mathrm{i}}{4 k + 1} - \frac {1}{4 k + 2} \\ & \qquad - \frac {\mathrm{i}}{4 k + 3} + \frac {1}{4 k + 4} + \dots \\ & = - \left[ \frac {1}{2} - \frac {1}{4} + \frac {1}{6} + \dots + \frac {(- 1) ^ {n - 1}}{2 n} + \dots \right] \\ & \qquad + \mathrm{i} \left[ 1 - \frac {1}{3} + \frac {1}{5} + \dots + \frac {(- 1) ^ {n - 1}}{2 n - 1} + \dots \right] \\ & = - \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n - 1}}{2 n} + \mathrm{i} \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n - 1}}{2 n - 1} \end{array}
$$

复级数 $\sum_{n=1}^{\infty} \frac{\mathrm{i}^{n}}{n}$ 的实部与虚部分别为两个收敛的交错级数. 根据定理 4.3 可知复级数 $\sum_{n=1}^{\infty} \frac{\mathrm{i}^{n}}{n}$ 是收敛的, 但是 $\sum_{n=1}^{\infty} \left| \frac{\mathrm{i}^{n}}{n} \right| = \sum_{n=1}^{\infty} \frac{1}{n}$ 是发散的, 所以复数项级数 $\sum_{n=1}^{\infty} \frac{\mathrm{i}^{n}}{n}$ 只是条件收敛而非绝对收敛.

(2) 令 $z = \frac{1 - 3\mathrm{i}}{2}$ , 此时

$$
| z | = \frac {| 1 - 3 \mathrm{i} |}{2} = \frac {\sqrt {1 0}}{2} > 1
$$

所以复数项级数的一般项 $z^n = \left(\frac{1 - 3\mathrm{i}}{2}\right)^n$ 不趋于0，因此由定理4.4知级数 $\sum_{n=1}^{\infty}\left(\frac{1 - 3\mathrm{i}}{2}\right)^n$ 发散.

2. 计算积分 $\oint_{|z| = \frac{1}{2}}\left(\sum_{n = -1}^{(s)}z^n\right)\mathrm{d}z.$ 

解

$$
\begin{array}{r l} & {\oint_ {| z | = \frac {1}{2}} \Bigl (\sum_ {n = - 1} ^ {\infty} z ^ {n} \Bigr) \mathrm{d} z = \oint_ {| z | = \frac {1}{2}} \Bigl [ \frac {1}{z} + \sum_ {n = 0} ^ {\infty} z ^ {n} \Bigr ] \mathrm{d} z} \\ & {= \oint_ {| z | = \frac {1}{2}} \frac {1}{z} \mathrm{d} z + \oint_ {| z | = \frac {1}{2}} \Bigl (\sum_ {n = 0} ^ {\infty} z ^ {n} \Bigr) \mathrm{d} z \quad \left(\because \sum_ {n = 0} ^ {\infty} z ^ {n} = \frac {1}{1 - z} (| z | <   1)\right)} \\ & {= \oint_ {| z | = \frac {1}{2}} \frac {1}{z} \mathrm{d} z + \oint_ {| z | = \frac {1}{2}} \frac {1}{1 - z} \mathrm{d} z \quad \left(\because \frac {1}{1 - z} \text {在} | z | \leqslant \frac {1}{2} \text {上解析}\right)} \\ & {= 2 \pi \mathrm{i} + 0 = 2 \pi \mathrm{i}} \end{array}
$$

3. 求下列幂级数的收敛半径与收敛圆.
(1) $\sum_{n=1}^{\infty}\frac{2^{n}}{n^{2}}z^{n};$ (2) $\sum_{n=1}^{\infty}\frac{(z-1)^{n}}{n};$ (3) $\sum_{n=1}^{\infty}nz^{n};$ (4) $\sum_{n=1}^{\infty}\frac{z^{n}}{n};$ (5) $\sum_{n=0}^{\infty}\frac{z^{n}}{e^{n}};$ (6) $\sum_{n=1}^{\infty}n!z^{n};$ (7) $\sum_{n=1}^{\infty}\frac{\lg n^{n}}{n!}z^{n};$ (8) $\sum_{n=1}^{\infty}\left(1-\frac{1}{n}\right)^{n}z^{n}.$ 

解 (1) $\sum_{n=1}^{\infty} \frac{2^n}{n^2} z^n$ 的收敛半径: $R = \lim_{n \to \infty} \left| \frac{C_n}{C_{n+1}} \right| = \lim_{n \to \infty} \left| \frac{\frac{2^n}{n^2}}{\frac{2^{n+1}}{(n+1)^2}} \right| = \frac{1}{2}$ , 收敛圆域为: $\left\{z; |z| < \frac{1}{2}\right\}$ ;

(2) $\sum_{n=1}^{\infty} \frac{(z-1)^n}{n}$ 的收敛半径: $R = \lim_{n \to \infty} \frac{\frac{1}{n}}{\frac{1}{n+1}} = 1$ , 收敛圆域为: $\{z; |z-1| < 1\}$ ;

(3) $\sum_{n=1}^{\infty} nz^n$ 的收敛半径为: $R = \lim_{n \to \infty} \frac{n}{n+1} = 1$ , 收敛圆域为: $\{z;$ 

$|z|<1$ ; 

(4) $\sum_{n=1}^{\infty} \frac{z^n}{n}$ 的收敛半径为: $R = \lim_{n \to \infty} \frac{\frac{1}{n}}{\frac{1}{n+1}} = 1$ , 收敛圆域为: $\{z; |z| < 1\}$ ;

(5) $\sum_{n=0}^{\infty} \frac{z^n}{e^n}$ 的收敛半径为: $R = \lim_{n \to \infty} \frac{\frac{1}{e^n}}{\frac{1}{e^{n+1}}} = e$ , 收敛圆域为: $\{z; |z| < e\}$ ;

(6) $\sum_{n=1}^{\infty} n! \cdot z^n$ 的收敛半径为: $R = \lim_{n \to \infty} \frac{n!}{(n+1)!} = 0$ 在全平面除 $z = 0$ 外处处发散;

$$
\sum_ {n = 1} ^ {\infty} \frac {\lg n ^ {n}}{n !} z ^ {n}
$$

$$
R = \lim _ {n \rightarrow \infty} \frac {\frac {n \lg n}{n !}}{\frac {(n + 1) \lg (n + 1)}{(n + 1) !}} =
$$

$$
\lim _ {n \rightarrow \infty} \frac {n \lg n}{\lg (n + 1)} = + \infty
$$

$$
\{z; | z | <   + \infty \})
$$

$$
\sum_ {n = 1} ^ {\infty} \left(1 - \frac {1}{n}\right) ^ {n} z ^ {n}
$$

$$
R = \lim _ {n \rightarrow \infty} \frac {1}{\sqrt [ n ]{| C _ {n} |}} = \lim _ {n \rightarrow \infty} \frac {1}{1 - \frac {1}{n}} = 1
$$

$$
\{z; | z | <   1 \}
$$

4. 求下列函数在指定点的台劳级数，并指出它们的收敛区域.
(1) $\frac{z-1}{z+1}$ 在 z=1 处；
(2) $e^{z}$ 在 z=1 处；
(3) $\frac{1}{1+z^{2}}$ 在 z=0 处；(4) $\frac{1}{(z-2)^{2}}$ 在 z=1 处；

(5) $\frac{1}{z^2 - 2z + 10}$ 在 $z = 1$ 处.

$$
\begin{array}{r l} \text { (1) } & \because \frac {1}{z + 1} = \frac {1}{2 + (z - 1)} = \frac {1}{2} \cdot \frac {1}{1 + \frac {z - 1}{2}} \quad \left(\left| \frac {z - 1}{2} \right| <   1\right), \\ & = \frac {1}{2} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \left(\frac {z - 1}{2}\right) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (z - 1) ^ {n}}{2 ^ {n + 1}} \quad (| z - 1 | <   2) \end{array}
$$

$$
\therefore \frac {z - 1}{z + 1} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {(z - 1) ^ {n + 1}}{2 ^ {n + 1}} \quad (| z - 1 | <   2)
$$

(2) $\mathrm{e}^z = \mathrm{e}\cdot \mathrm{e}^{z - 1} = \mathrm{e}\sum_{n = 0}^{\infty}\frac{(z - 1)^n}{n!}\quad (|z - 1| <   + \infty)$ 

$$
\begin{array}{r l} \frac {1}{1 + z ^ {2}} & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (z ^ {2}) ^ {n} \quad (| z ^ {2} | <   1) \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} z ^ {2 n} \quad (| z | <   1) \end{array}
$$

$$
\begin{array}{r l} \frac {1}{(z - 2) ^ {2}} & = - \left(\frac {1}{z - 2}\right) ^ {\prime} = \left[ \frac {1}{1 - (z - 1)} \right] ^ {\prime} \\ & = \left[ \sum_ {n = 0} ^ {\infty} (z - 1) ^ {n} \right] ^ {\prime} \quad (| z - 1 | <   1) \\ & = \sum_ {n = 1} ^ {\infty} n (z - 1) ^ {n - 1} \quad (| z - 1 | <   1) \end{array}
$$

$$
\begin{array}{r l} \frac {1}{z ^ {2} - 2 z + 1 0} & = \frac {1}{3 ^ {2} + (z - 1) ^ {2}} = \frac {1}{3 ^ {2}} \cdot \frac {1}{1 + \left(\frac {z - 1}{3}\right) ^ {2}} \\ & = \frac {1}{3 ^ {2}} \cdot \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \left(\frac {z - 1}{3}\right) ^ {2 n} \quad \left(\left| \left(\frac {z - 1}{3}\right) ^ {2} \right| <   1\right) \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {(z - 1) ^ {2 n}}{3 ^ {2 n + 2}} \quad (| z - 1 | <   3) \end{array} \tag {5}
$$

5. 求下列函数的麦克劳林级数，并指出它们的收敛范围.

(1) $\frac{1}{(1 + z^2)^2}$ ; (2) $\sin (z^2)$ ; (3) $z^2\mathrm{e}^z$ . 

解（1）因为 $\frac{1}{1 + u} = \sum_{n=0}^{\infty} (-1)^n u^n$ （ $|u| < 1$ ），所以

$$
\begin{array}{r l} \frac {1}{(1 + u) ^ {2}} & = - \left(\frac {1}{1 + u}\right) ^ {\prime} = - \left(\sum_ {n = 0} ^ {\infty} (- 1) ^ {n} u ^ {n}\right) ^ {\prime} \\ & = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n u ^ {n - 1} \quad (| u | <   1) \end{array}
$$

用 $z^2$ 代 $\pmb{u}$ ，得到

$$
\frac {1}{(1 + z ^ {2}) ^ {2}} = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} n (z ^ {2}) ^ {n - 1} \quad (\mid z ^ {2} \mid <   1)
$$

$$
= \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} \cdot n \cdot z ^ {2 n - 2} \quad (| z | <   1)
$$

$$
\because \sin u = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {u ^ {2 n + 1}}{(2 n + 1) !} (| u | <   + \infty)
$$

$$
\begin{array}{r l} \therefore \sin z ^ {2} & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {(z ^ {2}) ^ {2 n + 1}}{(2 n + 1) !} \quad (| z ^ {2} | <   + \infty) \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {4 n - 2}}{(2 n + 1) !} \quad (| z | <   + \infty) \end{array}
$$

$$
\begin{array}{r l} (3) z ^ {2} \cdot \mathrm{e} ^ {z} & = z ^ {2} \cdot \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !} \quad (| z | <   + \infty) \\ & = \sum_ {n = 0} ^ {\infty} \frac {z ^ {n + 2}}{n !} \quad (| z | <   + \infty) (\text {记} 0! = 1) \end{array}
$$

6. 设 $f(z) = \sum_{n=0}^{\infty} C_n z^n$ 在 $|z| < R$ 中收敛，如果 $0 < r < R$ ，证明

$$
f (z) = \sum_ {n = 0} ^ {\infty} C _ {n} r ^ {n} \mathrm{e} ^ {\mathrm{i} n \theta}
$$

其中 $z = r\mathrm{e}^{\mathrm{i}\theta}, C_n = \frac{1}{2\pi r^n}\int_0^{2\pi}f(re^{\mathrm{i}\theta})\mathrm{e}^{-\mathrm{i}m\theta}\mathrm{d}\theta$ 且有等式

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) | ^ {2} d \theta = \sum_ {n = 0} ^ {\infty} | C _ {n} | ^ {2} r ^ {2 n}
$$

成立.

（提示：对 $C_n$ 利用柯西积分公式及 $f(z) \cdot \overline{f(z)} = |f(z)|^2$ 再逐项积分）

证 设 $f(z) = \sum_{n=0}^{\infty} C_n z^n$ 在 $|z| < R$ 中收敛

由台劳级数的系数公式知

$$
C _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {r}} \frac {f (\zeta)}{\zeta^ {n + 1}} \mathrm{d} \zeta (n = 0, 1, 2, \dots) C _ {r}: \{\zeta ; | \zeta | = r \} (0 <   r <   R)
$$

$$
\zeta = r \mathrm{e} ^ {\mathrm{i} \theta} \in C _ {r} (0 \leqslant \theta \leqslant 2 \pi), \zeta^ {\prime} (\theta) = r \mathrm{ie} ^ {\mathrm{i} \theta}, \mathrm{d} \zeta = r \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta
$$

$$
C _ {n} = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {f (r e ^ {\mathrm{i} \theta})}{r ^ {n + 1} e ^ {\mathrm{i} (n + 1) \theta}} r \mathrm{ie} ^ {\mathrm{i} \theta} d \theta
$$

$$
\begin{array}{r l} & = \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} \frac {f (r e ^ {i \theta})}{e ^ {i n \theta}} d \theta = \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} f (r e ^ {i \theta}) e ^ {- i n \theta} d \theta , \\ & \quad \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) | ^ {2} d \theta = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (r e ^ {i \theta}) \cdot f (r e ^ {i \theta}) d \theta \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \left(\sum_ {n = 0} ^ {\infty} C _ {n} r ^ {n} e ^ {i n \theta}\right) \overline {{\left(\sum_ {n = 0} ^ {\infty} C _ {n} r ^ {n} e ^ {i n \theta}\right)}} d \theta \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \left(\sum_ {n = 0} ^ {\infty} C _ {n} r ^ {n} e ^ {i n \theta}\right) \left(\sum_ {n = 0} ^ {\infty} \overline {{C _ {n}}} r ^ {n} e ^ {- i n \theta}\right) d \theta \end{array}
$$

$$
\because \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\mathrm{i} (n - m) \theta} \mathrm{d} \theta = \left\{ \begin{array}{l l} 0, & n \neq m \\ 2 \pi , & n = m \end{array} \right.
$$

$$
\therefore \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) | ^ {2} d \theta = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \left[ \sum_ {n = 0} ^ {\infty} | C _ {n} | ^ {2} (r ^ {n}) ^ {2} d \theta \right] = \sum_ {n = 0} ^ {\infty} | C _ {n} | ^ {2} r ^ {2 n}
$$

7. 如果 $\sum_{n=0}^{\infty} C_n z^n$ 有收敛半径为 $R$ , 证明 $\sum_{n=0}^{\infty} \operatorname{Re}(C_n) z^n$ 的收敛半径 $\geqslant R$ .

证 如果 $\sum_{n=0}^{\infty} C_n z^n$ 有收敛半径 $R$ , 则其收敛圆域为 $D = \{z; |z| < R\}$ , 所以对于 $z \in D$ , 级数 $\sum_{n=0}^{\infty} C_n z^n$ 绝对收敛, 亦即级数 $\sum_{n=0}^{\infty} |C_n||z|^n$ 收敛. 又因为 $|\operatorname{Re}(C_n) z^n| \leqslant |C_n z^n|$ 亦即 $|\operatorname{Re}(C_n)||z|^n \leqslant |C_n||z^n|(z \in D)$ , 所以 $\sum_{n=0}^{\infty} \operatorname{Re}(C_n) z^n$ 在 $D$ 内也绝对收敛, 即级数 $\sum_{n=0}^{\infty} \operatorname{Re}(C_n) z^n$ 在 $D$ 内收敛. 级数 $\sum_{n=0}^{\infty} \operatorname{Re}(C_n) z^n$ 的收敛域至少是 $D$ , 即其收敛半径至少是 $R$ , 所以级数 $\sum_{n=0}^{\infty} \operatorname{Re}(C_n) z^n$ 的收敛半径 $\geqslant R$ .

注：如果幂级数 $\sum_{n=0}^{\infty} C_n z^n$ 的收敛半径 $R$ 可由公式 $R = \lim_{n \to \infty} \frac{1}{\sqrt[n]{|C_n|}}$ 求出，设极限 $\lim_{n \to \infty} \frac{1}{\sqrt[n]{|\operatorname{Re}(C_n)|}}$ 存在，且为 $R_1$ ，则由 $\lim_{n \to \infty} \frac{1}{\sqrt[n]{|\operatorname{Re}(C_n)|}} \geqslant \lim_{n \to \infty} \frac{1}{\sqrt[n]{|C_n|}}$ 可知，幂级数 $\sum_{n=0}^{\infty} \operatorname{Re}(C_n) z^n$ 的收敛半径 $R_1 \geqslant R$ .

8. 设 $f(z) = \sum_{n=0}^{\infty} C_n z^n$ 的收敛半径为 $R, D = \{z; |z| < R\}$ , 令 $z_0 \in D, \widetilde{R}$ 

是 $f(z)$ 在 $z_0$ 点的台劳级数的收敛半径，证明 $R - |z_0| \leqslant \widetilde{R} \leqslant R + |z_0|$ .

证 已知 $f(z) = \sum_{n=0}^{\infty} C_n z^n$ 的收敛半径为 $R$ ，收敛圆域为 $D = \{z; |z| < R\}$ ，则和函数 $f(z)$ 在 $D$ 内解析。在收敛圆周 $\{z; |z| = R\}$ 上至少存在着和函数 $f(z)$ 的一个奇点（否则，幂级数 $\sum_{n=0}^{\infty} C_n z^n$ 的收敛半径还可扩大，证略）。如果 $f(z)$ 在 $\{z; |z| > R\}$ 中还有奇点 $a_k (k=1,2,\cdots)$ 则必有 $|a_k| > R (k=1,2,\cdots)$ 。设 $z_0 \in D = \{z; |z| < R\}$ ， $z_0 = r_0 e^{i\theta} (0 < r_0 < R)$ ，已知 $f(z)$ 在 $z_0$ 点解析，由定理 4.2.1 的推论可知 $f(z)$ 在 $z_0$ 点的一个邻域 $D_1 = \{z; |z - z_0| < \widetilde{R}\}$ 内必可展开成收敛的幂级数 $f(z) = \sum_{n=0}^{\infty} C'_n (z - z_0)^n$ ，级数的收敛半径为 $\widetilde{R}$ ，级数在 $D_1$ 中收敛于和函数 $f(z)$ ，同时 $f(z)$ 必在 $D_1$ 内解析，所以必有 $R - |z_0| \leqslant \widetilde{R} \leqslant R + |z_0|$ 。

我们来看以下两种情况：(1) 如果幂级数 $\sum_{n=0}^{\infty} C_n z^n$ 在 $D = \{z; |z| < R\}$ 内收敛，和函数 $f(z)$ 在收敛圆 $\{z; |z| = R\}$ 上点 $z_1 = Re^{i\theta_0}$ 处不解析，则此时 $f(z)$ 在 $z_0 = r_0 e^{i\theta_0}$ 处的台劳级数收敛半径必为 $\widetilde{R} = R - |z_0|$ ; (2) 如果在 $D$ 中收敛幂级

数 $\sum_{n=0}^{\infty} C_n z^n$ 的和函数 $f(z)$ 只在收敛圆 $\{z; |z| = R\}$ 上的一点 $z_2 = Re^{i(\theta_0 + x)}$ 处不解析，且 $f(z)$ 在 $\{z; |z| > R\}$ 内的其余奇点 $a_k (k = 1, 2, \cdots)$ 都满足 $|z_0 - a_k| > R + |z_0|$ ，则此时 $f(z)$ 在 $z_0$ 点的台劳级数收敛半径必为 $\widetilde{R} = R + |z_0|$ （见图4-7). 除去上述两种情况外， $f(z)$ 在 $z_0$ 点的台劳级数收敛半径 $\widetilde{R}$ 必满足 $R - |z_0| < \widetilde{R} < R + |z_0|$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/5b33b5e57758cdad21159c423a9ac615cd04535d5b967555e2ce96c392afc869.jpg)



图4-7


例如幂级数 $\sum_{n=0}^{\infty} z^n$ 的收敛半径 $R = 1$ , 和函数 $f(z) = \frac{1}{1 - z} = \sum_{n=0}^{\infty} z^n$ , 收敛圆域为 $D = \{z; |z| < 1\}$ , $f(z)$ 在 $\mathfrak{C} \setminus \{1\}$ 上解析.

(1) $z_0 = \frac{1}{2} \in \{z; |z| < 1\}$ , $f(z) = \frac{1}{1 - z}$ 在 $z_0 = \frac{1}{2}$ 处可展开台劳级数

$$
\frac {1}{1 - z} = \frac {1}{\frac {1}{2} - \left(z - \frac {1}{2}\right)} = \sum_ {n = 0} ^ {\infty} 2 ^ {n + 1} \left(z - \frac {1}{2}\right) ^ {n} \quad \left(\left| z - \frac {1}{2} \right| <   \frac {1}{2}\right)
$$

它的收敛半径 $\widetilde{R} = \frac{1}{2}\left(\text{因为 } R - |z_0| = 1 - \frac{1}{2} = \frac{1}{2}\right)$ .

(2) 在 $z_{1} = -\frac{1}{2} \in \{z; |z| < 1\}$ 处, $f(z)$ 的台劳级数

$$
\frac {1}{1 - z} = \frac {1}{\frac {3}{2} - \left(z + \frac {1}{2}\right)} = \sum_ {n = 0} ^ {\infty} \left(\frac {2}{3}\right) ^ {n + 1} \left(z + \frac {1}{2}\right) ^ {n} \quad \left(\left| z + \frac {1}{2} \right| <   \frac {3}{2}\right)
$$

它的收敛半径 $\widetilde{R} = \frac{3}{2}\left(R + |z_1| = 1 + \frac{1}{2} = \frac{3}{2}\right)$ .

而当 $z_0 = r\mathrm{e}^{\mathrm{i}\theta}$ （其中 $0 < r < 1, \theta \neq 0, \theta \neq \pi$ 时， $|z_0| = r, \widetilde{R} = \sqrt{r^2 + 1 - 2r\cos\theta}$ ，有 $1 - r < \widetilde{R} < 1 + r$ ，即 $1 - |z_0| < \widetilde{R} < 1 + |z_0|$ .

9. 证明复分析中罗必达法则：设 $P(z)$ 与 $Q(z)$ 在 $z_0$ 点解析，且 $z_0$ 均为 $P(z)$ 与 $Q(z)$ 的 $k$ 级零点 $(k \geqslant 1)$ ，则

$$
\lim _ {z \rightarrow z _ {0}} \frac {P (z)}{Q (z)} = \frac {P ^ {(k)} \left(z _ {0}\right)}{Q ^ {(k)} \left(z _ {0}\right)}
$$

证 因为 $P(z)$ 与 $Q(z)$ 在 $z_0$ 点解析， $z_0$ 是 $P(z)$ 与 $Q(z)$ 的 $k (k \geqslant 1)$ 级零点，所以由定理4.13，存在 $\delta_1 > 0$ ，使得在 $\{z; |z - z_0| < \delta_1\}$ 中 $P(z)$ 可表示为

$$
P (z) = (z - z _ {0}) ^ {k} P _ {1} (z)\tag{1}
$$

其中 $P_{1}(z)$ 总在 $z_0$ 解析，且有

$$
P _ {1} (z _ {0}) = \frac {P ^ {(k)} (z _ {0})}{k !}\tag{2}
$$

同样，存在 $\delta_2 > 0$ ，使得在 $\{z; |z - z_0| < \delta_2\}$ 中， $Q(z)$ 可表示为

$$
Q (z) = (z - z _ {0}) ^ {k} Q _ {1} (z)\tag{3}
$$

其中 $Q_{1}(z)$ 在 $z_0$ 点解析，且有

$$
Q _ {1} \left(z _ {0}\right) = \frac {Q ^ {(k)} \left(z _ {0}\right)}{k !}\tag{4}
$$

令 $\delta = \min (\delta_1,\delta_2)$ ，则在 $\{z;|z - z_0| <   \delta \}$ 中，(1）和(3）式同时成立，所以

$$
\lim _ {z \to z _ {0}} \frac {P (z)}{Q (z)} = \lim _ {z \to z _ {0}} \frac {(z - z _ {0}) ^ {k} P _ {1} (z)}{(z - z _ {0}) ^ {k} Q _ {1} (z)} = \frac {P _ {1} (z _ {0})}{Q _ {1} (z _ {0})} = \frac {P ^ {(k)} (z _ {0})}{Q ^ {(k)} (z _ {0})}
$$

10. 假设函数 $f(z) = \mathrm{e}^{z^2}$ ，则有 $f^{(2n)}(0) = \frac{(2n)!}{n!}$ ，试不用直接求导计算。（提示：台劳展开）

解

$$
\begin{array}{r l} \because f (z) & = \mathrm{e} ^ {z ^ {2}} = \sum_ {n = 0} ^ {\infty} \frac {(z ^ {2}) ^ {n}}{n !} \quad (\mid z \mid <   + \infty) (\text {记} 0! = 1) \\ & = \sum_ {n = 0} ^ {\infty} \frac {z ^ {2 n}}{n !} \quad (\mid z \mid <   + \infty) \end{array}
$$

所以 $C_{2n}=\frac{1}{n!}$ ; 又因为 $C_{2n}=\frac{f^{(2n)}(0)}{(2n)!}(n=0,1,2,\cdots)$ (台劳系数), 所以

$$
\frac {1}{n !} = \frac {f ^ {(2 n)} (0)}{(2 n) !} \quad \text {即} \quad f ^ {(2 n)} (0) = \frac {(2 n) !}{n !} \quad (n = 0, 1, 2, \dots).
$$

11. 如果 $f(z)$ 是偶函数，且 $f(z)=\sum_{n=0}^{\infty}C_{n}z^{n}$ 在 $|z|<R$ 中收敛 $(R>0)$ ，证明 $C_{2n+1}=0\quad(n=0,1,2,\cdots)$ .

（即偶函数的麦克劳林级数中不含 $z$ 的奇数次幂项，同理可证明奇函数的麦克劳林级数中不含 $z$ 的偶数次幂项）

证 因为 $f(z)$ 是偶函数，所以有

$$
f (- z) = f (z) \quad z \in \{z; | z | <   R \}
$$

即

$$
f (- z) = \sum_ {n = 0} ^ {\infty} C _ {n} (- z) ^ {n} = \sum_ {n = 0} ^ {\infty} C _ {n} z ^ {n} = f (z) \quad (z \in \{z; | z | <   R \})
$$

$$
\sum_ {n = 0} ^ {\infty} C _ {n} \left[ z ^ {n} - (- 1) ^ {n} z ^ {n} \right] = 0
$$

即

$$
\sum_ {n = k} ^ {\infty} 2 C _ {2 k + 1} \cdot z ^ {2 k + 1} = 0 \Rightarrow C _ {2 k + 1} = 0 (k = 0, 1, 2, \dots)
$$

12. 证明

$$
\left(\frac {z ^ {n}}{n !}\right) ^ {2} = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {z ^ {n} \mathrm{e} ^ {z \zeta}}{n ! \zeta^ {n}} \frac {\mathrm{d} \zeta}{\zeta}; \tag {1}
$$

$$
\sum_ {n = 0} ^ {\infty} \left(\frac {z ^ {n}}{n !}\right) ^ {2} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {2 z \cos \theta} \mathrm{d} \theta . \tag {2}
$$

(提示：(1) 利用高阶导数的柯西积分公式；(2) 对(1)式求和.)

证（1）等式右边

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {z ^ {n} \mathrm{e} ^ {z \zeta}}{n ! \zeta^ {n}} \frac {\mathrm{d} \zeta}{\zeta} & = \frac {1}{2 \pi \mathrm{i}} \frac {z ^ {n}}{n !} \oint_ {| \zeta | = 1} \frac {\mathrm{e} ^ {z \zeta}}{\zeta^ {n + 1}} \mathrm{d} \zeta = \frac {z ^ {n}}{(n !) ^ {2}} \cdot \frac {n !}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {\mathrm{e} ^ {z \zeta}}{\zeta^ {n + 1}} \mathrm{d} \zeta \\ & = \frac {z ^ {n}}{(n !) ^ {2}} (\mathrm{e} ^ {z \zeta}) _ {\zeta = 0} ^ {(n)} = \left(\frac {z ^ {n}}{n !}\right) ^ {2} \end{array}
$$

(因为 $e^{\xi\zeta}$ 在 $|\zeta| \leqslant 1$ 中解析, 所以由高阶导数柯西积分公式可得)

(2) 由(1)知

$$
\begin{array}{r l} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{n !}\right) ^ {2} & = \sum_ {n = 0} ^ {\infty} \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | - 1} \frac {z ^ {n} e ^ {z \zeta}}{n ! \cdot \zeta^ {n}} \cdot \frac {\mathrm{d} \zeta}{\zeta} = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | - 1} \sum_ {n = 0} ^ {\infty} \frac {\left(\frac {z}{\zeta}\right) ^ {n}}{n !} \cdot \frac {e ^ {z \zeta}}{\zeta} \mathrm{d} \zeta \\ & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {e ^ {\frac {z}{\zeta}} \cdot e ^ {z \zeta}}{\zeta} \mathrm{d} \zeta \end{array}
$$

令 $\zeta = \mathrm{e}^{\mathrm{i}\theta}$ （ $0\leqslant \theta \leqslant 2\pi$ )， $\mathrm{d}\zeta = \mathrm{i}\mathrm{e}^{\mathrm{i}\theta}\mathrm{d}\theta$ ，则

$$
\mathrm{e} ^ {z \xi} = \mathrm{e} ^ {z (\cos \theta + \mathrm{i} \sin \theta)}, \mathrm{e} ^ {\frac {z}{\xi}} = \mathrm{e} ^ {z (\cos \theta - \mathrm{i} \sin \theta)}
$$

$\therefore \mathrm{e}^{\frac{z}{\xi}}\cdot \mathrm{e}^{z\xi} = \mathrm{e}^{2z\cos \theta}$ 

$$
\therefore \sum_ {n = 0} ^ {\infty} \left(\frac {z ^ {n}}{n !}\right) ^ {2} = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {2 z \cos \theta}}{\mathrm{e} ^ {\mathrm{i} \theta}} \cdot \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {2 z \cos \theta} \mathrm{d} \theta .
$$

13. 求下列各函数在指定圆环内的罗朗级数.

$$
\frac {1}{(z - 2) (z - 3)} \tag {1}
$$

在 $2 < |z| < 3$ 中；

$$
(2) \frac {z - 1}{z ^ {2}}
$$

在 $|z - 1| > 1$ 中；

$$
(3) \sin {\frac {z}{z + 1}}
$$

在 $0 < |z + 1| < +\infty$ 中；

$$
(4) \mathrm{e} ^ {- \frac {1}{z ^ {2}}}
$$

在 $0 < |z| < +\infty$ 中；

$$
\frac {1}{z (z ^ {2} + 1)} \tag {5}
$$

在 $0 < |z| < 1$ 与 $1 < |z| < +\infty$ 中；

$$
\frac {1}{z (z + 2) ^ {3}} \tag {6}
$$

在 $0 < |z + 2| < 2$ 中；

$$
(7) \frac {1}{(1 - z) ^ {3}}
$$

在 $|z| < 1$ 中.

解 (1) $\frac{1}{(z - 2)(z - 3)} = \frac{1}{z - 3} -\frac{1}{z - 2}$ 

$$
\because \frac {1}{z - 3} = - \frac {1}{3 \left(1 - \frac {z}{3}\right)} = - \frac {1}{3} \cdot \sum_ {n = 0} ^ {\infty} \left(\frac {z}{3}\right) ^ {n} = - \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{3 ^ {n + 1}} (| z | <   3)
$$

$$
\frac {1}{z - 2} = \frac {1}{z} \cdot \frac {1}{1 - \frac {2}{z}} = \sum_ {n = 1} ^ {\infty} \frac {2 ^ {n - 1}}{z ^ {n}} (| z | > 2)
$$

所以在 $\{z; 2 < |z| < 3\}$ 中 $\frac{1}{(z - 2)(z - 3)}$ 的罗朗展开式为：

$$
\frac {1}{(z - 2) (z - 3)} = \sum_ {n = 1} ^ {\infty} \frac {2 ^ {n - 1}}{z ^ {n}} - \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{3 ^ {n + 1}}
$$

(2) $\frac{z - 1}{z^2} = (z - 1) \cdot \frac{1}{z^2}$ , 在 $\{z; |z - 1| > 1\}$ 中

$$
\frac {1}{z} = \frac {1}{1 + (z - 1)} = \frac {1}{z - 1} \cdot \frac {1}{1 + \frac {1}{z - 1}} = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} \cdot \frac {1}{(z - 1) ^ {n}}
$$

$$
(| z - 1 | > 1)
$$

$$
\begin{array}{r l} \frac {1}{z ^ {2}} & = - \left(\frac {1}{z}\right) ^ {\prime} = - \left[ \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} \cdot \frac {1}{(z - 1) ^ {n}} \right] ^ {\prime} \\ & = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n + 1} \cdot n \frac {1}{(z - 1) ^ {n + 1}} (| z - 1 | > 1) \end{array}
$$

$$
\therefore \frac {z - 1}{z ^ {2}} = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n + 1} \cdot n \frac {1}{(z - 1) ^ {n}} (| z - 1 | > 1)
$$

$$
\begin{array}{r l} \sin \frac {z}{z + 1} & = \sin \frac {z + 1 - 1}{z + 1} = \sin \left(1 - \frac {1}{z + 1}\right) \\ & = \sin 1 \cos \frac {1}{z + 1} - \cos 1 \cdot \sin \frac {1}{z + 1} \\ & = \sin 1 \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(2 n) !} \cdot \frac {1}{(z + 1) ^ {2 n}} \\ & - \cos 1 \cdot \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(2 n + 1) !} \frac {1}{(z + 1) ^ {2 n + 1}} (0 <   | z + 1 | <   + \infty). \end{array} \tag {3}
$$

$$
\mathrm{e} ^ {- \frac {1}{z ^ {2}}} = \sum_ {n = 0} ^ {\infty} \frac {1}{n !} \cdot \left(- \frac {1}{z ^ {2}}\right) ^ {n} = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{n !} \frac {1}{z ^ {2 n}} (0 <   | z | <   + \infty)
$$

$$
\frac {1}{z (z ^ {2} + 1)}: \tag {5}
$$

(i) 在 $\{z; 0 < |z| < 1\}$ 中的罗朗展开式

$$
\frac {1}{z (z ^ {2} + 1)} = \frac {1}{z} \cdot \frac {1}{1 + z ^ {2}} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} z ^ {2 n - 1} \quad (0 <   | z | <   1)
$$

(ii) 在 $\{z; 1 < |z| < +\infty\}$ 中的罗朗展开式

$$
\begin{array}{r l} \frac {1}{z (z ^ {2} + 1)} & = \frac {1}{z} \cdot \frac {1}{z ^ {2} + 1} = \frac {1}{z ^ {3}} \cdot \frac {1}{1 + \frac {1}{z ^ {2}}} = \frac {1}{z ^ {3}} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \left(\frac {1}{z ^ {2}}\right) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{z ^ {2 n + 3}} (1 <   | z | <   + \infty) \end{array}
$$

$$
\begin{array}{r l} & \frac {1}{z (z + 2) ^ {3}} = \frac {1}{(z + 2) ^ {3}} \cdot \frac {1}{z} \\ & \because \frac {1}{z} = - \frac {1}{2 - (z + 2)} = - \frac {1}{2} \cdot \frac {1}{1 - \frac {z + 2}{2}} \\ & \quad = - \frac {1}{2} \sum_ {n = 0} ^ {\infty} \left(\frac {z + 2}{2}\right) ^ {n} = - \sum_ {n = 0} ^ {\infty} \frac {(z + 2) ^ {n}}{2 ^ {n + 1}} \quad (0 <   | z + 2 | <   2) \end{array} \tag {6}
$$

$$
\therefore \frac {1}{z (z + 2) ^ {3}} = - \sum_ {n = 0} ^ {\infty} \frac {(z + 2) ^ {n - 3}}{2 ^ {n + 1}} \quad (0 <   | z + 2 | <   2)
$$

$$
\because \frac {1}{1 - z} = \sum_ {n = 0} ^ {\infty} z ^ {n} \quad (| z | <   1) \tag {7}
$$

$$
\frac {1}{(1 - z) ^ {2}} = \left(\frac {1}{1 - z}\right) ^ {\prime} = \sum_ {n = 1} ^ {\infty} n z ^ {n - 1} \quad (| z | <   1)
$$

$$
\begin{array}{r l} \therefore \frac {1}{(1 - z) ^ {3}} & = \left[ \frac {1}{(1 - z) ^ {2}} \right] ^ {\prime} \cdot \frac {1}{2} = \frac {1}{2} \left(\sum_ {n = 1} ^ {\infty} n z ^ {n - 1}\right) ^ {\prime} \\ & = \frac {1}{2} \sum_ {n = 2} ^ {\infty} n (n - 1) z ^ {n - 2} \quad (| z | <   1) \end{array}
$$

14. 如果 $k$ 满足 $k^2 < 1$ 的实数，证明

$$
\sum_ {n = 0} ^ {\infty} k ^ {n} \sin (n + 1) \theta = \frac {\sin \theta}{1 - 2 k \cos \theta + k ^ {2}},
$$

$$
\sum_ {n = 0} ^ {\infty} k ^ {n} \cos (n + 1) \theta = \frac {\cos \theta - k}{1 - 2 k \cos \theta + k ^ {2}}.
$$

（提示：令 $z = \mathrm{e}^{\mathrm{i}\theta}$ （ $0 \leqslant \theta \leqslant 2\pi$ ），在 $\{z; |z| > |k|\}$ 中将函数 $\frac{1}{z - k}$ 展开成罗朗级数，再比较等式两边的实部与虚部。）

证 当 $z \in \{z; |k| < |z| < +\infty\}$ 时

$$
\frac {1}{z - k} = \frac {1}{z \left(1 - \frac {k}{z}\right)} = \sum_ {n = 0} ^ {\infty} \frac {k ^ {n}}{z ^ {n + 1}} \quad (| k | <   | z | <   + \infty)
$$

等式右边 $= \sum_{n = 0}^{\infty}k^{n}\mathrm{e}^{-\mathrm{i}(n + 1)\theta}$ （令 $z = \mathrm{e}^{\mathrm{i}\theta},0\leqslant \theta \leqslant 2\pi ,$ $\therefore |z| = 1 > |k|$ 成立，级数收敛） $= \sum_{n = 0}^{\infty}k^{n}[\cos (n + 1)\theta -\mathrm{i}\sin (n + 1)\theta ]$ 

(1) 

$$
\begin{array}{r l} \text {等式左边} & = \frac {1}{\mathrm{e} ^ {\mathrm{i} \theta} - k} = \frac {1}{\cos \theta + \mathrm{i} \sin \theta - k} \\ & = \frac {(\cos \theta - k) - \mathrm{i} \sin \theta}{(\cos \theta - k) ^ {2} + \sin^ {2} \theta} = \frac {(\cos \theta - k) - \mathrm{i} \sin \theta}{1 - 2 k \cos \theta + k ^ {2}} \end{array}\tag{2}
$$

比较(1)，(2)式得

$$
\sum_ {n = 0} ^ {\infty} k ^ {n} \cos (n + 1) \theta = \frac {\cos \theta - k}{1 - 2 k \cos \theta + k ^ {2}}
$$

$$
\sum_ {n = 0} ^ {\infty} k ^ {n} \sin (n + 1) \theta = \frac {\sin \theta}{1 - 2 k \cos \theta + k ^ {2}}.
$$

15. 令 $f(z) = \mathrm{e}^{\frac{t(z - \frac{1}{z})}{2}} = \sum_{n = -\infty}^{+\infty} J_n(t) z^n$ 是对于每个固定的 $t$ ，函数在 $z = 0$ 的环域中的罗朗级数， $J_n(t)$ 称为 $n$ 阶贝塞尔(Bessel)函数，证明：

$$
(1) J _ {n} (t) = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) \mathrm{d} \theta \quad (n = 0, 1, 2, \dots);
$$

(2) $J_{n}(-t)=J_{-n}(t)=(-1)^{n}J_{n}(t)\quad(n=1,2,\cdots).$ 

（提示：(1) 利用 $J_{n}(t)$ 的积分表达式；(2) 分别用 $\frac{1}{z}$ 和 $-z$ 替代 $z$ ，再比较两边 $z$ 的同次幂系数。）

证 $\because f(z) = \mathrm{e}^{\frac{t(z - \frac{1}{z})}{2}}$ 在 $\{z;0 < |z| < +\infty \}$ 中解析，所以可展开罗朗级数 132 ·

$\sum_{n=1}^{n} J_n(t) z^n$ ，其中罗朗系数 $J_n(t) (n \geqslant 0)$ 的表达式为

$$
\begin{array}{r l} J _ {n} (t) & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {f (\zeta)}{\zeta^ {n + 1}} \mathrm{d} \zeta \quad (n = 0, 1, 2, \dots) \\ & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {\exp \frac {t \left(\zeta - \frac {1}{\zeta}\right)}{2}}{\zeta^ {n + 1}} \mathrm{d} \zeta \quad (\zeta = \mathrm{e} ^ {\mathrm{i} \theta}, 0 \leqslant \theta \leqslant 2 \pi) \\ & = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {\frac {t}{2} (\cos \theta + \mathrm{i} \sin \theta - \cos \theta + \mathrm{i} \sin \theta)}}{\mathrm{e} ^ {\mathrm{i} (n - 1) \theta}} \cdot \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\mathrm{i} (t \sin \theta - n \theta)} \mathrm{d} \theta \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} [ \cos (t \sin \theta - n \theta) + \mathrm{i} \sin (t \sin \theta - n \theta) ] \mathrm{d} \theta \\ & = \frac {1}{2 \pi} \Bigl \{\int_ {0} ^ {\pi} [ \cos (t \sin \theta - n \theta) + \mathrm{i} \sin (t \sin \theta - n \theta) ] \mathrm{d} \theta \\ & + \int_ {\pi} ^ {2 \pi} [ \cos (t \sin \theta - n \theta) + \mathrm{i} \sin (t \sin \theta - n \theta) ] \mathrm{d} \theta \Bigr \} (\text {在第二个积分中令}   \theta = 2 \pi - u) \\ & = \frac {1}{2 \pi} \Bigl \{\int_ {0} ^ {\pi} [ \cos (t \sin \theta - n \theta) + \mathrm{i} \sin (t \sin \theta - n \theta) ] \mathrm{d} \theta \\ & + \int_ {0} ^ {\pi} [ \cos (t \sin u - n u) - \mathrm{i} \sin (t \sin u - n u) ] d u \\ & = \frac {1}{\pi}    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    [    N   =   0   ,   1   ,   2   ,   ...)   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]   ]. \\ & = 0. 5 7 6 4 8 3 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 5) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 5) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 5) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 5) ^ {- n / m}. \\ & = - (0) ^ {- n / m}, n = - (0. 5) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 5) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 5) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 5) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 5) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 6) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 6) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 6) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 6) ^ {- n / m} \\ & = - (0. 5) ^ {- n / m}, n = - (0. 6) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 6) ^ {- n / m}. \\ & = - (0. 5) ^ {- n / m}, n = - (0. 6) ^ {- n / m}. \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ & = - (0). \\ and a _ i j k l i t h t h r e f f o r c o l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I I A _ i j k l i t h t h r e f f o r c o l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f j y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y y Y A _ i j k l i t h t h r e f f o r c o l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f i l l i s t i o f jy x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x X A _ i j k l i t h t h r e f f o r c o l l i s t i o f jy x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x x X A _ i j k l i t h t h r e f f o r c o l l i s t i o f jy X A _ i j k l i t h t h r e f f o r c o l l i s t i o f jy X A _ i j k l i t h t h r e f f o r c o l l i s t i o f jy X A _ i j k l i t h t h r e f f o r c o l l i s t i o f jy X A _ i j K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K L K.L M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M M m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m m w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w w W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W W WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW< fcel>(1), J _ {n} (t) = J _ {n} (\tau) = J _ {n} (\tau^ {\prime}) = J _ {n} (\tau^ {\prime}) = J _ {n} (\tau^ {\prime}) = J _ {n} (\tau^ {\prime}) = J _ {n} (\tau^ {\prime}) = J _ {n} (\tau^ {\prime}) = J _ {n} (\tau^ {\prime}) = J _ {n} (\tau^ {\prime}) = J _ {n} (\tau^ {\prime}) = J _ \infty , N O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O O OO C H S T E R E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E F T E G U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U U UU< nl>\tag{i}
$$

(2) 对于 $n \leqslant -1$ 时的罗朗系数 $J_{-n}(t) (n = 1, 2, \cdots)$ ，可在式(i)中用 -n 代 n，得

$$
\begin{array}{r l} { J _ {- n} (t)   =   \frac {1}{\pi}    \int_ {0} ^ {\pi}    \cos (t \sin \theta + n \theta) \mathrm{d} \theta \quad (\text {令}   \theta =   \pi - u)} \\ & {=   \frac {1}{\pi}    \int_ {0} ^ {\pi}    \cos [ t \sin u + n (\pi - u) ] \mathrm{d} u} \\ & {=   \frac {1}{\pi}    \int_ {0} ^ {\pi}    \cos [ (t \sin \theta - n \theta) + n \pi ] \mathrm{d} \theta} \\ & {=   \frac {(- 1) ^ {n}}{\pi}    \int_ {0} ^ {\pi}    \cos (t \sin \theta - n \theta) \mathrm{d} \theta} \end{array}
$$

$$
= (- 1) ^ {n} J _ {n} (t) \quad (n = 1, 2, \dots)\tag{ii}
$$

若在(i)式中用 $-t$ 代 $t$ ，也可得到

$$
\begin{array}{r l} J _ {n} (- t) & = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos [ - (t \sin \theta + n \theta) ] \mathrm{d} \theta \quad (n = 1, 2, \dots) \\ & = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta + n \theta) \mathrm{d} \theta = J _ {- n} (t) \\ & = (- 1) ^ {n} J _ {n} (t) \end{array}
$$

(ii)式证明亦可用提示的方法.在 $z = 0$ 的去心邻域 $\{z;0 < |z| < +\infty \}$ 中 $f(z) = \exp \left[\frac{t\left(z - \frac{1}{z}\right)}{2}\right]$ 的罗朗展开式为

$$
f (z) = \exp \left(\frac {t \left(z - \frac {1}{z}\right)}{2}\right) = \sum_ {n = - \infty} ^ {+ \infty} J _ {n} (t) z ^ {n} \quad (0 <   | z | <   + \infty)
$$

用 $\frac{1}{z}$ 替代 $z$ ，得

$$
\begin{array}{r l} f \left(\frac {1}{z}\right) & = \exp \left[ \frac {t \left(\frac {1}{z} - z\right)}{2} \right] = \exp \left[ - \frac {t \left(z - \frac {1}{z}\right)}{2} \right] = \sum_ {n = - \infty} ^ {+ \infty} J _ {n} (t) \frac {1}{z ^ {n}} \\ & = \sum_ {n = - \infty} ^ {+ \infty} J _ {- n} (t) z ^ {n} \quad (0 <   | z | <   + \infty) \end{array}
$$

用 $-z$ 替代 $z$ 

$$
\begin{array}{r l} f (- z) & = \exp \left[ \frac {t \left(- z + \frac {1}{z}\right)}{2} \right] = \exp \left[ - \frac {t \left(z - \frac {1}{z}\right)}{2} \right] = \sum_ {n = - \infty} ^ {+ \infty} J _ {n} (t) (- z) ^ {n} \\ & = \sum_ {n = - \infty} ^ {+ \infty} (- 1) ^ {n} J _ {n} (t) z ^ {n} \quad (0 <   | z | <   + \infty) \end{array}
$$

因为 $f\left(\frac{1}{z}\right) = f(-z)$ ，所以 $\sum_{n=-\infty}^{+\infty} J_{-n}(t) z^n = \sum_{n=-\infty}^{+\infty} (-1)^n J_n(t) z^n$ ，比较两边 $z$ 的同次幂系数得

$$
J _ {- n} (t) = (- 1) ^ {n} J _ {n} (t) \quad (n = 1, 2, \dots)
$$

## 第五章 留 数

## 【基本要求】

（1）了解解析函数的孤立奇点是怎样进行分类的：是根据函数在孤立奇点的去心邻域中罗朗展开式的主部情况来决定该孤立奇点的类别，它们分别是可去奇点、极点、本性奇点三类.

(2) 讨论几个判断孤立奇点类别的等价性定理, 特别是判断可去奇点与极点的定理, 说明不一定非得将函数在孤立奇点的去心邻域中进行罗朗展开而得到结论, 还可用等价定理去判断. 对于孤立奇点是极点的情况, 还得进一步确定极点的级, 在讨论了零点与极点的关系之后再来判断极点的级会很方便.

（3）了解一个函数在孤立奇点处留数的定义：函数在孤立奇点 $z_0$ 点的留数就是函数在 $z_0$ 点的去心邻域 $\{z; 0 < |z - z_0| < \delta\}$ 中罗朗展开式的负一次幂 $\frac{1}{z - z_0}$ 项的系数 $C_{-1}$ . 显然，函数在可去奇点处的留数为零；对于本性奇点，其留数的求法只能依赖于函数在该点的去心邻域中的罗朗展开式. 对于极点，除罗朗展开外，还有许多不同的计算公式，应该灵活运用各种等价性定理去进行留数计算.

(4) 会运用留数定理计算某些复积分. 联系第三章中利用柯西积分公式与高阶导数柯西积分公式进行复积分计算的情况, 从中找出它们之间的联系与区别. 会运用留数公式表计算留数.

(5) 了解某些实积分与复积分之间的转换关系. 从列出的三类主要实积分可以看出, 实分析中的某些积分 (或某些主值意义下的广义积分)计算较为困难,但如果能将它转化成闭围道上的复积分,再利用留数定理进行计算将会比较简单,甚至更多类型的实积分也可以化为复积分方法去计算,从而使我们了解数学方法的互通性与灵活性.

## 【基本概念】

## 1. 孤立奇点的分类及其性质

使函数 $f(z)$ 不解析的点称为 $f(z)$ 的奇点.

定义5.1 已知 $z = a$ 是 $f(z)$ 的奇点，若存在着 $a$ 的一个邻域 $D(a, R) = \{z; |z - a| < R\} (R > 0)$ ， $f(z)$ 在 $D(a, R)$ 中除 $a$ 外别无其他奇点（即 $f(z)$ 在 $\{z; 0 < |z - a| < R\}$ 中解析），则称 $a$ 为 $f(z)$ 的孤立奇点。

可见奇点有孤立与不孤立之分. 例如 $z = 2$ 是 $f(z) = \frac{1}{z - 2}$ 的孤立奇点, 而 $z = 0$ 是 $f(z) = \frac{1}{\sin \frac{1}{z}}$ 的非孤立奇点. 又如 $f(z) = \ln z$ 在 $\mathfrak{C} \setminus \{x + \mathrm{i}y; x \leqslant 0, y = 0\}$ 上解析. 因此原点 $z = 0$ 与负实轴上的点均是 $\ln z$ 的非孤立奇点.

本章我们只对孤立奇点感兴趣,特别是对解析函数 $f(z)$ 在孤立奇点 a 的去心邻域 $\{z;0<|z-a|<R\}$ 中的罗朗展开式的讨论,以此来判断该奇点的性态.

定义5.2 设 $f(z)$ 有孤立奇点 $z_0$ ，它在 $z_0$ 的去心邻域 $\{z; 0 < |z - z_0| < R\}$ 中解析，其罗朗展开式为

$$
\begin{array}{r l} f (z) & = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} \\ & = \sum_ {n = - \infty} ^ {- 1} C _ {n} (z - z _ {0}) ^ {n} + \sum_ {n = 0} ^ {\infty} C _ {n} (z - z _ {0}) ^ {n} \\ & (0 <   | z - z _ {0} | <   R) \end{array}\tag{5.1}
$$

(5.1)式右边第二式 $\sum_{n=0}^{\infty} C_n (z - z_0)^n$ 称为罗朗级数的解析部分，第一部分 $\sum_{n=-\infty}^{-1} C_n (z - z_0)^n$ 称为罗朗级数的主要部分（或简称主部）. 如果

(1) $f(z)$ 的罗朗级数(5.1)式中主部为零（即 $(z - z_0)$ 的负幂项系数全为零），则称 $z_0$ 为 $f(z)$ 的可去奇点；

(2) $f(z)$ 的罗朗级数(5.1)式中主部只有有限项. 设 $C_{-m} \neq 0$ , 但 $C_{-(k+m)} = 0 (k = 1, 2, \cdots)$ ( $m$ 为正整数), 此时主部为

$$
\frac {C _ {- 1}}{z - z _ {0}} + \frac {C _ {- 2}}{(z - z _ {0}) ^ {2}} + \dots + \frac {C _ {- m}}{(z - z _ {0}) ^ {m}} (C _ {- m} \neq 0)
$$

则称 $z_0$ 为 $f(z)$ 的 $m$ 级极点；

(3) $f(z)$ 的罗朗级数(5.1)式中主部有无穷多项, 则称 $z_0$ 为 $f(z)$ 的本性奇点.

例1 已知 $f(z) = \frac{\cos z - 1}{z^2}$ ， $z = 0$ 是 $f(z)$ 的孤立奇点，则 $f(z)$ 在 $\{z; 0 < |z| < +\infty\}$ 中的罗朗展开式

$$
\begin{array}{r l} f (z) & = \frac {\cos z - 1}{z ^ {2}} \\ & = \frac {1}{z ^ {2}} \left[ 1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} + \dots + (- 1) ^ {n} \frac {z ^ {2 n}}{(2 n) !} + \dots - 1 \right] \\ & = - \frac {1}{2} + \frac {z ^ {2}}{4 !} - \frac {z ^ {4}}{6 !} + \dots + (- 1) ^ {n} \frac {z ^ {2 n - 2}}{(2 n) !} + \dots \\ & (0 <   | z | <   + \infty) \end{array}
$$

中不含有 $z$ 的负幂项. 如果补充定义 $f(0) = -\frac{1}{2}$ , 则 $f(z)$ 在 $z = 0$ 处连续. 由第三章习题16及定理3.6(莫累拉定理)知 $f(z)$ 在 $z = 0$ 解析, 所以该奇点是可去的.

我们要鉴别一个解析函数的孤立奇点是何种孤立奇点,是否必须将函数在孤立奇点的去心邻域中罗朗展开,然后再由主部情况来判断呢？下面我们将介绍判断孤立奇点类型的一些等价性定理，可以让我们比较简捷的对孤立奇点进行分类.

定理5.1 设 $z_0$ 是 $f(z)$ 的孤立奇点，则下面的结论等价：

(1) $z_{0}$ 是 $f(z)$ 的可去奇点；

(2) $\lim_{z\to z_0}f(z)$ 存在（且 $\neq \infty$ ）；

(5.2) 

(3) $f(z)$ 在 $z_0$ 的一个邻域内有界；

(5.3) 

(4) $\lim_{z\to z_0}(z - z_0)f(z) = 0.$ 

(5.4) 

(证明见参考书目[1] 120页)

定理5.2 设 $f(z)$ 在 $z_0$ 点的去心邻域 $\{z; 0 < |z - z_0| < R\}$ 中解析, 则 $z_0$ 是 $f(z)$ 的 $m (m \geqslant 1)$ 级极点的充要条件是 $f(z)$ 可表示成如下形式

$$
f (z) = \frac {\psi (z)}{(z - z _ {0}) ^ {m}}\tag{5.5}
$$

其中 $\psi(z)$ 在 $z_{0}$ 点解析，且 $\psi(z_{0}) \neq 0$ .

定理5.3 $z_0$ 是函数 $f(z)$ 的 $m (m \geqslant 1)$ 级极点的充要条件是： $z_0$ 是函数 $\frac{1}{f(z)}$ 的 $m (m \geqslant 1)$ 级零点.

推论1 设 $z_0$ 分别是 $f(z)$ 与 $g(z)$ 的 $m$ 级与 $n$ 级 $(m, n \geqslant 1)$ 极点，则 $z_0$ 是 $f(z) \cdot g(z)$ 的 $m + n$ 级极点.

推论2 设 $z_0$ 分别是 $f(z)$ 与 $g(z)$ 的 $m$ 级与 $n$ 级 $(m, n \geqslant 1)$ 零点，设 $h(z) = \frac{f(z)}{g(z)}$ 

(1) 如果 $m \geqslant n$ ，则 $z_{0}$ 是 $f(z)$ 的可去奇点；如果 $h(z_{0}) = 0$ ，则 $z_{0}$ 是 $h(z)$ 的 m - n 级零点；

(2) 如果 m < n，则 $z_{0}$ 是 $f(z)$ 的 n - m 级极点.

推论3 若 $z_0$ 是 $f(z)$ 的孤立奇点，则 $z_0$ 是 $f(z)$ 的极点的充分必要条件是

$$
\lim _ {z \rightarrow z _ {0}} f (z) = \infty\tag{5.6}
$$

例2 指出函数 $h(z) = \frac{\tan z}{z}$ 的孤立奇点，并将其分类.

解 $h(z) = \frac{\tan z}{z} = \frac{\sin z}{z\cos z}$ 的孤立奇点为：

$$
z = 0, z _ {k} = \left(k + \frac {1}{2}\right) \pi (k = 0, \pm 1, \dots)
$$

因为 z=0 是分母的一级零点， $z_{n}=n\pi$ （ $n=0,\pm1,\cdots$ ）是分子的零点，因为 $\sin z_{n}=0,\left(\sin z\right)'_{z_{n}}=\cos z_{n}\neq0$ ，所以 $z_{n}=n\pi$ 是分子的一级零点。n=0 时 z=0 也是分子的一级零点。所以 z=0 是 $h(z)=\frac{\tan z}{z}$ 的可去奇点。

对于 $z_{k}=\left(k+\frac{1}{2}\right)\pi\quad(k=0,\pm1,\cdots)$ ，改写 $h(z)$ 为 $h(z)=\frac{\sin z/z}{\cos z}$ ，所以 $z_{k}$ 不是分子的零点，是分母的一级零点。 $z_{k}=\left(k+\frac{1}{2}\right)\pi\quad(k=0,\pm1,\cdots)$ 是 $h(z)$ 的单极点。

例3 设 $z_0$ 是 $f(z)$ 的 $k (k \geqslant 1)$ 级零点，则 $z_0$ 是 $\frac{f'(z)}{f(z)}$ 的单极点.

证 因为 $z_0$ 是 $f(z)$ 的 $k (k \geqslant 1)$ 级零点，由(4.31)式知， $f(z)$ 可表示成

$$
f (z) = (z - z _ {0}) ^ {k} \psi (z) \quad (\mid z - z _ {0} \mid <   \delta)
$$

其中 $\psi(z)$ 在 $z_{0}$ 点解析，且 $\psi(z_{0}) \neq 0$ .

$$
f ^ {\prime} (z) = k \left(z - z _ {0}\right) ^ {k - 1} \psi (z) + \left(z - z _ {0}\right) ^ {k} \psi^ {\prime} (z) \quad \left(\mid z - z _ {0} \mid <   \delta\right)
$$

$$
\frac {f ^ {\prime} (z)}{f (z)} = \frac {k}{z - z _ {0}} + \frac {\psi^ {\prime} (z)}{\psi (z)}
$$

因为 $\psi(z)$ 在 $z_0$ 点解析， $\psi(z_0) \neq 0$ ，所以 $\frac{\psi'(z)}{\psi(z)}$ 在 $z_0$ 点解析。在 $z_0$ 的一个邻域 $D(z_0, \rho) (\rho \leqslant \delta)$ 中可台劳展开为

$$
\frac {\psi^ {\prime} (z)}{\psi (z)} = \sum_ {n = 0} ^ {\infty} C _ {n} (z - z _ {0}) \quad (\mid z - z _ {0} \mid <   \rho)
$$

所以

$$
\frac {f ^ {\prime} (z)}{f (z)} = \frac {k}{z - z _ {0}} + \sum_ {n = 0} ^ {\infty} C _ {n} (z - z _ {0}) ^ {n} \quad (0 <   | z - z _ {0} | <   \rho)
$$

由定义5.2知 $\frac{f'(z)}{f(z)}$ 在 $\{z; 0 < |z - z_0| < \rho\}$ 的罗朗展开只有 $C_{-1} = k \neq 0$ ，其余负幂部分系数均为零，所以 $z_0$ 是 $\frac{f'(z)}{f(z)}$ 的单极点。

例4 设 $z_0$ 是 $f(z)$ 的 $k (k \geqslant 1)$ 级极点，则 $z_0$ 是 $f'(z)$ 的 $k + 1$ 级极点，也是 $\frac{f'(z)}{f(z)}$ 的单极点.

证 由定理5.2知，若 $z_0$ 是 $f(z)$ 的 $k (k \geqslant 1)$ 级极点，则在 $z_0$ 的一个去心邻域中， $f(z)$ 可表示为

$$
f (z) = \frac {\psi (z)}{(z - z _ {0}) ^ {k}}
$$

其中 $\psi(z)$ 在 $z_{0}$ 点解析，且 $\psi(z_{0}) \neq 0$ ，

$$
f ^ {\prime} (z) = \frac {- k \cdot \psi (z)}{(z - z _ {0}) ^ {k + 1}} + \frac {\psi^ {\prime} (z)}{(z - z _ {0}) ^ {k}}, \frac {f ^ {\prime} (z)}{f (z)} = - \frac {k}{z - z _ {0}} + \frac {\psi^ {\prime} (z)}{\psi (z)}
$$

因为 $\frac{\psi'(z)}{\psi(z)}$ 在 $z_0$ 点解析，与例3同样理由， $z = z_0$ 是 $\frac{f'(z)}{f(z)}$ 的单极点.

定理5.4 设 $z_0$ 是 $f(z)$ 的孤立奇点，则 $z_0$ 是 $f(z)$ 的本性奇点的充分必要条件是 $\lim_{z \to z^+} f(z)$ 既不存在也不为 $\infty$ .

对于本性奇点,我们通常是将函数在奇点的去心邻域中罗朗展开以后再来判断.

## 2. 留数定理及留数计算

(1) 留数的定义及留数定理

定义5.3 设 $z_0$ 为 $f(z)$ 的一个孤立奇点，则 $f(z)$ 在 $z_0$ 的一个去心邻域 $D(z_0, R) \setminus \{z_0\} = \{z_0; 0 < |z - z_0| < R\}$ 中解析. 其罗朗展开式为

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} \quad (0 <   | z - z _ {0} | <   R)
$$

定义 $\frac{1}{z - z_0}$ 的系数 $C_{-1}$ 为 $f(z)$ 在 $z_0$ 点的留数，记为

$$
\operatorname{Res} [ f; z _ {0} ] = C _ {- 1}\tag{5.7}
$$

由于系数公式 $C_{n}=\frac{1}{2\pi\mathrm{i}}\oint_{C_{r}}\frac{f(\zeta)}{(\zeta-z_{0})^{n+1}}\mathrm{d}\zeta$ $(n=0,\pm1,\pm2,\cdots,0<r<R,C_{r}=\{z;|z-z_{0}|=r\})$ ，所以有

$$
C _ {- t} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {r}} f (\zeta) \mathrm{d} \zeta\tag{5.8}
$$

即

$$
\operatorname{Res} [ f; z _ {0} ] = C _ {- 1} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {r}} f (\zeta) \mathrm{d} \zeta
$$

$$
\oint_ {C _ {r}} f (\zeta) \mathrm{d} \zeta = 2 \pi \mathrm{i} C _ {- 1} = 2 \pi \mathrm{i} \mathrm{Res} [ f; z _ {0} ]\tag{5.8)'}
$$

此处 $z_0$ 是函数在闭曲线 $C_r$ 内部的唯一孤立奇点.

(5.8)'式也给出了函数在闭曲线上积分计算的一个重要方法.

例5 求积分 $\oint_{|z|=1} e^{\frac{2}{x}} dz$ .

解 $z = 0$ 是函数 $f(z) = \mathrm{e}^{\frac{2}{z}}$ 的孤立奇点， $\mathrm{e}^{\frac{2}{z}}$ 在 $\{z; 0 < |z| < +\infty\}$ 中的罗朗展开式为

$$
\mathrm{e} ^ {\frac {2}{z}} = 1 + \frac {2}{z} + \frac {1}{2 !} \left(\frac {2}{z}\right) ^ {2} + \dots + \frac {1}{n !} \left(\frac {2}{z}\right) ^ {n} + \dots
$$

$$
(0 <   | z | <   + \infty)
$$

$z = 0$ 是 $\mathrm{e}^{\frac{2}{z}}$ 的本性奇点，有 $C_{-1} = 2 = \mathrm{Res}[\mathrm{e}^{\frac{2}{z}};0]$ ，所以

$$
\oint_ {| z | = 1} \mathrm{e} ^ {\frac {2}{z}} \mathrm{d} z = 2 \pi \mathrm{iRes} [ \mathrm{e} ^ {\frac {2}{z}}; 0 ] = 4 \pi \mathrm{i}
$$

定理 5.5 （留数定理）设 C 是单连通区域 D 内的一条简单闭曲线（正向），如果 $f(z)$ 在 C 上解析，且在 C 内部除了有限个孤立奇点 $z_{1}, z_{2}, \cdots, z_{n}$ 外解析，则

$$
\oint_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ f; z _ {k} ]\tag{5.9}
$$

证 作 $C_k = \{z; |z - z_k| = \rho_k\} (k = 1, 2, \cdots, n)$ ，设 $\delta = \min \{\min_{\substack{1 \leqslant k \leqslant n \\ \zeta \in C}} |\zeta - z_k|, \min_{1 \leqslant i < j \leqslant n} |z_i - z_j|\} (k = 1, 2, \cdots, n)$ 

取 $\rho_{k}<\frac{\delta}{2}$ ，则 $C_{k}$ 落在 C 内部，且互不包含互不相交。每个 $C_{k}$ 内只含有 $f(z)$ 的一个孤立奇点 $z_{k}(k=1,2,\cdots,n)$ （见图 5-1）。

由柯西积分定理 3.2 的推论 2 中(3.6)式与(5.8)'式, 得

$$
\begin{array}{r l} \oint_ {C} f (z) \mathrm{d} z & = \sum_ {k = 1} ^ {n} \oint_ {C _ {k}} f (z) \mathrm{d} z \\ & = \sum_ {k = 1} ^ {n} 2 \pi \mathrm{iRes} [ f; z _ {k} ] \\ & = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \mathrm{Res} [ f; z _ {k} ] \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/5b0461c5c59e2e134ad56c25c25fa2359d62083abbe1f2042376666628f344c4.jpg)



图5-1


(2) 留数计算

关于函数在孤立奇点处的留数计算,主要就是讨论函数在极点处的留数计算公式.因为可去奇点的留数显然为零(函数在可去奇点的去心邻域中的罗朗展开式的负幂项系数均为零,所以 $C_{-1}=0$ ),而对函数在本性奇点处的留数,除了用罗朗展开找出 $C_{-1}$ 外没有其他更简捷的方法.下面就极点的情况讨论留数的计算公式(当然最基本的方法仍然是罗朗展开后求 $C_{-1}$ 的方法).

定理5.6 设 $z_0$ 是 $f(z)$ 的 $m$ 级极点 $(m \geqslant 1)$ ，则

$$
\operatorname{Res} [ f; z _ {0} ] = \frac {1}{(m - 1) !} \lim _ {z \rightarrow z _ {0}} \frac {\mathrm{d} ^ {m - 1}}{\mathrm{d} z ^ {m - 1}} \left[ (z - z _ {0}) ^ {m} f (z) \right]\tag{5.10}
$$

$m = 1$ 时

$$
\operatorname{Res} [ f; z _ {0} ] = \lim _ {z \rightarrow z _ {0}} (z - z _ {0}) f (z)\tag{5.11}
$$

推论1 若 $f(z)$ 可表示成 $f(z) = \frac{\psi(z)}{(z - z_0)^m}$ , 其中 $m \geqslant 2$ 为整数; $\psi(z)$ 在 $z_0$ 点解析, 且 $\psi(z_0) \neq 0$ , 则

$$
\operatorname{Res} [ f; z _ {0} ] = \frac {\psi^ {(m - 1)} (z _ {0})}{(m - 1) !}\tag{5.12}
$$

推论2 若 $f(z) = \frac{P(z)}{Q(z)}$ ，其中 $P(z_0) \neq 0, Q(z_0) = 0, Q'(z_0) \neq 0$ ，（即 $z_0$ 是 $f(z)$ 的单极点）则

$$
\operatorname{Res} \left[ \frac {P (z)}{Q (z)}; z _ {0} \right] = \frac {P (z _ {0})}{Q ^ {\prime} (z _ {0})}\tag{5.13}
$$

推论3 若 $z_0$ 是 $g(z)$ 的 $k (k \geqslant 1)$ 级零点，是 $h(z)$ 的 $k + 1$ 级零点，此时 $z_0$ 是 $f(z) = \frac{g(z)}{h(z)}$ 的单极点，则

$$
\mathrm{Res} \left[ \frac {g (z)}{h (z)}; z _ {0} \right] = (k + 1) \frac {g ^ {(k)} (z _ {0})}{h ^ {(k + 1)} (z _ {0})}\tag{5.14}
$$

(证明见本章思考题及解答第8题)

例6 求 $f(z) = \frac{\pi \cot \pi z}{z^2}$ 在 $z_0 = 0$ 处的留数.

解 $f(z) = \frac{\pi\cot\pi z}{z^2} = \frac{\pi\cos\pi z}{z^2\sin\pi z}, z_0 = 0$ 是 $f(z)$ 的分母的三级零

点, 不是分子的零点, 所以 $z_{0}=0$ 是 $f(z)$ 的三级极点. 由公式 (5.10) 知

$$
\operatorname{Res} \left[ \frac {\pi \cot \pi z}{z ^ {2}}; 0 \right] = \frac {1}{2 !} \lim _ {z \rightarrow 0} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left[ z ^ {3} \cdot \frac {\pi \cot \pi z}{z ^ {2}} \right]
$$

$$
\begin{array}{r l} & {= \frac {1}{2} \lim _ {z \to 0} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} (z \pi \cot \pi z)} \\ & {= \frac {1}{2} \lim _ {z \to 0} \frac {\mathrm{d}}{\mathrm{d} z} (\pi \cot \pi z - \pi^ {2} z \csc^ {2} \pi z)} \\ & {= \frac {1}{2} \lim _ {z \to 0} [ - 2 \pi^ {2} \csc^ {2} \pi z + 2 \pi^ {3} z \csc^ {2} \pi z \cdot \cot \pi z ]} \\ & {= \pi^ {2} \lim _ {z \to 0} \csc^ {2} \pi z (\pi z \cot \pi z - 1)} \\ & {= \pi^ {2} \lim _ {z \to 0} \frac {\pi z \cos \pi z - \sin \pi z}{\sin^ {3} \pi z} \quad (\text {利用L'Hopital法则见}} \\ & {= \pi^ {2} \lim _ {z \to 0} \frac {- \pi^ {2} z \sin \pi z}{3 \sin^ {2} \pi z \cos \pi z \cdot \pi}} \\ & {= - \frac {\pi^ {2}}{3} \lim _ {z \to 0} \frac {\pi z}{\sin \pi z} \cdot \lim _ {z \to 0} \frac {1}{\cos \pi z} = - \frac {\pi^ {2}}{3}} \end{array}
$$

如果 $f(z)$ 是一个有理分式，即 $f(z) = \frac{P(z)}{Q(z)}$ ，其中 $P(z), Q(z)$ 分别为 $z$ 的 $m$ 与 $n$ 次（ $m < n, m, n$ 非负整数）多项式且无公共因子，则此时 $f(z)$ 除了有限个极点外在 $\mathfrak{C}$ 上别无其他孤立奇点。为了计算 $f(z)$ 在闭曲线 $C$ 上的复积分 $(f(z)$ 在闭曲线 $C$ 上解析，但在 $C$ 内部含有 $f(z)$ 的若干个奇点的情况），往往会将 $f(z) = \frac{P(z)}{Q(z)}$ 用初等方法转化成部分分式后再利用柯西积分公式或高阶导数的柯西积分公式去计算。这里，我们可以利用留数计算一步到位。此处只介绍两种情况：

(1) 设 $P(z)$ 为一个二次多项式， $z_{1}$ ， $z_{2}$ ， $z_{3}$ 是复常数，则

$$
\begin{array}{r l} f (z) & = \frac {P (z)}{(z - z _ {1}) (z - z _ {2}) (z - z _ {3})} \\ & = \frac {A}{z - z _ {1}} + \frac {B}{z - z _ {2}} + \frac {C}{z - z _ {3}} \end{array}\tag{5.15}
$$

其中 $A = \operatorname{Res}[f; z_1] = \frac{P(z_1)}{(z_1 - z_2)(z_1 - z_3)}$ 

$$
\begin{array}{r l} & B = \mathrm{Res} [ f; z _ {2} ] = \frac {P (z _ {2})}{(z _ {2} - z _ {1}) (z _ {2} - z _ {3})} \\ & C = \mathrm{Res} [ f; z _ {3} ] = \frac {P (z _ {3})}{(z _ {3} - z _ {1}) (z _ {3} - z _ {2})} \end{array}
$$

证 假设 $f(z)$ 能分解成下面形式的部分分式

$$
f (z) = \frac {P (z)}{(z - z _ {1}) (z - z _ {2}) (z - z _ {3})} = \frac {A}{z - z _ {1}} + \frac {B}{z - z _ {2}} + \frac {C}{z - z _ {3}}
$$

因为 $\frac{B}{z - z_2} +\frac{C}{z - z_3}$ 在 $z = z_{1}$ 点解析.

$$
\begin{array}{r l} \frac {B}{z - z _ {2}} & = \frac {B}{z - z _ {1} + z _ {1} - z _ {2}} = \frac {- B}{z _ {2} - z _ {1}} \frac {1}{1 - \frac {z - z _ {1}}{z _ {2} - z _ {1}}} \\ & = - \sum_ {n = 0} ^ {\infty} \frac {B}{(z _ {2} - z _ {1}) ^ {n + 1}} (z - z _ {1}) ^ {n} \end{array}
$$

(在 $\left| z - z_{1} \right| < \left| z_{2} - z_{1} \right|$ 中)

$$
\begin{array}{r l} \frac {C}{z - z _ {3}} & = - \frac {C}{z _ {3} - z _ {1}} \frac {1}{1 - \frac {z - z _ {1}}{z _ {3} - z _ {1}}} = - \frac {C}{z _ {3} - z _ {1}} \sum_ {n = 0} ^ {\infty} \frac {1}{(z _ {3} - z _ {1}) ^ {n}} (z - z _ {1}) ^ {n} \\ & = - \sum_ {n = 0} ^ {\infty} \frac {C}{(z _ {3} - z _ {1}) ^ {n + 1}} (z - z _ {1}) ^ {n} \end{array}
$$

$$
(\text { 在 } | z - z _ {1} | <   | z _ {3} - z _ {1} | \text { 中 })
$$

令 $\delta \leqslant \min \{|z_2 - z_1|, |z_3 - z_1|\}$ ，所以在 $|z - z_1| < \delta$ 中， $\frac{B}{z - z_2} + \frac{C}{z - z_3}$ 的台劳展开式为：

$$
- \sum_ {n = 0} ^ {\infty} \left[ \frac {B}{(z _ {2} - z _ {1}) ^ {n + 1}} + \frac {C}{(z _ {3} - z _ {1}) ^ {n + 1}} \right] (z - z _ {1}) ^ {n}
$$

则在 $0 < |z - z_1| < \delta$ 中， $f(z)$ 的罗朗展开式为：

$$
f (z) = \frac {A}{z - z _ {1}} - \sum_ {n = 0} ^ {\infty} C _ {n} (z - z _ {1}) ^ {n} \quad (0 <   | z - z _ {1} | <   \delta)
$$

其中

所以

$$
\begin{array}{r l} {C _ {n} = - \left[ \frac {B}{(z _ {2} - z _ {1}) ^ {n + 1}} + \frac {C}{(z _ {3} - z _ {1}) ^ {n + 1}} \right]} & {(n = 0,   1,   2,   \dots)} \\ {\mathrm{Re} [ f;   z _ {1} ] = A} \end{array}
$$

又因为

$$
\begin{array}{r l} {\mathrm{Res} [ f; z _ {1} ] = \mathrm{Res} \Big [ \frac {P (z)}{(z - z _ {1}) (z - z _ {2}) (z - z _ {3})}; z _ {1} \Big ]} & {(z _ {1} \text {为单极点})} \\ & {= \lim _ {z \to z _ {1}} \big [ (z - z _ {1}) f (z) \big ]} \\ & {= \frac {P (z _ {1})}{(z _ {1} - z _ {2}) (z _ {1} - z _ {3})}} \end{array}
$$

所以有

$$
A = \operatorname{Res} [ f; z _ {1} ] = \frac {P (z _ {1})}{(z _ {1} - z _ {2}) (z _ {1} - z _ {3})}
$$

同理可得

$$
\begin{array}{l} B = \operatorname{Res} [ f; z _ {2} ] = \frac {P (z _ {2})}{(z _ {2} - z _ {1}) (z _ {2} - z _ {3})} \\ C = \operatorname{Res} [ f; z _ {3} ] = \frac {P (z _ {3})}{(z _ {3} - z _ {1}) (z _ {3} - z _ {2})} \end{array}
$$

(2) 如果 $P(z)$ 最多是二次多项式，则

$$
\begin{array}{r l} f (z) & = \frac {P (z)}{(z - z _ {1}) ^ {2} (z - z _ {2})} \\ & = \frac {A}{(z - z _ {1}) ^ {2}} + \frac {B}{z - z _ {1}} + \frac {C}{z - z _ {2}} \end{array}\tag{5.16}
$$

$$
\begin{array}{r l} {\text {其中}} & {A = \operatorname{Res} [ (z - z _ {1}) f (z); z _ {1} ]} \\ & {B = \operatorname{Res} [ f; z _ {1} ]} \\ & {C = \operatorname{Res} [ f; z _ {2} ]} \end{array}
$$

证略.

例7 展开 $f(z) = \frac{3z + 2}{z(z - 1)(z - 2)}$ 为部分分式.

解 由(5.15)式知

$$
\frac {3 z + 2}{z (z - 1) (z - 2)} = \frac {A}{z} + \frac {B}{z - 1} + \frac {C}{z - 2}
$$

其中 $A = \operatorname{Res}[f;0] = 1$ 

$$
B = \operatorname{Res} [ f; 1 ] = \lim _ {z \rightarrow 1} \frac {3 z + 2}{z (z - 2)} = - 5
$$

$$
C = \operatorname{Res} [ f; 2 ] = \lim _ {z \rightarrow 2} \frac {3 z + 2}{z (z - 1)} = 4
$$

例8 将 $f(z) = \frac{z^2 - 7z + 4}{z^2(z + 4)}$ 展开为部分分式.

解 由(5.16)式知

$$
\frac {z ^ {2} - 7 z + 4}{z ^ {2} (z + 4)} = \frac {A}{z ^ {2}} + \frac {B}{z} + \frac {C}{z + 4}
$$

其中 $A = \operatorname{Res}[zf(z);0] = \lim_{z\to 0}\frac{z^2 - 7z + 4}{z + 4} = 1$ 

$$
\begin{array}{r l} B & = \operatorname{Res} [ f; 0 ] = \lim _ {z \to 0} \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {z ^ {2} - 7 z + 4}{z + 4} \right] \\ & = \lim _ {z \to 0} \frac {(z + 4) (2 z - 7) - (z ^ {2} - 7 z + 4)}{(z + 4) ^ {2}} = - 2 \end{array}
$$

$$
C = \operatorname{Res} [ f; - 4 ] = \lim _ {z \rightarrow - 4} \frac {z ^ {2} - 7 z + 4}{z ^ {2}} = 3
$$

所以有

$$
\frac {z ^ {2} - 7 z + 4}{z ^ {2} (z + 4)} = \frac {1}{z ^ {2}} - \frac {2}{z} + \frac {3}{z + 4}
$$

例9 计算积分 $\oint_{|z| = \frac{3}{2}}\frac{1}{z^4 - z^3 - 2z^2}\mathrm{d}z.$ 

解 被积函数 $f(z) = \frac{1}{z^4 - z^3 - 2z^2} = \frac{1}{z^2(z + 1)(z - 2)}$ 在

$|z|<\frac{3}{2}$ 内有两个孤立奇点 $z_{1}=0, z_{2}=-1$ . 所以

$$
\oint_ {| z | = \frac {3}{2}} \frac {1}{z ^ {4} - z ^ {3} - 2 z ^ {2}} \mathrm{d} z = 2 \pi \mathrm{i} [ \operatorname{Res} (f; 0) + \operatorname{Res} (f; - 1) ]
$$

因为 $z = 0$ 为 $f(z)$ 的二级极点，所以

$$
\begin{array}{r l} \mathrm{Res} [ f; 0 ] & = \lim _ {z \to 0} \frac {\mathrm{d}}{\mathrm{d} z} \left[ z ^ {2} \cdot \frac {1}{z ^ {2} (z + 1) (z - 2)} \right] \\ & = \lim _ {z \to 0} \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {1}{3} \left(\frac {1}{z - 2} - \frac {1}{z + 1}\right) \right] \\ & = \lim _ {z \to 0} \frac {1}{3} \left[ \frac {1}{(z + 1) ^ {2}} - \frac {1}{(z - 2) ^ {2}} \right] = \frac {1}{3} \cdot \frac {3}{4} = \frac {1}{4} \end{array}
$$

因为 $z = -1$ 是单极点，所以

$$
\operatorname{Res} [ f; - 1 ] = \lim _ {z \rightarrow - 1} \frac {1}{z ^ {2} (z - 2)} = - \frac {1}{3}
$$

$$
\oint_ {| z | = \frac {3}{2}} \frac {1}{z ^ {4} - z ^ {3} - 2 z ^ {2}} \mathrm{d} z = 2 \pi \mathrm{i} \left[ \frac {1}{4} - \frac {1}{3} \right] = - \frac {\pi \mathrm{i}}{6}
$$

例10 求 $\operatorname{Res}\left[z^4\sin \frac{1}{z}; 0\right]$ .

解 因为 $z = 0$ 是函数 $z^4 \sin \frac{1}{z}$ 的孤立奇点，它在 $\{z; 0 < |z| < +\infty\}$ 中罗朗展开式

$$
\begin{array}{r l} z ^ {4} \sin \frac {1}{z} & = z ^ {4} \left(\frac {1}{z} - \frac {1}{3 !} \cdot \frac {1}{z ^ {3}} + \frac {1}{5 !} \cdot \frac {1}{z ^ {5}} + \dots\right) (0 <   | z | <   + \infty) \\ & = z ^ {3} - \frac {z}{3 !} + \frac {1}{5 !} \cdot \frac {1}{z} - \frac {1}{7 !} \cdot \frac {1}{z ^ {3}} + \dots (0 <   | z | <   + \infty) \end{array}
$$

所以有

$$
\operatorname{Res} \left[ z ^ {4} \sin \frac {1}{z}; 0 \right] = \frac {1}{5 !}
$$

## 3. 留数定理的应用

借助于留数定理能计算某些类型的定积分. 如果这个定积分能够转化成可参数化的光滑曲线 $C$ 上的复积分来计算, 该复积分的被积函数 $f(z)$ 在 $C$ 上解析, 在 $C$ 内部只有有限个孤立奇点 (一般为极点的情况), 那么我们就可用留数定理来计算此复积分的值. 下面讨论几种类型的实积分.

(1) $\int_{0}^{2\pi}R(\cos\theta,\sin\theta)\mathrm{d}\theta$ 型积分

其中 $R(\cos\theta, \sin\theta)$ 表示是 $\cos\theta, \sin\theta$ 的有理函数.

定理5.7 设 $R(\cos \theta, \sin \theta)$ 是 $\cos \theta, \sin \theta$ 的有理函数，且在 $[0, 2\pi]$ 上连续，则

$\int_0^{2\pi}R(\cos \theta ,\sin \theta)\mathrm{d}\theta = 2\pi \mathrm{i}\sum \{f(z)$ 在单位圆内极点处的留数

(5.17) 

其中

$$
f (z) = \frac {1}{\mathrm{i} z} R \left[ \frac {z ^ {2} + 1}{2 z}, \frac {z ^ {2} - 1}{2 z \mathrm{i}}\right)
$$

(证明见参考书目[1] 143页)

例11 计算 $\int_0^{2\pi} \frac{\cos 2\theta}{5 + 3\cos\theta}\mathrm{d}\theta$ 的值.

解 设 $C: \{z; |z| = 1\}$ 的参数式表示为

$$
C: z = z (\theta) = \cos \theta + \mathrm{i} \sin \theta (0 \leqslant \theta \leqslant 2 \pi)
$$

$$
z ^ {2} = \cos 2 \theta + \mathrm{i} \sin 2 \theta , \frac {1}{z ^ {2}} = \cos 2 \theta - \mathrm{i} \sin 2 \theta
$$

所以

$$
\cos 2 \theta = \frac {1}{2} \left(z ^ {2} + \frac {1}{z ^ {2}}\right) = \frac {z ^ {4} + 1}{2 z ^ {2}}
$$

$$
\begin{array}{r l} f (z) & = \frac {1}{\mathrm{i} z} \frac {\frac {z ^ {4} + 1}{2 z ^ {2}}}{5 + 3 \frac {z ^ {2} + 1}{2 z}} = \frac {1}{\mathrm{i} z ^ {2}} \frac {z ^ {4} + 1}{3 z ^ {2} + 1 0 z + 3} \\ & = \frac {1}{\mathrm{i}} \frac {z ^ {4} + 1}{z ^ {2} (3 z + 1) (z + 3)} = \frac {1}{3 \mathrm{i}} \frac {z ^ {4} + 1}{z ^ {2} \left(z + \frac {1}{3}\right) (z + 3)} \end{array}
$$

在 $\{z; |z| < 1\}$ 中， $f(z)$ 有二级极点 $z_1 = 0$ ，有单极点 $z_2 = -1/3$ 

$$
\begin{array}{r l} \operatorname{Res} [ f; 0 ] & = \lim _ {z \to 0} \frac {\mathrm{d}}{\mathrm{d} z} [ z ^ {2} \cdot f (z) ] \\ & = \frac {1}{3 \mathrm{i}} \lim _ {z \to 0} \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {z ^ {4} + 1}{(z + \frac {1}{3}) (z + 3)} \right] \\ & = \frac {1}{3 \mathrm{i}} \lim _ {z \to 0} \frac {(z ^ {2} + \frac {1 0}{3} z + 1) 4 z ^ {3} - (z ^ {4} + 1) (2 z + \frac {1 0}{3})}{(z + \frac {1}{3}) ^ {2} (z + 3) ^ {2}} \\ & = \frac {1}{3 \mathrm{i}} \frac {- \frac {1 0}{3}}{\frac {1}{9} \times 9} = \frac {- 1 0}{9 \mathrm{i}} = \frac {1 0}{9} \mathrm{i} \\ & \text {Res} [ f; - \frac {1}{3} ] = \lim _ {z \to - \frac {1}{3}} \left[ \frac {1}{3 \mathrm{i}} \cdot \frac {z ^ {4} + 1}{z ^ {2} (z + 3)} \right] = - \frac {4 1}{3 6} \mathrm{i} \\ & \int_ {0} ^ {2 \pi} \frac {\cos 2 \theta}{5 + 3 \cos \theta} d \theta = 2 \pi \mathrm{i} [ \operatorname{Res} (f; 0) + \operatorname{Res} (f; - \frac {1}{3}) ] \\ & = 2 \pi \mathrm{i} [ \frac {1 0}{9} \mathrm{i} - \frac {4 1}{3 6} \mathrm{i} ] = \frac {\pi}{1 8} \end{array}
$$

例12 计算 $\int_0^{2\pi} \frac{\sin^2 \theta}{5 - 4\cos \theta} \mathrm{d}\theta$ 的值.

解

$$
\frac {\sin^ {2} \theta}{5 - 4 \cos \theta} = \frac {\left(\frac {z ^ {2} - 1}{2 z \mathrm{i}}\right) ^ {2}}{5 - 4 \frac {z ^ {2} + 1}{2 z}}
$$

$$
\begin{array}{r l} f (z) & = \frac {1}{\mathrm{i} z} \frac {- \frac {(z ^ {2} - 1) ^ {2}}{4 z}}{5 z - 2 (z ^ {2} + 1)} = \frac {1}{4 \mathrm{i}} \frac {z ^ {4} - 2 z ^ {2} + 1}{z ^ {2} (2 z ^ {2} - 5 z + 2)} \\ & = \frac {1}{8 \mathrm{i}} \frac {z ^ {4} - 2 z ^ {2} + 1}{z ^ {2} (z - 2) \left(z - \frac {1}{2}\right)} \end{array}
$$

在 $|z| < 1$ 中，有二级极点 $z_{1} = 0$ ，有单极点 $z_{2} = \frac{1}{2}$ 

$$
\operatorname{Res} [ f; 0 ] = \lim _ {z \rightarrow 0} \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {z ^ {4} - 2 z ^ {2} + 1}{8 \mathrm{i} (z - 2) \left(z - \frac {1}{2}\right)} \right] = - \frac {5}{1 6} \mathrm{i}
$$

$$
\operatorname{Res} \left[ f; \frac {1}{2} \right] = \lim _ {z \rightarrow \frac {1}{2}} \frac {z ^ {4} - 2 z ^ {2} + 1}{8 \mathrm{i} z ^ {2} (z - 2)} = \frac {\frac {9}{1 6}}{8 \mathrm{i} \times \frac {1}{4} \times \left(- \frac {3}{2}\right)} = \frac {3}{1 6} \mathrm{i}
$$

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {\sin^ {2} \theta}{5 - 4 \cos \theta} \mathrm{d} \theta & = 2 \pi \mathrm{i} \left[ \operatorname{Res} (f; 0) + \operatorname{Res} \left(f; \frac {1}{2}\right) \right] \\ & = 2 \pi \mathrm{i} \left[ - \frac {5}{1 6} \mathrm{i} + \frac {3}{1 6} \mathrm{i} \right] = \frac {\pi}{4} \end{array}
$$

(2) $\int_{-\infty}^{+\infty} f(x) \mathrm{d}x$ 型积分

$f(x)$ 为有理函数，如果下式右边极限存在，定义 $f(x)$ 的柯西主值积分为

$$
P. V. \int_ {- \infty} ^ {+ \infty} f (x) \mathrm{d} x = \lim _ {R \rightarrow + \infty} \int_ {- R} ^ {R} f (x) \mathrm{d} x\tag{5.18}
$$

定理5.8 设 $f(z) = \frac{P(z)}{Q(z)}$ ，其中 $P(z)$ 与 $Q(z)$ 分别是 $z$ 的 $m$ 与 $n$ 次多项式 $(m, n$ 为非负整数). 如果对所有实数 $x$ 有 $Q(x) \neq 0$ , 且 $n \geqslant m + 2$ , 则

$$
P. V. \int_ {- \infty} ^ {+ \infty} \frac {P (x)}{Q (x)} \mathrm{d} x = 2 \pi \mathrm{i} \sum_ {j = 1} ^ {k} \operatorname{Res} \left[ \frac {P (z)}{Q (z)}; z _ {j} \right]\tag{5.19}
$$

其中 $z_{j}(j=1,2,\cdots,k)$ 是函数 $f(z)=\frac{P(z)}{Q(z)}$ 在上半平面的极点.
(证明见参考书目[1] 146页)

(3) $\int_{-\infty}^{+\infty}e^{iax}f(x)dx$ 型积分

设 $f(x) = \frac{P(x)}{Q(x)}$ 为有理函数， $P(x)$ 与 $Q(x)$ 分别是 $x$ 的 $m$ 与 $n$ 次多项式，其中 $n \geqslant m + 1$ 。如果对所有 $x, Q(x) \neq 0$ ，则

$$
P. V. \int_ {- \infty} ^ {+ \infty} {\frac {P (x)}{Q (x)}} \mathrm{cos} \alpha x   \mathrm{d} x   \text {与}   P. V. \int_ {- \infty} ^ {+ \infty} {\frac {P (x)}{Q (x)}} \mathrm{sin} \alpha x   \mathrm{d} x\tag{5.20}
$$

是收敛的广义积分. 这种类型的积分在富里叶(Fourier)变换与富里叶积分中经常会遇到. 我们将用留数的方法来说明这种积分是可以求得的. 我们可以利用恒等式

$$
\cos \alpha x = \mathrm{Re} [ \mathrm{e} ^ {\mathrm{i} \alpha x} ], \sin \alpha x = \mathrm{Im} [ \mathrm{e} ^ {\mathrm{i} \alpha x} ] (\alpha \text {为正实数})
$$

在解决了下面(5.21)式的积分计算后,就能得到(5.20)式的积分值.

定理5.9 设 $f(z) = \frac{P(z)}{Q(z)}, P(z)$ 与 $Q(z)$ 分别是 $z$ 的 $m$ 与 $n$ 次多项式，其中 $n \geqslant m + 1$ ，且 $Q(z)$ 在实轴上无零点. 如果 $\alpha > 0$ ，则

$$
\begin{array}{r l} I & = P. V. \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{i} \alpha z} f (z) \mathrm{d} z = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{i} \alpha z} \frac {P (z)}{Q (z)} \mathrm{d} z \\ & = 2 \pi \mathrm{i} \sum_ {j = 1} ^ {k} \mathrm{Res} \left[ \mathrm{e} ^ {\mathrm{i} \alpha z} \frac {P (z)}{Q (z)}; z _ {j} \right] \end{array}\tag{5.21}
$$

其中 $z_{j}(j=1,2,\cdots,k)$ 是 $f(z)$ 在上半平面的极点. 所以有

$$
P. V. \int_ {- \infty} ^ {+ \infty} \frac {P (z)}{Q (z)} \cos \alpha x d x = \operatorname{Re} [ I ]\tag{5.22}
$$

$$
P. V. \int_ {- \infty} ^ {+ \infty} \frac {P (z)}{Q (z)} \sin \alpha x d x = \operatorname{Im} [ I ]\tag{5.23}
$$

注意：我们不能用 $\cos \alpha z$ 或 $\sin \alpha z$ 代替公式(5.21)中的 $\mathbf{e}^{\mathrm{i}\alpha z}$ 来计算(5.22)式或(5.23)式的积分值.

(证明见参考书目[1] 148页)

例13 求积分 $\int_{-\infty}^{+\infty} \frac{\cos x}{x^2 - 2x + 5} \mathrm{d}x.$ 

解 令 $f(z) = \frac{1}{z^2 - 2z + 5} = \frac{1}{(z - 1)^2 + 2^2}, z = 1 + 2\mathrm{i}$ 是 $f(z)$ 在上半平面内的单极点. 又有 $\alpha = 1 > 0$ ，所以

$$
\operatorname{Res} \left[ \mathrm{e} ^ {\mathrm{i} z} f (z); 1 + 2 \mathrm{i} \right] = \frac {\mathrm{e} ^ {\mathrm{i} z}}{2 (z - 1)} \Big | _ {z = 1 + 2 \mathrm{i}} = \frac {\mathrm{e} ^ {\mathrm{i} (1 + 2 \mathrm{i})}}{4 \mathrm{i}} = \frac {\mathrm{e} ^ {- 2 + \mathrm{i}}}{4 \mathrm{i}}
$$

由公式(5.21)

$$
\begin{array}{r l} I & = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{i} z} f (z) \mathrm{d} z = \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} z}}{z ^ {2} - 2 z + 5} \mathrm{d} z \\ & = 2 \pi \mathrm{iRes} [ \mathrm{e} ^ {\mathrm{i} z} f (z); 1 + 2 \mathrm{i} ] \\ & = 2 \pi \mathrm{i} \cdot \frac {\mathrm{e} ^ {- 2 + \mathrm{i}}}{4 \mathrm{i}} = \frac {\pi}{2 \mathrm{e} ^ {2}} (\cos 1 + \mathrm{i} \sin 1) \end{array}
$$

由公式(5.22)

$$
\int_ {- \infty} ^ {+ \infty} \frac {\cos x}{z ^ {2} - 2 z + 5} d z = \operatorname{Re} (I) = \frac {\pi \cos 1}{2 e ^ {2}}
$$

如果在定理5.8与定理5.9中，函数 $f(z) = \frac{P(z)}{Q(z)}$ 在实轴上有单极点，那么有如下相类似的公式.

定理 5.10 设 $f(z)=\frac{P(z)}{Q(z)}$ ，其中 $P(z)$ 与 $Q(z)$ 分别是 z 的 m 与 n 次多项式，其中 $n\geqslant m+2$ 。 $Q(z)$ 在实轴上有单极点 $t_{j}(j=1,2,\cdots,l)$ ，则

$$
\begin{array}{r l} P. V. \int_ {- \infty} ^ {+ \infty} \frac {P (x)}{Q (x)} \mathrm{d} x & = 2 \pi \mathrm{i} \sum_ {j = 1} ^ {k} \operatorname{Res} \left[ \frac {P (z)}{Q (z)}; z _ {j} \right] \\ & + \pi \mathrm{i} \sum_ {j = 1} ^ {l} \operatorname{Res} \left[ \frac {P (z)}{Q (z)}; t _ {j} \right] \end{array}\tag{5.24}
$$

其中 $z_{j}(j=1,2,\cdots,k)$ 为 $f(z)=\frac{P(z)}{Q(z)}$ 在上半平面的极点.

将公式(5.24)与(5.19)比较,等式右边多了实轴上单极点处留数之和乘以 $\pi i$ .

定理 5.11 设 $f(z)=\frac{P(z)}{Q(z)}$ ，其中 $P(z)$ 与 $Q(z)$ 分别是 z 的 m 与 n 次多项式，其中 $n\geqslant m+1$ ， $Q(z)$ 在实轴上有单极点 $t_{j}(j=1,2,\cdots,l)$ ， $\alpha$ 是正实数，则

$$
\begin{array}{l} I = P. V. \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{i} \mathrm{d} x} f (x) \mathrm{d} x \\ = 2 \pi \mathrm{i} \sum_ {j = 1} ^ {k} \operatorname{Res} [ \mathrm{e} ^ {\mathrm{i} \alpha z} f (z); z _ {j} ] + \pi \mathrm{i} \sum_ {j = 1} ^ {l} \operatorname{Res} [ \mathrm{e} ^ {\mathrm{i} \alpha z} f (z); t _ {j} ] \end{array}\tag{5.25}
$$

其中 $z_{j}(j=1,2,\cdots,k)$ 是 $f(z)$ 在上半平面的极点，

$$
\begin{array}{l} P. V. \int_ {- \infty} ^ {+ \infty} \frac {P (x)}{Q (x)} \cos a x \mathrm{d} x = \operatorname{Re} [ I ] \\ P. V. \int_ {- \infty} ^ {+ \infty} \frac {P (x)}{Q (x)} \sin a x \mathrm{d} x = \operatorname{Im} [ I ] \end{array}\tag{5.26}
$$

(5.27) 

公式(5.25)与(5.21)相比较,等式右边多了有关实轴上单极点 $t_{1},t_{2},\cdots,t_{l}$ 的留数值之和乘 $\pi i$ .

为了证明定理 5.10 与定理 5.11, 先介绍如下引理.

引理 设 $f(z)$ 在实轴上有单极点 $z_0$ ，如果 $C: z = z_0 + r e^{i\theta}$ $(0 \leqslant \theta \leqslant \pi)$ ，则

$$
\lim _ {r \rightarrow 0} \int_ {C} f (z) \mathrm{d} z = \mathrm{i} \pi \mathrm{Res} [ f; z _ {0} ]
$$

证 因为 $z_0$ 是 $f(z)$ 的单极点，所以 $f(z)$ 在 $z_0$ 的去心邻域

$D(z_0, \delta) \backslash \{z_0\}$ 中的罗朗级数为

$$
f (z) = \frac {C _ {- 1}}{z - z _ {0}} + g (z)
$$

其中 $C_{-1} = \operatorname{Res}[f; z_0]$ ， $g(z)$ 在 $z_0$ 点解析.

曲线 $C: z = z_0 + r\mathrm{e}^{\mathrm{i}\theta}, (0 \leqslant \theta \leqslant \pi), (0 < r < \delta)$ 

$$
\begin{array}{r l} \int_ {C} f (z) \mathrm{d} z & = \int_ {C} \left[ \frac {C _ {- 1}}{z - z _ {0}} + g (z) \right] \mathrm{d} z \\ & = \int_ {0} ^ {\pi} \left[ \frac {C _ {- 1}}{r e ^ {i \theta}} + g (z _ {0} + r e ^ {i \theta}) \right] \cdot r i e ^ {i \theta} \mathrm{d} \theta \\ & = \pi i C _ {- 1} + i r \int_ {0} ^ {\pi} g (z _ {0} + r e ^ {i \theta}) e ^ {i \theta} \mathrm{d} \theta \end{array}
$$

因为 $g(z)$ 在 $z_0$ 点解析，必连续，则必存在 $M > 0$ ，使 $\mid g(z_0 + re^{i\theta})\mid \leqslant M(0\leqslant \theta \leqslant \pi)$ 

所以

$$
\mid \lim _ {r \to 0} r \int_ {0} ^ {\pi} g (z _ {0} + r e ^ {i \theta}) e ^ {i \theta} d \theta \mid \leqslant \lim _ {r \to 0} r \int_ {0} ^ {\pi} M d \theta = \lim _ {r \to 0} r \pi M = 0
$$

所以

$$
\lim _ {r \to 0} \int_ {C} f (z) \mathrm{d} z = \pi \mathrm{i} C _ {- 1} = \pi \mathrm{i} \mathrm{Res} [ f; z _ {0} ]
$$

下面我们来证明定理 5.10.

证明 设 $f(z)$ 在实轴上只有有限个单极点, 那么能够选取充分小的 $r > 0$ , 使落在上半平面内的半圆

$$
C _ {j}: z = t _ {j} + r \mathrm{e} ^ {\mathrm{i} \theta} (0 \leqslant \theta \leqslant \pi , j = 1, 2, \dots , l)
$$

是互不相交，互不包含，且均不包含 $f(z)$ 在上半平面内的极点 $z_{j}(j=1,2,\cdots,k)$ .

设 $R$ 充分大，使得 $f(z)$ 在上半平面内的极点包含在半圆 $C_R: z = \mathrm{Re}^{i\theta}$ （ $0 \leqslant \theta \leqslant \pi$ ）之中，且使 $f(z)$ 在实轴上的单极点落在 $(-R, R)$ 内部.

设 $C = C_{R} + \sum_{j=1}^{l} C_{j}^{-} + I_{R}$ （见图 5-2）， $I_{R}$ 是 $[-R, R]$ 区间上落在 $(t_{j} - r, t_{j} + r) (j = 1, 2, \cdots, l)$ 外的部分.

由留数定理知

$$
\int_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {j = 1} ^ {k} \operatorname{Res} [ f; z _ {j} ]
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/cbd0359e1ee4e48be591bd745c79ad1d7e39df056cd44802663cb6182ba0b6a4.jpg)



图5-2


而

$$
\begin{array}{r l} \int_ {C} f (z) \mathrm{d} z & = \int_ {C _ {R}} f (z) \mathrm{d} z + \sum_ {j = 1} ^ {l} \int_ {C _ {j} ^ {-}} f (z) \mathrm{d} z + \int_ {I _ {R}} f (x) \mathrm{d} x \\ & = \int_ {C _ {R}} f (z) \mathrm{d} z - \sum_ {j = 1} ^ {l} \int_ {C _ {j}} f (z) \mathrm{d} z + \int_ {I _ {R}} f (x) \mathrm{d} x \end{array}
$$

$$
\int_ {I _ {R}} f (x) \mathrm{d} x = 2 \pi \mathrm{i} \sum_ {j = 1} ^ {k} \operatorname{Res} (f; z _ {j}) + \sum_ {j = 1} ^ {l} \int_ {C _ {j}} f (z) \mathrm{d} z - \int_ {C _ {R}} f (z) \mathrm{d} z
$$

当 $R \to +\infty, r \to 0$ 时与定理5.8证明一样，有

$$
\lim _ {R \rightarrow \infty} \int_ {C _ {R}} f (z) \mathrm{d} z = 0
$$

且

$$
P. V. \int_ {- \infty} ^ {+ \infty} f (x) \mathrm{d} x = \lim _ {R \to \infty} \int_ {r \to 0} f (x) \mathrm{d} x
$$

由引理

$$
\lim _ {r \rightarrow 0} \int_ {C _ {j}} f (z) \mathrm{d} z = \pi \mathrm{iRes} [ f, t _ {j} ]
$$

所以

$$
P. V. \int_ {- \infty} ^ {+ \infty} f (x) \mathrm{d} x = 2 \pi \mathrm{i} \sum_ {j = 1} ^ {k} \operatorname{Res} (f; z _ {j}) + \pi \mathrm{i} \sum_ {j = 1} ^ {l} \operatorname{Res} (f; t _ {j})
$$

(定理 5.11 的证明方法与此相同, 此处从略)

例14 求积分 $\int_{-\infty}^{+\infty} \frac{x}{x^3 - 8} \mathrm{d}x$ .

解设

$$
\begin{array}{r l} f (z) & = \frac {z}{z ^ {3} - 8} = \frac {z}{(z - 2) (z ^ {2} + 2 z + 4)} \\ & = \frac {z}{(z - 2) [ (z + 1) ^ {2} + 3 ]} \end{array}
$$

其中 $z = 2$ 是实轴上的单极点， $z = -1 + \mathrm{i}\sqrt{3}$ 是上半平面的单极点，则

$$
\operatorname{Res} [ f, 2 ] = \lim _ {z \rightarrow 2} \frac {z}{z ^ {2} + 2 z + 4} = \frac {1}{6}
$$

$$
\begin{array}{r l} \mathrm{Res} [ f, - 1 + \mathrm{i} \sqrt {3} ] & = \lim _ {z \to - 1 + \mathrm{i} \sqrt {3}} \frac {z}{(z - 2) (z + 1 + \mathrm{i} \sqrt {3})} \\ & = \frac {- (1 + \mathrm{i} \sqrt {3})}{1 2} \end{array}
$$

由(5.24)式知

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {x}{x ^ {3} - 8} \mathrm{d} x & = 2 \pi \mathrm{iRes} (f; - 1 + \sqrt {3} \mathrm{i}) + \pi \mathrm{iRes} (f; 2) \\ & = 2 \pi \mathrm{i} \frac {- (1 + \sqrt {3} \mathrm{i})}{1 2} + \pi \mathrm{i} \cdot \frac {1}{6} = \frac {\sqrt {3}}{6} \pi \end{array}
$$

例15 求积分 $\int_{-\infty}^{+\infty} \frac{\sin x}{x(1 - x^2)} \mathrm{d}x$ .

解 设 $f(z) = \frac{1}{z(1 - z^2)}$ 在实轴上有三个单极点 $z_1 = 0, z_2 = 1, z_3 = -1$ ，则

$$
\operatorname{Res} \left[ \mathrm{e} ^ {\mathrm{i} z} f (z); 0 \right] = 1
$$

$$
\begin{array}{r l}\mathrm{Res} [ \mathrm{e} ^ {\mathrm{i} z} f (z); 1 ]&= \lim _ {z \rightarrow 1} \left[ (z - 1) \frac {\mathrm{e} ^ {\mathrm{i} z}}{z (1 - z ^ {2})} \right]\\&= - \frac {\mathrm{e} ^ {\mathrm{i}}}{2} = - \frac {1}{2} (\cos 1 + \mathrm{i} \sin 1)\end{array}
$$

$$
\begin{array}{r l}\operatorname{Res} [ \mathrm{e} ^ {\mathrm{i} z} f (z); - 1 ]&= \lim _ {z \rightarrow - 1} \left[ (z + 1) \frac {\mathrm{e} ^ {\mathrm{i} z}}{z (1 - z ^ {2})} \right]\\&= \frac {- \mathrm{e} ^ {- \mathrm{i}}}{2} = \frac {- 1}{2} (\cos 1 - \mathrm{i} \sin 1)\end{array}
$$

所以由(5.25)式知

$$
\begin{array}{r l} I & = \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x (1 - x ^ {2})} \mathrm{d} x = \pi \mathrm{i} \sum_ {j = 1} ^ {3} \operatorname{Res} [ \mathrm{e} ^ {\mathrm{i} z} f (z); z _ {j} ] \\ & = \pi \mathrm{i} \left[ 1 + \left(- \frac {1}{2} \cos 1 - \frac {1}{2} \mathrm{i} \sin 1\right) - \frac {1}{2} \cos 1 + \frac {\mathrm{i}}{2} \sin 1 \right] \\ & = \pi \mathrm{i} (1 - \cos 1) \end{array}
$$

再由(5.27)式知原积分

$$
\int_ {- \infty} ^ {+ \infty} \frac {\sin x}{x (1 - x ^ {2})} \mathrm{d} x = \operatorname{Im} [ I ] = \pi (1 - \cos 1)
$$

## *4. 关于解析函数在无穷远点的性态与无穷远点留数

(1) 解析函数在无穷远点的性态

定义5.4 如果函数 $f(z)$ 在无穷远点 $z = \infty$ 的一个去心邻域 $\{z; R < |z| < +\infty\} (R \geqslant 0)$ 内解析，则称 $z = \infty$ 为函数的孤立奇点.

定义5.5 设无穷远点 $z = \infty$ 为孤立奇点，则 $f(z)$ 在 $z = \infty$ 点的某个邻域 $\{z; R < |z| < \infty\}$ 中解析，则在此邻域内 $f(z)$ 可展开成罗朗级数

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} z ^ {n} = \sum_ {n = - \infty} ^ {0} C _ {n} z ^ {n} + \sum_ {n = 1} ^ {\infty} C _ {n} z ^ {n} \quad (R <   | z | <   \infty)\tag{5.28}
$$

(5.28)式右边第一部分 $\sum_{n = -\infty}^{0}C_{n}z^{n}$ 称为罗朗级数的解析（或正则）部分；第二部分 $\sum_{n = 1}^{\infty}C_nz^n$ 称为罗朗级数的主要部分（简称主部).如果

(1°) 主部为零(即 z 的正幂项系数全为零), 则称 $z = \infty$ 点为 $f(z)$ 的可去奇点;

(2°) 主部只有有限项不为零, 设 $C_{m} \neq 0 (m \geqslant 1 \text{ 整数})$ , $C_{m+k} = 0$ , k = 1, 2, 3, … 主部为

$$
C _ {1} z + C _ {2} z ^ {2} + \dots + C _ {m} z ^ {m}
$$

则称 $z = \infty$ 点为 $f(z)$ 的 $m$ 级极点；

(3°) 主部有无穷多项(即 z 的正幂项系数有无穷多个不为零)，则称 $z = \infty$ 为 $f(z)$ 的本性奇点.

例16 验证 $z = \infty$ 点是函数 $f(z) = \sin \frac{1}{z}$ 的可去奇点.

解 因为 $f(z) = \sin \frac{1}{z}$ 在 $\infty$ 点的去心邻域 $\{z; 0 < |z| < +\infty\}$ 内解析，它的罗朗级数为

$$
\begin{array}{r l} \sin \frac {1}{z} & = \frac {1}{z} - \frac {1}{3 ! z ^ {3}} + \frac {1}{5 ! z ^ {5}} + \dots \\ & + (- 1) ^ {n} \frac {1}{(2 n + 1) ! z ^ {2 n + 1}} + \dots (0 <   | z | <   \infty) \end{array}
$$

它不含有主部，所以 $z = \infty$ 是 $\sin \frac{1}{z}$ 的可去奇点.

例17 验证 $z = \infty$ 是函数 $f(z) = \mathrm{e}^z$ 的本性奇点.

解 $f(z) = \mathrm{e}^{z}$ 在 $\infty$ 点的邻域 $\{z; |z| < +\infty\}$ 中的罗朗级数

$$
f (z) = \mathrm{e} ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \dots + \frac {z ^ {n}}{n !} + \dots \quad (\mid z \mid <   \infty)
$$

因为主部有无穷多项,所以 $\infty$ 点是 $e^{z}$ 的本性奇点.

例18 验证 $z = \infty$ 是函数 $f(z) = z^2 + 1 + \frac{1}{z + 1}$ 的二级极点.

解 在 $\infty$ 的去心邻域 $\{z; 1 < |z| < +\infty\}$ 中 $f(z)$ 解析, 它的罗朗级数为

$$
\begin{array}{r l} f (z) & = z ^ {2} + 1 + \frac {1}{z + 1} = z ^ {2} + 1 + \frac {1}{z \left(1 + \frac {1}{z}\right)} \\ & = z ^ {2} + 1 + \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{z ^ {n + 1}} \quad (1 <   | z | <   \infty) \end{array}
$$

主部只有有限项， $C_{2}\neq0,\;C_{2+k}=0\;(k=1,2,\cdots)$ ，所以 $z=\infty$ 是 $f(z)$ 的二级极点.

如果 $z = \infty$ 是 $f(z)$ 的孤立奇点，即 $f(z)$ 在 $\{z; R < |z| < +\infty\}$ ( $R \geqslant 0$ ) 中解析。做变换 $z = \frac{1}{\zeta}$ ，记 $f(z) = f\left(\frac{1}{\zeta}\right) = g(\zeta)$ ，此时 $Z$ 平面上的环域 $\{z; R < |z| < +\infty\}$ 被映射为 $\zeta$ 平面上的 $\zeta = 0$ 的去心邻域 $\{\zeta; 0 < |\zeta| < \frac{1}{R}\}$ （如果 $R = 0$ ，规定 $\frac{1}{R} = \infty$ ）， $z = \infty$ 点映射成 $\zeta = 0$ ，所以 $\zeta = 0$ 是 $g(\zeta)$ 的孤立奇点，

$$
g (\zeta) = \sum_ {n = 0} ^ {+ \infty} C _ {- n} \zeta^ {n} + \sum_ {n = 1} ^ {\infty} C _ {n} \zeta^ {- n} (0 <   | \zeta | <   \frac {1}{R})\tag{5.29}
$$

它对应了

$$
f (z) = \sum_ {n = - \infty} ^ {0} C _ {n} z ^ {n} + \sum_ {n = 1} ^ {\infty} C _ {n} z ^ {n} \quad (R <   | z | <   + \infty)
$$

(5.29) 式右边第 2 式是 $g(\zeta)$ 在 $\zeta = 0$ 的去心邻域 $\left\{\zeta; 0 < |\zeta| < \frac{1}{R}\right\}$ 中罗朗级数的主部, 所以 $\zeta = 0$ 是 $g(\zeta)$ 的可去奇点、 $m$ 级极点、本性奇点就对应了 $z = \infty$ 是 $f(z)$ 的可去奇点、 $m$ 级极点、本性奇点.

与有穷的孤立奇点一样，判断它是可去奇点、极点、本性奇点的方法中除了用定义5.5外，也有相应的等价定理来判断，在此不再详细讨论.

如果 $z = \infty$ 是函数的可去奇点，通常称函数 $f(z)$ 在 $\infty$ 点是解析的，且规定它的极限值（存在，且为有限值）就是函数在 $\infty$ 点的值，即

$\lim_{z\to\infty}f(z)=f(\infty).$ 

如果 $z = \infty$ 是函数的极点，则有 $\lim_{z\to \infty}f(z) = \infty$ 

如果 $z = \infty$ 是函数 $f(z)$ 的本性奇点，则 $\lim_{z\to \infty}f(z)$ 不存在也不为 $\infty$ 

(2) 函数在无穷远点的留数

定义5.6 设 $\infty$ 点是 $f(z)$ 的孤立奇点， $f(z)$ 在 $\infty$ 点的去心邻域 $\{z; R < |z| < +\infty\}$ 内解析，则称积分

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {r} ^ {-}} f (z) \mathrm{d} z
$$

为 $f(z)$ 在 $\infty$ 点的留数，记为

$$
\operatorname{Res} [ f (z); \infty ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {r} ^ {-}} f (z) \mathrm{d} z\tag{5.30}
$$

其中 $C_r^- = \{z; |z| = r\} (R < r)$ 沿顺时针方向.

设 $f(z)$ 在 $\{z; R < |z| < +\infty\}$ 内的罗朗级数为

$$
\begin{array}{r l} f (z) & = \dots + \frac {C _ {- n}}{z ^ {n}} + \dots + \frac {C _ {- 1}}{z} + C _ {0} + C _ {1} z + \dots \\ & \quad + C _ {n} z ^ {n} + \dots \quad (R <   | z | <   + \infty) \end{array}
$$

对上式两边沿着 $C_r = \{z; |z| = r\}$ （逆时针方向）逐项积分，得

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {r}} f (z) \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \sum_ {n = - \infty} ^ {+ \infty} \oint_ {C _ {r}} C _ {n} z ^ {n} \mathrm{d} z = C _ {- 1}
$$

所以

$$
\operatorname{Res} [ f; \infty ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {r} ^ {-}} f (z) \mathrm{d} z = - \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {r}} f (z) \mathrm{d} z = - C _ {- 1}\tag{5.31}
$$

亦即 $\operatorname{Res}[f; \infty]$ 等于 $f(z)$ 在 $\infty$ 点的去心邻域内的罗朗展开式中 $\frac{1}{z}$ 项系数 $C_{-1}$ 的负值. 下面的定理对于计算复积分是很有用的, 特别是对于被积函数在闭围道内部有许多的孤立奇点而在围道外部只有很少的孤立奇点(或只有孤立奇点是 $\infty$ 点)的情况.

定理 5.12 如果函数 $f(z)$ 在扩充的复平面上只有有限个孤立奇点（包括 $\infty$ 点在内），设为 $z_{1}, z_{2}, \cdots, z_{n}$ 与 $\infty$ 点，则 $f(z)$ 在所有孤立奇点处的留数之和等于零，即

$$
\sum_ {k = 1} ^ {n} \operatorname{Res} [ f; z _ {k} ] + \operatorname{Res} [ f; \infty ] = 0\tag{5.32}
$$

证 作以原点为中心、充分大的以 R 为半径的圆 $C_{R} = \{z; |z| = R\}$ ，使孤立奇点 $z_{1}, z_{2}, \cdots, z_{n}$ 全被围在 $C_{R}$ 内部，由留数定理可知

$$
\oint_ {C _ {R}} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ f; z _ {k} ]
$$

$$
2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ f; z _ {k} ] - \oint_ {C _ {R}} f (z) \mathrm{d} z = 0
$$

即

$$
\sum_ {k = 1} ^ {n} \mathrm{Res} [ f; z _ {k} ] + \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {R} ^ {-}} f (z) \mathrm{d} z = 0
$$

由(5.30)式知

$$
\operatorname{Res} [ f; \infty ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {R} ^ {-}} f (z) \mathrm{d} z
$$

所以有

$$
\sum_ {k = 1} ^ {n} \operatorname{Res} [ f; z _ {k} ] + \operatorname{Res} [ f; \infty ] = 0
$$

关于 $\infty$ 点留数计算，除用公式(5.32)外，再介绍一个 $\infty$ 点留数计算公式：

$$
\operatorname{Res} [ f; \infty ] = - \operatorname{Res} \left[ f \left(\frac {1}{z}\right) \frac {1}{z ^ {2}}; 0 \right]\tag{5.33}
$$

事实上，由 $\infty$ 点留数定义， $f(z)$ 在 $\infty$ 点去心邻域 $\{z; R < |z| < \infty\}$ 中解析，则

$$
\operatorname{Res} [ f; \infty ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {c _ {r} ^ {-}} f (z) \mathrm{d} z
$$

其中 $C_{r}^{-} = \{z; |z| = r\}$ 顺时针方向， $R < r$ 。作 $z = \frac{1}{\zeta}$ ， $\mathrm{d}z = -\frac{1}{\zeta^2}\mathrm{d}\zeta$ 。 $z = r\mathrm{e}^{\mathrm{i}\theta}$ ， $\zeta = \rho \mathrm{e}^{\mathrm{i}\varphi}$ ，此时 $\rho = \frac{1}{r}$ ， $\varphi = -\theta$ 。所以当 $z$ 沿着 $C_{r}^{-}$ 按顺时针方向转一圈时，则 $\zeta$ 沿着 $C_{R_1} = \left\{\zeta; |\zeta| = R_1 = \frac{1}{r}\right\}$ 的逆时针方向转一圈，而 $f(z)$ 在 $\{z; R < |z| < +\infty\}$ 解析， $f\left(\frac{1}{\zeta}\right) = g(\zeta)$ 在 $\left\{\zeta; 0 < |\zeta| < \frac{1}{R}\right\}\left(R_1 = \frac{1}{r} < \frac{1}{R}\right)$ 中解析，所以 $\operatorname{Res}[f; \infty] = \frac{1}{2\pi\mathrm{i}} \oint_{C_r^-} f(z) \mathrm{d}z = \frac{-1}{2\pi\mathrm{i}} \oint_{C_{R_1}} f\left(\frac{1}{\zeta}\right) \cdot \frac{1}{\zeta^2} \mathrm{d}\zeta$ 函数 $\frac{f\left(\frac{1}{\zeta}\right)}{\zeta^2}$ 在 $\left\{\zeta; 0 < |\zeta| < \frac{1}{R}\right\}$ 中解析， $\zeta = 0$ 是 $\frac{f\left(\frac{1}{\zeta}\right)}{\zeta^2}$ 的孤立奇点，由留数定理得

$$
\operatorname{Res} [ f; \infty ] = - \operatorname{Res} \left[ f \left(\frac {1}{\zeta}\right) \frac {1}{\zeta^ {2}}; 0 \right]
$$

注意：如果 $z_0$ 是 $f(z)$ 的有穷可去奇点，由前面可知必有 $\operatorname{Res}[f; z_0] = 0$ ，但如果无穷远点 $\infty$ 是 $f(z)$ 的可去奇点，则该结论未必成立。例如 $f(z) = z\left(1 - \cos \frac{1}{z}\right)$ ，在 $\infty$ 点的去心邻域 $\{z; 0 < |z| < +\infty\}$ 中可展开罗朗级数

$$
f (z) = z \left(1 - \cos \frac {1}{z}\right)
$$

$$
\begin{array}{l} = z \left[ 1 - \left(1 - \frac {1}{2 ! z ^ {2}} + \frac {1}{4 ! z ^ {4}} + \dots + (- 1) ^ {n} \frac {1}{(2 n) ! z ^ {2 n}} + \dots\right) \right] \\ = z \left[ \frac {1}{2 ! z ^ {2}} - \frac {1}{4 ! z ^ {4}} + \dots + (- 1) ^ {n - 1} \frac {1}{(2 n) ! z ^ {2 n}} + \dots \right] \\ = \frac {1}{2 z} - \frac {1}{4 ! z ^ {3}} + \dots + (- 1) ^ {n - 1} \frac {1}{(2 n) ! z ^ {2 n - 1}} + \dots (0 <   | z | <   + \infty) \end{array}
$$

按定义 5.5, $z = \infty$ 是 $f(z)$ 的可去奇点，但由(5.31)式知

$$
\operatorname{Res} [ f (z); \infty ] = - C _ {- 1} = - \frac {1}{2} \neq 0.
$$

例19 计算积分 $\oint_{|z|=2} \frac{z}{(z^4+1)(z-3)} dz$ .

解 在 $\{z; |z| < 2\}$ 中， $f(z) = \frac{z}{(z^4 + 1)(z - 3)}$ 有 4 个单极点 $z_k = \mathrm{e}^{\frac{(2k + 1)}{4}\pi i} (k = 0, 1, 2, 3)$ ；在 $\{z; |z| > 2\}$ ，有单极点 $z = 3$ 与孤立奇点 $\infty$ 点。由留数定理知

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 2} \frac {z}{(z ^ {4} + 1) (z - 3)} \mathrm{d} z = \sum_ {k = 0} ^ {3} \operatorname{Res} [ f; z _ {k} ]
$$

又由(5.32)知

$$
\sum_ {k = 0} ^ {3} \operatorname{Res} [ f; z _ {k} ] + \operatorname{Res} [ f; 3 ] + \operatorname{Res} [ f; \infty ] = 0
$$

所以 $\frac{1}{2\pi\mathrm{i}}\oint_{|z|=2}\frac{z}{(z^4+1)(z-3)}\mathrm{d}z = -[\operatorname{Res}(f;3)+\operatorname{Res}(f;\infty)]$ 

因为 $f(z)$ 在 $\infty$ 点去心邻域 $\{z; 3 < |z| < +\infty\}$ 中解析， $f\left(\frac{1}{z}\right)$ 在 $\{z; 0 < |z| < \frac{1}{3}\}$ 中解析，所以

$$
\operatorname{Res} [ f; 3 ] = \operatorname{Res} \left[ \frac {z}{(z ^ {4} + 1) (z - 3)}; 3 \right] = \lim _ {z \rightarrow 3} \frac {z}{z ^ {4} + 1} = \frac {3}{8 2}
$$

$$
\begin{array}{r l} \mathrm{Res} [ f; \infty ] & = \mathrm{Res} \left[ \frac {z}{(z ^ {4} + 1) (z - 3)}; \infty \right] \\ & = - \mathrm{Res} \left[ \frac {f \left(\frac {1}{z}\right)}{z ^ {2}}; 0 \right] = - \mathrm{Res} \left[ \frac {z ^ {2}}{(1 + z ^ {4}) (1 - 3 z)}; 0 \right] \end{array}
$$

因为

$$
\frac {z ^ {2}}{(1 + z ^ {4}) (1 - 3 z)} = z ^ {2} (1 - z ^ {4} + z ^ {8} + \dots) [ 1 + 3 z + (3 z) ^ {2} + \dots ]
$$

$$
(0 <   | z | <   \frac {1}{3})
$$

所以

$$
\operatorname{Res} \left[ \frac {f \left(\frac {1}{z}\right)}{z ^ {2}}; 0 \right] = 0 \quad \left(0 <   | z | <   \frac {1}{3}\right)
$$

$$
\therefore \oint_ {| z | = 2} \frac {z}{(z ^ {4} + 1) (z - 3)} \mathrm{d} z = - 2 \pi \mathrm{iRes} [ f; 3 ] = - \frac {3}{4 1} \pi \mathrm{i}
$$

## 【思考题及解答】

1. 什么是解析函数的孤立奇点？它可以分成几种类型？它们是怎样定义的？

答 解析函数的孤立奇点定义为：设 $z_0$ 是 $f(z)$ 的奇点（即 $f(z)$ 在 $z_0$ 点不解析），但在 $z_0$ 点的某个去心邻域 $\{z; 0 < |z - z_0| < \delta\}$ 中 $f(z)$ 是解析的，则称 $z_0$ 为 $f(z)$ 的孤立奇点.

解析函数的孤立奇点可分为三类：可去奇点、极点、本性奇点。它是由 $f(z)$ 在孤立奇点的去心邻域中展开的罗朗级数的主部来定义的：

设 $z_0$ 是 $f(z)$ 的孤立奇点，则在 $z_0$ 的某个去心邻域 $\{z; 0 < |z - z_0| < \delta\}$ 内， $f(z)$ 可展开成罗朗级数

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} = \sum_ {n = - \infty} ^ {- 1} C _ {n} (z - z _ {0}) ^ {n} + \sum_ {n = 0} ^ {\infty} C _ {n} (z - z _ {0}) ^ {n}
$$

其中 $\sum_{n=0}^{\infty} C_n (z - z_0)^n$ 称为 $f(z)$ 的罗朗级数的解析部分.

$\sum_{n = -\infty}^{-1}C_n(z - z_0)^n$ 称为 $f(z)$ 的罗朗级数的主要部分或简称主部.

(1) $f(z)$ 的罗朗级数中的主部为零（即 $(z - z_0)$ 的负幂次系数 $C_n = 0$ $(n = -1, -2, \dots)$ ，此时称 $z_0$ 为 $f(z)$ 的可去奇点；

(2) $f(z)$ 的罗朗级数中的主部只有有限项，即 $(z-z_{0})$ 的负幂次系数只有有限个不为零， $C_{-m}\neq0\quad(m\geqslant1)$ ，但 $C_{-(m+k)}=0\quad(k=1,2,\cdots)$ .

注意：系数 $C_{-m+1}$ ， $C_{-m+2}$ ，…， $C_{-1}$ 可以为零，也可以不为零，此时罗朗级数表示为

$$
f (z) = \frac {C _ {- m}}{(z - z _ {0}) ^ {m}} + \frac {C _ {- m + 1}}{(z - z _ {0}) ^ {m - 1}} + \dots + \frac {C _ {- 1}}{z - z _ {0}} + \sum_ {n = 0} ^ {\infty} C _ {n} (z - z _ {0}) ^ {n}
$$

$$
(0 <   | z - z _ {0} | <   \delta)
$$

则称 $z_0$ 为 $f(z)$ 的极点，且为 $m$ 级极点；

(3) $f(z)$ 的罗朗级数中主部有无穷多项，即 $(z - z_0)$ 的负幂次系数有无穷多个不为零，则称 $z_0$ 为 $f(z)$ 的本性奇点.

2. 函数 $f(z) = \frac{1}{(z - 1)(z - 2)}$ 在 $\{z; 1 < |z| < 2\}$ 中的罗朗级数为

$$
f (z) = - \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n + 1}} - \sum_ {n = 1} ^ {\infty} \frac {1}{z ^ {n}} \quad (1 <   | z | <   2)
$$

其中有 $z$ 的无穷多个负幂次项系数不为零，那么是否可以说 $z = 0$ 是 $f(z)$ 的本性奇点？为什么？

答 不可以. 因为 $z = 0$ 是函数 $f(z) = \frac{1}{(z - 1)(z - 2)}$ 的解析点而不是孤立奇点. $z = 1$ 与 $z = 2$ 才是函数的孤立奇点. 要判断它们是什么样的孤立奇点, 必须按定义将函数 $f(z) = \frac{1}{(z - 1)(z - 2)}$ 在 $z = 1$ 的去心邻域 $\{z; 0 < |z - 1| < 1\}$ 与 $z = 2$ 的去心邻域 $\{z; 0 < |z - 2| < 1\}$ 中展开罗朗级数后由负幂次项系数来确定孤立奇点的性态.

3. 请证明 $z_0$ 是函数 $f(z)$ 的 $m (m \geqslant 1)$ 级极点的充要条件为 $z_0$ 是 $\frac{1}{f(z)}$ 的 $m$ 级零点.

证 必要性证明：设 $z_0$ 是 $f(z)$ 的 $m(m \geqslant 1)$ 级极点. 由定理5.2知，在 $z_0$ 的某个去心邻域 $\{0; 0 < |z - z_0| < \delta\}$ 中， $f(z)$ 可表示为

$$
f (z) \doteq \frac {\psi (z)}{(z - z _ {0}) ^ {m}}
$$

其中 $\psi(z)$ 在 $z_0$ 点解析，且 $\psi(z_0) \neq 0$ 。令 $\varphi(z) = \frac{1}{\psi(z)}$ ，所以 $\varphi(z)$ 在 $z_0$ 点解析，此时

$$
\frac {1}{f (z)} = (z - z _ {0}) ^ {m} \cdot \varphi (z) (m \geqslant 1)
$$

其中 $\varphi(z)$ 在 $z_0$ 点解析，且 $\varphi(z_0) = \frac{1}{\psi(z_0)} \neq 0$ 。所以由定理4.13知， $z_0$ 为 $\frac{1}{f(z)}$ 的 $m (m \geqslant 1)$ 级零点。

充分性证明事实上就是逆此过程的证明，此处略去.

4. 试问 $z = 0$ 是函数 $\frac{\sin z^2}{(\sin z)^2}$ 的什么类型的孤立奇点？

答 $z = 0$ 是 $\frac{\sin z^2}{(\sin z)^2}$ 的可去奇点，这是因为

$$
\lim _ {z \rightarrow 0} \frac {\sin z ^ {2}}{z ^ {2}} = 1, \lim _ {z \rightarrow 0} \frac {(\sin z) ^ {2}}{z ^ {2}} = 1
$$

可见 $z = 0$ 是 $\sin z^2$ 的二级零点，也是 $(\sin z)^2$ 的二级零点，所以 $z = 0$ 是 $\frac{\sin z^2}{(\sin z)^2}$ 的可去奇点.

（注：或因为 $\lim_{z\to 0}\frac{\sin z^2}{(\sin z)^2} = 1$ 直接用定理5.1得到）

5. 试举出函数非孤立奇点的例子, 在非孤立奇点处函数可否展开成罗朗级数?

解 例如 $z_0 = 0$ 是函数 $f(z) = \frac{1}{\sin \frac{1}{z}}$ 的非孤立奇点. 因为 $z_n = \frac{1}{n\pi}$ ( $n = \pm 1, \pm 2, \cdots$ ) 也是函数的奇点, 且有

$$
z _ {n} = \frac {1}{n \pi} \rightarrow z _ {0} = 0 (n \rightarrow \infty)
$$

所以 $z_0 = 0$ 是函数 $f(z)$ 的奇点的极限点，它并非是孤立的.

因为函数 $f(z)$ 在非孤立奇点 $z_0$ 的任何去心邻域中总存在着 $f(z)$ 的无穷多个其他奇点，因此函数 $f(z)$ 在非孤立奇点 $z_0$ 的任何去心邻域中都不解析，亦即函数在非孤立奇点处不能罗朗展开.

6. 设函数 $\varphi(z)$ 与 $\psi(z)$ 分别以 $z = z_0$ 为 $m$ 级与 $n$ 级极点 $(m, n \geqslant 1)$ ，问下列三个函数：

(1) $\varphi(z)\psi(z)$ ; (2) $\varphi(z)+\psi(z)$ ; (3) $\frac{\varphi(z)}{\psi(z)}$ 

在 $z = z_0$ 处有什么性质？

解 已知 $z_0$ 是 $\varphi(z)$ 的 $m(m \geqslant 1)$ 级极点，所以存在 $\delta_1 > 0$ ，使当 $z \in \{z; 0 < |z - z_0| < \delta_1\}$ 时， $\varphi(z)$ 可表示为

$$
\varphi (z) = \frac {\varphi_ {1} (z)}{(z - z _ {0}) ^ {m}}\tag{i}
$$

其中 $\varphi_{1}(z)$ 在 $z_{0}$ 点解析，且 $\varphi_{1}(z_{0})\neq 0$ 

同样，因为 $z_0$ 是 $\psi(z)$ 的 $n(n \geqslant 1)$ 级极点，所以存在 $\delta_2 > 0$ ，使当 $z \in \{z; 0 < |z - z_0| < \delta_2\}$ 时， $\psi(z)$ 可表示为

$$
\psi (z) = \frac {\psi_ {1} (z)}{(z - z _ {0}) ^ {n}}\tag{ii}
$$

其中 $\psi_{1}(z)$ 在 $z_0$ 点解析，且 $\psi_{1}(z_{0})\neq 0$ ，所以当 $z\in \{z;0 < |z - z_0| < \delta \}$ 时（其中 $\delta = \min (\delta_1,\delta_2)$ ，(i)、(ii)式同时成立.

(1) 因为 $\varphi(z)\psi(z) = \frac{\varphi_1(z)\psi_1(z)}{(z - z_0)^{m + n}}, (z \in \{z; 0 < |z - z_0| < \delta\})$ 且 $\varphi_1(z)\psi(z)$ 在 $z_0$ 点解析，并且 $\varphi_1(z_0)\psi_1(z_0) \neq 0$ ，所以 $z_0$ 是 $\varphi(z)\psi(z)$ 的 $(m + n)$ 级极点.

(2) 不妨设 $m \geqslant n$ ，因为

$$
\begin{array}{r l} \varphi (z) + \psi (z) & = \frac {\varphi_ {1} (z)}{(z - z _ {0}) ^ {m}} + \frac {\psi_ {1} (z)}{(z - z _ {0}) ^ {n}} \\ & = \frac {\varphi_ {1} (z) + \psi_ {1} (z) (z - z _ {0}) ^ {m - n}}{(z - z _ {0}) ^ {m}} \quad (0 <   | z - z _ {0} | <   \delta) \end{array}
$$

其中 $\varphi_{1}(z) + \psi_{1}(z)(z - z_{0})^{m - n}$ 在 $z_0$ 点解析，且

$$
\varphi_ {1} (z _ {0}) + \psi_ {1} (z _ {0}) (z _ {0} - z) ^ {m - n} = \varphi_ {1} (z _ {0}) \neq 0
$$

所以 $z_0$ 是 $\varphi(z) + \psi(z)$ 的 $m$ 级极点.

$$
\frac {\varphi (z)}{\psi (z)} = \frac {\frac {\varphi_ {1} (z)}{\psi_ {1} (z)}}{(z - z _ {0}) ^ {m - n}} \quad (0 <   | z - z _ {0} | <   \delta) \tag {3}
$$

其中 $\frac{\varphi_1(z)}{\psi_1(z)}$ 在 $z_0$ 点解析，且 $\frac{\varphi_1(z_0)}{\psi_1(z_0)} \neq 0.$ 当 $m > n$ 时， $z_0$ 是 $\frac{\varphi(z)}{\psi(z)}$ 的 $(m - n)$ 级极点，当 $m \leqslant n$ 时， $z_0$ 是 $\frac{\varphi(z)}{\psi(z)}$ 的可去奇点.

7. 当有 $\operatorname{Res}[f(z); z_0] = 0$ 时，可否断定点 $z_0$ 必是 $f(z)$ 的可去奇点或解析点？

答 不能. 因为 $f(z)$ 在孤立奇点 $z_0$ 处的留数, 就是 $f(z)$ 在 $z_0$ 的一个去心邻域中罗朗展开式的 $(z - z_0)^{-1}$ 的系数 $C_1$ , 即

$$
C _ {- 1} = \operatorname{Res} [ f (z); z _ {0} ]
$$

而当 $z_0$ 是 $f(z)$ 的极点或是本性奇点时，其罗朗展开式中的 $C_{-1}$ 也可能为零.例如

(1) $z = 0$ 是函数 $f(z) = \frac{1}{z^2(1 - z^2)}$ 的二级极点， $f(z)$ 在 $\{z; 0 < |z| < 1\}$ 中的罗朗展开式为

$$
\frac {1}{z ^ {2} \cdot (1 - z ^ {2})} = \sum_ {n = 0} ^ {\infty} z ^ {2 n - 2} \quad (0 <   | z | <   1)
$$

而此时有 $\operatorname{Res}\left[\frac{1}{z^2(1 - z^2)};0\right] = 0.$ 

(2) $z = 0$ 是 $f(z) = \sin \frac{1}{z^2}$ 的本性奇点，而

$$
f (z) = \sin \frac {1}{z ^ {2}} = \frac {1}{z ^ {2}} - \frac {1}{3 ! z ^ {6}} + \dots + \frac {(- 1) ^ {n}}{(2 n + 1) !} \frac {1}{z ^ {4 n + 2}} + \dots
$$

$$
(0 <   | z | <   + \infty)
$$

此时也有 $\operatorname{Res}\left[\sin \frac{1}{z^2}; 0\right] = 0.$ 

8. 设 $z_0$ 是 $P(z)$ 的 $k$ 级零点和 $Q(z)$ 的 $k + 1$ 级零点 $(k \geqslant 0$ 整数), 由此可知 $z_0$ 是 $f(z) = \frac{P(z)}{Q(z)}$ 的单极点的一般情况, 试写出 $\operatorname{Res}[f(z); z_0]$ 的计算公式.

解 因为 $z_0$ 是 $P(z)$ 的 $k$ 级零点和 $Q(z)$ 的 $k + 1$ 级零点 $(k \geqslant 0$ 整数)，所以存在 $R > 0$ ，使 $z \in \{z; |z - z_0| < R\}$ 时有（见定理4.13）

$$
P (z) = (z - z _ {0}) ^ {k} P _ {1} (z)
$$

其中 $P_{1}(z)$ 在 $z_0$ 点解析，且

$$
P _ {1} (z _ {0}) = \frac {P ^ {(k)} (z _ {0})}{k !} \neq 0, Q (z) = (z - z _ {0}) ^ {k + 1} \cdot Q _ {1} (z)
$$

其中 $Q_{1}(z)$ 在 $z_0$ 点解析，且 $Q_{1}(z_{0}) = \frac{Q^{(k + 1)}(z_{0})}{(k + 1)!} \neq 0$ ，则

$$
f (z) = \frac {P (z)}{Q (z)} = \frac {\frac {P _ {1} (z)}{Q _ {1} (z)}}{z - z _ {0}}
$$

其中 $\frac{P_1(z)}{Q_1(z)}$ 在 $z_0$ 点解析，且

$$
\frac {P _ {1} (z _ {0})}{Q _ {1} (z _ {0})} = \frac {\frac {P ^ {(k)} (z _ {0})}{k !}}{\frac {Q ^ {(k + 1)} (z _ {0})}{(k + 1) !}} = (k + 1) \frac {P ^ {(k)} (z _ {0})}{Q ^ {(k + 1)} (z _ {0})} \neq 0.
$$

所以 $z = z_0$ 是 $f(z) = \frac{P(z)}{Q(z)}$ 的单极点.

$$
\operatorname{Res} \left[ \frac {P (z)}{Q (z)}; z _ {0} \right] = \lim _ {z \rightarrow z _ {0}} (z - z _ {0}) \frac {P (z)}{Q (z)} = \lim _ {z \rightarrow z _ {0}} \frac {P _ {1} (z)}{Q _ {1} (z)} = (k + 1) \frac {P ^ {(k)} (z _ {0})}{Q ^ {(k + 1)} (z _ {0})}
$$

9. 试讨论留数定理与柯西积分定理、柯西积分公式(包括高阶导数的柯西积分公式)在求围道积分中的联系与区别.

解（1）先讨论用留数定理计算围道积分与柯西积分定理、柯西积分公式之间的联系.

留数定理计算围道积分公式

$$
\oint_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ f; z _ {k} ]\tag{*}
$$

其中 $z_{k}(k=1,2,\cdots,n)$ 是 $f(z)$ 在 C 内的所有孤立奇点.

公式 $(\ast)$ 蕴含了柯西积分定理、柯西积分公式、高阶导数的柯西积分公式等积分计算式. 那是因为如果 $f(z)$ 在 $C$ 及其内部解析时， $(\ast)$ 式右边为 0，得 $\oint_{C} f(z) \mathrm{d}z = 0$ （柯西积分定理）；

如果被积函数为 $\frac{f(z)}{z - z_0}$ , 其中 $f(z)$ 在 $C$ 及其内部解析, $z_0$ 是闭曲线 $C$ 内部的点时, $z = z_0$ 是 $\frac{f(z)}{z - z_0}$ 的单极点, 所以由公式 (*) 可知

$$
\begin{array}{r l} & {\oint_ {C} \frac {f (z)}{z - z _ {0}} \mathrm{d} z = 2 \pi \mathrm{iRes} \Big [ \frac {f (z)}{z - z _ {0}}; z _ {0} \Big ]} \\ & {\qquad = 2 \pi \mathrm{i} \lim _ {z \to z _ {0}} (z - z _ {0})   \frac {f (z)}{z - z _ {0}} = 2 \pi \mathrm{i} f (z _ {0}) \quad (\text {柯西积分公式});} \end{array}
$$

如果被积函数为 $\frac{f(z)}{(z - z_0)^{n + 1}}$ ，其中 $f(z)$ 在 $C$ 及其内部解析， $z_0$ 是闭曲线 $C$ 内部的点时， $z_0$ 是 $\frac{f(z)}{(z - z_0)^{n + 1}}$ 的 $n + 1$ 级极点，由公式（*）可得

$$
\begin{array}{r l}\oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} \mathrm{d} z&= 2 \pi \mathrm{iRes} [ \frac {f (z)}{(z - z _ {0}) ^ {n + 1}}; z _ {0} ]\\&= \frac {2 \pi \mathrm{i}}{n !} \lim _ {z \rightarrow z _ {0}} \frac {\mathrm{d} ^ {n}}{\mathrm{d} z ^ {n}} [ (z - z _ {0}) ^ {n + 1} \cdot \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} ] = \frac {2 \pi \mathrm{i}}{n !} f ^ {(n)} (z _ {0})\end{array}
$$

此即为高阶导数的柯西积分公式. 从而可知, 凡可用柯西积分定理、柯西积分公式或高阶导数的柯西积分公式计算的围道积分, 均可用留数定理计算.

(2) 留数定理计算围道积分与柯西积分定理、柯西积分公式之间的区别.

有些围道积分可以用留数定理求得而未必可用柯西积分定理、柯西积分公式(或高阶导数的柯西积分公式)求得. 如被积函数在闭围道 $C$ 及其内部的极点不是以明显的 $\frac{f(z)}{(z - z_0)^m} (m \geqslant 1)$ 形式来表达时(其中 $f(z)$ 在 $C$ 及其内部 $D$ 内解析, $z_0 \in D$ ), 就不能用柯西积分公式(或高阶导数的柯西积分公式)而只能用留数定理计算了.

例如积分 $\oint_{|z|=1} \frac{1}{\mathrm{e}^z - 1} \mathrm{d}z$ ，被积函数 $f(z) = \frac{1}{\mathrm{e}^z - 1}$ 在 $\{z; |z| < 1\}$ 有单极点 $z = 0$ ，它可以用留数定理计算

$$
\oint_ {| z | = 1} \frac {1}{\mathrm{e} ^ {z} - 1} \mathrm{d} z = 2 \pi \mathrm{iRes} [ \frac {1}{\mathrm{e} ^ {z} - 1}; 0 ] = 2 \pi \mathrm{i} \cdot \frac {1}{\mathrm{e} ^ {0}} = 2 \pi \mathrm{i}
$$

而不能用柯西积分公式计算.

10. 不经计算能否回答 $\oint_{|z| = \frac{1}{2}}\frac{1}{z^2\sin(z^2)}\mathrm{d}z = ?$ 

答能.因为 $f(z) = \frac{1}{z^2\sin(z^2)}$ 在 $\left\{z;|z| < \frac{1}{2}\right\}$ 中有唯一的孤立奇点 $z_0 = 0$ ，且 $f(z)$ 为偶函数，所以它在以原点为中心的去心邻域中的罗朗级数只含有 $z$ 的偶数次幂项，可知 $C_{-1} = \mathrm{Res}\left[\frac{1}{z^2\sin(z^2)};0\right] = 0$ ，由留数定理得

$$
\oint_ {| z | = \frac {1}{2}} \frac {1}{z ^ {2} \sin (z ^ {2})} \mathrm{d} z = 2 \pi \mathrm{iRes} \left[ \frac {1}{z ^ {2} \sin (z ^ {2})}; 0 \right] = 0
$$

11. 函数 $f(z)$ 在 $R < |z| < +\infty$ 解析，则由定义知

$$
\operatorname{Res} [ f (z); \infty ] = - C _ {- 1}
$$

试问： $C_{-1}$ 是否是 $f(z)$ 在以原点为中心的去心邻域中罗朗展开式的 $\frac{1}{z}$ 项系数？为什么？在什么情况下可以是，请举例说明.

答 不是. 那是因为函数 $f(z)$ 在 $R < |z| < +\infty$ 解析, 则由定义知

$$
\operatorname{Res} [ f (z); \infty ] = - C _ {- 1}
$$

其中 $C_{-1}$ 是 $f(z)$ 在 $\{z; R < |z| < +\infty\}$ 中罗朗展开式 $\frac{1}{z}$ 项的系数.

但是，如果 $R = 0$ ，即函数 $f(z)$ 在全平面中只有奇点 $z = 0, z = \infty$ ，亦即 $f(z)$ 在 $\{z; 0 < |z| < +\infty\}$ 中解析，则此时有 $C_{-1} = \operatorname{Res}[f(z); 0]$ （因为由定理5.12可知，如果函数 $f(z)$ 在扩充复平面 $\overline{\mathfrak{G}}$ 上只有孤立奇点 $z = 0$ 与 $z = \infty$ 则由(5.32）式得 $\operatorname{Res}[f(z); 0] + \operatorname{Res}[f(z); \infty] = 0$ ）.

例如 $f(z) = \frac{\mathrm{e}^z}{z}$ 在 $\{z;0 < |z| < +\infty \}$ 中解析.它的罗朗展开式为

$$
\begin{array}{r l} \frac {\mathrm{e} ^ {z}}{z} & = \frac {1}{z} \left(1 + z + \frac {z ^ {2}}{2 !} + \dots + \frac {z ^ {n}}{n !} + \dots\right) \\ & = \sum_ {n = 0} ^ {\infty} \frac {z ^ {n - 1}}{n !} (0 <   | z | <   + \infty) \end{array}
$$

∴ $\operatorname{Res}\left[\frac{\mathrm{e}^{z}}{z};0\right]=1,\operatorname{Res}\left[\frac{\mathrm{e}^{z}}{z};\infty\right]=-1.$ 

12. 设 $f(z)$ 在 $\mathfrak{C}$ 上除孤立奇点 $z_0$ 外解析，试问可否用孤立奇点 $\infty$ 的邻域 $\{z; 0 < |z - z_0| < +\infty\}$ 中的罗朗级数展开式的 $\frac{1}{z - z_0}$ 项的系数 $C_{-1}$ 的负值来表示函数在 $\infty$ 点的留数：

$$
\operatorname{Res} [ f (z); \infty ] = - C _ {- 1}
$$

答 可以. 若 $f(z)$ 在 $\mathfrak{C}$ 上除孤立奇点 $z_0$ 外处处解析, 则孤立奇点 $\infty$ 的邻域既可用 $D_1 = \{z; |z_0| < |z| < +\infty\}$ 来表示也可以用 $D_2 = \{z; 0 < |z - z_0| <$ $+\infty$ 来表示. $\operatorname{Res}[f(z); \infty]$ 的计算既可用 $f(z)$ 在 $D_{1}$ 中的罗朗展开式中 $\frac{1}{z}$ 项的系数 $C_{-1}$ 的负值表示，也可以用 $f(z)$ 在 $D_{2}$ 中的罗朗展开式中 $\frac{1}{z - z_0}$ 项的系数 $C_{-1}$ 的负值表示.例如，

$$
\begin{array}{l} f (z) = \frac {\mathrm{e} ^ {z}}{z - 1} = \frac {\mathrm{e} ^ {z}}{z \left(1 - \frac {1}{z}\right)} = \frac {1}{z} \left(1 + z + \frac {z ^ {2}}{2 !} + \dots + \frac {z ^ {n}}{n !} + \dots\right) \\ \cdot \left(1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots + \frac {1}{z ^ {n}} + \dots\right) (1 <   | z | <   + \infty) \end{array}
$$

级数相乘后找出 $\frac{1}{z}$ 项的系数 $C_{-1}$ （其余项不必注意）

$$
C _ {- 1} = 1 + \frac {1}{1 !} + \frac {1}{2 !} + \dots + \frac {1}{n !} + \dots = e
$$

所以有

$$
\operatorname{Res} \left[ \frac {\mathrm{e} ^ {z}}{z - 1}; \infty \right] = - C _ {- 1} = - \mathrm{e}
$$

又因为

$$
\begin{array}{r l} f (z) & = \frac {\mathrm{e} ^ {z}}{z - 1} = \frac {1}{z - 1} \mathrm{e} \cdot \mathrm{e} ^ {z - 1} \\ & = \frac {\mathrm{e}}{z - 1} \left[ 1 + (z - 1) + \frac {(z - 1) ^ {2}}{2 !} + \dots + \frac {1}{n !} (z - 1) ^ {n} + \dots \right] \\ & (0 <   | z - 1 | <   + \infty) \end{array}
$$

找出 $\frac{1}{z - 1}$ 项的系数 $C_{-1} = \mathbf{e}$ . 同样有

$$
\operatorname{Res} \left[ \frac {\mathrm{e} ^ {z}}{z - 1}; \infty \right] = - C _ {- 1} = - \mathrm{e}
$$

## 【习题及解答】

1. 指出下列函数的孤立奇点类别, 如果是极点, 写出它是几级极点:
(1) $\frac{1}{z(z^{2}+1)^{2}}$ ; (2) $\frac{1}{z^{4}+1}$ ; (3) $\frac{1-e^{2z}}{z^{4}}$ ; (4) $z\cos\frac{1}{z}$ ;

(5) $\frac{z^2}{\mathrm{ch}az - 1}$ ; (6) $\mathrm{e}^{\frac{1}{z - 1}}$ ; (7) $\frac{\mathrm{e}^{z^2}}{(z - 1)^2}$ ; (8) $\frac{z}{z^2 + 2z + 5}$ . 

解（1）因为 $z_{1} = 0$ 是分母 $z(z^{2} + 1)^{2}$ 的一级零点，不是分子的零点，所以 $z_{1} = 0$ 是函数 $\frac{1}{z(z^2 + 1)^2}$ 的单极点.

因为 $z_{2,3} = \pm i$ 是分母 $z(z^2 + 1)^2$ 的二级零点，不是分子的零点，所以 $z_{2,3} = \pm i$ 是函数 $\frac{1}{z(z^2 + 1)^2}$ 的二级极点.

$$
z ^ {4} + 1 = 0, z ^ {4} = - 1, z _ {k} = \mathrm{e} ^ {\frac {2 k + 1}{4} \pi i} (k = 0, 1, 2, 3), \tag {2}
$$

因为 $(z^4 + 1)'_{z_k} \neq 0$ ，所以 $z_k (k = 0, 1, 2, 3)$ 是 $z^4 + 1 = 0$ 的一级零点； $z_k (k = 0, 1, 2, 3)$ 是 $\frac{1}{z^4 + 1}$ 的单极点.

(3) 对于函数 $f(z)=\frac{1-\mathrm{e}^{2z}}{z^{4}}$ ，因为 z=0 是分子 $(1-\mathrm{e}^{2z})$ 的一级零点，z=0 是分母 $z^{4}$ 的四级零点，所以 z=0 是函数 $\frac{1-\mathrm{e}^{2z}}{z^{4}}$ 的三级极点.

$$
\begin{array}{r l} \because z \cos \frac {1}{z} & = z \left(1 - \frac {1}{2 ! z ^ {2}} + \frac {1}{4 ! z ^ {4}} - \dots + \frac {(- 1) ^ {n}}{(2 n) !} \frac {1}{z ^ {2 n}} + \dots\right) \\ & = z - \frac {1}{2 ! z} + \frac {1}{4 !} \frac {1}{z ^ {3}} + \dots + \frac {(- 1) ^ {n}}{(2 n) !} \frac {1}{z ^ {2 n - 1}} + \dots \end{array} \tag {4}
$$

$$
(0 <   | z | <   + \infty)
$$

∴ z = 0 是 $z \cos \frac{1}{z}$ 的本性奇点.

(5) 对于函数 $\frac{z^2}{\mathrm{ch}az - 1}$ , 因为 $z = 0$ 是分子 $z^2$ 的二级零点, 又使 $\operatorname{ch}az = 1$ , 即 $\mathrm{e}^{ax} + \mathrm{e}^{-ax} = 2$ 时, 由 $\mathrm{e}^{2ax} - 2\mathrm{e}^{ax} + 1 = 0$ 得 $\mathrm{e}^{ax} = 1$ . 由 $az_k = 2k\pi i$ 得 $z_k = \frac{2k\pi i}{a}$ ( $k = 0, \pm 1, \dots$ ). 因为 $\operatorname{ch}az_k - 1 = 0$ , $(\operatorname{ch}az - 1)'_{z_k} = a\operatorname{sh}az_k = 0$ , $(\operatorname{ch}az - 1)'_{z_k} = a^2\operatorname{ch}az_k = a^2 \neq 0$ . 所以 $z_k = \frac{2k\pi i}{a}$ ( $k = 0, \pm 1, \dots$ ) 是分母 $\operatorname{ch}az - 1$ 的二级零点, $z = 0$ 是函数 $\frac{z^2}{\operatorname{ch}az - 1}$ 的可去奇点, $z_k = \frac{2k\pi i}{a}$ ( $k = \pm 1, \pm 2, \dots$ ) 不是分子 $z^2$ 的零点, 而是函数 $\frac{z^2}{\operatorname{ch}az - 1}$ 的二级极点.

(6) 因为 $e^{\frac{1}{z-1}} = \sum_{n=0}^{\infty} \frac{1}{n!} \cdot \frac{1}{(z-1)^n} \quad (0 < |z-1| < +\infty)$ ，所以 z = 1 是 $e^{\frac{1}{z-1}}$ 的本性奇点.

(7) 对于函数 $\frac{\mathrm{e}^{z^2}}{(z - 1)^2}$ , 因为 $z = 1$ 是分母 $(z - 1)^2$ 的二级零点, 不是分子 $\mathrm{e}^{z^2}$ 的零点, 所以 $z = 1$ 是函数 $\frac{\mathrm{e}^{z^2}}{(z - 1)^2}$ 的二级极点.

(8) 对于函数 $\frac{z}{z^2 + 2z + 5} = \frac{z}{(z + 1)^2 + 2^2}$ , 因为 $z = -1 \pm 2\mathrm{i}$ 是分母 $z^2 + 2z + 5$ 的一级零点, 不是分子的零点, 所以 $z = -1 \pm 2\mathrm{i}$ 是函数 $\frac{z}{z^2 + 2z + 5}$ 的一级极点.

2. 求下列函数 $f(z)$ 在孤立奇点处的留数（有限孤立奇点）：
(1) $\frac{1}{z^4 + 1}$ ; (2) $\tan z$ ; (3) $\frac{1 - e^{2z}}{z^n}$ (n为自然数);
(4) $\frac{1 + e^z}{z^2} + \frac{1}{z}$ ; (5) $\sin \frac{1}{z - 2}$ ; (6) $\frac{1}{z\sin z}$ ; (7) $\sin \frac{z}{z + 1}$ ;
(8) $z^2 e^{\frac{1}{z-1}}$ ; (9) $\frac{z^{2n}}{(1+z)^n}$ ; (10) $\frac{1}{z}e^{zt - \frac{1}{z}}$ .

解（1）由第1题的(2)可知 $z_{k} = \mathrm{e}^{\frac{2k + 1}{4}\pi \mathrm{i}}$ （ $k = 0, 1, 2, 3$ ）是函数 $\frac{1}{z^4 + 1}$ 的4个一级极点，所以

$$
\begin{array}{r l} \mathrm{Res} \left[ \frac {1}{z ^ {4} + 1}; z _ {k} \right] & = \frac {1}{(z ^ {4} + 1) ^ {\prime}} \Bigg | _ {z = z _ {k}} = \frac {1}{4 z _ {k} ^ {3}} = \frac {1}{4} \cdot \frac {z _ {k}}{z _ {k} ^ {4}} = - \frac {z _ {k}}{4} \\ & = - \frac {1}{4} \mathrm{e} ^ {\frac {2 k + 1}{4} \pi i} (k = 0, 1, 2, 3) \end{array}
$$

(2) 因为 $\tan z = \frac{\sin z}{\cos z}$ 使分母 $\cos z = 0$ 的点为 $z_{k} = k\pi + \frac{\pi}{2} \quad (k = 0, \pm 1, \pm 2, \cdots)$ ，且 $(\cos z)'_{z_{k}} = -\sin z_{k} \neq 0$ 。所以 $z_{k}$ 是分母的一级零点，不是分子 $\sin z$ 的零点。所以， $z_{k} = k\pi + \frac{\pi}{2} \quad (k = 0, \pm 1, \pm 2, \cdots)$ 是函数 $\tan z$ 的一级极点，

$$
\operatorname{Res} [ \tan z; z _ {k} ] = \operatorname{Res} \left[ \frac {\sin z}{\cos z}; z _ {k} \right] = \frac {\sin z _ {k}}{(\cos z) ^ {\prime} {} _ {z _ {k}}} = - 1
$$

(3) 对于函数 $\frac{1 - \mathrm{e}^{2z}}{z^n}$ ( $n$ 为自然数), $z = 0$ 是分母的 $n$ 级零点. 因为 $(1 - \mathrm{e}^{2z})_{z=0} = 0$ , $(1 - \mathrm{e}^{2z})'_{z=0} = -2\mathrm{e}^{2z}|_{z=0} \neq 0$ , 所以 $z = 0$ 是分子 $(1 - \mathrm{e}^{2z})$ 的一级零点.

当 $n = 1$ 时 $z = 0$ 是函数 $\frac{1 - \mathrm{e}^{2z}}{z}$ 的可去奇点， $n \geqslant 2$ 时， $z = 0$ 是函数 $\frac{1 - \mathrm{e}^{2z}}{z^n}$ 的 $n - 1$ 级极点，

$$
\begin{array}{r l} \frac {1 - e ^ {2 z}}{z ^ {n}} & = \frac {1}{z ^ {n}} \left\{1 - \left[ 1 + 2 z + \frac {1}{2 !} (2 z) ^ {2} + \dots + \frac {1}{(n - 1) !} (2 z) ^ {n - 1} + \dots \right] \right\} \\ & = - \frac {1}{z ^ {n}} \left(2 z + \frac {2 ^ {2}}{2 !} z ^ {2} + \dots + \frac {2 ^ {n - 1}}{(n - 1) !} z ^ {n - 1} + \dots\right) \quad (0 <   | z | <   + \infty) \\ & \therefore \operatorname{Res} \left[ \frac {1 - e ^ {2 z}}{z ^ {n}}; 0 \right] = \left\{ \begin{array}{l l} - \frac {2 ^ {n - 1}}{(n - 1) !}, & n \geqslant 2; \\ 0, & n = 1. \end{array} \right. \end{array}
$$

（4）对于函数 $\frac{1 + \mathrm{e}^z}{z^2} +\frac{1}{z} = \frac{1 + \mathrm{e}^z + z}{z^2}$ ，显然 $z = 0$ 为函数 $\frac{1 + \mathrm{e}^z}{z^2} +\frac{1}{z}$ 的二级极点.

$$
\begin{array}{r l}\mathrm{Res} \left[ \frac {1 + \mathrm{e} ^ {z}}{z ^ {2}} + \frac {1}{z}; 0 \right]&= \mathrm{Res} \left(\frac {1 + \mathrm{e} ^ {z} + z}{z ^ {2}}; 0\right) = \lim _ {z \rightarrow 0} \frac {\mathrm{d}}{\mathrm{d} z} \left[ z ^ {2} \cdot \frac {1 + \mathrm{e} ^ {z} + z}{z ^ {2}} \right]\\&= \lim _ {z \rightarrow 0} (\mathrm{e} ^ {z} + 1) = 2\end{array}
$$

$$
\because \sin \frac {1}{z - 2} = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(2 n + 1) !} \cdot \frac {1}{(z - 2) ^ {2 n + 1}} (0 <   | z - 2 | <   + \infty)
$$

所以 $z = 2$ 是函数 $\sin \frac{1}{z - 2}$ 的本性奇点，

$$
\operatorname{Res} \left[ \sin \frac {1}{z - 2}; 2 \right] = C _ {- 1} = 1
$$

(6) 对于函数 $\frac{1}{z\sin z}$ ，因为 z=0 是分母的二级零点，不是分子的零点； $z_{k}=k\pi$ （ $k=\pm1,\pm2,\cdots$ ）是分母的一级零点，不是分子的零点。所以，z=0 是函数 $\frac{1}{z\sin z}$ 的二级极点， $z_{k}=k\pi$ （ $k=\pm1,\pm2,\cdots$ ）是函数 $\frac{1}{z\sin z}$ 的一级极点。

$$
\begin{array}{r l}\mathrm{Res} \left[ \frac {1}{z \sin z}; 0 \right]&= \lim _ {z \rightarrow 0} \frac {\mathrm{d}}{\mathrm{d} z} \left[ z ^ {2} \cdot \frac {1}{z \sin z} \right] = \lim _ {z \rightarrow 0} \frac {\mathrm{d}}{\mathrm{d} z} \left(\frac {z}{\sin z}\right) = \lim _ {z \rightarrow 0} \frac {\sin z - z \cos z}{\sin^ {2} z}\\&= \lim _ {z \rightarrow 0} \frac {\cos z - \cos z + z \sin z}{2 \sin z \cos z} = 0\end{array}
$$

（或者因为 $f(z) = \frac{1}{z\sin z}$ 是偶函数，它在 $z = 0$ 的去心邻域 $\{z;0 < |z| < \pi \}$ 中的罗朗展开式不含 $z$ 的奇数次幂，所以 $C_{-1} = \mathrm{Res}\left[\frac{1}{z\sin z};0\right] = 0$ ）

$$
\begin{array}{r l} \mathrm{Res} \left[ \frac {1}{z \sin z}; k \pi \right] & = \mathrm{Res} \left[ \frac {\frac {1}{z}}{\sin z}; k \pi \right] = \frac {\frac {1}{k \pi}}{(\sin z) ^ {\prime} {} _ {z = k \pi}} \\ & = (- 1) ^ {k} \frac {1}{k \pi} (k = \pm 1, \pm 2, \dots) \end{array}
$$

(7) 对于函数 $\sin\frac{z}{z+1}$ ，z=-1 是它的孤立奇点（且为本性奇点），函数在 $\{z;0<|z+1|<+\infty\}$ 中的罗朗展开式为

$$
\begin{array}{r l} \sin \frac {z}{z + 1} & = \sin \frac {z + 1 - 1}{z + 1} = \sin \left(1 - \frac {1}{z + 1}\right) \\ & = \sin 1 \cdot \cos \frac {1}{z + 1} - \cos 1 \cdot \sin \frac {1}{z + 1} \\ & = \sin 1 \cdot \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(2 n) !} \frac {1}{(z + 1) ^ {2 n}} \\ & - \cos 1 \cdot \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{(2 n + 1) !} \cdot \frac {1}{(z + 1) ^ {2 n + 1}} (0 <   | z + 1 | <   + \infty) \\ & \therefore \operatorname{Res} \left[ \sin \frac {z}{z + 1}, - 1 \right] = - \cos 1 \end{array}
$$

(8) 对于函数 $z^{2} \cdot e^{\frac{1}{c-1}}$ ，z = 1 是它的孤立奇点（且为本性奇点），函数在 1 的去心邻域 $\{z; 0 < |z - 1| < +\infty\}$ 内的罗朗展开式为

$$
\begin{array}{r l} z ^ {2} \cdot \mathrm{e} ^ {\frac {1}{z - 1}} & = [ (z ^ {2} - 2 z + 1) + (2 z - 2) + 1 ] \mathrm{e} ^ {\frac {1}{z - 1}} \\ & = [ (z - 1) ^ {2} + 2 (z - 1) + 1 ] \cdot \\ & \left[ 1 + \frac {1}{z - 1} + \frac {1}{2 ! (z - 1) ^ {2}} + \dots + \frac {1}{n ! (z - 1) ^ {n}} + \dots \right] \end{array}
$$

$$
\begin{array}{r l} & = (z - 1) ^ {2} \left[ 1 + \frac {1}{z - 1} + \frac {1}{2 ! (z - 1) ^ {2}} + \dots + \frac {1}{n ! (z - 1) ^ {n}} + \dots \right] \\ & \quad + 2 (z - 1) \left[ 1 + \frac {1}{z - 1} + \frac {1}{2 ! (z - 1) ^ {2}} + \dots + \frac {1}{n ! (z - 1) ^ {n - 1}} + \dots \right] \\ & \quad + \left[ 1 + \frac {1}{z - 1} + \frac {1}{2 ! (z - 1) ^ {2}} + \dots + \frac {1}{n ! (z - 1) ^ {n - 1}} + \dots \right] \\ & \quad (0 <   | z - 1 | <   + \infty) \end{array}
$$

$$
C _ {- 1} = \frac {1}{3 !} + \frac {2}{2 !} + 1 = 2 \frac {1}{6}
$$

$$
\therefore \operatorname{Res} [ z ^ {2} \mathrm{e} ^ {\frac {1}{z - 1}}; 1 ] = 2 \frac {1}{6}
$$

(9) 对于函数 $\frac{z^{2n}}{(1+z)^{n}}$ , z = -1 是函数的 n 级极点.

$$
\begin{array}{r l} \mathrm{Res} \left[ \frac {z ^ {2 n}}{(1 + z) ^ {n}}; - 1 \right] & = \frac {1}{(n - 1) !} \lim _ {z \to - 1} \frac {\mathrm{d} ^ {n - 1}}{\mathrm{d} z ^ {n - 1}} \left[ (1 + z) ^ {n} \cdot \frac {z ^ {2 n}}{(1 + z) ^ {n}} \right] \\ & = \frac {1}{(n - 1) !} \lim _ {z \to - 1} \{2 n (2 n - 1) \dots [ 2 n - (n - 2) ] \cdot z ^ {2 n - (n - 1)} \} \\ & = \frac {1}{(n - 1) !} \frac {(- 1) ^ {n + 1} \cdot 2 n (2 n - 1) \cdots (n + 2) \cdot (n + 1) !}{(n + 1) !} \\ & = \frac {(- 1) ^ {n + 1} (2 n) !}{(n - 1) ! (n + 1) !} \end{array}
$$

(10) 对于函数 $\frac{1}{z} \mathrm{e}^{zt - \frac{1}{z}} = \frac{1}{z} \mathrm{e}^{zt} \cdot \mathrm{e}^{-\frac{1}{z}}, z = 0$ 是函数的本性奇点，函数在 $z = 0$ 的去心邻域 $\{z; 0 < |z| < +\infty\}$ 中的罗朗展开式为

$$
\begin{array}{r l} \frac {1}{z} \mathrm{e} ^ {z t - \frac {1}{z}} & = \frac {1}{z} \mathrm{e} ^ {z t} \cdot \mathrm{e} ^ {- \frac {1}{z}} \\ & = \frac {1}{z} \left[ 1 + z t + \frac {1}{2 !} (z t) ^ {2} + \dots + \frac {1}{n !} (z t) ^ {n} + \dots \right] \\ & \cdot \left[ 1 - \frac {1}{z} + \frac {1}{2 !} \frac {1}{z ^ {2}} + \dots + \frac {(- 1) ^ {n}}{n !} \frac {1}{z ^ {n}} + \dots \right] (0 <   | z | <   + \infty) \end{array}
$$

所以相乘后的级数 $\frac{1}{z}$ 的系数 $C_{-1}$ 为

$$
C _ {- 1} = \operatorname{Res} \left[ \frac {1}{z} \mathrm{e} ^ {z t - \frac {1}{z}}; 0 \right]
$$

$$
= 1 - t + \frac {1}{(2 !) ^ {2}} t ^ {2} + \dots + (- 1) ^ {n} \frac {t ^ {n}}{(n !) ^ {2}} + \dots = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {t ^ {n}}{(n !) ^ {2}}
$$

3. 利用留数定理计算下列积分：

(1) $\oint_{C} \frac{\sin z}{z} dz$ ，其中 $C$ 为圆周曲线 $\left\{z; |z| = \frac{3}{2}\right\}$ ;

(2) $\oint_{C} \frac{z}{(z - 1)(z - 2)^2} dz$ ，其中 $C$ 为圆周曲线 $\left\{z; |z - 2| = \frac{1}{2}\right\}$ ;

(3) $\oint_{|z|=1} \frac{z}{z^2 + 2z + 5} dz$ ;

(4) $\frac{1}{2\pi i} \oint_{|z|=2} \frac{e^{zt}}{z^2 + 1} dz$ ; (t 为实数)

(5) $\oint_{|z|=2} \frac{\operatorname{ch}\pi z}{z(z^2 + 1)} dz$ ;

(6) $\oint_{|z|=9} \frac{1}{e^z - 1} dz$ ;

(7) $\oint_{|z|=r} \frac{5z - 2}{z(z - 1)} dz (r > 1)$ ;

(8) $\oint_{|z|=1} \frac{\cos(e^{-z})}{z^2} dz$ ;

(9) $\oint_{|z|=8} \cot z dz.$ 

解（1）因为 $\lim_{z\to 0}\frac{\sin z}{z} = 1$ ，所以 $z = 0$ 为 $\frac{\sin z}{z}$ 的可去奇点，所以 $\operatorname {Res}\left(\frac{\sin z}{z};0\right) = 0,\oint_{|z| = \frac{3}{2}}\frac{\sin z}{z}\mathrm{d}z = 2\pi \mathrm{iRes}\left(\frac{\sin z}{z};0\right) = 0$ 

(2) 对于被积函数 $\frac{z}{(z - 1)(z - 2)^2}$ , 只有孤立奇点 $z = 2$ 落在积分曲线 $C = \left\{ z; |z - 2| = \frac{1}{2} \right\}$ 的内部, 且是二级极点, 所以 $\oint_{C} \frac{z}{(z - 1)(z - 2)^2} \mathrm{d}z = 2\pi \mathrm{i} \operatorname{Res}\left[\frac{z}{(z - 1)(z - 2)^2}; 2\right]$ (其中 $C: |z - 2| = \frac{1}{2}$ ) $= 2\pi \mathrm{i} \lim_{z \to 2} \frac{\mathrm{d}}{\mathrm{d}z} \left[ (z - 2)^2 \cdot \frac{z}{(z - 1)(z - 2)^2} \right] = -2\pi \mathrm{i}$ 

(3) 因为被积函数 $\frac{z}{z^2 + 2z + 5}$ 在 $\{z; |z| \leqslant 1\}$ 上解析（虽有奇点 $z_{1,2} = -1 \pm 2i$ ，但它们不在 $|z| < 1$ 内部），所以

$$
\oint_ {| z | = 1} \frac {z}{z ^ {2} + 2 z + 5} d z = 0
$$

(4) 因为被积函数 $\frac{e^{zt}}{z^{2}+1}$ 的奇点 $z=\pm i$ 在 $\{z; |z|<2\}$ 内部，且都是单

极点，所以

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 2} \frac {\mathrm{e} ^ {z t}}{z ^ {2} + 1} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{i}} \cdot 2 \pi \mathrm{i} \left[ \operatorname{Res} \left(\frac {\mathrm{e} ^ {z t}}{z ^ {2} + 1}; \mathrm{i}\right) + \operatorname{Res} \left(\frac {\mathrm{e} ^ {z t}}{z ^ {2} + 1}; - \mathrm{i}\right) \right] \\ & = \frac {\mathrm{e} ^ {\mathrm{i} t}}{2 \mathrm{i}} + \frac {\mathrm{e} ^ {- \mathrm{i} t}}{- 2 \mathrm{i}} = \sin t \end{array}
$$

(5) 因为在 $|z| < 2$ 内被积函数 $\frac{\mathrm{ch}\pi z}{z(z^2 + 1)}$ 有3个单极点 $z_1 = 0, z_2 = i, z_3 = -i$ , 所以

$$
\begin{array}{r l} \oint_ {z | = 2} \frac {\operatorname{ch} \pi z}{z (z ^ {2} + 1)} \mathrm{d} z & = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {3} \operatorname{Res} \left(\frac {\operatorname{ch} \pi z}{z (z ^ {2} + 1)}; z _ {k}\right) = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {3} \frac {\operatorname{ch} \pi z _ {k}}{3 z _ {k} ^ {2} + 1} \\ & = 2 \pi \mathrm{i} \left[ \operatorname{ch} 0 + \frac {\operatorname{ch} \pi \mathrm{i}}{- 3 + 1} + \frac {\operatorname{ch} (- \pi \mathrm{i})}{- 3 + 1} \right] \\ & = 2 \pi \mathrm{i} \left(1 + \frac {\cos \pi}{- 2} + \frac {\cos \pi}{- 2}\right) = 2 \pi \mathrm{i} \left(1 + \frac {1}{2} + \frac {1}{2}\right) = 4 \pi \mathrm{i} \end{array}
$$

(6) 因为 $z_{k}=2k\pi i$ ( $k=0,\pm1,\pm2,\cdots$ ) 为被积函数 $\frac{1}{e^{z}-1}$ 的单极点，只有 $z_{-1}=-2\pi i, z_{0}=0, z_{1}=2\pi i$ 落在积分曲线 $C=\{z; |z|=9\}$ 的内部，所以

$$
\oint_ {| z | = 9} \frac {1}{\mathrm{e} ^ {z} - 1} \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = - 1} ^ {1} \operatorname{Res} \left[ \frac {1}{\mathrm{e} ^ {z} - 1}; z _ {k} \right] = 2 \pi \mathrm{i} \sum_ {k = - 1} ^ {1} \frac {1}{\mathrm{e} ^ {z _ {k}}} = 2 \pi \mathrm{i} \cdot 3 = 6 \pi \mathrm{i}
$$

(7) 因为被积函数 $\frac{5z-2}{z(z-1)}$ 的两个单极点 $z_{1}=0, z_{2}=1$ 均在积分曲线 $C=\{z; |z|=r, r>1\}$ 的内部，所以

$$
\begin{array}{r l} \oint_ {| z | = r} \frac {5 z - 2}{z (z - 1)} \mathrm{d} z & = 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {5 z - 2}{z (z - 1)}; 0 \right] + \operatorname{Res} \left[ \frac {5 z - 2}{z (z - 1)}; 1 \right] \right\} \\ & = 2 \pi \mathrm{i} \left[ \frac {- 2}{- 1} + \frac {3}{2 - 1} \right] = 1 0 \pi \mathrm{i} \end{array}
$$

(8) 因为 $z = 0$ 是被积函数在 $\{z; |z| < 1\}$ 内的二级极点，所以

$$
\begin{array}{r l}\oint_ {| z | = 1} \frac {\cos (e ^ {- z})}{z ^ {2}} d z&= 2 \pi i \text { Res } \left[ \frac {\cos (e ^ {- z})}{z ^ {2}}; 0 \right] = 2 \pi i \cdot \lim _ {z \rightarrow 0} \frac {d}{d z} \left[ z ^ {2} \cdot \frac {\cos (e ^ {- z})}{z ^ {2}} \right]\\&= 2 \pi i \lim _ {z \rightarrow 0} [ - \sin (e ^ {- z}) \cdot e ^ {- z} \cdot (- 1) ] = 2 \pi i \sin 1\end{array}
$$

(9) 因为被积函数 $\cot z = \frac{\cos z}{\sin z}$ 的奇点为 $z_{k} = k\pi, (k = 0, \pm 1, \pm 2, \cdots)$ 

且为单极点， $\operatorname{Res}\left(\frac{\cos z}{\sin z};k\pi\right) = \frac{\cos k\pi}{(\sin z)'_{z = k\pi}} = 1$ ，但只有 $z_{k} = k\pi (k = 0,\pm 1,$ $\pm 2)$ 5个单极点落在 $\{z;|z| <   8\}$ 中，所以

$$
\oint_ {| z | = 8} \cot z \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = - 2} ^ {2} \operatorname{Res} [ \cot z; k \pi ] = 2 \pi \mathrm{i} \times 5 = 1 0 \pi \mathrm{i}
$$

4.（1）设函数 $f(z)$ 在简单闭曲线 $C$ 及其内部解析，在 $C$ 上不取零值， $z_0$ 是 $f(z)$ 在 $C$ 的内部唯一的 $m (m \geqslant 1)$ 级零点，试求 $\oint_{C} \frac{zf'(z)}{f(z)} \mathrm{d}z$ 的值.

(2) 如果 $f(z)$ 在简单闭曲线 C 及其内部 D 除 $z_{0}$ 外解析，且在 C 上不取零值 ( $z_{0}$ 不在 C 上)， $z_{0}$ 是 $f(z)$ 的 $m (m \geqslant 1)$ 级极点，试求 $\oint_{C} \frac{zf'(z)}{f(z)} dz$ 的值.

解（1）已知 $f(z)$ 在简单闭曲线 $C$ 及其内部 $D$ 解析，在 $C$ 上不取零值， $z_0$ 是 $f(z)$ 在 $C$ 内部唯一的 $m (m \geqslant 1)$ 级零点.

对于被积函数 $\frac{zf'(z)}{f(z)}, z = z_0$ 是分母 $f(z)$ 的 $m$ 级零点，是分子 $zf'(z)$ 的 $m - 1$ 级零点 $(z_0 \neq 0)$ ；所以当 $z_0 \neq 0$ 时， $z = z_0$ 是 $\frac{zf'(z)}{f(z)}$ 的一级极点（当 $z_0 = 0$ 时，它是 $\frac{zf'(z)}{f(z)}$ 的可去奇点）.

$f(z)$ 在 $z_0$ 的一个邻域 $D = \{z; |z - z_0| < \rho\}$ 中可表示为

$$
f (z) = (z - z _ {0}) ^ {m} \varphi (z)\tag{*}
$$

其中 $\varphi(z)$ 在 $z_0$ 点解析，且 $\varphi(z_0) \neq 0$ 。由于 $f(z)$ 在 $C$ 及其内部解析，又因为 $z_0$ 是 $f(z)$ 在 $D$ 内唯一的零点，所以在 $D$ 内有 $\varphi(z) \neq 0$ ， $\frac{z\varphi'(z)}{\varphi(z)}$ 在 $D$ 内解析。由 (*) 式，得

$$
\frac {z f ^ {\prime} (z)}{f (z)} = z \cdot \frac {m (z - z _ {0}) ^ {m - 1} \varphi (z) + (z - z _ {0}) ^ {m} \varphi^ {\prime} (z)}{(z - z _ {0}) ^ {m} \varphi (z)} = \frac {z m}{z - z _ {0}} + \frac {z \varphi^ {\prime} (z)}{\varphi (z)}
$$

$$
\oint_ {C} \frac {z f ^ {\prime} (z)}{f (z)} \mathrm{d} z = \oint_ {C} \frac {m z}{z - z _ {0}} \mathrm{d} z + \oint_ {C} \frac {z \varphi^ {\prime} (z)}{\varphi (z)} \mathrm{d} z = 2 \pi \mathrm{i} m z _ {0} + 0 = 2 \pi \mathrm{i} m z _ {0}
$$

当 $z_0 = 0$ 时，显然有 $\oint_{C} \frac{zf'(z)}{f(z)} \mathrm{d}z = 0.$ 

(2) 已知 $f(z)$ 在简单闭曲线 $C$ 及其内部除 $z_0$ 外解析，且在 $C$ 上 $f(z)$ 不取零值 $(z_0$ 不在 $C$ 上）， $z_0$ 是 $f(z)$ 的 $m (m \geqslant 1)$ 级极点.

令 $g(z) = \frac{1}{f(z)}$ 。由定理5.3可知， $z_0$ 是 $g(z)$ 在 $C$ 内部的唯一的 $m$ 级零点 $(z_0 \neq 0)$ ，则

$$
\begin{array}{r l} & {\oint_ {C} \frac {z f ^ {\prime} (z)}{f (z)} \mathrm{d} z = \oint_ {C} \frac {z \left(\frac {- g ^ {\prime} (z)}{g ^ {2} (z)}\right)}{\frac {1}{g (z)}} \mathrm{d} z = - \oint_ {C} \frac {z g ^ {\prime} (z)}{g (z)} \mathrm{d} z} \\ & {\qquad = - 2 \pi \mathrm{i} m z _ {0} \quad (\text {由第(1)部分可知})} \end{array}
$$

当 $z_0 = 0$ 时， $\oint_{C}\frac{zf'(z)}{f(z)}\mathrm{d}z = 0.$ 

5. 设 $z_0$ 是函数 $f_1(z)$ 与 $f_2(z)$ 的单极点，证明 $z_0$ 是 $f_1(z) \cdot f_2(z)$ 的二级极点，导出 $f_1(z) \cdot f_2(z)$ 在 $z_0$ 点的留数计算公式.

解 $z_0$ 是函数 $f_{1}(z)$ 与 $f_{2}(z)$ 的单极点，则在 $z_0$ 的某个去心邻域 $\{z; 0 < |z - z_0| < \delta\}$ 中， $f_{1}(z)$ 与 $f_{2}(z)$ 可表示为

$$
f _ {1} (z) = \frac {\varphi_ {1} (z)}{z - z _ {0}}, f _ {2} (z) = \frac {\varphi_ {1} (z)}{z - z _ {0}}
$$

其中 $\varphi_{1}(z)$ 与 $\varphi_{2}(z)$ 在 $z_0$ 点解析，且 $\varphi_{1}(z_{0})\neq 0,\varphi_{2}(z_{0})\neq 0$ ，所以在 $\{z;0< |z - z_0| < \delta \}$ 中， $f_{1}(z)\cdot f_{2}(z)$ 可表示成

$$
f _ {1} (z) \cdot f _ {2} (z) = \frac {\varphi_ {1} (z) \varphi_ {2} (z)}{(z - z _ {0}) ^ {2}}
$$

其中 $\varphi_{1}(z) \cdot \varphi_{2}(z)$ 在 $z_{0}$ 点解析，且 $\varphi_{1}(z_{0}) \cdot \varphi_{2}(z_{0}) \neq 0$ ，所以 $z_{0}$ 是 $f_{1}(z) \cdot f_{2}(z)$ 的二级极点.

由于 $\operatorname{Res}[f_1(z); z_0] = \varphi_1(z_0)$ , $\operatorname{Res}[f_2(z); z_0] = \varphi_2(z_0)$ , 所以

$$
\begin{array}{r l} \mathrm{Res} [ f _ {1} (z) \cdot f _ {2} (z); z _ {0} ] & = \lim _ {z \to z _ {0}} \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - z _ {0}) ^ {2} \cdot \frac {\varphi_ {1} (z) \cdot \varphi_ {2} (z)}{(z - z _ {0}) ^ {2}} \right] \\ & = \varphi_ {1} ^ {\prime} (z _ {0}) \varphi_ {2} (z _ {0}) + \varphi_ {1} (z _ {0}) \varphi_ {2} ^ {\prime} (z _ {0}) \\ & = \varphi_ {1} ^ {\prime} (z _ {0}) \cdot \mathrm{Res} [ f _ {2} (z); z _ {0} ] \\ & + \varphi_ {2} ^ {\prime} (z _ {0}) \cdot \mathrm{Res} [ f _ {1} (z); z _ {0} ] \end{array}
$$

*6. 判定 $z = \infty$ 是下列函数的什么类型奇点，且求出 $\operatorname{Res}[f(z); \infty]$ 的值，设 $f(z)$ 为

(1) $\frac{\mathrm{e}^z}{z^2 - 1}$ ; (2) $\mathrm{e}^{\frac{1}{z - 1}}$ ; (3) $\sin z$ ; 

(4) $\frac{z^3}{1 + z}\mathrm{e}^{\frac{1}{z}};$ (5) $\frac{(z - 1)^3}{z^4}.$ 

解（1）取 $z \to \infty$ 两条不同途径求极限

$$
\lim _ {z = x \rightarrow + \infty} \frac {\mathrm{e} ^ {z}}{z ^ {2} - 1} = \lim _ {x \rightarrow + \infty} \frac {\mathrm{e} ^ {x}}{x ^ {2} - 1} = \lim _ {x \rightarrow + \infty} \frac {\mathrm{e} ^ {x}}{2 x} = \lim _ {x \rightarrow + \infty} \frac {\mathrm{e} ^ {x}}{2} = + \infty ,
$$

$$
\lim _ {z = x \rightarrow - \infty} \frac {\mathrm{e} ^ {z}}{z ^ {2} - 1} = \lim _ {x \rightarrow - \infty} \frac {\mathrm{e} ^ {x}}{x ^ {2} - 1} = 0
$$

所以 $z = \infty$ 是函数 $\frac{\mathrm{e}^z}{z^2 - 1}$ 的本性奇点.

由于函数 $\frac{\mathrm{e}^z}{z^2 - 1}$ 在扩充复平面有三个孤立奇点： $z_{1} = 1$ ， $z_{2} = -1$ （单极点）， $z_{3} = \infty$ ，所以

$$
\operatorname{Res} \left[ \frac {\mathrm{e} ^ {z}}{z ^ {2} - 1}; 1 \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {z}}{z ^ {2} - 1}; - 1 \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {z}}{z ^ {2} - 1}; \infty \right] = 0
$$

$$
\begin{array}{r l} \mathrm{Res} \left[ \frac {\mathrm{e} ^ {z}}{z ^ {2} - 1}; \infty \right] & = - \left\{\mathrm{Res} \left[ \frac {\mathrm{e} ^ {z}}{z ^ {2} - 1}; 1 \right] + \mathrm{Res} \left[ \frac {\mathrm{e} ^ {z}}{z ^ {2} - 1}; - 1 \right] \right\} \\ & = - \left(\frac {\mathrm{e} ^ {1}}{2} + \frac {\mathrm{e} ^ {- 1}}{- 2}\right) = - \mathrm{sh} 1 \end{array}
$$

(2) $\mathrm{e}^{\frac{1}{z - 1}} = \sum_{n=0}^{\infty} \frac{1}{n!} \frac{1}{(z - 1)^n}$ ( $0 < |z - 1| < +\infty$ ), $z = \infty$ 是 $\mathrm{e}^{\frac{1}{z - 1}}$ 的可去

奇点，

$$
\operatorname{Res} \left[ e ^ {\frac {1}{t - 1}}; \infty \right] = - C _ {- 1} = - 1.
$$

(3) $\sin z = z - \frac{1}{3!} z^3 + \cdots + \frac{(-1)^n}{(2n+1)!} z^{2n+1} + \cdots$ ( $|z| < +\infty$ ), 所以 $z = \infty$ 是 $\sin z$ 的本性奇点，

$$
\operatorname{Res} [ \sin z; \infty ] = - C _ {- 1} = 0
$$

$$
\begin{array}{r l} \frac {z ^ {3}}{1 + z} \mathrm{e} ^ {\frac {1}{z}} & = \frac {z ^ {3}}{z \left(1 + \frac {1}{z}\right)} \mathrm{e} ^ {\frac {1}{z}} = z ^ {2} \frac {1}{1 + \frac {1}{z}} \cdot \mathrm{e} ^ {\frac {1}{z}} \\ & = z ^ {2} \left[ 1 - \frac {1}{z} + \frac {1}{z ^ {2}} + \dots + (- 1) ^ {n} \frac {1}{z ^ {n}} + \dots \right] \cdot \\ & \left[ 1 + \frac {1}{1 ! z} + \frac {1}{2 ! z ^ {2}} + \dots + \frac {1}{n ! z ^ {n}} + \dots \right] (1 <   | z | <   + \infty) \end{array} \tag {4}
$$

所以 $z = \infty$ 是函数 $\frac{z^3}{1 + z}\mathrm{e}^{\frac{1}{z}}$ 的二级极点.

上述两级数相乘后，找出 $\frac{1}{z}$ 的系数，

$$
C _ {- 1} = 1 \times \frac {1}{3 !} + (- 1) \times \frac {1}{2 !} + 1 \times \frac {1}{1 !} + (- 1) \times 1 = - \frac {1}{3}
$$

$$
\therefore \mathrm{Res} \Big [ \frac {z ^ {3}}{1 + z} \mathrm{e} ^ {\frac {1}{z}}; \infty \Big ] = - C _ {- 1} = \frac {1}{3}
$$

$$
\begin{array}{r l} (5) \frac {(z - 1) ^ {3}}{z ^ {4}} & = \frac {1}{z ^ {4}} (z ^ {3} - 3 z ^ {2} + 3 z - 1) \\ & = \frac {1}{z} - \frac {3}{z ^ {2}} + \frac {3}{z} - \frac {1}{z ^ {4}} \quad (0 <   | z | <   + \infty) \end{array}
$$

所以 $z = \infty$ 是函数 $\frac{(z - 1)^3}{z^4}$ 的可去奇点，

$$
\mathrm{Res} \left[ \frac {(z - 1) ^ {3}}{z ^ {4}}; \infty \right] = - C _ {- 1} = - 1
$$

7. 计算下列积分：

(1) $\oint_{|z|=3} \frac{(z-1)^3}{z(z+2)^3} dz$ ; (2) $\oint_{|z|=r>1} \frac{z^{2n}}{1+z^n} dz$ ; 

(3) $\oint_{|z|=3} \frac{z^{15}}{(z^2-1)(z^4+3)^3} dz.$ 

解（1）被积函数在扩充复平面上有奇点 $z_{1} = 0, z_{2} = -2, z_{3} = \infty$ ， $\frac{(z - 1)^{3}}{z(z + 2)^{3}}$ 在 $\{z; 2 < |z + 2| < +\infty\}$ 中解析 ( $z = \infty$ 的去心领域)，且

$$
\lim _ {z \rightarrow \infty} \frac {(z - 1) ^ {3}}{z (z + 2) ^ {3}} = \lim _ {z \rightarrow \infty} \frac {\left(1 - \frac {1}{z}\right) ^ {3}}{z \left(1 + \frac {2}{z}\right) ^ {3}} = 0
$$

所以 $z = \infty$ 是 $\frac{(z - 1)^3}{z(z + 2)^3}$ 的可去奇点.

$$
\begin{array}{r l} \because \frac {1}{z} & = \frac {1}{z + 2 - 2} = \frac {1}{(z + 2) \left(1 - \frac {2}{z + 2}\right)} (| z + 2 | > 2) \\ & = \frac {1}{z + 2} \sum_ {n = 0} ^ {\infty} \left(\frac {2}{z + 2}\right) ^ {n} (2 <   | z + 2 | <   + \infty) \end{array}
$$

$$
(z - 1) ^ {3} = [ (z + 2) - 3 ] ^ {3} = (z + 2) ^ {3} - 9 (z + 2) ^ {2} + 2 7 (z + 2) - 2 7
$$

$$
\begin{array}{r l} \therefore \frac {(z - 1) ^ {3}}{z (z + 2) ^ {3}} & = \left[ 1 - \frac {9}{z + 2} + \frac {2 7}{(z + 2) ^ {2}} - \frac {2 7}{(z + 2) ^ {3}} \right] \\ & \cdot \frac {1}{z + 2} \left[ 1 + \frac {2}{z + 2} + \frac {2 ^ {2}}{(z + 2) ^ {2}} + \dots \right] (2 <   | z + 2 | <   + \infty) \end{array}
$$

级数相乘后，找出 $\frac{1}{z + 2}$ 的系数 $C_{-1} = 1$ 

$$
\therefore \mathrm{Res} \Big [ \frac {(z - 1) ^ {3}}{z (z + 2) ^ {3}}; \infty \Big ] = - C _ {- 1} = - 1
$$

$$
\therefore \oint_ {| z | = 3} \frac {(z - 1) ^ {3}}{z (z + 2) ^ {3}} \mathrm{d} z = - 2 \pi \mathrm{iRes} \left[ \frac {(z - 1) ^ {3}}{z (z + 2) ^ {3}}; \infty \right] = 2 \pi \mathrm{i}.
$$

或

$$
\begin{array}{r l} \oint_ {| z | = 3} \frac {(z - 1) ^ {3}}{z (z + 2) ^ {3}} \mathrm{d} z & = 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {(z - 1) ^ {3}}{z (z + 2) ^ {3}}; 0 \right] + \operatorname{Res} \left[ \frac {(z - 1) ^ {3}}{z (z + 2) ^ {3}}; - 2 \right] \right\} \\ & = 2 \pi \mathrm{i} \left\{\left(- \frac {1}{2}\right) ^ {3} + \frac {1}{2 !} \left[ \frac {(z - 1) ^ {3}}{z} \right] _ {z = - 2} ^ {\prime} \right\} \\ & = 2 \pi \mathrm{i} \left[ - \frac {1}{8} + \frac {1}{2} \left(z ^ {2} - 3 z + 3 - \frac {1}{z}\right) _ {z = - 2} ^ {\prime} \right] \\ & = 2 \pi \mathrm{i} \left[ - \frac {1}{8} + \frac {1}{2} \left(2 + \frac {2}{8}\right) \right] = 2 \pi \mathrm{i} \end{array}
$$

(2) 在 $\{z; |z| = r > 1\}$ 内部， $f(z) = \frac{z^{2n}}{1 + z^n}$ 有奇点 $z_k = e^{\frac{2k+1}{n}\pi i}$ $(k = 0, 1, 2, \cdots, n-1)$ ，而 $f(z)$ 在 $\{z; r < |z| < +\infty\}$ 中解析，所以

$$
\oint_ {| z | = r > 1} \frac {z ^ {2 n}}{1 + z ^ {n}} \mathrm{d} z = - 2 \pi \mathrm{iRes} \left[ \frac {z ^ {2 n}}{1 + z ^ {n}}; \infty \right]
$$

在 $\{z; 1 < r < |z| < +\infty\}$ 中，

$$
\begin{array}{r l} \frac {z ^ {2 n}}{1 + z ^ {n}} & = \frac {z ^ {2 n}}{z ^ {n} \left(1 + \frac {1}{z ^ {n}}\right)} = z ^ {n} \cdot \frac {1}{1 + \frac {1}{z ^ {n}}} = z ^ {n} \cdot \sum_ {k = 0} ^ {\infty} (- 1) ^ {k} \frac {1}{(z ^ {n}) ^ {k}} \\ & = z ^ {n} - 1 + \frac {1}{z ^ {n}} - \frac {1}{z ^ {2 n}} + \dots + \frac {(- 1) ^ {k}}{z ^ {n (k - 1)}} + \dots \quad (1 <   | z | <   + \infty) \end{array}
$$

$$
\therefore C _ {- 1} = \left\{ \begin{array}{l l} 1, & n = 1 \\ 0, & n \neq 1 \end{array} \right.
$$

$$
\therefore \operatorname{Res} \left[ \frac {z ^ {2 n}}{1 + z ^ {n}}; \infty \right] = - C _ {- 1} = \left\{ \begin{array}{l l} - 1, & n = 1 \\ 0, & n \neq 1 \end{array} \right.
$$

$$
\therefore \oint_ {| z | = r > 1} \frac {z ^ {2 n}}{1 + z ^ {n}} \mathrm{d} z = - 2 \pi \mathrm{iRes} \left[ \frac {z ^ {2 n}}{1 + z ^ {n}}; \infty \right] = \left\{ \begin{array}{l l} 2 \pi \mathrm{i}, & n = 1 \\ 0, & n \neq 1 \end{array} \right.
$$

(3) 

$$
\begin{array}{r l} \frac {z ^ {1 5}}{(z ^ {2} - 1) (z ^ {4} + 3) ^ {3}} & = \frac {z ^ {1 5}}{z ^ {2} \left(1 - \frac {1}{z ^ {2}}\right) \cdot z ^ {1 2} \left(1 + \frac {3}{z ^ {4}}\right) ^ {3}} \\ & = \frac {z}{\left(1 - \frac {1}{z ^ {2}}\right) \left(1 + \frac {3}{z ^ {4}}\right) ^ {3}} \end{array}
$$

在 $3 < |z| < +\infty$ 中解析.

$$
\begin{array}{r l} & \frac {1}{1 - \frac {1}{z ^ {2}}} = 1 + \frac {1}{z ^ {2}} + \frac {1}{z ^ {4}} + \dots (1 <   | z | <   + \infty) \\ & \because \frac {1}{(1 + u) ^ {3}} = \frac {1}{2} \left(\frac {1}{1 + u}\right) ^ {\prime \prime} = \frac {1}{2} \sum_ {n = 2} ^ {\infty} n (n - 1) (- 1) ^ {n} \cdot u ^ {n - 2} (\mid u \mid <   1) \\ & \therefore \frac {1}{\left(1 + \frac {3}{z ^ {4}}\right) ^ {3}} = \frac {1}{2} \sum_ {n = 2} ^ {\infty} (- 1) ^ {n} n (n - 1) \cdot \left(\frac {3}{z ^ {4}}\right) ^ {n - 2} (\sqrt [ 4 ]{3} <   | z | <   + \infty) \\ & \qquad = \frac {1}{2} \left[ 2 - 3 \cdot 2 \frac {3}{z ^ {4}} + 4 \cdot 3 \left(\frac {3}{z ^ {4}}\right) ^ {2} + \dots \right] \\ & (\sqrt [ 4 ]{3} <   | z | <   + \infty) \end{array}
$$

所以在 $3 < |z| < +\infty$ 中有

$$
\begin{array}{r l} \frac {z ^ {1 5}}{(z ^ {2} - 1) (z ^ {4} + 3) ^ {3}} & = z \left(1 + \frac {1}{z ^ {2}} + \frac {1}{z ^ {4}} + \dots\right) \cdot \frac {1}{2} \cdot \\ & \left[ 2 - 3 \cdot 2 \frac {3}{z ^ {4}} + 4 \cdot 3 \left(\frac {3}{z ^ {4}}\right) ^ {2} + \dots \right] \end{array}
$$

级数相乘后， $\frac{1}{z}$ 的系数 $C_{-1}=1$ .

$$
\begin{array}{l} \therefore \operatorname{Res} \left[ \frac {z ^ {1 5}}{(z ^ {2} - 1) (z ^ {4} + 3) ^ {3}}; \infty \right] = - C _ {- 1} = - 1 \\ \therefore \oint_ {| z | = 3} \frac {z ^ {1 5}}{(z ^ {2} - 1) (z ^ {4} + 3) ^ {3}} \mathrm{d} z = - 2 \pi \mathrm{iRes} \left[ \frac {z ^ {1 5}}{(z ^ {2} - 1) (z ^ {4} + 3) ^ {3}}; \infty \right] = 2 \pi \mathrm{i} \end{array}
$$

8. 计算下列积分：
(1) $\int_{0}^{2\pi}\frac{1}{2-\sin\theta}\mathrm{d}\theta;$ (2) $\int_{0}^{\pi}\frac{1}{2\cos\theta+3}\mathrm{d}\theta;$ (3) $\int_{0}^{2\pi}\frac{1}{1-2\rho\cos\theta+\rho^{2}}\mathrm{d}\theta$ (0<|ρ|<1);
(4) $\int_{0}^{\pi}\frac{1}{1+\sin^{2}\theta}\mathrm{d}\theta;$ (5) $\int_{0}^{\pi}\frac{1}{(a+b\cos\theta)^{2}}\mathrm{d}\theta$ (0<b<a).

解 令 $z = \mathrm{e}^{\mathrm{i}\theta}(0 \leqslant \theta \leqslant 2\pi)$ ,

$$
\sin z = \frac {\mathrm{e} ^ {\mathrm{i} \theta} - \mathrm{e} ^ {- \mathrm{i} \theta}}{2 \mathrm{i}} = \frac {z ^ {2} - 1}{2 \mathrm{i} z}, \cos z = \frac {\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}}{2} - \frac {z ^ {2} + 1}{2 z}
$$

$dz = ie^{i\theta}d\theta,\quad \therefore d\theta = \frac{1}{iz}dz$ （利用(5.17)式）

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {1}{2 - \sin \theta} \mathrm{d} \theta & = \oint_ {| z | = 1} \frac {1}{2 - \frac {z ^ {2} - 1}{2 \mathrm{i} z}} \cdot \frac {1}{\mathrm{i} z} \mathrm{d} z \\ & = 2 \oint_ {| z | = 1} \frac {1}{4 z \mathrm{i} - z ^ {2} + 1} \mathrm{d} z = - 2 \oint_ {| z | = 1} \frac {1}{z ^ {2} - 4 \mathrm{i} z - 1} \mathrm{d} z \end{array} \tag {1}
$$

使 $z^2 - 4\mathrm{i}z - 1 = 0$ 的点 $z_{1,2} = \frac{4\mathrm{i}\pm\sqrt{-16+4}}{2} = (2\pm\sqrt{3})\mathrm{i}$ 为函数 $\frac{1}{z^2 - 4\mathrm{i}z - 1}$ 的两个单极点，其中只有 $z_2 = (2 - \sqrt{3})\mathrm{i} \in \{z; |z| < 1\}$ 内部， $\therefore \operatorname{Res}\left[\frac{1}{z^2 - 4\mathrm{i}z - 1}; (2 - \sqrt{3})\mathrm{i}\right] = \left.\frac{1}{2z - 4\mathrm{i}}\right|_{z = (2 - \sqrt{3})\mathrm{i}} = -\frac{1}{2\sqrt{3}\mathrm{i}}$ 。 $\therefore$ 原积分 $= -2 \cdot 2\pi\mathrm{i}\operatorname{Res}\left[\frac{1}{z^2 - 4\mathrm{i}z - 1}; (2 - \sqrt{3})\mathrm{i}\right] = -4\pi\mathrm{i} \cdot \left(-\frac{1}{2\sqrt{3}\mathrm{i}}\right)$ $= \frac{2}{\sqrt{3}}\pi$ (2) $\because \int_{x}^{2\pi} \frac{1}{2\cos\theta + 3}\mathrm{d}\theta \xlongequal{\text{令 } \theta = 2\pi - u} \int_{\pi}^{0} \frac{1}{2\cos u + 3} (-\mathrm{d}u)$ $= \int_{0}^{\pi} \frac{1}{2\cos\theta + 3}\mathrm{d}\theta$ $\therefore \int_{0}^{\pi} \frac{1}{2\cos\theta + 3}\mathrm{d}\theta = \frac{1}{2}\int_{0}^{2\pi} \frac{1}{2\cos\theta + 3}\mathrm{d}\theta$ 

$$
\begin{array}{l} = \frac {1}{2} \oint_ {| z | = 1} \frac {1}{2 \cdot \frac {z ^ {2} + 1}{2 z} + 3} \cdot \frac {1}{i z} d z \\ = \frac {1}{2 i} \oint_ {| z | = 1} \frac {1}{z ^ {2} + 3 z + 1} d z \end{array}
$$

使 $z^2 + 3z + 1 = 0$ 的点为 $z_{1,2} = \frac{-3 \pm \sqrt{9 - 4}}{2} = \frac{-3 \pm \sqrt{5}}{2}$ , 它们是函数 $\frac{1}{z^2 + 3z + 1}$ 的两个单极点, 其中只有

$z_{1} = \frac{-3 + \sqrt{5}}{2}\in \{z;|z| <   1\}$ 内部

$$
\therefore \operatorname{Res} \left[ \frac {1}{z ^ {2} + 3 z + 1}; \frac {- 3 + \sqrt {5}}{2} \right] = \left. \frac {1}{2 z + 3} \right| _ {z = \frac {- 3 + \sqrt {5}}{2}} = \frac {1}{\sqrt {5}}
$$

∴ 原积分 = $\frac{1}{2i} \cdot 2\pi i \cdot Res\left[\frac{1}{z^{2} + 3z + 1}; \frac{-3 + \sqrt{5}}{2}\right] = \frac{\pi}{\sqrt{5}}$ 

$$
\begin{array}{l} \int_ {0} ^ {2 \pi} \frac {1}{1 - 2 \rho \cos \theta + \rho^ {2}} \mathrm{d} \theta (0 <   | \rho | <   1) \\ = \oint_ {| z | = 1} \frac {1}{1 - 2 \rho \frac {z ^ {2} + 1}{2 z} + \rho^ {2}} \cdot \frac {1}{\mathrm{i} z} \mathrm{d} z = - \frac {1}{\mathrm{i}} \oint_ {| z | = 1} \frac {1}{\rho (z ^ {2} + 1) - (1 + \rho^ {2})} \mathrm{d} z \\ = - \frac {1}{\mathrm{i} \rho} \oint_ {| z | = 1} \frac {1}{z ^ {2} - (\rho + \frac {1}{\rho}) z + 1} \mathrm{d} z = - \frac {1}{\mathrm{i} \rho} \oint_ {| z | = 1} \frac {1}{(z - \rho) (z - \frac {1}{\rho})} \mathrm{d} z \end{array} \tag {3}
$$

被积函数 $\frac{1}{(z - \rho)\left(z - \frac{1}{\rho}\right)}$ 有两个单极点 $z_{1} = \rho, z_{2} = \frac{1}{\rho}$ .

$\because 0<|\rho|<1,\therefore$ 只有单极点 $z_{1}=\rho\in\{z;|z|<1\}$ 

$$
\therefore \operatorname{Res} \left[ \frac {1}{(z - \rho) (z - \frac {1}{\rho})}; \rho \right] = \frac {1}{\rho - \frac {1}{\rho}} = \frac {\rho}{\rho^ {2} - 1}
$$

∴ 原积分 $=-\frac{1}{i\rho}\cdot2\pi i\cdot\mathrm{Res}\left[\frac{1}{(z-\rho)\left(z-\frac{1}{\rho}\right)};\rho\right]=\frac{2\pi}{1-\rho^{2}}$ 

$$
\int_ {0} ^ {\pi} \frac {1}{1 + \sin^ {2} \theta} \mathrm{d} \theta = \int_ {0} ^ {\pi} \frac {1}{1 + \frac {1 - \cos 2 \theta}{2}} \mathrm{d} \theta = \int_ {0} ^ {\pi} \frac {2}{3 - \cos 2 \theta} \mathrm{d} \theta
$$

$$
\begin{array}{r l} & {\frac {(\text {令} 2 \theta = t)}{\int_ {0} ^ {2 \pi} \frac {1}{3 - \cos t} \mathrm{d} t} = \oint_ {| z | = 1} \frac {1}{3 - \frac {z ^ {2} + 1}{2 z}} \cdot \frac {1}{\mathrm{i} z} \mathrm{d} z} \\ & {\qquad = - \frac {2}{\mathrm{i}} \oint_ {| z | = 1} \frac {1}{z ^ {2} - 6 z + 1} \mathrm{d} z} \end{array}
$$

使 $z^2 - 6z + 1 = 0$ 的点为 $z_{1,2} = \frac{6 \pm \sqrt{36 - 4}}{2} = 3 \pm 2\sqrt{2}$ , 它们是被积函数 $\frac{1}{z^2 - 6z + 1}$ 的两个单极点, 其中只有

$$
z _ {2} = 3 - 2 \sqrt {3} \in \{z; | z | <   1 \} \text {   内部   }
$$

$$
\therefore \operatorname{Res} \left[ \frac {1}{z ^ {2} - 6 z + 1}; 3 - 2 \sqrt {2} \right] = \frac {1}{2 z - 6} \Big | _ {z = 3 - 2 \sqrt {2}} = - \frac {1}{4 \sqrt {2}}
$$

∴ 原积分 $= -\frac{2}{i} \cdot 2\pi i \cdot \operatorname{Res}\left[\frac{1}{z^{2}-6z+1}; 3-2\sqrt{2}\right] = \frac{\pi}{\sqrt{2}}$ 

$$
\begin{array}{r l} \int_ {0} ^ {\pi} \frac {1}{(a + b \cos \theta) ^ {2}} \mathrm{d} \theta & = \frac {1}{2} \int_ {0} ^ {2 \pi} \frac {1}{(a + b \cos \theta) ^ {2}} \mathrm{d} \theta \\ & = \frac {1}{2} \oint_ {| z | = 1} \frac {1}{\left(a + b \frac {z ^ {2} + 1}{2 z}\right) ^ {2}} \cdot \frac {1}{\mathrm{i} z} \mathrm{d} z \\ & = \frac {1}{2} \cdot \frac {4}{\mathrm{i}} \oint_ {| z | = 1} \frac {z}{[ 2 a z + b (z ^ {2} + 1) ] ^ {2}} \mathrm{d} z \\ & = \frac {2}{b ^ {2} \mathrm{i}} \oint_ {| z | = 1} \frac {1}{\left(z ^ {2} + \frac {2 a}{b} z + 1\right) ^ {2}} \mathrm{d} z \end{array} \tag {5}
$$

使 $z^2 + \frac{2a}{b} z + 1 = 0$ 的点为 $z_{1,2} = \frac{-a \pm \sqrt{a^2 - b^2}}{b}$ ，且为函数 $\frac{1}{\left(z^2 + \frac{2a}{b} z + 1\right)^2}$ 的两个二级极点.

$$
\begin{array}{r l} \because & \left| \frac {- a + \sqrt {a ^ {2} - b ^ {2}}}{b} \right| = \left| \frac {(\sqrt {a ^ {2} - b ^ {2}}) ^ {2} - a ^ {2}}{b (\sqrt {a ^ {2} - b ^ {2}} + a)} \right| \\ & = \left| \frac {- b}{\sqrt {a ^ {2} - b ^ {2}} + a} \right| <   1 (0 <   b <   a) \end{array}
$$

而

$$
\left| \frac {- a - \sqrt {a ^ {2} - b ^ {2}}}{b} \right| = \frac {a + \sqrt {a ^ {2} - b ^ {2}}}{b} > 1
$$

∴ 只有 $z_{1}=\frac{-a+\sqrt{a^{2}-b^{2}}}{b}\in\{z;|z|<1\},z_{2}=\frac{-a-\sqrt{a^{2}-b^{2}}}{b}$ 不

在 $\{z; |z| < 1\}$ 内部，舍去.

$$
\begin{array}{r l}\therefore \text {原积分}&= \frac {2}{b ^ {2} \mathrm{i}} \cdot 2 \pi \mathrm{iRes} \left[ \frac {1}{\left(z ^ {2} + \frac {2 a}{b} z + 1\right) ^ {2}}; z _ {1} \right]\\&= \frac {4 \pi}{b ^ {2}} \mathrm{Res} \left[ \frac {1}{(z - z _ {1}) ^ {2} (z - z _ {2}) ^ {2}}; z _ {1} \right]\\&= \frac {4 \pi}{b ^ {2}} \lim _ {z \rightarrow z _ {1}} \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - z _ {1}) ^ {2} \cdot \frac {1}{(z - z _ {1}) ^ {2} (z - z _ {2}) ^ {2}} \right]\\&= \frac {4 \pi}{b ^ {2}} \cdot \frac {- (z + z _ {2})}{(z - z _ {2}) ^ {3}} \Bigg | _ {z = z _ {1}} = \frac {4 \pi}{b ^ {2}} \frac {\frac {2 a}{b}}{\left(\frac {2 \sqrt {a ^ {2} - b ^ {2}}}{b}\right) ^ {3}}\\&= \frac {\pi a}{(a ^ {2} - b ^ {2}) ^ {3 / 2}}\end{array}
$$

9. 证明 $\int_{0}^{\pi}\sin^{2n}\theta \mathrm{d}\theta = \frac{\pi(2n)!}{(2^n\cdot n!)^2}.$ 

证

$$
\begin{array}{r l} & {\int_ {0} ^ {\pi} \sin^ {2 n} \theta \mathrm{d} \theta = \int_ {0} ^ {\pi} (\sin^ {2} \theta) ^ {n} \mathrm{d} \theta = \int_ {0} ^ {\pi} \left(\frac {1 - \cos 2 \theta}{2}\right) ^ {n} \mathrm{d} \theta} \\ & {\qquad = \frac {1}{2 ^ {n}} \int_ {0} ^ {\pi} (1 - \cos 2 \theta) ^ {n} \mathrm{d} \theta \quad (\text {令} t = 2 \theta)} \\ & {\qquad = \frac {1}{2 ^ {n + 1}} \int_ {0} ^ {2 \pi} (1 - \cos t) ^ {n} \mathrm{d} t} \\ & {\qquad = \frac {1}{2 ^ {n + 1}} \oint_ {| z | = 1} \left(1 - \frac {z ^ {2} + 1}{2 z}\right) ^ {n} \cdot \frac {1}{\mathrm{i} z} \mathrm{d} z} \\ & {\qquad = \frac {(- 1) ^ {n}}{2 ^ {2 n + 1} \mathrm{i}} \cdot \oint_ {| z | = 1} \frac {(z ^ {2} - 2 z + 1) ^ {n}}{z ^ {n + 1}} \mathrm{d} z} \\ & {\qquad = \frac {(- 1) ^ {n}}{2 ^ {2 n + 1} \mathrm{i}} \cdot \oint_ {| z | = 1} \frac {(z - 1) ^ {2 n}}{z ^ {n + 1}} \mathrm{d} z} \\ & {\qquad = \frac {(- 1) ^ {n}}{2 ^ {2 n + 1} \cdot \mathrm{i}} 2 \pi \mathrm{i} \cdot \operatorname{Res} \left[ \frac {(z - 1) ^ {2 n}}{z ^ {n + 1}}; 0 \right]} \end{array}
$$

$$
\begin{array}{r l} & = \frac {\pi (- 1) ^ {n}}{2 ^ {2 n}} \cdot \frac {1}{n !} [ (z - 1) ^ {2 n} ] _ {z = 0} ^ {(n)} \\ & = \frac {(- 1) ^ {n} \pi}{2 ^ {2 n} \cdot n !} \cdot 2 n (2 n - 1) \dots (2 n - n + 1) \cdot (- 1) ^ {n} \\ & = \frac {\pi}{2 ^ {2 n} \cdot n !} \frac {(2 n) !}{n !} = \frac {\pi (2 n) !}{(2 ^ {n} \cdot n !) ^ {2}} \end{array}
$$

10. 计算下列积分：
(1) $\int_{0}^{\infty}\frac{1}{x^{6}+1}dx;$ (2) $\int_{0}^{\infty}\frac{x^{2}}{(x^{2}+a^{2})^{2}}dx\quad(a>0);$ (3) $\int_{0}^{\infty}\frac{x^{2}}{(x^{2}+9)(x^{2}+4)}dx;$ (4) $\int_{-\infty}^{+\infty}\frac{1}{(x^{2}+1)^{n-1}}dx$ (n为自然数).

## 解 利用公式(5.19).

(1) $f(z) = \frac{1}{z^6 + 1}$ , 分子是零次多项式, 分母为 6 次多项式. 分母比分子多项式次数高 6 次, 函数在上半平面内有 3 个单极点:

$z_{k} = \mathrm{e}^{\frac{2k + 1}{6}\pi i}$ （ $k = 0,1,2)$ （即 $z_0 = \mathrm{e}^{\frac{\pi}{6}\mathrm{i}},z_1 = \mathrm{e}^{\frac{\pi}{2}\mathrm{i}},z_2 = \mathrm{e}^{\frac{5}{6}\pi i})$ 

积分 $\int_0^\infty \frac{1}{x^6 + 1}\mathrm{d}x = \frac{1}{2}\int_{-\infty}^{+\infty}\frac{1}{x^6 + 1}\mathrm{d}x$ $= \frac{1}{2}\cdot 2\pi \mathrm{i}\sum_{k = 0}^{2}\operatorname {Res}\Bigl [\frac{1}{z^6 + 1};z_k\bigr ]$ $= \pi \mathrm{i}\sum_{k = 0}^{2}\frac{1}{6\cdot z_k^5} = \pi \mathrm{i}\sum_{k = 0}^{2}\frac{z_k}{6\cdot z_k^6}$ $= -\frac{\pi\mathrm{i}}{6} (z_0 + z_1 + z_2)$ $= -\frac{\pi\mathrm{i}}{6} [\mathrm{e}^{\frac{\pi}{6}\mathrm{i}} + \mathrm{e}^{\frac{\pi}{2}\mathrm{i}} + \mathrm{e}^{\frac{5}{6}\pi \mathrm{i}}]$ $= -\frac{\pi\mathrm{i}}{6}\Bigl [\frac{1}{2} (\sqrt{3} +\mathrm{i}) + \mathrm{i} + \frac{1}{2} (-\sqrt{3} +\mathrm{i})\Bigr ] = \frac{\pi}{3}$ 

(2) 设 $f(z)=\frac{z^{2}}{(z^{2}+a^{2})^{2}}$ (a>0)，分母多项式次数比分子多项式次数高二次. $f(z)$ 在实轴上无奇点，在上半平面内有一个二级极点 $z_{0}=ai$ (a>0).

$$
\int_ {0} ^ {\infty} \frac {x ^ {2}}{(x ^ {2} + a ^ {2}) ^ {2}} \mathrm{d} x = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x ^ {2}}{(x ^ {2} + a ^ {2}) ^ {2}} \mathrm{d} x
$$

$$
\begin{array}{l}= \frac {1}{2} \cdot 2 \pi \mathrm{iRes} \left[ \frac {z ^ {2}}{(z ^ {2} + a ^ {2}) ^ {2}}; a \mathrm{i} \right]\\= \pi \mathrm{i} \lim _ {z \rightarrow a \mathrm{i}} \cdot \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - a \mathrm{i}) ^ {2} \cdot \frac {z ^ {2}}{(z ^ {2} + a ^ {2}) ^ {2}} \right]\\= \pi \mathrm{i} \lim _ {z \rightarrow a \mathrm{i}} \cdot \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {z ^ {2}}{(z + a \mathrm{i}) ^ {2}} \right]\\= \pi \mathrm{i} \lim _ {z \rightarrow a \mathrm{i}} \cdot \frac {2 z a \mathrm{i}}{(z + a \mathrm{i}) ^ {3}} = \frac {\pi}{4 a}\end{array}
$$

(3) 设 $f(z)=\frac{z^{2}}{(z^{2}+9)(z^{2}+4)}$ ，分母多项式次数比分子多项式次数高二次； $f(z)$ 在实轴上无奇点，在上半平面有两个单极点 $z_{1}=3i, z_{2}=2i$ .

$$
\begin{array}{r l} \int_ {0} ^ {\infty} \frac {x ^ {2}}{(x ^ {2} + 9) (x ^ {2} + 4)} \mathrm{d} x & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x ^ {2}}{(x ^ {2} + 9) (x ^ {2} + 4)} \mathrm{d} x \\ & = \frac {1}{2} \cdot 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {z ^ {2}}{(z ^ {2} + 9) (z ^ {2} + 4)}; 3 \mathrm{i} \right] + \operatorname{Res} \left[ \frac {z ^ {2}}{(z ^ {2} + 9) (z ^ {2} + 4)}; 2 \mathrm{i} \right] \right\} \\ & = \pi \mathrm{i} \left[ \frac {z ^ {2}}{(z + 3 \mathrm{i}) (z ^ {2} + 4)} \Big | _ {z = 3 \mathrm{i}} + \frac {z ^ {2}}{(z ^ {2} + 9) (z + 2 \mathrm{i})} \Big | _ {z = 2 \mathrm{i}} \right] \\ & = \pi \mathrm{i} \left[ \frac {- 9}{6 \mathrm{i} \cdot (- 5)} + \frac {- 4}{5 \cdot 4 \mathrm{i}} \right] = \frac {\pi}{1 0} \end{array}
$$

(4) 设 $f(z)=\frac{1}{(z^{2}+1)^{n+1}}$ (n 为自然数)，分母多项式次数至少高于分子多项式 4 次 ( $n \geqslant 1$ )，它在上半平面有一个 $(n+1)$ 级的极点 $z_{0}=i$ .

$$
\begin{array}{r l}\int_ {- \infty} ^ {+ \infty} \frac {1}{(x ^ {2} + 1) ^ {n + 1}} \mathrm{d} x&= 2 \pi \mathrm{iRes} \left[ \frac {1}{(z ^ {2} + 1) ^ {n + 1}}; \mathrm{i} \right]\\&= 2 \pi \mathrm{i} \cdot \frac {1}{n !} \lim _ {z \rightarrow i} \frac {\mathrm{d} ^ {n}}{\mathrm{d} z ^ {n}} \left[ (z - \mathrm{i}) ^ {n + 1} \cdot \frac {1}{(z ^ {2} + 1) ^ {n + 1}} \right]\\&= \frac {2 \pi \mathrm{i}}{n !} \lim _ {z \rightarrow i} \frac {\mathrm{d} ^ {n}}{\mathrm{d} z ^ {n}} \left[ \frac {1}{(z + \mathrm{i}) ^ {n + 1}} \right]\\&= \frac {2 \pi \mathrm{i}}{n !} (- 1) ^ {n} (n + 1) (n + 2) \dots (n + n) \cdot (z + \mathrm{i}) ^ {- (2 n + 1)} \Bigg | _ {z = i}.\end{array}
$$

$$
= \frac {2 \pi \mathrm{i}}{n !} \cdot \frac {(- 1) ^ {n} \cdot (2 n) !}{n !} \frac {1}{(2 \mathrm{i}) ^ {2 n + 1}} = \frac {(2 n) !}{(n !) ^ {2} \cdot 2 ^ {2 n}} \pi
$$

11. 计算下列积分：

(1) $\int_{0}^{\infty} \frac{x \sin x}{1 + x^{2}} \mathrm{d}x$ ; (2) $\int_{-\infty}^{+\infty} \frac{x^{3} \sin x}{(x^{2} + 1)^{2}} \mathrm{d}x$ ; 

(3) $\int_{-\infty}^{+\infty}\frac{\cos bx}{x^2 + a^2}\mathrm{d}x\quad (a > 0,b > 0);$ 

(4) $\int_{0}^{\infty}\frac{\cos x}{(x^{2} + a^{2})(x^{2} + b^{2})}\mathrm{d}x$ （ $a > 0,b > 0,a\neq b)$ 

(5) $\int_{0}^{\infty} \frac{\cos ax}{(x^{2} + b^{2})^{2}} \mathrm{d}x (a > 0, b > 0)$ ; 

(6) $\int_{-\infty}^{+\infty}\frac{\sin tx}{(x - a)^2 + b^2}\mathrm{d}x\quad (b > 0,t > 0).$ 

解 利用公式(5.21)，(5.22)与(5.23)，设

(1) $f(z) = \frac{z}{1 + z^2}$ , 分母多项式次数比分子多项式次数高一次, 所以 $z = i$ 是函数在上半平面内唯一的一个单极点.

$$
\int_ {0} ^ {\infty} \frac {x \sin x}{1 + x ^ {2}} \mathrm{d} x = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x \sin x}{1 + x ^ {2}} \mathrm{d} x = \frac {1}{2} \cdot \operatorname{Im} \left[ \int_ {- \infty} ^ {+ \infty} \frac {x \mathrm{e} ^ {\mathrm{i} x}}{1 + x ^ {2}} \mathrm{d} x \right]
$$

而

$$
\int_ {- \infty} ^ {+ \infty} \frac {x e ^ {i x}}{1 + x ^ {2}} d x = 2 \pi i \operatorname{Res} \left[ \frac {z e ^ {i z}}{1 + z ^ {2}}; i \right] = 2 \pi i \frac {i \cdot e ^ {- 1}}{2 i} = \pi i \cdot e ^ {- 1}
$$

∴ 原积分 $\int_{0}^{\infty}\frac{x\sin x}{1+x^{2}}dx=\frac{1}{2}\cdot\mathrm{Im}[\pi\mathrm{ie}^{-1}]=\frac{\pi}{2e}$ 

(2) $f(z) = \frac{z^3}{(z^2 + 1)^2}$ , 分母多项式次数比分子多项式次数高一次, $z = i$ 是函数在上半平面内唯一的一个二级极点.

而

$$
\begin{array}{r l} & \int_ {- \infty} ^ {+ \infty} \frac {x ^ {3} \sin x}{(x ^ {2} + 1) ^ {2}} \mathrm{d} x = \operatorname{Im} \left[ \int_ {- \infty} ^ {+ \infty} \frac {x ^ {3} \mathrm{e} ^ {\mathrm{i} x}}{(x ^ {2} + 1) ^ {2}} \mathrm{d} x \right] = \operatorname{Im} [ I ] \\ & I = \int_ {- \infty} ^ {+ \infty} \frac {x ^ {3} \mathrm{e} ^ {\mathrm{i} x}}{(x ^ {2} + 1) ^ {2}} \mathrm{d} x = 2 \pi \mathrm{iRes} \left[ \frac {z ^ {3} \mathrm{e} ^ {\mathrm{i} z}}{(z ^ {2} + 1) ^ {2}}; \mathrm{i} \right] \\ & = 2 \pi \mathrm{i} \left[ \frac {z ^ {3} \mathrm{e} ^ {\mathrm{i} z}}{(z + \mathrm{i}) ^ {2}} \right] _ {z = \mathrm{i}} = 2 \pi \mathrm{i} \left. \frac {[ (z + \mathrm{i}) (3 z ^ {2} + z ^ {3} \mathrm{i}) - 2 z ^ {3} ] \mathrm{e} ^ {\mathrm{i} z}}{(z + \mathrm{i}) ^ {3}} \right| _ {z = \mathrm{i}} \\ & = 2 \pi \mathrm{i} \cdot \frac {1}{4 e} = \frac {\pi \mathrm{i}}{2 e} \end{array}
$$

∴ 原积分 $\int_{-\infty}^{+\infty}\frac{x^{3}\sin x}{(x^{2}+1)^{2}}\mathrm{d}x=\mathrm{Im}\left[\frac{\pi i}{2e}\right]=\frac{\pi}{2e}$ 

(3) $f(z) = \frac{1}{z^2 + a^2} (a > 0)$ , 分母多项式次数比分子多项式次数高二次, $z = ai (a > 0)$ 是函数在上半平面内的唯一单极点.

$$
I = \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} b x}}{x ^ {2} + a ^ {2}} \mathrm{d} x = 2 \pi \mathrm{iRes} \left[ \frac {\mathrm{e} ^ {\mathrm{i} b z}}{z ^ {2} + a ^ {2}}; a \mathrm{i} \right] = 2 \pi \mathrm{i} \frac {\mathrm{e} ^ {\mathrm{i} b (a \mathrm{i})}}{2 a \mathrm{i}} = \frac {\pi}{a} \mathrm{e} ^ {- a b}
$$

∴ 原积分 $\int_{-\infty}^{+\infty}\frac{\cos bx}{x^{2}+a^{2}}dx=\operatorname{Re}[I]=\frac{\pi}{a}e^{-ab}$ 

(4) $f(z) = \frac{1}{(z^2 + a^2)(z^2 + b^2)}$ （ $a > 0, b > 0, a \neq 0$ ）的分母多项式次

数比分子多项式次数高4次， $z_{1} = ai$ 和 $z_{2} = bi$ 是函数在上半平面内的二个单极点.

$$
\begin{array}{r l} I & = \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} x}}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x \\ & = 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \frac {\mathrm{e} ^ {\mathrm{i} z}}{(z ^ {2} + a ^ {2}) (z ^ {2} + b ^ {2})};   a \mathrm{i} \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {\mathrm{i} z}}{(z ^ {2} + a ^ {2}) (z ^ {2} + b ^ {2})};   b \mathrm{i} \right] \right\} \\ & = 2 \pi \mathrm{i} \left[ \frac {\mathrm{e} ^ {- a}}{2 a \mathrm{i} (b ^ {2} - a ^ {2})} + \frac {\mathrm{e} ^ {- b}}{(a ^ {2} - b ^ {2}) 2 b \mathrm{i}} \right] = \frac {\pi (a \mathrm{e} ^ {- b} - b \mathrm{e} ^ {- a})}{a b (a ^ {2} - b ^ {2})} \\ & \therefore \text {原积分} \int_ {0} ^ {\infty} \frac {\cos x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {\cos x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x \\ & = \frac {1}{2} \operatorname{Re} \left[ \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} x}}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x \right] \\ & = \frac {1}{2} \operatorname{Re} \left[ \frac {\pi (a \mathrm{e} ^ {- b} - b \mathrm{e} ^ {- a})}{a b (a ^ {2} - b ^ {2})} \right] \\ & = \frac {\pi (a \mathrm{e} ^ {- b} - b \mathrm{e} ^ {- a})}{2 a b (a ^ {2} - b ^ {2})} \end{array}
$$

(5) $f(z) = \frac{1}{(z^2 + b^2)^2} (b > 0)$ , 分母多项式次数比分子多项式次数高 4 次, $z = bi$ 是函数在上半平面内唯一的一个二级极点.

$$
\begin{array}{r l}I&= \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} a x}}{(x ^ {2} + b ^ {2}) ^ {2}} \mathrm{d} x \quad (a > 0, b > 0)\\&= 2 \pi \mathrm{iRes} \left[ \frac {\mathrm{e} ^ {\mathrm{i} a z}}{(z ^ {2} + b ^ {2}) ^ {2}}; b \mathrm{i} \right] = 2 \pi \mathrm{i} \lim _ {z \rightarrow b \mathrm{i}} \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {\mathrm{e} ^ {\mathrm{i} a z}}{(z + b \mathrm{i}) ^ {2}} \right]\end{array}
$$

$$
\begin{array}{l}= 2 \pi \mathrm{i} \lim _ {z \rightarrow b i} \left[ \frac {a \mathrm{i} (z + b \mathrm{i}) - 2}{(z + b \mathrm{i}) ^ {3}} \mathrm{e} ^ {\mathrm{i} z z} \right] = 2 \pi \mathrm{i} \cdot \frac {- 2 a b - 2}{- 8 b ^ {3} \mathrm{i}} \mathrm{e} ^ {- a b}\\= \frac {(a b + 1) \pi}{2 b ^ {3}} \mathrm{e} ^ {- a b}\end{array}
$$

$$
\therefore
$$

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {\cos a x}{(x ^ {2} + b ^ {2}) ^ {2}} \mathrm{d} x & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {\cos a x}{(x ^ {2} + b ^ {2}) ^ {2}} \mathrm{d} x \\ & = \frac {1}{2} \operatorname{Re} \left[ \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} a x}}{(x ^ {2} + b ^ {2}) ^ {2}} \mathrm{d} x \right] \\ & = \frac {(a b + 1) \pi}{4 b ^ {3}} \mathrm{e} ^ {- a b} \end{array}
$$

(6) $f(z) = \frac{1}{(z - a)^2 + b^2}$ ( $b > 0$ ), 分母多项式次数比分子多项式次数高 2 次, $z = a + bi$ 是函数在上半平面内唯一的一个单极点.

$$
\begin{array}{r l} I & = \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} t x}}{(x - a) ^ {2} + b ^ {2}} \mathrm{d} x \\ & = 2 \pi \mathrm{iRes} \left[ \frac {\mathrm{e} ^ {\mathrm{i} t z}}{(z - a) ^ {2} + b ^ {2}}; a + b \mathrm{i} \right] \\ & = 2 \pi \mathrm{i} \cdot \frac {\mathrm{e} ^ {\mathrm{i} t z}}{2 (z - a)} \Bigg | _ {z = a + b \mathrm{i}} = 2 \pi \mathrm{i} \frac {\mathrm{e} ^ {- i b + a t \mathrm{i}}}{2 b \mathrm{i}} \\ & = \frac {\pi}{b} \mathrm{e} ^ {- i b} [ \cos a t + \mathrm{i} \sin a t ] \end{array}
$$

$$
\begin{array}{r l} \therefore \text {原积分} & \int_ {- \infty} ^ {+ \infty} \frac {\sin t x}{(x - a) ^ {2} + b ^ {2}} \mathrm{d} x = \operatorname{Im} \Big [ \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} t x}}{(x - a) ^ {2} + b ^ {2}} \mathrm{d} x \Big ] \\ & = \frac {\pi}{b} \mathrm{e} ^ {- i b} \cdot \sin a t \end{array}
$$

## 第六章 保角映射

## 【基本要求】

（1）理解保角映射的概念(两曲线之间的夹角保持方向与大小的不变性).了解保角映射的几个一般性定理：黎曼映照定理(保角映射的存在性与唯一性定理)、边界对应原理等．理论证明不作要求，只要求在讨论具体的保角映射中能够运用它们.

(2) 了解几个最基本的初等函数的保角映射. 如整线性映射、倒数映射、指数映射、幂函数映射等, 从而了解一些简单的初等函数的映射关系.

(3) 了解分式线性映射的一般表达式及唯一确定一个分式线性映射的条件, 着重掌握两个重要的分式线性映射:

① 将上半平面(或角域或带域)映射成单位圆内部的分式线性映射；

② 将单位圆内部映射为单位圆内部的分式线性映射.

(4) 会将简单的映射进行分解, 能够指出该映射将已知的区域映射成什么区域; 会将基本初等函数与分式线性函数进行复合, 寻求两个已知区域之间 (简单区域) 的保角映射.

## 【基本概念】

## 1. 保角映射的概念及几个一般性定理

设函数 $w = f(z)$ 在区域 $D$ 上解析， $z_0 \in D$ 。如果 $f'(z_0) \neq 0$ ，那么 $f(z)$ 可表示为

$$
f (z) = f \left(z _ {0}\right) + f ^ {\prime} \left(z _ {0}\right) \left(z - z _ {0}\right) + a (z) \left(z - z _ {0}\right)\tag{6.1}
$$

其中 $\lim_{z\to z_0}\alpha (z) = 0.$ 

设线性函数

$$
S (z) = A + B \left(z - z _ {0}\right) (= B z + A - B z _ {0}).\tag{6.2}
$$

其中 $A = f(z_0)$ ， $B = f'(z_0)$ .显然，当 $\pmb{z}$ 充分接近 $z_{0}$ 时，映射 $\omega =$ $f(z)$ 与线性映射 $S(z)$ 就非常接近.

我们将从本章的第2部分中得知，线性映射 $S(z) = A + B(z - z_0)$ 是一个复合映射，它是由一个辐角为 $\alpha = \operatorname{Arg}(B)$ 的旋转映射与因子 $|B|$ 的伸缩映射及向量 $A - Bz_0$ 的平移映射复合而成.

定义6.1 如果一个映射 $w = f(z)$ 在 $z_0$ 处保持两有向曲线之间的角度、方向不变以及保持其伸缩率不变，则称 $w = f(z)$ 在 $z_0$ 点是保角的；如果 $w = f(z)$ 在区域 $D$ 内处处保角，则称 $w = f(z)$ 为 $D$ 内的保角映射.

定理6.1 设函数 $w = f(z)$ 在区域 $D$ 内解析， $z_0 \in D$ . 如果 $f'(z_0) \neq 0$ ，则 $f(z)$ 在 $z_0$ 点是保角的.

证 设 $C: z(t) = x(t) + \mathrm{i}y(t) (t_1 \leqslant t \leqslant t_2)$ 是过 $z_0 = z(t_0)(t_1 \leqslant t_0 \leqslant t_2)$ 的一条光滑曲线，曲线 $C$ 在 $z_0$ 处的切向量为 $T$ ，即

$$
T = z ^ {\prime} (t _ {0}) \quad (t _ {1} \leqslant t _ {0} \leqslant t _ {2})\tag{6.3}
$$

$T$ 与 $x$ 轴正向夹角为

$$
\beta = \operatorname{Arg} z ^ {\prime} (t _ {0})\tag{6.4}
$$

在映射 $w = f(z)$ 下，曲线 C 的象曲线为

$$
\begin{array}{r l} K: w = w (t) = f [ z (t) ] & \\ = u [ x (t), y (t) ] + \mathrm{i} v [ x (t), y (t) ] & (t _ {1} \leqslant t \leqslant t _ {2}) \end{array}
$$

$K$ 过 $z_0$ 的象点为 $w_0 = w[z(t_0)]$ . 由链法则, 象曲线 $K$ 在点 $w_0$ 的切向量

$$
T ^ {*} = \frac {\mathrm{d} w [ z (t) ]}{\mathrm{d} t} \Big | _ {t = t _ {0}} = f ^ {\prime} (z _ {0}) z ^ {\prime} (t _ {0})\tag{6.5}
$$

$T^{*}$ 在 $\omega$ 平面上与 $u$ 轴正向的夹角为

$$
\gamma = \operatorname{Arg} \left[ f ^ {\prime} (z _ {0}) \right] + \operatorname{Arg} z ^ {\prime} (t _ {0}) = \alpha + \beta\tag{6.6}
$$

其中

$$
\alpha = \operatorname{Arg} \left[ f ^ {\prime} (z _ {0}) \right]\tag{6.7}
$$

因此，在 $z_0$ 点的曲线 $C$ 的切线经过映射 $\omega = f(z)$ 后，象曲线 $K$ 在 $\omega_0$ 点的切线旋转了角度 $\alpha = \operatorname{Arg}[f'(z_0)]$ （见图6-1）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/55276762cbeb7a2cc687f37aad6d6e486d2ccf7143edeebf33794e46bab036fa.jpg)



图6-1 过 $z_0$ 点曲线 $C$ 的切向量 $T$ 与过 $w_0$ 点曲线 $K$ 的切向量 $T^{*}$ , $f'(z_0) \neq 0$


设 $C_1$ 与 $C_2$ 是过 $z_0$ 点的光滑曲线 $(C_1, C_2 \subset D)$ , $C_1$ 与 $C_2$ 在 $z_0$ 点的切向量分别为 $T_1$ 与 $T_2$ ; 再设 $\beta_1$ 和 $\beta_2$ 分别表示 $T_1$ 和 $T_2$ 与 $x$ 轴正向的夹角, 即 $\beta_1 = \operatorname{Arg} z_1'(t_0)$ , $\beta_2 = \operatorname{Arg} z_2'(t_0)$ , [其中 $z_1(t)$ 与 $z_2(t)$ 分别为 $C_1$ 与 $C_2$ 的参数表示式]; 又设 $w_0 = f(z_0)$ , 曲线 $C_1$ 与 $C_2$ 在映射 $w = f(z)$ 下的象曲线为 $K_1$ 与 $K_2$ , 它们在 $w_0$ 点处的切向量分别为 $T_1^*$ 与 $T_2^*$ . $T_1^*$ 与 $T_2^*$ 与 $u$ 轴正向夹角分别为 $\gamma_1$ 与 $\gamma_2$ , 利用等式(6.6)有

$$
\gamma_ {1} = \alpha + \beta_ {1} \text {与} \gamma_ {2} = \alpha + \beta_ {2}\tag{6.8}
$$

其中 $\alpha = \mathrm{Arg}f'(z_0)$ 。显然，(6.8)式也可写为

$$
\gamma_ {2} - \gamma_ {1} = \beta_ {2} - \beta_ {1}\tag{6.9}
$$

这说明象曲线 $K_{1}$ 与 $K_{2}$ （自 $K_{1}$ 至 $K_{2}$ )的夹角 $\gamma_{2} - \gamma_{1}$ ，其大小、方向与曲线 $C_1$ 和 $C_2$ （自 $C_1$ 至 $C_2$ ）的夹角保持不变，因此映射 $w = f(z)$ 在 $z_0$ 点是保角的（见图6-2）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/7e39f0c72d2daefb6a28fc317432c581e09f8f0f2df64ae0504da262d18865a1.jpg)



图6-2 $f^{\prime}(z_0)\neq 0$ 时，解析函数 $w = f(z)$ 在 $z_{0}$ 点是保角的， $\gamma_{2} - \gamma_{1} = \beta_{2} - \beta_{1}$


设 $w = f(z)$ 是区域 $D$ 内不恒为常数的解析函数（即在 $D$ 内 $f'(z) \neq 0$ ），如果对于某个点 $z_0 \in D$ ，有 $f'(z_0) = 0$ ，则称 $z = z_0$ 是 $f(z)$ 的临界点，此时 $f(z)$ 在 $z = z_0$ 点是不保角的。我们常常可以利用这些点的不保角性进行角形区域的放大与缩小。

下面初步讨论解析函数在临界点处的映射状况.

定理 6.2 设 $w = f(z)$ 在 $z_{0}$ 点解析，如果 $f'(z_{0}) = 0$ ， $f''(z_{0}) = 0, \cdots, f^{(k-1)}(z_{0}) = 0$ ，而 $f^{(k)}(z_{0}) \neq 0$ （k 为整数，且 $k \geqslant 2$ ），则映射 $w = f(z)$ 把过 $z_{0}$ 点的两曲线间的夹角放大 k 倍.

证 因为 $w = f(z)$ 在 $z_0$ 点解析, 则在 $z_0$ 点的一个邻域内 $f(z)$ 可进行台劳级数展开. 已知 $f'(z_0) = f''(z_0) = \cdots = f^{(k-1)}(z_0) = 0$ , $f^{(k)}(z_0) \neq 0$ , 所以

$$
f (z) = f \left(z _ {0}\right) + a _ {k} \left(z - z _ {0}\right) ^ {k} + a _ {k + 1} \left(z - z _ {0}\right) ^ {k + 1} + \dots
$$

其中 $a_{k} = \frac{f^{(k)}(z_{0})}{k!}\neq 0$ ，上式可改写为

$$
f (z) - f (z _ {0}) = (z - z _ {0}) ^ {k} \varphi (z)\tag{6.10}
$$

其中 $\varphi(z)$ 在 $z_0$ 点解析，且 $\varphi(z_0) = \frac{f^{(k)}(z_0)}{k!} \neq 0$ .

由于 $w = f(z), w_0 = f(z_0)$ ，从(6.10)式得

$$
\begin{array}{r l} \operatorname{Arg} (w - w _ {0}) & = \operatorname{Arg} [ f (z) - f (z _ {0}) ] \\ & = k \operatorname{Arg} (z - z _ {0}) + \operatorname{Arg} [ \varphi (z) ] \end{array}\tag{6.11}
$$

设 C 是过 $z_{0}$ 点的光滑曲线，如果沿着曲线 C 令 $z \rightarrow z_{0}$ ，则对应于沿着 C 的象曲线 K 有 $w \rightarrow w_{0}$ 。曲线 C 在 $z_{0}$ 点的切线 T 与 x 轴正向的夹角为 $\beta$ ，象曲线 K 在象点 $w_{0}$ 处的切线 $T^{*}$ 与 u 轴正向的夹角为 $\gamma$ 。

$$
\beta = \lim _ {z \rightarrow z _ {0}} \operatorname{Arg} (z - z _ {0}), \gamma = \lim _ {w \rightarrow w _ {0}} \operatorname{Arg} (w - w _ {0})\tag{6.12}
$$

由(6.11)式与(6.12)式，当 $z \to z_0$ 时

$$
\gamma = \lim _ {z \rightarrow z _ {0}} [ k \mathrm{Arg} (z - z _ {0}) + \mathrm{Arg} \varphi (z) ] = k \beta + \delta\tag{6.13}
$$

其中

$$
\delta = \operatorname{Arg} [ \varphi (z _ {0}) ] = \operatorname{Arg} (a _ {k}) = \operatorname{Arg} [ f ^ {(k)} (z _ {0}) ].\tag{6.14}
$$

设 $C_1$ 与 $C_2$ 是过 $z_0$ 点的两条光滑曲线， $K_1$ 与 $K_2$ 分别是 $C_1$ 与 $C_2$ 的象曲线，则由(6.13)式得

$$
\begin{array}{r l} \Delta \gamma & = \gamma_ {2} - \gamma_ {1} = (k \beta_ {2} + \delta) - (k \beta_ {1} + \delta) = k (\beta_ {2} - \beta_ {1}) \\ & = k \Delta \beta \end{array}\tag{6.15}
$$

这说明象曲线 $K_{1}$ 与 $K_{2}$ 的夹角 $\Delta \gamma$ 是曲线 $C_1$ 与 $C_2$ 的夹角的 $k$ 倍，即两曲线在 $z_0$ 点的顶角放大 $k$ 倍（见图6-3）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/e7ccb0e19e06234e43db2dc197394881e5ff44aaa055499441d9531b091d2cf1.jpg)



图 6-3 $w = f(z)$ 在 $z_{0}$ 点解析， $f'(z_{0}) = \cdots = f^{(k-1)}(z_{0}) = 0$ ，


$$
f ^ {(k)} \left(z _ {0}\right) \neq 0, \Delta \gamma = k \Delta \beta
$$

下面介绍几个定理, 只作叙述而不给证明, 定理的结论保证了我们在具体进行保角映射操作时的可行性.

定理6.3（黎曼映射定理）设 $D$ 与 $G$ 是两个不同于复平面 $\mathfrak{C}$ 的单连通区域（或者称边界多于一点的单连通区域），任取 $z_0 \in D$ ， $w_0 \in G$ 及实数 $\alpha \in (-\pi, \pi]$ ，则存在唯一从 $D$ 到 $G$ 的保角映射 $w = f(z)$ ，使得 $w_0 = f(z_0)$ ， $\arg f'(z_0) = \alpha$ 。

定理 6.4 （边界对应原理）设简单闭曲线 P 和 $P'$ 围成的区域 D 和 $D'$ ，则 D 到 $D'$ 的保角映射 $w = f(z)$ 可以延拓为由 $D \cup P$ 到 $D' \cup P'$ 的一一对应的连续映射，且 $f(z)$ 将 P 的正向映射为 $P'$ 的正向.

例1 找出下列映射 $w = f(z)$ 在指定点 $z_0$ 处的旋转角 $\alpha = \operatorname{Arg} f'(z_0)$ 与伸缩率 $|f'(z_0)|$ .

(1) $w = \frac{1}{z}$ 在点 $z_0 = 1$ 与 $z_0 = 1 + \mathrm{i}$ 处；

(2) $w = \sin z$ 在点 $z_0 = \frac{\pi}{2} +\mathrm{i},0$ 与 $-\frac{\pi}{2} +\mathrm{i}$ 处.

解 (1) $w = f(z) = \frac{1}{z}, f'(z) = -\frac{1}{z^2}$ ,

(a) $f^{\prime}(1) = -1 = \mathrm{e}^{\pi \mathrm{i}}$ ，所以 $\alpha = \arg f'(1) = \pi, |f'(1)| = 1;$ 

$$
(b) f ^ {\prime} (1 + \mathrm{i}) = - \frac {1}{(1 + \mathrm{i}) ^ {2}} = \frac {\mathrm{i}}{2} = \frac {1}{2} \mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}},
$$

$$
\alpha = \arg f ^ {\prime} (1 + \mathrm{i}) = \frac {\pi}{2}, | f ^ {\prime} (1 + \mathrm{i}) | = \frac {1}{2};
$$

(2) $w = f(z) = \sin z, f'(z) = \cos z,$ 

$$
(a) f ^ {\prime} \left(\frac {\pi}{2} + i\right) = \cos \left(\frac {\pi}{2} + i\right) = - \sin i = - \mathrm{ishl} = \mathrm{sh1e} ^ {- \frac {\pi}{2} i}
$$

$$
\arg f ^ {\prime} \left(\frac {\pi}{2} + \mathrm{i}\right) = - \frac {\pi}{2}, \left| f ^ {\prime} \left(\frac {\pi}{2} + \mathrm{i}\right) \right| = \mathrm{sh1}.
$$

(b) $f'(0) = 1$ , $\arg f'(0) = 0$ , $|f'(0)| = 1$ 

(c) $f^{\prime}\left(-\frac{\pi}{2} +\mathrm{i}\right) = \cos \left(-\frac{\pi}{2} +\mathrm{i}\right) = \sin \mathrm{i} = \mathrm{ish1} = \mathrm{sh1e}^{\frac{\pi}{2}\mathrm{i}},$ 

$$
\arg f ^ {\prime} \left(- \frac {\pi}{2} + \mathrm{i}\right) = \frac {\pi}{2}, f ^ {\prime} \left(- \frac {\pi}{2} + \mathrm{i}\right) = \mathrm{sh1}.
$$

例2 根式映射 $w = z^{\frac{1}{2}}$ 的主支将 $Z$ 平面上的正交直线 $x = a$ ， $y = b (a > 0, b > 0)$ 映射成什么曲线？

解 根式映射的主支 $w = z^{\frac{1}{2}} = \mathrm{e}^{\frac{1}{2}\ln z}$ 是区域 $D = \{re^{\mathrm{i}\theta}; r > 0 \text{与} -\pi < \theta < \pi\}$ 内的一一映射，且解析。因为 $(z^{\frac{1}{2}})' = \frac{1}{2} z^{-\frac{1}{2}}$ ，所以是保角的。

$$
w = z ^ {\frac {1}{2}} \text {的逆映射} z = w ^ {2}
$$

令 $w = u + \mathrm{i}v, z = x + \mathrm{i}y \Rightarrow x + \mathrm{i}y = (u + \mathrm{i}v)^2 = u^2 - v^2 + 2uv\mathrm{i}$ . 所以有

$$
\left\{ \begin{array}{l} x = u ^ {2} - v ^ {2} \\ y = 2 u v \end{array} \right.
$$

直线 $c_{1}: x = a$ 被映射为曲线 $l_{1}: u^{2} - v^{2} = a (a > 0)$ ;

直线 $c_{2}$ : y = b 被映射为曲线 $l_{2}$ : 2uv = b (b > 0).

在 $Z$ 平面上， $c_{1}$ 与 $c_{2}$ 在点 $a + \mathrm{i}b$ 处正交，映射后象曲线 $l_{1}$ 与 $l_{2}$ 在象点 $(a + \mathrm{i}b)^{\frac{1}{2}}$ 处正交.

## 2. 若干初等函数所确定的映射

(1) 整线性映射

$$
w = A z + B (\text { 其   中 } A \text { 和 } B \text { 为   复   常   数 })\tag{6.16}
$$

先观察下列三个映射：

$$
(1 ^ {\circ}) w = z + B (B = a + \mathrm{i} b \text {   复常数   })
$$

因为

$$
\begin{array}{r l} w & = T (z) = z + B (B = a + \mathrm{i} b), w = x + a + \mathrm{i} (y + b). \\ w ^ {\prime} (z) & = T ^ {\prime} (z) = 1 \neq 0 \end{array} \tag {6}\tag{6.17}
$$

所以该映射在全平面 $\mathfrak{C}$ 上是保角映射，也是 $Z$ 平面到 $W$ 平面的一一对应映射，点 $z$ 通过向量 $a + \mathrm{i}b$ 位移，到达一个新的位置 $w =$ 

$T(z)$ （见图6-6），它的逆映射为

$$
z = T ^ {- 1} (w) = w - B = u - a + \mathrm{i} (v - b)\tag{6.18}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/e069fd670bd81d6e13aafa580eef06c794371b2b4d4ab29a6c0ae575a7697868.jpg)



图6-6 平移映射 $w = T(z) = z + B$


$(2^{\circ})w=R(z)=\mathrm{e}^{\mathrm{i}\alpha}z$ ( $\alpha$ 为实数)

(6.19) 

设 $z = r\mathrm{e}^{\mathrm{i}\theta}, R(z) = \mathrm{e}^{\mathrm{i}\alpha} \cdot r\mathrm{e}^{\mathrm{i}\theta} = r\mathrm{e}^{\mathrm{i}(\theta + \alpha)}$ ，因为 $R'(z) = \mathrm{e}^{\mathrm{i}\alpha} \neq 0$ ，所以 $R(z) = \mathrm{e}^{\mathrm{i}\alpha}z$ 是 $Z$ 平面到 $W$ 平面的一个一一对应的保角映射，是点 $z$ 关于 $Z$ 平面在原点旋转一个角度 $\alpha$ 到达的一个新的位置 $w = R(z)$ （见图6-7）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/6d442e62c47388d86cf03f5bad151898820d16834ee71354ddde303e2d1be33e.jpg)



图6-7 旋转映射 $w = \mathrm{e}^{\mathrm{i}\omega}z$


如果令 $w = \rho e^{i\varphi}$ ，则其逆映射

$$
z = R ^ {- 1} (w) = w \mathrm{e} ^ {- \mathrm{i} \alpha} = \rho \mathrm{e} ^ {\mathrm{i} \varphi} \cdot \mathrm{e} ^ {- \mathrm{i} \alpha} = \rho \mathrm{e} ^ {\mathrm{i} (\varphi - a)}\tag{6.20}
$$

(3°) 设 k > 0，则映射

$$
w = S (z) = k z = k x + \mathrm{i} k y\tag{6.21}
$$

是 $Z$ 平面到 $W$ 平面的一个一一映射. 由于 $w'(z) = S'(z) = k \neq 0$ , 所以它在全平面 $\mathfrak{C}$ 上是保角映射.

如果 k > 1，点之间的距离伸展了 k 倍；

如果 k < 1，点之间的距离缩减了 k 倍；

如果 k = 1，则为恒等映射（见图 6-8）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/459a9ecf9bca03f8301acc5df71f27fde48740374d1c775a50446fb331222f9f.jpg)



图6-8 伸缩映射 $w = kz$


其逆映射

$$
z = S ^ {- 1} (w) = \frac {1}{k} w = \frac {1}{k} u + \mathrm{i} \frac {v}{k}.\tag{6.22}
$$

由上可见，整线性映射

$w = f(z) = Az + B$ （其中 $A = ke^{\mathrm{i}\alpha} \neq 0, B = a + \mathrm{i}b$ 为复常数）是上述三种映射的复合映射. 因为 $f'(z) = A \neq 0$ ，所以它在全平面 $\mathfrak{C}$ 上是保角的，它的逆映射

$$
z = f ^ {- 1} (w) = \frac {1}{A} w - \frac {B}{A}\tag{6.23}
$$

仍是一个整线性映射.

例3 求区域 $D = \{z; \operatorname{Re}(z) > 1\}$ 在整线性映射 $w = (-1 + \mathrm{i})z - 2 + 3\mathrm{i}$ 下的象区域.

$$
\text {解} \quad w = (- 1 + \mathrm{i}) z - 2 + 3 \mathrm{i}, \quad w ^ {\prime} (z) = - 1 + \mathrm{i} \neq 0,
$$

它的逆映射 $z = \frac{w + 2 - 3\mathrm{i}}{-1 + \mathrm{i}}$ ，设 $z = x + \mathrm{i}y$ ， $w = u + \mathrm{i}v$ ，则

$$
\begin{array}{r l} x + \mathrm{i} y & = \frac {u + \mathrm{i} v + 2 - 3 \mathrm{i}}{- 1 + \mathrm{i}} = \frac {u + 2 + \mathrm{i} (v - 3)}{- 1 + \mathrm{i}} \\ & = \frac {- u + v - 5}{2} + \mathrm{i} \frac {- u - v + 1}{2} \end{array}
$$

$$
x = \frac {- u + v - 5}{2}, y = \frac {- u - v + 1}{2}
$$

因为半平面 $D = \{z; \operatorname{Re}(z) > 1\} = \{x + \mathrm{i}y; x > 1\}$ ，所以有 $\frac{-u + v - 5}{2} > 1$ 即为 $v > u + 7$ .

所以 $D$ 的象区域为 $G = \{u + \mathrm{i}v; v > u + 7\}$ （见图6-9）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/39d9157a9e7f945548cc5a671465c409b48782cc8ca3aaa19c099bb2d4e9d7e3.jpg)



图6-9 映射 $w = (-1 + \mathrm{i})z - 2 + 3\mathrm{i}$


例4 设 $w = (3 + 4\mathrm{i})z - 2 + \mathrm{i}$ ，求圆周曲线

$$
C: \left\{ \begin{array}{l l} x = 1 + \cos t \\ y = 1 + \sin t \end{array} \right. (- \pi <   t \leqslant \pi)
$$

的象曲线.

解

$$
\begin{array}{r l} u + \mathrm{i} v & = w = (3 + 4 \mathrm{i}) z - 2 + \mathrm{i} \\ & = (3 + 4 \mathrm{i}) (x + \mathrm{i} y) - 2 + \mathrm{i} \\ & = (3 x - 4 y - 2) + (4 x + 3 y + 1) \mathrm{i} \\ & = [ 3 (1 + \cos t) - 4 (1 + \sin t) - 2 ] \\ & + [ 4 (1 + \cos t) + 3 (1 + \sin t) + 1 ] \mathrm{i} \end{array}
$$

$$
= - 3 + 3 \cos t - 4 \sin t + \mathrm{i} (8 + 4 \cos t + 3 \sin t)
$$

$$
u = - 3 + 3 \mathrm{cost} - 4 \mathrm{sint}
$$

$$
v = 8 + 4 \mathrm{cos} t + 3 \mathrm{sin} t (- \pi <   t \leqslant \pi)
$$

或

$$
\begin{array}{l} \left\{ \begin{array}{l l} u + 3 = 3 \cos t - 4 \sin t & (- \pi <   t \leqslant \pi) \\ v - 8 = 4 \cos t + 3 \sin t \end{array} \right. \\ \therefore (u + 3) ^ {2} + (v - 8) ^ {2} = 2 5 = 5 ^ {2}. \end{array}
$$

即映射 $w = (3 + 4\mathrm{i})z - 2 + \mathrm{i}$ ，将曲线 $C = \{(x,y); (x - 1)^2 +(y - 1)^2 = 1\}$ 映射为曲线 $K = \{(u,v); (u + 3)^2 +(v - 8)^2 = 5^2\}$ ，或 $K = \{w; |w - (-3 + 8\mathrm{i})| = 5\}$ .

例5 求将圆周曲线 $\{z; |z| = 1\}$ 映射为圆周曲线 $\{w; |w - 3 + 2i| = 5\}$ ，且满足 $\zeta(-i) = 3 + 3i$ 的整线性映射 $w = \zeta(z)$ .

解设

$$
w = \zeta (z) = k e ^ {i a} z + B, w - B = k e ^ {i a} z
$$

已知 $w = \zeta(z)$ 时, $C = \{z; |z| = 1\}$ 映射成 $K = \{w; |w - (3 - 2i)| = 5\}$ , 所以

$$
K: | w - B | = k | z | = k (\because \{z; | z | = 1 \})
$$

因为 $B = 3 - 2\mathrm{i}, k = 5$ ，所以有 $w = \zeta(z) = 5\mathrm{e}^{\mathrm{i}\alpha}z + (3 - 2\mathrm{i})$ ，又已知 $\zeta(-\mathrm{i}) = 3 + 3\mathrm{i}$ ，所以

$$
3 + 3 \mathrm{i} = \zeta (- \mathrm{i}) = 5 \mathrm{e} ^ {\mathrm{i} \alpha} (- \mathrm{i}) + 3 - 2 \mathrm{i}
$$

$$
5 \mathrm{i} = - 5 \mathrm{ie} ^ {\mathrm{i} \alpha}, \quad \mathrm{e} ^ {\mathrm{i} \alpha} = - 1
$$

所以，所求映射为 $w = \zeta(z) = -5z + 3 - 2\mathrm{i}$ 

例6 证明整线性映射 $A(w - w_0)R_1 = (z - z_0)R_2$ （其中 $R_{1}$ ， $R_{2}$ 为大于零的实数， $A$ 是模为1的复数），将 $Z$ 平面上的圆周 $C = \{z; |z - z_0| = R_1\}$ 映射为 $W$ 平面上的圆周 $K = \{w; |w - w_0| = R_2\}$ .

证 当 $z \in \{z; |z - z_0| = R_1\}$ 时，

$$
\mid A (w - w _ {0}) R _ {1} \mid = \mid (z - z _ {0}) R _ {2} \mid = R _ {1} R _ {2},
$$

因为 $|A| = 1$ ，所以有

$$
\mid w - w _ {0} \mid = R _ {2}
$$

反之，假设整线性函数为 $w = A(z - z_0) + B$ （其中 $A = k\mathrm{e}^{\mathrm{i}\alpha}\neq 0$ ），由它将 $\{z;|z - z_0| = R_1\}$ 映射为 $\{w;|w - w_0| = R_2\}$ 来待定系数 $A$ 与 $B$ 。因为

$$
w (z _ {0}) = w _ {0} \text {与} | w - B | = | A (z - z _ {0}) | = | A R _ {1} | = k R _ {1},
$$

所以

$$
B = w _ {0}, k R _ {1} = R _ {2} \Rightarrow k = \frac {R _ {2}}{R _ {1}}
$$

$$
w = k \mathrm{e} ^ {\mathrm{i} \alpha} (z - z _ {0}) + B = \frac {R _ {2}}{R _ {1}} \mathrm{e} ^ {\mathrm{i} \alpha} (z - z _ {0}) + w _ {0}
$$

即

$$
(w - w _ {0}) R _ {1} = (z - z _ {0}) R _ {2} \cdot \mathrm{e} ^ {\mathrm{i} \alpha}, \frac {1}{\mathrm{e} ^ {\mathrm{i} \alpha}} (w - w _ {0}) R _ {1} = (z - z _ {0}) R _ {2}
$$

不妨记 $\frac{1}{\mathrm{e}^{\mathrm{i}\alpha}} = A$ ，所以 $|A| = 1$ ，则

$$
A (w - w _ {0}) R _ {1} = (z - z _ {0}) R _ {2}\tag{6.24}
$$

(2) 倒数映射 $w = \frac{1}{z}$ 

映射 $w = \frac{1}{z}$ 将 $Z$ 平面上的点 $z (z \neq 0)$ 映射到 $W$ 平面上的点 $\frac{1}{z}$ , 且 $w = 0$ 没有原象点. 由于 $z\overline{z} = |z|^2$ , 所以映射 $w = \frac{1}{z}$ 可看成下面两个映射(反演映射与关于实轴的对称映射).

$$
w = \overline {{{\zeta}}}, \zeta = \frac {z}{| z | ^ {2}}\tag{6.25}
$$

的复合映射，即 $w = \overline{\zeta} = \left(\frac{\overline{z}}{|z|^2}\right) = \frac{\overline{z}}{|z|^2} = \frac{1}{z}$ ，其中 $\zeta = \frac{z}{|z|^2}$ 是

(c) 

关于单位圆 $|z| = 1$ 的反演映射，且满足：

$$
| \zeta | | z | = 1 \quad \text {且} \quad \mathrm{Arg} \zeta = \mathrm{Arg} z\tag{6.26}
$$

因此， $Z$ 平面上单位圆内部的点 $z \in \{z; |z| < 1\}$ 被映射为 $\zeta$ 平面上单位圆外的点 $\zeta \in \{\zeta; |\zeta| > 1\}$ ; 反之亦然。 $Z$ 平面上单位圆上的点映射成 $Z$ 平面上单位圆上的点 $\zeta$ （见图6-10(a)，(b))；而映射 $w = \bar{\zeta}$ 是从 $\zeta$ 平面到 $W$ 平面的关于实轴的对称映射（见图6-10(b)，(c))。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/bf37b7438d222ee2208cc3c46fbb6877dc51f952443bba8191bdd926d585d204.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/c6c46196cae9769f6cc1fbbb8ef3585fd52bcdfbd3441c9fde8aee286b39aa73.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/6a10ddc516c6553944485a036048b43f3ab57d5e7043832e914844ee6212af2c.jpg)



图6-10


从图6-10可见，自(a)至(b)是反演映射 $\zeta = \frac{z}{|z|^2}$ ，自(b)至(c)是对称映射 $w = \overline{\zeta}$ ，而其复合映射为 $w = \frac{1}{z}$ . 利用

$$
w = \rho \mathrm{e} ^ {\mathrm{i} \varphi} = \frac {1}{r \mathrm{e} ^ {\mathrm{i} \theta}} = \frac {1}{r} \mathrm{e} ^ {- \mathrm{i} \theta} (z = r \mathrm{e} ^ {\mathrm{i} \theta})\tag{6.27}
$$

得

$$
\rho = \frac {1}{r}, \varphi = - \theta .
$$

可见， $Z$ 平面上射线 $l = \{re^{\mathrm{i}\theta}; r > 0$ 与 $\theta = \alpha\}$ 映射成 $W$ 平面上的射线 $L = \{\rho e^{\mathrm{i}\varphi}; \rho > 0$ 与 $\varphi = -\alpha\}$ ，单位圆 $\{z; |z| = 1\}$ 内的点映射成单位圆 $\{w; |w| = 1\}$ 外的点。反之亦然。

由于 $\frac{\mathrm{d}w}{\mathrm{d}z} = -\frac{1}{z^2}$ , 所以映射 $w = \frac{1}{z}$ 除去 $z = 0$ 与 $z = \infty$ 点处, 在复平面上处处保角.

倒数映射 $w = \frac{1}{z}$ 还可延拓到扩充的复平面去.

假设在映射 $w = \frac{1}{z}$ 下， $z = 0$ 的象为 $w = \infty$ ； $z = \infty$ 的象为 $w = 0$ ，即倒数映射可写为：

$$
w = f (z) = \left\{ \begin{array}{l l} \frac {1}{z}, & \text {其中} z \neq 0,   z \neq \infty ; \\ 0, & \text {其中} z = \infty ; \\ \infty , & \text {其中} z = 0. \end{array} \right.
$$

此时若作出某些规定, 映射 $w = \frac{1}{z}$ 将扩充的 Z 平面保角映射到扩充的 W 平面去, 则 Z 平面上的广义圆(圆周曲线或直线)映射为 W 平面上的广义圆(详见参考书目[1]).

例7 求在映射 $w = \frac{1}{z}$ 下， $Z$ 平面上的区域 $D = \{z; \operatorname{Re}(z) > \frac{1}{2}$ 与 $\left|z - \frac{1}{2}\right| < 1\}$ 的象区域.

解 $w = \frac{1}{z}$ 的逆映射 $z = \frac{1}{w}$ ，

$$
x + \mathrm{i} y = \frac {1}{u + \mathrm{i} v} = \frac {u - \mathrm{i} v}{u ^ {2} + v ^ {2}}\tag{6.28}
$$

$$
x = \frac {u}{u ^ {2} + v ^ {2}}, y = - \frac {v}{u ^ {2} + v ^ {2}}\tag{6.29}
$$

区域 $D = \{z; \operatorname{Re}(z) > \frac{1}{2}$ 与 $\left|z - \frac{1}{2}\right| < 1\}$ ，即

$$
D = \{x + \mathrm{i} y; x > \frac {1}{2} \text {与} \left(x - \frac {1}{2}\right) ^ {2} + y ^ {2} <   1 \}
$$

由 $x > \frac{1}{2} \Rightarrow \frac{u}{u^2 + v^2} > \frac{1}{2}$ , 得

$$
(u - 1) ^ {2} + v ^ {2} <   1
$$

由 $\left(x - \frac{1}{2}\right)^2 + y^2 < 1 \Rightarrow x^2 + y^2 - x < \frac{3}{4}$ ，得

$$
\left(\frac {u}{u ^ {2} + v ^ {2}}\right) ^ {2} + \left(- \frac {v}{u ^ {2} + v ^ {2}}\right) ^ {2} - \frac {u}{u ^ {2} + v ^ {2}} <   \frac {3}{4}
$$

即

$$
\left(u + \frac {2}{3}\right) ^ {2} + v ^ {2} > \left(\frac {4}{3}\right) ^ {2}
$$

所以 $D$ 的象区域

$$
G = \left\{u + \mathrm{i} v; (u - 1) ^ {2} + v ^ {2} <   1 \text {与} \left(u + \frac {2}{3}\right) ^ {2} + v ^ {2} > \left(\frac {4}{3}\right) ^ {2} \right\}
$$

亦即 $G = \left\{w; |w - 1| < 1 \text{与} \left|w + \frac{2}{3}\right| > \frac{4}{3}\right\}$ （见图6-11）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/adca38572f9fec05d2b7727077850aaf15d923eae9b56596a90f68ca00487e25.jpg)



图6-11 $w = \frac{1}{z}$ 将 $D$ 映射为 $G$


(3) 幂函数映射与根式映射

(1°) 幂函数映射 $w = z^{n}$ ( $n \geqslant 2$ , 为自然数) (6.30)

因为函数 $w = z^n$ 在 $Z$ 平面上是处处可导的，且除去原点外导数都不为零，因此在 $Z$ 平面上除原点 $z = 0$ 外，映射 $w = z^n$ 是处处保角的.

设 $z = r\mathrm{e}^{\mathrm{i}\theta}, w = \rho \mathrm{e}^{\mathrm{i}\varphi}$ ，由 $w = z^n$ 得 $\rho \mathrm{e}^{\mathrm{i}\varphi} = (r\mathrm{e}^{\mathrm{i}\theta})^n = r^n \mathrm{e}^{\mathrm{i}\theta}$ ，所以有

$$
\rho = r ^ {n}, \varphi = n \theta\tag{6.31}
$$

可以看到， $w = z^{n}$ 将 Z 平面上的圆周曲线 $C_{1} = \{z; |z| = r_{0}\}$ 映射为 W 平面上的圆周曲线 $K_{1} = \{w; |w| = r_{0}^{n}\}$ ; 将 Z 平面上的射线 $C_{2} = \{re^{i\theta}; r > 0 \text{ 与 } \theta = \theta_{0}\}$ 映射成 W 平面上的射线 $K_{2} = \{\rho e^{i\varphi};$ 

$\rho > 0$ 与 $\varphi = n\theta_0$ (见图6-12).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/156ef6068e9abf8bf46780e559a1bc94ba4546ab97798cdf69aabb2ecd866c8d.jpg)



图6-12 映射 $w = z^{n}$


如果考虑角形区域 $D = \{r\mathrm{e}^{\mathrm{i}\theta};r > 0$ 与 $-\alpha <  \theta <  \alpha \}$ $\left(0 <   \alpha <  \frac{\pi}{n}\right)$ ，则 $w = z^{n}(n\geqslant 2)$ 将区域 $D$ 映射成 $W$ 平面区域 $G$ $G = \{\rho \mathrm{e}^{\mathrm{i}\varphi};\rho >0$ 与 $-n\alpha <  \varphi <  n\alpha \}$ （见图6-13）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/4aa344e6f5b0c59bab7a8e3c242279727968272492b2aea44a0d121edc7fec61.jpg)



图6-13 映射 $w = z^n$ 与 $z = w^{\frac{1}{n}}$ ，当 $0 < \alpha < \frac{\pi}{n}$ 时，映射为一一对应的保角映射


如果 $\alpha = \frac{\pi}{n}$ , 则 $w = z^n$ 将角形域 $D = \left\{r e^{i \theta}; r > 0 \text{与} - \frac{\pi}{n} < \theta < \frac{\pi}{n} \right\}$ 映射成 $W$ 平面上沿负轴剪开的区域 $G = \{\rho e^{i \varphi}; \rho > 0 \text{与} - \pi < \varphi < \pi\}$ . 因此, 我们往往利用幂函数在原点处的不保角性, 通过幂函数映射, 将过原点的角域放大 $n$ 倍.

## (2°) 根式映射

它是幂函数映射的逆映射. 设 $z = r\mathrm{e}^{i\theta}$ , 则根式函数为 $w = \sqrt[n]{z}$ , 即有

$$
w = \sqrt [ n ]{z} = r ^ {n} \mathrm{e} ^ {\frac {\theta + 2 k \pi}{n}} (k = 0, 1, 2, \dots , n - 1)\tag{6.32}
$$

一般来说, 它是多值的. 如果取定 $-\pi < \theta < \pi$ , 那么对于每个固定的 $k$ , 映射是一一对应且保角的. 此时 (6.32) 式, 对于不同的 $k$ , 对应着 $w = \sqrt[n]{z}$ 不同的分支, $k = 0$ 的那支称为 $\sqrt[n]{z}$ 的主支, 它将 $Z$ 平面上以原点为角点的角域缩小 $\frac{1}{n}$ .

另外，设 $z = x + \mathrm{i}y$ ， $w = u + \mathrm{i}v$ ，考虑 $w = z^2$ ，得

$$
\begin{array}{l} {u + \mathrm{i} v = (x + \mathrm{i} y) ^ {2} = x ^ {2} - y ^ {2} + 2 x y \mathrm{i}} \\ {u = x ^ {2} - y ^ {2},   v = 2 x y} \end{array}\tag{6.33}
$$

易见， $w = z^2$ 把 $Z$ 平面上平行于虚轴的直线 $C_1 = \{x + \mathrm{i}y; x = a\}$ 映射成 $W$ 平面上的抛物线

$$
K _ {1} = \left\{u + \mathrm{i} v; u = a ^ {2} - \frac {v ^ {2}}{4 a ^ {2}} \right\}\tag{6.34}
$$

把 $Z$ 平面上平行于实轴的直线 $C_2 = \{x + \mathrm{i}y; y = b\}$ 映射成 $W$ 平面上的抛物线

$$
K _ {2} = \left\{u + \mathrm{i} v; u = - b ^ {2} + \frac {v ^ {2}}{4 b ^ {2}}. \right\}\tag{6.35}
$$

可见， $Z$ 平面上矩形区域 $D = \{x + \mathrm{i}y; 0 < x < a$ 与 $0 < y < b\}$ 被映射成 $W$ 平面上由(6.34)式与(6.35)式确定的抛物线与实轴所围的区域 $G$ （见图6-14）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/460e4d59638329eb9a85d42f0d3768510334b5d673a4407b4a5a60d2d2d97eb9.jpg)



图6-14 映射 $w = z^2$ 将区域 $D$ 映射成区域 $G$


由此我们不难讨论下面的例题了.

例8 映射 $w = z^2$ 将正方形区域 $S = \{x + \mathrm{i}y; 0 < x < 1$ 与 $0 < y < 1\}$ 映射成什么区域？

解 因为 $w = f(z) = z^2$ 和 $f'(z) = 2z$ 对于所有 $z \neq 0$ 的点处映射是保角的，而 $f'(0) = 0, f''(0) \neq 0, k = 2$ ，所以由定理6.2可知，在 $z = 0$ 处映射是不保角的；它把过 $z_0$ 点的两曲线间的夹角放大2倍.

设 $z = x + \mathrm{i}y$ ， $w = u + \mathrm{i}v$ ，由 $w = z^2$ 得

$$
\begin{array}{r l} u + \mathrm{i} v & = (x + \mathrm{i} y) ^ {2} = x ^ {2} - y ^ {2} + 2 x y \mathrm{i}, \\ \therefore & u = x ^ {2} - y ^ {2}, v = 2 x y. \end{array}
$$

正方形 $S = \{x + \mathrm{i}y;0 < x < 1$ 与 $0 < y < 1\}$ 的四个角点为 $z_0 = 0,z_1 = 1,z_2 = 1 + \mathrm{i},z_3 = \mathrm{i}.$ 经映射 $\pmb {w} = z^2$ 后的对应象点为 $\pmb {w_0} = 0,\pmb {w_1} = 1,\pmb {w_2} = 2\mathrm{i},\pmb {w_3} = -1.$ 

直线段 $C_1 = \{x + \mathrm{i}y; y = 0$ 与 $0 \leqslant x \leqslant 1\}$ 映射为 $K_1 = \{u + \mathrm{i}v; v = 0$ 与 $0 \leqslant u \leqslant 1\}$ .

直线段 $C_2 = \{x + \mathrm{i}y; x = 1$ 与 $0 \leqslant y \leqslant 1\}$ 映射为 $K_2 = \{u + \mathrm{i}v; u = 1 - \frac{v^2}{4}$ 与 $0 \leqslant v \leqslant 2\}$ .

直线段 $C_3^- = \{x + \mathrm{i}y; y = 1$ 与 $0 \leqslant x \leqslant 1\}$ 映射为 $K_3^- = \{u + \mathrm{i}v; u = -1 + \frac{v^2}{4}$ 与 $0 \leqslant v \leqslant 2\}$ .

直线段 $C_4^- = \{x + \mathrm{i}y; x = 0$ 与 $0 \leqslant y \leqslant 1\}$ 映射为 $K_4^- = \{u + \mathrm{i}v; v = 0, -1 \leqslant u \leqslant 0\}$ .

在正方形的顶点 $z_{1} = 1, z_{2} = 1 + \mathrm{i}, z_{3} = \mathrm{i}$ 处，两直线段的夹角为直角。因为 $f^{\prime}(z_{k}) \neq 0 (k = 1, 2, 3)$ ，所以它们分别被映射后在点 $w_{1} = 1, w_{2} = 2\mathrm{i}, w_{3} = -1$ 处也为直角。又因为 $f^{\prime}(0) = 0, f^{\prime \prime}(0) \neq 0$ ，所以在正方形 $z_{0} = 0$ 处，两直线段 $C_{1}$ 与 $C_{4}^{-}$ 之间的夹角（直角）映射为 $w_{0} = 0$ 处两象曲线 $K_{1}$ 与 $K_{4}^{-}$ 之间的夹角 $\pi$ 。此时 $w = z^{2}$ 将正方形区域 $S = \{x + iy; 0 < x < 1$ 与 $0 < y < 1\}$ 映射成上半平面内落在抛物线 $u = 1 - \frac{v^2}{4}$ 与 $u = -1 + \frac{v^2}{4}$ 与实轴 $v = 0$ 所围区域 $G = \left\{u + \mathrm{i}v; u < 1 - \frac{v^2}{4}\right.$ 与 $u > -1 + \frac{v^2}{4}$ 与 $\operatorname{Im} v > 0$ 中区域（见图6-15）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/740fd3dd3579fd6191d05073d59aa7964aa28524d483536cbaa67c5ad7e55e78.jpg)



图6-15 $w = z^2$


(4) 指数函数与对数函数映射

(1°) 指数映射

$$
w = e ^ {z}\tag{6.36}
$$

由第二章可知，函数 $w = f(z) = \mathrm{e}^z$ 在 $Z$ 平面上处处可导，且 $\mathrm{e}^z \neq 0$ 。它是一个以 $2\pi \mathrm{i}$ 为周期的周期函数，是 $Z$ 平面上的带域 $D = \{x + \mathrm{i}y; -\pi < y \leqslant \pi\}$ 与 $W$ 平面上除去 $w = 0$ 的区域 $\mathfrak{C} \setminus \{0\}$ —对应的映射，因为 $f'(z) = \mathrm{e}^z \neq 0$ ，所以映射 $w = \mathrm{e}^z$ 在全平面处处保角。

例9 讨论映射 $w = \mathrm{e}^z$ 将直线 $x = a, y = b$ 映射成两条什么样的曲线？

解 $w = f(z) = \mathrm{e}^z$ ，因为 $f^{\prime}(z) = (\mathrm{e}^{z})^{\prime} = \mathrm{e}^{z}\neq 0$ ，所以 $w =$ $\mathbf{e}^z$ 在 $\mathfrak{C}$ 上处处是保角的.

设 $z = x + \mathrm{i}y$ ， $w = \rho \mathrm{e}^{\mathrm{i}\varphi}$ ，由 $w = \mathrm{e}^z$ 得 $\rho \mathrm{e}^{\mathrm{i}\varphi} = \mathrm{e}^{x + \mathrm{i}y} = \mathrm{e}^x\cdot \mathrm{e}^{\mathrm{i}y}$ .由此推出

$$
\rho = \mathrm{e} ^ {x}, \varphi = y + 2 k \pi (k = 0, \pm 1, \pm 2, \dots)
$$

直线 $x = a$ 映射成 $\pmb{W}$ 平面上圆周曲线 $C_1 = \{\rho \mathrm{e}^{\mathrm{i}\varphi};\rho = \mathrm{e}^a\}$ .

直线 $y = b$ 映射成 $W$ 平面上半射线 $C_2 = \{\rho \mathrm{e}^{\mathrm{i}\varphi};\rho >0$ 与 $\varphi = b\}$ 

因为直线 $x = a$ 与 $y = b$ 在点 $z_0 = a + \mathrm{i}b$ 处正交，所以象曲线 $C_1$ 

与 $C_2$ 在 $w_0 = \mathrm{e}^{a + ib} = \mathrm{e}^a (\cos b + \mathrm{i}\sin b)$ 处正交（见图6-16）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/20703e1ff7ae80aafb4f8c5d43b978617cfbd30ee9d7dc57b0197c256681fcc2.jpg)



图6-16 映射 $w = \mathrm{e}^z$


$$
\begin{array}{l}\{x + \mathrm{i} y; x = a \} \rightarrow \{\rho \mathrm{e} ^ {\mathrm{i} \varphi}; \rho = \mathrm{e} ^ {a} \}\\\{x + \mathrm{i} y; y = b \} \rightarrow \{\rho \mathrm{e} ^ {\mathrm{i} \varphi}; \rho > 0, \varphi = b \}\end{array}
$$

映射 $w = e^{z}$ 一般将 Z 平面上的带域映射成 W 平面上的角域.

(2°) 对数映射

指数映射的逆映射为对数映射

$$
w = \mathrm{Ln} z = \ln z + 2 k \pi \mathrm{i} (k = 0, \pm 1, \pm 2, \dots)\tag{6.37}
$$

其中

$$
\ln z = \ln | z | + \operatorname{iarg} z\tag{6.38}
$$

是对数 $\operatorname{Ln} z$ 的主支，它是 $Z$ 平面上区域 $C \setminus \{x + \mathrm{i}y; x \leqslant 0 \text{与} y = 0\}$ 与 $W$ 平面上带域 $\{w; -\pi < \operatorname{Im} w < \pi\}$ 的一一对应的保角映射.

对于(6.37)式表示的第 $k$ 个对数分支, 它是 $Z$ 平面上区域 $\mathfrak{C} \setminus \{x + \mathrm{i}y; x \leqslant 0, y = 0\}$ 与 $W$ 平面上带域 $\{w; (2k - 1)\pi < \operatorname{Im} w < (2k + 1)\pi\}$ 的一一对应保角映射.

可见,对数函数一般将 Z 平面上的角域映射成 W 平面上的带域.

## 3. 分式线性映射

(1) 分式线性映射

$$
w = f (z) = \frac {a z + b}{c z + d} \quad (a, b, c, d \text {为复常数}, a d - b c \neq 0)\tag{6.39}
$$

其逆映射为

$$
z = f ^ {- 1} (w) = \frac {- d w + b}{c w - a}\tag{6.40}
$$

如果由

$$
f (\infty) = \lim _ {z \rightarrow \infty} f (z) = \lim _ {z \rightarrow \infty} \frac {a + \frac {b}{z}}{c + \frac {d}{z}} = \frac {a}{c}
$$

$$
f ^ {- 1} (\infty) = \lim _ {w \rightarrow \infty} f ^ {- 1} (w) = \lim _ {w \rightarrow \infty} \frac {- d + \frac {b}{w}}{c - \frac {a}{w}} = - \frac {d}{c}
$$

定义

$$
f \left(- \frac {d}{c}\right) = \infty , \quad f ^ {- 1} \left(\frac {a}{c}\right) = \infty\tag{6.41}
$$

则 $w = f(z)$ 是一个扩充复平面到另一个扩充复平面的一一映射，又因为 $f'(z) = \left(\frac{az + b}{cz + d}\right)' = \frac{ad - bc}{(cz + d)^2} \neq 0$ ，所以映射是保角的。当 $c = 0$ 时，它是一个整线性映射；如果 $c \neq 0$ ，(6.39)式可改写成

$$
w = f (z) = \frac {a}{c} + \frac {b c - a d}{c ^ {2}} \cdot \frac {1}{z + d / c}\tag{6.42}
$$

由于 $ad - bc \neq 0$ ，所以 $f(z)$ 不为常数。从(6.42)式可见，分式线性映射实际上是由映射 $w_1 = z + \frac{d}{c}, w_2 = \frac{1}{w_1}$ 及整线性映射 $w = A + Bw_2\left(\text{其中 } A = \frac{a}{c}, B = \frac{bc - ad}{c^2}\right)$ 三个映射复合而成。由前面可知，复合映射的每个映射都具有保角性（保圆性），因此分式线性映射是扩充复平面上的双向保角映射。

(2) 三对不同的点的对应唯一确定一个分式线性映射

(6.39)式所表示的分式线性映射表面上依赖四个常数 $a, b, c, d$ ，但由于 $w \neq k$ （常数），即或 $a \neq 0$ 或 $c \neq 0$ ，因此映射实际上只由三个独立常数确定．假设 $a \neq 0$ ，那么(6.39)式可改写为

$$
w = f (z) = \frac {z + b / a}{c z / c + d / a} = \alpha \frac {z - \beta}{z - \gamma}\tag{6.39)'}
$$

所以分式线性映射实质上只依赖于三个独立的复常数.

如果已知扩充的 $Z$ 平面上三个不同的点 $z_{j}(j = 1,2,3)$ 对应了扩充的 $W$ 平面上的三个不同象点 $\omega_{j}(j = 1,2,3)$ ，即 $\omega_{j} = f(z_{j})$ $(j = 1,2,3)$ ，那么就可以唯一地确定该分式线性映射 $w = f(z)$ ，它可以由下面的隐式公式给出

$$
\frac {z - z _ {1}}{z - z _ {3}} \cdot \frac {z _ {2} - z _ {3}}{z _ {2} - z _ {1}} = \frac {w - w _ {1}}{w - w _ {3}} \cdot \frac {w _ {2} - w _ {3}}{w _ {2} - w _ {1}}\tag{6.43}
$$

上式中，如果 $z_{3}$ 所对应的象点 $\omega_{3} = \infty$ ，则(6.43)式可简化为

$$
\frac {z - z _ {1}}{z - z _ {3}} \cdot \frac {z _ {2} - z _ {3}}{z _ {2} - z _ {1}} = \frac {w - w _ {1}}{w _ {2} - w _ {1}} (w _ {3} = \infty)
$$

其他情况可照此类推.

如果对于扩充的 $Z$ 平面上的圆周曲线(或直线)上的所有的点经分式线性映射后都不映射为 $\infty$ 点，那么它们的象曲线将是半径为有限的圆周曲线；如果其上有一点的象点是 $\infty$ 点，则其象曲线必然是直线.

例10 证明映射 $w = f(z) = \frac{(1 - \mathrm{i})z + 2}{(1 + \mathrm{i})z + 2}$ 将区域 $D = \{z; |z + 1| < 1\}$ 映射为上半平面 $G = \{w; \operatorname{Im}(w) > 0\}$ （见图6-17）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/3a8e93b06c5c83ffad42d72612c6683af5c87bb1ebbc76343b0bbbeeec0b0308.jpg)



图6-17 $w = f(z) = \frac{(1 - \mathrm{i})z + 2}{(1 + \mathrm{i})z + 2}$


证

$$
\begin{array}{r l} w = f (z) & = \frac {(1 - \mathrm{i}) z + 2}{(1 + \mathrm{i}) z + 2} = \frac {z + 2 / (1 - \mathrm{i})}{z + 2 / (1 + i)} \cdot \frac {1 - \mathrm{i}}{1 + \mathrm{i}} \\ & = - \mathrm{i} \frac {z + (1 + \mathrm{i})}{z + (1 - \mathrm{i})} = - \mathrm{i} \cdot \frac {z - [ - (1 + \mathrm{i}) ]}{z - (- 1 + \mathrm{i})} \end{array}
$$

可见，圆周曲线 $C = \{z; |z + 1| = 1\}$ 上的点 $z = -1 + \mathrm{i}$ 被映射为 $w = \infty$ ，所以 $C$ 被映射为扩充的 $W$ 平面上的直线.

选择 $C$ 上三个点: $z_{1} = -2, z_{2} = -1 - \mathrm{i}$ 与 $z_{3} = 0$ , 它们沿着 $C$ 的正向前进 (区域 $D = \{z; |z + 1| < 1\}$ , 始终在 $C$ 的左边). 象点 $w_{1} = f(-2) = -1, w_{2} = f(-1 - \mathrm{i}) = 0, w_{3} = f(0) = 1$ , 沿着扩充 $W$ 平面的实轴正向前进. 由边界对应原理知 $D$ 的象区域应该是 $G = \{w; \operatorname{Im}(w) > 0\}$ (见图6-17).

例11 求一个将月牙形区域 $D = \{z; |z - 2| < 2$ 与 $|z - 1| > 1\}$ 映射为水平带域 $G = \{w; 0 < \operatorname{Im}(w) < 1\}$ 的分式线性映射.

解 对于月牙形区域 $D = \{z; |z - 2| < 2$ 与 $|z - 1| > 1\}$ （见图6-18），边界点 $z = 0$ 为两圆 $C_1 = \{z; |z - 2| = 2\}$ 与 $C_2 = \{z; |z - 1| = 1\}$ 的切点.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/4848e225087ca7619314e32e683f8bbd89625ed22eec56b38d0779aa813e7974.jpg)



图6-18 映射 $w = -\mathrm{i}\frac{z - 4}{z}$


我们首先选择将 $z = 0$ 映射为 $w = \infty$ ，此时 $C_1$ 与 $C_2$ 均可被映射为 $W$ 平面上的直线 $L_{1}$ 与 $L_{2}$ ；又因为 $C_1$ 与 $C_2$ 在 $z = 0$ 点相切（夹角为0或 $\pi$ )，则象曲线 $L_{1}$ 与 $L_{2}$ 必是平行直线。然后我们选择其他的点，以便确定 $L_{1}$ 与 $L_{2}$ 的位置。由(6.39)式，设

$$
w = \alpha \frac {z - \beta}{z - \gamma}
$$

由于 $z_0 = 0$ 映射为 $w = \infty$ ，所以有 $\gamma = 0$ ，得 $w = \alpha \frac{z - \beta}{z}$ 如果将 $z_{1} = 4$ 映射成 $w_{1} = 0$ ，则 $C_1$ 的象曲线(直线） $L_{1}$ 必是过 $w_{1} = 0$ 的直线.由 $0 = \alpha \frac{4 - \beta}{4}$ 有 $\beta = 4$ ，得

$$
w = a \frac {z - 4}{z}
$$

再将 $z_{2} = 2$ 映射成 $w_{2} = \mathrm{i}$ ，则 $C_2$ 的象曲线(直线) $L_{2}$ 必是经过 $w_{2} =$ i的直线．由 $\mathrm{i} = \alpha \frac{2 - 4}{2} = -\alpha$ ，有 $\alpha = -\mathrm{i}$ ，得

$$
w = - \mathrm{i} \frac {z - 4}{z}
$$

观察知，该映射将 $C_1$ 上的点 $z_{3} = 2 + 2\mathrm{i}$ 映射为 $L_{1}$ 上的象点

$$
w _ {3} = - \mathrm{i} \frac {2 + 2 \mathrm{i} - 4}{2 + 2 \mathrm{i}} = - \mathrm{i} \frac {\mathrm{i} - 1}{\mathrm{i} + 1} = 1
$$

所以 $C_1$ 的象曲线 $L_{1} = \{w; \operatorname{Im}(w) = 0\}$ (实轴正向). 当然 $C_2$ 的象曲线 $L_{2} = \{w; \operatorname{Im}(w) = 1\}$ .

取 $z_{3} = 3\in D$ ，它的象点 $w_{3} = -\mathrm{i}\frac{3 - 4}{3} = \frac{\mathrm{i}}{3}\in G,$ 所以 $w =$ $-\mathrm{i}\frac{z - 4}{z}$ 将区域 $D$ 映射为区域 $G$ 

(3) 两个重要的分式线性映射

(1°) 将上半平面 $\{z; \operatorname{Im}(z) > 0\}$ 映射成单位圆内部 $\{w; |w| < 1\}$ ，且使上半平面内一点 $z_{0} \in \{z; \operatorname{Im}(z) > 0\}$ 映射成单位圆圆心 w = 0 的分式线性映射的一般形式是

$$
w = \mathrm{e} ^ {\mathrm{i} \theta} \frac {z - z _ {0}}{z - z _ {0}}\tag{6.44}
$$

其中 $\theta$ 为实数， $z_{0} \in \{z; \operatorname{Im}(z) > 0\}$ .

(2°) 将单位圆内部 $\{z; |z| < 1\}$ 映射成单位圆内部 $\{w; |w| < 1\}$ ，且使点 $z_{0} \in \{z; |z| < 1\}$ 映射成单位圆圆心 w = 0 的

分式线性映射的一般形式是

$$
w = \mathrm{e} ^ {i \theta} \frac {z - z _ {0}}{1 - \overline {{z _ {0}}} z}\tag{6.45}
$$

其中 $z_0 \in \{z; |z| < 1\}$ , $\theta$ 为实数.

例12 映射 $w = \frac{\mathrm{e}^z - \mathrm{i}}{\mathrm{e}^z + \mathrm{i}}$ 将 $Z$ 平面上的水平带域 $D = \{x + \mathrm{i}y; 0 < y < \pi\}$ 映射成 $W$ 平面上什么区域？

解 映射 $w = \frac{\mathrm{e}^z - \mathrm{i}}{\mathrm{e}^z + \mathrm{i}}$ 是指数映射 $\zeta = \mathrm{e}^z$ 与分式线性映射 $w = \frac{\zeta - \mathrm{i}}{\zeta + \mathrm{i}}$ 的复合映射. $\zeta = \mathrm{e}^z$ 将 $Z$ 平面上的水平带域 $D = \{x + \mathrm{i}y; 0 < y < \pi\}$ 映射成 $\zeta$ 平面的上半平面 $D_1 = \{\zeta; \operatorname{Im}(\zeta) > 0\}$ ; 而由(6.44)式知, $w = \frac{\zeta - \mathrm{i}}{\zeta + \mathrm{i}}$ 将 $\zeta$ 平面的上半平面 $D_1$ 映射成 $W$ 平面的单位圆内部 $G = \{w; |w| < 1\}$ , 且把上半平面内一点 $\zeta_0 = \mathrm{i}$ 映射为单位圆的圆心 $w_0 = 0$ . 所以, $w = \frac{\mathrm{e}^z - \mathrm{i}}{\mathrm{e}^z + \mathrm{i}}$ 将 $Z$ 平面上带域 $D = \{x + \mathrm{i}y; 0 < y < \pi\}$ 映射成 $W$ 平面的单位圆内部 $G = \{w; |w| < 1\}$ (见图6-19).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/d41e143fc8b7915088069d75efc959783aedf720a2ad411fd3c0579a4bcf334c.jpg)



图6-19 映射 $w = \frac{\mathrm{e}^z - \mathrm{i}}{\mathrm{e}^z + \mathrm{i}}$


例13 映射 $w = f(z) = \ln \left(\frac{1 + z}{1 - z}\right)$ 将一个单位圆内部 $D = \{z; |z| < 1\}$ 映射成什么区域？

解 映射 $w = f(z) = \ln \left(\frac{1 + z}{1 - z}\right)$ 实际上是分式线性映射 $\zeta =$ 

$\frac{1 + z}{1 - z}$ 与对数主支映射 $w = \ln \zeta$ 的复合映射.

映射 $\zeta = \frac{1 + z}{1 - z}$ 将 $Z$ 平面上圆周曲线 $C = \{z; |z| = 1\}$ 上的一点 $z_0 = 1$ 映射成 $\zeta$ 平面上的 $\zeta_0 = \infty; z_1 = -1$ 映射为 $\zeta_1 = 0$ , 所以 $C$ 的象曲线 $l_1$ 是过原点 $\zeta_1 = 0$ 的直线. 再取 $z_2 = i$ , 它的象点 $\zeta_2 = \frac{1 + i}{1 - i} = i$ , 所以 $l_1$ 是 $\zeta$ 平面上的虚轴. 在 $D$ 的内部取 $z_3 = 0$ , 它的象点 $\zeta_3 = 1$ 落在 $D$ 的象区域 $D_1$ 中, 所以经映射 $\zeta = \frac{1 + z}{1 - z}$ 后, $Z$ 平面上的 $D = \{z; |z| < 1\}$ 被映射为 $\zeta$ 平面上的右半平面 $D_1 = \{\zeta; \operatorname{Re}(\zeta) > 0\}$ 或写成 $D_1 = \left\{\zeta = \rho e^{i\varphi}; \rho > 0 \text{与} -\frac{\pi}{2} < \varphi < \frac{\pi}{2}\right\}$ . 其中 $|\zeta| = \rho > 0, \arg(\zeta) \in \left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ . $w = \ln \zeta = \ln |\zeta| + \mathrm{i} \arg(\zeta)$ 将 $\zeta$ 平面上的区域 $D_1$ 映射为 $W$ 平面上的区域 (见图6-20)

$$
G = \left\{u + \mathrm{i} v; - \infty <   u <   + \infty \text {与} - \frac {\pi}{2} <   v <   \frac {\pi}{2} \right\}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/13d85cf928eaa71ddd0e4217fd5898ab11aa448e7b819bb518d97a09b2d111b3.jpg)



图6-20 映射 $w = \ln \left(\frac{1 + z}{1 - z}\right)$


## 【思考题及解答】

1. 设函数 $w = f(z)$ 在区域 $D$ 内解析，且对于 $z_0 \in D$ ，有 $f'(z_0) \neq 0$ ，请说

明它的几何意义.

答 因为 $f'(z_0) = |f'(z_0)| \mathrm{e}^{\mathrm{i}\arg f'(z_0)}$ ，所以 $f'(z_0) \neq 0$ 即为 $|f'(z_0)| \neq 0$ . 它表明：

(1) 映射 $w = f(z)$ 将经过点 $z_{0}$ 处的很短的曲线段映射为过象点 $w_{0} = f(z_{0})$ 处伸缩了 $\left|f'(z_{0})\right|$ 倍的曲线段；

(2) 映射 $w = f(z)$ 使过 $z_0$ 点的任意两条连续曲线之间的夹角大小与方向经映射后，使得过点 $w_0 = f(z_0)$ 的两条象曲线之间的夹角大小与方向保持不变，即在导数不为零处映射具有伸缩率不变性及保角性.

2. 黎曼映射定理也可以叙述为：设 $D$ 是单连通区域 $(D \neq \mathfrak{C})$ ，则存在着唯一的双向保角映射 $w = f(z)$ ，它把 $D$ 映射为单位圆内部，且对于任意固定的 $z_0 \in D$ ，满足 $f(z_0) = 0, f'(z_0) > 0$ 。为什么？

答 我们且看黎曼映射定理(定理6.3)的叙述为：设 $D$ 与 $G$ 是两个不同于复平面 $\mathfrak{C}$ 的单连通区域（或者说边界多于一点的单连通区域），任取 $z_0 \in D$ ， $w_0 \in G, \alpha \in (-\pi, \pi]$ ，则存在着唯一从 $D$ 到 $G$ 的保角映射 $w = f(z)$ ，使得 $w_0 = f(z_0)$ ， $\arg f'(z_0) = \alpha$ 。现在我们通过逆映射与复合映射来实现这两种叙述方式的转化。

设有单连通区域 $D(D \neq \mathfrak{C})$ 与单位圆域 $D_{1} = \{\zeta; |\zeta| < 1\}$ , 取 $z_{0} \in D$ , $0 \in D_{1}$ 与 $\alpha = 0$ . 由此处所叙述的黎曼映射定理可知, 存在唯一从 $D$ 到 $D_{1}$ 的双向保角映射, $\zeta = f(z)$ 使 $0 = f(z_{0})$ , $\arg f'(z_{0}) = 0$ (即 $f'(z_{0}) > 0$ ).

同样，对于单连通区域 $G(G \neq \mathfrak{C})$ 与单位圆域 $D_{1}$ ，取 $w_{0} \in G; 0 \in D_{1}$ 与 $\alpha \in (-\pi, \pi]$ ，则同上面一样的道理，存在唯一从 $G$ 到 $D_{1}$ 的双向保角映射 $\zeta = g(w)$ ，使 $0 = g(w_{0}), \arg g'(w_{0}) = -\alpha.$ 

现在可知对于单连通区域 $D$ 与 $G$ (都不是 $\mathfrak{C}$ ), 任取 $z_0 \in D$ , $w_0 \in G, \alpha \in (-\pi, \pi]$ , 则必存在着唯一的从 $D$ 到 $G$ 的双向保角映射 $w = g^{-1}[f(z)]$ (因为 $\zeta = g(w)$ 是 $G$ 到 $D_1$ 双向保角映射, 所以其逆映射 $w = g^{-1}(\zeta)$ 是 $D_1$ 到 $G$ 的双向保角映射, 而 $\zeta = f(z)$ 是由 $D$ 到 $D_1$ 的双向保角映射, 所以其复合映射 $w = g^{-1}[f(z)]$ 是 $D$ 到 $G$ 的双向保角映射), 因为 $\frac{\mathrm{d}w}{\mathrm{d}z} = \frac{\mathrm{d}g^{-1}}{\mathrm{d}\zeta} \cdot \frac{\mathrm{d}f}{\mathrm{d}z} = \frac{1}{\frac{\mathrm{d}g}{\mathrm{d}w}} f'(z)$ , 又因为 $f'(z_0) > 0$ ,

$\arg \left(\frac{\mathrm{d}w}{\mathrm{d}z}\right|_{x = z_0}) = -\arg g'(w_0) = \alpha$ ，所以有

$$
w _ {0} = g ^ {- 1} \left[ f (z _ {0}) \right], \quad \arg \{g ^ {- 1} f (z) \} _ {z = z _ {0}} ^ {\prime} = a
$$

这就由该处关于黎曼映射定理的叙述转为定理6.3的叙述，其本质是一致的（见图6-21）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/9a9f32ffe08129c1c3ae15043850c51f2c6e79047f5ab359fe376a6abadc9cd4.jpg)



图6-21


3. 试说明映射 $f(z) = z^2$ 在 $z = 0$ 处是不保角的？

答 映射 $w = f(z) = z^2$ 在全平面 $\mathfrak{C}$ 上解析. 因为 $f'(z) = 2z (z \in \mathfrak{C})$ , 在 $z = 0$ 处有 $f'(0) = 0$ , 所以 $f(z) = z^2$ 在 $z = 0$ 处是不保角的.

我们可以观察到：过 $z$ 平面上 $z = 0$ 的两条半射线

$$
\begin{array}{l} l _ {1}: \{z = r e ^ {i \theta} \mid 0 <   r <   + \infty , \theta = 0 \} \\ l _ {2}: \{z = r e ^ {i \theta} \mid 0 <   r <   + \infty , \theta = \theta_ {0} \} \end{array}
$$

它们之间的夹角为 $\theta_0$ 经过映射 $w = f(z) = z^2$ 后， $(w = z^2 = r^2 e^{i\varphi} = \rho e^{i\varphi} (\rho = r^2, \varphi = 2\theta))$ 成为 $W$ 平面上过象点 $w = 0$ 的两条半射线

$$
\begin{array}{l} L _ {1}: \{w = \rho e ^ {i \varphi}; 0 <   \rho <   + \infty , \varphi = 0 \} \\ L _ {2}: \{w = \rho e ^ {i \varphi}; 0 <   \rho <   + \infty , \varphi = 2 \theta_ {0} \} \end{array}
$$

它们在 w = 0 处的夹角为 $2\theta_{0}$ ，因此在 $f'(z_{0}) = 0$ 处，映射不具备保角性（见图 6-22）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/7f5156afc83d2de71cf6dae844f23d4b308746ea61a44fd9e6ebe75cad48de7f.jpg)



图6-22


4. 整线性映射为什么具有保圆性？

答 因为整线性函数 $w = az + b$ ( $a, b$ 为常数, $a = ke^{\mathrm{i}a} \neq 0$ ) 在全平面 $\mathfrak{C}$ 上解析, 且有 $w'(z) = a \neq 0$ ( $z \in \mathfrak{C}$ ), 所以由定理6.1知, 整线性映射是保角映射. 它是经伸缩、旋转、平移诸映射复合而成的, 它将 $Z$ 平面上的圆周曲线映射为 $W$ 平面上的圆周曲线, 因此具有保圆性.

5. 请描绘出下述各点 $z_{1} = \frac{1}{2}\mathrm{e}^{\mathrm{i}\theta_{0}}, z_{2} = 1 + \mathrm{i}, z_{3} = \frac{1}{2}(1 - \mathrm{i}), z_{4} = -1 + \sqrt{3}\mathrm{i}$ 在映射 $w = \frac{1}{z}$ 下象点的位置.

解 在映射 $w = \frac{1}{z}$ 下，点 $z_{i}$ 的象点 $w_{i}$ 分别为（见图6-23）：

$$
z _ {1} = \frac {1}{2} \mathrm{e} ^ {\mathrm{i} \theta_ {0}} \longrightarrow w _ {1} = 2 \mathrm{e} ^ {- \mathrm{i} \theta_ {0}};
$$

$$
z _ {2} = 1 + \mathrm{i} \longrightarrow w _ {2} = \frac {1}{2} (1 - \mathrm{i});
$$

$$
z _ {3} = \frac {1}{2} (1 - \mathrm{i}) \longrightarrow w _ {3} = 1 + \mathrm{i};
$$

$$
z _ {4} = - 1 + \sqrt {3} \mathrm{i} \longrightarrow w _ {4} = - \frac {1}{4} (1 + \sqrt {3} \mathrm{i}).
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/ba45e927c32b7368003a681a8f55ac8520c04b71fdc8dded3540a20e0712fb16.jpg)


6. 请描绘出在映射 $w = \frac{1}{z}$ 下， $W$ 平面上两条正交直线 $u = 1, v = 2$ 在 $Z$ 平面上的象原曲线.


图6-23


解 根据映射 $w = \frac{1}{z}$ ，设 $z = x + iy$ ， $w = u + iv$ ，则

$$
w = u + \mathrm{i} v = \frac {1}{x + \mathrm{i} y} = \frac {x - \mathrm{i} y}{x ^ {2} + y ^ {2}} = \frac {x}{x ^ {2} + y ^ {2}} - \mathrm{i} \frac {y}{x ^ {2} + y ^ {2}}
$$

$$
\therefore u = \frac {x}{x ^ {2} + y ^ {2}}, v = - \frac {y}{x ^ {2} + y ^ {2}}.
$$

W 平面上的正交直线 $L_{1}: u=1$ 与 $L_{2}: v=2$ 的象原曲线满足

$$
\frac {x}{x ^ {2} + y ^ {2}} = 1; - \frac {y}{x ^ {2} + y ^ {2}} = 2
$$

即为

$$
l _ {1}: \left(x - \frac {1}{2}\right) ^ {2} + y ^ {2} = \left(\frac {1}{2}\right) ^ {2}; l _ {2}: x ^ {2} + \left(y + \frac {1}{4}\right) ^ {2} = \left(\frac {1}{4}\right) ^ {2}
$$

它们是两个正交的圆周曲线(见图 6-24).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/227a4cc0bbdd047c5bf3754a7f2b9313786e4eb921cd61adf06aeb4c435e6ef0.jpg)



图6-24


7. 区域 $D = \left\{z; 0 < \arg z < \frac{\pi}{2}, |z| < 1\right\}$ 在映射 $w = z^4$ 下的象区域是 $W$ 平面的单位圆内部 $G = \{w; |w| < 1\}$ 吗？

答 不是. 在 $w = z^4$ 的映射下, 区域 $D$ 的象区域应该是 $W$ 平面上挖去[0, 1) 直线段的有裂痕的单位圆内部: $\{w = \rho e^{i\varphi}; 0 < \varphi < 2\pi, \rho < 1\}$ (见图6-25).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/488cefc7ae5d6b25aabea07f0831a88026ae70eeb09fadbe7b1c16ae87e3a965.jpg)



图6-25


因为对于映射 $w = z^4$ ，设 $z = r\mathrm{e}^{\mathrm{i}\theta}$ ， $w = \rho \mathrm{e}^{\mathrm{i}\varphi}$ ，则 $\rho \mathrm{e}^{\mathrm{i}\varphi} = r^4\mathrm{e}^{\mathrm{i}4\theta}\Rightarrow \rho = r^4$ ， $\varphi = 4\theta$ ，于是Z平面上区域

$$
D = \left\{z; 0 <   \arg z <   \frac {\pi}{2}, | z | <   1 \right\}, \text {即} D = \left\{r e ^ {i \theta}; 0 <   \theta <   \frac {\pi}{2}, r <   1 \right\}
$$

经过映射 $w = z^4$ 后成为 $W$ 平面上区域

$$
G = \{\rho e ^ {i \varphi}; 0 <   \varphi <   2 \pi , \rho <   1 \}
$$

8. 请描绘带域 $D = \{z; \operatorname{Re} z > 0, 0 < \operatorname{Im} z < \pi\}$ 中与实轴、虚轴平行的正交直线网在映射 $w = e^z$ 下的象曲线族.

解 对映射 $w = \mathrm{e}^z$ ，设 $z = x + \mathrm{i}y$ ， $w = u + \mathrm{i}v$ ，则

$$
w = \mathrm{e} ^ {z} = \mathrm{e} ^ {x + \mathrm{i} y} = \mathrm{e} ^ {x} \cdot \mathrm{e} ^ {\mathrm{i} y}
$$

因为 $|w| = e^x$ ， $\operatorname {Arg}w = y$ ，又因为 $u + \mathrm{i}v = w = \mathrm{e}^z = \mathrm{e}^{x + iy} = \mathrm{e}^x\cos y + \mathrm{i}\mathrm{e}^x\sin y,$ 所以

$$
u = \mathrm{e} ^ {x} \cos y, v = \mathrm{e} ^ {x} \sin y, u ^ {2} + v ^ {2} = (\mathrm{e} ^ {x}) ^ {2}
$$

Z 平面上的半带域 $D=\{z; Rez>0, 0<Imz<\pi\}$ 亦即 $D=\{x+iy; x>0, 0<y<\pi\}$ （见图 6-26）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/13b7d8b51f50acc2ca77edcfaa06cfc979fb59bc16a119661828c37e998d568b.jpg)



图6-26


(1) Z 平面上平行于虚轴的直线：

$$
\{x + \mathrm{i} y; x = x _ {0} > 0, 0 <   y <   \pi \}
$$

在 W 平面上的象曲线是以原点为中心、半径大于 1 的上半平面内的圆周曲线：

$$
\{w; | w | = \mathrm{e} ^ {x _ {0}} > 1, 0 <   \arg w <   \pi \}
$$

(2) Z 平面上平行于实轴的直线

$$
\{x + \mathrm{i} y; 0 <   y = y _ {0} <   \pi , x > 0 \}
$$

在 $W$ 平面上的象曲线是幅角为 $y_0$ 、模 $|w|$ 从1到 $+\infty$ 的半射线

$$
\{w = u + \mathrm{i} v; 1 <   | w | <   + \infty , \arg w = y _ {0} \}
$$

由此可见，映射 $w = \mathrm{e}^z$ 将 $Z$ 平面上的半带域 $D = \{z; \operatorname{Re} z > 0, 0 < \operatorname{Im} z < \pi\}$ 映射成 $W$ 平面上的上半单位圆外部 $G$ 。在 $D$ 内平行于虚轴的直线段映射成 $G$ 内的同心的半圆周曲线段（中心在原点、半径大于1）；在 $D$ 内平行于实轴的直线族映射成 $G$ 内幅角自0到 $\pi$ 、模自1到 $+\infty$ 的半射线族. 这两族象曲线也是正交的（见图6-26）.

9. 分式线性映射是哪些映射的复合映射?请写出复合关系式.

解 因为分式线性映射 $w = \frac{az + b}{cz + d}$ $(ad - bc \neq 0)$ 可表示为

$$
w = \frac {a}{c} + \frac {b c - a d}{c} \cdot \frac {1}{c z + d}
$$

所以可以将它看成是 $w_{1} = cz + d$ （整线性映射）、 $w_{2} = \frac{1}{w_{1}}$ （倒数映射）、 $w_{3} = \frac{a}{c} + \frac{bc - ad}{c} w_{2}$ （整线性映射）的复合映射.

10. 在分式线性映射下说明两区域之间点的对应最多只可能有两个不动点，除非它是一个恒等映射。（使 $f(z_0) = z_0$ 的点 $z_0$ 称为 $f(z)$ 的不动点）

证 我们只需证明在分式线性映射下两个区域之间点的对应. 若有三个不动点时, 则该映射必为恒等映射 $w = f(z) \equiv z$ .

设有 $Z$ 平面上区域 $D$ 和 $W$ 平面上区域 $G$ . 我们知道两区域之间任意给定三对点的对应可以唯一地确定一个分式线性映射 $w = f(z)$ . 设 $z_{k} \in D (k = 1, 2, 3)$ 对应 $w_{k} \in G (k = 1, 2, 3)$ , 则 $w = f(z)$ 的表达式可由下面比式

$$
\frac {w - w _ {1}}{w - w _ {2}} \cdot \frac {w _ {3} - w _ {2}}{w _ {3} - w _ {1}} = \frac {z - z _ {1}}{z - z _ {2}} \cdot \frac {z _ {3} - z _ {2}}{z _ {3} - z _ {1}}
$$

给出.

不妨设 $z_{k}$ ( $k = 1,2,3$ ) 是三个不动点，亦即 $w_{k} = f(z_{k}) = z_{k}$ （ $k = 1,2,3$ ），则上式可转化为 $\frac{w - z_1}{w - z_2} \cdot \frac{z_3 - z_2}{z_3 - z_1} = \frac{z - z_1}{z - z_2} \cdot \frac{z_3 - z_2}{z_3 - z_1}$ ，化简得 $w = f(z) \equiv z$ ，即恒等映射。证毕。

11. 两条相交圆弧(或一圆弧一直线段)所围的区域,在分式线性映射下,什么时候(1)仍被映射为两圆弧所围的区域?(2)被映射为相交于一有限点(或原点)的两条半射线所界的角域?

答（1）如果两相交圆弧(或一圆弧一直线段)上的点在分式线性映射下无一映射到无穷远点 $\infty$ ，那么它们的象曲线仍为两相交圆弧(或一圆弧一直线段)，它们所围的象区域仍为有界区域.

(2) 如果两相交圆弧(或一圆弧一直线段)上某个交点在分式线性映射下被映射为无穷远点, 另一交点被映射成原点(或某个有限点), 那么两相交圆弧(或一圆弧一直线段)的象曲线为相交于原点(或某个有限点)的两条半射线,两条相交圆弧(或一圆弧一直线段)所围区域的象区域就是相交于原点(或某个有限点)的两条半射线所围的角形区域,它是一个无界区域.

12. 如果把角域映射为角域(张角放大或缩小)，一般采用什么保角映射？如果把带域映射为角域、角域映射为带域，一般又采用什么保角映射？

答（1）将角域映射为角域(张角放大或缩小)，一般采用幂函数映射；

(2) 将带域映射为角域, 一般采用指数函数映射; 将角域映射为带域, 一般采用对数函数映射.

13. 能否找到一个保角映射，将区域 $A = \{z; 1 < |z| < 2\}$ 保角且双向地映射到区域 $B = \{w; 0 < \text{Re}w < 1\}$ 中去？如果存在，请写出函数；如果不能，请说明理由。

答 不能. 因为区域 $B = \{w; 0 < \mathrm{Re}w < 1\}$ 虽是单连通区域, 但区域 $A = \{z; 1 < |z| < 2\}$ 却为多连通区域, 而它不符合黎曼映射定理的条件, 所以不能找到这样一个保角映射.

## 【习题及解答】

1. 设光滑曲线在过 $z = 1 + \mathrm{i}$ 点处的切线与 $Ox$ 轴正向夹角为 $\frac{\pi}{6}$ , 问通过映射 $w = z^2$ 后, 其象曲线在 $z = 1 + \mathrm{i}$ 象点处的切线与 $Ou$ 轴正向的夹角是多少?

解 映射 $w = f(z) = z^2$ 将 $z_0 = 1 + \mathrm{i}$ 映射为点 $w_0 = (1 + \mathrm{i})^2 = 2\mathrm{i}, f'(z) = 2z (z \in \mathfrak{C}), f'(1 + \mathrm{i}) = 2(1 + \mathrm{i}) = 2\sqrt{2}\mathrm{e}^{\frac{\pi}{4}\mathrm{i}}, \arg f'(1 + \mathrm{i}) = \frac{\pi}{4}$ , 已知 $\theta_0 = \frac{\pi}{6}$ , 所以 $\varphi_0 = \theta_0 + \arg f'(1 + \mathrm{i}) = \frac{\pi}{6} + \frac{\pi}{4} = \frac{5\pi}{12}$ .

象曲线在过象点 $w_0 = 2\mathrm{i}$ 处的切线与 $Ou$ 轴正向夹角为 $\frac{5\pi}{12}$ .

2. 在映射 $w = \mathrm{i}z$ 下，下列图形被映射成什么图形？

(1) 以 $z_{1} = \mathrm{i}, z_{2} = -1, z_{3} = 1$ 为顶点的三角形；

(2) 闭圆域： $\{z; |z-1| \leqslant 1\}$ .

解 映射 $w = \mathrm{i}z = \mathrm{e}^{\frac{x}{2}\mathrm{i}}z$ 实际上是一个向逆时针方向旋转 $\frac{\pi}{2}$ 的旋转映射，所以

(1) 以 $z_{1} = \mathrm{i}, z_{2} = -1, z_{3} = 1$ 为顶点的三角形被映射成以 $w_{1} = -1, w_{2} = -\mathrm{i}, w_{3} = \mathrm{i}$ 为顶点的三角形（见图6-27）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/ccefb695876acda837026ffb3140ce186154708f6a265c330aa2fad6a279fd8d.jpg)



图6-27


(2) 闭圆域 $\{z; |z-1| \leqslant 1\}$ 被映射成闭圆域 $\{w; |w-i| \leqslant 1\}$ (见图6-28).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/3075822ad2f43151e0efd8621b4973557a170a4daadcd62ee9cf1bbeaa051277.jpg)



图6-28


3. 证明：在映射 $w = \mathrm{e}^{\mathrm{i}x}$ 下， $x = C_1$ 与 $y = C_2$ 两直线分别被映射成 $v = u\tan C_1, u^2 + v^2 = \mathrm{e}^{-2C_2}$ .

证 对映射 $w = \mathrm{e}^{\mathrm{i}x}$ , 设 $z = x + \mathrm{i}y$ , $w = u + \mathrm{i}v$ , 则

$$
w = u + \mathrm{i} v = \mathrm{e} ^ {\mathrm{i} (x + \mathrm{i} y)} = \mathrm{e} ^ {- y + \mathrm{i} x} = \mathrm{e} ^ {- y} (\cos x + \mathrm{i} \sin x),
$$

$$
\left\{ \begin{array}{l} u = \mathrm{e} ^ {- y} \cos x \\ v = \mathrm{e} ^ {- y} \sin x \end{array} \right. \Rightarrow \quad \left\{ \begin{array}{l} u ^ {2} + v ^ {2} = \mathrm{e} ^ {- 2 y}, \\ v = u \tan x. \end{array} \right.
$$

直线 $x=C_{1}$ ( $-\infty<y<+\infty$ ) 被映射成 $v=utanC_{1}$ ;

直线 $y = C_{2}(-\infty < x < +\infty)$ 被映射成 $u^{2} + v^{2} = \mathrm{e}^{-2C_{2}} = (\mathrm{e}^{-C_{2}})^{2}$ （见图6-29）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/ca8509ad19bc2a63321fa886d896e1142d95e64f148aef9c12f547da7f280312.jpg)



图6-29


4. 下列区域或曲线在指定的映射下映射成什么区域或曲线？

(1) $\{z; \operatorname{Re} z > 0\}$ 与 $w = \mathrm{i} z + \mathrm{i}$ ;

(2) $\{z; \operatorname{Im} z > 0\}$ 与 $w = (1 + \mathrm{i})z$ ;

(3) $\{z; \operatorname{Re} z > 0, 0 < \operatorname{Im} z < 2\}$ 与 $w = \mathrm{i} z + 1$ ;

(4) 直线 $\alpha x + \beta y + \gamma = 0$ ( $\alpha, \beta, \gamma$ 为实数，且 $\alpha, \beta$ 不同时为零) 与 $w = \frac{1}{z}$ ;

(5) 圆周曲线 $x^{2} + y^{2} + 2x + 2y + 1 = 0$ 与 $w = \frac{1}{z}$ ;

(6) $\{z; \operatorname{Re} z > 0, 0 < \operatorname{Im} z < 1\}$ 与 $w = \frac{1}{z}$ .

解（1）对映射 $w = \mathrm{i}z + \mathrm{i}$ ，设 $z = x + \mathrm{i}y$ ， $w = u + \mathrm{i}v$ ，则

$$
w = u + \mathrm{i} v = \mathrm{i} (x + \mathrm{i} y) + \mathrm{i} = - y + \mathrm{i} (1 + x),
$$

$$
\left\{ \begin{array}{l} u = - y \\ v = 1 + x \end{array} \right.
$$

区域 $\{z;Rez>0\}$ 即为 $\{x+iy;x>0\}$ . 因为 $x>0\Rightarrow v=1+x>1$ , 所以映射 $w=iz+i$ 将区域 $\{z;Rez>0\}$ 映射成区域 $\{w;Imw>1\}$ .

事实上，可将映射 $w = \mathrm{i}z + \mathrm{i} = \mathrm{e}^{\frac{\pi}{2}\mathrm{i}}z + \mathrm{i}$ 分解为两个映射： $w_{1} = \mathrm{e}^{\frac{\pi}{2}\mathrm{i}}z$ （旋转 $\frac{\pi}{2}$ 角的旋转映射）与平移映射 $w = w_{1} + \mathrm{i}$ （向虚轴正向平移1）的复合映射（见图6-30).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/4416fbdf88ea023c03346656a6114ad6d4beeb97d051bd9047cfa8ce8f6fceed.jpg)



图6-30 $w = \mathrm{i}z + \mathrm{i}$


(2) 对映射 $w = (1 + \mathrm{i})z$ ，设 $z = x + \mathrm{i}y, w = u + \mathrm{i}v$ ，则

$$
w = u + \mathrm{i} v = (1 + \mathrm{i}) (x + \mathrm{i} y) = x - y + \mathrm{i} (x + y)
$$

$$
\left\{ \begin{array}{l l} u = x - y \\ v = x + y \end{array} \right. \Rightarrow v - u = 2 y, y > 0 \Rightarrow v - u > 0.
$$

所以映射 $w = (1 + \mathrm{i})z$ 将 $Z$ 平面上区域 $\{z; \operatorname{Im} z > 0\}$ ，即 $\{x + \mathrm{i}y; y > 0\}$ 映射成 $W$ 平面上区域 $\{u + \mathrm{i}v; v > u\}, \{w: \operatorname{Im} w > \operatorname{Re} w\}$ （见图6-31）.

（事实上，将映射 $w = (1 + \mathrm{i})z$ 写成 $w = \sqrt{2}\mathrm{e}^{\frac{\pi}{4}\mathrm{i}}z$ 的形式后．可知它是经过一个放大 $\sqrt{2}$ 倍与旋转 $\frac{\pi}{4}$ 角的复合映射）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/2149f9078860dcbc6ee07dbd8cc2b399009a027909a2d6183873488f2f7055da.jpg)



图6-31 $w = (1 + \mathrm{i})z$


(3) 对映射 $w=i z+1$ ，设 $z=x+iy$ ， $w=u+iv$ ，则

$u + \mathrm{i}v = \mathrm{i}(x + \mathrm{i}y) + 1 = 1 - y + \mathrm{i}x,\quad$ 所以 $\left\{ \begin{array}{l}u = 1 - y\\ v = x \end{array} \right.$ 

由 $x > 0 \Rightarrow v > 0, 0 < y < 2 \Rightarrow -1 < u = 1 - y < 1$ ，所以映射 $w = \mathrm{i}z + 1$ 将 $Z$ 平面上区域 $\{z; \operatorname{Re} z > 0, 0 < \operatorname{Im} z < 2\}$ （即 $\{x + \mathrm{i}y; x > 0, 0 < y < 2\}$ ）映射成 $W$ 平面上的区域 $\{u + \mathrm{i}v; -1 < u < 1, v > 0\}$ （即 $\{w; -1 < \operatorname{Re} w < 1, \operatorname{Im} w > 0\}$ ）（见图6-32）。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/3f971fc0a3c81b353c7dd8a93b71fcd7d5f6417a728f702ff0cba5b4a9826f04.jpg)



图6-32 $w = \mathrm{i}z + 1$


(4) 对映射 $w=\frac{1}{z}$ ，令 $z=x+iy, w=u+iv$ ，其逆映射为

$$
z = \frac {1}{w}, x + \mathrm{i} y = \frac {1}{u + \mathrm{i} v} = \frac {u - \mathrm{i} v}{u ^ {2} + v ^ {2}}
$$

$$
\left\{ \begin{array}{l} x = \frac {u}{u ^ {2} + v ^ {2}} \\ y = - \frac {v}{u ^ {2} + v ^ {2}} \end{array} \right.
$$

由 $\alpha x + \beta y + \gamma = 0\Rightarrow \frac{\alpha u}{u^2 + v^2} -\frac{\beta v}{u^2 + v^2} +\gamma = 0\Rightarrow \gamma (u^2 +v^2) + \alpha u - \beta v = 0$ ，所

以，映射 $w = \frac{1}{z}$ ，将 $Z$ 平面上的直线 $\alpha x + \beta y + \gamma = 0$ ( $\alpha, \beta, \gamma$ 为实数，且 $\alpha, \beta$ 不同时为零) 映射成 $W$ 平面上的广义圆（圆周曲线或直线）

$$
\gamma (u ^ {2} + v ^ {2}) + \alpha u - \beta v = 0
$$

(5) Z 平面上的圆周曲线 $x^{2} + y^{2} + 2x + 2y + 1 = 0$ [或可写为 $(x + 1)^{2} + (y + 1)^{2} = 1$ ，或 $\{z; |z + (1 + i)| = 1\}$ ] 在映射 $w = \frac{1}{z}$ 下的象曲线为圆周曲线：

$$
\frac {u ^ {2}}{(u ^ {2} + v ^ {2}) ^ {2}} + \frac {v ^ {2}}{(u ^ {2} + v ^ {2}) ^ {2}} + \frac {2 u}{u ^ {2} + v ^ {2}} - \frac {2 v}{u ^ {2} + v ^ {2}} + 1 = 0
$$

即 $u^2 + v^2 + 2u - 2v + 1 = 0$ ，所以映射圆周曲线为 $\{w = u + \mathrm{i}v; (u + 1)^2 + (v - 1)^2 = 1\}$ 或 $\{w; |w - (-1 + \mathrm{i})| = 1\}$ （见图6-33）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/c0a852330532df247df4d1a8b5117dc4062b38217ce91116877911c2f415a863.jpg)



图6-33


(6) Z 平面上区域 $D=\{z; Rez>0$ 与 $0<Imz<1\}$ (或 $D=\{x+iy; x>0$ 与 $0<y<1\}$ ), 由

$$
x > 0 \Rightarrow x = \frac {u}{u ^ {2} + v ^ {2}} > 0 \Rightarrow u > 0
$$

$$
0 <   y <   1 \Rightarrow 0 <   y = \frac {- v}{u ^ {2} + v ^ {2}} <   1 \Rightarrow v <   0, u ^ {2} + v ^ {2} + v > 0,
$$

$$
u ^ {2} + \left(v + \frac {1}{2}\right) ^ {2} > \left(\frac {1}{2}\right) ^ {2}
$$

知：在映射 $w = \frac{1}{z}$ 下， $Z$ 平面上区域 $D = \{x + \mathrm{i}y; x > 0$ 与 $0 < y < 1\}$ 映射为 $W$ 平面上区域 $G = \left\{u + \mathrm{i}v; u > 0, v < 0, u^2 + \left(v + \frac{1}{2}\right)^2 > \left(\frac{1}{2}\right)^2\right\}$ 或 $G = \left\{w; \operatorname{Re} w > 0, \operatorname{Im} w < 0, \text{且} \left|w + \frac{\mathrm{i}}{2}\right| > \frac{1}{2}\right\}$ （见图6-34）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/77a6677a632611cdf8e326b7f67cd8a7f03588f216a3651b32a94f7497308cf1.jpg)



图6-34


5. 求把上半平面映射成单位圆内部的分式线性映射 $w = f(z)$ ，且使

(1) $w(\mathrm{i}) = 0$ ， $\arg w^{\prime}(\mathrm{i}) = -\frac{\pi}{2}$ (2） $w(\mathrm{i}) = 0$ ， $w(-1) = 1$ 

解 由(6.44)式知,将上半平面映射成单位圆内部的分式线性映射的一般形式为

$$
w = \mathrm{e} ^ {i \theta} \cdot \frac {z - z _ {0}}{z - \overline {{z _ {0}}}}
$$

其中 $\theta$ 为实数， $z_{0} \in \{z; \operatorname{Im} z > 0\}$ .

(1) 已知 $w(i)=0$ ，所以有 $z_{0}=i,\quad\overline{z}_{0}=-i.$ 

$$
w = \mathrm{e} ^ {i \theta} \frac {z - \mathrm{i}}{z + \mathrm{i}}
$$

$$
w ^ {\prime} (z) = \mathrm{e} ^ {i \theta} \frac {(z + \mathrm{i}) - (z - \mathrm{i})}{(z + \mathrm{i}) ^ {2}} = \mathrm{e} ^ {i \theta} \frac {2 \mathrm{i}}{(z + \mathrm{i}) ^ {2}}
$$

$$
w ^ {\prime} (\mathrm{i}) = \mathrm{e} ^ {\mathrm{i} \theta} \frac {2 \mathrm{i}}{(2 \mathrm{i}) ^ {2}} = \frac {1}{2} \mathrm{e} ^ {\mathrm{i} (\theta - \frac {\pi}{2})}
$$

已知 $\arg w^{\prime}(\mathrm{i}) = -\frac{\pi}{2}$ 所以有 $\theta -\frac{\pi}{2} = -\frac{\pi}{2}\Rightarrow \theta = 0$ ，最后得到

$$
w = \frac {z - \mathrm{i}}{z + \mathrm{i}}
$$

(2) 已知 $w(\mathrm{i}) = 0$ ，所以有 $z_0 = \mathrm{i}$ ， $\overline{z_0} = -\mathrm{i}$ ， $w = \mathrm{e}^{\mathrm{i}\theta}\frac{z - \mathrm{i}}{z + \mathrm{i}}$ ，又已知

$$
w (- 1) = 1 \Rightarrow 1 = \mathrm{e} ^ {i \theta} \frac {- 1 - \mathrm{i}}{- 1 + \mathrm{i}} = \mathrm{e} ^ {i \theta} \frac {2 \mathrm{i}}{2} = \mathrm{e} ^ {\mathrm{i}} \left(^ {\theta + \frac {\pi}{2}}\right),
$$

所以有 $\theta +\frac{\pi}{2} = 0,\theta = -\frac{\pi}{2}$ ，最后得到

$$
w = \mathrm{e} ^ {- \frac {x}{2} \mathrm{i}} \frac {z - \mathrm{i}}{z + \mathrm{i}} \text {或} w = - \mathrm{i} \frac {z - \mathrm{i}}{z + \mathrm{i}}.
$$

6. 求将单位圆内部映射成单位圆内部的分式线性映射 $w = f(z)$ ，且使

(1) $w\left(\frac{1}{2}\right) = 0, \arg w'\left(\frac{1}{2}\right) = -\frac{\pi}{2};$ 

(2) $w\left(\frac{1}{2}\right) = 0, w(-1) = 1;$ 

(3) $w(0) = 0, \arg w'(0) = -\frac{\pi}{2}$ . 

解 由(6.45)式知, 将 $Z$ 平面上单位圆内部 $\{z; |z| < 1\}$ 映为 $W$ 平面上的单位圆内部 $\{w; |w| < 1\}$ 的分式线性映射的一般形式为

$$
w = \mathrm{e} ^ {\mathrm{i} \theta} \frac {z - z _ {0}}{1 - \overline {{z _ {0}}} z}
$$

其中 $\theta$ 为实数， $z_0 \in \{z; |z| < 1\}$ .

(1) 已知 $w\left(\frac{1}{2}\right)=0$ ，所以有 $z_{0}=\frac{1}{2}$ ， $\overline{z}_{0}=\frac{1}{2}$ ，

$$
w = \mathrm{e} ^ {\mathrm{i} \theta} \frac {z - \frac {1}{2}}{1 - \frac {1}{2} z} = \mathrm{e} ^ {\mathrm{i} \theta} \frac {2 z - 1}{2 - z}
$$

$$
w ^ {\prime} (z) = \mathrm{e} ^ {i \theta} \frac {2 (2 - z) + (2 z - 1)}{(2 - z) ^ {2}} = \mathrm{e} ^ {i \theta} \frac {3}{(2 - z) ^ {2}}
$$

$$
w ^ {\prime} \left(\frac {1}{2}\right) = \frac {4}{3} e ^ {i \theta}, \therefore \arg w ^ {\prime} \left(\frac {1}{2}\right) = \theta
$$

又已知 $\arg w' \left( \frac{1}{2} \right) = -\frac{\pi}{2}$ , 所以 $\theta = -\frac{\pi}{2}$ , 最后得到

$$
w = \mathrm{e} ^ {- \frac {\pi}{2} \mathrm{i}} \frac {2 z - 1}{2 - z} \quad \text {或} \quad w = - \mathrm{i} \frac {2 z - 1}{2 - z}.
$$

(2) 已知 $w\left(\frac{1}{2}\right) = 0$ ，所以有 $z_0 = \frac{1}{2}, \overline{z}_0 = \frac{1}{2} \Rightarrow w = e^{i\theta} \frac{2z - 1}{2 - z}$ . 又已知 $w(-1) = 1 \Rightarrow 1 = e^{i\theta} \frac{-2 - 1}{2 + 1} = -e^{i\theta} = e^{i(\theta + \pi)} \Rightarrow \theta + \pi = 0, \theta = -\pi$ ，最后得

$$
w = \mathrm{e} ^ {- \pi \mathrm{i}} \frac {2 z - 1}{2 - z} = \frac {2 z - 1}{z - 2}
$$

(3) 已知 $w(0) = 0$ ，所以有 $z_0 = 0, \overline{z}_0 = 0 \Rightarrow w = \mathrm{e}^{\mathrm{i}\theta} \frac{z}{1}$ ，

$$
w ^ {\prime} (z) = \mathrm{e} ^ {\mathrm{i} \theta}, w ^ {\prime} (0) = \mathrm{e} ^ {\mathrm{i} \theta}, \arg w ^ {\prime} (0) = \theta
$$

又已知 $\arg w'(0) = -\frac{\pi}{2} = \theta$ ，最后得

$$
w = - \mathrm{i} z.
$$

7. 试写出分式线性映射，它将 $z_{1}, z_{2}, z_{3}$ 依次映射为 $w_{1}, w_{2}, w_{3}$ . 已知：

(1) $z_{1} = 2, z_{2} = \mathrm{i}, z_{3} = -2; w_{1} = 1, w_{2} = \mathrm{i}, w_{3} = -1;$ 

(2) $z_{1} = 1, z_{2} = \mathrm{i}, z_{3} = -\mathrm{i}; w_{1} = 1, w_{2} = 0, w_{3} = -1.$ 

解（1）由(6.39)式知，在 $Z$ 平面与 $W$ 平面上各任意给定三个相异的对应点 $z_{1}, z_{2}, z_{3}$ 和 $w_{1}, w_{2}, w_{3}$ ，则存在唯一的分式线性映射 $w = f(z)$ ，其表达式由下式确定

$$
\frac {w - w _ {1}}{w - w _ {2}} \cdot \frac {w _ {3} - w _ {2}}{w _ {3} - w _ {1}} = \frac {z - z _ {1}}{z - z _ {2}} \cdot \frac {z _ {3} - z _ {2}}{z _ {3} - z _ {1}}
$$

已知 $z_{1} = 2\leftrightarrow w_{1} = 1,z_{2} = \mathrm{i}\leftrightarrow w_{2} = \mathrm{i},z_{3} = -2\leftrightarrow w_{3} = -1$ ，所以

$$
\frac {w - 1}{w - \mathrm{i}} \cdot \frac {- 1 - \mathrm{i}}{- 1 - 1} = \frac {z - 2}{z - \mathrm{i}} \cdot \frac {- 2 - \mathrm{i}}{- 2 - 2}
$$

再由 $\frac{w - 1}{w - \mathrm{i}} = \frac{z - 2}{z - \mathrm{i}}\cdot \frac{2 + \mathrm{i}}{4}\cdot \frac{2}{1 + \mathrm{i}} = \frac{z - 2}{z - \mathrm{i}}\cdot \frac{3 - \mathrm{i}}{4}$ 解之得

$$
w = \frac {- 3 z \mathrm{i} + 2}{z - 6 \mathrm{i}} (\text {或} w = \frac {3 z + 2 \mathrm{i}}{\mathrm{i} z + 6}).
$$

(2) 分式线性映射的一般形式 $w=\frac{az+b}{cz+d}$ 也可表示成

$$
w = k \frac {z - a}{z - \beta},
$$

其中 $k, \alpha, \beta$ 为三个独立的常数.

已知 $z_{1} = 1\leftrightarrow w_{1} = 1$ ， $z_{2} = \mathrm{i}\leftrightarrow w_{2} = 0$ ， $z_{3} = -\mathrm{i}\leftrightarrow w_{3} = -1$ ，所以有

$$
0 = k \frac {\mathrm{i} - \alpha}{\mathrm{i} - \beta} \Rightarrow \alpha = \mathrm{i} \Rightarrow w = k \frac {z - \mathrm{i}}{z - \beta}.
$$

再由

$$
\left\{ \begin{array}{l} 1 = k \frac {1 - \mathrm{i}}{1 - \beta} \\ - 1 = k \frac {- \mathrm{i} - \mathrm{i}}{- \mathrm{i} - \beta} \end{array} \Rightarrow \left\{ \begin{array}{l} \beta + k (1 - \mathrm{i}) = 1 \\ \beta + 2 k \mathrm{i} = - \mathrm{i} \end{array} \right. \right.
$$

解出 $\beta, k$ 

$$
k = \frac {1 + \mathrm{i}}{1 - 3 \mathrm{i}}, \quad \beta = 1 - k (1 - \mathrm{i}) = - \frac {1 + 3 \mathrm{i}}{1 - 3 \mathrm{i}}
$$

最后得到

$$
w = \frac {1 + \mathrm{i}}{1 - 3 \mathrm{i}} \frac {z - \mathrm{i}}{z + \frac {1 + 3 \mathrm{i}}{1 - 3 \mathrm{i}}} = \frac {(1 + \mathrm{i}) (z - \mathrm{i})}{(1 - 3 \mathrm{i}) z + (1 + 3 \mathrm{i})}
$$

或

$$
w = \frac {(1 + \mathrm{i}) (z - \mathrm{i})}{(1 + z) + 3 \mathrm{i} (1 - z)}.
$$

8. 试求 $Z$ 平面上的点 $-1, 1, i$ 依次映射为 $W$ 平面上的点 $\infty, 0, 1$ 的唯一分式线性映射，并问此映射将 $\{z; |z| < 1\}$ 映射为什么区域？

解 由分式线性映射的一般形式 $w = k\frac{z - \alpha}{z - \beta}$ （其中 $k, \alpha, \beta$ 为常数），得

$$
w _ {k} = k \frac {z _ {k} - \alpha}{z _ {k} - \beta} (k = 1, 2, 3),
$$

由 $z_{2} = 1 \leftrightarrow w_{2} = 0$ ，得 $0 = k\frac{1 - \alpha}{1 - \beta} \Rightarrow \alpha = 1$ ，所以 $w = k\frac{z - 1}{z - \beta}$ ；由 $z_{1} = -1 \leftrightarrow w_{1} = \infty$ ，则 $\infty = k\frac{-1 - 1}{-1 - \beta} \Rightarrow \beta = -1$ ，所以有 $w = k\frac{z - 1}{z + 1}$ ；由 $z_{3} = i \leftrightarrow w_{3} = 1$ ，则 $1 = k\frac{i - 1}{i + 1} = ki \Rightarrow k = -i.$ 

所以，所求的唯一分式线性映射为

$$
w = - \mathrm{i} \frac {z - 1}{z + 1}
$$

它的逆映射为 $z = -\frac{w - i}{w + i}$ ，因为

$$
\mid z \mid <   1 \Rightarrow \left| - \frac {w - i}{w + i} \right| <   1 \Rightarrow \mid w - i \mid <   \mid w + i \mid .
$$

所以，对于 $Z$ 平面上区域 $D = \{z; |z| < 1\}$ ，经映射后的象区域是复平面 $W$ 上凡与点 $\mathbf{i}$ 的距离小于与点 $(-i)$ 的距离的点的集合，也就是 $W$ 平面的上半平面 $\{w; \operatorname{Im} w > 0\}$ .

9. 试求将 $Z$ 平面上的点 $\infty, 0, 1$ 依次映射为 $W$ 平面上的点 $0, 1, \infty$ 的唯一分式线性映射，并问此映射将 $\{z; \operatorname{Im} z > 0\}$ 映射为 $W$ 平面上什么区域？

解 已知

$$
\left\{ \begin{array}{l} z _ {1} = \infty \leftrightarrow w _ {1} = 0 \\ z _ {2} = 0 \leftrightarrow w _ {2} = 1 \\ z _ {3} = 1 \leftrightarrow w _ {3} = \infty \end{array} \right.
$$

当 $z_{1} = \infty, w_{3} = \infty$ 时，三对点对应的唯一确定的分式线性映射可简化为

$$
\frac {w - w _ {1}}{w - w _ {2}} = \frac {z _ {3} - z _ {2}}{z - z _ {2}}
$$

所以有

$$
\frac {w - 0}{w - 1} = \frac {1 - 0}{z - 0} \Rightarrow \frac {w}{w - 1} = \frac {1}{z} \Rightarrow w = \frac {1}{1 - z}.
$$

因此，将 $Z$ 平面上的点 $\infty, 0, 1$ 依次映射为 $W$ 平面上的点 $0, 1, \infty$ 的唯一分式线性映射是 $w = \frac{1}{1 - z}$ .

它的逆映射为 $z = \frac{w - 1}{w}$ . 设 $z = x + \mathrm{i}y$ , $w = u + \mathrm{i}v$ , 则

$$
\begin{array}{r l} z = x + \mathrm{i} y & = \frac {u + \mathrm{i} v - 1}{u + \mathrm{i} v} = \frac {1}{u ^ {2} + v ^ {2}} [ (u - 1) + \mathrm{i} v ] (u - \mathrm{i} v) \\ & = \frac {1}{u ^ {2} + v ^ {2}} [ u (u - 1) + v ^ {2} + \mathrm{i} v ] \end{array}
$$

所以 $y = \frac{v}{u^2 + v^2}$ , 由 $y > 0 \Rightarrow v > 0$ .

对于 $Z$ 平面上的区域 $\{z; \operatorname{Im} z > 0\}$ (上半平面), 经映射 $w = \frac{1}{1 - z}$ 后在 $W$ 平面上的象区域为 $\{w; \operatorname{Im} w > 0\}$ .

10. 求将区域 $A = \{z; |z - 1| > 1$ 与 $|z - 2| < 2\}$ 映射为区域 $B = \{w; 0 < \operatorname{Re} w < 1\}$ 的任一保角映射.

解 $Z$ 平面上区域 $A = \{z; |z - 1| > 1$ 与 $|z - 2| < 2\}$ 是由两个相内切的（切点在 $z = 0$ 处）的圆周曲线 $C_1 = \{z; |z - 1| = 1\}$ 与 $C_2 = \{z; |z - 2| = 2\}$ 所围的区域.

第一步：因为只求两区域之间的保角映射，对点的对应未作出要求，因此我们可任取。在分式线性映射的一般形式中，不妨取 $k = 1$ ， $\zeta = \frac{z - \alpha}{z - \beta}$ 

由于要将两个相切圆弧同时映射为直线,那么必须使切点 z=0 映射为 $\zeta=\infty$ 点,有 $\zeta=\frac{z-\alpha}{z}$ . 此时 $C_{1}$ 与 $C_{2}$ 的象曲线均为直线. 因为 $C_{1}$ 与 $C_{2}$ 在 z=0 处相切(交角为 0),所以在 $\zeta$ 平面上两象曲线是平行直线.

接下来：如果我们希望圆周曲线 $C_1 = \{z; |z - 1| = 1\}$ 被映射成 $\zeta$ 平面上过原点的直线，那么令 $z = 2$ 映射为 $\zeta = 0$ ，此时有 $\zeta = \frac{2 - \alpha}{2} = 0$ ，所以有 $\alpha = 2$ ，由此得到 $\zeta = \frac{z - 2}{z}$ .

现在我们来判断一下 $Z$ 平面上的圆周曲线 $C_1$ 在 $\zeta = \frac{z - 2}{z}$ 映射下的象曲线(直线)究竟是什么？我们取 $C_1$ 上的另外一点 $z_1 = 1 + \mathrm{i} \in C_1$ ，它在平面上的象点为 $\zeta = \frac{1 + \mathrm{i} - 2}{1 + \mathrm{i}} = \mathrm{i}$ ，所以映射 $\zeta = \frac{z - 2}{z}$ 将 $Z$ 平面上圆周曲线 $C_1 = \{z; |z - 1| = 1\}$ 映射为 $\zeta$ 平面上的虚轴 $L_1 = \{\zeta; \operatorname{Re}\zeta = 0\}$ ；又因为 $z = 4 \in C_2$ 的象点为 $\zeta = \frac{1}{2}$ ，所以映射 $\zeta = \frac{z - 2}{z}$ 将 $Z$ 平面上的圆周曲线 $C_2 = \{z; |z - 2| = 2\}$ 映射为过象点 $\zeta = \frac{1}{2}$ 且平行于 $L_1$ 的直线 $L_2 = \{\zeta; \operatorname{Re}\zeta = \frac{1}{2}\}$ . 取点 $z = 3 \in A$ 的象点为 $\zeta = \frac{1}{3}$ ，所以 $\zeta = \frac{z - 2}{z}$ 将 $Z$ 平面上区域 $D = \{z; |z - 1| > 1$ 与 $|z - 2| < 2\}$ 映射为 $\zeta$ 平面上的区域 $D_1 = \{\zeta; 0 < \operatorname{Re}\zeta < \frac{1}{2}\}$ . ( $\because \zeta = \frac{1}{3} \in D_1$ )

第二步：作伸缩映射 $w = 2\zeta$ ，它将 $\zeta$ 平面上的区域 $D_{1} = \left\{\zeta; 0 < \mathrm{Re}\zeta < \frac{1}{2}\right\}$ 映射为 $W$ 平面上的区域 $G = \{w; 0 < \mathrm{Re}w < 1\}$ ，所以复合映射 $w = \frac{2(z - 2)}{z}$ 就是将 $Z$ 平面上区域 $D = \{z; |z - 1| > 1$ 与 $|z - 2| < 2\}$ 映射为 $W$ 平面上区域 $G = \{w; 0 < \mathrm{Re}w < 1\}$ 的一个分式线性映射（见图6-35）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/f26db819d4b08c2f829cfb5825c8a01fc856580d62a24b2ba9a9ac131ef550da.jpg)



图6-35


11. 求将区域 $A = \{z; |z - i| < 1\}$ 映射为区域 $B = \{w; |w| < 1\}$ 的任一保角映射.

解 作映射 $w = z - \mathrm{i}$ . 因为 $|w| = |z - \mathrm{i}| < 1, z \in A = \{z; |z - \mathrm{i}| < 1\}$ , 则映射将 $Z$ 平面上的圆域 $A = \{z; |z - \mathrm{i}| < 1\}$ 平移映射成 $W$ 平面上的圆域 $B = \{w, |w| < 1\}$ . (见图6-36)

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/1c05c208-2288-4974-b50b-ba51e0abc2bd/09eaf00487b47b2435cf40895958ee65450bc9fb63057c4ab165bf7caeb11395.jpg)



图6-36


12. 求将区域 $A = \{z; \operatorname{Re} z < 0, 0 < \operatorname{Im} z < \pi\}$ 映射为 $W$ 平面上的第一象限的任一保角映射.

解（1）作 $w_{1} = \mathrm{e}^{z}$ .它将 $Z$ 平面上区域 $A = \{z;\mathrm{Re}z <   0,0 <   \mathrm{Im}z <   \pi \}$ 
映射为 $W_{1}$ 平面上的上半单位圆内部 $A_{1} = \{w_{1}; |w_{1}| < 1, \operatorname{Im} w_{1} > 0\}$ .

(2) 作 $w = \frac{w_1 + 1}{1 - w_1}$ . 它是一个分式线性映射, 它将区域 $A_1$ 的边界曲线上
的点 $w_1 = -1$ 映射为 $w = 0, w_1 = 1$ 映射为 $w = \infty$ , 所以该分式线性映射必然
把两广义圆所围区域 $A_1$ 映射成以 $w = 0$ 为顶点的角域 $\left(\text{夹角为 } \frac{\pi}{2}\right)$ . 又因为点 $w_1 = 0$ 映射为 $w = 1$ , 根据边界对应原理可知, 映射 $w = \frac{w_1 + 1}{1 - w_1}$ 将 $W_1$ 平面上
的区域 $A_1$ 映射为 $W$ 平面上的第一象限.

所以，复合函数 $w = \frac{\mathrm{e}^z + 1}{1 - \mathrm{e}^z}$ 是把 $Z$ 平面上的半带域 $A = \{z; \operatorname{Re} z < 0, 0 < \operatorname{Im} z < \pi\}$ 映射为 $W$ 平面上的第一象限 $B = \{w; \operatorname{Re} w > 0, \operatorname{Im} w > 0\}$ 的一个保角映射（见图6-37）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/6bf7586965b8e9ceeeac929cbef056fa7d8bb5e8491a18928be641f637a9db48.jpg)



图6-37


13. 证明映射 $w=1/(z+i)$ 将上半平面映为 $\{w:|w+i/2|<1/2\}$。

证 映射 $w = \frac{1}{z + i}$ 的逆映射为分式线性映射：

$$
z = \frac {1 - w i}{w}.
$$

设 $z = x + \mathrm{i}y, w = u + \mathrm{i}v$ ，则由

$$
\begin{array}{r l} x + \mathrm{i} y & = \frac {1 - (u + \mathrm{i} v) \mathrm{i}}{u + \mathrm{i} v} = \frac {1}{u ^ {2} + v ^ {2}} [ (1 + v) - \mathrm{i} u ] (u - \mathrm{i} v) \\ & = \frac {1}{u ^ {2} + v ^ {2}} [ u - (u ^ {2} + v ^ {2} + v) \mathrm{i} ] \end{array}
$$

$$
\therefore x = \frac {u}{u ^ {2} + v ^ {2}}, y = - \frac {u ^ {2} + v ^ {2} + v}{u ^ {2} + v ^ {2}}.
$$

由 $y > 0 \Rightarrow u^2 + v^2 + v < 0 \Rightarrow u^2 + \left(v + \frac{1}{2}\right)^2 < \left(\frac{1}{2}\right)^2$ ，所以映射 $w = \frac{1}{z + i}$ 将 $Z$ 平面上区域 $A = \{z; \operatorname{Im} z > 0\}$ 映射为 $W$ 平面上区域 $B = \left\{u + \mathrm{i}v; u^2 + \left(v + \frac{1}{2}\right)^2 < \left(\frac{1}{2}\right)^2\right\}$ ，即 $B = \left\{w; \left|w + \frac{1}{2}i\right| < \frac{1}{2}\right\}$ . 证毕.

14. 函数 $w = \frac{\mathrm{i} - z}{\mathrm{i} + z}$ 将 $Z$ 平面上的第一象限映射为 $W$ 平面上的什么区域？

解 映射 $w = \frac{\mathrm{i} - z}{\mathrm{i} + z}$ 的逆映射为

$$
z = \frac {(1 - w) \mathrm{i}}{1 + w}
$$

设 $z = x + iy, w = u + iv$ ，则由

$$
\begin{array}{r l} x + \mathrm{i} y & = \frac {[ 1 - (u + \mathrm{i} v) ] \mathrm{i}}{1 + (u + \mathrm{i} v)} \\ & = \frac {[ (1 - u) - \mathrm{i} v ] [ (1 + u) - \mathrm{i} v ] \mathrm{i}}{[ (1 + u) + \mathrm{i} v ] [ (1 + u) - \mathrm{i} v ]} = \frac {(1 - u ^ {2} - v ^ {2}) \mathrm{i} + 2 v}{(1 + u) ^ {2} + v ^ {2}} \end{array}
$$

有

$$
x = \frac {2 v}{(1 + u) ^ {2} + v ^ {2}}, y = \frac {1 - u ^ {2} - v ^ {2}}{(1 + u) ^ {2} + v ^ {2}}
$$

对 $Z$ 平面上第一象限 $\{x + \mathrm{i}y; x > 0, y > 0\}$ ，因 $x > 0 \Rightarrow v > 0; y > 0 \Rightarrow u^2 + v^2 < 1$ ，所以函数 $w = \frac{\mathrm{i} - z}{\mathrm{i} + z}$ 将 $Z$ 平面上第一象限 $\{x + \mathrm{i}y; x > 0, y > 0\}$ 映射为 $W$ 平面上区域 $\{u + \mathrm{i}v; u^2 + v^2 < 1, v > 0\}$ ，或记为 $\{w; |w| < 1, \operatorname{Im} w > 0\}$ （上半单位圆内部）.

15. 函数 $w = \frac{z - 1}{z + 1}$ 将

(1) $\{z; \operatorname{Re} z > 0\}$ ; (2) $\{z; |z| < 1\}$ . 

映射为 $W$ 平面上的什么区域？

解 映射 $w = \frac{z - 1}{z + 1}$ 的逆映射为

$$
z = \frac {w + 1}{1 - w}
$$

设 $z = x + \mathrm{i}y, w = u + \mathrm{i}v$ ，则由

$$
z=\frac{1+w}{1-w}=\frac{(1-u^2-v^2)+2iv}{(1-u)^2+v^2}.
$$

$$
x=\frac{1-u^2-v^2}{(1-u)^2+v^2},\qquad y=\frac{2v}{(1-u)^2+v^2}.
$$

(1) 在 $Z$ 平面上区域 $\{z; \operatorname{Re} z > 0\}$ 即 $\{x + \mathrm{i}y; x > 0\}$ , 因 $x > 0 \Rightarrow 1 - u^2 - v^2 > 0 \Rightarrow u^2 + v^2 < 1$ , 所以映射 $w = \frac{z - 1}{z + 1}$ 将 $Z$ 平面上区域 $\{z; \operatorname{Re} z > 0\}$ 映射为 $W$ 平面上的区域 $\{u + \mathrm{i}v; u^2 + v^2 < 1\}$ 或 $\{w; |w| < 1\}$ .

(2) 在 $Z$ 平面上区域 $\{z; |z| < 1\}$ , 因 $|z| < 1 \Rightarrow \left|\frac{w + 1}{1 - w}\right| < 1 \Rightarrow |w + 1| < |w - 1|$ , 所以映射 $w = \frac{z - 1}{z + 1}$ 将 $Z$ 平面上单位圆内部区域 $\{z; |z| < 1\}$ 映射为 $W$ 平面上的左半平面 $\{w; \operatorname{Re} w < 0\}$ (即在 $W$ 平面上与点-1的距离小于与点1的距离的点的集合).

16. 求将下列各区域保角且互为单值地映射为 $W$ 平面上的单位圆内部的任意一个映射，见下图(1)(2)(3).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/b5fc20f3a27ec1289768d0be67bf30f2ac9b13e5e3f6e14460ead268bc470656.jpg)



(1)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/769ae6191a8acd625e309c5471d2952a0fd262968cd4ad962bf811bcd4b6e5ff.jpg)



(2)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/afbba078ce7a2d7644e4dffc6380f39e7b3ebc82821887cdb688dca561810cdb.jpg)



(3)


解（1）第一步：先作映射 $w_{1} = \frac{\pi\mathrm{i}}{a} z$ 将 $Z$ 平面上带域 $D = \{z;0 < \operatorname {Re}z < a\}$ 映射为 $W_{1}$ 平面上的带域 $D_{1} = \{w_{1};0 < \operatorname {Im}(w) < \pi \}$ （见图6-38).

第二步：作映射 $w_{2} = \mathrm{e}^{w_{1}}$ 将 $W_{1}$ 平面上的带域 $D_{1}$ 映射为 $W_{2}$ 平面上的上半平面 $D_{2} = \{w_{2};\mathrm{Im}w_{2} > 0\}$ 

第三步：作映射 $w = \frac{w_2 - i}{w_2 + i}$ 将 $W_{2}$ 平面上的区域 $D_{2}$ 映射为 $W$ 平面上的单位圆内部 $G = \{w; |w| < 1\}$ . （见图6-38）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/986b67756f6549fd0375b3a31eef1d9c8c98251278a9eb92febffa591253506b.jpg)



图6-38


复合上述各保角映射，得映射：

$$
w = \frac {\mathrm{e} ^ {\frac {\pi}{a} z \mathrm{i}} - \mathrm{i}}{\mathrm{e} ^ {\frac {\pi}{a} z \mathrm{i}} + \mathrm{i}}
$$

这就是将区域 $D = \{z; 0 < \operatorname{Re} z < a\}$ 映射成单位圆内部 $G = \{w; |w| < 1\}$ 的一个保角映射.

(2) 第一步: 作 $w_{1} = z^{4}$ , 将 $Z$ 平面上的角域 $D = \{z; 0 < \arg z < \frac{\pi}{4}\}$ 映射 (放大) 为 $W_{1}$ 平面上的上半平面 $D_{1} = \{w_{1}; \operatorname{Im} w_{1} > 0\}$ .

第二步：作 $w = \frac{w_1 - i}{w_1 + i}$ ，将 $W_{1}$ 平面上区域 $D_{1}$ 映射为 $W$ 平面上的单位圆内部 $G = \{W; |w| < 1\}$ .

复合上述两个保角映射，得映射：

$$
w = \frac {z ^ {4} - \mathrm{i}}{z ^ {4} + \mathrm{i}}
$$

这就是将区域 $D = \left\{z;0 < \arg z < \frac{\pi}{4}\right\}$ 映射成单位圆内部 $G = \{w;\mid w\mid < 1\}$ 的一个保角映射（见图6-39）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/274da9457808ef58a731dbd27cafdeb761bacabab236f2a6da1ebd31b57d5e6b.jpg)



图6-39 $w = \frac{z^4 - i}{z^4 + i}$


(3) 第一步: 作 $w_{1} = \left(\frac{z}{2}\right)^{4}$ , 将 $Z$ 平面上的区域 $D = \{z; |z| < 2, 0 < \arg z < \frac{\pi}{4}\}$ 映射为 $W_{1}$ 平面上的上半单位圆内部 $D_{1} = \{w_{1}; |w| < 1, \operatorname{Im} w_{1} > 0\}$ .

第二步：作 $w_{2} = \frac{1 + w_{1}}{1 - w_{1}}$ ，将 $W_{1}$ 平面上区域 $D_{1}$ 映射为 $W_{2}$ 平面上的第一象限 $D_{2} = \{w_{2};\mathrm{Re}w_{2} > 0,\mathrm{Im}w_{2} > 0\}$ 

第三步：作 $w_{3} = w_{2}^{2}$ ，将 $W_{2}$ 平面上区域 $D_{2}$ 映射为 $W_{3}$ 平面上的上半平面 $D_{3} = \{w_{3};\mathrm{Im}w_{3} > 0\}$ .

第四步：作 $w = \frac{w_3 - \mathrm{i}}{w_3 + \mathrm{i}}$ ，将 $W_{3}$ 平面上区域 $D_{3}$ 映射为 $W$ 平面上的单位圆内部 $G = \{w; |w| < 1\}$ .

复合上述四个保角映射，得映射：

$$
w = \frac {(z ^ {4} + 2 ^ {4}) ^ {2} - \mathrm{i} (z ^ {4} - 2 ^ {4}) ^ {2}}{(z ^ {4} + 2 ^ {4}) ^ {2} + \mathrm{i} (z ^ {4} - 2 ^ {4}) ^ {2}}.
$$

这就是将 $Z$ 平面上的扇形区域 $D = \left\{z; |z| < 2, 0 < \arg z < \frac{\pi}{4}\right\}$ 映射为 $W$ 平面上单位圆内部 $G = \{w; |w| < 1\}$ 的一个保角映射（见图6-40）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/af47025d506163ad8f20304ae94f7bb21cbc36175f39bd621d73d204b432812e.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/0d84409abe43a48ee9ac1fcb3a05f429ae5f30d64d868c362052528d4f071540.jpg)



图6-40


17. 求将区域 $\{z; 0 < \arg z < \frac{\pi}{2}\}$ 映射为单位圆内部 $\{w; |w| < 1\}$ , 且使 $z = 1 + \mathrm{i}, 0$ 分别映射为 $w = 0, 1$ 的唯一保角映射.

解 (1) $w_{1} = z^{2}$ 将 $Z$ 平面上区域 $D = \left\{z;0 < \arg z < \frac{\pi}{2}\right\}$ 映射为 $W_{1}$ 平面上的上半平面 $D_{1} = \{w_{1};\mathrm{Im}w_{1} > 0\}$ , 且使

$$
z = 1 + \mathrm{i} \rightarrow w _ {1} = 2 \mathrm{i}, z = 0 \rightarrow w _ {1} = 0
$$

(2) 由分式线性映射 $w = \mathrm{e}^{\mathrm{i}\theta} \cdot \frac{w_1 - w_1^0}{w_1 - w_1^0}$ ，将 $W_1$ 平面上的上半平面 $D_1$ 映射为 $W$ 平面上的单位圆内部 $G = \{w; |w| < 1\}$ ，再根据点的对应来确定常数 $\theta$ 与 $w_1^0$ .

因为 $z = 1 + \mathrm{i}$ 映射为 $w_{1} = 2\mathrm{i}$ ，再要使它映射为 $w = 0$ ，必须有 $w_{1}^{0} = 2\mathrm{i}$ 。而 $\overline{w}_{1}^{0} = -2\mathrm{i}$ ，所以映射为 $w = \mathrm{e}^{\mathrm{i}\theta}\frac{w_1 - 2\mathrm{i}}{w_1 + 2\mathrm{i}}.$ 

又因为 $z = 0$ 映射为 $w_{1} = 0$ ，再要使它映射为 $w = 1$ ，所以必须有

$$
1 = \mathrm{e} ^ {\mathrm{i} \theta} \frac {0 - 2 \mathrm{i}}{0 + 2 \mathrm{i}} = - \mathrm{e} ^ {\mathrm{i} \theta} = \mathrm{e} ^ {\mathrm{i} (\theta + \pi)}
$$

由此可得 $\theta +\pi = 0,\theta = -\pi$ ，所以，得 $w = -\frac{w_1 - 2i}{w_1 + 2i}.$ 

复合上述两个保角映射，得

$$
w = - \frac {z ^ {2} - 2 \mathrm{i}}{z ^ {2} + 2 \mathrm{i}}.
$$

它就是将 Z 平面上的第一象限映为 W 平面的单位圆内部，且使 $z = 1 + i$ ，0 分别映射为 w = 0，1 的唯一保角映射（见图 6-41）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/c19bf0812940f9737a75ba41b9a623cf364fb12c1d5b4a2bee7989e7264c98d5.jpg)



图6-41 $w = -\frac{z^2 - 2\mathrm{i}}{z^2 + 2\mathrm{i}}$


18. 求把图6-42中由圆弧曲线 $C_1$ 与 $C_2$ 所围成的交角为 $\alpha$ 的月牙形区域映射成角域 $\{w; \varphi_0 < \arg w < \varphi_0 + \alpha\}$ 的任一保角映射.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/35791a7f838f02dd7fda35f26fee9d4b739ed6fcd8596a769f9e93d5eca93a0a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/685915a5a1c950e2daab260c9b6832e7623df9ab73fd2e12a3b4a504860ab52b.jpg)



图6-42


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/86400056d914d99fab03f79f81763bf455f2d32b47f7665b9e5dbc11bbe7c4f3.jpg)



(3)


解 图 6-42(1) 中的月牙形区域 $D = \{z; |z| > 1, |z - 1| < \sqrt{2}\}$ 的边界曲线 $C_1$ 与 $C_2$ (自交点 $z = i$ 点出发至另一交点 $z = -i$ ) 都是圆周曲线的一部分，它们在 $z = i$ 处的交角（曲线 $C_1$ 与 $C_2$ 在 $z = i$ 处切线的交角）为 $\alpha$ .

第一步：经分式线性映射 $w_{1} = k\frac{z - \alpha_{0}}{z - \beta_{0}}$ ，如果将 $z = \mathrm{i}$ 映射为 $w_{1} = 0$ ；将 $z = -\mathrm{i}$ 映射为 $w_{1} = \infty$ ，此时必有 $\alpha_{0} = \mathrm{i}, \beta_{0} = -\mathrm{i}$ ，所以 $w_{1} = k\frac{z - \mathrm{i}}{z + \mathrm{i}}$ 将图6-42(1)中的月牙形区域 $D$ 映射为一个以原点、夹角为 $\alpha$ 的角域。从图6-42(2)中可知，如果我们希望将 $D$ 映射成 $W_{1}$ 平面上的角域 $D_{1} = \{w_{1}; 0 < \arg w_{1} < \alpha\}$ ，则必须将曲线 $C_{1}$ 映射为 $W_{1}$ 平面上的正实轴。不妨取 $z = 1$ 映射成 $w_{1} = 1$ ，此时有 $1 = k\frac{1 - \mathrm{i}}{1 + \mathrm{i}} = k(-\mathrm{i})$ ，则 $k = -\frac{1}{\mathrm{i}} = \mathrm{i}$ 。所以，将图6-42(1)中的月牙形区域 $D = \{z; |z| > 1, |z - 1| < \sqrt{2}\}$ 映射成 $W_{1}$ 平面中图6-42(2)中的角域 $D_{1} = \{w_{1}; 0 < \arg w_{1} < \alpha\}$ 的保角映射应为

$$
w _ {1} = \mathrm{i} \frac {z - \mathrm{i}}{z + \mathrm{i}}
$$

第二步：将图6-42(2)中的角域 $D_{1} = \{w_{1};0 < \arg w_{1} < \alpha \}$ 映射成图6-42(3)中的角域 $G = \{w;\varphi_0 < \arg w < \varphi_0 + \alpha \}$ ，只需经过一个旋转映射 $w = \mathrm{e}^{\mathrm{i}\varphi_0}w_1$ 就能实现.

复合上述两个保角映射 $w_{1} = \mathrm{i}\frac{z - \mathrm{i}}{z + \mathrm{i}}$ 与 $w = \mathrm{e}^{\mathrm{i}\varphi_0}w_1$ 得：

$$
w = \mathrm{e} ^ {\mathrm{i}} \left(\varphi_ {0} + \frac {\pi}{2}\right) \cdot \frac {z - \mathrm{i}}{z + \mathrm{i}}.
$$

它是将 $Z$ 平面上的月牙形区域 $D = \{z; |z| > 1, |z - 1| < \sqrt{2}\}$ 映射到 $W$ 平面上的角域 $G = \{w; \varphi_0 < \arg w < \varphi_0 + \alpha\}$ 的一个保角映射.

19. 求将下列区域保角且互为单值地映射为 $W$ 平面的上半平面的任一函数.

(1) $\{z; |z| < 2\}$ 与 $\{z; |z - 1| > 1\}$ 的公共区域（见图6-43(1))；

(2) 半带域 $\{z; Rez > 0, 0 < Imz < a\}$ (见图 6-43(2)).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/9d16d74c8bcc1b823be45ec56a823671c54bd8956c2ed5dee6bd55df284aaaa9.jpg)



(1)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/2e92af87ed5bd920ed510a97a5eec53882930cd2663db4f3b564e86a87dc9b22.jpg)



(2)



图6-43


解（1）图6-43(1)中的区域 $D = \{z; |z - 1| > 1$ 与 $|z| < 2\}$ 是一个由两条圆周曲线内切于点 $z = 2$ 的月牙形区域，记 $C_1 = \{z; |z - 1| = 1\}$ ， $C_2 = \{z; |z| = 2\}$ .

第一步：分式线性映射 $w_{1} = k\frac{z}{z - 2}$ ，可将 $z = 0$ 映射为 $w_{1} = 0, z = 2$ 映射为 $w_{1} = \infty$ ，所以曲线 $C_{1}$ 与 $C_{2}$ 将被映射成 $W_{1}$ 平面上的两条平行直线.因为 $z = 0\in C_1$ 上，所以 $C_1$ 的象曲线 $\Gamma_{1}$ 一定过 $W_{1}$ 平面的原点.我们令 $z = 1 + \mathrm{i}$ 映射为 $w_{1} = 1$ ，则此时 $\Gamma_{1}$ 必为实轴 $\Gamma_{1} = \{w_{1};\mathrm{Im}w_{1} = 0\}$ .以此代入 $w_{1} = k\frac{z}{z - 2}$ 

中得出 $k$ 的值：

$$
\begin{array}{r l} 1 = k \frac {1 + \mathrm{i}}{1 + \mathrm{i} - 2} = k \frac {1 + \mathrm{i}}{\mathrm{i} - 1} = - \mathrm{i} k, k = \mathrm{i} \\ & \therefore w _ {1} = \mathrm{i} \frac {z}{z - 2} \end{array}
$$

又因为 $z = -2$ 的象点为 $w_{1} = \mathrm{i}\frac{-2}{-4} = \frac{\mathrm{i}}{2}$ ，所以映射 $w_{1} = \mathrm{i}\frac{z}{z - 2}$ 将曲线 $C_2$ 映射成 $W_{1}$ 平面上过点 $w_{1} = \frac{\mathrm{i}}{2}$ ，且平行于实轴的直线 $\Gamma_{2} = \left\{w_{2}, \operatorname{Im} w_{2} = \frac{1}{2}\right\}$ . 因为 $z = -1$ 的象点为 $w_{1} = \frac{\mathrm{i}}{3}$ ，它落在 $D$ 的象区域 $D_{1}$ 中，所以经映射 $w_{1} = \mathrm{i}\frac{z}{z - 2}$ 后，区域 $D$ 的象区域 $D_{1} = \left\{w_{1}; 0 < \operatorname{Im} w_{1} < \frac{1}{2}\right\}$ .

第二步：作 $w = \mathrm{e}^{2\pi w_1}$ 将 $W_{1}$ 平面上带域 $D_{1}$ 映射为 $W$ 平面的上半平面 $G = \{w;\operatorname {Im}w > 0\}$ 

复合上述两个保角映射 $w_{1} = \mathrm{i}\frac{z}{z - 2}$ 与 $w = \mathrm{e}^{2\pi w_1}$ 得

$$
w = \mathrm{e} ^ {\frac {2 \pi z \mathrm{i}}{z - 2}}
$$

这就是将 $Z$ 平面上的区域 $D = \{z; |z| < 2$ 与 $|z - 1| > 1\}$ 映射为 $W$ 平面的上半平面 $G = \{w; \operatorname{Im} w > 0\}$ 的一个保角映射（见图6-44）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/de1f7117a3635576217b3eba1d5abf7e3258bd153b6e5d5660f80b4d0b342b56.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/c6480bd3b643692861093c8ebe2457affdfebbc5ebcc305fe295c4d961343b97.jpg)



图6-44


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/58f14254eef2d72c321d00c563dc7031fdb7457978afb6f409188a886efe1eb2.jpg)


(2) 第一步: $w_{1} = \frac{\pi}{a} z$ 将 $Z$ 平面上半带域 $D = \{z; \operatorname{Re} z > 0, 0 < \operatorname{Im} z < a\}$ 映射为 $W_{1}$ 平面上的半带域 $D_{1} = \{w_{1}; \operatorname{Re} w_{1} > 0, 0 < \operatorname{Im} w_{1} < \pi\}$ .

第二步： $w_{2}=e^{w_{1}}$ 将 $W_{1}$ 平面上半带域 $D_{1}$ 映射为 $W_{2}$ 平面上区域 $D_{2}=\{w_{2};|w_{2}|>1$ 且 $Imw_{2}>0\}$ .

第三步： $w_{3}=\frac{1}{w_{2}}$ 将 $W_{2}$ 平面上区域 $D_{2}$ 映射为 $W_{3}$ 平面上区域 $D_{3}=\{w_{3};|w_{3}|<1$ 且 $Imw_{3}<0\}$ .

第四步： $w_{4}=\mathrm{i}\frac{1+w_{3}}{1-w_{3}}$ 将 $W_{3}$ 平面上区域 $D_{3}$ 映射为 $W_{4}$ 平面上的第一象限 $D_{4}=\{w_{4};\operatorname{Re}w_{4}>0,\operatorname{Im}w_{4}>0\}$ .

第五步： $w = w_4^2$ 将 $W_{4}$ 平面上的第一象限 $D_{4}$ 映射成 $W$ 平面的上半平面 $G = \{w;\operatorname {Im}w > 0\}$ 

复合上述几个保角映射： $w_{1} = \frac{\pi}{a} z, w_{2} = \mathrm{e}^{w_{1}}, w_{3} = \frac{1}{w_{2}}, w_{4} = \mathrm{i}\frac{1 + w_{3}}{1 - w_{3}},$ $w = w_4^2$ ，得到

$$
w = - \left(\frac {\mathrm{e} ^ {\frac {\pi}{a} z} + 1}{\mathrm{e} ^ {\frac {\pi}{a} z} - 1}\right) ^ {2} \quad \text {或} \quad w = - \left(\frac {\mathrm{e} ^ {\frac {\pi}{2 a} z} + \mathrm{e} ^ {- \frac {\pi}{2 a} z}}{\mathrm{e} ^ {\frac {\pi}{2 a} z} - \mathrm{e} ^ {- \frac {\pi}{2 a} z}}\right) ^ {2} = - \frac {\mathrm{ch} ^ {2} \frac {\pi z}{2 a}}{\mathrm{sh} ^ {2} \frac {\pi z}{2 a}}
$$

这就是将 $Z$ 平面上的半带域 $D = \{z; \operatorname{Re} z > 0, 0 < \operatorname{Im} z < a\}$ 映射为 $W$ 平面的上半平面 $G = \{w; \operatorname{Im} w > 0\}$ 的一个保角映射（见图6-45）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/c67060f9252b17c1b92fd57b543a8941c0319544b10f2a0cd9d92aa9545cc7ac.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/091ff8227fda40ad030c5a3278787aa0ae041d26238592d01294fd8032e9be0a.jpg)



图6-45


[注：该题自 $w_{2} = \mathrm{e}^{w_{1}}$ 映射后，直接再做映射 $w = \frac{1}{2}\left(w_{2} + \frac{1}{w_{2}}\right)$ ，复合而得 $w = \frac{1}{2} (\mathrm{e}^{\frac{\pi}{a} z} + \mathrm{e}^{-\frac{\pi}{a} z}) = \operatorname{ch}\frac{\pi}{a} z$ 亦可.]

## 第七章 拉普拉斯变换

## 【基本要求】

(1) 了解拉普拉斯变换是一个积分变换. 拉氏变换的存在性定理指出了满足一定条件的复值函数的拉氏变换必存在(它的证明涉及到复分析的知识, 这正是本书将它列为复变函数的直接应用的原因之一).

(2) 了解拉氏变换的几个基本性质: 线性性质、平移性质、微分性质、积分性质、极限性质、卷积性质等. 学会对一个复值函数进行拉氏变换与对象函数进行拉氏逆变换, 由这些性质可以导出基本初等函数的一些拉氏变换公式(了解“拉氏变换公式表”的出处).

(3) 了解拉氏逆变换的概念及其反演公式, 了解如何用不同的方法求拉氏逆变换, 特别是利用留数理论计算象原函数.

(4) 会应用“拉氏变换公式表”求一些函数的拉氏变换与拉氏逆变换.

(5) 作为拉氏变换的应用, 要求能解常系数线性常微分方程的初值问题(通过拉氏变换将其转化为解象函数所满足的代数方程问题), 能解常系数线性常微分方程组的初值问题和解某些微分、积分方程的初值问题.

## 【基本概念】

## 1. 拉氏变换的定义

对于复值函数 $f(t)$ ，若积分

$$
\int_ {0} ^ {\infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

在复平面 $\mathfrak{G}$ 上的某个区域 $D(s\in D)$ 内是收敛的，记为 $F(s)$ ，则称

$$
F (s) = \int_ {0} ^ {\infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t\tag{7.1}
$$

为函数 $f(t)$ 的拉普拉斯(Laplace)变换, 简称拉氏变换 LT 或记为

$$
L [ f (t) ] = F (s)
$$

$F(s)$ 称为 $f(t)$ 的象函数， $f(t)$ 称为 $F(s)$ 的象原函数或拉氏逆变换ILT，记为

$$
L ^ {- 1} [ F (s) ] = f (t)
$$

例1 证明 $L(\mathrm{e}^{kt}) = \frac{1}{s - k}$ , 其中 $k$ 为复常数, $\operatorname{Re}(s) > \operatorname{Re}(k)$ .

(7.2) 

证

$$
\begin{array}{r l}L [ \mathrm{e} ^ {k t} ]&= \int_ {0} ^ {\infty} \mathrm{e} ^ {k t} \cdot \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {\infty} \mathrm{e} ^ {- (s - k) t} \mathrm{d} t = \lim _ {R \rightarrow + \infty} \int_ {0} ^ {R} \mathrm{e} ^ {- (s - k) t} \mathrm{d} t\\&= \lim _ {R \rightarrow + \infty} \frac {\mathrm{e} ^ {- (s - k) R}}{- (s - k)} + \frac {1}{s - k} = \frac {1}{s - k}\\&(\because \lim _ {R \rightarrow + \infty} \left| \frac {\mathrm{e} ^ {- (s - k) R}}{s - k} \right| = \lim _ {R \rightarrow + \infty} \frac {\mathrm{e} ^ {- \operatorname{Re} (s - k) R}}{\operatorname{Re} (s - k)} = 0)\\&\therefore L [ \mathrm{e} ^ {k t} ] = \frac {1}{s - k}, \operatorname{Re} (s) > \operatorname{Re} (k)\end{array}
$$

例2 证明 $u(t) = \begin{cases} 1, & t > 0 \\ 0, & t < 0 \end{cases}$ （称为单位阶跃函数），则 $L[u(t)] = \frac{1}{s}$ . (Re(s) > 0)

证 因为 $L[\mathrm{e}^{kt}u(t)] = L(\mathrm{e}^{kt}) = \frac{1}{s - k} (\operatorname{Re}(s) > \operatorname{Re}(k))$ ，特别

当 $k = 0$ 时，所以

$$
L [ u (t) ] = \frac {1}{s} (\operatorname{Re} (s) > 0)\tag{7.3}
$$

(关于拉氏变换的存在性定理, 见参考书目[1], 不再在此重述.)

## 2. 拉氏变换、拉氏逆变换的性质

关于拉氏变换与拉氏逆变换的性质(它们总是成对出现的)我们不在此一一证明, 只把结果写于此. 这些性质对于导出拉氏变换的公式表起着非常重要的作用.(详见参考书目[1])

## (1) 线性性质

设 $L[f(t)] = F(s), L[g(t)] = G(s)$ ，则

$$
\begin{array}{r l} L [ k _ {1} f (t) + k _ {2} g (t) ] & = k _ {1} L [ f (t) ] + k _ {2} L [ g (t) ] \\ & = k _ {1} F (s) + k _ {2} G (s) \end{array}\tag{7.4}
$$

$$
\begin{array}{r l} L ^ {- 1} \big [ k _ {1} F (s) + k _ {2} G (s) \big ] & = k _ {1} L ^ {- 1} \big [ F (s) \big ] + k _ {2} L ^ {- 1} \big [ G (s) \big ] \\ & = k _ {1} f (t) + k _ {2} g (t) \end{array}\tag{7.5}
$$

其中 $k_{1}, k_{2}$ 为复常数.

## (2) 平移性质

(1°) 时移性质(象原函数的平移)

若 $L[f(t)] = F(s)$ ，则对于 $\tau > 0$ ，有

$$
L [ U (t - \tau) f (t - \tau) ] = e ^ {- \pi} F (s)\tag{7.6}
$$

其中 $U(t - \tau)$ 是单位阶跃函数的时移函数 $(\tau \geqslant 0)$ 

$$
U (t - \tau) = \left\{ \begin{array}{l l} 0 & (t <   \tau) \\ 1 & (t > \tau) \end{array} \right.
$$

证 因为 $\mathrm{e}^{-\tau s}F(s) = \mathrm{e}^{-\tau s}\int_{0}^{\infty}f(t)\mathrm{e}^{-st}\mathrm{d}t = \int_{0}^{\infty}f(t)\mathrm{e}^{-s(t + \tau)}\mathrm{d}t$ ，令

$$
u = t + \tau , t = u - \tau , \mathrm{d} t = \mathrm{d} u.
$$

当 $t = 0$ 时， $u = \tau; t = \infty, u = \infty$ . 所以，上式为

$$
\mathrm{e} ^ {- \tau s} F (s) = \int_ {\tau} ^ {\infty} f (u - \tau) \mathrm{e} ^ {- s u} \mathrm{d} u
$$

因为当 $u < \tau$ 时， $U(u - \tau)f(u - \tau) = 0; u > \tau$ 时， $U(u - \tau)f(u - \tau) = f(u - \tau)$ （见图7-1），所以

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/de0e3b1eb5fafa139ad9b6ecd332fe192274eab2499bd15c2540a65c3b4033ea.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/7377367f5d09908a737adf1db4a05885294b3b2b5b888d897742d2fb4b517a25.jpg)



图7-1 函数 $f(t)$ 与 $U(t - \tau)f(t - \tau)$ 的比较


$$
\begin{array}{r l} \mathrm{e} ^ {- \tau s} F (s) & = \int_ {0} ^ {\infty} U (u - \tau) f (u - \tau) \mathrm{e} ^ {- s u} \mathrm{d} u \\ & = \int_ {0} ^ {\infty} U (t - \tau) f (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t \end{array}
$$

以此导出周期函数 $f(t)$ (以 T 为周期) 的 LT 公式

$$
L [ f (t) ] = \frac {\int_ {0} ^ {T} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t}{1 - \mathrm{e} ^ {- T s}}\tag{7.7}
$$

(7.6)式也可表示为

$$
L ^ {- 1} \left[ \mathrm{e} ^ {- \tau s} F (s) \right] = f (t - \tau) (\tau > 0)\tag{7.6) \( ^{'} \}
$$

(2°) 频移性质(象函数的平移)

若 $L[f(t)] = F(s)$ ，则对于任意常数 $s_0$ ，有

$$
L \left[ \mathrm{e} ^ {s _ {0} t} f (t) \right] = F (s - s _ {0})\tag{7.8}
$$

也有

$$
L ^ {- 1} \left[ F (s - s _ {0}) \right] = \mathrm{e} ^ {s _ {0} t} f (t)\tag{7.8) \( ^{'} \}
$$

(3) 微分性质

## (1°) 象原函数的微分性质

设 $L[f(t)] = F(s)$ ，且 $f'(t)$ 也是象原函数，则

$$
L [ f ^ {\prime} (t) ] = s F (s) - f (0 ^ {+})\tag{7.9}
$$

其中 $f(0^{+})=\lim_{t\to0^{+}}f(t)$ . 可推广到 $f^{(k)}(t)(k=1,2,\cdots,n)$ 为象原函数的情况

$$
\begin{array}{r l} L [ f ^ {(n)} (t) ] & = s ^ {n} F (s) - s ^ {n - 1} f (0 ^ {+}) - s ^ {n - 2} f ^ {\prime} (0 ^ {+}) \\ & \quad - \dots - f ^ {(n - 1)} (0 ^ {+}) \end{array}\tag{7.10}
$$

(2°) 象函数的微分性质

若 $L[f(t)] = F(s)$ ，则

$$
L [ (- t) ^ {n} f (t) ] = F ^ {(n)} (s) (n = 0, 1, 2, \dots)\tag{7.11}
$$

亦即

$$
L ^ {- 1} \left[ F ^ {(n)} (s) \right] = (- t) ^ {n} f (t)\tag{7.11)'}
$$

(4) 积分性质

(1°) 象原函数的积分性质

若 $L[f(t)] = F(s)$ ，则

$$
L \left[ \int_ {0} ^ {t} f (\tau) \mathrm{d} \tau \right] = \frac {1}{s} F (s)\tag{7.12}
$$

可推广到积分 $n$ 次情况

$$
L \left[ \int_ {0} ^ {t} \mathrm{d} t \int_ {0} ^ {t _ {1}} \mathrm{d} t \dots \int_ {0} ^ {t _ {n - 1}} f (\tau) \mathrm{d} \tau \right] = \frac {1}{s ^ {n}} F (s)\tag{7.13}
$$

(2°) 象函数的积分性质

若 $L[f(t)] = F(s)$ ，积分 $\int_{s}^{\infty} F(u) \mathrm{d}u$ 收敛，则

$$
L \left[ \frac {f (t)}{t} \right] = \int_ {s} ^ {\infty} F (u) \mathrm{d} u\tag{7.14}
$$

亦即

$$
L ^ {- 1} \left[ \int_ {s} ^ {\infty} F (u) \mathrm{d} u \right] = \frac {f (t)}{t}\tag{7.14)'}
$$

## (5) 卷积性质

若 $L[f(t)] = F(s), L[g(t)] = G(s)$ ，则

$$
L \left[ \int_ {0} ^ {t} f (t - \tau) g (\tau) \mathrm{d} \tau \right] = F (s) \cdot G (s)\tag{7.15}
$$

亦即

$$
L ^ {- 1} [ F (s) G (s) ] = \int_ {0} ^ {t} f (t - \tau) g (\tau) \mathrm{d} \tau\tag{7.15)'}
$$

$$
\left(\text {或} = \int_ {0} ^ {t} f (\tau) g (t - \tau) \mathrm{d} \tau\right)
$$

由拉氏变换的性质首先导出了基本初等函数的拉氏变换公式，若 $L[f(t)] = F(s)$ ，则有下表。

<table><tr><td></td><td><eq>f(t)</eq></td><td><eq>F(s)</eq></td></tr><tr><td>1</td><td>1</td><td><eq>\frac{1}{s}</eq></td></tr><tr><td>2</td><td><eq>e^{kt}</eq></td><td><eq>\frac{1}{s-k}</eq></td></tr><tr><td>3</td><td><eq>t^{m}(m&gt; - 1)</eq></td><td><eq>\frac{\Gamma(m+1)^{[注]}}{s^{m+1}}</eq></td></tr><tr><td>4</td><td><eq>t^{m}e^{kt}</eq></td><td><eq>\frac{\Gamma(m+1)}{(s-k)^{m+1}}</eq></td></tr><tr><td>5</td><td>cosat</td><td><eq>\frac{s}{s^2 + a^2}</eq></td></tr><tr><td>6</td><td>sinat</td><td><eq>\frac{a}{s^2 + a^2}</eq></td></tr><tr><td>7</td><td>chat</td><td><eq>\frac{s}{s^2 - a^2}</eq></td></tr><tr><td>8</td><td>shat</td><td><eq>\frac{a}{s^2 - a^2}</eq></td></tr></table>

例3 求 $L[t^n\mathrm{e}^{at}]$ ，（ $n$ 为 $\geqslant 1$ 的自然数）

解 设 $f(t) = t^n$ ，则 $F(s) = L[t^n] = \frac{n!}{s^{n+1}}$ ，再利用公式(7.8)，得

$$
L \left[ \mathrm{e} ^ {a t} f (t) \right] = F (s - a)
$$

$$
\therefore \quad L [ t ^ {n} \cdot \mathrm{e} ^ {a t} ] = \frac {n !}{(s - a) ^ {n + 1}}.
$$

例4 已知 $F(s) = \frac{s^3 - 4s + 1}{s(s - 1)^3}$ , 求 $L^{-1}[F(s)]$ .

解设

$$
F (s) = \frac {A}{s - 1} + \frac {B}{(s - 1) ^ {2}} + \frac {C}{(s - 1) ^ {3}} + \frac {D}{s}.
$$

用与(5.16)式相类似的留数方法分解 $F(s)$ 成部分分式，则

$$
\begin{array}{r l} A & = \operatorname{Res} [ F (s); 1 ] \\ & = \frac {1}{2 !} \lim _ {s \to 1} \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} [ (s - 1) ^ {3} F (s) ] = \frac {1}{2} \lim _ {s \to 1} \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} \left(\frac {s ^ {3} - 4 s + 1}{s}\right) \\ & = \frac {1}{2} \lim _ {s \to 1} \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} \left(s ^ {2} - 4 + \frac {1}{s}\right) = \frac {1}{2} \lim _ {s \to 1} \left(2 + \frac {2}{s ^ {3}}\right) = 2 \end{array}
$$

$$
B = \operatorname{Res} [ (s - 1) F (s); 1 ]
$$

$$
= \lim _ {s \rightarrow 1} \frac {\mathrm{d}}{\mathrm{d} s} \left(s ^ {2} - 4 + \frac {1}{s}\right) = \lim _ {s \rightarrow 1} \left(2 s - \frac {1}{s ^ {2}}\right) = 1
$$

$$
C = \operatorname{Res} [ (s - 1) ^ {2} F (s); 1 ] = \lim _ {s \rightarrow 1} \left(s ^ {2} - 4 + \frac {1}{s}\right) = - 2
$$

$$
D = \operatorname{Res} [ F (s); 0 ] = \lim _ {s \rightarrow 0} \frac {s ^ {3} - 4 s + 1}{(s - 1) ^ {3}} = - 1
$$

$$
\therefore F (s) = \frac {s ^ {3} - 4 s + 1}{s (s - 1) ^ {3}} = \frac {2}{s - 1} + \frac {1}{(s - 1) ^ {2}} - \frac {2}{(s - 1) ^ {3}} - \frac {1}{s}
$$

$$
\begin{array}{r l} L ^ {- 1} [ F (s) ] & = L ^ {- 1} \left[ \frac {s ^ {3} - 4 s + 1}{s (s - 1) ^ {3}} \right] = 2 L ^ {- 1} \left(\frac {1}{s - 1}\right) \\ & + L ^ {- 1} \left[ \frac {1}{(s - 1) ^ {2}} \right] - L ^ {- 1} \left[ \frac {2 !}{(s - 1) ^ {3}} \right] - L ^ {- 1} \left(\frac {1}{s}\right) \\ & = 2 e ^ {t} + t e ^ {t} - t ^ {2} e ^ {t} - 1 \end{array}
$$

## 3. 拉氏逆变换

定理7.1 若复值函数 $f(t)$ 满足LT存在定理条件，则在 $f(t)$ 的任意连续点处，都有

$$
f (t) = \frac {1}{2 \pi \mathrm{i}} \int_ {\sigma - \mathrm{i} \infty} ^ {\sigma + \mathrm{i} \infty} F (s) \mathrm{e} ^ {s t} \mathrm{d} s\tag{7.16}
$$

其中 $\mathrm{Re}(s)=\sigma>\sigma_{0},\sigma_{0}$ 为 $f(t)$ 的增长指数.

已知象函数去求象原函数,除了可运用 LT 表及拉氏变换性质外,还可用卷积定理及留数方法.

定理 7.2 若 $F(s)$ 的全部奇点 $s_{1}, s_{2}, \cdots, s_{n}$ 都在 $\mathrm{Re}(s) < \sigma$ 内，且当 s 在 $\mathrm{Re}(s) \leqslant \sigma$ 上趋于无穷时， $F(s)$ 趋于零，则

$$
f (t) = L ^ {- 1} [ F (s) ] = \sum_ {k = 1} ^ {n} \mathrm{Res} [ F (s) \mathrm{e} ^ {s t}; s _ {k} ] (t > 0)\tag{7.17}
$$

(证明从略.参见参考书目[1]).

例5 求 $L^{-1}\left[\frac{1}{s^2(s + 1)}\right]$ .

解 $s = 0$ 是 $F(s) = \frac{1}{s^2(s + 1)}$ 的二级极点， $s = -1$ 是 $F(s) = \frac{1}{s^2(s + 1)}$ 的单极点.

$$
\begin{array}{r l}\mathrm{Res} [ F (s) \mathrm{e} ^ {s t}; 0 ]&= \mathrm{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1)}; 0 \right] = \lim _ {s \rightarrow 0} \frac {\mathrm{d}}{\mathrm{d} s} \left[ s ^ {2} \cdot \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1)} \right]\\&= \lim _ {s \rightarrow 0} \frac {[ (s + 1) t - 1 ] \mathrm{e} ^ {s t}}{(s + 1) ^ {2}} = t - 1\end{array}
$$

$$
\begin{array}{r l}\mathrm{Res} [ F (s) \mathrm{e} ^ {s t}; - 1 ]&= \mathrm{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1)}; - 1 \right]\\&= \lim _ {s \rightarrow - 1} (s + 1) \cdot \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1)} = \mathrm{e} ^ {- t}\end{array}
$$

$$
\begin{array}{r l} \therefore & f (t) = \operatorname{Res} [ F (s) \mathrm{e} ^ {s t}; 0 ] + \operatorname{Res} [ F (s) \mathrm{e} ^ {s t}; - 1 ] \\ & = t - 1 + \mathrm{e} ^ {t}. \end{array}
$$

定理7.3（展开定理）如果函数 $F(s)$ 在无穷远点 $\infty$ 处解析，且 $\lim_{s\to \infty}F(s) = 0$ ，即 $F(s)$ 在 $\{Z;R < |Z| < \infty \}$ 内的罗朗展开式为

$$
F (s) = \sum_ {n = 0} ^ {\infty} \frac {a _ {n}}{s ^ {n + 1}}
$$

则

$$
f (t) = L ^ {- 1} [ F (s) ] = \sum_ {n = 0} ^ {\infty} \frac {a _ {n}}{n !} t ^ {n}\tag{7.18}
$$

## 4. 拉氏变换的应用

一个未知函数所满足的常微分方程初值问题与两个未知函数所满足的微分方程组的初值问题经过拉氏变换后，转化为它的象函数所满足的代数方程与代数方程组，解此代数方程与代数方程组，然后再经拉氏逆变换就得到原方程与原方程组的解。这种方法常常在电路理论与自动控制理论的线性系统中应用.

(1) 求常系数线性常微分方程的初值问题

例6 求解微分方程：

$$
y ^ {\prime \prime} (t) + y (t) = 0, y (0) = 2, y ^ {\prime} (0) = 3
$$

解 设 $L[y(t)] = Y(s)$ , 所以

$$
L \left[ y ^ {\prime} (t) \right] = s Y (s) - y (0) = s Y (s) - 2
$$

$$
L \left[ y ^ {\prime \prime} (t) \right] = s ^ {2} Y (s) - s y (0) - y ^ {\prime} (0) = s ^ {2} Y (s) - 2 s - 3
$$

对方程两边进行 LT, 得

$$
s ^ {2} Y (s) - 2 s - 3 + Y (s) = 0
$$

则 $(s^2 + 1)Y(s) = 2s + 3 \Rightarrow Y(s) = \frac{2s + 3}{s^2 + 1} = 2\frac{s}{s^2 + 1} + 3\frac{1}{s^2 + 1}$ 

$$
\begin{array}{r l} y (t) & = L ^ {- 1} [ Y (s) ] = 2 L ^ {- 1} \left(\frac {s}{s ^ {2} + 1}\right) + 3 L ^ {- 1} \left(\frac {1}{s ^ {2} + 1}\right) \\ & = 2 \cos t + 3 \sin t. \end{array}
$$

例7 求解微分方程：

$$
y ^ {\prime \prime} (t) + y (t) = u (t - \pi), y (0) = y ^ {\prime} (0) = 0
$$

设 $L[y(t)] = Y(s)$ ，对方程两边进行 LT，得

$$
(s ^ {2} + 1) Y (s) = \frac {\mathrm{e} ^ {- \pi s}}{s}
$$

则

$$
Y (s) = \frac {\mathrm{e} ^ {- \pi s}}{s (s ^ {2} + 1)} = \frac {\mathrm{e} ^ {- \pi s}}{s} - \frac {s}{s ^ {2} + 1} \mathrm{e} ^ {- \pi s}
$$

$$
\begin{array}{r l} y (t) & = L ^ {\prime - 1} [ Y (s) ] = L ^ {- 1} \left(\frac {e ^ {- \pi s}}{s}\right) - L ^ {- 1} \left[ e ^ {- \pi s} \cdot \frac {s}{s ^ {2} + 1} \right] \\ & = u (t - \pi) - u (t - \pi) \cos (t - \pi) \\ & = \left\{ \begin{array}{l l} 0, & t <   \pi ; \\ 1 - \cos t, & t > \pi . \end{array} \right. \end{array}
$$

(2) 解非常系数线性常微分方程的初值问题

例8 求解微分方程：

$$
t y ^ {\prime \prime} (t) - t y ^ {\prime} (t) - y (t) = 0 (y (0) = 0)
$$

解 设 $L[y(t)] = Y(s)$ ，由公式(7.11)和(7.9)得

$$
L \left[ y ^ {\prime \prime} (t) \right] = s ^ {2} Y (s) - s y (0) - y ^ {\prime} (0)
$$

$\therefore L[ty'(t)] = -[sY(s) - y(0)]' = -sY'(s) - Y(s)$ 

$$
\begin{array}{r l} L [ t y ^ {\prime \prime} (t) ] & = - [ s ^ {2} Y (s) - s y (0) - y ^ {\prime} (0) ] ^ {\prime} \\ & = - s ^ {2} Y ^ {\prime} (s) - 2 s Y (s) + y (0) \\ & = - s ^ {2} Y ^ {\prime} (s) - 2 s Y (s) \end{array}
$$

方程两边取 LT, 得

$$
\begin{array}{l} - s ^ {2} Y ^ {\prime} (s) - 2 s Y (s) + \left[ s Y ^ {\prime} (s) + Y (s) \right] - Y (s) = 0 \\ - s (s - 1) Y ^ {\prime} (s) - 2 s Y (s) = 0 \end{array}
$$

$Y'(s)+\frac{2}{s-1}Y(s)=0$ （转化成全微分形式的微分方程）

$$
\begin{array}{r l} \because & \frac {\mathrm{d}}{\mathrm{d} s} [ (s - 1) ^ {2} Y (s) ] = (s - 1) ^ {2} Y ^ {\prime} (s) + 2 (s - 1) Y (s) \\ & = (s - 1) [ (s - 1) Y ^ {\prime} (s) + 2 Y (s) ] = 0 \end{array}
$$

∴ $(s-1)^{2}Y(s)=c$ (常数)

$$
Y (s) = \frac {c}{(s - 1) ^ {2}}
$$

$$
y (t) = L ^ {- 1} [ Y (s) ] = L ^ {- 1} \left[ \frac {c}{(s - 1) ^ {2}} \right] = c t e ^ {t}.
$$

(3) 解微分方程组的初值问题

例9 求解微分方程组：

$$
\left\{ \begin{array}{l l} y ^ {\prime} (t) = y (t) - x (t) \\ x ^ {\prime} (t) = 5 y (t) - 3 x (t) \end{array} \right. y (0) = 1, x (0) = 2
$$

解 设 $L[y(t)] = Y(s)$ , $L[x(t)] = X(s)$ , 对方程组两边取 LT, 得

$$
\left\{ \begin{array}{l} s Y (s) - y (0) = Y (s) - X (s) \\ s X (s) - x (0) = 5 Y (s) - 3 X (s) \end{array} \right.
$$

即

$$
\left\{ \begin{array}{l} (s - 1) Y (s) + X (s) = 1 \\ 5 Y (s) - (s + 3) X (s) = - 2 \end{array} \right.
$$

$$
\therefore Y (s) = \frac {\left| \begin{array}{c c} 1 & 1 \\ - 2 & - (s + 3) \end{array} \right|}{\left| \begin{array}{c c} s - 1 & 1 \\ 5 & - (s + 3) \end{array} \right|} = \frac {s + 1}{(s + 1) ^ {2} + 1}
$$

$$
X (s) = \frac {\left| \begin{array}{c c} s - 1 & 1 \\ 5 & - 2 \end{array} \right|}{\left| \begin{array}{c c} s - 1 & 1 \\ 5 & - (s + 3) \end{array} \right|} = \frac {2 (s + 1) + 1}{(s + 1) ^ {2} + 1}
$$

取 ILT, 得

$$
y (t) = L ^ {- 1} \left[ \frac {s + 1}{(s + 1) ^ {2} + 1} \right] = e ^ {- t} \cos t
$$

$$
x (t) = L ^ {- 1} \left[ \frac {2 (s + 1) + 1}{(s + 1) ^ {2} + 1} \right] = 2 e ^ {- t} \cos t + e ^ {- t} \sin t.
$$

## 【习题及解答】

1. 求下列函数的拉氏变换

(1) $f(t) = \sin t \cos t$ ; (2) $f(t) = \operatorname{shat}$ ; 

(3) $f(t) = \cos^2 t;$ (4) $f(t) = t^2.$ 

解 (1) $\because f(t) = \sin t\cos t = \frac{1}{2}\sin 2t,$ $\therefore L[f(t)] = \frac{1}{2} L[\sin 2t] = \frac{1}{2}\cdot \frac{2}{s^2 + 4} = \frac{1}{s^2 + 4}.$ 

$$
\begin{array}{r l} L (\mathrm{shat}) & = L \left[ \frac {\mathrm{e} ^ {a t} - \mathrm{e} ^ {- a t}}{2} \right] = \frac {1}{2} \left[ L (\mathrm{e} ^ {a t}) - L (\mathrm{e} ^ {- a t}) \right] \\ & = \frac {1}{2} \left(\frac {1}{s - a} - \frac {1}{s + a}\right) = \frac {a}{s ^ {2} - a ^ {2}}. \end{array} \tag {2}
$$

$$
\begin{array}{r l} & \because f (t) = \cos^ {2} t = \frac {1}{2} (1 + \cos 2 t) \\ & \because L [ f (t) ] = \frac {1}{2} [ L (1 + \cos 2 t) ] = \frac {1}{2} [ L (1) + L (\cos 2 t) ] \\ & \quad = \frac {1}{2} \left[ \frac {1}{s} + \frac {s}{s ^ {2} + 4} \right] = \frac {s ^ {2} + 2}{s (s ^ {2} + 4)}. \end{array}
$$

(4) $L[f(t)] = L(t^2) = \frac{2}{s^3}$ . 

## 2. 求下列函数的拉氏变换

(1) $f(t) = \left\{ \begin{array}{ll}\sin t, & 0\leqslant t\leqslant \pi ;\\ 0, & t > \pi . \end{array} \right.$ (2) $f(t) = \left\{ \begin{array}{ll}0, & 0\leqslant t\leqslant 1;\\ 1, & 1 <   t <   2;\\ 0, & t\geqslant 2. \end{array} \right.$ 

解

$$
\begin{array}{r l} L [ f (t) ] & = \int_ {0} ^ {\infty} f (t) e ^ {- s t} d t = \int_ {0} ^ {\pi} \sin t e ^ {- s t} d t \\ & = \frac {- 1}{s ^ {2} + 1} (e ^ {- s t} \cos t + s e ^ {- s t} \sin t) \Big | _ {0} ^ {\pi} = \frac {1}{s ^ {2} + 1} (e ^ {- \pi s} + 1). \end{array} \tag {1}
$$

(2) $L[f(t)] = \int_{0}^{\infty} f(t) e^{-st} dt = \int_{1}^{2} e^{-st} dt = -\frac{1}{s} e^{-st} \bigg|_{1}^{2} = \frac{1}{s} (e^{-s} - e^{-2s}).$ (Res > 0) 

## 3. 求下列函数的象原函数

(1) $F(s) = \frac{1}{s^2 + 4}$ ; 

$$
F (s) = \frac {s}{(s + 3) (s + 5)}; \tag {2}
$$

(3) $F(s) = \frac{s^3 - s^2 + s - 1}{s^5}.$ 

解 (1) $f(t) = L^{-1}\left[\frac{1}{s^2 + 4}\right] = \frac{1}{2} L^{-1}\left(\frac{2}{s^2 + 4}\right) = \frac{1}{2}\sin 2t.$ 

(2) $\because F(s) = \frac{s}{(s + 3)(s + 5)} = \frac{1}{2}\left[\frac{5}{s + 5} -\frac{3}{s + 3}\right]$ 

$$
\begin{array}{r l} \therefore & f (t) = L ^ {- 1} [ F (s) ] = L ^ {- 1} \left[ \frac {s}{(s + 3) (s + 5)} \right] \\ & = \frac {5}{2} L ^ {- 1} \left(\frac {1}{s + 5}\right) - \frac {3}{2} L ^ {- 1} \left(\frac {1}{s + 3}\right) = \frac {1}{2} (5 e ^ {- 5 t} - 3 e ^ {- 3 t}). \end{array}
$$

(3) $\because F(s) = \frac{s^3 - s^2 + s - 1}{s^5} = \frac{1}{s^2} - \frac{1}{s^3} + \frac{1}{s^4} - \frac{1}{s^5}$ $= \frac{1}{s^2} - \frac{1}{2!} \frac{2!}{s^3} + \frac{1}{3!} \frac{3!}{s^4} - \frac{1}{4!} \frac{4!}{s^5}$ 

$$
\begin{array}{r l} \therefore f (t) & = L ^ {- 1} \left[ \frac {s ^ {3} - s ^ {2} + s - 1}{s ^ {5}} \right] \\ & = L ^ {- 1} \left(\frac {1}{s ^ {2}}\right) - \frac {1}{2 !} L ^ {- 1} \left(\frac {2 !}{s ^ {3}}\right) + \frac {1}{3 !} L ^ {- 1} \left(\frac {3 !}{s ^ {4}}\right) - \frac {1}{4 !} L ^ {- 1} \left(\frac {4 !}{s ^ {5}}\right) \\ & = t - \frac {1}{2 !} t ^ {2} + \frac {1}{3 !} t ^ {3} - \frac {1}{4 !} t ^ {4}. \end{array}
$$

4. 证明 LT 相似性质. 即设 $L[f(t)] = F(s)$ , 则

$$
L [ f (a t) ] = \frac {1}{a} F \left(\frac {s}{a}\right) (a > 0).
$$

证 设 $L[f(t)] = F(s)$ ，由定义

$$
\begin{array}{r l} L [ f (a t) ] & = \int_ {0} ^ {\infty} f (a t) \mathrm{e} ^ {- s t} \mathrm{d} t. \left(\text {令} a t = u, t = \frac {u}{a}, \mathrm{d} t = \frac {\mathrm{d} u}{a}\right) \\ & = \int_ {0} ^ {\infty} f (u) \mathrm{e} ^ {- \frac {s}{a} u} \cdot \frac {\mathrm{d} u}{a} = \frac {1}{a} \int_ {0} ^ {\infty} f (u) \mathrm{e} ^ {- \frac {s}{a} u} \mathrm{d} u = \frac {1}{a} F \left(\frac {s}{a}\right). \end{array}
$$

## 5. 求下列函数的拉氏变换

(1) $f(t) = 1 - te^{t}$ ; (2) $f(t) = \frac{t}{2a}\sin at$ ; 

(3) $f(t) = \mathrm{e}^{-2t}\sin 5t;$ (4) $f(t) = u(3t - 4)$ ; 

(5) $f(t) = t^2 u(t - 1);$ (6) $f(t) = t^{\frac{1}{2}}\mathrm{e}^{-\lambda t};$ 

(7) $f(t) = (t + 1)^{n}(n$ 是一个正整数）；(8) $f(t) = u(t - 1)u(t - 2)$ 

(9) $f(t) = u(t - 2)\sin t.$ 

解 (1) $f(t) = 1 - t\mathrm{e}^t$ 

$$
\begin{array}{r l} F (s) & = L [ f (t) ] = L (1 - t \mathrm{e} ^ {t}) = L (1) - L (t \mathrm{e} ^ {t}) \\ & = \frac {1}{s} + L [ (- t) \mathrm{e} ^ {t} ] \quad (\text {由 LT 的微分性质(7.11)}) \\ & = \frac {1}{s} + [ L (\mathrm{e} ^ {t}) ] _ {s} ^ {\prime} = \frac {1}{s} + \left(\frac {1}{s - 1}\right) ^ {\prime} = \frac {1}{s} - \frac {1}{(s - 1) ^ {2}}. \end{array}
$$

$$
\begin{array}{r l} f (t) & = \frac {t}{2 a} \sin a t = - \frac {1}{2 a} [ (- t) \sin a t ] \\ F (s) & = L [ f (t) ] = L \left[ \frac {t}{2 a} \sin a t \right] = - \frac {1}{2 a} L ^ {- 1} [ (- t) \sin a t ] \\ & = - \frac {1}{2 a} \left(\frac {a}{s ^ {2} + a ^ {2}}\right) ^ {\prime} = - \frac {1}{2 a} \cdot \frac {- 2 a s}{(s ^ {2} + a ^ {2}) ^ {2}} = \frac {s}{(s ^ {2} + a ^ {2}) ^ {2}}. \end{array} \tag {2}
$$

(3) $f(t) = \mathrm{e}^{-2t}\sin 5t$ $F(s) = L[f(t)] = L(\mathrm{e}^{-2t}\sin 5t)$ （由频移性质(7.8)式） $= \frac{5}{(s + 2)^2 + 5^2}.$ 

(4) $f(t) = u(3t - 4)$ 

$$
u (3 t - 4) = \left\{ \begin{array}{l l} 1, & t > \frac {4}{3}; \\ 0, & \text {其他} \end{array} \right.
$$

$$
\begin{array}{r l} F (s) & = L [ f (t) ] = L [ u (3 t - 4) ] \\ & = \int_ {0} ^ {\infty} u (3 t - 4) e ^ {- s t} d t = \int_ {\frac {4}{3}} ^ {\infty} e ^ {- s t} d t = \frac {1}{s} e ^ {- \frac {4}{3} s}. \end{array}
$$

(5) $f(t) = t^2 u(t - 1) = (-t)^2 u(t - 1)$ 

$$
\begin{array}{r l} F (s) & = L [ f (t) ] = L [ t ^ {2} u (t - 1) ] \\ & = L [ (- t) ^ {2} u (t - 1) ] \quad (\text {由微分性质(7.11)式}) \\ & = (L [ u (t - 1) ]) _ {s} ^ {\prime \prime} \quad (\text {由时移性质}) \\ & = \left(\frac {1}{s} \mathrm{e} ^ {- s}\right) ^ {\prime \prime} = \left(\frac {2}{s ^ {3}} + \frac {2}{s ^ {2}} + \frac {1}{s}\right) \mathrm{e} ^ {- s}. \end{array}
$$

(6) $f(t) = t^{\frac{1}{2}}\mathrm{e}^{-\lambda t}$ 

$$
\begin{array}{r l} F (s) & = L [ f (t) ] = L [ t ^ {\frac {1}{2}} \mathrm{e} ^ {- \lambda t} ] \\ & = \frac {\Gamma \left(\frac {1}{2} + 1\right)}{(s + \lambda) ^ {\frac {3}{2}}} = \frac {\Gamma \left(\frac {3}{2}\right)}{(s + \lambda) ^ {\frac {3}{2}}} (\text {由频移性质(7.8)式}) \end{array}
$$

$$
\begin{array}{r l} f (t) & = (t + 1) ^ {n} \quad (n \text {是一个正整数}) \\ & = t ^ {n} + n t ^ {n - 1} + \frac {n (n - 1)}{2} t ^ {n - 2} + \dots + n t + 1 \\ & = n! \frac {t ^ {n}}{n !} + n! \frac {t ^ {n - 1}}{(n - 1) !} + \frac {n !}{2 !} \frac {t ^ {n - 2}}{(n - 2) !} \\ & \qquad + \frac {n !}{3 !} \frac {t ^ {n - 3}}{(n - 3) !} + \dots + \frac {n !}{(n - 1) !} t + \frac {n !}{n !} 1 \\ & = n! \Big [ \frac {t ^ {n}}{n !} + \frac {t ^ {n - 1}}{(n - 1) !} + \frac {1}{2 !} \frac {t ^ {n - 2}}{(n - 2) !} + \frac {1}{3 !} \frac {t ^ {n - 3}}{(n - 3) !} + \dots \\ & \qquad + \frac {1}{(n - 1) !} t + \frac {1}{n !} \cdot 1 \Big ], \end{array} \tag {7}
$$

$$
\begin{array}{r l} \because & L \left(\frac {t ^ {k}}{k !}\right) = \frac {1}{s ^ {k + 1}} (k = 0, 1, 2, \dots , n) \\ \therefore & F (s) = L [ f (t) ] = L [ (t + 1) ^ {n} ] \\ & = n! \left(\frac {1}{s ^ {n + 1}} + \frac {1}{s ^ {n}} + \frac {1}{2 !} \frac {1}{s ^ {n - 1}} + \frac {1}{3 !} \frac {1}{s ^ {n - 2}} + \dots + \frac {1}{(n - 1) !} \frac {1}{s ^ {2}} + \frac {1}{n ! s}\right). \end{array}
$$

$$
\begin{array}{r l} & {\therefore \quad f (t) = u (t - 1) u (t - 2) = \left\{ \begin{array}{l l} {0, t <   2} \\ {1, t > 2} \end{array} \right.} \\ & {\therefore \quad u (t - 1) u (t - 2) = u (t - 2)} \\ & {F (s) = L [ f (t) ] = L [ u (t - 1) u (t - 2) ]} \\ & {\qquad = L [ u (t - 2) ] = \frac {1}{s} \mathrm{e} ^ {- 2 s} (\text {由时移性质(7.6)式})} \end{array}
$$

(9) $f(t) = u(t - 2)\sin t$ ，由定义

$$
\begin{array}{r l} F (s) & = L [ f (t) ] = L [ u (t - 2) \sin t ] = \int_ {0} ^ {\infty} u (t - 2) \sin t e ^ {- s t} d t \\ & = \int_ {2} ^ {\infty} \sin t e ^ {- s t} d t = \frac {- 1}{s ^ {2} + 1} [ (\cos t + s \sin t) e ^ {- s t} ] \Big | _ {2} ^ {\infty} \\ & = \frac {1}{s ^ {2} + 1} (\cos 2 + s \sin 2) e ^ {- 2 s}. \end{array}
$$

6. 求下列周期函数的拉氏变换

(1) $f(t) = \mathrm{e}^{-t}, 0 < t < 2, f(t) = f(t + 2);$ 

(2) 图 7-2 中所示的单位脉冲函数.

解（1）周期函数 $f(t) = \mathrm{e}^{-t}$ ， $(0 < t < 2)$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/8e614d66acdeab665776ac2b1d09ca240a8138c85b2ec2e1ec05cb2ef0ecfb14.jpg)


$f(t) = f(t + 2)$ ，周期 $T = 2$ 

图7-2

$$
\begin{array}{r l} L [ f (t) ] & = \frac {\int_ {0} ^ {2} \mathrm{e} ^ {- t} \mathrm{e} ^ {- s t} \mathrm{d} t}{1 - \mathrm{e} ^ {- 2 s}} = \frac {1}{1 - \mathrm{e} ^ {- 2 s}} \int_ {0} ^ {2} \mathrm{e} ^ {- (s + 1) t} \mathrm{d} t \\ & = \frac {- 1}{(1 - \mathrm{e} ^ {- 2 s}) (s + 1)} \mathrm{e} ^ {- (s + 1) t} \Big | _ {0} ^ {2} = \frac {1 - \mathrm{e} ^ {- 2 (s + 1)}}{(1 - \mathrm{e} ^ {- 2 s}) (s + 1)}. \end{array}
$$

(2) 图 7-2 中所示周期函数表达式为

$f(t) = f_{1}(t), (0 < t < 2)$ 且 $f(t) = f(t + 2), (t > 2)$ 周期 $T = 2$ .

$$
f _ {1} (t) = \left\{ \begin{array}{l l} 1, & 0 <   t <   1; \\ 0, & 1 <   t <   2; \\ 0, & \text {其他}. \end{array} \right.
$$

由公式(7.7)知

$$
F (s) = L [ f (t) ] = \frac {\int_ {0} ^ {1} \mathrm{e} ^ {- s t} \mathrm{d} t}{1 - \mathrm{e} ^ {- 2 s}} = \frac {\frac {1}{s} (1 - \mathrm{e} ^ {- s})}{1 - \mathrm{e} ^ {- 2 s}} = \frac {1}{s (1 + \mathrm{e} ^ {- s})}.
$$

7. 利用(7.2.22)式求下列积分值

(1) $\int_{0}^{+\infty}\frac{\sin\omega t}{t}\mathrm{d}t;$ (2) $\int_{0}^{+\infty}\frac{1}{t} (\mathrm{e}^{-at} - \mathrm{e}^{-bt})\mathrm{d}t,(a > 0,b > 0).$ 

解 (1) $\int_{0}^{+\infty}\frac{\sin\omega t}{t}\mathrm{d}t = \int_{0}^{\infty}L(\sin w t)\mathrm{d}s = \int_{0}^{\infty}\frac{w}{s^{2} + w^{2}}\mathrm{d}s = \arctan \left.\frac{s}{w}\right|_{0}^{\infty} = \frac{\pi}{2}.$ 

$$
\begin{array}{r l} & \int_ {0} ^ {+ \infty} \frac {1}{t} (\mathrm{e} ^ {- a t} - \mathrm{e} ^ {- b t}) \mathrm{d} t (a > 0, b > 0) = \int_ {0} ^ {+ \infty} [ L (\mathrm{e} ^ {- a t} - \mathrm{e} ^ {- b t}) ] \mathrm{d} s \\ & = \int_ {0} ^ {+ \infty} [ L (\mathrm{e} ^ {- a t}) - L (\mathrm{e} ^ {- b t}) ] \mathrm{d} s = \int_ {0} ^ {+ \infty} \left(\frac {1}{s + a} - \frac {1}{s + b}\right) \mathrm{d} s \end{array} \tag {2}
$$

$$
= \ln \frac {s + a}{s + b} \Big | _ {0} ^ {\infty} = - \ln \frac {a}{b} = \ln \frac {b}{a}.
$$

8. 求下列函数的象函数

(1) $f(t) = \int_{0}^{t}\mathrm{e}^{-x}\sin x\mathrm{d}x;$ 

(2) $f(t) = t\int_{0}^{t}\mathrm{e}^{-x}\sin x\mathrm{d}x;$ 

(3) $f(t) = \int_{0}^{t}\frac{\mathrm{e}^{-x}\sin x}{x}\mathrm{d}x;$ 

(4) $f(t) = t\mathrm{e}^{-3t}\sin 2t;$ 

(5) $f(t) = \int_{0}^{t}\mathrm{e}^{-3x}\sin 2x\mathrm{d}x.$ 

解 (1) $f(t) = \int_{0}^{t}\mathrm{e}^{-x}\sin x\mathrm{d}x$ 

$$
\begin{array}{r l} F (s) & = L \Big [ \int_ {0} ^ {t} \mathrm{e} ^ {- x} \sin x \mathrm{d} x \Big ] (\text {由积分性质(7.12)式}) \\ & = \frac {1}{s} L (\mathrm{e} ^ {- t} \sin t) = \frac {1}{s} \cdot \frac {1}{(s + 1) ^ {2} + 1} = \frac {1}{s [ (s + 1) ^ {2} + 1 ]}. \end{array}
$$

$$
\begin{array}{r l} f (t) & = t \int_ {0} ^ {t} \mathrm{e} ^ {- x} \sin x \mathrm{d} x = - (- t) \int_ {0} ^ {t} \mathrm{e} ^ {- x} \sin x \mathrm{d} x \\ F (s) & = L \Big [ t \int_ {0} ^ {t} \mathrm{e} ^ {- x} \sin x \mathrm{d} x \Big ] \\ & = - L \Big [ (- t) \int_ {0} ^ {t} \mathrm{e} ^ {- x} \sin x \mathrm{d} x \Big ] (\text {由微分性质(7.11)式}) \\ & = - \Big [ L \Big (\int_ {0} ^ {t} \mathrm{e} ^ {- x} \sin x \mathrm{d} x \Big) \Big ] _ {s} ^ {\prime} (\text {由第(1)题结果}) \\ & = - \left(\frac {1}{s [ (s + 1) ^ {2} + 1 ]}\right) ^ {\prime} = \frac {3 s ^ {2} + 4 s + 2}{s ^ {2} [ (s + 1) ^ {2} + 1 ] ^ {2}}. \end{array} \tag {2}
$$

(3) $f(t) = \int_{0}^{t}\frac{\mathrm{e}^{-x}\sin x}{x}\mathrm{d}x$ 

$F(s) = L\left[\int_{0}^{t}\frac{\mathrm{e}^{-x}\sin x}{x}\mathrm{d}x\right] = \frac{1}{s} L\left(\frac{\mathrm{e}^{-t}\sin t}{t}\right)$ （由积分性质(7.14)式）

$$
\begin{array}{l} = \frac {1}{s} \int_ {s} ^ {\infty} L (e ^ {- t} \sin t) d s = \frac {1}{s} \int_ {s} ^ {\infty} \frac {1}{(s + 1) ^ {2} + 1} d s = \frac {1}{s} [ \arctan (s + 1) ] \Big | _ {s} ^ {\infty} \\ = \frac {1}{s} \left[ \frac {\pi}{2} - \arctan (s + 1) \right]. \end{array}
$$

(4) $f(t) = t\mathrm{e}^{-3t}\cdot \sin 2t$ 

$$
\begin{array}{r l} F (s) & = L [ f (t) ] = L [ t \mathrm{e} ^ {- 3 t} \cdot \sin 2 t ] = - L [ (- t) \mathrm{e} ^ {- 3 t} \cdot \sin 2 t ] \\ & = - [ L (\mathrm{e} ^ {- 3 t} \sin 2 t) ] _ {s} ^ {\prime} = - \left[ \frac {2}{(s + 3) ^ {2} + 2 ^ {2}} \right] ^ {\prime} = \frac {4 (s + 3)}{[ (s + 3) ^ {2} + 4 ] ^ {2}}. \end{array}
$$

(5) $f(t) = \int_{0}^{t}\mathrm{e}^{-3x}\sin 2x\mathrm{d}x$ 

$$
\begin{array}{r l} F (s) & = L [ f (t) ] = L \left(\int_ {0} ^ {t} \mathrm{e} ^ {- 3 x} \sin 2 x \mathrm{d} x\right) = \frac {1}{s} L (\mathrm{e} ^ {- 3 x} \cdot \sin 2 x) \\ & = \frac {1}{s} \frac {2}{(s + 3) ^ {2} + 2 ^ {2}} = \frac {2}{s [ (s + 3) ^ {2} + 4 ]}. \end{array}
$$

## 9. 求下列函数的拉氏逆变换

(1) $F(s) = \frac{1}{(s - 1)(s - 2)(s - 3)}$ ; (2) $F(s) = \frac{5s + 3}{(s - 1)(s^2 + 2s + 5)}$ ;  
(3) $F(s) = \frac{s}{s^4 + 5s^2 + 4}$ ; (4) $F(s) = \frac{\mathrm{e}^{-s}}{s(s^2 + 1)}$ ;  
(5) $F(s) = \ln \frac{s + 1}{s - 1}$ ; (6) $F(s) = \ln \frac{s^2 + 1}{s^2}$ ;  
(7) $F(s) = \frac{s}{(s^2 + 4)^2}$ ; (8) $F(s) = \frac{s}{(s + 1)^2(s^2 + 1)}$ . 

解 (1) $F(s) = \frac{1}{(s - 1)(s - 2)(s - 3)}$ ，其中 $s_k = k (k = 1, 2, 3)$ 是 $F(s)$ 的单极点，所以

$$
\begin{array}{r l} f (t) & = L ^ {- 1} \left[ \frac {1}{(s - 1) (s - 2) (s - 3)} \right] \\ & = \sum_ {k = 1} ^ {3} \mathrm{Res} \left[ \frac {\mathrm{e} ^ {s t}}{(s - 1) (s - 2) (s - 3)}; s _ {k} \right] \\ & = \frac {\mathrm{e} ^ {t}}{(- 1) \times (- 2)} + \frac {\mathrm{e} ^ {2 t}}{1 \times (- 1)} + \frac {\mathrm{e} ^ {3 t}}{2 \times 1} \end{array}
$$

$$
= \frac {\mathrm{e} ^ {t}}{2} - \mathrm{e} ^ {2 t} + \frac {\mathrm{e} ^ {3 t}}{2}.
$$

$$
\begin{array}{r l} & (2) F (s) = \frac {5 s + 3}{(s - 1) (s ^ {2} + 2 s + 5)} \\ & \because \quad \frac {5 s + 3}{(s - 1) (s ^ {2} + 2 s + 5)} = \frac {A}{s - 1} + \frac {B s + C}{s ^ {2} + 2 s + 5} \\ & \therefore \quad 5 s + 3 = A (s ^ {2} + 2 s + 5) + (s - 1) (B s + C) \\ & \qquad = (A + B) s ^ {2} + (2 A - B + C) s + 5 A - C \end{array}
$$

比较两边 s 的同次幂系数, 定出 A, B, C:

$$
\left\{ \begin{array}{l} A + B = 0 \\ 2 A - B + C = 5 \Rightarrow \left\{ \begin{array}{l} A = 1, \\ B = - 1 \\ 5 A - C = 3 \end{array} \right. \\ C = 2 \end{array} \right.
$$

$$
\begin{array}{r l} \therefore & F (s) = \frac {1}{s - 1} + \frac {- s + 2}{s ^ {2} + 2 s + 5} = \frac {1}{s - 1} - \frac {s + 1}{(s + 1) ^ {2} + 2 ^ {2}} + \frac {3}{2} \frac {2}{(s + 1) ^ {2} + 2 ^ {2}} \\ & f (t) = L ^ {- 1} [ F (s) ] \\ & = L ^ {- 1} \left(\frac {1}{s - 1}\right) - L ^ {- 1} \left[ \frac {s + 1}{(s + 1) ^ {2} + 2 ^ {2}} \right] + \frac {3}{2} L ^ {- 1} \left[ \frac {2}{(s + 1) ^ {2} + 2 ^ {2}} \right] \\ & = e ^ {t} - e ^ {- t} \cdot \cos 2 t + \frac {3}{2} e ^ {- t} \sin 2 t. \end{array}
$$

$$
\begin{array}{l} F (s) = \frac {s}{s ^ {4} + 5 s ^ {2} + 4} = \frac {1}{3} \left(\frac {s}{s ^ {2} + 1} - \frac {s}{s ^ {2} + 4}\right) \\ f (t) = L ^ {- 1} [ F (s) ] = \frac {1}{3} \left[ L ^ {- 1} \left(\frac {s}{s ^ {2} + 1}\right) - L ^ {- 1} \left(\frac {s}{s ^ {2} + 4}\right) \right] \\ = \frac {1}{3} (\cos t - \cos 2 t). \end{array}
$$

$$
\begin{array}{l} F (s) = \frac {\mathrm{e} ^ {- s}}{s (s ^ {2} + 1)} = \mathrm{e} ^ {- s} \left(\frac {1}{s} - \frac {s}{s ^ {2} + 1}\right) = \frac {\mathrm{e} ^ {- s}}{s} - \mathrm{e} ^ {- s} \frac {s}{s ^ {2} + 1} \\ f (t) = L ^ {- 1} [ F (s) ] = L ^ {- 1} \left(\frac {\mathrm{e} ^ {- s}}{s}\right) - L ^ {- 1} \left(\mathrm{e} ^ {- s} \frac {s}{s ^ {2} + 1}\right) \\ = u (t - 1) - \cos (t - 1) u (t - 1). \end{array}
$$

$$
F (s) = \ln \frac {s + 1}{s - 1} \tag {5}
$$

$= -\int_{s}\left(\frac{1}{u + 1} -\frac{1}{u - 1}\right)\mathrm{d}u$ （由象函数的积分性质(7.14)式） $= -L\Big[\frac{g(t)}{t}\Big].$ 

其中 $g(t) = L^{-1}\left(\frac{1}{s + 1} -\frac{1}{s - 1}\right) = \mathrm{e}^{-t} - \mathrm{e}^{t}$ 

$$
\therefore \quad F (s) = - L \left[ \frac {\mathrm{e} ^ {- t} - \mathrm{e} ^ {t}}{t} \right] = L \left(\frac {\mathrm{e} ^ {t} - \mathrm{e} ^ {- t}}{t}\right)
$$

$$
f (t) = L ^ {- 1} [ F (s) ] = - \frac {\mathrm{e} ^ {- t} - \mathrm{e} ^ {t}}{t} = \frac {\mathrm{e} ^ {t} - \mathrm{e} ^ {- t}}{t} = 2 \frac {\mathrm{sh} t}{t}
$$

$$
F (s) = \ln \frac {s ^ {2} + 1}{s ^ {2}} = - 2 \int_ {s} ^ {\infty} \left(\frac {u}{u ^ {2} + 1} - \frac {1}{u}\right) \mathrm{d} u
$$

(由积分性质(7.14)式)

$$
\because L ^ {- 1} \left(\frac {s}{s ^ {2} + 1} - \frac {1}{s}\right) = \cos t - 1
$$

$$
\therefore \quad F (s) = - 2 L \left(\frac {\cos t - 1}{t}\right) = L \left[ \frac {2 (1 - \cos t)}{t} \right],
$$

$$
f (t) = L ^ {- 1} [ F (s) ] = - 2 \cdot \frac {\cos t - 1}{t} = \frac {2}{t} (1 - \cos t).
$$

$$
F (s) = \frac {s}{(s ^ {2} + 4) ^ {2}} = - \frac {1}{4} \frac {- 4 s}{(s ^ {2} + 4) ^ {2}} = \frac {- 1}{4} \left(\frac {2}{s ^ {2} + 2 ^ {2}}\right) ^ {\prime}
$$

$\because L^{-1}\left(\frac{2}{s^2 + 2^2}\right) = \sin 2t$ （由微分性质有 $L[-t)\sin 2t] = \left(\frac{2}{s^2 + 2^2}\right)'$ ）

$$
\begin{array}{r l} \therefore & L ^ {- 1} [ F (s) ] = L ^ {- 1} \left[ - \frac {1}{4} \frac {s}{(s + 4) ^ {2}} \right] = \frac {- 1}{4} L ^ {- 1} \left[ \left(\frac {2}{s ^ {2} + 2 ^ {2}}\right) ^ {\prime} \right] \\ & = - \frac {1}{4} (- t) \sin 2 t = \frac {t}{4} \sin 2 t. \end{array}
$$

$$
F (s) = \frac {s}{(s + 1) ^ {2} (s ^ {2} + 1)} = \frac {1}{2} \left[ \frac {1}{s ^ {2} + 1} - \frac {1}{(s + 1) ^ {2}} \right]
$$

$$
\begin{array}{r l} f (t) & = L ^ {- 1} [ F (s) ] = \frac {1}{2} L ^ {- 1} \left(\frac {1}{s ^ {2} + 1} - \frac {1}{(s + 1) ^ {2}}\right) \\ & = \frac {1}{2} \left[ L ^ {- 1} \left(\frac {1}{s ^ {2} + 1}\right) - L ^ {- 1} \left(\frac {1}{(s + 1) ^ {2}}\right) \right] = \frac {1}{2} (\sin t - t e ^ {- t}) \end{array}
$$

10. 求下列函数的卷积

(1) $\sin t * \cos t$ ; (2) $t * e^t$ ; 

(3) $f(t)*u(t - a),(a > 0)$ ; (4) $t*\mathrm{sht}$ . 

解

$$
\begin{array}{r l} \sin t * \cos t & = \int_ {0} ^ {t} \sin \tau \cos (t - \tau) d \tau \\ & = \frac {1}{2} \int_ {0} ^ {t} \left\{\sin [ \tau + (t - \tau) ] + \sin [ \tau - (t - \tau) ] \right\} d \tau \\ & = \frac {1}{2} \int_ {0} ^ {t} [ \sin t + \sin (2 \tau - t) ] d \tau \\ & = \frac {t}{2} \sin t + \frac {1}{2} \int_ {0} ^ {t} \sin (2 \tau - t) d \tau \\ & = \frac {t}{2} \sin t - \frac {1}{4} \cos (2 \tau - t) \Big | _ {0} ^ {t} \\ & = \frac {t}{2} \sin t - \frac {1}{4} [ \cos t - \cos (- t) ] = \frac {t}{2} \sin t. \end{array} \tag {1}
$$

$$
\begin{array}{r l} t * \mathrm{e} ^ {t} & = \int_ {0} ^ {t} \tau \mathrm{e} ^ {t - \tau} \mathrm{d} \tau = \mathrm{e} ^ {t} \int_ {0} ^ {t} \tau \mathrm{e} ^ {- \tau} \mathrm{d} \tau \\ & = - \mathrm{e} ^ {t} \int_ {0} ^ {t} \tau \mathrm{de} ^ {- \tau} = - \mathrm{e} ^ {t} \left[ \tau e ^ {- \tau} | _ {0} ^ {t} - \int_ {0} ^ {t} \mathrm{e} ^ {- \tau} \mathrm{d} \tau \right] \\ & = - \mathrm{e} ^ {t} [ t \mathrm{e} ^ {- t} + \mathrm{e} ^ {- t} - 1 ] = \mathrm{e} ^ {t} - t - 1. \end{array}
$$

$$
\begin{array}{r l} f (t) * u (t - a) & = u (t - a) * f (t) = \int_ {0} ^ {t} u (\tau - a) f (t - \tau) \mathrm{d} \tau \\ & = \left\{ \begin{array}{l l} 0, t <   a; \\ \int_ {a} ^ {t} f (t - \tau) a \tau , t \geqslant a. \end{array} \right. \end{array} \tag {3}
$$

$$
\begin{array}{r l} t * \mathrm{sh} t & = \mathrm{sh} t * t = \int_ {0} ^ {t} \mathrm{sh} \tau (t - \tau) \dot {\mathrm{d}} \tau = t \int_ {0} ^ {t} \mathrm{sh} \tau \mathrm{d} \tau - \int_ {0} ^ {t} \tau \mathrm{sh} \tau \mathrm{d} \tau \\ & = t \mathrm{ch} \tau | _ {0} ^ {t} - \tau \mathrm{ch} \tau | _ {0} ^ {t} + \int_ {0} ^ {t} \mathrm{ch} \tau \mathrm{d} \tau = t (\mathrm{ch} t - 1) - t \mathrm{ch} t + \mathrm{sh} t \\ & = \mathrm{sh} t - t. \end{array} \tag {4}
$$

11. 求下列微分方程的解

(1) $y'' + 2y' - 3y = e^{-t}, y(0) = 0, y'(0) = 1;$ 

(2) $y'' - y = 4\sin t + 5\cos 2t, y(0) = -1, y'(0) = -2;$ 

(3) $y'' - 2y' + 2y = 2e^t \cos t, y(0) = y'(0) = 0;$ 

(4) $y^{(4)} + 2y'' + y = 0, y(0) = y'(0) = y'''(0) = 0, y''(0) = 1;$ 

$$
y ^ {\prime \prime} + 4 y = \left\{ \begin{array}{l l} 1, & 0 \leqslant t \leqslant 4; \\ 0, & t > 4. \end{array} \right. y (0) = 3, y ^ {\prime} (0) = - 2.
$$

解 (1) $\left\{ \begin{array}{l} y'' + 2y' - 3y = e^{-t} \\ y(0) = 0, y'(0) = 1 \end{array} \right.$ 

设 $L[y(t)] = Y(s), L[y'(t)] = sY(s) - y(0) = sY(s)$ 

$$
L \left[ y ^ {\prime \prime} (t) \right] = s ^ {2} Y (s) - s y (0) - y ^ {\prime} (0) = s ^ {2} Y (s) - 1
$$

方程两边取 LT, 得

$$
s ^ {2} Y (s) - 1 + 2 s Y (s) - 3 Y (s) = \frac {1}{s + 1}
$$

$$
(s ^ {2} + 2 s - 3) Y (s) = \frac {1}{s + 1} + 1 = \frac {s + 2}{s + 1}
$$

$$
Y (s) = \frac {s + 2}{(s + 1) (s ^ {2} + 2 s - 3)} = \frac {s + 2}{(s + 1) (s - 1) (s + 3)}
$$

$s_1 = -1, s_2 = 1, s_3 = -3$ 为 $Y(s)$ 的三个单极点，则

$$
\begin{array}{r l} y (t) & = L ^ {- 1} [ Y (s) ] = \sum_ {k = 1} ^ {3} \mathrm{Res} [ Y (s) e ^ {s t}; s _ {k} ] \\ & = \mathrm{Res} \Big [ \frac {(s + 2) e ^ {s t}}{(s + 1) (s - 1) (s + 3)}; - 1 \Big ] + \mathrm{Res} \Big [ \frac {(s + 2) e ^ {s t}}{(s + 1) (s - 1) (s + 3)}; 1 \Big ] \\ & \quad + \mathrm{Res} \Big [ \frac {(s + 2) e ^ {s t}}{(s + 1) (s - 1) (s + 3)}; - 3 \Big ] \\ & = \frac {e ^ {- t}}{(- 2) \times 2} + \frac {3 e ^ {t}}{2 \times 4} + \frac {- e ^ {- 3 t}}{(- 2) \times (- 4)} \\ & = - \frac {1}{4} e ^ {- t} + \frac {3}{8} e ^ {t} - \frac {1}{8} e ^ {- 3 t}. \\ & \text {(2)} \left\{ \begin{array}{l l} y ^ {\prime \prime} - y = 4 \sin t + 5 \cos 2 t \\ y (0) = - 1, y ^ {\prime} (0) = - 2 \end{array} \right. \\ & \text {设} \quad L [ y (t) ] = Y (s), L [ y ^ {\prime} (t) ] = s Y (s) - y (0) = s Y (s) + 1 \\ & \quad L [ y ^ {\prime \prime} (t) ] = s ^ {2} Y (s) - s y (0) - y ^ {\prime} (0) = s ^ {2} Y (s) + s + 2 \end{array}
$$

方程两边取 LT, 得

$$
\begin{array}{r l} & s ^ {2} Y (s) + s + 2 - Y (s) = 4 \frac {1}{s ^ {2} + 1} + 5 \frac {s}{s ^ {2} + 2 ^ {2}} \\ & (s ^ {2} - 1) Y (s) = \frac {4}{s ^ {2} + 1} + \frac {5 s}{s ^ {2} + 2 ^ {2}} - (s + 2) \\ & Y (s) = \frac {4}{(s ^ {2} - 1) (s ^ {2} + 1)} + \frac {5 s}{(s ^ {2} - 1) (s ^ {2} + 2 ^ {2})} - \frac {s + 2}{s ^ {2} - 1} \\ & \quad = 2 \left(\frac {1}{s ^ {2} - 1} - \frac {1}{s ^ {2} + 1}\right) + s \left(\frac {1}{s ^ {2} - 1} - \frac {1}{s ^ {2} + 2 ^ {2}}\right) - \frac {s}{s ^ {2} - 1} - \frac {2}{s ^ {2} - 1} \\ & \quad = - \frac {2}{s ^ {2} + 1} - \frac {s}{s ^ {2} + 2 ^ {2}} \end{array}
$$

$$
y (t) = L ^ {- 1} [ Y (s) ] = - 2 \sin t - \cos 2 t.
$$

$$
\left\{ \begin{array}{l} y ^ {\prime \prime} - 2 y ^ {\prime} + 2 y = 2 \mathrm{e} ^ {t} \cos t \\ y (0) = y ^ {\prime} (0) = 0 \end{array} \right. \tag {3}
$$

令 $L[y(t)] = Y(s)$ ，方程两边取LT.

$$
s ^ {2} Y (s) - 2 s Y (s) + 2 Y (s) = 2 \frac {s - 1}{(s - 1) ^ {2} + 1}
$$

$$
(s ^ {2} - 2 s + 2) Y (s) = \frac {2 (s - 1)}{(s - 1) ^ {2} + 1}
$$

$$
Y (s) = \frac {2 (s - 1)}{[ (s - 1) ^ {2} + 1 ] ^ {2}} = - \left[ \frac {1}{(s - 1) ^ {2} + 1} \right] ^ {\prime}
$$

因为由 LT 的象函数微分性质知, 如果 $L[f(t)] = F(s)$ , 则

$L[(-t)f(t)] = F'(s)$ ，即 $L^{-1}[F'(s)] = -tf(t) = (-t)L^{-1}[F(s)]$ 

$$
\begin{array}{r l} \because & L ^ {- 1} \left[ \frac {1}{(s - 1) ^ {2} + 1} \right] = e ^ {t} \sin t \\ \therefore & L ^ {- 1} \left\{\frac {2 (s - 1)}{[ (s - 1) ^ {2} + 1 ] ^ {2}} \right\} = - L ^ {- 1} \left[ \left(\frac {1}{(s - 1) ^ {2} + 1}\right) ^ {\prime} \right] \\ & = - (- t) L ^ {- 1} \left[ \frac {1}{(s - 1) ^ {2} + 1} \right] = t e ^ {t} \sin t. \end{array}
$$

$$
\left\{ \begin{array}{l} y ^ {(4)} + 2 y ^ {\prime \prime} + y = 0 \\ y (0) = y ^ {\prime} (0) = y ^ {\prime \prime} (0) = 0, y ^ {\prime \prime} (0) = 1 \end{array} \right. \tag {4}
$$

设 $L[y(t)] = Y(s)$ ，则

$$
L [ y ^ {\prime} (t) ] = s Y (s) - y (0) = s Y (s)
$$

$$
\begin{array}{r l} & L [ y ^ {\prime \prime} (t) ] = s ^ {2} Y (s) - s y (0) - y ^ {\prime} (0) = s ^ {2} Y (s) \\ & L [ y ^ {\prime \prime \prime} (t) ] = s ^ {3} Y (s) - s ^ {2} y (0) - s y ^ {\prime} (0) - y ^ {\prime \prime} (0) = s ^ {3} Y (s) - 1 \\ & L [ y ^ {(4)} (t) ] = s ^ {4} Y (s) - s ^ {3} y (0) - s ^ {2} y ^ {\prime} (0) - s y ^ {\prime \prime} (0) - y ^ {\prime \prime \prime} (0) \\ & \qquad = s ^ {4} Y (s) - s \end{array}
$$

方程两边取 LT, 得

$$
\begin{array}{l} s ^ {4} Y (s) - s + 2 s ^ {2} Y (s) + Y (s) = 0 \\ (s ^ {4} + 2 s ^ {2} + 1) Y (s) = s \\ Y (s) = \frac {s}{(s ^ {2} + 1) ^ {2}} = \frac {1}{2} \frac {2 s}{(s ^ {2} + 1) ^ {2}} = - \frac {1}{2} \left(\frac {1}{s ^ {2} + 1}\right) ^ {\prime} \end{array}
$$

$$
\therefore y (t) = L ^ {- 1} \left[ \frac {2}{(s ^ {2} + 1) ^ {2}} \right] = L ^ {- 1} \left[ - \frac {1}{2} \left(\frac {1}{s ^ {2} + 1}\right) ^ {\prime} \right] = \frac {1}{2} t \sin t
$$

$$
(5) y ^ {\prime \prime} + 4 y = \left\{ \begin{array}{l l} 1, & 0 \leqslant t \leqslant 4; \\ 0, & t > 4, \end{array} \right. y (0) = 3, y ^ {\prime} (0) = - 2
$$

方程两边取 LT(令 $L[y(t)] = Y(s)$ )，

$$
\begin{array}{r l} & s ^ {2} Y (s) - s y (0) - y ^ {\prime} (0) + 4 Y (s) = \int_ {0} ^ {4} \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{s} (1 - \mathrm{e} ^ {- 4 s}) \\ & (s ^ {2} + 4) Y (s) - 3 s + 2 = \frac {1}{s} (1 - \mathrm{e} ^ {- 4 s}) \\ & Y (s) = \frac {1 - \mathrm{e} ^ {- 4 s}}{s (s ^ {2} + 4)} + \frac {3 s - 2}{s ^ {2} + 4} \\ & \quad = \frac {1}{s (s ^ {2} + 4)} + \frac {3 s - 2}{s ^ {2} + 4} - \mathrm{e} ^ {- 4 s} \left[ \frac {1}{s (s ^ {2} + 4)} \right] \\ & \quad = \frac {1}{4} \left(\frac {1}{s} - \frac {s}{s ^ {2} + 4}\right) + 3 \frac {s}{s ^ {2} + 2 ^ {2}} - \frac {2}{s ^ {2} + 2 ^ {2}} - \frac {1}{4} \left(\frac {\mathrm{e} ^ {- 4 s}}{s} - \frac {s \mathrm{e} ^ {- 4 s}}{s ^ {2} + 2 ^ {2}}\right) \\ & y (t) = \frac {1}{4} (1 - \cos 2 t) + 3 \cos 2 t - \sin 2 t \\ & \quad - \frac {1}{4} [ 1 - \cos 2 (t - 4) ] u (t - 4) \end{array}
$$

12. 求下列积分方程的解

$$
\begin{array}{l} (1) y (t) + \int_ {0} ^ {t} y (t - u) \mathrm{e} ^ {u} \mathrm{d} u = 2 t - 3; \\ (2) y (t) - \int_ {0} ^ {t} (t - \tau) y (\tau) \mathrm{d} \tau = t. \end{array}
$$

解（1）令 $L[y(t)] = Y(s)$ ，对积分方程

$$
y (t) + \int_ {0} ^ {t} y (t - u) \mathrm{e} ^ {u} \mathrm{d} u = 2 t - 3 \quad \text {即} y (t) + y (t) * \mathrm{e} ^ {t} = 2 t - 3
$$

两边取LT得

$$
Y (s) + Y (s) \cdot \frac {1}{s - 1} = \frac {2}{s ^ {2}} - \frac {3}{s}
$$

$$
Y (s) \left[ 1 + \frac {1}{s - 1} \right] = \frac {2 - 3 s}{s ^ {2}},
$$

$$
Y (s) = \frac {(2 - 3 s) (s - 1)}{s ^ {3}} = \frac {- 3 s ^ {2} + 5 s - 2}{s ^ {3}} = - \frac {3}{s} + \frac {5}{s ^ {2}} - \frac {2}{s ^ {3}}
$$

$$
\begin{array}{l} y (t) = L ^ {- 1} [ Y (s) ] = - 3 L ^ {- 1} \left(\frac {1}{s}\right) + 5 L ^ {- 1} \left(\frac {1}{s ^ {2}}\right) - L ^ {- 1} \left(\frac {2 !}{s ^ {3}}\right) \\ = - 3 + 5 t - t ^ {2}. \end{array}
$$

(2) 令 $L[y(t)] = Y(s)$ , 对积分方程

$$
y (t) - \int_ {0} ^ {t} (t - \tau) y (\tau) \mathrm{d} \tau = t \quad \text {即} y (t) - t * y (t) = t
$$

两边取LT得

$$
Y (s) - \frac {1}{s ^ {2}} Y (s) = \frac {1}{s ^ {2}}
$$

$$
Y (s) = \frac {1}{s ^ {2} - 1}
$$

$$
y (t) = L ^ {- 1} [ Y (s) ] = L ^ {- 1} \left(\frac {1}{s ^ {2} - 1}\right) = \mathrm{sht}.
$$

13. 求下列微分方程组的解.

$$
\left\{ \begin{array}{l} x ^ {\prime} + x - y = \mathrm{e} ^ {t} \\ y ^ {\prime} + 3 x - 2 y = 2 \mathrm{e} ^ {t} \end{array} \right. x (0) = y (0) = 1; \tag {1}
$$

$$
\left\{ \begin{array}{l} (2 x ^ {\prime \prime} - x ^ {\prime} + 9 x) - (y ^ {\prime \prime} + y ^ {\prime} + 3 y) = 0 \\ (2 x ^ {\prime \prime} + x ^ {\prime} + 7 x) - (y ^ {\prime \prime} - y ^ {\prime} + 5 y) = 0 \end{array} \right. \tag {2}
$$

$$
x (0) = x ^ {\prime} (0) = 1, y (0) = y ^ {\prime} (0) = 0;
$$

$$
\left\{ \begin{array}{l l} x ^ {\prime \prime} + 2 x + \int_ {0} ^ {t} y (t) \mathrm{d} t = t, \\ x (0) = 1, x ^ {\prime} (0) = - 1; \\ x ^ {\prime \prime} + 2 x ^ {\prime} + y = \sin 2 t, \end{array} \right. \tag {3}
$$

$$
\left\{ \begin{array}{l} y ^ {\prime} - 2 z ^ {\prime} = f (t) \\ y ^ {\prime \prime} - z ^ {\prime \prime} + z = 0 \end{array} \right. y (0) = y ^ {\prime} (0) = z (0) = z ^ {\prime} (0) = 0. \tag {4}
$$

$$
\text { 解 } \quad (1) \left\{ \begin{array}{l l} x ^ {\prime} + x - y = e ^ {t} \\ y ^ {\prime} + 3 x - 2 y = 2 e ^ {t} \end{array} \right. x (0) = y (0) = 1
$$

设 $L[x(t)] = X(s), L[y(t)] = Y(s)$ 

$$
L \left[ x ^ {\prime} (t) \right] = s X (s) - x (0) = s X (s) - 1
$$

$$
L \left[ y ^ {\prime} (t) \right] = s Y (s) - y (0) = s Y (s) - 1
$$

微分方程组两式的两边取 LT，得一个 $X(s)$ 与 $Y(s)$ 的二元一次方程组

$$
\left\{ \begin{array}{l} s X (s) - 1 + X (s) - Y (s) = \frac {1}{s - 1}, \\ s Y (s) - 1 + 3 X (s) - 2 Y (s) = \frac {2}{s - 1} \end{array} \right.
$$

或 $\left\{(s + 1)X(s) - Y(s) = \frac{1}{s - 1} +1 = \frac{s}{s - 1}\right.$ ，即 $Y(s) = (s + 1)X(s) - \frac{s}{s - 1}$ 

(i) 

$$
3 X (s) + (s - 2) Y (s) = \frac {2}{s - 1} + 1 = \frac {s + 1}{s - 1}\tag{ii}
$$

(i) 式代入(ii)式, 得

$$
3 X (s) + (s - 2) \left[ (s + 1) X (s) - \frac {s}{s - 1} \right] = \frac {s + 1}{s - 1}
$$

$$
(s ^ {2} - s + 1) X (s) = \frac {s + 1}{s - 1} + \frac {s (s - 2)}{s - 1} = \frac {s ^ {2} - s + 1}{s - 1}
$$

$$
X (s) = \frac {1}{s - 1},\tag{iii}
$$

所以有 $x(t) = \mathrm{e}^t$ . (iii) 代入(i) 得

$$
\begin{array}{r l} Y (s) & = (s + 1) \frac {1}{s - 1} - \frac {s}{s + 1} = \frac {1}{s - 1} \\ & \therefore y (t) = e ^ {t} \end{array}
$$

$$
\begin{array}{r l} & {(2) \left\{ \begin{array}{l l} (2 x ^ {\prime \prime} - x ^ {\prime} + 9 x) - (y ^ {\prime \prime} + y ^ {\prime} + 3 y) = 0 \\ (2 x ^ {\prime \prime} + x ^ {\prime} + 7 x) - (y ^ {\prime \prime} - y ^ {\prime} + 5 y) = 0 \end{array} \right.} \\ & {\qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad x (0) = x ^ {\prime} (0) = 1, y (0) = y ^ {\prime} (0) = 0} \end{array} \tag {2}
$$

设 $L[x(t)] = X(s), L[y(t)] = Y(s)$ ，微分方程组两边取LT，得

$$
\left\{ \begin{array}{l} 2 [ s ^ {2} X (s) - s - 1 ] - [ s X (s) - 1 ] + 9 X (s) - [ s ^ {2} Y (s) + s Y (s) + 3 Y (s) ] = 0 \\ 2 [ s ^ {2} X (s) - s - 1 ] + [ s X (s) - 1 ] + 7 X (s) - [ s ^ {2} Y (s) - s Y (s) + 5 Y (s) ] = 0 \end{array} \right.
$$

$$
\left\{ \begin{array}{l} (2 s ^ {2} - s + 9) X (s) - 2 s - 1 - (s ^ {2} + s + 3) Y (s) = 0 \\ (2 s ^ {2} + s + 7) X (s) - 2 s - 3 - (s ^ {2} + s + 5) Y (s) = 0 \end{array} \right.\tag{i}
$$

(ii) 

(i)一(ii)得

$$
X (s) = \frac {1}{s - 1} - Y (s)\tag{iii}
$$

(iii) 代入(i) 得

$$
(2 s ^ {2} - s + 9) \left[ \frac {1}{s - 1} - Y (s) \right] - (s ^ {2} + s + 3) Y (s) = 2 s + 1
$$

$$
3 (s ^ {2} + 4) Y (s) = \frac {2 s ^ {2} - s + 9}{s - 1} - (2 s + 1) = \frac {1 0}{s - 1}
$$

$$
\begin{array}{r l} Y (s) & = \frac {1 0}{3} \frac {1}{(s - 1) (s ^ {2} + 4)} = \frac {1 0}{3} \cdot \frac {1}{5} \left[ \frac {1}{s - 1} - \frac {s + 1}{s ^ {2} + 4} \right] \\ & = \frac {2}{3} \left[ \frac {1}{s - 1} - \frac {s}{s ^ {2} + 2 ^ {2}} - \frac {1}{2} \frac {2}{s ^ {2} + 2 ^ {2}} \right] \\ & \therefore y (t) = L ^ {- 1} [ Y (s) ] = \frac {1}{3} (2 e ^ {t} - 2 \cos 2 t - \sin 2 t) \end{array}\tag{iv}
$$

(v) 

(iv) 代入(iii) 得

$$
\begin{array}{r l} X (s) & = \frac {1}{s - 1} - \frac {2}{3} \left[ \frac {1}{s - 1} - \frac {s}{s ^ {2} + 2 ^ {2}} - \frac {1}{2} \frac {2}{s ^ {2} + 2 ^ {2}} \right] \\ & = \frac {1}{3} \frac {1}{s - 1} + \frac {2}{3} \left[ \frac {s}{s ^ {2} + 2 ^ {2}} \right] + \frac {1}{3} \frac {2}{s ^ {2} + 2 ^ {2}} \end{array}
$$

$$
\therefore \quad x (t) = L ^ {- 1} [ X (s) ] = \frac {1}{3} (\mathrm{e} ^ {t} + 2 \cos 2 t + \sin 2 t)
$$

$$
\left\{ \begin{array}{l l} x ^ {\prime \prime} + 2 x + \int_ {0} ^ {t} y (\tau) \mathrm{d} r = t \\ x (0) = 1, x ^ {\prime} (0) = - 1, y (0) = 4 \\ x ^ {\prime \prime} + 2 x ^ {\prime} + y = \sin 2 t, \end{array} \right. \tag {3}
$$

设 $L[x(t)] = X(s), L[y(t)] = Y(s)$ 

$$
L \left[ x ^ {\prime} (t) \right] = s X (s) - x (0) = s X (s) - 1
$$

$$
L \left[ x ^ {\prime \prime} (t) \right] = s ^ {2} X (s) - s x (0) - x ^ {\prime} (0) = s ^ {2} X (s) - s + 1
$$

$$
L \left[ \int_ {0} ^ {t} y (\tau) \mathrm{d} \tau \right] = \frac {1}{s} Y (s)
$$

微分积分方程组两边取 LT. 得

$$
\left\{ \begin{array}{l} s ^ {2} X (s) - s + 1 + 2 X (s) + \frac {1}{s} Y (s) = \frac {1}{s ^ {2}} \\ s ^ {2} X (s) - s + 1 + 2 [ s X (s) - 1 ] + Y (s) = \frac {2}{s ^ {2} + 2 ^ {2}} \end{array} \right.
$$

即

$$
\left\{ \begin{array}{l} (s ^ {2} + 2) X (s) + \frac {1}{s} Y (s) = \frac {1}{s ^ {2}} + s - 1 \\ (s ^ {2} + 2 s) X (s) + Y (s) = \frac {2}{s ^ {2} + 2 ^ {2}} + s + 1 \end{array} \right.\tag{i}
$$

(ii) 

(i) $\times s - (\mathrm{ii})$ 得

$$
\begin{array}{r l} (s ^ {3} + 2 s - s ^ {2} - 2 s) X (s) & = \frac {1}{s} + s ^ {2} - s - \frac {2}{s ^ {2} + 2 ^ {2}} - s + 1 \\ & = \frac {s ^ {5} - 2 s ^ {4} + 3 s ^ {3} - 7 s ^ {2} - 6 s + 4}{s (s ^ {2} + 2 ^ {2})} \end{array}
$$

$$
s ^ {2} (s - 1) X (s) = \frac {s ^ {5} - 2 s ^ {4} + 3 s ^ {3} - 7 s ^ {2} - 6 s + 4}{s (s ^ {2} + 2 ^ {2})}
$$

$$
\begin{array}{r l} X (s) & = \frac {s ^ {5} - 2 s ^ {4} + 3 s ^ {3} - 7 s ^ {2} - 6 s + 4}{s ^ {3} (s - 1) (s ^ {2} + 2 ^ {2})} \\ & = \frac {A}{s} + \frac {B}{s ^ {2}} + \frac {C}{s ^ {3}} + \frac {D}{s - 1} + \frac {E s + F}{s ^ {2} + 2 ^ {2}} \end{array}
$$

比较下式中 s 的同次幂系数, 有

$$
\begin{array}{r l} s ^ {5} - 2 s ^ {4} + 3 s ^ {3} - 7 s ^ {2} - 6 s + 4 & = A s ^ {2} (s - 1) (s ^ {2} + 4) + B s (s - 1) (s ^ {2} + 4) \\ & \quad + C (s - 1) (s ^ {2} + 4) + D s ^ {3} (s ^ {2} + 4) + (E s \\ & \quad + F) (s - 1) s ^ {3}, \end{array}
$$

得

$$
\left\{ \begin{array}{l} A + D + E = 1 \\ - A + B + F - E = - 2 \\ 4 A - B + C + 4 D - F = 3 \\ - 4 A + 4 B - C = - 7 \\ - 4 B + 4 C = - 6 \\ - 4 C = 4 \end{array} \right.
$$

解之，得

$$
A = \frac {5}{2}, B = \frac {1}{2}, C = - 1, D = - \frac {7}{5}, E = - \frac {1}{1 0}, F = - \frac {1}{1 0}.
$$

$$
\begin{array}{r l} \therefore & X (s) = \frac {5}{2} \frac {1}{s} + \frac {1}{2} \frac {1}{s ^ {2}} - \frac {1}{s ^ {3}} - \frac {7}{5} \frac {1}{s - 1} \\ & - \frac {1}{1 0} \left(\frac {s}{s ^ {2} + 2 ^ {2}} + \frac {1}{2} \frac {2}{s ^ {2} + 2 ^ {2}}\right) \\ \therefore & x (t) = L ^ {- 1} [ X (s) ] = \frac {5}{2} + \frac {1}{2} t - \frac {1}{2} t ^ {2} - \frac {7}{5} e ^ {t} - \frac {1}{2 0} (2 \cos 2 t + \sin 2 t) \end{array}\tag{iii}
$$

(iii)代入(ii)得

$$
\begin{array}{r l} Y (s) & = \frac {2}{s ^ {2} + 2 ^ {2}} + s + 1 - s (s + 2) X (s) \\ & = \frac {2}{s ^ {2} + 2 ^ {2}} + s + 1 - s (s + 2) \left[ \frac {5}{2} \frac {1}{s} + \frac {1}{2} \frac {1}{s ^ {2}} - \frac {1}{s ^ {3}} - \frac {7}{5} \frac {1}{s - 1} \right. \\ & \quad \left. - \frac {1}{1 0} \cdot \frac {s + 1}{s ^ {2} + 2 ^ {2}} \right] \\ & = \frac {2}{s ^ {2} + 2 ^ {2}} + s + 1 - \frac {5}{2} (s + 2) - \frac {1}{2} \frac {s + 2}{s} + \frac {s + 2}{s ^ {2}} \\ & \quad + \frac {7}{5} \frac {s (s + 2)}{s - 1} + \frac {s}{1 0} \frac {(s + 1) (s + 2)}{s ^ {2} + 2 ^ {2}} \\ & = \frac {2}{s ^ {2} + 2 ^ {2}} - \frac {3}{2} s - \frac {9}{2} + \frac {2}{s ^ {2}} + \frac {7}{5} \left(s + 3 + \frac {3}{s - 1}\right) \\ & \quad + \frac {1}{1 0} \left(s + 3 - \frac {2 s}{s ^ {2} + 2 ^ {2}} - \frac {1 2}{s ^ {2} + 2 ^ {2}}\right) \\ & = \frac {4}{5} \frac {1}{s ^ {2} + 2 ^ {2}} - \frac {1}{5} \frac {s}{s ^ {2} + 2 ^ {2}} + \frac {2}{s ^ {2}} + \frac {2 1}{5} \frac {1}{s - 1} \\ & \therefore y (t) = L ^ {- 1} [ Y (s) ] = \frac {2}{5} \sin 2 t - \frac {1}{5} \cos 2 t + 2 t + \frac {2 1}{5} e ^ {t}. \end{array}
$$

$$
\begin{array}{r l} {(4) \left\{ \begin{array}{l l} {y ^ {\prime} - 2 z ^ {\prime} = f (t)} \\ {y ^ {\prime \prime} - z ^ {\prime \prime} + z = 0} \end{array} \right.} & {y (0) = y ^ {\prime} (0) = z (0) = z ^ {\prime} (0) = 0} \\ {\text {设} L [ y (t) ] = Y (s),} & {L [ z (t) ] = Z (s), \quad L [ f (t) ] = F (s)} \\ {L [ y ^ {\prime} (t) ] = s Y (s)} & {L [ z ^ {\prime} (t) ] = s Z (s)} \\ {L [ y ^ {\prime \prime} (t) ] = s ^ {2} Y (s)} & {L [ z ^ {\prime \prime} (t) ] = s ^ {2} Z (s)} \end{array}
$$

方程组两边取 LT, 得

$$
\left\{ \begin{array}{l} s Y (s) - 2 s Z (s) = F (s) \\ s ^ {2} Y (s) - s ^ {2} Z (s) + Z (s) = 0 \end{array} \right.\tag{i}
$$

(ii) 

(i) $\times s - (\mathrm{ii})$ ，得

$$
(s ^ {2} - 1) Z (s) - 2 s ^ {2} Z (s) = s F (s)
$$

$$
Z (s) = - \frac {s}{s ^ {2} + 1} F (s)\tag{iii}
$$

$$
\begin{array}{r l} \therefore & z (t) = L ^ {- 1} [ Z (s) ] = - f (t) * \cos t \\ & = - \int_ {0} ^ {t} f (\tau) \cos (t - \tau) \mathrm{d} \tau \end{array}
$$

(iii) 代入(i)，得

$$
s Y (s) - 2 s \left[ - \frac {s}{s ^ {2} + 1} F (s) \right] = F (s)
$$

$$
s Y (s) = \left(1 - \frac {2 s ^ {2}}{s ^ {2} + 1}\right) F (s) = \frac {1 - s ^ {2}}{1 + s ^ {2}} F (s)
$$

$$
Y (s) = \frac {1 - s ^ {2}}{s (1 + s ^ {2})} F (s) = \left(\frac {1}{s} - \frac {2 s}{1 + s ^ {2}}\right) F (s)
$$

$$
y (t) = L ^ {- 1} [ Y (s) ] = (1 - 2 \cos t) * f (t) = \int_ {0} ^ {t} (1 - 2 \cos \tau) f (t - \tau) \mathrm{d} \tau
$$

或

$$
y (t) = \int_ {0} ^ {t} f (\tau) [ 1 - 2 \cos (t - \tau) ] d \tau
$$

## 附表 I 某些保角映射及其示意图

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/1a44424391cdcce623ba4c40f7c5807c4eb47b78bfb9e0196090b4c3c28be462.jpg)



(1)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/a643e30aed229e5a6cc8ca2839ab1515e47c0f87737e3c287dc72dfedd0afad3.jpg)



(2)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/8e574cb640fe09e9a8436c4c9d6867cdf16488c40ab3c5ac62af9d59dab598be.jpg)



(3)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/77cb3f64afa3a9ea8e46b440f5e08cf881020b4abafa0d676c3cb8ea321deb3d.jpg)



(4)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/3d4b4ebb-73ad-4c39-9f0d-811d28abbbee/cb612bcbe74a125c070176330f2f63d657ed10a7f81f116d09b11ce201e88b10.jpg)


## 附表Ⅱ 留数公式表

<table><tr><td>函数</td><td>条件</td><td>孤立奇点类型</td><td>在z0点的留数公式</td></tr><tr><td>1. f(z)</td><td>lim(z-z0)f(z)=0</td><td>可去奇点</td><td>Res[f(z); z0]=0</td></tr><tr><td>2. g(z)/h(z)</td><td>z0是g(z)与h(z)的同级零点</td><td>可去奇点</td><td>Res[g(z)/h(z); z0]=0</td></tr><tr><td>3. f(z)</td><td>z0是f(z)的m(m≥1)级极点</td><td>m级极点(m≥1)</td><td>Res[f(z); z0]=1/(m-1)!·limd(m-1)/dz(m-1)[(z-z0)m f(z)]</td></tr><tr><td>4. f(z)</td><td>lim(z-z0)f(z)存在且不为零</td><td>单极点</td><td>Res[f; z0]···=lim(z-z0)f(z)</td></tr><tr><td>5. g(z)/h(z)</td><td>g(z0)≠0h(z0)=0h'(z0)≠0</td><td>单极点</td><td>Res(g/h;z0)=g(z0)/h'(z0)</td></tr><tr><td>6. g(z)/h(z)</td><td>z0是g(z)的k级零点,是h(z)的k+1级零点</td><td>单极点</td><td>Res(g/h;z0)=(k+1)g(k)(z0)/h(k+1)(z0)</td></tr><tr><td>7. g(z)/h(z)</td><td>g(z0)≠0h(z0)=h'(z0)=0h''(z0)≠0</td><td>二级极点</td><td>Res(g/h;z0)=2g'(z0)/h''(z0)-2g(z0)h''(z0)/[h''(z0)]2</td></tr><tr><td>函数</td><td>条件</td><td>孤立奇点类型</td><td>在<eq>z_0</eq>点的留数公式</td></tr><tr><td>8. <eq>\frac{g(z)}{(z-z_0)^2}</eq></td><td><eq>g(z_0) \neq 0</eq></td><td>二级极点</td><td><eq>\text{Res}\left[\frac{g(z)}{(z-z_0)^2}; z_0\right] = g'(z_0)</eq></td></tr><tr><td>9. <eq>f(z)</eq></td><td><eq>f(z) = \frac{\varphi(z)}{(z-z_0)^k}, \varphi(z)</eq>在<eq>z_0</eq>点解析,<eq>\varphi(z_0) \neq 0.</eq></td><td><eq>k</eq>级极点</td><td><eq>\text{Res}[f(z); z_0] = \lim_{z \to z} \frac{\varphi^{(k-1)}(z)}{(k-1)!}</eq></td></tr><tr><td>10. <eq>\frac{g(z)}{h(z)}</eq></td><td><eq>z_0</eq>是<eq>g(z)</eq>的<eq>l</eq>级零点,是<eq>h(z)</eq>的<eq>l+k</eq>级零点.</td><td><eq>k</eq>级极点</td><td><eq>\text{Res}\left[\frac{g(z)}{h(z)}; z_0\right] = \lim_{z \to z} \frac{\varphi^{(k-1)}(z)}{(k-1)!}</eq>其中<eq>\varphi(z) = (z-z_0)^k \cdot \frac{g(z)}{h(z)}.</eq></td></tr></table>

## 附表Ⅲ 某些定积分的计算公式

<table><tr><td>积分类型</td><td>条件</td><td>公式</td></tr><tr><td>1. <eq>I = \int_{0}^{2\pi} R(\cos\theta, \sin\theta) \mathrm{d}\theta</eq></td><td><eq>R</eq>为有理函数,在<eq>\theta</eq>处连续</td><td><eq>I = 2\pi \mathrm{i} \sum [f(z) \text{在单位圆内孤立奇点处的留数}]</eq>其中<eq>f(z) = \frac{1}{\mathrm{i}z} R \left( \frac{z^2 + 1}{2z}, \frac{z^2 - 1}{2zi} \right)</eq></td></tr><tr><td>2. <eq>I = \int_{-\infty}^{+\infty} f(x) \mathrm{d}x</eq></td><td>(i) <eq>f(z)</eq>在实轴上无奇点(ii) <eq>f(z)</eq>在<eq>\mathfrak{C}</eq>上只有有限个极点(iii) <eq>|f(z)| \leqslant \frac{M}{|z|^2}</eq>,对充分大<eq>|z|</eq></td><td><eq>I = 2\pi \mathrm{i} \sum [f(z) \text{在上半平面内极点处的留数}]</eq></td></tr><tr><td>3. <eq>I = \int_{-\infty}^{+\infty} \frac{P(x)}{Q(x)} \mathrm{d}x</eq></td><td>(i) <eq>P(z)</eq>和<eq>Q(z)</eq>分别为<eq>z</eq>的<eq>n</eq>次和<eq>m</eq>次多项式(ii) <eq>m \geqslant n + 2</eq>(iii) <eq>Q(z)</eq>在实轴上没有零点</td><td><eq>I = 2\pi \mathrm{i} \sum \left\{ \frac{P(z)}{Q(z)} \text{在上半平面极点处的留数} \right\}</eq></td></tr><tr><td>4. <eq>I = \int_{-\infty}^{+\infty} e^{i\alpha x} \cdot f(x) \mathrm{d}x</eq><eq>(\alpha &gt; 0)</eq></td><td>(i) <eq>f(z)</eq>在实轴上无奇点;(ii) <eq>f(z)</eq>在<eq>\mathfrak{C}</eq>上只有有限个极点;(iii) <eq>|f(z)| \leqslant \frac{M}{|z|}</eq>,对充分大<eq>|z|</eq>. (若<eq>f(z) = \frac{P(z)}{Q(z)}, m \geqslant n + 1</eq>)</td><td><eq>I = 2\pi \mathrm{i} \sum \{ e^{i\alpha x} f(z) \text{在上半平面极点处的留数} \}</eq></td></tr><tr><td>5. <eq>I_1 = \int_{-\infty}^{+\infty} \cos(\alpha x) f(x) \mathrm{d}(x)</eq><eq>(\alpha &gt; 0)</eq></td><td><eq>f(z)</eq>条件同4.</td><td><eq>I_1 = \operatorname{Re} \left[ \int_{-\infty}^{+\infty} e^{i\alpha x} f(x) \mathrm{d}x \right]</eq></td></tr><tr><td>6. <eq>I_2 = \int_{-\infty}^{+\infty} \sin(ax) f(x) \, d(x)</eq><eq>(a &gt; 0)</eq></td><td><eq>f(z)</eq> 条件同4.</td><td><eq>I_2 = \text{Im}\left[\int_{-\infty}^{+\infty} e^{iax} f(x) \, dx\right]</eq></td></tr><tr><td>7. <eq>I = \int_{-\infty}^{+\infty} \frac{P(x)}{Q(x)} \, dx</eq></td><td>(i) <eq>P(z)</eq> 和 <eq>Q(z)</eq> 分别为 <eq>z</eq> 的 <eq>n</eq> 次和 <eq>m</eq> 次多项式(ii) <eq>m \geqslant n + 2</eq>(iii) <eq>Q(z)</eq> 在实轴上有单极点 <eq>b_1, b_2, \cdots, b_l</eq>. <eq>(l \leqslant m)</eq></td><td><eq>I = 2\pi i \sum \left\{ \frac{P(z)}{Q(z)} \text{在上半平面极点处留数} \right\} + \pi i \sum_{j=1}^{l} \text{Res}\left[ \frac{P(z)}{Q(z)}; b_j \right]</eq></td></tr><tr><td>8. <eq>I = \int_{-\infty}^{+\infty} e^{iax} \cdot \frac{P(x)}{Q(x)} \, dx</eq><eq>(a &gt; 0)</eq></td><td>(i) <eq>P(z)</eq> 和 <eq>Q(z)</eq> 分别为 <eq>z</eq> 的 <eq>n</eq> 次和 <eq>m</eq> 次多项式(ii) <eq>m \geqslant n + 1</eq>(iii) <eq>Q(z)</eq> 在实轴上有单极点 <eq>b_1, b_2, \cdots, b_l</eq> (<eq>l \leqslant m</eq>)</td><td><eq>I = 2\pi i \sum \left\{ e^{iax} \frac{P(z)}{Q(z)} \text{在上半平面极点处留数} \right\} + \pi i \sum_{j=1}^{l} \text{Res}\left[ e^{iax} \frac{P(z)}{Q(z)}; b_j \right]</eq></td></tr><tr><td>9. <eq>I_1 = \int_{-\infty}^{+\infty} \cos(ax) \frac{P(x)}{Q(x)} \, dx</eq><eq>a &gt; 0</eq></td><td><eq>P(z)</eq> 与 <eq>Q(z)</eq> 条件同8</td><td><eq>I_1 = \text{Re}\left[ \int_{-\infty}^{+\infty} e^{iax} \frac{P(x)}{Q(x)} \, dx \right]</eq></td></tr><tr><td>10. <eq>I_2 = \int_{-\infty}^{+\infty} \sin(ax) \cdot \frac{P(x)}{Q(x)} \, dx</eq></td><td><eq>P(z)</eq> 与 <eq>Q(z)</eq> 条件同8</td><td><eq>I_2 = \text{Im}\left[ \int_{-\infty}^{+\infty} e^{iax} \frac{P(x)}{Q(x)} \, dx \right]</eq></td></tr></table>


附表Ⅳ 拉普拉斯变换主要公式表


<table><tr><td>f(t)</td><td><eq>F(s)=\int_{-\infty}^{+\infty}f(t)e^{-st}dt</eq></td></tr><tr><td>1. <eq>a_1f_1(t)+a_2f_2(t)</eq></td><td><eq>a_1F_1(s)+a_2F_2(s),a_1</eq>和<eq>a_2</eq>为常数</td></tr><tr><td>2. <eq>f(at)</eq></td><td><eq>\frac{1}{a}F\left(\frac{s}{a}\right)a&gt;0</eq></td></tr><tr><td>3. <eq>f(t-t_0)u(t-t_0)</eq></td><td><eq>e^{-st}F(s)\quad t_0&gt;0</eq></td></tr><tr><td>4. <eq>e^{s_0t}f(t)</eq></td><td><eq>F(s-s_0)</eq></td></tr><tr><td>5. <eq>f^{(n)}(t)</eq></td><td><eq>s^nF(s)-s^{n-1}f(0^+) - \cdots - f^{(n-1)}(0^+)</eq>,要求<eq>f^{(m)}(t)(m=1,2,\cdots,n-1)</eq>是象原函数</td></tr><tr><td>6. <eq>(-t)^n f(t)</eq></td><td><eq>F^{(n)}(s)</eq></td></tr><tr><td>7. <eq>\frac{1}{t}f(t)</eq></td><td><eq>\int_{s}^{\infty}F(s)ds</eq></td></tr><tr><td>8. <eq>\int_{0}^{t}f(t)dt</eq></td><td><eq>\frac{1}{s}F(s)</eq></td></tr><tr><td>9. <eq>\int_{0}^{t}f_1(\tau)f_2(t-\tau)dt</eq></td><td><eq>F_1(s)F_2(s)</eq></td></tr><tr><td>10. <eq>f(t)=f(t+T)</eq></td><td><eq>\frac{\int_{0}^{T}f(t)e^{-st}dt}{1-e^{-Ts}}</eq></td></tr><tr><td>11. <eq>\lim_{t\to 0}f(t)=\lim_{s\to\infty}sF(s)</eq></td><td></td></tr><tr><td>12. <eq>\lim_{t\to\infty}f(t)=\lim_{s\to 0}sF(s)</eq></td><td>要求<eq>\lim_{t\to+\infty}f(t)</eq>存在,<eq>sF(s)</eq>的奇点在<eq>\text{Re}(s)&lt;\sigma_0</eq>内</td></tr></table>

## 附表 V 拉普拉斯变换简表

<table><tr><td></td><td>f(t)</td><td>F(s)</td></tr><tr><td>1</td><td>1</td><td><eq>\frac{1}{s}</eq></td></tr><tr><td>2</td><td><eq>e^{at}</eq></td><td><eq>\frac{1}{s-a}</eq></td></tr><tr><td>3</td><td><eq>t^{m} \quad (m &gt;-1)</eq></td><td><eq>\frac{\Gamma(m+1)}{s^{m+1}}</eq></td></tr><tr><td>4</td><td><eq>t^{m}e^{at} \quad (m &gt;-1)</eq></td><td><eq>\frac{\Gamma(m+1)}{(s-a)^{m+1}}</eq></td></tr><tr><td>5</td><td>sinat</td><td><eq>\frac{a}{s^2+a^2}</eq></td></tr><tr><td>6</td><td>cosat</td><td><eq>\frac{s}{s^2+a^2}</eq></td></tr><tr><td>7</td><td>shat</td><td><eq>\frac{a}{s^2-a^2}</eq></td></tr><tr><td>8</td><td>chat</td><td><eq>\frac{s}{s^2-a^2}</eq></td></tr><tr><td>9</td><td>tsinat</td><td><eq>\frac{2as}{(s^2+a^2)^2}</eq></td></tr><tr><td>10</td><td>tcosat</td><td><eq>\frac{s^2-a^2}{(s^2+a^2)^2}</eq></td></tr><tr><td>11</td><td>tshat</td><td><eq>\frac{2as}{(s^2-a^2)^2}</eq></td></tr><tr><td>12</td><td>tchat</td><td><eq>\frac{s^2+a^2}{(s^2-a^2)^2}</eq></td></tr><tr><td>13</td><td><eq>t^{m} \sin at \quad (m &gt; -1)</eq></td><td><eq>\frac{\Gamma(m+1)}{2i(s^2+a^2)^{m-1}} \cdot [(s+ia)^{m+1}-(s-ia)^{m+1}]</eq></td></tr><tr><td>14</td><td><eq>t^{m} \cos at \quad (m &gt; -1)</eq></td><td><eq>\frac{\Gamma(m+1)}{2(s^2+a^2)^{m+1}} \cdot [(s+ia)^{m+1}+(s-ia)^{m+1}]</eq></td></tr><tr><td>15</td><td><eq>e^{-bt} \sin at</eq></td><td><eq>\frac{a}{(s+b)^2 + a^2}</eq></td></tr><tr><td>16</td><td><eq>e^{-bt} \cos at</eq></td><td><eq>\frac{s+b}{(s+b)^2 + a^2}</eq></td></tr><tr><td>17</td><td><eq>e^{-bt} \sin(at+c)</eq></td><td><eq>\frac{(s+b)\text{sinc} + a\text{cosc}}{(s+b)^2 + a^2}</eq></td></tr><tr><td>18</td><td><eq>e^{-bt} \cos(at+c)</eq></td><td><eq>\frac{(s+b)\text{cosc} - a\text{sinc}}{(s+b)^2 + a^2}</eq></td></tr><tr><td>19</td><td><eq>\sin^2 at</eq></td><td><eq>\frac{2a^2}{s(s^2 + 4a^2)}</eq></td></tr><tr><td>20</td><td><eq>\cos^2 at</eq></td><td><eq>\frac{s^2 + 2a}{s(s^2 + 4a^2)}</eq></td></tr><tr><td>21</td><td><eq>\sin at \sin bt</eq></td><td><eq>\frac{2abs}{[s^2 + (a+b)^2][s^2 + (a-b)^2]}</eq></td></tr><tr><td>22</td><td><eq>e^{at} - e^{bt}</eq></td><td><eq>\frac{a-b}{(s-a)(s-b)}</eq></td></tr><tr><td>23</td><td><eq>ae^{at} - be^{bt}</eq></td><td><eq>\frac{(a-b)s}{(s-a)(s-b)}</eq></td></tr><tr><td>24</td><td><eq>\frac{1}{a}\sin at - \frac{1}{b}\sin bt</eq></td><td><eq>\frac{b^2 - a^2}{(s^2 + a^2)(s^2 + b^2)}</eq></td></tr><tr><td>25</td><td>cosat - cosbt</td><td><eq>\frac{(b^2 - a^2)s}{(s^2 + a^2)(s^2 + b^2)}</eq></td></tr><tr><td>26</td><td><eq>\frac{1}{a^3} (at - \sin at)</eq></td><td><eq>\frac{1}{s^2 (s^2 + a^2)}</eq></td></tr><tr><td>27</td><td><eq>\frac{1}{a^1} (\cos at - 1) + \frac{1}{2a^2} t^2</eq></td><td><eq>\frac{1}{s^3 (s^2 + a^2)}</eq></td></tr><tr><td>28</td><td><eq>\frac{1}{a^4} (\text{chat} - 1) - \frac{1}{2a^2} t^2</eq></td><td><eq>\frac{1}{s^2 (s^2 - a^2)}</eq></td></tr><tr><td>29</td><td><eq>\frac{1}{2a^3} (\sin at - at \cos at)</eq></td><td><eq>\frac{1}{(s^2 + a^2)^2}</eq></td></tr><tr><td>30</td><td><eq>\frac{1}{2a} (\sin at + at \cos at)</eq></td><td><eq>\frac{s^2}{(s^2 + a^2)^2}</eq></td></tr><tr><td>31</td><td><eq>\frac{1}{a^4} (1 - \cos at) - \frac{t}{2a^3} \sin at</eq></td><td><eq>\frac{1}{s(s^2 + a^2)^2}</eq></td></tr><tr><td>32</td><td><eq>(1 - at)e^{-at}</eq></td><td><eq>\frac{s}{(s + a)^2}</eq></td></tr><tr><td>33</td><td><eq>t\left(1 - \frac{a}{2}t\right)e^{-at}</eq></td><td><eq>\frac{s}{(s + a)^3}</eq></td></tr><tr><td>34</td><td><eq>\frac{1}{a}(1 - e^{-at})</eq></td><td><eq>\frac{1}{s(s + a)}</eq></td></tr><tr><td>35[1]</td><td><eq>\frac{1}{ab} + \frac{1}{b - a}\left(\frac{e^{-bt}}{b} - \frac{e^{-at}}{a}\right)</eq></td><td><eq>\frac{1}{s(s + a)(s + b)}</eq></td></tr><tr><td>36[1]</td><td><eq>\frac{e^{-at}}{(b-a)(c-a)}+\frac{e^{-bt}}{(a-b)(c-b)}+\frac{e^{-ct}}{(a-c)(b-c)}</eq></td><td><eq>\frac{1}{(s+a)(s+b)(s+c)}</eq></td></tr><tr><td>37[1]</td><td><eq>\frac{ae^{-at}}{(c-a)(a-b)}+\frac{be^{-bt}}{(a-b)(b-c)}+\frac{ce^{-ct}}{(b-c)(c-a)}</eq></td><td><eq>\frac{s}{(s+a)(s+b)(s+c)}</eq></td></tr><tr><td>38[1]</td><td><eq>\frac{a^2e^{-at}}{(c-a)(b-a)}+\frac{b^2e^{-bt}}{(a-b)(c-b)}+\frac{c^2e^{-ct}}{(b-c)(a-c)}</eq></td><td><eq>\frac{s^2}{(s+a)(s+b)(s+c)}</eq></td></tr><tr><td>39[1]</td><td><eq>\frac{e^{-at}-e^{-bt}[1-(a-b)t]}{(a-b)^2}</eq></td><td><eq>\frac{1}{(s+a)(s+b)^2}</eq></td></tr><tr><td>40[1]</td><td><eq>\frac{[a-b(a-b)t]e^{-bt}-ae^{-at}}{(a-b)^2}</eq></td><td><eq>\frac{s}{(s+a)(s+b)^2}</eq></td></tr><tr><td>41</td><td><eq>e^{-at}-e^{\frac{at}{2}}\left(\cos\frac{\sqrt{3}at}{2}-\sqrt{3}\sin\frac{\sqrt{3}at}{2}\right)</eq></td><td><eq>\frac{3a^2}{s^3+a^3}</eq></td></tr><tr><td>42</td><td>sinatchat-cosatshat</td><td><eq>\frac{4a^3}{s^4+4a^4}</eq></td></tr><tr><td>43</td><td><eq>\frac{1}{2a^2}\sinatshat</eq></td><td><eq>\frac{s}{s^4+4a^4}</eq></td></tr><tr><td>44</td><td><eq>\frac{1}{2a^3}(\text{shat} - \text{sinat})</eq></td><td><eq>\frac{1}{s^4 - a^4}</eq></td></tr><tr><td>45</td><td><eq>\frac{1}{2a^2}(\text{chat} - \text{cosat})</eq></td><td><eq>\frac{s}{s^4 - a^4}</eq></td></tr><tr><td>46</td><td><eq>\frac{1}{\sqrt{\pi t}}</eq></td><td><eq>\frac{1}{\sqrt{s}}</eq></td></tr><tr><td>47</td><td><eq>2\sqrt{\frac{t}{\pi}}</eq></td><td><eq>\frac{1}{s\sqrt{s}}</eq></td></tr><tr><td>48</td><td><eq>\frac{1}{\sqrt{xt}}e^{at}(1 + 2at)</eq></td><td><eq>\frac{s}{(s-a)\sqrt{(s-a)}}</eq></td></tr><tr><td>49</td><td><eq>\frac{1}{2\sqrt{\pi t^3}}(e^{bt} - e^{at})</eq></td><td><eq>\sqrt{s-a} - \sqrt{s-b}</eq></td></tr><tr><td>50</td><td><eq>\frac{1}{\sqrt{\pi t}}\cos 2\sqrt{at}</eq></td><td><eq>\frac{1}{\sqrt{s}}e^{-\frac{a}{s}}</eq></td></tr><tr><td>51</td><td><eq>\frac{1}{\sqrt{\pi t}}\text{ch}2\sqrt{at}</eq></td><td><eq>\frac{1}{\sqrt{s}}e^{\frac{a}{s}}</eq></td></tr><tr><td>52</td><td><eq>\frac{1}{\sqrt{\pi a}}\sin 2\sqrt{at}</eq></td><td><eq>\frac{1}{s\sqrt{s}}e^{-\frac{a}{s}}</eq></td></tr><tr><td>53</td><td><eq>\frac{1}{\sqrt{\pi a}}\text{sh}2\sqrt{at}</eq></td><td><eq>\frac{1}{s\sqrt{s}}e^{\frac{a}{s}}</eq></td></tr><tr><td>54</td><td><eq>\frac{1}{t}(e^{bt} - e^{at})</eq></td><td><eq>\ln \frac{s - a}{s - b}</eq></td></tr><tr><td>55</td><td><eq>\frac{2}{t} \text{shat}</eq></td><td><eq>\ln \frac{s+a}{s-a}</eq></td></tr><tr><td>56</td><td><eq>\frac{2}{t}(1-\cos at)</eq></td><td><eq>\ln \frac{s^2 + a^2}{s^2}</eq></td></tr><tr><td>57</td><td><eq>\frac{2}{t}(1-\text{chat})</eq></td><td><eq>\ln \frac{s^2 - a^2}{s^2}</eq></td></tr><tr><td>58</td><td><eq>\frac{1}{t}\sin at</eq></td><td><eq>\arctan \frac{a}{s}</eq></td></tr><tr><td>59</td><td><eq>\frac{1}{t}(\text{chat} - \cos bt)</eq></td><td><eq>\ln \sqrt{\frac{s^2 + b^2}{s^2 - a^2}}</eq></td></tr><tr><td>60[2]</td><td><eq>\frac{1}{\pi t}\sin(2a\sqrt{t})</eq></td><td><eq>\text{erf}\left(\frac{a}{\sqrt{s}}\right)</eq></td></tr><tr><td>61[2]</td><td><eq>\frac{1}{\sqrt{\pi t}}e^{-2a\sqrt{t}} \quad (a&gt;0)</eq></td><td><eq>\frac{1}{\sqrt{s}}e^{\frac{a^2}{s}}\text{erfc}\left(\frac{a}{\sqrt{s}}\right)</eq></td></tr><tr><td>62</td><td><eq>\text{erfc}\left(\frac{a}{2\sqrt{t}}\right)</eq></td><td><eq>\frac{1}{s}e^{-a\sqrt{s}}</eq></td></tr><tr><td>63</td><td><eq>\frac{1}{\sqrt{t}}e^{-\frac{a^2}{4t}} \quad (a\geqslant 0)</eq></td><td><eq>\sqrt{\frac{\pi}{s}}e^{-a\sqrt{s}}</eq></td></tr><tr><td>64</td><td><eq>\text{erf}\left(\frac{t}{2a}\right) \quad (a&gt;0)</eq></td><td><eq>\frac{1}{s}e^{a^2 s^2}\text{erfc}(as)</eq></td></tr><tr><td>65</td><td><eq>\frac{1}{\sqrt{\pi(t+a)}} (a&gt;0)</eq></td><td><eq>\frac{1}{\sqrt{s}} e^{as} \operatorname{erfc}(\sqrt{as})</eq></td></tr><tr><td>66</td><td><eq>\frac{1}{\sqrt{a}} \operatorname{erf}(\sqrt{at})</eq></td><td><eq>\frac{1}{s \sqrt{s+a}}</eq></td></tr><tr><td>67</td><td><eq>\frac{1}{\sqrt{a}} e^{at} \operatorname{erf}(\sqrt{at})</eq></td><td><eq>\frac{1}{\sqrt{s(s-a)}}</eq></td></tr><tr><td>68</td><td><eq>\frac{1}{\sqrt{\pi t}} - \sqrt{a} e^{at} \operatorname{erfc}(\sqrt{at})</eq></td><td><eq>\frac{1}{\sqrt{s}+\sqrt{a}}</eq></td></tr><tr><td>69</td><td><eq>e^{at} \operatorname{erfc}(\sqrt{at})</eq></td><td><eq>\frac{1}{\sqrt{s}(\sqrt{s}+\sqrt{a})}</eq></td></tr><tr><td>70</td><td><eq>\left[\frac{t}{a}\right] (a&gt;0)</eq></td><td><eq>\frac{1}{s(e^{at}-1)}</eq></td></tr><tr><td>71</td><td><eq>| \cos at | (a&gt;0)</eq></td><td><eq>\frac{1}{s^2 + a^2} \left( s + \text{ch}^{-1} \frac{\pi s}{2a} \right)</eq></td></tr><tr><td>72</td><td><eq>| \sin at | (a&gt;0)</eq></td><td><eq>\frac{a}{s^2 + a^2} \text{cth} \frac{\pi s}{2a}</eq></td></tr><tr><td>73</td><td><eq>\delta(t)</eq></td><td>1</td></tr><tr><td>74</td><td><eq>\delta(t-a) (a&gt;0)</eq></td><td><eq>e^{-as}</eq></td></tr><tr><td>75</td><td><eq>\delta'(t)</eq></td><td>s</td></tr><tr><td>76</td><td>sgnt</td><td><eq>\frac{2}{s}</eq></td></tr><tr><td>77</td><td>u(t)</td><td><eq>\frac{1}{s}</eq></td></tr><tr><td>78</td><td>tu(t)</td><td><eq>\frac{1}{s^2}</eq></td></tr><tr><td>79</td><td><eq>t^m u(t) \quad (m &gt; -1)</eq></td><td><eq>\frac{1}{s^{m+1}}\Gamma(m + 1)</eq></td></tr><tr><td>80</td><td><eq>\frac{1}{\sqrt{\pi t}}\sin\frac{1}{2t}</eq></td><td><eq>\frac{1}{\sqrt{s}}e^{-\sqrt{s}}\sin\sqrt{s}</eq></td></tr><tr><td>81</td><td><eq>\frac{1}{\sqrt{\pi t}}\cos\frac{1}{2t}</eq></td><td><eq>\frac{1}{\sqrt{s}}e^{-\sqrt{s}}\cos\sqrt{s}</eq></td></tr><tr><td>82</td><td><eq>\frac{1}{\sqrt{\pi t}}\sin at</eq></td><td><eq>\sqrt{\frac{\sqrt{s^2 + a^2} - s}{s^2 + a^2}}</eq></td></tr><tr><td>83</td><td><eq>\frac{1}{\sqrt{\pi t}}\cos at</eq></td><td><eq>\sqrt{\frac{\sqrt{s^2 + a^2} + s}{s^2 + a^2}}</eq></td></tr><tr><td>84[3]</td><td><eq>J_0(at)</eq></td><td><eq>\frac{1}{\sqrt{s^2 + a^2}}</eq></td></tr><tr><td>85[3]</td><td><eq>I_0(at)</eq></td><td><eq>\frac{1}{\sqrt{s^2 - a^2}}</eq></td></tr><tr><td>86</td><td><eq>e^{-\frac{at}{2}}I_0(at)</eq></td><td><eq>\frac{1}{\sqrt{s}\sqrt{s + a}}</eq></td></tr><tr><td>87</td><td><eq>\frac{1}{at}J_1(at)</eq></td><td><eq>\frac{1}{s + \sqrt{s^2 + a^2}}</eq></td></tr><tr><td>88</td><td><eq>J_m(t)</eq></td><td><eq>\frac{(\sqrt{s^2+1}-s)^n}{\sqrt{s^2+1}}</eq></td></tr><tr><td>89</td><td><eq>\frac{1}{t}J_n(at) \quad (n&gt;0)</eq></td><td><eq>\frac{1}{na^n}(\sqrt{s^2+a^2}-s)^n</eq></td></tr><tr><td>90</td><td><eq>t^{\frac{m}{2}}J_n(2\sqrt{t})</eq></td><td><eq>\frac{1}{s^{n+1}}e^{-\frac{1}{s}}</eq></td></tr><tr><td>91[4]</td><td>sit</td><td><eq>\frac{1}{s}\text{arccots}</eq></td></tr><tr><td>92[5]</td><td>cit</td><td><eq>\frac{1}{s}\ln\frac{1}{\sqrt{s^2+1}}</eq></td></tr><tr><td>93[6]</td><td>-Ei(-t)</td><td><eq>\frac{1}{s}\ln(1+s)</eq></td></tr><tr><td>94</td><td><eq>\int_t^\infty \frac{I_0(t)}{t}dt</eq></td><td><eq>\frac{1}{s}\ln(s+\sqrt{s^2+1})</eq></td></tr><tr><td>95[7]</td><td>s(t)</td><td><eq>\frac{1}{2s}\sqrt{\frac{\sqrt{s^2+a^2}-s}{s^2+a^2}}</eq></td></tr></table>

## 注释

[1] 式中 $a, b, c$ 为不相等的常数.

[2] $\operatorname{erf}(x) = \frac{2}{\sqrt{\pi}} \int_{0}^{z} \mathrm{e}^{-t^2} \, \mathrm{d}t$ 称为误差函数.

$\operatorname{erfc}(x) = 1 - \operatorname{erf}(x) = \frac{2}{\sqrt{\pi}}\int_{x}^{\infty}\mathrm{e}^{-t^2}\mathrm{d}t$ 称为余误差函数.

[3] $J_{n}(z) = \sum_{k=0}^{\infty} \frac{(-1)^{k}}{k! \Gamma(n+k+1)} \left(\frac{z}{2}\right)^{n+2k}$ 称为第一类 $n$ 阶贝塞尔(Bessel)函数.

$I_{n}(z) = \mathrm{i}^{-n}J_{n}(\mathrm{i}z) = \sum_{k = 0}^{\infty}\frac{1}{k!\Gamma(n + k + 1)}\left(\frac{z}{2}\right)^{n + 2k}$ 称为第一类虚宗量的贝塞尔函数，

或称为第一类变形的贝塞尔函数.

[4] $\mathrm{sit} = \int_0^t\frac{\sin t}{t}\mathrm{d}t$ 称为正弦积分.

[5] $\mathrm{cit} = \int_{-\infty}^{t}\frac{\cos t}{t}\mathrm{d}t$ 称为余弦积分.

[6] $\operatorname{Ei}(t) = \int_{-\infty}^{t} \frac{\mathrm{e}^t}{t} \mathrm{d}t$ 称为指数积分.

[7] $s(t) = \int_0^t\frac{\sin t}{\sqrt{2\pi t}}\mathrm{d}t;\quad c(t) = \int_0^t\frac{\cos t}{\sqrt{2\pi t}}\mathrm{d}t$ 称为结尔纳积分.

## 参考书目

[1] 金忆丹, 尹永成编. 复变函数与拉普拉斯变换 (第三版). 杭州: 浙江大学出版社, 2003

[2] 余家荣编. 复变函数. 北京：人民教育出版社，2004

[General Information] 

书名=2004.08复变函数与拉普拉斯变换习题指导

作者=金忆丹编著

页数=298

SS号=11291411

出版日期=2004年08月第1版

前言
目录
目录
第一章复数的预备知识
[基本要求]
[基本概念]
[思考题及解答]
[习题及解答]
第二章解析函数
[基本要求]
[基本概念]
[思考题及解答]
[习题及解答]
第三章复变函数积分
[基本要求]
[基本概念]
[思考题及解答]
[习题及解答]
第四章 台劳（Taylor）级数与罗朗（Laurent）级数
[基本要求]
[基本概念]
[思考题及解答]
[习题及解答]
第五章留数
[基本要求]
[基本概念]
[思考题及解答]
[习题及解答]
第六章保角映射
[基本要求]
[基本概念]
[思考题及解答]
[习题及解答]

第七章拉普拉斯变换

[基本要求]

[基本概念]

[习题及解答]

附表 I 某些保角映射及其示意图

附表Ⅱ 留数公式表

附表III 某些定积分的计算公式

附表IV拉普拉斯变换主要公式表

附表 V 拉普拉斯变换简表

参考书目

