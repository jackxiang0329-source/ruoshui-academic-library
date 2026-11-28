## 工科积分变换及其应用

熊辉 编著

中国人民大学出版社

## 世纪数学基础课系列教材

## Math Fundamentals

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/ffac1ea760a5859f821ee3fdf49a110382665cf0a4c5f0ada26856e4673e247f.jpg)


- 《大学文科数学》（第二版）

- 《微积分》

- 《线性代数》

- 《概率论与数理统计》

《工科积分变换及其应用》

- 《数学建模》

策划编辑 潘旭燕  
责任编辑 王美玲  
封面设计 李亚莉

ISBN 978-7-300-14230-2 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/b2419e445112fbbedc2278aab294b7450a56b9ab2473a56bae1529935d7438bc.jpg)


定价：22.00元

Math Fundamentals 

世纪数学基础课系列教材

# 工科积分变换及其应用

熊辉 编著

中国人民大学出版社
· 北京 ·

图书在版编目（CIP）数据

工科积分变换及其应用/熊辉编著. —北京：中国人民大学出版社，2011.8

21 世纪数学基础课系列教材

ISBN 978-7-300-14230-2 

I. ①工… II. ①熊… III. ①积分变换-高等学校-教材 IV. ①O177.6

中国版本图书馆 CIP 数据核字（2011）第 171488 号

21 世纪数学基础课系列教材

工科积分变换及其应用

熊辉 编著

Gongke Jifen Bianhuan Jiqiyingyong 

出版发行 中国人民大学出版社

社 址 北京中关村大街 31 号

邮政编码 100080

电话 010-62511242（总编室）

010-62511398（质管部）

010-82501766（邮购部）

010-62514148（门市部）

010-62515195（发行公司）

010-62515275（盗版举报）

网址 http://www.crup.com.cn

http://www.ttrnet.com(人大教研网)

经销 新华书店

印刷 北京东方圣雅印刷有限公司

规格 170 mm×228 mm 16 开本

版次 2011 年 8 月第 1 版

印 张 11 插页 1

印 次 2011年8月第1次印刷

字 数 205 000

定 价 22.00 元

版权所有 侵权必究

印装差错 负责调换

## 前言

之所以要写本书，是因为目前对于工科学生来说，国内并无一本合适的数学教材。国内现行的积分变换教材分成两类，一是只讲“积分变换”，毫不涉及“复变函数”，这就使得积分变换的很多结果工科学生都不知道是怎么来的，只好死背公式；二是将积分变换与复变函数合在一起，但复变函数所占的课时比例实在太多，以致一讲到积分变换，就接近期末，这使得学生并不能很好地把握积分变换。而对于工科学生来说，掌握积分变换是最终的目的，复变函数的理论基础（除留数理论外）稍微了解即可。本书正是基于此想法编写。

本书主要针对工科学生，由于他们的专业课程和技术对于复变函数的基础知识要求甚少，因此本书将在重点介绍连续积分变换和离散积分变换的同时，仅简单介绍有关复变函数的知识。由于其中的奇点理论和留数理论是计算积分变换必不可少的工具，因此单独成章。本书中的某章节若标记了“*”，则表示其为选讲内容，讲授与否，视课时多寡而定。

本书不仅对积分变换的古典理论作了严谨的介绍和论证，而且在内容、概念与方法等方面注意了与现代知识的内在联系，注意了各数学分支知识和复变函数与积分变换的结合应用。在介绍Fourier（傅里叶）变换和离散Fourier变换时，本书重点指明变换公式在数学领域和工程领域的区别。此外，本书附录了一篇“数学实验”，鉴于符号计算能力的显著性，实验采用专业数学软件Mathematica7.0来完成。

本书内容丰富，方法多样，技巧性强，并配有适量的例题与习题，难易兼顾，雅俗共赏。

本书可作为综合性大学、理工科大学非数学专业教材或数学专业的参考书和高等师范院校数学专业本科生选修课的教材。另外，可供一般的数学、电子、通信、控制等领域的工作者和工程技术人员作为参考书。

作者

2011.5.5 

## 符号说明

小写英文字母a,b,c,x,y等一般表示实数；z,s表示复数。

$i=j=\sqrt{-1}$ 表示虚数单位，i用于数学领域，j用于工程领域。

N表示自然数集。

$\mathbb{Z}$ 表示整数集。

Q表示有理数集。

$\mathbb{R}$ 表示实数全集， $\mathbb{R}^{+}$ 表示正实数全集， $\mathbb{R}^{-}$ 表示负实数全集。

C表示有限复数全集。

$\mathbb{C}^*$ 表示扩充复平面，包括 $\mathbb{C}$ 和无穷大。

$f(x), f(t)$ 表示实数空间上的实值函数， $f(z)$ 表示复数空间上的复变函数。

常用积分区间的表示：

$$
\int_ {\mathbb {R}} = \int_ {- \infty} ^ {+ \infty}, \quad \int_ {\mathbb {R} ^ {+}} = \int_ {0} ^ {+ \infty}, \quad \int_ {\mathbb {R} ^ {-}} = \int_ {- \infty} ^ {0}.
$$

单位脉冲函数为

$$
\delta (t) = \left\{ \begin{array}{l l} \infty , & t = 0 \\ 0, & t \neq 0 \end{array} \right.,
$$

单位阶跃函数为

$$
u (t) = \left\{ \begin{array}{l l} 1, & t \geq 0 \\ 0, & t <   0 \end{array} \right. 。
$$

## 目录

第一章 复变函数基础 1
1.1 重温复数 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
1.2 复变函数 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
1.3 复变函数的导数 ..... 8
1.4 解析函数及其构造 ..... 12
1.5 基本初等函数 ..... 16
1.5.1 指数函数 ..... 16
1.5.2 对数函数 ..... 17
1.5.3 幂函数 ..... 20
1.5.4 三角函数与反三角函数 ..... 21
1.6 复积分及其计算 ..... 23
1.7 幂级数及其展开 ..... 30
1.8 小结与习题 ..... 33
第二章 留数及其应用 37
2.1 孤立奇点及其特征 ..... 37
2.2 留数的一般理论 ..... 45
2.3 围道积分 ..... 54
2.3.1 形如 $\int_{0}^{2\pi} f(\cos \theta, \sin \theta) \mathrm{d}\theta$ 的积分 ..... 55
2.3.2 形如 $\int_{\mathbb{R}} R(z) \mathrm{d}z$ 的积分 ..... 56
2.3.3 形如 $\int_{\mathbb{R}} R(x) e^{i a x} \mathrm{d}x (a > 0)$ 的积分 ..... 57
2.3.4 $R(z)$ 在实轴上有孤立奇点的情形 ..... 59
2.4 对数留数与辐角原理* ..... 61
2.5 小结与习题 ..... 66
第三章 Fourier变换及其应用 68
3.1 Fourier级数与积分 ..... 68
3.2 Fourier变换 ..... 72
3.3 单位脉冲函数 ..... 78
3.4 Fourier变换的性质 ..... 84
3.5 Fourier变换的应用 ..... 94

3.6 小结与习题 98  
第四章 Laplace变换及其应用 101  
4.1 Laplace变换的概念 101  
4.2 Laplace变换的性质 106  
4.3 Laplace逆变换 112  
4.4 Laplace变换的应用 114  
4.5 小结与习题 124  
第五章 离散Fourier变换与z变换 126  
5.1 离散Fourier变换及其性质 126  
5.2 快速离散Fourier变换 134  
5.3 z变换与z逆变换 138  
5.4 z变换的性质及其应用 141  
5.5 小结与习题 146  
习题答案 148  
第一章 148  
第二章 149  
第三章 150  
第四章 151  
第五章 152  
附录一 Fourier变换简表 154  
附录二 Laplace变换简表 159  
附录三 z变换简表 164  
附录四 数学实验 166

## 第一章 复变函数基础

复数的概念起源于求方程的根，在二次、三次代数方程的求根中就出现了负数开平方的情况。在很长时间里，人们对这类数不能理解。但随着数学的发展，这类数的重要性就日益显现出来。

以复数作为自变量的函数就叫做复变函数，而与之相关的理论就是复变函数论。解析函数是复变函数中一类具有解析性质的函数，复变函数论主要研究复数域上的解析函数，因此通常也称复变函数论为解析函数论。

复变函数论产生于18世纪，为其创建做了最早期工作的是瑞士数学家Euler（欧拉）和法国数学家D'Alembert（达朗贝尔），随后法国数学家Laplace（拉普拉斯）也研究过复变函数的积分，他们都是创建这门学科的先驱。后来，为这门学科的发展作了大量奠基工作的要数法国数学家Cauchy（柯西）和德国数学家Riemann（黎曼）、Weierstrass（魏尔斯特拉斯）。20世纪初，复变函数论又有了很大的进展，数学家们开拓了复变函数论更广阔的研究领域，为这门学科的发展做出了贡献。

复变函数论的全面发展是在19世纪，就像微积分的直接扩展统治了十八世纪的数学那样，复变函数这个新的分支统治了19世纪的数学。当时的数学家公认复变函数论是最丰饶的数学分支，并且称之为这个世纪的数学享受，也有人称赞它是抽象科学中最和谐的理论之一。

复变函数论在应用方面涉及的面很广，有很多复杂的计算都是用它来解决的。比如物理学上有很多不同的稳定平面场（所谓场就是每点对应有物理量的一个区域），对它们的计算就是通过复变函数来解决的。比如俄国的茹柯夫斯基在设计飞机的时候，就用复变函数论解决了飞机机翼的结构问题，他在运用复变函数论解决流体力学和航空力学方面的问题上也做出了贡献。

复变函数论不但在其他学科得到了广泛的应用，而且在数学领域的许多分支中也都有其应用。它已经深入到微分方程、积分方程、概率论和数论等学科，对它们的发展影响既深远又广泛。

## 1.1 重温复数

称形如 $z = x + \mathrm{i}y$ 的数为复数，其中 $x, y \in \mathbb{R}$ ， $\mathrm{i} = \sqrt{-1}$ 为虚数单位，并记

$$
\operatorname{Re} (z) = x, \quad \operatorname{Im} (z) = y
$$

分别表示复数 $z$ 的实部（real part）和虚部（imaginary part）。显然，实部和虚部都是实数。若 $\operatorname{Re}(z) = x = 0$ ，则 $z$ 为纯虚数；若 $\operatorname{Im}(z) = y = 0$ ，则 $z$ 为实数；若 $x = y = 0$ ，则等价于 $z = 0$ ，此时 $z$ 既为实数又为纯虚数0i。

设

$$
z _ {1} = x _ {1} + \mathrm{i} y _ {1}, z _ {2} = x _ {2} + \mathrm{i} y _ {2},
$$

若 $x_{1}=x_{2}$ 且 $y_{1}=y_{2}$ ，则 $z_{1}=z_{2}$ ，复数域不存在与加法和乘法相容的全序；但仍可比较模等实数量。称 $\bar{z}=x-\mathrm{i}y$ 为 $z=x+\mathrm{i}y$ 的共轭复数（conjugate complex number）。共轭复数是相互的，即若 $z_{2}$ 是 $z_{1}$ 的共轭复数，则 $z_{1}$ 也是 $z_{2}$ 的共轭复数。因此共轭复数满足自反性，即 $\bar{z}=z$ 。

称 $|z|=\sqrt{x^{2}+y^{2}}$ 为复数 $z=x+\mathrm{i}y$ 的模（module），显然 $|z|=|\overline{z}|$ 。

例1.1 若 $z = 1 + 2\mathrm{i}$ ，则 $\operatorname{Re}(z) = 1, \operatorname{Im}(z) = 2, \overline{z} = 1 - 2\mathrm{i}, |z| = \sqrt{5}$ 。

一个复数可以看成是一个实数加上一个虚数，是实数与虚数的复合，因此它才被称为“复数”。称 $z = x + iy$ 为复数的代数形式（algebraic form）。设 $z_{1} = x_{1} + iy_{1}, z_{2} = x_{2} + iy_{2}$ ，则两复数满足如下的四则运算法则和关系：

1. 加减法： $z_{1} \pm z_{2} = x_{1} \pm x_{2} + \mathrm{i}(y_{1} \pm y_{2})$ ，且

$$
\begin{array}{l} \operatorname{Re} (z _ {1} \pm z _ {2}) = \operatorname{Re} (z _ {1}) \pm \operatorname{Re} (z _ {2}), \\ \operatorname{Im} (z _ {1} \pm z _ {2}) = \operatorname{Im} (z _ {1}) \pm \operatorname{Im} (z _ {2}). \end{array}
$$

2. 乘法： $z_{1} \cdot z_{2} = (x_{1}x_{2} - y_{1}y_{2}) + \mathrm{i}(x_{1}y_{2} + x_{2}y_{1})$ ，且

$$
\begin{array}{l} \operatorname{Re} (z _ {1} \cdot z _ {2}) = x _ {1} x _ {2} - y _ {1} y _ {2}, \\ \operatorname{Im} (z _ {1} \cdot z _ {2}) = x _ {1} y _ {2} + x _ {2} y _ {1}. \end{array}
$$

若 $z_{1}, z_{2}$ 互为共轭，则还有 $z \cdot \overline{z} = x^{2} + y^{2} = |z|^{2}$ 。

3. 除法： $z = \frac{z_1}{z_2} = \frac{z_1\overline{z_2}}{z_2\overline{z_2}} = \frac{x_1x_2 + y_1y_2 + \mathrm{i}(x_2y_1 - x_1y_2)}{x_2^2 + y_2^2}$ 。

4. 运算关系（证明从略，读者可自行验算）

$$
1 ^ {\circ} \quad z _ {1} + z _ {2} = z _ {2} + z _ {1}, z _ {1} \cdot z _ {2} = z _ {2} \cdot z _ {1} (\text { 交换律 });
$$

$$
2 ^ {\circ} \quad z _ {1} (z _ {2} + z _ {3}) = z _ {1} z _ {2} + z _ {1} z _ {3} (\text { 分   配   律 });
$$

$$
3 ^ {\circ} \overline {{{{z _ {1} \pm z _ {2}}}}} = \overline {{{{z _ {1}}}}} \pm \overline {{{{z _ {2}}}}};
$$

$$
4 ^ {\circ} \quad \overline {{{z _ {1} z _ {2}}}} = \overline {{{z _ {1}}}} \overline {{{z _ {2}}}}, \overline {{{a}}} \overline {{{z}}} = a \overline {{{z}}}, a \in \mathbb {R}; \overline {{{(z _ {1} / z _ {2})}}} = \overline {{{z _ {1}}}} / \overline {{{z _ {2}}}};
$$

$$
5 ^ {\circ} \quad z \overline {{{z}}} = x ^ {2} + y ^ {2} = (\operatorname{Re} (z)) ^ {2} + (\operatorname{Im} (z)) ^ {2};
$$

$$
6 ^ {\circ} \quad \operatorname{Re} (z) = x = \frac {1}{2} (z + \bar {z}), \operatorname{Im} (z) = y = \frac {1}{2 i} (z - \bar {z}) 。
$$

由 $4^{\circ}$ 可见，复数的共轭运算可以和四则运算任意交换运算顺序，这是个很重要的信息；而 $6^{\circ}$ 是用来把实数平面的函数表达式和复平面的函数表达式互相转化的唯一工具。

例 1.2 将直线方程 $y = kx + b$ 化成复数形式。

解：根据法则 $6^{\circ}$ ，代入直线方程即得

$$
\frac {1}{2 \mathrm{i}} (z - \overline {{z}}) = \frac {k}{2} (z + \overline {{z}}) + b,
$$

变形为

$$
\left(\frac {k}{2} - \frac {1}{2 \mathrm{i}}\right) z + \left(\frac {k}{2} + \frac {1}{2 \mathrm{i}}\right) \overline {{{z}}} + b = 0 。
$$

因此直线 $y = kx + b$ 的复数形式为

$$
\overline {{{A}}} z + z \overline {{{z}}} + b = 0, A = \frac {k}{2} - \frac {\mathrm{i}}{2} 。
$$

因向量具有平移不变性，若把向量的起点放在坐标原点，则该向量对应一个复数，该复数的坐标为对应向量的终点。如图1.1所示，假设复数z的对应向量与x轴正向的夹角为 $\theta$ ，记复数z的模为

$$
r = | z | = \left| \overrightarrow {O A} \right| = \sqrt {x ^ {2} + y ^ {2}},
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/fa994efa2f3f2b1723611a8c9e66070dd4f6d49e4e789070eeaf12dbbf43d383.jpg)


则有 $x = r\cos \theta, y = r\sin \theta$ ，其中 $\theta$ 称为该复数的辐角（argument），记为 $\operatorname{Arg} z$ ，其具有无穷多值。将仅取值于

图1.1 向量与复数

$(- \pi, \pi]$ （有的书中也规定 $[0, 2\pi)$ ）的辐角称为主辐角（main argument），又叫辐角主值，记为 $\arg z$ 。显然， $\operatorname{Arg} z = \arg z + 2k\pi, k \in \mathbb{Z}$ 。当 $z = 0$ 时，等价于 $x = y = 0$ ，此时 $\operatorname{Arg} z, \arg z$ 都是任意的。当 $z$ 在第一象限时， $x > 0, y > 0, \tan \theta = \frac{y}{x} > 0$ ，则

$$
\arg z = \arctan \frac {y}{x};
$$

当 $z$ 在第二象限时， $x < 0, y > 0, \tan \theta = \frac{y}{x} < 0$ ，则

$$
\arg z = \pi + \arctan \frac {y}{x} = \pi - \arctan \left| \frac {y}{x} \right|;
$$

当 $z$ 在第三象限时， $x < 0, y < 0, \tan \theta = \frac{y}{x} > 0$ ，则

$$
\arg z = \arctan \frac {y}{x} - \pi ;
$$

当 $z$ 在第四象限时， $x > 0, y < 0, \tan \theta = \frac{y}{x} < 0$ ，则

$$
\arg z = \arctan \frac {y}{x} = - \arctan \left| \frac {y}{x} \right|;
$$

当z在坐标轴上时， $\left\{\begin{aligned}x^{+}:\arg z&=0\\ x^{-}:\arg z&=\pi\\ y^{+}:\arg z&=\frac{\pi}{2}\\ y^{-}:\arg z&=-\frac{\pi}{2}\end{aligned}\right.$ 

例1.3 求以下各复数的主辐角：

(1) $z = -1 + \mathrm{i};$ (2) $z = 3 - 2\mathrm{i};$ (3) $z = -4 - \mathrm{i}$ 解：(1) $\arg z = \frac{3\pi}{4};$ (2) $\arg z = -\arctan{\frac{2}{3}};$ (3) $z = \arctan{\frac{1}{4}} - \pi$ 

若 $z = x + \mathrm{i}y$ ，因为 $x = r\cos \theta ,y = r\sin \theta$ ，所以复数的三角形式（triangular form）为

$$
z = r (\cos \theta + \mathrm{i} \sin \theta) \quad (r \geq 0),
$$

且由于

$$
z = r [ \cos (\theta + 2 k \pi) + \mathrm{i} \sin (\theta + 2 k \pi) ] \quad (k \in \mathbb {Z}),
$$

因此复数的三角表示不唯一。若

$$
\left\{ \begin{array}{l} z _ {1} = x _ {1} + \mathrm{i} y _ {1} = r _ {1} (\cos \theta_ {1} + \mathrm{i} \sin \theta_ {1}) \\ z _ {2} = x _ {2} + \mathrm{i} y _ {2} = r _ {2} (\cos \theta_ {2} + \mathrm{i} \sin \theta_ {2}) \end{array} \right.,
$$

则 $z_{1} = z_{2}$ 等价于

$$
\left\{ \begin{array}{l l} {x _ {1} = x _ {2}} \\ {y _ {1} = y _ {2}} \end{array} \right. \text {或者} \left\{ \begin{array}{l l} {r _ {1} = r _ {2}} \\ {\theta_ {1} = \theta_ {2} + 2 k \pi , k \in \mathbb {Z}} \end{array} \right. 。
$$

若 $z = r(\cos \theta +\mathrm{i}\sin \theta)$ ，则直接计算可得

$$
\begin{array}{r l} z ^ {n} & = r (\cos \theta + \mathrm{i} \sin \theta) \cdot r (\cos \theta + \mathrm{i} \sin \theta) \dots r (\cos \theta + \mathrm{i} \sin \theta) \\ & = r ^ {2} (\cos 2 \theta + \mathrm{i} \sin 2 \theta) \dots r (\cos \theta + \mathrm{i} \sin \theta) \\ & = r ^ {n} (\cos n \theta + \mathrm{i} \sin n \theta). \end{array}
$$

利用该公式可以证明三角函数的多倍角公式：

$$
\begin{array}{l} \cos 3 \theta = \cos^ {3} \theta - 3 \cos \theta \sin^ {2} \theta , \\ \sin 3 \theta = 3 \sin \theta \cos^ {2} \theta - \sin^ {3} \theta . \end{array}
$$

开方可以看成是乘方的逆运算，从而类似地推导。设

$$
\omega = \rho (\cos \varphi + \mathrm{i} \sin \varphi),
$$

若 $\omega^n = z = r(\cos \theta +\mathrm{i}\sin \theta)$ ，则

$$
r (\cos \theta + \mathrm{i} \sin \theta) = \rho^ {n} (\cos n \varphi + \mathrm{i} \sin n \varphi),
$$

显然，有 $\rho = \sqrt[n]{r}$ ，且 $\varphi = \frac{\theta + 2k\pi}{n}$ ， $k \in \mathbb{Z}$ 。

简单计算可知，当取到 $k^{n}=n$ 后， $\cos\varphi,\sin\varphi$ 的取值出现周期性循环，所以只需取 $k=0,1,2,\cdots,n-1$ 。因此

$$
\omega = \sqrt [ n ]{r} \left(\cos \frac {\theta + 2 k \pi}{n} + i \sin \frac {\theta + 2 k \pi}{n}\right), k = 0, 1, \dots , n - 1,
$$

共有n个不同根值。不难验证，z的n个根值 $\omega_{1},\omega_{2},\cdots,\omega_{n}$ 在圆周 $|z|=r$ 上组成一个内接正n边形。

例 1.4 计算：(1) $(1+\mathrm{i}\sqrt{3})^{3}$ ; (2) $(1+\mathrm{i}\sqrt{3})^{1/3}$ 。

解：(1) 原式 $= 2^{3}\left(\cos \frac{\pi}{3} + \mathrm{i}\sin \frac{\pi}{3}\right)^{3} = -8;$ 

(2) 原式 $= \sqrt[3]{2}\left(\cos \frac{\frac{\pi}{3} + 2k\pi}{3} + \mathrm{i}\sin \frac{\frac{\pi}{3} + 2k\pi}{3}\right)$ , $k = 0,1,2$ 。

## 1.2 复变函数

定义1.1 对任意的 $z \in G$ ，经映照法则 $f$ 的作用后，都至少存在一个 $\omega \in G^{*}$ ，使得 $\omega = f(z)$ ，则称 $\omega$ 为 $z$ 的一个复变函数(function of complex variable)。若对应的 $\omega$ 是唯一的，则称 $\omega$ 为单值函数；否则称其为多值函数。

本书 $\omega = f(z)$ 一般指单值函数。把复变函数 $\omega = f(z)$ 的实部和虚部分开，写成以下形式：

$$
f (z) = u (x, y) + \mathrm{i} v (x, y),\tag{1.1}
$$

其中 $u(x,y)$ ， $v(x,y)$ 都是关于x,y的二元实变函数，且分别为复变函数 $f(z)$ 的实部和虚部。显然一个复变函数相当于一对二元实变函数的结合。

例1.5 将定义在全平面上的函数 $f(z) = z^2 + 1$ 化为一对二元实变函数。

解：设 $z = x + \mathrm{i}y$ ，则 $f(z) = x^{2} - y^{2} + 1 + \mathrm{i}2xy$ ，则

$$
u (x, y) = x ^ {2} - y ^ {2} + 1, \quad v (x, y) = 2 x y 。
$$

例1.6 将以下一对二元实变函数

$$
u = \frac {2 x}{x ^ {2} + y ^ {2}}, v = \frac {y}{x ^ {2} + y ^ {2}} (x ^ {2} + y ^ {2} \neq 0)
$$

化为一个复变函数。

解：因为 $x = \frac{1}{2} (z + \overline{z})$ ， $y = \frac{1}{2\mathrm{i}} (z - \overline{z})$ ，则

$$
\begin{array}{r l} f (z) & = u + \mathrm{i} v = \frac {2 x}{x ^ {2} + y ^ {2}} + \mathrm{i} \frac {y}{x ^ {2} + y ^ {2}} \\ & = \frac {1}{| z | ^ {2}} (x + z) = \frac {3}{2 \overline {{z}}} + \frac {1}{2 z}. \end{array}
$$

和实变函数一样，也可以给复变函数的极限一个经典的 $\varepsilon -\delta$ 定义。

定义1.2 对任意 $\varepsilon > 0$ ，若存在 $\delta > 0$ ，使得对任意 $z \in \mathring{U}(z_0, \delta)$ ，都有

$$
\left| f (z) - A \right| <   \varepsilon ,
$$

则称当 $z \to z_0$ 时， $A$ 为 $f(z)$ 的极限（limit），记作

$$
\lim _ {z \to z _ {0}} f (z) = A \text {或} f (z) \to A (z \to z _ {0}) 。
$$

跟多元实变函数的极限一样， $z\to z_0$ 有无穷多个趋近方向。若极限含有 $\infty$ 则定义如下（其中 $A\in \mathbb{C},|A| < + \infty$ ）：

$$
\begin{array}{l} \lim _ {t \to 0} f (\frac {1}{t}) = A \Leftrightarrow \lim _ {z \to \infty} f (z) = A, \\ \lim _ {z \to z _ {0}} \frac {1}{f (z)} = 0 \Leftrightarrow \lim _ {z \to z _ {0}} f (z) = \infty , \\ \lim _ {t \to 0} \frac {1}{f (\frac {1}{t})} = 0 \Leftrightarrow \lim _ {z \to \infty} f (z) = \infty . \end{array}
$$

还可以给出极限的等价定义，即

定理1.1 若 $f(z) = u(x,y) + \mathrm{i}v(x,y)$ , $A = u_0 + \mathrm{i}v_0$ , $z = x_0 + \mathrm{i}y_0$ ，则

$$
\lim _ {z \rightarrow z _ {0}} f (z) = A\tag{1.2}
$$

的充要条件是

$$
\lim_{\substack{x\to x_{0}\\ y\to y_{0}}}u(x,y) = u_{0}, \lim_{\substack{x\to x_{0}\\ y\to y_{0}}}v(x,y) = v_{0}.\tag{1.3}
$$

即实部收敛到实部，虚部收敛到虚部。

证明：在此只给出充分性的证明，必要性请读者自行完成。由于式(1.3)成立，则当 $0 < \sqrt{(x - x_0)^2 + (y - y_0)^2} < \delta$ 时，有

$$
\left| u - u _ {0} \right| <   \frac {\varepsilon}{2}, \left| v - v _ {0} \right| <   \frac {\varepsilon}{2} 。
$$

而

$$
| f (z) - A | = \left| \left(u - u _ {0}\right) + \mathrm{i} \left(v - v _ {0}\right) \right| \leq \left| u - u _ {0} \right| + \left| v - v _ {0} \right|,
$$

因此，当 $0 < |z - z_0| < \delta$ 时，有

$$
| f (z) - A | <   \frac {\varepsilon}{2} + \frac {\varepsilon}{2} = \varepsilon ,
$$

即 $\lim_{z\to z_0}f(z) = A$ 。

复变函数极限的四则运算法则同实变函数，即同时对 $z \to z_0$ 或 $z \to \infty$ ，有

$$
\begin{array}{l} \lim (f \pm g) = \lim f + \lim g, \\ \lim (f g) = \lim f \cdot \lim g, \\ \lim \frac {f}{g} = \frac {\lim f}{\lim g} (\lim g \neq 0). \end{array}
$$

定义1.3 对任意 $\varepsilon > 0$ ，若存在 $\delta > 0$ ，使得对任意 $z \in \mathring{U}(z_0, \delta)$ ，都有

$$
\left| f (z) - f \left(z _ {0}\right) \right| <   \varepsilon ,
$$

则称复变函数 $f(z)$ 在点 $z=z_{0}$ 处连续。

根据极限性质可知，若 $\lim_{z\to z_0}f(z) = f(z_0)$ ，则 $f(z)$ 在点 $z = z_0$ 处连续。若 $f(z)$ 在任意点 $z\in D$ 上连续，则称复变函数 $f(z)$ 在区域 $D$ 内连续。其中，连通的开集谓之区域。根据这个等价定义，设 $z_0 = x_0 + \mathrm{i}y_0$ ，则 $f(z) = u(x,y) + \mathrm{i}v(x,y)$ 在点 $z_0$ 处连续等价于 $u(x,y),v(x,y)$ 都在点 $(x_0,y_0)$ 处连续。

根据定义1.3不难得出，函数 $z, \overline{z}, |z|$ 都是连续的。而且若复变函数 $f(z)$ 连续，则 $\overline{f(z)}$ ， $|f(z)|$ 也是连续的。 $f(z)$ 和 $\overline{f(z)}$ 的连续性是等价的，但若 $|f(z)|$ 连续却不一定能得出 $f(z)$ 连续。如函数

$$
f (z) = \left\{ \begin{array}{l l} z - 1, & \operatorname{Re} (z) \leq 0 \\ z + 1, & \operatorname{Re} (z) > 0 \end{array} \right.
$$

在点 $z = 0$ 处是不连续的，但 $\vert f(z)\vert$ 在点 $z = 0$ 处却是连续的。

连续函数经过四则运算后仍旧连续（除法中除去分母为零的点），连续函数经过有限次复合后仍旧连续。在有界闭区域 $\overline{D}$ 上连续函数的性质与实变函数基本相仿，即在 $\overline{D}$ 上 $|f(z)|$ 存在最大值和最小值。

例1.7 确定极限是否存在：(1) $\lim_{z\to 0}\arg z$ ；(2) $\lim_{z\to 0}\frac{\overline{z}}{z}$ ；(3) $\lim_{z\to 0}\frac{\mathrm{Im}(z)}{z}$ 。

解：(1) 由于在零点辐角的任意性，可知极限不存在；

(2) 令 $z = r(\cos \theta + \mathrm{i}\sin \theta)$ ，则

$$
\lim _ {z \rightarrow 0} \frac {\bar {z}}{z} = \lim _ {r \rightarrow 0} \frac {r (\cos \theta - \mathrm{i} \sin \theta)}{r (\cos \theta + \mathrm{i} \sin \theta)} = \cos 2 \theta - \mathrm{i} \sin 2 \theta ,
$$

由零点辐角的任意性可知，极限不存在；

(3) 假设选取趋向 $y = kx, 0 \neq k \in \mathbb{R}$ ，则原式

$$
\lim _ {z \to 0} \frac {\mathrm{Im} (z)}{z} = \lim _ {x \to 0} \frac {k x}{x + \mathrm{i} k x} = \frac {k}{1 + \mathrm{i} k},
$$

由 $k \in \mathbb{R}$ 的任意性可知，该极限不存在。

## 1.3 复变函数的导数

有了极限和连续的概念后，就可以把实变函数的导数概念推广到复变函数。

定义1.4 若 $\omega = f(z)$ 在 $z_0$ 的某邻域有定义， $z_0 + \triangle z$ 是该邻域内任一点，且极限

$$
\lim _ {\triangle z \rightarrow 0} \frac {\triangle \omega}{\triangle z} = \lim _ {\triangle z \rightarrow 0} \frac {f (z _ {0} + \triangle z) - f (z _ {0})}{\triangle z}
$$

存在，则称复变函数 $f(z)$ 在点 $z = z_0$ 处可导，并记该点的导数为 $\left.\frac{\mathrm{d}\omega}{\mathrm{d}z}\right|_{z = z_0}$ 或 $f'(z_0)$ 。若 $f(z)$ 在区域 $D$ 的每一点都可导，则称 $f(z)$ 在区域 $D$ 内可导。

显然在点 $z_{0}$ 处可导的函数也在该点连续，且

$$
\Delta \omega = f ^ {\prime} (z _ {0}) \Delta z + o (| \Delta z |), \quad | \Delta z | \rightarrow 0\tag{1.4}
$$

即微分 $\mathrm{d}f(z_0) = f'(z_0)\triangle z = f'(z_0)\mathrm{d}z$ 存在，可见函数 $f(z)$ 在点 $z = z_0$ 处也可微。

例1.8 根据定义求导数：(1) $f(z) = \frac{1}{z}$ ; (2) $f(z) = z^2$ ; (3) $f(z) = |z|^2$ 。

解：(1) 当 $z = 0$ 时函数 $\frac{1}{z}$ 不连续，因此不可导；当 $z \neq 0$ 时，有

$$
\begin{array}{r l}f ^ {\prime} (z)&= \lim _ {\triangle z \rightarrow 0} \frac {\frac {1}{z + \triangle z} - \frac {1}{z}}{\triangle z}\\&= \lim _ {\triangle z \rightarrow 0} \frac {- \triangle z}{z \triangle z (z + \triangle z)} = - \frac {1}{z ^ {2}}.\end{array}
$$

(2) $f(z) = z^2$ 在全平面连续，对 $\forall z\in \mathbb{C}$ 有

$$
\begin{array}{r l}f ^ {\prime} (z)&= \lim _ {\triangle z \rightarrow 0} \frac {(z + \triangle z) ^ {2} - z ^ {2}}{\triangle z}\\&= \lim _ {\triangle z \rightarrow 0} \frac {2 z \triangle z + (\triangle z) ^ {2}}{\triangle z} = 2 z.\end{array}
$$

(3) $f(z) = |z|^2$ 在全平面连续，对 $\forall z\in \mathbb{C}$ 有

$$
\begin{array}{r l} f ^ {\prime} (z) & = \lim _ {\triangle z \to 0} \frac {| z + \triangle z | ^ {2} - | z | ^ {2}}{\triangle z} \\ & = \left\{ \begin{array}{l l} 0, & z = 0 \\ \text {不存在,} & z \neq 0 \end{array} \right. \circ \end{array}
$$

这是因为当 $z \neq 0$ 时，极限 $\lim_{\triangle z \to 0} \frac{x \triangle x}{\triangle x + \mathrm{i} \triangle y}$ 和 $\lim_{\triangle z \to 0} \frac{y \triangle y}{\triangle x + \mathrm{i} \triangle y}$ 不存在，可见该函数只在零点可导，且导数 $f'(0) = 0$ 。

由于复变函数导数定义的形式与实变函数的情形相同，仿照高等数学中相应定理的证明方法易得：若 $f(z)$ 和 $g(z)$ 在区域 $D$ 内可导，则

$$
1 ^ {\circ} [ f (z) \pm g (z) ] ^ {\prime} = f ^ {\prime} (z) \pm g ^ {\prime} (z);
$$

$$
2 ^ {\circ} [ f (z) g (z) ] ^ {\prime} = f ^ {\prime} (z) g (z) + f (z) g ^ {\prime} (z);
$$

$$
3 ^ {\circ} \left[ \frac {f (z)}{g (z)} \right] ^ {\prime} = \frac {f ^ {\prime} (z) g (z) - f (z) g ^ {\prime} (z)}{g ^ {2} (z)}, \quad (g (z) \neq 0) 。
$$

复合函数的求导法则可同样推广。假设函数 $f(z)$ 在点 $z = z_0$ 处可导， $g(h)$ 在 $h_0 = f(z_0)$ 处可导，则复合函数 $g[f(z)]$ 在 $z_0$ 处可导，且

$$
g ^ {\prime} [ f (z) ] | _ {z = z _ {0}} = g ^ {\prime} (h _ {0}) f ^ {\prime} (z _ {0}) 。
$$

至于反函数的导数也可以直接推广。假设 $\omega = f(z), z = \varphi(\omega)$ 是两个互为反函数的单值函数，且 $\varphi'(\omega) \neq 0$ ，则

$$
f ^ {\prime} (z) = 1 / \varphi^ {\prime} (\omega) 。
$$

例1.9 求复变函数的导数：(1) $f(z) = (2z^2 + \mathrm{i})^5$ ; (2) $f(z) = \frac{(1 + z^2)^4}{z^2}$ .

解：根据复合函数的求导法则，有

(1) $f'(z) = 5(2z^2 + \mathrm{i})^4 \cdot 4z = 20z(2z^2 + \mathrm{i})^4;$ 

(2) 当 $z = 0$ 时，函数不连续，也不可导；当 $z \neq 0$ 时，有

$$
f ^ {\prime} (z) = \frac {8 z ^ {3} (1 + z ^ {2}) ^ {3} - 2 z (1 + z ^ {2}) ^ {4}}{z ^ {4}} = \frac {2 (1 + z ^ {2}) ^ {3} (3 z ^ {2} - 1)}{z ^ {3}}.
$$

下面给出函数可导的判定定理。

定理1.2 若函数 $f(z) = u + \mathrm{i}v$ 在点 $z = z_0$ 处可导则等价于以下两点：

$1^{\circ} u(x,y), v(x,y)$ 在点 $z = z_0$ 处可微；

$2^{\circ}u(x,y),v(x,y)$ 在点 $z = z_0$ 处满足Cauchy-Riemann方程，即

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} 。\tag{1.5}
$$

证明：先证明必要性。假设函数 $f(z)$ 在点 $z = z_0$ 处可导，记作 $f'(z) = a + \mathrm{i}b$ ，则由式(1.4)，有

$$
\begin{array}{r l} \triangle \omega & = f (z + \triangle z) - f (z) \\ & = (a + \mathrm{i} b) \triangle z + \mathrm{o} (| \triangle z |) \\ & = (a + \mathrm{i} b) (\triangle x + \mathrm{i} \triangle y) + \mathrm{o} (| \triangle z |) \\ & = (a \triangle x - b \triangle y) + \mathrm{i} (b \triangle x + a \triangle y) + \mathrm{o} (| \triangle z |) \\ & = \triangle u (x, y) + \mathrm{i} \triangle v (x, y) + \mathrm{o} (| \triangle z |), \end{array}
$$

可见 $u(x,y), v(x,y)$ 在点 $z_0$ 可微，并有

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y} = a, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} = - b _ {\circ}
$$

再证明充分性。假设 $u, v$ 在点 $z = z_0$ 处可微，则有

$$
\begin{array}{l} \triangle u = \frac {\partial u}{\partial x} \triangle x + \frac {\partial u}{\partial y} \triangle y + o (| \triangle z |), \\ \triangle v = \frac {\partial v}{\partial x} \triangle x + \frac {\partial v}{\partial y} \triangle y + o (| \triangle z |). \end{array}
$$

又因为 $u(x,y)$ ， $v(x,y)$ 在点 $z = z_0$ 处满足Cauchy-Riemann方程(1.5)，于是

$$
\Delta \omega = \Delta u + \mathrm{i} \Delta v = \left(\frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x}\right) (\Delta x + \mathrm{i} \Delta y) + \mathrm{o} (| \Delta z |),
$$

因而

$$
\lim _ {\triangle z \rightarrow 0} \frac {\triangle \omega}{\triangle z} = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = a + \mathrm{i} b 。
$$

定理得证。

由以上论证可见，复变函数 $f(z)$ 的导数可按下列公式之一计算：

$$
\begin{array}{r l} f ^ {\prime} (z) & = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} + \mathrm{i} \frac {\partial v}{\partial x} \\ & = \frac {\partial u}{\partial x} - \mathrm{i} \frac {\partial u}{\partial y} = \frac {\partial v}{\partial y} - \mathrm{i} \frac {\partial u}{\partial y}. \end{array}\tag{1.6}
$$

例 1.10 利用Cauchy-Riemann方程讨论以下复变函数的可导性:

(1) $f(z)=|z|$ ; (2) $f(z)=|z|^{2}$ ; (3) $f(z)=\mathrm{Im}(z)$ ; (4) $f(z)=z\mathrm{Re}(z)$ 。 

解：设 $z = x + \mathrm{i}y$ ，可以得出：

(1) 因为 $f(z) = |z| = \sqrt{x^2 + y^2} + \mathrm{i}0$ ，所以

$$
\frac {\partial u}{\partial x} = \frac {x}{\sqrt {x ^ {2} + y ^ {2}}}, \frac {\partial u}{\partial y} = \frac {y}{\sqrt {x ^ {2} + y ^ {2}}}, \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} = 0.
$$

根据Cauchy-Riemann方程，可知该函数在非零点 $z\neq0$ 时不可导。但因极限

$$
\lim _ {\triangle z \rightarrow 0} \frac {| \triangle z | - | 0 |}{\triangle z}
$$

不存在，所以该函数处处不可导。

(2) 因为 $f(z) = |z|^2 = x^2 + y^2 + \mathrm{i}0$ ，所以

$$
\frac {\partial u}{\partial x} = 2 x, \frac {\partial u}{\partial y} = 2 y, \frac {\partial v}{\partial x} = \frac {\partial v}{\partial y} = 0 。
$$

显然，该函数只在z=0时可导，且 $f'(0)=0$ 。

(3) 因为 $f(z) = \operatorname{Im}(z) = 0 + \mathrm{i}y$ ，所以

$$
\frac {\partial u}{\partial x} = 0, \frac {\partial u}{\partial y} = 0, \frac {\partial v}{\partial x} = 0, \frac {\partial v}{\partial y} = 1 。
$$

显然，该根据Cauchy-Riemann方程，可知该函数处处不可导。

(4) 因为 $f(z) = z \operatorname{Re}(z) = x^2 + ixy$ ，所以

$$
\frac {\partial u}{\partial x} = 2 x, \frac {\partial u}{\partial y} = 0, \frac {\partial v}{\partial x} = y, \frac {\partial v}{\partial y} = x 。
$$

显然，该函数只在 $x = y = 0$ 即 $z = 0$ 时可导，且 $f^{\prime}(0) = 0$ 。

把 $f'(z)$ 称为函数 $\omega = f(z)$ 的一阶导数，类推下去，二阶导数为一阶导数的导数，三阶导数为二阶导数的导数，……，一般地，称 $(n - 1)$ 阶导数的导数为 $f(z)$ 的n阶导数，记为 $f^{(n)}(z)$ 。二阶及二阶以上的导数统称为高阶导数。如，求正弦函数的高阶导数，

$$
\begin{array}{l} \sin^ {\prime} z = \cos z = \sin (z + \frac {\pi}{2}), \\ \sin^ {\prime \prime} z = \cos (z + \frac {\pi}{2}) = \sin (z + 2 \cdot \frac {\pi}{2}), \\ \sin^ {\prime \prime \prime} z = \cos (z + 2 \cdot \frac {\pi}{2}) = \sin (z + 3 \cdot \frac {\pi}{2}), \end{array}
$$

推导下去可得

$$
\sin^ {(n)} (z) = \sin (z + n \frac {\pi}{2}) 。
$$

同理，可以求出

$$
\cos^ {(n)} (z) = \cos (z + n \frac {\pi}{2}) 。
$$

## 1.4 解析函数及其构造

定义 1.5 若复变函数 $f(z)$ 在 $z_{0}$ 及 $z_{0}$ 的某邻域内处处可导，则称 $f(z)$ 在 $z_{0}$ 处解析。若复变函数 $f(z)$ 在区域 D 内每一点都解析，则称 $f(z)$ 在区域 D 内解析，或称其为 D 内的解析函数（analytic function）。

对于单个点来说，函数 $f(z)$ 在 $z_0$ 处解析是比 $f(z)$ 在 $z_0$ 处可导更强的条件，可导对于解析而言只是必要非充分的。但对于区域D来说，由于D是开集，则任意 $z \in D$ 都是内点，且总存在 $\delta > 0$ 使得邻域 $U(z, \delta) \subset D$ ，而 $f(z)$ 在此邻域内是可导的，所以 $f(z)$ 在区域D内解析和 $f(z)$ 在区域D内可导是等价的。此外，若说复变函数 $f(z)$ 在区域 $\overline{D}$ 内解析，则表明 $f(z)$ 在某一个区域 $D' \supset \overline{D}$ 内解析。

定理 1.3 函数 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ 在区域 D 内解析，等价于其实部和虚部 u, v 分别在区域 D 内可微（或具有连续的偏导 $\frac{\partial u}{\partial x},\frac{\partial u}{\partial y},\frac{\partial v}{\partial x},\frac{\partial v}{\partial y}$ ）且在区域 D 内满足 Cauchy-Riemann 方程。

证明如上叙述，不再赘述。

例 1.11 讨论以下复变函数的解析区域:

(1) $f(z)=|z|$ ; (2) $f(z)=|z|^{2}$ ; (3) $f(z)=\mathrm{Im}(z)$ ; 

(4) $f(z)=x^{2}+\mathrm{i}y^{2};$ (5) $f(z)=x^{3}-3xy^{2}+\mathrm{i}(3x^{2}y-y^{3})$ 。 

解：由本章例1.10可知：(1)、(2)和(3)处处不解析。

(4) 因为

$$
\frac {\partial u}{\partial x} = 2 x, \frac {\partial u}{\partial y} = 0, \frac {\partial v}{\partial x} = 0, \frac {\partial v}{\partial y} = 2 y,
$$

根据Cauchy-Riemann方程，该函数只在直线 $y = x$ 上可导，无法形成可导的邻域，所以该函数处处不解析。

(5) 因为

$$
\frac {\partial u}{\partial x} = 3 x ^ {2} - 3 y ^ {2} = \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = - 6 x y = - \frac {\partial v}{\partial x},
$$

根据Cauchy-Riemann方程，其在复平面上处处解析。

若某复变函数 $f(z)$ 在点 $z = z_0$ 处不解析，则称 $z_0$ 为该复变函数 $f(z)$ 的一个奇点(singular point)。根据逆否命题，不解析则必不可导，不可导则必不连续，所以奇点包括了函数的间断点。但由例1.11我们知道，函数有可能在全平面处处连续，但是处处不解析，这时平面上任一点都是奇点。可见间断点一定是奇点，但奇点不一定是间断点。

例1.12 求函数的奇点：(1) $f(z) = \frac{1}{z^2 - 1}$ ; (2) $f(z) = \mathrm{e}^{\frac{1}{z}}$ ; (3) $f(z) = \frac{1}{\sin z}$ 。

解：(1) $z=\pm1$ ; (2)z=0; (3) $z=k\pi,\ k\in\mathbb{Z}$ 。

定义1.6 若二元实变函数 $h(x,y)$ 在区域 $D$ 内具有连续的二阶偏导数，且满足偏微分方程

$$
\triangle h (x, y) = \frac {\partial^ {2} h}{\partial x ^ {2}} + \frac {\partial^ {2} h}{\partial y ^ {2}} = 0\tag{1.7}
$$

则称 $h(x,y)$ 在区域D内调和，或称其为区域D内的调和函数(harmonic function)。方程(1.7)中的符号“△”称为Laplace算子或调和算子(harmonic operator)。

如，函数 $u(x,y)=x^{2}-y^{2}$ 是调和函数，因为

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 2 - 2 = 0 。
$$

调和函数是一种特殊的函数，它具有很好的性质。如，平面静电场中的电位函数、无源无旋的平面流速场中的势函数（potential function）与流函数（stream function）都是一种调和函数。

定义1.7 设二元实变函数 $\varphi(x, y)$ , $\psi(x, y)$ 都是区域 $D$ 内的调和函数, 且满足

$$
\frac {\partial \varphi}{\partial x} = \frac {\partial \psi}{\partial y}, \quad \frac {\partial \varphi}{\partial y} = - \frac {\partial \psi}{\partial x},\tag{1.8}
$$

则称 $\psi(x,y)$ 是 $\varphi(x,y)$ 的共轭调和函数（conjugate harmonic function）。

共轭调和函数通常不是相互的。一般地，若 $\psi(x, y)$ 是 $\varphi(x, y)$ 的共轭调和函数，则 $-\varphi(x, y)$ 是 $\psi(x, y)$ 的共轭调和函数。若 $\varphi(x, y)$ 与 $\psi(x, y)$ 互为共轭调和函数，则 $\varphi(x, y)$ 与 $\psi(x, y)$ 必为常数。读者可以利用式(1.8)自己证明这一点。

定理 1.4 若函数 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ 在区域 D 内解析，则 $f(z)$ 的实部 u 和虚部 v 都是区域 D 内的调和函数。

证明：由于 $f(z) = u(x,y) + \mathrm{i}v(x,y)$ 在区域 $D$ 内解析，所以 $u,v$ 在区域 $D$ 内满足Cauchy-Riemann方程，即

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x} 。
$$

当 $f(z)$ 解析时， $u, v$ 具有任意阶可微（这一事实可通过高阶导数加以证明），因此求偏导可得

$$
\frac {\partial^ {2} u}{\partial x \partial y} = \frac {\partial^ {2} v}{\partial^ {2} y}, \quad \frac {\partial^ {2} u}{\partial y \partial x} = - \frac {\partial^ {2} v}{\partial^ {2} x} 。
$$

由于 $\frac{\partial^2u}{\partial x\partial y} = \frac{\partial^2u}{\partial y\partial x}$ ，因此

$$
\frac {\partial^ {2} v}{\partial^ {2} x} + \frac {\partial^ {2} v}{\partial^ {2} y} = \frac {\partial^ {2} u}{\partial x \partial y} - \frac {\partial^ {2} u}{\partial y \partial x} = 0,
$$

即v是区域D内的调和函数。同理，也可证得u是区域D内的调和函数。

若 $v$ 是 $u$ 的共轭调和函数，则 $u, v$ 也满足Cauchy-Riemann方程，由此可得函数解析的另一个充要条件。

推论1.1 函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ 在区域 $D$ 内解析等价于：在区域 $D$ 内，虚部 $v(x, y)$ 是实部 $u(x, y)$ 的共轭调和函数。

由于共轭调和函数不是相互的，若 $u, v$ 不是常数的话，则 $f(z) = u + \mathrm{i}v$ 解析可推出 $\overline{f(z)}$ 必不解析。该点留作练习请读者完成证明。

根据推论1.1, 若知道了解析函数的实部或虚部, 便可根据Cauchy-Riemann方程求出另一个来, 从而解出该解析函数。下面通过例子来介绍两种求解方法: 偏积分法和曲线积分法。

例 1.13 验证 $u(x,y)=x^{3}-3xy^{2}$ 是调和函数，并求以 $u(x,y)$ 为实部的解析函数 $f(z)$ ，使之满足 $f(0)=i$ 。

解：因为

$$
\frac {\partial u}{\partial x} = 3 x ^ {2} - 3 y ^ {2}, \quad \frac {\partial u}{\partial y} = - 6 x y,
$$

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} = 6 x, \quad \frac {\partial^ {2} u}{\partial y ^ {2}} = - 6 x,
$$

所以

$$
\frac {\partial^ {2} u}{\partial x ^ {2}} + \frac {\partial^ {2} u}{\partial y ^ {2}} = 6 x - 6 x = 0 。
$$

而 $u(x,y)$ 的二阶连续偏导数存在，因此 $u(x,y)$ 是调和函数。

由于

$$
\frac {\partial v}{\partial y} = \frac {\partial u}{\partial x} = 3 x ^ {2} - 3 y ^ {2},
$$

根据偏积分的知识，可知

$$
v (x, y) = \int (3 x ^ {2} - 3 y ^ {2}) \mathrm{d} y = 3 x ^ {2} y - y ^ {3} + \varphi (x),
$$

于是

$$
\frac {\partial v}{\partial x} = 6 x y + \varphi^ {\prime} (x) = - \frac {\partial u}{\partial y} = 6 x y,
$$

推出 $\varphi'(x) = 0$ ，即 $\varphi(x) = c$ ，因此

$$
v (x, y) = 3 x ^ {2} y - y ^ {3} + c,
$$

其中 $c$ 为任意实常数，因而得

$$
f (z) = x ^ {3} - 3 x y ^ {2} + \mathrm{i} (3 x ^ {2} y - y ^ {3} + c),
$$

又由已知条件 $f(0) = \mathrm{i}$ ，令 $x = y = 0$ ，代入上式，可求出 $c = 1$ ，因此

$$
f (z) = z ^ {3} + \mathrm{i} \quad (z = x + \mathrm{i} y) 。
$$

上述方法即偏积分法，下面介绍曲线积分法。由Cauchy-Riemann方程可知，函数 $u(x,y)$ 决定了函数 $v(x,y)$ 的全微分，即

$$
\mathrm{d} v = \frac {\partial v}{\partial x} \mathrm{d} x + \frac {\partial v}{\partial y} \mathrm{d} y = - \frac {\partial u}{\partial y} \mathrm{d} x + \frac {\partial u}{\partial x} \mathrm{d} y 。
$$

根据高等数学的知识，当 $D$ 为单连通区域时，上式右端的积分与路径是无关的，而 $v(x,y)$ 可表示为

$$
v (x, y) = \int_ {(x _ {0}, y _ {0})} ^ {(x, y)} - \frac {\partial u}{\partial y} \mathrm{d} x + \frac {\partial u}{\partial x} \mathrm{d} y + c,
$$

其中 $(x_{0},y_{0})$ 为D内任一点，c为任意常数。

类似地，也可以从 $v(x,y)$ 求出 $u(x,y)$ 的表示为：

$$
u (x, y) = \int_ {(x _ {0}, y _ {0})} ^ {(x, y)} \frac {\partial v}{\partial y} \mathrm{d} x - \frac {\partial v}{\partial x} \mathrm{d} y + c,
$$

其中 $(x_{0},y_{0})$ 为D内任一点，c为任意常数。

例1.14 求解析函数 $f(z) = u + \mathrm{i}v$ ，已知 $u = x^{2} - y^{2} + xy$ ， $f(\mathrm{i}) = -1 + \mathrm{i}$ 。

解：容易验证 $u = x^{2} - y^{2} + xy$ 为全平面的调和函数，则

$$
\frac {\partial v}{\partial x} = - \frac {\partial u}{\partial y} = 2 y - x, \quad \frac {\partial v}{\partial y} = \frac {\partial u}{\partial x} = 2 x + y 。
$$

根据曲线积分公式可得

$$
\begin{array}{r l} v (x, y) & = \int_ {(0, 0)} ^ {(x, y)} (2 y - x) \mathrm{d} x + (2 x + y) \mathrm{d} y + c \\ & = \int_ {0} ^ {x} (- x) \mathrm{d} x + \int_ {0} ^ {y} (2 x + y) \mathrm{d} y + c \\ & = - \frac {1}{2} x ^ {2} + 2 x y + \frac {1}{2} y ^ {2} + c. \end{array}
$$

所以

$$
f (z) = x ^ {2} - y ^ {2} + x y + \mathrm{i} (- \frac {1}{2} x ^ {2} + 2 x y + \frac {1}{2} y ^ {2} + c) 。
$$

又由已知条件 $f(\mathrm{i}) = -1 + \mathrm{i}$ ，令 $x = 0, y = 1$ ，代入上式，可求出 $c = \frac{1}{2}$ ，因此

$$
\begin{array}{r l} & {f (z) = (x + \mathrm{i} y) ^ {2} - \frac {\mathrm{i}}{2} (x + \mathrm{i} y) ^ {2} + \frac {\mathrm{i}}{2}} \\ & {\qquad = (1 - \frac {\mathrm{i}}{2}) z ^ {2} + \frac {\mathrm{i}}{2}.} \end{array}
$$

## 1.5 基本初等函数

与初等实变函数一样，初等复变函数也是一种最简单、最基本且常用的函数类，在复变函数论中有很大的应用性。初等数学曾用初等方法（几何的、代数的）讨论过初等函数，揭示了它们的一些性质；在高等数学里也曾用分析的方法讨论过，并得到许多新的有用的重要性质。但是，当时受实数范围的限制，看不到它们的“全貌”。现在，当我们把初等函数推广到复数域时，我们将看到它们更多的重要性质。如指数函数的周期性，对数函数的多值性，正弦和余弦函数的无界性，特别是多值函数的本质，在这里才能得到圆满阐述和充分揭示。

## 1.5.1 指数函数

定义1.8 对于复数 $z = x + \mathrm{i}y$ ，称

$$
\omega = \mathrm{e} ^ {z} = \exp (z) = \mathrm{e} ^ {x} (\cos y + \mathrm{i} \sin y)
$$

为复变量z的指数函数（exponential function）。

当 $y = 0$ 时， $\mathrm{e}^z = \mathrm{e}^x$ ，可见，复变量的指数函数 $\mathrm{e}^z$ 实际上是实变量的指数函数 $\mathrm{e}^x$ 的推广。

由此，对于任意的实数 $y \in \mathbb{R}$ 有

$$
\mathrm{e} ^ {\mathrm{i} y} = \cos y + \mathrm{i} \sin y 。\tag{1.9}
$$

该式称为Euler公式。指数函数的定义域为全体复数空间，实部和虚部分别为

$$
\operatorname{Re} \left(\mathrm{e} ^ {z}\right) = \mathrm{e} ^ {x} \cos y, \operatorname{Im} \left(\mathrm{e} ^ {z}\right) = \mathrm{e} ^ {x} \sin y,
$$

模和辐角分别为

$$
\left| \mathrm{e} ^ {z} \right| = \mathrm{e} ^ {x}, \operatorname{Arg} (\mathrm{e} ^ {z}) = y + 2 k \pi , k \in \mathbb {Z} 。
$$

对任意 $z \in \mathbb{C}$ ，令 $u(x, y) = \mathrm{e}^x \cos y$ ， $v(x, y) = \mathrm{e}^x \sin y$ ，直接计算可知

$$
\frac {\partial u}{\partial x} = \mathrm{e} ^ {x} \cos y = \frac {\partial v}{\partial y}, \quad \frac {\partial u}{\partial y} = - \mathrm{e} ^ {x} \sin y = - \frac {\partial v}{\partial x},
$$

即 $u, v$ 满足Cauchy-Riemann方程。又因 $u, v$ 具有连续的一阶偏导，所以指数函数 $f(z) = \mathrm{e}^z$ 在整个复平面上处处连续，处处可导，处处解析，且 $\omega' = \mathrm{e}^z = \omega$ 。

指数函数从实数域拓广到复数域后，性质是否有变化？这正是我们所关心的。设 $z_{1} = x_{1} + \mathrm{i}y_{1}, z_{2} = x_{2} + \mathrm{i}y_{2}$ ，则

$$
\begin{array}{r l} \mathrm{e} ^ {z _ {1}} \mathrm{e} ^ {z _ {2}} & = \mathrm{e} ^ {x _ {1}} (\cos y _ {1} + \mathrm{i} \sin y _ {1}) \mathrm{e} ^ {x _ {2}} (\cos y _ {2} + \mathrm{i} \sin y _ {2}) \\ & = \mathrm{e} ^ {x _ {1} + x _ {2}} [ \cos (y _ {1} + y _ {2}) + \mathrm{i} \sin (y _ {1} + y _ {2}) ] \\ & = \mathrm{e} ^ {z _ {1} + z _ {2}}. \end{array}
$$

此外，由于

$$
\lim _ { \begin{array}{c} {{x \to + \infty}} \\ {{y \to 0}} \end{array} } | \mathrm{e} ^ {z} | \neq \lim _ { \begin{array}{c} {{x \to - \infty}} \\ {{y \to 0}} \end{array} } | \mathrm{e} ^ {z} | \quad \text {或} \quad \lim _ { \begin{array}{c} {{x \to \infty}} \\ {{z = x > 0}} \end{array} } | \mathrm{e} ^ {z} | \neq \lim _ { \begin{array}{c} {{x \to \infty}} \\ {{z = x <   0}} \end{array} } | \mathrm{e} ^ {z} |,
$$

因此极限 $\lim_{z\to \infty}\mathrm{e}^z$ 不存在。

由Euler公式(1.9)，对任意 $k\in Z$ ，都有

$$
\mathrm{e} ^ {\mathrm{i} 2 k \pi} = \cos (2 k \pi) + \mathrm{i} \sin (2 k \pi) = 1,
$$

则由 $\mathrm{e}^{z_1}\mathrm{e}^{z_2} = \mathrm{e}^{z_1 + z_2}$ ，可得

$$
\mathrm{e} ^ {z} \mathrm{e} ^ {\mathrm{i} 2 k \pi} = \mathrm{e} ^ {z + \mathrm{i} 2 k \pi} = \mathrm{e} ^ {z} \cdot 1 = \mathrm{e} ^ {z} 。
$$

可见，指数函数 $e^{z}$ 是以 $2k\pi i(k\in\mathbb{Z})$ 为周期的周期函数。这个性质是复变函数的指数函数所特有的。

例 1.15 计算： $(1)\mathrm{e}^{2+\mathrm{i}\pi/2}$ ; $(2)\mathrm{e}^{\mathrm{i}\pi}$ 。

解：(1) $e^{2+i\pi/2}=e^{2}(\cos\frac{\pi}{2}+i\sin\frac{\pi}{2})=ie^{2}$ 。

(2) $e^{i\pi}=(\cos\pi+i\sin\pi)=-1$ 。 

该式将两个最重要的无理数 $\pi$ 和e、实数单位1、虚数单位i和对立符号融为一体，实为数学学科中最深刻而动人的方程。

## 1.5.2 对数函数

在复变函数里，对数函数仍旧被看成是指数函数的反函数，因此，对数函数仍然是通过指数函数来定义的。

定义1.9 满足方程 $\mathrm{e}^{\omega} = z$ 的函数 $\omega = f(z)$ ，称为复变量 $z$ 的对数函数，记作 $\omega = \ln z$ 。

令 $z = r\mathrm{e}^{\mathrm{i}\theta},\omega = u + \mathrm{i}v$ ，则 $\mathrm{e}^{\omega} = z$ 可写成

$$
\mathrm{e} ^ {u} (\cos v + \mathrm{i} \sin v) = r (\cos \theta + \mathrm{i} \sin \theta),
$$

根据复数相等的原理有

$$
\left\{ \begin{array}{l} u = \ln r = \ln | z | \\ v = \theta + 2 k \pi = \operatorname{Arg} z, k \in \mathbb {Z} \end{array} \right. ^ {\circ}
$$

因此

$$
\omega = \ln | z | + \mathrm{i} \operatorname{Arg} z = \ln | z | + \mathrm{i} (\arg z + 2 k \pi), k \in \mathbb {Z} _ {\circ}
$$

根据辐角 $\operatorname{Arg} z$ 的无穷多性，可知复变函数的指数函数具有无穷多值。每个取值都叫做对数函数 $f(z) = \ln z$ 的一个分支。当 $z = x > 0$ 时，有 $\ln z = \ln x$ ，这就是实变函数的对数函数。取

$$
\ln z = \ln | z | + \mathrm{i} \arg z,
$$

称它为对数函数 $f(z)=\ln z$ 的主值。因此又有

$$
\mathrm{Ln} z = \ln z + 2 k \pi \mathrm{i}, k \in \mathbb {Z} 。
$$

就主值 $\omega = \ln z$ 而言，因为它是指数函数 $f(z) = \mathrm{e}^z$ 在 $(- \pi, \pi]$ 内的唯一反函数，则根据反函数的求导法则有

$$
\frac {\mathrm{d} (\ln z)}{\mathrm{d} z} = \frac {1}{\mathrm{d} \left(\mathrm{e} ^ {\omega}\right) / \mathrm{d} \omega} = \frac {1}{z} 。
$$

因为arg z在原点和负实轴是不解析的（这是因为在原点和负实轴，z的主幅角不唯一），所以主值 $\omega=\ln z$ 在原点和负实轴都是不解析的。同理可知，Ln z的任一分支都是指数函数 $f(z)=\mathrm{e}^{z}$ 在 $(2k\pi-\pi,2k\pi+\pi](k\in\mathbb{Z})$ 内的唯一反函数，因此都有 $(\mathrm{Ln}z)^{\prime}=\frac{1}{z}$ ，且Ln z除了在原点和负实轴外都是解析的。

不难验证，以下式子仍旧成立：

$$
\mathrm{Ln} (z _ {1} z _ {2}) = \mathrm{Ln}   z _ {1} + \mathrm{Ln}   z _ {2}, \quad \mathrm{Ln}   \frac {z _ {1}}{z _ {2}} = \mathrm{Ln}   z _ {1} - \mathrm{Ln}   z _ {2}.\tag{1.10}
$$

需要注意的是，以上两式左右都是无穷多值的，所以它们的相等关系应该看成集合与集合的相等。值得注意的是，对于复变函数的对数，以下两个等式

$$
\mathrm{Ln} z ^ {n} = n \mathrm{Ln} z, \mathrm{Ln} \sqrt [ n ]{z} = \frac {1}{n} \mathrm{Ln} z
$$

不一定成立，例如： $z = 1 + \mathrm{i}, n = 2$ 时，有

$$
\mathrm{Ln} z ^ {2} = \mathrm{Ln} 2 \mathrm{i} \neq 2 \mathrm{Ln} (1 + \mathrm{i}) 。
$$

例 1.16 计算: (1) $\mathrm{Ln}(2 + \mathrm{i})$ ; (2) $\mathrm{Ln} \mathrm{i}$ 。

解：(1) 原式 $= \frac{1}{2} \ln 5 + \mathrm{i}(\arctan \frac{1}{2} + 2k\pi), k \in \mathbb{Z}$ ;

(2) 原式 $= \mathrm{i}\left(\frac{\pi}{2} + 2k\pi\right), k \in \mathbb{Z}$ 。

根据指数函数，可定义复变量 $z$ 的双曲正弦函数、双曲余弦函数、双曲正切函数、双曲余切函数分别为：

$$
\begin{array}{l l} \operatorname{sh} z = \frac {\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}}{2}, & \operatorname{ch} z = \frac {\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}}{2}, \\ \operatorname{th} z = \frac {\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}}{\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}}, & \operatorname{cth} z = \frac {\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}}{\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}}. \end{array}
$$

由指数函数的单值性可知，双曲函数都是单值的。另外，由指数函数的解析性可知，双曲正弦函数、双曲余弦函数、双曲正切函数都是全平面的解析函数，双曲余切函数除了在零点 $z = 0$ 处外都解析，点 $z = 0$ 是它的奇点。而且

$$
\begin{array}{l l} \mathrm{sh} ^ {\prime} z = \mathrm{ch}   z, & \mathrm{ch} ^ {\prime} z = \mathrm{sh}   z, \\ \mathrm{th} ^ {\prime} z = \frac {4}{(\mathrm{e} ^ {z} + \mathrm{e} ^ {- z}) ^ {2}}, & \mathrm{cth} ^ {\prime} z = \frac {- 4}{(\mathrm{e} ^ {z} - \mathrm{e} ^ {- z}) ^ {2}}. \end{array}
$$

由指数函数的周期性可知，双曲函数都是周期函数，并且双曲正弦函数和双曲余弦函数以 $2k\pi \mathrm{i}(k\in \mathbb{Z})$ 为周期，双曲正切函数和双曲余切函数以 $k\pi \mathrm{i}(k\in \mathbb{Z})$ 为周期。双曲余弦函数是偶数函数，双曲正弦函数、双曲正切函数和双曲余切函数都是奇函数。

根据对数函数，还可定义双曲函数的反函数。反双曲正弦函数为

$$
\operatorname{Arsh} z = \mathrm{Ln} (z + \sqrt {z ^ {2} + 1}),
$$

反双曲余弦函数为

$$
\operatorname{Arch} z = \mathrm{Ln} (z + \sqrt {z ^ {2} - 1}),
$$

反双曲正切函数为

$$
\operatorname{Arth} z = \frac {1}{2} \ln \frac {1 + z}{1 - z},
$$

反双曲余切函数为

$$
\operatorname{Arcth} z = \frac {1}{2} \ln \frac {z + 1}{z - 1} 。
$$

双曲函数的周期性决定了它们的反函数的多值性。

## 1.5.3 幂函数

定义1.10 函数 $\omega = z^{a} = \mathrm{e}^{a\ln z}$ 称为复变量 $z$ 的幂函数，且 $z \neq 0, a \in \mathbb{C}$ 。

幂函数的求解稍微复杂一点。假设 $z = r(\cos \theta + \mathrm{i}\sin \theta)$ ，对于指数 $a$ 的不同取值，必须分情况讨论。当 $a = 0$ 时，

$$
z ^ {0} = \mathrm{e} ^ {0 \operatorname{Ln} z} = \mathrm{e} ^ {0} = 1;
$$

当 $a > 0$ 时，规定

$$
0 ^ {a} = 0, 0 ^ {- a} = \infty ;
$$

当 $a = n\in \mathbb{N}$ 时，

$$
z ^ {n} = r ^ {n} (\cos n \theta + \mathrm{i} \sin n \theta)
$$

是单值函数；当 $a = \frac{q}{p} \in \mathbb{Q}, p \in \mathbb{N}, q \in \mathbb{Z}$ 时，

$$
z ^ {\frac {q}{p}} = [ r ^ {q} (\cos q \theta + \mathrm{i} \sin q \theta) ] ^ {\frac {1}{p}},
$$

则

$$
\omega = r ^ {\frac {q}{p}} \left(\cos \frac {q \theta + 2 k \pi}{p} + \mathrm{i} \sin \frac {q \theta + 2 k \pi}{p}\right), k \in \mathbb {Z} 。
$$

从而可知 $\omega$ 有 $p$ 个不同的值。当 $a \in \mathbb{C} \setminus \mathbb{Q}$ 时，根据定义1.10，有

$$
z ^ {a} = \mathrm{e} ^ {a \ln r} \mathrm{e} ^ {\mathrm{i} (a \arg z + 2 a k \pi)}, k = 1, 2, \dots , p - 1 。
$$

因为 $a$ 为无理数或者是有虚数存在的复数，所以 $\mathrm{i}2ak\pi$ 不可能成为指数函数的周期，即这时 $\omega$ 有无穷多个不同的值。

根据对数函数的解析性，由于Ln z除了在原点和负实轴外都是解析的，而指数函数是在全平面解析的，所以幂函数 $z^{a}$ 除了在原点和负实轴外都是解析的，且

$$
(z ^ {a}) ^ {\prime} = \left(\mathrm{e} ^ {a \operatorname{Ln} z}\right) ^ {\prime} = \mathrm{e} ^ {a \operatorname{Ln} z} \cdot (a \operatorname{Ln} z) ^ {\prime} = a z ^ {a} \cdot \frac {1}{z} = a z ^ {a - 1} 。
$$

有关幂函数的计算法则，需要注意的是，等式

$$
(a ^ {b}) ^ {c} = a ^ {b c}
$$

不一定成立。例如取 $a = 1 + \mathrm{i}, b = 2, c = \frac{1}{2}$ ，则有

$$
a ^ {b c} = (1 + \mathrm{i}) ^ {\frac {1}{2} \cdot 2} = 1 + \mathrm{i},
$$

$$
(a ^ {b}) ^ {c} = [ (1 + \mathrm{i}) ^ {2} ] ^ {\frac {1}{2}} = (2 \mathrm{i}) ^ {\frac {1}{2}} = 1 + \mathrm{i} \text {或} - 1 - \mathrm{i} 。
$$

例 1.17 计算：(1) $i^{i}$ ; (2) $2^{1+i}$ ; (3) $(1+i)^{\frac{2}{3}}$ 。

解：(1) 原式 $= \mathrm{e}^{\mathrm{i}\mathrm{Ln}\mathrm{i}} = \mathrm{e}^{2k\pi - \frac{\pi}{2}}, k \in \mathbb{Z}$ 。

(2) 原式 $= 2 \cdot 2^{\mathrm{i}} = 2\mathrm{e}^{\mathrm{i}\ln 2} = 2(\cos \ln 2 + \mathrm{i}\sin \ln 2)$ 。

(3) 原式 $= \mathrm{e}^{\frac{2}{3} [\ln \sqrt{2} + \mathrm{i}(\frac{\pi}{4} + 2k\pi)]} = 2^{\sqrt[3]{2}}\mathrm{e}^{\mathrm{i}(\frac{\pi}{6} + \frac{4}{3} k\pi)}, k = 0,1,2.$ 

## 1.5.4 三角函数与反三角函数

根据Euler公式(1.9)，可得

$$
\mathrm{e} ^ {\mathrm{i} x} = \cos x + \mathrm{i} \sin x, \quad \mathrm{e} ^ {- \mathrm{i} x} = \cos x - \mathrm{i} \sin x
$$

则有

$$
\cos x = \frac {\mathrm{e} ^ {\mathrm{i} x} + \mathrm{e} ^ {- \mathrm{i} x}}{2}, \quad \sin x = \frac {\mathrm{e} ^ {\mathrm{i} x} - \mathrm{e} ^ {- \mathrm{i} x}}{2 \mathrm{i}} 。\tag{1.11}
$$

用复变量z取代上述两式中的实变量x，可得如下定义。

定义 1.11 复变量 z 的余弦函数和正弦函数分别定义为:

$$
\cos z = \frac {\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}}{2}, \quad \sin z = \frac {\mathrm{e} ^ {\mathrm{i} z} - \mathrm{e} ^ {- \mathrm{i} z}}{2 \mathrm{i}} 。\tag{1.12}
$$

因为指数函数是单值的，所以余弦函数和正弦函数都是单值的。

由于指数函数 $e^{iz}$ 和 $e^{-iz}$ 都在全平面解析，所以余弦函数和正弦函数都是在全平面解析的，且

$$
\begin{array}{l} \cos^ {\prime} z = \frac {\mathrm{i} \mathrm{e} ^ {\mathrm{i} z} - \mathrm{i} \mathrm{e} ^ {- \mathrm{i} z}}{2} = - \frac {\mathrm{e} ^ {\mathrm{i} z} - \mathrm{e} ^ {- \mathrm{i} z}}{2 \mathrm{i}} = - \sin z, \\ \sin^ {\prime} z = \frac {\mathrm{i} \mathrm{e} ^ {\mathrm{i} z} + \mathrm{i} \mathrm{e} ^ {- \mathrm{i} z}}{2 \mathrm{i}} = \frac {\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}}{2} = \cos z. \end{array}
$$

又因为对任意 $k \in \mathbb{Z}$ ，都有

$$
\begin{array}{r l} \cos (z + 2 k \pi) & = \frac {\mathrm{e} ^ {\mathrm{i} (z + 2 k \pi)} + \mathrm{e} ^ {- \mathrm{i} (z + 2 k \pi)}}{2} \\ & = \frac {\mathrm{e} ^ {\mathrm{i} z} + \mathrm{e} ^ {- \mathrm{i} z}}{2} = \cos z, \end{array}
$$

$$
\begin{array}{r l} \sin (z + 2 k \pi) & = \frac {\mathrm{e} ^ {\mathrm{i} (z + 2 k \pi)} - \mathrm{e} ^ {- \mathrm{i} (z + 2 k \pi)}}{2 \mathrm{i}} \\ & = \frac {\mathrm{e} ^ {\mathrm{i} z} - \mathrm{e} ^ {- \mathrm{i} z}}{2 \mathrm{i}} = \sin z. \end{array}
$$

所以余弦函数和正弦函数都是以 $2k\pi(k\in\mathbb{Z})$ 为周期的周期函数。

此外，不难证明， $\cos (-z) = \cos z$ ，即余弦函数是偶函数；而 $\sin (-z) = -\sin z$ ，即正弦函数是奇函数。对 $\forall z_1, z_2 \in \mathbb{C}$ ，有

$$
\begin{array}{l} \cos (z _ {1} \pm z _ {2}) = \cos z _ {1} \cos z _ {2} \mp \sin z _ {1} \sin z _ {2}, \\ \sin (z _ {1} \pm z _ {2}) = \sin z _ {1} \cos z _ {2} \pm \cos z _ {1} \sin z _ {2}. \end{array}
$$

从定义也直接可得证

$$
\sin^ {2} z + \cos^ {2} z = 1 。
$$

但是值得注意的是， $\sin^2 z, \cos^2 z$ 并非总是非负的。如

$$
\begin{array}{r} \sin^ {2} (- 3 \mathrm{i}) = \left[ \frac {\mathrm{e} ^ {\mathrm{i} (- 3 \mathrm{i})} - \mathrm{e} ^ {- \mathrm{i} (- 3 \mathrm{i})}}{2 \mathrm{i}} \right] ^ {2} \\ = - \frac {(\mathrm{e} ^ {3} - \mathrm{e} ^ {- 3}) ^ {2}}{4} <   0. \end{array}
$$

不但如此，它们还有可能不属于实数，如

$$
\begin{array}{r l} \cos^ {2} (1 - i) & = \left[ \frac {e ^ {i (1 - i)} + e ^ {- i (1 - i)}}{2} \right] ^ {2} \\ & = \frac {e ^ {2 + 2 i} + e ^ {- 2 - 2 i} + 2}{4} \notin \mathbb {R}. \end{array}
$$

最令人吃惊的是， $\sin z$ 和 $\cos z$ 都是无界函数，因为有

$$
\lim_{\substack{z\to \infty \\ x = 0}}|\sin z| = +\infty ,\quad \lim_{\substack{z\to \infty \\ x = 0}}|\cos z| = +\infty .
$$

正切、余切、正割和余割函数可以根据余弦和正弦函数来推导，法则和实变函数一样，即

$$
\begin{array}{l l} \tan z = \frac {\sin z}{\cos z}, & \cot z = \frac {\cos z}{\sin z}, \\ \sec z = \frac {1}{\cos z}, & \csc z = \frac {1}{\sin z}. \end{array}
$$

反余弦函数作为余弦函数的反函数定义如下，其他类推。

定义1.12 若 $\cos \omega = z$ ，则 $\omega$ 叫做复变量 $z$ 的反余弦函数，记为 $\omega = \operatorname{Arccos} z$ 。

因为 $z = \cos \omega = \frac{1}{2} (\mathrm{e}^{\mathrm{i}\omega} + \mathrm{e}^{-\mathrm{i}\omega})$ ，两边同乘以 $2\mathrm{e}^{\mathrm{i}\omega}$ 可得

$$
(\mathrm{e} ^ {\mathrm{i} \omega}) ^ {2} - 2 z \mathrm{e} ^ {\mathrm{i} \omega} + 1 = 0,\tag{1.13}
$$

于是有 $e^{i\omega}=z+\sqrt{z^{2}-1}$ ，再由对数函数的定义即得

$$
\omega = - \mathrm{i} \operatorname{Ln} (z + \sqrt {z ^ {2} - 1}) 。
$$

同样的方法可以求得

$$
\begin{array}{r l} & {\mathrm{Arcsin} z = - \mathrm{i} \mathrm{Ln} (z + \sqrt {1 - z ^ {2}}),} \\ & {\mathrm{Arctan} z = \frac {1}{2 \mathrm{i}} \mathrm{Ln} \frac {1 + \mathrm{i} z}{1 - \mathrm{i} z} = \frac {\mathrm{i}}{2} \mathrm{Ln} \frac {\mathrm{i} + z}{\mathrm{i} - z},} \\ & {\mathrm{Arccot} z = \frac {1}{2 \mathrm{i}} \mathrm{Ln} \frac {1 - \mathrm{i} z}{1 + \mathrm{i} z} = \frac {\mathrm{i}}{2} \mathrm{Ln} \frac {\mathrm{i} - z}{\mathrm{i} + z}.} \end{array}
$$

三角函数的周期性决定了它们反函数的多值性。

## 1.6 复积分及其计算

复变函数的不定积分概念，完全与实变函数相同，在此不再赘述，只讨论定积分。如图1.2所示，设 $C=\widetilde{AB}$ 是平面上一条光滑的简单曲线，其起点为A，终点为B，函数 $f(z)=u+iv$ 在C上有定义。设分点为

$$
A = z _ {0}, z _ {1}, z _ {2}, \dots , z _ {n} = B,
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/b423e17d59dcfa13690b443e807b5a6d0051997851dfcb005bfc78ff4fc281bf.jpg)


其中 $z_{k}=x_{k}+\mathrm{i}y_{k}(k=0,1,2,\cdots,n)$ ，在每个弧段 $\widehat{z_{k-1}z_{k}}$ 上任取一点 $\zeta_{k}=\xi_{k}+\mathrm{i}\eta_{k}$ ，作和式

图1.2 复函数的定积分

$$
\sum_ {k = 1} ^ {n} f (\zeta_ {k}) \triangle z _ {k}, \quad \triangle z _ {k} = z _ {k} - z _ {k - 1} = \triangle x _ {k} + \mathrm{i} \triangle y _ {k}.\tag{1.14}
$$

设 $\lambda = \max_{1\leq k\leq n}|\triangle z_k|$ ，当 $\lambda \to 0$ 时，若和式(1.14)的极限存在，且此极限不依赖于 $\zeta_{k}$ 的选择，也不依赖于对 $C$ 的分法，则就称此极限值为 $f(z)$ 沿曲线 $C$ 从 $A$ 到 $B$ 的定积分，记作

$$
\int_ {C} f (z) \mathrm{d} z = \lim _ {\lambda \rightarrow 0} \sum_ {k = 1} ^ {n} f (\zeta_ {k}) \triangle z _ {k} 。\tag{1.15}
$$

沿曲线 $C$ 的负向即从 $B$ 到 $A$ 的积分则记为式(1.16)中的第一式。若曲线 $C$ 是简单闭曲线，则此时的积分记为式(1.16)中的第二式：

$$
\int_ {C ^ {-}} f (z) \mathrm{d} z, \oint_ {C} f (z) \mathrm{d} z,\tag{1.16}
$$

其中曲线C的正向我们作如此规定：(1) 当C为光滑线段时，曲线的正方向总是指从起点到终点的方向；(2) 当C为单闭曲线时，这时曲线的正向是指曲线上的某点P顺此方向沿该曲线C前进时/邻近该点P的曲线所围的内部始终位于该点的左方。若它围成的区域是凸区域，则规定C的正方向为逆时针方向。积分若未声明曲线C的方向，则认定其方向为正向。

复积分虽然是一个定积分，但几何意义不再是曲线覆盖的面积，而是沿曲线的积分，相当于第二型曲线积分中已知 $\rho = f(z)$ 的求质量问题。复变函数的定积分一般不能用Newton-Liebnitz公式，除非是积分与路径无关的情形。这种情形我们将在下面积分的计算里加以阐述。

定理1.5 若 $f(z)$ 在光滑曲线 $C$ 上连续，则有

$$
\int_ {C} f (z) \mathrm{d} z = \int_ {C} (u \mathrm{d} x - v \mathrm{d} y) + \mathrm{i} \int_ {C} (v \mathrm{d} x + u \mathrm{d} y).\tag{1.17}
$$

称此公式为曲线积分公式。

证明：直接计算可知

$$
\begin{array}{r l} & {\int_ {C} f (z) \mathrm{d} z = \int_ {C} (u + \mathrm{i} v) \mathrm{d} (x + \mathrm{i} y) = \int_ {C} (u + \mathrm{i} v) \mathrm{d} x + \mathrm{i} \int_ {C} (u + \mathrm{i} v) \mathrm{d} y} \\ & {\qquad = \int_ {C} (u \mathrm{d} x - v \mathrm{d} y) + \mathrm{i} \int_ {C} (v \mathrm{d} x + u \mathrm{d} y).} \end{array}
$$

定理得证。

利用式(1.17)还可以把复积分化为普通的定积分，设曲线 $C$ 的参数方程为

$$
z (t) = x (t) + \mathrm{i} y (t), a \leq t \leq b,
$$

则有

$$
\int_ {C} f (z) \mathrm{d} z = \int_ {C} f [ z (t) ] \mathrm{d} z (t) = \int_ {a} ^ {b} f [ z (t) ] z ^ {\prime} (t) \mathrm{d} t.\tag{1.18}
$$

例1.18 计算 $\oint_{C} \frac{\mathrm{d}z}{(z - z_0)^n}$ ( $n \in \mathbb{Z}$ ), 其中 $C: |z - z_0| = r$ 。

解：如图1.3所示，设 $z = z_0 + r\mathrm{e}^{\mathrm{i}\theta}(0\leq \theta \leq 2\pi)$ ，则

$$
\begin{array}{r l} \oint_ {C} \frac {\mathrm{d} z}{(z - z _ {0}) ^ {n}} & = \int_ {0} ^ {2 \pi} \frac {\mathrm{d} (z _ {0} + r \mathrm{e} ^ {\mathrm{i} \theta})}{r ^ {n} \mathrm{e} ^ {\mathrm{i} n \theta}} \\ & = \int_ {0} ^ {2 \pi} \frac {r \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{i} \mathrm{d} \theta}{r ^ {n} \mathrm{e} ^ {\mathrm{i} n \theta}} \\ & = \int_ {0} ^ {2 \pi} r ^ {1 - n} \mathrm{e} ^ {\mathrm{i} (1 - n) \theta} \mathrm{i} \mathrm{d} \theta 。 \end{array}
$$

当 $n = 1$ 时，

$$
\int_ {0} ^ {2 \pi} r ^ {1 - n} \mathrm{e} ^ {\mathrm{i} (1 - n) \theta} \mathrm{i} \mathrm{d} \theta = \int_ {0} ^ {2 \pi} \mathrm{i} \mathrm{d} \theta = 2 \pi \mathrm{i};
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/f539c4150904c8047035e8c21ccd41fcd65106e7585872618d92c3e2133452fc.jpg)



图1.3 例1.18示意图


当 $n \neq 1$ 时，

$$
\int_ {0} ^ {2 \pi} r ^ {1 - n} \mathrm{e} ^ {\mathrm{i} (1 - n) \theta} \mathrm{i} \mathrm{d} \theta = \left. \frac {r ^ {1 - n}}{1 - n} \mathrm{e} ^ {\mathrm{i} (1 - n) \theta} \right| _ {0} ^ {2 \pi} = 0.
$$

所以，有

$$
\oint_ {C} \frac {\mathrm{d} z}{(z - z _ {0}) ^ {n}} = \left\{ \begin{array}{l l} 2 \pi \mathrm{i}, & n = 1 \\ 0, & n \neq 1 \end{array} \right. 。
$$

显然，该积分和圆心 $z_{0}$ 及半径完全无关。

函数 $f(z) = \frac{1}{(z - z_0)^n}$ 在曲线 $C$ 的内部只有一个奇点 ( $n < 0$ 时解析)，这一事实是至关重要的，因为积分和圆心 $z_0$ 及半径完全无关，所以只要函数形如

$$
f (z) = \frac {a}{b z + c} \quad (a, b, c \in \mathbb {C}),
$$

其积分都可以考虑应用以上结论。

例1.19 计算积分 $\int_{C} z^{2} \mathrm{d}z$ ，其中 $C$ 为

(1) $C_1$ : 从 $z = 0$ 到 $z = 1 + \mathrm{i}$ 的直线段;

(2) $C_2: y = x^2$ 上从 $z = 0$ 到 $z = 1 + \mathrm{i}$ 的抛物线段。

解：(1) $C_{1}$ 的参数方程为 $z(t)=(1+i)t\ (0\leq t\leq1)$ ，则

$$
\int_ {C _ {1}} z ^ {2} \mathrm{d} z = \int_ {0} ^ {1} [ (1 + \mathrm{i}) t ] ^ {2} (1 + \mathrm{i}) \mathrm{d} t = \frac {1}{3} (1 + \mathrm{i}) ^ {3} = - \frac {2}{3} (1 - \mathrm{i}).
$$

(2) $C_{2}$ 的参数方程为 $\left\{\begin{aligned}x=t\\ y=t^{2}\end{aligned}\right.$ (0≤t≤1)，则 $z(t)=t+\mathrm{i}t^{2}$ ，则

$$
\begin{array}{r l} \int_ {C _ {2}} z ^ {2} \mathrm{d} z & = \int_ {0} ^ {1} (t + \mathrm{i} t ^ {2}) ^ {2} (1 + \mathrm{i} 2 t) \mathrm{d} t \\ & = \left[ - \frac {\mathrm{i}}{3} t ^ {6} - t ^ {5} + \mathrm{i} t ^ {4} + \frac {1}{3} t ^ {3} \right] _ {0} ^ {1} = - \frac {2}{3} (1 - \mathrm{i}). \end{array}
$$

显然，例1.19的积分与路径无关，但若将被积函数 $z^{2}$ 改成 $\overline{z}$ ，则不同路径之积分不相等。到底什么样的函数的积分与路径有关，什么样的函数的积分与路径无关呢？既然复变函数的积分可以转化为实变函数线积分，因此解决复变函数积分与路径无关的问题，自然要归结为线积分与路径无关的问题。而线积分与路径无关的条件与线积分沿任一简单闭曲线的值都是零的条件相同。于是研究复积分与路径无关的问题可以归结为研究沿任一简单闭曲线为零的条件。

定理1.6 (Cauchy积分定理) 若函数 $f(z)$ 在单连通区域 $D$ 内解析, 则 $f(z)$ 在 $D$ 内沿任意一条闭曲线 $C$ 的积分等于零, 即

$$
\oint_ {C} f (z) \mathrm{d} z = 0 。\tag{1.19}
$$

证明：由于 $f(z)$ 在 $D$ 内解析，所以 $f'(z)$ 存在且连续，这当然也意味着 $u, v$ 的一阶偏导数存在且连续。这时可以利用公式(1.17)和高等数学里学过的Green公式，还有Cauchy-Riemann方程，得到

$$
\begin{array}{r l} \oint_ {C} f (z) \mathrm{d} z & = \oint_ {C} u \mathrm{d} x - v \mathrm{d} y + \mathrm{i} \oint_ {C} v \mathrm{d} x + u \mathrm{d} y \\ & = - \iint_ {G} (\frac {\partial v}{\partial x} + \frac {\partial u}{\partial y}) \mathrm{d} x \mathrm{d} y + \mathrm{i} \iint_ {G} (\frac {\partial u}{\partial x} - \frac {\partial v}{\partial y}) \mathrm{d} x \mathrm{d} y \\ & = 0. \end{array}
$$

其中 $G \subset D$ 是由闭曲线 $C$ 所围成的区域。

在导数 $f'(z)$ 连续的情况下，Cauchy定理的证明显得极为简单，若连续性未知，证明会变得很难。不过对于此定理的真实性来说，连续性的条件不是必要的。有关不带连续条件的证明，最早是由法国数学家E.Goursat（古萨）给出的，所以人们又称这个定理为Cauchy-Goursat定理。若曲线C是区域D的边界， $f(z)$ 在D内解析，在 $\overline{D}$ 上连续，则此定理依然成立。

有了Cauchy定理，则可得出以下结论。

定理1.7 若函数 $f(z)$ 在单连通区域 $D$ 内解析， $z$ 与 $z'$ 是 $D$ 内任意两点，任取此两点之间的两连线 $C_1, C_2 \subset D$ ，则有

$$
\int_ {C _ {1}} f (z) \mathrm{d} z = \int_ {C _ {2}} f (z) \mathrm{d} z,\tag{1.20}
$$

即函数 $f(z)$ 从 $z$ 到 $z'$ 的积分仅由起点 $z$ 和终点 $z'$ 确定，与路径是无关的。

证明：由于 $C_1, C_2^-$ 可构成闭合曲线 $C$ ，且在 $C$ 的内部 $f(z)$ 解析，因此

$$
\oint_ {C} f (z) \mathrm{d} z = \int_ {C _ {1}} f (z) \mathrm{d} z + \int_ {C _ {2} ^ {-}} f (z) \mathrm{d} z = 0,
$$

由此可直接推出式(1.20)。

下面把Cauchy定理推广到多连通区域上。

定理1.8 设 $C_1, C_2$ 是两条简单闭曲线，且 $C_2$ 在 $C_1$ 内部。函数 $f(z)$ 在 $C_1$ 和 $C_2$ 所围成的二连通区域 $D$ 内解析，且在 $\overline{D} = D + C_1 + C_2$ 上连续，则有

$$
\oint_ {C _ {1}} f (z) \mathrm{d} z = \oint_ {C _ {2}} f (z) \mathrm{d} z 。\tag{1.21}
$$

证明：如图1.4所示，设 $C_1 = \widetilde{AEDH}$ ， $C_2 = \widetilde{BFCG}$ ，在区域 $D$ 内作简单的光滑弧线 $\widetilde{AB}$ ， $\widetilde{CD}$ 以连接曲线 $C_1$ ， $C_2$ ，这时二连通区域 $D$ 被分成两个单连通区域，记为 $D_1$ ， $D_2$ ，其中 $D_1$ 以 $ABGCDHA$ 为边界，记做 $\partial D_1$ ； $D_2$ 以 $AEDCFBA$ 为边界，记做 $\partial D_2$ 。根据已知条件，函数 $f(z)$ 在 $\overline{D_1}$ ， $\overline{D_2}$ 上连续，且在 $D_1$ ， $D_2$ 内解析。则由Cauchy积分定理可得

$$
\oint_ {\partial D _ {1}} f (z) \mathrm{d} z = \oint_ {\partial D _ {2}} f (z) \mathrm{d} z = 0.
$$

而

$$
\begin{array}{l} \oint_ {\partial D _ {1}} = \int_ {\widetilde {A B}} + \int_ {\widetilde {B G C}} + \int_ {\widetilde {C D}} + \int_ {\widetilde {D H A}}, \\ \oint_ {\partial D _ {2}} = \int_ {\widetilde {A E D}} + \int_ {\widetilde {D C}} + \int_ {\widetilde {C F B}} + \int_ {\widetilde {B A}}, \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/29aada64d017cf1d351bfe59ef56a03b3529e8fd5c7cbe1bc5faf340a2add25b.jpg)


由于

$$
\int_ {\widetilde {A B}} + \int_ {\widetilde {B A}} = 0, \quad \int_ {\widetilde {C D}} + \int_ {\widetilde {D C}} = 0,
$$

图1.4 定理1.8示意图

综合以上各式，可得

$$
\begin{array}{r l} \oint_ {\partial D _ {1}} + \oint_ {\partial D _ {2}} & = \int_ {\widetilde {B G C}} + \int_ {\widetilde {D H A}} + \int_ {\widetilde {A E D}} + \int_ {\widetilde {C F B}} \\ & = \int_ {\widetilde {A E D}} + \int_ {\widetilde {D H A}} + \int_ {\widetilde {B G C}} + \int_ {\widetilde {C F B}} \\ & = \int_ {C _ {1}} + \int_ {C _ {2} ^ {-}} = 0. \end{array}
$$

即式(1.21)得证。

□ 

定理1.8说明，在区域内的一个解析函数沿闭曲线的积分，不因闭曲线在区域内作连续变形而改变其值。这一结论，称为闭路变形原理。由此，可以得到以下关于二连通以上多连通区域的推广。

定理 1.9 设 C 为多连通区域 D 内的一条简单闭曲线，而 $C_{1}, C_{2}, \cdots, C_{n}$ 是在 C 内部的简单闭曲线，它们互不包含也互不相交，并且以 $C_{1}, C_{2}, \cdots, C_{n}$ 为边界的区域全部包含于 D，若函数 $f(z)$ 在区域 D 内解析，则有

$$
\oint_ {C} f (z) \mathrm{d} z = \sum_ {k = 1} ^ {n} \oint_ {C _ {k}} f (z) \mathrm{d} z,\tag{1.22}
$$

其中C和 $C_{1},C_{2},\cdots,C_{n}$ 均取正方向，特别地，当n=1时，即为式(1.21)。若用Γ表示由C取正向， $C_{1},C_{2},\cdots,C_{n}$ 取负向所组成的复合闭路，则还有

$$
\oint_ {\Gamma} f (z) \mathrm{d} z = 0 。\tag{1.23}
$$

该定理被称为复合闭路原理，证明类同于定理1.8，此处略。

例1.20 计算积分： $\oint_{C} \frac{2z - 1}{z^2 - z} \mathrm{d}z, C: |z| = 2$ 。

解：因为 $C:|z| = 2$ 是包含0和1这两个奇点的简单闭曲线，且

$$
\frac {2 z - 1}{z ^ {2} - z} = \frac {2 z}{z (z - 1)} - \frac {1}{z (z - 1)} = \frac {1}{z - 1} + \frac {1}{z} 。\tag{1.24}
$$

在C的内部作两条简单闭曲线

$$
C _ {1}: | z | = r _ {1}, C _ {2}: | z - 1 | = r _ {2}, r _ {1} + r _ {2} <   1,
$$

显然， $C_1, C_2$ 都在 $C$ 的内部且互不包含也互不相交，则根据复合闭路定理，再结合式(1.24)则有

$$
\begin{array}{r l} \oint_ {C} \frac {2 z - 1}{z ^ {2} - z} \mathrm{d} z & = \int_ {C _ {1}} \frac {2 z - 1}{z ^ {2} - z} \mathrm{d} z + \int_ {C _ {2}} \frac {2 z - 1}{z ^ {2} - z} \mathrm{d} z \\ & = \int_ {C _ {1}} \left(\frac {1}{z - 1} + \frac {1}{z}\right) \mathrm{d} z + \int_ {C _ {2}} \left(\frac {1}{z - 1} + \frac {1}{z}\right) \mathrm{d} z \\ & = 2 \pi \mathrm{i} + 0 + 2 \pi \mathrm{i} + 0 = 4 \pi \mathrm{i}. \end{array}
$$

Cauchy定理实际已给出了积分与路径无关的充分条件，也就是说，若函数 $f(z)$ 在单连通区域D内解析，则沿区域D的简单曲线C的积分只与C的起点 $z_{0}$ 和终点z有关，而与C的路径无关。

定理1.10 设函数 $f(z)$ 在单连通区域 $D$ 内解析， $F(z)$ 为 $f(z)$ 的一个原函数，则

$$
\int_ {z _ {0}} ^ {z _ {1}} f (z) \mathrm{d} z = F (z _ {1}) - F (z _ {0}),\tag{1.25}
$$

其中 $z_{0},z_{1}\in D$ 。

证明：由于 $F(z)$ 是函数 $f(z)$ 的一个原函数，则存在一个常数 $c \in \mathbb{C}$ ，使得

$$
\int_ {z _ {0}} ^ {z} f (z) \mathrm{d} z = F (z) + c _ {\circ}\tag{1.26}
$$

当 $z = z_0$ 时，推出 $F(z_0) + c = 0$ 即常数 $c = -F(z_0)$ 。在式(1.26)中再取 $z = z_1$ 把 $c = -F(z_0)$ 代入则得到式(1.25)。

有了公式(1.25)，计算复积分就方便多了，高等数学中求积分的那套方法就可以移植过来。

定理1.11 设 $f(z)$ 在简单闭曲线 $C$ 所围成的区域 $D$ 内解析，在 $\overline{D} = D \cup C$ 上连续，则对任意 $z_0 \in D$ 都有

$$
\oint_ {C} \frac {f (z)}{z - z _ {0}} \mathrm{d} z = 2 \pi \mathrm{i} f (z _ {0}) 。\tag{1.27}
$$

该式称为Cauchy积分公式。

证明：由于 $f(z)$ 在简单闭曲线 $C$ 所围成的区域 $D$ 内解析，则 $z_0$ 为唯一奇点。绕奇点 $z_0$ 作一圆周曲线 $C_\rho : |z - z_0| = \rho$ ，且 $C_\rho$ 在 $C$ 的内部，则根据定理1.8，有

$$
\begin{array}{r l} \oint_ {C} \frac {f (z)}{z - z _ {0}} \mathrm{d} z & = \oint_ {C _ {\rho}} \frac {f (z)}{z - z _ {0}} \mathrm{d} z \\ & = \oint_ {C _ {\rho}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} \mathrm{d} z + f (z _ {0}) \oint_ {C _ {\rho}} \frac {1}{z - z _ {0}} \mathrm{d} z \\ & = 2 \pi \mathrm{i} f (z _ {0}) + \oint_ {C _ {\rho}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} \mathrm{d} z. \end{array}
$$

因为当 $\rho \to 0$ 时，对任意属于 $C_{\rho}$ 的点都有

$$
\lim _ {\rho \rightarrow 0} \frac {f (z) - f (z _ {0})}{z - z _ {0}} = \lim _ {z \rightarrow z _ {0}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} = f ^ {\prime} (z _ {0}),
$$

所以对 $\forall \varepsilon > 0$ ，当 $\rho \to 0$ 时，都有

$$
\begin{array}{r l} | f (z) - f (z _ {0}) | & = | z - z _ {0} | | f ^ {\prime} (z _ {0}) | + \mathrm{o} (\rho) \\ & = \rho | f ^ {\prime} (z _ {0}) | + \mathrm{o} (\rho) <   \varepsilon_ {\circ} \end{array}
$$

因此

$$
\begin{array}{r l} \lim _ {\rho \to 0} \left| \oint_ {C _ {\rho}} \frac {f (z) - f (z _ {0})}{z - z _ {0}} \mathrm{d} z \right| & \leq \lim _ {\rho \to 0} \oint_ {C _ {\rho}} \left| \frac {f (z) - f (z _ {0})}{z - z _ {0}} \right| \mathrm{d} s \\ & \leq \lim _ {\rho \to 0} \frac {\varepsilon}{\rho} 2 \pi \rho = 2 \pi \varepsilon . \end{array}
$$

因为 $\varepsilon > 0$ 是任意小的，结合以上论证则可得

$$
\oint_ {C} \frac {f (z)}{z - z _ {0}} \mathrm{d} z = \lim _ {\rho \rightarrow 0} \oint_ {C _ {\rho}} \frac {f (z)}{z - z _ {0}} \mathrm{d} z = 2 \pi \mathrm{i} f (z _ {0}) 。
$$

因此，定理得证。

公式(1.27)说明：若一个函数在简单闭曲线C的内部解析，在C上连续，则函数在C内部的值完全可由C上的值确定。它不仅提供了计算某些复变函数沿简单闭曲线积分的一种方法，而且还可以帮助我们研究解析函数的许多重要性质。

## 1.7 幂级数及其展开

本节将用级数的方法研究解析函数的性质，重点是讨论幂级数和由正、负整次幂项组成的Laurent级数，并围绕如何将解析函数展开成幂级数或Laurent级数这一中心内容进行。这两类级数在解决各种实际问题中有着广泛的应用，它既是研究零点、奇点（特别是极点）的有力工具，也是微分方程中幂级数的理论基础。但有关级数之收敛半径、收敛区域等基本问题，由于完全类似于高等数学中的讨论，在此不再赘述。

当 $|z| < 1$ 时，有

$$
{\frac {1}{1 - z}} = 1 + z + z ^ {2} + \dots + z ^ {n} + \dots 。
$$

根据这个幂级数展开式，若 $|g(z)|<1$ ，则

$$
\begin{array}{l} \frac {1}{1 - g (z)} = 1 + g (z) + g ^ {2} (z) + \dots + g ^ {n} (z) + \dots , \\ \frac {1}{1 + g (z)} = 1 - g (z) + g ^ {2} (z) + \dots + (- 1) ^ {n} g ^ {n} (z) + \dots . \end{array}\tag{1.28}
$$

若可以把函数 $f(z)$ 化成多项式分式的形式，则可以在相应区域内利用式(1.28)将之展开成幂级数。如，由于

$$
{\frac {z}{(z - 1) (z + 1)}} = {\frac {1}{2}} \left[ {\frac {1}{z - 1}} + {\frac {1}{z + 1}} \right] = {\frac {1}{2}} \left[ {\frac {1}{z + 1}} - {\frac {1}{1 - z}} \right],
$$

若要将其在 $z_0 = 2$ 点展开，则分别计算可知

$$
\begin{array}{l} \frac {1}{z + 1} = \frac {1}{3 + (z - 2)} = \frac {1}{3} \cdot \frac {1}{1 - \frac {2 - z}{3}} = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {(z - 2) ^ {n}}{3 ^ {n + 1}}, \\ \frac {1}{1 - z} = - \frac {1}{1 - (2 - z)} = - \sum_ {n = 0} ^ {+ \infty} (2 - z) ^ {n} = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n + 1} (z - 2) ^ {n}. \end{array}
$$

其中第一式的收敛域为 $|z - 2| < 3$ ，第二式的收敛域为 $|z - 2| < 1$ ，所以在两个收敛域的交集 $|z - 2| < 1$ 内，有

$$
\begin{array}{r l} \frac {z}{(z - 1) (z + 1)} & = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {(z - 2) ^ {n}}{3 ^ {n + 1}} + \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n + 1} (z - 2) ^ {n} \\ & = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n + 1} (1 - \frac {1}{3 ^ {n + 1}}) (z - 2) ^ {n}. \end{array}
$$

关于一般的函数 $f(z) = \frac{1}{a + bz}$ ，要展开为形如 $\sum_{n=0}^{+\infty} c_n (z - z_0)^n$ 的幂级数，可以给出一个通式，即

$$
\begin{array}{r l} f (z) & = \frac {1}{a + b z} = \frac {1}{a + b z _ {0}} \cdot \frac {1}{1 - \frac {b}{a + b z _ {0}} (z _ {0} - z)} \\ & = \frac {1}{a + b z _ {0}} \sum_ {n = 0} ^ {+ \infty} \left[ \frac {b}{a + b z _ {0}} (z _ {0} - z) \right] ^ {n} \\ & = \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n} b}{(a + b z _ {0}) ^ {n + 1}} (z - z _ {0}) ^ {n}. \end{array}\tag{1.29}
$$

其中收敛域为 $\left|\frac{b}{a + bz_0} (z_0 - z)\right| < 1$ ，即 $|z - z_0| < \left|\frac{a + bz_0}{b}\right|$ 。

幂级数

$$
f (z) = \sum_ {n = 0} ^ {+ \infty} c _ {n} (z - z _ {0}) ^ {n}\tag{1.30}
$$

在收敛圆的内部是一个解析函数，这是因为

$$
f ^ {\prime} (z) = \sum_ {n = 0} ^ {+ \infty} [ c _ {n} (z - z _ {0}) ^ {n} ] ^ {\prime} = \sum_ {n = 1} ^ {+ \infty} n c _ {n} (z - z _ {0}) ^ {n - 1} 。
$$

因此，若函数 $f(z)$ 在区域 $D$ 内解析， $z_0 \in D, R = \mathrm{dist}(z_0, \partial D)$ 为 $z_0$ 到 $\partial D$ 上各点的最短距离，则当 $|z - z_0| < R$ 时， $f(z)$ 可展开为幂级数

$$
f (z) = \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n},\tag{1.31}
$$

其中 $C_{n}=\frac{1}{n!}f^{(n)}(z_{0}),\ n=0,1,2,\cdots$ 。该式称为解析函数 $f(z)$ 的Taylor（泰勒）展开式，右边的级数称为Taylor级数。

根据式(1.31)和幂级数的性质，可以得到一个重要的结论：函数在某点解析的充要条件是它在该点的邻域内可以展开为Taylor级数。这个结论从级数的角度深刻地反映了解析函数的本质。由于Taylor展开式的唯一性，我们就可以用任何可能的方法将解析函数 $f(z)$ 在某个解析点 $z_{0}$ 的邻域内展开为Taylor级数。

例1.21 将函数 $f(z) = \mathrm{e}^z$ 在 $z = 0$ 处展开为Taylor级数。

解：由于 $f(z) = \mathrm{e}^z$ 的各阶导数都等于 $\mathrm{e}^z$ ，且 $\mathrm{e}^z|_{z = 0} = 1$ ，所以

$$
C _ {n} = \frac {f ^ {(n)} (0)}{n !} = \frac {1}{n !},
$$

故所求级数的展开式为：

$$
\mathrm{e} ^ {z} = 1 + z + \frac {z ^ {2}}{2 !} + \dots + \frac {z ^ {n}}{n !} + \dots = \sum_ {n = 0} ^ {+ \infty} \frac {z ^ {n}}{n !} 。
$$

由于 $\lim_{n\to +\infty}\sqrt[n]{\frac{1}{n!}} = 0$ ，所以该级数的收敛半径为 $+\infty$ ，即在全平面解析。

利用同样的方法，还可以求出正弦函数和余弦函数的Taylor展开式：

$$
\sin z = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {z ^ {2 n + 1}}{(2 n + 1) !}, \cos z = \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {z ^ {2 n}}{(2 n) !}, | z | \leq + \infty 。
$$

前面所讨论的Taylor级数的收敛区域是圆盘或去心圆盘，但是有时候，奇点的个数若比较多，不仅要讨论收敛圆内的展开式，还要讨论圆环内的展开式。比如说函数 $f(z)=\frac{1}{(z-2)(z-3)}$ ，它的奇点为z=2,3，若要在z=0点展开成幂级数的话，收敛半径 $R=|2-0|=2$ 。但由于该函数在圆环 $2<|z|<3$ 内也是解析的，所以在此圆环内该函数也可以展开成幂级数的形式。同理，在圆环 $3<|z|<+\infty$ 内也可以展开。这种展开式具有负指数项。

设函数 $f(z)$ 在闭圆环域 $R_{1} \leq |z - z_{0}| \leq R_{2}$ 内处处解析，则 $f(z)$ 一定能在此闭圆环域内展开为如下的Laurent（洛朗）级数

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n},\tag{1.32}
$$

其中

$$
C _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (\xi) \mathrm{d} \xi}{(\xi - z _ {0}) ^ {n + 1}} (n \in \mathbb {Z}),\tag{1.33}
$$

C为此闭圆环域内绕 $z_{0}$ 的任一条简单闭曲线。

Laurent级数(1.32)中正整数次幂部分和负整数次幂部分分别称为该级数的解析部分和主要部分。在许多应用中，往往需要把在某点不解析但在该点的去心邻域内解析的函数展开成幂级数，这就需要利用Laurent级数。

通常很少利用计算系数的方法来得到Laurent级数展开式，因为那很麻烦。常用的方法是设法把函数拆成两部分，一部分在圆盘 $|z-z_{0}|<R_{1}$ 内部解析，从而可以展开为幂级数；另一部分在圆周的外部 $|z-z_{0}|>R_{2}$ 解析，从而可以展开成负幂级数。其中 $R_{1},R_{2}$ 待定。对于负幂级数，其实可以看成是 $(z-z_{0})^{-1}$ 的幂级数，从而就可以完全应用Taylor展开式。

例1.22 将函数 $f(z) = \frac{1}{(z - 1)(z - 2)}$ 分别在以下区域内展开成幂级数：

(1) $0 < |z| < 1$ ; (2) $1 < |z| < 2$ ; (3) $2 < |z| < +\infty$ 。 

解：首先将函数 $f(z)$ 分解成两部分，即

$$
f (z) = \frac {1}{z - 2} - \frac {1}{z - 1} 。
$$

(1) 由于 $f(z)$ 的奇点 $z = 1, 2$ 都不在 $0 < |z| < 1$ 内部，且 $0 < |z| < 1, \left|\frac{z}{2}\right| < 1$ ，所以函数 $f(z)$ 可以完全展开成Taylor级数。根据公式(1.29)，则有

$$
\begin{array}{l} f (z) = \frac {1}{z - 2} - \frac {1}{z - 1} = \frac {1}{1 - z} - \frac {1}{2} \frac {1}{1 - \frac {z}{2}} \\ = \sum_ {n = 0} ^ {+ \infty} z ^ {n} - \frac {1}{2} \sum_ {n = 0} ^ {+ \infty} \frac {z ^ {n}}{2 ^ {n}} = \sum_ {n = 0} ^ {+ \infty} (1 - \frac {1}{2 ^ {n + 1}}) z ^ {n}. \end{array}
$$

(2) 由于 $|z| > 1$ ，所以不能像(1)一样展开。注意到 $\left|\frac{1}{z}\right| < 1, \left|\frac{z}{2}\right| < 1$ ，所以

$$
\begin{array}{r l} f (z) & = \frac {1}{z - 2} - \frac {1}{z - 1} = - \frac {1}{z} \frac {1}{1 - \frac {1}{z}} - \frac {1}{2} \frac {1}{1 - \frac {z}{2}} \\ & = \frac {1}{z} \sum_ {n = 0} ^ {+ \infty} z ^ {- n} - \frac {1}{2} \sum_ {n = 0} ^ {+ \infty} \frac {z ^ {n}}{2 ^ {n}} = \sum_ {n = - \infty} ^ {- 1} z ^ {n} - \frac {1}{2} \sum_ {n = 0} ^ {+ \infty} \frac {z ^ {n}}{2 ^ {n}}. \end{array}
$$

(3) 由于 $|z| > 1, \left|\frac{z}{2}\right| > 1$ ，可知 $\left|\frac{1}{z}\right| < 1, \left|\frac{2}{z}\right| < 1$ ，则

$$
\begin{array}{l} f (z) = \frac {1}{z - 2} - \frac {1}{z - 1} = \frac {1}{z} \frac {1}{1 - \frac {2}{z}} - \frac {1}{z} \frac {1}{1 - \frac {1}{z}} \\ = \frac {1}{z} \sum_ {n = 0} ^ {+ \infty} 2 ^ {n} z ^ {- n} - \frac {1}{z} \sum_ {n = 0} ^ {+ \infty} z ^ {- n} = \sum_ {n = - \infty} ^ {0} (2 ^ {- n} - 1) z ^ {n - 1}. \end{array}
$$

## 1.8 小结与习题

解析函数具有很好的性质。Cauchy-Riemann方程是判断函数可微和解析的主要条件，函数 $f(z)$ 在区域D内可微，等价于函数在区域D内解析；但函数 $f(z)$ 在一点 $z_{0}$ 可微，却只是函数在点 $z_{0}$ 解析的必要条件。要掌握解析函数和调和函数的关系，并能根据实部（虚部）求出虚部（实部）。

要清楚地认识复变量初等函数其实是相应的实变量初等函数在复平面上的推广，其关键是推广后的函数必须具备的解析性。如幂函数、指数函数、正余弦函数在复平面上解析；根式函数及对数函数在单值分支 $-\pi < \arg z < \pi$ 内连续且解析等。要注意每一个函数的基本特性（如周期性、无界性等）及一些运算法则，对函数 $\sqrt[n]{z}$ 及 $\operatorname{Ln} z$ 的多值性，单值分支的取法，特别是主值如何作为普通单值函数来运用等问题，要有清楚的认识。

复积分虽然是一个定积分，但几何意义不再是曲线覆盖的面积，而是沿曲线的积分，相当于第二型曲线积分中已知 $\rho=f(z)$ 的求质量问题。复变函数的定积分一般不能用Newton-Liebnitz公式，除非是积分与路径无关的情形。

复变函数论研究的主要对象是解析函数。一方面Taylor级数在一定区域内收敛于一个解析函数；另一方面，一个解析函数在其解析点的邻域内，能展开成Taylor级数。所以Taylor级数是我们研究解析函数在解析点邻域的性质时必不可少的工具。

Laurent级数是幂级数的进一步发展。它实际上是由一个通常（非负次）的幂级数同一个只含负次幂的级数组合而成的。Laurent级数的性质可以由幂级数的性质推导出来，特别可以推导出：Laurent级数的和表示圆环内的解析函数。同幂级数一样，我们也研究了相反的性质，即任意一个在某圆环内解析的函数是否一定可以展开为Laurent级数。若可以，怎样展开？

圆环的一种蜕化情形是一点的去心邻域，而当函数在一点的去心邻域内解析，但并不在该点解析的时候，这一点就是函数的奇点。所以Laurent级数就很自然地成为研究解析函数的孤立奇点的有力工具（这一点将在下一章里看到）。

1. 求下列复数的模与主辐角：

(1) $\frac{1}{3 + 4\mathrm{i}}$ ; (2) $\frac{1}{\mathrm{i}} + \frac{2}{1 + \mathrm{i}}$ ; (3) $-5 - 12\mathrm{i}$ , (4) $\mathrm{i}^7 - 4\mathrm{i}^5 + 1$ 。 

2. 若 $z = x + \mathrm{i}y$ ，求下列复数的实部与虚部：(1) $\frac{1}{z}$ ; (2) $z^2$ ; (3) $\frac{1 + z}{1 - z}$ 。

3. 求下列复数的三角表达式。
(1) $-1 + \sqrt{3}i$ ; (2) $\frac{i}{2 + 2i}$ ; (3) $z = \left(\frac{1 + \cos\theta + i\sin\theta}{1 + \cos\theta - i\sin\theta}\right)^n$ 。

4. 假设 $z^2 + z + 1 = 0$ ，求 $z^{11} + z^7 + z^3$ 。

5. 设 $f(z) = x^{2} - y^{2} - 2y + \mathrm{i}(2x + 2xy)$ ，写出 $f(z)$ 关于 $z$ 的表达式。

6. 讨论复变函数 $f(z) = \frac{xy}{x^2 + y^2} + \mathrm{i}\frac{xy}{x^2 + y^2}$ 在点 $z = 0$ 的连续性。

7. 应用导数定义讨论下面函数的导数是否存在。
(1) $f(z)=z+\frac{1}{z}$ ; (2) $f(z)=\mathrm{e}^{|z|}$ 。

8. 试求下列函数的可导性。

(1) $f(z) = \left\{ \begin{array}{ll}\frac{\overline{z}^2}{z}, & z\neq 0\\ 0, & z = 0 \end{array} \right.;$ (2) $f(z) = z - \overline{z};$ (3) $f(z) = x^{2} + \mathrm{i}y^{2};$ (4) $f(z) = \mathrm{e}^{x}\mathrm{e}^{-\mathrm{i}y}$ 

9. 证明：(1) 共轭调和函数不相互；(2) 若 $u, v$ 非常数，则 $f(z) = u + \mathrm{i}v$ 解析可推出 $\overline{f(z)}$ 必不解析；(3) 若 $f(z) = u + \mathrm{i}v$ 解析，则 $-u$ 是 $v$ 的共轭调和函数。

10. 证明：两个解析函数的复合函数仍是解析函数，两个解析函数的线性组合仍是解析函数。

11. 试证：若 $v$ 是 $u$ 的共轭调和函数，则 $uv$ 仍为调和函数。

12. 求出下列复变函数在复平面的解析区域。
(1) $f(z)=\arg(z-3)$ ; (2) $f(z)=\sin\overline{z}$ ; (3) $f(z)=z\operatorname{Im}z-\operatorname{Re}z$ 。

13. 确定下列函数的解析区域和奇点，并求出导数。
(1) $f(z)=\frac{z+1}{z-1}$ ; (2) $f(z)=\frac{1}{1-z^{2}}$ 。

14. 讨论下列函数的解析性：
(1) $f(z) = (x^{2} - y^{2}) + \mathrm{i}(2xy);$ (2) $f(z) = x^{3} - 3xy^{2} - \mathrm{i}(3x^{2}y - y^{3});$ (3) $f(z) = (3x - \mathrm{i}3y)^{-1};$ (4) $f(z) = (1 - z^{4})(1 + z^{4})^{-1}$ 。

15. 计算：(1) $\mathrm{Ln}(-3 + 4\mathrm{i})$ ；(2) $\mathrm{e}^{\mathrm{i}}$ ；(3) $\cos \mathrm{i}$ ；(4) $\sin \mathrm{i}\pi$ 。

16. 试证： $u = \frac{y}{x^{2} + y^{2}}$ 是在不含原点的复平面所成的区域内的调和函数，并以此构造解析函数 $f(z) = u + \mathrm{i}v$ 。

17. $v(x,y) = 2xy + 3x$ 能否作为解析函数 $f(z)$ 的虚部？若能，给定初值 $f(0) = 0$ 请求出此解析函数 $f(z) = u + \mathrm{i}v$ 。

18. 设函数 $f(z)$ 在单连通区域 $D$ 内解析且没有零点， $C$ 为 $D$ 内任一简单闭曲线。
(1) 求 $\int_{C}\frac{f''(z)+2f'(z)+1}{f(z)}\mathrm{d}z$ ; (2) 若 $C:|z|=1$ ，求 $\int_{C}\sum_{n=-2}^{\infty}z^{n}\mathrm{d}z$ 。

19. 计算积分 $I = \int_{C} (\mathrm{i} + \overline{z}) \, \mathrm{d}z$ ，积分路径 $C$ 分别为：
(1) $(0, 0) \to (1, 1)$ 的直线段；
(2) $(0, 0) \to (1, 1)$ 且 $y = x^{2}$ ;
(3) $(0,0) \to (1,1)$ 且 $y = x^{2}$ ，即抛物线段。

20. 计算下列积分：
(1) $\oint_{|z|=1}\frac{dz}{z^{2}+2z+2};$ (2) $\oint_{|z-1|=1}\frac{z^{2}+1}{z^{2}-1}dz;$ (3) $\oint_{|z|=2}\frac{e^{2z}}{z^{2}+z}dz.$ 

21. 将下列各式展开为 $z$ 的幂级数：

(1) $\frac{1}{(1 + z^2)^2}$ ; (2) $\sin z^2$ 。 

22. 将下列各式在指定点 $z_{0}$ 展开为Taylor级数：

$$
\frac {1}{z}, z _ {0} = \mathrm{i}; (2) \sin z, z _ {0} = 1; (3) \ln (1 - z), z _ {0} = - 1.
$$

23. 将下列各式在指定点 $z_{0}$ 或指定区域内展开为幂级数：

(1) $f(z) = \frac{1}{z^2 - 3z + 2}, z_0 = 1;$ 

(2) $f(z) = \frac{z + 1}{z^2(z - 1)}, 0 < |z| < 1, 1 < |z| < +\infty;$ 

$$
f (z) = \frac {\mathrm{e} ^ {z}}{1 - z}, | z | <   1, 0 <   | z - 1 | \leq + \infty . \tag {3}
$$

24. 证明：对任意的复数 $z$ ，有 $\left|\mathrm{e}^z - 1\right| \leq \mathrm{e}^{|z|} - 1 \leq |z|\mathrm{e}^{|z|}$ 。

25. 讨论：函数 $\tan \frac{1}{z}$ 是否能在 $0 < |z| < R$ 内展开为Laurent级数。

## 第二章 留数及其应用

留数理论是复积分和复级数理论相结合的产物。本章首先以Laurent级数为工具，先对复变函数的孤立奇点进行分类，再对它在孤立奇点邻域内的性质进行研究，而后引进留数的概念，并介绍留数的计算方法以及留数定理。利用留数定理可以将计算沿闭路的积分转化为计算闭路内孤立奇点处的留数。利用留数定理还可以计算一些广义定积分，从而用复变函数的方法解决某些用高等数学方法难以解决的积分计算问题。

## 2.1 孤立奇点及其特征

前文曾定义，复变函数不解析的点称为奇点。奇点分为孤立和非孤立两类，本书只讨论前者。

定义2.1 若 $f(z)$ 在点 $z_0$ 处不解析，但在点 $z_0$ 的某个去心邻域 $0 < |z - z_0| < \delta$ 内处处解析，则称点 $z_0$ 为 $f(z)$ 的孤立奇点（isolated singular point）。

例2.1 找出以下函数的孤立奇点： $\frac{1}{z}, \frac{\sin z}{z}, \mathrm{e}^{1 / z}, \frac{1}{z^2 + 1}$ 。

解：前三个函数有共同的孤立奇点 $z = 0$ ，第四个函数的孤立奇点为 $z = \pm \mathrm{i}$ 。

例2.2 对任意有限的 $n \in \mathbb{Z}$ , 点 $z_{n} = \frac{1}{n\pi + \frac{\pi}{2}} (n \in \mathbb{Z})$ 是函数 $\tan \frac{1}{z}$ 的孤立奇点, 但 $z = 0$ 不是其孤立奇点。

根据上一章的知识可知，当函数不处处解析时，就要展开成Laurent级数。也就是说，若函数 $f(z)$ 在点 $z_{0}$ 处不解析的话，则在点 $z_{0}$ 的某个去心邻域

$$
\stackrel {\circ} {U} (z _ {0}, \delta) = \{z \mid 0 \neq | z - z _ {0} | <   \delta \}
$$

内，函数具有Laurent级数展开式

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} = \underbrace {\sum_ {n = - \infty} ^ {- 1} C _ {n} (z - z _ {0}) ^ {n}} _ {\text {主要部分}} + \underbrace {\sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n}} _ {\text {解析部分}}.\tag{2.1}
$$

根据Laurent级数展开式中主要部分的系数取零值的不同情况，可将孤立奇点分成可去奇点、极点和本性奇点三大类。

定义2.2 若 $z_0$ 是函数 $f(z)$ 的孤立奇点，且对任意的 $n \in \mathbb{N}$ ，都有 $C_{-n} = 0$ ，则称 $z_0$ 为函数 $f(z)$ 的可去奇点（removable singular point）。

例2.3 由于

$$
\frac {\sin z}{z} = \frac {1}{z} \sum_ {n = 0} ^ {+ \infty} \frac {(- 1) ^ {n} z ^ {2 n + 1}}{(2 n + 1) !} = 1 - \frac {z ^ {2}}{3 !} + \frac {z ^ {4}}{5 !} - \dots ,
$$

所以 $z = 0$ 是 $\frac{\sin z}{z}$ 的可去奇点。

例2.4 由于

$$
\frac {\mathrm{e} ^ {z} - 1}{z} = \frac {1}{z} \sum_ {n = 1} ^ {+ \infty} \frac {z ^ {n}}{n !} = 1 + \frac {z}{2 !} + \frac {z ^ {2}}{3 !} + \dots ,
$$

所以 $z = 0$ 是 $\frac{\mathrm{e}^z - 1}{z}$ 的可去奇点。

若 $z_0$ 是 $f(z)$ 的可去奇点，则

$$
\sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} = \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n}.
$$

观察例2.3和例2.4可发现，当 $z$ 趋近于可去奇点 $z_0$ 时，级数(2.1)或函数 $f(z)$ 的极限存在，即

$$
\begin{array}{r l} \lim _ {z \to z _ {0}} f (z) & = \lim _ {z \to z _ {0}} \sum_ {n = - \infty} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} = \lim _ {z \to z _ {0}} \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} \\ & = \lim _ {z \to z _ {0}} [ C _ {0} + C _ {1} (z - z _ {0}) + \dots + C _ {n} (z - z _ {0}) ^ {n} + \dots ] = C _ {0}. \end{array}
$$

由此，得出可去奇点的特征，也可用其来作为可去奇点的判定方法。

可去奇点的特征 若点 $z_0$ 是函数 $f(z)$ 的可去奇点，则等价于

$$
\lim _ {z \rightarrow z _ {0}} f (z) = C _ {0} 。\tag{2.2}
$$

若定义 $f(z_0) = C_0$ ，则

$$
\lim _ {z \rightarrow z _ {0}} f (z) = f (z _ {0}),
$$

即此时 $f(z)$ 在点 $z_0$ 连续，再根据幂级数展开式，可知 $z_0$ 变成了函数 $f(z)$ 的解析点。可见，这种奇点被称为“可去”是有道理的。而且可以采用高等数学里寻找可去间断点的方法来得到可去奇点。

定义2.3 若 $z_0$ 是函数 $f(z)$ 的孤立奇点，且只有有限个（至少一个） $n \in \mathbb{Z}^{-}$ ，满足 $C_n = 0$ ，则称 $z_0$ 为 $f(z)$ 的极点（pole）。

例2.5 由于

$$
\frac {\sin z}{z ^ {2}} = \frac {1}{z} - \frac {z}{3 !} + \frac {z ^ {3}}{5 !} - \dots = \sum_ {n = - 1} ^ {+ \infty} \frac {(- 1) ^ {n + 1} z ^ {2 n + 1}}{(2 n + 3) !},
$$

所以 $z = 0$ 是 $\frac{\sin z}{z^2}$ 的极点。

例2.6 由于

$$
\frac {1}{z ^ {4} (1 - z)} = \frac {1}{z ^ {4}} \sum_ {n = 0} ^ {+ \infty} z ^ {n} = \frac {1}{z ^ {4}} + \frac {1}{z ^ {5}} + \dots = \sum_ {n = - 4} ^ {+ \infty} z ^ {n},
$$

所以 $z = 0$ 是 $\frac{1}{z^4(1 - z)}$ 的极点。

考察以上两例可见，极点的出现情况往往不同。如例2.5中 $n = -1$ ，而例2.6中 $n = -4$ 。所以，若要研究某极点的具体性质，还需作进一步的规定。若点 $z_0$ 是函数 $f(z)$ 的极点，且对于正整数 $m, C_{-m} \neq 0$ ，而对任意 $n > m$ ，都有 $C_{-n} = 0$ 则称 $z_0$ 为函数 $f(z)$ 的 $m$ 阶极点（ $m$ -th order pole）。特别地，若 $m = 1$ ，则称 $z_0$ 为函数 $f(z)$ 的一阶极点或简单极点。根据上述定义，可知 $z = 0$ 是 $\frac{\sin z}{z^2}$ 的简单极点，是 $\frac{1}{z^4(1 - z)}$ 的4阶极点。

若点 $z = z_0$ 是函数 $f(z)$ 的 $m$ 阶极点，则在圆环域 $0 < |z - z_0| < \delta$ 内， $f(z)$ 有Laurent展开式

$$
f (z) = \frac {C _ {- m}}{(z - z _ {0}) ^ {m}} + \frac {C _ {- m + 1}}{(z - z _ {0}) ^ {m - 1}} + \dots + \frac {C _ {- 1}}{z - z _ {0}} + \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} 。
$$

由于 $C_{-m} \neq 0$ ，因此在邻域 $0 < |z - z_0| < \delta$ 内，有 $\lim_{z \to z_0} f(z) = \infty$ ，且

$$
(z - z _ {0}) ^ {m} f (z) = C _ {- m} + C _ {- m + 1} (z - z _ {0}) + \dots + \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n + m}.
$$

由此，得出 $m$ 阶极点的特征，也可用其来作为 $m$ 阶极点的判定方法。

$m$ 阶极点的特征 若点 $z_0$ 是函数 $f(z)$ 的 $m$ 阶极点，则等价于

$$
\lim _ {z \to z _ {0}} f (z) = \infty   \text {且}    \lim _ {z \to z _ {0}} (z - z _ {0}) ^ {m} f (z) = C _ {- m},\tag{2.3}
$$

其中，当 $m = 1$ 时即为简单极点。

若令 $\varphi(z) = (z - z_0)^m f(z)$ ，则由上上述极限可知， $\varphi(z)$ 在点 $z_0$ 处解析，且

$$
\varphi (z _ {0}) = C _ {- m} \neq 0.
$$

反之亦成立。

定义2.4 若 $z_0$ 是函数 $f(z)$ 的孤立奇点，且有无限个 $n \in \mathbb{N}$ ，满足 $C_{-n} \neq 0$ ，则称 $z_0$ 为函数 $f(z)$ 的本性奇点（essentially singular point）。

例2.7 由于

$$
\mathrm{e} ^ {1 / z} = \sum_ {n = 0} ^ {+ \infty} \frac {1}{n !} \left(\frac {1}{z}\right) ^ {n} = \sum_ {n = 0} ^ {+ \infty} \frac {z ^ {- n}}{n !},
$$

所以0是 $\mathrm{e}^{1 / z}$ 的本性奇点。

单从极限 $\lim_{z\to z_0}f(z)$ 来看，若 $z_0$ 是可去奇点，则等价于该极限存在且有限；若 $z_0$ 是极点，则等价于该极限是无穷大。然则，若极限既不是有限也不是无穷大，那有什么性质呢？比如说

$$
\lim _ {z \to 0} \cos {\frac {1}{z}},
$$

显然，这个极限是振荡的。对于奇点和极限的分类，都只剩下一种情况了。很自然地，可将其与本性奇点联系起来，也就是说，若 $z_0$ 是本性奇点的话，则极限 $\lim_{z\to z_0}f(z)$ 不是有限的也不是无穷大。

本性奇点的特征 若点 $z_0$ 是函数 $f(z)$ 的本性奇点，则等价于

$$
\lim _ {z \rightarrow z _ {0}} f (z) \neq C, \forall C \in [ - \infty , + \infty ],\tag{2.4}
$$

即极限不是有限的也不是无穷大，而是振荡的。

例2.8 讨论下列函数奇点的类型：

$$
\frac {1}{(z - 1) (z - 2) ^ {2}}; \quad (2) \mathrm{e} ^ {\frac {1}{z - 1}}; \quad (3) \frac {1}{\sin z}; \quad (4) \frac {1}{z \sin z}; \quad (5) \frac {1}{z ^ {2} (\mathrm{e} ^ {z ^ {2}} - 1)} 。
$$

解：(1) 显然 $z = 1,2$ 都是孤立奇点，而且

$$
\begin{array}{l} \lim _ {z \to 1} (z - 1) \cdot \frac {1}{(z - 1) (z - 2) ^ {2}} = 1, \\ \lim _ {z \to 2} (z - 2) ^ {2} \cdot \frac {1}{(z - 1) (z - 2) ^ {2}} = 1. \end{array}
$$

因此 $z = 1$ 是简单极点， $z = 2$ 是2阶极点。

(2) 显然 $z = 1$ 是孤立奇点，然而

$$
\lim _ {z = x \rightarrow 1 ^ {+}} \mathrm{e} ^ {\frac {1}{z - 1}} = 0, \quad \lim _ {z = x \rightarrow 1 ^ {-}} \mathrm{e} ^ {\frac {1}{z - 1}} = \infty ,
$$

可见极限 $\lim_{z\to 1}\mathrm{e}^{\frac{1}{z - 1}}$ 不是有限的也不是无穷的。因此 $z = 1$ 是本性奇点。

(3) 这时函数的孤立奇点有无穷多个: $z = k\pi, \forall k \in \mathbb{Z}$ , 且

$$
\begin{array}{c} \lim _ {z \to 2 k \pi} (z - 2 k \pi) \frac {1}{\sin z} = 1, \\ \lim _ {z \to (2 k + 1) \pi} [ z - (2 k + 1) \pi ] \frac {1}{\sin z} = - 1. \end{array}
$$

因此，任一孤立奇点 $k\pi$ 都是简单极点。

(4) 由(3)可知， $z = k\pi, \forall k \in Z$ 都是孤立奇点，且当 $k \neq 0$ 时都是简单极点。当 $k = 0$ 即 $z = 0$ 时，由于

$$
\lim _ {z \to 0} z ^ {2} \cdot \frac {1}{z \sin z} = 1,
$$

可见， $z = 0$ 是2阶极点。

(5) 显然 $z = 0$ 是孤立奇点。由于

$$
\frac {1}{z ^ {2} \left(\mathrm{e} ^ {z ^ {2}} - 1\right)} = \frac {1}{z ^ {4} + \frac {z ^ {6}}{2 !} + \frac {z ^ {8}}{3 !} + \frac {z ^ {1 0}}{4 !} + \cdots},
$$

而

$$
\lim _ {z \to 0} z ^ {4} \cdot \frac {1}{z ^ {4} + \frac {z ^ {6}}{2 !} + \frac {z ^ {8}}{3 !} + \frac {z ^ {1 0}}{4 !} + \cdots} = 1,
$$

所以z=0是4阶极点。

为了更好地研究奇点，在此引入零点的概念。

定义2.5 若函数

$$
f (z) = \left(z - z _ {0}\right) ^ {m} \varphi (z),
$$

其中 $\varphi(z)$ 在点 $z_0$ 处解析，且 $\varphi(z_0) \neq 0, m$ 是某一自然数，则称点 $z_0$ 为 $f(z)$ 的 $m$ 阶零点（ $m-\text{th order zero}$ ）。特别地，若 $m = 1$ ，则称 $z_0$ 为 $f(z)$ 的简单零点。

例2.9 讨论函数 $f(z) = z - \sin z$ 的零点的阶数。

解：显然0是 $f(z)$ 的唯一零点，且 $f(z)$ 在 $z = 0$ 处解析。而

$$
f (z) = z - \left(z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots\right) = z ^ {3} \left(\frac {1}{3 !} - \frac {z ^ {2}}{5 !} + \dots\right) 。
$$

可见， $z = 0$ 是 $f(z)$ 的3阶零点。

若 $\varphi(z)$ 在点 $z_0$ 处解析且 $\varphi(z_0) \neq 0$ ，则在 $z_0$ 的某去心邻域 $\overset{\circ}{U}(z_0, \delta)$ 内具，有

$$
\varphi (z) = \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n}, \quad C _ {0} \neq 0.
$$

若 $z_0$ 是函数 $f(z)$ 的 $m$ 阶零点，则有

$$
\begin{array}{r l} f (z) & = (z - z _ {0}) ^ {m} \varphi (z) = (z - z _ {0}) ^ {m} \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n} \\ & = C _ {0} (z - z _ {0}) ^ {m} + \dots + C _ {n} (z - z _ {0}) ^ {m + n} + \dots . \end{array}
$$

显然，简单的计算就能表明

$$
f ^ {\prime} (z _ {0}) = f ^ {\prime \prime} (z _ {0}) = \dots = f ^ {(m - 1)} (z _ {0}) = 0, \quad f ^ {(m)} (z _ {0}) = m! C _ {0} \neq 0.
$$

因此，可得有关零点阶数的性质如下。

零点的特征 若点 $z_0$ 是函数 $f(z)$ 的 $m$ 阶零点，则等价于

$$
f ^ {\prime} (z _ {0}) = f ^ {\prime \prime} (z _ {0}) = \dots = f ^ {(m - 1)} (z _ {0}) = 0, f ^ {(m)} (z _ {0}) \neq 0.\tag{2.5}
$$

根据上述性质，回过头来看例2.9，由于

$$
f ^ {\prime} (0) = f ^ {\prime \prime} (0) = 0, f ^ {\prime \prime \prime} (0) = 1 \neq 0,
$$

所以 $z = 0$ 是 $f(z)$ 的3阶零点。

例2.10 讨论函数 $f(z) = 1 - \cos z$ 的零点的阶数。

解：函数的零点为 $z = 2k\pi, k \in \mathbb{Z}$ ，显然

$$
(1 - \cos z) ^ {\prime} | _ {z = 2 k \pi} = 0, (1 - \cos z) ^ {\prime \prime} | _ {z = 2 k \pi} = 1 \neq 0,
$$

因此，这些零点都是2阶零点。

现在来讨论零点和极点的关系。若点 $z_0$ 是函数 $f(z)$ 的 $m$ 阶零点，即

$$
f (z) = \left(z - z _ {0}\right) ^ {m} \varphi (z),
$$

其中 $\varphi(z)$ 在点 $z_0$ 处解析，且 $\varphi(z_0) \neq 0$ 。由于函数的连续性，可知 $\varphi(z)$ 在 $z_0$ 的某个邻域内都不等于零，从而可知 $\frac{1}{\varphi(z)}$ 在该邻域内解析（这也说明了该零点是孤立零点）。求倒数可得

$$
\frac {1}{f (z)} = \frac {1}{(z - z _ {0}) ^ {m} \varphi (z)},
$$

不难看出， $z_0$ 为 $\frac{1}{f(z)}$ 的 $m$ 阶极点。反之，若 $z_0$ 为 $f(z)$ 的 $m$ 阶极点，则 $z_0$ 为 $\frac{1}{f(z)}$ 的 $m$ 阶零点。

定理2.1 $z_0$ 为 $f(z)$ 的 $m$ 阶极点的充分必要条件是 $z_0$ 为 $\frac{1}{f(z)}$ 的 $m$ 阶零点； $z_0$ 为 $f(z)$ 的 $m$ 阶零点的充分必要条件是 $z_0$ 为 $\frac{1}{f(z)}$ 的 $m$ 阶极点。

证明：由于定理中的两部分是等价的，所以只给出第一部分的证明。充分性根据零点和极点的定义直接可得。下面证明必要性。若 $z_0$ 为 $f(z)$ 的 $m$ 阶极点，则存在一个在 $z_0$ 的某个去心邻域 $\stackrel{\circ}{U}(z_0, \delta)$ 内解析的函数 $\phi(z)$ ，使得

$$
f (z) = \frac {1}{(z - z _ {0}) ^ {m}} \phi (z), \quad \phi (z _ {0}) \neq 0.
$$

令 $\varphi(z) = \phi^{-1}(z)$ ，根据 $\phi(z)$ 的性质，可知 $\varphi(z)$ 在邻域 $\stackrel{\circ}{U}(z_0, \delta)$ 内也是解析的，且由 $\phi(z)$ 的连续性和有界性可知 $\varphi(z_0) \neq 0$ ，因此

$$
\frac {1}{f (z)} = (z - z _ {0}) ^ {m} \varphi (z) 。
$$

由 $\varphi(z_0) \neq 0$ ，且根据零点定义知， $z_0$ 为 $\frac{1}{f(z)}$ 的 $m$ 阶零点。

值得注意的是，在考察形如 $\frac{\phi(z)}{\varphi(z)}$ 的函数的极点时，除要讨论 $\varphi(z)$ 的零点外，还要注意 $\phi(z)$ 在这些点的情况。若 $\phi(z)$ 在这些点的函数值都不为零，则 $\varphi(z)$ 零点的阶数就是 $\frac{\phi(z)}{\varphi(z)}$ 极点的阶数。若 $\phi(z)$ 在这些点（或其中某些点）的函数值为零，则要看情况具体讨论。

例2.11 讨论函数 $f(z) = \frac{\ln(1 + z)}{z^2}$ 极点的阶数。

解：虽然 $z = 0$ 是分母的2阶零点，但由于

$$
\lim _ {z \rightarrow 0} z \cdot \frac {\ln (1 + z)}{z ^ {2}} = 1,
$$

可见，z=0是该函数的简单极点。

在考虑解析函数的孤立奇点时把无穷远点也包括进去，会有些意想不到的便利。把围绕无穷远点的邻域记为 $R < |z| < +\infty$ 。讨论函数 $f(z) = \frac{1}{z}$ ，显然 $z = 0$ 是其孤立奇点。令 $\omega = \frac{1}{z}$ ，则 $z \to 0$ 等价于 $\omega \to \infty$ 。再令 $\varphi(\omega) = \omega$ ，则

$$
\lim _ {z \rightarrow 0} \frac {1}{z} = \infty \Leftrightarrow \lim _ {\omega \rightarrow \infty} \omega = \infty 。
$$

对于该等价性，有此一问：由于 $z = 0$ 是函数 $f(z) = \frac{1}{z}$ 的（简单）极点，所以极限 $\lim_{z\to 0}\frac{1}{z} = \infty$ ，那么极限 $\lim_{\omega \to \infty}\omega = \infty$ 是否可以说明， $\omega = \infty$ 也是函数 $\varphi (\omega) = \omega$ 的极点呢？

定义2.6 设函数 $f(z)$ 在无穷远点的邻域 $R < |z| < +\infty$ 内解析，则无穷远点就称为 $f(z)$ 的孤立奇点。

注意这一定义的条件和有限孤立奇点的条件是相反的。

设函数 $f(z)$ 具有Laurent展开式

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} z ^ {n}, \quad (R <   | z | <   + \infty) 。\tag{2.6}
$$

若对 $\forall n < 0$ ，都有 $C_n = 0$ ，则称 $z = \infty$ 为 $f(z)$ 的可去奇点；若存在正整数 $m$ ，使得 $C_m \neq 0$ ，且对任意 $n > m$ ，都有 $C_n = 0$ ，则称 $z = \infty$ 为 $f(z)$ 的 $m$ 阶极点。特别地，若 $m = 1$ ，则称 $z = \infty$ 为 $f(z)$ 的一阶极点或简单极点；若有无穷多个 $n > 0$ ，使得 $C_n \neq 0$ ，则称 $z = \infty$ 为 $f(z)$ 的本性奇点。

利用倒数可以将无穷远点变为坐标原点，这时处理无穷远点作为孤立奇点的方法具有更广泛的意义（如在共形映射中也可这样处理）。令

$$
\omega = \frac {1}{z}, \varphi (\omega) = f (z),
$$

即

$$
\begin{array}{l} \varphi (\omega) = f \left(\frac {1}{\omega}\right) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} \omega^ {- n} \\ = \sum_ {n = - \infty} ^ {+ \infty} b _ {n} \omega^ {n}, (0 <   | z | <   \frac {1}{R}) _ {\circ} \end{array}\tag{2.7}
$$

将式(2.7)与式(2.6)对照，根据Laurent展开式的唯一性，可知对任意 $n\in\mathbb{Z}$ ，都有 $b_{n}=C_{-n}$ 。因此 $\omega=0$ 是 $\varphi(\omega)$ 的可去奇点，等价于 $z=\infty$ 是 $f(z)$ 的可去奇点； $\omega=0$ 是 $\varphi(\omega)$ 的m阶极点，等价于 $z=\infty$ 是 $f(z)$ 的m阶极点； $\omega=0$ 是 $\varphi(\omega)$ 的本性奇点，等价于 $z=\infty$ 是 $f(z)$ 的本性奇点。

由于 $b_{n}=C_{-n}$ ，可见，与有限点的情形相反，无穷远点作为函数的孤立奇点时，它的分类是以函数在无穷远点邻域的Laurent展开式中正次幂的系数取零的多少作为依据的。正因为如此，对于Laurent展开式(2.7)，称 $\sum_{n=0}^{-\infty}C_{n}z^{n}$ 为解析部分，称 $\sum_{n=1}^{+\infty}C_{n}z^{n}$ 为主要部分。

同理，也可以得到无穷远点作为孤立奇点的特征。

无穷远点作为奇点的特征 设函数 $f(z)$ 在无穷远区域

$$
0 <   R <   | z | <   + \infty
$$

内解析，则

(1) $z = \infty$ 是 $f(z)$ 的可去奇点等价于

$$
\lim _ {z \to \infty} f (z) = C _ {0} (\text {有限});
$$

(2) $z = \infty$ 是 $f(z)$ 的极点等价于

$$
\lim _ {z \to \infty} f (z) = \infty ;
$$

特别地， $z = \infty$ 是 $f(z)$ 的 $m$ 阶极点等价于

$$
\lim _ {z \to \infty} f (z) = \infty   \text {且}    \lim _ {z \to \infty} z ^ {- m} f (z) = C _ {m};
$$

(3) $z = \infty$ 是 $f(z)$ 的本性奇点等价于极限 $\lim_{z\to \infty}f(z)$ 振荡，即不是有限的也不是无穷大。

例2.12 讨论下列函数无穷远点作为奇点的类型：

$$
(1) \frac {z}{1 + z ^ {2}}; (2) 1 + 2 z + 3 z ^ {2} + 4 z ^ {3}; (3) \mathrm{e} ^ {z}; (4) \frac {1}{\sin z} 。
$$

解：(1) 由于

$$
\lim _ {z \rightarrow \infty} \frac {z}{1 + z ^ {2}} = 0,
$$

所以 $z = \infty$ 是可去奇点。

(2) 由于

$$
\lim _ {z \rightarrow \infty} (1 + 2 z + 3 z ^ {2} + 4 z ^ {3}) = \infty ,
$$

且

$$
\lim _ {z \rightarrow \infty} z ^ {- 3} (1 + 2 z + 3 z ^ {2} + 4 z ^ {3}) = 4,
$$

所以 $z = \infty$ 是3阶极点。

(3) 由于

$$
\lim _ {z = x \rightarrow + \infty} \mathrm{e} ^ {z} \neq \lim _ {z = x \rightarrow - \infty} \mathrm{e} ^ {z},
$$

即极限不存在也不是无穷大，所以 $z = \infty$ 是本性奇点。

(4) 由于函数 $\frac{1}{\sin z}$ 的奇点为 $z_{k} = k\pi, k \in \mathbb{Z}$ , 而这个奇点序列 $\{z_{k}\}$ 以 $z = \infty$ 为聚点, 因此 $z = \infty$ 虽然是 $\frac{1}{\sin z}$ 的奇点但并非孤立奇点。

## 2.2 留数的一般理论

留数（residue）是复变函数中最重要的概念之一，它与解析函数在孤立奇点处的Laurent级数展开式、Cauchy复合闭路定理等都有密切的联系。当函数 $f(z)$ 在简单闭曲线C的内部解析时，由Cauchy积分定理可知

$$
\oint_ {C} f (z) \mathrm{d} z = 0 。
$$

若在 $C$ 的内部 $f(z)$ 存在孤立奇点，则上述积分不一定等于零。由Laurent级数展开式可知，系数

$$
C _ {n} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f (z)}{(z - z _ {0}) ^ {n + 1}} \mathrm{d} z, \quad n \in \mathbb {Z}.
$$

取 $n = -1$ ，可得

$$
C _ {- 1} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} f (z) \mathrm{d} z \quad \text {或} \quad \oint_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} C _ {- 1} 。
$$

这说明 $f(z)$ 在孤立奇点 $z_0$ 处的Laurent级数展开式中负一次幂项的系数 $C_{-1}$ 在研究函数的积分中占有特别重要的地位。

定义2.7 设 $z_0$ 是函数 $f(z)$ 的孤立奇点，则 $f(z)$ 在该点处的Laurent级数展开式中负一次幂项的系数 $C_{-1}$ 称为 $f(z)$ 在点 $z_0$ 处的留数。记作 $\operatorname{Res}[f(z), z_0]$ ，即

$$
\operatorname{Res} [ f (z), z _ {0} ] = C _ {- 1} = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} f (z) \mathrm{d} z 。\tag{2.8}
$$

其中曲线C为孤立奇点 $z_{0}$ 的去心邻域内绕 $z_{0}$ 的简单闭曲线。

由例1.14可知，若 $C$ 为绕 $z_0$ 的简单闭曲线，则积分

$$
\int_ {C} \frac {\mathrm{d} z}{(z - z _ {0}) ^ {n}} \mathrm{d} z = \left\{ \begin{array}{l l} 0, & n \neq 1 \\ 2 \pi \mathrm{i}, & n = 1 \end{array} \right.,
$$

结合式(2.8)，则有

$$
\oint_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} C _ {- 1} = C _ {- 1} \int_ {C} \frac {\mathrm{d} z}{z - z _ {0}} \mathrm{d} z.
$$

这是由于 $z_0$ 是函数 $f(z)$ 的孤立奇点而使积分 $\oint_{C} f(z) \mathrm{d}z$ “留下”的值。

一般说来，求函数在孤立奇点 $z_0$ 处的留数只需求出它在以 $z_0$ 为中心的邻域内的Laurent级数中 $C_{-1}(z - z_0)^{-1}$ 项的系数 $C_{-1}$ 就够了。但若能先知道孤立奇点的类型，则留数更易求出。若 $z_0$ 是函数 $f(z)$ 的可去奇点，则Laurent级数展开式中就不含 $C_{-1}(z - z_0)^{-1}$ 这一项，即 $C_{-1} = 0$ ；若 $z_0$ 是函数 $f(z)$ 的本性奇点，则留数只能通过展开式来求得；若 $z_0$ 是函数 $f(z)$ 的极点，则需要一些求解技巧。

例2.13 求解下列函数在孤立奇点0处的留数：

(1) $z\mathrm{e}^{1/z}; \quad (2)z^{2}\cos\frac{1}{z}; \quad (3)\frac{\sin z}{z}$ 。 

解：(1) 由于在 $0 < |z| < +\infty$ 内，有

$$
z \mathrm{e} ^ {1 / z} = z + 1 + \frac {1}{2 ! z} + \frac {1}{3 ! z ^ {2}} + \dots + \frac {1}{n ! z ^ {n - 1}} + \dots ,
$$

所以 $\operatorname{Res}[ze^{1 / z},0] = \frac{1}{2!}$ ;

(2) 由于在 $0 < |\overline{z}| < +\infty$ 内，有

$$
z ^ {2} \cos \frac {1}{z} = z ^ {2} - \frac {1}{2 !} + \frac {1}{4 ! z ^ {2}} + \dots + (- 1) ^ {n} \frac {1}{(2 n) ! z ^ {2 n - 2}} + \dots ,
$$

所以 $\operatorname{Res}\left[z^2\cos \frac{1}{z},0\right] = 0;$ 

(3) 因 $z = 0$ 是函数 $\frac{\sin z}{z}$ 的可去奇点，则 $\operatorname{Res}\left[\frac{\sin z}{z}, 0\right] = 0$ 。

现在来讨论极点处留数的计算法则。

定理2.2 若 $z_0$ 是函数 $f(z)$ 的简单极点，则

$$
\operatorname{Res} [ f (z), z _ {0} ] = \lim _ {z \rightarrow z _ {0}} (z - z _ {0}) f (z) 。\tag{2.9}
$$

证明：由于 $z_0$ 是函数 $f(z)$ 的简单极点，因此 $f(z)$ 可展开为

$$
f (z) = \frac {C _ {- 1}}{z - z _ {0}} + \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n}, (0 <   | z - z _ {0} | <   \delta)
$$

则在邻域 $0 < |z - z_0| < \delta$ 内具有极限

$$
\begin{array}{r l} \lim _ {z \to z _ {0}} (z - z _ {0}) f (z) & = \lim _ {z \to z _ {0}} C _ {- 1} + \lim _ {z \to z _ {0}} \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n + 1} \\ & = C _ {- 1} = \operatorname{Res} [ f (z), z _ {0} ] \text {.} \end{array}
$$

如此得证。

例2.14 求函数 $f(z) = \frac{1}{z(z - 2)(z + \mathrm{i})}$ 在各孤立奇点处的留数。

解：函数的孤立奇点为 $z = 0,2, - \mathrm{i}$ ，且都为简单极点，则根据定理2.2，有

$$
\operatorname{Res} [ f (z), 0 ] = \lim _ {z \rightarrow 0} \left[ z \cdot \frac {1}{z (z - 2) (z + \mathrm{i})} \right] = \frac {\mathrm{i}}{2},
$$

$$
\operatorname{Res} [ f (z), 2 ] = \lim _ {z \to 2} \left[ (z - 2) \cdot \frac {1}{z (z - 2) (z + \mathrm{i})} \right] = \frac {1}{2 (2 + \mathrm{i})},
$$

$$
\mathrm{Res} [ f (z), - \mathrm{i} ] = \lim _ {z \to - \mathrm{i}} \left[ (z + \mathrm{i}) \cdot \frac {1}{z (z - 2) (z + \mathrm{i})} \right] = \frac {- \mathrm{i}}{2 + \mathrm{i}}.
$$

定理2.3 设函数 $f(z) = \frac{P(z)}{Q(z)}$ ，其中 $P(z), Q(z)$ 在点 $z_0$ 处解析， $P(z_0) \neq 0, z_0$ 为 $Q(z)$ 的一阶零点，则

$$
\operatorname{Res} [ f (z), z _ {0} ] = \frac {P (z _ {0})}{Q ^ {\prime} (z _ {0})} 。\tag{2.10}
$$

证明：由于 $P(z_0) \neq 0, z_0$ 为 $Q(z)$ 的一阶零点，所以 $z_0$ 为函数 $f(z)$ 的一阶极点。则根据定理2.2，有

$$
\begin{array}{r l} \operatorname{Res} [ f (z), z _ {0} ] & = \lim _ {z \to z _ {0}} (z - z _ {0}) \cdot \frac {P (z)}{Q (z)} = \lim _ {z \to z _ {0}} P (z) \cdot \lim _ {z \to z _ {0}} \frac {z - z _ {0}}{Q (z) - Q (z _ {0})} \\ & = P (z _ {0}) \cdot \left[ \lim _ {z \to z _ {0}} \frac {Q (z) - Q (z _ {0})}{z - z _ {0}} \right] ^ {- 1} = \frac {P (z _ {0})}{Q ^ {\prime} (z _ {0})}. \end{array}
$$

定理得证。

由于 $z_{0}$ 为 $Q(z)$ 的一阶零点，则根据多项式的性质可知 $Q'(z_{0})\neq0$ ，这是因为若假设 $Q(z)=(z-z_{0})q(z)$ ，则根据一阶零点的性质可知 $q(z_{0})\neq0$ 。因为

$$
Q ^ {\prime} (z) = q (z) + \left(z - z _ {0}\right) q ^ {\prime} (z),
$$

所以 $Q'(z_{0})=q(z_{0})\neq0$ 。

例 2.15 求函数在各孤立奇点处的留数：(1) $\frac{z}{\cos z}$ ; (2) $\frac{e^{z}}{1-z^{2}}$ 。

解：(1) 由于该函数的孤立奇点 $z_{k} = k\pi + \frac{\pi}{2} \neq 0 \quad (k \in \mathbb{Z})$ 为简单极点，且 $\cos^{\prime}z = -\sin z$ ，则

$$
\operatorname{Res} \left[ {\frac {z}{\cos z}}, z _ {k} \right] = - {\frac {z _ {k}}{\sin z _ {k}}} = \left\{ \begin{array}{c c} {- k \pi - {\frac {\pi}{2}},} & {k \text {是偶数}} \\ {k \pi + {\frac {\pi}{2}},} & {k \text {是奇数}} \end{array} \right. 。
$$

(2) 由于该函数的孤立奇点 $z = \pm 1$ 为简单极点，且 $(1 - z^2)' = -2z$ ，则

$$
\operatorname{Res} \left[ \frac {\mathrm{e} ^ {z}}{1 - z ^ {2}}, 1 \right] = - \frac {\mathrm{e}}{2}, \quad \operatorname{Res} \left[ \frac {\mathrm{e} ^ {z}}{1 - z ^ {2}}, - 1 \right] = \frac {1}{2 \mathrm{e}} 。
$$

定理2.4 若 $z_0$ 是函数 $f(z)$ 的 $m$ 阶极点，则

$$
\operatorname{Res} [ f (z), z _ {0} ] = \frac {1}{(m - 1) !} \lim _ {z \rightarrow z _ {0}} \frac {\mathrm{d} ^ {m - 1}}{\mathrm{d} z ^ {m - 1}} [ (z - z _ {0}) ^ {m} f (z) ].\tag{2.11}
$$

证明：由于 $z_0$ 是函数 $f(z)$ 的 $m$ 阶极点，即

$$
f (z) = \frac {C _ {- m}}{(z - z _ {0}) ^ {m}} + \dots + \frac {C _ {- 1}}{z - z _ {0}} + \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n},
$$

所以

$$
(z - z _ {0}) ^ {m} f (z) = C _ {- m} + \dots + C _ {- 1} (z - z _ {0}) ^ {m - 1} + \sum_ {n = 0} ^ {+ \infty} C _ {n} (z - z _ {0}) ^ {n + m}.
$$

连续求导直到第 $(m - 1)$ 阶可得

$$
\frac {\mathrm{d} ^ {m - 1}}{\mathrm{d} z ^ {m - 1}} [ (z - z _ {0}) ^ {m} f (z) ] = (m - 1)! C _ {- 1} + \sum_ {n = 0} ^ {+ \infty} A _ {n + m} ^ {n + 1} C _ {n} (z - z _ {0}) ^ {n + 1}.
$$

对上式两边关于 $z \to z_0$ 求极限可得

$$
\begin{array}{r l} \lim _ {z \to z _ {0}} \frac {\mathrm{d} ^ {m - 1}}{\mathrm{d} z ^ {m - 1}} [ (z - z _ {0}) ^ {m} f (z) ] & = (m - 1)! C _ {- 1} \\ & = (m - 1)! \operatorname{Res} [ f (z), z _ {0} ]. \end{array}
$$

等价变换则得式(2.11)。

例2.16 求函数 $f(z) = \frac{\mathrm{e}^z}{z^3}$ 在孤立奇点 $z = 0$ 处的留数。

解：显然， $z = 0$ 是三阶极点，则根据定理2.4，有

$$
\operatorname{Res} [ f (z), 0 ] = \left. \frac {1}{2 !} \lim _ {z \rightarrow 0} \frac {\mathrm{d} ^ {2}}{\mathrm{d} z ^ {2}} \left[ z ^ {3} \cdot \frac {\mathrm{e} ^ {z}}{z ^ {3}} \right]\right| _ {z = 0} = \frac {1}{2} 。
$$

若在简单闭曲线C的内部具有多个孤立奇点 $z_{1},z_{2},\cdots,z_{n}$ ，则根据复合闭路原理即定理1.9，有

$$
\oint_ {C} f (z) \mathrm{d} z = \sum_ {k = 1} ^ {n} \oint_ {C _ {k}} f (z) \mathrm{d} z,\tag{2.12}
$$

其中 $C_{k}$ 为绕孤立奇点 $z_{k}$ 的简单闭曲线 $(k=1,2,\cdots,n)$ ， $C_{k}$ 在C的内部且两两不相交。而根据留数定义即式(2.8)，有

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C _ {i}} f (z) \mathrm{d} z = \operatorname{Res} [ f (z), z _ {i} ] 。\tag{2.13}
$$

结合式(2.12)和式(2.13)，可得如下的留数定理。

定理 2.5 若函数 $f(z)$ 在区域 D 内除有限个孤立奇点 $z_{1}, z_{2}, \cdots, z_{n}$ 外处处解析，曲线 C 是区域 D 内包围各奇点的一条正向简单闭曲线，则

$$
\oint_ {C} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ f (z), z _ {k} ] 。\tag{2.14}
$$

由式(2.12)和式(2.13)，很容易就可以得到该定理的证明，具体过程留给读者自己来完成。

留数定理实际上是Cauchy积分定理的推论，它把沿闭路曲线 $C$ 的积分，归结为求 $C$ 内所有孤立奇点的留数和。因此，若能用一些简便方法把留数求出来，便能解决某类积分的求解问题。

例 2.17 计算下列积分:

(1) $\oint_{|z|=2} \frac{(z+1)\mathrm{d}z}{z(z-1)^2}$ ; (2) $\oint_{|z|=2} \frac{\sin^2 z \mathrm{d}z}{z^2(z-1)}$ ; (3) $\oint_{|z|=1} \frac{\mathrm{d}z}{(z-a)^n(z-b)^n}$ . 

解：(1) 被积函数 $f(z) = \frac{z + 1}{z(z - 1)^2}$ 在圆周 $|z| = 2$ 内具有简单极点 $z = 0$ 和2阶极点 $z = 1$ ，因此

$$
\operatorname{Res} [ f (z), 0 ] = \lim _ {z \rightarrow 0} z \cdot \frac {z + 1}{z (z - 1) ^ {2}} = 1,
$$

$$
\operatorname{Res} [ f (z), 1 ] = \frac {1}{1 !} \lim _ {z \rightarrow 1} \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - 1) ^ {2} \cdot \frac {z + 1}{z (z - 1) ^ {2}} \right] = - 1 。
$$

根据留数定理得

$$
\oint_ {| z | = 2} \frac {z + 1}{z (z - 1) ^ {2}} \mathrm{d} z = 2 \pi \mathrm{i} (1 - 1) = 0 。
$$

(2) 被积函数 $f(z) = \frac{\sin^2 z}{z^2 (z - 1)}$ 在圆周 $|z| = 2$ 内具有简单极点 $z = 1$ 和可去奇点 $z = 0$ ，因此

$$
\operatorname{Res} [ f (z), 0 ] = 0, \quad \operatorname{Res} [ f (z), 1 ] = \lim _ {z \rightarrow 1} (z - 1) \cdot \frac {\sin^ {2} z}{z ^ {2} (z - 1)} = \sin^ {2} 1.
$$

根据留数定理得

$$
\oint_ {| z | = 2} \frac {\sin^ {2} z}{z ^ {2} (z - 1)} \mathrm{d} z = 2 \sin^ {2} 1 \pi \mathrm{i} = (1 - \cos 2) \pi \mathrm{i} 。
$$

(3) 被积函数 $f(z)$ 的孤立奇点为 $z = a, b$ ，且都是 $n$ 阶极点。但是本题需要注意的是，这两个奇点不一定都在圆周 $|z| = 1$ 内部，因此需要讨论。

若 $a, b$ 都不在圆周 $|z| = 1$ 内部，则被积函数 $f(z)$ 是解析的，则原式 $= 0$ 。

若 $a$ 不在圆周 $|z| = 1$ 内部而 $b$ 在其内部，则

$$
\begin{array}{r l} \text {原式} & = 2 \pi \mathrm{i} \operatorname{Res} [ f (z), b ] \\ & = \frac {2 \pi \mathrm{i}}{(n - 1) !} \lim _ {z \to b} \frac {\mathrm{d} ^ {n - 1}}{\mathrm{d} z ^ {n - 1}} \left[ (z - b) ^ {n} \cdot \frac {1}{(z - a) ^ {n} (z - b) ^ {n}} \right] \\ & = (- 1) ^ {n - 1} \frac {A _ {2 n - 2} ^ {n - 1}}{(n - 1) !} (b - a) ^ {- 2 n + 1} 2 \pi \mathrm{i}. \end{array}
$$

若 $b$ 不在圆周 $|z| = 1$ 内部而 $a$ 在其内部，则同理可得

$$
\text { 原式 } = 2 \pi \mathrm{i}   \mathrm{Res} [ f (z), a ] = (- 1) ^ {n - 1} \frac {A _ {2 n - 2} ^ {n - 1}}{(n - 1) !} (a - b) ^ {- 2 n + 1} 2 \pi \mathrm{i}  .
$$

若 $a, b$ 都在圆周 $|z| = 1$ 内部，根据上述结论可知

$$
\operatorname{Res} [ f (z), a ] = - \operatorname{Res} [ f (z), b ],
$$

因此原式 = 0。

定义2.8 若 $z = \infty$ 为函数 $f(z)$ 的孤立奇点，即 $f(z)$ 在圆环域 $R < |z| < +\infty$ 内解析，则记函数 $f(z)$ 在无穷远点的留数为

$$
\operatorname{Res} [ f (z), \infty ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {C ^ {-}} f (z) \mathrm{d} z \quad (C: | z | = \rho),\tag{2.15}
$$

其中 $\rho \geq R, C^{-}$ 可想象成绕无穷远点 $\infty$ 的顺时针圆周。

根据定义，若 $f(z)$ 在圆环域 $R < |z| < +\infty$ 内的Laurent展开式为

$$
f (z) = \sum_ {n = - \infty} ^ {+ \infty} C _ {n} z ^ {n},
$$

则

$$
\operatorname{Res} [ f (z), \infty ] = - C _ {- 1} 。\tag{2.16}
$$

令 $\omega = \frac{1}{z}$ ，则 $\varphi(\omega) = f\left(\frac{1}{z}\right)$ 在 $0 < |\omega| < \frac{1}{R}$ 内解析，且其Laurent展开式为

$$
\varphi (\omega) = \dots + C _ {- m} \omega^ {m} + \dots + C _ {- 1} \omega + C _ {0} + C _ {1} \omega^ {- 1} + \dots ,
$$

简单变形可得

$$
\frac {\varphi (\omega)}{\omega^ {2}} = \dots + C _ {- m} \omega^ {m - 2} + \dots + C _ {- 1} \omega^ {- 1} + C _ {0} \omega^ {- 2} + C _ {1} \omega^ {- 3} + \dots ,
$$

于是有

$$
C _ {- 1} = \operatorname{Res} \left[ \varphi (\omega) \cdot \frac {1}{\omega^ {2}}, 0 \right] = \operatorname{Res} \left[ f \left(\frac {1}{z}\right) \cdot \frac {1}{z ^ {2}}, 0 \right] 。
$$

因此，可得如下无穷远点处留数的计算法则。

定理2.6 若 $z = \infty$ 为函数 $f(z)$ 的孤立奇点，则

$$
\operatorname{Res} [ f (z), \infty ] = - \operatorname{Res} \left[ f \left(\frac {1}{z}\right) \cdot \frac {1}{z ^ {2}}, 0 \right] = - C _ {- 1} 。\tag{2.17}
$$

证明：在此根据定义2.8给出异于上述的另一证明。设 $z = \rho \mathrm{e}^{\mathrm{i}\theta}, z = \frac{1}{\omega}$ ，则

$$
\begin{array}{r l} & {\mathrm{Res} [ f (z), \infty ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {C ^ {-}} f (z) \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \int_ {2 \pi} ^ {0} f (\rho \mathrm{e} ^ {\mathrm{i} \theta}) \rho \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta} \\ & {\qquad = - \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} f \left(\frac {1}{r \mathrm{e} ^ {\mathrm{i} \varphi}}\right) \frac {\mathrm{i}}{r \mathrm{e} ^ {\mathrm{i} \varphi}} \mathrm{d} \varphi} \\ & {\qquad = - \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} f \left(\frac {1}{r \mathrm{e} ^ {\mathrm{i} \varphi}}\right) \frac {1}{(r \mathrm{e} ^ {\mathrm{i} \varphi}) ^ {2}} \mathrm{d} (r \mathrm{e} ^ {\mathrm{i} \varphi})} \\ & {\qquad = - \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = r} f \left(\frac {1}{\omega}\right) \cdot \frac {1}{\omega^ {2}} \mathrm{d} \omega ,} \end{array}
$$

其中 $|\omega| = r$ 取正向，且 $\omega = r\mathrm{e}^{\mathrm{i}\varphi}, r = \frac{1}{\rho}, \varphi = -\theta$ 。由于 $z = \infty$ 为函数 $f(z)$ 的孤立奇点，从而 $f\left(\frac{1}{\omega}\right) \cdot \frac{1}{\omega^2}$ 在 $0 < |\omega| < r$ 内除了 $\omega = 0$ 外没有其他奇点，因此由留数定理可得

$$
- \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = r} f \left(\frac {1}{\omega}\right) \cdot \frac {1}{\omega^ {2}} \mathrm{d} \omega = - \operatorname{Res} \left[ f \left(\frac {1}{\omega}\right) \cdot \frac {1}{\omega^ {2}}, 0 \right] 。
$$

如此该计算法则得证。

需要提醒读者注意的是，即使 $z = \infty$ 是函数 $f(z)$ 的可去奇点，其留数也未必等于0，这是同有限点的留数不一样的地方。如函数 $f(z) = \frac{1}{z}, z = \infty$ 是它的可去奇点，但 $\operatorname{Res}[\frac{1}{z}, \infty] = -C_{-1} = -1 \neq 0$ 。

根据定义2.8，若 $z = \infty$ 为函数 $f(z)$ 的孤立奇点，则

$$
\operatorname{Res} [ f (z), \infty ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {C ^ {-}} f (z) \mathrm{d} z = - \frac {1}{2 \pi \mathrm{i}} \oint_ {C} f (z) \mathrm{d} z.\tag{2.18}
$$

只要 $C:|z| = \rho$ 的半径 $\rho$ 足够大，则函数 $f(z)$ 的所有有限的孤立奇点都将被包含在 $C$ 的内部，而且根据留数定理，有

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C} f (z) \mathrm{d} z = \sum_ {k = 1} ^ {n} \operatorname{Res} [ f (z), z _ {m} ] 。\tag{2.19}
$$

结合式(2.18)和式(2.19)，可以得到如下定理。

定理 2.7 若函数 $f(z)$ 在扩充复平面 $C^{*}$ （包括无穷远点的复平面）上只有有限个孤立奇点 $z_{1}, z_{2}, \cdots, z_{n}, \infty$ ，则 $f(z)$ 在各孤立奇点的留数总和为零。

证明：取充分大的正数 $R$ ，使得所有有限的孤立奇点 $z_{1}, z_{2}, \dots, z_{n}$ 都在圆盘 $|z| < R$ 之内，由式(2.18)和式(2.19)，可知

$$
\sum_ {k = 1} ^ {n} \mathrm{Res} [ f (z), z _ {m} ] = \frac {1}{2 \pi \mathrm{i}} \oint_ {| z | = R} f (z) = - \mathrm{Res} [ f (z), \infty ].
$$

因此，有

$$
\sum_ {k = 1} ^ {n} \operatorname{Res} [ f (z), z _ {m} ] + \operatorname{Res} [ f (z), \infty ] = 0.\tag{2.20}
$$

定理得证。

有了定理2.7，即使不把任何有限孤立奇点的留数求出来，也可以解出在各有限孤立奇点的留数和。

例2.18 求函数 $f(z) = \frac{z^{10}}{(z^4 + 2)^2 (z - 2)^3}$ 在各有限孤立奇点的留数和。

解：函数的有限孤立奇点为3阶极点 $z = 2$ 及2阶极点

$$
z _ {k} = \sqrt [ 4 ]{2} \cdot \mathrm{e} ^ {\frac {2 k + 1}{4} \pi \mathrm{i}}, \quad k = 0, 1, 2, 3 。
$$

显然求出各奇点的留数是比较麻烦的，现在利用定理2.7，有

$$
\operatorname{Res} [ f (z), 2 ] + \sum_ {k = 0} ^ {3} \operatorname{Res} [ f (z), z _ {k} ] = - \operatorname{Res} [ f (z), \infty ],
$$

而

$$
\begin{array}{r l} & {\mathrm{Res} [ f (z), \infty ] = - \mathrm{Res} \left[ f \left(\frac {1}{z}\right) \cdot \frac {1}{z ^ {2}}, 0 \right]} \\ & {\qquad = - \mathrm{Res} \left[ \frac {1}{z (1 + 2 z ^ {4}) ^ {2} (1 - 2 z) ^ {3}}, 0 \right]} \\ & {\qquad = - \lim _ {z \to 0} \left[ z \cdot \frac {1}{z (1 + 2 z ^ {4}) ^ {2} (1 - 2 z) ^ {3}} \right] = - 1,} \end{array}
$$

所以

$$
\operatorname{Res} [ f (z), 2 ] + \sum_ {k = 0} ^ {3} \operatorname{Res} [ f (z), z _ {k} ] = 1 。
$$

若函数在无穷远点的留数比较难求，也可以通过解出所有有限点的留数和来得到。

例2.19 求 $f(z) = \frac{ze^z}{z^2 - 1}$ 在无穷远点的留数。

解：在扩充复平面上函数有三个孤立奇点 $1, -1, \infty$ ，根据公式(2.20)，则

$$
\operatorname{Res} [ f (z), \infty ] = - \operatorname{Res} \left[ \frac {\mathrm{e} ^ {\frac {1}{z}}}{z (1 - z ^ {2})}, 0 \right] 。
$$

然而 $z = 0$ 是 $\frac{\mathrm{e}^{\frac{1}{z}}}{z(1 - z^2)}$ 的本性奇点，必须靠展开式来求得留数，显然，要展开是比较麻烦的。这时可换个角度来考虑，利用有限孤立奇点的留数来求解。

由于 $z = 1, -1$ 都是一阶极点，因此

$$
\mathrm{Res} [ f (z), 1 ] = \left. \frac {z \mathrm{e} ^ {z}}{(z ^ {2} - 1) ^ {\prime}} \right| _ {z = 1} = \left. \frac {z \mathrm{e} ^ {z}}{2 z} \right| _ {z = 1} = \frac {\mathrm{e}}{2},
$$

$$
\operatorname{Res} [ f (z), - 1 ] = \left. \frac {z \mathrm{e} ^ {z}}{(z ^ {2} - 1) ^ {\prime}} \right| _ {z = - 1} = \left. \frac {z \mathrm{e} ^ {z}}{2 z} \right| _ {z = - 1} = \frac {\mathrm{e} ^ {- 1}}{2},
$$

可见，

$$
\begin{array}{r l} \operatorname{Res} [ f (z), \infty ] & = - \operatorname{Res} [ f (z), 1 ] - \operatorname{Res} [ f (z), - 1 ] \\ & = - \frac {\mathrm{e} + \mathrm{e} ^ {- 1}}{2} = - \operatorname{ch} 1 _ {\circ} \end{array}
$$

例2.20 计算积分

(1) $\oint_{|z|=2} \frac{z}{z^4 - 1} \mathrm{d}z$ ; (2) $\oint_{|z|=2} \frac{\mathrm{d}z}{(z + \mathrm{i})^{10}(z - 1)(z - 3)}$ 。 

解：(1) 函数 $f(z) = \frac{z}{z^4 - 1}$ 在 $|z| = 2$ 的内部具有孤立奇点 $z = \pm 1, \pm i$ ，当有限孤立奇点个数比较多时，就考虑利用定理2.7。由于 $z = \infty, z = \pm 1, \pm i$ 是函数 $f(z)$ 在扩充复平面内的所有孤立奇点。因此

$$
\begin{array}{r l} \oint_ {| z | = 2} \frac {z}{z ^ {4} - 1} \mathrm{d} z & = - 2 \pi \mathrm{i} \operatorname{Res} [ f (z), \infty ] \\ & = 2 \pi \mathrm{i} \operatorname{Res} \left[ \frac {z}{1 - z ^ {4}}, 0 \right] = 0. \end{array}
$$

(2) 被积函数 $f(z)$ 具有孤立奇点 $z = -\mathrm{i}, 1, 3, \infty$ ，但在 $|z| = 2$ 的内部只有10阶极点 $z = -\mathrm{i}$ 和简单极点 $z = 1$ ，直接求解比较麻烦，照样利用定理2.7。由于 $z = 3$ 是简单极点， $z = \infty$ 是可去奇点，因此

$$
\begin{array}{r l} \text {原式} & = 2 \pi \mathrm{i} \operatorname{Res} [ f (z), - \mathrm{i} ] + 2 \pi \mathrm{i} [ f (z), 1 ] \\ & = - 2 \pi \mathrm{i} \operatorname{Res} [ f (z), 3 ] - 2 \pi \mathrm{i} \operatorname{Res} [ f (z), \infty ] \\ & = - 2 \pi \mathrm{i} \left[ \frac {1}{2 (3 + \mathrm{i}) ^ {1 0}} + 0 \right] = - \frac {\pi \mathrm{i}}{(3 + \mathrm{i}) ^ {1 0}}. \end{array}
$$

## 2.3 围道积分

留数定理为某些类型的积分计算提供了极为有效的方法。在高等数学以及某些实际问题中，常常需要求出一些定积分或广义积分的值，而这些积分中被积函数的原函数，不能用初等函数表示出来，或即使可以求出原函数，计算也往往比较复杂且有一定的难度。利用留数定理，某些实积分可以转化为计算某些解析函数的孤立奇点的留数，从而简化实变函数定积分的计算，这种方法被称为围道积分法（contour integration）。

围道积分方法就是把实变函数的积分化为复变函数沿围线的积分，然后利用留数定理，使沿围线的积分计算，归结为留数计算。要想使用留数计算，需要两个条件：首先是被积函数与某个解析函数有关；其次，定积分可化为某个沿闭路的积分。本节主要就几个特殊类型举例说明。

## 2.3.1 形如 $\int_0^{2\pi}f(\cos \theta ,\sin \theta)\mathrm{d}\theta$ 的积分

若 $f(\cos \theta, \sin \theta)$ 是关于 $\sin \theta, \cos \theta$ 的有理函数，且关于 $\theta \in [0, 2\pi]$ 是连续的，则当 $\theta$ 经历变程 $[0, 2\pi]$ 时，对应的 $z$ 正好沿圆周正向绕行一周。通常取这个圆为单位圆 $|z| = 1$ 。令 $z = \mathrm{e}^{\mathrm{i}\theta}$ ，则

$$
\left\{ \begin{array}{l} \sin \theta = \frac {\mathrm{e} ^ {\mathrm{i} \theta} - \mathrm{e} ^ {- \mathrm{i} \theta}}{2 \mathrm{i}} = \frac {z ^ {2} - 1}{2 \mathrm{i} z} \\ \cos \theta = \frac {\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta}}{2} = \frac {z ^ {2} + 1}{2 z} \end{array} \right. 。\tag{2.21}
$$

而 $\mathrm{d}z = \mathrm{i}\mathrm{e}^{\mathrm{i}\theta}\mathrm{d}\theta$ 推出 $\mathrm{d}\theta = \frac{\mathrm{d}z}{\mathrm{i}z}$ 。若函数 $f(z)$ 在圆周 $|z| = 1$ 上没有奇点，则

$$
\begin{array}{l} \int_ {0} ^ {2 \pi} f (\cos \theta , \sin \theta) \mathrm{d} \theta = \oint_ {| z | = 1} f \left(\frac {z ^ {2} + 1}{2 z}, \frac {z ^ {2} - 1}{2 \mathrm{i} z}\right) \frac {\mathrm{d} z}{\mathrm{i} z} \\ = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} \left[ \frac {1}{\mathrm{i} z} f \left(\frac {z ^ {2} + 1}{2 z}, \frac {z ^ {2} - 1}{2 \mathrm{i} z}\right), z _ {k} \right] 。 \end{array}\tag{2.22}
$$

例2.21 计算下列积分

(1) $\int_0^{2\pi}\frac{\mathrm{d}\theta}{2 + \sin\theta};$ (2) $\int_0^{2\pi}\frac{\mathrm{d}\theta}{a + \cos\theta} (a > 1);$ (3) $\int_0^{2\pi}\frac{\mathrm{d}\theta}{5 + 3\cos\theta}$ 

解：(1) 令 $z = \mathrm{e}^{\mathrm{i}\theta}$ ，根据式(2.22)可知，

$$
\int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{2 + \sin \theta} = \oint_ {| z | = 1} \frac {2 \mathrm{d} z}{z ^ {2} + 4 \mathrm{i} z - 1} 。
$$

被积函数 $f(z) = \frac{2}{z^2 + 4\mathrm{i}z - 1}$ 有 $z_{1} = (-2 + \sqrt{3})\mathrm{i}, z_{2} = (-2 - \sqrt{3})\mathrm{i}$ 两个一阶极点。显然 $|z_1| < 1, |z_2| > 1$ ，即 $f(z)$ 在单位圆 $|z| = 1$ 内部只有一个简单极点 $z_{1}$ ，则由留数定理，有

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{2 + \sin \theta} & = 2 \pi \mathrm{i} \operatorname{Res} [ f (z), (- 2 + \sqrt {3}) \mathrm{i} ] \\ & = 2 \pi \mathrm{i} \left. \frac {2}{(z ^ {2} + 4 \mathrm{i} z - 1) ^ {\prime}} \right| _ {z = (- 2 + \sqrt {3}) \mathrm{i}} = \frac {2 \sqrt {3}}{3} \pi . \end{array}
$$

(2) 令 $z = \mathrm{e}^{\mathrm{i}\theta}$ , 根据式(2.22)可知,

$$
\int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{a + \cos \theta} = \frac {2}{\mathrm{i}} \oint_ {| z | = 1} \frac {1}{z ^ {2} + 2 a z + 1} \mathrm{d} z 。
$$

被积函数 $f(z) = \frac{1}{z^2 + 2az + 1}$ 有一阶极点 $z = \sqrt{a^2 - 1} - a (z = -\sqrt{a^2 - 1} - a$ 不在单位圆 $|z| = 1$ 内部，舍去），则由留数定理，有

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{a + \cos \theta} & = 2 \pi \mathrm{i} \cdot \frac {2}{\mathrm{i}} \cdot \operatorname{Res} [ f (z), \sqrt {a ^ {2} - 1} - a ] \\ & = 4 \pi \left. \frac {1}{(z ^ {2} + 2 a z + 1) ^ {\prime}} \right| _ {z = \sqrt {a ^ {2} - 1} - a} = \frac {2 \pi}{\sqrt {a ^ {2} - 1}}. \end{array}
$$

(3) 根据(2)直接可得答案为 $\frac{\pi}{2}$ 。

## 2.3.2 形如 $\int_{\mathbb{R}} R(z) \mathrm{d}z$ 的积分

讨论一类多项式的比值 $R(x)$ 的积分，即

$$
R (z) = \frac {P (z)}{Q (z)} = \frac {z ^ {n} + a _ {1} z ^ {n - 1} + \cdots + a _ {n}}{z ^ {m} + a _ {1} z ^ {m - 1} + \cdots + a _ {m}},
$$

其中 $P(z), Q(z)$ 不可再通约，且满足

(1) $Q(z)$ 比 $P(z)$ 至少高两次，即 $m - n \geq 2$ 

(2) 不存在 $x \in \mathbb{R}$ , 使得 $Q(x) = 0$ (或称 $R(z)$ 在实轴上没有奇点),

(3) $R(z)$ 在上半平面 $\mathrm{Im}(z) > 0$ 内的极点为 $z_{1}, z_{2}, \cdots, z_{n}$ ，则积分

$$
\int_ {\mathbb {R}} R (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ R (z), z _ {k} ] 。\tag{2.23}
$$

在此，简单证明上述计算法则。取积分路径 $C_{r}$ 为辅助曲线，如图2.1所示， $C_{r}$ 为上半圆周 $z = r e^{i\theta} (0 \leq \theta \leq \pi)$ ，显然 $C_{r}$ 与直线段 $-r \to r$ 组成一条简单闭曲线，且只要r足够大，就能包含 $R(z)$ 在上半平面的所有极点 $z_{k}$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/3289ee0b0258e8ca50f80fe44aa7733687760ea0a5c0984b9a122e2e5dd07490.jpg)


根据留数定理可知

图 2.1 圈道积分第二型

$$
\int_ {- r} ^ {r} R (z) \mathrm{d} z + \int_ {C _ {r}} R (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum \operatorname{Res} [ R (z), z _ {k} ] 。
$$

在 $C_r$ 上令 $z = r\mathrm{e}^{\mathrm{i}\theta}$ ，则有

$$
\int_ {C _ {r}} R (z) \mathrm{d} z = \int_ {C _ {r}} \frac {P (z)}{Q (z)} \mathrm{d} z = \int_ {0} ^ {\pi} \frac {P (r e ^ {i \theta}) i r e ^ {i \theta}}{Q (r e ^ {i \theta})} \mathrm{d} \theta 。
$$

由于 $Q(z)$ 比 $P(z)$ 至少高两次，则

$$
\lim _ {r \rightarrow + \infty} \frac {P (r e ^ {i \theta}) i r e ^ {i \theta}}{Q (r e ^ {i \theta})} = \lim _ {| z | \rightarrow + \infty} \frac {i z P (z)}{Q (z)} = 0.
$$

因此，

$$
\begin{array}{r l}\int_ {\mathbb {R}} R (z) \mathrm{d} z&= \lim _ {r \rightarrow + \infty} \left[ \int_ {- r} ^ {r} R (z) \mathrm{d} z + \int_ {C _ {r}} R (z) \mathrm{d} z \right]\\&= 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ R (z), z _ {k} ] _ {\circ}\end{array}
$$

则式(2.23)得证。

若 $R(x)$ 是偶函数，则

$$
\int_ {\mathbb {R} ^ {+}} R (z) \mathrm{d} z = \frac {1}{2} \int_ {\mathbb {R}} R (z) \mathrm{d} z = \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ R (z), z _ {k} ] 。
$$

例2.22 计算积分 (1) $\int_{\mathbb{R}} \frac{\mathrm{d}x}{(1 + x^2)^2}$ ; (2) $\int_{\mathbb{R}} \frac{x^2 - x + 2}{x^4 + 10x^2 + 9} \mathrm{d}x$ 。

解:(1)由于分母 $(1+x^{2})^{2}$ 没有实数解,且 $\frac{1}{(1+z^{2})^{2}}$ 在上半平面只有唯一的2阶极点z=i,因此根据式(2.23)可得

$$
\begin{array}{r l}\int_ {\mathbb {R}} \frac {\mathrm{d} x}{(1 + x ^ {2}) ^ {2}}&= 2 \pi \mathrm{i} \operatorname{Res} \left[ \frac {1}{(1 + z ^ {2}) ^ {2}}, \mathrm{i} \right]\\&= 2 \pi \mathrm{i} \lim _ {z \rightarrow \mathrm{i}} \frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - \mathrm{i}) ^ {2} \frac {1}{(1 + z ^ {2}) ^ {2}} \right] = \frac {\pi}{2}.\end{array}
$$

(2) 首先验证分母 $x^4 + 10x^2 + 9 = (z^2 + 1)(z^2 + 9)$ 没有实数解，且 $\frac{z^2 - z + 2}{x^4 + 10x^2 + 9}$ 在上半平面有两个简单极点 $z_1 = \mathrm{i}, z_2 = 3\mathrm{i}$ 。由于

$$
\begin{array}{l}\operatorname{Res} \left[ \frac {z ^ {2} - z + 2}{z ^ {4} + 1 0 z ^ {2} + 9}, \mathrm{i} \right] = \lim _ {z \rightarrow \mathrm{i}} (z - \mathrm{i}) \frac {z ^ {2} - z + 2}{z ^ {4} + 1 0 z ^ {2} + 9} = - \frac {1 + \mathrm{i}}{1 6},\\\operatorname{Res} \left[ \frac {z ^ {2} - z + 2}{z ^ {4} + 1 0 z ^ {2} + 9}, 3 \mathrm{i} \right] = \lim _ {z \rightarrow 3 \mathrm{i}} (z - 3 \mathrm{i}) \frac {z ^ {2} - z + 2}{z ^ {4} + 1 0 z ^ {2} + 9} = \frac {3 - 7 \mathrm{i}}{4 8}.\end{array}
$$

因此

$$
\int_ {\mathbb {R}} \frac {x ^ {2} - x + 2}{x ^ {4} + 1 0 x ^ {2} + 9} \mathrm{d} x = 2 \pi \mathrm{i} \left(- \frac {1 + \mathrm{i}}{1 6} + \frac {3 - 7 \mathrm{i}}{4 8}\right) = \frac {5 \pi}{1 2} 。
$$

## 2.3.3 形如 $\int_{\mathbb{R}} R(x) \mathrm{e}^{\mathrm{i}ax} \mathrm{d}x (a > 0)$ 的积分

讨论形如 $R(x)\mathrm{e}^{\mathrm{i}ax}(a > 0)$ 函数的积分，其中 $R(x) = \frac{P(x)}{Q(x)}$ 是真分式，且没有实数零点。为了得出这种函数的积分计算法则，先介绍Jordan引理。

引理2.1（Jordan引理）设函数 $g(z)$ 在实轴上解析，且在上半平面 $\operatorname{Im}(z) \geq 0$ 内有有限个孤立奇点； $C_r$ 是以原点为中心， $r$ 为半径的上半圆周，且在上半平面满足 $\lim_{z \to \infty} g(z) = 0$ ，则

$$
\lim _ {r \rightarrow + \infty} \int_ {C _ {r}} g (z) \mathrm{e} ^ {\mathrm{i} a z} \mathrm{d} z = 0 \quad (a > 0) 。\tag{2.24}
$$

证明：由 $\lim_{z\to \infty}g(z) = 0$ ，对于任意 $\varepsilon >0$ ，存在 $r_0(\varepsilon) > 0$ ，使得当 $r > r_0(\varepsilon) > 0$ 时，对任意 $z\in C_r$ ，有 $|g(z)| < \varepsilon$ 。因此令 $z = re^{\mathrm{i}\theta}$ ，则有

$$
\begin{array}{l} \left| \int_ {C _ {r}} g (z) \mathrm{e} ^ {\mathrm{i} a z} \mathrm{d} z \right| = \left| \int_ {0} ^ {\pi} g (r \mathrm{e} ^ {\mathrm{i} \theta}) \mathrm{e} ^ {\mathrm{i} a r \mathrm{e} ^ {\mathrm{i} \theta}} r \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{i} \mathrm{d} \theta \right| \\ \leq r \int_ {0} ^ {\pi} g (r \mathrm{e} ^ {\mathrm{i} \theta}) | \mathrm{e} ^ {\mathrm{i} a r (\cos \theta + \mathrm{i} \sin \theta)} | \cdot | \mathrm{e} ^ {\mathrm{i} \theta} | \cdot | \mathrm{i} | \mathrm{d} \theta \\ \leq r \varepsilon \int_ {0} ^ {\pi} | \mathrm{e} ^ {- a r \sin \theta} \cdot \mathrm{e} ^ {\mathrm{i} a r \cos \theta} | \mathrm{d} \theta \\ \leq r \varepsilon \int_ {0} ^ {\pi} \mathrm{e} ^ {- a r \sin \theta} \mathrm{d} \theta \\ = 2 r \varepsilon \int_ {0} ^ {\frac {\pi}{2}} \mathrm{e} ^ {- a r \sin \theta} \mathrm{d} \theta 。 \end{array}
$$

最后一个等式是根据正弦函数 $\sin \theta$ 在 $[0, \pi]$ 内关于 $\frac{\pi}{2}$ 的对称性质而得到的。进一步假设

$$
\varphi (\theta) = \sin \theta - \frac {2 \theta}{\pi},
$$

根据微积分的知识很容易可以证得，当 $\theta \in [0, \frac{\pi}{2}]$ 时， $\varphi(\theta) \geq 0$ 。因此

$$
\begin{array}{r l} \left| \int_ {C _ {r}} g (z) \mathrm{e} ^ {\mathrm{i} a z} \mathrm{d} z \right| & \leq 2 r \varepsilon \int_ {0} ^ {\frac {\pi}{2}} \mathrm{e} ^ {- a r \sin \theta} \mathrm{d} \theta \\ & \leq 2 r \varepsilon \int_ {0} ^ {\frac {\pi}{2}} \mathrm{e} ^ {- 2 a r \theta / \pi} \mathrm{d} \theta \\ & = \frac {\pi \varepsilon}{a} (1 - \mathrm{e} ^ {- a r}) <   \frac {\pi \varepsilon}{a}. \end{array}
$$

可见，式(2.24)得证。

有了Jordan引理，就可以给出如下的计算法则。

对于函数 $R(x)\mathrm{e}^{\mathrm{i}ax}(a>0)$ ，若 $P(z)$ ， $Q(z)$ 不可再通约，且满足

(1) $R(x) = \frac{P(x)}{Q(x)}$ 是真分式，即 $\lim_{x\to \infty}R(x) = 0,$ 

(2) $R(x)$ 没有实数奇点（或称实轴上没有奇点），

(3) $R(x)e^{iax}$ 在上半平面具有孤立奇点 $z_{1}, z_{2}, \cdots, z_{n}$ ，则有（参照图2.1）

$$
\begin{array}{r l}\int_ {\mathbb {R}} \frac {P (x)}{Q (x)} \mathrm{e} ^ {\mathrm{i} a x} \mathrm{d} x&= \lim _ {r \rightarrow + \infty} \left[ \int_ {- r} ^ {r} \frac {P (x)}{Q (x)} \mathrm{e} ^ {\mathrm{i} a x} \mathrm{d} x + \int_ {C _ {r}} \frac {P (x)}{Q (x)} \mathrm{e} ^ {\mathrm{i} a x} \mathrm{d} x \right]\\&= 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} \left[ \frac {P (z)}{Q (z)} \mathrm{e} ^ {\mathrm{i} a z}, z _ {k} \right].\end{array}
$$

注意到

$$
\mathrm{e} ^ {\mathrm{i} a x} = \cos a x + \mathrm{i} \sin a x,
$$

因此，将上式分成实部和虚部，又可得到积分

$$
\int_ {\mathbb {R}} \frac {P (x)}{Q (x)} \cos a x \mathrm{d} x \quad \text {和} \quad \int_ {\mathbb {R}} \frac {P (x)}{Q (x)} \sin a x \mathrm{d} x
$$

的计算法则。

例2.23 当 $a \neq 0$ 时，计算积分 (1) $\int_{\mathbb{R}} \frac{\cos x}{x^2 + a^2} \mathrm{d}x;$ (2) $\int_{\mathbb{R}} \frac{\sin x}{x^2 + a^2} \mathrm{d}x.$ 

解：根据 $\mathrm{e}^{\mathrm{i}x} = \cos x + \mathrm{i}\sin x$ 可知，(1)和(2)可以合二为一。容易验证，函数 $f(z) = \frac{\mathrm{e}^{\mathrm{i}z}}{z^2 + a^2}$ 满足： $x^{2} + a^{2} = 0$ 没有实数解， $\lim_{x\to \infty}\frac{1}{x^2 + a^2} = 0$ ，在上半平面函数 $f(z) = \frac{\mathrm{e}^{\mathrm{i}z}}{z^2 + a^2}$ 具有一阶极点 $z = |a|\mathrm{i}$ ，因此根据上述计算法则，有

$$
\begin{array}{r l} \int_ {\mathbb {R}} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x ^ {2} + a ^ {2}} \mathrm{d} x & = 2 \pi \mathrm{i} \operatorname{Res} [ f (z), | a | \mathrm{i} ] = 2 \pi \mathrm{i} \left. \frac {\mathrm{e} ^ {\mathrm{i} z}}{2 z} \right| _ {z = | a | \mathrm{i}} \\ & = 2 \pi \mathrm{i} \frac {\mathrm{e} ^ {- | a |}}{2 | a | \mathrm{i}} = \frac {\pi \mathrm{e} ^ {- | a |}}{| a |} + 0 \mathrm{i}. \end{array}
$$

比较实部和虚部可得

$$
\int_ {\mathbb {R}} \frac {\cos x}{x ^ {2} + a ^ {2}} \mathrm{d} x = \frac {\pi \mathrm{e} ^ {- | a |}}{| a |}, \quad \int_ {\mathbb {R}} \frac {\sin x}{x ^ {2} + a ^ {2}} \mathrm{d} x = 0.
$$

## 2.3.4 $R(z)$ 在实轴上有孤立奇点的情形

前两种情形都要求被积函数中的 $R(z)$ 在实轴上没有孤立奇点，则很自然地，读者要问，若 $R(z)$ 在实轴上有孤立奇点，又该如何？在此只给出计算公式，至于证明，读者可以根据前面的叙述自己补充完整。

若函数 $f(z)$ 在上半平面的奇点为 $z_{1}, z_{2}, \cdots, z_{n}$ ，且在实轴上也具有奇点 $x_{1}, x_{2}, \cdots, x_{m}$ ，则这时有计算法则

$$
\int_ {\mathbb {R}} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} [ f (z), z _ {k} ] + \pi \mathrm{i} \sum_ {i = 1} ^ {m} \operatorname{Res} [ f (z), x _ {i} ] 。\tag{2.25}
$$

例2.24 计算积分 $\int_{\mathbb{R}} \frac{\sin x}{x} \mathrm{d}x$ 。

解：令 $f(z) = \frac{\mathrm{e}^{\mathrm{i}z}}{z}$ ，该函数在上半平面没有奇点，且在实轴上有唯一一阶极点 $x = 0$ ，因此

$$
\begin{array}{r l}\int_ {\mathbb {R}} \frac {\mathrm{e} ^ {\mathrm{i} x}}{x} \mathrm{d} x&= 2 \pi \mathrm{i} \cdot 0 + \pi \mathrm{i} \operatorname{Res} \left[ \frac {\mathrm{e} ^ {\mathrm{i} z}}{z}, 0 \right]\\&= \pi \mathrm{i} \lim _ {z \rightarrow 0} z \cdot \frac {\mathrm{e} ^ {\mathrm{i} z}}{z} = \pi \mathrm{i}.\end{array}
$$

注意到 $\mathrm{e}^{\mathrm{i}x} = \cos x + \mathrm{i}\sin x$ ，比较实部和虚部，可得

$$
\int_ {\mathbb {R}} \frac {\cos x}{x} \mathrm{d} x = 0, \quad \int_ {\mathbb {R}} \frac {\sin x}{x} \mathrm{d} x = \pi 。
$$

由例2.24，根据偶函数性质，可知

$$
\int_ {\mathbb {R} ^ {+}} \frac {\sin x}{x} \mathrm{d} x = \frac {\pi}{2} 。
$$

这个积分被称为Dirichlet积分，可应用于物理学中的阻尼振动。

例2.25 证明： $\int_{\mathbb{R}^+}\sin x^2\mathrm{d}x = \int_{\mathbb{R}^+}\cos x^2\mathrm{d}x = \frac{1}{2}\sqrt{\frac{\pi}{2}}$ 

证明：考虑函数 $\mathrm{e}^{\mathrm{i}z^2}$ ，当 $z = x$ 时，有

$$
\mathrm{e} ^ {\mathrm{i} x ^ {2}} = \cos x ^ {2} + \mathrm{i} \sin x ^ {2},
$$

其实部和虚部分别就是我们所要求证积分的被积函数。如图2.2所示，取积分闭曲线为一半径为 $r$ 的 $\frac{\pi}{4}$ 扇形的边界。由于 $e^{iz^2}$ 在该闭曲线内部解析，所以

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/4ebc8296b0eb74673cf7bb100fbf341b3aa7e62ab193dd9038bc93b366e788b3.jpg)


$$
\oint_ {C} \mathrm{e} ^ {\mathrm{i} z ^ {2}} \mathrm{d} z = 0,
$$

图2.2 例2.25示意图

即

$$
\int_ {O A} \mathrm{e} ^ {\mathrm{i} z ^ {2}} \mathrm{d} z + \int_ {\widehat {A B}} \mathrm{e} ^ {\mathrm{i} z ^ {2}} \mathrm{d} z + \int_ {B O} \mathrm{e} ^ {\mathrm{i} z ^ {2}} \mathrm{d} z = 0 。\tag{2.26}
$$

在OA上， $z = x\in [0,r]$ ；在 $\widehat{AB}$ 上，令 $z = Re^{\mathrm{i}\theta},\theta \in [0,\frac{\pi}{4} ]$ ；在BO上，令 $z = r\mathrm{e}^{\mathrm{i}\frac{\pi}{4}}$ $r\in [0,R]$ 。因此，式(2.26)可变为

$$
\int_ {0} ^ {R} \mathrm{e} ^ {\mathrm{i} x ^ {2}} \mathrm{d} x + \int_ {0} ^ {\frac {\pi}{4}} \mathrm{e} ^ {\mathrm{i} R ^ {2} \mathrm{e} ^ {\mathrm{i} 2 \theta}} R \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta + \int_ {R} ^ {0} \mathrm{e} ^ {\mathrm{i} r ^ {2} \mathrm{e} ^ {\mathrm{i} \frac {\pi}{2}}} \mathrm{e} ^ {\mathrm{i} \frac {\pi}{4}} \mathrm{d} r = 0,
$$

即

$$
\int_ {0} ^ {R} \mathrm{e} ^ {\mathrm{i} x ^ {2}} \mathrm{d} x = \mathrm{e} ^ {\mathrm{i} \frac {\pi}{4}} \int_ {0} ^ {R} \mathrm{e} ^ {- r ^ {2}} \mathrm{d} r - \int_ {0} ^ {\frac {\pi}{4}} \mathrm{e} ^ {\mathrm{i} R ^ {2} \cos 2 \theta - R ^ {2} \sin 2 \theta} R \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta 。
$$

由于

$$
\begin{array}{c} \lim _ {R \to + \infty} \mathrm{e} ^ {\mathrm{i} \frac {\pi}{4}} \int_ {0} ^ {R} \mathrm{e} ^ {- r ^ {2}} \mathrm{d} r = \mathrm{e} ^ {\mathrm{i} \frac {\pi}{4}} \frac {\sqrt {2}}{2} \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- r ^ {2}} \mathrm{d} (\sqrt {2} r) \\ = \frac {\sqrt {2 \pi}}{4} (1 + \mathrm{i}), \end{array}
$$

且

$$
\begin{array}{r l}\left| \int_ {0} ^ {\frac {\pi}{4}} \mathrm{e} ^ {\mathrm{i} R ^ {2} \cos 2 \theta - R ^ {2} \sin 2 \theta} R \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta \right|&\leq \int_ {0} ^ {\frac {\pi}{4}} | \mathrm{e} ^ {\mathrm{i} R ^ {2} \cos 2 \theta} | \cdot | \mathrm{e} ^ {- R ^ {2} \sin 2 \theta} | \cdot | R \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} | \mathrm{d} \theta\\&\leq R \int_ {0} ^ {\frac {\pi}{4}} | \mathrm{e} ^ {- R ^ {2} \sin 2 \theta} | \mathrm{d} \theta \leq R \int_ {0} ^ {\frac {\pi}{4}} \mathrm{e} ^ {- \frac {4}{\pi} R ^ {2} \theta} \mathrm{d} \theta\\&= \frac {\pi}{4 R} (1 - \mathrm{e} ^ {- R ^ {2}}) \rightarrow 0 (R \rightarrow + \infty).\end{array}
$$

最后一个不等式是由 $\frac{4\theta}{\pi} \leq \sin 2\theta, \theta \in [0, \frac{\pi}{4}]$ 得到的。综合以上各式，可得

$$
\begin{array}{r l}\int_ {\mathbb {R} ^ {+}} \mathrm{e} ^ {\mathrm{i} x ^ {2}} \mathrm{d} x&= \int_ {\mathbb {R} ^ {+}} (\cos x ^ {2} + \mathrm{i} \sin x ^ {2}) \mathrm{d} x\\&= \lim _ {R \rightarrow + \infty} \int_ {0} ^ {R} (\cos x ^ {2} + \mathrm{i} \sin x ^ {2}) \mathrm{d} x\\&= \frac {\sqrt {2 \pi}}{4} (1 + \mathrm{i}) = \frac {\sqrt {2 \pi}}{4} + \mathrm{i} \frac {\sqrt {2 \pi}}{4},\end{array}
$$

根据实部和虚部分别相等，则有

$$
\int_ {\mathbb {R} ^ {+}} \sin x ^ {2} \mathrm{d} x = \int_ {\mathbb {R} ^ {+}} \cos x ^ {2} \mathrm{d} x = \frac {\sqrt {2 \pi}}{4} = \frac {1}{2} \sqrt {\frac {\pi}{2}} 。
$$

这两个积分称为Fresnel积分，它们在光学研究中有所应用。

## 2.4 对数留数与辐角原理*

上一节介绍了利用留数理论来计算某些类型的定积分，在这一节里，仍以留数理论为依据来介绍对数留数与辐角原理。这有助于判断一个方程 $f(z)=0$ 各个根的所在范围，这对研究运动的稳定性是很有用的。

定义2.9 具有下列形式的积分称为 $f(z)$ 关于闭曲线 $C$ 的对数留数(logarithm residue):

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z 。\tag{2.27}
$$

显然，对数留数就是函数 $f(z)$ 的对数的导数 $\frac{f'(z)}{f(z)}$ 在它位于闭曲线C内的孤立奇点处的留数的代数和。

需要注意的是，闭曲线 $C$ 并不一定是简单闭合的。关于对数留数，有下面的重要定理。

定理2.8 若函数 $f(z)$ 在简单闭曲线 $C$ 上解析且不为零，在 $C$ 的内部除去有限个极点以外也处处解析，则

$$
\oint_ {C} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = 2 \pi \mathrm{i} (N - P),\tag{2.28}
$$

其中 $N$ 为函数 $f(z)$ 在 $C$ 内零点的总个数， $P$ 为函数 $f(z)$ 在 $C$ 内极点的总个数，且简单闭曲线 $C$ 取正向。（应特别注意的是，在计算零点和极点的个数的时候， $m$ 阶的零点或极点应算作 $m$ 个零点或极点。）

证明：设函数 $f(z)$ 在 $C$ 内有一个 $n_k$ 级的孤立零点 $z_k$ ，则在 $z_k$ 的邻域 $\left|z - z_k\right| < \delta$ 内，有

$$
f (z) = \left(z - z _ {k}\right) ^ {n _ {k}} \varphi (z),
$$

其中 $\varphi(z)$ 是该邻域内的解析函数且 $\varphi(z_k) \neq 0$ ，又由零点 $z_k$ 的孤立性，可知在此邻域内对任意 $z$ 都有 $\varphi(z) \neq 0$ ，则

$$
f ^ {\prime} (z) = n _ {k} \left(z - z _ {k}\right) ^ {n _ {k} - 1} \varphi (z) + \left(z - z _ {k}\right) ^ {n _ {k}} \varphi^ {\prime} (z) 。
$$

因此在去心邻域 $0 < |z - z_k| < \delta$ 内，有

$$
\frac {f ^ {\prime} (z)}{f (z)} = \frac {n _ {k}}{z - z _ {k}} + \frac {\varphi^ {\prime} (z)}{\varphi (z)} 。\tag{2.29}
$$

由于在 $|z-z_{k}|<\delta$ 内 $\varphi(z)$ 解析，因而 $\varphi'(z)$ 也是解析的，且 $\varphi(z)\neq0$ ，所以 $\frac{\varphi'(z)}{\varphi(z)}$ 是该邻域内的解析函数。由式(2.29)可知， $z_{k}$ 是 $\frac{f'(z)}{f(z)}$ 的简单极点且留数为 $n_{k}$ 。

另一方面，设函数 $f(z)$ 在闭曲线 $C$ 内有一个 $p_k$ 级的极点 $z_k'$ ，则在 $z_k'$ 的去心邻域 $0 < |z - z_k'| < \delta'$ 内，有

$$
f (z) = \frac {1}{(z - z _ {k} ^ {\prime}) ^ {p _ {k}}} \psi (z),
$$

其中 $\psi(z)$ 是邻域 $|z - z_k| < \delta'$ 内的解析函数且 $\psi(z_k') \neq 0$ ，又由奇点 $z_k'$ 的孤立性，可知在此邻域内对任意 $z$ 都有 $\psi(z) \neq 0$ ，则

$$
f ^ {\prime} (z) = - p _ {k} \left(z - z _ {k} ^ {\prime}\right) ^ {- p _ {k} - 1} \psi (z) + \left(z - z _ {k} ^ {\prime}\right) ^ {- p _ {k}} \psi^ {\prime} (z) 。
$$

因此在去心邻域 $0 < |z - z_k'| < \delta'$ 内，有

$$
\frac {f ^ {\prime} (z)}{f (z)} = \frac {- p _ {k}}{z - z _ {k} ^ {\prime}} + \frac {\psi^ {\prime} (z)}{\psi (z)} 。\tag{2.30}
$$

由于在 $|z-z_{k}^{\prime}|<\delta^{\prime}$ 内 $\psi(z)$ 解析，因而 $\psi^{\prime}(z)$ 也是解析的，且 $\psi(z)\neq0$ ，所以 $\frac{\psi^{\prime}(z)}{\psi(z)}$ 是该邻域内的解析函数。由式(2.30)可知， $z_{k}^{\prime}$ 是 $\frac{f^{\prime}(z)}{f(z)}$ 的简单极点且留数为 $-p_{k}$ 。

若 $f(z)$ 在C内有k个阶数分别为 $n_{1},n_{2},\cdots,n_{k}$ 的零点 $z_{1},z_{2},\cdots,z_{k}$ 和m个阶数分别为 $p_{1},p_{2},\cdots,p_{m}$ 的极点 $z_{1}^{\prime},z_{2}^{\prime},\cdots,z_{m}^{\prime}$ ，则根据留数定理和上述论证可知

$$
\begin{array}{r l} \oint_ {C} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z & = 2 \pi \mathrm{i} \sum_ {i = 1} ^ {k} \left[ \frac {f ^ {\prime} (z)}{f (z)}, z _ {i} \right] + 2 \pi \mathrm{i} \sum_ {i = 1} ^ {m} \left[ \frac {f ^ {\prime} (z)}{f (z)}, z _ {i} ^ {\prime} \right] \\ & = 2 \pi \mathrm{i} \sum_ {i = 1} ^ {k} n _ {i} - 2 \pi \mathrm{i} \sum_ {i = 1} ^ {m} p _ {i} \\ & = 2 \pi \mathrm{i} (N - P) 。 \end{array}
$$

如此定理得证。

例 2.26 计算下列积分 $(C:|z|=3)$ :

(1) $\oint_{C} \frac{1}{z} \mathrm{d}z$ ; (2) $\oint_{C} \frac{z}{z^2 - 1} \mathrm{d}z$ ; (3) $\oint_{C} \tan z \mathrm{d}z$ ; (4) $\oint_{C} \frac{1}{z(z + 1)} \mathrm{d}z$ 。 

解：(1) 令 $f(z) = z$ ，则 $f'(z) = 1$ ， $f(z)$ 在 $|z| = 3$ 内只有一个一阶零点 $z = 0$ 且没有奇点（即没有极点），因此根据式(2.28)，有

$$
\oint_ {C} \frac {1}{z} \mathrm{d} z = 2 \pi \mathrm{i} (1 - 0) = 2 \pi \mathrm{i} 。
$$

(2) 令 $f(z) = z^2 - 1$ ，则 $f'(z) = 2z$ ， $f(z)$ 在 $|z| = 3$ 内只有两个一阶零点 $z = \pm 1$ 且没有奇点（即没有极点），因此根据式(2.28)，有

$$
\oint_ {C} \frac {z}{z ^ {2} - 1} \mathrm{d} z = \frac {1}{2} \oint_ {C} \frac {2 z}{z ^ {2} - 1} \mathrm{d} z = \frac {1}{2} 2 \pi \mathrm{i} (2 - 0) = 2 \pi \mathrm{i} 。
$$

(3) 由于

$$
\tan z = \frac {\sin z}{\cos z},
$$

令 $f(z)=\cos z$ ，则 $f'(z)=-\sin z$ ，且 $f(z)$ 在 $|z|=3$ 内只有两个一阶零点 $z=\pm\frac{\pi}{2}$ 且没有奇点（即没有极点），因此根据式(2.28)，有

$$
\oint_ {C} \tan z \mathrm{d} z = - \oint_ {C} \frac {\sin z}{\cos z} \mathrm{d} z = - 2 \pi \mathrm{i} (2 - 0) = - 4 \pi \mathrm{i} 。
$$

(4) 由于

$$
\frac {1}{z (z + 1)} = \frac {1}{z} - \frac {1}{z + 1},
$$

且 $z' = (z + 1)' = 1$ 。由于 $z + 1$ 在 $|z| = 3$ 内只有一个一阶零点 $z = -1$ 且没有奇点（即没有极点），因此根据公式(2.28)和本例问题(1)，有

$$
\oint_ {C} \frac {1}{z (z + 1)} \mathrm{d} z = \oint_ {C} \frac {1}{z} \mathrm{d} z - \oint_ {C} \frac {1}{z + 1} \mathrm{d} z = 2 \pi \mathrm{i} - 2 \pi \mathrm{i} = 0.
$$

现在来解释一下式(2.28)左端的几何意义。为此，将对数留数改写为

$$
\frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {\mathrm{d}}{\mathrm{d} z} \ln f (z) \mathrm{d} z 。
$$

当 $z$ 从闭曲线 $C$ （ $C$ 不一定是简单闭合的）上某点 $z_0$ 出发，沿 $C$ 的正向绕行一周而回到原出发点 $z_0$ 时， $\ln f(z)$ 连续地变化，其实部 $\ln |f(z)|$ 从 $\ln |f(z_0)|$ 开始连续变化最后又回到 $\ln |f(z_0)|$ ，但其虚部通常不回到原来的值 $\arg f(z_0)$ 。令 $\varphi_0 = \ln |f(z_0)|$ ， $\varphi_1$ 为其绕行后的值，因此

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \oint_ {C} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{i}} \left([ \ln | f (z _ {0}) | + \mathrm{i} \varphi_ {1} ] - [ \ln | f (z _ {0}) | + \mathrm{i} \varphi_ {0} ]\right) \\ & = \frac {\varphi_ {1} - \varphi_ {0}}{2 \pi} = \frac {1}{2 \pi} \triangle_ {c} \arg f (z), \end{array}
$$

其中 $\triangle_{c}\arg f(z)$ 表示 $z$ 沿 $C^+$ 绕行一周后 $\arg f(z)$ 的改变量，其为 $2\pi$ 的整数倍，即

$$
\triangle_ {c} \arg f (z) = 2 \pi (N - P) 。
$$

该式可以表述为： $f(z)$ 在 $C$ 内零点个数减去极点个数，等于当点 $z$ 沿曲线 $C$ 正向移动一周时， $z$ 的像 $\omega = f(z)$ 绕原点转动的圈数。

特别地，当 $f(z)$ 在C内解析时，极点不存在，此时P=0， $\triangle_{c}\arg f(z)=2\pi N$ 。利用该式可以计算解析函数在闭曲线C内的零点个数。总结上述论证，可得如下的辐角原理。

定理2.9（辐角原理）若函数 $f(z)$ 在闭曲线 $C$ 上解析且不为零，在 $C$ 的内部除去有限个极点以外也处处解析，若 $N$ 为函数 $f(z)$ 在 $C$ 内零点的总个数， $P$ 为函数 $f(z)$ 在 $C$ 内极点的总个数，且闭曲线 $C$ 取正向， $\triangle_{c} \arg f(z)$ 表示 $z$ 沿 $C$ 的正向绕行一周后 $\arg f(z)$ 的改变量，则

$$
\triangle_ {c} \arg f (z) = 2 \pi (N - P) 。\tag{2.31}
$$

特别地，当函数 $f(z)$ 在 $C$ 内解析时，极点不存在，即 $P = 0$ ，则

$$
\triangle_ {c} \arg f (z) = 2 \pi N _ {\circ}\tag{2.32}
$$

证明过程已经详述，不再赘述。

从辐角原理可以推出一个很有用的结论。利用这个结论，能对两个函数的零点个数进行比较。

设 $f(z)$ 和 $g(z)$ 在简单闭曲线 $C$ 上和 $C$ 内解析，且在 $C$ 上满足条件 $|g(z)| < |f(z)|$ 。由此，在 $C$ 上有

$$
| f (z) | > 0, | f (z) + g (z) | \geq | f (z) | - | g (z) | > 0.
$$

显然，在C上 $f(z)$ 和 $f(z)+g(z)$ 都不等于零。

设 $N, N'$ 分别为函数 $f(z)$ 和 $f(z) + g(z)$ 在 $C$ 内部零点的个数，由于这两个函数在 $C$ 的内部解析，因此根据辐角原理的公式(2.32)，有

$$
N = \frac {1}{2 \pi} \triangle_ {c} \arg f (z), N ^ {\prime} = \frac {1}{2 \pi} \triangle_ {c} \arg [ f (z) + g (z) ].
$$

由于在 $C$ 上 $f(z)$ 不等于零，则

$$
f (z) + g (z) = f (z) \left[ 1 + \frac {g (z)}{f (z)} \right] 。
$$

根据复数相乘则辐角相加的原理，因此

$$
\triangle_ {c} \arg [ f (z) + g (z) ] = \triangle_ {c} \arg f (z) + \triangle_ {c} \arg \left[ 1 + \frac {g (z)}{f (z)} \right] 。
$$

令 $\omega = 1 + \frac{g(z)}{f(z)}$ ，则

$$
| \omega - 1 | = \left| \frac {g (z)}{f (z)} \right| <   1,
$$

即 $\omega$ 在以1为中心的、半径为1的球内，显然它绝不绕过坐标原点 $\omega = 0$ 。又由于函数 $\omega$ 连续，故经此变换后 $C$ 的像曲线 $\Gamma$ 仍是一闭曲线，且 $\Gamma$ 完全落在上述单位圆内。因此 $\triangle_{c} \arg \omega = 0$ ，即

$$
\begin{array}{r l} \triangle_ {c} \arg \left[ 1 + \frac {g (z)}{f (z)} \right] & = \triangle_ {c} \arg \left[ \frac {f (z) + g (z)}{f (z)} \right] \\ & = \triangle_ {c} \arg [ f (z) + g (z) ] - \triangle_ {c} \arg f (z) \\ & = 2 \pi (N ^ {\prime} - N) = 0, \end{array}
$$

也即 $N=N'$ 。也就是说，函数 $f(z)$ 和 $f(z)+g(z)$ 在C内部的零点的个数相同。这个结果被称为如下的Rouché（儒歇）定理。

定理2.10 (Rouché定理) 设函数 $f(z)$ 和 $g(z)$ 在简单闭曲线 $C$ 上和 $C$ 内解析，且在 $C$ 上满足条件 $|g(z)| < |f(z)|$ ，则在 $C$ 内 $f(z)$ 和 $f(z) + g(z)$ 零点的个数相同。

证明过程已经详述，不再赘述。

例 2.27 用Rouché定理试证代数学基本定理：n次多项式

$$
P (z) = a _ {0} z ^ {n} + a _ {1} z ^ {n - 1} + \dots + a _ {n - 1} z + a _ {n} \quad (a _ {0} \neq 0)
$$

有 $n$ 个一阶零点。

证明：令

$$
f (z) = a _ {0} z ^ {n}, \quad g (z) = a _ {1} z ^ {n - 1} + \dots + a _ {n - 1} z + a _ {n},
$$

当 $z$ 在充分大的圆周

$$
C: | z | = R, \quad R \geq \max \left\{\frac {| a _ {1} | + \cdots + | a _ {n} |}{| a _ {0} |}, 1 \right\}
$$

内，则

$$
\begin{array}{r l} & {| g (z) \leq | a _ {1} | R ^ {n - 1} + | a _ {2} | R ^ {n - 2} + \dots + | a _ {n - 1} | R + | a _ {n} |} \\ & {\quad <   (| a _ {1} | + | a _ {2} | + \dots + | a _ {n} |) R ^ {n - 1}} \\ & {\quad <   | a _ {0} | R ^ {n} = | f (z) |.} \end{array}
$$

则根据Rouché定理，可知 $f(z)$ 和 $f(z)+g(z)$ 在C内零点的个数相同，而 $f(z)$ 在C内有n个一阶零点。因此，多项式 $P(z)=f(z)+g(z)$ 在C内也有n个一阶零点。□

## 2.5 小结与习题

本章研究了留数理论的基础：留数基本定理及其在定积分计算中的应用，并讨论了由留数理论导出的辐角原理和Rouché定理。

本章所研究的内容究其实质来说是解析函数积分理论的继续，Cauchy积分定理和Cauchy积分公式是留数基本定理的特例。留数是用孤立奇点处的Laurent级数负一次幂项的系数来定义的。留数基本定理把解析函数沿封闭曲线的积分计算问题转化为求函数在封闭曲线内部各个孤立奇点的留数问题，这充分显示了留数的积分表达形式在解析函数的积分计算中所具有的重要价值。

函数在其极点的留数计算极为常见。如把函数的零阶导数定义为函数本身，则当 $z_{0}$ 为 $f(z)$ 的m阶极点时，可以有统一公式，这自然就把求留数的问题转化为求导数和极限的问题了。

留数理论为计算某些类型的实变量函数的定积分和广义积分提供了极为有效的方法，尤其是对那些计算比较复杂或不能直接用不定积分来计算的定积分，留数理论的使用价值就得到了充分的体现。甚至对那些用普通方法也能求出来的积分，若应用留数理论计算则更简捷省力。

1. 在扩充复平面上找出下列函数的孤立奇点，并加以分类。
(1) $\frac{2z+1}{z(z^{2}+1)}$ ; (2) $\frac{z-1}{z^{2}-3z+2}$ ; (3) $\frac{\sin z}{z^{3}}$ ; (4) $z\cos\frac{1}{z}$ 。

2. 填空

(1) $f(z)=\frac{1}{\mathrm{e}^{z}-(1+\mathrm{i})}$ 的全部孤立奇点是 $z=$ ____；

(2) $z = 0$ 是函数 $f(z) = \frac{1}{\sin z - z}$ 的 ____ 阶极点；

(3) 若 $f(z) = \frac{1}{z^2}$ , 则 $\mathrm{Res}[f(z), 0] =$ ____。

3. 说明下列函数有限奇点的类型:
(1) $\cot\frac{1}{z}$ ; (2) $\frac{1}{z(1-\cos z)}$ ; (3) $\tan z$ 。

4. 证明：若 $z_0$ 是 $f(z)$ 的 $m(m > 1)$ 阶极点，则其是 $f'(z)$ 的 $m + 1$ 阶极点。

5. 求出下列函数在有限奇点处的留数：
(1) $\frac{2z+1}{z^{2}-z-2}$ ; (2) $\left(\frac{z+1}{z-1}\right)^{2}$ ; (3) $\frac{1}{z\sin z}$ ; (4) $\sin\frac{z}{z+1}$ ;
(5) $\frac{1-e^{z}}{z^{2}}$ ; (6) $\frac{1}{z^{2}+z^{4}}$ ; (7) $\frac{z-\sin z}{z\sin z}$ ; (8) $\frac{e^{z}}{z^{2}+1}$ .

6. 判断 $z = \infty$ 是否为下列函数的孤立奇点，若是，则说明类型：(1) $\frac{\sin z}{1 + z + z^2}$ ; (2) $\frac{1}{1 - \mathrm{e}^z}$ ; (3) $z + \frac{1}{z}$ 。

7. 利用留数计算下列积分：
(1) $\oint_{|z|=π}\frac{z}{z+1}e^{\frac{2}{z+1}}dz;$ (2) $\oint_{|z|=2}\frac{5z-2}{z(z-1)}dz;$ (3) $\oint_{|z|=1}\frac{\tan\pi z}{z^{3}}dz;$ (4) $\oint_{|z|=2}\frac{1}{z^{3}-z^{5}}dz;$ (5) $\oint_{|z|=2}\frac{\sin z}{z}dz;$ (6) $\oint_{|z|=1}\sin\frac{1}{z}dz;$ (7) $\oint_{|z|=4}\frac{e^{z}}{(z-1)(z+3)^{2}}dz;$ (8) $\oint_{|z|=2}\frac{z^{12}}{(z^{2}-1)^{2}(z^{3}-1)^{3}}dz.$ 

8. 用围道积分法计算下列实积分：
(1) $\int_{0}^{2\pi}\frac{1}{2+\sin\theta}d\theta;$ (2) $\int_{0}^{2\pi}\frac{1}{2-\cos\theta}d\theta;$ (3) $\int_{0}^{\frac{\pi}{2}}\frac{1}{1+\sin^{2}\theta}d\theta;$ (4) $\int_{R}\frac{x^{2}}{x^{4}+1}dx;$ (5) $\int_{R}\frac{x^{2}}{(x^{2}+1)^{2}}dx;$ (6) $\int_{R}\frac{\cos x}{x^{2}+4x+5}dx;$ (7) $\int_{R}\frac{x\sin x}{x^{2}+1}dx;$ (8) $\int_{R}\frac{\sin x}{x(x^{2}+1)}dx;$ (9) $\int_{R}\frac{\cos x}{(x^{2}+1)(x^{2}+9)}dx.$ 

9. 若 $a > \mathrm{e}$ ，试证方程 $\mathbf{e}^z = az^n$ 在单位圆盘内有 $n$ 个根。

## 第三章 Fourier变换及其应用

在自然科学和工程技术中，为把复杂的运算简单化，常常采用变换的方法来达到目的。如17世纪，航海和天文学积累了大量观察数据，需要对它们进行大量的乘除运算。在当时，这是非常繁重的工作，为了克服这个困难，1614年Napier（纳皮尔）发明了对数，他将乘除法运算转化为加减运算。随后人们造出了以e为底和以10为底的对数表，通过两次查表，便完成了艰巨的计算任务。

由于工程实际中的问题往往是复杂的，人们在分析与处理工程中的一些实际问题时，常常采取某种手段将问题进行转换，从另一个角度进行分析与处理，这就是所谓的变换。直角坐标与极坐标之间是一种变换，它使我们能更灵活更方面地处理一些问题；对数也是一种变换，它能将乘除运算转换成加减运算，从而能用来求解一些复杂的代数方程。有鉴于此，变换的目的无非就是两个：第一，使问题的性质更清楚，更便于分析；第二，使问题的求解更方便，更便于计算。但变换不同于化简，它必须是可逆的，即必须有与之匹配的逆变换。

18世纪，人们通过微分、积分运算求解物体的运动方程。到了19世纪，英国著名的无线电工程师Heaviside（海维赛德）为了求解电工学、物理学领域中的线性微分方程，逐步形成了一种所谓的符号法。后来就演变为今天的积分变换法，即通过积分运算把一个函数变成另一个函数。同时，将函数的微积分运算转化为代数运算，把复杂、耗时的运算简化，以求快速完成。

本章所介绍的Fourier变换（Fourier transformation，简称FT），则是一种对连续时间函数的变换，即通过某种积分运算，将一个函数转换成另一个函数，同时还具有对称形式的逆变换。它既能简化计算（如求解微分方程、化卷积为乘积等），又具有非常特殊的物理意义，因而在许多领域被广泛地应用。而在此基础上发展起来的离散Fourier变换，在当今数字时代更是显得尤为重要。

## 3.1 Fourier级数与积分

实践表明，在应用的可行性方面，Fourier变换远远超过了Fourier级数（Fourier series，简称FS）。但为了知识的连贯性，有必要先回顾一下Fourier级数。

1804年，Fourier首次提出“在有限的区间上由任意图形定义的任意函数都可以表示为单纯的正弦与余弦之和”，但并没有给出严格的证明。1829年，法国数学家Dirichlet证明了下面的定理，为Fourier级数奠定了理论基础。

定理3.1 设函数 $f_{T}(t)$ 是以 $T$ 为周期的实变函数，且在区间 $t \in [-\frac{T}{2}, \frac{T}{2}]$ 上满足Dirichlet条件，即 $f_{T}(t)$ 在 $[-\frac{T}{2}, \frac{T}{2}]$ 上满足连续或只有有限个第一类间断点、只有有限个极值点，则在 $f_{T}(t)$ 的连续点处有

$$
f _ {T} (t) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {+ \infty} (a _ {n} \cos n \omega_ {0} t + b _ {n} \sin n \omega_ {0} t),\tag{3.1}
$$

其中

$$
\omega_ {0} = \frac {2 \pi}{T}, a _ {0} = \frac {2}{T} \int_ {- T / 2} ^ {T / 2} f _ {T} (t) \mathrm{d} t,
$$

$$
a _ {n} = \frac {2}{T} \int_ {- T / 2} ^ {T / 2} f _ {T} (t) \cos n \omega_ {0} t \mathrm{d} t (n = 0, 1, \dots),
$$

$$
b _ {n} = \frac {2}{T} \int_ {- T / 2} ^ {T / 2} f _ {T} (t) \sin n \omega_ {0} t \mathrm{d} t (n = 1, 2, \dots) 。
$$

而在间断点 $t_0$ 处，定义

$$
f _ {T} (t _ {0}) = \frac {1}{2} [ f _ {T} (t _ {0} ^ {-}) + f _ {T} (t _ {0} ^ {+}) ] 。
$$

由于正弦函数和余弦函数可以统一地由指数函数表示，由此可以得到另外一种更为简洁的形式。根据Euler公式可知

$$
\cos n \omega_ {0} t = \frac {1}{2} (\mathrm{e} ^ {\mathrm{j} n \omega_ {0} t} + \mathrm{e} ^ {- \mathrm{j} n \omega_ {0} t}), \sin n \omega_ {0} t = \frac {\mathrm{j}}{2} (\mathrm{e} ^ {- \mathrm{j} n \omega_ {0} t} - \mathrm{e} ^ {\mathrm{j} n \omega_ {0} t}),
$$

其中 $j=\sqrt{-1}=i$ ，这里是按工程学中通常的写法。代入式(3.1)可得

$$
f _ {T} (t) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {+ \infty} \left[ \frac {a _ {n} - j b _ {n}}{2} e ^ {j n \omega_ {0} t} + \frac {a _ {n} + j b _ {n}}{2} e ^ {- j n \omega_ {0} t} \right] 。
$$

令 $c_{0}=\frac{a_{0}}{2},\quad c_{n}=\frac{a_{n}-\mathrm{j}b_{n}}{2},\quad c_{-n}=\frac{a_{n}+\mathrm{j}b_{n}}{2},\quad n=1,2,\cdots$ ，则在连续点处可得

$$
f _ {T} (t) = \sum_ {n = - \infty} ^ {+ \infty} c _ {n} \mathrm{e} ^ {\mathrm{j} n \omega_ {0} t},\tag{3.2}
$$

其中

$$
c _ {n} = \frac {1}{T} \int_ {- T / 2} ^ {T / 2} f _ {T} (t) \mathrm{e} ^ {- \mathrm{j} n \omega_ {0} t} \mathrm{d} t \quad (n \in \mathbb {Z})
$$

可根据其与 $a_{n}$ ， $b_{n}$ 的关系以及 $a_{n}$ ， $b_{n}$ 的计算公式得到，且 $c_{n}$ 具有唯一性。

式(3.1)被称为Fourier级数的三角形式，式(3.2)被称为Fourier级数的指数形式。工程上一般采用指数形式。

Fourier级数有非常明确的物理意义。在式(3.1)中，令

$$
A _ {0} = \frac {a _ {0}}{2}, \quad A _ {n} = \sqrt {a _ {n} ^ {2} + b _ {n} ^ {2}}, \quad \cos \theta_ {n} = \frac {a _ {n}}{A _ {n}}, \sin \theta_ {n} = \frac {- b _ {n}}{A _ {n}} (n \in \mathbb {N}),
$$

则式(3.1)变为

$$
\begin{array}{l} f _ {T} (t) = A _ {0} + \sum_ {n = 1} ^ {+ \infty} A _ {n} (\cos \theta_ {n} \cos n \omega_ {0} t - \sin \theta_ {n} \sin n \omega_ {0} t) \\ = A _ {0} + \sum_ {n = 1} ^ {+ \infty} A _ {n} \cos (n \omega_ {0} t + \theta_ {n}) 。 \end{array}
$$

若以 $f_{T}(t)$ 代表信号，则上式说明，一个周期为T的信号可以分解为简谐波之和。这些简谐波的频率（角）分别为某个基频 $\omega_{0}$ 的整数倍。换言之，信号 $f_{T}(t)$ 并不含有各种频率成分，而仅由一系列具有离散频率的谐波构成，其中 $A_{n}$ 反映了频率为 $n\omega_{0}$ 的简谐波在 $f_{T}(t)$ 中所占的份额，即振幅； $\theta_{n}$ 则反映了频率为 $n\omega_{0}$ 的简谐波沿时间轴移动的大小，即相位。这两个指标完全刻画了信号 $f_{T}(t)$ 的性态。由式(3.2)和图3.1（横、纵坐标分别表示 $a_{n}$ 、 $b_{n}$ 的变化）可以看出， $c_{n}$ 与 $a_{n},b_{n}$ 满足如下的关系：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/4287efe12dd30221c476a5cff357ede735416c50b0e05fee4aea09bcb96a76be.jpg)



图 3.1 周期信号频谱


$$
\begin{array}{l} c _ {0} = A _ {0}, \arg c _ {n} = - \arg c _ {- n} = \theta_ {n}, \\ | c _ {n} | = | c _ {- n} | = \frac {1}{2} \sqrt {a _ {n} ^ {2} + b _ {n} ^ {2}} = \frac {A _ {n}}{2} (n = 1, 2, \dots). \end{array}
$$

因此 $c_{n}$ 作为一个复数，其模与辐角正好反映了信号 $f_{T}(t)$ 中频率为 $n\omega_{0}$ 的简谐波的振幅与相位，其中振幅 $A_{n}$ 被平均分配到正负频率上，其中负频率的出现完全是为了数学表示的方便，它与正频率一起构成一个简谐波。由此可见，仅由系数 $c_{n}$ 就可以完全刻画信号 $f_{T}(t)$ 的频率特性。因此，称 $c_{n}$ 为周期函数 $f_{T}(t)$ 的离散频谱(discrete frequency spectral)， $|c_{n}|$ 为离散振幅谱(discrete amplitude spectral)， $\arg c_{n}$ 为离散相位谱(discrete phase spectral)。为了进一步明确 $c_{n}$ 与频率 $n\omega_{0}$ 的对应关系，常记 $c_{n}=F(n\omega_{0})$ ，即频率 $n\omega_{0}$ 的函数。

例3.1 求以 $T$ 为周期的函数

$$
f _ {T} (t) = \left\{ \begin{array}{l l} 0, & - \frac {T}{2} <   t <   0 \\ 2, & 0 <   t <   \frac {T}{2} \end{array} \right.
$$

的离散频谱及其Fourier级数的复指数形式、离散振幅谱、离散相位谱。

解：令 $\omega_0 = 2\pi /T$ ，当 $n = 0$ 时，

$$
c _ {0} = F (0) = \frac {1}{T} \int_ {- T / 2} ^ {T / 2} f _ {T} (t) \mathrm{d} t = \frac {1}{T} \int_ {0} ^ {T / 2} 2 \mathrm{d} t = 1 。
$$

当 $n \neq 0$ 时，

$$
\begin{array}{r l} & {c _ {n} = F (n \omega_ {0}) = \frac {1}{T} \int_ {- T / 2} ^ {T / 2} f _ {T} (t) \mathrm{e} ^ {- \mathrm{j} n \omega_ {0} t} \mathrm{d} t} \\ & {\qquad = \frac {2}{T} \int_ {0} ^ {T / 2} \mathrm{e} ^ {- \mathrm{j} n \omega_ {0} t} \mathrm{d} t = \frac {\mathrm{j}}{n \pi} (\mathrm{e} ^ {- \mathrm{j} n \omega_ {0} T / 2} - 1)} \\ & {\qquad = \frac {\mathrm{j}}{n \pi} (\mathrm{e} ^ {- \mathrm{j} n \pi} - 1) = \left\{ \begin{array}{l l} {0,} & {n \text {为偶数}} \\ {- \frac {2 \mathrm{j}}{n \pi},} & {n \text {为奇数}} \end{array} \right. .} \end{array}
$$

因此函数 $f_{T}(t)$ 的Fourier级数的复指数形式为

$$
f _ {T} (t) = 1 + \sum_ {n = - \infty} ^ {+ \infty} \frac {- 2 j}{(2 n - 1) \pi} e ^ {j (2 n - 1) \omega_ {0} t},
$$

振幅谱为

$$
| c _ {n} | = | F (n \omega_ {0}) | = \left\{ \begin{array}{c l} 1, & n = 0, \\ 0, & n = \pm 2, \pm 4, \dots \\ \frac {2}{n \pi}, & n = \pm 1, \pm 3, \dots \end{array} \right.,
$$

相位谱为

$$
\arg F (n \omega_ {0}) = \left\{ \begin{array}{c l} 0, & n = 0, \pm 2, \pm 4, \dots \\ - \frac {\pi}{2}, & n = 1, 3, 5, \dots \\ \frac {\pi}{2}, & n = - 1, - 3, \dots \end{array} \right.
$$

相应图形如图3.2所示：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/9d6f98b57544b52dd542a187865be9d5f6b7f653130fc6256bd522c7117ac08b.jpg)



图 3.2 信号函数、离散振幅谱和离散相位谱


通过前面的讨论可知，一个周期函数可以展开为Fourier级数，则对非周期函数是否同样适合呢？从物理意义上讲，Fourier级数展开说明了周期为T的函数 $f_{T}(t)$ 仅包含离散的频率成分，即它可由一系列以 $\omega_{0}=\frac{2\pi}{T}$ 为间隔的离散频率所形成的简谐波合成；(求和)，因而其频谱以 $\omega_{0}$ 为间隔离散取值。当T越来越大时，取值间隔 $\omega_{0}$ 越来越小。可以这样考虑，当T趋于无穷大时，周期函数变成了非周期函数，其频谱将在 $\omega$ 上连续取值，即一个非周期函数将包含所有的频率成分。如此一来，离散函数的求和就变成连续函数的积分。

上述分析推导了非周期函数的Fourier积分公式，这里只是形式上的推导，严格的证明可参考数学分析方面的相关教材。令 $T\to+\infty$ ，由式(3.2)可得

$$
\begin{array}{l}f (t) = \lim _ {T \rightarrow \infty} f _ {T} (t)\\= \lim _ {T \rightarrow \infty} \sum_ {n = - \infty} ^ {+ \infty} \left[ \frac {1}{T} \int_ {- T / 2} ^ {T / 2} f _ {T} (t) \mathrm{e} ^ {- \mathrm{j} n \omega_ {0} t} \mathrm{d} t \right] \mathrm{e} ^ {\mathrm{j} n \omega_ {0} t}.\end{array}
$$

将间隔 $\omega_0$ 记为 $\triangle \omega$ ，节点 $n\omega_0$ 记为 $\omega_{n}$ ，并由 $T = \frac{2\pi}{\omega_0} = \frac{2\pi}{\triangle\omega}$ ，得

$$
f (t) = \frac {1}{2 \pi} \lim _ {\triangle \omega \rightarrow 0} \sum_ {n = - \infty} ^ {+ \infty} \left[ \int_ {- \pi / \triangle \omega} ^ {\pi / \triangle \omega} f _ {T} (t) \mathrm{e} ^ {- \mathrm{j} \omega_ {n} t} \mathrm{d} t \cdot \mathrm{e} ^ {\mathrm{j} \omega_ {n} t} \right] \triangle \omega 。
$$

这是一个无穷求和的极限，按照定积分的定义，在一定条件下，上式可化为

$$
f (t) = \frac {1}{2 \pi} \int_ {\mathbb {R}} \left[ \int_ {\mathbb {R}} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \right] \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega 。\tag{3.3}
$$

称式(3.3)为Fourier积分。需要说明的是，当周期函数的周期 $T\to+\infty$ 时，则函数的周期性将消失，这是因为函数在有限的时间内不会再循环。

定理3.2 若函数 $f(t)$ 在实数集 $\mathbb{R}$ 上的任一有限区间满足Dirichlet条件，且在 $\mathbb{R}$ 上绝对可积，则式(3.3)成立。其中在 $f(t)$ 的间断点处，式(3.3)的左端应为

$$
\frac {1}{2} [ f (t + 0) + f (t - 0) ] 。\tag{3.4}
$$

## 3.2 Fourier变换

从式(3.3)出发，令

$$
F (\omega) = \int_ {\mathbb {R}} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t,\tag{3.5}
$$

则

$$
f (t) = \frac {1}{2 \pi} \int_ {\mathbb {R}} F (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega 。\tag{3.6}
$$

在函数 $f(t)$ 的间断点处，式(3.6)的左端应为式(3.4)。

显然，式(3.5)和式(3.6)定义了一个变换对，即对任一已知函数 $f(t)$ ，通过指定的积分运算，可以得到一个与之对应的函数 $F(\omega)$ ，而由 $F(\omega)$ 通过类似的积分运算，可以回到 $f(t)$ 。它们具有非常优美的对称形式。之后我们将会看到，它们还具有明确的物理含义和极好的数学性质。

定义3.1 称式(3.5)为Fourier变换(傅氏变换), 其中 $F(\omega)$ 称为 $f(t)$ 的像函数, 记为

$$
F (\omega) = \mathcal {F} [ f (t) ];
$$

称式(3.6)为Fourier逆变换(傅氏逆变换)，其中函数 $f(t)$ 称为 $F(\omega)$ 的像原函数，记为

$$
f (t) = \mathcal {F} ^ {- 1} [ F (\omega) ] 。
$$

这样， $f(t)$ 与 $F(\omega)$ 构成一个 Fourier 变换对，与 Fourier 级数一样，Fourier 变换也有明确的物理含义。由式(3.3)，可以说明非周期函数与周期函数一样，也是由许多不同频率的正、余弦分量合成，所不同的是，非周期函数包含了从零到无穷大的所有频率分量。而 $F(\omega)$ 是 $f(t)$ 中各频率分量的分布密度，因此称 $F(\omega)$ 为频率密度函数 (frequency density function)，或称 (连续) 频谱（continuous spectrum），称 $|F(\omega)|$ 为振幅谱 (amplitude spectrum)，称 $\arg F(\omega)$ 为相位谱 (phase spectrum)。由于 Fourier 变换具有特殊的物理含义，因而在工程实际中得到广泛的应用。

值得注意的是，在工程学领域和绝大多数数学软件（如Matlab，Mathematica等）中，一般定义

$$
\begin{array}{c} F (\omega) = \frac {1}{\sqrt {2 \pi}} \int_ {\mathbb {R}} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t, \\ f (t) = \frac {1}{\sqrt {2 \pi}} \int_ {\mathbb {R}} F (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega . \end{array}
$$

这只是系数的关系，并无本质差异。

例3.2 求矩形脉冲函数

$$
f (t) = \left\{ \begin{array}{l l} E, & | t | \leq \delta \\ 0, & | t | > \delta \end{array} \right. (\delta > 0)
$$

的Fourier变换，并以之求解积分

$$
\int_ {\mathbb {R} ^ {+}} \frac {\sin x}{x} \mathrm{d} x 。
$$

解：由式(3.5)，有

$$
\begin{array}{r l} \mathcal {F} [ f (t) ] & = F (\omega) = \int_ {\mathbb {R}} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = E \int_ {- \delta} ^ {+ \delta} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = - \frac {E}{\mathrm{j} \omega} \mathrm{e} ^ {- \mathrm{j} \omega t} \bigg | _ {- \delta} ^ {+ \delta} = \frac {E}{\mathrm{j} \omega} (\mathrm{e} ^ {\mathrm{j} \omega \delta} - \mathrm{e} ^ {- \mathrm{j} \omega \delta}) \\ & = 2 E \frac {\sin \delta \omega}{\omega} = 2 E \delta \frac {\sin \delta \omega}{\delta \omega}. \end{array}
$$

因此振幅谱 $|F(\omega)|=2E\delta\left|\frac{\sin\delta\omega}{\delta\omega}\right|$ ，相位谱

$$
\arg F (\omega) = \left\{ \begin{array}{l l} 0, & \frac {2 n \pi}{\delta} \leq \omega \leq \frac {(2 n + 1) \pi}{\delta} \\ \pi , & \frac {(2 n + 1) \pi}{\delta} <   \omega <   \frac {(2 n + 2) \pi}{\delta} \end{array} \right.,
$$

其中 $n=0,1,2,\cdots$ 。其图形如图3.3所示：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/ab10bb250044e0626bfebb72d5d57b5a82e723e1ab952bb567b2c1b1a8fb617e.jpg)



图 3.3 矩形脉冲信号的振幅谱和相位谱


令 $E = 1$ ，由式(3.6)(注意间断点的取值)，可得到Fourier逆变换，即

$$
\begin{array}{l} f (t) = \frac {1}{2 \pi} \int_ {\mathbb {R}} \frac {2 \sin \delta \omega}{\omega} \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \\ = \frac {1}{2 \pi} \int_ {\mathbb {R}} \frac {2 \sin \delta \omega}{\omega} (\cos \omega t + \mathrm{j} \sin \omega t) \mathrm{d} \omega \\ = \frac {1}{2 \pi} \int_ {\mathbb {R}} \frac {2 \sin \delta \omega}{\omega} \cos \omega t \mathrm{d} \omega + \frac {\mathrm{j}}{2 \pi} \int_ {\mathbb {R}} \frac {2 \sin \delta \omega}{\omega} \sin \omega t \mathrm{d} \omega \\ = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \delta \omega}{\omega} \cos \omega t \mathrm{d} \omega = \left\{ \begin{array}{l l} 1, & | t | <   \delta \\ 1 / 2, & | t | = \delta \\ 0, & | t | > \delta \end{array} , \right. \end{array}
$$

其中划线部分的被积函数为奇函数，所以积分为零。若在上式中令 $t = 0$ ，则属于最后分段函数的第一段 $\vert t\vert < \delta$ ，因此

$$
\int_ {\mathbb {R} ^ {+}} \frac {\sin \delta x}{x} \mathrm{d} x = \int_ {\mathbb {R} ^ {+}} \frac {\sin x}{x} \mathrm{d} x = \frac {\pi}{2}, \quad \forall 0 \neq \delta \in \mathbb {R} ^ {+}.\tag{3.7}
$$

进一步地，根据偶函数的性质，还可得

$$
\int_ {\mathbb {R}} \frac {\sin \delta x}{x} \mathrm{d} x = \int_ {\mathbb {R}} \frac {\sin x}{x} \mathrm{d} x = \pi , \quad \forall 0 \neq \delta \in \mathbb {R} ^ {+}.\tag{3.8}
$$

与例2.24相比，两种解法各有各的妙处。

例3.3 已知 $f(t)$ 的频谱

$$
F (\omega) = \left\{ \begin{array}{l l} 1, & | \omega | <   \alpha \\ 0, & | \omega | \geq \alpha \end{array} \right.,
$$

其中 $\alpha>0$ ，求 $f(t)$ 。

解：由式(3.6)，有

$$
\begin{array}{l} f (t) = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {\mathbb {R}} F (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \\ = \frac {1}{2 \pi} \int_ {- \alpha} ^ {+ \alpha} \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega = \frac {\sin \alpha t}{\pi t} = \frac {\alpha}{\pi} \cdot \frac {\sin \alpha t}{\alpha t}. \end{array}
$$

记 $\mathrm{Sa}(t) = \frac{\sin t}{t}$ ，则将

$$
f (t) = \frac {\alpha}{\pi} \mathrm{Sa} (\alpha t)\tag{3.9}
$$

称为抽样信号（sampling signal），其中当 $t = 0$ 时，定义 $f(0) = \frac{\alpha}{\pi}$ 。由于抽样信号具有非常特殊的频谱形式，因而在连续时间的离散化、离散时间信号的恢复以及信号滤波中发挥着重要作用。其形如图3.4所示：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/cf6f97390db25f0b9681134a536db2305c8064b89d100d3d8a611d458018e1b3.jpg)



图3.4抽样信号


例3.4 当 $\beta > 0$ 时，求单边指数衰减信号

$$
f (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ \mathrm{e} ^ {- \beta t}, & t \geq 0 \end{array} \right.
$$

的Fourier变换，并画出振幅谱图和相位谱图。

解：由式(3.5)，有

$$
F (\omega) = \mathcal {F} [ f (t) ] = \int_ {\mathbb {R} ^ {+}} \mathrm{e} ^ {- (\beta + \mathrm{j} \omega) t} \mathrm{d} t = \frac {1}{\beta + \mathrm{j} \omega} 。
$$

振幅谱和相位谱分别为

$$
| F (\omega) | = \frac {1}{\sqrt {\beta^ {2} + \omega^ {2}}}, \quad \arg F (\omega) = - \arctan \frac {\omega}{\beta},
$$

如图3.5所示：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/637dd6c8da9ee7f48cddaf13c3d4bad9d459e1b0aa4801a7b770d5df0e717ddd.jpg)



图 3.5 单边指数衰减信号


例3.5 求Gauss信号

$$
f (t) = \frac {1}{\sqrt {2 \pi} \sigma} \mathrm{e} ^ {- \frac {t ^ {2}}{2 \sigma^ {2}}}
$$

的Fourier变换，其中 $\sigma>0$ 。

解：由式(3.5)，有

$$
\begin{array}{l}F (\omega) = \mathcal {F} [ f (t) ] = \int_ {\mathbb {R}} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t\\= \int_ {\mathbb {R}} \frac {1}{\sqrt {2 \pi}} \mathrm{e} ^ {- \frac {1}{2} (\frac {t}{\sigma} + \mathrm{j} \sigma \omega) ^ {2}} \cdot \mathrm{e} ^ {- \frac {\sigma^ {2} \omega^ {2}}{2}} \mathrm{d} (\frac {t}{\sigma} + \mathrm{j} \sigma \omega)\\= \frac {1}{\sqrt {2 \pi}} \mathrm{e} ^ {- \frac {\sigma^ {2} \omega^ {2}}{2}} \int_ {- \infty + \mathrm{j} \sigma \omega} ^ {+ \infty + \mathrm{j} \sigma \omega} \mathrm{e} ^ {- \frac {x ^ {2}}{2}} \mathrm{d} x (x = \frac {t}{\sigma} + \mathrm{j} \sigma \omega)\\= \frac {1}{\sqrt {2 \pi}} \mathrm{e} ^ {- \frac {\sigma^ {2} \omega^ {2}}{2}} \cdot \lim _ {r \rightarrow + \infty} \int_ {- r + \mathrm{j} \sigma \omega} ^ {r + \mathrm{j} \sigma \omega} \mathrm{e} ^ {- \frac {x ^ {2}}{2}} \mathrm{d} z.\end{array}
$$

为了计算最后一项极限，作图3.6。因为 $e^{-\frac{x^{2}}{2}}$ 是复平面上的解析函数，因此其在

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/78e85253f98bf99be40235a6a5d215cd30373bab8d4390d5ed4f9fe7f6184371.jpg)



图 3.6 Gauss信号的围道积分


复平面上闭曲线内的积分等于零，即

$$
\int_ {- r + \mathrm{j} \sigma \omega} ^ {r + \mathrm{j} \sigma \omega} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z + \int_ {\overrightarrow {B C} + \overrightarrow {C D} + \overrightarrow {D A}} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z = 0,
$$

即

$$
\int_ {- r + \mathrm{j} \sigma \omega} ^ {r + \mathrm{j} \sigma \omega} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z = - \int_ {\overrightarrow {B C} + \overrightarrow {D A}} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z + \int_ {\overrightarrow {D C}} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z.\tag{3.10}
$$

在向量 $\overrightarrow{DA}$ 上换元，令 $t = -\mathrm{j}(z + r)$ ，可得

$$
\begin{array}{r l} \int_ {\overrightarrow {D A}} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z & = \lim _ {r \to + \infty} \int_ {- r} ^ {- r + \mathrm{j} \sigma \omega} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z \\ & = \lim _ {r \to + \infty} \int_ {0} ^ {\sigma \omega} \mathrm{j} \mathrm{e} ^ {- \frac {(\mathrm{j} t - r) ^ {2}}{2}} \mathrm{d} t \\ & = \lim _ {r \to + \infty} \mathrm{e} ^ {- \frac {r ^ {2}}{2}} \int_ {0} ^ {\sigma \omega} \mathrm{j} \mathrm{e} ^ {- \frac {- t ^ {2} - \mathrm{j} 2 r t}{2}} \mathrm{d} t \\ & = 0. \end{array}
$$

最后结果等于0，是由于 $\int_0^{\sigma \omega}\mathrm{j}e^{-\frac{-t^2 - j2rt}{2}}dt$ 为有界量，而 $\lim_{r\to +\infty}e^{-\frac{r^2}{2}} = 0$ 。同理可得 $\int_{\overrightarrow{BC}}\mathrm{e}^{-\frac{z^2}{2}}\mathrm{d}z = 0$ ，结合式(3.10)，则可得

$$
\begin{array}{r l}F (\omega)&= \frac {1}{\sqrt {2 \pi}} \mathrm{e} ^ {- \frac {\sigma^ {2} \omega^ {2}}{2}} \cdot \lim _ {r \rightarrow + \infty} \int_ {- r + j \sigma \omega} ^ {r + j \sigma \omega} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z\\&= \frac {1}{\sqrt {2 \pi}} \mathrm{e} ^ {- \frac {\sigma^ {2} \omega^ {2}}{2}} \cdot \lim _ {r \rightarrow + \infty} \int_ {\overrightarrow {D C}} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z\\&= \frac {1}{\sqrt {2 \pi}} \mathrm{e} ^ {- \frac {\sigma^ {2} \omega^ {2}}{2}} \cdot \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z.\end{array}\tag{3.11}
$$

设

$$
I = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \frac {z ^ {2}}{2}} \mathrm{d} z,
$$

令 $x = r\cos \theta, y = r\sin \theta$ ，则

$$
\begin{array}{r l} I ^ {2} & = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \frac {x ^ {2}}{2}} \mathrm{d} x \cdot \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \frac {y ^ {2}}{2}} \mathrm{d} y \\ & = \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \frac {x ^ {2} + y ^ {2}}{2}} \mathrm{d} x \mathrm{d} y \\ & = \int_ {0} ^ {+ \infty} \int_ {0} ^ {2 \pi} r \mathrm{e} ^ {- \frac {r ^ {2}}{2}} \mathrm{d} r \mathrm{d} \theta \\ & = 2 \pi 。 \end{array}
$$

开方后，代入式(3.11)，最后可得

$$
F (\omega) = \mathrm{e} ^ {- \frac {\sigma^ {2} \omega^ {2}}{2}} 。
$$

Gauss信号是一种钟形函数（如图3.7所示），根据上述方法，可得更一般的钟形信号

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/f18bc56a0a060a0a63109114b2a3ce9513bfed8695b2daa53a90cbc9323c9763.jpg)


$$
f (t) = A \mathrm{e} ^ {- \beta t ^ {2}} \quad (\beta > 0)
$$


图3.7 钟形信号图形


的Fourier变换为

$$
\mathcal {F} \left[ A \mathrm{e} ^ {- \beta t ^ {2}} \right] = A \sqrt {\frac {\pi}{\beta}} \cdot \mathrm{e} ^ {- \frac {\omega^ {2}}{4 \beta}} (\beta > 0) 。\tag{3.12}
$$

## 3.3 单位脉冲函数

Fourier级数与Fourier变换以不同的形式反映了周期函数与非周期函数的频谱特性，是否可以借助某种手段将它们统一起来呢？更具体地说，是否能够将离散频谱以连续频谱的方式表现出来呢？这就需要引入本节要介绍的单位脉冲函数（即 $\delta$ 函数）与广义Fourier变换。这种必要性在对常数函数做Fourier变换时，表现得十分清楚。若 $f(t) \equiv 1$ ，则

$$
\begin{array}{r l} \mathcal {F} [ f (t) ] & = \int_ {\mathbb {R}} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \int_ {\mathbb {R}} [ \cos (\omega t) + \mathrm{j} \sin (\omega t) ] \mathrm{d} t. \end{array}
$$

由于正弦和余弦函数在无穷远点都不收敛，因此该积分在经典意义下不存在。

$\delta$ 函数是一个极为重要的函数，它的概念中所包含的思想在数学领域中流行了一个多世纪。利用 $\delta$ 函数可使Fourier分析中的许多论证变得极为简捷，可用其表示许多函数的Fourier变换。 $\delta$ 函数不是一般意义下的函数，而是一个广义函数，它在物理学中有着广泛的应用。在工程实际问题中，有许多物理现象具有一种脉冲特征，它们仅在某一瞬间或某一点出现，如瞬时冲击力、脉冲电流、质点的质量等，这些物理量都不能用通常的函数形式来描述。

先从一个例子来引入 $\delta$ 函数的概念。

例3.6 设有长度为 $\varepsilon$ 的均匀细杆放在 $x$ 轴的 $[0, \varepsilon]$ 上，其质量为 $m$ ，用 $\rho_{\varepsilon}(x)$ 表示它的线密度，则有

$$
\rho_ {\varepsilon} (x) = \left\{ \begin{array}{c c} { \frac {m}{\varepsilon},} & {0 \leq x \leq \varepsilon} \\ {0,} & {\text {其他}} \end{array} \right. 。\tag{3.13}
$$

若有一质量为 $m$ 的质点放置在坐标原点，则可认为其相当于取 $\varepsilon \to 0$ 的结果，按式(3.13)，则质点的密度函数 $\rho(x)$ 为

$$
\rho (x) = \lim _ {\varepsilon \rightarrow 0} \rho_ {\varepsilon} (x) = \left\{\begin{array}{l l}\infty ,&x = 0\\0,&x \neq 0\end{array}\right.,\tag{3.14}
$$

且满足

$$
\int_ {\mathbb {R}} \rho (x) \mathrm{d} x = m _ {\circ}
$$

例 3.7 在原来电流为0的电路中，在时间t=0时刻输入一单位电量的脉冲，求线路上的电流 $I(t)$ 。

解：设 $Q(t)$ 表示电路中的电荷函数，则

$$
Q (t) = \left\{ \begin{array}{l l} 1, & t = 0 \\ 0, & t \neq 0 \end{array} \right.,\tag{3.15}
$$

而

$$
I (t) = Q ^ {\prime} (t) = \lim _ {\triangle t \rightarrow 0} \frac {Q (t + \triangle t) - Q (t)}{\triangle t} = \left\{\begin{array}{l l}\infty ,&t = 0\\0,&t \neq 0\end{array}\right.,
$$

且电路从 $t = 0$ 到以后任意时刻 $t_0$ 的总电量为

$$
Q = \int_ {0} ^ {t _ {0}} I (t) \mathrm{d} t = \int_ {\mathbb {R}} I (t) \mathrm{d} t = 1 。\tag{3.16}
$$

显然，从以上两个例子可以看出，仅用形如式(3.13)的“常规”函数表达方式并不能反映出质点本身的质量，而仅用形如式(3.15)或式(3.16)的“常规”函数表达方式也不能反映电流本身。为此需要引入一个新的函数，即所谓的单位脉冲函数（unit pulse function），又称为Dirac函数或者 $\delta$ 函数，其中符号 $\delta$ 是由Dirac于1930年左右在量子力学中引进的。

定义3.2 一个广义函数被称为Dirac函数 $(\delta (t)$ 函数)，则满足

$$
\delta (t) = \left\{ \begin{array}{l l} \infty , & t = 0 \\ 0, & t \neq 0 \end{array} \right.,\tag{3.17}
$$

和

$$
\int_ {\mathbb {R}} \delta (t) \mathrm{d} t = 1 。\tag{3.18}
$$

这是由Dirac给出的一种直观定义，属于工程定义方式。需要指出的是，上述定义方式在理论上是不严格的，它只是对 $\delta$ 函数的某种描述。事实上， $\delta$ 函数并不是经典意义上的函数，而是一个广义函数，关于 $\delta$ 函数的严格定义可参阅有关广义函数方面的书籍。另外， $\delta$ 函数在现实生活中也是不存在的，它是数学抽象的结果。有时人们将 $\delta$ 函数直观的理解为

$$
\delta (t) = \lim _ {\varepsilon \rightarrow 0} \delta_ {\varepsilon} (t),
$$

其中 $\delta_{\varepsilon}(t)$ 是宽度为 $\varepsilon$ 、高度为 $\frac{1}{c}$ 的矩形脉冲函数。

在例3.7中，若输入的脉冲不是在 $t = 0$ 而是在 $t = t_0$ 时刻，则定义3.2的变种函数赋予其相应的物理意义，即若某函数被称为 $\delta (t - t_0)$ 函数，则满足以下条件

$$
\delta (t - t _ {0}) = \left\{ \begin{array}{l l} \infty , & t = t _ {0} \\ 0, & t \neq t _ {0} \end{array} \right., \quad \int_ {\mathbb {R}} \delta (t - t _ {0}) \mathrm{d} t = 1,\tag{3.19}
$$

它表示单位脉冲信号延迟了时间 $t_{0}$ 才产生。同理可以定义

$$
\delta (t + t _ {0}) = \left\{ \begin{array}{l l} \infty , & t = - t _ {0} \\ 0, & t \neq - t _ {0} \end{array} \right., \quad \int_ {\mathbb {R}} \delta (t + t _ {0}) \mathrm{d} t = 1,
$$

它表示单位脉冲信号提前了时间 $t_{0}$ 产生。

在图形上，常常采用一个从原点出发长度为1的有向线段来表示 $\delta$ 函数（如图3.8-(a)所示），其中有向线段的长度代表 $\delta$ 函数的积分值，称为冲激强度。图3.8-(b)和图3.8-(c)分别表示 $A\delta(t)$ 和 $\delta(t - t_0)$ 的图形，其中 $A$ 即为 $A\delta(t)$ 的冲激强度。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/1afb93eb695790642503bc75f60a1a31c8548afe724903f1b3d4b18289d37cb8.jpg)



图 3.8 单位脉冲信号（δ函数）


下面讨论 $\delta$ 函数的性质。

性质3.1（筛选性质）设 $f(t)$ 是定义在实数域 $\mathbb{R}$ 上的有界函数，且在点 $t = 0$ 处连续，则

$$
\int_ {\mathbb {R}} \delta (t) f (t) \mathrm{d} t = f (0) 。\tag{3.20}
$$

这是因为

$$
\int_ {\mathbb {R}} \delta (t) f (t) \mathrm{d} t = \int_ {0 ^ {-}} ^ {0 ^ {+}} \delta (t) f (t) \mathrm{d} t = f (0) \int_ {0 ^ {-}} ^ {0 ^ {+}} \delta (t) \mathrm{d} t = f (0) 。
$$

一般地，若 $f(t)$ 在点 $t = t_0$ 处连续，则

$$
\int_ {\mathbb {R}} \delta (t - t _ {0}) f (t) \mathrm{d} t = f (t _ {0}) 。\tag{3.21}
$$

若 $f(t)$ 在点 $t = -t_{0}$ 处也连续，则根据式(3.20)还可得

$$
\int_ {\mathbb {R}} \delta (t) f (t - t _ {0}) \mathrm{d} t = f (- t _ {0}) 。\tag{3.22}
$$

筛选性质给出了 $\delta$ 函数与其他函数的运算关系，也常常被用来定义 $\delta$ 函数，即采用检验的方法来考察某个函数是否为 $\delta$ 函数。

性质 3.2 (奇偶性) 根据 $\delta$ 函数的图形, 可知其为偶函数, 即满足 $\delta(t)=\delta(-t)$ 。

性质3.1和性质3.2直接可推出

$$
\delta (t) * f (t) = f (t) * \delta (t) = f (t),
$$

其中“*”为卷积符号，见定义3.3。

性质3.3（相似性）若 $a \neq 0$ 为实常数，则 $\delta(at) = \frac{1}{|a|}\delta(t)$ 。

对式(3.20)做换元变换即可证得性质3.3。性质3.3说明，若将t的尺度扩大（或缩小）a倍，则冲击脉冲的冲击强度将相应地减弱 $|a|$ （或增强）倍。

性质3.4 设 $u(t)$ 为单位阶跃函数，即

$$
u (t) = \left\{ \begin{array}{l l} 1, & t \geq 0 \\ 0, & t <   0 \end{array} \right.,
$$

则有

$$
\int_ {- \infty} ^ {t} \delta (t) \mathrm{d} t = u (t), \quad u ^ {\prime} (t) = \delta (t) 。
$$

性质3.4说明了广义函数和普通函数之间是可以互相转化的。对于上式第一个积分，若 $t = 0$ ，则必须有所规定。由于

$$
\int_ {- \infty} ^ {0 ^ {-}} \delta (t) \mathrm{d} t = 0, \quad \int_ {- \infty} ^ {0 ^ {+}} \delta (t) \mathrm{d} t = u (t),
$$

所以规定

$$
\int_ {- \infty} ^ {0} \delta (t) \mathrm{d} t = \int_ {- \infty} ^ {0 ^ {+}} \delta (t) \mathrm{d} t = u (t) 。
$$

根据筛选性质，很容易就可以得出 $\delta$ 函数的Fourier变换为

$$
F (\omega) = \mathcal {F} [ \delta (t) ] \int_ {\mathbf {R}} \delta (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \left. \mathrm{e} ^ {- \mathrm{j} \omega t} \right| _ {t = 0} = 1,\tag{3.23}
$$

即单位脉冲函数包含各种频率分量且它们具有相等的幅度，因此称其Fourier变换为均匀频谱或白色频谱。由此可以得出， $\delta(t)$ 与1构成Fourier变换对，且根据逆变换公式可得对应的Fourier逆变换为

$$
\delta (t) = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {\mathbb {R}} \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega 。\tag{3.24}
$$

同理可得

$$
\begin{array}{l} F (\omega) = \mathcal {F} [ \delta (t - t _ {0}) ] = \int_ {\mathbb {R}} \delta (t - t _ {0}) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \mathrm{e} ^ {- \mathrm{j} \omega t _ {0}}, \\ \delta (t - t _ {0}) = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {\mathbb {R}} \mathrm{e} ^ {\mathrm{j} \omega (t - t _ {0})} \mathrm{d} \omega . \end{array}
$$

可见， $\delta(t-t_{0})$ 和 $e^{-j\omega t_{0}}$ 分别构成Fourier变换对，而且对任意的t还有

$$
\int_ {\mathbb {R}} \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega = 2 \pi \delta (t), \int_ {\mathbb {R}} \mathrm{e} ^ {\mathrm{j} \omega (t - t _ {0})} \mathrm{d} \omega = 2 \pi \delta (t - t _ {0}) 。
$$

需要指出的是，这里 $\delta(t)$ 的Fourier变换仍采用Fourier变换的古典定义，但此时的广义积分是根据 $\delta$ 函数的定义和运算性质直接给出的，而不是普通意义下的积分值，故称 $\delta(t)$ 的Fourier变换是一种广义Fourier变换（generalized Fourier transformation）。运用这一概念，我们可以对一些常用的函数，如常数函数、单位阶跃函数以及正、余弦函数进行Fourier变换，尽管它们并不满足绝对可积条件。下面通过例子加以说明。

例3.8 分别求函数 $f_{1}(t) = 1$ 与 $f_{2}(t) = \mathrm{e}^{\mathrm{j}\omega_0 t}$ 的Fourier变换。

解：根据 $\delta$ 函数的偶函数性质，有

$$
\begin{array}{r l} & {F _ {1} (\omega) = \mathcal {F} [ f _ {1} (t) ] = \int_ {\mathbb {R}} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t} \\ & {\qquad = 2 \pi \delta (- \omega) = 2 \pi \delta (\omega),} \\ & {F _ {2} (\omega) = \mathcal {F} [ f _ {2} (t) ] = \int_ {\mathbb {R}} \mathrm{e} ^ {\mathrm{j} \omega_ {0} t} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t} \\ & {\qquad = \int_ {\mathbb {R}} \mathrm{e} ^ {\mathrm{j} (\omega_ {0} - \omega) t} \mathrm{d} t = 2 \pi \delta (\omega_ {0} - \omega)} \\ & {\qquad = 2 \pi \delta (\omega - \omega_ {0}).} \end{array}
$$

可见， $\delta(t)$ 和1构成Fourier变换对，而1却和 $2\pi \delta(\omega)$ 构成Fourier变换对。

结合式(3.24)和例3.8，可知

$$
\int_ {\mathbb {R}} \mathrm{e} ^ {\pm \mathrm{j} \omega t} \mathrm{d} t = 2 \pi \delta (\omega) 。\tag{3.25}
$$

例3.9 试证 $t \neq 0$ 时，单位阶跃函数的Fourier变换为 $\frac{1}{\mathrm{j}\omega} + \pi \delta(\omega)$ 。

证明：设 $F(\omega) = \frac{1}{\mathrm{j}\omega} +\pi \delta (\omega),f(t) = \mathcal{F}^{-1}[F(\omega)],$ 则

$$
\begin{array}{r l} & {f (t) = \frac {1}{2 \pi} \int_ {\mathbb {R}} \left[ \frac {1}{\mathrm{j} \omega} + \pi \delta (\omega) \right] \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega} \\ & {\quad = \frac {1}{2} \int_ {\mathbb {R}} \delta (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega + \frac {1}{2 \pi} \int_ {\mathbb {R}} \frac {1}{\mathrm{j} \omega} \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega} \\ & {\quad = \frac {1}{2} + \frac {1}{\pi} \int_ {\mathbb {R} ^ {+}} \frac {\sin \omega t}{\omega} \mathrm{d} \omega + \frac {1}{2 \pi} \int_ {\mathbb {R}} \frac {\cos \omega t}{\mathrm{j} \omega} \mathrm{d} \omega} \\ & {\quad = \frac {1}{2} + \frac {1}{\pi} \int_ {\mathbb {R} ^ {+}} \frac {\sin \omega t}{\omega t} \mathrm{d} (\omega t)} \\ & {\quad = \frac {1}{2} + \frac {1}{\pi} \left\{ \begin{array}{c c} {\frac {\pi}{2}, t > 0} \\ {0, t = 0} \\ {- \frac {\pi}{2}, t <   0} \end{array} \right. = \left\{ \begin{array}{l l} {1, t > 0} \\ {\frac {1}{2}, t = 0} \\ {0, t <   0} \end{array} , \right.} \end{array}
$$

其中划线部分积分的被积函数是奇函数，所以在对称区间的积分等于0。在间断点t=0时 $f(t)=\frac{1}{2}$ 是根据Fourier逆变换在间断点的取值法决定（左、右极限各取一半）的。因此，

$$
f (t) = u (t) = \left\{ \begin{array}{l l} 1, & t \geq 0 \\ 0, & t <   0 \end{array} \right.
$$

为单位阶跃函数，得证。

例 3.10 求正弦函数 $f(t)=\sin\omega_{0}t$ 的 Fourier 变换。

解：由于

$$
\sin \omega_ {0} t = \frac {1}{2 \mathrm{j}} (\mathrm{e} ^ {\mathrm{j} \omega_ {0} t} - \mathrm{e} ^ {- \mathrm{j} \omega_ {0} t}),
$$

则根据Fourier变换的定义，有

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {\mathbb {R}} \sin \omega_ {0} t \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \frac {1}{2 \mathrm{j}} \int_ {\mathbb {R}} [ \mathrm{e} ^ {\mathrm{j} (\omega_ {0} - \omega) t} - \mathrm{e} ^ {\mathrm{j} (- \omega_ {0} - \omega) t} ] \mathrm{d} t \\ & = - \pi \mathrm{j} [ \delta (\omega_ {0} - \omega) - \delta (- \omega - \omega_ {0}) ] \\ & = \pi \mathrm{j} [ \delta (\omega + \omega_ {0}) - \delta (\omega - \omega_ {0}) ]. \end{array}
$$

同理还可以得出余弦函数 $f(t) = \cos \omega_0 t$ 的Fourier变换为

$$
\mathcal {F} [ \cos \omega_ {0} t ] = \pi [ \delta (\omega + \omega_ {0}) + \delta (\omega - \omega_ {0}) ].
$$

例3.10表明，在广义Fourier变换意义下，周期函数也可进行Fourier变换，而其频谱仍是离散的，这一点与Fourier级数展开是一致的。所不同的是，这里使用冲击强度来表示各频率分量的幅值的相对大小。事实上，对于一般周期函数，有下面的定理。

定理3.3 设 $f(t)$ 是以 $T$ 为周期的实值函数，且在 $[- \frac{T}{2}, \frac{T}{2}]$ 上满足Dirichlet条件，即其在 $[- \frac{T}{2}, \frac{T}{2}]$ 上连续或只有有限个第一类间断点且只有有限个极值点，则

$$
F (\omega) = \mathcal {F} [ f (t) ] = \sum_ {n = - \infty} ^ {+ \infty} 2 \pi F (n \omega_ {0}) \delta (\omega - n \omega_ {0}),\tag{3.26}
$$

其中 $\omega_0 = \frac{2\pi}{T}, F(n\omega_0)$ 是 $f(t)$ 的离散频谱。

证明：根据Fourier逆变换和Fourier级数的指数形式，有

$$
\begin{array}{r l} \mathcal {F} ^ {- 1} [ F (\omega) ] & = \frac {1}{2 \pi} \int_ {\mathbb {R}} \sum_ {n = - \infty} ^ {+ \infty} 2 \pi F (n \omega_ {0}) \delta (\omega - n \omega_ {0}) e ^ {j \omega t} d \omega \\ & = \sum_ {n = - \infty} ^ {+ \infty} F (n \omega_ {0}) \int_ {\mathbb {R}} \delta (\omega - n \omega_ {0}) e ^ {j \omega t} d \omega \\ & = \sum_ {n = - \infty} ^ {+ \infty} F (n \omega_ {0}) e ^ {j n \omega_ {0} t} = f (t). \end{array}
$$

定理得证。

## 3.4 Fourier变换的性质

为讨论Fourier变换的性质，需假设要求进行Fourier变换的函数的Fourier积分均收敛。若无特别说明，则 $F(\omega)=\mathcal{F}[f(t)]$ 为已知条件。

定理3.4 Fourier变换具有翻转性质，即

$$
F (- \omega) = \mathcal {F} [ f (- t) ] 。\tag{3.27}
$$

证明：根据换元积分，有

$$
\begin{array}{r l} \mathcal {F} [ f (- t) ] & = \int_ {\mathbb {R}} f (- t) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} t = \int_ {+ \infty} ^ {- \infty} f (t) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} (- t) \\ & = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{j} (- \omega) t} \mathrm{d} t = F (- \omega). \end{array}
$$

即式(3.27)得证。

□ 

定理3.5 Fourier变换具有线性性质，即若

$$
F (\omega) = \mathcal {F} [ f (t) ], G (\omega) = \mathcal {F} [ g (t) ], \alpha , \beta \in \mathbb {C},
$$

则

$$
\left\{ \begin{array}{l l} \mathcal {F} [ \alpha f (t) + \beta g (t) ] = \alpha F (\omega) + \beta G (\omega) \\ \mathcal {F} ^ {- 1} [ \alpha F (\omega) + \beta G (\omega) ] = \alpha f (t) + \beta g (t) \end{array} \right. 。\tag{3.28}
$$

该定理的证明可从Fourier变换和逆变换的公式直接推出，其物理意义为：函数（或信号）是可以叠加的，并且变换后振幅可以叠加；而信号逆变换后振幅的叠加可以变为信号的叠加。

例3.11 求 $F(\omega) = \frac{1}{(3 + \mathrm{j}\omega)(4 + \mathrm{j}3\omega)}$ 的Fourier逆变换。

解：根据例3.4，可知当

$$
f (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ \mathrm{e} ^ {- \beta t}, & t \geq 0 \end{array} \right. (\beta > 0)
$$

时，有

$$
\frac {1}{\beta + \mathrm{j} \omega} = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- (\beta + \mathrm{j} \omega) t} \mathrm{d} t = \int_ {\mathbb {R}} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t.
$$

由于

$$
F (\omega) = \frac {1}{(3 + \mathrm{j} \omega) (4 + \mathrm{j} 3 \omega)} = \frac {1}{5} \left[ \frac {1}{\frac {4}{3} + \mathrm{j} \omega} - \frac {1}{3 + \mathrm{j} \omega} \right],
$$

根据定理3.5，则有

$$
\mathcal {F} ^ {- 1} [ F (\omega) ] = \left\{ \begin{array}{l l} 0, & t <   0 \\ \frac {1}{5} (\mathrm{e} ^ {- \frac {4}{3} t} - \mathrm{e} ^ {- 3 t}), & t \geq 0 \end{array} \right. 。
$$

在例3.11中，若 $\beta<0$ ，则单边衰减信号的衰减方向改变。如

$$
\begin{array}{r l} F (\omega) & = \frac {\omega^ {2} + 1 0}{(5 + \mathrm{j} \omega) (9 + \omega^ {2})} \\ & = \frac {1 5 / 1 6}{5 + \mathrm{j} \omega} + \frac {1 / 1 2}{3 + \mathrm{j} \omega} - \frac {1 / 4 8}{- 3 + \mathrm{j} \omega}, \end{array}
$$

则

$$
\mathcal {F} ^ {- 1} \left[ \frac {\omega^ {2} + 9 + 1}{(5 + \mathrm{j} \omega) (9 + \omega^ {2})} \right] = \left\{ \begin{array}{l l} \frac {1}{4 8} \mathrm{e} ^ {3 t}, & t <   0 \\ \frac {1}{1 2} \mathrm{e} ^ {- 3 t} + \frac {1 5}{1 6} \mathrm{e} ^ {- 5 t}, & t \geq 0 \end{array} \right..
$$

定理3.6 Fourier变换具有位移性质。即若 $t_0, \omega_0 \in \mathbb{R}$ ，则有

$$
\left\{ \begin{array}{l} \mathcal {F} [ f (t - t _ {0}) ] = \mathrm{e} ^ {- \mathrm{j} \omega t _ {0}} \mathcal {F} [ f (t) ] = F (\omega) \mathrm{e} ^ {- \mathrm{j} \omega t _ {0}} \\ \mathcal {F} ^ {- 1} [ F (\omega - \omega_ {0}) ] = \mathrm{e} ^ {\mathrm{j} \omega_ {0} t} \mathcal {F} ^ {- 1} [ F (\omega) ] = f (t) \mathrm{e} ^ {\mathrm{j} \omega_ {0} t} \end{array} \right. 。\tag{3.29}
$$

证明：简单换元可知，

$$
\begin{array}{r l} \mathcal {F} [ f (t - t _ {0}) ] ^ {\gamma} & = \int_ {\mathbb {R}} f (t - t _ {0}) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \int_ {\mathbb {R}} f (t) \mathrm{e} ^ {- \mathrm{j} \omega (t + t _ {0})} \mathrm{d} t = \mathrm{e} ^ {- \mathrm{j} \omega t _ {0}} F (\omega), \end{array}
$$

第一式得证。第二式同理，此处略。

例3.12 求 $F(\omega) = \frac{1}{\beta + \mathrm{j}(\omega + \omega_0)}$ 的Fourier逆变换，其中 $\beta > 0, \omega_0 \in \mathbb{R}$ 。

解：令 $\omega' = \omega + \omega_0$ ，则 $F(\omega') = \frac{1}{\beta + j\omega'}$ ，根据例3.4和定理3.6，有

$$
\mathcal {F} ^ {- 1} [ F (\omega^ {\prime}) ] = \mathrm{e} ^ {\mathrm{j} \omega_ {0} t} \mathcal {F} ^ {- 1} [ F (\omega) ] = \left\{ \begin{array}{l l} 0, & t <   0 \\ \mathrm{e} ^ {- \beta t}, & t \geq 0 \end{array} \right.,
$$

因此

$$
\mathcal {F} ^ {- 1} [ F (\omega) ] = \left\{ \begin{array}{l l} 0, & t <   0 \\ \mathrm{e} ^ {- (\beta + \mathrm{j} \omega_ {0}) t}, & t \geq 0 \end{array} \right. 。
$$

例3.13 证明： $\mathcal{F}[f(t)\sin \omega_0t] = \frac{\mathrm{j}}{2} [F(\omega +\omega_0) - F(\omega -\omega_0)]$ 

证明：因为 $\sin \omega_0 t = \frac{1}{2\mathrm{j}} (\mathrm{e}^{\mathrm{j}\omega_0 t} - \mathrm{e}^{-\mathrm{j}\omega_0 t})$ ，则

$$
f (t) \sin \omega_ {0} t = \frac {1}{2 \mathrm{j}} [ f (t) \mathrm{e} ^ {\mathrm{j} \omega_ {0} t} - f (t) \mathrm{e} ^ {- \mathrm{j} \omega_ {0} t} ],
$$

根据Fourier变换的位移性质，则有

$$
\begin{array}{r l} \mathcal {F} [ f (t) \sin \omega_ {0} t ] & = \frac {1}{2 \mathrm{j}} \mathcal {F} [ f (t) \mathrm{e} ^ {\mathrm{j} \omega_ {0} t} - f (t) \mathrm{e} ^ {- \mathrm{j} \omega_ {0} t} ] \\ & = \frac {\mathrm{j}}{2} [ F (\omega + \omega_ {0}) - F (\omega - \omega_ {0}) ]. \end{array}
$$

定理 3.7 Fourier 变换具有对称性质，即

$$
\mathcal {F} [ F (t) ] = 2 \pi f (- \omega) 。\tag{3.30}
$$

证明：由于 $f(t) = \mathcal{F}^{-1}[F(\omega)]$ ，则

$$
f (- t) = \frac {1}{2 \pi} \int_ {\mathbb {R}} F (\omega) \mathrm{e} ^ {\mathrm{j} \omega (- t)} \mathrm{d} \omega ,
$$

将变量 $t$ 和 $\omega$ 互换，则可得

$$
2 \pi f (- \omega) = \int_ {\mathbb {R}} F (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t,
$$

即式(3.30)得证。

定理3.8 Fourier变换具有相似性质，即

$$
\mathcal {F} [ f (a t) ] = \frac {1}{| a |} F \left(\frac {\omega}{a}\right), a \neq 0.\tag{3.31}
$$

证明：由于 $F(\omega)=\mathcal{F}[f(t)]$ ，则a>0时，设 $t'=at$ ，有

$$
\mathcal {F} [ f (a t) ] = \int_ {\mathbb {R}} f (t ^ {\prime}) \mathrm{e} ^ {- \mathrm{j} \frac {\omega}{a} t ^ {\prime}} \mathrm{d} \left(\frac {t ^ {\prime}}{a}\right) = \frac {1}{a} F \left(\frac {\omega}{a}\right) 。
$$

若 $a < 0$ 时，再设 $t' = at$ ，则

$$
\mathcal {F} [ f (a t) ] = - \int_ {\mathbb {R}} f (t ^ {\prime}) \mathrm{e} ^ {- \mathrm{j} \frac {\omega}{a} t ^ {\prime}} \mathrm{d} \left(\frac {t ^ {\prime}}{a}\right) = \frac {1}{- a} F \left(\frac {\omega}{a}\right) 。
$$

综上即得式(3.30)。

定理3.8的物理意义为：若函数（或信号）被压缩 $(|a| > 1)$ ，则其频谱被扩展；若函数（或信号）被扩展 $(|a| < 1)$ ，则其频谱被压缩。

例3.14 若 $f(t)$ 为单边指数衰减函数，根据相似性质，有

$$
\mathcal {F} [ f (a t) ] = \frac {1}{| a |} F \left(\frac {\omega}{a}\right) = \frac {a}{| a | (a \beta + \mathrm{j} \omega)}.
$$

定理3.9 设 $F_{1}(\omega), F_{2}(\omega)$ 分别为 $f_{1}(t), f_{2}(t)$ 的Fourier变换， $\overline{F_1(\omega)}, \overline{F_2(\omega)}$ 为 $F_{1}(\omega), F_{2}(\omega)$ 的共轭函数，则有功率等式

$$
\begin{array}{r l} \int_ {\mathbb {R}} f _ {1} (t) f _ {2} (t) \mathrm{d} t & = \frac {1}{2 \pi} \int_ {\mathbb {R}} F _ {1} (\omega) \overline {{F _ {2} (\omega)}} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {\mathbb {R}} \overline {{F _ {1} (\omega)}} F _ {2} (\omega) \mathrm{d} \omega 。 \end{array}\tag{3.32}
$$

证明：根据Fourier变换和积分交换次序的知识可得

$$
\begin{array}{r l} \int_ {\mathbb {R}} f _ {1} (t) f _ {2} (t) \mathrm{d} t & = \frac {1}{2 \pi} \int_ {\mathbb {R}} f _ {2} (t) \left[ \int_ {\mathbb {R}} F _ {1} (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \right] \mathrm{d} t \\ & = \frac {1}{2 \pi} \int_ {\mathbb {R}} F _ {1} (\omega) \left[ \int_ {\mathbb {R}} f _ {2} (t) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} t \right] \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {\mathbb {R}} F _ {1} (\omega) \left[ \int_ {\mathbb {R}} f _ {2} (t) \mathrm{e} ^ {- \overline {{\mathrm{j} \omega t}}} \mathrm{d} t \right] \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {\mathbb {R}} F _ {1} (\omega) \overline {{\left[ \int_ {\mathbb {R}} f _ {2} (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \right]}} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {\mathbb {R}} F _ {1} (\omega) \overline {{F _ {2} (\omega)}} \mathrm{d} \omega . \end{array}
$$

同理可得第二式。定理得证。

当 $f_{1}(t)=f_{2}(t)=f(t)$ ， $\mathcal{F}[f(t)]=F(\omega)$ 时，则功率等式(3.32)为

$$
\int_ {\mathbb {R}} f ^ {2} (t) \mathrm{d} t = \frac {1}{2 \pi} \int_ {\mathbb {R}} | F (\omega) | ^ {2} \mathrm{d} \omega 。\tag{3.33}
$$

该公式首次出现于Rayleigh（瑞利）有关黑体辐射的论文中。左、右两边的积分均可看作系统的总能量，而被积函数为能量密度。当左边的积分取遍所有坐标值时，右边的积分就取遍所有频谱分量。另外，式(3.33)又被称为Parseval等式。

例3.15 求积分

$$
I = \int_ {0} ^ {+ \infty} \frac {\sin^ {2} \omega}{\omega^ {2}} \mathrm{d} \omega 。
$$

解：因为 $\delta > 0$ 时，矩形脉冲函数

$$
f (t) = \left\{ \begin{array}{l l} 1, & | t | \leq \delta \\ 0, & | t | > \delta \end{array} \right.
$$

的Fourier变换为

$$
F (\omega) = 2 \delta \frac {\sin \delta \omega}{\delta \omega} 。
$$

令 $\delta = 1$ ，并由式(3.33)可得

$$
\int_ {\mathbf {R}} 4 \frac {\sin^ {2} \omega}{\omega^ {2}} \mathrm{d} \omega = 2 \pi \int_ {- 1} ^ {1} 1 ^ {2} \mathrm{d} t = 4 \pi ,
$$

因此根据偶函数的性质，可知

$$
I = \int_ {0} ^ {+ \infty} \frac {\sin^ {2} \omega}{\omega^ {2}} \mathrm{d} \omega = \frac {\pi}{2} 。
$$

定理3.10 设函数 $f(t)$ 在 $(- \infty, +\infty)$ 上连续或只有有限个可去间断点，则(1)当 $|t| \to +\infty$ 时， $f^{(n)}(t) \to 0$ ，有

$$
\mathcal {F} [ f ^ {(n)} (t) ] = (\mathrm{j} \omega) ^ {n} \mathcal {F} [ f (t) ] = (\mathrm{j} \omega) ^ {n} F (\omega), \quad n = 0, 1, \dots ;\tag{3.34}
$$

(2)若积分 $\int_{\mathbb{R}}|t^n f(t)|\mathrm{d}t$ 收敛，则

$$
\mathcal {F} ^ {- 1} [ F ^ {(n)} (\omega) ] = (- \mathrm{j} t) ^ {n} \mathcal {F} ^ {- 1} [ F (\omega) ] = (- \mathrm{j} t) ^ {n} f (t), \quad n = 0, 1, \dots 。\tag{3.35}
$$

证明：由于 $F(\omega)=\mathcal{F}[f(t)]$ ，则对任意 $n=0,1,2\cdots$ ，有

$$
\begin{array}{r l} \mathcal {F} [ f ^ {(n)} (t) ] & = \int_ {\mathbb {R}} f ^ {(n)} (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \int_ {\mathbb {R}} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} (f ^ {(n - 1)} (t)) \\ & = \left. \mathrm{e} ^ {- \mathrm{j} \omega t} f ^ {(n - 1)} (t) \right| _ {- \infty} ^ {+ \infty} - \int_ {\mathbb {R}} f ^ {(n - 1)} (t) \mathrm{d} (\mathrm{e} ^ {- \mathrm{j} \omega t}) \\ & = (\mathrm{j} \omega) \mathcal {F} [ f ^ {(n - 1)} (t) ]. \end{array}
$$

继续采用分部积分公式，直到0阶导数，则可得式(3.34)。同理可证式(3.35)。□

例3.16 求函数

$$
f _ {n} (t) = \left\{ \begin{array}{l l} {E t ^ {n},} & {| t | \leq \frac {\tau}{2}} \\ {0,} & {\text {其他}} \end{array} \right.
$$

的Fourier变换。

解：因为

$$
\begin{array}{r l} & {\mathcal {F} [ f _ {0} (t) ] = \int_ {\mathbb {R}} f _ {0} (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = E \int_ {- \frac {\tau}{2}} ^ {\frac {\tau}{2}} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t} \\ & {\qquad = 2 E \int_ {0} ^ {\frac {\tau}{2}} \cos \omega t \mathrm{d} t = \frac {2 E}{\omega} \sin \frac {\omega \tau}{2} = F _ {0} (\omega).} \end{array}
$$

则由式(3.35)，有

$$
F _ {0} ^ {(n)} (\omega) = \mathcal {F} [ (- j t) ^ {n} f _ {0} (t) ] = (- j) ^ {n} \mathcal {F} [ t ^ {n} f _ {0} (t) ] = (- j) ^ {n} \mathcal {F} [ f _ {n} (t) ],
$$

因此，

$$
\mathcal {F} [ f _ {n} (t) ] = (- \mathrm{j}) ^ {- n} F _ {0} ^ {(n)} (\omega) = \mathrm{j} ^ {n} 2 E \sum_ {k = 0} ^ {n} \mathrm{C} _ {n} ^ {k} \left(\frac {1}{\omega}\right) ^ {(n - k)} \left(\sin \frac {\omega \tau}{2}\right) ^ {(k)}.
$$

同理，可求出 $f(t)=t^{n}e^{-\beta t}$ 在 $t\geq0$ 时的Fourier变换为 $F(\omega)=\frac{n!}{(\beta+j\omega)^{n+1}}$ 。

定理3.11 设集合 $\mathbb{R}_t^n$ 表示 $n$ 维空间 $(- \infty, t]^n$ ，若当 $t \to +\infty$ 时， $n$ 重积分

$$
\int_ {\mathbb {R} _ {t} ^ {n}} f (t) \mathrm{d} t _ {1} \mathrm{d} t _ {2} \dots \mathrm{d} t _ {n} \rightarrow 0,
$$

则

$$
\mathcal {F} \left[ \int_ {\mathbb {R} _ {t} ^ {n}} f (t) \mathrm{d} t _ {1} \mathrm{d} t _ {2} \dots \mathrm{d} t _ {n} \right] = \frac {1}{(\mathrm{j} \omega) ^ {n}} \mathcal {F} [ f (t) ] 。\tag{3.36}
$$

该定理的证明根据定理3.10和分部积分直接可得，此处略去证明。

定理3.10和定理3.11分别称为Fourier变换的微分性质和积分性质。利用它们，可以求解很多微分、积分方程。

介绍完Fourier变换的性质后，再引入卷积运算，以更好地利用Fourier变换。

定义3.3 设 $f_{1}(t)$ 与 $f_{2}(t)$ 在 $(- \infty, +\infty)$ 内有定义，若广义积分

$$
\int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau\tag{3.37}
$$

对任意实数 $t$ 均收敛，则它定义了一个自变量为 $t$ 的函数，称此函数为 $f_{1}(t)$ 与 $f_{2}(t)$ 的卷积，记为 $f_{1}(t)*f_{2}(t)$ 。

卷积由反褶、平移、相乘、积分几个部分组成。即将 $f_{2}(\tau)$ 反褶后，再平移得 $f_{2}(t-\tau)=f_{2}[-(\tau-t)]$ ，再与 $f_{1}(\tau)$ 相乘求积分。因此卷积又称为褶积或卷乘。若采用图解方式则很容易确定积分限。根据定义3.3，很容易验证Fourier变换的卷积满足以下运算法则：

$$
\begin{array}{l l} {f _ {1} (t) * f _ {2} (t) = f _ {2} (t) * f _ {1} (t)} & {\text {(交换律)}} \\ {f _ {1} (t) * [ f _ {2} (t) * f _ {3} (t) ] = [ f _ {1} (t) * f _ {2} (t) ] * f _ {3} (t)} & {\text {(结合律)}} \\ {f _ {1} (t) * [ f _ {2} (t) + f _ {3} (t) ] = f _ {1} (t) * f _ {2} (t) + f _ {1} (t) * f _ {3} (t)} & {\text {(分配律)}} \end{array}
$$

例 3.17 求以下两个函数的卷积:

$$
f (t) = t ^ {2} u (t), \quad g (t) = \left\{ \begin{array}{l l} 1, & | t | \leq 1 \\ 0, & | t | > 1 \end{array} \right. 。
$$

解：根据卷积交换律，有

$$
f (t) * g (t) = \int_ {- \infty} ^ {+ \infty} g (\tau) f (t - \tau) \mathrm{d} \tau 。
$$

如图3.9所示，可将卷积分为几部分。当 $t < -1$ 时， $g(\tau)$ 与 $f(t - \tau)$ 无公共部分，因此 $f(t) * g(t) = 0$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/aa95499e8069c9f23234a64ebea833a195a6c7758875322a033ec89f7eb4cebd.jpg)



图 3.9 卷积之反褶与平移（例3.17）


当 $-1 \leq t \leq 1$ 时， $g(\tau)$ 与 $f(t - \tau)$ 都不为0的公共区间是 $[-1, t]$ ，则

$$
f (t) * g (t) = \int_ {- 1} ^ {t} 1 \cdot (t - \tau) ^ {2} \mathrm{d} \tau = \frac {1}{3} (t + 1) ^ {3};
$$

当 $t > 1$ 时， $g(\tau)$ 与 $f(t - \tau)$ 都不为0的公共区间是[-1,1]，则

$$
f (t) * g (t) = \int_ {- 1} ^ {1} 1 \cdot (t - \tau) ^ {2} \mathrm{d} \tau = \frac {1}{3} (6 t ^ {2} + 2) 。
$$

因此，

$$
f (t) * g (t) = \left\{ \begin{array}{l l} 0, & t <   - 1 \\ \frac {1}{3} (t + 1) ^ {3}, & - 1 \leq t <   1 \\ \frac {1}{3} (6 t ^ {2} + 2), & t \geq 1 \end{array} \right. 。
$$

定理3.12 设 $F_{1}(\omega) = \mathcal{F}[f_{1}(t)], F_{2}(\omega) = \mathcal{F}[f_{2}(t)]$ ，则有

$$
\mathcal {F} [ f _ {1} (t) * f _ {2} (t) ] = F _ {1} (\omega) \cdot F _ {2} (\omega),\tag{3.38}
$$

$$
\mathcal {F} [ f _ {1} (t) \cdot f _ {2} (t) ] = \frac {1}{2 \pi} F _ {1} (\omega) * F _ {2} (\omega),\tag{3.39}
$$

即卷积的Fourier变换等于Fourier变换的乘积, 而乘积的Fourier变换等于Fourier变换的卷积除以 $2\pi$ 。

证明：直接计算可得

$$
\begin{array}{r l} \mathcal {F} [ f _ {1} (t) * f _ {2} (t) ] & = \int_ {\mathbb {R}} [ f _ {1} (t) * f _ {2} (t) ] \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \int_ {\mathbb {R}} \left[ \int_ {\mathbb {R}} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau \right] \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \int_ {\mathbb {R}} f _ {1} (\tau) \mathrm{d} \tau \int_ {\mathbb {R}} f _ {2} (t - \tau) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \int_ {\mathbb {R}} \left[ f _ {1} (\tau) \mathrm{e} ^ {- \mathrm{j} \omega \tau} \int_ {\mathbb {R}} f _ {2} (t - \tau) \mathrm{e} ^ {- \mathrm{j} \omega (t - \tau)} \mathrm{d} (t - \tau) \right] \mathrm{d} \tau \\ & = \int_ {\mathbb {R}} F _ {2} (\omega) f _ {1} (\tau) \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau = F _ {1} (\omega) \cdot F _ {2} (\omega). \end{array}
$$

如此，式(3.38)得证。式(3.39)从右往左同理可得，详细过程留给读者。

例3.18 当 $\alpha, \beta > 0$ 时，求 $f(t) = \frac{\sin \alpha t}{\pi t}$ ， $g(t) = \frac{\sin \beta t}{\pi t}$ 的卷积。

解：设 $F(\omega) = \mathcal{F}[f(t)], G(\omega) = \mathcal{F}[g(t)]$ ，则

$$
F (\omega) = \left\{ \begin{array}{l l} 1, & | \omega | \leq \alpha \\ 0, & | \omega | > \alpha \end{array} \right., \quad G (\omega) = \left\{ \begin{array}{l l} 1, & | \omega | \leq \beta \\ 0, & | \omega | > \beta \end{array} \right.,
$$

因此

$$
F (\omega) \cdot G (\omega) = {\left\{ \begin{array}{l l} {1,} & {| \omega | \leq \gamma} \\ {0,} & {| \omega | > \gamma} \end{array} \right.} \quad ({\text {其中}} \gamma = \min \{\alpha , \beta \}),
$$

由式(3.38)，可得

$$
f (t) * g (t) = \mathcal {F} ^ {- 1} [ F (\omega) \cdot G (\omega) ] = \frac {\sin \gamma t}{\pi t} 。
$$

例 3.19 求 $u(t)$ 单边指数衰减函数 $f(t)$ 的 Fourier 变换的卷积。

解：根据式(3.39)，可得

$$
\mathcal {F} [ u (t) ] * \mathcal {F} [ f (t) ] = 2 \pi \mathcal {F} [ u (t) \cdot f (t) ] = 2 \pi \mathcal {F} [ f (t) ] = \frac {2 \pi}{\beta + j \omega}.
$$

定义3.4 设 $f_{1}(t), f_{2}(t)$ 为两信号函数，则称

$$
R _ {1 2} (\tau) = \int_ {\mathbb {R}} f _ {1} (t) f _ {2} (t + \tau) \mathrm{d} t\tag{3.40}
$$

为它们的互相关函数(cross-correlation function)。特别地，若 $f_{1}(t) = f_{2}(t) = f(t)$ ，则称

$$
R (\tau) = \int_ {\mathbb {R}} f (t) f (t + \tau) \mathrm{d} t\tag{3.41}
$$

为 $f(t)$ 的自相关函数（self-correlation function）。

定理3.13 设 $f_{1}(t), f_{2}(t)$ 的Fourier变换分别为 $F_{1}(\omega), F_{2}(\omega)$ ，则

$$
R _ {1 2} (\tau) = \int_ {\mathbb {R}} f _ {1} (t) f _ {2} (t + \tau) \mathrm{d} t = \mathcal {F} ^ {- 1} [ \overline {{{F _ {1} (\omega)}}} \cdot F _ {2} (\omega) ] 。\tag{3.42}
$$

若 $\mathcal{F}[f(t)] = F(\omega)$ ，则

$$
R (\tau) = \int_ {\mathbb {R}} f (t) f (t + \tau) \mathrm{d} t = \mathcal {F} ^ {- 1} \left[ | F (\omega) | ^ {2} \right] 。\tag{3.43}
$$

证明：由位移性质可知

$$
\mathcal {F} [ f _ {2} (t + \tau) ] = e ^ {j \omega t} \mathcal {F} [ f (t) ],
$$

结合功率等式(3.32)，可得

$$
\begin{array}{l} R _ {1 2} (\tau) = \int_ {\mathbb {R}} f (t) f (t + \tau) \mathrm{d} t = \frac {1}{2 \pi} \int_ {\mathbb {R}} \overline {{F _ {1} (\omega)}} F _ {2} (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \\ = \mathcal {F} ^ {- 1} [ \overline {{F _ {1} (\omega)}} \cdot F _ {2} (\omega) ] = \mathcal {F} ^ {- 1} [ S (\omega) ], \end{array}
$$

则得式(3.42)。不难看出，取 $f_{1}(t)=f_{2}(t)=f(t)$ ，则可得式(3.43)。

作为卷积定理3.12的特殊情况，自相关定理在数字信号处理中可如此解释：信号的自相关函数是其功率频谱 $S(\omega)$ （即能量谱密度）的Fourier逆变换。

例3.20 若函数

$$
f _ {1} (t) = \left\{ \begin{array}{l l} { \frac {b}{a} t,} & {0 \leq t \leq a} \\ {0,} & {\text {其他}} \end{array} \right., \quad f _ {2} (t) = \left\{ \begin{array}{l l} { 1,} & {0 \leq t \leq a} \\ {0,} & {\text {其他}} \end{array} \right.,
$$

求它们的互相关函数 $R_{12}(\tau)$ 。

解：先分析一下积分有效区域。若 $|\tau| > a$ ，则 $t$ 和 $t + \tau$ 不能同时处于区间 $[0, a]$ ，根据函数 $f_{1}(t)$ ， $f_{2}(t)$ 的零取值性可知

$$
R _ {1 2} (\tau) = \int_ {\mathbf {R}} f _ {1} (t) f _ {2} (t + \tau) \mathrm{d} t = 0;
$$

而当 $0 < \tau \leq a$ 时，有

$$
R _ {1 2} (\tau) = \int_ {\mathbb {R}} f _ {1} (t) f _ {2} (t + \tau) \mathrm{d} t = \int_ {0} ^ {a - \tau} \frac {b}{a} t \mathrm{d} t = \frac {b}{2 a} (a - \tau) ^ {2};
$$

当 $-a\leq \tau \leq 0$ 时，有

$$
R _ {1 2} (\tau) = \int_ {\mathbb {R}} f _ {1} (t) f _ {2} (t + \tau) \mathrm{d} t = \int_ {- \tau} ^ {a} \frac {b}{a} t \mathrm{d} t = \frac {b}{2 a} (a ^ {2} - \tau^ {2}).
$$

例 3.21 求单边指数衰减信号的自相关函数与能量谱密度 $S(\omega)$ 。

解：单边指数衰减信号的函数为

$$
f (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ \mathrm{e} ^ {- \beta t}, & t \geq 0 \end{array} \right. (\beta > 0),
$$

则当 $\tau > 0$ 时，有

$$
\begin{array}{r l} & {R (\tau) = \int_ {\mathbb {R}} f (t) f (t + \tau) \mathrm{d} t = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- \beta t} \mathrm{e} ^ {- \beta (t + \tau)} \mathrm{d} t} \\ & {\qquad = - \frac {\mathrm{e} ^ {- \beta \tau}}{2 \beta} \mathrm{e} ^ {- 2 \beta t} \bigg | _ {0} ^ {+ \infty} = \frac {\mathrm{e} ^ {- \beta \tau}}{2 \beta};} \end{array}
$$

当 $\tau < 0$ 时，有

$$
R (\tau) = \int_ {- \tau} ^ {+ \infty} \mathrm{e} ^ {- \beta t} \mathrm{e} ^ {- \beta (t + \tau)} \mathrm{d} t = - \frac {\mathrm{e} ^ {- \beta \tau}}{2 \beta} \mathrm{e} ^ {- 2 \beta t} \bigg | _ {- \tau} ^ {+ \infty} = \frac {\mathrm{e} ^ {\beta \tau}}{2 \beta} 。
$$

综合两式可得 $R(\tau) = \frac{\mathrm{e}^{-\beta|\tau|}}{2\beta}$ ，其能量谱密度为

$$
\begin{array}{l} S (\omega) = \mathcal {F} [ R (\tau) ] = \int_ {\mathbb {R}} \frac {\mathrm{e} ^ {- \beta | \tau |}}{2 \beta} \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau \\ = \frac {1}{\beta} \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- \beta \tau} \cos \omega \tau \mathrm{d} \tau = \frac {1}{\beta^ {2} + \omega^ {2}}. \end{array}
$$

## 3.5 Fourier变换的应用

数学在其他学科的应用中，首要的任务是建立相应的数学模型。对于比较复杂的系统，可以建立非线性模型；但一般而言，为了求解方便，线性模型是最好的选择。线性系统具有很好的性质，它可以平移、对称、反射、叠加，这些特性在振动力学、无线电技术、自动控制理论、数字图像处理等工程技术领域中都十分重要。本节将应用Fourier变换来求解该类系统。

例3.22 求积分微分方程

$$
a x ^ {\prime} (t) + b x (t) + c \int_ {- \infty} ^ {t} x (t) \mathrm{d} t = h (t)
$$

的解 $x(t)$ ，其中 $a, b, c$ 为常数， $h(t)$ 为已知实变函数。

解：设 $H(\omega) = \mathcal{F}[h(t)]$ ，方程两边同时施以Fourier变换，根据定理3.10和定理3.11，可得

$$
a \mathrm{j} \omega \mathcal {F} [ x (t) ] + b \mathcal {F} [ x (t) ] + \frac {c}{\mathrm{j} \omega} \mathcal {F} [ x (t) ] = H (\omega),
$$

合并左边可解出

$$
x (t) = \left(a j \omega + b + \frac {c}{j \omega}\right) ^ {- 1} \mathcal {F} ^ {- 1} [ H (\omega) ] _ {\circ}
$$

此题用Fourier变换法可解的关键是 $h(t)$ 的Fourier变换必须存在，否则不能使用此方法。（在Fourier变换不存在的情况下，可以考虑后文的Laplace变换。）

例3.23 求解积分方程

$$
\int_ {0} ^ {+ \infty} f (t) \cos \omega t \mathrm{d} t = \left\{ \begin{array}{l l} 1 - \omega , & 0 \leq \omega \leq 1 \\ 0, & \omega > 1 \end{array} \right. 。
$$

解: 由于函数 $f(t)$ 的定义域为 $[0, +\infty)$ , 将其扩充为整个实数空间 $(-\infty, +\infty)$ 的偶函数, 则

$$
\begin{array}{l} f (t) = \frac {1}{2 \pi} \int_ {\mathbb {R}} \left[ \int_ {\mathbb {R}} f (t ^ {\prime}) \mathrm{e} ^ {- \mathrm{j} \omega t ^ {\prime}} \mathrm{d} t ^ {\prime} \right] \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \\ = \frac {1}{2 \pi} \int_ {\mathbb {R}} \int_ {\mathbb {R}} f (t ^ {\prime}) \mathrm{e} ^ {\mathrm{j} \omega (t - t ^ {\prime})} \mathrm{d} \omega \mathrm{d} t ^ {\prime} \\ = \frac {1}{2 \pi} \int_ {\mathbb {R}} \int_ {\mathbb {R}} f (t ^ {\prime}) [ \cos \omega (t - t ^ {\prime}) + \underline {{\mathrm{j} \sin \omega (t - t ^ {\prime})}} ] \mathrm{d} \omega \mathrm{d} t ^ {\prime} \\ = \frac {1}{\pi} \int_ {\mathbb {R} ^ {+}} \int_ {\mathbb {R}} f (t ^ {\prime}) (\cos \omega t \cos \omega t ^ {\prime} + \underline {{\sin \omega t \sin \omega t ^ {\prime}}}) \mathrm{d} t ^ {\prime} \mathrm{d} \omega \\ = \frac {2}{\pi} \int_ {\mathbb {R} ^ {+}} \left[ \int_ {\mathbb {R} ^ {+}} f (t ^ {\prime}) \cos \omega t ^ {\prime} \mathrm{d} t ^ {\prime} \right] \cos \omega t \mathrm{d} \omega \\ = \frac {2}{\pi} \int_ {0} ^ {1} (1 - \omega) \cos \omega t \mathrm{d} \omega = \frac {2 (1 - \cos t)}{\pi t ^ {2}} (x > 0). \end{array}
$$

其中下划线部分，表示其为关于积分变量的奇函数，其在对称区间的积分等于0。

还可以利用卷积定理来求解积分方程。

例3.24 求解方程

$$
\int_ {\mathbb {R}} \frac {y (u) \mathrm{d} u}{(x - u) ^ {2} + a ^ {2}} = \frac {1}{x ^ {2} + b ^ {2}} \quad (0 <   a <   b) 。
$$

解：由于

$$
y (x) * \frac {1}{x ^ {2} + a ^ {2}} = \int_ {\mathbb {R}} \frac {y (u) \mathrm{d} u}{(x - u) ^ {2} + a ^ {2}},
$$

由卷积定理，有

$$
\mathcal {F} \left[ y (x) * \frac {1}{x ^ {2} + a ^ {2}} \right] = \mathcal {F} [ y (x) ] \cdot \mathcal {F} \left[ \frac {1}{x ^ {2} + a ^ {2}} \right] = \mathcal {F} \left[ \frac {1}{x ^ {2} + b ^ {2}} \right].
$$

而根据围道积分（请读者自行验证），可得

$$
\mathcal {F} \left[ \frac {1}{x ^ {2} + a ^ {2}} \right] = \int_ {\mathbb {R}} \frac {\mathrm{e} ^ {- \mathrm{j} \omega t}}{x ^ {2} + a ^ {2}} \mathrm{d} x = \frac {\pi}{a} \mathrm{e} ^ {- a | \omega |},
$$

同理可得

$$
\mathcal {F} \left[ \frac {1}{x ^ {2} + b ^ {2}} \right] = \frac {\pi}{b} \mathrm{e} ^ {- b | \omega |},
$$

因此

$$
\mathcal {F} [ y (x) ] = \frac {a}{b} \mathrm{e} ^ {- (b - a) | \omega |},
$$

求逆变换可得

$$
y (x) = \mathcal {F} ^ {- 1} \left[ \frac {a}{b} \mathrm{e} ^ {- (b - a) | \omega |} \right] = \frac {a}{b \pi} \cdot \frac {b - a}{x ^ {2} + (b - a) ^ {2}}.
$$

Fourier变换在电路系统的数学模型的求解中，亦可大显身手。

例 3.25 如图3.10所示，求具有电动势 $f(t)$ 的LRC电路的电流，其中L是电感，R是电阻，C是电容， $f(t)$ 是电动势。

解：设 $I(t)$ 为电路在t时刻的电流，由Kirchhoff（基尔霍夫）定律，其满足积分微分方程

$$
L \frac {\mathrm{d} I}{\mathrm{d} t} + R I + \frac {1}{C} \int_ {- \infty} ^ {t} I \mathrm{d} t = f (t),
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/f3f4ceacefde208738210cccaa90008d98da25d206dd8a144e59e99e66ddff34.jpg)



图 3.10 LRC电路的电流


推导出

$$
L \frac {\mathrm{d} ^ {2} I}{\mathrm{d} t ^ {2}} + R \frac {\mathrm{d} I}{\mathrm{d} t} + \frac {I}{C} = f ^ {\prime} (t) 。
$$

对此二阶微分方程两端取Fourier变换得

$$
\left[ L (\mathrm{j} \omega) ^ {2} + R \mathrm{j} \omega + \frac {1}{C} \right] \mathcal {F} [ I (t) ] = \mathrm{j} \omega \mathcal {F} [ f (t) ],
$$

因此

$$
I (t) = \mathcal {F} ^ {- 1} \left[ \frac {\mathrm{j} \omega \mathcal {F} [ f (t) ]}{- L \omega^ {2} + R \mathrm{j} \omega + \frac {1}{C}} \right] = \frac {\mathrm{j} \omega f (t)}{- L \omega^ {2} + R \mathrm{j} \omega + \frac {1}{C}} 。
$$

Fourier变换在微分方程的求解中，更是得心应手。

例3.26 求常系数非齐次线性微分方程

$$
\frac {\mathrm{d} ^ {2}}{\mathrm{d} t ^ {2}} y (t) - y (t) = - f (t)
$$

的解，其中 $f(t)$ 为已知函数。

解：设 $\mathcal{F}[y(t)] = Y(\omega),\mathcal{F}[f(t)] = F(\omega)$ ，利用Fourier变换的线性性质和微分性质，可得

$$
(\mathrm{j} \omega) ^ {2} Y (\omega) - Y (\omega) = - F (\omega),
$$

因此

$$
Y (\omega) = \frac {1}{1 + \omega^ {2}} F (\omega) 。
$$

两边同取Fourier逆变换，有

$$
y (t) = \frac {1}{2 \pi} \int_ {\mathbb {R}} \frac {1}{1 + \omega^ {2}} F (\omega) e ^ {j \omega t} d \tau 。
$$

由于

$$
\mathcal {F} \left[ \mathrm{e} ^ {- | t |} \right] = \frac {2}{1 + \omega^ {2}},
$$

所以

$$
y (t) = \frac {1}{2} \mathrm{e} ^ {- | t |} * f (t) = \frac {1}{2} \int_ {\mathbb {R}} f (\tau) \mathrm{e} ^ {- | t - \tau |} \mathrm{d} \tau 。
$$

若能确定 $f(t)$ 的表达式，则可确定 $y(t)$ 的表达式。

除了求解常微分方程之外，Fourier变换对于求解偏微分方程也同样奏效。

例 3.27 利用Fourier变换求解一维波动方程的初值问题:

$$
\left\{ \begin{array}{l l} \frac {\partial^ {2} u}{\partial t ^ {2}} = \frac {\partial^ {2} u}{\partial x ^ {2}}, & (x \in \mathbb {R}, t > 0) \\ u | _ {t = 0} = \cos x, & \left. \frac {\partial u}{\partial t} \right| _ {t = 0} = \sin x \end{array} \right.
$$

解：根据自变量的定义域，本题关于 $x$ 求Fourier变换。设 $\mathcal{F}[u(x,t)] = U(\omega ,t)$ 对定解问题两边同取Fourier变换，有

$$
\begin{array}{r l} & {\mathcal {F} \left[ \frac {\partial^ {2} u}{\partial x ^ {2}} \right] = (\mathrm{j} \omega) ^ {2} U (\omega , t) = - \omega^ {2} U (\omega , t),} \\ & {\mathcal {F} \left[ \frac {\partial^ {2} u}{\partial t ^ {2}} \right] = \frac {\partial^ {2}}{\partial t ^ {2}} \mathcal {F} [ u (x, t) ] = \frac {\mathrm{d} ^ {2}}{\mathrm{d} t ^ {2}} U (\omega , t),} \\ & {\mathcal {F} [ \cos x ] = \pi [ \delta (\omega + 1) + \delta (\omega - 1) ],} \\ & {\mathcal {F} [ \sin x ] = \pi \mathrm{j} [ \delta (\omega + 1) - \delta (\omega - 1) ],} \end{array}
$$

因此，原初值问题转化为

$$
\left\{ \begin{array}{l l} \frac {\mathrm{d} ^ {2} U}{\mathrm{d} t ^ {2}} = - \omega^ {2} U (\omega , t) \\ U | _ {t = 0} = \mathcal {F} [ \cos x ], & \left. \frac {\partial U}{\partial t} \right| _ {t = 0} = \mathcal {F} [ \sin x ] \end{array} \right.
$$

其通解为

$$
U (\omega , t) = c _ {1} \sin \omega t + c _ {2} \cos \omega t.
$$

由初始条件可得

$$
\begin{array}{l} c _ {1} = \frac {\pi}{\omega} \mathrm{j} [ \delta (\omega + 1) - \delta (\omega - 1) ], \\ c _ {2} = \pi [ \delta (\omega + 1) + \delta (\omega - 1) ] _ {\circ} \end{array}
$$

对 $U(\omega,t)$ 做Fourier逆变换，且利用 $\delta$ 函数的筛选性质，可得原方程的解为

$$
u (x, t) = \mathcal {F} ^ {- 1} [ U (\omega , t) ] = \cos (t - x) 。
$$

更多有关Fourier变换在求解微分、积分方程和物理、工程等领域的应用，读者可参考下一章Laplace变换的应用。读完全书就会发现，Laplace变换的可应用性比Fourier变换的更为广泛。

## 3.6 小结与习题

本章从周期函数的Fourier级数出发，导出非周期函数的Fourier积分公式，并由此得到Fourier变换，进而讨论了Fourier变换的一些基本性质及应用。

一直以来，Fourier级数展开被称为最辉煌、最大胆的思想。从分析的角度看，它是用简单函数去逼近或代替复杂函数；从几何观点看，它是以一族正交函数为基向量，将函数空间进行正交分解，相应的系数即为坐标；从交换的角度看，它建立了周期函数与序列之间的对应关系；而从物理意义上看，它将信号分解为一系列简谐波的复合，从而建立了频谱理论。

Fourier变换是Fourier级数由周期函数向非周期函数的演变，它通过特定形式的积分建立了函数之间的对应关系。一方面，它仍然具有明确的物理含义；另一方面，它也成为一种非常有用的数学工具。因此它既能从频谱的角度来描述函数（或信号）的特征，又能简化运算，方便问题的求解。Fourier变换一般要求函数绝对可积，但在引入了δ函数并提出广义Fourier积分的概念后，放宽了对函数的要求。特别是周期函数也可进行Fourier变换，从而使Fourier级数与Fourier变换统一起来，前者成为后者的一个特例。

本章所讨论的Fourier变换均是针对实值函数的。事实上，其对于复变函数也是成立的。这时，可将Fourier变换写成如下的对称形式：

$$
\begin{array}{c} \overline {{F (\omega)}} = \frac {1}{\sqrt {2 \pi}} \int_ {\mathbb {R}} \overline {{f (t)}} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t, \\ f (t) = \frac {1}{\sqrt {2 \pi}} \int_ {\mathbb {R}} F (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega . \end{array}
$$

这种优美的数学形式，加上真实的物理含义以及极好的变换性质，使之被誉为“一首优美的数学诗”。

如 $f(t)$ 为某实变函数，经过积分变换F得到与 $f(t)$ 一一对应的实（或复）变函数 $F(\omega)$ ；反之， $F(\omega)$ 经过积分逆变换 $F^{-1}$ 得到对应的 $f(t)$ 。而

$$
\mathcal {F} [ f ^ {\prime} (t) ] = \mathrm{j} \omega F (\omega), \quad \mathcal {F} \left[ \int_ {- \infty} ^ {t} f (t) \mathrm{d} t \right] = \frac {1}{\mathrm{j} \omega} F (\omega),
$$

即将 $f(t)$ 的微积分运算经过积分变换转化成 $F(\omega)$ 的代数运算，再由 $F(\omega)$ 的运算结果经积分逆变换便得到 $f(t)$ 的微积分运算结果。

1. 求函数 $f(t) = \left\{ \begin{array}{ll} \mathrm{e}^t, & t \leq 0 \\ 0, & t > 0 \end{array} \right.$ 的Fourier变换。

2. 求函数 $f(t) = \left\{ \begin{array}{ll} 1 - t^2, & |t| \leq 1 \\ 0, & |t| > 1 \end{array} \right.$ 的Fourier变换。

3. 求函数 $f(t) = \left\{ \begin{array}{ll} 1, & |t| \leq 1 \\ 0, & |t| > 1 \end{array} \right.$ 的Fourier变换，并用以证明积分等式

$$
\int_ {\mathbb {R} ^ {+}} \frac {\sin \omega \cos \omega t}{\omega} \mathrm{d} \omega = \left\{ \begin{array}{l l} \pi / 2, & | t | <   1 \\ \pi / 4, & | t | = 1 \\ 0, & | t | > 1 \end{array} \right. 。
$$

4. 求函数 $f(t) = \left\{ \begin{array}{ll} \sin t, & |t| \leq \pi \\ 0, & |t| > \pi \end{array} \right.$ 的Fourier变换，并用以证明积分等式

$$
\int_ {0} ^ {+ \infty} \frac {\sin \omega \pi \sin \omega t}{1 - \omega^ {2}} \mathrm{d} \omega = \left\{ \begin{array}{l l} \frac {\pi}{2} \sin t, & | t | <   \pi \\ \frac {\pi}{4} \sin t, & | t | = \pi \\ 0, & | t | > \pi \end{array} \right. 。
$$

5. 求下列函数的Fourier逆变换：

(1) $F(\omega) = \frac{2}{(3 + \mathrm{j}\omega)(5 + \mathrm{j}\omega)}$ ; (2) $F(\omega) = \frac{1}{(2 + \mathrm{j}\omega)(1 - \mathrm{j}\omega)}$ . 

6. 已知 $F(\omega) = \pi[\delta(\omega + \omega_0) + \delta(\omega - \omega_0)]$ 为 $f(t)$ 的Fourier变换，求 $f(t)$ 。

7. 证明：若 $f(t)$ 满足Fourier积分的条件，则当其为偶函数时，有

$$
f (t) = \int_ {\mathbb {R} ^ {+}} b (\omega) \sin \omega t \mathrm{d} \omega ,
$$

其中

$$
b (\omega) = \frac {2}{\pi} \int_ {\mathbb {R} ^ {+}} f (\tau) \sin \omega t d \omega ;
$$

当其为奇函数时，有

$$
f (t) = \int_ {\mathbb {R} ^ {+}} a (\omega) \cos \omega t \mathrm{d} \omega ,
$$

其中

$$
a (\omega) = \frac {2}{\pi} \int_ {\mathbb {R} ^ {+}} f (\tau) \cos \omega t \mathrm{d} \omega 。
$$

8. 已知 $\mathcal{F}[f(t)] = F(\omega)$ , 且 $f(t), F(\omega)$ 在无穷远处都趋于0, 求下列函数的Fourier变换:

(1) $tf(t)$ ; (2) $(1 - t)f(1 - t)$ ; (3) $tf(2t)$ ; (4) $f(2t - 2)$ ; (5) $tf'(t)$ . 

9. 求函数

$$
f (t) = \left\{ \begin{array}{l l} {0,} & {t <   1} \\ {1,} & {t \geq 1} \end{array} \right. \text {和} g (t) = \left\{ \begin{array}{l l} {0,} & {t <   1} \\ {\mathrm{e} ^ {- t},} & {t \geq 1} \end{array} \right.
$$

的卷积 $f(t)*g(t)$ 。

10. 设函数 $f(t) = u(t)e^{-at} (a > 0)$ , $g(t) = u(t)\sin t$ ，利用Fourier变换的卷积定理，求卷积 $f(t) * g(t)$ .

11. 设 $f(t) = \mathrm{e}^{-\beta t} u(t) \cos \omega_0 t (\beta > 0)$ ，求 $\mathcal{F}[f(t)]$ 。

12. 求函数 $f(t) = \sin \omega_0 t \cdot u(t)$ 的Fourier变换。

13. 设 $\lim_{|t|\to+\infty}f'(t)=\lim_{|t|\to+\infty}\int_{-\infty}^{t}f(t)\mathrm{d}t=0$ ，利用Fourier变换，求下列微积分方程：

(1) $f^{\prime}(t) + f(t) = \delta (t), t\in \mathbb{R};$ 

(2) $f^{\prime}(t) - 4\int_{-\infty}^{t}f(t)\mathrm{d}t = \mathrm{e}^{-|t|}, t\in \mathbb{R};$ 

(3) $\int_{\mathbb{R}} \mathrm{e}^{-|t - \tau|} y(\tau) \, \mathrm{d}\tau = \sqrt{2\pi} \, \mathrm{e}^{-\frac{t^2}{2}}$ 。 

14. 求解下列偏微分方程的定解：

$$
\left\{ \begin{array}{l l} \frac {\partial u}{\partial t} = a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}} + A u & (x \in \mathbb {R}, t > 0, a > 0) \\ u | _ {t = 0} = \delta (x) \end{array} \right.
$$

$$
\left\{ \begin{array}{l} \frac {\partial^ {2} u}{\partial t ^ {2}} = \frac {\partial^ {2} u}{\partial x ^ {2}} + t \sin x \quad (x \in \mathbb {R}, t > 0) \\ u | _ {t = 0} = 0, \quad \left. \frac {\partial u}{\partial t} \right| _ {t = 0} = \sin x \end{array} \right. \tag {2}
$$

$$
\left\{ \begin{array}{l} \frac {\partial u}{\partial t} = \frac {\partial^ {2} u}{\partial x ^ {2}} + A u, \quad (x > 0, t > 0) \\ u | _ {x = 0} = 0, \quad u | _ {t = 0} = \left\{ \begin{array}{l l} 1, & 0 <   x <   1 \\ 0, & x \geq 1 \end{array} \right. \end{array} \right.
$$

## 第四章 Laplace变换及其应用

上一章介绍的Fourier变换无疑在许多领域发挥了重要作用，特别是在信号处理领域，直到今天它仍然是最基本的分析和处理工具，甚至可以说信号分析本质上即Fourier分析（谱分析）。但任何方法总有它的局限性，Fourier变换也是如此。因此人们根据Fourier变换的一些不足之处进行了各种各样的改进。这些改进大体上分为两个方面，其一是提高它对问题的刻画能力，如窗口Fourier变换、小波变换等；其二是扩大它本身的适用范围。本章要介绍的是后者。

从前文已经知道，Fourier变换建立在Fourier级数的基础上。一个函数除了要满足Dirichlet条件外，一般来说还要在 $(- \infty, + \infty)$ 上绝对可积才有古典意义下的Fourier变换。然而绝对可积是一个相当强的条件，即使是一些很简单的函数，如线性函数、正、余弦函数等，都不满足此条件。引入 $\delta$ 函数后，Fourier变换的适用范围被拓宽了许多，使得“缓增”函数也能进行Fourier变换，但对于指数级的增长函数仍无能为力。另外，进行Fourier变换必须在整个实轴上有意义，但在工程实际问题中，许多以时间 $t$ 为自变量的函数在 $t < 0$ 时是无意义的，或者是不需要考虑的。因此在使用Fourier变换处理问题时，具有一定的局限性。

有鉴于此，19世纪末，英国工程师Heaviside改进了原有的算子法，使其既具有类似于Fourier变换的性质，又能克服上述不足。由于其数学根源来自于Laplace，因此被称为Laplace变换。Laplace变换的实质仍是积分运算。但因其对像原函数的要求比起Fourier变换要弱得多，因此它比Fourier变换的使用面要广很多。

## 4.1 Laplace变换的概念

将单位阶跃函数 $u(t)$ 和单边指数衰减函数，分别乘以任意函数 $\varphi(t)$ 。请读者注意其效用，用 $u(t)$ 乘以 $\varphi(t)$ ，可以使积分区间由整个实轴 $(-∞,+∞)$ 变成半实轴 $[0,+∞)$ ；用 $e^{-βt}$ 乘以 $\varphi(t)$ ，由于 $e^{-βt}$ 的指数衰减性，则使得 $\varphi(t)e^{-βt}$ 极有可能在正实轴变得绝对可积。如此一来，若把 $\varphi(t)$ 同时乘以单位阶跃函数 $u(t)$ 和指数衰减函数 $e^{-βt}$ ，则显然可以克服Fourier变换的上述两个缺点。

事实上，对 $\varphi(t)u(t)e^{-\beta t}$ 作Fourier变换，可得

$$
\int_ {- \infty} ^ {+ \infty} \varphi (t) u (t) \mathrm{e} ^ {- \beta t} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t,
$$

其中 $f(t)=\varphi(t)u(t)$ ， $s=\beta+j\omega$ ，只要 $\beta$ 选择适当，该积分绝对收敛。设

$$
F (s) = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t,\tag{4.1}
$$

由此式所确定的函数 $F(s)$ ，实际上是由 $f(t)$ 通过一种新的变换得来的，这种变换被称为Laplace变换。

定义4.1. 设函数 $f(t)$ 是定义在 $[0, +\infty)$ 上的实值函数，若积分式(4.1)绝对收敛，则称 $F(s)$ 为 $f(t)$ 的Laplace变换，记为

$$
F (s) = \mathscr {L} [ f (t) ];
$$

相应地，称 $f(t)$ 为 $F(s)$ 的Laplace逆变换，记为

$$
f (t) = \mathscr {L} ^ {- 1} [ F (s) ] 。
$$

有时也称 $f(t)$ 与 $F(s)$ 分别为像原函数和像函数。

除上述方法外，类似于Fourier积分的引入方法，还可通过对幂级数 $\sum_{n=0}^{+\infty} C_n z^n$ 作推广导出Laplace变换。将变量 $z$ 换成 $\mathrm{e}^{-s}$ ，指数 $n$ 换作从0到 $+\infty$ 的连续变量 $t$ ，系数 $C_n$ 换作函数 $f(t)$ ，无穷和式换成积分，便得到了含复参变量 $s$ 的Laplace广义积分

$$
\sum_ {n = 0} ^ {+ \infty} C _ {n} z ^ {n} = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t 。\tag{4.2}
$$

由于幂级数的收敛域是一个圆盘，该圆盘经过映照 $z=e^{-s}$ 变为复平面上的右半平面，在右半平面上Laplace广义积分是收敛的。收敛的Laplace积分在右半平面上同时定义了一个关于变量s的函数 $F(s)$ ，这个函数被称为复频函数，s为复频率。显然， $F(s)$ 是函数 $f(t)\mathrm{e}^{-t\operatorname{Re}(s)}$ 的频谱函数，由此可见Laplace积分的物理意义。（可参考Fourier积分的物理意义进行对照说明。）

例 4.1 分别求单位阶跃函数 $u(t)$ 、符号函数sgn t 和 $f(t)=1$ 的 Laplace 变换。

解：由式(4.1)，当 $\operatorname{Re}(s) > 0$ 时（若 $\operatorname{Re}(s) \leq 0$ ，积分不收敛），有

$$
\mathcal {L} [ u (t) ] = \int_ {0} ^ {+ \infty} u (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{s},
$$

$$
\mathcal {L} [ \mathrm{sgn} t ] = \int_ {0} ^ {+ \infty} (\mathrm{sgn} t) \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{s},
$$

$$
\mathcal {L} [ 1 ] = \int_ {0} ^ {+ \infty} 1 \cdot \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{s} 。
$$

该例表明，这三个函数经过Laplace变换后，像函数是一样的，这一点应不难理解。现在的问题是对像函数 $F(s)=\frac{1}{s}(\mathrm{Re}(s)>0)$ 而言，其像原函数到底是哪一个呢？根据公式，所有在t>0时为1的函数均可作为像原函数，这是因为在Laplace变换所应用的场合，并不需要关心函数 $f(t)$ 在t<0时的取值情况。但为了讨论和描述方便，一般约定，在Laplace变换中所提到的函数 $f(t)$ 均理解为当t<0时取零值。例如当我们写下函数 $f(t)=\sin t$ 时，应理解为 $f(t)=u(t)\sin t$ 。

还需要特别说明的是，定义4.1中只给出了Laplace逆变换的概念而没有给出具体公式，上一段所说的反推法可以作为一种方法，而具体的求取公式需要专门的计算方法，留待4.3节阐述。

例4.2 分别求函数 $\mathrm{e}^{\alpha t}, \mathrm{e}^{-\alpha t}, \mathrm{e}^{\mathrm{j}\omega t} (\alpha > 0, \omega \in \mathbb{R})$ 的Laplace变换。

解：由式(4.1)，有

$$
\begin{array}{r l} \mathcal {L} [ \mathrm{e} ^ {\alpha t} ] & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {\alpha t} \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {1}{\alpha - s} \left. \mathrm{e} ^ {(\alpha - s) t} \right| _ {0} ^ {+ \infty} = \frac {1}{s - \alpha} \quad (\operatorname{Re} (s) > \alpha), \\ \mathcal {L} [ \mathrm{e} ^ {- \alpha t} ] & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- \alpha t} \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {1}{- \alpha - s} \left. \mathrm{e} ^ {(- \alpha - s) t} \right| _ {0} ^ {+ \infty} = \frac {1}{s + \alpha} \quad (\operatorname{Re} (s) > - \alpha), \\ \mathcal {L} [ \mathrm{e} ^ {\mathrm{j} \omega t} ] & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {1}{\mathrm{j} \omega - s} \left. \mathrm{e} ^ {(\mathrm{j} \omega - s) t} \right| _ {0} ^ {+ \infty} = \frac {1}{s - \mathrm{j} \omega} \quad (\operatorname{Re} (s) > 0). \end{array}
$$

从上面的例子可以看出，Laplace变换的确扩大了Fourier变换的使用范围，而且变换存在的条件也比Fourier变换弱得多。但是对一个函数作Laplace变换也还是要具备一些条件的。那么一个函数究竟满足什么条件时，它的Laplace变换一定存在呢？下面的定理将部分地回答这个问题。

定理 4.1 设函数 $f(t)$ 满足如下条件:

(1)在 $t > 0$ 的任何有限区间上分段连续；

(2)当 $t\to+\infty$ 时， $f(t)$ 具有有限的增长性，即存在常数M>0, $c\geq0$ ，使

$$
| f (t) | \leq M \mathrm{e} ^ {c t} \quad (0 \leq t <   + \infty),\tag{4.3}
$$

则像函数 $F(s)$ 在半平面 $\mathrm{Re}(s)>c$ 上一定存在，且是解析的（其中c称为函数 $f(t)$ 的增长指数上限）。

证明：设 $s = \beta + j\omega$ ，则由于 $\mathrm{e}^{\mathrm{j}\omega}$ 始终在单位圆周上，因此 $|\mathrm{e}^{-st}| = \mathrm{e}^{-\beta t}$ 。由不等式(4.3)可得

$$
| F (s) | = \left| \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \right| \leq M \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- (\beta - c) t} \mathrm{d} t.
$$

因 $\mathrm{Re}(s)=\beta>c$ ，即 $\beta-c>0$ ，由含参变量的广义积分性质可知，上式右端积分（一致）收敛，因此 $F(s)$ 在半平面 $\mathrm{Re}(s)>c$ 上存在。不仅如此，在此积分号内对s求导数所得的积分在 $\mathrm{Re}(s)>c$ 内也一致收敛，根据复变函数的解析函数理论，可知 $F(s)$ 在半平面 $\mathrm{Re}(s)>c$ 内是解析的。

对于这个存在性定理，可如此简单地去理解，即一个函数，即使其模随着 $t$ 的增大而增大，但只要不比某个指数函数增长得快，则其Laplace变换就存在。这一点可以从Laplace变换与Fourier变换的关系中得到一种直观的解释。常见的大部分函数都是满足该条件的，如幂函数、三角函数、指数函数等。而函数 $\mathrm{e}^{t^2}$ 则不满足，因为上述条件中的 $M, c$ 不存在。必须注意的是，定理4.1中的条件只是充分条件，而不是必要条件。

另外，关于存在域，定理4.1中所给的也是一个充分性的结论，一般说来还会“大”一些。但从形式上看，它往往是一个半平面。具体说来，对任何一个函数 $f(t)$ ，其Laplace变换 $F(s)$ 为下列三种情况之一：

(1) $F(s)$ 不存在；

(2) $F(s)$ 处处存在，即存在域是全平面；

(3) 存在实数 $s_0$ ，当 $\mathrm{Re}(s) > s_0$ 时， $F(s)$ 存在；当 $\mathrm{Re}(s) < s_0$ 时， $F(s)$ 不存在，即存在域为 $\mathrm{Re}(s) > s_0$ 。

有时对于某些在零点有特殊性质的函数必须考虑其“右积分”和“左积分”，即

$$
\begin{array}{l} \mathcal {L} _ {+} [ f (t) ] = \int_ {0 ^ {+}} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t, \\ \mathcal {L} _ {-} [ f (t) ] = \int_ {0 ^ {-}} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t. \end{array}\tag{4.4}
$$

其中，左积分称为 $0^{-}$ 系统，在电路上 $0^{-}$ 表示换路前终止时刻；右积分称为 $0^{+}$ 系统，在电路上 $0^{+}$ 表示换路后初始时刻。而且还满足

$$
\mathcal {L} _ {-} [ f (t) ] = \int_ {0 ^ {-}} ^ {0 ^ {+}} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t + \mathcal {L} _ {+} [ f (t) ] 。
$$

显然，若 $f(t)$ 在 $t = 0$ 时有界，则

$$
\int_ {0 ^ {-}} ^ {0 ^ {+}} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t = 0 。
$$

这时，式(4.4)所定义的“右积分”和“左积分”是相等的，即

$$
\mathcal {L} _ {+} [ f (t) ] = \mathcal {L} _ {-} [ f (t) ].
$$

但是，若 $f(t)$ 包含了 $\delta$ 函数时，就必须首先区分是“右积分”还是“左积分”，因为 $\delta$ 函数在零点不是有界的。事实上，根据 $\delta$ 函数的筛选性质，可知

$$
\begin{array}{l} \mathcal {L} _ {+} [ \delta (t) ] = \int_ {0 ^ {+}} ^ {+ \infty} \delta (t) \mathrm{e} ^ {- s t} \mathrm{d} t = 0, \\ \mathcal {L} _ {-} [ \delta (t) ] = \int_ {0 ^ {-}} ^ {0 ^ {+}} \delta (t) \mathrm{e} ^ {- s t} \mathrm{d} t + \int_ {0 ^ {+}} ^ {+ \infty} \delta (t) \mathrm{e} ^ {- s t} \mathrm{d} t \\ = \int_ {0 ^ {-}} ^ {0 ^ {+}} \delta (t) \mathrm{e} ^ {- s t} \mathrm{d} t = 1. \end{array}
$$

可见，若 $f(t)$ 包含了 $\delta$ 函数，就必须事先说明积分下限。为了计算方便，规定所有的Laplace变换都是左积分。

例 4.3 求 $\delta$ 函数的 Laplace 变换。

解：根据上述叙述，再结合δ函数的筛选性质，有

$$
\mathcal {L} [ \delta (t) ] = \int_ {0 ^ {-}} ^ {+ \infty} \delta (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \left. \mathrm{e} ^ {- s t} \right| _ {t = 0} = 1.
$$

例 4.4 求下列函数的Laplace变换:

(1) $f(t)=\delta(t)\cos t-u(t)\sin t;\quad(2)f(t)=\left\{\begin{array}{ll}3,&0\leq t<\frac{\pi}{2}\\ \cos t,&t\geq\frac{\pi}{2}\end{array}\right.$ 

解：(1) 根据δ函数和单位阶跃函数的性质，有

$$
\begin{array}{r l} & {\mathcal {L} [ f (t) ] = \int_ {0} ^ {+ \infty} \delta (t) \cos t \mathrm{e} ^ {- s t} \mathrm{d} t - \int_ {0} ^ {+ \infty} u (t) \sin t \mathrm{e} ^ {- s t} \mathrm{d} t} \\ & {\qquad = \left. \cos t \mathrm{e} ^ {- s t} \right| _ {t = 0} + \frac {\mathrm{j}}{2} \int_ {0} ^ {+ \infty} (\mathrm{e} ^ {\mathrm{j} t} - \mathrm{e} ^ {- \mathrm{j} t}) \mathrm{e} ^ {- s t} \mathrm{d} t} \\ & {\qquad = 1 - \frac {1}{s ^ {2} + 1} = \frac {s ^ {2}}{s ^ {2} + 1} \quad (\mathrm{Re} s > 0).} \end{array}
$$

(2) 由式(4.1)，若 $\operatorname{Re}(s) > 0$ ，有

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {\pi / 2} 3 \mathrm{e} ^ {- s t} \mathrm{d} t + \int_ {\pi / 2} ^ {+ \infty} \cos t \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \frac {3}{s} (1 - \mathrm{e} ^ {- \frac {1}{2} \pi s}) - \frac {1}{s ^ {2} + 1} \mathrm{e} ^ {- \frac {1}{2} \pi s}. \end{array}
$$

例 4.5 求下列函数的Laplace变换:

(1) $\sin at;$ (2) $\cos at;$ (3) $\sin at \sin bt.$ 

解：(1) 根据例4.4(1)，可知

$$
\begin{array}{r l} \mathcal {L} [ \sin a t ] & = \int_ {0} ^ {+ \infty} \sin a t e ^ {- s t} d t \\ & = \frac {1}{2 j} \int_ {0} ^ {+ \infty} (e ^ {j a t} - e ^ {- j a t}) e ^ {- s t} d t \\ & = \frac {a}{s ^ {2} + a ^ {2}} \quad (\mathrm{Re} (s) > 0). \end{array}
$$

(2) 类似于(1)，有

$$
\mathcal {L} [ \cos a t ] = \frac {s}{s ^ {2} + a ^ {2}} \quad (\operatorname{Re} (s) > 0) 。
$$

(3) 类似于(1)，若 $\operatorname{Re}(s) > 0$ ，有

$$
\begin{array}{r l} \mathcal {L} [ \sin a t \sin b t ] & = \int_ {0} ^ {+ \infty} \sin a t \sin b t e ^ {- s t} d t \\ & = - \frac {1}{4} \int_ {0} ^ {+ \infty} (e ^ {j a t} - e ^ {- j a t}) (e ^ {j b t} - e ^ {- j b t}) e ^ {- s t} d t \\ & = \frac {2 a b s}{[ s ^ {2} + (a + b) ^ {2} ] [ s ^ {2} + (a - b) ^ {2} ]}. \end{array}
$$

## 4.2 Laplace变换的性质

为讨论Laplace变换的性质，假设要求进行变换的函数的Laplace积分均收敛，即其增长指数上限小于 $c$ 。若无特别说明，则 $F(s) = \mathcal{L}[f(t)]$ 为已知条件。

定理4.2 Laplace变换具有线性性质，即若

$$
F (s) = \mathscr {L} [ f (t) ], G (s) = \mathscr {L} [ g (t) ], \alpha , \beta \in \mathbb {C},
$$

则

$$
\left\{ \begin{array}{l} \mathcal {L} [ \alpha f (t) + \beta g (t) ] = \alpha F (\omega) + \beta G (\omega) \\ \mathcal {L} ^ {- 1} [ \alpha F (s) + \beta G (s) ] = \alpha f (t) + \beta g (t) \end{array} \right. 。\tag{4.5}
$$

该定理的证明可由Laplace变换和逆变换的公式直接推出，此处略去证明。

例4.6 求函数

$$
F (s) = \frac {s}{(s ^ {2} + a ^ {2}) (s ^ {2} + b ^ {2})}
$$

的Laplace逆变换。

解：因为

$$
F (s) = \frac {1}{b ^ {2} - a ^ {2}} \left(\frac {s}{s ^ {2} + a ^ {2}} - \frac {s}{s ^ {2} + b ^ {2}}\right),
$$

根据例4.5，则

$$
\begin{array}{r l} \mathcal {F} ^ {- 1} [ F (s) ] & = \frac {1}{b ^ {2} - a ^ {2}} \left(\mathcal {F} ^ {- 1} \left[ \frac {s}{s ^ {2} + a ^ {2}} \right] - \mathcal {F} ^ {- 1} \left[ \frac {s}{s ^ {2} + b ^ {2}} \right]\right) \\ & = \frac {1}{b ^ {2} - a ^ {2}} (\cos a t - \cos b t), \end{array}
$$

其中， $\mathrm{Re}(s)>\max\{|\mathrm{Re}(\mathrm{j}a)|,|\mathrm{Re}(\mathrm{j}b)|\}$ 。

定理4.3 设函数 $f(t)$ 的 $n$ 阶导数存在，则

$$
\begin{array}{l} \mathcal {L} [ f ^ {(n)} (t) ] = s ^ {n} F (s) - s ^ {n - 1} f (0) - s ^ {n - 2} f ^ {\prime} (0) - \dots - f ^ {(n - 1)} (0) \\ \qquad = s ^ {n} F (s) - \sum_ {k = 0} ^ {n - 1} s ^ {n - 1 - k} f ^ {(k)} (0) \quad (\mathrm{Re} (s) > c). \end{array}\tag{4.6}
$$

特别地，若 $f(0)=f'(0)=\cdots=f^{(n-1)}(0)=0$ ，则

$$
\mathcal {L} [ f ^ {(n)} (t) ] = s ^ {n} F (s) 。\tag{4.7}
$$

同理，设像函数 $F(s)$ 的 $n$ 阶导数存在，则

$$
\mathscr {L} ^ {- 1} [ F ^ {(n)} (s) ] = (- t) ^ {n} f (t) \quad (\operatorname{Re} (s) > c),\tag{4.8}
$$

或写成

$$
F ^ {(n)} (s) = \mathscr {L} [ (- t) ^ {n} f (t) ] \quad (\operatorname{Re} (s) > c).\tag{4.9}
$$

此定理的证明只需反复分部积分即可，此处略去证明。

例 4.7 利用定理4.3求余弦函数 $\cos kt$ 的Laplace变换。

解：由于

$$
f (0) = 1, \quad f ^ {\prime} (0) = 0, \quad f ^ {\prime \prime} (t) = - k ^ {2} \cos k t,
$$

则根据式(4.6)，可得

$$
\begin{array}{c} \mathcal {L} [ - k ^ {2} \cos k t ] = s ^ {2} \mathcal {L} [ f (t) ] - s f (0) - f ^ {\prime} (0) \\ = s ^ {2} \mathcal {L} [ \cos k t ] - s, \end{array}
$$

等价变换则得

$$
\mathcal {L} [ \cos k t ] = \frac {s}{s ^ {2} + k ^ {2}} \quad (\operatorname{Re} (s) > 0) _ {\circ}
$$

此方法与例4.5(2)的结果一致。

例 4.8 求函数 $f(t)=t^{m}$ 的 Laplace 变换，其中 m 为正整数。

解：由于

$$
f (0) = f ^ {\prime} (0) = \dots = f ^ {(m - 1)} (0) = 0, f ^ {(m)} (t) = m!,
$$

则根据式(4.7)，可得

$$
\mathcal {L} [ f ^ {(m)} (t) ] = \mathcal {L} [ m! ] = s ^ {m} \mathcal {L} [ f (t) ],
$$

因此

$$
\mathcal {L} [ f (t) ] = \frac {1}{s ^ {m}} \mathcal {L} [ m! ] = \frac {m !}{s ^ {m}} \mathcal {L} [ 1 ].
$$

结合例4.1，则知

$$
\mathcal {L} [ t ^ {m} ] = \frac {m !}{s ^ {m + 1}} = \frac {\Gamma (m + 1)}{s ^ {m + 1}} \quad (\operatorname{Re} (s) > 0).
$$

例 4.9 求函数 $f(t) = t \cos kt$ 的 Laplace 变换。

解：根据式(4.9)和例4.7，有

$$
\begin{array}{r l} \mathcal {L} [ t \cos k t ] & = - \frac {\mathrm{d}}{\mathrm{d} s} \left[ \frac {s}{s ^ {2} + k ^ {2}} \right] \\ & = \frac {s ^ {2} - k ^ {2}}{(s ^ {2} + k ^ {2}) ^ {2}} \quad (\operatorname{Re} (s) > 0). \end{array}
$$

定理4.4 设集合 $\mathbb{R}_{t+}^{n}$ 表示 $n$ 维空间 $[0, t]^{n}$ ，则

$$
\mathcal {L} \left[ \int_ {\mathbb {R} _ {t +} ^ {n}} f (t) \mathrm{d} t _ {1} \mathrm{d} t _ {2} \dots \mathrm{d} t _ {n} \right] = \frac {1}{s ^ {n}} \mathcal {L} [ f (t) ] = \frac {1}{s ^ {n}} F (s) 。\tag{4.10}
$$

对于像函数，定义 $\mathbb{R}_s^n$ 表示 $n$ 维空间 $[s, +\infty)^n$ ，则

$$
\mathcal {L} ^ {- 1} \left[ \int_ {\mathbb {R} _ {s} ^ {n}} F (s) \mathrm{d} s _ {1} \mathrm{d} s _ {2} \dots \mathrm{d} s _ {n} \right] = \frac {1}{t ^ {n}} f (t) 。\tag{4.11}
$$

利用定理4.3，或反复利用分部积分法，可直接得证，此处略去证明。

例4.10 计算积分

$$
\int_ {0} ^ {+ \infty} \frac {\mathrm{e} ^ {- a t} - \mathrm{e} ^ {- b t}}{t} \mathrm{d} t _ {\circ}
$$

解：设 $f(t) = \mathrm{e}^{-at} - \mathrm{e}^{-bt}$ ，则根据式(4.11)和例4.2，有

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {f (t)}{t} \mathrm{d} t & = \int_ {0} ^ {+ \infty} \mathcal {L} [ f (t) ] \mathrm{d} s \\ & = \int_ {0} ^ {+ \infty} \left(\frac {1}{s + a} - \frac {1}{s + b}\right) \mathrm{d} s \\ & = \ln b - \ln a = \ln \frac {b}{a}. \end{array}
$$

定理 4.5 Laplace变换具有位移性质，即

$$
\mathcal {L} [ \mathrm{e} ^ {a t} f (t) ] = F (s - a) \quad (\operatorname{Re} (s - a) > c) 。\tag{4.12}
$$

证明：根据Laplace变换的定义，有

$$
\begin{array}{r l} \mathcal {L} [ \mathrm{e} ^ {a t} f (t) ] & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {a t} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- (s - a) t} \mathrm{d} t = F (s - a), \end{array}
$$

其中 $\mathrm{Re}(s-a)>c$ 。

根据例4.8和定理4.5，可知

$$
\begin{array}{c} \mathcal {L} [ \mathrm{e} ^ {a t} t ^ {m} ] = \frac {m !}{(s - a) ^ {m + 1}} = \frac {\Gamma (m + 1)}{(s - a) ^ {m + 1}}, \\ \mathcal {L} [ \mathrm{e} ^ {a t} \sin k t ] = \frac {k}{(s - a) ^ {2} + k ^ {2}}. \end{array}
$$

定理4.6 Laplace变换具有延迟性质。设 $t < 0$ 时 $f(t) = 0$ ，则对于任一非负实数 $\tau$ ，有

$$
\mathcal {L} [ f (t - \tau) ] = \mathrm{e} ^ {- s \tau} F (s) \quad \text {或} \quad \mathcal {L} ^ {- 1} [ \mathrm{e} ^ {- s \tau} F (s) ] = f (t - \tau) _ {\circ}\tag{4.13}
$$

证明：由于 $t < 0$ 时 $f(t) = 0$ ，则

$$
\begin{array}{r l} & {\mathcal {L} [ f (t - \tau) ] = \int_ {0} ^ {+ \infty} f (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t} \\ & {\qquad = \int_ {0} ^ {\tau} f (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t + \int_ {\tau} ^ {+ \infty} f (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t} \\ & {\qquad = \int_ {\tau} ^ {+ \infty} f (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t \quad (\text {令} t ^ {\prime} = t - \tau)} \\ & {\qquad = \int_ {0} ^ {+ \infty} f (t ^ {\prime}) \mathrm{e} ^ {- s (t ^ {\prime} + \tau)} \mathrm{d} t ^ {\prime} = \mathrm{e} ^ {- s \tau} F (s).} \end{array}
$$

其中 $\operatorname{Re}(s) > c$ 。第二式由两边求Laplace逆变换则可得。

例 4.11 求移位后的单位阶跃函数

$$
u (t - t _ {0}) = \left\{ \begin{array}{l l} 0, & t <   t _ {0} \\ 1, & t > t _ {0} \end{array} \right.
$$

的Laplace变换。

解：由于 $\mathcal{L}[u(t)] = \frac{1}{s}$ ，则根据式(4.13)，有

$$
\mathcal {L} [ u (t - t _ {0}) ] = \frac {1}{s} \mathrm{e} ^ {- s t _ {0}} 。
$$

定理4.7 Laplace变换具有相似性质，即

$$
\mathscr {L} [ f (a t) ] = \frac {1}{a} F \left(\frac {s}{a}\right) 。\tag{4.14}
$$

换元积分则易证，此处略去证明过程。

定理 4.8 若 $f'(t)$ 的 Laplace 变换存在，则初值定理为

$$
\lim _ {s \rightarrow + \infty} s F (s) = f (0) 。\tag{4.15}
$$

若 $f'(t)$ 的Laplace变换存在，且 $sF(s)$ 的所有奇点都在左半平面 $\mathrm{Re}(s)<0$ ，则终值定理为

$$
\lim _ {s \rightarrow 0} s F (s) = \lim _ {t \rightarrow + \infty} f (t) 。\tag{4.16}
$$

证明：根据定理4.3的微分性质，可知

$$
s F (s) = \int_ {0} ^ {+ \infty} f ^ {\prime} (t) \mathrm{e} ^ {- s t} \mathrm{d} t + f (0),\tag{4.17}
$$

两边关于 $s \to +\infty$ 取极限可得

$$
\begin{array}{r l} \lim _ {s \to \infty} s F (s) & = \lim _ {s \to + \infty} \left[ \int_ {0} ^ {+ \infty} f ^ {\prime} (t) \mathrm{e} ^ {- s t} \mathrm{d} t + f (0) \right] \\ & = \int_ {0} ^ {+ \infty} \lim _ {s \to + \infty} f ^ {\prime} (t) \mathrm{e} ^ {- s t} \mathrm{d} t + f (0) \\ & = f (0), \end{array}
$$

两边关于 $s \to 0$ 取极限可得

$$
\begin{array}{r l} \lim _ {s \to 0} s F (s) & = \int_ {0} ^ {+ \infty} \lim _ {s \to 0} f ^ {\prime} (t) \mathrm{e} ^ {- s t} \mathrm{d} t + f (0) \\ & = \int_ {0} ^ {+ \infty} f ^ {\prime} (t) \mathrm{d} t + f (0) \\ & = \lim _ {t \to + \infty} f (t). \end{array}
$$

如此，定理得证。

需要提醒读者的是，该证明中直接允许求极限和求积分可交换运算顺序，这是不严谨的。但对于工科学生，严格的证明不作要求。这是因为在实际问题中，关心的只是函数 $f(t)$ 在t=0附近或t比较大时的情况。对于零点和无穷远点，即便想关心，也无能为力。

终值定理在自动控制系统中被广泛应用，如飞机的自动着陆系统，它要求某指定变量的终值为0。当飞行时间t变大时，飞机接近着陆，因此在控制飞机的理想着陆路径时，系统更关心的是飞机距离地面的最终高度为0时的状态。

跟Fourier变换一样，Laplace变换也具有卷积定理。

定义4.2 设 $f_{1}(t)$ 与 $f_{2}(t)$ 在 $t < 0$ 时均为0，则积分

$$
\int_ {0} ^ {t} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau\tag{4.18}
$$

称为函数 $f_{1}(t)$ 与 $f_{2}(t)$ 的卷积，记为 $f_{1}(t)*f_{2}(t)$ 。

需要注意的是，Laplace变换的卷积积分区间仅为[0,t]而并非整个R，这是由 $f_{1}(t)$ 与 $f_{2}(t)$ 在t<0时均为0决定的。不难验证，Laplace变换的卷积也满足以下运算法则：

$$
\begin{array}{r l} & {f _ {1} (t) * f _ {2} (t) = f _ {2} (t) * f _ {1} (t) \quad (\text {交换律}),} \\ & {f _ {1} (t) * [ f _ {2} (t) + f _ {3} (t) ] = f _ {1} (t) * f _ {2} (t) + f _ {1} (t) * f _ {3} (t) \quad (\text {分配律}).} \end{array}
$$

例 4.12 求以下两个函数的卷积:

$$
f (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ t, & t \geq 0 \end{array} \right., \quad g (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ \sin t, & t \geq 0 \end{array} \right..
$$

解：根据定义式(4.18)，有

$$
\begin{array}{r l} f (t) * g (t) & = \int_ {0} ^ {t} \tau \sin (t - \tau) \mathrm{d} \tau \\ & = \tau \cos (t - \tau) \Big | _ {0} ^ {t} - \int_ {0} ^ {t} \cos (t - \tau) \mathrm{d} \tau \\ & = t - \sin t. \end{array}
$$

定理4.9 设 $F_{1}(s) = \mathcal{L}[f_{1}(t)], F_{2}(s) = \mathcal{L}[f_{2}(t)]$ ，则有

$$
\mathscr {L} [ f _ {1} (t) * f _ {2} (t) ] = \mathscr {L} [ f _ {1} (t) ] \cdot \mathscr {L} [ f _ {2} (t) ] = F _ {1} (s) \cdot F _ {2} (s),\tag{4.19}
$$

即卷积的Laplace变换等于Laplace变换的乘积。

证明：根据Laplace变换的定义，令 $r = t - \tau$ ，有

$$
\begin{array}{r l} F _ {1} (s) \cdot F _ {2} (s) & = \int_ {0} ^ {+ \infty} f _ {1} (\tau) \mathrm{e} ^ {- s \tau} \mathrm{d} \tau \cdot \int_ {0} ^ {+ \infty} f _ {2} (r) \mathrm{e} ^ {- s \tau} \mathrm{d} r \\ & = \int_ {0} ^ {+ \infty} f _ {1} (\tau) \mathrm{e} ^ {- s \tau} \left[ \int_ {0} ^ {+ \infty} f _ {2} (t - \tau) \mathrm{e} ^ {- s (t - \tau)} \mathrm{d} t \right] \mathrm{d} \tau \\ & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- s \tau} \left[ \int_ {0} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{e} ^ {- s (t - \tau)} \mathrm{d} \tau \right] \mathrm{d} t \\ & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- s \tau} [ f _ {1} (t) * f _ {2} (t) ] \mathrm{d} t. \end{array}
$$

最后一式成立，是由于当 $t \geq 0$ 时，积分收敛要求 $t - \tau \geq 0$ ，因此 $0 \leq \tau \leq t$ 。

式(4.19)可被推广到更一般的情形。若 $F_{k}(s)=\mathcal{L}[f_{k}(t)]\quad(k=1,2,\cdots,n)$ ，则

$$
\begin{array}{r l} \mathcal {L} [ f _ {1} (t) * f _ {2} (t) * \dots * f _ {n} (t) ] & = F _ {1} (s) F _ {2} (s) \dots F _ {n} (s) \\ & = \mathcal {L} [ f _ {1} (t) ] \mathcal {L} [ f _ {2} (t) ] \dots \mathcal {L} [ f _ {n} (t) ]. \end{array}\tag{4.20}
$$

利用定理4.9可将复杂的卷积运算变成简单的代数运算。如在半无限长棒热传导理论中，函数

$$
\varphi (x, t) = \frac {x}{2 \sqrt {\pi} t ^ {3 / 2}} \mathrm{e} ^ {- \frac {x ^ {2}}{4 t}},
$$

当 $x > 0$ 时，其Laplace变换为 $\mathrm{e}^{-x\sqrt{s}}$ 。因此，当 $x_{1} > 0, x_{2} > 0$ 时，由于

$$
\mathrm{e} ^ {- x _ {1} \sqrt {s}} \cdot \mathrm{e} ^ {- x _ {2} \sqrt {s}} = \mathrm{e} ^ {- (x _ {1} + x _ {2}) \sqrt {s}},
$$

则卷积 $\varphi(x_{1},t)*\varphi(x_{2},t)=\varphi(x_{1}+x_{2},t)$ 。

例 4.13 求以下函数的Laplace逆变换:

$$
F (s) = \frac {1}{s ^ {2} (s ^ {2} + 1)} 。
$$

解：因为 $\mathcal{L}[t] = \frac{1}{s^2}$ ， $\mathcal{L}[\sin t] = \frac{1}{s^2 + 1}$ ，则根据卷积定理和例4.12，可知

$$
\mathcal {L} ^ {- 1} [ F (s) ] = t * \sin t = t - \sin t.
$$

## 4.3 Laplace逆变换

由Laplace变换的定义可知，函数 $f(t)$ 的Laplace变换实际上就是 $f(t)u(t)e^{-\beta t}$ 的Fourier变换。这说明，当其满足Fourier积分的条件时，根据Fourier逆变换公式，

在 $f(t)$ 的连续点处，有

$$
\begin{array}{r l} & f (t) u (t) \mathrm{e} ^ {- \beta t} = \frac {1}{2 \pi} \int_ {\mathbb {R}} \left[ \int_ {\mathbb {R}} f (\tau) u (\tau) \mathrm{e} ^ {- \beta \tau} \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau \right] \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \\ & \qquad = \frac {1}{2 \pi} \int_ {\mathbb {R}} \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \left[ \int_ {\mathbb {R} ^ {+}} f (\tau) \mathrm{e} ^ {- (\beta + \mathrm{j} \omega) \tau} \mathrm{d} \tau \right] \\ & \qquad = \frac {1}{2 \pi} \int_ {\mathbb {R}} \mathcal {L} [ f (t) ] \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega , \end{array}
$$

两边同时乘以 $\mathrm{e}^{\beta t}$ ，则当 $t > 0$ 时，有

$$
f (t) = \frac {1}{2 \pi} \int_ {\mathbb {R}} \mathcal {L} [ f (t) ] \mathrm{e} ^ {(\beta + \mathrm{j} \omega) t} \mathrm{d} \omega ,
$$

令 $s = \beta +\mathrm{j}\omega$ ，则当 $t > 0$ 时，有

$$
f (t) = \frac {1}{2 \pi} \int_ {\mathbb {R}} F (s) \mathrm{e} ^ {s t} \mathrm{d} \omega = \frac {1}{2 \pi \mathrm{j}} \int_ {\beta - \mathrm{j} \infty} ^ {\beta + \mathrm{j} \infty} F (s) \mathrm{e} ^ {s t} \mathrm{d} s.\tag{4.21}
$$

定义 4.3 式(4.21)称为Laplace反演积分, 它建立了从 $F(s)$ 到 $f(t)$ 的Laplace逆变换, 与式(4.1)构成Laplace变换对, 即 $\mathcal{L}^{-1}[F(s)] = f(t)$ 。

式(4.21)是一个复变函数积分，其计算通常都比较困难。只有当 $F(s)$ 满足一定的条件时，才可借用留数来求解。下述定理提供了计算这种反演积分的一种方法。

定理 4.10 若 $s_{1}, s_{2}, \cdots, s_{n}$ 是 $F(s)$ 的所有孤立奇点，适当选取 $\beta$ ，使得这些奇点全部在 $\mathrm{Re}(s) < \beta$ 的左半平面。若满足 $\lim_{s \to +\infty} F(s) = 0$ ，则当 t > 0 时，有

$$
\begin{array}{l} f (t) = \frac {1}{2 \pi \mathrm{j}} \int_ {\beta - \mathrm{j} \infty} ^ {\beta + \mathrm{j} \infty} F (s) \mathrm{e} ^ {s t} \mathrm{d} s \\ = \sum_ {k = 1} ^ {n} \operatorname{Res} [ F (s) \mathrm{e} ^ {s t}, s _ {k} ] 。 \end{array}\tag{4.22}
$$

证明：如图4.1所示，只要 $\beta$ 适当大、半圆周 $C_r$ 的半径 $r$ 足够大，则 $C = L + C_r$ 的封闭曲线足以将 $F(s)$ 的所有孤立奇点都包含在内。根据复变函数的留数定理2.5，可知

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/daadbf4aa9488429bd0d2745bd796d0403fb4479023c270232e6076f389a2340.jpg)


$$
\oint_ {C} F (s) \mathrm{e} ^ {s t} \mathrm{d} s = 2 \pi \mathrm{j} \sum_ {k = 1} ^ {n} \operatorname{Res} [ F (s) \mathrm{e} ^ {s t}, s _ {k} ],
$$

图 4.1 Laplace逆变换的求解

即

$$
\frac {1}{2 \pi \mathrm{j}} \left[ \int_ {\beta - \mathrm{j} \infty} ^ {\beta + \mathrm{j} \infty} F (s) \mathrm{e} ^ {s t} \mathrm{d} s + \int_ {C _ {r}} F (s) \mathrm{e} ^ {s t} \mathrm{d} s \right] = \sum_ {k = 1} ^ {n} \mathrm{Res} [ F (s) \mathrm{e} ^ {s t}, s _ {k} ] 。
$$

根据留数理论的Jordan引理2.1，可知

$$
\lim _ {r \rightarrow + \infty} \int_ {C _ {r}} F (s) \mathrm{e} ^ {s t} \mathrm{d} s = 0.
$$

如此即得式(4.22)。

需要说明的是，Jordan引理2.1的证明是构造了上半平面，而定理4.10构造的是左半平面，两者并无实质性的差异，只要旋转坐标平面即可。

例 4.14 求以下函数的Laplace逆变换:

$$
(1) F _ {1} (s) = \frac {s}{s ^ {2} + 1}; \quad (2) F _ {2} (s) = \frac {1}{s (s - 1) ^ {2}}; \quad (3) F _ {3} (s) = \frac {1}{s ^ {2} (s + 1)} 。
$$

解：(1) $F_{1}(s)$ 有 $s=\pm j$ 两个简单极点，因此

$$
\begin{array}{r l} f _ {1} (t) & = \mathcal {L} ^ {- 1} [ F _ {1} (s) ] = \left. \frac {s}{2 s} \mathrm{e} ^ {s t} \right| _ {s = \mathrm{j}} + \left. \frac {s}{2 s} \mathrm{e} ^ {s t} \right| _ {s = - \mathrm{j}} \\ & = \frac {1}{2} (\mathrm{e} ^ {\mathrm{j} t} + \mathrm{e} ^ {- \mathrm{j} t}) = \cos t \quad (t > 0). \end{array}
$$

(2) $F_{2}(s)$ 有简单极点s=0和二阶极点s=1，因此

$$
\begin{array}{r l} & {f _ {2} (t) = \mathcal {L} ^ {- 1} [ F _ {2} (s) ]} \\ & {\qquad = \left. \frac {1}{3 s ^ {2} - 4 s + 1} \mathrm{e} ^ {s t} \right| _ {s = 0} + \lim _ {s \to 1} \frac {\mathrm{d}}{\mathrm{d} s} \left[ (s - 1) ^ {2} \frac {1}{s (s - 1) ^ {2}} \mathrm{e} ^ {s t} \right]} \\ & {\qquad = 1 + \lim _ {s \to 1} \left[ \frac {t}{s} \mathrm{e} ^ {s t} - \frac {1}{s ^ {2}} \mathrm{e} ^ {s t} \right]} \\ & {\qquad = 1 + \mathrm{e} ^ {t} (t - 1) \quad (t > 0).} \end{array}
$$

(3) 由于

$$
F _ {3} (s) = \frac {1}{s ^ {2} (s + 1)} = \frac {1}{s + 1} + \frac {1}{s ^ {2}} - \frac {1}{s},
$$

因此

$$
f _ {3} (t) = \mathscr {L} ^ {- 1} [ F _ {3} (s) ] = \mathrm{e} ^ {- t} + t - 1 。
$$

## 4.4 Laplace变换的应用

和Fourier变换一样，Laplace变换在许多工程技术和科学研究领域中有着广泛的应用。特别是在力学系统、电学系统、自动控制系统、可靠性系统、数字信号系统以及随机服务系统等科学中，都起着重要的作用。这些系统对应的数学模型大多数是常微分方程、偏微分方程、积分方程或微分积分方程。这些方程可以看成是在各种物理系统中对其过程数学建模后所得，也可以看成是纯粹的数学问题。以下各例即抛开其物理背景后所得。

例4.15 求以下微分方程的特解：

$$
\left\{ \begin{array}{l} y ^ {\prime \prime \prime} + 3 y ^ {\prime \prime} + 3 y ^ {\prime} + y = 1 \\ y (0) = y ^ {\prime} (0) = y ^ {\prime \prime} (0) = 0 \end{array} \right. 。
$$

解：设方程的解为 $y(t), t \geq 0$ ，且 $\mathcal{L}[y(t)] = Y(s)$ ，对方程两边取Laplace变换，根据Laplace变换的微分性质，则有

$$
s ^ {3} Y (s) + 3 s ^ {2} Y (s) + 3 s Y (s) + Y (s) = \frac {1}{s},
$$

等价变换后，推出

$$
Y (s) = \frac {1}{s (s + 1) ^ {3}} = \frac {1}{s} - \frac {1}{s + 1} - \frac {1}{(s + 1) ^ {2}} - \frac {1}{(s + 1) ^ {3}},
$$

两边同取Laplace逆变换，可得

$$
\begin{array}{r l} y (t) & = 1 - \mathrm{e} ^ {- t} - t \mathrm{e} ^ {- t} - \frac {1}{2} t ^ {2} \mathrm{e} ^ {- t} \\ & = 1 - \mathrm{e} ^ {- t} (1 + t + \frac {1}{2} t ^ {2}) _ {\circ} \end{array}
$$

例 4.16 求以下微分方程的特解:

$$
\left\{ \begin{array}{l} y ^ {\prime \prime} + 2 y ^ {\prime} - 3 y = \mathrm{e} ^ {- t} \\ y (0) = 0, \quad y ^ {\prime} (0) = 1 \end{array} \right. 。
$$

解：设方程的解为 $y(t), t \geq 0$ ，且 $\mathcal{L}[y(t)] = Y(s)$ ，对方程两边取Laplace变换，根据Laplace变换的微分性质，则有

$$
s ^ {2} Y (s) - 1 + 2 s Y (s) - 3 Y (s) = \frac {1}{s + 1},
$$

等价变换后，推出

$$
\begin{array}{r l} Y (s) & = \frac {s + 2}{(s + 1) (s - 1) (s + 3)} \\ & = - \frac {1 / 4}{s + 1} + \frac {3 / 8}{s - 1} - \frac {1 / 8}{s + 3}. \end{array}
$$

两边同取Laplace逆变换，可得

$$
\begin{array}{r l} y (t) & = - \frac {1}{4} \mathrm{e} ^ {- t} + \frac {3}{8} \mathrm{e} ^ {t} - \frac {1}{8} \mathrm{e} ^ {- 3 t} \\ & = \frac {1}{8} (3 \mathrm{e} ^ {t} - 2 \mathrm{e} ^ {- t} - \mathrm{e} ^ {- 3 t}) _ {\circ} \end{array}
$$

例4.17 求以下微分方程的特解：

$$
\left\{ \begin{array}{l} y ^ {\prime \prime} - 2 y ^ {\prime} + y = 0 \\ y (0) = 0, \quad y ^ {\prime} (t _ {0}) = a \end{array} \right. 。
$$

其中 $t_0, a$ 都为已知常数。

解：设方程的解为 $y(t), 0 \leq t \leq t_0$ ，且 $\mathcal{L}[y(t)] = Y(s)$ ，对方程两边取Laplace变换，根据Laplace变换的微分性质，则有

$$
[ s ^ {2} Y (s) - s y (0) - y ^ {\prime} (0) ] - [ 2 s Y (s) - y (0) ] + Y (s) = 0,
$$

等价变换后，推出

$$
Y (s) = \frac {y ^ {\prime} (0)}{(s - 1) ^ {2}},
$$

两边同取Laplace逆变换，可得

$$
y (t) = y ^ {\prime} (0) t \mathrm{e} ^ {t} 。
$$

令 $t=t_{0}$ ，代入上式，根据 $y'(t_{0})=a$ ，可得 $y'(0)=\frac{a}{t_{0}}\mathrm{e}^{-t_{0}}$ ，因此

$$
y (t) = \frac {a}{t _ {0}} t \mathrm{e} ^ {t - t _ {0}} 。
$$

上述例子都是常系数微分方程，对于变系数的微分方程或积分方程，Laplace变换也同样适用。

例 4.18 求以下微分方程的特解:

$$
\left\{ \begin{array}{l} t y ^ {\prime \prime} + (1 - 2 t) y ^ {\prime} - 2 y = 0 \\ y (0) = 1, \quad y ^ {\prime} (0) = 2 \end{array} \right. 。
$$

解：设方程的解为 $y(t), t \geq 0$ ，且 $\mathcal{L}[y(t)] = Y(s)$ ，对方程两边取Laplace变换，根据Laplace变换的微分性质，则有

$$
- \frac {\mathrm{d}}{\mathrm{d} s} [ s ^ {2} Y (s) - s y (0) - y ^ {\prime} (0) ] + s Y (s) - y (0) + 2 \frac {\mathrm{d}}{\mathrm{d} s} [ s Y (s) - y (0) ] - 2 Y (s) = 0,
$$

代入初始条件即得

$$
(2 - s) Y ^ {\prime} (s) = Y (s),
$$

利用分离变量法，可求得

$$
\ln Y (s) = - \ln (s - 2) + \ln c,
$$

即

$$
Y (s) = \frac {c}{s - 2} 。
$$

两边同取Laplace逆变换，可得

$$
y (t) = c \mathrm{e} ^ {2 t},
$$

根据初始条件 $y(0)=1$ ，可得c=1，因此 $y(t)=\mathrm{e}^{2t}$ 。

例4.19 求积分方程

$$
f (t) = x (t) + \int_ {0} ^ {t} f (t - \tau) y (\tau) \mathrm{d} \tau
$$

的解 $f(t)$ ，其中 $x(t)$ ， $y(t)$ 为定义在 $[0,+\infty)$ 上的已知实变函数。

解：设

$$
\mathscr {L} [ x (t) ] = X (s), \mathscr {L} [ y (t) ] = Y (s), \mathscr {L} [ f (t) ] = F (s),
$$

对方程两边取Laplace变换，根据Laplace变换的卷积定理，则有

$$
\begin{array}{c} F (s) = X (s) + \mathcal {L} [ f (t) * y (t) ] \\ = X (s) + F (s) \cdot Y (s), \end{array}
$$

因此

$$
F (s) = \frac {X (s)}{1 - Y (s)} 。
$$

令 $s = \beta +\mathrm{j}\omega$ ，两边同取Laplace逆变换，可得

$$
\begin{array}{l} f (t) = \frac {1}{2 \pi \mathrm{j}} \int_ {\beta - \mathrm{j} \infty} ^ {\beta + \mathrm{j} \infty} \frac {X (s)}{1 - Y (s)} \mathrm{e} ^ {s t} \mathrm{d} s \quad (t > 0) \\ = \sum_ {k = 1} ^ {n} \operatorname{Res} \left[ \frac {X (s)}{1 - Y (s)} \mathrm{e} ^ {s t}, s _ {k} \right], \end{array}
$$

给定 $x(t)$ ， $y(t)$ 的具体表达式，则可求出 $f(t)$ 的具体表达式。

例4.19是一个卷积型的积分方程，物理中通常称之为更新方程，这是因为许多重要物理量的更新均满足这一方程。

例 4.20 质量为 m 的物体挂在弹簧系数为 k 的弹簧下端，如图 4.2 所示，作用在物体上的外力为 $f(t)$ 。若物体自静止平衡位置 x = 0 处开始运动，求该物体的运动轨迹 $x(t)$ 。

解：根据Newton运动定律和Hooke定律，物体的运动方程满足

$$
m x ^ {\prime \prime} (t) = f (t) - k x (t) \quad (t \geq 0),
$$

变形后，加上初值条件可得

$$
\left\{ \begin{array}{l} m x ^ {\prime \prime} (t) + k x (t) = f (t) \\ x (0) = x ^ {\prime} (0) = 0 \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/42b2a8a60a39a919e23cfd238f72d31a0cae33873584a7b26cbf6ebcd91fd46d.jpg)


两边同取Laplace逆变换，设


图4.2 例4.20示意图


$$
\mathscr {L} [ x (t) ] = X (s), \mathscr {L} [ f (t) ] = F (s),
$$

可得

$$
F (s) = m s ^ {2} X (s) + k X (s),
$$

再令 $\omega_0^2 = \frac{k}{m}$ ，则

$$
X (s) = \frac {1}{m} \cdot \frac {1}{s ^ {2} + \omega_ {0} ^ {2}} \cdot F (s) 。
$$

应用Laplace变换的卷积定理，有

$$
\begin{array}{l} x (t) = \frac {1}{m} \cdot \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + \omega_ {0} ^ {2}} \right] * f (t) = \frac {1}{m} \cdot \frac {\sin \omega_ {0} t}{\omega_ {0}} * f (t) \\ = \frac {1}{m} \int_ {0} ^ {t} f (\tau) \sin \omega_ {0} (t - \tau) \mathrm{d} \tau 。 \end{array}
$$

接着套用例4.19的结论，则可求出 $x(t)$ 。

例4.20中如取 $f(t)=A\delta(t)$ ，即冲击强度为A的单位脉冲函数，因为

$$
\mathcal {L} [ f (t) ] = \mathcal {L} [ A \delta (t) ] = A,
$$

因此，

$$
X (s) = \frac {A}{m} \cdot \frac {1}{s ^ {2} + \omega_ {0} ^ {2}},
$$

不难求出，

$$
x (t) = \frac {A}{m \omega_ {0}} \sin \omega_ {0} t = \frac {A}{\sqrt {m k}} \sin \sqrt {\frac {k}{m}} t 。
$$

可见，在脉冲作用力下，物体作正弦振动，其振幅为 $\frac{A}{\sqrt{mk}}$ ，角频率为 $\sqrt{\frac{k}{m}}$ 。由于角频率只与物体的质量和弹簧的弹性系数有关，因此又被称为固有频率或自然频率。

需要注意的是，例4.20中的微分方程是在 $t \geq 0$ 时建立起来的。若改为t > 0，此时外力消失，则方程及其初始条件都将有所变化，即

$$
\left\{ \begin{array}{l} m x ^ {\prime \prime} (t) + k x (t) = 0 \\ x (0) = 0, \quad x ^ {\prime} (0) = v _ {0} \end{array} \right.,
$$

其中 $v_{0}$ 表示初始速度，若冲击力如上，则 $v_{0}=\frac{A}{m}$ 。这时方程的解和前述问题完全一样，感兴趣的读者可自行计算。

例 4.21 在RL电路中当t=0时，开关K闭合，输入信号 $e(t)=E_{0}\sin\omega t$ ，如图4.3所示。若初始电感为零，求开关闭合后的电流函数 $i(t)$ 。

解：根据Kirchhoff定律，电路中的电流满足

$$
\left\{ \begin{array}{l} L \frac {\mathrm{d} i (t)}{\mathrm{d} t} + R \cdot i (t) = E _ {0} \sin \omega t \\ i (0) = 0 \end{array} \right. 。
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/2b96486dc0278707355f340611cd16a60e273cf9bec3a96f645fe3071f4d4339.jpg)


设 $\mathcal{L}[i(t)] = I(s)$ ，两边同取Laplace逆变换，则得

图4.3 例4.21示意图

$$
L s I (s) + R I (s) = E _ {0} \cdot \frac {\omega}{s ^ {2} + \omega^ {2}},
$$

因此，

$$
\begin{array}{r l} I (s) & = \frac {\omega E _ {0}}{(L s + R) (s ^ {2} + \omega^ {2})} \\ & = \frac {E _ {0}}{L} \cdot \frac {1}{s + \frac {R}{L}} \cdot \frac {\omega}{s ^ {2} + \omega^ {2}}. \end{array}
$$

两边同取Laplace逆变换，可得

$$
\begin{array}{r l} & i (t) = \frac {\omega E _ {0}}{L} (\mathrm{e} ^ {- \frac {R}{L} t} * \sin \omega t) = \frac {\omega E _ {0}}{L} \int_ {0} ^ {t} \sin \omega \tau \cdot \mathrm{e} ^ {- \frac {R}{L} (t - \tau)} \mathrm{d} \tau \\ & \qquad = \frac {E _ {0}}{R ^ {2} + L ^ {2} \omega^ {2}} (R \sin \omega t - \omega L \cos \omega t) + \frac {E _ {0} \omega L}{R ^ {2} + L ^ {2} \omega^ {2}} \mathrm{e} ^ {- \frac {R}{L} t}. \end{array}
$$

该结果第一项表示一个幅度不变的稳定振荡，第二项表示振幅随时间衰减。

例 4.22 在 RC 串联电路中输入电信号 $e(t) = E_{0} \sin(\omega t + \omega_{0})$ ，如图 4.4 所示。开关闭合后，电阻 R 上的电压为 $u_{r}(t)$ ，求电流函数 i(t) 和电容器两端的电压 $u_{c}(t)$ 。

解：根据Kirchhoff定律，电路中满足

$$
\left\{ \begin{array}{l} u _ {r} (t) + u _ {c} (t) = E _ {0} \sin (\omega t + \omega_ {0}) \\ u _ {r} (t) = R \cdot i (t), i (t) = C \frac {\mathrm{d} u _ {c} (t)}{\mathrm{d} t} \\ u _ {c} (0) = 0 \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/572da69b30f4eef2ec96e84cfad29bba5d9f3867f2fa2c905e1749827ad65b8a.jpg)


合而为一，即得


图4.4 例4.22示意图


$$
R C \frac {\mathrm{d} u _ {c}}{\mathrm{d} t} + u _ {c} = E _ {0} \sin (\omega t + \omega_ {0}),
$$

此为一阶线性非齐次微分方程。

设 $\mathcal{L}[u_c(t)] = U_c(s)$ ，两边同取Laplace逆变换，根据初值条件，可得

$$
\begin{array}{r l} R C s U _ {c} (s) + U _ {c} (s) & = \mathcal {L} [ E _ {0} \sin (\omega t + \omega_ {0}) ] \\ & = E _ {0} \cdot \mathcal {L} [ \sin \omega t \cos \omega_ {0} + \cos \omega t \sin \omega_ {0} ] \\ & = \frac {E _ {0} \omega \cos \omega_ {0}}{s ^ {2} + \omega^ {2}} + \frac {E _ {0} s \sin \omega_ {0}}{s ^ {2} + \omega^ {2}} \\ & = \frac {E _ {0}}{s ^ {2} + \omega^ {2}} (\omega \cos \omega_ {0} + s \sin \omega_ {0}). \end{array}
$$

因此，可得

$$
U _ {c} (s) = \frac {E _ {0} (\omega \cos \omega_ {0} + s \sin \omega_ {0})}{R C (s + \frac {1}{R C}) (s - j \omega) (s + j \omega)}.
$$

其有限孤立奇点有三个，即 $s_1 = -\frac{1}{RC}$ ， $s_2 = \mathrm{j}\omega$ ， $s_3 = -\mathrm{j}\omega$ ，且都是简单极点。根据定理4.10的式(4.22)，对 $U_{c}(s)$ 求Laplace逆变换，可得

$$
\begin{array}{r} u _ {c} (t) = \frac {E _ {0}}{R C} \left[ \frac {\omega \cos \omega_ {0} - \frac {1}{R C} \sin \omega_ {0}}{(- \frac {1}{R C} - \mathrm{j} \omega) (- \frac {1}{R C} + \mathrm{j} \omega)} \mathrm{e} ^ {- \frac {t}{R C}} + \frac {\omega \cos \omega_ {0} + \mathrm{j} \omega \sin \omega_ {0}}{2 \mathrm{j} \omega (\frac {1}{R C} + \mathrm{j} \omega)} \mathrm{e} ^ {\mathrm{j} \omega t} + \frac {\omega \cos \omega_ {0} + \mathrm{j} \omega \sin \omega_ {0}}{- 2 \mathrm{j} \omega (\frac {1}{R C} - \mathrm{j} \omega)} \mathrm{e} ^ {- \mathrm{j} \omega t} \right]. \end{array}
$$

由于在RC串联电路中，其阻抗为 $Z=R-\mathrm{j}\frac{1}{\omega C}$ ，且

$$
| Z | = \sqrt {R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}}}, I _ {0} = \frac {E _ {0}}{| Z |},
$$

根据Euler公式，化简 $u_{c}(t)$ ，可得

$$
u _ {c} (t) = \frac {I _ {0}}{\omega C} \left[ - \cos (\omega t + \omega_ {0} - \varphi) + \cos (\omega_ {0} - \varphi) \mathrm{e} ^ {- \frac {t}{R C}} \right],
$$

其中 $\varphi = \arg Z$ 。由此也可得

$$
i (t) = C \frac {\mathrm{d} u _ {c}}{\mathrm{d} t} = I _ {0} \sin (\omega t + \omega_ {0} - \varphi) - \frac {I _ {0}}{R \omega C} \cos (\omega_ {0} - \varphi) \mathrm{e} ^ {- \frac {t}{R C}} 。
$$

例4.22中 $u_{c}(t)$ 和 $i(t)$ 的结果表明，它们都由两部分构成，第一部分对应着线性非齐次微分方程的特解，是振幅不变的稳定振荡，因此被称为稳态分量；第二部分对应着线性非齐次微分方程的通解，因其振幅衰减，被称为暂态分量。

Laplace变换除了可以求解常微分方程外，对于常微分方程组也适用。

例4.23 求解以下常微分方程组的特解：

$$
\left\{ \begin{array}{l} x ^ {\prime} (t) + y (t) + z ^ {\prime} (t) = 1 \\ x (t) + y ^ {\prime} (t) + z (t) = 0 \\ y (t) + 4 z ^ {\prime} (t) = 0 \end{array} \right.,
$$

且初值为 $x(0) = y(0) = z(0) = 0$ 。

解：设

$$
\mathscr {L} [ x (t) ] = X (s), \mathscr {L} [ y (t) ] = Y (s), \mathscr {L} [ z (t) ] = Z (s),
$$

对方程组两边取Laplace变换，代入初值条件后可得

$$
\left\{ \begin{array}{l} s X (s) + Y (s) + s Z (s) = \frac {1}{s} \\ X (s) + s Y (s) + Z (s) = 0 \\ Y (s) + 4 s Z (s) = 0 \end{array} \right. \circ
$$

解此三元一次方程组，可得

$$
X (s) = \frac {4 s ^ {2} - 1}{4 s ^ {2} (s ^ {2} - 1)}, \quad Y (s) = - \frac {1}{s (s ^ {2} - 1)}, \quad Z (s) = \frac {1}{4 s ^ {2} (s ^ {2} - 1)}.
$$

分别取Laplace逆变换，可得

$$
\begin{array}{r l} & {x (t) = \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \frac {4 s ^ {2} - 1}{s ^ {2} (s ^ {2} - 1)} \right] = \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \frac {3}{s ^ {2} - 1} + \frac {1}{s ^ {2}} \right]} \\ & {\qquad = \frac {1}{4} (3 \mathrm{sh} t + t),} \\ & {y (t) = \mathcal {L} ^ {- 1} \left[ - \frac {1}{s (s ^ {2} - 1)} \right] = \mathcal {L} ^ {- 1} \left[ \frac {1}{s} - \frac {s}{s ^ {2} - 1} \right]} \\ & {\qquad = 1 - \mathrm{ch} t,} \\ & {z (t) = \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} (s ^ {2} - 1)} \right] = \frac {1}{4} \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} - 1} - \frac {1}{s ^ {2}} \right]} \\ & {\qquad = \frac {1}{4} (\mathrm{sh} t - t).} \end{array}
$$

Laplace变换在求解偏微分方程时也有用武之地。求解时先将定解问题中的未知函数看做某一个自变量的函数，对方程及定解条件关于该自变量作Laplace变换，把偏微分方程和定解条件化为像函数的常微分方程的定解问题。剩下的计算过程就和上述常微分方程的求解过程完全一样了。

例 4.24 对于半有界弦振动方程，利用Laplace变换求定解问题：

$$
\left\{\begin{array}{l}\frac {\partial^ {2} u}{\partial t ^ {2}} = a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}} (x > 0, t > 0)\\u | _ {t = 0} = 0, \quad \left. \frac {\partial u}{\partial t} \right| _ {t = 0} = 0\\u | _ {x = 0} = \varphi (t), \quad \lim _ {x \rightarrow + \infty} u (x, t) = 0\end{array}\right. 。
$$

解：设 $\mathcal{L}[u(x,t)] = U(x,s)$ ， $\mathcal{L}[\varphi(t)] = \Phi(s)$ ，根据初始条件，对定解问题两边同取Laplace变换，可得

$$
\begin{array}{r l} & {\mathcal {L} \left[ \frac {\partial^ {2} u}{\partial t ^ {2}} \right] = s ^ {2} U (x, s) - s u (x, 0) - \frac {\partial u}{\partial t} \Big | _ {t = 0}} \\ & {\qquad = s ^ {2} U (x, s),} \\ & {\mathcal {L} \left[ \frac {\partial^ {2} u}{\partial x ^ {2}} \right] = \int_ {0} ^ {+ \infty} \frac {\partial^ {2} u}{\partial x ^ {2}} \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {\partial^ {2}}{\partial x ^ {2}} \int_ {0} ^ {+ \infty} u (x, t) \mathrm{e} ^ {- s t} \mathrm{d} t} \\ & {\qquad = \frac {\mathrm{d} ^ {2}}{\mathrm{d} x ^ {2}} U (x, s),} \\ & {\mathcal {L} [ u (0, t) ] = U (0, s) = \Phi (s).} \end{array}
$$

由于

$$
\begin{array}{l} \lim _ {x \to + \infty} | U (x, s) | = \lim _ {x \to + \infty} \left| \int_ {0} ^ {+ \infty} u (x, t) \mathrm{e} ^ {- s t} \mathrm{d} t \right| \\ \leq \varepsilon \int_ {0} ^ {+ \infty} | \mathrm{e} ^ {- s t} | \mathrm{d} t \\ = \frac {\varepsilon}{\operatorname{Re} (s)} \to 0, \end{array}
$$

因此，求解原方程等价于求解含参数 $s$ 的二阶常系数齐次线性常微分方程的边值问题

$$
\left\{\begin{array}{l}\frac {\mathrm{d} ^ {2}}{\mathrm{d} x ^ {2}} U (x, s) - \frac {s ^ {2}}{a ^ {2}} = 0\\U (0, s) = \Phi (s)\\\lim _ {x \rightarrow + \infty} U (x, s) = 0\end{array}\right. 。
$$

根据前述方法，可求得其通解为

$$
U (x, s) = c _ {1} \mathrm{e} ^ {- \frac {s}{a} x} + c _ {2} \mathrm{e} ^ {\frac {s}{a} x} 。
$$

根据边界条件可知， $c_{1} = \Phi (s), c_{2} = 0$ ，因此

$$
U (x, s) = \Phi (s) \mathrm{e} ^ {- \frac {s}{a} x} 。
$$

取Laplace逆变换，并利用延迟性质（定理4.6，即式(4.13)），可得

$$
u (x, t) = \mathcal {L} ^ {- 1} [ \Phi (s) \mathrm{e} ^ {- \frac {s}{a} x} ] = \left\{ \begin{array}{l l} \varphi \left(t - \frac {x}{a}\right), & t > \frac {x}{a} \\ 0, & t <   \frac {x}{a} \end{array} \right..
$$

例 4.25 利用Laplace变换求定解问题:

$$
\left\{ \begin{array}{l l} \frac {\partial^ {2} u}{\partial x \partial y} = 1 & (x > 0, y > 0) \\ u | _ {t = 0} = 0, & \left. \frac {\partial u}{\partial t} \right| _ {t = 0} = 0 \\ u | _ {x = 0} = y + 1, & u | _ {y = 0} = 1 \end{array} \right.
$$

解：根据题意，设 $u = u(x,y)$ ， $x > 0$ ， $y > 0$ ，设 $\mathcal{L}[u(x,y)] = U(s,y)$ 。根据边界条件 $u|_{x=0} = u(0,y) = y + 1$ ，因此 $\left.\frac{\partial u}{\partial y}\right|_{x=0} = 1$ ，则对原问题两边关于变量 $x$ 求 Laplace 变换，可得

$$
\begin{array}{r l} & {\mathcal {L} \left[ \frac {\partial^ {2} u}{\partial x \partial y} \right] = \mathcal {L} \left[ \frac {\partial u}{\partial x} \left(\frac {\partial u}{\partial y}\right) \right] = s \mathcal {L} \left[ \frac {\partial u}{\partial y} \right] - \left. \frac {\partial u}{\partial y} \right| _ {x = 0}} \\ & {\qquad = s \cdot \frac {\mathrm{d}}{\mathrm{d} y} U (s, y) - 1,} \end{array}
$$

这就将原定解问题转化为含参数 $s$ 的一阶常系数齐次线性常微分方程的初值问题

$$
\left\{ \begin{array}{l} \frac {\mathrm{d}}{\mathrm{d} y} U (s, y) = \frac {1}{s} + \frac {1}{s ^ {2}} \\ U (s, y) | _ {y = 0} = \frac {1}{s} \end{array} \right.
$$

根据前述方法，可求得其通解为

$$
U (s, y) = \frac {1}{s} + \frac {y}{s} + \frac {y}{s ^ {2}} 。
$$

取其Laplace逆变换，即得

$$
u (x, y) = x y + y + 1 。
$$

## 4.5 小结与习题

本章在Fourier变换的基础上，进一步推广积分变换，使得一些Fourier积分不存在的函数也可进行积分变换，这就是Laplace变换。

Laplace变换由于只考虑t>0时的积分，因此即便像函数相同，原函数也会不一样。为了在做Laplace逆变换时结果唯一，必须假设被变换的信号或函数 $f(t)$ 在t<0时取值为零。Laplace变换由于只考虑 $t\geq0$ 时的积分，切合实际情况，所以它比Fourier变换更受工程技术人员的欢迎，也能处理更多的微分、积分方程。

1. 求下列函数的Laplace变换：
(1) $f(t)=t^{2}+3t;$ (2) $f(t)=1-\mathrm{e}^{t};$ (3) $f(t)=5\sin(2t)-3\cos(2t);$ (4) $f(t)=te^{-3t}\sin(2t);$ (5) $f(t)=t^{n}e^{at}, n\in\mathbb{N};$ (6) $f(t)=t\cos(at)$ 。

2. 利用Laplace变换计算下列积分：
(1) $\int_{\mathbb{R}^{+}}\frac{\mathrm{e}^{-t}-\mathrm{e}^{-2t}}{t}\mathrm{d}t;$ (2) $\int_{\mathbb{R}^{+}}\frac{\mathrm{e}^{-t}\sin^{2}t}{t}\mathrm{d}t;$ (3) $\int_{\mathbb{R}^{+}}\frac{\sin^{2}t}{t^{2}}\mathrm{d}t.$ 

3. 求下列函数的Laplace逆变换：
(1) $F(s)=\frac{1}{s^{2}+a^{2}}$ ; (2) $F(s)=\frac{s}{(s-a)(s-b)}$ ;
(3) $F(s)=\frac{1}{s^{2}-a^{2}}$ ; (4) $F(s)=\frac{1}{s^{2}(s^{2}-1)}$ ;
(5) $F(s)=\frac{s}{s+2}$ ; (6) $F(s)=\ln\frac{s^{2}-1}{s^{2}}$ 。

4. 设 $f(t) = \mathrm{e}^{-\beta t} u(t) \cos(s_0 t), \beta > 0$ ，求 $\mathcal{L}[f(t)]$ 。

5. 设函数 $f(t) = u(t)\mathrm{e}^{-at}$ , $g(t) = u(t)\sin t$ ，利用Laplace变换的卷积定理，求卷积 $f(t)*g(t)$ 。

6. 求下列卷积：
(1) $1 \times 1$ ; (2) $t \times t$ ; (3) $\sin t \times \cos t$ ; (4) $t \times e^{t}$ ; (5) $\delta(t - 2) \times f(t)$ 。

7. 求下列常系数或变系数微分方程的解：
(1) $\left\{\begin{aligned}y''-2y'+2y=2e^{t}\cos t\\ y(0)=0, y'(0)=1\end{aligned}\right.$ ; (2) $\left\{\begin{aligned}y''-2y'+y=0\\ y(0)=0, y(1)=2\end{aligned}\right.$ ;
(3) $\left\{\begin{aligned}ty''+2y'+ty=0\\ y(0)=1, y'(0)=1\end{aligned}\right.$ ; (4) $\left\{\begin{aligned}ty''+2(t-1)y'-y=0\\ y(0)=5, y'(+\infty)=0\end{aligned}\right.$ 

(3) 

(3) 

8. 求下列方程组的解：

(1) 

$$
\left\{ \begin{array}{l} x ^ {\prime} + x - y = \mathrm{e} ^ {t} \\ y ^ {\prime} + 3 x - 2 y = 2 \mathrm{e} ^ {t} \\ x (0) = y (0) = 1 \end{array} \right.\tag{2}
$$

$$
\left\{ \begin{array}{l} y ^ {\prime \prime} + 2 y + \int_ {0} ^ {t} z (\tau) \mathrm{d} \tau = t \\ y ^ {\prime \prime} + 2 y ^ {\prime} + z = \sin 2 t \\ y (0) = 1, y ^ {\prime} (0) = - 1 \end{array} \right.
$$

$$
\left\{ \begin{array}{l} t y + z + t z ^ {\prime} = (t - 1) \mathrm{e} ^ {- t} \\ y ^ {\prime} - z = \mathrm{e} ^ {- t} \\ y (0) = 1, z (0) = - 1 \end{array} \right.\tag{4}
$$

$$
\left\{ \begin{array}{l} x ^ {\prime \prime} + 2 x ^ {\prime} + \int_ {0} ^ {t} y (\tau) \mathrm{d} \tau = 0 \\ 4 x ^ {\prime \prime} - x ^ {\prime} + y = \mathrm{e} ^ {- t} \\ x (0) = 1, x ^ {\prime} (0) = - 1 \end{array} \right.
$$

9. 求下列积分方程的解：

(1) $y(t) = at + \int_0^t\sin (t - \tau)y(\tau)\mathrm{d}\tau ;$ 

(2) $y(t) = \mathrm{e}^{-t} - \int_0^t y(\tau)\mathrm{d}\tau ;$ 

(3) $\int_0^t y(\tau)y(t - \tau)\mathrm{d}\tau = t^2\mathrm{e}^{-t}$ 

10. 在RLC电路中串接直流电源E，如图4.5所示。求回路中的电流 $i(t)$ 。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/190b5d1d75ec26fe986128ffd6b4c828d7c16a24d9b6a06df8ab0ca04a454ed1.jpg)



图4.5 习题10示意图


11. 求解下列偏微分方程的定解问题：

(1) 

$$
\left\{ \begin{array}{l} \frac {\partial^ {2} u}{\partial t ^ {2}} = a ^ {2} \frac {\partial^ {2} u}{\partial x ^ {2}} + 2 (x > 0, t > 0) \\ u | _ {t = 0} = 0, \quad \left. \frac {\partial u}{\partial t} \right| _ {t = 0} = 0, \quad u | _ {x = 0} = 0 \end{array} \right.\tag{2}
$$

$$
\left\{\begin{array}{l}\frac {\partial u}{\partial t} = \frac {\partial^ {2} u}{\partial x ^ {2}} + a ^ {2} u + f (x) \quad (x > 0, t > 0)\\u | _ {x = 0} = \left. \frac {\partial u}{\partial x} \right| _ {x = 0} = 0, \quad \lim _ {t \rightarrow + \infty} u <   + \infty\end{array}\right.
$$

$$
\left\{ \begin{array}{l l} \frac {\partial^ {2} u}{\partial x \partial y} = x ^ {2} y & (0 <   x, y <   + \infty) \\ u | _ {y = 0} = x ^ {2}, & u | _ {x = 0} = 3 y \end{array} \right.
$$

## 第五章 离散Fourier变换与z变换

Fourier变换对于信号的分析处理发挥了重要作用，而随着计算机技术的迅速发展，由于计算机无法处理连续的周期的信号，因此需要一种在时域和频域都离散、非周期的变换对，这就是离散Fourier变换，简称DFT(Discrete Fourier Transformation)。离散Fourier变换是一种有限长序列的Fourier变换，其在频率域也以序列表示，不再是连续函数，它实际上相当于该信号的Fourier变换的有限点离散采样。DFT解决了频域离散化的问题，在信号处理的理论上有重要意义。处理离散时间函数的DFT及有限DFT，特别是20世纪60年代出现的针对DFT的快速算法（FFT），使得Fourier变换在数字领域也发挥着巨大的作用。

另一种离散变换是基于Laplace变换的z变换。本章将详述这两种变换。

## 5.1 离散Fourier变换及其性质

现实中，信号函数 $f(t)$ 的时间取值一般都是有限区域，即时域是有限的，此时其Fourier变换

$$
F (\omega) = \int_ {t _ {1}} ^ {t _ {2}} f (t) \mathrm{d} t
$$

称为有限Fourier变换。而根据实际信息的传输方式可知， $f(t)$ 完全有可能仅在一些离散时间点上取值，这有时是人为有意识的选择。由于人类的思维在思考信息的时候多是离散的，因此离散的变换或编码就显得极其重要。

设 $x(n)$ ， $n=0,1,\cdots,N-1$ ，为一列离散非周期信号，将其以N为周期进行无限延拓，定义成整个整数集Z上的函数，即设

$$
x (n) = x (n \pm N) = x (n \pm 2 N) = \dots ,
$$

根据Fourier级数的指数形式，即式(3.2)，可得级数

$$
\sum_ {n = - \infty} ^ {+ \infty} x (n) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} n},
$$

称为离散Fourier级数。取其中一周期段，则为离散Fourier变换。

定义 5.1 设 $x(n), n=0,1,\cdots,N-1$ ，为一列离散非周期时域信号，定义

$$
X (k) = \sum_ {n = 0} ^ {N - 1} x (n) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} n}\tag{5.1}
$$

为 $x(n)$ 的离散Fourier变换，记为

$$
X (k) = \mathrm{DFT} [ x (n) ],\tag{5.2}
$$

称其为频域函数。

离散Fourier变换与离散Fourier级数没有本质的区别，它实际上是离散Fourier级数的主值，也隐含有周期性。学过后面的 $z$ 变换后读者还能理解到，DFT的物理意义即序列 $x(k)$ 的 $z$ 变换在单位圆周上的等角距取样。

在一般情况下，频域函数 $X(n)$ 是一个复量，可分为实部和虚部。 $X(k)$ 也可以 $N$ 为周期进行无限延拓，将其定义成整个整数集 $\mathbb{Z}$ 上的函数，即

$$
X (k) = X (k \pm N) = X (k \pm 2 N) = \dots 。
$$

根据Euler公式，有

$$
\mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} (n - n ^ {\prime})} = \cos \left(\frac {2 \pi k}{N} (n - n ^ {\prime})\right) - \mathrm{j} \sin \left(\frac {2 \pi k}{N} (n - n ^ {\prime})\right),
$$

则根据对称性和共轭性，有

$$
\sum_ {n = 0} ^ {N - 1} \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} (n - n ^ {\prime})} = \left\{ \begin{array}{l l} N, & n = n ^ {\prime} \\ 0, & n \neq n ^ {\prime} \end{array} \right..
$$

由此可得离散Fourier逆变换。

定义 5.2 设 $X(k)$ , $k = 0, 1, \cdots, N - 1$ ，为一列离散非周期频域函数，定义

$$
x (n) = \frac {1}{N} \sum_ {k = 0} ^ {N - 1} X (k) \mathrm{e} ^ {\mathrm{j} \frac {2 \pi n}{N} k} = \mathrm{IDFT} [ X (k) ]\tag{5.3}
$$

为其离散Fourier逆变换，简写为IDFT。

将式(5.1)和式(5.3)合并，则构成离散的Fourier变换对

$$
\begin{array}{l} X (k) = \sum_ {n = 0} ^ {N - 1} x (n) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} n}, \\ x (n) = \frac {1}{N} \sum_ {k = 0} ^ {N - 1} X (k) \mathrm{e} ^ {\mathrm{j} \frac {2 \pi n}{N} k}. \end{array}
$$

若假设

$$
W _ {N} = \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi}{N}},\tag{5.4}
$$

则离散Fourier变换对又可简写为

$$
X (k) = \sum_ {n = 0} ^ {N - 1} x (n) W _ {N} ^ {k n}, \quad x (n) = \frac {1}{N} \sum_ {k = 0} ^ {N - 1} X (k) W _ {N} ^ {- n k}.\tag{5.5}
$$

为凸显DFT的独特性，先来回顾Fourier变换的分类，如表5.1所示。其中，前三种都不适宜在计算机上运行，因为计算机只能处理离散的时间和频率数据。因此，从数字计算的角度而言，DFT才是Fourier变换中最重要的。


表 5.1 Fourier变换的四种可能形式


<table><tr><td></td><td>变换对</td><td>名称</td></tr><tr><td>连续时间连续频率</td><td><eq>F(\omega) = \int_{\mathbb{R}} f(t)e^{-j\omega t} dt</eq><eq>f(t) = \frac{1}{2\pi} \int_{\mathbb{R}} F(\omega)e^{j\omega t} d\omega</eq></td><td>Fourier变换</td></tr><tr><td>连续时间离散频率</td><td><eq>F(n\omega_0) = \frac{1}{T} \int_{-T/2}^{T/2} f_T(t)e^{-jn\omega_0t} dt</eq><eq>f_T(t) = \sum_{k=-\infty}^{+\infty} F(n\omega_0)e^{jk\omega_0t}</eq></td><td>Fourier级数</td></tr><tr><td>离散时间连续频率</td><td><eq>F(\omega) = \sum_{k=-\infty}^{+\infty} f(nT)e^{-jn\omega T}</eq><eq>f(t) = \frac{T}{2\pi} \int_{-\pi/T}^{\pi/T} F(\omega)e^{-jn\omega T} d\omega</eq></td><td>序列Fourier变换</td></tr><tr><td>离散时间离散频率</td><td><eq>X(k) = \frac{1}{N} \sum_{n=0}^{N-1} x(n)e^{-j\frac{2\pi k}{N} n}</eq><eq>x(n) = \sum_{k=0}^{N-1} X(k)e^{j\frac{2\pi n}{N} k}</eq></td><td>离散Fourier变换</td></tr></table>

例 5.1 求下列二值信号序列 $x(n)$ 分别对应的DFT $[x(n)]$ :

$$
\{1, 0 \}, \quad \{1, 1 \}, \quad \{0, 1 \}.
$$

解：显然， $k,n = 0,1$ ， $N = 2$ ，根据式(5.1)，对于序列 $\{1,0\}$ ，有

$$
\begin{array}{l} \{X (0), X (1) \} = \left\{\sum_ {n = 0} ^ {1} x (n) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi - 0}{2} n}, \sum_ {n = 0} ^ {1} x (n) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi - 1}{2} n} \right\} \\ = \{1, 1 \}. \end{array}
$$

同理可得

$$
\mathrm{DFT} [ \{1, 1 \} ] = \{2, 0 \}, \quad \mathrm{DFT} [ \{0, 1 \} ] = \{1, - 1 \}.
$$

例5.2 针对四值信号序列，有

$$
\mathrm{DFT} [ \{1, 0, 0, 0 \} ] = \{1, 1, 1, 1 \},
$$

$$
\mathrm{DFT} [ \{0, 1, 0, 0 \} ] = \{1, - j, - 1, j \} 。
$$

例 5.3 求有限长序列 $x(n)=0.8^{n}$ 的DFT，其中 $n=0,1,\cdots,8$ 。

解：直接计算可得，

$$
\begin{array}{r l} X (k) & = \mathrm{DFT} [ x (n) ] = \sum_ {n = 0} ^ {8} \left(0. 8 \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi}{9} k}\right) ^ {n} \\ & = \frac {1 - 0 . 8 ^ {9}}{1 - 0 . 8 \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi}{9} k}}, \quad 0 \leq k \leq 8. \end{array}
$$

因此，

$$
\begin{array}{l l} X (0) = 4. 3 2 8 9, & X (1) = 0. 8 0 9 0 - 1. 0 7 4 5 j, \\ X (2) = 0. 5 4 7 3 - 0. 5 0 0 8 j, & X (3) = 0. 4 9 6 8 - 0. 2 4 5 8 j, \\ X (4) = 0. 4 8 2 5 - 0. 0 7 5 4 j, & X (5) = 0. 4 8 2 5 + 0. 0 7 5 4 j, \\ X (6) = 0. 4 9 6 8 + 0. 2 4 5 8 j, & X (7) = 0. 5 4 7 3 + 0. 5 0 0 8 j, \\ X (8) = 0. 8 0 9 0 + 1. 0 7 4 5 j 。 \end{array}
$$

定理 5.1 DFT 具有如下性质：

(1) 线性性质：设 $\alpha, \beta$ 为任意常数， $x_{1}(n), x_{2}(n)$ 为两列时域相同的离散信号，其DFT分别为 $X_{1}(k), X_{2}(k)$ ，则

$$
\mathrm{DFT} [ \alpha x _ {1} (n) \pm \beta x _ {2} (n) ] = \alpha X _ {1} (k) \pm \beta X _ {2} (k) 。\tag{5.6}
$$

(2) 反转性质：设 $X(k) = \mathrm{DFT}[x(n)]$ ，则

$$
X (- k) = \mathrm{DFT} [ x (- n) ] 。\tag{5.7}
$$

(3) 位移性质：设 $X(k) = \mathrm{DFT}[x(n)]$ ，则

$$
\mathrm{DFT} [ x (n - n _ {0}) ] = X (k) \cdot \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi n}{N} n _ {0}},\tag{5.8}
$$

$$
\mathrm{IDFT} [ X (k - k _ {0}) ] = x (n) \cdot \mathrm{e} ^ {\mathrm{j} \frac {2 \pi k}{N} k _ {0}} 。\tag{5.9}
$$

(4) 对称性质：设 $X(k) = \mathrm{DFT}[x(n)]$ ，且 $x(n)$ 是一个长度为 $N$ 的实序列，则

$$
X (k) = \overline {{{{X (N - k)}}}} = X ^ {*} (N - k) 。\tag{5.10}
$$

可见，实序列的DFT的模是偶对称序列，辐角是奇对称序列。对于复序列也有相应的共轭对称性。

证明：性质(1)、(2)一目了然，只需证明性质(3)和(4)。由函数 $x(n)$ 的周期性可知， $x(n-n_{0})$ 从 $n=n_{0}$ 至 $n=N+n_{0}-1$ 为一个周期，则根据式(5.1)，有

$$
\begin{array}{r l} \mathrm{DFT} [ x (n - n _ {0}) ] & = \sum_ {n = n _ {0}} ^ {N + n _ {0} - 1} x (n - n _ {0}) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} n} \\ & = \sum_ {n ^ {\prime} = 0} ^ {N - 1} x (n ^ {\prime}) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} (n ^ {\prime} + n _ {0})} \\ & = X (k) \cdot \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} n _ {0}}. \end{array}
$$

如此，式(5.8)得证。式(5.9)同理可得证。

对于性质(4)，有两种方法，一是证明 $X(k)$ 和 $X(N - k)$ 的实部相等、虚部互为相反数；二是证明它们的模相等但主辐角相反。根据式(5.1)，有

$$
\begin{array}{r l} X (N - k) & = \sum_ {n = 0} ^ {N - 1} x (n) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi (N - k)}{N} n} \\ & = \sum_ {n = 0} ^ {N - 1} x (n) \mathrm{e} ^ {\mathrm{j} \frac {2 \pi k}{N} n} = \overline {{X (k)}}. \end{array}
$$

其中，因为 $e^{-j\frac{2\pi N}{N}n}=1$ ，第二个等式成立。

例 5.4 根据例5.2与位移性质，计算DFT $\{0, 1, 0, 0\}$ ，DFT $\{0, 0, 1, 0\}$ 。

解：由于DFT[ $\{1, 0, 0, 0\}$ ] = $\{1, 1, 1, 1\}$ ，所以

$$
\begin{array}{r l} & {\mathrm{DFT} [ \{0, 1, 0, 0 \} ] = \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi n}{N}} \cdot \{1, 1, 1, 1 \}} \\ & {\qquad = \{1, - \mathrm{j}, - 1, \mathrm{j} \},} \\ & {\mathrm{DFT} [ \{0, 0, 1, 0 \} ] = \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi n}{N} 2} \cdot \{1, - \mathrm{j}, - 1, \mathrm{j} \}} \\ & {\qquad = \{1, - 1, 1, - 1 \}.} \end{array}
$$

对于DFT，也可以定义卷积。

定义5.3 设 $x_{1}(n), x_{2}(n)$ 为两列时域相同的离散信号，其DFT分别为 $X_{1}(k)$ 和 $X_{2}(k)$ ，定义它们的循环卷积为

$$
x _ {1} (n) * x _ {2} (n) = \sum_ {n ^ {\prime} = 0} ^ {N - 1} x _ {1} (n ^ {\prime}) x _ {2} (n - n ^ {\prime}).\tag{5.11}
$$

定理5.2 设 $x_{1}(n), x_{2}(n)$ 为两列时域相同的离散信号，其DFT分别为 $X_{1}(k)$ 和 $X_{2}(k)$ ，则

$$
\mathrm{DFT} [ x _ {1} (n) \cdot x _ {2} (n) ] = \frac {1}{N} X _ {1} (k) * X _ {2} (k),\tag{5.12}
$$

$$
\mathrm{DFT} [ x _ {1} (n) * x _ {2} (n) ] = X _ {1} (k) X _ {2} (k) 。\tag{5.13}
$$

证明：对于式(5.12)，由式(5.3)，有

$$
\begin{array}{r l} \mathrm{IDFT} [ \text {右边} ] & = \frac {1}{N ^ {2}} \sum_ {k = 0} ^ {N - 1} \left[ \sum_ {k ^ {\prime} = 0} ^ {N - 1} X _ {1} (k ^ {\prime}) X _ {2} (k - k ^ {\prime}) \right] \mathrm{e} ^ {\mathrm{j} \frac {2 \pi n}{N} k} \\ & = \frac {1}{N ^ {2}} \left[ \sum_ {k ^ {\prime} = 0} ^ {N - 1} X _ {1} (k ^ {\prime}) \mathrm{e} ^ {\mathrm{j} \frac {2 \pi n}{N} k ^ {\prime}} \right] \sum_ {k = 0} ^ {N - 1} X _ {2} (k - k ^ {\prime}) \mathrm{e} ^ {\mathrm{j} \frac {2 \pi n}{N} (k - k ^ {\prime})} \\ & = x _ {1} (n) \cdot x _ {2} (n). \end{array}
$$

其中划线部分之所以可以提出求和符号，是因为该部分与求和指标k无关。

对于式(5.13)，由式(5.1)，有

$$
\begin{array}{r l} {\text {左边}} & {= \frac {1}{N}  \sum_ {n = 0} ^ {N - 1} \left[  \sum_ {n ^ {\prime} = 0} ^ {N - 1} x _ {1} (n ^ {\prime}) x _ {2} (n - n ^ {\prime}) \right] \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} n}} \\ & {\quad = \left[  \sum_ {n ^ {\prime} = 0} ^ {N - 1} x _ {1} (n ^ {\prime}) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} n ^ {\prime}} \right]  \sum_ {n = 0} ^ {N - 1} x _ {2} (n - n ^ {\prime}) \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi k}{N} (n - n ^ {\prime})}} \\ & {\quad = X _ {1} (k) X _ {2} (k) = \text {右边。}} \end{array}
$$

如此，式(5.13)得证。

在式(5.11)中，根据信号序列指标的非负性可知，若 $n-n^{\prime}<0$ ，则

$$
x _ {2} (n - n ^ {\prime}) = 0 。
$$

记住这一点，则在计算卷积时可节省不少时间。需要注意的是，在一些数学软件的计算中，卷积的结果有多种形式。如在MATLAB7.0中，其默认格式并非如上所述，读者需自行设置。

例5.5 设 $x_{1}(n) = x_{2}(n) = \{1, 1, 0, 0\}$ ，求 $x_{1}(n) * x_{2}(n)$ 及其DFT。

解：根据式(5.11)，有

$$
x _ {1} (n) * x _ {2} (n) = \{1, 2, 1, 0 \},
$$

因此

$$
\mathrm{DFT} \left[ x _ {1} (n) * x _ {2} (n) \right] = \{2, 1 - j, 0, 1 + j \} 。
$$

DFT的应用极为广泛，凡是利用快速信号处理的领域都可能用到DFT。

(1). 

例 5.6 已知下列 $X(k)$ ，求IDFT $[X(k)]$ 。

$$
X (k) = \left\{ \begin{array}{l l} { \frac {N}{2} \mathrm{e} ^ {\mathrm{j}   \theta},} & {k = m} \\ { \frac {N}{2} \mathrm{e} ^ {- \mathrm{j}   \theta},} & {k = N - m  ;} \\ {0,} & {\text {其他}} \end{array} \right.
$$

$$
X (k) = \left\{ \begin{array}{l l} - \frac {N}{2} \mathrm{j} \mathrm{e} ^ {\mathrm{j} \theta}, & k = m \\ \frac {N}{2} \mathrm{j} \mathrm{e} ^ {- \mathrm{j} \theta}, & k = N - m ^ {\circ} \\ 0, & \text {其他} \end{array} \right.
$$

解：(1) 显然， $X(k)$ 在频域上只有共轭两点，则

$$
\begin{array}{l} x (n) = \mathrm{IDFT} [ X (k) ] = \frac {1}{N} \sum_ {n = 0} ^ {N - 1} W _ {N} ^ {- k n} \\ \quad = \frac {1}{N} \left[ \frac {N}{2} \mathrm{e} ^ {\mathrm{j} \theta} \mathrm{e} ^ {\mathrm{j} \frac {2 \pi m}{N} n} + \frac {N}{2} \mathrm{e} ^ {- \mathrm{j} \theta} \mathrm{e} ^ {\mathrm{j} \frac {2 \pi (N - m)}{N} n} \right] \\ \quad = \frac {1}{2} \left[ \mathrm{e} ^ {\mathrm{j} (\frac {2 \pi m n}{N} + \theta)} + \mathrm{e} ^ {- \mathrm{j} (\frac {2 \pi m n}{N} + \theta)} \right] \\ \quad = \cos \left(\frac {2 \pi m n}{N} + \theta\right) (n = 0, 1, \dots , N - 1). \end{array}
$$

(2) 简单变换可知， $X(k)$ 在频域上也只有共轭两点，则

$$
\begin{array}{r l} x (n) & = \frac {1}{N} \left[ - \frac {N}{2} \mathrm{j} \mathrm{e} ^ {\mathrm{j} \theta} \mathrm{e} ^ {\mathrm{j} \frac {2 \pi m}{N} n} + \frac {N}{2} \mathrm{j} \mathrm{e} ^ {- \mathrm{j} \theta} \mathrm{e} ^ {- \mathrm{j} \frac {2 \pi (N - m)}{N} n} \right] \\ & = \frac {1}{2 \mathrm{j}} \left[ \mathrm{e} ^ {\mathrm{j} (\frac {2 \pi m n}{N} + \theta)} - \mathrm{e} ^ {- \mathrm{j} (\frac {2 \pi m n}{N} + \theta)} \right] \\ & = \sin \left(\frac {2 \pi m n}{N} + \theta\right) (n = 0, 1, \dots , N - 1). \end{array}
$$

若认真观察其与(1)的关系，则该结论直接可得。

例5.7 设 $x(n)$ 是周期为 $N = 10$ 的矩形序列，其一个周期可表示为

$$
x (n) = \left\{ \begin{array}{l l} 1, & 0 \leq n \leq 4 \\ 0, & 5 \leq n \leq 9 \end{array} \right. 。
$$

计算其离散Fourier级数的系数以及一个周期内的Fourier变换。

解：根据表5.1， $x(n)$ 的Fourier级数为

$$
\begin{array}{l} X (k) = \sum_ {n = 0} ^ {9} x (n) W _ {1 0} ^ {k n} = \sum_ {n = 0} ^ {4} x (n) \mathrm{e} ^ {\mathrm{j} \frac {2 \pi n}{1 0} k} \\ = \frac {1 - \mathrm{e} ^ {\mathrm{j} \pi k}}{1 - \mathrm{e} ^ {\mathrm{j} \pi k / 5}}. \end{array}
$$

$x(n)$ 在一个周期内的Fourier变换为

$$
X (\omega) = \sum_ {n = 0} ^ {4} x (n) \mathrm{e} ^ {\mathrm{j} \omega n} = \frac {1 - \mathrm{e} ^ {\mathrm{j} 5 \omega}}{1 - \mathrm{e} ^ {\mathrm{j} \omega}} 。
$$

其相应图形如图5.1所示（图(c)中的 $\times$ 表示不确定的相位值，此处振幅为0）：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/0b910c625c8c9fbe9eff1e094fbc37e727c0c22a11f3357711f3d1577c16980b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/5cdabf06048a38cdb64884ca64cc762258424b458c0ac5587ee82882cf5a2e08.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/ab27f71d-ec6e-46b6-a2ac-29cb45bad381/5eb750b1145306958ae2de7c5967494735a187ce7c838404f1a7806b6ccd1d3f.jpg)



图 5.1 (a) 为 $x(n)$ ; (b) 为 $X(k)$ 的振幅; (c) 为 $X(k)$ 的相位


在信号处理领域，与数学领域不一样的是，单位脉冲函数(3.17)通常表现为

$$
\delta (n) = \operatorname{Dirac} (n) \left\{ \begin{array}{l l} 1, & n = 0 \\ 0, & n \neq 0 \end{array} \right. 。\tag{5.14}
$$

为不引起混淆，式(5.14)就表示为Dirac(n)，其对任意 $k=0,1,\cdots,N-1$ ，有

$$
\begin{array}{r l} \mathrm{DFT} [ \mathrm{Dirac} (n) ] & = \sum_ {n = 0} ^ {N - 1} \mathrm{Dirac} (n) W _ {N} ^ {n k} \\ & = \sum_ {n = 0} ^ {N - 1} \mathrm{Dirac} (n) = 1. \end{array}
$$

例5.8 设某周期性抽样序列为

$$
x (n) = \sum_ {h = - \infty} ^ {\infty} \mathrm{Dirac} (n - h N) = \left\{ \begin{array}{l l} 1, & n = h N \\ 0, & \text {其他} \end{array} \right.,
$$

其中 $h$ 为任意整数。求其离散Fourier级数并对其进行分析。

解：不难看出，当 $0 \leq n \leq N - 1$ 时， $x(n) = \mathrm{Dirac}(n)$ ，因此

$$
X (k) = \sum_ {n = 0} ^ {N - 1} \operatorname{Dirac} (n) W _ {N} ^ {k n} = W _ {N} ^ {0} = 1 。
$$

因为其值为常数，因此对任意的k，皆有 $X(k)=1$ 。

根据Fourier变换（或者根据IDFT），可知

$$
x (n) = \sum_ {h = - \infty} ^ {\infty} \operatorname{Dirac} (n - h N) = \frac {1}{N} \sum_ {k = 0} ^ {N - 1} \mathrm{e} ^ {\mathrm{j} \frac {2 \pi n}{N} k} 。
$$

该式是用复指数之和表示周期性序列的重要公式。当n等于N的整数倍时，N个复指数之和为1；否则，其值为0。

## 5.2 快速离散Fourier变换

有限长序列的重要特点是，其频域亦可离散化为有限长序列，即可进行离散Fourier变换。DFT的计算在数字信号处理中应用广泛，如，在FIR滤波器设计中，会遇到由 $h(n)$ 求 $H(k)$ 的问题或反其道而行之；在通信、图像传输、雷达、声纳等领域，信号的频谱分析都会涉及DFT的计算。

离散Fourier变换式(5.1)可以用矩阵乘法

$$
\left[ \begin{array}{c} \cdot X (0) \\ X (1) \\ X (2) \\ X (3) \\ \vdots \\ X (N - 1) \end{array} \right] = \left[ \begin{array}{c c c c c c} 1 & 1 & 1 & 1 & \dots & 1 \\ 1 & W _ {1} ^ {1} & W _ {1} ^ {2} & W _ {1} ^ {3} & \dots & W _ {1} ^ {N - 1} \\ 1 & W _ {2} ^ {1} & W _ {2} ^ {2} & W _ {2} ^ {3} & \dots & W _ {2} ^ {N - 1} \\ 1 & W _ {3} ^ {1} & W _ {3} ^ {2} & W _ {3} ^ {3} & \dots & W _ {3} ^ {N - 1} \\ \vdots & \vdots & \vdots & \vdots & \vdots & \vdots \\ 1 & W _ {N - 1} ^ {1} & W _ {N - 1} ^ {2} & W _ {N - 1} ^ {3} & \dots & W _ {N - 1} ^ {N - 1} \end{array} \right] \times \left[ \begin{array}{c} x (0) \\ x (1) \\ x (2) \\ x (3) \\ \vdots \\ x (N - 1) \end{array} \right]\tag{5.15}
$$

来表示，其中 $W_{N}^{k} = \mathrm{e}^{-\mathrm{j}\frac{2\pi n}{N} k}$ 。显然，由于

$$
\left| \mathrm{e} ^ {- \mathrm{j} 2 \pi n k} \right| = 1,
$$
因此 $W_{N}^{k}$ 都是1的N次方根。不难看出，随着N的增加，该矩阵乘法的运算次数（ $N^{2}$ 次乘法和 $N^{2}$ 次加法）迅速增加。由于其计算量巨大，因此在初始的很多年里，都没有得到广泛应用。可见，对于DFT，有必要研究其快速算法。

据说最开始的快速算法起源于Gauss（约在1805年），但无从考证。Math. Computer期刊于1965年第19卷上，发表了W. Cooley和W. Tukey联名的一篇仅4页的论文，其中讨论了快速Fourier变换的算法，被后人视为此课题的开山之作。1969年，G.D. Bergland给出了新的快速算法，使得地震痕迹的2048个点分析仅仅耗时24秒，而原来利用一般算法，同样的任务在同一台机器上用了13个半小时。

快速离散Fourier变换一般简称为快速Fourier变换(fast Fourier transformation)，简写为FFT，其算法目前有好几种，其一是对变换矩阵做分解。以 $N = 8$ 为例，对于式(5.15)，有

$$
X = \left(W_4W_3W_2W_1\right) \times x,
$$

其中， $W_{1}, W_{2}, W_{3}, W_{4}$ 分别为

$$
\left[ \begin{array}{c c c c c c c c} 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 \end{array} \right], \quad \left[ \begin{array}{c c c c c c c c} 1 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\ 1 & W ^ {4} & 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & W ^ {4} & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & W ^ {4} & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 & 0 & 0 & 1 & W ^ {4} \end{array} \right],
$$

$$
\left[ \begin{array}{c c c c c c c c} 1 & 0 & 1 & 0 & 0 & 0 & 0 & 0 \\ 0 & 1 & 0 & W ^ {2} & 0 & 0 & 0 & 0 \\ 1 & 0 & W ^ {4} & 0 & 0 & 0 & 0 & 0 \\ 0 & 1 & 0 & W ^ {6} & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 & 1 & 0 & W ^ {2} \\ 0 & 0 & 0 & 0 & 1 & 0 & W ^ {4} & 0 \\ 0 & 0 & 0 & 0 & 0 & 1 & 0 & W ^ {6} \end{array} \right]
$$

$$
\left[ \begin{array}{c c c c c c c c} 1 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 & w & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 & 0 & W ^ {2} & 0 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & W ^ {3} \\ 1 & 0 & 0 & 0 & W^4 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 & W ^ {5} & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 & 0 & W ^ {6} & 0 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & W ^ {7} \end{array} \right] 。
$$

其中 $W=e^{-2\pi\mathrm{i}/N}$。对 $N=2^m$，位逆序排列不需要算术运算，基2 FFT 具有 $m$ 级蝶形，算术复杂度为 $O(N\log_2 N)$；其他长度需另选分解或算法。

$$
N=128:\qquad 2N\log_2N=1792,\qquad N^2=16384.
$$

这个差距是十分明显的。实际上，由于

$$
\lim _ {N \rightarrow + \infty} \frac {N ^ {2}}{2 N \log_ {2} N} = + \infty ,
$$

因此FFT确实大大提高了计算速度。

FFT的第二种算法是将长度为N的序列分成两个长度为 $\frac{N}{2}$ 的短序列，一个由原奇数位元素组成，另一由原偶数位元素组成。形象来说，如 $\{1,2,3,4,5,6\}$ 可以分成 $\{1,3,5\}$ 和 $\{2,4,6\}$ 。但为了得到原序列的DFT，须写成

$$
\{1, 2, 3, 4, 5, 6 \} = \{1, 0, 3, 0, 5, 0 \} + \{0, 2, 0, 4, 0, 6 \},
$$

其原理如下。根据式(5.1)，将 $x(k)$ 分成奇偶两部分，则有

$$
\begin{aligned}X(k)&=\frac1N\sum_{m=0}^{N/2-1}x(2m)e^{-2\pi\mathrm{i}km/(N/2)}+\frac{W^k}{N}\sum_{m=0}^{N/2-1}x(2m+1)e^{-2\pi\mathrm{i}km/(N/2)}\\&=\frac12\left(E(k)+W^kO(k)\right),\quad k=0,\ldots,N-1,\end{aligned}\tag{5.16}
$$

这里 $E,O$ 分别为偶、奇指标子序列的长度 $N/2$ 归一化 DFT，周期为 $N/2$。 $X(k)$ 被分成两个序列长度为 $\frac{N}{2}$ 的DFT。

仍以八元素序列为例，来说明FFT算法的具体流程。第一步，先将八元素序列的DFT简化为两个四元素序列的DFT，如图5.2所示：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/618b1b6b0e9d3be9de58c6495828221746eeb491bf0653b95f7c757c0664f048.jpg)


<table><tr><td>n</td><td>X(n)</td></tr><tr><td>0</td><td>A+P</td></tr><tr><td>1</td><td>B+WQ</td></tr><tr><td>2</td><td>C+W<eq>^{2}</eq>R</td></tr><tr><td>3</td><td>D+W<eq>^{3}</eq>S</td></tr><tr><td>4</td><td>A+W<eq>^{4}</eq>P</td></tr><tr><td>5</td><td>B+W<eq>^{5}</eq>Q</td></tr><tr><td>6</td><td>C+W<eq>^{6}</eq>R</td></tr><tr><td>7</td><td>D+W<eq>^{7}</eq>S</td></tr></table>


图 5.2 八元素序列的DFT简化为两个四元素序列的DFT


其中 $W=e^{-2\pi\mathrm{i}/N}$。由于计算的交叉，其流程图形似蝴蝶，因此FFT的流程又被称为“蝴蝶图”。第二步，再将两个四元素序列的DFT简化为四个二元素序列的DFT，简化原理与上述过程完全相同，其流程如图5.3所示：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/f4b05cfa96da8c98c1877bd842686d9570516d0a23a2a1da948b219a96bf217a.jpg)



图 5.3 两个四元素序列的DFT简化为四个二元素序列的DFT


最后简化成18个乘法和24个加法，如图5.4所示：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/5861f530eced63b9ef477ab6c5496600e478283d92bc009b5783ebef3e041f38.jpg)



图5.4 八元素序列的DFT简化成18个乘法和24个加法


其中实线表示与1相乘，虚线表示与相关因子相乘。

值得注意的是，若信号序列的容量 $N \neq 2^{m}$ ，此时虽不能一直拆分成两半，但上述算法仍旧可用。若其为3的乘方，则每次分成3组，最后化成3元素的DFT。

例 5.9 设计算机的速度为平均每次复数乘需要 $5\mu s$ ，每次复数加需要 $1\mu s$ ，用来计算N=1024点DFT，问直接计算需要多少时间？用FFT计算呢？

解：当 $N = 1024 = 2^{10}$ 时，直接计算DFT的复数运算次数为

$$
N ^ {2} = 1 0 2 4 ^ {2} = 2 ^ {2 0} (\text {次}),
$$

复数加法计算次数为

$$
N (N - 1) = 1 0 2 4 \times 1 0 2 3 = 1 0 4 7 5 5 2 (\text { 次 }) 。
$$

直接计算所用时间为

$$
T _ {1} = 5 \times 1 0 ^ {- 6} \times 2 ^ {2 0} + 1 0 4 7 5 5 2 \times 1 0 ^ {- 6} = 6. 2 9 0 4 3 2 \mathrm{s} 。
$$

用FFT计算1024点DFT所需时间为

$$
T _ {2} = 5 \times 1 0 ^ {- 6} \times \frac {N}{2} \log_ {2} N + N \log_ {2} N \times 1 0 ^ {- 6} \approx 3 5. 8 4 \mathrm{ms}.
$$

在实际的信号处理过程中，可以通过编程让计算机帮助计算。

## 5.3 $z$ 变换与 $z$ 逆变换

将Laplace变换扩展到整个实数区间，即

$$
\int_ {\mathbb {R}} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t,
$$

在其中令 $z = \mathrm{e}^s$ ，再将积分写成无穷级数，就得到了 $z$ 变换。

定义 5.4 给定离散信号序列 $x(n), n=0,1,3,\cdots$ ，定义其z变换为

$$
X (z) = \mathcal {Z} [ x (n) ] = \sum_ {n = - \infty} ^ {+ \infty} x (n) z ^ {- n},\tag{5.17}
$$

其中z为复变量。z变换的逆变换为

$$
x (n) = \mathcal {L} ^ {- 1} [ X (z) ] = \frac {1}{2 \pi \mathrm{j}} \oint_ {C} X (z) z ^ {n - 1} \mathrm{d} z,\tag{5.18}
$$

其中C为任一环绕原点并完全位于 $F(z)$ 收敛域内的正方向闭曲线。

根据留数定理2.7，式(5.17)两边同乘以 $z^{n-1}$ ，再积分，则得到式(5.18)。

例 5.10 分别求单位脉冲信号 $\text{Dirac}(n)$ 和单位阶跃信号 $u(n)$ 的 z 变换。

解：根据式(5.17)，有

$$
\mathcal {Z} [ \delta (n) ] = \sum_ {n = - \infty} ^ {+ \infty} \delta (n) z ^ {- n} = 1,
$$

$$
\begin{array}{r l} \mathcal {L} [ u (n) ] & = \sum_ {n = - \infty} ^ {+ \infty} u (n) z ^ {- n} = \sum_ {n = 0} ^ {+ \infty} z ^ {- n} \\ & = \frac {z}{z - 1} \quad (| z | > 1). \end{array}
$$

从例5.10可以看出，必须对应的幂级数收敛，z变换才有意义。对任意给定的序列 $x(n)$ ，使得z变换式(5.17)收敛的所有z值的集合，称为 $F(z)$ 的收敛域。在数字信号处理中，通常将信号序列分成有限长型、右边型、左边型和双边型。在数学上而言，如此分类并无太大的意义。在此结合几个实例，来一一说明。

例 5.11 分别求函数 $e^{n}$ ，n 的 z 变换，并讨论其收敛域。

解：根据式(5.17)，有

$$
\begin{array}{r l} \mathcal {Z} [ \mathrm{e} ^ {n} ] & = \sum_ {n = - \infty} ^ {+ \infty} \mathrm{e} ^ {n} z ^ {- n} = \sum_ {n = - \infty} ^ {- 1} (\mathrm{e} z ^ {- 1}) ^ {n} + \sum_ {n = 0} ^ {+ \infty} (\mathrm{e} z ^ {- 1}) ^ {n} \\ & = \sum_ {n = 1} ^ {+ \infty} (\mathrm{e} ^ {- 1} z) ^ {n} + \sum_ {n = 0} ^ {+ \infty} (\mathrm{e} z ^ {- 1}) ^ {n}. \end{array}
$$

显然， $\sum_{n = 1}^{+\infty}(\mathrm{e}^{-1}z)^n$ 的收敛域为 $|z| < \mathbf{e}$ ，而 $\sum_{n = 0}^{+\infty}(\mathrm{e}z^{-1})^n$ 的收敛域为 $|z| > \mathrm{e}$ ，它们并无交集，因此该双边型不收敛。若 $n$ 只取非负整数，则其为右边型，收敛域为 $|z| > \mathrm{e}$ 且

$$
\mathcal {Z} [ \mathrm{e} ^ {n} ] = \frac {z}{z - \mathrm{e}} \quad (| z | > \mathrm{e}) _ {\circ}
$$

同理，若 $n$ 只取非正整数，则其为左边型，收敛域为 $|z| < e$ ，且

$$
\mathcal {Z} [ \mathrm{e} ^ {n} ] = \frac {\mathrm{e}}{\mathrm{e} - z} \quad (| z | <   \mathrm{e}) _ {\circ}
$$

对于信号函数 $x(n)=n$ ，可同样讨论。

$$
\begin{array}{r l} \mathcal {L} [ n ] & = \sum_ {n = - \infty} ^ {+ \infty} n z ^ {- n} = \sum_ {n = - \infty} ^ {- 1} n z ^ {- n} + \sum_ {n = 0} ^ {+ \infty} n z ^ {- n} \\ & = \sum_ {n = 1} ^ {+ \infty} (- n) z ^ {n} + \sum_ {n = 0} ^ {+ \infty} n z ^ {- n}. \end{array}
$$

由于

$$
\begin{array}{r l} { \sum_ {n = 1} ^ {+ \infty} (- n) z ^ {n} = (- z)  \sum_ {n = 1} ^ {+ \infty} n z ^ {n - 1} = (- z) \left(\int_ {0} ^ {z}    \sum_ {n = 1} ^ {+ \infty} n z ^ {n - 1} \mathrm{d} z\right) ^ {\prime}} \\ & {\quad = - z \left(\frac {z}{1 - z}\right) ^ {\prime} = \frac {- z}{(1 - z) ^ {2}} \quad (| z | <   1   \text {或}   z = - 1).} \end{array}
$$

这就是左边型的 $z$ 变换及其收敛域。而同理可知

$$
\sum_ {n = 0} ^ {+ \infty} n z ^ {- n} = - z \left(\frac {1}{z - 1}\right) ^ {\prime} = \frac {z}{(z - 1) ^ {2}} \quad (| z | > 1 \text {或} z = - 1) _ {\circ}
$$

这就是右边型的z变换及其收敛域。

综合可知，对于双边型，只有当z=-1时，z变换才是收敛的，且收敛于0。感兴趣的读者可自行讨论当n有限时的情形。

例5.12 求 $x(n) = a^{n}u(n)$ 的 $z$ 变换及其收敛域。

解：由 $u(n)$ 的性质可知其为右边型，则

$$
\begin{array}{r l} X (z) & = \sum_ {n = - \infty} ^ {+ \infty} a ^ {n} u (n) z ^ {- n} = \sum_ {n = 0} ^ {+ \infty} a ^ {n} z ^ {- n} \\ & = \frac {1}{1 - a z ^ {- 1}} = \frac {z}{z - a} \quad (| z | > | a |). \end{array}
$$

例5.13 已知

$$
x (n) = 2 ^ {- n} [ u (n) - u (n - 1 0) ],
$$

求其 $z$ 变换。

解：由于 $[u(n) - u(n - 10)]$ 在 $n < 0$ 或 $n \geq 10$ 时等于0，则有

$$
\mathcal {L} [ x (n) ] = \sum_ {n = 0} ^ {9} 2 ^ {- n} z ^ {- n} = \frac {1 - 2 ^ {- 1 0} z ^ {- 1 0}}{1 - 2 ^ {- 1} z ^ {- 1}} \quad (| z | > 0) 。
$$

显然，这个序列为有限型。

例5.14 已知

$$
X (z) = \frac {z ^ {2}}{(4 - z) (z - 1)} \quad (1 <   | z | <   4),
$$

求其 $z$ 逆变换。

解：根据式(5.18)，有

$$
x (n) = \frac {1}{2 \pi \mathrm{j}} \oint_ {C} \frac {z ^ {n + 1}}{(4 - z) (z - 1)} \mathrm{d} z,
$$

由于闭合曲线 $C$ 必须在圆环 $1 < |z| < 4$ 内，因此当 $n + 1 \geq 0$ 即 $n \geq -1$ 时， $C$ 只包含了 $z = 1$ 这一个一阶极点，则根据留数计算法则，可知

$$
x (n) = \operatorname{Res} \left[ \frac {z ^ {n + 1}}{(4 - z) (z - 1)}, z = 1 \right] = \frac {1}{3} 。
$$

而当 $n \leq -2$ 时， $C$ 既包含了 $z = 1$ 这一个一阶极点，也包含了 $z = 0$ 这个 $n + 1$ 阶极

点。则根据定理2.7和定理2.6，可知

$$
\begin{array}{r l} x (n) & = \operatorname{Res} \left[ \frac {z ^ {n + 1}}{(4 - z) (z - 1)}, z = 1 \right] + \operatorname{Res} \left[ \frac {z ^ {n + 1}}{(4 - z) (z - 1)}, z = 0 \right] \\ & = - \operatorname{Res} \left[ \frac {z ^ {n + 1}}{(4 - z) (z - 1)}, z = 4 \right] - \operatorname{Res} \left[ \frac {z ^ {n + 1}}{(4 - z) (z - 1)}, z = \infty \right] \\ & = \frac {4 ^ {n + 1}}{3} - 0 = \frac {4 ^ {n + 1}}{3}. \end{array}
$$

综上所得，可知

$$
x = \left\{ \begin{array}{l l} \frac {1}{3}, & n \geq - 1 \\ \frac {4 ^ {n + 1}}{3}, & n \leq - 2 \end{array} \right. = \frac {4 ^ {(n + 1) u (- n - 2)}}{3}.
$$

关于例5.14，读者可自行讨论 $|z|>4$ 的情况。

通过例5.14可以看出，z逆变换要想快速计算，必须对留数的计算法则十分熟悉，这就是本书第二章详细介绍奇点理论和留数定理的原因。

## 5.4 z变换的性质及其应用

定理 5.3 z 变换具有如下性质（假设以下 z 变换均收敛）：

(1) 线性性质：对任意常数 $\alpha, \beta$ ，有

$$
\mathcal {Z} [ \alpha x _ {1} (n) \pm \beta x _ {2} (n) ] = \alpha X _ {1} (z) \pm \beta X _ {2} (z),\tag{5.19}
$$

其收敛域为两个序列收敛域的交集。

(2) 相似性质（信号处理领域称之为 $z$ 域尺度变换）：对于任意常数 $a \neq 0$ ，有

$$
\mathcal {Z} [ a ^ {- n} x (n) ] = X (a z),\tag{5.20}
$$

其收敛域（半径）为 $X(z)$ 的 $1/|a|$ 。

(3) 延迟性质（信号处理领域称之为序列位移）：

$$
\mathcal {Z} [ x (n - n _ {0}) ] = z ^ {- n _ {0}} X (z) \quad (n _ {0} \geq 0 ^ {+}).\tag{5.21}
$$

(4) 微分性质（信号处理领域称之为系列线性加权）：

$$
\mathcal {Z} [ n x (n) ] = - z X ^ {\prime} (z),\tag{5.22}
$$

$$
\mathcal {L} [ n ^ {m} x (n) ] = \left(- z \frac {\mathrm{d}}{\mathrm{d} z}\right) ^ {m} X (z),\tag{5.23}
$$

$$
\mathcal {Z} [ (1 - n) x (n - 1) ] = X ^ {\prime} (z),\tag{5.24}
$$

其中

$$
\left(- z \frac {\mathrm{d}}{\mathrm{d} z}\right) ^ {m} = - z \frac {\mathrm{d}}{\mathrm{d} z} \left(- z \frac {\mathrm{d}}{\mathrm{d} z} \left(- z \frac {\mathrm{d}}{\mathrm{d} z} \dots \left(- z \frac {\mathrm{d}}{\mathrm{d} z}\right) \dots\right)\right)
$$

为 $m$ 阶导数。

(5) 共轭性质：设复序列 $x(n)$ 的共轭序列为 $x^{*}(n)$ ，则

$$
\mathcal {L} [ x ^ {*} (n) ] = X ^ {*} (\overline {{{z}}}) 。\tag{5.25}
$$

(6) 翻褶性质：

$$
\mathcal {Z} [ x (- n) ] = X (z ^ {- 1}) 。\tag{5.26}
$$

证明：性质(1)、(6)根据定义直接可得，在此不赘述；对于性质(2)，有

$$
\begin{array}{r l} \mathcal {L} [ a ^ {- n} x (n) ] & = \sum_ {n = - \infty} ^ {+ \infty} x (n + k) a ^ {- n} x (n) z ^ {- n} \\ & = \sum_ {n = - \infty} ^ {+ \infty} x (n + k) x (n) (a z) ^ {- n} = X (a z), \end{array}
$$

若 $X(z)$ 的收敛域为 $R_{1} < |z| < R_{2}$ ，则 $X(az)$ 的收敛域为 $\frac{1}{|a|} R_{1} < |z| < \frac{1}{|a|} R_{2}$ 。

对于性质(3)，有

$$
\begin{array}{l} \mathcal {L} [ x (n - n _ {0}) ] = \sum_ {n = - \infty} ^ {+ \infty} x (n - n _ {0}) z ^ {- n} \\ \quad = z ^ {- n _ {0}} \sum_ {m = - \infty} ^ {+ \infty} x (m) z ^ {- m} = z ^ {- n _ {0}} X (z), \end{array}
$$

其收敛域不变。值得注意的是，若在式(5.21)中设 $n \leq 0$ ，则公式大大不同。如设 $k > 0$ 时，有

$$
\begin{array}{r l} & {\mathcal {Z} [ x (n + k) ] =  \sum_ {n = 0} ^ {+ \infty} x (n + k) z ^ {- n} = z ^ {k}  \sum_ {n = 0} ^ {+ \infty} x (n + k) z ^ {- (n + k)}} \\ & {\qquad = z ^ {k}  \sum_ {n ^ {\prime} = k} ^ {+ \infty} x (n ^ {\prime}) z ^ {- n ^ {\prime}} \quad (\text {令} n ^ {\prime} = n + k)} \\ & {\qquad = z ^ {k}  \sum_ {n ^ {\prime} = 0} ^ {+ \infty} x (n ^ {\prime}) z ^ {- n ^ {\prime}} - z ^ {k}  \sum_ {n ^ {\prime} = 0} ^ {k - 1} x (n ^ {\prime}) z ^ {- n ^ {\prime}}} \\ & {\qquad = z ^ {k} X (z) - z ^ {k}  \sum_ {n = 0} ^ {k - 1} x (n) z ^ {- n}.} \end{array}\tag{5.27}
$$

当 $k = 1,2,3$ 时，分别有

$$
\begin{array}{l} \mathcal {Z} [ x (n + 1) ] = z X (z) - z x (0) z ^ {- 0} = z X (z) - z x (0), \\ \mathcal {Z} [ x (n + 2) ] = z ^ {2} X (z) - z ^ {2} [ x (0) + x (1) z ^ {- 1} ], \\ \mathcal {Z} [ x (n + 3) ] = z ^ {3} X (z) - z ^ {3} [ x (0) + x (1) z ^ {- 1} + x (2) z ^ {- 2} ]. \end{array}\tag{5.28}
$$

对于性质(4)，对 $\mathcal{Z}[x(n)] = X(z)$ 两边求导可得

$$
\begin{array}{l} X ^ {\prime} (z) = \frac {\mathrm{d}}{\mathrm{d} z} \sum_ {n = - \infty} ^ {+ \infty} x (n) z ^ {- n} = - z ^ {- 1} \sum_ {n = - \infty} ^ {+ \infty} n x (n) z ^ {- n} \\ = - z ^ {- 1} \mathcal {Z} [ n x (n) ], \end{array}\tag{5.29}
$$

等价变换即得式(5.22)，继续求导可得式(5.23)。在式(5.29)中令 $n=n'-1$ ，则

$$
\begin{array}{l} X ^ {\prime} (z) = - z ^ {- 1} \sum_ {n ^ {\prime} = - \infty} ^ {+ \infty} (n ^ {\prime} - 1) x (n ^ {\prime} - 1) z ^ {- n ^ {\prime} + 1} \\ = \sum_ {n ^ {\prime} = - \infty} ^ {+ \infty} (1 - n ^ {\prime}) x (n ^ {\prime} - 1) z ^ {- n ^ {\prime}} = \mathcal {Z} [ (1 - n ^ {\prime}) x (n ^ {\prime} - 1) ], \end{array}
$$

置换 $n=n^{\prime}$ 则可得式(5.24)。

对于性质(5)，按定义可知

$$
\begin{array}{r l} \mathcal {L} [ x ^ {*} (n) ] & = \sum_ {n = - \infty} ^ {+ \infty} x ^ {*} (n) z ^ {- n} = \sum_ {n = - \infty} ^ {+ \infty} [ x (n) (\overline {{{z}}}) ^ {- n} ] ^ {*} \\ & = \left[ \sum_ {n = - \infty} ^ {+ \infty} x (n) (\overline {{{z}}}) ^ {- n} \right] ^ {*} = X ^ {*} (\overline {{{z}}}). \end{array}
$$

有关z变换性质的汇总，读者可参阅本书附录三。

例5.15 已知

$$
x (n) = \cos (n \omega_ {0}) \cdot u (n),
$$

求其 $z$ 变换。

解：由于

$$
\cos (n \omega_ {0}) = \frac {1}{2} (\mathrm{e} ^ {\mathrm{j} n \omega_ {0}} + \mathrm{e} ^ {- \mathrm{j} n \omega_ {0}}),
$$

则根据例5.11，可知

$$
\mathcal {L} [ \mathrm{e} ^ {\mathrm{j} n \omega_ {0}} ] = \frac {1}{1 - \mathrm{e} ^ {\mathrm{j} \omega_ {0}} z ^ {- 1}} (| z | > | \mathrm{e} ^ {\mathrm{j} \omega_ {0}} | = 1),
$$

$$
\mathcal {Z} [ \mathrm{e} ^ {- \mathrm{j} n \omega_ {0}} ] = \frac {1}{1 - \mathrm{e} ^ {- \mathrm{j} \omega_ {0}} z ^ {- 1}} \quad (| z | > | \mathrm{e} ^ {\mathrm{j} \omega_ {0}} | = 1) 。
$$

利用z变换的线性性质可得

$$
\begin{array}{r l} \mathcal {Z} [ \cos (n \omega_ {0}) \cdot u (n) ] & = \frac {1}{2} \left[ \mathcal {Z} [ u (n) e ^ {j n \omega_ {0}} ] + \mathcal {Z} [ u (n) e ^ {- j n \omega_ {0}} ] \right] \\ & = \frac {1 - z ^ {- 1} \cos \omega_ {0}}{1 - 2 z ^ {- 1} \cos \omega_ {0} + z ^ {- 2}} \quad (| z | > 1). \end{array}
$$

定义 5.5 两个离散序列 $f_{1}(n)$ , $f_{2}(n)$ , $n=0,1,2,\cdots$ , 定义z变换卷积为

$$
f _ {1} (n) * f _ {2} (n) = \sum_ {k = 0} ^ {n} f _ {1} (k) \cdot f _ {2} (n - k) 。\tag{5.30}
$$

定理5.4（ $z$ 变换时域卷积）设 $\mathcal{Z}[x_1(n)] = X_1(z)$ ， $\mathcal{Z}[x_2(n)] = X_2(z)$ ，则

$$
\mathcal {Z} [ x _ {1} (n) * x _ {2} (n) ] = X _ {1} (z) X _ {2} (z),\tag{5.31}
$$

即卷积的z变换等于z变换的乘积。

证明：对卷积求z变换，可得

$$
\begin{array}{r l} \mathcal {Z} [ x _ {1} (n) * x _ {2} (n) ] & = \sum_ {n = - \infty} ^ {+ \infty} [ x _ {1} (n) * x _ {2} (n) ] z ^ {- n} \\ & = \sum_ {n = - \infty} ^ {+ \infty} \sum_ {m = - \infty} ^ {+ \infty} x _ {1} (m) x _ {2} (n - m) z ^ {- n} \\ & = \sum_ {n = - \infty} ^ {+ \infty} x _ {1} (m) \left[ \sum_ {m = - \infty} ^ {+ \infty} x _ {2} (n - m) z ^ {- (n - m)} \right] \cdot z ^ {- m} \\ & = \sum_ {n = - \infty} ^ {+ \infty} x _ {1} (m) z ^ {- m} X _ {2} (z) = X _ {1} (z) X _ {2} (z). \end{array}
$$

若 $X_{1}(z)$ 的收敛域为 $\{R_{11} < |z| < R_{12}\}$ ， $X_{2}(z)$ 的收敛域为 $\{R_{21} < |z| < R_{22}\}$ ，则 $\mathcal{Z}[x_1(n) * x_2(n)]$ 的收敛域为

$$
\max \left\{R _ {1 1}, R _ {2 1} \right\} <   | z | <   \min \left\{R _ {1 2}, R _ {2 2} \right\}.
$$

例5.16 设

$$
x _ {1} (n) = a ^ {n} u (n), x _ {2} (n) = b ^ {n} u (n) - a b ^ {n - 1} u (n - 1),
$$

求 $y(n)=x_{1}(n)*x_{2}(n)$ 。

解：先利用 $z$ 变换的性质分别对 $x_{1}(n), x_{2}(n)$ 求 $z$ 变换，得

$$
X _ {1} (z) = \mathcal {Z} [ x _ {1} (n) ] = \frac {z}{z - a} \quad (| z | > | a |),
$$

$$
X _ {2} (z) = \mathcal {Z} [ x _ {2} (n) ] = \frac {z - a}{z - b} \quad (| z | > | b |) 。
$$

因此，

$$
\begin{array}{r l} y (n) & = x _ {1} (n) * x _ {2} (n) = \mathcal {L} ^ {- 1} [ X _ {1} (z) X _ {2} (z) ] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {z}{z - b} \right] = b ^ {n} u (\dot {n}), \end{array}
$$

其中 $X_{1}(z)X_{2}(z)$ 的收敛域为 $|z|>b$ 。

例5.16中需要注意的是，在 $z = a$ 点， $X_{1}(z)$ 的极点被 $X_{2}(z)$ 的零点所抵消。若 $|b| < |a|$ ，则 $X_{1}(z)X_{2}(z)$ 的收敛域比 $X_{1}(z)$ 和 $X_{2}(z)$ 收敛域的重叠部分要大。

z变换在求解差分方程时亦可大显身手。

例5.17 求解齐次方程

$$
\left\{ \begin{array}{l} f (n + 2) + 3 f (n + 1) + 2 f (n) = 0 \\ f (0) = 0, \quad f (1) = 1 \end{array} \right.
$$

解：设 $F(z) = \mathcal{L}[f(n)]$ ，对差分方程两边取 $z$ 变换，根据式(5.28)，得

$$
z ^ {2} F (z) - z + 3 z F (z) + 2 F (z) = 0,
$$

等价变换可得

$$
\begin{array}{r l} F (z) & = \frac {z}{z ^ {2} + 3 z + 2} \\ & = \frac {z}{z + 1} - \frac {z}{z + 2} \quad (| z | > 2). \end{array}
$$

两边同取 $z$ 逆变换，则有

$$
\begin{array}{l} f (n) = \frac {1}{2 \pi \mathrm{j}} \oint_ {C} \frac {z}{z + 1} z ^ {n - 1} \mathrm{d} z - \frac {1}{2 \pi \mathrm{j}} \oint_ {C} \frac {z}{z + 2} z ^ {n - 1} \mathrm{d} z \\ = (- 1) ^ {n} - (- 2) ^ {n}, \end{array}
$$

其中 $C$ 为包围 $|z| \leq 2$ 的闭曲线（因为 $|z| > 2$ ）。该答案与利用差分方程的方法求解的答案完全一致。

例5.18 设某信号只在整数点发生，且初始强度 $a(0) = 0, a(1) = 1$ ，此后任一整点的信号强度都是前两次强度之和，即

$$
a (n + 2) = a (n + 1) + a (n) 。
$$

试求 $a(n)$ 的通项公式。

解: 这是个二阶的Markov链, 数学上称之为Fibonacci数列。设 $A(z) = \mathcal{Z}[a(n)]$ , 对差分方程两边取z变换, 根据式(5.28), 得

$$
z ^ {2} A (z) - z = z A (z) + A (z),
$$

等价变换可得

$$
\begin{array}{r l} A (z) & = \frac {z}{- z ^ {2} + z + 1} \\ & = - \frac {z}{z + \frac {1 - \sqrt {5}}{2}} - \frac {z}{z + \frac {1 + \sqrt {5}}{2}} \quad \left(| z | > \frac {1 + \sqrt {5}}{2}\right). \end{array}
$$

两边同取 $z$ 逆变换，则有

$$
\begin{array}{l} a (n) = - \frac {1}{2 \pi \mathrm{j}} \oint_ {C} \frac {z}{z + \frac {1 - \sqrt {5}}{2}} z ^ {n - 1} \mathrm{d} z - \frac {1}{2 \pi \mathrm{j}} \oint_ {C} \frac {z}{z + \frac {1 + \sqrt {5}}{2}} z ^ {n - 1} \mathrm{d} z \\ = \frac {\sqrt {5}}{5} \left[ \left(\frac {1 + \sqrt {5}}{2}\right) ^ {n} - \left(\frac {1 - \sqrt {5}}{2}\right) ^ {n} \right], \end{array}
$$

其中 $C$ 为包围 $\vert z\vert \leq \frac{1 + \sqrt{5}}{2}$ 的闭曲线（因为 $\vert z\vert >\frac{1 + \sqrt{5}}{2})$ 。

## 5.5 小结与习题

离散Fourier变换是一种有限长序列的Fourier变换，其在频率域也以序列表示，不再是连续函数，它实际上相当于该信号的Fourier变换的有限点离散采样。离散Fourier变换解决了频域离散化的问题，在信号处理的理论上有重要意义。

快速Fourier变换是用来简化离散Fourier变换的计算的，目前有多种成熟的算法。一般可以通过Mathematica或MATLAB等数学软件来实现。

经Laplace变换转换来的离散变换，即Z变换，其在离散时间系统中的作用，就如同Laplace变换在连续时间系统中的作用一样，它把描述离散系统的差分方程转化为简单的代数方程，使其求解大大简化。因此，对求解离散系统而言，z变换至关重要。

1. 试证明定理5.1的前两项性质。

2. 求序列 $\{1, 2, 3, 4, 5, 6\}$ 的离散Fourier变换。

3. 求有限长序列 $x(k)=0.5^{k}$ 的离散Fourier变换，其中 $k=0,1,\cdots,5$ 。

4. 在变换区间 $0 \leq n \leq N - 1$ 内，序列定义为

(1) $x(n) = \operatorname{Dirac}(n)$ , (2) $x(n) = \cos(n\pi)$ . 

计算以上诸序列的N点DFT。

5. 设两个有限长序列分别为

$$
x _ {1} (n) = \left\{ \begin{array}{l l} n + 1, & 0 \leq n \leq 3 \\ 0, & 4 \leq n \leq 6 \end{array} , \quad x _ {2} (n) = \left\{ \begin{array}{l l} - 1, & 0 \leq n \leq 4 \\ 1, & 5 \leq n \leq 6 \end{array} . \right. \right.
$$

试用图表示 $y(n)=x_{1}(n)*x_{2}(n)$ ，并计算DFT $[y(n)]$ 。

6. 已知 $\mathcal{Z}[x(n)] = X(z)$ ，其收敛域为 $|z| < a$ 。求以下函数的 $z$ 变换：

(1) $x(n - 1)$ , (2) $x(-n)$ , (3) $2^n x(n)$ , (4) $x^* (-n)$ , (5) $\operatorname{Re}[x(-n)]$ 。 

7. 设 $x(n) = -b^n u(-n - 1)$ ，求其 $z$ 变换及收敛域。

8. 设 $x(n) = \begin{cases} a^n, & n \geq 0 \\ -b^n, & n \leq -1 \end{cases}$ ，求其 $z$ 变换及收敛域。

9. 求以下 $z$ 逆变换：

(1) $X(z) = \frac{z^2}{(4 - z)(z - 1 / 4)}, 1 / 4 < |z| < 4;$ 

(2) $X(z) = \frac{z^2}{(3 - z)(z - 2)}, |z| > 3;$ 

(3) $X(z) = \frac{3z^{-1}}{(1 - 3z^{-1})^2}, |z| > 3.$ 

10. 平面上有 $n$ 个圆两两相交，但任意三个圆无公共交点。设此 $n$ 个圆将平面分成 $a_{n}$ 个区域，试建立关于 $a_{n}$ 的差分方程，并利用 $z$ 变换求出其通项公式。

11. 已知

$$
a _ {n} = 2 a _ {n - 1} - a _ {n - 2}, n \geq 2,
$$

初始值 $a_{0}=1,a_{1}=2$ 。利用z变换求解 $a_{n}$ 。

## 习题答案

## 第一章

1. (1) $\frac{1}{5}, -\arctan \frac{4}{3}$ ; (2) $\sqrt{5}, -\arctan 2$ ; 

(3) 13, $\arctan \frac{12}{5} - \pi$ ; (4) $\sqrt{26}$ , $-\arctan 5$ 。 

2. (1) $\frac{x}{x^2 + y^2}, -\frac{y}{x^2 + y^2}$ ; (2). $x^2 - y^2, 2xy$ ; (3) $\frac{1 - x^2 - y^2}{(1 - x)^2 + y^2}, \frac{2y}{(1 - x)^2 + y^2}$ . 

3. (1) $2(\cos \frac{2\pi}{3} + \mathrm{i}\sin \frac{2\pi}{3})$ ; (2) $\frac{\sqrt{2}}{4} (\cos \frac{\pi}{4} + \mathrm{i}\sin \frac{\pi}{4})$ ; (3) $\cos n\theta + \mathrm{i}\sin n\theta$ 。 

4. 根据 $(z - 1)(z^2 + z + 1) = 0$ ，推出 $z^3 = 1$ 。因此 $z^{11} + z^7 + z^3 = z^2 + z + 1 = 0$ 。

5. $f(z) = x^{2} - y^{2} + \mathrm{i}2xy - 2(y - \mathrm{i}x) = z^{2} + 2\mathrm{i}z$ 

6. 由于 $\lim_{(x,y)\to (0,0)}\frac{xy}{x^2 + y^2}$ 不存在，因此原函数在点 $z = 0$ 处不连续。

7. (1) 只在 $z = 0$ 时不可导；(2) 只在 $z = 0$ 时不可导。

8. (1) 处处不可导；(2) 处处不可导；(3) 只在 $x = y$ 时可导；(4) 处处不可导。

12. (1) 除 $x \leq 3$ 且 $y = 0$ 处外，处处解析；(2) 处处不解析；(3) 处处不解析。

13. (1) 当 $z \neq 1$ 时解析, $z = 1$ 为奇点; $f'(z) = -\frac{2}{(z - 1)^2}$ ;

(2) 当 $z \neq \pm 1$ 时解析， $z = \pm 1$ 为奇点； $f(z) = \frac{2z}{(1 - z^2)^2}$ 。

14. (1) 处处解析；(2) 处处不解析；(3) 处处不解析；

(4) 除 $z^4 = -1$ 的点外，处处解析。

15. (1) $\ln 5 + \mathrm{i}((2k + 1)\pi -\arctan \frac{4}{3}), k\in \mathbb{Z}$ ; (2) $\cos 1 + \mathrm{i}\sin 1$ ; 

(3) $\frac{\mathrm{e}^{-1} + \mathrm{e}}{2}$ ; (4) $\frac{\mathrm{e}^{-\pi} - \mathrm{e}^{\pi}}{2\mathrm{i}}$ 。 

16. 调和证明略；虚部为 $\frac{x}{x^2 + y^2}$ ，且 $f(z) = \frac{y + \mathrm{i}x}{x^2 + y^2} = \frac{\mathrm{i}}{z}$ 。

17. 因为 $v(x, y)$ 调和，因此可作解析函数 $f(z)$ 的虚部，且

$$
f (z) = \left(x ^ {2} - y ^ {2} - 3 y\right) + \mathrm{i} (2 x y + 3 x) 。
$$

18. (1) 0; (2) $2\pi \mathrm{i}$ 。 

19. (1) i; (2) 2i; (3) $\frac{4\mathrm{i}}{3}$ 。 

20. (1) 0; (2) $2\pi \mathrm{i}$ ; (3) $2\pi \mathrm{i}(1 - \mathrm{e}^{-2})$ 。 

21. (1) $\frac{1}{(1 + z^2)^2} = \sum_{n=0}^{+\infty} (-1)^n (n + 1) z^{2n} \quad (|z| < 1)$ ; 

$$
(2) \sin z ^ {2} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {z ^ {2 (2 n + 1)}}{(2 n + 1) !}.
$$

22. (1) $\frac{1}{z} = \sum_{n=0}^{+\infty} \frac{(-1)^n}{i^{n+1}}(z - i)^n = \sum_{n=0}^{+\infty} i^{n-1}(z - i)^n, (|z - i| < 1)$ ; 

$$
(2) \sin z = \sin 1 \cdot \left[ \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {(z - 1) ^ {2 n}}{(2 n) !} \right] + \cos 1 \cdot \left[ \sum_ {n = 0} ^ {+ \infty} (- 1) ^ {n} \frac {(z - 1) ^ {2 n + 1}}{(2 n + 1) !} \right];
$$

$$
(3) \ln (1 - z) = \sum_ {n = 0} ^ {+ \infty} \frac {- (z + 1) ^ {n + 1}}{(n + 1) 2 ^ {n + 1}};
$$

23. (1) $f(z) = -\sum_{n=0}^{+\infty}(z - 1)^{n-1}, (0 < |z - 1| < 1),$ 

$$
f (z) = \sum_ {n = 0} ^ {+ \infty} \frac {1}{(z - 1) ^ {n + 2}}, (1 <   | z - 1 | \leq + \infty);
$$

$$
f (z) = - \frac {1}{z ^ {2}} - 2 \sum_ {n = - 1} ^ {\infty} z ^ {n}, (0 <   | z | <   1), \tag {2}
$$

$$
f (z) = \frac {1}{z ^ {2}} + 2 \sum_ {n = 0} ^ {+ \infty} \frac {1}{z ^ {n + 3}}, (1 <   | z | \leq + \infty);
$$

$$
f (z) = \sum_ {m + n = 0} ^ {\infty} (\frac {1}{m !} + \frac {1}{n !}) z ^ {n + m}, (| z | <   1), \tag {3}
$$

$$
f (z) = - \sum_ {n = 0} ^ {+ \infty} \frac {\mathrm{e} (z - 1) ^ {n - 1}}{n !}, (0 <   | z - 1 | \leq + \infty) 。
$$

25. 因为0不是函数 $\tan \frac{1}{z}$ 的孤立奇点，所以其不能在圆环域 $0 < |z| < R$ 内展开为Laurent级数。

## 第二章

1. (1) $0, \pm i$ 为简单极点， $\infty$ 为可去奇点；(2) 2为简单极点， $1, \infty$ 为可去奇点；

(3) 0为二阶极点； $\infty$ 为无穷阶极点；(4) 0为本性奇点， $\infty$ 为简单极点；

2. (1) $z_{k} = \ln \sqrt{2} + \mathrm{i}\left(\frac{\pi}{4} + 2k\pi\right), k \in \mathbb{Z};$ (2) 3; (3) 0. 

3. (1) 0为非孤立奇点， $z_{k} = \frac{1}{k\pi} (k \in \mathbb{Z})$ 为简单极点；

(2) 0为3阶极点， $z = 2k\pi (k \in \mathbb{Z})$ 为简单极点；

(3) $z_{k} = k\pi + \frac{\pi}{2} (k \in \mathbb{Z})$ 为简单极点。

5. (1) $\operatorname{Res}[f(z), 2] = \frac{5}{3}$ , $\operatorname{Res}[f(z), -1] = \frac{1}{3}$ ; 

(2) $\operatorname{Res}[f(z), 1] = 4$ ; 

(3) $\operatorname{Res}[f(z), k\pi] = \frac{1}{k\pi \cos k\pi}, (0 \neq k \in \mathbb{Z}, \operatorname{Res}[f(z), 0] = 0;$ 

(4) $\operatorname{Res}[f(z), -1] = -\cos 1$ ; 

(5) $\operatorname{Res}[f(z), 0] = -1$ ; 

(6) $\operatorname{Res}[f(z), 0] = 0$ , $\operatorname{Res}[f(z), \mathrm{i}] = \frac{\mathrm{i}}{2}$ , $\operatorname{Res}[f(z), -\mathrm{i}] = -\frac{\mathrm{i}}{2}$ ; 

$$
\operatorname{Res} [ f (z), 0 ] = 0, \operatorname{Res} [ f (z), k \pi ] = \frac {1}{\cos k \pi}, (0 \neq k \in \mathbb {Z};
$$

(8) $\operatorname{Res}[f(z), \pm i] = \frac{e^{\pm i}}{\pm 2i}$ . 

6. (1) 为无穷阶级极点；(2) 为本性奇点；(3) 为简单极点。

7. (1) $2\pi \mathrm{i}$ ; (2) $10\pi \mathrm{i}$ ; (3) 0; (4) 0; (5) 0; (6) $2\pi \mathrm{i}$ ; (7) $\frac{\mathrm{e} - 5\mathrm{e}^{-3}}{8}\pi \mathrm{i}$ ; (8) $2\pi \mathrm{i}$ . 

8. (1) $\frac{2\sqrt{3}}{3}\pi$ ; (2) $\frac{2\sqrt{3}}{3}\pi$ ; (3) $\frac{\sqrt{2}}{4}\pi$ ; (4) $\frac{\sqrt{2}}{2}\pi$ ; (5) $\frac{\pi}{2}$ ; 

(6) $\pi \mathrm{e}^{-1}\cos 2$ ; (7) $\frac{\pi}{\mathrm{e}}$ ; (8) $\frac{(\mathrm{e} - 1)\pi}{\mathrm{e}}$ ; (9) $\frac{(3\mathrm{e}^2 - 1)\pi}{24\mathrm{e}^3}$ . 

## 第三章

1. $F(\omega) = \frac{1}{1 - \mathrm{j}\omega}$ 

2. $F(\omega) = \frac{4(\sin\omega - \omega\cos\omega)}{\omega^3}$ 。 

3. $F(\omega) = \frac{2}{\omega}\sin \omega$ 

4. $F(\omega) = \frac{2\mathrm{j}\sin\omega\pi}{\omega^2 - 1}$ 

5. (1) $f(t) = \left\{ \begin{array}{ll} 0, & t < 0 \\ \mathrm{e}^{-3t} - \mathrm{e}^{-5t}, & t \geq 0 \end{array} \right.$ ; 

(2) $f(t) = \left\{ \begin{array}{ll}\frac{1}{3}\mathrm{e}^t, & t <   0\\ \frac{1}{3}\mathrm{e}^{-2t}, & t\geq 0 \end{array} \right.$ 

6. $f(t) = \cos \omega_0 t$ 。 

8. (1) $\mathrm{j}F^{\prime}(\omega)$ ; (2) $\mathrm{je}^{-\mathrm{j}\omega}F^{\prime}(-\omega)$ ; (3) $\frac{\mathrm{j}}{4} F^{\prime}(\frac{\omega}{2})$ ; (4) $\frac{1}{2}\mathrm{e}^{-\mathrm{j}\omega}F(\frac{\omega}{2})$ ; (5) $-\omega F^{\prime}(\omega)$ . 

9. $f(t)*g(t) = \left\{ \begin{array}{ll}0, & t <   2\\ \mathrm{e}^{-1} - \mathrm{e}^{1 - t}, & t\geq 2 \end{array} \right.$ 

10. $f(t)*g(t) = \left\{ \begin{array}{ll}0, & t <   0\\ \frac{\mathrm{e}^{-at} + (a\sin t - \cos t)}{1 + a^2}, & t\geq 0 \end{array} \right.$ 

11. $F(\omega) = \frac{\beta + \mathrm{j}\omega_0}{(\beta + \mathrm{j}\omega)^2 + \omega_0^2}$ 

12. $F(\omega) = \frac{\omega_0}{\omega_0^2 - \omega^2} + \frac{\pi}{2j} [\delta (\omega - \omega_0) - \delta (\omega + \omega_0)]$ 。 

13. (1) $f(t) = \left\{ \begin{array}{ll} 0, & t < 0 \\ \mathrm{e}^{-t}, & t \geq 0 \end{array} \right.$ ; 

$$
(2) \left\{ \begin{array}{l l} \frac {1}{3} (\mathrm{e} ^ {2 t} - \mathrm{e} ^ {t}), & t <   0 \\ \frac {1}{3} (\mathrm{e} ^ {- t} - \mathrm{e} ^ {- 2 t}), & t \geq 0 \end{array} ; \right. \tag {2}
$$

$$
(3) \sqrt {2 \pi} \left(1 - \frac {t ^ {2}}{2}\right) \mathrm{e} ^ {- \frac {t ^ {2}}{2}} 。
$$

14. (1) $u(x,t) = \frac{\mathrm{e}^{At}}{2a\sqrt{\pi t}}\mathrm{e}^{-\frac{x^2}{4a^2t}}$ ; (2) $u(x,t) = t\sin x$ ; 

(3) $u(x,t) = \frac{2}{\pi}\int_0^{+\infty}\frac{1 - \cos\omega}{\omega}\sin (\omega x)\mathrm{e}^{-\omega^2 t}\mathrm{d}\omega .$ 

## 第四章

1. (1) $F(s) = \frac{3}{s^2} + \frac{2}{s^3}$ ; (2) $F(s) = \frac{1}{s} - \frac{1}{s - 1}$ ; (3) $F(s) = \frac{10 - 3s}{s^2 + 4}$ ; 

(4) $F(s) = \frac{4(s + 3)}{[(s + 3)^2 + 4]^2}$ ; (5) $F(s) = \frac{n!}{(s - a)^{n+1}}$ ; (6) $F(s) = \frac{s^2 - a^2}{(s^2 + a^2)^2}$ . 

2. (1) $\ln 2$ ; (2) $\frac{\ln 5}{4}$ ; (3) $\frac{\pi}{2}$ . 

3. (1) $\frac{\sin(at)}{a}$ ; (2) $\frac{ae^{at} - be^{bt}}{a - b}$ ; (3) $\frac{e^{at} - e^{-at}}{2a}$ ; 

(4) $\frac{\mathrm{e}^t - \mathrm{e}^{-t} - 2t}{2}$ ; (5) $\delta(t) - 2\mathrm{e}^{-2t}$ ; (6) $-\frac{\mathrm{e}^t + \mathrm{e}^{-t} - 2}{t}$ . 

4. $\mathcal{L}[f(t)] = \frac{s + \beta}{s_0^2 + (s + \beta)^2}$ 

5. $f(t)*g(t) = \left\{ \begin{array}{ll}0, & t <   0\\ \frac{\mathrm{e}^{-at} + (a\sin t - \cos t)}{1 + a^2}, & t\geq 0 \end{array} \right.$ 

6. (1) $t$ ; (2) $\frac{t^3}{6}$ ; (3) $\frac{t}{2} \sin t$ ; (4) $\mathrm{e}^t - t - 1$ ; (5) $\left\{ \begin{array}{ll}0, & t < 2\\ f(t - 2), & t \geq 0 \end{array} \right.$ . 

7. (1) $y(t) = t\mathrm{e}^t\sin t$ ; (2) $y(t) = 2t\mathrm{e}^{t - 1}$ ; (3) $y(t) = \frac{\sin t}{t}$ ; (4) $y(t) = 5\mathrm{e}^{-t}$ . 

8. (1) $\left\{ \begin{array}{l} x(t) = \mathrm{e}^{t} \\ y(t) = \mathrm{e}^{t} \end{array} \right.$ 

$$
\left\{ \begin{array}{l} y (t) = - \frac {7}{5} \mathrm{e} ^ {t} + \frac {1}{2} (5 + t - t ^ {2}) - \frac {1}{2 0} (\sin 2 t + 2 \cos 2 t) \\ z (t) = \frac {2 1}{5} \mathrm{e} ^ {t} + 2 t - \frac {1}{5} (2 \sin 2 t - \cos 2 t) \end{array} \right. \tag {2}
$$

$$
\left\{ \begin{array}{l} y (t) = J _ {0} (t) \\ z (t) = - J _ {1} (t) - \mathrm{e} ^ {- t} \end{array} \right.
$$

$$
(4) \left\{ \begin{array}{l} x (t) = 3 + \frac {1}{4} \mathrm{e} ^ {- t} - \frac {1 3}{4} \mathrm{e} ^ {t} + \frac {5}{2} t \mathrm{e} ^ {t} \\ y (t) = - \frac {1}{4} \mathrm{e} ^ {- t} - \frac {3 1}{4} \mathrm{e} ^ {t} - \frac {1 5}{2} t \mathrm{e} ^ {t} \end{array} \right.
$$

9. (1) $y(t) = a(t + \frac{1}{6} t^3)$ ; (2) $y(t) = (1 - t)\mathrm{e}^{-t}$ ; (3) $y(t) = \pm 4\sqrt{\frac{t}{\pi}}\mathrm{e}^{-t}$ . 

10. $i(t) = \frac{E}{\omega L}\sin (\omega t)\mathrm{e}^{-at}$ ，且当 $R = 2\sqrt{\frac{L}{C}}$ ，即处于临界状态时， $i(t) = \frac{E}{L} te^{-at}$ 。

11. (1) $u(x,t) = \begin{cases} t^2, & t \leq \frac{x}{a} \\ \frac{x}{a^2} (2at - x), & t > \frac{x}{a} \end{cases}$ ; 

$$
u (x, t) = \frac {1}{a} \int_ {0} ^ {x} f (\tau) \sin (a \tau - a x) \mathrm{d} \tau ;
$$

$$
u (x, t) = \frac {x ^ {3} y ^ {3}}{6} + x ^ {2} + 3 y 。
$$

## 第五章

2. $X(k) = \{21, -3 + 5.1962j, -3 + 1.7321j, -3, -3 - 1.7321j, -3 - 5.1962i\}$ 

3. $X(k) = \{1.9688, 0.9844 - 0.5683j, 0.7031 - 0.2436j, 0.6563,$ $0.7031 + 0.2436j, 0.9844 + 0.5683j\}$ 。 

4. (1) $X(k) = 1, k = 0,1,2,\dots ,N - 1;$ 

(2) $X(k) = \sum_{n\text{是偶数}} W_N^{nk} - \sum_{n\text{是奇数}} W_N^{nk}$ . 

5. 图形略。 $y(n)=[-1,-3,-6,-10,-10,-8,-4]$ ,

$\mathrm{DFT}[y(n)] = [-42, 15.7702 - 2.7317j, 0.7014 - 0.1072j, 1.0283 + 1.1298j,$ $1.0283 - 1.1298j, 0.7014 + 0.1072j, 15.7702 + 2.7317j]$ 。 

6. (1) $\mathcal{Z}[x(n - 1)] = z^{-1}X(z), |z| < a$ ; (2) $\mathcal{Z}[x(-n)] = X\left(\frac{1}{z}\right), |z| > a$ ; 

(3) $\mathcal{Z}[2^n x(n)] = X\left(\frac{z}{2}\right), |z| < 2a$ ; (4) $\mathcal{Z}[x^*(-n)] = X^*(\frac{1}{z^*}), |z| > a$ ; 

(5) $\mathcal{Z}[x(n - 1)] = \frac{1}{2} [X(z) + X^{*}(z^{*})], |z| < a$ 。 

$$
X (z) = \frac {z}{z - b}, | z | <   | b | 。
$$

8. $X(z) = \frac{z}{z - b} +\frac{z}{z - a},|a| <   |z| <   |b|$ 

9. (1) $x(n) = \begin{cases} \frac{1}{15} 4^{-n}, & n \geq 0 \\ \frac{1}{15} 4^{n+2}, & n \leq 1 \end{cases}$ ; (2) $x(n) = \begin{cases} 2^{n+1} - 3^{n+1}, & n \geq -1 \\ 0, & n \leq -2 \end{cases}$ ; 

(3) $x(n) = n3^{n}u(n - 1)$ 。 

10. $a_{n} = a_{n - 1} + 2(n - 1), a_{0} = 0, a_{1} = 2;$ 由此推出 $a_{n} = n^{2} - n + 2$ 。

11. $a_{n} = n + 1$ 

## 附录一 Fourier变换简表

<table><tr><td>序号</td><td>时域信号<eq>f(t)</eq></td><td>频谱<eq>F(\omega)</eq></td></tr><tr><td>1</td><td>矩形脉冲信号<eq>(\delta&gt;0)</eq><eq>f(t)=\left\{\begin{array}{l}E, |t|\leq\delta \\ 0, |t|&gt;\delta\end{array}\right.</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/7e4f7bad22d67a4679b2cceb5abc5a2947d07a53887fe6c112c3f8c392e42cfa.jpg"/></td><td><eq>F(\omega)=2E\frac{\sin\delta\omega}{\omega}</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/66d8f377ad7e8e79bd7c72ed79aef155d477da8c897ecc5f73a398ea5da182e4.jpg"/></td></tr><tr><td>2</td><td>单边指数衰减信号<eq>(\beta&gt;0)</eq><eq>f(t)=\left\{\begin{array}{l}0, t&lt;0 \\ e^{-\beta t}, t\geq0\end{array}\right.</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/f8eb4780cb5a59779ff79466c9a2960ae97566b057b6f2285c5a814ae99f854a.jpg"/></td><td><eq>F(\omega)=\frac{1}{\beta+j\omega}</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/565c9cd98f8995842cd92fe3e69b0eed822adecb649293ac4d3b5ad9192ead2c.jpg"/></td></tr><tr><td>3</td><td>钟形信号<eq>(A&gt;0,\beta&gt;0)</eq><eq>f(t)=Ae^{-\beta t^{2}}</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/132ad0219a901e9bc9496ecb14b135faffffcaa51d5df5221f93283c39845160.jpg"/></td><td><eq>F(\omega)=A\sqrt{\frac{\pi}{\beta}}\cdot e^{-\frac{\omega^{2}}{4\beta}}</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/235382739e47c7f41e055f707064f32338523c6267ef316cca38ed87a5a36752.jpg"/></td></tr><tr><td>4</td><td>单位阶跃函数:<eq>f(t)=u(t)</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/bb80b905b926858d9830deda508f21d2ae5b24eccc8d0fd1411f1db8eb9d040a.jpg"/></td><td><eq>F(\omega)=\frac{1}{j\omega}+\pi\delta(\omega)</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/16ffca941e4ff15de306f28b15347aef6933d28e2d680294d8ed23c3755de34d.jpg"/></td></tr><tr><td>5</td><td>单位脉冲信号:<eq>f(t)=\delta(t)</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/e463f6ecc691f6654fa716785aef4af79bc14326916098c04ab54f96d95fc6d4.jpg"/></td><td><eq>F(\omega)=1</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/21ef291f446d275311475e36a13d3c0ea90cca36b0e981547553d61d35fd77f2.jpg"/></td></tr><tr><td>6</td><td>三角形脉冲信号(<eq>\delta&gt;0</eq>)<eq>f(t)=\left\{\begin{array}{l}\frac{A}{\delta}(\delta+t),\quad-\delta\leq t&lt;0\\\frac{A}{\delta}(\delta-t),\quad0\leq t\leq\delta\end{array}\right.</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/b00072fea9bf70c44677c3d713911a34f6d7fbd9cc96dc3cd695f04c9428f867.jpg"/></td><td><eq>F(\omega)=\frac{2A}{\delta\omega^{2}}(1-\cos\omega\delta)</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/bca515cc11db4f1da06094fb46d6658128e328ae79d94441c8f1d79f0d1e284d.jpg"/></td></tr><tr><td>7</td><td>矩形射频脉冲信号(<eq>\delta&gt;0</eq>)<eq>f(t)=\left\{\begin{array}{l}E\cos\omega_{0}t, \quad|t|\leq\delta\\0,\quad|t|&gt;\delta\end{array}\right.</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/bf452a07a0edc620c8e55425f50dee4829dca529941db37ebf29b18f92fe87d2.jpg"/></td><td><eq>E\delta\left[\frac{\sin(\omega-\omega_{0})\delta}{(\omega-\omega_{0})\delta}+\frac{\sin(\omega+\omega_{0})\delta}{(\omega+\omega_{0})\delta}\right]</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/09b5788df53af8082ad0c3f7c9e1b9b93da1c8b6550fa064feadfa9bd3f7567a.jpg"/></td></tr><tr><td>8</td><td>Fourier核:<eq>f(t)=\frac{\sin\omega_{0}t}{\pi t}</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/056d2db399132e774c99d70bb739beca712ee22abbf3a7544877d10a88bcaafb.jpg"/></td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/8d57608772ce6e280ce9569be4f10d4f2e4795cb0c8f34889904b7d664ac460a.jpg"/><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/ed5a0351d088b5e02e2474f3f82efbacb03fd7e35eb021af52184204aee02385.jpg"/></td></tr><tr><td>9</td><td><eq>f(t)=\cos\omega_{0}t</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/8ba6bd2b1d7b361aa4e9a1a3c5adc65915f0cb07097384cb97e3b9d6581a9bb0.jpg"/></td><td><eq>F(\omega)=\pi[\delta(\omega+\omega_{0})+\delta(\omega-\omega_{0})]</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/5313ca385f6bbaca63bdb85660981f5a8c716e1ce98ad25dc446cdf83c9a270f.jpg"/></td></tr><tr><td>10</td><td><eq>f(t)=\sin\omega_0t</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/c224c38b165f080e674c25f83c86c18cae4b149a927c1471389e08ea06cb2c5b.jpg"/></td><td><eq>F(\omega)=\pi j[\delta(\omega+\omega_0)-\delta(\omega-\omega_0)]</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/e5dd11a557410f02cf9b6b8f8aaefc04d5b2cc20536008cdb34762d71afb0ee4.jpg"/></td></tr><tr><td>11</td><td><eq>T</eq>周期性脉冲信号<eq>f(t)=\sum_{n=-\infty}^{+\infty}\delta(t-nT)</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/25428e746e819324088955ed7596ff1c25f314192fea20f18ba582f97f815866.jpg"/></td><td><eq>F(\omega)=\frac{2\pi}{T}\sum_{n=-\infty}^{+\infty}\delta(\omega-\frac{2n\pi}{T})</eq><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/c9606636fe8081f2f6bd2e683d0175396ea64127940aaa3de12ad648765f4285.jpg"/></td></tr><tr><td>12</td><td><eq>u(t-t_0)</eq></td><td><eq>\frac{1}{j\omega}e^{-j\omega t_0}+\pi\delta(\omega)</eq></td></tr><tr><td>13</td><td><eq>u(t)\cdot t</eq></td><td><eq>\frac{n!}{(j\omega)^2}+\pi j^n\delta'( \omega )</eq></td></tr><tr><td>14</td><td><eq>u(t)\cdot t^n</eq></td><td><eq>\frac{n!}{(j\omega)^{n+1}}+\pi j\delta^{(n)}(\omega)</eq></td></tr><tr><td>15</td><td><eq>u(t)\cdot\sin\omega_0t</eq></td><td><eq>\frac{-\omega_0}{(\omega^2-\omega_0^2)}+\frac{\pi}{2j}[\delta(\omega-\omega_0)-\delta(\omega+\omega_0)]</eq></td></tr><tr><td>16</td><td><eq>u(t)\cdot\cos\omega_0t</eq></td><td><eq>\frac{-j\omega}{(\omega^2-\omega_0^2)}+\frac{\pi}{2}[\delta(\omega-\omega_0)+\delta(\omega+\omega_0)]</eq></td></tr><tr><td>17</td><td><eq>u(t)\cdot e^{j\omega_0t}</eq></td><td><eq>\frac{1}{j(\omega-\omega_0)}+\pi\delta(\omega-\omega_0)</eq></td></tr><tr><td>18</td><td><eq>u(t-t_0)\cdot e^{j\omega_0t}</eq></td><td><eq>\frac{1}{j(\omega-\omega_0)}e^{-j(\omega-\omega_0)t_0}+\pi\delta(\omega-\omega_0)</eq></td></tr><tr><td>19</td><td><eq>u(t)\cdot e^{j\omega_0t}t^n</eq></td><td><eq>\frac{n!}{[j(\omega-\omega_0)]^{n+1}}+\pi j^n\delta^{(n)}(\omega-\omega_0)</eq></td></tr><tr><td>20</td><td><eq>e^{z|t|}, Re(z)&lt;0</eq></td><td><eq>\frac{-2z}{\omega^2+z^2}</eq></td></tr><tr><td>21</td><td><eq>\delta(t-t_0)</eq></td><td><eq>e^{-j\omega t_0}</eq></td></tr><tr><td>22</td><td><eq>\delta'(t)</eq></td><td><eq>j\omega</eq></td></tr><tr><td>23</td><td><eq>\delta^{(n)}(t)</eq></td><td><eq>(j\omega)^n</eq></td></tr><tr><td>24</td><td><eq>\delta^{(n)}(t-t_0)</eq></td><td><eq>(j\omega)^ne^{-j\omega t_0}</eq></td></tr><tr><td>序号</td><td>时域信号f(t)</td><td>频谱F(ω)</td></tr><tr><td>25</td><td>1</td><td>2πδ(ω)</td></tr><tr><td>26</td><td>t</td><td>2πjδ'(ω)</td></tr><tr><td>27</td><td>tn</td><td>2πjnδ(n)(ω)</td></tr><tr><td>28</td><td>ejω0t</td><td>2πδ(ω-ω0)</td></tr><tr><td>29</td><td>tnejω0t</td><td>2πjnδ(n)(ω-ω0)</td></tr><tr><td>30</td><td><eq>\frac{1}{t^2+z^2}</eq>, Re(z)&lt;0</td><td><eq>-\frac{\pi}{z}e^{z|\omega|}</eq></td></tr><tr><td>31</td><td><eq>\frac{t}{(t^2+z^2)^2}</eq>, Re(z)&lt;0</td><td><eq>\frac{j\omega\pi}{2z}e^{z|\omega|}</eq></td></tr><tr><td>32</td><td><eq>\frac{e^{j\omega_0t}}{t^2+z^2}</eq>, Re(z)&lt;0</td><td><eq>-\frac{\pi}{z}e^{z|\omega-\omega_0|}</eq></td></tr><tr><td>33</td><td><eq>\frac{\cos\omega_0t}{t^2+z^2}</eq>, Re(z)&lt;0</td><td><eq>-\frac{\pi}{2z}\left[e^{z|\omega-\omega_0|}+e^{z|\omega+\omega_0|}\right]</eq></td></tr><tr><td>34</td><td><eq>\frac{\sin\omega_0t}{t^2+z^2}</eq>, Re(z)&lt;0</td><td><eq>-\frac{\pi}{2zj}\left[e^{z|\omega-\omega_0|}-e^{z|\omega+\omega_0|}\right]</eq></td></tr><tr><td>35</td><td><eq>\frac{\sinh\omega_0t}{\sinh\pi t}</eq>, -π&lt;ω0&lt;π</td><td><eq>\frac{\sin\omega_0}{\cosh\omega+\cos\omega_0}</eq></td></tr><tr><td>36</td><td><eq>\frac{\sinh\omega_0t}{\cosh\pi t}</eq>, -π&lt;ω0&lt;π</td><td><eq>-2j\frac{\sin\frac{\omega_0}{2}\sinh\frac{\omega}{2}}{\cosh\omega+\cos\omega_0}</eq></td></tr><tr><td>37</td><td><eq>\frac{\cosh\omega_0t}{\cosh\pi t}</eq>, -π&lt;ω0&lt;π</td><td><eq>2\frac{\cos\frac{\omega_0}{2}\cosh\frac{\omega}{2}}{\cosh\omega+\cos\omega_0}</eq></td></tr><tr><td>38</td><td><eq>\frac{1}{\cosh\omega_0t}</eq></td><td><eq>\frac{\pi}{\omega_0\cosh\frac{\pi\omega}{2\omega_0}}</eq></td></tr><tr><td>39</td><td>sin ω0t2</td><td><eq>\sqrt{\frac{\pi}{\omega_0}}\cos\left(\frac{\omega^2}{4\omega_0}+\frac{\pi}{4}\right)</eq></td></tr><tr><td>40</td><td>cos ω0t2</td><td><eq>\sqrt{\frac{\pi}{\omega_0}}\cos\left(\frac{\omega^2}{4\omega_0}-\frac{\pi}{4}\right)</eq></td></tr><tr><td>41</td><td><eq>\frac{\sin\omega_0t}{t}</eq></td><td>F(ω)= <eq>\begin{cases} \pi, &amp; |\omega|\leq\omega_0 \\ 0, &amp; |\omega|&gt;\omega_0 \end{cases}</eq></td></tr><tr><td>42</td><td><eq>\frac{\sin^2\omega_0t}{t^2}</eq></td><td>F(ω)= <eq>\begin{cases} \pi\left(a-\frac{|\omega|}{2}\right), &amp; |\omega|\leq2\omega_0 \\ 0, &amp; |\omega|&gt;2\omega_0 \end{cases}</eq></td></tr><tr><td>43</td><td><eq>\frac{\sin\omega_0t}{\sqrt{|t|}}</eq></td><td>j<eq>\sqrt{\frac{\pi}{2}}\left(\frac{1}{\sqrt{|\omega+\omega_0|}}-\frac{1}{\sqrt{|\omega-\omega_0|}}\right)</eq></td></tr><tr><td>44</td><td><eq>\frac{\cos\omega_0t}{\sqrt{|t|}}</eq></td><td><eq>\sqrt{\frac{\pi}{2}}\left(\frac{1}{\sqrt{|\omega+\omega_0|}}+\frac{1}{\sqrt{|\omega-\omega_0|}}\right)</eq></td></tr><tr><td>45</td><td><eq>\frac{1}{\sqrt{|t|}}</eq></td><td><eq>\sqrt{\frac{2\pi}{|\omega|}}</eq></td></tr><tr><td>46</td><td>sgn(t)</td><td><eq>\frac{2}{j\omega}</eq></td></tr><tr><td>47</td><td><eq>e^{-zt^2}, Re(z)&gt;0</eq></td><td><eq>\sqrt{\frac{\pi}{2}}e^{-\frac{\omega^2}{4z}}</eq></td></tr><tr><td>48</td><td>|t|</td><td><eq>-\frac{2}{\omega^2}</eq></td></tr><tr><td>49</td><td><eq>\frac{1}{|t|}</eq></td><td><eq>\frac{\sqrt{2\pi}}{|\omega|}</eq></td></tr></table>

## 附录二 Laplace变换简表

<table><tr><td>序号</td><td>时域信号f(t)</td><td>频谱F(s)</td></tr><tr><td>1</td><td>1</td><td>s-1</td></tr><tr><td>2</td><td>eat</td><td>(s-a)-1</td></tr><tr><td>3</td><td>tm, m &gt; -1</td><td>m! /sm+1</td></tr><tr><td>4</td><td>tmeat, m &gt; -1</td><td>m!/(s-a)m+1</td></tr><tr><td>5</td><td>sin at</td><td>a/s2+a2</td></tr><tr><td>6</td><td>cos at</td><td>s/s2+a2</td></tr><tr><td>7</td><td>sinh at</td><td>a/s2-a2</td></tr><tr><td>8</td><td>cosh at</td><td>s/s2-a2</td></tr><tr><td>9</td><td>t sin at</td><td>2as/(s2+a2)2</td></tr><tr><td>10</td><td>t cos at</td><td>s2-a2/(s2+a2)2</td></tr><tr><td>11</td><td>t sinh at</td><td>2as/(s2-a2)2</td></tr><tr><td>12</td><td>t cosh at</td><td>s2+a2/(s2-a2)2</td></tr><tr><td>13</td><td>tm sin at, m &gt; -1</td><td>m! [(s+ja)m+1-(s-ja)m+1]/2j(s2+a2)m+1</td></tr><tr><td>14</td><td>tm cos at, m &gt; -1</td><td>m! [(s+ja)m+1+(s-ja)m+1]/2(s2+a2)m+1</td></tr><tr><td>15</td><td>e-bt sin at</td><td>a/(s+b)2+a2</td></tr><tr><td>16</td><td>e-bt cos at</td><td>s+b/(s+b)2+a2</td></tr><tr><td>17</td><td>sin at sin bt</td><td>2abs/[s2+(a+b)2]·[s2+(a-b)2]</td></tr><tr><td>18</td><td>sin2t</td><td>1/2(1/s-s/s2+4)</td></tr><tr><td>19</td><td>cos2t</td><td>1/2(1/s+s/s2+4)</td></tr><tr><td>20</td><td><eq>e^{-bt} \sin(at + c)</eq></td><td><eq>\frac{(s + b)\sin c + a\cos c}{(s + b)^{2} + a^{2}}</eq></td></tr><tr><td>21</td><td><eq>e^{at} - e^{bt}</eq></td><td><eq>\frac{a - b}{(s - a)(s - b)}</eq></td></tr><tr><td>22</td><td><eq>ae^{at} - be^{bt}</eq></td><td><eq>\frac{(a - b)s}{(s - a)(s - b)}</eq></td></tr><tr><td>23</td><td><eq>\frac{\sin at}{a} - \frac{\sin bt}{b}</eq></td><td><eq>\frac{b^{2} - a^{2}}{(s^{2} + a^{2})(s^{2} + b^{2})}</eq></td></tr><tr><td>24</td><td><eq>\frac{\cos at}{a} - \frac{\cos bt}{b}</eq></td><td><eq>\frac{(b^{2} - a^{2})s}{(s^{2} + a^{2})(s^{2} + b^{2})}</eq></td></tr><tr><td>25</td><td><eq>\frac{1 - \cos at}{a^{2}}</eq></td><td><eq>\frac{1}{s(s^{2} + a^{2})}</eq></td></tr><tr><td>26</td><td><eq>\frac{at - \sin at}{a^{3}}</eq></td><td><eq>\frac{1}{s^{2}(s^{2} + a^{2})}</eq></td></tr><tr><td>27</td><td><eq>\frac{\cos at - 1}{a^{4}} + \frac{t^{2}}{2a^{2}}</eq></td><td><eq>\frac{1}{s^{3}(s^{2} + a^{2})}</eq></td></tr><tr><td>28</td><td><eq>\frac{\cosh at - 1}{a^{4}} - \frac{t^{2}}{2a^{2}}</eq></td><td><eq>\frac{1}{s^{3}(s^{2} - a^{2})}</eq></td></tr><tr><td>29</td><td><eq>\frac{\sin at - at \cos at}{2a^{3}}</eq></td><td><eq>\frac{1}{(s^{2} + a^{2})^{2}}</eq></td></tr><tr><td>30</td><td><eq>\frac{\sin at + at \cos at}{2a}</eq></td><td><eq>\frac{s^{2}}{(s^{2} + a^{2})^{2}}</eq></td></tr><tr><td>31</td><td><eq>\frac{1 - \cos at}{a^{4}} - \frac{t \sin at}{2a^{3}}</eq></td><td><eq>\frac{1}{s(s^{2} + a^{2})^{2}}</eq></td></tr><tr><td>32</td><td><eq>(1 - at)e^{-at}</eq></td><td><eq>\frac{s}{(s + a)^{2}}</eq></td></tr><tr><td>33</td><td><eq>\frac{1}{2}t(2 - at)e^{-at}</eq></td><td><eq>\frac{s}{(s + a)^{3}}</eq></td></tr><tr><td>34</td><td><eq>\frac{1}{a}(1 - e^{-at})</eq></td><td><eq>\frac{1}{s(s + a)}</eq></td></tr><tr><td>35</td><td><eq>\frac{1}{ab} + \frac{1}{b - 1}\left(\frac{e^{-bt}}{b} - \frac{e^{-at}}{a}\right)</eq></td><td><eq>\frac{1}{s(s + a)(s + b)}</eq></td></tr><tr><td>36</td><td><eq>\frac{e^{-at}}{(b - a)(c - a)} + \frac{e^{-bt}}{(a - b)(c - b)} + \frac{e^{-ct}}{(b - c)(a - c)}</eq></td><td><eq>\frac{1}{(s + a)(s + b)(s + c)}</eq></td></tr><tr><td>37</td><td><eq>\frac{ae^{-at}}{(b - a)(c - a)} + \frac{be^{-bt}}{(a - b)(c - b)} + \frac{ce^{-ct}}{(b - c)(a - c)}</eq></td><td><eq>\frac{s}{(s + a)(s + b)(s + c)}</eq></td></tr><tr><td>38</td><td><eq>\frac{a^{2}e^{-at}}{(b - a)(c - a)} + \frac{b^{2}e^{-bt}}{(a - b)(c - b)} + \frac{c^{2}e^{-ct}}{(b - c)(a - c)}</eq></td><td><eq>\frac{s^{2}}{(s + a)(s + b)(s + c)}</eq></td></tr><tr><td>39</td><td><eq>\frac{e^{-at} - e^{-bt}[1 - (a - b)t]}{(a - b)^{2}}</eq></td><td><eq>\frac{1}{(s + a)(s + b)^{2}}</eq></td></tr><tr><td>40</td><td><eq>\frac{[a - b(a - b)t]e^{-bt} - ae^{-at}}{(a - b)^2}</eq></td><td><eq>\frac{s}{(s + a)(s + b)^2}</eq></td></tr><tr><td>41</td><td><eq>e^{-at} - e^{\frac{a}{2}t}\left(\cos\frac{\sqrt{3}at}{2} - \sqrt{3}\sin\frac{\sqrt{3}at}{2}\right)</eq></td><td><eq>\frac{3a^2}{s^3 + a^3}</eq></td></tr><tr><td>42</td><td><eq>\sin at \cosh at - \cos at \sinh at</eq></td><td><eq>\frac{4a^3}{s^4 + 4a^4}</eq></td></tr><tr><td>43</td><td><eq>\frac{\sin at \sinh at}{2a^2}</eq></td><td><eq>\frac{s}{s^4 + 4a^4}</eq></td></tr><tr><td>44</td><td><eq>\frac{\sinh at - \sin at}{2a^3}</eq></td><td><eq>\frac{1}{s^4 - a^4}</eq></td></tr><tr><td>45</td><td><eq>\frac{\cosh at - \cos at}{2a^3}</eq></td><td><eq>\frac{s}{s^4 - a^4}</eq></td></tr><tr><td>46</td><td><eq>\frac{1}{\sqrt{\pi t}}</eq></td><td><eq>\frac{1}{\sqrt{s}}</eq></td></tr><tr><td>47</td><td><eq>2\sqrt{\frac{t}{\pi}}</eq></td><td><eq>\frac{1}{s\sqrt{s}}</eq></td></tr><tr><td>48</td><td><eq>\frac{e^{at}}{\sqrt{\pi t}}(1 + 2at)</eq></td><td><eq>\frac{s}{(s - a)\sqrt{s - a}}</eq></td></tr><tr><td>49</td><td><eq>\frac{e^{bt} - e^{at}}{2\sqrt{\pi t^3}}</eq></td><td><eq>\sqrt{s - a} - \sqrt{s - b}</eq></td></tr><tr><td>50</td><td><eq>\frac{\cos\sqrt{at}}{\sqrt{\pi t}}</eq></td><td><eq>\frac{1}{\sqrt{s}}e^{-a/s}</eq></td></tr><tr><td>51</td><td><eq>\frac{\cosh 2\sqrt{at}}{\sqrt{\pi t}}</eq></td><td><eq>\frac{1}{\sqrt{s}}e^{a/s}</eq></td></tr><tr><td>52</td><td><eq>\frac{\sin 2\sqrt{at}}{\sqrt{\pi t}}</eq></td><td><eq>\frac{1}{s\sqrt{s}}e^{-a/s}</eq></td></tr><tr><td>53</td><td><eq>\frac{\sinh 2\sqrt{at}}{\sqrt{\pi t}}</eq></td><td><eq>\frac{1}{s\sqrt{s}}e^{a/s}</eq></td></tr><tr><td>54</td><td><eq>\frac{e^{at} - e^{bt}}{t}</eq></td><td><eq>\ln \frac{s - b}{s - a}</eq></td></tr><tr><td>55</td><td><eq>\frac{2\sinh at}{t}</eq></td><td><eq>\ln \frac{s + a}{s - a} = 2\arctanh \frac{a}{s}</eq></td></tr><tr><td>56</td><td><eq>\frac{2(1 - \cos at)}{t}</eq></td><td><eq>\ln \frac{s^2 + a^2}{s^2}</eq></td></tr><tr><td>57</td><td><eq>\frac{2(1 - \cosh at)}{t}</eq></td><td><eq>\ln \frac{s^2 - a^2}{s^2}</eq></td></tr><tr><td>58</td><td><eq>\frac{\sin at}{t}</eq></td><td><eq>\arctan \frac{a}{s}</eq></td></tr><tr><td>59</td><td><eq>\frac{\cosh at - \cos bt}{t}</eq></td><td><eq>\ln \sqrt{\frac{s^2 + b^2}{s^2 - a^2}}</eq></td></tr><tr><td>60</td><td>sin(2a√t)/πt</td><td>erf(a/√s)</td></tr><tr><td>61</td><td>e-2a√t/√πt</td><td>1/sea2/serfc(a/√s)</td></tr><tr><td>62</td><td>e-2√at/√πt</td><td>1/sea/serfc(√a/s)</td></tr><tr><td>63</td><td>1/√π(t+a)</td><td>1/sea erfc(√as)</td></tr><tr><td>64</td><td>1/√a·erf(√at)</td><td>1/s√s+a</td></tr><tr><td>65</td><td>eat/√a·erf(√at)</td><td>1/(s-a)/√s</td></tr><tr><td>66</td><td>u(t)</td><td>s-1</td></tr><tr><td>67</td><td>tu(t)</td><td>s-2</td></tr><tr><td>68</td><td>tmu(t), m &gt; -1</td><td>m!/sm+1</td></tr><tr><td>69</td><td>δ(t)</td><td>1</td></tr><tr><td>70</td><td>δ(n)(t)</td><td>sn</td></tr><tr><td>71</td><td>sgn(t)</td><td>s-1</td></tr><tr><td>72</td><td>J0(at)</td><td>1/√s2+a2</td></tr><tr><td>73</td><td>I0(at)</td><td>1/√s2-a2</td></tr><tr><td>74</td><td>J0(2√at)</td><td>1/s e-a/s</td></tr><tr><td>75</td><td>e-btI0(at)</td><td>1/√(s+b)2-a2</td></tr><tr><td>76</td><td>tJ0(at)</td><td>s/(s2+a2)3/2</td></tr><tr><td>77</td><td>tI0(at)</td><td>s/(s2-a2)3/2</td></tr><tr><td>78</td><td>1/at J1(at)</td><td>1/s + √s2+a2</td></tr><tr><td>79</td><td>J1(at)</td><td>1/a(1-s/√s2+a2)</td></tr><tr><td>80</td><td>Jn(t)</td><td>1/√s2+1(√s2+1-s)n</td></tr><tr><td>81</td><td><eq>t^{\frac{n}{2}}J_n(2\sqrt{t})</eq></td><td><eq>\frac{1}{s^{n+1}}e^{-1/s}</eq></td></tr><tr><td>82</td><td><eq>\frac{1}{t}J_n(at)</eq></td><td><eq>\frac{1}{na^n}(\sqrt{s^2+1}-s)^n</eq></td></tr><tr><td>83</td><td><eq>\int_t^{+\infty}\frac{I_0(t)}{t}dt</eq></td><td><eq>\frac{1}{s}\ln(\sqrt{s^2+1}+s)</eq></td></tr><tr><td>84</td><td><eq>\text{si}(t)=\int_0^t\frac{\sin\tau}{\tau}d\tau</eq></td><td><eq>\frac{1}{s}\text{arccots}</eq></td></tr><tr><td>85</td><td><eq>\text{ci}(t)=\int_{-\infty}^t\frac{\cos\tau}{\tau}d\tau</eq></td><td><eq>\frac{1}{s}\ln\frac{1}{\sqrt{s^2+1}}</eq></td></tr></table>

符号说明：

$$
\operatorname{erf} (x) = \frac {2}{\sqrt {\pi}} \int_ {0} ^ {x} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t, \quad \operatorname{erfc} (x) = 1 - \operatorname{erf} (x);
$$

$$
\mathrm{J} _ {n} (x) = \sum_ {k = 0} ^ {+ \infty} {\frac {(- 1) ^ {k}}{k ! \Gamma (n + k + 1)}} \left({\frac {x}{2}}\right) ^ {n + 2 k},   n \text {阶第一类Bessel函数};
$$

$$
\mathrm{I} _ {n} (x) = \mathrm{j} ^ {- n} \mathrm{J} _ {n} (\mathrm{j} x) 。
$$

## 附录三 z变换简表

<table><tr><td>序号</td><td>序列x(n)</td><td>z变换X(z)</td><td>收敛域Rx-&lt;|z|</td></tr><tr><td>1</td><td>ax1(n)+bx2(n)</td><td>aX1(z)+bX2(z)</td><td>Rx-=max{Rx1-,Rx2-},Rx+=min{Rx1+,Rx2+}</td></tr><tr><td>2</td><td>x(n-m)</td><td>z-mX(z)</td><td>Rx-&lt;|z|</td></tr><tr><td>3</td><td>anx(n)</td><td>X(za/a)</td><td>|a|Rx-&lt;|z|</td></tr><tr><td>4</td><td>nmx(n)</td><td>(-z d/dz)mX(z)</td><td>Rx-&lt;|z|</td></tr><tr><td>5</td><td>x*(n)</td><td>X*(z*)</td><td>Rx-&lt;|z|</td></tr><tr><td>6</td><td>x(-n)</td><td>X(1/2z)</td><td>Rx-1&lt;|z|</td></tr><tr><td>7</td><td>x*(-n)</td><td>X(1/2z*)</td><td>Rx-1&lt;|z|</td></tr><tr><td>8</td><td>Re[x(n)]</td><td>1/2[X(z)+X*(z*)]</td><td>Rx-1&lt;|z|</td></tr><tr><td>9</td><td>jIm[x(n)]</td><td>1/2[X(z)-X*(z*)]</td><td>Rx-1&lt;|z|</td></tr><tr><td>10</td><td>∑m=0nx(m)</td><td>z/z-1X(z)</td><td>|z|&gt;max{Rx-,1}因果序列</td></tr><tr><td>11</td><td>x1(n)*x2(n)</td><td>X1(z)·X2(z)</td><td>Rx-=max{Rx1-,Rx2-},Rx+=min{Rx1+,Rx2+}</td></tr><tr><td>12</td><td>x1(n)·x2(n)</td><td>1/2πj ∉C X1(v)X2( z/v)v-1dv</td><td>Rx- = Rx1-Rx2-,Rx+=Rx1+Rx2+</td></tr><tr><td>13</td><td>δ(n)</td><td>1</td><td>C*</td></tr><tr><td>14</td><td>u(n)</td><td>z/z-1</td><td>|z|&gt;1</td></tr><tr><td>15</td><td>u(-n-1)</td><td>-z/z-1</td><td>|z|&lt;1</td></tr><tr><td>16</td><td>anu(n)</td><td>z/z-a</td><td>|z|&gt;|a|</td></tr><tr><td>17</td><td>nu(n)</td><td>z/(z-1)2</td><td>|z|&gt;1</td></tr><tr><td>18</td><td>na^n u(n)</td><td>az/(z-a)^2</td><td>|z|&gt;|a|</td></tr><tr><td>19</td><td>na^n u(-n-1)</td><td>az/(z-a)^2</td><td>|z|&lt;|a|</td></tr><tr><td>20</td><td>(n+1)a^n u(n)</td><td>z^2/(z-a)^2</td><td>|z|&gt;|a|</td></tr><tr><td>21</td><td>(n+1)(n+2)/2! a^n u(n)</td><td>z^3/(z-a)^3</td><td>|z|&gt;|a|</td></tr><tr><td>22</td><td>Am/n+m/m! anu(n)</td><td>zm+1/(z-a)^m+1</td><td>|z|&gt;|a|</td></tr><tr><td>23</td><td>u(n)e-jnω0</td><td>z/z-e-jω0</td><td>|z|&gt;1</td></tr><tr><td>24</td><td>u(n)sin(nω0)</td><td>z sin ω0/z2-2z cos ω0+1</td><td>|z|&gt;1</td></tr><tr><td>25</td><td>u(n)cos(nω0)</td><td>z^2-z cos ω0/z^2-2z cos ω0+1</td><td>|z|&gt;1</td></tr><tr><td>26</td><td>u(n)sin(nω0)e-an</td><td>ze^a sin ω0/1-2ze^a cos ω0+z^2e^2a</td><td>|z|&gt;e^-a</td></tr><tr><td>27</td><td>u(n)cos(nω0)e-an</td><td>ze^a(ze^a-cos ω0)/1-2ze^a cos ω0+z^2e^2a</td><td>|z|&gt;e^-a</td></tr><tr><td>28</td><td>u(n)sin(nω0+θ)</td><td>z[z sin θ + sin(ω0-θ)]/1-2z cos ω0+z^2</td><td>|z|&gt;1</td></tr></table>

符号说明： $R_{x-}$ 表示收敛半径下限， $R_{x+}$ 表示收敛半径上限。

## 附录四 数学实验

鉴于符号计算的优越性，本数学实验采用软件Mathematica7.0。

## 一、基本功能

在Mathematica7.0中，可以对复数求模、主辐角、实部、虚部等，具体命令如下：

求复数的模：Abs[z]，例：Abs[1/(3 + 4i)]=1/5;

求复数的主辐角：Arg[z]，例：Arg[1+5i]=arctan5；

求复数的实部： $\mathrm{Re}[\mathrm{z}]$ ，例： $\operatorname {Re}[1 / (3 + 4\mathrm{i})] = 3 / 5$ 

求复数的虚部： $\operatorname {Im}[z]$ ，例： $\operatorname {Im}[1 / (3 + 4\mathrm{i})] = -4 / 5$ 

Mathematica还提供了将复变函数 $f(z)$ 分解为实部和虚部的命令

$$
\text { ComplexExpand } [ f [ x + y \mathrm{i} ] ] 。
$$

举例如下：

$$
\text { ComplexExpand } [ \text { Sin } [ x + y   \text { i } ] ] = \cosh y \sin x + \text { i } \cos x \sinh y.
$$

如果要分别得到实部和虚部，可用如下的复合命令

$$
\text { ComplexExpand } [ \text { Re } [ f [ x + y   \text { i } ] ] ], \quad \text { ComplexExpand } [ \text { Im } [ f [ x + y   \text { i } ] ] ].
$$

## 二、导数与偏导

在Mathematica7.0中，对复变函数求一阶导数的命令是

$$
\mathrm{D} [ f [ z ], z ] \text {或者} f ^ {\prime} [ z ],
$$

后者可以直接在工具面板上点取。求高阶导数的命令是

$$
\mathrm{D} [ f [ z ], \{z, n \} ],
$$

表示关于变量z求n阶导数。如果是多元函数求偏导，则需要指定相应的变量即可。如

$$
\mathrm{D} [ f [ z, w, \dots ], \{z, 2 \} ] = \frac {\partial^ {2} f}{\partial z ^ {2}} 。
$$

举例如下：

$$
D [ \mathrm{Sin} [ z ], z ] = \cos z, D [ z ^ {3}, \{z, 3 \} ] = 6,
$$

$$
D [ x ^ {3} + x ^ {2} y ^ {2}, \{x, 2 \} ] = \frac {\partial^ {2} f}{\partial x ^ {2}} = 6 x + 2 y ^ {2}.
$$

此外，Mathematica软件比MATLAB等其他数学软件更优越、更生动的是，它的公式可以直接像书本上的公式那样排版。如，只要在公式面板（如下图所示）上找到求导符号，就可计算相应的导数。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/cffda0d2afb08d1cb0a1186b4965e8ad09e80c42b2488a104e6476fd31c9bb30.jpg)


## 三、路径积分

在Mathematica7.0中，对函数 $f(z)$ 求不定积分的命令是

$$
\text { Integrate } [ f [ z ], z ] 。
$$

需要注意的是，在复变函数中，只有解析函数的不定积分才有意义。对函数 $f(z)$ 从 $z_{1}$ 到 $z_{2}$ 求定积分的命令是

$$
\text { Integrate } [ f [ z ], \{z, z _ {1}, z _ {2} \} ] 。
$$

在没有特别设置的情况下，定积分的路径默认为从起点 $z_{1}$ 到终点 $z_{2}$ 的直线段。

举例如下：

$$
\text { Integrate } [ \mathrm{Sin} [ z ], z ] = - \cos z,
$$

$$
\text { Integrate } [ \operatorname{Log} [ z ], \{z, 1, 2 \} ] = \ln 4 - 1,
$$

其中Log表示以e为底的对数。

如果要计算折线路径积分，可用命令

$$
\text { Integrate } [ f [ z ], \{z, z _ {0}, z _ {1}, z _ {2}, \dots , z _ {n} \} ] 。
$$

举例如下：

$$
\text { Integrate } [ \overline {{z}}, \{z, 0, 1, 1 + i \} ] = 1 + i.
$$

当然，跟求导一样，也可以直接像书本上的公式那样输入。只要在公式面板上找到积分符号，就可计算相应的积分。部分面板如上页图所示，其右下方的位置就是不定积分、定积分、求和与求积符号。

## 四、幂级数

在Mathematica7.0中把解析函数 $f(z)$ 在 $z = z_0$ 点展开为幂级数的命令是

$$
\text { Series } [ f [ z ], \{z, z _ {0}, n \} ],
$$

其中参数n表示展开式只显示到自变量 $(z-z_{0})$ 的第n次幂。

举例如下：

$$
\text { Series } [ \mathrm{e} ^ {z}, \{z, 0, 3 \} ] = 1 + z + \frac {z ^ {2}}{2} + \frac {z ^ {3}}{6} + \mathrm{o} (z ^ {4}).
$$

对于一个已知的幂级数，则可以用命令

$$
\operatorname{Sum} [ C [ n ] (z - z _ {0}) ^ {n}, \{n, - \infty , + \infty \} ]
$$

来求和。其收敛半径 $R$ 可以用比值法来确定，即

$$
R = \lim _ {n \rightarrow + \infty} \left| \frac {C _ {n}}{C _ {n + 1}} \right|,
$$

相应的Mathematica命令为

$$
\operatorname{Limit} [ \operatorname{Abs} [ C [ n ] / C [ n + 1 ], \{n \rightarrow + \infty \} ].
$$

## 五、留数计算

在Mathematica7.0中，函数 $f(z)$ 在孤立奇点 $z_0$ 的留数计算命令为

$$
\operatorname{Residue} [ f (z), \{z, z _ {0} \} ] 。
$$

举例如下：

$$
\text { Residue } [ 1 / (z * (z - 1)), \{z, 0 \} = - 1 ],
$$

$$
\text { Residue } [ 1 / (z * (z - 1)), \{z, 1 \} = 1 ] _ {\circ}
$$

## 六、积分变换

在Mathematica7.0中，Fourier变换、Fourier逆变换的命令分别示例如下：

$$
\begin{array}{l} \text { FourierTransform[UnitStep[t]*e } ^ {- \beta t}, t, \omega ] = \frac {1}{\sqrt {2 \pi} (\beta + j \omega)}, \\ \text { InverseFourierTransform[1, \omega,t] } = \sqrt {2 \pi} \text { DiracDelta } (t). \end{array}
$$

其中UnitStep[t]即单位阶跃函数 $u(t)$ ，DiracDelta[t]即Dirac函数 $\delta(t)$ 。需要注意的是，Mathematica7.0和Matlab7.11一样，在计算Fourier变换和Fourier逆变换时，采用的并非式(3.5)和式(3.6)，而是稍微做了变型，使之更对称，即

$$
\begin{array}{c} F (\omega) = \frac {1}{\sqrt {2 \pi}} \int_ {\mathbb {R}} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t, \\ f (t) = \frac {1}{\sqrt {2 \pi}} \int_ {\mathbb {R}} F (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega . \end{array}
$$

因此，若要得到数学上的Fourier变换，则将Mathematica7.0的计算答案乘以 $\sqrt{2\pi}$ 即可；若要得到数学上的Fourier逆变换，则将计算答案除以 $\sqrt{2\pi}$ 即可。

Laplace变换、Laplace逆变换的命令分别示例如下：

$$
\begin{array}{l} \text {LaplaceTransform[UnitStep[t]*Sin[t],t,s]} = \frac {1}{1 + s ^ {2}}, \\ \text {InverseLaplaceTransform} \left[ \frac {s}{(s - a) * (s - b)}, s, t \right] = \frac {a e ^ {a t} - b e ^ {b t}}{a - b}. \end{array}
$$

离散Fourier变换、离散Fourier逆变换的命令分别示例如下：

$$
\begin{array}{l} \text { Fourier } [ 1, 1, 2 ] = [ 2. 3 0 9 4 + 0. 1 j, - 0. 2 8 8 6 7 5 - 0. 5 j, - 0. 2 8 8 6 7 5 + 0. 5 j ], \\ \text { InverseFourier } [ 2. 3 0 9 4 + 0. 1 j, - 0. 2 8 8 6 7 5 - 0. 5 j, - 0. 2 8 8 6 7 5 + 0. 5 j ] = [ 1, 1, 2 ]. \end{array}
$$

$z$ 变换、 $z$ 逆变换的命令分别示例如下：

$$
\begin{array}{l} \mathrm{ZTransform} [ n * a ^ {n} * \text {UnitStep} [ n ], n, z ] = \frac{az}{(z-a)^2}, \\ \text {InverseZTransform} \left[ \frac {z ^ {2}}{(3 - z) (z - 2)}, z, n \right] = 2^{n+1}-3^{n+1}. \end{array}
$$

