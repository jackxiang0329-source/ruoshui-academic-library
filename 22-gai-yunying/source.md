## 前言

《复变函数与积分变换》是理工科院校，特别是电类及与电类有关专业学生的一门重要的数学基础课。它的理论和方法在自然科学和工程技术中有广泛的应用，是工程技术人员常用的分析问题、解决问题的基本方法。尤其当前信息产业迅猛发展，越来越多的人需要这方面的基础知识。因此帮助读者深刻理解并领会它的理论，熟悉并掌握它的基本方法，十分必要。

本书是与我校编写的、由科学出版社出版的《复变函数与积分变换》教材相配套的教学辅导与学习参考书。根据我们多年的教学经验，当前本课程的学时十分有限，而内容又很多。它涉及的一些基本概念比较抽象，同时课后习题比较难。为了有效地帮助广大读者正确理解和掌握它的基本理论与方法，增强分析问题与解决问题的能力，我们编写了这本学习辅导参考书（书中内容标题前打有“*”号处，为超出大纲的内容，与教材相应）。

全书共分8章，有如下特点：

1. 每章备有内容提要,集中提炼了全章内容,使读者阅读本书时,不必到别处查找定理和公式;每章备有典型题剖析,我们选择比较基本的但解题易错的题型进行分析且详细给以解答,使读者能够举一反三;每章还有测试题,读者可以通过自己独立解答,了解自己对课程内容掌握的情况.测试题后有详细解答供读者对照、参考.

2. 在每章的最后, 都对科学出版社出版的《复变函数与积分变换》教材中的所有习题做了详细的解答.

参加本书编写的有盖云英(第一章前半部分,第七章,第八章)、包革军(第一章后半部分,第二章)、陈明浩(第三章、第四章)、邢宇明(第五章,第六章),最后,由盖云英教授完成了对全书的统稿.

在编写过程中得到科学出版社的大力支持,编者表示感谢!

由于编者的水平有限,书中的缺点和疏漏在所难免,恳请各位专家、同行以及广大读者批评指正!

编者

于哈尔滨工业大学

## 目录

第一章 复数与复变函数……1
一、内容提要……1
二、典型例题剖析……5
三、测试题……16
四、测试题解答……18
五、教科书习题一解答……24
第二章 解析函数……40
一、内容提要……40
二、典型例题剖析……44
三、测试题……61
四、测试题解答……64
五、教科书习题二解答……69
第三章 复变函数的积分……89
一、内容提要……89
二、典型例题剖析……91
三、测试题……97
四、测试题解答……99
五、教科书习题三解答……105
第四章 级数……114
一、内容提要……114
二、典型例题剖析……117
三、测试题……124
四、测试题解答……127
五、教科书习题四解答……133
第五章 留数……148
一、内容提要……148
二、典型例题剖析……153
三、测试题……161
四、测试题解答……164
五、教科书习题五解答……171
第六章 保形映射……190

一、内容提要 …… 190
二、典型例题剖析 …… 194
三、测试题 …… 201
四、测试题解答 …… 204
五、教科书习题六解答 …… 209

第七章 傅里叶变换 …… 221
一、内容提要 …… 221
二、典型例题剖析 …… 228
三、测试题 …… 235
四、测试题解答 …… 237
五、教科书习题七解答 …… 243

第八章 拉普拉斯变换 …… 272
一、内容提要 …… 272
二、典型例题剖析 …… 276
三、测试题 …… 281
四、测试题解答 …… 284
五、教科书习题八解答 …… 289

## 第一章 复数与复变函数

## 一、内容提要

## § 1.1 复数的概念、运算及其几何表示

1. 复数的概念.

设 $x, y$ 是两个实数，称

$$
z = x + \mathrm{i} y \quad (\mathrm{i} ^ {2} = - 1)\tag{1.1}
$$

为复数. $x$ 称为复数 $z$ 的实部, $y$ 称为复数 $z$ 的虚部, 记为

$$
x = \operatorname{Re} z, \quad y = \operatorname{Im} z\tag{1.2}
$$

i称为虚单位.特例：当 $y = 0$ 时， $z = x$ 为实数；当 $x = 0,y\neq 0$ 时， $z = \mathrm{i}y$ 称为纯虚数

两复数 $z_{1} = x_{1} + \mathrm{i}y_{1}$ 与 $z_{2} = x_{2} + \mathrm{i}y_{2}$ 相等，即

$$
z _ {1} = z _ {2} \iff x _ {1} = x _ {2}, y _ {1} = y _ {2}\tag{1.3}
$$

$$
z = 0 \iff x = 0, y = 0\tag{1.4}
$$

## 2. 复数的四则运算

$$
(1) \text {   加法   } z _ {1} + z _ {2} = (x _ {1} + \mathrm{i} y _ {1}) + (x _ {2} + \mathrm{i} y _ {2}) = (x _ {1} + x _ {2}) + \mathrm{i} (y _ {1} + y _ {2})\tag{1.5}
$$

$$
z _ {1} - z _ {2} = \left(x _ {1} + \mathrm{i} y _ {1}\right) - \left(x _ {2} + \mathrm{i} y _ {2}\right) = \left(x _ {1} - x _ {2}\right) + \mathrm{i} \left(y _ {1} - y _ {2}\right)\tag{1.6}
$$

$$
z_1z_2=(x_1x_2-y_1y_2)+i(x_1y_2+x_2y_1).\tag{1.7}
$$

(4) 除法 若 $z_{2} \neq 0$ , 则由 $z_{2} z = z_{1}$ 得

$$
\frac{z_1}{z_2}=\frac{(x_1+iy_1)(x_2-iy_2)}{x_2^2+y_2^2}=\frac{x_1x_2+y_1y_2+i(x_2y_1-x_1y_2)}{x_2^2+y_2^2}.\tag{1.8}
$$

两复数相乘, 可按多项式法则相乘并注意 $i^2 = -1$ 即可. 如上定义的加法、乘法, 其运算满足交换律、结合律和乘法对加法的分配律.

(1) 加法的结合律：

$$
z _ {1} + (z _ {2} + z _ {3}) = (z _ {1} + z _ {2}) + z _ {3}\tag{1.9}
$$

(2) 乘法的结合律：

$$
(z _ {1} z _ {2}) z _ {3} = z _ {1} (z _ {2} z _ {3})\tag{1.10}
$$

(3)乘法对加法的分配律：

$$
z _ {1} (z _ {2} + z _ {3}) = z _ {1} z _ {2} + z _ {1} z _ {3}\tag{1.11}
$$

## 3. 复数的几何表示

(1) 在一个建立了直角坐标系的 $xOy$ 平面上, 每个具有坐标 $(x, y)$ 的点便与复数 $z = x + iy$ 的实部、虚部 $x, y$ 形成一一对应. 这种用来表示复数的平面称为复平面 (或 Gauss 平面), 记作 C. 横轴称为实轴, 纵轴称为虚轴.

复数 $x - \mathrm{i}y$ 称为 $z = x + \mathrm{i}y$ 的共轭复数，记为 $\bar{z}$ ，即

$$
\bar {z} = x - \mathrm{i} y\tag{1.12}
$$

从图 1.1 可看出 $\bar{z}$ 与 z 是关于实轴对称的两点.

我们有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/d5143b9c55ef5d06c973fdf6e13b272ee2710e939c0e8f39aa4e59f00f4978b2.jpg)



图1.1


$$
\overline {{z _ {1} \pm z _ {2}}} = \bar {z} _ {1} \pm \bar {z} _ {2}\tag{1.13}
$$

$$
\overline {{z _ {1} \cdot z _ {2}}} = \bar {z} _ {1} \cdot \bar {z} _ {2}\tag{1.14}
$$

$$
\overline {{\left(\frac {z _ {1}}{z _ {2}}\right)}} = \frac {\bar {z} _ {1}}{\bar {z} _ {2}}\tag{1.15}
$$

$$
x = \frac {z + \bar {z}}{2}, y = \frac {z - \bar {z}}{2 i}\tag{1.16}
$$

(2) 注意到平面上的每一点又都对应着一个完全确定的向量, 因此可用在实轴和虚轴上的投影分别为 $x$ 和 $y$ 的向量表示复数 $z = x + \mathrm{i}y$ . 对应于复数 $z$ 的

向量的长度 $r$ 称为复数 $z$ 的模，记作 $r = |z|$ . 当 $z \neq 0$ 时，实轴的正向与向量 $z$ 之间的夹角 $\theta$ 称为复数 $z$ 的辐角，记作 $\operatorname{Arg} z$ . $\operatorname{Arg} z$ 有无穷多个值，它们彼此相差 $2\pi$ 的整数倍. 其中满足 $-\pi < \theta \leqslant \pi$ 的一个值称为辐角的主值，记作 $\operatorname{arg} z$ . 显然有

$$
r = | z | = \sqrt {x ^ {2} + y ^ {2}} = \sqrt {z \bar {z}}\tag{1.17}
$$

$$
\theta = \operatorname{Arg} z = \operatorname{Arctan} \frac {y}{x}\tag{1.18}
$$

$$
\operatorname{Arg} z = \arg z + 2 k \pi (k = 0, \pm 1, \pm 2, \dots)\tag{1.19}
$$

考虑到 $x = r\cos \theta, y = r\sin \theta$ 复数 $z$ 可表为

$$
z = x + \mathrm{i} y = r (\cos \theta + \mathrm{i} \sin \theta)\tag{1.20}
$$

称为复数 z 的三角表示式.

应用欧拉公式 $\mathrm{e}^{\mathrm{i}\theta} = \cos \theta +\mathrm{i}\sin \theta$ ，复数 $z$ 还可进一步表为

$$
z = r e ^ {i \theta}\tag{1.21}
$$

称为复数 $z$ 的指数表示式. $z = x + \mathrm{i}y$ 则称为代数表示式.

(3) 取一个直径为 1 的球面 $\Sigma$ (见图 1.2), 使其南极 S 与复平面原点 $O$ 相切. 这样对于复平面上任意点通过与北极 N 连线, 在球面 $\Sigma$ 上就得到一个对应点. 如此, 复平面 C 上所有的点都与除 N 点外的所有球面 $\Sigma$ 上的点一一对应. 球面 $\Sigma$ 称为复球面. 如果选取坐标系 $O\xi\eta\zeta$ , 使 $O\xi, O\eta$ 分别重合于平面上的 $Ox, Oy$ , 而 $O\zeta$ 

则沿着 $ON$ 方向.那么

$$
x = \frac {\xi}{1 - \zeta}, \quad y = \frac {\eta}{1 - \zeta} (1. 2 2)
$$

或者

$$
\begin{array}{l} \xi = \frac {x}{x ^ {2} + y ^ {2} + 1} \\ \eta = \frac {y}{x ^ {2} + y ^ {2} + 1} \\ \zeta = \frac {x ^ {2} + y ^ {2}}{x ^ {2} + y ^ {2} + 1} \end{array}\tag{1.23}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/5af87f9d6d2c1fe539f8076879d26a3312c6652034bf9734f842d92c4f97e214.jpg)


假想复平面上与复球面上 N 点对应的点称为无穷远点, 记为 $\infty$ . 无穷远点是


图1.2


一个新的复数,为了区别,原来的复数称为有限复数.对所有有限复数 $\alpha$ 

$$
\alpha + \infty = \infty + \alpha = \infty\tag{1.24}
$$

对所有 $\beta \in \mathbb{C},\beta \neq 0$ 

$$
\beta \cdot \infty = \infty \cdot \beta = \infty , \quad \frac {\beta}{0} = \infty , \quad \frac {\beta}{\infty} = 0\tag{1.25}
$$

C 中所有的点加上 $\infty$ ，组成扩充复平面，记作 $\overline{C}$ ，即 $\overline{C} = C \cup \{\infty\}$ .

## 4. 复数的乘幂与方根

利用复数的三角表示法或指数表示法来表示复数的乘法和除法

(1) 设 $z_{1} = r_{1}(\cos \theta_{1} + \mathrm{i}\sin \theta_{1}), z_{2} = r_{2}(\cos \theta_{2} + \mathrm{i}\sin \theta_{2})$ ，则

$$
z _ {1} \dot {z} _ {2} = r _ {1} r _ {2} \left[ \cos \left(\theta_ {1} + \theta_ {2}\right) + \mathrm{i} \sin \left(\theta_ {1} + \theta_ {2}\right) \right] = r _ {1} r _ {2} \mathrm{e} ^ {\mathrm{i} \left(\theta_ {1} + \theta_ {2}\right)}\tag{1.26}
$$

$$
\frac {z _ {1}}{z _ {2}} = \frac {r _ {1}}{r _ {2}} \left[ \cos (\theta_ {1} - \theta_ {2}) + \mathrm{i} \sin (\theta_ {1} - \theta_ {2}) \right] = \frac {r _ {1}}{r _ {2}} \mathrm{e} ^ {\mathrm{i} (\theta_ {1} - \theta_ {2})} (z _ {2} \neq 0)\tag{1.27}
$$

(2) 复数 $z$ 的 $\pmb{n}$ 次幂

$$
z ^ {n} = r ^ {n} (\cos n \theta + \mathrm{i} \sin n \theta) = r ^ {n} \mathrm{e} ^ {\mathrm{i} n \theta}\tag{1.28}
$$

(3) 由 $w^n = z$ ，得 $w = \sqrt[n]{z}$ ，称为 $z$ 的 $n$ 次方根

$$
\begin{array}{r l} w _ {k} = \sqrt [ n ]{z} & = r ^ {\frac {1}{n}} \left(\cos \frac {\theta + 2 k \pi}{n} + \mathrm{i} \sin \frac {\theta + 2 k \pi}{n}\right) \\ & = r ^ {\frac {1}{n}} \mathrm{e} ^ {\mathrm{i} \frac {\theta + 2 k \pi}{n}} (k = 0, 1, \dots , n - 1) \end{array}\tag{1.29}
$$

## § 1.2 复变函数及其极限与连续

## 1. 复平面上的点集

(1) 对复平面上两点 $z_{1} = x_{1} + \mathrm{i}y_{1}, z_{2} = x_{2} + \mathrm{i}y_{2}$ 

$$
\left| z _ {1} - z _ {2} \right| = \sqrt {\left(x _ {1} - x _ {2}\right) ^ {2} + \left(y _ {1} - y _ {2}\right) ^ {2}}\tag{1.30}
$$

称为 $z_{1}, z_{2}$ 两点的距离.

(2) 以 $z_0$ 为心, $\delta > 0$ 为半径的圆的内部, 即 $U_{\delta}(z_0) = \{z \mid |z - z_0| < \delta\}$ 称为 $z_0$ 点的 $\delta$ 邻域.

(3) 属于平面点集 $E$ 的点 $z_0$ , 若它的某个邻域 $U_{\delta}(z_0) \subset E$ , 则称 $z_0$ 点为 $E$ 的内点.

(4) 若 $z_0$ 点的任一邻域内都含有集 $E$ 的无穷多个点, 则 $z_0$ 称为集 $E$ 的极限点 (或聚点).

(5) 若 $z_0$ 点的任一邻域内既有属于 $E$ 的点, 又有不属于 $E$ 的点, 则 $z_0$ 点称为集 $E$ 的界点. $E$ 的所有界点的集合称为 $E$ 的边界, 记为 $\partial E$ .

(6) 若集合 E 的每个点都是内点, 则称 E 为开集.

(7) 若对集 $E$ 中任意两点总存在一条属于 $E$ 的折线连接这两点, 则称集 $E$ 是连通的.

(8) 若平面点集 $D$ 是连通的开集, 则 $D$ 称为区域. $D \cup \partial D = \overline{D}$ , 称为闭区域.

(9) 设曲线 $C$ 的参数方程

$$
z = z (t) = x (t) + \mathrm{i} y (t) \quad (a \leqslant t \leqslant b)\tag{1.31}
$$

若 $x(t), y(t)$ 在 $a \leqslant t \leqslant b$ 上连续，称 $C$ 为连续曲线。若当 $a < t_1 \neq t_2 < b$ 时，有 $z(t_1) \neq z(t_2)$ ，称 $C$ 为简单曲线，即曲线 $C$ 无重点。若 $z(a) = z(b)$ ，则称 $C$ 为简单闭曲线。

(10) 在曲线 $C(1.31)$ 式中, 若 $x'(t), y'(t)$ 连续且 $z'(t) = x'(t) + \mathrm{i}y'(t) \neq 0$ 则称 $C$ 为光滑曲线, 若曲线 $C$ 是由有限条光滑曲线组成, 则称 $C$ 为按(分)段光滑曲线.

(11) 若区域 $D$ 内任何一条简单闭曲线的内部的所有点仍属于 $D$ , 则称 $D$ 是单连通区域. 否则称 $D$ 是多(复)连通区域.

## 2. 复变函数的定义

(1) 设 $E$ 是一复数集合, 若有一个法则, 使得对每一复数 $z \in E$ , 有复数 $w$ 与之对应, 则称 $f$ 为定义在 $E$ 上的复变函数, 记为 $w = f(z)$ .

(2) 设 $z = x + \mathrm{i}y, w = u + \mathrm{i}v$ ，则从

$$
w = u + \mathrm{i} v \Rightarrow f (z) = f (x + \mathrm{i} y)
$$

可见， $u,v$ 是关于 $x,y$ 的二元实函数，即

$$
f (z) = u (x, y) + \mathrm{i} v (x, y)
$$

(3) 从点的对应关系来看, 复变函数是两个复平面之间的映射, $z$ 所变动的平面称为 $z$ 平面, $w$ 所变动的平面称为 $w$ 平面. (有时为方便, 也可设 $z$ 平面与 $w$ 平面重合.) $w = f(z)$ 的定义域 $E$ 在 $z$ 平面上取, 值域 $G$ 在 $w$ 平面上取, 因此 $w = f(z)$ 就是从平面点集 $E$ 到平面点集 $G$ 的一个映射 (或变换). 常称 $E$ 为原像集, $G$ 为像集.

## 3. 复变函数的极限与连续

(1) 设 $z_0$ 是 $w = f(z)$ 的定义域 $E$ 的极限点, $\forall \varepsilon > 0$ , $\exists \delta > 0$ , 使得当

$0 < |z - z_0| < \delta, z \in E$ 时，有 $|f(z) - A| < \epsilon$ ，称 $f(z)$ 在 $E$ 上当 $z \to z_0$ 时，以 $A$ 为极限，记作 $\lim_{\substack{z \to z_0 \\ z \in E}} f(z) = A$ .

特别当 $E$ 是区域时， $z \to z_0$ 的方式是任意的，此时 $z \in E$ 可省略，记为 $\lim_{z \to z_0} f(z) = A$ .

(2) 若 $\lim_{z\to z_0}f(z) = A,\lim_{z\to z_0}g(z) = B$ ，则

$$
\lim _ {z \rightarrow z _ {0}} [ f (z) \pm g (z) ] = A \pm B\tag{1.32}
$$

$$
\lim _ {z \rightarrow z _ {0}} f (z) \cdot g (z) = A \cdot B\tag{1.33}
$$

$$
\lim _ {z \rightarrow z _ {0}} \frac {f (z)}{g (z)} = \frac {A}{B} \quad (B \neq 0)\tag{1.34}
$$

(3) 设 $f(z) = u(x, y) + \mathrm{i}v(x, y), A = a + \mathrm{i}b, z_0 = x_0 + \mathrm{i}y_0$ ，那么

$$
\lim_{z\to z_{0}}f(z) = A\iff \left\{ \begin{array}{l}\lim_{\substack{x\to x_{0}\\ y\to y_{0}}}u(x,y) = a\\ \lim_{\substack{x\to x_{0}\\ y\to y_{0}}}v(x,y) = b \end{array} \right.\tag{1.35}
$$

(4) 关于含 $\infty$ 的极限有：

$$
\lim _ {w \to 0} f \Big (\frac {1}{w} \Big) = A (\text {有限数}) \quad \Longleftrightarrow \quad \lim _ {z \to \infty} f (z) = A\tag{1.36}
$$

$$
\lim _ {z \rightarrow z _ {0}} \frac {1}{f (z)} = 0 \quad \Longleftrightarrow \quad \lim _ {z \rightarrow z _ {0}} f (z) = \infty\tag{1.37}
$$

(5) 若 $\forall \varepsilon > 0, \exists \delta > 0$ ，使得当 $|z - z_0| < \delta$ 时，

$$
\left| f (z) - f \left(z _ {0}\right) \right| <   \varepsilon
$$

则称 $f(z)$ 在 $z_0$ 点连续.

(6) 若 $f(z)$ 和 $g(z)$ 在 $z_0$ 点连续，则它们的和、差、积、商 $(g(z_0) \neq 0)$ 也在 $z_0$ 点连续。且复合函数 $w = f[g(z)]$ 也在 $z_0$ 点连续。

(7) 

$$
\lim _ {z \to z _ {0}} f (z) = f (z _ {0}) \iff \left\{ \begin{array}{l} \lim _ {x \to x _ {0}} u (x, y) = u (x _ {0}, y _ {0}) \\ y \to y _ {0} \\ \lim _ {x \to x _ {0}} v (x, y) = v (x _ {0}, y _ {0}) \\ y \to y _ {0} \end{array} \right.\tag{1.38}
$$

## 二、典型例题剖析

例1.1 试确定 $\frac{z + 2}{z - 1}$ 的实部和虚部.

分析 考虑 $z = x + \mathrm{i}y$ ，将其代入原式.先将分子、分母分别分成实部和虚部，

然后利用平方差公式将分母化为实数.

解

$$
\begin{array}{l} \frac {z + 2}{z - 1} = \frac {(x + 2) + \mathrm{i} y}{(x - 1) + \mathrm{i} y} \\ = \frac {(x + 2) + \mathrm{i} y}{(x - 1) + \mathrm{i} y} \cdot \frac {(x - 1) - \mathrm{i} y}{(x - 1) - \mathrm{i} y} \\ = \frac {(x + 2) (x - 1) + y ^ {2} + \mathrm{i} [ y (x - 1) - y (x + 2) ]}{(x - 1) ^ {2} + y ^ {2}} \end{array}
$$

因此

$$
\operatorname{Re} \left(\frac {z + 2}{z - 1}\right) = \frac {x ^ {2} + x - 2 + y ^ {2}}{(x - 1) ^ {2} + y ^ {2}}
$$

$$
\operatorname{Im} \left(\frac {z + 2}{z - 1}\right) = \frac {- 3 y}{(x - 1) ^ {2} + y ^ {2}}
$$

例1.2 解关于 $z$ 的二次方程

$$
(1 + \mathrm{i}) z ^ {2} - 2 z + (1 - \mathrm{i}) = 0
$$

分析 这是关于复数 $z$ 的复系数一元二次方程, 利用复数相等的概念(1.3)式, 将其化为关于 $x, y$ 的二元二次方程组, 解这个具有两个方程的方程组, 得到 $z$ 的实部和虚部.

解 设 $z = x + \mathrm{i}y$ ，则

$$
(1 + \mathrm{i}) z ^ {2} - 2 z + (1 - \mathrm{i}) = 0
$$

化为

$$
(x ^ {2} - y ^ {2} - 2 x y - 2 x + 1) + \mathrm{i} (x ^ {2} - y ^ {2} + 2 x y - 2 y - 1) = 0
$$

比较实部、虚部，得

$$
\left\{ \begin{array}{l} x ^ {2} - y ^ {2} - 2 x y - 2 x + 1 = 0 \\ x ^ {2} - y ^ {2} + 2 x y - 2 y - 1 = 0 \end{array} \right.\tag{*}
$$

( * * ) 

$(*)$ 式 $+(* *)$ 式得

$$
(x + y) (x - y - 1) = 0
$$

解之得

$$
x = - y, \quad x = y + 1
$$

当 $x = -y$ 时， $2y^{2} + y + 1 = 0, \Delta = 1 - 8 < 0$ ，无实根，舍去；

当 $x = y + 1$ 时， $y(y + 1) = 0$ ，解之得 $y = 0$ 或 $y = -1$ 。当 $y_{1} = 0$ 时， $x_{1} = 1$ ；当 $y_{2} = -1$ 时， $x_{2} = 0$ 。

因此， $z_{1} = 1, z_{2} = -\mathrm{i}$ 是原方程的解.

例1.3 设 $\alpha = a + \mathrm{i}b, \beta = c + \mathrm{i}d$ 为两个复数，试证明：

(1) $|\alpha| = 0 \Longleftrightarrow \alpha = 0$ ; 

(2) $|\alpha \beta| = |\alpha||\beta|$ ; 

(3) $\left|\frac{\beta}{\alpha}\right| = \frac{|\beta|}{|\alpha|} (\alpha \neq 0)$ ; 

(4) $|\alpha| - |\beta| \leqslant |\alpha + \beta| \leqslant |\alpha| + |\beta|$ . 

关系式(4)也称为三角不等式.

分析 本题要考虑利用复数模的概念(1.18)式及复数相等的概念(1.3)式及(1.4)式.

证（1） $|\alpha| = \sqrt{a^2 + b^2}$ ，由 $|\alpha| = 0 \Rightarrow a^2 + b^2 = 0$ ，即必有 $a = 0, b = 0$ ，因此有 $\alpha = 0$ 。反之若 $a = 0, b = 0$ ，则必有 $\alpha = 0$ 。

(2) $\alpha\beta=(ac-bd)+i(ad+bc)$ ，因此有

$$
\begin{array}{r l} \mid \alpha \beta \mid & = \sqrt {(a c - b d) ^ {2} + (a d + b c) ^ {2}} \\ & = \sqrt {(a ^ {2} + b ^ {2}) (c ^ {2} + d ^ {2})} \\ & = \sqrt {a ^ {2} + b ^ {2}} \cdot \sqrt {c ^ {2} + d ^ {2}} \\ & = \mid \alpha \mid \cdot \mid \beta \mid \end{array}
$$

(3) 将分母化为实数, 我们有

$$
\frac {\beta}{\alpha} = \frac {\beta \bar {\alpha}}{\alpha \bar {\alpha}} = \frac {\beta \bar {\alpha}}{a ^ {2} + b ^ {2}}
$$

因此 $\left|\frac{\beta}{\alpha}\right| = \frac{|\beta\overline{\alpha}|}{a^2 + b^2}$ , 由(2)及 $|\alpha| = |\overline{\alpha}|$ ,

$$
\frac {| \beta \bar {\alpha} |}{a ^ {2} + b ^ {2}} = \frac {| \beta | | \bar {\alpha} |}{a ^ {2} + b ^ {2}} = \frac {| \beta | | \alpha |}{a ^ {2} + b ^ {2}}
$$

其中分母 $a^2 + b^2 = a\bar{\alpha}$ ，于是得

$$
\left| \frac {\beta}{\alpha} \right| = \frac {| \beta | | \alpha |}{| \alpha | ^ {2}} = \frac {| \beta |}{| \alpha |}
$$

(4) 先证左边不等式, $|\alpha + \beta| \leqslant |\alpha| + |\beta|$ , 若其中 $\alpha$ 或 $\beta$ 为 0 , 则显然等式成立.

再看一般情况，由于

$$
\left| \alpha + \beta \right| = \sqrt {(a + c) ^ {2} + (b + d) ^ {2}}
$$

$$
\mid \alpha \mid + \mid \beta \mid = \sqrt {a ^ {2} + b ^ {2}} + \sqrt {c ^ {2} + d ^ {2}}
$$

设 $P = |\alpha| + |\beta| - |\alpha + \beta|$ ，则

$$
P = \sqrt {a ^ {2} + b ^ {2}} + \sqrt {c ^ {2} + d ^ {2}} - \sqrt {(a + c) ^ {2} + (b + d) ^ {2}}
$$

为此，只须证明 $P \geqslant 0$ 

设 $Q = \sqrt{a^2 + b^2} +\sqrt{c^2 + d^2} +\sqrt{(a + c)^2 + (b + d)^2},$ 显然 $Q\geqslant 0$ ，我们有

$$
P Q = 2 \sqrt {\left(a ^ {2} + b ^ {2}\right) \left(c ^ {2} + d ^ {2}\right)} - 2 (a c + b d)
$$

下面讨论 $PQ$ 的符号.

若 $ac + bd < 0$ ，则 $PQ \geqslant 0$ ，由 $Q \geqslant 0$ 推得 $P \geqslant 0$ .

若 $ac + bd > 0$ ，设 $R = \sqrt{(a^2 + b^2)(c^2 + d^2)} + (ac + bd)$ ，显然 $R \geqslant 0$ ，且 $PQR = 2(ad - bc)^2 \geqslant 0$ （等号成立 $\alpha$ 是 $\beta$ 的正实倍数）。因此有 $PQ \geqslant 0$ ，推得 $P \geqslant 0$ ，即有

$$
\mid \alpha + \beta \mid \leqslant \mid \alpha \mid + \mid \beta \mid
$$

下面再证 $|\alpha| - |\beta| \leqslant |\alpha + \beta|$ ，由

$$
\left| \alpha \right| = \left| (\alpha + \beta) - \beta \right| \leqslant \left| \alpha + \beta \right| + | - \beta | = | \alpha + \beta | + | \beta |
$$

得

$$
\mid \alpha \mid - \mid \beta \mid \leqslant \mid \alpha + \beta \mid
$$

总之

$$
\left| \alpha \right| - \left| \beta \right| \leqslant \left| \alpha + \beta \right| \leqslant \left| \alpha \right| + \left| \beta \right|.
$$

例1.4 (1) 证明以复常数 $\alpha, \beta, \gamma$ 为系数的二次方程 $\alpha z^2 + \beta z + \gamma = 0$ 的解为

$$
z = \frac {- \beta + (\beta^ {2} - 4 \alpha \gamma) ^ {\frac {1}{2}}}{2 \alpha}
$$

(2) 利用(1)的公式解例 1.2 中的方程.

分析 复系数的复一元二次方程, 可以仿照实一元二次方程求解的方法, 推出求根公式, 并注意复数的方根求法. 例如, 复数 $\alpha, \alpha^{\frac{1}{2}} = |\alpha|^{\frac{1}{2}}\mathrm{e}^{\mathrm{i}\frac{\arg z + 2k\pi}{2}} (k = 0,1)$ 有两个, 即 $|\alpha|^{\frac{1}{2}}\mathrm{e}^{\mathrm{i}\frac{\arg z}{2}}$ 及 $|\alpha|^{\frac{1}{2}}\mathrm{e}^{\mathrm{i}\frac{\arg z + 2\pi}{2}} = -|\alpha|^{\frac{1}{2}}\mathrm{e}^{\mathrm{i}\frac{\arg z}{2}}$ .

解 (1) $\alpha z^2 + \beta z + \gamma = 0$ ，配方得

$$
\begin{array}{r l} & \alpha \left(z + \frac {\beta}{2 \alpha}\right) ^ {2} + \gamma - \frac {\beta^ {2}}{4 \alpha} = 0 \\ & \left(z + \frac {\beta}{2 \alpha}\right) ^ {2} = \frac {\beta^ {2} - 4 \alpha \gamma}{4 \alpha^ {2}} \\ & z + \frac {\beta}{2 \alpha} = \sqrt {\frac {\beta^ {2} - 4 \alpha \gamma}{4 \alpha^ {2}}} \end{array}
$$

得

$$
z = \frac {- \beta + (\beta^ {2} - 4 \alpha \gamma) ^ {\frac {1}{2}}}{2 \alpha}
$$

其中方根 $(\beta^2 - 4\alpha \gamma)^{\frac{1}{2}}$ 是两个值，相差负号.

(2) 将方程

$$
(1 + \mathrm{i}) z ^ {2} - 2 z + (1 - \mathrm{i}) = 0
$$

用(1)的求根公式来解. 此处, $\alpha = 1 + \mathrm{i}, \beta = -2, \gamma = 1 - \mathrm{i}$ , 代入

$$
z = \frac {- \beta + (\beta^ {2} - 4 \alpha \gamma) ^ {\frac {1}{2}}}{2 \alpha}
$$

此处 $\beta^2 - 4\alpha \gamma = -4$ ，因此，

$$
\begin{array}{r l} (\beta^ {2} - 4 \alpha \gamma) ^ {\frac {1}{2}} & = (2 ^ {2} \mathrm{e} ^ {\mathrm{i} \pi}) ^ {\frac {1}{2}} \\ & = 2 \left(\cos \frac {\pi + 2 k \pi}{2} + \mathrm{i} \sin \frac {\pi + 2 k \pi}{2}\right) \quad (k = 0, 1) \end{array}
$$

当 $k = 0$ 时， $(\beta^2 -4\alpha \gamma)^{\frac{1}{2}} = 2\mathrm{i}$ 代入求根公式得

$$
z _ {1} = \frac {1 + i}{1 + j} = 1
$$

当 $k = 1$ 时， $(\beta^2 -4\alpha \gamma)^{\frac{1}{2}} = -2\mathrm{i}$ 代入求根公式得

$$
z _ {2} = \frac {1 - i}{1 + i} = - i
$$

与例1.2中的结果一致.

例 1.5 若 $z_{0}$ 是 $z^{n} + a_{1}z^{n-1} + a_{2}z^{n-2} + \cdots + a_{n}$ 的零点，试证明 $\left|z_{0}\right|$ 不大于 $z^{n} - \left|a_{1}\right|z^{n-1} - \left|a_{2}\right|z^{n-2} - \cdots - \left|a_{n}\right|$ 的正零点.

分析 应该考虑利用复数的三角不等式

$$
\left| \left| z _ {1} \right| - \left| z _ {2} \right| \right| \leqslant \left| z _ {1} \pm z _ {2} \right| \leqslant \left| z _ {1} \right| + \left| z _ {2} \right|
$$

并且确定方程 $z^{n}-\left|a_{1}\right|z^{n-1}-\left|a_{2}\right|z^{n-2}-\cdots-\left|a_{n}\right|=0$ 的正根存在.

证 考虑实函数

$$
f (x) = 1 - \frac {\left| a _ {1} \right|}{x} - \frac {\left| a _ {2} \right|}{x ^ {2}} - \dots - \frac {\left| \dot {a} _ {n} \right|}{x ^ {n}}
$$

我们有

$$
\lim _ {x \rightarrow 0 ^ {+}} f (x) = - \infty , \quad \lim _ {x \rightarrow + \infty} f (x) = 1
$$

在 $x \in (0, +\infty)$ 上 $f(x)$ 连续且严格单调上升，由中间值定理，必存在一点 $\xi \in (0, +\infty)$ ，使 $f(\xi) = 0$ 且当 $x > \xi$ 时， $f(x) > 0$ ；当 $x < \xi$ 时， $f(x) < 0$ 。但是

$$
z ^ {n} - \left| a _ {1} \right| z ^ {n - 1} - \left| a _ {2} \right| z ^ {n - 2} - \dots - \left| a _ {n} \right| = z ^ {n} f (z)
$$

这里 $f(z)$ 是 $f(x)$ 扩充到复平面所得到的. 由上述讨论

$$
z ^ {n} - \left| a _ {1} \right| z ^ {n - 1} - \left| a _ {2} \right| z ^ {n - 2} - \dots - \left| a _ {n} \right|
$$

有惟一的正零点 $\xi$ ，并且当 $|z|\leqslant \xi$ 时，

$$
\mid z \mid^ {n} - \mid a _ {1} \mid \mid z \mid^ {n - 1} - \mid a _ {2} \mid \mid z \mid^ {n - 2} - \dots - \mid a _ {n} \mid \leqslant 0\tag{*}
$$

由于 $z_{0}$ 是 $z^{n} + a_{1}z^{n-1} + a_{2}z^{n-2} + \cdots + a_{n}$ 的零点，所以有

$$
\left| z _ {0} \right| ^ {n} = \left| - \left(a _ {1} z _ {0} ^ {n - 1} + \dots + a _ {n}\right) \right| \leqslant \left| a _ {1} \right| \left| z _ {0} \right| ^ {n - 1} + \dots + \left| a _ {n} \right|
$$

即

$$
\left| z _ {0} \right| ^ {n} - \left| a _ {1} \right| \left| z _ {0} \right| ^ {n - 1} - \dots - \left| a _ {n} \right| \leqslant 0
$$

由 $(\ast)$ 式，上述不等式要成立，必须 $|z_0| \leqslant \xi$ 

例1.6 证明: 若 $|z_1| = |z_2| = |z_3| = 1, z_1 + z_2 + z_3 = 0$ , 则 $z_1, z_2, z_3$ 是内接于单位圆 $|z| = 1$ 的一个正三角形的三顶点.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/ab1cccabbc5eb767eed4f84964d3c6c6e6dca1c732c0720d188f2b6cc77fc6ef.jpg)



图1.3


分析 由条件 $|z_1| = |z_2| = |z_3| = 1$ ，可知 $z_1, z_2, z_3$ 在单位圆周 $|z| = 1$ 上。因此，我们只须利用条件 $z_1 + z_2 + z_3 = 0$ 以及平面几何关于正三角形的知识来证明 $\triangle z_1z_2z_3$ 是正三角形。例如，可证三边相等，三个圆心角相等，三条中线（或高）相等。此题解法很多，以下介绍两种。

证法1 如图1.3, $\triangle z_{1}z_{2}z_{3}$ 的三边长分别为

$$
\left| z _ {1} - z _ {2} \right|, \left| z _ {2} - z _ {3} \right|, \left| z _ {3} - z _ {1} \right|
$$

由已知 $z_{1} + z_{2} + z_{3} = 0$ ，得 $z_{1} + z_{2} = -z_{3}$ ，即

$$
\left| z _ {1} + z _ {2} \right| = \left| - z _ {3} \right| = \left| z _ {3} \right| = 1
$$

即

$$
\begin{array}{c} \left| z _ {1} + z _ {2} \right| ^ {2} = 1 \\ (z _ {1} + z _ {2}) (\bar {z} _ {1} + \bar {z} _ {2}) = \left| z _ {1} \right| ^ {2} + \left| z _ {2} \right| ^ {2} + z _ {1} \bar {z} _ {2} + \bar {z} _ {1} z _ {2} = 1 \end{array}
$$

由 $|z_1| = |z_2| = 1$ ，得

$$
z _ {1} \bar {z} _ {2} + \bar {z} _ {1} z _ {2} = - 1
$$

又

$$
\begin{array}{r l} \left| z _ {1} - z _ {2} \right| ^ {2} & = (z _ {1} - z _ {2}) (\bar {z} _ {1} - \bar {z} _ {2}) \\ & = z _ {1} \bar {z} _ {1} + z _ {2} \bar {z} _ {2} - z _ {1} \bar {z} _ {2} - \bar {z} _ {1} z _ {2} \\ & = \left| z _ {1} \right| ^ {2} + \left| z _ {2} \right| ^ {2} - (z _ {1} \bar {z} _ {2} + \bar {z} _ {1} z _ {2}) \\ & = 2 - (z _ {1} \bar {z} _ {2} + \bar {z} _ {1} z _ {2}) \\ & = 2 - (- 1) \\ & = 3 \end{array}
$$

即

$$
\left| z _ {1} - z _ {2} \right| = \sqrt {3}
$$

同理可得

$$
\left| z _ {2} - z _ {3} \right| = \left| z _ {3} - z _ {1} \right| = \sqrt {3}
$$

而由 $|z_1| = |z_2| = |z_3| = 1$ 可知 $z_{1}, z_{2}, z_{3}$ 在单位圆上，故 $z_{1}, z_{2}, z_{3}$ 是内接于单位圆的一个等边三角形的顶点.

证法2 因为

$$
\mid z _ {1} \mid = \mid z _ {2} \mid = \mid z _ {3} \mid = 1
$$

所以 $z_{1}, z_{2}, z_{3}$ 位于单位圆上， $\triangle z_{1}z_{2}z_{3}$ 内接于单位圆，如图1.4.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/338258ffb697d4d4889c36e618e9061779d679e93e3f2b01a86c3a8d0ff4c169.jpg)



图1.4


再由条件 $z_{1} + z_{2} + z_{3} = 0$ ，得 $z_{1} + z_{2} = -z_{3}$ ，这就是说以向量 $z_{1}(\overrightarrow{Oz_{1}})$ 和向量 $z_{2}(\overrightarrow{Oz_{2}})$ 为邻边的对角线刚好是向量 $-z_{3}(\overrightarrow{Oz_{3}}$ 的反向向量).又因为 $\left|z_1\right| =$ $\left|z_2\right| = \left|z_3\right| = 1$ ，故此平行四边形是菱形，对角线相互垂直且平分(见图1.4).

若设 $D_{1}$ 是 $\overline{z_1z_2}$ 边的中点则 $\overline{z_3D_1}$ 是 $\triangle z_1z_2z_3$ 中 $\overline{z_1z_2}$ 边上的中线(高)，长为 $1\frac{1}{2}$ .

同理可证， $\overline{z_{2}z_{3}}$ ， $\overline{z_{3}z_{1}}$ 边上的中线(高) $\overline{z_{1}D_{2}}$ ， $\overline{z_{2}D_{3}}$ 的长也为 $1\frac{1}{2}$ .

故 $\triangle z_{1}z_{2}z_{3}$ 为内接于单位圆的正三角形.

例 1.7 下列各式表示复平面上的哪些集合？并作图.

(1) $|z - \alpha| \leqslant r.$ 

(2) $|z - \alpha| + |z + \overline{\alpha}| \leqslant |\alpha - \overline{\alpha}|$ , 这里

$$
\mid \alpha - \bar {\alpha} \mid > \mid \alpha + \bar {\alpha} \mid > 0
$$

(3) $\operatorname{Re} z^2 \leqslant 1$ . 

(4) $|\arg z| < \frac{\pi}{3}$ . 

分析 设 $z = x + \mathrm{i}y, \alpha = a + \mathrm{i}b$ ，将各式化为关于 $x, y$ 的二元函数，再由平面解析几何即可知是何种集合。

解 (1) $|z - a| = |(x - a) + \mathrm{i}(y - b)| = \sqrt{(x - a)^2 + (y - b)^2} \leqslant r$ 即得

$$
(x - a) ^ {2} + (y - b) ^ {2} \leqslant r ^ {2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/2f1f6635a0812e07d01f4030599cbcae457f2801d8861f0385ae10a7db0cea8e.jpg)


这是以 $\alpha = a + ib$ 为圆心，r 为半径的圆周及其内部，见图 1.5.


图1.5


(2) 

$$
\begin{array}{c} \left| z - \alpha \right| = \sqrt {(x - a) ^ {2} + (y - b) ^ {2}} \\ \left| z + \bar {\alpha} \right| = \sqrt {(x + a) ^ {2} + (y - b) ^ {2}} \\ \left| \alpha - \bar {\alpha} \right| = 2 b, \left| \alpha + \bar {\alpha} \right| = 2 a \end{array}
$$

于是原不等式变为

$$
\sqrt {(x - a) ^ {2} + (y - b) ^ {2}} + \sqrt {(x + a) ^ {2} + (y - b) ^ {2}} \leqslant 2 b
$$

整理得

$$
(b ^ {2} - a ^ {2}) x ^ {2} + b ^ {2} (y - b) ^ {2} \leqslant b ^ {2} (b ^ {2} - a ^ {2})
$$

注意到 $b > a > 0$ ，得

$$
\frac {x ^ {2}}{b ^ {2}} + \frac {(y - b) ^ {2}}{b ^ {2} - a ^ {2}} \leqslant 1
$$

这是以 $\alpha, -\bar{\alpha}$ 为焦点的椭圆周及其内部. 见图1.6.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/dd1b5116a40035eb61876c5698c19b03c2c3eeef3f84bfc23a18feccbc994057.jpg)



图1.6


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/5c3917fa37ea5bb2fa1c70a96b2f18b15ac8a0e158be5647943e30a7d0f3055b.jpg)



图1.7


(3) $z^2 = (x + \mathrm{i}y)^2 = x^2 - y^2 + \mathrm{i}2xy$ 因此 $\operatorname{Re} z^2 = x^2 - y^2, \operatorname{Re} z^2 \leqslant 1$ ，即 $x^2 - y^2 \leqslant 1$ 这是以 $x^2 - y^2 = 1$ 为边界的，两条双曲线之间的集合，见图1.7.

(4) 由 $|\arg z| < \frac{\pi}{3}$ 得 $-\frac{\pi}{3} < \arg z < \frac{\pi}{3}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/85fa1fb2214e4fb14431ee2e5b7ad9ca3c640b93e887e4ee436a1f16d2e6834f.jpg)



图1.8


这是以原点为端点的与正实轴夹角分别为 $\pm \frac{\pi}{3}$ 的两条射线形成的角形区域(见图1.8).

例1.8 指出不等式 $0 < \arg \frac{z - \mathrm{i}}{z + \mathrm{i}} < \frac{\pi}{4}$ 中点 $z$ 的轨迹所在范围，并作图.

分析 此题可以如例 1.7 题, 将其化成关于 $x, y$ 的二元不等式组, 再确定其图形, 见解 1. 也可以从 $\arg \frac{z - \mathrm{i}}{z + \mathrm{i}} = \arg (z - \mathrm{i}) - \arg (z + \mathrm{i})$ 出发, 考虑满足 $0 < \arg (z - \mathrm{i}) - \arg (z + \mathrm{i}) < \frac{\pi}{4}$ 的 $z$ 的轨迹.

解法1

$$
\frac {z - \mathrm{i}}{z + \mathrm{i}} = \frac {x ^ {2} + y ^ {2} - 1}{x ^ {2} + (y + 1) ^ {2}} + \mathrm{i} \frac {- 2 x}{x ^ {2} + (y + 1) ^ {2}}
$$

因为

$$
0 <   \arg \frac {z - \mathrm{i}}{z + \mathrm{i}} <   \frac {\pi}{4}
$$

所以

$$
\frac {x ^ {2} + y ^ {2} - 1}{x ^ {2} + (y + 1) ^ {2}} > \frac {- 2 x}{x ^ {2} + (y + 1) ^ {2}} > 0
$$

于是有

$$
\left\{ \begin{array}{l} - 2 x > 0 \\ x ^ {2} + y ^ {2} - 1 > 0 \\ - 2 x <   x ^ {2} + y ^ {2} - 1 \end{array} \right.
$$

即

$$
\left\{ \begin{array}{l} x <   0 \\ x ^ {2} + y ^ {2} > 1 \\ (x + 1) ^ {2} + y ^ {2} > 2 \end{array} \right.
$$

它表示在圆 $(x + 1)^2 + y^2 = (\sqrt{2})^2$ 外且属于左半平面的所有点的集合，见图1.9.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/df0577ea581af0e9f57542ad27c35ca03b206fe703bb66202e57700f07c67c9d.jpg)



图1.9


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/5293722e634650f489d46641a8c28e78c466c8ac6ae22a6994cb5f27f132bff6.jpg)



图1.10


解法2 $\arg (z - \mathrm{i})$ 是i到 $z$ 的向量与正实轴的夹角， $\arg (z + \mathrm{i})$ 是-i到 $z$ 的向量与正实轴的夹角.分别将它们平移到原点 $O$ ，从图1.10，可以看出

$$
\arg \frac {z - \mathrm{i}}{z + \mathrm{i}} = \arg (z - \mathrm{i}) - \arg (z + \mathrm{i}) = \frac {\pi}{4}
$$

是到两定点 i, -i 张角等于 $\frac{\pi}{4}$ 的点的轨迹.

由平面几何知，此时 $z$ 在集合 $\{z\mid |z + 1| = 2,\mathrm{Re}z <   0\}$ 上.

当 $\arg \frac{z - \mathrm{i}}{z + \mathrm{i}} = \arg (z - \mathrm{i}) - \arg (z + \mathrm{i}) = 0$ 时， $z$ 在 $\{z \mid \operatorname{Im} z > 1$ 或 $\operatorname{Im} z < -1\}$ 所表示的集合上.

因此，当 $0 < \arg \frac{z - \mathrm{i}}{z + \mathrm{i}} < \frac{\pi}{4}$ 时， $z$ 的轨迹即为圆周 $|z + 1| = 2$ 的外部左半平面的部分.

例1.9 证明复平面上的圆周可以写成

$$
A z \bar {z} + \beta \bar {z} + \bar {\beta} z + C = 0
$$

其中 A, C 为实数, $A \neq 0$ , $\beta$ 为复数且 $\left|\beta\right|^{2} > AC$ .

分析 由平面解析几何知, $xOy$ 平面上圆的一般方程为

$$
A \left(x ^ {2} + y ^ {2}\right) + B x + D y + C = 0
$$

其中， $A \neq 0, B^2 + D^2 - 4AC > 0$ ，因此只要能证明题给方程与圆的一般方程等价就行了.

证 $A z \bar {z} + \beta \bar {z} + \bar {\beta} z + C = 0$ ，将 $z \bar {z} = x ^ {2} + y ^ {2}, x = \frac {z + \bar {z}}{2}, y = \frac {z - \bar {z}}{2 i}$ 代入得

$$
A (x ^ {2} + y ^ {2}) + \beta (x - \mathrm{i} y) + \bar {\beta} (x + \mathrm{i} y) + C = 0
$$

整理得

$$
A \left(x ^ {2} + y ^ {2}\right) + (\beta + \bar {\beta}) x + \mathrm{i} (\bar {\beta} - \beta) y + C = 0
$$

设 $\beta = a + ib$ ，则 $\beta + \bar{\beta} = 2a$ ，记为 $B$ . i( $\bar{\beta} - \beta$ ) = 2b，记为 $D$ 。方程变为 $A(x^2 + y^2) + Bx + Dy + C = 0$ 。并且由 $|\beta|^2 > AC$ ，得 $B^2 + D^2 - 4AC > 0$ 。因此这是圆的一般方程。

反之，在 $xOy$ 平面上，由圆的一般方程 $A(x^{2} + y^{2}) + Bx + Dy + C = 0$ 且 $B^2 + D^2 > 4AC$ . 将 $z\bar{z} = x^2 + y^2, x = \frac{z + \bar{z}}{2}, y = \frac{z - \bar{z}}{2\mathrm{i}}$ 代入得

$$
A z \bar {z} + \frac {B}{2} (z + \bar {z}) + \frac {D}{2 \mathrm{i}} (z - \bar {z}) + C = 0
$$

整理得

$$
A z \bar {z} + \frac {1}{2} (B - \mathrm{i} D) z + \frac {1}{2} (B + \mathrm{i} D) \bar {z} + C = 0
$$

令 $\beta = \frac{B + Di}{2}$ 则有

$$
A z \overline {{z}} + \bar {\beta} z + \beta \overline {{z}} + C = 0, \quad | \beta | ^ {2} > A C
$$

例1.10 函数 $w = z^2 + \alpha z$ 把下列 $z$ 平面上的曲线映成 $w$ 平面上的怎样的曲线？

(1) 过点 $z = \alpha$ 且平行于虚轴的直线 $L_{1}$ ;

(2) 过点 $z = \alpha$ 且平行于实轴的直线 $L_{2}$ ;

(3) 过原点的直线 $L_{3}: z = (1 + \mathrm{i})t (-\infty < t < +\infty)$ .

分析 设 $z = x + \mathrm{i}y, a = a + \mathrm{i}b$ . 将 $w = z^2 + az$ 化为 $w = u(x, y) + \mathrm{i}v(x, y)$ 形式得

$$
w = \left(x ^ {2} - y ^ {2} + a x - b y\right) + \mathrm{i} (2 x y + a y + b x)
$$

即得

$$
u = x ^ {2} - y ^ {2} + a x - b y, v = 2 x y + a y + b x
$$

建立参数方程,然后消去参数,即得到 u 与 v 的关系,便可知在 w 平面的对应曲线.

解 (1) $L_{1}$ 的参数方程：

$$
x = a, \quad y = b + t \quad (- \infty <   t <   + \infty)
$$

代入 $u, v$ 得

$$
u = 2 \left(a ^ {2} - b ^ {2}\right) - 3 b t - t ^ {2}, v = 4 a b + 3 a t
$$

(2) $L_{2}$ 的参数方程：

$$
x = a + t, \quad y = b \quad (- \infty <   t <   + \infty)
$$

代入 $u, v$ ，得

$$
u = 2 \left(a ^ {2} - b ^ {2}\right) + 3 a t + t ^ {2}, \quad v = 4 a b + 3 b t
$$

(3) $L_{3}$ 的参数方程：

$$
x = t, \quad y = t \quad (- \infty <   t <   + \infty)
$$

代入 $u, v$ ，得

$$
u = (a - b) t, v = (a + b) t + 2 t ^ {2}
$$

消去参数 $t$ ，根据 $u,v$ 之间的关系，即得到 $L_{1},L_{2},L_{3}$ 在 $\pmb{w}$ 平面上的像.见图1.11.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/bff80ab373f4e401cc1da275e47e45bc36e42c871906d268c9c51e45b366ce98.jpg)



图1.11


例 1.11 （1）下列极限是否存在？若存在试确定其极限值.

$$
1 ^ {\circ} \lim _ {z \rightarrow \alpha} \frac {z ^ {2} - (\alpha + \beta) z + \alpha \beta}{z - \alpha}.
$$

$$
2 ^ {\circ} \lim _ {(x, y) \rightarrow (0, 0)} f (x, y) = \lim _ {(x, y) \rightarrow (0, 0)} \frac {x ^ {2} y + \mathrm{i} x y ^ {2}}{x ^ {3} - \mathrm{i} y ^ {3}}.
$$

(2) 下列函数是否连续?

$$
1 ^ {\circ} f (z) = \frac {z ^ {2} - (\alpha + \beta) z + \alpha \beta}{z - \alpha}, f (\alpha) = \alpha - \beta .
$$

$$
2 ^ {\circ} f (z) = f (x + \mathrm{i} y) = \frac {x ^ {2} y + \mathrm{i} x y ^ {2}}{x ^ {3} - \mathrm{i} y ^ {3}}.
$$

分析 考虑复变函数的极限定义中, $z\to z_{0}$ 的方式是任意的,以及若极限存在是惟一的.

解（1） $1^{\circ}$ 将分子 $z^{2} - (\alpha +\beta)z + \alpha \beta$ 因式分解得， $(z - \alpha)(z - \beta)$ ，我们看到：当 $z\neq \alpha$ 时， $f(z) = z - \beta .$ 

为求当 $z \to \alpha$ 时, $f(z)$ 的极限值, 设 $z = \alpha + r\mathrm{e}^{\mathrm{i}\theta}(r > 0)$ , 于是这等价于: 当 $r \to 0$ 时, 确定 $f(z) = \alpha - \beta + r\mathrm{e}^{\mathrm{i}\theta}$ 的极限值, 这时有 $\lim_{r \to 0} f(\alpha + r\mathrm{e}^{\mathrm{i}\theta}) = \alpha - \beta$ , 此即

$$
\lim _ {z \rightarrow a} \frac {z ^ {2} - (\alpha + \beta) z + \alpha \beta}{z - \alpha} = \alpha - \beta
$$

$2^{\circ}$ 当 $x \to 0, y \to 0$ 时， $f(x, y)$ 的极限不存在，为此设 $x = r\cos \theta, y = r\sin \theta$ ，于是 $x \to 0, y \to 0$ 有 $r \to 0$ .

$$
\lim _ {r \rightarrow 0} \frac {r ^ {3} \cos \theta \sin \theta (\cos \theta + \mathrm{i} \sin \theta)}{r ^ {3} (\cos^ {3} \theta - \mathrm{i} \sin^ {3} \theta)} = \frac {\cos \theta \sin \theta}{\cos^ {2} \theta - \mathrm{i} \sin \theta \cos \theta - \sin^ {2} \theta}
$$

我们看到此极限值依赖于 $\theta, x \to 0, y \to 0$ 以不同的方向，得到的极限值不同。因此 $f(x, y)$ 在原点无极限。

(2) $1^{\circ}$ 当 $z \neq \alpha$ 时, $f(z) = z - \beta$ 是连续的. 当 $z = \alpha$ 时, 由 (1) $\lim_{z \to \alpha} f(z) = \alpha - \beta = f(\alpha)$ , 因此 $f(z)$ 在复平面上处处连续.

$2^{\circ}$ 当 $x \neq 0, y \neq 0$ 时，即 $z \neq 0$ 时由 $f(z)$ 的分子、分母皆为连续函数，故 $f(z)$ 为连续的.

当 $x = 0, y = 0$ 时，由(1)的讨论 $\lim_{(x,y)\to (0,y)}f(x,y)$ 不存在，因此在 $z = 0$ 点不连续.

在除去原点的复平面上 $f(x,y)$ 连续.

## 三、测试题

1. 单项选择题.

(1) 已知 $z=\frac{\sqrt{2}}{2}(1-i)$ ，则 $z^{100}+z^{50}+1$ 的值为(). A. -i; B. i; C. 1; D. -1.

(2) 当 $n$ 为 3 的倍数时, 复数 $z = \left[\frac{1}{2} (-1 + \sqrt{3}\mathrm{i})\right]^n + \left[\frac{1}{2} (-1 - \sqrt{3}\mathrm{i})\right]^n$ 的值为 ( ). A. -1; B.1; C.-2; D.2.

(3) 设复数 $z$ 满足 $\arg (z + 2) = \frac{\pi}{3}, \arg (z - 2) = \frac{5\pi}{6}$ , 那么 $z = (\quad)$ . A. $-1 + \sqrt{3}\mathrm{i};$ B. $-\sqrt{3} +\mathrm{i};$ C. $-\frac{1}{2} +\frac{\sqrt{3}}{2}\mathrm{i};$ D. $-\frac{\sqrt{3}}{2} +\frac{1}{2}\mathrm{i}.$ 

(4) 已知 $z=\left(\frac{1-\mathrm{i}}{1+\mathrm{i}}\right)^{8}$ ，则 $z^{66}+2z^{33}-2$ 的值为(). A.-i; B.1; C.i; D.-1.

(5) 集合 $D=\{z\mid0<|z|<1\}$ ，则 D 是（）.
A. 无界域； B. 多连域； C. 单连域； D. 闭区域.

(6) 方程 $Rez^{2}=1$ 所代表的曲线是( ).  
A. 圆周； B. 椭圆； C. 双曲线； D. 抛物线.

(7) 下列方程所表示的曲线中，( )是椭圆.
A. $\left| z - 2 \right| + \left| z + 2 \right| = 5;$ B. $\left|\frac{z-1}{z+1}\right|=2;$ C. $\left| z \right| + Rez = 1;$ D. $Rez^{2} = 2.$ 

(8) 下列函数中, 都有 $f(0) = 0$ . 则 ( ) 在原点不连续.

A. $f(z) = \frac{\mathrm{Re}z}{1 + |z|}$ ; B. $f(z) = \frac{[\mathrm{Re}z]^2}{|z|}$ ; C. $f(z) = \frac{\mathrm{Re}z^2}{|z|^2}$ ; D. $f(z) = \frac{[\mathrm{Re}z^2]^2}{|z|^2}$ . 

(9) $\lim_{z\to z_0}\frac{\mathrm{Im}z - \mathrm{Im}z_0}{z - z_0} = (\quad)$ . A.i; B.-i; C.0; D.不存在.

(10) 已知方程 $z^{3}-z^{2}+z-1=0$ ，( )不是它的根.
A.i; B.-1; C.1; D.-i.

(11) 函数 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ 在点 $z_{0}=x_{0}+iy_{0}$ 处连续的充要条件是 ( ).  
A. $u(x,y)$ 在 $(x_{0},y_{0})$ 处连续；  
B. $v(x,y)$ 在 $(x_{0},y_{0})$ 处连续；  
C. $u(x,y)$ 和 $v(x,y)$ 在 $(x_{0},y_{0})$ 处连续；  
D. $u(x,y)+v(x,y)$ 在 $(x_{0},y_{0})$ 处连续.  
(12) 已知方程 $(1+2\mathrm{i})\bar{z}=4+3\mathrm{i}$ ，则 $z=(\quad)$ .  
A. $2+\mathrm{i}$ ; B. $-2+\mathrm{i}$ ; C. 2-i; D. -2-i.

2. 填空题.

(1) 设 $z=\frac{(3+4\mathrm{i})(1+\mathrm{i})^{12}}{\mathrm{i}^{5}(2+4\mathrm{i})^{2}}$ ，则 $\left|z\right|=$ ____.

(2) 设 $z = \frac{(1 - \mathrm{i})^5 - 1}{(1 + \mathrm{i})^5 + 1}$ , 则其实部为 ____ 虚部为 ____.

(3) 已知方程 $(1 + 2\mathrm{i})x + (3 - 5\mathrm{i})y = 1 - 3\mathrm{i}$ , 则 $x = \underline{\hspace{2cm}}$ , $y = \underline{\hspace{2cm}}$ .

(4) 一复数对应的向量按逆时针方向旋转 $\frac{2\pi}{3}$ 时对应的复数为 $1 + i$ , 则原复数是 ____.

(5) 已知 $z = \frac{-2}{1 + \sqrt{3}i}$ ，则 z 的辐角主值是 ____.

(6) 设 $z_{1} = \frac{1 + \mathrm{i}}{\sqrt{2}}, z_{2} = \sqrt{3} - \mathrm{i}$ , 则 $z_{1}z_{2}$ 的指数形式为 ____, $\frac{z_1}{z_2}$ 的指数形式为 ____.

(7) 满足不等式 $0 < |z + 1 + i| < 2$ 的集合是 ____.

(8) $\lim_{z\to 1}\frac{z\bar{z} + 2z - \bar{z} - 2}{z^2 - 1} =$ 

(9) 映射 $w=\frac{1+i}{z}$ 将圆周 $x^{2}+y^{2}=4$ 映成 w 平面上 ____.

3. 设 $a, b, c, d$ 为实数，试求二次方程

$$
x ^ {2} + (a + \mathrm{i} b) x + c + \mathrm{i} d = 0
$$

至少有一实根的条件.

4. 若 $z + z^{-1} = 2\cos \theta$ ，求证 $z^n + z^{-n} = 2\cos n\theta$ .

5. 试证以 $z_{1}$ 与 $z_{2}$ 为直径的两端点的圆周方程是 $\operatorname{Re}\left\{\frac{z_2 - z_1}{z - z_1}\right\} = 1 (z \neq z_1)$ , 且当点 $z$ 在圆内时有 $\operatorname{Re}\left\{\frac{z_2 - z_1}{z - z_1}\right\} > 1$ ; 当点 $z$ 在圆外时有 $\operatorname{Re}\left\{\frac{z_2 - z_1}{z - z_1}\right\} < 1$ .

6. 图示满足下列条件的点的存在范围.
(1) $Imz^{2} \leqslant 1;$ (2) $|z + 1||z - 1| < 1;$ (3) $\left|\frac{1}{z}\right| < 3;$ (4) $|z - 1| + |z + 1| < 4.$ 

7. 证明方程 $\left|\frac{z - z_1}{z - z_2}\right| = k (0 < k \neq 1, z_1 \neq z_2)$ 表示 $z$ 平面上一个圆周，其圆心为 $z_0$ ，半径为 $\rho$ ，且

$$
z _ {0} = \frac {z _ {1} - k ^ {2} z _ {2}}{1 - k ^ {2}}, \quad \rho = \frac {k | z _ {1} - z _ {2} |}{| 1 - k ^ {2} |}
$$

8. 设

$$
f (z) = \left\{ \begin{array}{c c} \frac {\operatorname{Re} (z ^ {2})}{| z | ^ {2}}, & z \neq 0 \\ 0, & z = 0 \end{array} \right.
$$

试证 $f(z)$ 在原点不连续.

9. 在映射 $w = z^2$ 之下, $z$ 平面上的双曲线 $x^2 - y^2 = 4$ , $xy = 6$ 映射成 $w$ 平面上的何种曲线?

## 四、测试题解答

1. 单项选择题.

(1) A. $z = \frac{\sqrt{2}}{2}(1 - i)$ , $z^{2} = -i \cdot z^{100} + z^{50} + 1 = (-i)^{50} + (-i)^{25} + 1 = -1 - i + 1 = -i$ . 

(2) D. 因为 $\frac{1}{2} (-1 + \sqrt{3}\mathrm{i})$ 和 $\frac{1}{2} (-1 - \sqrt{3}\mathrm{i})$ 是 1 的 3 次方根, 所以 $z = \left[\frac{1}{2} (-1 + \sqrt{3}\mathrm{i})\right]^n + \left[\frac{1}{2} (-1 - \sqrt{3}\mathrm{i})\right]^n = 2.$ 

(3) A. 如图 1.12 向量 $z - 2$ 与向量 $z + 2$ 夹角为 $\frac{5\pi}{6} - \frac{\pi}{3} = \frac{\pi}{2}$ , 在复平面上, 代表复数 $z - 2, z, z + 2$ 的点在平行于 $x$ 轴的直线上. 联结点 $0, z + 2, z - 2$ 的三角形为直角 $\triangle$ . 因此推出向量 $|z| = 2, \arg z = \frac{2\pi}{3}$ , 即 $z = -1 + \sqrt{3}i$ .

(4) B. 因为 $z = \left(\frac{1 - \mathrm{i}}{1 + \mathrm{i}}\right)^8 = \left[\left(\frac{1 - \mathrm{i}}{1 + \mathrm{i}}\right)^2\right]^4 = (-1)^4 = 1$ ，则 $z^{66} + 2z^{33} - 2 = 1$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/c1d0dc38c268fbcd31922362a4282abbd734182a97c65ed9dcc025dd3aed29e8.jpg)



图1.12


(5) B. 是去心单位圆.

(6) C. $Rez^{2}=1$ , 即 $x^{2}-y^{2}=1$ , 因此是双曲线.

(7) A, B 是圆周; C 是抛物线; D 是双曲线. $\left|z-2\right| + \left|z+2\right| = 5$ 可化 $\frac{x^{2}}{\left(\frac{5}{2}\right)^{2}} + \frac{y^{2}}{\left(\frac{3}{2}\right)^{2}} = 1$ 为椭圆.

(8) C. 令 $z = x + \mathrm{i}y, f(z) = \frac{\operatorname{Re} z^2}{|z|^2} = \frac{x^2 - y^2}{x^2 + y^2}$ , 当 $z$ 沿正实轴趋向原点时的极限为 1, 但当 $z$ 沿正虚轴趋向原点时的极限为 -1. 所以在原点不连续.

(9) D. $\lim_{z\to z_{0}}\frac{Imz-Imz_{0}}{z-z_{0}}$ . 令 $x=x_{0}, y\to y_{0}$ 时， $\lim_{x=x_{0}\atop y\to y_{0}}\frac{Imz-Imz_{0}}{z-z_{0}}=1$ ，令 $y=y_{0}$ ， $x\to x_{0}$ 时， $\lim_{x\to x_{0}\atop y\to y_{0}}\frac{Imz-Imz_{0}}{z-z_{0}}=0$ 。因此极限不存在。

(10) B. 将 $z = -1$ 代入方程左边得 $(-1)^{3} - (-1)^{2} - 1 - 1 \neq 0$ .

(11) C. 见教科书定理 1.7.2.

(12) A. $(1+2\mathrm{i})\bar{z}=4+3\mathrm{i}$ ，得 $\bar{z}=\frac{4+3\mathrm{i}}{1+2\mathrm{i}}=2-\mathrm{i}$ 所以 $z=2+\mathrm{i}$ .

2. 填空题.

(1) $\frac{1}{25} z = \frac{(3 + 4\mathrm{i})(1 + \mathrm{i})^{12}}{\mathrm{i}^5(2 + 4\mathrm{i})^6}, |z| = \frac{|3 + 4\mathrm{i}||1 + \mathrm{i}|^{12}}{|\mathrm{i}|^5|2 + 4\mathrm{i}|^6} = \frac{5 \times 2^6}{2^6 \times 5^3} = \frac{1}{25}$ . 

(2) $-\frac{1}{25}, -\frac{32}{25} z = \frac{(1 - i)^5 - 1}{(1 + i)^5 + 1} = \frac{(1 - i)^2(1 - i)^2(1 - i) - 1}{(1 + i)^2(1 + i)^2(1 + i) + 1} = \frac{(-2i)(-2i)(1 - i) - 1}{(2i)(2i)(2i) + 1} = \frac{-1 - 32i}{25}$ . 

(3) $x = -\frac{4}{11}, y = \frac{5}{11}$ . 方程化为 $x + 3y + \mathrm{i}(2x - 5y) = 1 - 3\mathrm{i}$ 比较实、虚部得

$\left\{ \begin{array}{l} x + 3y = 1 \\ 2x - 5y = -3 \end{array} \right.$ , 解之即得.

(4) $\frac{-1 + \sqrt{3}}{2} + \frac{-1 - \sqrt{3}}{2}$ i. 由题意 $z\mathrm{e}^{\mathrm{i}\frac{2\pi}{3}} = 1 + \mathrm{i}, z = \mathrm{e}^{-\mathrm{i}\frac{2\pi}{3}} (1 + \mathrm{i}) = \left(-\frac{1}{2} - \mathrm{i}\frac{\sqrt{3}}{2}\right)(1 + \mathrm{i}) = -\frac{1}{2} + \frac{\sqrt{3}}{2} - \mathrm{i}\left(\frac{1}{2} + \frac{\sqrt{3}}{2}\right)$ .

(5) $\frac{2\pi}{3} z = \frac{-2}{1 + \sqrt{3}\mathrm{i}} = \frac{-2(1 - \sqrt{3}\mathrm{i})}{(1 + \sqrt{3}\mathrm{i})(1 - \sqrt{3}\mathrm{i})} = -\frac{1}{2} +\frac{\sqrt{3}}{2}\mathrm{i},$ 所以 $\arg z = \frac{2\pi}{3}$ 

(6) $2\mathrm{e}^{\frac{\pi i}{12}}, \frac{1}{2}\mathrm{e}^{\frac{5\pi i}{12}}. z_1 = \frac{1 + \mathrm{i}}{\sqrt{2}} = \mathrm{e}^{\mathrm{i}\frac{\pi}{4}}, z_2 = \sqrt{3} - \mathrm{i} = 2\mathrm{e}^{-\mathrm{i}\frac{\pi}{6}}$ ，所以 $z_1z_2 = 2\mathrm{e}^{\mathrm{i}\left(\frac{\pi}{4} - \frac{\pi}{6}\right)} = 2\mathrm{e}^{\frac{\pi i}{12}}\frac{z_1}{z_2} = \frac{1}{2}\mathrm{e}^{\mathrm{i}\left(\frac{\pi}{4} + \frac{\pi}{6}\right)} = \frac{1}{2}\mathrm{e}^{\frac{5\pi i}{12}}.$ 

(7) 以 $(-1, -\mathrm{i})$ 为圆心, 2 为半径的去心圆周内部. 将不等式 $0 < |z + 1 + \mathrm{i}| < 2$ 化为 $0 < (x + 1)^2 + (y + 1)^2 < 4$ 即看出.

(8) $\frac{3}{2} \cdot \lim_{z \to 1} \frac{z\bar{z} + 2z - \bar{z} - 2}{z^2 - 1} = \lim_{z \to 1} \frac{(z - 1)(\bar{z} + 2)}{(z - 1)(z + 1)} \lim_{z \to 1} \frac{\bar{z} + 2}{z + 1} = \frac{3}{2}$ . 

(9) $u^2 + v^2 = \frac{1}{4}$ . $w = \frac{1 + \mathrm{i}}{z} = \frac{(1 + \mathrm{i})\overline{z}}{z\overline{z}} = \frac{(1 + \mathrm{i})(x - y)}{x^2 + y^2} = \frac{x + y}{x^2 + y^2} + \mathrm{i}\frac{x - y}{x^2 + y^2}$ . 即 $u(x, y) = \frac{x + y}{x^2 + y^2}, v(x, y) = \frac{x - y}{x^2 + y^2} u^2 + v^2 = \frac{(x + y)^2 + (x - y)^2}{(x^2 + y^2)^2} = \frac{1}{x^2 + y^2}$ , 将 $x^2 + y^2 = 4$ 代入即得.

3. 解 设 $x$ 为实数, 将原二次方程变为

$$
x ^ {2} + a x + \mathrm{i} b x + c + \mathrm{i} d = 0
$$

比较实部、虚部得

$$
\left\{ \begin{array}{l} x ^ {2} + a x + c = 0 \\ b x + d = 0 \end{array} \right.\tag{*}
$$

( * * ) 

在方程 $(\ast \ast)$ 中，若 $b \neq 0$ ，有实根 $x = -\frac{d}{b}$ ，代入方程 $(\ast)$ 得 $d^2 - adb + cb^2 = 0$ 。在方程 $(\ast)$ 中，若 $\Delta = a^2 - 4c \geqslant 0$ ，方程 $(\ast)$ 有两个实根，此时必须 $b = d = 0$ 。

总之若 $b \neq 0, d^2 - adb + cb^2 = 0$ ，原方程有一实根；若 $b = d = 0, a^2 - 4c \geqslant 0$ ，原方程有二实根。

4. 证 设 $z = r(\cos \theta + \mathrm{i}\sin \theta)$ , 则

$$
\begin{array}{r l} z + z ^ {- 1} & = r (\cos \theta + \mathrm{i} \sin \theta) + \frac {1}{r} [ \cos (- \theta) + \mathrm{i} \sin (- \theta) ] \\ & = \left(r + \frac {1}{r}\right) \cos \theta + \mathrm{i} \left(r - \frac {1}{r}\right) \sin \theta \end{array}
$$

由已知 $z + z^{-1} = 2\cos \theta$ ，得

$$
\left\{ \begin{array}{l} r + \frac {1}{r} = 2 \\ r - \frac {1}{r} = 0 \end{array} \right.
$$

解之得 $r = 1$ ，因此有

$$
\begin{array}{r l} z ^ {n} + z ^ {- n} & = (\cos \theta + \mathrm{i} \sin \theta) ^ {n} + (\cos \theta + \mathrm{i} \sin \theta) ^ {- n} \\ & = \cos n \theta + \mathrm{i} \sin n \theta + \cos n \theta - \mathrm{i} \sin n \theta \\ & = 2 \cos n \theta \end{array}
$$

5. 证 设 $z_{1} = x_{1} + \mathrm{i}y_{1}, z_{2} = x_{2} + \mathrm{i}y_{2}$ ,

$$
\begin{array}{r l} \frac {z _ {2} - z _ {1}}{z - z _ {1}} & = \frac {(x _ {2} - x _ {1}) + \mathrm{i} (y _ {2} - y _ {1})}{(x - x _ {1}) + \mathrm{i} (y - y _ {1})} \\ & = \frac {[ (x _ {2} - x _ {1}) + \mathrm{i} (y _ {2} - y _ {1}) ] [ (x - x _ {1}) - \mathrm{i} (y - y _ {1}) ]}{(x - x _ {1}) ^ {2} + (y - y _ {1}) ^ {2}} (z \neq z _ {1}) \end{array}
$$

因此

$$
\mathrm{Re} \left\{\frac {z _ {2} - z _ {1}}{z - z _ {1}} \right\} = 1
$$

等价于

$$
\frac {(x _ {2} - x _ {1}) (x - x _ {1}) + (y _ {2} - y _ {1}) (y - y _ {1})}{(x - x _ {1}) ^ {2} + (y - y _ {1}) ^ {2}} = 1
$$

即

$$
(x _ {2} - x _ {1}) (x - x _ {1}) + (y _ {2} - y _ {1}) (y - y _ {1}) = (x - x _ {1}) ^ {2} + (y - y _ {1}) ^ {2}
$$

整理得

$$
\left(x - \frac {x _ {1} + x _ {2}}{2}\right) ^ {2} + \left(y - \frac {y _ {1} + y _ {2}}{2}\right) ^ {2} = \left(\frac {x _ {2} - x _ {1}}{2}\right) ^ {2} + \left(\frac {y _ {2} - y _ {1}}{2}\right) ^ {2}
$$

此方程表示以 $\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$ 为圆心，以 $\sqrt{\left(\frac{x_2 - x_1}{2}\right)^2 + \left(\frac{y_2 - y_1}{2}\right)^2}$ 为半径的圆周. 写成复数形式即为

$$
\left| z - \frac {z _ {1} + z _ {2}}{2} \right| = \frac {\left| z _ {2} - z _ {1} \right|}{2}
$$

当 $z$ 在圆内时，

$$
\left| z - \frac {z _ {1} + z _ {2}}{2} \right| <   \frac {\left| z _ {1} - z _ {2} \right|}{2}
$$

$$
\left| \left(z - z _ {1}\right) + \left(z - z _ {2}\right) \right| <   \left| \left(z - z _ {1}\right) - \left(z - z _ {2}\right) \right|
$$

同除 $|z - z_1|$ 得

$$
\left| 1 + \frac {z - z _ {2}}{z - z _ {1}} \right| <   \left| 1 - \frac {z - z _ {2}}{z - z _ {1}} \right|
$$

令 $\zeta = \frac{z - z_2}{z - z_1}$ ，代入得

两端平方

$$
\left| 1 + \zeta \right| <   \left| 1 - \zeta \right|
$$

$$
\begin{array}{c} \left| 1 + \zeta \right| ^ {2} <   \left| 1 - \zeta \right| ^ {2} \\ (1 + \zeta) (1 + \bar {\zeta}) <   (1 - \zeta) (1 - \bar {\zeta}) \end{array}
$$

得

$$
\zeta + \bar {\zeta} <   0
$$

即 $\operatorname{Re}\zeta < 0$ 

$$
\mathrm{Re} \frac {z - z _ {2}}{z - z _ {1}} <   0
$$

但

$$
\frac {z - z _ {2}}{z - z _ {1}} = 1 - \frac {z _ {2} - z _ {1}}{z - z _ {1}}
$$

因此，当 $z$ 在圆内时有 $\operatorname{Re} \frac{z_2 - z_1}{z - z_1} > 1$ ，同时得，当 $z$ 在圆外时，有 $\operatorname{Re} \frac{z_2 - z_1}{z - z_1} < 1$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/13c63e9a364c25f667288358543c29b92bdf96cb0bf31af94a16a197b5fb32a6.jpg)


$$
\begin{array}{c} z ^ {2} = x ^ {2} - y ^ {2} + \mathrm{i} 2 x y \\ \operatorname{Im} z ^ {2} \leqslant 1 \end{array}
$$


图1.13


$$
2 x y \leqslant 1
$$

$$
x y \leqslant \frac {1}{2}
$$

是以双曲线 $xy = \frac{1}{2}$ 为边界的外部区域位于第一、三象限如图1.13.

(2) 设 $z = r(\cos \theta + \mathrm{i}\sin \theta), |z + 1||z - 1| = 1, |z^2 - 1| = 1, |r^2 (\cos 2\theta + \mathrm{i}\sin 2\theta) - 1|^2 = 1, [r^2 (\cos 2\theta + \mathrm{i}\sin 2\theta) - 1][r^2 (\cos 2\theta - \mathrm{i}\sin 2\theta) - 1] = 1.$ 整理得

$$
r ^ {2} (r ^ {2} - 2 \cos 2 \theta) = 0
$$

这是双纽线 $r = 0, r^2 = 2\cos 2\theta$ 。因此 $\left|z + 1\right| \left|z - 1\right| < 1$ 是以双纽线 $r = 0, r^2 = 2\cos 2\theta$ 为边界的内部区域如图1.14。

(3) $\left|\frac{1}{z}\right|<3,\left|z\right|>\frac{1}{3}$ ，为圆周 $\left|z\right|=\frac{1}{3}$ 的外部(如图1.15).

(4) 以 -1, 1 为焦点, 动点 $z(x, y)$ 到点 $(-1, 0)$ 及 $(1, 0)$ 距离和为 4 的椭圆周内部区域 (如图 1.16).

7. 证 $|z - z_1| = k |z - z_2|$ ，所以

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/ac05f26656011687597277ac16bde17910f8b0a125db6d4da6b9941294c7753f.jpg)



图1.14


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/4ad5ffd807f16855dad2a6d6558bcabd72c82f46628ed484b7e442d70e36d1c5.jpg)



图1.15


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/f238329c4c535e1a87bc1a1c3e5076d05c5612b54d33dca6e87f77c4b147df8d.jpg)



图1.16


$$
\left| \left(z - z _ {1}\right) - k ^ {2} \left(z - z _ {2}\right) \right| = k \left| \left(z - z _ {1}\right) - \left(z - z _ {2}\right) \right|
$$

整理得，

$$
\left| \left(1 - k ^ {2}\right) z - \left(z _ {1} - k ^ {2} z _ {2}\right) \right| = k \left| z _ {1} - z _ {2} \right|
$$

上式两边同除以 $|1 - k^2|$ ，得到

$$
\left| z - \frac {z _ {1} - k ^ {2} z _ {2}}{1 - k ^ {2}} \right| = \frac {k}{\left| 1 - k ^ {2} \right|} \left| z _ {1} - z _ {2} \right|
$$

即

$$
\left| z - z _ {0} \right| = 9
$$

8. 证 $\frac{\operatorname{Re}(z^2)}{|z|^2} = \frac{x^2 - y^2}{x^2 + y^2}$ , 设直线 $l: y = mx$ , 则在直线 $l$ 上

$$
f (z) = \frac {x ^ {2} - m ^ {2} x ^ {2}}{x ^ {2} + m ^ {2} x ^ {2}} = \frac {1 - m ^ {2}}{1 + m ^ {2}}
$$

因此当 $z$ 沿 $l$ 趋于原点时

$$
f (z) \rightarrow \frac {1 - m ^ {2}}{1 + m ^ {2}}
$$

当 $m$ 变化时, $\frac{1 - m^2}{1 + m^2}$ 即随之变化, 所以当 $z$ 沿不同的直线趋于原点时, $f(z)$ 的极限值就不同. 这就证明了 $\lim_{z \to 0} f(z)$ 不存在. 因而在点 $z = 0$ 处, $f(z)$ 不连续.

9. 解

$$
\begin{array}{r l} w & = f (z) = u (x, y) + \mathrm{i} v (x, y) \\ & = z ^ {2} = (x + \mathrm{i} y) ^ {2} = (x ^ {2} - y ^ {2}) + \mathrm{i} 2 x y \end{array}
$$

因此有

$$
\begin{array}{c} u (x, y) = x ^ {2} - y ^ {2} \\ v (x, y) = 2 x y \end{array}
$$

于是 $z$ 平面上的双曲线 $x^{2} - y^{2} = 4$ 映射成 $\pmb{w}$ 平面上的平行于虚轴的直线 $u = 4$ ; $xy = 6$ 映射成 $\pmb{w}$ 平面上的平行于实轴的直线 $v = 3$ .

## 五、教科书习题一解答

## A 类

1. 求下列复数的实部与虚部、共轭复数、模与辐角.

(1) $\frac{1}{3+2i}$ ; (2) $\frac{1}{i}-\frac{3i}{1-i}$ ; (3) $\frac{(3+4i)(2-5i)}{2i}$ ; (4) $i^{8}-4i^{21}+i$ . 

解 (1)

$$
\frac {1}{3 + 2 \mathrm{i}} = \frac {3 - 2 \mathrm{i}}{(3 + 2 \mathrm{i}) (3 - 2 \mathrm{i})} = \frac {1}{1 3} (3 - 2 \mathrm{i})
$$

所以

$$
\operatorname{Re} \left\{\frac {1}{3 + 2 \mathrm{i}} \right\} = \frac {3}{1 3}, \quad \operatorname{Im} \left\{\frac {1}{3 + 2 \mathrm{i}} \right\} = - \frac {2}{1 3}
$$

$$
\overline {{\left(\frac {1}{3 + 2 \mathrm{i}}\right)}} = \frac {1}{1 3} (3 + 2 \mathrm{i}), \quad \left| \frac {1}{3 + 2 \mathrm{i}} \right| = \sqrt {\left(\frac {3}{1 3}\right) ^ {2} + \left(- \frac {2}{1 3}\right) ^ {2}} = \frac {\sqrt {1 3}}{1 3}
$$

$$
\begin{array}{r l} \operatorname{Arg} \left(\frac {1}{3 + 2 \mathrm{i}}\right) & = \arg \left(\frac {1}{3 + 2 \mathrm{i}}\right) + 2 k \pi \\ & = - \arctan \frac {2}{3} + 2 k \pi , k = 0, \pm 1, \pm 2, \dots \end{array}
$$

$$
\frac {1}{i} - \frac {3 i}{1 - i} = \frac {- i}{i (- i)} - \frac {3 i (1 + i)}{(1 - i) (1 + i)} = - i - \frac {1}{2} (- 3 + 3 i) = \frac {3}{2} - \frac {5}{2} i \tag {2}
$$

所以

$$
\mathrm{Re} \left\{\frac {1}{\mathrm{i}} - \frac {3 \mathrm{i}}{1 - \mathrm{i}} \right\} = \frac {3}{2}, \quad \mathrm{Im} \left\{\frac {1}{\mathrm{i}} - \frac {3 \mathrm{i}}{1 - \mathrm{i}} \right\} = - \frac {5}{2}
$$

$$
\overline {{\left(\frac {1}{i} - \frac {3 i}{1 - i}\right)}} = \frac {3}{2} + \frac {5}{2} i, \quad \left| \frac {1}{i} - \frac {3 i}{1 - i} \right| = \sqrt {\left(\frac {3}{2}\right) ^ {2} + \left(- \frac {5}{2}\right) ^ {2}} = \frac {\sqrt {3 4}}{2}
$$

$$
\begin{array}{r l} \operatorname{Arg} \left(\frac {1}{i} - \frac {3 i}{1 - i}\right) & = \arg \left(\frac {1}{i} - \frac {3 i}{1 - i}\right) + 2 k \pi \\ & = - \arctan \frac {5}{3} + 2 k \pi , k = 0, \pm 1, \pm 2, \dots \end{array}
$$

(3) 

$$
\begin{array}{r l} \frac {(3 + 4 \mathrm{i}) (2 - 5 \mathrm{i})}{2 \mathrm{i}} & = \frac {(3 + 4 \mathrm{i}) (2 - 5 \mathrm{i}) (- 2 \mathrm{i})}{(2 \mathrm{i}) (- 2 \mathrm{i})} = \frac {(2 6 - 7 \mathrm{i}) (- 2 \mathrm{i})}{4} \\ & = \frac {- 7 - 2 6 \mathrm{i}}{2} = - \frac {7}{2} - 1 3 \mathrm{i} \end{array}
$$

所以

$$
\operatorname{Re} \left\{\frac {(3 + 4 \mathrm{i}) (2 - 5 \mathrm{i})}{2 \mathrm{i}} \right\} = - \frac {7}{2}
$$

$$
\operatorname{Im} \left\{\frac {(3 + 4 \mathrm{i}) (2 - 5 \mathrm{i})}{2 \mathrm{i}} \right\} = - 1 3, \quad \overline {{\left[ \frac {(3 + 4 \mathrm{i}) (2 - 5 \mathrm{i})}{2 \mathrm{i}} \right]}} = - \frac {7}{2} + 1 3 \mathrm{i}
$$

$$
\left| \frac {(3 + 4 \mathrm{i}) (2 - 5 \mathrm{i})}{2 \mathrm{i}} \right| = \frac {5 \sqrt {2 9}}{2}
$$

$$
\begin{array}{r l} \operatorname{Arg} \left[ \frac {(3 + 4 \mathrm{i}) (2 - 5 \mathrm{i})}{2 \mathrm{i}} \right] & = \arg \left[ \frac {(3 + 4 \mathrm{i}) (2 - 5 \mathrm{i})}{2 \mathrm{i}} \right] + 2 k \pi = \arctan \frac {2 6}{7} - \pi + 2 k \pi \\ & = \arctan \frac {2 6}{7} + (2 k - 1) \pi , k = 0, \pm 1, \pm 2, \dots \end{array}
$$

(4) 

$$
\begin{array}{r l} \mathrm{i} ^ {8} - 4 \mathrm{i} ^ {2 1} + \mathrm{i} & = (\mathrm{i} ^ {2}) ^ {4} - 4 (\mathrm{i} ^ {2}) ^ {1 0} \mathrm{i} + \mathrm{i} = (- 1) ^ {4} - 4 (- 1) ^ {1 0} \mathrm{i} + \mathrm{i} \\ & = 1 - 4 \mathrm{i} + \mathrm{i} = 1 - 3 \mathrm{i} \end{array}
$$

所以

$$
\begin{array}{r l} & \mathrm{Re} \left\{\mathrm{i} ^ {8} - 4 \mathrm{i} ^ {2 1} + \mathrm{i} \right\} = 1, \mathrm{Im} \left\{\mathrm{i} ^ {8} - 4 \mathrm{i} ^ {2 1} + \mathrm{i} \right\} = - 3 \\ & \overline {{(\mathrm{i} ^ {8} - 4 \mathrm{i} ^ {2 1} + \mathrm{i})}} = 1 + 3 \mathrm{i}, \quad | \mathrm{i} ^ {8} - 4 \mathrm{i} ^ {2 1} + \mathrm{i} | = \sqrt {1 0} \\ & \mathrm{Arg} (\mathrm{i} ^ {8} - 4 \mathrm{i} ^ {2 1} + \mathrm{i}) = \arg (\mathrm{i} ^ {8} - 4 \mathrm{i} ^ {2 1} + \mathrm{i}) + 2 k \pi = \arg (1 - 3 \mathrm{i}) + 2 k \pi \\ & = - \arctan 3 + 2 k \pi , k = 0, \pm 1, \pm 2, \dots \end{array}
$$

2. 如果等式 $\frac{x + 1 + \mathrm{i}(y - 3)}{5 + 3\mathrm{i}} = 1 + \mathrm{i}$ 成立，试求实数 $x, y$ 为何值.

解 由于

$$
\begin{array}{r l} & \frac {x + 1 + \mathrm{i} (y - 3)}{5 + 3 \mathrm{i}} = \frac {[ x + 1 + i (y - 3) ] (5 - 3 \mathrm{i})}{(5 + 3 \mathrm{i}) (5 - 3 \mathrm{i})} \\ & = \frac {5 (x + 1) + 3 (y - 3) + \mathrm{i} [ - 3 (x + 1) + 5 (y - 3) ]}{3 4} \\ & = \frac {1}{3 4} [ (5 x + 3 y - 4) + \mathrm{i} (- 3 x + 5 y - 1 8) ] = 1 + \mathrm{i} \end{array}
$$

比较等式两端的实、虚部，得

$$
\left\{ \begin{array}{l} 5 x + 3 y - 4 = 3 4 \\ - 3 x + 5 y - 1 8 = 3 4 \end{array} \right.
$$

或

$$
\left\{ \begin{array}{l} 5 x + 3 y = 3 8 \\ - 3 x + 5 y = 5 2 \end{array} \right.
$$

解得 x=1, y=11.

3. 求复数 $w = \frac{1 + z}{1 - z}$ (复数 $z \neq 1$ ) 的实部、虚部和模.

解 $w = \frac{1 + z}{1 - z} = \frac{(1 + z)(1 - \bar{z})}{(1 - z)(1 - \bar{z})} = \frac{1 - z\bar{z} + z - \bar{z}}{|1 - z|^2} = \frac{1 - |z|^2}{|1 - z|^2} + i\frac{2\mathrm{Im}z}{|1 - z|^2}$ 所以

$$
\operatorname{Re} w = \frac {1 - | z | ^ {2}}{| 1 - z | ^ {2}}, \operatorname{Im} w = \frac {2 \operatorname{Im} z}{| 1 - z | ^ {2}}
$$

$$
| w | = \frac {| 1 + z |}{| 1 - z |} = \frac {\sqrt {(1 + z) (1 + \overline {{z}})}}{| 1 - z |} = \frac {\sqrt {1 + | z | ^ {2} + 2 \operatorname{Re} z}}{| 1 - z |}
$$

4. 求 $\frac{(3 + 4\mathrm{i})^2}{(1 - 2\mathrm{i})(3 - \mathrm{i})}$ 的模.

解

$$
\left| \frac {(3 + 4 \mathrm{i}) ^ {2}}{(1 - 2 \mathrm{i}) (3 - \mathrm{i})} \right| = \frac {| 3 + 4 \mathrm{i} | ^ {2}}{| 1 - 2 \mathrm{i} | | 3 - \mathrm{i} |} = \frac {2 5}{\sqrt {5 0}} = \frac {5}{\sqrt {2}} = \frac {5 \sqrt {2}}{2}
$$

5. 若 $|a| < 1, |b| < 1$ ，试证： $\left|\frac{a - b}{1 - \bar{a}b}\right| < 1$ .

$$
\left| \frac {a - b}{1 - \bar {a} b} \right| <   1 \iff | a - b | ^ {2} <   | 1 - \bar {a} b | ^ {2} \iff | 1 - \bar {a} b | ^ {2} - | a - b | ^ {2} > 0
$$

然而

$$
\begin{array}{r l} \left| 1 - \bar {a} b \right| ^ {2} - \left| a - b \right| ^ {2} & = (1 - \bar {a} b) (1 - a \bar {b}) - (a - b) (\bar {a} - \bar {b}) \\ & = 1 + | a | ^ {2} | b | ^ {2} - a \bar {b} - \bar {a} b - | a | ^ {2} + a \bar {b} + \bar {a} b - | b | ^ {2} \\ & = 1 - | a | ^ {2} + | b | ^ {2} (| a | ^ {2} - 1) \\ & = (1 - | a | ^ {2}) (1 - | b | ^ {2}) > 0 \end{array}
$$

即

$$
\left| \frac {a - b}{1 - \bar {a} b} \right| <   1
$$

6. 将下列复数化成三角表示式和指数表示式.

$$
(1) \mathrm{i}; (2) - 1; (3) 1 + \mathrm{i} \sqrt {3}; (4) 1 - \cos \varphi + \mathrm{i} \sin \varphi (0 \leqslant \varphi \leqslant \pi); (5) \frac {2 \mathrm{i}}{- 1 + \mathrm{i}};
$$

(6) $\frac{(\cos 5\varphi + \mathrm{i}\sin 5\varphi)^2}{(\cos 3\varphi - \mathrm{i}\sin 3\varphi)^3}$ . 

解 (1) $\mathrm{i} = \cos \frac{\pi}{2} + \mathrm{i}\sin \frac{\pi}{2} = \mathrm{e}^{\mathrm{i}\frac{\pi}{2}}$ ;

(2) $-1 = \cos \pi + i \sin \pi = e^{i \pi}$ ; 

(3) $1 + \mathrm{i}\sqrt{3} = 2\left(\frac{1}{2} +\mathrm{i}\frac{\sqrt{3}}{2}\right) = 2\left(\cos \frac{\pi}{3} +\mathrm{i}\sin \frac{\pi}{3}\right) = 2\mathrm{e}^{\mathrm{i}\frac{\pi}{3}};$ 

$$
\begin{array}{r l} 1 - \cos \varphi + \mathrm{i} \sin \varphi & = 2 \sin^ {2} \frac {\varphi}{2} + \mathrm{i} 2 \sin \frac {\varphi}{2} \cos \frac {\varphi}{2} = 2 \sin \frac {\varphi}{2} \left(\sin \frac {\varphi}{2} + \mathrm{i} \cos \frac {\varphi}{2}\right) \\ & = 2 \sin \frac {\varphi}{2} \left(\cos \frac {\pi - \varphi}{2} + \mathrm{i} \sin \frac {\pi - \varphi}{2}\right) = 2 \sin \frac {\varphi}{2} \mathrm{e} ^ {\mathrm{i} \frac {\pi - \varphi}{2}} (0 \leqslant \varphi \leqslant \pi); \end{array} \tag {4}
$$

$$
\begin{array}{r l} \frac {2 \mathrm{i}}{- 1 + \mathrm{i}} & = \frac {1}{2} 2 \mathrm{i} (- 1 - \mathrm{i}) = 1 - \mathrm{i} = \sqrt {2} \left(\frac {1}{\sqrt {2}} - \mathrm{i} \frac {1}{\sqrt {2}}\right) \\ & = \sqrt {2} \left(\cos \frac {\pi}{4} - \mathrm{i} \sin \frac {\pi}{4}\right) \\ & = \sqrt {2} \mathrm{e} ^ {- \mathrm{i} \frac {\pi}{4}}; \end{array} \tag {5}
$$

$$
\frac {(\cos 5 \varphi + \mathrm{i} \sin 5 \varphi) ^ {2}}{(\cos 3 \varphi - \mathrm{i} \sin 3 \varphi) ^ {3}} = (\mathrm{e} ^ {\mathrm{i} 5 \varphi}) ^ {2} / (\mathrm{e} ^ {- \mathrm{i} 3 \varphi}) ^ {3} = \mathrm{e} ^ {\mathrm{i} 1 0 \varphi} / \mathrm{e} ^ {- \mathrm{i} 9 \varphi} = \mathrm{e} ^ {\mathrm{i} 1 9 \varphi} = \cos 1 9 \varphi +
$$

7. 当 $|z| \leqslant 1$ 时, 求 $|z^n + a|$ 的最大值, 其中 $n$ 为正整数, $a$ 为复数.

解 由于 $|z^n + a| \leqslant |z|^n + |a| \leqslant 1 + |a|$ ，且当 $z = \mathrm{e}^{\frac{\arg a}{n}}$ 时，有

$$
\left| z ^ {n} + a \right| = \left| \left(\mathrm{e} ^ {\frac {\mathrm{i} \arg a}{n}}\right) ^ {n} + \left| a \right| \mathrm{e} ^ {\mathrm{i} \arg a} \right| = \left| (1 + | a |) \mathrm{e} ^ {\mathrm{i} \arg a} \right| = 1 + | a |
$$

故 $1 + |a|$ 为所求.

8. 一个复数乘以 -i, 它的模与辐角有何改变?

解 设复数 $z = |z| \mathrm{e}^{\mathrm{i}\mathrm{Arg}z}$ , 则 $z(-\mathrm{i}) = |z| \mathrm{e}^{\mathrm{i}\mathrm{Arg}z} \cdot \mathrm{e}^{-\mathrm{i}\frac{\pi}{2}} = |z| \mathrm{e}^{\mathrm{i}\left(\mathrm{Arg}z - \frac{\pi}{2}\right)}$ , 可知复数的模不变, 辐角减少 $\frac{\pi}{2}$ .

9. 如果多项式 $P(z)=a_{0}+a_{1}z+a_{2}z^{2}+\cdots+a_{n}z^{n}$ 的系数均为实数，证明： $P(\bar{z})=\overline{P(z)}$ .

证 事实上，

$$
\begin{array}{r l} P (\bar {z}) & = a _ {0} + a _ {1} \bar {z} + a _ {2} \bar {z} ^ {2} + \dots + a _ {n} \bar {z} ^ {n} = \bar {a} _ {0} + \bar {a} _ {1} \bar {z} + \bar {a} _ {2} \overline {{z ^ {2}}} + \dots + \bar {a} _ {n} \overline {{z ^ {n}}} \\ & = \overline {{a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \cdots + a _ {n} z ^ {n}}} = \overline {{P (z)}} \end{array}
$$

10. 试求下列各式的 $x$ 与 $y(x, y$ 都是实数).

(1) $(1 + 2\mathrm{i})x + (3 - 5\mathrm{i})y = 1 - 3\mathrm{i};$ 

(2) $(x + y)^{2}\mathrm{i} - \frac{6}{\mathrm{i}} - x = -y + 5(x + y)\mathrm{i} - 1;$ 

(3) $x + \mathrm{i}y = \sqrt{a + \mathrm{i}b}$ . 

解 (1)由 $(1 + 2\mathrm{i})x + (3 - 5\mathrm{i})y = 1 - 3\mathrm{i}$ 可得

$$
(x + 3 y) + \mathrm{i} (2 x - 5 y) = 1 - 3 \mathrm{i}
$$

因此

$$
\left\{ \begin{array}{l} x + 3 y = 1 \\ 2 x - 5 y = - 3 \end{array} \Rightarrow \left\{ \begin{array}{l} x = - \frac {4}{1 1} \\ y = \frac {5}{1 1} \end{array} \right. \right.
$$

(2) 由 $(x + y)^{2}\mathrm{i} - \frac{6}{\mathrm{i}} - x = -y + 5(x + 1)\mathrm{i} - 1$ ，可得 $-x + [(x + y)^{2} + 6]\mathrm{i} = -1 - y + 5(x + y)\mathrm{i}$ 

因此

$$
\left\{ \begin{array}{l} {- x = - 1 - y} \\ {(x + y) ^ {2} + 6 = 5 (x + y)} \end{array} \Rightarrow \left\{ \begin{array}{l} {x _ {1} = 2} \\ {y _ {1} = 1} \end{array} \text {和} \left\{ \begin{array}{l} {x _ {2} = \frac {3}{2}} \\ {y _ {2} = \frac {1}{2}} \end{array} \right. \right. \right.
$$

(3) 由 $x + \mathrm{i}y = \sqrt{a + \mathrm{i}b} \iff (x + \mathrm{i}y)^2 = a + \mathrm{i}b$ ，可得

$$
x ^ {2} - y ^ {2} + \mathrm{i} 2 x y = a + \mathrm{i} b
$$

因此

$$
\left\{ \begin{array}{l} x ^ {2} - y ^ {2} = a \\ 2 x y = b \end{array} \Rightarrow \left\{ \begin{array}{l} x = \pm \frac {b}{| b |} \sqrt {\frac {\sqrt {a ^ {2} + b ^ {2}} + a}{2}} \\ y = \pm \sqrt {\frac {\sqrt {a ^ {2} + b ^ {2}} - a}{2}} \end{array} \right. \right.
$$

即

$$
x = \pm \sqrt {\frac {\sqrt {a ^ {2} + b ^ {2}} + a}{2}}, y = \pm \sqrt {\frac {\sqrt {a ^ {2} + b ^ {2}} - a}{2}}
$$

其中若 b>0，取同号，若 b<0，取异号。

11. 已知两点 $z_{1}$ 与 $z_{2}$ (或已知三点 $z_{1}, z_{2}, z_{3}$ ) 问下列各点位于何处？

(1) $z = \frac{1}{2} (z_1 + z_2)$ ; 

(2) $z = \lambda z_{1} + (1 - \lambda)z_{2}$ （其中 $\lambda$ 为实数）；

(3) $z = \frac{1}{3} (z_{1} + z_{2} + z_{3})$ 

解 令 $z_{k} = x_{k} + \mathrm{i}y_{k}, k = 1,2,3$ ，则：

(1) $z = \frac{x_1 + x_2}{2} + \mathrm{i}\frac{y_1 + y_2}{2}$ , 知点 $z$ 位于 $z_1$ 与 $z_2$ 连线的中点.

(2) $z = x_{2} - \lambda (x_{2} - x_{1}) + \mathrm{i}[y_{2} - \lambda (y_{2} - y_{1})]$ , 知点位于 $z_{1}$ 与 $z_{2}$ 连线上定比 $\lambda = \frac{|z - z_1|}{|z_2 - z_1|}$ 处.

(3) $z = \frac{1}{3} (x_{1} + x_{2} + x_{3}) + \frac{\mathrm{i}}{3} (y_{1} + y_{2} + y_{3})$ ，由几何知识知点 $\pmb{z}$ 位于 $\triangle z_1z_2z_3$ 的重心处.

12. 求下列各式的值.

(1) $(\sqrt{3} - \mathrm{i})^5$ ; (2) $(1 + \mathrm{i})^6$ ; (3) $\sqrt[6]{-1}$ ; (4) $(1 - \mathrm{i})^{\frac{1}{3}}$ . 

解 (1) $(\sqrt{3} - \mathrm{i})^5 = \left[2\left(\frac{\sqrt{3}}{2} - \frac{\mathrm{i}}{2}\right)\right]^5 = (2\mathrm{e}^{-\mathrm{i}\pi /6})^5 = 32\mathrm{e}^{-\mathrm{i}5\pi /6} = 32\left[\cos \left(-\frac{5\pi}{6}\right) + \mathrm{i}\sin \left(-\frac{5\pi}{6}\right)\right] = -16\sqrt{3} - \mathrm{i} / 6.$ 

(2) $(1 + \mathrm{i})^6 = \left[\sqrt{2}\left(\frac{1}{\sqrt{2}} +\frac{\mathrm{i}}{\sqrt{2}}\right)\right]^6 = \left(\sqrt{2}\mathrm{e}^{\mathrm{i}\pi /4}\right)^6 = 8\mathrm{e}^{\mathrm{i}3\pi /2} = -8\mathrm{i}.$ 

(3) $\sqrt[6]{-1} = (\mathrm{e}^{\mathrm{i}\pi})\frac{1}{6} = \mathrm{e}^{\mathrm{i}\pi (2k + 1) / 6}, k = 0,1,2,3,4,5.$ 可知 $\sqrt[6]{-1}$ 的6个值分别是：

$$
\mathrm{e} ^ {\mathrm{i} \pi / 6} = \frac {\sqrt {3}}{2} + \frac {\mathrm{i}}{2}, \quad \mathrm{e} ^ {\mathrm{i} \pi / 2} = \mathrm{i}, \quad \mathrm{e} ^ {\mathrm{i} 5 \pi / 6} = - \frac {\sqrt {3}}{2} + \frac {\mathrm{i}}{2},
$$

$$
\mathrm{e} ^ {\mathrm{i} 7 \pi / 6} = - \frac {\sqrt {3}}{2} - \frac {\mathrm{i}}{2}, \quad \mathrm{e} ^ {\mathrm{i} 3 \pi / 2} = - \mathrm{i}, \quad \mathrm{e} ^ {\mathrm{i} 1 1 \pi / 6} = \frac {\sqrt {3}}{2} - \frac {\mathrm{i}}{2}
$$

(4) $(1 - \mathrm{i})^{\frac{1}{3}} = \left[\sqrt{2}\left(\frac{1}{\sqrt{2}} -\frac{\mathrm{i}}{\sqrt{2}}\right)\right]^{\frac{1}{3}} = (\sqrt{2}\mathrm{e}^{-\mathrm{i}\pi /4})^{\frac{1}{3}} = \sqrt[6]{2}\mathrm{e}^{\mathrm{i}\left(-\frac{\pi}{4} +2k\pi\right) / 3},k = 0,1,2.$ 可

知 $(1 - \mathrm{i})^{\frac{1}{3}}$ 的3个值分别是：

$$
\sqrt [ 6 ]{2} \mathrm{e} ^ {- \mathrm{i} \pi / 2} = \sqrt [ 6 ]{2} \left(\cos \frac {\pi}{1 2} - \mathrm{i} \sin \frac {\pi}{1 2}\right), \quad \sqrt [ 6 ]{2} \mathrm{e} ^ {\mathrm{i} 7 \pi / 1 2} = \sqrt [ 6 ]{2} \left(\cos \frac {7 \pi}{1 2} + \mathrm{i} \sin \frac {7 \pi}{1 2}\right),
$$

$$
\sqrt [ 6 ]{2} \mathrm{e} ^ {\mathrm{i} 5 \pi / 4} = \sqrt [ 6 ]{2} \left(\cos \frac {5 \pi}{4} + \mathrm{i} \sin \frac {5 \pi}{4}\right)
$$

13. 指出下列各题中点 $z$ 的存在范围，并作图.

(1) $|z - \mathrm{i}| = 6;$ (2) $|z + 2\mathrm{i}|\geqslant 1;$ 

(3) $\mathrm{Re}z^2\leqslant 1$ (4) $\operatorname {Re}(\mathrm{i}\overline{z}) = 3;$ 

(5) $|z + i| = |z - i|$ ; (6) $|z + 3| + |z + 1| = 4$ ; 

(7) $\left|\frac{1}{z}\right| < 3;$ (8) $\left|\frac{z - 3}{z - 2}\right| \geqslant 1;$ 

(9) $|\arg z| \leqslant \pi / 3$ ; (10) $\arg (z - i) = \frac{\pi}{4}$ . 

解（1）以点 $z_0 = \mathrm{i}$ 为圆心，半径为6的圆周(见下图(a))；

(2) 以点 $z_{0} = -2i$ 为圆心，半径为 1 的圆周及外部（见下图(b)）；

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/e56486101ec97e20f603cd59f41a5fa75645c4aa514d8716b348570c03e94c75.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/a9df61a937a7c24463bfb7beff6367d4b0bf722a6e4c8decbfae9b541359d9bf.jpg)



(b)


(3) 由于 $\operatorname{Re} z^2 \leqslant 1 \iff x^2 - y^2 \leqslant 1$ . 知点 $z$ 的范围是双曲线 $x^2 - y^2 = 1$ 及内部(见下图(c));

(4) $\mathrm{i}\bar{z}=\mathrm{i}(x-\mathrm{i}y)=y+\mathrm{i}x$ ，故 $\mathrm{Re}(\mathrm{i}\bar{z})=3\quad\Longleftrightarrow\quad y=3$ 。知点 z 的范围是直线 y=3（见下图(d)）；

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/741ed2cb3df95cd51f91d1a61571e7177265ba43043d753edec59300f9296790.jpg)



(c)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/98d26a687330a476e90fdb47d676e48fe1fc76546e5b698527f6d4175ad49aeb.jpg)



(d)


(5) $|z + i| = |z - i| \Longleftrightarrow |z + i|^2 = |z - i|^2 \Longleftrightarrow (z + i)(\bar{z} - i) =$ 

$$
(z - \mathrm{i}) (\bar {z} + \mathrm{i}) \quad \Longleftrightarrow \quad | z | ^ {2} - \mathrm{i} z + \mathrm{i} \bar {z} + 1 = | z | ^ {2} + \mathrm{i} z - \mathrm{i} \bar {z} + 1 \quad \Longleftrightarrow \quad \mathrm{i} \bar {z} - \mathrm{i} z = 0
$$

$\Longleftrightarrow$ 2Re(i $\bar{z}$ )=0 $\Longleftrightarrow$ 2y=0⇒y=0.知点z的范围是实轴(见下图(e));

$$
\left| z + 3 \right| + \left| z + 1 \right| = 4 \quad \Longleftrightarrow \quad \left| z + 3 \right| ^ {2} = (4 - \left| z + 1 \right|) ^ {2} \quad \Longleftrightarrow \quad x - 2
$$

$$
= - 2 | z + 1 | \quad \Longleftrightarrow \quad (x - 2) ^ {2} = 4 | z + 1 | ^ {2} \quad \Longleftrightarrow \quad 3 x ^ {2} + 1 2 x + 4 y ^ {2} = 0 \quad \Longleftrightarrow
$$

$\frac{(x + 2)^2}{4} + \frac{y^2}{3} = 1$ ，即点 $z$ 的范围是以 $(-3,0)$ 和 $(-1,0)$ 为焦点，长半轴为 2，短半轴为 $\sqrt{3}$ 的一椭圆（见下图(f)）；

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/399a5841552eac84f7689cf1b048edbdee73bcc3dbf6e3cbc6bf9ef0552a062c.jpg)



(e)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/39bf4c5a80bb877f0e1e623b3857c262235e9a20b3722643a6efd74d21c89491.jpg)



(t)


(7) $\left|\frac{1}{z}\right|<3\iff|z|>\frac{1}{3}$ ，即点z的范围是以原点为心， $\frac{1}{3}$ 为半径的圆的外部(见下图(g));

(8) $\left|\frac{z-3}{z-2}\right|\geqslant1\iff|z-3|^{2}\geqslant|z-2|^{2}\iff(z-3)(\bar{z}-3)\geqslant(z-2)(\bar{z}-2)\iff|z|^{2}-3z-3\bar{z}+9\geqslant|z|^{2}-2z-2\bar{z}+4\iff z+\bar{z}\leqslant5\iff x\leqslant\frac{5}{2}$ .即点z的范围是直线 $x=\frac{5}{2}$ 及以 $x=\frac{5}{2}$ 为边界的左半平面(见下图(h));

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/bb0d6a4bb73f18434040ec244431b51f1848029b13e2864d1ee6f2cfacb96502.jpg)



(g)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/fe6b299589d6de306dea1403deb3b66d67b3552244dc5b16a3cbcccacf5f5610.jpg)



(h)


(9) 两条以原点为出发点的射线 $\arg z = \pm \frac{\pi}{3}$ 为边界所夹区域, 不含边界 (见下图(i));

(10) 是以 i 为起点的射线 $y = x + 1, x > 0$ (见下图(j)).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/5b78b24b4f069192ef64adb87a7976e8770a77d8add6b93e0efd84bd2a5a61d7.jpg)



(i)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/d62c1e5f4825ce3e661c700927039671ada042d884ac043ca1317044d9107e11.jpg)



(j)


14. 描出下列不等式所确定的区域, 并指出是有界的还是无界的、闭的还是开的、单连的还是多连的.

(1) $\operatorname{Im} z > 0$ ; 

(2) $|z - 1| > 4;$ 

(3) 0 < Rez < 1; 

(4) $1 < |z - 3\mathrm{i}| < 2;$ 

(5) $|z - 1| < |z + 3|$ ; 

(6) $1 < \arg z < 1 + \pi$ ; 

(7) $|z-1|<4|z+1|$ ; 

(8) $\frac{1}{2} \leqslant \left|z - \frac{1}{2}\right| \leqslant \frac{3}{2}$ ; 

(9) $|z| + \operatorname{Re} z < 1$ ; 

(10) $z\bar{z}+(6+i)z+(6-i)\bar{z}\leqslant4.$ 

解 (1) $\operatorname{Im} z > 0$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/f35a608a9cd504b2efeea0ccf6631f5a0779aa52962b7198fc84b0a84c7df16f.jpg)


不包含实轴的上半平面，是无界的、开的单连通区域.

(2) $|z-1|>4.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/f00e281711b6b6bffb78a0f94f7d9bcdd8afcad3d86380f27cbdd59f16e7b7d2.jpg)


圆 $(x-1)^{2}+y^{2}=16$ 的外部(不包括圆周)，是无界的、开的多连通区域.

(3) 0 < Rez < 1. 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/44053b62e82b680bbdee952d58ce1e530a549e86878703e0ce98cba19a148598.jpg)


由直线 $x = 0$ 与 $x = 1$ 所围成的带形区域，不包括两直线在内，是无界的、开的单连通区域.

(4) $1 < |z - 3\mathrm{i}| < 2.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/8295346cde7fab2ec71ae22c2199dff0b9d7e695bbcb79c3b800143994fbc915.jpg)


以 3i 为中心, 1 与 2 分别为内、外半径的圆环域, 不包括圆周, 是有界的、开的多连通区域.

(5) $|z - 1| < |z + 3| \iff x > -1.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/1b23752598bcc7b8c7cd98d9256cbe80c724a0cfa3e87d0e940985b806bc731b.jpg)


直线 $x = -1$ 右边的平面区域, 不包括直线在内, 是无界的、开的单连通的区域.

(6) $1 < \arg z < 1 + \pi$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/c3a8d91d42da5cb1cfd63c0509626206f66b741a21297bf501d96407cb01940d.jpg)


由射线 $\theta = 1$ 及 $\theta = 1 + \pi$ 构成的角形域，不包括两射线在内，即为一半平面，是无界的、开的单连通区域.

(7) $|z - 1| < 4 |z + 1| \quad \Longleftrightarrow \quad \left(x + \frac{17}{15}\right)^2 + y^2 = \left(\frac{8}{15}\right)^2.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/efc3cb5f94dc815ff92251bb7bba7d7cad384b0b176a2b0cf162edf11ac6a433.jpg)


中心在点 $z = -\frac{17}{15}$ , 半径为 $\frac{8}{15}$ 的圆周的外部区域 (不包括圆周本身在内), 是无界的、开的多连通区域.

(8) $\frac{1}{2} \leqslant \left|z - \frac{1}{2}\right| \leqslant \frac{3}{2}$ . 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/8bde5407acaaaf013e37e8f01e7178d09310493b80a3ff8ffaf2c9b8cfdf8ec0.jpg)


是以点 $z = \frac{1}{2}$ 为中心， $\frac{1}{2}$ 与 $\frac{3}{2}$ 分别为内、外半径的圆环所围的区域，包括边界在内，是有界的、闭的多连通区域.

(9) $|z| + \text{Re} z < 1 \iff y^2 < 1 - 2x.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/b847232d212b6821316347e98ce4f2b44dfe8f6302135227b37ad33c4faf1104.jpg)


是以抛物线 $y^{2} = 1 - 2x$ 为边界的左方区域(不含边界)，是无界的、开的单连通区域.

(10) $z\bar{z} + (6 + \mathrm{i})z + (6 - \mathrm{i})\bar{z}\leqslant 4\quad \Longleftrightarrow \quad (x + 6)^2 +y^2\leqslant 40.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/023b20bd1519a14489f70455ef6b783d8742c6bd3dc98ec78f1a0b41f89cec25.jpg)


是圆 $(x + 6)^2 + y^2 = 40$ 及其内部区域，是有界的、闭的单连通区域.

15. 证明: $z$ 平面上的直线方程可以写成

## $a\bar{z}+\bar{a}z=C$ (a是非零复常数,C是实常数)

证 设直角坐标系的平面方程为 $Ax + By = C$ ，将 $x = \operatorname{Re} z = \frac{1}{2}(z + \bar{z})$ ， $y = \operatorname{Im} z = \frac{1}{2\mathrm{i}}(z - \bar{z})$ 代入，得

$$
\frac {1}{2} (A - \mathrm{i} B) z + \frac {1}{2} (A + \mathrm{i} B) \bar {z} = C
$$

令 $a = \frac{1}{2} (A + \mathrm{i}B)$ ，则 $\bar{a} = \frac{1}{2} (A - \mathrm{i}B)$ ，上式即为 $a\bar{z} +\bar{a} z = C$ 

16. 求下列方程 $(t$ 是实参数)给出的曲线.
(1) $z = (1 + \mathrm{i})t$ ; (2) $z = a\cos t + \mathrm{i}b\sin t$ ;
(3) $z = t + \frac{\mathrm{i}}{t}$ ; (4) $z = t^2 + \frac{\mathrm{i}}{t^2}$ .

解 (1) $z = x + \mathrm{i}y = (1 + \mathrm{i})t$ $\Longleftrightarrow \left\{ \begin{array}{l}x = t\\ y = t \end{array} \right., - \infty <  t <   \infty .$ 即直线 $y = x$ 

(2) $z = x + \mathrm{i}y = a\cos t + \mathrm{i}b\sin t \iff \left\{ \begin{array}{l}x = a\cos t\\ y = b\sin t \end{array} \right.,0\leqslant t\leqslant 2\pi ,$ 即为椭圆 $\frac{x^2}{a^2} +$ $\frac{y^2}{b^2} = 1.$ 

(3) $z = x + \mathrm{i}y = t + \frac{\mathrm{i}}{t}$ $\Longleftrightarrow \left\{ \begin{array}{l}x = t\\ y = \frac{1}{t} \end{array} \right.$ 即为双曲线 $xy = 1$ 

(4) $z = x + \mathrm{i}y = t^2 +\frac{\mathrm{i}}{t^2}\quad \Longleftrightarrow \quad \left\{ \begin{array}{l}x = t^{2}\\ y = \frac{1}{t^{2}} \end{array} \right.$ 即为双曲线 $xy = 1$ 中位于第一象限

中的一支.

17. 试求：
(1) $\lim_{z\to1+i}\frac{\bar{z}}{z}$ ; (2) $\lim_{z\to1}\frac{z\bar{z}+2z-\bar{z}-2}{z^{2}-1}$ .

解 (1) $\lim_{z\to 1 + i}\frac{\bar{z}}{z} = \frac{1 - \mathrm{i}}{1 + \mathrm{i}} = \frac{1}{2} (1 - \mathrm{i})^2 = \frac{-2\mathrm{i}}{2} = -\mathrm{i}.$ 

(2) 由于 $\frac{z\bar{z} + 2z - \bar{z} - 2}{z^2 - 1} = \frac{(\bar{z} + 2)(z - 1)}{(z + 1)(z - 1)} = \frac{\bar{z} + 2}{z + 1}$ , 从而 $\lim_{z \to 1} \frac{z\bar{z} + 2z - \bar{z} - 2}{z^2 - 1} = \lim_{z \to 1} \frac{\bar{z} + 2}{z + 1} = \frac{3}{2}$ 

18. 试证 $\lim_{z\to 0}\frac{\mathrm{Re}z}{z}$ 不存在.

证 设 $z = x + \mathrm{i}y$ ，则 $\frac{\operatorname{Re}z}{z} = \frac{x}{x + \mathrm{i}y}$ ，于是

$$
\lim_{\substack{z\to 0\\ y = kx}}\frac{\operatorname{Re}z}{z} = \lim_{\substack{x\to 0\\ y = kx}}\frac{x}{x + \mathrm{i}kx} = \frac{1}{1 + \mathrm{i}k}
$$

显然， $k$ 取不同值时，值 $\frac{1}{1 + \mathrm{i}k}$ 也不同，故极限 $\lim_{z\to 0}\frac{\mathrm{Re}z}{z}$ 不存在.

19. 试证 $\arg z(-\pi < \arg z \leqslant \pi)$ 在负实轴上(包括原点)不连续, 除此而外在 $z$ 平面上处处连续.

证 设 $f(z) = \arg z$ ，因为 $f(0)$ 无定义，所以 $f(z)$ 在原点 $z = 0$ 处不连续.

当 $z_0$ 为负实轴上的点时，即 $z_0 = x_0(x_0 < 0)$ 时，有

$$
\lim _ {z \rightarrow z _ {0}} \arg z = \left\{\begin{array}{l}\lim _ {x \rightarrow x _ {0}} \left(\arctan \frac {y}{x} + \pi\right)\\y \rightarrow 0 ^ {+}\\\lim _ {x \rightarrow x _ {0}} \left(\arctan \frac {y}{x} - \pi\right)\end{array}= \left\{\begin{array}{l}\pi\\- \pi\end{array}\right.\right.
$$

所以 $\lim_{z\to z_0}\arg z$ 不存在，即 $\arg z$ 在负实轴上不连续.而 $\arg z$ 在 $z$ 平面上的其他点处的连续性显然.

20. 设函数 $f(z)$ 在点 $z_0$ 处连续，且 $f(z_0) \neq 0$ ，证明存在 $z_0$ 的邻域使 $f(z) \neq 0$ .

证 因为 $\lim_{z\to z_0}f(z) = f(z_0)$ ，且 $f(z_0)\neq 0$ 可取 $\varepsilon = \frac{|f(z_0)|}{2} >0$ ，则 $\exists \delta >0$ ，当 $|z - z_0| <   \delta$ 时，有

$$
\left| f (z) - f \left(z _ {0}\right) \right| <   \varepsilon = \frac {\left| f \left(z _ {0}\right) \right|}{2}
$$

从而 $|f(z_0)| - \frac{|f(z_0)|}{2} < |f(z)|$ . 即 $|f(z)| > \frac{|f(z_0)|}{2} > 0$ , 即点 $z \in U(z_0, \delta)$ 时, 则 $f(z) \neq 0$ .

21. 如果 $f(z)$ 在点 $z_0$ 处连续，证明 $\overline{f(z)}$ , $|f(z)|$ 也在点 $z_0$ 处连续.

证 设 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，由 $f(z)$ 在点 $z_0 = x_0 + \mathrm{i}y_0$ 处连续，知 $u(x, y), v(x, y)$ 在点 $(x_0, y_0)$ 处连续，从而 $u(x, y), -v(x, y)$ 在点 $(x_0, y_0)$ 处连续。于是函数 $\overline{f(z)} = u(x, y) - \mathrm{i}v(x, y)$ 在点 $z_0 = x_0 + \mathrm{i}y_0$ 处连续。

又 $|f(z)| = \sqrt{u^2(x,y) + v^2(x,y)}$ ，根据幂函数及复合函数的连续性，知 $|f(z)|$ 在点 $z_0$ 处是连续的.

## B 类

1. 试证: 复数 $z_{1}, z_{2}, z_{3}, z_{4}$ 在同一圆周上或同一直线上的条件是

$$
\operatorname{Im} \left(\frac {z _ {1} - z _ {4}}{z _ {1} - z _ {2}} \cdot \frac {z _ {3} - z _ {2}}{z _ {3} - z _ {4}}\right) = 0
$$

证 设 $z_{1}, z_{2}, z_{3}, z_{4}$ 四点共圆或共线，由下图可知，若记

$$
\arg \frac {z _ {1} - z _ {4}}{z _ {1} - z _ {2}} = \theta
$$

则 $\arg \frac{z_3 - z_4}{z_3 - z_2} = \Pi -\theta$ ，于是

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/9d265cfaadbfb00248cbed91b49867cbdad13103d16879a7f1b42f1e8395cc0b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/839ed78ee808af70c49802172bb12f1965884ee0b052697873564c4003de59e9.jpg)


$$
\arg \left(\frac {z _ {1} - z _ {4}}{z _ {1} - z _ {2}} \cdot \frac {z _ {3} - z _ {2}}{z _ {3} - z _ {4}}\right) = \arg \left(\frac {z _ {1} - z _ {4}}{z _ {1} - z _ {2}} \cdot \frac {z _ {3} - z _ {4}}{z _ {3} - z _ {2}}\right) = \Pi
$$

即 $\frac{z_1 - z_4}{z_1 - z_2} \cdot \frac{z_3 - z_2}{z_3 - z_4} =$ 实常数，从而 $\operatorname{Im}\left(\frac{z_1 - z_4}{z_1 - z_2} \cdot \frac{z_3 - z_2}{z_3 - z_4}\right) = 0.$ 

2. 如果复数 $z_{1}, z_{2}, z_{3}$ 满足等式

$$
\frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}} = \frac {z _ {1} - z _ {3}}{z _ {2} - z _ {3}}
$$

证明 $|z_2 - z_1| = |z_3 - z_1| = |z_2 - z_3|$ ，并说明这些等式的几何意义.

证 由等式得

$$
\arg \left(z _ {2} - z _ {1}\right) - \arg \left(z _ {3} - z _ {1}\right) = \arg \left(z _ {1} - z _ {3}\right) - \arg \left(z _ {2} - z _ {3}\right)
$$

即 $\angle z_{2}z_{1}z_{3} = \angle z_{1}z_{3}z_{2}$ 又因为

$$
\frac {z _ {2} - z _ {1}}{z _ {3} - z _ {1}} = \frac {(z _ {2} - z _ {1}) + (z _ {1} - z _ {3})}{(z _ {3} - z _ {1}) + (z _ {2} - z _ {3})} = \frac {z _ {2} - z _ {3}}{z _ {2} - z _ {1}}
$$

又可得 $\angle z_{2}z_{1}z_{3} = \angle z_{3}z_{2}z_{1}$ 所以知 $\triangle z_{1}z_{2}z_{3}$ 是正三角形.从而

$$
\left| z _ {2} - z _ {1} \right| = \left| z _ {3} - z _ {1} \right| = \left| z _ {2} - z _ {3} \right|
$$

3. 设 $z_{1}, z_{2}, z_{3}$ 三点适合条件: $z_{1} + z_{2} + z_{3} = 0$ , $|z_{1}| = |z_{2}| = |z_{3}| = 1$ . 证明 $z_{1}, z_{2}, z_{3}$ 是内接于单位圆 $|z| = 1$ 的一个正三角形的顶点.

证 由于 $|z_1| = |z_2| = |z_3| = 1$ ，知 $\triangle z_1z_2z_3$ 的三个顶点均在单位圆上。因为

$$
\begin{array}{r l} 1 & = \left| z _ {3} \right| ^ {3} = z _ {3} \bar {z} _ {3} \\ & = \left[ - (z _ {1} + z _ {2}) \right] \left[ - (\bar {z} _ {1} + \bar {z} _ {2}) \right] = z _ {1} \bar {z} _ {1} + z _ {2} \bar {z} _ {2} + z _ {1} \bar {z} _ {2} + \bar {z} _ {1} z _ {2} \\ & = 2 + z _ {1} \bar {z} _ {2} + \bar {z} _ {1} z _ {2} \end{array}
$$

所以 $z_{1}\bar{z}_{2} + \bar{z}_{1}z_{2} = -1.$ 又

$$
\begin{array}{r l} \left| z _ {1} - z _ {2} \right| ^ {2} & = (z _ {1} - z _ {2}) (\bar {z} _ {1} - \bar {z} _ {2}) = z _ {1} \bar {z} _ {1} + z _ {2} \bar {z} _ {2} - (z _ {1} \bar {z} _ {2} + z _ {2} \bar {z} _ {1}) \\ & = 2 - (z _ {1} \bar {z} _ {2} + \bar {z} _ {1} z _ {2}) = 3 \end{array}
$$

故 $\left|z_{1}-z_{2}\right|=\sqrt{3}$ ，同理 $\left|z_{1}-z_{3}\right|=\left|z_{2}-z_{3}\right|=\sqrt{3}$ 。知 $\triangle z_{1}z_{2}z_{3}$ 是内接于单位圆 $|z|=1$ 的一个正三角形。

4. 设 $z = x + \mathrm{i}y$ ，试证

$$
\frac {| x | + | y |}{\sqrt {2}} \leqslant | z | \leqslant | x | + | y |
$$

证 由于 $|z| = \sqrt{x^2 + y^2} \leqslant \sqrt{|x|^2 + |y|^2 + 2|x||y| = |x| + |y|$ 及

$$
| z | = \sqrt {x ^ {2} + y ^ {2}} = \sqrt {\frac {2 (x ^ {2} + y ^ {2})}{2}} \geqslant \sqrt {\frac {x ^ {2} + y ^ {2} + 2 | x | | y |}{2}} = \frac {| x | + | y |}{\sqrt {2}}
$$

有

$$
\frac {| x | + | y |}{\sqrt {2}} \leqslant | z | \leqslant | x | + | y |
$$

5. 如果 $z = \mathrm{e}^{\mathrm{i}t}$ , 试证明:

$$
z ^ {n} + \frac {1}{z ^ {n}} = 2 \cos n t; (2) z ^ {n} - \frac {1}{z ^ {n}} = 2 \mathrm{isin} n t.
$$

证 (1) $z^n + \frac{1}{z^n} = \mathrm{e}^{\mathrm{i}nt} + \mathrm{e}^{-\mathrm{i}nt} = \mathrm{e}^{\mathrm{i}nt} + \overline{\mathrm{e}^{\mathrm{i}nt}} = 2\cos nt.$ 

(2) $z^n - \frac{1}{z^n} = \mathrm{e}^{\mathrm{i}nt} - \mathrm{e}^{-\mathrm{i}nt} = \mathrm{e}^{\mathrm{i}nt} - \overline{\mathrm{e}^{\mathrm{i}nt}} = 2\mathrm{i}\sin nt.$ 

6. (1) 求方程 $z^3 + 8 = 0$ 的所有根. (2) 求微分方程 $y'' + 8y = 0$ 的一般解.

解 (1)

$$
\begin{array}{r l} z & = (- 8) ^ {\frac {1}{3}} = \mathrm{e} ^ {\frac {1}{3} \mathrm{Ln} (- 8)} = \mathrm{e} ^ {\frac {1}{3} [ \ln | - 8 | + \mathrm{iarg} (- 8) + \mathrm{i} 2 k \pi ]} \\ & = \mathrm{e} ^ {\ln 2 + \mathrm{i} \pi (1 + 2 k) / 3} = 2 \mathrm{e} ^ {\mathrm{i} \frac {\pi}{3} (1 + 2 k)} \end{array}
$$

$k = 0,1,2.$ 即原方程有如下三个解：

$$
1 + \mathrm{i} \sqrt {3}, - 2, 1 - \mathrm{i} \sqrt {3}
$$

(2) 原方程的特征方程 $\lambda^3 + 8 = 0$ 有根 $\lambda_1 = 1 + \mathrm{i}\sqrt{3}, \lambda_2 = -2, \lambda_3 = 1 - \mathrm{i}\sqrt{3}$ , 故其一般行为

$$
y = C _ {1} \mathrm{e} ^ {- 2 x} + \mathrm{e} ^ {x} \left(C _ {2} \cos \sqrt {3} x + C _ {3} \sin \sqrt {3} x\right)
$$

7. 函数 $w = \frac{1}{z}$ 将 $z$ 平面上的下列曲线变成 $w$ 平面上的什么曲线 ( $z = x + iy$ , $w = u + iv$ )?

(1) $x^{2} + y^{2} = 6$ ; (2) $y = x$ ; (3) $y = 1$ ; (4) $(x - 1)^{2} + y^{2} = 1$ . 

解 $w = \frac{1}{z} = \frac{1}{x + \mathrm{i}y} = \frac{x}{x^2 + y^2} -\mathrm{i}\frac{y}{x^2 + y^2},u = \frac{x}{x^2 + y^2},v = \frac{-y}{x^2 + y^2}.$ 可得：

(1) $u^{2}+v^{2}=\frac{x^{2}+y^{2}}{(x^{2}+y^{2})^{2}}=\frac{1}{x^{2}+y^{2}}=\frac{1}{6}$ ，是w平面上一圆周；

(2) $u = \frac{x}{x^2 + y^2} = \frac{y}{x^2 + y^2} = -\frac{-y}{x^2 + y^2} = -v$ ，是 $w$ 平面上一直线；

(3) 由 $y = 1$ ，知 $u = \frac{x}{1 + x^2}$ ， $v = \frac{-1}{1 + x^2}$ ，从而

$$
u ^ {2} + v ^ {2} = \frac {1}{1 + x ^ {2}} = - \frac {- 1}{1 + x ^ {2}} = - v
$$

即 $u^2 + \left(v + \frac{1}{2}\right)^2 = \left(\frac{1}{2}\right)^2$ 是 $w$ 平面上的一圆周；

(4) $(x - 1)^2 + y^2 = 1 \iff x^2 + y^2 = 2x \iff \frac{x}{x^2 + y^2} = \frac{1}{2}$ , 于是 $u = \frac{1}{2}$ , 是 $w$ 平面上一平行于 $v$ 轴的直线.

8. 设有函数 $w = z^2$ ，试问它把 $z$ 平面上的下列曲线分别变成 $w$ 平面上的何种曲线？

(1) 以原点为心,2为半径,在第一象限里的圆弧;

(2) 倾角 $\theta=\frac{\pi}{3}$ 的直线（可以看成两条射线 $\arg z=\frac{\pi}{3}$ 及 $\arg z=\pi+\frac{\pi}{3}$ ）；

(3) 双曲线 $x^{2}-y^{2}=4$ .

解 (1) 设 $w = \rho \mathrm{e}^{\mathrm{i}\varphi}, z = r \mathrm{e}^{\mathrm{i}\theta}$ . 则 $\rho \mathrm{e}^{\mathrm{i}\varphi} = z^2 = r^2 \mathrm{e}^{\mathrm{i}2\theta}$ , 从而 $\rho = r^2, \varphi = 2\theta$ . 所以, 圆弧 $r = 2, 0 \leqslant \theta \leqslant \frac{\pi}{2}$ 变为 $w$ 平面上的一条圆弧: $\rho = 2^2 = 4, 0 \leqslant \varphi \leqslant \pi$ .

(2) 射线 $\arg z = \frac{\pi}{3}$ 变为射线 $\arg w = \varphi = 2 \cdot \frac{\pi}{3} = \frac{2\pi}{3}$ . 射线 $\arg z = \frac{\pi}{3} + \pi$ 变为射线 $\arg w = \varphi = 2\left(\frac{\pi}{3} + \pi\right) = \frac{2\pi}{3} + 2\pi$ . 可知这两条射线是重合的. 所以映射 $w = z^2$ 将直线变为射线 $\arg w = \frac{2\pi}{3}$ .

(3) $w = u + \mathrm{i}v = (x + \mathrm{i}y)^2 = x^2 - y^2 + \mathrm{i}2xy, u = x^2 - y^2, v = 2xy.$ 从而 $u = x^2 - y^2 = 4$ ，是一条平行与虚轴的直线.

9. 已知映射 $w = z^3$ ，求：

(1) 点 $z_{1} = \mathrm{i}, z_{2} = 1 + \mathrm{i}, z_{3} = \sqrt{3} + \mathrm{i}$ 在 $w$ 平面上的像；

(2) 区域 $0 < \arg z < \frac{\pi}{3}$ 在 $w$ 平面上的像.

解 设 $z = r\mathrm{e}^{i\theta}$ , 则 $w = z^3 = r^3\mathrm{e}^{i3\theta}$ . 于是

(1) 

$$
\begin{array}{l} z _ {1} = \mathrm{i} = \mathrm{e} ^ {\mathrm{i} \frac {\pi}{2}}, z _ {2} = 1 + \mathrm{i} = \sqrt {2} \left(\cos \frac {\pi}{4} + \mathrm{i} \sin \frac {\pi}{4}\right) = \sqrt {2} \mathrm{e} ^ {\mathrm{i} \frac {\pi}{4}} \\ z _ {3} = \sqrt {3} + \mathrm{i} = 2 \left(\frac {\sqrt {3}}{2} + \mathrm{i} \frac {1}{2}\right) = 2 \left(\cos \frac {\pi}{6} + \mathrm{i} \sin \frac {\pi}{6}\right) = 2 \mathrm{e} ^ {\mathrm{i} \frac {\pi}{6}} \end{array}
$$

经映射后在 $w$ 平面上的像分别是 $w_{1} = \mathrm{e}^{\mathrm{i}3\pi /2} = -\mathrm{i}, w_{2} = 2^{\frac{3}{2}}\mathrm{e}^{\mathrm{i}\frac{3\pi}{4}} = 2\sqrt{2}\left(-\frac{1}{\sqrt{2}} +\mathrm{i}\frac{1}{\sqrt{2}}\right) = -2 + \mathrm{i}2,w_{3} = 2^{3}\mathrm{e}^{\mathrm{i}\frac{\pi}{2}} = 8\mathrm{i}.$ 

(2) 因为以原点为顶点的角形域的顶角张大三倍, 所以为 $0 < \arg w < \pi$ .

10. $|a| < 1, b$ 为复平面上的点，证明：

$$
\left| \frac {a - b}{1 - \bar {a} b} \right| \left\{ \begin{array}{l} = 1, | b | = 1 \\ <   1, | b | <   1 \\ > 1, | b | > 1 \end{array} \right.
$$

证 当 $|b| = 1$ 时，有

$$
\left| \frac {a - b}{1 - \bar {a} b} \right| = \frac {| a - b |}{| \bar {b} | | 1 - \bar {a} b |} = \frac {| a - b |}{| \bar {b} - \bar {a} b b |} = \frac {| a - b |}{| \bar {b} - \bar {a} |} = 1
$$

当 $|b|<1$ 时,因为

$$
\left| a - b \right| ^ {2} = (a - b) (\bar {a} - \bar {b}) = \left| a \right| ^ {2} + \left| b \right| ^ {2} - (a \bar {b} + \bar {a} b)
$$

$$
\left| 1 - \bar {a} b \right| ^ {2} = (1 - \bar {a} b) (1 - a \bar {b}) = 1 + | a | ^ {2} | b | ^ {2} - (\bar {a} b + a \bar {b})
$$

又 $(1 - |a|^2)|b|^2 < 1 - |a|^2$ ，即

$$
\left| a \right| ^ {2} + \left| b \right| ^ {2} <   1 + \left| a \right| ^ {2} \left| b \right| ^ {2}
$$

从而

$$
\left| \frac {a - b}{1 - \bar {a} b} \right| <   1
$$

当 $|b| > 1$ 时， $(1 - |a|^2)|b|^2 > 1 - |a|^2$ ，即 $|a|^2 + |b|^2 > 1 + |a|^2 |b|^2$ ，从而

$$
\left| \frac {a - b}{1 - \bar {a} b} \right| > 1
$$

11. 设 $a, b, c$ 为常数，且 $c$ 为实数，求证方程

$$
(a \bar {z} + \bar {a} z) ^ {2} = 2 (b \bar {z} + \bar {b} z) + c
$$

是表示一般的抛物线.

解 记 $a = a_{x} + \mathrm{i}a_{y}, b = b_{x} + \mathrm{i}b_{y}, z = x + \mathrm{i}y$ ，则

$$
\begin{array}{r l} (a \bar {z} + \bar {a} z) ^ {2} = 2 (b \bar {z} + \bar {b} z) + c & \Longleftrightarrow 4 (a _ {x} x - a _ {y} y) ^ {2} = 4 (b _ {x} x - b _ {y} z) + c \\ & \Longleftrightarrow a _ {x} ^ {2} x ^ {2} - 2 a _ {x} a _ {y} x y + a _ {y} ^ {2} y ^ {2} - b _ {x} x + b _ {y} y - \frac {c}{4} = 0 \end{array}
$$

由于二次曲线的判别式 $ab - h^2 = (a_x^2)(a_y^2) - (-a_x a_y)^2 = 0$ ，知 $(a\bar{z} + \bar{a} z)^2 = 2(b\bar{z} + \bar{b} z) + c$ 表示一般的抛物线.

12. 设

$$
f (z) = \left\{ \begin{array}{c c} \frac {x y ^ {3}}{x ^ {2} + y ^ {6}}, & z \neq 0 \\ 0, & z = 0 \end{array} \right.
$$

求证 $f(z)$ 在原点处不连续.

证 由于

$$
\lim_{\substack{z\to 0\\ y = x}}f(z) = \lim_{x\to 0}\frac{x^{4}}{x^{2} + x^{6}} = \lim_{x\to 0}\frac{x^{2}}{1 + x^{4}} = 0\\ \lim_{\substack{z\to 0\\ x = y^{3}}}f(z) = \lim_{y\to 0}\frac{y^{6}}{y^{6} + y^{6}} = \frac{1}{2}
$$

可知极限 $\lim_{z\to 0}f(z)$ 不存在，故 $f(z)$ 在原点处不连续.

## 第二章 解析函数

函数解析性是复变函数理论最基本、最重要的概念之一，而解析函数则是复变函数研究的主要对象。对于初学者而言，正确理解解析函数的概念、掌握函数解析的判别方法是十分重要的。

## 一、内容提要

## § 2.1 解析函数的概念

## 1. 复变函数的导数

设函数 $w = f(z)$ 在区域 $D$ 内有定义， $z_0 \in D, z_0 + \Delta z \in D$ . 若极限

$$
\lim _ {\Delta z \rightarrow 0} \frac {f (z _ {0} + \Delta z) - f (z _ {0})}{\Delta z}
$$

存在,称函数 $w=f(z)$ 在点 $z_{0}$ 处可导,称此极限值为函数 $w=f(z)$ 在点 $z_{0}$ 处的导数,记作

$$
f ^ {\prime} \left(z _ {0}\right), \quad \left. \frac {\mathrm{d} w}{\mathrm{d} z} \right| _ {z = z _ {0}}, \quad \left. \frac {\mathrm{d} f}{\mathrm{d} z} \right| _ {z = z _ {0}}
$$

用“ $\varepsilon-\delta$ ”语言可对上述定义刻画如下：

$\forall \varepsilon > 0, \exists \delta > 0$ ，当 $z_0 + \Delta z \in U(z_0, \delta) \cap D$ 时，有

$$
\left| \frac {f (z _ {0} + \Delta z) - f (z _ {0})}{\Delta z} - f ^ {\prime} (z _ {0}) \right| <   \varepsilon
$$

成立, 称函数 $w = f(z)$ 在点 $z_0$ 处可导, 常数 $f'(z_0)$ 为函数 $w = f(z)$ 在点 $z_0$ 处的导数.

若函数 $w = f(z)$ 在区域 $D$ 内每一点皆可导，称 $f(z)$ 在 $D$ 内是可导的.

## 2. 复变函数的求导法则

$$
\begin{array}{c} {\left[ f (z) \pm g (z) \right] ^ {\prime} = f ^ {\prime} (z) \pm g ^ {\prime} (z)} \\ {\left[ f (z) \cdot g (z) \right] ^ {\prime} = f ^ {\prime} (z) g (z) + f (z) g ^ {\prime} (z)} \\ {\left[ \frac {f (z)}{g (z)} \right] ^ {\prime} = \frac {f ^ {\prime} (z) g (z) - f (z) g ^ {\prime} (z)}{\left[ g (z) \right] ^ {2}}, (g (z) \neq 0)} \\ {\left\{f [ g (z) ] \right\} ^ {\prime} = f ^ {\prime} [ g (z) ] g ^ {\prime} (z)} \end{array}
$$

## 3. 复变函数的解析性

若函数 $w = f(z)$ 在点 $z_0$ 的某个邻域 $U(z_0)$ 内处处可导，则称 $f(z)$ 在点 $z_0$ 处解析. 若函数 $w = f(z)$ 在区域 $D$ 内每一点处皆解析，称 $f(z)$ 在 $D$ 内是解析的，也称 $f(z)$ 是区域 $D$ 内的一个解析(全纯、正则)函数.

函数 $w = f(z)$ 在区域 $D$ 内解析等价于 $f(z)$ 在 $D$ 内可导.

若函数 $w = f(z)$ 在点 $z_0$ 处不解析，且在点 $z_0$ 的任一邻域 $U(z_0)$ 内均有 $f(z)$ 的解析的点，则称点 $z_0$ 为 $f(z)$ 的一个奇点.

若两个函数均在区域 $D$ 内解析, 则它们的和、差、积、商 (除去分母为零的点) 仍在 $D$ 内解析. 若函数 $w = f(u)$ 在 $u$ 平面上的区域 $G$ 内解析, 函数 $u = g(z)$ 在 $z$ 平面上的区域 $D$ 内解析, 且对于 $\forall z \in D$ , 有 $u = g(z) \in G$ , 则复合函数 $w = f(g(z))$ 在 $D$ 内解析.

## § 2.2 函数解析的充要条件

## 1. 函数解析性的判定

函数 $f(z) = u(x,y) + \mathrm{i}v(x,y)$ 在区域 $D$ 内解析的充要条件是：二元函数 $u(x,y),v(x,y)$ 在 $D$ 内任一点 $(x,y)(z = x + \mathrm{i}y\in D)$ 处可微，而且满足柯西-黎曼(Cauchy-Riemann)方程

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

## 2. 函数解析的一个充分条件

若函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 的实、虚部 $u(x, y), v(x, y)$ 在区域 $D$ 内的每一点处具有一阶连续的偏导数，而且满足柯西-黎曼方程，则 $f(z)$ 在区域 $D$ 内解析.

## 3. 函数解析的一个必要条件

若函数 $w = u(x,y) + \mathrm{i}v(x,y)$ 是解析函数，则

$$
\frac {\partial w}{\partial \bar {z}} = 0
$$

即 $w$ 一定可单独用 $z$ 表示为 $f(z)$ .

## 4. 复变函数的导数形式

若函数 $f(z) = u(x,y) + \mathrm{i}v(x,y)$ 可导，则其导数

$$
f ^ {\prime} (z) = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} - \mathrm{i} \frac {\partial u}{\partial y} = \frac {\partial u}{\partial x} - \mathrm{i} \frac {\partial u}{\partial y}
$$

## § 2.3 解析函数与调和函数

## 1. 调和函数

实二元函数 $u = u(x, y)$ 在区域 $D$ 内有二阶连续偏导数，且满足拉普拉斯(Laplace)方程

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0
$$

则称函数 $u = u(x,y)$ 为区域 $D$ 内的调和函数.

## 2. 解析函数与调和函数的关系

任何在区域 D 内解析的函数, 其实部和虚部均为 D 内的调和函数.

## 3. 共轭调和函数

若函数 $f(z) = u(x,y) + \mathrm{i}v(x,y)$ 在区域 $D$ 内解析，则称 $f(z)$ 的虚部 $v(x,y)$ 为其实部 $u(x,y)$ 的共轭调和函数.

## § 2.4 初等函数

## 1. 指数函数

$$
\mathrm{e} ^ {z} = \exp z = \mathrm{e} ^ {x} (\cos y + \mathrm{i} \sin y)
$$

指数函数 $\mathbf{e}^z$ 具有以下性质：

$$
\left| \mathrm{e} ^ {z} \right| = \left| \exp z \right| = e ^ {x};
$$

$$
\operatorname{Arg} \left\{\mathrm{e} ^ {z} \right\} = \operatorname{Arg} (\exp z) = y + 2 k \pi , k = 0, \pm 1, \pm 2, \dots
$$

$e^{z_{1}+z_{2}}=e^{z_{1}}\cdot e^{z_{2}}$ （即指数函数 $e^{z}$ 满足加法定理）；

$e^{z+2k\pi i}=e^{z}$ （即指数函数 $e^{z}$ 以 $T=2k\pi i$ 为周期）；

当 z = x 时， $e^{z} = e^{x}$ ，即指数函数 $w = e^{z}$ 是实变函数 $y = e^{x}$ 的推广；

指数函数 $e^{z}$ 在 z 平面内处处解析，且 $(e^{z})' = e^{z}$ .

## 2. 对数函数

$\mathrm{Ln}z=\ln\left|z\right|+\mathrm{iArg}z=\ln z+\mathrm{i}2k\pi,k=0,\pm1,\pm2,\cdots.$ 它是指数函数的反函数，是多值函数.

$\mathrm{Ln}z$ 的主值支 $\mathrm{Ln}z = \ln |z| + \mathrm{i}\arg z$ 在除去原点与负实轴的复平面内的每一点处解析，且 $(\ln z)' = \frac{1}{z}$ . $\mathrm{Ln}z$ 的各个单值连续分支在上述区域内也解析，且 $(\mathrm{Ln}z)' = (\ln z + \mathrm{i}2k\pi)' = \frac{1}{z}$ .

$$
\mathrm{Ln} (z _ {1} z _ {2}) = \mathrm{Ln} z _ {1} + \mathrm{Ln} z _ {2}, \mathrm{Ln} \frac {z _ {1}}{z _ {2}} = \mathrm{Ln} z _ {1} - \mathrm{Ln} z _ {2}.
$$

## 3. 乘幂 $a^b$ 与幂函数

乘幂：

$$
a ^ {b} = \left\{ \begin{array}{l l} \mathrm{e} ^ {b \mathrm{Ln} a} = \mathrm{e} ^ {b (\ln a + \mathrm{i} 2 k \pi)}, & k \in \mathbb {Z}, a \neq 0, \\ 0, & a = 0. \end{array} \right. (b \text {为任意复数})
$$

当 a = z 时， $w = z^{b} = e^{b\ln z}$ 为幂函数。当 $b = n (\in \mathbb{Z})$ 时， $w = z^{n}$ 在复平面内单值解析，且 $(z^{n})' = nz^{n-1}$ 。当 $b \in C, b \notin Z$ 时， $w = z^{b} = e^{b(\ln z + i2k\pi)} (k = 0, \pm 1, \pm 2, \cdots)$ 的各个单值连续分支在除去原点与负实轴的复平面内的每一点处均解析，且 $(z^{b})' = bz^{b-1}$ 。

## 4. 三角函数

正弦函数 $\sin z = \frac{\mathrm{e}^{\mathrm{i}z} - \mathrm{e}^{-\mathrm{i}z}}{2\mathrm{i}}$ ，余弦函数 $\cos z = \frac{\mathrm{e}^{\mathrm{i}z} + \mathrm{e}^{-\mathrm{i}z}}{2}$ ，它们在 $z$ 平面上处处解析，且

$$
(\sin z) ^ {\prime} = \cos z, (\cos z) ^ {\prime} = - \sin z
$$

其他复变三角函数，有

$$
\tan z = \frac {\sin z}{\cos z}, \quad \cot z = \frac {\cos z}{\sin z}, \quad \sec z = \frac {1}{\cos z}, \quad \csc z = \frac {1}{\sin z}
$$

它们均在 $z$ 平面上分母不为零的点处解析，且

$$
(\tan z) ^ {\prime} = \sec^ {2} z, \quad (\cot z) ^ {\prime} = - \csc^ {2} z,
$$

$$
(\sec z) ^ {\prime} = \sec z \tan z, \quad (\csc z) ^ {\prime} = - \csc z \cot z
$$

此外，定义双曲函数如下

$$
\mathrm{sh} z = \frac {\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}}{2}, \quad \mathrm{ch} z = \frac {\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}}{2}, \quad \mathrm{th} z = \frac {\mathrm{sh} z}{\mathrm{ch} z},
$$

$$
\operatorname{cth} z = \frac {\operatorname{ch} z}{\operatorname{th} z}, \quad \operatorname{sech} z = \frac {1}{\operatorname{ch} z}, \quad \operatorname{csch} z = \frac {1}{\operatorname{sh} z}
$$

并分别称为 $z$ 的双曲正弦、双曲余弦、双曲正切、双曲余切、双曲正割及双曲余割.

## 5. 反三角函数

反三角函数有如下表达式

$$
\operatorname{Arcsin} z = - \mathrm{iLn} (\mathrm{i} z + \sqrt {1 - z ^ {2}})
$$

$$
\operatorname{Arccos} z = - \mathrm{iLn} (z + \sqrt {z ^ {2} - 1})
$$

$$
\operatorname{Arctan} z = - \frac {\mathrm{i}}{2} \ln \frac {1 + \mathrm{i} z}{1 - \mathrm{i} z}
$$

反双曲函数有如下表达式

$$
\operatorname{Arsh} z = \mathrm{Ln} (z + \sqrt {z ^ {2} + 1})
$$

$$
\operatorname{Arch} z = \mathrm{Ln} (z + \sqrt {z ^ {2} - 1})
$$

$$
\operatorname{Arth} z = \frac {1}{2} \ln \frac {1 + z}{1 - z}
$$

分别称为反双曲正弦、反双曲余弦和反双曲正切.

## § 2.5 解析函数的物理意义

## 1. 复变函数与平面向量场

平面向量场 $\mathbf{A} = X(x,y)\mathbf{i} + Y(x,y)\mathbf{j}$ 可以用复变函数 $f(z) = X(x,y) + \mathrm{i}Y(x,y)$ 来表示. 反之, 对于任一复变函数 $f(z) = u(x,y) + \mathrm{i}v(x,y)$ 也可以得到一个相应的平面向量场 $\mathbf{A} = u(x,y)\mathbf{i} + v(x,y)\mathbf{j}$ .

## 2. 平面流速场的复势

不可压缩的流体的平面稳定流动的流速

$$
V (z) = v _ {x} (x, y) + \mathrm{i} v _ {y} (x, y) = \overline {{f ^ {\prime} (z)}}
$$

这里函数 $f(z) = \varphi (x,y) + \mathrm{i}\psi (x,y)$ 称为平面流速场的复势函数，简称复势， $\psi (x,y)$ 称为流函数， $\psi (x,y) = C_1$ 称为流线； $\varphi (x,y)$ 称为势函数， $\varphi (x,y) = C_2$ 称为等势线.

## 3. 静电场的复势

如果一个平面静电场

$$
E = E _ {x} (x, y) + \mathrm{i} E _ {y} (x, y)
$$

内没有带电物体,则 E 可以表示为

$$
E = - \mathrm{i} \overline {{f ^ {\prime} (z)}}
$$

则函数 $f(z) = \varphi (x,y) + \mathrm{i}\psi (x,y)$ 称为静电场的复势， $\varphi (x,y)$ 称为静电场 $E$ 的力函数， $\varphi (x,y) = C_1$ 称为电力线； $\psi (x,y)$ 称为 $E$ 的势函数， $\psi (x,y) = C_2$ 称为等势线.

## 4. 平面稳定温度场

如果 $T = T(x,y)$ 是平面稳定的温度场，则

$$
\frac {\partial^ {2} T}{\partial x ^ {2}} + \frac {\partial^ {2} T}{\partial y ^ {2}} = 0
$$

若以 $S = S(x,y)$ 表示 $T(x,y)$ 的共轭调和函数，则解析函数

$$
f (z) = T (x, y) + \mathrm{i} S (x, y)
$$

称为温度场的复势.

## 二、典型例题剖析

例 2.1 根据定义, 讨论下列函数的可导性:

(1) $f(z) = \operatorname{Im} z$ ; (2) $f(z) = |z|^2$ . 

分析 依导数的定义, 当 $\Delta z \to 0$ 时, $\frac{\Delta w}{\Delta z}$ 的极限不存在或不是惟一的, 则函数在点 $z_0$ 处不可导.

解 (1) 对于 $\forall z \in C$ , 则

$$
\begin{array}{r l} \frac {\Delta w}{\Delta z} & = \frac {f (z + \Delta z) - f (z)}{\Delta z} = \frac {\mathrm{Im} (z + \Delta z) - \mathrm{Im} z}{\Delta z} \\ & = \frac {\mathrm{Im} z + \mathrm{Im} \Delta z - \mathrm{Im} z}{\Delta z} = \frac {\mathrm{Im} \Delta z}{\Delta z} \\ & = \frac {\mathrm{Im} (\Delta x + \mathrm{i} \Delta y)}{\Delta x + \mathrm{i} \Delta y} = \frac {\Delta y}{\Delta x + \mathrm{i} \Delta y} \end{array}
$$

当点 $z + \Delta z$ 沿平行于实轴的方向趋向于 $z$ 时，即 $\Delta z \to 0 (\Delta y = 0)$ 时，有

$$
\lim_{\Delta z\to 0}\frac{\Delta w}{\Delta z} = \lim_{\substack{\Delta x\to 0\\ \Delta y = 0}}\frac{0}{\Delta x} = 0
$$

当点 $z + \Delta z$ 沿平行于虚轴的方向趋向于 $z$ 时，即 $\Delta z \to 0 (\Delta x = 0)$ 时，有

$$
\lim_{\Delta z\to 0}\frac{\Delta w}{\Delta z} = \lim_{\substack{\Delta y\to 0\\ \Delta x - 0}}\frac{\Delta y}{i\Delta y} = -i
$$

可知当点 $z + \Delta z$ 沿着不同方向而使 $\Delta z \to 0$ 时, $\frac{\Delta w}{\Delta z}$ 趋向于不同的数值, 所以极限 $\lim_{\Delta z \to 0} \frac{\Delta w}{\Delta z}$ 不存在, 故 $f(z) = \operatorname{Im} z$ 在点 $z$ 处不可导. 再根据点 $z$ 的任意性, 知 $f(z) = \operatorname{Im} z$ 在 $z$ 平面上处处不可导. 但显然 $f(z) = \operatorname{Im} z = y$ 在 $z$ 平面上是处处连续的.

(2) 对任意的 $z \in C$ , 有

$$
\begin{array}{r l} \frac {\Delta w}{\Delta z} & = \frac {f (z + \Delta z) - f (z)}{\Delta z} = \frac {| z + \Delta z | ^ {2} - | z | ^ {2}}{\Delta z} \\ & = \frac {(z + \Delta z) (\bar {z} + \overline {{\Delta z}}) - z \bar {z}}{\Delta z} = \frac {z \overline {{\Delta z}} + \bar {z} \Delta z + \Delta z \overline {{\Delta z}}}{\Delta z} \\ & = \bar {z} + \overline {{\Delta z}} + z \frac {\overline {{\Delta z}}}{\Delta z} \end{array}
$$

当 $z \neq 0$ 时，点 $z + \Delta z$ 沿不同方向的以点 $z$ 为起点的射线趋向于点 $z$ 时，有

$$
\lim _ {\Delta z \rightarrow 0 \atop \Delta y = k \Delta x} \frac {\Delta w}{\Delta z} = \lim _ {\Delta r \rightarrow 0} \left(\bar {z} + \overline {{\Delta z}} + z \frac {1 - \mathrm{i} k}{1 + \mathrm{i} k}\right) = \bar {z} + z \frac {1 - \mathrm{i} k}{1 + \mathrm{i} k}
$$

由于 $k$ 的任意性，故极限 $\lim_{\Delta z\to 0}\frac{\Delta w}{\Delta z}$ 不存在，即 $f(z) = |z|^2$ 在点 $z(\neq 0)$ 处不可导.

当 $z = 0$ 时，则

$$
\lim _ {\Delta z \rightarrow 0} \frac {\Delta w}{\Delta z} = \lim _ {\Delta z \rightarrow 0} \overline {{{{\Delta z}}}} = 0
$$

知 $f(z) = |z|^2$ 在点 $z = 0$ 处可导，且 $f'(0) = 0$ .

## 例2.2 讨论函数

$$
f (z) = \left\{ \begin{array}{l l} \frac {x (x ^ {2} + y ^ {2}) (y - \mathrm{i} x)}{x ^ {2} + y ^ {4}}, & z \neq 0 \\ 0, & z = 0 \end{array} \right.
$$

在原点 z=0 处的可导性.

分析 分片定义的函数在分界点的解析性一定要用定义来考察.

解 当点 $z$ 沿直线 $y = kx$ 趋向于原点 $z = 0$ 时，

$$
\begin{array}{l}\lim _ {z \rightarrow 0 \atop y = k x} \frac {f (z) - f (0)}{z - 0} = \lim _ {z \rightarrow 0 \atop y = k x} \frac {f (z)}{z}\\= \lim _ {x \rightarrow 0} \frac {x (x ^ {2} + k ^ {2} x ^ {2}) (k x - i x)}{(x ^ {2} + k ^ {4} x ^ {4}) (x + i k x)} = \lim _ {x \rightarrow 0} \frac {x ^ {4} (1 + k ^ {2}) (k - i)}{x ^ {3} (1 + k ^ {4} x ^ {2}) (1 + i k)}\end{array}
$$

$$
= \lim _ {x \rightarrow 0} x \frac {(1 + k ^ {2}) (k - i)}{(1 + k ^ {4} x ^ {2}) (1 + i k)} = 0
$$

当点 $z$ 沿曲线 $x = y^{2}$ 趋向于原点 $z = 0$ 时，有

$$
\begin{array}{r l}\lim _ {z \rightarrow 0} \frac {f (z) - f (0)}{z - 0}&= \lim _ {z \rightarrow 0} \frac {f (z)}{z} = \lim _ {y \rightarrow 0} \frac {y ^ {2} \left(y ^ {4} + y ^ {2}\right)\left(y - i y ^ {2}\right)}{\left(y ^ {4} + y ^ {4}\right)\left(y ^ {2} + i y\right)}\\&= \lim _ {y \rightarrow 0} \frac {(y ^ {2} + 1) (1 - i y)}{2 (y + i)} = \frac {1}{2 i}\end{array}
$$

可见,极限值不惟一,即 $\lim_{z\to0}\frac{f(z)-f(0)}{z-0}$ 不存在.从而知 $f(z)$ 在原点z=0处不可导.

例2.3 下列函数在何处可导？何处解析？

(1) $f(z) = 2xy^{2} + \mathrm{i}x^{2}y;$ 

(2) $f(z) = 2x^{3} + \mathrm{i}3y^{3}$ ; 

(3) $f(z) = \sin x \, \text{ch} y + \text{i}\cos x \, \text{sh} y.$ 

分析 解此类问题除了利用函数解析的定义外,也可利用函数可导与解析的充要条件,并注意可导与解析之间的关系.

解（1）由于 $u(x,y) = xy^2, v(x,y) = x^2y.$ 并且 $\frac{\partial u}{\partial x} = 2y^2, \frac{\partial u}{\partial y} = 4xy, \frac{\partial v}{\partial x} = 2xy, \frac{\partial v}{\partial y} = x^2$ 在 $z$ 平面上处处连续. 使得C-R条件：

$$
\frac {\partial u}{\partial x} = 2 y ^ {2} = \frac {\partial v}{\partial y} = x ^ {2} \quad \frac {\partial u}{\partial y} = 4 x y = - \frac {\partial v}{\partial x} = - 2 x y
$$

成立，当且仅当 $z = 0$ ，故函数 $f(z)$ 仅在点 $z = 0$ 处可导，在 $z$ 平面上处处不解析.

(2) 由于 $u(x, y) = 2x^3, v(x, y) = 3y^3$ ，且

$$
\frac {\partial u}{\partial x} = 6 x ^ {2}, \frac {\partial u}{\partial y} = 0, \frac {\partial v}{\partial x} = 0, \frac {\partial v}{\partial y} = 9 y ^ {2}
$$

在 $z$ 平面上处处连续. 又注意到当且仅当 $6x^{2} = 9y^{2}$ 或 $\sqrt{2} x \pm \sqrt{3} y = 0$ 时, C-R 条件 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 满足. 所以函数 $f(z) = 2x^{3} + \mathrm{i}3y^{3}$ 在直线 $\sqrt{2} x \pm \sqrt{3} y = 0$ 上的每一点处可导, 但在 $z$ 平面上处处不解析.

(3) 由于 $u(x, y) = \sin x \operatorname{ch} y, v(x, y) = \cos x \operatorname{sh} y$ ，且

$$
\frac {\partial u}{\partial x} = \cos x \mathrm{ch} y, \quad \frac {\partial u}{\partial y} = \sin x \mathrm{sh} y, \quad \frac {\partial v}{\partial x} = - \sin x \mathrm{sh} y, \quad \frac {\partial v}{\partial y} = \cos x \mathrm{ch} y
$$

均为在 $z$ 平面上处处连续的函数，又

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = \cos x \mathrm{ch} y, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = \sin x \mathrm{sh} y
$$

在 $z$ 平面上处处成立. 故函数 $f(z) = \sin x\mathrm{ch}y + \mathrm{i}\cos x\mathrm{sh}y$ 在 $z$ 平面上处处可导, 处处解析.

例2.4 设 $f(z) = my^3 + nx^2y + \mathrm{i}(lx^3 - 3xy^2)$ 为解析函数，试确定 $m, n, l$ 

的值.

分析 利用函数解析的充要条件.

解 由于 $u(x,y) = my^3 +nx^2 y,v(x,y) = lx^3 -3xy^2$ ，且

$$
\frac {\partial u}{\partial x} = 2 n x y, \quad \frac {\partial u}{\partial y} = 3 m y ^ {2} + n x ^ {2}, \quad \frac {\partial v}{\partial x} = 3 l x ^ {2} - 3 y ^ {2}, \quad \frac {\partial v}{\partial y} = - 6 x y
$$

在 $z$ 平面上处处连续. 从而 $u(x, y), v(x, y)$ 在 $z$ 平面上处处可微. 若使 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 成立, 当且仅当

$$
2 n x y = - 6 x y, \quad 3 m y ^ {2} + n x ^ {2} = - 3 l x ^ {2} + 3 y ^ {2}
$$

因此当 $n = -3, n = -3l, m = 1$ ，即 $m = 1, n = -3, l = 1$ 时，函数 $f(z) = y^3 - 3x^2y + \mathrm{i}(x^3 - 3xy^2) = \mathrm{i}z^3$ 为 $z$ 平面上的解析函数.

注 若函数 $w = u(x, y) + \mathrm{i}v(x, y)$ 为一个解析函数，则它一定可表示为 $f(z)$ . 例如本例中的函数 $w = y^3 - 3x^2y + \mathrm{i}(x^3 - 3xy^2) = \mathrm{i}z^3$ . 一般地，将形如 $w = u(x, y) + \mathrm{i}v(x, y)$ 的解析函数写成 $z$ 的函数时，只须令 $y = 0, x = z$ 或令 $x = 0, y = -\mathrm{i}z$ 即可. 例如本例函数 $w = y^3 - 3x^2y + \mathrm{i}(x^3 - 3xy^2)$ 中令 $y = 0, x = z$ ，得 $w = f(z) = \mathrm{i}z^3$ . 或令 $x = 0, y = -\mathrm{i}z$ ，得 $w = f(z) = (-\mathrm{i}z)^3 = \mathrm{i}z^3$ .

例2.5 证明函数 $w = x^{2} - y^{2} - y + \mathrm{i}(2xy + x)$ 在 $z$ 平面上解析，并求其导函数.

分析 若已知函数 $w = u(x, y) + \mathrm{i}v(x, y)$ 解析，求其导函数，注意到 $w$ 对于 $z$ 可导意味着沿任意方向所求导数均相等且为 $\frac{\mathrm{d}w}{\mathrm{d}z}$ ，故只需求沿实轴方向的导数： $\frac{\mathrm{d}w}{\mathrm{d}z} = \frac{\partial u}{\partial x} + \mathrm{i}\frac{\partial v}{\partial x}$ 或沿虚轴方向的导数： $\frac{\mathrm{d}w}{\mathrm{d}z} = \frac{\partial v}{\partial y} - \mathrm{i}\frac{\partial u}{\partial y}$ .

解 因为 $u(x,y) = x^{2} - y^{2} - y, v(x,y) = 2xy + x$ ，且

$$
\frac {\partial u}{\partial x} = 2 x, \quad \frac {\partial u}{\partial y} = - 2 y - 1, \quad \frac {\partial v}{\partial x} = 2 y + 1, \quad \frac {\partial v}{\partial y} = 2 x
$$

在 $z$ 平面上处处解析，所以 $u, v$ 在 $z$ 平面上处处可微，又因为

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = 2 x, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - 2 y - 1
$$

知 C-R 条件在 z 平面上处处成立, 因此函数 $w = u + iv$ 在 z 平面上处处解析, 且

$$
\frac {\mathrm{d} w}{\mathrm{d} z} = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} - \mathrm{i} \frac {\partial u}{\partial y} = 2 x + \mathrm{i} (2 y + 1)
$$

例2.6 设二元实函数 $u = u(x, y)$ 有偏导数，这一函数可写成 $z = x + \mathrm{i}y$ 及 $\bar{z} = x - \mathrm{i}y$ 的函数

$$
u (x, y) = u \left(\frac {z + \bar {z}}{2}, \frac {z - \bar {z}}{2 \mathrm{i}}\right)
$$

再把 $z, \bar{z}$ 看作彼此相互独立的变量，证明：

$$
\frac {\partial u}{\partial z} = \frac {1}{2} \left(\frac {\partial u}{\partial x} - \mathrm{i} \frac {\partial u}{\partial y}\right); \quad \frac {\partial u}{\partial \bar {z}} = \frac {1}{2} \left(\frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial u}{\partial y}\right)
$$

分析 利用复合函数求偏导的链式法则.

证 由于

$$
x = \frac {z + \bar {z}}{2}, \quad y = \frac {z - \bar {z}}{2 \mathrm{i}}
$$

根据复合函数求偏导数的链式法则，有

$$
\frac {\partial u}{\partial z} = \frac {\partial u}{\partial x} \frac {\partial x}{\partial z} + \frac {\partial u}{\partial y} \frac {\partial y}{\partial z} = \frac {\partial u}{\partial x} \frac {1}{2} + \frac {\partial u}{\partial y} \frac {1}{2 i} = \frac {1}{2} \left(\frac {\partial u}{\partial x} - i \frac {\partial u}{\partial y}\right)
$$

$$
\frac {\partial u}{\partial \bar {z}} = \frac {\partial u}{\partial x} \frac {\partial x}{\partial \bar {z}} + \frac {\partial u}{\partial y} \frac {\partial y}{\partial \bar {z}} = \frac {\partial u}{\partial x} \frac {1}{2} + \frac {\partial u}{\partial y} \left(- \frac {1}{2 i}\right) = \frac {1}{2} \left(\frac {\partial u}{\partial x} + i \frac {\partial u}{\partial y}\right)
$$

例2.7 若 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，试证明 $\mathrm{d}u + \mathrm{i}dv$ 与 $\mathrm{d}x + \mathrm{i}dy$ 成比例是 $f(z)$ 可导的充要条件.

证 由于 $u, v$ 是可微的，且

$$
\begin{array}{r l} \mathrm{d} u + \mathrm{id} v & = \left(\frac {\partial u}{\partial x} \mathrm{d} x + \frac {\partial u}{\partial y} \mathrm{d} y\right) + \mathrm{i} \left(\frac {\partial v}{\partial x} \mathrm{d} x + \frac {\partial v}{\partial y} \mathrm{d} y\right) \\ & = \left(\frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x}\right) \mathrm{d} x + \left(\frac {\partial v}{\partial y} - \mathrm{i} \frac {\partial u}{\partial y}\right) \mathrm{id} y \end{array}
$$

若 $f(z)$ 可导，则 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial v}{\partial x} = -\frac{\partial u}{\partial y}$ ，从而由上式，得

$$
\mathrm{d} u + \mathrm{id} v = \left(\frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x}\right) (\mathrm{d} x + \mathrm{id} y)
$$

可见 $\mathrm{du} + \mathrm{id}v$ 与 $\mathrm{dx} + \mathrm{id}y$ 成比例. 反之, 若

$$
\begin{array}{r l} \mathrm{d} u + \mathrm{id} v & = (k _ {1} + \mathrm{i} k _ {2}) (\mathrm{d} x + \mathrm{i} \mathrm{d} y) \\ & = (k _ {1} \mathrm{d} x - k _ {2} \mathrm{d} y) + \mathrm{i} (k _ {1} \mathrm{d} y + k _ {2} \mathrm{d} x) \quad (k _ {1}, k _ {2} \in \mathbb {R}). \end{array}
$$

即

$$
\begin{array}{l} \mathrm{d} u = k _ {1} \mathrm{d} x - k _ {2} \mathrm{d} y = \mathrm{d} (k _ {1} x - k _ {2} y) \\ \mathrm{d} v = k _ {1} \mathrm{d} y + k _ {2} \mathrm{d} x = \mathrm{d} (k _ {2} x + k _ {1} y) \end{array}
$$

从而

$$
\begin{array}{l} u = k _ {1} x - k _ {2} y + C _ {1} \\ v = k _ {2} x + k _ {1} y + C _ {2} \end{array} \quad (C _ {1}, C _ {2} \in \mathbb {R})
$$

而

$$
\frac {\partial u}{\partial x} = k _ {1}, \quad \frac {\partial u}{\partial y} = - k _ {2}, \quad \frac {\partial v}{\partial x} = k _ {2}, \quad \frac {\partial v}{\partial y} = k _ {1}
$$

于是有

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

可见 $f(z)$ 的实、虚部又满足C-R条件，故 $f(z)$ 可导.

例2.8 设函数 $f(z) = a\ln (x^2 + y^2) + \mathrm{i}\arctan \frac{y}{x}$ 在 $\operatorname{Re} z = x > 0$ 时解析，试确定 $a$ 的值.

分析 利用函数解析的必要条件, 即 C-R 条件, 可求出 a 值.

解 因为 $u(x,y) = a\ln (x^2 +y^2),v(x,y) = \mathrm{i}\arctan \frac{y}{x}$ 且

$$
\frac {\partial u}{\partial x} = \frac {2 a x}{x ^ {2} + y ^ {2}}, \quad \frac {\partial u}{\partial y} = \frac {2 a y}{x ^ {2} + y ^ {2}},
$$

$$
\frac {\partial v}{\partial x} = \frac {1}{\left[ 1 + \left(\frac {y}{x}\right) ^ {2} \right]} \cdot \frac {- y}{x ^ {2}} = \frac {- y}{x ^ {2} + y ^ {2}}, \frac {\partial v}{\partial y} = \frac {1}{\left[ 1 + \left(\frac {y}{x}\right) ^ {2} \right]} \frac {1}{x} = \frac {x}{x ^ {2} + y ^ {2}}
$$

要满足 C-R 条件, 必须

$$
\frac {2 a x}{x ^ {2} + y ^ {2}} = \frac {\dot {x}}{x ^ {2} + y ^ {2}}, \quad \frac {2 a y}{x ^ {2} + y ^ {2}} = \frac {y}{x ^ {2} + y ^ {2}}
$$

知 $a = \frac{1}{2}$ .

例2.9 $w = u + \mathrm{i}v$ 为 $z$ 的解析函数，且 $u - v = (x - y)(x^2 + 4xy + y^2)$ ，求出 $u$ 及 $v$ .

分析 本例可利用 $w = u + \mathrm{i}v$ 是 $z$ 的解析函数, 从而 $u$ 与 $v$ 应满足 C-R 方程这一条件. 求出 $u, v$ 满足的偏微分方程, 进一步可求出 $u$ 及 $v$ .

解 将 $u, v$ 分别对 $x$ 及 $y$ 求导，得

$$
\frac {\partial u}{\partial x} - \frac {\partial v}{\partial x} = x ^ {2} + 4 x y + y ^ {2} + (x - y) (2 x + 4 y)
$$

$$
\frac {\partial u}{\partial y} - \frac {\partial v}{\partial y} = - (x ^ {2} + 4 x y + y ^ {2}) + (x - y) (4 x + 2 y)
$$

利用 C-R 条件并对上式右边化简得

$$
\frac {\partial u}{\partial x} + \frac {\partial u}{\partial y} = 3 x ^ {2} + 6 x y - 3 y ^ {2}
$$

$$
\frac {\partial u}{\partial y} - \frac {\partial u}{\partial x} = 3 x ^ {2} - 6 x y - 3 y ^ {2}
$$

于是得

$$
\frac {\partial u}{\partial x} = 6 x y \quad \frac {\partial u}{\partial y} = 3 x ^ {2} - 3 y ^ {2}
$$

$$
u = \int \frac {\partial u}{\partial x} \mathrm{d} x = 3 x ^ {2} y + C (y)
$$

再对上式关于 y 求偏导并进行比较, 得

$$
3 x ^ {2} + C ^ {\prime} (y) = \frac {\partial u}{\partial y} = 3 x ^ {2} - 3 y ^ {2}
$$

$$
C ^ {\prime} (y) = - 3 y ^ {2}
$$

于是

$$
C (y) = - y ^ {3} + C
$$

从而

$$
\begin{array}{r l} u & = 3 x ^ {2} y - y ^ {3} + C \\ v & = u - (x - y) (x ^ {2} + 4 x y + y ^ {2}) \\ & = 3 x ^ {2} y - y ^ {3} + C - (x - y) (x ^ {2} + 4 x y + y ^ {2}). \\ & = - x ^ {3} + 3 x y ^ {2} + C \end{array}
$$

例 2.10 证明: 在某区域 D 内解析, 且实、虚部满足方程 $v = u^{2}$ 的函数 $f(z) = u + i v$ 是一常数.

分析 由于函数 $f(z) = u + \mathrm{i}v$ 解析，由题设条件 $v = u^2$ 出发，应用C-R条件证明 $u, v$ 均为常数.

证 由 C-R 条件, 得

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = 2 u \frac {\partial u}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - 2 u \frac {\partial u}{\partial x}
$$

从而

$$
\frac {\partial u}{\partial x} = 2 u \frac {\partial u}{\partial y} = 2 u \left(- 2 u \frac {\partial u}{\partial x}\right)
$$

即

$$
(1 + 4 u ^ {2}) \frac {\partial u}{\partial x} = 0, 1 + 4 u ^ {2} > 0.
$$

故

$$
\frac {\partial u}{\partial x} = 0, \quad \frac {\partial u}{\partial y} = - 2 u \frac {\partial u}{\partial x} = 0
$$

即 $u$ 为常数， $v = u^2$ 也为常数，从而 $f(z) = u + \mathrm{i}v$ 是一常数.

例 2.11 试利用极坐标形式的 C-R 方程, 证明

$$
f ^ {\prime} (z) = \frac {r}{z} \left(\frac {\partial u}{\partial r} + i \frac {\partial v}{\partial r}\right)
$$

分析 利用极坐标形式的 C-R 方程

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \frac {\partial v}{\partial \theta}, \quad \frac {\partial v}{\partial r} = - \frac {1}{r} \frac {\partial u}{\partial \theta}\tag{*}
$$

及直角坐标与极坐标之间的关系.

证 由于 $x = r\cos \theta, y = r\sin \theta$ 及 $(*)$ 式，知

$$
\frac {\partial u}{\partial x} = \cos \theta \frac {\partial u}{\partial r} - \frac {1}{r} \sin \theta \frac {\partial u}{\partial \theta} = \cos \theta \frac {\partial u}{\partial r} + \sin \theta \frac {\partial v}{\partial r}
$$

$$
\frac {\partial v}{\partial x} = \cos \theta \frac {\partial v}{\partial r} - \frac {1}{r} \sin \theta \frac {\partial v}{\partial \theta} = \cos \theta \frac {\partial v}{\partial r} - \sin \theta \frac {\partial u}{\partial r}
$$

于是

$$
f ^ {\prime} (z) = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \left(\cos \theta \frac {\partial u}{\partial r} + \sin \theta \frac {\partial v}{\partial r}\right) + \mathrm{i} \left(\cos \theta \frac {\partial v}{\partial r} - \sin \theta \frac {\partial u}{\partial r}\right)
$$

$$
\begin{array}{l} = (\cos \theta - \mathrm{i} \sin \theta) \frac {\partial u}{\partial r} + (\sin \theta + \mathrm{i} \cos \theta) \frac {\partial v}{\partial r} \\ = \mathrm{e} ^ {- \mathrm{i} \theta} \frac {\partial u}{\partial r} + \mathrm{i} \mathrm{e} ^ {- \mathrm{i} \theta} \frac {\partial v}{\partial r} = \frac {r}{r \mathrm{e} ^ {\mathrm{i} \theta}} \frac {\partial u}{\partial r} + \frac {r}{r \mathrm{e} ^ {\mathrm{i} \theta}} \mathrm{i} \frac {\partial v}{\partial r} \\ = \frac {r}{z} \frac {\partial u}{\partial r} + \frac {r}{z} \mathrm{i} \frac {\partial v}{\partial r} = \frac {r}{z} \left(\frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r}\right) \end{array}
$$

$$
(\text {注意}: z = x + \mathrm{i} y = r (\cos \theta + \mathrm{i} \sin \theta) = r \mathrm{e} ^ {\mathrm{i} \theta})
$$

例2.12 设函数 $w = f(z) = R(\cos \Phi + \mathrm{i}\sin \Phi)$ 是 $z = x + \mathrm{i}y$ 的解析函数，试证明C-R条件可写为

$$
\frac {\partial R}{\partial x} = R \frac {\partial \Phi}{\partial y}, \quad \frac {\partial R}{\partial y} = - R \frac {\partial \Phi}{\partial x}
$$

且

$$
f ^ {\prime} (z) = f (z) \left(\frac {1}{R} \frac {\partial R}{\partial x} + \mathrm{i} \frac {\partial \Phi}{\partial x}\right) = f (z) \left(\frac {\partial \Phi}{\partial y} - \frac {\mathrm{i}}{R} \frac {\partial R}{\partial y}\right)
$$

分析 这是 $w$ 平面取极坐标系, $z$ 平面取直角坐标系时的 C-R 条件. 若记 $w = f(z) = u(x, y) + \mathrm{i}v(x, y)$ , 则 $u = u(x, y) = R\cos \Phi, v = v(x, y) = R\sin \Phi$ , 且 $R$ 与 $\Phi$ 都是 $x, y$ 的函数, 于是可利用函数 $w = f(z)$ 解析的充要条件及实二元函数的复合函数求导的链式法则便可得到题中结论.

解 由于 $R = \sqrt{u^2 + v^2}, \tan \Phi = \frac{v}{u}$ , 而 $u, v$ 又是 $x, y$ 的函数, 再利用直角坐标系中的 C-R 条件, 可得

$$
\frac {\partial R}{\partial x} = \frac {\partial R}{\partial u} \frac {\partial u}{\partial x} + \frac {\partial R}{\partial v} \frac {\partial v}{\partial x} = \frac {1}{\sqrt {u ^ {2} + v ^ {2}}} \left(u \frac {\partial u}{\partial x} + v \frac {\partial v}{\partial x}\right) = \cos \Phi \frac {\partial u}{\partial x} + \sin \Phi \frac {\partial v}{\partial x}\tag{1}
$$

$$
\frac {\partial \Phi}{\partial x} = \frac {\partial \Phi}{\partial u} \frac {\partial u}{\partial x} + \frac {\partial \Phi}{\partial v} \frac {\partial v}{\partial x} = \frac {1}{u ^ {2} + v ^ {2}} \left(- v \frac {\partial u}{\partial x} + u \frac {\partial v}{\partial x}\right) = - \frac {\sin \Phi}{R} \frac {\partial u}{\partial x} + \frac {\cos \Phi}{R} \frac {\partial v}{\partial x}\tag{2}
$$

$$
\frac {\partial R}{\partial y} = \frac {\partial R}{\partial u} \frac {\partial u}{\partial y} + \frac {\partial R}{\partial v} \frac {\partial v}{\partial y} = \cos \Phi \frac {\partial u}{\partial y} + \sin \Phi \frac {\partial v}{\partial y} = \sin \Phi \frac {\partial u}{\partial x} - \cos \Phi \frac {\partial v}{\partial x}\tag{3}
$$

$$
\frac {\partial \Phi}{\partial y} = \frac {\partial \Phi}{\partial u} \frac {\partial u}{\partial y} + \frac {\partial \Phi}{\partial v} \frac {\partial v}{\partial y} = - \frac {\sin \Phi}{R} \frac {\partial u}{\partial y} + \frac {\cos \Phi}{R} \frac {\partial v}{\partial y} = \frac {\cos \Phi}{R} \frac {\partial u}{\partial x} + \frac {\sin \Phi}{R} \frac {\partial v}{\partial x}\tag{4}
$$

由(1)式、(4)式可知

$$
\frac {\partial R}{\partial x} = R \frac {\partial \Phi}{\partial y}
$$

由(2)式、(3)式可知

$$
\frac {\partial R}{\partial y} = - R \frac {\partial \Phi}{\partial x}
$$

又

$$
\begin{array}{r l} \frac {1}{R} \frac {\partial R}{\partial x} + \mathrm{i} \frac {\partial \Phi}{\partial x} & = \frac {1}{R} \left(\cos \Phi \frac {\partial u}{\partial x} + \sin \Phi \frac {\partial v}{\partial x}\right) + \mathrm{i} \left(- \frac {\sin \Phi}{R} \frac {\partial u}{\partial x} + \frac {\cos \Phi}{R} \frac {\partial v}{\partial x}\right) \\ & = \frac {1}{R} \left[ (\cos \Phi - \mathrm{i} \sin \Phi) \frac {\partial u}{\partial x} + (\sin \Phi + \mathrm{i} \cos \Phi) \frac {\partial v}{\partial x} \right] \end{array}
$$

$$
\begin{array}{l} = \frac {1}{R} (\cos \Phi - \mathrm{i} \sin \Phi) \left(\frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x}\right) \\ = \frac {1}{R (\cos \Phi + \mathrm{i} \sin \Phi)} \left(\frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x}\right) = \frac {1}{w} \frac {\mathrm{d} w}{\mathrm{d} z}. \end{array}
$$

即

$$
\begin{array}{r l} f ^ {\prime} (z) & = \frac {\mathrm{d} w}{\mathrm{d} z} = w \left(\frac {1}{R} \frac {\partial R}{\partial x} + \mathrm{i} \frac {\partial \Phi}{\partial x}\right) = f (z) \left(\frac {1}{R} \frac {\partial R}{\partial x} + \mathrm{i} \frac {\partial \Phi}{\partial x}\right) \\ & = f (z) \left(\frac {\partial \Phi}{\partial y} - \frac {\mathrm{i}}{R} \frac {\partial R}{\partial y}\right) \end{array}
$$

例2.13 验证函数 $u = \ln (x^{2} + y^{2}) + 2x - y$ 是一个调和函数.

分析 只须验证二元实函数 $u(x, y)$ 满足调和函数的定义，即 $u(x, y)$ 具有二阶连续的偏导数，且满足拉普拉斯方程.

$$
\frac {\partial u}{\partial x} = \frac {2 x}{x ^ {2} + y ^ {2}} + 2, \frac {\partial u}{\partial y} = \frac {2 y}{x ^ {2} + y ^ {2}} - 1
$$

解

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} = \frac {2 (x ^ {2} + y ^ {2}) - 4 x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {2 (y ^ {2} - x ^ {2})}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

$$
\frac {\partial^ {2} u}{\partial y ^ {2}} = \frac {2 (x ^ {2} + y ^ {2}) - 4 y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {2 (x ^ {2} - y ^ {2})}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

在除去原点的 $z$ 平面上处处连续，又

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = \frac {2 (y ^ {2} - x ^ {2})}{(x ^ {2} + y ^ {2}) ^ {2}} + \frac {2 (x ^ {2} - y ^ {2})}{(x ^ {2} + y ^ {2}) ^ {2}} = 0
$$

所以， $u = \mathrm{Ln}(x^2 +y^2) + 2x - y$ 在除去原点的 $z$ 平面上调和.

例 2.14 已知 $u(x,y)=-3xy^{2}+x^{3}$ 为调和函数, 求满足 $f(0)=C$ 的解析函数 $f(z)=u+\mathrm{i}v$ .

分析 求调和函数的共轭调和函数的方法有三种：

(1) C-R 条件法. 若已知调和函数 $u(x, y)$ , 则

$$
v = \int \frac {\partial v}{\partial y} d y = \int \frac {\partial u}{\partial x} d y = \varphi (x, y) + C (x)
$$

又

$$
\frac {\partial v}{\partial x} = \varphi_ {x} ^ {\prime} (x, y) + C ^ {\prime} (x) = - \frac {\partial u}{\partial y},
$$

求出 $C'(x)$ 和 $C(x)$ , 从而求得 $v(x, y)$ . 已知调和函数 $v(x, y)$ , 同理可求得 $u(x, y)$ , 这里函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 为一解析函数.

(2) 曲线积分法. 若已知 $u(x, y)$ 在单连域 $D$ 内调和, 则对于固定的点 $(x_0, y_0) \in D$ , 及任意的点 $(x, y) \in D$ , 有

$$
v = \int_ {(x _ {0}, y _ {0})} ^ {(x, y)} - \frac {\partial u}{\partial y} \mathrm{d} x + \frac {\partial u}{\partial x} \mathrm{d} y + C
$$

这里点 $(x_0, y_0)$ 及积分曲线的路径可视具体情形选择以达到简化积分计算的目

的.

(3) 不定积分法 将 $f(z)$ 的导数

$$
f ^ {\prime} (z) = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial u}{\partial x} - \mathrm{i} \frac {\partial u}{\partial y}
$$

或

$$
f ^ {\prime} (z) = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} + \mathrm{i} \frac {\partial v}{\partial x}
$$

还原成 $z$ 的函数 $P(z)$ 或 $R(z)$ ，则

$$
f (z) = \int P (z) \mathrm{d} z + C = \int R (z) \mathrm{d} z + C
$$

解法 1 (C-R 条件法) 由 C-R 条件, 知

$$
\frac {\partial v}{\partial y} = \frac {\partial u}{\partial x} = - 3 y ^ {2} + 3 x ^ {2}
$$

$$
v = \int \frac {\partial v}{\partial y} d y = \int (- 3 y ^ {2} + 3 x ^ {2}) d y = - y ^ {3} + 3 x ^ {2} y + C (x)
$$

$$
\frac {\partial v}{\partial x} = 6 x y + C ^ {\prime} (x) = - \frac {\partial u}{\partial y} = 6 x y
$$

知 $C^{\prime}(x) = 0$ $C(x) = C_{1}$ 故

$$
\begin{array}{c} {v = 3 x ^ {2} y - y ^ {3} + C _ {1}} \\ {f (z) = u + \mathrm{i} v = - 3 x y ^ {2} + x ^ {3} + \mathrm{i} (3 x ^ {2} y - y ^ {3} + C _ {1})} \end{array}
$$

令 $y = 0, x = z$ ，得

$$
f (z) = z ^ {3} + \mathrm{i} C _ {1} = z ^ {3} + C
$$

为解析函数，故 $v = 3x^{2}y - y^{3} + C_{1}$ 是 $u = -3xy^{2} + x^{3}$ 的共轭调和函数.

解法 2（曲线积分法）

$$
\begin{array}{r l} v & = \int_ {(0, 0)} ^ {(x, y)} - \frac {\partial u}{\partial y} \mathrm{d} x + \frac {\partial u}{\partial x} \mathrm{d} y + C = \int_ {0} ^ {x} - \frac {\partial u}{\partial y} \Big | _ {y = 0} \mathrm{d} x + \int_ {0} ^ {y} \frac {\partial u}{\partial x} \mathrm{d} y + C \\ & = \int_ {0} ^ {x} (6 x y) \Big | _ {y = 0} \mathrm{d} x + \int_ {0} ^ {y} (- 3 y ^ {2} + 3 x ^ {2}) \mathrm{d} y + C \\ & = - y ^ {3} + 3 x ^ {2} y + C \end{array}
$$

解法3（不定积分法）．由于

$$
\begin{array}{r l} f ^ {\prime} (z) & = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial u}{\partial x} - \mathrm{i} \frac {\partial u}{\partial y} = 3 (x ^ {2} - y ^ {2}) - \mathrm{i} (- 6 x y) \\ & = 3 [ (x ^ {2} - y ^ {2}) + \mathrm{i} 2 x y ] = 3 z ^ {2} \end{array}
$$

故

$$
f (z) = \int f ^ {\prime} (z) \mathrm{d} z = \int 3 z ^ {2} \mathrm{d} z = z ^ {3} + C
$$

例2.15 确定形如 $u = f\left(\frac{y}{x}\right)$ 的所有调和函数.

分析 利用调和函数的定义, 可求得 f 所满足的微分方程, 解此方程即得 f

的表达式.

解 令 $t = \frac{y}{x}$ , 由

$$
\frac {\partial u}{\partial x} = f ^ {\prime} (t) \frac {- y}{x ^ {2}}, \frac {\partial^ {2} u}{\partial x ^ {2}} = f ^ {\prime \prime} (t) \frac {y ^ {2}}{x ^ {4}} + f ^ {\prime} (t) \frac {2 y}{x ^ {3}}
$$

$$
\frac {\partial u}{\partial y} = f ^ {\prime} (t) \frac {1}{x}, \frac {\partial^ {2} u}{\partial y ^ {2}} = f ^ {\prime \prime} (t) \frac {1}{x ^ {2}}
$$

由于 $\frac{\partial^2u}{\partial x^2} +\frac{\partial^2u}{\partial y^2} = 0$ ，得

$$
f ^ {\prime \prime} (t) \left(\frac {1}{x ^ {2}} + \frac {y ^ {2}}{x ^ {4}}\right) + f ^ {\prime} (t) \frac {2 y}{x ^ {3}} = 0
$$

或

$$
f ^ {\prime \prime} (t) (1 + t ^ {2}) + 2 t f ^ {\prime} (t) = 0
$$

$$
\frac {f ^ {\prime \prime} (t)}{f ^ {\prime} (t)} = - \frac {2 t}{1 + t ^ {2}}
$$

积分之，得

$$
\ln f ^ {\prime} (t) = - \ln (1 + t ^ {2}) + \ln C _ {1} \text {或} f ^ {\prime} (t) = \frac {C _ {1}}{1 + t ^ {2}}
$$

再积分之，得

$$
f (t) = C _ {1} \arctan t + C _ {2}
$$

故形如 $u = f\left(\frac{y}{x}\right)$ 的调和函数的一般表达式为

$$
u = f \left(\frac {y}{x}\right) = C _ {1} \arctan \frac {y}{x} + C _ {2}
$$

这里 $C_{1}, C_{2}$ 是任意常数.

例 2.16 设 $f(z)=u+\mathrm{i}v$ 在区域 D 内解析, 证明: uv 是 D 内的调和函数.

分析 只需验证 uv 满足拉普拉斯方程.

证 由于 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内解析，则 $u, v$ 均为 $D$ 内的调和函数，且

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

于是

$$
\begin{array}{r l} \frac {\partial^ {2} (u v)}{\partial x ^ {2}} & = \frac {\partial}{\partial x} \left(\frac {\partial u}{\partial x} \cdot v + u \frac {\partial v}{\partial x}\right) = \frac {\partial^ {2} u}{\partial x ^ {2}} \cdot v + \frac {\partial u}{\partial x} \frac {\partial v}{\partial x} + \frac {\partial u}{\partial x} \frac {\partial v}{\partial x} + u \frac {\partial^ {2} v}{\partial x ^ {2}} \\ & = v \frac {\partial^ {2} u}{\partial x ^ {2}} + 2 \frac {\partial u}{\partial x} \frac {\partial v}{\partial x} + u \frac {\partial^ {2} v}{\partial x ^ {2}} \end{array}
$$

同理

$$
\frac {\partial^ {2} (u v)}{\partial y ^ {2}} = v \frac {\partial^ {2} u}{\partial y ^ {2}} + 2 \frac {\partial u}{\partial y} \frac {\partial v}{\partial y} + u \frac {\partial^ {2} v}{\partial y ^ {2}}
$$

于是

$$
\begin{array}{r l} \frac {\partial^ {2} (u v)}{\partial x ^ {2}} + \frac {\partial^ {2} (u v)}{\partial y ^ {2}} & = v \left(\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}}\right) + 2 \left(\frac {\partial u}{\partial x} \frac {\partial v}{\partial x} + \frac {\partial u}{\partial y} \frac {\partial v}{\partial y}\right) + u \left(\frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}}\right) \\ & = 2 \left[ \frac {\partial v}{\partial y} \left(- \frac {\partial u}{\partial y}\right) + \frac {\partial u}{\partial y} \frac {\partial v}{\partial y} \right] = 0 \end{array}
$$

所以 uv 是调和函数.

例2.17 计算下列函数值：

(1) $\exp \left\{\frac{2 - \pi\mathrm{i}}{3}\right\}$ ; (2) $\left|\exp \left\{4 - \mathrm{i} \frac{\pi}{2}\right\}\right|$ ; (3) $\operatorname{Re}(\mathrm{e}^{k\pi\mathrm{i}})$ . 

分析 由指数函数的定义, $e^{z}=e^{x+iy}=e^{x}(\cos y+\mathrm{i}\sin y)$ , 其模 $|e^{z}|=e^{x}$ , 其实部 $\mathrm{Re}(e^{z})=e^{x}\cos y$ .

$$
\begin{array}{r l} & \exp \left\{\frac {2 - \pi \mathrm{i}}{3} \right\} = \mathrm{e} ^ {\frac {2}{3}} \left[ \cos \left(- \frac {\pi}{3}\right) + \mathrm{i} \sin \left(- \frac {\pi}{3}\right) \right] \\ & = \mathrm{e} ^ {\frac {2}{3}} \left(\cos \frac {\pi}{3} - \mathrm{i} \sin \frac {\pi}{3}\right) = \mathrm{e} ^ {\frac {2}{3}} \left(\frac {1}{2} - \mathrm{i} \frac {\sqrt {3}}{2}\right) = \frac {\mathrm{e}}{2} ^ {\frac {2}{3}} (1 - \mathrm{i} \sqrt {3}); \\ & \quad \left| \exp \left\{4 - \mathrm{i} \frac {\pi}{2} \right\} \right| = \mathrm{e} ^ {4}; \end{array}
$$

(2) 

(3) 

$$
\begin{array}{r l} \mathrm{Re} (\mathrm{e} ^ {k \pi \mathrm{i}}) & = \mathrm{Re} (\cos k \pi + \mathrm{i} \sin k \pi) \\ & = \cos k \pi = \left\{ \begin{array}{l l} 1, & k \text {为偶数} \\ - 1, & k \text {为奇数}, k = 0, \pm 1, \pm 2, \dots \end{array} \right. \end{array}
$$

例2.18 求出下列复数的辐角主值：

(1) $\mathrm{e}^{2 - \mathrm{i}}$ ; (2) $\mathrm{e}^{3 + 4\mathrm{i}}$ ; (3) $\mathrm{e}^{\mathrm{i}\alpha} - \mathrm{e}^{\mathrm{i}\beta}(0 \leqslant \beta < \alpha \leqslant 2\pi)$ . 

分析 指数函数 $e^{z}=e^{x+iy}=e^{x}(\cos y+\mathrm{i}\sin y)$ 的辐角为 $Arge^{z}=y+2k\pi, k=0,\pm1,\pm2,\cdots$ ，其主值 $arge^{z}$ 为 $Arge^{z}$ 落入区间 $(-π,\pi]$ 的一个值.

解 (1) $\operatorname{Arge}^{2 - i} = -1 + 2k\pi, \operatorname{arge}^{2 - i} = -1.$ 

(2) $\operatorname{Arge}^{3 + 4\mathrm{i}} = 4 + 2k\pi, \operatorname{arge}^{3 + 4\mathrm{i}} = 4 - 2\pi.$ 

(3) 由于

$$
\begin{array}{r l} \mathrm{e} ^ {\mathrm{i} \alpha} - \mathrm{e} ^ {\mathrm{i} \beta} & = \cos \alpha + \mathrm{i} \sin \alpha - (\cos \beta + \mathrm{i} \sin \beta) = (\cos \alpha - \cos \beta) + \mathrm{i} (\sin \alpha - \sin \beta) \\ & = - 2 \sin \frac {\alpha + \beta}{2} \sin \frac {\alpha - \beta}{2} + 2 \mathrm{i} \cos \frac {\alpha + \beta}{2} \sin \frac {\alpha - \beta}{2} \\ & = 2 \sin \frac {\alpha - \beta}{2} \left(- \sin \frac {\alpha + \beta}{2} + \mathrm{i} \cos \frac {\alpha + \beta}{2}\right) \\ & = 2 \sin \frac {\alpha - \beta}{2} \left(\cos \frac {\pi + \alpha + \beta}{2} + \mathrm{i} \sin \frac {\pi + \alpha + \beta}{2}\right) \end{array}
$$

并且由题设 $0 \leqslant \beta < \alpha \leqslant 2\pi$ ，知 $\sin \frac{\alpha - \beta}{2} \geqslant 0$ ，从而

$$
\mathrm{e} ^ {\mathrm{i} \alpha} - \mathrm{e} ^ {\mathrm{i} \beta} = 2 \sin \frac {\alpha - \beta}{2} \mathrm{e} ^ {\mathrm{i} \frac {\pi + \alpha + \beta}{2}}
$$

所以

$$
\operatorname{Arg} \left(\mathrm{e} ^ {\mathrm{i} \alpha} - \mathrm{e} ^ {\mathrm{i} \beta}\right) = \frac {\pi + \alpha + \beta}{2} + 2 k \pi
$$

当 $\alpha +\beta \leqslant \pi$ 时，

$$
\arg \left(\mathrm{e} ^ {\mathrm{i} \alpha} - \mathrm{e} ^ {\mathrm{i} \beta}\right) = \frac {\pi + \alpha + \beta}{2}
$$

当 $\alpha +\beta >\pi$ 时，

$$
\arg \left(\mathrm{e} ^ {\mathrm{i} \alpha} - \mathrm{e} ^ {\mathrm{i} \beta}\right) = \frac {\pi + \alpha + \beta}{2} - 2 \pi = \frac {\alpha + \beta - 3 \pi}{2}
$$

例2.19 计算下列函数值：

(1) Lni; (2) $\ln(2-\mathrm{i}\sqrt{2})$ ; (3) $\ln\left(-\frac{1}{2}-\mathrm{i}\frac{\sqrt{3}}{2}\right)$ . 

解 （1） $Lni = lni + i2k\pi, k = 0, \pm 1, \pm 2, \cdots$ ，而 $lni = lni |i| + iargi = i \frac{\pi}{2}$ ，故

$$
\mathrm{Lni} = \mathrm{i} \left(\frac {\pi}{2} + 2 k \pi\right) = \mathrm{i} \pi \left(\frac {1}{2} + 2 k\right), k = 0, \pm 1, \pm 2, \dots
$$

$$
\begin{array}{r l} \mathrm{Ln} (2 - \mathrm{i} \sqrt {2}) & = \ln (2 - \mathrm{i} \sqrt {2}) + \mathrm{i} 2 k \pi \\ & = \ln | 2 - \mathrm{i} \sqrt {2} | + \mathrm{i} \arg (2 - \mathrm{i} \sqrt {2}) + \mathrm{i} 2 k \pi = \ln \sqrt {6} + \mathrm{i} \left(- \frac {\pi}{4} + 2 k \pi\right) \\ & = \frac {1}{2} \ln 6 + \mathrm{i} \pi \left(2 k - \frac {1}{4}\right), k = 0, \pm 1, \pm 2, \dots \end{array} \tag {2}
$$

$$
\begin{array}{r l} \ln \left(- \frac {1}{2} - \mathrm{i} \frac {\sqrt {3}}{2}\right) & = \ln \left| - \frac {1}{2} - \mathrm{i} \frac {\sqrt {3}}{2} \right| + \mathrm{i} \arg \left(- \frac {1}{2} - \mathrm{i} \frac {\sqrt {3}}{2}\right) \\ & = \ln 1 + \mathrm{i} \left(\arctan \frac {- \frac {\sqrt {3}}{2}}{- \frac {1}{2}} - \pi\right) \\ & = \mathrm{i} (\arctan \sqrt {3} - \pi) = \mathrm{i} \left(\frac {\pi}{3} - \pi\right) = - \mathrm{i} \frac {2 \pi}{3} \end{array} \tag {3}
$$

例2.20 计算下列函数值：

(1) $3^{\mathrm{i}}$ (2) $(1 + \mathrm{i})^{\mathrm{i}}$ (3) $(3 + 4\mathrm{i})^{1 + \mathrm{i}}$ (4) $(-3)^{\sqrt{5}}$ 

解 (1) $3^{\mathrm{i}} = \mathrm{e}^{\mathrm{i}\mathrm{Ln}3}$ , 而 $\mathrm{Ln}3 = \ln |3| + \mathrm{i}(\arg 3 + 2k\pi) = \ln 3 + \mathrm{i}2k\pi$ , 故

$$
3 ^ {i} = \mathrm{e} ^ {\mathrm{i} (\ln 3 + \mathrm{i} 2 k \pi)} = \mathrm{e} ^ {- 2 k \pi} \mathrm{e} ^ {\mathrm{i} \ln 3} = \mathrm{e} ^ {- 2 k \pi} (\cos \ln 3 + \mathrm{i} \sin \ln 3), k = 0, \pm 1, \pm 2, \dots
$$

$$
\begin{array}{r l} (2) (1 + \mathrm{i}) ^ {\mathrm{i}} & = \mathrm{e} ^ {\mathrm{i} \mathrm{Ln} (1 + \mathrm{i})} = \mathrm{e} ^ {\mathrm{i} [ \ln (1 + \mathrm{i}) + \mathrm{i} 2 k \pi ]} \\ & = \mathrm{e} ^ {\mathrm{i} [ \ln | 1 + \mathrm{i} | + \mathrm{i} \arg (1 + \mathrm{i}) + \mathrm{i} 2 k \pi ]} = \mathrm{e} ^ {- (\frac {\pi}{4} + 2 k \pi)} \mathrm{e} ^ {\mathrm{i} \frac {\ln 2}{2}} \\ & = \mathrm{e} ^ {- (\frac {\pi}{4} + 2 k \pi)} (\cos \frac {\ln 2}{2} + \mathrm{i} \sin \frac {\ln 2}{2}), k = 0, \pm 1, \pm 2, \dots \end{array}
$$

$$
\begin{array}{r l} (3 + 4 \mathrm{i}) ^ {1 + \mathrm{i}} & = \mathrm{e} ^ {(1 + \mathrm{i}) \ln (3 + 4 \mathrm{i})} = \mathrm{e} ^ {(1 + \mathrm{i}) (\ln 5 + \mathrm{i} \arctan \frac {4}{3} + \mathrm{i} 2 k \pi)} \\ & = \mathrm{e} ^ {\ln 5 - \arctan \frac {4}{3} - 2 k \pi} \mathrm{e} ^ {\mathrm{i} (\ln 5 + \arctan \frac {4}{3} + 2 k \pi)} \end{array}
$$

$$
= 5 \mathrm{e} ^ {- \left(\arctan \frac {4}{3} + 2 k \pi\right)} \left[ \begin{array}{c} \cos \left(\ln 5 + \arctan \frac {4}{3} + 2 k \pi\right) \\ + \mathrm{i} \sin \left(\ln 5 + \arctan \frac {4}{3} + 2 k \pi\right) \end{array} \right],   k = 0, \pm 1, \pm 2, \dots\tag{4}
$$

$$
\begin{array}{r l} (- 3) ^ {\sqrt {5}} & = \mathrm{e} ^ {\sqrt {5} \ln (- 3)} = \mathrm{e} ^ {\sqrt {5} (\ln | - 3 | + \mathrm{i} \arg (- 3) + \mathrm{i} 2 k \pi)} = \mathrm{e} ^ {\sqrt {5} \ln 3} \mathrm{e} ^ {\mathrm{i} \pi (1 + 2 k) \sqrt {5}} \\ & = 3 ^ {\sqrt {5}} [ \cos \pi (1 + 2 k) \sqrt {5} + \mathrm{i} \sin \pi (1 + 2 k) \sqrt {5} ] \quad k = 0, \pm 1, \pm 2, \dots \end{array}
$$

例2.21 计算下列函数值：

(1) $\cos (\pi +5\mathrm{i})$ ； (2） $\left|\sin (1 + \mathrm{i})\right|^2$ ； (3） $\tan (3 - \mathrm{i})$ 

解

$$
\begin{array}{r l} \cos (\pi + 5 \mathrm{i}) & = \frac {\mathrm{e} ^ {(\pi + 5 \mathrm{i}) \mathrm{i}} + \mathrm{e} ^ {- (\pi + 5 \mathrm{i}) \mathrm{i}}}{2} = \frac {1}{2} (\mathrm{e} ^ {\pi \mathrm{i}} \mathrm{e} ^ {- 5} + \mathrm{e} ^ {- \pi \mathrm{i}} \mathrm{e} ^ {5}) \\ & = \frac {1}{2} [ \mathrm{e} ^ {- 5} (\cos \pi + \mathrm{i} \sin \pi) + \mathrm{e} ^ {5} (\cos \pi - \mathrm{i} \sin \pi) ] \\ & = - \frac {\mathrm{e} ^ {5} + \mathrm{e} ^ {- 5}}{2} = - \text {ch5} \end{array}
$$

(2) 

$$
\begin{array}{r l} \sin (1 + i) & = \frac {1}{2 i} \left[ e ^ {i (1 + i)} - e ^ {- i (1 + i)} \right] = - \frac {i}{2} \left(e ^ {- 1} e ^ {i} - e e ^ {- i}\right) \\ & = - \frac {i}{2} \left[ e ^ {- 1} (\cos 1 + i \sin 1) - e (\cos 1 - i \sin 1) \right] \\ & = \sin 1 \frac {e + e ^ {- 1}}{2} + i \cos 1 \frac {e - e ^ {- 1}}{2} = \sin 1 c h 1 + i \cos 1 s h 1, \\ & | \sin (1 + i) | ^ {2} = \sin^ {2} 1 c h ^ {2} 1 + \cos^ {2} 1 s h ^ {2} 1 \\ & = \sin^ {2} 1 (c h ^ {2} 1 - s h ^ {2} 1) + s h ^ {2} 1 (\cos^ {2} 1 + \sin^ {2} 1) \\ & = \sin^ {2} 1 + s h ^ {2} 1 \end{array}
$$

$$
\begin{array}{r l} \tan (3 - i) & = \frac {\sin (3 - i)}{\cos (3 - i)} = \frac {\sin 3 \cos i - \cos 3 \sin i}{\cos 3 \cos i + \sin 3 \sin i} = \frac {\sin 3 \operatorname{ch} 1 + \operatorname{icos} 3 \operatorname{sh} 1}{\cos 3 \operatorname{ch} 1 - \operatorname{isin} 3 \operatorname{sh} 1} \\ & = \frac {1}{2} \frac {\sin 6 - \operatorname{ish} 2 x}{\cos^ {2} 3 \operatorname{ch} ^ {2} 1 + \sin^ {2} 3 \operatorname{sh} ^ {2} 1} = \frac {1}{2} \frac {\sin 6 - \operatorname{ish} 2 x}{\cos^ {2} 3 \operatorname{ch} ^ {2} 1 + (1 - \cos^ {2} 3) \operatorname{sh} ^ {2} 1} \\ & = \frac {1}{2} \frac {\sin 6 - \operatorname{ish} 2 x}{\cos^ {2} 3 + \operatorname{sh} ^ {2} 1} = \frac {\sin 6}{2 (\cos^ {2} 3 + \operatorname{sh} ^ {2} 1)} - i \frac {\operatorname{sh} 2 x}{2 (\cos^ {2} 3 + \operatorname{sh} ^ {2} 1)} \end{array}
$$

例2.22 计算下列函数值：

(1) Arcsin3; (2) Arctan $\frac{\mathrm{i}}{3}$ ; (3) Arthi. 

解

$$
\begin{array}{r l} \operatorname{Arcsin} 3 & = - \mathrm{iLn} (3 \mathrm{i} + \sqrt {1 - 3 ^ {2}}) = - \mathrm{iLn} [ (3 \pm 2 \sqrt {2}) \mathrm{i} ] \\ & = - \mathrm{i} \left[ \ln (3 \pm 2 \sqrt {2}) + \mathrm{i} \left(\frac {\pi}{2} + 2 k \pi\right) \right] \\ & = \left(\frac {\pi}{2} + 2 k \pi\right) - \mathrm{iln} (3 \pm 2 \sqrt {2}) \quad k = 0, \pm 1, \pm 2, \dots \end{array}
$$

(2) 

$$
\mathrm{Arctan} \frac {\mathrm{i}}{3} = \frac {1}{2 \mathrm{i}} \mathrm{Ln} \frac {1 + \mathrm{i} \left(\frac {\mathrm{i}}{3}\right)}{1 - \mathrm{i} \left(\frac {\mathrm{i}}{3}\right)} = \frac {1}{2 \mathrm{i}} \mathrm{Ln} \frac {1 - \frac {1}{3}}{1 + \frac {1}{3}}
$$

$$
\begin{array}{l} = \frac {1}{2 \mathrm{i}} \mathrm{Ln} \frac {1}{2} = - \frac {\mathrm{i}}{2} \left(\ln \frac {1}{2} + \mathrm{i} 2 k \pi\right) \\ = k \pi + \frac {\mathrm{i}}{2} \ln 2, \quad k = 0, \pm 1, \pm 2, \dots \end{array}
$$

(3) 

$$
\begin{array}{r l} \mathrm{Arthi} & = \frac {1}{2} \mathrm{Ln} \frac {1 + \mathrm{i}}{1 - \mathrm{i}} = \frac {1}{2} \mathrm{Lni} = \frac {1}{2} \mathrm{i} \left(\frac {\pi}{2} + 2 k \pi\right) \\ & = \left(\frac {\pi}{4} + k \pi\right) \mathrm{i}, \quad k = 0, \pm 1, \pm 2, \dots \end{array}
$$

例2.23 解方程：

(1) $1 + e^{z} = 0$ ; (2) $\sin z - \cos z = 2$ ; (3) $\operatorname{sh} z = \sqrt{2} i$ . 

分析 解初等函数的方程,首先是将方程进行恒等变形,使之易于化为指数或对数形式;其次是解方程的过程中,常常要通过比较等式两端的实部、虚部,建立一组关于变量 x,y 的新方程来求解.在求解的过程中,要特别注意解的多值性.

解（1）原方程等价于 $\mathrm{e}^z = -1$ ，推出 $z = \mathrm{Ln}(-1) = \ln | - 1| + \mathrm{i}[\arg (-1) + 2k\pi ] = \mathrm{i}(2k + 1)\pi ,k = 0,\pm 1,\pm 2,\dots$ 

(2) 由于

$$
\sin z - \cos z = \sqrt {2} \left(\sin z \cos \frac {\pi}{4} - \cos z \sin \frac {\pi}{4}\right) = \sqrt {2} \sin \left(z - \frac {\pi}{4}\right)
$$

所以原方程 $\sin z - \cos z = 2$ 等价于

$$
\sin \left(z - {\frac {\pi}{4}}\right) = {\sqrt {2}} \quad {\text {或}} \quad z - {\frac {\pi}{4}} = \operatorname{Arcsin} {\sqrt {2}}
$$

再由 $\operatorname{Arcsin} z = -\mathrm{iLn}(\mathrm{i}z + \sqrt{1 - z^2})$ ，可知

$$
\begin{array}{r l} z & = \frac {\pi}{4} + \operatorname{Arcsin} \sqrt {2} = \frac {\pi}{4} - \mathrm{iLn} (\sqrt {2} \mathrm{i} \pm \mathrm{i}) \\ & = \frac {\pi}{4} - \mathrm{i} \left[ \ln | \sqrt {2} \mathrm{i} \pm \mathrm{i} | + \mathrm{i} \left(\frac {\pi}{2} + 2 k \pi\right) \right] \\ & = \frac {3 \pi}{4} + 2 k \pi - \mathrm{i} \ln (\sqrt {2} \pm 1), k = 0, \pm 1, \pm 2, \dots \end{array}
$$

(3) 根据双曲函数与三角函数之间的关系

$$
\mathrm{sh} z = \mathrm{sh} x \cos y + \mathrm{ich} x \sin y = \sqrt {2} \mathrm{i}
$$

比较等式两端的实、虚部，建立方程组

$$
\left\{ \begin{array}{l} \operatorname{sh} x \cos y = 0 \\ \operatorname{ch} x \sin y = \sqrt {2} \end{array} \right.\tag{*}
$$

( * * ) 

由方程 $(\ast)$ 知 $\operatorname{sh} x = 0$ 或 $\cos y = 0$ ，但由 $\operatorname{sh} x = 0$ 或 $x = 0$ 代入方程 $(\ast \ast)$ ，得 $\sin y = \sqrt{2}$ ，这是不可能的；而当 $\cos y = 0$ 时 $y = k\pi + \frac{\pi}{2}, k = 0, \pm 1, \pm 2, \dots$ ，代入方程 $(\ast \ast)$ 得 $\operatorname{ch} x = (-1)^k \sqrt{2}$ . 由于 $\operatorname{ch} x > 0, k$ 只能取 $0, \pm 2, \pm 4, \dots$ . 即 $\operatorname{ch} x = \frac{\mathrm{e}^x + \mathrm{e}^{-x}}{2} = \sqrt{2}$ ，于是可解得 $x = \ln (\sqrt{2} \pm 1)$ ，故原方程 $\operatorname{sh} z = \sqrt{2}\mathrm{i}$ 的解为

$$
z = \ln (\sqrt {2} \pm 1) + \mathrm{i} \left(k \pi + \frac {\pi}{2}\right), k = 0, \pm 1, \pm 2, \dots
$$

## 例2.24 证明：

(1) $\sin z = -\mathrm{ishiz}$ ; (2) $\cos z = \mathrm{chiz}$ ; 

(3) $\tan z = -\mathrm{i}\theta \mathrm{h}i z$ (4) $\sin i z = \mathrm{i} s h z$ 

(5) $\cos i z = \operatorname{ch} z$ ; (6) $\tan i z = \operatorname{ith} z$ ; 

(7) $\mathrm{ch}^2 z - \mathrm{sh}^2 z = 1$ ; (8) $\mathrm{sh}^2 z + \mathrm{ch}^2 z = \mathrm{ch}^2 z$ ; 

(9) $\mathrm{sh}(z_1 + z_2) = \mathrm{sh}z_1\mathrm{ch}z_2 + \mathrm{ch}z_1\mathrm{sh}z_2;$ 

(10) $\operatorname{ch}(z_1 + z_2) = \operatorname{ch}z_1\operatorname{ch}z_2 + \operatorname{sh}z_1\operatorname{sh}z_2.$ 

证 (1) $\sin z = \frac{\mathrm{e}^{\mathrm{i}z} - \mathrm{e}^{-\mathrm{i}z}}{2\mathrm{i}} = -\mathrm{i}\frac{\mathrm{e}^{\mathrm{i}z} - \mathrm{e}^{-\mathrm{i}z}}{2} = -\mathrm{ishiz};$ 

(2) $\cos z = \frac{\mathrm{e}^{\mathrm{i}z} + \mathrm{e}^{-\mathrm{i}z}}{2} = \operatorname{chi}z;$ 

(3) $\tan z = \frac{\sin z}{\cos z} = \frac{1}{i}\frac{e^{iz} - e^{-iz}}{e^{iz} + e^{-iz}} = -i\left[\left(\frac{e^{iz} - e^{-iz}}{2}\right) / \left(\frac{e^{iz} + e^{-iz}}{2}\right)\right]$ $= -i\frac{\mathrm{shiz}}{\mathrm{chi}z} = -\mathrm{i}\mathrm{thiz};$ 

(4) $\sin i z = \frac{e^{i\cdot iz} - e^{-i\cdot iz}}{2i} = i\frac{e^z - e^{-z}}{2} = \mathrm{ish}z;$ 

(5) $\cos i z = \frac{e^{i\cdot iz} + e^{-i\cdot iz}}{2} = \frac{e^z + e^{-z}}{2} = chz;$ 

(6) $\tan i z = \frac{\sin i z}{\cos i z} = \frac{\operatorname{ish} z}{\operatorname{ch} z} = \operatorname{ith} z;$ 

(7) $\mathrm{ch}^2 z - \mathrm{sh}^2 z = \left(\frac{\mathrm{e}^z + \mathrm{e}^{-z}}{2}\right)^2 -\left(\frac{\mathrm{e}^z - \mathrm{e}^{-z}}{2}\right)^2 = \frac{\mathrm{e}^{2z} + 2 + \mathrm{e}^{-2z}}{4} -\frac{\mathrm{e}^{2z} - 2 + \mathrm{e}^{-2z}}{4}$ $= 1$ 

(8) $\mathrm{sh}^2 z + \mathrm{ch}^2 z = \left(\frac{\mathrm{e}^z - \mathrm{e}^{-z}}{2}\right)^2 +\left(\frac{\mathrm{e}^z + \mathrm{e}^{-z}}{2}\right)^2 = \frac{\mathrm{e}^{2z} - 2 + \mathrm{e}^{-2z}}{4} +\frac{\mathrm{e}^{2z} + 2 + \mathrm{e}^{-2z}}{4}$ $= \frac{\mathrm{e}^{2z} + \mathrm{e}^{-2z}}{2} = \mathrm{ch}^2 z;$ 

$$
\mathrm{sh} z _ {1} \mathrm{ch} z _ {2} + \mathrm{ch} z _ {1} \mathrm{sh} z _ {2} = \frac {\mathrm{e} ^ {z _ {1}} - \mathrm{e} ^ {- z _ {1}}}{2} \frac {\mathrm{e} ^ {z _ {2}} + \mathrm{e} ^ {- z _ {2}}}{2} + \frac {\mathrm{e} ^ {z _ {1}} + \mathrm{e} ^ {- z _ {1}}}{2} \frac {\mathrm{e} ^ {z _ {2}} - \mathrm{e} ^ {- z _ {2}}}{2}
$$

$$
= \frac {1}{4} \left(\mathrm{e} ^ {z _ {1} + z _ {2}} + \mathrm{e} ^ {z _ {1} - z _ {2}} - \mathrm{e} ^ {- z _ {1} + z _ {2}} - \mathrm{e} ^ {- z _ {1} - z _ {2}} + \mathrm{e} ^ {z _ {1} + z _ {2}} - \mathrm{e} ^ {z _ {1} - z _ {2}} + \mathrm{e} ^ {- z _ {1} + z _ {2}} - \mathrm{e} ^ {- z _ {1} - z _ {2}}\right)
$$

$$
= \frac {1}{4} \left[ 2 \mathrm{e} ^ {z _ {1} + z _ {2}} - 2 \mathrm{e} ^ {- (z _ {1} + z _ {2})} \right] = \frac {\mathrm{e} ^ {z _ {1} + z _ {2}} - \mathrm{e} ^ {- (z _ {1} + z _ {2})}}{2} = \operatorname{sh} (z _ {1} + z _ {2});
$$

(10) $\mathrm{ch}z_{1}\mathrm{ch}z_{2} + \mathrm{sh}z_{1}\mathrm{sh}z_{2} = \frac{\mathrm{e}^{z_1} + \mathrm{e}^{-z_1}}{2}\frac{\mathrm{e}^{z_2} + \mathrm{e}^{-z_2}}{2} +\frac{\mathrm{e}^{z_1} - \mathrm{e}^{-z_1}}{2}\frac{\mathrm{e}^{z_2} - \mathrm{e}^{-z_2}}{2}$ 

$$
= \frac {1}{4} \left(\mathrm{e} ^ {z _ {1} + z _ {2}} + \mathrm{e} ^ {z _ {1} - z _ {2}} + \mathrm{e} ^ {- z _ {1} + z _ {2}} + \mathrm{e} ^ {- z _ {1} - z _ {2}} + \mathrm{e} ^ {z _ {1} + z _ {2}} - \mathrm{e} ^ {z _ {1} - z _ {2}} - \mathrm{e} ^ {- z _ {1} + z _ {2}} + \mathrm{e} ^ {- z _ {1} - z _ {2}}\right)
$$

$$
= \frac {1}{4} \left[ 2 \mathrm{e} ^ {z _ {1} + z _ {2}} + 2 \mathrm{e} ^ {- (z _ {1} + z _ {2})} \right] = \frac {\mathrm{e} ^ {z _ {1} + z _ {2}} + \mathrm{e} ^ {- (z _ {1} + z _ {2})}}{2} = \operatorname{ch} (z _ {1} + z _ {2}).
$$

例2.25 已知平面流速场的复势 $f(z)$ 为：

(1) $\frac{1}{z^2}$ ; (2) $(z + i)^3$ ; (3) $m \ln z$ . 

求流动的速度及流线和等势线方程.

解 (1) $f(z) = \frac{1}{z^2} = \frac{1}{(x + \mathrm{i}y)^2} = \frac{1}{x^2 - y^2 + \mathrm{i}2xy} = \frac{x^2 - y^2}{(x^2 + y^2)^2} -\mathrm{i}\frac{2xy}{(x^2 + y^2)^2}$ 

$$
f ^ {\prime} (z) = - \frac {2}{z ^ {3}}
$$

故流速

$$
v = \overline {{f ^ {\prime} (z)}} = \overline {{\left(- \frac {2}{z ^ {3}}\right)}} = - \frac {2}{\bar {z} ^ {3}}
$$

流函数为

$$
\psi (x, y) = - \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}},
$$

流线方程为 $\frac{xy}{(x^2 + y^2)^2} = C_1$ ，势函数 $\varphi(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2}$ ，等势线方程 $\frac{x^2 - y^2}{(x^2 + y^2)^2} = C_2$ .

(2) 

$$
\begin{array}{r l} f (z) = (z + \mathrm{i}) ^ {3} & = [ x + \mathrm{i} (y + 1) ] ^ {3} \\ & = [ x ^ {2} - (y + 1) ^ {2} + \mathrm{i} 2 x (y + 1) ] [ x + \mathrm{i} (y + 1) ] \\ & = x ^ {3} - 3 x (y + 1) ^ {2} + \mathrm{i} [ 3 x ^ {2} (y + 1) - (y + 1) ^ {3} ] \end{array}
$$

$$
f ^ {\prime} (z) = 3 (z + \mathrm{i}) ^ {2} = 3 [ x ^ {2} - (y + 1) ^ {2} + \mathrm{i} 2 x (y + 1) ]
$$

所以，流速为 $v = \overline{f'(z)} = 3[x^2 - (y + 1)^2 - \mathrm{i}2x(y + 1)]$ ，流函数为 $\psi(x, y) = 3x^2 (y + 1) - (y + 1)^3$ ，流线方程为 $3x^{2}(y + 1) - (y + 1)^{3} = C_{1}$ ，势函数为 $\varphi(x, y) = x^3 - 3x(y + 1)^2$ ，等势线方程为 $x^{3} - 3x(y + 1)^{2} = C_{2}$ .

(3) 

$$
f (z) = m \ln z = \frac {m}{2} \ln (x ^ {2} + y ^ {2}) + \mathrm{i} m \arg (x + \mathrm{i} y)
$$

$$
f ^ {\prime} (z) = \frac {m}{z} = \frac {m (x - \mathrm{i} y)}{x ^ {2} + y ^ {2}}
$$

所以，流速为

$$
v = \overline {{{f ^ {\prime} (z)}}} = \overline {{{\left(\frac {m}{z}\right)}}} = \frac {m}{\bar {z}} = \frac {m x}{x ^ {2} + y ^ {2}} + i \frac {m y}{x ^ {2} + y ^ {2}},
$$

流函数 $\psi(x, y) = m\arg(x + iy)$ , 流线方程为 $m\arg(x + iy) = C_1$ , 势函数为 $\varphi(x, y) = \frac{m}{2}\ln(x^2 + y^2)$ , 等势线方程为 $x^2 + y^2 = C_2 (>0)$ .

可见流线 $\text{marg}(x + iy) = C_1$ 是从原点出发的射线；等势线 $x^2 + y^2 = C_2$ 是以原点为圆心的圆（见图 2.1）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/e22c3cb8fc97e476e9ee400d27c8b0315a078cfb21aac9d4cdde9446855dd9b6.jpg)



图2.1


例2.26 已知静电场的复势为 $f(z) = \frac{\mathrm{i}}{z}$ ，求力线、等势线和场强向量. 解 $f(z) = \frac{\mathrm{i}}{z} = \frac{y}{x^2 + y^2} + \mathrm{i}\frac{x}{x^2 + y^2}$ 

所以，力线为 $\frac{y}{x^2 + y^2} = C_1$ ，即圆 $x^{2} + \left(y - \frac{1}{2C_{1}}\right)^{2} = \left(\frac{1}{2C_{1}}\right)^{2}$ ，等势线为 $\frac{x}{x^2 + y^2} = C_2$ 即圆 $\left(x - \frac{1}{2C_2}\right)^2 +y^2 = \left(\frac{1}{2C_2}\right)^2$ ，场强向量 $E = -\mathrm{i}\overline{f'(z)} = -\mathrm{i}\overline{\left(-\frac{\mathrm{i}}{z^2}\right)} = \frac{1}{\overline{z}^2} =$ $\frac{1}{x^2 - y^2 - \mathrm{i}2xy} = \frac{x^2 - y^2}{(x^2 + y^2)^2} +\mathrm{i}\frac{2xy}{(x^2 + y^2)^2}.$ 

## 三、测试题

1. 单项选择题.

(1) 函数 $w = f(z) = u + \mathrm{i}v$ 在点 $z_{0}$ 处可导的充要条件是( ).  
A. u, v 在点 $z_{0}$ 处有偏导数；  
B. u, v 在点 $z_{0}$ 处可微；  
C. u, v 在点 $z_{0}$ 处满足 C-R 条件；  
D. u, v 在点 $z_{0}$ 处可微，且满足 C-R 条件.

(2) 设 $w = \mathrm{Ln}z$ 是对数函数, 则下列命题正确的是 ( ).  
A. $\mathrm{Ln}z^n = n\mathrm{Ln}z;$ B. $\mathrm{Ln}z_1z_2 = \mathrm{Ln}z_1 + \mathrm{Ln}z_2;$ C. 因为 $z = x$ 是实常数, 所以 $\mathrm{Ln}z = \mathrm{Ln}x = \ln x;$ D. $\mathrm{Ln}z^{\frac{1}{n}} = \frac{1}{n}\ln z.$ 

(3) 函数 $w = f(z) = u + \mathrm{i}v$ 在点 $z_{0}$ 处解析，则命题（）不成立.
A. u, v 仅在点 $z_{0}$ 处可微且满足 C-R 条件；
B. 存在点 $z_{0}$ 的某一邻域 $\bigcup(z_{0})$ , u, v 在 $\bigcup(z_{0})$ 内满足 C-R 条件；
C. u, v 在 $\bigcup(z_{0})$ 内可微；
D. B 与 C 同时成立.

(4) 函数 $w = f(z) = u + \mathrm{i}v$ 在区域 D 内可导的充要条件是( ).  
A. 在 D 内存在某点 $z_{0}, f(z)$ 在点 $z_{0}$ 处解析；  
B. u, v 在 D 内有偏导数；  
C. u, v 在 D 内满足 C-R 条件；  
D. $f(z)$ 在 D 内解析.

(5) 函数 $w = f(z) = u + \mathrm{i}v$ 的实、虚部 u, v 在区域 D 内有一阶连续的偏导数，则 ( ). A. u, v 在 D 内满足 C-R 条件； B. $f(z)$ 在 D 内连续； C. $f(z)$ 在 D 内可导； D. $f(z)$ 在 D 内解析.

(6) 函数 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ 解析，则下列命题中错误的是()。
A. u, v 均为调和函数； B. v 是 u 的共轭调和函数；
C. u 是 v 的共轭调和函数； D. -u 是 v 的共轭调和函数.

(7) 设函数 $f(z)$ 在区域 D 内解析，则与 $f(z) \equiv$ 常数不等价的命题是（）.
A. $f'(z) \equiv 0;$ B. $\operatorname{Ref}(z) \equiv \operatorname{I}_{\mathrm{m}} f(z) \equiv$ 常数；
C. $\overline{f(z)}$ 解析；D. $|f(z)| \equiv$ 常数.

(8) 设函数 $f(z)=u+\mathrm{i}v$ 在区域 D 内解析, 下列等式中错误的是 ( ) .
A. $f'(z)=\frac{\partial u}{\partial x}+\mathrm{i}\frac{\partial v}{\partial x};$ B. $f'(z)=\frac{\partial v}{\partial y}+\mathrm{i}\frac{\partial v}{\partial x};$ C. $f'(z)=\frac{\partial u}{\partial y}+\mathrm{i}\frac{\partial v}{\partial y};$ D. $f'(z)=\frac{\partial u}{\partial x}-\mathrm{i}\frac{\partial u}{\partial y}.$ 

(9) 下面论断中正确的是( ).  
A. 对于任意的复数 $z(\neq 0, \infty), \ln |z| = \ln |z|$ ;  
B. 对于任意的复数 $z(\neq \infty), |\cos z| \leqslant 1$ ;  
C. 对于任意的复数 $z(\neq \infty), e^z > 0$ ;  
D. 当 $C$ 为整数时，有 $(A^B)^C = a^{bC}$ .

(10) 下列关系中不正确的是( ).  
A. $\overline{\mathrm{Ln}z} = \mathrm{Ln}\bar{z}$ ; B. $\overline{\sin z} = \sin \bar{z}$ ; C. $\overline{\cos z} = \cos \bar{z}$ ; D. $\overline{\mathrm{e}^z} = \mathrm{e}^{\bar{z}}$ .

(11) 设函数 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内解析, 则 $u, v$ 的雅可比(Jacobi)行列式 $\frac{\partial(u, v)}{\partial(x, y)} = \begin{vmatrix} \frac{\partial u}{\partial x} & \frac{\partial u}{\partial y} \\ \frac{\partial v}{\partial x} & \frac{\partial v}{\partial y} \end{vmatrix} = (\quad)$ . A. $|f'(z)|$ ; B. $-|f'(z)|$ ; C. $|f'(z)|^2$ ; D. $-|f'(z)|^2$ .

(12) 设 $f(z) = \varphi(x, y) + i\psi(x, y)$ 是某一平面流速场的复势，则该流速场的势函数是（ ）.

8. 解方程 $e^{z}-1-\sqrt{3}i=0$ .

9. 若函数 $\varphi(x, y)$ 和 $\psi(x, y)$ 都具有二阶连续偏导数，且满足拉普拉斯方程，而令 $s = \varphi_y' - \psi_x'$ ， $t = \varphi_x' + \psi_y'$ ，则 $s + \mathrm{i}t$ 是 $z = x + \mathrm{i}y$ 的解析函数。

10. 设 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 为 $z = x + \mathrm{i}y$ 的解析函数，且已知 $xu(x, y) - yv(x, y) + x^2 - y^2 = 0$ ，求函数 $f(z)$ .

## 四、测试题解答

1. 单项选择题.

(1)D (2)B (3)A (4)D (5)B (6)C (7)B (8)C (9)D (10)A (11)C (12)A 

提示或解答 (1)根据函数可导的充要条件应选择D.

(2) 若取 $n = 2$ , 则 $\mathrm{Ln}z^2 = \mathrm{Ln}|z|^2 + \mathrm{i}(2\arg z + 2k\pi), 2\mathrm{Ln}z = 2\ln |z| + \mathrm{i}(2\arg z + 4k\pi), k = 0, \pm 1, \dots$ , 显然 $\mathrm{Ln}z^2$ 的可取值比 $2\mathrm{Ln}z$ 的可取值多些, 故 A 选项是错误的; 因为 $z = x \in \mathbb{R}, \mathrm{Ln}z = \mathrm{Ln}x = \ln |x| + \mathrm{i}(\arg x + 2k\pi), k = 0, \pm 1, \pm 2, \dots, \mathrm{ln}x = \mathrm{Ln}|x| + \mathrm{i}(\arg x)$ , 可见 $\mathrm{Ln}x$ 的可取值比 $\ln x$ 要多, 故 C 选项是错误的. 若取 $n = 2$ , 则 $\mathrm{Ln}\sqrt{z} = \frac{1}{2}\mathrm{Ln}|z| + \mathrm{i}\left(\frac{\arg z}{2} + 2k\pi\right), \frac{1}{2}\mathrm{Ln}z = \frac{1}{2}\ln |z| + \mathrm{i}\left(\frac{\arg z}{2} + k\pi\right), k = 0, \pm 1, \dots$ , 可见 $\frac{1}{2}\mathrm{Ln}z$ 的可取值比 $2\mathrm{Ln}z$ 的可取值要多些, 故 D 选项是错误的. 根据对数函数的运算性质, 知 B 选项是正确的.

(3) 根据在点 $z_0$ 处解析, 一定存在点 $z_0$ 的某一邻域 $\bigcup (z_0)$ , 使得 $u, v$ 在 $\bigcup (z_0)$ 内可微且满足 C-R 条件. 而不是仅在点 $z_0$ 处有此性质. 故应选择 A.

(4) 函数在区域 D 内可导等价于它在区域 D 内解析, 故应选择 D.

(5) 函数 $w = f(z) = u + \mathrm{i}v$ 的实、虚部 $u, v$ 在 $D$ 内有一阶连续的偏导数，可知 $u, v$ 在 $D$ 内可微，从而 $u, v$ 在 $D$ 内连续，于是函数 $w = f(z) = u + \mathrm{i}v$ 在 $D$ 内连续，故应选择 B.

(6) 根据共轭调和函数的定义, 由 $-f(z) = -\mathrm{i}u + v$ 解析, 知 $-u$ 是 $v$ 的共轭调和函数, 故应选择 D.

(7) $f(z)\equiv C = C_{1} + \mathrm{i}C_{2},C_{1},C_{2}\in \mathbb{R}$ ，这里 $C_1$ 与 $C_2$ 未必恒等，故应选择B.

(8) 函数 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内解析，则 $\forall z \in D$ ，

$$
\begin{array}{r l}f ^ {\prime} (z)&= \lim _ {\Delta x \rightarrow 0} \frac {f (z + \Delta x) - f (z)}{\Delta x}\\&= \lim _ {\Delta x \rightarrow 0} \frac {[ u (x + \Delta x , y) - u (x , y) ] + i [ v (x + \Delta x , y) - v (x , y) ]}{\Delta x}\\&= \lim _ {\Delta x \rightarrow 0} \frac {u (x + \Delta x , y) - u (x , y)}{\Delta x} + i \lim _ {\Delta x \rightarrow 0} \frac {v (x + \Delta x , y) - v (x , y)}{\Delta x}\end{array}
$$

$$
= \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x}
$$

可见 A 是正确的. 再由 C-R 条件, 有

$$
f ^ {\prime} (z) = \frac {\partial v}{\partial y} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial u}{\partial x} - \mathrm{i} \frac {\partial u}{\partial y}
$$

知 B, D 也是正确的. 故应选择 C, 事实上

$$
f ^ {\prime} (z) = \frac {\partial v}{\partial y} - \mathrm{i} \frac {\partial u}{\partial y}
$$

而

$$
\mathrm{i} f ^ {\prime} (z) = \mathrm{i} \left(\frac {\partial v}{\partial y} - \mathrm{i} \frac {\partial u}{\partial y}\right) = \frac {\partial u}{\partial y} + \mathrm{i} \frac {\partial v}{\partial y}
$$

(9) 由于当 $z \neq 0$ 时, $\ln |z| = \ln |z| + i2k\pi \neq \ln |z|$ ( $k = 0, \pm 1, \pm 2, \dots$ ), 故 A 是错误的; 注意到 $\cos i = \frac{e^{i \cdot i} + e^{-i \cdot i}}{2} = \frac{e^{-1} + e}{2} \approx 1.5471$ , 所以 $|\cos i| > 1$ , 故 B 是错误的; 若取 $z = i, e^i = \cos 1 + i\sin 1$ 为一复数, 而复数不能比较大小, 故 C 也是错误的; 当 C 为整数时,

若 $C \in Z^{+}$ 时， $(A^{B})^{C} = \underbrace{A^{B} A^{B} \cdots A^{B}}_{C \text{个}} = A^{BC}$ ;

若 $C \in Z^{-}$ 时， $(A^{B})^{C} = \frac{1}{(A^{B})^{-C}} = \underbrace{\frac{1}{A^{B}A^{B}\cdots A^{B}}}_{-C\text{个}} = \frac{1}{A^{-BC}} = \frac{1}{a^{-(CB)}} = A^{BC}$ . 总之
此时有 $(A^{B})^{C}=A^{BC}$ ，故应选择D.

(10) 由于 $\overline{\mathrm{Ln}z} = \overline{\ln |z| + \mathrm{i}(\arg z + 2k\pi)} = \ln |z| - \mathrm{i}(\arg z + 2k\pi), k = 0, \pm 1, \pm 2, \dots, \ln \bar{z} = \mathrm{Ln}|\bar{z}| + \mathrm{i}(\arg \bar{z} + 2k\pi) = \ln |z| - \mathrm{i}(\arg z + 2k'\pi), k' = -k = 0, \pm 1, \pm 2, \dots.$ 可见 $\overline{\ln z} = \ln \bar{z}$ . 故选择 A 是正确的.

(11) 由于

$$
\begin{array}{r l} \frac {\partial (u , v)}{\partial (x , y)} & = \left| \begin{array}{c c} \frac {\partial u}{\partial x} & \frac {\partial u}{\partial y} \\ \frac {\partial v}{\partial x} & \frac {\partial v}{\partial y} \end{array} \right| = \frac {\partial u}{\partial x} \frac {\partial v}{\partial y} - \frac {\partial u}{\partial y} \frac {\partial v}{\partial x} = \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2} \\ & = \left| \frac {\partial u}{\partial x} + i \frac {\partial v}{\partial x} \right| ^ {2} = | f ^ {\prime} (z) | ^ {2} \end{array}
$$

故选择 C.

(12) 由势函数的定义, 知该流速场的势函数是 $\varphi(x,y)$ . 故应选择 A.

2. 填空题.

(1) $\frac{1}{2}, z$ 平面上处处不解析；(2) $2uv + C$ ; (3) $f'(z_0)/g'(z_0)$ ; (4) $-\left(\frac{\pi}{2} + 2k\pi\right), k = 0, \pm 1, \pm 2, \dots; (5) 10\pi i; (6) \frac{1}{2} \ln 2; (7) l = -3, m = 1, n = -3;$ 

$$
\frac {r ^ {2} - 1}{1 + 2 r \cos \theta + r ^ {2}}; (9) \mathrm{e} ^ {\sqrt {2} \ln 2 - (2 k + 1) \pi} \left\{\cos [ \ln 2 + \sqrt {2} (2 k + 1) \pi ] + \mathrm{i} \sin [ \ln 2 + \sqrt {2} (2 k + 1) \pi ] \right\}
$$

1) $\pi]$ }, k=0,±1,±2,⋯;(10) $z=\left(\frac{\pi}{2}+2k\pi\right)i$ ;(11)0;(12)解析.

3. (1) 令 $u = x^{2} - y - x, v = 2xy - y^{2}$ ，则 $u, v$ 在 $z$ 平面上处处可微且

$$
\frac {\partial u}{\partial x} = 2 x - 1, \frac {\partial u}{\partial y} = - 1, \frac {\partial v}{\partial x} = 2 y, \frac {\partial v}{\partial y} = 2 x - 2 y.
$$

从而要使

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

只须

$$
\begin{array}{r l} 2 x - 1 & = 2 x - 2 y \\ - 1 & = - 2 y \end{array}
$$

因此在直线 $y = \frac{1}{2}$ 上时， $f(z)$ 可导，在 $z$ 平面上处处不解析.

(2) 设 $z = x + \mathrm{i}y$ ，则

$$
\begin{array}{r l} f (z) & = z ^ {2} \cdot \bar {z} = (x + \mathrm{i} y) ^ {2} (x - \mathrm{i} y) = (x ^ {2} - y ^ {2} + 2 x y \mathrm{i}) (x - \mathrm{i} y) \\ & = x ^ {3} + x y ^ {2} + \mathrm{i} (x ^ {2} y + y ^ {3}) \end{array}
$$

由于 $u = x^{3} + xy^{2}, v = x^{2}y + y^{3}$ 在 $z$ 平面上处处可微，且

$$
\frac {\partial u}{\partial x} = 3 x ^ {2} + y ^ {2} \quad \frac {\partial u}{\partial y} = 2 x y, \frac {\partial v}{\partial x} = 2 x y, \frac {\partial v}{\partial y} = x ^ {2} + 3 y ^ {2}
$$

若使

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

必需使

$$
3 x ^ {2} + y ^ {2} = x ^ {2} + 3 y ^ {2}, \quad 2 x y = - 2 x y
$$

解得 $x = y = 0$ ，故函数 $f(z) = z^2\bar{z}$ 仅在点 $z = 0$ 处可导，在复平面上处处不解析.

4. 

$$
\frac {\partial (u + v)}{\partial x} = \frac {\partial u}{\partial x} + \frac {\partial v}{\partial x} = 3 x ^ {2} + 6 x y - 3 y ^ {2} - 2
$$

$$
\frac {\partial (u + v)}{\partial y} = \frac {\partial u}{\partial y} + \frac {\partial v}{\partial y} = - 3 y ^ {2} + 3 x ^ {2} - 6 x y - 2
$$

且 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ , 所以上面两式分别相加、减可得

$$
\frac {\partial u}{\partial x} = 3 x ^ {2} - 3 y ^ {2} - 2, \quad \frac {\partial v}{\partial x} = 6 x y
$$

从而

$$
u = \int \frac {\partial u}{\partial x} d x = \int (3 x ^ {2} - 3 y ^ {2} - 2) d x = x ^ {3} - 3 x y ^ {2} - 2 x + \varphi (y)
$$

又 $\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ . 得

$$
- 6 x y + \varphi^ {\prime} (y) = - 6 x y, \quad \varphi^ {\prime} (y) = 0, \varphi (y) = C
$$

于是

$$
u = x ^ {3} - 3 x y ^ {2} - 2 x + C
$$

$$
v = - y ^ {3} + 3 x ^ {2} y - 2 y - C
$$

于是

$$
f (z) = x ^ {3} - 3 x y ^ {2} - 2 x + C + \mathrm{i} (- y ^ {3} + 3 x ^ {2} y - 2 y - C)
$$

令

$$
y = 0, f (x) = x ^ {3} - 2 x + (1 - \mathrm{i}) C
$$

从而 $f(z) = z^3 - 2z + (1 - \mathrm{i})C$ 为一解析函数.

5. 当 $|z| < 1$ 时，

$$
f ^ {\prime} (z) = \frac {1}{(1 - z) ^ {2}} \neq 0, f ^ {\prime \prime} (z) = \frac {2}{(1 - z) ^ {3}}
$$

且

$$
1 + z \frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} = \frac {1 + z}{1 - z}
$$

于是

$$
\begin{array}{l} \operatorname{Re} \left\{1 + z \frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \right\} = \operatorname{Re} \left\{\frac {1 + z}{1 - z} \right\} = \operatorname{Re} \left\{\frac {(1 + z) \overline {{(1 - z)}}}{| 1 - z | ^ {2}} \right\} \\ = \operatorname{Re} \left\{1 + z - \bar {z} - z \bar {z} \right\} / | 1 - z | ^ {2} = \frac {1 - | z | ^ {2}}{| 1 - z | ^ {2}} \end{array}
$$

利用三角不等式 $|1 - z| \leqslant 1 + |z|$ ，则

$$
\mathrm{Re} \left\{1 + z \frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \right\} \geqslant \frac {1 - | z |}{| 1 - z |} \geqslant \frac {1 - | z |}{1 + | z |} > 0 \quad (| z | <   1)
$$

6. 函数 $f(z) = u + \mathrm{i}v$ 解析, 知 $u, v$ 可微且满足 C-R 条件

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

设

$$
s = e ^ {i \alpha} = \cos \alpha + i \sin \alpha
$$

$$
\boldsymbol {n} = \boldsymbol {s} \mathrm{e} ^ {\mathrm{i} \frac {\pi}{2}} = \mathrm{e} ^ {\mathrm{i} \alpha} \mathrm{e} ^ {\mathrm{i} \frac {\pi}{2}} = \mathrm{e} ^ {\mathrm{i} (\alpha + \frac {\pi}{2})} = \cos \left(\alpha + \frac {\pi}{2}\right) + \mathrm{i} \sin \left(\alpha + \frac {\pi}{2}\right) = - \sin \alpha + \mathrm{i} \cos \alpha
$$

由方向导数的计算公式, 得

$$
\frac {\partial u}{\partial s} = \frac {\partial u}{\partial x} \cos \alpha + \frac {\partial u}{\partial y} \sin \alpha , \frac {\partial u}{\partial n} = - \frac {\partial u}{\partial x} \sin \alpha + \frac {\partial u}{\partial y} \cos \alpha
$$

$$
\frac {\partial v}{\partial s} = \frac {\partial v}{\partial x} \cos \alpha + \frac {\partial v}{\partial y} \sin \alpha , \frac {\partial v}{\partial n} = - \frac {\partial v}{\partial x} \sin \alpha + \frac {\partial v}{\partial y} \cos \alpha
$$

利用C-R条件，有

$$
\frac {\partial u}{\partial s} = \frac {\partial v}{\partial n}, \quad \frac {\partial u}{\partial n} = - \frac {\partial v}{\partial s}
$$

7. (1) 

$$
\begin{array}{r l} (1 + \mathrm{i}) ^ {1 - \mathrm{i}} & = \mathrm{e} ^ {(1 - \mathrm{i})} \mathrm{e} ^ {\ln (1 + \mathrm{i})} = \mathrm{e} ^ {(1 - \mathrm{i}) | \ln | 1 + \mathrm{i} | + \mathrm{i} [ \arg (1 + \mathrm{i}) + 2 k \pi ] |} \\ & = \mathrm{e} ^ {\ln \sqrt {2} + \mathrm{i} \left(\frac {\pi}{4} + 2 k \pi\right)} \mathrm{e} ^ {- \mathrm{i} \left[ \ln \sqrt {2} - \left(\frac {\pi}{4} + 2 k \pi\right) \right.} \\ & = \sqrt {2} \mathrm{e} ^ {\left(\frac {\pi}{4} + 2 k \pi\right)} \left[ \cos \left(\frac {\pi}{4} - \frac {\ln 2}{2}\right) + \mathrm{i} \sin \left(\frac {\pi}{4} - \frac {\ln 2}{2}\right) \right], \\ & k = 0, \pm 1, \pm 2, \dots \end{array}
$$

(2) 

$$
\begin{array}{r l} \mathrm{Ln} (3 - \sqrt {3} \mathrm{i}) & = \ln | 3 - \sqrt {3} \mathrm{i} | + \mathrm{i} [ \arg (3 - \sqrt {3} \mathrm{i}) + 2 k \pi ] \\ & = \ln 2 \sqrt {3} + \mathrm{i} \left(- \frac {\pi}{6} + 2 k \pi\right), k = 0, \pm 1, \dots \end{array}
$$

(3) 

$$
\begin{array}{r l} \mathrm{Arctan} (2 + 3 \mathrm{i}) & = - \frac {\mathrm{i}}{2} \mathrm{Ln} \frac {1 + \mathrm{i} (2 + 3 \mathrm{i})}{1 - \mathrm{i} (2 + 3 \mathrm{i})} = \frac {1}{2 \mathrm{i}} \mathrm{Ln} \frac {- 3 + \mathrm{i}}{5} \\ & = \frac {1}{2 \mathrm{i}} \left[ \ln \left| \frac {- 3 + \mathrm{i}}{5} \right| + \mathrm{i} \left(\arg \frac {- 3 + \mathrm{i}}{5} + 2 k \pi\right) \right] \\ & = \frac {1}{2 \mathrm{i}} \left[ \ln \sqrt {\frac {2}{5}} + \mathrm{i} \left(\pi - \arctan \frac {1}{3} + 2 k \pi\right) \right] \\ & = - \frac {\mathrm{i}}{4} \ln \frac {2}{5} + \left(k + \frac {1}{2}\right) \pi - \frac {1}{2} \arctan \frac {1}{3}, k = 0, \pm 1, \pm 2, \dots \end{array}
$$

8. 原方程 $\mathrm{e}^z - 1 - \sqrt{3}\mathrm{i} = 0$ 等价于 $\mathrm{e}^z = 1 + \sqrt{3}\mathrm{i}$ , 两边取对数, 得

$$
\begin{array}{r l} z & = \mathrm{Ln} (1 + \sqrt {3} \mathrm{i}) = \ln | 1 + \sqrt {3} \mathrm{i} | + \mathrm{i} [ \arg (1 + \sqrt {3} \mathrm{i}) + 2 k \pi ] \\ & = \ln 2 + \mathrm{i} \left(\frac {\pi}{3} + 2 k \pi\right), k = 0, \pm 1, \pm 2, \dots \end{array}
$$

9. 由 $\varphi(x, y), \psi(x, y)$ 具有二阶连续的偏导数，则 $s = \varphi_y' - \psi_x'$ ， $t = \varphi_x' + \psi_y'$ 具有一阶连续的偏导数，故 $s, t$ 可微。而

$$
\frac {\partial s}{\partial x} = \varphi_ {y x} ^ {\prime \prime} - \psi_ {x x} ^ {\prime \prime}, \frac {\partial s}{\partial y} = \varphi_ {y y} ^ {\prime \prime} - \psi_ {x y} ^ {\prime \prime}
$$

$$
\frac {\partial t}{\partial x} = \varphi_ {x x} ^ {\prime \prime} + \psi_ {y x} ^ {\prime \prime}, \frac {\partial t}{\partial y} = \varphi_ {x y} ^ {\prime \prime} + \psi_ {y y} ^ {\prime \prime}
$$

再由 $\varphi(x, y), \psi(x, y)$ 满足拉普拉斯方程，即

$$
\varphi_ {x x} ^ {\prime \prime} + \varphi_ {y y} ^ {\prime \prime} = 0, \psi_ {x x} ^ {\prime \prime} + \psi_ {y y} ^ {\prime \prime} = 0
$$

知 $\frac{\partial s}{\partial x} = \frac{\partial t}{\partial y}, \frac{\partial s}{\partial y} = -\frac{\partial t}{\partial x}$ , 根据解析函数的充要条件, 知函数 $f(z) = s + \mathrm{i}t$ 是 $z = x + \mathrm{i}y$ 的解析函数.

10. 由 $xu - yv + x^2 - y^2 = 0$ ，得 $xu - yv = -x^2 + y^2$ ，而 $xu - yv = \operatorname{Re}\{zf(z)\}$ . 即 $\operatorname{Re}\{zf(z)\} = -(x^2 - y^2)$ ，又 $zf(z)$ 解析，从而

$$
\frac {\partial \operatorname{Re} \{z f (z) \}}{\partial x} = - 2 x = \frac {\partial \operatorname{Im} \{z f (z) \}}{\partial y}
$$

于是

$$
\operatorname{Im} \left\{z f (z) \right\} = \int - 2 x \mathrm{d} y = - 2 x y + \varphi (x)
$$

又根据

$$
\begin{array}{r l} \frac {\partial \mathrm{Re} \{z f (z) \}}{\partial y} & = 2 y = - \frac {\partial \mathrm{Im} \{z f (z) \}}{\partial x} = 2 y + \varphi^ {\prime} (x) \\ \varphi^ {\prime} (x) & = 0, \varphi (x) = C (\in \mathbb {R}) \end{array}
$$

从而

$$
f (z) = \frac {1}{z} [ - (x ^ {2} - y ^ {2}) + \mathrm{i} (- 2 x y + C) ] = \frac {1}{z} (- z ^ {2} + \mathrm{i} C) = - z + \frac {\mathrm{i} C}{z}
$$

## 五、教科书习题二解答

A 类

1. 下列函数何处可导？何处解析？
(1) $f(z)=x^{2}-iy;$ (2) $f(z)=xy^{2}+ix^{2}y;$ (3) $f(z)=\frac{x+y}{x^{2}+y^{2}}+\mathrm{i}\frac{x-y}{x^{2}+y^{2}};$ (4) $f(z)=\operatorname{Im}z.$ 

解 (1) 由于

$$
\frac {\partial u}{\partial x} = 2 x, \quad \frac {\partial u}{\partial y} = 0, \quad \frac {\partial v}{\partial x} = 0, \quad \frac {\partial v}{\partial y} = - 1
$$

在 $z$ 平面上处处连续，且当且仅当 $x = -\frac{1}{2}$ 时， $u, v$ 才满足C-R条件。故 $f(z) = u + \mathrm{i}v = x^2 - \mathrm{i}y$ 仅在直线 $x = -\frac{1}{2}$ 上可导，在 $z$ 平面上处处不解析。

(2) 由于

$$
\frac {\partial u}{\partial x} = y ^ {2}, \quad \frac {\partial u}{\partial y} = 2 x y, \quad \frac {\partial v}{\partial x} = 2 x y, \quad \frac {\partial v}{\partial y} = x ^ {2}
$$

在 $z$ 平面上处处连续，且当且仅当 $z = 0$ 时， $u, v$ 才满足C-R条件。故 $f(z) = xy^2 + \mathrm{i}x^2y$ 仅在点 $z = 0$ 处可导，在 $z$ 平面上处处不解析。

(3) 

$$
\begin{array}{r l} f (z) & = \frac {x + y}{x ^ {2} + y ^ {2}} + \mathrm{i} \frac {x - y}{x ^ {2} + y ^ {2}} = \frac {1}{x ^ {2} + y ^ {2}} [ x - \mathrm{i} y + \mathrm{i} (x - \mathrm{i} y) ] \\ & = \frac {(1 + \mathrm{i}) \bar {z}}{z \bar {z}} = \frac {1 + \mathrm{i}}{z} \end{array}
$$

且

$$
f ^ {\prime} (z) = - \frac {1 + \mathrm{i}}{z ^ {2}} (z \neq 0)
$$

故 $f(z)$ 在除原点外的 $z$ 平面上处处可导，处处解析.

(4) 由于

$$
\frac {\partial u}{\partial x} = 0, \quad \frac {\partial u}{\partial y} = 1, \quad \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} = 0
$$

可知 $u, v$ 在 $z$ 平面上处处不满足 C-R 条件. 故 $f(z)$ 在 $z$ 平面上处处不可导, 处处不解析.

2. 试确定下列函数的解析区域和奇点，并求出导数.

(1) $f(z) = (z - 1)^2 (z^2 +3)$ (2） $f(z) = z^3 +2\mathrm{i}z;$ (3） $f(z) = \frac{1}{z^2 - 1};$ (4） $f(z) = \frac{2z + 1}{z^3 + 1}.$ 

解 (1)由于

$$
\begin{array}{r l} f ^ {\prime} (z) & = 2 (z - 1) (z ^ {2} + 3) + 2 z (z - 1) ^ {2} = 2 (z - 1) [ z ^ {2} + 3 + z (z - 1) ] \\ & = 2 (z - 1) (2 z ^ {2} - z + 3) \end{array}
$$

故 $f(z)$ 在 $z$ 平面上处处可导，处处解析.

(2) 由于 $f(z) = 3z^2 + 2\mathrm{i}$ ，知 $f(z)$ 在 $z$ 平面上处处可导，处处解析.

(3) 由于

$$
f ^ {\prime} (z) = \frac {- 2 z}{(z ^ {2} - 1) ^ {2}} = - \frac {2 z}{(z - 1) ^ {2} (z + 1) ^ {2}}
$$

知 $f(z)$ 在除去点 $z = \pm 1$ 外的 $z$ 平面上处处可导、处处解析， $z = \pm 1$ 是 $f(z)$ 的奇点.

(4) 由于

$$
f ^ {\prime} (z) = \frac {2 (z ^ {3} + 1) - (2 z + 1) 3 z ^ {2}}{(z ^ {3} + 1) ^ {2}} = \frac {2 - 3 z ^ {2} - 4 z ^ {3}}{(z ^ {3} + 1) ^ {2}}
$$

知 $f(z)$ 在除去

$$
z _ {1} = \frac {1}{2} (1 + \mathrm{i} \sqrt {3}), \quad z _ {2} = - 1, \quad z _ {3} = \frac {1}{2} (1 - \mathrm{i} \sqrt {3})
$$

外的多连通区域上处处可导,处处解析,

$$
z _ {1} = \frac {1}{2} (1 + \mathrm{i} \sqrt {3}), \quad z _ {2} = - 1, \quad z _ {3} = \frac {1}{2} (1 - \mathrm{i} \sqrt {3})
$$

是 $f(z)$ 的奇点.

3. 试证下列函数在 $z$ 平面上任何点都不解析.  
(1) $f(z) = x + \mathrm{i}2y$ ; (2) $f(z) = x + y$ ;  
(3) $f(z) = \operatorname{Re} z$ ; (4) $f(z) = \frac{1}{|z|}$ .

证（1）由于 $\frac{\partial u}{\partial x} = 1, \frac{\partial u}{\partial y} = 0, \frac{\partial v}{\partial x} = 0, \frac{\partial v}{\partial y} = 2$ ，可见C-R条件在 $z$ 平面上处处不成立，故 $f(z)$ 在 $z$ 平面上任何点都不解析。

(2) $\frac{\partial u}{\partial x} = 1, \frac{\partial u}{\partial y} = 1, \frac{\partial v}{\partial x} = 0, \frac{\partial v}{\partial y} = 0$ ，与(1)同理知 $f(z)$ 在 $z$ 平面上任何点都不解析.

(3) $\frac{\partial u}{\partial x} = 1, \frac{\partial u}{\partial y} = \frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} = 0$ ，与(1)同理知 $f(z)$ 在 $z$ 平面上任何点都不解析.

(4) $f(z) = \frac{1}{|\bar{z}|} = \frac{1}{\sqrt{x^2 + y^2}}$ ，且

$$
\frac {\partial u}{\partial x} = \frac {- x}{\sqrt {(x ^ {2} + y ^ {2}) ^ {3}}}, \quad \frac {\partial u}{\partial y} = \frac {- y}{\sqrt {(x ^ {2} + y ^ {2}) ^ {3}}}, \quad \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} = 0
$$

知当 $z \neq 0$ 时，C-R 条件不成立，而 $f(z)$ 在点 $z = 0$ 处无定义，故 $f(z)$ 在 $z$ 平面上任何点都不解析.

4. 若 $f(z)$ 在点 $z_0$ 处解析，试证 $f(z)$ 在点 $z_0$ 处连续.

证 若 $f(z)$ 在 $z_0$ 处解析, 则 $f(z)$ 在 $z_0$ 处可导. 于是, 有

$$
f ^ {\prime} (z _ {0}) = \lim _ {\Delta z \rightarrow 0} \frac {f (z _ {0} + \Delta z) - f (z _ {0})}{\Delta z}
$$

令

$$
\rho (\Delta z) = \frac {f (z _ {0} + \Delta z) - f (z _ {0})}{\Delta z} - f ^ {\prime} (z _ {0})
$$

则 $\lim_{\Delta z\to 0}\rho (\Delta z)\rightarrow 0$ ，从而

$$
\lim _ {\Delta z \rightarrow 0} f (z _ {0} + \Delta z) = \lim _ {\Delta z \rightarrow 0} [ f (z _ {0}) + f ^ {\prime} (z _ {0}) \Delta z + \rho (\Delta z) \Delta z ] = f (z _ {0})
$$

即 $f(z)$ 在点 $z_0$ 处连续.

5. 判断下述命题的真假，并举例说明.

(1) 如果 $f'(z_{0})$ 存在, 那么 $f(z)$ 在 $z_{0}$ 解析;

(2) 如果 $f(z)$ 在 $z_0$ 点连续, 那么 $f'(z_0)$ 存在;

(3) 实部与虚部满足 C-R 方程的复变函数是解析函数；

(4) 实部与虚部均为区域 D 内的调和函数的复变函数是 D 内的解析函数.

解 (1)命题假. 如函数 $f(z) = |z|^2$ 在点 $z = 0$ 处可导, 却在点 $z = 0$ 处不解析.

(2) 命题假. 如函数 $f(z) = |z|^2 = x^2 + y^2$ 在 $z$ 平面上处处连续, 除了点 $z = 0$ 外处处不可导.

(3) 命题假. 如函数 $f(z) = z\mathrm{Re}z = x^2 + \mathrm{i}xy$ 仅在点 $z = 0$ 处满足 C-R 条件, 故 $f(z)$ 在点 $z = 0$ 处不解析.

(4) 命题假. 如函数 $f(z) = \frac{x}{x^2 + y^2} + \mathrm{i}\ln (x^2 + y^2)$ 的实部、虚部在除去点 $z = 0$ 外的 $z$ 平面上的调和函数, 但

$$
\frac {\partial u}{\partial x} = \frac {y ^ {2} - x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}}, \quad \frac {\partial u}{\partial y} = \frac {- 2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

$$
\frac {\partial v}{\partial x} = \frac {2 x}{x ^ {2} + y ^ {2}}, \quad \frac {\partial v}{\partial y} = \frac {2 y}{x ^ {2} + y ^ {2}}
$$

可知 C-R 条件处处不成立, 故 $f(z)$ 不是解析函数.

6. 证明: 如果函数 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内解析, 并满足下列条件之一, 那么 $f(z)$ 是常数.

(1) $f(z)$ 是恒取实值；

(2) $\overline{f(z)}$ 在 $D$ 内解析；

(3) $|f(z)|$ 在D内是一个常数；

(4) $\arg f(z)$ 在 $D$ 内是一个常数；

(5) $au + bv = c$ , 其中 $a, b$ 与 $c$ 为不全为零的实常数;

(6) $v=u^{2}$ . 

解 (1) 若 $f(z)$ 恒取实值, 则 $v = 0$ . 又根据 $f(z)$ 在区域 $D$ 内解析, 知 $\mathbf{C} - \mathbf{R}$ 条件成立. 于是

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = 0, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = 0
$$

故 $u$ 在区域 $D$ 内为一常数，记 $u = C(\in \mathbb{R})$ ，则 $f(z) = u + \mathrm{i}v = C$ 为一常数.

(2) 若 $\overline{f(z)} = \overline{u + \mathrm{i}v} = u - \mathrm{i}v$ 在区域 $D$ 内解析. 则

$$
\frac {\partial u}{\partial x} = \frac {\partial (- v)}{\partial y} = - \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial (- v)}{\partial x} = \frac {\partial v}{\partial x}\tag{*}
$$

又 $f(z) = u + \mathrm{i}v$ 在区域 $D$ 内解析，则

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}\tag{* *}
$$

结合 $(*)$ 、 $(**)$ 两式，有

$$
\frac {\partial u}{\partial x} = \frac {\partial u}{\partial y} = \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} = 0
$$

故 $u, v$ 在 $D$ 内均为常数，分别记之为

$$
u _ {1} = C _ {1}, \quad u _ {2} = C _ {2} \quad (C _ {1}, C _ {2} \in \mathbb {R})
$$

则

$$
f (z) = u + \mathrm{i} v = C _ {1} + \mathrm{i} C _ {2} = C
$$

为一复常数.

(3) 若 $|f(z)|$ 在 $D$ 内为一常数, 记为 $C_1$ , 则 $u^2 + v^2 = C_1^2$ , 两边分别对于 $x$ 和 $y$ 求偏导, 得

$$
\left\{ \begin{array}{l} 2 u \frac {\partial u}{\partial x} + 2 v \frac {\partial v}{\partial x} = 0 \\ 2 u \frac {\partial u}{\partial y} + 2 v \frac {\partial v}{\partial y} = 0 \end{array} \right.
$$

由于 $f(z)$ 在 $D$ 内解析，满足 $C - R$ 条件 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ ，代入上式又可写得

$$
\left\{ \begin{array}{l} u \frac {\partial u}{\partial x} - v \frac {\partial u}{\partial y} = 0 \\ v \frac {\partial u}{\partial x} + u \frac {\partial u}{\partial y} = 0 \end{array} \right.
$$

解得 $\frac{\partial u}{\partial x} = \frac{\partial u}{\partial y} = 0$ ，同理可解得 $\frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} = 0$ 。故 $u, v$ 均为常数，分别记为 $u = C_1, v = C_2$ ，则 $f(z) = u + \mathrm{i}v = C_1 + \mathrm{i}C_2 = C$ 为一复常数。

(4) 若 $\arg f(z)$ 在 $D$ 内是一个常数 $C_1$ , 则 $f(z) \neq 0$ , 从而 $|f(z)|^2 = u + \mathrm{i}v \neq 0$ , 且

$$
\begin{array}{r l} \arg f (z) & = \left\{ \begin{array}{l l} \arctan \frac {v}{u}, & u > 0 \\ \arctan \frac {v}{u} + \pi , & u <   0, v > 0 \\ \arctan \frac {v}{u} - \pi , & u <   0, v <   0 \end{array} \right. \\ & = \left\{ \begin{array}{l l} C _ {1}, & u > 0 \\ C _ {1} + \pi , & u <   0, v > 0 \\ C _ {1} - \pi , & u <   0, v <   0 \end{array} \right. \end{array}
$$

总之对 $\arg f(z)$ 分别关于 $x$ 和 $y$ 求偏导，得

$$
\begin{array}{l} \frac {\frac {1}{u ^ {2}} \left(u \frac {\partial v}{\partial x} - v \frac {\partial u}{\partial x}\right)}{1 + \left(\frac {v}{u}\right) ^ {2}} = \frac {u \frac {\partial v}{\partial x} - v \frac {\partial u}{\partial x}}{u ^ {2} + v ^ {2}} = 0 \\ \frac {\frac {1}{u ^ {2}} \left(u \frac {\partial v}{\partial y} - v \frac {\partial u}{\partial y}\right)}{1 + \left(\frac {v}{u}\right) ^ {2}} = \frac {u \frac {\partial v}{\partial y} - v \frac {\partial u}{\partial y}}{u ^ {2} + v ^ {2}} = 0 \end{array}
$$

化简上式并利用 $f(z)$ 解析, 其实、虚部满足 C-R 条件, 得

$$
\left\{ \begin{array}{l} - v \frac {\partial u}{\partial x} - u \frac {\partial u}{\partial y} = 0 \\ u \frac {\partial u}{\partial x} - v \frac {\partial u}{\partial y} = 0 \end{array} \right.
$$

解得 $\frac{\partial u}{\partial x} = \frac{\partial u}{\partial y} = 0$ ，同理也可求得 $\frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} = 0$ ，即 $u$ 和 $v$ 均为实常数，分别记为 $C_2$ 和 $C_3$ ，从而 $f(z) = u + \mathrm{i}v = C_2 + \mathrm{i}C_3 = C$ 为一复常数。

(5) 若 $au + bv = c$ ，其中 $a, b$ 和 $c$ 为不全为零的实常数。这里 $a$ 和 $b$ 不全为 0，即 $a^2 + b^2 \neq 0$ ，否则此时 $a, b$ 和 $c$ 全为零。对方程 $au + bv = c$ 分别对于 $x$ 和 $y$ 求偏导，得

$$
\left\{ \begin{array}{l} a \frac {\partial u}{\partial x} + b \frac {\partial v}{\partial x} = 0 \\ a \frac {\partial u}{\partial y} + b \frac {\partial v}{\partial y} = 0 \end{array} \right.
$$

再利用解析函数 $f(z) = u + \mathrm{i}v$ 的实、虚部 $u$ 和 $v$ 满足C-R条件，得

$$
\left\{ \begin{array}{l} a \frac {\partial u}{\partial x} - b \frac {\partial u}{\partial y} = 0 \\ b \frac {\partial u}{\partial x} + a \frac {\partial u}{\partial y} = 0 \end{array} \right.
$$

解得 $\frac{\partial u}{\partial x} = \frac{\partial u}{\partial y} = 0$ ，同理也可求得 $\frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} = 0.$ 知函数 $f(z)$ 为一常数.

(6) 若 $v = u^2$ ，则 $f(z) = u + \mathrm{i}v = u + \mathrm{i}u^2$ ，又 $f(z)$ 在 $D$ 内解析，其实部、虚部 $u$ 和 $v$ 满足C-R条件，于是

$$
\int \frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = \frac {\partial u ^ {2}}{\partial y} = 2 u \frac {\partial u}{\partial y}
$$

$$
\left\lfloor \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - \frac {\partial u ^ {2}}{\partial x} = - 2 u \frac {\partial u}{\partial x} \right.
$$

或

$$
\left\{ \begin{array}{l} \frac {\partial u}{\partial x} - 2 u \frac {\partial u}{\partial y} = 0 \\ 2 u \frac {\partial u}{\partial x} + \frac {\partial u}{\partial y} = 0 \end{array} \right.
$$

解得 $\frac{\partial u}{\partial x} = \frac{\partial u}{\partial y} = 0$ 。同理也可求得 $\frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} = 0$ ，知函数 $f(z)$ 为一常数。

7. 验证下列函数是调和函数, 并求出以 $z = x + \mathrm{i}y$ 为自变量的解析函数 $w = f(z) = u + \mathrm{i}v$ .

(1) $v = \arctan \frac{y}{x} (x > 0);$ 

(2) $u = \mathrm{e}^{x}(y\cos y + x\sin y) + x + y, f(0) = \mathrm{i};$ 

(3) $u = (x - y)(x^2 + 4xy + y^2)$ ; 

(4) $v = \frac{y}{x^2 + y^2}, f(2) = 0.$ 

解 (1) 由于

$$
\frac {\partial v}{\partial x} = \frac {1}{1 + \left(\frac {y}{x}\right) ^ {2}} \frac {- y}{x ^ {2}} = - \frac {y}{x ^ {2} + y ^ {2}}
$$

$$
\frac {\partial^ {2} v}{\partial x ^ {2}} = \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

$$
\frac {\partial v}{\partial y} = \frac {\frac {1}{x}}{1 + \left(\frac {y}{x}\right) ^ {2}} = \frac {x}{x ^ {2} + y ^ {2}}
$$

$$
\frac {\partial^ {2} v}{\partial y ^ {2}} = \frac {- 2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

显然 $\frac{\partial^2 v}{\partial x^2} + \frac{\partial^2 v}{\partial y^2} = 0$ ，故在右半面内， $v = \arctan \frac{y}{x}$ 是调和函数。利用C-R条件，得

$$
u = \int \frac {\partial u}{\partial x} \mathrm{d} x = \int \frac {\partial v}{\partial y} \mathrm{d} x = \int \frac {x}{x ^ {2} + y ^ {2}} \mathrm{d} x = \frac {1}{2} \ln (x ^ {2} + y ^ {2}) + \varphi (y)
$$

$$
\frac {\partial u}{\partial y} = \frac {y}{x ^ {2} + y ^ {2}} + \varphi^ {\prime} (y) = - \frac {\partial v}{\partial x} = \frac {y}{x ^ {2} + y ^ {2}}
$$

知 $\varphi'(y) = 0$ ，从而 $\varphi(y) = C$ ，故

$$
\begin{array}{r l} f ^ {\prime} (z) & = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial y} = 3 x ^ {2} - 3 y ^ {2} + 6 x y + \mathrm{i} (- 3 x ^ {2} + 6 x y + 3 y ^ {2}) \\ & = 3 [ (x ^ {2} - y ^ {2}) + \mathrm{i} 2 x y ] - 3 \mathrm{i} [ (x ^ {2} - y ^ {2}) + \mathrm{i} 2 x y ] = 3 (1 - \mathrm{i}) z ^ {2} \end{array}
$$

于是

$$
f (z) = \int f ^ {\prime} (z) \mathrm{d} z = \int 3 (1 - \mathrm{i}) z ^ {2} \mathrm{d} z = (1 - \mathrm{i}) z ^ {3} + C
$$

为一解析函数.

(4) 由 $\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x} = \frac{2xy}{(x^2 + y^2)^2}$ , 得

$$
u = \int \frac {\partial u}{\partial y} d y = \int \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}} d y = x \int \frac {d (x ^ {2} + y ^ {2})}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {- x}{x ^ {2} + y ^ {2}} + \varphi (x)
$$

又

$$
\begin{array}{r l} \frac {\partial u}{\partial x} & = \frac {- (x ^ {2} + y ^ {2}) + 2 x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} + \varphi^ {\prime} (x) = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} + \varphi^ {\prime} (x) \\ & = \frac {\partial v}{\partial y} = \frac {x ^ {2} + y ^ {2} - 2 y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} \end{array}
$$

得 $\varphi'(x) = 0, \varphi(x) = C$ ，故

$$
u = \frac {- x}{x ^ {2} + y ^ {2}} + C
$$

$$
\begin{array}{r l} f (z) & = u + \mathrm{i} v = \frac {- x}{x ^ {2} + y ^ {2}} + C + \mathrm{i} \frac {y}{x ^ {2} + y ^ {2}} = \frac {- (x - \mathrm{i} y)}{x ^ {2} + y ^ {2}} + C \\ & = - \frac {x - \mathrm{i} y}{(x + \mathrm{i} y) (x - \mathrm{i} y)} + C = C - \frac {1}{x + \mathrm{i} y} = C - \frac {1}{z} \end{array}
$$

由初始条件 $0 = f(2) = C - \frac{1}{2}, C = \frac{1}{2}$ ，从而解析函数 $f(z) = \frac{1}{2} - \frac{1}{z}$ 为所求.

8. 设 $u$ 为区域 $D$ 中的调和函数及 $f(z) = \frac{\partial u}{\partial x} - \mathrm{i}\frac{\partial u}{\partial y}, f$ 是否是 $D$ 内解析函数？为什么？

解 因为 u 为调和函数, 所以

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0\tag{*}
$$

又设 $f(z) = u_{1} + \mathrm{i}v_{1} = \frac{\partial u}{\partial x} -\mathrm{i}\frac{\partial u}{\partial y}$ ，即

$$
u _ {1} = \frac {\partial u}{\partial x}, v _ {1} = - \frac {\partial u}{\partial y}
$$

由于 u 是调和函数, $u_{1}, v_{1}$ 有一阶连续偏导数, 且

$$
\frac {\partial u _ {1}}{\partial x} = \frac {\partial^ {2} u}{\partial x ^ {2}}, \quad \frac {\partial u _ {1}}{\partial y} = \frac {\partial^ {2} u}{\partial x \partial y}
$$

$$
\frac {\partial v _ {1}}{\partial x} = - \frac {\partial^ {2} u}{\partial y \partial x}, \quad \frac {\partial v _ {1}}{\partial y} = - \frac {\partial^ {2} u}{\partial y ^ {2}}
$$

结合 $(\ast)$ 式，知

$$
\frac {\partial u _ {1}}{\partial x} = \frac {\partial v _ {1}}{\partial y}, \quad \frac {\partial u _ {1}}{\partial y} = - \frac {\partial v _ {1}}{\partial x}
$$

可见 $f(z)$ 的实部、虚部满足C-R条件.故 $f(z) = \frac{\partial u}{\partial x} -\mathrm{i}\frac{\partial u}{\partial y}$ 在区域 $D$ 内解析.

9. 函数 $v = x + y$ 是 $u = x + y$ 的共轭调和函数吗？为什么？

解 显然 u 和 v 均有二阶连续的偏导数, 且

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 0, \quad \frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = 0
$$

知 $u, v$ 均为调和函数. 设 $f(z) = u + \mathrm{i}v$ , 则

$$
f (z) = u + \mathrm{i} v = x + y + \mathrm{i} (x + y) = x + \mathrm{i} y + \mathrm{i} (x - \mathrm{i} y) = z + \mathrm{i} \bar {z}
$$

非解析函数, 故 $v = x + y$ 不是 $u = x + y$ 的共轭调和函数.

10. 如果 $f(z) = u + \mathrm{i}v$ 是一解析函数，试证：

(1) $\overline{if(z)}$ 也是解析函数；

(2) - u 是 v 的共轭调和函数.

证 (1) $f(z) = u + \mathrm{i}v, \overline{f(z)} = u - \mathrm{i}v, \mathrm{i} \overline{f(z)} = v + \mathrm{i}u, \overline{\mathrm{i} f(z)} = v - \mathrm{i}u = -\mathrm{i}(u + \mathrm{i}v) = -\mathrm{i}f(z)$ , 可知 $\overline{\mathrm{i} f(z)}$ 为一解析函数.

(2) 由(1)知 $\mathrm{i}f(z) = v - \mathrm{i}u$ 为一解析函数, 再由共轭调和函数的定义, 知 $-u$ 是 $v$ 的共轭调和函数.

11. 证明 $u = x^{2} - y^{2}$ 和 $v = \frac{y}{x^{2} + y^{2}}$ 都是调和函数, 但 $u + \mathrm{i}v$ 不是解析函数.

证 由于 $\frac{\partial u}{\partial x} = 2x, \frac{\partial^2 u}{\partial x^2} = 2, \frac{\partial u}{\partial y} = -2y, \frac{\partial^2 u}{\partial y^2} = -2$ ，知

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 2 - 2 = 0
$$

故 $u$ 是一个调和函数. 又

$$
\frac {\partial v}{\partial x} = \frac {- 2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

$$
\frac {\partial^ {2} v}{\partial x ^ {2}} = \frac {- 2 y (x ^ {2} + y ^ {2}) ^ {2} + 8 x ^ {2} y (x ^ {2} + y ^ {2})}{(x ^ {2} + y ^ {2}) ^ {4}} = \frac {- 2 y ^ {3} + 6 x ^ {2} y}{(x ^ {2} + y ^ {2}) ^ {3}}
$$

$$
\frac {\partial v}{\partial y} = \frac {x ^ {2} + y ^ {2} - 2 y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

$$
\frac {\partial^ {2} v}{\partial y ^ {2}} = \frac {- 2 y (x ^ {2} + y ^ {2}) ^ {2} - 4 y (x ^ {2} - y ^ {2}) (x ^ {2} + y ^ {2})}{(x ^ {2} + y ^ {2}) ^ {4}} = \frac {2 y ^ {3} - 6 x ^ {2} y}{(x ^ {2} + y ^ {2}) ^ {3}}
$$

知

$$
\frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}} = \frac {- 2 y ^ {3} + 6 x ^ {2} y}{(x ^ {2} + y ^ {2}) ^ {3}} + \frac {2 y ^ {3} - 6 x ^ {2} y}{(x ^ {2} + y ^ {2}) ^ {3}} = 0
$$

故 $v$ 也是一个调和函数. 但

$$
\frac {\partial u}{\partial x} = 2 x \neq \frac {\partial v}{\partial y} = \frac {x ^ {2} - y ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

$$
\frac {\partial u}{\partial y} = - 2 y \neq - \frac {\partial v}{\partial x} = \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}
$$

故 $f(z) = u + \mathrm{i}v$ 不是解析函数.

12. 如果 $f(z) = u + \mathrm{i}v$ 是 $z$ 的解析函数, 证明:

(1) $\left(\frac{\partial}{\partial x} |f(z)|\right)^2 + \left(\frac{\partial}{\partial y} |f(z)|\right)^2 = |f'(z)|^2;$ 

(2) $\left(\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2}\right) |f(z)|^2 = 4 |f'(z)|^2.$ 

证 (1) $|f(z)| = \sqrt{u^2 + v^2}$ , 于是

$$
\begin{array}{r l} & {\frac {\partial}{\partial x} | f (z) | = \frac {u \frac {\partial u}{\partial x} + v \frac {\partial v}{\partial x}}{\sqrt {u ^ {2} + v ^ {2}}}, \quad \frac {\partial}{\partial y} | f (z) | = \frac {u \frac {\partial u}{\partial y} + v \frac {\partial v}{\partial y}}{\sqrt {u ^ {2} + v ^ {2}}}} \\ & {\left(\frac {\partial}{\partial x} | f (z) |\right) ^ {2} + \left(\frac {\partial}{\partial y} | f (z) |\right) ^ {2}} \\ & {= \frac {1}{u ^ {2} + v ^ {2}} \Big [ u ^ {2} \Big (\frac {\partial u}{\partial x} \Big) ^ {2} + v ^ {2} \Big (\frac {\partial v}{\partial x} \Big) ^ {2} + 2 u v \frac {\partial u}{\partial x} \frac {\partial v}{\partial x} + u ^ {2} \Big (\frac {\partial u}{\partial y} \Big) ^ {2} + v ^ {2} \Big (\frac {\partial v}{\partial y} \Big) ^ {2} + 2 u v \frac {\partial u}{\partial y} \frac {\partial v}{\partial y} \Big ]} \end{array}
$$

由于 $f(z) = u + \mathrm{i}v$ 为解析函数，故

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

从而

$$
\begin{array}{r l} & {\left(\frac {\partial}{\partial x} | f (z) |\right) ^ {2} + \left(\frac {\partial}{\partial y} | f (z) |\right) ^ {2}} \\ & {\quad = \frac {1}{u ^ {2} + v ^ {2}} \Big [ u ^ {2} \Big (\frac {\partial u}{\partial x} \Big) ^ {2} + u ^ {2} \Big (- \frac {\partial v}{\partial x} \Big) ^ {2} + v ^ {2} \Big (\frac {\partial u}{\partial x} \Big) ^ {2} +} \\ & {\qquad v ^ {2} \Big (\frac {\partial v}{\partial x} \Big) ^ {2} + 2 u v \frac {\partial u}{\partial x} \frac {\partial v}{\partial x} + 2 u v \Big (- \frac {\partial v}{\partial x} \Big) \frac {\partial u}{\partial x} \Big ]} \\ & {\quad = \frac {1}{u ^ {2} + v ^ {2}} \Big \{u ^ {2} \Big [ \Big (\frac {\partial u}{\partial x} \Big) ^ {2} + \Big (\frac {\partial v}{\partial x} \Big) ^ {2} \Big ] + v ^ {2} \Big [ \Big (\frac {\partial u}{\partial x} \Big) ^ {2} + \Big (\frac {\partial v}{\partial x} \Big) ^ {2} \Big ] \Big \}} \\ & {\quad = \frac {1}{u ^ {2} + v ^ {2}} (u ^ {2} + v ^ {2}) | f ^ {\prime} (z) | ^ {2} = | f ^ {\prime} (z) | ^ {2}} \end{array}
$$

(2) 由于

$$
\begin{array}{c} \frac {\partial | f | ^ {2}}{\partial x} = 2 u \frac {\partial u}{\partial x} + 2 v \frac {\partial v}{\partial x} \\ \frac {\partial^ {2} | f | ^ {2}}{\partial x ^ {2}} = 2 \left(\frac {\partial u}{\partial x}\right) ^ {2} + 2 \left(\frac {\partial v}{\partial x}\right) ^ {2} + 2 u \frac {\partial^ {2} u}{\partial x ^ {2}} + 2 v \frac {\partial^ {2} v}{\partial x ^ {2}} \\ \frac {\partial | f | ^ {2}}{\partial y} = 2 u \frac {\partial u}{\partial y} + 2 v \frac {\partial v}{\partial y} \end{array}
$$

$$
\frac {\partial^ {2} | f (z) | ^ {2}}{\partial y ^ {2}} = 2 \left(\frac {\partial u}{\partial y}\right) ^ {2} + 2 \left(\frac {\partial v}{\partial y}\right) ^ {2} + 2 u \frac {\partial^ {2} u}{\partial y ^ {2}} + 2 v \frac {\partial^ {2} v}{\partial y ^ {2}}
$$

由于 $f(z) = u + \mathrm{i}v$ 为一解析函数，其实部、虚部满足C-R条件，且均为调和函数，于是

$$
\begin{array}{l} \left(\frac {\partial^ {2}}{\partial x ^ {2}} + \frac {\partial^ {2}}{\partial y ^ {2}}\right) | f (z) | ^ {2} \\ = 2 \left[ \left(\frac {\partial u}{\partial x}\right) ^ {2} + \left(\frac {\partial v}{\partial x}\right) ^ {2} + \left(- \frac {\partial v}{\partial x}\right) ^ {2} + \left(\frac {\partial u}{\partial x}\right) ^ {2} + 2 u \left(\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}}\right) + 2 v \left(\frac {\partial^ {2} v}{\partial x ^ {2}} + \frac {\partial^ {2} v}{\partial y ^ {2}}\right) \right] \\ = 2 (\mid f ^ {\prime} (z) \mid^ {2} + \mid f ^ {\prime} (z) \mid^ {2}) = 4 \mid f ^ {\prime} (z) \mid^ {2} \end{array}
$$

13. 证明：

(1) $\cos (z_1 + z_2) = \cos z_1\cos z_2 - \sin z_1\sin z_2,$ $\sin (z_1 + z_2) = \sin z_1\cos z_2 + \cos z_1\sin z_2;$ 

(2) $\sin^2 z + \cos^2 z = 1$ ; 

(3) $\sin 2z = 2\sin z\cos z$ 

(4) $\tan 2z = \frac{2\tan z}{1 - \tan^2z};$ 

(5) $\sin \left(\frac{\pi}{2} - z\right) = \cos z;$ 

(6) $\cos (z + \pi) = -\cos z.$ 

$$
\begin{array}{r l} & {\text {证} \quad (1) \qquad \text {左} = \cos (z _ {1} + z _ {2}) = \frac {1}{2} [ \mathrm{e} ^ {\mathrm{i} (z _ {1} + z _ {2})} + \mathrm{e} ^ {- \mathrm{i} (z _ {1} + z _ {2})} ]} \\ & {\text {右} = \cos z _ {1} \cos z _ {2} - \sin z _ {1} \sin z _ {2}} \\ & {\qquad = \frac {\mathrm{e} ^ {\mathrm{i} z _ {1}} + \mathrm{e} ^ {- \mathrm{i} z _ {1}}}{2} \frac {\mathrm{e} ^ {\mathrm{i} z _ {2}} + \mathrm{e} ^ {- \mathrm{i} z _ {2}}}{2} - \frac {\mathrm{e} ^ {\mathrm{i} z _ {1}} - \mathrm{e} ^ {- \mathrm{i} z _ {1}}}{2 \mathrm{i}} \frac {\mathrm{e} ^ {\mathrm{i} z _ {2}} - \mathrm{e} ^ {- \mathrm{i} z _ {2}}}{2 \mathrm{i}}} \\ & {= \frac {\mathrm{e} ^ {\mathrm{i} (z _ {1} + z _ {2})} + \mathrm{e} ^ {\mathrm{i} (z _ {1} - z _ {2})} + \mathrm{e} ^ {- \mathrm{i} (z _ {1} - z _ {2})} + \mathrm{e} ^ {- \mathrm{i} (z _ {1} + z _ {2})} + \mathrm{e} ^ {\mathrm{i} (z _ {1} + z _ {2})} - \mathrm{e} ^ {\mathrm{i} (z _ {1} - z _ {2})} - \mathrm{e} ^ {- \mathrm{i} (z _ {1} - z _ {2})} + \mathrm{e} ^ {- \mathrm{i} (z _ {1} + z _ {2})}}{4}} \\ & {= \frac {\mathrm{e} ^ {\mathrm{i} (z _ {1} + z _ {2})} + \mathrm{e} ^ {- \mathrm{i} (z _ {1} + z _ {2})}}{2},} \end{array}
$$

可见左 $=$ 右.即

$$
\begin{array}{r l} & {\cos (z _ {1} + z _ {2}) = \cos z _ {1} \cos z _ {2} - \sin z _ {1} \sin z _ {2}} \\ & {\text {左} = \sin (z _ {1} + z _ {2}) = \frac {1}{2 \mathrm{i}} \Big [ \mathrm{e} ^ {\mathrm{i} (z _ {1} + z _ {2})} - \mathrm{e} ^ {- \mathrm{i} (z _ {1} + z _ {2})} \Big ]} \\ & {\text {右} = \sin z _ {1} \cos z _ {2} + \cos z _ {1} \sin z _ {2}} \\ & {\quad = \frac {1}{2 \mathrm{i}} (\mathrm{e} ^ {\mathrm{i} z _ {1}} - \mathrm{e} ^ {- \mathrm{i} z _ {1}}) \frac {1}{2} (\mathrm{e} ^ {\mathrm{i} z _ {2}} + \mathrm{e} ^ {- \mathrm{i} z _ {2}}) + \frac {1}{2} (\mathrm{e} ^ {\mathrm{i} z _ {1}} + \mathrm{e} ^ {- \mathrm{i} z _ {1}}) \frac {1}{2 \mathrm{i}} (\mathrm{e} ^ {\mathrm{i} z _ {2}} - \mathrm{e} ^ {- \mathrm{i} z _ {2}})} \\ & {\quad = \frac {1}{4 \mathrm{i}} [ \mathrm{e} ^ {\mathrm{i} (z _ {1} + z _ {2})} + \mathrm{e} ^ {\mathrm{i} (z _ {1} - z _ {2})} - \mathrm{e} ^ {- \mathrm{i} (z _ {1} - z _ {2})} - \mathrm{e} ^ {- \mathrm{i} (z _ {1} + z _ {2})} ]} \\ & {\quad + \frac {1}{4 \mathrm{i}} [ \mathrm{e} ^ {\mathrm{i} (z _ {1} + z _ {2})} - \mathrm{e} ^ {\mathrm{i} (z _ {1} - z _ {2})} + \mathrm{e} ^ {- \mathrm{i} (z _ {1} - z _ {2})} - \mathrm{e} ^ {- \mathrm{i} (z _ {1} + z _ {2})} ]} \end{array}
$$

$$
\begin{array}{l} = \frac {1}{4 \mathrm{i}} \left[ 2 \mathrm{e} ^ {\mathrm{i} (z _ {1} + z _ {2})} - 2 \mathrm{e} ^ {- \mathrm{i} (z _ {1} + z _ {2})} \right] \\ = \frac {1}{2 \mathrm{i}} \left[ \mathrm{e} ^ {\mathrm{i} (z _ {1} + z _ {2})} - \mathrm{e} ^ {- \mathrm{i} (z _ {1} + z _ {2})} \right] \end{array}
$$

可见左=右.即

$$
\sin (z _ {1} + z _ {2}) = \sin z _ {1} \cos z _ {2} + \cos z _ {1} \sin z _ {2}
$$

(2) 

$$
\begin{array}{r l} \sin^ {2} z + \cos^ {2} z & = \left(\frac {\mathrm{e} ^ {\mathrm{i} z} - \mathrm{e} ^ {- \mathrm{i} z}}{2 \mathrm{i}}\right) ^ {2} + \left(\frac {\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}}{2}\right) ^ {2} \\ & = - \frac {1}{4} (\mathrm{e} ^ {2 \mathrm{i} z} - 2 + \mathrm{e} ^ {- 2 \mathrm{i} z}) + \frac {1}{4} (\mathrm{e} ^ {2 \mathrm{i} z} + 2 + \mathrm{e} ^ {- 2 \mathrm{i} z}) = 1 \end{array}
$$

(3) 

$$
\mathrm{左} = \sin 2 z = \frac {1}{2 \mathrm{i}} (\mathrm{e} ^ {\mathrm{i} 2 z} - \mathrm{e} ^ {- \mathrm{i} 2 z})
$$

$$
\begin{array}{r l} \text {右} & = 2 \sin z \cos z = 2 \frac {1}{2 \mathrm{i}} (\mathrm{e} ^ {\mathrm{i} z} - \mathrm{e} ^ {- \mathrm{i} z}) \frac {1}{2} (\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}) \\ & = \frac {1}{2 \mathrm{i}} (\mathrm{e} ^ {\mathrm{i} 2 z} + 1 - 1 - \mathrm{e} ^ {- \mathrm{i} 2 z}) = \frac {1}{2 \mathrm{i}} (\mathrm{e} ^ {\mathrm{i} 2 z} - \mathrm{e} ^ {- \mathrm{i} 2 z}) \end{array}
$$

可见左=右，即 $\sin2z=2\cos z\sin z$ .

$$
\tan 2 z = \frac {\sin 2 z}{\cos 2 z} = \frac {2 \sin z \cos z}{\cos^ {2} z - \sin^ {2} z} = 2 \frac {\sin z}{\cos z} / \left[ 1 - \left(\frac {\sin z}{\cos z}\right) ^ {2} \right] = \frac {2 \tan z}{1 - \tan^ {2} z}
$$

(5) 由(1)知，

$$
\begin{array}{r l} \sin \left(\frac {\pi}{2} - z\right) & = \sin \left[ \frac {\pi}{2} + (- z) \right] = \sin \frac {\pi}{2} \cos (- z) + \cos \frac {\pi}{2} \sin (- z) \\ & = \cos (- z) = \frac {1}{2} \left(e ^ {i (- z)} + e ^ {- i (- z)}\right) = \frac {1}{2} \left(e ^ {i z} + e ^ {- i z}\right) \\ & = \cos z \end{array}
$$

(6) 由(1)得，

$$
\cos (z + \pi) = \cos z \cos \pi - \sin z \sin \pi = - \cos z
$$

14. 化简：

(1) $e^{1+\pi i}+\cos i$ ; (2) $ch\frac{\pi}{4}i$ ; (3) $\cos(i\ln 5)$ . 

解

$$
\begin{array}{r l} \mathrm{e} ^ {1 + \pi \mathrm{i}} + \cos \mathrm{i} & = \mathrm{ee} ^ {\pi \mathrm{i}} + \frac {1}{2} (\mathrm{e} ^ {\mathrm{i} \cdot \mathrm{i}} + \mathrm{e} ^ {- \mathrm{i} \cdot \mathrm{i}}) = \mathrm{e} (\cos \pi + \mathrm{i} \sin \pi) + \frac {1}{2} (\mathrm{e} ^ {- 1} + \mathrm{e} ^ {1}) \\ & = - \mathrm{e} + \frac {1}{2} (\mathrm{e} ^ {1} + \mathrm{e} ^ {- 1}) = - \frac {1}{2} (\mathrm{e} ^ {1} - \mathrm{e} ^ {- 1}) \\ & = - \mathrm{sh} 1 \end{array} \tag {1}
$$

(2) 

$$
\operatorname{ch} \frac {\pi}{4} \mathrm{i} = \frac {1}{2} \left(\mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}} + \mathrm{e} ^ {- \frac {\pi}{4} \mathrm{i}}\right) = \cos \frac {\pi}{4} = \frac {\sqrt {2}}{2}
$$

(3) 

$$
\cos (\mathrm{i} \ln 5) = \frac {1}{2} \left(\mathrm{e} ^ {\mathrm{i} \cdot \mathrm{i} \ln 5} + \mathrm{e} ^ {- \mathrm{i} \cdot \mathrm{i} \ln 5}\right) = \frac {1}{2} \left(\mathrm{e} ^ {\ln 5} + \mathrm{e} ^ {- \ln 5}\right) = \frac {1}{2} \left(5 + \frac {1}{5}\right) = \frac {1 3}{5}
$$

15. 已知 $f(z) = \frac{\ln\left(\frac{1}{2} + z^2\right)}{\sin\left(\frac{1 + \mathrm{i}}{4}\pi z\right)}$ ，求 $|f'(1 - \mathrm{i})|$ 及 $\arg f'(1 - \mathrm{i})$ .

解 由于

$$
f ^ {\prime} (z) = \frac {\frac {2 z}{\frac {1}{2} + z ^ {2}} \sin \left(\frac {1 + \mathrm{i}}{4} \pi z\right) - \ln \left(\frac {1}{2} + z ^ {2}\right) \cos \left(\frac {1 + \mathrm{i}}{4} \pi z\right) \frac {1 + \mathrm{i}}{4} \pi}{\sin^ {2} \left(\frac {1 + \mathrm{i}}{4} \pi z\right)}
$$

且函数 $f(z)$ 不解析点满足

$$
\sin \left(\frac {1 + \mathrm{i}}{4} \pi z\right) = 0, \frac {1 + \mathrm{i}}{4} \pi z = k \pi , z = \frac {4 k}{1 + \mathrm{i}}, k = 0, \pm 1, \pm 2, \dots
$$

而

$$
f ^ {\prime} (1 - \mathrm{i}) = f ^ {\prime} (z) \mid_ {z = 1 - \mathrm{i}} = \frac {4}{1 7} (5 + \mathrm{i} 3)
$$

从而

$$
\left| f ^ {\prime} (1 - \mathrm{i}) \right| = \left| \frac {4}{1 7} (5 + \mathrm{i} 3) \right| = \frac {4}{1 7} \sqrt {3 4}
$$

$$
\arg f ^ {\prime} (1 - \mathrm{i}) = \arg \frac {4}{1 7} (5 + 3 \mathrm{i}) = \arctan \frac {3}{5}
$$

16. 求 $\mathrm{Ln}(-\mathrm{i}), \mathrm{Ln}(-3 + 4\mathrm{i})$ 和它们的主值.

解

$$
\begin{array}{r l} \mathrm{Ln(-i)} & = \ln | - \mathrm{i} | + \mathrm{i} (\arg (- \mathrm{i}) + 2 k \pi) = \mathrm{i} \left(- \frac {\pi}{2} + 2 k \pi\right) \\ & = \mathrm{i} \pi \left(2 k - \frac {1}{2}\right), \quad k = 0, \pm 1, \pm 2, \dots \end{array}
$$

$$
\ln (- \mathrm{i}) = \ln | - \mathrm{i} | + \operatorname{iarg} (- \mathrm{i}) = - \frac {\pi \mathrm{i}}{2}
$$

$$
\begin{array}{r l} \mathrm{Ln} (- 3 + 4 \mathrm{i}) & = \ln | - 3 + 4 \mathrm{i} | + \mathrm{i} [ \arg (- 3 + 4 \mathrm{i}) + 2 k \pi ] \\ & = \ln 5 + \mathrm{i} \left[ (\pi - \arctan \frac {4}{3}) + 2 k \pi \right] \\ & = \ln 5 - \mathrm{i} \left[ \arctan \frac {4}{3} - (2 k + 1) \pi \right], \quad k = 0, \pm 1, \pm 2, \dots \end{array}
$$

$$
\ln (- 3 + 4 \mathrm{i}) = \ln | - 3 + 4 \mathrm{i} | + \operatorname{iarg} (- 3 + 4 \mathrm{i}) = \ln 5 + \mathrm{i} \left(\pi - \arctan \frac {4}{3}\right)
$$

17. 求 $\mathrm{e}^{1 - \mathrm{i}\frac{\pi}{2}}, \exp \left(\frac{1 - \mathrm{i}\pi}{4}\right), 3^{\mathrm{i}}$ 和 $(1 + \mathrm{i})^{\mathrm{i}}$ 的值.

解

$$
\mathrm{e} ^ {1 - \mathrm{i} \frac {\pi}{2}} = \mathrm{ee} ^ {- \mathrm{i} \frac {\pi}{2}} = \mathrm{e} \left(\cos \frac {\pi}{2} - \mathrm{i} \sin \frac {\pi}{2}\right) = - \mathrm{ie}
$$

$$
\exp \left(\frac {1 - \mathrm{i} \pi}{4}\right) = \mathrm{e} ^ {\frac {1}{4}} \mathrm{e} ^ {- \mathrm{i} \frac {\pi}{4}} = \mathrm{e} ^ {\frac {1}{4}} \left(\cos \frac {\pi}{4} - \mathrm{i} \sin \frac {\pi}{4}\right) = \frac {\sqrt {2}}{2} \mathrm{e} ^ {\frac {1}{4}} (1 - \mathrm{i})
$$

$$
3 ^ {i} = e ^ {i \mathrm{Ln} 3} = e ^ {i [ \ln 3 + i (\arg 3 + 2 k \pi) ]} = e ^ {- 2 k \pi} e ^ {i \ln 3}.
$$

$$
= \mathrm{e} ^ {- 2 k \pi} (\cos \ln 3 + \mathrm{i} \sin \ln 3) \quad k = 0, \pm 1, \pm 2, \dots
$$

$$
(1 + \mathrm{i}) ^ {\mathrm{i}} = \mathrm{e} ^ {\mathrm{i} \ln (1 + \mathrm{i})} = \mathrm{e} ^ {\mathrm{i} [ \ln | 1 + \mathrm{i} | + \mathrm{i} (\arg (1 + \mathrm{i}) + 2 k \pi) ]}
$$

$$
\begin{array}{r l} = \mathrm{e} ^ {\mathrm{i} \frac {\ln 2}{2} - \left(\frac {\pi}{4} + 2 k \pi\right)} & = \mathrm{e} ^ {- \pi \left(\frac {1}{4} + 2 k\right)} \left(\cos \frac {\ln 2}{2} + \mathrm{i} \sin \frac {\ln 2}{2}\right) \\ & k = 0, \pm 1, \pm 2, \dots \end{array}
$$

18. 解方程 $\ln z = 2 - \mathrm{i}\frac{\pi}{6}$ .

解 由于 $\ln z = \ln |z| + \mathrm{iarg}z$ ，代入原方程，得

$$
\ln | z | + \mathrm{iarg} z = 2 - \mathrm{i} \frac {\pi}{6}
$$

或

$$
\left\{ \begin{array}{l l} \ln | z | = 2, & | z | = e ^ {2} \\ \arg z = - \frac {\pi}{6}, & \arg z = - \frac {\pi}{6} \end{array} \right.
$$

故原方程的解为

$$
z = | z | \mathrm{e} ^ {\mathrm{i} \arg z} = \mathrm{e} ^ {2} \mathrm{e} ^ {- \mathrm{i} \frac {\pi}{6}} = \mathrm{e} ^ {2} \left(\cos \frac {\pi}{6} - \mathrm{i} \sin \frac {\pi}{6}\right) = \mathrm{e} ^ {2} \left(\frac {\sqrt {3}}{2} - \mathrm{i} \frac {1}{2}\right)
$$

B 类

1. 证明: C-R 方程的极坐标形式是

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \frac {\partial v}{\partial \theta}, \quad \frac {\partial v}{\partial r} = - \frac {1}{r} \frac {\partial u}{\partial \theta}
$$

证 令 $x = r\cos \theta, y = r\sin \theta$ ，利用复合函数求导法则和 $u, v$ 满足 C-R 条件，得

$$
\frac {\partial u}{\partial r} = \frac {\partial u}{\partial x} \cos \theta + \frac {\partial u}{\partial y} \sin \theta
$$

$$
\frac {\partial v}{\partial \theta} = \frac {\partial v}{\partial x} (- r \sin \theta) + \frac {\partial v}{\partial y} r \cos \theta = \frac {\partial u}{\partial y} r \sin \theta + \frac {\partial u}{\partial x} r \cos \theta = r \frac {\partial u}{\partial r}
$$

即 $\frac{\partial u}{\partial r} = \frac{1}{r}\frac{\partial v}{\partial\theta}$ . 又

$$
\frac {\partial u}{\partial \theta} = \frac {\partial u}{\partial x} (- r \sin \theta) + \frac {\partial u}{\partial y} r \cos \theta
$$

$$
\begin{array}{r l} \frac {\partial v}{\partial r} & = \frac {\partial v}{\partial x} \cos \theta + \frac {\partial v}{\partial y} \sin \theta = - \frac {\partial u}{\partial y} \cos \theta + \frac {\partial u}{\partial x} \sin \theta \\ & = - \frac {1}{r} \left(\frac {\partial u}{\partial y} r \cos \theta - \frac {\partial u}{\partial x} r \sin \theta\right) = - \frac {1}{r} \frac {\partial u}{\partial \theta} \end{array}
$$

总之，有 $\frac{\partial u}{\partial r} = \frac{1}{r}\frac{\partial v}{\partial\theta},\frac{\partial v}{\partial r} = -\frac{1}{r}\frac{\partial u}{\partial\theta}$ 

2. 决定实常数 $k$ 使得下列函数解析：

(1) $f(z) = \frac{(x + k) - \mathrm{i}y}{x^2 + y^2 + 2x + 1}, (z = x + \mathrm{i}y \neq -1);$ 

(2) $f(z) = \mathrm{e}^{x}(\cos ky + \mathrm{i}\sin ky).$ 

解 (1)

$$
u = \frac {x + k}{(x + 1) ^ {2} + y ^ {2}}, v = \frac {- y}{(x + 1) ^ {2} + y ^ {2}}
$$

$$
\frac {\partial u}{\partial x} = \frac {(x + 1) ^ {2} + y ^ {2} - 2 (x + 1) (x + k)}{[ (x + 1) ^ {2} + y ^ {2} ] ^ {2}} = \frac {- x ^ {2} + y ^ {2} - 2 k x + 1 - 2 k}{[ (x + 1) ^ {2} + y ^ {2} ] ^ {2}}
$$

$$
\frac {\partial u}{\partial y} = \frac {- 2 y (x + k)}{[ (x + 1) ^ {2} + y ^ {2} ] ^ {2}}
$$

$$
\frac {\partial v}{\partial x} = \frac {2 y (x + 1)}{[ (x + 1) ^ {2} + y ^ {2} ] ^ {2}}
$$

$$
\frac {\partial v}{\partial y} = \frac {- [ (x + 1) ^ {2} + y ^ {2} ] + 2 y ^ {2}}{[ (x + 1) ^ {2} + y ^ {2} ] ^ {2}} = \frac {- x ^ {2} + y ^ {2} - 2 x - 1}{[ (x + 1) ^ {2} + y ^ {2} ] ^ {2}}
$$

由C-R条件： $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y},\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}.$ 解得 $k = 1$ 

(2) 设 $u = \mathrm{e}^{x}\cos ky, v = \mathrm{e}^{x}\sin ky$ ，则

$$
\frac {\partial u}{\partial x} = \mathrm{e} ^ {x} \cos k y, \frac {\partial u}{\partial y} = - k \mathrm{e} ^ {x} \sin k y
$$

$$
\frac {\partial v}{\partial x} = \mathrm{e} ^ {x} \sin k y, \frac {\partial v}{\partial y} = k \mathrm{e} ^ {x} \cos k y
$$

由C-R条件： $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y},\frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$ 解得 $k = 1$ 

3. 试证

$$
f (z) = \left\{ \begin{array}{l l} 0, & z = 0 \\ \frac {x ^ {3} (1 + \mathrm{i}) - y ^ {3} (1 - \mathrm{i})}{x ^ {2} + y ^ {2}}, & z \neq 0 \end{array} \right.
$$

在点 z=0 处满足 C-R 方程,但不解析.

证 注意到

$$
\lim _ {\Delta x \rightarrow 0} \frac {f (0 + \Delta x) - f (0)}{\Delta x} = \lim _ {\Delta x \rightarrow 0} \frac {\Delta^ {3} x (1 + i)}{\Delta^ {2} x} / \Delta x = 1 + i
$$

故

$$
u _ {x} ^ {\prime} (0, 0) + \mathrm{i} v _ {x} ^ {\prime} (0, 0) = 1 + \mathrm{i}
$$

从而

$$
u _ {x} ^ {\prime} (0, 0) = 1, v _ {x} ^ {\prime} (0, 0) = 1
$$

又

$$
\lim _ {\mathrm{i} \Delta y \rightarrow 0} \frac {f (0 + \mathrm{i} \Delta y) - f (0)}{\mathrm{i} \Delta y} = \lim _ {\Delta y \rightarrow 0} \frac {- (\Delta y) ^ {3} (1 - \mathrm{i})}{(\Delta y) ^ {2}} / \mathrm{i} \Delta y = 1 + \mathrm{i}
$$

故

$$
- \mathrm{i} u _ {y} ^ {\prime} (0, 0) + v _ {y} ^ {\prime} (0, 0) = 1 + \mathrm{i}
$$

从而

$$
u _ {y} ^ {\prime} (0, 0) = - 1, v _ {y} ^ {\prime} (0, 0) = 1
$$

可见

$$
u _ {x} ^ {\prime} (0, 0) = v _ {y} ^ {\prime} (0, 0), \quad u _ {y} ^ {\prime} (0, 0) = - v _ {x} ^ {\prime} (0, 0)
$$

但

$$
\begin{array}{r l} \lim _ {z \to 0 \atop (y = k x)} \frac {f (z) - f (0)}{z - 0} & = \lim _ {x \to 0} \frac {x ^ {3} [ (1 + i) - k ^ {3} (1 - i) ]}{x ^ {2} (1 + k ^ {2}) x (1 + i k)} \\ & = \frac {(1 + i) - k ^ {3} (1 - i)}{(1 + k ^ {2}) (1 + i k)} \quad (k \neq 0) \end{array}
$$

由 k 的任意性, 知函数 $f(z)$ 在原点处不可导, 故在原点处不解析.

4. 在 $w = u(x, y) + \mathrm{i}v(x, y)$ 里，将 $z = x + \mathrm{i}y$ 与 $\bar{z} = x - \mathrm{i}y$ 形式地看作独立变数，写作 $w = F(z, \bar{z})$ ，试证C-R方程可表示为

$$
\frac {\partial F (z , \bar {z})}{\partial \bar {z}} = 0
$$

证 由于 $x = \frac{z + \overline{z}}{2}, y = \frac{z - \overline{z}}{2\mathrm{i}}$ ，根据复合函数求导法则，有

$$
\begin{array}{r l} \frac {\partial F}{\partial \bar {z}} & = \frac {\partial u}{\partial \bar {z}} + \mathrm{i} \frac {\partial v}{\partial \bar {z}} = \frac {\partial u}{\partial x} \cdot \frac {1}{2} + \frac {\partial u}{\partial y} \left(- \frac {1}{2 \mathrm{i}}\right) + \mathrm{i} \left[ \frac {\partial v}{\partial x} \cdot \frac {1}{2} + \frac {\partial v}{\partial y} \left(- \frac {1}{2 \mathrm{i}}\right) \right] \\ & = \frac {1}{2} \left(\frac {\partial u}{\partial x} - \frac {\partial v}{\partial y}\right) + \frac {\mathrm{i}}{2} \left(\frac {\partial v}{\partial x} + \frac {\partial u}{\partial y}\right) \end{array}
$$

可见 C-R 方程可表示为

$$
\frac {\partial F}{\partial \bar {z}} = 0
$$

6. 设 $z = r\mathrm{e}^{\mathrm{i}\theta}$ , 试证

$$
\operatorname{Re} [ \ln (z - 1) ] = \frac {1}{2} \ln (1 + r ^ {2} - 2 r \cos \theta)
$$

证 由于

$$
\begin{array}{r l} \ln (z - 1) & = \ln (r e ^ {i \theta} - 1) = \ln (r \cos \theta + i r \sin \theta - 1) \\ & = \ln \sqrt {(r \cos \theta - 1) ^ {2} + r ^ {2} \sin^ {2} \theta} + i \arg (r \cos \theta - 1 + i r \sin \theta) \\ & = \frac {1}{2} \ln (r ^ {2} + 1 - 2 r \cos \theta) + i \arg (r \cos \theta - 1 + i r \sin \theta) \end{array}
$$

故.

$$
\operatorname{Re} [ \ln (z - 1) ] = \frac {1}{2} \ln (1 + r ^ {2} - 2 r \cos \theta)
$$

7. 若 $u = u(x^{2} - y^{2})$ 是调和函数，试求解析函数 $f(z) = u + \mathrm{i}v$ .

解 由于 $u = u(x^{2} - y^{2})$ 是调和函数，且

$$
\frac {\partial u}{\partial x} = u ^ {\prime} 2 x, \quad \frac {\partial^ {2} u}{\partial x ^ {2}} = 2 u ^ {\prime} + u ^ {\prime \prime} 4 x ^ {2}
$$

$$
\frac {\partial u}{\partial y} = u ^ {\prime} (- 2 y), \quad \frac {\partial^ {2} u}{\partial y ^ {2}} = - 2 u ^ {\prime} + u ^ {\prime \prime} 4 y ^ {2}
$$

有

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 4 u ^ {\prime \prime} (x ^ {2} - y ^ {2}) (x ^ {2} + y ^ {2}) = 0
$$

或

$$
u ^ {\prime \prime} (x ^ {2} - y ^ {2}) = 0
$$

解得

$$
u = u \left(x ^ {2} - y ^ {2}\right) = C _ {1} \left(x ^ {2} - y ^ {2}\right) + C _ {2}
$$

又设

$$
v = C _ {1} 2 x y + C _ {3}
$$

则

$$
f (z) = u + \mathrm{i} v = C _ {1} \left[ \left(x ^ {2} - y ^ {2}\right) + \mathrm{i} 2 x y \right] + C _ {2} + \mathrm{i} C _ {3} = C _ {1} z ^ {2} + C (C = C _ {2} + \mathrm{i} C _ {3})
$$

为所求的解析函数.

8. 若函数 $f(z)$ 在上半 $z$ 平面内解析，试证函数 $\overline{f(\bar{z})}$ 在下半 $z$ 平面内解析.

证法1 设 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，则 $\overline{f(\bar{z})} = u(x, -y) - \mathrm{i}v(x, -y)$ .

若 $f(z)$ 解析，则 $u, v$ 满足C-R条件：

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x}
$$

因此对于 $\operatorname{Im} z < 0$ 内的任一点 $z = x + \mathrm{i}y$ ，有

$$
\begin{array}{r l} \frac {\partial}{\partial x} u (x, - y) & = \frac {\partial v (x , - y)}{\partial (- y)} = \frac {\partial v (x , - y)}{\partial y} \frac {\partial y}{\partial (- y)} = \frac {\partial [ - v (x , - y) ]}{\partial y} \\ \frac {\partial}{\partial y} u (x, - y) & = \frac {\partial u (x , - y)}{\partial (- y)} \frac {\partial (- y)}{\partial y} = - \frac {\partial u (x , - y)}{\partial (- y)} = - \left[ - \frac {\partial v (x , - y)}{\partial x} \right] \\ & = - \frac {\partial [ - v (x , - y) ]}{\partial x} \end{array}
$$

上述两式表明 $\overline{f(\bar{z})}$ 的实部、虚部在 $\operatorname{Im} z < 0$ 内满足 C-R 条件，显然 $u(x, -y)$ 与 $-v(x, -y)$ 在 $\operatorname{Im} z < 0$ 内可微，故函数 $\overline{f(\bar{z})}$ 在 $\operatorname{Im} z < 0$ 内处处解析.

证法2 令 $g(z) = \overline{f(\bar{z})}$ , 对于 $\operatorname{Im} z < 0$ 内的任一点 $z_0$ , 则 $\bar{z}_0$ 属于 $\operatorname{Im} z > 0$ 内的点, 注意到 $f(z)$ 在 $\operatorname{Im} z > 0$ 内解析, 于是有

$$
\begin{array}{r l}\lim _ {z \rightarrow z _ {0}} \frac {g (z) - g (z _ {0})}{z - z _ {0}}&= \lim _ {z \rightarrow z _ {0}} \frac {\overline {{f (\bar {z})}} - \overline {{f (\bar {z} _ {0})}}}{z - z _ {0}}\\&= \lim _ {z \rightarrow z _ {0}} \left[ \frac {f (\bar {z}) - f (\bar {z} _ {0})}{\bar {z} - \bar {z} _ {0}} \right] = \overline {{f ^ {\prime} (\bar {z} _ {0})}}\end{array}
$$

即 $g(z) = \overline{f(\bar{z})}$ 在点 $z_0$ 处可导，且 $g'(z_0) = \overline{f'(\bar{z}_0)}$ 由点 $z_0$ 的任意性，知 $\overline{f(\bar{z})}$ 在 $\operatorname{Im} z < 0$ 内处处解析.

9. 下列关系是否正确？

(1) $\overline{\mathrm{e}^z} = \mathrm{e}^{\overline{z}}$ ; (2) $\overline{\cos z} = \cos \overline{z}$ ; (3) $\overline{\sin z} = \sin \overline{z}$ . 

解 (1) $\overline{\mathrm{e}^z} = \overline{\mathrm{e}^x(\cos y + \mathrm{i}\sin y)} = \mathrm{e}^x (\cos y - \mathrm{i}\sin y) = \mathrm{e}^{x - \mathrm{i}y} = \mathrm{e}^{\bar{z}}.$ 

(2) 

$$
\overline {{\cos z}} = \overline {{\left(\frac {\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}}{2}\right)}} = \frac {1}{2} \left(\mathrm{e} ^ {\overline {{\mathrm{i} z}}} + \mathrm{e} ^ {- \overline {{\mathrm{i} z}}}\right) = \frac {1}{2} \left(\mathrm{e} ^ {- \mathrm{i} \bar {z}} + \mathrm{e} ^ {\mathrm{i} \bar {z}}\right) = \cos \bar {z}.\tag{3}
$$

$$
\begin{array}{r l} \overline {{\sin z}} & = \overline {{\frac {1}{2 i} (e ^ {i z} - e ^ {- i z})}} = \frac {1}{2 i} (e ^ {\overline {{i z}}} - e ^ {\overline {{- i z}}}) = \frac {1}{- 2 i} (e ^ {- i \bar {z}} - e ^ {i \bar {z}}) \\ & = \frac {1}{2 i} (e ^ {i \bar {z}} - e ^ {- i \bar {z}}) = \sin \bar {z}. \end{array}
$$

10. 找出下列方程的全部解.

(1) $1 + e^{z} = 0$ ; (2) $\sin z + \cos z = 0$ ; (3) $\sin z = ch4$ . 

解（1）原方程等价于 $\mathrm{e}^z = -1$ ，于是它的解为

$$
z = \mathrm{Ln} (- 1) = \ln | - 1 | + \mathrm{i} (\arg (- 1) + 2 k \pi) = \mathrm{i} \pi (1 + 2 k) \quad k = 0, \pm 1, \pm 2, \dots
$$

(2) 由于 $\sin z = -\cos z, \frac{\mathrm{e}^{\mathrm{i}z} - \mathrm{e}^{-\mathrm{i}z}}{2\mathrm{i}} = -\frac{1}{2} (\mathrm{e}^{\mathrm{i}z} + \mathrm{e}^{-\mathrm{i}z})$ ，故

$$
\mathrm{e} ^ {2 \mathrm{i} z} - 1 = - \mathrm{i} (\mathrm{e} ^ {2 \mathrm{i} z} + 1)
$$

$$
\begin{array}{r l} \mathrm{e} ^ {2 \mathrm{i} z} & = \frac {1 - \mathrm{i}}{1 + \mathrm{i}} \\ z & = \frac {1}{2 \mathrm{i}} \mathrm{Ln} \left(\frac {1 - \mathrm{i}}{1 + \mathrm{i}}\right) = \frac {1}{2 \mathrm{i}} \mathrm{Ln} (- \mathrm{i}) = \frac {1}{2 \mathrm{i}} [ \ln | - \mathrm{i} | + \mathrm{i} (\arg (- \mathrm{i}) + 2 k \pi) ] \\ & = \frac {\mathrm{i}}{2 \mathrm{i}} \left(- \frac {\pi}{2} + 2 k \pi\right) = \left(k - \frac {1}{4}\right) \pi \quad k = 0, \pm 1, \pm 2, \dots \end{array}
$$

(3) 由 $\sin z = \operatorname{ch} 4$ ，令 $z = x + \mathrm{i}y$ ，得

$$
\begin{array}{l} \frac {\mathrm{e} ^ {\mathrm{i} z} - \mathrm{e} ^ {- \mathrm{i} z}}{2 \mathrm{i}} = \frac {1}{2 \mathrm{i}} [ \mathrm{e} ^ {\mathrm{i} (x + \mathrm{i} y)} - \mathrm{e} ^ {- \mathrm{i} (x + \mathrm{i} y)} ] \\ = \frac {1}{2 \mathrm{i}} [ \mathrm{e} ^ {- y} (\cos x + \mathrm{i} \sin x) - \mathrm{e} ^ {y} (\cos x - \mathrm{i} \sin x) ] \\ = \frac {1}{2 \mathrm{i}} [ \cos x (\mathrm{e} ^ {- y} - \mathrm{e} ^ {y}) + \mathrm{i} \sin x (\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}) ] = \text {ch4} \end{array}
$$

或

$$
\cos x \left(\mathrm{e} ^ {- y} - \mathrm{e} ^ {y}\right) + \mathrm{i} \sin x \left(\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}\right) = 2 \mathrm{ich} 4
$$

得

$$
\left\{ \begin{array}{l} \cos x \left(\mathrm{e} ^ {y} - \mathrm{e} ^ {- y}\right) = 0 \\ \sin x \left(\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}\right) = 2 \mathrm{ch} 4 \end{array} \right.\tag{*}
$$

( * * ) 

或

$$
\left\{ \begin{array}{l} \cos x \operatorname{shy} = 0 \\ \sin x \operatorname{chy} = \operatorname{ch4} \end{array} \right.
$$

由 $(\ast)$ 式知 $\cos x = 0$ 或 $\operatorname{sh} y = 0$ ，知 $x = k\pi + \frac{\pi}{2}$ 或 $y = 0$ .

若 $y = 0$ ，则 $\mathrm{ch}y|_{y = 0} = \mathrm{ch}0 = 1$ ，而 $|\sin x|\leqslant 1$ 及 $\mathrm{ch}4\geqslant 1$ ，则（**）式不成立，故

(5) $w=\frac{a}{z}(a>0).$ 

求流动的速度以及流线和等势线的方程.

解 (1) $V(z) = \overline{f'(z)} = \overline{2(z + i)} = 2(\bar{z} - i)$ 为流速，又

$$
f (z) = (z + \mathrm{i}) ^ {2} = [ x + \mathrm{i} (y + 1) ] ^ {2} = x ^ {2} - (y + 1) ^ {2} + \mathrm{i} 2 x (y + 1)
$$

知流线和等势线方程分别为 $x(y + 1) = C_1$ 和 $x^{2} - (y + 1)^{2} = C_{2}$ 

(2) 流速 $V(z) = \overline{f'(z)} = 3\overline{z^2} = 3\overline{z}^2$ . 又 $f(z) = z^3 = x(x^2 - 3y^2) + \mathrm{i}y(3x^2 - y^2)$ , 流线方程: $(3x^2 - y^2)y = C_1$ , 等势线方程: $x(x^2 - 3y^2) = C_2$ .

(3) 流速

$$
V (z) = \overline {{{f ^ {\prime} (z)}}} = \overline {{{\left(\frac {1}{z ^ {2} + 1}\right) ^ {\prime}}}} = \overline {{{\left(\frac {- 2 z}{(z ^ {2} + 1) ^ {2}}\right)}}} = \frac {- 2 \bar {z}}{(\bar {z} ^ {2} + 1) ^ {2}}
$$

又

$$
f (z) = \frac {1}{z ^ {2} + 1} = \frac {1}{x ^ {2} - y ^ {2} + 1 + \mathrm{i} 2 x y} = \frac {x ^ {2} - y ^ {2} + 1 - \mathrm{i} 2 x y}{(x ^ {2} - y ^ {2} + 1) ^ {2} + 4 x ^ {2} y ^ {2}}
$$

流线方程为

$$
\frac {x y}{(x ^ {2} - y ^ {2} + 1) ^ {2} + 4 x ^ {2} y ^ {2}} = C _ {1}
$$

等势线方程为

$$
\frac {x ^ {2} - y ^ {2} + 1}{(x ^ {2} - y ^ {2} + 1) ^ {2} + 4 x ^ {2} y ^ {2}} = C _ {2}
$$

(4) 流速 $V(z) = \overline{f'(z)} = \left(-\frac{a\mathrm{i}}{z}\right) = \frac{a\mathrm{i}}{\bar{z}}$ ，又

$$
f (z) = - a \mathrm{i} \ln z = - a \mathrm{i} [ \ln | z | + \mathrm{i} (\arg z + 2 k \pi) ] = a (\arg z + 2 k \pi) - \mathrm{i} a \ln | z |
$$

知流线方程为 $a\ln (x^2 +y^2) = C_1$ ，等势线方程为 $a(\arg z + 2k\pi) = C_2.$ 

(5) 流速 $V(z) = \overline{f'(z)} = \left(-\frac{a}{z^2}\right) = -\frac{a}{(\bar{z})^2}$ . 又

$$
f (z) = \frac {a}{z} = \frac {a}{x + \mathrm{i} y} = \frac {a (x - \mathrm{i} y)}{x ^ {2} + y ^ {2}} = \frac {a x}{x ^ {2} + y ^ {2}} + \mathrm{i} \frac {- a y}{x ^ {2} + y ^ {2}}
$$

流线方程为 $x^{2} + y^{2} + C_{1}y = 0$ ，等势线方程为 $x^{2} + y^{2} + C_{2}x = 0.$ 

## 第三章 复变函数的积分

## 一、内容提要

## § 3.1 复变函数积分的概念

## 1. 积分的定义及计算方法

复变函数积分是定义在复平面上的简单光滑或分段光滑的有向曲线(此类曲线以后简称为曲线或路径)上的积分. 设 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在曲线 $C$ 上连续, 曲线 $C: z = z(t) (\alpha \leqslant t \leqslant \beta)$ , 起点为 $z(\alpha)$ , 终点为 $z(\beta)$ , 则有

(1) $\int_{C} f(z) \mathrm{d}z = \int_{C} u \mathrm{~d}x - v \mathrm{~d}y + \mathrm{i} \int_{C} v \mathrm{~d}x + u \mathrm{~d}y;$ 

(2) $\int_{C} f(z) \, \mathrm{d}z = \int_{a}^{\beta} f(z(t)) z'(t) \, \mathrm{d}t$ . 

## 2. 积分的性质

(1) $\int_{C} \{\alpha f(z) + \beta g(z)\} \mathrm{d}z = \alpha \int_{C} f(z) \mathrm{d}z + \beta \int_{C} g(z) \mathrm{d}z$ ( $\alpha, \beta$ 为任意复常数).

(2) $\int_{C^{-}} f(z) \mathrm{d}z = -\int_{C} f(z) \mathrm{d}z$ ，其中 $C^{-}$ 表示只与 $C$ 方向相反的曲线.

(3) $\int_{C} f(z) \mathrm{d}z = \int_{C_1} f(z) \mathrm{d}z + \int_{C_2} f(z) \mathrm{d}z$ ，其中曲线 $C$ 由曲线 $C_1$ 与 $C_2$ 首尾相接而成.

(4) $\left|\int_{C} f(z) \mathrm{d}z\right| \leqslant \int_{C} |f(z)| |\mathrm{d}z| = \int_{C} |f(z)| \mathrm{d}s \leqslant ML$ ，其中 $L$ 为曲线 $C$ 之长度， $M$ 为 $|f(z)|$ 在 $C$ 上的上界。

## § 3.2 Cauchy 积分定理

## 1. Cauchy-Gourssat 定理

(1) 若函数 $f(z)$ 在简单光滑或分段光滑的正向闭曲线(此类曲线以后简称为闭曲线或闭路)C 上及其内部解析, 则 $\oint_{c}f(z)\mathrm{d}z=0;$ 

(2) 若函数 $f(z)$ 在单连通区域 $B$ 内解析, $C$ 为 $B$ 内的任一条闭路, 则 $\oint_{C} f(z) \mathrm{d}z = 0$ .

## 2. 不定积分与原函数

(1) 设 $f(z)$ 为单连域 $B$ 内的一解析函数, 而 $C_1$ 和 $C_2$ 为在 $B$ 内连接点 $z_0$ 与$z$ 的任意两条路径, 则有 $\int_{C_1} f(z) \mathrm{d} z = \int_{C_2} f(z) \mathrm{d} z$ , 即单连域内解析函数的积分与积分路径无关.

(2) 设 $f(z)$ 在单连域 $B$ 内解析, 则 $F(z) = \int_{z_0}^z f(\zeta) \mathrm{d}\zeta$ (因此积分与路径无关, 故当 $z_0 \in B$ 固定时, $F(z)$ 为 $z$ 的单值函数) 也在 $B$ 内解析, 且 $F'(z) = f(z)$ .

(3) 同实函数的情形一样, 我们称 $F(z)$ 为 $f(z)$ 的一个原函数, $F(z) + c(c$ 为复常数) 称为 $f(z)$ 的不定积分.

(4) Newton-Leibniz 公式: 若 $f(z)$ 在单连域 $B$ 内解析, $H(z)$ 是 $f(z)$ 的一个原函数, 则

$$
\int_ {z _ {1}} ^ {z _ {2}} f (z) \mathrm{d} z = H (z _ {2}) - H (z _ {1}) \quad (z _ {1}, z _ {2} \in B)
$$

## 3. 复合闭路定理

设闭路 $C_{1}, C_{2}, \cdots, C_{n}$ 在闭路 C 的内部，闭路 $C_{1}, C_{2}, \cdots, C_{n}$ 互不相交也互不包含，则称

$$
\Gamma = C + C _ {1} ^ {-} + C _ {2} ^ {-} + \dots + C _ {n} ^ {-}
$$

为一个复合闭路.那么我们有：

(1) 复合闭路定理: 设 $f(z)$ 在复合闭路 $\Gamma = C + C_{1}^{-} + C_{2}^{-} + \cdots + C_{n}^{-}$ 上及以其为边界的区域 D 内解析, 则

$$
\oint_ {r} f (z) \mathrm{d} z = 0
$$

即

$$
\oint_ {C} f (z) \mathrm{d} z = \sum_ {k = 1} ^ {n} \oint_ {C _ {k}} f (z) \mathrm{d} z
$$

(2) 闭路变形原理. 特别地若区域 $D$ 是由内外两条闭路 $C, K$ 所围成的环形域, 而 $f(z)$ 在 $D$ 内及其边界 $C, K$ 上解析, 则有

$$
\oint_ {C} f (z) \mathrm{d} z = \oint_ {K} f (z) \mathrm{d} z
$$

## § 3.3 Cauchy 积分公式

## 1. Cauchy 积分公式

设 $f(z)$ 在闭路 $C$ 上及其内部 $B$ 内解析，而 $z_0$ 是 $B$ 内的任意一点，则

$$
f (z _ {0}) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{z - z _ {0}} \mathrm{d} z
$$

## 2. 高阶求导公式

若 $f(z)$ 在闭路 $C$ 上及其内部 $B$ 内解析，则在 $B$ 内任意一点 $z_0, f(z)$ 有任意阶导数，且有

$$
f ^ {(n)} (z _ {0}) = \frac {n !}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} \mathrm{d} z \quad (n = 1, 2, \dots)
$$

## 3. 几个重要推论

(1) 平均值公式: 设闭路 $C: z = z_0 + \operatorname{Re}^{\mathrm{i}\theta}(0 \leqslant \theta \leqslant 2\pi, R > 0)$ , $f(z)$ 在 $C$ 上及其内部解析, 则有

$$
f (z _ {0}) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (z _ {0} + \mathrm{Re} ^ {\mathrm{i} \theta} \mathrm{d} \theta) = \frac {1}{2 \pi R} \oint_ {C} f (z) \mathrm{d} s
$$

其中 ds 是 C 上的弧长微分.

(2) Cauchy 不等式: 设 M 是 $\left|f(z)\right|$ 在上述(1)中的圆周 C 上的一个上界, 则有

$$
\left| f ^ {(n)} \left(z _ {0}\right) \right| \leqslant \frac {n ! M}{R ^ {n}}
$$

特别地当 $n = 1$ 时，有

$$
\left| f ^ {\prime} \left(z _ {0}\right) \right| \leqslant \frac {M}{R}
$$

(3) Liouville 定理: 若 $f(z)$ 在整个复平面上解析且有界, 则 $f(z)$ 必为一常数.

(4) 代数基本定理: 任一复系数多项式

$$
f (z) = a _ {0} z ^ {n} + a _ {1} z ^ {n - 1} + \dots + a _ {n - 1} z + a _ {n} \quad (n \geqslant 1, a _ {0} \neq 0)
$$

在复平面上必有零点, 即方程 $f(z)=0$ 必有复根.

## 4. Morera 定理

设 $f(z)$ 在区域 $D$ 内连续，且对于 $D$ 内任意一条其内部含于 $D$ 的简单光滑闭曲线 $C$ 都有

$$
\oint_ {C} f (z) \mathrm{d} z = 0
$$

则 $f(z)$ 在 $D$ 内必解析.

## 二、典型例题剖析

例3.1 设 $C$ 为围绕 $z_0$ 的任一条闭路，求 $\oint_{C} \frac{\mathrm{d}z}{(z - z_0)^n}$ （如图3.1）.

分析 此题因积分曲线 C 为任一闭路, 故无法直接用复变函数积分的计算公式求得, 但是若作以 $z_{0}$ 为圆心的小圆周 K 含于 C 的内部, 则此题可由闭路变形原理化为沿圆周 K 的积分.

解 在 C 的内部作以 $z_{0}$ 为圆心的小圆周 $K: z = z_{0} + r e^{i\theta} \quad (r > 0, 0 \leqslant \theta \leqslant 2\pi)$ ，那么函数 $\frac{1}{(z - z_{0})^{n}}$ 显然在以 $K$ 和 $C$ 为边界的闭环形域上解析，故由闭路变形原理，有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/8afe2464dbb11c172a27b42521bc8417142ab093bd5e75cfe4fbd7ef98f99452.jpg)



图3.1


$$
\begin{array}{r l} \oint_ {C} \frac {\mathrm{d} z}{(z - z _ {0}) ^ {n}} & = \oint_ {K} \frac {\mathrm{d} z}{(z - z _ {0}) ^ {n}} = \int_ {0} ^ {2 \pi} \frac {r \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta}{r ^ {n} \mathrm{e} ^ {\mathrm{i} n \theta}} \\ & = \frac {\mathrm{i}}{r ^ {n - 1}} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {- \mathrm{i} (n - 1) \theta} \mathrm{d} \theta \\ & = \frac {i}{r ^ {n - 1}} \left\{\int_ {0} ^ {2 \pi} \cos (n - 1) \theta \mathrm{d} \theta - \mathrm{i} \int_ {0} ^ {2 \pi} \sin (n - 1) \theta \mathrm{d} \theta \right\} \\ & = \left\{ \begin{array}{l l} 2 \pi \mathrm{i}, & n = 1 \\ 0, & n \neq 0 \end{array} \right. \end{array}
$$

例3.2 求积分 $\int_{C} (z^2 + z + 1) \mathrm{d}z$ 的值, 其中积分路径 $C$ 为连接0到 $2\pi a$ 的摆线: $x = a(\theta - \sin \theta), y = a(1 - \cos \theta)$ .

分析 若用复函数积分计算公式求积分的值,则应先写出 C 的参数方程: $z = z(\theta) = a(\theta - \sin\theta) + i a(1 - \cos\theta)$ , 确定起点参数 $\theta = 0$ , 终点参数 $\theta = 2\pi$ , 然后用公式 $\int_{C} f(z) dz = \int_{0}^{2\pi} f(z(\theta)) z'(\theta) d\theta$ 计算即可. 不过, 只要注意到被积函数 $f(z) = z^{2} + z + 1$ 在复平面上解析, 从而积分与路径无关, 就可以用复积分的 Newton-Leibniz 公式进行简单的计算.

解

$$
\begin{array}{r l} \int_ {C} (z ^ {2} + z + 1) \mathrm{d} z & = \int_ {0} ^ {2 \pi a} (z ^ {2} + z + 1) \mathrm{d} z \\ & = \left(\frac {1}{3} z ^ {3} + \frac {1}{2} z ^ {2} + z\right) \Big | _ {0} ^ {2 \pi a} \\ & = \frac {8}{3} \pi^ {3} a ^ {3} + 2 \pi^ {2} a ^ {2} + 2 \pi a \end{array}
$$

例3.3 设 $f(z)$ 在单连域 $B$ 内解析， $C$ 为 $B$ 内任一条闭路，问

$$
\oint_ {C} \mathrm{Re} [ f (z) ] \mathrm{d} z = 0, \quad \oint_ {C} \mathrm{Im} [ f (z) ] \mathrm{d} z = 0
$$

是否成立？如成立，给出证明；如不成立，举例说明。

分析 由于 $f(z)$ 在单连域 $B$ 内解析, $C$ 为 $B$ 内任一闭路, 因此由 Cauchy-Gourssat 定理应有 $\oint_{C} f(z) \mathrm{d}z = 0$ , 即应有 $\operatorname{Re}\left[\oint_{C} f(z) \mathrm{d}z\right] = 0, \operatorname{Im}\left[\oint_{C} f(z) \mathrm{d}z\right] = 0$ . 但是未必会有 $\oint_{C} \operatorname{Re}[f(z)] \mathrm{d}z = 0, \oint_{C} \operatorname{Im}[f(z)] \mathrm{d}z = 0$ , 原因是这里的被积函数 $\operatorname{Re}[f(z)], \operatorname{Im}[f(z)]$ 未必解析.

解 不一定成立,反例如下:

令 $f(z) = z, C: |z| = 1$ ，则有

$$
\begin{array}{r l} \oint_ {C} \mathrm{Re} [ f (z) ] \mathrm{d} z & = \int_ {0} ^ {2 \pi} \mathrm{Re} [ f (\mathrm{e} ^ {\mathrm{i} \theta}) ] \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} \mathrm{Re} [ \mathrm{e} ^ {\mathrm{i} \theta} ] \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta \end{array}
$$

$$
\begin{array}{r l} & = \int_ {0} ^ {2 \pi} (\cos \theta) \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} \mathrm{i} \cos \theta (\cos \theta + \mathrm{i} \sin \theta) \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} (- \sin \theta \cos \theta + \mathrm{i} \cos^ {2} \theta) \mathrm{d} \theta \\ & = \mathrm{i} \pi \neq 0 \end{array}
$$

$$
\begin{array}{r l} \oint_ {C} \mathrm{Im} [ f (z) ] \mathrm{d} z & = \int_ {0} ^ {2 \pi} \mathrm{Im} [ f (\mathrm{e} ^ {\mathrm{i} \theta}) ] \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} \mathrm{Im} [ \mathrm{e} ^ {\mathrm{i} \theta} ] \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} (- \sin^ {2} \theta + \mathrm{i} \sin \theta \cos \theta) \mathrm{d} \theta \\ & = - \pi \neq 0 \end{array}
$$

例3.4 计算积分 $\oint_{C} \bar{z} \, \mathrm{d}z$ 的值, 其中 $C: |z| = 1$ .

分析 此题当然可用复积分计算公式求解,但是若注意到在圆周 $C:|z|=1$ 上有 $\bar{z}=\frac{1}{z}$ , 则此题可用例 1 直接求出其值.

解 $\oint_{C} \bar{z} \mathrm{d}z = \oint_{C} \frac{1}{z} \mathrm{d}z = 2\pi \mathrm{i}$ （在例3.1中令 $z_0 = 0, n = 1$ 即可）.

例 3.5 求积分 $\oint_{C}\frac{1}{z^{2}-z}dz$ 的值, 其中 $C:|z|=2$ .

分析 如将被积函数分解为 $\frac{1}{z^2 - z} = \frac{1}{z - 1} - \frac{1}{z}$ , 则可用 Cauchy 积分公式简单求得.

解 $\oint_{C} \frac{1}{z^2 - z} \mathrm{d}z = \oint_{C} \frac{1}{z - 1} \mathrm{d}z - \oint_{C} \frac{1}{z} \mathrm{d}z = 2\pi \mathrm{i} - 2\pi \mathrm{i} = 0$ 

例3.6 设 $f(z)$ 在闭路 $C$ 上及其内部解析, 而点 $z = 0$ 和 $z = a$ 在 $C$ 的内部, 证明:

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{z ^ {2} (z - a)} \mathrm{d} z = \frac {1}{a ^ {2}} f (a) - \frac {1}{a ^ {2}} f (0) - \frac {1}{a} f ^ {\prime} (0)
$$

并求积分 $\frac{1}{2\pi\mathrm{i}}\oint_{C}\frac{\sin z}{z^{2}(z - \pi)}\mathrm{d}z$ 的值 $(z = 0,z = \pi$ 均在 $C$ 的内部）.

分析 如将 $\frac{1}{z^2(z - a)}$ 展为部分分式, 即 $\frac{1}{z^2(z - a)} = \frac{1}{a^2} \frac{1}{z - a} - \frac{1}{a^2} \frac{1}{z} - \frac{1}{a} \frac{1}{z^2}$ , 则可用 Cauchy 积分公式或高阶求导公式证之. 当然也可先用复合闭路定理然后再用 Cauchy 积分公式或高阶求导公式证之.

证 因 $\frac{1}{z^2(z - a)}$ 

$$
\begin{array}{r l} & {= \frac {1}{a ^ {2}} \frac {1}{z - a} - \frac {1}{a ^ {2}} \frac {1}{z} - \frac {1}{a} \frac {1}{z ^ {2}}, \text {故}} \\ & {\qquad \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{z ^ {2} (z - a)} \mathrm{d} z} \\ & {\qquad = \frac {1}{2 \pi \mathrm{i}} \cdot \frac {1}{a ^ {2}} \oint_ {C} \frac {f (z)}{z - a} \mathrm{d} z - \frac {1}{2 \pi \mathrm{i}} \frac {1}{a ^ {2}} \oint_ {C} \frac {f (z)}{z} \mathrm{d} z - \frac {1}{2 \pi \mathrm{i}} \frac {1}{a} \oint_ {C} \frac {f (z)}{z ^ {2}} \mathrm{d} z} \\ & {\qquad = \frac {1}{a ^ {2}} f (a) - \frac {1}{a ^ {2}} f (0) - \frac {1}{a} f ^ {\prime} (0)} \end{array}
$$

另证 设 $K_{1}$ 与 $K_{2}$ 分别为以 $z = 0$ 与 $z = a$ 为圆心，半径充分小的小圆周，使 $K_{1}$ 与 $K_{2}$ 含于 $C$ 的内部且它们互不相交也互不包含. 则有

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{z ^ {2} (z - a)} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{i}} \oint_ {K _ {1}} \frac {f (z)}{z ^ {2} (z - a)} \mathrm{d} z + \frac {1}{2 \pi \mathrm{i}} \oint_ {K _ {2}} \frac {f (z)}{z ^ {2} (z - a)} \mathrm{d} z \\ & = \frac {1}{2 \pi \mathrm{i}} \oint_ {K _ {1}} \frac {\overline {{f (z)}}}{\overline {{z - a}}} \mathrm{d} z + \frac {1}{2 \pi \mathrm{i}} \oint_ {K _ {2}} \frac {\overline {{f (z)}}}{\overline {{z ^ {2}}}} \mathrm{d} z \\ & = \left(\frac {f (z)}{z - a}\right) ^ {\prime} \Big | _ {z = 0} + \frac {f (z)}{z ^ {2}} \Big | _ {z = a} \\ & = \frac {1}{a ^ {2}} f (a) + \frac {f ^ {\prime} (z) (z - a) - f (z)}{(z - a) ^ {2}} \Big | _ {z = 0} \\ & = \frac {1}{a ^ {2}} f (a) - \frac {1}{a ^ {2}} f (0) - \frac {1}{a} f ^ {\prime} (0) \end{array}
$$

由此即得

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {\sin z}{z ^ {2} (z - \pi)} \mathrm{d} z = \frac {1}{\pi^ {2}} \sin \pi - \frac {1}{\pi^ {2}} \sin 0 - \frac {1}{\pi} \cos 0 = - \frac {1}{\pi}
$$

例3.7 若 $f(z)$ 在闭路 $C$ 围成的闭单连域 $\overline{B}$ 上解析, 则有

$$
\max _ {z \in \bar {B}} | f (z) | = \max _ {z \in C} | f (z) |
$$

分析 因闭单连域 $\overline{B}$ 的边界为 $C$ , 故显然有 $\max_{z \in B} |f(z)| \geqslant \max_{z \in C} |f(z)|$ , 从而只需证明 $\max_{z \in \overline{B}} |f(z)| \leqslant \max_{z \in C} |f(z)|$ 即可. 另外, 我们应考虑应用 Cauchy 积分定理.

证 设 $n$ 为任一自然数, $z_0$ 为 $B$ 中任一点, 则由 Cauchy 积分定理, 有

$$
[ f (z _ {0}) ] ^ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {[ f (z) ] ^ {n}}{z - z _ {0}} \mathrm{d} z
$$

令

$$
M = \max _ {z \in C} | f (z) |
$$

则有

$$
\left| f \left(z _ {0}\right) \right| ^ {n} \leqslant \frac {1}{2 \pi} \oint_ {C} \frac {\left| f (z) \right| ^ {n}}{\left| z - z _ {0} \right|} | d z | \leqslant \left(\frac {1}{2 \pi} \oint_ {C} \frac {d s}{\left| z - z _ {0} \right|}\right) \cdot M ^ {n}
$$

(1) 若 $M = 0$ ，则有 $\left|f(z_0)\right| = 0$ ，故有 $\left|f(z_0)\right| \leqslant M$ ;

(2) 若 $M > 0$ ，则由上得.

$$
\frac {\left| f (z _ {0}) \right|}{M} \leqslant \left(\frac {1}{2 \pi} \oint_ {C} \frac {\mathrm{d} s}{\left| z - z _ {0} \right|}\right) ^ {1 / n}.
$$

因 $\frac{1}{2\pi}\oint_{C}\frac{\mathrm{d}s}{|z - z_0|}$ 是一个与 $n$ 无关的正实数，故在上式中令 $n\to \infty$ 取极限，得

$$
\frac {\left| f \left(z _ {0}\right)\right|}{M} \leqslant \lim _ {n \rightarrow \infty} \left(\frac {1}{2 \pi} \oint_ {C} \frac {\mathrm{d} s}{\left| z - z _ {0} \right|}\right) ^ {1 / n} = 1
$$

故有 $\left|f(z_{0})\right|\leqslant M.$ 

总之，我们得到了 $|f(z_0)| \leqslant M$ 

再考虑到 $z_0 \in B$ 的任意性，得

$$
\mid f (z) \mid \leqslant M (\forall z \in B)
$$

从而

$$
\max _ {z \in \bar {B}} | f (z) | \leqslant M = \max _ {z \in C} | f (z) |
$$

又因显然有

$$
\max _ {z \in \overline {{{B}}}} | f (z) | \geqslant \max _ {z \in C} | f (z) |
$$

于是有

$$
\max _ {z \in \bar {B}} | f (z) | = \max _ {z \in C} | f (z) |
$$

例3.8 求积分 $\oint_{C} \frac{\cos z}{(z - 1)^{3}} \mathrm{d}z$ ，其中 $C: |z| = 2$ .

分析 此题若用复积分计算公式,则会变得难以求解,但若用高阶求导公式,则会很简单.

$$
\text {解} \quad \oint_ {C} {\frac {\cos z}{(z - 1) ^ {3}}} \mathrm{d} z = {\frac {2 \pi \mathrm{i}}{2 !}} {\frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}}} (\cos z) \Big | _ {z = 1} = - \pi \mathrm{i} \cos 1
$$

例3.9 求积分 $\oint_{C} \frac{\mathrm{e}^{z}}{z(z - 1)^2} \mathrm{d}z$ ，其中 $C$ 分别为：

(1) $|z| = \frac{1}{2}$ ; (2) $|z - 1| = \frac{1}{2}$ ; (3) $|z| = 2$ . 

分析 显然此题不能用复积分计算公式求解,而应用 Cauchy 积分公式或高阶求导公式求解.

解 显然被积函数的奇点为 $z = 0$ 及 $z = 1$ .

(1) $C:|z| = \frac{1}{2}$ , 

$$
\oint_ {C} \frac {\mathrm{e} ^ {z}}{z (z - 1) ^ {2}} \mathrm{d} z = \oint_ {C} \frac {\overline {{(z - 1) ^ {2}}}}{z} \mathrm{d} z = 2 \pi \mathrm{i} \left[ \frac {\mathrm{e} ^ {z}}{(z - 1) ^ {2}} \right] \Big | _ {z = 0} = 2 \pi \mathrm{i}
$$

(2) $C: |z - 1| = \frac{1}{2}$ , 

$$
\oint_ {C} \frac {\mathrm{e} ^ {z}}{z (z - 1) ^ {2}} \mathrm{d} z = \oint_ {C} \frac {\frac {\mathrm{e} ^ {z}}{z}}{(z - 1) ^ {2}} \mathrm{d} z = \left. \frac {2 \pi \mathrm{i}}{1 !} \left(\frac {\mathrm{e} ^ {z}}{z}\right) ^ {\prime} \right| _ {z = 1} = 0
$$

(3) $C: |z| = 2$ ，由复合闭路定理，

$$
\begin{array}{r l} \oint_ {C} \frac {\mathrm{e} ^ {z}}{z (z - 1) ^ {2}} \mathrm{d} z & = \oint_ {C _ {1}} \frac {\mathrm{e} ^ {z}}{z (z - 1) ^ {2}} \mathrm{d} z + \oint_ {C _ {2}} \frac {\mathrm{e} ^ {z}}{z (z - 1) ^ {2}} \mathrm{d} z \\ & = 2 \pi \mathrm{i} + 0 = 2 \pi \mathrm{i} \end{array}
$$

其中 $C_1: |z| = r, C_2: |z| = r$ $\left(r < \frac{1}{2}\right)$ .

例3.10 若 $f(z)$ 在 $\left|z - a\right| < R$ 内解析，试证明对任一 $r(0 < r < R)$ 均有

$$
f ^ {\prime} (a) = \frac {1}{\pi r} \int_ {0} ^ {2 \pi} \operatorname{Re} \left\{f (a + r e ^ {i \theta}) \right\} e ^ {- i \theta} d \theta
$$

分析 高阶求导公式表明, $f'(z)$ 在 $|z - a| < r$ 内任一点的值可用 $f(z)$ 在边界 $|z - a| = r$ 上的函数值 $f(a + r e^{i\theta})$ 来表示. 另外此题显然还需用到复积分计算公式及 Cauchy-Gourssat 定理.

证 令 $f(a + r e^{i\theta}) = u(r, \theta) + i v(r, \theta)$ ，由高阶求导公式有

$$
\begin{array}{r l} f ^ {\prime} (a) & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z - a | = r} \frac {f (z)}{(z - a) ^ {2}} \mathrm{d} z = \frac {1}{2 \pi r} \int_ {0} ^ {2 \pi} f (a + r \mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{e} ^ {- \mathrm{i} \theta} \mathrm{d} z \\ & = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} [ u (r, \theta) + \mathrm{i} v (r, \theta) ] \mathrm{e} ^ {- \mathrm{i} \theta} \mathrm{d} \theta \end{array}\tag{*}
$$

另外，由 Cauchy-Gourssat 定理，有

$$
\oint_ {| z - a | = r} f (z) \mathrm{d} z = 0
$$

即

$$
\begin{array}{l} 0 = \frac {1}{2 \pi \mathrm{i} r ^ {2}} \int_ {| z - a | = r} f (z) \mathrm{d} z = \frac {1}{2 \pi r} \int_ {0} ^ {2 \pi} f (a + r \mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta \\ = \frac {1}{2 \pi r} \int_ {0} ^ {2 \pi} [ u (r, \theta) + \mathrm{i} v (r, \theta) ] \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta , \end{array}
$$

两边取共轭得

$$
0 = \frac {1}{2 \pi r} \int_ {0} ^ {2 \pi} [ u (r, \theta) - \mathrm{i} v (r, \theta) ] \mathrm{e} ^ {- \mathrm{i} \theta} \mathrm{d} \theta ,\tag{* *}
$$

$(*) + (* *)$ 得

$$
\begin{array}{r l} f ^ {\prime} (a) & = \frac {1}{\pi r} \int_ {0} ^ {2 \pi} u (r, \theta) \mathrm{e} ^ {- \mathrm{i} \theta} \mathrm{d} \theta \\ & = \frac {1}{\pi r} \int_ {0} ^ {2 \pi} \operatorname{Re} [ f (a + r \mathrm{e} ^ {\mathrm{i} \theta}) ] \mathrm{e} ^ {- \mathrm{i} \theta} \mathrm{d} \theta \end{array}
$$

## 三、测试题

1. 单项选择题.

(1) 设 $f(z)$ 在单连域 B 内解析, C 为 B 内任一闭路, 则必有 ( ).  
A. $\oint_{C}\mathrm{Im}[f(z)]\mathrm{d}z=0;$ B. $\oint_{C}\mathrm{Re}[f(z)]\mathrm{d}z=0;$ C. $\oint_{C}|f(z)|\mathrm{d}z=0;$ D. $\mathrm{Re}\left[\oint_{C}f(z)\mathrm{d}z\right]=0.$ 

(2) 函数 $f(z)$ 在单连域 B 内解析是 $f(z)$ 沿 B 内任一闭路 C 的积分 $\oint_{C} f(z) dz = 0$ 的 ( ). A. 充分条件; B. 必要条件; C. 充要条件; D. 既非充分也非必要条件.

(3) 函数 $f(z)$ 在单连域 B 内解析是 $f(z)$ 存在原函数的 ( ) .
A. 必要条件; B. 充分条件;
C. 充要条件; D. 既非充分也非必要条件.

(4) 设 $f(z)$ 在闭路 C 上及其内部解析, $z_{0}$ 在 C 的内部, 则有 ( ).  
A. $\oint_{C}\frac{f(z)}{(z-z_{0})^{2}}\mathrm{d}z=f'(z_{0})\oint_{C}\frac{1}{(z-z_{0})^{2}}\mathrm{d}z;$ B. $\oint_{C}\frac{f(z)}{(z-z_{0})^{2}}\mathrm{d}z=\oint_{C}\frac{f'(z)}{z-z_{0}}\mathrm{d}z;$ C. $\oint_{C}\frac{f(z)}{(z-z_{0})^{2}}\mathrm{d}z=\frac{f(z_{0})}{2!}\oint_{C}\frac{1}{z-z_{0}}\mathrm{d}z;$ D. $\oint_{C}\frac{f(z)}{(z-z_{0})^{2}}\mathrm{d}z=\oint_{C}\frac{f(z_{0})}{z-z_{0}}\mathrm{d}z.$ 

(5) 设 $C: |z - 1| = 1$ , 则 $\oint_{C} \frac{\mathrm{d}z}{(z - 1)^3 (z + 1)^3} = (\quad)$ . A. $\frac{3\pi}{8}\mathrm{i}$ ; B. $-\frac{3\pi}{8}\mathrm{i}$ ; C. $\frac{3\pi}{4}\mathrm{i}$ ; D. $-\frac{3\pi}{4}\mathrm{i}$ .

(6) 设 $C: |z-2| = 1$ ，则 $\oint_{C} \frac{e^{z}}{z-2} dz = (\quad)$ .
A. $\pi e^{2}i;$ B. $2\pi ei;$ C. $2\pi e^{2};$ D. $2\pi e^{2}i.$ 

(7) 设 $C: |z - a| = a$ ，则 $\oint_{C} \frac{dz}{z^{2} - a^{2}} = (\quad)$ .
A. $\pi ai;$ B. $-\pi ai;$ 

C. $\frac{\pi}{a}\mathrm{i};$ D. $-\frac{\pi}{a}\mathrm{i}.$ 

(8) 设 $C: |z| = 1$ , 则 $\oint_{C} \frac{\sin z}{\left(z - \frac{\pi}{2}\right)^3} dz = (\quad)$ .  
A. $-\pi i$ ; B. $\pi i$ ;  
C. $0$ ; D. $-2\pi i$ .

(9) 设 $C: |z| = 1$ , 则 $\oint_{C} \frac{e^z}{z^5} dz = (\quad)$ .  
A. $\frac{\pi i}{12}$ ; B. $-\frac{\pi i}{12}$ ;  
C. $\frac{\pi i}{6}$ ; D. $-\frac{\pi i}{6}$ .

(10) 设 $C: |z-1| = \frac{1}{2}$ ，则 $\oint_{C} \frac{\cos z}{z} dz = (\quad)$ .
A. $2\pi i;$ B. 0;
C. $\pi i;$ D. 1.

(11) 设 $f(z)$ 在 $0 < |z| < 1$ 内解析，且沿任一圆周 C: $|z| = r (0 < r < 1)$ 的积分均为零，则 $f(z)$ 在 z = 0 处（）.
A. 可导； B. 解析；
C. 未必解析； D. 连续.

(12) 设 $f(z)$ 在区域 D 内连续，且对 D 内任一条其内部含于 D 的闭路 C 均有 $\oint_{C} f(z) dz = 0$ ，则 $f(z)$ 在（）.
A. D 内解析; B. $\bar{D}$ 上连续;
C. $\bar{D}$ 上解析; D. D 内未必解析.

2. 填空题.

(1) 沿 $y = x$ 的积分 $\int_{0}^{1 + i}(8z^2 + 4z + 1)\mathrm{d}z =$ ____；沿 $y = x^2$ 的积分 $\int_{0}^{1 + i}(8z^2 + 4z + 1)\mathrm{d}z =$ ____.

(2) 设 $C: |z| = 1$ ，则当 $|a| < 1$ 时 $\oint_{C} \frac{e^z}{(z - a)^2} dz = \underline{\hspace{2cm}}$ ；当 $|a| > 1$ 时 $\oint_{C} \frac{e^z}{(z - a)^2} dz = \underline{\hspace{2cm}}$ .

(3) $\oint_{|z|=1} \frac{\bar{z}}{|z|} dz = \underline{\quad}$ ; $\oint_{|z|=3} \frac{\bar{z}}{|z|} dz = \underline{\quad}$ . 

(4) 设 $f(z)$ 在 $|z| < 1$ 内解析，则 $\oint_{|z| = r < 1} \frac{f(z)}{z^2} \mathrm{d}z = \underline{\quad}$ ; $\oint_{|z| = r < 1} \frac{f(z)}{z - 2r} \mathrm{d}z = \underline{\quad}$ .

(5) 积分 $\oint_{|z|=3}\frac{e^{z}}{z(z-1)^{3}}dz=$ ____.

(6) 积分 $\oint_{|z|=1}\frac{\mathrm{e}^{\frac{1}{z-2}}\mathrm{d}z}{(z^{2}+2)(z-3)}=$ ____.

(7) 设 $f(z)$ 在单连域 $B$ 内解析且不为零, $C$ 为 $B$ 内任一闭路, 则

$\oint_{C}\frac{f''(z)^{-} + 2f'(z) + 4}{f(z)}\mathrm{d}z = \_$ . 

(8) 设 $f(z) = \oint_{|\zeta| = 2} \frac{\sin\left(\frac{\pi}{3}\zeta\right)}{\zeta - z} \mathrm{d}\zeta$ ，其中 $|z| \neq 2$ ，则 $f'(1) =$ ____.

3. 计算及证明题.

(1) 计算 $\oint_{|z|=2}\frac{z^{3}+1}{(z+1)^{4}}dz.$ 

(2) 设 $C: |z| = 3, f(z) = \oint_{C} \frac{3\zeta^2 + 7\zeta + 1}{\zeta - z} \mathrm{d}\zeta$ ，求 $f'(1 + \mathrm{i})$ .

(3) 求积分 $I = \oint_{C} \frac{\mathrm{d}z}{z^3(z + 1)(z - 2)}$ 的值, 其中 $C: |z| = r, r \neq 1, 2$ .

(4) 设 $C_1$ 与 $C_2$ 为不经过 $z_0$ 的两条互不包含也互不相交的闭路，求 $\frac{1}{2\pi\mathrm{i}}\left[\oint_{C_1}\frac{z^2\mathrm{d}z}{z - z_0} +\oint_{C_2}\frac{\sin z\mathrm{d}z}{z - z_0}\right]$ 的值.

(5) 计算积分 $\oint_{|z|=r} \frac{|\mathrm{d}z|}{|z-a|^2}$ , 其中 $a \neq 0, |a| \neq r, r > 0$ .

(6) 计算积分 $\oint_{C} \frac{\mathrm{e}^{z}}{z(1 - z)^3} \mathrm{d}z$ ，其中 $C$ 为不经过点0与1的闭路.

(7) 若 $f(z)$ 在 $|z| \leqslant 1$ 上解析, 则有

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {\overline {{f (\zeta)}}}{\zeta - z} \mathrm{d} \zeta = \left\{ \begin{array}{l} \overline {{f (0)}}, | z | <   1 \\ \overline {{f (0)}} - \overline {{f \left(\frac {1}{\bar {z}}\right)}}, | z | > 1 \end{array} \right.
$$

## 四、测试题解答

1. 单项选择题.

(1) D. 由 Cauchy-Gourssat 定理有 $\oint_{C} f(z) \mathrm{d}z = 0$ ，故其实部为零.

(2) A. 由 Cauchy-Gourssat 定理即知.

(3) B. 由本书 §3.1 中的 2 之 (2), (3) 即知.

(4) B. 由 Cauchy 积分公式, $f'(z_0) = \frac{1}{2\pi i} \oint_{C} \frac{f'(z)}{z - z_0} dz$ , 由高阶求导公式,

$f^{\prime}(z_{0}) = \frac{1}{2\pi\mathrm{i}}\oint_{C}\frac{f(z)}{(z - z_{0})^{2}}\mathrm{d}z$ ，故有

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f ^ {\prime} (z)}{z - z _ {0}} \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z
$$

即

$$
\oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z = \oint_ {C} \frac {f ^ {\prime} (z)}{z - z _ {0}} \mathrm{d} z
$$

(5) A. 由高阶求导公式, 有

$$
\begin{array}{r l} \oint_ {C} \frac {\mathrm{d} z}{(z - 1) ^ {3} (z + 1) ^ {3}} & = \oint_ {C} \frac {\frac {1}{(z + 1) ^ {3}}}{(z - 1) ^ {3}} \mathrm{d} z = \frac {2 \pi \mathrm{i}}{2 !} \left(\frac {1}{(z + 1) ^ {3}}\right) ^ {\prime \prime} \Big | _ {z = 1} \\ & = \frac {2 \pi \mathrm{i}}{2 !} \cdot 1 2 (z + 1) ^ {- 5} \Big | _ {z = 1} = \frac {3}{8} \pi \mathrm{i} \end{array}
$$

(6) D. 由 Cauchy 积分公式, $\oint_{C} \frac{\mathrm{e}^{z}}{z - 2} \mathrm{d}z = 2\pi \mathrm{i}\mathrm{e}^{z}|_{z=2} = 2\pi \mathrm{e}^{2}\mathrm{i}$ .

(7) C. 由 Cauchy 积分公式, $\oint_{C} \frac{\mathrm{d}z}{z^2 - a^2} = \oint_{C} \frac{\mathrm{d}z}{(z - a)(z + a)} = \oint_{C} \frac{1}{\frac{z + a}{z - a}} \mathrm{d}z = 2\pi \mathrm{i} \left. \frac{1}{z + a} \right|_{z = a} = \frac{\pi}{a} \mathrm{i}$ .

(8) C. 因 $\frac{\pi}{2} > 1$ 即 $\frac{\pi}{2}$ 在 C 的外部, 从而被积函数 $\frac{\sin z}{\left(z - \frac{\pi}{2}\right)^3}$ 在 $C$ 的内部及 $C$ 上解析, 故由 Cauchy-Gourssat 定理, 此积分为零.

(9) A. 由高阶求导公式， $\oint_{C} \frac{e^{z}}{z^{5}} dz = \frac{2\pi i}{4!}(e^{z})^{\prime\prime\prime}|_{z=0} = \frac{\pi i}{12}.$ 

(10) B. 因 $z = 0$ 在 $C$ 的外部, 从而被积函数 $\frac{\cos z}{z}$ 在 $C_{\text{上}}$ 上及 $C$ 的内部解析, 故此积分为零.

(11) C. 如令 $f(z) = \frac{1}{z^2}$ ，则 $f(z)$ 在 $0 < |z| < 1$ 内解析，且 $\oint_{|z| = r} \frac{1}{z^2} dz = 0$ ，但显然 $f(z) = \frac{1}{z^2}$ 在 $z = 0$ 点不连续.

(12) A. 由 Morera 定理即知.

2. 填空题.

(1) 由于被积函数在全平面上解析, 所以此积分值与具体路径无关, 故两积分均为

$$
\begin{array}{r l} \int_ {0} ^ {1 + i} (8 z ^ {2} + 4 z + 1) d z & = \left(\frac {8}{3} z ^ {3} + 2 z ^ {2} + z\right) \Big | _ {0} ^ {1 + i} \\ & = \frac {8}{3} (1 + i) ^ {3} + 2 (1 + i) ^ {2} + (1 + i) \end{array}
$$

(2) 当 $|a| < 1$ 时, $\oint_{C} \frac{\mathrm{e}^{z}}{(z - a)^2} \mathrm{d}z = 2\pi \mathrm{i}(\mathrm{e}^z)' \bigg|_{z=a} = 2\pi \mathrm{e}^a \mathrm{i}$ ;

当 $|a| > 1$ 时，由Cauchy-Gourssat定理， $\oint_{C}\frac{\mathrm{e}^z}{(z - a)^2}\mathrm{d}z = 0.$ 

(3) 因当 $|z| = 1$ 时, 有 $z \cdot \bar{z} = |z|^2 = 1$ , 故 $\bar{z} = \frac{1}{z}$ , 于是

$$
\oint_ {| z | = 1} \frac {\bar {z}}{| z |} \mathrm{d} z = \oint_ {| z | = 1} \frac {1}{z} \mathrm{d} z = 2 \pi \mathrm{i}
$$

当 $|z| = 3$ 时，有 $z \cdot \bar{z} = |z|^2 = 9$ ，故 $\bar{z} = \frac{9}{z}$ ，于是

$$
\oint_ {| z | = 3} \frac {\bar {z}}{| z |} \mathrm{d} z = \oint_ {| z | = 3} \frac {\frac {9}{z}}{3} \mathrm{d} z = 3 \int_ {| z | = 3} \frac {1}{z} \mathrm{d} z = 6 \pi \mathrm{i}
$$

(4) $\oint_{|z|=r<1}\frac{f(z)}{z^2}\mathrm{d}z=2\pi\mathrm{i}f'(0),\quad\oint_{|z|=r<1}\frac{f(z)}{z-2r}\mathrm{d}z=0.$ 

$$
\begin{array}{l} \oint_ {| z | = 3} \frac {\mathrm{e} ^ {z}}{z (z - 1) ^ {3}} \mathrm{d} z = \oint_ {| z | = \frac {1}{3}} \frac {\mathrm{e} ^ {z}}{z (z - 1) ^ {3}} \mathrm{d} z + \oint_ {| z - 1 | = \frac {1}{3}} \frac {\mathrm{e} ^ {z}}{z (z - 1) ^ {3}} \mathrm{d} z \\ = \oint_ {| z | = \frac {1}{3}} \frac {\frac {\mathrm{e} ^ {z}}{(z - 1) ^ {3}}}{z} \mathrm{d} z + \oint_ {| z - 1 | = \frac {1}{3}} \frac {\frac {\mathrm{e} ^ {z}}{z}}{(z - 1) ^ {3}} \mathrm{d} z \\ = 2 \pi \mathrm{i} \left(\frac {\mathrm{e} ^ {z}}{(z - 1) ^ {3}}\right) \Big | _ {z = 0} + \frac {2 \pi \mathrm{i}}{2 !} \left(\frac {\mathrm{e} ^ {z}}{z}\right) ^ {\prime} \Big | _ {z = 1} \\ = - 2 \pi \mathrm{i} + \pi \mathrm{i} e = \pi \mathrm{i} (\mathrm{e} - 2). \end{array} \tag {5}
$$

(6) 由 Cauchy-Gourssat 定理, $\oint_{|z|=1} \frac{\mathrm{e}^{\frac{1}{z-2}}}{(z^2+2)(z-3)} \mathrm{d}z = 0$ .

(7) 由于被积函数 $\frac{f''(z) + 2f'(z) + 4}{f(z)}$ 在 $B$ 内解析, 故 $\oint_{C} \frac{f''(z) + 2f'(z) + 4}{f(z)} \mathrm{d}z = 0$ 

(8) 当 $|z| < 2$ 时，

$$
\begin{array}{r l} f (z) & = \oint_ {| \zeta | = 2} \frac {\sin \left(\frac {\pi}{3} \zeta\right)}{\zeta - z} d \zeta = 2 \pi i \left\{\frac {1}{2 \pi i} \oint_ {| \zeta | = 2} \frac {\sin \left(\frac {\pi}{3} \zeta\right)}{\zeta - z} d \zeta \right\} \\ & = 2 \pi i \sin \left(\frac {\pi}{3} \zeta\right) \Big | _ {\zeta = z} = 2 \pi i \sin \left(\frac {\pi}{3} z\right) \\ & f ^ {\prime} (1) = \frac {\pi^ {2}}{3} i. \end{array}
$$

故

3. 计算及证明题.

(1) 解 $\oint_{|z|=2} \frac{z^3 + 1}{(z + 1)^4} \mathrm{d}z = \frac{2\pi \mathrm{i}}{3!} (z^3 + 1)^{\prime \prime \prime} \Big|_{z=-1} = \frac{2\pi \mathrm{i}}{3!} (3!) = 2\pi \mathrm{i}$ 

(2) 解 $f(z) = \oint_{C} \frac{3\zeta^{2} + 7\zeta + 1}{7 - z} \mathrm{d}\zeta = 2\pi \mathrm{i}\left\{\frac{1}{2\pi \mathrm{i}} \oint_{C} \frac{3\zeta^{2} + 7\zeta + 1}{\zeta - z} \mathrm{d}\zeta \right\}$ 

$= 2\pi \mathrm{i}(3z^{2} + 7z + 1)$ （由Cauchy积分公式）

又因 $|1+i|<3$ ，故

$$
f ^ {\prime} (1 + \mathrm{i}) = 2 \pi \mathrm{i} (6 z + 7) \mid_ {z = 1 + \mathrm{i}} = 2 \pi (- 6 + 1 3 \mathrm{i})
$$

(3) 解 (i) 当 $0 < r < 1$ 时, 有

$$
\begin{array}{l} I = \oint_ {C} \frac {1}{z ^ {3} (z + 1) (z - 2)} \mathrm{d} z = \oint_ {C} \frac {\frac {1}{(z + 1) (z - 2)}}{z ^ {3}} \mathrm{d} z \\ = \frac {2 \pi \mathrm{i}}{2 !} \left(\frac {1}{(z + 1) (z - 2)}\right) ^ {*} \Big | _ {z = 0} = \frac {2 \pi \mathrm{i}}{2 !} \left. \frac {6 z ^ {2} - 6 z + 6}{(z ^ {2} - z - 2) ^ {3}} \right| _ {z = 0} \\ = - \frac {3}{4} \pi \mathrm{i} \end{array}
$$

(ii) 当 $1 < r < 2$ 时, 由复合闭路定理 $(C_0$ 与 $C_1$ 分别为以 $z = 0$ 与 $z = -1$ 为圆心半径充分小的小圆周, 使 $C_0, C_1$ 互不相交也互不包含且均在 $C$ 的内部), 得

$$
\begin{array}{l} I = \oint_ {C _ {0}} \frac {\mathrm{d} z}{z ^ {3} (z + 1) (z - 2)} + \oint_ {C _ {1}} \frac {\mathrm{d} z}{z ^ {3} (z + 1) (z - 2)} \\ = \oint_ {C} \frac {1}{\frac {(z + 1) (z - 2)}{z ^ {3}}} \mathrm{d} z + \oint_ {C} \frac {1}{\frac {z ^ {3} (z - 2)}{z + 1}} \mathrm{d} z \\ = - \frac {3}{4} \pi \mathrm{i} + 2 \pi \mathrm{i} \left(\frac {1}{z ^ {3} (z - 2)}\right) \Big | _ {z = - 1} \\ = - \frac {3}{4} \pi \mathrm{i} + \frac {2}{3} \pi \mathrm{i} = - \frac {1}{1 2} \pi \mathrm{i} \end{array}
$$

(iii) 当 $r > 2$ 时, 作分别以 $z = 0, z = -1, z = 2$ 为圆心半径充分小的圆周 $C_0$ , $C_1, C_2$ , 使它们均在 $C$ 的内部且互不包含亦互不相交, 则有

$$
\begin{array}{l} I = \oint_ {C _ {0}} \frac {\mathrm{d} z}{z ^ {3} (z + 1) (z - 2)} + \oint_ {C _ {1}} \frac {\mathrm{d} z}{z ^ {3} (z + 1) (z - 2)} + \oint_ {C _ {2}} \frac {\mathrm{d} z}{z ^ {3} (z + 1) (z - 2)} \\ = - \frac {\pi}{1 2} \mathrm{i} + 2 \pi \mathrm{i} \left(\frac {1}{z ^ {3} (z + 1)}\right) \Big | _ {z = 2} \\ = - \frac {\pi}{1 2} \mathrm{i} + \frac {\pi}{1 2} \mathrm{i} = 0 \end{array}
$$

(4) 解 (i) 当 $z_0$ 在 $C_1$ 的内部时，

$$
\frac {1}{2 \pi \mathrm{i}} \left[ \int_ {C _ {1}} \frac {z ^ {2} \mathrm{d} z}{z - z _ {0}} + \oint_ {C _ {2}} \frac {\sin z \mathrm{d} z}{z - z _ {0}} \right] = \frac {1}{2 \pi \mathrm{i}} [ 2 \pi \mathrm{i} z ^ {2} | _ {z = z _ {0}} + 0 ] = z _ {0} ^ {2}
$$

(ii) 当 $z_{0}$ 在 $C_{2}$ 的内部时，

$$
\text { 原式 } = \frac {1}{2 \pi \mathrm{i}} [ 0 + 2 \pi \mathrm{i} \sin z | _ {z = z _ {0}} ] = \sin z _ {0}
$$

(iii) 当 $z_0$ 不在 $C_1$ 和 $C_2$ 的内部时，

$$
\text { 原式 } = \frac {1}{2 \pi \mathrm{i}} [ 0 + 0 ] = 0
$$

(5) 解 令 $z = r\mathrm{e}^{\mathrm{i}\theta}$ , 则 $z\bar{z} = r^2, |\mathrm{d}z| = \mathrm{d}s = r\mathrm{d}\theta = -\mathrm{i}r\frac{\mathrm{d}z}{z}$ , 故

$$
\begin{array}{r l} \oint_ {| z | = r} \frac {| \mathrm{d} z |}{| z - a | ^ {2}} & = \oint_ {| z | = r} \frac {- \mathrm{i} r}{(z - a) (\bar {z} - \bar {a})} \frac {\mathrm{d} z}{z} \\ & = - \mathrm{i} r \oint_ {| z | = r} \frac {\mathrm{d} z}{(z - a) (r ^ {2} - \bar {a} z)} \end{array}
$$

(i) 当 $|a| < r$ 时, $\frac{1}{r^2 - az}$ 在 $|z| \leqslant r$ 上解析. 由 Cauchy 积分公式, 有

$$
\begin{array}{r l} \oint_ {| z | = r} \frac {| \mathrm{d} z |}{| z - a | ^ {2}} & = - \mathrm{i} r \oint_ {| z | = r} \frac {\frac {1}{r ^ {2} - \bar {a} z}}{z - a} \mathrm{d} z \\ & = - \mathrm{i} r \cdot 2 \pi \mathrm{i} \left. \frac {1}{r ^ {2} - \bar {a} z} \right| _ {z = a} = \frac {2 \pi r}{r ^ {2} - | a | ^ {2}} \end{array}
$$

(ii) 当 $|a| > r$ 时, $\frac{1}{z - a}$ 在 $|z| \leqslant r$ 上解析, 故有

$$
\begin{array}{r l} \oint_ {| z | = r} \frac {| \mathrm{d} z |}{| z - a | ^ {2}} & = \frac {\mathrm{i} r}{a} \oint_ {| z | = r} \frac {\frac {1}{z - a}}{z - \frac {r ^ {2}}{a}} \mathrm{d} z \\ & = \frac {\mathrm{i} r}{a} \cdot 2 \pi \mathrm{i} \left. \frac {1}{z - a} \right| _ {z = \frac {r ^ {2}}{a}} = \frac {2 \pi r}{| a | ^ {2} - r ^ {2}} \end{array}
$$

于是

$$
\oint_ {| z | = r} \frac {| \mathrm{d} z |}{| z - a | ^ {2}} = \left\{ \begin{array}{l} \frac {2 \pi r}{r ^ {2} - | a | ^ {2}}, | a | <   r \\ \frac {2 \pi r}{| a | ^ {2} - r ^ {2}}, | a | > r \end{array} \right.
$$

(6) 解 (i) 当 0,1 均不在 C 的内部时, 被积函数 $f(z)=\frac{\mathrm{e}^{z}}{z(1-z)^{3}}$ 在 C 上及其内部解析, 由 Cauchy-Gourssat 定理, $\oint_{C}\frac{\mathrm{e}^{z}}{z(1-z)^{3}}\mathrm{d}z=0$ .

(ii) 当点 0 在 C 的内部而点 1 在 C 的外部时，

$$
\oint_ {C} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z = \oint_ {C} \frac {\overline {{(1 - z) ^ {3}}}}{z} \mathrm{d} z = 2 \pi \mathrm{i} \left. \frac {\mathrm{e} ^ {z}}{(1 - z) ^ {3}} \right| _ {z = 0} = 2 \pi \mathrm{i}
$$

(iii) 当点 1 在 C 的内部而点 0 在 C 的外部时，

$$
\begin{array}{r l} \oint_ {C} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z & = \oint_ {C} \frac {- \frac {\mathrm{e} ^ {z}}{z}}{(z - 1) ^ {3}} \mathrm{d} z \\ & = - \left. \frac {2 \pi \mathrm{i}}{2 !} \left(\frac {\mathrm{e} ^ {z}}{z}\right) ^ {z} \right| _ {z = 1} = - \pi \mathrm{ei} \end{array}
$$

(iv) 当 0,1 均在 C 的内部时，在 C 的内部作分别以 0 与 1 为圆心半径充分小的圆周 $C_{0}$ 与 $C_{1}$ ，使 $C_{0}$ 与 $C_{1}$ 互不包含也互不相交，由复合闭路定理，有

$$
\begin{array}{r l} \oint_ {C} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z & = \oint_ {C _ {0}} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z + \oint_ {C _ {1}} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z \\ & = 2 \pi \mathrm{i} - \pi \mathrm{ei} = (2 - \mathrm{e}) \pi \mathrm{i} \end{array}
$$

(7) 证 令 $\zeta = \mathrm{e}^{\mathrm{i}\theta}, 0 \leqslant \theta \leqslant 2\pi$ ，则

$$
\begin{array}{r l} \overline {{{\zeta}}} & = \mathrm{e} ^ {- \mathrm{i} \theta}, \mathrm{d} \zeta = \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta , \mathrm{d} \overline {{{\zeta}}} = - \mathrm{ie} ^ {- \mathrm{i} \theta} \mathrm{d} \theta = \overline {{{\mathrm{d}}}} \overline {{{\zeta}}} \\ \mathrm{d} \zeta & = \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta = \frac {\mathrm{ie} ^ {- \mathrm{i} \theta} \mathrm{d} \theta}{\mathrm{e} ^ {- 2 \mathrm{i} \theta}} = \frac {- 1}{(\overline {{{\zeta}}}) ^ {2}} \overline {{{\mathrm{d}}}} \overline {{{\zeta}}} \end{array}
$$

又 $\zeta \bar{\zeta} = |\zeta|^2 = 1$ ，于是

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {\overline {{f (\zeta)}}}{\zeta - z} \mathrm{d} \zeta & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \overline {{\left(\frac {f (\zeta)}{\bar {\zeta} - \bar {z}}\right) \left[ \frac {- 1}{(\bar {\zeta}) ^ {2}} \right] (\mathrm{d} \zeta)}} \\ & = \overline {{\left[ \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {f (\zeta)}{(\bar {\zeta} - \bar {z}) \zeta^ {2}} \mathrm{d} \zeta \right]}} \\ & = \overline {{\left[ \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {f (\zeta)}{\zeta (1 - \bar {z} \zeta)} \mathrm{d} \zeta \right]}} \end{array}\tag{*}
$$

(i) 当 $|z| < 1$ 时, $\left|\frac{1}{\bar{z}}\right| > 1$ , 故式 (*) 右边被积函数的奇点 $\zeta = 0$ 在 $|\zeta| = 1$ 的内部, 奇点 $\zeta = \frac{1}{\bar{z}}$ 在其外部, 由 Cauchy 积分公式, 有

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {f (\zeta)}{\zeta (1 - \bar {z} \zeta)} \mathrm{d} \zeta & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {\frac {f (\zeta)}{1 - \bar {z} \zeta}}{\zeta - 0} \mathrm{d} \zeta \\ & = \left. \frac {f (\zeta)}{1 - \bar {z} \zeta} \right| _ {\zeta = 0} = f (0) \end{array}
$$

故当

$$
| z | <   1 \text {   时,   } \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {\overline {{f (\zeta)}}}{\zeta - z} \mathrm{d} \zeta = \overline {{f (0)}}
$$

(ii) 当 $|z| > 1, \left|\frac{1}{\bar{z}}\right| < 1$ ，故式 $(*)$ 右边被积函数的两个奇点0和 $\frac{1}{\bar{z}}$ 均在圆 $|\zeta| = 1$ 的内部，故

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {f (\zeta)}{\zeta (1 - \bar {z} \zeta)} \mathrm{d} \zeta & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \left[ \frac {1}{\zeta} - \frac {1}{\zeta - \frac {1}{\bar {z}}} \right] f (\zeta) \mathrm{d} \zeta \\ & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {f (\zeta)}{\zeta} \mathrm{d} \zeta - \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {f (\zeta)}{\zeta - \frac {1}{\bar {z}}} \mathrm{d} \zeta \\ & = f (0) - f \left(\frac {1}{\bar {z}}\right) \end{array}
$$

故当 $|z| > 1$ 时，

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = 1} \frac {\overline {{f (\zeta)}}}{\zeta - z} \mathrm{d} \zeta = \overline {{f (0)}} - \overline {{f \left(\frac {1}{\bar {z}}\right)}}
$$

## 五、教科书习题三解答

## A 类

1. 沿下列路线计算积分 $\int_0^{3 + \mathrm{i}}z^2\mathrm{d}z$ （如图所示）：

(1) 自原点到 $3 + i$ 的直线段；

(2) 自原点沿实轴至 3, 再由 3 沿垂直向上至 $3 + i$ ;

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/af24c263f62c99c21b78c85a61dd5067113d299b610a4ecdbecba6c05fc69e72.jpg)


(3) 自原点沿虚轴至 i, 再由 i 水平方向右至 $3 + i$ .

解 (1) $\left\{ \begin{array}{l} x = 3t, \\ y = t, \end{array} \right.$ $0 \leqslant t \leqslant 1$ ，故 $z = 3t + \mathrm{i}t, 0 \leqslant t \leqslant 1$ 

$$
\mathrm{d} z = (3 + \mathrm{i}) \mathrm{d} t
$$

于是

$$
\begin{array}{r l} \int_ {0} ^ {3 + \mathrm{i}} z ^ {2} \mathrm{d} z & = \int_ {0} ^ {1} (3 t + \mathrm{i} t) ^ {2} (3 + \mathrm{i}) \mathrm{d} t \\ & = (3 + \mathrm{i}) ^ {3} \int_ {0} ^ {1} t ^ {2} \mathrm{d} t \\ & = \left. \frac {1}{3} (3 + \mathrm{i}) ^ {3} t ^ {3} \right| _ {0} ^ {1} = \frac {1}{3} (3 + \mathrm{i}) ^ {3} = 6 + \frac {2 6}{3} \mathrm{i} \end{array}
$$

$$
\int_ {0} ^ {3 + \mathrm{i}} z ^ {2} \mathrm{d} z = \int_ {0} ^ {3} z ^ {2} \mathrm{d} z + \int_ {3} ^ {3 + \mathrm{i}} z ^ {2} \mathrm{d} z = \int_ {C _ {1}} z ^ {2} \mathrm{d} z + \int_ {C _ {2}} z ^ {2} \mathrm{d} z \tag {2}
$$

$C_1$ 之参数方程为 $\left\{ \begin{array}{l}x = 3t,\\ y = 0, \end{array} \right.$ $(0\leqslant t\leqslant 1);C_{2}$ 之参数方程为

$$
\left\{ \begin{array}{l l} x = 3 \\ y = t \end{array} \right. (0 \leqslant t \leqslant 1)
$$

故

$$
\int_ {0} ^ {3 + \mathrm{i}} z ^ {2} \mathrm{d} z = \int_ {0} ^ {1} 9 t ^ {2} \cdot 3 \mathrm{d} t + \int_ {0} ^ {1} (3 + \mathrm{i} t) ^ {2} \cdot \mathrm{id} t = 6 + \frac {2 6}{3} \mathrm{i}
$$

(3) 

$$
\int_ {0} ^ {3 + \mathrm{i}} z ^ {2} \mathrm{d} z = \int_ {0} ^ {\mathrm{i}} z ^ {2} \mathrm{d} t + \int_ {\mathrm{i}} ^ {3 + \mathrm{i}} z ^ {2} \mathrm{d} z = \int_ {C _ {3}} z ^ {2} \mathrm{d} z + \int_ {C _ {4}} z ^ {2} \mathrm{d} z
$$

$$
C _ {4}: z = \mathrm{i} t \quad (0 \leqslant t \leqslant 1); C _ {3}: z = 3 t + \mathrm{i} \quad (0 \leqslant t \leqslant 1)
$$

故

$$
\int_ {0} ^ {3 + \mathrm{i}} z ^ {2} \mathrm{d} z = \int_ {0} ^ {1} - t ^ {2} \cdot \mathrm{id} t + \int_ {0} ^ {1} (3 t + \mathrm{i}) ^ {2} \cdot 3 \mathrm{d} t = 6 + \frac {2 6}{3} \mathrm{i}
$$

2. 分别沿 $y = x$ 与 $y = x^2$ 算出积分 $\int_{0}^{1 + i}(x^2 + iy)dz$ 的值.

$$
\begin{array}{r l} & {\text {解} \quad (1) \text {沿} y = x. \text {此时} z = t + \mathrm{i} t \quad (0 \leqslant t \leqslant 1). \mathrm{d} z = (1 + \mathrm{i}) \mathrm{d} t, \text {于是}} \\ & {\int_ {0} ^ {1 + \mathrm{i}} (x ^ {2} + \mathrm{i} y) \mathrm{d} z = \int_ {0} ^ {1} (t ^ {2} + \mathrm{i} t) (1 + \mathrm{i}) \mathrm{d} t} \\ & {\qquad = (1 + \mathrm{i}) \int_ {0} ^ {1} (t ^ {2} + \mathrm{i} t) \mathrm{d} t = (1 + \mathrm{i}) \left(\frac {1}{3} + \frac {\mathrm{i}}{2}\right) = - \frac {1}{6} + \frac {5}{6} \mathrm{i}} \end{array}
$$

(2) 沿 $y = x^2$ ，此时 $z = t + \mathrm{i}t^2$ （ $0 \leqslant t \leqslant 1$ ）. $\mathrm{d}z = (1 + \mathrm{i}2t)\mathrm{d}t$ ，故

$$
\begin{array}{r l} \int_ {0} ^ {1 + \mathrm{i}} (x ^ {2} + \mathrm{i} y) \mathrm{d} z & = \int_ {0} ^ {1} (t ^ {2} + \mathrm{i} t ^ {2}) (1 + \mathrm{i} 2 t) \mathrm{d} t \\ & = (1 + \mathrm{i}) \int_ {0} ^ {1} t ^ {2} (1 + \mathrm{i} 2 t) \mathrm{d} t = (1 + \mathrm{i}) \int_ {0} ^ {1} (t ^ {2} + \mathrm{i} 2 t ^ {3}) \mathrm{d} t \\ & = (1 + \mathrm{i}) \left(\frac {1}{3} + \frac {\mathrm{i}}{2}\right) = - \frac {1}{6} + \frac {5}{6} \mathrm{i} \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/dd392b4a7f5f691904d1274a6c77eb74eb3993693b785f5f5c8d04f2104d7740.jpg)


3. 计算积分 $\oint_{C} |z| \bar{z} \mathrm{d}z$ ，其中 $C$ 是一条闭路，由直线段： $-1 \leqslant x \leqslant 1, y = 0$ 与上半单位圆周组成（如图）.

解 区间 $[-1,1]$ 的参数方程为 $\left\{\begin{aligned}x &= t \\ y &= 0\end{aligned}\right.$ ，即

$z = t$ $(-1\leqslant t\leqslant 1)$ ，从1到-1的上半单位圆周的参数方程为 $z = \mathrm{e}^{\mathrm{i}\theta}$ （ $0\leqslant \theta \leqslant$ $\pi)$ .于是

$$
\begin{array}{r l} \oint_ {C} | z | \bar {z} \mathrm{d} z & = \int_ {- 1} ^ {1} | t + \mathrm{i} \cdot 0 | \overline {{(t + \mathrm{i} \cdot 0)}} \mathrm{d} (t + \mathrm{i} \cdot 0) + \int_ {0} ^ {\pi} | \mathrm{e} ^ {\mathrm{i} \theta} | \overline {{\mathrm{e} ^ {\mathrm{i} \theta}}} \mathrm{de} ^ {\mathrm{i} \theta} \\ & = \int_ {- 1} ^ {1} | t | t \mathrm{d} t + \int_ {0} ^ {\pi} \mathrm{id} t = \pi \mathrm{i} \end{array}
$$

4. 设 $f(z)$ 在单连域 $D$ 内解析, $C$ 为 $D$ 内任何一条正向简单闭曲线, 问

$$
\oint_ {C} \operatorname{Re} [ f (z) ] \mathrm{d} z = \oint_ {C} \operatorname{Im} [ f (z) ] \mathrm{d} z = 0
$$

是否成立. 如果成立, 给出证明; 如果不成立, 举例说明.

解 未必成立. 令 $f(z) = z, C: |z| = 1$ , 则 $f(z)$ 在全平面上解析, 但是

$$
\begin{array}{r l} \oint_ {C} \operatorname{Re} [ f (z) ] \mathrm{d} z & = \int_ {0} ^ {2 \pi} \operatorname{Re} [ \mathrm{e} ^ {\mathrm{i} \theta} ] \mathrm{de} ^ {\mathrm{i} \theta} \\ & = \int_ {0} ^ {2 \pi} \cos \theta (- \sin \theta + \mathrm{i} \cos \theta) \mathrm{d} \theta = \pi \mathrm{i} \neq 0 \end{array}
$$

$$
\begin{array}{r l} \oint_ {C} \mathrm{Im} [ f (z) ] \mathrm{d} z & = \int_ {0} ^ {2 \pi} \mathrm{Im} [ \mathrm{e} ^ {\mathrm{i} \theta} ] \mathrm{de} ^ {\mathrm{i} \theta} \\ & = \int_ {0} ^ {2 \pi} \sin \theta (- \sin \theta + \mathrm{i} \cos \theta) \mathrm{d} \theta = - \pi \neq 0 \end{array}
$$

5. 利用在单位圆上 $\bar{z} = \frac{1}{z}$ 的性质及柯西积分公式说明 $\oint_{C} \bar{z} \, \mathrm{d}z = 2\pi \mathrm{i}$ , 其中 $C$ 表示单位圆周 $|z| = 1$ , 且沿正向积分.

证 因在 $C$ 上有 $\bar{z} = \frac{1}{z}$ , 故

$$
\oint_ {C} \bar {z} d z = \oint_ {C} \frac {1}{z} d z
$$

又因由柯西积分公式有

$$
\oint_ {C} \frac {1}{z} \mathrm{d} z = 2 \pi \mathrm{i}
$$

于是

$$
\oint_ {C} \bar {z} d z = 2 \pi i
$$

6. 计算积分 $\oint_{C} \frac{\bar{z}}{|z|} \mathrm{d}z$ 的值, 其中 $C$ 为正向圆周: (1) $|z| = 2$ ; (2) $|z| = 4$ .

解（1）因在 $|z| = 2$ 上有 $|z| = 2, z \cdot \bar{z} = |z|^2 = 4$ ，从而有 $\bar{z} = \frac{4}{z}$ ，故有

$$
\oint_ {C} \frac {\bar {z}}{| z |} \mathrm{d} z = \oint_ {| z | = 2} \frac {\frac {4}{z}}{2} \mathrm{d} z = \oint_ {| z | = 2} \frac {2}{z} \mathrm{d} z = 4 \pi \mathrm{i}
$$

(2) 因在 $\left|z\right|=4$ 上有 $\left|z\right|=4, z\cdot\bar{z}=\left|z\right|^{2}=16$ ，从而有 $\bar{z}=\frac{16}{z}$ ，故有 $\oint_{C}\frac{\bar{z}}{\left|z\right|}\mathrm{d}z=\oint_{\left|z\right|=4}\frac{\underline{16}}{4}\mathrm{d}z=\oint_{\left|z\right|=4}\frac{4}{z}\mathrm{d}z=8\pi i$ 

7. 直接得出下列积分的结果，并说明理由.
(1) $\oint_{|z|=1}\frac{3z+5}{z^{2}+2z+4}dz;$ (2) $\oint_{|z|=1}\frac{e^{z}}{\cos z}dz;$ (3) $\oint_{|z|=2}e^{z}(z^{2}+1)dz;$ (4) $\oint_{|z|=\frac{1}{2}}\frac{dz}{(z^{2}-1)(z^{2}-1)}.$ 

解（1）因被积函数 $\frac{3z + 5}{z^2 + 2z + 4}$ 的奇点 $z = -1 \pm \sqrt{3}\mathrm{i}$ 均在 $|z| = 1$ 的外部，从而被积函数 $\frac{3z + 5}{z^2 + 2z + 4}$ 在 $|z| \leqslant 1$ 上解析，故由Cauchy-Gourssat定理，有

$$
\oint_ {| z | = 1} \frac {3 z + 5}{z ^ {2} + 2 z + 4} \mathrm{d} z = 0
$$

(2) 因被积函数 $\frac{\mathrm{e}^z}{\cos z}$ 的奇点均在 $|z| = 1$ 的外部, 从而它在 $|z| \leqslant 1$ 上解析, 故 $\oint_{|z| = 1} \frac{\mathrm{e}^z}{\cos z} \mathrm{d}z = 0$ .

(3) 因被积函数 $\mathrm{e}^z (z^2 + 1)$ 在全平面解析, 故 $\oint_{|z| = 2} \mathrm{e}^z (z^2 + 1) \mathrm{d}z = 0$ ;

(4) 因被积函数 $\frac{1}{(z^2 - 1)(z^3 - 1)}$ 的奇点均在 $|z| = \frac{1}{2}$ 的外部, 从而它在 $|z| \leqslant \frac{1}{2}$ 上解析, 故 $\oint_{|z| = \frac{1}{2}} \frac{\mathrm{d}z}{(z^2 - 1)(z^3 - 1)} = 0$ .

8. 沿指定曲线的正向计算下列各积分.

(1) $\oint_{C} \frac{\mathrm{e}^{z}}{z - 2} \mathrm{d}z, C: |z - 2| = 1;$ 

(2) $\oint_{C} \frac{\cos\pi z}{(z - 1)^{5}} \mathrm{d}z, C: |z| = r > 1;$ 

(3) $\oint_{C} \frac{\sin z}{\left(z - \frac{\pi}{2}\right)^2} dz, \quad C: |z| = 2;$ 

(4) $\oint_{C} \frac{\mathrm{d}z}{(z^2 + 1)(z^2 + 4)}, C: |z| = \frac{3}{2}$ ; 

(5) $\oint_{C} \frac{3z^2 + 7z + 1}{(z + 1)^3} \mathrm{d}z, C: |z + i| = 1$ ; 

(6) $\oint_{C} \frac{\mathrm{d}z}{z^2 - a^2}, C: |z - a| = a (a > 0)$ ; 

(7) $\oint_{C} \frac{\cos z}{z^3} \mathrm{d}z$ ，其中 $C = C_1 + C_2^{-}$ ， $C_1: |z| = 2, C_2: |z| = 3$ ;

(8) $\oint_{C} \frac{\mathrm{e}^{z}}{(z - a)^{3}} \mathrm{d} z$ ，其中 $a$ 为 $|a| \neq 1$ 的任何复数， $C: |z| = 1$ ;

(9) $\oint_{C} \frac{e^{-z} \sin z}{z^2} dz, C: |z - i| = 2;$ 

(10) $\oint_{C} \frac{3z + 2}{(z^4 - 1)} \mathrm{d}z, C: |z - (1 + i)| = \sqrt{2}$ . 

解 (1) 由 Cauchy 积分公式, $\oint_{C} \frac{\mathrm{e}^{z}}{z - 2} \mathrm{d}z = 2\pi \mathrm{i}\mathrm{e}^{z}|_{z=2} = 2\pi \mathrm{e}^{2}\mathrm{i}$ .

(2) 由高阶求导公式, $\oint_{C} \frac{\cos\pi z}{(z-1)^{5}} dz = \frac{2\pi i}{4!} (\cos\pi z)^{m} \bigg|_{z=1} = -\frac{\pi^{5}}{12} i.$ 

(3) 由高阶求导公式, $\oint_{C} \frac{\sin z}{\left(z - \frac{\pi}{2}\right)^{2}} dz = 2\pi i (\sin z)'|_{z = \frac{\pi}{2}} = 0.$ 

(4) 因被积函数的奇点 $z = \pm i$ 在 $C$ 的内部, $z = \pm 2i$ 在 $C$ 的外部, 故由复合闭路定理及 Cauchy 积分公式有

$$
\begin{array}{l} \oint_ {C} \frac {\mathrm{d} z}{(z ^ {2} + 1) (z ^ {2} + 4)} = \oint_ {| z - i | = \frac {1}{3}} \frac {\mathrm{d} z}{(z ^ {2} + 1) (z ^ {2} + 4)} + \oint_ {| z + i | = \frac {1}{3}} \frac {\mathrm{d} z}{(z ^ {2} + 1) (z ^ {2} + 4)} \\ = \oint_ {| z - i | = \frac {1}{3}} \frac {\overline {{(z + i) (z ^ {2} + 4)}}}{z - i} \mathrm{d} z + \oint_ {| z + i | = \frac {1}{3}} \frac {\overline {{(z - i) (z ^ {2} + 4)}}}{z + i} \mathrm{d} z \\ = 2 \pi \mathrm{i} \left. \frac {1}{(z + i) (z ^ {2} + 4)} \right| _ {z = i} + 2 \pi \mathrm{i} \left. \frac {1}{(z - i) (z ^ {2} + 4)} \right| _ {z = - i} \end{array}
$$

$$
= \frac {\pi}{3} - \frac {\pi}{3} = 0
$$

(5) 因被积函数 $\frac{3z^2 + 7z + 1}{(z + 1)^3}$ 的奇点 $z = -1$ 在 $C: |z + i| = 1$ 的外部, 从而它在 $|z + i| \leqslant 1$ 上解析, 故由 Cauchy-Gourssat 定理, 有 $\oint_{C} \frac{3z^2 + 7z + 1}{(z + 1)^3} dz = 0$ .

(6) 方法 1: $\oint_{C} \frac{\mathrm{d}z}{z^2 - a^2} = \oint_{C} \frac{\frac{1}{z + a}}{z - a} \mathrm{d}z = 2\pi \mathrm{i} \frac{1}{z + a} \Big|_{z = a} = \frac{\pi}{a} \mathrm{i}$ 

方法2： $\oint_{C}\frac{\mathrm{d}z}{z^2 - a^2} = \frac{1}{2a}\Big[\oint_{C}\frac{1}{z - a}\mathrm{d}z - \oint_{C}\frac{1}{z + a}\mathrm{d}z\Big]$ $= \frac{1}{2a}[2\pi \mathrm{i} - 0] = \frac{\pi}{a}\mathrm{i}$ 

(7) 由复合闭路定理, 有

$$
\oint_ {C _ {2}} \frac {\cos z}{z ^ {3}} d z = \oint_ {C _ {1}} \frac {\cos z}{z ^ {3}} d z
$$

故

$$
\oint_ {C _ {1}} \frac {\cos z}{z ^ {3}} \mathrm{d} z + \oint_ {C _ {2} ^ {-}} \frac {\cos z}{z ^ {3}} \mathrm{d} z = 0
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/68fddbec-adb9-4c6b-ab61-6bcd46c7ccab/b33ad0893994a86befe861595d026328318cea27d0dcf7504a2bd072653d1756.jpg)


即

$$
\oint_ {C} \frac {\cos z}{z ^ {3}} \mathrm{d} z = 0
$$

(8) 当 $|a| < 1$ 时, $a$ 在 $C$ 的内部, 故由高阶求导公式得

$$
\oint_ {C} \frac {\mathrm{e} ^ {z}}{(z - a) ^ {3}} \mathrm{d} z = \left. \frac {2 \pi \mathrm{i}}{2 !} (\mathrm{e} ^ {z}) ^ {\prime \prime} \right| _ {z = a} = \pi \mathrm{e} ^ {a} \mathrm{i}
$$

当 $|a| > 1$ 时， $a$ 在 $C$ 的外部，故由Cauchy-Gourssat定理得

$$
\oint_ {C} \frac {\mathrm{e} ^ {z}}{(z - a) ^ {3}} \mathrm{d} z = 0
$$

(9) 由 Cauchy 积分公式得

$$
\oint_ {C} \frac {\mathrm{e} ^ {- z} \sin z}{z ^ {2}} \mathrm{d} z = 2 \pi \mathrm{i} (\mathrm{e} ^ {- z} \sin z) ^ {\prime} | _ {z = 0} = 2 \pi \mathrm{i}
$$

(10) 被积函数 $\frac{3z + 2}{(z^4 - 1)}$ 的奇点 $z = 1, i$ 在 $C$ 的内部而奇点 $z = -1, -i$ 在 $C$ 的外部，作圆周 $C_1: |z - 1| = r$ 和 $C_2: |z - i| = r$ 且取 $r$ 充分小使得 $C_1$ 和 $C_2$ 均在 $C$ 的内部并且互不相交也互不包含，则由复合闭路定理及Cauchy积分定理得

$$
\begin{array}{l} \oint_ {C} \frac {3 z + 2}{(z ^ {4} - 1)} \mathrm{d} z = \oint_ {C _ {1}} \frac {3 z + 2}{z ^ {4} - 1} \mathrm{d} z + \oint_ {C _ {2}} \frac {3 z + 2}{z ^ {4} - 1} \mathrm{d} z \\ = \oint_ {C _ {1}} \frac {3 z + 2}{(z + 1) (z ^ {2} + 1)} \mathrm{d} z + \oint_ {C _ {2}} \frac {3 z + 2}{(z + i) (z ^ {2} - 1)} \mathrm{d} z \end{array}
$$

$$
\begin{array}{l} = 2 \pi \mathrm{i} \left[ \frac {3 z + 2}{(z + 1) (z ^ {2} + 1)} \right] \Big | _ {z = 1} + 2 \pi \mathrm{i} \left[ \frac {3 z + 2}{(z + \mathrm{i}) (z ^ {2} - 1)} \right] \Big | _ {z = \mathrm{i}} \\ = \frac {5}{2} \pi \mathrm{i} - \left(\frac {3}{2} \pi \mathrm{i} + \pi\right) = (- 1 + \mathrm{i}) \pi \end{array}
$$

9. 设 $C$ 为不经过 $a$ 与 $-a$ 的正向简单闭曲线, $a$ 为不等于零的任何复数, 试就 $a$ 与 $-a$ 同 $C$ 的各种不同位置, 计算积分 $\oint_{C} \frac{z}{z^2 - a^2} \mathrm{d}z$ .

解 (i) 当 $a$ 在 $C$ 的内部而 $-a$ 在 $C$ 的外部时，

$$
\oint_ {C} \frac {z}{z ^ {2} - a ^ {2}} \mathrm{d} z = \oint_ {C} \frac {\overline {{z + a}}}{z - a} \mathrm{d} z = 2 \pi \mathrm{i} \left. \frac {z}{z + a} \right| _ {z = a} = \pi \mathrm{i}
$$

(ii) 当 $-a$ 在 $C$ 的内部而 $a$ 在 $C$ 的外部时，

$$
\oint_ {C} \frac {z}{z ^ {2} - a ^ {2}} \mathrm{d} z = \oint_ {C} \frac {\overline {{z - a}}}{z + a} \mathrm{d} z = 2 \pi \mathrm{i} \left. \frac {z}{z - a} \right| _ {z = - a} = \pi \mathrm{i}
$$

(iii) 当 $a$ 与 $-a$ 在 $C$ 的内部时, 设 $C_1, C_2$ 分别为以 $a, -a$ 为心半径充分小的圆周使 $C_1, C_2$ 均在 $C$ 的内部且互不相交也互不包含, 则由复合闭路定理及 Cauchy 积分公式得

$$
\oint_ {C} \frac {z}{z ^ {2} - a ^ {2}} \mathrm{d} z = \oint_ {C _ {1}} \frac {\overline {{z + a}}}{z - a} \mathrm{d} z + \oint_ {C _ {2}} \frac {\overline {{z - a}}}{z + a} \mathrm{d} z = \pi \mathrm{i} + \pi \mathrm{i} = 2 \pi \mathrm{i}
$$

(iv) 当 $a$ 与 $-a$ 都在 $C$ 的外部时, 由 Cauchy-Gourssat 定理得

$$
\oint_ {C} \frac {z}{z ^ {2} - a ^ {2}} d z = 0
$$

10. 设 $f(z)$ 与 $g(z)$ 在区域 $D$ 内处处解析, $C$ 为 $D$ 内任何一条简单光滑闭曲线, 它的内部全属于 $D$ . 如果 $f(z) = g(z)$ 在 $C$ 上所有点都成立, 试证在 $C$ 的内部所有点处 $f(z) = g(z)$ 也成立.

证 因 $f(z), g(z)$ 在 $D$ 内处处解析故在 $C$ 上及其内部也处处解析, 设 $z_0$ 为 $C$ 的内部的任一点, 则由 Cauchy 积分定理有

$$
f (z _ {0}) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{z - z _ {0}} \mathrm{d} z, \quad g (z _ {0}) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {g (z)}{z - z _ {0}} \mathrm{d} z
$$

又因在 $C$ 上， $f(z) = g(z)$ ，故

$$
\oint_ {C} \frac {f (z)}{z - z _ {0}} d z = \oint_ {C} \frac {g (z)}{z - z _ {0}} d z
$$

从而 $f(z_0) = g(z_0)$ . 由 $z_0$ 的任意性, 在 $C$ 的内部均有 $f(z) = g(z)$ .

## B 类

1. 证明：若 $f(z)$ 在单位圆 $|z| < 1$ 内解析，且 $|f(z)| \leqslant \frac{1}{1 - |z|}$ ，则

$\left|f^{(n)}(0)\right|<\mathrm{e}(n+1)!,n=1,2,\cdots$ 

证 由高阶求导公式

$$
f ^ {(n)} (0) = \frac {n !}{2 \pi \mathrm{i}} \oint_ {| z | = r} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z \quad (0 <   r <   1)
$$

故

$$
\begin{array}{r l} | f ^ {(n)} (0) | & \leqslant \frac {n !}{2 \pi} \oint_ {| z | = r} \frac {| f (z) |}{| z | ^ {n + 1}} | d z | \\ & \leqslant \frac {n !}{2 \pi} \oint_ {| z | = r} \frac {1}{(1 - | z |) | z | ^ {n + 1}} d s \\ & = \frac {n !}{(1 - r) r ^ {n}} \end{array}
$$

取 $r = \frac{n}{n + 1}$ ，得

$$
\mid f ^ {(n)} (0) \mid \leqslant (n + 1)! \left(1 + \frac {1}{n}\right) ^ {n} <   \mathrm{e} (n + 1)!, n = 1, 2, \dots
$$

2. 设 $f(z)$ 在单连通区域 $D$ 内解析, 且不为零, $C$ 为 $D$ 内任何一条简单光滑闭曲线, 问积分 $\oint_{C} \frac{f'(z)}{f(z)} \mathrm{d}z$ 是否为零? 为什么?

解 等于零. 因 $f(z)$ 在 $D$ 内解析, 故 $f(z)$ 具有各阶导数且仍为解析函数, 从而 $f'(z)$ 在 $D$ 内也解析. 又因在 $D$ 内 $f(z) \neq 0$ , 故 $\frac{f'(z)}{f(z)}$ 在 $D$ 内解析, 从而在 $C$ 上及 $C$ 的内部也解析, 于是由 Cauchy-Gourssat 定理, 有

$$
\oint_ {C} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = 0
$$

3. 设函数 $f(z)$ 在 $0 < |z| < 1$ 内解析，且沿任何圆周 $C: |z| = r, 0 < r < 1$ 的积分为零，问 $f(z)$ 是否必须在 $z = 0$ 处解析？试举例说明之。

解 不一定. 如令 $f(z) = \frac{1}{z^2}$ , 则其在 $0 < |z| < 1$ 内解析, 且沿任何圆周 $C: |z| = r, 0 < r < 1$ 的积分

$$
\oint_ {C} f (z) \mathrm{d} z = \oint_ {| z | = r} \frac {1}{z ^ {2}} \mathrm{d} z = 0
$$

但显然 $f(z) = \frac{1}{z^2}$ 在 $z = 0$ 处不解析.

4. 设 $f(z)$ 是单连通区域 $D$ 内除 $z_0$ 以外解析的函数且 $\lim_{z \to z_0} (z - z_0)f(z) = 0$ , 则于任一属于 $D$ 而不通过 $z_0$ 的简单光滑闭曲线 $C$ , 恒有 $\oint_C f(z) dz = 0$ .

证 (i) 当 $z_0$ 在 $C$ 的外部时, 由 Cauchy-Gourssat 定理显然有 $\oint_{C} f(z) dz = 0$ ;

(ii) 当 $z_0$ 在 $C$ 的内部时, 设 $C_r: |z - z_0| = r > 0$ , 则当 $r$ 充分小时, 有 $C_r$ 的内部及 $C_r$ 均含于 $C$ 的内部, 故由复合闭路定理, 有 $\oint_C f(z) \mathrm{d}z = \oint_{C_r} f(z) \mathrm{d}z$ . 又因 $\lim_{z \to z_0} (z - z_0) f(z) = 0$ , 故 $\forall \varepsilon > 0$ , $\exists \delta > 0$ , 使得当 $0 < |z - z_0| < \delta$ 时, 有 $|(z - z_0)f(z)| < \varepsilon$ . 取 $r$ 充分小且 $r < \delta$ , 则当 $z \in C_r$ 时有 $|(z - z_0)f(z)| < \varepsilon$ , 于是

$$
\begin{array}{r l} \left| \oint_ {C} f (z) \mathrm{d} z \right| & = \left| \oint_ {C _ {r}} f (z) \mathrm{d} z \right| = \left| \oint_ {C _ {r}} \frac {(z - z _ {0}) f (z)}{z - z _ {0}} \mathrm{d} z \right| \\ & \leqslant \oint_ {C _ {r}} \frac {| (z - z _ {0}) f (z) |}{| z - z _ {0} |} | \mathrm{d} z | \\ & \leqslant \frac {\varepsilon}{r} \oint_ {C _ {r}} \mathrm{d} s = \frac {\varepsilon}{r} \cdot 2 \pi r = 2 \pi \varepsilon \end{array}
$$

即 $\forall \varepsilon > 0$ ，有 $\left|\oint_{C} f(z) \mathrm{d}z\right| \leqslant 2\pi \varepsilon$ ，令 $\varepsilon \to 0$ 得

$$
\Big | \oint_ {C} f (z) \mathrm{d} z \Big | \leqslant 0 \text {即} \oint_ {C} f (z) \mathrm{d} z = 0
$$

5. 设 $C$ 为一内部包含实轴上线段 $[a, b]$ 的简单光滑闭曲线，函数 $f(z)$ 在 $C$ 内及其上解析且在 $[a, b]$ 上取实值。证明对于任两点 $z_1, z_2 \in [a, b]$ ，总有点 $z_0 \in [a, b]$ 使

$$
\oint_ {C} \frac {f (z)}{(z - z _ {1}) (z - z _ {2})} \mathrm{d} z = \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z
$$

证 不妨设 $z_{1} < z_{2}$ . 由 Cauchy 积分公式, 得

$$
\begin{array}{r l} \oint_ {C} \frac {f (z)}{(z - z _ {1}) (z - z _ {2})} \mathrm{d} z & = \frac {1}{z _ {2} - z _ {1}} \left[ \oint_ {C} \frac {f (z)}{z - z _ {2}} \mathrm{d} z - \oint_ {C} \frac {f (z)}{z - z _ {1}} \mathrm{d} z \right] \\ & = \frac {1}{z _ {2} - z _ {1}} [ 2 \pi \mathrm{i} f (z _ {2}) - 2 \pi \mathrm{i} f (z _ {1}) ] \\ & = 2 \pi \mathrm{i} \frac {f (z _ {2}) - f (z _ {1})}{z _ {2} - z _ {1}} \end{array}\tag{*}
$$

由数学分析中的中值定理,有

$$
\frac {f (z _ {2}) - f (z _ {1})}{z _ {2} - z _ {1}} = f ^ {\prime} (z _ {0}), \text {其中} z _ {0} \in [ z _ {1}, z _ {2} ]
$$

又由高阶求导公式,有

$$
\frac {f (z _ {2}) - f (z _ {1})}{z _ {2} - z _ {1}} = f ^ {\prime} (z _ {0}) = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z\tag{* *}
$$

于是由 $(*)$ ， $(**)$ 式，得

$$
\oint_ {C} \frac {f (z)}{(z - z _ {1}) (z - z _ {2})} \mathrm{d} z = \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {2}} \mathrm{d} z,
$$

$$
z _ {0} \in [ z _ {1}, z _ {2} ] \subset [ a, b ]
$$

6. 设函数 $f(z)$ 在 $|z| \leqslant 1$ 上解析，且 $f(0) = 1$ . 计算积分

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \left| 2 \pm \left(z + \frac {1}{z}\right) \right| f (z) \frac {\mathrm{d} z}{z}
$$

再利用极坐标导出下式

$$
\frac {2}{\pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \cos^ {2} \frac {\theta}{2} \mathrm{d} \theta = 2 + f ^ {\prime} (0)
$$

$$
\frac {2}{\pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \sin^ {2} \frac {\theta}{2} \mathrm{d} \theta = 2 - f ^ {\prime} (0)
$$

解 由 Cauchy 积分公式及高阶求导公式得

$$
\begin{array}{l} \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \left| 2 \pm \left(z + \frac {1}{z}\right) \right| f (z) \frac {\mathrm{d} z}{z} \\ = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \frac {2 f (z)}{z} \mathrm{d} z \pm \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \frac {(z ^ {2} + 1) f (z)}{z ^ {2}} \mathrm{d} z \\ = 2 f (0) \pm [ (z ^ {2} + 1) f (z) ] ^ {\prime} | _ {z = 0} \\ = 2 \pm f ^ {\prime} (0) \end{array}
$$

由复积分计算公式,有

$$
\begin{array}{l} \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \left\{2 \pm \left(z + \frac {1}{z}\right) \right\} f (z) \frac {\mathrm{d} z}{z} \\ = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \left\{2 \pm \left(\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}\right) \right\} f (\mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{id} \theta \\ = \frac {1}{\pi} \int_ {0} ^ {2 \pi} (1 \pm \cos \theta) f (\mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{d} \theta \end{array}
$$

故

$$
\frac {1}{\pi} \int_ {0} ^ {2 \pi} (1 \pm \cos \theta) f (\mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{d} \theta = 2 \pm f ^ {\prime} (0)
$$

又因 $1 + \cos \theta = 2\cos^2{\frac{\theta}{2}},1 - \cos \theta = 2\sin^2{\frac{\theta}{2}}$ ，于是有

$$
\frac {2}{\pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \cos^ {2} \frac {\theta}{2} \mathrm{d} \theta = 2 + f ^ {\prime} (0)
$$

$$
\frac {2}{\pi} \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \theta}) \sin^ {2} \frac {\theta}{2} \mathrm{d} \theta = 2 - f ^ {\prime} (0)
$$

## 第四章 级数

## 一、内容提要

## § 4.1 复数项级数与复变函数项级数

## 1. 复数项级数

(1) 记 $z_{n} = a_{n} + \mathrm{i}b_{n}, z_{0} = a + \mathrm{i}b$ ，则

$$
\lim _ {n \to \infty} z _ {n} = z _ {0} \Longleftrightarrow \lim _ {n \to \infty} a _ {n} = a; \lim _ {n \to \infty} b _ {n} = b
$$

(2) 设 $z_{n} = a_{n} + \mathrm{i}b_{n}, z_{0} = a + \mathrm{i}b$ ，则 $\sum_{n=1}^{\infty} z_{n}$ 收敛，且和为 $z_{0} \Longleftrightarrow \sum_{n=1}^{\infty} a_{n}$ 与 $\sum_{n=1}^{\infty} b_{n}$ 同时收敛，其和分别为 $a$ 与 $b$ .

(3) $\sum_{n=1}^{\infty} z_n$ 收敛 $\Rightarrow \lim_{n \to \infty} z_n = 0$ .

(4) 设 $z_{n} = a_{n} + \mathrm{i}b_{n}$ , 则 $\sum_{n=1}^{\infty} |z_{n}|$ 收敛 $\Longleftrightarrow \sum_{n=1}^{\infty} |a_{n}|$ 与 $\sum_{n=1}^{\infty} |b_{n}|$ 同时收敛.

(5) 绝对收敛的级数本身必收敛.

## 2. 复变函数项级数

(1) 若复变函数 $f_{n}(z)(n=1,2,\cdots)$ 均定义于点集 E 上，且有 $\left|f_{n}(z)\right|\leqslant M_{n}$ $(n=1,2,\cdots)$ ，而正项级数 $\sum_{n=1}^{\infty}M_{n}$ 收敛，则 $\sum_{n=1}^{\infty}f_{n}(z)$ 在 E 上一致收敛.

(2) 若 $f_{n}(z)(n=1,2,\cdots)$ 在区域 D 内连续，级数 $\sum_{n=1}^{\infty}f_{n}(z)$ 在 D 内一致收敛于函数 $S(z)$ ，则 $S(z)$ 在 D 内连续.

(3) 若 $f_{n}(z)(n=1,2,\cdots)$ 均在光滑或分段光滑曲线 C 上连续，级数 $\sum_{n=1}^{\infty}f_{n}(z)$ 在 C 上一致收敛于函数 $S(z)$ ，则 $S(z)$ 在 C 上可积，且有

$$
\int_ {C} S (z) \mathrm{d} z = \sum_ {n = 1} ^ {\infty} \int_ {C} f _ {n} (z) \mathrm{d} z
$$

(4) 若 $f_{n}(z)(n=1,2,\cdots)$ 均在区域 D 内解析，且 $\sum_{n=1}^{\infty}f_{n}(z)$ 在 D 内一致收敛于函数 $S(z)$ ，则 $S(z)$ 在 D 内解析且有

$$
S ^ {\prime} (z) = \sum_ {n = 1} ^ {\infty} f _ {n} ^ {\prime} (z) \quad (z \in D)
$$

## § 4.2 幂级数

## 1. Abel 定理

(i) 若级数 $\sum_{n=0}^{\infty} a_n z^n$ 在 $z_0 (\neq 0)$ 点收敛, 则它在以原点为圆心、 $|z_0|$ 为半径的圆盘内绝对收敛, 在所有半径小于 $|z_0|$ 的闭同心圆盘 $|z| \leqslant \rho |z_0|(0 < \rho < 1)$ 上一致收敛; (ii) 若级数 $\sum_{n=0}^{\infty} a_n z^n$ 在 $z_0 (\neq 0)$ 点发散, 则它在满足 $|z| > |z_0|$ 的点 $z$ 处发散.

## 2. 幂级数的收敛半径与收敛圆(盘)

对任何幂级数 $\sum_{n=0}^{\infty} a_0 (z - z_0)^n$ 必有惟一的满足 $R \geqslant 0$ 的 $R$ 与之对应称之为其收敛半径，并且当 $R > 0$ 时，它在圆（盘） $|z - z_0| < R$ 内绝对收敛，在所有半径小于 $R$ 的闭同心圆（盘） $|z - z_0| \leqslant r (0 < r < R)$ 上一致收敛（称为在圆 $|z - z_0| < R$ 内闭一致收敛）；它在 $|z - z_0| > R$ 内发散即在圆 $|z - z_0| < R$ 的外部发散。圆（盘） $|z - z_0| < R$ 称为它的收敛圆（盘）。

## 3. 幂级数的收敛半径的求法

(1) 检比法: 对于幂级数 $\sum_{n=0}^{\infty}a_{n}(z-z_{0})^{n}$ ，若 $\lim_{n\to\infty}\left|\frac{a_{n+1}}{a_{n}}\right|=\lambda$ ，则它的收敛半径为

$$
R = \left\{ \begin{array}{l l} + \infty , & \lambda = 0 \\ \frac {1}{\lambda}, & 0 <   \lambda <   + \infty \\ 0, & \lambda = + \infty \end{array} \right.
$$

(2) 检根法: 对于幂级数 $\sum_{n=0}^{\infty} a_n (z - z_0)^n$ , 若 $\lim_{n \to \infty} \sqrt[n]{|a_n|} = \lambda$ , 则它的收敛半径为

$$
R = \left\{ \begin{array}{l l} + \infty , & \lambda = 0 \\ \frac {1}{\lambda}, & 0 <   \lambda <   + \infty \\ 0, & \lambda = + \infty \end{array} \right.
$$

## 4. 幂级数的性质

(1) 设幂级数 $\sum_{n=0}^{\infty} a_n (z - z_0)^n$ 的收敛半径 $R > 0$ , 则它的和函数 $S(z)$ 在 $|z - z_0| < R$ 内解析, 且

$$
S ^ {(k)} (z) = k! a _ {k} + \frac {(k + 1) !}{1 !} a _ {k + 1} (z - z _ {0}) + \frac {(k + 2) !}{2 !} a _ {k + 2} (z - z _ {0}) ^ {2} + \dots ,
$$

$$
k = 1, 2, 3, \dots
$$

(2) 设幂级数 $\sum_{n=0}^{\infty} a_n (z - z_0)^n$ 的收敛半径 $R > 0, C$ 为收敛圆盘 $|z - z_0| < R$ 内的任一条光滑或分段光滑曲线，则它的和函数 $S(z)$ 在 $C$ 上可积，且

$$
\int_ {C} S (z) \mathrm{d} z = \sum_ {n = 0} ^ {\infty} \int_ {C} a _ {n} (z - z _ {0}) ^ {n} \mathrm{d} z
$$

## 5. 幂级数的运算

(1) 设幂级数 $\sum_{n=0}^{\infty}\alpha_{n}z^{n}$ 的收敛半径 $R_{1}>0$ ，幂级数 $\sum_{n=0}^{\infty}\beta_{n}z^{n}$ 的收敛半径为 $R_{2}>0$ ，则：

(i) 加减法: $\left(\sum_{n=0}^{\infty} \alpha_n z^n\right) \pm \left(\sum_{n=0}^{\infty} \beta_n z^n\right) = \sum_{n=0}^{\infty} (\alpha_n \pm \beta_n) z^n$ ，且幂级数和或差的收敛半径 $R \geqslant \min\{R_1, R_2\}$ ;

(ii) 乘法: $\left(\sum_{n=0}^{\infty} \alpha_n z^n\right)\left(\sum_{n=0}^{\infty} \beta_n z^n\right) = \sum_{n=0}^{\infty} (\alpha_0 \beta_n + \alpha_1 \beta_{n-1} + \cdots + \alpha_n \beta_0) z^n$ ，且幂级数积的收敛半径 $R \geqslant \min \{R_1, R_2\}$ .

(2) 两个幂级数的商及复合运算如同多项式的商及复合运算.

## § 4.3 Taylor 级数

## 1. Taylor 展开定理

(1) 设 $f(z)$ 在区域 $D$ 内解析, $z_0 \in D$ , $R$ 为 $z_0$ 到 $D$ 的边界的距离, 则当 $|z - z_0| < R$ 时有

$$
f (z) = a _ {0} + a _ {1} \left(z - z _ {0}\right) + a _ {2} \left(z - z _ {0}\right) ^ {2} + \dots + a _ {n} \left(z - z _ {0}\right) ^ {n} + \dots
$$

其中，

$$
a _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {r}} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} \mathrm{d} z = \frac {f ^ {(n)} (z _ {0})}{n !} (n = 1, 2, \dots)
$$

$C_r$ 为以 $z_0$ 为心且含于 $\left|z - z_0\right| < R$ 内的任一圆周.

(2) 若 $f(z)$ 在点 $z_0$ 附近可用形如 $\sum_{n=0}^{\infty} a_n (z - z_0)^n$ 的幂级数表示, 则这个幂级数只能是 $f(z)$ 在 $z_0$ 点的 Taylor 级数.

## 2. 函数展开成 Taylor 级数的方法

(1) 利用 Taylor 展开式.

(2) 待定系数法.

(3) 把级数代入级数法.

(4) 利用幂级数的性质及已知函数 Taylor 展开式法.

是，由 $\sum_{n=1}^{\infty} \frac{a_n}{n}$ 收敛，只能导出 $\lim_{n \to \infty} \frac{a_n}{n} = 0$ ，而不能推出 $\lim_{n \to \infty} a_n = 0$ 。不过由 $\sum_{n=1}^{\infty} \frac{a_n}{n}$ 收敛可知它的余项 $r_n = \sum_{k=n}^{\infty} \frac{a_k}{k} \to 0$ ，从而由数学分析知 $\lim_{n \to \infty} \frac{r_1 + r_2 + \cdots + r_n}{n} = 0$ ，我们就从这儿入手。

证 令 $r_n = \sum_{k=n}^{\infty} \frac{a_k}{k}$ , 则有 $\lim_{n \to \infty} r_n = \lim_{n \to \infty} r_{n+1} = 0$ 并且

$$
r _ {1} = a _ {1} + \frac {a _ {2}}{2} + \frac {a _ {3}}{3} + \dots + \frac {a _ {n}}{n} + r _ {n + 1}
$$

$$
r _ {2} = \frac {a _ {2}}{2} + \frac {a _ {3}}{3} + \dots + \frac {a _ {n}}{n} + r _ {n + 1}
$$

$$
r _ {3} = \frac {a _ {3}}{3} + \dots + \frac {a _ {n}}{n} + r _ {n + 1}
$$

$$
r _ {n} =
$$

$$
\frac {a _ {n}}{n} + r _ {n + 1}
$$

以上 $n$ 个式子左、右分别相加得

$$
r _ {1} + r _ {2} + \dots + r _ {n} = a _ {1} + a _ {2} + \dots + a _ {n} + n r _ {n + 1}
$$

从而有

$$
\frac {r _ {1} + r _ {2} + \cdots + r _ {n}}{n} = \frac {a _ {1} + a _ {2} + \cdots + a _ {n}}{n} + r _ {n + 1}
$$

于是

$$
\lim _ {n \rightarrow \infty} \frac {a _ {1} + a _ {2} + \cdots + a _ {n}}{n} = \lim _ {n \rightarrow \infty} \frac {r _ {1} + \cdots + r _ {n}}{n} - \lim _ {n \rightarrow \infty} r _ {n + 1}
$$

又因

$$
\lim _ {n \rightarrow \infty} \frac {r _ {1} + r _ {2} + \cdots + r _ {n}}{n} = 0
$$

故有

$$
\lim _ {n \rightarrow \infty} \frac {a _ {1} + a _ {2} + \cdots + a _ {n}}{n} = 0
$$

例 4.2 设复数 $z_{1}, z_{2}, \cdots, z_{n}, \cdots$ 全部位于半平面 $\mathrm{Re}(z) \geqslant 0$ 上，且 $\sum_{n=1}^{\infty} z_{n}$ 与 $\sum_{n=1}^{\infty} z_{n}^{2}$ 均收敛，证明 $\sum_{n=1}^{\infty} |z_{n}|^{2}$ 也收敛.

分析 如令 $z_{n} = x_{n} + \mathrm{i}y_{n}$ , 则 $\sum_{n=1}^{\infty} z_{n}$ 收敛 $\Longleftrightarrow$ 实级数 $\sum_{n=1}^{\infty} x_{n}$ 与 $\sum_{n=1}^{\infty} y_{n}$ 收敛, 从而可用数学分析中有关实级数的结论来证此题.

证 令 $z_{n} = x_{n} + \mathrm{i}y_{n}$ ，则

$\sum_{n=1}^{\infty} z_n$ 收敛 $\Longleftrightarrow \sum_{n=1}^{\infty} x_n$ 与 $\sum_{n=1}^{\infty} y_n$ 均收敛

$\sum_{n=1}^{\infty} z_n^2$ 收敛 $\Longleftrightarrow \sum_{n=1}^{\infty} (x_n^2 - y_n^2)$ 与 $\sum_{n=1}^{\infty} x_n y_n$ 均收敛(这里 $z_n^2 = (x_n^2 - y_n^2) + \mathrm{i} 2 x_n y_n$ )

又因 $x_{n} = \operatorname{Re}(z_{n})\geqslant 0$ ，故由正项级数的比较判别法，从 $\sum_{n = 1}^{\infty}x_n$ 收敛可推得 $\sum_{n = 1}^{\infty}x_n^2$ 收敛(因 $n$ 充分大时必有 $x_{n}^{2}\leqslant x_{n}$ )，再由 $\sum_{n = 1}^{\infty}(x_n^2 -y_n^2)$ 的收敛得出 $\sum_{n = 1}^{\infty}y_{n}^{2}$ 也收敛，于是 $\sum_{n = 1}^{\infty}\left|z_n\right|^2$ 也收敛（因 $\left|z_n\right|^2 = x_n^2 +y_n^2)$ 

例4.3 若 $\sum_{n=1}^{\infty} a_n$ 收敛而级数 $\sum_{n=1}^{\infty} |a_n|$ 发散, 则幂级数 $\sum_{n=1}^{\infty} a_n z^n$ 的收敛半径为 1.

分析 由于未给出 $a_{n}$ 的具体式子, 所以不能用检比法或检根法求出其收敛半径, 因此我们只能用 Abel 定理去求之.

证 因 $\sum_{n=1}^{\infty} a_n$ 收敛, 故幂级数 $\sum_{n=1}^{\infty} a_n z^n$ 在 $z = 1$ 处收敛, 从而由 Abel 定理, $\sum_{n=1}^{\infty} a_n z^n$ 在 $|z| < 1$ 内处处绝对收敛, 于是它的收敛半径 $R \geqslant 1$ ; 但如 $R > 1$ , 则幂级数 $\sum_{n=1}^{\infty} a_n z^n$ 在 $|z| < R$ 内处处绝对收敛, 当然在 $z = 1 (< R)$ 处也绝对收敛, 即 $\sum_{n=1}^{\infty} |a_n|$ 收敛, 这与已知矛盾. 因此 $\sum_{n=1}^{\infty} a_n z^n$ 的收敛半径 $R = 1$ .

例4.4 求幂级数 $\sum_{n=0}^{\infty} \frac{z^n}{a^n + \mathrm{i}b^n} (a > 0, b > 0)$ 的收敛半径.

分析 显然此题无法用检比法求出,而只能用检根法求之.

解 因收敛半径 $R = \frac{1}{\lim_{n\to \infty}\sqrt[n]{|a_n|}}$ ，故

$$
R = \lim _ {n \rightarrow \infty} \sqrt [ n ]{| a ^ {n} + \mathrm{i} b ^ {n} |} = \lim _ {n \rightarrow \infty} (a ^ {2 n} + b ^ {2 n}) ^ {\frac {1}{2 n}}
$$

又因

$$
\max \{a, b \} \leqslant (a ^ {2 n} + b ^ {2 n}) ^ {\frac {1}{2 n}} \leqslant 2 ^ {\frac {1}{2 n}} \max \{a, b \} \text {且} \lim _ {n \to \infty} 2 ^ {\frac {1}{2 n}} = 1
$$

故

$$
\lim _ {n \rightarrow \infty} (a ^ {2 n} + b ^ {2 n}) ^ {\frac {1}{2 n}} = \max \{a, b \}
$$

即所求幂级数的收敛半径 $R = \max\{a, b\}$ .

## 例4.5 求下列幂级数的收敛半径

(1) $\sum_{n=1}^{\infty} \frac{z^n}{n^p}$ ( $p$ 为正整数);

(2) $\sum_{n=1}^{\infty} \frac{(n!)^{2}}{n^{n}} z^{n}$ . 

分析 本题中的两小题均可用检比法求得, 当然(1)题也可用检根法求得, 但是(2)题用检根法却很难求出.

解 (1) $a_{n} = \frac{1}{n^{p}}$ ，故

$$
\lambda = \lim _ {n \rightarrow \infty} \left| \frac {a _ {n + 1}}{a _ {n}} \right| = \lim _ {n \rightarrow \infty} \left(\frac {n}{n + 1}\right) ^ {p} = 1
$$

于是 $R = \frac{1}{\lambda} = 1$ 

(2) $a_{n} = \frac{(n!)^{2}}{n^{n}}$ ，故

$$
\begin{array}{r l}\lim _ {n \rightarrow \infty} \left| \frac {a _ {n + 1}}{a _ {n}} \right|&= \lim _ {n \rightarrow \infty} \frac {[ (n + 1) ! ] ^ {2}}{(n + 1) ^ {n + 1}} \cdot \frac {n ^ {n}}{(n !) ^ {2}}\\&= \lim _ {n \rightarrow \infty} \frac {(n + 1) ^ {2} (n !) ^ {2}}{(n + 1) ^ {n} (n + 1)} \cdot \frac {n ^ {n}}{(n !) ^ {2}}\\&= \lim _ {n \rightarrow \infty} \frac {n + 1}{\left(1 + \frac {1}{n}\right) ^ {n}} = + \infty\end{array}
$$

故 $R = 0$ 

例 4.6 将下列各函数展开成 z 的幂级数, 并指出它们的收敛半径.

(1) chz; (2) $e^{\frac{z}{z-1}}$ . 

分析 由于 $\mathrm{ch}z = \frac{\mathrm{e}^z + \mathrm{e}^{-z}}{2}$ , 所以可由 $\mathbf{e}^z$ 的 Taylor 展开式求出 $\mathrm{ch}z$ 的 Taylor 展开式; $\mathrm{e}^{z - 1}$ 可由 $\mathbf{e}^z$ 和 $\frac{1}{1 - z}$ 的 Taylor 展开式来求其 Taylor 展开式.

解 (1) 因 $\operatorname{ch} z = \frac{\mathrm{e}^z + \mathrm{e}^{-z}}{2}$ , 故

$$
\begin{array}{r l} \operatorname{ch} z & = \frac {1}{2} \left[ \left(1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots\right) + \left(1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {3}}{3 !} + \dots\right) \right] \\ & = 1 + \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} + \dots + \frac {z ^ {2 n}}{(2 n) !} + \dots \end{array}
$$

且 $R = +\infty$ 

$$
\begin{array}{r l} (2) \text {因} \frac {z}{z - 1} & = - \frac {z}{1 - z} = - (z + z ^ {2} + z ^ {3} + \dots) = - z \sum_ {n = 0} ^ {\infty} z ^ {n} \\ & = - \sum_ {n = 0} ^ {\infty} z ^ {n + 1}, \quad | z | <   1 \end{array}
$$

故

$$
\begin{array}{r l} \mathrm{e} ^ {\frac {z}{z - 1}} & = \mathrm{e} ^ {- (z + z ^ {2} + z ^ {3} + \dots)} \\ & = 1 - (z + z ^ {2} + z ^ {3} + \dots) + \frac {1}{2 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {2} \\ & - \frac {1}{3 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {3} + \dots \\ & = 1 - z - \frac {1}{2} z ^ {2} - \frac {1}{6} z ^ {3} + \dots , \quad | z | <   1 \end{array}
$$

且 R=1.

例4.7 Fibonacci数列 $\{a_{n}\}$ 定义为

$$
a _ {0} = 0, a _ {1} = 1, a _ {n} = a _ {n - 1} + a _ {n - 2} \quad (n = 2, 3, \dots),
$$

证明 $a_{n}$ 是一有理函数的Taylor系数，并确定 $a_{n}$ 的表达式.

分析 设 $a_{n}$ 为 $f(z)$ 的Taylor系数, 即 $f(z) = \sum_{n=0}^{\infty} a_{n} z^{n}$ , 由 $a_{n} = a_{n-1} + a_{n-2}$ 可确定 $f(z)$ 满足的关系式, 进而求出 $f(z)$ . 再将 $f(z)$ 展开成Taylor级数, 则其系数就是 $a_{n}$ 的表达式.

证 显然数列 $|a_{n}|$ 单调上升且 $a_{n}\leqslant2a_{n-1}(n\geqslant2)$ ，故

$$
0 <   a _ {n} \leqslant 2 a _ {n - 1} \leqslant 4 a _ {n - 2} \leqslant \dots \leqslant 2 ^ {n - 1} a _ {1} = 2 ^ {n - 1} (n \geqslant 2)
$$

从而 $\sqrt[n]{\left|a_{n}\right|}\leqslant2\quad(n>2)$ ，于是以 $a_{n}$ 为系数的幂级数 $\sum_{n=0}^{\infty}a_{n}z^{n}$ 的收敛半径 $R\geqslant\frac{1}{2}$ .
设

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}, \quad | z | <   R
$$

由 $a_{n}=a_{n-1}+a_{n-2}(n=2,3,\cdots)$ 得

$$
\sum_ {n = 2} ^ {\infty} a _ {n} z ^ {n} = \sum_ {n = 2} ^ {\infty} a _ {n - 1} z ^ {n} + \sum_ {n = 2} ^ {\infty} a _ {n - 2} z ^ {n}
$$

又

$$
\sum_ {n = 2} ^ {\infty} a _ {n} z ^ {n} = \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} - (a _ {0} + a _ {1} z) = f (z) - z
$$

$$
\sum_ {n = 2} ^ {\infty} a _ {n - 1} z ^ {n} = z \sum_ {n = 2} ^ {\infty} a _ {n - 1} z ^ {n - 1} = z \sum_ {n = 1} ^ {\infty} a _ {n} z ^ {n} = z \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} = z f (z)
$$

$$
\sum_ {n = 2} ^ {\infty} a _ {n - 2} z ^ {n} = z ^ {2} \sum_ {n = 2} ^ {\infty} a _ {n - 2} z ^ {n - 2} = z ^ {2} \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} = z ^ {2} f (z)
$$

故得 $f(z) - z = zf(z) + z^2 f(z)$ ，即 $f(z) = \frac{z}{1 - z - z^2}$ 为一个有理函数，即 $a_n$ 是一有理函数 $f(z) = \frac{z}{1 - z - z^2}$ 的Taylor系数. 又因

$$
\begin{array}{r l} f (z) & = \frac {z}{\left[ 1 - \frac {(1 + \sqrt {5}) z}{2} \right] \left[ 1 - \frac {(1 - \sqrt {5}) z}{2} \right]} \\ & = \frac {1}{\sqrt {5}} \left[ \frac {1}{1 - \frac {(1 + \sqrt {5}) z}{2}} - \frac {1}{1 - \frac {(1 - \sqrt {5}) z}{2}} \right] \\ & = \frac {1}{\sqrt {5}} \sum_ {n = 0} ^ {\infty} \left[ \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n} - \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n} \right] z ^ {n}, \end{array}
$$

收敛半径为 $f(z)$ 的奇点距原点的最短距离，即 $R = \frac{\sqrt{5} - 1}{2}$ ，而且有

$$
a _ {n} = \frac {1}{\sqrt {5}} \left[ \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n} - \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n} \right] (n = 0, 1, 2, \dots)
$$

例4.8 设解析函数 $f(z)$ 在 $|z| < R$ 内的Taylor展开式为

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}
$$

且

$$
S _ {n} (z) = \sum_ {k = 0} ^ {n} a _ {k} z ^ {k}
$$

试证

$$
S _ {n} (z) = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = r} f (\zeta) \frac {\zeta^ {n + 1} - z ^ {n + 1}}{\zeta - z} \frac {\mathrm{d} \zeta}{\zeta^ {n + 1}} (| z | <   r <   R)
$$

分析 用 Taylor 系数公式, 将 $a_{k} = \frac{1}{2\pi\mathrm{i}} \oint_{|\zeta| = r} \frac{f(\zeta)}{\zeta^{k+1}} \mathrm{d}\zeta$ ( $k = 0,1,2,\cdots$ ) 代入 $S_{n}(z) = \sum_{k=0}^{n} a_{k} z^{k}$ 即可.

证 因

$$
\frac {1}{\zeta^ {n}} \frac {\zeta^ {n + 1} - z ^ {n + 1}}{\zeta - z} = \sum_ {k = 0} ^ {n} \left(\frac {z}{\zeta}\right) ^ {k}
$$

故

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = r} f (\zeta) & \frac {\zeta^ {n + 1} - z ^ {n + 1}}{\zeta - z} \frac {\mathrm{d} \zeta}{\zeta^ {n + 1}} = \frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = r} \frac {f (\zeta)}{\zeta} \sum_ {k = 0} ^ {n} \left(\frac {z}{\zeta}\right) ^ {k} \mathrm{d} \zeta \\ & = \sum_ {k = 0} ^ {n} \left(\frac {1}{2 \pi \mathrm{i}} \oint_ {| \zeta | = r} \frac {f (\zeta)}{\zeta^ {k + 1}} \mathrm{d} \zeta\right) z ^ {k} \\ & = \sum_ {k = 0} ^ {n} a _ {k} z ^ {k} = S _ {n} (z) \end{array}
$$

例4.9 求函数 $f(z) = z^4\mathrm{e}^{\frac{1}{z}}$ 在 $0 < |z| < +\infty$ 内的Laureat展开式.

解 因 $e^{z}=1+z+\frac{z^{2}}{2!}+\cdots+\frac{z^{n}}{n!}+\cdots,\left|z\right|<+\infty$ , 故

$$
\mathrm{e} ^ {\frac {1}{z}} = 1 + \frac {1}{z} + \frac {1}{2 !} \frac {1}{z ^ {2}} + \dots + \frac {1}{n !} \frac {1}{z ^ {n}} + \dots , 0 <   | z | <   + \infty
$$

于是

$$
\begin{array}{r l} f (z) & = z ^ {4} \mathrm{e} ^ {\frac {1}{z}} = z ^ {4} + z ^ {3} + \frac {z ^ {2}}{2 !} + \frac {z}{3 !} + \frac {1}{4 !} + \frac {1}{5 !} \frac {1}{z} + \frac {1}{6 !} \frac {1}{z ^ {2}} \\ & + \dots + \frac {1}{(n + 4) !} \cdot \frac {1}{z ^ {n}} + \dots , 0 <   | z | <   + \infty \end{array}
$$

例4.10 将函数 $f(z) = \frac{\ln(2 - z)}{z^2(z - 1)}$ 在 $0 < |z - 1| < 1$ 内展开成Laurent级数.

分析 显然本题应用公式 $\frac{1}{1 + z} = \sum_{n=0}^{\infty} (-1)^n z^n$ 及公式 $\ln(1 - z) = -\sum_{n=0}^{\infty} \frac{1}{n+1} z^{n+1}$ 求解.

解 因 $\frac{1}{z} = \frac{1}{1 + (z - 1)} = \sum_{n=0}^{\infty} (-1)^n (z - 1)^n, |n - 1| < 1$ ，得 $\frac{1}{z^2} = -\left(\frac{1}{z}\right)' = -\sum_{n=0}^{\infty} (-1)^n \cdot n(z - 1)^{n-1}$ $= \sum_{n=0}^{\infty} (-1)^n (n + 1)(z - 1)^n, |z - 1| < 1$ $\ln(2 - z) = \ln[1 - (z - 1)]$ $= -\sum_{n=0}^{\infty} \frac{1}{n + 1}(z - 1)^{n+1}, |z - 1| < 1$ 

故当 $0 < |z - 1| < 1$ 时，有

$$
\begin{array}{r l} \frac {\ln (2 - z)}{z ^ {2} (z - 1)} & = \frac {1}{(z - 1)} \cdot \frac {1}{z ^ {2}} \cdot \ln (2 - z) \\ & = \frac {1}{z - 1} \left(\sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (n + 1) (z - 1) ^ {n}\right) \cdot \left(\sum_ {n = 0} ^ {\infty} \frac {- 1}{n + 1} (z - 1) ^ {n + 1}\right) \\ & = - \left(\sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (n + 1) (z - 1) ^ {n}\right) \cdot \left(\sum_ {n = 0} ^ {\infty} \frac {1}{n + 1} (z - 1) ^ {n}\right) \\ & = - \sum_ {n = 0} ^ {\infty} \left[ \sum_ {k = 0} ^ {n} \frac {(- 1) ^ {k} (k + 1)}{n - k + 1} \right] (z - 1) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} \left[ \sum_ {k = 0} ^ {n} (- 1) ^ {k + 1} \frac {k + 1}{n - k + 1} \right] (z - 1) ^ {n}, 0 <   | z - 1 | <   1 \end{array}
$$

例4.11 试证在 $f(z) = \cos \left(z + \frac{1}{z}\right)$ 以 $z$ 的各幂表出的Laurent展开式中的各系数为

$$
a _ {n} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) \cos n \theta d \theta \quad (n = 0, \pm 1, \pm 2, \dots)
$$

分析 在 Laurent 系数公式 $a_{n} = \frac{1}{2\pi\mathrm{i}}\oint_{C}\frac{f(z)}{z^{n+1}}\mathrm{d}z$ 中, 取 $C$ 为 $|z| = 1$ , 在此圆周上设 $z = \mathrm{e}^{\mathrm{i}\theta}$ , 再证明 $a_{n}$ 的积分表达式中的虚部为零即可.

证 令 $z = \mathrm{e}^{\mathrm{i}\theta}, 0 \leqslant \theta \leqslant 2\pi$ ，则 $\mathrm{d}z = \mathrm{i}\mathrm{e}^{\mathrm{i}\theta}\mathrm{d}\theta$ ，由 Laurent 系数公式及复积分计算公式得

$$
\begin{array}{l} a _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = 1} \frac {\cos \left(z + \frac {1}{z}\right)}{z ^ {n + 1}} \mathrm{d} z \\ = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {\cos \left(\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}\right)}{\left(\mathrm{e} ^ {\mathrm{i} \theta}\right) ^ {n + 1}} \mathrm{ie} ^ {\mathrm{i} \theta} \mathrm{d} \theta = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {\cos (2 \cos \theta)}{\mathrm{e} ^ {\mathrm{i} n \theta}} \mathrm{id} \theta \\ = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) [ \cos n \theta - \mathrm{i} \sin n \theta ] \mathrm{d} \theta \\ = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) \cos n \theta \mathrm{d} \theta - \frac {\mathrm{i}}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) \sin n \theta \mathrm{d} \theta \end{array}
$$

由于

$$
\begin{array}{c} \cos [ 2 \cos (\theta + 2 \pi) ] = \cos (2 \cos \theta); \\ \sin n (\theta + 2 \pi) = \sin (n \theta + 2 n \pi) = \sin n \theta , \end{array}
$$

令

$$
\varphi (\theta) = \cos (2 \cos \theta) \sin n \theta ,
$$

则 $\varphi (\theta +2\pi) = \varphi (\theta)$ ；又

$$
\begin{array}{r l} \varphi (- \theta) & = \cos [ 2 \cos (- \theta) ] \sin n (- \theta) = \cos (2 \cos \theta) (- \sin n \theta) \\ & = - \cos (2 \cos \theta) \sin n \theta = - \varphi (\theta), \end{array}
$$

故 $\varphi (\theta)$ 为奇函数且为周期为 $2\pi$ 的周期函数，于是

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) \sin n \theta \mathrm{d} \theta & = \int_ {0} ^ {2 \pi} \varphi (\theta) \mathrm{d} \theta \\ & = \int_ {- \pi} ^ {\pi} \varphi (\theta) \mathrm{d} \theta = 0 \end{array}
$$

从而

$$
a _ {n} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \cos (2 \cos \theta) \cos n \theta d \theta \quad (n = 0, \pm 1, \pm 2, \dots)
$$

## 三、测试题

1. 单项选择题.

(1) 若 $\sum_{n=0}^{\infty} a_n (z - 1)^n$ 在 $z = 3$ 发散, 则它必在 ( ). A. $z = -1$ 收敛; B. $z = -\frac{3}{2}$ 发散;

C. $z = 2$ 收敛； D.以上全不正确.

(2) 下列级数中, 绝对收敛的级数是( ).  
A. $\sum_{n=1}^{\infty} \frac{1}{n} \left(1 + \frac{\mathrm{i}}{n}\right)$ ; B. $\sum_{n=2}^{\infty} \frac{\mathrm{i}^{n}}{\ln n}$ ; C. $\sum_{n=1}^{\infty} \left[\frac{(-1)^{n}}{n} + \frac{\mathrm{i}}{2^{n}}\right]$ ; D. $\sum_{n=1}^{\infty} \frac{(8\mathrm{i})^{n}}{n!}$ .

(3) Laurent 级数 $\sum_{n=-\infty}^{+\infty}2^{-|n|}(z-3)^{n}$ 的收敛域为().  
A. $|z-3|<2;$ B. $2 < |z - 3| < +\infty;$ C. $\frac{1}{2}<|z-3|<2;$ D. $\frac{1}{2}<|z-3|<+\infty.$ 

(4) 幂级数 $\sum_{n=0}^{\infty}(1+\sqrt{3}\mathrm{i})^{n}z^{2n}$ 的收敛半径是( ).  
A. 2; B. $\frac{1}{2}$ ;  
C. $\sqrt{2}$ ; D. $\frac{1}{\sqrt{2}}$ .

(5) 设 $f(z)$ 在圆环域 $D: R_{1} < |z - z_{0}| < R_{2}$ 内解析，它在 D 内的 Laurent 展开式为 $f(z) = \sum_{n=-\infty}^{\infty} a_{n}(z - z_{0})^{n}$ ，C 为 D 内围绕 $z_{0}$ 的任一条正向简单光滑闭曲线，则 $\oint_{C} \frac{f(z)}{(z - z_{0})^{3}} dz = (\quad)$ .
A. $2\pi ia_{-1};$ B. $2\pi ia_{1};$ C. $2\pi ia_{2};$ D. $2\pi i \frac{f''(z_0)}{2!}$ .

(6) 幂级数 $\sum_{n=0}^{\infty}\frac{n!}{n^{n}}z^{n}$ 的收敛半径 $R=(\quad)$ .
A. 2; B. $\frac{1}{2}$ ;
C. $\frac{1}{e}$ ; D. e.

(7) Laurent 级数 $\sum_{n=1}^{\infty}\frac{2^{n}}{(z-3)^{n}}+\sum_{n=0}^{\infty}(-1)^{n}\left(1-\frac{z}{3}\right)^{n}$ 的收敛圆环域是
( ). A. $\frac{1}{3}<|z-z_{0}|<\frac{1}{2};$ B. $0<|z-z_{0}|<2;$ C. $2<|z-z_{0}|<3;$ D. $0<|z-z_{0}|<3.$ 

(8) Laurent 级数 $\sum_{n=-\infty}^{+\infty} z^{n}$ 的收敛域是(). A. $0 < |z| < 1$ ; B. $\varnothing(\text{空集})$ ;

C. $\frac{1}{2} < |z| < 1$ ; D. $\frac{1}{3} < |z| < \frac{1}{2}$ . 

(9) 设幂级数 $\sum_{n=0}^{\infty} a_n z^n$ 的收敛半径 $R > 0$ , 则它（ ）.
A. 在 $|z| \leqslant R$ 上收敛; B. 在 $|z| \leqslant \frac{R}{2}$ 上一致收敛;
C. 在 $|z| < R$ 内一致收敛; D. 在 $|z| \leqslant R$ 上绝对收敛.

(10) 设幂级数 $\sum_{n=0}^{\infty}a_{n}(z-1)^{n}$ 在点 z=3 收敛而在 $z=1+2i$ 发散，则它的收敛半径 $R=(\quad)$ .
A. 2; B. $+\infty$ ; C. 3; D. 0.

(11) 级数 $\sum_{n=1}^{\infty}e^{in}$ ().
A. 收敛; B. 发散;
C. 绝对收敛; D. 条件收敛.

(12) 设幂级数 $\sum_{n=0}^{\infty}a_{n}z^{n}=e^{1-z}$ ，则它的收敛半径为（）.
A. 2;
B. $\frac{1}{2}$ ;
C. 1;
D. $+\infty$ .

2. 填空题.

(1) 幂级数 $\sum_{n=0}^{\infty}(1 + i)^{n}z^{n}$ 在 ____ 绝对收敛, 在 ____ 发散.

(2) 幂级数 $\sum_{n=1}^{\infty} e^{i\frac{\pi}{n}} z^n$ 在 ____ 绝对收敛, 在 ____ 发散.

(3) 设 $\frac{\mathrm{e}^{\frac{z}{z - 3}}\cos z}{(z - 1)(z - \mathrm{i})\ln(2 - z)} = \sum_{n=0}^{\infty} a_n z^n$ ，则收敛半径 $R =$ ____，故幂级数 $\sum_{n=0}^{\infty} a_n z^n$ 在 ____ 绝对收敛，在 ____ 一致收敛.

(4) 设幂级数 $\sum_{n=0}^{\infty} a_n (z - 2)^n$ 在 $z = 4$ 收敛而在 $z = 2 + 2\mathrm{i}$ 发散，则其收敛半径 $R = \underline{\hspace{2cm}}$ ，该幂级数在 $\underline{\hspace{2cm}}$ 绝对收敛，在 $\underline{\hspace{2cm}}$ 一致收敛.

(5) Laurent 级数 $\sum_{n=1}^{\infty} \frac{1}{(z-2)^n} + \sum_{n=0}^{\infty} (-1)^n \left(1 - \frac{z}{2}\right)^n$ 的收敛圆环为 ____, 和函数为 ____.

3. 计算及证明题.

(1) 判别下列级数的敛散性：

(i) $\sum_{n=0}^{\infty} \frac{(6+5\mathrm{i})^n}{8^n}$ ; (ii) $\sum_{n=0}^{\infty} \frac{\mathrm{ch}n}{2^n}$ . 

(2) 求下列幂级数的收敛半径：

(i) $\sum_{n=1}^{\infty} \operatorname{ch}\left(\frac{\mathrm{i}}{n}\right)(z - 1)^n$ ; (ii) $\sum_{n=1}^{\infty} \left(\frac{z}{\ln i n}\right)^n$ . 

(3) 求幂级数 $\sum_{n=1}^{\infty} (-1)^{n} \left(1 + \sin \frac{1}{n}\right)^{-n^{2}} z^{n}$ 的收敛半径.

(4) 若已知幂级数 $\sum_{n=0}^{\infty} a_n z^n$ 的收敛半径为 $R (0 < R < +\infty)$ , 试证幂级数 $\sum_{n=0}^{\infty} (1 + z_0^n) a_n z^n$ 的收敛半径为 (这里 $z_0 \neq 0$ )

$$
r = \min \left(R, \frac {R}{| z _ {0} |}\right)
$$

(5) 若 $f(z)=\sum_{n=0}^{\infty}a_{n}z^{n}$ 在 $|z|<1$ 内解析，且 $\mathrm{Re}[f(z)]>0$ ，试证 $\left|a_{n}\right|\leqslant2\mathrm{Re}\left\{a_{0}\right\}(n=1,2,\cdots)$ .

(6) 问函数 $\operatorname{tg}\left(\frac{1}{z}\right)$ 能否在 $0 < |z| < R$ 内展为 Laurent 级数？说明理由.

(7) 将 $f(z) = \frac{z}{\sin z}$ 在圆环 $D: 0 < |z| < \pi$ 内展开成 Laurent 级数.

(8) 设 $t$ 为实数, 证明当 $0 < |z| < +\infty$ 时

$$
\mathrm{e} ^ {\frac {1}{2} t \left(z - \frac {1}{z}\right)} = \sum_ {n = - \infty} ^ {+ \infty} J _ {n} (t) z ^ {n}
$$

其中 $J_{n}(t)$ 由下式确定

$$
J _ {n} (t) = (- 1) ^ {n} J _ {- n} (t) = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) d \theta \quad (n = 0, 1, 2, \dots)
$$

## 四、测试题解答

1. 单项选择题.

(1) B. 因级数在 $z = 3$ 发散, 故收敛半径 $R \leqslant |3 - 1| = 2$ , 又因 $\left| -\frac{3}{2} - 1 \right| = 2.5 > R$ 即 $z = -\frac{3}{2}$ 在收敛圆的外部, 于是在 $z = -\frac{3}{2}$ 处发散.

(2) D. 因级数 $\sum_{n=1}^{\infty}\left|\frac{(8\mathrm{i})^{n}}{n!}\right| = \sum_{n=1}^{\infty}\frac{8^{n}}{n!}$ 收敛(可用检比法验之).

(3) C. 原级数可写成

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{2 ^ {n}} \frac {1}{(z - 3) ^ {n}} + \sum_ {n = 0} ^ {\infty} \frac {(z - 3) ^ {n}}{2 ^ {n}}
$$

$$
R _ {1} = \lim _ {n \rightarrow \infty} \sqrt [ n ]{\frac {1}{2 ^ {n}}} = \frac {1}{2}, R _ {2} = 1 / \lim _ {n \rightarrow \infty} \sqrt [ n ]{\frac {1}{2 ^ {n}}} = 2
$$

故应选C.

(4) D. 令 $z^2 = \zeta$ ，则原级数 $= \sum_{n=0}^{\infty} (1 + \sqrt{3}i)^n \zeta^n$ ，此级数的收敛半径为

$$
1 / \lim _ {n \rightarrow \infty} \sqrt [ n ]{\left| (1 + \sqrt {3} i) ^ {n} \right|} = \frac {1}{2}
$$

即其收敛圆为 $|\zeta| < \frac{1}{2}$ , 从而原级数的收敛圆为 $|z| < \sqrt{\frac{1}{2}}$ , 于是原级数的收敛半径为 $R = \frac{\sqrt{2}}{2}$ .

(5) C. 由 Laurent 系数公式 $a_2 = \frac{1}{2\pi\mathrm{i}} \oint_{C} \frac{f(z)}{(z - z_0)^3} \mathrm{d}z$ 即知, $\oint_{C} \frac{f(z)}{(z - z_0)^3} \mathrm{d}z = 2\pi\mathrm{i} a_2$ .

(6) D. 因

$$
\begin{array}{r l}R&= 1 \Big / \lim _ {n \rightarrow \infty} \left| \frac {a _ {n + 1}}{a _ {n}} \right| = \lim _ {n \rightarrow \infty} \left| \frac {a _ {n}}{a _ {n + 1}} \right| = \lim _ {n \rightarrow \infty} \frac {\frac {n !}{n ^ {n}}}{\frac {(n + 1) !}{(n + 1) ^ {n + 1}}}\\&= \lim _ {n \rightarrow \infty} \left(1 + \frac {1}{n}\right) ^ {n} = e\end{array}
$$

(7) C. 原级数 $= \sum_{n=1}^{\infty} \frac{2^n}{(z - 3)^n} + \sum_{n=0}^{\infty} \frac{1}{3^n}(z - 3)^n$ ，而

$$
R _ {1} = \lim _ {n \rightarrow \infty} \sqrt [ n ]{2 ^ {n}} = 2; \quad R _ {2} = 1 / \lim _ {n \rightarrow \infty} \sqrt [ n ]{\frac {1}{3 ^ {n}}} = 3
$$

故其收敛圆环为 $2 < |z - 3| < 3$ .

(8) B. 原级数 $= \sum_{n=1}^{\infty} \frac{1}{z^n} + \sum_{n=0}^{\infty} z^n$ ，其中前一个级数的收敛域为 $|z| > 1$ 而后一级数的收敛域为 $|z| < 1$ ，故原级数的收敛域为空集 $\varnothing$ .

(9) B. 由于幂级数在其收敛圆内内闭一致收敛, 而 $|z| \leqslant \frac{R}{2}$ 含于 $|z| < R$ 内, 故应选 B.

(10) A. 因 $\sum_{n=0}^{\infty} a_n (z - 1)^n$ 在 $z = 3$ 收敛, 故由 Abel 定理其收敛半径 $R \geqslant 2$ , 又因级数在 $z = 1 + 2i$ 发散, 故由 Abel 定理其收敛半径 $R \leqslant |(1 + 2i) - 1| = 2$ , 于是 $R = 2$ .

(11) B. 由于该级数的通项 $a_{n} = \mathrm{e}^{\mathrm{i}n} \rightarrow 0$ ，故发散。

(12) C. 因幂级数的收敛半径是其和函数的所有奇点到原点的最短距离, 故其收敛半径 $R = |1 - 0| = 1$ .

2. 填空题.

(1) $|z| < \frac{\sqrt{2}}{2}; |z| > \frac{\sqrt{2}}{2}$ . 因为其收敛半径

$$
R = \lim _ {n \rightarrow \infty} \left| \frac {a _ {n}}{a _ {n + 1}} \right| = \lim _ {n \rightarrow \infty} \left| \frac {(1 + i) ^ {n}}{(1 + i) ^ {n + 1}} \right| = \frac {\sqrt {2}}{2}
$$

(2) $|z| < 1; |z| > 1$ . 因其收敛半径 $R = \lim_{n \to \infty} \frac{1}{\sqrt[n]{|a_n|}} = \lim_{n \to \infty} \frac{1}{\sqrt[n]{|e^{i\frac{\pi}{n}}|}} = 1$ .

(3) 1; $|z| < 1$ ; $|z| \leqslant r$ (对任何满足 $0 < r < 1$ 的 $r$ ). 因本幂级数的收敛半径 $R$ 等于其和函数的所有奇点到原点的最短距离, 而和函数的奇点为 $z = 1, i, 2, 3$ , 故它们到原点的最短距离是 $|1 - 0| = |i - 0| = 1$ , 于是此幂级数的收敛半径为 $R = 1$ .

(4) 2; $|z - 2| < 2$ ; $|z - 2| < r$ (对任何满足 $0 < r < 2$ 的 $r$ ). 因本幂级数在 $z = 4$ 收敛, 故由Abel定理, 其收敛半径 $R \geqslant |4 - 2| = 2$ , 又因它在 $z = 2 + 2i$ 发散, 故由Abel定理, $R \leqslant |(2 + 2i) - 2| = 2$ , 从而 $R = 2$ .

(5) $1 < |z - 2| < 2; \frac{z - 2}{(z - 3)(4 - z)}$ . 原式 $= \sum_{n=1}^{\infty} \frac{1}{(z - 2)^n} + \sum_{n=0}^{\infty} \frac{(z - 2)^n}{2^n}$ . $R_1 = \lim_{n \to \infty} \sqrt[n]{1} = 1; R_2 = 1 / \lim_{n \to \infty} \sqrt[n]{\frac{1}{2^n}} = 2$ ，故收敛圆环为 $1 < |z - 2| < 2$ . 另外，

$$
\begin{array}{r l} \text {原式} & = \sum_ {n = 1} ^ {\infty} \frac {1}{(z - 2) ^ {n}} + \sum_ {n = 0} ^ {\infty} \left(\frac {z - 2}{2}\right) ^ {n} = \frac {\frac {1}{z - 2}}{1 - \frac {1}{z - 2}} + \frac {1}{1 - \frac {z - 2}{2}} \\ & = \frac {1}{z - 3} + \frac {2}{4 - z} = \frac {z - 2}{(z - 3) (4 - z)}, 1 <   | z - 2 | <   2 \end{array}
$$

3. 计算及证明题.

(1) 解 (i) $\sum_{n=0}^{\infty} \frac{(6+5\mathrm{i})^n}{8^n}$ , 因 $\left|\frac{6+5\mathrm{i}}{8}\right| = \frac{\sqrt{61}}{8} < 1$ , 故它绝对收敛. 从而也收敛;

(ii) $\sum_{n=0}^{\infty} \frac{\mathrm{ch} n}{2^n}$ , 因

$$
\left| \frac {\operatorname{ch} n}{2 ^ {n}} \right| = \frac {\mathrm{e} ^ {n} + \mathrm{e} ^ {- n}}{2 ^ {n + 1}} = \frac {1}{2} \left(\left(\frac {\mathrm{e}}{2}\right) ^ {n} + \left(\frac {1}{2 \mathrm{e}}\right) ^ {n}\right) > \frac {1}{2} \left(\frac {\mathrm{e}}{2}\right) ^ {n} > \frac {1}{2}
$$

故 $\frac{\mathrm{ch}n}{2^n}\neq 0$ ，故 $\sum_{n = 0}^{\infty}\frac{\mathrm{ch}n}{2^n}$ 发散.

(2) 解 (i) $\sum_{n=1}^{\infty} \mathrm{ch}\left(\frac{\mathrm{i}}{n}\right)(z-1)^n$ . 因

$$
a _ {n} = \operatorname{ch} \left(\frac {\mathrm{i}}{n}\right) = \frac {\mathrm{e} ^ {\frac {\mathrm{i}}{n}} + \mathrm{e} ^ {- \frac {\mathrm{i}}{n}}}{2}
$$

$$
\begin{array}{l} = \frac {\cos \frac {1}{n} + \mathrm{i} \sin \frac {1}{n} + \cos \left(- \frac {1}{n}\right) + \mathrm{i} \sin \left(- \frac {1}{n}\right)}{2} \\ = \cos \frac {1}{n} \end{array}
$$

故

$$
R = \lim _ {n \rightarrow \infty} \left| \frac {a _ {n}}{a _ {n + 1}} \right| = \lim _ {n \rightarrow \infty} \left| \frac {\cos \frac {1}{n}}{\cos \frac {1}{n + 1}} \right| = \frac {1}{1} = 1
$$

(ii) $\sum_{n=1}^{\infty}\left(\frac{z}{\ln i n}\right)^{n}$ . 因

$$
\mathrm{Ln} \mathrm{i} n = \ln | \mathrm{i} n | + \mathrm{i} \arg (\mathrm{i} n) = \ln n + \frac {\pi}{2} \mathrm{i}
$$

故

$$
\left| a _ {n} \right| = \frac {1}{\left| \ln i n \right| ^ {n}} = \left(\frac {1}{\ln^ {2} n + \frac {\pi^ {2}}{4}}\right) ^ {\frac {n}{2}}
$$

从而

$$
R = 1 / \lim _ {n \rightarrow \infty} \sqrt [ n ]{| a _ {n} |} = \lim _ {n \rightarrow \infty} \sqrt [ n ]{\left(\ln^ {2} n + \frac {\pi^ {2}}{4}\right) ^ {\frac {n}{2}}} = + \infty
$$

(3) 解 因

$$
\begin{array}{l}\lim _ {n \rightarrow \infty} \sqrt [ n ]{\left| (- i) ^ {n} \left(1 + \sin \frac {1}{n}\right) ^ {- n ^ {2}} \right.}\\= \lim _ {n \rightarrow \infty} \left(1 + \sin \frac {1}{n}\right) ^ {- n} = \lim _ {n \rightarrow \infty} \left[\left(1 + \sin \frac {1}{n}\right) ^ {\frac {1}{\sin \frac {1}{n}}} \right] ^ {- \frac {\sin \frac {1}{n}}{n}} = e ^ {- 1}\end{array}
$$

(4) 证 幂级数 $\sum_{n=0}^{\infty}(1 + z_0^n)a_nz^n = \sum_{n=0}^{\infty}a_nz^n + \sum_{n=0}^{\infty}z_0^n a_nz^n$ ，又 $\sum_{n=1}^{\infty}a_nz^n$ 的收敛半径为 $R$ ，而

$$
\sum_ {n = 0} ^ {\infty} z _ {0} ^ {n} a _ {n} z ^ {n} = \sum_ {n = 0} ^ {\infty} a _ {n} (z _ {0} z) ^ {n}
$$

当 $|z_0z| < R$ 时绝对收敛而当 $|z_0z| > R$ 时发散即它在 $|z| < \frac{R}{|z_0|}$ 时绝对收敛而在 $|z| > \frac{R}{|z_0|}$ 时发散，故 $\sum_{n=0}^{\infty} z_0^n a_n z^n$ 的收敛半径为 $\frac{R}{|z_0|}$ ，于是原级数的收敛半径 $r$ 为 $r = \min\left(R, \frac{R}{|z_0|}\right)$ .

(5) 证 由 Taylor 系数公式与复积分计算公式，

$$
\begin{array}{r l} a _ {n} & = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = r} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z \quad (\text {这里} 0 <   r <   1) \\ & = \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} f (r \mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{e} ^ {- \mathrm{i} n \theta} \mathrm{d} \theta \\ & = \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} \{\operatorname{Re} [ f (r \mathrm{e} ^ {\mathrm{i} \theta}) ] + \mathrm{i} \operatorname{Im} [ f (r \mathrm{e} ^ {\mathrm{i} \theta}) ] \} \mathrm{e} ^ {- \mathrm{i} n \theta} \mathrm{d} \theta \end{array}\tag{*}
$$

又由 Cauchy-Gourssat 定理及复积分计算公式，

$$
\begin{array}{r l} 0 & = \frac {1}{2 \pi \mathrm{i} r ^ {2 n}} \oint_ {| z | = r} z ^ {n - 1} f (z) \mathrm{d} z \\ & = \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} f (r e ^ {\mathrm{i} \theta}) e ^ {\mathrm{i} n \theta} \mathrm{d} \theta \\ & = \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} \left\{\operatorname{Re} [ f (r e ^ {\mathrm{i} \theta}) ] + \mathrm{iIm} [ f (r e ^ {\mathrm{i} \theta}) ] \right\} e ^ {\mathrm{i} n \theta} \mathrm{d} \theta \end{array}
$$

两边取共轭得

$$
0 = \frac {1}{2 \pi r ^ {n}} \int_ {0} ^ {2 \pi} \left\{\operatorname{Re} [ f (r e ^ {i \theta}) ] - i \operatorname{Im} [ f (r e ^ {i \theta}) ] \right\} e ^ {- i n \theta} d \theta\tag{* *}
$$

$(*)$ 式 $+(* *)$ 式得

$$
a _ {n} = \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} \mathrm{Re} [ f (r e ^ {i \theta}) ] e ^ {- i n \theta} d \theta \quad (n = 1, 2, \dots ; 0 <   r <   1)
$$

又因 $\operatorname{Re}[f(re^{\mathrm{i}\theta})] > 0$ ，故有

$$
\left| a _ {n} \right| \leqslant \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} \left| \operatorname{Re} [ f (r e ^ {i \theta}) ] e ^ {- i n \theta} \right| d \theta = \frac {1}{\pi r ^ {n}} \int_ {0} ^ {2 \pi} \operatorname{Re} [ f (r e ^ {i \theta}) ] d \theta
$$

而

$$
a _ {0} = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = r} \frac {f (z)}{z} \mathrm{d} z = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} f (r \mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{d} \theta
$$

故

$$
\operatorname{Re} \left\{a _ {0} \right\} = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \operatorname{Re} [ f (r e ^ {i \theta}) ] d \theta
$$

从而

$$
\left| a _ {n} \right| \leqslant \frac {2}{r ^ {n}} \mathrm{Re} \left| a _ {0} \right| (n = 1, 2, \dots)
$$

令 $r \to 1$ 得 $|a_n| \leqslant 2\mathrm{Re}|a_0|$ .

(6) 解 因 $\operatorname{tg} \frac{1}{z} = \frac{\sin \frac{1}{z}}{\cos \frac{1}{z}}$ 有无穷多个奇点 $z = 0$ 及 $z_{k} = \frac{1}{\left(k + \frac{1}{2}\right)\pi}$ ( $k = 0, \pm 1, \pm 2, \dots$ ), 由于 $k \to \infty$ 时 $z_{k} \to 0$ , 即在 $z = 0$ 的任何一个去心邻域内总能找到函数 $\operatorname{tg} \frac{1}{z}$ 的奇点, 故不存在一个去心邻域 $0 < |z| < R$ , 使 $\operatorname{tg} \frac{1}{z}$ 在圆环域 $0 < |z| < R$ 内解析. 所以不可能在 $0 < |z| < R$ 内将 $\operatorname{tg} \frac{1}{z}$ 展开成为 Laurent 级数.

(7) 解 令 $f(z) = \frac{z}{\sin z}$ ，因 $\lim_{z \to 0} \frac{z}{\sin z} = 1$ ，所以补充定义 $f(0) = 1$ ，知

$$
\lim _ {z \rightarrow 0} \frac {f (z) - f (0)}{z - 0} = \lim _ {z \rightarrow 0} \frac {z - \sin z}{z \sin z} = 0
$$

$f^{\prime}(0) = 0$ 存在，故 $f(z) = \frac{z}{\sin z}$ 在 $|z| < \pi$ 内解析，从而所求Laurent级数实际上就是Taylor展开式.又因 $f(z)$ 为偶函数，其Taylor系数中奇数次幂前系数均为零，故可令

$$
\frac {z}{\sin z} = a _ {0} + a _ {2} z ^ {2} + a _ {4} z ^ {4} + \dots (a _ {0} = f (0) = 1)
$$

于是

$$
\begin{array}{l} z = (\sin z) (a _ {0} + a _ {2} z ^ {2} + a _ {4} z ^ {4} + \dots) \\ = \left(z - \frac {1}{3 !} z ^ {3} + \frac {1}{5 !} z ^ {5} - \dots\right) \cdot (a _ {0} + a _ {2} z ^ {2} + a _ {4} z ^ {4} + \dots) \\ = a _ {0} z + \left(a _ {2} - \frac {a _ {0}}{6}\right) z ^ {3} + \left(\frac {a _ {0}}{1 2 0} - \frac {a _ {2}}{6} + a _ {4}\right) z ^ {4} + \dots \end{array}
$$

比较两边同次幂项系数得

$$
a _ {0} = 1, \quad a _ {2} = \frac {a _ {0}}{6} = \frac {1}{6}, \quad a _ {4} = - \frac {a _ {0}}{1 2 0} + \frac {a _ {2}}{6} = \frac {7}{3 6 0}, \dots
$$

于是所求的Laurent级数为

$$
\frac {z}{\sin z} = 1 + \frac {1}{6} z ^ {2} + \frac {1}{3 6 0} z ^ {4} + \dots (0 <   | z | <   \pi)
$$

(8) 证 因 $\mathrm{e}^{\frac{1}{2} t\left(z - \frac{1}{z}\right)}$ 在 $(z)$ 平面上除了 $z = 0$ 外解析, 故在 $0 < |z| < +\infty$ 内可展成Laurent级数

$$
\mathrm{e} ^ {\frac {1}{2} t \left(z - \frac {1}{z}\right)} = \sum_ {n = - \infty} ^ {\infty} a _ {n} z ^ {n}
$$

其中

$$
a _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = r} \frac {\mathrm{e} ^ {\frac {1}{2} t (z - \frac {1}{z})}}{z ^ {n + 1}} \mathrm{d} z \quad (n = 0, \pm 1, \pm 2, \dots ; 0 <   r <   + \infty)
$$

显然 $a_{n}$ 与 $t$ 有关，记 $a_{n} = J_{n}(t)$ . 以下只须证明

$$
a _ {n} = (- 1) ^ {n} a _ {- n} = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) d \theta \quad (n = 0, 1, 2, \dots)
$$

取 r=1，由复积分计算公式有

$$
\begin{array}{r l} a _ {n} & = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \mathrm{e} ^ {\frac {1}{2} t (\mathrm{e} ^ {\mathrm{i} \theta} - \mathrm{e} ^ {- \mathrm{i} \theta})} \cdot \mathrm{e} ^ {- \mathrm{i} n \theta} \mathrm{d} \theta \\ & = \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \mathrm{e} ^ {\mathrm{i} t \sin \theta - \mathrm{i} n \theta} \mathrm{d} \theta \end{array}
$$

$$
= \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \cos (t \sin \theta - n \theta) d \theta + \frac {1}{2 \pi} \int_ {- \pi} ^ {\pi} \sin (t \sin \theta - n \theta) d \theta
$$

由于 $\cos (t\sin \theta - n\theta)$ 与 $\sin (t\sin \theta - n\theta)$ 分别是 $\theta$ 的偶函数与奇函数，所以

$$
a _ {n} = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) d \theta \quad (n = 0, \pm 1, \pm 2, \dots)
$$

又因

$$
\begin{array}{r l} a _ {- n} & = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta + n \theta) \mathrm{d} \theta \quad (n = 0, 1, 2, \dots) \\ & \xlongequal {\varphi = \pi - \theta} \frac {- 1}{\pi} \int_ {\pi} ^ {0} \cos [ t \sin (\pi - \varphi) + n (\pi - \varphi) ] \mathrm{d} \varphi \\ & = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos [ (t \sin \varphi - n \varphi) + n \pi ] \mathrm{d} \varphi \\ & = \frac {1}{\pi} \int_ {0} ^ {\pi} (- 1) ^ {n} \cos (t \sin \varphi - n \varphi) \mathrm{d} \varphi \\ & = (- 1) ^ {n} \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) \mathrm{d} \theta \\ & = (- 1) ^ {n} a _ {n} \quad (n = 0, 1, 2, \dots) \end{array}
$$

故

$$
J _ {n} (t) = (- 1) ^ {n} J _ {- n} (t) = \frac {1}{\pi} \int_ {0} ^ {\pi} \cos (t \sin \theta - n \theta) \mathrm{d} \theta \quad (n = 0, 1, 2, \dots)
$$

且

$$
\mathrm{e} ^ {\frac {1}{2} t \left(z - \frac {1}{z}\right)} = \sum_ {n = - \infty} ^ {\infty} J _ {n} (t) z ^ {n}
$$

## 五、教科书习题四解答

## A 类

1. 求下列级数的收敛半径.

(1) $\sum_{n=0}^{\infty} \frac{n}{2^n} z^n$ ; (2) $\sum_{n=0}^{\infty} \frac{z^n}{n!}$ ; (3) $\sum_{n=0}^{\infty} \frac{n!}{n^n} z^n$ . 

解 (1)

$$
R = 1 / \lim _ {n \rightarrow \infty} \left| \frac {a _ {n + 1}}{a _ {n}} \right| = \lim _ {n \rightarrow \infty} \left| \frac {a _ {n}}{a _ {n + 1}} \right| = \lim _ {n \rightarrow \infty} \frac {\frac {n}{2 ^ {n}}}{\frac {n + 1}{2 ^ {n + 1}}} = 2
$$

(2) 

$$
R = \lim _ {n \rightarrow \infty} \left| \frac {a _ {n}}{a _ {n + 1}} \right| = \lim _ {n \rightarrow \infty} \frac {1 / n !}{1 / (n + 1) !} = \lim _ {n \rightarrow \infty} (n + 1) = + \infty
$$

(3) 

$$
R = \lim _ {n \rightarrow \infty} \left| \frac {a _ {n}}{a _ {n + 1}} \right|
$$

$$
\begin{array}{l}= \lim _ {n \rightarrow \infty} \left(\frac {n !}{n ^ {n}}\right) / \left(\frac {(n + 1) !}{(n + 1) ^ {n + 1}}\right) = \lim _ {n \rightarrow \infty} \frac {n ! (n + 1) ^ {n + 1}}{n ^ {n} (n + 1) !}\\= \lim _ {n \rightarrow \infty} \left(1 + \frac {1}{n}\right) ^ {n} = e.\end{array}
$$

2. 证明级数 $\sum_{n=1}^{\infty} \frac{z^n}{n^2}$ 在收敛圆内一致收敛.

证 因收敛半径 $R = \lim_{n\to \infty}\left|\frac{a_n}{a_{n + 1}}\right| = \lim_{n\to \infty}\frac{\frac{1}{n^2}}{\frac{1}{(n + 1)^2}} = 1$ ，故其收敛圆为 $|z| < 1$ 又因 $\forall |z| < 1, \left|\frac{z^n}{n^2}\right| \leqslant \frac{1}{n^2}$ ，而级数 $\sum_{n=1}^{\infty} \frac{1}{n^2}$ 收敛，故由教科书中的定理4.1.6，级数 $\sum_{n=1}^{\infty} \frac{z^n}{n^2}$ 在收敛圆 $|z| < 1$ 内一致收敛.

3. 下列结论是否正确？为什么？

(1) 每一个幂级数在它的收敛圆内与收敛圆上收敛；

(2) 每一个幂级数收敛于一个解析函数；

(3) 每一个在 $z_{0}$ 连续的函数一定可以在 $z_{0}$ 的邻域内展开成 Taylor 级数.

解（1）不对.如 $\sum_{n = 0}^{\infty}z^{n}$ 在收敛圆 $|z| < 1$ 内收敛，但在收敛圆周 $|z| = 1$ 上并不收敛；

(2) 不对. 如一个幂级数的收敛半径为零, 则其和函数并非解析函数;

(3) 不对. 如 $f(z) = \bar{z}$ 在全平面上连续, 但它在任何点的邻域内均不能展开成 Taylor 级数.

4. 幂级数 $\sum_{n=0}^{\infty} a_n (z - 2)^n$ 能否在 $z = 0$ 收敛而在 $z = 3$ 发散？

解 不能. 因如 $\sum_{n=0}^{\infty} a_n (z - 2)^n$ 在 $z = 0$ 收敛, 则由 Abel 定理其收敛半径 $R \geqslant |0 - 2| = 2$ , 而 $|3 - 2| = 1 < 2$ 即 $z = 3$ 在其收敛圆 $|z - 2| < 2$ 内, 故级数 $\sum_{n=0}^{\infty} a_n \cdot (z - 2)^n$ 在 $z = 3$ 收敛, 矛盾.

5. 如果 $\sum_{n=0}^{\infty} a_n z^n$ 的收敛半径为 $R$ , 证明级数 $\sum_{n=0}^{\infty} (\operatorname{Re} a_n) z^n$ 的收敛半径 $\geqslant R$ .

证 对于圆 $|z| < R$ 内的任意一点 $z$ ，由已知 $\sum_{n=0}^{\infty} a_n z^n$ 绝对收敛即 $\sum_{n=0}^{\infty} |a_n| |z|^n$ 收敛，又因 $|\operatorname{Re} a_n| \leqslant |a_n|$ 从而 $|\operatorname{Re} a_n| |z|^n \leqslant |a_n| |z|^n$ ，故由正项级数的比较判别法 $\sum_{n=0}^{\infty} |\operatorname{Re} a_n| |z|^n$ 也收敛即 $\sum_{n=0}^{\infty} (\operatorname{Re} a_n) z^n$ 在 $|z| < R$ 内绝对收

敛,于是其收敛半径 $\geqslant R$ .

6. 我们知道, 函数 $\frac{1}{1 + x^2}$ 当 $x$ 为任何实数时, 都有确定的值, 但它的 Taylor 展开式: $\frac{1}{1 + x^2} = 1 - x^2 + x^4 + \cdots$ 却只当 $|x| < 1$ 时成立. 试说明其原因.

解 幂级数的收敛半径为其和函数的各奇点到其中心的最短距离. 而函数 $\frac{1}{1 + z^2}$ 在 $|z| = 1$ 上有奇点 $z = \pm i$ , 故 $\frac{1}{1 + z^2} = 1 - z^2 + z^4 + \cdots$ 之右边幂级数的收敛半径为 $R = |i - 0| = |-i - 0| = 1$ . 又因为此级数在 $z = \pm 1$ 处发散, 故在实数范围内 $\frac{1}{1 + z^2} = 1 - z^2 + z^4 + \cdots$ 只能在 $z \in (-1, 1)$ 时成立即 $\frac{1}{1 + x^2} = 1 - x^2 + x^4 + \cdots$ 只当 $|x| < 1$ 时成立.

7. 把下列各函数展成 z 的幂级数，并指出它们的收敛半径.

(1) $\frac{1}{1 + z^3}$ ; (2) $\frac{1}{(1 + z^2)^2}$ ; (3) $\cos z^2$ ; (4) $\operatorname{sh}z$ ; (5) $\mathrm{e}^{z^2}\sin z^2$ ; 

(6) $\sin \frac{1}{1 - z}$ . 

解 (1) 因 $\frac{1}{1 + z} = 1 - z + z^2 - z^3 + \dots, |z| < 1$ ，故

$$
\frac {1}{1 + z ^ {3}} = 1 - z ^ {3} + z ^ {6} - z ^ {9} + \dots + (- 1) ^ {n} z ^ {3 n} + \dots , | z | <   1
$$

而收敛半径 R=1.

(2) 因

$$
\frac {1}{1 + z} = 1 - z + z ^ {2} - z ^ {3} + \dots + (- 1) ^ {n} z ^ {n} + \dots , | z | <   1
$$

故

$$
\frac {1}{1 + z ^ {2}} = 1 - z ^ {2} + z ^ {4} + \dots + (- 1) ^ {n} z ^ {2 n} + \dots , | z | <   1
$$

又因

$$
\left(\frac {1}{1 + z ^ {2}}\right) ^ {\prime} = \frac {- 2 z}{(1 + z ^ {2}) ^ {2}}
$$

故

$$
\frac {1}{(1 + z ^ {2}) ^ {2}} = - \frac {1}{2 z} \left(\frac {1}{1 + z ^ {2}}\right) ^ {\prime} = 1 - 2 z ^ {2} + 3 z ^ {4} - 4 z ^ {6} + \dots , | z | <   1
$$

而 R=1.

(3) 因 $\cos z = 1 - \frac{z^{2}}{2!} + \frac{z^{4}}{4!} - \frac{z^{6}}{6!} + \cdots, |z| < +\infty$ , 故

$$
\cos z ^ {2} = 1 - \frac {z ^ {4}}{2 !} + \frac {z ^ {8}}{4 !} - \frac {z ^ {1 2}}{6 !} + \dots , | z | <   + \infty
$$

而其收敛半径 $R = +\infty$ .

(4) 因 $\operatorname{sh} z = \frac{\mathrm{e}^{z} - \mathrm{e}^{-z}}{2}, \mathrm{e}^{z} = 1 + z + \frac{z^{2}}{2!} + \frac{z^{3}}{3!} + \cdots, |z| < +\infty,$ 

$$
\mathrm{e} ^ {- z} = 1 - z + \frac {z ^ {2}}{2 !} - \frac {z ^ {3}}{3 !} + \dots , | z | <   + \infty
$$

故

$$
\mathrm{sh} z = z + \frac {z ^ {3}}{3 !} + \frac {z ^ {3}}{5 !} + \dots , | z | <   + \infty
$$

而收敛半径 $R = +\infty$ 

(5) 因

$$
\mathrm{e} ^ {z ^ {2}} = 1 + z ^ {2} + \frac {z ^ {4}}{2 !} + \frac {z ^ {6}}{3 !} + \dots , | z | <   + \infty
$$

$$
\sin z ^ {2} = z ^ {2} - \frac {z ^ {6}}{3 !} + \frac {z ^ {1 0}}{5 !} + \dots , | z | <   + \infty
$$

故

$$
\begin{array}{r l} \mathrm{e} ^ {z ^ {2}} \sin z ^ {2} & = \left(1 + z ^ {2} + \frac {z ^ {4}}{2 !} + \frac {z ^ {6}}{3 !} + \dots\right) \cdot \left(z ^ {2} - \frac {z ^ {6}}{3 !} + \frac {z ^ {1 0}}{5 !} + \dots\right) \\ & = z ^ {2} + z ^ {4} + \frac {z ^ {6}}{3} + \dots , | z | <   + \infty \end{array}
$$

而收敛半径 $R = +\infty$ 

(6) 因 $\sin \frac{1}{1 - z} = \sin \left(1 + \frac{z}{1 - z}\right) = \sin 1\cos \frac{z}{1 - z} + \cos 1\sin \frac{z}{1 - z}, \frac{z}{1 - z} =$ 

$z + z^{2} + z^{3} + \cdots = \sum_{n=0}^{\infty} z^{n+1}, |z| < 1,$ 故

$$
\begin{array}{r l} \sin \frac {z}{1 - z} & = (z + z ^ {2} + z ^ {3} + \dots) - \frac {1}{3 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {3} + \dots \\ & = z + z ^ {2} + \frac {5}{6} z ^ {3} + \dots , | z | <   1 \end{array}
$$

$$
\begin{array}{r l} \cos \frac {z}{1 - z} & = 1 - \frac {1}{2 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {2} + \frac {1}{4 !} (z + z ^ {2} + z ^ {3} + \dots) ^ {4} + \dots \\ & = 1 - \frac {1}{2} z ^ {2} - z ^ {3} + \dots , | z | <   1 \end{array}
$$

故

$$
\begin{array}{r l} \sin \frac {1}{1 - z} & = \sin 1 \left(1 - \frac {1}{2} z ^ {2} - z ^ {3} + \dots\right) + \cos 1 \left(z + z ^ {2} + \frac {5}{6} z ^ {3} + \dots\right) \\ & = \sin 1 + (\cos 1) z + \left(\cos 1 - \frac {1}{2} \sin 1\right) z ^ {2} + \left(\frac {5}{6} \cos 1 - \sin 1\right) z ^ {3} + \dots , | z | <   1 \end{array}
$$

而收敛半径 R=1.

8. 求下列函数在指定点 $z_0$ 处的 Taylor 展开式，并指出它们的收敛半径  
(1) $\frac{z - 1}{z + 1}, z_0 = 1$ ; (2) $\frac{z}{(z + 1)(z + 2)}, z_0 = 2$ ;  
(3) $\frac{1}{z^2}, z_0 = -1$ ; (4) $\frac{1}{4 - 3z}, z = 1 + \mathrm{i}$ .

解 (1) 因

$$
\frac {z - 1}{z + 1} = (z - 1) \frac {1}{(z - 1 + 2)} = \frac {z - 1}{2} \frac {1}{1 + \frac {z - 1}{2}}
$$

及

$$
\frac {1}{1 + z} = 1 - z + z ^ {2} - z ^ {3} + \dots , | z | <   1
$$

故

$$
\begin{array}{l} \frac {z - 1}{z + 1} = \frac {z - 1}{2} \left[ 1 - \frac {z - 1}{2} + \left(\frac {z - 1}{2}\right) ^ {2} - \dots + (- 1) ^ {n - 1} \left(\frac {z - 1}{2}\right) ^ {n - 1} + \dots \right] \\ = \frac {z - 1}{2} - \left(\frac {z - 1}{2}\right) ^ {2} + \dots + (- 1) ^ {n - 1} \left(\frac {z - 1}{2}\right) ^ {n} + \dots \\ = \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n - 1}}{2 ^ {n}} (z - 1) ^ {n}, | z - 1 | <   2 \end{array}
$$

于是收敛半径 R=2.

(2) 因

$$
\frac {z}{(z + 1) (z + 2)} = \frac {1}{2} \left(\frac {4}{z + 2} - \frac {2}{z + 1}\right) = \frac {2}{z + 2} - \frac {1}{z + 1}
$$

及

$$
\begin{array}{r l} \frac {1}{z + 2} & = \frac {1}{4 + (z - 2)} = \frac {1}{4} \frac {1}{1 + \frac {z - 2}{4}} \\ & = \frac {1}{4} \left[ 1 - \frac {z - 2}{4} + \left(\frac {z - 2}{4}\right) ^ {2} - \dots \right], | z - 2 | <   4 \\ \frac {1}{z + 1} & = \frac {1}{3 + (z - 2)} = \frac {1}{3} \frac {1}{1 + \frac {z - 2}{3}} \\ & = \frac {1}{3} \left[ 1 - \frac {z - 2}{3} + \left(\frac {z - 2}{3}\right) ^ {2} - \dots \right], | z - 2 | <   3 \end{array}
$$

故

$$
\begin{array}{r l} \text {原式} & = \frac {2}{4} \Big [ 1 - \frac {z - 2}{2 ^ {2}} + \frac {1}{2 ^ {2 \cdot 2}} (z - 2) ^ {2} - \dots \Big ] \\ & \quad - \frac {1}{3} \Big (1 - \frac {z - 2}{3} + \frac {(z - 2) ^ {2}}{3 ^ {2}} - \dots \Big) \\ & = \frac {1}{2} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (z - 2) ^ {n}}{2 ^ {2 n}} - \frac {1}{3} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} (z - 2) ^ {n}}{3 ^ {n}} \\ & = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{2 ^ {2 n + 1}} (z - 2) ^ {n} - \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{3 ^ {n + 1}} (z - 2) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \Big (\frac {1}{2 ^ {2 n + 1}} - \frac {1}{3 ^ {n + 1}} \Big) (z - 2) ^ {n}, | z - 2 | <   3 \end{array}
$$

而 R = 3.

$$
\begin{array}{r l} & {(3) \text {因} \frac {1}{z ^ {2}} = - \left(\frac {1}{z}\right) ^ {\prime} \text {及}} \\ & {\qquad \frac {1}{z} = - \frac {1}{1 - (z + 1)} = - \left[ 1 + (z + 1) + (z + 1) ^ {2} + \dots \right], | z + 1 | <   1} \end{array}
$$

故

$$
\begin{array}{r l} \frac {1}{z ^ {2}} & = 1 + 2 (z + 1) + \dots + n (z + 1) ^ {n - 1} + \dots \\ & = \sum_ {n = 0} ^ {\infty} (n + 1) (z + 1) ^ {n}, | z + 1 | <   1 \end{array}
$$

而 $R = 1$ 

(4) 因

$$
\begin{array}{r l} \frac {1}{4 - 3 z} & = \frac {1}{4 - 3 [ z - (1 + i) ] - 3 - 3 i} \\ & = \frac {1}{1 - 3 i - 3 [ z - (1 + i) ]} \\ & = \frac {1}{1 - 3 i} \frac {1}{1 - \frac {3}{1 - 3 i} [ z - (1 + i) ]} \\ & = \frac {1}{1 - 3 i} \left\{1 + \frac {3}{1 - 3 i} [ z - (1 + i) ] + \left(\frac {3}{1 - 3 i}\right) ^ {2} [ z - (1 + i) ] ^ {2} + \dots \right\} \end{array}
$$

其中 $\left|\frac{3}{1 - 3\mathrm{i}} [z - (1 + \mathrm{i})]\right| < 1$ ，故

$$
\begin{array}{r l} \frac {1}{4 - 3 z} & = \sum_ {n = 0} ^ {\infty} \frac {3 ^ {n}}{(1 - 3 \mathrm{i}) ^ {n + 1}} [ z - (1 + \mathrm{i}) ] ^ {n} \\ & | z - (1 + \mathrm{i}) | <   \left| \frac {1 - 3 \mathrm{i}}{3} \right| = \frac {\sqrt {1 0}}{3} \end{array}
$$

且收敛半径 $R=\frac{\sqrt{10}}{3}$ .

9. 把下列各函数在指定的圆环域内展开成 Laurent 级数.

(1) $\frac{1}{(z^2 + 1)(z - 2)}, 1 < |z| < 2$ ; 

(2) $\frac{1}{z(1 - z)^2}, 0 < |z| < 1, 0 < |z - 1| < 1$ ; 

(3) $\frac{1}{(z - 1)(z - 2)}, 0 < |z - 1| < 1, 1 < |z - 2| < +\infty$ ; 

(4) $\frac{1}{\mathrm{e}^{1 - z}}, 1 < |z| < +\infty$ ; 

(5) $\sin \frac{1}{1 - z}, 0 < |z - 1| < +\infty$ . 

解 (1) 因

$$
\frac {1}{(z ^ {2} + 1) (z - 2)} = \frac {- \frac {1}{5} z}{z ^ {2} + 1} + \frac {- \frac {2}{5}}{z ^ {2} + 1} + \frac {\frac {1}{5}}{z - 2}
$$

故

$$
\begin{array}{l} \frac {1}{(z ^ {2} + 1) (z - 2)} = - \frac {1}{5} z \cdot \frac {1}{z ^ {2}} \frac {1}{1 + \frac {1}{z ^ {2}}} - \frac {2}{5} \frac {1}{z ^ {2}} \frac {1}{1 + \frac {1}{z ^ {2}}} - \frac {1}{1 0} \frac {1}{1 - \frac {z}{2}} \\ = - \frac {1}{5} z \cdot \frac {1}{z ^ {2}} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{z ^ {2 n}} - \frac {2}{5} \frac {1}{z ^ {2}} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{z ^ {2 n}} - \frac {1}{1 0} \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}} \\ = - \frac {1}{5} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{z ^ {2 n + 1}} - \frac {2}{5} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{z ^ {2 (n + 1)}} - \frac {1}{1 0} \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}} \\ = \dots + \frac {2}{5} \frac {1}{z ^ {4}} + \frac {1}{5} \frac {1}{z ^ {3}} - \frac {2}{5} \frac {1}{z ^ {2}} - \frac {1}{5} \frac {1}{z} - \frac {1}{1 0} - \frac {z}{2 0} - \frac {z ^ {2}}{4 0} - \frac {z ^ {3}}{8 0} - \dots \end{array}
$$

$$
1 <   | z | <   2
$$

(2) 在 $0 < |z| < 1$ 内，

$$
\begin{array}{r l} \frac {1}{z (1 - z) ^ {2}} & = \frac {1}{z} (1 + z + z ^ {2} + \dots + z ^ {n} + \dots) ^ {2} \\ & = \frac {1}{z} (1 + 2 z + 3 z ^ {2} + \dots + (n + 1) z ^ {n} + \dots) \\ & = \frac {1}{z} + 2 + 3 z + \dots + (n + 1) z ^ {n - 1} + \dots \\ & = \sum_ {n = - 1} ^ {\infty} (n + 2) z ^ {n} \end{array}
$$

在 $0 < |z - 1| < 1$ 内，

$$
\begin{array}{r l} \frac {1}{z (1 - z) ^ {2}} & = \frac {1}{(1 - z) ^ {2}} \frac {1}{1 + (z - 1)} = \frac {1}{(1 - z) ^ {2}} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {n} \\ & = \sum_ {n = - 2} ^ {\infty} (- 1) ^ {n} (z - 1) ^ {n} \end{array}
$$

(3) 在 $0 < |z - 1| < 1$ 内，

$$
\begin{array}{r l} \frac {1}{(z - 1) (z - 2)} & = \frac {1}{z - 2} - \frac {1}{z - 1} = \frac {1}{(z - 1) - 1} - \frac {1}{z - 1} \\ & = - \frac {1}{1 - (z - 1)} - \frac {1}{z - 1} = - \sum_ {n = 0} ^ {\infty} (z - 1) ^ {n} - \frac {1}{z - 1} \\ & = - \sum_ {n = - 1} ^ {\infty} (z - 1) ^ {n} \end{array}
$$

在 $1 < |z - 2| < +\infty$ 内

$$
\frac {1}{(z - 1) (z - 2)} = \frac {1}{z - 2} - \frac {1}{z - 1} = \frac {1}{z - 2} - \frac {1}{(z - 2) + 1}
$$

$$
\begin{array}{l} = \frac {1}{z - 2} - \frac {1}{z - 2} \frac {1}{1 + \frac {1}{z - 2}} \\ = \frac {1}{z - 2} - \frac {1}{z - 2} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{(z - 2) ^ {n}} \\ = \frac {1}{z - 2} + \sum_ {n = 0} ^ {\infty} (- 1) ^ {n + 1} \frac {1}{(z - 2) ^ {n + 1}} \\ = \frac {1}{z - 2} + \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \frac {1}{(z - 2) ^ {n}} \\ = \sum_ {n = 2} ^ {\infty} (- 1) ^ {n} \frac {1}{(z - 2) ^ {n}} \end{array}
$$

(4) 在 $1 < |z| < +\infty$ 内，因

$$
\frac {1}{1 - z} = \frac {- 1}{z \left(1 - \frac {1}{z}\right)} = \frac {- 1}{z} \left(1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots\right) = - \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right)
$$

故

$$
\begin{array}{r l} \mathrm{e} ^ {\frac {1}{1 - z}} & = 1 - \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) + \frac {1}{2 !} \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) ^ {2} \\ & \quad - \frac {1}{3 !} \left(\frac {1}{z} + \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \dots\right) ^ {3} + \dots \\ & = 1 - \frac {1}{z} - \frac {1}{2 !} \frac {1}{z ^ {2}} - \frac {1}{3 !} \frac {1}{z ^ {3}} + \frac {1}{4 !} \frac {1}{z ^ {4}} + \dots \\ & \quad 1 <   | z | <   + \infty \end{array}
$$

(5) 因 $\sin z = \sum_{n=0}^{\infty} (-1)^n \frac{z^{2n+1}}{(2n+1)!}, |z| < +\infty$ ，故

$$
\begin{array}{r l} \sin \frac {1}{1 - z} & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{(2 n + 1) !} \frac {1}{(1 - z) ^ {2 n + 1}} \\ & = - \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{(2 n + 1) !} \frac {1}{(z - 1) ^ {2 n + 1}}, 0 <   | z - 1 | <   + \infty \end{array}
$$

## B 类

1. 设幂级数 $\sum_{n=0}^{\infty}a_{n}z^{n}$ 的收敛半径 R>0，和函数为 $f(z)$ ，证明： $\left|a_{n}\right|\leqslant\frac{M(r)}{r^{n}}$ ， $n=0,1,2,\cdots$ 。其中 0<r<R， $M(r)=\max_{0\leqslant\theta\leqslant2\pi}\left|f(re^{\mathrm{i}\theta})\right|$ 。

证 由 Taylor 系数公式及复积分计算公式知

$$
a _ {n} = \frac {f ^ {(n)} (0)}{n !} = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = r} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {f (r e ^ {\mathrm{i} \theta})}{r ^ {n}} e ^ {- \mathrm{i} n \theta} \mathrm{d} \theta
$$

故

解 因 $f(z) = \frac{z - a}{z + a}$ 在 $|z| < |a|$ 内解析且 $C$ 在 $|z| < |a|$ 内，故 $\oint_{C} \frac{f(z)}{z^{n+1}} \mathrm{d}z = \frac{2\pi \mathrm{i}}{n!} f^{(n)}(0) = 2\pi \mathrm{i} \frac{f^{(n)}(0)}{n!}$ ，又因

$$
\begin{array}{r l} \frac {z - a}{z + a} & = 1 - \frac {2 a}{z + a} = 1 - 2 \frac {1}{1 + \frac {z}{a}} = 1 - 2 \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \left(\frac {z}{a}\right) ^ {n} \\ & = - 1 + \sum_ {n = 1} ^ {\infty} \frac {2}{a ^ {n}} (- 1) ^ {n - 1} z ^ {n}, | z | <   | a | \end{array}
$$

故

$$
\frac {f ^ {(n)} (0)}{n !} = a _ {n} = 2 (- 1) ^ {n - 1} \frac {1}{a ^ {n}} \quad (n = 1, 2, \dots), \frac {f (0)}{0 !} = a _ {0} = - 1
$$

于是

$$
\oint_ {C} \frac {f (z)}{z ^ {n + 1}} \mathrm{d} z = \left\{ \begin{array}{l l} - 2 \pi \mathrm{i}, n = 0 \\ (- 1) ^ {n - 1} \frac {4 \pi \mathrm{i}}{a ^ {n}}, & n = 1, 2, \dots \end{array} \right.
$$

4. 试求下列函数在给定点的 Taylor 展开式.
(1) $f(z)=\int_{0}^{z}\mathrm{e}^{\zeta^{2}}\mathrm{d}\zeta,z_{0}=0;$ (2) $\sin(2z-z^{2}),z_{0}=1;$ (3) $\mathrm{e}^{z\ln(1+z)},z_{0}=0;$ (4) $[\ln(1+z)]^{2},z_{0}=0;$ (5) $\ln z, z_{0} = i;$ (6) $e^{1-z}, z_{0} = 0.$ 

解 (1) 由于

$$
\mathrm{e} ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \dots + \frac {z ^ {n}}{n !} + \dots , | z | <   + \infty
$$

故

$$
\mathrm{e} ^ {\zeta^ {2}} = 1 + \zeta^ {2} + \frac {1}{2 !} \zeta^ {4} + \dots + \frac {1}{n !} \zeta^ {2 n} + \dots , | \zeta | <   + \infty
$$

故

$$
\begin{array}{r l} f (z) & = \int_ {0} ^ {z} \mathrm{e} ^ {\zeta^ {2}} \mathrm{d} \zeta = z + \frac {z ^ {3}}{3} + \frac {z ^ {5}}{5 \times 2 !} + \dots + \frac {z ^ {2 n + 1}}{(2 n + 1) n !} + \dots \\ & = \sum_ {n = 0} ^ {\infty} \frac {z ^ {2 n + 1}}{(2 n + 1) n !}, | z | <   + \infty \\ (2) \sin (2 z - z ^ {2}) & = \sin [ 1 - (z - 1) ^ {2} ] = \sin 1 \cos (z - 1) ^ {2} - \cos 1 \sin (z - 1) ^ {2} \\ & = \sin 1 \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {[ (z - 1) ^ {2} ] ^ {2 n}}{(2 n) !} - \cos 1 \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {[ (z - 1) ^ {2} ] ^ {2 n + 1}}{(2 n + 1) !} \\ & = \sum_ {n = 0} ^ {\infty} \sin (1 + n \pi) \frac {[ (z - 1) ^ {2} ] ^ {2 n}}{(2 n) !} + \sum_ {n = 0} ^ {\infty} \sin \left(1 + n \pi + \frac {\pi}{2}\right) \frac {[ (z - 1) ^ {2} ] ^ {2 n + 1}}{(2 n + 1) !} \end{array}
$$

$$
\begin{array}{l} = \sum_ {n = 0} ^ {\infty} \sin \left[ 1 + \frac {(2 n) \pi}{2} \right] \frac {[ (z - 1) ^ {2} ] ^ {2 n}}{(2 n) !} + \sum_ {n = 0} ^ {\infty} \sin \left[ 1 + \frac {(2 n + 1) \pi}{2} \right] \frac {[ (z - 1) ^ {2} ] ^ {2 n + 1}}{(2 n + 1) !} \\ = \sum_ {n = 0} ^ {\infty} \sin \left(1 + \frac {n \pi}{2}\right) \frac {[ (z - 1) ^ {2} ] ^ {n}}{n !} \\ = \sum_ {n = 0} ^ {\infty} \sin \left(1 + \frac {n \pi}{2}\right) \frac {(z - 1) ^ {2 n}}{n !}, | z - 1 | <   + \infty \end{array}
$$

(3) 因

$$
\ln (1 + z) = z - \frac {z ^ {2}}{2} + \frac {z ^ {3}}{3} - \frac {z ^ {4}}{4} + \dots + (- 1) ^ {n - 1} \frac {z ^ {n}}{n} + \dots , | z | <   1
$$

故

$$
z \ln (1 + z) = z ^ {2} - \frac {z ^ {3}}{2} + \frac {z ^ {4}}{3} - \frac {z ^ {5}}{4} + \dots + (- 1) ^ {n - 1} \frac {z ^ {n + 1}}{n} + \dots , | z | <   1
$$

从而

$$
\begin{array}{r l} \mathrm{e} ^ {z \ln (1 + z)} & = 1 + \left(z ^ {2} - \frac {z ^ {3}}{2} + \frac {z ^ {4}}{3} - \frac {z ^ {5}}{4} + \dots\right) + \frac {1}{2 !} \left(z ^ {2} - \frac {z ^ {3}}{2} + \frac {z ^ {4}}{3} - \frac {z ^ {5}}{4} + \dots\right) ^ {2} \\ & \quad + \frac {1}{3 !} \left(z ^ {2} - \frac {z ^ {3}}{2} + \frac {z ^ {4}}{3} - \frac {z ^ {5}}{4} + \dots\right) ^ {3} + \dots \\ & = 1 + z ^ {2} - \frac {1}{2} z ^ {3} + \frac {5}{6} z ^ {4} - \frac {3}{4} z ^ {5} + \dots , | z | <   1 \end{array}
$$

(4) 因

$$
\ln (1 + z) = z - \frac {z ^ {2}}{2} + \frac {z ^ {3}}{3} - \frac {z ^ {4}}{4} + \dots , | z | <   1
$$

故

$$
\begin{array}{r l} [ \ln (1 + z) ] ^ {2} & = \left(z - \frac {z ^ {2}}{2} + \frac {z ^ {3}}{3} - \frac {z ^ {4}}{4} + \dots\right) ^ {2} \\ & = z ^ {2} - z ^ {3} + \frac {1 1}{1 2} z ^ {4} - \dots , | z | <   1 \end{array}
$$

(5) 令 $f(z) = \ln z$ ，则 $f^{(n)}(z) = (-1)^{n-1}(n-1)! \quad z^{-n} \quad (n=1,2,\cdots)$ ，故

$$
f ^ {(n)} (\mathrm{i}) = (- 1) ^ {n - 1} (n - 1)! \frac {1}{\mathrm{i} ^ {n}} (n = 1, 2, \dots)
$$

于是

$$
f (\mathrm{i}) = \ln \mathrm{i}, \frac {f ^ {(n)} (\mathrm{i})}{n !} = (- 1) ^ {n - 1} \frac {1}{n} \frac {1}{\mathrm{i} ^ {n}} (n = 1, 2, \dots)
$$

因此

$$
f (z) = \sum_ {n = 0} ^ {\infty} \frac {f ^ {(n)} (\mathrm{i})}{n !} (z - \mathrm{i}) ^ {n}
$$

即

$$
\ln z = \ln i + \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} \frac {1}{n} \cdot \frac {1}{i ^ {n}} (z - i) ^ {n}, | z - i | <   1
$$

(6) 令 $f(z) = \mathrm{e}^{\frac{1}{1 - z}}$ ，显然 $z = 1$ 是 $f(z)$ 的奇点，所以它可在 $|z| < 1$ 内展为 $z$ 的 Taylor 级数。对 $f(z)$ 求导得

$$
f ^ {\prime} (z) = \mathrm{e} ^ {\frac {1}{1 - z}} \cdot \frac {1}{(1 - z) ^ {2}}
$$

得微分方程

$$
(1 - z) ^ {2} f ^ {\prime} (z) - f (z) = 0
$$

将上述微分方程逐次求导, 得

$$
(1 - z) ^ {2} f ^ {\prime \prime} (z) + (2 z - 3) f ^ {\prime} (z) = 0,
$$

$$
(1 - z) ^ {2} f ^ {\prime \prime \prime} (z) + (4 z - 5) f ^ {\prime \prime} (z) + 2 f ^ {\prime} (z) = 0, \dots
$$

求得 $f(0)=\mathrm{e}, f'(0)=\mathrm{e}, f''(0)=3\mathrm{e}, f'''(0)=13\mathrm{e}, \cdots$ . 从而

$$
\mathrm{e} ^ {\frac {1}{1 - z}} = \mathrm{e} \left(1 + z + \frac {3}{2 !} z ^ {2} + \frac {1 3}{3 !} z ^ {3} + \dots\right), | z | <   1
$$

5. 试求下列函数在给定圆环域内的 Laurent 级数.

(1) $\frac{1}{z(i - z)}, 0 < |z - i| < 1;$ 

(2) $\frac{z^2 - 2z + 5}{(z - 2)(z^2 + 1)}, 1 < |z| < 2, 2 < |z| < +\infty;$ 

(3) $\frac{1}{z(z + 2)^3}, 0 < |z + 2| < 2;$ 

(4) $\frac{\mathrm{e}^z}{z(z^2 + 1)}, 0 < |z| < 1;$ 

(5) $\frac{1}{z - 2}\ln \frac{z - \mathrm{i}}{z + \mathrm{i}}, 1 < |z| < 2;$ 

(6) $\cot z, 0 < |z| < \pi, \pi < |z| < 2\pi.$ 

解 (1) $\frac{1}{z(i - z)} = \frac{1}{i - z} \frac{1}{(z - i) + i} = \frac{i}{z - i} \frac{1}{1 + \frac{z - i}{i}}$ $= \frac{i}{z - i} \sum_{n=0}^{\infty} (-1)^n \left( \frac{z - i}{i} \right)^n$ $= \sum_{n=0}^{\infty} (-1)^n \frac{1}{i^{n-1}} (z - i)^{n-1}$ $= \sum_{n=0}^{\infty} (i)^{n+1} (z - i)^{n-1}, 0 < |z - i| < 1$ 

(2) 显然 $\frac{z^2 - 2z + 5}{(z - 2)(z^2 + 1)} = \frac{1}{z - 2} - \frac{2}{z^2 + 1}$ . 在 $1 < |z| < 2$ 内，

$$
\frac {1}{z - 2} = - \frac {1}{2} \frac {1}{1 - \frac {z}{2}} = - \frac {1}{2} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{2}\right) ^ {n} = - \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n + 1}}
$$

$$
\frac {2}{z ^ {2} + 1} = \frac {2}{z ^ {2}} \frac {1}{1 + \frac {1}{z ^ {2}}} = \frac {2}{z ^ {2}} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {1}{z ^ {2 n}} = \sum_ {n = 1} ^ {\infty} \frac {2 (- 1) ^ {n - 1}}{z ^ {2 n}}
$$

故

$$
\text {原式} = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \frac {2}{z ^ {2 n}} - \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{z ^ {n + 1}}
$$

在 $2 < |z| < +\infty$ 内，

$$
\begin{array}{l} \frac {1}{z - 2} = \frac {1}{z} \frac {1}{1 - \frac {2}{z}} = \frac {1}{z} \sum_ {n = 0} ^ {\infty} \left(\frac {2}{z}\right) ^ {n} = \sum_ {n = 0} ^ {\infty} \frac {2 ^ {n}}{z ^ {n + 1}} = \sum_ {n = 1} ^ {\infty} \frac {2 ^ {n - 1}}{z ^ {n}} \frac {2}{z ^ {2} + 1} \\ = \sum_ {n = 1} ^ {\infty} (- 1) ^ {n - 1} \frac {2}{z ^ {2 n}} \end{array}
$$

故

$$
\text {原式} = \sum_ {n = 1} ^ {\infty} \frac {2 ^ {n - 1}}{z ^ {n}} + \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \frac {2}{z ^ {2 n}} = \sum_ {m = 1} ^ {\infty} \frac {a _ {- m}}{z ^ {m}}, 2 <   | z | <   + \infty
$$

其中

$$
a _ {- m} = \left\{ \begin{array}{l l} 2 ^ {2 n}, & m = 2 n + 1 \\ 2 ^ {2 n - 1} + (- 1) ^ {n} 2, & m = 2 n \end{array} \right.
$$

(3) 

$$
\begin{array}{r l} \frac {1}{z (z + 2) ^ {3}} & = \frac {1}{(z + 2) ^ {3}} \frac {1}{(z + 2) - 2} \\ & = \frac {1}{(z + 2) ^ {3}} \left(- \frac {1}{2}\right) \frac {1}{1 - \frac {z + 2}{2}} \\ & = \frac {1}{(z + 2) ^ {3}} \left(- \frac {1}{2}\right) \sum_ {n = 0} ^ {\infty} \left(\frac {z + 2}{2}\right) ^ {n} \\ & = - \sum_ {n = 0} ^ {\infty} \frac {(z + 2) ^ {n - 3}}{2 ^ {n + 1}}, \quad 0 <   | z + 2 | <   2 \end{array}
$$

$$
\begin{array}{r l} \frac {\mathrm{e} ^ {z}}{z (z ^ {2} + 1)} & = \frac {1}{z} \left(1 + z + \frac {1}{2 !} z ^ {2} + \frac {1}{3 !} z ^ {3} + \frac {1}{4 !} z ^ {4} + \dots\right) \cdot (1 - z ^ {2} + z ^ {4} \\ & \quad - z ^ {6} + \dots) \\ & = \frac {1}{z} \left(1 + z - \frac {1}{2} z ^ {2} - \frac {5}{6} z ^ {3} + \frac {1 3}{2 4} z ^ {4} + \dots\right) \\ & = \frac {1}{z} + 1 - \frac {1}{2} z - \frac {5}{6} z ^ {2} + \frac {1 3}{2 4} z ^ {3} + \dots , \quad 0 <   | z | <   1 \end{array}
$$

$$
\begin{array}{l} (5) \frac {1}{z - 2} \ln \frac {z - \mathrm{i}}{z + \mathrm{i}} = \frac {1}{z - 2} \left[ \ln \left(1 - \frac {\mathrm{i}}{z}\right) - \ln \left(1 + \frac {\mathrm{i}}{z}\right) \right] \\ = \frac {1}{z - 2} \left[ - \left(\frac {\mathrm{i}}{z} + \left(\frac {\mathrm{i}}{z}\right) ^ {2} / 2 + \left(\frac {\mathrm{i}}{z}\right) ^ {3} / 3 + \dots\right) - \left(\frac {\mathrm{i}}{z} - \left(\frac {\mathrm{i}}{z}\right) ^ {2} / 2 + \left(\frac {\mathrm{i}}{z}\right) ^ {3} / 3 - \dots\right) \right] \\ = \frac {1}{z - 2} \left[ - 2 \left(\frac {\mathrm{i}}{z}\right) - 2 \left(\frac {\mathrm{i}}{z}\right) ^ {3} / 3 - 2 \left(\frac {\mathrm{i}}{z}\right) ^ {5} / 5 - \dots \right] \end{array}
$$

$$
\begin{array}{l} = - \frac {1}{2} \left[ 1 + \frac {z}{2} + \left(\frac {z}{2}\right) ^ {2} + \dots \right] \left[ - 2 \left(\frac {\mathrm{i}}{z}\right) / - 2 \left(\frac {\mathrm{i}}{z}\right) ^ {3} / 3 - 2 \left(\frac {\mathrm{i}}{z}\right) ^ {5} / 5 - \dots \right] \\ = \left[ 1 + \frac {z}{2} + \left(\frac {z}{2}\right) ^ {2} + \dots \right] \left[ \left(\frac {\mathrm{i}}{z}\right) / + \left(\frac {\mathrm{i}}{z}\right) ^ {3} / 3 + \left(\frac {\mathrm{i}}{z}\right) ^ {5} / 5 + \dots \right] \\ = \sum_ {n = 0} ^ {\infty} \left(\frac {z}{2}\right) ^ {n} \cdot \sum_ {n = 0} ^ {\infty} \frac {1 + (- 1) ^ {n + 1}}{2} \left(\frac {\mathrm{i}}{z}\right) ^ {n} / n \\ = \sum_ {n = 0} ^ {\infty} \left[ \sum_ {k = 1} ^ {\infty} \left(\frac {1}{2}\right) ^ {n + k} \frac {1 + (- 1) ^ {k + 1}}{2} \frac {1}{k} (\mathrm{i}) ^ {k} \right] z ^ {n} \\ + \sum_ {n = 1} ^ {\infty} \left[ \sum_ {k = 1} ^ {\infty} \frac {1}{2 ^ {k}} \cdot \frac {1 + (- 1) ^ {n + k + 1}}{2} \frac {1}{n + k} (\mathrm{i}) ^ {n + k} \right] \frac {1}{z ^ {n}} \\ = \sum_ {n = 0} ^ {\infty} 2 ^ {- n} \left[ \sum_ {k = 0} ^ {\infty} \left(\frac {1}{2}\right) ^ {2 k + 1} \frac {1}{2 k + 1} (- 1) ^ {k} \mathrm{i} \right] z ^ {n} \\ + \sum_ {n = 1} ^ {\infty} \left[ \sum_ {k = 1} ^ {\infty} \frac {1}{2 ^ {k}} \cdot \frac {1 + (- 1) ^ {n + k + 1}}{2} \frac {1}{n + k} (\mathrm{i}) ^ {n + k} \right] \frac {}{z ^ {n}} \\ = \operatorname{iarctan} \frac {1}{2} \sum_ {n = 0} ^ {\infty} 2 ^ {- n} z ^ {n} + \sum_ {n = 0} ^ {\infty} \frac {a _ {n}}{z ^ {n}} \\ a _ {- 1} = 2 \operatorname{iarctan} ^ {\frac {1}{2}} a _ {- n} = \left\{ \begin{array}{l l} 2 ^ {2 l} i (\arctan \frac {1}{2} - \sum_ {k = 0} ^ {l - 1} \frac {(- 1) ^ {k}}{2 ^ {k + 1} \cdot (2 k + 1)}), & n = 2 l \\ 2 a _ {- (2 l)}, & n = 2 l + 1 \end{array} \right. \end{array}
$$

$l = 1,2,\dots$ 

(6) $\cot z, 0 < |z| < \pi$ 

$$
\begin{array}{r l} \cot z & = \frac {\cos z}{\sin z} = \frac {\frac {e ^ {i z} + e ^ {- i z}}{2}}{\frac {e ^ {i z} - e ^ {- i z}}{2 i}} = i \frac {e ^ {i z} + e ^ {- i z}}{e ^ {i z} - e ^ {- i z}} = i \frac {e ^ {i (2 z)} + 1}{e ^ {i (2 z)} - 1} = i + \frac {2 i}{e ^ {i (2 z)} - 1} \\ z \cot z & = i z + \frac {2 z i}{e ^ {i 2 z} - 1} = i z + \left[ 1 - \frac {2 i z}{2} + \sum_ {k = 1} ^ {\infty} \frac {B _ {2 k}}{(2 k) !} (2 i z) ^ {2 k} \right] \\ & = 1 - \sum_ {k = 1} ^ {\infty} \frac {B _ {2 k}}{(2 k) !} (2 i z) ^ {2 k} \\ & \cot z = \frac {1}{z} - \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \frac {2 ^ {2 n} B _ {2 n}}{(2 n) !} z ^ {2 n - 1} \end{array}
$$

这里应用了展开式

$$
\frac {z}{\mathrm{e} ^ {z} - 1} = 1 - \frac {z}{2} + \sum_ {n = 1} ^ {\infty} \frac {B _ {2 n}}{(2 ^ {n}) !} z ^ {2 n}, | z | <   2 \pi
$$

这里 $B_{n}, n = 0, 1, 2, \cdots$ 称为 Bernoulli 数，它们满足

(1) $B_{0} = 1, C_{n + 1}^{0}B_{0} + C_{n + 1}^{1}B_{1} + C_{n + 1}^{2}B_{2} + \dots + C_{n + 1}^{n}B_{n} = 0$ 

(2) $B_{2l + 1} = 0, l = 1,2,3,\dots ,\pi < |z| < 2\pi$ 

$$
\begin{array}{r l} \cot z & = \frac {1}{z} + \sum_ {k = 1} ^ {\infty} \left(\frac {1}{z - k \pi} + \frac {1}{z + k \pi}\right) \\ & = \frac {1}{z} + \frac {1}{z - \pi} + \frac {1}{z + \pi} + \sum_ {k = 2} ^ {\infty} (- 2) \sum_ {m = 1} ^ {\infty} \frac {z ^ {2 m - 1}}{(k \pi) ^ {2 m}} \\ & = \frac {1}{z} + \frac {1}{z} \left[ \left(1 + \frac {\pi}{z} + \left(\frac {\pi}{z}\right) ^ {2} + \dots\right) + \left(1 - \frac {\pi}{z} + \left(\frac {\pi}{z}\right) ^ {2} - \dots\right) \right] \\ & - 2 \sum_ {k = 2} ^ {\infty} \sum_ {m = 1} ^ {\infty} \frac {z ^ {2 m - 1}}{(k \pi) ^ {2 m}} \\ & = \frac {3}{z} + 2 \left(\frac {\pi^ {2}}{z ^ {3}} + \frac {\pi^ {4}}{z ^ {5}} + \dots + \frac {\pi^ {2 n}}{z ^ {2 n + 1}} + \dots\right) - 2 \sum_ {k = 2} ^ {\infty} \sum_ {m = 1} ^ {\infty} \frac {z ^ {2 m - 1}}{(k \pi) ^ {2 m}} \\ & = \frac {3}{z} + 2 \sum_ {n = 1} ^ {\infty} \frac {\pi^ {2 n}}{z ^ {2 n + 1}} - 2 \sum_ {n = 1} ^ {\infty} \left(\sum_ {k = 2} ^ {\infty} \left(\frac {1}{k \pi}\right) ^ {2 n}\right) z ^ {2 n - 1} \\ & \sum_ {k = 2} ^ {\infty} \left(\frac {1}{k \pi}\right) ^ {2 n} = \sum_ {k = 1} ^ {\infty} \left(\frac {1}{k \pi}\right) ^ {2 n} - \frac {1}{\pi^ {2 n}} = \frac {1}{\pi^ {2 n}} \sum_ {k = 1} ^ {\infty} \frac {1}{k ^ {2 n}} - \frac {1}{\pi^ {2 n}} \\ & = \frac {1}{2} (- 1) ^ {n - 1} \frac {2 ^ {2 n} B _ {2 n}}{(2 n) !} - \frac {1}{\pi^ {2 n}} \end{array}
$$

从而

$$
\cot z = \frac {3}{z} + 2 \sum_ {n = 1} ^ {\infty} \frac {\pi^ {2 n}}{z ^ {2 n + 1}} + \sum_ {n = 1} ^ {\infty} \left[ (- 1) ^ {n} \frac {2 ^ {2 n} B _ {2 n}}{(2 n) !} + \frac {2}{\pi^ {2 n}} \right] z ^ {2 n - 1}
$$

## 第五章 留 数

## 一、内容提要

本章主要讨论解析函数的孤立奇点、孤立奇点的分类、解析函数在孤立奇点邻域内的性态，零点与极点间关系，定义留数、给出留数定理及留数的计算方法，利用留数计算四种类型实积分及广义积分.

## § 5.1 孤立奇点

## 1. 孤立奇点的定义

若 $f(z)$ 在点 $z_0$ 的去心邻域 $0 < |z - z_0| < \delta (\delta > 0)$ 内是解析的，则称 $z_0$ 点为 $f(z)$ 的孤立奇点.

## 2. 孤立奇点的分类

设 $f(z)$ 在 $D:0 < |z - z_0| < \delta$ 内的洛朗展开式为

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} c n (z - z _ {0}) ^ {n}\tag{5.1}
$$

若(5.1)式不含 $(z - z_0)$ 的负幂项，点 $z_0$ 称为 $f(z)$ 的可去奇点；若(5.1)式含有有限个 $(z - z_0)$ 的负幂项，且最后一个不为零的系数为 $c_{-m}$ ，称 $z_0$ 为 $f(z)$ 的 $m$ 级极点；若(5.1)式含有无穷多项 $(z - z_0)$ 的负幂项，称 $z_0$ 为 $f(z)$ 的本性奇点。

## 3. 解析函数在有限孤立奇点的性质

(1) 可去奇点. 如果 $z_0$ 为 $f(z)$ 的孤立奇点, 则下列三条等价, 它们中的任何一条都是可去奇点的特征.

a. $f(z)$ 在 $z_0$ 点的洛朗展开式中不含 $z - z_0$ 的负幂项.

b. $\lim_{z\to z_{0}}f(z)=c_{0}(\neq\infty)$ . 

c. $f(z)$ 在 $z_0$ 点的某去心邻域内有界.

(2) 极点. 如果 $z_0$ 为 $f(z)$ 的孤立奇点, 则下列三条都是 $m$ 级极点的特征.

a. $f(z)$ 在 $z_0$ 点的洛朗展开式为

$$
\begin{array}{r l} f (z) & = c _ {- m} (z - z _ {0}) ^ {- m} + \dots + c _ {- 1} (z - z _ {0}) ^ {- 1} + c _ {0} + \dots \\ & \quad + c _ {n} (z - z _ {0}) ^ {n} + \dots \quad (c _ {- m} \neq 0, m > 0) \end{array}
$$

b. $f(z)$ 在 $z_0$ 的某去心邻域内能表示成

$$
f (z) = \frac {1}{(z - z _ {0}) ^ {m}} g (z)
$$

其中函数 $g(z)$ 在 $|z - z_0| < \delta$ 内解析且 $g(z_0) \neq 0$ .

c. $g(z) = \frac{1}{f(z)}$ 以 $z_0$ 为 $m$ 级零点.

另外，孤立奇点 $z_0$ 为 $f(z)$ 的极点 $\Leftrightarrow \lim_{z\to z_0}f(z) = \infty .$ （此特征没有指出极点的级数）.

(3) 本性奇点. 如果 $z_0$ 为 $f(z)$ 的孤立奇点, 则下列二条均是本性奇点的特征:

a. $f(z)$ 在 $z_0$ 点的洛朗展开式中含有无穷多 $(z - z_0)$ 的负幂项.

b. $\lim_{z\to z_{0}}f(z)$ 不存在.

## 4. 解析函数的零点与极点的关系

(1) 若不恒为零的解析函数 $f(z)$ 在 $z_0$ 的邻域内能表示成为 $f(z) = (z - z_0)^m \varphi(z)$ ，其中 $\varphi(z)$ 在 $z_0$ 解析且 $\varphi(z_0) \neq 0, m$ 为正整数，则称 $z_0$ 为 $f(z)$ 的 $m$ 级零点.

(2) $z_0$ 为 $f(z)$ 的 $m$ 级零点 $\Leftrightarrow f(z_0) = f'(z_0) = \dots = f^{(m - 1)}(z_0) = 0,$ $f^{(m)}(z_0)\neq 0.$ 

(3) $z_0$ 为 $f(z)$ 的 $m$ 级零点 $\Leftrightarrow z_0$ 为 $\frac{1}{f(z)}$ 的 $m$ 级极点.

另外, 不恒等于零的解析函数的零点是孤立的.

## 5. 解析函数在无穷孤立奇点的性质

如果函数 $f(z)$ 在无穷远点的去心邻域 $R < |z| < +\infty$ 内解析，则称点 $\infty$ 为 $f(z)$ 的孤立奇点.

(1) 当 $\xi = 0$ 是 $F(\xi) = f\left(\frac{1}{\xi}\right)$ 的可去奇点， $m$ 级极点、本性奇点时，相应地称 $z = \infty$ 是 $f(z)$ 的可去奇点， $m$ 级极点及本性奇点.

(2) $z = \infty$ 为可去奇点的判定：

a. $f(z)$ 在 $\infty$ 点去心邻域 $R < |z| < +\infty$ 内的洛朗展开式为 $f(z) = c_{0} + c_{-1}z^{-1} + \cdots + c_{-n}z^{-1} + \cdots$ 

b. $\lim_{z\to\infty}f(z)=a\quad(\neq\infty)$ . 

c. 存在 $r > 0$ ，使 $f(z)$ 于 $r < |z| < \infty$ 内有界.

(3) $z = \infty$ 为 $f(z)$ 的 $m$ 级极点的判定：

a. $f(z)$ 在 $\infty$ 点去心邻域 $R < |z| < +\infty$ 内的洛朗展开式为 $f(z) = c_{m} z^{m} + \cdots + c_{1} z + c_{0} + \cdots + c_{-n} (z - z_{0})^{-n} + \cdots, (c_{m} \neq 0)$ 

b. $\lim_{z\to\infty}f(z)=\infty$ （不能确定极点的级数）.

c. $g(z) = \frac{1}{f(z)}$ 以 $z = \infty$ 为 $m$ 级零点.

(4) $z = \infty$ 为 $f(z)$ 的本性奇点的判定：

a. $f(z)$ 在 $\infty$ 点洛朗展开式中含有无穷多的正幂项.

b. $\lim_{z\to\infty}f(z)$ 不存在.

## § 5.2 留数

## 1. 留数的定义及其计算规则

若 $z_0$ 为 $f(z)$ 的有限孤立奇点，则积分 $\frac{1}{2\pi\mathrm{i}}\oint_{c}f(z)\mathrm{d}z$ 定义为函数 $f(z)$ 在 $z_0$ 的留数，记为 $\operatorname{Res}[f(z), z_0]$ ，由(5.1)式 $\operatorname{Res}[f(z), z_0] = c_{-1}$ ，其中 $c$ 为 $z_0$ 的去心邻域内且绕 $z_0$ 的任何一条正向简单闭曲线。

若 $z = \infty$ 为 $f(z)$ 的孤立奇点，则 $f(z)$ 在 $z = \infty$ 的留数定义为 $\operatorname{Res}[f(z),\infty ] = -\frac{1}{2\pi\mathrm{i}}\oint_{c}f(z)\mathrm{d}z = -c_{-1}$ ，其中 $c$ 为 $z = \infty$ 的去心邻域内且绕原点的任何一条正向简单闭曲线，计算留数最基本的方法就是求洛朗展开式中负幂项 $c_{-1}(z - z_0)^{-1}$ 的系数 $c_{-1}$ ，特别当 $z_0$ 是 $f(z)$ 的本性奇点或孤立奇点类型不清楚时，只能用这一方法求留数。但是如果知道奇点 $z_0$ 的类型，那么有如下规则与公式。

(1) 当 $z_{0}$ 为 $f(z)$ 的可去奇点时, $\operatorname{Res}[f(z), z_{0}] = 0$ .

(2) 当 $z_0$ 为 $f(z)$ 的极点时, 可用如下公式计算留数:

a. 若 $z_0$ 为 $f(z)$ 的 $m$ 级极点，则

$$
\operatorname{Res} [ f (z), z _ {0} ] = \frac {1}{(m - 1) !} \lim _ {z \rightarrow z _ {0}} \frac {\mathrm{d} ^ {m - 1}}{\mathrm{d} z ^ {m - 1}} [ (z - z _ {0}) ^ {m} f (z) ]
$$

b. 设 $f(z) = \frac{P(z)}{Q(z)}, P(z)$ 及 $Q(z)$ 都在 $z_0$ 点解析，若 $P(z_0) \neq 0, Q(z_0) = 0, Q'(z_0) \neq 0$ 则。 $z_0$ 为 $f(z)$ 的一级极点，且有

$$
\operatorname{Res} [ f (z), z _ {0} ] = \frac {P (z _ {0})}{Q ^ {\prime} (z _ {0})}
$$

(3) 若 $z = \infty$ 为 $f(z)$ 的孤立奇点，则可用公式及定理求留数.

$$
\text { a. } \operatorname{Res} [ f (z), \infty ] = - \operatorname{Res} \left[ f \left(\frac {1}{z}\right) \frac {1}{z ^ {2}}, 0 \right].
$$

b. 若 $f(z)$ 在扩充复平面上只有有限个孤立奇点 $z_{k}(k=1,\cdots,n)$ ，则 $f(z)$ 在所有奇点（包括 $\infty$ 点）的留数之和为零，即

$$
\sum_ {k = 1} ^ {n} \operatorname{Res} [ f (z), z _ {k} ] + \operatorname{Res} [ f (z), \infty ] = 0
$$

## 2. 留数基本定理

设 c 是一条正向的简单闭曲线, 若函数 $f(z)$ 在 c 上及 c 的内部 D 除去有限个孤立奇点 $z_{1}, z_{2}, \cdots, z_{n}$ 外处处解析, 那么

$$
\oint_ {c} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ f (z), z _ {k} ]
$$

## § 5.3 留数在定积分计算中的应用

利用留数计算积分,在某些情况下十分有效,特别当被积函数的原函数不易求得以及广义积分计算时更显其突出的作用.利用复积分计算实积分,要点是选择适当的路径及函数将它转化为沿闭路的积分,再利用留数定理.

1. 形如 $\int_0^{2\pi} R(\sin \theta, \cos \theta) \mathrm{d}\theta$ 的积分

这里 $R(\sin \theta, \cos \theta)$ 为 $\sin \theta$ 和 $\cos \theta$ 的有理函数，而且在积分区间上有界。通过作变换 $z = \mathrm{e}^{\mathrm{i}\theta}(0 \leqslant \theta \leqslant 2\pi)$ 将此类积分转化为单位圆周上的复积分得

$$
\int_ {0} ^ {2 \pi} R (\sin \theta , \cos \theta) \mathrm{d} \theta = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ f (z), z _ {k} ]
$$

其中 $z_{k}(k=1,2,\cdots,n)$ 为函数

$$
f (z) = \frac {1}{i z} R \left[ \frac {1}{2 i} \left(z - \frac {1}{z}\right), \frac {1}{2} \left(z + \frac {1}{z}\right) \right]
$$

在 $|z| < 1$ 内的所有孤立奇点.

## 2. 形如 $\int_{-\infty}^{+\infty} R(x) \mathrm{d}x$ 的积分

这里被积函数 $R(x)$ 是 $x$ 的有理函数，

$$
R (x) = \frac {P (x)}{Q (x)} = \frac {x ^ {n} + a _ {1} x ^ {n - 1} + \cdots + a _ {n}}{x ^ {m} + b _ {1} x ^ {m - 1} + \cdots + b _ {m}}, \quad m - n \geqslant 2
$$

$R(x)$ 在实轴上无奇点.

解题思路: 引入辅助线 $c_{R}: z = Re^{i\theta}, 0 \leqslant \theta \leqslant \pi.$ 同 $[-R, R]$ 构成围线 $c = C_{R} \cup [-R, R]$ 且半径 R 充分大的闭路，使 $R(z)$ 在上半平面内的所有孤立奇点 $z_{1}, z_{2}, \cdots, z_{n}$ 均在 c 内，由留数定理得 $\int_{-R}^{R} R(x) \, dx + \int_{c_{R}} R(z) \, dz = 2\pi i \sum_{k=1}^{n} \operatorname{Res}[R(z), z_{k}]$ ，其中 $\sum_{k=1}^{n} \operatorname{Res}[R(z), z_{k}]$ 是 $R(z)$ 在 c 内部有限个奇点处的留数和。由于 $\lim_{R \to \infty} \int_{c_{R}} R(z) \, dz = 0$ ，则两边取极限，就能得到所求广义积分值。即

$$
\int_ {- \infty} ^ {+ \infty} R (x) \mathrm{d} x = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ R (z), z _ {k} ]
$$

其中， $z_{k}$ 为 $R(z)$ 在上半平面的奇点.

3. 形如 $\int_{-\infty}^{+\infty} R(x) \mathrm{e}^{\mathrm{i}\alpha x} \mathrm{d}x$ ( $\alpha > 0$ ) 的积分

这里 $R(x)$ 是 x 的有理函数, $R(x)=\frac{x^{n}+a_{1}x^{n-1}+\cdots+a_{n}}{x^{m}+b_{1}x^{m-1}+\cdots+b_{m}}, m-n\geqslant1,$ $R(x)$ 在实轴上无奇点.

解题思路: 同类型 2, 仅被积函数为 $R(x)e^{iax}$ , 得

$$
\int_ {- \infty} ^ {+ \infty} R (x) \mathrm{e} ^ {\mathrm{i} a x} \mathrm{d} x = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} a z}, z _ {k} ]
$$

其中 $z_{k}(k=1,2,\cdots,n)$ 为 $R(z)$ 在上半平面的全部孤立奇点.

4. 形如 $\int_{-\infty}^{+\infty} R(x) e^{i\alpha x} dx$ ( $\alpha > 0$ ) 的积分

这里 $R(x)$ 是 $x$ 的有理函数

$$
R (x) = \frac {x ^ {n} + a _ {1} x ^ {n - 1} + \cdots + a _ {n}}{x ^ {m} + b _ {1} x ^ {m - 1} + \cdots + b _ {m}}, m - n \geqslant 1
$$

$R(z)$ 在实轴上只有有限个一级极点.

公式

$$
\int_ {- \infty} ^ {+ \infty} R (x) \mathrm{e} ^ {\mathrm{i} a x} \mathrm{d} x = \pi \mathrm{i} \sum_ {k = 1} ^ {p} \operatorname{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} a z}, x _ {k} ] + 2 \pi \mathrm{i} \sum_ {k = 1} ^ {q} \operatorname{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} a z}, z _ {k} ]
$$

其中 $x_{k}(k=1,\cdots,p)$ 为 $R(z)$ 在实轴上的一级极点， $z_{k}(k=1,\cdots,q)$ 为 $R(z)$ 在上半平面内的孤立奇点.

## § 5.4 辐角原理与路西定理

## 1. 对数留数

积分 $\frac{1}{2\pi\mathrm{i}}\oint_{c}\frac{f'(z)}{f(z)}\mathrm{d}z$ 称为函数 $f(z)$ 关于曲线 $c$ 的对数留数，它是 $f(z)$ 的对数 $\ln f(z)$ 的导数 $\frac{f'(z)}{f(z)}$ 在 $c$ 内孤立奇点处留数的代数和.

$\frac{f'(z)}{f(z)}$ 的留数有如下计算规则：

(1) 若 $f(z)$ 在 $z = z_0$ 的邻域内解析, $z_0$ 为 $f(z)$ 的 $n$ 级零点, 则 $z_0$ 为 $\frac{f'(z)}{f(z)}$ 的一级极点, 且有 $\operatorname{Res}\left[\frac{f'(z)}{f(z)}, z_0\right] = n$ .

(2) 若 $z = z_0$ 是 $f(z)$ 的 $m$ 级极点, 则 $z = z_0$ 是 $\frac{f'(z)}{f(z)}$ 的一级极点, 且有 $\operatorname{Res}\left[\frac{f'(z)}{f(z)}, z_0\right] = m$ .

对数留数定理: 若函数 $f(z)$ 在简单闭曲线 c 上解析且不为零, 在 c 的内部除去有限个极点以外也处处解析, 则

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = Z - P
$$

其中 $Z$ 为 $f(z)$ 在 $c$ 内零点的总个数， $P$ 为 $f(z)$ 在 $c$ 内极点的总个数，且 $c$ 取正向，在计算零点与极点的个数时， $m$ 级零点(极点)算作 $m$ 个零点(或极点).

## 2. 辐角原理与路西定理

(1) 辐角原理: 若 $f(z)$ 在简单闭曲线 c 上及 c 的内部解析, 且在 c 上不等于

$$
\lim _ {z \rightarrow 0} \left(\cot z - \frac {1}{z}\right) = \lim _ {z \rightarrow 0} \frac {z \cos z - \sin z}{z \sin z} = \lim _ {z \rightarrow 0} \frac {- \frac {1}{3} z ^ {3} + \frac {1}{3 0} z ^ {5} - \cdots}{z (z - z ^ {3} / 3 ! + \cdots)} = 0
$$

所以 z=0 是 $f(z)$ 的可去奇点. 而 $z_{k}=k\pi$ 是 $f(z)$ 的一级极点 $(k=\pm1,\pm2,\cdots)$ . 又 $z=\infty$ 是极点 $z_{k}=k\pi$ 当 $k\to\infty$ 时的极限点, 故 $z=\infty$ 不是 $f(z)$ 的孤立奇点.

(4) $z = 0$ 与 $z = \infty$ 为 $f(z)$ 的孤立奇点，而函数 $f(z) = \frac{1}{z^2} +\frac{1}{z^3}$ 就是 $f(z)$ 在 $0 <   |z| <   + \infty$ 内的洛朗展开式，由可去奇点及极点的定义可知， $z = 0$ 是 $f(z)$ 的三级极点， $z = \infty$ 为 $f(z)$ 的可去奇点.

(5) $z = 0$ 与 $z = \infty$ 为 $f(z)$ 的孤立奇点.

解法1 求 $f(z)$ 在 $0 < |z| < +\infty$ 内的洛朗展开式：

$$
\begin{array}{r l} f (z) & = \frac {\sin z - z}{z ^ {3}} = \frac {1}{z ^ {3}} \left[ \left(z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \frac {z ^ {7}}{7 !} + \dots\right) - z \right] \\ & = - \frac {1}{3 !} + \frac {z ^ {2}}{5 !} - \frac {z ^ {4}}{7 !} + \frac {z ^ {6}}{9 !} - \dots \end{array}
$$

由孤立奇点的定义知 z=0 为 $f(z)$ 的可去奇点， $z=\infty$ 为 $f(z)$ 的本性奇点.

解法 2 利用极限来作.

$$
\lim _ {z \rightarrow 0} \frac {\sin z - z}{z ^ {3}} = \lim _ {z \rightarrow 0} \frac {\cos z - 1}{3 z ^ {2}} = \lim _ {z \rightarrow 0} \frac {- \sin z}{6 z} = - \frac {1}{6} (\neq \infty)
$$

由此知 z=0 为 $f(z)$ 的可去奇点.

$\lim_{z \to \infty} \frac{\sin z - z}{z^3}$ 不存在，故 $z = \infty$ 为 $f(z)$ 的本性奇点.

(6) 设 $\omega = \tan \frac{1}{z}$ , 则 $f(z) = \mathrm{e}^{\omega}$ , 由 $\cos \frac{1}{z} = 0$ 知

$$
z _ {k} = \frac {1}{\left(k + \frac {1}{2}\right) \pi} (k = 0, \pm 1, \dots)
$$

为 $\omega = \tan \frac{1}{z}$ 的一级极点. 而 $f(z) = \mathrm{e}^{\omega}$ 仅有惟一奇点 $z = \infty$ 且为本性奇点, 又 $\lim_{z \to z_k} \tan \frac{1'}{z} = \infty$ , 所以

$$
z _ {k} = \frac {1}{\left(k + \frac {1}{2}\right) \pi} (k = 0, \pm 1, \dots)
$$

都是 $f(z)$ 的本性奇点. 当 $z = \infty$ 时, 由 $\lim_{z \to \infty} f(z) = \lim_{z \to \infty} \mathrm{e}^{\tan \frac{1}{z}} = 1 \neq \infty$ , 故 $z = \infty$ 为 $f(z)$ 的可去奇点.

例5.2 指出下列函数 $f(z)$ 在无穷远点的性质.

(1) $\tan z$ ; (2) $\ln \frac{z - 1}{z - 2}$ ; (3) $\frac{z^2 + 1}{e^z}$ . 

分析 对任何函数 $f(z)$ 来说，只要在距原点不论多么远处仍有 $f(z)$ 的解析

点，则 $z = \infty$ 都是 $f(z)$ 的奇点，若是孤立奇点，则可根据特征判定类型.

解 (1) $z_{k} = \left(k + \frac{1}{2}\right)\pi$ ( $k = 0, \pm 1, \pm 2, \dots$ ) 是 $\cos z$ 的一级零点，故由零点与极点的关系，知 $z_{k} = \left(k + \frac{1}{2}\right)\pi$ ( $k = 0, \pm 1, \dots$ ) 为 $f(z)$ 的一级极点。当 $k \to \infty$ 时， $z_{k} \to \infty$ ，所以 $z = \infty$ 为极点的极限点，不是孤立奇点。

(2) 函数 $\ln \frac{z - 1}{z - 2}$ 在全平面上除去 $z = 1, z = 2$ 及它们连成的线段外，单值解析，而 $\lim_{z \to \infty} \ln \frac{z - 1}{z - 2} = 0$ . 故 $z = \infty$ 为 $f(z)$ 的可去奇点.

(3) 函数 $f(z)$ 在 $R < |z| < +\infty$ 内的洛朗展开式为 $f(z)=(z^{2}+1)e^{-z}=(z^{2}+1)\left(1-z+\frac{z^{2}}{2!}-\frac{z^{3}}{3!}+\cdots\right)$ 

故 $z = \infty$ 为 $f(z)$ 的本性奇点.

例5.3 求下列函数 $f(z)$ 在孤立奇点(不考虑无穷远点)的留数：(1) $\frac{\tan(z - 1)}{z - 1}$ ; (2) $\frac{3z + 2}{z^2(z + 2)}$ ; (3) $\cot^2 z$ .

分析 计算函数在孤立奇点的留数,首先判别有限孤立奇点的类型.然后根据类型选用不同的计算规则和方法,求出留数.

解 (1) 首先由 $f(z) = \frac{\tan(z - 1)}{z - 1} = \frac{\sin(z - 1)}{(z - 1)\cos(z - 1)}$ 知 $z = 1$ 是 $f(z)$ 的可去奇点. $z_n = 1 + \frac{2n + 1}{2}\pi \quad (n = 0, \pm 1, \dots)$ 是 $f(z)$ 的一级极点. 由 $z = 1$ 是 $f(z)$ 的可去奇点, 故 $f(z)$ 在 $z = 1$ 的留数为零, 即

$$
\begin{array}{r l} & {\mathrm{Res} \Big [ \frac {\tan (z - 1)}{z - 1}, 1 \Big ] = 0} \\ & {\mathrm{Res} \Big [ \frac {\tan (z - 1)}{z - 1}, 1 + \frac {2 n + 1}{2} \pi \Big ] = \lim _ {z \to z _ {n}} (z - z _ {n})   \frac {\sin (z - 1)}{(z - 1) \cos (z - 1)}} \\ & {= \lim _ {z \to z _ {n}} \frac {\sin (z - 1)}{z - 1} \cdot \frac {z - z _ {n}}{\cos (z - 1)} = \frac {\sin [ (2 n + 1) \pi / 2 ]}{(2 n + 1) \pi / 2} \cdot \lim _ {z \to z _ {n}} \frac {z - z _ {n}}{\cos (z - 1)}} \\ & {\xlongequal {\text {洛比达}} \frac {\sin [ (2 n + 1) \pi / 2 ]}{(2 n + 1) \pi / 2} \cdot \frac {- 1}{\sin [ (2 n + 1) \pi / 2 ]} = \frac {- 2}{(2 n + 1) \pi}} \end{array}
$$

(2) $z = 0$ 是 $f(z)$ 的二级极点， $z = -2$ 是 $f(z)$ 的一级极点.

解法1 用留数定义求 $\operatorname{Res}[f(z), z_0] = \frac{1}{2\pi\mathrm{i}} \oint_c f(z) \, \mathrm{d}z$ (其中 $c$ 内仅有一奇点 $z_0$ ).

$$
\mathrm{Res} [ f (z), - 2 ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {c _ {1}} \frac {3 z + 2}{z ^ {2} (z + 2)} \mathrm{d} z \stackrel {\text {柯积}} {=} \frac {3 z + 2}{z ^ {2}} \Big | _ {z = - 2} = - 1
$$

$$
\mathrm{Res} [ f (z), 0 ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {c _ {2}} \frac {3 z + 2}{z ^ {2} (z + 2)} \mathrm{d} z \xlongequal {\text {高阶导数}} \frac {1}{(2 - 1) !} \Big [ \frac {3 z + 2}{z + 2} \Big ] _ {z = 0} ^ {\prime}
$$

$$
= \left. \frac {4}{(z + 2) ^ {2}} \right| _ {z = 0} = 1
$$

解法 2 用极点处留数计算公式得

$$
\operatorname{Res} [ f (z), - 2 ] = \lim _ {z \rightarrow - 2} (z + 2) \cdot f (z) = \lim _ {z \rightarrow - 2} \frac {3 z + 2}{z ^ {2}} = - 1
$$

$$
\operatorname{Res} [ f (z), 0 ] = \frac {1}{(2 - 1) !} \lim _ {z \rightarrow 0} \frac {\mathrm{d}}{\mathrm{d} z} [ z ^ {2} \cdot f (z) ] = \lim _ {z \rightarrow 0} \frac {4}{(z + 2) ^ {2}} = 1
$$

解法3 用洛朗展开式求系数 $c_{-1}$ , 将 $f(z)$ 在 $0 < |z + 2| < 2$ 内展开成洛朗级数

$$
\begin{array}{r l} f (z) & = \frac {3}{[ (z + 2) - 2 ] ^ {2}} - \frac {4}{(z + 2) [ (z + 2) - 2 ] ^ {2}} \\ & = \frac {3}{4} \frac {1}{[ 1 - (z + 2) / 2 ] ^ {2}} - \frac {4}{4 (z + 2)} \cdot \frac {1}{[ 1 - (z + 2) / 2 ] ^ {2}} \\ & = \frac {3}{4} \left[ 1 + \frac {z + 2}{2} + \left(\frac {z + 2}{2}\right) ^ {2} + \dots \right] ^ {2} - \frac {1}{z + 2} \left[ 1 + \frac {z + 2}{2} + \left(\frac {z + 2}{2}\right) ^ {2} + \dots \right] ^ {2} \\ & = \frac {3}{4} [ 1 + (z + 2) + \dots ] - \frac {1}{z + 2} [ 1 + (z + 2) + \dots ] \\ & = \frac {- 1}{z + 2} - \frac {1}{4} + \dots \end{array}
$$

故

$$
\operatorname{Res} [ f (z), - 2 ] = c _ {- 1} = - 1
$$

将 $f(z)$ 在 $0 < |z| < 2$ 内展开成洛朗级数，

$$
\begin{array}{r l} f (z) & = \frac {1}{z ^ {2}} \left(3 - \frac {4}{z + 2}\right) = \frac {1}{z ^ {2}} \left[ 3 - \frac {4}{2 \left(1 + \frac {z}{2}\right)} \right] \\ & = \frac {1}{z ^ {2}} \left[ 3 - 2 \left(1 - \frac {z}{2} + \frac {z ^ {2}}{4} - \frac {z ^ {3}}{8} + \dots\right) \right] \\ & = \frac {1}{z ^ {2}} + \frac {1}{z} - \frac {1}{2} + \dots \end{array}
$$

故 $\operatorname{Res}[f(z), 0] = c_{-1} = 1$ .

(3) $z_{k} = k\pi (k = 0, \pm 1, \dots)$ 是 $\sin z$ 的二级零点，故 $z_{k} = k\pi (k = 0, \pm 1, \dots)$ 是 $f(z)$ 的二级极点，由于 $\cot^2(z)$ 是 $z$ 的偶函数，故其洛朗展开式中奇次幂项的系数为零，所以 $\operatorname{Res}[f(z), z_k] = c_{-1} = 0$ .

例 5.4 利用留数计算下列积分：

(1) $\oint_{|z|=R} \frac{z^2}{\mathrm{e}^{2\pi i z^3}-1} \mathrm{d}z, n < R^3 < n+1, n$ 为正整数；

(2) $\oint_{|z|=1} \frac{2\mathrm{id}z}{z^2 + 2az + 1} (a > 1)$ ; 

(3) $\oint_{|z|=1} z^{3} \sin^{5} \frac{1}{z} dz$ . 

分析 利用留数定理计算复积分,一般先求出被积函数在积分路径内部的孤立奇点,判断类型,计算出奇点处的留数,应用留数基本定理便可得到所求的积分值.同时,可用扩充复平面上全部孤立奇点留数之和为零来求.

解（1）被积函数 $f(z) = \frac{z^2}{\mathrm{e}^{2\pi z^3} - 1}$ 在 $|z| = R$ 内的孤立奇点为 $z = 0$ ，以及方程 $z^3 = k (k = \pm 1, \pm 2, \dots, \pm n)$ 的根 $z_k$ 共 $6n$ 个，这 $6n + 1$ 个孤立奇点均为 $f(z)$ 的一级极点，由公式有

$$
\operatorname{Res} [ f (z), 0 ] = \lim _ {z \rightarrow 0} z \cdot f (z) = \lim _ {z \rightarrow 0} \frac {z ^ {3}}{\mathrm{e} ^ {2 \pi \mathrm{i} z ^ {3}} - 1} = \frac {1}{2 \pi \mathrm{i}}
$$

$$
\operatorname{Res} [ f (z), z _ {k} ] = \frac {z ^ {2}}{\left(\mathrm{e} ^ {2 \pi \mathrm{i} z ^ {3}} - 1\right) ^ {\prime}} \Big | _ {z = z _ {k}} = \frac {1}{6 \pi \mathrm{i} \mathrm{e} ^ {2 \pi \mathrm{i} z _ {k} ^ {3}}} = \frac {1}{6 \pi \mathrm{i}}
$$

故由留数基本定理知

$$
\oint_ {| z | = R} \frac {z ^ {2}}{\mathrm{e} ^ {2 \pi \mathrm{i} z ^ {3}} - 1} \mathrm{d} z = 2 \pi \mathrm{i} \left\{\frac {1}{2 \pi \mathrm{i}} + 6 n \cdot \frac {1}{6 \pi \mathrm{i}} = 2 n + 1 \right\}
$$

(2) 被积函数 $f(z) = \frac{2\mathrm{i}}{z^2 + 2az + 1}$ 有两个一级极点 $z_1 = -a + \sqrt{a^2 - 1}, z_2 = -a - \sqrt{a^2 - 1}$ ，因 $a > 1$ ，故仅有 $z_1 = -a + \sqrt{a^2 - 1}$ 在 $|z| = 1$ 内，由留数公式有

$$
\operatorname{Res} [ f (z), - a + \sqrt {a ^ {2} - 1} ] = \frac {2 \mathrm{i}}{2 z + 2 a} \Big | _ {z = - a + \sqrt {a ^ {2} - 1}} = \frac {\mathrm{i}}{\sqrt {a ^ {2} - 1}}
$$

故

$$
\oint_ {| z | = 1} \frac {2 \mathrm{i}}{z ^ {2} + 2 a z + 1} \mathrm{d} z = 2 \pi \mathrm{i} \cdot \frac {\mathrm{i}}{\sqrt {a ^ {2} - 1}} = - \frac {2 \pi}{\sqrt {a ^ {2} - 1}}
$$

(3) 被积函数 $f(z) = z^3 \sin^5 \frac{1}{z}$ 有奇点 $z = 0$ ，且在 $0 < |z| < +\infty$ 内的洛朗展开式为

$$
\sin \frac {1}{z} = \frac {1}{z} - \frac {1}{3 !} \cdot \frac {1}{z ^ {3}} + \frac {1}{5 !} \cdot \frac {1}{z ^ {5}} - \dots
$$

$$
\sin^ {5} \frac {1}{z} = \frac {1}{z ^ {5}} - \frac {1}{3 !} \frac {1}{z ^ {7}} + \dots
$$

$$
z ^ {3} \cdot \sin^ {5} \frac {1}{z} = \frac {1}{z ^ {2}} - \frac {1}{3 !} \cdot \frac {1}{z ^ {4}} + \dots
$$

所以

$$
\operatorname{Res} \left[ z ^ {3} \cdot \sin^ {5} \frac {1}{z}, 0 \right] = c _ {- 1} = 0
$$

故由留数基本定理有

$$
\oint_ {| z | = 1} z ^ {3} \cdot \sin^ {5} \frac {1}{z} \mathrm{d} z = 2 \pi \mathrm{i} c _ {- 1} = 0
$$

例5.5 计算下列各积分， $c$ 为正向圆周：

(1) $\oint_{c} \frac{z'^3}{(z^2 + 2)^3 (z^2 - 1)^4} \mathrm{d}z, \quad c: |z| = 3;$ 

(2) $\oint_{c} \frac{\mathrm{d}z}{(z - 3)(z^5 - 1)}, c: |z| = 2;$ 

(3) $\oint_{c} \frac{1}{\mathrm{e}^{\frac{1}{z}} - 1} \mathrm{d}z, \quad c: |z| = 1.$ 

分析 利用留数定理计算复积分时,若积分路径内部孤立奇点处的留数计算比较困难时,可由留数和为零知,将其转化为被积函数在积分路径外部孤立奇点处的留数来计算.

解（1）被积函数 $f(z) = \frac{z^{13}}{(z^2 + 2)^3 (z^2 - 1)^4}$ 在 $|z| = 3$ 内，以 $z = \pm 1$ 为4级极点，以 $z = \pm \sqrt{2}\mathrm{i}$ 为其3级极点。由于极点级数较高，故利用留数公式计算较麻烦，但 $f(z)$ 在 $|z| = 3$ 外仅以 $z = \infty$ 为孤立奇点，且

$$
\begin{array}{r l} \operatorname{Res} [ f (z), \infty ] & = - \operatorname{Res} \left[ \frac {1}{z ^ {2}} \cdot f \left(\frac {1}{z}\right), 0 \right] \\ & = - \operatorname{Res} \left[ \frac {1}{z (1 + 2 z ^ {2}) ^ {3} (1 - z ^ {2}) ^ {4}}, 0 \right] = - 1 \end{array}
$$

故由留数之和为零及留数基本定理知

$$
\oint_ {| z | = 3} \frac {z ^ {1 3}}{(z ^ {2} + 2) ^ {3} (z ^ {2} - 1) ^ {4}} \mathrm{d} z = - 2 \pi \mathrm{iRes} [ f (z), \infty ] = 2 \pi \mathrm{i}
$$

(2) 被积函数 $f(z) = \frac{1}{(z - 3)(z^5 - 1)}$ 在 $|z| = 2$ 内有一级极点. $z_k = e^{\frac{2k\pi i}{5}}$ , $(k = 0,1,2,3,4)$ , 若逐个求留数较烦, 故由留数之和等于零, 则转求 $z = \infty$ 及 $z = 3$ 处留数.

$$
\begin{array}{r l} \mathrm{Res} [ f (z), \infty ] & = - \mathrm{Res} \left[ \frac {1}{z ^ {2}} f \left(\frac {1}{z}\right), 0 \right] \\ & = - \mathrm{Res} \left[ \frac {z ^ {4}}{(1 - 3 z) (1 - z ^ {5})}, 0 \right] = 0 \end{array}
$$

$z = 3$ 是 $f(z)$ 的一级极点，所以

$$
\operatorname{Res} [ f (z), 3 ] = \lim _ {z \rightarrow 3} \frac {1}{z ^ {5} - 1} = \frac {1}{2 4 2}
$$

由留数基本定理知

$$
\begin{array}{r l} \oint_ {| z | = 2} \frac {\mathrm{d} z}{(z - 3) (z ^ {5} - 1)} & = - 2 \pi \mathrm{i} \left\{\operatorname{Res} [ f (z), \infty ] + \operatorname{Res} [ f (z), 3 ] \right\} \\ & = - 2 \pi \mathrm{i} \left[ 0 + \frac {1}{2 4 2} \right] = - \frac {\pi \mathrm{i}}{| z |} \end{array}
$$

括号内的积分是熟悉的积分类型,可以用留数定理计算之.

解 令 $z = \mathrm{e}^{\mathrm{i}\theta}$ , 则 $\mathrm{d}\theta = \frac{\mathrm{d}z}{iz}, \cos \theta = \frac{z^2 + 1}{2z}$ , 故

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{1 - 2 a \cos \theta + a ^ {2}} & = \oint_ {| z | = 1} \frac {1}{1 - 2 a \frac {z ^ {2} + 1}{2 z} + a ^ {2}} \frac {\mathrm{d} z}{\mathrm{i} z} \\ & = \frac {1}{2} \oint_ {| z | = 1} \frac {1}{(z - a) (1 - a z)} \mathrm{d} z \\ & = \frac {1}{\mathrm{i}} \cdot 2 \pi \mathrm{iRes} \left[ \frac {1}{(z - a) (1 - a z)}, a \right] = \frac {2 \pi}{1 - a ^ {2}} \end{array}
$$

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {\cos 6 \theta}{1 - 2 a \cos \theta + a ^ {2}} \mathrm{d} \theta & = \int_ {0} ^ {2 \pi} \frac {\cos 6 \theta}{1 - 2 a \cos \theta + a ^ {2}} \mathrm{d} \theta + \mathrm{i} \int_ {- \pi} ^ {\pi} \frac {\sin 6 \theta}{1 - 2 a \cos \theta + a ^ {2}} \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {6 \mathrm{i} \theta}}{1 - 2 a \cos \theta + a ^ {2}} \mathrm{d} \theta = \frac {1}{\mathrm{i}} \oint_ {| z | = 1} \frac {z ^ {6}}{(z - a) (1 - a z)} \mathrm{d} z \\ & = \frac {1}{\mathrm{i}} \cdot 2 \pi \mathrm{iRes} \left[ \frac {z ^ {6}}{(z - a) (1 - a z)}, a \right] = \frac {2 \pi a ^ {6}}{1 - a ^ {2}} \end{array}
$$

故

$$
I = \int_ {0} ^ {\pi} \frac {(\sin 3 \theta) ^ {2}}{1 - 2 a \cos \theta + a ^ {2}} d \theta = \frac {1}{4} \left\{\frac {2 \pi}{1 - a ^ {2}} - \frac {2 \pi a ^ {6}}{1 - a ^ {2}} \right\} = \frac {\pi (1 - a ^ {6})}{2 (1 - a ^ {2})}
$$

例5.8 计算积分 $\int_0^{+\infty}\frac{x\sin mx}{(x^2 + a^2)^2}\mathrm{d}x$ （ $m > 0,a > 0)$ 

分析 $\frac{x}{(x^2 + a^2)^2}$ 是奇函数， $\sin mx$ 是奇函数，则 $\frac{x\sin mx}{(x^2 + a^2)^2}$ 为偶函数，故 $\int_{0}^{+\infty} \frac{x\sin mx}{(x^2 + a^2)^2} \mathrm{d}x = \frac{1}{2} \int_{-\infty}^{+\infty} \frac{x\sin mx}{(x^2 + a^2)^2} \mathrm{d}x = \frac{1}{2} \operatorname{Im}\left[\int_{-\infty}^{+\infty} \frac{x}{(x^2 + a^2)^2} \mathrm{e}^{\mathrm{i}mx} \mathrm{d}x\right]$ 

解 由题知 $f(z) = \frac{z}{(z^2 + a^2)^2} \mathrm{e}^{\mathrm{i}mz}$ 有两个二级极点，其中仅有 $z = ai$ 在上半平面.且

$$
\operatorname{Res} [ f (z), a \mathrm{i} ] = \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {z}{(z + a \mathrm{i}) ^ {2}} \cdot \mathrm{e} ^ {\mathrm{i} m z} \right] _ {z = a \mathrm{i}} = \frac {m}{4 a} \mathrm{e} ^ {- m a}
$$

故有

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {x \sin m x}{(x ^ {2} + a ^ {2}) ^ {2}} \mathrm{d} x & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x \sin m x}{(x ^ {2} + a ^ {2}) ^ {2}} \mathrm{d} x = \frac {1}{2} \operatorname{Im} \left[ \int_ {- \infty} ^ {+ \infty} \frac {x}{(x ^ {2} + a ^ {2}) ^ {2}} \mathrm{e} ^ {\mathrm{i} m x} \mathrm{d} x \right] \\ & = \frac {1}{2} \operatorname{Im} \left\{2 \pi \mathrm{iRes} [ f (z), a \mathrm{i} ] \right\} = \operatorname{Im} \left\{\pi \mathrm{i}, \frac {m}{4 n} \mathrm{e} ^ {- m a} \right\} = \frac {m \pi}{4 a} \mathrm{e} ^ {- m a} \end{array}
$$

例5.9 计算积分 $\oint_{|z|=4} \frac{z^9}{z^{10}-1} dz$ .

分析 利用对数留数定理计算积分

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {c} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = Z - P
$$

解 令 $f(z) = z^{10} - 1$ ，则 $f(z)$ 在 $|z| = 4$ 上解析且不等于零，又 $f(z)$ 在 $|z| = 4$ 的内部解析，且有10个零点，但没有极点，故有 $Z = 10, P = 0$ 故由公式有

$$
\begin{array}{r l} \oint_ {| z | = 4} \frac {z ^ {9}}{z ^ {1 0} - 1} \mathrm{d} z & = \frac {1}{1 0} \oint_ {| z | = 4} \frac {1 0 z ^ {9}}{z ^ {1 0} - 1} \mathrm{d} z \\ & = \frac {1}{1 0} \oint_ {| z | = 4} \frac {(z ^ {1 0} - 1) ^ {\prime}}{z ^ {1 0} - 1} \mathrm{d} z = \frac {1}{1 0} \cdot 2 \pi \mathrm{i} (1 0 - 0) = 2 \pi \mathrm{i} \end{array}
$$

例5.10 求方程 $z^2 + 2 - 3z = 0$ 在 $|z| = \frac{3}{2}$ 内根的个数.

解法1 用辐角原理, 因 $P = 0$ 故

$$
\begin{array}{l} Z = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = \frac {3}{2}} \frac {2 z - 3}{z ^ {2} - 3 z + 2} \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \oint \frac {2 z - 3}{(z - 1) (z - 2)} \mathrm{d} z \\ = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = \frac {3}{2}} \left[ \left(\frac {2 z - 3}{z - 2}\right) / (z - 1) \right] \mathrm{d} z = \left. \frac {2 z - 3}{z - 2} \right| _ {z = 1} = 1 \end{array}
$$

解法2 利用路西定理. 设 $f(z) = -3z + 2, g(z) = z^2, f(z), g(z)$ ，在 $|z| < \frac{3}{2}$ 内解析；在 $|z| = \frac{3}{2}$ 上， $|f(z)| \geqslant 3|z| - 2 = 2.5$ ，而 $|g(z)| = |z^2| = 2.25$ ，即 $|f(z)| > |g(z)|$ ，而 $f(z)$ 在 $|z| < \frac{3}{2}$ ，内仅有一根，由路西定理， $f(z) + g(z) = z^2 + 3z - 2$ 在 $|z| < \frac{3}{2}$ 也只有一个根，即 $Z = 1$ .

解法3 直接解方程, $z_{1} = 2, z_{2} = 1$ , 但 $z = 2$ 在 $|z| < \frac{3}{2}$ 外, 所以在 $|z| < \frac{3}{2}$ 内只有一根, 故 $Z = 1$ .

## 三、测试题

1. 单项选择题.

(1) 函数 $\frac{\cot\pi z}{2z-3}$ 在 $|z-i|=2$ 内的奇点个数为().  
A. 1; B. 2; C. 3; D. 4.

(2) 设函数 $f(z)$ 与 $g(z)$ 分别以 $z = a$ 为本性奇点与 $m$ 级极点，则 $z = a$ 为函数 $f(z)g(z)$ 的（）.
A. 可去奇点； B. 本性奇点； C. $m$ 级极点； D. 小于 $m$ 级的极点.

(3) 设 $f(z) = \frac{1}{z(z - 1)^3} = \frac{1}{(z - 1)^4} - \frac{1}{(z - 1)^5} + \frac{1}{(z - 1)^6} - \cdots$ 其中 $|z - 1| > 1$ ，则（）.

A. $z = 1$ 是 $f(z)$ 的本性奇点； B. $\operatorname{Res}[f(z), 1] = 0$ ; C. $z = 1$ 是 $f(z)$ 的三级极点； D. 以上全不正确.

(4) z=1 是 $e^{\frac{1}{z-1}}$ 的 ( ) .
A. 解析点； B. 可去奇点； C. 极点； D. 本性奇点.

(5) $z = \infty$ 是函数 $f(z) = \cot z - \frac{1}{z}$ 的（ ）.A.解析点； B.本性奇点； C.孤立奇点； D.非孤立奇点.

(6) 设 z=a 为解析函数 $f(z)$ 的 m 级零点，则 $\operatorname{Res}\left[\frac{f'(z)}{f(z)},a\right]=(\quad)$ .
A. m; B. -m; C. m-1; D. -(m-1).

(7) 若 $f(z)=\frac{1}{z\sin z}$ ，则 $\operatorname{Res}[f(z),k\pi]=(\quad)$ .
A. $\frac{1}{k\pi};$ B.0; C. $(-1)^{k}\frac{1}{k\pi};$ D. $(-1)^{k}.$ 

(8) 若 $f(z)=\frac{\mathrm{e}^{z}}{z^{2}+1}$ ，则 $\operatorname{Res}[f(z),i]=(\quad)$ .
A. $\frac{1}{2i};$ B. $\frac{ei}{2};$ C.0; D. $\frac{ei}{2i}.$ 

(9) 积分 $\oint_{|z|= \frac{3}{2}} \frac{z^{9}}{z^{10}-1} dz = (\quad)$ .
A. 0; B. $2\pi i$ ; C. 10; D. $\frac{\pi i}{5}$ .

(10) 积分 $\int_{0}^{\pi}\frac{\mathrm{d}\theta}{(a+\cos\theta)^{2}}=(\quad)$ .
A. $\frac{a\pi}{(a^{2}+1)^{\frac{3}{2}}}$ ; B. $\frac{\pi}{(a^{2}+1)^{\frac{3}{2}}}$ ; C. $\frac{a\pi}{(a^{2}-1)^{\frac{3}{2}}}$ ; D. $\frac{\pi}{(a^{2}-1)^{\frac{3}{2}}}$ 

(11) 积分 $\int_{0}^{+\infty}\frac{x\sin mx}{(x^{2}+a^{2})^{2}}dx(m>0,a>0)=()$ .
A. $\frac{m\pi}{4a}e^{-am}$ ; B. $\frac{\pi}{4a}e^{ma}$ ; C. $\frac{\dot{m}\pi}{4a}e^{m}$ ; D. $\frac{\pi}{4}e^{-am}$ .

(12) 方程 $kz^{4}=\sin z(k>2)$ 在 $|z|<1$ 内有（）.
A. 3 个根； B. 4 个根； C. 2 个根； D. 5 个根.

2. 填空题.

(1) 设 z=0 为函数 $f(z)=\frac{1}{z^{2}}+\frac{1}{z^{3}}$ 的 m 级极点，则 m= ____.

(2) 设 $z = \infty$ 为函数 $f(z) = \frac{z^7}{(z - 1)(1 - z^2)^2}$ 的 $m$ 级极点，则 $m =$ ____.

(3) $z = \infty$ 为函数 $f(z) = \frac{1}{(z^2 + i)^3}$ 的

(4) 设 $f(z) = \cot^2 z$ ，则 $\operatorname{Res}[f(z), k\pi] =$ ____.

(5) 设函数 $f(z)=\mathrm{e}^{\frac{1}{z-1}}$ ，则 $\operatorname{Res}[f(z),1]=$ ____.

(6) 设函数 $f(z)=\frac{z^{2}+1}{\mathrm{e}^{z}}$ ，则 $\operatorname{Res}[f(z),\infty]=$ ____.

(7) $\operatorname{Res}\left[\frac{\mathrm{e}^{\frac{1}{z}}}{1 - z}, 0\right] = \underline{\hspace{2cm}}$ . 

(8) 积分 $\oint_{|z|=1}\frac{\tan\pi z}{z^{3}}dz=$ ____.

(9) 积分 $\oint_{|z|=7}\frac{1+z}{1-\cos z}dz=$ ____.

(10) 积分 $\int_{0}^{\frac{\pi}{2}}\frac{1}{a^{2}+\cos^{2}\theta}d\theta(a>0)=$ ____.

(11) 积分 $\int_{0}^{+\infty}\frac{x^{2}}{2x^{4}+5x^{2}+2}dx=$ ____.

(12) 积分 $\int_{0}^{+\infty}\frac{\sin2x}{x(1+x^{2})}dx=$ ____.

3. 下列函数有哪些奇点？如果是极点，指出它们的级数。

(1) $\frac{\sin z}{z^3}$ ; (2) $\mathrm{e}^{\frac{1}{z - 1}}$ ; (3) $\frac{z}{(1 + z^2)(1 + \mathrm{e}^{\pi z})}$ ; (4) $\frac{1}{z^2(\mathrm{e}^2 - 1)}$ ; 

(5) $\frac{1}{\sin z^2}$ . 

4. 求下列函数 $f(z)$ 在孤立奇点(不考虑无穷远点)的留数.
(1) $\frac{z+1}{z^2-2z}$ ; (2) $\frac{1-e^{2z}}{z^4}$ ; (3) $\frac{1+z^4}{(z^2+1)^3}$ ; (4) $\frac{1}{z\sin z}$ ; (5) $\cos\frac{1}{1-z}$ .

5. 判定 $z = \infty$ 是下列各函数的什么奇点？并求出在点 $\infty$ 的留数.

(1) $\mathrm{e}^{\frac{1}{z^2}}$ ; (2) $\frac{2z}{3 + z^2}$ . 

6. 计算下列各积分(利用留数).

(1) $\oint_{|z| = \frac{3}{2}}\frac{\sin z}{z}\mathrm{d}z;$ (2) $\oint_{|z| = 1}\mathrm{e}^{-\frac{1}{z}}\cdot \sin \left(\frac{1}{z}\right)\mathrm{d}z;$ 

(3) $\oint_{|z| = \frac{1}{3}}\sin \frac{2}{z}\mathrm{d}z;$ (4) $\oint_{|z| = 1}\mathrm{e}^{\frac{a}{2}\left(z - \frac{1}{z}\right)}\mathrm{d}z.$ 

7. 计算下列各积分, c 为正向圆周.
(1) $\oint_{|z|=2}\frac{z^{5}}{1+z^{6}}dz;$ (2) $\oint_{|z|=2}\frac{z^{3}}{1+z}e^{\frac{1}{z}}dz.$ 

8. 试求下列各积分的值.
(1) $\int_{0}^{\pi}\frac{\mathrm{d}\theta}{(a+\cos\theta)^{2}}(a>1);$ (2) $\int_{0}^{+\infty}\frac{x^{2}}{1+x^{4}}dx;$ (3) $\int_{-\infty}^{+\infty}\frac{\cos x}{x^{2}+4x+5}dx;$ (4) $\int_{-\infty}^{+\infty}\frac{\sin x}{(x^{2}+4)(x-1)}dx.$ 

9. 利用对数留数定理计算下列积分.

(1) $\oint_{|z|=3} \frac{1}{z} dz$ ; (2) $\oint_{|z|=2} \frac{3z^2 + 1}{z(z^2 + 1)} dz$ ; (3) $\oint_{|z|=4} \frac{z + 1}{z^2 + 2z - 3} dz$ . 

## 四、测试题解答

1. 单项选择题.

(1) D. 函数 $\frac{\cot\pi z}{2z - 3} = \frac{\cos\pi z}{(2z - 3)\sin\pi z}$ 有 4 个奇点. 由 $\sin\pi z = 0$ , 知 $z = -1, 0$ , 1. 由 $2z - 3 = 0$ 知 $z = \frac{3}{2}$ . 故在 $|z - i| = 2$ 内有以上 4 个奇点.

(2) B. 由本性奇点和 $m$ 级极点的定义可知 $z = a$ 为 $f(z) \cdot g(z)$ 的本性奇点.

(3) C. $f(z) = \frac{1}{z(z - 1)^3}$ 在 $0 < |z - 1| < 1$ 内可展开为 $f(z) = \frac{1}{z(z - 1)^3} = \frac{1}{(z - 1)^3} \cdot \frac{1}{(z - 1) + 1} = \frac{1}{(z - 1)^3} \cdot \sum_{n=1}^{\infty} (-1)^n (z - 1)^n$ . 故由 $m$ 级极点定义知， $z = 1$ 为 $f(z)$ 的三阶极点.

(4) D. 令 $F(\xi) = \mathrm{e}^{\xi}, g(z) = \frac{1}{z - 1}$ , 则有展开式

$$
F (\xi) = \mathrm{e} ^ {\xi} = 1 + \frac {3}{1 !} + \frac {\xi^ {2}}{2 !} + \dots , | \xi | <   + \infty ,
$$

$$
g (z) = \frac {1}{z - 1} = - \frac {1}{1 - z} = - \sum_ {n = 0} ^ {\infty} z ^ {n}, | z | <   1,
$$

代入后可知， $z = 1$ 是本性奇点.

(5) D. 函数 $f(z) = \cot z - \frac{1}{z}$ 的极点由下知: $\sin z = 0$ 知 $z = k\pi (k = 0, \pm 1, \dots)$ . 它们以 $z = \infty$ 为极限点, 故 $z = \infty$ 为 $f(z) = \cot z - \frac{1}{z}$ 的非孤立奇点.

(6) B. 由 $\operatorname{Res}[f(z), z_0] = c_{-1}, \operatorname{Res}\left[\frac{f'(z)}{f(z)}, a\right] = -m$ .

(7) C. $f(z)=\frac{1}{z\sin z}$ 以 $z=k\pi(k=0,\pm1,\cdots)$ 为一级极点. 故由留数计算公式知 $\operatorname{Res}[f(z),k\pi]=(-1)^{k}\frac{1}{k\pi}.$ 

(8)D. $z = i$ 为函数 $f(z) = \frac{\mathrm{e}^z}{z^2 + 1}$ 的一级极点，故由留数计算公式可知， $\operatorname{Res}[f(z), \mathrm{i}] = \frac{\mathrm{ei}}{2\mathrm{i}}$ 

(9) B. 由留数基本定理知 $\oint_{c} f(z) \mathrm{d}z = 2\pi \mathrm{i}\sum_{k=1}^{m} \operatorname{Res}[f(z), z_1]$ . 再由留数总

和为零知 $\oint_{c} f(z) \mathrm{d}z = -2\pi \mathrm{i}\mathrm{Res}[f(z), \infty]. = -2\pi \mathrm{i} \cdot (-1) = 2\pi \mathrm{i}$ .

(10) C. 被积函数 $f(z) = \frac{1}{(a + \cos\theta)^2} = \frac{1}{a^2 + 2a\omega\theta + \cos^2\theta}$ 是偶函数, 故可用形如 $\int_0^{2\pi} R(\sin \cdot \theta, \omega\theta) \mathrm{d}\theta$ 的积分的解法. $\int_0^\pi \frac{1}{(a + \cos\theta)^2} \mathrm{d}\theta = \frac{a\pi}{(a^2 - 1)^{3/2}}$ .

(11) A. $\int_{0}^{+\infty}\frac{x\sin mx}{(x^2 + a^2)^2}\mathrm{d}x = \frac{1}{2}\int_{-\infty}^{+\infty}\frac{x\sin mx}{(x^2 + a^2)^2}\mathrm{d}x = \frac{1}{2}\mathrm{Im}\int_{-\infty}^{+\infty}\cdot \frac{x}{(x^2 + a^2)^2}\mathrm{e}^{\mathrm{i}mx}\mathrm{d}x = \frac{m\pi}{4a}\mathrm{e}^{-am}.$ 

(12) B. 对方程 $kz^4 = \sin z (k > 2)$ 应用儒歇定理可知在 $|z| < 1$ 内有 4 个根. 故选 B.

2. 填空题.

(1) $m = 3$ . 由 $f(z) = \frac{1}{z^2} + \frac{1}{z^3}$ 及 $m$ 级极点的定义知, $z = 0$ 为 $f(z)$ 的 3 级极点.

(2) $m = 2$ . 做变换 $\xi = \frac{1}{z}, f(z) = g(\xi) = \frac{\left(\frac{1}{\xi}\right)^7}{\left(\frac{1}{3} - 1\right)\left(1 - \frac{1}{\xi^2}\right)^2}, \xi = 0$ 为 $g(\xi)$ 的二级极点, 故 $z = \infty$ 为 $f(z)$ 的二级极点.

(3) 本性奇点. 同(2)题类似, 由 $z = \infty$ 为 $f(z)$ 的本性奇点的定义知, $z = \infty$ 为 $f(z)$ 的本性奇点.

(4) 0. 函数 $f(z) = \cot^2 z = \frac{\cos^2 z}{\sin^2 z}$ 以 $z = k\pi (k = 0, \pm 1, \dots)$ 为二级极点，由留数计算公式知 $\operatorname{Res}[f(z), k\pi] = 0$ .

(5) 1. 函数 $f(z) = \mathrm{e}^{\frac{1}{z - 1}}$ 在 $0 < |z - 1| < 1$ 内的罗朗展开式为 $f(z) = \mathrm{e}^{\frac{1}{z - 1}} = 1 + \frac{1}{1!}\frac{1}{z - 1} + \dots + \frac{1}{n!}\frac{1}{(z - 1)^n} + \dots \partial < |z - 1| < 1$ . 故 $\operatorname{Res}[f(z), 1] = C_{-1} = 1$ .

(6) 0. 由公式 $\operatorname{Res}[f(z), \infty] = -\operatorname{Res}\left[f\left(\frac{1}{z}\right) \cdot \frac{1}{z^2}, 0\right]$ 出发, 利用(5)的展开方法可求得 $\operatorname{Res}[f(z), \infty] = 0$ .

(7) $e^{-1}.z = 1,0,\infty$ 为 $f(z)$ 的奇点，由留数总和为零知有 $\operatorname{Res}[f(z),0] = -\operatorname{Res}[f(z),1] - \operatorname{Res}[f(z),\infty]$ ，利用展开法求出右端留数，得 $\operatorname{Res}[f(z),0] = e - 1$ .

(8) 0. 由留数基本定理来计算积分. 则有下式 $\oint_{|z|=1} \frac{\tan \pi z}{z^3} dz = 2\pi i \sum_{k=1}^{n} \operatorname{Res}[f(z), z_k]$ , 其中 $z_k$ 为 $f(z)$ 在 $|z|=1$ 内的孤立奇点, 则 $z_k = \pm \frac{1}{2}, 0$ . 代入上式计算有 $\oint_{|z|=1} \frac{\tan \pi z}{z^3} \mathrm{d}z = 2\pi \mathrm{i}\left(\frac{8}{\pi} - \frac{8}{\pi} + 0\right) = 0.$ 

(9) $12\pi \mathrm{i}$ . 被积函数 $f(z)$ 在 $|z| = 7$ 内有3个奇点. $2\pi, -2\pi$ , 将 $f(z)$ 分别在3个奇点的去心邻域内展开为罗朗级数. 用 $\operatorname{Res}[f(z), z_0] = -c_1$ 求留数.

$$
\frac {1 + z}{1 - \cos z} = \frac {z}{z ^ {2}} + \frac {2}{z} + \frac {1}{6} + \dots
$$

$$
\frac {1 + z}{1 - \cos z} = \frac {(1 \pm 2 \pi) + (z \mp 2 \pi)}{1 - \cos (z \mp 2 \pi)} = \frac {2 (1 \pm 2 \pi)}{(z \mp 2 \pi) ^ {2}} + \frac {2}{(z \mp 2 \pi)} + \frac {1 \pm 2 \pi}{6} + \dots
$$

所以 $\operatorname{Res}[f(z),0] = 2, \operatorname{Res}[f(z),2\pi] = 2, \operatorname{Res}[f(z), -2\pi] = 2.$ $\oint_{|z|=7} \frac{1+z}{1-\cos z} dz = 2\pi i \cdot 6 = 12\pi i.$ 

(10) $\frac{\pi}{2a\sqrt{a^2 + 1}}.$ 

$$
\begin{array}{r l} \int_ {0} ^ {\frac {\pi}{2}} \frac {1}{a ^ {2} + \cos^ {2} \theta} \mathrm{d} \theta & = \frac {1}{2} \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \frac {\mathrm{d} \theta}{a ^ {2} + \cos^ {2} \theta} = \frac {1}{2} \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \frac {\mathrm{d} 2 \theta}{1 + 2 a ^ {2} + \cos 2 \theta} \\ & = \frac {1}{2} \int_ {- \pi} ^ {\pi} \frac {\mathrm{d} t}{1 + 2 a ^ {2} + \cos t} = \frac {1}{2} \int_ {0} ^ {2 \pi} \frac {\mathrm{d} t}{1 + 2 a ^ {2} + \cos t} \end{array}
$$

令 $z = \mathrm{e}^{\mathrm{i}t}$ .则

$$
\int_ {0} ^ {\frac {\pi}{2}} \frac {\mathrm{d} \theta}{a ^ {2} + \cos^ {2} \theta} = \frac {\pi}{2 a \sqrt {a ^ {2} + 1}}
$$

(11) $-\frac{\sqrt{2}}{12}\pi.$ 

$$
\begin{array}{r l}\int_ {0} ^ {+ \infty} \frac {x ^ {2}}{2 x ^ {4} + 5 x ^ {2} + 2} \mathrm{d} x&= \pi \mathrm{i} \left[ \lim _ {z \rightarrow i \sqrt {2}} \frac {z ^ {2}}{2 (z + \mathrm{i} / \sqrt {2}) (z ^ {2} + 2)} + \lim _ {z \rightarrow \sqrt {2} \mathrm{i}} \frac {z ^ {2}}{2 (z ^ {2} + 1 / 2) (z + \sqrt {2} \mathrm{i})} \right]\\&= \pi \mathrm{i} \left[ \frac {\sqrt {2}}{1 2} \mathrm{i} - \frac {\sqrt {2}}{6} \mathrm{i} \right] = - \frac {\sqrt {2}}{1 2} \pi .\end{array}
$$

(12) $\frac{\pi}{2} (1 - \mathrm{e}^{-2})$ 

$$
\begin{array}{r l}\int_ {0} ^ {+ \infty} \frac {\sin 2 x}{x (1 + x ^ {2})} \mathrm{d} x&= \frac {1}{2} \operatorname{Im} \left\{2 \pi \mathrm{i} \cdot \lim _ {z \rightarrow i} \frac {\mathrm{e} ^ {2 \mathrm{i} z}}{z (z + \mathrm{i})} + \pi \mathrm{i} \right\}\\&= \frac {1}{2} \operatorname{Im} \left\{2 \pi \mathrm{i} \cdot \left(- \frac {\mathrm{e} ^ {- 2}}{2}\right) + \pi \mathrm{i} \right\}\\&= \frac {\pi}{2} (1 - \mathrm{e} ^ {- 2}).\end{array}
$$

3. 解 (1) $z = 0$ 为二级极点(是分母三级零点, 分子一级零点).

(2) 因为原式可展为 $1 + \frac{1}{z - 1} + \frac{1}{2!(z - 1)^2} + \dots$ ，所以 $z = 1$ 是本性奇点.

(3) 因为 $z = \pm i$ 是 $(1 + z^{2})$ 的零点， $z_{k} = (2k + 1)i$ $(k = 0, \pm 1, \cdots)$ 是 $1 + e^{\pi z}$ 的零点,都不是分子的零点,所以 $z=\pm i$ , 是二级极点, $z_{k}=(2k+1)i$ $(k=1,\pm2,\pm3,\cdots)$ 是一级极点.

(4) $z = 2k\pi \mathrm{i}(k = 0, \pm 1, \dots)$ 是 $\mathrm{e}^z - 1$ 的零点， $z = 0$ 是 $z^2$ 的二级零点，故 $z = 2k\pi \mathrm{i}$ （ $k = \pm 1, \pm 2, \dots$ ）是函数的一级极点， $z = 0$ 是三级极点.

(5) z=0 是二级极点, $z=\pm\sqrt{k\pi}$ ( $k=1,2,\cdots$ ) 是一级极点.

4. (1) $z^2 - 2z = z(z - 2)$ , 故 $z = 0, z = 2$ 为 $f(z)$ 的一级极点, 故

$$
\operatorname{Res} [ f (z), 0 ] = \lim _ {z \rightarrow 0} \frac {z + 1}{z - 2} = - \frac {1}{2}
$$

$$
\operatorname{Res} [ f (z), 2 ] = \lim _ {z \rightarrow 2} \frac {z + 1}{z} = \frac {3}{2}
$$

(2) $z = 0$ 是分母4级零点，分子一级零点，故为 $f(z)$ 三级极点，故

$$
\operatorname{Res} [ f (z), 0 ] - \frac {1}{2 !} \lim _ {z \rightarrow 0} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left[ z ^ {3} \frac {1 - \mathrm{e} ^ {2 z}}{z ^ {4}} \right] = - \frac {4}{3}
$$

(3) $z = \pm i$ 为 $f(z)$ 三级极点，故

$$
\operatorname{Res} [ f (z), \mathrm{i} ] = \frac {1}{2 !} \lim _ {z \rightarrow \mathrm{i}} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left[ \frac {1 + z ^ {4}}{(z + \mathrm{i}) ^ {3}} \right] = - \frac {3}{8} \mathrm{i}
$$

$$
\operatorname{Res} [ f (z), - \mathrm{i} ] = \frac {1}{2 !} \lim _ {z \rightarrow - \mathrm{i}} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left[ \frac {1 + z ^ {4}}{(z - \mathrm{i}) ^ {3}} \right] = \frac {3}{8} \mathrm{i}
$$

(4) z=0 为二级极点， $z=k\pi(k=\pm1,\pm2,\cdots)$ 为一级极点，故

$$
\operatorname{Res} [ f (z), 0 ] = \lim _ {z \rightarrow 0} \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {z}{\sin z} \right] = 0
$$

$$
\operatorname{Res} [ f (z), k \pi ] = \lim _ {z \rightarrow k \pi} \frac {1}{(z \sin z) ^ {\prime}} = \frac {(- 1) ^ {k}}{k \pi}
$$

(5) 在 $0 < |z - 1| < +\infty$ 内，

$$
f (z) = \cos \frac {1}{1 - z} = 1 - \frac {1}{2 ! (1 - z) ^ {2}} + \frac {1}{4 ! (1 - z) ^ {4}} - \dots
$$

故

$$
\operatorname{Res} [ f (z), 1 ] = 0
$$

5. 解 (1) 因为 $\mathrm{e}^{\frac{1}{z^2}} = 1 + \frac{1}{z^2} + \frac{1}{2!z^4} + \cdots$ ，不含正幂项，所以点 $\infty$ 是可去奇点，故 $\operatorname{Res}[f(z),\infty] = 0$ .

(2) $f(z)$ 的有限奇点为 $\pm \sqrt{3}\mathrm{i}, z = \infty$ 是可去奇点（因为 $\lim_{z\to \infty}f(z) = 0$ ），所以

$$
\begin{array}{r l} \operatorname{Res} [ f (z), \infty ] & = - \operatorname{Res} [ f (z), \sqrt {3} \mathrm{i} ] - \operatorname{Res} [ f (z), - \sqrt {3} \mathrm{i} ] \\ & = - \lim _ {z \to \sqrt {3} \mathrm{i}} \frac {2 z}{z + \sqrt {3} \mathrm{i}} - \lim _ {z \to \sqrt {3} \mathrm{i}} \frac {2 z}{z - \sqrt {3} \mathrm{i}} \\ & = - 1 - 1 = - 2 \end{array}
$$

6. 解 (1) $z = 0$ 为可去奇点, 因为

$$
f (z) = \frac {1}{z} \left(z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots\right)
$$

所以

$$
\operatorname{Res} [ f (z), 0 ] = 0, \quad \text {故} \quad \oint_ {| z | = \frac {3}{2}} \frac {\sin z}{z} \mathrm{d} z = 0
$$

(2) $I = 2\pi \mathrm{i}$ . 

(3) $\sin \frac{2}{z}$ 在圆周 $|z| = \frac{1}{3}$ 内部只有本性奇点 $z = 0$ ，因为 $\sin \frac{2}{z} = \frac{2}{z} - \frac{8}{3! z^3} + \frac{32}{5! z^5} - \cdots$ （ $0 < |z| < +\infty$ ），故因留数定理，

$$
\oint_ {| z | = \frac {1}{3}} \sin \frac {2}{z} \mathrm{d} z = 2 \pi \mathrm{i} \operatorname{Res} \left[ \sin \frac {2}{z}, 0 \right] = 2 \pi \mathrm{i} \cdot 2 = 4 \pi \mathrm{i}
$$

(4) 

$$
\begin{array}{r l} f (z) = & \mathrm{e} ^ {\frac {a}{2} z} \mathrm{e} ^ {- \frac {a}{2 z}} = \left[ 1 + \frac {a}{2} z + \frac {1}{2 !} \left(\frac {a}{2}\right) ^ {2} z ^ {2} + \frac {1}{3 !} \left(\frac {a}{2}\right) ^ {3} z ^ {3} + \dots \right] \\ & \cdot \left[ 1 - \frac {a}{2} \frac {1}{z} + \frac {1}{2 !} \left(\frac {a}{2}\right) ^ {2} \frac {1}{z ^ {2}} - \frac {1}{3 !} \left(\frac {a}{2}\right) ^ {3} \frac {1}{z ^ {3}} + \dots \right] \end{array}
$$

由此得出

$$
\begin{array}{r l} c _ {- 1} = \operatorname{Res} [ f (z), 0 ] & = - \frac {a}{2} + \frac {1}{2 !} \left(\frac {a}{2}\right) ^ {3} - \frac {1}{2 ! 3 !} \left(\frac {a}{2}\right) ^ {5} + \dots \\ & = - \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{n ! (n + 1) !} \left(\frac {a}{2}\right) ^ {2 n + 1} \end{array}
$$

故由留数定理得，

$$
\oint_ {| z | = 1} \mathrm{e} ^ {\frac {a}{2} (z - \frac {1}{z})} \cdot \mathrm{d} z = 2 \pi \mathrm{i} c _ {- 1} = 2 \pi \mathrm{i} \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{n ! (n + 1) !} \left(\frac {a}{2}\right) ^ {2 n + 1}
$$

7. 解 (1) 由留数定理，

$$
\oint_ {| z | = 2} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 0} ^ {5} \operatorname{Res} [ f (z), z k ]
$$

由留数总和为零可知，

$$
\sum_ {k = 0} ^ {5} \operatorname{Res} [ f (z), z k ] = - \operatorname{Res} [ f (z), \infty ]
$$

由无穷远点处留数计算公式得，

$$
\begin{array}{r l} \operatorname{Res} [ f (z), \infty ] & = - \underset {t = 0} {\operatorname{Res}} \left[ f \left(\frac {1}{t}\right) \cdot \frac {1}{t ^ {2}} \right] = - \underset {t = 0} {\operatorname{Res}} \frac {\frac {1}{t ^ {5}}}{1 + \frac {1}{t ^ {6}}} \cdot \frac {1}{t ^ {2}} \\ & = - \underset {t = 0} {\operatorname{Res}} \frac {1}{t (t ^ {6} + 1)} = - \left. \frac {1}{t ^ {6} + 1} \right| _ {t = 0} = - 1 \end{array}
$$

故得

$$
\oint_ {| z | = 2} \frac {z ^ {5}}{1 + z ^ {6}} \mathrm{d} z = - 2 \pi \mathrm{i} (- 1) = 2 \pi \mathrm{i}
$$

(2) 在 $1 < |z| < +\infty$ 内展开 $f(z)$ 洛朗级数

$$
\begin{array}{r l} f (z) & = \frac {z ^ {3}}{z \left(1 + \frac {1}{z}\right)} \mathrm{e} ^ {\frac {1}{z}} \\ & = z ^ {2} \left(1 - \frac {1}{z} + \frac {1}{z ^ {2}} - \dots\right) \left(1 + \frac {1}{z} + \frac {1}{2 ! z ^ {2}} + \dots\right) \\ & = z ^ {2} + \frac {1}{2 !} - \frac {1}{3 z} + \dots \end{array}
$$

得 $c_{-1} = -\frac{1}{3}$ 故 $\oint_{|z|=2} \frac{z^3}{1+z} e^{\frac{1}{z}} dz = 2\pi i \cdot [-(c_1)] = -\frac{2}{3}\pi i$ 

8. 解 (1) 设 $\mathrm{e}^{\mathrm{i}\theta} = z$ 则

$$
\begin{array}{r l} I & = \int_ {0} ^ {\pi} \frac {\mathrm{d} \theta}{(a + \cos \theta) ^ {2}} = \frac {1}{2} \int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{(a + \cos \theta) ^ {2}} \\ & = \frac {1}{2} \oint_ {| z | = 1} \frac {1}{a + \frac {1}{2} (z + z ^ {- 1}) ^ {2}} \cdot \frac {1}{\mathrm{i} z} \mathrm{d} z \\ & = \frac {2}{\mathrm{i}} \oint_ {| z | = 1} \frac {z}{(z ^ {2} + 2 a z + 1) ^ {2}} \mathrm{d} z \\ & = \frac {2}{\mathrm{i}} \oint_ {| z | = 1} \frac {z}{(z - \alpha) ^ {2} (z - \beta) ^ {2}} \mathrm{d} z \end{array}
$$

其中 $\alpha = -a + \sqrt{a^2 - 1},\beta = -a - \sqrt{a^2 - 1}$ 为方程 $z^{2} + 2az^{2} + 1 = 0$ 的两根，且 $|\alpha| < 1,|\beta| > 1.$ 故被积函数 $f(z)$ 在 $|z| < i$ 内以 $z = \alpha$ 为二级极点，由此，

$$
\begin{array}{r l} \underset {z = a} {\operatorname{Res}} f (z) & = \left[ \frac {z}{(z - \beta) ^ {2}} \right] _ {z = a} ^ {\prime} = \frac {\alpha - \beta - 2 \alpha}{(\alpha - \beta) ^ {3}} = \frac {- (\alpha + \beta)}{(\alpha - \beta) ^ {3}} \\ & = - \frac {2 a}{(2 \sqrt {a ^ {2} - 1}) ^ {3}} = \frac {a}{4 (a ^ {2} - 1) ^ {\frac {3}{2}}} \end{array}
$$

故由留数定理，

$$
\int_ {0} ^ {\pi} \frac {\mathrm{d} \theta}{(a + \cos \theta) ^ {2}} = \frac {2}{\mathrm{i}} \cdot 2 \pi \mathrm{i} \cdot \frac {a}{4 (a ^ {2} - 1) ^ {\frac {3}{2}}} = \frac {a \pi}{(a ^ {2} - 1) ^ {\frac {3}{2}}}
$$

(2) $f(z) = \frac{z^2}{1 + z^4}$ , 分母高于分子两次, 实轴上无奇点. 因为

$$
\begin{array}{r l} 1 + z ^ {4} & = \left[ z - \frac {\sqrt {2}}{2} (1 + \mathrm{i}) \right] \left[ z - \frac {\sqrt {2}}{2} (- 1 + \mathrm{i}) \right] \\ & \cdot \left[ z - \frac {\sqrt {2}}{2} (1 - \mathrm{i}) \right] \left[ z + \frac {\sqrt {2}}{2} (1 + \mathrm{i}) \right] \end{array}
$$
所以 $f(z)$ 在上半平面有一级极点 $\frac{\sqrt{2}}{2} (1 + \mathrm{i})$ 和 $\frac{\sqrt{2}}{2} (-1 + \mathrm{i})$ ，故

$$
\begin{array}{r l} I & = \pi \mathrm{i} \left\{\operatorname{Res} \left[ f (z), \frac {\sqrt {2}}{2} (1 + \mathrm{i}) \right] + \operatorname{Res} \left[ f (z), \frac {\sqrt {2}}{2} (- 1 + \mathrm{i}) \right] \right\} \\ & = \pi \mathrm{i} \left[ \frac {1 + \mathrm{i}}{4 \sqrt {2} \mathrm{i}} + \frac {1 - \mathrm{i}}{4 \sqrt {2} \mathrm{i}} \right] = \frac {\sqrt {2}}{4} \pi \end{array}
$$

(3) $f(z) = \frac{1}{z^2 + 4z + 5}$ , 分母比分子高两次, 实轴上无奇点, 上半平面有一个一级极点 $z = -2 + \mathrm{i}$ . 故

$$
\begin{array}{r l}I&= \operatorname{Re} \left[ \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{ei} ^ {z}}{z ^ {2} + 4 z + 5} \mathrm{d} z \right]\\&= \operatorname{Re} \left\{2 \pi \mathrm{i} \cdot \operatorname{Res} [ f (z), - 2 + \mathrm{i} ] \right\}\\&= \operatorname{Re} \left\{2 \pi \mathrm{i} \lim _ {z \rightarrow - 2 + \mathrm{i}} \frac {\mathrm{e} ^ {\mathrm{i} z}}{z + 2 + \mathrm{i}} \right\}\\&= \operatorname{Re} \left\{2 \pi \mathrm{i} \cdot \frac {e ^ {- 1 - 2 \mathrm{i}}}{2 \mathrm{i}} \right\}\\&= \operatorname{Re} \left\{\pi \mathrm{e} ^ {- 1 - 2 \mathrm{i}} \right\} = \pi \mathrm{e} ^ {- 1} \cos 2\end{array}
$$

（4）按 Cauchy 主值理解：$\operatorname{pv}\int_{\mathbb R}\frac{\sin x}{(x^2+4)(x-1)}\,dx=\operatorname{Im}\operatorname{pv}\int_{\mathbb R}\frac{e^{ix}}{(x^2+4)(x-1)}\,dx$。设 $f(z)=e^{iz}/[(z^2+4)(z-1)]$，其上半平面极点为 $2i$，实轴极点为 $1$，均为一级。普通广义积分不收敛。

$$
\operatorname{Res} [ f (z), 2 \mathrm{i} ] = \frac {\mathrm{e} ^ {\mathrm{i} z}}{(z + 2 \mathrm{i}) (z - 1)} \Big | _ {z = 2 \mathrm{i}} = \frac {\mathrm{e} ^ {- 2}}{4 \mathrm{i} (2 \mathrm{i} - 1)}
$$

$$
\operatorname{Res} [ f (z), 1 ] = \frac {\mathrm{ei} ^ {z}}{z ^ {2} + 4} \Big | _ {z = 1} = \frac {\mathrm{e} ^ {\mathrm{i}}}{5}
$$

故

$$
\operatorname{pv}\int_{\mathbb R}\frac{e^{ix}}{(x^2+4)(x-1)}\,dx=2\pi i\,\frac{e^{-2}}{4i(2i-1)}+\pi i\,\frac{e^i}{5}=-\frac{\pi}{10}(e^{-2}+2\sin1)+\frac{\pi i}{5}(\cos1-e^{-2}).
$$

所以

$$
\operatorname{pv}\int_{\mathbb R}\frac{\sin x}{(x^2+4)(x-1)}\,dx=\frac{\pi}{5}(\cos1-e^{-2}).
$$

9. 解 (1) 设 $N$ 为 $C$ 内 $f(z)$ 内零点个数, $P$ 为极点个数. $f(z) = z$ , $f'(z) = 1$ , $N = 1$ , $P = 0$ , 故

$$
\oint_ {| z | = 3} \frac {1}{z} \mathrm{d} z = 2 \pi \mathrm{i} \cdot (1 - 0) = 2 \pi \mathrm{i}
$$

(2) $f(z) = z(z^2 + 1), f'(z) = 3z^2 + 1, f(z)$ 在 $|z| = 2$ 内有3个零点 $0, \pm i$ , 故由公式 $\frac{1}{2\pi i} \oint_{c} \frac{f'(z)}{f(z)} dz = N - P$ ,

$$
\oint_ {| z | = 2} \frac {3 z ^ {2} + 1}{z (z ^ {2} + 1)} \mathrm{d} z = 2 \pi \mathrm{i} (3 - 0) = 6 \pi \mathrm{i}
$$

(3) $f(z) = z^2 + 2z - 3, f'(z) = 2z + 2, N = 2, P = 0$ ，在 $|z| < 4$ 内有两个零点 1 和 -3，故

$$
\oint_ {| z | = 4} \frac {z + 1}{z ^ {2} + 2 z - 3} \mathrm{d} z = \frac {1}{2} \cdot 2 \pi \mathrm{i} \cdot (2 - 0) = 2 \pi \mathrm{i}
$$

## 五、教科书习题五解答

## A 类

1. 问下列各函数有哪些孤立奇点？各属于哪一种类型？如果是极点，指出它的级.
(1) $\frac{1}{z^{3}(z^{2}+1)^{2}}$ ; (2) $\frac{e^{z}\cdot\sin z}{z^{2}}$ ; (3) $\frac{1}{z^{3}-z^{2}-z+1}$ ;
(4) $\frac{1}{\sin z}$ ; (5) $\frac{z}{(1+z^{2})(1+e^{z})}$ ; (6) $\sin\frac{1}{1-z}$ ;
(7) $e^{z-\frac{1}{z}}$ ; (8) $\sin\frac{1}{z}+\frac{1}{z^{2}}$ ; (9) $e^{\frac{z}{1-z}}$ ;
(10) $\frac{z^{2n}}{1+z^{n}}$ ; (11) $\frac{\ln(z+1)}{z}$ ; (12) $\frac{e^{\frac{1}{1-z}}}{e^{z}-1}$ .

解 (1) $z = 0$ ，与 $z = \pm i$ 为其奇点， $z = 0$ 为三级极点，而 $z = \pm i$ 为其二级极点.

(2) $\lim_{z\to 0}\frac{\mathrm{e}^z\sin z}{z^2} = \infty$ ，则 $z = 0$ 为其极点.

a. $\mathrm{e}^z\sin z$ 在 $z = 0$ 为一级零点；而 $z = 0$ 为 $z^2$ 的二级零点。故 $z = 0$ 为 $\frac{\mathrm{e}^z\sin z}{z^2}$ 的一级极点。

b. $\lim_{z\to 0}z\cdot \frac{\mathrm{e}^z\cdot\sin z}{z^2} = \lim_{z\to 0}\mathrm{e}^z\frac{\sin z}{z} = 1\neq 0$ ，故 $z = 0$ 为其一级极点.

(3) 原式 $= \frac{1}{(z^2 - 1)(z - 1)} = \frac{1}{(z - 1)^2(z + 1)}$ ，故 $z = 1$ 为其二级极点，而 $z = -1$ 为其一级极点.

(4) $\sin z = 0 \Rightarrow z = 0, z = k\pi$ ，由 $\sin z = 0 = \sum_{n=0}^{\infty} (-1)^n \frac{z^{2n+1}}{(2n+1)!}$ ，知 $z = 0$ 为其一级零点。故 $z = 0$ 为 $\frac{1}{\sin z}$ 的一级极点，而 $z = k\pi$ 为其一级极点。

(5) 分母零点为 $z=\pm i$ 及 $z=(2k+1)\pi i$（$k\in\mathbb Z$），两组不重合，分子均非零，因此全部为一级极点。

(6) $\sin \frac{1}{1 - z} = -\sum_{n=0}^{\infty} (-1)^n \frac{1}{(2n + 1)!} \cdot \frac{1}{(z - 1)^{2n+1}} \quad 0 < |z - 1| < \infty,$ $z = 1$ 为本性奇点.

(7) a. $\lim_{z\to0}e^{z-\frac{1}{z}}$ 不存在(当 $x\to0^{+}, x\to0^{-}$ 时).

b. $e^{z-1/z}=e^z e^{-1/z}$，其中 $e^{-1/z}$ 的 Laurent 展开有无穷多个负幂项，且 $e^z$ 在原点解析并非零，故原点为本性奇点。

(8) $\sin(1/z)=\sum_{n\ge0}(-1)^n z^{-(2n+1)}/(2n+1)!$，加上 $z^{-2}$ 不会消去无穷多个奇数次负幂项，故 $z=0$ 为和函数的本性奇点。

(9) $e^{z/(1-z)}=e^{-1+1/(1-z)}=e^{-1}e^{-1/(z-1)}$，其在 $z=1$ 的 Laurent 展开含无穷多个负幂项，故为本性奇点。

(10) $z^n + 1 = 0, z^n = -1$ ，则 $z^n = \mathrm{e}^{\mathrm{i}\pi}, z = \mathrm{e}^{\mathrm{i}\frac{(2k + 1)\pi}{n}}$ 则为其一级极点.

(11) 取原点附近满足 $\log1=0$ 的解析分支，$\log(1+z)=\sum_{n\ge0}(-1)^nz^{n+1}/(n+1)$（$|z|<1$），故 $z=0$ 为可去奇点；$z=-1$ 是对数分支点，不是孤立奇点。
b. $\lim_{z\to0}\frac{\ln(1+z)}{z}=\lim_{z\to0}\frac{1}{(1+z)}=1$ ，故为可去奇点.

(12) a. $e^{1/(1-z)}$ 在 $z=1$ 有本性奇点，而 $e^z-1$ 在 $1$ 解析且不为零，故商在 $1$ 有本性奇点。

b. $e^z=1$ 当且仅当 $z=2k\pi i$（$k\in\mathbb Z$），各为分母的单零点且分子解析非零，故均为一级极点。

2. 指出下列函数在无穷远点的性质.
(1) $\frac{1}{z-z^{3}}$ ; (2) $\frac{z^{4}}{1+z^{4}}$ ; (3) $\frac{z^{6}}{(z^{2}-3)^{2}\cos\frac{1}{z-2}}$ ;
(4) $\frac{1}{e^{z}-1}-\frac{1}{z}$ ; (5) $\frac{e^{z}}{z(1-e^{-z})}$ ; (6) $e^{-z}\cos\frac{1}{z}$ .

解（1）令 $t = \frac{1}{z}$ ，代入原式有 $\frac{1}{z - z^3} = \frac{t^3}{t^2 - 1} = g(t)$ ，而 $t = 0$ 为 $g(t)$ 的解析

点，故 $z = \infty$ 为其可去奇点（或求 $\lim_{z\to \infty}\frac{1}{z - z^3} = 0$ ）.

(2) $\lim_{z\to \infty}\frac{z^4}{1 + z^4} = \lim_{z\to \infty}\frac{1}{1 + \frac{1}{z^4}} = 1$ 故 $z = \infty$ 为其可去奇点.

(3) 令 $z = \frac{1}{t}$ ，则原式 $= \frac{\frac{1}{t^2}}{(1 + 9t^4 - 6t^2)\cos\left(\frac{t}{1 - 2t}\right)}$ ，故 $t = 0$ 为其二级极点，所以 $z = \infty$ 为原式的二级极点.

(4) $1/(e^z-1)-1/z$ 在 $2k\pi i$（非零整数 $k$）有极点，它们趋于无穷远，因此无穷远点不是孤立奇点，不能按孤立奇点三分类。

以 z=0 为 $f(z)$ 的可去奇点.

而 $z_{k}=2k\pi i,(k=0,\pm1,\pm2,\cdots)$ 为 $\frac{1}{e^{z}-1}$ 的一级极点，而为 $\frac{1}{z}$ 的解析点，故 $z_{k}=2k\pi i$ 为 $f(z)$ 的一级极点，而 $z=\infty$ 为 $z_{k}$ 的极限点.

(5) $z = 0$ 为二级极点. 由 $1 - \mathrm{e}^{-z} = 0$ 知 $z_{k} = 2k\pi \mathrm{i}$ 为 $1 - \mathrm{e}^{-z}$ 的一级零点, 故 $z_{k} = 2k\pi \mathrm{i}$ 为 $f(z)$ 的一级极点. 所以 $z = \infty$ 为 $f(z)$ 的极点的极限点.

(6) 令 $t = \frac{1}{z}$ , 则 $f(z) = \mathrm{e}^{-\frac{1}{t}}\cos t$ , 而 $\lim_{t \to 0} e^{-\frac{1}{t}}\cos t$ 不存在, 故为本性奇点.

3. 若 $f(z)$ 与 $g(z)$ 分别以 $z = z_0$ 为 $m$ 级与 $n$ 级极点，试问下列函数在 $z = z_0$ 点有何性质？(1) $f(z) + g(z)$ ; (2) $f(z) \cdot g(z)$ ; (3) $f(z) / g(z)$ .

解（1）当 $m \neq n$ 时，点 $z_0$ 是 $f(z) + g(z)$ 的 $\max \{m, n\}$ 级极点；当 $m = n$ 时，点 $z_0$ 是 $f(z) + g(z)$ 的极点。（可退化为可去），其级不高于 $m$ ，点 $z_0$ 也可能是 $f(z) + g(z)$ 的可去奇点（解析点）.

(2) $z = z_0$ 是 $f(z)\cdot g(z)$ 的 $m + n$ 级极点.

(3) 对于 $f(z) / g(z)$ ，当 $m < n$ 时， $z_0$ 是 $n - m$ 级零点；当 $m > n$ 时， $z_0$ 是 $m - n$ 级极点；当 $m = n$ 时， $z_0$ 是可去奇点.

4. 若 $f(z)$ 在 $z_0$ 点解析, $g(z)$ 在 $z_0$ 点有本性奇点, 试问: (1) $f(z) + g(z)$ ; (2) $f(z) \cdot g(z)$ ; (3) $\frac{f(z)}{g(z)}$ 在 $z_0$ 有何性质?

解 $z = z_0$ 是(1)，(2)，(3)的本性奇点，证明如下.

$$
f (z) \pm g (z) = \varphi_ {1} (z), f (z) \cdot g (z) = \varphi_ {2} (z), \frac {f (z)}{g (z)} = \varphi_ {3} (z).
$$

反证法: 如果 $z = z_{0}$ 不是 $\varphi_{i}(z)(i=1,2,3)$ 的本性奇点，则由上题结论知， $g(z)$ 以 $z = z_{0}$ 为可去奇点或极点，这与题设矛盾.

5. 求证: 如果 $z_0$ 是 $f(z)$ 的 $m (m \geqslant 2)$ 级零点, 那么 $z_0$ 是 $f'(z)$ 的 $m - 1$ 级零点.

证 由题知: $f(z) = (z - z_0)^m \varphi(z), \varphi(z_0) \neq 0$ , 则有

$$
\begin{array}{r l} f ^ {\prime} (z) & = m (z - z _ {0}) ^ {m - 1} \varphi (z) + (z - z _ {0}) ^ {m} \varphi^ {\prime} (z) \\ & = (z - z _ {0}) ^ {m - 1} [ m \varphi (z) + (z - z _ {0}) \varphi^ {\prime} (z) ] \end{array}
$$

故 $z_0$ 是 $f^{\prime}(z)$ 的 $m - 1$ 级零点.

6. 函数 $f(z) = \frac{1}{(z - 1)(z - 2)^3}$ 在 $z = 2$ 处有一个三级极点，这个函数又有如下的洛朗展开式

$$
\frac {1}{(z - 1) (z - 2) ^ {3}} = \dots + \frac {1}{(z - 2) ^ {6}} - \frac {1}{(z - 2) ^ {5}} + \frac {1}{(z - 2) ^ {4}}, | z - 2 | > 1
$$

所以“ $z = 2$ 又是 $f(z)$ 的一个本性奇点”. 又因为上式不含有 $(z - 2)^{-1}$ 幂项, 因此 $\operatorname{Res}[f(z), 2] = 0$ , 这些结论对否?

解 不对, $z = 2$ 不是 $f(z)$ 的本性奇点, 这是因为函数的洛朗展开式是在 $|z - 2| > 1$ 内得到的, 而不是在 $z = 2$ 的圆环域内的洛朗展开式,

$$
\begin{array}{r l}\operatorname{Res} [ f (z), 2 ]&= \lim _ {z \rightarrow 2} \frac {1}{(3 - 1) !} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left[ (z - 2) ^ {3} \frac {1}{(z - 1) (z - 2) ^ {3}} \right]\\&= \lim _ {z \rightarrow 2} \frac {1}{2 !} \frac {2}{(z - 1) ^ {3}} = 1\end{array}
$$

孤立奇点的分类必须根据在这个奇点邻域内洛朗展开式来决定.

7. 求下列各函数 $f(z)$ 在孤立奇点的留数(不考虑无穷远点).
(1) $\frac{1}{z^{3}-z^{5}}$ ; (2) $\frac{z^{2}}{(1+z^{2})^{2}}$ ; (3) $\frac{z^{2n}}{1+z^{n}}$ (n 为自然数);
(4) $\frac{1-e^{2z}}{z^{4}}$ ; (5) $\frac{1}{\sin z}$ ; (6) $\tan z$ .

解 (1) $f(z) = \frac{1}{z^3 - z^5}$ 以 $z = 0$ 为其三级极点， $z = \pm 1$ 为其一级极点，故有

$$
\begin{array}{r l}\operatorname{Res} [ f (z), 0 ]&= \frac {1}{2 !} \lim _ {z \rightarrow 0} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left[ z ^ {3} \cdot \frac {1}{z ^ {3} (1 - z ^ {2})} \right]\\&= \frac {1}{2} \lim _ {z \rightarrow 0} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left(\frac {1}{1 - z ^ {2}}\right)\\&= \frac {1}{2} \lim _ {z \rightarrow 0} \frac {2 (1 - z ^ {2}) ^ {2} + 8 z ^ {2} (1 - z ^ {2})}{(1 - z ^ {2}) ^ {4}}\\&= \frac {1}{2} \cdot 2 = 1\end{array}
$$

$$
\operatorname{Res} [ f (z), 1 ] = \lim _ {z \rightarrow 1} (z - 1) \cdot \frac {1}{(1 - z) (1 + z)} \cdot \frac {1}{z ^ {3}} = - \frac {1}{2}
$$

$$
\operatorname{Res} [ f (z), - 1 ] = \lim _ {z \rightarrow - 1} (z + 1) \cdot \frac {1}{(1 - z) (1 + z)} \cdot \frac {1}{z ^ {3}} = - \frac {1}{2}
$$

(2) 

$$
f (z) = \frac {z ^ {2}}{(1 + z ^ {2}) ^ {2}} = \frac {z ^ {2}}{(z + \mathrm{i}) ^ {2} (z - \mathrm{i})}
$$

故以 $z = \pm i$ 为其二级极点，则

$$
\begin{array}{r l}\operatorname{Res} [ f (z), \mathrm{i} ]&= \lim _ {z \rightarrow \mathrm{i}} \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - \mathrm{i}) ^ {2} \frac {z ^ {2}}{(z - \mathrm{i}) ^ {2} (z + \mathrm{i}) ^ {2}} \right]\\&= \lim _ {z \rightarrow \mathrm{i}} \frac {2 z (z + \mathrm{i}) ^ {2} - 2 (z + \mathrm{i}) z ^ {2}}{(z + \mathrm{i}) ^ {4}} = - \frac {\mathrm{i}}{4}\\\operatorname{Res} [ f (z) - \mathrm{i} ]&= \lim _ {z \rightarrow - \mathrm{i}} \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z + \mathrm{i}) ^ {2} \frac {z ^ {2}}{(z - \mathrm{i}) ^ {2} (z + \mathrm{i}) ^ {2}} \right]\\&= \lim _ {z \rightarrow - \mathrm{i}} \frac {2 z (z - \mathrm{i}) ^ {2} - 2 (z - \mathrm{i}) z ^ {2}}{(z - \mathrm{i}) ^ {4}} = \frac {\mathrm{i}}{4}\end{array}
$$

(3) $z = \mathrm{e}^{\frac{(2k + 1)\pi}{n}}$ 为其一级极点，设 $P(z) = z^{2n}, Q(z) = 1 + z^n$ ，则

$$
\begin{array}{r l} \operatorname{Res} [ f (z), z _ {k} ] & = \frac {P (z _ {k})}{Q ^ {\prime} (z _ {k})} \\ & = \frac {\mathrm{e} ^ {\left[ \frac {(2 k + 1) \pi_ {i}}{n} \right]} \cdot 2 n}{n \cdot \mathrm{e} ^ {\left[ \frac {(2 k + 1) \pi_ {i}}{n} \right] (n - 1)}} = \frac {1}{n \cdot \mathrm{e} ^ {(2 k + 1) \pi_ {i}} \cdot \mathrm{e} ^ {- \frac {(2 k + 1) \pi_ {i}}{n}}} \\ & = - \frac {1}{n} z _ {k} \end{array}
$$

(4) $z = 0$ 为分母的四级零点, 是分子的一级零点, 所以是 $f(z)$ 的三级极点.

$$
\operatorname{Res} [ f (z), 0 ] = \lim _ {z \rightarrow 0} \frac {1}{2 !} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left[ z ^ {3} \cdot \frac {1 - \mathrm{e} ^ {2 z}}{z ^ {4}} \right] = - \frac {4}{3}
$$

或展为洛朗级数

$$
f (z) = \frac {1}{z ^ {4}} \left[ 1 - 1 - 2 z - \frac {1}{2 !} 4 z ^ {2} - \dots \right]
$$

知

$$
\operatorname{Res} [ f (z), 0 ] = c _ {- 1} = - \frac {4}{3}
$$

(5) $\sin z = 0 \Rightarrow z = k\pi (k = 0, \pm 1, \cdots)$ 为其一级极点.

$$
\operatorname{Res} [ f (z), k \pi ] = \frac {1}{\cos | _ {z = k \pi}} = \left\{ \begin{array}{l l} 1, & k = 2 m \\ - 1, & k = 2 m + 1 \end{array} = (- 1) ^ {k} \right.
$$

$$
\tan z = \frac {\sin z}{\cos z}, \cos z = 0 \Rightarrow z = \left(k + \frac {1}{2}\right) \pi (k = 0, \pm 1, \dots) \tag {6}
$$

令 $\sin z = P(z),\cos (z) = Q(z)$ ，故而有

$$
\operatorname{Res} \left[ f (z), \left(k + \frac {1}{2}\right) \pi \right] = \left. \frac {\sin z}{- \sin z} \right| _ {z = \left(k + \frac {1}{2}\right) \pi} = - 1, (k = 0, \pm 1, \dots)
$$

8. 计算下列各积分(利用留数).

(1) $\oint_{C} \frac{z \, dz}{(z - 1)(z - 2)^2}, C: |z - 2| = \frac{1}{2}$ ; 

(2) $\oint_{C} \frac{\mathrm{d}z}{1 + z^4}, C: x^2 + y^2 = 2x;$ 

(3) $\oint_{C} \frac{\sin z}{z} \mathrm{d}z, C: |z| = \frac{3}{2}$ ; 

(4) $\oint_{C} \frac{3z^3 + 2}{(z - 1)(z^2 + 9)} \mathrm{d}z, \quad C: |z| = 4;$ 

(5) $\oint_{C} \frac{e^{2z}}{(z - 1)^2} dz, C: |z| = 2;$ 

(6) $\oint_{C} \frac{1 - \cos z}{z^{m}} \mathrm{d}z, C: |z| = \frac{3}{2}, m$ 为整数.

解 (1) $f(z) = \frac{z}{(z - 1)(z - 2)^2}$ 在 $C$ 内仅以 $z = 2$ 为其二级极点，由留数基本定理知

$$
\text { 原式 } = 2 \pi \mathrm{iRes} [ f (z), 2 ]
$$

$$
\operatorname{Res} [ f (z), 2 ] = \lim _ {z \rightarrow 2} \frac {\mathrm{d}}{\mathrm{d} z} \left(\frac {z}{z - 1}\right) = \lim _ {z \rightarrow 2} \frac {- 1}{(z - 1) ^ {2}} = - 1
$$

故原式 $= -2\pi \mathrm{i}$ 

(2) $f(z) = \frac{1}{1 + z^4}$ 在 $C$ 内以 $z_{1} = \mathrm{e}^{\mathrm{i}\frac{\pi}{4}}$ 及 $z_{2} = \mathrm{e}^{\mathrm{i}\frac{7\pi}{4}}$ 为一级极点.

$$
\operatorname{Res} [ f (z), \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}} ] = \left. \frac {1}{4 z ^ {3}} \right| _ {z = \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}}} = \frac {1}{- 2 \sqrt {2} + 2 \sqrt {2} \mathrm{i}}
$$

$$
\operatorname{Res} [ f (z), \mathrm{e} ^ {\frac {7}{4} \mathrm{mi}} ] = \left. \frac {1}{4 z ^ {3}} \right| _ {z = \mathrm{e} ^ {\frac {7}{4} \mathrm{mi}}} = \frac {1}{- 2 \sqrt {2} - 2 \sqrt {2} \mathrm{i}}
$$

$$
\text {原式} = 2 \pi \mathrm{i} \{\operatorname{Res} [ f (z), \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}} ] + \operatorname{Res} [ f (z), \mathrm{e} ^ {\frac {7}{4} \pi \mathrm{i}} ] \} = 2 \pi \mathrm{i} \frac {- 4 \sqrt {2}}{1 6} = - \frac {\pi \mathrm{i}}{\sqrt {2}}
$$

(3) $\lim_{z\to 0}\frac{\sin z}{z} = 1$ 故 $z = 0$ 为其可去奇点，则

$$
\operatorname{Res} [ f (z), 0 ] = c _ {- 1} = 0
$$

$$
\frac {\sin z}{z} = 1 - \frac {z ^ {2}}{3 !} + \frac {z ^ {4}}{5 !} - \dots 0 <   | z | <   + \infty
$$

则 $c_{-1}=0$ ，故原式=0。

(4) 在 $C$ 内 $f(z)$ 以 $z_{1} = 1, z_{2} = \pm 3\mathrm{i}$ 为其一级极点.

$$
\operatorname{Res} [ f (z), 1 ] = \lim _ {z \rightarrow 1} \frac {3 z ^ {3} + 2}{z ^ {2} + 9} = \frac {1}{2}
$$

$$
\operatorname{Res} [ f (z), 3 \mathrm{i} ] = \lim _ {z \rightarrow 3 \mathrm{i}} \frac {3 z ^ {3} + 2}{(z - 1) (z + 3 \mathrm{i})} = \frac {3 ^ {4} \mathrm{i} - 2}{1 8 + 6 \mathrm{i}}
$$

$$
\operatorname{Res} [ f (z), - 3 \mathrm{i} ] = \lim _ {z \rightarrow - 3 \mathrm{i}} \frac {3 z ^ {3} + 2}{(z - 1) (z - 3 \mathrm{i})} = \frac {3 ^ {4} \mathrm{i} + 2}{6 \mathrm{i} - 1 8}
$$

显见 $c_{-1} = 0$ ，故 $\operatorname{Res}[f(z),\infty ] = 0.$ 

(3) $\frac{2z}{3 + z^2} = f(z)$ 以 $z = \pm \sqrt{3}\mathrm{i}$ 为一级极点. $\lim_{z\to \infty}\frac{2z}{3 + z^2} = 0, z = \infty$ 为可去奇点.

$$
\begin{array}{r l}\operatorname{Res} [ f (z), \infty ]&= - \operatorname{Res} [ f (z), \sqrt {3} \mathrm{i} ] - \operatorname{Res} [ f (z), - \sqrt {3} \mathrm{i} ]\\&= - \lim _ {z \rightarrow \sqrt {3} \mathrm{i}} \frac {2 z}{z + \sqrt {3} \mathrm{i}} - \lim _ {z \rightarrow - \sqrt {3} \mathrm{i}} \frac {2 z}{z - \sqrt {3} \mathrm{i}} = - 1 - 1 = - 2\end{array}
$$

10. 设函数 $f(z)$ 在 $z = \infty$ 有可去奇点，求 $\operatorname{Res}[f(z), \infty]$ .

解 由于 $z = \infty$ 为 $f(z)$ 的可去奇点，则在 $R < |z| < +\infty$ 内有 $f(z) = c_0 + \frac{c_{-1}}{z} + \frac{c_{-2}}{z^2} + \cdots$ 故

$$
f ^ {2} (z) = \left(c _ {0} + \frac {c _ {- 1}}{z} + \frac {c _ {- 2}}{z ^ {2}} +, \dots\right) ^ {2} = c _ {0} + 2 c _ {0} c _ {1} \frac {1}{z} + \dots
$$

所以

$$
\operatorname{Res} [ f (z), \infty ] = - c _ {- 1} = - 2 c _ {0} c _ {- 1}
$$

11. 计算下列各积分, c 为正向圆周.

(1) $\oint \frac{\mathrm{d}z}{z^3(z^{10} - 2)},\quad C:|z| = 2;$ 

(2) $\oint_{C} \frac{z^3}{1 + z} \mathrm{e}^{\frac{1}{z}} \mathrm{d}z, \quad C: |z| = 2.$ 

解 $f(z) = \frac{1}{z^3(z^{10} - 2)}$ 在 $|z| = 2$ 内以 $z = 0$ 为三级极点，以 $z = 2^{\frac{1}{10}}\mathrm{e}^{\mathrm{i}\frac{k\pi}{5}}(k = 0,1,\dots ,9)$ 为一级极点.由 $\lim_{z\to \infty}\frac{1}{z^3(z^{10} - 2)} = 0.$ 知 $z = \infty$ 为其可去奇点，原式 $= 2\pi \mathrm{i}\sum_{k = 1}^{11}\operatorname {Res}[f(z),z_k] = -2\pi \mathrm{i}\operatorname {Res}[f(z),\infty ].$ 

在 $R < |z| < +\infty$ 内有 $f(z) = \frac{1}{z^{13}} \sum_{n=0}^{\infty} \left(\frac{2}{z^{10}}\right)^n$ ，故 $c_{-1} = 0$ 。所以 $\operatorname{Res}[f(z), \infty] = -c_{-1} = 0$ ，原式 $= 0$ 。

(2) 同上题, $f(z) = \frac{z^3}{1 + z} \mathrm{e}^{\frac{1}{z}}$ 有奇点, $z = -1$ 为一级极点, 而 $z = 0$ 为本性奇点, 同上题在 $2 < |z| < +\infty$ 内展开 $f(z)$ , 则

$$
\begin{array}{r l} f (z) & = \frac {z ^ {3}}{z \left(1 + \frac {1}{z}\right)} \mathrm{e} ^ {\frac {1}{z}} = \frac {z ^ {2}}{\left(1 + \frac {1}{z}\right)} \cdot \mathrm{e} ^ {\frac {1}{z}} \\ & = z ^ {2} \left(1 - \frac {1}{z} + \frac {1}{z ^ {2}} - \dots\right) \left(1 + \frac {1}{z} + \frac {1}{2 ! z ^ {2}} + \dots\right) \\ & = \left(z ^ {2} - z + 1 - \frac {1}{z} - \frac {1}{z ^ {2}} - \dots\right) \left(1 + \frac {1}{z} + \frac {1}{2 ! z ^ {2}} + \dots\right) \\ & = z ^ {2} + \frac {1}{2 !} - \frac {1}{3} \frac {1}{z} + \dots \end{array}
$$

得 $-c_{-1} = \frac{1}{3}$ 故 $I = 2\pi \mathrm{i}(c_{-1}) = -\frac{2}{3}\pi \mathrm{i}$ .

12. 试求下列各积分的值.

$$
\int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{a + \cos \theta} (a > 1)
$$

(3) $\int_{-\infty}^{\infty} \frac{\mathrm{d}x}{x^2 + 2x + 2}$ ; 

$$
\int_ {0} ^ {\pi} \frac {\cos 2 \theta}{1 - 2 a \cos \theta + a ^ {2}} \mathrm{d} \theta (a ^ {2} <   1)
$$

(5) $\int_{0}^{+\infty}\frac{x\sin x}{1^2 + x^2}\mathrm{d}x;$ 

(4) $\int_{-\infty}^{\infty} \frac{x \, \mathrm{d}x}{(1 + x^2)(x^2 + 2x + 2)}$ ; 

(6) $\int_{-\infty}^{\infty} \frac{(1 + x^2)\cos ux}{1 + x^2 + x^4} \, \mathrm{d}x$ ; 

(7) $\oint_{0}^{+\infty}\frac{\sin x}{x(1 + x^2)}\mathrm{d}x.$ 

解（1）令 $z = \mathrm{e}^{\mathrm{i}\theta}$ ，则 $\cos \theta = \frac{1}{2} (z + z^{-1}),\mathrm{d}\theta = \frac{\mathrm{d}z}{\mathrm{i}z},I = \frac{2}{\mathrm{i}}\oint_{|z| = 1}$ $\cdot \frac{\mathrm{d}z}{(z - \alpha)(z - \beta)}$ ，其中 $\alpha = -a + \sqrt{a^2 - 1},\beta = -a - \sqrt{a^2 - 1},2\beta = 1,|\alpha | <   1,\mid$ $\beta | > 1$ ，应用留数定理 $I = \frac{2\pi}{\sqrt{a^2 - 1}}.$ 

(2) $f(z) = \frac{\cos 2\theta}{1 - 2a\cos\theta + a^2}$ 为偶函数，故 $\int_0^\pi \frac{\cos 2\theta}{1 - 2a\cos\theta + a^2}\mathrm{d}\theta = \frac{1}{2}\int_0^{2\pi}\frac{\cos 2\theta}{1 - 2a\cos\theta + a^2}\mathrm{d}\theta .$ 由于 $-1 < a < 1, f(z)$ 的分母 $1 - 2a\cos \theta + a^2 = (1 - a)^2 + 2a(1 - \cos \theta)$ 在 $0 \leqslant \theta \leqslant 2\pi$ 上不为零，因而积分是有意义的，由于 $\cos 2\theta = \frac{1}{2}(z^2 + z^{-2})$ 

$$
\begin{array}{l} I = \oint_ {| z | = 1} \frac {z ^ {2} + z ^ {- 2}}{2} \cdot \frac {1}{1 - 2 a \frac {z + z ^ {- 1}}{2} + a ^ {2}} \cdot \frac {\mathrm{d} z}{\mathrm{i} z} \\ = \oint_ {| z | = 1} \frac {1 + z ^ {4}}{2 \mathrm{i} z ^ {2} (z - a z ^ {2} - a + a ^ {2} z)} \mathrm{d} z \\ = \oint_ {| z | = 1} \frac {1 + z ^ {4}}{2 \mathrm{i} z ^ {2} (1 - a z) (z - a)} \mathrm{d} z = \oint_ {| z | = 1} F (z) \mathrm{d} z \end{array}
$$

$F(z)$ 只有 $z = 0$ ，与 $z = a$ 在 $|z| < 1$ 内，

$$
\operatorname{Res} [ F (z), 0 ] = \lim _ {z \rightarrow 0} \frac {\mathrm{d}}{\mathrm{d} z} \left\{z ^ {2} \cdot \frac {1 + z ^ {4}}{2 \mathrm{i} z ^ {2} (1 - a z) (z - a)} \right\} = - \frac {1 + a ^ {2}}{2 \mathrm{i} a ^ {2}}
$$

$$
\operatorname{Res} [ F (z), a ] = \lim _ {z \rightarrow a} \left[ \right. (z - a) \cdot \frac {1 + z ^ {4}}{2 \mathrm{i} z ^ {2} (1 - a z) (z - a)} \left. \right\rvert = \frac {1 + a ^ {4}}{2 \mathrm{i} a ^ {2} (1 - a ^ {2})}
$$

从而

$$
\begin{array}{r l} I & = 2 \pi \mathrm{i} \left\{\operatorname{Res} [ F (z), 0 ] + \operatorname{Res} [ F (z), a ] \right\} \\ & = 2 \pi \mathrm{i} \left\{- \frac {1 + a ^ {2}}{2 \mathrm{i} a ^ {2}} + \frac {1 + a ^ {4}}{2 \mathrm{i} a ^ {2} (1 - a ^ {2})} \right\} = \frac {2 \pi a ^ {2}}{1 - a ^ {2}} \end{array}
$$

则原式 $= \frac{1}{2} I = \frac{\pi a^2}{1 - a^2}$ 

(3) $R(z) = \frac{1}{z^2 + 2z + 2}$ 的奇点为 $z = -1 \pm i$ ，而在 $\operatorname{Im} z > 0$ 内只有一级极点 $z = -1 + i$ ，故

$$
\begin{array}{r l}\operatorname{Res} [ R (z), - 1 + \mathrm{i} ]&= \lim _ {z \rightarrow - 1 + \mathrm{i}} \left[ (z + 1 - \mathrm{i}) \frac {1}{(z + 1 - \mathrm{i}) (z + 1 + \mathrm{i})} \right]\\&= \lim _ {z \rightarrow - 1 + \mathrm{i}} \frac {1}{z + 1 + \mathrm{i}} = - \frac {\mathrm{i}}{2}\end{array}
$$

则

$$
I = 2 \pi \mathrm{iRes} [ R (z), - 1 + \mathrm{i} ] = \pi
$$

(4) $R(z) = \frac{z}{(1 + z^2)(z^2 + 2z + 2)}$ 以 $z = \pm \mathrm{i}, z = -1 \pm \mathrm{i}$ 为孤立奇点，而在 $\operatorname{Im} z > 0$ 内有 $z_1 = \mathrm{i}$ ，与 $z_2 = -1 + \mathrm{i}$ ，为其一级极点，故有

$$
\operatorname{Res} [ R (z), \mathrm{i} ] = \lim _ {z \rightarrow \mathrm{i}} \frac {z}{(z + \mathrm{i}) (z ^ {2} + 2 z + 2)} = \frac {\mathrm{i}}{2 \mathrm{i} \cdot (1 + 2 \mathrm{i})} = \frac {\mathrm{i}}{2 \mathrm{i} - 4}
$$

$$
\operatorname{Res} [ R (z), - 1 + \mathrm{i} ] = \lim _ {z \rightarrow - 1 + \mathrm{i}} \frac {z}{(1 + z ^ {2}) (z + 1 + \mathrm{i})} = \frac {- 1 + \mathrm{i}}{(1 - 2 \mathrm{i}) \cdot 2 \mathrm{i}} = \frac {- 1 + \mathrm{i}}{2 \mathrm{i} + 4}
$$

$$
I = 2 \pi \mathrm{i} \sum \operatorname{Res} [ f (z), z _ {k} ] = 2 \pi \mathrm{i} \left[ \frac {\mathrm{i}}{2 \mathrm{i} - 4} + \frac {- 1 + \mathrm{i}}{2 \mathrm{i} + 4} \right] = - \frac {\pi}{5}
$$

$$
\int_ {0} ^ {\infty} \frac {x \sin x}{1 + x ^ {2}} \mathrm{d} x = \frac {1}{2} \int_ {- \infty} ^ {\infty} \frac {x \sin x}{1 + x ^ {2}} \mathrm{d} x = \frac {1}{2} \operatorname{Im} \left\{\int_ {- \infty} ^ {\infty} \frac {x \mathrm{e} ^ {\mathrm{i} x}}{1 + x ^ {2}} \mathrm{d} x \right\}
$$

对于 $I = \int_{-\infty}^{\infty}\frac{x\mathrm{e}^{\mathrm{i}x}}{1 + x^2}\mathrm{d}x$ ，令 $R(z) = \frac{z}{1 + z^2}$ ，则 $z = \mathrm{i}$ 为 $\operatorname {Im}z > 0$ 内的 $R(z)$ 的一级极点，故有

$$
\operatorname{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} z}, \mathrm{i} ] = \lim _ {z \rightarrow \mathrm{i}} (z - \mathrm{i}) \frac {z \mathrm{e} ^ {\mathrm{i} z}}{(z - \mathrm{i}) (z + \mathrm{i})} = \frac {\mathrm{e} ^ {- 1}}{2}
$$

$I = \pi \mathrm{e}^{-1}\mathrm{i},$ 则原式 $= \frac{\pi}{2}\mathrm{e}^{-1}$ 

(6) 若 $f(-x) = f(x)$ ，则

$$
\int_ {0} ^ {+ \infty} f (x) \cos u x \mathrm{d} x = \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ \mathrm{e} ^ {\mathrm{i} a z} f (z), a _ {k} ]
$$

其中 $a_{1}, a_{2}, \cdots, a_{n}$ 为 $f(z)$ 在 Imz > 0 内的全部孤立奇点.

注意到 $f(z) = \frac{1 + z^2}{1 + z^2 + z^4}$ 在 $\operatorname{Im}z > 0$ 内有孤立奇点 $z_1 = \mathrm{e}^{\mathrm{i}\frac{\pi}{3}}, z_2 = \mathrm{e}^{\mathrm{i}\frac{2}{3}\pi}$ ，且为一级极点.

于是由上述公式,得

$$
\int_ {- \infty} ^ {+ \infty} \frac {(1 + x ^ {2}) \cos u x}{1 + x ^ {2} + x ^ {4}} \mathrm{d} x = 2 \int_ {0} ^ {+ \infty} \frac {(1 + x ^ {2}) \cos u x}{1 + x ^ {2} + x ^ {4}} \mathrm{d} x
$$

$$
\begin{array}{l} = 2 \pi \mathrm{i} \left\{\operatorname{Res} \left[ \mathrm{e} ^ {\mathrm{i} u z} \frac {1 + z ^ {2}}{1 + z ^ {2} + z ^ {4}}, \mathrm{e} ^ {\mathrm{i} \frac {5}{3}} \right] \right. \\ \left. + \operatorname{Res} \left[ \mathrm{e} ^ {\mathrm{i} u z} \frac {1 + z ^ {2}}{1 + z ^ {2} + z ^ {4}}, \mathrm{e} ^ {\mathrm{i} \frac {2}{3} \pi} \right] \right\} \end{array}
$$

而

$$
\begin{array}{r l} \mathrm{Res} \Big [ \mathrm{e} ^ {\mathrm{i} u z} \frac {1 + z ^ {2}}{1 + z ^ {2} + z ^ {4}}, \mathrm{e} ^ {\mathrm{i} \frac {\pi}{3}} \Big ] & = \lim _ {z \to \mathrm{e} ^ {\mathrm{i} \frac {\pi}{3}}} \Big [ (z - \mathrm{e} ^ {\mathrm{i} \frac {\pi}{3}}) \mathrm{e} ^ {\mathrm{i} u z} \frac {1 + z ^ {2}}{(z - \mathrm{e} ^ {\mathrm{i} \frac {\pi}{3}}) (z - \mathrm{e} ^ {- \mathrm{i} \frac {\pi}{3}}) (z ^ {2} + z + 1)} \Big ] \\ & = \mathrm{e} ^ {\mathrm{i} u \left(\frac {1}{2} + \mathrm{i} \frac {\sqrt {3}}{2}\right)} \frac {1 + \mathrm{e} ^ {\mathrm{i} \frac {2}{3} \pi}}{2 \mathrm{i} \frac {\sqrt {3}}{2} (\mathrm{e} ^ {\mathrm{i} \frac {2}{3} \pi} + \mathrm{e} ^ {\mathrm{i} \frac {\pi}{3}} + 1)} = \frac {1}{2 \sqrt {3} \mathrm{i}} \mathrm{e} ^ {- \frac {\sqrt {3} u}{2}} \mathrm{e} ^ {\mathrm{i} \frac {u}{2}} \end{array}
$$

$$
\begin{array}{r l}\mathrm{Res} \left[ \mathrm{e} ^ {\mathrm{i} u z} \frac {1 + z ^ {2}}{1 + z ^ {2} + z ^ {4}}, \mathrm{e} ^ {\mathrm{i} \frac {2}{3} \pi} \right]&= \lim _ {z \rightarrow \mathrm{e} ^ {\mathrm{i} \frac {2}{3} \pi}} \left[ (z - \mathrm{e} ^ {\mathrm{i} \frac {2}{3} \pi}) \frac {\mathrm{e} ^ {\mathrm{i} u z} (1 + z ^ {2})}{(z ^ {2} - z + 1) (z - \mathrm{e} ^ {\mathrm{i} \frac {2}{3} \pi}) (z - \mathrm{e} ^ {- \mathrm{i} \frac {2}{3} \pi})} \right]\\&= \mathrm{e} ^ {\mathrm{i} u \left(- \frac {1}{2} + \frac {\sqrt {3}}{2} \mathrm{i}\right)} \frac {1 + \mathrm{e} ^ {\mathrm{i} \frac {4}{3} \pi}}{\left(\mathrm{e} ^ {\mathrm{i} \frac {4}{3} \pi} - \mathrm{e} ^ {\mathrm{i} \frac {2}{3} \pi} + 1\right) 2 \mathrm{i} \frac {\sqrt {3}}{2}} = \frac {1}{2 \sqrt {3} \mathrm{i}} \mathrm{e} ^ {- \frac {\sqrt {3} u}{2}} \mathrm{e} ^ {- \mathrm{i} \frac {u}{2}}\end{array}
$$

于是

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {(1 + x ^ {2}) \cos u x}{1 + x ^ {2} + x ^ {4}} \mathrm{d} x & = 2 \pi \mathrm{i} \left[ \frac {1}{2 \sqrt {3} \mathrm{i}} \mathrm{e} ^ {- \frac {\sqrt {3}}{2} u} \mathrm{e} ^ {\mathrm{i} \frac {u}{2}} + \frac {1}{2 \sqrt {3} \mathrm{i}} \mathrm{e} ^ {- \frac {\sqrt {3} u}{2}} \cdot \mathrm{e} ^ {- \mathrm{i} \frac {u}{2}} \right] \\ & = \frac {\pi}{\sqrt {3}} \mathrm{e} ^ {- \frac {\sqrt {3} u}{2}} 2 \cos \frac {u}{2} = \frac {2 \pi}{\sqrt {3}} \mathrm{e} ^ {- \frac {\sqrt {3} u}{2}} \cdot \cos \frac {u}{2} \end{array}
$$

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x (1 + x ^ {2})} \mathrm{d} x = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {\sin x}{x (1 + x ^ {2})} \mathrm{d} x = \frac {1}{2} \operatorname{Im} \left\{\int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x (1 + x ^ {2})} \mathrm{d} x \right\}
$$

对于 $I = \int_{-\infty}^{+\infty}\frac{\mathrm{e}^{\mathrm{i}x}}{x(1 + x^2)}\mathrm{d}x,R(z) = \frac{1}{z(1 + z^2)}$ ，则 $z = \mathrm{i}$ 为 $R(z)$ 在 $\operatorname {Im}z > 0$ 内的一级极点，而 $z = 0$ 为 $R(z)$ 在实轴上的一级极点，故有

$$
\operatorname{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} z}, 0 ] = \frac {\mathrm{e} ^ {\mathrm{i} z}}{3 z ^ {2} + 1} \Big | _ {z = 0} = 1
$$

$$
\operatorname{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} z}, \mathrm{i} ] = \frac {\mathrm{e} ^ {\mathrm{i} z}}{3 z ^ {2} + 1} \Big | _ {z = \mathrm{i}} = - \frac {1}{2 \mathrm{e}}
$$

故

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x \left(1 + x ^ {2}\right)} \mathrm{d} x = \frac {\pi}{2} \left(1 - \frac {1}{\mathrm{e}}\right)
$$

B 类

1. 讨论下列各函数在扩充复平面上有哪些孤立奇点？各属于哪一种类型？如果是极点，请指出它的级。

(1) $\sin \frac{z}{z + 1}$ ; (2) $\mathrm{e}^{z + \frac{1}{z}}$ ; (3) $\sin z \cdot \sin \frac{1}{z}$ ; (4) $\frac{\mathrm{sh}z}{\mathrm{ch}z}$ ; (5) $\sin \left[\frac{1}{\sin \frac{1}{z}}\right]$ ; (6) $\tan^2 z$ ; (7) $\frac{1}{\sin z - \sin a}$ ; (8) $\mathrm{e}^{\tan \frac{1}{z}}$ . 

解 (1) $\sin \frac{z}{z + 1}$ 在 $0 < |z + 1| < +\infty$ 内解析. 则 $z = \infty, z = -1$ 为其孤立奇点，且在 $0 < |z + 1| < +\infty$ 内有洛朗展开式 $\sin \left(\frac{z}{z + 1}\right) = \sin \left(1 - \frac{1}{z + 1}\right) = \sin 1 \cos \frac{1}{z + 1} - \cos 1 \sin \frac{1}{z + 1}$ $= \sin 1 \sum_{n=0}^{\infty} (-1)^n \frac{1}{2n!} \frac{1}{(z + 1)^{2n}} - \cos 1 \sum_{n=0}^{\infty} (-1)^n \frac{1}{(2n + 1)!} \frac{1}{(z + 1)^{2n + 1}}$ 

由此知 $z = -1$ 为其本性奇点，而 $z = \infty$ 为其可去奇点.

(2) $\mathrm{e}^{z + \frac{1}{z}}$ 在 $0 < |z| < +\infty$ 内解析，故 $z = 0, \infty$ 为其孤立奇点， $\mathrm{e}^z \cdot \mathrm{e}^{\frac{1}{z}} = \left(\sum_{n=0}^{\infty} \frac{z^n}{n!}\right) \left(\sum_{n=0}^{\infty} \frac{1}{n!} \frac{1}{z^n}\right)$ .

a. $z = 0$ 为 $\mathrm{e}^z$ 的解析点，而为 $\mathrm{e}^{\frac{1}{z}}$ 的本性奇点，故 $z = 0$ 为 $\mathrm{e}^{z + \frac{1}{z}}$ 的本性奇点.

b. $z = \infty$ 为 $\mathrm{e}^z$ 的本性奇点，而为 $\mathrm{e}^{\frac{1}{z}}$ 的解析点，故 $z = \infty$ 亦为 $\mathrm{e}^{z + \frac{1}{z}} = \mathrm{e}^z\cdot \mathrm{e}^{\frac{1}{z}}$ 的本性奇点.

(3) $\sin z \cdot \sin \frac{1}{z}$ 在 $0 < |z| < +\infty$ 内解析. 故 $z = 0, \infty$ 为其孤立奇点.

a. $z = 0$ 为 $\sin z$ 的解析点，而为 $\sin \frac{1}{z}$ 的本性奇点.

b. $z = \infty$ 为 $\sin z$ 的本性奇点，而为 $\sin \frac{1}{z}$ 的可去奇点. 故 $z = 0, \infty$ 为 $\sin z \cdot \sin \frac{1}{z}$ 的本性奇点.

(4) 由 $\frac{\mathrm{sh}z}{\mathrm{ch}z}$ 知 $\operatorname{ch} z = \frac{\mathrm{e}^z + \mathrm{e}^{-z}}{2} = 0 \Rightarrow \mathrm{e}^z = -\mathrm{e}^{-z} \Rightarrow \mathrm{e}^{2z} = -1 \Rightarrow z = \left(k + \frac{1}{2}\right)\pi i$ ，故 $z = \left(k + \frac{1}{2}\right)\pi i$ 为 $\operatorname{ch} z$ 的一级零点。故为 $\frac{\mathrm{sh}z}{\mathrm{ch}z}$ 的一级极点。当 $k \to \infty$ 时， $z \to \infty$ 则 $z = \infty$ 为其极点的极限点。

(5) 令 $w = \sin \frac{1}{z}$ , 则 $f(z) = \sin w$ , 由于 $\sin w$ 只有惟一的奇点, 即本性奇点 $w = \infty$ , 与之对应的是 $\sin \frac{1}{z}$ 的零点, 即 $z = \frac{1}{k\pi} (k = \pm 1, \pm 2, \dots)$ 与 $z = \infty$ , 于是它们都是 $f(z)$ 的本性奇点.

$z = 0$ 是 $f(z)$ 的本性奇点列 $\left|\frac{1}{k\pi}\right|$ 的极限点，是个非孤立奇点.

(6) $\tan^2 (z) = f(z) = \frac{\sin^2 z}{\cos^2 z},\cos z = 0\Rightarrow z = \left(k + \frac{1}{2}\right)\pi (k = 0,\pm 1,\dots)$ , 故 $z =$ 

$\left(k + \frac{1}{2}\right)\pi$ 为其一级极点，而 $z = \infty$ 为极点的极限点.

(7) 因 $\sin z - \sin a$ 仅以 $k\pi + (-1)^{k}a$ ( $k = 0, \pm 1, \cdots$ ) 为孤立零点，又因为 $(\sin z - \sin a)\bigg|_{z=k\pi+(-1)^{k}a} = \cos\left[k\pi + (-1)^{k}a\right] = (-1)^{k} \cdot \cos a. (\sin z - \sin a)^{\prime\prime}\bigg|_{z=k\pi+(-1)^{k}a} = -\sin\left[k\pi + (-1)^{k}a\right] = -\sin a$ ，有：

a. 当 $\cos a \neq 0$ 时, $k\pi + (-1)^{k}a (k = 0, \pm 1, \cdots)$ 各为 $\frac{1}{\sin z - \sin a}$ 的一级极点.
b. 当 $\cos a = 0$ 时，必然 $\sin a \neq 0$ ，因而 $k\pi + (-1)^{k}a \quad (k = 0, \pm 1, \cdots)$ 各为 $\frac{1}{\sin z - \sin a}$ 的二级极点.

又因极点列 $\{k\pi + (-1)^k a\} \to \infty$ ( $k \to \infty$ ), 故 $z = \infty$ 为非孤立奇点.

(8) 令 $w = \tan \frac{1}{z}$ , 则 $f(z) = e^{w}$ 因 $\lim_{z \to z_k} \tan \frac{1}{z} = \infty$ , 所以 $z_k = \frac{1}{\left(k + \frac{1}{2}\right)\pi} (k = 0, \pm 1, \cdots)$ 都是 $f(z)$ 的本性奇点. 当 $k \to \infty$ 时, $z_k \to 0$ , 故 $z = 0$ 为 $f(z)$ 的本性奇点列的极限点, 而 $z = \infty$ 是 $f(z)$ 的可去奇点, 因为 $\lim_{z \to \infty} f(z) = \lim_{z \to \infty} e^{\tan \frac{1}{z}} = 1 \neq \infty$ , 只要取 $f(\infty) = 1, z = \infty$ 就是 $f(z)$ 的解析点.

2. 假设解析函数 $f(z)$ 在 $z_0$ 点有 $m$ 级零点，试问函数 $F(z) = \int_{z_0}^z f(\xi) \, \mathrm{d}\xi$ 在点 $z_0$ 的性质如何？

解 由题设知, $f(z)=(z-z_{0})^{m}\varphi(z)$ , $\varphi(z)$ 在 $|z-z_{0}|<\delta$ 解析, $\varphi(z_{0})\neq0$ ,而 $F'(z)=\left(\int_{z_{0}}^{z}f(\xi)\mathrm{d}\xi\right)^{\prime}=f(z)-f(z_{0})=f(z)$ 可知, $F(z)$ 在 $z_{0}$ 点有 $m+1$ 级零点.

3. 设 $f(z)$ 在 $z$ 平面上解析, $f(z) = \sum_{n=0}^{\infty} \alpha_n z^n$ , 则对任一正数 $k$ , 求 $\operatorname{Res}\left[\frac{f(z)}{z^k}, 0\right]$ .

解 由题设知, 在 $0 < |z| < +\infty$ 内, $\frac{f(z)}{z^k}$ 解析, 故 $z = 0$ 为其孤立奇点.

$$
\frac {f (z)}{z ^ {k}} = \frac {1}{z ^ {k}} \sum_ {n = 0} ^ {\infty} \alpha_ {n} z ^ {n} = \sum_ {n = 0} ^ {\infty} \alpha_ {n} \cdot z ^ {n - k}
$$

因 $\operatorname{Res}\left[\frac{f(z)}{zk}, 0\right] = c_{-1}$ 故当 $n - k = -1 \Rightarrow n = k - 1$ 时，有 $c_{-1} = \alpha_{k-1}$ 所以 $\operatorname{Res}\left[\frac{f(z)}{z^k}, 0\right] = \alpha_{k-1}$ .

4. 计算下列各积分.

(1) $\frac{1}{2\pi\mathrm{i}}\oint_{C}\frac{\mathrm{e}^{zt}}{1 + z^2}\mathrm{d}z,\quad C:|z| = 2;$ 

(2) $\oint_{C} \tan(\pi z) dz, \quad C: |z| = 3$ ; 

(3) $\oint_{C} z^{n} \mathrm{e}^{\frac{2}{z}} \mathrm{d}z, \quad C: |z| = r, n$ 为整数；

(4) $\oint_{C} \mathrm{th}z \, \mathrm{d}z, \quad C: |z - 2i| = 1.$ 

解 (1) $z = \pm \mathrm{i}$ 为 $f(z) = \frac{\mathrm{e}^{zt}}{1 + z^2}$ 的一级极点. 故由留数基本定理.

$$
I = \frac {1}{2 \pi \mathrm{i}} \cdot 2 \pi \mathrm{i} [ \operatorname{Res} [ f (z), \mathrm{i} ] + \operatorname{Res} [ f (z), - \mathrm{i} ] ]
$$

$$
\operatorname{Res} [ f (z), \mathrm{i} ] = \lim _ {z \rightarrow \mathrm{i}} (z - \mathrm{i}) \frac {\mathrm{e} ^ {z t}}{(z - \mathrm{i}) (z + \mathrm{i})} = \frac {\mathrm{e} ^ {\mathrm{i} t}}{2 \mathrm{i}}
$$

$$
\operatorname{Res} [ f (z), - \mathrm{i} ] = \lim _ {z \rightarrow - \mathrm{i}} (z + \mathrm{i}) \frac {\mathrm{e} ^ {z t}}{(z + \mathrm{i}) (z - \mathrm{i})} = \frac {\mathrm{e} ^ {- \mathrm{i} t}}{- 2 \mathrm{i}}
$$

所以

$$
I = \frac {\mathrm{e} ^ {\mathrm{i} t}}{2 \mathrm{i}} - \frac {\mathrm{e} ^ {- \mathrm{i} t}}{2 \mathrm{i}} = \frac {\mathrm{e} ^ {\mathrm{i} t} - \mathrm{e} ^ {- \mathrm{i} t}}{2 \mathrm{i}} = \sin t
$$

(2) $f(z) = \tan \pi z$ 在 $|z| = 3$ 内有一级极点 $z_{k} = k + \frac{1}{2}$ （ $k = 0, \pm 1, \pm 2, -3$ ），故 $\operatorname{Res}\left[\tan \pi z, k + \frac{1}{2}\right] = \frac{\sin \pi z}{(\cos \pi z)}\Big|_{z = k + \frac{1}{2}} = -\frac{1}{\pi}$ . 由留数定理 $\oint_{C} \tan \pi z \mathrm{d}z = 12\mathrm{i}$ 

(3) $z^n \cdot \mathrm{e}^{\frac{2}{z}} = f(z)$ 在 $0 < |z| + \infty$ 内解析. 则 $z = 0$ 为其孤立奇点, 且为本性奇点, 故可展开为洛朗级数.

$$
f (z) = z ^ {n} \cdot \mathrm{e} ^ {\frac {2}{z}} = z ^ {n} \sum_ {n = 0} ^ {\infty} \frac {1}{n !} \left(\frac {2}{z}\right) ^ {n} = z ^ {n} \left(1 + \frac {1}{1 !} \frac {2}{z} + \frac {1}{2 !} \frac {2 ^ {2}}{z ^ {2}} + \dots\right)
$$

a. 当 $n < -1$ 时, $C_{-1} = 0$ 即 $\operatorname{Res}[f(z), 0] = 0$ .

b. 当 $n \geqslant -1$ 时, $C_{-1} = \frac{2^{n+1}}{(n+1)!}$ 即 $\operatorname{Res}[f(z), 0] = \frac{2^{n+1}}{(n+1)!}$ .

(4) $f(z) = \operatorname{th} z = \frac{\operatorname{sh} z}{\operatorname{ch} z}, z_k = \left(k + \frac{1}{2}\right) \pi i$ 为其一级极点 $(k = 0, \pm 1, \cdots) k = 0$ 时， $z_0 = \frac{\pi}{2} i$ 在 $|z - 2i| = 1$ 内，则

$$
\operatorname{Res} [ f (z), z _ {0} ] = \operatorname{sh} z _ {0} / \operatorname{ch} ^ {\prime} z _ {0} = 1
$$

故 $I = 2\pi \mathrm{i}$ 

5. 若 $f(z)$ 和 $g(z)$ 在点 $z_0$ 处解析，而且 $f(z_0) \neq 0, g(z)$ 以 $z_0$ 为二级零点，证明： $\operatorname{Res}\left[\frac{f(z)}{g(z)}, z_0\right] = \frac{a_1b_2 - a_0b_3}{b_2^2}$ ，其中 $a_k = \frac{1}{k!} f^{(k)}(z_0), b_k = \frac{1}{k!} g^{(k)}(z_0), k =$ 

0,1,2,3. 

证 由题设知, 在点 $z_0$ 的邻域内有表示式

$$
f (z) = \sum_ {n = 0} ^ {\infty} \alpha_ {n} (z - z _ {0}) ^ {n}, g (z) = \sum_ {n = 0} ^ {\infty} \beta_ {n} (z - z _ {0}) ^ {n}
$$

其中 $\alpha_{n}=\frac{f\binom{n}{z_{0}}}{n!},\alpha_{0}\neq0;\beta_{n}=\frac{g^{(n)}(z_{0})}{n!}(n=0,1,\cdots)$ ，若 $z_{0}$ 是 $g(z)$ 的二级零点，则 $\beta_{0}=\beta_{1}=0,\beta_{2}\neq0$ ，令 $g(z)=(z-z_{0})^{2}\varphi(z)$ 。易知 $\varphi(z)=\beta_{2}+\beta_{3}(z-z_{0})+\cdots+$ $\beta_{n+2}(z-z_{0})^{n}+\cdots$ ，且 $\varphi(z_{0})\neq0\Rightarrow$ 在 $z_{0}$ 的邻域内 $\varphi(z)\neq0$ ，此时， $\frac{f(z)}{g(z)}=\frac{f(z)}{(z-z_{0})^{2}\varphi(z)}$ ，以 $z_{0}$ 为二级极点。由公式有

$$
\begin{array}{r l}\operatorname{Res} \left[ \frac {f (z)}{g (z)}, z _ {0} \right]&= \lim _ {z \rightarrow z _ {0}} \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - z _ {0}) ^ {2} \cdot \frac {f (z)}{g (z)} \right] = \lim _ {z \rightarrow z _ {0} ^ {c}} \frac {f ^ {\prime} (z) \varphi (z) - f (z) \varphi^ {\prime} (z)}{\varphi^ {2} (z)}\\&= \frac {f ^ {\prime} (z _ {0}) \varphi (z _ {0}) - f (z _ {0}) \varphi^ {\prime} (z _ {0})}{\varphi (z _ {0}) ^ {2}}\end{array}
$$

将 $\varphi(z_0) = \beta_2 = \frac{g''(z_0)}{2}, \varphi'(z_0) = \beta_3 = \frac{g'''(z_0)}{6}$ 代入上式有结论.

6. 试求下列各积分的值.

$$
\int_ {0} ^ {\pi} \frac {\mathrm{d} \theta}{a ^ {2} + \sin^ {2} \theta} (a > 0); \tag {1}
$$

(2) $\int_{0}^{2\pi}\frac{(1 + 2\cos\theta)^{n}\cos n\theta}{1 - a - 2a\cos\theta}\mathrm{d}\theta (-1 <   a <   \frac{1}{3},n$ 为自然数）；

$$
\int_ {- \infty} ^ {\infty} \frac {\mathrm{d} x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} (a > 0, b > 0); \tag {3}
$$

$$
\int_ {0} ^ {\infty} \frac {\cos x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x; \tag {4}
$$

(5) $\int_{0}^{\infty} \frac{x^{2} - b^{2}}{x^{2} + b^{2}} \cdot \frac{\sin ax}{x} \, \mathrm{d}x (a > 0)$ . 

解 (1)

$$
\begin{array}{l} I = \int_ {0} ^ {\pi} \frac {\mathrm{d} \theta}{a ^ {2} + \frac {1}{2} - \frac {1}{2} \cos 2 \theta} \xlongequal {x = 2 \theta} \int_ {0} ^ {2 \pi} \frac {\mathrm{d} x}{(2 a ^ {2} + 1) - \cos x} \\ = \oint_ {| z | = 1} \frac {1}{(2 a ^ {2} + 1) - \frac {z ^ {2} + 1}{2 z}} \frac {\mathrm{d} z}{\mathrm{i} z} \\ = 2 \mathrm{i} \oint_ {| z | = 1} \frac {\mathrm{d} z}{z ^ {2} - 2 (2 a ^ {2} + 1) z + 1} \end{array}
$$

而被积函数 $f(z) = \frac{1}{z^2 - 2(2a^2 + 1)z + 1}$ 在 $|z| < 1$ 内只有一级极点 $z_0 = 2a^2 + 1 - 2a\sqrt{a^2 + 1}$ ，则

$$
\operatorname{Res} [ f (z), z _ {0} ] = \lim _ {z \rightarrow z _ {0}} \frac {1}{[ z ^ {2} - 2 (2 a ^ {2} + 1) z + 1 ]} = \frac {- 1}{4 a \sqrt {a ^ {2} + 1}}
$$

所以

$$
\begin{array}{c} I = 2 \pi \mathrm{i} \cdot 2 \mathrm{i} \frac {- 1}{4 a \sqrt {a ^ {2} + 1}} = \frac {\pi}{a \sqrt {a ^ {2} + 1}} \\ \int_ {0} ^ {2 \pi} \frac {(1 + 2 \cos \theta) ^ {n} \cos n \theta}{1 - a - 2 a \cos \theta} \mathrm{d} \theta = \operatorname{Re} \left\{\int_ {0} ^ {2 \pi} \frac {(1 + 2 \cos \theta) ^ {n} \mathrm{e} ^ {\mathrm{i} n \theta}}{1 - a - 2 a \cos \theta} \mathrm{d} \theta \right\} \end{array}\tag{2}
$$

令 $\mathrm{e}^{\mathrm{i}\theta} = z$ ，则

$$
\begin{array}{l}\int_ {0} ^ {2 \pi} \frac {(1 + 2 \cos \theta) ^ {n} e ^ {\mathrm{i} n \theta}}{1 - a - 2 a \cos \theta} d \theta\\= \oint_ {| z | = 1} \frac {\left(1 + 2 \frac {z ^ {2} + 1}{2 z}\right) ^ {n} z ^ {n}}{1 - a - 2 a \frac {z ^ {2} + 1}{2 z}} \cdot \frac {1}{i z} d z = \oint_ {| z | = 1} \frac {(z ^ {2} + z + 1) ^ {n}}{- i [ a z ^ {2} + (a - 1) z + a ]} d z\\= i \cdot 2 \pi i \cdot \operatorname{Res} \left[ \frac {(z ^ {2} + z + 1) ^ {n}}{a z ^ {2} + (a - 1) z + a}, \frac {1 - a - \sqrt {1 - 2 a - 3 a ^ {2}}}{2 a} \right]\\= - 2 \pi \lim _ {z \rightarrow z _ {1}} (z - z _ {1}) \frac {(z ^ {2} + z + 1) ^ {n}}{a (z - z _ {1}) (z - z _ {2})} = - 2 \pi \frac {(z _ {1} ^ {2} + z _ {1} + 1) ^ {n}}{a (z _ {1} - z _ {2})}\\= \frac {2 \pi}{a} \left\{\left[ (1 - a) ^ {2} - 2 (1 - a) \sqrt {1 - 2 a - 3 a ^ {2}} + (1 - 2 a - 3 a ^ {2}) \right. \right.\\\left. + 2 a (1 - a) - 2 a \sqrt {1 - 2 a - 3 a ^ {2}} + 4 a ^ {2} \right] / 4 a ^ {2} \left| ^ {n} / \frac {2 \sqrt {1 - 2 a - 3 a ^ {2}}}{2 a} \right.\\= \frac {2 \pi}{\sqrt {1 - 2 a - 3 a ^ {2}}} \left(\frac {1 - a - \sqrt {1 - 2 a - 3 a ^ {2}}}{2 a ^ {2}}\right) ^ {n}\end{array}
$$

于是

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {(1 + 2 \cos \theta) ^ {n} \cos n \theta}{1 - a - 2 a \cos \theta} \mathrm{d} \theta & = \operatorname{Re} \left\{\frac {2 \pi}{\sqrt {1 - 2 a - 3 a ^ {2}}} \left(\frac {1 - a - \sqrt {1 - 2 a - 3 a ^ {2}}}{2 a ^ {2}}\right) ^ {n} \right\} \\ & = \frac {2 \pi}{\sqrt {1 - 2 a - 3 a ^ {2}}} \left(\frac {1 - a - \sqrt {1 - 2 a - 3 a ^ {2}}}{2 a ^ {2}}\right) ^ {n} \end{array}
$$

此处

$$
z _ {1} = \frac {1 - a - \sqrt {1 - 2 a - 3 a ^ {2}}}{2 a}, \quad z _ {2} = \frac {1 - a + \sqrt {1 - 2 a - 3 a ^ {2}}}{2 a}
$$

(3) $R(z) = \frac{1}{(z^2 + a^2)(z^2 + b^2)}$ ，在 $\operatorname{Im} z > 0$ 内以 $z = a\mathrm{i}$ 与 $z = b\mathrm{i}$ 为其一级极点.

$$
\operatorname{Res} [ f (z), a \mathrm{i} ] = \lim _ {z \rightarrow a \mathrm{i}} (z - a \mathrm{i}) \frac {1}{(z - a \mathrm{i}) (z + a \mathrm{i}) (z ^ {2} + b ^ {2})} = \frac {1}{2 a \mathrm{i}} \cdot \frac {1}{b ^ {2} - a ^ {2}}
$$

$$
\begin{array}{r l} {\mathrm{Res} [ R (z), b \mathrm{i} ] = \lim _ {z \to b \mathrm{i}} (z - b \mathrm{i})   \frac {1}{(z - b \mathrm{i}) (z + b \mathrm{i}) (z ^ {2} + a ^ {2})} = \frac {1}{2 b \mathrm{i}} \cdot \frac {1}{a ^ {2} - b ^ {2}}} \\ & {I = 2 \pi \mathrm{i} \Big [ \frac {1}{b ^ {2} - a ^ {2}} \cdot \frac {1}{2 a \mathrm{i}} + \frac {1}{a ^ {2} - b ^ {2}} \cdot \frac {1}{2 b \mathrm{i}} \Big ]} \\ & {= 2 \pi \mathrm{i} \Big (\frac {1}{b ^ {2} - a ^ {2}} \Big) \Big (\frac {1}{2 a \mathrm{i}} - \frac {1}{2 b \mathrm{i}} \Big) = \frac {\pi}{(a + b) a b}} \\ & {\text {原式} = \frac {1}{2} \int_ {- \infty} ^ {\infty} \frac {\cos x}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x} \\ & {\qquad = \frac {1}{2} \mathrm{Re} \Big \{\int_ {- \infty} ^ {\infty} \frac {\mathrm{e} ^ {\mathrm{i} x}}{(x ^ {2} + a ^ {2}) (x ^ {2} + b ^ {2})} \mathrm{d} x \Big \} = \frac {1}{2} \mathrm{Re} \{I \}} \end{array} \tag {4}
$$

$R(z) = \frac{1}{(z^2 + a^2)(z^2 + b^2)}$ 在 $\operatorname{Im} z > 0$ 内以 $z = a\mathrm{i}$ 与 $z = b\mathrm{i}$ 为其一级极点.

$$
\begin{array}{r l}\mathrm{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} z}, a \mathrm{i} ]&= \lim _ {z \rightarrow a \mathrm{i}} \frac {\mathrm{e} ^ {\mathrm{i} z}}{(z + a \mathrm{i}) (z ^ {2} + b ^ {2})} = \frac {\mathrm{e} ^ {- a}}{2 a \mathrm{i} (b ^ {2} - a ^ {2})}\\\mathrm{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} z}, b \mathrm{i} ]&= \lim _ {z \rightarrow b \mathrm{i}} \frac {\mathrm{e} ^ {\mathrm{i} z}}{(z + b \mathrm{i}) (z ^ {2} + a ^ {2})} = \frac {\mathrm{e} ^ {- b}}{2 b \mathrm{i} (a ^ {2} - b ^ {2})}\\I&= 2 \pi \mathrm{i} \frac {1}{b ^ {2} - a ^ {2}} \left(\frac {\mathrm{e} ^ {- a}}{2 a \mathrm{i}} - \frac {\mathrm{e} ^ {- b}}{2 b \mathrm{i}}\right) = \frac {2 \pi \mathrm{i}}{b ^ {2} - a ^ {2}} \cdot \frac {\mathrm{i} (a \mathrm{e} ^ {- b} - b \mathrm{e} ^ {- a})}{2 a b}\\&= \frac {\pi}{(a ^ {2} - b ^ {2})} \left(\frac {\mathrm{e} ^ {- b}}{b} - \frac {\mathrm{e} ^ {- a}}{a}\right)\end{array}
$$

所以

$$
\text { 原式 } = \frac {1}{2} \mathrm{Re} I = \frac {\pi}{2 (a ^ {2} - b ^ {2})} \left(\frac {\mathrm{e} ^ {- b}}{b} - \frac {\mathrm{e} ^ {- a}}{a}\right)
$$

$$
\begin{array}{r l} (5) \text {原式} & = \frac {1}{2} \int_ {- \infty} ^ {\infty} \frac {x ^ {2} - b ^ {2}}{x ^ {2} + b ^ {2}} \cdot \frac {\sin a x}{x} \mathrm{d} x = \frac {1}{2} \mathrm{Im} \left\{\int_ {- \infty} ^ {+ \infty} \frac {x ^ {2} - b ^ {2}}{x ^ {2} + b ^ {2}} \cdot \frac {\mathrm{e} ^ {\mathrm{i} a x}}{x} \mathrm{d} x \right\} \\ & = \frac {1}{2} \mathrm{Im} (I) \end{array}
$$

$R(z) = \frac{z^2 - b^2}{(z^2 + b^2) \cdot z}$ 在 $\operatorname{Im} z > 0$ 以 $z = b\mathrm{i}$ 为其一级极点，在实轴上以 $z = 0$ 为其一级极点，则 $I = \pi \mathrm{i}\mathrm{Res}[R(z)\mathrm{e}^{\mathrm{i}az}, 0] + 2\pi \mathrm{i}\mathrm{Res}[R(z)\mathrm{e}^{\mathrm{i}az}, b\mathrm{i}]$ .

$$
\begin{array}{r l}\mathrm{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} a z}, 0 ]&= \lim _ {z \rightarrow 0} z \frac {(z ^ {2} - b ^ {2}) \mathrm{e} ^ {\mathrm{i} a z}}{z (z ^ {2} + b ^ {2})} = \frac {- b ^ {2}}{b ^ {2}} = - 1\\\mathrm{Res} [ R (z) \mathrm{e} ^ {\mathrm{i} a z}, b \mathrm{i} ]&= \lim _ {z \rightarrow b \mathrm{i}} (z - b \mathrm{i}) \frac {(z ^ {2} - b ^ {2}) \mathrm{e} ^ {\mathrm{i} a z}}{(z - b \mathrm{i}) (z + b \mathrm{i}) z}\\&= \lim _ {z \rightarrow b \mathrm{i}} \frac {(z ^ {2} - b ^ {2}) \mathrm{e} ^ {\mathrm{i} a z}}{(z + b \mathrm{i}) z} = \mathrm{e} ^ {- a b}\end{array}
$$

$I = -\pi \mathrm{i} + 2\pi \mathrm{i}\mathrm{e}^{-ab}$ ，原式 $= \frac{1}{2}\mathrm{Im}\{I\} = \pi \left(\mathrm{e}^{-ab} - \frac{1}{2}\right)$ 

7. 若 $f(z)$ 在 $|z| \leqslant 1$ 上解析且 $|f(z)| < 1$ ，试问方程 $f(z) = z$ 在 $|z| < 1$ 内有几个根.

证 令 $\varphi(z) = z$ ，则在 $|z| = 1$ 上， $|\varphi(z)| = 1$ ，而 $|f(z)| < 1$ ，故由儒歇定理，知方程 $z = f(z)$ 与方程 $\varphi(z) = 0$ 在 $|z| < 1$ 内有相同个数的根，从而 $f(z) = z$ 在 $|z| < 1$ 只有一根。

8. 试证明若在简单闭曲线 $c$ 上有

$$
\mid a _ {k} z ^ {k} \mid > \mid a _ {0} + a _ {1} z + \dots + a _ {k - 1} z ^ {k - 1} + a _ {k + 1} z ^ {k + 1} + \dots + a _ {n} z ^ {n} \mid
$$

则当 z=0 位于 c 内时多项式 $a_{0}+a_{1}z+\cdots+a_{n}z^{n}$ 在 c 内有 k 个零点，又问当 z=0 位于 c 的外部时，将有什么结论？

证 记 $f(z)=a_{k}z^{k}, g(z)=a_{0}+a_{1}z+\cdots+a_{n}z^{n}$ ，由题设知

$$
= \left| a _ {0} + a _ {1} z + \dots + a _ {k - 1} z ^ {k - 1} + a _ {k + 1} z ^ {k + 1} \right| + \dots + a _ {n} z ^ {n} <   \left| a _ {k} z ^ {k} \right| <   | f (z) |
$$

由路西定理知 $f(z)=a_{k}z^{k}$ 与 $g(z)=a_{0}+a_{1}z+\cdots+a_{n}z^{n}$ 在 c 内有相同个数的零点，故当 z=0 位于 c 内时，多项式 $a_{0}+a_{1}z+\cdots+a_{n}z^{n}$ 在 c 内有 k 个零点，当 z=0 位于 c 的外部时，上述多项式在 c 内无零点.

9. 证明方程 $z^7 - z^3 + 12 = 0$ 的根都在圆环域 $1 \leqslant |z| \leqslant 2$ 内.

证 (1) 当 $|z| < 2$ 时, 取 $f(z) = z^7, g(z) = 12 - z^3$ . 当 $|z| = 2$ 时,

$|g(z)|=|12-z^{3}|\leqslant|12+z^{3}|\leqslant20<|z^{7}|=|f(z)|$ 所以， $z^{7}-z^{3}+12=0$ 的根与 $z^{7}$ 的根的个数相同，因此， $z^{7}-z^{3}+12=0$ 的根全部在 $|z|=2$ 的内部.

(2) 当 $|z| < 1$ 时, 取 $f(z) = 12, g(z) = z^7 - z^3$ ; 当 $|z| = 1$ 时, $|f(z)| > |z^7| + |z^3| \geqslant |z^7 - z^3| = |g(z)|$ , 故 $z^7 - z^3 + 12 = 0$ 的根与 12 的根的个数相同. 即在 $|z| = 1$ 内无根. 综上所述, $z^7 - z^3 + 12 = 0$ 的根全在 $1 \leqslant |z| \leqslant 2$ 内.

10. 证明若 $|a| > \mathrm{e}$ , 则方程 $\mathrm{e}^z = az^n$ 在圆 $|z| < 1$ 内有 $n$ 个根.

证 设 $f(z) = -az^n, g(z) = \mathrm{e}^z$ ，在 $|z| \leqslant 1$ 内均解析，且当 $|z| = 1$ 时， $|-az^n| = |-a||z^n| = |a|, |\mathrm{e}^z| = \mathrm{e}^{\cos \varphi} \leqslant \mathrm{e}$ 而 $|a| > e$ ，故 $|f(z)| = |-az^n| = |a| > |\mathrm{e}^z| = |g(z)|$ 。根据路西定理知， $f(z)$ 与 $f(z) + g(z)$ 在 $c: |z| = 1$ 内的零点个数相同。即 $e^z = az^n$ 的根的个数与 $-az^n = 0$ 的根的个数相同，即为 $n$ 。

11. 若 $\left|a_{k}\right|<1\ (k=1,2,\cdots,n)$ , $\left|b\right|<1$ , 且

$$
f (z) = \prod_ {k = 1} ^ {n} \left[ \frac {z - a _ {k}}{1 - \bar {a} _ {k} z} \right]
$$

则方程 $f(z) = b$ 在圆 $|z| < 1$ 内有几个根；若 $|b| > 1$ ，则方程 $f(z) = b$ 在圆 $|z| > 1$ 内恰有几个根.

解 设 $g(z)=f(z)-b$ .

若 $|b| < 1$ ，则 $\left|f(z) - g(z)\right| = |b|$ ，又当 $|z| = 1$ 时，

$$
\mid f (z) \mid = \prod_ {k = 1} ^ {n} \left| \frac {z - \alpha_ {k}}{1 - \bar {\alpha} _ {k} z} \right| = \prod_ {k = 1} ^ {n} \left| \frac {z _ {k} - \alpha_ {k}}{z \bar {z} - \bar {\alpha} _ {k} z} \right| = \prod_ {k = 1} ^ {n} \frac {| z - \alpha_ {k} |}{| z | | \overline {{z - \alpha_ {k}}} |} = 1
$$

## 第六章 保形映射

## 一、内容提要

## § 6.1 保形映射的概念

## 1. 解析函数导数的辐角与模的几何意义

设函数 $w = f(z)$ 在区域 $D$ 内解析， $z_0$ 为 $D$ 内一点， $f'(z_0) \neq 0$ ，那么导数 $f'(z_0)$ 的辐角 $\arg f'(z_0)$ 是过点 $z_0$ 的曲线 $c$ 经过 $w = f(z)$ 映射后在 $z_0$ 处的旋转角。 $|f'(z_0)|$ 是经过映射 $w = f(z)$ 后通过 $z_0$ 的曲线 $c$ 在 $z_0$ 的伸缩率，且它与曲线 $c$ 的形状、方向无关，则称映射具有旋转角与伸缩率的不变性。

## 2. 保形映射的概念

设函数 $w = f(z)$ 在点 $z_0$ 的邻域内有定义，若过点 $z_0$ 的任意两条曲线的夹角在映射 $w = f(z)$ 下，即保持大小，又保持方向，则称映射 $w = f(z)$ 在点 $z_0$ 是保角的（或称在 $z_0$ 具有保角性). 若 $w = f(z)$ 在区域 $D$ 内每一点都是保角的，则称 $w = f(z)$ 是区域 $D$ 内的保角映射.

如果 $w = f(z)$ 在点 $z_0$ 的邻域内是一一的，在 $z_0$ 具有保角性和伸缩率不变性，则称映射 $w = f(z)$ 在点 $z_0$ 是保形的，或称 $w = f(z)$ 在 $z_0$ 是保形映射。如果映射 $w = f(z)$ 在区域 $D$ 内是一一的，在区域 $D$ 内每一点都是保形的，则称 $w = f(z)$ 是区域 $D$ 内的保形映射。

## § 6.2 分式线性映射与性质

1. 分式线性映射 $w = \frac{az + b}{cz + d} (ad - bc \neq 0)$ 

它可以分解为以下四种基本映射的复合：

(1) 平移, $w = z + a$ ;

(2) 旋转, $w=e^{i\theta}z$ ( $\theta$ 是实常数);

(3) 相似, $w = rz$ (r 是正实数);

(4) 倒数(反演), $w=\frac{1}{z}$ , 可以分解为 $\xi=\frac{1}{\bar{z}}$ 和 $w=\bar{\xi}$ .

## 2. 分式线性映射的性质

(1) 保角性: 如果规定两条伸向无穷远的曲线在无穷远点的夹角, 等于它们在映射 $w = \frac{1}{z}$ 下所变成的通过原点的两条像曲线在原点处的夹角, 则分式线性映射在扩充复平面上是一一对应的保角映射.

(2) 保圆性: 如果把直线看成是半径为无穷大的圆周, 则分式线性映射将圆周映射成圆周.

## (3) 保对称性：

a. 关于一已知圆周的一对对称点. 设有圆周 $c: |z - z_0| = R$ , 若点 $z_1, z_2$ 满足关系式 $z_1 - z_0 = \frac{R^2}{z_1 - z_0}$ , 称点 $z_1, z_2$ 是关于圆周 $c$ 的一对对称点. 规定无穷远点关于圆周 $c$ 的对称点是圆心 $z_0$ . 圆周 $c$ 上的点关于圆周 $c$ 的对称点为其本身.

b. $z_{1}$ 与 $z_{2}$ 为关于 $c: |z - z_0| = R$ 的对称点 $\Leftrightarrow z_{1}$ 与 $z_{2}$ 在以 $z_0$ 为起点的同一条射线上且 $|z_{1} - z_{0}| |z_{2} - z_{0}| = R^{2}$ .

c. 保对称性: 若点 $z_{1}, z_{2}$ 是关于圆周 $c$ 的一对对称点, 那么在分式线性映射下, 它们的像点 $w_{1}$ 和 $w_{2}$ 则是关于 $c$ 的像曲线 $\Gamma$ 的一对对称点.

## (4) 保交比不变性：

a. 扩充复平面上有顺序的四个相异点 $z_{1}, z_{2}, z_{3}, z_{4}$ 构成下面的量，称为它们的交比，记为 $(z_{1}, z_{2}, z_{3}, z_{4})$ 

$$
\left(z _ {1}, z _ {2}, z _ {3}, z _ {4}\right) = \frac {z _ {4} - z _ {1}}{z _ {4} - z _ {2}}: \frac {z _ {3} - z _ {1}}{z _ {3} - z _ {2}}
$$

当四个点中有一点为 $\infty$ 时，应将包含此点的项用1代替.

b. 三对对应点惟一确定一个分式线性映射: 分式性线性映射可用三对相异的对应点惟一确定. 在 $z$ 平面上任意给定三个相异点 $z_{1}, z_{2}, z_{3}$ , 在 $w$ 平面上也任意给定三个相异点 $w_{1}, w_{2}, w_{3}$ , 则存在惟一的分式线性映射 $\frac{w - \dot{w}_{1}}{w - w_{2}} : \frac{w_{3} - w_{1}}{w_{3} - w_{2}} = \frac{z - z_{1}}{z - z_{2}} : \frac{z_{3} - z_{1}}{z_{3} - z_{2}}$ 将 $z_{k} (k = 1, 2, 3)$ 依次映射为 $w_{k} (k = 1, 2, 3)$ .

c. 从 b 中可见, 在线性变换下四点的交比不变.

## 3. 分式线性映射在确定区域位置上的应用

## 圆周 c 的内部只能映射为像曲线 $\Gamma$ 的内部或外部.

(1) 取点法确定区域位置: 若在曲线 c 内任取一点 $z_{0}$ ，经分式线性映射后，像点 $w_{0}$ 在 $\Gamma$ 的内部，则曲线 c 的内部映为曲线 $\Gamma$ 的内部；否则曲线 c 的内部映为 $\Gamma$ 的外部.

(2) 绕向法确定区域位置: 若在曲线 $c$ 上依次任取三点 $z_{1}, z_{2}, z_{3}$ , 经分式线性映射后, 映为曲线 $\Gamma$ 的三点 $w_{1}, w_{2}, w_{3}$ . 若 $c$ 上依 $z_{1} \rightarrow z_{2} \rightarrow z_{3}$ 的绕向与 $\Gamma$ 上依 $w_{1} \rightarrow w_{2} \rightarrow w_{3}$ 的绕向相同, 则 $c$ 的内部映为 $\Gamma$ 的内部, 否则 $c$ 的内部映为 $\Gamma$ 的外部.

(3) 若 $c$ 为圆周, $\Gamma$ 为直线, 则 $c$ 的内部映射成 $\Gamma$ 的左侧还是右侧, 亦可用(1)中的取点法与(2)中的绕向法来确定.

## 4. 由圆弧围成的区域在分式线性映射下像域的确定

(1) 当两圆周上没有点映射成无穷远点时, 这两圆周的弧所围成的域映射成

两圆弧所围成的域.

(2) 当两圆周上有一个点映射成无穷远点时, 这两圆周的弧所围成的域映射成一圆弧与一直线所围成的域.

(3) 当两圆周交点中的一个映射成无穷远点时, 这两圆周的弧所围成的域映射成角形域.

## § 6.3 两个重要的分式线性映射

(1) 将上半平面 $\operatorname{Im} z > 0$ 映射为单位圆盘 $|w| < 1$ 的分式线性映射的一般形式为 $w = \mathrm{e}^{\mathrm{i}\theta \frac{z - \lambda}{z - \lambda}}$ , 其中 $\theta$ 为实数, $\operatorname{Im}(\lambda) > 0$ .

(2) 将单位圆盘 $|z| < 1$ 映射为单位圆盘 $|w| < 1$ 的分式线性映射的一般形式为 $w = \mathrm{e}^{\mathrm{i}\varphi}\frac{z - \alpha}{1 - \bar{\alpha}z}$ , 其中 $\varphi$ 为实数, $\alpha$ 为单位圆 $|z| < 1$ 内的任意一点.

## § 6.4 几个初等函数所构成的映射

## 1. 幂函数 $w = z^n$ ( $n$ 是不小于 2 的自然数)

(1) 幂函数 $w = z^{n}$ 所构成的映射的特点: 把以原点为顶点的角形域映射成以原点为顶点的角形域, 但顶角变成了原来的 n 倍, 即

$$
d: 0 <   \arg z <   \alpha \left(0 <   \alpha <   \frac {2 \pi}{n}\right) \xrightarrow [ \text {保形} ]{w = z ^ {n}} D: 0 <   \arg w <   n \alpha
$$

(2) 根式函数 $z = \sqrt[n]{w}$ 所成的映射的特点: 把以原点为顶点的角形域映射成以原点为顶点的角形域, 但顶角变成原来的 $\frac{1}{n}$ 倍.

$$
d: 0 <   \arg z <   \alpha \left(0 <   \alpha <   \frac {2 \pi}{n}\right) \xleftarrow [ \text {保形} ]{z = \sqrt {w}} D: 0 <   \arg w <   n \alpha
$$

其中 $\sqrt[n]{w}$ 是 $D$ 内一个单值解析分支，它的值完全由角形域 $d$ 确定.

(3) 要将角形域的张度拉大或缩小时, 可用幂函数或根式函数所构成的保形变换.

## 2. 指数函数 $w = \mathrm{e}^z$

(1) 指数函数 $w = \mathrm{e}^z$ 所构成的映射的特点: 把水平的带形域 $g: 0 < \operatorname{Im} z < h$ ( $0 < h < 2\pi$ ) 映射成角形域 $G: 0 < \arg w < h$ .

(2) 对数函数 $z = \ln w$ 所构成映射的特点: 把角形域 $G: 0 < \arg w < h$ 保形映射成水平的带形域 $g: 0 < \operatorname{Im} z < h (0 < h < 2\pi)$ 其中 $\ln w$ 是 $G$ 内一个单值解析分支, 它的值完全由带形域 $g$ 确定.

(3) 要把水平的带形域映射成角形域, 可用指数函数 $w = e^{z}$ 所构成的映射; 反之可用对数函数 $z = \ln w$ 所构成的映射.

## 3. 由圆弧构成的两角形域的保形映射及应用

(1) 把过 $\alpha, \beta$ 两点的两个圆弧(其一可为直线段)(如图6.1)围成的域保形映

射成上半平面的一般方法.

a. 首先利用分式线性映射: $\xi = k\frac{z - \alpha}{z - \beta}$ , 将 $z = \alpha$ 映为 $w = 0, z = \beta$ 映为 $w = \infty$ , 则将交角为 $\varphi_0$ 的两角形域保形映射为以原点为顶点张角为 $\varphi_0$ 的角形域; 若想变成起边是正实轴的角形域, 只须在 $c_1$ 和正实轴上指定一对对应点, 即可确定 $k$ 值, 从而得到所求的保形映射.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/c744c6a46a00d40315f1e947d1ecd866c266bedf9b13424cdc0d54eea0cad728.jpg)


b. 再利用幂函数 $w = \xi^{n}$ 将角形域映射成所需的上半平面(特殊的角形域).

图6.1

(2) 两圆周内切于点 $\alpha$ 的月芽形域映为上半平面的一般方法.

a. 两圆周内切于点 $\alpha$ ，其所界的月芽形域也是个两角形域（两顶点合为一）. 只须取线性映射 $\xi = \frac{cz + d}{z - \alpha}$ ，则切点 $\alpha$ 映成 $\infty$ ，月芽形域映为一个带形域，适当选取 $c, d$ ，就会变成标准带形域 $0 < \operatorname{Im} \xi < \pi$ .

b. 再利用指数函数 $w = \mathrm{e}^{\xi}$ 就映为上半平面.

4. 儒可夫斯基函数 $w = \frac{1}{2}\left(z + \frac{a^2}{z}\right) (a > 0)$ 

它是由 $\xi = \frac{z - a}{z + a}, t = \xi^2, w = a\frac{1 + t}{1 - t}$ 复合而成的，它将通过点 $z = a$ 与 $z = -a$ 的圆周 $c$ 的外部一一对应地保形映射成除去连接点 $w = a$ 与 $w = -a$ 的圆弧的平面，特别当 $c$ 为圆周 $|z| = a$ 时，圆弧退化为线段 $-a \leqslant \operatorname{Res} w \leqslant a, \operatorname{Im} w = 0$ .

## § 6.5 黎曼存在定理与边界对应

## 1. 黎曼定理

任意两个单连通域 $D$ 与 $G$ (它们的边界点不止一个), 不论这两域中的两个点 $z_0 \in D$ 与 $w_0 \in G$ , 以及实数 $\theta_0 (-\pi < \theta_0 \leqslant \pi)$ 是怎样给定的. 总存在一个把域 $D$ 一一对应地映射成域 $G$ 的保形映射 $w = f(z)$ , 使得 $f(z_0) = w_0, \arg f'(z_0) = \theta_0$ , 并且这样的函数 $f(z)$ 是惟一的.

## 2. 边界对应原理

设在 $z$ 平面上的有界单连通区域 $D$ 以光滑闭曲线(或按段光滑闭曲线) $C$ 为边界, 若函数 $w = f(z)$ 满足:

(1) 在闭区域 $\bar{D}=D+C$ 上解析；

(2) 把 $C$ 一一对应地映射成闭曲线 $\Gamma$ , 则 $w = f(z)$ 把 $D$ 一一对应地映射成 $\Gamma$ 所围成的区域 $G$ , 并使 $C$ 关于 $D$ 的正向对应于 $\Gamma$ 关于 $G$ 的正向.

## § 6.6 施瓦茨-克里斯托费尔公式

设有 w 平面上的 n 边多角形 S，它的 n 个顶点按逆时针方向排列为 $w_{1}$ ，$w_{2},\dots ,w_{n}(w_{k}\neq \infty ,k = 1,2,\dots ,n)$ ，相应的顶角为 $\alpha_{1},\alpha_{2},\dots ,\alpha_{n}(0 <   \alpha_{k}\leqslant 2\pi ,\alpha_{k}\neq$ $\pi ,k = 1,2,\dots ,n)$ ，那么只要在 $z$ 平面的实轴上适当选取 $x_{1} <   x_{2} <   \dots <  x_{n}$ ，由积分

$$
w = f (z) = k \int_ {z _ {0}} ^ {z} (z - x _ {1}) ^ {\beta_ {1} - 1} (z - x _ {2}) ^ {\beta_ {2} - 1} \dots (z - x _ {n}) ^ {\beta_ {n} - 1} d z + c
$$

其中 $k$ 和 $c$ 为常数， $z_0$ 为任意常数， $\alpha_k = \beta_k\pi$ 构成的映射可把上半平面 $\operatorname{Im} z > 0$ 映射为多角形 $S$ ，并满足 $w_k = f(z_k)$ .

## 二、典型例题剖析

例6.1 试求映射 $w = f(z) = \ln (z - 1)$ 在点 $z = -1 + 2\mathrm{i}$ 处的旋转角，并说明它将 $z$ 平面的哪一部分放大？哪一部分缩小？

分析 映射 $w = f(z)$ 在 $z_0$ 的旋转角为 $\theta = \arg f'(z_0)$ ，伸缩率为 $|f'(z_0)|$ 。故由定义可求出 $\arg f'(z_0)$ 及 $|f'(z_0)|$ 即可。

解 $f^{\prime}(z) = \frac{1}{z - 1}$ , 故 $w = \ln (z - 1)$ 在点 $z = -1 + 2\mathrm{i}$ 的旋转角为 $\arg f'(z) = \arg \frac{1}{z - 1}\bigg|_{z = -1 + 2\mathrm{i}} = -\frac{3}{4}\pi.$ 伸缩率 $|f'(z)| = \frac{1}{\sqrt{(x - 1)^2 + y^2}}$ , 其中 $z = x + \mathrm{i}y$ , $|f'(z)| < 1 \Leftrightarrow (x - 1)^2 + y^2 > 1$ . 故 $f(z) = \ln (z - 1)$ 把以 1 为圆心, 1 为半径的圆周外部缩小, 内部放大.

例6.2 求闭单位圆 $|z| \leqslant 1$ 在分式线性映射 $w = \frac{z}{z - 1}$ 下的像域？

分析 为了利用题设条件 $|z| \leqslant 1$ ，先从已给线性变换写出其逆变换。再由分式线性映射的保圆性，求像域。

解法1 由映射 $w = \frac{z}{z - 1}$ 得出它的逆变换为 $z = \frac{w}{w - 1}$ , 故有

$$
\begin{array}{r l} \left| \frac {w}{w - 1} \right| & = | z | \leqslant 1 \Rightarrow | w | ^ {2} \leqslant | w - 1 | ^ {2} = (w - 1) (\overline {{w}} - 1) \\ & = | w | ^ {2} - (w + \overline {{w}}) + 1 \Rightarrow w + \overline {{w}} \leqslant 1 \Rightarrow \frac {1}{2} (w + \overline {{w}}) \leqslant \frac {1}{2} \Rightarrow \mathrm{Re} w \leqslant \frac {1}{2} \end{array}
$$

故 $|z|\leqslant 1$ 映成 $\pmb{w}$ 平面上的半平面 $\operatorname {Re}w\leqslant \frac{1}{2}$ 

解法 2 分析: 可先考虑给定域的边界的像. 然后利用取点法或绕向法定区域.

如图6.2先在 $|z| = 1$ 取三个点 $z_{1} = 1, z_{2} = \mathrm{i}, z_{3} = -1$ ，它们的像依次为 $w_{1} = \infty, w_{2} = \frac{1}{2} (-\mathrm{i} + 1), w_{3} = \frac{1}{2}$ ，由分式线性映射的保圆性知，所给分式线性映射将单位圆周 $|z| = 1$ 映为过 $w_{1}, w_{2}, w_{3}$ 的圆周。即过点 $w_{2} = \frac{1}{2} (-\mathrm{i} + 1), w_{3} = \frac{1}{2}$ 的直线。

分别将 $z_{1} = -1, z_{2} = -\mathrm{i}, z_{3} = \mathrm{i}$ 变为 $w_{1} = 0, w_{2} = 2, w_{3} = 1 + \mathrm{i}$ .

分析 只需给定三个条件,就能决定一个分式线性映射,可以利用分式线性映射的保对称性及一般表达式来确定.

解法1 应用 $w = f(z)$ 的保交比性有

$$
\frac {w}{w - 2}: \frac {1 + \mathrm{i}}{1 + \mathrm{i} - 2} = \frac {z + 1}{z + \mathrm{i}}: \frac {1 + \mathrm{i}}{2 \mathrm{i}}
$$

化简后有

$$
\frac {w}{w - 2} = \frac {(1 - \mathrm{i}) (z + 1)}{z + \mathrm{i}}
$$

最后可得分式线性映射

$$
w = (2 + 2 \mathrm{i}) \frac {z + 1}{z + 2 + \mathrm{i}}
$$

最后可由绕向法或取点法验证. 两个圆的内部互相对应. 例如: 取 $|z| < 1$ 的圆心 $z = 0$ , 则 $w = f(z) = \frac{2 + 2\mathrm{i}}{2 + \mathrm{i}} = \frac{6}{5} + \frac{2}{5}\mathrm{i}$ , 它位于像圆 $|w - 1| < 1$ 内.

解法 2 设所求分式性线性映射为

$$
w = f (z) = \frac {a z + b}{c z + d}, \quad a d - b c \neq 0\tag{1}
$$

由题设可知，

$$
0 = \frac {b - a}{d - c} \Rightarrow a = b \neq 0\tag{2}
$$

$$
2 = \frac {b - \mathrm{i} a}{d - \mathrm{i} c} \Rightarrow 2 = \frac {1 - \mathrm{i}}{\frac {d}{a} - \frac {c}{a} \mathrm{i}}\tag{3}
$$

$$
1 + \mathrm{i} = \frac {b ^ {\prime} + a \mathrm{i}}{d + c \mathrm{i}} \Rightarrow 1 + \mathrm{i} = \frac {1 + \mathrm{i}}{\frac {d}{a} + \frac {c}{a} \mathrm{i}}\tag{4}
$$

设 $e = \frac{d}{a}, f = \frac{c}{a}$ , 则由(3)和(4)得

$$
e = \frac {3}{4} - \frac {\mathrm{i}}{4}, f = \frac {1}{4} - \frac {\mathrm{i}}{4}\tag{5}
$$

将(2)与(5)代入(1)得

$$
w = \frac {a z + b}{c z + d} = \frac {z + 1}{f z + e} = (2 + 2 \mathrm{i}) \frac {z + 1}{z + 2 + \mathrm{i}}
$$

例6.5 求一个把角形域 $-\frac{\pi}{6} < \arg z < \frac{\pi}{6}$ 映射为单位圆盘 $|w| < 1$ 的保形映射.

分析 幂函数所构成的映射可把角形域保形映射成上半平面,然后再利用重要的分式线性映射 $w=e^{i\theta z-\lambda}/z-\lambda$ 将 Imz>0 映射成单位圆盘 $|w|<1$ , 如图 6.3.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/bac07c0afcedd7fe6f376d3c3f0af4b3d4adff6db06f0c3a08c84a9b7a558301.jpg)



图6.3


解 用幂函数 $w_{1} = z^{3}$ ，将角形域 $D = \left\{z: -\frac{\pi}{6} < \arg z < \frac{\pi}{6}\right\}$ 保形映为右半平面 $D_{1} = \left\{w_{1}: -\frac{\pi}{2} < \arg w_{1} < \frac{\pi}{2}\right\}$ . 再作旋转变换 $w_{2} = \mathrm{i}w_{1}$ ，它把 $D_{1}$ 保形映为 $D_{2} = \{w_{2}: 0 < \arg w_{2} < \pi\}$ . 最后用分式线性映射 $w = \frac{w_{2} - \mathrm{i}}{w_{2} + \mathrm{i}}$ 将 $D_{2}$ 保形映为 $G = \{w: |w| < 1\}$ . 复合上述各函数，得到 $w = \frac{z^3 - 1}{z^3 + 1}$ ，将角形域 $D$ 保形映射为单位圆盘 $|w| < 1$ .

例 6.6 求一个把第一象限内的四分之一圆: $0 < \arg z < \frac{\pi}{2}, 0 < |z| < 1$ 变成单位圆的保形变换.

分析 不能认为 $w = z^4$ 就是所求的变换, 因为它把四分之一圆变成去掉了沿正实轴的半径的单位圆.

解 首先, 用幂函数 $w_{1} = z^{2}$ 将四分之一圆 $D$ 保形变换成上半单位圆 $D_{1}$ (两角形); 其次, 用分式线性映射 $w_{2} = -\frac{w_{1} + 1}{w_{1} - 1}$ 将 $D_{1} = \{w_{1}:0 < \arg w_{1} < \pi, |w_{1}| < 1\}$ 保形映射为 $D_{2} = \left\{w_{2}:0 < \arg w_{2} < \frac{\pi}{2}\right\}$ . 再用幂函数 $w_{3} = w_{2}^{2}$ 将 $D_{2}$ 保形映射为上半平面 $D_{3} = \{w_{3}:0 < \arg w_{3} < \pi\}$ . 最后, 用分式线性映射 $w = \frac{w_3 - i}{w_3 + i}$ 把上半平面 $D_{3}$ 保形映射成单位圆 $G = \{w:|w| < 1\}$ (如图6.4).

因此，所求的一个保形映射为

$$
w = \frac {(z ^ {2} + 1) ^ {2} - \mathrm{i} (z ^ {2} - 1) ^ {2}}{(z ^ {2} + 1) ^ {2} + \mathrm{i} (z ^ {2} - 1) ^ {2}}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/2d95a98ffa608417d1c3db1063054fe168be5a436d83ee81c08f8637abd1e3cb.jpg)



图6.4


例6.7 求把具有割痕: $z = t + \mathrm{i}t (1 \leqslant t \leqslant 2)$ 的扩充 $z$ 平面映射成上半平面 $\operatorname{Im} w > 0$ 的一个映射.

分析 平面上的割痕,可利用分式线性映射的特点将它映成正实轴,然后再利用根式函数所构成的映射的特点,将割痕去除如图 6.5.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/ff98799e7ad93fa30433c6a320e1440029dc8d6204d896c701fc7ef151718888.jpg)



图6.5


解 首先, 利用分式线性映射 $w_{1} = -\frac{z - (1 + \mathrm{i})}{z - 2(1 + \mathrm{i})}$ 将以 $1 + \mathrm{i}$ 到 $2 + 2\mathrm{i}$ 的线段为边界的区域 $D$ 保形映射成以正实轴为边界的区域 $D_{1} = \{w_{1}:0 < \arg w_{1} < 2\pi\}$ , 再利用根式函数 $w = \sqrt{w_1}$ , 将角形域 $D_{1}$ 保形映射为所求的上半平面 $G$ . 复合上述函数得 $w = \sqrt{-\frac{z - (1 + \mathrm{i})}{z - 2(1 + \mathrm{i})}}$ 为所求的一个保形映射.

例6.8 求出将圆 $|z - 4\mathrm{i}| < 2$ 映射成半平面 $\operatorname{Im} w > \operatorname{Re} w$ 的保形映射 $w = f(z)$ , 且满足 $f(4\mathrm{i}) = -4, f(2\mathrm{i}) = 0$ .

解法1 在 $z$ 平面与 $\pmb{w}$ 平面间插入两个“中间”平面，分别将 $|z - 4\mathrm{i}| < 2$ 和 $\operatorname{Im} w > \operatorname{Re} w$ 映射成典型区域——单位圆和上半平面，再转化如图6.6.

首先，映射 $w_{1} = \frac{z - 4\mathrm{i}}{2}$ 将圆 $|z - 4\mathrm{i}| < 2$ 映射成单位圆盘 $|w_{1}| < 1$ 且 $w_{1}(4\mathrm{i}) = 0$ 

其次，用映射 $w_{2} = \mathrm{e}^{-\frac{\pi}{4}\mathrm{i}}w$ 将半平面 $\operatorname {Im}w > \operatorname {Re}w$ 映射成上半平面 $\operatorname {Im}w_2 > 0$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/fa2f625be53b6fec034b46df562eb88c7d8364041b02b52397f0c1059ad599c7.jpg)



图6.6


且 $w_{2}(-4) = -4\mathrm{e}^{-\frac{\pi}{4}\mathrm{i}}$ 

再作从上半平面 $\operatorname{Im} w_2 > 0$ 到单位圆 $|w_1| < 1$ 的保形映射，且将 $w_2 = -4\mathrm{e}^{-\frac{\pi}{4}\mathrm{i}}$ 映射为原点，由重要分式线性映射 $w = \mathrm{e}^{\mathrm{i}\theta \frac{z - \lambda}{z - \lambda}}$ 知此映射为

$$
w _ {1} = \mathrm{e} ^ {\mathrm{i} \theta} \frac {w _ {2} + 4 \mathrm{e} ^ {- \frac {\pi}{4} \mathrm{i}}}{w _ {2} + 4 \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}}}
$$

将 $w_{1} = \frac{z - 4\mathrm{i}}{2}, w_{2} = \mathrm{e}^{-\frac{\pi}{4}\mathrm{i}}w$ 代入上式得 $\frac{z - 4\mathrm{i}}{2} = \mathrm{e}^{\mathrm{i}\theta}\frac{w + 4}{w + 4\mathrm{i}}.$ 又 $f(2\mathrm{i}) = 0$ ，故 $\mathrm{e}^{\mathrm{i}\theta} = 1$ 所以

$$
\frac {z - 4 \mathrm{i}}{2} = \frac {w + 4}{w + 4 \mathrm{i}}
$$

即

$$
w = - 4 \mathrm{i} \frac {z - 2 \mathrm{i}}{z - 2 (1 + 2 \mathrm{i})}
$$

为所求保形映射.

解法2 设 $z_0$ 为圆周 $|z - 4\mathrm{i}| = 2$ 上一点，且 $f(z_0) = \infty$ ，故设所求的保形映射为 $w = k\frac{z - 2\mathrm{i}}{z - z_0}$ 又 $f(4\mathrm{i}) = -4$ ，且由分式线性映射的保对称性知 $f(\infty) = -4\mathrm{i}$ 将条件代入 $w = k\frac{z - 2\mathrm{i}}{z - z_0}$ 得 $k = -4\mathrm{i}, z_0 = 2(1 + 2\mathrm{i})$ ，故 $w = -4\mathrm{i}\frac{z - 2\mathrm{i}}{z - 2(1 + 2\mathrm{i})}$ 为所求.

例6.9 求将两角形域 $D: |z + \mathrm{i}| < 2, \operatorname{Im} z > 0$ 变成带形域 $G: 0 < \operatorname{Im} w < \pi$ 的保形映射.

分析 原域是两角形域 $D$ ，而像域 $G$ 为带形域。两角形域可通过分式线性映射变成角形域, 进一步可用幂函数变成上半平面. 而带形域可由指数函数变成角形域. 进一步也可用幂函数变成上半平面, 因而两角形域 $D$ 可由中间“跳板”——上半平面映成要求的带形域 $G$ , 如图 6.7.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/58aec5c1a4ca5571bea59da4224b4b9b919e5d1f4a4f4c3e1e563651704d231d.jpg)



图6.7


解 由题设知 $A(-\sqrt{3},0), B(\sqrt{3},0)$ ，且两角形 $D$ 的内角为 $\frac{\pi}{3}$ . 首先用 $w_{1} = -\frac{z + \sqrt{3}}{z - \sqrt{3}}$ 将域 $D$ 保形映为角形域 $D_{1} = \left| w_{1}: 0 < \arg w_{1} < \frac{\pi}{3} \right|$ ，其次用幂函数 $w_{2} = w_{1}^{3}$ 将角形域 $D_{1}$ 映为上半平面 $D_{2} = \{w_{2}: 0 < \arg w_{2} < \pi\}$ ，最后用对数函数 $w = \ln w_{2}$ ，它将上半平面 $D_{2}$ 保形映为带形域 $G = \{w: 0 < \operatorname{Im} w < \pi\}$ .

复合上述函数,得所求的一个保形变换为

$$
w = 3 \ln \left(\frac {\sqrt {3} + z}{\sqrt {3} - z}\right)
$$

例6.10 求将半带形域 $D: -\frac{\pi}{2} < \mathrm{Re}z < \frac{\pi}{2}, \mathrm{Im}z > 0$ 变为上半 $\omega$ 平面 $G: \mathrm{Im}w > 0$ 的保形映射 $w = f(z)$ ，使符合条件： $f(0) = 0, f\left(\pm \frac{\pi}{2}\right) = \pm 1$ .

分析 所给条件为三对边界对应点, 是惟一性条件, 如图 6.8.

解法1 首先，作旋转变换 $w_{1} = \mathrm{i}z$ 将半带形域 $D$ 保形映为半带形域 $D_{1}$ ，其次，用指数函数 $w_{2} = \mathrm{e}^{w_{1}}$ 将半带形域 $D_{1}$ 映为右半单位圆 $D_{2}$ . 再利用旋转变换 $w_{3} = -\mathrm{i}w_{2}$ ，把 $D_{2}$ 映为下半单位圆 $D_{3}$ ，最后，用儒可夫斯基函数 $w = \frac{1}{2}\left(w_3 + \frac{1}{w_3}\right)$ 把 $D_{3}$ 映为上半平面 $G = \{w | \operatorname{Im}w > 0\}$ .

复合上述函数, 得所求保形映射为 $w = \frac{1}{2} \left( -i w_{2} + \frac{1}{-i w_{2}} \right) = \sin z$ 这是惟一合条件的映射.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/66e8e0a200dbcb7506c10576bdac5174711a1d0c75f30997de107680de78f5bd.jpg)



图6.8


解法2 $z$ 平面上半带形域 $D: -\frac{\pi}{2} < \mathrm{Re}z < \frac{\pi}{2}, \mathrm{Im}z > 0$ 为一无界三角形域，其顶角分别为 $z_{1} = -\frac{\pi}{2}, z_{2} = \frac{\pi}{2}, z_{3} = \infty.$ 顶角分别为 $\alpha_{1} = \frac{\pi}{2}, \alpha_{2} = \frac{-\pi}{2}, \alpha_{3} = 0.$ 设 $w_{1} = -1, w_{2} = 1, w_{3} = \infty$ 分别对应 $z_{1}, z_{2}, z_{3}$ ，则由多角形域的映射公式

$$
\begin{array}{l} z = k \int (w + 1) ^ {- \frac {1}{2}} (w - 1) ^ {- \frac {1}{2}} d w + c \\ = k ^ {\prime} \int \frac {1}{\sqrt {1 - w ^ {2}}} d w + c = k ^ {\prime} \arcsin w + c ^ {\prime} \end{array}
$$

利用点 $w_{1} = -1, w_{2} = 1$ 与 $z_{1} = -\frac{\pi}{2}, z_{2} = \frac{\pi}{2}$ 分别对应的关系有 $k^{\prime}\left(-\frac{\pi}{2}\right) + c^{\prime} = -\frac{\pi}{2}, k^{\prime}\left(\frac{\pi}{2}\right) + c^{\prime} = \frac{\pi}{2}$ ，解之得 $k^{\prime} = 1, c^{\prime} = 0$ ，于是 $z = \arcsin w$ 或 $w = \sin z$ .

## 三、测试题

1. 单项选择题.

(1) 映射 $w = e^{iz^{2}}$ 在点 z = i 处的伸缩率为().  
A. 1; B. 2; C. $e^{-1}$ ; D. e.

(2) 若函数 $w = \ln (z - 1)$ 构成的映射将 $z$ 平面上区域 $G$ 扩大, 那么该区域 $G$ 是 ( ). A. $|z + 1| < \frac{1}{2}$ ; B. $|z - 1| < \frac{1}{2}$ ; C. $|z| > \frac{1}{2}$ ; D. $|z - 1| < 1$ .

(3) 映射 $w=\frac{3z-i}{z+i}$ 在 $z_{0}=2i$ 处的旋转角为(). A. 0; B. $\frac{\pi}{2}$ ; C. $\pi$ ; D. $-\frac{\pi}{2}$ .

(4) $2 + i$ 关于圆周 $c: |z - i| = 3$ 的对称点为().  
A. $\frac{9}{2} + i;$ B. $\frac{9}{2} - i;$ C. $\frac{9}{2};$ D. $\frac{9}{2}i.$ 

(5) 将点 $z = 0,1,\infty$ 分别映射 $w = -1, -\mathrm{i},1$ 的分式线性映射为（）. A. $w = \frac{z + 1}{z - 1}$ ; B. $w = \mathrm{e}^{\frac{\pi}{2}\mathrm{i}}\frac{z + 1}{z - 1}$ ; C. $w = \frac{z - \mathrm{i}}{z + \mathrm{i}}$ ; D. $w = \mathrm{e}^{\frac{\pi}{2}\mathrm{i}}\frac{z - \mathrm{i}}{z + \mathrm{i}}$ .

(6) 分式线性映射 $w = i \frac{z + 2}{z - 2}$ 将 $|z| > 2$ 映射成().  
A. $|w| < 1$ ; B. $|w| > 1$ ; C. Imw > 0; D. Imw < 0.

(7) 函数 $w=\frac{z^{4}-i}{z^{4}+i}$ 将角形域 $0<\arg z<\frac{\pi}{4}$ 映射为().  
A. $|w|<1;$ B. $|w|>1;$ C. Imw>0; D. Imw<0.

(8) 把上半平面 $\operatorname{Im}(z) > 0$ 映射成圆域 $|w| < 2$ 且满足 $w(i) = 0, w'(i) = 1$ 的分式线性变换 $w(z)$ 为（）. A. $2\mathrm{i}\frac{1 - z}{1 + z}$ ; B. $2\mathrm{i}\frac{z - \mathrm{i}}{z + \mathrm{i}}$ ; C. $2\frac{\mathrm{i} - z}{\mathrm{i} + z}$ ; D. $2\frac{z - \mathrm{i}}{z + \mathrm{i}}$ .

(9) 函数 $w=\frac{z^{3}-i}{z^{3}+i}$ 将角形域 $0<\arg z<\frac{\pi}{3}$ 映射为().  
A. $|w|<1;$ B. $|w|>1;$ C. $\mathrm{Im}(w)>0;$ D. $\mathrm{Im}(w)<0.$ 

(10) 把单位圆 $|z| < 1$ 映射成单位圆 $|w| < 1$ 且满足 $w\left(\frac{\mathrm{i}}{2}\right) = 0, w'(0) > 0$ 的分式线性变换 $w(z)$ 为（）. A. $\frac{2z - \mathrm{i}}{2 - \mathrm{i}z}$ ; B. $\frac{\mathrm{i} - 2z}{2 - \mathrm{i}z}$ ; C. $\frac{2z - \mathrm{i}}{2 + \mathrm{i}z}$ ; D. $\frac{\mathrm{i} - 2z}{2 + \mathrm{i}z}$ .

(11) 设 $a, b, c, d$ 为实数且 $ad - bc < 0$ , 那么分式线性变换 $w = \frac{az + b}{cz + d}$ 把上半平面映射为 $w$ 平面的 ( ). A. 单位圆内部; B. 单位圆外部; C. 上半平面; D. 下半平面.

(12) 函数 $w=\frac{e^{z}-1-i}{e^{z}-1+i}$ 将带形域 $0<\mathrm{Im}(z)<\pi$ 映射为().  
A. $\mathrm{Re}(w)>0;\quad\mathrm{B.}\mathrm{Re}(w)<0;\quad\mathrm{C.}\left|w\right|<1;\quad\mathrm{D.}\left|w\right|>1.$ 

2. 填空题.

(1) 若函数 $f(z)$ 在点 $z_0$ 解析且 $f'(z_0) \neq 0$ ，那么映射 $w = f(z)$ 在 $z_0$ 处具有 ____.

(2) 将点 $z = 2, \mathrm{i}, -2$ , 分别映射为点 $w = -1, \mathrm{i}, 1$ 的分式线性变换为 ____.

(3) 把单位圆 $|z| < 1$ 映射为圆域 $|w - 1| < 1$ 且满足 $w(0) = 1, w'(0) > 0$ 的分式线性变换 $w(z) =$ ____.

(4) 将单位圆 $|z| < 1$ 映射为圆域 $|w| < R$ 的分式线性变换的一般形式为 ____.

(5) 把上半平面 $\operatorname{Im}(z) > 0$ 映射成单位圆 $|w(z)| < 1$ 且满足 $w(1 + i) = 0$ , $w(1 + 2i) = \frac{1}{3}$ 的分式线性变换 $w(z) = \underline{\hspace{2cm}}$ .

(6) 把角形域 $0 < \arg z < \frac{\pi}{4}$ 映射成圆域 $|w| < 4$ 的一个映射可写为 ____.

(7) 映射 $w = e^{z}$ 将带形域 $0 < \operatorname{Im}(z) < \frac{3}{4}\pi$ 映射为 ____.

(8) 映射 $w = z^{3}$ 将扇形域 $0 < \arg z < \frac{\pi}{3}$ 且 $|z| < 2$ 映射为 ____.

(9) 映射 $w = \ln z$ 将上半 z 平面映射为 ____.

(10) 映射 $w = \frac{1}{2} \left( z + \frac{1}{z} \right)$ 将下半单位圆: $|z| < 1$ 且 $\operatorname{Im}(z) < 0$ 映射为 ____.

(11) 映射 $w = \ln z$ 将右半平面 $\mathrm{Re}(z) > 0$ 保形映射成的像域为 ____.

(12) $z$ 平面左半带形域 $D: -\infty < \operatorname{Re}(z) < 0, 0 < \operatorname{Im}(z) < \pi$ 在映射 $w = e^z$ 下的像域为 ____.

3. 求映射 $w = f(z) = (z + 1)^2$ 的等伸缩率及等旋转角的轨迹方程.

4. 求在分式线性映射 $w = \frac{z + 1}{z - 1}$ 下，下列图形的像.

(1) $|z| < 1$ ; (2) $-1 \leqslant \mathrm{Re} z \leqslant 1, \mathrm{Im} z = 0$ ; (3) 虚轴.

5. 求将上半单位圆 $|z| < 1, \operatorname{Im} z > 0$ 映为单位圆外域 $|w| > 1$ 的一个保形映射.

6. 求将 $|z - 2| < 1$ 映为 $|w - 2\mathrm{i}| < 2$ ，且满足 $f(2) = \mathrm{i}, \arg f'(2) = 0$ 的分式线性映射 $w = f(z)$ .

7. 求将偏心圆环 $|z - 3| > 9, |z - 8| < 16$ 映为同心圆环 $\rho < |w| < 1$ 的分式线性映射，并求 $\rho$ 的值(如图6.9).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/a275e8c94d0858e4628de2c828bee2bb686d5bc70bbe85234b202dd952283f9b.jpg)



图6.9


8. 求将角形域 $-\frac{\pi}{4} < \arg z < \frac{\pi}{2}$ , 映为上半平面 $\operatorname{Im} w > 0$ 且使点 $1, -\mathrm{i}, \mathrm{i}, 0$ 映为 $2, -1, 0$ 的保形映射. (如图6.10)

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/9632a53ef8d9e1187f067caf1783afbf2996ddc58e649f7d608c38a5e9e8b21f.jpg)



图6.10


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/9f15e379e5c929f7ab9ef773bfa459de048d2e081972d18493c6c76536bc3210.jpg)


9. 求把图中所示的阴影部分映射成上半平面的映射，并使 A 点对应于 x = -1, 0 点对应于 x = 1.

## 四、测试题解答

1. 单项选择题.

(1) B. 由仲缩率的定义可知 $|f'(z_0)|$ . 故 $w' = 2 \mathrm{i} z \mathrm{e}^{\mathrm{i} z^2} \cdot |f'(i)| = 2$ .

(2) D. 同上题知, 区域 G 应满足下式

$$
\mid w ^ {\prime} \mid = \left| \frac {1}{z - 1} \right| > 1, \Rightarrow \mid z - 1 \mid <   1
$$

(3) D. 由旋转角定义知为 $\operatorname{Arg} f'(z_0)$ . 由

$$
w ^ {\prime} = \left(\frac {3 z - \mathrm{i}}{z + \mathrm{i}}\right) ^ {\prime} = \frac {4 \mathrm{i}}{(z + \mathrm{i}) ^ {2}} \quad \operatorname{Arg} f ^ {\prime} (2 \mathrm{i}) = \operatorname{Arg} \left(- \frac {4}{9} \mathrm{i}\right) = - \frac {\pi}{2}.
$$

(4) A. 由关于圆周 $C$ 的一对对称点定义可知, 应满足 $\left|z_1 - z_0\right|\left|z_2 - z_0\right| = R^2$ . 故应为 $\frac{9}{2} + i$ .

(5) C. 由分式线性映射的保交比不变性可知, 有如下交比式:

$$
\frac {w - w _ {1}}{w - w _ {2}}: \frac {w _ {3} - w _ {1}}{w _ {3} - w _ {2}} = \frac {z - z _ {1}}{z - z _ {2}}: \frac {z _ {3} - z _ {1}}{z _ {3} - z _ {2}}.
$$

把点代入上式, 得分式线性映射 $w=\frac{z-i}{z+i}$ .

(6) C. $w = \mathrm{i}\frac{z + 2}{z - 2}$ 将 $z = -2\mathrm{i}, -2,2\mathrm{i},2$ 映为 $w = -1,0,1, + \infty$ 故 $|z| = 2$ 映为实轴 $\operatorname {Im}z = 0$ 取 $z = 0$ 知 $w = -\mathrm{i}$ ，故 $|z| > 2$ 映为 $\operatorname {Im}w > 0$ 

(7) A. 函数 $w = \frac{z^4 - \mathrm{i}}{z^4 + \mathrm{i}}$ 可分解成 $w = \frac{\xi - \mathrm{i}}{\xi + \mathrm{i}}$ 及 $\xi = z^4$ . 再由分式线性映射与幂函数所构成映射的特点知 $0 < \arg z < \frac{\pi}{4}$ 将映为 $|w| < 1$ .

(8) B. 由题设知 $w(i) = 0$ 及 $w'(i) = 1$ . 再由将 $\operatorname{Im} z > 0$ 映射成 $|w_1| < 1$ 的分式线性映射为 $w_{1} = \mathrm{e}^{\mathrm{i}\theta}\frac{z - \mathrm{i}}{z + \mathrm{i}}$ 由条件 $w^{\prime}(\mathrm{i}) = 1$ ，得 $\mathrm{e}^{\mathrm{i}\theta} = 2\mathrm{i}$ 故所求分式线性映射为 $w = 2\mathrm{i}\frac{z - \mathrm{i}}{z + \mathrm{i}}$ 

(9) A. 函数 $w = \frac{z^3 - \mathrm{i}}{z^3 + \mathrm{i}}$ 可分解为 $w = \frac{\xi - \mathrm{i}}{\xi + \mathrm{i}}$ 及 $\xi = z^3$ 再由幂函数所构成映射的特点知 $\xi = z^3$ 将 $0 < \operatorname{Arg} z < \frac{\pi}{3}$ 映为 $0 < \operatorname{Arg} \xi < \pi$ ，即 $\operatorname{Im} \xi > 0$ . 再由 $w = \frac{\xi - \mathrm{i}}{\xi + \mathrm{i}}$ 将 $\operatorname{Im} \xi > 0$ 映为 $|w| < 1$ ，即位圆盘.

(10) C. 将 $|z| < 1$ 映为 $|w| < 1$ 的分式线性映射为 $w = \mathrm{e}^{\mathrm{i}\varphi} \frac{z - \alpha}{1 - \alpha z}$ , 结合条件 $w\left(\frac{\mathrm{i}}{2}\right) = 0$ 有 $w = \mathrm{e}^{\mathrm{i}\varphi} \frac{z - \frac{\mathrm{i}}{2}}{1 + \frac{\mathrm{i}}{2} z}$ . 再由 $w'(0) > 0$ , 有 $w = \frac{2z - \mathrm{i}}{z + \mathrm{i}z}$ .

(11) D. 由题设 $a, b, c, d$ 为实数，则知分式线性映射 $w = \frac{az + b}{cz + d}$ 可将实轴映为实轴。再由条件 $ad - bc < 0$ ，则将 $\operatorname{Im} z > 0$ 映为 $\operatorname{Im} w < 0$ 。

(12) C. 函数 $w = \frac{\mathrm{e}^z - 1 - \mathrm{i}}{\mathrm{e}^z - 1 + \mathrm{i}}$ 可分解为 $w = \frac{\xi - 1 - \mathrm{i}}{\xi - 1 + \mathrm{i}}$ 及 $\xi = \mathrm{e}^z$ . $\xi = \mathrm{e}^z$ 可将 $0 < \operatorname{Im} z < \pi$ 映为 $0 < \operatorname{Arg} \xi < \pi$ , 即上半平面. 而 $w = \frac{\xi - 1 - \mathrm{i}}{\xi - 1 + \mathrm{i}}$ 可将 $0 < \operatorname{Arg} \xi < \pi$ 映为 $|w| < 1$ .

2. 填空题.

(1) 保角性与伸缩率不变性. 由保角性及伸缩率的定义可知.

(2) $w=\frac{z-6i}{3iz-2}$ . 由分式线性映射的保交比不变性可知应有

$$
\frac {w + 1}{w - \mathrm{i}}: \frac {1 + 1}{1 - \mathrm{i}} = \frac {z - 2}{z - \mathrm{i}}: \frac {- 2 - 2}{- 2 - \mathrm{i}} \Rightarrow w = \frac {z - 6 \mathrm{i}}{3 \mathrm{i} z - 2}
$$

(3) $1 + z$ . 由重要分式线性映射可知. 所求分式线性映射应为下式:

$$
w = 1 + \mathrm{e} ^ {\mathrm{i} \varphi} \frac {z - \alpha}{1 - \bar {\alpha} z} (\varphi \in R, | \alpha | <   1).
$$

由 $w(0) = 1$ 及 $w^{\prime}(0) > 0$ 可知 $w = 1 + z$ .

(4) $w = \mathrm{Re}^{\mathrm{i}\theta}\frac{z - \alpha}{1 - \bar{\alpha}z}$ ( $\theta \in R, |\alpha| < 1$ ). 由重要分式线性映射知将 $|z| < 1$ , 映为 $|\xi| < 1$ , 应有下式:

$$
\xi = \mathrm{e} ^ {\mathrm{i} \theta} \frac {z - \alpha}{1 - \alpha z}
$$

再将 $|\xi| < 1$ 映为 $|w| < R$ , 则有

$$
w = R \xi = \mathrm{Re} ^ {\mathrm{i} \theta} \frac {z - \alpha}{1 - \bar {\alpha} z}
$$

(5) $w=\frac{z-1-i}{z-1+i}$ . 将 $\mathrm{Im}z>0$ 映射为 $\left|w(z)\right|<1$ 的分式线性映射有下式：

$$
w = \mathrm{e} ^ {\mathrm{i} \theta} \frac {z - \lambda}{z - \lambda} (\theta \in R)
$$

由条件 $w(1 + \mathrm{i}) = 0$ 可知 $\lambda = H\mathrm{i}$ . 再由 $w(1 + 2\mathrm{i}) = \frac{1}{3}$ 可知

$$
w = \frac {z - 1 - i}{z - 1 + i}
$$

(6) $w = 4\mathrm{e}^{\mathrm{i}\varphi z^4 -\lambda}$ $(\varphi \in R,\operatorname {Im}\lambda >0)$ .首先能将 $0 <   \arg z <   \frac{\pi}{4}$ 映为 $\operatorname {Im}\xi >0$ 的映射为 $\xi = z^4$ .再将 $\operatorname {Im}\xi >0$ 映为 $\left|w_1\right| <   1$ 的分式成性映射为 $w_{1} = \mathrm{e}^{\mathrm{i}\varphi \xi -\lambda}$ 最后将 $\left|w_1\right| <   1$ 映为 $|\psi | <   4$ 的映射为 $w = 4w_{1} = 4\mathrm{e}^{\mathrm{i}\varphi z^{4} - \lambda}$ 

(7) 角形域 $0 < \arg w < \frac{3}{4}\pi$ . 由指数函数的映射特点可知. 它可将水平带形域 $0 < \operatorname{Im}z < h$ 映为角形域 $0 < \arg w < h$ . 故 $w = e^z$ 可将 $0 < \operatorname{Im}z < \frac{3}{4}\pi$ 映为 $0 < \arg w < \frac{3}{4}\pi$ .

(8) 扇形域 $0 < \arg w < \pi$ ，且 $|w| < 8$ . 由幂函数构成的映射特点可知. 映射 $w = z^3$ 可将扇形域 $0 < \arg z < \frac{\pi}{3}$ 且 $|z| < 2$ 映射为扇形域 $0 < \arg w < \pi$ 且 $|w| < 8$ .

(9) 带形域 $0 < \operatorname{Im} w < \pi$ . 由对数函数构成的映射特点可知, 它将角形域 $0 < \arg z < h$ , 映为带形域 $0 < \operatorname{Im} w < h$ . 故 $w = \ln z$ 可将上半平面 $0 < \arg z < \pi$ 映为带形域 $0 < \operatorname{Im} w < \pi$ .

(10) 上半平面 $\operatorname{Im} w > 0$ . 设 $D$ 的边界为 $l_{1}, l_{2}, l_{3}$ , 其像为 $s_{1}, s_{2}, s_{3}$ , 则有

$l_{1}:\theta=0,0\leqslant\rho\leqslant1$ 对应 $s_{1}:v=0,1\leqslant u<\infty.$ 

$l_{2}:\theta = \pi ,0\leqslant \rho \leqslant 1$ 对应 $s_2:v = 0, - \infty < u\leqslant -1.$ 

$l_{3}:\pi \leqslant \theta \leqslant 2\pi ,\rho = 1$ 对应 $s_2:v = 0, - 1\leqslant u\leqslant 1.$ 

由绕向知 $|z| < 1, \operatorname{Im} z < 0$ 映为 $\operatorname{Im} w > 0$ (图6.11).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/7ca43a5b6c6d544aac7f6745648039cdd9df1d02e93e8038fd6532bf5b5f0e40.jpg)



图6.11


(11) 带形域 $-\frac{\pi}{2}<Imw<\frac{\pi}{2}$ . 右半平面 Rez>0 可写为 $-\frac{\pi}{2}<argz<\frac{\pi}{2}$ ，再

(3) 然后, 将 $\operatorname{Im}(w_2) > 0$ 映为 $|w| > 1$ , 即将边界上点 $-1, 0, 1$ 依次映为 $-i$ , $-1, i$ 并令 $i \to \infty, -i \to 0$ , 由交比不变性及映射的性质得 $w = \frac{w_2 + i}{w_2 - i}$ , 所以

$$
w = \frac {w _ {2} + \mathrm{i}}{w _ {2} - \mathrm{i}} = \frac {w _ {1} ^ {2} + \mathrm{i}}{w _ {1} ^ {2} - \mathrm{i}} = \frac {(1 - z) ^ {2} + \mathrm{i} (1 + z) ^ {2}}{(1 - z) ^ {2} - \mathrm{i} (1 + z) ^ {2}}
$$

6. 解 令 $z - 2 = \xi, \frac{w - 2\mathrm{i}}{2} = w_1$ ，则映射 $w_1 = \varphi(\xi)$ 将 $|\xi| < 1$ 映为 $|w_1| < 1$ ；且将 $\xi = 0$ 映为 $w_1 = -\frac{\mathrm{i}}{2}$ . 由逆映射为 $\xi = \varphi^{-1}(w_1)$ ，得 $\xi = \mathrm{e}^{\mathrm{i}\theta} \frac{w_1 + \frac{\mathrm{i}}{2}}{1 - w_1 \frac{\mathrm{i}}{2}}$ ，即

$$
z = 2 + \mathrm{e} ^ {\mathrm{i} \theta} \frac {(w - 2 \mathrm{i}) / 2 + \mathrm{i} / 2}{1 - \mathrm{i} / 2 \cdot (w - 2 \mathrm{i}) / 2} = 2 \left(1 + \mathrm{e} ^ {\mathrm{i} \theta} \frac {w - \mathrm{i}}{2 - \mathrm{i} w}\right) = g (w)
$$

由题给条件 $\arg f'(2) = 0$ ，知 $\arg g'(i) = \arg (1 / f'(2)) = 0$ ，而 $g'(i) = \frac{2}{3}\mathrm{e}^{\mathrm{i}\theta}$ ，所以 $\theta = 0$ ，从而 $z = 2\left(1 + \frac{w - i}{2 - iw}\right)$ ，于是 $w = \frac{z - (2 - i)}{\mathrm{i}z / 2 + (1 - i)}.$ 

7. 解 考虑上面 4 个圆周与实轴交点之间的变换. 设 $w = f(z)$ 将 $z = -8, -6, 12, 24$ 映为 $w = -1, -\rho, \rho, 1$ , 由交比不变性, 得

$$
\frac {1 2 + 8}{1 2 + 6}: \frac {2 4 + 8}{2 4 + 6} = \frac {\rho + 1}{\rho + \rho}: \frac {1 + 1}{1 + \rho}
$$

得 $\rho = \frac{2}{3}\left(\frac{3}{2}\right)$ 舍去于是有

$$
\frac {z + 8}{z + 6}: \frac {2 4 + 8}{2 4 + 6} = \frac {w + 1}{w + \frac {2}{3}}: \frac {1 + 1}{1 + \frac {2}{3}}
$$

即

$$
w = \frac {2 z}{z + 2 4}
$$

8. 解 (1) 如图 6.13. 首先, 将角形域映为上半平面, 这要作两个变换. 一是 $\dot{w}_1 = e^{\pi i/4} z$ , 将图形逆转 $\frac{\pi}{4}$ , 二是 $w_2 = w_1^{4/3}$ , 将角形域放大为上半平面. 这时, 点 $z = 1 - i, i, 0$ 映为 $\sqrt[3]{4}, -1, 0$ .

(2) 再将点 $\sqrt[3]{4}, -1,0$ 映为点 $w = 2, -1,0$ , 这可由交比不变性求得

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/cad01ffefdbe1c000f3de79ab2511547bfcd1f4fbe10b5ac45bc8673a6904f2d.jpg)



图6.13


$$
\frac {w + 1}{w}: \frac {2 + 1}{2} = \frac {w _ {2} + 1}{w _ {2}}: \frac {\sqrt [ 3 ]{4} + 1}{\sqrt [ 3 ]{4}} \Rightarrow w = \frac {2 (\sqrt [ 3 ]{4} + 1) w _ {2}}{(\sqrt [ 3 ]{4} - 2) w _ {2} + 3 \sqrt [ 3 ]{4}}
$$

将 $w_{1}, w_{2}, w$ 复合得所求变换为

$$
w = \frac {2 (\sqrt [ 3 ]{4} + 1) e ^ {\pi i / 3} z ^ {4 / 3}}{(\sqrt [ 3 ]{4} - 2) e ^ {\pi i / 3} z ^ {4 / 3} + 3 \sqrt [ 3 ]{4}}
$$

9. 解 可求其逆变换, 即求将半带域 $D: \operatorname{Re}(z) > 0, 0 < \operatorname{Im}(z) < \pi$ 变为上半平面的映射. 将 $D$ 理解为三角形, 顶点为 $\alpha_{1} = \pi \mathrm{i}, \alpha_{2} = 0, \alpha_{3} = \infty$ , 三内角为 $\frac{\pi}{2}, \frac{\pi}{2}$ , 0. 于是 $\beta_{1} = \frac{1}{2}, \beta_{2} = \frac{1}{2}, \beta_{3} = 0$ . 取其在 $w$ 平面实轴上对应点为 $-1, 1, \infty$ , 于是, 有

$$
\begin{array}{r l} w & = k \int_ {0} ^ {z} (z + 1) ^ {\frac {1}{2} - 1} (z - 1) ^ {\frac {1}{2} - 1} \mathrm{d} z + c _ {1} \\ & = k \int_ {0} ^ {z} \frac {\mathrm{d} z}{\sqrt {z ^ {2} - 1}} = k \operatorname{arcch} z + c \quad (c = c _ {1} - k \operatorname{arcch} 0) \end{array}
$$

将 $w = 0, z = 1$ 代入，得 $c = 0$ ，将 $w = -1, z = \pi i$ 代入，得 $k = 1$ ，于是 $w = \operatorname{arcch} z$ 所求映射为： $z = \operatorname{ch} w$ .

## 五、教科书习题六解答

## A 类

1. 求 $w = 3z^2$ 在 $z = i$ 处的伸缩率和旋转角. 问 $w = 3z^2$ 将经过点 $z = i$ 且平行于实轴正向的曲线的切线方向映射成 $w$ 平面上哪一个方向? 并作图.

解 由题 $w' = 6z$ ，从而 $\arg w'(i) = \arg(6i) = \frac{\pi}{2}, |w'(i)| = |6i| = 6.$ 当 $z = i$ 时， $w = 3(i)^2 = -3$ ，即 $z = i, w = -3$ ，且旋转 $\frac{\pi}{2}$ .

2. 在映射 $w = \mathrm{i}z$ 下，下列图形映射成什么图形？

(1) 以 $z_{1} = \mathrm{i}, z_{2} = -1, z_{3} = 1$ 为顶点的三角形；

(2) 闭圆域: $|z - 1| \leqslant 1$ .

解（1）在 $w = \mathrm{i}z$ 下， $z_{1} = \mathrm{i}, z_{2} = -1, z_{3} = 1$ ，被映成 $w_{1} = -1, w_{2} = -\mathrm{i}, w_{3} = \mathrm{i}$ ，即将三角形映成三角形（如图6.14）.

(2) 在 $w = \mathrm{i}z$ 下, $z_{1} = 0$ , $z_{2} = 1 + \mathrm{i}$ , $z_{3} = 2$ , 被映成 $w_{1} = 0$ , $w_{2} = -1 + \mathrm{i}$ , $w_{3} = 2\mathrm{i}$ , 由保圆性知 $|z - 1| \leqslant 1$ 被映成 $|z - \mathrm{i}| \leqslant 1$ .

3. 证明映射 $w = z + \frac{1}{z}$ 把圆周 $|z| = c (>0)$ 映射成椭圆：

$$
u = \left(c + \frac {1}{c}\right) \cos \theta , v = \left(c - \frac {1}{c}\right) \sin \theta .
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/b975a77d7ee2e268be1adc38ec6c774fee6902809bf767d672687f99ba65271d.jpg)



图6.14


证 设 $z = r(\cos \theta + \mathrm{i}\sin \theta), w = u + \mathrm{i}v$ ，则

$$
\begin{array}{r l} w & = z + \frac {1}{z} = (r \cos \theta + \mathrm{i} \sin \theta) + \frac {1}{r (\cos \theta + \mathrm{i} \sin \theta)} \\ & = r \cos \theta + r \mathrm{i} \sin \theta + \frac {\cos \theta - \mathrm{i} \sin \theta}{r (\cos^ {2} \theta + \sin^ {2} \theta)} = \left(r + \frac {1}{r}\right) \cos \theta + \mathrm{i} \left(r - \frac {1}{r}\right) \sin \theta \end{array}
$$

又 $|z| = c$ ，即 $r = c$ ，所以 $\pmb {w} = \left(c + \frac{1}{c}\right)\cos \theta +\mathrm{i}\left(c - \frac{1}{c}\right)\sin \theta ,$ 从而

$$
u = \left(c + \frac {1}{c}\right) \cos \theta , v = \left(c - \frac {1}{c}\right) \sin \theta .
$$

4. 证明: 在映射 $w = \mathrm{e}^{\mathrm{i}z}$ 下, 互相正交的直线族 $\operatorname{Re} z = c_1$ 与 $\operatorname{Im} z = c_2$ 依次映射成互相正交的直线族 $v = u \tan c_1$ 与圆族 $u^2 + v^2 = \mathrm{e}^{-2c_2}$ .

证 设 $z = x + \mathrm{i}y, w = u + \mathrm{i}v, \operatorname{Re} z = c_1 = x, \operatorname{Im} z = c_2 = y$ ，所以 $w = \mathrm{e}^{\mathrm{i}z} = \mathrm{e}^{-y}(\cos x + \mathrm{i}\sin x)$ ，即 $u = \mathrm{e}^{-c_2}\cos c_1, v = \mathrm{e}^{-c_2}\sin c_1, v = u\tan x = u\tan c_1$ 是一族直线， $u^2 + v^2 = \mathrm{e}^{-2y} = \mathrm{e}^{-2c_2}$ 是一族圆。显然，过原点的直线与以圆点为圆心的圆是正交的。

5. 映射 $w = z^2$ 把上半个圆域: $|z| < R, \operatorname{Im} z > 0$ , 映射成什么?

解. 因 $w' = 2z$ , 除原点外是保角映射, 所以把 $|z| < R$ , 映射为 $|w| < R^2$ ; $0 < \arg z < \pi$ 映射为 $0 < \arg w < 2\pi$ . 即映射成除正实轴外, 以原点为圆心, $R^2$ 为半径的圆. 如图6.15.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/98d233f2e03ef4573dc8d1e7d55f014ec4edd6d76eab3e87bc8a53c3ee1b2c67.jpg)



图6.15


6. 求下列区域在指定的映射下的像域.
(1) $Rez > 0, w = iz + i.$ (2) $Imz > 0, w = (1 + i)z.$ (3) $0 < Imz < \frac{1}{2}, w = \frac{1}{z}.$ (4) $Rez > 1, Imz > 0, w = \frac{1}{z}.$ 

解 (1) $\operatorname{Re} z > 0, w = \mathrm{i}z + \mathrm{i}$ . 在 $w = \mathrm{i}z + \mathrm{i}$ 下, $A: z = 0 \to A': w = \mathrm{i}, B: z = +\infty \to B': w = +\infty \mathrm{i} + \mathrm{i}$ ; 所以 $\operatorname{Re} z > 0 \to \operatorname{Im} w > 1$ , 即映射成 $w$ 平面上 $\operatorname{Im} w > 1$ 的上半平面, 如图6.16.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/144843e003e69cbc3c2667fae257d193723928759cf9da013c5b09f41d2c45f5.jpg)



图6.16



图6.17


(2) $\operatorname{Im} z > 0, w = (1 + \mathrm{i})z$ . 在映射 $w = (1 + \mathrm{i})z$ 下， $z$ 平面上点 $z = -1, 0, 1, \mathrm{i}$ 依次映射为 $w$ 平面上点 $w = -1 - \mathrm{i}, 0, 1 + \mathrm{i}, \mathrm{i} - 1$ . 所以 $\operatorname{Im}(w) > \operatorname{Re}(w)$ 如图6.17.

(3) $0 < \operatorname{Im} z < \frac{1}{2}, w = \frac{1}{z}$ . 在映射 $w = \frac{1}{z}$ 下，将 $z$ 平面上的点 $z = +\infty + \frac{\mathrm{i}}{2}, \frac{1 + \mathrm{i}}{2}, \frac{\mathrm{i}}{2}, \frac{-1 + \mathrm{i}}{2}, -\infty + \frac{\mathrm{i}}{2}$ . 依次映射为 $w$ 平面上的点 $w = 0, 1 - \mathrm{i}, -2\mathrm{i}, -1 - \mathrm{i}, 0$ ; 即将 $z$ 平面实轴映为 $w$ 平面实轴， $z$ 平面上直线 $y = \frac{1}{2}$ 映为 $w$ 平面上圆周 $|w + \mathrm{i}| = 1$ ，所以映射成区域为 $|w + \mathrm{i}| > 1, \operatorname{Im}(w) < 0$ (如图6.18).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/b97812b2df92d883719a1e3cc4c022dbb442737289c210c40a18a66ccca5783e.jpg)



图6.18


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/2065b0403fc841f18b61eb70a01ba5568d15740086badfc4588fbc18dce4f768.jpg)



图6.19


(4) $\operatorname{Re} z > 1, \operatorname{Im} z > 0, w = \frac{1}{z}$ . 

$\operatorname{Re} z > 1, \operatorname{Im} z > 0$ ，即 $x > 1, y > 0$ ，而 $w = \frac{1}{z} = \frac{1}{x + \mathrm{i}y} = \frac{x}{x^2 + y^2} - \frac{y\mathrm{i}}{x^2 + y^2}$ ，故 $\operatorname{Im} w < 0, \operatorname{Re} w > 0.$ 

又由 $z = 1 \to w = 1, z = 1 + \mathrm{i}\infty \to w = 0, z = 1 + \mathrm{i}\to w = \frac{1}{2} -\frac{1}{2}\mathrm{i}$ 此三点为$\left|w - \frac{1}{2}\right| = \frac{1}{2}$ 上三点. 依绕向确定区域实轴映为实轴、映射区域为: $\operatorname{Im} w < 0$ , $\left|w - \frac{1}{2}\right| < \frac{1}{2}$ (见图6.19).

7. 求把上半平面 $\operatorname{Im} z > 0$ 映射成单位圆 $|w| < 1$ 的分式线性映射 $w = f(z)$ , 并满足条件:

(1) $f(\mathrm{i}) = 0, f(-1) = 1$ ; (2) $f(\mathrm{i}) = 0, \arg f'(\mathrm{i}) = 0$ . 

解（1）所求分式线性映射应有下列形式. $w = \mathrm{e}^{\mathrm{i}\theta \frac{z - \lambda}{z - \overline{\lambda}}}$ ，由 $f(\mathrm{i}) = 0, f(-1) = 1$ 得 $\lambda = \mathrm{i}, k = -\mathrm{i}$ ，故

$$
w = - \mathrm{i} \frac {z - \mathrm{i}}{z + \mathrm{i}}
$$

(2) 由 $f(i) = 0$ ，知 $w = e^{i\theta} \frac{z - i}{z + i}$ ，由 $\arg f'(i) = 0$ 得 $\theta = \frac{\pi}{2}$ ，故 $w = i \frac{z - i}{z + i}$ .

8. 求把单位圆映射成单位圆的分式线性映射，并满足条件：

(1) $f\left(\frac{1}{2}\right)=0, f(-1)=1;$ (2) $f\left(\frac{1}{2}\right)=0, \arg f'\left(\frac{1}{2}\right)=-\frac{\pi}{2}.$ 

解（1）所求分式线性映射为 $w = \mathrm{e}^{\mathrm{i}\varphi}\frac{z - \alpha}{1 - \bar{\alpha}z}$ ，由 $f\left(\frac{1}{2}\right) = 0$ ，知 $\alpha = \frac{1}{2}$ ，由 $f(-1) = 1$ ，得 $\varphi = \pi$ ，故 $w = \frac{2z - 1}{z - 2}$ .

(2) 由 $f\left(\frac{1}{2}\right) = 0$ ，知 $\alpha = \frac{1}{2}$ ，从而有 $w = \mathrm{e}^{\mathrm{i}\varphi}\frac{2z - 1}{2 - z}, w' = \mathrm{e}^{\mathrm{i}\varphi}\frac{3}{(2 - z)^2}, w' = \frac{4}{3}\mathrm{e}^{\mathrm{i}\varphi}$ ，由 $\arg f'\left(\frac{1}{2}\right) = \frac{1}{2}$ ，知 $\varphi = \frac{\pi}{2}$ ，故 $w = \mathrm{i}\frac{2z - 1}{2 - z}$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/a8a6b88e27730bf29def945573b163debe108710c1cb5bcac401c1bddf70b103.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/73cfe93b7db1bd1e51fb08fc868ac0462b63c245578bf60db9a4e4e394574aa6.jpg)


9. 把点 $z = 1, \mathrm{i}, -\mathrm{i}$ 分别映射成点 $w = 1, 0, -1$ 的分式线性映射把单位圆 $|z| < 1$ 映射成什么？并求出这个映射(图6.20).


图6.20


解 由分式线性映射的保交比不变性可知,有交比式

$$
\frac {w - 1}{w - 0}: \frac {- 1 - 1}{- 1 - 0} = \frac {z - 1}{z - i}: \frac {- i - 1}{- i - i}
$$

解之得 $w = \frac{(z - \mathrm{i})(1 + \mathrm{i})}{(1 + z) + 3\mathrm{i}(1 - z)}$ .由绕向确定，把 $|z| < 1$ 映射成 $\operatorname {Im}w < 0$ 

10. 把下面(图 6.21)中阴影部分所示(边界为直线段或圆弧)的域保形地且互为单值地映射成上半平面, 求出实现各该映射的任一函数.

(1) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/73d9fbba2510ef4bde62491e154e4b3a8f1084c8207978f84405c8380ff84154.jpg)



(2)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/6fb67d7eeed3745b59c89754acde2eda88ea4af6387a990878c15b757ae78988.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/d30cfe2b0b66d687da74a80015562c46e3b44b9881f45979addf30c6fa7b65b7.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/eddb694ec55495ccf6fcae07e7e9d1a048316c3a4ac787830a1d397dcebf7942.jpg)


(4) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/8bb7370dfdbc8a8ecb1aa033ac82cfdb57c394336d09ff1d78ebf0025bc3695a.jpg)


单位圆外部，且沿虚轴由i到 $\infty$ 有割痕

沿连结点 $z = 0$ 和 $z = ai$ 的线段有割痕的上半平面

(5) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/e5b3970bb5f9c6d594853446af0fb1398ada18656a13624a0e334a131899e359.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/f233b0a1045cc0e1fdd1f7d4abe700c1ac2f8e8b1b96a46413a8669554020c21.jpg)



图6.21


解 (1)

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/0388e646fdc6a059ad768d039b18c51bec0d057f379f2ed3a7ec0f15df714bc9.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/33a7b1e011e0072e1d411609c8559e28dfd8bc07aef56b4cea5fff9c4296e757.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/8432fa163721deb35f01e578d69cea020a9ebd20d0f9614327ff271eaeb136a5.jpg)


(2) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/381ce3bd5e68eb97b07109c3ee99b5871af1717a0d7b65466d3b52d3cfd3c71b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/4bf1beeb1ac1fbbf548beae5e7b9aea1e353d8ec5ce788d156dec82828683b7b.jpg)


(3) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/7e60f96f21b11ccd1099b2243ac233c81c7040edd60619366a0ab562a321af4d.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/5c41e1cd77a7859d15d9e279d152a52b900e1318921f430d8b68ebb2985ef1dd.jpg)


(4) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/9c313ac3113e078e7704f63e218657f95fadee88594a85e28c2e6fefdf59d03c.jpg)


故

$$
w = w _ {2} ^ {\frac {1}{2}} = (w _ {1} + a ^ {2}) ^ {\frac {1}{2}} = (z ^ {2} + a ^ {2}) ^ {\frac {1}{2}}
$$

(5) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/2877776c2afaa005a04f4d7eda701089ec374d54e904bb10f11a25eb05abd93e.jpg)


故

$$
w = w _ {3} ^ {2} = (- w _ {2}) ^ {2} = \left(\frac {w _ {1} + 1}{w _ {1} - 1}\right) ^ {2} = \left(\frac {z ^ {\frac {1}{2}} + 1}{z ^ {\frac {1}{2}} - 1}\right) ^ {2}
$$

(6) 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/95ad3902f5c6c631aa8843fec9e58da1a54d2b2ce694cfcdde827cba99e7c025.jpg)


故

$$
w = \mathrm{e} ^ {w _ {3}} = \mathrm{e} ^ {2 \pi w _ {2}} = \mathrm{e} ^ {2 \pi \mathrm{i} w _ {1}} = \mathrm{e} ^ {2 \pi \mathrm{i} \frac {z}{z - 2}}
$$

## B 类

1. 设 $w = f(z)$ 是单位圆盘到自身的分式线性映射，证明对于单位圆内任意两点 $z_{1}, z_{2}$ 有

$$
\left| \frac {z - z _ {2}}{1 - \bar {z} _ {1} z _ {2}} \right| = \left| \frac {w _ {1} - w _ {2}}{1 - \overline {{{w}}} _ {1} w _ {2}} \right|, w _ {k} = f (z _ {k} ^ {\prime}) \quad (k = 1, 2)
$$

证 由 $w = f(z) = \mathrm{e}^{\mathrm{i}\theta}\frac{z - \alpha}{1 - \bar{\alpha}z} (\theta \in R, |\alpha| < 1)$ 于是

$$
w _ {k} = f (z _ {k}) = \mathrm{e} ^ {\mathrm{i} \theta} \frac {z _ {k} - \alpha}{1 - \bar {\alpha} z _ {k}}, k = 1, 2.
$$

$$
\begin{array}{r l} w _ {1} - w _ {2} & = \mathrm{e} ^ {\mathrm{i} \theta} \frac {(z _ {1} - \alpha) (1 - \bar {\alpha} z _ {2}) - (z _ {2} - \alpha) (1 - \bar {\alpha} z _ {1})}{(1 - \bar {\alpha} z _ {1}) (1 - \bar {\alpha} z _ {2})} \\ & = \mathrm{e} ^ {\mathrm{i} \theta} \frac {(1 - | \alpha | ^ {2}) (z _ {1} - z _ {2})}{(1 - \bar {\alpha} z _ {1}) (1 - \bar {\alpha} z _ {2})} \end{array}
$$

$$
1 - \bar {w} _ {1} w _ {2} = 1 - \overline {{\left(\frac {z _ {1} - \alpha}{1 - \bar {\alpha} z _ {1}}\right)}} \cdot \left(\frac {z _ {2} - \alpha}{1 - \bar {\alpha} z _ {2}}\right) = \frac {(1 - | \alpha | ^ {2}) (1 - \bar {z} _ {1} z _ {2})}{(1 - \alpha \bar {z} _ {1}) (1 - \bar {\alpha} z _ {2})}
$$

从而

$$
\begin{array}{r l} \left| \frac {w _ {1} - w _ {2}}{1 - \bar {w} _ {1} w _ {2}} \right| & = | e ^ {i \theta} | \left| \frac {(1 - | a | ^ {2}) (z _ {1} - z _ {2})}{(1 - | a | ^ {2}) (1 - \bar {z} _ {1} z _ {2})} \right| \left| \frac {(1 - a \bar {z} _ {1}) (1 - \bar {a} z _ {2})}{(1 - \bar {a} z _ {1}) (1 - \bar {a} z _ {2})} \right| \\ & = \left| \frac {z _ {1} - z _ {2}}{1 - \bar {z} _ {1} z _ {2}} \right| \end{array}
$$

2. 求出一个把右半平面 $\operatorname{Re} z > 0$ 映射成单位圆 $|w| < 1$ 的保形映射（图6.22）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/0ede13726abf860f11aa9e3337207608f78d34008166cad77777d7c918bda52b.jpg)



图6.22


解. 如图所示. 首先做变换 $w_{1} = \mathrm{e}^{\frac{\pi}{2}\mathrm{i}}\cdot z$ 将 $D:\operatorname{Re}z > 0$ 映为上半平面 $\operatorname{Im}w_1 > 0$ 再做 $w = \mathrm{e}^{\mathrm{i}\theta}\frac{w_1 - \lambda}{w_1 - \lambda} (\operatorname{Im}\lambda >0,\theta$ 为实数) 可将上半平面 $\operatorname{Im}w_1 > 0$ 映为单位圆盘 $|w| < 1$ . 复合上述映射, 得

$$
w = \mathrm{e} ^ {\mathrm{i} \theta} \frac {\mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}} \cdot z - \lambda}{\mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}} \cdot z - \bar {\lambda}} = \mathrm{e} ^ {\mathrm{i} \theta} \frac {\mathrm{i} z - \lambda}{\mathrm{i} z - \bar {\lambda}}
$$

若令 $\alpha = \mathrm{i}\overline{\lambda}$ ，则 $w = \mathrm{e}^{\mathrm{i}\theta \frac{z - \overline{\alpha}}{z + \alpha}}$ (Re $\alpha >0,\theta$ 实数).

3. 求出一个单位圆到自身的分式线性映射, 使得 $\frac{1}{2}, 2$ 为不变点, $(5 + 3\mathrm{i}) / 4$ 变为无穷远点.

解 由题知 $z_{1} = \frac{1}{2}, z_{2} = 2, z_{3} = \frac{5 + 3\mathrm{i}}{4}$ 分别映为 $w_{1} = \frac{1}{2}, w_{2} = 2, w_{3} = \infty$ ，故由分式线性映射的保交比不变性可知

$$
\frac {w - \frac {1}{2}}{w - 2} = \frac {z - \frac {1}{2}}{z - 2}: \frac {\frac {5 + 3 \mathrm{i}}{4} - \frac {1}{2}}{\frac {5 + 3 \mathrm{i}}{4} - 2} \longrightarrow \frac {w - \frac {1}{2}}{w - 2} = \frac {z - \frac {1}{2}}{z - 2} \cdot \frac {3 \mathrm{i} - 3}{3 + 3 \mathrm{i}}
$$

从中解出 $w=\frac{(1-4i)z-2+2i}{2(1-i)z+i-4}$ .

4. 求 $w = \mathrm{i}\frac{z + 2}{z - 2}$ 将 $|z| > 2$ 映射成的区域.

解 在 $w = \mathrm{i}\frac{z + 2}{z - 2}$ 下，在 $|z| = 2$ 上取相异点 $z_{1} = -2\mathrm{i}, z_{2} = -2, z_{3} = 2\mathrm{i}, z_{4} = 2$ ，则分别映为 $w_{1} = -1, w_{2} = 0, w_{3} = 1, w_{4} = +\infty$ ，故 $|z| = 2$ 映为实轴 $\operatorname{Im} z = 0$ 。另取 $z = 0$ ，知 $w = -\mathrm{i}$ ，故 $|z| > 2$ 在 $w = \mathrm{i}\frac{z + 2}{z - 2}$ 下映为 $\operatorname{Im} w > 0$ 。

5. 求把 $z$ 平面上的区域 $0 < \arg z < \frac{\pi}{2}$ 映射成 $w$ 平面上的区域 $\operatorname{Im} w > 0$ , 且把点 $z_1 = \sqrt{2} i, z_2 = 0, z_3 = 1$ 依次映射成点 $w_1 = 0, w_2 = \infty, w_3 = -1$ 的保形映射.

解（1）首先做变换 $w^{\prime} = z^{2}$ 将 $z$ 平面上角形域 $0 < \arg z < \frac{\pi}{2}$ 映射成 $\operatorname{Im} w^{\prime} > 0$ ，且同时把点 $z_{1} = \sqrt{2} i, z_{2} = 0, z_{3} = 1$ 依次映射成点 $w^{\prime}_{1} = -2, w^{\prime}_{2} = 0, w^{\prime}_{3} = 1$ .

(2) 再做变换将 $w_1' = -2, w_2' = 0, w_3' = 1$ 分别映为 $w_1 = 0, w_2 = \infty, w_3 = -1$ , 由保交比性知

$$
- w = \frac {w ^ {\prime} + 2}{w ^ {\prime} - 0}: \frac {1 + 2}{1 - 0}
$$

则

$$
w = - \frac {w ^ {\prime} + 2}{3 w ^ {\prime}}
$$

故复合上述映射得 $w = -\frac{z^2 + 2}{3z^2}$ .

6. 试将 $\operatorname{Im} z > 0$ 保形映射成等腰直角三角形, 而且使 $z = 0, 1, \infty$ 分别于 $w = 0, a, a + a\mathrm{i}(a > 0)$ 相对应(图6.23).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/0ce14d97147502338aebb25baafc9e91911f7bbb8216d57ea8e308b1b882ccc5.jpg)



图6.23


解 $\triangle w_{1}w_{2}w_{3}$ 在 $w_{1}$ 和 $w_{3}$ 处的内角分别为 $\frac{\pi}{4}$ , 在 $w_{2}$ 处的内角为 $\frac{\pi}{2}$ . 点 $z_{1} = 0, z_{2} = 1$ , 和 $z_{3} = \infty$ 分别对应于 $\triangle w_{1}w_{2}w_{3}$ 的三个顶点 $w_{1} = 0, w_{2} = a$ 和 $w_{3} = a(1 + i)$ . 根据退化情形的施瓦兹-克里斯托费尔映射公式, 即得映射为

$$
\begin{array}{r l} w & = f (z) = A \int_ {0} ^ {z} z \left(\left(\frac {\pi}{4} / \pi\right) ^ {- 1}\right) \cdot (z - 1) \left(\left(\frac {\pi}{2} / \pi\right) ^ {- 1}\right) \mathrm{d} z + B \\ & = A \int_ {0} ^ {z} z ^ {- \frac {3}{4}} \cdot (z - 1) ^ {- \frac {1}{2}} \mathrm{d} z + B = A \int_ {0} ^ {z} \frac {\mathrm{d} z}{\sqrt [ 4 ]{z ^ {3} (z - 1) ^ {2}}} + B \end{array}
$$

当 $z = 0$ 时对应 $w = 0$ ，则 $B = 0$ .当 $z = 1$ 时对应于 $w = a$ ，则

$$
a = A \int_ {0} ^ {1} \frac {1}{\sqrt [ 4 ]{x ^ {3} (x - 1) ^ {2}}} \mathrm{d} x, \quad A = a / \int_ {0} ^ {1} \frac {\mathrm{d} x}{\sqrt [ 4 ]{x ^ {3} (x - 1) ^ {2}}}
$$

于是所要求的保形映射为

$$
w = A \int_ {0} ^ {z} \frac {\mathrm{d} z}{\sqrt {z ^ {3} (z - 1) ^ {2}}} \quad \left(A = \frac {a}{\int_ {0} ^ {1} \frac {\mathrm{d} x}{\sqrt [ 4 ]{x ^ {3} (x - 1) ^ {2}}}}\right)
$$

其中

$$
\begin{array}{l} A = a \Big / \int_ {0} ^ {1} x ^ {- \frac {3}{4}} (1 - x) ^ {- \frac {1}{2}} \mathrm{d} x = a \Big / \frac {\Gamma \left(\frac {1}{4}\right) \Gamma \left(\frac {1}{2}\right)}{\Gamma \left(\frac {3}{4}\right)} \\ = \frac {a \Gamma \left(\frac {3}{4}\right)}{\Gamma \left(\frac {1}{4}\right) \Gamma \left(\frac {1}{2}\right)} = a \frac {\sqrt {2} \pi}{\Gamma \left(\frac {1}{4}\right)} \cdot \frac {1}{\sqrt {\pi}} \cdot \frac {1}{\Gamma \left(\frac {1}{4}\right)} = \frac {a \sqrt {2 \pi}}{\left[ \Gamma \left(\frac {1}{4}\right) \right] ^ {2}} \end{array}
$$

7. 求把上半 $z$ 平面映射成 $\pmb{w}$ 平面中如下图所示的阴影部分的保形映射，并使 $x = 0$ 对应于 $A$ 点， $x = -1$ 对应于 $B$ 点(图6.24).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/89f8c4788c2e62e0c06d0df15ba2bacc03d64263b0f8cfc65d2db60188ab7b03.jpg)



图6.24


解 阴影部分为一无界的三角形域, 其中顶点分别为 $w_{1}=\pi i, w_{2}=\infty, w_{3}=\infty$ , 顶角分别为 $\alpha_{1}=\frac{3}{2}\pi, \alpha_{2}=0, \alpha_{3}=-\frac{\pi}{2}$ , 设 $x_{1}=-1, x_{2}=0$ 分别对应 $w_{1}(B \text{ 点}), w_{2}(A \text{ 点})$ , 令 $x_{3}=\infty$ 对应 $w_{3}(C \text{ 点})$ . 这样 z 平面中实轴上 $(\infty,-1)$ 对应 w 平面中虚轴上 CB 边 $(-1,0)$ 对应 BA 边 (Imw=

$\pi, \mathrm{Re}w < 0$ ; $(0, \infty)$ 对应实轴上 $AC$ 边, 由多角形区域的映射公式

$$
\begin{array}{r l} w & = k \int (z + 1) ^ {\frac {1}{2}} (z - 0) ^ {- 1} \mathrm{d} z + c = k \int \frac {\sqrt {z + 1}}{z} \mathrm{d} z + c \\ & = k \left(2 \sqrt {z + 1} + \ln \frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1}\right) + c \end{array}
$$

又 $z = -1$ 对应 $w = \pi \mathrm{i}$ ，故由上式有 $k(\pi \mathrm{i}) + c = \pi \mathrm{i}$ ，记 $k = k_{1} + \mathrm{i}k_{2}, c = c_{1} + \mathrm{i}c_{2}$ ，知 $c_{1} = k_{2}\pi, c_{2} + k_{1}\pi = \pi.$ 

另注意到 $\sqrt{z + 1}$ 与 $\ln \frac{\sqrt{z + 1} - 1}{\sqrt{z + 1} + 1}$ 均取主值分支，且当 $z = x$ 沿 $z$ 平面上正实轴趋于 $\infty$ 时，相应的

$$
w = k \left(2 \sqrt {z + 1} + \ln \frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1}\right) + c
$$

在 $w$ 平面实轴上趋于 $\infty, ((0, \infty)$ 对应实轴上 $AC$ 边), 其虚部 $\operatorname{Im} w = 0$ . 于是

$$
0 = \lim _ {z \rightarrow x \rightarrow \infty^ {+}} \operatorname{Im} w = c _ {2} + \lim _ {x \rightarrow \infty^ {+}} \left\{\left(2 \sqrt {x + 1}\right) k _ {2} + k _ {2} \ln \frac {\sqrt {x + 1} - 1}{\sqrt {x + 1} + 1} \right\}
$$

$$
= c _ {2} + \lim _ {t \rightarrow \infty^ {+}} \left\{\ln e ^ {2 t} \cdot \frac {t - 1}{t + 1} \right\} k _ {2}
$$

其中 $t = \sqrt{x + 1}$ ，因为 $\lim_{t\to \infty^{+}}\mathrm{e}^{2t}\left(\frac{t - 1}{t + 1}\right) = +\infty$ ，故若使上式成立，需 $k_{2} = 0,c_{2} = 0$ ，再由上面所设可确定出常数 $k$ 与 $c$ 分别为 $k = 1,c = 0$ ，所求映射为

$$
w = 2 \sqrt {z + 1} + \ln \frac {\sqrt {z + 1} - 1}{\sqrt {z + 1} + 1}
$$

8. 试证明函数 $w = \int_{0}^{z} \frac{\mathrm{d}z}{\sqrt{z(1 - z^2)}}$ 将上半平面 $\operatorname{Im} z > 0$ 映射成为一个边长等于 $\frac{1}{2\sqrt{2\pi}} \Gamma^2 \left( \frac{1}{4} \right)$ 的正方形内部.

证 (1)首先, 若 $ABCD$ 是任给一正方形, 由保角映射的原理, 存在惟一的映射, 将第一象限的角域 $(x > 0, y > 0)$ 映为三角形 $ABC$ 的内部, 且点 $0, 1, \infty$ 分别映为顶点 $A, B, C$ , 如图6.25. 同时, 正虚轴映为对角线 $AC$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/6daadd4b20b7d2b6cb684c8008aa8c50c117cc0c4121d6a59264c8b563524adb.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/39be3a36a51e485d547869239f1caf106b62489d4456f4c2e178d4821770ec26.jpg)



图6.25


由对称原理,此映射及越过正虚轴的解

析延拓构成一个保角映射 $w = f(z)$ ，将整个上半平面 $\operatorname{Im} z > 0$ ，映成正方形ABCD，且点 $-1,0,1,\infty$ 分别对应 $D, A, B, D$ ，则

$$
w = f (z) = c _ {1} \int_ {0} ^ {z} (z + 1) ^ {\frac {1}{2} - 1} (z - 0) ^ {\frac {1}{2} - 1} (z - 1) ^ {\frac {1}{2} - 1} \mathrm{d} z + c _ {2}
$$

即

$$
w = c _ {1} \int_ {0} ^ {z} \frac {\mathrm{d} z}{\sqrt {z (1 - z ^ {2})}} + c _ {2}
$$

故

$$
w = \int_ {0} ^ {z} \frac {\mathrm{d} z}{\sqrt {z (1 - z ^ {2})}}
$$

可将 $\operatorname{Im} z > 0$ 映成正方形的内部.

(2) 现证此正方形边长 $l=\frac{1}{2\sqrt{2\pi}}\Gamma^{2}\left(\frac{1}{4}\right)$ .

由于 $0 \leqslant z \leqslant 1$ ，与 $AB$ 边对应，则

$$
\begin{array}{l} l = | A B | = \int_ {0} ^ {1} \left| \frac {\mathrm{d} w}{\mathrm{d} z} \right| | \mathrm{d} z | = \int_ {0} ^ {1} x ^ {- \frac {1}{2}} (1 - x ^ {2}) ^ {- \frac {1}{2}} \mathrm{d} x = \int_ {0} ^ {1} t ^ {- \frac {3}{4}} (1 - t) ^ {- \frac {1}{2}} \frac {\mathrm{d} t}{2}. \\ = \frac {1}{2} \int_ {0} ^ {1} t ^ {\frac {1}{4} - 1} (1 - t) ^ {\frac {1}{2} - 1} \mathrm{d} t = \frac {1}{2} \frac {\Gamma \left(\frac {1}{4}\right) \Gamma \left(\frac {1}{2}\right)}{\Gamma \left(\frac {3}{4}\right)} = \frac {1}{2 \sqrt {2 \pi}} \Gamma^ {2} \left(\frac {1}{4}\right) \end{array}
$$

9. 试将 $\operatorname{Im} z > 0$ 保形映射成具有锐角 $\pi / 6, \pi / 3$ 的直角三角形，而且使 $z = 0, 1, \infty$ 分别与 $w = 0, a, a + \frac{a}{\sqrt{3}}\mathrm{i}$ 对应 $(a > 0)$ .

解 与第6题同理, 可知所求映射为

$$
\begin{array}{r l} w & = f (z) = A \int_ {0} ^ {z} z \left(\left(\frac {\pi}{6} / \pi\right) ^ {- 1}\right) (z - 1) \left(\left(\frac {\pi}{2} / \pi\right) ^ {- 1}\right) \mathrm{d} z + B \\ & = A \int_ {0} ^ {z} z ^ {- \frac {5}{6}} (z - 1) ^ {- \frac {1}{2}} \mathrm{d} z + B \end{array}
$$

当 $z = 0$ 时，对应于 $w = 0$ ，则 $B = 0$ ，当 $z = 1$ 时对应于 $w = a$ ，则

$$
\begin{array}{c} a = A \int_ {0} ^ {1} x ^ {- \frac {5}{6}} (x - 1) ^ {- \frac {1}{2}} \mathrm{d} x \\ A = a / \int_ {0} ^ {1} x ^ {- \frac {5}{6}} (x - 1) ^ {- \frac {1}{2}} \mathrm{d} x = a / \int_ {0} ^ {1} x ^ {\frac {1}{6} - 1} (x - 1) ^ {\frac {1}{2} - 1} \mathrm{d} x \\ = a / \frac {\Gamma \left(\frac {1}{6}\right) \Gamma \left(\frac {1}{2}\right)}{\Gamma \left(\frac {2}{3}\right)} = \frac {a \Gamma \left(\frac {2}{3}\right)}{\Gamma \left(\frac {1}{6}\right) \Gamma \left(\frac {1}{2}\right)} = \frac {2 a \sqrt {\pi}}{\Gamma \left(\frac {1}{6}\right) \Gamma \left(\frac {1}{3}\right)}. \end{array}
$$

此处引用

$$
\begin{array}{l} B (a, b) = \int_ {0} ^ {1} x ^ {a - 1} (1 - x) ^ {b - 1} \mathrm{d} x \\ \Gamma (a) = \int_ {0} ^ {\infty} x ^ {a - 1} \mathrm{e} ^ {- x} \mathrm{d} x, \quad B (a, b) = \frac {\Gamma (a) \Gamma (b)}{\Gamma (a + b)} \\ \Gamma \left(\frac {1}{2}\right) = \sqrt {\pi}, \quad \Gamma (a) \Gamma (1 - a) = \frac {\pi}{\sin a \pi}. \end{array}
$$

## 第七章 傅里叶变换

## 一、内容提要

## § 7.1 傅氏积分定理、傅氏变换的概念

## 1. 傅氏级数的复指数形式

设 $f(t)$ 是以 $T$ 为周期的周期函数, 如果它在区间 $\left[-\frac{T}{2}, \frac{T}{2}\right]$ 上满足狄利克雷 (Dirichlet) 条件, 简称狄氏条件:

(1) $f(t)$ 在 $\left[-\frac{T}{2}, \frac{T}{2}\right]$ 上连续或者只有有限个第一类间断点；

(2) $f(t)$ 在 $\left[-\frac{T}{2}, \frac{T}{2}\right]$ 上只有有限个极值点.

由傅氏级数理论, $f(t)$ 在 $\left[-\frac{T}{2},\frac{T}{2}\right]$ 上可以展成傅氏级数,在 $f(t)$ 的连续点处

$$
f (t) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {+ \infty} \left(a _ {n} \cos n \omega t + b _ {n} \sin n \omega t\right)
$$

其中

$$
\omega = \frac {2 \pi}{T}, a _ {n} = \frac {2}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f (t) \cos n \omega t d t \quad (n = 0, 1, 2, \dots)
$$

$$
b _ {n} = \frac {2}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f (t) \sin n \omega t \mathrm{d} t \quad (n = 1, 2, \dots)
$$

若再令 $C_{n}=\frac{a_{n}-\mathrm{i}b_{n}}{2}\quad(n=0,\pm1,\pm2,\cdots)$ ，则

$$
C _ {n} = \frac {1}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f (t) \mathrm{e} ^ {- \mathrm{i} n \omega t} \mathrm{d} t \quad (n = 0, \pm 1, \pm 2, \dots)\tag{7.1}
$$

于是得到傅氏级数的复指数形式

$$
f (t) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} \mathrm{e} ^ {\mathrm{i} n \omega t}\tag{7.2}
$$

在 $f(t)$ 的间断点处以 $\frac{f(t + 0) + f(t - 0)}{2}$ 代替.

在频谱理论中，以 $T$ 为周期的非正弦函数 $f(t)$ 的第 $n$ 次谐波

$$
a _ {n} \cos \omega_ {n} t + b _ {n} \sin \omega_ {n} t = A _ {n} \sin (\omega_ {n} t + \varphi_ {n})
$$

其中 $\omega_{n} = n\omega = \frac{2n\pi}{T}$ , 振幅 $A_{n} = \sqrt{a_{n}^{2} + b_{n}^{2}}$ , $\varphi_{n}$ 为初相位.

在复指数形式中,第 n 次谐波为

$$
C _ {n} \mathrm{e} ^ {\mathrm{i} \omega_ {n} t} + C _ {- n} \mathrm{e} ^ {- \mathrm{i} \omega_ {n} t}
$$

其中 $C_n = \frac{a_n - \mathrm{i}b_n}{2}, C_{-n} = \frac{a_n + \mathrm{i}b_n}{2}$ . 并且 $|C_n| = |C_{-n}| = \frac{1}{2}\sqrt{a_n^2 + b_n^2}$ , 即

$$
A _ {n} = 2 \left| C _ {n} \right| (n = 0, 1, 2, \dots)
$$

它描述了各次谐波的振幅随频率变化的分布情况.

## 2. 傅氏积分定理

任何一个非周期函数 $f(t)$ 都可以看成是由某个周期函数 $f_{T}(t)$ 

$$
f _ {T} (t) = \left\{ \begin{array}{l l} f (t), & t \in \left[ - \frac {T}{2}, \frac {T}{2} \right] \\ f _ {T} (t + T), & t \overline {{\in}} \left[ - \frac {T}{2}, \frac {T}{2} \right] \end{array} \right.
$$

当 $T \to +\infty$ 时转化而来的，即

$$
f (t) = \lim _ {T \rightarrow + \infty} \frac {1}{T} \sum_ {n = - \infty} ^ {+ \infty} \left[ \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (\tau) e ^ {- i \omega_ {n} \tau} d \tau \right] e ^ {i \omega_ {n} t} \quad (\omega_ {n} = n \omega)
$$

若 $f(t)$ 在 $(-\infty, +\infty)^{-\frac{T}{2}}$ 上满足：

(1) $f(t)$ 在任一有限区间满足狄氏条件；

(2) $f(t)$ 在无限区间 $(-\infty, +\infty)$ 上绝对可积，则

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) e ^ {- i \omega \tau} d \tau \right] e ^ {i \omega t} d \omega\tag{7.3}
$$

这就是傅氏积分公式.

## 3. 傅氏变换

在(7.3)式中 令

$$
F (\omega) = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t\tag{7.4}
$$

称为 $f(t)$ 的傅里叶积分变换, 简称傅氏变换.

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {i \omega t} d \omega\tag{7.5}
$$

称为 $F(\omega)$ 的傅里叶积分逆变换, 简称为傅氏逆变换.

(7.4),(7.5)式是一对傅氏变换对,记为

$$
F (\omega) = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t
$$

$$
f (t) = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {i \omega t} d \omega
$$

若从傅氏级数的三角形式出发，傅氏积分公式也可写成

$$
f (t) = \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t d \omega + \int_ {0} ^ {+ \infty} b (\omega) \sin \omega t d \omega\tag{7.6}
$$

其中

$$
\dot {a} (\omega) = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} f (t) \cos \omega t d t
$$

$$
b (\omega) = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} f (t) \sin \omega t d t
$$

若 $f(t)$ 为奇函数，则有

$$
f (t) = \int_ {0} ^ {+ \infty} b (\omega) \sin \omega t d \omega\tag{7.7}
$$

其中

$$
b (\omega) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} f (t) \sin \omega t d t
$$

称为傅里叶正弦积分.

若 $f(t)$ 为偶函数，则有

$$
f (t) = \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t d \omega\tag{7.8}
$$

其中

$$
a (\omega) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} f (t) \cos \omega t d t
$$

称为傅里叶余弦积分.

4. 单位脉冲函数 $\delta(t)$ 及其傅氏变换

(1) 两个等价的定义.

定义 7.1 称一个函数为 $\delta$ 函数, 并记之为 $\delta(t)$ , 如果它满足

$$
\delta (t - t _ {0}) = \left\{ \begin{array}{l l} 0, & t \neq t _ {0} \\ \infty , & t = t _ {0} \end{array} \right.
$$

及

$$
\int_ {- \infty} ^ {+ \infty} \delta (t) \mathrm{d} t = 1\tag{7.9}
$$

定义7.2 称 $\delta(t - t_0)$ 为 $\delta$ 函数, 如果对于任意一个在区间 $(- \infty, +\infty)$ 上连续的函数 $f(t)$ , 恒有

$$
\int_ {- \infty} ^ {+ \infty} \delta (t - t _ {0}) f (t) d t = f (t _ {0})\tag{7.10}
$$

$\delta$ 函数作为广义函数也可定义导数.

定义7.3 设函数 $f(t)$ 是在区间 $(- \infty, + \infty)$ 上无限次可微的函数. 集合 $\{t \in (-\infty, + \infty) | f(t) \neq 0\}$ 及其聚点，称为 $f(t)$ 的支集，记为 $\operatorname{supp}(f)$ . 设 $S \subset (-\infty, + \infty)$ 是一个有限开集，用 $D_{\mathrm{S}}$ 表示所有支集包含在 $S$ 中的函数 $f(t)$ 的全体组成的集合.

定义7.4 对任意的连续可微函数 $f(t) \in D_{\mathrm{S}}$ ，定义 $\delta(t)$ 的导数为

$$
\int_ {- \infty} ^ {+ \infty} \delta^ {\prime} (t) f (t) d t = - \int_ {- \infty} ^ {+ \infty} \delta (t) f ^ {\prime} (t) d t\tag{7.11}
$$

显然有

$$
\int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (t) f (t) \mathrm{d} t = (- 1) ^ {n} \int_ {- \infty} ^ {+ \infty} \delta (t) f ^ {(n)} (t) \mathrm{d} t\tag{7.12}
$$

$$
\int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (t - t _ {0}) f (t) \mathrm{d} t = (- 1) ^ {n} \int_ {- \infty} ^ {+ \infty} \delta (t - t _ {0}) f ^ {(n)} (t) \mathrm{d} t = (- 1) ^ {n} f ^ {(n)} (t _ {0})\tag{7.13}
$$

(2) $\delta(t)$ 的性质.

i) 设 $a \neq 0, a \in \mathbb{R}$ 则

$$
\delta (a t) = \frac {1}{| a |} \delta (t)\tag{7.14}
$$

特别有 $\delta(-t)=\delta(t)$ ，即 $\delta(t)$ 是偶函数.

ii) $\delta^{(n)}(-t) = (-1)^{n}\delta^{(n)}(t)$ . 

(7.15) 

iii) 设函数 $g(t)$ 在 $(- \infty, + \infty)$ 上连续，则

$$
g (t) \delta (t - t _ {0}) = g (t _ {0}) \delta (t - t _ {0}), \quad t _ {0} \in (- \infty , + \infty)\tag{7.16}
$$

$$
\mathrm{iv}) \delta (t) = \frac {\mathrm{d} u (t)}{\mathrm{d} t}, \int_ {- \infty} ^ {t} \delta \tau \mathrm{d} \tau = u (t)\tag{7.17}
$$

其中 $u(t)$ 是单位阶跃函数

$$
u (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ 1, & t > 0 \end{array} \right.
$$

(3) $\delta(t)$ 的傅氏变换.

$$
\mathcal {F} [ \delta (t) ] = \int_ {- \infty} ^ {+ \infty} \delta (t) e ^ {- i \omega t} d t = 1\tag{7.18}
$$

$$
\mathcal {F} [ \delta (t - t _ {0}) ] = \mathrm{e} ^ {- \mathrm{i} \omega t _ {0}}\tag{7.19}
$$

$$
\mathcal {F} [ 1 ] = 2 \pi \delta (\omega)\tag{7.20}
$$

$$
\mathcal {F} \left[ e ^ {i \omega_ {0} t} \right] = 2 \pi \delta (\omega - \omega_ {0})\tag{7.21}
$$

$\delta(t)$ 的傅氏变换也称为广义傅氏变换. 利用广义傅氏变换, 还可求得一些不满足傅氏积分定理条件 $\left(\int_{-\infty}^{+\infty}|f(t)|\mathrm{d}t<+\infty\right)$ 的函数的傅氏变换, 如:

$$
\mathcal {F} [ \operatorname{sgn} t ] = \frac {2}{\mathrm{i} \omega}\tag{7.22}
$$

其中符号函数

$$
\operatorname{sgn} t = \left\{ \begin{array}{c c} - 1, & t <   0 \\ 1, & t > 0 \end{array} \right.
$$

$$
\mathcal {F} [ u (t) ] = \frac {1}{\mathrm{i} \omega} + \pi \delta (\omega)\tag{7.23}
$$

$$
\mathcal {F} [ \sin \omega_ {0} t ] = \pi \mathrm{i} [ \delta (\omega + \omega_ {0}) - \delta (\omega - \omega_ {0}) ]\tag{7.24}
$$

$$
\mathcal {F} [ \cos \omega_ {0} t ] = \pi [ \delta (\omega + \omega_ {0}) + \delta (\omega - \omega_ {0}) ]\tag{7.25}
$$

在频谱分析中, 傅氏变换 $F(\omega)$ 又称为 $f(t)$ 的频谱函数. 而模 $\left|F(\omega)\right|$ 称为 $f(t)$ 的振幅频谱, 它是 $\omega$ 的偶函数, 即

$$
\mid F (\omega) \mid = \mid F (- \omega) \mid
$$

$$
\varphi (\omega) = \arctan \frac {\int_ {- \infty} ^ {+ \infty} f (t) \sin \omega t \mathrm{d} t}{\int_ {- \infty} ^ {+ \infty} f (t) \cos \omega t \mathrm{d} t}
$$

为 $f(t)$ 的相角频谱. 它是 $\omega$ 的奇函数, 即 $\varphi(\omega) = -\varphi(-\omega)$ .

## § 7.2 傅氏变换的性质

1. 线性性质

设 $k_{1}, k_{2}$ 为常数

$$
\mathcal {F} \left[ k _ {1} f _ {1} (t) + k _ {2} f _ {2} (t) \right] = k _ {1} F _ {1} (\omega) + k _ {2} F _ {2} (\omega)\tag{7.26}
$$

$$
\mathcal {F} ^ {- 1} \left[ k _ {1} F _ {1} (\omega) + k _ {2} F _ {2} (\omega) \right] = k _ {1} f _ {1} (t) + k _ {2} f _ {2} (t)\tag{7.27}
$$

2. 对称性质

设 $F(\omega) = \mathcal{F}[f(t)]$ 

$$
\mathcal {F} [ F (t) ] = 2 \pi f (- \omega)\tag{7.28}
$$

$$
\mathcal {F} [ F (- t) ] = 2 \pi f (\omega)\tag{7.29}
$$

3. 位移性质

$$
\mathcal {F} [ f (t \pm t _ {0}) ] = \mathrm{e} ^ {\pm \mathrm{i} \omega t _ {0}} \mathcal {F} [ f (t) ]\tag{7.30}
$$

$$
\mathcal {F} ^ {- 1} [ F (\omega \pm \omega_ {0}) ] = \mathrm{e} ^ {\mp \mathrm{i} \omega t _ {0}} f (t)\tag{7.31}
$$

$$
\mathcal {F} [ f (t) \cos \omega_ {0} t ] = \frac {1}{2} [ F (\omega + \omega_ {0}) + F (\omega - \omega_ {0}) ]\tag{7.32}
$$

$$
\mathcal {F} [ f (t) \sin \omega_ {0} t ] = \frac {\mathrm{i}}{2} [ F (\omega + \omega_ {0}) - F (\omega - \omega_ {0}) ]\tag{7.33}
$$

4. 坐标缩放性质

$a \neq 0, a \in \mathbb{R}$ 

$$
\mathcal {F} [ f (a t) ] = \frac {1}{| a |} F \left(\frac {\omega}{a}\right)\tag{7.34}
$$

5. 乘积定理

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} f _ {1} (t) f _ {2} (t) \mathrm{d} t & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \overline {{F _ {1} (\omega)}} F _ {2} (\omega) \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {1} (\omega) \overline {{F _ {2} (\omega)}} \mathrm{d} \omega \end{array}\tag{7.35}
$$

6. 巴塞瓦 (Parseval) 定理 (能量积分)

$$
\int_ {- \infty} ^ {+ \infty} [ f (t) ] ^ {2} \mathrm{d} t = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} | F (\omega) | ^ {2} \mathrm{d} \omega\tag{7.36}
$$

## 7. 微分性质

$$
\mathcal {F} [ f ^ {(n)} (t) ] = (\mathrm{i} \omega) ^ {n} F (\omega)\tag{7.37}
$$

$$
\mathcal {F} ^ {- 1} \left[ F ^ {(n)} (\omega) \right] = (- i t) ^ {n} f (t)\tag{7.38}
$$

## 8. 积分性质

$$
\mathcal {F} \left[ \int_ {- \infty} ^ {t} f (\tau) \mathrm{d} \tau \right] = \frac {F (\omega)}{\mathrm{i} \omega} + \pi F (0) \delta (\omega)\tag{7.39}
$$

若当 $t \longrightarrow +\infty$ 时， $\int_{-\infty}^{t} f(t) \mathrm{d}t \to 0$ ，则有 $F(0) = 0$ ，(7.39)式变为

$$
\mathcal {F} \left[ \int_ {- \infty} ^ {t} f (\tau) \mathrm{d} \tau \right] = \frac {F (\omega)}{\mathrm{i} \omega}
$$

## § 7.3 卷积与相关

## 1. 卷积的概念

给定定义在 $(-\infty, +\infty)$ 上的函数 $f_{1}(t)$ 与 $f_{2}(t)$ ，称由含参变量 $t$ 的广义积分所确定的函数

$$
g (t) = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) d \tau\tag{7.40}
$$

为函数 $f_{1}(t)$ 与 $f_{2}(t)$ 的卷积，记为

$$
g (t) = f _ {1} (t) * f _ {2} (t)
$$

## 2. 卷积的性质

(1) 交换性质.

$$
f _ {1} (t) * f _ {2} (t) = f _ {2} (t) * f _ {1} (t)\tag{7.41}
$$

(2) 结合性质.

$$
[ f _ {1} (t) * f _ {2} (t) ] * f _ {3} (t) = f _ {1} (t) * [ f _ {2} (t) * f _ {3} (t) ]\tag{7.42}
$$

(3) 线性性质.

$$
\left[ k _ {1} f _ {1} (t) + k _ {2} f _ {2} (t) \right] * f _ {3} (t) = k _ {1} f _ {1} (t) * f _ {3} (t) + k _ {2} f _ {2} (t) * f _ {3} (t)\tag{7.43}
$$

(4) 平移不变性质. 设

$$
g (t) = f _ {1} (t) * f _ {2} (t) = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau
$$

则

$$
\begin{array}{r l} f _ {1} (t - \alpha) * f _ {2} (t - \beta) & = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau - \alpha) f _ {2} (t - \beta - \tau) \mathrm{d} \tau \\ & = g (t - \alpha - \beta) \end{array}\tag{7.44}
$$

(5) 坐标缩放性质.

$$
f _ {1} (a t) * f _ {2} (a t) = \frac {1}{| a |} g (a t) \quad (a \neq 0)\tag{7.45}
$$

(6) 卷积定理.

$$
\left\{ \begin{array}{l} \mathcal {F} [ f _ {1} (t) * f _ {2} (t) ] = F _ {1} (\omega) \cdot F _ {2} (\omega) \\ \mathcal {F} [ f _ {1} (t) \cdot f _ {2} (t) ] = \frac {1}{2 \pi} F _ {1} (\omega) * F _ {2} (\omega) \end{array} \right.\tag{7.46}
$$

(7) 微分性质.

$$
\frac {\mathrm{d}}{\mathrm{d} t} \left[ f _ {1} (t) * f _ {2} (t) \right] = f _ {1} (t) * \frac {\mathrm{d} f _ {2} (t)}{\mathrm{d} t} = \frac {\mathrm{d} f _ {1} (t)}{\mathrm{d} t} * f _ {2} (t)\tag{7.47}
$$

(8) 积分性质.

$$
\int_ {- \infty} ^ {t} [ f _ {1} (\tau) * f _ {2} (\tau) ] \mathrm{d} \tau = f _ {1} (t) * \int_ {- \infty} ^ {t} f _ {2} (\tau) \mathrm{d} \tau = f _ {2} (t) * \int_ {- \infty} ^ {t} f _ {1} (\tau) \mathrm{d} \tau\tag{7.48}
$$

这里

$$
\lim _ {t \rightarrow - \infty} f _ {i} (t) = f _ {i} (- \infty) = 0
$$

即

$$
\int_ {- \infty} ^ {t} \frac {\mathrm{d} f _ {i} (\tau)}{\mathrm{d} \tau} \mathrm{d} \tau = f _ {i} (t), i = 1, 2
$$

(9) 微分积分性质.

$$
\frac {\mathrm{d} f _ {1} (t)}{\mathrm{d} t} * \int_ {- \infty} ^ {t} f _ {2} (\tau) \mathrm{d} \tau = \int_ {- \infty} ^ {t} f _ {1} (\tau) \mathrm{d} \tau * \frac {\mathrm{d} f _ {2} (t)}{\mathrm{d} t} = f _ {1} (t) * f _ {2} (t)\tag{7.49}
$$

这里

$$
\int_ {- \infty} ^ {t} \frac {\mathrm{d} f _ {\mathrm{i}} (\tau) \mathrm{d} \tau}{\mathrm{d} \tau} = f _ {\mathrm{i}} (t), \quad i = 1, 2
$$

(10) 其他性质

$$
f (t) * \delta (t) = f (t),\tag{7.50}
$$

$$
f (t) * \delta^ {\prime} (t) = f ^ {\prime} (t) * \delta (t) = f ^ {\prime} (t)\tag{7.51}
$$

$$
f (t) * u (t) = \int_ {- \infty} ^ {t} f (\tau) d \tau\tag{7.52}
$$

## 3. 相关函数

## (1) 互相关函数

对于两个不同的函数 $f_{1}(t)$ 与 $f_{2}(t)$ ，则积分 $\int_{-\infty}^{+\infty} f_{1}(t) f_{2}(t + \tau) \mathrm{d}t$ 称为两个函数 $f_{1}(t)$ 和 $f_{2}(t)$ 的互相关函数，记作 $R_{12}(\tau)$ ，即

$$
R _ {1 2} (\tau) = \int_ {- \infty} ^ {+ \infty} f _ {1} (t) f _ {2} (t + \tau) \mathrm{d} t\tag{7.53}
$$

且有

$$
\begin{array}{c} R _ {1 2} (\tau) = R _ {2 1} (- \tau) \\ | R _ {1 2} (\tau) | ^ {2} \leqslant R _ {1 1} (0) R _ {2 2} (0) \end{array}
$$

$$
\begin{array}{r l} R _ {1 2} (\tau) & = \int_ {- \infty} ^ {+ \infty} f _ {1} (t) f _ {2} (t + \tau) \mathrm{d} t \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \overline {{{F _ {1} (\omega)}}} F _ {2} (\omega) \mathrm{e} ^ {\mathrm{i} \omega \tau} \mathrm{d} \omega \end{array}\tag{7.54}
$$

称 $S_{12}(\omega) = \overline{F_1(\omega)} F_2(\omega)$ 为互能量谱密度.且有

$$
\begin{array}{c} S _ {1 2} (\omega) = S _ {2 1} (\omega) \\ \mathcal {F} [ R _ {1 2} (\tau) ] = S _ {1 2} (\omega), \mathcal {F} ^ {- 1} [ S _ {1 2} (\omega) ] = R _ {1 2} (\tau) \end{array}\tag{7.55}
$$

(2) 自相关函数

$$
R (\tau) = \int_ {- \infty} ^ {+ \infty} f (t) f (t + \tau) d t\tag{7.56}
$$

称为 $f(t)$ 的自相关函数或简记为相关函数.

$$
S (\omega) = | F (\omega) | ^ {2}
$$

称为 $f(t)$ 的能量谱密度, 且有

$$
\mathcal {F} [ R (\tau) ] = S (\omega)\tag{7.57}
$$

## 二、典型例题剖析

例7.1 设函数 $f(t) = \left\{ \begin{array}{ll} - 1, & -\frac{T}{2} < t < 0 \\ 1, & 0 \leqslant t < \frac{T}{2} \end{array} \right.$ ，且 $f(t + \dot{T}) = f(t)$ . 试将 $f(t)$ 展成复数形式的傅氏级数.

分析 $f(t)$ 为周期是 $T$ 的周期函数, 无线电技术上称为方波. 如图7.1与工科数学分析中三角函数形式的傅氏级数展法类似, 只要求出复数形式的傅氏系数.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/b4358a445121e758cae4e530f9e930c47c0fbe16002d67d6b780a9c58a78820d.jpg)



图7.1


解 由(7.1)式

$$
C _ {n} = \frac {1}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f (t) \mathrm{e} ^ {- \mathrm{i} n \omega t} \mathrm{d} t = \frac {1}{T} \left[ \int_ {- \frac {T}{2}} ^ {0} (- \mathrm{e} ^ {- \mathrm{i} n \omega t}) \mathrm{d} t + \int_ {0} ^ {\frac {T}{2}} \mathrm{e} ^ {- \mathrm{i} n \omega t} \mathrm{d} t \right]
$$

$$
= \frac {1}{T} \left[ \right. \frac {\mathrm{e} ^ {- \mathrm{i} n \omega t} \left| \right. _ {- \frac {T}{2}} ^ {0} - \frac {\mathrm{e} ^ {- \mathrm{i} n \omega t} \left| _ {0} ^ {\frac {T}{2}} \right.}{\mathrm{i} n \omega} \left. \right]}{2 \pi} = \frac {\omega}{2 \pi} \frac {2 - \mathrm{e} ^ {\mathrm{i} n \pi} - \mathrm{e} ^ {- \mathrm{i} n \pi}}{\mathrm{i} n \omega} = \frac {1 - \cos n \pi}{n \pi} \mathrm{e} ^ {- \mathrm{i} \frac {\pi}{2}}
$$

所以， $f(t)$ 展成傅氏级数的复数形式为

$$
f (t) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} \mathrm{e} ^ {\mathrm{i} n \omega t} = \sum_ {n = - \infty} ^ {+ \infty} \frac {1 - \cos n \pi}{n \pi} \mathrm{e} ^ {\mathrm{i} \left(n \omega t - \frac {\pi}{2}\right)}
$$

例7.2 求函数 $f(t) = \begin{cases} \cos t & |t| < \frac{\pi}{2} \\ 0 & |t| > \frac{\pi}{2} \end{cases}$ 的傅氏变换.并证明广义积分 $\int_{0}^{+\infty}\frac{\cos\frac{\omega\pi}{2}\cos\omega t}{1-\omega^2}\mathrm{d}\omega=\frac{\pi}{2}\cos t,\quad|t|<\frac{\pi}{2}$ 

分析 显然 $f(t)$ 满足傅氏积分定理中的条件. 利用(7.4)式可求出 $f(t)$ 的傅氏变换 $F(\omega)$ . 再根据(7.5)式求 $f(t)$ 的积分表达式时, 能够得到某些含参变量广义积分的值, 这是积分变换的一个重要应用. 也是含参变量广义积分的一种巧妙地解法.

首先求 $f(t)$ 的傅氏变换 $F(\omega)$ .

$$
\begin{array}{r l} {\text {解}} & {\mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos t (\cos \omega t - \mathrm{i} \sin \omega t) \mathrm{d} t} \\ & {\qquad = \int_ {- \frac {\pi}{2}} ^ {\frac {\pi}{2}} \cos t \cos \omega t \mathrm{d} t = 2 \int_ {0} ^ {\frac {\pi}{2}} \cos t \cos \omega t \mathrm{d} t} \\ & {\qquad = \int_ {0} ^ {\frac {\pi}{2}} [ \cos (1 + \omega) t + \cos (1 - \omega) t ] \mathrm{d} t} \\ & {\qquad = \frac {\sin (1 + \omega) t \Big | _ {0} ^ {\frac {\pi}{2}}}{1 + \omega} + \frac {\sin (1 - \omega) t \Big | _ {0} ^ {\frac {\pi}{2}}}{{1 - \omega}}} \\ & {\qquad = \frac {\sin (1 + \omega) \frac {\pi}{2}}{1 + \omega} + \frac {\sin (1 - \omega) \frac {\pi}{2}}{1 - \omega} = \frac {\cos \frac {\omega \pi}{2}}{1 + \omega} + \frac {\cos \frac {\omega \pi}{2}}{1 - \omega}} \\ & {\qquad = \frac {2 \cos \frac {\omega \pi}{2}}{1 - \omega^ {2}} = F (\omega)} \end{array}
$$

再求 $F(\omega)$ 的傅氏逆变换.

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {2 \cos \frac {\omega \pi}{2}}{1 - \omega^ {2}} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega
$$

$$
= \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {\cos \frac {\omega \pi}{2}}{1 - \omega^ {2}} (\cos \omega t + \mathrm{i} \sin \omega t) \mathrm{d} \omega = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\cos \frac {\omega \pi}{2} \cos \omega t}{1 - \omega^ {2}} \mathrm{d} w
$$

由此便得到

$$
\int_ {0} ^ {+ \infty} \frac {\frac {\cos \omega \pi}{2} \cos \omega t}{1 - \omega^ {2}} \mathrm{d} \omega = \left\{ \begin{array}{c c} \frac {\pi}{2} \cos t, & | t | <   \frac {\pi}{2} \\ 0, & | t | > \frac {\pi}{2} \end{array} \right.
$$

例7.3 求函数 $f(t) = \sin^3 t$ 的傅氏变换.

分析 $f(t) = \sin^3 t$ 不满足傅氏积分定理的条件，因为 $\int_{-\infty}^{+\infty}|\sin^3 t|\mathrm{d}t$ 不收敛.因此先利用三倍角公式得

$$
\sin^ {3} t = \frac {3 \sin t - \sin 3 t}{4}
$$

再利用 $\delta$ -函数 $\delta (t)$ 求 $f(t)$ 的广义傅氏变换.

解

$$
\begin{array}{r l} \mathcal {F} [ f (t) ] & = \int_ {- \infty} ^ {+ \infty} \sin^ {3} t e ^ {- i \omega t} d t = \frac {1}{4} \int_ {- \infty} ^ {+ \infty} [ 3 \sin t - \sin 3 t ] e ^ {- i \omega t} d t \\ & = \frac {3}{4} \int_ {- \infty} ^ {+ \infty} \sin t e ^ {- i \omega t} d t - \frac {1}{4} \int_ {- \infty} ^ {+ \infty} \sin 3 t e ^ {- i \omega t} d t \\ & = \frac {3}{4} \int_ {- \infty} ^ {+ \infty} \frac {e ^ {i t} - e ^ {- i t}}{2 i} e ^ {- i \omega t} d t - \frac {1}{4} \int_ {- \infty} ^ {+ \infty} \frac {e ^ {i 3 t} - e ^ {- i 3 t}}{2 i} e ^ {- i \omega t} d t \\ & = \frac {3}{8 i} 2 \pi [ \delta (\omega - 1) - \delta (\omega + 1) ] - \frac {1}{8 i} 2 \pi [ \delta (\omega - 3) - \delta (\omega + 3) ] \\ & = \frac {\pi i}{4} [ \delta (\omega - 3) - 3 \delta (\omega - 1) + 3 \delta (\omega + 1) - \delta (\omega + 3) ] \end{array}
$$

例7.4 求函数 $f(t) = \frac{\cos^2 t - \sin^2 t}{1 + t^2}$ 的傅氏变换.

分析 本题若直接由傅氏变换定义来作, 计算积分很麻烦, 可利用倍角公式 $\cos^2 t - \sin^2 t = \cos 2t$ . 然后利用傅氏变换的位移性质和留数理论来求.

解 令 $g(t) = \frac{1}{1 + t^2}$ , 则

$$
\begin{array}{r l} G (\omega) & = \mathcal {F} [ g (t) ] = \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {- \mathrm{i} \omega t}}{1 + t ^ {2}} \mathrm{d} t \\ & = 2 \pi \mathrm{iRes} \left[ \frac {\mathrm{e} ^ {- \mathrm{i} \omega z}}{1 + z ^ {2}}, \mathrm{i} \right] = 2 \pi \mathrm{i} \left. \frac {\mathrm{e} ^ {- \mathrm{i} \omega z}}{2 z} \right| _ {\mathrm{i}} = \pi \mathrm{e} ^ {\omega} \end{array}
$$

所以

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \mathcal {F} [ g (t) \cos 2 t ] \\ & = \frac {1}{2} [ G (\omega + 2) + G (\omega - 2) ] = \frac {\pi}{2} (\mathrm{e} ^ {\omega + 2} + \mathrm{e} ^ {\omega - 2}) \end{array}
$$

例7.5 求积分 $\int_{-2\pi}^{2\pi}(1 + t)\delta (\cos t)\mathrm{d}t.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/ebaa297296948a0f0741606300d1a02b9aca28b75f6c1237c1bcf71a4e4debfc.jpg)



图7.2


分析 这是含单位脉冲函数的广义积分. 我们先在 $[-2\pi, 2\pi]$ 上画出 $\cos t$ 的图形. 对照 $\cos t$ 的图形得到 $\delta(\cos t)$ 的图形. 由此得出在区间 $[-2\pi, 2\pi]$ 上,

$$
\delta (\cos t) = \delta \left(t + \frac {3 \pi}{2}\right) + \delta \left(t + \frac {\pi}{2}\right) + \delta \left(t - \frac {\pi}{2}\right) + \delta \left(t - \frac {3 \pi}{2}\right)
$$

然后再利用 $\delta(t)$ 的性质来计算.

$$
\begin{array}{r l} \text {解} & \int_ {- 2 \pi} ^ {2 \pi} (1 + t) \delta (\cos t) \mathrm{d} t \\ & = \int_ {- 2 \pi} ^ {2 \pi} (1 + t) \left[ \delta \left(t + \frac {3 \pi}{2}\right) + \delta \left(t + \frac {\pi}{2}\right) + \delta \left(t - \frac {\pi}{2}\right) + \delta \left(t - \frac {3 \pi}{2}\right) \right] \mathrm{d} t \\ & = \int_ {- \infty} ^ {+ \infty} (1 + t) \delta \left(t + \frac {3 \pi}{2}\right) \mathrm{d} t + \int_ {- \infty} ^ {+ \infty} (1 + t) \delta \left(t + \frac {\pi}{2}\right) \mathrm{d} t \\ & + \int_ {- \infty} ^ {+ \infty} (1 + t) \delta \left(t - \frac {\pi}{2}\right) \mathrm{d} t + \int_ {- \infty} ^ {+ \infty} (1 + t) \delta \left(t - \frac {3 \pi}{2}\right) \mathrm{d} t \\ & = \left(1 - \frac {3 \pi}{2}\right) + \left(1 - \frac {\pi}{2}\right) + \left(1 + \frac {\pi}{2}\right) + \left(1 + \frac {3 \pi}{2}\right) = 4 \end{array}
$$

例 7.6 设 $\mathcal{F}[f(t)]=F(\omega),a\neq0$ , 证明:

(1) $\mathcal{F}[f(at - t_0)] = \frac{1}{|a|} F\left(\frac{\omega}{a}\right)\mathrm{e}^{-\mathrm{i}\frac{\omega}{a} t_0};$ 

$$
\mathscr {F} [ f (t _ {0} - a t) ] = \frac {1}{| a |} F \left(\frac {- \omega}{a}\right) \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{a} t _ {0}}.
$$

分析 本题可以考虑直接应用傅氏变换的定义来证明；也可以利用傅氏变换的位移性质和坐标缩放性质来证明.

证明（1）我们用傅氏变换的定义来证明

$$
\mathcal {F} [ f (a t - t _ {0}) ] = \int_ {- \infty} ^ {+ \infty} f (a t - t _ {0}) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t
$$

令 $at - t_0 = x$ ，于是

$$
\begin{array}{r l} \mathcal {F} [ f (a t - t _ {0}) ] & = \int_ {- \infty} ^ {+ \infty} f (x) \mathrm{e} ^ {- \mathrm{i} \omega \left(\frac {x + t _ {0}}{a}\right)} \frac {1}{| a |} \mathrm{d} x \\ & = \frac {1}{| a |} \mathrm{e} ^ {- \mathrm{i} \frac {\omega t _ {0}}{a}} \int_ {- \infty} ^ {+ \infty} f (x) \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{a} x} \mathrm{d} x \\ & = \frac {1}{| a |} F \left(\frac {\omega}{a}\right) \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{a} t _ {0}} \end{array}
$$

用同样的方法可证(2)，下面我们用傅氏变换的性质来证明(2).

(2) 设 $g(t) = f(-at)$ , 利用位移性质得

$$
\mathcal {F} [ f (t _ {0} - a t) ] = \mathcal {F} \left[ g \left(t - \frac {t _ {0}}{a}\right) \right] = G (\omega) \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{a} t _ {0}}
$$

这里 $G(\omega) = \mathcal{F}[g(t)]$ .再利用坐标缩放性质

$$
G (\omega) = \mathcal {F} [ g (t) ] = \mathcal {F} [ f (- a t) ] = \frac {1}{| a |} F \left(- \frac {\omega}{a}\right)
$$

从而得出

$$
\mathcal {F} [ f (t _ {0} - a t) ] = G (\omega) \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{a} t _ {0}} = \frac {1}{| a |} F \left(- \frac {\omega}{a}\right) \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{a} t _ {0}}
$$

注 上题两个结论也表示傅氏变换的性质, 是坐标缩放(相似)性质和位移性质的综合. 前者也称尺度变换或时间展缩性及频率展缩性, 反映出当时间扩展时, 频率尺度缩小, 但是频率里的垂直幅度却增大, 以使曲线下的面积保持不变. 反之, 当频率尺度扩展时导致时间尺度压缩. 后者表示当函数(信号)在时间上延迟了 $t_0$ , 其傅氏变换(频谱)要乘以因子 $\mathrm{e}^{\mathrm{i}\omega t_0}$ .

例7.7 求单位斜坡函数 $r(t) = \begin{cases} t, & t > 0 \\ 0, & t < 0 \end{cases}$ 的傅氏变换.

分析 函数 $r(t)$ 不满足傅氏积分定理的条件. 考虑 $r(t) = tu(t)$ . 因此可以利用单位阶跃函数 $u(t)$ 的傅氏变换及傅氏变换的微分性质得出结果.

解 因为 $\mathcal{F}[u(t)] = \frac{1}{\mathrm{i}\omega} + \pi \delta (\omega)$ 由微分性质(7.38)式

$$
\begin{array}{r l} \mathcal {F} [ r (t) ] & = \mathcal {F} [ t u (t) ] = \mathrm{i} \frac {\mathrm{d}}{\mathrm{d} \omega} \left[ \frac {1}{\mathrm{i} \omega} + \pi \delta (\omega) \right] \\ & = - \frac {1}{\omega^ {2}} + \mathrm{i} \pi \delta^ {\prime} (\omega) \end{array}
$$

例7.8 解积分方程

$$
\int_ {- \infty} ^ {+ \infty} \frac {y (\tau)}{(t - \tau) ^ {2} + a ^ {2}} \mathrm{d} \tau = \frac {1}{t ^ {2} + b ^ {2}}, \quad 0 <   a <   b
$$

分析 方程中积分是未知函数 $y(t)$ 与函数 $\frac{1}{t^2 + a^2}$ 的卷积，即 $y(t) * \frac{1}{t^2 + a^2}$ . 对方程两边做傅氏变换，应用卷积定理，得到关于解 $y(t)$ 的像函数 $Y(\omega)$ 的代数方程，解出 $Y(\omega)$ 之后再取傅氏逆变换得到真解 $y(t)$ .

解 对方程两边取傅氏变换得

$$
Y (\omega) \cdot \mathcal {F} \left[ \frac {1}{t ^ {2} + a ^ {2}} \right] = \mathcal {F} \left[ \frac {1}{t ^ {2} + b ^ {2}} \right]
$$

即

$$
Y (\omega) = \mathcal {F} \left[ \frac {1}{t ^ {2} + b ^ {2}} \right] / \mathcal {F} \left[ \frac {1}{t ^ {2} + a ^ {2}} \right]
$$

其中

$$
\mathcal {F} \left[ \frac {1}{t ^ {2} + a ^ {2}} \right] = \int_ {- \infty} ^ {+ \infty} \frac {1}{t ^ {2} + a ^ {2}} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t
$$

利用留数定理来求右边的积分.

当 $\omega > 0$ 时，

$$
\begin{array}{l} \int_ {- \infty} ^ {+ \infty} \frac {1}{t ^ {2} + a ^ {2}} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \xlongequal {x = - t} \int_ {- \infty} ^ {+ \infty} \frac {1}{x ^ {2} + a ^ {2}} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} x \\ = 2 \pi \mathrm{iRes} \left[ \frac {1}{z ^ {2} + a ^ {2}} \mathrm{e} ^ {\mathrm{i} \omega z}, a \mathrm{i} \right] = \frac {\pi}{a} \mathrm{e} ^ {- a \omega} \end{array}
$$

当 $\omega < 0$ 时，

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {1}{t ^ {2} + a ^ {2}} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t & = \int_ {- \infty} ^ {+ \infty} \frac {1}{t ^ {2} + a ^ {2}} \mathrm{e} ^ {\mathrm{i} (- \omega) t} \mathrm{d} t \\ & = 2 \pi \mathrm{iRes} \left[ \frac {1}{z ^ {2} + a ^ {2}} \mathrm{e} ^ {\mathrm{i} (- \omega) z}, a \mathrm{i} \right] = \frac {\pi}{a} \mathrm{e} ^ {a \omega} \end{array}
$$

综合上述得，

$$
\mathcal {F} \left[ \frac {1}{t ^ {2} + a ^ {2}} \right] = \frac {\pi}{a} \mathrm{e} ^ {- a | \omega |}
$$

同理

$$
\mathcal {F} \left[ \frac {1}{t ^ {2} + b ^ {2}} \right] = \frac {\pi}{b} \mathrm{e} ^ {- b | \omega |}
$$

所以

$$
Y (\omega) = \frac {\frac {\pi}{b} \mathrm{e} ^ {- b | \omega |}}{\frac {\pi}{a} \mathrm{e} ^ {- a | \omega |}} = \frac {a}{b} \mathrm{e} ^ {- (b - a) | \omega |}
$$

再取傅氏逆变换得方程的解为

$$
\begin{array}{l} y (t) = \mathcal {F} ^ {- 1} [ Y (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {a}{b} e ^ {- (b - a) | \omega |} e ^ {i \omega t} d \omega \\ = \frac {a}{2 \pi b} \left[ \int_ {- \infty} ^ {0} e ^ {[ (b - a) + i t ] \omega} d \omega + \int_ {0} ^ {+ \infty} e ^ {[ - (b - a) + i t ] \omega} d \omega \right] \\ = \frac {a}{2 \pi b} \left[ \frac {e ^ {[ (b - a) + i t ] \omega} \Big | _ {- \infty} ^ {0}}{(b - a) + i t} + \frac {e ^ {[ - (b - a) + i t ] \omega} \Big | _ {0} ^ {+ \infty}}{- (b - a) + i t} \right] \end{array}
$$

$$
\begin{array}{l} = \frac {a}{2 \pi b} \left[ \frac {1}{(b - a) + \mathrm{i} t} - \frac {1}{- (b - a) + \mathrm{i} t} \right] \\ = \frac {a}{2 \pi b} \frac {- (b - a) + \mathrm{i} t - (b - a) - \mathrm{i} t}{(\mathrm{i} t) ^ {2} - (b - a) ^ {2}} \\ = \frac {a}{\pi b} \cdot \frac {b - a}{t ^ {2} + (b - a) ^ {2}} = \frac {a (b - a)}{\pi b [ t ^ {2} + (b - a) ^ {2} ]} \end{array}
$$

例 7.9 一根无限长棒的初始温度 $f(x)$ 为已知, 求其温度 $u(x, t)$ , 即解定解问题

$$
\left\{ \begin{array}{l} \frac {\partial u}{\partial t} = a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}} (- \infty <   x <   + \infty , t > 0) \\ u (x, 0) = f (x) \end{array} \right.
$$

分析 这是一个偏微分方程的问题. 首先设 $t$ 为参数, 然后对方程两端做关于 $x$ 的傅氏变换. 将方程左边交换积分微分次序, 方程右边利用傅氏变换的性质将原方程化为关于解的像函数的常微分方程. 再利用初始条件的傅氏变换, 得到常微分方程满足初始条件的定解问题. 求出解函数的傅氏变换像, 再利用傅氏逆变换求出真解.

解 设 $U(\omega, t) = \mathcal{F}[u(x, t)] = \int_{-\infty}^{+\infty} u(x, t) e^{-i\omega x} \mathrm{d}x$ ，将方程两边取傅氏变换，

$$
\int_ {- \infty} ^ {+ \infty} \frac {\partial u}{\partial t} \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x = \int_ {- \infty} ^ {+ \infty} a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}} \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x
$$

将方程左边交换积分,微分次序

$$
\frac {\partial}{\partial t} \int_ {- \infty} ^ {+ \infty} u (x, t) e ^ {- i \omega x} d x = a ^ {2} \int_ {- \infty} ^ {+ \infty} \frac {\partial^ {2} u}{\partial x ^ {2}} e ^ {- i \omega x} d x
$$

将方程右边利用傅氏变换的微分性质得

$$
\frac {\mathrm{d} v (\omega , t)}{\mathrm{d} t} = a ^ {2} (\mathrm{i} \omega) ^ {2} v (\omega , t)
$$

再将初始条件 $u(x,0) = f(x)$ 两边取傅氏变换得

$$
v (\omega , 0) = F (\omega)
$$

原方程化为关于 $v(\omega ,t)$ 的常微分方程定解问题

$$
\left\{ \begin{array}{l} \frac {\mathrm{d} v}{\mathrm{d} t} + a ^ {2} \omega^ {2} v = 0 \\ v | _ {t = 0} = F (\omega) \end{array} \right.
$$

解之得

$$
\begin{array}{r l} v (\omega , t) & = F (\omega) \mathrm{e} ^ {- a ^ {2} \omega^ {2} t} \\ u (x, t) & = \mathcal {F} ^ {- 1} [ v (\omega , t) ] = \mathcal {F} ^ {- 1} [ F (\omega) \cdot \mathrm{e} ^ {- a ^ {2} \omega^ {2} t} ] \\ & = f (\omega) * \mathcal {F} ^ {- 1} [ \mathrm{e} ^ {- a ^ {2} \omega^ {2} t} ] = \frac {1}{2 a \sqrt {\pi t}} f (x) * \mathrm{e} ^ {- x ^ {2} / 4 a ^ {2} t} \end{array}
$$

$$
= \frac {1}{2 a \sqrt {\pi t}} \int_ {- \infty} ^ {+ \infty} f (\tau) \mathrm{e} ^ {- (x - \tau) ^ {2} / 4 a ^ {2} t} \mathrm{d} \tau
$$

其中

$$
\begin{array}{r l} \mathcal {F} ^ {- 1} [ \mathrm{e} ^ {- a ^ {2} t \omega^ {2}} ] & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a ^ {2} t \omega^ {2}} \mathrm{e} ^ {\mathrm{i} \omega x} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \mathrm{e} ^ {- \frac {a ^ {2} t x ^ {2}}{4 a ^ {4} t ^ {2}}} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a ^ {2} t \left[ \omega^ {2} - \frac {\mathrm{i} x \omega}{a ^ {2} t} + \left(\frac {\mathrm{i} x}{2 a ^ {2} t}\right) ^ {2} \right]} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \mathrm{e} ^ {- \frac {x ^ {2}}{4 a ^ {2} t}} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a ^ {2} t \left(\omega - \frac {\mathrm{i} x}{2 a ^ {2} t}\right) ^ {2}} \mathrm{d} \omega \\ & = \frac {1}{2 a \sqrt {\pi t}} \mathrm{e} ^ {- \frac {x ^ {2}}{4 a ^ {2} t}} \end{array}
$$

(见教科书第197页,例7.2.3的解法).

## 三、测试题

1. 单项选择题.

(1) 设 $f(t)=\mathrm{e}^{-\beta|t|}(\beta>0)$ ，则 $\mathcal{F}[f(t)]=(\quad)$ .
A. $\frac{2\omega}{\beta^{2}+\omega^{2}}$ ; B. $\frac{2\beta}{\beta^{2}+\omega^{2}}$ ; C. $\frac{2\omega}{\beta^{2}-\omega^{2}}$ ; D. $\frac{2\beta}{\beta^{2}-\omega^{2}}$ 

(2) 设 $F(\omega)=2\pi\delta(\omega-\omega_{0})$ 则 $\mathcal{F}^{-1}[F(\omega)]=()$ .
A. 1; B. $\delta(t-t_{0})$ ; C. $e^{i\omega_{0}t}$ ; D. $e^{-i\omega_{0}t}$ .

(3) 设 $\mathcal{F}[f(t)]=F(\omega)$ ，则 $\mathcal{F}[f(t)\sin\omega_{0}t]=(\quad)$ .
A. $\frac{\mathrm{i}}{2}[F(\omega+\omega_{0})-F(\omega-\omega_{0})];$ B. $\frac{\mathrm{i}}{2}[F(\omega+\omega_{0})+F(\omega-\omega_{0})];$ C. $\frac{1}{2}[F(\omega+\omega_{0})-F(\omega-\omega_{0})];$ D. $\frac{1}{2}[F(\omega+\omega_{0})+F(\omega-\omega_{0})].$ 

(4) $\mathcal{F}[f(t)] = F(\omega)$ , 则 $\mathcal{F}[(t - 1)f(t)] = (\quad)$ .  
A. $F'(\omega) - F(\omega)$ ; B. $-F'(\omega) - F(\omega)$ ;  
C. $\mathrm{i}F'(\omega) - F(\omega)$ ; D. $-\mathrm{i}F'(\omega) - F(\omega)$ .

(5) 设 $\mathcal{F}[f(t)]=F(\omega)$ ，则 $\mathcal{F}[f(1-t)]=()$ .
A. $F(\omega)\mathrm{e}^{-\mathrm{i}\omega};$ B. $F(-\omega)\mathrm{e}^{-\mathrm{i}\omega};$ C. $F(\omega)\mathrm{e}^{\mathrm{i}\omega};$ D. $F(-\omega)\mathrm{e}^{\mathrm{i}\omega}.$ 

(6) 设 $f(t)=te^{\mathrm{i}\omega_{0}t}$ ，则 $\mathcal{F}[f(t)]=(\quad)$ .
A. $2\pi\delta'(\omega-\omega_{0})$ ; B. $2\pi\delta'(\omega+\omega_{0})$ ;
C. $2\pi\mathrm{i}\delta'(\omega+\omega_{0})$ ; D. $2\pi\mathrm{i}\delta'(\omega-\omega_{0})$ .

(7) 积分 $\int_{-\infty}^{+\infty}2(t^{3}+4)\delta(1-t)\mathrm{d}t$ 的值为().

A. $2(t^{3} + 4)$ ; B. 8; C. -10; D. 10. 

(8) 积分 $\int_{-\infty}^{+\infty}\delta(t^{2}-4)\mathrm{d}t$ 的值为(). A. 0; B. 1; C. 2; D. 4.

(9) 已知 $\mathcal{F}[f(t)]=F(\omega)$ ，则函数 $tf(2t)$ 的傅氏变换为（）.
A. $\frac{\mathrm{d}}{\mathrm{d}\omega}\left[\frac{\mathrm{i}}{2}F\left(\frac{\omega}{2}\right)\right]$ ; B. $\frac{\mathrm{d}}{\mathrm{d}\omega}\left[\frac{\mathrm{i}}{2}F(2\omega)\right]$ ;
C. $\int_{-\infty}^{\omega} F\left(\frac{u}{2}\right)\mathrm{d}u;$ D. $\int_{-\infty}^{\omega}\frac{F(u)}{2u}\mathrm{d}u.$ 

(10) 积分 $\int_{-1}^{1}\delta(t^{2}-4)\mathrm{d}t$ 的值为(). A. 0; B. 1; C. 2; D. 4.

(11) 设 $\mathcal{F}[f(t)] = F(\omega)$ ，则下列公式中，不正确的是（）.
A. $\mathcal{F}[f(t)*f(t)]=[F(\omega)]^{2};\quad B.\mathcal{F}\left[f(t)\right]^{2}=\frac{1}{2\pi}F(\omega)*F(\omega);$ C. $\mathcal{F}[f(t)\mathrm{e}^{\pm\mathrm{i}\omega_{0}t}]=F(\omega\pm\omega_{0});\quad D.\int_{-\infty}^{+\infty}[f(t)]^{2}\mathrm{d}t=\frac{1}{2\pi}\int_{-\infty}^{+\infty}|F(\omega)|^{2}\mathrm{d}\omega.$ 

(12) 函数 $f(t) = \mathrm{e}^{i2t}\delta'(t)$ 的傅氏变换 $F(\omega)$ 为( ). A. -2; B. $\mathrm{i}(\omega - 2)$ ; C. $\mathrm{i}(\omega + 2)$ ; D. $2 + i\omega$ .

## 2. 填空题.

(1) $F(\omega)=2\cos3\omega$ 的傅氏逆变换 $f(t)=$ ____.

(2) 已知 $\mathcal{F}[f(t)] = F(\omega)$ , 设 $g_1(t) = f(t) * f'(t), g_2(t) = f(t) * f(t + t_0)$ . 则 $G_1(\omega) = \mathcal{F}[g_1(t)] = \underline{\quad}, G_2(\omega) = \mathcal{F}[g_2(t)] = \underline{\quad}$ .

(3) 设 $a > 0$ , 积分 $\int_{-\infty}^{+\infty} \delta(at - t_0)f(t) \mathrm{d}t =$ ____.

(4) 已知 $\mathcal{F}[\cos \omega_0 t \cdot f(t)] = \frac{\sqrt{\pi}}{2} (\mathrm{e}^{\frac{-(\omega + \omega_0)^2}{4}} + \mathrm{e}^{\frac{-(\omega - \omega_0)^2}{4}})$ , 则 $F(\omega) = \mathcal{F}[f(t)] = \underline{\hspace{2cm}}$ . $G(\omega) = \mathcal{F}[\sin \omega_0 t \cdot f(t)] = \underline{\hspace{2cm}}$ .

(5) 积分 $\int_{-4}^{2}\mathrm{e}^{t}\delta(t+3)\mathrm{d}t=$ ____.

(6) $\int_{-\infty}^{t} 4\sin \tau \cdot \delta\left(\tau - \frac{\pi}{6}\right)\mathrm{d}\tau =$ ____, $\int_{-\infty}^{+\infty} 4\sin t \cdot \delta\left(t - \frac{\pi}{6}\right)\mathrm{d}t =$ ____. 

(7) $\int_{-\infty}^{+\infty}\cos\omega t\mathrm{d}t = \underline{\hspace{2cm}}$ , $\int_{-\infty}^{+\infty}\mathrm{e}^{\mathrm{i}\omega t}\mathrm{d}\omega = \underline{\hspace{2cm}}$ . 

(8) 已知 $f(t) = \cos \omega_0 t + i \frac{1}{\pi t} * \cos \omega_0 t (\omega_0 > 0)$ 则 $F(\omega) = \mathcal{F}[f(t)] =$ ____.

3. 求函数 $f(t) = t\mathrm{e}^{-t^2}$ 的傅氏变换，并推证 $\int_{0}^{+\infty}\omega e^{-\frac{\omega^{2}}{4}}\sin\omega t\mathrm{d}\omega=2\sqrt{\pi}te^{-t^{2}}$ 

4. 求下列函数的傅氏变换.
(1) $f(t)=\frac{1}{\pi t}$ ; (2) $f(t)=-\frac{1}{\pi t^{2}}$ .

5. 已知 $F(\omega) = \mathcal{F}[f(t)]$ ，求下列函数的傅氏变换.
(1) $\int_{-\infty}^{t}\tau f(\tau)\mathrm{d}\tau;$ (2) $(t+2)f(t);$ (3) $f(t)*\frac{1}{\pi t};$ (4) $f(3t-2)\mathrm{e}^{-\mathrm{i}t}.$ 

6. 利用乘积定理, 计算积分 $\int_{-\infty}^{+\infty}\frac{1}{(x^{2}+1)(x^{2}+4)}dx$ .

7. 设 $f_{1}(t)=\left\{\begin{aligned}&\frac{1}{2}t,&0<t<2\\ &0,&t>2,t<0\end{aligned}\right.$ $f_{2}(t)=\left\{\begin{aligned}&1,&-1<t<1\\ &0,&t<-1,t>1\end{aligned}\right.$ 求 $f_{1}(t)*f_{2}(t)$ 

8. 求解方程

$$
y (t) = f (t) - \int_ {- \infty} ^ {+ \infty} y (\tau) g (t - \tau) \mathrm{d} \tau
$$

其中 $f(t)$ , $g(t)$ 为已知函数.

9. 两端无界弦振动已知初始位移为 $u = f(x)$ , 初始速度为 0, 试求弦在任一时刻 $t$ 的纵向位移 $u(x, t)$ 即解定解问题

$$
\left\{ \begin{array}{l l} \frac {\partial^ {2} u}{\partial t ^ {2}} = a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}}, & (- \infty <   x <   + \infty , t > 0) \\ u (x, 0) = f (x), & (- \infty <   x <   + \infty) \\ \left. \frac {\partial u}{\partial t} \right| _ {t = 0} = 0, & (- \infty <   x <   + \infty) \end{array} \right.
$$

## 四、测试题解答

1. 单项选择题.

(1) B. $F(\omega) = \mathcal{F}[f(t)] = \int_{-\infty}^{+\infty} f(t) e^{-i\omega t} dt$ $= \int_{-\infty}^{+\infty} e^{-\beta |t|} e^{-i\omega t} dt = \int_{-\infty}^{0} e^{(\beta - i\omega)t} dt + \int_{0}^{+\infty} e^{-(\beta + i\omega)t} dt$ $= \frac{1}{\beta - i\omega} + \frac{1}{\beta + i\omega} = \frac{2\beta}{\beta^2 + \omega^2}$ 

(2) C. $\mathcal{F}^{-1}[F(\omega)] = \frac{1}{2\pi}\int_{-\infty}^{+\infty}F(\omega)\mathrm{e}^{\mathrm{i}\omega t}\mathrm{d}\omega = \frac{1}{2\pi}\int_{-\infty}^{+\infty}2\pi \delta (\omega -\omega_0)\mathrm{e}^{\mathrm{i}\omega t}\mathrm{d}\omega$ 

$$
= \int_ {- \infty} ^ {+ \infty} \delta (\omega - \omega_ {0}) \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega = \mathrm{e} ^ {\mathrm{i} \omega_ {0} t}
$$

$$
\begin{array}{r l} \mathcal {F} [ f (t) \sin \omega_ {0} t ] & = \int_ {- \infty} ^ {+ \infty} f (t) \sin \omega_ {0} t e ^ {- i \omega t} d t = \int_ {- \infty} ^ {+ \infty} f (t) \frac {e ^ {i \omega_ {0} t} - e ^ {- i \omega_ {0} t}}{2 i} e ^ {- i \omega t} d t \\ & = \frac {1}{2 i} \left(\int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i (\omega - \omega_ {0}) t} - e ^ {- i (\omega + \omega_ {0}) t}\right) d t \\ & = \frac {1}{2 i} \left(\int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i (\omega - \omega_ {0}) t} d t - \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i (\omega + \omega_ {0}) t} d t\right) \\ & = \frac {1}{2 i} [ F (\omega - \omega_ {0}) - F (\omega + \omega_ {0}) ] \\ & = \frac {i}{2} [ F (\omega + \omega_ {0}) - F (\omega - \omega_ {0}) ] \end{array}
$$

(4) C. $\mathcal{F}[ (t - 1)f(t)] = \mathcal{F}[tf(t)] - \mathcal{F}[f(t)] = -\frac{1}{i} F'(\omega) - F(\omega)$ $= \mathrm{i}F'(\omega) - F(\omega)$ 

$$
\begin{array}{r l} \mathcal {F} [ f (1 - t) ] & = \int_ {- \infty} ^ {+ \infty} f (1 - t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \xlongequal {u = 1 - t} - \int_ {- \infty} ^ {+ \infty} f (u) \mathrm{e} ^ {- \mathrm{i} \omega (1 - u)} \mathrm{d} u \\ & = \mathrm{e} ^ {- \mathrm{i} \omega} \int_ {- \infty} ^ {+ \infty} f (u) \mathrm{e} ^ {- \mathrm{i} (- \omega) u} \mathrm{d} u _ {*} = \mathrm{e} ^ {- \mathrm{i} \omega} F (- \omega) \end{array}
$$

(6) D. $\mathcal{F}[f(t)] = \mathcal{F}[t\mathrm{e}^{\mathrm{i}\omega_0t}] = -\frac{1}{\mathrm{i}}\frac{\mathrm{d}\mathcal{F}[\mathrm{e}^{\mathrm{i}\omega_0t}]}{\mathrm{d}\omega} = 2\pi \mathrm{i}\delta'(\omega -\omega_0)$ 

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} 2 (t ^ {3} + 4) \delta (1 - t) \mathrm{d} t & = \frac {u = 1 - t}{- \infty} - \int_ {- \infty} ^ {+ \infty} 2 [ (1 - u) ^ {3} + 4 ] \delta (u) \mathrm{d} u \\ & = \int_ {- \infty} ^ {+ \infty} (1 0 - 3 u + 3 u ^ {2} - u ^ {3}) \delta (u) \mathrm{d} u \\ & = (1 0 - 3 u + 3 u ^ {2} - u ^ {3}) | _ {u = 0} = 1 0 \end{array}
$$

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \delta (t ^ {2} - 4) \mathrm{d} t & = \int_ {- \infty} ^ {+ \infty} \delta [ (t + 2) (t - 2) ] \mathrm{d} t \\ & = \int_ {- \infty} ^ {+ \infty} [ \delta (t + 2) + \delta (t - 2) ] \mathrm{d} t = 1 + 1 = 2 \end{array}
$$

$$
\begin{array}{r l} \mathcal {F} [ t f (2 t) ] & = - \frac {1}{i} \frac {\mathrm{d} \mathcal {F} [ f (2 t) ]}{\mathrm{d} \omega} = i \frac {\mathrm{d} \frac {1}{2} F \left(\frac {\omega}{2}\right)}{\mathrm{d} \omega} \\ & = \frac {\mathrm{d}}{\mathrm{d} \omega} \left[ \frac {i}{2} F \left(\frac {\omega}{2}\right) \right] \end{array}
$$

(10) A. $\int_{-1}^{1}\delta (t^2 -4)\mathrm{d}t = \int_{-1}^{1}\delta (t + 2)\mathrm{d}t + \int_{-1}^{1}\delta (t - 2)\mathrm{d}t = 0 + 0 = 0$ 

(11) C. $\mathcal{F}[f(t)\mathrm{e}^{\pm\mathrm{i}\omega_0t}] = F(\omega \mp \omega_0)$ . 

(12) B. $\mathcal{F}[\delta'(t)] = \mathrm{i}\omega\mathcal{F}[\delta(t)] = \mathrm{i}\omega, \quad \mathcal{F}[\mathrm{e}^{\mathrm{i}2t}\delta'(t)] = \mathrm{i}(\omega - 2)$ . 

2. 填空题.

(1) $\delta(t+3)+\delta(t-3)$ . 

$$
\begin{array}{r l} f (t) & = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} 2 \cos 3 \omega \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} [ \mathrm{e} ^ {(t + 3) \omega \mathrm{i}} + \mathrm{e} ^ {(t - 3) \omega \mathrm{i}} ] \mathrm{d} \omega \\ & = \delta (t + 3) + \delta (t - 3) \end{array}
$$

(2) $G_{1}(\omega) = \mathrm{i}\omega F^{2}(\omega), G_{2}(\omega) = \mathrm{e}^{-\mathrm{i}\omega t_{0}}F^{2}(\omega)$ . 由卷积定理

$$
G _ {1} (\omega) = \mathcal {F} [ f (t) ] \cdot \mathcal {F} [ f ^ {\prime} (t) ] = F (\omega) \cdot \mathrm{i} \omega F (\omega) = \mathrm{i} \omega F ^ {2} (\omega)
$$

$$
G _ {2} (\omega) = \mathcal {F} [ f (t) ] \cdot \mathcal {F} [ f (t + t _ {0}) ] = F (\omega) \cdot \mathrm{e} ^ {- \mathrm{i} \omega t _ {0}} F (\omega) = \mathrm{e} ^ {- \mathrm{i} \omega t _ {0}} F ^ {2} (\omega)
$$

$$
(3) \frac {1}{a} f \left(\frac {t _ {0}}{a}\right).
$$

$$
\int_ {- \infty} ^ {+ \infty} \delta (a t - t _ {0}) f (t) \mathrm{d} t \xlongequal {u = a t - t _ {0}} \frac {1}{a} \int_ {- \infty} ^ {+ \infty} \delta (u) f \left(\frac {u + t _ {0}}{a}\right) \mathrm{d} u = \frac {1}{a} f \left(\frac {t _ {0}}{a}\right)
$$

(4) $\mathcal{F}[f(t)] = \sqrt{\pi}\mathrm{e}^{\frac{-\omega^2}{4}}.$ 

$$
\mathcal {F} \left[ \sin \omega_ {0} t f (t) \right] = \frac {\sqrt {\pi} \mathrm{i}}{2} \left(\mathrm{e} ^ {\frac {- (\omega + \omega_ {0}) ^ {2}}{4}} - \mathrm{e} ^ {\frac {- (\omega - \omega_ {0}) ^ {2}}{4}}\right)
$$

因为若 $F(\omega) = \mathcal{F}[f(t)]$ ，则有

$$
\begin{array}{l} \mathcal {F} [ \cos \omega_ {0} t f (t) ] = \frac {1}{2} [ F (\omega + \omega_ {0}) + F (\omega - \omega_ {0}) ] \\ \mathcal {F} [ \sin \omega_ {0} t f (t) ] = \frac {\mathrm{i}}{2} [ F (\omega + \omega_ {0}) - F (\omega - \omega_ {0}) ] \end{array}
$$

$$
(5) \mathrm{e} ^ {- 3}. \qquad \int_ {- 4} ^ {2} \mathrm{e} ^ {t} \delta (t + 3) \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {t} \delta (t + 3) \mathrm{d} t = \mathrm{e} ^ {- 3}.
$$

(6) $2u\left(t - \frac{\pi}{6}\right), 2.$ 

$$
\begin{array}{r l} \int_ {- \infty} ^ {t} 4 \sin \tau \cdot \delta \left(\tau - \frac {\pi}{6}\right) \mathrm{d} \tau & = \int_ {- \infty} ^ {t} 4 \sin \frac {\pi}{6} \cdot \delta \left(\tau - \frac {\pi}{6}\right) \mathrm{d} \tau \\ & = \int_ {- \infty} ^ {t} 4 \times \frac {1}{2} \delta \left(\tau - \frac {\pi}{6}\right) \mathrm{d} t = 2 \int_ {- \infty} ^ {t} \delta \left(\tau - \frac {\pi}{6}\right) \mathrm{d} \tau \\ & = 2 u \left(t - \frac {\pi}{6}\right) \end{array}
$$

$$
\int_ {- \infty} ^ {+ \infty} 4 \sin \tau \delta \left(\tau - \frac {\pi}{6}\right) d \tau = 4 \sin \frac {\pi}{6} = 2
$$

(7) $2\pi \delta (\omega)$ ; $2\pi \delta (t)$ . 

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \cos \omega t \mathrm{d} t & = \frac {1}{2} \left[ \int_ {- \infty} ^ {+ \infty} (\mathrm{e} ^ {\mathrm{i} \omega t} + \mathrm{e} ^ {- \mathrm{i} \omega t}) \mathrm{d} t \right] = \frac {1}{2} \left[ \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \mathrm{i} (- \omega) t} \mathrm{d} t + \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \right] \\ & = \frac {1}{2} [ 2 \pi \delta (- \omega) + 2 \pi \delta (\omega) ] = 2 \pi \delta (\omega) \end{array}
$$

$$
\int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega = 2 \pi \left[ \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega \right] = 2 \pi \delta (t)
$$

(8) $2\pi \delta (\omega -\omega_0)$ .因为 $\mathcal{F}[\mathrm{sgn}t] = \frac{2}{\mathrm{i}\omega}$ 利用对称性质(7.28)得 $\operatorname {sgn}(-\omega) =$ $-\mathcal{F}\left[\frac{\mathrm{i}}{\pi t}\right]$ ，即

$$
\mathcal {F} \left[ \frac {\mathrm{i}}{\pi t} \right] = \operatorname{sgn} \omega
$$

由卷积定理(7.46)式

$$
\begin{array}{r l} & {\mathcal {F} [ f (t) ] = \mathcal {F} [ \cos \omega_ {0} t ] + \mathcal {F} \left[ \frac {\mathrm{i}}{\pi t} \right] \cdot \mathcal {F} [ \cos \omega_ {0} t ]} \\ & {\qquad = \mathcal {F} [ \cos \omega_ {0} t ] \left(1 + \mathcal {F} \left[ \frac {\mathrm{i}}{\pi t} \right]\right)} \\ & {\qquad = \pi [ \delta (\omega + \omega_ {0}) + \delta (\omega - \omega_ {0}) ] (1 + \operatorname{sgn} \omega)} \\ & {\qquad = \pi [ \delta (\omega + \omega_ {0}) + \delta (\omega - \omega_ {0}) ] + \pi [ \operatorname{sgn} \omega \delta (\omega + \omega_ {0}) + \operatorname{sgn} \omega \delta (\omega - \omega_ {0}) ]} \\ & {\qquad = \pi [ \delta (\omega + \omega_ {0}) + \delta (\omega - \omega_ {0}) ] + \pi [ \operatorname{sgn} (- \omega_ {0}) \delta (\omega + \omega_ {0}) + \operatorname{sgn} \omega_ {0} \delta (\omega - \omega_ {0}) ]} \\ & {\qquad = \pi [ \delta (\omega + \omega_ {0}) + \delta (\omega - \omega_ {0}) ] + \pi [ - \delta (\omega + \omega_ {0}) + \delta (\omega - \omega_ {0}) ]} \\ & {\qquad = 2 \pi \delta (\omega - \omega_ {0})} \end{array}
$$

3. 解 利用教科书例 7.2.3, 钟形脉冲函数 $E e^{-\beta t^{2}}$ 的傅氏变换为 $E \sqrt{\frac{\pi}{\beta}} e^{-\frac{\omega^{2}}{4\beta}}$ 得

$$
\mathcal {F} \left[ e ^ {- t ^ {2}} \right] = \sqrt {\pi} e ^ {- \frac {\omega^ {2}}{4}}
$$

再利用微分性质得

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ t e ^ {- t ^ {2}} ] = i \frac {\mathrm{d}}{\mathrm{d} \omega} (\mathcal {F} [ e ^ {- t ^ {2}} ]) \\ & = i \sqrt {\pi} (e ^ {- \frac {\omega^ {2}}{4}}) ^ {\prime} = - \frac {i \sqrt {\pi} \omega}{2} e ^ {- \frac {\omega^ {2}}{4}} \\ f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {i \omega t} d \omega = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} - \frac {i \sqrt {\pi}}{2} \omega e ^ {- \frac {\omega^ {2}}{4}} e ^ {i \omega t} d \omega \\ & = \frac {- i}{4 \sqrt {\pi}} \int_ {- \infty} ^ {+ \infty} \omega e ^ {- \frac {\omega^ {2}}{4}} (\cos \omega t + i \sin \omega t) d \omega = \frac {1}{2 \sqrt {\pi}} \int_ {0} ^ {+ \infty} \omega e ^ {- \frac {\omega^ {2}}{4}} \sin \omega t d \omega \end{array}
$$

因此有

$$
\int_ {0} ^ {+ \infty} \omega \mathrm{e} ^ {- \frac {\omega^ {2}}{4}} \sin \omega t \mathrm{d} \omega = 2 \sqrt {\pi} t \mathrm{e} ^ {- t ^ {2}}
$$

4. 解 已知 $\mathcal{F}[\mathrm{sgn}t] = \frac{2}{\mathrm{i}\omega}$ , 利用对称性(7.28)式

$$
2 \pi f (- \omega) = \mathcal {F} [ F (t) ]
$$

$$
\begin{array}{r l} & {\mathcal {F} \left[ \frac {1}{\pi t} \right] = \mathrm{isgn} (- \omega) = - \mathrm{isgn} \omega} \\ & {- \frac {1}{\pi t ^ {2}} = \left(\frac {1}{\pi t}\right),} \end{array}
$$

由微分性质(7.37)式

$$
\mathcal {F} \left[ - \frac {1}{\pi t ^ {2}} \right] = \mathrm{i} \omega \mathcal {F} \left[ \frac {1}{\pi t} \right] = \omega \operatorname{sgn} \omega
$$

5. 解 （1）由积分性质(7.39)式及微分性质(7.37)式，

$$
\begin{array}{r l} \mathcal {F} \Big [ \int_ {- \infty} ^ {t} \tau f (\tau) \mathrm{d} \tau \Big ] & = \frac {\mathcal {F} [ t f (t) ]}{\mathrm{i} \omega} + \pi \mathcal {F} [ t f (t) ] \delta (\omega) \\ & = \Big [ \pi \delta (\omega) + \frac {1}{\mathrm{i} \omega} \Big ] \mathrm{i} F ^ {\prime} (\omega) \end{array}
$$

(2) 由线性性质(7.26)式及微分性质(7.38)式，

$$
\mathcal {F} [ (t + 2) f (t) ] = \mathcal {F} [ t f (t) ] + 2 \mathcal {F} [ f (t) ] = \mathrm{i} F ^ {\prime} (\omega) + 2 F (\omega)
$$

(3) 由卷积定理(7.46)式

$$
\mathcal {F} \left[ f (t) * \frac {1}{\pi t} \right] = \mathcal {F} [ f (t) ] \cdot \mathcal {F} \left[ \frac {1}{\pi t} \right] = F (\omega) \cdot - \operatorname{isgn} \omega = - \operatorname{isgn} \omega F (\omega)
$$

(4) 由例 7.6(1) 得

$$
\mathcal {F} [ f (3 t - 2) ] = \frac {1}{3} F \left(\frac {\omega}{3}\right) \mathrm{e} ^ {- \mathrm{i} \frac {2}{3} \omega}
$$

由位移性质(7.31)式

$$
\mathcal {F} [ f (3 t - 2) \mathrm{e} ^ {- \mathrm{i} t} ] = \frac {1}{3} F \left(\frac {\omega + 1}{3}\right) \mathrm{e} ^ {- \mathrm{i} \frac {2}{3} (\omega + 1)}
$$

6. 解 因为

$$
\mathcal {F} [ \mathrm{e} ^ {- | t |} ] = \frac {2}{1 + \omega^ {2}}, \mathcal {F} [ \mathrm{e} ^ {- 2 | t |} ] = \frac {4}{4 + \omega^ {2}}
$$

由乘积定理

$$
\int_ {- \infty} ^ {+ \infty} \frac {2}{1 + \omega^ {2}} \cdot \frac {4}{4 + \omega^ {2}} \mathrm{d} \omega = 2 \pi \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- | t |} \mathrm{e} ^ {- 2 | t |} \mathrm{d} t
$$

故

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {1}{(x ^ {2} + 1) (x ^ {2} + 4)} \mathrm{d} x & = \frac {\pi}{4} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- | t |} \mathrm{e} ^ {- 2 | t |} \mathrm{d} t \\ & = \frac {\pi}{4} \left(\int_ {- \infty} ^ {0} \mathrm{e} ^ {3 t} \mathrm{d} t + \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- 3 t} \mathrm{d} t\right) \\ & = \frac {\pi}{4} \left(\frac {1}{3} + \frac {1}{3}\right) = \frac {\pi}{6} \end{array}
$$

7. 解

$$
f _ {1} (t) * f _ {2} (t) = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f (t - \tau) \mathrm{d} \tau
$$

$$
f _ {1} (\tau) = \left\{ \begin{array}{l l} \frac {1}{2} \tau , & 0 <   \tau <   2 \\ 0, & \tau > 2, \tau <   0 \end{array} \right.
$$

$$
f _ {2} (t - \tau) = \left\{ \begin{array}{l l} 1, & - 1 <   t - \tau <   1 \\ 0, & t - \tau <   - 1, t - \tau > 1 \end{array} \right.
$$

因此当 $0 < \tau < 2, \tau - 1 < t < \tau + 1$ 

$$
f _ {1} (\tau) f _ {2} (t - \tau) \neq 0
$$

当 $t \leqslant -1$ 时，

$$
f _ {1} (t) * f _ {2} (t) = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau = 0
$$

当 $-1 < t \leqslant 1$ 时，

$$
f _ {1} (t) * f _ {2} (t) = \int_ {0} ^ {t + 1} \frac {1}{2} \tau \mathrm{d} \tau = \frac {1}{4} (t + 1) ^ {2}
$$

当 $1 < t \leqslant 3$ 时，

$$
f _ {1} (t) * f _ {2} (t) = \int_ {t - 1} ^ {2} \frac {1}{2} \tau \mathrm{d} \tau = 1 - \frac {1}{4} (t - 1) ^ {2}
$$

当 $t > 3$ 时，

$$
f _ {1} (t) * f _ {2} (t) = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau = 0
$$

总之

$$
f _ {1} (t) * f _ {2} (t) = \left\{ \begin{array}{l l} 0, & t \leqslant - 1 \\ \frac {1}{4} (t + 1) ^ {2}, & - 1 <   t \leqslant 1 \\ - \frac {1}{4} t ^ {2} + \frac {1}{2} t + \frac {3}{4}, & 1 <   t \leqslant 3 \\ 0, & t > 3 \end{array} \right.
$$

8. 解 设 $\mathcal{F}[y(t)] = Y(\omega), \mathcal{F}[f(t)] = F(\omega), \mathcal{F}[g(t)] = G(\omega)$ ，将方程两边取傅氏变换得

$$
Y (\omega) = F (\omega) - Y (\omega) \cdot G (\omega)
$$

解此方程得

$$
Y (\omega) = \frac {F (\omega)}{1 + G (\omega)}
$$

再取傅氏逆变换得

$$
y (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {F (\omega)}{1 + G (\omega)} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega
$$

9. 解 设 $\mathcal{F}[u(x,t)] = v(\omega, t)$ , 则有

$$
\mathcal {F} \left[ \frac {\partial u}{\partial t} \right] = \int_ {- \infty} ^ {+ \infty} \frac {\partial u}{\partial t} \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x = \frac {\partial}{\partial t} \int_ {- \infty} ^ {+ \infty} u (x, t) \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x
$$

$$
= \frac {\partial}{\partial t} \mathcal {F} [ u (x, t) ] = \frac {\partial}{\partial t} v (\omega , t)
$$

$$
\mathcal {F} \left[ \frac {\partial^ {2} u}{\partial t ^ {2}} \right] = \frac {\partial^ {2}}{\partial t ^ {2}} v (\omega , t)
$$

由物理意义知 $\lim_{x\to \pm \infty}u(x,t) = 0,\lim_{x\to \pm \infty}\frac{\partial}{\partial x} u(x,t) = 0,$ 得

$$
\mathcal {F} \left[ \frac {\partial^ {2} u}{\partial x ^ {2}} \right] = (\mathrm{i} \omega) ^ {2} v (\omega , t) = - \omega^ {2} v (\omega , t)
$$

原定解问题变为

$$
\left\{ \begin{array}{l} \frac {\partial^ {2}}{\partial t ^ {2}} v = - a ^ {2} \omega^ {2} v \\ v (\omega , 0) = F (\omega) \\ \left. \frac {\partial}{\partial t} v (\omega , t) \right| _ {t = 0} = 0 \end{array} \right.
$$

视 $\omega$ 为常数，上述方程变为常微分方程求特解的问题

$$
\frac {\mathrm{d} ^ {2}}{\mathrm{d} t} v = - a ^ {2} \omega^ {2} v, v | _ {t = 0} = F (\omega), \frac {\mathrm{d}}{\mathrm{d} t} v | _ {t = 0} = 0
$$

解得

$$
v (\omega , t) = F (\omega) \cos a \omega t
$$

再取傅氏逆变换

$$
\begin{array}{r l} u (x, t) & = \mathcal {F} ^ {- 1} [ v (\omega , t) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \cos a \omega t e ^ {i \omega x} d \omega \\ & = \frac {1}{4 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {i (x + a t) \omega} d \omega + \frac {1}{4 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {i (x - a t) \omega} d \omega \\ & = \frac {1}{2} [ f (x + a t) + f (x - a t) ] \end{array}
$$

## 五、教科书习题七解答

## A 类

1. 求下列函数的傅氏积分公式.

$$
(1) f (t) = \left\{ \begin{array}{l l} 1 - t ^ {2}, & | t | <   1, \\ 0, & | t | > 1. \end{array} \right.
$$

$$
f (t) = \left\{ \begin{array}{l l} 0, & t <   0, \\ \mathrm{e} ^ {- t} \sin 2 t, & t \geqslant 0. \end{array} \right. \tag {2}
$$

$$
(3) f (t) = \left\{ \begin{array}{c l} {- 1,} & {- 1 <   t <   0,} \\ {1,} & {0 <   t <   1,} \\ {0,} & {\text {其他}.} \end{array} \right.
$$

解（1）函数 $f(t) = \begin{cases} 1 - t^2, & |t| < 1 \\ 0, & |t| > 1 \end{cases}$ 满足傅氏积分定理的条件，傅氏积分公式为

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t e ^ {i \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {- 1} ^ {1} (1 - t ^ {2}) e ^ {- i \omega t} d t e ^ {i \omega t} d \omega \\ & = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \int_ {0} ^ {1} (1 - t ^ {2}) \cos \omega t d t e ^ {i \omega t} d \omega \\ & = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \left[ \frac {\sin \omega t}{\omega} - \left(\frac {2 t \cos \omega t}{\omega^ {2}} - \frac {2 \sin \omega t}{\omega^ {3}} + \frac {t ^ {2} \sin \omega t}{\omega}\right) \right] _ {0} ^ {1} e ^ {i \omega t} d \omega \\ & = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {2 (\sin \omega - \omega \cos \omega)}{\omega^ {3}} e ^ {i \omega t} d \omega \\ & = \frac {4}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega - \omega \cos \omega}{\omega^ {3}} \cos \omega t d \omega \end{array}
$$

(2) $f(t) = \begin{cases} 0, & t < 0 \\ \mathrm{e}^{-t}\sin 2t, & t \geqslant 0 \end{cases}$ 满足傅氏积分定理的条件，其傅氏积分公式为

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t e ^ {i \omega t} d \omega = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {0} ^ {+ \infty} e ^ {- t} \sin 2 t e ^ {- i \omega t} d t e ^ {i \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {0} ^ {+ \infty} e ^ {- t} \frac {e ^ {i 2 t} - e ^ {- i 2 t}}{2 i} e ^ {- i \omega t} d t e ^ {i \omega t} d \omega \\ & = \frac {1}{4 \pi i} \int_ {- \infty} ^ {+ \infty} \int_ {0} ^ {+ \infty} (e ^ {- t + i (2 - \omega) t} - e ^ {- t - i (2 + \omega) t}) d t e ^ {i \omega t} d \omega \\ & = \frac {1}{4 \pi i} \int_ {- \infty} ^ {+ \infty} \left[ \frac {e ^ {[ - 1 + i (2 - \omega) ] t}}{- 1 + i (2 - \omega)} - \frac {e ^ {[ - 1 - i (2 + \omega) ] t}}{- 1 - i (2 + \omega)} \right] _ {0} ^ {+ \infty} e ^ {i \omega t} d \omega \\ & = \frac {1}{4 \pi i} \int_ {- \infty} ^ {+ \infty} \left(\frac {- 1}{- 1 + i (2 - \omega)} - \frac {- 1}{- 1 - i (2 + \omega)}\right) e ^ {i \omega t} d \omega \\ & = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {(5 - \omega^ {2}) - 2 \omega i}{2 5 - 6 \omega^ {2} + \omega^ {4}} (\cos \omega t + i s i n \omega t) d \omega \\ & = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {(5 - \omega^ {2}) c o s \omega t + 2 \omega s i n \omega t}{2 5 - 6 \omega^ {2} + \omega^ {4}} d \omega + \frac {i}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {(5 - \omega^ {2}) s i n \omega t - 2 \omega c o s \omega t}{2 5 - 6 \omega^ {2} + \omega^ {4}} d \omega \\ & = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {(5 - \omega^ {2}) c o s \omega t + 2 \omega s i n \omega t}{2 5 - 6 \omega^ {2} + \omega^ {4}} d \omega . \end{array}
$$

(3) 函数 $f(t)=\left\{\begin{aligned}-1,&-1<t<0\\ 1,&0<t<1\\ 0,& 其他\end{aligned}\right.$ 是奇函数，满足傅氏积分定理的条件，其
傅氏积分公式为

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t e ^ {i \omega t} d \omega = \frac {1}{\pi i} \int_ {- \infty} ^ {+ \infty} \int_ {0} ^ {+ \infty} f (t) \sin \omega t d t e ^ {i \omega t} d \omega \\ & = \frac {1}{\pi i} \int_ {- \infty} ^ {+ \infty} \int_ {0} ^ {1} 1 \cdot \sin \omega t d t e ^ {i \omega t} d \omega = \frac {1}{\pi i} \int_ {- \infty} ^ {+ \infty} \frac {1 - \cos \omega}{\omega} e ^ {i \omega t} d \omega \\ & = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {1 - \cos \omega}{\omega} \sin \omega t d \omega . \end{array}
$$

在 $f(t)$ 的间断点 $t_0 = -1, 0, 1$ 处以 $\frac{f(t_0 + 0) + f(t_0 - 0)}{2}$ 代替.

2. 求证如果 $f(t)$ 满足傅氏积分定理条件，当 $f(t)$ 为奇函数时，则有

$$
f (t) = \int_ {0} ^ {+ \infty} b (\omega) \sin (\omega t) d \omega
$$

其中

$$
b (\omega) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} f (t) \sin (\omega t) d t
$$

当 $f(t)$ 为偶函数时，则有

$$
f (t) = \int_ {0} ^ {+ \infty} a (\omega) \cos (\omega t) d \omega
$$

其中

$$
a (\omega) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} f (t) \cos (\omega t) d t
$$

证 设 $f(t)$ 是奇函数，

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} f (\tau) e ^ {- i \omega \tau} d \tau e ^ {i \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} f (\tau) (\cos \omega \tau - i \sin \omega \tau) d \tau e ^ {i \omega t} d \omega \\ & = \frac {1}{\pi i} \int_ {- \infty} ^ {+ \infty} \int_ {0} ^ {+ \infty} f (\tau) \sin \omega \tau d \tau e ^ {i \omega t} d \omega \\ & = \frac {1}{2 i} \int_ {- \infty} ^ {+ \infty} b (\omega) e ^ {i \omega t} d \omega \\ & = \frac {1}{2 i} \int_ {- \infty} ^ {+ \infty} b (\omega) (\cos \omega t + i \sin \omega t) d \omega = \int_ {0} ^ {+ \infty} b (\omega) \sin \omega t d \omega \end{array}
$$

$(b(\omega)$ 是 $\omega$ 的奇函数.)设 $f(t)$ 是偶函数，

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} f (\tau) e ^ {- i \omega \tau} d \tau e ^ {i \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} f (\tau) (\cos \omega \tau - i \sin \omega \tau) d \tau e ^ {i \omega t} d \omega \\ & = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \int_ {0} ^ {+ \infty} f (\tau) \cos \omega \tau d \tau e ^ {i \omega t} d \omega \\ & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} a (\omega) e ^ {i \omega t} d \omega = \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t d \omega \end{array}
$$

$(a(\omega)$ 是 $\omega$ 的偶函数.）

3. 利用习题2的结论，设 $f(t) = \begin{cases} 1, & |t| < 1 \\ 0, & |t| > 1 \end{cases}$ ，试算出 $a(\omega)$ ，并推证

$$
\int_ {0} ^ {+ \infty} \frac {\sin \omega \cos (\omega t)}{\omega} d \omega = \left\{ \begin{array}{l l} \pi / 2, & | t | <   1 \\ \pi / 4, & | t | = 1 \\ 0, & | t | > 1 \end{array} \right.
$$

证 $f(t)$ 是偶函数，

$$
a (\omega) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} f (t) \cos \omega t d t = \left. \frac {2}{\pi} \frac {\sin \omega t}{\omega} \right| _ {0} ^ {1} = \frac {2}{\pi} \frac {\sin \omega}{\omega}
$$

$$
f (t) = \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t \mathrm{d} \omega = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega \cos \omega t}{\omega} \mathrm{d} \omega
$$

所以

$$
\int_ {0} ^ {+ \infty} \frac {\sin \omega \cos \omega t}{\omega} \mathrm{d} \omega = \frac {\pi}{2} f (t) = \left\{ \begin{array}{l l} \frac {\pi}{2}, & | t | <   1 \\ \frac {\pi}{2} \frac {0 + 1}{2} = \frac {\pi}{4}, & | t | = 1 \\ 0, & | t | > 1 \end{array} \right.
$$

4. 求下列函数的傅里叶变换.

$$
f (t) = \left\{ \begin{array}{l l} 1 - | t |, & | t | \leqslant 1, \\ 0, & | t | > 1. \end{array} \right. \tag {1}
$$

$$
(2) f (t) = \left\{ \begin{array}{l l} E, & 0 \leqslant t \leqslant \tau , \\ 0, & \text {其他}. \end{array} \right. (E, \tau > 0).
$$

$$
f (t) = \left\{ \begin{array}{l l} \mathrm{e} ^ {- | t |}, & | t | <   1 / 2, \\ 0, & | t | > 1 / 2. \end{array} \right. \tag {3}
$$

(4) $f(t) = \frac{1}{\sqrt{2\pi}\sigma}\mathrm{e}^{-\frac{t^2}{2\sigma^2}}$ （此函数称为高斯(Gauss)分布函数）.

解 (1)

$$
f (t) = \left\{ \begin{array}{l l} 1 - | t |, & | t | \leqslant 1 \\ 0, & | t | > 1 \end{array} \right.
$$

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t = \int_ {- 1} ^ {1} (1 - | t |) e ^ {- i \omega t} d t \\ & = \int_ {- 1} ^ {0} (1 + t) e ^ {- i \omega t} d t + \int_ {0} ^ {1} (1 - t) e ^ {- i \omega t} d t \\ & = \int_ {- 1} ^ {1} e ^ {- i \omega t} d t + \int_ {- 1} ^ {0} t e ^ {- i \omega t} d t - \int_ {0} ^ {1} t e ^ {- i \omega t} d t \\ & = \frac {e ^ {- i \omega t} | _ {- 1} ^ {1}}{- i \omega} + t \frac {e ^ {- i \omega t} | _ {- 1} ^ {0}}{- i \omega} - \int_ {- 1} ^ {0} \frac {e ^ {- i \omega t}}{- i \omega} d t - t \frac {e ^ {- i \omega t} | _ {0} ^ {1}}{- i \omega} + \int_ {0} ^ {1} \frac {e ^ {- i \omega t}}{- i \omega} d t \\ & = \frac {e ^ {i \omega} - e ^ {- i \omega}}{i \omega} - \frac {e ^ {i \omega}}{i \omega} - \frac {e ^ {- i \omega t} | _ {- 1} ^ {0}}{(- i \omega) ^ {2}} + \frac {e ^ {- i \omega}}{i \omega} + \frac {e ^ {- i \omega t} | _ {0} ^ {1}}{(- i \omega) ^ {2}} \end{array}
$$

$$
\begin{array}{l} = \frac {1 - \mathrm{e} ^ {\mathrm{i} \omega}}{\omega^ {2}} - \frac {\mathrm{e} ^ {- \mathrm{i} \omega} - 1}{\omega^ {2}} = \frac {2 - \mathrm{e} ^ {\mathrm{i} \omega} - \mathrm{e} ^ {- \mathrm{i} \omega}}{\omega^ {2}} \\ = - \frac {(\mathrm{e} ^ {\mathrm{i} \frac {\omega}{2}} - \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{2}}) ^ {2}}{\omega^ {2}} = 4 \frac {\left(\frac {\mathrm{e} ^ {\mathrm{i} \frac {\omega}{2}} - \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{2}}}{2 \mathrm{i}}\right) ^ {2}}{\omega^ {2}} = \frac {4}{\omega^ {2}} \sin^ {2} \frac {\omega}{2} \end{array}\tag{2}
$$

(3) 

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t \\ & = \int_ {- \frac {1}{2}} ^ {0} e ^ {t} e ^ {- i \omega t} d t + \int_ {0} ^ {\frac {1}{2}} e ^ {- t} e ^ {- i \omega t} d t \\ & = \int_ {- \frac {1}{2}} ^ {0} e ^ {(1 - i \omega) t} d t + \int_ {0} ^ {\frac {1}{2}} e ^ {- (1 + i \omega) t} d t \\ & = \frac {e ^ {(1 - i \omega) t} \left| _ {- \frac {1}{2}} ^ {0} + \frac {e ^ {- (1 + i \omega) t}}{- (1 + i \omega)} \right| _ {0} ^ {\frac {1}{2}}}{1 - i \omega} + \frac {1 - e ^ {- \frac {1 + i \omega}{2}}}{1 + i \omega} \\ & = \frac {(1 - e ^ {- \frac {1 - i \omega}{2}}) (1 + i \omega) + (1 - e ^ {- \frac {1 + i \omega}{2}}) (1 - i \omega)}{1 + \omega^ {2}} \\ & = \frac {1}{1 + \omega^ {2}} [ 2 - e ^ {- \frac {1}{2}} (e ^ {\frac {i \omega}{2}} + i \omega e ^ {\frac {i \omega}{2}} + e ^ {- \frac {i \omega}{2}} - i \omega e ^ {- \frac {i \omega}{2}}) ] \\ & = \frac {2}{1 + \omega^ {2}} [ 1 - e ^ {- \frac {1}{2}} (\cos \frac {\omega}{2} - \omega \sin \frac {\omega}{2}) ] \end{array}
$$

(4) $f(t) = \frac{1}{\sqrt{2\pi}}\mathrm{e}^{-\frac{t^2}{2\sigma^2}}.$ 

教科书中第197页，例7.2.3已解得钟形脉冲函数 $E\mathrm{e}^{-\beta t^2}$ 的傅氏变换为 $E\sqrt{\frac{\pi}{\beta}}\mathrm{e}^{-\omega^2 /4\beta}$ .本题中 $E = \frac{1}{\sqrt{2\pi}},\beta = \frac{1}{2\sigma^2}$ ，所以

$$
F (\omega) = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} \frac {1}{\sqrt {2 \pi}} \mathrm{e} ^ {- \frac {t ^ {2}}{2 \sigma^ {2}}} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \sigma \mathrm{e} ^ {- \frac {\omega^ {2} \sigma^ {2}}{2}}
$$

5. 求下列函数的傅里叶变换, 并推证下列积分结果.

(1) $f(t) = \mathrm{e}^{-|t|}\cos t$ ，证明：

$$
\int_ {0} ^ {+ \infty} \frac {\omega^ {2} + 2}{\omega^ {4} + 4} \cos (\omega t) d \omega = \frac {\pi}{2} e ^ {- | t |} \cos t
$$

(2) $f(t) = \begin{cases} \sin t, & |t| \leqslant \pi, \\ 0, & |t| > \pi, \end{cases}$ 证明：

$$
\int_ {0} ^ {+ \infty} \frac {\sin (\omega \pi) \sin (\omega t)}{1 - \omega^ {2}} \mathrm{d} \omega = \left\{ \begin{array}{l l} \frac {\pi}{2} \sin t, & | t | \leqslant \pi \\ 0, & | t | > \pi \end{array} \right.
$$

解 (1)

$$
f (t) = \mathrm{e} ^ {- | t |} \cos t
$$

$$
\begin{array}{l} F (\omega) = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- | t |} \cos t \mathrm{e} ^ {- i \omega t} \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- | t |} \frac {\mathrm{e} ^ {\mathrm{i} t} + \mathrm{e} ^ {- \mathrm{i} t}}{2} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ = \frac {1}{2} \left\{\int_ {- \infty} ^ {0} \mathrm{e} ^ {[ 1 + \mathrm{i} (1 - \omega) ] t} \mathrm{d} t + \int_ {- \infty} ^ {0} \mathrm{e} ^ {[ 1 - \mathrm{i} (1 + \omega) ] t} \mathrm{d} t + \int_ {0} ^ {+ \infty} \mathrm{e} ^ {[ - 1 + \mathrm{i} (1 - \omega) ] t} \mathrm{d} t + \int_ {0} ^ {+ \infty} \mathrm{e} ^ {[ - 1 - \mathrm{i} (1 + \omega) ] t} \mathrm{d} t \right\} \\ = \frac {1}{2} \left\{\frac {\mathrm{e} ^ {[ 1 + \mathrm{i} (1 - \omega) ] t} | _ {- \infty} ^ {0}}{1 + \mathrm{i} (1 - \omega)} + \frac {\mathrm{e} ^ {[ 1 - \mathrm{i} (1 + \omega) ] t} | _ {- \infty} ^ {0}}{- 1 - \mathrm{i} (1 + \omega)} + \frac {\mathrm{e} ^ {[ - 1 + \mathrm{i} (1 - \omega) ] t} | _ {0} ^ {+ \infty}}{- 1 + \mathrm{i} (1 - \omega)} + \frac {\mathrm{e} ^ {[ - 1 - \mathrm{i} (1 + \omega) ] t} | _ {0} ^ {+ \infty}}{- 1 - \mathrm{i} (1 + \omega)} \right\} \\ = \frac {1}{2} \left[ \frac {1}{1 + \mathrm{i} (1 - \omega)} + \frac {1}{1 - \mathrm{i} (1 + \omega)} + \frac {1}{1 - \mathrm{i} (1 - \omega)} + \frac {1}{1 + \mathrm{i} (1 + \omega)} \right] \\ = \frac {2 \omega^ {2} + 4}{\omega^ {4} + 4} \end{array}
$$

$f(t)$ 的积分表达式为

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {2 \omega^ {2} + 4}{\omega^ {4} + 4} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega \\ & = \frac {1}{\pi} \int_ {0} ^ {+ \infty} \frac {2 \omega^ {2} + 4}{\omega^ {4} + 4} \cos \omega t \mathrm{d} \omega \end{array}
$$

因此有

$$
\int_ {0} ^ {+ \infty} \frac {\omega^ {2} + 2}{\omega^ {4} + 4} \cos \omega t d \omega = \frac {\pi}{2} f (t) = \frac {\pi}{2} e ^ {- | t |} \cos t
$$

(2) 

$$
f (t) = \left\{ \begin{array}{l l} \sin t, & | t | \leqslant \pi \\ 0, & | t | > \pi \end{array} \right.
$$

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \int_ {- \pi} ^ {\pi} \sin t \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ & = \int_ {- \pi} ^ {\pi} \sin t (\cos \omega t - \mathrm{i} \sin \omega t) \mathrm{d} t = - 2 \mathrm{i} \int_ {0} ^ {\pi} \sin t \sin \omega t \mathrm{d} t \\ & = \mathrm{i} \int_ {0} ^ {\pi} [ \cos (1 + \omega) t - \cos (1 - \omega) t ] \mathrm{d} t \end{array}
$$

$$
\begin{array}{l} = \mathrm{i} \left[ \frac {\sin (1 + \omega) t | _ {0} ^ {\pi}}{1 + \omega} - \frac {\sin (1 - \omega) t | _ {0} ^ {\pi}}{1 - \omega} \right] \\ = \mathrm{i} \frac {\sin (1 + \omega) \pi - \omega \sin (1 + \omega) \pi - \sin (1 - \omega) \pi - \omega \sin (1 - \omega) \pi}{1 - \omega^ {2}} \\ = - 2 \mathrm{i} \frac {\sin \omega \pi}{1 - \omega^ {2}} \end{array}
$$

$f(t)$ 的积分表达式为

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left(- 2 \mathrm{i} \frac {\sin \omega \pi}{1 - \omega^ {2}}\right) \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega \\ & = \frac {- \mathrm{i}}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {\sin \omega \pi}{1 - \omega^ {2}} (\cos \omega t + \mathrm{i} \sin \omega t) \mathrm{d} \omega = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega \pi \sin \omega t}{1 - \omega^ {2}} \mathrm{d} \omega \end{array}
$$

因此有

$$
\int_ {0} ^ {+ \infty} \frac {\sin \omega \pi \sin \omega t}{1 - \omega^ {2}} \mathrm{d} \omega = \frac {\pi}{2} f (t) = \left\{ \begin{array}{l l} \frac {\pi}{2} \sin t, & | t | \leqslant \pi \\ 0, & | t | > \pi \end{array} \right.
$$

6. 计算下列积分.

(1) $\int_{-\infty}^{+\infty}\delta (t)\sin (\omega_0t)f(t)\mathrm{d}t;$ (2) $\int_{-\infty}^{+\infty}\delta (t)\cos (\omega_0t)f(t)\mathrm{d}t;$ 

(3) $\int_{-\infty}^{+\infty}\delta (t - 3)(t^2 +1)\mathrm{d}t;$ 

(4) $\int_{-\infty}^{+\infty}\delta''\left(t - \frac{\pi}{4}\right)\sin t\mathrm{d}t.$ 

解 (1) $\int_{-\infty}^{+\infty}\delta(t)\sin (\omega_0t)f(t)\mathrm{d}t = \sin 0f(0) = 0.$ 

(2) $\int_{-\infty}^{+\infty}\delta (t)\cos (\omega_0t)f(t)\mathrm{d}t = \cos 0f(0) = f(0).$ 

$$
(3) \int_ {- \infty} ^ {+ \infty} \delta (t - 3) \cdot (t ^ {2} + 1) \mathrm{d} t = (t ^ {2} + 1) | _ {t = 3} = 1 0.
$$

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \delta^ {\prime \prime} \left(t - \frac {\pi}{4}\right) \sin t \mathrm{d} t & = - \int_ {- \infty} ^ {+ \infty} \delta^ {\prime} \left(t - \frac {\pi}{4}\right) \sin^ {\prime} t \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \delta \left(t - \frac {\pi}{4}\right) \cos^ {\prime} t \mathrm{d} t \\ & = - \int_ {- \infty} ^ {+ \infty} \delta \left(t - \frac {\pi}{4}\right) \sin t \mathrm{d} t = - \sin \frac {\pi}{4} = - \frac {1}{\sqrt {2}}. \end{array} \tag {4}
$$

7. 求下列函数的傅氏变换.

(1) $f(t) = u(t)\sin (\omega_0t)$ ; 

(2) $f(t) = u(t)\cos (\omega_0t)$ ; 

(3) $f(t) = u(t - \tau);$ 

$$
f (t) = \frac {1}{2} \left[ \delta (t + t _ {0}) + \delta (t - t _ {0}) + \delta \left(t + \frac {t _ {0}}{2}\right) + \delta \left(t - \frac {t _ {0}}{2}\right) \right];
$$

(5) $f(t) = \cos t \sin t$ ; 

(6) $f(t)=\left\{\begin{aligned}e^{-at},&t>0\\ e^{at},&t<0\end{aligned}\right.$ (a>0). 

解

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} u (t) \sin (\omega_ {0} t) e ^ {- i \omega t} d t \\ & = \int_ {- \infty} ^ {+ \infty} u (t) \frac {e ^ {i \omega_ {0} t} - e ^ {- i \omega_ {0} t}}{2 i} e ^ {- i \omega t} d t \\ & = \frac {1}{2 i} \left[ \int_ {- \infty} ^ {+ \infty} u (t) e ^ {- i (\omega - \omega_ {0}) t} d t - \int_ {- \infty} ^ {+ \infty} u (t) e ^ {- i (\omega + \omega_ {0}) t} d t \right] \\ & = \frac {1}{2 i} \left[ \frac {1}{i (\omega - \omega_ {0})} + \pi \delta (\omega - \omega_ {0}) - \frac {1}{i (\omega + \omega_ {0})} - \pi \delta (\omega + \omega_ {0}) \right] \\ & = - \frac {\omega_ {0}}{\omega^ {2} - \omega_ {0} ^ {2}} - \frac {\pi i}{2} [ \delta (\omega - \omega_ {0}) - \delta (\omega + \omega_ {0}) ] \\ & = \frac {\omega_ {0}}{\omega_ {0} ^ {2} - \omega^ {2}} + \frac {\pi i}{2} [ \delta (\omega + \omega_ {0}) - \delta (\omega - \omega_ {0}) ] \end{array} \tag {1}
$$

$$
\begin{array}{r l} F (\omega) & = \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t = \int_ {- \infty} ^ {+ \infty} u (t) \cos (\omega_ {0} t) e ^ {- i \omega t} d t \\ & = \int_ {- \infty} ^ {+ \infty} u (t) \frac {e ^ {i \omega_ {0} t} + e ^ {- i \omega_ {0} t}}{2} e ^ {- i \omega t} d t \\ & = \frac {1}{2} \left[ \int_ {- \infty} ^ {+ \infty} u (t) e ^ {- i (\omega - \omega_ {0}) t} d t + \int_ {- \infty} ^ {+ \infty} u (t) e ^ {- i (\omega + \omega_ {0}) t} d t \right] \\ & = \frac {1}{2} \left[ \frac {1}{i (\omega - \omega_ {0})} + \pi \delta (\omega - \omega_ {0}) + \frac {1}{i (\omega + \omega_ {0})} + \pi \delta (\omega + \omega_ {0}) \right] \\ & = \frac {i \omega}{\omega_ {0} ^ {2} - \omega^ {2}} + \frac {\pi}{2} [ \delta (\omega + \omega_ {0}) + \delta (\omega - \omega_ {0}) ] \end{array} \tag {2}
$$

$$
\begin{array}{r l} F (\omega) & = \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t = \int_ {- \infty} ^ {+ \infty} u (t - \tau) e ^ {- i \omega t} d t \\ & = e ^ {- i \omega \tau} \int_ {- \infty} ^ {+ \infty} u (t - \tau) e ^ {- i \omega (t - \tau)} d t = e ^ {- i \omega \tau} \left[ \frac {1}{i \omega} + \pi \delta (\omega) \right] \\ & = \frac {e ^ {- i \omega \tau}}{i \omega} + \pi e ^ {- i \omega \tau} \delta (\omega) = \frac {e ^ {- i \omega \tau}}{i \omega} + \pi e ^ {- i \omega \tau} \Bigg | _ {\omega = 0} \delta (\omega) \\ & = \frac {e ^ {- i \omega \tau}}{i \omega} + \pi \delta (\omega) \end{array} \tag {3}
$$

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] \\ & = \frac {1}{2} \left[ \int_ {- \infty} ^ {+ \infty} \delta (t + t _ {0}) e ^ {- i \omega t} d t + \int_ {- \infty} ^ {+ \infty} \delta (t - t _ {0}) e ^ {- i \omega t} d t \right. \\ & \quad \left. + \int_ {- \infty} ^ {+ \infty} \delta \left(t + \frac {t _ {0}}{2}\right) e ^ {- i \omega t} d t + \int_ {- \infty} ^ {+ \infty} \delta \left(t - \frac {t _ {0}}{2}\right) e ^ {- i \omega t} d t \right] \\ & = \frac {1}{2} (e ^ {i \omega t _ {0}} + e ^ {- i \omega t _ {0}} + e ^ {i \omega \frac {t _ {0}}{2}} + e ^ {- i \omega \frac {t _ {0}}{2}}) \\ & = \cos \omega t _ {0} + \cos \frac {\omega t _ {0}}{2} \end{array} \tag {4}
$$

$$
F (\omega) = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} \cos t \sin t e ^ {- i \omega t} d t \tag {5}
$$

$$
\begin{array}{l} = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \sin 2 t e ^ {- i \omega t} d t = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {e ^ {i 2 t} - e ^ {- i 2 t}}{2 i} e ^ {- i \omega t} d t \\ = \frac {1}{4 i} \left[ \int_ {- \infty} ^ {+ \infty} e ^ {- i (\omega - 2) t} d t - \int_ {- \infty} ^ {+ \infty} e ^ {- i (\omega + 2) t} d t \right] \\ = \frac {1}{4 i} [ 2 \pi \delta (\omega + 2) - 2 \pi \delta (\omega - 2) ] \\ = \frac {\pi i}{2} [ \delta (\omega + 2) - \delta (\omega - 2) ] \end{array}
$$

$$
\begin{array}{l} f (t) = \left\{ \begin{array}{l l} \mathrm{e} ^ {a t}, & t <   0 \\ \mathrm{e} ^ {- a t}, & t > 0 \end{array} \right. (a > 0) \\ F (\omega) = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \int_ {- \infty} ^ {0} \mathrm{e} ^ {a t} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t + \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- a t} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ = \int_ {- \infty} ^ {0} \mathrm{e} ^ {(a - \mathrm{i} \omega) t} \mathrm{d} t + \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- (a + \mathrm{i} \omega) t} \mathrm{d} t = \frac {\mathrm{e} ^ {(a - \mathrm{i} \omega) t} | _ {- \infty} ^ {0}}{a - \mathrm{i} \omega} - \frac {\mathrm{e} ^ {- (a + \mathrm{i} \omega) t} | _ {0} ^ {+ \infty}}{a + \mathrm{i} \omega} \\ = \frac {1}{a - \mathrm{i} \omega} + \frac {1}{a + \mathrm{i} \omega} = \frac {a + \mathrm{i} \omega + a - \mathrm{i} \omega}{a ^ {2} + \omega^ {2}} = \frac {2 a}{a ^ {2} + \omega^ {2}} \end{array}
$$

8. 试利用傅氏变换的性质求下列函数的傅氏变换.

$$
\begin{array}{r l}f _ {1} (t)&= \left\{ \right.\begin{array}{l l}E,&| t | <   2\\0,&| t | \geqslant 2\end{array}, \quad f _ {2} (t) = \left\{\begin{array}{l l}- E,&| t | <   1,\\0,&| t | \geqslant 1,\end{array}\right. \quad E > 0,\\f (t)&= 3 f _ {1} (t) + 4 f _ {2} (t);\end{array}\tag {1}
$$

$$
f (t) = \frac {\alpha^ {2}}{\alpha^ {2} + 4 (\pi t) ^ {2}}; \tag {2}
$$

$$
f (t) = \mathrm{e} ^ {- \frac {(\pi t) ^ {2}}{\alpha}}; \tag {3}
$$

(4) $f(t) = E\delta (t - t_0)$ ; 

(5) $(t - 2)f(-2t)$ ; 

(6) $f(2t - 5)$ . 

解 (1)

$$
\begin{array}{r l} F _ {1} (\omega) & = \mathcal {F} [ f _ {1} (t) ] = \int_ {- \infty} ^ {+ \infty} f _ {1} (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ & = \int_ {- 2} ^ {2} E \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = E \frac {\mathrm{e} ^ {- \mathrm{i} \omega t} | _ {- 2} ^ {2}}{- \mathrm{i} \omega} = 2 E \frac {\sin 2 \omega}{\omega} \\ F _ {2} (\omega) & = \mathcal {F} [ f _ {2} (t) ] = \int_ {- \infty} ^ {+ \infty} f _ {2} (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ & = - \int_ {- 1} ^ {1} E \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = - 2 E \frac {\sin \omega}{\omega} \\ F (\omega) & = 3 F _ {1} (\omega) + 4 F _ {2} (\omega) = \frac {2 E}{\omega} (3 \sin 2 \omega - 4 \sin \omega) \\ & f (t) = \frac {\alpha^ {2}}{\alpha^ {2} + 4 (\pi t) ^ {2}} \\ & F (\omega) = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \end{array}
$$

(2) 

$$
= \int_ {- \infty} ^ {+ \infty} \frac {\alpha^ {2}}{\alpha^ {2} + 4 \pi^ {2} t ^ {2}} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t
$$

利用留数理论计算上面积分.

设被积函数 $g(t) = \frac{\alpha^2}{\alpha^2 + 4\pi^2 t^2}\mathrm{e}^{-\mathrm{i}\omega t}$ ，将 $g(t)$ 扩充到复平面得

$$
g (z) = \frac {\alpha^ {2}}{\alpha^ {2} + 4 \pi^ {2} z ^ {2}} \mathrm{e} ^ {- \mathrm{i} \omega z} = \frac {\alpha^ {2}}{4 \pi^ {2}} \frac {1}{z ^ {2} + \frac {\alpha^ {2}}{4 \pi^ {2}}} \mathrm{e} ^ {- \mathrm{i} \omega z}
$$

$z = \pm \frac{\alpha}{2\pi}\mathrm{i}$ 为 $g(z)$ 的一阶极点. 不妨设 $\alpha > 0$ ，可知 $z = \frac{\alpha}{2\pi}\mathrm{i}$ 在上半平面. 于是

$$
\begin{array}{r l}F (\omega)&= \int_ {- \infty} ^ {+ \infty} g (t) \mathrm{d} t = 2 \pi \mathrm{iRes} \left[ g (z), \frac {\alpha}{2 \pi} \mathrm{i} \right]\\&= 2 \pi \mathrm{i} \lim _ {z \rightarrow \frac {\alpha}{2 \pi} \mathrm{i}} \frac {\alpha^ {2}}{4 \pi^ {2}} \left(z - \frac {\alpha}{2 \pi} \mathrm{i}\right) \frac {1}{z ^ {2} + \frac {\alpha^ {2}}{4 \pi^ {2}}} \mathrm{e} ^ {- \mathrm{i} \omega z}\\&= 2 \pi \mathrm{i} \lim _ {z \rightarrow \frac {\alpha}{2 \pi} \mathrm{i}} \frac {\alpha^ {2}}{4 \pi^ {2}} \frac {1}{z + \frac {\alpha}{2 \pi} \mathrm{i}} \mathrm{e} ^ {- \mathrm{i} \omega z}\\&= 2 \pi \mathrm{i} \frac {\alpha^ {2}}{4 \pi^ {2}} \frac {\mathrm{e} ^ {- \mathrm{i} \omega \frac {\alpha}{2 \pi} \mathrm{i}}}{\frac {\alpha}{\pi} \mathrm{i}} = \frac {\alpha}{2} \mathrm{e} ^ {\frac {\alpha \omega}{2 \pi}}.\end{array}
$$

(3) $f(t) = \mathrm{e}^{-\frac{(\pi t)^2}{\alpha}}, F(\omega) = \mathcal{F}[f(t)]$ . 令 $\beta = \frac{\pi^2}{\alpha}$ . 同教科书例7.2.3解法得

$$
F (\omega) = \mathrm{e} ^ {- \omega^ {2} / \frac {4 \pi^ {2}}{\alpha}} \sqrt {\frac {\pi}{\frac {\pi^ {2}}{\alpha}}} = \sqrt {\frac {\alpha}{\pi}} \mathrm{e} ^ {- \frac {\alpha \omega^ {2}}{4 \pi^ {2}}} (\alpha > 0)
$$

$$
f (t) = E \delta (t - t _ {0}). F (\omega) = \int_ {- \infty} ^ {+ \infty} E \delta (t - t _ {0}) e ^ {- i \omega t} d t = E e ^ {- i \omega t _ {0}}
$$

(5) $(t - 2)f(-2t) = tf(-2t) - 2f(-2t)$ . 令 $g(t) = f(-2t), G(\omega) = \mathcal{F}[g(t)]$ , 则 $G(\omega) = \frac{1}{2} F\left(-\frac{\omega}{2}\right)$ 

$$
\mathrm{i} (- \mathrm{i} t) g (t) = \mathrm{i} (- \mathrm{i} t) f (- 2 t) = t f (- 2 t)
$$

而

$$
t f (- 2 t) = \mathrm{i} (- \mathrm{i} t) f (- 2 t) = \mathrm{i} (- \mathrm{i} t) g (t)
$$

所以

$$
\mathcal {F} [ t f (- 2 t) ] = \mathrm{i} \mathcal {F} (- \mathrm{i} t) g (t) = \mathrm{i} G ^ {\prime} (\omega) = \frac {\mathrm{i}}{2} \frac {\mathrm{d} F \left(- \frac {\omega}{2}\right)}{\mathrm{d} \omega}
$$

故有

$$
\mathcal {F} [ (t - 2) f (- 2 t) ] = \mathcal {F} [ t f (- 2 t) ] - 2 \mathcal {F} [ f (- 2 t) ]
$$

$$
= \frac {\mathrm{i}}{2} \frac {\mathrm{d} F \left(- \frac {\omega}{2}\right)}{\mathrm{d} \omega} - F \left(- \frac {\omega}{2}\right)
$$

9. 利用能量积分公式, 求下列积分的值.

(1) $\int_{-\infty}^{+\infty}\frac{1 - \cos t}{t^2}\mathrm{d}t;$ (2) $\int_{-\infty}^{+\infty}\left(\frac{1 - \cos t}{t}\right)^2\mathrm{d}t;$ 

(3) $\int_{-\infty}^{+\infty}\frac{t^2}{(1 + t^2)^2}\mathrm{d}t;$ (4) $\int_{-\infty}^{+\infty}\frac{\sin^4t}{t^2}\mathrm{d}t.$ 

解 能量积分公式为

$$
\int_ {- \infty} ^ {+ \infty} [ f (t) ] ^ {2} \mathrm{d} t = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} | F (\omega) | ^ {2} \mathrm{d} \omega\tag{1}
$$

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {1 - \cos t}{t ^ {2}} \mathrm{d} t & = 2 \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} \frac {t}{2}}{t ^ {2}} \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \left(\frac {\sin x}{x}\right) ^ {2} \mathrm{d} x \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left| \mathcal {F} \left[ \frac {\sin x}{x} \right] \right| ^ {2} \mathrm{d} w. \end{array}\tag{*}
$$

$$
\begin{array}{r l} \mathcal {F} \left[ \frac {\sin x}{x} \right] & = \int_ {- \infty} ^ {+ \infty} \frac {\sin x}{x} \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x = 2 \int_ {0} ^ {+ \infty} \frac {\sin x \cos \omega x}{x} \mathrm{d} x \\ & = \int_ {0} ^ {+ \infty} \frac {\sin (1 + \omega) x + \sin (1 - \omega) x}{x} \mathrm{d} x \end{array}\tag{**}
$$

再根据教科书第138页中例5.3.8的结果，

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x} \mathrm{d} x = \frac {\pi}{2}
$$

得

$$
\int_ {0} ^ {+ \infty} \frac {\sin (1 + \omega) x}{x} \mathrm{d} x = \left\{ \begin{array}{c c} - \frac {\pi}{2}, & \omega <   - 1 \\ 0, & \omega = - 1 \\ \frac {\pi}{2}, & \omega > - 1 \end{array} \right.
$$

$$
\int_ {0} ^ {+ \infty} \frac {\sin (1 - \omega) x}{x} \mathrm{d} x = \left\{ \begin{array}{c c} - \frac {\pi}{2}, & \omega > 1 \\ 0, & \omega = 1 \\ \frac {\pi}{2}, & \omega <   1 \end{array} \right.
$$

所以由( $^{**}$ )式得

$$
\mathcal {F} \Big [ \frac {\sin x}{x} \Big ] = \left\{ \begin{array}{l l} \pi , & - 1 <   \omega <   1 \\ 0, & \text {其他} \end{array} \right.
$$

因此由 $(\ast)$ 式得

$$
\int_ {- \infty} ^ {+ \infty} \frac {1 - \cos t}{t ^ {2}} \mathrm{d} t = \frac {1}{2 \pi} \int_ {- 1} ^ {+ 1} \pi^ {2} \mathrm{d} \omega = \pi
$$

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \left(\frac {1 - \cos t}{t}\right) ^ {2} \mathrm{d} t & = \int_ {- \infty} ^ {+ \infty} \frac {4 \sin^ {4} \frac {t}{2}}{t ^ {2}} \mathrm{d} t = 2 \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {4} x}{x ^ {2}} \mathrm{d} x \\ & = 2 \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} x (1 - \cos^ {2} x)}{x ^ {2}} \mathrm{d} x \\ & = 2 \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} x - \left(\frac {1}{2} \sin 2 x\right) ^ {2}}{x ^ {2}} \mathrm{d} x \\ & = 2 \left[ \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} x}{x ^ {2}} \mathrm{d} x - \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} 2 x}{x ^ {2}} \mathrm{d} x \right] \\ & = 2 \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} x}{x ^ {2}} \mathrm{d} x - \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} t}{t ^ {2}} \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} x}{x ^ {2}} \mathrm{d} x \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} | \mathcal {F} [ \frac {\sin x}{x} ] | ^ {2} \mathrm{d} \omega = \frac {1}{2 \pi} \int_ {- 1} ^ {+ 1} \pi^ {2} \mathrm{d} \omega = \pi \end{array} \tag {2}\tag{3}
$$

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {t ^ {2}}{(1 + t ^ {2}) ^ {2}} \mathrm{d} t & = \int_ {- \infty} ^ {+ \infty} \frac {t ^ {2} + 1 - 1}{(1 + t ^ {2}) ^ {2}} \mathrm{d} t \\ & = \int_ {- \infty} ^ {+ \infty} \frac {1}{1 + t ^ {2}} \mathrm{d} t - \int_ {- \infty} ^ {+ \infty} \frac {1}{(1 + t ^ {2}) ^ {2}} \mathrm{d} t \end{array}
$$

$$
\int_ {- \infty} ^ {+ \infty} \frac {1}{1 + t ^ {2}} d t = \arctan t \left| _ {- \infty} ^ {+ \infty} = \frac {\pi}{2} - \left(- \frac {\pi}{2}\right) = \pi \right.
$$

$$
\int_ {- \infty} ^ {+ \infty} \frac {1}{(1 + t ^ {2}) ^ {2}} \mathrm{d} t = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left| \mathcal {F} \left[ \frac {1}{1 + t ^ {2}} \right] \right| ^ {2} \mathrm{d} \omega
$$

$$
\begin{array}{r l} \mathcal {F} \Big [ \frac {1}{1 + t ^ {2}} \Big ] & = \int_ {- \infty} ^ {+ \infty} \frac {1}{1 + t ^ {2}} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \frac {\cos \omega t}{1 + t ^ {2}} \mathrm{d} t \\ & = \operatorname{Re} \Bigg \{\int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{i} | \omega | t}}{1 + t ^ {2}} \mathrm{d} t \Bigg \} = \operatorname{Re} \Bigg \{2 \pi \mathrm{i} \operatorname{Res} \Big [ \frac {\mathrm{e} ^ {\mathrm{i} | \omega | z}}{1 + z ^ {2}}, \mathrm{i} \Big ] \Bigg \} \\ & = \operatorname{Re} \Bigg \{2 \pi \mathrm{i} \frac {\mathrm{e} ^ {- | \omega |}}{1 + \mathrm{i}} \Bigg \} = \operatorname{Re} \bigl \{(\pi \mathrm{i} + \pi) \mathrm{e} ^ {- | \omega |} \bigr \} = \pi \mathrm{e} ^ {- | \omega |} \end{array}
$$

(利用留数理论计算)

故

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {1}{(1 + t ^ {2}) ^ {2}} \mathrm{d} t & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \pi^ {2} \mathrm{e} ^ {- 2 | \omega |} \mathrm{d} \omega = \pi \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- 2 \omega} \mathrm{d} \omega \\ & = \pi \frac {\mathrm{e} ^ {- 2 \omega | _ {0} ^ {+ \infty}}}{- 2} = \frac {\pi}{2} \end{array}
$$

于是

$$
\int_ {- \infty} ^ {+ \infty} \frac {t ^ {2}}{(1 + t ^ {2}) ^ {2}} \mathrm{d} t = \pi - \frac {\pi}{2} = \frac {\pi}{2}
$$

$$
\begin{array}{r l} & {\int_ {- \infty} ^ {+ \infty} \frac {\sin^ {4} t}{t ^ {2}} \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} t - \frac {1}{4} \sin^ {2} 2 t}{t ^ {2}} \mathrm{d} t} \\ & {\qquad = \int_ {- \infty} ^ {+ \infty} \left(\frac {\sin t}{t}\right) ^ {2} \mathrm{d} t - \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \left(\frac {\sin x}{x}\right) ^ {2} \mathrm{d} x} \\ & {\qquad = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \left(\frac {\sin t}{t}\right) ^ {2} \mathrm{d} t = \frac {1}{2} \cdot \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left| \mathcal {F} \left[ \frac {\sin t}{t} \right] \right| ^ {2} \mathrm{d} \omega} \\ & {\qquad = \frac {1}{4 \pi} \int_ {- 1} ^ {1} \pi^ {2} \mathrm{d} \omega = \frac {\pi}{2}} \end{array}\tag{4}
$$

10. 求下列函数的傅氏变换.

(1) $f(t) = \mathrm{e}^{-at} u(t) \cdot \sin \omega_0 t, (a > 0);$ 

(2) $f(t) = \mathrm{e}^{-at} u(t) \cos \omega_0 t, (a > 0);$ 

(3) $f(t) = \mathrm{e}^{\mathrm{i}\omega_0t}u(t - t_0)$ . 

解

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a t} u (t) \sin \omega_ {0} t \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- a t} \frac {\mathrm{e} ^ {\mathrm{i} \omega_ {0} t} - \mathrm{e} ^ {- \mathrm{i} \omega_ {0} t}}{2 \mathrm{i}} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ & = \frac {1}{2 \mathrm{i}} \int_ {0} ^ {+ \infty} (\mathrm{e} ^ {- [ a + \mathrm{i} (\omega - \omega_ {0}) ] t} - \mathrm{e} ^ {- [ a + \mathrm{i} (\omega + \omega_ {0}) ] t}) \mathrm{d} t \\ & = \frac {1}{2 \mathrm{i}} \left(\frac {\mathrm{e} ^ {- [ a + \mathrm{i} (\omega - \omega_ {0}) ] t} | _ {0} ^ {+ \infty}}{- [ a + \mathrm{i} (\omega - \omega_ {0}) ]} - \frac {\mathrm{e} ^ {- [ a + \mathrm{i} (\omega + \omega_ {0}) ] t} | _ {0} ^ {+ \infty}}{- [ a + \mathrm{i} (\omega + \omega_ {0}) ]}\right) \\ & = \frac {1}{2 \mathrm{i}} \left(\frac {1}{a + \mathrm{i} (\omega - \omega_ {0})} - \frac {1}{a + \mathrm{i} (\omega + \omega_ {0})}\right) \\ & = \frac {1}{2 \mathrm{i}} \frac {2 \mathrm{i} \omega_ {0}}{(a + \mathrm{i} \omega) ^ {2} + \omega_ {0} ^ {2}} = \frac {\omega_ {0}}{(a + \mathrm{i} \omega) ^ {2} + \omega_ {0} ^ {2}} \end{array} \tag {1}
$$

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} e ^ {- a t} u (t) \cos \omega_ {0} t e ^ {- i \omega t} d t \\ & = \int_ {0} ^ {+ \infty} e ^ {- a t} \frac {e ^ {i \omega_ {0} t} + e ^ {- i \omega_ {0} t}}{2} e ^ {- i \omega t} d t \\ & = \frac {1}{2} \int_ {0} ^ {+ \infty} (e ^ {- [ a + i (\omega - \omega_ {0}) ] t} + e ^ {- [ a + i (\omega + \omega_ {0}) ] t}) d t \\ & = \frac {1}{2} \left(\frac {1}{a + i (\omega - \omega_ {0})} + \frac {1}{a + i (\omega - \omega_ {0})}\right) \\ & = \frac {a + i \omega}{(a + i \omega) ^ {2} + \omega_ {0} ^ {2}} \end{array} \tag {2}
$$

(3) 根据位移性质，

$$
\mathcal {F} [ u (t - t _ {0}) ] = \mathrm{e} ^ {- \mathrm{i} \omega t _ {0}} \mathcal {F} [ u (t) ] = \mathrm{e} ^ {- \mathrm{i} \omega t _ {0}} \left[ \frac {1}{\mathrm{i} \omega} + \pi \delta (\omega) \right]
$$

再根据像函数的位移性质

$$
\begin{array}{r l} \mathcal {F} [ \mathrm{e} ^ {\mathrm{i} \omega_ {0} t} u (t - t _ {0}) ] & = \mathrm{e} ^ {- \mathrm{i} (\omega - \omega_ {0}) t _ {0}} \left[ \frac {1}{\mathrm{i} (\omega - \omega_ {0})} + \pi \delta (\omega - \omega_ {0}) \right] \\ & = \frac {\mathrm{e} ^ {- \mathrm{i} (\omega - \omega_ {0}) t _ {0}}}{\mathrm{i} (\omega - \omega_ {0})} + \pi \delta (\omega - \omega_ {0}) \end{array}
$$

11. 求下列函数 $f_{1}(t)$ 与 $f_{2}(t)$ 的卷积.

(1) $f_{1}(t) = u(t), f_{2}(t) = \mathrm{e}^{-at}u(t)$ ; 

(2) $f_{1}(t) = \mathrm{e}^{-at}u(t), f_{2}(t) = \sin t \cdot u(t)$ ; 

(3) $f_{1}(t) = \mathrm{e}^{-t}u(t), f_{2}(t) = \left\{ \begin{array}{ll}\sin t, & 0 < t < \frac{\pi}{2}\\ 0, & \text{其他} \end{array} \right.$ 

解

$$
f _ {1} (t) * f _ {2} (t) = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau
$$

$$
\begin{array}{r l} f _ {1} (t) * f _ {2} (t) & = \int_ {- \infty} ^ {+ \infty} u (\tau) \mathrm{e} ^ {- a (t - \tau)} u (t - \tau) \mathrm{d} \tau = \int_ {0} ^ {t} \mathrm{e} ^ {- a (t - \tau)} \mathrm{d} \tau \\ & = \mathrm{e} ^ {- a t} \int_ {0} ^ {t} \mathrm{e} ^ {a \tau} \mathrm{d} \tau = \mathrm{e} ^ {- a t} \frac {\mathrm{e} ^ {a t} - 1}{a} = \frac {1}{a} (1 - \mathrm{e} ^ {- a t}) \end{array}
$$

$$
\begin{array}{r l} f _ {1} (t) * f _ {2} (t) & = \int_ {- \infty} ^ {+ \infty} e ^ {- a \tau} u (\tau) \sin (t - \tau) u (t - \tau) d \tau \\ & = \int_ {0} ^ {t} e ^ {- a \tau} \sin (t - \tau) d \tau = \int_ {0} ^ {t} e ^ {- a \tau} \frac {e ^ {i (t - \tau)} - e ^ {- i (t - \tau)}}{2 i} d \tau \\ & = \frac {1}{2 i} \int_ {0} ^ {t} [ e ^ {- (a + i) \tau} e ^ {i t} - e ^ {- (a - i) \tau} e ^ {- i t} ] d \tau \\ & = \frac {1}{2 i} \left[ e ^ {i t} \frac {e ^ {- (a + i) \tau} | _ {0}}{- (a + i)} - e ^ {- i t} \frac {e ^ {- (a - i) \tau} | _ {0}}{- (a - i)} \right] \\ & = \frac {1}{2 i} \left(\frac {e ^ {i t} - e ^ {- a t}}{a + i} - \frac {e ^ {- i t} - e ^ {- a t}}{a - i}\right) \\ & = \frac {1}{2 i} \frac {(e ^ {i t} - e ^ {- a t}) (a - i) - (e ^ {- i t} - e ^ {- a t}) (a + i)}{a ^ {2} + 1} \\ & = \frac {1}{2 i} \frac {a e ^ {i t} - a e ^ {- a t} - i e ^ {i t} + i e ^ {- a t} - a e ^ {- i t} + a e ^ {- a t} - i e ^ {- i t} + i e ^ {- a t}}{a ^ {2} + 1} \\ & = \frac {e ^ {- a t} + \frac {a (e ^ {i t} - e ^ {- i t})}{2 i} - \frac {i (e ^ {i t} + e ^ {- i t})}{2 i}}{a ^ {2} + 1} \\ & = \frac {a \sin t - \cos t + e ^ {- a t}}{a ^ {2} + 1} \end{array} \tag {2}
$$

$$
\begin{array}{r l} f _ {1} (t) * f _ {2} (t) & = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \tau} u (\tau) \sin (t - \tau) \mathrm{d} \tau \\ & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- \tau} \sin (t - \tau) \mathrm{d} \tau \end{array}\tag{*}
$$

当 $0 < t < \frac{\pi}{2}$ 时， $(*)$ 式为

$$
\begin{array}{r l} f _ {1} (t) * f _ {2} (t) & = \int_ {0} ^ {t} \mathrm{e} ^ {- \tau} \sin (t - \tau) \mathrm{d} \tau = \int_ {0} ^ {t} \mathrm{e} ^ {- \tau} \frac {\mathrm{e} ^ {\mathrm{i} (t - \tau)} - \mathrm{e} ^ {- \mathrm{i} (t - \tau)}}{2 \mathrm{i}} \mathrm{d} \tau \\ & = \frac {1}{2 \mathrm{i}} \left[ \mathrm{e} ^ {\mathrm{i} t} \int_ {0} ^ {t} \mathrm{e} ^ {- (1 + \mathrm{i}) \tau} \mathrm{d} \tau - \mathrm{e} ^ {- \mathrm{i} t} \int_ {0} ^ {t} \mathrm{e} ^ {- (1 - \mathrm{i}) \tau} \mathrm{d} \tau \right] \\ & = \frac {1}{2 \mathrm{i}} \left[ \mathrm{e} ^ {\mathrm{i} t} \frac {\mathrm{e} ^ {- (1 + \mathrm{i}) \tau} | _ {0} ^ {t}}{- (1 + \mathrm{i})} - \mathrm{e} ^ {- \mathrm{i} t} \frac {\mathrm{e} ^ {- (1 - \mathrm{i}) \tau} | _ {0} ^ {t}}{- (1 - \mathrm{i})} \right] \\ & = \frac {1}{2 \mathrm{i}} \left[ \mathrm{e} ^ {\mathrm{i} t} \frac {\mathrm{e} ^ {- (1 + \mathrm{i}) t} - 1}{- (1 + \mathrm{i})} - \mathrm{e} ^ {- \mathrm{i} t} \frac {\mathrm{e} ^ {- (1 - \mathrm{i}) t} - 1}{- (1 - \mathrm{i})} \right] \\ & = \frac {1}{2 \mathrm{i}} \left(\frac {\mathrm{e} ^ {\mathrm{i} t} - \mathrm{e} ^ {- t}}{1 + \mathrm{i}} + \frac {\mathrm{e} ^ {- t} - \mathrm{e} ^ {- \mathrm{i} t}}{1 - \mathrm{i}}\right) \\ & = \frac {1}{2 \mathrm{i}} \cdot \frac {\mathrm{e} ^ {\mathrm{i} t} - \mathrm{e} ^ {- t} - \mathrm{i} \mathrm{e} ^ {\mathrm{i} t} + \mathrm{i} \mathrm{e} ^ {- t} + \mathrm{e} ^ {- t} - \mathrm{e} ^ {- \mathrm{i} t} + \mathrm{i} \mathrm{e} ^ {- t} - \mathrm{i} \mathrm{e} ^ {- \mathrm{i} t}}{2} \\ & = \frac {1}{2} \left(\frac {\mathrm{e} ^ {\mathrm{i} t} - \mathrm{e} ^ {- \mathrm{i} t}}{2 \mathrm{i}} - \frac {\mathrm{i} (\mathrm{e} ^ {\mathrm{i} t} + \mathrm{e} ^ {- \mathrm{i} t})}{2 \mathrm{i}} + \frac {2 \mathrm{i} \mathrm{e} ^ {- t}}{2 \mathrm{i}}\right) \\ & = \frac {1}{2} (\sin t - \cos t + \mathrm{e} ^ {- t}) \end{array}
$$

当 $t > \frac{\pi}{2}$ 时， $(*)$ 式为

$$
\begin{array}{l} f _ {1} (t) * f _ {2} (t) = \int_ {t - \frac {\pi}{2}} ^ {t} \mathrm{e} ^ {- \tau} \sin (t - \tau) \mathrm{d} \tau \\ = \frac {1}{2 \mathrm{i}} \left[ \mathrm{e} ^ {\mathrm{i} t} \frac {\mathrm{e} ^ {- (1 + \mathrm{i}) \tau} \Big | _ {t - \frac {\pi}{2}} ^ {t}}{- (1 + \mathrm{i})} - \mathrm{e} ^ {- \mathrm{i} t} \frac {\mathrm{e} ^ {- (1 - \mathrm{i}) \tau} \Big | _ {t - \frac {\pi}{2}} ^ {t}}{- (1 - \mathrm{i})} \right] \\ = \frac {1}{2 \mathrm{i}} \left[ \mathrm{e} ^ {\mathrm{i} t} \frac {\mathrm{e} ^ {- (1 + \mathrm{i}) (t - \frac {\pi}{2})} - \mathrm{e} ^ {- (1 + \mathrm{i}) t}}{1 + \mathrm{i}} + \mathrm{e} ^ {- \mathrm{i} t} \frac {\mathrm{e} ^ {- (1 - \mathrm{i}) t} - \mathrm{e} ^ {- (1 - \mathrm{i}) (t - \frac {\pi}{2})}}{1 - \mathrm{i}} \right] \\ = \frac {1}{2 \mathrm{i}} \mathrm{e} ^ {- t} \left(\frac {\mathrm{ie} ^ {\frac {\pi}{2}} - 1}{1 + \mathrm{i}} + \frac {1 + \mathrm{ie} ^ {\frac {\pi}{2}}}{1 - \mathrm{i}}\right) \\ = \frac {\mathrm{e} ^ {- t}}{2 \mathrm{i}}. \frac {\mathrm{ie} ^ {\frac {\pi}{2}} - 1 + \mathrm{e} ^ {\frac {\pi}{2}} + \mathrm{i} + 1 + \mathrm{ie} ^ {\frac {\pi}{2}} + \mathrm{i} - \mathrm{e} ^ {\frac {\pi}{2}}}{2} \\ = \frac {\mathrm{e} ^ {- t}}{2} (1 + \mathrm{e} ^ {\frac {\pi}{2}}) \end{array}
$$

当 t<0 时， $(*)$ 式为 0.

故有

$f_{1}(t)*f_{2}(t) = \left\{ \begin{array}{ll}0, & \text{当} t < 0 \text{时}\\ \frac{1}{2} (\sin t - \cos t + \mathrm{e}^{-t}), & \text{当} 0 <   t <   \frac{\pi}{2}\text{时}\\ \frac{\mathrm{e}^{-t}}{2} (1 + \mathrm{e}^{\frac{\pi}{2}}), & \text{当} t > \frac{\pi}{2}\text{时} \end{array} \right.$ 

## B 类

1. 求下列函数的傅里叶变换.

(1) $f(t)=\begin{cases}0,&t<0,\\e^{-t}\sin t,&t\geqslant0.\end{cases}$ 

(2) $f(t) = \begin{cases} 0, & -\infty < t < -1 \\ -1, & -1 \leqslant t < 0, \\ 1, & 0 \leqslant t < 1, \\ 0, & 1 \leqslant t < +\infty. \end{cases}$ 

解

(1) $F(\omega) = \mathcal{F}[f(t)] = \int_{-\infty}^{+\infty} f(t) e^{-i\omega t} dt = \int_{0}^{+\infty} e^{-t} \sin t e^{-i\omega t} dt$ $= \frac{1}{2i} \int_{0}^{+\infty} (e^{-t + it - i\omega t} - e^{-t - it - i\omega t}) dt$ $= \frac{1}{2i} \left( \frac{e^{-(1 - i + i\omega)t} |_{0}^{+\infty}}{-1 + i - i\omega} - \frac{e^{-(1 + i + i\omega)t} |_{0}^{+\infty}}{-1 - i - i\omega} \right)$ $= \frac{1}{2i} \left( \frac{1}{1 - i + i\omega} - \frac{1}{1 + i + i\omega} \right) = \frac{1}{2i} \frac{2i}{(1 + i\omega)^2 + 1}$ $= \frac{1}{2 - \omega^2 + 2i\omega} = \frac{2 - \omega^2 - 2i\omega}{4 + \omega^4}$ 

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- i \omega t} d t = \int_ {- 1} ^ {0} - 1 \cdot e ^ {- i \omega t} d t + \int_ {0} ^ {1} 1 \cdot e ^ {- i \omega t} d t \\ & = \frac {e ^ {- i \omega t} | _ {- 1} ^ {0}}{i \omega} + \frac {e ^ {- i \omega t} | _ {0} ^ {1}}{- i \omega} = \frac {1 - e ^ {i \omega} - e ^ {- i \omega} + 1}{i \omega} = \frac {2 i}{\omega} (1 - \cos \omega) \end{array} \tag {2}
$$

2. 求下列函数的傅里叶变换，并推证下列积分结果.

(1) $f(t) = \begin{cases} 1 - t^2, & |t| < 1 \\ 0, & |t| > 1 \end{cases}$ , 证明:

$$
\int_ {0} ^ {+ \infty} \frac {t \cos t - \sin t}{t ^ {3}} \cos \frac {t}{2} d t = - \frac {3}{1 6} \pi
$$

(2) $f(t) = \mathrm{e}^{-\alpha |t|}(\alpha >0)$ , 证明:

$$
\int_ {0} ^ {+ \infty} \frac {\cos \omega t}{\alpha^ {2} + \omega^ {2}} d \omega = \frac {\pi}{2 \alpha} e ^ {- \alpha | t |}
$$

解

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \int_ {- 1} ^ {1} (1 - t ^ {2}) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ & = 2 \int_ {0} ^ {1} (1 - t ^ {2}) \cos \omega t \mathrm{d} t = 2 \left[ \int_ {0} ^ {1} \cos \omega t \mathrm{d} t - \int_ {0} ^ {1} t ^ {2} \cos \omega t \mathrm{d} t \right] \end{array}
$$

$$
\begin{array}{l} = 2 \left[ \frac {\sin \omega t}{\omega} \Big | _ {0} ^ {1} - \left(\frac {t ^ {2} \sin \omega t}{\omega} \Big | _ {0} ^ {1} - \int_ {0} ^ {1} 2 t \frac {\sin \omega t}{\omega} \mathrm{d} t\right) \right] \\ = 2 \left[ \frac {\sin \omega t}{\omega} - \left(\frac {t ^ {2} \sin \omega t}{\omega} + \frac {2 t \cos \omega t}{\omega^ {2}} - \frac {2 \sin \omega t}{\omega^ {3}}\right) \right] _ {0} ^ {1} \\ = \frac {4 (\sin \omega - \omega \cos \omega)}{\omega^ {3}} \end{array}
$$

$f(t)$ 的积分表达式为

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {i \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {4 (\sin \omega - \omega \cos \omega)}{\omega^ {3}} (\cos \omega t + i \sin \omega t) d \omega \\ & = \frac {4}{\pi} \int_ {0} ^ {+ \infty} \frac {(\sin \omega - \omega \cos \omega)}{\omega^ {3}} \cos \omega t d \omega \end{array}
$$

当 $t = \frac{1}{2}$ 时，令 $\omega = t$ 得

$$
\int_ {0} ^ {+ \infty} \frac {t \cos t - \sin t}{t ^ {3}} \cos \frac {t}{2} d t = - \frac {\pi}{4} \left(1 - \frac {1}{2 ^ {2}}\right) = - \frac {3 \pi}{1 6}
$$

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} e ^ {- \alpha | t |} e ^ {- i \omega t} d t \\ & = 2 \int_ {0} ^ {+ \infty} e ^ {- \alpha t} \cos \omega t d t = 2 \int_ {0} ^ {+ \infty} e ^ {- \alpha t} \frac {e ^ {i \omega t} + e ^ {- i \omega t}}{2} d t \\ & = \int_ {0} ^ {+ \infty} [ e ^ {- (\alpha - i \omega) t} + e ^ {- (\alpha + i \omega) t} ] d t = \frac {e ^ {- (\alpha - i \omega) t} | _ {0} ^ {+ \infty}}{- (\alpha - i \omega)} + \frac {e ^ {- (\alpha + i \omega) t} | _ {0} ^ {+ \infty}}{- (\alpha + i \omega)} \\ & = \frac {1}{\alpha - i \omega} + \frac {1}{\alpha + i \omega} = \frac {2 \alpha}{\alpha^ {2} + \omega^ {2}} \end{array} \tag {2}
$$

$f(t)$ 的积分表达式为

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {2 \alpha}{\alpha^ {2} + \omega^ {2}} (\cos \omega t + \mathrm{i} \sin \omega t) \mathrm{d} \omega \\ & = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\alpha}{\alpha^ {2} + \omega^ {2}} \cos \omega t \mathrm{d} \omega \end{array}
$$

即

$$
\int_ {0} ^ {+ \infty} \frac {\cos \omega t}{\alpha^ {2} + \omega^ {2}} d \omega = \frac {\pi}{2 \alpha} e ^ {- \alpha | t |}
$$

3. 设 $\varphi_{\lambda}(t) = \frac{1}{\pi t^2 + \lambda^2} (\lambda > 0)$ , 证明:

$$
\lim _ {\lambda \to 0} \varphi_ {\lambda} (t) \stackrel {\text {弱}} {=} \delta (t) (- \infty <   t <   \infty)
$$

证 由弱收敛的定义

$$
\begin{array}{r l} & {\forall f (t) \in C (- \infty , + \infty)} \\ & {\lim _ {\lambda \to 0} \int_ {- \infty} ^ {+ \infty} \varphi_ {\lambda} (t) f (t) \mathrm{d} t = \lim _ {\lambda \to 0} \int_ {- \infty} ^ {+ \infty} \frac {1}{\pi} \frac {\lambda}{t ^ {2} + \lambda^ {2}} f (t) \mathrm{d} t} \\ & {u = \frac {t}{\lambda} = \lim _ {\lambda \to 0} \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {\lambda^ {2}}{\lambda^ {2} u ^ {2} + \lambda^ {2}} f (\lambda u) \mathrm{d} u} \\ & {= \lim _ {\lambda \to 0} \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {1}{u ^ {2} + 1} f (\lambda u) \mathrm{d} u} \end{array}\tag{*}
$$

由积分中值定理， $\exists \xi \in (-\infty , + \infty), (*)$ 式为

$$
\begin{array}{l}= \lim _ {\lambda \rightarrow 0} f (\lambda \xi) \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {1}{1 + u ^ {2}} d u = \lim _ {\lambda \rightarrow 0} f (\lambda \xi) \frac {1}{\pi} \arctan u | _ {- \infty} ^ {+ \infty}\\= \lim _ {\lambda \rightarrow 0} f (\lambda \xi) \frac {1}{\pi} \left(\frac {\pi}{2} + \frac {\pi}{2}\right) = \lim _ {\lambda \rightarrow 0} f (\lambda \xi) = f (0) = \int_ {- \infty} ^ {+ \infty} \delta (t) f (t) d t\end{array}
$$

因此 $\varphi_{\lambda}(t)\stackrel{\text{弱}}{=} \delta(t)$ .

4. 设

$$
\varphi_ {\lambda} (t) = \left\{ \begin{array}{l l} (\lambda r) ^ {- 1} \exp \left(\frac {- t ^ {2}}{\lambda^ {2} - t ^ {2}}\right), & | t | <   \lambda \\ 0, & | t | \geqslant \lambda \end{array} \right.
$$

其中

$$
r = \int_ {- 1} ^ {1} \exp \left(\frac {- t ^ {2}}{1 - t ^ {2}}\right) \mathrm{d} t
$$

证明

$$
\begin{array}{r l} & {\underset {\lambda \to 0} {\lim} \varphi_ {\lambda} (t) \overset {\text {弱}} {=} \delta (t) (- \infty <   t <   \infty)} \\ & {\forall f (t) \in C (- \infty , + \infty),} \\ & {\underset {\lambda \to 0} {\lim} \int_ {- \infty} ^ {+ \infty} \varphi_ {\lambda} (t) f (t) \mathrm{d} t = \underset {\lambda \to 0} {\lim} \int_ {- \lambda} ^ {\lambda} (\lambda r) ^ {- 1} \exp \Bigl (\frac {- t ^ {2}}{\lambda^ {2} - t ^ {2}} \Bigr) f (t) \mathrm{d} t} \\ & {u = \frac {t}{\lambda} \overset {=} {\underset {\lambda \to 0} {\lim}} \int_ {- 1} ^ {1} (\lambda r) ^ {- 1} \exp \Bigl (\frac {- u ^ {2}}{1 - u ^ {2}} \Bigr) f (u \lambda) \lambda \mathrm{d} u} \\ & {= \underset {\lambda \to 0} {\lim} r ^ {- 1} \int_ {- 1} ^ {1} \exp \frac {- u ^ {2}}{1 - u ^ {2}} f (u \lambda) \mathrm{d} u} \end{array}
$$

( * * ) 

$$
\begin{array}{r l} & {\text {由积分中值定理}, \text {存在} \xi \in (- 1, 1) \text {使} (\ast \ast) \text {式为}} \\ & {\qquad = \lim _ {\lambda \to 0} f (\lambda \xi) \left(\int_ {- 1} ^ {1} \exp \left(\frac {- t ^ {2}}{1 - t ^ {2}}\right) \mathrm{d} t\right) ^ {- 1} \int_ {- 1} ^ {1} \exp \left(\frac {- u ^ {2}}{1 - u ^ {2}}\right) \mathrm{d} u} \\ & {\qquad = \lim _ {\lambda \to 0} f (\lambda \xi) = f (0) = \int_ {- \infty} ^ {+ \infty} \delta (t) f (t) \mathrm{d} t} \end{array}
$$

因此有 $\lim_{\lambda\to0}\varphi_{\lambda}(t)\stackrel{\text{弱}}{=} \delta(t)$ .

5. 设 $f(t)$ 在 $(- \infty, \infty)$ 上连续可微，求证

$$
f (t) \delta^ {\prime} (t - t _ {0}) = f (t _ {0}) \delta^ {\prime} (t - t _ {0}) - f ^ {\prime} (t _ {0}) \delta (t - t _ {0}) (- \infty <   t <   \infty)
$$

证 由 $\delta(t)$ 导数的定义(7.10)式，

$\forall \varphi(t) \in C'(-\infty, +\infty)$ (即在 $(- \infty, + \infty)$ 上连续可微).

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} f (t) \delta^ {\prime} (t - t _ {0}) \varphi (t) \mathrm{d} t & = - \int_ {- \infty} ^ {+ \infty} \delta (t - t _ {0}) (f (t) \varphi (t)) ^ {\prime} \mathrm{d} t \\ & = - \int_ {- \infty} ^ {+ \infty} \delta (t - t _ {0}) f ^ {\prime} (t) \varphi (t) \mathrm{d} t - \int_ {- \infty} ^ {+ \infty} \delta (t - t _ {0}) f (t) \varphi^ {\prime} (t) \mathrm{d} t \\ & = - f ^ {\prime} (t _ {0}) \varphi (t _ {0}) - f (t _ {0}) \varphi^ {\prime} (t _ {0}) \\ & = - f ^ {\prime} (t _ {0}) \int_ {- \infty} ^ {+ \infty} \varphi (t) \delta (t - t _ {0}) \mathrm{d} t + f (t _ {0}) \int_ {- \infty} ^ {+ \infty} \varphi (t) \delta^ {\prime} (t - t _ {0}) \mathrm{d} t \\ & = \int_ {- \infty} ^ {+ \infty} \varphi (t) [ f (t _ {0}) \delta^ {\prime} (t - t _ {0}) - f ^ {\prime} (t _ {0}) \delta (t - t _ {0}) ] \mathrm{d} t \end{array}
$$

于是

$$
f (t) \delta^ {\prime} (t - t _ {0}) = f (t _ {0}) \delta^ {\prime} (t - t _ {0}) - f ^ {\prime} (t _ {0}) \delta (t - t _ {0})
$$

6. 对于实常数 $a(\neq 0)$ , 求证:

$$
\delta^ {(n)} (a t) = a ^ {- n} \mid a \mid^ {- 1} \delta^ {(n)} (t)
$$

证 $\forall f(t)$ 在 $(-\infty, +\infty)$ 上 $n$ 次连续可微.

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (a t) f (t) \mathrm{d} t & \xlongequal {x = a t} \int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (x) f \left(\frac {x}{a}\right) \frac {\mathrm{d} x}{a} \quad (a > 0) \\ & = (- 1) ^ {n} \frac {1}{a} \int_ {- \infty} ^ {+ \infty} \delta (x) f ^ {(n)} \left(\frac {x}{a}\right) \mathrm{d} x \\ & = (- 1) ^ {n} \frac {1}{a} \cdot \frac {1}{a ^ {n}} f ^ {(n)} (0) = \frac {1}{a} \frac {1}{a ^ {n}} \int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (t) f (t) \mathrm{d} t \end{array}
$$

因此得，当 $a > 0$ 时，

$$
\delta^ {(n)} (a t) = a ^ {- n} a ^ {- 1} \delta^ {(n)} (t)
$$

当 $a < 0$ 时，

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (a t) f (t) \mathrm{d} t & = - \int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (x) f \left(\frac {x}{a}\right) \frac {\mathrm{d} x}{a} \\ & = - (- 1) ^ {n} \frac {1}{a} \frac {1}{a ^ {n}} f ^ {n} (0) = - \frac {1}{a} \frac {1}{a ^ {n}} \int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (t) f (t) \mathrm{d} t \end{array}
$$

总之当 $a \neq 0$ 时，

$$
\delta^ {(n)} (a t) = a ^ {- n} \mid a \mid^ {- 1} \delta^ {(n)} (t)
$$

7. 求证

$$
\int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (t) \mathrm{d} t = 0 \quad (n = 1, 2, 3, \dots)
$$

证 由定义7.12对任意在 $(-\infty, +\infty)$ 上 $n$ 次连续可微的函数 $f(t)$ ,

$$
\int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (t) f (t) \mathrm{d} t = (- 1) ^ {n} f ^ {(n)} (0)
$$

特别取 $f(t)\equiv 1$ ，即得

$$
\int_ {- \infty} ^ {+ \infty} \delta^ {(n)} (t) \mathrm{d} t = 0
$$

8. 已知某函数 $f(t)$ 的傅氏变换为

$$
F (\omega) = \mathcal {F} [ f (t) ] = \frac {\sin \omega}{\omega}
$$

求该函数 $f(t)$ .

解

$$
\begin{array}{l} f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\sin \omega}{\omega} (\cos \omega t + \mathrm{i} \sin \omega t) \mathrm{d} \omega \\ = \frac {1}{2 \pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega}{\omega} \cos \omega t \mathrm{d} \omega = \frac {1}{2 \pi} \int_ {0} ^ {+ \infty} \frac {\sin (1 + t) \omega + \sin (1 - t) \omega}{\omega} \mathrm{d} \omega \\ = \frac {1}{2 \pi} \int_ {0} ^ {+ \infty} \frac {\sin (1 + t) \omega}{\omega} \mathrm{d} \omega + \frac {1}{2 \pi} \int_ {0} ^ {+ \infty} \frac {\sin (1 - t) \omega}{\omega} \mathrm{d} \omega \end{array}\tag{*}
$$

由教科书例5.3.8知道狄利克雷积分 $\int_0^{+\infty}\frac{\sin x}{x}\mathrm{d}x = \frac{\pi}{2}$ 得：

当 $u > 0$ 时，

$$
\int_ {0} ^ {+ \infty} \frac {\sin u \omega}{\omega} \mathrm{d} \omega = \int_ {0} ^ {+ \infty} \frac {\sin u \omega}{u \omega} \mathrm{d} u \omega = \int_ {0} ^ {+ \infty} \frac {\sin x}{x} \mathrm{d} x = \frac {\pi}{2}
$$

当 $u < 0$ 时，

$$
\int_ {0} ^ {+ \infty} \frac {\sin u \omega}{\omega} d \omega = - \int_ {0} ^ {+ \infty} \frac {\sin (- u) \omega}{\omega} d \omega = - \frac {\pi}{2}
$$

当 $u = 0$ 时，

$\int_{0}^{+\infty}\frac{\sin u\omega}{\omega}d\omega=0$ ，所以由 $(*)$ 式有

$$
f (t) = \left\{ \begin{array}{l l} \frac {1}{2}, & | t | <   1 \\ \frac {1}{4}, & | t | = 1 \\ 0, & | t | > 1 \end{array} \right.
$$

9. 证明: 如果 $\mathcal{F}[\mathrm{e}^{\mathrm{i}\varphi(t)}] = F(\omega)$ , 其中 $\varphi(t)$ 为一实函数, 则

$$
\mathcal {F} [ \cos \varphi (t) ] = \frac {1}{2} [ F (\omega) + \overline {{F (- \omega)}} ]
$$

$$
\mathcal {F} [ \sin \varphi (t) ] = \frac {1}{2 \mathrm{i}} [ F (\omega) - \overline {{F (- \omega)}} ]
$$

其中 $\overline{F(-\omega)}$ 为 $F(-\omega)$ 的共轭函数.

证 因为

$$
\begin{array}{l} \mathrm{e} ^ {\mathrm{i} \varphi (t)} = \cos \varphi (t) + \mathrm{i} \sin \varphi (t) \\ \mathrm{e} ^ {- \mathrm{i} \varphi (t)} = \cos \varphi (t) - \mathrm{i} \sin \varphi (t) \end{array}
$$

所以

$$
\cos \varphi (t) = \frac {\mathrm{e} ^ {\mathrm{i} \varphi (t)} + \mathrm{e} ^ {- \mathrm{i} \varphi (t)}}{2}\tag{*}
$$

$$
\sin \varphi (t) = \frac {\mathrm{e} ^ {\mathrm{i} \varphi (t)} - \mathrm{e} ^ {- \mathrm{i} \varphi (t)}}{2 \mathrm{i}}.\tag{* *}
$$

但

$$
\begin{array}{r l} \mathcal {F} [ \mathrm{e} ^ {- \mathrm{i} \varphi (t)} ] & = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \mathrm{i} \varphi (t)} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \overline {{\int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{i} \varphi (t)} \mathrm{e} ^ {- \mathrm{i} (- \omega) t} \mathrm{d} t}} \\ & = \overline {{F (- \omega)}} \end{array}
$$

由本题 $(\ast)$ 、 $(\ast \ast)$ 式得

$$
\begin{array}{r l} \mathcal {F} [ \cos \varphi (t) ] & = \frac {1}{2} \left\{\mathcal {F} [ e ^ {i \varphi (t)} ] + \mathcal {F} [ e ^ {- i \varphi (t)} ] \right\} \\ & = \frac {1}{2} [ F (\omega) + \overline {{F (- \omega)}} ] \end{array}
$$

$$
\begin{array}{r l} \mathcal {F} [ \sin \varphi (t) ] & = \frac {1}{2 \mathrm{i}} \left\{\mathcal {F} [ \mathrm{e} ^ {\mathrm{i} \varphi (t)} ] - \mathcal {F} [ \mathrm{e} ^ {- \mathrm{i} \varphi (t)} ] \right\} \\ & = \frac {1}{2 \mathrm{i}} [ F (\omega) - \overline {{F (- \omega)}} ] \end{array}
$$

10. 已知 $F(\omega) = \mathcal{F}[f(t)]$ ，证明（翻转性质）：

$$
F (- \omega) = \mathcal {F} [ f (- t) ]
$$

证

$$
\begin{array}{r l} F (- \omega) & = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{i} (- \omega) t} \mathrm{d} t = \int_ {+ \infty} ^ {- \infty} f (- t) \mathrm{e} ^ {- \mathrm{i} (- \omega) (- t)} \mathrm{d} (- t) \\ & = \int_ {- \infty} ^ {+ \infty} f (- t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \mathcal {F} [ f (- t) ] \end{array}
$$

11. 利用对称性求下列函数所对应的 $f(t)$ .

(1) $F(\omega) = u(\omega + \omega_0) - u(\omega - \omega_0)$ ; 

(2) $F(\omega)=\left\{\begin{aligned}\omega_{0}/\pi,\quad&|\omega|<\omega_{0},\\ 0,\quad& 其他.\end{aligned}\right.$ 

解 由对称性质(7.28)式有

(1) 

$$
\begin{array}{c} \mathcal {F} [ F (t) ] = 2 \pi f (- \omega) \\ F (t) = u (t + \omega_ {0}) - u (t - \omega_ {0}) \\ \mathcal {F} [ u (t) ] = \frac {1}{\mathrm{i} \omega} + \pi \delta (\omega) \end{array}
$$

因此结合位移性质

$$
\begin{array}{r l} \mathcal {F} [ F (t) ] & = \mathrm{e} ^ {\mathrm{i} \omega_ {0} \omega} \left[ \frac {1}{\mathrm{i} \omega} + \pi \delta (\omega) \right] - \mathrm{e} ^ {- \mathrm{i} \omega_ {0} \omega} \left[ \frac {1}{\mathrm{i} \omega} + \pi \delta (\omega) \right] \\ & = (\mathrm{e} ^ {\mathrm{i} \omega_ {0} \omega} - \mathrm{e} ^ {- \mathrm{i} \omega_ {0} \omega}) \left[ \frac {1}{\mathrm{i} \omega} + \pi \delta (\omega) \right] \\ & = 2 \mathrm{i} \sin \omega_ {0} \omega \left[ \frac {1}{\mathrm{i} \omega} + \pi \delta (\omega) \right] \end{array}
$$

$$
\begin{array}{l} = \frac {2 \sin \omega_ {0} \omega}{\omega} + 2 \pi \mathrm{i} \sin \omega_ {0} \omega \delta (\omega) \\ = \frac {2 \sin \omega_ {0} \omega}{\omega} + 2 \pi \mathrm{i} \sin (\omega_ {0} \cdot 0) \delta (\omega) \\ = \frac {2 \sin \omega_ {0} \omega}{\omega} \end{array}
$$

所以

$$
2 \pi f (- \omega) = \frac {2 \sin \omega_ {0} \omega}{\omega}
$$

因此

$$
f (t) = \frac {\sin \omega_ {0} t}{\pi t}
$$

(2) 

$$
F (t) = \left\{ \begin{array}{l l} \frac {\omega_ {0}}{\pi}, & | t | <   \omega_ {0} \\ 0, & \text {其他} \end{array} \right.
$$

$$
\begin{array}{r l} \mathcal {F} [ F (t) ] & = \int_ {- \infty} ^ {+ \infty} F (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \int_ {- \omega_ {0}} ^ {\omega_ {0}} \frac {\omega_ {0}}{\pi} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ & = \frac {\omega_ {0}}{\pi} \frac {\mathrm{e} ^ {- \mathrm{i} \omega \omega_ {0}} - \mathrm{e} ^ {\mathrm{i} \omega \omega_ {0}}}{- \mathrm{i} \omega} = \frac {\omega_ {0}}{\pi} \frac {2 (\mathrm{e} ^ {\mathrm{i} \omega_ {0} \omega} - \mathrm{e} ^ {- \mathrm{i} \omega_ {0} \omega})}{2 \mathrm{i} \omega} \\ & = \frac {\omega_ {0}}{\pi} \frac {2 \sin \omega_ {0} \omega}{\omega} \end{array}
$$

所以有

$$
2 \pi f (- \omega) = \frac {\omega_ {0}}{\pi} \frac {2 \sin \omega_ {0} \omega}{\omega}
$$

$$
f (- \omega) = \frac {\omega_ {0}}{\pi^ {2}} \frac {\sin \omega_ {0} \omega}{\omega}
$$

因此有

$$
f (t) = \frac {\omega_ {0}}{\pi^ {2}} \frac {\sin \omega_ {0} t}{t}
$$

12. 证明下列各式.

(1) $\mathrm{e}^{at}[f_1(t)*f_2(t)] = [\mathrm{e}^{at}f_1(t)]*\left[\mathrm{e}^{at}f_2(t)\right];$ 

$$
\frac {\mathrm{d}}{\mathrm{d} t} \left[ f _ {1} (t) * f _ {2} (t) \right] = \left(\frac {\mathrm{d} f _ {1} (t)}{\mathrm{d} t}\right) * f _ {2} (t) = f _ {1} (t) * \left(\frac {\mathrm{d} f _ {2} (t)}{\mathrm{d} t}\right).
$$

证

$$
\begin{array}{r l} \mathrm{e} ^ {a t} [ f _ {1} (t) * f _ {2} (t) ] & = \mathrm{e} ^ {a t} \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau \\ & = \int_ {- \infty} ^ {+ \infty} [ \mathrm{e} ^ {a \tau} f _ {1} (\tau) ] \cdot [ \mathrm{e} ^ {a (t - \tau)} f _ {2} (t - \tau) ] \mathrm{d} \tau \\ & = \mathrm{e} ^ {a t} f _ {1} (t) * \mathrm{e} ^ {a t} f _ {2} (t) \end{array} \tag {1}
$$

$$
\begin{array}{r l} \frac {\mathrm{d}}{\mathrm{d} t} [ f _ {1} (t) * f _ {2} (t) ] & = \frac {\mathrm{d}}{\mathrm{d} t} \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau \\ & = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) \left[ \frac {\mathrm{d}}{\mathrm{d} t} f _ {2} (t - \tau) \right] \mathrm{d} \tau \\ & = f _ {1} (t) * \left[ \frac {\mathrm{d}}{\mathrm{d} t} f _ {2} (t) \right] \end{array}
$$

$$
\begin{array}{r l} \frac {\mathrm{d}}{\mathrm{d} t} [ f _ {1} (t) * f _ {2} (t) ] & = \frac {\mathrm{d}}{\mathrm{d} t} [ f _ {2} (t) * f _ {1} (t) ] = f _ {2} (t) * \left[ \frac {\mathrm{d}}{\mathrm{d} t} f _ {1} (t) \right] \\ & = \left[ \frac {\mathrm{d}}{\mathrm{d} t} f _ {1} (t) \right] * f _ {2} (t) \end{array}
$$

因此有

$$
\frac {\mathrm{d}}{\mathrm{d} t} \left[ f _ {1} (t) * f _ {2} (t) \right] = \left[ \frac {\mathrm{d} f _ {1} (t)}{\mathrm{d} t} \right] * f _ {2} (t) = f _ {1} (t) * \left[ \frac {\mathrm{d} f _ {2} (t)}{\mathrm{d} t} \right]
$$

13. 求下列函数的傅氏变换.

(1) $f(t) = \mathrm{e}^{-\alpha t}\cos (\omega_0t)\cdot u(t),(\alpha >0);$ 

(2) $f(t) = \mathrm{e}^{\mathrm{i}\omega_0t}\cdot u(t - t_0)$ ; 

(3) $f(t) = \mathrm{e}^{\mathrm{i}\omega_0t}t\cdot u(t).$ 

解

$$
\begin{array}{l} (1) F (\omega) = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a t} \cos \omega_ {0} t \cdot u (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- a t} \cos \omega_ {0} t \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \frac {1}{2} \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- a t} (\mathrm{e} ^ {\mathrm{i} \omega_ {0} t} + \mathrm{e} ^ {- \mathrm{i} \omega_ {0} t}) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ = \frac {1}{2} \int_ {0} ^ {+ \infty} (\mathrm{e} ^ {- [ a + \mathrm{i} (\omega - \omega_ {0}) ] t} + \mathrm{e} ^ {- [ a + \mathrm{i} (\omega + \omega_ {0}) ] t}) \mathrm{d} t \\ = \frac {1}{2} \left(\frac {\mathrm{e} ^ {- [ a + (\omega - \omega_ {0}) \mathrm{i} ] t}}{- [ a + (\omega - \omega_ {0}) \mathrm{i} ]} + \frac {\mathrm{e} ^ {- [ a + (\omega + \omega_ {0}) \mathrm{i} ] t}}{- [ a + (\omega + \omega_ {0}) \mathrm{i} ]}\right) \\ = \frac {1}{2} \left(\frac {1}{a + \mathrm{i} (\omega - \omega_ {0})} + \frac {1}{a + \mathrm{i} (\omega + \omega_ {0})}\right) = \frac {1}{2} \frac {2 (a + \mathrm{i} \omega)}{(a + \mathrm{i} \omega) ^ {2} + \omega_ {0} ^ {2}} \\ = \frac {\alpha + \mathrm{i} \omega}{(a + \mathrm{i} \omega) ^ {2} + \omega_ {0} ^ {2}} \end{array}
$$

(2) 由位移性质(7.30)式及 $\mathcal{F}[u(t)] = \frac{1}{\mathrm{i}\omega} + \pi \delta(\omega)$ 得

$$
\mathcal {F} [ u (t - t _ {0}) ] = \mathrm{e} ^ {- \mathrm{i} \omega t _ {0}} \mathcal {F} [ u (t) ] = \mathrm{e} ^ {- \mathrm{i} \omega t _ {0}} \left(\frac {1}{\mathrm{i} \omega} + \pi \delta (\omega)\right)
$$

再由像函数的位移性质(7.31)式

$$
\mathcal {F} \left[ \mathrm{e} ^ {\mathrm{i} \omega_ {0} t} u (t - t _ {0}) \right] = \mathrm{e} ^ {- \mathrm{i} (\omega - \omega_ {0}) t _ {0}} \left[ \frac {1}{\mathrm{i} (\omega - \omega_ {0})} + \pi \delta (\omega - \omega_ {0}) \right]
$$

(3) 由微分性质(7.38)式

$$
\mathcal {F} [ (- \mathrm{i} t) ^ {n} f (t) ] = F ^ {(n)} (\omega)
$$

得

$$
\mathcal {F} [ t u (t) ] = \mathrm{i} \frac {\mathrm{d}}{\mathrm{d} \omega} \mathcal {F} [ u (t) ] = \mathrm{i} \left(\frac {1}{\mathrm{i} \omega} + \pi \delta (\omega)\right) ^ {\prime}
$$

$$
= - \frac {1}{\omega^ {2}} + \pi \mathrm{i} \delta^ {\prime} (\omega)
$$

再由像函数的位移性质(7.31)式得

$$
\mathcal {F} \left[ \mathrm{e} ^ {\mathrm{i} \omega_ {0} t} t u (t) \right] = \frac {- 1}{(\omega - \omega_ {0}) ^ {2}} + \pi \mathrm{i} \delta^ {\prime} (\omega - \omega_ {0})
$$

14. 已知某波形的相关函数 $R(\tau) = \frac{1}{2}\cos (\omega_0\tau)(\omega_0$ 为常数), 求这个波形的能量谱密度.

解 波形的能量谱密度

$$
\begin{array}{r l} S (\omega) & = \int_ {- \infty} ^ {+ \infty} R (\tau) \mathrm{e} ^ {- \mathrm{i} \omega \tau} \mathrm{d} \tau = \int_ {- \infty} ^ {+ \infty} \frac {1}{2} \cos \omega_ {0} \tau \mathrm{e} ^ {- \mathrm{i} \omega \tau} \mathrm{d} \tau \\ & = \frac {1}{2} \mathcal {F} [ \cos \omega_ {0} t ] = \frac {\pi}{2} [ \delta (\omega + \omega_ {0}) + \delta (\omega - \omega_ {0}) ] \end{array}
$$

15. 证明周期为 $T$ 的非正弦函数 $f_{T}(t)$ 的频谱函数为

$$
F (\omega) = 2 \pi \sum_ {n = - \infty} ^ {\infty} C _ {n} \delta (\omega - n \omega_ {0})
$$

其中， $C_{n}$ 为 $f_{T}(t)$ 的傅氏级数展开式中的系数.

证 设 $\omega_0 = \frac{2\pi}{T}$ , 则周期为 $T$ 的非正弦函数 $f_T(t)$ 的傅氏级数的复指数形式为

$$
f _ {T} (t) = \sum_ {- \infty} ^ {+ \infty} C _ {n} \mathrm{e} ^ {\mathrm{i} n \omega_ {0} t}
$$

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f _ {T} (t) ] = \int_ {- \infty} ^ {+ \infty} f _ {T} (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ & = \int_ {- \infty} ^ {+ \infty} \sum_ {- \infty} ^ {+ \infty} C _ {n} \mathrm{e} ^ {\mathrm{i} n \omega_ {0} t} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \mathrm{i} (\omega - n \omega_ {0}) t} \mathrm{d} t \\ & = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} 2 \pi \delta (\omega - n \omega_ {0}) = 2 \pi \sum_ {n = - \infty} ^ {+ \infty} C _ {n} \delta (\omega - n \omega_ {0}) \end{array}
$$

16. 求出 $f(t) = E \frac{\sin \omega_0 t}{t}$ 的频谱函数，并画出它的频谱图.

解 信号 $f(t)$ 的频谱函数即为 $f(t)$ 的傅氏变换, 所以

$$
\begin{array}{r l} F (\omega) & = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \\ & = \int_ {- \infty} ^ {+ \infty} E \frac {\sin \omega_ {0} t}{t} \mathrm{e} ^ {- \mathrm{i} \omega t} \mathrm{d} t \quad (\text {不妨设} \omega_ {0} > 0) \\ & = E \int_ {- \infty} ^ {+ \infty} \frac {\sin \omega_ {0} t}{t} (\cos \omega t - \mathrm{i} \sin \omega t) \mathrm{d} t \\ & = 2 E \int_ {0} ^ {+ \infty} \frac {\sin \omega_ {0} t \cos \omega t}{t} \mathrm{d} t \end{array}
$$

$$
= E \int_ {0} ^ {+ \infty} \frac {\sin (\omega + \omega_ {0}) t - \sin (\omega - \omega_ {0}) t}{t} d t\tag{*}
$$

由本章 B 类,8 题的讨论,

$$
(*) = \left\{ \begin{array}{l l} E \pi , & | \omega | <   \omega_ {0} \\ 0, & \text {其他} \end{array} \right.
$$

其频谱图如图所示 $|F(\omega)|$ 的图形

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/e425cfe4045513a9323cbac617d2f31ebefe170cb2cb8e00a196b5e9c616323b.jpg)


17. 求如图所示的锯齿形波的频谱函数, 并画出它的频谱图.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/375c86cd36a91430d88d1f4986a48151aa667a740c47239f69a1f2de8d5dd50f.jpg)


解 如图可知, 在一个周期 $T$ 内的表达式为 $f(t) = \frac{h}{T} t (0 \leqslant t < T)$ , 它的傅氏级数的复指数形式为

$$
f (t) = \sum_ {n = - \infty} ^ {+ \infty} C n e ^ {i n \omega t}
$$

可见 $f(t)$ 的傅氏系数为

$$
\begin{array}{r l} C _ {0} & = \frac {1}{T} \int_ {0} ^ {T} f (t) \mathrm{d} t = \frac {1}{T} \int_ {0} ^ {T} \frac {h}{T} t \mathrm{d} t = \left. \frac {h}{T ^ {2}} \frac {t ^ {2}}{2} \right| _ {0} ^ {T} = \frac {h}{2} \\ C _ {n} & = \frac {1}{T} \int_ {0} ^ {T} f (t) \mathrm{e} ^ {- \mathrm{i} n \omega t} \mathrm{d} t \\ & = \frac {1}{T} \int_ {0} ^ {T} \frac {h}{T} t \cdot \mathrm{e} ^ {- \mathrm{i} n \omega t} \mathrm{d} t = \frac {h}{T ^ {2}} \int_ {0} ^ {T} t \mathrm{e} ^ {- \mathrm{i} n \omega t} \mathrm{d} t \\ & = \frac {h}{T ^ {2}} \left[ t \frac {\mathrm{e} ^ {- \mathrm{i} n \omega t}}{- \mathrm{i} n \omega} \right| _ {0} ^ {T} + \frac {1}{\mathrm{i} n \omega} \int_ {0} ^ {T} \mathrm{e} ^ {- \mathrm{i} n \omega t} \mathrm{d} t \\ & = \frac {h}{T ^ {2}} \left[ \frac {T \mathrm{e} ^ {- \mathrm{i} n \omega T}}{- \mathrm{i} n \omega} + \frac {\mathrm{e} ^ {- \mathrm{i} n \omega T} - 1}{n ^ {2} \omega^ {2}} \right] \end{array}
$$

$$
= \frac {h \mathrm{i}}{n \omega T} (n = \pm 1, \pm 2, \dots)
$$

它的频谱为

$$
A _ {0} = 2 \left| C _ {0} \right| = h, \quad A _ {n} = 2 \left| C _ {n} \right| = \frac {2 h}{n \omega T} = \frac {h}{n \pi},
$$

其中

$$
\omega_ {n} = n \omega = \frac {2 n \pi}{T} \quad (n = 1, 2, \dots)
$$

这样对应于不同的频率得出各次谐波的振幅,因此频谱图如图所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/f6f6c9024573350bd5b4dfcd0f0cea699e7f05e3dc6f289b9e90d9cb23614860.jpg)


18. 利用傅氏变换, 证明弦振动方程问题

$$
\left\{ \begin{array}{l l} \frac {\partial^ {2} u}{\partial t ^ {2}} = a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}}, & - \infty <   x <   + \infty , t > 0 \\ u (x, 0) = \varphi (x), \frac {\partial u}{\partial t} \Big | _ {(x, 0)} = \psi (x), & - \infty <   x <   + \infty \end{array} \right.
$$

的解,由达朗贝尔(D'alembert)公式给出

$$
u (x, t) = \frac {1}{2} [ \varphi (x + a t) + \varphi (x - a t) ] + \frac {1}{2 a} \int_ {x - a t ^ {\prime}} ^ {x + a t} \psi (\tau) d \tau
$$

解 将 $t$ 看作参数, 记

$$
v (\omega , t) = \mathcal {F} [ u (x, t) ] = \int_ {- \infty} ^ {+ \infty} u (x, t) \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x
$$

对方程两边取傅氏变换

$$
\int_ {- \infty} ^ {+ \infty} \frac {\partial^ {2} u}{\partial t ^ {2}} \mathrm{e} ^ {- \mathrm{i} a x} \mathrm{d} x = \int_ {- \infty} ^ {+ \infty} a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}} \mathrm{e} ^ {- \mathrm{i} a x} \mathrm{d} x\tag{*}
$$

交换方程 $(\ast)$ 左边的求导与积分次序得

$$
\int_ {- \infty} ^ {+ \infty} \frac {\partial^ {2} u}{\partial t ^ {2}} \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x = \frac {\partial^ {2}}{\partial t ^ {2}} \int_ {- \infty} ^ {+ \infty} u (x, t) \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x = \frac {\partial^ {2}}{\partial t ^ {2}} v (\omega , t)
$$

利用傅氏变换微分性质,方程(*)右边为

$$
\int_ {- \infty} ^ {+ \infty} a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}} \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x = a ^ {2} (\mathrm{i} \omega) ^ {2} v (\omega , t) = - a ^ {2} \omega^ {2} v (\omega , t)
$$

因此方程 $(\ast)$ 变为

$$
\frac {\partial^ {2}}{\partial t ^ {2}} v (\omega , t) + a ^ {2} \omega^ {2} v (\omega , t) = 0
$$

将初始条件两边分别取傅氏变换由条件 $u(x,0) = \varphi (x)$ ，得

$$
\begin{array}{r l} v (\omega , t) \mid_ {t = 0} & = \mathcal {F} [ u (x, 0) ] = \int_ {- \infty} ^ {+ \infty} u (x, 0) e ^ {- i \omega x} d x \\ & = \mathcal {F} [ \varphi (x) ] = \Phi (\omega) \end{array}
$$

由条件 $\frac{\partial u}{\partial t}\Big|_{(x,0)} = \psi (x)$ 得

$$
\begin{array}{r l} \frac {\partial v (\omega , t)}{\partial t} \Bigg | _ {t = 0} & = \int_ {- \infty} ^ {+ \infty} \frac {\partial u}{\partial t} \Bigg | _ {(x, 0)} \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x \\ & = \int_ {- \infty} ^ {+ \infty} \psi (x) \mathrm{e} ^ {- \mathrm{i} \omega x} \mathrm{d} x = \Psi (\omega) \end{array}
$$

若将 $\omega$ 看作参数, 原定解问题变为下面的二阶常系数线性常微分方程的满足初始条件的定解问题:

$$
\left\{ \begin{array}{l} \frac {\mathrm{d} ^ {2} v}{\mathrm{d} t ^ {2}} + a ^ {2} \omega^ {2} v = 0 \\ v | _ {t = 0} = \Phi (\omega) \\ \left. \frac {\mathrm{d} v}{\mathrm{d} t} \right| _ {t = 0} = \Psi (\omega) \end{array} \right.
$$

方程的特征方程为

$$
\lambda^ {2} + a ^ {2} \omega^ {2} = 0
$$

两根分别为 $\lambda_1 = a\omega \mathrm{i}$ ， $\lambda_{2} = -a\omega \mathrm{i}$ ，通解为

$$
v (\omega , t) = C _ {1} \mathrm{e} ^ {\mathrm{i} a \omega t} + C _ {2} \mathrm{e} ^ {- \mathrm{i} a \omega t}
$$

由初始条件得

$$
\left\{ \begin{array}{l} C _ {1} + C _ {2} = \Phi (\omega) \\ C _ {1} - C _ {2} = \frac {\Psi (\omega)}{\mathrm{i} a \omega} \end{array} \right.
$$

解之得

$$
C _ {1} = \frac {1}{2} \left[ \Phi (\omega) + \frac {\Psi (\omega)}{\mathrm{i} a \omega} \right]
$$

$$
C _ {2} = \frac {1}{2} \left[ \Phi (\omega) - \frac {\Psi (\omega)}{\mathrm{i} a \omega} \right]
$$

代入通解得

$$
v (\omega , t) = \frac {1}{2} \left[ \Phi (\omega) + \frac {\Psi (\omega)}{\mathrm{i} a \omega} \right] \mathrm{e} ^ {\mathrm{i} a \omega t} + \frac {1}{2} \left[ \Phi (\omega) - \frac {\Psi (\omega)}{\mathrm{i} a \omega} \right] \mathrm{e} ^ {- \mathrm{i} a \omega t}
$$

最后通过傅氏逆变换求原解：

$$
u (x, t) = \mathcal {F} ^ {- 1} [ v (\omega , t) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} v (\omega , t) e ^ {i \omega x} d \omega
$$

$$
\begin{array}{l} = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {1}{2} \Phi (\omega) [ e ^ {i (x + a t) \omega} + e ^ {i (x - a t) \omega} ] d \omega \\ \quad + \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {1}{2} \frac {\Psi (\omega)}{i a \omega} [ e ^ {i (x + a t) \omega} - e ^ {i (x - a t) \omega} ] d \omega \\ = \frac {1}{2} \left(\frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \Phi (\omega) e ^ {i (x + a t) \omega} d \omega + \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \Phi (\omega) e ^ {i (x - a t) \omega} d \omega\right) \\ \quad + \frac {1}{2 a} \left(\frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\Psi (\omega)}{i \omega} e ^ {i (x + a t) \omega} d \omega - \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\Psi (\omega)}{i \omega} e ^ {i (x - a t) \omega} d \omega\right) \\ = \frac {1}{2} [ \varphi (x + a t) + \varphi (x - a t) ] + \frac {1}{2 a} \left[ \int_ {- \infty} ^ {x + a t} \Psi (\tau) d \tau - \int_ {- \infty} ^ {x - a t} \Psi (\tau) d \tau \right] \\ = \frac {1}{2} [ \varphi (x + a t) + \varphi (x - a t) ] + \frac {1}{2 a} \int_ {x - a t} ^ {x + a t} \psi (\tau) d \tau \end{array}
$$

19. 求 $f(x, y, z) = A \mathrm{e}^{-a^2 (x^2 + y^2 + z^2)}$ 的三维傅氏变换.

解

$$
\begin{array}{r l} F (\omega_ {1}, \omega_ {2}, \omega_ {3}) & = \mathcal {F} ^ {3} [ f (x, y, z) ] \\ & = \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} A e ^ {- a ^ {2} (x ^ {2} + y ^ {2} + z ^ {2})} e ^ {- i (\omega_ {1} x + \omega_ {2} y + \omega_ {3} z)} d x d y d z \\ & = A \int_ {- \infty} ^ {+ \infty} e ^ {- a ^ {2} x ^ {2} - i \omega_ {1} x} d x \cdot \int_ {- \infty} ^ {+ \infty} e ^ {- a ^ {2} y ^ {2} - i \omega_ {2} y} d y \cdot \int_ {- \infty} ^ {+ \infty} e ^ {- a ^ {2} z ^ {2} - i \omega_ {3} z} d z \end{array}
$$

而

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a ^ {2} x ^ {2} - \mathrm{i} \omega_ {1} x} \mathrm{d} x & = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a ^ {2}} \left[ x ^ {2} + \frac {\mathrm{i} \omega_ {1}}{a ^ {2}} x + \left(\frac {\mathrm{i} \omega_ {1}}{2 a ^ {2}}\right) ^ {2} - \left(\frac {\mathrm{i} \omega_ {1}}{2 a ^ {2}}\right) ^ {2} \right] \mathrm{d} x \\ & = \mathrm{e} ^ {- \frac {\omega_ {1} ^ {2}}{4 a ^ {2}}} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a ^ {2}} \left(x + \frac {\mathrm{i} \omega_ {1}}{2 a ^ {2}}\right) ^ {2} \mathrm{d} \left(x + \frac {\mathrm{i} \omega_ {1}}{2 a ^ {2}}\right) \\ & = \frac {\sqrt {\pi}}{a} \mathrm{e} ^ {- \frac {\omega_ {1} ^ {2}}{4 a ^ {2}}} \end{array}
$$

同理

$$
\int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a ^ {2} y ^ {2} - \mathrm{i} \omega_ {2} y} \mathrm{d} y = \frac {\sqrt {\pi}}{a} \mathrm{e} ^ {- \frac {\omega_ {2} ^ {2}}{4 a ^ {2}}}
$$

$$
\int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- a ^ {2} z ^ {2} - \mathrm{i} \omega_ {3} z} \mathrm{d} z = \frac {\sqrt {\pi}}{a} \mathrm{e} ^ {- \frac {\omega_ {3} ^ {2}}{4 a ^ {2}}}
$$

总之上式为

$$
F \left(\omega_ {1}, \omega_ {2}, \omega_ {3}\right) = F ^ {3} [ f (x, y, z) ] = \frac {A \pi^ {\frac {3}{2}}}{a ^ {3}} \mathrm{e} ^ {- \frac {\omega_ {1} ^ {2} + \omega_ {2} ^ {2} + \omega_ {3} ^ {2}}{4 a ^ {2}}}
$$

20. 计算函数

$$
f (x, y) = \left\{ \begin{array}{l l} (1 - | x |) (1 - | y |), & | x | \leqslant 1, | y | \leqslant 1 \\ 0, & \text {其他} \end{array} \right.
$$

的二维傅氏变换及其积分表达式.

解

$$
\begin{array}{r l} F (\omega_ {1}, \omega_ {2}) & = \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} f (x, y) e ^ {- i (\omega_ {1} x + \omega_ {2} y)} d x d y \\ & = \int_ {- 1} ^ {1} (1 - | x |) e ^ {- i \omega_ {1} x} d x \cdot \int_ {- 1} ^ {1} (1 - | y |) e ^ {- i \omega_ {2} y} d y \end{array}
$$

这里有

$$
\begin{array}{r l} \int_ {- 1} ^ {1} (1 - | x |) e ^ {- i \omega_ {1} x} d x & = \int_ {- 1} ^ {1} e ^ {- i \omega_ {1} x} d x + \int_ {- 1} ^ {0} x e ^ {- i \omega_ {1} x} d x - \int_ {0} ^ {1} x e ^ {- i \omega_ {1} x} d x \\ & = \frac {e ^ {- i \omega_ {1}} - e ^ {i \omega_ {1}}}{- i \omega_ {1}} + \frac {x e ^ {- i \omega_ {1} x} | _ {- 1} ^ {0}}{- i \omega_ {1}} - \frac {x e ^ {- i \omega_ {1} x} | _ {0} ^ {1}}{- i \omega_ {1}} \\ & - \frac {1}{- i \omega_ {1}} \int_ {- 1} ^ {0} e ^ {- i \omega_ {1} x} d x + \frac {1}{- i \omega_ {1}} \int_ {0} ^ {1} e ^ {- i \omega_ {1} x} d x \\ & = \frac {e ^ {i \omega_ {1}} - e ^ {- i \omega_ {1}}}{i \omega_ {1}} - \frac {e ^ {i \omega_ {1}} - e ^ {- i \omega_ {1}}}{i \omega_ {1}} + \frac {2 - e ^ {i \omega_ {1}} - e ^ {- i \omega_ {1}}}{\omega_ {1} ^ {2}} \\ & = \frac {2 (1 - \cos \omega_ {1})}{\omega_ {1} ^ {2}} \end{array}
$$

同理

$$
\int_ {- 1} ^ {1} (1 - | y |) \mathrm{e} ^ {- \mathrm{i} \omega_ {2} y} \mathrm{d} y = \frac {2 (1 - \cos \omega_ {2})}{\omega_ {2}}
$$

因此有

$$
F \left(\omega_ {1}, \omega_ {2}\right) = 4 \frac {\left(1 - \cos \omega_ {1}\right) \left(1 - \cos \omega_ {2}\right)}{\omega_ {1} ^ {2} \omega_ {2} ^ {2}} = \frac {1 6}{\omega_ {1} ^ {2} \omega_ {2} ^ {2}} \sin^ {2} \frac {\omega_ {1}}{2} \sin^ {2} \frac {\omega_ {2}}{2}
$$

而

$$
f (x, y) = \left\{ \begin{array}{l l} { \frac {1 6}{\pi^ {2}} \int_ {0} ^ {+ \infty} \frac {\sin^ {2} \frac {\omega_ {1}}{2}}{\omega_ {1} ^ {2}} \cos \omega_ {1} x \mathrm{d} \omega_ {1} \int_ {0} ^ {+ \infty} \frac {\sin^ {2} \frac {\omega_ {2}}{2}}{\omega_ {2} ^ {2}} \cos \omega_ {2} x \mathrm{d} \omega_ {2},} & {| x | \leqslant 1, | y | \leqslant 1} \\ {0,} & {\text {其他}} \end{array} \right.
$$

## 第八章 拉普拉斯变换

## 一、内容提要

## § 8.1 拉氏变换的概念

## 1. 拉氏变换的定义

设 $f(t)$ 在 $t \geqslant 0$ 上有定义，且积分 $F(s) = \int_{0}^{+\infty} f(t) \mathrm{e}^{-st} \mathrm{d}t$ （ $s$ 是复参变量）对复平面上某一范围 $s$ 收敛，则由这个积分确定的函数

$$
F (s) = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t\tag{8.1}
$$

称为函数 $f(t)$ 的拉普拉斯变换，简称为 $f(t)$ 的拉氏变换，记为 $\mathcal{L}[f(t)]$ 。 $F(s)$ 称为 $f(t)$ 的像函数， $f(t)$ 称为 $F(s)$ 的像原函数。

事实上， $f(t)(t\geqslant 0)$ 的拉氏变换就是 $f(t)u(t)\mathrm{e}^{-\beta t}(\beta >0,s = \beta +\mathrm{i}\omega)$ 的傅氏变换.

## 2. 拉氏变换存在定理

设函数 $f(t)$ 在 $t \geqslant 0$ 的任何有限区间内按段连续，当 $t \to +\infty$ 时 $f(t)$ 的增长速度不超过某一指数函数，即存在常数 $M > 0$ 和 $c_0 > 0$ ，使得在 $[0, +\infty)$ 上

$$
\mid f (t) \mid \leqslant M \mathrm{e} ^ {c _ {0} t}
$$

则在半平面 $\operatorname{Re}s > c_0$ 上 $\mathcal{L}[f(t)]$ 存在，且 $F(s) = \mathcal{L}[f(t)]$ 是 $s$ 的解析函数，其中 $c_0$ 称为 $f(t)$ 的增长指数.积分 $\int_0^{+\infty}f(t)\mathrm{e}^{-st}\mathrm{d}t$ 在 $\operatorname{Re}s > c_0$ 上绝对收敛，在 $\operatorname{Re}s\geqslant c_1 > c_0$ 上一致收敛.

## 3. 一些常见函数的拉氏变换

$\mathcal{L}[\delta(t)]=1;$ 

(8.2) 

$$
\mathscr {L} [ u (t) ] = \frac {1}{s} (\text { Re } s > 0);\tag{8.3}
$$

$$
\mathscr {L} \left[ e ^ {k t} \right] = \frac {1}{s - k} (\text { Re } s > k);\tag{8.4}
$$

$$
\mathscr {L} [ \sin k t ] = \frac {k}{s ^ {2} + k ^ {2}} (\text { Re } s > 0);\tag{8.5}
$$

$$
\mathcal {L} [ \cos k t ] = \frac {s}{s ^ {2} + k ^ {2}} (\text { Re } s > 0);\tag{8.6}
$$

$$
\mathcal {L} [ t ^ {\alpha} ] = \frac {\Gamma (\alpha + 1)}{s ^ {\alpha + 1}} (\text { Re } s > 0, \alpha > - 1).\tag{8.7}
$$

4. 设 $f(t)$ 是周期为 $\pmb{T}$ 的周期函数则

$$
\mathcal {L} [ f (t) ] = \frac {1}{1 - \mathrm{e} ^ {- s T}} \int_ {0} ^ {T} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t (\text { Res } > 0)\tag{8.8}
$$

## § 8.2 拉氏变换的性质

## 1. 线性性质

设 $\alpha, \beta$ 是常数， $F_{1}(s) = \mathcal{L}[f_{1}(t)], F_{2}(s) = \mathcal{L}[f_{2}(t)]$ ，则

$$
\mathscr {L} [ \alpha f _ {1} (t) + \beta f _ {2} (t) ] = \alpha \mathscr {L} [ f _ {1} (t) ] + \beta \mathscr {L} [ f _ {2} (t) ]\tag{8.9}
$$

$$
\mathscr {L} ^ {- 1} \left[ \alpha F _ {1} (s) + \beta F _ {2} (s) \right] = \alpha f _ {1} (t) + \beta f _ {2} (t)\tag{8.10}
$$

## 2. 微分性质

设 $\mathcal{L}[f(t)] = F(s)$ . 并假设 $f^{(n)}(t)$ 存在且连续 $n$ 为自然数, 则

$$
\mathscr {L} [ f ^ {(n)} (t) ] = s ^ {n} F (s) - s ^ {n - 1} f (0) - \dots - f ^ {(n - 1)} (0)\tag{8.11}
$$

$$
F ^ {(n)} (s) = \mathscr {L} [ (- t) ^ {n} f (t) ]\tag{8.12}
$$

## 3. 积分性质

设 $F(s) = \mathcal{L}[f(t)]$ ，则

$$
\mathscr {L} \left[ \int_ {0} ^ {t} f (\tau) \mathrm{d} \tau \right] = \frac {1}{s} F (s)\tag{8.13}
$$

设 $\lim_{t\to 0^{+}}\frac{f(t)}{t}$ 存在且积分 $\int_s^\infty F(u)\mathrm{d}u$ 收敛，则

$$
\mathcal {L} \left[ \frac {f (t)}{t} \right] = \int_ {s} ^ {\infty} F (u) \mathrm{d} u.\tag{8.14}
$$

如果积分 $\int_0^{+\infty}\frac{f(t)}{t}\mathrm{d}t$ 收敛，则有

$$
\int_ {0} ^ {+ \infty} \frac {f (t)}{t} \mathrm{d} t = \int_ {0} ^ {\infty} F (s) \mathrm{d} s\tag{8.15}
$$

4. 位移性质

$$
\mathscr {L} \left[ \mathrm{e} ^ {a t} f (t) \right] = F (s - a), \quad \operatorname{Re} (s - a) > c _ {0}\tag{8.16}
$$

## 5. 延迟性质

若 $\mathcal{L}[f(t)] = F(s)$ ，当 $t < 0$ 时 $f(t) = 0$ ，则对于任一非负实数 $\tau$ ，有

$$
\mathscr {L} [ f (t - \tau) ] = \mathrm{e} ^ {- s \tau} F (s)\tag{8.17}
$$

6. 相似性质

$$
\mathcal {L} [ f (a t) ] = \frac {1}{a} F \left(\frac {s}{a}\right) \quad (a > 0, \mathrm{Re} s > a c _ {0})\tag{8.18}
$$

*7. 初值与终值定理

初值定理: 若 $\mathcal{L}[f(t)]=F(s)$ ，且 $\lim_{s\to\infty}sF(s)$ 存在，则有

$$
\lim _ {t \rightarrow 0 ^ {+}} f (t) = \lim _ {s \rightarrow \infty} s F (s)
$$

即

$$
f (0 ^ {+}) = \lim _ {s \rightarrow \infty} s F (s)\tag{8.19}
$$

终值定理: 若 $\mathcal{L}[f(t)]=F(s)$ ，且 $sF(s)$ 的所有奇点都在 s 平面的左半部，则

$$
\lim _ {t \rightarrow + \infty} f (t) = \lim _ {s \rightarrow 0} s F (s)
$$

即

$$
f (+ \infty) = \lim _ {s \rightarrow 0} s F (s).\tag{8.20}
$$

## 8. 卷积

(1) 卷积的概念. 当 t<0 时, $f_{1}(t)=f_{2}(t)=0$ , 因此

$$
f _ {1} (t) * f _ {2} (t) = \int_ {0} ^ {t} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau\tag{8.21}
$$

(2) 卷积定理. 若 $\mathcal{L}[f_1(t)] = F_1(s), \mathcal{L}[f_2(t)] = F_2(s)$ , 则

$$
\mathscr {L} \left[ f _ {1} (t) * f _ {2} (t) \right] = F _ {1} (s) F _ {2} (s)\tag{8.22}
$$

或

$$
\mathscr {L} ^ {- 1} \left[ F _ {1} (s) F _ {2} (s) \right] = f _ {1} (t) * f _ {2} (t).
$$

## § 8.3 拉氏逆变换

(1) 若 $s_{1}, s_{2}, \cdots, s_{n}$ 是函数 $F(s)$ 的所有孤立奇点 (有限个) 除这些点外， $F(s)$ 处处解析。适当选取 $\beta$ ，使这些奇点全在 $\operatorname{Res} < \beta$ 的范围内，且当 $s \to \infty$ 时， $F(s) \to 0$ ，则有

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} F (s) \mathrm{e} ^ {s t} \mathrm{d} s = \sum_ {k = 1} ^ {n} \operatorname{Re} _ {s = s _ {k}} s [ F (s) \mathrm{e} ^ {s t} ]
$$

即在 $f(t)$ 的连续点处成立

$$
f (t) = \sum_ {k = 1} ^ {n} \operatorname{Re} _ {s = s _ {k}} s [ F (s) \mathrm{e} ^ {s t} ] \quad (t > 0)\tag{8.23}
$$

在 $f(t)$ 的间断点 $t_0 > 0$ 处，左方应代之为 $\frac{1}{2} [f(t_0^+) + f(t_0^-)]$ 

(2) 若函数 $F(s)$ 是有理函数 $F(s) = \frac{A(s)}{B(s)}$ , 其中 $A(s), B(s)$ 是互质多项式, $A(s)$ 的次数为 $n, B(s)$ 的次数为 $m$ , 并且 $n < m$ . 又假设 $B(s)$ 的零点为 $s_1, s_2, \cdots, s_k$ , 其阶数分别为 $p_1, p_2, \cdots, p_k \left( \sum_{j=1}^k p_j = m \right)$ , 那么在 $f(t)$ 的连续点处成立

$$
f (t) = \sum_ {j = 1} ^ {k} \frac {1}{(p _ {j} - 1) !} \lim _ {s \rightarrow s _ {j}} \frac {d ^ {p _ {j} - 1}}{d _ {s} ^ {p _ {j} - 1}} \left[ (s - s _ {j}) ^ {p _ {j}} \frac {A (s)}{B (s)} e ^ {s t} \right] \quad (t > 0)\tag{8.24}
$$

特别, 如果 $B(s)$ 有 m 个单零点 $s_{1}, s_{2}, \cdots, s_{m}$ , 那么在 $f(t)$ 的连续点处成立

$$
f (t) = \sum_ {j = 1} ^ {m} \frac {A (s _ {j})}{B ^ {\prime} (s _ {j})} \mathrm{e} ^ {s t}, \quad t > 0
$$

在 $f(t)$ 的间断点 $t_0 > 0$ 处， $f(t)$ 以 $\frac{1}{2} [f(t_0^+) + f(t_0^-)]$ 代替.

## § 8.4 拉氏变换的应用

## 1. 微分方程的拉氏变换的解法

对所给方程的两端进行拉氏变换,然后根据拉氏变换的微分性质,得出有关像函数的代数方程,从而求出未知函数的像函数,最后通过求其逆变换的方法得出所给方程的解.

## *2. 线性定常系统的复频域分析方法

(1) 系统的概念. 通常所指的系统是由一组相互关联的任意种类的元素构成的整体, 当外界有一作用, 称为输入或激励, 施加于该系统时, 系统对外界就有一个反作用, 称为输出或响应. 系统理论中最基本的一个问题是, 已知系统的输入 (激励), 求出系统的输出 (响应).

(2) 传递函数. 当输入(激励)、输出(响应)函数的初始条件为零的前提下, 输出的拉氏变换 $Y(s)$ 与输入的拉氏变换 $X(s)$ 的比

$$
H (s) = \frac {Y (s)}{X (s)}
$$

称为该系统的传递函数. 它表达了系统本身的特性. 若 $h(t) = \mathcal{L}^{-1}[H(s)]$ , 则当输入 $x(t)$ 已知时, 在初始条件为零的情况下

$$
y (t) = h (t) * x (t) = \int_ {0} ^ {t} h (\tau) x (t - \tau) \mathrm{d} \tau
$$

即系统的响应等于其激励与 $h(t) = \mathcal{L}^{-1}[H(s)]$ 的卷积.

## * § 8.5 双边拉氏变换的概念

## 1. 双边拉氏变换的定义

设 $f(t)$ 是定义在 $(-\infty, +\infty)$ 上的实值函数，如果积分 $F_{b}(s) = \int_{-\infty}^{+\infty} f(t) \mathrm{e}^{-st} \mathrm{d}t$ （ $s$ 是复参变量）对复平面上某一范围内 $s$ 收敛，则由这个积分确定的函数

$$
F _ {b} (s) = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

称为函数 $f(t)$ 的双边拉普拉斯变换或像函数，简称为 $f(t)$ 的双边拉氏变换，并记为 $\mathcal{L}_b[f(t)]$ ，即

$$
F _ {b} (s) = \mathscr {L} _ {b} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

称 $f(t)$ 为 $F_{b}(s)$ 的双边拉普拉斯逆变换或像原函数，简称为双边拉氏逆变换，并记为

$$
f (t) = \mathscr {L} _ {b} ^ {- 1} [ F (t) ]
$$

## 2. 双边拉氏变换存在定理

设 $f(t)$ 是定义在 $(- \infty, + \infty)$ 上的实值函数，且 $f(t) = f_{1}(t)u(-t) + f_{2}(t)u(t)$ ，那么：

(1) 双边拉氏变换 $\mathcal{L}_b[f(t)]$ 存在的充分必要条件是单边拉氏变换, $\mathcal{L}[f_1(t)]$ 和 $\mathcal{L}[f_2(t)]$ 都存在, 并且 $\sigma_1 < \sigma_2$ , 其中 $\sigma_1, \sigma_2$ 分别为 $\mathcal{L}[f_1(-t)], \mathcal{L}[f_2(t)]$ 的收敛坐标.

(2) 积分 $\int_{-\infty}^{+\infty}f(t)e^{-st}dt$ 是带形区域 $\sigma_{1}<Re s<\sigma_{2}$ 上的解析函数.

## 3. 双边拉氏逆变换

设 $F_{b}(s) = \mathcal{L}_{b}[f(t)]$ 的收敛坐标为 $\sigma_{1}$ 和 $\sigma_{2},\sigma_{1} <   \sigma_{2}$ ，那么在 $f(t)$ 的连续点处下式成立

$$
f (t) = \frac {1}{2 \pi \mathrm{i}} \int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} F _ {b} (s) \mathrm{e} ^ {s t} \mathrm{d} s
$$

在 $f(t)$ 的间断点 $t_0$ 处，左方应代之为 $\frac{1}{2} [f(t_0^+) + f(t_0^-)]$ 其中 $\beta$ 是满足 $\sigma_1 < \beta < \sigma_2$ 的任意实数.

## 二、典型例题剖析

例 8.1 求下列函数的拉氏变换.

(1) $t^2\mathrm{e}^{3t}$ ; (2) $\mathrm{e}^{-2t}\sin 4t$ ; (3) $\mathrm{e}^{-2t}(3\cos 6t - 5\sin 6t)$ ; (4) $t^2\cos 2t$ . 

分析 求函数的拉氏变换的方法,可以直接用定义来求.有时,在实际应用中常常不去作这一积分运算而是利用拉氏变换的性质得出它们的变换式子.如函数若能写成 $t^n f(t)$ 或 $\mathrm{e}^{at}f(t)$ 的形式,往往考虑用微分性质 $F^{(n)}(s) = \mathcal{L}[(-t)^n f(t)]$ 或位移性质 $\mathcal{L}[\mathrm{e}^{at}f(t)] = F(s - a)$ .

解（1）由 $\mathcal{L}[t^{\alpha}] = \frac{\Gamma(\alpha + 1)}{s^{\alpha + 1}}$ 知 $\mathcal{L}[t^2] = \frac{2}{s^3}$ ，再利用位移性质得

$$
\mathscr {L} [ t ^ {2} \mathrm{e} ^ {3 t} ] = \frac {2}{(s - 3) ^ {3}}
$$

也可以通过微分性质来作

$$
\mathcal {L} [ \mathrm{e} ^ {3 t} ] = \frac {1}{s - 3}
$$

$$
\mathscr {L} [ t ^ {2} \mathrm{e} ^ {3 t} ] = \left(\frac {1}{s - 3}\right) ^ {\prime \prime} = \frac {2}{(s - 3) ^ {3}}
$$

(2) 

$$
\mathscr {L} [ \sin 4 t ] = \frac {4}{s ^ {2} + 1 6}
$$

再利用位移性质得

$$
\mathcal {L} [ \mathrm{e} ^ {- 2 t} \sin 4 t ] = \frac {4}{(s + 2) ^ {2} + 1 6} = \frac {4}{s ^ {2} + 4 s + 2 0}\tag{3}
$$

$$
\begin{array}{r l} \mathcal {L} [ 3 \cos 6 t - 5 \sin 6 t ] & = 3 \mathcal {L} [ \cos 6 t ] - 5 \mathcal {L} [ \sin 6 t ] \\ & = 3 \frac {s}{s ^ {2} + 3 6} - 5 \frac {6}{s ^ {2} + 3 6} = \frac {3 s - 3 0}{s ^ {2} + 3 6} \end{array}
$$

故

$$
\mathcal {L} \left[ e ^ {- 2 t} (3 \cos 6 t - 5 \sin 6 t) \right] = \frac {3 (s + 2) - 3 0}{(s + 2) ^ {2} + 3 6} = \frac {3 s - 2 4}{s ^ {2} + 4 s + 4 0}
$$

(4) 

$$
\mathscr {L} [ \cos 2 t ] = \frac {s}{s ^ {2} + 4}
$$

$$
\mathscr {L} [ t ^ {2} \cos 2 t ] = \left(\frac {s}{s ^ {2} + 4}\right) ^ {\prime \prime} = \frac {2 s ^ {3} - 2 4 s}{(s ^ {2} + 4) ^ {3}}
$$

例8.2 计算下列积分.

(1) $\int_{0}^{+\infty} t \mathrm{e}^{-3t} \sin t \, \mathrm{d}t$ ; (2) $\int_{0}^{+\infty} \frac{\mathrm{e}^{-3t} - \mathrm{e}^{-6t}}{t} \, \mathrm{d}t$ . 

分析 表面看这是实的广义积分问题,但是利用拉氏变换的定义及性质来做就不必积分可以得出结果.

解 (1)已知

$$
\mathscr {L} [ \sin t ] = \frac {1}{s ^ {2} + 1}
$$

由微分性质(8.12)式，

$$
\mathscr {L} [ t \sin t ] = - \left(\frac {1}{s ^ {2} + 1}\right) ^ {\prime} = \frac {2 s}{(s ^ {2} + 1) ^ {2}}
$$

但是另一方面

$$
\mathcal {L} [ t \sin t ] = \int_ {0} ^ {+ \infty} t \sin t \cdot e ^ {- s t} d t
$$

当 $s = 3$ 时，即

$$
\int_ {0} ^ {+ \infty} t \mathrm{e} ^ {- 3 t} \sin t \mathrm{d} t = \left. \frac {2 s}{(s ^ {2} + 1) ^ {2}} \right| _ {3} = \frac {3}{5 0}
$$

(2) 由公式 $\int_{0}^{+\infty} \frac{f(t)}{t} \mathrm{d}t = \int_{0}^{\infty} \mathcal{L}[f(t)] \mathrm{d}s$ 得

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {\mathrm{e} ^ {- 3 t} - \mathrm{e} ^ {- 6 t}}{t} \mathrm{d} t & = \int_ {0} ^ {\infty} \mathcal {L} [ \mathrm{e} ^ {- 3 t} - \mathrm{e} ^ {- 6 t} ] \mathrm{d} s \\ & = \int_ {0} ^ {\infty} \left[ \frac {1}{s + 3} - \frac {1}{s + 6} \right] \mathrm{d} s = \ln \frac {s + 3}{s + 6} \Big | _ {0} ^ {\infty} = \ln 2 \end{array}
$$

例8.3 求下列函数的拉氏逆变换.

(1) $F(s) = \frac{4}{s - 2} - \frac{3s}{s^2 + 16} + \frac{5}{s^2 + 4};$ 

(2) $F(s) = \frac{3s + 1}{(s - 1)(s^2 + 1)}$ ; 

(3) $F(s) = \frac{3s + 7}{s^2 - 2s - 3}$ ; 

(4) $F(s) = \frac{1}{s(s^2 + 4)}$ ; 

(5) $F(s) = \frac{1}{s^3(s + 1)};$ 

(6) $F(s) = \frac{s + 1}{(s^2 + 2s + 2)^2}$ . 

分析 求函数的拉氏逆变换,可以由反演公式来直接求,也可以根据拉氏逆变换的性质来求,还可以部分分式,将函数分解为若干个常见拉氏逆变换的和来求像原函数.总之,首先要分析下用哪种方法简单.

解 (1)

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {4}{s - 2} - \frac {\beta s}{s ^ {2} + 1 6} + \frac {5}{s ^ {2} + 4} \right] \\ & = 4 \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 2} \right] - 3 \mathcal {L} ^ {- 1} \left[ \frac {s}{s ^ {2} + 1 6} \right] + 5 \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + 4} \right] \\ & = 4 e ^ {2 t} - 3 \cos 4 t + \frac {5}{2} \sin 2 t \end{array}
$$

(2) 用公式(8.23)式，

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {3 s + 1}{(s - 1) (s ^ {2} + 1)} \right] \\ & = \operatorname{Res} \left[ \frac {(3 s + 1) e ^ {s t}}{(s - 1) (s ^ {2} + 1)}, 1 \right] + \operatorname{Res} \left[ \frac {(3 s + 1) e ^ {s t}}{(s - 1) (s ^ {2} + 1)}, i \right] \\ & \quad + \operatorname{Res} \left[ \frac {(3 s + 1) e ^ {s t}}{(s - 1) (s ^ {2} + 1)}, - i \right] \\ & = \lim _ {s \to 1} \frac {(3 s + 1) e ^ {s t}}{s ^ {2} + 1} + \lim _ {s \to i} \frac {(3 s + 1) e ^ {s t}}{(s - 1) (s + i)} + \lim _ {s \to - i} \frac {(3 s + 1) e ^ {s t}}{(s - 1) (s - i)} \\ & = \frac {4}{2} e ^ {t} + \frac {3 i + 1}{- 2 - 2 i} e ^ {i t} + \frac {- 3 i + 1}{- 2 + 2 i} e ^ {- i t} \\ & = 2 e ^ {t} + (- 1 - \frac {1}{2} i) (\cos t + i \sin t) + (- 1 + \frac {1}{2} i) (\cos t - i \sin t) \\ & = 2 e ^ {t} - \cos t + \frac {1}{2} \sin t - \cos t + \frac {1}{2} \sin t \\ & = 2 e ^ {t} - 2 \cos t + \sin t \end{array}
$$

(3) $F(s)$ 部分分式：

$$
\begin{array}{r l} \frac {3 s + 7}{s ^ {2} - 2 s - 3} & = \frac {3 s + 7}{(s - 3) (s + 1)} = \frac {4}{s - 3} - \frac {1}{s + 1} \\ f (t) & = \mathscr {L} ^ {- 1} [ F (s) ] = \mathscr {L} ^ {- 1} \left[ \frac {3 s + 7}{s ^ {2} - 2 s - 3} \right] \end{array}
$$

$$
= \mathcal {L} ^ {- 1} \left[ \frac {4}{s - 3} \right] - \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 1} \right] = 4 e ^ {3 t} - e ^ {- t}
$$

(4) 利用积分性质(8.13)式

$$
\mathscr {L} ^ {- 1} \left(\frac {1}{s ^ {2} + 4}\right) = \frac {1}{2} \sin 2 t
$$

$$
f (t) = \mathscr {L} ^ {- 1} [ F (s) ] = \mathscr {L} ^ {- 1} \left[ \frac {1}{s} \cdot \frac {1}{s ^ {2} + 4} \right] = \frac {1}{2} \int_ {0} ^ {t} \sin 2 \tau d \tau = \frac {1}{4} (1 - \cos 2 t)
$$

(5) 设 $F_{1}(s) = \frac{1}{s^{3}}, F_{2}(s) = \frac{1}{s + 1}$ , 则 $f_{1}(t) = \mathcal{L}^{-1}\left[\frac{1}{s^{3}}\right] = \frac{1}{2} t^{2}, f_{2}(t) = \mathcal{L}^{-1}\left[\frac{1}{s + 1}\right] = \mathrm{e}^{-t}$ , 利用卷积定理(8.22)式,

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} [ F _ {1} (s) \cdot F _ {2} (s) ] = \mathcal {L} ^ {- 1} [ F _ {1} (s) ] * \mathcal {L} ^ {- 1} [ F _ {2} (s) ] \\ & = f _ {1} (t) * f _ {2} (t) = \frac {1}{2} t ^ {2} * e ^ {- t} = \frac {1}{2} \int_ {0} ^ {t} \tau^ {2} e ^ {- (t - \tau)} d \tau \\ & = \frac {1}{2} e ^ {- t} \int_ {0} ^ {t} \tau^ {2} e ^ {\tau} d \tau = \frac {1}{2} e ^ {- t} \left(\tau^ {2} e ^ {\tau} \Big | _ {0} ^ {t} - \int_ {0} ^ {t} 2 \tau e ^ {\tau} d \tau\right) \\ & = \frac {1}{2} e ^ {- t} \left(t ^ {2} e ^ {t} - 2 \tau e ^ {\tau} \Big | _ {0} ^ {t} + 2 \int_ {0} ^ {t} e ^ {\tau} d \tau\right) = \frac {1}{2} e ^ {- t} (t ^ {2} e ^ {t} - 2 t e ^ {t} + 2 e ^ {t} - 2) \\ & = \frac {1}{2} t ^ {2} - t + 1 - e ^ {- t} \end{array}
$$

(6) 因为 $\mathscr{L}^{-1}\left[\frac{1}{s^{2}+1}\right]=\sin t$ ，由微分性质 (8.12) 式， $\mathscr{L}^{-1}\left[\left(\frac{1}{s^{2}+1}\right)^{\prime}\right]=-t\sin t$ ，但

$$
\mathcal {L} ^ {- 1} \left[ \left(\frac {1}{s ^ {2} + 1}\right) ^ {\prime} \right] = \mathcal {L} ^ {- 1} \left[ \frac {- 2 s}{(s ^ {2} + 1) ^ {2}} \right]
$$

所以

$$
\mathcal {L} ^ {- 1} \left[ \frac {s}{(s ^ {2} + 1) ^ {2}} \right] = \frac {1}{2} t \sin t
$$

再由位移性质(8.16)式,得

$$
\mathscr {L} ^ {- 1} \left[ \frac {s + 1}{[ (s + 1) ^ {2} + 1 ] ^ {2}} \right] = \frac {1}{2} e ^ {- t} t \sin t
$$

即

$$
\mathscr {L} ^ {- 1} \left[ \frac {s + 1}{(s ^ {2} + 2 s + 2) ^ {2}} \right] = \frac {1}{2} e ^ {- t} t \sin t
$$

例8.4 求积分 $I = \int_{0}^{+\infty}\frac{\sin x}{x(1 + x^2)}\mathrm{d}x.$ 

分析 这是一个实变量的广义积分, 可以引进参变量 t 使其成为 t 的函数, 取拉氏变换再通过拉氏逆变换当 t=1 时确定出积分 I 的值.

解 设 $f(t) = \int_{0}^{+\infty}\frac{\sin tx}{x(1 + x^2)}\mathrm{d}x$ ，取拉氏变换并交换积分次序得

$$
\begin{array}{r l} F (s) & = \mathcal {L} [ f (t) ] = \int_ {0} ^ {+ \infty} \int_ {0} ^ {+ \infty} \frac {\sin t x}{x (1 + x ^ {2})} \mathrm{d} x \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \int_ {0} ^ {+ \infty} \frac {1}{x (1 + x ^ {2})} \int_ {0} ^ {+ \infty} \sin t x \mathrm{e} ^ {- s t} \mathrm{d} t \mathrm{d} x = \int_ {0} ^ {+ \infty} \frac {1}{x (1 + x ^ {2})} \cdot \frac {x}{s ^ {2} + x ^ {2}} \mathrm{d} x \\ & = \int_ {0} ^ {+ \infty} \frac {1}{(1 + x ^ {2}) (s ^ {2} + x ^ {2})} \mathrm{d} x = \frac {1}{s ^ {2} - 1} \int_ {0} ^ {+ \infty} \left(\frac {1}{1 + x ^ {2}} - \frac {1}{s ^ {2} + x ^ {2}}\right) \mathrm{d} x \\ & = \frac {1}{s ^ {2} - 1} \frac {\pi}{2} \left(1 - \frac {1}{s}\right) = \frac {\pi}{2} \frac {1}{s (s + 1)} = \frac {\pi}{2} \left(\frac {1}{s} - \frac {1}{s + 1}\right) \end{array}
$$

再取拉氏逆变换

$$
f (t) = \mathcal {L} ^ {- 1} [ F (s) ] = \frac {\pi}{2} \left(\mathcal {L} ^ {- 1} \left[ \frac {1}{s} \right] - \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 1} \right]\right) = \frac {\pi}{2} (1 - e ^ {- t})
$$

因而 $I = f(1)$ ，所以

$$
I = \int_ {0} ^ {+ \infty} \frac {\sin x}{x (1 + x ^ {2})} \mathrm{d} x = \frac {\pi}{2} (1 - \mathrm{e} ^ {- 1})
$$

例8.5 求积分方程 $y(t) = t^2 + \int_0^t y(\tau) \sin (t - \tau) \, \mathrm{d}\tau$ 的解.

分析 注意方程右边的积分是方程解与 $\sin t$ 的卷积, 因此对方程两边取拉氏变换, 利用卷积定理, 得出 $y(t)$ 像函数 $Y(s)$ 的代数方程, 求出 $Y(s)$ 再取拉氏逆变换得出原方程的解.

解 原方程可写成

$$
y (t) = t ^ {2} + \sin t * y (t)
$$

设 $Y(s) = \mathcal{L}[y(t)]$ ，将方程两边取拉氏变换并应用卷积定理(8.22)式，得

$$
Y (s) = \frac {2}{s ^ {3}} + \frac {1}{s ^ {2} + 1} Y (s)
$$

解之得

$$
Y (s) = \frac {2 (s ^ {2} + 1)}{s ^ {5}} = \frac {2}{s ^ {3}} + \frac {2}{s ^ {5}}
$$

再取拉氏逆变换，得

$$
y (t) = t ^ {2} + \frac {1}{1 2} t ^ {4}
$$

例 8.6 求解微分方程.

(1) $y''(t) - y'(t) - 6y(t) = 2, y(0) = 1, y'(0) = 0;$ 

(2) $y''(t) + ty'(t) - y(t) = 0, y(0) = 0, y'(0) = 1.$ 

分析 对方程两边取拉氏变换利用微分性质,同时将初始条件代入,得到关于 $y(t)$ 的拉氏变换 $Y(s)$ 的代数方程.解出 $Y(s)$ 后,再取拉氏逆变换得到原方程的解.

解（1）对方程两边取拉氏变换并代入初始条件，得

$$
s ^ {2} Y (s) - s - s Y (s) + 1 - 6 Y (s) = \frac {2}{s}
$$

整理后解出 $Y(s)$ 

$$
Y (s) = \frac {s ^ {2} - s + 2}{s (s - 3) (s + 2)}
$$

再取拉氏逆变换得

$$
\begin{array}{r l}y (t)&= \mathscr {L} ^ {- 1} [ Y (s) ] = \mathscr {L} ^ {- 1} \left[ \frac {s ^ {2} - s + 2}{s (s - 3) (s + 2)} \right]\\&= \operatorname{Res} \left[ \frac {(s ^ {2} - s + 2) e ^ {s t}}{s (s - 3) (s + 2)}, 0 \right] + \operatorname{Res} \left[ \frac {(s ^ {2} - s + 2) e ^ {s t}}{s (s - 3) (s + 2)}, 3 \right]\\&\quad + \operatorname{Res} \left[ \frac {(s ^ {2} - s + 2) e ^ {s t}}{s (s - 3) (s + 2)}, - 2 \right]\\&= \lim _ {s \rightarrow 0} \frac {(s ^ {2} - s + 2) e ^ {s t}}{(s - 3) (s + 2)} + \lim _ {s \rightarrow 3} \frac {(s ^ {2} - s + 2) e ^ {s t}}{s (s + 2)}\\&\quad + \lim _ {s \rightarrow - 2} \frac {(s ^ {2} - s + 2) e ^ {s t}}{s (s - 3)}\\&= - \frac {1}{3} + \frac {8}{1 5} e ^ {3 t} + \frac {4}{5} e ^ {- 2 t}\end{array}
$$

(2) 这是一个变系数二阶微分方程, 两边取拉氏变换, 注意

$$
\mathscr {L} [ t y ^ {\prime} (t) ] = - \frac {\mathrm{d} \mathscr {L} [ y ^ {\prime} (t) ]}{\mathrm{d} s} = \frac {\mathrm{d} s Y (s)}{\mathrm{d} s}
$$

将方程两边取拉氏变换并代入初始条件

$$
s ^ {2} Y (s) - 1 - \frac {\mathrm{d}}{\mathrm{d} s} [ s Y (s) ] - Y (s) = 0
$$

这是一个 $Y(s)$ 的一阶方程，很容易求出它的解

$$
Y (s) = \frac {1}{s ^ {2}} + \frac {c}{s ^ {2}} e ^ {\frac {1}{2} s ^ {2}}
$$

$c$ 为积分常数，由初值定理

$$
\lim _ {s \rightarrow \infty} s Y (s) = y \left(0 ^ {+}\right)
$$

得

$$
\lim _ {s \rightarrow \infty} Y (s) = 0
$$

因此 $c = 0, Y(s) = \frac{1}{s}, y(t) = \mathcal{L}^{-1}\left[\frac{1}{s}\right] = t.$ 

## 三、测试题

1. 单项选择题.

(1) 设 $f(t)=\mathrm{e}^{-t}\sin5t$ ，则 $F(s)=\mathcal{L}[f(t)]=(\quad)$ .
A. $\frac{5}{(s+1)^{2}+25};$ B. $\frac{s+1}{(s+1)^{2}+25};$ 

C. $\frac{5}{(s - 1)^2 + 25}$ ; D. $\frac{s - 1}{(s - 1)^2 + 25}$ . 

(2) 已知 $\mathcal{L}[\operatorname{erf}\sqrt{t}]=\frac{1}{s\sqrt{s+1}}$ ，则 $\mathcal{L}[e^{t}\operatorname{erf}\sqrt{t}]=(\quad)$ .
A. $\frac{e^{s}}{s\sqrt{s+1}}$ ; B. $\frac{e^{-s}}{s\sqrt{s+1}}$ ;
C. $\frac{1}{\sqrt{s}(s-1)}$ ; D. $\frac{1}{(s+1)\sqrt{s+2}}$ 

(3) 已知 $\mathcal{L}[tf(t)]=\frac{2s}{(s^{2}+1)^{2}}$ ，则 $\mathcal{L}[e^{-t}f(2t)]=(\quad)$ .
A. $\frac{2}{s^{2}+4};$ B. $\frac{2}{(s+1)^{2}+4};$ C. $\frac{2}{(s-1)^{2}+4};$ D. $\frac{e^{-s}}{s^{2}+4}.$ 

(4) 设 $f(t)=(t-a)u(t-a)$ ，则 $F(s)=\mathcal{L}[f(t)]=(\quad)$ .
A. $\frac{e^{as}}{s^{2}};$ B. $\frac{1}{(s+a)^{2}};$ C. $\frac{1}{(s-a)^{2}};$ D. $\frac{e^{-as}}{s^{2}}.$ 

(5) 设 $F(s)=\frac{\mathrm{e}^{-5s}}{(s-2)^{4}}$ ，则 $f(t)=\mathcal{L}^{-1}[F(s)]=(\quad)$ .
A. $\frac{1}{6}(t-5)^{3}\mathrm{e}^{2(t-5)}u(t-5);$ B. $\frac{1}{6}t^{3}e^{2t}u(t);$ C. $\frac{1}{6}(t-2)^{3}\mathrm{e}^{5(t-2)}u(t-2);$ D. $\frac{1}{6}(t+5)^{3}\mathrm{e}^{2(t+5)}u(t+5).$ 

(6) 设 $F(s)=\frac{2s^{2}-4}{(s+1)(s-2)(s-3)}$ ，则 $f(t)=\mathcal{L}^{-1}[F(s)]=(\quad)$ .
A. $-\frac{1}{6}t\mathrm{e}^{-t}+\frac{4}{3}\mathrm{e}^{2t}+\frac{7}{2}t\mathrm{e}^{3t};$ B. $-\frac{1}{2}\mathrm{e}^{-t}-\frac{4}{3}\mathrm{e}^{2t}+\frac{7}{2}\mathrm{e}^{3t};$ C. $-\frac{1}{6}t^{2}e^{-t}+\frac{4}{3}te^{2t}+\frac{7}{2}e^{3t};$ D. $-\frac{1}{6}e^{-t}-\frac{4}{3}e^{2t}+\frac{7}{2}e^{3t}.$ 

(7) 设 $F(s)=\frac{-5}{(s+1)^{2}+25}$ ，则 $f(t)=\mathcal{L}^{-1}[F(s)]=(\quad)$ .
A. $e^{-t}\cos5t;$ B. $e^{-t}\sin(-5t);$ C. $e^{t}\cos(-5t);$ D. $e^{t}\sin5t$ .

(8) 已知 $F(s)=\frac{1-\mathrm{e}^{sT}}{s+1}$ ，则 $f(t)=\mathcal{L}^{-1}[F(s)]=(\quad)$ .
A. $tu(t)-(t-T)u(t-T);$ B. $e^{t}u(t)-e^{t-T}u(t-T);$ C. $e^{-t}u(t)-e^{-(t-T)}u(t-T);$ D. $-tu(t)+(t-T)u(t-T).$ 

(9) 已知 $F(s) = \frac{s^2}{s^2 + 1}$ ，则 $f(t) = \mathcal{L}^{-1}[F(s)] = (\quad)$ .

A. $\delta (t) + \cos t;$ B. $\delta (t) - \cos t;$ C. $\delta (t) + \sin t;$ D. $\delta (t) - \sin t.$ 

(10) 已知 $F(s)=\frac{\mathrm{e}^{-(s-2)}}{s+2}$ ，则 $f(t)=\mathcal{L}^{-1}[F(s)]=(\quad)$ .
A. $e^{-2t}u(t-1);$ B. $e^{-2(t-1)}u(t-1);$ C. $e^{-2(t-2)}u(t-1);$ D. $e^{-2t}u(t-2).$ 

(11) 已知 $f(t)=t^{n}\mathrm{e}^{-at}u(t)$ ，则 $F(s)=\mathcal{L}[f(t)]$ 的收敛域为（）.
A. Re s > a; B. Re s > -a;
C. Re s > 0; D. Re s < -a.

(12) 设 $f(t)=\mathcal{L}^{-1}[F(s)]$ ，则 $\mathcal{L}^{-1}[sF'(s)]=(\quad)$ .
A. $-tf'(t)-f(t);$ B. $tf(t)-f'(t);$ C. $tf'(t)+f(t);$ D. $-tf(t)+f'(t).$ 

2. 填空题.

(1) $f(t)$ 的拉氏变换 $F(s) = \frac{1}{s^2 + s - 1}$ , 则函数 $y(t) = \mathrm{e}^{-2t} f(3t)$ 的拉氏变换 $Y(s) = \underline{\hspace{2cm}}$ .

(2) 设 $f(t) = \begin{cases} t, & 0 < t < 1 \\ 0, & 1 < t < 2 \end{cases}$ ，且对于所有 $t > 0$ 满足 $f(t + 2) = f(t)$ . 则 $F(s) = \mathcal{L}[f(t)] =$ ____.

(3) 已知 $f(t) = \begin{cases} t^2, & 0 < t \leqslant 1 \\ 0, & t > 1 \end{cases}$ ，则 $\mathcal{L}[f'(t)] =$ ____.

(4) 设 $f(t) = \begin{cases} (t - 1)^2, & t > 1 \\ 0, & 0 < t < 1 \end{cases}$ ，则 $F(s) = \mathcal{L}[f(t)] =$ ____.

(5) 若 $\mathcal{L}[f(t)]=\frac{\mathrm{e}^{-\frac{1}{s}}}{s}$ ，则 $\mathcal{L}[\mathrm{e}^{-t}f(3t)]=$ ____.

(6) 若 $\mathcal{L}[f''(t)] = \operatorname{arccots}$ , 且 $f(0) = 2$ , $f'(0) = -1$ , 则 $\mathcal{L}[f(t)] =$ ____.

(7) 已知 $F(s) = \frac{1}{s^2 - 2s + 5}$ ，则 $f(t) = \mathcal{L}^{-1}[F(s)] =$ ____.

(8) 已知 $F(s) = \frac{\mathrm{e}^{-\frac{\pi s}{3}}}{s^2 + 1}$ ，则 $f(t) = \mathcal{L}^{-1}[F(s)] =$ ____.

(9) 已知 $F(s) = \frac{2s}{4s^2 + 16}$ ，则 $f(t) = \mathcal{L}^{-1}[F(s)] =$ ____.

(10) 若 $F(s) = \ln \left(1 + \frac{1}{s^2}\right)$ , 那么 $f(t) = \mathcal{L}^{-1}[F(s)] = \_\_\_\_$ , $\mathcal{L}^{-1}\left[\frac{1}{s}\ln \left(1 + \frac{1}{s^2}\right)\right] = \_\_\_\_$ .

(11) 设 $F(s)=\frac{1}{s(s^{2}+1)}$ ，则 $f(t)=\mathcal{L}^{-1}[F(s)]=$ ____.

3. 计算积分：(1) $\int_{0}^{+\infty} t \mathrm{e}^{-2t} \cos t \mathrm{d}t$ ； (2) $\int_{0}^{+\infty} \frac{\mathrm{e}^{-t} - \mathrm{e}^{-3t}}{t} \mathrm{d}t$ .

4. 求下列函数的拉氏变换.
(1) $3\sqrt[3]{t}+4e^{2t}$ ; (2) $2u(t-1)+3u(t-2)$ .

5. 求下列函数的拉氏逆变换.
(1) $\frac{s+1}{s(s^{2}+s-6)}$ ; (2) $\frac{2e^{-s}-e^{-2s}}{s}$ .

6. 求解微分方程 $y'' - 3y' + 2y = 2\mathrm{e}^{-t}, y(0) = 2, y'(0) = -1$ .

7. 若 $f(t) = \mathcal{L}^{-1}[F(s)]$ ，证明：

(1) $\mathcal{L}^{-1}[sF'(s)] = -tf'(t) - f(t)$ ; 

(2) $\mathcal{L}^{-1}[s^2 F''(s)] = t^2 f''(t) + 4tf'(t) + 2f(t)$ . 

8. 解积分方程 $y(t) = a\sin t + \int_{0}^{t}\sin (t - \tau)y(\tau)\mathrm{d}\tau.$ 

9. 解变系数常微分方程 $ty'' + (1 - 2t)y' - 2y = 0,\quad y(0) = 1,y'(0) = 2.$ 

## 四、测试题解答

1. 单项选择题.

(1) A. 因为 $\mathcal{L}[\sin 5t] = \frac{5}{s^2 + 25}$ , 再由位移性质 (8.16) 式 $\mathcal{L}[e^{-t}\sin 5t] = \frac{5}{(s + 1)^2 + 25}$ .

(2) C. $\operatorname{erf} \sqrt{t} = \frac{2}{\sqrt{\pi}} \int_{0}^{\sqrt{t}} \mathrm{e}^{-x^2} \, \mathrm{d}x$ 称为误差函数，由位移性质， $\mathcal{L}[\mathrm{e}^t \operatorname{erf} \sqrt{t}] = \frac{1}{\sqrt{s}(s - 1)}$ .

(3) B. 由像函数的微分性质(8.12)式 $\mathcal{L}[-tf(t)] = F'(s)$ 得到 $F(s) = \mathcal{L}[f(t)] = \int \frac{-2s}{(s^2 + 1)^2} \mathrm{d}s = \frac{1}{s^2 + 1} + c$ ，由初值定理(8.19)可确定 $c = 0$ ，由相似性质(8.18) $\mathcal{L}[f(2t)] = \frac{1}{2} \cdot \frac{1}{\left(\frac{s}{2}\right)^2 + 1} = \frac{2}{s^2 + 4}$ . 再由位移性质得(8.16)式 $\mathcal{L}[e^{-t}f(2t)] = \frac{2}{(s + 1)^2 + 4}$ .

(4) D. 因为 $\mathcal{L}[t] = \frac{1}{s^2}$ 由延迟性质(8.17)式, $\mathcal{L}[t - a] = \frac{\mathrm{e}^{-as}}{s^2}$ .

(5) A. 因为由位移性质(8.16)式 $\mathcal{L}^{-1}\left[\frac{1}{(s - 2)^4}\right] = \mathrm{e}^{2t}\mathcal{L}^{-1}\left[\frac{1}{s^4}\right] = \frac{t^3\mathrm{e}^{2t}}{3!}$ , 再由延迟性质(8.17)式 $\mathcal{L}^{-1}\left[\frac{\mathrm{e}^{-5s}}{(s - 2)^4}\right] = \frac{1}{6}(t - 5)\mathrm{e}^{3(t - 5)}u(t - 5)$ .

(6) D. 由 (8.23) 式 $f(t) = \operatorname{Res}[F(s)\mathrm{e}^{st}, -1] + \operatorname{Res}[F(s)\mathrm{e}^{st}, 2] + \operatorname{Res}[F(s)\mathrm{e}^{st}, 3] = \lim_{s \to -1} \frac{(2s^2 - 4)\mathrm{e}^{st}}{(s - 2)(s - 3)} + \lim_{s \to 2} \frac{(2s^2 - 4)\mathrm{e}^{st}}{(s + 1)(s - 3)} + \lim_{s \to 3} \frac{(2s^2 - 4)\mathrm{e}^{st}}{(s + 1)(s - 2)} = -\frac{1}{6}\mathrm{e}^{-t} - \frac{4}{3}\mathrm{e}^{2t} + \frac{7}{2}\mathrm{e}^{3t}$ .

(7) B. $\mathcal{L}^{-1}\left[\frac{-5}{s^{2}+(-5)^{2}}\right]=\sin(-5t)$ 由位移性质 (8.16) 式 $\mathcal{L}^{-1}\left[\frac{-5}{(s+1)^{2}+(-5)^{2}}\right]=\mathrm{e}^{-t}\sin(-5t).$ 

(8) C. $F(s) = \frac{1 - \mathrm{e}^{sT}}{s + 1} = \frac{1}{s + 1} - \frac{\mathrm{e}^{sT}}{s + 1}, \mathcal{L}^{-1}\left[\frac{1}{s + 1}\right] = \mathrm{e}^{-t}$ ，由延迟性质(8.17)式， $\mathcal{L}^{-1}\left[\frac{\mathrm{e}^{sT}}{s + 1}\right] = \mathrm{e}^{-(t - T)}u(t - T)$ 

(9) D. $F(s) = \frac{s^2 + 1 - 1}{s^2 + 1} = 1 - \frac{1}{s^2 + 1}, f(t) = \mathcal{L}^{-1}[F(s)] = \mathcal{L}^{-1}[1] - \mathcal{L}^{-1}\left[\frac{1}{s^2 + 1}\right] = \delta (t) - \sin t.$ 

(10) C. 因为 $\mathcal{L}^{-1}\left[\frac{1}{s + 2}\right] = \mathrm{e}^{-2t}$ , 由延迟性质 (8.17) 式, $\mathcal{L}^{-1}\left[\frac{\mathrm{e}^{-(s - 2)}}{s + 2}\right] = \mathcal{L}^{-1}\left[\frac{\mathrm{e}^2}{s + 2}\mathrm{e}^{-s}\right] = \mathrm{e}^2\mathrm{e}^{-2(t - 1)}u(t - 1) = \mathrm{e}^{-2(t - 2)}u(t - 1)$ .

(11) B. Re s > -a. 

(12) A. 由像函数的微分性质(8.12)式 $\mathcal{L}^{-1}[F'(s)] = -tf(t)$ , 再由微分性质(8.11)式得 $\mathcal{L}^{-1}[sF'(s)] = (-tf(t))' = -tf'(t) - f(t)$ .

2. 填空题.

(1) $\frac{3}{s^2 + 7s + 1}, F(s) = \mathcal{L}[f(t)] = \frac{1}{s^2 + s - 1}$ . 由相似性质(8.18)式，

$$
\mathscr {L} [ f (3 t) ] = \frac {1}{3} \frac {1}{\left(\frac {s}{3}\right) ^ {2} + \frac {s}{3} - 1} = \frac {3}{s ^ {2} + 3 s - 9}
$$

再由位移性质(8.16)式

$$
\mathscr {L} \left[ e ^ {- 2 t} f (3 t) \right] = \frac {3}{(s + 2) ^ {2} + 3 (s + 2) - 9} = \frac {3}{s ^ {2} + 7 s + 1}
$$

(2) $\frac{1 - \mathrm{e}^{-s}(s + 1)}{s^2(1 - \mathrm{e}^{-2s})}$ . 这是一个周期为2的周期函数，由(8.8)式，

$$
\mathcal {L} [ f (t) ] = \frac {1}{1 - \mathrm{e} ^ {- 2 s}} \int_ {0} ^ {2} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{1 - \mathrm{e} ^ {- 2 s}} \int_ {0} ^ {1} t \mathrm{e} ^ {- s t} \mathrm{d} t
$$

$$
= \frac {1}{1 - \mathrm{e} ^ {- 2 s}} \left[ - \frac {\mathrm{e} ^ {- s}}{s} - \frac {1}{s ^ {2}} (\mathrm{e} ^ {- s} - 1) \right] = \frac {1 - \mathrm{e} ^ {- s} (s + 1)}{s ^ {2} (1 - \mathrm{e} ^ {- 2 s})}
$$

(3) $\frac{2(1 - \mathrm{e}^{-s})}{s}$ . $f''(t) = \begin{cases} 2, & 0 < t \leqslant 1 \\ 0, & 1 < t < 2 \end{cases}, \mathcal{L}[f''(t)] = \int_0^1 2\mathrm{e}^{-st}\mathrm{d}t = \frac{2(1 - \mathrm{e}^{-s})}{s}$ . 这里 $f(t)$ 在 $t = 1$ 处间断，因此不能用公式 $\mathcal{L}[f''(t)] = s^2 F(s) - sf(0) - f'(0)$ .

(4) $\frac{2\mathrm{e}^{-s}}{s^3}$ . 设 $f_{1}(t) = t^{2} - \mathcal{L}[f_{1}(t)] = \frac{2}{s^{3}}$ 利用位移性质(8.16)式, $\mathcal{L}[f(t)] = \mathcal{L}[f_{1}(t - 1)u(t - 1)] = \frac{2\mathrm{e}^{-s}}{s^{3}}$ .

(5) $\frac{\mathrm{e}^{-\frac{3}{s + 1}}}{s + 1}$ . 利用相似性质(8.18)式，

$$
\mathcal {L} [ f (3 t) ] = \frac {1}{3} \cdot \frac {\mathrm{e} ^ {- \frac {1}{s}}}{\frac {s}{3}} = \frac {\mathrm{e} ^ {- \frac {3}{s}}}{s}
$$

再利用位移性质(8.16)式，

$$
\mathscr {L} \left[ e ^ {- t} f (3 t) \right] = \frac {e ^ {- \frac {3}{s + 1}}}{s + 1}
$$

(6) $\frac{2s - 1 + \operatorname{arccots}}{s^2}$ . 利用微分性质(8.11)式，

$$
\mathcal {L} [ f ^ {\prime \prime} (t) ] = s ^ {2} \mathcal {L} [ f (t) ] - s f (0) - f ^ {\prime} (0)
$$

(7) $\frac{1}{2}\mathrm{e}^t\sin 2t$ .因为 $\mathcal{L}^{-1}\left[\frac{1}{s^2 + 4}\right] = \frac{1}{2}\sin 2t$ 故

$$
\mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} - 2 s + 5} \right] = \mathcal {L} ^ {- 1} \left[ \frac {1}{(s - 1) ^ {2} + 4} \right] = \frac {1}{2} e ^ {t} \sin 2 t
$$

(8) $\left\{ \begin{array}{ll} \sin \left(t - \frac{\pi}{3}\right), & t > \frac{\pi}{3} \\ 0, & t < \frac{\pi}{3} \end{array} \right.$ . 因为 $\mathcal{L}^{-1}\left[\frac{1}{s^2 + 1}\right] = \sin t$ 利用位移性质(8.16)式， $\mathcal{L}^{-1}\left[\frac{\mathrm{e}^{-\frac{\pi s}{3}}}{s^2 + 1}\right] = u\left(t - \frac{\pi}{3}\right)\sin \left(t - \frac{\pi}{3}\right)$ .

(9) $\frac{1}{2}\cos 2t$ . 已知 $\mathcal{L}^{-1}\left[\frac{s}{s^2 + 16}\right] = \cos 4t$ ，故利用相似性质(8.16)式，

$$
\mathcal {L} ^ {- 1} \left[ \frac {2 s}{(2 s) ^ {2} + 1 6} \right] = \frac {1}{2} \cos \frac {4 t}{2} = \frac {1}{2} \cos 2 t
$$

$$
\frac {2 (1 - \cos t)}{t}, 2 \int_ {0} ^ {t} \frac {1 - \cos u}{u} \mathrm{d} u. F ^ {\prime} (s) = \frac {- 2}{s (s ^ {2} + 1)} = - 2 \left(\frac {1}{s} - \frac {s}{s ^ {2} + 1}\right). \tag {10}
$$

$\mathcal{L}^{-1}[F'(s)] = -2(1 - \cos t) = -tf(t),\quad \text{故} f(t) = \frac{2(1 - \cos t)}{t},$ $\mathcal{L}^{-1}\left[\frac{1}{s}\ln \left(1 + \frac{1}{s^2}\right)\right] = \int_0^t\frac{2(1 - \cos u)}{u}\mathrm{d}u = 2\int_0^t\frac{1 - \cos u}{u}\mathrm{d}u.$ 

(11) $1 - \cos t$ . 因 $\mathcal{L}^{-1}\left[\frac{1}{s^2 + 1}\right] = \sin t$ ，利用积分性质（8.13）式 $\mathcal{L}^{-1}\left[\frac{1}{s(s^2 + 1)}\right] = \int_0^t \sin u \, \mathrm{d}u = 1 - \cos t$ .

3. 解 (1)

$$
\begin{array}{r l} \mathcal {L} [ t \cos t ] & = \int_ {0} ^ {+ \infty} t e ^ {- s t} \cos t d t \\ & = - \frac {d}{d s} \mathcal {L} [ \cos t ] = - \frac {d}{d s} \left(\frac {s}{s ^ {2} + 1}\right) = \frac {s ^ {2} - 1}{(s ^ {2} + 1) ^ {2}} \end{array}
$$

令 $s = 2$ ，得 $\int_0^{+\infty}t\mathrm{e}^{-2t}\cos t\mathrm{d}t = \frac{3}{25}.$ 

(2) 设 $f(t) = \mathrm{e}^{-t} - \mathrm{e}^{-3t}$ ，则 $F(s) = \mathcal{L}[f(t)] = \frac{1}{s + 1} - \frac{1}{s + 3}$ ，由积分性质 (8.14) 式，

$$
\mathcal {L} \left[ \frac {\mathrm{e} ^ {- t} - \mathrm{e} ^ {- 3 t}}{t} \right] = \int_ {s} ^ {\infty} \left(\frac {1}{u + 1} - \frac {1}{u + 3}\right) \mathrm{d} u
$$

或

$$
\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- s t} \left(\frac {\mathrm{e} ^ {- t} - \mathrm{e} ^ {- 3 t}}{t}\right) \mathrm{d} t = \ln \left(\frac {s + 3}{s + 1}\right)
$$

取 $s \to 0^{+}$ , 可得 $\int_{0}^{+\infty} \frac{\mathrm{e}^{-t} - \mathrm{e}^{-3t}}{t} \mathrm{d}t = \ln 3$ .

4. 解 (1)

$$
\mathscr {L} \left[ 3 \sqrt [ 3 ]{t} + 4 \mathrm{e} ^ {2 t} \right] = 3 \mathscr {L} \left[ \sqrt [ 3 ]{t} \right] + 4 \mathscr {L} \left[ \mathrm{e} ^ {2 t} \right] = \frac {\Gamma \left(\frac {1}{3}\right)}{s ^ {\frac {4}{3}}} + \frac {4}{s - 2}
$$

(2) 

$$
\begin{array}{r l} \mathcal {L} [ 2 u (t - 1) + 3 u (t - 2) ] & = 2 \mathcal {L} [ u (t - 1) ] + 3 [ u (t - 2) ] \\ & = \frac {2}{s} \mathrm{e} ^ {- s} + \frac {3}{s} \mathrm{e} ^ {- 2 s} \end{array}
$$

5. 解 (1)

$$
\frac {s + 1}{s (s ^ {2} + s - 6)} = \frac {s + 1}{s (s + 3) (s - 2)}
$$

$$
\begin{array}{r l}f (t)&= \mathcal {L} ^ {- 1} \left[ \frac {s + 1}{s (s ^ {2} + s - 6)} \right]\\&= \operatorname{Res} \left[ \frac {(s + 1) e ^ {s t}}{s (s + 3) (s - 2)}, 0 \right] + \operatorname{Res} \left[ \frac {(s + 1) e ^ {s t}}{s (s + 3) (s - 2)}, - 3 \right]\\&+ \operatorname{Res} \left[ \frac {(s + 1) e ^ {s t}}{s (s + 3) (s - 2)}, 2 \right]\\&= \lim _ {s \rightarrow 0} \frac {(s + 1) e ^ {s t}}{(s + 3) (s - 2)} + \lim _ {s \rightarrow - 3} \frac {(s + 1) e ^ {s t}}{s (s - 2)} + \lim _ {s \rightarrow 2} \frac {(s + 1) e ^ {s t}}{s (s + 3)}\end{array}
$$

$$
= - \frac {1}{6} + \frac {3}{1 0} \mathrm{e} ^ {2 t} - \frac {2}{1 5} \mathrm{e} ^ {- 3 t}
$$

(2) 

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {2 \mathrm{e} ^ {- s} - \mathrm{e} ^ {- 2 s}}{s} \right] = 2 \mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- s}}{s} \right] - \mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- 2 s}}{s} \right] \\ & = 2 u (t - 1) - u (t - 2) \end{array}
$$

6. 解 方程两边取拉氏变换并代入初始条件，

$$
s ^ {2} Y (s) - 2 s + 1 - 3 (s Y (s) - 2) + 2 Y (s) = 2 \frac {1}{s + 1}
$$

整理得

$$
(s ^ {2} - 3 s + 2) \dot {Y} (s) = \frac {2 s ^ {2} - 5 s - 5}{s + 1}
$$

$$
Y (s) = \frac {2 s ^ {2} - 5 s - 5}{(s + 1) (s - 1) (s - 2)}
$$

取拉氏逆变换

$$
\begin{array}{l}y (t) = \mathscr {L} ^ {- 1} \left[ \frac {2 s ^ {2} - 5 s - 5}{(s + 1) (s - 1) (s - 2)} \right]\\= \operatorname{Res} \left[ \frac {(2 s ^ {2} - 5 s - 5) e ^ {s t}}{(s + 1) (s - 1) (s - 2)}, - 1 \right] + \operatorname{Res} \left[ \frac {(2 s ^ {2} - 5 s - 5) e ^ {s t}}{(s + 1) (s - 1) (s - 2)}, 1 \right]\\+ \operatorname{Res} \left[ \frac {(2 s ^ {2} - 5 s - 5) e ^ {s t}}{(s + 1) (s - 1) (s - 2)}, 2 \right]\\= \lim _ {s \rightarrow - 1} \frac {(2 s ^ {2} - 5 s - 5) e ^ {s t}}{(s - 1) (s - 2)} + \lim _ {s \rightarrow 1} \frac {(2 s ^ {2} - 5 s - 5) e ^ {s t}}{(s + 1) (s - 2)} + \lim _ {s \rightarrow 2} \frac {(2 s ^ {2} - 5 s - 5) e ^ {s t}}{(s + 1) (s - 1)}\\= \frac {1}{3} e ^ {- t} + 4 e ^ {t} - \frac {7}{3} e ^ {2 t}\end{array}
$$

为原方程的解.

7. 证 利用微分性质.

(1) 

$$
\begin{array}{r l} \mathcal {L} [ - t f ^ {\prime} (t) - f (t) ] & = - \mathcal {L} [ t f ^ {\prime} (t) ] - \mathcal {L} [ f (t) ] \\ & = \frac {\mathrm{d}}{\mathrm{d} s} (\mathcal {L} [ f ^ {\prime} (t) ]) - F (s) \\ & = \frac {\mathrm{d}}{\mathrm{d} s} [ s F (s) - f (0) ] - F (s) \\ & = F (s) + s F ^ {\prime} (s) - F (s) = s F ^ {\prime} (s) \end{array}
$$

$$
\begin{array}{r l} & {\mathcal {L} [ t ^ {2} f ^ {\prime \prime} (t) + 4 t f ^ {\prime} (t) + 2 f (t) ]} \\ & {= \mathcal {L} [ t ^ {2} f ^ {\prime \prime} (t) ] + 4 \mathcal {L} [ t f ^ {\prime} (t) ] + 2 \mathcal {L} [ f (t) ]} \\ & {= \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} (\mathcal {L} [ f ^ {\prime \prime} (t) ]) - 4 \frac {\mathrm{d}}{\mathrm{d} s} (\mathcal {L} [ f ^ {\prime} (t) ]) + 2 F (s)} \\ & {= \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} (s ^ {2} F (s) - s f (0) - f ^ {\prime} (0)) - 4 \frac {\mathrm{d}}{\mathrm{d} s} (s F (s) - f (0))} \\ & {= 2 F (s) + 2 s F ^ {\prime} (s) + 2 s F ^ {\prime} (s) + s ^ {2} F ^ {\prime \prime} (s) - 4 F (s) - 4 s F ^ {\prime} (s) + 2 F (s)} \end{array}
$$

$$
= s ^ {2} F ^ {\prime \prime} (s)
$$

8. 解 方程两边取拉氏变换, 并利用卷积定理, 得

$$
Y (s) = \frac {a}{s ^ {2} + 1} + \frac {1}{s ^ {2} + 1} \cdot Y (s)
$$

整理得

$$
Y (s) = \frac {a}{s ^ {2} + 1} \cdot \frac {s ^ {2} + 1}{s ^ {2}} = \frac {a}{s ^ {2}}
$$

再取拉氏逆变换得

$$
y (t) = \mathscr {L} ^ {- 1} \left[ \frac {a}{s ^ {2}} \right] = a t
$$

9. 解 方程两边取拉氏变换，并代入初始条件及利用微分性质得

$$
\begin{array}{l} - \frac {\mathrm{d}}{\mathrm{d} s} \mathcal {L} [ y ^ {\prime \prime} ] + \mathcal {L} [ y ^ {\prime} ] + 2 \frac {\mathrm{d}}{\mathrm{d} s} \mathcal {L} [ y ^ {\prime} ] - 2 \mathcal {L} [ y ] = 0 \\ - \frac {\mathrm{d}}{\mathrm{d} s} [ s ^ {2} Y (s) - s - 2 ] + s Y (s) - 1 + 2 \frac {\mathrm{d}}{\mathrm{d} s} [ s Y (s) - 1 ] - 2 Y (s) = 0 \\ - 2 s Y (s) - s ^ {2} Y ^ {\prime} (s) + 1 + s Y (s) - 1 + 2 Y (s) + 2 s Y ^ {\prime} (s) - 2 Y (s) = 0 \end{array}
$$

整理得

$$
(2 s - s ^ {2}) Y ^ {\prime} (s) - s Y (s) = 0
$$

这是一阶齐线性方程

$$
Y (s) = c \mathrm{e} ^ {\int \frac {1}{2 - s} \mathrm{d} s} = - c \frac {1}{s - 2}
$$

再取拉氏逆变换得

$$
y (t) = - c \mathrm{e} ^ {2 t}
$$

由初始条件 $y(0)=1$ 得 c=-1.

故原方程的解为

$$
y (t) = \mathrm{e} ^ {2 t}
$$

## 五、教科书习题八解答

## A 类

1. 用定义求下列函数的拉氏变换，并用查表的方法来验证结果.

(1) $f(t)=\sin\frac{t}{3}$ ; 

(2) $f(t) = \mathrm{e}^{-2t}$ ; 

(3) $f(t) = t^2$ ; 

(4) $f(t) = \sin t\cos t$ 

(5) $f(t) = \mathrm{sh}kt$ ; 

(6) $f(t) = \cos^2 t$ . 

解 (1) $\mathcal{L}[f(t)] = \int_{0}^{+\infty}\sin \frac{t}{3}\mathrm{e}^{-st}\mathrm{d}t = \int_{0}^{+\infty}\frac{(\mathrm{e}^{\frac{\mathrm{i}t}{3}} - \mathrm{e}^{\frac{-\mathrm{i}t}{3}})\mathrm{e}^{-st}}{2\mathrm{i}}\mathrm{d}t$ 

$$
\begin{array}{l} = \frac {1}{2 \mathrm{i}} \int_ {0} ^ {+ \infty} \left(\mathrm{e} ^ {- \left(s - \frac {\mathrm{i}}{3}\right) t} - \mathrm{e} ^ {- \left(s + \frac {\mathrm{i}}{3}\right) t}\right) \mathrm{d} t \\ = \frac {1}{2 \mathrm{i}} \left[ \left. \mathrm{e} ^ {- \left(s - \frac {\mathrm{i}}{3}\right) t} \right| _ {0} ^ {+ \infty} - \left. \mathrm{e} ^ {- \left(s + \frac {\mathrm{i}}{3}\right) t} \right| _ {0} ^ {+ \infty} \right] \\ = \frac {1}{2 \mathrm{i}} \left[ \frac {1}{s - \frac {\mathrm{i}}{3}} - \frac {1}{s + \frac {\mathrm{i}}{3}} \right] = \frac {1}{2 \mathrm{i}} \frac {s + \frac {\mathrm{i}}{3} - s + \frac {\mathrm{i}}{3}}{\left(s - \frac {\mathrm{i}}{3}\right) \left(s + \frac {\mathrm{i}}{3}\right)} \\ = \frac {\frac {1}{3}}{s ^ {2} + \frac {1}{9}} = \frac {3}{9 s ^ {2} + 1} (\text {Re} s > 0) \end{array}\tag{2}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- 2 t} \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- (s + 2) t} \mathrm{d} t \\ & = \frac {\mathrm{e} ^ {- (s + 2) t} | _ {0} ^ {+ \infty}}{- (s + 2)} = \frac {1}{s + 2} \quad (\text { Re } s > - 2) \end{array}\tag{3}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} t ^ {2} \mathrm{e} ^ {- s t} \mathrm{d} t = - \left. \frac {\mathrm{e} ^ {- s t}}{s} t ^ {2} \right| _ {0} ^ {+ \infty} + \frac {1}{s} \int_ {0} ^ {+ \infty} 2 t \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = - \frac {2}{s ^ {2}} t \mathrm{e} ^ {- s t} \Big | _ {0} ^ {+ \infty} + \frac {2}{s ^ {2}} \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = - \frac {2}{s ^ {3}} \mathrm{e} ^ {- s t} \Big | _ {t = 0} ^ {+ \infty} = \frac {2}{s ^ {2}} (\text {Re} s > 0) \end{array}\tag{4}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} \sin t \cos t e ^ {- s t} d t = \frac {1}{2} \int_ {0} ^ {+ \infty} \sin 2 t e ^ {- s t} d t \\ & = \frac {1}{4 i} \int_ {0} ^ {+ \infty} [ e ^ {- (s - 2 i) t} - e ^ {- (s + 2 i) t} ] d t \\ & = \frac {1}{4 i} \left[ \frac {e ^ {- (s - 2 i) t}}{- (s - 2 i)} - \frac {e ^ {- (s + 2 i) t}}{- (s + 2 i)} \right] \\ & = \frac {1}{4 i} \left(\frac {1}{s - 2 i} - \frac {1}{s + 2 i}\right) = \frac {1}{s ^ {2} + 4} \quad (\text {Re} s > 0) \end{array}\tag{5}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} \mathrm{sh} k t \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \frac {\mathrm{e} ^ {k t} - \mathrm{e} ^ {- k t}}{2} \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {1}{2} \left(\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- (s - k) t} \mathrm{d} t - \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- (s + k) t} \mathrm{d} t\right) \\ & = \frac {1}{2} \left[ \frac {\mathrm{e} ^ {- (s - k) t}}{- (s - k)} - \frac {\mathrm{e} ^ {- (s + k) t}}{- (s + k)} \right] ^ {+ \infty} \end{array}
$$

$$
= \frac {1}{2} \left(\frac {1}{s - k} - \frac {1}{s + k}\right) = \frac {k}{s ^ {2} - k ^ {2}} \quad (\text { Re } s > \max \{k, - k \})
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} \cos^ {2} t e ^ {- s t} d t = \frac {1}{2} \int_ {0} ^ {+ \infty} (1 + \cos 2 t) e ^ {- s t} d t \\ & = \frac {1}{2} \left(\int_ {0} ^ {+ \infty} e ^ {- s t} d t + \int_ {0} ^ {+ \infty} \cos 2 t e ^ {- s t} d t\right) \\ & = \frac {1}{2} \left(\frac {1}{s} + \frac {s}{s ^ {2} + 4}\right) = \frac {s ^ {2} + 2}{s (s ^ {2} + 4)} (\text { Re } s > 0) \end{array}
$$

## 2. 求下列函数的拉氏变换.

(1) $f(t) = \begin{cases} 3, & 0 \leqslant t < 2 \\ -1, & 2 \leqslant t < 4; \\ 0, & t \geqslant 4. \end{cases}$ (2) $f(t) = \begin{cases} t + 1, & 0 < t < 3 \\ 0, & t \geqslant 3. \end{cases}$ ; 

(3) $f(t) = \begin{cases} 3, & t < \frac{\pi}{2} \\ \cos t, & t > \frac{\pi}{2}. \end{cases}$ ; (4) $f(t) = e^{2t} + 5\delta(t)$ ; 

(5) $f(t) = \delta (t)\cos t - u(t)\sin t.$ 解 (1) $\mathcal{L}[f(t)] = \int_0^{+\infty}f(t)\mathrm{e}^{-st}\mathrm{d}t = \int_0^2 3\mathrm{e}^{-st}\mathrm{d}t - \int_2^4\mathrm{e}^{-st}\mathrm{d}t$ $= \frac{3\mathrm{e}^{-st}|_0^2}{-s} +\frac{\mathrm{e}^{-st}|_2^4}{s} = \frac{1}{s} (3 - 4\mathrm{e}^{-2s} + \mathrm{e}^{-4s})$ 

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} f (t) e ^ {- s t} d t = \int_ {0} ^ {3} (t + 1) e ^ {- s t} d t \\ & = (t + 1) \frac {e ^ {- s t}}{- s} \Big | _ {t = 0} ^ {3} + \frac {1}{s} \int_ {0} ^ {3} e ^ {- s t} d t = \frac {1}{s} - \frac {4 e ^ {- 3 s}}{s} - \frac {1}{s ^ {2}} e ^ {- s t} \Big | _ {t = 0} ^ {3} \\ & = \frac {1}{s} - \frac {4 e ^ {- 3 s}}{s} - \frac {e ^ {- 3 s}}{s ^ {2}} + \frac {1}{s ^ {2}} \end{array}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} f (t) e ^ {- s t} d t = \int_ {0} ^ {\frac {\pi}{2}} 3 e ^ {- s t} d t + \int_ {\frac {\pi}{2}} ^ {+ \infty} \cos t e ^ {- s t} d t \\ & = \frac {3}{- s} e ^ {- s t} \Big | _ {t = 0} ^ {\frac {\pi}{2}} + \int_ {\frac {\pi}{2}} ^ {+ \infty} \frac {e ^ {i t} + e ^ {- i t}}{2} e ^ {- s t} d t \\ & = \frac {3}{s} - \frac {3}{s} e ^ {- \frac {\pi s}{2}} + \frac {1}{2} \int_ {\frac {\pi}{2}} ^ {+ \infty} (e ^ {- (s - i) t} + e ^ {- (s + i) t}) d t \\ & = \frac {3}{s} - \frac {3}{s} e ^ {- \frac {\pi s}{2}} + \frac {1}{2} \left(\frac {e ^ {- (s - i) t}}{- (s - i)} + \frac {e ^ {- (s + i) t}}{- (s + i)}\right) \end{array}
$$

$$
\begin{array}{l} = \frac {3}{s} - \frac {3}{s} \mathrm{e} ^ {- \frac {\pi s}{2}} + \frac {1}{2} \left(\frac {\mathrm{e} ^ {- (s - \mathrm{i}) \frac {\pi}{2}}}{s - \mathrm{i}} + \frac {\mathrm{e} ^ {- (s + \mathrm{i}) \frac {\pi}{2}}}{s + \mathrm{i}}\right) \\ = \frac {3}{s} - \frac {3}{s} \mathrm{e} ^ {- \frac {\pi s}{2}} - \frac {1}{s ^ {2} + 1} \mathrm{e} ^ {- \frac {\pi s}{2}} \end{array}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} [ e ^ {2 t} + 5 \delta (t) ] e ^ {- s t} d t = \int_ {0} ^ {+ \infty} e ^ {2 t} e ^ {- s t} d t + 5 \int_ {- \infty} ^ {+ \infty} \delta (t) e ^ {- s t} d t \\ & = \frac {1}{s - 2} + 5 \int_ {- \infty} ^ {+ \infty} \delta (t) e ^ {- s t} d t = \frac {1}{s - 2} + 5 e ^ {- s t} | _ {t = 0} = \frac {5 s - 9}{s - 2} \end{array} \tag {4}\tag{5}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} [ \delta (t) \cos t - u (t) \sin t ] e ^ {- s t} d t \\ & = \int_ {- \infty} ^ {+ \infty} \delta (t) \cdot \cos t \cdot e ^ {- s t} d t - \int_ {0} ^ {+ \infty} \sin t e ^ {- s t} d t \\ & = \cos t \cdot e ^ {- s t} | _ {t = 0} - \frac {1}{s ^ {2} + 1} = 1 - \frac {1}{s ^ {2} + 1} = \frac {s ^ {2}}{s ^ {2} + 1} \end{array}
$$

3. 设 $f(t)$ 是以 $2\pi$ 为周期的函数，且在一个周期内的表达式为

$$
f (t) = \left\{ \begin{array}{l l} \sin t, & 0 <   t \leqslant \pi \\ 0, & \pi <   t \leqslant 2 \pi \end{array} \right.
$$

求 $\mathcal{L}[f(t)]$ .

解 周期为 $T$ 的函数 $f(t)$ 的拉氏变换为

$$
\mathcal {L} [ f (t) ] = \frac {1}{1 - \mathrm{e} ^ {- s T}} \int_ {0} ^ {T} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \quad (\text { Re } s > 0)
$$

因此有

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \frac {1}{1 - \mathrm{e} ^ {- 2 \pi s}} \int_ {0} ^ {2 \pi} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{1 - \mathrm{e} ^ {- 2 \pi s}} \int_ {0} ^ {\pi} \sin t \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {1}{1 - \mathrm{e} ^ {- 2 \pi s}} \int_ {0} ^ {\pi} \frac {\mathrm{e} ^ {\mathrm{i} t} - \mathrm{e} ^ {- \mathrm{i} t}}{2 \mathrm{i}} \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {1}{1 - \mathrm{e} ^ {- 2 \pi s}} \cdot \frac {1}{2 \mathrm{i}} \left(\frac {\mathrm{e} ^ {- (s - \mathrm{i}) t}}{- (s - \mathrm{i})} - \frac {\mathrm{e} ^ {- (s + \mathrm{i}) t}}{- (s + \mathrm{i})}\right) \\ & = \frac {1}{1 - \mathrm{e} ^ {- 2 \pi s}} \cdot \frac {1}{2 \mathrm{i}} \left(\frac {1 - \mathrm{e} ^ {- (s - \mathrm{i}) \pi}}{s - \mathrm{i}} - \frac {1 - \mathrm{e} ^ {- (s + \mathrm{i}) \pi}}{s + \mathrm{i}}\right) \\ & = \frac {1}{1 - \mathrm{e} ^ {- 2 \pi s}} \frac {1 + \mathrm{e} ^ {- \pi s}}{s ^ {2} + 1} = \frac {1}{(1 - \mathrm{e} ^ {- \pi s}) (s ^ {2} + 1)} \end{array}
$$

4. 求下列函数的拉氏变换式.

(1) $f(t)=3t^{4}-2t^{3/2}+6;$ 

(2) $f(t)=1-t\mathrm{e}^{t}$ ; 

(3) $f(t) = 3\sqrt[3]{t} + 4\mathrm{e}^{2t}$ ; 

(4) $f(t) = \frac{t}{2a}\sin at$ ; 

(5) $f(t)=\frac{\sin at}{t}$ ; 

(6) $f(t) = 5\sin 2t - 3\cos 2t$ ; 

(7) $f(t) = \mathrm{e}^{-3t}\cos 4t;$ 

(8) $f(t) = \mathrm{e}^{-2t}\sin 6t;$ 

(9) $f(t) = t^n\mathrm{e}^{at}(n$ 为整数）；

(10) $f(t) = u(3t - 5)$ ; 

(11) $f(t) = \frac{\mathrm{e}^{3t}}{\sqrt{t}}$ ; 

(12) $f(t) = u(1 - \mathrm{e}^{-t})$ . 

解 (1) 利用 $\mathcal{L}[t^{\alpha}] = \frac{\Gamma(\alpha + 1)}{s^{\alpha + 1}}, \alpha > -1$ ,

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} [ 3 t ^ {4} - 2 t ^ {\frac {3}{2}} + 6 ] = 3 \mathcal {L} [ t ^ {4} ] - 2 \mathcal {L} [ t ^ {\frac {3}{2}} ] + 6 \mathcal {L} [ 1 ] \\ & = \frac {3 \times 4 !}{s ^ {5}} - \frac {2 \Gamma \left(\frac {3}{2} + 1\right)}{s ^ {\frac {5}{2}}} + \frac {6}{s} = \frac {7 2}{s ^ {5}} - \frac {3 \sqrt {\pi}}{2 s ^ {\frac {5}{2}}} + \frac {6}{s} \end{array}
$$

(2) $\mathcal{L}[f(t)] = \mathcal{L}[1 - t\mathrm{e}^t] = \mathcal{L}[1] - \mathcal{L}[t\mathrm{e}^t]$ $= \frac{1}{s} +\frac{\mathrm{d}}{\mathrm{d}s}\mathcal{L}[\mathrm{e}^t ] = \frac{1}{s} +\left(\frac{1}{s - 1}\right)' = \frac{1}{s} -\frac{1}{(s - 1)^2}$ 

(3) $\mathcal{L}[f(t)] = \mathcal{L}[3\sqrt[3]{t} + 4\mathrm{e}^{2t}] = 3\mathcal{L}[\sqrt[3]{t}] + 4\mathcal{L}[\mathrm{e}^{2t}] = \frac{\Gamma\left(\frac{1}{3}\right)}{s^{\frac{4}{3}}} + \frac{4}{s - 2}$ 

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} \left[ \frac {t}{2 a} \sin a t \right] = \frac {1}{2 a} \mathcal {L} [ t \sin a t ] \\ & = - \frac {1}{2 a} \frac {\mathrm{d}}{\mathrm{d} s} \mathcal {L} [ \sin a t ] = - \frac {1}{2 a} \left(\frac {a}{s ^ {2} + a ^ {2}}\right) ^ {\prime} = \frac {s}{s ^ {2} + a ^ {2}} \end{array}
$$

(5) $\mathcal{L}[f(t)] = \mathcal{L}\left[\frac{\sin at}{t}\right] = \int_{s}^{\infty}\mathcal{L}[\sin at]\mathrm{d}u$ $= \int_{s}^{\infty}\frac{a}{u^{2} + a^{2}}\mathrm{d}u = \arctan \frac{u}{a}\Big|_{u = s}^{\infty}$ $= \frac{\pi}{2} -\arctan \frac{s}{a} = \arctan \frac{a}{s}$ 

(6) $\mathcal{L}[f(t)] = \mathcal{L}[5\sin 2t - 3\cos 2t] = 5\mathcal{L}[\sin 2t] - 3\mathcal{L}[\cos 2t]$ $= \frac{10}{s^2 + 4} -\frac{3s}{s^2 + 4} = \frac{10 - 3s}{s^2 + 4}$ 

(7) $\mathcal{L}[f(t)] = \mathcal{L}[\mathrm{e}^{-3t}\cos 4t] = \frac{s + 3}{(s + 3)^2 + 16}$ 

这里有

$$
\mathscr {L} [ \cos 4 t ] = \frac {s}{s ^ {2} + 1 6}
$$

再利用位移性质得到.

(8) 同(7)利用 $\mathcal{L}[\sin6t]=\frac{6}{s^{2}+36}$ 及位移性质

$$
\mathcal {L} [ f (t) ] = \dot {\mathcal {L}} [ e ^ {- 2 t} \sin 6 t ] = \frac {6}{(s + 2) ^ {2} + 3 6}
$$

(9) 利用 $\mathcal{L}[t^{n}]=\frac{n!}{s^{n+1}}$ 及位移性质得

$$
\mathscr {L} [ f (t) ] = \mathscr {L} [ t ^ {n} \mathrm{e} ^ {a t} ] = \frac {n !}{(s - a) ^ {n + 1}}
$$

(10) 解法 1 由 $u(3t-5)=\left\{\begin{aligned}&1,&t>\frac{5}{3}\\ &0,&t<\frac{5}{3}\end{aligned}\right.$ 

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} [ u (3 t - 5) ] = \int_ {0} ^ {+ \infty} u (3 t - 5) e ^ {- s t} d t \\ & = \int_ {\frac {5}{3}} ^ {+ \infty} e ^ {- s t} d t = \frac {e ^ {- s t} \Big | _ {t = \frac {5}{3}} ^ {+ \infty}}{- s} = \frac {e ^ {- \frac {5}{3} s}}{s} \end{array}
$$

解法2 由相似性质

$$
\mathcal {L} [ u (3 t) ] = \frac {1}{3} \cdot \frac {1}{\frac {s}{3}} = \frac {1}{s}
$$

由位移性质

$$
\begin{array}{r l} \mathcal {L} [ u (3 t - 5) ] & = \mathcal {L} \left\{u \left[ 3 \left(t - \frac {5}{3}\right) \right] \right\} \\ & = e ^ {- \frac {5}{3} s} \mathcal {L} [ u (3 t) ] = \frac {e ^ {- \frac {5}{3} s}}{s} \end{array}
$$

(11) 利用 $\mathcal{L}[t^{-\frac{1}{2}}] = \frac{\Gamma\left(\frac{1}{2}\right)}{s^{\frac{1}{2}}} = \frac{\sqrt{\pi}}{s^{\frac{1}{2}}}$ 及位移性质 $\mathcal{L}[f(t)] = \mathcal{L}\left[\frac{\mathrm{e}^{3t}}{\sqrt{t}}\right] = \sqrt{\frac{\pi}{s - 3}}$ 

(12) 因为 $u(1-\mathrm{e}^{-t})=\begin{cases}1,&1-\mathrm{e}^{-t}>0,t>0\\0,&1-\mathrm{e}^{-t}<0,t<0\end{cases}$ 

$$
\mathcal {L} [ f (t) ] = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{s}
$$

5. 利用像函数的导数公式计算下列各式.

(1) $f(t) = t\mathrm{e}^{-3t}\sin 2t$ ，求 $F(s)$ 

(2) $f(t)=t\int_{0}^{t}\mathrm{e}^{-3\tau}\sin2\tau\mathrm{d}\tau$ ,求 $F(s)$ ;

(3) $f(t) = \int_{0}^{t}\tau \mathrm{e}^{-3\tau}\sin 2\tau \mathrm{d}\tau$ ，求 $F(s)$ 

解（1）利用公式 $\mathcal{L}[tf(t)] = -F'(s)$ 

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} [ t e ^ {- 3 t} \sin 2 t ] = - \frac {\mathrm{d} \mathcal {L} [ e ^ {- 3 t} \sin 2 t ]}{\mathrm{d} s} \\ & = - \left(\frac {2}{(s + 3) ^ {2} + 2 ^ {2}}\right) ^ {\prime} = \frac {4 (s + 3)}{[ (s + 3) ^ {2} + 4 ] ^ {2}} \end{array}
$$

(2) 由积分性质

$$
\mathscr {L} \left[ \int_ {0} ^ {t} \mathrm{e} ^ {- 3 \tau} \sin 2 \tau \mathrm{d} \tau \right] = \frac {1}{s} \mathscr {L} \left[ \mathrm{e} ^ {- 3 t} \sin 2 t \right] = \frac {1}{s} \cdot \frac {2}{(s + 3) ^ {2} + 4}
$$

再由像函数的微分公式

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} \left[ t \int_ {0} ^ {t} \mathrm{e} ^ {- 3 \tau} \sin 2 \tau \mathrm{d} \tau \right] = - \frac {\mathrm{d}}{\mathrm{d} s} \left\{\frac {2}{s [ (s + 3) ^ {2} + 4 ]} \right\} \\ & = \frac {2 (3 s ^ {2} + 1 2 s + 1 3)}{s ^ {2} [ (s + 3) ^ {2} + 4 ] ^ {2}} \end{array}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} \left[ \int_ {0} ^ {t} \tau e ^ {- 3 \tau} \sin 2 \tau d \tau \right] = \frac {1}{s} \mathcal {L} [ t e ^ {- 3 t} \sin 2 t ] \\ & = \frac {4 (s + 3)}{s [ (s + 3) ^ {2} + 4 ] ^ {2}} \end{array}
$$

6. 利用像函数的积分公式计算下列各式.

(1) $\frac{1 - \mathrm{e}^{-t}}{t}$ , 求 $F(s)$ ;

(2) $\frac{\mathrm{e}^{-3t}\sin 2t}{t}$ , 求 $F(s)$ ;

(3) $\int_{0}^{t}\frac{e^{-3\tau}\sin2\tau}{\tau}d\tau,$ 求 $F(s)$ ;

(4) $\frac{s}{(s^2 - 1)^2}$ , 求 $f(t)$ .

解 利用公式 $\mathcal{L}\left[\frac{f(t)}{t}\right] = \int_{s}^{\infty}F(u)\mathrm{d}u$ ，这里 $F(s) = \mathcal{L}[f(t)]$ ，因此

$$
f (t) = t \mathscr {L} ^ {- 1} \left[ \int_ {s} ^ {\infty} F (u) d u \right]
$$

(1) 

$$
\begin{array}{r l} F (s) & = \mathcal {L} [ f (t) ] = \mathcal {L} \left[ \frac {1 - e ^ {- t}}{t} \right] = \int_ {s} ^ {\infty} \mathcal {L} [ 1 - e ^ {- t} ] d u \\ & = \int_ {s} ^ {\infty} \left(\frac {1}{u} - \frac {1}{u + 1}\right) d u = \ln \frac {u}{u + 1} \Big | _ {s} ^ {\infty} = \ln \frac {s + 1}{s} \end{array}
$$

(2) 

$$
\begin{array}{r l} F (s) & = \mathcal {L} \left[ \frac {\mathrm{e} ^ {- 3 t} \sin 2 t}{t} \right] = \int_ {s} ^ {\infty} \mathcal {L} [ \mathrm{e} ^ {- 3 t} \sin 2 t ] \mathrm{d} u \\ & = \int_ {s} ^ {\infty} \frac {2}{(u + 3) ^ {2} + 4} \mathrm{d} u = \arctan \frac {u + 3}{2} \Big | _ {s} ^ {\infty} \\ & = \frac {\pi}{2} - \arctan \frac {s + 3}{2} = \operatorname{arccot} \frac {s + 3}{2} \end{array}
$$

(3) 

$$
\begin{array}{r l} F (s) & = \mathcal {L} \left[ \int_ {0} ^ {t} \frac {\mathrm{e} ^ {- 3 \tau} \sin 2 \tau}{\tau} \mathrm{d} \tau \right] = \frac {1}{s} \mathcal {L} \left[ \frac {\mathrm{e} ^ {- 3 t} \sin 2 t}{t} \right] \\ & = \frac {1}{s} \cdot \int_ {s} ^ {\infty} \mathcal {L} [ \mathrm{e} ^ {- 3 t} \sin 2 t ] \mathrm{d} u = \frac {1}{s} \cdot \int_ {s} ^ {\infty} \frac {2}{(u + 3) ^ {2} + 4} \mathrm{d} u \\ & = \frac {1}{s} \arctan \frac {u + 3}{2} \Bigg | _ {u = s} ^ {\infty} = \frac {1}{s} \operatorname{arccot} \frac {s + 3}{2} \end{array}
$$

(4) 

$$
\begin{array}{r l} f (t) & = t \mathscr {L} ^ {- 1} \left[ \int_ {s} ^ {\infty} \frac {u}{(u ^ {2} - 1) ^ {2}} \mathrm{d} u \right] = t \mathscr {L} ^ {- 1} \left[ \frac {- 1}{2} \cdot \frac {1}{u ^ {2} - 1} \Bigg | _ {s} ^ {\infty} \right] \\ & = t \mathscr {L} ^ {- 1} \left[ \frac {1}{4} \cdot \frac {1}{s - 1} - \frac {1}{4} \cdot \frac {1}{s + 1} \right] = \frac {1}{4} t (\mathrm{e} ^ {t} - \mathrm{e} ^ {- t}) \\ & = \frac {t}{2} \mathrm{sh} t \end{array}
$$

7. 利用拉氏变换的性质求下列函数的拉氏变换.

(1) $f(t) = \frac{\mathrm{e}^{bt} - \mathrm{e}^{at}}{t}$ ; (2) $f(t) = t^2\sin 2t$ ; (3) $f(t) = \sin \omega t - \omega t\cos \omega t$ ; (4) $f(t) = t\mathrm{sh}\omega t$ . 

解

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} \left[ \frac {\mathrm{e} ^ {b t} - \mathrm{e} ^ {a t}}{t} \right] = \int_ {s} ^ {\infty} \mathcal {L} \left[ \mathrm{e} ^ {b t} - \mathrm{e} ^ {a t} \right] \mathrm{d} u \\ & = \int_ {s} ^ {\infty} \left(\frac {1}{u - b} - \frac {1}{u - a}\right) \mathrm{d} u = \ln \frac {u - b}{u - a} \Big | _ {s} ^ {\infty} = \ln \frac {s - a}{s - b} \end{array}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} [ t ^ {2} \sin 2 t ] = (- 1) ^ {2} \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} \mathcal {L} [ \sin 2 t ] \\ & = \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} \left(\frac {2}{s ^ {2} + 4}\right) = \frac {1 2 s ^ {2} - 1 6}{(s ^ {2} + 4) ^ {3}} \end{array} \tag {2}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} [ \sin \omega t - \omega t \cos \omega t ] = \mathcal {L} [ \sin \omega t ] - \omega \mathcal {L} [ t \cos \omega t ] \\ & = \frac {\omega}{s ^ {2} + \omega^ {2}} + \omega \frac {\mathrm{d}}{\mathrm{d} s} \mathcal {L} [ \cos \omega t ] = \frac {\omega}{s ^ {2} + \omega^ {2}} + \omega \left(\frac {s}{s ^ {2} + \omega^ {2}}\right), \\ & = \frac {2 \omega^ {3}}{(s ^ {2} + \omega^ {2}) ^ {2}} \end{array} \tag {3}
$$

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} [ t \mathrm{sh} \omega t ] = - \frac {\mathrm{d}}{\mathrm{d} s} \mathcal {L} [ \mathrm{sh} \omega t ] \\ & = - \frac {1}{2} \left(\frac {1}{s - \omega} - \frac {1}{s + \omega}\right) ^ {\prime} = \frac {2 \omega s}{(s ^ {2} - \omega^ {2}) ^ {2}} \end{array}
$$

8. 求下列函数的拉氏逆变换.

(1) $F(s) = \frac{1}{s^2 + 4}$ ; 

(2) $F(s) = \frac{1}{s^4}$ ; 

(3) $F(s) = \frac{1}{(s + 1)^4}$ ; 

(4) $F(s) = \frac{1}{s + 3}$ ; 

(5) $F(s) = \frac{2s + 3}{s^2 + 9}$ ; 

(6) $F(s) = \frac{s + 3}{(s + 1)(s - 3)}$ ; 

(7) $F(s) = \frac{s + 1}{s^2 + s - 6};$ (8) $F(s) = \frac{2s + 5}{s^2 + 4s + 13}.$ 

解 (1) $f(t) = \mathcal{L}^{-1}[F(s)] = \frac{1}{2}\mathcal{L}^{-1}\left[\frac{2}{s^2 + 4}\right] = \frac{1}{2}\sin 2t$ 

$$
f (t) = \mathscr {L} ^ {- 1} \left[ \frac {1}{s ^ {4}} \right] = \frac {1}{3 !} \mathscr {L} ^ {- 1} \left[ \frac {3 !}{s ^ {3 + 1}} \right] = \frac {1}{6} t ^ {3}\tag{2}
$$

(3) 由 $\mathcal{L}^{-1}\left[\frac{1}{s^4}\right] = \frac{1}{6} t^3$ 及位移性质 $\mathcal{L}^{-1}[F(s - a)] = \mathrm{e}^{at}f(t)$ 得

$$
f (t) = \mathscr {L} ^ {- 1} [ F (s) ] = \mathscr {L} ^ {- 1} \left[ \frac {1}{(s + 1) ^ {4}} \right] = \frac {1}{6} t ^ {3} \mathrm{e} ^ {- t}
$$

(4) $f(t) = \mathcal{L}^{-1}[F(s)] = \mathcal{L}^{-1}\left[\frac{1}{s + 3}\right] = \mathrm{e}^{-3t}$ 

(5) $f(t) = \mathcal{L}^{-1}[F(s)] = 2\mathcal{L}^{-1}\left[\frac{s}{s^2 + 9}\right] + \mathcal{L}^{-1}\left[\frac{3}{s^2 + 9}\right] = 2\cos 3t + \sin 3t$ 

$$
\begin{array}{r l} f (t) & = \mathscr {L} ^ {- 1} [ F (s) ] = \mathscr {L} ^ {- 1} \left[ \frac {s + 3}{(s + 1) (s - 3)} \right] \\ & = \mathscr {L} ^ {- 1} \left[ \frac {1}{2} \left(\frac {3}{s - 3} - \frac {1}{s + 1}\right) \right] = \frac {3}{2} \mathscr {L} ^ {- 1} \left[ \frac {1}{s - 3} \right] - \frac {1}{2} \mathscr {L} ^ {- 1} \left[ \frac {1}{s + 1} \right] \\ & = \frac {3}{2} e ^ {3 t} - \frac {1}{2} e ^ {- t} \end{array}
$$

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {s + 1}{s ^ {2} + s - 6} \right] = \mathcal {L} ^ {- 1} \left[ \frac {1}{5} \left(\frac {3}{s - 2} + \frac {2}{s + 3}\right) \right] \\ & = \frac {3}{5} \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 2} \right] + \frac {2}{5} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 3} \right] = \frac {3}{5} e ^ {2 t} + \frac {2}{5} e ^ {- 3 t} \end{array} \tag {7}
$$

$$
\begin{array}{r l} (8) f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {2 s + 5}{s ^ {2} + 4 s + 1 3} \right] = \mathcal {L} ^ {- 1} \left[ \frac {2 (s + 2) + 1}{(s + 2) ^ {2} + 3 ^ {2}} \right] \\ & = 2 \mathcal {L} ^ {- 1} \left[ \frac {(s + 2)}{(s + 2) ^ {2} + 3 ^ {2}} \right] + \frac {1}{3} \mathcal {L} ^ {- 1} \left[ \frac {3}{(s + 2) ^ {2} + 3 ^ {2}} \right] \\ & = 2 e ^ {- 2 t} \cos 3 t + \frac {1}{3} e ^ {- 2 t} \sin 3 t = \frac {1}{3} e ^ {- 2 t} (6 \cos 3 t + \sin 3 t) \end{array}
$$

9. 设 $f_{1}(t), f_{2}(t)$ 均满足拉氏变换存在定理的条件（若它们的增长指数均为 $c_{0}$ ），且 $\mathcal{L}[f_1(t)] = F_1(s), \mathcal{L}[f_2(t)] = F_2(s)$ ，则乘积 $f_{1}(t)f_{2}(t)$ 的拉氏变换一定存在，且

$$
\mathscr {L} \left[ f _ {1} (t) f _ {2} (t) \right] = \frac {1}{2 \pi \mathrm{i}} \int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} F _ {1} (q) F _ {2} (s - q) \mathrm{d} q
$$

其中 $\beta > 0, \operatorname{Re} s > \beta + c_0$ .

证 由于 $f_{1}(t), f_{2}(t)$ 均满足拉氏变换存在定理的条件以及增长指数均为 $c_{0}$ ，知乘积 $f_{1}(t)f_{2}(t)$ 也一定满足拉氏变换存在定理的条件且增长指数为 $2c_{0}$ . 根据拉氏存在定理的证明当 $\beta > c_{0}$ 时， $\mathcal{L}[f_1(t)f_2(t)] = \int_0^{+\infty} f_1(t)f_2(t)e^{-st}dt$ 在

$\mathrm{Res} \geqslant \beta + c_0$ 上存在且一致收敛. 由于

$$
f _ {1} (t) = \frac {1}{2 \pi \mathrm{i}} \int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} F _ {1} (q) \mathrm{e} ^ {q t} \mathrm{d} t
$$

而

$$
\begin{array}{r l} \mathcal {L} [ f _ {1} (t) f _ {2} (t) ] & = \int_ {0} ^ {+ \infty} f _ {1} (t) f _ {2} (t) \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \int_ {0} ^ {+ \infty} \left(\frac {1}{2 \pi \mathrm{i}} \int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} F _ {1} (q) \mathrm{e} ^ {q t} \mathrm{d} q\right) f _ {2} (t) \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {1}{2 \pi \mathrm{i}} \int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} F _ {1} (q) \int_ {0} ^ {+ \infty} f _ {2} (t) \mathrm{e} ^ {- (s - q)} \mathrm{d} t \mathrm{d} q \\ & = \frac {1}{2 \pi \mathrm{i}} \int_ {\beta - \mathrm{i} \infty} ^ {\beta + \mathrm{i} \infty} F _ {1} (q) F _ {2} (s - q) \mathrm{d} q \end{array}
$$

10. 求下列函数的拉氏逆变换(像原函数), 并用另一种方法加以验证.

(1) $F(s) = \frac{1}{s^2 + a^2}$ ; (2) $F(s) = \frac{s}{(s - a)(s - b)}$ ; (3) $F(s) = \frac{s + c}{(s + a)(s + b)^2}$ ; (4) $F(s) = \frac{s^2 + 2a^2}{(s^2 + a^2)^2}$ ; (5) $F(s) = \frac{1}{(s^2 + a^2)s^3}$ ; (6) $F(s) = \frac{1}{s(s + a)(s + b)}$ ; (7) $F(s) = \frac{1}{s^4 - a^4}$ ; (8) $F(s) = \frac{s^2 + 2s - 1}{s(s - 1)^2}$ ; (9) $F(s) = \frac{1}{s^2(s^2 - 1)}$ ; (10) $F(s) = \frac{s}{(s^2 + 1)(s^2 + 4)}$ . 

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {1}{a} \cdot \frac {a}{s ^ {2} + a ^ {2}} \right] \\ & = \frac {1}{a} \mathcal {L} ^ {- 1} \left[ \frac {a}{s ^ {2} + a ^ {2}} \right] = \frac {\sin a t}{a} \end{array}
$$

解法2

$$
\begin{array}{r l} f (t) & = \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} + a ^ {2}}, a \mathrm{i} \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} + a ^ {2}}, - a \mathrm{i} \right] \\ & = \frac {\mathrm{e} ^ {\mathrm{i} a t}}{2 a \mathrm{i}} - \frac {\mathrm{e} ^ {- \mathrm{i} a t}}{2 a \mathrm{i}} = \frac {\sin a t}{a} \end{array}
$$

解法3 $f(t) = \mathcal{L}^{-1}\left[\frac{1}{s^2 + a^2}\right] = \mathcal{L}^{-1}\left[\frac{1}{2a\mathrm{i}}\left(\frac{1}{s - a\mathrm{i}} -\frac{1}{s + a\mathrm{i}}\right)\right]$ $= \frac{1}{2a\mathrm{i}}\Bigl (\mathcal{L}^{-1}\left[\frac{1}{s - a\mathrm{i}}\right] - \mathcal{L}^{-1}\left[\frac{1}{s + a\mathrm{i}}\right]\Bigr)$ $= \frac{1}{2a\mathrm{i}} (\mathrm{e}^{\mathrm{i}at} - \mathrm{e}^{-\mathrm{i}at}) = \frac{\sin at}{a}$ 

(2) 解法 1

$$
f (t) = \mathscr {L} ^ {- 1} [ F (s) ] = \mathscr {L} ^ {- 1} \left[ \frac {s}{(s - a) (s - b)} \right]
$$

$$
\begin{array}{l} = \operatorname{Res} \left[ \frac {s \mathrm{e} ^ {s t}}{(s - a) (s - b)}, a \right] + \operatorname{Res} \left[ \frac {s \mathrm{e} ^ {s t}}{(s - a) (s - b)}, b \right] \\ = \frac {a \mathrm{e} ^ {a t}}{a - b} + \frac {b \mathrm{e} ^ {b t}}{b - a} = \frac {1}{a - b} (a \mathrm{e} ^ {a t} - b \mathrm{e} ^ {b t}) \end{array}
$$

解法2

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {s}{(s - a) (s - b)} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {1}{a - b} \left(\frac {a}{s - a} - \frac {b}{s - b}\right) \right] \\ & = \frac {1}{a - b} \left(a \mathcal {L} ^ {- 1} \left[ \frac {1}{s - a} \right] - b \mathcal {L} ^ {- 1} \left[ \frac {1}{s - b} \right]\right) \\ & = \frac {1}{a - b} (a e ^ {a t} - b e ^ {b t}) \end{array}
$$

(3) 解法 1

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] \\ & = \operatorname{Res} \left[ \frac {(s + c) \mathrm{e} ^ {s t}}{(s + a) (s + b) ^ {2}}, - a \right] + \operatorname{Res} \left[ \frac {(s + c) \mathrm{e} ^ {s t}}{(s + a) (s + b) ^ {2}}, - b \right] \\ & = \frac {(c - a) \mathrm{e} ^ {- a t}}{(b - a) ^ {2}} + \frac {\mathrm{d}}{\mathrm{d} s} \left(\frac {s + c}{s + a} \mathrm{e} ^ {s t}\right) \Big | _ {s = - b} \\ & = \frac {c - a}{(a - b) ^ {2}} \mathrm{e} ^ {- a t} + \frac {c - b}{a - b} t \mathrm{e} ^ {- b t} + \frac {a - c}{(a - b) ^ {2}} \mathrm{e} ^ {- b t} \end{array}
$$

解法2

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {s + c}{(s + a) (s + b) ^ {2}} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {c - a}{(a - b) ^ {2}} \cdot \frac {1}{s + a} + \frac {a - c}{(a - b) ^ {2}} \cdot \frac {1}{s + b} + \frac {c - b}{a - b} \cdot \frac {1}{(s + b) ^ {2}} \right] \\ & = \frac {c - a}{(a - b) ^ {2}} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + a} \right] + \frac {a - c}{(a - b) ^ {2}} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + b} \right] \\ & + \frac {c - b}{a - b} \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + b) ^ {2}} \right] \\ & = \frac {c - a}{(a - b) ^ {2}} e ^ {- a t} + \frac {a - c}{(a - b) ^ {2}} e ^ {- b t} + \frac {c - b}{a - b} t e ^ {- b t} \end{array}
$$

$$
\begin{array}{r l} & {(4) \text {解法} 1 f (t) = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} \Big [ \frac {s ^ {2} + 2 a ^ {2}}{(s ^ {2} + a ^ {2}) ^ {2}} \Big ]} \\ & {\qquad = \mathcal {L} ^ {- 1} \Big [ \frac {3}{2 a} \cdot \frac {a}{s ^ {2} + a ^ {2}} + \frac {1}{2} \Big (\frac {s}{s ^ {2} + a ^ {2}} \Big) ^ {\prime} \Big ]} \\ & {\qquad = \frac {3}{2 a} \mathcal {L} ^ {- 1} \Big [ \frac {a}{s ^ {2} + a ^ {2}} \Big ] + \frac {1}{2} \mathcal {L} ^ {- 1} \Big [ \Big (\frac {s}{s ^ {2} + a ^ {2}} \Big) ^ {\prime} \Big ]} \\ & {\qquad = \frac {3}{2 a} \sin a t - \frac {1}{2} t \cos a t} \\ & {\text {解法} 2 f (t) = \mathcal {L} ^ {- 1} [ F (s) ]} \end{array}
$$

$$
\begin{array}{l} = \operatorname{Res} \left[ \frac {s ^ {2} + 2 a ^ {2}}{(s ^ {2} + a ^ {2}) ^ {2}} \mathrm{e} ^ {s t}, a \mathrm{i} \right] + \operatorname{Res} \left[ \frac {s ^ {2} + 2 a ^ {2}}{(s ^ {2} + a ^ {2}) ^ {2}} \mathrm{e} ^ {s t}, - a \mathrm{i} \right] \\ = \frac {\mathrm{d}}{\mathrm{d} s} \frac {s ^ {2} + 2 a ^ {2}}{(s + a \mathrm{i}) ^ {2}} \mathrm{e} ^ {s t} \Big | _ {s = a \mathrm{i}} + \frac {\mathrm{d}}{\mathrm{d} s} \frac {s ^ {2} + 2 a ^ {2}}{(s - a \mathrm{i}) ^ {2}} \mathrm{e} ^ {s t} \Big | _ {s = - a \mathrm{i}} \\ = \frac {3}{4 a \mathrm{i}} \mathrm{e} ^ {a \mathrm{i} t} - \frac {1}{4} t \mathrm{e} ^ {a \mathrm{i} t} - \frac {3}{4 a \mathrm{i}} \mathrm{e} ^ {- a \mathrm{i} t} - \frac {1}{4} t \mathrm{e} ^ {- a \mathrm{i} t} \\ = \frac {3}{2 a} \sin a t - \frac {1}{2} t \cos a t \end{array}
$$

(5) 解法 1

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {1}{(s ^ {2} + a ^ {2}) s ^ {3}} \right] = \frac {1}{a ^ {2}} \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {3}} - \frac {1}{s (s ^ {2} + a ^ {2})} \right] \\ & = \frac {1}{a ^ {2}} \left(\mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {3}} \right] - \mathcal {L} ^ {- 1} \left[ \frac {1}{s (s ^ {2} + a ^ {2})} \right]\right) \\ & = \frac {1}{a ^ {2}} \left(\frac {1}{2} t ^ {3} - \int_ {0} ^ {t} \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + a ^ {2}} \right] d t\right) \\ & = \frac {1}{a ^ {2}} \left(\frac {1}{2} t ^ {3} - \frac {1}{a} \int_ {0} ^ {t} \sin a t d t\right) \\ & = \frac {1}{2 a ^ {2}} t ^ {3} - \frac {1}{a ^ {4}} (1 - \cos a t) \end{array}
$$

解法2

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {1}{(s ^ {2} + a ^ {2}) s ^ {3}} \right] \\ & = \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{(s ^ {2} + a ^ {2}) s ^ {3}}, 0 \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{(s ^ {2} + a ^ {2}) s ^ {3}}, a \mathrm{i} \right] \\ & \quad + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{(s ^ {2} + a ^ {2}) s ^ {3}}, - a \mathrm{i} \right] \\ & = \frac {1}{2} \left. \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} \left(\frac {\mathrm{e} ^ {s t}}{s ^ {2} + a ^ {2}}\right) \right| _ {s = 0} + \frac {\mathrm{e} ^ {a i t}}{2 a \mathrm{i} (a \mathrm{i}) ^ {3}} - \frac {\mathrm{e} ^ {- a i t}}{2 a \mathrm{i} (- a \mathrm{i}) ^ {3}} \\ & = \frac {1}{2 a ^ {2}} t ^ {2} - \frac {1}{a ^ {4}} (1 - \cos a t) \end{array}
$$

(6) 解法 1

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \Big [ \frac {1}{s (s + a) (s + b)} \Big ] \\ & = \mathcal {L} ^ {- 1} \Big [ \frac {1}{a b} \cdot \frac {1}{s} + \frac {1}{a (a - b)} \cdot \frac {1}{s + a} - \frac {1}{b (a - b)} \cdot \frac {1}{s + b} \Big ] \\ & = \frac {1}{a b} \mathcal {L} ^ {- 1} \Big [ \frac {1}{s} \Big ] + \frac {1}{a (a - b)} \mathcal {L} ^ {- 1} \Big [ \frac {1}{s + a} \Big ] - \frac {1}{b (a - b)} \mathcal {L} ^ {- 1} \Big [ \frac {1}{s + b} \Big ] \\ & = \frac {1}{a b} + \frac {1}{a (a - b)} e ^ {- a t} - \frac {1}{b (a - b)} e ^ {- b t} \\ & = f (t) = \mathcal {L} ^ {- 1} \Big [ \frac {1}{s (s + a) (s + b)} \Big ] \end{array}
$$

$$
\begin{array}{r l} & = \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s (s + a) (s + b)}, 0 \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s (s + a) (s + b)}, - a \right] \\ & \quad + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s (s + a) (s + b)}, - b \right] \\ & = \frac {1}{a b} + \frac {1}{a (a - b)} \mathrm{e} ^ {- a t} - \frac {1}{b (a - b)} \mathrm{e} ^ {- b t} \end{array}
$$

$$
\begin{array}{r l} (7) \text {解法} 1 f (t) & = \mathcal {L} ^ {- 1} \Big [ \frac {1}{s ^ {4} - a ^ {4}} \Big ] \\ & = \mathcal {L} ^ {- 1} \Big [ \frac {1}{4 a ^ {3}} \Big (\frac {1}{s - a} - \frac {1}{s + a} \Big) - \frac {1}{2 a ^ {3}} \frac {a}{s ^ {2} + a ^ {2}} \Big ] \\ & = \frac {1}{4 a ^ {3}} (\mathrm{e} ^ {a t} - \mathrm{e} ^ {- a t}) - \frac {1}{2 a ^ {3}} \sin a t \\ & = \frac {1}{2 a ^ {3}} (\mathrm{sh} a t - \sin a t) \end{array}
$$

解法2

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {4} - a ^ {4}} \right] \\ & = \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {4} - a ^ {4}}, a \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {4} - a ^ {4}}, - a \right] \\ & \quad + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {4} - a ^ {4}}, a \mathrm{i} \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {4} - a ^ {4}}, - a \mathrm{i} \right] \\ & = \frac {\mathrm{e} ^ {a t}}{4 a ^ {3}} - \frac {\mathrm{e} ^ {- a t}}{4 a ^ {3}} + \frac {\mathrm{e} ^ {a i t}}{4 (a \mathrm{i}) ^ {3}} + \frac {\mathrm{e} ^ {- a i t}}{4 (- a \mathrm{i}) ^ {3}} \\ & = \frac {1}{2 a ^ {3}} (\operatorname{shat} - \sin a t) \end{array}
$$

(8) 解法 1

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {s ^ {2} + 2 s - 1}{s (s - 1) ^ {2}} \right] = \mathcal {L} ^ {- 1} \left[ - \frac {1}{s} + \frac {2}{s - 1} + \frac {2}{(s - 1) ^ {2}} \right] \\ & = \mathcal {L} ^ {- 1} \left[ - \frac {1}{s} \right] + \mathcal {L} ^ {- 1} \left[ \frac {2}{s - 1} \right] + \mathcal {L} ^ {- 1} \left[ \frac {2}{(s - 1) ^ {2}} \right] \\ & = - 1 + 2 e ^ {t} + 2 t e ^ {t} \end{array}
$$

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {s ^ {2} + 2 s - 1}{s (s - 1) ^ {2}} \right] \\ & = \operatorname{Res} \left[ \frac {s ^ {2} + 2 s - 1}{s (s - 1) ^ {2}} \mathrm{e} ^ {s t}, 0 \right] + \operatorname{Res} \left[ \frac {s ^ {2} + 2 s - 1}{s (s - 1) ^ {2}} \mathrm{e} ^ {s t}, 1 \right] \\ & = - 1 + \frac {\mathrm{d}}{\mathrm{d} s} \left(\frac {s ^ {2} + 2 s - 1}{s} \mathrm{e} ^ {s t}\right) \Big | _ {s = 1} \\ & = - 1 + 2 \mathrm{e} ^ {t} + 2 t \mathrm{e} ^ {t} \end{array}
$$

(9) 解法 1 $f(t) = \mathcal{L}^{-1}[F(s)] = \mathcal{L}^{-1}\left[\frac{1}{s^2(s^2 - 1)}\right]$ 

$$
\begin{array}{l} = \mathcal {L} ^ {- 1} \left[ \frac {1}{2} \left(\frac {1}{s - 1} - \frac {1}{s + 1}\right) - \frac {1}{s ^ {2}} \right] = \frac {1}{2} \left(\mathrm{e} ^ {t} - \mathrm{e} ^ {- t}\right) - t \\ = \operatorname{sh} t - t \end{array}
$$

解法2

$$
\begin{array}{r l} f (t) & = \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s ^ {2} - 1)}, 0 \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s ^ {2} - 1)}, 1 \right] \\ & \quad + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s ^ {2} - 1)}, - 1 \right] \\ & = \left. \frac {\mathrm{d}}{\mathrm{d} s} \left(\frac {\mathrm{e} ^ {s t}}{s ^ {2} - 1}\right) \right| _ {s = 0} + \frac {\mathrm{e} ^ {t}}{2} - \frac {\mathrm{e} ^ {- t}}{2} = \operatorname{sh} t - t \end{array}
$$

(10) 解法 1

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {s}{(s ^ {2} + 1) (s ^ {2} + 4)} \right] = \mathcal {L} ^ {- 1} \left[ \frac {1}{3} \left(\frac {s}{s ^ {2} + 1} - \frac {s}{s ^ {2} + 4}\right) \right] \\ & = \frac {1}{3} \left(\mathcal {L} ^ {- 1} \left[ \frac {s}{s ^ {2} + 1} \right] - \mathcal {L} ^ {- 1} \left[ \frac {s}{s ^ {2} + 4} \right]\right) = \frac {1}{3} (\cos t - \cos 2 t) \end{array}
$$

解法2

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {s}{(s ^ {2} + 1) (s ^ {2} + 4)} \right] \\ & = \operatorname{Res} \left[ \frac {s e ^ {s t}}{(s ^ {2} + 1) (s ^ {2} + 4)}, i \right] + \operatorname{Res} \left[ \frac {s e ^ {s t}}{(s ^ {2} + 1) (s ^ {2} + 4)}, - i \right] \\ & \quad + \operatorname{Res} \left[ \frac {s e ^ {s t}}{(s ^ {2} + 1) (s ^ {2} + 4)}, 2 i \right] + \operatorname{Res} \left[ \frac {s e ^ {s t}}{(s ^ {2} + 1) (s ^ {2} + 4)}, - 2 i \right] \\ & = \frac {\mathrm{i} e ^ {i t}}{2 i (i ^ {2} + 4)} + \frac {- \mathrm{i} e ^ {- i t}}{- 2 i (i ^ {2} + 4)} + \frac {2 \mathrm{i} e ^ {2 i t}}{(4 i ^ {2} + 1) 4 i} + \frac {- 2 \mathrm{i} e ^ {- 2 i t}}{(4 i ^ {2} + 1) (- 4 i)} \\ & = \frac {\mathrm{e} ^ {i t}}{6} + \frac {\mathrm{e} ^ {- i t}}{6} + \frac {\mathrm{e} ^ {2 i t}}{6} + \frac {\mathrm{e} ^ {- 2 i t}}{6} \\ & = \frac {1}{3} (\cos t - \cos 2 t) \end{array}
$$

11. 求下列函数的拉氏逆变换.

(1) $F(s) = \frac{1}{(s^2 + 4)^2}$ ; 

(3) $F(s) = \frac{2s + 1}{s(s + 1)(s + 2)}$ ; 

(2) $F(s) = \frac{s}{s + 2};$ 

(4) $F(s) = \frac{1}{s^4 + 5s^2 + 4}$ ; 

(5) $F(s) = \frac{s + 1}{9s^2 + 6s + 5};$ 

(6) $F(s) = \ln \frac{s^2 - 1}{s^2}$ ; 

(7) $F(s) = \frac{s + 2}{(s^2 + 4s + 5)^2}$ ; 

(9) $F(s) = \frac{s^2 + 4s + 4}{(s^2 + 4s + 13)^2}$ ; 

(11) $F(s) = \frac{s + 3}{s^3 + 3s^2 + 6s + 4}$ ; 

(8) $F(s) = \frac{1}{(s^2 + 2s + 2)^2}$ ; 

(10) $F(s) = \frac{2s^2 + s + 5}{s^3 + 6s^2 + 11s + 6}$ ; 

(12) $F(s) = \frac{2s^2 + 3s + 3}{(s + 1)(s + 3)^3}$ ; 

(3) 

(13) $F(s) = \frac{1 + e^{-2s}}{s^2}$ ; (14) $F(s) = \frac{2s^3 + 10s^2 + 8s + 40}{s^2(s^2 + 9)}$ ; 

(15) $F(s) = \frac{s^2 - 3}{(s + 2)(s - 3)(s^2 + 2s + 5)}$ ; (16) $F(s) = \frac{2s^3 - s^2 - 1}{(s + 1)^2(s^2 + 1)^2}$ 

解

$$
\begin{array}{r l} \mathcal {L} ^ {- 1} \left[ \frac {1}{(s ^ {2} + 4) ^ {2}} \right] & = \mathcal {L} ^ {- 1} \left[ \frac {1}{1 6} \frac {2}{s ^ {2} + 4} + \frac {1}{8} \left(\frac {s}{s ^ {2} + 4}\right) ^ {\prime} \right] \\ & = \frac {1}{1 6} \mathcal {L} ^ {- 1} \left[ \frac {2}{s ^ {2} + 4} \right] + \frac {1}{8} \mathcal {L} ^ {- 1} \left[ \left(\frac {s}{s ^ {2} + 4}\right) ^ {\prime} \right] \\ & = \frac {1}{1 6} \sin 2 t - \frac {1}{8} t \cos 2 t \end{array} \tag {1}
$$

(2) 

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {s}{s + 2} \right] = \mathcal {L} ^ {- 1} \left[ 1 - \frac {2}{s + 2} \right] \\ & = \mathcal {L} ^ {- 1} [ 1 ] - \mathcal {L} ^ {- 1} \left[ \frac {2}{s + 2} \right] = \delta (t) - 2 e ^ {- 2 t} \end{array}
$$

$$
\begin{array}{r l}f (t)&= \mathscr {L} ^ {- 1} \left[ \frac {2 s + 1}{s (s + 1) (s + 2)} \right]\\&= \operatorname{Res} \left[ \frac {(2 s + 1) e ^ {s t}}{s (s + 1) (s + 2)}, 0 \right] + \operatorname{Res} \left[ \frac {(2 s + 1) e ^ {s t}}{s (s + 1) (s + 2)}, - 1 \right]\\&\quad + \operatorname{Res} \left[ \frac {(2 s + 1) e ^ {s t}}{s (s + 1) (s + 2)}, - 2 \right]\\&= \lim _ {s \rightarrow 0} \frac {(2 s + 1) e ^ {s t}}{(s + 1) (s + 2)} + \lim _ {s \rightarrow - 1} \frac {(2 s + 1) e ^ {s t}}{s (s + 2)} + \lim _ {s \rightarrow - 2} \frac {(2 s + 1) e ^ {s t}}{s (s + 1)}\\&= \frac {1}{2} + e ^ {- t} - \frac {3}{2} e ^ {- 2 t}\end{array}\tag {3}\tag{4}
$$

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {4} + 5 s ^ {2} + 4} \right] = \mathcal {L} ^ {- 1} \left[ \frac {1}{(s ^ {2} + 1) (s ^ {2} + 4)} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {1}{3} \cdot \frac {1}{s ^ {2} + 1} - \frac {1}{6} \frac {2}{s ^ {2} + 4} \right] \\ & = \frac {1}{3} \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + 1} \right] - \frac {1}{6} \mathcal {L} ^ {- 1} \left[ \frac {2}{s ^ {2} + 4} \right] \\ & = \frac {1}{3} \sin t - \frac {1}{6} \sin 2 t \end{array}
$$

(5) 

$$
\begin{array}{r l} f (t) & = \mathscr {L} ^ {- 1} \left[ \frac {s + 1}{9 s ^ {2} + 6 s + 5} \right] = \mathscr {L} ^ {- 1} \left[ \frac {s + 1}{9 \left(s + \frac {1}{3}\right) ^ {2} + 4} \right] \\ & = \frac {1}{9} \mathscr {L} ^ {- 1} \left[ \frac {s + \frac {1}{3}}{\left(s + \frac {1}{3}\right) ^ {2} + \left(\frac {2}{3}\right) ^ {2}} + \frac {\frac {2}{3}}{\left(s + \frac {1}{3}\right) ^ {2} + \left(\frac {2}{3}\right) ^ {2}} \right] \\ & = \frac {1}{9} \left(\cos \frac {2}{3} t \cdot e ^ {- \frac {1}{3} t} + \sin \frac {2}{3} t \cdot e ^ {- \frac {1}{3} t}\right) \end{array}
$$

$$
= \frac {1}{9} \left(\sin \frac {2}{3} t + \cos \frac {2}{3} t\right) e ^ {- \frac {1}{3} t}\tag{6}
$$

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \ln \frac {s ^ {2} - 1}{s ^ {2}} \right] = - \frac {1}{t} \mathcal {L} ^ {- 1} \left[ \left(\ln \frac {s ^ {2} - 1}{s ^ {2}}\right) ^ {\prime} \right] \\ & = - \frac {1}{t} \mathcal {L} ^ {- 1} \left[ \frac {2 s}{s ^ {2} - 1} - \frac {2}{s} \right] = - \frac {1}{t} \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 1} + \frac {1}{s + 1} - \frac {2}{s} \right] \\ & = - \frac {1}{t} (\mathrm{e} ^ {t} + \mathrm{e} ^ {- t} - 2) = \frac {2}{t} (1 - \mathrm{ch} t) \end{array}\tag{7}
$$

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {s + 2}{(s ^ {2} + 4 s + 5) ^ {2}} \right] = \mathcal {L} ^ {- 1} \left[ \frac {s + 2}{[ (s + 2) ^ {2} + 1 ] ^ {2}} \right] \\ & = \mathcal {L} ^ {- 1} \left[ - \frac {1}{2} \left(\frac {1}{(s + 2) ^ {2} + 1}\right) ^ {\prime} \right] = - \frac {1}{2} \mathcal {L} ^ {- 1} \left[ \left(\frac {1}{(s + 2) ^ {2} + 1}\right) ^ {\prime} \right] \\ & = - \frac {1}{2} \cdot (- t) \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 2) ^ {2} + 1} \right] = \frac {t}{2} \sin t \cdot e ^ {- 2 t} = \frac {1}{2} t e ^ {- 2 t} \sin t \end{array}\tag{8}
$$

$$
\begin{array}{l} f (t) = \mathscr {L} ^ {- 1} \left[ \frac {1}{(s ^ {2} + 2 s + 2) ^ {2}} \right] = \mathscr {L} ^ {- 1} \left[ \frac {1}{[ (s + 1) ^ {2} + 1 ] ^ {2}} \right] \\ = \frac {1}{2} \mathscr {L} ^ {- 1} \left\{\frac {1}{(s + 1) ^ {2} + 1} + \left[ \frac {s + 1}{(s + 1) ^ {2} + 1} \right] ^ {\prime} \right\} \\ = \frac {1}{2} \left(\mathscr {L} ^ {- 1} \left[ \frac {1}{(s + 1) ^ {2} + 1} \right] + \mathscr {L} ^ {- 1} \left[ \left(\frac {s + 1}{(s + 1) ^ {2} + 1}\right) ^ {\prime} \right]\right) \\ = \frac {1}{2} \left(\mathrm{e} ^ {- t} \sin t - t \mathscr {L} ^ {- 1} \left[ \frac {s + 1}{(s + 1) ^ {2} + 1} \right]\right) \\ = \frac {1}{2} (\mathrm{e} ^ {- t} \sin t - t \mathrm{e} ^ {- t} \cos t) \\ = \frac {1}{2} \mathrm{e} ^ {- t} (\sin t - t \cos t) \end{array}\tag{9}
$$

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {s ^ {2} + 4 s + 4}{(s ^ {2} + 4 s + 1 3) ^ {2}} \right] = \mathcal {L} ^ {- 1} \left[ \frac {(s + 2) ^ {2}}{[ (s + 2) ^ {2} + 9 ] ^ {2}} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 2) ^ {2} + 9} - \frac {9}{[ (s + 2) ^ {2} + 9 ] ^ {2}} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {1}{6} \cdot \frac {3}{(s + 2) ^ {2} + 3 ^ {2}} - \frac {1}{2} \left(\frac {s + 2}{(s + 2) ^ {2} + 3 ^ {2}}\right) ^ {\prime} \right] \\ & = \frac {1}{6} e ^ {- 2 t} \sin 3 t + \frac {1}{2} t \mathcal {L} ^ {- 1} \left[ \frac {s + 2}{(s + 2) ^ {2} + 3 ^ {2}} \right] \\ & = \frac {1}{6} e ^ {- 2 t} \sin 3 t + \frac {1}{2} t e ^ {- 2 t} \cos 3 t \\ & = \frac {1}{6} e ^ {- 2 t} (\sin 3 t + 3 t \cos 3 t) \end{array}
$$

$$
\begin{array}{l}f (t) = \mathcal {L} ^ {- 1} \left[ \frac {2 s ^ {2} + s + 5}{s ^ {3} + 6 s ^ {2} + 1 1 s + 6} \right] = \mathcal {L} ^ {- 1} \left[ \frac {2 s ^ {2} + s + 5}{(s + 1) (s + 2) (s + 3)} \right]\\= \operatorname{Res} \left[ \frac {(2 s ^ {2} + s + 5) e ^ {s t}}{(s + 1) (s + 2) (s + 3)}, - 1 \right] + \operatorname{Res} \left[ \frac {(2 s ^ {2} + s + 5) e ^ {s t}}{(s + 1) (s + 2) (s + 3)}, - 2 \right]\\+ \operatorname{Res} \left[ \frac {(2 s ^ {2} + s + 5) e ^ {s t}}{(s + 1) (s + 2) (s + 3)}, - 3 \right]\\= \lim _ {s \rightarrow - 1} \frac {2 s ^ {2} + s + 5}{(s + 2) (s + 3)} e ^ {s t} + \lim _ {s \rightarrow - 2} \frac {2 s ^ {2} + s + 5}{(s + 1) (s + 3)} + \lim _ {s \rightarrow - 3} \frac {2 s ^ {2} + s + 5}{(s + 1) (s + 2)} e ^ {s t}\\= 3 e ^ {- t} - 1 1 e ^ {- 2 t} + 1 0 e ^ {- 3 t}\end{array}\tag {10}
$$

(11) 

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {s + 3}{s ^ {3} + 3 s ^ {2} + 6 s + 4} \right] = \mathcal {L} ^ {- 1} \left[ \frac {s + 3}{(s + 1) ^ {3} + 3 (s + 1)} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 1) ^ {2} + 3} + \frac {2}{[ (s + 1) ^ {2} + 3 ] (s + 1)} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 1) ^ {2} + 3} + \frac {2}{3} \cdot \frac {1}{s + 1} - \frac {2}{3} \frac {s + 1}{(s + 1) ^ {2} + 3} \right] \\ & = \frac {1}{\sqrt {3}} \mathcal {L} ^ {- 1} \left[ \frac {\sqrt {3}}{(s + 1) ^ {2} + (\sqrt {3}) ^ {2}} \right] + \frac {2}{3} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 1} \right] - \frac {2}{3} \mathcal {L} ^ {- 1} \left[ \frac {s + 1}{(s + 1) ^ {2} + (\sqrt {3}) ^ {2}} \right] \\ & = \frac {\sqrt {3}}{3} e ^ {- t} \sin \sqrt {3} t + \frac {2}{3} e ^ {- t} - \frac {2}{3} e ^ {- t} \cos \sqrt {3} t \\ & = \frac {1}{3} e ^ {- t} (2 - 2 \cos \sqrt {3} t + \sqrt {3} \sin \sqrt {3} t) \end{array}
$$

(12) 

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {2 s ^ {2} + 3 s + 3}{(s + 1) (s + 3) ^ {3}} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {1}{4} \cdot \frac {1}{s + 1} - \frac {1}{4} \frac {1}{s + 3} + \frac {3}{2} \frac {1}{(s + 3) ^ {2}} - 6 \cdot \frac {1}{(s + 3) ^ {3}} \right] \\ & = \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 1} \right] - \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 3} \right] + \frac {3}{2} \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 3) ^ {2}} \right] - 6 \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 3) ^ {3}} \right] \\ & = \frac {1}{4} e ^ {- t} - \frac {1}{4} e ^ {- 3 t} + \frac {3}{2} t e ^ {- 3 t} - 3 t ^ {2} e ^ {- 3 t} \end{array} \tag {12}
$$

(13) 

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {1 + e ^ {- 2 s}}{s ^ {2}} \right] = \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2}} \right] + \mathcal {L} ^ {- 1} \left[ \frac {e ^ {- 2 s}}{s ^ {2}} \right] \\ & = t + (t - 2) u (t - 2) = \left\{ \begin{array}{l l} t & 0 \leqslant t <   2 \\ 2 (t - 1) & t \geqslant 2 \end{array} \right. \\ f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {2 s ^ {3} + 1 0 s ^ {2} + 8 s + 4 0}{s ^ {2} (s ^ {2} + 9)} \right] \\ & = \frac {1}{9} \mathcal {L} ^ {- 1} \left[ \frac {2 s ^ {3} + 1 0 s ^ {2} + 8 s + 4 0}{s ^ {2}} - \frac {2 s ^ {3} + 1 0 s ^ {2} + 8 s + 4 0}{s ^ {2} + 9} \right] \end{array}\tag{14}
$$

$$
\begin{array}{l} = \frac {1}{9} \mathcal {L} ^ {- 1} \left[ \left(2 s + 1 0 + \frac {8}{s} + \frac {4 0}{s ^ {2}}\right) - \left(2 s + 1 0 - \frac {1 0 s + 5 0}{s ^ {2} + 9}\right) \right] \\ = \frac {1}{9} \mathcal {L} ^ {- 1} \left[ \frac {8}{s} + \frac {4 0}{s ^ {2}} + 1 0 \cdot \frac {s}{s ^ {2} + 9} + 5 0 \cdot \frac {1}{s ^ {2} + 9} \right] \\ = \frac {1}{9} (8 + 4 0 t + 1 0 \cos 3 t + \frac {5 0}{3} \sin 3 t) \\ = \frac {1}{2 7} (2 4 + 1 2 0 t + 3 0 \cos 3 t + 5 0 \sin 3 t) \end{array}
$$

(15) 

$$
\begin{array}{r l} F (s) & = \frac {s ^ {2} - 3}{(s + 2) (s - 3) (s ^ {2} + 2 s + 5)} \\ & = \frac {A}{s + 2} + \frac {B}{s - 3} + \frac {C s + D}{s ^ {2} + 2 s + 5} \end{array}
$$

待定系数 $A = -\frac{1}{25}, B = \frac{3}{50}, C = -\frac{1}{50}, D = \frac{7}{10}$ ,

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] \\ & = - \frac {1}{2 5} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 2} \right] + \frac {3}{5 0} \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 3} \right] \\ & - \frac {1}{5 0} \mathcal {L} ^ {- 1} \left[ \frac {s + 1}{(s + 1) ^ {2} + 4} - \frac {1 8 \times 2}{(s + 1) ^ {2} + 4} \right] \\ & = \frac {3}{5 0} \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 3} \right] - \frac {1}{2 5} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 2} \right] \\ & - \frac {1}{5 0} \mathcal {L} ^ {- 1} \left[ \frac {s + 1}{(s + 1) ^ {2} + 4} \right] + \frac {9}{2 5} \mathcal {L} ^ {- 1} \left[ \frac {2}{(s + 1) ^ {2} + 4} \right] \\ & = \frac {3}{5 0} e ^ {3 t} - \frac {1}{2 5} e ^ {- 2 t} - \frac {1}{5 0} e ^ {- t} \cos 2 t + \frac {9}{2 5} e ^ {- t} \sin 2 t \end{array}
$$

(16) 

$$
\begin{array}{r l} F (s) & = \frac {2 s ^ {3} - s ^ {2} - 1}{(s + 1) ^ {2} (s ^ {2} + 1) ^ {2}} = \frac {1}{2} \frac {1}{s ^ {2} + 1} - \frac {1}{2} \frac {1 - s ^ {2}}{(s ^ {2} + 1) ^ {2}} - \frac {1}{(s + 1) ^ {2}} \\ f (t) & = \mathscr {L} ^ {- 1} [ F (s) ] \\ & = \frac {1}{2} \mathscr {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + 1} \right] - \frac {1}{2} \mathscr {L} ^ {- 1} \left[ \frac {1 - s ^ {2}}{(s ^ {2} + 1) ^ {2}} \right] - \mathscr {L} ^ {- 1} \left[ \frac {1}{(s + 1) ^ {2}} \right] \\ & = \frac {1}{2} \mathscr {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + 1} \right] - \frac {1}{2} \mathscr {L} ^ {- 1} \left[ \left(\frac {s}{s ^ {2} + 1}\right) ^ {\prime} \right] + \mathscr {L} ^ {- 1} \left[ \left(\frac {1}{s + 1}\right) ^ {\prime} \right] \\ & = \frac {1}{2} \sin t + \frac {1}{2} t \cos t - t e ^ {- t} \end{array}
$$

12. 试求下列微分方程或微分方程组初值问题的解.

(1) $x'' + k^2 x = 0, x(0) = A, x'(0) = B$ ; 

(2) $x'' + 4x' + 3x = \mathrm{e}^{-t}, x(0) = x'(0) = 1;$ 

(3) $x'' + k^2 x = a[u(t) - u(t - b)], x(0) = x'(0) = 0;$ 

(4) $x'' - x = 4\sin t + 5\cos 2t, x(0) = -1, x'(0) = -2;$ 

(5) $x^{(4)} + 2x^{\prime \prime \prime} - 2x^{\prime} - x = \delta (t), x(0) = x^{\prime}(0) = x^{\prime \prime}(0) = x^{\prime \prime \prime}(0) = 0;$ 

(6) $x^{(4)} + 2x'' + x = \sin t, x(0) = 1, x'(0) = -2, x''(0) = 3, x'''(0) = 0;$ 

(7) $x'' + 4x' + 5x = f(t), x(0) = c_1, x'(0) = c_2;$ 

(8) $x^{\prime \prime \prime} + x^{\prime} = \mathrm{e}^{2t} + \delta (t) + \delta (t - 1), x(0) = x^{\prime}(0) = x^{\prime \prime}(0) = 0;$ 

(9) $x'' + 4x' + 5x = \delta(t) + \delta'(t), x(0) = 0, x'(0) = 2;$ 

(10) $x^{(4)} + x^{\prime \prime \prime} = 3\delta (t) + u(t - 1) + \cos t, x(0) = x'(0) = x^{\prime \prime \prime}(0) = 0, x''(0) = c$ （常数）；

$$
\left\{ \begin{array}{l l} x ^ {\prime} + y ^ {\prime} = 1 + \delta (t), \\ x ^ {\prime} - y ^ {\prime} = t + \delta (t - 1), \end{array} \right. \quad x (0) = a, y (0) = b; \tag {11}
$$

$$
\left(1 2\right) \left\{ \begin{array}{l l} x ^ {\prime} + x - y = \mathrm{e} ^ {t}, \\ 3 x + y ^ {\prime} - 2 y = 2 \mathrm{e} ^ {t}, \end{array} \quad x (0) = y (0) = 1; \right.
$$

$$
\left\{ \begin{array}{l l} y ^ {\prime} - 2 z ^ {\prime} = f (t), \\ y ^ {\prime \prime} - z ^ {\prime \prime} + z = 0, \end{array} \right. \quad y (0) = y ^ {\prime} (0) = z (0) = z ^ {\prime} (0) = 0; \tag {13}
$$

$$
(1 5) \left\{ \begin{array}{l l} x + y ^ {\prime \prime} - y + z = 0, & x (0) = 1, y (0) = z (0) = x ^ {\prime} (0) = y ^ {\prime} (0) = z ^ {\prime} (0) = 0. \\ x + y + z ^ {\prime \prime} - z = 0, \end{array} \right.
$$

解 (1) 设 $X(s) = \mathcal{L}[x(t)]$ 将方程两边取拉氏变换得

$$
s ^ {2} X (s) - A s - B + k ^ {2} X (s) = 0
$$

解之得

$$
X (s) = \frac {A s + B}{s ^ {2} + k ^ {2}}
$$

取拉氏逆变换得

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {A s + B}{s ^ {2} + k ^ {2}} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {A s}{s ^ {2} + k ^ {2}} \right] + \mathcal {L} ^ {- 1} \left[ \frac {B}{s ^ {2} + k ^ {2}} \right] \\ & = A \cos k t + \frac {B}{k} \sin k t \end{array}
$$

(2) 对方程两边取拉氏变换, 并考虑到初始条件, 得

$$
s ^ {2} X (s) - s - 1 + 4 s X (s) - 4 + 3 X (s) = \frac {1}{s + 1}
$$

整理后解出 $X(s)$ 得

$$
\begin{array}{r l} X (s) & = \frac {1}{(s + 3) (s + 1) ^ {2}} + \frac {s + 5}{(s + 1) (s + 3)} \\ & = \frac {1}{2} \cdot \frac {1}{(s + 1) ^ {2}} - \frac {3}{4} \cdot \frac {1}{s + 3} + \frac {7}{4} \cdot \frac {1}{s + 1} \end{array}
$$

再取拉氏逆变换得其解为

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] \\ & = \frac {1}{2} \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 1) ^ {2}} \right] - \frac {3}{4} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 3} \right] + \frac {7}{4} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 1} \right] \\ & = \frac {1}{2} t e ^ {- t} - \frac {3}{4} e ^ {- 3 t} + \frac {7}{4} e ^ {- t} \\ & = \frac {1}{4} [ (2 t + 7) e ^ {- t} - 3 e ^ {- 3 t} ] \end{array}
$$

(3) 对方程两边取拉氏变换, 并代入初始条件, 得

$$
s ^ {2} X (s) + k ^ {2} X (s) = a \left(\frac {1}{s} - \frac {\mathrm{e} ^ {- b s}}{s}\right)
$$

解出 $X(s)$ ，得

$$
X (s) = a \frac {1 - \mathrm{e} ^ {- b s}}{s \left(s ^ {2} + k ^ {2}\right)} = \frac {a}{k ^ {2}} \left(\frac {1}{s} - \frac {s}{s ^ {2} + k ^ {2}}\right) \left(1 - \mathrm{e} ^ {- b s}\right)
$$

取拉氏逆变换, 得 $x(t)$ ,

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] \\ & = \frac {a}{k ^ {2}} \left(\mathcal {L} ^ {- 1} \left[ \frac {1}{s} - \frac {s}{s ^ {2} + k ^ {2}} \right] - \mathcal {L} ^ {- 1} \left[ \left(\frac {1}{s} - \frac {s}{s ^ {2} + k ^ {2}}\right) \mathrm{e} ^ {- b s} \right]\right) \\ & = \frac {a}{k ^ {2}} \{(1 - \cos k t) - [ 1 - \cos k (t - b) ] u (t - b) \} \\ & = \frac {2 a}{k ^ {2}} \sin^ {2} \frac {k t}{2} - \frac {a}{k ^ {2}} [ 1 - \cos k (t - b) ] u (t - b) \end{array}
$$

(4) 方程两边取拉氏变换, 并代入初始条件, 得

$$
s ^ {2} X (s) + s + 2 - X (s) = \frac {4}{s ^ {2} + 1} + \frac {5 s}{s ^ {2} + 4}
$$

整理后，得

$$
\begin{array}{r l} X (s) & = \frac {4}{(s ^ {2} - 1) (s ^ {2} + 1)} + \frac {5 s}{(s ^ {2} - 1) (s ^ {2} + 4)} - \frac {s + 2}{s ^ {2} - 1} \\ & = - \frac {2}{s ^ {2} + 1} - \frac {s}{s ^ {2} + 4} \end{array}
$$

取拉氏逆变换得

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] = - 2 \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + 1} \right] - \mathcal {L} ^ {- 1} \left[ \frac {s}{s ^ {2} + 4} \right] \\ & = - 2 \sin t - \cos 2 t \end{array}
$$

(5) 对方程两边取拉氏变换, 且代入初始条件得

$$
s ^ {4} X (s) + 2 s ^ {3} X (s) - 2 s X (s) - X (s) = 1
$$

解出 $X(s)$ :

$$
X (s) = \frac {1}{s ^ {4} + 2 s ^ {3} - 2 s - 1} = \frac {1}{(s + 1) ^ {3} (s - 1)}
$$

$$
= \frac {A}{s + 1} + \frac {B}{(s + 1) ^ {2}} + \frac {C}{(s + 1) ^ {3}} + \frac {D}{s - 1}
$$

用待定系数法确定系数 A, B, C, D.

$$
A (s + 1) ^ {2} (s - 1) + B (s + 1) (s - 1) + C (s - 1) + D (s + 1) ^ {3} = 1
$$

令 $s = 1$ 得 $D = \frac{1}{8}$ . 令 $s = -1$ , 得 $C = -\frac{1}{2}$ , 代入上面方程得,

$$
A (s + 1) ^ {2} (s - 1) + B (s + 1) (s - 1) = 1 + \frac {1}{2} (s - 1) - \frac {1}{8} (s + 1) ^ {3}
$$

再令 s=0，得 $A+B=-\frac{3}{8}$ 。令 s=2 得 $3A+B=-\frac{5}{8}$ ，解得 $A=-\frac{1}{8}, B=-\frac{1}{4}$ 。于是

$$
X (s) = - \frac {1}{8} \cdot \frac {1}{s + 1} - \frac {1}{4} \frac {1}{(s + 1) ^ {2}} - \frac {1}{2} \frac {1}{(s + 1) ^ {3}} + \frac {1}{8} \cdot \frac {1}{s - 1}
$$

取拉氏逆变换得到原方程解

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] \\ & = \frac {1}{8} \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 1} \right] - \frac {1}{8} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 1} \right] - \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 1) ^ {2}} \right] - \frac {1}{2} \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 1) ^ {3}} \right] \\ & = \frac {1}{8} \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 1} \right] - \frac {1}{8} \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 1} \right] + \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \left(\frac {1}{s + 1}\right) ^ {\prime} \right] - \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \left(\frac {1}{s + 1}\right) ^ {\prime \prime} \right] \\ & = \frac {1}{8} e ^ {t} - \frac {1}{8} e ^ {- t} - \frac {1}{4} t e ^ {- t} - \frac {1}{4} t ^ {2} e ^ {- t} \\ & = \frac {1}{8} e ^ {t} - \frac {1}{8} (2 t ^ {2} + 2 t + 1) e ^ {- t} \end{array}
$$

(6) 对方程两边取拉氏变换, 并利用初始条件, 得

$$
s ^ {4} X (s) - s ^ {3} + 2 s ^ {2} - 3 s + 2 s ^ {2} X (s) - 2 s + 4 + X (s) = \frac {1}{s ^ {2} + 1}
$$

整理得

$$
(s ^ {4} + 2 s ^ {2} + 1) X (s) = \frac {1}{s ^ {2} + 1} + s ^ {3} - 2 s ^ {2} + 5 s - 4
$$

即

$$
\begin{array}{r l} X (s) & = \frac {1}{(s ^ {2} + 1) ^ {3}} + \frac {s ^ {3} - 2 s ^ {2} + 5 s - 4}{(s ^ {2} + 1) ^ {2}} \\ & = \frac {1}{(s ^ {2} + 1) ^ {3}} + \frac {(s ^ {3} + s) - 2 (s ^ {2} + 1) + 4 s - 2}{(s ^ {2} + 1) ^ {2}} \\ & = \frac {1}{(s ^ {2} + 1) ^ {3}} + \frac {s}{s ^ {2} + 1} - \frac {2}{s ^ {2} + 1} + \frac {4 s - 2}{(s ^ {2} + 1) ^ {2}} \end{array}
$$

利用拉氏变换的性质可得

$$
\mathcal {L} ^ {- 1} \left[ \frac {1}{(s ^ {2} + 1) ^ {3}} \right] = \frac {3}{8} \sin t - \frac {3}{8} t \cos t - \frac {1}{8} t ^ {2} \sin t
$$

$$
\mathscr {L} ^ {- 1} \left[ \frac {4 s - 2}{(s ^ {2} + 1) ^ {2}} \right] = 2 t \sin t - \sin t + t \cos t
$$

$$
\mathcal {L} ^ {- 1} \left[ \frac {s}{s ^ {2} + 1} \right] = \cos t
$$

$$
\mathcal {L} ^ {- 1} \left[ \frac {2}{s ^ {2} + 1} \right] = 2 \sin t
$$

所以有

$$
\begin{array}{r l} x (t) & = \frac {3}{8} \sin t - \frac {3}{8} t \cos t - \frac {1}{8} t ^ {2} \sin t + \cos t - 2 \sin t + 2 t \sin t - \sin t + t \cos t \\ & = \left(1 + \frac {5}{8} t\right) \cos t - \left(\frac {2 1}{8} - 2 t + \frac {1}{8} t ^ {2}\right) \sin t \end{array}
$$

(7) 对方程两边取拉氏变换得

$$
s ^ {2} X (s) - c _ {1} s - c _ {2} + 4 s X (s) - 4 c _ {1} + 5 X (s) = F (s)
$$

整理得

$$
\begin{array}{r l} X (s) & = \frac {F (s)}{s ^ {2} + 4 s + 5} + \frac {c _ {1} s + c _ {2} + 4 c _ {1}}{s ^ {2} + 4 s + 5} \\ & = \frac {F (s)}{(s + 2) ^ {2} + 1} + c _ {1} \frac {s + 2}{(s + 2) ^ {2} + 1} + \frac {c _ {2} + 2 c _ {1}}{(s + 2) ^ {2} + 1} \end{array}
$$

取拉氏逆变换并利用卷积定理得

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} \left[ F (s) \cdot \frac {1}{(s + 2) ^ {2} + 1} \right] \\ & \quad + c _ {1} \mathcal {L} ^ {- 1} \left[ \frac {s + 2}{(s + 2) ^ {2} + 1} \right] + (c _ {2} + 2 c _ {1}) \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 2) ^ {2} + 1} \right] \\ & = f (t) * e ^ {- 2 t} \sin t + c _ {1} e ^ {- 2 t} \cos t + (c _ {2} + 2 c _ {1}) e ^ {- 2 t} \sin t \\ & = f (t) * e ^ {- 2 t} \sin t + e ^ {- 2 t} [ c _ {1} \cos t + (c _ {2} + 2 c _ {1}) \sin t ] \end{array}
$$

(8) 对方程两边取拉氏变换得

$$
s ^ {3} X (s) + s X (s) = \frac {1}{s - 2} + 1 + e ^ {- s}
$$

$$
(s ^ {3} + s) X (s) = \frac {s - 1}{s - 2} + e ^ {- s}
$$

$$
X (s) = \frac {s - 1}{(s - 2) s (s ^ {2} + 1)} + \frac {\mathrm{e} ^ {- s}}{s (s ^ {2} + 1)}
$$

部分分式

$$
\frac {s - 1}{(s - 2) s \left(s ^ {2} + 1\right)} = \frac {A}{s - 2} + \frac {B}{s} + \frac {C s + D}{s ^ {2} + 1}
$$

用待定系数法得

$$
A = \frac {1}{1 0}, B = \frac {1}{2}, C = - \frac {3}{5}, D = - \frac {1}{5}
$$

因此

$$
\begin{array}{r l} \mathcal {L} ^ {- 1} \left[ \frac {s - 1}{(s - 2) s (s ^ {2} + 1)} \right] & = \frac {1}{1 0} \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 2} \right] + \frac {1}{2} \mathcal {L} ^ {- 1} \left[ \frac {1}{s} \right] - \frac {3}{5} \mathcal {L} ^ {- 1} \left[ \frac {s}{s ^ {2} + 1} \right] \\ & - \frac {1}{5} \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + 1} \right] \\ & = \frac {1}{1 0} e ^ {2 t} + \frac {1}{2} - \frac {3}{5} \cos t - \frac {1}{5} \sin t \end{array}
$$

而利用卷积定理

$$
\begin{array}{r l} \mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- s}}{s (s ^ {2} + 1)} \right] & = \mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- s}}{s} \cdot \frac {1}{s ^ {2} + 1} \right] = \mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- s}}{s} \right] * \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + 1} \right] \\ & = u (t - 1) * \sin t = u (t - 1) (1 - \cos t) \end{array}
$$

所以

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {s - 1}{(s - 2) s (s ^ {2} + 1)} \right] + \mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- s}}{s (s ^ {2} + 1)} \right] \\ & = \frac {1}{2} + \frac {1}{1 0} \mathrm{e} ^ {2 t} - \frac {3}{5} \cos t - \frac {1}{5} \sin t + u (t - 1) (1 - \cos t). \end{array}
$$

(9) 对方程两边取拉氏变换, 并代入初始条件注意这里

$$
\begin{array}{r l} \mathcal {L} [ \delta^ {\prime} (t) ] & = \int_ {0} ^ {+ \infty} \delta^ {\prime} (t) e ^ {- s t} d t = \int_ {- \infty} ^ {+ \infty} \delta^ {\prime} (t) e ^ {- s t} d t \\ & = - (- s) \int_ {- \infty} ^ {+ \infty} \delta (t) e ^ {- s t} d t = s \\ s ^ {2} X (s) - 2 + 4 s X (s) + 5 X (s) & = 1 + s \\ (s ^ {2} + 4 s + 5) X (s) & = s + 3 \\ X (s) & = \frac {s + 3}{(s ^ {2} + 4 s + 5)} = \frac {s + 2 + 1}{(s + 2) ^ {2} + 1} \\ & = \frac {s + 2}{(s + 2) ^ {2} + 1} + \frac {1}{(s + 2) ^ {2} + 1} \end{array}
$$

所以原方程的解为

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {s + 2}{(s + 2) ^ {2} + 1} \right] + \mathcal {L} ^ {- 1} \left[ \frac {1}{(s + 2) ^ {2} + 1} \right] \\ & = \mathrm{e} ^ {- 2 t} (\cos t + \sin t) \end{array}
$$

(10) 方程两边取拉氏变换, 得

$$
\begin{array}{r l} & s ^ {4} X (s) - c s + s ^ {3} X (s) - c = 3 + \frac {\mathrm{e} ^ {- s}}{s} + \frac {s}{s ^ {2} + 1} \\ & s ^ {3} (s + 1) X (s) = c (s + 1) + 3 + \frac {\mathrm{e} ^ {- s}}{s} + \frac {s}{s ^ {2} + 1} \\ & X (s) = \frac {c}{s ^ {3}} + \frac {3}{s ^ {3} (s + 1)} + \frac {\mathrm{e} ^ {- s}}{s ^ {4} (s + 1)} + \frac {1}{s ^ {2} (s + 1) (s ^ {2} + 1)} \end{array}
$$

$$
\begin{array}{r l}\mathcal {L} ^ {- 1} \left[ \frac {3}{s ^ {3} (s + 1)} \right]&= 3 \left(\operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {3} (s + 1)}, 0 \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {3} (s + 1)}, - 1 \right]\right)\\&= 3 \left(\lim _ {s \rightarrow 0} \frac {1}{2} \cdot \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} \left(\frac {\mathrm{e} ^ {s t}}{s + 1}\right) + \lim _ {s \rightarrow - 1} \frac {\mathrm{e} ^ {s t}}{s ^ {3}}\right)\\&= \frac {3}{2} (t ^ {2} - 2 t + 2) - 3 \mathrm{e} ^ {- t}\end{array}
$$

$$
\begin{array}{r l}\mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {4} (s + 1)} \right]&= \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {4} (s + 1)}, 0 \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {4} (s + 1)}, - 1 \right]\\&= \frac {1}{3 !} \frac {\mathrm{d} ^ {3}}{\mathrm{d} s ^ {3}} \left(\frac {\mathrm{e} ^ {s t}}{s + 1}\right) \Big | _ {s = 0} + \lim _ {s \rightarrow - 1} \frac {\mathrm{e} ^ {s t}}{s ^ {4}}\\&= \frac {1}{6} (t ^ {3} - 3 t ^ {2} + 6 t - 6) + \mathrm{e} ^ {- t}\\&= \frac {t ^ {3}}{6} - \frac {1}{2} t ^ {2} + t - 1 + \mathrm{e} ^ {- t}\end{array}
$$

$$
\begin{array}{r l}\mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} (s + 1) (s ^ {2} + 1)} \right]&= \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1) (s ^ {2} + 1)}, 0 \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1) (s ^ {2} + 1)}, - 1 \right]\\&\quad + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1) (s ^ {2} + 1)}, i \right] + \operatorname{Res} \left[ \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1) (s ^ {2} + 1)}, - i \right]\\&= \lim _ {s \rightarrow 0} \left(\frac {\mathrm{e} ^ {s t}}{(s + 1) (s ^ {2} + 1)}\right) ^ {\prime} + \lim _ {s \rightarrow - 1} \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s ^ {2} + 1)}\\&\quad + \lim _ {s \rightarrow i} \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1) (s + i)} + \lim _ {s \rightarrow - i} \frac {\mathrm{e} ^ {s t}}{s ^ {2} (s + 1) (s - i)}\\&= t - 1 + \frac {1}{2} e ^ {- t} + \frac {1}{2} (\cos t - \sin t)\end{array}
$$

因此原方程的解为

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] \\ & = c \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {3}} \right] + 3 \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {3} (s + 1)} \right] + \mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- s}}{s ^ {4} (s + 1)} \right] + \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} (s + 1) (s ^ {2} + 1)} \right] \\ & = \frac {c}{2} t ^ {2} + t - 1 + \frac {1}{2} \mathrm{e} ^ {- t} + \frac {1}{2} (\cos t - \sin t) + \frac {3}{2} t ^ {2} - t + 1 - 3 \mathrm{e} ^ {- t} \\ & + u (t - 1) \left(\frac {1}{6} t ^ {3} - \frac {1}{2} t ^ {2} + t - 1 + \mathrm{e} ^ {- t}\right) \\ & = \frac {3 + c}{2} t ^ {2} - \frac {5}{2} \mathrm{e} ^ {- t} + \frac {1}{2} (\cos t - \sin t) + u (t - 1) \left(\frac {1}{6} t ^ {3} - \frac {1}{2} t ^ {2} + t - 1 + \mathrm{e} ^ {- t}\right) \end{array}
$$

(11) 设 $X(s) = \mathcal{L}[x(t)], Y(s) = \mathcal{L}[y(t)]$ . 对方程组两边取拉氏变换且代入初始条件, 得

$$
\left\{ \begin{array}{l} s X (s) - a + s Y (s) - b = \frac {1}{s} + 1 \\ s X (s) - a - s Y (s) + b = \frac {1}{s ^ {2}} + e ^ {- s} \end{array} \right.
$$

整理后，得

$$
\left\{ \begin{array}{l} X (s) + Y (s) = \frac {1 + s}{s ^ {2}} + \frac {a + b}{s} \\ X (s) - Y (s) = \frac {1}{s ^ {3}} + \frac {\mathrm{e} ^ {- s}}{s} + \frac {a - b}{s} \end{array} \right.
$$

解之得

$$
\left\{ \begin{array}{l} X (s) = \frac {1}{2} \left(\frac {1}{s ^ {3}} + \frac {1 + s}{s ^ {2}} + \frac {\mathrm{e} ^ {- s}}{s} + \frac {2 a}{s}\right) \\ Y (s) = \frac {1}{2} \left(- \frac {1}{s ^ {3}} + \frac {1 + s}{s ^ {2}} - \frac {\mathrm{e} ^ {- s}}{s} + \frac {2 b}{s}\right) \end{array} \right.
$$

对上述方程组两边取拉氏逆变换，得

$$
\begin{array}{r l} x (t) & = \mathcal {L} ^ {- 1} [ X (s) ] \\ & = \frac {1}{2} \left(\mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {3}} \right] + \mathcal {L} ^ {- 1} \left[ \frac {1 + s}{s ^ {2}} \right] + \mathcal {L} ^ {- 1} \left[ \frac {2 a}{s} \right] + \mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- s}}{s} \right]\right) \\ & = \frac {1}{2} \left[ \frac {1}{2} t ^ {2} + t + 1 + 2 a + u (t - 1) \right] \\ y (t) & = \mathcal {L} ^ {- 1} [ Y (s) ] \\ & = \frac {1}{2} \left(\mathcal {L} ^ {- 1} \left[ - \frac {1}{s ^ {3}} \right] + \mathcal {L} ^ {- 1} \left[ \frac {1 + s}{s ^ {2}} \right] - \mathcal {L} ^ {- 1} \left[ \frac {\mathrm{e} ^ {- s}}{s} \right] + \mathcal {L} ^ {- 1} \left[ \frac {2 b}{s} \right]\right) \\ & = \frac {1}{2} \left[ - \frac {1}{2} t ^ {2} + t + 2 b + 1 - u (t - 1) \right] \end{array}
$$

因此原方程组的解为

$$
\left\{ \begin{array}{l} x (t) = \frac {1}{4} t ^ {2} + \frac {1}{2} t + \frac {1}{2} + a + \frac {1}{2} u (t - 1) \\ y (t) = - \frac {1}{4} t ^ {2} + \frac {1}{2} t + \frac {1}{2} + b - \frac {1}{2} u (t - 1) \end{array} \right.
$$

(12) 对方程组两边取拉氏变换并代入初始条件, 得

$$
\left\{ \begin{array}{l} s X (s) - 1 + X (s) - Y (s) = \frac {1}{s - 1} \\ 3 X (s) + s Y (s) - 1 - 2 Y (s) = 2 \frac {1}{s - 1} \end{array} \right.
$$

整理后，得

$$
\left\{ \begin{array}{l} (s + 1) X (s) - Y (s) = \frac {s}{s - 1} \\ 3 X (s) + (s - 2) Y (s) = \frac {s + 1}{s - 1} \end{array} \right.
$$

解之得

$$
\left\{ \begin{array}{l} X (s) = \frac {1}{s - 1} \\ Y (s) = \frac {1}{s - 1} \end{array} \right.
$$

取拉氏逆变换得到原方程组的解为

$$
\left\{ \begin{array}{l} x (t) = \mathscr {L} ^ {- 1} [ X (s) ] = \mathscr {L} ^ {- 1} \left[ \frac {1}{s - 1} \right] = e ^ {t} \\ y (t) = e ^ {t} \end{array} \right.
$$

(13) 对方程组两边取拉氏变换并代入初始条件, 设 $Y(s)=\mathcal{L}[y(t)]$ , $Z(s)=\mathcal{L}[z(t)]$ , $F(s)=\mathcal{L}[f(t)]$ , 得

$$
\left\{ \begin{array}{l} s Y (s) - 2 s Z (s) = F (s) \\ s ^ {2} Y (s) - s ^ {2} Z (s) + Z (s) = 0 \end{array} \right.
$$

整理后，解之得

$$
\left\{ \begin{array}{l} Y (s) = \frac {F (s)}{s} - 2 \frac {s F (s)}{s ^ {2} + 1} \\ Z (s) = - \frac {s F (s)}{s ^ {2} + 1} \end{array} \right.
$$

取拉氏逆变换得到原方程组的解为

$$
\begin{array}{r l} y (t) & = \mathcal {L} ^ {- 1} [ Y (s) ] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {1}{s} \cdot F (s) \right] - 2 \mathcal {L} ^ {- 1} \left[ \frac {s}{s ^ {2} + 1} \cdot F (s) \right], \\ & = 1 * f (t) - 2 \cos t * f (t) = (1 - 2 \cos t) * f (t) \\ z (t) & = \mathcal {L} ^ {- 1} [ Z (t) ] = - \mathcal {L} ^ {- 1} \left[ \frac {s}{s ^ {2} + 1} \cdot F (s) \right] \\ & = - \cos t * f (t) \end{array}
$$

即解为

$$
\left\{ \begin{array}{l} y (t) = (1 - 2 \cos t) * f (t) \\ z (t) = - \cos t * f (t) \end{array} \right.
$$

(14) 方程组中每个方程两边取拉氏变换, 得

$$
\left\{ \begin{array}{l} (2 s ^ {2} - s + 9) X (s) - (s ^ {2} + s + 3) Y (s) = 1 + 2 s \\ (2 s ^ {2} + s + 7) X (s) - (s ^ {2} - s + 5) Y (s) = 3 + 2 s \end{array} \right.
$$

整理得

$$
\left\{ \begin{array}{l} 2 X (s) - Y (s) = \frac {2 s + 2}{s ^ {2} + 4} \\ X (s) + Y (s) = \frac {1}{s - 1} \end{array} \right.
$$

解之得

$$
\left\{ \begin{array}{l} X (s) = \frac {1}{3} \cdot \frac {1}{s - 1} + \frac {2}{3} \cdot \frac {s}{s ^ {2} + 4} + \frac {1}{3} \cdot \frac {2}{s ^ {2} + 4} \\ Y (s) = \frac {2}{3} \cdot \frac {1}{s - 1} - \frac {2}{3} \cdot \frac {s}{s ^ {2} + 4} - \frac {1}{3} \cdot \frac {2}{s ^ {2} + 4} \end{array} \right.
$$

再取拉氏逆变换得到其解为

$$
\left\{ \begin{array}{l} x (t) = \mathscr {L} ^ {- 1} [ X (s) ] = \frac {1}{3} \mathrm{e} ^ {t} + \frac {2}{3} \cos 2 t + \frac {1}{3} \sin 2 t \\ y (t) = \mathscr {L} ^ {- 1} [ Y (s) ] = \frac {2}{3} \mathrm{e} ^ {t} - \frac {2}{3} \cos 2 t - \frac {1}{3} \sin 2 t \end{array} \right.
$$

(15) 对方程组中各方程两边取拉氏变换, 得

$$
\left\{ \begin{array}{l} (s ^ {2} - 1) X (s) + Y (s) + Z (s) = s \\ X (s) + (s ^ {2} - 1) Y (s) + Z (s) = 0 \\ X (s) + Y (s) + (s ^ {2} - 1) Z (s) = 0 \end{array} \right.
$$

由后两个方程得 $Y(s) = Z(s), X(s) = -s^2 Y(s)$ 代入第一个方程解得

$$
\left\{ \begin{array}{l} X (s) = \frac {s ^ {3}}{(s ^ {2} + 1) (s ^ {2} - 2)} = \frac {2}{3} \frac {s}{s ^ {2} - 2} + \frac {1}{3} \frac {s}{s ^ {2} + 1} \\ Y (s) = Z (s) = - \frac {1}{3} \frac {s}{s ^ {2} - 2} + \frac {1}{3} \frac {s}{s ^ {2} + 1} \end{array} \right.
$$

取拉氏逆变换得其解为

$$
\left\{ \begin{array}{l} x (t) = \mathscr {L} ^ {- 1} [ X (s) ] = \frac {2}{3} \mathrm{ch} \sqrt {2} t + \frac {1}{3} \cos t \\ y (t) = z (t) = \mathscr {L} ^ {- 1} [ Y (s) ] = - \frac {1}{3} \mathrm{ch} \sqrt {2} t + \frac {1}{3} \cos t \end{array} \right.
$$

## B 类

1. 求下列各图所示周期函数的拉氏变换.

解（1）由图易知 $f(t)$ 是周期为 $b$ 的函数，且在一个周期内的表达式为

$$
f (t) = t, \quad 0 \leqslant t <   b
$$

由公式

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \frac {1}{1 - \mathrm{e} ^ {- b s}} \int_ {0} ^ {b} t \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {1}{1 - \mathrm{e} ^ {- b s}} \left[ - \frac {1}{s} t \mathrm{e} ^ {- s t} \Big | _ {0} ^ {b} - \left(- \frac {1}{s}\right) \int_ {0} ^ {b} \mathrm{e} ^ {- s t} \mathrm{d} t \right] \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/585c4fd76aeb9a5b813f0aab1d0b4f28ac2dc7f2b2fb05a59f7f6c3f9646f0e3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/9aace1f62b541de480470e2a6ff5c8b759e3294d4b0ca65180eca80e1203fdd2.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/da74bb66666144ff5024550debd964237944a4d0a761a6d9fbd4aca4b53d1a43.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8535e6e7-3256-42b8-9ad0-f3fdd2396d34/0f13bafa45110eac72da2898e0508e0196bb417147bba9bc95ac826aa9abcda0.jpg)


$$
\begin{array}{l} = \frac {1}{1 - \mathrm{e} ^ {- b s}} \left[ - \frac {b \mathrm{e} ^ {- b s}}{s} - \frac {1}{s ^ {2}} (\mathrm{e} ^ {- b s} - 1) \right] \\ = \frac {1}{1 - \mathrm{e} ^ {- b s}} \cdot \frac {b s - b s \mathrm{e} ^ {- b s} + 1 - \mathrm{e} ^ {- b s} - b s}{s ^ {2}} \\ = \frac {1 + b s}{s ^ {2}} - \frac {b}{s (1 - e ^ {- b s})} \end{array}
$$

(2) 由图易知 $f(t)$ 为阶梯函数, 利用单位阶跃函数, 可将 $f(t)$ 表示为

$$
\begin{array}{r l} f (t) & = 2 [ u (t - \tau) + u (t - 3 \tau) + \dots ] \\ & = \sum_ {k = 0} ^ {+ \infty} 2 u [ t - (2 k + 1) \tau ] \end{array}
$$

由拉氏变换的线性性质及延迟性质得

$$
\mathscr {L} [ f (t) ] = 2 \left[ \frac {1}{s} \mathrm{e} ^ {- s \tau} + \frac {1}{s} \mathrm{e} ^ {- 3 s \tau} + \dots \right]
$$

当 $\operatorname{Re}s > 0$ 时，有 $|\mathrm{e}^{-2\pi}| < 1$ ，因此有

$$
\mathcal {L} [ f (t) ] = \frac {2}{s} \frac {\mathrm{e} ^ {- s \tau}}{1 - \mathrm{e} ^ {- 2 s \tau}} = \frac {1}{s \cdot \mathrm{sh} s \tau}
$$

(3) 由图可知 $f(t)$ 是周期 $T = 4a$ 的周期函数, 在一个周期内

$$
f (t) = \left\{ \begin{array}{c l} 1, & 0 \leqslant t <   a \\ 0, & a \leqslant t <   2 a \\ - 1, & 2 a \leqslant t <   3 a \\ 0, & 3 a \leqslant t <   4 a \end{array} \right.
$$

由公式

$$
\mathcal {L} [ f (t) ] = \frac {1}{1 - \mathrm{e} ^ {- 4 a s}} \int_ {0} ^ {4 a} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

$$
\begin{array}{l} = \frac {1}{1 - \mathrm{e} ^ {- 4 a s}} \left[ \int_ {0} ^ {a} \mathrm{e} ^ {- s t} \mathrm{d} t + \int_ {2 a} ^ {3 a} (- 1) \mathrm{e} ^ {- s t} \mathrm{d} t \right] \\ = \frac {1}{1 - \mathrm{e} ^ {- 4 a s}} \left(\frac {\mathrm{e} ^ {- s t} \Big | _ {t = 0} ^ {a}}{- s} - \frac {\mathrm{e} ^ {- s t} \Big | _ {t = 2 a} ^ {3 a}}{- s}\right) \\ = \frac {1}{1 - \mathrm{e} ^ {- 4 a s}} \cdot \frac {1 - \mathrm{e} ^ {- a s} + \mathrm{e} ^ {- 3 a s} - \mathrm{e} ^ {- 2 a s}}{s} \\ = \frac {(1 - \mathrm{e} ^ {- a s}) (1 - \mathrm{e} ^ {- 2 a s})}{s (1 - \mathrm{e} ^ {- 4 a s})} = \frac {(1 - \mathrm{e} ^ {- a s}) (1 + \mathrm{e} ^ {- a s})}{s (1 + \mathrm{e} ^ {- 2 a s}) (1 + \mathrm{e} ^ {- a s})} \\ = \frac {1}{s (1 + \mathrm{e} ^ {- a s})} \cdot \frac {1 - \mathrm{e} ^ {- 2 a s}}{1 + \mathrm{e} ^ {- 2 a s}} = \frac {1}{s (1 + \mathrm{e} ^ {- a s})} \text {thas} \end{array}
$$

(4) 由图易知, $f(t)$ 是周期为2b的周期函数,在一个周期内

$$
f (t) = \left\{ \begin{array}{l l} 1, & 0 \leqslant t <   b \\ - 1, & b \leqslant t <   2 b \end{array} \right.
$$

由公式

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \frac {1}{1 - \mathrm{e} ^ {- 2 b s}} \int_ {0} ^ {2 b} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {1}{1 - \mathrm{e} ^ {- 2 b s}} \left(\int_ {0} ^ {b} \mathrm{e} ^ {- s t} \mathrm{d} t + \int_ {b} ^ {2 b} (- 1) \mathrm{e} ^ {- s t} \mathrm{d} t\right) \\ & = \frac {1}{1 - \mathrm{e} ^ {- 2 b s}} \left(\frac {\mathrm{e} ^ {- s t} \Big | _ {t = 0} ^ {b}}{- s} - \frac {\mathrm{e} ^ {- s t} \Big | _ {t = b} ^ {2 b}}{- s}\right) \\ & = \frac {1}{1 - \mathrm{e} ^ {- 2 b s}} \cdot \frac {1 - \mathrm{e} ^ {- b s} + \mathrm{e} ^ {- 2 b s} - \mathrm{e} ^ {- b s}}{s} \\ & = \frac {1}{s} \cdot \frac {(1 - \mathrm{e} ^ {- b s}) ^ {2}}{1 - \mathrm{e} ^ {- 2 b s}} = \frac {1}{s} \text {th} \frac {b s}{2} \end{array}
$$

2. 计算下列积分.

(1) $\int_{0}^{+\infty}\frac{\mathrm{e}^{-t} - \mathrm{e}^{-2t}}{t}\mathrm{d}t;$ 

(3) $\int_{0}^{+\infty}\frac{\mathrm{e}^{-at}\cos bt - \mathrm{e}^{-mt}\cos nt}{t}\mathrm{d}t;$ 

(2) $\int_{0}^{+\infty}\frac{1 - \cos t}{t}\mathrm{e}^{-t}\mathrm{d}t;$ 

(5) $\int_{0}^{+\infty} t \mathrm{e}^{-2t} \, \mathrm{d}t$ ; 

(4) $\int_{0}^{+\infty}\mathrm{e}^{-3t}\cos 2t\mathrm{d}t;$ 

(6) $\int_{0}^{+\infty} t \mathrm{e}^{-3t} \sin 2t \, \mathrm{d}t$ ; 

(7) $\int_{0}^{+\infty}\frac{\mathrm{e}^{-\sqrt{2}t}\mathrm{sh}t\cdot\sin t}{t}\mathrm{d}t;$ 

(8) $\int_0^{+\infty}\frac{\mathrm{e}^{-t}\sin^2t}{t}\mathrm{d}t;$ 

(9) $\int_{0}^{+\infty} t^{3} \mathrm{e}^{-t} \sin t \, \mathrm{d}t$ ; 

(10) $\int_0^{+\infty}\frac{\sin^2t}{t^2}\mathrm{d}t.$ 

解 (1) 由公式 $\int_{0}^{+\infty}\frac{f(t)}{t}\mathrm{d}t = \int_{0}^{\infty}\mathcal{L}[f(t)]\mathrm{d}s$ 得

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {\mathrm{e} ^ {- t} - \mathrm{e} ^ {- 2 t}}{t} \mathrm{d} t & = \int_ {0} ^ {\infty} \mathcal {L} [ \mathrm{e} ^ {- t} - \mathrm{e} ^ {- 2 t} ] \mathrm{d} s = \int_ {0} ^ {\infty} \left(\frac {1}{s + 1} - \frac {1}{s + 2}\right) \mathrm{d} s \\ & = \ln \frac {s + 1}{s + 2} \Big | _ {0} ^ {\infty} = \ln 2 \end{array}
$$

(2) 

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {1 - \cos t}{t} \mathrm{e} ^ {- t} \mathrm{d} t & = \int_ {0} ^ {\infty} \mathcal {L} [ \mathrm{e} ^ {- t} (1 - \cos t) ] \mathrm{d} s \\ & = \int_ {0} ^ {\infty} \left[ \frac {1}{s + 1} - \frac {s + 1}{(s + 1) ^ {2} + 1} \right] \mathrm{d} s \\ & = \ln \frac {s + 1}{\sqrt {(s + 1) ^ {2} + 1}} \Big | _ {0} ^ {\infty} = \frac {1}{2} \ln 2 \end{array}
$$

(3) 

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {\mathrm{e} ^ {- a t} \cos b t - \mathrm{e} ^ {- m t} \cos n t}{t} \mathrm{d} t & = \int_ {0} ^ {\infty} \mathcal {L} [ \mathrm{e} ^ {- a t} \cos b t - \mathrm{e} ^ {- m t} \cos n t ] \mathrm{d} s \\ & = \int_ {0} ^ {\infty} \left[ \frac {s + a}{(s + a) ^ {2} + b ^ {2}} - \frac {s + m}{(s + m) ^ {2} + n ^ {2}} \right] \mathrm{d} s \\ & = \left. \frac {1}{2} \ln \frac {(s + a) ^ {2} + b ^ {2}}{(s + m) ^ {2} + n ^ {2}} \right| _ {s = 0} ^ {\infty} \\ & = \frac {1}{2} \ln \frac {m ^ {2} + n ^ {2}}{a ^ {2} + b ^ {2}} \end{array}
$$

(4) 已知

$$
\mathcal {L} [ \cos 2 t ] = \int_ {0} ^ {+ \infty} \cos 2 t \cdot e ^ {- s t} d t = \frac {s}{s ^ {2} + 4}
$$

因此

$$
\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- 3 t} \cos 2 t \mathrm{d} t = \left. \frac {s}{s ^ {2} + 4} \right| _ {s = 3} = \frac {3}{1 3}
$$

(5) 

$$
\int_ {0} ^ {+ \infty} t \mathrm{e} ^ {- 2 t} \mathrm{d} t = \mathscr {L} [ t ] \Big | _ {s = 2} = \frac {1}{s ^ {2}} \Big | _ {s = 2} = \frac {1}{4}
$$

(6) 已知 $\mathcal{L}[\sin 2t] = \frac{2}{s^2 + 4}$ 再由微分性质

$$
\mathscr {L} [ t \sin 2 t ] = - \left(\frac {2}{s ^ {2} + 4}\right) ^ {\prime} = \frac {4 s}{(s ^ {2} + 4) ^ {2}}
$$

得

$$
\int_ {0} ^ {+ \infty} t \mathrm{e} ^ {- 3 t} \sin 2 t \mathrm{d} t = \left. \frac {4 s}{(s ^ {2} + 4) ^ {2}} \right| _ {s = 3} = \frac {1 2}{1 6 9}
$$

(7) 

$$
\int_ {0} ^ {+ \infty} \frac {\mathrm{e} ^ {- \sqrt {2} t} \mathrm{sh} t \cdot \sin t}{t} \mathrm{d} t = \int_ {0} ^ {\infty} \mathscr {L} \left[ \mathrm{e} ^ {- \sqrt {2} t} \frac {\mathrm{e} ^ {t} - \mathrm{e} ^ {- t}}{2} \sin t \right] \mathrm{d} s
$$

$$
\begin{array}{l} = \frac {1}{2} \int_ {0} ^ {\infty} \mathcal {L} \left[ e ^ {- (\sqrt {2} - 1) t} \sin t - e ^ {- (\sqrt {2} + 1) t} \sin t \right] d s \\ = \frac {1}{2} \int_ {0} ^ {\infty} \left[ \frac {1}{(s + \sqrt {2} - 1) ^ {2} + 1} - \frac {1}{(s + \sqrt {2} + 1) ^ {2} + 1} \right] d s \\ = \frac {1}{2} [ \arctan (s + \sqrt {2} - 1) \Big | _ {0} ^ {\infty} - \arctan (s + \sqrt {2} + 1) \Big | _ {0} ^ {\infty} ] \\ = \frac {1}{2} [ \arctan (\sqrt {2} + 1) - \arctan (\sqrt {2} - 1) ] \\ = \frac {1}{2} \arctan 1 = \frac {\pi}{8} \end{array}
$$

(8) 

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {\mathrm{e} ^ {- t} \sin^ {2} t}{t} \mathrm{d} t & = \int_ {0} ^ {\infty} \mathscr {L} [ \mathrm{e} ^ {- t} \sin^ {2} t ] \mathrm{d} s = \frac {1}{2} \int_ {0} ^ {\infty} \mathscr {L} [ \mathrm{e} ^ {- t} (1 - \cos 2 t) ] \mathrm{d} s \\ & = \frac {1}{2} \int_ {0} ^ {\infty} \left[ \frac {1}{s + 1} - \frac {s + 1}{(s + 1) ^ {2} + 4} \right] \mathrm{d} s = \frac {1}{2} \ln \frac {s + 1}{\sqrt {(s + 1) ^ {2} + 4}} \Bigg | _ {0} ^ {\infty} \\ & = \frac {1}{4} \ln 5 \end{array}
$$

(9) 已知 $\mathcal{L}[\sin t]=\frac{1}{s^{2}+1}$ ，利用微分性质

$$
\mathcal {L} \left[ t ^ {3} \sin t \right] = - \left(\frac {1}{s ^ {2} + 1}\right) ^ {\prime \prime \prime} = \frac {2 4 s ^ {3} - 2 4 s}{(s ^ {2} + 4) ^ {4}}
$$

$$
\int_ {0} ^ {+ \infty} t ^ {3} \mathrm{e} ^ {- t} \sin t \mathrm{d} t = \mathscr {L} [ t ^ {3} \sin t ] \Big | _ {s = 1} = \frac {2 4 s ^ {3} - 2 4 s}{(s ^ {2} + 4) ^ {4}} \Big | _ {s = 1} = 0
$$

(10) 

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {\sin^ {2} t}{t ^ {2}} \mathrm{d} t & = - \int_ {0} ^ {+ \infty} \sin^ {2} t \left(\frac {1}{t}\right) ^ {\prime} \mathrm{d} t \\ & = - \left. \frac {\sin^ {2} t}{t} \right| _ {0} ^ {+ \infty} + \int_ {0} ^ {+ \infty} \frac {\sin 2 t}{t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \frac {\sin 2 t}{t} \mathrm{d} t \\ & = \int_ {0} ^ {\infty} \mathcal {L} [ \sin 2 t ] \mathrm{d} s = \int_ {0} ^ {\infty} \frac {2}{s ^ {2} + 4} \mathrm{d} s \\ & = \arctan \frac {s}{2} \Big | _ {0} ^ {\infty} = \frac {\pi}{2} \end{array}
$$

3. (1) 已知 $\mathcal{L}[f(t)] = \frac{s^2 + 1}{(s + 1)^2}\mathrm{e}^{-s}$ , 试求 $f(t)$ 的初值 $f(0^{+})$ 和终值 $f(\infty)$ .

(2) 已知 $\mathcal{L}[f(t)] = \frac{s^2 + 4s + 1}{(s^2 + 4)(s + 1)}$ ，试求 $f(t)$ 的初值 $f(0^+)$ ，并问能否用终值定理求出终值 $f(\infty)$ ?

解（1）由初值定理，

$$
f (0 ^ {+}) = \lim _ {s \rightarrow \infty} s \mathscr {L} [ f (t) ] = \lim _ {s \rightarrow \infty} \frac {s ^ {2} + 1}{(s + 1) ^ {2}} \frac {s}{\mathrm{e} ^ {s}} = 0
$$

由终值定理，

$$
f (\infty) = \lim _ {s \rightarrow 0} s \mathscr {L} [ f (t) ] = \lim _ {s \rightarrow 0} \frac {s ^ {2} + 1}{(s + 1) ^ {2}} \frac {s}{\mathrm{e} ^ {s}} = 0
$$

$$
\begin{array}{r l}f (0 ^ {+})&= \lim _ {s \rightarrow \infty} s \mathscr {L} [ f (t) ] = \lim _ {s \rightarrow \infty} \frac {s (s ^ {2} + 4 s + 1)}{(s ^ {2} + 4) (s + 1)}\\&= \lim _ {s \rightarrow \infty} \frac {1 + \frac {4}{s} + \frac {1}{s ^ {2}}}{\left(1 + \frac {4}{s ^ {2}}\right)\left(1 + \frac {1}{s}\right)} = 1\end{array}
$$

又因为 $s\mathcal{L}[f(t)] = \frac{s(s^2 + 4s + 1)}{(s^2 + 4)(s + 1)}$ 有奇点 $\pm 2\mathrm{i}$ 在虚轴上，所以不能应用终值定理判断 $f(+\infty)$ .

4. 分别求下列函数的逆变换之初值与终值.
(1) $\frac{s+6}{(s+2)(s+5)}$ ; (2) $\frac{10(s+2)}{s(s+5)}$ ;
(3) $\frac{1}{(s+3)^{2}};$ (4) $\frac{1}{s}+\frac{1}{s+1}.$ 

解 (1) $f(0^{+}) = \lim_{s\to \infty}\frac{s(s + 6)}{(s + 2)(s + 5)} = \lim_{s\to \infty}\frac{\left(1 + \frac{6}{s}\right)}{\left(1 + \frac{2}{s}\right)\left(1 + \frac{5}{s}\right)} = 1$ 

$$
f (\infty) = \lim _ {s \rightarrow 0} s \frac {s + 6}{(s + 2) (s + 5)} = 0
$$

(2) 

$$
f (0 ^ {+}) = \lim _ {s \rightarrow \infty} s \frac {1 0 (s + 2)}{s (s + 5)} = 1
$$

$$
f (\infty) = \lim _ {s \rightarrow 0} s \frac {1 0 (s + 2)}{s (s + 5)} = 4
$$

(3) 

$$
f (0 ^ {+}) = \lim _ {s \rightarrow \infty} \frac {s}{(s + 3) ^ {2}} = 0
$$

$$
f (\infty) = \lim _ {s \rightarrow 0} \frac {s}{(s + 3) ^ {2}} = 0
$$

(4) 

$$
f (0 ^ {+}) = \lim _ {s \rightarrow \infty} s \left(\frac {1}{s} + \frac {1}{s + 1}\right) = \lim _ {s \rightarrow \infty} \left(1 + \frac {s}{s + 1}\right) = 2
$$

$$
f (\infty) = \lim _ {s \rightarrow 0} s \left(\frac {1}{s} + \frac {1}{s + 1}\right) = \lim _ {s \rightarrow 0} \left(1 + \frac {s}{s + 1}\right) = 1
$$

5. 求下列卷积.

(1) $1 \times 1$ ; 

(2) $t * t$ ; 

(3) $t^m * t^n (m, n$ 为正整数);

(4) $t*\mathrm{e}^t$ 

(5) $\sin t * \cos t$ ; 

(6) $\sin kt * \sin kt$ ; 

(7) $t*\mathrm{sh}t$ 

(8) shat * shat; 

(9) $u(t - a)*f(t)$ ; 

(10) $\delta(t - a) * f(t)$ . 

解 卷积定义：

$$
f _ {1} (t) * f _ {2} (t) = \int_ {0} ^ {t} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau\tag{1}
$$

$$
1 * 1 = \int_ {0} ^ {t} 1 \cdot 1 \mathrm{d} \tau = t\tag{2}
$$

$$
\begin{array}{r l} t * t & = \int_ {0} ^ {t} \tau (t - \tau) \mathrm{d} \tau = t \int_ {0} ^ {t} \tau \mathrm{d} \tau - \int_ {0} ^ {t} \tau^ {2} \mathrm{d} \tau \\ & = \frac {1}{2} t ^ {3} - \frac {1}{3} t ^ {3} = \frac {1}{6} t ^ {3} \end{array}
$$

$$
\begin{array}{r l} (3) t ^ {m} * t ^ {n} & = \int_ {0} ^ {t} \tau^ {m} (t - \tau) ^ {n} \mathrm{d} \tau = \int_ {0} ^ {t} \tau^ {m} \left(\sum_ {k = 0} ^ {n} (- 1) ^ {k} C _ {n} ^ {k} t ^ {n - k} \tau^ {k}\right) \mathrm{d} \tau \\ & = \sum_ {k = 0} ^ {n} (- 1) ^ {k} C _ {n} ^ {k} t ^ {n - k} \int_ {0} ^ {t} \tau^ {m + k} \mathrm{d} \tau = \sum_ {k = 0} ^ {n} (- 1) ^ {k} C _ {n} ^ {k} \frac {1}{m + k + 1} t ^ {m + n + 1} \\ & = t ^ {m + n + 1} \sum_ {k = 0} ^ {n} \frac {(- 1) ^ {k}}{m + 1 + k} C _ {n} ^ {k} = \frac {n !}{(m + 1) (m + 2) \cdots (m + 1 + n)} t ^ {m + n + 1} \\ & = \frac {m ! n !}{(m + n + 1) !} t ^ {m + n + 1} \end{array}\tag{4}
$$

$$
\begin{array}{r l} t * \mathrm{e} ^ {t} & = \int_ {0} ^ {t} \tau \mathrm{e} ^ {t - \tau} \mathrm{d} \tau = \mathrm{e} ^ {t} \int_ {0} ^ {t} \tau \mathrm{e} ^ {- \tau} \mathrm{d} \tau \\ & = \mathrm{e} ^ {t} \left[ - \tau \mathrm{e} ^ {- \tau} \Big | _ {0} ^ {t} + \int_ {0} ^ {t} \mathrm{e} ^ {- \tau} \mathrm{d} \tau \right] = \mathrm{e} ^ {t} - t - 1 \end{array}\tag{5}
$$

$$
\begin{array}{r l} \sin t * \cos t & = \int_ {0} ^ {t} \sin \tau \cos (t - \tau) \mathrm{d} \tau = \frac {1}{2} \int_ {0} ^ {t} \sin t \mathrm{d} \tau + \frac {1}{2} \int_ {0} ^ {t} \sin (2 \tau - t) \mathrm{d} \tau \\ & = \frac {1}{2} t \sin t - \frac {1}{4} \cos (2 \tau - t) \Big | _ {\tau = 0} ^ {t} = \frac {1}{2} t \sin t \end{array}\tag{6}
$$

$$
\begin{array}{r l} \sin k t * \sin k t & = \int_ {0} ^ {t} \sin k \tau \cdot \sin k (t - \tau) \mathrm{d} \tau \\ & = \frac {1}{2} \int_ {0} ^ {t} \cos (2 k \tau - k t) \mathrm{d} \tau - \frac {1}{2} \int_ {0} ^ {t} \cos k t \mathrm{d} \tau \\ & = \frac {1}{2 k} \sin k t - \frac {1}{2} t \cos k t \end{array}
$$

(7) 

$$
\begin{array}{r l} t * \mathrm{sh} t & = \int_ {0} ^ {t} \tau \mathrm{sh} (t - \tau) \mathrm{d} \tau = \int_ {0} ^ {t} \tau \frac {\mathrm{e} ^ {t - \tau} - \mathrm{e} ^ {- (t - \tau)}}{2} \mathrm{d} \tau \\ & = \frac {\mathrm{e} ^ {t}}{2} \int_ {0} ^ {t} \tau \mathrm{e} ^ {- \tau} \mathrm{d} \tau - \frac {\mathrm{e} ^ {- t}}{2} \int_ {0} ^ {t} \tau \mathrm{e} ^ {\dot {\tau}} \mathrm{d} \tau \\ & = \frac {\mathrm{e} ^ {t}}{2} [ - \mathrm{e} ^ {- \tau} (\tau + 1) | _ {0} ^ {t} ] - \frac {\mathrm{e} ^ {- t}}{2} [ \mathrm{e} ^ {\tau} (\tau - 1) | _ {0} ^ {t} ] \\ & = \mathrm{sh} t - t \end{array}
$$

(8) 

$$
\begin{array}{r l} \mathrm{shat} * \mathrm{shat} & = \int_ {0} ^ {t} \mathrm{sha} \tau \mathrm{sha} (t - \tau) \mathrm{d} \tau \\ & = \int_ {0} ^ {t} \frac {\mathrm{e} ^ {a \tau} - \mathrm{e} ^ {- a \tau}}{2} \cdot \frac {\mathrm{e} ^ {a (t - \tau)} - \mathrm{e} ^ {- a (t - \tau)}}{2} \mathrm{d} \tau \\ & = \frac {1}{4} \left[ \mathrm{e} ^ {a t} \int_ {0} ^ {t} \mathrm{d} \tau - \mathrm{e} ^ {- a t} \int_ {0} ^ {t} \mathrm{e} ^ {2 a \tau} \mathrm{d} \tau - \mathrm{e} ^ {a t} \int_ {0} ^ {t} \mathrm{e} ^ {- 2 a \tau} \mathrm{d} \tau + \mathrm{e} ^ {- a t} \int_ {0} ^ {t} \mathrm{d} \tau \right] \\ & = \frac {1}{2} t \mathrm{chat} - \frac {1}{2 a} \mathrm{shat} \end{array}
$$

(9) 

$$
u (t - a) * f (t) = \int_ {0} ^ {t} u (\tau - a) f (t - \tau) \mathrm{d} \tau
$$

当 $t < a$ 时，

$$
u (\tau - a) = 0
$$

此时， $u(t - a)*f(t) = 0.$ 

当 $0 \leqslant a \leqslant t$ 时

$$
\begin{array}{r l} u (t - a) * f (t) & = \int_ {0} ^ {a} u (\tau - a) f (t - \tau) \mathrm{d} \tau + \int_ {a} ^ {t} u (\tau - a) f (t - \tau) \mathrm{d} \tau \\ & = \int_ {a} ^ {t} f (t - \tau) \mathrm{d} \tau \end{array}
$$

因此，

(10) 

$$
\begin{array}{r l} u (t - a) * f (t) & = \left\{ \begin{array}{l l} 0, & t <   a \\ \int_ {a} ^ {t} f (t - \tau) \mathrm{d} \tau , & 0 \leqslant a \leqslant t \end{array} \right. \\ \delta (t - a) * f (t) & = \int_ {0} ^ {t} \delta (\tau - a) f (t - \tau) \mathrm{d} \tau \end{array}
$$

当 $t < a$ 时， $\delta(\tau - a) = 0$ ，此时

$$
\delta (t - a) * f (t) = 0
$$

当 $0 \leqslant a \leqslant t$ 时，

$$
\begin{array}{r l} \delta (t - a) * f (t) & = \int_ {0} ^ {a ^ {-}} \delta (\tau - a) f (t - \tau) \mathrm{d} \tau + \int_ {a ^ {-}} ^ {a ^ {+}} \delta (\tau - a) f (t - \tau) \mathrm{d} \tau \\ & + \int_ {a ^ {+}} ^ {t} \delta (\tau - a) f (t - \tau) \mathrm{d} \tau \\ & = 0 + \int_ {a ^ {-}} ^ {a ^ {+}} \delta (\tau - a) f (t - \tau) \mathrm{d} \tau + 0 \\ & = \int_ {- \infty} ^ {+ \infty} \delta (\tau - a) f (t - \tau) \mathrm{d} \tau \\ & = f (t - \tau) | _ {\tau = a} = f (t - a) \end{array}
$$

因此

$$
\delta (t - a) * f (t) = \left\{ \begin{array}{l l} 0, & t <   a \\ f (t - a), & 0 \leqslant a \leqslant t \end{array} \right.
$$

6. 利用卷积定理证明

$$
\mathcal {L} ^ {- 1} \left[ \frac {s}{(s ^ {2} + a ^ {2}) ^ {2}} \right] = \frac {t}{2 a} \sin a t
$$

证 设 $F_{1}(s) = \frac{s}{s^{2} + a^{2}}, F_{2}(s) = \frac{1}{a}\frac{a}{s^{2} + a^{2}}$ ，于是

$$
\begin{array}{l} f _ {1} (t) = \mathcal {L} ^ {- 1} [ F _ {1} (s) ] = \cos a t \\ f _ {2} (t) = \mathcal {L} ^ {- 1} [ F _ {2} (s) ] = \frac {\sin a t}{a} \end{array}
$$

$$
\begin{array}{r l} {\text {左边}} & {= \mathcal {L} ^ {- 1} \Big [ \frac {s}{(s ^ {2} + a ^ {2}) ^ {2}} \Big ] = \mathcal {L} ^ {- 1} \big [ F _ {1} (s) \cdot F _ {2} (s) \big ]} \\ & {= f _ {1} (t) * f _ {2} (t) = \frac {1}{a} \int_ {0} ^ {t} \cos a \tau \sin [ a (t - \tau) ] \mathrm{d} \tau} \\ & {= \frac {1}{2 a} \int_ {0} ^ {t} \big [ \sin a t - \sin (2 a \tau - a t) \big ] \mathrm{d} \tau} \\ & {= \frac {1}{2 a} \Big [ t \sin a t - \frac {1}{2 a} \cos (2 a \tau - a t) \Big | _ {\tau = 0} ^ {t} \Big ]} \\ & {= \frac {1}{2 a} t \sin a t = \text {右边}} \end{array}
$$

7. 利用卷积定理证明

$$
\mathscr {L} ^ {- 1} \left[ \frac {1}{\sqrt {s} (s - 1)} \right] = \frac {2}{\sqrt {\pi}} \mathrm{e} ^ {t} \int_ {0} ^ {\sqrt {t}} \mathrm{e} ^ {- \tau^ {2}} \mathrm{d} \tau
$$

并求 $\mathcal{L}^{-1}\left[\frac{1}{s\sqrt{s + 1}}\right]$ 

证 设 $F_{1}(s) = \frac{1}{\sqrt{s}}, F_{2}(s) = \frac{1}{s - 1}$ , 于是

$$
\begin{array}{r l} & {f _ {1} (t) = \mathcal {L} ^ {- 1} [ F _ {1} (s) ] = \mathcal {L} ^ {- 1} \Big [ \frac {1}{s ^ {\frac {1}{2}}} \Big ] = \frac {1}{\Gamma \Big (\frac {1}{2} \Big)} \cdot \frac {1}{\sqrt {t}} = \frac {1}{\sqrt {\pi}} \cdot \frac {1}{\sqrt {t}}} \\ & {f _ {2} (t) = \mathcal {L} ^ {- 1} [ F _ {2} (s) ] = \mathcal {L} ^ {- 1} \Big [ \frac {1}{s - 1} \Big ] = \mathrm{e} ^ {t}} \\ & {\text {左边} = \mathcal {L} ^ {- 1} \Big [ \frac {1}{\sqrt {s} (s - 1)} \Big ] = \mathcal {L} ^ {- 1} [ F _ {1} (s) \cdot F _ {2} (s) ]} \\ & {\qquad = f _ {1} (t) * f _ {2} (t) = \int_ {0} ^ {t} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau} \\ & {\qquad = \int_ {0} ^ {t} \frac {1}{\sqrt {\pi}} \cdot \frac {1}{\sqrt {\tau}} \mathrm{e} ^ {t - \tau} \mathrm{d} \tau = \frac {1}{\sqrt {\pi}} \mathrm{e} ^ {t} \int_ {0} ^ {t} \frac {1}{\sqrt {\tau}} \mathrm{e} ^ {- \tau} \mathrm{d} \tau} \end{array}
$$

$$
\frac {\tau = x ^ {2}}{\sqrt {\pi}} \frac {2}{\sqrt {\pi}} \mathrm{e} ^ {t} \int_ {0} ^ {\sqrt {t}} \mathrm{e} ^ {- x ^ {2}} \mathrm{d} x = \text {右边}
$$

设 $F(s) = \frac{1}{\sqrt{s}(s - 1)}$ ，前面已证 $\mathcal{L}^{-1}[F(s)] = \frac{2}{\sqrt{\pi}}\mathrm{e}^t\int_0^{\sqrt{t}}\mathrm{e}^{-\tau^2}\mathrm{d}\tau$ ，但 $\mathcal{L}^{-1}\left[\frac{1}{s\sqrt{s + 1}}\right] = \mathcal{L}^{-1}[F(s + 1)] = \mathrm{e}^{-t}\mathcal{L}^{-1}[F(s)] = \frac{2}{\sqrt{\pi}}\int_0^{\sqrt{t}}\mathrm{e}^{-\tau^2}\mathrm{d}\tau$ 

8. 试求下列函数的拉氏逆变换.
(1) $F(s)=\frac{1}{(s^{2}+a^{2})^{2}}$ ; (2) $F(s)=\frac{s}{(s^{2}+a^{2})^{2}}$ ;
(3) $F(s)=\frac{s^{2}}{(s^{2}+a^{2})^{2}}$ ; (4) $F(s)=\frac{1}{(s^{2}+a^{2})^{3}}$ .

解 (1) 设 $F_{1}(s) = \frac{a}{s^{2} + a^{2}}$ ，于是 $f_{1}(t) = \mathcal{L}^{-1}[F_{1}(s)] = \sin at$ ，则

$$
F (s) = \frac {1}{a ^ {2}} F _ {1} (s) \cdot F _ {1} (s)
$$

由卷积定理

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {1}{a ^ {2}} F _ {1} (s) \cdot F _ {1} (s) \right] \\ & = \frac {1}{a ^ {2}} f _ {1} (t) * f _ {1} (t) = \frac {1}{a ^ {2}} \int_ {0} ^ {t} \sin a \tau \cdot \sin a (t - \tau) d \tau \\ & = \frac {1}{2 a ^ {2}} \int_ {0} ^ {t} \cos (2 a \tau - a t) d \tau - \frac {1}{2 a ^ {2}} \int_ {0} ^ {t} \cos a t d \tau \\ & = \frac {1}{2 a ^ {3}} (\sin a t - a t \cos a t) \end{array}
$$

(2) 设 $F_{1}(s)=\frac{s}{s^{2}+a^{2}}$ $F_{2}(s)=\frac{a}{s^{2}+a^{2}}$ ，于是 $f_{1}(t)=\mathcal{L}^{-1}[F_{1}(s)]=\mathcal{L}^{-1}\left[\frac{s}{s^{2}+a^{2}}\right]=\cos at$ $f_{2}(t)=\mathcal{L}^{-1}[F_{2}(s)]=\mathcal{L}^{-1}\left[\frac{a}{s^{2}+a^{2}}\right]=\sin at$ $f(t)=\mathcal{L}^{-1}[F(s)]=\frac{1}{a}\mathcal{L}^{-1}[F_{1}(s)\cdot F_{2}(s)]$ $=\frac{1}{a}\cos at*\sin at=\frac{1}{a}\int_{0}^{t}\sin a\tau\cos[a(t-\tau)]d\tau$ $=\frac{1}{2a}\left(\int_{0}^{t}\sin at\mathrm{d}\tau+\int_{0}^{t}\sin a(2\tau-t)\mathrm{d}\tau\right)$ $=\frac{1}{2a}t\sin at$ 

(3) 设 $F_{1}(s) = \frac{s}{s^{2} + a^{2}}$ ，于是 $f_{1}(t) = \mathcal{L}^{-1}[F_{1}(s)] = \cos at$ 

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} [ F (s) ] = \mathcal {L} ^ {- 1} [ F _ {1} (s) \cdot F _ {2} (s) ] \\ & = \cos a t * \cos a t = \int_ {0} ^ {t} \cos a \tau \cos a (t - \tau) \mathrm{d} \tau \\ & = \frac {1}{2} \int_ {0} ^ {t} [ \cos a t + \cos a (2 \tau - t) ] \mathrm{d} \tau \\ & = \frac {1}{2 a} (\sin a t + a t \cos a t) \end{array}
$$

(4) 设 $F_{1}(s) = \frac{1}{(s^{2} + a^{2})^{2}}$ . 由(1)知

$$
\begin{array}{r l} & f _ {1} (t) = \mathcal {L} ^ {- 1} [ F _ {1} (s) ] = \frac {1}{2 a ^ {3}} (\sin a t - a t \cos a t) \\ & F _ {2} (s) = \frac {a}{s ^ {2} + a ^ {2}}, \quad f _ {2} (t) = \mathcal {L} ^ {- 1} [ F _ {2} (s) ] = \sin a t \\ & F (s) = \frac {1}{a} F _ {1} (s) \cdot F _ {2} (s) \\ f (t) = \mathcal {L} ^ {- 1} [ F (s) ] = \frac {1}{a} \mathcal {L} ^ {- 1} [ F _ {1} (s) \cdot F _ {2} (s) ] = \frac {1}{a} f _ {1} (t) * f _ {2} (t) \\ & = \frac {1}{2 a ^ {4}} (\sin a t - a t \cos a t) * \sin a t \\ & = \frac {1}{2 a ^ {4}} (\sin a t * \sin a t - a t \cos a t * \sin a t) \\ & = \frac {1}{2 a ^ {4}} \left(\frac {1}{2 a} \sin a t - \frac {1}{2} t \cos a t - a \int_ {0} ^ {t} \tau \cos a \tau \sin a (t - \tau) d \tau\right) \\ & = \frac {1}{2 a ^ {4}} \left(\frac {1}{2 a} \sin a t - \frac {1}{2} t \cos a t - \frac {a}{2} \int_ {0} ^ {t} \tau \sin a t d \tau + \frac {a}{2} \int_ {0} ^ {t} \tau \sin a (2 \tau - t) d \tau\right) \\ & = \frac {1}{4 a ^ {5}} (\sin a t - a t \cos a t - \frac {a ^ {2}}{2} t ^ {2} \sin a t + a ^ {2} \int_ {0} ^ {t} \tau \sin a (2 \tau - t) d \tau) \\ & = \frac {1}{4 a ^ {5}} \left(\sin a t - a t \cos a t - \frac {a ^ {2} t ^ {2}}{2} \sin a t + a ^ {2} \left(\frac {\tau \cos a (2 \tau - t)}{- a}\right) \Big | _ {\tau = 0} ^ {t} + \frac {1}{2 a} \int_ {0} ^ {t} \cos a (2 \tau - t) d \tau\right) \\ & = \frac {1}{4 a ^ {5}} \left(\sin a t - a t \cos a t - \frac {a ^ {2} t ^ {2}}{2} \sin a t - \frac {a t}{2} \cos a t + \frac {1}{2} \sin a t\right) \\ & = \frac {(3 - a ^ {2} t ^ {2}) \sin a t - 3 a t}{8 a ^ {3}}. \end{array}
$$

9. 试求下列积分方程的解.

(1) $y(t) = at + \int_{0}^{t} y(\tau) \sin(t - \tau) \, \mathrm{d}\tau;$ 

(2) $y(t) = a \sin bt + c \int_{0}^{t} y(\tau) \sin b (t - \tau) \, \mathrm{d}\tau$ , 其中 $b > c > 0$ .

解 将积分方程两边取拉氏变换并利用卷积定理, 设 $Y(s)=\mathcal{L}[y(t)]$ .

(1) 

$$
\begin{array}{r l} Y (s) & = \mathcal {L} [ a t ] + \mathcal {L} \left[ \int_ {0} ^ {t} y (\tau) \sin (t - \tau) d \tau \right] \\ & = \frac {a}{t ^ {2}} + Y (s) \cdot \frac {1}{s ^ {2} + 1} \end{array}
$$

整理后得

$$
Y (s) = a \left(\frac {1}{s ^ {2}} + \frac {1}{s ^ {4}}\right)
$$

再取拉氏逆变换得到原方程的解

$$
y (t) = a \left(t + \frac {1}{6} t ^ {3}\right)
$$

(2) 

$$
\begin{array}{r l} Y (s) & = \mathcal {L} [ a \sin b t ] + \mathcal {L} \left[ c \int_ {0} ^ {t} y (\tau) \sin b (t - \tau) \mathrm{d} \tau \right] \\ & = \frac {a b}{s ^ {2} + b ^ {2}} + c Y (s) \frac {b}{s ^ {2} + b ^ {2}} \end{array}
$$

整理后，得

$$
Y (s) = \frac {a b}{s ^ {2} + b ^ {2} - b c} = \frac {a b}{\sqrt {b ^ {2} - b c}} \frac {\sqrt {b ^ {2} - b c}}{s ^ {2} + b ^ {2} - b c}
$$

再取拉氏逆变换得

$$
y (t) = \frac {a b}{\sqrt {b ^ {2} - b c}} \sin \sqrt {b ^ {2} - b c}
$$

10. 设在原点处质量为 $m$ 的一质点在 $t = 0$ 时，在 $x$ 方向上受到冲击力 $k\delta(t)$ 的作用，其中 $k$ 为常数，假定质点的初速度为零，求其运动规律.

解 设 $t$ 时刻质点位于 $x$ 轴正方向上点 $x(t)$ 处，由题意质点运动的(瞬时)速度为 $x'(t)$ ，加速度为 $x''(t)$ ，且 $x(0) = x'(0) = 0$ 。所以质点的运动规律满足微分方程

$$
m x ^ {\prime \prime} (t) = k \delta (t), \quad x (0) = x ^ {\prime} (0) = 0
$$

为解上面的微分方程，将方程两边取拉氏变换并代入初始条件，得

$$
m s ^ {2} X (s) = k,
$$

即

$$
X (s) = \frac {k}{m} \cdot \frac {1}{s ^ {2}}
$$

再取拉氏逆变换得质点的运动规律为

$$
x (t) = \mathscr {L} ^ {- 1} [ X (s) ] = \frac {k}{m} \mathscr {L} ^ {- 1} \left[ \frac {1}{s ^ {2}} \right] = \frac {k}{m} t
$$

$$
= \int_ {- \infty} ^ {0} \mathrm{e} ^ {- (s - 2) t} \mathrm{d} t + \int_ {0} ^ {+ \infty} \cos 4 t \mathrm{e} ^ {- s t} \mathrm{d} t
$$

由于右端第一项积分在 $\operatorname{Re}s < 2$ 时收敛, 第二项积分在 $\operatorname{Re}s > 0$ 时收敛. 所以收敛域为 $0 < \operatorname{Re}s < 2$ 于是

$$
\begin{array}{r l} \mathcal {L} _ {b} [ f (t) ] & = F _ {b} (s) = \int_ {- \infty} ^ {0} \mathrm{e} ^ {- (s - 2) t} \mathrm{d} t + \int_ {0} ^ {+ \infty} \cos 4 t \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {\mathrm{e} ^ {- (s - 2) t}}{- (s - 2)} \Big | _ {- \infty} ^ {0} - \frac {\mathrm{e} ^ {- s t}}{s ^ {2} + 1 6} (s \cos 4 t - 4 \sin 4 t) \Big | _ {0} ^ {+ \infty} \\ & = - \frac {1}{s - 2} - \frac {s}{s ^ {2} + 1 6} = \frac {- 2 s - 1 6}{(s - 2) (s ^ {2} + 1 6)} \end{array}
$$

13. 求下列双边拉氏变换式的逆变换.

(1) $F(s) = \frac{-2}{s^2 - 12s + 35}, \quad 5 < \text{Re } s < 7;$ 

(2) $F(s) = \frac{2s - 8}{s^2 - 8s + 15}, \quad 3 < \text{Re } s < 5.$ 

解（1）当收敛域为 $5 < \mathrm{Re}s < 7$ 时 $s = 5$ 在收敛域左侧， $s = 7$ 在收敛域右侧.因此

$$
F _ {1} (- s) = - \frac {1}{s - 7}
$$

$$
F _ {2} (s) = \frac {1}{s - 5}.
$$

于是

$$
f _ {1} (- t) = \mathscr {L} ^ {- 1} [ F _ {1} (s) ] = \mathscr {L} ^ {- 1} \left[ \frac {1}{s + 7} \right] = e ^ {- 7 t}
$$

$$
f _ {2} (t) = \mathscr {L} ^ {- 1} [ F _ {2} (s) ] = \mathscr {L} ^ {- 1} \left[ \frac {1}{s - 5} \right] = e ^ {5 t}
$$

$$
f (t) = f _ {1} (t) u (- t) + f _ {2} (t) u (t) = \mathrm{e} ^ {7 t} u (- t) + \mathrm{e} ^ {5 t} u (t)
$$

(2) 

$$
F _ {1} (- s) = \frac {1}{s - 5}
$$

$$
F _ {2} (s) = \frac {1}{s - 3}
$$

于是

$$
f _ {1} (- t) = \mathcal {L} ^ {- 1} [ F _ {1} (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {1}{- s - 5} \right] = - e ^ {- 5 t}
$$

$$
f _ {2} (t) = \mathcal {L} ^ {- 1} [ F _ {2} (s) ] = \mathcal {L} ^ {- 1} \left[ \frac {1}{s - 3} \right] = \mathrm{e} ^ {3 t}
$$

$$
f (t) = - \mathrm{e} ^ {5 t} u (- t) + \mathrm{e} ^ {3 t} u (t)
$$

[General Information] 

书名=2004.03复变函数与积分变换学习指导

作者=盖云英

页数 $= 328$ 

SS号=11235590

出版日期=2004.03

前言
目录
目录
第一章复数与复变函数
一、内容提要
二、典型例题剖析
三、测试题
四、测试题解答
五、教科书习题一解答
第二章解析函数
一、内容提要
二、典型例题剖析
三、测试题
四、测试题解答
五、教科书习题二解答
第三章复变函数的积分
一、内容提要
二、典型例题剖析
三、测试题
四、测试题解答
五、教科书习题三解答
第四章级数
一、内容提要
二、典型例题剖析
三、测试题
四、测试题解答
五、教科书习题四解答
第五章留数
一、内容提要
二、典型例题剖析
三、测试题
四、测试题解答
五、教科书习题五解答
第六章保形映射
一、内容提要
二、典型例题剖析
三、测试题
四、测试题解答

五、教科书习题六解答  
第七章傅里叶变换  
一、内容提要  
二、典型例题剖析  
三、测试题  
四、测试题解答  
五、教科书习题七解答  
第八章拉普拉斯变换  
一、内容提要  
二、典型例题剖析  
三、测试题  
四、测试题解答  
五、教科书习题八解答

