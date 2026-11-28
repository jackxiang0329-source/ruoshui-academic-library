# 线性代数与积分变换

编著 陈文鑫 鲍程红

郑子含

主审 张增年

浙江大學出版社

## 序

在信息科学技术日新月异的时代，“工程数学”这门高等学校理工科专业必不可少的数学课程，从课程体系、教学内容到教学方法也亟待改革。与实际相贴近的教学参考书是每位教育工作者所期盼的，本教材便是从这些愿望出发来编著的。

本教材以“工程数学”中的“线性代数”与“积分变换”为主要内容，并将这两大部分内容统一按章节编排，这样的设计有利于那些将“线性代数”与“积分变换”安排在一学期内完成的学校选用。教材的最后增加了一章与“线性代数”和“积分变换”有关的MATLAB软件知识内容，体现了“与时俱进”的理念，使学生从一开始学习“工程数学”就能了解到功能强大的MATLAB计算机应用软件，这将对学习后续专业课程产生积极的作用。本教材在教育思想上做到“因材施教”，也就是说按学生的特点来编写教材，符合目前学生的认知规律；在教学内容上精简“线性代数”内容，增加“Z变换”到“积分变换”中；例题多而不杂，一题多解以训练学生思维；书中还增加了与专业课有关的例题，力求联系专业，培养学生的基本运算、分析与解决问题的能力。

书中例题都是作者经过精心设计和挑选，并经过合理编排，蕴涵着作者多年的教学经验，融入了教与学互动过程的心得。

虽然此书以教材形式出版，但也不失为一本好的工具书。教材中丰富的例题，叙述详细的解题方法，每章后总结性的小结，收集全面的附录，令读者从中得到收获。本书起点较低，对于初学者来说容易入门，适合于学生自学。

本书从讲义到教材历经五载，即将付梓。作者的执着与创新精神堪为楷模。惟愿本书的问世，能加速工科专业教学改革的步伐。

钱莹

2004年7月

## 前言

本书是根据多年的教学经验，在原有讲义的基础上改编而成的。全书系统地介绍了线性代数和积分变换的一些基本知识，主要适用对象是电子通信类各专业学生，可作为高等院校工程数学“线性代数”和“积分变换”课程的试用教材和教学参考书。

本书主要特点有：

1. 定义、性质、定理的引入和证明尽量采用最简单的方式，讲述基本知识如 $n$ 阶行列式的引入，不讲述全排列与逆序数，而是直接用递推定义。

2. 例题丰富而典型，讲解详细，方便自学。一些题目采用一题多解，从中培养读者的解题技巧。有许多例子采用了实例，如讲述克莱姆法则解题时，用求解实际电路为例等等。

3. Z 变换归入积分变换中，使积分变换内容从一般教材中出现的两个增加到三个，即傅氏变换、拉氏变换及 Z 变换，为专业基础课的学习起到了抛砖引玉的作用。

4. 用 MATLAB 实现线性代数与积分变换的计算是一种新的尝试.

5. 集百家之长，汇四海之源。书中充分吸收了国内同类教材的主要优点，同时融入了作者长期授课的经验和体会。

考虑本书的独立性及某些专业不开设复变函数课程，在积分变换中用到复变函数的内容我们设法回避，但这不影响内容的完整，即便书中出现了复变函数内容，教学中也可绕过，编入书中的目的只是方便读者查阅和参考。

本书共分八章，其中第一至第四章为线性代数部分，主要由陈文鑫编写；第五、六、七章为积分变换内容，主要由鲍程红编写；第八章为线性代数与积分变换的 MATLAB 实现，由陈文鑫编写。全书由陈文鑫定稿完成，郑子含参与了本书部分内容的编写。

本教材的教学参考时数为68学时。书中带“*”的章节和内容，可根据专业要求及课时安排来选用。第八章内容根据教学情况可以选讲或自学，最多课时不应超过2学时（包括上机指导）。

在本书的撰写过程中，自始至终得到了浙江万里学院领导和同仁的大力支持，感谢浙江万里学院将本书列入浙江万里学院教材建设基金资助项目。在出版本书的过程中，得到了学院教务处等部门的大力支持和帮助，特别是王刚教务长对于本书的出版给予了热情的鼓励和无私的帮助，在此深表谢意。感谢钱国英教授为本书作序。还要特别感谢的是邬国扬教授为本书提出了非常宝贵的建议；张增年副教授的热情鼓励和帮助，并从百忙之中抽出时间来审阅书稿；钱裕禄为本书的修改提出了宝贵的建议。感谢张萱副教授、胡俊杰工程师、院务办主任洪群欢等所有为本书的编写和出版给予帮助和关心的同志们。

浙江大学出版社领导为本书的出版给予了大力支持，该社多位同志为本书的顺利出版付出了辛勤的劳动，在此一并表示诚挚的谢意！

2004年8月

编者

由于作者水平有限，书中疏漏之处在所难免，敬请各位读者批评指正。

## 目录

第一章 行列式 …… 1
§ 1.1 二阶与三阶行列式 …… 1
§ 1.2 n 阶行列式 …… 4
§ 1.3 行列式的性质 …… 7
§ 1.4* 行列式的计算 …… 17
§ 1.5 克莱姆(Cramer)法则 …… 24
小结 …… 29
习题一 …… 29

第二章 矩阵及其运算 …… 33
§ 2.1 矩阵 …… 33
§ 2.2 矩阵的运算 …… 36
§ 2.3 逆矩阵 …… 43
§ 2.4* 矩阵分块法 …… 49
§ 2.5 矩阵的初等变换 …… 55
小结 …… 63
习题二 …… 63

第三章 向量组的线性相关性与线性方程组 …… 69
§ 3.1 n 维向量及其线性运算 …… 69
§ 3.2 向量的线性相关性 …… 71
§ 3.3 向量组的秩 …… 74
§ 3.4 线性方程组 …… 77
小结 …… 88
习题三 …… 89

第四章 方阵的特征值及二次型 …… 92
§ 4.1 方阵的特征值和特征向量 …… 92
§ 4.2 相似矩阵 …… 96

§ 4.3 实对称矩阵的相似矩阵 …… 99
§ 4.4* 二次型及其标准型 …… 109
小结 …… 118
习题四 …… 118

第五章 傅里叶变换 …… 122
§ 5.1* 傅氏积分 …… 123
§ 5.2 傅氏变换 …… 127
§ 5.3 单位脉冲函数及其傅氏变换 …… 136
§ 5.4 傅氏变换的性质 …… 142
§ 5.5 卷积定理与相关函数 …… 149
小结 …… 158
习题五 …… 159

第六章 拉普拉斯变换 …… 164
§ 6.1 拉普拉斯变换的概念 …… 164
§ 6.2 拉氏变换的性质 …… 169
§ 6.3 拉氏逆变换 …… 178
§ 6.4 卷积 …… 184
§ 6.5 常微分方程的拉氏变换求解法 …… 187
小结 …… 192
习题六 …… 192

第七章 Z 变换 …… 197
§ 7.1 离散函数 …… 197
§ 7.2 Z 变换 …… 200
§ 7.3 Z 变换的性质 …… 204
§ 7.4 Z 逆变换 …… 210
§ 7.5 Z 变换在离散系统中的应用 …… 216
小结 …… 218
习题七 …… 219

第八章* 线性代数与积分变换的 MATLAB 实现 …… 221
§ 8.1 MATLAB 的基础知识 …… 221

§ 8.2 MATLAB 的矩阵运算 …… 232
§ 8.3 符号矩阵 …… 243
§ 8.4 高级符号运算功能的实现——积分变换 …… 258
附录Ⅰ 傅氏变换简表…… 267
附录Ⅱ 拉氏变换简表…… 272
附录Ⅲ Z 变换简表…… 277
附录Ⅳ 线性代数与积分变换中使用的 MATLAB 命令函数 …… 278
参考答案…… 282
参考文献…… 297

## 第一章 行列式

本章及以下三章介绍线性代数的一些基本知识，讨论线性方程组的解法、矩阵化为对角阵及化二次型为标准型等问题.

$n$ 阶行列式是线性代数的基础，要求理解 $n$ 阶行列式的定义，会利用其性质求 $n$ 阶行列式的值，并能用克莱姆(Crame)法则求解 $n$ 元线性方程组.

## § 1.1 二阶与三阶行列式

## 一、二元线性方程组与二阶行列式

我们经常用加减消元法求二元线性方程组. 对于一般的二元线性方程组

$$
\left\{ \begin{array}{l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} = b _ {1} \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} = b _ {2} \end{array} \right.\tag{1 - 1}
$$

为消去未知数 $x_{2}$ ，以 $a_{22}$ 与 $a_{12}$ 分别乘以两方程的两端，然后两个方程相减，得

$$
(a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}) x _ {1} = b _ {1} a _ {2 2} - a _ {1 2} b _ {2}
$$

同理，消去 $x_{1}$ ，得

$$
\left(a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}\right) x _ {2} = a _ {1 1} b _ {2} - b _ {1} a _ {2 1}
$$

当 $a_{11}a_{22} - a_{12}a_{21}\neq 0$ 时，方程组(1-1)有唯一解：

$$
\left\{ \begin{array}{l} x _ {1} = \frac {b _ {1} a _ {2 2} - a _ {1 2} b _ {2}}{a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}} \\ x _ {2} = \frac {a _ {1 1} b _ {2} - b _ {1} a _ {2 1}}{a _ {1 1} a _ {2 2} - a _ {1 2} a _ {2 1}} \end{array} \right.\tag{1 - 2}
$$

式(1-2)中的分子、分母都是四个数分两对相乘再相减而得. 根据式中特点, 为便于记忆, 引进行列式的概念.

定义1.1 用 $2^{2}$ 个数组成的记号

$$
\left| \begin{array}{c c} a _ {1 1} & a _ {1 2} \\ a _ {2 1} & a _ {2 2} \end{array} \right|
$$

表示数值 $a_{11}a_{22} - a_{12}a_{21}$ ，称此记号为二阶行列式，数 $a_{ij} (i = 1, 2; j = 1, 2)$ 称为行列式的元素，横排称行，竖排称列。元素 $a_{ij}$ 的第一个下标 $i$ 称为行标，表明该元素位于第 $i$ 

行，第二个下标 $j$ 称为列标，表明该元素位于第 $j$ 列.

上述二阶行列式的定义可用对角线法则来记忆，参看图1-1. 把 $a_{11}$ 到 $a_{22}$ 的实联线称为主对角线， $a_{12}$ 到 $a_{21}$ 的虚联线称为副对角线，于是二阶行列式的值便是主对角线上的两元素之积减去副对角线上两元素之积所得的差.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/07412666b460196b326640af00151e18f9dc003f057d91572527ad7cdc4e4214.jpg)


利用二阶行列式的定义,式(1~2)中 $x_{1}$ , $x_{2}$ 的分子也可写成二阶行列式, 即

图1-1

$$
b _ {1} a _ {2 2} - a _ {1 2} b _ {2} = \left| \begin{array}{l l} b _ {1} & a _ {1 2} \\ b _ {2} & a _ {2 2} \end{array} \right|, \quad a _ {1 1} b _ {2} - b _ {1} a _ {2 1} = \left| \begin{array}{l l} a _ {1 1} & b _ {1} \\ a _ {2 1} & b _ {2} \end{array} \right|
$$

若记

$$
D = \left| \begin{array}{l l} a _ {1 1} & a _ {1 2} \\ a _ {2 1} & a _ {2 2} \end{array} \right|, \quad D _ {1} = \left| \begin{array}{l l} b _ {1} & a _ {1 2} \\ b _ {2} & a _ {2 2} \end{array} \right|, \quad D _ {2} = \left| \begin{array}{l l} a _ {1 1} & b _ {1} \\ a _ {2 1} & b _ {2} \end{array} \right|
$$

则二元线性方程组(1-1)的解可以写成

$$
x _ {1} = \frac {D _ {1}}{D} = \frac {\left| \begin{array}{l l} b _ {1} & a _ {1 2} \\ b _ {2} & a _ {2 2} \end{array} \right|}{\left| \begin{array}{l l} a _ {1 1} & a _ {1 2} \\ a _ {2 1} & a _ {2 2} \end{array} \right|}, \quad x _ {2} = \frac {D _ {2}}{D} = \frac {\left| \begin{array}{l l} a _ {1 1} & b _ {1} \\ a _ {2 1} & b _ {2} \end{array} \right|}{\left| \begin{array}{l l} a _ {1 1} & a _ {1 2} \\ a _ {2 1} & a _ {2 2} \end{array} \right|}
$$

注意 这里的分母 $D$ 是由方程组(1-1)的系数所确定的二阶行列式（称系数行列式）， $x_{1}$ 的分子 $D_{1}$ 是用常数项 $b_{1}, b_{2}$ 替换 $D$ 中 $x_{1}$ 的系数 $a_{11}, a_{21}$ 所得的行列式， $x_{2}$ 的分子 $D_{2}$ 是用常数项 $b_{1}, b_{2}$ 替换 $D$ 中 $x_{2}$ 的系数 $a_{12}, a_{22}$ 所得的行列式.

例1-1 求解二元线性方程组

$$
\left\{ \begin{array}{l} x _ {1} + 5 x _ {2} = - 4 \\ 3 x _ {1} - x _ {2} = 2 0 \end{array} \right.
$$

解 因为 $D = \left| \begin{array}{cc}1 & 5\\ 3 & -1 \end{array} \right| = -1 - 15 = -16\neq 0$ 

$$
D _ {1} = \left| \begin{array}{c c} - 4 & 5 \\ 2 0 & - 1 \end{array} \right| = 4 - 1 0 0 = - 9 6
$$

$$
D _ {2} = \left| \begin{array}{c c} 1 & - 4 \\ 3 & 2 0 \end{array} \right| = 2 0 + 1 2 = 3 2
$$

$$
x _ {1} = \frac {D _ {1}}{D} = \frac {- 9 6}{- 1 6} = 6, x _ {2} = \frac {D _ {2}}{D} = \frac {3 2}{- 1 6} = - 2
$$

## 二、三阶行列式

定义1.2 用 $3^{2}$ 个数组成的记号

$$
\left| \begin{array}{c c c} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \\ a _ {3 1} & a _ {3 2} & a _ {3 3} \end{array} \right|
$$

表示数值

$$
a _ {1 1} a _ {2 2} a _ {3 3} + a _ {1 2} a _ {2 3} a _ {3 1} + a _ {1 3} a _ {2 1} a _ {3 2} - a _ {1 1} a _ {2 3} a _ {3 2} - a _ {1 2} a _ {2 1} a _ {3 3} - a _ {1 3} a _ {2 2} a _ {3 1}
$$

称此记号为三阶行列式.

上述定义表明三阶行列式的展开式含6项(3!项)，每项均为不同行、不同列的三个元素的乘积再冠以正负号，其规律遵循图1-2所示的对角线法则：凡实线所联三个元素的积取正号，凡虚线所联三个元素的积取负号，它们的代数和就是三阶行列式的值.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/4ef13b233708f59d71b47b5be61e761121cd593a8f2a077a94eee133cdbe6eff.jpg)



图1-2



例1-2 计算三阶行列式值


$$
D = \left| \begin{array}{c c c} 1 & 1 & - 2 \\ 5 & - 2 & 7 \\ 2 & - 5 & 4 \end{array} \right|
$$

解 按对角线法则,有

$$
\begin{array}{r l} D & = 1 \times (- 2) \times 4 + 1 \times 7 \times 2 + (- 2) \times 5 \times (- 5) - 1 \times 7 \times (- 5) - 1 \times 5 \times 4 \\ & - (- 2) \times (- 2) \times 2 = - 8 + 1 4 + 5 0 + 3 5 - 2 0 - 8 = 6 3 \end{array}
$$

## 例1-3 求解用行列式表示的方程

$$
\left| \begin{array}{c c c} - 1 & 0 & 2 \\ x & x + 1 & x - 1 \\ 1 & 3 & 5 \end{array} \right| = 8
$$

解 由三阶行列式的定义可将左端化为

$$
D = - 5 x - 5 + 6 x + 3 x - 3 - 2 x - 2 = 2 x - 1 0
$$

因此 2x - 10 = 8，解得 x = 9。

## § 1.2 n 阶行列式

对角线法则只适用于二阶行列式与三阶行列式. 为研究四阶行列式及更高阶行列式, 本节引出 $n$ 阶行列式的概念.

为了作出 $n$ 阶行列式的定义，先来研究三阶行列式的结构，根据二、三阶行列式的定义，可验证如下关系：

$$
D = \left| \begin{array}{l l l} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \\ a _ {3 1} & a _ {3 2} & a _ {3 3} \end{array} \right| = a _ {1 1} \left| \begin{array}{l l} a _ {2 2} & a _ {2 3} \\ a _ {3 2} & a _ {3 3} \end{array} \right| - a _ {1 2} \left| \begin{array}{l l} a _ {2 1} & a _ {2 3} \\ a _ {3 1} & a _ {3 3} \end{array} \right| + a _ {1 3} \left| \begin{array}{l l} a _ {2 1} & a _ {2 2} \\ a _ {3 1} & a _ {3 2} \end{array} \right|\tag{1 - 3}
$$

从中得到如下规律：

（1）三个二阶行列式分别是原来的三阶行列式 $D$ 中划去 $a_{1j}(j = 1,2,3)$ 所在第1行与第 $j$ 列的元素，剩下的元素保持原有相对位置不变所组成；

(2) 每一项前的符号由 $(-1)^{i+j}$ 决定.

按上述规律,我们可用三阶行列式定义四阶行列式.以此类推,在定义了 $n - 1$ 阶行列式之后,便可得 $\pmb{n}$ 阶行列式的定义.

定义 1.3 $^{①}$ 用 $n^{2}$ 个数组成的记号

$$
\left| \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right|
$$

称为 $n$ 阶行列式，其值为

$$
\begin{array}{l} D = (- 1) ^ {1 + 1} a _ {1 1} \left| \begin{array}{c c c c} a _ {2 2} & a _ {2 3} & \dots & a _ {2 n} \\ a _ {3 2} & a _ {3 3} & \dots & a _ {3 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 2} & a _ {n 3} & \dots & a _ {n n} \end{array} \right| + (- 1) ^ {1 + 2} a _ {1 2} \left| \begin{array}{c c c c} a _ {2 1} & a _ {2 3} & \dots & a _ {2 n} \\ a _ {3 1} & a _ {3 3} & \dots & a _ {3 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 3} & \dots & a _ {n n} \end{array} \right| + \dots \\ + (- 1) ^ {1 + j} a _ {1 j} \left| \begin{array}{c c c c c c c c c} a _ {2 1} & a _ {2 2} & \dots & a _ {2, j - 1} & a _ {2, j + 1} & \dots & a _ {2 n} \\ a _ {3 1} & a _ {3 2} & \dots & a _ {3, j - 1} & a _ {3, j + 1} & \dots & a _ {3 n} \\ \vdots & \vdots & & \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n, j - 1} & a _ {n, j + 1} & \dots & a _ {n n} \end{array} \right| + \dots \\ + (- 1) ^ {1 + n} a _ {1 n} \left| \begin{array}{c c c c c c c c c} a _ {2 1} & a _ {2 2} & \dots & a _ {2, n - 1} \\ a _ {3 1} & a _ {3 2} & \dots & a _ {3, n - 1} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n, n - 1} \end{array} \right| \end{array}\tag{1 - 4}
$$

这种用低阶行列式定义高阶行列式的方法，称为递推定义法.

在 $n$ 阶行列式 $D$ 中划去 $a_{ij}$ 所在的第 $i$ 行和第 $j$ 列的元素后，剩下的元素按原来相对位置不变所组成的 $n - 1$ 阶行列式，称为 $a_{ij}$ 的余子式，记为 $M_{ij}$ ，即

$$
M _ {i j} = \left| \begin{array}{c c c c c c} a _ {1 1} & \dots & a _ {1, j - 1} & a _ {1, j + 1} & \dots & a _ {1 n} \\ \vdots & & \vdots & \vdots & & \vdots \\ a _ {i - 1, 1} & \dots & a _ {i - 1, j - 1} & a _ {i - 1, j + 1} & \dots & a _ {i - 1, n} \\ a _ {i + 1, 1} & \dots & a _ {i - 1, j - 1} & a _ {i + 1, j + 1} & \dots & a _ {i + 1, n} \\ \vdots & & \vdots & \vdots & & \vdots \\ a _ {n 1} & \dots & a _ {n, j - 1} & a _ {n, j + 1} & \dots & a _ {n n} \end{array} \right|
$$

记 $A_{ij} = (-1)^{i + j}M_{ij}$ ，并称 $A_{ij}$ 为 $a_{ij}$ 的代数余子式，则 $n$ 阶行列式的递推式定义(1-4)可记为

$$
D = a _ {1 1} A _ {1 1} + a _ {1 2} A _ {1 2} + \dots + a _ {1 n} A _ {1 n}
$$

(1-4)式右边又称为 $n$ 阶行列式按第1行元素的展开式.

例1-4 计算行列式

$$
D = \left| \begin{array}{c c c c} 2 & 0 & 0 & - 1 \\ 3 & 0 & - 2 & 0 \\ 4 & 5 & 6 & 2 \\ 1 & 3 & 2 & 4 \end{array} \right|
$$

解

$$
\begin{array}{r l} D & = \left| \begin{array}{c c c c} 2 & 0 & 0 & - 1 \\ 3 & 0 & - 2 & 0 \\ 4 & 5 & 6 & 2 \\ 1 & 3 & 2 & 4 \end{array} \right| = (- 1) ^ {1 + 1} \times 2 \left| \begin{array}{c c c} 0 & - 2 & 0 \\ 5 & 6 & 2 \\ 3 & 2 & 4 \end{array} \right| + (- 1) ^ {1 + 1} \times (- 1) \left| \begin{array}{c c c} 3 & 0 & - 2 \\ 4 & 5 & 6 \\ 1 & 3 & 2 \end{array} \right| \\ & = 2 \times (- 1) ^ {1 + 2} \times (- 2) \left| \begin{array}{c c} 5 & 2 \\ 3 & 4 \end{array} \right| + (- 1) ^ {1 + 1} \times 3 \left| \begin{array}{c c} 5 & 6 \\ 3 & 2 \end{array} \right| + (- 1) ^ {1 + 3} \times (- 2) \left| \begin{array}{c c} 4 & 5 \\ 1 & 3 \end{array} \right| \\ & = 5 6 - 2 4 - 1 4 = 1 8 \end{array}
$$

或

$$
\begin{array}{r l} D & = \left| \begin{array}{c c c c} 2 & 0 & 0 & - 1 \\ 3 & 0 & - 2 & 0 \\ 4 & 5 & 6 & 2 \\ 1 & 3 & 2 & 4 \end{array} \right| = (- 1) ^ {1 + 1} \times 2 \left| \begin{array}{c c c} 0 & - 2 & 0 \\ 5 & 6 & 2 \\ 3 & 2 & 4 \end{array} \right| + (- 1) ^ {1 + 4} \times (- 1) \left| \begin{array}{c c c} 3 & 0 & - 2 \\ 4 & 5 & 6 \\ 1 & 3 & 2 \end{array} \right| \\ & = 2 \times (- 1 2 + 4 0) + (3 0 - 2 4 + 1 0 - 5 4) = 5 6 - 3 8 = 1 8 \end{array}
$$

例1-5 求如下下三角行列式的值

$$
D = \left| \begin{array}{c c c c} a _ {1 1} & & & \\ a _ {2 1} & a _ {2 2} & & \mathbf {0} \\ \vdots & \vdots & \ddots & \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right|
$$

解 因为第1行元素中除 $a_{11}$ 可能不为零外，其余元素都为零，因此按第1行元素展开，只有一项，如此逐次按第1行元素展开，得

$$
D = \left| \begin{array}{c c c c} a _ {1 1} & & & \\ a _ {2 1} & a _ {2 2} & & \mathbf {0} \\ \vdots & \vdots & \ddots & \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right| = (- 1) ^ {1 + 1} a _ {1 1} \left| \begin{array}{c c c c} a _ {2 2} & & & \\ a _ {3 2} & a _ {3 3} & & \mathbf {0} \\ \vdots & \vdots & \ddots & \\ a _ {n 2} & a _ {n 3} & \dots & a _ {n n} \end{array} \right|
$$

$$
= a _ {1 1} a _ {2 2} \left| \begin{array}{c c c c} a _ {3 3} & & & \\ a _ {1 3} & a _ {4 4} & & \mathbf {0} \\ \vdots & \vdots & \ddots & \\ a _ {n 3} & a _ {n 4} & \dots & a _ {n n} \end{array} \right| = \dots = a _ {1 1} a _ {2 2} \dots a _ {n n}
$$

这就是说，下三角行列式的值等于主对角线上所有元素的乘积.

例1-6 证明如下等式成立，其中行列式称为对角行列式.

$$
D = \left| \begin{array}{c c c c} & & & \lambda_ {1} \\ & \mathbf {0} & & \\ & & \lambda_ {2} & \\ & & \ddots & \\ \lambda_ {n} & & & \mathbf {0} \end{array} \right| = (- 1) ^ {\frac {n (n - 1)}{2}} \lambda_ {1} \lambda_ {2} \dots \lambda_ {n}
$$

证明 将 $D$ 逐次按第1行展开得

$$
\begin{array}{l} D = \left| \begin{array}{c c c} \mathbf {0} & & \lambda_ {1} \\ & & \lambda_ {2} \\ & \ddots & \\ \lambda_ {n} & & \mathbf {0} \end{array} \right| = (- 1) ^ {1 + n} \lambda_ {1} \left| \begin{array}{c c c} \mathbf {0} & & \lambda_ {2} \\ & & \lambda_ {3} \\ & \ddots & \\ \lambda_ {n} & & \mathbf {0} \end{array} \right| \\ = (- 1) ^ {1 + n} \lambda_ {1} \times (- 1) ^ {n} \lambda_ {2} \left| \begin{array}{c c c} \mathbf {0} & & \lambda_ {1} \\ & & \lambda_ {2} \\ & \ddots & \\ \lambda_ {n} & & \mathbf {0} \end{array} \right| = \dots \\ = (- 1) ^ {n + 1} (- 1) ^ {n} \dots (- 1) ^ {4} \lambda_ {1} \lambda_ {2} \dots \lambda_ {n - 2} * \left| \begin{array}{c c} 0 & \lambda_ {n - 1} \\ \lambda_ {n} & 0 \end{array} \right| \\ = (- 1) ^ {\frac {n ^ {2} - n}{2}} (- 1) ^ {\frac {4 n - 1 0}{2} + 1} \lambda_ {1} \lambda_ {2} \dots \lambda_ {n - 2} \lambda_ {n - 1} \lambda_ {n} \\ = (- 1) ^ {\frac {n (n - 1)}{2}} (- 1) ^ {2 (n - 2)} \lambda_ {1} \lambda_ {2} \dots \lambda_ {n} \\ = (- 1) ^ {\frac {n (n - 1)}{2}} \lambda_ {1} \lambda_ {2} \dots \lambda_ {n} \end{array}
$$

## § 1.3 行列式的性质

从上节例题可看出，按定义式计算行列式的值，如果第1行0元素较多则计算非常简单，但若行列式0较多的行不在第1行，应怎样求解呢？又若0很少，又如何求解呢？一般情况下，当行列式的阶数 $n$ 较大时，若按第1行展开，展开一次就出现 $n$ 项，两次将有 $n(n - 1)$ 项……即使是四阶行列式也将很困难，而且四阶（包括四阶）以上的行列式不再有对角线法则. 所以, 利用 $n$ 阶行列式的定义直接计算行列式, 一般是很麻烦的. 若能利用行列式的一些性质, 就可简化 $n$ 阶行列式的计算.

性质 1.1 $^{①}$ 行列式与它的转置行列式相等, 即 $D = D^{T}$ .

$$
\text {记} D = \left| \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right|
$$

则

$$
D ^ {\mathrm{T}} = \left| \begin{array}{c c c c} a _ {1 1} & a _ {2 1} & \dots & a _ {n 1} \\ a _ {1 2} & a _ {2 2} & \dots & a _ {n 2} \\ \vdots & \vdots & & \vdots \\ a _ {1 n} & a _ {2 n} & \dots & a _ {n n} \end{array} \right|
$$

$D^{\mathrm{T}}$ 称为行列式 $D$ 的转置行列式. 显然, $D^{\mathrm{T}}$ 是由 $D$ 的行变为相应的列得到的. 如:

$$
D = \left| \begin{array}{c c c} a & b & c \\ d & e & f \\ g & h & i \end{array} \right| = a e i + b f g + c d h - a f h - b d i - c e g
$$

$$
D ^ {\top} = \left| \begin{array}{c c c} a & d & g \\ b & e & h \\ c & f & i \end{array} \right| = a e i + d h c + g b f - a h f - d b i - g e c = D
$$

由此性质出发，我们不加以证明地得出如下结论：行列式中的行与列具有同等的地位，行列式的性质凡是对“行”成立的，对“列”也同样成立，反之亦然。

由上一节求得的下三角行列式的值可求得上三角行列式的值：

$$
D = \left| \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ & a _ {2 2} & \dots & a _ {2 n} \\ & & \ddots & \vdots \\ \mathbf {0} & & & a _ {n n} \end{array} \right| = D ^ {\mathrm{T}} = \left| \begin{array}{c c c c} a _ {1 1} & & & \\ a _ {1 2} & a _ {2 2} & \mathbf {0} \\ \vdots & \vdots & \ddots & \\ a _ {1 n} & a _ {2 n} & \dots & a _ {n n} \end{array} \right| = a _ {1 1} a _ {2 2} \dots a _ {n n}
$$

性质 1.2 互换行列式的两行(或两列)，行列式的值变号.

如：

$$
D = \left| \begin{array}{c c c} 2 & 1 & 4 \\ 3 & - 1 & 2 \\ 1 & 2 & 3 \end{array} \right| = - 6 + 2 + 2 4 - 8 - 9 - (- 4) = 7
$$

$$
D ^ {\prime} = \left| \begin{array}{c c c} 2 & 1 & 4 \\ 1 & 2 & 3 \\ 3 & - 1 & 2 \end{array} \right| = 8 + 9 + (- 4) - (- 6) - 2 - 2 4 = - 7 = - D
$$

说明 通常以 $r_i$ 表示行列式的第 $i$ 行 (row)，以 $c_i$ 表示第 $i$ 列 (column)，交换 $i, j$ 两行记作 $r_i \leftrightarrow r_j$ ，交换 $i, j$ 两列记作 $c_i \leftrightarrow c_j$ 。如上例：

$$
D = \left| \begin{array}{c c c} 2 & 1 & 4 \\ 3 & - 1 & 2 \\ 1 & 2 & 3 \end{array} \right| \xlongequal {r _ {2} \leftrightarrow r _ {3}} - \left| \begin{array}{c c c} 2 & 1 & 4 \\ 1 & 2 & 3 \\ 3 & - 1 & 2 \end{array} \right| = - D ^ {\prime} = - (- 7) = 7
$$

推论 如果行列式有两行(或两列)对应元素相同,则此行列式等于零.

证明 把这两行(或两列)互换还是行列式 D，而由性质 1.2 知改变后的行列式值应是原行列式值的变号，即有 D = -D，故 D = 0。

性质1.3 行列式的某一行(或列)中所有的元素都乘以同一数 $k$ 等于用数 $k$ 乘此行列式.

如：

$$
D = \left| \begin{array}{c c c} 2 & 1 & 4 \\ 3 & - 1 & 2 \\ 1 & 2 & 3 \end{array} \right| = - 6 + 2 + 2 4 - 8 - 9 - (- 4) = 7
$$

$$
\begin{array}{r l} & {\left| \begin{array}{c c c} 2 & 1 & 4 \\ 3 & - 1 & 2 \\ 1 \times k & 2 \times k & 3 \times k \end{array} \right| = - 6 k + 2 k + 2 4 k - 8 k - 9 k - (- 4) k} \\ & {\qquad = k \times [ - 6 + 2 + 2 4 - 8 - 9 - (- 4) ] = k \times D = 7 k} \end{array}
$$

第 $i$ 行(或列)乘以 $k$ , 记作 $r_i \times k$ (或 $c_i \times k$ ).

推论 行列式中某一行(或列)的所有元素的公因子可以提到行列式符号的外面.

第 $i$ 行(或列)提出公因子 $k$ , 记作 $r_i \div k$ (或 $c_i \div k$ ). 如:

$$
D = \left| \begin{array}{c c c} 2 & 1 & 4 \\ 3 & - 1 & 2 \\ k & 2 k & 3 k \end{array} \right| \stackrel {r _ {3} \div k} {=} k \times \left| \begin{array}{c c c} 2 & 1 & 4 \\ 3 & - 1 & 2 \\ 1 & 2 & 3 \end{array} \right| = 7 \times k
$$

性质1.4 行列式中如果有两行(或列)元素成比例, 则此行列式等于零.

性质1.5 若行列式的某一列(或行)的元素都是两数之和, 则这个行列式等于相应两个行列式的和.

例如：第 $i$ 列的元素都是两数之和，则有

$$
D = \left| \begin{array}{c c c c c c} a _ {1 1} & a _ {1 2} & \dots & (a _ {1 i} + a _ {1 i} ^ {\prime}) & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & (a _ {2 i} + a _ {2 i} ^ {\prime}) & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & (a _ {n i} + a _ {n i} ^ {\prime}) & \dots & a _ {n n} \end{array} \right|
$$

$$
= \left| \begin{array}{c c c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 i} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 i} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n i} & \dots & a _ {n n} \end{array} \right| + \left| \begin{array}{c c c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 i} ^ {\prime} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 i} ^ {\prime} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n i} ^ {\prime} & \dots & a _ {n n} \end{array} \right|
$$

性质 1.5 表明, 当某一行(或列)的元素为两数之和时行列式关于该行(或列)可分解为两个行列式, 若 n 阶行列式每个元素都表示成两数之和, 则它可分解为 $2^{n}$ 个行列式.

如二阶行列式：

$$
\left| \begin{array}{l l} 1 + a & 2 + b \\ 3 + c & 4 + d \end{array} \right| = \left| \begin{array}{l l} 1 & 2 + b \\ 3 & 4 + d \end{array} \right| + \left| \begin{array}{l l} a & 2 + b \\ c & 4 + d \end{array} \right| = \left| \begin{array}{l l} 1 & 2 \\ 3 & 4 \end{array} \right| + \left| \begin{array}{l l} 1 & b \\ 3 & d \end{array} \right| + \left| \begin{array}{l l} a & 2 \\ c & 4 \end{array} \right| + \left| \begin{array}{l l} a & b \\ c & d \end{array} \right|
$$

性质1.6 把行列式的某一列(或行)的各元素乘以同一数然后加到另一列(或行)对应的元素上去,行列式的值不变.

例如以数 $k$ 乘第 $j$ 列加到第 $i$ 列上（记作 $c_{i} + kc_{j}$ ），有

$$
\left| \begin{array}{c c c c c c c} a _ {1 1} & \dots & a _ {1 i} & \dots & a _ {1 j} & \dots & a _ {1 n} \\ a _ {2 1} & \dots & a _ {2 i} & \dots & a _ {2 j} & \dots & a _ {2 n} \\ \vdots & & \vdots & & \vdots & & \vdots \\ a _ {n 1} & \dots & a _ {n i} & \dots & a _ {n j} & \dots & a _ {n n} \end{array} \right| \xlongequal {c _ {i} + k c _ {j}}
$$

$$
\left| \begin{array}{c c c c c c c} a _ {1 1} & \dots & (a _ {1 i} + k a _ {1 j}) & \dots & a _ {1 j} & \dots & a _ {1 n} \\ a _ {2 1} & \dots & (a _ {2 i} + k a _ {2 j}) & \dots & a _ {2 j} & \dots & a _ {2 n} \\ \vdots & & \vdots & & \vdots & & \vdots \\ a _ {n 1} & \dots & (a _ {n i} + k a _ {n j}) & \dots & a _ {n j} & \dots & a _ {n n} \end{array} \right| (i \neq j)
$$

此性质可从等式右边先算来验证，先用性质1.5将等式右边分成两个行列式，再利用性质1.4知其中一个行列式的值为0，从而验得等式右边等于左边.

同样以数 $k$ 乘第 $j$ 行加到第 $i$ 行上，记作 $r_i + kr_j$ .

接下来的性质1.7是将 $n$ 阶行列式的定义式（ $n$ 阶行列式按第1行展开）推广到按任意一行或任意一列展开.

性质1.7 行列式等于它任意一行(或列)元素与对应的代数余子式的乘积之和, 即

$$
D = a _ {i 1} A _ {i 1} + a _ {i 2} A _ {i 2} + \dots + a _ {i n} A _ {i n} = \sum_ {k = 1} ^ {n} a _ {i k} A _ {i k} (i = 1, 2, \dots , n)\tag{1 - 5}
$$

或

$$
D = a _ {1 j} A _ {1 j} + a _ {2 j} A _ {2 j} + \dots + a _ {n j} A _ {n j} = \sum_ {k = 1} ^ {n} a _ {k j} A _ {k j} \quad (j = 1, 2, \dots , n)\tag{1 - 6}
$$

式(1-5)称为行列式 $D$ 按第 $i$ 行的展开式；式(1-6)称为行列式 $D$ 按第 $j$ 列的展开式.

证明 先证式(1-5)，将 $D$ 中的第 $i$ 行与它相邻的上一行元素逐次交换，经 $i - 1$ 次交换后，得

$$
D \xlongequal {\text {性质} 1. 2} (- 1) ^ {i - 1} \left| \begin{array}{c c c c} a _ {i 1} & a _ {i 2} & \dots & a _ {i n} \\ a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ \vdots & \vdots & & \vdots \\ a _ {i - 1, 1} & a _ {i - 1, 2} & \dots & a _ {i - 1, n} \\ a _ {i + 1, 1} & a _ {i + 1, 2} & \dots & a _ {i + 1, n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right|
$$

$$
\begin{array}{r l} & \xlongequal {\text {按第一行展开}} (- 1) ^ {i - 1} \big [ (- 1) ^ {1 + 1} a _ {i 1} M _ {i 1} + (- 1) ^ {1 + 2} a _ {i 2} M _ {i 2} + \dots + (- 1) ^ {1 + n} a _ {i n} M _ {i n} \big ] \\ & = (- 1) ^ {i + 1} a _ {i 1} M _ {i 1} + (- 1) ^ {i + 2} a _ {i 2} M _ {i 2} + \dots + (- 1) ^ {i + n} a _ {i n} M _ {i n} = a _ {i 1} A _ {i 1} + a _ {i 2} A _ {i 2} + \dots + a _ {i n} A _ {i n} \end{array}
$$

其中 $M_{ij}$ 及 $A_{ij}$ 为行列式 D 中元素 $a_{ij}$ 的余子式和代数余子式 $(i=1,2,\cdots,n)$ . 再由性质 1.1 即可用同样的过程证得式 (1-6)，请读者自行证明.

利用性质1.7可将某行(或列)0元素比较多的行列式进行简化计算.如：

$$
\left| \begin{array}{c c c c c} {5} & {1 1} & {1 2} & {7} & {6} \\ {0} & {0} & {4} & {- 3} & {0} \\ {0} & {1} & {8} & {1 0} & {0} \\ {0} & {0} & {2} & {0} & {0} \\ {3} & {- 9} & {6} & {2} & {4} \end{array} \right| \xlongequal {\text {按第4行展开}} (- 1) ^ {4 + 3} \times 2 \times \left| \begin{array}{c c c c} {5} & {1 1} & {7} & {6} \\ {0} & {0} & {- 3} & {0} \\ {0} & {1} & {1 0} & {0} \\ {3} & {- 9} & {2} & {4} \end{array} \right|
$$

$$
\xlongequal {\text {按第2行展开}} (- 2) \times (- 1) ^ {2 + 3} \times (- 3) \times \left| \begin{array}{c c c} {5} & {1 1} & {6} \\ {0} & {1} & {0} \\ {3} & {- 9} & {4} \end{array} \right|
$$

$$
\xlongequal {\text {按第2行展开}} (- 6) \times (- 1) ^ {2 + 2} \times 1 \times \left| \begin{array}{l l} 5 & 6 \\ 3 & 4 \end{array} \right| = (- 6) \times (2 0 - 1 8) = - 1 2
$$

又如：

$$
D = \left| \begin{array}{c c c c} 6 & 0 & 8 & 0 \\ 5 & - 1 & 3 & - 2 \\ 0 & 2 & 0 & 0 \\ 1 & 0 & 4 & - 3 \end{array} \right|
$$

因为 $D$ 第3行中只有一个非零元素，故按第3行展开，得

$$
D = 2 \times (- 1) ^ {3 + 2} \times \left| \begin{array}{c c c} 6 & 8 & 0 \\ 5 & 3 & - 2 \\ 1 & 4 & - 3 \end{array} \right| = - 2 \times (- 5 4 - 1 6 + 4 8 + 1 2 0) = - 2 \times 9 8 = - 1 9 6
$$

推论 行列式某一行(或列)的元素与另一行(或列)的对应元素的代数余子式乘积之和等于零. 即

$$
\begin{array}{l l} a _ {i 1} A _ {j 1} + a _ {i 2} A _ {j 2} + \dots + a _ {i n} A _ {j n} = 0 & (i \neq j) \\ a _ {1 i} A _ {1 j} + a _ {2 i} A _ {2 j} + \dots + a _ {n i} A _ {n j} = 0 & (i \neq j) \end{array}
$$

证明 把行列式按第 j 行展开, 有

$$
D = \left| \begin{array}{c c c} a _ {1 1} & \dots & a _ {1 n} \\ \vdots & & \vdots \\ a _ {i 1} & \dots & a _ {i n} \\ \vdots & & \vdots \\ a _ {j 1} & \dots & a _ {j n} \\ \vdots & & \vdots \\ a _ {n 1} & \dots & a _ {n n} \end{array} \right| = a _ {j 1} A _ {j 1} + a _ {j 2} A _ {j 2} + \dots + a _ {j n} A _ {j n}
$$

将 D 中第 j 行元素 $a_{jk}(k=1,2,\cdots,n)$ 对应换成第 i 行元素 $a_{ik}(k=1,2,\cdots,n)$ 得另一行列式 $D_{i}$ ，右边也作相应变换，得

$$
D _ {1} = \left| \begin{array}{c c c} a _ {1 1} & \dots & a _ {i n} \\ \vdots & & \vdots \\ a _ {i 1} & \dots & a _ {i n} \\ \vdots & & \vdots \\ a _ {i 1} & \dots & a _ {i n} \\ \vdots & & \vdots \\ a _ {n 1} & \dots & a _ {n n} \end{array} \right| \xleftarrow {\text {第} i \text {行}} = a _ {i 1} A _ {j 1} + a _ {i 2} A _ {j 2} + \dots + a _ {i n} A _ {j n}
$$

当 $i \neq j$ 时，因第 $i$ 行与第 $j$ 行对应元素相同， $D_{1} = 0$ ，即得

$$
a _ {i 1} A _ {j 1} + a _ {i 2} A _ {j 2} + \dots + a _ {i n} A _ {j n} = 0 (i \neq j)
$$

上述证法如按列进行，即可得

$$
a _ {1 i} A _ {1 j} + a _ {2 i} A _ {2 j} + \dots + a _ {n i} A _ {n j} = 0 (i \neq j).
$$

证毕

综合性质1.7及其推论，可得有关代数余子式的重要性质：

$$
\sum_ {k = 1} ^ {n} a _ {k i} A _ {k j} = D \delta_ {i j} = \left\{ \begin{array}{l l} 0, (i \neq j) \\ D, (i = j) \end{array} \right. \quad \text {或} \quad \sum_ {k = 1} ^ {n} a _ {i k} A _ {j k} = D \delta_ {i j} = \left\{ \begin{array}{l l} 0, (i \neq j) \\ D, (i = j) \end{array} \right.
$$

其中 $\delta_{ij}=\left\{\begin{aligned}&0,&(i\neq j)\\ &1,&(i=j)\end{aligned}\right.$ ，D 代表行列式值.

说明 性质 1.2, 1.3, 1.6 介绍了行列式关于行和列的三种运算，即 $r_i \leftrightarrow r_j$ （或 $c_i \leftrightarrow c_j$ ）， $r_i \times k$ （或 $c_i \times k$ ）和 $r_i + kr_j$ （或 $c_i + kc_j$ ），利用这些运算可简化行列式的计算，特别是利用运算 $r_i + kr_j$ （或 $c_i + kc_j$ ）可以把行列式中许多元素化为 0。计算行列式常用的一种方法就是利用运算 $r_i + kr_j$ 把行列式化为上三角行列式或下三角行列式，从而算得行列式的值。

例1-7 计算

$$
D = \left| \begin{array}{c c c c} 1 & 0 & - 1 & 2 \\ - 2 & 1 & 3 & 1 \\ 0 & 1 & 0 & - 1 \\ 1 & 3 & 4 & - 2 \end{array} \right|
$$

解 解题思路是利用性质把行列式化成上三角行列式.

$$
D \frac {r _ {2} + 2 r _ {1}}{r _ {4} - r _ {1}} \left| \begin{array}{c c c c} 1 & 0 & - 1 & 2 \\ 0 & 1 & 1 & 5 \\ 0 & 1 & 0 & - 1 \\ 0 & 3 & 5 & - 4 \end{array} \right| \frac {r _ {3} - r _ {2}}{r _ {4} - 3 r _ {2}} \left| \begin{array}{c c c c} 1 & 0 & - 1 & 2 \\ 0 & 1 & 1 & 5 \\ 0 & 0 & - 1 & - 6 \\ 0 & 0 & 2 & - 1 9 \end{array} \right|
$$

$$
\frac {r _ {4} + 2 r _ {3}}{} \left| \begin{array}{c c c c} 1 & 0 & - 1 & 2 \\ 0 & 1 & 1 & 5 \\ 0 & 0 & - 1 & - 6 \\ 0 & 0 & 0 & - 3 1 \end{array} \right| = 1 \times 1 \times (- 1) \times (- 3 1) = 3 1
$$

例1-8 计算

$$
D = \left| \begin{array}{c c c c} 4 & 1 & 1 & 1 \\ 1 & 4 & 1 & 1 \\ 1 & 1 & 4 & 1 \\ 1 & 1 & 1 & 4 \end{array} \right|
$$

解 行列式的特点是各行 4 个数之和都是 7，现把第 2，3，4 列同时加到第 1 列，提出公因子 7，然后将第 2，3，4 行减去第 1 行即得上三角行列式：

$$
D \xlongequal {c _ {1} + c _ {2} + c _ {3} + c _ {4}} \left| \begin{array}{l l l l} 7 & 1 & 1 & 1 \\ 7 & 4 & 1 & 1 \\ 7 & 1 & 4 & 1 \\ 7 & 1 & 1 & 4 \end{array} \right| \xlongequal {c _ {1} \div 7} 7 \times \left| \begin{array}{l l l l} 1 & 1 & 1 & 1 \\ 1 & 4 & 1 & 1 \\ 1 & 1 & 4 & 1 \\ 1 & 1 & 1 & 4 \end{array} \right|
$$

$$
\frac {\frac {r _ {2} - r _ {1}}{r _ {3} - r _ {1}}}{r _ {4} - r _ {1}} 7 \times \left| \begin{array}{c c c c} 1 & 1 & 1 & 1 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 3 & 0 \\ 0 & 0 & 0 & 3 \end{array} \right| = 1 8 9
$$

例1-9 计算

$$
D = \left| \begin{array}{c c c c} a + b & a & a & a \\ a & a + c & a & a \\ a & a & a + d & a \\ a & a & a & a \end{array} \right|
$$

解 将第 1, 2, 3 行分别减去第 4 行(相当于第 1, 2, 3 行加上(-1)乘以第 4 行), 得

$$
D \frac {r _ {k} - r _ {4}}{(k = 1 , 2 , 3)} \left| \begin{array}{c c c c} b & 0 & 0 & 0 \\ 0 & c & 0 & 0 \\ 0 & 0 & d & 0 \\ a & a & a & a \end{array} \right| = a b c d
$$

例1-10 计算

$$
D = \left| \begin{array}{c c c c} a & b & c & d \\ a & a + b & a + b + c & a + b + c + d \\ a & 2 a + b & 3 a + 2 b + c & 4 a + 3 b + 2 c + d \\ a & 3 a + b & 6 a + 3 b + c & 1 0 a + 6 b + 3 c + d \end{array} \right|
$$

解 先从第 4 行开始, 后行减前行, 然后以同样的思路将此行列式化成上三角行列式.

$$
D \frac {r _ {4} - r _ {3}}{r _ {2} - r _ {1}} \left| \begin{array}{c c c c} a & b & c & d \\ 0 & a & a + b & a + b + c \\ 0 & a & 2 a + b & 3 a + 2 b + c \\ 0 & a & 3 a + b & 6 a + 3 b + c \end{array} \right| \frac {r _ {4} - r _ {3}}{r _ {3} - r _ {2}} \left| \begin{array}{c c c c} a & b & c & d \\ 0 & a & a + b & a + b + c \\ 0 & 0 & a & 2 a + b \\ 0 & 0 & a & 3 a + b \end{array} \right|
$$

$$
\underline {{{r _ {4} - r _ {3}}}} \left| \begin{array}{c c c c} a & b & c & d \\ 0 & a & a + b & a + b + c \\ 0 & 0 & a & 2 a + b \\ 0 & 0 & 0 & a \end{array} \right| = a ^ {4}
$$

## 注意

（1）等式中将几个运算写在一起的省略写法的次序一般不能颠倒，这是由于后一次运算是作用在前一次运算结果上的缘故，规定计算顺序为从上到下。例如：

$$
\left| \begin{array}{c c} a & b \\ c & d \end{array} \right| \frac {r _ {1} + r _ {2}}{} \left| \begin{array}{c c} a + c & b + d \\ c & d \end{array} \right| \frac {r _ {2} - r _ {1}}{} \left| \begin{array}{c c} a + c & b + d \\ - a & - b \end{array} \right|
$$

$$
\left| \begin{array}{c c} a & b \\ c & d \end{array} \right| \xlongequal {r _ {2} - r _ {1}} \left| \begin{array}{c c} a & b \\ c - a & d - b \end{array} \right| \xlongequal {r _ {1} + r _ {2}} \left| \begin{array}{c c} c & d \\ c - a & d - b \end{array} \right|
$$

从上两式可看出两次运算当次序不同时所得形式不同，忽视后一次运算是以前一次运算的结果为基础的，就会出错。例如

$$
\left| \begin{array}{c c} a & b \\ c & d \end{array} \right| \frac {r _ {1} + r _ {2}}{\overline {{r _ {2} - r _ {1}}}} \left| \begin{array}{c c} a + c & b + d \\ c - a & d - b \end{array} \right|
$$

这样的运算是错误的，出错的原因在于第二次运算找错了对象.

(2) 运算 $r_{i} + r_{j}$ 与 $r_{j} + r_{i}$ 是有区别的，前者是第 i 行加上第 j 行对应元素，第 i 行变，而第 j 行不变；后者是第 j 行加上第 i 行对应元素，第 j 行变，而第 i 行不变。记号 $r_{i} + kr_{j}$ 也不能写作 $kr_{j} + r_{i}$ （这里不能套用加法交换律）。

(3) 求高阶行列式的一般步骤是：

① 根据行列式特点判断是否可以化成如下所述形式：

a. 某行(列)元素全为 0

b. 两行(列)完全相同

c. 两行(列)元素成比例

只要满足 a, b, c 其中之一条，此行列式值即为 0. 如：

$$
\left| \begin{array}{c c c c} {a} & {b} & {c} & {1} \\ {b} & {c} & {a} & {1} \\ {c} & {a} & {b} & {1} \\ {\frac {b + c}{2}} & {\frac {c + a}{2}} & {\frac {a + b}{2}} & {1} \end{array} \right| \xlongequal {r _ {3} + r _ {2}} \left| \begin{array}{c c c c} {a} & {b} & {c} & {1} \\ {b} & {c} & {a} & {1} \\ {c + b} & {a + c} & {b + a} & {2} \\ {\frac {b + c}{2}} & {\frac {c + a}{2}} & {\frac {a + b}{2}} & {1} \end{array} \right| \xlongequal {\text {因为} r _ {3} = 2 r _ {4}} 0
$$

又如：

$$
\left| \begin{array}{r r r r} {3} & {2} & {4} & {7} \\ {2} & {- 2} & {4} & {- 5} \\ {2} & {1} & {2} & {3} \\ {5} & {0} & {8} & {2} \end{array} \right| \xlongequal {r _ {1} + r _ {2}} \left| \begin{array}{r r r r} {5} & {0} & {8} & {2} \\ {2} & {- 2} & {4} & {- 5} \\ {2} & {1} & {2} & {3} \\ {5} & {0} & {8} & {2} \end{array} \right| \xlongequal {\text {因为} r _ {1} = r _ {4}} 0
$$

② 不容易得到或得不到①所述形式，则利用性质将其化为上或下三角形式.
(4) 任何行列式均可用 $r_{i} + kr_{j}$ (或 $c_{i} + kc_{j}$ ) 把它化为上或下三角形行列式.
例 1-11 解方程

$$
\left| \begin{array}{c c c c} 1 & 4 & 3 & 2 \\ 2 & x + 4 & 6 & 4 \\ 3 & - 2 & x & 1 \\ - 3 & 2 & 5 & - 1 \end{array} \right| = 0
$$

解 因为

$$
\left| \begin{array}{c c c c} 1 & 4 & 3 & 2 \\ 2 & x + 4 & 6 & 4 \\ 3 & - 2 & x & 1 \\ - 3 & 2 & 5 & - 1 \end{array} \right| \frac {r _ {2} - 2 r _ {1}}{r _ {3} + r _ {4}} \left| \begin{array}{c c c c} 1 & 4 & 3 & 2 \\ 0 & x - 4 & 0 & 0 \\ 0 & 0 & x + 5 & 0 \\ - 3 & 2 & 5 & - 1 \end{array} \right|
$$

$$
\frac { \begin{array}{c} c _ {1} - 3 c _ {4} \\ c _ {2} + 2 c _ {4} \end{array} }{c _ {3} + 5 c _ {4}} \left| \begin{array}{c c c c} - 5 & 8 & 1 3 & 2 \\ 0 & x - 4 & 0 & 0 \\ 0 & 0 & x + 5 & 0 \\ 0 & 0 & 0 & - 1 \end{array} \right| = 5 (x - 4) (x + 5)
$$

原方程即为 $5(x - 4)(x + 5) = 0$ ，得原方程的解为 $x_{1} = 4, x_{2} = -5.$ 

例1-12 证明范德蒙德(Vandermonde)行列式满足如下等式,其中记号“II”表示全体同类因子的乘积.

$$
D _ {n} = \left| \begin{array}{c c c c} 1 & 1 & \dots & 1 \\ x _ {1} & x _ {2} & \dots & x _ {n} \\ x _ {1} ^ {2} & x _ {2} ^ {2} & \dots & x _ {n} ^ {2} \\ \vdots & \vdots & & \vdots \\ x _ {1} ^ {n - 1} & x _ {2} ^ {n - 1} & \dots & x _ {n} ^ {n - 1} \end{array} \right| = \prod_ {n \geqslant i > j \geqslant 1} (x _ {i} - x _ {j})
$$

证明

$$
D _ {n} \frac {r _ {i} - x _ {1} r _ {i - 1}}{i = n , n - 1 , \cdots , 2} \left| \begin{array}{c c c c} 1 & 1 & \dots & 1 \\ 0 & x _ {2} - x _ {1} & \dots & x _ {n} - x _ {1} \\ 0 & x _ {2} (x _ {2} - x _ {1}) & \dots & x _ {n} (x _ {n} - x _ {1}) \\ \vdots & \vdots & & \vdots \\ 0 & x _ {2} ^ {n - 2} (x _ {2} - x _ {1}) & \dots & x _ {n} ^ {n - 2} (x _ {n} - x _ {1}) \end{array} \right|
$$

$$
\begin{array}{r l} & {\frac {\text {把第1列展开然后把每列的}}{\text {公因子} x _ {i} - x _ {1} \text {提出}} (x _ {2} - x _ {1}) \dots (x _ {n} - x _ {1}) \left| \begin{array}{c c c c} {1} & {1} & {\dots} & {1} \\ {x _ {2}} & {x _ {3}} & {\dots} & {x _ {n}} \\ {x _ {2} ^ {2}} & {x _ {3} ^ {2}} & {\dots} & {x _ {n} ^ {2}} \\ {\vdots} & {\vdots} & & {\vdots} \\ {x _ {2} ^ {n - 2}} & {x _ {3} ^ {n - 2}} & {\dots} & {x _ {n} ^ {n - 2}} \end{array} \right|} \\ & {\frac {\text {重复前}}{\text {面两步}} (x _ {n} - x _ {1}) \dots (x _ {2} - x _ {1}) (x _ {n} - x _ {2}) \dots (x _ {3} - x _ {2}) \dots (x _ {n} - x _ {n - 2}) (x _ {n - 1} - x _ {n - 2}) D _ {2}} \end{array}
$$

而 $D_{2} = \left| \begin{array}{cc}1 & 1\\ x_{n - 1} & x_{n} \end{array} \right|$ ，所以

$$
\begin{array}{r l} D _ {n} & = (x _ {n} - x _ {1}) \dots (x _ {2} - x _ {1}) (x _ {n} - x _ {2}) \dots (x _ {3} - x _ {2}) \dots (x _ {n} - x _ {n - 1}) \\ & = \prod_ {n \geqslant i > j \geqslant 1} (x _ {i} - x _ {j}) \end{array}
$$

## § 1.4* 行列式的计算

行列式的阶数可从2到 $n$ 阶，各个元素值又是任意的，而且有的行列式还是代数行列式（即用符号表示的行列式），特点更是层出不穷；不讲究方法，不找规律，求解行列式值如同在黑暗中摸索，很难求得正确结果。本书专门安排这一节内容供大家学习，有助于提高计算能力。在讲述行列式性质时已经列举了好多求解行列式的方法，在这里综合罗列，便于读者查阅和总结规律。

## 一、三角形法

此法是利用性质将行列式化为上(或下)三角行列式,从而得其值.

例1-13 计算

$$
D = \left| \begin{array}{c c c c c} 1 & a & a & \dots & a \\ a & a & a & \dots & a \\ a & a & 3 & \dots & a \\ \vdots & \vdots & \vdots & & \vdots \\ a & a & a & \dots & n \end{array} \right|
$$

解 若 $a=1$ 或 $3,4,\cdots,n$ 则行列式值为 0，否则将第 $1,3,4,\cdots,n$ 行分别减去第 2 行，得

$$
D = \left| \begin{array}{c c c c c} 1 - a & 0 & 0 & \dots & 0 \\ a & a & a & \dots & a \\ 0 & 0 & 3 - a & \dots & 0 \\ \vdots & \vdots & \vdots & & \vdots \\ 0 & 0 & 0 & \dots & n - a \end{array} \right|
$$

再按第1行展开即可得

$$
D = (1 - a) \left| \begin{array}{c c c c} a & a & \dots & a \\ 0 & 3 - a & \dots & 0 \\ \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & n - a \end{array} \right| = a (1 - a) \prod_ {k = 3} ^ {n} (k - a)
$$

例1-14 计算

$$
D = \left| \begin{array}{c c c c c} x _ {1} & a & a & \dots & a \\ a & x _ {2} & a & \dots & a \\ a & a & x _ {3} & \dots & a \\ \vdots & \vdots & \vdots & & \vdots \\ a & a & a & \dots & x _ {n} \end{array} \right| (x _ {k} \neq a, k = 1, 2, \dots , n)
$$

解 第1行乘以 $(-1)$ 分别加到其余各行，得

$$
D = \left| \begin{array}{c c c c c} x _ {1} & a & a & \dots & a \\ a - x _ {1} & x _ {2} - a & 0 & \dots & 0 \\ a - x _ {1} & 0 & x _ {3} - a & \dots & 0 \\ \vdots & \vdots & \vdots & & \vdots \\ a - x _ {1} & 0 & 0 & \dots & x _ {n} - a \end{array} \right|
$$

从第1列，第2列，…，第 $n$ 列分别提取 $x_{1} - a, x_{2} - a, \dots, x_{n} - a$ ，得

$$
D = (x _ {1} - a) (x _ {2} - a) \dots (x _ {n} - a) \cdot \left| \begin{array}{c c c c c} \frac {x _ {1}}{x _ {1} - a} & \frac {a}{x _ {2} - a} & \frac {a}{x _ {3} - a} & \dots & \frac {a}{x _ {n} - a} \\ - 1 & 1 & 0 & \dots & 0 \\ - 1 & 0 & 1 & \dots & 0 \\ \vdots & \vdots & \vdots & & \vdots \\ - 1 & 0 & 0 & \dots & 1 \end{array} \right|
$$

把所有各列加到第1列，考虑到 $\frac{x_1}{x_1 - a} = 1 + \frac{a}{x_1 - a}$ ，得

$$
D = \left(x _ {1} - a\right) \left(x _ {2} - a\right) \dots \left(x _ {n} - a\right) \cdot \left| \begin{array}{c c c c c} 1 + \sum_ {i = 1} ^ {n} \frac {a}{x _ {i} - a} & \frac {a}{x _ {2} - a} & \frac {a}{x _ {3} - a} & \dots & \frac {a}{x _ {n} - a} \\ 0 & 1 & 0 & \dots & 0 \\ 0 & 0 & 1 & \dots & 0 \\ \vdots & \vdots & \vdots & & \vdots \\ 0 & 0 & 0 & \dots & 1 \end{array} \right|
$$

$$
\begin{array}{l} = (x _ {1} - a) (x _ {2} - a) \dots (x _ {n} - a) \cdot \left(1 + \sum_ {i = 1} ^ {n} \frac {a}{x _ {i} - a}\right) \\ = a (x _ {1} - a) (x _ {2} - a) \dots (x _ {n} - a) \cdot \left(\frac {1}{a} + \frac {1}{x _ {1} - a} + \frac {1}{x _ {2} - a} + \dots + \frac {1}{x _ {n} - a}\right) \end{array}
$$

## 二、降阶法

此法是利用递推定义式或性质1.7将行列式降至二阶或三阶，从而求得值.如：

$$
\left| \begin{array}{c c c c} 5 & 0 & 3 & 2 \\ 4 & 3 & 2 & 5 \\ 3 & 0 & 1 & 0 \\ 2 & 0 & 4 & 0 \end{array} \right|
$$

此行列式第2列0元素较多，可按此列展开从而变为一个三阶行列式，再往下求得值为60，读者可自行找习题练习，在此不再举例.

## 三、升阶法

下例介绍的是加边升阶法.

例1-15 计算

$$
D = \left| \begin{array}{c c c c} a _ {1} & x _ {2} & x _ {3} & x _ {4} \\ x _ {1} & a _ {2} & x _ {3} & x _ {4} \\ x _ {1} & x _ {2} & a _ {3} & x _ {4} \\ x _ {1} & x _ {2} & x _ {3} & a _ {4} \end{array} \right|
$$

解 显然 $D$ 与如下行列式相等

$$
D = \left| \begin{array}{c c c c c} 1 & 0 & 0 & 0 & 0 \\ 1 & a _ {1} & x _ {2} & x _ {3} & x _ {4} \\ 1 & x _ {1} & a _ {2} & x _ {3} & x _ {4} \\ 1 & x _ {1} & x _ {2} & a _ {3} & x _ {4} \\ 1 & x _ {1} & x _ {2} & x _ {3} & a _ {4} \end{array} \right|
$$

然后把第2列、第3列、第4列、第5列分别减去第1列的 $x_{1}$ 倍、 $x_{2}$ 倍、 $x_{3}$ 倍、 $x_{4}$ 倍，得

$$
D = \left| \begin{array}{c c c c c} 1 & - x _ {1} & - x _ {2} & - x _ {3} & - x _ {4} \\ 1 & a _ {1} - x _ {1} & 0 & 0 & 0 \\ 1 & 0 & a _ {2} - x _ {2} & 0 & 0 \\ 1 & 0 & 0 & a _ {3} - x _ {3} & 0 \\ 1 & 0 & 0 & 0 & a _ {4} - x _ {4} \end{array} \right|
$$

按第1列展开，得

$$
\begin{array}{r l} D & = (a _ {1} - x _ {1}) (a _ {2} - x _ {2}) (a _ {3} - x _ {3}) (a _ {4} - x _ {4}) \\ & + x _ {1} (a _ {2} - x _ {2}) (a _ {3} - x _ {3}) (a _ {4} - x _ {4}) + x _ {2} (a _ {1} - x _ {1}) (a _ {3} - x _ {3}) (a _ {4} - x _ {4}) \\ & + x _ {3} (a _ {1} - x _ {1}) (a _ {2} - x _ {2}) (a _ {4} - x _ {4}) + x _ {4} (a _ {1} - x _ {1}) (a _ {2} - x _ {2}) (a _ {3} - x _ {3}) \end{array}
$$

加边升阶法的一般方法是

$$
\left| \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right| = \left| \begin{array}{c c c c c} 1 & 0 & 0 & \dots & 0 \\ b _ {1} & a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ b _ {2} & a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & \vdots & & \vdots \\ b _ {n} & a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right|
$$

该法关键是适当选取 $b_{1}, b_{2}, \cdots, b_{n}$ , 以便计算右边的行列式.

四、和、差、乘积法

例1-16 计算

$$
D = \left| \begin{array}{l l l} x _ {1} + y _ {1} z _ {1} & x _ {2} + y _ {1} z _ {2} & x _ {3} + y _ {1} z _ {3} \\ x _ {1} + y _ {2} z _ {1} & x _ {2} + y _ {2} z _ {2} & x _ {3} + y _ {2} z _ {3} \\ x _ {1} + y _ {3} z _ {1} & x _ {2} + y _ {3} z _ {2} & x _ {3} + y _ {3} z _ {3} \end{array} \right|
$$

解 把 $D$ 按第1列拆成两个行列式之和，得

$$
D = \left| \begin{array}{l l l} x _ {1} & x _ {2} + y _ {1} z _ {2} & x _ {3} + y _ {1} z _ {3} \\ x _ {1} & x _ {2} + y _ {2} z _ {2} & x _ {3} + y _ {2} z _ {3} \\ x _ {1} & x _ {2} + y _ {3} z _ {2} & x _ {3} + y _ {3} z _ {3} \end{array} \right| + \left| \begin{array}{l l l} y _ {1} z _ {1} & x _ {2} + y _ {1} z _ {2} & x _ {3} + y _ {1} z _ {3} \\ y _ {2} z _ {1} & x _ {2} + y _ {2} z _ {2} & x _ {3} + y _ {2} z _ {3} \\ y _ {3} z _ {1} & x _ {2} + y _ {3} z _ {2} & x _ {3} + y _ {3} z _ {3} \end{array} \right| = D _ {1} + D _ {2}
$$

$D_{1}$ 再拆，可得

$$
\begin{array}{r l} D _ {1} & = \left| \begin{array}{c c c} x _ {1} & x _ {2} & x _ {3} + y _ {1} z _ {3} \\ x _ {1} & x _ {2} & x _ {3} + y _ {2} z _ {3} \\ x _ {1} & x _ {2} & x _ {3} + y _ {3} z _ {3} \end{array} \right| + \left| \begin{array}{c c c} x _ {1} & y _ {1} z _ {2} & x _ {3} + y _ {1} z _ {3} \\ x _ {1} & y _ {2} z _ {2} & x _ {3} + y _ {2} z _ {3} \\ x _ {1} & y _ {3} z _ {2} & x _ {3} + y _ {3} z _ {3} \end{array} \right| \\ & = 0 + \left| \begin{array}{c c c} x _ {1} & y _ {1} z _ {2} & x _ {3} \\ x _ {1} & y _ {2} z _ {2} & x _ {3} \\ x _ {1} & y _ {3} z _ {2} & x _ {3} \end{array} \right| + \left| \begin{array}{c c c} x _ {1} & y _ {1} z _ {2} & y _ {1} z _ {3} \\ x _ {1} & y _ {2} z _ {2} & y _ {2} z _ {3} \\ x _ {1} & y _ {3} z _ {2} & y _ {3} z _ {3} \end{array} \right| = 0 \end{array}
$$

同理， $D_{2}$ 也可再拆，得 $D_{2}=0$ ，所以 D=0。

例1-17 计算

$$
D _ {n} = \left| \begin{array}{c c c c} a _ {1} - y & a _ {2} & \dots & a _ {n} \\ a _ {1} & a _ {2} - y & \dots & a _ {n} \\ a _ {1} & a _ {2} & \dots & a _ {n} \\ \vdots & \vdots & & \vdots \\ a _ {1} & a _ {2} & \dots & a _ {n} - y \end{array} \right|
$$

解

$$
\begin{array}{l} D _ {n} = \left| \begin{array}{c c c c c} a _ {1} - y & a _ {2} - 0 & \dots & a _ {n} - 0 \\ a _ {1} - 0 & a _ {2} - y & \dots & a _ {n} - 0 \\ a _ {1} - 0 & a _ {2} - 0 & \dots & a _ {n} - 0 \\ \vdots & \vdots & & \vdots \\ a _ {1} - 0 & a _ {2} - 0 & \dots & a _ {n} - y \end{array} \right| \\ = \left| \begin{array}{c c c c} - y & 0 & \dots & 0 \\ 0 & - y & \dots & 0 \\ \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & - y \end{array} \right| + \left| \begin{array}{c c c c} a _ {1} & 0 & \dots & 0 \\ a _ {1} & - y & \dots & 0 \\ \vdots & \vdots & & \vdots \\ a _ {1} & 0 & \dots & - y \end{array} \right| + \dots + \left| \begin{array}{c c c c} - y & 0 & \dots & a _ {n} \\ 0 & - y & \dots & a _ {n} \\ \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & a _ {n} \end{array} \right| \\ = (- y) ^ {n} + (- y) ^ {n - 1} a _ {1} + \dots + (- y) ^ {n - 1} a _ {n} \\ = (- y) ^ {n} \left[ 1 - \sum_ {i = 1} ^ {n} \frac {a _ {i}}{y} \right] \end{array}
$$

注意 在将行列式分解为多个行列式之和时,行列式值为0的没有写出.

例1-18 计算

$$
D _ {n} = \left| \begin{array}{c c c c} x _ {1} + y _ {1} & x _ {1} + y _ {2} & \dots & x _ {1} + y _ {n} \\ x _ {2} + y _ {1} & x _ {2} + y _ {2} & \dots & x _ {2} + y _ {n} \\ \vdots & \vdots & & \vdots \\ x _ {n} + y _ {1} & x _ {n} + y _ {2} & \dots & x _ {n} + y _ {n} \end{array} \right| (n \geqslant 2)
$$

解 本例将一个行列式分解为两个行列式之积,要用到矩阵乘法及其方阵的行列式的运算规律 $(|AB|=|A|\cdot|B|)$ 的知识,读者可在学了矩阵这一章内容后再来观察此法.

$$
\begin{array}{r l} D _ {n} & = \left| \begin{array}{c c c c c} x _ {1} & 1 & 0 & \dots & 0 \\ x _ {2} & 1 & 0 & \dots & 0 \\ \vdots & \vdots & \vdots & & \vdots \\ x _ {n} & 1 & 0 & \dots & 0 \end{array} \right| \cdot \left| \begin{array}{c c c c} 1 & 1 & \dots & 1 \\ y _ {1} & y _ {2} & \dots & y _ {n} \\ 0 & 0 & \dots & 0 \\ \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & 0 \end{array} \right| \\ & = \left\{ \begin{array}{l l} 0, n > 2 \\ (x _ {1} - x _ {2}) (y _ {2} - y _ {1}), n = 2 \end{array} \right. \end{array}
$$

## 五、递推、归纳法

例1-19 计算

$$
D _ {n} = \left| \begin{array}{c c c c c c} a + b & a b & 0 & \dots & 0 & 0 \\ 1 & a + b & a b & \dots & 0 & 0 \\ 0 & 1 & a + b & \dots & 0 & 0 \\ \vdots & \vdots & \vdots & & \vdots & \vdots \\ 0 & 0 & 0 & \dots & 1 & a + b \end{array} \right|
$$

解 按第1行展开，得

$$
\begin{array}{r l} & D _ {n} = (a + b) D _ {n - 1} - a b D _ {n - 2} \\ & \Rightarrow D _ {n} - a D _ {n - 1} = b (D _ {n - 1} - a D _ {n - 2}) \end{array}
$$

按递推关系，得

$$
D _ {n} - a D _ {n - 1} = b ^ {n - 2} (D _ {2} - a D _ {1})
$$

又

$$
D _ {1} = a + b, D _ {2} = a ^ {2} + a b + b ^ {2}
$$

所以

$$
D _ {n} - a D _ {n - 1} = b ^ {n}
$$

同理由展开式，得

$$
D _ {n} - b D _ {n - 1} = a (D _ {n - 1} - b D _ {n - 2})
$$

按递推关系，得

$$
D _ {n} - b D _ {n - 1} = a ^ {n}
$$

从而解得

$$
D _ {n} = \frac {a ^ {n - 1} - b ^ {n + 1}}{a - b}
$$

例1-20 证明

$$
\left| \begin{array}{c c c c c c} \cos \alpha & 1 & 0 & \dots & 0 & 0 \\ 1 & 2 \cos \alpha & 1 & \dots & 0 & 0 \\ 0 & 1 & 2 \cos \alpha & \dots & 0 & 0 \\ \vdots & \vdots & \vdots & & \vdots & \vdots \\ 0 & 0 & 0 & \dots & 1 & 2 \cos \alpha \end{array} \right| = \cos n _ {\alpha}
$$

解 应用数学归纳法：

当 $n = 1$ 时，显然成立.

当 $n = 2$ 时， $D_{2} = \left| \begin{array}{cc}\cos \alpha & 1\\ 1 & 2\cos \alpha \end{array} \right| = 2\cos^{2}\alpha -1 = \cos 2\alpha$ ，等式成立.

假设 $n = k, k - 1 (k = 3, 4, \cdots)$ 时等式成立；当 $n = k + 1$ 时，按最后一行展开有

$$
\begin{array}{r l} D _ {k + 1} & = 2 \cos \alpha \cdot D _ {k} - D _ {k - 1} \frac {\text {归纳}}{\text {假设}} 2 \cos \alpha \cdot \cos k \alpha - \cos (k - 1) \alpha \\ & = 2 \cos \alpha \cdot \cos k \alpha - \cos (k \alpha - \alpha) \\ & = [ \cos (k \alpha + \alpha) + \cos (k \alpha - \alpha) ] - \cos (k \alpha - \alpha) \\ & = \cos (k \alpha + \alpha) = \cos (k + 1) \alpha \end{array}
$$

命题得证.

## 六、换元法

例1-21 利用换元法来计算例1-14中的行列式.

解 可将 $D$ 视作行列式

$$
D _ {n} ^ {\prime} = \left| \begin{array}{c c c c} x _ {1} - a & 0 & \dots & 0 \\ 0 & x _ {2} - a & \dots & 0 \\ \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & x _ {n} - a \end{array} \right| = \prod_ {i = 1} ^ {n} (x _ {i} - a)
$$

中每个元素加上 $a$ 所得，因此

$$
\begin{array}{r l} D _ {n} & = \prod_ {i = 1} ^ {n} (x _ {i} - a) + a \sum_ {j = 1} ^ {n} \frac {\prod_ {i = 1} ^ {n} (x _ {i} - a)}{x _ {j} - a} \\ & = a \prod_ {i = 1} ^ {n} (x _ {i} - a) \left(\frac {1}{a} + \sum_ {j = 1} ^ {n} \frac {1}{x _ {j} - a}\right) \end{array}
$$

此结果与例1-14中的结果一致.其计算方法主要是不断地利用性质1.5将 $D$ 分解为 $D^{\prime}$ 与 $\pmb{n}$ 个相同结构的行列式之和，在这里没有写出，读者可试着自行写出.

## § 1.5 克莱姆(Cramer)法则

对于未知量个数与方程个数相同的线性方程组，在一定条件下它的解可以用 n 阶行列式表示。如对于含有 n 个未知量 $x_{1}, x_{2}, \cdots, x_{n}$ 的 n 个线性方程的方程组

$$
\left\{ \begin{array}{l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \dots + a _ {1 n} x _ {n} = b _ {1} \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \dots + a _ {2 n} x _ {n} = b _ {2} \\ \dots \dots \\ a _ {n 1} x _ {1} + a _ {n 2} x _ {2} + \dots + a _ {n n} x _ {n} = b _ {n} \end{array} \right.\tag{1-7}
$$

可用如下克莱姆法则求解.

如果线性方程组(1-7)的系数行列式不等于零，即

$$
D = \left| \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right| \neq 0
$$

则方程组(1-7)有唯一解

$$
x _ {1} = \frac {D _ {1}}{D}, x _ {2} = \frac {D _ {2}}{D}, \dots , x _ {n} = \frac {D _ {n}}{D}\tag{1-8}
$$

其中 $D_{j}(j=1,2,\cdots,n)$ 是把系数行列式 D 中第 j 列的元素用方程组右端的常数项代替后所得到的 n 阶行列式. 即

$$
D _ {i} = \left| \begin{array}{c c c c c c c} a _ {1 1} & \dots & a _ {1, j - 1} & b _ {1} & a _ {1, j + 1} & \dots & a _ {1 n} \\ a _ {2 1} & \dots & a _ {2, j - 1} & b _ {2} & a _ {2, j + 1} & \dots & a _ {2 n} \\ \vdots & & \vdots & \vdots & \vdots & & \vdots \\ a _ {n 1} & \dots & a _ {n, j - 1} & b _ {n} & a _ {n, j + 1} & \dots & a _ {n n} \end{array} \right| \xrightarrow [ \text {展开} ]{\text {按第} j \text {列}} \sum_ {k = 1} ^ {n} b _ {k} A _ {k j}
$$

证明 用 D 中第 j 列元素的代数余子式 $A_{1j}, A_{2j}, \cdots, A_{nj}$ 依次乘方程组 (1-7) 的 n 个方程，再把它们相加，且合并 $x_{1}, x_{2}, \cdots, x_{j}, \cdots, x_{n}$ 的系数得

$$
\left(\sum_ {k = 1} ^ {n} a _ {k 1} A _ {k j}\right) x _ {1} + \left(\sum_ {k = 1} ^ {n} a _ {k 2} A _ {k j}\right) x _ {2} + \dots + \left(\sum_ {k = 1} ^ {n} a _ {k j} A _ {k j}\right) x _ {j} + \dots + \left(\sum_ {k = 1} ^ {n} a _ {k n} A _ {k j}\right) x _ {n} = \sum_ {k = 1} ^ {n} b _ {k} A _ {k j}
$$

根据代数余子式的重要性质可知，上式中 $x_{j}$ 的系数等于行列式值 $D$ ，而其余 $x_{i}(i\neq j)$ 的系数均为零；又等式的右端就是 $D_{j}$ ，于是

$$
D x _ {j} = D _ {j}, \quad (j = 1, 2, \dots , n)\tag{1 - 9}
$$

当 $D \neq 0$ 时，方程组(1-9)有唯一的一个解(1-8).

由于方程组(1-9)是由方程组(1-7)经数乘及加法两种运算而得,故方程组(1-7)与方程组(1-9)同解.显然,当 $D\neq0$ 时,方程组(1-9)有唯一解,故它也是方程组(1-7)的唯一解.

例1-22 解线性方程组

$$
\left\{ \begin{array}{l} 3 x _ {1} + 2 x _ {2} + 5 x _ {3} = 2 \\ x _ {2} + x _ {3} + 2 x _ {4} = 7 \\ x _ {1} + x _ {2} + x _ {3} + x _ {4} = 5 \\ - x _ {1} + x _ {2} - x _ {4} = - 2 \end{array} \right.
$$

解 先求系数行列式 D 的值

$$
D = \left| \begin{array}{c c c c} 3 & 2 & 5 & 0 \\ 0 & 1 & 1 & 2 \\ 1 & 1 & 1 & 1 \\ - 1 & 1 & 0 & - 1 \end{array} \right| = 1 3
$$

因为 $D \neq 0$ ，所以再求其他行列式的值。

$$
D _ {1} = \left| \begin{array}{c c c c} 2 & 2 & 5 & 0 \\ 7 & 1 & 1 & 2 \\ 5 & 1 & 1 & 1 \\ - 2 & 1 & 0 & - 1 \end{array} \right| = 1 3, \quad D _ {2} = \left| \begin{array}{c c c c} 3 & 2 & 5 & 0 \\ 0 & 7 & 1 & 2 \\ 1 & 5 & 1 & 1 \\ - 1 & - 2 & 0 & - 1 \end{array} \right| = 2 6
$$

$$
D _ {3} = \left| \begin{array}{c c c c} 3 & 2 & 2 & 0 \\ 0 & 1 & 7 & 2 \\ 1 & 1 & 5 & 1 \\ - 1 & 1 & - 2 & - 1 \end{array} \right| = - 1 3, D _ {1} = \left| \begin{array}{c c c c} 3 & 2 & 5 & 2 \\ 0 & 1 & 1 & 7 \\ 1 & 1 & 1 & 5 \\ - 1 & 1 & 0 & - 2 \end{array} \right| = 3 9
$$

于是得 $x_{1} = \frac{D_{1}}{D} = 1, x_{2} = \frac{D_{2}}{D} = 2, x_{3} = \frac{D_{3}}{D} = -1, x_{4} = \frac{D_{4}}{D} = 3.$ 

注意 用克莱姆法则求解线性方程组时,先要判断此方程组的方程个数与未知数的个数是否相等,只有相等才能用此法则.在相等的条件下,然后再求系数行列式的值;若不为0,则有(1-8)式表示的唯一解;若为0,则要学了后面几章后再来判断解的情况.

## 二、电路计算实例

例1-23 求图1-3所示电路的各支路电流.

分析与解 此电路有三条支路,根据基尔霍夫电流定律(KCL)可得节点a的电流方程

$$
I _ {1} = I _ {2} + I _ {3}\tag{①}
$$

再根据基尔霍夫电压定律(KVL)可得
对回路 $L_{1}: 2I_{1} + 3I_{2} + 5 - 14 = 0$ …… ②
对回路 $L_{2}: 4I_{3} - 5 - 3I_{2} = 0$ …… ③

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/0044008a5136a60fa6c8e53d21323e8ac45e61174704c223b4700a601fdcec1a.jpg)



图1-3


联立求解方程组：

$$
\left\{ \begin{array}{l} I _ {1} - I _ {2} - I _ {3} = 0 \\ 2 I _ {1} + 3 I _ {2} = 9 \\ - 3 I _ {2} + 4 I _ {3} = 5 \end{array} \right.
$$

$$
D = \left| \begin{array}{c c c} 1 & - 1 & - 1 \\ 2 & 3 & 0 \\ 0 & - 3 & 4 \end{array} \right| = 1 2 + 6 + 8 = 2 6, \quad D _ {1} = \left| \begin{array}{c c c} 0 & - 1 & - 1 \\ 9 & 3 & 0 \\ 5 & - 3 & 4 \end{array} \right| = 2 7 + 1 5 + 3 6 = 7 8
$$

$$
D _ {2} = \left| \begin{array}{c c c} 1 & 0 & - 1 \\ 2 & 9 & 0 \\ 0 & 5 & 4 \end{array} \right| = 3 6 - 1 0 = 2 6,
$$

$$
D _ {3} = \left| \begin{array}{c c c} 1 & - 1 & 0 \\ 2 & 3 & 9 \\ 0 & - 3 & 5 \end{array} \right| = 1 5 + 2 7 + 1 0 = 5 2
$$

得

$$
I _ {1} = \frac {D _ {1}}{D} = 3 (\mathrm{A}), I _ {2} = \frac {D _ {2}}{D} = 1 (\mathrm{A}), I _ {3} = \frac {D _ {3}}{D} = 2 (\mathrm{A})
$$

例1-24 直流电桥电路如图1-4所示，图中 $R_{1} \sim R_{4}$ 为桥臂电阻（阻值已知）， $ab$ 支路接电流源 $I_{s} = 1\mathrm{A}$ . $cd$ 支路接检流计 $G$ ，其内阻为 $R_{G}$ . 试用支路电流法求通过检流计的电流 $I_{G}$ .

解 电桥电路有支路数 6 条, 节点数 4 个, 由于电流源电流 $I_{s}$ 已知, 故只需列出 5 个独立方程, 具体有

节点 $a$ 

节点 $b$ 

$$
I _ {\mathrm{s}} = I _ {1} + I _ {3}
$$

$$
I _ {2} + I _ {4} = I _ {\mathrm{s}}
$$

节点 $c$ 

$$
I _ {1} = I _ {2} + I _ {G}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/eb8803592dd721dffe27015e63c716e58b753f9fe5de448e952e101317600374.jpg)


网孔 $L_{1}$ 

$$
R _ {1} I _ {1} + R _ {G} I _ {G} - R _ {3} I _ {3} = 0
$$

网孔 $L_{2}$ 

$$
R _ {2} I _ {2} - R _ {4} I _ {4} - R _ {G} I _ {G} = 0
$$

联立求解方程组：

$$
\left\{ \begin{array}{l} I _ {1} + I _ {3} = I _ {S} \\ I _ {2} + I _ {4} = I _ {S} \\ I _ {1} - I _ {2} - I _ {G} = 0 \\ R _ {1} I _ {1} - R _ {3} I _ {3} + R _ {G} I _ {G} = 0 \\ R _ {2} I _ {2} - R _ {4} I _ {4} - R _ {G} I _ {G} = 0 \end{array} \right.
$$


图1-4


$$
D = \left| \begin{array}{c c c c c} 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & 1 & 0 \\ 1 & - 1 & 0 & 0 & - 1 \\ R _ {1} & 0 & - R _ {3} & 0 & R _ {G} \\ 0 & R _ {2} & 0 & - R _ {1} & - R _ {G} \end{array} \right|
$$

$$
\frac {c _ {1} - c _ {3}}{c _ {2} - c _ {4}} \left| \begin{array}{c c c c c} 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 1 & - 1 & 0 & 0 & - 1 \\ R _ {1} + R _ {3} & 0 & - R _ {3} & 0 & R _ {G} \\ 0 & R _ {2} + R _ {4} & 0 & - R _ {4} & - R _ {G} \end{array} \right|
$$

$$
\xlongequal {\text {按第1行展开}} (- 1) ^ {1 - 3} \times 1 \times \left| \begin{array}{c c c c} {0} & {0} & {1} & {0} \\ {1} & {- 1} & {0} & {- 1} \\ {R _ {1} + R _ {3}} & {0} & {0} & {R _ {G}} \\ {0} & {R _ {2} + R _ {4}} & {- R _ {4}} & {- R _ {G}} \end{array} \right|
$$

$$
\begin{array}{r l} & {\xrightarrow {\text {按第1行展开}} (- 1) ^ {1 - 3} \times 1 \times \left| \begin{array}{c c c} {1} & {- 1} & {- 1} \\ {R _ {1} + R _ {3}} & {0} & {R _ {G}} \\ {0} & {R _ {2} + R _ {4}} & {- R _ {G}} \end{array} \right|} \\ & {= - (R _ {1} + R _ {3}) (R _ {2} + R _ {4}) - (R _ {2} + R _ {4}) R _ {G} - (R _ {1} + R _ {3}) R _ {G}} \\ & {= - [ R _ {G} (R _ {1} + R _ {2} + R _ {3} + R _ {4}) + (R _ {1} + R _ {3}) (R _ {2} + R _ {4}) ]} \end{array}
$$

$$
D _ {G} = \left| \begin{array}{c c c c c} 1 & 0 & 1 & 0 & I _ {S} \\ 0 & 1 & 0 & 1 & I _ {S} \\ 1 & - 1 & 0 & 0 & 0 \\ R _ {1} & 0 & - R _ {3} & 0 & 0 \\ 0 & R _ {2} & 0 & - R _ {4} & 0 \end{array} \right| \overset {c _ {1} - c _ {3}} {\underset {c _ {2} - c _ {4}} {=}} \left| \begin{array}{c c c c c} 0 & 0 & 1 & 0 & I _ {S} \\ 0 & 0 & 0 & 1 & I _ {S} \\ 1 & - 1 & 0 & 0 & 0 \\ R _ {1} + R _ {3} & 0 & - R _ {3} & 0 & 0 \\ 0 & R _ {2} + R _ {4} & 0 & - R _ {4} & 0 \end{array} \right|
$$

$$
\xlongequal {\text {按第5列展开}} (- 1) ^ {1 + 5} \times I _ {s} \times \left| \begin{array}{c c c c} {0} & {0} & {0} & {1} \\ {1} & {- 1} & {0} & {0} \\ {R _ {1} + R _ {3}} & {0} & {- R _ {3}} & {0} \\ {0} & {R _ {2} + R _ {4}} & {0} & {- R _ {4}} \end{array} \right| +
$$

$$
(- 1) ^ {2 + 5} \times I _ {s} \times \left| \begin{array}{c c c c} 0 & 0 & 1 & 0 \\ 1 & - 1 & 0 & 0 \\ R _ {1} + R _ {3} & 0 & - R _ {3} & 0 \\ 0 & R _ {2} + R _ {4} & 0 & - R _ {4} \end{array} \right|
$$

$$
= I _ {S} \times (- 1) ^ {1 + 1} \times 1 \times \left| \begin{array}{c c c} 1 & - 1 & 0 \\ R _ {1} + R _ {3} & 0 & - R _ {3} \\ 0 & R _ {2} + R _ {4} & 0 \end{array} \right| -
$$

$$
\begin{array}{r l} & I _ {S} \times (- 1) ^ {1 + 3} \times 1 \times \left| \begin{array}{c c c} 1 & - 1 & 0 \\ R _ {1} + R _ {3} & 0 & 0 \\ 0 & R _ {2} + R _ {4} & - R _ {4} \end{array} \right| \\ & = - I _ {S} R _ {3} (R _ {2} + R _ {4}) - I _ {S} [ - R _ {4} (R _ {1} + R _ {3}) ] \\ & = (- R _ {2} R _ {3} + R _ {1} R _ {4}) I _ {S} \end{array}
$$

$$
I _ {G} = \frac {D _ {G}}{D} = \frac {\left(R _ {2} R _ {3} - R _ {1} R _ {4}\right) I _ {S}}{R _ {G} \left(R _ {1} + R _ {2} + R _ {3} + R _ {4}\right) + \left(R _ {1} + R _ {3}\right) \left(R _ {2} + R _ {4}\right)}
$$

## 小结

行列式是一种重要的数学工具，它不仅广泛应用于数学本身，而且在其他学科和工程技术中也要经常用到。本书中，不仅用它来解线性方程组，而且在研究矩阵、向量的线性相关时也要用到它。

应用行列式时, 常要计算它的值. 计算行列式时一般先利用行列式的性质, 直接或经简单变换后, 判断行列式是否为 0; 若不为 0, 则再用性质, 将行列式化为上三角行列式或下三角行列式或将行列式的某一行或某一列的元素尽可能多地化为零, 然后再按行或按列展开, 最后化为三阶或二阶行列式计算. 对有些特殊行列式用 §1.4 介绍的方法求解较为方便.

应用克莱姆法则解含 $n$ 个未知数、 $n$ 个方程的线性方程组时，先计算它的系数行列式，若系数行列式不等于零，则方程组有唯一解；若系数行列式等于零，或未知数个数与方程个数不相等则较复杂，将在第四章中介绍。

## 习题一

1. 写出下列行列式中 $a_{12}, a_{23}, a_{31}$ 的代数余子式 $A_{12}, A_{23}, A_{31}$ :

(1) 

$$
\left| \begin{array}{c c c} 2 & 1 & 3 \\ 0 & 4 & - 1 \\ 1 & - 2 & 2 \end{array} \right|
$$

(2) 

$$
\left| \begin{array}{c c c c} 4 & - 1 & 3 & 1 \\ 0 & 5 & - 1 & 1 \\ 1 & 4 & 2 & 2 \\ - 2 & 0 & 2 & 1 \end{array} \right|
$$

2. 利用对角线法则计算下列三阶行列式的值：

(1) 

$$
\left| \begin{array}{c c c} 3 & 1 & 7 \\ 2 & 0 & 1 \\ - 1 & 0 & 2 \end{array} \right|
$$

(2) 

$$
\left| \begin{array}{c c c} a & b & c \\ b & c & a \\ c & a & b \end{array} \right|
$$

(3) 

$$
\left| \begin{array}{c c c} \sin \alpha & \cos \alpha & 1 \\ \sin \beta & \cos \beta & 1 \\ \sin \gamma & \cos \gamma & 1 \end{array} \right|
$$

3. 计算下列行列式的值：

(1) 

$$
\left| \begin{array}{c c c c} 4 & 1 & 2 & 4 \\ 1 & 2 & 0 & 2 \\ 1 0 & 5 & 2 & 0 \\ 0 & 1 & 1 & 7 \end{array} \right|
$$

(2) 

$$
\left| \begin{array}{c c c c} 1 & 0 & 0 & 1 \\ - 1 & 3 & 2 & - 1 \\ 2 & 1 & 0 & 2 \\ 0 & 5 & 6 & 2 \end{array} \right|
$$

(3) 

$$
\left| \begin{array}{c c c c c} 0 & 0 & 2 & 0 & 0 \\ 0 & 0 & 4 & - 3 & 0 \\ 0 & 1 & 8 & 1 0 & 0 \\ 5 & 1 1 & 1 2 & 7 & 6 \\ 3 & - 9 & 6 & 2 & 4 \end{array} \right|\tag{4}
$$

$$
\left| \begin{array}{c c c c} a & 1 & 0 & 0 \\ - 1 & b & 1 & 0 \\ 0 & - 1 & c & 1 \\ 0 & 0 & - 1 & d \end{array} \right|
$$

(5) 

$$
\left| \begin{array}{c c c} - a b & a c & a e \\ b d & - c d & d e \\ b f & c f & - e f \end{array} \right|\tag{6}
$$

$$
\left| \begin{array}{c c c} 3 0 1 & 1 & 3 \\ 1 0 2 & 2 & 1 \\ 1 9 9 & 4 & 2 \end{array} \right|
$$

4. 计算 $n$ 阶行列式：

$$
D _ {n} = \left| \begin{array}{c c c c c c} x & a & a & \dots & a & a \\ a & x & a & \dots & a & a \\ \vdots & \vdots & \vdots & & \vdots & \vdots \\ a & a & a & \dots & x & a \\ a & a & a & \dots & a & x \end{array} \right|\tag{1}
$$

(2) $D_{n} = \left| \begin{array}{ccc}a & & 1\\ & \ddots & \\ 1 & & a \end{array} \right|$ ，其中主对角线上的元素都是 $a$ ，未写出的元素都是0

$$
(3) D _ {n} = \left| \begin{array}{c c c c c} 1 & 2 & 2 & \dots & 2 \\ 2 & 2 & 2 & \dots & 2 \\ 2 & 2 & 3 & \dots & 2 \\ \vdots & \vdots & \vdots & & \vdots \\ 2 & 2 & 2 & \dots & n \end{array} \right|\tag{4}
$$

$$
D _ {n} = \left| \begin{array}{c c c c c} 0 & 1 & 0 & \dots & 0 \\ 0 & 0 & 2 & \dots & 0 \\ \vdots & \vdots & \vdots & & \vdots \\ 0 & 0 & 0 & \dots & n - 1 \\ n & 0 & 0 & \dots & 0 \end{array} \right|
$$

(5) $D_{n}=\left|\begin{array}{cccccc}1+a_{1}&1&1&\cdots&1\\1&1+a_{2}&1&\cdots&1\\\vdots&\vdots&\vdots&&\vdots\\1&1&1&\cdots&1+a_{n}\end{array}\right|$ ，其中 $a_{i}\neq0(i=1,2,\cdots,n)$ 

5. 证明：

(1) 

$$
\left| \begin{array}{c c c} a ^ {2} & a b & b ^ {2} \\ 2 a & a + b & 2 b \\ 1 & 1 & 1 \end{array} \right| = (a - b) ^ {3}
$$

(2) 

$$
\left| \begin{array}{c c c c} 0 & a & b & a \\ a & 0 & a & b \\ b & a & 0 & a \\ a & b & a & 0 \end{array} \right| = b ^ {2} (b ^ {2} - 4 a ^ {2})\tag{3}
$$

$$
\left| \begin{array}{c c c} a x + b y & a y + b z & a z + b x \\ a y + b z & a z + b x & a x + b y \\ a z + b x & a x + b y & a y + b z \end{array} \right| = (a ^ {3} + b ^ {3}) \left| \begin{array}{c c c} x & y & z \\ y & z & x \\ z & x & y \end{array} \right|\tag{4}
$$

$$
\left| \begin{array}{c c c c c c} x & - 1 & 0 & \dots & 0 & 0 \\ 0 & x & - 1 & \dots & 0 & 0 \\ \vdots & \vdots & \vdots & & \vdots & \vdots \\ 0 & 0 & 0 & \dots & x & - 1 \\ a _ {n} & a _ {n - 1} & a _ {n - 2} & \dots & a _ {2} & x + a _ {1} \end{array} \right| = x ^ {n} + a _ {1} x ^ {n - 1} + \dots + a _ {n - 1} x + a _ {n}\tag{5}
$$

$$
\left| \begin{array}{c c c c c} 1 & 2 & 3 & \dots & n \\ 1 & 1 + 2 & 3 & \dots & n \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & 2 & 3 & \dots & (n - 1) + n \end{array} \right| = (n - 1)!\tag{6}
$$

$$
\left| \begin{array}{c c c c} 1 & 1 & 1 & 1 \\ a & b & c & d \\ a ^ {2} & b ^ {2} & c ^ {2} & d ^ {2} \\ a ^ {4} & b ^ {4} & c ^ {4} & d ^ {4} \end{array} \right| = (a - b) (a - c) (a - d) (b - c) (b - d) (c - d) (a + b + c + d)
$$

## 6. 解方程：

$$
\left| \begin{array}{c c c c} 1 & 1 & 2 & 3 \\ 1 & 2 - x ^ {2} & 2 & 3 \\ 2 & 3 & 1 & 5 \\ 2 & 3 & 1 & 9 - x ^ {2} \end{array} \right| = 0
$$

7. 已知 $\begin{vmatrix} x & y & z \\ 3 & 0 & 2 \\ 1 & 1 & 1 \end{vmatrix} = 1$ ，求 $\begin{vmatrix} x & y & z \\ 3x + 3 & 3y & 3z + 2 \\ x + 2 & y + 2 & z + 2 \end{vmatrix}$ 的值.

8. 利用克莱姆法则解下列线性方程组：

(1) 

$$
\left\{ \begin{array}{l} 2 x _ {1} + 3 x _ {2} + x _ {3} = - 1 \\ - x _ {1} + x _ {2} + x _ {3} - 2 x _ {4} = 2 \\ 2 x _ {2} - x _ {3} + 4 x _ {4} = 4 \\ 2 x _ {1} - x _ {2} - x _ {3} + 2 x _ {4} = - 4 \end{array} \right.\tag{2}
$$

$$
\left\{ \begin{array}{r l} 5 x _ {1} + 6 x _ {2} & = 1 \\ x _ {1} + 5 x _ {2} + 6 x _ {3} & = 0 \\ x _ {2} + 5 x _ {3} + 6 x _ {4} & = 0 \\ x _ {3} + 5 x _ {4} + 6 x _ {5} & = 0 \\ x _ {4} + 5 x _ {5} & = 1 \end{array} \right.\tag{3}
$$

$$
\left\{ \begin{array}{l l} x _ {1} + x _ {2} + x _ {3} + x _ {4} = 5 \\ x _ {1} + 2 x _ {2} - x _ {3} + 4 x _ {4} = - 2 \\ 2 x _ {1} - 3 x _ {2} - x _ {3} - 5 x _ {4} = - 2 \\ 3 x _ {1} + x _ {2} + 2 x _ {3} + 1 1 x _ {4} = 0 \end{array} \right.
$$

# 第二章 矩阵及其运算

## § 2.1 矩阵

## 一、矩阵的概念

引例 某厂向 3 个商店发送 4 种产品的数量列成表格如下：

单位：件

<table><tr><td>商店\产品</td><td><eq>P_{1}</eq></td><td><eq>P_{2}</eq></td><td><eq>P_{3}</eq></td><td><eq>P_{4}</eq></td></tr><tr><td><eq>S_{1}</eq></td><td>100</td><td>10</td><td>50</td><td>200</td></tr><tr><td><eq>S_{2}</eq></td><td>5</td><td>44</td><td>3</td><td>500</td></tr><tr><td><eq>S_{3}</eq></td><td>37</td><td>90</td><td>91</td><td>2</td></tr></table>

也可用如下简表

$$
\left( \begin{array}{c c c c} 1 0 0 & 1 0 & 5 0 & 2 0 0 \\ 5 & 4 4 & 3 & 5 0 0 \\ 3 7 & 9 0 & 9 1 & 2 \end{array} \right)
$$

来表示.

如果该厂发送产品每月的数量在变化,可用如下形式:

$$
\left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & a _ {1 3} & a _ {1 4} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} & a _ {2 4} \\ a _ {3 1} & a _ {3 2} & a _ {3 3} & a _ {3 4} \end{array} \right)\tag{2 - 1}
$$

其中 $a_{ij}$ 表示工厂向第 $i$ 店发送第 $j$ 种产品的数量，式(2-1)的表示方法在实际中应用极广.下面给出这种表示形式的数学定义.

定义 2.1 由 $m \times n$ 个数 $a_{ij} (i = 1, 2, \cdots, m; j = 1, 2, \cdots, n)$ 排成 m 行 n 列的数表

$$
\left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {m 1} & a _ {m 2} & \dots & a _ {m n} \end{array} \right)\tag{2 - 2}
$$

称为 $m$ 行 $n$ 列矩阵，简称为 $m \times n$ 矩阵，其中 $a_{ij}$ 叫做矩阵的第 $i$ 行第 $j$ 列的元素。一般用大写黑体字母 $\mathbf{A}, \mathbf{B}, \cdots$ 表示矩阵，有时也简记为 $\mathbf{A} = (a_{ij})_{m \times n}$ 或 $\mathbf{A} = (a_{ij})$ 。数表左右用圆括号或中括号均可，但不能没有，也不能用与行列式相同的符号。

例2-14个城市间的单向航线如图2-1所示，若令

$$
a _ {i j} = \left\{ \begin{array}{l l} 1 & \text {从} i \text {市到} j \text {市有} 1 \text {条单向航线} \\ 0 & \text {从} i \text {市到} j \text {市没有单向航线} \end{array} \right.
$$

则用矩阵可表示为

$$
\mathbf {A} = (a _ {i j}) = \left( \begin{array}{c c c c} 0 & 0 & 1 & 0 \\ 1 & 0 & 1 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{array} \right)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/168016be5342aace3bce2908d39ea8196b8c353daebbbf139a281f581619c589.jpg)



图2-1


例2-2 线性方程组

$$
\left\{ \begin{array}{l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \dots + a _ {1 n} x _ {n} = b _ {1} \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \dots + a _ {2 n} x _ {n} = b _ {2} \\ \dots \dots \\ a _ {m 1} x _ {1} + a _ {m 2} x _ {2} + \dots + a _ {m n} x _ {n} = b _ {m} \end{array} \right.
$$

的所有系数可用如下系数矩阵表示：

$$
\mathbf {A} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {m 1} & a _ {m 2} & \dots & a _ {m n} \end{array} \right)
$$

等式右边常数可用如下矩阵表示：

$$
\boldsymbol {b} = \left( \begin{array}{c} b _ {1} \\ b _ {2} \\ \vdots \\ b _ {m} \end{array} \right)
$$

系数和常数可用如下增广矩阵表示：

$$
\boldsymbol {B} = \left( \begin{array}{c c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} & b _ {1} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} & b _ {2} \\ \vdots & \vdots & & \vdots & \vdots \\ a _ {m 1} & a _ {m 2} & \dots & a _ {m n} & b _ {m} \end{array} \right) = (\boldsymbol {A}\tag{b}
$$

## 二、特殊矩阵

1. 零矩阵 元素都是零的矩阵称为零矩阵，记为0.

如： $(0\quad0)$ ， $\begin{pmatrix}0&0\\0&0\end{pmatrix}$ ， $\begin{pmatrix}0&0&0\\0&0&0\end{pmatrix}$ 均为0矩阵.

2. 行矩阵、列矩阵

$1 \times n$ 矩阵 $(a_{1}, a_{2}, \cdots, a_{n})$ 称为行矩阵；

$m \times 1$ 矩阵 $\begin{bmatrix} b_1 \\ b_2 \\ \vdots \\ b_m \end{bmatrix}$ 称为列矩阵.

## 3. 方阵

(1) $m = n$ 时，称 $\mathbf{A} = (a_{ij})_{n\times n}$ 为 $\pmb{n}$ 阶方阵，有时用 $\mathbf{A}_n$ 表示；

(2) 对角阵 不在主对角线上的元素全是零的方阵称为对角阵, 一般形式为

$$
\left| \begin{array}{c c c c} \lambda_ {1} & & & \mathbf {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \mathbf {0} & & & \lambda_ {n} \end{array} \right|
$$

其中主对角线上的元素是 $\lambda_{i}(i=1,2,\cdots,n)$ ，未写出的元素都是零.

(3) 单位阵 E 主对角线上的元素全是 1 的对角阵称为单位阵, 即

$$
\left| \begin{array}{c c c c} 1 & & & \mathbf {0} \\ & 1 & & \\ & & \ddots & \\ \mathbf {0} & & & 1 \end{array} \right|
$$

用 $E_{n}$ 表示 (n 为单位阵的阶数)，在不引起混淆的情况下，简记为 E.

(4) 三角阵 主对角线以下的元素全为零的方阵称为上三角阵, 其一般形式为

$$
\left| \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ & a _ {2 2} & \dots & a _ {2 n} \\ & & \ddots & \vdots \\ \mathbf {0} & & & a _ {n n} \end{array} \right|
$$

主对角线以上的元素全为零的方阵称为下三角阵，其一般形式为

$$
\left| \begin{array}{c c c c} b _ {1 1} & & & \\ b _ {2 1} & b _ {2 2} & \mathbf {0} \\ \vdots & \vdots & \ddots & \\ b _ {n 1} & b _ {n 2} & \dots & b _ {n n} \end{array} \right|
$$

（5）对称阵 满足条件 $a_{ij}=a_{ji}(i,j=1,2,\cdots,n)$ 的方阵 $(a_{ij})_{n\times n}$ 称为对称阵. 对称阵的特点是：它的元素以主对角线为对称轴对应相等.

例如：矩阵 $\begin{bmatrix} 1 & 2 & 4 \\ 2 & 0 & -7 \\ 4 & -7 & 5 \end{bmatrix}$ 即为对称阵.

## 三、矩阵的关系

1. 同型矩阵 两矩阵的行数和列数分别相等时，称它们为同型矩阵.

注意 对于零矩阵,不同型的零矩阵是不同的.

2. 矩阵相等 若 $A=(a_{ij})$ 与 $B=(b_{ij})$ 是同型矩阵，且对应元素相等，即 $a_{ij}=b_{ij}$ $(i=1,2,\cdots,m; j=1,2,\cdots,n)$ ，则称矩阵 A 与矩阵 B 相等，记作 A=B.

注意 矩阵和行列式表示形式似有相似,其实两者是不同的:

(1) 行列式是一个数, 可以算出其值, 而矩阵是一张数表;

(2) 行列式的行、列个数必须相等，矩阵的行、列个数可不相等.

## § 2.2 矩阵的运算

## 一、矩阵的加法

定义2.2 设有两个 $m \times n$ 矩阵, $\mathbf{A} = (a_{ij})$ , $\mathbf{B} = (b_{ij})$ , 那么矩阵 $\mathbf{A}$ 与 $\mathbf{B}$ 的和记作 $\mathbf{A} + \mathbf{B}$ , 规定为

$$
\boldsymbol {A} + \boldsymbol {B} = \left( \begin{array}{c c c c} a _ {1 1} + b _ {1 1} & a _ {1 2} + b _ {1 2} & \dots & a _ {1 n} + b _ {1 n} \\ a _ {2 1} + b _ {2 1} & a _ {2 2} + b _ {2 2} & \dots & a _ {2 n} + b _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {m 1} + b _ {m 1} & a _ {m 2} + b _ {m 2} & \dots & a _ {m n} + b _ {m n} \end{array} \right)
$$

即

$$
\boldsymbol {A} + \boldsymbol {B} = (a _ {i j} + b _ {i j}) _ {m \times n}
$$

矩阵的加法满足下列运算规律(设 A, B, C 都是 $m \times n$ 矩阵):

(1) $A+B=B+A;$ 

(2) $(\mathbf{A} + \mathbf{B}) + \mathbf{C} = \mathbf{A} + (\mathbf{B} + \mathbf{C})$ 

(3) $A+0=A(0 \text{ 为 } m \times n \text{ 阶零矩阵}).$ 

设矩阵 $A = (a_{ij})$ ，记 $-A = (-a_{ij})$ ，- $A$ 称为矩阵 $A$ 的负矩阵，显然有 $A + (-A) = 0$ ，由此规定矩阵的减法为 $A - B = A + (-B)$ 

## 二、数乘矩阵

定义2.3 数 $\lambda$ 乘矩阵 $A = (a_{ij})$ 的每一个元素所得到的矩阵 $(\lambda a_{ij})$ 称为数 $\lambda$ 与矩阵 $A$ 的乘积，记作 $\lambda A$ 或 $A\lambda$ 。即

$$
\lambda \mathbf {A} = \left( \begin{array}{c c c c} \lambda a _ {1 1} & \lambda a _ {1 2} & \dots & \lambda a _ {1 n} \\ \lambda a _ {2 1} & \lambda a _ {2 2} & \dots & \lambda a _ {2 n} \\ \vdots & \vdots & & \vdots \\ \lambda a _ {m 1} & \lambda a _ {m 2} & \dots & \lambda a _ {m n} \end{array} \right)
$$

数乘矩阵满足下列运算规律(设 A, B 为 $m \times n$ 矩阵, $\lambda$ , $\mu$ 为数):

(1) $(\lambda \mu)\mathbf{A} = \lambda (\mu \mathbf{A})$ 

(2) $(\lambda + \mu)\mathbf{A} = \lambda \mathbf{A} + \mu \mathbf{A}$ ; 

(3) $\lambda(A + B) = \lambda A + \lambda B$ . 

矩阵相加与数乘矩阵结合起来，统称为矩阵的线性运算.

例2-3 设 $\mathbf{A} = \begin{bmatrix} 2 & 5 \\ -1 & 3 \\ 1 & 0 \end{bmatrix}$ , $\mathbf{B} = \begin{bmatrix} -3 & 4 \\ -2 & 0 \\ 2 & 5 \end{bmatrix}$ , 求 $3\mathbf{A} - 2\mathbf{B}$ .

解

$$
3 \mathbf {A} - 2 \mathbf {B} = 3 \times \left( \begin{array}{r r} 2 & 5 \\ - 1 & 3 \\ 1 & 0 \end{array} \right) - 2 \times \left( \begin{array}{r r} - 3 & 4 \\ - 2 & 0 \\ 2 & 5 \end{array} \right)
$$

$$
= \left( \begin{array}{r r} 6 & 1 5 \\ - 3 & 9 \\ 3 & 0 \end{array} \right) - \left( \begin{array}{c c} - 6 & 8 \\ - 4 & 0 \\ 4 & 1 0 \end{array} \right) = \left( \begin{array}{c c} 1 2 & 7 \\ 1 & 9 \\ - 1 & - 1 0 \end{array} \right)
$$

## 三、矩阵与矩阵相乘

引例 某厂向两个商店发送 3 种产品的数量可用矩阵表示

$$
\mathbf {A} = \left( \begin{array}{c c c} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \end{array} \right)
$$

其中 $a_{ij}$ 为工厂向第 $i(= 1,2)$ 店发送第 $j(= 1,2,3)$ 种产品的数量，这3种产品的单价及单件重量也可列成矩阵

$$
\boldsymbol {B} = \left( \begin{array}{l l} b _ {1 1} & b _ {1 2} \\ b _ {2 1} & b _ {2 2} \\ b _ {3 1} & b _ {3 2} \end{array} \right)
$$

其中 $b_{j1}$ 为第 $j(= 1,2,3)$ 种产品的单价， $b_{j2}$ 为第 $j(= 1,2,3)$ 种产品的单件重量，那么所求得的向两个商店所发产品的总值及总重量也可写成矩阵

$$
\boldsymbol {C} = \left( \begin{array}{l l} c _ {1 1} & c _ {1 2} \\ c _ {2 1} & c _ {2 2} \end{array} \right) = \left( \begin{array}{l l} a _ {1 1} b _ {1 1} + a _ {1 2} b _ {2 1} + a _ {1 3} b _ {3 1} & a _ {1 1} b _ {1 2} + a _ {1 2} b _ {2 2} + a _ {1 3} b _ {3 2} \\ a _ {2 1} b _ {1 1} + a _ {2 2} b _ {2 1} + a _ {2 3} b _ {3 1} & a _ {2 1} b _ {1 2} + a _ {2 2} b _ {2 2} + a _ {2 3} b _ {3 2} \end{array} \right)
$$

其中 $c_{i1}$ 为向第 $i(= 1,2)$ 个商店所发产品的总值， $c_{i2}$ 为向第 $i(= 1,2)$ 个商店所发产品的总重量.

从引例不难发现 C 中的第 i 行第 j 列的元素等于矩阵 A 第 i 行元素与矩阵 B 第 j 列对应元素乘积之和. 我们把矩阵之间的这种对应关系定义为矩阵 C 是矩阵 A 与矩阵 B 的乘积.

定义2.4 设有矩阵 $\mathbf{A} = (a_{ij})_{m\times s},\mathbf{B} = (b_{ij})_{s\times n}$ ，规定矩阵 $\mathbf{A}$ 与 $\pmb{B}$ 的乘积AB是一个 $m\times n$ 矩阵

$$
\boldsymbol {C} = \left(c _ {i j}\right) _ {m \times n} = \left( \begin{array}{c c c c} c _ {1 1} & c _ {1 2} & \dots & c _ {1 n} \\ c _ {2 1} & c _ {2 2} & \dots & c _ {2 n} \\ \vdots & \vdots & & \vdots \\ c _ {m 1} & c _ {m 2} & \dots & c _ {m n} \end{array} \right)
$$

C 的第 i 行第 j 列元素为

$$
c _ {i j} = a _ {i 1} b _ {1 j} + a _ {i 2} b _ {2 j} + \dots + a _ {i n} b _ {n j} = \sum_ {k = 1} ^ {s} a _ {i k} b _ {k j} \quad (i = 1, 2, \dots , m; j = 1, 2, \dots , n)
$$

即乘积矩阵 $C = AB$ 的第 $i$ 行第 $j$ 列元素 $c_{ij}$ 就是矩阵 $\pmb{A}$ 的第 $i$ 行与矩阵 $\pmb{B}$ 的第 $j$ 列的对应元素乘积之和，直观地可用如下形式表示：

$$
\boldsymbol {A} \boldsymbol {B} = \left( \begin{array}{c c c c} \dots & \dots & \dots & \dots \\ a _ {i 1} & a _ {i 2} & \dots & a _ {i s} \\ \dots & \dots & \dots & \dots \end{array} \right) _ {m \times s} \left( \begin{array}{c c c} \dots & b _ {1 j} & \dots \\ \dots & b _ {2 j} & \dots \\ \dots & \vdots & \dots \\ \dots & b _ {s j} & \dots \end{array} \right) _ {s \times n} = \left( \begin{array}{c c c} \dots & \dots & \dots \\ \dots & c _ {i j} & \dots \\ \dots & \dots & \dots \end{array} \right) _ {m \times n} = \boldsymbol {C}
$$

必须注意 只有当第一个矩阵(左矩阵)的列数等于第二个矩阵(右矩阵)的行数时,两个矩阵才能相乘.因此,有时乘积运算写出矩阵的下标,如

$$
\boldsymbol {A} _ {m \times n} \boldsymbol {B} _ {\text {过} n} = \boldsymbol {C} _ {m \times n}
$$

这样，直接可看出 $\pmb{A}$ 的列数与 $\pmb{B}$ 的行数相等都为 $s$ ，结果 $\pmb{C}$ 的行数为 $\pmb{A}$ 的行数， $\pmb{C}$ 的列数为 $\pmb{B}$ 的列数，而且也能发现两矩阵能否相乘.

例2-4 设矩阵 $\mathbf{A} = \left( \begin{array}{cc}1 & -1\\ -1 & 1 \end{array} \right),\mathbf{B} = \left( \begin{array}{cc}1 & 1\\ -1 & -1 \end{array} \right)$ ，求AB与BA.

$$
\boldsymbol {A} \boldsymbol {B} = \left( \begin{array}{c c} 1 & - 1 \\ - 1 & 1 \end{array} \right) \left( \begin{array}{c c} 1 & 1 \\ - 1 & - 1 \end{array} \right) = \left( \begin{array}{c c} 1 \times 1 + (- 1) \times (- 1) & 1 \times 1 + (- 1) \times (- 1) \\ (- 1) \times 1 + 1 \times (- 1) & (- 1) \times 1 + 1 \times (- 1) \end{array} \right)
$$

$$
= \left( \begin{array}{c c} 2 & 2 \\ - 2 & - 2 \end{array} \right)
$$

$$
\begin{array}{r l} \mathbf {B A} & = \left( \begin{array}{c c} 1 & 1 \\ - 1 & - 1 \end{array} \right) \left( \begin{array}{c c} 1 & - 1 \\ - 1 & 1 \end{array} \right) = \left( \begin{array}{c c} 1 \times 1 + 1 \times (- 1) & 1 \times (- 1) + 1 \times 1 \\ (- 1) \times 1 + (- 1) \times (- 1) & (- 1) \times (- 1) + (- 1) \times 1 \end{array} \right) \\ & = \left( \begin{array}{c c} 0 & 0 \\ 0 & 0 \end{array} \right) = \mathbf {0} _ {2 \times 2} \end{array}
$$

此例说明：

① 一般 AB 不一定与 BA 相等.

② 在 $A \neq 0$ 且 $B \neq 0$ 时， $AB$ 可能为零矩阵。从而当 $AB = 0$ 时，一般不能推出 $A = 0$ 或 $B = 0$ ；同样，当 $AB = AC$ 时，即使 $A \neq 0$ ，也不一定有 $B = C$ 。

例 2-5 若 $A = \begin{pmatrix} 2 & 3 \\ 1 & -2 \\ 3 & 1 \end{pmatrix}$ ， $B = \begin{pmatrix} 1 & -2 & -3 & -1 \\ 2 & -1 & 0 & 4 \end{pmatrix}$ ，求 AB.

解

$$
\boldsymbol {A} \boldsymbol {B} = \left( \begin{array}{c c} 2 & 3 \\ 1 & - 2 \\ 3 & 1 \end{array} \right) \left( \begin{array}{c c c c} 1 & - 2 & - 3 & - 1 \\ 2 & - 1 & 0 & 4 \end{array} \right) = \left( \begin{array}{c c c c} 8 & - 7 & - 6 & 1 0 \\ - 3 & 0 & - 3 & - 9 \\ 5 & - 7 & - 9 & 1 \end{array} \right)
$$

但 BA 没有意义.

由上例可知，在矩阵的乘法中必须注意矩阵相乘的顺序，AB有意义时，BA可以没有意义.

例2-6 在一个线性变换

$$
\left\{ \begin{array}{l} y _ {1} = a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \dots + a _ {1 n} x _ {n} \\ y _ {2} = a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \dots + a _ {2 n} x _ {n} \\ \dots \dots \\ y _ {m} = a _ {m 1} x _ {1} + a _ {m 2} x _ {2} + \dots + a _ {m n} x _ {n} \end{array} \right.
$$

中，若令

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {m 1} & a _ {m 2} & \dots & a _ {m n} \end{array} \right) = (a _ {i j}) _ {m + n}, \quad \boldsymbol {X} = \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {n} \end{array} \right), \quad \boldsymbol {Y} = \left( \begin{array}{c} y _ {1} \\ y _ {2} \\ \vdots \\ y _ {m} \end{array} \right)
$$

则线性变换可以表示为矩阵形式 Y = AX.

同样，上一节例2-2的线性方程组可表示为 $AX=b$ .

基本运算规律：

矩阵的乘法虽不满足交换律，但仍满足下列结合律和分配律（假设运算都可行）：

(1) $(ABC)=A(BC)$ ; 

(2) $\lambda (AB) = (\lambda A)B = A(\lambda B)$ （其中 $\lambda$ 为数）；

(3) $A(B+C)=AB+AC,(B+C)A=BA+CA.$ 

例2-7 设矩阵

$$
\boldsymbol {A} = \left( \begin{array}{c c c} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \end{array} \right), \quad \boldsymbol {E} _ {3} = \left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{array} \right), \quad \boldsymbol {E} _ {2} = \left( \begin{array}{c c} 1 & 0 \\ 0 & 1 \end{array} \right)
$$

求 $AE_{3}$ 与 $E_{2}A$ .

解

$$
\mathbf {A} \mathbf {E} _ {3} = \left( \begin{array}{l l l} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \end{array} \right) \left( \begin{array}{l l l} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{array} \right) = \left( \begin{array}{l l l} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \end{array} \right) = \mathbf {A}
$$

$$
\boldsymbol {E} _ {2} \boldsymbol {A} = \left( \begin{array}{l l} 1 & 0 \\ 0 & 1 \end{array} \right) \left( \begin{array}{l l l} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \end{array} \right) = \left( \begin{array}{l l l} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \end{array} \right) = \boldsymbol {A}
$$

由此例可知， $A_{m\times n}E_{n}=A_{m\times n},E_{m}A_{m\times n}=A_{m\times n}$ ，或简写成EA=AE=A，读者应记住此结论.

矩阵的幂：

有了矩阵的乘法, 就可以定义矩阵的幂, 设 A 是 n 阶方阵, 定义

$$
\boldsymbol {A} ^ {1} = \boldsymbol {A},   \boldsymbol {A} ^ {2} = \boldsymbol {A A},   \dots ,   \boldsymbol {A} ^ {k} = \underbrace {\boldsymbol {A A} \cdots \boldsymbol {A}} _ {k \text {个}} \quad (k = 1,   2,   \dots)
$$

由于矩阵乘法适合结合律，所以矩阵的幂满足以下运算规律：

$$
\pmb {A} ^ {k} \pmb {A} ^ {l} = \pmb {A} ^ {k + l}, (\pmb {A} ^ {+}) ^ {l} = \pmb {A} ^ {k l} (k, l \text {为正整数})
$$

由于矩阵乘法不满足交换律，所以对两个 $n$ 阶方阵 $\mathbf{A}$ 与 $\pmb{B}$ ，一般说来 $(\mathbf{AB})^k \neq \mathbf{A}^k\mathbf{B}^k$ 

例2-8 证明 $\left( \begin{array}{cc}\cos \varphi & -\sin \varphi \\ \sin \varphi & \cos \varphi \end{array} \right)^n = \left( \begin{array}{cc}\cos n\varphi & -\sin n\varphi \\ \sin n\varphi & \cos n\varphi \end{array} \right)$ 

证明 用数学归纳法，当 $n = 1$ 时，等式显然成立. 设 $n = k$ 时成立，即

$$
\left( \begin{array}{c c} \cos \varphi & - \sin \varphi \\ \sin \varphi & \cos \varphi \end{array} \right) ^ {k} = \left( \begin{array}{c c} \cos k \varphi & - \sin k \varphi \\ \sin k \varphi & \cos k \varphi \end{array} \right)
$$

下面证 $n = k + 1$ 时成立，此时有

$$
\begin{array}{r l} \left( \begin{array}{c c} \cos \varphi & - \sin \varphi \\ \sin \varphi & \cos \varphi \end{array} \right) ^ {k + 1} & = \left( \begin{array}{c c} \cos \varphi & - \sin \varphi \\ \sin \varphi & \cos \varphi \end{array} \right) ^ {k} \left( \begin{array}{c c} \cos \varphi & - \sin \varphi \\ \sin \varphi & \cos \varphi \end{array} \right) \\ & = \left( \begin{array}{c c} \cos k \varphi & - \sin k \varphi \\ \sin k \varphi & \cos k \varphi \end{array} \right) \left( \begin{array}{c c} \cos \varphi & - \sin \varphi \\ \sin \varphi & \cos \varphi \end{array} \right) \\ & = \left( \begin{array}{c c} \cos k \varphi & \cos \varphi - \sin k \varphi \\ \sin k \varphi & \cos k + \cos k \varphi \\ \cos (k + 1) \varphi & - \sin (k + 1) \varphi \\ \sin (k + 1) \varphi & \cos (k + 1) _ {\varphi} \end{array} \right) \\ & = \left( \begin{array}{c c} \cos (k + 1) _ {\varphi} & - \sin (k + 1) _ {\varphi} \\ \sin (k + 1) _ {\varphi} & - \cos (k + 1) _ {\varphi} \end{array} \right) ^ {k + 1}. \end{array}
$$

于是等式得证.

## 四、矩阵的转置

定义 2.5 把 $m \times n$ 矩阵 $\mathbf{A} = (a_{ij})$ 的行换成同序数的列，所得的 $n \times m$ 矩阵称为 A 的转置矩阵，记为 $\mathbf{A}^{\mathrm{T}} = (a_{ij}')_{n \times m}$ ，其中 $a_{ij}' = a_{ji} (i = 1, 2, \cdots, n; j = 1, 2, \cdots, m)$ .

例如： $A=\begin{pmatrix}1&2&0\\3&-1&1\end{pmatrix}$ 的转置矩阵为 $A^{T}=\begin{pmatrix}1&3\\2&-1\\0&1\end{pmatrix}$ .

基本运算规律：

矩阵的转置也是一种运算，满足下述运算规律(假设运算都是可行的)：

(1) $(\mathbf{A}^{\mathrm{T}})^{\mathrm{T}} = \mathbf{A}$ ; 

(2) $(\mathbf{A} + \mathbf{B})^{\mathrm{T}} = \mathbf{A}^{\mathrm{T}} + \mathbf{B}^{\mathrm{T}};$ 

(3) $(\lambda A)^{\mathrm{T}} = \lambda A^{\mathrm{T}}$ 

(4) $(\mathbf{AB})^{\mathrm{T}} = \mathbf{B}^{\mathrm{T}}\mathbf{A}^{\mathrm{T}}$ 

对于(1)，(2)，(3)读者可自行验证.下面证明(4)式：

证明 设 $A = (a_{ij})_{m \times s}, B = (b_{ij})_{s \times n}$ 

再设 $\mathbf{C} = \mathbf{A}\mathbf{B} = (c_{ij})_{m \times n} = \left( \sum_{k=1}^{s} a_{ik} b_{kj} \right)_{m \times n} \quad (i = 1, 2, \cdots, m; j = 1, 2, \cdots, n)$ 

$$
(\mathbf {A B}) ^ {\mathrm{T}} = \mathbf {C} ^ {\mathrm{T}} = (c _ {i j} ^ {\prime}) _ {n \times m} \left(c _ {i j} ^ {\prime} = c _ {j i} = \sum_ {k = 1} ^ {s} a _ {j k} b _ {k i}\right) (i = 1, 2, \dots , n; j = 1, 2, \dots , m)
$$

$$
\boldsymbol {B} ^ {\mathrm{T}} \boldsymbol {A} ^ {\mathrm{T}} = (b _ {i k} ^ {\prime}) _ {n \times s} (a _ {k j} ^ {\prime}) _ {s \times m} = (d _ {i j}) _ {n \times m}
$$

$$
d _ {i j} = \sum_ {k = 1} ^ {s} b _ {i k} ^ {\prime} a _ {k j} ^ {\prime} = \sum_ {k = 1} ^ {s} b _ {k i} a _ {j k} = \sum_ {k = 1} ^ {s} a _ {j k} b _ {k i} = c _ {i j} ^ {\prime} (i = 1, 2, \dots , n; j = 1, 2, \dots , m)
$$

则

$$
(\mathbf {A B}) ^ {\mathrm{T}} = \mathbf {B} ^ {\mathrm{T}} \mathbf {A} ^ {\mathrm{T}}
$$

例 2-9 已知 $A=(1,-1,2)$ , $B=\begin{pmatrix}2&1&0\\1&1&3\\4&2&1\end{pmatrix}$ , 求 $(AB)^{\mathrm{T}}$ .

解法1 因为 $\mathbf{AB} = (1, -1, 2)\begin{bmatrix} 2 & 1 & 0 \\ 1 & 1 & 3 \\ 4 & 2 & 1 \end{bmatrix} = (9, 4, -1)$ , 所以 $(\mathbf{AB})^{\mathrm{T}} = \begin{bmatrix} 9 \\ 4 \\ -1 \end{bmatrix}$ .

解法 2 $(\mathbf{A}\mathbf{B})^{\mathrm{T}} = \mathbf{B}^{\mathrm{T}}\mathbf{A}^{\mathrm{T}} = \begin{pmatrix} 2 & 1 & 4 \\ 1 & 1 & 2 \\ 0 & 3 & 1 \end{pmatrix} \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix} = \begin{bmatrix} 9 \\ 4 \\ -1 \end{bmatrix}$ 

设 $A=(a_{ij})$ 为 n 阶方阵，如果满足 $A^{T}=A$ ，即 $a_{ij}=a_{ji}(i,j=1,2,\cdots,n)$ ，则 A 称为对称矩阵（见 §2.1）。例如：

$$
\boldsymbol {A} = \left( \begin{array}{r r r} 1 & - 2 & 3 \\ - 2 & 0 & 4 \\ 3 & 4 & 5 \end{array} \right)
$$

是对称阵. 显然, 方阵 $\mathbf{A}$ 为对称阵的充要条件是 $\mathbf{A} = \mathbf{A}^{\mathrm{T}}$ ; 若 $\mathbf{A}^{\mathrm{T}} = -\mathbf{A}$ , 即 $a_{ij} = -a_{ji}$ , 则 $\mathbf{A}$ 称为反对称矩阵, 这时显然有 $a_{ii} = 0$ , $a_{ji} = -a_{ij}$ , $i \neq j$ . 如:

$$
\mathbf {A} = \left( \begin{array}{r r r} 0 & 3 & - 5 \\ - 3 & 0 & 2 \\ 5 & - 2 & 0 \end{array} \right)
$$

是反对称矩阵.

## 五、方阵的行列式

定义2.6 由 $n$ 阶方阵 $\mathbf{A}$ 的元素所构成的行列式（各元素的位置不变），称为方阵 $\mathbf{A}$ 的行列式，记作 $|\mathbf{A}|$ 或 $\operatorname{det} \mathbf{A}$ . 即

若 $A = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & & \vdots \\ a_{n1} & a_{n2} & \cdots & a_{nn} \end{pmatrix}$ ，则 $|A| = \begin{vmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & & \vdots \\ a_{n1} & a_{n2} & \cdots & a_{nn} \end{vmatrix}$ .

注意 方阵与行列式是两个不同的概念, $n$ 阶方阵是 $n^2$ 个数按一定方式排成的数表, 而 $n$ 阶行列式则是这些数按一定的运算法则所确定的一个数.

运算规律：

由 A 确定 $\left|A\right|$ 的这个运算满足下述运算规律（设 A, B 为 n 阶方阵， $\lambda$ 为数）：

(1) $|A^{T}|=|A|$ （即行列式性质1.1）；

(2) $|\lambda A| = \lambda^n |\mathbf{A}|$ ; 

(3) $|\mathbf{AB}| = |\mathbf{A}||\mathbf{B}|$ . 

例2-10 已知 $\pmb{A} = \begin{pmatrix} 3 & 4 \\ 5 & 7 \end{pmatrix}, \pmb{B} = \begin{pmatrix} 2 & -4 \\ -5 & 3 \end{pmatrix}$ ，验证： $|AB| = |A| \cdot |B|$ .

证明 因为 $AB = \begin{pmatrix} 3 & 4 \\ 5 & 7 \end{pmatrix} \begin{pmatrix} 2 & -4 \\ -5 & 3 \end{pmatrix} = \begin{pmatrix} -14 & 0 \\ -25 & 1 \end{pmatrix}$ ，所以 $|AB| = \begin{vmatrix} -14 & 0 \\ -25 & 1 \end{vmatrix} = -14.$ 

又 $|\mathbf{A}| = \left| \begin{array}{ll}3 & 4\\ 5 & 7 \end{array} \right| = 1,|\mathbf{B}| = \left| \begin{array}{ll}2 & -4\\ -5 & 3 \end{array} \right| = -14$ ，则 $|\mathbf{AB}| = |\mathbf{A}|\cdot |\mathbf{B}|$ 

## § 2.3 逆 矩 阵

对于代数方程 $ax = b$ ，当数 $a \neq 0$ 时，有解

$$
x = \frac {b}{a} = a ^ {- 1} b
$$

其中数 $a(a \neq 0)$ 的倒数 $a^{-1}$ 满足 $aa^{-1} = a^{-1}a = 1$ . 类似地，对于矩阵方程 $AX = B$ ，它的解 $X$ 是否也能表示为 $A^{-1}B$ ，其中矩阵 $A^{-1}$ 满足 $AA^{-1} = A^{-1}A = E$ . 这就是本节要讨论的逆矩阵（或逆阵）问题.

## 一、逆阵的概念

定义2.7 对于 $n$ 阶方阵 $\mathbf{A}$ ，如果有一个 $n$ 阶方阵 $\pmb{B}$ ，使 $AB = BA = E$ ，则称方阵 $\mathbf{A}$ 是可逆的，并把矩阵 $\pmb{B}$ 称为 $\mathbf{A}$ 的逆矩阵，记为 $A^{-1}$ ，即 $B = A^{-1}$ . 显然有

$$
\boldsymbol {A} \boldsymbol {A} ^ {- 1} = \boldsymbol {A} ^ {- 1} \boldsymbol {A} = \boldsymbol {E}
$$

定理2.1 如果矩阵 $\mathbf{A}$ 有逆矩阵，则逆矩阵是唯一的.

证明 假设不唯一，设 $\pmb{B},\pmb{C}$ 都是 $\pmb{A}$ 的逆矩阵，则有

$$
\boldsymbol {B} = \boldsymbol {B E} = \boldsymbol {B} (\boldsymbol {A C}) = (\boldsymbol {B A}) \boldsymbol {C} = \boldsymbol {E C} = \boldsymbol {C}
$$

证得 A 的逆阵是唯一的.

可验证以下两矩阵互为可逆

$$
\boldsymbol {A} = \left( \begin{array}{l l l} 4 & 3 & 2 \\ 3 & 2 & 1 \\ 2 & 1 & 1 \end{array} \right), \quad \boldsymbol {B} = \left( \begin{array}{r r r} - 1 & 1 & 1 \\ 1 & 0 & - 2 \\ 1 & - 2 & 1 \end{array} \right)
$$

因为

$$
\boldsymbol {A} \boldsymbol {B} = \boldsymbol {B} \boldsymbol {A} = \boldsymbol {E}
$$

## 二、逆矩阵的存在性及其求法

根据逆矩阵的定义和 $EE = E$ ，可知 $\pmb{E}$ 是可逆阵，且 $\pmb{E}$ 的逆矩阵是它本身.又 $n$ 阶零矩阵0和同阶方阵 $\pmb{B}$ ，有 $B0 = 0B = 0$ ，所以零矩阵不可逆.从而有必要讨论对于给定方阵是否可逆，且如何求逆阵问题

下面讨论在什么条件下，矩阵 $\pmb{A}$ 可逆；如果 $\pmb{A}$ 是可逆阵，怎样求 $A^{-1}$ ？

定理2.2 若矩阵 $\pmb{A}$ 可逆，则 $|\mathbf{A}| \neq 0$ .

证明 $\mathbf{A}$ 可逆即有 $A^{-1}$ , 使 $AA^{-1} = E$ , 故 $|A| \cdot |A^{-1}| = |AA^{-1}| = |E| = 1$ , 所以 $|A| \neq 0$ .

定理2.3 若 $|\mathbf{A}| \neq 0$ ，则 $n$ 阶矩阵 $\mathbf{A}$ 可逆，且 $\mathbf{A}^{-1} = \frac{1}{|\mathbf{A}|}\mathbf{A}^*$ ，其中

$$
\boldsymbol {A} ^ {*} = \left( \begin{array}{c c c c} A _ {1 1} & A _ {2 1} & \dots & A _ {n 1} \\ A _ {1 2} & A _ {2 2} & \dots & A _ {n 2} \\ \vdots & \vdots & & \vdots \\ A _ {1 n} & A _ {2 n} & \dots & A _ {m n} \end{array} \right)
$$

为 A 的伴随矩阵. $A^{*}$ 中的元素 $A_{ij}$ 是 A 中的元素 $a_{ij}$ 的代数余子式.

证明 设

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right)
$$

由矩阵乘法和行列式的性质，有

$$
\begin{array}{r l} \mathbf {A A ^ {*}} & = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right) \left( \begin{array}{c c c c} A _ {1 1} & A _ {2 1} & \dots & A _ {n 1} \\ A _ {1 2} & A _ {2 2} & \dots & A _ {n 2} \\ \vdots & \vdots & & \vdots \\ A _ {1 n} & A _ {2 n} & \dots & A _ {n n} \end{array} \right) \\ & = \left( \begin{array}{c c c c} | \mathbf {A} | & 0 & \dots & 0 \\ 0 & | \mathbf {A} | & \dots & 0 \\ \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & | \mathbf {A} | \end{array} \right) = | \mathbf {A} | E \end{array}
$$

同样有·

$$
\boldsymbol {A} ^ {*} \boldsymbol {A} = | \boldsymbol {A} | \boldsymbol {E}
$$

因为 $|\mathbf{A}| \neq 0$ ，所以

$$
\boldsymbol {A} \frac {1}{| \boldsymbol {A} |} \boldsymbol {A} ^ {*} = \frac {1}{| \boldsymbol {A} |} \boldsymbol {A} ^ {*} \boldsymbol {A} = \boldsymbol {E}
$$

按逆阵定义及唯一性，即有

$$
\boldsymbol {A} ^ {- 1} = \frac {1}{| \boldsymbol {A} |} \boldsymbol {A} ^ {*}
$$

当 $|\mathbf{A}| = 0$ 时， $\mathbf{A}$ 称为奇异矩阵，否则称非奇异矩阵.

从上面两定理可知， $\pmb{A}$ 是可逆阵的充分必要条件是 $|\pmb{A}| \neq 0$ ，即可逆矩阵就是非奇异矩阵。

推论 若 $AB = E$ (或 $BA = E$ ), 则 $B = A^{-1}$ .

证明 $|\mathbf{A}| |\mathbf{B}| = |\mathbf{A}\mathbf{B}| = |\mathbf{E}| = 1$ ，故 $|\mathbf{A}| \neq 0$ ，因而 $\mathbf{A}^{-1}$ 存在，于是

$$
\boldsymbol {B} = \boldsymbol {E B} = (\boldsymbol {A} ^ {- 1} \boldsymbol {A}) \boldsymbol {B} = \boldsymbol {A} ^ {- 1} (\boldsymbol {A B}) = \boldsymbol {A} ^ {- 1} \boldsymbol {E} = \boldsymbol {A} ^ {- 1}
$$

证毕

例2-11 设矩阵

$$
\mathbf {A} = \left( \begin{array}{r r r} 2 & 3 & - 1 \\ - 1 & 3 & - 3 \\ 1 & 1 5 & - 1 1 \end{array} \right), \quad \mathbf {B} = \left( \begin{array}{r r r} 1 & 2 & 3 \\ 2 & 2 & 1 \\ 3 & 4 & 3 \end{array} \right)
$$

问 A, B 是否可逆, 如果可逆, 求 $A^{-1}$ , $B^{-1}$ .

$$
\text {解} \quad | \mathbf {A} | = \left| \begin{array}{c c c} {2} & {3} & {- 1} \\ {- 1} & {3} & {- 3} \\ {1} & {1 5} & {- 1 1} \end{array} \right| = - 6 6 - 9 + 1 5 + 3 + 9 0 - 3 3 = 0, \mathbf {A} \text {无逆阵.}
$$

$$
| \textbf {B} | = \left| \begin{array}{c c c} {1} & {2} & {3} \\ {2} & {2} & {1} \\ {3} & {4} & {3} \end{array} \right| = 6 + 6 + 2 4 - 1 8 - 4 - 1 2 = 2 \neq 0, \textbf {B} ^ {- 1} \text {存在}. \text {又}
$$

$$
B _ {1 1} = (- 1) ^ {1 + 1} \left| \begin{array}{l l} 2 & 1 \\ 4 & 3 \end{array} \right| = 2, \quad B _ {2 1} = (- 1) ^ {2 + 1} \left| \begin{array}{l l} 2 & 3 \\ 4 & 3 \end{array} \right| = 6, \quad B _ {3 1} = (- 1) ^ {3 + 1} \left| \begin{array}{l l} 2 & 3 \\ 2 & 1 \end{array} \right| = - 4
$$

同理

$$
B _ {1 2} = - 3, B _ {2 2} = - 6, B _ {3 2} = 5
$$

$$
B _ {1 3} = 2, B _ {2 3} = 2, B _ {3 3} = - 2
$$

于是得

$$
\boldsymbol {B} ^ {*} = \left( \begin{array}{l l l} B _ {1 1} & B _ {2 1} & B _ {3 1} \\ B _ {1 2} & B _ {2 2} & B _ {3 2} \\ B _ {1 3} & B _ {2 3} & B _ {3 3} \end{array} \right) = \left( \begin{array}{r r r} 2 & 6 & - 4 \\ - 3 & - 6 & 5 \\ 2 & 2 & - 2 \end{array} \right)
$$

所以

$$
\boldsymbol {B} ^ {- 1} = \frac {1}{| \boldsymbol {B} |} \boldsymbol {B} ^ {*} = \left( \begin{array}{r r r} 1 & 3 & - 2 \\ - \frac {3}{2} & - 3 & \frac {5}{2} \\ 1 & 1 & - 1 \end{array} \right)
$$

注意 计算伴随矩阵 $B^{*}$ 时, 其列元素是 $\pmb{B}$ 阵对应行元素的代数余子式, 求得 $B^{*}$ 后还要除以 $|\pmb{B}|$ , 才是 $B^{-1}$ .

方阵的逆矩阵的性质：

2.1 若 A 可逆，则 $A^{-1}$ 亦可逆，且 $(A^{-1})^{-1} = A$ .

2.2 若 $\mathbf{A}$ 可逆，数 $\lambda \neq 0$ ，则 $\lambda \mathbf{A}$ 可逆，且 $(\lambda \mathbf{A})^{-1} = \frac{1}{\lambda}\mathbf{A}^{-1}$ ，显然

$$
(\lambda \mathbf {A}) (\lambda \mathbf {A}) ^ {- 1} = \lambda \mathbf {A} \frac {1}{\lambda} \mathbf {A} ^ {- 1} = \lambda \frac {1}{\lambda} \mathbf {A} \mathbf {A} ^ {- 1} = \mathbf {E}
$$

2.3 若 A, B 为同阶方阵且均可逆，则 AB 亦可逆，且 $(AB)^{-1} = B^{-1}A^{-1}$ .

证明 $(\mathbf{AB})(\mathbf{B}^{-1}\mathbf{A}^{-1}) = \mathbf{A}(\mathbf{BB}^{-1})\mathbf{A}^{-1} = \mathbf{AE}\mathbf{A}^{-1} = \mathbf{AA}^{-1} = \mathbf{E}$ ，即

$$
(\mathbf {A B}) ^ {- 1} = \mathbf {B} ^ {- 1} \mathbf {A} ^ {- 1}
$$

(4) 若 A 可逆，则 $A^{T}$ 亦可逆，且 $(A^{T})^{-1} = (A^{-1})^{T}$ .

证明 因为 $\boldsymbol{A}^{\mathrm{T}}(\boldsymbol{A}^{-1})^{\mathrm{T}} = (\boldsymbol{A}^{-1}\boldsymbol{A})^{\mathrm{T}} = \boldsymbol{E}^{\mathrm{T}} = \boldsymbol{E}$ ，所以 $(\boldsymbol{A}^{\mathrm{T}})^{-1} = (\boldsymbol{A}^{-1})^{\mathrm{T}}$ .

(5) 若 A 可逆，则 $A^{*}$ 亦可逆，且

$$
(\mathbf {A} ^ {\prime}) ^ {- 1} = \frac {1}{| \mathbf {A} |} \mathbf {A}
$$

证明 因为 $A^{-1} = \frac{1}{|A|} A^* \Rightarrow A^* = |A| A^{-1}$ 

$$
\Rightarrow (\mathbf {A} ^ {*}) ^ {- 1} = (| \mathbf {A} | \mathbf {A} ^ {- 1}) ^ {- 1} \xlongequal {\text {性质2.2}} \frac {1}{| \mathbf {A} |} (\mathbf {A} ^ {- 1}) ^ {- 1} = \frac {1}{| \mathbf {A} |} \mathbf {A}
$$

当 $|\mathbf{A}| \neq 0$ 时，还可定义

$$
\boldsymbol {A} ^ {0} = \boldsymbol {E}, \boldsymbol {A} ^ {- k} = (\boldsymbol {A} ^ {- 1}) ^ {k}
$$

其中 $k$ 为正整数，这样当 $\mid A\mid \neq 0,\lambda ,\mu$ 为整数时，有

$$
\boldsymbol {A} ^ {\lambda} \boldsymbol {A} ^ {\mu} = \boldsymbol {A} ^ {\lambda + \mu}, (\boldsymbol {A} ^ {\lambda}) ^ {\mu} = \boldsymbol {A} ^ {\lambda \mu}
$$

例2-12 设 $\mathbf{A} = \begin{pmatrix} 1 & 2 \\ 2 & 3 \end{pmatrix}, \mathbf{B} = \begin{pmatrix} 2 & 2 & 3 \\ 1 & -1 & 0 \\ -1 & 2 & 1 \end{pmatrix}, \mathbf{C} = \begin{pmatrix} 1 & 0 & 2 \\ -1 & 2 & 3 \end{pmatrix}$ ,

求矩阵 X, 使等式 AXB=C 成立.

解 若 $A^{-1}, B^{-1}$ 存在，则用 $A^{-1}$ 左乘上式， $B^{-1}$ 右乘上式，有

$$
\boldsymbol {A} ^ {- 1} \boldsymbol {A} \boldsymbol {X} \boldsymbol {B} \boldsymbol {B} ^ {- 1} = \boldsymbol {A} ^ {- 1} \boldsymbol {C} \boldsymbol {B} ^ {- 1}
$$

即

$$
\boldsymbol {X} = \boldsymbol {A} ^ {- 1} \boldsymbol {C B} ^ {- 1}
$$

求得

$$
\boldsymbol {A} ^ {- 1} = \left( \begin{array}{c c} - 3 & 2 \\ 2 & - 1 \end{array} \right), \boldsymbol {B} ^ {- 1} = \left( \begin{array}{r r r} 1 & - 4 & - 3 \\ 1 & - 5 & - 3 \\ - 1 & 6 & 4 \end{array} \right)
$$

于是

$$
\boldsymbol {X} = \boldsymbol {A} ^ {- 1} \boldsymbol {C B} ^ {- 1} = \left( \begin{array}{c c} - 3 & 2 \\ 2 & - 1 \end{array} \right) \left( \begin{array}{c c c} 1 & 0 & 2 \\ - 1 & 2 & 3 \end{array} \right) \left( \begin{array}{c c c} 1 & - 4 & - 3 \\ 1 & - 5 & - 3 \\ - 1 & 6 & 4 \end{array} \right)
$$

$$
= \left( \begin{array}{r r r} - 5 & 4 & 0 \\ 3 & - 2 & 1 \end{array} \right) \left( \begin{array}{r r r} 1 & - 4 & - 3 \\ 1 & - 5 & - 3 \\ - 1 & 6 & 4 \end{array} \right) = \left( \begin{array}{r r r} - 1 & 0 & 3 \\ 0 & 4 & 1 \end{array} \right)
$$

例2-13 设方阵 $\mathbf{A}$ 满足 $A^2 - 2A - 3E = 0$ ，证明： $\mathbf{A}$ 及 $2A + 3E$ 都可逆，并求 $A^{-1}$ 及 $(2A + 3E)^{-1}$ .

证明 因为

$$
\mathbf {A} ^ {2} - 2 \mathbf {A} - 3 \mathbf {E} = 0
$$

所以

$$
\mathbf {A} (\mathbf {A} - 2 \mathbf {E}) = 3 \mathbf {E}
$$

亦即

$$
\mathbf {A} \frac {\mathbf {A} - 2 \mathbf {E}}{3} = \mathbf {E}
$$

故

$$
\mathbf {A} ^ {- 1} = \frac {\mathbf {A} - 2 \mathbf {E}}{3}
$$

又因为

$$
\mathbf {A} ^ {2} = 2 \mathbf {A} + 3 \mathbf {E}
$$

所以

$$
(2 \mathbf {A} + 3 \mathbf {E}) ^ {- 1} = (\mathbf {A} ^ {2}) ^ {- 1} = (\mathbf {A} ^ {- 1}) ^ {2} = \frac {\mathbf {A} ^ {2} - 4 \mathbf {A} + 4 \mathbf {E}}{9} = \frac {7 \mathbf {E} - 2 \mathbf {A}}{9}
$$

例2-14 已知线性变换

$$
\left\{ \begin{array}{l} y _ {1} = x _ {1} + 2 x _ {2} - x _ {3} \\ y _ {2} = 3 x _ {1} - 2 x _ {2} + x _ {3} \\ y _ {3} = x _ {1} - x _ {2} - x _ {3} \end{array} \right.
$$

试解出 $x_{1}, x_{2}, x_{3}$ , 得到从 $y_{1}, y_{2}, y_{3}$ 到 $x_{1}, x_{2}, x_{3}$ 的线性变换.

解设

$$
\boldsymbol {A} = \left( \begin{array}{c c c} 1 & 2 & - 1 \\ 3 & - 2 & 1 \\ 1 & - 1 & - 1 \end{array} \right), \boldsymbol {X} = \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right), \boldsymbol {Y} = \left( \begin{array}{l} y _ {1} \\ y _ {2} \\ y _ {3} \end{array} \right)
$$

所给线性变换写成矩阵形式

$$
\mathbf {Y} = \mathbf {A X}
$$

由于

$$
| \textbf {A} | = \left| \begin{array}{c c c} 1 & 2 & - 1 \\ 3 & - 2 & 1 \\ 1 & - 1 & - 1 \end{array} \right| = 1 2 \neq 0
$$

所以

$$
\boldsymbol {X} = \boldsymbol {A} ^ {- 1} \boldsymbol {Y}
$$

而

$$
\mathbf {A} ^ {- 1} = \frac {1}{1 2} \mathbf {A} ^ {\bullet} = \frac {1}{1 2} \left( \begin{array}{c c c} 3 & 3 & 0 \\ 4 & 0 & - 4 \\ - 1 & 3 & - 8 \end{array} \right) = \left( \begin{array}{c c c} \frac {1}{4} & \frac {1}{4} & 0 \\ \frac {1}{3} & 0 & - \frac {1}{3} \\ - \frac {1}{1 2} & \frac {1}{4} & - \frac {2}{3} \end{array} \right)
$$

求得

$$
\boldsymbol {X} = \boldsymbol {A} ^ {- 1} \boldsymbol {Y} = \left( \begin{array}{c c c} \frac {1}{4} & \frac {1}{4} & 0 \\ \frac {1}{3} & 0 & - \frac {1}{3} \\ - \frac {1}{1 2} & \frac {1}{4} & - \frac {2}{3} \end{array} \right) \left( \begin{array}{l} y _ {1} \\ y _ {2} \\ y _ {3} \end{array} \right) = \left( \begin{array}{c} \frac {1}{4} y _ {1} + \frac {1}{4} y _ {2} \\ \frac {1}{3} y _ {1} - \frac {1}{3} y _ {3} \\ - \frac {1}{1 2} y _ {1} + \frac {1}{4} y _ {2} - \frac {2}{3} y _ {3} \end{array} \right)
$$

即从 $y_{1}, y_{2}, y_{3}$ 到 $x_{1}, x_{2}, x_{3}$ 的线性变换为 $\left\{ \begin{array}{l} x_{1} = \frac{1}{4} y_{1} + \frac{1}{4} y_{2} \\ x_{2} = \frac{1}{3} y_{1} - \frac{1}{3} y_{3} \\ x_{3} = -\frac{1}{12} y_{1} + \frac{1}{4} y_{2} - \frac{2}{3} y_{3} \end{array} \right.$ 

我们称此线性变换为原线性变换的逆变换.

## § 2.4* 矩阵分块法

## 一、矩阵分块的概念

对于行数和列数较高的矩阵，为便于运算，有时需把它分成若干个小块，使大矩阵的运算化成小矩阵的运算。把一个矩阵用若干条横线和纵线分成许多个小矩阵，并看作是由这些小块矩阵为元素的矩阵的方法称为矩阵分块法，每个小块矩阵称为子块，以子块为元素的形式上的矩阵称为分块矩阵。

例如矩阵

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} b _ {1 1} & b _ {1 2} & b _ {1 3} & b _ {1 4} \\ b _ {2 1} & b _ {2 2} & b _ {2 3} & b _ {2 4} \\ b _ {3 1} & b _ {3 2} & b _ {3 3} & b _ {3 4} \end{array} \right)
$$

分成子块的分法很多,下面举出三种分块形式:

(1) 

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} b _ {1 1} & b _ {1 2} & b _ {1 3} & b _ {1 4} \\ b _ {2 1} & b _ {2 2} & b _ {2 3} & b _ {2 4} \\ \hdashline b _ {3 1} & b _ {3 2} & b _ {3 3} & b _ {3 4} \end{array} \right)\tag{2}
$$

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} b _ {1 1} & b _ {1 2} & b _ {1 3} & b _ {1 4} \\ b _ {2 1} & b _ {2 2} & b _ {2 3} & b _ {2 4} \\ \hdashline b _ {3 1} & b _ {3 2} & b _ {3 3} & b _ {3 4} \end{array} \right)
$$

(3) 

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} b _ {1 1} & b _ {1 2} & b _ {1 3} & b _ {1 4} \\ b _ {2 1} & b _ {2 2} & b _ {2 3} & b _ {2 4} \\ b _ {3 1} & b _ {3 2} & b _ {3 3} & b _ {3 4} \end{array} \right)
$$

矩阵分块后，采用子块记法，如分法(1)可记为

$$
\boldsymbol {B} = \left( \begin{array}{c c} \boldsymbol {B} _ {1 1} & \boldsymbol {B} _ {1 2} \\ \boldsymbol {B} _ {2 1} & \boldsymbol {B} _ {2 2} \end{array} \right)
$$

其中

$$
\boldsymbol {B} _ {1 1} = \left( \begin{array}{l l} b _ {1 1} & b _ {1 2} \\ b _ {2 1} & b _ {2 2} \end{array} \right), \boldsymbol {B} _ {1 2} = \left( \begin{array}{l l} b _ {1 3} & b _ {1 4} \\ b _ {2 3} & b _ {2 4} \end{array} \right)
$$

$$
\boldsymbol {B} _ {2 1} = (b _ {3 1}, b _ {3 2}), \boldsymbol {B} _ {2 2} = (b _ {3 3}, b _ {3 4})
$$

即 $B_{11}, B_{12}, B_{21}, B_{22}$ 为 $\pmb{B}$ 的子块，而 $\pmb{B}$ 形式上成为以这些子块为元素的分块矩阵. 分法(2)及(3)的分块矩阵请读者自行完成. 又如

$$
\mathbf {A} = \left( \begin{array}{c c c c} 1 & 0 & 0 & 2 \\ 0 & 1 & 0 & 5 \\ 0 & 0 & 1 & 8 \\ \hdashline 0 & 0 & 0 & 6 \end{array} \right)
$$

被分成四个子块，记作

$$
\boldsymbol {A} = \left( \begin{array}{c c} \boldsymbol {E} _ {3} & \boldsymbol {A} _ {1} \\ \boldsymbol {0} & \boldsymbol {A} _ {2} \end{array} \right)
$$

式中

$$
\pmb {E} _ {3} = \left( \begin{array}{l l l} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{array} \right), \pmb {A} _ {1} = \left( \begin{array}{l} 2 \\ 5 \\ 8 \end{array} \right), \pmb {0} = (0, 0, 0), \pmb {A} _ {2} = (6)
$$

这种记法是将矩阵分成特殊的子块，较为直观.

## 二、分块矩阵的运算

## 1. 分块矩阵的加法

设矩阵 $\mathbf{A}$ 与 $\pmb{B}$ 的行数相同、列数相同，采用相同的分块法，记

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} \boldsymbol {A} _ {1 1} & \boldsymbol {A} _ {1 2} & \dots & \boldsymbol {A} _ {1 r} \\ \boldsymbol {A} _ {2 1} & \boldsymbol {A} _ {2 2} & \dots & \boldsymbol {A} _ {2 r} \\ \vdots & \vdots & & \vdots \\ \boldsymbol {A} _ {s 1} & \boldsymbol {A} _ {s 2} & \dots & \boldsymbol {A} _ {s r} \end{array} \right) = (\boldsymbol {A} _ {i j}) _ {s \times r}
$$

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} \boldsymbol {B} _ {1 1} & \boldsymbol {B} _ {1 2} & \dots & \boldsymbol {B} _ {1 r} \\ \boldsymbol {B} _ {2 1} & \boldsymbol {B} _ {2 2} & \dots & \boldsymbol {B} _ {2 r} \\ \vdots & \vdots & & \vdots \\ \boldsymbol {B} _ {s 1} & \boldsymbol {B} _ {s 2} & \dots & \boldsymbol {B} _ {s r} \end{array} \right) = (\boldsymbol {B} _ {i j}) _ {s \times r}
$$

其中 $\mathbf{A}_{ij}$ 与 $\pmb{B}_{ij}$ 的行数相同、列数相同，则

$$
\mathbf {A} + \mathbf {B} = \left( \begin{array}{c c c c} \mathbf {A} _ {1 1} + \mathbf {B} _ {1 1} & \mathbf {A} _ {1 2} + \mathbf {B} _ {1 2} & \dots & \mathbf {A} _ {1 r} + \mathbf {B} _ {1 r} \\ \mathbf {A} _ {2 1} + \mathbf {B} _ {2 1} & \mathbf {A} _ {2 2} + \mathbf {B} _ {2 2} & \dots & \mathbf {A} _ {2 r} + \mathbf {B} _ {2 r} \\ \vdots & \vdots & & \vdots \\ \mathbf {A} _ {s 1} + \mathbf {B} _ {s 1} & \mathbf {A} _ {s 2} + \mathbf {B} _ {s 2} & \dots & \mathbf {A} _ {s r} + \mathbf {B} _ {s r} \end{array} \right) = (\mathbf {A} _ {i j} + \mathbf {B} _ {i j}) _ {\times r}
$$

## 2. 分块矩阵的数乘

设 $\lambda$ 为数，则

$$
\lambda \mathbf {A} = \left( \begin{array}{c c c c} \lambda \mathbf {A} _ {1 1} & \lambda \mathbf {A} _ {1 2} & \dots & \lambda \mathbf {A} _ {1 r} \\ \lambda \mathbf {A} _ {2 1} & \lambda \mathbf {A} _ {2 2} & \dots & \lambda \mathbf {A} _ {2 r} \\ \vdots & \vdots & & \vdots \\ \lambda \mathbf {A} _ {s 1} & \lambda \mathbf {A} _ {s 2} & \dots & \lambda \mathbf {A} _ {s r} \end{array} \right) = (\lambda \mathbf {A} _ {i j}) _ {s \times r}
$$

## 3. 分块矩阵的乘法

设 $\pmb{A}$ 为 $m\times l$ 矩阵， $\pmb{B}$ 为 $l\times n$ 矩阵，分块成

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} \boldsymbol {A} _ {1 1} & \boldsymbol {A} _ {1 2} & \dots & \boldsymbol {A} _ {1 t} \\ \boldsymbol {A} _ {2 1} & \boldsymbol {A} _ {2 2} & \dots & \boldsymbol {A} _ {2 t} \\ \vdots & \vdots & & \vdots \\ \boldsymbol {A} _ {s 1} & \boldsymbol {A} _ {s 2} & \dots & \boldsymbol {A} _ {s t} \end{array} \right) = (\boldsymbol {A} _ {i k}) _ {s \times t}
$$

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} \boldsymbol {B} _ {1 1} & \boldsymbol {B} _ {1 2} & \dots & \boldsymbol {B} _ {1 r} \\ \boldsymbol {B} _ {2 1} & \boldsymbol {B} _ {2 2} & \dots & \boldsymbol {B} _ {2 r} \\ \vdots & \vdots & & \vdots \\ \boldsymbol {B} _ {t 1} & \boldsymbol {B} _ {t 2} & \dots & \boldsymbol {B} _ {t r} \end{array} \right) = (\boldsymbol {B} _ {k j}) _ {t \times r}
$$

其中 $A_{i1}, A_{i2}, \cdots, A_{i}$ 的列数分别等于 $B_{1j}, B_{2j}, \cdots, B_{ij}$ 的行数，则

$$
\boldsymbol {C} = \boldsymbol {A B} = \left( \begin{array}{c c c c} \boldsymbol {C} _ {1 1} & \boldsymbol {C} _ {1 2} & \dots & \boldsymbol {C} _ {1 r} \\ \boldsymbol {C} _ {2 1} & \boldsymbol {C} _ {2 2} & \dots & \boldsymbol {C} _ {2 r} \\ \vdots & \vdots & & \vdots \\ \boldsymbol {C} _ {s 1} & \boldsymbol {C} _ {s 2} & \dots & \boldsymbol {C} _ {s r} \end{array} \right) = (\boldsymbol {C} _ {i j}) _ {s ^ {\prime} r}
$$

52 

其中

$$
\boldsymbol {C} _ {i j} = \sum_ {k = 1} ^ {t} \boldsymbol {A} _ {i k} \boldsymbol {B} _ {k j} (i = 1, 2, \dots , s; j = 1, 2, \dots , r)
$$

例2-15

$$
\text {设} \pmb {A} = \left( \begin{array}{c c c c} {{1}} & {{0}} & {{- 1}} & {{2}} \\ {{0}} & {{1}} & {{1}} & {{1}} \\ {{- 1}} & {{0}} & {{0}} & {{0}} \\ {{0}} & {{1}} & {{0}} & {{0}} \end{array} \right), \quad \pmb {B} = \left( \begin{array}{c c c c} {{1}} & {{0}} & {{1}} & {{0}} \\ {{0}} & {{1}} & {{0}} & {{1}} \\ {{6}} & {{3}} & {{1}} & {{2}} \\ {{5}} & {{- 2}} & {{0}} & {{2}} \end{array} \right)
$$

求AB.

解 把 A, B 分块成

$$
\mathbf {A} = \left( \begin{array}{c c c c} 1 & 0 & - 1 & 2 \\ 0 & 1 & 1 & 1 \\ \hdashline - 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \end{array} \right) = \left( \begin{array}{c c} \mathbf {E} & \mathbf {A} _ {1} \\ \mathbf {A} _ {2} & \mathbf {0} \end{array} \right)
$$

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 6 & 3 & 1 & 2 \\ 5 & - 2 & 0 & 2 \end{array} \right) = \left( \begin{array}{c c} \boldsymbol {E} & \boldsymbol {E} \\ \boldsymbol {B} _ {1} & \boldsymbol {B} _ {2} \end{array} \right)
$$

则

$$
\boldsymbol {A} \boldsymbol {B} = \left( \begin{array}{c c} \boldsymbol {E} & \boldsymbol {A} _ {1} \\ \boldsymbol {A} _ {2} & \boldsymbol {0} \end{array} \right) \left( \begin{array}{c c} \boldsymbol {E} & \boldsymbol {E} \\ \boldsymbol {B} _ {1} & \boldsymbol {B} _ {2} \end{array} \right) = \left( \begin{array}{c c} \boldsymbol {E} + \boldsymbol {A} _ {1} \boldsymbol {B} _ {1} & \boldsymbol {E} + \boldsymbol {A} _ {1} \boldsymbol {B} _ {2} \\ \boldsymbol {A} _ {2} & \boldsymbol {A} _ {2} \end{array} \right)
$$

而

$$
\begin{array}{r l} \boldsymbol {E} + \boldsymbol {A} _ {1} \boldsymbol {B} _ {1} & = \left( \begin{array}{l l} 1 & 0 \\ 0 & 1 \end{array} \right) + \left( \begin{array}{c c} - 1 & 2 \\ 1 & 1 \end{array} \right) \left( \begin{array}{c c} 6 & 3 \\ 5 & - 2 \end{array} \right) \\ & = \left( \begin{array}{l l} 1 & 0 \\ 0 & 1 \end{array} \right) + \left( \begin{array}{c c} 4 & - 7 \\ 1 1 & 1 \end{array} \right) = \left( \begin{array}{c c} 5 & - 7 \\ 1 1 & 2 \end{array} \right) \end{array}
$$

$$
\begin{array}{r l} \boldsymbol {E} + \boldsymbol {A} _ {1} \boldsymbol {B} _ {2} & = \left( \begin{array}{l l} 1 & 0 \\ 0 & 1 \end{array} \right) + \left( \begin{array}{l l} - 1 & 2 \\ 1 & 1 \end{array} \right) \left( \begin{array}{l l} 1 & 2 \\ 0 & 2 \end{array} \right) \\ & = \left( \begin{array}{l l} 1 & 0 \\ 0 & 1 \end{array} \right) + \left( \begin{array}{l l} - 1 & 2 \\ 1 & 4 \end{array} \right) = \left( \begin{array}{l l} 0 & 2 \\ 1 & 5 \end{array} \right) \end{array}
$$

于是

$$
\boldsymbol {A} \boldsymbol {B} = \left( \begin{array}{r r r r} 5 & - 7 & 0 & 2 \\ 1 1 & 2 & 1 & 5 \\ - 1 & 0 & - 1 & 0 \\ 0 & 1 & 0 & 1 \end{array} \right)
$$

## 4. 分块矩阵的转置

设

$$
\mathbf {A} = \left( \begin{array}{c c c c} \mathbf {A} _ {1 1} & \mathbf {A} _ {1 2} & \dots & \mathbf {A} _ {1 r} \\ \mathbf {A} _ {2 1} & \mathbf {A} _ {2 2} & \dots & \mathbf {A} _ {2 r} \\ \vdots & \vdots & & \vdots \\ \mathbf {A} _ {s 1} & \mathbf {A} _ {s 2} & \dots & \mathbf {A} _ {s r} \end{array} \right) = (\mathbf {A} _ {i j}) _ {i \times r}
$$

则

$$
\boldsymbol {A} ^ {\mathrm{T}} = \left( \begin{array}{c c c c} \boldsymbol {A} _ {1 1} ^ {\mathrm{T}} & \boldsymbol {A} _ {2 1} ^ {\mathrm{T}} & \dots & \boldsymbol {A} _ {s 1} ^ {\mathrm{T}} \\ \boldsymbol {A} _ {1 2} ^ {\mathrm{T}} & \boldsymbol {A} _ {2 2} ^ {\mathrm{T}} & \dots & \boldsymbol {A} _ {s 2} ^ {\mathrm{T}} \\ \vdots & \vdots & & \vdots \\ \boldsymbol {A} _ {1 r} ^ {\mathrm{T}} & \boldsymbol {A} _ {2 r} ^ {\mathrm{T}} & \dots & \boldsymbol {A} _ {s r} ^ {\mathrm{T}} \end{array} \right)
$$

从上式可以看出，用分块矩阵求转置矩阵时，一方面要将每一小块矩阵作为元素转置，另一方面每一小块矩阵也要转置。

## 5. 分块对角矩阵

当矩阵可以作对角分块时，分块运算是很方便的。设 $\pmb{A}$ 为 $n$ 阶方阵，若 $\pmb{A}$ 的分块矩阵只有在主对角线上有非零子块，其余子块都为零矩阵，且非零子块都是方阵。即

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} \boldsymbol {A} _ {1} & & & \boldsymbol {0} \\ & \boldsymbol {A} _ {2} & & \\ & & \ddots & \\ \boldsymbol {0} & & & \boldsymbol {A} _ {s} \end{array} \right)
$$

其中 $A_{i}(i=1,2,\cdots,s)$ 都是方阵，那么称 A 为分块对角矩阵.

分块对角矩阵的行列式具有下述性质：

$$
\mid \boldsymbol {A} \mid = \mid \boldsymbol {A} _ {1} \mid \mid \boldsymbol {A} _ {2} \mid \dots \mid \boldsymbol {A} _ {s} \mid
$$

由此性质可知，若 $A_{i}(i=1,2,\cdots,s)$ 都是可逆的，即 $\left|A_{i}\right|\neq0(i=1,2,\cdots,s)$ ，则 $\left|A\right|\neq0$ ，并有

$$
\boldsymbol {A} ^ {- 1} = \left( \begin{array}{c c c c} \boldsymbol {A} _ {1} ^ {- 1} & & \boldsymbol {0} \\ & \boldsymbol {A} _ {2} ^ {- 1} & & \\ & & \ddots & \\ \boldsymbol {0} & & & \boldsymbol {A} _ {s} ^ {- 1} \end{array} \right)
$$

例2-16 设

$$
\mathbf {A} = \left( \begin{array}{c c c c c} 5 & 0 & 0 & 0 & 0 \\ 0 & 2 & 1 & 0 & 0 \\ 0 & 1 & 3 & 0 & 0 \\ 0 & 0 & 0 & 3 & 2 \\ 0 & 0 & 0 & 2 & 1 \end{array} \right)
$$

求 $A^{-1}$ .

解 把 $\mathbf{A}$ 分块成

$$
\mathbf {A} = \left( \begin{array}{c c c c c} 5 & 0 & 0 & 0 & 0 \\ \hdashline 0 & 2 & 1 & 0 & 0 \\ 0 & 1 & 3 & 0 & 0 \\ \hdashline 0 & 0 & 0 & 3 & 2 \\ 0 & 0 & 0 & 2 & 1 \end{array} \right) = \left( \begin{array}{c c c} \mathbf {A} _ {1} & \mathbf {0} & \mathbf {0} \\ \mathbf {0} & \mathbf {A} _ {2} & \mathbf {0} \\ \mathbf {0} & \mathbf {0} & \mathbf {A} _ {3} \end{array} \right)
$$

$$
\mathbf {A} _ {1} = (5), \mathbf {A} _ {1} ^ {- 1} = \left(\frac {1}{5}\right)
$$

$$
\boldsymbol {A} _ {2} = \left( \begin{array}{l l} 2 & 1 \\ 1 & 3 \end{array} \right), \boldsymbol {A} _ {2} ^ {- 1} = \frac {1}{5} \left( \begin{array}{c c} 3 & - 1 \\ - 1 & 2 \end{array} \right) = \left( \begin{array}{c c} \frac {3}{5} & - \frac {1}{5} \\ - \frac {1}{5} & \frac {2}{5} \end{array} \right)
$$

$$
\boldsymbol {A} _ {3} = \left( \begin{array}{l l} 3 & 2 \\ 2 & 1 \end{array} \right), \boldsymbol {A} _ {3} ^ {- 1} = - 1 \times \left( \begin{array}{c c} 1 & - 2 \\ - 2 & 3 \end{array} \right) = \left( \begin{array}{c c} - 1 & 2 \\ 2 & - 3 \end{array} \right)
$$

$$
\boldsymbol {A} ^ {- 1} = \left( \begin{array}{l l l} \boldsymbol {A} _ {1} ^ {- 1} & \boldsymbol {0} & \boldsymbol {0} \\ \boldsymbol {0} & \boldsymbol {A} _ {2} ^ {- 1} & \boldsymbol {0} \\ \boldsymbol {0} & \boldsymbol {0} & \boldsymbol {A} _ {3} ^ {- 1} \end{array} \right) = \left( \begin{array}{c c c c c} \frac {1}{5} & 0 & 0 & 0 & 0 \\ 0 & \frac {3}{5} & - \frac {1}{5} & 0 & 0 \\ 0 & - \frac {1}{5} & \frac {2}{5} & 0 & 0 \\ 0 & 0 & 0 & - 1 & 2 \\ 0 & 0 & 0 & 2 & - 3 \end{array} \right)
$$

经验证， $AA^{-1}=A^{-1}A=E.$ 

在线性方程组的矩阵表示方式中已经用到了矩阵分块的概念，在讲述方阵对角化时也要用矩阵的分块，请读者注意.

## 一、矩阵的初等变换

先看用消元法解线性方程组的一个例子.

例2-17 求解线性方程组

$$
\left\{ \begin{array}{c} 2 x _ {2} - x _ {3} = 1 \\ 2 x _ {1} + 2 x _ {2} + 3 x _ {3} = 5 \\ x _ {1} + 2 x _ {2} + 2 x _ {3} = 4 \end{array} \right.\tag{1}
$$

(2) 

$(B_{0})$ 

(3) 

$$
(\mathrm{B} _ {0}) \xrightarrow {(1) \leftrightarrow (3)} \left\{ \begin{array}{l l} x _ {1} + 2 x _ {2} + 2 x _ {3} = 4 \\ 2 x _ {1} + 2 x _ {2} + 3 x _ {3} = 5 \\ 2 x _ {2} - x _ {3} = 1 \end{array} \right.\tag{1}
$$

解

(2) 

(B) 

(3) 

$$
\xrightarrow [ (2) - (3) ]{(1) - (3)} \left\{ \begin{array}{l l} x _ {1} & + 3 x _ {3} = 3 \\ 2 x _ {1} & + 4 x _ {3} = 4 \\ & 2 x _ {2} - x _ {3} = 1 \end{array} \right.\tag{1}
$$

(2) 

(3) 

$(B_{2})$ 

$$
\xrightarrow [ (3) \leftrightarrow (2) ]{(2) - 2 \times (1)} \left\{ \begin{array}{l l} x _ {1} & + 3 x _ {3} = 3 \\ & 2 x _ {2} - x _ {3} = 1 \\ & - 2 x _ {3} = - 2 \end{array} \right.\tag{1}
$$

(2) 

(3) 

$(B_{3})$ 

$$
\xrightarrow [ (1) - 3 \times (3) ]{(3) \div (- 2)} \left\{ \begin{array}{l l} x _ {1} & = 0 \\ 2 x _ {2} & = 2 \\ x _ {3} & = 1 \end{array} \right.\tag{1}
$$

(2) 

(3) 

(B) 

$$
\xrightarrow {(2) \div 2} \left\{ \begin{array}{l l} x _ {1} & = 0 \\ & x _ {2} = 1 \\ & x _ {3} = 1 \end{array} \right.\tag{1}
$$

(2) 

$(B_{5})$ 

(3) 

$B_{5}$ 即是线性方程组的解.

上述解线性方程组的方法,称为消元法.从上例可见,消元法实际上是对线性方程组进行如下变换:

(1) 用一个非零的数乘(或除)某个方程的两端， $(i)\times k$ 或 $(i)\div k$ ;

(2) 用一个数乘某个方程后加到另一方程上， $(i)+k\times(j)$ ;

(3) 互换两个方程的位置, $(i)\leftrightarrow(j)$ .

由于上述三种变换都是可逆的，因此变换前的方程组与变换后的方程组是同解的.

线性方程组由其增广矩阵唯一确定，所以对线性方程组进行上述变换相当于对其增广矩阵施行相应的初等行变换。消元法的最终目的是经过上述变换将方程组的增广矩阵化为特殊的阶梯形矩阵，即行最简阶梯形矩阵，如上例 $\mathbf{B}_5$ 

把上述三种同解变换移植到矩阵上，就得到矩阵的三种初等变换.

定义2.8 下面三种变换称为矩阵的初等行变换：

(1) 对调两行(对调 i, j 两行, 记作 $r_{i} \leftrightarrow r_{j}$ ):

(2) 以数 $k \neq 0$ 乘某一行中的所有元素 (第 $i$ 行乘 $k$ , 记 $r_i \times k$ );

（3）把某一行所有元素的 $k$ 倍加到另一行对应的元素上去（第 $j$ 行的 $k$ 倍加到第 $i$ 行上，记作 $r_i + kr_j$ ）.

把定义中的“行”换成“列”，即得矩阵的初等列变换的定义（所用记号把“r”换成“c”）。矩阵的初等行变换与初等列变换统称为初等变换。

下面用矩阵初等行变换来解方程组 $\mathbf{B}_0$ ，其过程可与方程组 $\mathbf{B}_0$ 的消元过程一一对照.令其增广矩阵为 $\pmb{B}$ ，则

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} 0 & 2 & - 1 & 1 \\ 2 & 2 & 3 & 5 \\ 1 & 2 & 2 & 4 \end{array} \right) \xrightarrow {r _ {1} \leftrightarrow r _ {3}} \left( \begin{array}{c c c c} 1 & 2 & 2 & 4 \\ 2 & 2 & 3 & 5 \\ 0 & 2 & - 1 & 1 \end{array} \right)\tag{\( (B_{1}) \}
$$

$$
\xrightarrow [ r _ {2} - r _ {3} ]{r _ {1} - r _ {3}} \left( \begin{array}{c c c c} 1 & 0 & 3 & 3 \\ 2 & 0 & 4 & 4 \\ 0 & 2 & - 1 & 1 \end{array} \right)\tag{\( (B_{2}) \}
$$

$$
\xrightarrow [ r _ {2} \leftrightarrow r _ {3} ]{r _ {2} - 2 r _ {1}} \left[ \begin{array}{c c c c} 1 & 0 & 3 & 3 \\ 0 & 2 & - 1 & - 1 \\ 0 & 0 & - 2 & - 2 \end{array} \right]\tag{\( (B_{3}) \}
$$

$$
\xrightarrow { \begin{array}{c} r _ {3} \times \left(- \frac {1}{2}\right) \\ r _ {1} - 3 r _ {3} \\ r _ {2} + r _ {3} \end{array} } \left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ 0 & 2 & 0 & 2 \\ 0 & 0 & 1 & 1 \end{array} \right)\tag{B4}
$$

$$
\xrightarrow {r _ {2} \times \frac {1}{2}} \left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 1 \end{array} \right)\tag{\( (B_{5}) \}
$$

$B_{5}$ 对应的方程组为

$$
\left\{ \begin{array}{l} x _ {1} = 0 \\ x _ {2} = 1 \\ x _ {3} = 1 \end{array} \right.
$$

此即方程组的解.

矩阵 $\mathrm{B}_3$ ， $\mathrm{B}_4$ ， $\mathrm{B}_5$ 都称为行阶梯形矩阵，其特点是：

可画出一条阶梯线，线下方全为0；每个台阶只有一行，台阶数即是非零行的行数；阶梯线的竖线后面的第一个元素为非零元，也就是非零行的第一个非零元.

行阶梯形矩阵 $\mathbf{B}_5$ 还称为行最简形矩阵，除了具有行阶梯形矩阵的特点外还具有如下特点：非零行的第一个非零元为1，且这些非零元所在的列的其他元素都为0.

注：对于任何矩阵 $A_{m \times n}$ ，总可经过有限次初等行变换把它变为行阶梯形矩阵和行最简形矩阵.

例2-18 求解线性方程组

$$
\left\{ \begin{array}{l} 2 x _ {1} - x _ {2} - x _ {3} + x _ {1} = 2 \\ x _ {1} + x _ {2} - 2 x _ {3} + x _ {1} = 4 \\ 4 x _ {1} - 6 x _ {2} + 2 x _ {3} - 2 x _ {4} = 4 \\ 3 x _ {1} + 6 x _ {2} - 9 x _ {3} + 7 x _ {4} = 9 \end{array} \right.
$$

解 增广矩阵

$$
\boldsymbol {B} = \left( \begin{array}{c c c c c} 2 & - 1 & - 1 & 1 & 2 \\ 1 & 1 & - 2 & 1 & 4 \\ 4 & - 6 & 2 & - 2 & 4 \\ 3 & 6 & - 9 & 7 & 9 \end{array} \right) \xrightarrow [ r _ {3} \times \frac {1}{2} ]{r _ {1} \leftrightarrow r _ {2}} \left( \begin{array}{c c c c c} 1 & 1 & - 2 & 1 & 4 \\ 2 & - 1 & - 1 & 1 & 2 \\ 2 & - 3 & 1 & - 1 & 2 \\ 3 & 6 & - 9 & 7 & 9 \end{array} \right)
$$

$$
\xrightarrow [ r _ {4} - 3 r _ {1} ]{r _ {2} - r _ {3}} \left( \begin{array}{c c c c c} 1 & 1 & - 2 & 1 & 4 \\ 0 & 2 & - 2 & 2 & 0 \\ 0 & - 5 & 5 & - 3 & - 6 \\ 0 & 3 & - 3 & 4 & - 3 \end{array} \right) \xrightarrow [ r _ {4} - 3 r _ {2} ]{r _ {2} \div 2} \left( \begin{array}{c c c c c} 1 & 1 & - 2 & 1 & 4 \\ 0 & 1 & - 1 & 1 & 0 \\ 0 & 0 & 0 & 2 & - 6 \\ 0 & 0 & 0 & 1 & - 3 \end{array} \right)
$$

$$
\xrightarrow [ r _ {1} - 2 r _ {3} ]{r _ {3} \leftrightarrow r _ {4}} \left( \begin{array}{c c c c c} 1 & 1 & - 2 & 1 & 4 \\ 0 & 1 & - 1 & 1 & 0 \\ 0 & 0 & 0 & 1 & - 3 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right) \xrightarrow [ r _ {2} - r _ {3} ]{r _ {1} - r _ {2}} \left( \begin{array}{c c c c c} 1 & 0 & - 1 & 0 & 4 \\ 0 & 1 & - 1 & 0 & 3 \\ 0 & 0 & 0 & 1 & - 3 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right)
$$

最后一矩阵为行最简形矩阵，对应原方程组的同解方程组的增广矩阵，即原方程组的同解方程组为

$$
\left\{ \begin{array}{l} x _ {1} - x _ {3} = 4 \\ x _ {2} - x _ {3} = 3 \\ x _ {4} = - 3 \end{array} \right.
$$

四个未知量三个方程，其中有一个变量为自由变量，可取 $x_{3}$ 为自由未知量（不能取 $x_{1}$ ，此未知量的值已经求出），并令 $x_{3} = C$ ，得

$$
\left\{ \begin{array}{l} x _ {1} = 4 + x _ {3} = 4 + C \\ x _ {2} = 3 + x _ {3} = 3 + C \\ x _ {4} = - 3 \end{array} \right.
$$

即

$$
\boldsymbol {X} = \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = \left( \begin{array}{c} 4 + C \\ 3 + C \\ C \\ - 3 \end{array} \right) = \left( \begin{array}{c} 4 \\ 3 \\ 0 \\ - 3 \end{array} \right) + C \left( \begin{array}{c} 1 \\ 1 \\ 1 \\ 0 \end{array} \right)
$$

其中 C 为任意常数.

## 二、矩阵的秩

对行最简形矩阵再施以初等列变换，可变成一种形状更简单的矩阵，称为标准形，如

$$
\left( \begin{array}{c c c c c} 1 & 0 & - 1 & 0 & 4 \\ 0 & 1 & - 1 & 0 & 3 \\ 0 & 0 & 0 & 1 & - 3 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right) \xrightarrow [ c _ {5} - 4 c _ {1} - 3 c _ {2} + 3 c _ {3} ]{c _ {3} + c _ {1} + c _ {2}} \left( \begin{array}{c c c c c} 1 & 0 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right)\tag{F}
$$

矩阵 $\pmb{F}$ 称为矩阵 $\pmb{B}$ 的标准形. 其特点是: $\pmb{F}$ 的左上角是一个单位矩阵, 其余元素全为 0.

对于任一 $m \times n$ 矩阵总可经过初等变换(行变换和列变换)把它化为标准形

$$
\boldsymbol {F} = \left( \begin{array}{c c} \boldsymbol {E} _ {r} & \boldsymbol {0} \\ \boldsymbol {0} & \boldsymbol {0} \end{array} \right) _ {m \times n}
$$

此标准形由 $m, n, r$ 三个数完全确定，其中 $r$ 就是行阶梯形矩阵中非零行的行数，这个数就是矩阵的秩。下面给出矩阵秩的定义。

定义2.9 在 $m \times n$ 矩阵 $\mathbf{A}$ 中任取 $k$ 行与 $k$ 列 $(k \leqslant \min(m, n))$ ，位于这些行列交叉处的 $k^2$ 个元素，不改变它们在 $\mathbf{A}$ 中所处的位置次序而得的 $k$ 阶行列式，称为矩阵 $\mathbf{A}$ 的 $k$ 阶子式。如果子式不为零，就称为非零子式。 $m \times n$ 矩阵 $\mathbf{A}$ 的 $k$ 阶子式共有 $\mathrm{C}_m^k \cdot \mathrm{C}_n^k$ 个。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/0c7e562e2a9bc17d00f2f87dce8b7126f42e45f656a1cf2b8c7ca6b5b5d7467d.jpg)


譬如矩阵

$$
\boldsymbol {A} = \left( \begin{array}{c c c c c c} 1 & 2 & 3 & 4 & 5 & 6 \\ 0 & 1 & 2 & 3 & 4 & 5 \\ 0 & 0 & 1 & 2 & 3 & 4 \\ 0 & 0 & 0 & 1 & 2 & 3 \\ 0 & 0 & 0 & 0 & 1 & 2 \end{array} \right)
$$

在第1、4行与第2、5列交点上的4个元素按原次序组成的二阶行列式

$$
\left| \begin{array}{c c} 2 & 5 \\ 0 & 2 \end{array} \right|
$$

称为 $\pmb{A}$ 的一个二阶子式且其值为4，不为零，所以它是 $\pmb{A}$ 的一个非零的二阶子式.

定义2.10 矩阵 $\mathbf{A}$ 的非零子式的最高阶数 $r$ 称为矩阵 $\mathbf{A}$ 的秩，记为 $\mathrm{R}(\mathbf{A})$ 。即

$$
\mathrm{R} (\mathbf {A}) = r
$$

当 $\mathbf{A} = \mathbf{0}$ 时，规定 $\operatorname{R}(\mathbf{A}) = 0$ 

若 $n$ 阶方阵 $\pmb{A}$ 的行列式 $|\pmb{A}| \neq 0$ ，从而 $\mathrm{R}(\pmb{A}) = n$ ，则称 $\pmb{A}$ 为满秩方阵；若 $|\pmb{A}| = 0$ ，则称 $\pmb{A}$ 为降秩方阵。

A 的转置矩阵 $A^{T}$ 的秩 $\mathrm{R}(A^{\mathrm{T}})=\mathrm{R}(A)$ .

例2-19 求如下矩阵的秩

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} 2 & 3 & 1 & 1 \\ 4 & 4 & - 2 & 3 \\ 2 & 1 & - 3 & 2 \end{array} \right)
$$

解 因为 $\mathbf{A}$ 的一个二阶子式 $\left| \begin{array}{ll}2 & 3\\ 4 & 4 \end{array} \right| = -4\neq 0$ ，而 $\mathbf{A}$ 的所有三阶子式，共4个，其值都为零.即

$$
\left| \begin{array}{c c c} 2 & 3 & 1 \\ 4 & 4 & - 2 \\ 2 & 1 & - 3 \end{array} \right| = 0, \quad \left| \begin{array}{c c c} 2 & 3 & 1 \\ 4 & 4 & 3 \\ 2 & 1 & 2 \end{array} \right| = 0, \quad \left| \begin{array}{c c c} 2 & 1 & 1 \\ 4 & - 2 & 3 \\ 2 & - 3 & 2 \end{array} \right| = 0, \quad \left| \begin{array}{c c c} 3 & 1 & 1 \\ 4 & - 2 & 3 \\ 1 & - 3 & 2 \end{array} \right| = 0
$$

所以由定义2.10知 $\mathbf{R}(\mathbf{A}) = 2$ 

定理2.4 设矩阵 $\pmb{A}$ 中有一个 $r$ 阶子式 $D \neq 0$ ，且所有含 $D$ 的 $r + 1$ 阶子式（如果存在）都等于0，则 $\pmb{A}$ 的秩 $\mathrm{R}(\pmb{A}) = r$ .

定理 2.5 矩阵经初等变换后, 其秩不变.

定理2.6 阶梯形矩阵的秩就是它的非零行的行数.

定理2.6告诉我们一个求矩阵秩的办法：将矩阵进行初等变换变成阶梯形矩阵即

可求得秩.

## 三、用矩阵的初等行变换求逆阵

设 $\pmb{A}$ 为 $n$ 阶方阵， $|\pmb{A}| \neq 0$ ，那么 $\pmb{A}^{-1} = \frac{1}{|\pmb{A}|}\pmb{A}^*$ .

这里为求 $A^{-1}$ , 要计算 $n^2$ 个 $n - 1$ 阶行列式和一个 $n$ 阶行列式, 当行列式的阶数较高时, 计算行列式的工作量就很大, 为此介绍用矩阵的初等行变换求逆阵的方法. 方法是:

$$
(A \quad E) \xrightarrow {\text { 初等行变换 }} (E \quad A ^ {- 1})
$$

$\pmb{E}$ 与 $\pmb{A}$ 同阶，即对 $n\times 2n$ 矩阵 $(\pmb {A}\quad \pmb {E})$ 施行初等行变换，当把 $\pmb{A}$ 变成 $\pmb{E}$ 时，原来的 $\pmb{E}$ 就变成了 $\mathbf{A}^{-1}$ （证明请参阅相关参考书）.

例 2-20 设 $A = \begin{pmatrix} 2 & 2 & 3 \\ 1 & -1 & 0 \\ -1 & 2 & 1 \end{pmatrix}$ ，求 $A^{-1}$ .

解

$$
(A \quad E) = \left( \begin{array}{c c c c c c} 2 & 2 & 3 & 1 & 0 & 0 \\ 1 & - 1 & 0 & 0 & 1 & 0 \\ - 1 & 2 & 1 & 0 & 0 & 1 \end{array} \right) \xrightarrow [ r _ {3} + r _ {2} ]{r _ {1} - 2 r _ {2}} \left( \begin{array}{c c c c c c} 0 & 4 & 3 & 1 & - 2 & 0 \\ 1 & - 1 & 0 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 & 1 & 1 \end{array} \right)
$$

$$
\xrightarrow [ r _ {1} + r _ {3} ]{r _ {1} \leftrightarrow r _ {2}} \left( \begin{array}{c c c c c c} 1 & 0 & 1 & 0 & 2 & 1 \\ 0 & 4 & 3 & 1 & - 2 & 0 \\ 0 & 1 & 1 & 0 & 1 & 1 \end{array} \right) \xrightarrow [ r _ {3} - 4 r _ {2} ]{r _ {2} \leftrightarrow r _ {3}} \left( \begin{array}{c c c c c c} 1 & 0 & 1 & 0 & 2 & 1 \\ 0 & 1 & 1 & 0 & 1 & 1 \\ 0 & 0 & - 1 & 1 & - 6 & - 4 \end{array} \right)
$$

$$
\xrightarrow [ r _ {3} \times (- 1) ]{r _ {1} + r _ {3}} \left( \begin{array}{c c c c c c} 1 & 0 & 0 & 1 & - 4 & - 3 \\ 0 & 1 & 0 & 1 & - 5 & - 3 \\ 0 & 0 & 1 & - 1 & 6 & 4 \end{array} \right)
$$

所以

$$
\boldsymbol {A} ^ {- 1} = \left( \begin{array}{r r r} 1 & - 4 & - 3 \\ 1 & - 5 & - 3 \\ - 1 & 6 & 4 \end{array} \right)
$$

利用初等变换求逆矩阵的方法，还可用于求矩阵 $A^{-1}B$ .方法是：

$$
(A \quad B) \xrightarrow {\text { 初等行变换 }} (E \quad (A ^ {- 1} B))
$$

即若对矩阵(A B)施行初等行变换,当把A变为E时,B就变为 $A^{-1}B$ .

例2-21 求矩阵 $X$ ，使 $BX = A$ ，其中 $\pmb{B} = \begin{bmatrix} 2 & 2 & 3\\ 1 & -1 & 0\\ -1 & 2 & 1 \end{bmatrix},\pmb {A} = \begin{bmatrix} 1 & 2\\ 0 & 1\\ -1 & 3 \end{bmatrix}.$ 

解 $|\pmb{B}| \neq 0$ ，所以 $\pmb{B}$ 可逆，且 $X = B^{-1}A$ .

$$
(\mathbf {B} \quad \mathbf {A}) = \left( \begin{array}{c c c c c} 2 & 2 & 3 & 1 & 2 \\ 1 & - 1 & 0 & 0 & 1 \\ - 1 & 2 & 1 & - 1 & 3 \end{array} \right) \xrightarrow [ r _ {3} + r _ {2} ]{r _ {1} - 2 r _ {2}} \left( \begin{array}{c c c c c} 0 & 4 & 3 & 1 & 0 \\ 1 & - 1 & 0 & 0 & 1 \\ 0 & 1 & 1 & - 1 & 4 \end{array} \right)
$$

$$
\xrightarrow [ r _ {1} + r _ {3} ]{r _ {1} \leftrightarrow r _ {2}} \left( \begin{array}{c c c c c} 1 & 0 & 1 & - 1 & 5 \\ 0 & 4 & 3 & 1 & 0 \\ 0 & 1 & 1 & - 1 & 4 \end{array} \right) \xrightarrow [ r _ {3} - 4 r _ {2} ]{r _ {2} \leftrightarrow r _ {3}} \left( \begin{array}{c c c c c} 1 & 0 & 1 & - 1 & 5 \\ 0 & 1 & 1 & - 1 & 4 \\ 0 & 0 & - 1 & 5 & - 1 6 \end{array} \right)
$$

$$
\xrightarrow [ r _ {3} \times (- 1) ]{r _ {1} + r _ {3}} \left( \begin{array}{c c c c c} 1 & 0 & 0 & 4 & - 1 1 \\ 0 & 1 & 0 & 4 & - 1 2 \\ 0 & 0 & 1 & - 5 & 1 6 \end{array} \right)
$$

所以

$$
\boldsymbol {X} = \left( \begin{array}{r r} 4 & - 1 1 \\ 4 & - 1 2 \\ - 5 & 1 6 \end{array} \right)
$$

例2-22 利用矩阵的初等变换，求解以下矩阵方程：

$$
\mathbf {X} \left( \begin{array}{c c c} 1 & 1 & - 1 \\ 2 & 1 & 0 \\ 1 & - 1 & 1 \end{array} \right) = \left( \begin{array}{c c c} 1 & - 1 & 3 \\ 4 & 3 & 2 \end{array} \right)
$$

解法1 $\pmb {X} = \left( \begin{array}{ccc}1 & -1 & 3\\ 4 & 3 & 2 \end{array} \right)\left( \begin{array}{ccc}1 & 1 & -1\\ 2 & 1 & 0\\ 1 & -1 & 1 \end{array} \right)^{-1}$ ，由于

$$
\left(\begin{array}{c c c c c c}1&1&- 1&1&0&0\\2&1&0&0&1&0\\1&- 1&1&0&0&1\end{array}\right)\rightarrow \left(\begin{array}{c c c c c c}1&1&- 1&1&0&0\\0&1&0&- 1&1&- 1\\0&- 2&2&- 1&0&1\end{array}\right)
$$

$$
\rightarrow \left(\begin{array}{c c c c c c}1&1&- 1&1&0&0\\0&1&0&- 1&1&- 1\\0&0&2&- 3&2&- 1\end{array}\right)\rightarrow \left(\begin{array}{c c c c c c}1&0&- 1&2&- 1&1\\0&1&0&- 1&1&- 1\\0&0&1&- \frac {3}{2}&1&- \frac {1}{2}\end{array}\right)
$$

$$
\rightarrow \left(\begin{array}{c c c c c c}1&0&0&\frac {1}{2}&0&\frac {1}{2}\\0&1&0&- 1&1&- 1\\0&0&1&- \frac {3}{2}&1&- \frac {1}{2}\end{array}\right)
$$

，所以

$$
\boldsymbol {X} = \left( \begin{array}{c c c} 1 & - 1 & 3 \\ 4 & 3 & 2 \end{array} \right) \left( \begin{array}{c c c} \frac {1}{2} & 0 & \frac {1}{2} \\ - 1 & 1 & - 1 \\ - \frac {3}{2} & 1 & - \frac {1}{2} \end{array} \right) = \left( \begin{array}{c c c} - 3 & 2 & 0 \\ - 4 & 5 & - 2 \end{array} \right)
$$

解法2 利用

$$
\left( \begin{array}{l} {\pmb {A}} \\ {\pmb {B}} \end{array} \right) \xrightarrow {\text {列变换}} \left( \begin{array}{l} {\pmb {E}} \\ {(\pmb {B A} ^ {- 1})} \end{array} \right)
$$

注意这里是列变换,要区别 $A^{-1}B$ 与 $BA^{-1}$ . 以下是 $BA^{-1}$ 的求解过程:

$$
\left( \begin{array}{c c c} 1 & 1 & - 1 \\ 2 & 1 & 0 \\ 1 & - 1 & 1 \\ 1 & - 1 & 3 \\ 4 & 3 & 2 \end{array} \right) \xrightarrow {c _ {1} \leftrightarrow c _ {3}} \left( \begin{array}{c c c} - 1 & 1 & 1 \\ 0 & 1 & 2 \\ 1 & - 1 & 1 \\ 3 & - 1 & 1 \\ 2 & 3 & 4 \end{array} \right) \xrightarrow [ c _ {3} + c _ {1} ]{c _ {2} + c _ {1}} \left( \begin{array}{c c c} - 1 & 0 & 0 \\ 0 & 1 & 2 \\ 1 & 0 & 2 \\ 3 & 2 & 4 \\ 2 & 5 & 6 \end{array} \right)
$$

$$
\xrightarrow {c _ {3} - 2 c _ {2}} \left( \begin{array}{c c c} - 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 0 & 2 \\ \dots & \dots & \dots \\ 3 & 2 & 0 \\ 2 & 5 & - 4 \end{array} \right) \xrightarrow [ c _ {3} \div 2 ]{c _ {1} \times (- 1)} \left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & 1 & 0 \\ - 1 & 0 & 1 \\ \dots & \dots & \dots \\ - 3 & 2 & 0 \\ - 2 & 5 & - 2 \end{array} \right)
$$

$$
\xrightarrow {c _ {1} + c _ {3}} \left( \begin{array}{r r r} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ - 3 & 2 & 0 \\ - 4 & 5 & - 2 \end{array} \right)
$$

所以

$$
\boldsymbol {X} = \left( \begin{array}{c c c} - 3 & 2 & 0 \\ - 4 & 5 & - 2 \end{array} \right)
$$

在利用矩阵的初等变换求解矩阵方程时，首先要保证逆阵存在，否则不能使用.

## 小结

矩阵是线性代数的重要概念之一,也是重要的数学工具.它不仅在数学中有许多应用,而且在物理、化学等其他学科和工程技术中也有广泛的应用.

因此我们不仅要掌握矩阵的有关概念，而且要掌握矩阵的运算以及有关的方法。

在矩阵概念中，要弄清 $m \times n$ 阶矩阵、零矩阵、 $n$ 阶方阵、非奇异矩阵及分块矩阵等的意义；矩阵的转置、逆矩阵的求法；对角矩阵、对称矩阵以及单位矩阵的关系。

在矩阵运算中要注意求和差的矩阵必须是同阶矩阵；数乘矩阵时，矩阵中每一个元素同乘该数；两个矩阵相乘必须是左矩阵的列数等于右矩阵的行数，且矩阵乘法不符合交换律，两个非零矩阵相乘其积可能是零矩阵等等。

应熟练掌握矩阵的初等变换的三种形式,能辨别行阶梯形矩阵及行最简形矩阵.理解矩阵秩的概念,掌握矩阵的初等变换求解n个未知量m个方程的线性方程组及矩阵的秩.

## 习题二

1. 计算：

$$
\left( \begin{array}{l l l} 2 & 5 & 8 \\ - 3 & 7 & 9 \end{array} \right) + \left( \begin{array}{c c c} 0 & - 2 & 1 \\ - 3 & 2 & 4 \end{array} \right) \tag {1}
$$

$$
(2) 5 \left( \begin{array}{l l} 1 & 0 \\ 0 & 0 \end{array} \right) - 3 \left( \begin{array}{l l} 0 & 1 \\ 0 & 0 \end{array} \right) + 2 \left( \begin{array}{l l} 1 & 1 \\ 1 & 1 \end{array} \right)
$$

2. 设 $A = \begin{pmatrix} 1 & -2 & 3 \\ 4 & 3 & -1 \end{pmatrix}$ , $B = \begin{pmatrix} 2 & 0 & 2 \\ 3 & 1 & 4 \end{pmatrix}$ .

(1) 若矩阵 X 满足 $A + X - 2B = 0$ ，求矩阵 X；

(2) 若矩阵 Y 满足 $2(A-Y)=4(B-Y)$ ，求矩阵 Y；

(3) 若矩阵 X, Y 满足

$$
\left\{ \begin{array}{l} \boldsymbol {X} + \boldsymbol {Y} = \boldsymbol {A} \\ 2 \boldsymbol {X} - \boldsymbol {Y} = \boldsymbol {B} \end{array} \right.
$$

求矩阵 X, Y.

3. 计算下列矩阵的乘积：

$$
(1) (2, 4, 6, 8) \left( \begin{array}{l} 1 \\ 3 \\ 5 \\ 7 \end{array} \right)
$$

$$
(2) \left( \begin{array}{l} 1 \\ 2 \\ 3 \end{array} \right) (3, 2, 1)
$$

$$
\left( \begin{array}{l} 2 \\ 3 \\ 1 \end{array} \right) (1, 2)\tag{3}
$$

(4) 

$$
\left( \begin{array}{c c c} 4 & 3 & 1 \\ 5 & 7 & 0 \\ 1 & - 2 & 3 \end{array} \right) \left( \begin{array}{c} 5 \\ 1 \\ 2 \end{array} \right)\tag{5}
$$

$$
\left(x _ {1}, x _ {2}, x _ {3}\right) \left( \begin{array}{l l l} a _ {1 1} & a _ {1 2} & a _ {1 3} \\ a _ {2 1} & a _ {2 2} & a _ {2 3} \\ a _ {3 1} & a _ {3 2} & a _ {3 3} \end{array} \right) \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right)
$$

(6) 

$$
\left( \begin{array}{c c c c} 2 & 1 & 4 & 0 \\ 1 & - 1 & 3 & 4 \end{array} \right) \left( \begin{array}{c c c} 1 & 3 & 1 \\ 0 & - 1 & 2 \\ 1 & - 2 & 1 \\ 4 & 0 & - 2 \end{array} \right)
$$

4. 设

$$
\boldsymbol {A} = \left( \begin{array}{l l} 1 & 2 \\ 1 & 3 \end{array} \right), \boldsymbol {B} = \left( \begin{array}{l l} 1 & 0 \\ 1 & 2 \end{array} \right)
$$

问：

(1) $AB = BA$ 吗?

(2) $(\mathbf{A} + \mathbf{B})^2 = \mathbf{A}^2 + 2\mathbf{A}\mathbf{B} + \mathbf{B}^2$ 吗？

(3) $(\mathbf{A} + \mathbf{B})(\mathbf{A} - \mathbf{B}) = \mathbf{A}^2 -\mathbf{B}^2$ 吗？

5. 判断以下各式(或命题)是否成立：

$$
(1) 3 \left| \begin{array}{l l} 2 & 4 \\ 1 & 3 \end{array} \right| = \left| \begin{array}{l l} 6 & 1 2 \\ 1 & 3 \end{array} \right|;
$$

$$
(2) 3 \left( \begin{array}{l l} 2 & 4 \\ 1 & 3 \end{array} \right) = \left( \begin{array}{l l} 6 & 1 2 \\ 1 & 3 \end{array} \right);
$$

(3) 若矩阵 A, B, C 满足 AB = AC，则 B = C;

(4) 若矩阵 $A \neq 0$ , AB = 0, 则 B = 0;

(5) 若 $A^{2}=0$ ，则 A=0；

(6) 若 A, B 是满足 AB = BA 的 n 阶方阵，则 $(A + B)^{2} = A^{2} + 2AB + B^{2}$ .

6. 设

$$
\boldsymbol {A} = \left( \begin{array}{r r r} 1 & 2 & 3 \\ 0 & 3 & 4 \\ - 1 & - 2 & 2 \end{array} \right), \boldsymbol {B} = \left( \begin{array}{r r r} 1 & - 1 & 1 \\ - 1 & 1 & 1 \\ 1 & 1 & 1 \end{array} \right)
$$

求 $3AB-2A$ 及 $A^{T}B$ .

7. 计算

$$
D = \left| \begin{array}{c c c c} a & b & c & d \\ - b & a & - d & c \\ - c & d & a & - b \\ - d & - c & b & a \end{array} \right|
$$

提示：利用公式 $|AB|=|A||B|$ ，则 $D^{2}=DD^{\mathrm{T}}$ 。

8.（1）设

$$
\boldsymbol {A} = \left( \begin{array}{c c} 1 & 0 \\ \lambda & 1 \end{array} \right)
$$

求 $A^{2}, A^{3}, \cdots, A^{k}$ ;

(2) 设

$$
\mathbf {A} = \left( \begin{array}{c c c c} \lambda_ {1} & & & \mathbf {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \mathbf {0} & & & \lambda_ {n} \end{array} \right)
$$

求 $A^{k}$ .

9. 设

$$
\boldsymbol {A} = \left( \begin{array}{r r r} 4 & 2 & 3 \\ - 1 & 2 & 3 \\ 1 & 1 & 0 \end{array} \right)
$$

且 $AB = A + 2B$ ，求 B.

10. 设 $A^k = 0$ ( $k$ 为正整数), 证明:

$$
(E - A) ^ {- 1} = E + A + A ^ {2} + \dots + A ^ {k - 1}
$$

11. 设 $n$ 阶方阵 $\mathbf{A}$ 的伴随矩阵为 $\mathbf{A}^*$ ，证明：

(1) 若 $\left|A\right|=0$ ，则 $\left|A^{*}\right|=0$ ;

(2) $|\mathbf{A}^{*}| = |\mathbf{A}|^{n - 1}$ . 

12. 设 $f(x)$ 为一实数范围内的多项式

$$
f (x) = a _ {n} x ^ {n} + a _ {n - 1} x ^ {n - 1} + \dots + a _ {1} x + a _ {0}
$$

$\pmb{A}$ 为一个 $n$ 阶方阵，称

$$
f (\mathbf {A}) = a _ {n} \mathbf {A} ^ {n} + a _ {n - 1} \mathbf {A} ^ {n - 1} + \dots + a _ {1} \mathbf {A} + a _ {0} \mathbf {E}
$$

为矩阵 $\mathbf{A}$ 的多项式，若 $\mathbf{A} = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$ ， $f(x) = x^3 - 3x^2 + 3x - 1$ ，求 $f(\mathbf{A})$ 。

13. 判断下列矩阵是否可逆. 如果可逆, 求其逆矩阵.

$$
\left( \begin{array}{c c} 2 & 3 \\ 3 & 4 \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c} \cos \theta & - \sin \theta \\ \sin \theta & \cos \theta \end{array} \right)
$$

(4) 

$$
\left( \begin{array}{c c c} 1 & 0 & 0 \\ 1 & 2 & 0 \\ 1 & 2 & 3 \end{array} \right)\tag{3}
$$

(4) 

$$
\left( \begin{array}{c c c} 1 & 2 & - 1 \\ 3 & 4 & - 2 \\ 5 & - 4 & 1 \end{array} \right)\tag{5}
$$

$$
\left( \begin{array}{c c c c} 5 & 2 & 0 & 0 \\ 2 & 1 & 0 & 0 \\ 0 & 0 & 8 & 3 \\ 0 & 0 & 5 & 2 \end{array} \right)
$$

(6) 

$$
\left( \begin{array}{c c c c} a _ {1} & & & \mathbf {0} \\ & a _ {2} & & \\ & & \ddots & \\ \mathbf {0} & & & a _ {n} \end{array} \right) (a _ {1} a _ {2} \dots a _ {n} \neq 0)
$$

14. 设 $\begin{pmatrix}1 & 1 \\ 0 & 2 \\ 1 & -1\end{pmatrix}X = \begin{pmatrix}2 \\ 8 \\ -6\end{pmatrix}$ ，求 X.

15. 解下列矩阵方程：

$$
\left( \begin{array}{c c} 2 & 5 \\ 1 & 3 \end{array} \right) \boldsymbol {X} = \left( \begin{array}{c c} 3 & - 5 \\ 0 & 1 \end{array} \right)\tag{1}
$$

$$
\mathbf {X} \left( \begin{array}{c c c} 2 & 1 & - 1 \\ 2 & 1 & 0 \\ 1 & - 1 & 1 \end{array} \right) = \left( \begin{array}{c c c} 1 & - 1 & 3 \\ 4 & 3 & 2 \end{array} \right) \tag {2}\tag{3}
$$

$$
\left( \begin{array}{r r} 1 & 4 \\ - 1 & 2 \end{array} \right) \mathbf {X} \left( \begin{array}{c c} 2 & 0 \\ - 1 & 1 \end{array} \right) = \left( \begin{array}{c c} 3 & 1 \\ 0 & - 1 \end{array} \right)
$$

$$
\left( \begin{array}{c c c} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{array} \right) \mathbf {X} \left( \begin{array}{c c c} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{array} \right) = \left( \begin{array}{c c c} 1 & - 4 & 3 \\ 2 & 0 & - 1 \\ 1 & - 1 & 0 \end{array} \right)
$$

16. 利用逆阵解下列线性方程组：

$$
\left\{ \begin{array}{l} 2 x _ {1} - 5 x _ {2} = 4 \\ 3 x _ {1} - 8 x _ {2} = - 5 \end{array} \right. \tag {1}
$$

$$
(2) \left\{ \begin{array}{l} x _ {1} + x _ {3} = 2 \\ 2 x _ {1} + x _ {2} = 0 \\ - 3 x _ {1} + 2 x _ {2} - 5 x _ {3} = 4 \end{array} \right.
$$

17. 求下列线性变换的逆变换：

$$
\left\{ \begin{array}{l} y _ {1} = 3 x _ {1} - x _ {3} \\ y _ {2} = x _ {1} - x _ {2} + 2 x _ {3} \\ y _ {3} = 2 x _ {1} + x _ {2} - x _ {3} \end{array} \right.
$$

18. 设 $P^{-1}AP=\Lambda$ ，其中 $P=\begin{pmatrix}-1 & -4 \\ 1 & 1\end{pmatrix}$ ， $\Lambda=\begin{pmatrix}-1 & 0 \\ 0 & 2\end{pmatrix}$ ，求 $A^{11}$ .

19. 设

$$
\mathbf {A} = \left( \begin{array}{c c c c c} 3 & & 4 & & \\ & & & \mathbf {0} \\ 4 & & - 3 & & \\ & & & 2 & 0 \\ \mathbf {0} & & & & \\ & & & 2 & 2 \end{array} \right)
$$

求 $|A^{8}|$ 及 $A^{4}$ .

20. 化下列矩阵为行最简形矩阵：

(1) 

$$
\left( \begin{array}{c c c c} 1 & 0 & 2 & - 1 \\ 2 & 0 & 3 & 1 \\ 3 & 0 & 4 & - 3 \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c c c} 0 & 2 & - 3 & 1 \\ 0 & 3 & - 4 & 3 \\ 0 & 4 & - 7 & - 1 \end{array} \right)
$$

(3) 

$$
\left( \begin{array}{c c c c c} 1 & - 1 & 3 & - 4 & 3 \\ 3 & - 3 & 5 & - 4 & 1 \\ 2 & - 2 & 3 & - 2 & 0 \\ 3 & - 3 & 4 & - 2 & 1 \end{array} \right)
$$

(4) 

$$
\left( \begin{array}{c c c c c} 2 & 3 & 1 & - 3 & - 7 \\ 1 & 2 & 0 & - 2 & - 4 \\ 3 & - 2 & 8 & 3 & 0 \\ 2 & - 3 & 7 & 4 & 3 \end{array} \right)
$$

21. 求下列矩阵的秩，并求一个最高阶非零子式：

(1) 

$$
\left( \begin{array}{c c c c} 3 & 1 & 0 & 2 \\ 1 & - 1 & 2 & - 1 \\ 1 & 3 & - 4 & 4 \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c c c c} 3 & 2 & - 1 & - 3 & - 1 \\ 2 & - 1 & 3 & 1 & - 3 \\ 7 & 0 & 5 & - 1 & - 8 \end{array} \right)
$$

(3) 

$$
\left( \begin{array}{c c c c} 1 & \lambda & - 1 & 2 \\ 2 & - 1 & \lambda & 5 \\ 1 & 1 0 & - 6 & 1 \end{array} \right)
$$

(4) 

$$
\left( \begin{array}{r r r r r} 0 & 1 6 & - 7 & - 5 & 5 \\ 1 & - 5 & 2 & 1 & - 1 \\ - 1 & - 1 1 & 5 & 4 & - 4 \\ 2 & 6 & - 3 & - 3 & 7 \end{array} \right)
$$

22. 利用矩阵的初等行变换求解下列线性方程组：

(1) 

$$
\left\{ \begin{array}{l} 2 x _ {1} - 3 x _ {2} + 5 x _ {3} + 7 x _ {4} = 1 \\ 4 x _ {1} - 6 x _ {2} + 1 1 x _ {3} + 1 6 x _ {4} = 2 \\ 2 x _ {1} - 3 x _ {2} + 6 x _ {3} + 9 x _ {4} = 1 \end{array} \right.
$$

(2) 

$$
\left\{ \begin{array}{l} x _ {1} + x _ {2} + 2 x _ {3} - x _ {4} = 0 \\ 2 x _ {1} + x _ {2} + x _ {3} - x _ {4} = 0 \\ 2 x _ {1} + 2 x _ {2} + x _ {3} + 2 x _ {4} = 0 \end{array} \right.
$$

23. 应用矩阵的初等行变换，求下列矩阵的逆阵：

(1) 

$$
\left( \begin{array}{c c c} 3 & 2 & 1 \\ 3 & 1 & 5 \\ 3 & 2 & 3 \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c c c} 3 & - 2 & 0 & - 1 \\ 0 & 2 & 2 & 1 \\ 1 & - 2 & - 3 & - 2 \\ 0 & 1 & 2 & 1 \end{array} \right)
$$

24. 利用矩阵的初等行变换, 求解下列矩阵方程:

(1) 

$$
\left( \begin{array}{c c c} 4 & 1 & - 2 \\ 2 & 2 & 1 \\ 3 & 1 & - 1 \end{array} \right) \mathbf {X} = \left( \begin{array}{c c} 1 & - 3 \\ 2 & 2 \\ 3 & - 1 \end{array} \right)
$$

$$
\mathbf {X} \left( \begin{array}{c c c} 1 & 1 & - 1 \\ 2 & 1 & 0 \\ 1 & - 1 & 1 \end{array} \right) = \left( \begin{array}{c c c} 1 & - 1 & 3 \\ 4 & 3 & 2 \end{array} \right) \tag {2}
$$

25. 已知 $\mathbf{X}[\mathbf{E} - \mathbf{C}^{-1}\mathbf{B}]^{\mathrm{T}}\mathbf{C}^{\mathrm{T}} = \mathbf{E}$ ，其中

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} 1 & - 1 & 0 & 0 \\ 0 & 1 & - 1 & 0 \\ 0 & 0 & 1 & - 1 \\ 0 & 0 & 0 & 1 \end{array} \right), \boldsymbol {C} = \left( \begin{array}{c c c c} 2 & 1 & 3 & 4 \\ 0 & 2 & 1 & 3 \\ 0 & 0 & 2 & 1 \\ 0 & 0 & 0 & 2 \end{array} \right)
$$

求 $X$ .

26. 若三阶方阵 $\mathbf{A}, \mathbf{B}$ 满足 $A^{-1}BA = 6A + BA$ ，且

$$
\boldsymbol {A} = \left( \begin{array}{c c c} \frac {1}{2} & 0 & 0 \\ 0 & \frac {1}{4} & 0 \\ 0 & 0 & \frac {1}{7} \end{array} \right)
$$

求 B.

# 第三章 向量组的线性相关性与线性方程组

为了建立一般的线性方程组的理论,本章先讲述 n 维向量的定义以及它们的运算.在此基础上再讨论 n 维向量的线性相关性,引入 n 维向量组秩的概念,最后讨论线性方程组的解的结构问题.

## § 3.1 n 维向量及其线性运算

实际问题中,常遇到需要用由多个数构成的有序数组来确定的量,数学上把它归结为向量.

1. 定义 3.1 n 个有次序的数所组成的数组称为 n 维向量.

一般用黑体字母 $a, b, \cdots$ 或黑体希腊字母 $\alpha, \beta, \gamma, \cdots$ 表示向量，如：

$$
\boldsymbol {a} = \left(a _ {1}, a _ {2}, \dots , a _ {n}\right)
$$

称为 $n$ 维行向量，其中 $a_{i}$ 称为向量 $\pmb{a}$ 的第 $i$ 个分量. 又如：

$$
\boldsymbol {b} = \left( \begin{array}{c} b _ {1} \\ b _ {2} \\ \vdots \\ b _ {n} \end{array} \right)
$$

称为 n 维列向量， $b_{i}$ 为 b 的第 i 个分量。b 也可以写成 $\boldsymbol{b} = (b_{1}, b_{2}, \cdots, b_{n})^{\mathrm{T}}$ 。所有分量为零的向量称为零向量，记为 $\boldsymbol{0} = (0, 0, \cdots, 0)$ 。

向量可以看作是矩阵的特例，例如把向量 $(a_{1}, a_{2}, \cdots, a_{n})$ 看成是行矩阵

$$
\boldsymbol {A} _ {1 \times n} = (a _ {1}, a _ {2}, \dots , a _ {n}),
$$

反之，也可以把一个行矩阵看成为一个行向量，将列矩阵看作列向量.

2. 向量的运算 由于向量可以看作矩阵, 因此向量的运算与矩阵的运算相似, 对于向量 $a = (a_{1}, a_{2}, \cdots, a_{n}), b = (b_{1}, b_{2}, \cdots, b_{n})$ , 当且仅当 $a_{i} = b_{i} (i = 1, 2, \cdots, n)$ 时称两向量相等, 记作 $a = b$ .

(1) 向量加法.

$$
\boldsymbol {a} + \boldsymbol {b} = (a _ {1}, a _ {2}, \dots , a _ {n}) + (b _ {1}, b _ {2}, \dots , b _ {n}) = (a _ {1} + b _ {1}, a _ {2} + b _ {2}, \dots , a _ {n} + b _ {n})
$$

定义负向量： $-a=(-a_{1},-a_{2},\cdots,-a_{n})$ ，则向量减法为 $a-b=a+(-b)$ 

(2) 向量的数乘. 向量的数乘定义为

$$
k a = k (a _ {1}, a _ {2}, \dots , a _ {n}) = (k a _ {1}, k a _ {2}, \dots , k a _ {n}) \quad (k \text {为任一实数})
$$

向量的数乘及加法运算统称为向量的线性运算，它满足下述运算规律：设 $\alpha, \beta, \gamma$ 都是 $n$ 维向量， $k, l$ 是实数，则 $① \alpha + \beta = \beta + \alpha$ $② (\alpha + \beta) + \gamma = \alpha + (\beta + \gamma)$ $③ \alpha + 0 = \alpha$ $④ \alpha + (-\alpha) = 0$ $⑤ 1 \cdot \alpha = \alpha$ $⑥ k(l\alpha) = (kl)\alpha$ $⑦ k(\alpha + \beta) = k\alpha + k\beta$ $⑧ (k + l)\alpha = k\alpha + l\alpha$ 

例3-1 已知向量 $\pmb{\alpha}_{1} = (3,2,3, - 2),\pmb{\alpha}_{2} = (1,9,3,1),\pmb{\alpha}_{3} = (5,1,0,0)$ 求满足 $2(\pmb {\alpha}_1 - \pmb {\beta}) + 3(\pmb {\alpha}_2 + \pmb {\beta}) = 4(\pmb {\alpha}_3 + \pmb {\alpha}_1)$ 的向量 $\pmb{\beta}$ 

解 左边 $= 2(\pmb{\alpha}_1 - \pmb{\beta}) + 3(\pmb{\alpha}_2 + \pmb{\beta}) = 2\pmb{\alpha}_1 + 3\pmb{\alpha}_2 + \pmb{\beta}$ 右边 $= 4(\pmb{\alpha}_3 + \pmb{\alpha}_1)$ 

所以 $\boldsymbol{\beta}=2\alpha_{1}-3\alpha_{2}+4\alpha_{3}=(6,4,6,-4)-(3,27,9,3)+(20,4,0,0)$ $=(23,-19,-3,-7)$ 

现在我们从向量的角度观察线性方程组，例如线性方程组

$$
\left\{ \begin{array}{l} x _ {1} + 2 x _ {2} - x _ {3} + x _ {4} = 5 \\ 2 x _ {1} - x _ {2} + x _ {3} + 3 x _ {4} = 4 \\ 3 x _ {1} + x _ {2} + 4 x _ {4} = 9 \end{array} \right.
$$

它的矩阵形式为

$$
\left( \begin{array}{c c c c} 1 & 2 & - 1 & 1 \\ 2 & - 1 & 1 & 3 \\ 3 & 1 & 0 & 4 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = \left( \begin{array}{c} 5 \\ 4 \\ 9 \end{array} \right)
$$

设 $\alpha_{1}=\begin{pmatrix}1\\2\\3\end{pmatrix},\alpha_{2}=\begin{pmatrix}2\\-1\\1\end{pmatrix},\alpha_{3}=\begin{pmatrix}-1\\1\\0\end{pmatrix},\alpha_{4}=\begin{pmatrix}1\\3\\4\end{pmatrix},\beta=\begin{pmatrix}5\\4\\9\end{pmatrix}$ 

也可把上述线性方程组写成

$$
x _ {1} \left[ \begin{array}{l} 1 \\ 2 \\ 3 \end{array} \right] + x _ {2} \left[ \begin{array}{c} 2 \\ - 1 \\ 1 \end{array} \right] + x _ {1} \left[ \begin{array}{c} - 1 \\ 1 \\ 0 \end{array} + x _ {1} \left[ \begin{array}{l} 1 \\ 3 \\ 4 \end{array} \right] = \left[ \begin{array}{l} 5 \\ 4 \\ 9 \end{array} \right] \right.
$$

或 $x_{1}\alpha_{1}+x_{2}\alpha_{2}+x_{3}\alpha_{3}+x_{4}\alpha_{4}=\beta$ （称为线性方程组的向量形式）

## § 3.2 向量的线性相关性

## 一、线性相关和线性无关

对于向量 $\pmb{\alpha}_{1} = (2, 2, 3), \pmb{\alpha}_{2} = (1, -2, 5), \pmb{\alpha}_{3} = (2, 8, -4)$ 有关系式 $2\pmb{\alpha}_{1} + (-2)\pmb{\alpha}_{2} + (-1)\pmb{\alpha}_{3} = \mathbf{0}$ . 也就是说，对于 $\pmb{\alpha}_{1}, \pmb{\alpha}_{2}, \pmb{\alpha}_{3}$ ，存在不全为零的三个数 $2, -2, -1$ ，使前述关于 $\pmb{\alpha}_{1}, \pmb{\alpha}_{2}, \pmb{\alpha}_{3}$ 的线性等式成立，但对于向量 $\pmb{\alpha}_{1}, \pmb{\alpha}_{2}$ 由于它们不存在不同时为零的数 $k_{1}$ 与 $k_{2}$ ，使 $k_{1}\pmb{\alpha}_{1} + k_{2}\pmb{\alpha}_{2} = \mathbf{0}$ 成立。这里所述两种截然不同的性质，正是向量间的线性相关与线性无关的属性。

定义 3.2 设向量 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 是 m 个 n 维向量，如果存在不全为 0 的 m 个数 $k_{1}, k_{2}, \cdots, k_{m}$ ，使 $k_{1}\alpha_{1} + k_{2}\alpha_{2} + \cdots + k_{m}\alpha_{m} = 0$ 成立，则向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 称为线性相关。如果这样的数不存在，即只有当 $k_{1} = k_{2} = \cdots = k_{m} = 0$ 时，式 $k_{1}\alpha_{1} + k_{2}\alpha_{2} + \cdots + k_{m}\alpha_{m} = 0$ 成立，则这 m 个向量称为线性无关。

因此前面的向量组 $\alpha_{1},\alpha_{2}$ 线性无关，而向量组 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性相关.

由定义知：一个零向量线性相关；一个非零向量线性无关；含有零向量的向量组必线性相关.

事实上，对任意 $k \neq 0$ ，恒有 $k0 = 0, k0 + 0\alpha_{1} + \cdots + 0\alpha_{n} = 0$ ；若 $k \neq 0, \alpha \neq 0$ ，则 $k\alpha \neq 0$ 。

例 3-2 证明 n 维向量 $\varepsilon_{1}=(1,0,\cdots,0)$ 

$$
\begin{array}{r l} \varepsilon_ {1} & = (1, 0, \dots , 0) \\ \varepsilon_ {2} & = (0, 1, \dots , 0) \\ & \dots \dots \\ \varepsilon_ {n} & = (0, 0, \dots , 1) \end{array}
$$

线性无关.

证明 设 $k_{1}\varepsilon_{1} + k_{2}\varepsilon_{2} + \cdots + k_{n}\varepsilon_{n} = 0$ ，由于

$$
\begin{array}{r l} k _ {1} \pmb {\varepsilon} _ {1} + k _ {2} \pmb {\varepsilon} _ {2} + \dots + k _ {n} \pmb {\varepsilon} _ {n} & = k _ {1} (1, 0, \dots , 0) + k _ {2} (0, 1, \dots , 0) + \dots + k _ {n} (0, 0, \dots , 1) \\ & = (k _ {1}, k _ {2}, \dots , k _ {n}) \\ (k _ {1}, k _ {2}, \dots , k _ {n}) & = (0, 0, \dots , 0) \end{array}
$$

所以

因此

$$
k _ {1} = k _ {2} = k _ {3} = \dots = k _ {n} = 0
$$

故由线性无关定义知，向量组 $\varepsilon_{1}, \varepsilon_{2}, \cdots, \varepsilon_{n}$ 线性无关.

例3-3 设 $\mathbf{A}$ 是 $m \times n$ 矩阵， $\mathbf{B}$ 是 $n \times m$ 矩阵， $\mathbf{E}$ 是 $n$ 阶单位矩阵， $m > n$ ，已知 $\mathbf{BA} = \mathbf{E}$ ，试判断 $\mathbf{A}$ 的列向量组是否线性相关？为什么？

解 设 $A=(\alpha_{1},\alpha_{2},\cdots,\alpha_{n})$ ，其中 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n}$ 为 m 维列向量，即 A 看作是由 n 个 m 维列向量组成的，再设存在数 $k_{1},k_{2},\cdots,k_{n}$ ，使得

$$
k _ {1} \boldsymbol {\alpha} _ {1} + k _ {2} \boldsymbol {\alpha} _ {2} + \dots + k _ {n} \boldsymbol {\alpha} _ {n} = 0
$$

即

$$
(\pmb {\alpha} _ {1}, \pmb {\alpha} _ {2}, \dots , \pmb {\alpha} _ {n}) \left[ \begin{array}{c} {{k _ {1}}} \\ {{k _ {2}}} \\ {{\vdots}} \\ {{k _ {n}}} \end{array} \right] = \mathbf {0}, \text {或} \mathbf {A} \left[ \begin{array}{c} {{k _ {1}}} \\ {{k _ {2}}} \\ {{\vdots}} \\ {{k _ {n}}} \end{array} \right] = \mathbf {0}
$$

因为 BA = E，故上式两端同时左乘矩阵 B 有

$$
\left( \begin{array}{c} k _ {1} \\ k _ {2} \\ \vdots \\ k _ {n} \end{array} \right) = \mathbf {0}
$$

即 $k_{1}=k_{2}=\cdots=k_{n}=0$ ，因此矩阵 A 的列向量组线性无关.

例3-4 向量组 $\pmb{\alpha}_{1} = (2,1, - 1),\pmb{\alpha}_{2} = (-1,0,3),\pmb{\alpha}_{3} = (4,3,3)$ 是否线性相关？

解 只要能找到不全为零的数 $k_{1}, k_{2}, k_{3}$ 使 $k_{1} \pmb{\alpha}_{1} + k_{2} \pmb{\alpha}_{2} + k_{3} \pmb{\alpha}_{3} = \mathbf{0}$ 成立，向量组就线性相关，否则线性无关. 不妨设 $k_{1} \pmb{\alpha}_{1} + k_{2} \pmb{\alpha}_{2} + k_{3} \pmb{\alpha}_{3} = \mathbf{0}$ 

即

$$
k _ {1} (2, 1, - 1) + k _ {2} (- 1, 0, 3) + k _ {3} (4, 3, 3) = \mathbf {0}
$$

由向量加法及相等得方程组

$$
\left\{ \begin{array}{c} 2 k _ {1} - k _ {2} + 4 k _ {3} = 0 \\ k _ {1} + 3 k _ {3} = 0 \\ - k _ {1} + 3 k _ {2} + 3 k _ {3} = 0 \end{array} \right.
$$

求得

令 $k_{3} = 1$ ，则

$$
\begin{array}{r l} k _ {1} & = - 3 k _ {3}, k _ {2} = - 2 k _ {3} \\ k _ {1} & = - 3, k _ {2} = - 2 \end{array}
$$

即找到了一组不全为零的数： $k_{1}=-3,\quad k_{2}=-2,\quad k_{3}=1$ ，使 $k_{1}\alpha_{1}+k_{2}\alpha_{2}+k_{3}\alpha_{3}=0$ （成立）.
即 $-3\alpha_{1}-2\alpha_{2}+\alpha_{3}=0$ ，故 $\alpha_{1},\alpha_{2},\alpha_{3}$ 线性相关.

$$
k _ {1} \boldsymbol {\alpha} _ {1} + k _ {2} \boldsymbol {\alpha} _ {2} + \dots + k _ {m} \boldsymbol {\alpha} _ {m} = 0
$$

所得的方程组是否有非零解. 若有非零解, 则向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 线性相关; 若只有零解, 那么向量组线性无关. 下面给出用求矩阵秩的方法来讨论向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 是否线性相关. 其步骤如下:

(1) 由向量组构作矩阵 A，使矩阵 A 的第 i 列元素依次为 $\alpha_{i}$ 的分量；

(2) 求 A 的秩 $R(A)$ . 若 $R(A) = m$ ，则向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 线性无关；若 $R(A) < m$ ，则向量组线性相关. 如例 3-4:

$$
\boldsymbol {A} = \left( \begin{array}{r r r} 2 & - 1 & 4 \\ 1 & 0 & 3 \\ - 1 & 3 & 3 \end{array} \right) \xrightarrow [ r _ {2} + r _ {3} ]{r _ {1} - r _ {2}} \left( \begin{array}{r r r} 1 & - 1 & 1 \\ 0 & 3 & 6 \\ - 1 & 3 & 3 \end{array} \right) \xrightarrow [ r _ {2} \div 3 ]{r _ {3} + r _ {1}} \left( \begin{array}{r r r} 1 & - 1 & 1 \\ 0 & 1 & 2 \\ 0 & 2 & 4 \end{array} \right) \xrightarrow [ r _ {3} - 2 r _ {2} ]{r _ {3} - 2 r _ {2}} \left( \begin{array}{r r r} 1 & - 1 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 0 \end{array} \right)
$$

得 $R(A)=2<3$ ，所以向量组 $\alpha_{1},\alpha_{2}\cdot\alpha_{3}$ 线性相关.

## 二、线性组合

定义 3.3 设 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 和 $\beta$ 都是 n 维向量，若存在一组数 $k_{1}, k_{2}, \cdots, k_{m}$ 使

$$
\boldsymbol {\beta} = k _ {1} \boldsymbol {\alpha} _ {1} + k _ {2} \boldsymbol {\alpha} _ {2} + \dots + k _ {m} \boldsymbol {\alpha} _ {m}
$$

则称 $\beta$ 是 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 的线性组合，或称 $\beta$ 可由 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 线性表示。如：

$$
\boldsymbol {\alpha} _ {1} = \binom {1} {2}, \boldsymbol {\alpha} _ {2} = \binom {3} {5}, \boldsymbol {\beta} = \binom {0} {1}
$$

显然， $\beta=3\alpha_{1}-\alpha_{2}$ ，即 $\beta$ 可由 $\alpha_{1},\alpha_{2}$ 线性表示，是 $\alpha_{1},\alpha_{2}$ 的线性组合.

这样，线性方程组

$$
\left\{ \begin{array}{l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \dots + a _ {1 n} x _ {n} = b _ {1} \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \dots + a _ {2 n} x _ {n} = b _ {2} \\ \dots \dots \\ a _ {m 1} x _ {1} + a _ {m 2} x _ {2} + \dots + a _ {m n} x _ {n} = b _ {m} \end{array} \right.
$$

也可用线性组合写出(即向量形式)

$$
x _ {1} \boldsymbol {\alpha} _ {1} + x _ {2} \boldsymbol {\alpha} _ {2} + \dots + x _ {n} \boldsymbol {\alpha} _ {n} = \boldsymbol {\beta}
$$

式中

$$
\boldsymbol {\alpha} _ {j} = \left( \begin{array}{c} a _ {1 j} \\ a _ {2 j} \\ \vdots \\ a _ {m j} \end{array} \right) (j = 1, 2, \dots , n), \boldsymbol {\beta} = \left( \begin{array}{c} b _ {1} \\ b _ {2} \\ \vdots \\ b _ {m} \end{array} \right)
$$

## § 3.3 向量组的秩

如果向量组线性相关,可证得其中有某个(某些)向量可由其余向量线性表示.那么是否能从向量组里找出尽可能少的向量去线性表示向量组里的向量呢?为此引入向量组的秩的概念.

定义 3.4 设有向量组 A，如果在 A 中能选出 r 个向量 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{r}$ ，满足

(1) $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{r}$ 组成的向量组 $A_{n}$ 线性无关.

(2) 向量组 A 中任意 $r+1$ 个向量 (如果 A 中有 $r+1$ 个向量) 都线性相关，则称向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{r}$ 是向量组 A 的一个最大线性无关向量组 (简称为最大无关组).

定义3.4的另一描述：

设 A 是 n 维向量所组成的向量组，在 A 中选取 r 个向量 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{r}$ ，如果满足

(1) $\alpha_{1},\alpha_{2},\cdots,\alpha,$ 线性无关.

（2）对于任意 $\alpha\in A,\alpha$ 可由 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 线性表示，则称向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 为向量组 A 的一个最大线性无关向量组（简称为最大无关组）.

如： $\boldsymbol{\alpha}_{1}=(2,-1,3,1)$ ， $\boldsymbol{\alpha}_{2}=(4,-2,5,4)$ ， $\boldsymbol{\alpha}_{3}=(2,-1,4,-1)$ ，由于

$$
3 \alpha_ {1} + (- 1) \alpha_ {2} + (- 1) \alpha_ {3} = 0
$$

所以 $\pmb{\alpha}_{1},\pmb{\alpha}_{2},\pmb{\alpha}_{3}$ 线性相关，而 $\pmb{\alpha}_{1},\pmb{\alpha}_{2}$ 线性无关.因此 $\pmb{\alpha}_{1},\pmb{\alpha}_{2}$ 是向量组 $\pmb{\alpha}_{1},\pmb{\alpha}_{2},\pmb{\alpha}_{3}$ 的最大线性无关向量组.

容易验证 $\alpha_{1},\alpha_{3}$ 及 $\alpha_{2},\alpha_{3}$ 也是向量组 $\alpha_{1},\alpha_{2},\alpha_{3}$ 的最大无关组.因此该向量组的最大无关组不是唯一的.但是，从例中可见向量组的最大无关组所含向量个数却是相等的.一般地，有如下定理：

定理3.1 一个向量组中，不论存在多少个最大无关向量组，它的任意两个最大无关组所含的向量个数必定相等.

由此可见，向量组 $\mathbf{A}$ 的最大无关组所含向量个数是向量组 $\mathbf{A}$ 的一个不变量，由向量组 $\mathbf{A}$ 确定.因此，有如下定义：

定义 3.5 向量组的最大无关组所含的向量个数称为该向量组的秩.

没有最大无关组的向量组规定它的秩为0.

上节判断向量组的线性相关性时已用到矩阵秩的概念. 其实向量组秩也一样, 可将向量组写成矩阵形式, 该矩阵的秩, 即为向量组的秩. 下面引进矩阵行秩、列秩的概念:

有 $m \times n$ 矩阵

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {m 1} & a _ {m 2} & \dots & a _ {m n} \end{array} \right)
$$

它的 $m$ 个行对应于 $m$ 个 $n$ 维行向量

$$
\boldsymbol {a} _ {i} = \left(a _ {i 1}, a _ {i 2}, \dots , a _ {i n}\right) (i = 1, 2, \dots , m)
$$

它的 $n$ 个列对应于 $n$ 个 $m$ 维列向量

$$
\boldsymbol {\beta} _ {j} = \left( \begin{array}{c} a _ {1 j} \\ a _ {2 j} \\ \vdots \\ a _ {m j} \end{array} \right) (j = 1, 2, \dots , n)
$$

向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 及向量组 $\beta_{1}, \beta_{2}, \cdots, \beta_{n}$ 分别称为矩阵 A 的行向量组、列向量组.

由此可见，对于含有有限维数的行(列)向量的向量组，可以构作一个矩阵，使其行(列)向量组为已知向量组.

定义 3.6 矩阵 A 的行向量组、列向量组的秩，分别称为矩阵 A 的行秩、列秩.

例3-5 求矩阵 $\pmb{A}$ 的行秩、列秩：

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} 1 & 0 & 1 & 2 \\ 0 & 1 & 1 & 2 \\ 0 & 0 & 0 & 0 \end{array} \right)
$$

解 考虑矩阵 A 的行向量组

$$
\boldsymbol {\alpha} _ {1} = (1, 0, 1, 2), \quad \boldsymbol {\alpha} _ {2} = (0, 1, 1, 2), \quad \boldsymbol {\alpha} _ {3} = (0, 0, 0, 0)
$$

由于 $\pmb{\alpha}_{1},\pmb{\alpha}_{2}$ 是向量组 $\pmb{\alpha}_{1},\pmb{\alpha}_{2},\pmb{\alpha}_{3}$ 的一个最大无关组，因此矩阵 $\pmb{A}$ 的行秩等于2.

考虑矩阵 $\mathbf{A}$ 的列向量组

$$
\boldsymbol {\beta} _ {1} = \left( \begin{array}{l} 1 \\ 0 \\ 0 \end{array} \right), \quad \boldsymbol {\beta} _ {2} = \left( \begin{array}{l} 0 \\ 1 \\ 0 \end{array} \right), \quad \boldsymbol {\beta} _ {3} = \left( \begin{array}{l} 1 \\ 1 \\ 0 \end{array} \right), \quad \boldsymbol {\beta} _ {4} = \left( \begin{array}{l} 2 \\ 2 \\ 0 \end{array} \right)
$$

由于 $\pmb{\beta}_{1},\pmb{\beta}_{2}$ 是向量组 $\pmb{\beta}_{1},\pmb{\beta}_{2},\pmb{\beta}_{3},\pmb{\beta}_{4}$ 的一个最大无关组，因此矩阵 $\mathbf{A}$ 的列秩等于2.

由于上例矩阵的秩 $\mathbf{R}(\mathbf{A}) = 2$ 。因此，例3-5中矩阵 $\mathbf{A}$ 的行秩等于矩阵 $\mathbf{A}$ 的列秩等于 $\mathrm{R}(\mathbf{A}) = 2$ 。这个结论对于任意 $m \times n$ 矩阵都成立。有如下定理：

定理3.2 矩阵 $A$ 的行秩等于矩阵 $A$ 的列秩，也等于矩阵 $A$ 的秩 $\mathbf{R}(A)$ .

综上所述，我们得到求向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 的秩及最大无关组的方法和步骤：

(1) 将向量 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 构成一个矩阵 A，使矩阵 A 的第 i 列元素依次为向量 $\alpha_{i}$ 的分量.

(2) 用矩阵初等行变换将 A 化为行阶梯形矩阵 B，于是向量组的秩等于 R(B).

(3) 找出行阶梯形矩阵 B 中所有非零行第一个非零元素所在的列, 然后在矩阵 A 中

找到同序数的列，将这些列向量组成向量组，此即为原向量组的一个最大无关组.

(4) 若将 B 继续化为行最简形矩阵, 还可直接写出用最大无关组线性表示的其余向量.

例3-6 求向量组

$$
\boldsymbol {\alpha} _ {1} = (1, 2, 3, 0), \boldsymbol {\alpha} _ {2} = (- 1, - 2, 0, 3). \boldsymbol {\alpha} _ {3} = (2, 4, 6, 0),
$$

$$
\boldsymbol {\alpha} _ {4} = (1, - 2, - 1, 0), \boldsymbol {\alpha} _ {5} = (0, 0, 1, 1)
$$

的秩. 并且写出其一个最大无关组, 并将各向量用此最大无关组线性表示.

解 由向量组构成矩阵 A，并作初等行变换

$$
\mathbf {A} = \left( \begin{array}{c c c c c} 1 & - 1 & 2 & 1 & 0 \\ 2 & - 2 & 4 & - 2 & 0 \\ 3 & 0 & 6 & - 1 & 1 \\ 0 & 3 & 0 & 0 & 1 \end{array} \right) \xrightarrow [ r _ {3} - 3 r _ {1} ]{r _ {2} - 2 r _ {1}} \left( \begin{array}{c c c c c} 1 & - 1 & 2 & 1 & 0 \\ 0 & 0 & 0 & - 4 & 0 \\ 0 & 3 & 0 & - 4 & 1 \\ 0 & 3 & 0 & 0 & 1 \end{array} \right)
$$

$$
\xrightarrow {r _ {3} - r _ {2}} \left( \begin{array}{c c c c c} 1 & - 1 & 2 & 1 & 0 \\ 0 & 0 & 0 & - 4 & 0 \\ 0 & 3 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right) \xrightarrow {r _ {2} \leftrightarrow r _ {3}} \left( \begin{array}{c c c c c} 1 & - 1 & 2 & 1 & 0 \\ 0 & 3 & 0 & 0 & 1 \\ 0 & 0 & 0 & - 4 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right)
$$

因为初等变换不改变矩阵的秩，求得 $R(A) = 3$ 。由最后一个矩阵可看出行阶梯形矩阵的三个非零行的第一个非零元所在列为第一、二、四列，从而原向量组中的 $\alpha_{1}, \alpha_{2}, \alpha_{4}$ 是一个最大无关组。将最后一个矩阵化为行最简型矩阵

$$
\left( \begin{array}{c c c c c} 1 & 0 & 2 & 0 & \frac {1}{3} \\ 0 & 1 & 0 & 0 & \frac {1}{3} \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right)
$$

从此矩阵可看出：

$$
\begin{array}{l} \pmb {\alpha} _ {1} = \pmb {\alpha} _ {1} + 0 \pmb {\alpha} _ {2} + 0 \pmb {\alpha} _ {4} \\ \pmb {\alpha} _ {2} = 0 \pmb {\alpha} _ {1} + \pmb {\alpha} _ {2} + 0 \pmb {\alpha} _ {4} \\ \pmb {\alpha} _ {3} = 2 \pmb {\alpha} _ {1} + 0 \pmb {\alpha} _ {2} + 0 \pmb {\alpha} _ {4} \\ \pmb {\alpha} _ {4} = 0 \pmb {\alpha} _ {1} + 0 \pmb {\alpha} _ {2} + \pmb {\alpha} _ {4} \\ \pmb {\alpha} _ {5} = \frac {1}{3} \pmb {\alpha} _ {4} + \frac {1}{3} \pmb {\alpha} _ {2} + 0 \pmb {\alpha} _ {4} \end{array}
$$

## § 3.4 线性方程组

对于线性方程组

$$
\left\{ \begin{array}{l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \dots + a _ {1 n} x _ {n} = b _ {1} \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \dots + a _ {2 n} x _ {n} = b _ {2} \\ \dots \dots \\ a _ {m 1} x _ {1} + a _ {m 2} x _ {2} + \dots + a _ {m n} x _ {n} = b _ {m} \end{array} \right.\tag{3-1}
$$

记

$$
\mathbf {A} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {m 1} & a _ {m 2} & \dots & a _ {m n} \end{array} \right), \mathbf {X} = \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {n} \end{array} \right), \mathbf {b} = \left( \begin{array}{c} b _ {1} \\ b _ {2} \\ \vdots \\ b _ {m} \end{array} \right)
$$

方程组可写成矩阵形成 AX = b.

当线性方程组(3-1)的右端各项 $b_{1}, b_{2}, \cdots, b_{m}$ 不全为零，即 $b \neq 0$ 时，称方程组为非齐次线性方程组.

当 $b_{1}, b_{2}, \cdots, b_{m}$ 全为零，即

$$
\boldsymbol {b} = \left( \begin{array}{c} 0 \\ 0 \\ \vdots \\ 0 \end{array} \right) = \mathbf {0}
$$

时称方程组为齐次线性方程组.

根据向量的定义还可将方程组写为

$$
x _ {1} \boldsymbol {\beta} _ {1} + x _ {2} \boldsymbol {\beta} _ {2} + \dots + x _ {n} \boldsymbol {\beta} _ {n} = \boldsymbol {b}
$$

式中

$$
\boldsymbol {\beta} _ {j} = \left( \begin{array}{c} a _ {1 j} \\ a _ {2 j} \\ \vdots \\ a _ {m j} \end{array} \right) (j = 1, 2, \dots , n), \boldsymbol {b} = \left( \begin{array}{c} b _ {1} \\ b _ {2} \\ \vdots \\ b _ {m} \end{array} \right).
$$

讨论线性方程组是否有解,可以用矩阵秩来判断,也可以用向量组 $\boldsymbol{\beta}_{j}(j=1,2,\cdots,n)$ 是否能线性表示 b 来判断,其实质是一样的.

## 一、线性方程组有解的条件

1. 非齐次线性方程组, 其矩阵形式为 AX = b ( $b \neq 0$ )

若 $m = n$ ，由克莱姆法则知非齐次线性方程组有唯一解的条件是 $\mid A\mid \neq 0$ ，但对 $m\neq n$ ， $\mathbf{A}$ 不能求行列式，或 $m = n$ ，但 $\mid A\mid = 0$ 就不能用克莱姆法则判断解的情况.下面详细讨论其各种条件下解的情况.

定理3.3 非齐次线性方程组 $AX = b$ 有解的充分必要条件是方程组的系数矩阵 $A$ 与增广矩阵 $B = (A - b)$ 的秩相等.

证明 设 $\mathrm{R}(\mathbf{A}) = r$ ，因为线性方程组 $A\mathbf{X} = \mathbf{b}$ 的增广矩阵 $\mathbf{B}$ 仅比系数矩阵 $\mathbf{A}$ 多一列，所以增广矩阵 $\mathbf{B}$ 的秩 $\mathrm{R}(\mathbf{B}) = r$ 或 $\mathrm{R}(\mathbf{B}) = r + 1$ 。故当用矩阵初等行变换将 $\mathbf{B}$ 化为行最简形阶梯矩阵 $\mathbf{P}$ 时，不妨设矩阵 $\mathbf{P}$ 为

$$
\boldsymbol {P} = \left( \begin{array}{c c c c c c c c} 1 & 0 & \dots & 0 & p _ {1, r - 1} & \dots & p _ {1 n} & d _ {1} \\ 0 & 1 & \dots & 0 & p _ {2, r - 1} & \dots & p _ {2 n} & d _ {2} \\ \vdots & \vdots & & \vdots & \vdots & & \vdots & \vdots \\ 0 & 0 & \dots & 1 & p _ {r, r - 1} & \dots & p _ {r n} & d _ {r} \\ 0 & 0 & \dots & 0 & 0 & \dots & 0 & d _ {r + 1} \\ 0 & 0 & \dots & 0 & 0 & \dots & 0 & 0 \\ \vdots & \vdots & & \vdots & \vdots & & \vdots & \vdots \\ 0 & 0 & \dots & 0 & 0 & \dots & 0 & 0 \end{array} \right)
$$

矩阵 $P$ 所确定的线性方程组是

$$
\left\{ \begin{array}{c c} x _ {1} + & p _ {1, r + 1} x _ {r + 1} + \dots + p _ {1 n} x _ {n} = d _ {1} \\ x _ {2} + & p _ {2, r + 1} x _ {r + 1} + \dots + p _ {2 n} x _ {n} = d _ {2} \\ & \dots \dots \\ & x _ {r} + p _ {r, r + 1} x _ {r + 1} + \dots + p _ {m} x _ {n} = d _ {r} \\ & 0 = d _ {r + 1} \\ & 0 = 0 \\ & \dots \dots \\ & 0 = 0 \end{array} \right.\tag{3 - 2}
$$

该方程组是非齐次线性方程组 AX = b 的同解方程组，它是否有解取决于等式 $0 = d_{r+1}$ 是否成立。从而推得方程组 $(3-2)$ 有解的充分必要条件是 $d_{r+1} = 0$ 。

因为矩阵经初等变换后其秩不变，所以当 $d_{r+1} = 0$ （即有解）时， $\mathrm{R}(\pmb {B}) = r = \mathrm{R}(\pmb {A})$ 当 $d_{r-1}\neq 0$ （即无解）时， $\mathrm{R}(\pmb {B}) = r + 1\neq \mathrm{R}(\pmb {A})$ 证毕

定理的证明其实隐含着求解方程组的方法，请看下例：

例3-7 求解线性方程组

$$
\left\{ \begin{array}{l} 2 x + y - z + w = 1 \\ 4 x + 2 y - 2 z + w = 2 \\ 2 x + y - z - w = 1 \end{array} \right.
$$

解 增广矩阵

$$
\boldsymbol {B} = \left( \begin{array}{c c c c c} 2 & 1 & - 1 & 1 & 1 \\ 4 & 2 & - 2 & 1 & 2 \\ 2 & 1 & - 1 & - 1 & 1 \end{array} \right) \xrightarrow [ r _ {1} - r _ {1} ]{r _ {2} - 2 r _ {1}} \left( \begin{array}{c c c c c} 2 & 1 & - 1 & 1 & 1 \\ 0 & 0 & 0 & - 1 & 0 \\ 0 & 0 & 0 & - 2 & 0 \end{array} \right)
$$

$$
\xrightarrow [ r _ {3} + 2 r _ {2} ]{r _ {2} \times (- 1)} \left( \begin{array}{c c c c c} 2 & 1 & - 1 & 0 & 1 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right)
$$

因为 $\mathrm{R}(\mathbf{A}) = \mathrm{R}(\mathbf{B}) = r = 2$ ，所以方程组有解.

写出同解方程组为

$$
\left\{ \begin{array}{c} 2 x + y - z = 1 \\ w = 0 \end{array} \right.
$$

可以看出有两个未知量可作为自由量，将含 $x, z$ 的项移到等式右边得

$$
\left\{ \begin{array}{l} y = 1 - 2 x + z \\ w = 0 \end{array} \right.
$$

令 $x = c_{1}, z = c_{2}$ 得原方程组的解为

$$
\left\{ \begin{array}{l l} x = c _ {1} \\ y = - 2 c _ {1} + c _ {2} + 1 \\ z = c _ {2} \\ w = 0 \end{array} \right. (c _ {1}, c _ {2} \text {取任意常数})
$$

或

$$
\left( \begin{array}{c} x \\ y \\ z \\ w \end{array} \right) = c _ {1} \left( \begin{array}{c} 1 \\ - 2 \\ 0 \\ 0 \end{array} \right) + c _ {2} \left( \begin{array}{c} 0 \\ 1 \\ 1 \\ 0 \end{array} \right) + \left( \begin{array}{c} 0 \\ 1 \\ 0 \\ 0 \end{array} \right)
$$

从上例可见，当非齐次线性方程组有解且 $r < n$ （ $n$ 为未知数的个数），非齐次线性方程组 $AX = b$ 有无穷多个解。一般有如下定理：

定理3.4 若非齐次线性方程组 $A_{m \times n} X_{n \times 1} = b_{m \times 1}$ 有解，即 $\mathrm{R}(A) = \mathrm{R}(B) = r$ .

(1) 若 $r = n$ ，则方程组有唯一解；

(2) 若 r < n，则方程组有无穷多个解.

例3-8 $\alpha$ 为何值时线性方程组

$$
\left\{ \begin{array}{l} a x _ {1} + x _ {2} + x _ {3} = 1 \\ x _ {1} + a x _ {2} + x _ {3} = \alpha \\ x _ {1} + x _ {2} + a x _ {3} = \alpha^ {2} \end{array} \right.
$$

(1) 有唯一解；(2) 有无穷多解；(3) 无解.

解（1）当 $\mathrm{R}(\pmb {B}) = \mathrm{R}(\pmb {A}) = 3$ 时，方程组有唯一解.即 $|\mathbf{A}| \neq 0$ 时有唯一解，由

$$
| \textbf {A} | = \left| \begin{array}{c c c} {\alpha} & {1} & {1} \\ {1} & {\alpha} & {1} \\ {1} & {1} & {\alpha} \end{array} \right| = (\alpha - 1) ^ {2} (\alpha + 2) \neq 0
$$

求得当 $\alpha \neq 1$ 且 $\alpha \neq -2$ 时方程组有唯一解.

(2) 增广矩阵

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} \alpha & 1 & 1 & 1 \\ 1 & \alpha & 1 & \alpha \\ 1 & 1 & \alpha & \alpha^ {2} \end{array} \right) \xrightarrow {r _ {3} \leftrightarrow r _ {1}} \left( \begin{array}{c c c c} 1 & 1 & \alpha & \alpha^ {2} \\ 1 & \alpha & 1 & \alpha \\ \alpha & \cdot 1 & 1 & 1 \end{array} \right)
$$

$$
\xrightarrow [ r _ {3} - \alpha r _ {1} ]{r _ {2} - r _ {1}} \left[ \begin{array}{c c c c} 1 & 1 & \alpha & \alpha^ {2} \\ 0 & \alpha - 1 & 1 - \alpha & \alpha (1 - \alpha) \\ 0 & 1 - \alpha & (1 - \alpha) (1 + \alpha) & (1 - \alpha) (1 + \alpha + \alpha^ {2}) \end{array} \right]
$$

$$
\xrightarrow {r _ {3} + r _ {2}} \left( \begin{array}{c c c c} 1 & 1 & \alpha & \alpha^ {2} \\ 0 & \alpha - 1 & 1 - \alpha & \alpha (1 - \alpha) \\ 0 & 0 & (1 - \alpha) (2 + \alpha) & (1 - \alpha) (1 + \alpha) ^ {2} \end{array} \right)
$$

当 $\alpha = 1$ 时， $R(B) = R(A) = 1$ ，所以方程组有无穷多个解。

(3) 由(2)知 $\alpha = -2$ 时, $R(A) = 2$ , $R(B) = 3$ , 所以方程组无解.

2. 对齐次线性方程组

$$
\left\{ \begin{array}{l} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \dots + a _ {1 n} x _ {n} = 0 \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \dots + a _ {2 n} x _ {n} = 0 \\ \dots \dots \\ a _ {m 1} x _ {1} + a _ {m 2} x _ {2} + \dots + a _ {m n} x _ {n} = 0 \end{array} \right.\tag{3 - 3}
$$

显然 $x_{1} = x_{2} = \dots = x_{n} = 0$ 是该方程组的解，这个解称为齐次线性方程组的零解。如果一组不全为零的数是齐次线性方程组的解，则这个解称为齐次线性方程组的非零解。齐次线性方程组一定有零解，但不一定有非零解。根据对非齐次线性方程组的讨论，对齐次线性方程组有如下推论：

推论 对于齐次线性方程组 $A_{m\times n}X_{n-1}=0_{m-1}$ 

(1) 若 $R(A)=n$ ，则方程组有唯一的零解；

(2) 若 $R(A)=r<n$ ，则方程组有无穷多个解.

由(2)知，当 $m = n$ 时，齐次线性方程组有非零解的充分必要条件是其系数行列式 $\mid A\mid = 0$ 

## 二、线性方程组的解结构

## 1. 齐次线性方程组的解结构

齐次线性方程组(3-3)的矩阵方程形式为 AX = 0，有如下性质：

性质3.1 若 $\pmb{\xi}_{1},\pmb{\xi}_{2}$ 是方程组(3-3)的解，则 $\pmb{\xi}_{1} + \pmb{\xi}_{2}$ 也是方程组(3-3)的解.

证明 因为 $\pmb{\xi}_{1},\pmb{\xi}_{2}$ 是方程组的解，所以 $A\xi_{1} = 0$ ， $A\xi_{2} = 0$ ，于是

$$
\boldsymbol {A} \left(\boldsymbol {\xi} _ {1} + \boldsymbol {\xi} _ {2}\right) = \boldsymbol {A} \boldsymbol {\xi} _ {1} + \boldsymbol {A} \boldsymbol {\xi} _ {2} = \mathbf {0} + \mathbf {0} = \mathbf {0}
$$

即 $\pmb{\xi}_{1} + \pmb{\xi}_{2}$ 满足方程组(3-3)，因此它是方程组(3-3)的解.

性质3.2 若 $X = \xi$ 是(3-3)的解， $k$ 是实数，则 $X = k\xi$ 也是方程组(3-3)的解.

证明 $\pmb{\xi}$ 是方程组(3-3)的解，所以有 $A\xi = 0$ ，于是

$$
\boldsymbol {A} (k \boldsymbol {\xi}) = k (\boldsymbol {A} \boldsymbol {\xi}) = k \boldsymbol {0} = \boldsymbol {0}
$$

即 $X = k\xi$ 满足方程组(3-3)，因此它是方程组(3-3)的解.

由这两个性质很容易推出如下的结论：

若 $\xi_{1},\xi_{2},\cdots,\xi$ ，是方程组(3-3)的解，则它们的任意一个线性组合

$$
k _ {1} \xi_ {1} + k _ {2} \xi_ {2} + \dots + k _ {s} \xi_ {s} \quad (k _ {1}, k _ {2}, \dots , k _ {s} \text {为任意实数})
$$

也是方程组(3-3)的解.

为了讨论齐次线性方程组的解结构,我们先引进基础解系概念.

定义 3.7 如果 $\xi_{1}, \xi_{2}, \cdots, \xi_{s}$ 是齐次方程组 (3-3) 的解向量组的一个最大无关组，则 $\xi_{1}, \xi_{2}, \cdots, \xi_{s}$ 称为方程组 (3-3) 的一个基础解系.

由定义知，若向量组 $\xi_{1},\xi_{2},\cdots,\xi$ 是方程组(3-3)的一个基础解系，则它的线性组合 $C_{1}\xi_{1}+C_{2}\xi_{2}+\cdots+C_{s}\xi_{s}$ 即为方程组(3-3)的所有解，其中 $C_{1},C_{2},\cdots,C_{s}$ 为任意常数.

下面我们证明当 $R(A) = r < n$ 时，齐次线性方程组(3-3)的基础解系一定存在，同时给出求基础解系的一种方法.

因为 $\mathbf{R}(\mathbf{A}) = r < n$ ，不妨设线性方程组(3-3)的系数矩阵 $\mathbf{A}$ 通过初等行变换后化为如下行最简形阶梯矩阵

$$
\left( \begin{array}{c c c c c c c c} 1 & 0 & \dots & 0 & p _ {1, r + 1} & p _ {1, r + 2} & \dots & p _ {1 n} \\ 0 & 1 & \dots & 0 & p _ {2, r - 1} & p _ {2, r + 2} & \dots & p _ {2 n} \\ \vdots & \vdots & & \vdots & \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & 1 & p _ {r, r + 1} & p _ {r, r + 2} & \dots & p _ {r n} \\ 0 & 0 & \dots & 0 & 0 & 0 & \dots & 0 \\ \vdots & \vdots & & \vdots & \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & 0 & 0 & 0 & \dots & 0 \end{array} \right)
$$

对应有同解方程组

$$
\left\{ \begin{array}{l} x _ {1} = - p _ {1, r + 1} x _ {r + 1} - p _ {1, r + 2} x _ {r + 2} - \dots - p _ {1 n} x _ {n} \\ x _ {2} = - p _ {2, r + 1} x _ {r + 1} - p _ {2, r + 2} x _ {r + 2} - \dots - p _ {2 n} x _ {n} \\ \dots \dots \\ x _ {r} = - p _ {r, r + 1} x _ {r + 1} - p _ {r, r + 2} x _ {r + 2} - \dots - p _ {r n} x _ {n} \end{array} \right.
$$

上式中任给一组 $x_{r+1}, x_{r+2}, \cdots, x_{n}$ 的值，即唯一确定 $x_{1}, x_{2}, \cdots, x_{r}$ 的值，就得一个解，也就是原方程组的解。现在令 $x_{r+1}, x_{r+2}, \cdots, x_{n}$ 取下列 n-r 组数

$$
\left( \begin{array}{c} x _ {r + 1} \\ x _ {r + 2} \\ \vdots \\ x _ {n} \end{array} \right) = \left( \begin{array}{c} 1 \\ 0 \\ \vdots \\ 0 \end{array} \right), \left( \begin{array}{c} 0 \\ 1 \\ \vdots \\ 0 \end{array} \right), \dots , \left( \begin{array}{c} 0 \\ 0 \\ \vdots \\ 1 \end{array} \right)
$$

对应有

$$
\left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {r} \end{array} \right) = \left( \begin{array}{c} - p _ {1, r + 1} \\ - p _ {2, r + 1} \\ \vdots \\ - p _ {r, r + 1} \end{array} \right), \left( \begin{array}{c} - p _ {1, r + 2} \\ - p _ {2, r + 2} \\ \vdots \\ - p _ {r, r + 2} \end{array} \right), \dots , \left( \begin{array}{c} - p _ {1 n} \\ - p _ {2 n} \\ \vdots \\ - p _ {r n} \end{array} \right)
$$

记

$$
\boldsymbol {X} = \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {r} \\ x _ {r + 1} \\ \vdots \\ x _ {n} \end{array} \right)
$$

则可得 $n - r$ 组 $\pmb{X}$ 的解：

$$
\boldsymbol {\xi} _ {1} = \left( \begin{array}{c} - p _ {1, r + 1} \\ - p _ {2, r + 1} \\ \vdots \\ - p _ {r, r + 1} \\ 1 \\ 0 \\ \vdots \\ 0 \end{array} \right), \boldsymbol {\xi} _ {2} = \left( \begin{array}{c} - p _ {1, r + 2} \\ - p _ {2, r + 2} \\ \vdots \\ - p _ {r, r + 2} \\ 0 \\ 1 \\ \vdots \\ 0 \end{array} \right), \dots , \boldsymbol {\xi} _ {n - r} = \left( \begin{array}{c} - p _ {1 n} \\ - p _ {2 n} \\ \vdots \\ - p _ {m} \\ 0 \\ 0 \\ \vdots \\ 1 \end{array} \right)
$$

从而方程组(3-3)的全部解可表示为 $X=C_{1}\xi_{1}+C_{2}\xi_{2}+\cdots+C_{n-r}\xi_{n-r}$ ，其中 $C_{1},C_{2},\cdots,C_{n-r}$ 为任意常数。上式称为齐次线性方程组(3-3)的通解。

显然 $\xi_{1},\xi_{2},\cdots,\xi_{n-r}$ 是齐次线性方程组(3-3)的解，且方程组的任意一个解向量都可用 $\xi_{1},\xi_{2},\cdots,\xi_{n-r}$ 线性表示.

另一方面，由向量组 $\xi_{1},\xi_{2},\cdots,\xi_{n-r}$ 构作 $n\times(n-r)$ 矩阵B.

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} - p _ {1, r + 1} & - p _ {1, r + 2} & \dots & - p _ {1 n} \\ - p _ {2, r + 1} & - p _ {2, r + 2} & \dots & - p _ {2 n} \\ \vdots & \vdots & & \vdots \\ - p _ {r, r + 1} & - p _ {r, r + 2} & \dots & - p _ {m} \\ 1 & 0 & \dots & 0 \\ 0 & 1 & \dots & 0 \\ \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & 1 \end{array} \right)
$$

显然 $\pmb{B}$ 的最下方一个 $n - r$ 阶子式不等于零，又矩阵 $\pmb{B}$ 无更高阶子式，故

$$
\mathrm{R} (\boldsymbol {B}) = n - r
$$

因此向量组 $\xi_{1},\xi_{2},\cdots,\xi_{n-r}$ 线性无关.这就证明了 $\xi_{1},\xi_{2},\cdots,\xi_{n-r}$ 是方程组(3-3)的一个基础解系.

当 $R(A) = n$ 时，方程组(3-3)只有零解，没有基础解系.

例3-9 求齐次线性方程组

$$
\left\{ \begin{array}{c} 2 x _ {1} - 7 x _ {2} - 4 x _ {3} - 3 x _ {1} + 2 x _ {5} = 0 \\ x _ {1} + 3 x _ {2} + 2 x _ {3} - x _ {4} + x _ {5} = 0 \\ - x _ {1} + 3 x _ {2} - x _ {3} + 2 x _ {4} - x _ {5} = 0 \end{array} \right.
$$

的一个基础解系及通解.

解 对系数矩阵施行初等行变换

$$
\mathbf {A} = \left( \begin{array}{r r r r r} 2 & - 7 & - 4 & - 3 & 2 \\ 1 & 3 & 2 & - 1 & 1 \\ - 1 & 3 & - 1 & 2 & - 1 \end{array} \right) \xrightarrow {r _ {1} \leftrightarrow r _ {2}} \left( \begin{array}{r r r r r} 1 & 3 & 2 & - 1 & 1 \\ 2 & - 7 & - 4 & - 3 & 2 \\ - 1 & 3 & - 1 & 2 & - 1 \end{array} \right)
$$

$$
\xrightarrow [ r _ {3} + r _ {1} ]{r _ {2} - 2 r _ {1}} \left( \begin{array}{c c c c c} 1 & 3 & 2 & - 1 & 1 \\ 0 & - 1 3 & - 8 & - 1 & 0 \\ 0 & 6 & 1 & 1 & 0 \end{array} \right) \xrightarrow [ r _ {3} \div (- 7) ]{r _ {3} + r _ {2}} \left( \begin{array}{c c c c c} 1 & 3 & 2 & - 1 & 1 \\ 0 & - 1 3 & - 8 & - 1 & 0 \\ 0 & 1 & 1 & 0 & 0 \end{array} \right)
$$

$$
\xrightarrow [ r _ {3} \times (- 1) ]{r _ {2} \leftrightarrow r _ {3}} \left( \begin{array}{c c c c c} 1 & 3 & 2 & - 1 & 1 \\ 0 & 1 & 1 & 0 & 0 \\ 0 & 0 & - 5 & 1 & 0 \end{array} \right) \xrightarrow [ r _ {1} + r _ {2} ]{r _ {1} - 3 r _ {2}} \left( \begin{array}{c c c c c} 1 & 0 & - 6 & 0 & 1 \\ 0 & 1 & 1 & 0 & 0 \\ 0 & 0 & - 5 & 1 & 0 \end{array} \right)
$$

求得 $R(A)=3<5$ ，原方程组的同解方程组为

$$
\left\{ \begin{array}{c} x _ {1} - 6 x _ {4} + x _ {5} = 0 \\ x _ {2} + x _ {3} = 0 \\ - 5 x _ {3} + x _ {4} = 0 \end{array} \right.
$$

即

$$
\left\{ \begin{array}{l} x _ {1} = 6 x _ {3} - x _ {5} \\ x _ {2} = - x _ {3} \\ x _ {4} = 5 x _ {4} \end{array} \right.
$$

令

$$
\left( \begin{array}{l} {x _ {3}} \\ {x _ {5}} \end{array} \right) = \left( \begin{array}{l} {1} \\ {0} \end{array} \right) \text {及} \left( \begin{array}{l} {0} \\ {1} \end{array} \right)
$$

则对应有

$$
\left( \begin{array}{c} {{x _ {1}}} \\ {{x _ {2}}} \\ {{x _ {4}}} \end{array} \right) = \left( \begin{array}{c} {{6}} \\ {{- 1}} \\ {{5}} \end{array} \right) \text {及} \left( \begin{array}{c} {{- 1}} \\ {{0}} \\ {{0}} \end{array} \right)
$$

即得方程组的一个基础解系为

$$
\boldsymbol {\xi} _ {1} = \left( \begin{array}{r} 6 \\ - 1 \\ 1 \\ 5 \\ 0 \end{array} \right), \boldsymbol {\xi} _ {2} = \left( \begin{array}{r} - 1 \\ 0 \\ 0 \\ 0 \\ 1 \end{array} \right)
$$

方程组的通解为

$$
\boldsymbol {X} = \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \\ x _ {5} \end{array} \right) = C _ {1} \boldsymbol {\xi} _ {1} + C _ {2} \boldsymbol {\xi} _ {2} \quad (C _ {1}, C _ {2} \in \mathbf {R})
$$

对于上例，若令

$\begin{pmatrix}x_{3}\\x_{5}\end{pmatrix}=\begin{pmatrix}1\\1\end{pmatrix}$ 及 $\begin{pmatrix}1\\-1\end{pmatrix}$ (一定要线性无关组)

对应得

$$
\left( \begin{array}{c} {x _ {1}} \\ {x _ {2}} \\ {x _ {4}} \end{array} \right) = \left( \begin{array}{c} {5} \\ {- 1} \\ {5} \end{array} \right) \text {及} \left( \begin{array}{c} {7} \\ {- 1} \\ {5} \end{array} \right)
$$

即得另一基础解系

$$
\boldsymbol {\eta} _ {1} = \left( \begin{array}{r r} 5 & \\ - 1 & \\ 1 & \\ 5 & \\ 1 & \end{array} \right), \boldsymbol {\eta} _ {2} = \left( \begin{array}{r r} 7 & \\ - 1 & \\ 1 & \\ 5 & \\ - 1 & \end{array} \right)
$$

从而得通解

$$
\mathbf {X} = \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \\ x _ {5} \end{array} \right) = k _ {1} \pmb {\eta} _ {1} + k _ {2} \pmb {\eta} _ {2} \quad (k _ {1}, k _ {2} \in \mathbf {R})
$$

显然， $\pmb{\xi}_1, \pmb{\xi}_2$ 与 $\pmb{\eta}_1, \pmb{\eta}_2$ 是等价的，两个通解形式虽然不一样，但都含两个任意常数，且都可表示方程组的任一解.

上例中，未知量个数 $n = 5$ ，秩 $r = 3$ ，因而有 $n - r = 2$ 个自由变量。为了求得基础解系，自由变量的取值应满足最大无关组。上述第一种取值法的思路清晰，且不易找错，读者应领悟其中奥妙，并能灵活运用。

## 2. 非齐次线性方程组的解结构

设有非齐次线性方程组

$$
\boldsymbol {A} _ {m \times n} \boldsymbol {X} _ {n \times 1} = \boldsymbol {b} _ {m \times 1}\tag{3-4}
$$

其中 $b_{m\times 1}\neq 0$ ，它具有如下一些性质：

性质3.3 设 $\eta_{1}$ 及 $\eta_{2}$ 都是方程组(3-4)的解，则 $\eta_{1} - \eta_{2}$ 为对应的齐次线性方程组 $AX = 0$ 的解.

证明 $A(\eta_{1}-\eta_{2})=A\eta_{1}-A\eta_{2}=b-b=0$ ，即 $\eta_{1}-\eta_{2}$ 满足方程 AX=0.

性质3.4 设 $\pmb{\eta}$ 是方程组(3-4)的解， $\pmb{\xi}$ 是方程组 $AX = 0$ 的解，则 $\pmb{\xi} + \pmb{\eta}$ 仍是方程组(3-4)的解.

证明 $A(\xi + \eta) = A\xi + A\eta = 0 + b = b$ ，即 $\xi + \eta$ 满足方程组(3-4).

由以上两性质可知，若求得方程组(3-4)的一个解 $\pmb{\eta}^*$ ，则方程组(3-4)的任一解总可表示为 $X = \pmb{\xi} + \pmb{\eta}^*$ ，其中 $\pmb{\xi}$ 为方程组 $AX = 0$ 的解。又若方程组 $AX = 0$ 的通解为

$$
\boldsymbol {X} = k _ {1} \boldsymbol {\xi} _ {1} + k _ {2} \boldsymbol {\xi} _ {2} + \dots + k _ {n - r} \boldsymbol {\xi} _ {n - r}
$$

则方程组 $(3-4)$ 的任一解总可表示为

$$
\pmb {X} = k _ {1} \pmb {\xi} _ {1} + k _ {2} \pmb {\xi} _ {2} + \dots + k _ {n - r} \pmb {\xi} _ {n - r} + \pmb {\eta} ^ {*} (k _ {1}, k _ {2}, \dots , k _ {n - r} \text {为任意实数})
$$

此即方程组(3-4)的通解，其中 $\xi_{1},\xi_{2},\cdots,\xi_{n-r}$ 是方程组AX=0的基础解系，称 $\eta^{*}$ 为方程组(3-4)的特解.

例3-10 求解线性方程组

$$
\left\{ \begin{array}{l} x _ {1} + x _ {2} - 3 x _ {3} - x _ {4} = 1 \\ 3 x _ {1} - x _ {2} - 3 x _ {3} + 4 x _ {4} = 4 \\ x _ {1} + 5 x _ {2} - 9 x _ {3} - 8 x _ {4} = 0 \end{array} \right.
$$

解 对增广矩阵 B 施行初等行变换

$$
\boldsymbol {B} = \left( \begin{array}{c c c c c} 1 & 1 & - 3 & - 1 & 1 \\ 3 & - 1 & - 3 & 4 & 4 \\ 1 & 5 & - 9 & - 8 & 0 \end{array} \right) \xrightarrow [ r _ {3} - r _ {1} ]{r _ {2} - 3 r _ {1}} \left( \begin{array}{c c c c c} 1 & 1 & - 3 & - 1 & 1 \\ 0 & - 4 & 6 & 7 & 1 \\ 0 & 4 & - 6 & - 7 & - 1 \end{array} \right)
$$

$$
\xrightarrow [ r _ {2} \div (- 4) ]{r _ {3} + r _ {2}} \left[ \begin{array}{c c c c c} 1 & 1 & - 3 & - 1 & 1 \\ 0 & 1 & - \frac {3}{2} & - \frac {7}{4} & - \frac {1}{4} \\ 0 & 0 & 0 & 0 & 0 \end{array} \right] \xrightarrow {r _ {1} - r _ {2}} \left[ \begin{array}{c c c c c} 1 & 0 & - \frac {3}{2} & \frac {3}{4} & \frac {5}{4} \\ 0 & 1 & - \frac {3}{2} & - \frac {7}{4} & - \frac {1}{4} \\ 0 & 0 & 0 & 0 & 0 \end{array} \right]
$$

可见 $\mathbf{R}(\mathbf{A}) = \mathbf{R}(\mathbf{B}) = 2 < 4$ ，方程组的同解方程组为

$$
\left\{ \begin{array}{l} x _ {1} = \frac {3}{2} x _ {3} - \frac {3}{4} x _ {1} + \frac {5}{4} \\ x _ {2} = \frac {3}{2} x _ {3} + \frac {7}{4} x _ {1} - \frac {1}{4} \end{array} \right.
$$

取

$$
\binom{x _ {3}}{x _ {4}} = \binom{0}{0}
$$

则

$$
\binom{x _ {1}}{x _ {2}} = \left( \begin{array}{c} \frac {5}{4} \\ - \frac {1}{4} \end{array} \right)
$$

即得原方程组的一个特解

$$
\boldsymbol {\eta} ^ {*} = \left( \begin{array}{c} \frac {5}{4} \\ - \frac {1}{4} \\ 0 \\ 0 \end{array} \right)
$$

在对应的齐次线性方程组

$$
\left\{ \begin{array}{l} x _ {1} = \frac {3}{2} x _ {3} - \frac {3}{4} x _ {4} \\ x _ {2} = \frac {3}{2} x _ {3} + \frac {7}{4} x _ {4} \end{array} \right.
$$

中，取

$$
\binom {x _ {3}} {x _ {4}} = \binom {1} {0} \text {及} \binom {0} {1}
$$

则

$$
\left( \begin{array}{l} x _ {1} \\ x _ {2} \end{array} \right) = \left( \begin{array}{l} \frac {3}{2} \\ \frac {3}{2} \end{array} \right) \text {及} \left( \begin{array}{l} - \frac {3}{4} \\ \frac {7}{4} \end{array} \right)
$$

即得对应的齐次线性方程组的基础解系

$$
\boldsymbol {\xi} _ {1} = \left( \begin{array}{c} \frac {3}{2} \\ \frac {3}{2} \\ 1 \\ 0 \end{array} \right), \boldsymbol {\xi} _ {2} = \left( \begin{array}{c} - \frac {3}{4} \\ \frac {7}{4} \\ 0 \\ 1 \end{array} \right)
$$

于是所求通解为

$$
\left[ \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right] = k _ {1} \left[ \begin{array}{l} \frac {3}{2} \\ \frac {3}{2} \\ 1 \\ 0 \end{array} \right] + k _ {2} \left[ \begin{array}{c} - \frac {3}{4} \\ \frac {7}{4} \\ 0 \\ 1 \end{array} \right] + \left[ \begin{array}{c} \frac {5}{4} \\ - \frac {1}{4} \\ 0 \\ 0 \end{array} \right] (k _ {1}, k _ {2} \in \mathbf {R})
$$

## 小结

本章首先介绍向量组的线性相关性的概念,然后从此概念出发介绍线性方程组的解结构.

判别向量组的线性相关性，可归纳为如下方法：

(1) 若向量组中含有零向量，则向量组必线性相关；

(2) 若向量组中向量的个数大于向量的维数，则向量组线性相关；

(3) 若向量组中有两个向量对应分量成比例, 则向量组线性相关.

对于 $n$ 维向量的任意组合，可以用矩阵的方法来判别向量组的线性相关性，当矩阵的秩小于向量的个数时，则向量组线性相关.

对于 $n$ 个 $n$ 维向量组也可用 $n$ 维向量组构成的 $n$ 阶行列式的值是否为零来判别. 当该行列式的值等于零时, 此向量组线性相关.

如何找出向量组的任意一个最大无关组？可先将向量组构成矩阵，然后用矩阵的初等变换办法求出矩阵的秩（也即向量组的秩），然后求出向量组的一个最大线性无关组。

线性方程组可分为非齐次线性方程组与齐次线性方程组.

本章用矩阵方程形式讨论了它们有唯一解、无解、有无穷解的条件.

对于非齐次线性方程组有解的条件是 $\mathbb{R}(\pmb {A}) = \mathbb{R}(\pmb {B}) = r$ ，当 $r = n$ 时有唯一解；当 $r <   n$ 时，有无穷多解.有无穷多解时，通解(或一般解)可用一个特解与对应的齐次线性方程组通解之和表示.

对于齐次线性方程组必有零解，当 $R(A) = r < n$ 时，则方程组有无穷多解。有无穷多解时，通解用它的一个基础解系来表示，它可由齐次线性方程组的系数矩阵通过矩阵的初等行变换得到。

非齐次线性方程组的通解也可由非齐次线性方程组的系数矩阵的增广矩阵通过初等行变换得到. 由初等变换结果还可判断非齐次线性方程组是否有解.

## 习题三

1. 设 $\alpha_{1}=(1,1,0)$ , $\alpha_{2}=(0,1,1)$ , $\alpha_{3}=(3,4,0)$ , 求 $\alpha_{1}-\alpha_{2}$ 及 $3\alpha_{1}+2\alpha_{2}-\alpha_{3}$ .

2. 设 $-5(\pmb{\beta}_1 + \pmb{\beta}) + 4(\pmb{\beta}_2 - \pmb{\beta}) = 3(\pmb{\beta}_1 - \pmb{\beta})$ ，其中

$$
\boldsymbol {\beta} _ {1} = (2, 3, 0, 1) ^ {\mathrm{T}}, \boldsymbol {\beta} _ {2} = (1, 0, - 1, 0) ^ {\mathrm{T}}, \boldsymbol {\beta} _ {3} = (- 3, 1, - 2, 1) ^ {\mathrm{T}}
$$

求向量 $\beta$ .

3. 将 $\beta$ 表示为向量 $\alpha_{1}, \alpha_{2}, \alpha_{3}$ 的线性组合：

(1) $\pmb{\beta} = (4, 4, 5), \pmb{\alpha}_{1} = (1, 1, 0), \pmb{\alpha}_{2} = (2, 1, 3), \pmb{\alpha}_{3} = (0, 1, 2)$ ; 

(2) $\pmb{\beta} = (2, -1, 5), \pmb{\alpha}_{1} = (1, 0, 0), \pmb{\alpha}_{2} = (0, 1, 0), \pmb{\alpha}_{3} = (0, 0, 1)$ . 

4. 试判断下列向量组是否线性相关：

$$
\alpha_ {1} = (1, 1, 1), \alpha_ {2} = (1, 2, 3), \alpha_ {3} = (1, 6, 3) \tag {1}
$$

$$
(2) \boldsymbol {a} = \left( \begin{array}{l} 1 \\ 2 \\ 3 \end{array} \right), \boldsymbol {b} = \left( \begin{array}{l} 1 \\ - 4 \\ 1 \end{array} \right), \boldsymbol {c} = \left( \begin{array}{l} 1 \\ 1 4 \\ 7 \end{array} \right)
$$

$$
\varepsilon_ {1} = (4, - 5, 2, 6), \varepsilon_ {2} = (2, - 2, 1, 3) \tag {3}
$$

$$
\varepsilon_ {3} = (6, - 3, 3, 9), \varepsilon_ {4} = (4, - 1, 5, 6)
$$

5. 证明下列命题：

(1) 若向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m} (m \geqslant 2)$ 线性相关，那么此向量组中至少有一个向量能由其余 m-1 个向量线性表示.

(2) 若向量组 $\alpha_{1}, \alpha_{2}, \alpha_{3}$ 线性相关，则向量组 $\alpha_{1}, \alpha_{2}, \alpha_{3}, \alpha_{4}$ 也线性相关.

(3) 设 $\beta_{1}=\alpha_{1}+\alpha_{2},\beta_{2}=\alpha_{2}+\alpha_{3},\beta_{3}=\alpha_{3}+\alpha_{4},\beta_{4}=\alpha_{4}+\alpha_{5}$ ，证明向量组 $\beta_{1},\beta_{2},\beta_{3},\beta_{4}$ 线性相关.

(4) 若向量组 $\alpha_{1}, \alpha_{2}, \alpha_{3}, \alpha_{4}$ 线性无关, 那么向量组 $\alpha_{1}, \alpha_{2}, \alpha_{3}$ 也线性无关.

6. 设向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{m}$ 线性无关，问常数 m, t 满足什么条件时，向量组 $t\alpha_{2}-\alpha_{1}$ ， $m\alpha_{3}-\alpha_{2}, \alpha_{1}-\alpha_{3}$ 线性无关？线性相关？

7. 求下列向量组的秩和一个最大无关组：

$$
\alpha_ {1} = (1, 2, - 1, 4), \alpha_ {2} = (- 2, 0, 4, 1), \alpha_ {3} = (- 7, 1, 2, 4) \tag {1}
$$

(2) $\alpha_{1} = (5, 6, 7, 7), \alpha_{2} = (2, 0, 0, 0), \alpha_{3} = (0, 1, 0, 0), \alpha_{4} = (0, -1, -1, 0)$ 

$$
\boldsymbol {\alpha} _ {1} = \left( \begin{array}{r} 1 \\ 2 \\ - 1 \\ 4 \end{array} \right), \boldsymbol {\alpha} _ {2} = \left( \begin{array}{r} 9 \\ 1 0 0 \\ 1 0 \\ 4 \end{array} \right), \boldsymbol {\alpha} _ {3} = \left( \begin{array}{r} - 2 \\ - 4 \\ 2 \\ - 8 \end{array} \right) \tag {3}
$$

8. 利用初等变换求下列矩阵的行向量组的一个最大无关组：

(1) 

$$
\left( \begin{array}{c c c c} 2 5 & 3 1 & 1 7 & 4 3 \\ 7 5 & 9 4 & 5 3 & 1 3 2 \\ 7 5 & 9 4 & 5 4 & 1 3 4 \\ 2 5 & 3 2 & 2 0 & 4 8 \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c c c c} 1 & 1 & 2 & 2 & 1 \\ 0 & 2 & 1 & 5 & - 1 \\ 2 & 0 & 3 & - 1 & 3 \\ 1 & 1 & 0 & 4 & - 1 \end{array} \right)
$$

9. 求下列齐次线性方程组的基础解系及通解：

(1) 

$$
\left\{ \begin{array}{l} 2 x _ {1} + x _ {2} - x _ {3} + x _ {4} = 0 \\ 4 x _ {1} + 2 x _ {2} - 2 x _ {3} + x _ {4} = 0 \\ 2 x _ {1} + x _ {2} - x _ {3} - x _ {4} = 0 \end{array} \right.
$$

(2) 

$$
\left\{ \begin{array}{l} 4 x _ {1} + 3 x _ {2} - 5 x _ {3} = 0 \\ x _ {1} - 2 x _ {3} + 3 x _ {4} = 0 \\ x _ {2} - 3 x _ {3} + 4 x _ {4} = 0 \\ 3 x _ {1} + 2 x _ {2} - 5 x _ {4} = 0 \end{array} \right.
$$

(3) 

$$
\left\{ \begin{array}{l} x _ {1} - 8 x _ {2} + 1 0 x _ {3} + 2 x _ {4} = 0 \\ 2 x _ {1} + 4 x _ {2} + 5 x _ {3} - x _ {4} = 0 \\ 3 x _ {1} + 8 x _ {2} + 6 x _ {3} - 2 x _ {4} = 0 \end{array} \right.
$$

$$
n x _ {1} + (n - 1) x _ {2} + \dots + 2 x _ {n - 1} + x _ {n} = 0 \tag {4}
$$

10. 问 $\lambda, \mu$ 取何值时，齐次线性方程组

$$
\left\{ \begin{array}{l} \lambda x _ {1} + x _ {2} + x _ {3} = 0 \\ x _ {1} + \mu x _ {2} + x _ {3} = 0 \\ x _ {1} + 2 \mu x _ {2} + x _ {3} = 0 \end{array} \right.
$$

有非零解？

11. 非齐次线性方程组

$$
\left\{ \begin{array}{l} - 2 x _ {1} + x _ {2} + x _ {3} = - 2 \\ x _ {1} - 2 x _ {2} + x _ {3} = \lambda \\ x _ {1} + x _ {2} - 2 x _ {3} = \lambda^ {2} \end{array} \right.
$$

当 $\lambda$ 取何值时有解？并求出它的解.

12. 确定 $a, b$ 的值，使方程组

$$
\left\{ \begin{array}{l} x _ {1} + 2 x _ {2} - 2 x _ {3} + 2 x _ {4} = 2 \\ x _ {2} - x _ {3} - x _ {4} = 1 \\ x _ {1} + x _ {2} - x _ {3} + 3 x _ {4} = a \\ x _ {1} - x _ {2} + x _ {3} + 5 x _ {4} = b \end{array} \right.
$$

有解，并求其解.

13. 求下列非齐次线性方程组的一个特解及对应的齐次线性方程组的基础解系，并写出其通解：

(1) 

$$
\left\{ \begin{array}{l} x _ {1} + x _ {2} = 5 \\ 2 x _ {1} + x _ {2} + x _ {3} + 2 x _ {4} = 1 \\ 5 x _ {1} + 3 x _ {2} + 2 x _ {3} + 2 x _ {4} = 3 \end{array} \right.
$$

(2) 

$$
\left\{ \begin{array}{l} x _ {1} - 5 x _ {2} + 2 x _ {3} - 3 x _ {4} = 1 1 \\ 5 x _ {1} + 3 x _ {2} + 6 x _ {3} - x _ {4} = - 1 \\ 2 x _ {1} + 4 x _ {2} + 2 x _ {3} + x _ {4} = - 6 \end{array} \right.
$$

(3) 

$$
\left\{ \begin{array}{l} x _ {1} + 3 x _ {2} - x _ {3} + 2 x _ {4} = - 4 \\ - 3 x _ {1} + x _ {2} + 2 x _ {3} - 5 x _ {4} = - 1 \\ 2 x _ {1} - 3 x _ {2} - x _ {3} - x _ {4} = 4 \\ - 4 x _ {1} + 1 6 x _ {2} + x _ {3} + 3 x _ {4} = - 2 1 \end{array} \right.
$$

(4) 

$$
\left\{ \begin{array}{l} 2 x _ {1} - 3 x _ {2} + 5 x _ {3} + 7 x _ {4} = 1 \\ 4 x _ {1} - 6 x _ {2} + 2 x _ {3} + 3 x _ {4} = 2 \\ 2 x _ {1} - 3 x _ {2} - 1 1 x _ {3} - 1 5 x _ {4} = 1 \end{array} \right.
$$

14. 试求通过点 $M_{1}(0,0), M_{2}(1,0), M_{3}(-1,0), M_{4}(1,1), M_{5}(-1,1)$ 的二次曲线方程.

15. 设四元非齐次线性方程组的系数矩阵的秩为 3，已知 $\pmb{\eta}_{1}, \pmb{\eta}_{2}, \pmb{\eta}_{3}$ 是它的三个解向

量，且

$$
\boldsymbol {\eta} _ {1} = \left( \begin{array}{l} 2 \\ 3 \\ 4 \\ 5 \end{array} \right), \boldsymbol {\eta} _ {2} + \boldsymbol {\eta} _ {3} = \left( \begin{array}{l} 1 \\ 2 \\ 3 \\ 4 \end{array} \right)
$$

求该方程组的通解.

# 第四章 方阵的特征值及二次型

本章先讨论相似矩阵问题，即寻找一个可逆矩阵 $P$ ，将方阵 $\mathbf{A}$ 进行相似变换为对角阵：

$$
\boldsymbol {P} ^ {- 1} \boldsymbol {A} \boldsymbol {P} = \left( \begin{array}{c c c c} \lambda_ {1} & & & \boldsymbol {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \boldsymbol {0} & & & \lambda_ {n} \end{array} \right)
$$

为此我们引入特征值、特征向量及内积的概念。这些概念不仅是解决上述问题所必需的，而且在工程技术（如振动问题和稳定性问题、现代控制论、管理科学）中得到应用。最后讨论二次型化为标准型的问题。

## § 4.1 方阵的特征值和特征向量

引例 有一个二阶方阵 $\mathbf{A} = \begin{pmatrix} 3 & 4 \\ 5 & 2 \end{pmatrix}$ ,

当 $X = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$ 时， $Y = AX = \begin{pmatrix} 3 & 4 \\ 5 & 2 \end{pmatrix} \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 7 \\ 7 \end{pmatrix} = 7\begin{pmatrix} 1 \\ 1 \end{pmatrix} = 7X$ 

当 $X = \binom{2}{5}$ 时， $Y = AX = \begin{pmatrix} 3 & 4 \\ 5 & 2 \end{pmatrix} \begin{pmatrix} 2 \\ 5 \end{pmatrix} = \begin{pmatrix} 26 \\ 20 \end{pmatrix} \neq \lambda X$ （即找不到使等式成立的数 $\lambda$ ）
从上例可看出，对于给定的方阵 A，只有某些列向量 X 能找到数 $\lambda$ ，使得

$$
\pmb {A} \pmb {X} = \lambda \pmb {X} (\lambda \text {为某一个数})\tag{4 - 1}
$$

那么如何找到这样的列向量 X 及数 $\lambda$ 呢？下面就来讨论这个问题.

定义4.1 设 $\pmb{A}$ 是 $n$ 阶矩阵（即方阵），如果数 $\lambda$ 和 $n$ 维非零列向量 $\pmb{X}$ 使关系式 $AX = \lambda X$ 成立，那么这样的数 $\lambda$ 称为方阵 $\pmb{A}$ 的特征值，非零向量 $\pmb{X}$ 称为 $\pmb{A}$ 的对应于特征值 $\lambda$ 的特征向量.

(4-1)式也可写成

$$
(A - \lambda E) X = 0\tag{4 - 2}
$$

这是 $n$ 个未知数 $n$ 个方程的齐次线性方程组，它有非零解的充分必要条件是系数行列

式

$$
\mid \boldsymbol {A} - \lambda \boldsymbol {E} \mid = 0\tag{4 - 3}
$$

即

$$
\left| \begin{array}{c c c c} a _ {1 1} - \lambda & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} - \lambda & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} - \lambda \end{array} \right| = 0
$$

上式是以 $\lambda$ 为未知数的一元 $n$ 次方程，称为方阵 $\pmb{A}$ 的特征方程，其左端 $|\pmb{A} - \lambda \pmb{E}|$ 是 $\lambda$ 的 $n$ 次多项式，记作 $f(\lambda)$ ，称为方阵 $\pmb{A}$ 的特征多项式。(4-3)式可写为

$$
f (\lambda) = (- 1) ^ {n} \lambda^ {n} + (- 1) ^ {n - 1} (a _ {1 1} + a _ {2 2} + \dots + a _ {n n}) \lambda^ {n - 1} + \dots + | A | = 0
$$

显然，A 的特征值就是特征方程的解。特征方程式在复数范围内恒有解，其个数为方程中 $\lambda$ 的最高次数（重根按重数计算），因此，n 阶矩阵 A 有 n 个特征值。设 n 阶矩阵 $A = (a_{ij})$ 的特征值为 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{n}$ ，由多项式的根与系数之间的关系，有如下结论：

(1) $\lambda_{1} + \lambda_{2} + \dots +\lambda_{n} = a_{11} + a_{22} + \dots +a_{nn};$ 

(2) $\lambda_{1}\lambda_{2}\cdots\lambda_{n}=|A|$ . 

设 $\lambda = \lambda_{i}$ 为方阵 $\mathbf{A}$ 的一个特征值，为求出对应于特征值 $\lambda_{i}$ 的特征向量，解齐次线性方程组

$$
(\mathbf {A} - \lambda_ {i} \mathbf {E}) \mathbf {X} = 0\tag{4 - 4}
$$

若设 $p_{1}, p_{2}, \cdots, p_{r}$ 为它的一组基础解系，则

$$
C _ {1} \pmb {p} _ {1} + C _ {2} \pmb {p} _ {2} + \dots + C _ {r} \pmb {p} _ {r} (C _ {1}, C _ {2}, \dots , C _ {r} \text {取任意常数})
$$

为式(4-4)的所有解.从而对应于 $\lambda_{i}$ 的特征向量为

$$
C _ {1} \boldsymbol {p} _ {1} + C _ {2} \boldsymbol {p} _ {2} + \dots + C _ {r} \boldsymbol {p} _ {r}
$$

其中 $C_{1}, C_{2}, \cdots, C_{r}$ 为不同时为零的任意实数.

例4-1 求 $A = \begin{pmatrix} 3 & -1 \\ -1 & 3 \end{pmatrix}$ 的特征值和特征向量.

解 $\pmb{A}$ 的特征多项式为

$$
\mid \boldsymbol {A} - \lambda \boldsymbol {E} \mid = \left| \begin{array}{c c} 3 - \lambda & - 1 \\ - 1 & 3 - \lambda \end{array} \right| = (3 - \lambda) ^ {2} - 1 = 8 - 6 \lambda + \lambda^ {2} = (\lambda - 2) (\lambda - 4)
$$

求得 A 的特征值为 $\lambda_{1}=2,\lambda_{2}=4.$ 

当 $\lambda_{1} = 2$ 时，对应的特征向量应满足

$$
(\mathbf {A} - \lambda_ {1} \mathbf {E}) \mathbf {X} = \left( \begin{array}{c c} 3 - 2 & - 1 \\ - 1 & 3 - 2 \end{array} \right) \binom{x _ {1}}{x _ {2}} = \binom{0}{0}
$$

即

$$
\left\{ \begin{array}{l} x _ {1} - x _ {2} = 0 \\ - x _ {1} + x _ {2} = 0 \end{array} \right.
$$

解得 $x_{1} = x_{2}$ ，对应的基础解系可取为

$$
\boldsymbol {p} _ {1} = \binom{1}{1}
$$

所以 $C_1p_1(C_1 \neq 0)$ 是方阵 $\mathbf{A}$ 对应于 $\lambda_1 = 2$ 的全部特征向量.

当 $\lambda_{2} = 4$ 时，

$$
(\mathbf {A} - \lambda_ {2} \mathbf {E}) \mathbf {X} = \left( \begin{array}{l l} 3 - 4 & - 1 \\ - 1 & 3 - 4 \end{array} \right) \left( \begin{array}{l} x _ {1} \\ x _ {2} \end{array} \right) = \left( \begin{array}{l} 0 \\ 0 \end{array} \right)
$$

即

$$
\left( \begin{array}{l l} - 1 & - 1 \\ - 1 & - 1 \end{array} \right) \binom {x _ {1}} {x _ {2}} = \binom {0} {0}
$$

解得 $x_{1} = -x_{2}$ ，对应的基础解系可取为

$$
\boldsymbol {p} _ {2} = \left( \begin{array}{c} - 1 \\ 1 \end{array} \right)
$$

所以 $C_2p_2(C_2 \neq 0)$ 是方阵 $\mathbf{A}$ 对应于 $\lambda_2 = 4$ 的全部特征向量.

例4-2 求矩阵

$$
\mathbf {A} = \left( \begin{array}{r r r} 3 & 1 & 0 \\ - 4 & - 1 & 0 \\ 4 & - 8 & - 2 \end{array} \right)
$$

的特征值和特征向量.

解 $\pmb{A}$ 的特征方程为

$$
| \boldsymbol {A} - \lambda \boldsymbol {E} | = \left| \begin{array}{c c c} 3 - \lambda & 1 & 0 \\ - 4 & - 1 - \lambda & 0 \\ 4 & - 8 & - 2 - \lambda \end{array} \right| = - (\lambda + 2) (\lambda - 1) ^ {2} = 0
$$

求得 A 的特征值为 $\lambda_{1} = -2, \lambda_{2} = \lambda_{3} = 1.$ 

当 $\lambda_{1} = -2$ 时，解方程 $(A + 2E)X = 0$ ，系数矩阵经初等行变换后结果如下：

$$
\mathbf {A} + 2 \mathbf {E} = \left(\begin{array}{r r r}5&1&0\\- 4&1&0\\4&- 8&0\end{array}\right)\rightarrow \left(\begin{array}{r r r}1&0&0\\0&1&0\\0&0&0\end{array}\right)
$$

从而求得基础解系

$$
\boldsymbol {p} _ {1} = \left( \begin{array}{l} 0 \\ 0 \\ 1 \end{array} \right)
$$

所以 $C_1p_1(C_1 \neq 0)$ 是对应于 $\lambda_1 = -2$ 的全部特征向量.

当 $\lambda_{2} = \lambda_{3} = 1$ 时，解方程 $(A - E)X = 0$ ，系数矩阵经初等行变换后结果如下：

$$
\mathbf {A} - \mathbf {E} = \left(\begin{array}{r r r}2&1&0\\- 4&- 2&0\\4&- 8&- 3\end{array}\right)\rightarrow \left(\begin{array}{r r r}1&0&- \frac {3}{2 0}\\0&1&\frac {3}{1 0}\\0&0&0\end{array}\right)
$$

得基础解系

$$
\boldsymbol {p} _ {2} = \left( \begin{array}{c} \frac {3}{2 0} \\ - \frac {3}{1 0} \\ 1 \end{array} \right)
$$

所以 $C_2p_2(C_2 \neq 0)$ 是对应于 $\lambda_2 = \lambda_3 = 1$ 的全部特征向量.

例4-3 求矩阵

$$
\boldsymbol {A} = \left( \begin{array}{c c c} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{array} \right)
$$

的特征值和特征向量.

解 $\pmb{A}$ 的特征方程为

$$
| \mathbf {A} - \lambda \mathbf {E} | = \left| \begin{array}{c c c} - \lambda & 1 & 1 \\ 1 & - \lambda & 1 \\ 1 & 1 & - \lambda \end{array} \right| = - (\lambda - 2) (\lambda + 1) ^ {2} = 0
$$

故 A 的特征值为 $\lambda_{1}=2,\lambda_{2}=\lambda_{3}=-1.$ 

当 $\lambda_{1} = 2$ 时，解方程 $(A - 2E)X = 0$ ，由

$$
\boldsymbol {A} - 2 \boldsymbol {E} = \left(\begin{array}{c c c}- 2&1&1\\1&- 2&1\\1&1&- 2\end{array}\right)\rightarrow \left(\begin{array}{c c c}1&0&- 1\\0&1&- 1\\0&0&0\end{array}\right)
$$

得基础解系

$$
\boldsymbol {p} _ {1} = \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right)
$$

所以 $C_1p_1(C_1 \neq 0)$ 是对应于 $\lambda_1 = 2$ 的全部特征向量.

当 $\lambda_{2} = \lambda_{3} = -1$ 时，解方程 $(A + E)X = 0$ ，由

$$
\boldsymbol {A} + \boldsymbol {E} = \left(\begin{array}{l l l}1&1&1\\1&1&1\\1&1&1\end{array}\right)\rightarrow \left(\begin{array}{l l l}1&1&1\\0&0&0\\0&0&0\end{array}\right)
$$

得基础解系

$$
\boldsymbol {p} _ {2} = \left( \begin{array}{c} - 1 \\ 1 \\ 0 \end{array} \right), \boldsymbol {p} _ {3} = \left( \begin{array}{c} - 1 \\ 0 \\ 1 \end{array} \right)
$$

所以 $C_2p_2 + C_3p_3$ ( $C_2, C_3$ 不同时为零) 是对应于 $\lambda_2 = \lambda_3 = -1$ 的全部特征向量.

从上面三例可见，不同特征值所对应的特征向量线性无关.

一般有如下定理：

定理 4.1 设 A 是 n 阶方阵, $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{m}$ 是 A 的互不相等的特征值, $p_{1}, p_{2}, \cdots, p_{m}$ 依次是与之对应的特征向量, 则特征向量 $p_{1}, p_{2}, \cdots, p_{m}$ 线性无关.

## § 4.2 相似矩阵

## 一、相似矩阵及其性质

定义 4.2 设 A 和 B 都是 n 阶方阵, 若存在一个可逆的 n 阶方阵 P, 使 $P^{-1}AP = B$ , 则称 A 与 B 相似, 记为 $A \sim B$ ; 或说 B 是 A 的相似矩阵. 对 A 进行运算, $P^{-1}AP$ 称为对 A 进行相似变换.

对于矩阵

$$
\boldsymbol {A} = \left( \begin{array}{l l} 1 & 2 \\ 3 & 4 \end{array} \right), \boldsymbol {B} = \left( \begin{array}{c c} - 3 8 & - 1 0 2 \\ 1 6 & 4 3 \end{array} \right)
$$

存在可逆矩阵

$$
\boldsymbol {P} = \left( \begin{array}{c c} 2 & 5 \\ 1 & 3 \end{array} \right)
$$

满足 $P^{-1}AP = B$ ，因此 $A \sim B$ ，且 P 是将 A 变为 B 的相似变换矩阵.

定理4.2 若 $n$ 阶矩阵 $\pmb{A}$ 与 $\pmb{B}$ 相似，则 $\pmb{A}$ 与 $\pmb{B}$ 的特征多项式相同，从而 $\pmb{A}$ 与 $\pmb{B}$ 的特征值亦相同.

证明 因 A 与 B 相似, 即有可逆矩阵 P, 使 $P^{-1}AP = B$ . 故

$$
\begin{array}{r l} \mid B - \lambda E \mid = & \mid P ^ {- 1} A P - \lambda E \mid = \mid P ^ {- 1} A P - P ^ {- 1} (\lambda E) P \mid = \mid P ^ {- 1} \mid \mid A - \lambda E \mid \mid P \mid \\ = & \mid P ^ {- 1} \mid \mid P \mid \mid A - \lambda E \mid = \mid P ^ {- 1} P \mid \mid A - \lambda E \mid = \mid E \mid \mid A - \lambda E \mid = \mid A - \lambda E \mid \end{array}
$$

推论 若 $n$ 阶矩阵 $\pmb{A}$ 与对角形矩阵

$$
\boldsymbol {\Lambda} = \left( \begin{array}{c c c c} \lambda_ {1} & & & \mathbf {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \mathbf {0} & & & \lambda_ {n} \end{array} \right)
$$

相似，则 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{n}$ 即是 A 的 n 个特征值.

证明 因为 $\left|\boldsymbol{\Lambda}-\lambda\boldsymbol{E}\right|=(\lambda_{1}-\lambda)(\lambda_{2}-\lambda)\cdots(\lambda_{n}-\lambda)$ ，所以 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{n}$ 即是 A 的 n 个特征值，由定理 2 知 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{n}$ 也是 A 的 n 个特征值.

## 二、对角化方阵 $\pmb{A}$

对 $n$ 阶矩阵 $\pmb{A}$ , 寻求相似变换矩阵 $\pmb{P}$ . 使 $P^{-1}AP = \pmb{\Lambda}$ 为对角阵, 这就称为把方阵 $\pmb{A}$ 对角化.

假设已经找到可逆矩阵 P，使 $P^{-1}AP = \Lambda$ 为对角矩阵，我们来讨论 P 应满足什么关系？令

$$
\boldsymbol {P} = \left( \begin{array}{c c c c} p _ {1 1} & p _ {1 2} & \dots & p _ {1 n} \\ p _ {2 1} & p _ {2 2} & \dots & p _ {2 n} \\ \vdots & \vdots & & \vdots \\ p _ {n 1} & p _ {n 2} & \dots & p _ {n n} \end{array} \right), \boldsymbol {A} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right), \boldsymbol {\Lambda} = \left( \begin{array}{c c c c} \lambda_ {1} & & & \boldsymbol {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \boldsymbol {0} & & & \lambda_ {n} \end{array} \right)
$$

把 P 用其列向量表示为

$P = (p_{1}, p_{2}, \cdots, p_{n})$ ，其中 $p_{i} = \begin{pmatrix} p_{1i} \\ p_{2i} \\ \vdots \\ p_{ni} \end{pmatrix}$ ( $i = 1, 2, \cdots, n$ )

由 $P^{-1}AP = \Lambda$ 得 $AP = P\Lambda$ ，即

$$
\boldsymbol {A} \left(\boldsymbol {p} _ {1}, \boldsymbol {p} _ {2}, \dots , \boldsymbol {p} _ {n}\right) = \left(\boldsymbol {p} _ {1}, \boldsymbol {p} _ {2}, \dots , \boldsymbol {p} _ {n}\right) \left( \begin{array}{c c c c} \lambda_ {1} & & & \mathbf {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \mathbf {0} & & & \lambda_ {n} \end{array} \right)
$$

$$
= \left(\lambda_ {1} \boldsymbol {p} _ {1}, \lambda_ {2} \boldsymbol {p} _ {2}, \dots , \lambda_ {n} \boldsymbol {p} _ {n}\right)
$$

于是有

$$
\boldsymbol {A} \boldsymbol {p} _ {i} = \lambda_ {i} \boldsymbol {p} _ {i} (i = 1, 2, \dots , n)
$$

可见 $\lambda_{i}$ 是 A 的特征值，而 P 的列向量 $p_{i}$ 是 A 的对应于特征值 $\lambda_{i}$ 的特征向量。因为 P 可逆，而 $p_{1}, p_{2}, \cdots, p_{n}$ 是方阵 P 的列向量组，所以 $p_{1}, p_{2}, \cdots, p_{n}$ 线性无关。

反之，如果求得矩阵 A 的 n 个特征值 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{n}$ 及 A 对应于特征值 $\lambda_{i}$ 的特征向量 $p_{i} (i = 1, 2, \cdots, n)$ ，以 $p_{1}, p_{2}, \cdots, p_{n}$ 为矩阵列向量组构造矩阵 P，则满足

$$
\boldsymbol {A} \boldsymbol {P} = \boldsymbol {P} \boldsymbol {\Lambda} = \boldsymbol {P} \left( \begin{array}{c c c c} \lambda_ {1} & & & \boldsymbol {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \boldsymbol {0} & & & \lambda_ {n} \end{array} \right)
$$

(因特征向量不是唯一的, 所以矩阵 P 也不是唯一的, 并且 P 可能是复矩阵.) 余下的问题是: P 是否可逆? 即 $p_{1}, p_{2}, \cdots, p_{n}$ 是否线性无关? 如果 P 可逆, 那么便有 $P^{-1}AP = \Lambda$ , 即 A 与对角矩阵相似.

综上所述，得到以下定理：

定理4.3 $n$ 阶矩阵 $A$ 与某一对角矩阵相似(即 $A$ 能对角化)的充分必要条件是 $A$ 有 $n$ 个线性无关的特征向量.

注意 矩阵 A 的特征多项式 $\left|A-\lambda E\right|$ 是关于 $\lambda$ 的 n 次多项式，所以在复数范围内有 n 个根。重根按重数计算，即若 $\lambda_{0}$ 为特征方程的 k 重根，则认为 A 有 k 个特征值 $\lambda_{0}$ 。

当 $\pmb{A}$ 的特征方程有重根时，就不一定有 $n$ 个线性无关的特征向量，从而不一定能对角化。例如本章例4-2中 $\pmb{A}$ 有重根，但找不到三个线性无关的特征向量，所以不能对角化；而例4-3中 $\pmb{A}$ 也有重根，但却能找到三个线性无关的特征向量，因此能对角化。

已经求得

$$
\boldsymbol {A} = \left( \begin{array}{c c c} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{array} \right)
$$

的特征值为 $\lambda_{1}=2,\lambda_{2}=\lambda_{3}=-1$ ，对于 A 的特征向量可取为

$$
\boldsymbol {p} _ {1} = \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right), \boldsymbol {p} _ {2} = \left( \begin{array}{c} - 1 \\ 1 \\ 0 \end{array} \right), \boldsymbol {p} _ {3} = \left( \begin{array}{l} - 1 \\ 0 \\ 1 \end{array} \right)
$$

即相似变换矩阵 $\pmb{P}$ 可取为

$$
\boldsymbol {P} = \left(\boldsymbol {p} _ {1}, \boldsymbol {p} _ {2}, \boldsymbol {p} _ {3}\right) = \left( \begin{array}{c c c} 1 & - 1 & - 1 \\ 1 & 1 & 0 \\ 1 & 0 & 1 \end{array} \right)
$$

从而

$$
\boldsymbol {P} ^ {- 1} \boldsymbol {A} \boldsymbol {P} = \left( \begin{array}{c c c} 2 & 0 & 0 \\ 0 & - 1 & 0 \\ 0 & 0 & - 1 \end{array} \right)
$$

由定理4.3可得：

推论 如果 $n$ 阶矩阵 $\pmb{A}$ 的 $n$ 个特征值互不相等，则 $\pmb{A}$ 与对角矩阵相似.

一个 $n$ 阶矩阵具备什么条件才能对角化，是一个较为复杂的问题。我们对此不进行一般性讨论，而仅讨论 $\mathbf{A}$ 为实对称矩阵的情形。

## § 4.3 实对称矩阵的相似矩阵

## 一、向量的内积与向量组的施密特(Schimidt)正交化法

定义 4.3 $\alpha, \beta$ 同为 n 维行(或列)向量. 其对应分量乘积 $\alpha_{i}\beta_{i}(i=1,2,3,\cdots,n)$ 之和称为向量 $\alpha$ 与 $\beta$ 的内积. 记为 $[\alpha, \beta]$ ，即

$$
[ \boldsymbol {\alpha}, \boldsymbol {\beta} ] = \alpha_ {1} \beta_ {1} + \alpha_ {2} \beta_ {2} + \dots + \alpha_ {n} \beta_ {n}
$$

内积是向量的一种运算. 当 $\alpha$ 与 $\beta$ 都是列向量时, 用矩阵记号表示有

$$
[ \alpha , \beta ] = \alpha^ {1} \beta
$$

由内积的定义,容易验证内积具有下列运算规律( $\alpha,\beta,\gamma$ 为n维向量, $\lambda$ 为实数):

(1) $[\alpha, \beta] = [\beta, \alpha]$ ; 

(2) $[\lambda \alpha, \beta] = \lambda [\alpha, \beta]$ ; 

(3) $[\alpha + \beta, \gamma] = [\alpha, \gamma] + [\beta, \gamma]$ ; 

(4) $[\pmb{\alpha},\pmb{\alpha}]\geqslant 0$ ，且当 $\pmb {\alpha}\neq 0$ 时有 $[\pmb {\alpha},\pmb {\alpha}] > 0.$ 

当 $[\alpha, \beta] = 0$ 时，称向量 $\pmb{\alpha}$ 与 $\pmb{\beta}$ 正交.

由定义可知，零向量与任意向量正交.

定义4.4 对于向量 $\pmb{\alpha}$ ，称 $\sqrt{[\alpha, \alpha]}$ 为向量 $\pmb{\alpha}$ 的长度或模，记为 $|\pmb{\alpha}|$ ，即

$$
| \alpha | = \sqrt {[ \alpha , \alpha ]}
$$

当 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{n}$ 为 n 维向量 $\alpha$ 的分量时， $|\alpha| = \sqrt{[\alpha, \alpha]} = \sqrt{\alpha_{1}^{2} + \alpha_{2}^{2} + \cdots + \alpha_{n}^{2}}$ . 如 $\alpha = (1, 2)$ ， $|\alpha| = \sqrt{1^{2} + 2^{2}} = \sqrt{5}$ .

模为 1 的向量称为单位向量.

当 $\pmb{\alpha} \neq 0$ 时， $e = \frac{\pmb{\alpha}}{|\pmb{\alpha}|}$ 显然是单位向量.

由定义知， $\pmb{\alpha}$ 是单位向量的充要条件是 $[\pmb{\alpha},\pmb{\alpha}] = 1$ 

定义 4.5 一组两两正交的非零向量称为正交向量组.

例4-4 证明 $n$ 个 $n$ 维单位坐标向量组：

$$
\varepsilon_ {1} = (1, 0, \dots , 0)
$$

$$
\varepsilon_ {2} = (0, 1, \dots , 0)
$$

$$
\varepsilon_ {n} = (0, 0, \dots , 1)
$$

是两两正交的单位向量组.

证明 设 $\varepsilon_{i}, \varepsilon_{j}$ 是向量组中的任意两个向量，显然有

$$
[ \pmb {\varepsilon} _ {i}, \pmb {\varepsilon} _ {j} ] = 0 (i \neq j, i, j = 1, 2, \dots , n)
$$

即 $\varepsilon_{i}$ 和 $\varepsilon_{j}$ 正交，所以 $\varepsilon_{1}, \varepsilon_{2}, \cdots, \varepsilon_{n}$ 是正交向量组；又 $\left|\varepsilon_{i}\right| = \sqrt{\left[\varepsilon_{i}, \varepsilon_{j}\right]} = 1$ ，因此 $\varepsilon_{i}(i = 1, 2, \cdots, n)$ 都是单位向量，故 $\varepsilon_{1}, \varepsilon_{2}, \cdots, \varepsilon_{n}$ 是两两正交的单位向量组.

两两正交的单位向量组又被称为标准正交向量组.

定理 4.4 n 维正交向量组 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{r}$ 必线性无关.

证明 设有 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{r}$ 使

$$
\lambda_ {1} \boldsymbol {\alpha} _ {1} + \lambda_ {2} \boldsymbol {\alpha} _ {2} + \dots + \lambda_ {r} \boldsymbol {\alpha} _ {r} = \mathbf {0}
$$

用 $\alpha_{i}(i=1,2,\cdots,r)$ 与上式两端作内积，得

$$
\left[ \lambda_ {1} \boldsymbol {\alpha} _ {1} + \lambda_ {2} \boldsymbol {\alpha} _ {2} + \dots + \lambda_ {r} \boldsymbol {\alpha} _ {r}, \boldsymbol {\alpha} _ {i} \right] = 0
$$

由正交性，化简得 $\lambda_{i}[\alpha_{i},\alpha_{i}]=0$ ，因为 $\alpha_{i}\neq0$ ，所以 $[\alpha_{i},\alpha_{i}]\neq0$ ，从而 $\lambda_{i}=0$ $(i=1,2,\cdots,r)$ ，于是向量组 $\alpha_{1},\alpha_{2},\cdots,\alpha_{r}$ 线性无关.

例4-5 已知三维向量

$$
\boldsymbol {\alpha} _ {1} = \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right), \boldsymbol {\alpha} _ {2} = \left( \begin{array}{l} 1 \\ - 2 \\ 1 \end{array} \right)
$$

正交，试求一个非零向量 $\pmb{\alpha}_{3}$ ，使 $\pmb{\alpha}_{1},\pmb{\alpha}_{2},\pmb{\alpha}_{3}$ 两两正交.

解 $\pmb{\alpha}_{1}$ 与 $\pmb{\alpha}_{2}$ 已正交，只要求出 $\pmb{\alpha}_{3}$ 使 $\pmb{\alpha}_{1}$ 与 $\pmb{\alpha}_{3},\pmb{\alpha}_{2}$ 与 $\pmb{\alpha}_{3}$ 都正交即可.

令

$$
\boldsymbol {\alpha} _ {3} = \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right)
$$

由

$$
\left\{ \begin{array}{l} {\left[ \boldsymbol {\alpha} _ {1}, \boldsymbol {\alpha} _ {3} \right] = 0} \\ {\left[ \boldsymbol {\alpha} _ {2}, \boldsymbol {\alpha} _ {3} \right] = 0} \end{array} \Rightarrow \left\{ \begin{array}{l} \boldsymbol {\alpha} _ {1} ^ {\mathrm{T}} \boldsymbol {\alpha} _ {3} = 0 \\ \boldsymbol {\alpha} _ {2} ^ {\mathrm{T}} \boldsymbol {\alpha} _ {3} = 0 \end{array} \right. \right.
$$

可得

$$
\left( \begin{array}{l} \boldsymbol {\alpha} _ {1} ^ {\mathrm{r}} \\ \boldsymbol {\alpha} _ {2} ^ {\mathrm{r}} \end{array} \right) \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \mathbf {0}
$$

即

$$
\left( \begin{array}{c c c} 1 & 1 & 1 \\ 1 & - 2 & 1 \end{array} \right) \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \mathbf {0}
$$

令

$$
\boldsymbol {A} = \left( \begin{array}{c c c} 1 & 1 & 1 \\ 1 & - 2 & 1 \end{array} \right)
$$

求 $\pmb{\alpha}_{3}$ ，即求 $AX = 0$ 的解.由

$$
\boldsymbol {A} = \left(\begin{array}{c c c}1&1&1\\1&- 2&1\end{array}\right)\rightarrow \left(\begin{array}{c c c}1&1&1\\0&- 3&0\end{array}\right)\rightarrow \left(\begin{array}{c c c}1&0&1\\0&1&0\end{array}\right)
$$

求得同解方程组为

$$
\left\{ \begin{array}{l} x _ {1} = - x _ {3} \\ x _ {2} = 0 \end{array} \right.
$$

得基础解系

$$
\left| \begin{array}{c} - 1 \\ 0 \\ 1 \end{array} \right\}
$$

取

$$
\boldsymbol {\alpha} _ {3} = \left( \begin{array}{c} - 1 \\ 0 \\ 1 \end{array} \right)
$$

即为所求.

设 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{r}$ 是一组线性无关的 n 维向量. 一般地, 它们不一定构成一个正交向量组. 下面介绍如何从 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{r}$ 的线性组合中构作出正交向量组 $\beta_{1}, \beta_{2}, \cdots, \beta_{r}$ , 即构作的前提是 $\beta_{1}, \beta_{2}, \cdots, \beta_{r}$ 必须与 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{r}$ 等价.

我们用具体例子来说明这一方法.

例4-6 已知线性无关向量组

$$
\boldsymbol {\alpha} _ {1} = \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right), \boldsymbol {\alpha} _ {2} = \left( \begin{array}{l} 0 \\ 1 \\ 2 \end{array} \right), \boldsymbol {\alpha} _ {3} = \left( \begin{array}{l} 2 \\ 0 \\ 3 \end{array} \right)
$$

101 

(1) 取 $\beta_{1} = \alpha_{1}$ .

(2) 在 $\beta_{1}, \alpha_{2}$ 的线性组合中找出一个向量 $\beta_{2}$ ，使 $\beta_{1}$ 与 $\beta_{2}$ 正交.

不妨设

$$
\pmb {\beta} _ {2} = \pmb {\alpha} _ {2} + k \pmb {\beta} _ {1}, \text {由} [ \pmb {\beta} _ {1}, \pmb {\beta} _ {2} ] = [ \pmb {\beta} _ {1}, \pmb {\alpha} _ {2} ] + k [ \pmb {\beta} _ {1}, \pmb {\beta} _ {1} ] = [ \pmb {\beta} _ {1}, \pmb {\alpha} _ {2} ] + k [ \pmb {\beta} _ {1}, \pmb {\beta} _ {1} ] = 0,
$$

求得

$$
k = - \frac {[ \boldsymbol {\beta} _ {1} , \boldsymbol {\alpha} _ {2} ]}{[ \boldsymbol {\beta} _ {1} , \boldsymbol {\beta} _ {1} ]} = - 1
$$

所以

$$
\boldsymbol {\beta} _ {2} = \boldsymbol {\alpha} _ {2} - \frac {[ \boldsymbol {\beta} _ {1} , \boldsymbol {\alpha} _ {2} ]}{[ \boldsymbol {\beta} _ {1} , \boldsymbol {\beta} _ {1} ]} \cdot \boldsymbol {\beta} _ {1} = \left( \begin{array}{c} - 1 \\ 0 \\ 1 \end{array} \right)
$$

(3) 在 $\alpha_{3}, \beta_{1}, \beta_{2}$ 的线性组合中找出一个向量 $\beta_{3}$ 与 $\beta_{1}, \beta_{2}$ 都正交的向量.

设 $\pmb{\beta}_{3} = \pmb{\alpha}_{3} + l_{1}\pmb{\beta}_{1} + l_{2}\pmb{\beta}_{2}$ ，由

$$
[ \pmb {\beta} _ {1}, \pmb {\beta} _ {3} ] = [ \pmb {\beta} _ {1}, \pmb {\alpha} _ {3} ] + l _ {1} [ \pmb {\beta} _ {1}, \pmb {\beta} _ {1} ] = 0 \text {和} [ \pmb {\beta} _ {2}, \pmb {\beta} _ {3} ] = [ \pmb {\beta} _ {2}, \pmb {\alpha} _ {3} ] + l _ {2} [ \pmb {\beta} _ {2}, \pmb {\beta} _ {2} ] = 0
$$

得

$$
l _ {1} = - \frac {\left[ \boldsymbol {\beta} _ {1} , \boldsymbol {\alpha} _ {3} \right]}{\left[ \boldsymbol {\beta} _ {1} , \boldsymbol {\beta} _ {1} \right]} = - \frac {5}{3}, l _ {2} = - \frac {\left[ \boldsymbol {\beta} _ {2} , \boldsymbol {\alpha} _ {3} \right]}{\left[ \boldsymbol {\beta} _ {2} , \boldsymbol {\beta} _ {2} \right]} = - \frac {1}{2}
$$

所以

$$
\boldsymbol {\beta} _ {3} = \boldsymbol {\alpha} _ {3} - \frac {5}{3} \boldsymbol {\beta} _ {1} - \frac {1}{2} \boldsymbol {\beta} _ {2} = \left( \begin{array}{l} 2 \\ 0 \\ 3 \end{array} \right) - \frac {5}{3} \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right) - \frac {1}{2} \left( \begin{array}{c} - 1 \\ 0 \\ 1 \end{array} \right) = \frac {5}{6} \left( \begin{array}{l} 1 \\ - 2 \\ 1 \end{array} \right)
$$

用上述方法所得到的向量组 $\pmb{\beta}_{1},\pmb{\beta}_{2},\pmb{\beta}_{3}$ 是正交向量组.

下面再把 $\pmb{\beta}_{1},\pmb{\beta}_{2},\pmb{\beta}_{3}$ 单位化，即得

$$
\boldsymbol {e} _ {1} = \frac {\boldsymbol {\beta} _ {1}}{| \boldsymbol {\beta} _ {1} |} = \left( \begin{array}{c} \frac {1}{\sqrt {3}} \\ \frac {1}{\sqrt {3}} \\ \frac {1}{\sqrt {3}} \end{array} \right), \boldsymbol {e} _ {2} = \frac {\boldsymbol {\beta} _ {2}}{| \boldsymbol {\beta} _ {2} |} = \left( \begin{array}{c} - \frac {1}{\sqrt {2}} \\ 0 \\ \frac {1}{\sqrt {2}} \end{array} \right), \boldsymbol {e} _ {3} = \frac {\boldsymbol {\beta} _ {3}}{| \boldsymbol {\beta} _ {3} |} = \left( \begin{array}{c} \frac {1}{\sqrt {6}} \\ - \frac {2}{\sqrt {6}} \\ \frac {1}{\sqrt {6}} \end{array} \right)
$$

这样得到的向量组 $e_1, e_2, e_3$ 是标准正交向量组.

一般而言，设 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{r}$ 是线性无关向量组，不相互正交，为得到正交向量组，取

$$
\boldsymbol {\beta} _ {1} = \alpha_ {1}
$$

$$
\boldsymbol {\beta} _ {2} = \alpha_ {2} - \frac {[ \boldsymbol {\beta} _ {1} , \boldsymbol {\alpha} _ {2} ]}{[ \boldsymbol {\beta} _ {1} , \boldsymbol {\beta} _ {1} ]} \boldsymbol {\beta} _ {1}
$$

• • • • • • • • • • • • • 

$$
\boldsymbol {\beta} _ {r} = \alpha_ {r} - \frac {[ \boldsymbol {\beta} _ {1} , \boldsymbol {\alpha} _ {r} ]}{[ \boldsymbol {\beta} _ {1} , \boldsymbol {\beta} _ {1} ]} \boldsymbol {\beta} _ {1} - \frac {[ \boldsymbol {\beta} _ {2} , \boldsymbol {\alpha} _ {r} ]}{[ \boldsymbol {\beta} _ {2} , \boldsymbol {\beta} _ {2} ]} \boldsymbol {\beta} _ {2} - \dots - \frac {[ \boldsymbol {\beta} _ {r - 1} , \boldsymbol {\alpha} _ {r} ]}{[ \boldsymbol {\beta} _ {r - 1} , \boldsymbol {\beta} _ {r - 1} ]} \boldsymbol {\beta} _ {r - 1}
$$

那么 $\beta_{1}, \beta_{2}, \cdots, \beta_{r}$ 为正交向量组.

然后将 $\beta_{1}, \beta_{2}, \cdots, \beta_{r}$ 单位化，取

$$
e _ {1} = \frac {\boldsymbol {\beta} _ {1}}{| \boldsymbol {\beta} _ {1} |}, e _ {2} = \frac {\boldsymbol {\beta} _ {2}}{| \boldsymbol {\beta} _ {2} |}, \dots , e _ {r} = \frac {\boldsymbol {\beta} _ {r}}{| \boldsymbol {\beta} _ {r} |}
$$

则 $e_{1}, e_{2}, \cdots, e_{r}$ 为标准正交向量组.

上面把一组线性无关的向量变成一组两两正交的向量的方法叫施密特正交化法.

## 二、正交矩阵的充分必要条件

定义4.6 如果 $n$ 阶方阵 $\pmb{A}$ 满足 $\pmb{A}^{\mathrm{T}}\pmb{A} = \pmb{E}$ （即 $\pmb{A}^{\mathrm{T}} = \pmb{A}^{-1}$ ），则称 $\pmb{A}$ 为正交矩阵.

由定义知，方阵 $\mathbf{A}$ 为正交矩阵的充分必要条件为 $A^{\top} = A^{-1}$ 

定理4.5 方阵 $\mathbf{A}$ 为正交矩阵的充分必要条件是 $\mathbf{A}$ 的列(或行)向量组是标准正交向量组.

证明 必要性

设

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right) = (\boldsymbol {a} _ {1}, \boldsymbol {a} _ {2}, \dots , \boldsymbol {a} _ {n})
$$

因为 $\mathbf{A}$ 是正交矩阵，所以 $A^{\mathrm{T}}A = E$ ，用 $\mathbf{A}$ 的列向量表示有

$$
\begin{array}{r l} \boldsymbol {A} ^ {\mathrm{T}} \boldsymbol {A} & = \left( \begin{array}{c c c c} a _ {1 1} & a _ {2 1} & \dots & a _ {n 1} \\ a _ {1 2} & a _ {2 2} & \dots & a _ {n 2} \\ \vdots & \vdots & & \vdots \\ a _ {1 n} & a _ {2 n} & \dots & a _ {n n} \end{array} \right) \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right) \\ & = \left( \begin{array}{c c c c} \boldsymbol {a} _ {1} ^ {\mathrm{T}} \boldsymbol {a} _ {1} & \boldsymbol {a} _ {1} ^ {\mathrm{T}} \boldsymbol {a} _ {2} & \dots & \boldsymbol {a} _ {1} ^ {\mathrm{T}} \boldsymbol {a} _ {n} \\ \boldsymbol {a} _ {2} ^ {\mathrm{T}} \boldsymbol {a} _ {1} & \boldsymbol {a} _ {2} ^ {\mathrm{T}} \boldsymbol {a} _ {2} & \dots & \boldsymbol {a} _ {2} ^ {\mathrm{T}} \boldsymbol {a} _ {n} \\ \vdots & \vdots & & \vdots \\ \boldsymbol {a} _ {n} ^ {\mathrm{T}} \boldsymbol {a} _ {1} & \boldsymbol {a} _ {n} ^ {\mathrm{T}} \boldsymbol {a} _ {2} & \dots & \boldsymbol {a} _ {n} ^ {\mathrm{T}} \boldsymbol {a} _ {n} \end{array} \right) = \left( \begin{array}{c c c c} 1 & 0 & \dots & 0 \\ 0 & 1 & \dots & 0 \\ \vdots & \vdots & & \vdots \\ 0 & 0 & \dots & 1 \end{array} \right) \end{array}
$$

得

$$
\boldsymbol {a} _ {i} ^ {\mathrm{T}} \boldsymbol {a} _ {j} = [ \boldsymbol {a} _ {i}, \boldsymbol {a} _ {j} ] = \left\{ \begin{array}{l l} 1, & i = j \\ 0, & i \neq j \end{array} \right. (i, j = 1, 2, \dots , n)
$$

这就说明 A 的列向量组是标准正交向量组. 同理可证行向量组也是标准正交向量组.

充分性 留给读者自证.

例4-7 验证下面矩阵是正交矩阵：

$$
\boldsymbol {P} = \left( \begin{array}{c c c c} \frac {1}{2} & - \frac {1}{2} & \frac {1}{2} & - \frac {1}{2} \\ \frac {1}{2} & - \frac {1}{2} & - \frac {1}{2} & \frac {1}{2} \\ \frac {1}{\sqrt {2}} & \frac {1}{\sqrt {2}} & 0 & 0 \\ 0 & 0 & \frac {1}{\sqrt {2}} & \frac {1}{\sqrt {2}} \end{array} \right)
$$

证明 $\pmb{P}$ 的四个列向量依次为

$$
\boldsymbol {p} _ {1} = \left( \begin{array}{c} \frac {1}{2} \\ \frac {1}{2} \\ \frac {1}{\sqrt {2}} \\ 0 \end{array} \right), \boldsymbol {p} _ {2} = \left( \begin{array}{c} - \frac {1}{2} \\ - \frac {1}{2} \\ \frac {1}{\sqrt {2}} \\ 0 \end{array} \right), \boldsymbol {p} _ {3} = \left( \begin{array}{c} \frac {1}{2} \\ - \frac {1}{2} \\ 0 \\ \frac {1}{\sqrt {2}} \end{array} \right), \boldsymbol {p} _ {4} = \left( \begin{array}{c} - \frac {1}{2} \\ \frac {1}{2} \\ 0 \\ \frac {1}{\sqrt {2}} \end{array} \right)
$$

因为 $|\pmb{p}_1| = |\pmb{p}_2| = |\pmb{p}_3| = |\pmb{p}_4| = 1, [\pmb{p}_i, \pmb{p}_j] = 0 (i \neq j, i, j = 1, 2, 3, 4)$ ，所以 $\pmb{P}$ 是一个正交矩阵。

## 三、实对称矩阵的相似矩阵

## 1. 实对称矩阵的性质

若对称矩阵 A 满足 $A^{T}=A$ ，即 $a_{ij}=a_{ji}(i,j=1,2,\cdots,n)$ ，当 $a_{ij}$ 为实数时，称 A 为实对称矩阵。如

$$
\boldsymbol {A} = \left( \begin{array}{l l l} 3 & 2 & 0 \\ 2 & 3 & 0 \\ 0 & 0 & 2 \end{array} \right)
$$

为实对称矩阵.

实对称矩阵有如下一些性质：

性质4.1 实对称矩阵的特征值为实数.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/eb649687ce5fd80df5fbf1b4208b732978b47945d443e488143ff3a99424aac0.jpg)


$\lambda_{1} \neq \lambda_{2}$ , 则 $p_{1}$ 与 $p_{2}$ 正交, 即 $[p_{1}, p_{2}] = 0$ .

性质4.3 设 $A$ 为 $n$ 阶实对称矩阵, $\lambda$ 是 $A$ 的特征方程的 $r$ 重根, 则矩阵 $A - \lambda E$ 的秩 $R(A - \lambda E) = n - r$ , 从而对应特征值 $\lambda$ 恰有 $r$ 个线性无关的特征向量 (即其特征向量组的秩为 $r$ ).

上述性质，对于非实对称矩阵不一定成立.

## 2. 实对称矩阵化为对角阵

定理4.6 设 $A$ 为 $n$ 阶实对称矩阵，则必存在一个正交矩阵 $P$ ，使

$$
\boldsymbol {P} ^ {- 1} \boldsymbol {A} \boldsymbol {P} = \left( \begin{array}{c c c c} \lambda_ {1} & & & \boldsymbol {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \boldsymbol {0} & & & \lambda_ {n} \end{array} \right) = \boldsymbol {\Lambda}
$$

其中 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{n}$ 为 A 的所有特征值.

证明 设 A 的互不相等的特征值为 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{s}$ ，它们的重数依次为 $r_{1}, r_{2}, \cdots, r_{s} (r_{1} + r_{2} + \cdots + r_{s} = n)$ 。根据性质 4.1 及性质 4.3 知，对应特征值 $\lambda_{i} (i = 1, 2, \cdots, s)$ ，恰有 $r_{i}$ 个线性无关的实特征向量，把它们正交化并单位化，即得 $r_{i}$ 个单位正交的特征向量，由 $r_{1} + r_{2} + \cdots + r_{s} = n$ 知这样的特征向量共可得 n 个。

按性质 4.2 知对应于不同特征值的特征向量正交，故这 n 个单位特征向量两两正交，于是以它们为列向量构成正交矩阵 P，并有 $P^{-1}AP = P^{-1}P\Lambda = \Lambda$ ，其中对角矩阵 $\Lambda$ 的对角元素含 $r_{1}$ 个 $\lambda_{1}, r_{2}$ 个 $\lambda_{2}, \cdots, r_{s}$ 个 $\lambda_{s}$ ，恰是 A 的 n 个特征值。

上面定理的证明过程,不但给出了如何将实对称矩阵 A 经过相似变换变成对角矩阵的方法,也给出了求正交的相似变换矩阵 P 的方法.

例4-8 设

$$
\mathbf {A} = \left( \begin{array}{l l l} 4 & 0 & 0 \\ 0 & 3 & 1 \\ 0 & 1 & 3 \end{array} \right)
$$

求一个正交矩阵 P，使 $P^{-1}AP = \Lambda$ 为对角矩阵.

解

$$
\begin{array}{r l} \mid \boldsymbol {A} - \lambda \boldsymbol {E} \mid & = \left| \begin{array}{c c c} 4 - \lambda & 0 & 0 \\ 0 & 3 - \lambda & 1 \\ 0 & 1 & 3 - \lambda \end{array} \right| \\ & = (4 - \lambda) [ (3 - \lambda) ^ {2} - 1 ] = (4 - \lambda) (2 - \lambda) (4 - \lambda) \end{array}
$$

令 $|\mathbf{A} - \lambda \mathbf{E}| = 0$ ，求得特征值 $\lambda_1 = 2, \lambda_2 = \lambda_3 = 4.$ 

当 $\lambda_{1} = 2$ 时，解方程 $(A - 2E)X = 0.$ 由

$$
\left( \begin{array}{c c c} 2 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 1 & 1 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c} 0 \\ 0 \\ 0 \end{array} \right)
$$

得基础解系

$$
\boldsymbol {p} _ {1} = \left( \begin{array}{c} 0 \\ 1 \\ - 1 \end{array} \right)
$$

单位特征向量取

$$
\boldsymbol {e} _ {1} = \left( \begin{array}{c} 0 \\ \frac {1}{\sqrt {2}} \\ - \frac {1}{\sqrt {2}} \end{array} \right)
$$

当 $\lambda_{2} = \lambda_{3} = 4$ 时，解方程 $(A - 4E)X = 0$ 。由

$$
\boldsymbol {A} - 4 \boldsymbol {E} = \left(\begin{array}{c c c}0&0&0\\0&- 1&1\\0&1&- 1\end{array}\right)\rightarrow \left(\begin{array}{c c c}0&1&- 1\\0&0&0\\0&0&0\end{array}\right)
$$

得基础解系

$$
\boldsymbol {p} _ {2} = \left( \begin{array}{l} 1 \\ 0 \\ 0 \end{array} \right), \boldsymbol {p} _ {3} = \left( \begin{array}{l} 0 \\ 1 \\ 1 \end{array} \right)
$$

基础解系中两个向量恰好正交，单位化即得两个单位正交的特征向量

$$
\boldsymbol {e} _ {2} = \left( \begin{array}{l} 1 \\ 0 \\ 0 \end{array} \right), \boldsymbol {e} _ {3} = \left( \begin{array}{l} 0 \\ \frac {1}{\sqrt {2}} \\ \frac {1}{\sqrt {2}} \end{array} \right)
$$

106 

于是得正交矩阵

$$
\boldsymbol {P} = \left(\boldsymbol {e} _ {1}, \boldsymbol {e} _ {2}, \boldsymbol {e} _ {3}\right) = \left( \begin{array}{c c c} 0 & 1 & 0 \\ \frac {1}{\sqrt {2}} & 0 & \frac {1}{\sqrt {2}} \\ - \frac {1}{\sqrt {2}} & 0 & \frac {1}{\sqrt {2}} \end{array} \right)
$$

可以验知确有

$$
\boldsymbol {P} ^ {- 1} \boldsymbol {A} \boldsymbol {P} = \boldsymbol {P} ^ {\mathrm{T}} \boldsymbol {A} \boldsymbol {P} = \left( \begin{array}{l l l} 2 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 4 \end{array} \right)
$$

此例中对应于 $\lambda = 4$ ，也可求得方程 $(A - 4E)X = 0$ 的基础解系为

$$
\boldsymbol {p} _ {2} = \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right), \boldsymbol {p} _ {3} = \left( \begin{array}{l} - 1 \\ 1 \\ 1 \end{array} \right)
$$

但这两个解向量不正交，需先把 $p_2, p_3$ 正交化，得

$$
\boldsymbol {\beta} _ {2} = \boldsymbol {p} _ {2} = \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right)
$$

$$
\boldsymbol {\beta} _ {3} = \boldsymbol {p} _ {3} - \frac {[ \boldsymbol {\beta} _ {2} , \boldsymbol {p} _ {3} ]}{[ \boldsymbol {\beta} _ {2} , \boldsymbol {\beta} _ {2} ]} \boldsymbol {\beta} _ {2} = \left( \begin{array}{c} - 1 \\ 1 \\ 1 \end{array} \right) - \frac {1}{3} \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right) = \left( \begin{array}{c} - \frac {4}{3} \\ \frac {2}{3} \\ \frac {2}{3} \end{array} \right)
$$

再把 $\pmb{\beta}_{2},\pmb{\beta}_{3}$ 单位化，得

于是得正交矩阵

$$
\boldsymbol {e} _ {2} = \left( \begin{array}{l} \frac {1}{\sqrt {3}} \\ \frac {1}{\sqrt {3}} \\ \frac {1}{\sqrt {3}} \end{array} \right), \boldsymbol {e} _ {3} = \left( \begin{array}{l} \frac {- 2}{\sqrt {6}} \\ \frac {1}{\sqrt {6}} \\ \frac {1}{\sqrt {6}} \end{array} \right)
$$

可以验知仍有

$$
\boldsymbol {P} = \left( \begin{array}{c c c} 0 & \frac {1}{\sqrt {3}} & - \frac {2}{\sqrt {6}} \\ \frac {1}{\sqrt {2}} & \frac {1}{\sqrt {3}} & \frac {1}{\sqrt {6}} \\ - \frac {1}{\sqrt {2}} & \frac {1}{\sqrt {3}} & \frac {1}{\sqrt {6}} \end{array} \right)
$$

$$
\boldsymbol {P} ^ {- 1} \boldsymbol {A} \boldsymbol {P} = \boldsymbol {P} ^ {\mathrm{T}} \boldsymbol {A} \boldsymbol {P} = \boldsymbol {\Lambda} = \left( \begin{array}{l l l} 2 & 0 & 0 \\ 0 & 4 & 0 \\ 0 & 0 & 4 \end{array} \right)
$$

例4-9 设矩阵

$$
\mathbf {A} = \left( \begin{array}{r r r} 3 & 2 & - 2 \\ - k & - 1 & k \\ 4 & 2 & - 3 \end{array} \right)
$$

问当 $k$ 为何值时，存在可逆矩阵 $\pmb{P}$ 使得 $P^{-1}AP$ 为对角矩阵？并求出 $\pmb{P}$ 和相应的对角阵.

解 由

$$
| \mathbf {A} - \lambda \mathbf {E} | = \left| \begin{array}{c c c} 3 - \lambda & 2 & - 2 \\ - k & - 1 - \lambda & k \\ 4 & 2 & - 3 - \lambda \end{array} \right| \xlongequal {c _ {1} + c _ {3}} \left| \begin{array}{c c c} 1 - \lambda & 2 & - 2 \\ 0 & - 1 - \lambda & k \\ 1 - \lambda & 2 & - 3 - \lambda \end{array} \right|
$$

$$
\frac {r _ {3} - r _ {1}}{} \left| \begin{array}{c c c} 1 - \lambda & 2 & - 2 \\ 0 & - 1 - \lambda & k \\ 0 & 0 & - 1 - \lambda \end{array} \right| = (1 - \lambda) (1 + \lambda) ^ {2}
$$

求得 A 的特征值为： $\lambda_{1}=\lambda_{2}=-1,\lambda_{3}=1.$ 

对于 $\lambda_{1} = \lambda_{2} = -1$ ，解方程 $(A + E)X = 0.$ 由

$$
\mathbf {A} + \mathbf {E} = \left( \begin{array}{c c c} {{4}} & {{2}} & {{- 2}} \\ {{- k}} & {{0}} & {{k}} \\ {{4}} & {{2}} & {{- 2}} \end{array} \right) \xrightarrow {\text {初等行变换}} \left( \begin{array}{c c c} {{2}} & {{1}} & {{- 1}} \\ {{- k}} & {{0}} & {{k}} \\ {{0}} & {{0}} & {{0}} \end{array} \right)
$$

当 $k = 0$ 时，得

$$
\boldsymbol {A} + \boldsymbol {E} \rightarrow \left(\begin{array}{c c c}2&1&- 1\\0&0&0\\0&0&0\end{array}\right)
$$

对应基础解系可取为 $\boldsymbol{p}_{1}=(-1,2,0)^{\mathrm{T}},\boldsymbol{p}_{2}=(1,0,2)^{\mathrm{T}}$ 

若 $k \neq 0$ ，得

$$
\boldsymbol {A} + \boldsymbol {E} \rightarrow \left(\begin{array}{r r r}2&1&- 1\\- 1&0&1\\0&0&0\end{array}\right)
$$

对应的基础解系只有一个特征向量,得不到所求的 P.

对于 $\lambda_3 = 1$ ，解方程 $(A - E)X = 0.$ 由

$$
\mathbf {A} - \mathbf {E} = \left( \begin{array}{c c c} {2} & {2} & {- 2} \\ {- k} & {- 2} & {k} \\ {4} & {2} & {- 4} \end{array} \right) \xrightarrow [ \text {并将} k = 0 \text {代人} ]{\text {初等行变换}} \left( \begin{array}{c c c} {1} & {0} & {- 1} \\ {0} & {1} & {0} \\ {0} & {0} & {0} \end{array} \right)
$$

对应的基础解系为

$$
\boldsymbol {p} _ {3} = (1, 0, 1) ^ {\mathrm{T}}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/a9142e7fc6b215c6b414cf788a2421e788bec8336e672e97913c5011eb620033.jpg)


因此求得 $k = 0$ 时，取

$$
\boldsymbol {P} = \left. \begin{array}{c c c} - 1 & 1 & 1 \\ 2 & 0 & 0 \\ 0 & 2 & 1 \end{array} \right\}
$$

则

$$
\boldsymbol {P} ^ {- 1} \boldsymbol {A} \boldsymbol {P} = \left( \begin{array}{c c c} - 1 & 0 & 0 \\ 0 & - 1 & 0 \\ 0 & 0 & 1 \end{array} \right)
$$

## § 4.4* 二次型及其标准型

在平面解析几何中,为了研究二次曲线

$$
a x ^ {2} + b x y + c y ^ {2} = 1
$$

的几何性质,选择适当的坐标变换,将它化为仅含有平方项的标准形式

$$
m x ^ {\prime 2} + n y ^ {\prime 2} = 1
$$

$ax^2 + bxy + cy^2$ 是一个关于两个变量的二次齐次多项式，称它为两个变量的二次型。从代数学的观点看，化标准型的过程就是选择适当的线性变换。将它化简为一个仅含平方项的二次齐次多项式。这样一个问题，在许多理论问题，如数学、力学、现代控制理论及其他实际问题中经常遇到。下面我们把这类问题一般化，讨论 $n$ 个变量的二次齐次多项式的化简问题。

## 一、二次型的概念

定义 4.7 含有 n 个变量 $x_{1}, x_{2}, \cdots, x_{n}$ 的二次齐次函数

$$
\begin{array}{r l} f (x _ {1}, x _ {2}, \dots , x _ {n}) & = a _ {1 1} x _ {1} ^ {2} + 2 a _ {1 2} x _ {1} x _ {2} + 2 a _ {1 3} x _ {1} x _ {3} + \dots + 2 a _ {1 n} x _ {1} x _ {n} \\ & \quad + a _ {2 2} x _ {2} ^ {2} + 2 a _ {2 3} x _ {2} x _ {3} + \dots + 2 a _ {2 n} x _ {2} x _ {n} \\ & \quad + \dots \dots + a _ {n n} x _ {n} ^ {2} \end{array}\tag{4 - 5}
$$

称为二次型. 在不混淆的情况下, 有时简记 $f(x_{1}, x_{2}, \cdots, x_{n})$ 为 $f$ .

若 $a_{ij}(i,j=1,2,\cdots,n,i\leqslant j)$ 都是实数，则称(4-5)式为实二次型，本节讨论实二次型.

取 $a_{ij} = a_{ji}$ ，于是 $2a_{ij}x_{i}x_{j} = a_{ij}x_{i}x_{j} + a_{ji}x_{j}x_{i}$ ，则(4-5)式可写成

$$
\begin{array}{r l} f = & a _ {1 1} x _ {1} ^ {2} + a _ {1 2} x _ {1} x _ {2} + \dots + a _ {1 n} x _ {1} x _ {n} \\ & + a _ {2 1} x _ {2} x _ {1} + a _ {2 2} x _ {2} ^ {2} + \dots + a _ {2 n} x _ {2} x _ {n} \end{array}\tag{4 - 6}
$$

$$
\begin{array}{r l} & + \dots \dots \\ & + a _ {n 1} x _ {n} x _ {1} + a _ {n 2} x _ {n} x _ {2} + \dots + a _ {n n} x _ {n} ^ {2} \end{array}
$$

利用矩阵，(4-6)式可表示为

$$
\begin{array}{r l} & f = x _ {1} (a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \dots + a _ {1 n} x _ {n}) \\ & \qquad + x _ {2} (a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \dots + a _ {2 n} x _ {n}) \\ & \qquad + \dots \dots \\ & \qquad \qquad + x _ {n} (a _ {n 1} x _ {1} + a _ {n 2} x _ {2} + \dots + a _ {n n} x _ {n}) \\ & = (x _ {1}, x _ {2}, \dots , x _ {n}) \left( \begin{array}{c c c c} a _ {1 1} x _ {1} + a _ {1 2} x _ {2} + \dots + a _ {1 n} x _ {n} \\ a _ {2 1} x _ {1} + a _ {2 2} x _ {2} + \dots + a _ {2 n} x _ {n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} x _ {1} + a _ {n 2} x _ {2} + \dots + a _ {n n} x _ {n} \end{array} \right) \\ & = (x _ {1}, x _ {2}, \dots , x _ {n}) \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {n} \end{array} \right) \end{array}
$$

记

$$
\boldsymbol {A} = \left( \begin{array}{c c c c} a _ {1 1} & a _ {1 2} & \dots & a _ {1 n} \\ a _ {2 1} & a _ {2 2} & \dots & a _ {2 n} \\ \vdots & \vdots & & \vdots \\ a _ {n 1} & a _ {n 2} & \dots & a _ {n n} \end{array} \right), \boldsymbol {X} = \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ \vdots \\ x _ {n} \end{array} \right)
$$

则二次型可记作 $f = X^{\mathrm{T}}AX$ ，其中 $\mathbf{A}$ 为对称矩阵.

任给一个二次型, 就唯一地确定一个对称矩阵; 反之, 任给一个对称矩阵, 也可唯一地确定一个二次型. 这样, 二次型与对称矩阵之间存在一一对应的关系. 因此, 我们把对称矩阵 $\mathbf{A}$ 叫作二次型 $f$ 的矩阵, 也把 $f$ 叫做对称矩阵 $\mathbf{A}$ 的二次型. 对称矩阵 $\mathbf{A}$ 的秩就叫作二次型 $f$ 的秩.

例如：二次型 $f = x^{2} - 3z^{2} - 4xy + yz$ 用矩阵记号写出来就是

$$
f = (x, y, z) \left( \begin{array}{c c c} 1 & - 2 & 0 \\ - 2 & 0 & \frac {1}{2} \\ 0 & \frac {1}{2} & - 3 \end{array} \right) \left( \begin{array}{l} x \\ y \\ z \end{array} \right)
$$

又如： $f(x_{1},x_{2},x_{3}) = x_{1}x_{2} + x_{2}x_{3}$ 可表示为

$$
f = (x _ {1}, x _ {2}, x _ {3}) \left( \begin{array}{c c c} 0 & \frac {1}{2} & 0 \\ \frac {1}{2} & 0 & \frac {1}{2} \\ 0 & \frac {1}{2} & 0 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right).
$$

反之，若二次型 $f(x_{1},x_{2},x_{3})$ 的矩阵为

$$
\left( \begin{array}{c c c} 1 & - 1 & 1 \\ - 1 & 0 & 0 \\ 1 & 0 & 2 \end{array} \right)
$$

则二次型为

$$
f = (x _ {1}, x _ {2}, x _ {3}) \left( \begin{array}{c c c} 1 & - 1 & 1 \\ - 1 & 0 & 0 \\ 1 & 0 & 2 \end{array} \right) \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = x _ {1} ^ {2} - 2 x _ {1} x _ {2} + 2 x _ {1} x _ {3} + 2 x _ {3} ^ {2}
$$

对于二次型,我们讨论的主要问题是寻求如下可逆的线性变换

$$
\left\{ \begin{array}{l} x _ {1} = c _ {1 1} y _ {1} + c _ {1 2} y _ {2} + \dots + c _ {1 n} y _ {n} \\ x _ {2} = c _ {2 1} y _ {1} + c _ {2 2} y _ {2} + \dots + c _ {2 n} y _ {n} \\ \dots \dots \\ x _ {n} = c _ {n 1} y _ {1} + c _ {n 2} y _ {2} + \dots + c _ {n n} y _ {n} \end{array} \right.\tag{4 - 7}
$$

使二次型只含平方项，也就是用(4-7)式代入(4-5)式得

$$
f = \lambda_ {1} y _ {1} ^ {2} + \lambda_ {2} y _ {2} ^ {2} + \dots + \lambda_ {n} y _ {n} ^ {2}
$$

这种只含平方项的二次型，称为二次型的标准型（或法式）.

若把可逆变换(4-7)式写成矩阵形式为 $X = CY$ ，其中

$$
\boldsymbol {C} = \left( \begin{array}{c c c c} c _ {1 1} & c _ {1 2} & \dots & c _ {1 n} \\ c _ {2 1} & c _ {2 2} & \dots & c _ {2 n} \\ \vdots & \vdots & & \vdots \\ c _ {n 1} & c _ {n 2} & \dots & c _ {n n} \end{array} \right), | \boldsymbol {C} | \neq 0
$$

称 C 为变换式 $(4-7)$ 的矩阵. 于是二次型通过线性变换式 $(4-7)$ 化为标准型. 用矩阵表示即为

$$
f = \boldsymbol {X} ^ {\mathrm{T}} \boldsymbol {A} \boldsymbol {X} = (\boldsymbol {C Y}) ^ {\mathrm{T}} \boldsymbol {A} (\boldsymbol {C Y}) = \boldsymbol {Y} ^ {\mathrm{T}} \boldsymbol {C} ^ {\mathrm{T}} \boldsymbol {A} \boldsymbol {C Y} = \boldsymbol {Y} ^ {\mathrm{T}} (\boldsymbol {C} ^ {\mathrm{T}} \boldsymbol {A} \boldsymbol {C}) \boldsymbol {Y}
$$

$$
= \left(y _ {1}, y _ {2}, \dots , y _ {n}\right) \left( \begin{array}{c c c c} \lambda_ {1} & & & \mathbf {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \mathbf {0} & & & \lambda_ {n} \end{array} \right) \left( \begin{array}{c} y _ {1} \\ y _ {2} \\ \vdots \\ y _ {n} \end{array} \right)
$$

根据实对称矩阵与二次型之间的一一对应关系,我们也可以将二次型所要讨论的主要问题用矩阵的语言来表达,就是对于 n 阶实对称矩阵 A,找一个可逆矩阵 C,使

$$
\boldsymbol {C} ^ {T} \boldsymbol {A} \boldsymbol {C} = \left( \begin{array}{c c c c} \lambda_ {1} & & & \boldsymbol {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \boldsymbol {0} & & & \lambda_ {n} \end{array} \right)
$$

## 二、用配方法化实二次型为标准型

把实二次型化为标准型有多种方法. 这里先介绍用拉格朗日配方法化二次型为标准型. 下面举例来说明这种方法.

例4-10 化二次型

$$
f = x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2} - 2 x _ {1} x _ {2} + 6 x _ {1} x _ {3} + 1 0 x _ {2} x _ {3}
$$

成标准型，并求所用的可逆线性变换矩阵.

解 由于 $f$ 中含变量 $x_{1}$ 的平方项，故把含 $x_{1}$ 的项归并起来，配方可得

$$
\begin{array}{r l} f & = (x _ {1} ^ {2} - 2 x _ {1} x _ {2} + 6 x _ {1} x _ {3}) + x _ {2} ^ {2} + x _ {3} ^ {2} + 1 0 x _ {2} x _ {3} \\ & = (x _ {1} - x _ {2} + 3 x _ {3}) ^ {2} - x _ {2} ^ {2} - 9 x _ {3} ^ {2} + 6 x _ {2} x _ {3} + x _ {2} ^ {2} + x _ {3} ^ {2} + 1 0 x _ {2} x _ {3} \\ & = (x _ {1} - x _ {2} + 3 x _ {3}) ^ {2} - 8 x _ {3} ^ {2} + 1 6 x _ {2} x _ {3} \end{array}
$$

上式右端除第一项外已不再含 $x_{1}$ 继续配方，可得

$$
f = (x _ {1} - x _ {2} + 3 x _ {3}) ^ {2} + 8 x _ {2} ^ {2} - 8 (x _ {2} - x _ {3}) ^ {2}
$$

令

$$
\left\{ \begin{array}{l} y _ {1} = x _ {1} - x _ {2} + 3 x _ {3} \\ y _ {2} = x _ {2} \\ y _ {3} = x _ {2} - x _ {3} \end{array} \right.
$$

即

$$
\left\{ \begin{array}{l} x _ {1} = y _ {1} - 2 y _ {2} + 3 y _ {3} \\ x _ {2} = y _ {2} \\ x _ {3} = y _ {2} - y _ {3} \end{array} \right.
$$

就把 $f$ 化为标准型

$$
f = y _ {1} ^ {2} + 8 y _ {2} ^ {2} - 8 y _ {3} ^ {2}
$$

所用变换矩阵为

$$
\boldsymbol {C} = \left( \begin{array}{c c c} 1 & - 2 & 3 \\ 0 & 1 & 0 \\ 0 & 1 & - 1 \end{array} \right) \quad (\mid \boldsymbol {C} \mid = - 1 \neq 0)
$$

例4-11 化二次型

$$
f = 2 x _ {1} x _ {2} + 2 x _ {1} x _ {3}
$$

成标准型，并求所用的变换矩阵.

解 虽然 $f$ 中不含平方项，但含有 $x_{1}x_{2}$ 乘积项，可以令

$$
\left\{ \begin{array}{l} x _ {1} = y _ {1} + y _ {2} \\ x _ {2} = y _ {1} - y _ {2} \\ x _ {3} = y _ {3} \end{array} \right.
$$

代入可得

$$
f = 2 y _ {1} ^ {2} - 2 y _ {2} ^ {2} + 2 y _ {1} y _ {3} + 2 y _ {2} y _ {3}
$$

经两次配方得

$$
f = 2 \left(y _ {1} + \frac {1}{2} y _ {3}\right) ^ {2} - 2 \left(y _ {2} - \frac {1}{2} y _ {3}\right) ^ {2}
$$

令

$$
\left\{ \begin{array}{l} z _ {1} = y _ {1} + \frac {1}{2} y _ {3} \\ z _ {2} = y _ {2} - \frac {1}{2} y _ {3} \\ z _ {3} = y _ {3} \end{array} \right.
$$

即

$$
\left\{ \begin{array}{l} y _ {1} = z _ {1} - \frac {1}{2} z _ {3} \\ y _ {2} = z _ {2} + \frac {1}{2} z _ {3} \\ y _ {3} = z _ {3} \end{array} \right.
$$

从而可得 $f = 2z_{1}^{2} - 2z_{2}^{2}$ ，所用变换矩阵为

$$
\boldsymbol {C} = \left( \begin{array}{c c c} 1 & 1 & 0 \\ 1 & - 1 & 0 \\ 0 & 0 & 1 \end{array} \right) \left( \begin{array}{c c c} 1 & 0 & - \frac {1}{2} \\ 0 & 1 & \frac {1}{2} \\ 0 & 0 & 1 \end{array} \right) = \left( \begin{array}{c c c} 1 & 1 & 0 \\ 1 & - 1 & - 1 \\ 0 & 0 & 1 \end{array} \right) (\mid \boldsymbol {C} \mid = - 2 \neq 0)
$$

一般地，任何二次型都可用上面两例的方法找到可逆变换，把二次型化成标准型.

## 三、用正交变换将实二次型化为标准型

由于实二次型 f 的矩阵 A 是实对称矩阵，根据定理 4.6 存在正交矩阵 P，使

$$
\boldsymbol {P} ^ {- 1} \boldsymbol {A} \boldsymbol {P} = \left( \begin{array}{c c c c} \lambda_ {1} & & & \boldsymbol {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \boldsymbol {0} & & & \lambda_ {n} \end{array} \right)
$$

其中， $\lambda_{1},\lambda_{2},\cdots,\lambda_{n}$ 是 A 的所有特征值.

由于 $\pmb{P}$ 是正交矩阵，所以 $P^{\mathrm{T}} = P^{-1}$ ，上式可改写成

$$
\boldsymbol {P} ^ {\mathrm{T}} \boldsymbol {A} \boldsymbol {P} = \left( \begin{array}{c c c c} \lambda_ {1} & & & \boldsymbol {0} \\ & \lambda_ {2} & & \\ & & \ddots & \\ \boldsymbol {0} & & & \lambda_ {n} \end{array} \right)
$$

从而对二次型 $f = X^{\mathrm{T}}AX$ ，我们找到线性变换 $\pmb {X} = \pmb{P}\pmb{Y}$ ，使

$$
f = \lambda_ {1} y _ {1} ^ {2} + \lambda_ {2} y _ {2} ^ {2} + \dots + \lambda_ {n} y _ {n} ^ {2}
$$

因为 $\pmb{P}$ 为正交矩阵，所以称 $X = PY$ 为正交变换，于是有下面定理：

定理4.7 任意实二次型 $f = \sum_{i,j=1}^{n} a_{ij} x_i x_j (a_{ij} = a_{ji})$ ，总有正交变换 $X = PY$ ，使 $f$ 化为标准型

$$
f = \lambda_ {1} y _ {1} ^ {2} + \lambda_ {2} y _ {2} ^ {2} + \dots + \lambda_ {n} y _ {n} ^ {2}
$$

其中 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{n}$ 是 f 的矩阵 $A = (a_{ij})$ 的特征值.

例4-12 求一个正交变换 $X = PY$ ，把二次型

$$
f = x _ {1} ^ {2} + 4 x _ {2} ^ {2} + 4 x _ {3} ^ {2} - 4 x _ {1} x _ {2} + 4 x _ {1} x _ {3} - 8 x _ {2} x _ {3}
$$

化为标准型.

解 二次型的矩阵为

$$
\mathbf {A} = \left( \begin{array}{r r r} 1 & - 2 & 2 \\ - 2 & 4 & - 4 \\ 2 & - 4 & 4 \end{array} \right)
$$

它的特征多项式为

$$
\begin{array}{r l} \mid \boldsymbol {A} - \lambda \boldsymbol {E} \mid & = \left| \begin{array}{c c c} 1 - \lambda & - 2 & 2 \\ - 2 & 4 - \lambda & - 4 \\ 2 & - 4 & 4 - \lambda \end{array} \right| \xlongequal {r _ {3} + r _ {2}} \left| \begin{array}{c c c} 1 - \lambda & - 2 & 2 \\ - 2 & 4 - \lambda & - 4 \\ 0 & - \lambda & - \lambda \end{array} \right| \\ & = - \lambda \left| \begin{array}{c c c} 1 - \lambda & - 2 & 2 \\ - 2 & 4 - \lambda & - 4 \\ 0 & 1 & 1 \end{array} \right| \xlongequal {c _ {2} - c _ {3}} - \lambda \left| \begin{array}{c c c} 1 - \lambda & - 4 & 2 \\ - 2 & 8 - \lambda & - 4 \\ 0 & 0 & 1 \end{array} \right| \\ & = - \lambda \left| \begin{array}{c c} 1 - \lambda & - 4 \\ - 2 & 8 - \lambda \end{array} \right| = - \lambda^ {2} (\lambda - 9) \end{array}
$$

根据

$$
\vert \mathbf {A} - \lambda \mathbf {E} \vert = 0
$$

求得 A 的特征值为 $\lambda_{1}=\lambda_{2}=0,\lambda_{3}=9.$ 

当 $\lambda_{1}=\lambda_{3}=0$ 时，解方程 AX=0。从

$$
\mathbf {A} = \left( \begin{array}{c c c} 1 & - 2 & 2 \\ - 2 & 4 & - 4 \\ 2 & - 4 & 4 \end{array} \right) \xrightarrow [ r _ {2} + 2 r _ {1} ]{r _ {3} + r _ {2}} \left( \begin{array}{c c c} 1 & - 2 & 2 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{array} \right)
$$

得基础解系

$$
\boldsymbol {p} _ {1} = \left( \begin{array}{c} - 2 \\ 0 \\ 1 \end{array} \right), \boldsymbol {p} _ {2} = \left( \begin{array}{l} 2 \\ 1 \\ 0 \end{array} \right)
$$

正交化得

$$
\boldsymbol {\eta} _ {1} = \left( \begin{array}{c} - 2 \\ 0 \\ 1 \end{array} \right), \boldsymbol {\eta} _ {2} = \left( \begin{array}{l} 2 \\ 1 \\ 0 \end{array} \right) - \frac {- 4}{5} \left( \begin{array}{c} - 2 \\ 0 \\ 1 \end{array} \right) = \frac {1}{5} \left( \begin{array}{l} 2 \\ 5 \\ 4 \end{array} \right)
$$

单位化即得

$$
\boldsymbol {e} _ {1} = \frac {1}{\sqrt {5}} \left( \begin{array}{c} - 2 \\ 0 \\ 1 \end{array} \right), \boldsymbol {e} _ {2} = \frac {1}{3 \sqrt {5}} \left( \begin{array}{l} 2 \\ 5 \\ 4 \end{array} \right)
$$

当 $\lambda_{3} = 9$ 时，解方程 $(A - 9E)X = 0.$ 从

$$
\boldsymbol {A} - 9 \boldsymbol {E} = \left( \begin{array}{c c c} - 8 & - 2 & 2 \\ - 2 & - 5 & - 4 \\ 2 & - 4 & - 5 \end{array} \right) \xrightarrow [ r _ {3} \div (- 9) ]{r _ {3} + r _ {2}} \left( \begin{array}{c c c} - 8 & - 2 & 2 \\ - 2 & 0 & 1 \\ 0 & 1 & 1 \end{array} \right) \xrightarrow [ r _ {1} - 4 r _ {2} ]{r _ {1} + 2 r _ {3}} \left( \begin{array}{c c c} 0 & 0 & 0 \\ 2 & 0 & - 1 \\ 0 & 1 & 1 \end{array} \right)
$$

得基础解系

$$
\boldsymbol {p} _ {3} = \left( \begin{array}{c} 1 \\ - 2 \\ 2 \end{array} \right)
$$

单位化即得

$$
\boldsymbol {e} _ {3} = \frac {1}{3} \left( \begin{array}{c} 1 \\ - 2 \\ 2 \end{array} \right)
$$

于是正交变换为

$$
\left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c c c} \frac {- 2}{\sqrt {5}} & \frac {2}{3 \sqrt {5}} & \frac {1}{3} \\ 0 & \frac {5}{3 \sqrt {5}} & - \frac {2}{3} \\ \frac {1}{\sqrt {5}} & \frac {4}{3 \sqrt {5}} & \frac {2}{3} \end{array} \right) \left( \begin{array}{c} y _ {1} \\ y _ {2} \\ y _ {3} \\ y _ {4} \end{array} \right) = P Y
$$

且有

$$
f = \boldsymbol {X} ^ {\mathrm{T}} \boldsymbol {A} \boldsymbol {X} = \boldsymbol {Y} ^ {\mathrm{T}} \boldsymbol {P} ^ {\mathrm{T}} \boldsymbol {A} \boldsymbol {P} \boldsymbol {Y} = \boldsymbol {Y} ^ {\mathrm{T}} \left( \begin{array}{l l l} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 9 \end{array} \right) \boldsymbol {Y} = 9 y _ {3} ^ {2}
$$

## 四、正定二次型

用正交变换化二次型成标准型，具有保持几何形状不变的优点。如果不限于用正交变换，如用配方法，那么，标准型就不是唯一的。当然标准型中所含项数是确定的（即是二次型的秩）。不仅如此，在限定变换为实变换时，标准型中正系数的个数是不变的（从而负系数的个数也不变），这是由定理4.8所确定的。

定理4.8 对于秩为 $r$ 的实二次型 $f = X^{\top}AX$ ，它的任意两个实可逆变换

$$
X = C Y \text {及} X = P Z
$$

使 $f=k_{1}y_{1}^{2}+k_{2}y_{2}^{2}+\cdots+k_{r}y_{r}^{2}(k_{i}\neq0)$ 及 $f=\lambda_{1}z_{1}^{2}+\lambda_{2}z_{2}^{2}+\cdots+\lambda_{r}z_{r}^{2}(\lambda_{i}\neq0)$ ，则 $k_{1}, k_{2}, \cdots, k_{r}$ 中正数的个数与 $\lambda_{1}, \lambda_{2}, \cdots, \lambda_{r}$ 中正数的个数相等。这个定理称为惯性定理。

比较常用的二次型是标准型的系数全为正或全为负的情形，即正定二次型与负定二次型. 定义4.8先给出它们的定义，定理4.9与定理4.10给出如何判断正定与负定的方法.

定义4.8 设有实二次型 $f = X^{\mathrm{T}}AX$ ，如果对任何 $X \neq 0$ ，都有 $f > 0$ （显然 $X = 0$ 时， $f = 0$ ），则称 $f$ 为正定二次型，并称对称矩阵 $A$ 是正定的；如果对任何 $X \neq 0$ ，都有 $f < 0$ ，则称 $f$ 为负定二次型，并称对称矩阵 $A$ 是负定的。

定理4.9 实二次型 $f = X^{\mathrm{T}}AX$ 为正定的充分必要条件是：它的标准型的 $n$ 个系数全为正.

定理4.10 对称矩阵 $A$ 为正定的充分必要条件是： $A$ 的各阶主子式都为正，即

$$
a _ {1 1} > 0, \left| \begin{array}{l l} a _ {1 1} & a _ {1 2} \\ a _ {2 1} & a _ {2 2} \end{array} \right| > 0, \dots , \left| \begin{array}{c c c} a _ {1 1} & \dots & a _ {1 n} \\ \vdots & & \vdots \\ a _ {n 1} & \dots & a _ {n n} \end{array} \right| > 0
$$

对称矩阵 A 负定的充分必要条件是: 奇数阶主子式为负, 而偶数阶主子式为正, 即

$$
(- 1) ^ {r} \left| \begin{array}{c c c} a _ {1 1} & \dots & a _ {1 r} \\ \vdots & & \vdots \\ a _ {r 1} & \dots & a _ {r r} \end{array} \right| > 0 (r = 1, 2, \dots , n)
$$

这个定理称为霍尔维茨定理.

例4-13 试判别 $f = 2x_{1}^{2} + 2x_{1}x_{2} + x_{2}^{2}$ 是否正定.

解 $f$ 的矩阵 $\mathbf{A} = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ 的特征方程是

$$
\mid \mathbf {A} - \lambda \mathbf {E} \mid = \left| \begin{array}{c c} 2 - \lambda & 1 \\ 1 & 1 - \lambda \end{array} \right| = \lambda^ {2} - 3 \lambda + 1 = 0
$$

于是 $\mathbf{A}$ 的特征值为 $\lambda_1 = \frac{3 + \sqrt{5}}{2} > 0, \lambda_2 = \frac{3 - \sqrt{5}}{2} > 0$ ，从而可知 $f$ 是正定的。

例4-14 判别二次型 $f = -5x_{1}^{2} - x_{2}^{2} - 5x_{3}^{2} + 2x_{1}x_{2} - 2x_{13} - 2x_{2}x_{3}$ 的正定性.

解 $f$ 的矩阵为

$$
\mathbf {A} = \left( \begin{array}{c c c} - 5 & 1 & - 1 \\ 1 & - 1 & - 1 \\ - 1 & - 1 & - 5 \end{array} \right)
$$

其各阶主子式分别为

$$
a _ {1 1} = - 5 <   0, \left| \begin{array}{c c} a _ {1 1} & a _ {1 2} \\ a _ {2 1} & a _ {2 2} \end{array} \right| = \left| \begin{array}{c c} - 5 & 1 \\ 1 & - 1 \end{array} \right| = 4 > 0
$$

$$
\left| \begin{array}{c c c} - 5 & 1 & - 1 \\ 1 & - 1 & - 1 \\ - 1 & - 1 & - 5 \end{array} \right| = - 1 2 <   0
$$

根据霍尔维茨定理知 f 为负定.

## 小结

本章首先介绍了方阵的特征值及特征向量，要求掌握求特征值及特征向量的方法。再根据相似矩阵的概念，将方阵 $\pmb{A}$ 经过正交变换化为对角阵。最后介绍了实对称矩阵的相似矩阵，为二次型化标准型作基础。二次型化标准型不但可以用正交变换而且还可以利用配方法化为标准型。实二次型可分为正定、负定，以及既非正定也非负定。

## 习题四

1. 求下列矩阵的特征值和特征向量：

(1) 

$$
\left( \begin{array}{c c} 1 & 2 \\ 2 & 1 \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c c} 1 & 2 & 3 \\ 2 & 1 & 3 \\ 3 & 3 & 6 \end{array} \right)
$$

(3) 

$$
\left( \begin{array}{r r r} 2 & - 1 & 2 \\ 5 & - 3 & 3 \\ - 1 & 0 & - 2 \end{array} \right)
$$

(4) 

$$
\left( \begin{array}{c c c c} 3 & 4 & 0 & 0 \\ 5 & 2 & 0 & 0 \\ 0 & 0 & 5 & 2 \\ 0 & 0 & 1 & 4 \end{array} \right)
$$

(5) 

$$
\left( \begin{array}{c c c} 4 & 6 & 0 \\ - 3 & - 5 & 0 \\ - 3 & - 6 & 1 \end{array} \right)
$$

(6) 

$$
\left( \begin{array}{c c c c} 1 & 1 & 1 & 1 \\ 1 & 1 & - 1 & - 1 \\ 1 & - 1 & 1 & - 1 \\ 1 & - 1 & - 1 & 1 \end{array} \right)
$$

2. 求 $n$ 阶矩阵

$$
\mathbf {A} = \left( \begin{array}{c c c c c c} 0 & 1 & 0 & 0 & \dots & 0 \\ 0 & 0 & 1 & 0 & \dots & 0 \\ \vdots & \vdots & \vdots & \vdots & & \vdots \\ 0 & 0 & 0 & 0 & \dots & 1 \\ 0 & 0 & 0 & 0 & \dots & 0 \end{array} \right)
$$

的特征值与特征向量.

3. 设矩阵

118 

$$
\boldsymbol {A} = \left( \begin{array}{c c c} 1 & - 2 & - 4 \\ - 2 & x & - 2 \\ - 4 & - 2 & 1 \end{array} \right)
$$

$$
\boldsymbol {\Lambda} = \left( \begin{array}{c c c} 5 & 0 & 0 \\ 0 & y & 0 \\ 0 & 0 & - 4 \end{array} \right)
$$

相似，求 $x, y$ .

4. 已知 $A = \begin{pmatrix} 1 & 2 \\ 4 & 3 \end{pmatrix}$ ，求 $A^{100}$ .

5. 设

$$
\mathbf {A} = \left( \begin{array}{r r r} - 1 & 2 & 2 \\ 2 & - 1 & - 2 \\ 2 & - 2 & - 1 \end{array} \right)
$$

求 A 的特征值及 $E + A^{-1}$ 的特征值.

6. 下列矩阵是否相似于对角阵，如相似，求出这个对角阵和变换矩阵 P:

(1) 

$$
\left( \begin{array}{c c} 1 & - 1 \\ 2 & 4 \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c c} - 1 & 1 & 0 \\ - 4 & 3 & 0 \\ 1 & 0 & 2 \end{array} \right)
$$

(3) 

$$
\left( \begin{array}{c c c} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{array} \right)
$$

(4) 

$$
\left( \begin{array}{r r r} 3 & 2 & - 1 \\ - 2 & - 2 & 2 \\ 3 & 6 & - 1 \end{array} \right)
$$

7. 分别求满足以下条件的矩阵 A:

(1) 设三阶矩阵 A 的特征值为 $\lambda_{1}=1, \lambda_{2}=0, \lambda_{3}=-1$ 对应的特征向量依次为

$$
\boldsymbol {p} _ {1} = \left( \begin{array}{l} 1 \\ 2 \\ 2 \end{array} \right), \boldsymbol {p} _ {2} = \left( \begin{array}{l} 2 \\ - 2 \\ 1 \end{array} \right), \boldsymbol {p} _ {3} = \left( \begin{array}{l} - 2 \\ - 1 \\ 2 \end{array} \right)
$$

(2) 设三阶矩阵 A 的特征值为 6、3、3，与特征值 6 对应的特征向量为

$$
\boldsymbol {p} _ {1} = (1, 1, 1) ^ {\mathrm{T}}
$$

8. 设 $\alpha=(1,2,3,0,5)$ , $\beta=(-1,2,0,3,5)$ ，求内积 $[\alpha,\beta]$ .

9. 已知线性无关向量组

$$
\boldsymbol {p} _ {1} = \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right), \boldsymbol {p} _ {2} = \left( \begin{array}{l} 1 \\ 2 \\ 3 \end{array} \right), \boldsymbol {p} _ {3} = \left( \begin{array}{l} 1 \\ 4 \\ 9 \end{array} \right)
$$

用施密特正交化方法把它化为标准正交向量组.

10. 问下列矩阵是不是正交矩阵：

(1) 

$$
\left( \begin{array}{c c} \frac {1}{2} & \frac {\sqrt {3}}{2} \\ \frac {\sqrt {3}}{2} & \frac {1}{2} \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c c} 1 & - \frac {1}{2} & \frac {1}{3} \\ - \frac {1}{2} & 1 & \frac {1}{2} \\ \frac {1}{3} & \frac {1}{2} & - 1 \end{array} \right)
$$

11. 试求一个正交的相似变换矩阵，将下列对称矩阵化为对角矩阵：

(1) 

$$
\left( \begin{array}{c c c} 2 & - 2 & 0 \\ - 2 & 1 & - 2 \\ 0 & - 2 & 0 \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c c} 2 & 2 & - 2 \\ 2 & 5 & - 4 \\ - 2 & - 4 & 5 \end{array} \right)
$$

(3) 

$$
\left( \begin{array}{c c c} 2 & - 1 & - 1 \\ - 1 & 2 & - 1 \\ - 1 & - 1 & 2 \end{array} \right)
$$

(4) 

$$
\left( \begin{array}{c c c c} 0 & 1 & 1 & - 1 \\ 1 & 0 & - 1 & 1 \\ 1 & - 1 & 0 & 1 \\ - 1 & 1 & 1 & \cdot 0 \end{array} \right)
$$

12. 设 $x$ 为 $n$ 维列向量， $x^{\mathrm{T}}x = 1$ ，令 $\pmb{H} = \pmb{E} - 2xx^{\mathrm{T}}$ ，求证： $\pmb{H}$ 是对称的正交阵。

13. 设 A 与 B 都是 n 阶正交阵, 证明: AB 也是正交阵.

14. 用矩阵记号表示下列二次型：

$$
f = x _ {1} ^ {2} + x _ {1} x _ {2} + x _ {1} x _ {3} \tag {1}
$$

$$
f = x _ {1} x _ {2} + x _ {1} x _ {3} + x _ {2} x _ {3} + x _ {3} x _ {4}
$$

(3) $f = x^{2} + 4xy + 4y^{2} + 2xz + z^{2} + 4yz$ 

15. 用配方法化下列二次型为标准型，并求所用的变换矩阵：

$$
f = 2 x _ {1} ^ {2} + 2 x _ {2} ^ {2} + x _ {3} ^ {2} + 8 x _ {4} x _ {3} - x _ {2} x _ {3} \tag {1}
$$

$$
f = x _ {1} x _ {2} + x _ {1} x _ {3} + x _ {2} x _ {3} \tag {2}
$$

16. 用正交变换化下列二次型为标准型，并求出正交变换矩阵：

$$
f = 2 x _ {1} x _ {2} - 2 x _ {3} x _ {4} \tag {1}
$$

$$
f = x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2} + x _ {4} ^ {2} + 2 x _ {1} x _ {2} - 2 x _ {1} x _ {4} - 2 x _ {2} x _ {3} + 2 x _ {3} x _ {4} \tag {2}
$$

$$
f = 2 x _ {1} ^ {2} + 3 x _ {2} ^ {2} + 4 x _ {2} x _ {3} + 3 x _ {3} ^ {2} \tag {3}
$$

17. 判别下列二次型的正定性：

(1) $f = x_{1}^{2} + 2x_{1}x_{2} + 2x_{2}^{2}$ 

$$
f = 5 x _ {1} ^ {2} + x _ {2} ^ {2} + x _ {3} ^ {2} + 4 x _ {1} x _ {2} - 8 x _ {1} x _ {3} - 4 x _ {2} x _ {3} \tag {2}
$$

(3) $f = -x_{1}^{2} - 2x_{2}^{2} + 3x_{3}^{2} + 2x_{1}x_{2} + 2x_{1}x_{3} + 4x_{2}x_{3}$ 

$$
f = 2 x _ {1} ^ {2} + 3 x _ {2} ^ {2} - x _ {3} ^ {2} + 2 x _ {1} x _ {2} \tag {4}
$$

18. 设 U 为可逆矩阵， $A = U^{T}U$ ，证明： $f = X^{T}AX$ 为正定二次型.

19. 设 A 为 n 阶实对称矩阵，且 $A^{3}-6A^{2}+11A-6E=0$ ，证明：A 是正定矩阵.

## 第五章 傅里叶变换

变换是人们在处理与分析问题时常常采取的某种手段，即将问题进行转换，从另一个角度进行处理与分析。变换的目的无非有两个：一是使问题的性质更清楚，更便于分析；二是使问题的求解更方便。但变换与化简又有所不同，变换必须是可逆的，即必须有与之匹配的逆变换。本章介绍的傅里叶变换是一种对连续时间函数的积分变换，它既能简化计算（如求解微分方程、化卷积为乘积等），又具有非常特殊的物理意义，因而在许多领域被广泛地应用。而在此基础上发展起来的离散傅里叶变换在当今数字时代更是显得特别重要。

本章先从周期函数的傅里叶级数出发，引入非周期函数的傅氏积分定理，然后讲述傅里叶变换(傅氏变换)的概念和性质，最后介绍卷积定理与相关函数的概念.

预备知识 三角函数系的正交性及欧拉公式

在第四章,我们已经接触到向量的正交性,对于三角函数系的正交性,有如下的定义:

可以验证对于定义在 $[- \pi, \pi]$ 上的三角函数系

$$
1, \cos x, \sin x, \cos 2 x, \sin 2 x, \dots , \cos n x, \sin n x, \dots
$$

中任意两个不同函数的乘积在 $[- \pi, \pi]$ 上的积分等于零，此即三角函数系的正交性.

即

$$
\int_ {- \pi} ^ {\pi} 1 \cdot \cos n x \mathrm{d} x = 0, \int_ {- \pi} ^ {\pi} 1 \cdot \sin n x \mathrm{d} x = 0 (n = 1, 2, \dots)
$$

$$
\int_ {- \pi} ^ {\pi} \sin k x \cdot \cos n x \mathrm{d} x = 0 (k, n = 1, 2, 3, \dots)
$$

$$
\int_ {- \pi} ^ {\pi} \cos k x \cdot \cos n x \mathrm{d} x = 0 (k, n = 1, 2, 3, \dots , k \neq n)
$$

$$
\int_ {- \pi} ^ {\pi} \sin k x \cdot \sin n x \mathrm{d} x = 0 (k, n = 1, 2, 3, \dots , k \neq n)
$$

如验证 $\int_{-\pi}^{\pi}\cos kx\cdot \cos nx\mathrm{d}x = 0\quad (k\neq n)$ 

由于

$$
\cos k x \cdot \cos n x = \frac {1}{2} [ \cos (k + n) x + \cos (k - n) x ]
$$

当 $k \neq n$ 时，有

$$
\begin{array}{r l} \int_ {- \pi} ^ {\pi} \cos k x \cdot \cos n x \mathrm{d} x & = \frac {1}{2} \int_ {- \pi} ^ {\pi} [ \cos (k + n) x + \cos (k - n) x ] \mathrm{d} x \\ & = \frac {1}{2} \left[ \frac {\sin (k + n) x}{k + n} + \frac {\sin (k - n) x}{k - n} \right] \Bigg | _ {- \pi} ^ {\pi} = 0 \end{array}
$$

在将三角函数形式与复数形式相互转化时，经常要用到如下欧拉公式(Euler):

$$
\left\{ \begin{array}{l} {\mathrm{e} ^ {\mathrm{j} \varphi} = \cos \varphi + \mathrm{j} \sin \varphi} \\ {\mathrm{e} ^ {- \mathrm{j} \varphi} = \cos \varphi - \mathrm{j} \sin \varphi} \end{array} \right. \text {或} \left\{ \begin{array}{l} {\cos \varphi = \frac {\mathrm{e} ^ {\mathrm{j} \varphi} + \mathrm{e} ^ {- \mathrm{j} \varphi}}{2}} \\ {\sin \varphi = \frac {\mathrm{e} ^ {\mathrm{j} \varphi} - \mathrm{e} ^ {- \mathrm{j} \varphi}}{2 \mathrm{j}} = - \mathrm{j} \frac {\mathrm{e} ^ {\mathrm{j} \varphi} - \mathrm{e} ^ {- \mathrm{j} \varphi}}{2}} \end{array} \right.
$$

其中“j”为在电工学中惯用的虚数单位，一般数学上常用“i”.

三角函数系的正交性及欧拉公式在傅氏变换与拉氏变换中经常要用到，希望读者能牢记心中.

## § 5.1* 傅氏积分

## 一、傅里叶(Fourier)级数的三角形式

在学习傅里叶级数的时候,我们已经知道,一个以 T 为周期的函数 $f_{T}(t)$ , 如果在 $\left[-\frac{T}{2}, \frac{T}{2}\right]$ 上满足狄利克雷(Dirichlet)条件(简称狄氏条件), 即函数在 $\left[-\frac{T}{2}, \frac{T}{2}\right]$ 上满足: ① 连续或只有有限个第一类间断点; ② 只有有限个极值点, 那么在 $\left[-\frac{T}{2}, \frac{T}{2}\right]$ 上就可以展开成傅氏级数. 在 $f_{T}(t)$ 的连续点处, 级数的三角形式为

$$
f _ {T} (t) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} (a _ {n} \cos n \omega t + b _ {n} \sin n \omega t)\tag{5-1}
$$

其中

$$
\omega = \frac {2 \pi}{T}
$$

$$
a _ {0} = \frac {2}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \mathrm{d} t
$$

$$
a _ {n} = \frac {2}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \cos n \omega t \mathrm{d} t (n = 1, 2, 3, \dots)
$$

$$
b _ {n} = \frac {2}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \sin n \omega t \mathrm{d} t (n = 1, 2, 3, \dots)
$$

## 二、傅里叶级数的复指数形式

利用欧拉(Euler)公式可以把傅氏级数的三角形式转换为复指数形式.

$$
\begin{array}{r l} f _ {T} (t) & = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(a _ {n} \frac {\mathrm{e} ^ {\mathrm{j} n \omega t} + \mathrm{e} ^ {- \mathrm{j} n \omega t}}{2} + b _ {n} \frac {\mathrm{e} ^ {\mathrm{j} n \omega t} - \mathrm{e} ^ {- \mathrm{j} n \omega t}}{2 \mathrm{j}}\right) \\ & = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} \left(\frac {a _ {n} - \mathrm{j} b _ {n}}{2} \mathrm{e} ^ {\mathrm{j} n \omega t} + \frac {a _ {n} + \mathrm{j} b _ {n}}{2} \mathrm{e} ^ {- \mathrm{j} n \omega t}\right) \end{array}
$$

如果令

$$
c _ {0} = \frac {a _ {0}}{2} = \frac {1}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \mathrm{d} t
$$

$$
\begin{array}{r l} c _ {n} & = \frac {a _ {n} - \mathrm{j} b _ {n}}{2} = \frac {1}{T} \left[ \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \cos n \omega t \mathrm{d} t - \mathrm{j} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \sin n \omega t \mathrm{d} t \right] \\ & = \frac {1}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) [ \cos n \omega t - \mathrm{j} \sin n \omega t ] \mathrm{d} t \\ & = \frac {1}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \mathrm{e} ^ {- \mathrm{j} n \omega t} \mathrm{d} t (n = 1, 2, 3, \dots) \end{array}
$$

$$
c _ {- n} = \frac {a _ {n} + \mathrm{j} b _ {n}}{2} = \frac {1}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \mathrm{e} ^ {\mathrm{j} m \omega t} \mathrm{d} t (n = 1, 2, 3, \dots)
$$

再令 $n' = -n$ ，则

$$
c _ {- n} = c _ {n ^ {\prime}} = \frac {1}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \mathrm{e} ^ {- \mathrm{j} n ^ {\prime} \omega t} \mathrm{d} t \quad (n ^ {\prime} = - 1, - 2, - 3, \dots)
$$

从而它们可合写成一个式子

$$
c _ {n} = \frac {1}{T} \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (t) \mathrm{e} ^ {- \mathrm{j} n \omega t} \mathrm{d} t \quad (n = 0, \pm 1, \pm 2, \pm 3, \dots)
$$

若令

$$
\omega_ {n} = n \omega \quad (n = 0, \pm 1, \pm 2, \pm 3, \dots)
$$

则(5-1)式可写为

$$
f _ {T} (t) = c _ {0} + \sum_ {n = 1} ^ {\infty} (c _ {n} \mathrm{e} ^ {\mathrm{j} \omega_ {n} t} + c _ {- n} \mathrm{e} ^ {- \mathrm{j} \omega_ {n} t}) = \sum_ {n = - \infty} ^ {+ \infty} c _ {n} \mathrm{e} ^ {\mathrm{j} \omega_ {n} t}
$$

$$
= \frac {1}{T} \sum_ {n = - \infty} ^ {\infty} \left[ \int_ {- \frac {1}{2}} ^ {\frac {T}{2}} f _ {t} (\tau) e ^ {i \omega_ {n} \tau} d \tau \right] e ^ {i \omega_ {n} t}\tag{5 - 2}
$$

这就是傅氏级数的复指数形式.

## 三、傅氏积分定理——非周期函数的展开

在一定条件下，一个周期函数可以展开成傅氏级数形式，我们自然会想到一个非周期函数是否也可以用某一种形式来展开呢？答案是肯定的，而且可以从周期函数的展开形式中得到结果。因为任何一个非周期函数 $f(t)$ 都可以看成是由某个周期函数 $f_{T}(t)$ 当 $T \to +\infty$ 时转化而来的。如图5-1所示，函数 $f_{T_1}(t)$ 与函数 $f_{T_2}(t)$ 是分别为在 $\left[-\frac{T_1}{2}, \frac{T_1}{2}\right]$ 与 $\left[-\frac{T_2}{2}, \frac{T_2}{2}\right]$ 之内等于相同区间的 $f(t)$ ，区间之外按周期 $T_1$ 与 $T_2$ 延拓的周期函数，这里 $T_1 < T_2$ 。显然，假如我们按同样方式构作一个周期函数 $f_T(t)$ ，而使 $T \to +\infty$ ，这时，此周期函数 $f_T(t)$ 便可转化为 $f(t)$ ，即有

$$
\lim _ {T \rightarrow + \infty} f _ {T} (t) = f (t)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/c897b27a1864c06c91f27172ca0e928de29597c976a340a0e31de48b49b035bc.jpg)



图5-1


因此我们在(5-2)式中令 $T \to +\infty$ ，结果就可以看成是 $f(t)$ 的展开式，即

$$
f (t) = \lim _ {T \rightarrow + \infty} \frac {1}{T} \sum_ {n = - \infty} ^ {+ \infty} \left[ \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (\tau) e ^ {- j \omega_ {n} \tau} d \tau \right] e ^ {j \omega_ {n} t}
$$

当 n 取遍一切整数时， $\omega_{n}$ 所对应的点便均匀地分布在整个数轴上，如图 5-2 所示。设 $\Delta\omega_{n}$ 为两个相邻点的距离，则

$$
\Delta \omega_ {n} = \omega_ {n} - \omega_ {n - 1} = \frac {2 \pi}{T}, T = \frac {2 \pi}{\Delta \omega_ {n}}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/f058518fb7a64e7573d5729d56dce13f33ae4bd8ad3ba536aaec4f7de03ae91a.jpg)



图5-2


所以当 $T \to +\infty$ 时，有 $\Delta \omega_{n} \to 0$ ，从而上式又可以写为

$$
f (t) = \lim _ {\Delta \omega_ {n} \rightarrow 0} \frac {1}{2 \pi} \sum_ {n = - \infty} ^ {+ \infty} \left[ \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (\tau) e ^ {- j \omega_ {n} \tau} d \tau \right] e ^ {j \omega_ {n} t} \Delta \omega_ {n}
$$

令

$$
\Phi_ {T} (\omega_ {n}) = \frac {1}{2 \pi} \left[ \int_ {- \frac {T}{2}} ^ {\frac {T}{2}} f _ {T} (\tau) e ^ {- j \omega_ {n} \tau} d \tau \right] e ^ {j \omega_ {n} t}
$$

显然，当 $t$ 固定时， $\Phi_T(\omega_n)$ 只是参数 $\omega_{n}$ 的函数，利用 $\Phi_T(\omega_n)$ 可将 $f(t)$ 写成

$$
f (t) = \lim _ {\Delta \omega_ {n} \rightarrow 0} \sum_ {n = - \infty} ^ {+ \infty} \Phi_ {T} (\omega_ {n}) \Delta \omega_ {n}
$$

当 $\Delta \omega_{n}\rightarrow 0$ ，即 $T\to +\infty$ 时， $\Phi_T(\omega_n)\to \frac{1}{2\pi}\Big[\int_{-\infty}^{+\infty}f(\tau)\mathrm{e}^{-\mathrm{j}\omega_n\tau}\mathrm{d}\tau \Big]\mathrm{e}^{\mathrm{j}\omega_nt} = \Phi (\omega_n)$ ，这样可以把求和用积分来表示，即

$$
f (t) = \lim _ {\Delta \omega_ {n} \to 0} \sum_ {n = - \infty} ^ {+ \infty} \Phi_ {T} (\omega_ {n}) \Delta \omega_ {n} \frac {\Delta \omega_ {n} \to 0 \text {即} T \to + \infty}{\Phi_ {T} (\omega_ {n}) \to \Phi (\omega_ {n})} \int_ {- \infty} ^ {+ \infty} \Phi (\omega_ {n}) \mathrm{d} \omega_ {n} = \int_ {- \infty} ^ {+ \infty} \Phi (\omega) \mathrm{d} \omega
$$

亦即

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} \tau \right] \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega
$$

这个公式称为函数 $f(t)$ 的傅里叶积分公式（简称傅氏积分公式）。应该指出，上式的推导过程是不严格的。至于一个非周期函数 $f(t)$ 在什么条件下可以用傅氏积分公式来表示，在此我们不作证明地给出如下傅氏积分定理：

若 $f(t)$ 在 $(-\infty, +\infty)$ 上满足下列条件：

(1) $f(t)$ 在任一有限区间上满足狄氏条件；

(2) $f(t)$ 在无限区间 $(-\infty, +\infty)$ 上绝对可积（即积分 $\int_{-\infty}^{+\infty}|f(t)|\mathrm{d}t$ 收敛）.则在 $f(t)$ 的连续点处有

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) e ^ {- j \omega \tau} d \tau \right] e ^ {j \omega t} d \omega\tag{5 - 3}
$$

成立，而左端的 $f(t)$ 在它的间断点处应以 $\frac{f(t + 0) + f(t - 0)}{2}$ 来代替.

我们称(5-3)式为 $f(t)$ 的傅里叶积分公式（简称傅氏积分公式），这是其复指数形式.利用欧拉公式还可将其转化为如下三角形式：

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) \cos \omega (t - \tau) d \tau \right] d \omega\tag{5 - 4}
$$

或

$$
f (t) = \frac {1}{\pi} \int_ {0} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) \cos \omega (t - \tau) d \tau \right] d \omega\tag{5 - 5}
$$

读者可从(5-3)式出发自行证明. 当 $f(t)$ 为奇函数时, 可以表示成如下形式:

$$
f (t) = \int_ {0} ^ {+ \infty} b (\omega) \sin \omega t d \omega\tag{5 - 6}
$$

其中 $b(\omega) = \frac{2}{\pi}\int_{0}^{+\infty}f(\tau)\sin \omega \tau d\tau$ ；当 $f(t)$ 为偶函数时，可以表示成如下形式：

$$
f (t) = \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t d \omega\tag{5 - 7}
$$

其中 $a(\omega) = \frac{2}{\pi}\int_{0}^{+\infty}f(\tau)\cos \omega \tau \mathrm{d}\tau .$ 

## § 5.2 傅氏变换

## 一、傅氏变换的概念

在 $(5-3)$ 式中，令

$$
F (\omega) = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t\tag{5 - 8}
$$

则(5-3)式可写成

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega\tag{5 - 9}
$$

(5-8)式称为 $f(t)$ 的傅氏变换式，记为

$$
F (\omega) = \mathcal {P} [ f (t) ]
$$

称 $F(\omega)$ 为 $f(t)$ 的象函数，右端的积分运算，叫做取 $f(t)$ 的傅氏变换. (5-9)式称为 $F(\omega)$ 的傅氏逆变换式，记为

$$
f (t) = \mathcal {F} ^ {- 1} [ F (\omega) ]
$$

称 $f(t)$ 为 $F(\omega)$ 的象原函数，右端的积分运算，叫做取 $F(\omega)$ 的傅氏逆变换。可以说象函数 $F(\omega)$ 和象原函数 $f(t)$ 构成了一个傅氏变换对。

例5-1 求信号函数

$$
f (t) = \left\{ \begin{array}{l l} 0, & t <   - 1 \\ - 1, & - 1 \leqslant t <   0 \\ 1, & 0 \leqslant t <   1 \\ 0, & t \geqslant 1 \end{array} \right.
$$

的傅氏积分式.

解 先求 $f(t)$ 的傅氏变换式 $F(\omega)$ ，由(5-8)式得

$$
\begin{array}{r l} F (\omega) & = \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- j \omega t} d t = \int_ {- 1} ^ {0} - 1 \cdot e ^ {- j \omega t} d t + \int_ {0} ^ {1} 1 \cdot e ^ {- j \omega t} d t \\ & = - \frac {1}{- j \omega} e ^ {- j \omega t} \bigg | _ {- 1} ^ {0} + \frac {1}{- j \omega} e ^ {- j \omega t} \bigg | _ {0} ^ {1} \\ & = \frac {e ^ {0} - e ^ {j \omega} - e ^ {- j \omega} + e ^ {0}}{j \omega} = \frac {2 (1 - \cos \omega)}{j \omega} \end{array}
$$

然后由(5-9)式写出傅氏积分式为

$$
\begin{array}{r l} f (t) & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {j \omega t} d \omega = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {2 (1 - \cos \omega)}{j \omega} e ^ {j \omega t} d \omega \\ & = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {(1 - \cos \omega)}{j \omega} (\cos \omega t + j \sin \omega t) d \omega \\ & = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} \frac {(1 - \cos \omega)}{\omega} \sin \omega t d \omega \\ & = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {(1 - \cos \omega)}{\omega} \sin \omega t d \omega , | t | \neq 0, 1 \end{array}
$$

上式的计算用到了上一节提到的奇偶函数的积分性质. 在这里还需注意一个问题, 在

$f(t)$ 的间断点 $t = -1, t = 0, t = 1$ 处，积分值应取 $\frac{f(t + 0) + f(t - 0)}{2}$ ，即

$|t|=0$ 时， $f(t)=\frac{-1+1}{2}=0$ 

$t = -1$ 时， $f(t) = \frac{0 + (-1)}{2} = -\frac{1}{2}$ 

$t = 1$ 时，

$$
f (t) = \frac {1 + 0}{2} = \frac {1}{2}
$$

从而可以得到一个含参变量广义积分的结果：

$$
\frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {(1 - \cos \omega)}{\omega} \sin \omega t d \omega = \left\{ \begin{array}{l l} 0, & - \infty <   t <   - 1 \\ - \frac {1}{2}, & t = - 1 \\ - 1, & - 1 <   t <   0 \\ 0, & t = 0 \\ 1, & 0 <   t <   1 \\ \frac {1}{2}, & t = 1 \\ 0, & 1 <   t <   + \infty \end{array} \right.
$$

例5-2 求指数衰减函数

$$
f (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ \mathrm{e} ^ {- \beta t}, & t \geqslant 0 \end{array} \right.
$$

的傅氏变换，其中 $\beta > 0$ .

解 由(5-8)式得傅氏变换

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- j \omega t} d t = \int_ {0} ^ {+ \infty} e ^ {- \beta t} e ^ {- j \omega t} d t \\ & = \int_ {0} ^ {+ \infty} e ^ {- (\beta + j \omega) t} d t = \frac {1}{- (\beta + j \omega)} e ^ {- (\beta + j \omega) t} \Big | _ {0} ^ {+ \infty} \\ & = \frac {1}{\beta + j \omega} = \frac {\beta - j \omega}{\beta^ {2} + \omega^ {2}} \end{array}
$$

同样由(5-9)式及奇偶函数的积分性质可写出其傅氏积分表达式

$$
f (t) = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {j \omega t} d \omega
$$

$$
\begin{array}{l} = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\beta - j \omega}{\beta^ {2} + \omega^ {2}} e ^ {j \omega t} d \omega \\ = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\beta - j \omega}{\beta^ {2} + \omega^ {2}} (\cos \omega t + j \sin \omega t) d \omega \\ = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {1}{\beta^ {2} + \omega^ {2}} [ (\beta \cos \omega t + \omega \sin \omega t) + j (\beta \sin \omega t - \omega \cos \omega t) ] d \omega \\ = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {1}{\beta^ {2} + \omega^ {2}} (\beta \cos \omega t + \omega \sin \omega t) d \omega \\ = \frac {1}{\pi} \int_ {0} ^ {+ \infty} \frac {\beta \cos \omega t + \omega \sin \omega t}{\beta^ {2} + \omega^ {2}} d \omega . \end{array}
$$

由此我们顺便得到一个含参量广义积分的结果：

$$
\int_ {0} ^ {+ \infty} \frac {\beta \cos \omega t + \omega \sin \omega t}{\beta^ {2} + \omega^ {2}} \mathrm{d} \omega = \left\{ \begin{array}{l l} 0, & t <   0 \\ \frac {\pi}{2}, & t = 0 \\ \pi \mathrm{e} ^ {- \beta t}, & t > 0 \end{array} \right.
$$

这里要注意 t = 0 时的结果是如何求得的.

例5-3 求函数 $f(t) = \mathrm{e}^{-|t|}\cos t$ 的傅氏变换，并证明：

$$
\int_ {0} ^ {+ \infty} \frac {\omega^ {2} + 2}{\omega^ {4} + 4} \cos \omega t d \omega = \frac {\pi}{2} e ^ {- | t |} \cos t
$$

分析 由上面两例可知,利用傅氏变换写出傅氏积分式,可以得到一个含参量广义积分的结果.本例的证明式是要等写出积分式后才能得到.

解 求 $f(t) = \mathrm{e}^{-|t|}\cos t$ 的傅氏变换.

$$
\begin{array}{l} F (\omega) = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} e ^ {- | t |} \cos t e ^ {- j \omega t} d t = \int_ {- \infty} ^ {+ \infty} \frac {e ^ {j t} + e ^ {- j t}}{2} e ^ {- | t |} e ^ {- j \omega t} d t \\ = \frac {1}{2} \left\{\int_ {- \infty} ^ {0} e ^ {[ 1 + j (1 - \omega) ] t} d t + \int_ {- \infty} ^ {0} e ^ {[ 1 - j (1 + \omega) t ]} d t + \int_ {0} ^ {+ \infty} e ^ {[ - 1 + j (1 - \omega) ] t} d t + \int_ {0} ^ {+ \infty} e ^ {- [ 1 + j (1 + \omega) ] t} d t \right\} \\ = \frac {1}{2} \left\{\frac {1}{1 + j (1 - \omega)} + \frac {1}{1 - j (1 + \omega)} + \frac {- 1}{- 1 + j (1 - \omega)} + \frac {- 1}{- [ 1 + j (1 + \omega) ]} \right\} \\ = \frac {1}{1 + (1 - \omega) ^ {2}} + \frac {1}{1 + (1 + \omega) ^ {2}} = \frac {2 (\omega^ {2} + 2)}{\omega^ {4} + 4} \end{array}
$$

写出傅氏积分式为

$$
\begin{array}{r l} f (t) & = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {j \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {2 (\omega^ {2} + 2)}{\omega^ {4} + 4} e ^ {j \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {2 (\omega^ {2} + 2)}{\omega^ {4} + 4} (\cos \omega t + j \sin \omega t) d \omega \\ & = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {\omega^ {2} + 2}{\omega^ {4} + 4} \cos \omega t d \omega \end{array}
$$

得到含参变量广义积分式

$$
\int_ {0} ^ {+ \infty} \frac {\omega^ {2} + 2}{\omega^ {4} + 4} \cos \omega t d \omega = \frac {\pi}{2} e ^ {- | t |} \cos t
$$

例 5-4 求积分方程

$$
\int_ {0} ^ {+ \infty} f (x) \cos \omega x \mathrm{d} x = \left\{ \begin{array}{c c} 1 - \omega , & 0 \leqslant \omega \leqslant 1 \\ 0, & \omega > 1 \end{array} \right.
$$

的解 $f(x)$ 

解 容易看出所求函数 $f(x)$ 定义在区间 $(0, +\infty)$ 上，将 $f(x)$ 作偶式延拓（其图形关于纵轴对称）便可得到 $(- \infty, + \infty)$ 上的偶函数 $f(x)$ ，此时 $f(x)$ 的傅氏变换具有积分方程左边的形式，因为当 $f(x)$ 为偶函数时

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (x) ] = \int_ {- \infty} ^ {+ \infty} f (x) \mathrm{e} ^ {- \mathrm{j} \omega x} \mathrm{d} x \\ & = 2 \int_ {0} ^ {+ \infty} f (x) \cos \omega x \mathrm{d} x \end{array}
$$

而且 $F(\omega)$ 也是偶函数. 所以在 $\omega > 0$ 上有

$$
F (\omega) = 2 \int_ {0} ^ {+ \infty} f (x) \cos \omega x \mathrm{d} x = \left\{ \begin{array}{c c} 2 (1 - \omega), & 0 \leqslant \omega \leqslant 1 \\ 0, & \omega > 1 \end{array} \right.
$$

从而解积分方程的问题,就转化为求傅氏逆变换的问题.由傅氏逆变换公式得

$$
f (x) = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {i \omega x} d \omega
$$

$$
\xlongequal {F (\omega) \text {为偶函数}} \frac {1}{\pi} \int_ {0} ^ {+ \infty} F (\omega) \cos \omega x \mathrm{d} \omega
$$

$$
\begin{array}{l} = \frac {1}{\pi} \int_ {0} ^ {1} 2 (1 - \omega) \cos \omega x \mathrm{d} \omega \\ = \frac {2 (1 - \cos x)}{\pi x ^ {2}} \end{array}
$$

故所给积分方程的解为

$$
f (x) = \frac {2 (1 - \cos x)}{\pi x ^ {2}} (x > 0)
$$

## 二、函数的频谱

## 1. 周期函数的频谱

对于以 $T$ 为周期的非正弦函数 $f_{\gamma}(t)$ 的傅氏级数为

$$
f _ {T} (t) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} (a _ {n} \cos \omega_ {n} t + b _ {n} \sin \omega_ {n} t)
$$

它的第 $n$ 次谐波 $\left(\omega_{n} = n\omega = \frac{2n\pi}{T}\right)$ 为

$$
a _ {n} \cos \omega_ {n} t + b _ {n} \sin \omega_ {n} t = A _ {n} \sin (\omega_ {n} t + \varphi_ {n})
$$

其中

$$
A _ {n} = \sqrt {a _ {n} ^ {2} + b _ {n} ^ {2}}
$$

写成复指数形式为

$$
c _ {n} \mathrm{e} ^ {\mathrm{j} \omega_ {n} t} + c _ {- n} \mathrm{e} ^ {- \mathrm{j} \omega_ {n} t}
$$

其中

$$
c _ {n} = \frac {a _ {n} - \mathrm{j} b _ {n}}{2}, c _ {- n} = \frac {a _ {n} + \mathrm{j} b _ {n}}{2}
$$

$$
\mid c _ {n} \mid = \mid c _ {- n} \mid = \frac {1}{2} \sqrt {a _ {n} ^ {2} + b _ {n} ^ {2}} = \frac {1}{2} A _ {n}
$$

即以 $T$ 为周期的非正弦函数 $f_{T}(t)$ 的第 $n$ 次谐波的振幅为

$$
A _ {n} = 2 \mid c _ {n} \mid (n = 0, 1, 2, \dots)
$$

$A_{n}$ 称为 $f_{T}(t)$ 的振幅频谱（简称为频谱），它描述了各次谐波的振幅随频率变化的分布情况。将频率和振幅之间的关系用图画出，即可得到频谱图，由于 $n=0,1,2,\cdots$ ，所以频谱 $A_{n}$ 的图形是不连续的，称之为离散频谱。频谱图能清楚地表明一个非正弦周期函数包含了哪些频率分量及各分量所占的比重（如振幅的大小），因此频谱图在工程技术中应用比较广泛。

例5-5 图5-3所示的周期性矩形脉冲，在一个周期 $T$ 内的表达式为

$$
f _ {T} (t) = \left\{ \begin{array}{l l} 0 & - \frac {T}{2} \leq t <   - \frac {\tau}{2} \\ E & - \frac {\tau}{2} \leq t <   \frac {\tau}{2} \\ 0 & \frac {\tau}{2} \leq t \leq \frac {T}{2} \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/238f7bcea669adee808c24480006b942b847ce78cf0aca894c61a2a324ef3b94.jpg)



图5-3


试作出该脉冲在 $T = 4\tau$ 时的频谱图.

解 $f_{T}(t)$ 的傅氏级数的复指数形式为

其中

$$
\begin{aligned} f_{T}(t) & = c_{0} + \sum_{\substack{n = -\infty \\ (n\neq 0)}}^{+\infty}c_{n}\mathrm{e}^{\mathrm{j}n\omega t}\\ & = \frac{E\tau}{T} +\sum_{\substack{n = -\infty \\ (n\neq 0)}}^{+\infty}\frac{E}{n\pi}\sin \frac{n\pi\tau}{T}\mathrm{e}^{\mathrm{j}n\omega t}\\ \text{中} c_{0} & = \frac{1}{T}\int_{-\frac{T}{2}}^{\frac{T}{2}}f_{T}(t)\mathrm{d}t = \frac{1}{T}\int_{-\frac{\tau}{2}}^{\frac{\tau}{2}}E\mathrm{d}t = \frac{E\tau}{T}\\ & = \frac{1}{T}\int_{-\frac{T}{2}}^{\frac{T}{2}}f_{T}(t)\mathrm{e}^{-\mathrm{j}n\omega t}\mathrm{d}t = \frac{1}{T}\int_{-\frac{\tau}{2}}^{\frac{\tau}{2}}E\mathrm{e}^{-\mathrm{j}n\omega t}\mathrm{d}t\\ & = \frac{E}{T}\cdot \frac{1}{-\mathrm{j}n\omega}\mathrm{e}^{-\mathrm{j}n\omega t}\Bigg|_{-\frac{\tau}{2}}^{\frac{\tau}{2}}\xlongequal {\omega = \frac{2\pi}{T}} \frac{E}{n\pi}\sin \frac{n\pi\tau}{T}\quad (n = \pm 1, \pm 2, \dots) \end{aligned}
$$

它的频谱为

$$
A _ {0} = 2 \mid c _ {0} \mid = \frac {2 E \tau}{T}, A _ {n} = 2 \mid c _ {n} \mid = \frac {2 E}{n \pi} \left| \sin \frac {n \pi \tau}{T} \right|, (n = 1, 2, \dots)
$$

当 $T = 4\tau$ 时， $A_{0} = \frac{E}{2}$ ， $A_{n} = \frac{2E}{n\pi} \left| \sin \frac{n\pi}{4} \right|$ ， $\omega_{n} = n\omega = \frac{n\pi}{2\tau}$ ， $(n = 1, 2, \cdots)$ 。如图 5-4 所示为其频谱图。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/d208e3fa606e0d25b14c0483c639612f603fd8a73822d72cdd67d179fb1c3d6c.jpg)



图5-4


注意 图中虚线表示离散频谱的包络, 虚线上方所标值即为对应频率分量的振幅数值.

## 2. 非周期函数的频谱

由傅氏积分定理知，在一定条件下，非周期函数 $f(t)$ 在连续点处可表示为

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {\infty} F (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega
$$

其中

$$
F (\omega) = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t
$$

为它的傅氏变换. 在频谱分析中, 傅氏变换 $F(\omega)$ 又称为 $f(t)$ 的频谱函数, 频谱函数的模 $\left|F(\omega)\right|$ 称为 $f(t)$ 的振幅频谱 (亦简称为频谱). 由于 $\omega$ 是连续变化的, 所以非周期函数的频谱为连续频谱.

例5-6 作如图5-5所示的单个矩形脉冲的频谱图.

解 单个矩形脉冲的频谱函数为

$$
\begin{array}{r l} F (\omega) & = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \int_ {- \frac {\tau}{2}} ^ {\frac {\tau}{2}} E \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \frac {2 E}{\omega} \sin \frac {\omega \tau}{2} \\ & = E _ {\tau} S a (\frac {\omega \tau}{2}) \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/402bc28a8b501de9f9fa1b9a611b7f0de113990fbb9e5594f9bb326937113f57.jpg)


称 $Sa(t) = \frac{\sin t}{t}$ 为 $t$ 的抽样脉冲或抽样信号.

振幅频谱

$$
\mid F (\omega) \mid = E \tau \mid S a \left(\frac {\omega \tau}{2}\right) \mid
$$


图5-5


频谱图如图5-6所示(其中只画出 $\omega \geqslant 0$ 这一半).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/df248a05bb437d64541e30501421d0ee22e691574c5b38d53c36b71c4c5a2246.jpg)



图5-6


同理可画出指数衰减函数 $f(t) = \left\{ \begin{array}{ll}0, & t < 0\\ \mathrm{e}^{-\beta t}, & t\geqslant 0 \end{array} (\beta >0)\right.$ 的频谱图，如图5-7所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/91c1b36637ef0f55ec273cef501795e45570aa426b91e28398df3969f5a0a503.jpg)



图5-7


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/01f2bd31a9b002e8b4749841026401fb7ee4fe6975dd04b9211818a4c8488f56.jpg)


现在我们利用欧拉公式将频谱函数写成如下形式：

$$
F (\omega) = \mathcal {P} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \int_ {- \infty} ^ {\infty} f (t) \cos \omega t \mathrm{d} t - \mathrm{j} \int_ {- \infty} ^ {+ \infty} f (t) \sin \omega t \mathrm{d} t
$$

可得

从而有

$$
\begin{array}{r l} \mid F (\omega) \mid & = \sqrt {\left(\int_ {- \infty} ^ {+ \infty} f (t) \cos \omega t \mathrm{d} t\right) ^ {2} + \left(\int_ {- \infty} ^ {+ \infty} f (t) \sin \omega t \mathrm{d} t\right) ^ {2}} \\ & \mid F (\omega) \mid = \mid F (- \omega) \mid \end{array}
$$

所以振幅频谱 $|F(\omega)|$ 是频率 $\omega$ 的偶函数.

我们还可以定义

$$
\varphi (\omega) = \arctan \frac {\int_ {- \infty} ^ {+ \infty} f (t) \sin \omega t \mathrm{d} t}{\int_ {- \infty} ^ {+ \infty} f (t) \cos \omega t \mathrm{d} t}
$$

为 $f(t)$ 的相角频谱. 显然, 相角频谱 $\varphi(\omega)$ 是 $\omega$ 的奇函数, 即 $\varphi(-\omega) = -\varphi(\omega)$ .

例5-7 已知 $f(t)$ 的频谱为 $F(\omega) = \begin{cases} 0, & |\omega| > a \\ 1, & |\omega| \leqslant a \end{cases}$ , 其中 $a > 0$ , 求 $f(t)$ .

解 根据(5-9)式可得

$$
\begin{array}{r l} f (t) & = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {j \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \omega} ^ {a} e ^ {j \omega t} d \omega = \frac {\sin a t}{\pi t} \end{array}
$$

$$
= \frac {a}{\pi} \cdot \left(\frac {\sin a t}{a t}\right)
$$

定义 $f(0) = \frac{a}{\pi}$ ，则 $f(t)$ 在整个时间轴有定义，这个函数表示的信号称为抽样信号。它具有非常特殊的频谱形式，因而在连续时间信号的离散化、离散时间信号的恢复以及信号滤波中发挥了重要的作用。其图形如图5-8所示。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/3ed489014b22ecd839571f83f0b182aeb00232d363ae2f2a6d12db53b37719c0.jpg)



图5-8


## § 5.3 单位脉冲函数及其傅氏变换

## 一、单位脉冲函数的概念及其性质

在物理和工程技术中,除了用到指数衰减函数以外,还要用到单位脉冲函数.此函数能反映出许多物理和工程上集中的量,如点质量、点电荷、脉冲电流、冲击力等.

$\delta$ 函数概念的提出其实是很自然的事, 不过要从数学上严谨叙述或证明却不是一件容易的事. 在此我们用一个简单的例子来引入此函数.

在原来电流为零的电路中，某一瞬时（设为 $t = 0$ ）进入一单位电量的脉冲，试确定电路上的电流 $i(t)$ 。由已知条件可设电路中的电荷函数为

$$
q (t) = \left\{ \begin{array}{l} 0, t \neq 0 \\ 1, t = 0 \end{array} \right.
$$

此函数对时间求导即可得电流 $i(t)$ ，即

$$
i (t) = \frac {\mathrm{d} q (t)}{\mathrm{d} t} = \lim _ {\Delta t \rightarrow 0} \frac {q (t + \Delta t) - q (t)}{\Delta t}
$$

从上式可以看出当 $t \neq 0$ 时， $i(t) = 0$ ；当 $t = 0$ 时，由于 $q(t)$ 是不连续的从而在普通导数的意义下， $q(t)$ 在这一点是不能求导数的。如果我们形式地计算这个导数，则得

$$
i (0) = \lim _ {\Delta t \rightarrow 0} \frac {q (0 + \Delta t) - q (0)}{\Delta t} = \lim _ {\Delta t \rightarrow 0} \left(- \frac {1}{\Delta t}\right) = \infty
$$

显然电路中的电流强度不能用通常意义下的函数来表示.为了确定这种电路上的电流强度,必须引进一个新的函数,即所谓的单位脉冲函数,又名狄拉克(Dirac)函数,简单地记成 $\delta$ 函数.通俗的说,若 $\delta$ 函数是时间t的函数即 $\delta(t)$ ,则在t=0时刻为 $\infty$ ,在 $t\neq0$ 时刻为0,所以上述 $i(t)$ 即可用 $\delta(t)$ 来表示. $\delta$ 函数是一个广义函数,它没有普通意义下的“函数值”,所以,它不能用通常意义下“值的对应关系”来定义.要讲清楚 $\delta$ 函数定义,需要应用一些超出工科院校工程数学教学大纲范围的知识.为了方便起见,我们仅把 $\delta$ 函数看作是函数

$$
\delta_ {\varepsilon} (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ \frac {1}{\varepsilon}, & 0 \leqslant t \leqslant \varepsilon \\ 0, & t > \varepsilon \end{array} \right.
$$

在 $\varepsilon \rightarrow 0$ 时的弱极限.

图5-9所示为 $\delta_{\epsilon}(t)$ 的图像，可以看出它是宽度为 $\varepsilon$ ，高度为 $\frac{1}{\varepsilon}$ 的矩形脉冲函数.对任何 $\varepsilon >0$ ，显然有 $\int_{-\infty}^{+\infty}\delta_{\epsilon}(t)\mathrm{d}t = \int_{0}^{\epsilon}\frac{1}{\varepsilon}\mathrm{d}t = 1.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/7cd9f565051bb0176987ec5f236f6ebb13ceb1bc12a6930fa63bdee712b7fcc2.jpg)



图5-9


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/86cfb69fe41fee7a1de25b96e3b9fed07f74d3330729e27c9e33bec9b91c1f11.jpg)



图5-10


记

$$
\lim _ {\varepsilon \rightarrow +} \delta_ {t} (t) = \delta (t)\tag{5 - 10}
$$

即定义 $\delta$ 函数为一个普通函数序列的弱极限 $\delta(t)$ .

工程上常将 $\delta$ 函数称为单位脉冲函数. 该函数具有如下几个基本性质：

(1) 归一性

$$
\int_ {- \infty} ^ {+ \infty} \delta (t) d t = 1
$$

证明

$$
\int_ {- \infty} ^ {+ \infty} \delta (t) \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \lim _ {\varepsilon \rightarrow 0} \delta_ {\varepsilon} (t) \mathrm{d} t = \lim _ {\varepsilon \rightarrow 0} \int_ {- \infty} ^ {+ \infty} \delta_ {\varepsilon} (t) \mathrm{d} t = \lim _ {\varepsilon \rightarrow 0} \int_ {0} ^ {\varepsilon} \frac {1}{\varepsilon} \mathrm{d} t = 1
$$

根据此性质,有一些工程书上将 $\delta$ 函数用一个长度等于 1 的有向线段来表示(见图 5-10),这个线段的长度表示 $\delta$ 函数的积分值,称为 $\delta$ 函数的强度.

## (2) 筛选性

$$
\int_ {- \infty} ^ {+ \infty} \delta (t) f (t) \mathrm{d} t = f (0)\tag{5 - 11}
$$

证明

$$
\begin{array}{r l} & {\int_ {- \infty} ^ {+ \infty} \delta (t) f (t) \mathrm{d} t = \lim _ {\varepsilon \to 0} \int_ {- \infty} ^ {+ \infty} \delta_ {\varepsilon} (t) f (t) \mathrm{d} t = \lim _ {\varepsilon \to 0} \int_ {0} ^ {\varepsilon} \frac {1}{\varepsilon} f (t) \mathrm{d} t} \\ & {\qquad \xlongequal {\text {积分中值定理}} \lim _ {\varepsilon \to 0} \frac {1}{\varepsilon} f (\xi) (\varepsilon - 0) (0 \leqslant \xi \leqslant \varepsilon)} \\ & {\qquad = \lim _ {\varepsilon \to 0} f (\xi) = f (0)} \end{array}
$$

上述证明用到了积分中值定理： $\int_{a}^{b}f(x)\mathrm{d}x = f(\xi)(b - a),f(x)$ 连续， $\pmb {\xi}\in [a,b]$ 

如果将 $\delta$ 函数沿 $t$ 轴右移 $t_0$ ，则变为另一函数 $\delta (t - t_0)$ ，因此更一般的 $\delta$ 函数的筛选性可写成如下关系：

$$
\int_ {- \infty} ^ {+ \infty} \delta (t - t _ {0}) f (t) \mathrm{d} t = f (t _ {0})\tag{5 - 12}
$$

由 $\delta$ 函数的筛选性质可知，对于任何一个无穷次可微函数 $f(t)$ 都对应着一个确定的数 $f(0)$ 或 $f(t_0)$ ，这一性质使得 $\delta$ 函数在近代物理和工程技术中有着较广泛的应用。

## 二、 $\delta$ 函数的傅氏变换

根据(5-11)式,我们可以很方便地求出 $\delta$ 函数的傅氏变换:

$$
F (\omega) = \mathcal {F} [ \delta (t) ] = \int_ {- \infty} ^ {+ \infty} \delta (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \left. \mathrm{e} ^ {- \mathrm{j} \omega t} \right| _ {t = 0} = 1
$$

可见，单位脉冲函数 $\delta(t)$ 与常数1构成了一个傅氏变换对.同理， $\delta(t - t_0)$ 和 $\mathrm{e}^{-\mathrm{j}\omega t_0}$ 亦构成了一个傅氏变换对.

按傅氏逆变换公式有

$$
\mathcal {F} ^ {- 1} [ 1 ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{i} \omega t} \mathrm{d} \omega = \delta (t)\tag{5~13}
$$

上式是一个关于 $\delta$ 函数的重要公式，它不同于普通意义下的积分值。这里为了方便起见，我们将 $\delta(t)$ 的傅氏变换仍旧写成古典定义的形式。所以， $\delta(t)$ 的傅氏变换是一种广义傅氏变换. 运用这一概念, 我们可以对一些常用的函数, 如常数、单位阶跃函数以及正、余弦函数进行傅氏变换, 尽管它们并不满足绝对可积条件.

例5-8 分别求函数1与 $\mathrm{e}^{\mathrm{j}\omega_0t}$ 的傅氏变换.

解 由傅氏变换定义(5-8)式及(5-13)式有

$$
\mathcal {F} [ 1 ] = \int_ {- \infty} ^ {- \infty} e ^ {- j \omega t} d t \stackrel {t = - \tau} {=} \int_ {- \infty} ^ {+ \tau} e ^ {j \omega \tau} d \tau = 2 \pi \delta (\omega)
$$

$$
\hat {r} \left[ \mathrm{e} ^ {\mathrm{j} \omega_ {0} t} \right] = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{j} \omega_ {0} t} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \mathrm{j} (\omega - \omega_ {0}) t} \mathrm{d} t = 2 \pi \delta (\omega - \omega_ {0})
$$

由本例可知1和 $2\pi \delta (\omega)$ 也构成了一个傅氏变换对.同理， $\mathrm{e}^{\mathrm{i}\omega_0t}$ 和 $2\pi \delta (\omega -\omega_0)$ 也构成了一个傅氏变换对.由此可得

$$
\int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = 2 \pi \delta (\omega)
$$

$$
\int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {- \mathrm{j} (\omega - \omega_ {0}) t} \mathrm{d} t = 2 \pi \delta (\omega - \omega_ {0})
$$

显然，这两个积分在普通意义下都是不存在的，读者应会用此两式.

例5-9 证明单位阶跃函数 $u(t) = \begin{cases} 0, & t < 0 \\ 1, & t > 0 \end{cases}$ （图5-11）的傅氏变换为

$$
\frac {1}{j \omega} + \pi \delta (\omega)
$$

证明 设 $F(\omega) = \frac{1}{\mathrm{j}\omega} + \pi \delta (\omega)$ ，由傅氏变换公式得

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/625abb8a1fe79b6121ca225a381ae4071bc632995bc65d254936f3c0130b137f.jpg)


$$
\begin{array}{r l} f (t) & = \mathcal {F} ^ {- 1} [ F (\omega) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {j \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left[ \frac {1}{j \omega} + \pi \delta (\omega) \right] e ^ {j \omega t} d \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \pi \delta (\omega) e ^ {j \omega t} d \omega + \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {e ^ {j \omega t}}{j \omega} d \omega \\ & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \delta (\omega) e ^ {j \omega t} d \omega + \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\cos \omega t + j \sin \omega t}{j \omega} d \omega \\ & = \frac {1}{2} + \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \frac {\sin \omega t}{\omega} d \omega \\ & = \frac {1}{2} + \frac {1}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega t}{\omega} d \omega \end{array}
$$

图5-11

由狄利克雷积分 $\int_{0}^{+\infty}\frac{\sin\omega}{\omega}\mathrm{d}\omega = \frac{\pi}{2}$ 知

$$
\int_ {0} ^ {+ \infty} \frac {\sin \omega t}{\omega} \mathrm{d} \omega = \left\{ \begin{array}{l l} - \frac {\pi}{2}, & t <   0 \\ 0, & t = 0 \\ \frac {\pi}{2}, & t > 0 \end{array} \right.
$$

上式中当 $t = 0$ 时，结果是显然的；当 $t < 0$ 时，可令 $u = -t\omega$ ，则 $\int_0^{+\infty}\frac{\sin\omega t}{\omega}\mathrm{d}\omega =$ $\int_0^{+\infty}\frac{\sin(-u)}{u}\mathrm{d}u = -\frac{\pi}{2}$ ；当 $t > 0$ 时读者自行计算.所以

$$
f (t) = \frac {1}{2} + \frac {1}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega t}{\omega} \mathrm{d} \omega = \left\{ \begin{array}{l l} \frac {1}{2} + \frac {1}{\pi} \left(- \frac {\pi}{2}\right) = 0, & t <   0 \\ \frac {1}{2} + \frac {1}{\pi} \times \frac {\pi}{2} = 1, & t > 0 \end{array} \right.
$$

这就表明 $\frac{1}{\mathrm{j}\omega} +\pi \delta (\omega)$ 的傅氏逆变换为 $f(t) = u(t)$ 因此， $u(t)$ 和 $\frac{1}{\mathrm{j}\omega} +\pi \delta (\omega)$ 构成了一个傅氏变换对，所以，单位阶跃函数 $u(t)$ 的积分表达式可写为

$$
u (t) = \frac {1}{2} + \frac {1}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega t}{\omega} \mathrm{d} \omega \quad (t \neq 0)
$$

例5-10 求正弦函数 $f(t) = \sin \omega_0 t$ 的傅氏变换.

解

$$
\begin{array}{r l} F (\omega) & = \mathcal {F} [ f (t) ] = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} \sin \omega_ {0} t \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \int_ {- \infty} ^ {+ \infty} \frac {\mathrm{e} ^ {\mathrm{j} \omega_ {0} t} - \mathrm{e} ^ {- \mathrm{j} \omega_ {0} t}}{2 \mathrm{j}} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \frac {1}{2 \mathrm{j}} \int_ {- \infty} ^ {+ \infty} [ \mathrm{e} ^ {- \mathrm{j} (\omega - \omega_ {0}) t} - \mathrm{e} ^ {- \mathrm{j} (\omega + \omega_ {0}) t} ] \mathrm{d} t \\ & = \frac {1}{2 \mathrm{j}} [ 2 \pi \delta (\omega - \omega_ {0}) - 2 \pi \delta (\omega + \omega_ {0}) ] = \mathrm{j} \pi [ \delta (\omega + \omega_ {0}) - \delta (\omega - \omega_ {0}) ] \end{array}
$$

用同样的方法可求出余弦函数 $\cos \omega_0 t$ 的傅氏变换为 $\pi[\delta(\omega + \omega_0) + \delta(\omega - \omega_0)]$ .

通过上述讨论, 我们可以看出引进 $\delta$ 函数的重要性. 它使得在普通意义下的一些不存在的积分, 有了确定的数值; 而且利用 $\delta$ 函数及其傅氏变换可以很方便地得到工程技术上许多重要函数的傅氏变换; 并且使得许多变换的推导大大地简化. 因此, 本书介绍 $\delta$ 函数的目的主要是为了提供一个有用的数学工具, 而不是去追求它在数学上的严谨叙述或证明. 对 $\delta$ 函数理论的详尽内容感兴趣的读者可阅读有关的参考书.

例5-11 作单位脉冲函数 $\delta (t),\delta (t - t_0)$ 和1的频谱图.

解 由于 $\delta(t)$ 的傅氏变换为

$$
F (\omega) = \int_ {- \infty} ^ {+ \infty} \delta (t) \mathrm{e} ^ {- j \omega t} \mathrm{d} t = \mathrm{e} ^ {- j \omega t} = 1 \Rightarrow | F (\omega) | = 1
$$

$\delta(t)$ 和它的频谱图如图 5-12 所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/b52dbe822eef2db47170bd087683b39a7efb741721ef014aa53ed565278f1ca1.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/924ed8850c77b309ae97b633b3853c3c387337c02e46d17d317ab60850f1d467.jpg)



图5-12


同样由 $\delta (t - t_0)$ 的傅氏变换可求得其频谱函数

$$
F (\omega) = \int_ {- \infty} ^ {+ \infty} \delta (t - t _ {0}) \mathrm{e} ^ {- i \omega t} \mathrm{d} t = \mathrm{e} ^ {- i \omega t _ {0}} \Rightarrow | F (\omega) | = 1
$$

所以 $\delta(t-t_{0})$ 和它的频谱图如图 5-13 所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/53a4a51cb7accd9c7efb5e9d7f87dde9be5e6f7cd0772df070540fd98fda946b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/ad94e6d73fb25829a1d91e247ca05399b778fca906d328edd8e346e3fc783fb9.jpg)



图5-13


当 $f(t) = 1$ 时， $F(\omega) = 2\pi \delta (\omega)$ ，其图像与其频谱图如图5-14所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/8733e6a978e2b004c92c3ce95d48ce13fdbac8cb13217f58ba487cb9859b6df8.jpg)



图5-14


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/f655c8ee1efda863713be38fe9666898d5007fe826ea4d9db86ce05361578eb0.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/bc347711f372ca95ede08170c94bbe3b8c31536f40d418b4a73467c31b8a73fe.jpg)


为便于记忆和查找，把几个较为典型的傅氏变换列在表5-1中.在物理学和工程技术中，将会出现很多非周期函数，它们的频谱求法，这里不可能一一列举.我们将经常遇到的一些函数及其傅氏变换(或频谱)列于附录I中，以备读者查用.


表5-1


<table><tr><td>象原函数 <eq>f(t)</eq></td><td>象函数 <eq>F(\omega)</eq></td></tr><tr><td><eq>\delta(t)</eq></td><td>1</td></tr><tr><td><eq>\delta(t - t_0)</eq></td><td><eq>e^{-j\omega t_0}</eq></td></tr><tr><td><eq>u(t)</eq></td><td><eq>\frac{1}{j\omega} + \pi\delta(\omega)</eq></td></tr><tr><td>1</td><td><eq>2\pi\delta(\omega)</eq></td></tr><tr><td><eq>e^{j\omega_0t}</eq></td><td><eq>2\pi\delta(\omega - \omega_0)</eq></td></tr></table>

## § 5.4 傅氏变换的性质

首先我们假定在后面介绍的性质中凡是需要求傅氏变换的函数都满足傅氏积分定理中的条件，在证明这些性质时，也不再重述这些条件.

## 1. 线性性质

设 $F_{1}(\omega) = \mathcal{F}[f_{1}(t)], F_{2}(\omega) = \mathcal{F}[f_{2}(t)], a, b$ 是常数，则

$$
\mathcal {F} \left[ a f _ {1} (t) + b f _ {2} (t) \right] = a F _ {1} (\omega) + b F _ {2} (\omega)\tag{5-14}
$$

此性质表明了函数线性组合的傅氏变换等于函数傅氏变换的线性组合. 同样, 傅氏逆变换亦具有类似的线性性质, 即

$$
\mathcal {F} ^ {- 1} \left[ a F _ {1} (\omega) + b F _ {2} (\omega) \right] = a f _ {1} (t) + b f _ {2} (t)\tag{5 - 15}
$$

它们的证明只需根据定义就可推出.

## 2. 位移性质

$$
\mathcal {F} [ f (t \pm t _ {0}) ] = \mathrm{e} ^ {\pm \mathrm{j} \omega t _ {0}} \mathcal {F} [ f (t) ]\tag{5 - 16}
$$

此性质表明时间函数 $f(t)$ 沿 $t$ 轴向左或向右位移 $t_0$ 的傅氏变换等于 $f(t)$ 的傅氏变换乘以因子 $\mathrm{e}^{+\mathrm{j}\omega t_0}$ 或 $\mathrm{e}^{-\mathrm{j}\omega t_0}$ . 其物理意义是当一个函数（或信号）沿时间轴移动后，它的各频率成分的大小不变而相位发生了变化.

证明 由傅氏变换的定义, 可知

$$
\begin{array}{r l} \mathcal {F} [ f (t \pm t _ {0}) ] & = \int_ {- \infty} ^ {+ \infty} f (t \pm t _ {0}) \mathrm{e} ^ {- \mathrm{j} u t} \mathrm{d} t \xlongequal {\text {令} u = t \pm t _ {0}} \int_ {- \infty} ^ {+ \infty} f (u) \mathrm{e} ^ {- \mathrm{j} u (u + t _ {0})} \mathrm{d} u \\ & = \mathrm{e} ^ {\pm \mathrm{j} u t _ {0}} \int_ {- \infty} ^ {+ \infty} f (u) \mathrm{e} ^ {- \mathrm{j} u u} \mathrm{d} u \\ & = \mathrm{e} ^ {\pm \mathrm{j} u t _ {0}} \mathcal {F} [ f (t) ] \end{array}
$$

同样，傅氏逆变换亦具有类似的位移性质，即

$$
\mathcal {F} ^ {- 1} \left[ F (\omega \pm \omega_ {0}) \right] = f (t) \mathrm{e} ^ {\mp \mathrm{j} \omega_ {0} t}\tag{5 - 17}
$$

它表明频谱函数 $F(\omega)$ 沿 $\omega$ 轴向右或向左位移 $\omega_0$ 的傅氏逆变换等于原来的函数 $f(t)$ 乘以因子 $\mathrm{e}^{+\mathrm{j}\omega_0t}$ 或 $\mathrm{e}^{-\mathrm{j}\omega_0t}$ . 此性质在通信系统的频谱搬移技术中得到了应用.

例5-12 求矩形单脉冲 $f(t) = \left\{ \begin{array}{ll}E, & 0 < t < \tau \\ 0, & \text{其他} \end{array} \right.$ 的频谱函数.

解 方法一：根据傅氏变换的定义，有

$$
\begin{array}{r l} F (\omega) & = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \int_ {0} ^ {t} E \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = - \left. \frac {E}{\mathrm{j} \omega} \mathrm{e} ^ {- \mathrm{j} \omega t} \right| _ {0} ^ {t} \\ & = \frac {E}{\mathrm{j} \omega} (1 - \cos \omega \tau + \mathrm{j} \sin \omega \tau) \\ & = \frac {E}{\mathrm{j} \omega} \Big (2 \sin^ {2} \frac {\omega \tau}{2} + \mathrm{j} 2 \sin \frac {\omega \tau}{2} \cos \frac {\omega \tau}{2} \Big) \\ & = \frac {2 E}{\omega} \mathrm{e} ^ {- j \frac {\omega \tau}{2}} \sin \frac {\omega \tau}{2} \end{array}
$$

方法二:根据例 5-6 介绍的矩形单脉冲函数

$$
f _ {1} (t) = \left\{ \begin{array}{l l} E, & - \frac {\tau}{2} <   t <   \frac {\tau}{2}, \\ 0, & \text {其他} \end{array} \right.
$$

的频谱函数

$$
F _ {1} (\omega) = \frac {2 E}{\omega} \sin \frac {\omega \tau}{2}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/6d1ac3ce1003c3d763ce672a1251d141f0ca6edcf47c902ef964408724a05a04.jpg)


再由位移性质(图 5-15)，得


图5-15


$$
F (\omega) = \mathcal {F} [ f (t) ] = \mathcal {F} \Big [ f _ {1} \left(t - \frac {\tau}{2}\right) \Big ] = \mathrm{e} ^ {- \mathrm{j} \omega \frac {t}{2}} F _ {1} (\omega) = \frac {2 E}{\omega} \mathrm{e} ^ {- \mathrm{j} \frac {\pi}{2}} \sin \frac {\omega \tau}{2}
$$

且

$$
\mid F (\omega) \mid = \mid F _ {1} (\omega) \mid = 2 E \left| \frac {\sin \frac {\omega \tau}{2}}{\omega} \right|
$$

两种解法的结果一致，它们的频谱如图5-6所示.

例5-13 已知 $F(\omega) = \frac{1}{\beta + \mathrm{j}(\omega + \omega_0)}$ ( $\beta > 0, \omega_0$ 为常数), 求其傅氏逆变换 $f(t)$ .

解 由位移性质(5-17)式及例2结果得

$$
\begin{array}{r l} f (t) & = \mathcal {F} ^ {- 1} [ F (\omega) ] = \mathrm{e} ^ {- \mathrm{j} \omega_ {0} t} \cdot \mathcal {F} ^ {- 1} \left[ \frac {1}{\beta + \mathrm{j} \omega} \right] \\ & = \left\{ \begin{array}{l l} 0, & t <   0 \\ \mathrm{e} ^ {- (\beta + \mathrm{j} \omega_ {0}) t}, & t \geqslant 0 \end{array} \right. \end{array}
$$

3. 相似性质(又称尺度变换性质)

设 $F(\omega) = \mathcal{F}[f(t)], a$ 为非零常数，则

$$
\mathcal {F} [ f (a t) ] = \frac {1}{| a |} F \left(\frac {\omega}{a}\right)\tag{5-18}
$$

证明 $\mathcal{F}[f(at)] = \int_{-\infty}^{+\infty} f(at) e^{-i\omega t} dt$ ，令 $x = at$ ，则当 $a > 0$ 时，

$$
\mathcal {F} [ f (a t) ] = \frac {1}{a} \int_ {- \infty} ^ {+ \infty} f (x) \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{a} x} \mathrm{d} x = \frac {1}{a} F \left(\frac {\omega}{a}\right)
$$

当 $a < 0$ 时，

$$
\mathcal {F} [ f (a t) ] = \frac {1}{a} \int_ {+ \infty} ^ {- \infty} f (x) \mathrm{e} ^ {- \mathrm{i} \frac {\omega}{a} x} \mathrm{d} x = - \frac {1}{a} F \left(\frac {\omega}{a}\right)
$$

综合上述两种情况得

$$
\mathcal {F} [ f (a t) ] = \frac {1}{| a |} F \left(\frac {\omega}{a}\right)
$$

此性质的物理意义是若函数(或信号)被压缩 $(a>1)$ ，则其频谱被扩展；反之，若函数被扩展 $(a<1)$ ，则其频谱被压缩。

例5-14 已知抽样信号 $f(t) = \frac{\sin 2t}{t}$ 的频谱为

$$
F (\omega) = \left\{ \begin{array}{l l} \pi , & | \omega | \leqslant 2 \\ 0, & | \omega | > 2 \end{array} \right.
$$

求 $f\left(\frac{t}{2}\right)$ 的频谱 $H(\omega)$ .

解 由相似性质(5-18)式可得

$$
H (\omega) = \mathcal {F} \left[ f \left(\frac {t}{2}\right) \right] = 2 F (2 \omega) = \left\{ \begin{array}{l l} 2 \pi , & | \omega | \leqslant 1 \\ 0, & | \omega | > 1 \end{array} \right.
$$

从图5-16可以看出，由 $f(t)$ 扩展后的信号 $f\left(\frac{t}{2}\right)$ 变得平缓，频率变低，即频率范围由原来的 $|\omega| < 2$ 变为 $|\omega| < 1$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/4345f714ad717e2e8d31cb7d35ae109a4e4523f28ddb8fcbc735ae058679b1be.jpg)



图5-16


## 4. 微分性质

如果 $f(t)$ 在 $(-\infty, +\infty)$ 连续或只有有限个可去间断点，且当 $|t| \to +\infty$ 时， $f(t) \to 0$ ，即 $\lim_{|t| \to +\infty} f(t) = 0$ ，则

$$
\mathcal {F} [ f ^ {\prime} (t) ] = \mathrm{j} \omega \mathcal {F} [ f (t) ]\tag{5 - 19}
$$

证明 由傅氏变换的定义,并利用分部积分可得

$$
\begin{array}{r l} \mathcal {F} [ f ^ {\prime} (t) ] & = \int_ {- \infty} ^ {+ \infty} f ^ {\prime} (t) e ^ {- j \omega t} d t \\ & = f (t) e ^ {- j \omega t} \Big | _ {- \infty} ^ {+ \infty} + j \omega \int_ {- \infty} ^ {+ \infty} f (t) e ^ {- j \omega t} d t \\ & = j \omega \mathcal {F} [ f (t) ] \end{array}
$$

它表明了一个函数的导数的傅氏变换等于这个函数的傅氏变换乘以因子 $j\omega$ 

推论 若 $f^{(k)}(t)$ ( $k=1,2,\cdots,n$ ) 在 $(-∞,+∞)$ 连续或只有有限个可去间断

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/ccadc46d1c9877e1221e42fb46a05daeec94730e26f5c8bd42e10ec59f860b10.jpg)


点，且 $\lim_{|t|\to+\infty}f^{(k)}(t)=0\quad(k=1,2,\cdots,n-1)$ ，则有

$$
\mathcal {F} [ f ^ {(n)} (t) ] = (\mathrm{j} \omega) ^ {n} \mathcal {F} [ f (t) ]\tag{5 - 20}
$$

证明只要反复运用(5-19)式即可. 同样, 我们还能得到象函数的导数公式. 设 $\mathcal{F}[f(t)] = F(\omega)$ , 则

$$
\frac {\mathrm{d}}{\mathrm{d} \omega} F (\omega) = \mathcal {F} [ - \mathrm{j} t f (t) ]
$$

一般地，有

$$
\frac {\mathrm{d} ^ {n}}{\mathrm{d} \omega^ {n}} F (\omega) = (- \mathrm{j}) ^ {n} \mathcal {F} [ t ^ {n} f (t) ]
$$

当 $f(t)$ 的傅氏变换已知时，上式可用来求 $t''f(t)$ 的傅氏变换.

例5-15 利用傅氏变换的性质，求 $\delta (t - t_0),\mathrm{e}^{-\mathrm{j}\omega_0t}$ 以及 $tu(t)$ 的傅氏变换.解

(1) $\mathcal{F}[\delta(t - t_0)] \stackrel{\text{位移性质}}{=} \mathrm{e}^{-\mathrm{j}\omega t_0} \mathcal{F}[\delta(t)] = \mathrm{e}^{-\mathrm{j}\omega t_0}$ 

(2) 由位移性质(5-17)式 $\mathcal{F}^{-1}[F(\omega \pm \omega_0)] = f(t)\mathrm{e}^{\mp j\omega_0t}$ ，得

$$
\mathcal {F} [ f (t) \mathrm{e} ^ {- \mathrm{j} \omega_ {0} t} ] = F (\omega + \omega_ {0})
$$

当 $f(t) = 1$ 时，

$$
F (\omega) = 2 \pi \delta (\omega)
$$

所以

$$
\mathcal {F} \left[ 1 \cdot e ^ {- i \omega_ {0} t} \right] = F (\omega + \omega_ {0}) = 2 \pi \delta (\omega + \omega_ {0})
$$

(3) 由象函数的导数公式 $\frac{\mathrm{d}}{\mathrm{d}\omega} F(\omega) = \mathcal{F}[-\mathrm{j}tf(t)] = -\mathrm{j}\mathcal{F}[tf(t)]$ ，得

$$
\mathcal {F} [ t f (t) ] = \mathrm{j} \frac {\mathrm{d}}{\mathrm{d} \omega} F (\omega)
$$

这里

$$
F (\omega) = \mathcal {F} [ u (t) ] = \frac {1}{\mathrm{j} \omega} + \pi \delta (\omega)
$$

因而 $\mathcal{F}[tu(t)] = \mathrm{j}\frac{\mathrm{d}}{\mathrm{d}\omega}\mathcal{F}[u(t)] = \mathrm{j}\frac{\mathrm{d}}{\mathrm{d}\omega}\left[\frac{1}{\mathrm{j}\omega} +\pi \delta (\omega)\right]$ ，即

$$
\mathcal {F} [ t u (t) ] = - \frac {1}{\omega^ {2}} + \mathrm{j} \pi \delta^ {\prime} (\omega)
$$

## 5. 积分性质

如果当 $t \to +\infty$ 时， $g(t) = \int_{-\infty}^{t} f(t) \mathrm{d}t \to 0$ ，即 $\lim_{|t| \to +\infty} g(t) = 0$ ，则

$$
\mathcal {F} \left[ \int_ {- \infty} ^ {t} f (t) \mathrm{d} t \right] = \frac {1}{\mathrm{j} \omega} \mathcal {F} [ f (t) ]\tag{5 - 21}
$$

证明 因为

$$
g ^ {\prime} (t) = \frac {\mathrm{d}}{\mathrm{d} t} \int_ {- \infty} ^ {t} f (t) \mathrm{d} t = f (t)
$$

所以

$$
\mathcal {F} \left[ \frac {\mathrm{d}}{\mathrm{d} t} \int_ {- \infty} ^ {t} f (t) \mathrm{d} t \right] = \mathcal {F} \left[ g ^ {\prime} (t) \right] = \mathcal {F} [ f (t) ]
$$

再根据上述微分性质

$$
\mathcal {F} \big [ g ^ {\prime} (t) \big ] = \mathrm{j} \omega \mathcal {F} \big [ g (t) \big ]
$$

故

$$
\mathcal {F} \left[ \int_ {- \infty} ^ {t} f (t) \mathrm{d} t \right] = \mathcal {F} [ g (t) ] = \frac {1}{\mathrm{j} \omega} \mathcal {F} [ g ^ {\prime} (t) ] = \frac {1}{\mathrm{j} \omega} \mathcal {F} [ f (t) ]
$$

它表明了一个函数积分后的傅氏变换等于这个函数的傅氏变换除以因子 $j\omega$ 

例5-16 已知 $f(t)$ 满足如下积分微分方程

$$
a f ^ {\prime} (t) + b f (t) + c \int_ {- \infty} ^ {t} f (t) \mathrm{d} t = y (t)
$$

设 $y(t)$ 已知，其中 $-\infty < t < +\infty, a, b, c$ 均为常数，求 $f(t)$ .

解 设 $\mathcal{F}[f(t)] = F(\omega)$ , $\mathcal{F}[y(t)] = Y(\omega)$ ，根据傅氏变换的微分性质和积分性质，在方程式两边取傅氏变换，可得

$$
a \mathrm{j} \omega F (\omega) + b F (\omega) + \frac {c}{\mathrm{j} \omega} F (\omega) = Y (\omega)
$$

整理可得

$$
F (\omega) = \frac {Y (\omega)}{b + j (a \omega - \frac {c}{\omega})}
$$

从而对上式两边取傅氏逆变换即可得 $f(t)$ 的表达式，写成积分形式如下：

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) e ^ {j \omega t} d \omega
$$

从此例我们可以发现,运用傅氏变换的线性性质、微分性质以及积分性质,能把线性常系数微分方程转化为代数方程,通过解代数方程与求傅氏逆变换,就可以得到此微分方程的解.

## 6. 乘积定理

若 $F_{1}(\omega) = \mathcal{F}[f_{1}(t)], F_{2}(\omega) = \mathcal{F}[f_{2}(t)]$ ，则

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} f _ {1} (t) f _ {2} (t) \mathrm{d} t & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \overline {{F _ {1} (\omega)}} F _ {2} (\omega) \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {1} (\omega) \overline {{F _ {2} (\omega)}} \mathrm{d} \omega \end{array}\tag{5 - 22}
$$

其中 $f_{1}(t), f_{2}(t)$ 均为 $t$ 的实函数，而 $\overline{F_1(\omega)}, \overline{F_2(\omega)}$ 分别为 $F_{1}(\omega), F_{2}(\omega)$ 的共轭函数.

证明

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} f _ {1} (t) f _ {2} (t) \mathrm{d} t & = \int_ {- \infty} ^ {+ \infty} f _ {1} (t) \left[ \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {2} (\omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \right] \mathrm{d} t \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {2} (\omega) \left[ \int_ {- \infty} ^ {+ \infty} f _ {1} (t) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} t \right] \mathrm{d} \omega \end{array}
$$

因为 $\mathrm{e}^{\mathrm{j}\omega t} = \overline{\mathrm{e}^{-\mathrm{j}\omega t}}$ ，而 $f_{1}(t)$ 是时间 $t$ 的实函数，所以

$$
f _ {1} (t) \mathrm{e} ^ {\mathrm{j} \omega t} = f _ {1} (t) \overline {{\mathrm{e} ^ {- \mathrm{j} \omega t}}} = \overline {{f _ {1} (t) \mathrm{e} ^ {- \mathrm{j} \omega t}}}
$$

故

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} f _ {1} (t) f _ {2} (t) \mathrm{d} t & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {2} (\omega) \left[ \int_ {- \infty} ^ {+ \infty} \overline {{f _ {1} (t) \mathrm{e} ^ {- \mathrm{j} \omega t}}} \mathrm{d} t \right] \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {2} (\omega) \left[ \overline {{\int_ {- \infty} ^ {+ \infty} f _ {1} (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t}} \right] \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \overline {{F _ {1} (\omega)}} F _ {2} (\omega) \mathrm{d} \omega \end{array}
$$

同理可得

$$
\int_ {- \infty} ^ {+ \infty} f _ {1} (t) f _ {2} (t) \mathrm{d} t = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F _ {1} (\omega) \overline {{{F _ {2} (\omega)}}} \mathrm{d} \omega
$$

7. 能量积分(帕塞瓦尔(Parseval)等式)

若 $F(\omega) = \mathcal{F}[f(t)]$ ，则有

$$
\int_ {- \infty} ^ {+ \infty} [ f (t) ] ^ {2} \mathrm{d} t = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} | F (\omega) | ^ {2} \mathrm{d} \omega\tag{5-23}
$$

证明 在(5-22)式中，令 $f_{1}(t) = f_{2}(t) = f(t)$ ，则

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} [ f (t) ] ^ {2} \mathrm{d} t & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\omega) \overline {{F (\omega)}} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} | F (\omega) | ^ {2} \mathrm{d} \omega = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} S (\omega) \mathrm{d} \omega \end{array}
$$

其中

$$
S (\omega) = \mid F (\omega) \mid^ {2}
$$

称为能量密度函数(或称能量谱密度). 它可以决定函数 $f(t)$ 的能量分布规律. 将它对所有频率积分就得到 $f(t)$ 的总能量

$$
\int_ {- \infty} ^ {+ \infty} | F (\omega) | ^ {2} \mathrm{d} \omega = \int_ {- \infty} ^ {+ \infty} S (\omega) \mathrm{d} \omega
$$

显然，能量密度函数 $S(\omega)$ 是 $\omega$ 的偶函数，即

利用能量积分还可以计算某些积分的数值.

例5-17 求 $\int_{-\infty}^{+\infty}\frac{\sin^2x}{x^2}\mathrm{d}x.$ 

解 方法一：利用

$$
F (\omega) = \mathcal {F} \left[ \frac {\sin t}{t} \right] = \left\{ \begin{array}{l l} \pi & | \omega | <   1 \\ 0 & | \omega | > 1 \end{array} \right.
$$

(查附录Ⅰ第6式或第23式)，所以

$$
\int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} x}{x ^ {2}} \mathrm{d} x = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} | F (\omega) | ^ {2} \mathrm{d} \omega = \frac {1}{2 \pi} \int_ {- 1} ^ {1} \pi^ {2} \mathrm{d} \omega = \pi
$$

方法二：设 $F(\omega) = \frac{\sin\omega}{\omega}$ ，则由例5-6知

$$
f (t) = \mathcal {F} ^ {- 1} [ F (\omega) ] = \left\{ \begin{array}{l l} \frac {1}{2} & | t | <   1 \\ 0 & | t | > 1 \end{array} \right.
$$

所以

$$
\int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} x}{x ^ {2}} \mathrm{d} x = \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} \omega}{\omega^ {2}} \mathrm{d} \omega = 2 \pi \int_ {- \infty} ^ {+ \infty} [ f (t) ] ^ {2} \mathrm{d} t = 2 \pi \int_ {- 1} ^ {1} \frac {1}{4} \mathrm{d} t = \pi
$$

从本例出发又可得

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {1 - \cos x}{x ^ {2}} \mathrm{d} x & = \int_ {- \infty} ^ {+ \infty} \frac {2 \sin^ {2} \frac {x}{2}}{x ^ {2}} \mathrm{d} x = \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} \frac {x}{2}}{\left(\frac {x}{2}\right) ^ {2}} \mathrm{d} \left(\frac {x}{2}\right) \\ & = \int_ {- \infty} ^ {+ \infty} \frac {\sin^ {2} t}{t ^ {2}} \mathrm{d} t = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} | F (\omega) | ^ {2} \mathrm{d} \omega = \pi \end{array}
$$

由此可知，当此类积分的被积函数为 $[f(x)]^2$ 时，取 $f(x)$ 为象原函数或象函数都可以求得积分的结果.

## § 5.5 卷积定理与相关函数

## 一、卷积定理

## 1. 卷积的概念

若已知函数 $f_{1}(t), f_{2}(t)$ ，则积分

$$
\int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau
$$

称为函数 $f_{1}(t)$ 与 $f_{2}(t)$ 的卷积，记为 $f_{1}(t)*f_{2}(t)$ ，即

$$
\int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau = f _ {1} (t) * f _ {2} (t)\tag{5-24}
$$

显然卷积满足交换律

$$
f _ {1} (t) * f _ {2} (t) = f _ {2} (t) * f _ {1} (t)
$$

因为 $f_{1}(t)*f_{2}(t) = \int_{-\infty}^{+\infty}f_{1}(\tau)f_{2}(t - \tau)\mathrm{d}\tau$ ，令 $u = t - \tau$ ，则

$$
f _ {1} (t) * f _ {2} (t) = \int_ {- \infty} ^ {+ \infty} f _ {2} (u) f _ {1} (t - u) \mathrm{d} u = f _ {2} (t) * f _ {1} (t)
$$

卷积还满足结合律

$$
f _ {1} (t) * \left[ f _ {2} (t) * f _ {3} (t) \right] = \left[ f _ {1} (t) * f _ {2} (t) \right] * f _ {3} (t)
$$

分配律

$$
f _ {1} (t) * \left[ f _ {2} (t) + f _ {3} (t) \right] = f _ {1} (t) * f _ {2} (t) + f _ {1} (t) * f _ {3} (t)
$$

证明由读者自行完成.

例5-18 若 $f_{1}(t) = \left\{ \begin{array}{ll}0, & t < 0\\ 1, & t\geqslant 0 \end{array} \right.,f_{2}(t) = \left\{ \begin{array}{ll}0, & t < 0\\ \mathrm{e}^{-t}, & t\geqslant 0 \end{array} \right.$ 求： $f_{1}(t)*f_{2}(t).$ 

解 按卷积的定义有

$$
f _ {1} (t) * f _ {2} (t) = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau
$$

为求上述积分, 只需找出使 $f_{1}(\tau) \cdot f_{2}(t - \tau) \neq 0$ 的 $\tau$ 区间即可. 下面介绍两种方法:

(1) 解不等式组法.

要使 $f_{1}(\tau)f_{2}(t - \tau)\neq 0$ ，即要求

$$
\left\{ \begin{array}{l l} {\tau \geqslant 0} \\ {t - \tau \geqslant 0} \end{array} \right. \text {即} \left\{ \begin{array}{l l} {\tau \geqslant 0} \\ {\tau \leqslant t} \end{array} \right.
$$

成立. 求得当 $t < 0$ 时, $\tau$ 无解; 当 $t \geqslant 0$ 时, $0 \leqslant \tau \leqslant t$ . 所以, 当 $t < 0$ 时, $f_{1}(t) * f_{2}(t) = 0$ ; 当 $t \geqslant 0$ 时,

$$
\begin{array}{r l} f _ {1} (t) * f _ {2} (t) & = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau = \int_ {0} ^ {t} 1 \times \mathrm{e} ^ {- (t - \tau)} \mathrm{d} \tau = \mathrm{e} ^ {- t} \int_ {0} ^ {t} \mathrm{e} ^ {\tau} \mathrm{d} \tau \\ & = \mathrm{e} ^ {- t} (\mathrm{e} ^ {t} - 1) = 1 - \mathrm{e} ^ {- t} \end{array}
$$

(2) 作图法.

图5-17中(a)和(b)分别表示 $f_{1}(\tau)$ 和 $f_{2}(t - \tau)$ 的图形，它们的乘积 $f_{1}(\tau)f_{2}(t - \tau)\neq 0$ 的区间，从图中可以看出，只有在 $t\geqslant 0$ 时才有，且为 $[0,t]$ ，所以

$$
f _ {1} (t) * f _ {2} (t) = \int_ {- \infty} ^ {\infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau = \int_ {0} ^ {t} 1 \times \mathrm{e} ^ {- (t - \tau)} \mathrm{d} \tau = 1 - \mathrm{e} ^ {- t}
$$

同样， $f_{2}(t)*f_{1}(t)$ 亦得到上述的结果.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/7347676104c8b7c7758fbd3ac211ee3e671414af3585a3bc559745fe2cc6c91b.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/1ad470dbc69da004ab2fbdcc55082223c4e4a39ef8f3348a054f4fe9c1330b2d.jpg)



(b)



图5-17



例5-19 求下列函数的卷积


$$
f (t) = t ^ {2} u (t), g (t) = \left\{ \begin{array}{l l} 1, & | t | \leqslant 1 \\ 0, & | t | > 1 \end{array} \right.
$$

解 按卷积的定义有

$$
\begin{array}{r l} f (t) * g (t) & = \int_ {- \infty} ^ {+ \infty} f (\tau) g (t - \tau) \mathrm{d} \tau \\ & = \int_ {- \infty} ^ {+ \infty} g (\tau) f (t - \tau) \mathrm{d} \tau \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/c2039f24a0a68444ca54128f3da40705ddbe4f41962cfe4a546cfd41893fc708.jpg)



图5-18


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/9353407bc7e743cf2cc90a2b5cd0b6df97e6944cc5be8879b628a25b92c047a1.jpg)


由图5-18可知，当 $t < -1$ 时，

$$
f (t) * g (t) = 0
$$

当 $-1 \leqslant t \leqslant 1$ 时，

$$
f (t) * g (t) = \int_ {- 1} ^ {t} 1 \cdot (t - \tau) ^ {2} \mathrm{d} \tau = \frac {1}{3} (t + 1) ^ {3}
$$

当 $t > 1$ 时，

$$
f (t) * g (t) = \int_ {- 1} ^ {1} 1 * (t - \tau) ^ {2} \mathrm{d} \tau = \frac {1}{3} (6 t ^ {2} + 2)
$$

综合写出为

$$
f (t) * g (t) = \left\{ \begin{array}{c c} 0, & t <   - 1 \\ \frac {1}{3} (t + 1) ^ {3}, & - 1 \leqslant t \leqslant 1 \\ \frac {1}{3} (6 t ^ {2} + 2), & t > 1 \end{array} \right.
$$

卷积在傅氏分析的应用中，有着十分重要的作用，这是由下面的卷积定理所决定的。

2. 卷积定理

假定 $f_{1}(t), f_{2}(t)$ 都满足傅氏积分定理中的条件，且

则

或

$$
\begin{array}{r l} & {\mathcal {F} \big [ f _ {1} (t) \big ] = F _ {1} (\omega),   \mathcal {F} \big [ f _ {2} (t) \big ] = F _ {2} (\omega)} \\ & {\quad \mathcal {F} \big [ f _ {1} (t) * f _ {2} (t) \big ] = F _ {1} (\omega) \bullet F _ {2} (\omega)} \\ & {\quad \mathcal {F} ^ {- 1} \big [ F _ {1} (\omega) \bullet F _ {2} (\omega) \big ] = f _ {1} (t) * f _ {2} (t)} \end{array}\tag{5 - 25}
$$

证明

$$
\begin{array}{r l} \mathcal {F} [ f _ {1} (t) * f _ {2} (t) ] & = \int_ {- \infty} ^ {+ \infty} [ f _ {1} (t) * f _ {2} (t) ] e ^ {- j \omega t} d t \\ & = \int_ {- \infty} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) d \tau \right] e ^ {- j \omega t} d t \\ & = \int_ {- \infty} ^ {+ \infty} \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) e ^ {- j \omega \tau} f _ {2} (t - \tau) e ^ {- j \omega (t - \tau)} d \tau d t \\ & = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) e ^ {- j \omega \tau} \left[ \int_ {- \infty} ^ {+ \infty} f _ {2} (t - \tau) e ^ {- j \omega (t - \tau)} d t \right] d \tau \\ & = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) e ^ {- j \omega \tau} \left[ \int_ {- \infty} ^ {+ \infty} f _ {2} (t - \tau) e ^ {- j \omega (t - \tau)} d (t - \tau) \right] d \tau \\ & = F _ {1} (\omega) * F _ {2} (\omega) \end{array}
$$

这个性质表明，两个函数卷积的傅氏变换等于这两个函数傅氏变换的乘积.

同理可得

$$
\mathcal {F} \left[ f _ {1} (t) \cdot f _ {2} (t) \right] = \frac {1}{2 \pi} F _ {1} (\omega) * F _ {2} (\omega)\tag{5 - 26}
$$

即两个函数的乘积的傅氏变换等于这两个函数傅氏变换的卷积除以 $2\pi$ 

若 $f_{k}(t)$ ( $k=1,2,\cdots,n$ ) 满足傅氏积分定理中的条件，且 $\mathcal{F}[f_{k}(t)]=F_{k}(\omega)$ ，则

$$
\mathcal {F} \left[ f _ {1} (t) \cdot f _ {2} (t) \cdot \dots \cdot f _ {n} (t) \right] = \frac {1}{(2 \pi) ^ {n - 1}} \left[ F _ {1} (\omega) * F _ {2} (\omega) * \dots * F _ {n} (\omega) \right]
$$

从上面我们可以看出，卷积并不总是很容易计算的，但卷积定理提供了卷积计算的简便方法，即化卷积运算为乘积运算，而且也可以简化某些函数的傅氏变换求解。这就使得卷积在线性系统分析中成为特别有用的方法。

例5-20 求如下两函数的卷积

$$
f (t) = \frac {\sin a t}{\pi t}, g (t) = \frac {\sin b t}{\pi t}
$$

其中 $a > 0, b > 0$ .

解 设 $F(\omega) = \mathcal{F}[f(t)]$ ， $G(\omega) = \mathcal{F}[g(t)]$ ，由例5-7知

$$
F (\omega) = \left\{ \begin{array}{l l} 0, & | \omega | > a, \\ 1, & | \omega | \leqslant a, \end{array} \right. G (\omega) = \left\{ \begin{array}{l l} 0, & | \omega | > b \\ 1, & | \omega | \leqslant b \end{array} \right.
$$

因而有

$$
F (\omega) \cdot G (\omega) = \left\{ \begin{array}{l l} 0, & | \omega | > c \\ 1, & | \omega | \leqslant c \end{array} \right. (\text {其中} c = \min (a, b))
$$

由卷积定理得

$$
f (t) * g (t) = \mathcal {F} ^ {- 1} [ F (\omega) \cdot G (\omega) ] = \frac {\sin c t}{\pi t}
$$

例5-21 若 $f(t) = \cos \omega_0 t \cdot u(t)$ ，求 $\mathcal{F}[f(t)]$ 。

解 根据(5-26)式,有

$$
\mathcal {F} [ \cos \omega_ {0} t \cdot u (t) ] = \frac {1}{2 \pi} \mathcal {F} [ \cos \omega_ {0} t ] * \mathcal {F} [ u (t) ]
$$

而

$$
\mathcal {F} [ \cos \omega_ {0} t ] = \pi [ \delta (\omega - \omega_ {0}) + \delta (\omega + \omega_ {0}) ]
$$

$$
\mathcal {F} [ u (t) ] = \frac {1}{j \omega} + \pi \delta (\omega)
$$

由卷积定义可得

$$
\mathcal {F} [ f (t) ] = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \pi [ \delta (\omega_ {\mathrm{r}} - \omega_ {0}) + \delta (\omega_ {\mathrm{r}} + \omega_ {0}) ] \cdot \left[ \frac {1}{\mathrm{j} (\omega - \omega_ {\mathrm{r}})} + \pi \delta (\omega - \omega_ {\mathrm{r}}) \right] \mathrm{d} \omega_ {\mathrm{r}}
$$

由 $\delta$ 函数的筛选性可得

$$
\begin{array}{r l} \mathcal {F} [ f (t) ] & = \frac {1}{2} \Big [ \frac {1}{\mathrm{j} (\omega - \omega_ {0})} + \pi \delta (\omega - \omega_ {0}) + \frac {1}{\mathrm{j} (\omega + \omega_ {0})} + \pi \delta (\omega + \omega_ {0}) \Big ] \\ & = \frac {\mathrm{j} \omega}{\omega_ {0} ^ {2} - \omega^ {2}} + \frac {\pi}{2} [ \delta (\omega - \omega_ {0}) + \delta (\omega + \omega_ {0}) ] \end{array}
$$

接下来我们来考察上一节介绍的傅氏变换的积分性质，此性质成立的条件是 $\lim_{t\to +\infty}g(t) = 0\left(g(t) = \int_{-\infty}^{t}f(t)\mathrm{d}t\right)$ ，从而可以利用微分性质来证明.若 $\lim_{t\to +\infty}g(t)\neq 0$ 则不能用微分性质了，此时积分性质应修正为

$$
\mathcal {F} \left[ \int_ {- \infty} ^ {t} f (t) \mathrm{d} t \right] = \frac {1}{\mathrm{j} \omega} F (\omega) + \pi F (0) \delta (\omega)
$$

其中 $F(\omega) = \mathcal{F}[f(t)]$ ，下面利用卷积定理来证明此式.

例5-22 若 $F(\omega) = \mathcal{F}[f(t)]$ ，证明

$$
\mathcal {F} \left[ \int_ {- \infty} ^ {t} f (t) \mathrm{d} t \right] = \frac {1}{\mathrm{j} \omega} F (\omega) + \pi F (0) \delta (\omega)
$$

证明 由于

$$
f (t) * u (t) = \int_ {- \infty} ^ {+ \infty} f (\tau) u (t - \tau) \mathrm{d} \tau = \int_ {- \infty} ^ {t} f (\tau) \mathrm{d} \tau = \int_ {- \infty} ^ {t} f (t) \mathrm{d} t
$$

其中 $u(t)$ 为单位阶跃函数. 利用卷积定理(5-25)式, 有

$$
\begin{array}{r l} \mathcal {F} \left[ \int_ {- \infty} ^ {t} f (t) \mathrm{d} t \right] & = \mathcal {F} [ f (t) * u (t) ] = \mathcal {F} [ f (t) ] \cdot \mathcal {F} [ u (t) ] \\ & = F (\omega) \cdot \left(\frac {1}{j \omega} + \pi \delta (\omega)\right) \\ & = \frac {F (\omega)}{j \omega} + \pi F (\omega) \delta (\omega) \\ & = \frac {F (\omega)}{j \omega} + \pi F (0) \delta (\omega) \end{array}
$$

此结果表明，当 $\lim_{t\to +\infty}g(t) = 0$ 的条件不满足时，积分性质中应包括一个脉冲函数. 反过

来，当 $\lim_{t\to +\infty}g(t) = 0$ 时，即 $\int_{-\infty}^{\infty}f(t)\mathrm{d}t = 0.$ 由于我们假定 $f(t)$ 是绝对可积的，所以

$$
\begin{array}{r l}F (0)&= \lim _ {\omega \rightarrow 0} F (\omega) = \lim _ {w \rightarrow 0} \int_ {- \infty} ^ {\pi - w} f (t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t\\&= \int_ {- \infty} ^ {\pi - w} \lim _ {w \rightarrow 1} [ f (t) \mathrm{e} ^ {- j w t} ] \mathrm{d} t = \int_ {- \infty} ^ {\pi - w} f (t) \mathrm{d} t = 0\end{array}
$$

由此可见，当 $\lim_{t\to 0}g(t) = 0$ 时，就有 $F(0) = 0$ ，从而与前面的结果相一致.

## 二、相关函数

## 1. 相关函数的概念

相关函数分为互相关函数和自相关函数，若 $f_{1}(t)$ 和 $f_{2}(t)$ 是两个不同的函数，则积分

$$
\int_ {- \infty} ^ {+ \infty} f _ {1} (t) f _ {2} (t + \tau) \mathrm{d} t
$$

称为 $f_{2}(t)$ 对 $f_{1}(t)$ 的互相关函数，用记号 $R_{12}(\tau)$ 表示，即

$$
R _ {1 2} (\tau) = \int_ {- \infty} ^ {\infty} f _ {1} (t) f _ {2} (t + \tau) \mathrm{d} t\tag{5 - 27}
$$

同理 $f_{1}(t)$ 对 $f_{2}(t)$ 的互相关函数可表示为

$$
R _ {2 1} (\tau) = \int_ {- \infty} ^ {\tau + \infty} f _ {2} (t) f _ {1} (t + \tau) \mathrm{d} t\tag{5 - 28}
$$

当 $f_{1}(t) = f_{2}(t) = f(t)$ 时，上述积分变为

$$
R (\tau) = \int_ {- \infty} ^ {+ \infty} f (t) f (t + \tau) \mathrm{d} t\tag{5 - 29}
$$

称 $R(\tau)$ 为函数 $f(t)$ 的自相关函数（简称相关函数）.

可以证明自相关函数 $R(\tau)$ 是一个偶函数，即

$$
R (- \tau) = R (\tau)
$$

互相关函数有如下的性质：

$$
R _ {1 2} (- \tau) = R _ {2 1} (\tau)
$$

## 2. 相关函数与能量谱密度的关系

在乘积定理(5-22)式中，令 $f_{1}(t) = f(t), f_{2}(t) = f(t + \tau)$ 及 $F(\omega) = \mathcal{F}[f(t)]$ 再根据位移性质，可得

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} f (t) f (t + \tau) \mathrm{d} t & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \overline {{F (\omega)}} F (\omega) \mathrm{e} ^ {\mathrm{j} \omega \tau} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} | F (\omega) | ^ {2} \mathrm{e} ^ {\mathrm{j} \omega \tau} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} S (\omega) \mathrm{e} ^ {\mathrm{j} \omega \tau} \mathrm{d} \omega \end{array}
$$

即

$$
R (\tau) = \frac {1}{2 \pi} \int_ {- \infty} ^ {\infty} S (\omega) \mathrm{e} ^ {\mathrm{j} \omega \tau} \mathrm{d} \omega
$$

如果对 $R(\tau)$ 求傅氏变换，有

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} R (\tau) \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau & = \int_ {- \infty} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (t) f (t + \tau) \mathrm{d} t \right] \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau \\ & = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{j} \omega \tau} \left[ \int_ {- \infty} ^ {+ \infty} f (t + \tau) \mathrm{e} ^ {- \mathrm{j} \omega (t + \tau)} \mathrm{d} \tau \right] \mathrm{d} t \\ & = \int_ {- \infty} ^ {+ \infty} f (t) \mathrm{e} ^ {- \mathrm{j} \omega \tau} F (\omega) \mathrm{d} t \\ & = | F (\omega) | ^ {2} = S (\omega) \\ S (\omega) & = \int_ {- \infty} ^ {+ \infty} R (\tau) \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau \end{array}
$$

即

由此可见，自相关函数 $R(\tau)$ 和能量谱密度 $S(\omega)$ 构成了一个傅氏变换对：

$$
\left. \begin{array}{l} R (\tau) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} S (\omega) e ^ {i \omega \tau} d \omega \\ S (\omega) = \int_ {- \infty} ^ {+ \infty} R (\tau) e ^ {- i \omega \tau} d \tau \end{array} \right\}\tag{5 - 30}
$$

因为相关函数和能量谱密度都是偶函数，(5-30)式可写成三角函数的形式：

$$
\left. \begin{array}{l} R (\tau) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} S (\omega) \cos \omega \tau \mathrm{d} \omega \\ S (\omega) = \int_ {- \infty} ^ {+ \infty} R (\tau) \cos \omega \tau \mathrm{d} \tau \end{array} \right\}\tag{5 - 31}
$$

当 $\tau = 0$ 时，

$$
\begin{array}{r l} R (0) & = \int_ {- \infty} ^ {+ \infty} f (t) f (t + 0) \mathrm{d} t = \int_ {- \infty} ^ {+ \infty} [ f (t) ] ^ {2} \mathrm{d} t \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} S (\omega) \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} | F (\omega) | ^ {2} \mathrm{d} \omega \end{array}
$$

此即帕塞瓦尔 (Parseval) 等式.

若 $\mathcal{F}[f_1(t)] = F_1(\omega),\mathcal{F}[f_2(t)] = F_2(\omega)$ ，根据乘积定理及位移性质可得

$$
R _ {1 2} (\tau) = \int_ {- \infty} ^ {+ \infty} f _ {1} (t) f _ {2} (t + \tau) d t = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \overline {{{F _ {1} (\omega)}}} F _ {2} (\omega) e ^ {j \omega \tau} d \omega
$$

令

$$
S _ {1 2} (\omega) = \overline {{{F _ {1} (\omega)}}} F _ {2} (\omega)
$$

称 $S_{12}(\omega)$ 为互能量谱密度. 同理可得互能量谱密度和互相关函数亦构成傅氏变换对：

$$
\left. \begin{array}{l} R _ {1 2} (\tau) = \frac {1}{2 \pi} \int_ {- \tau} ^ {+ \infty} S _ {1 2} (\omega) \mathrm{e} ^ {\mathrm{j} \omega \tau} \mathrm{d} \omega \\ S _ {1 2} (\omega) = \int_ {- \infty} ^ {+ \infty} R _ {1 2} (\tau) \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau \end{array} \right\}\tag{5 - 32}
$$

易知互能量谱密度有如下的性质： $S_{21}(\omega)=\overline{S_{12}(\omega)}$ 

例5-23 求指数衰减函数 $f(t) = \left\{ \begin{array}{l} 0, t < 0 \\ \mathrm{e}^{-\beta t}, t \geqslant 0 \end{array} (\beta > 0) \right.$ 的自相关函数和能量谱密度.

解 为求自相关函数

$$
R (\tau) = \int_ {- \infty} ^ {+ \infty} f (t) f (t + \tau) \mathrm{d} t
$$

的积分值,我们用作图法来求 $f(t)f(t+\tau)\neq0$ 的区间.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/bccf4e0a87b5b0b41cf486b35c1930c02792a214cde5e9a072e88fee1e00e72c.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/4c615d1d561c2646bdf09bad0fb7b07862c5cce2b229360896cee673462041e4.jpg)



(b) $\tau < 0$



图5-19


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/a7e64ceb-5b03-4a58-9022-02649a97dc5d/0f1813963faa9dba7471f4e504a80405f59a654893b90a4b25a854fb1ed2c8de.jpg)



(c) $\tau > 0$


从图5-19可以看出：当 $\tau > 0$ 时， $f(t)f(t + \tau) \neq 0$ 的区间为 $t \in [0, +\infty)$ ，所以

$$
\begin{array}{r l} R (\tau) & = \int_ {- \infty} ^ {+ \infty} f (t) f (t + \tau) \mathrm{d} t = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- \beta t} \mathrm{e} ^ {- \beta (t + \tau)} \mathrm{d} t \\ & = \frac {\mathrm{e} ^ {- \beta \tau}}{- 2 \beta} \mathrm{e} ^ {- 2 \beta t} \left| _ {t = 0} ^ {+ \infty} = \frac {\mathrm{e} ^ {- \beta \tau}}{2 \beta} \right. \end{array}
$$

当 $\tau < 0$ 时， $f(t)f(t + \tau) \neq 0$ 的区间为 $t \in [-\tau, +\infty)$ ，所以

$$
\begin{array}{r l} R (\tau) & = \int_ {- \infty} ^ {+ \infty} f (t) f (t + \tau) \mathrm{d} t = \int_ {- \tau} ^ {+ \infty} \mathrm{e} ^ {- \beta t} \mathrm{e} ^ {- \beta (t + \tau)} \mathrm{d} t \\ & = \frac {\mathrm{e} ^ {- \beta \tau}}{- 2 \beta} \mathrm{e} ^ {- 2 \beta t} \Big | _ {t = - \tau} ^ {+ \infty} = \frac {\mathrm{e} ^ {\beta t}}{2 \beta} \end{array}
$$

综合上述两种情况，当 $-\infty < \tau < +\infty$ 时，自相关函数为

$$
R (\tau) = \frac {1}{2 \beta} \mathrm{e} ^ {- \beta \tau}
$$

将 $R(\tau)$ 代入(5-30)式，即得能量谱密度为

$$
\begin{array}{r l} S (\omega) & = \int_ {- \infty} ^ {+ \infty} R (\tau) \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau = \int_ {- \infty} ^ {+ \infty} \frac {1}{2 \beta} \mathrm{e} ^ {- \beta | \tau |} \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau \\ & = \frac {1}{\beta} \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- \beta \tau} \cos \omega \tau \mathrm{d} \tau = \frac {1}{\beta} \cdot \frac {\beta}{\beta^ {2} + \omega^ {2}} \\ & = \frac {1}{\beta^ {2} + \omega^ {2}} \end{array}
$$

从此例可知，由函数 $f(t)$ 直接求相关函数 $R(\tau)$ ，要确定积分的上、下限，有时为了避免这种麻烦，可以先求出 $f(t)$ 的傅氏变换 $F(\omega)$ ，再根据

$$
S (\omega) = | F (\omega) | ^ {2}, R (\tau) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} S (\omega) e ^ {j \omega \tau} d \omega
$$

来求,结果是一样的.

## 小结

本章从周期函数的傅氏级数出发，导出非周期函数的傅氏积分公式，并由此得到傅氏变换，进而讨论了傅氏变换的一些基本性质和应用。
去逼近(或代替)复杂函数；从变换角度看，它建立了周期函数与序列之间的对应关系；从物理意义上看，它将信号分解为一系列简谐波的复合，从而建立了频谱理论.

傅氏变换是傅氏级数由周期函数向非周期函数的演变，它通过特定形式的积分建立了函数之间的对应关系，一方面它仍然具有明确的物理含义；另一方面，它成为一种非常有用的数学工具。因此，它既能从频谱的角度来描述函数（或信号）的特征，又能简化运算，方便问题的求解。傅里叶变换一般要求函数绝对可积，但在引入了 $\delta$ 函数并提出了广义傅氏积分的概念后，放宽了对函数的要求。

傅里叶分析方法不仅应用于电力工程、通信和控制领域中，而且在其他许多有关数学、物理和工程技术领域中得到广泛而普遍的应用。

## 习题五

1. 试证：若 $f(t)$ 满足傅氏积分定理的条件，则有

$$
f (t) = \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t d \omega + \int_ {0} ^ {+ \infty} b (\omega) \sin \omega t d \omega
$$

其中

$$
a (\omega) = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} f (\tau) \cos \omega \tau d \tau
$$

$$
b (\omega) = \frac {1}{\pi} \int_ {- \infty} ^ {+ \infty} f (\tau) \sin \omega \tau d \tau
$$

2. 试证：若 $f(t)$ 满足傅氏积分定理的条件，当 $f(t)$ 为奇函数时，则有

$$
f (t) = \int_ {0} ^ {+ \infty} b (\omega) \sin \omega t d \omega
$$

其中

$$
b (\omega) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} f (\tau) \sin \omega \tau \mathrm{d} \tau
$$

当 $f(t)$ 为偶函数时，则有

$$
f (t) = \int_ {0} ^ {+ \infty} a (\omega) \cos \omega t d \omega
$$

其中

$$
a (\omega) = \frac {2}{\pi} \int_ {0} ^ {\infty} f (\tau) \cos \omega \tau d \tau
$$

3. 在题2中，设 $f(t) = \begin{cases} 0, & |t| > 1 \\ 1, & |t| \leqslant 1 \end{cases}$ ，试算出 $a(\omega)$ ，并推证

$$
\int_ {0} ^ {+ \infty} \frac {\sin \omega \cdot \cos \omega t}{\omega} d \omega = \left\{ \begin{array}{l l} \frac {\pi}{2}, & | t | <   1 \\ \frac {\pi}{4}, & | t | = 1 \\ 0, & | t | > 1 \end{array} \right.
$$

4. 求图示三角形周期波的指数形式的傅氏级数.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/7fc70fa09c091777070e80a3886232c53024f113b59d5d00ce9be15b30ab89c3.jpg)



第4题图


5. 图示的周期信号为整流后的正弦波，求 $T = 1$ 时正弦波的指数形式的傅氏级数.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/0d2d3c711b54dc078068de80a4fc3d7029217200ba672be6e8584aba17445102.jpg)



第5题图


6. 求下列函数的傅氏变换：

(1) $f(t)=\left\{\begin{aligned}A,&\quad0\leqslant t\leqslant\tau\\ 0,&\quad 其他\end{aligned}\right.$ 

$$
f (t) = \left\{ \begin{array}{l l} 0, & t <   0 \\ \frac {A}{T} t, & 0 \leqslant t <   T \\ 0, & t > T \end{array} \right.
$$

7. 求下列函数的傅氏积分：
(1) $f(t)=\left\{\begin{aligned}1-t^{2}, & t^{2}<1\\ 0, & t^{2}\geqslant1\end{aligned}\right.$ (2) $f(t)=\left\{\begin{aligned}0, & t<0\\ \mathrm{e}^{-t}\sin 2t, & t\geqslant0\end{aligned}\right.$ (3) $f(t)=\left\{\begin{aligned}0, & |t|>2\\ 1, & |t|<2\end{aligned}\right.$ (4) $f(t)=\left\{\begin{aligned}e^{t}, & t\leqslant0\\ 0, & t>0\end{aligned}\right.$ 

8. 求下列函数 $f(t)$ 的傅氏变换，并推证下列积分结果：

(1) $f(t) = \mathrm{e}^{-\beta |t|} (\beta > 0)$ 证明： $\int_{0}^{+\infty} \frac{\cos \omega t}{\beta^2 + \omega^2} \, \mathrm{d}\omega = \frac{\pi}{2\beta} \mathrm{e}^{-\beta |t|}$ 

(2) $f(t)=\mathrm{e}^{-\beta|t}\cos t$ ，证明： $\int_{0}^{\infty}\frac{\omega^{2}+2}{\omega^{4}+4}\cos\omega t\mathrm{d}\omega=\frac{\pi}{2}\mathrm{e}^{-|t}\cos t$ 

(3) $f(t) = \left\{ \begin{array}{ll}\sin t, & |t|\leqslant \pi \\ 0, & |t| > \pi \end{array} \right.$ ，证明：

$$
\int_ {0} ^ {\infty} \frac {\sin \omega \pi \sin \omega t}{1 - \omega^ {2}} \mathrm{d} \omega = \left\{ \begin{array}{c c} \frac {\pi}{2} \sin t, & | t | \leqslant \pi \\ 0, & | t | > \pi \end{array} \right.
$$

9. 求下列函数的傅氏变换：

(1) $f(t) = \cos t\sin t$ (2) $f(t) = \sin^3 t$ (3) $f(t) = \sin (5t + \frac{\pi}{3})$ 

10. 求函数 $\operatorname{sgn} t = \frac{t}{|t|} = \begin{cases} -1, & t < 0 \\ 1, & t > 0 \end{cases}$ 的傅氏变换，此函数称符号函数（又称正负号函数）（提示：可以利用 $\operatorname{sgn} t = u(t) - u(-t)$ 求解）.

11. 求函数 $f(t) = \frac{1}{2} [\delta (t + a) + \delta (t - a) + \delta (t + \frac{a}{2}) + \delta (t - \frac{a}{2})]$ 的傅氏变换.

12. 已知下列函数为某函数的傅氏变换，求其象原函数 $f(t)$ :

(1) $F(\omega) = \frac{\sin\omega}{\omega}$ 

(2) $F(\omega)=\pi[\delta(\omega+\omega_{0})+\delta(\omega-\omega_{0})]$ 

13. 证明 $\delta$ 函数是偶函数，即 $\delta(t) = \delta(-t)$ .

14. 证明：若 $\vec{\mathcal{F}}[\mathrm{e}^{\mathrm{j}\varphi(t)}] = F(\omega)$ ，其中 $\varphi(t)$ 为一实函数，则

$$
\mathcal {F} [ \cos \varphi (t) ] = \frac {1}{2} [ F (\omega) + \overline {{F (- \omega)}} ]
$$

$$
\mathcal {F} [ \sin \varphi (t) ] = \frac {1}{2 j} [ F (\omega) - \overline {{F (- \omega)}} ]
$$

其中 $\overline{F(-\omega)}$ 为 $F(-\omega)$ 的共轭函数.

15. 分别作出第4题、第5题中周期函数的频谱图.

16. 求如图所示的三角形脉冲的频谱函数.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/1cfd00c37e50ee7d938a470de5a2c6e2dff390c668fdb8f19a7daa5b6e3a7bdc.jpg)



第16题图


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/244f6cb0991ffc8e9c5b1843f225513fc6ebec97ce4b90f6b21c9771b6043e15.jpg)



第17题图


17. 求作如图所示的锯齿形波的频谱图.

18. 若 $F(\omega) = \mathcal{F}[f(t)]$ ，证明（对称性质）

$$
f(\pm\omega) = \frac {1}{2 \pi} \int_ {- \infty} ^ {\infty} F (\mp t) \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t
$$

即

$$
\mathcal {F} [ F(\mp t) ] = 2 \pi f (\pm \omega)
$$

19. 若 $F(\omega) = \mathcal{F}[f(t)]$ ，证明（翻转性质）：

$$
F (- \omega) = \mathcal {F} [ f (- t) ]
$$

20. 若 $\mathcal{F}[f(t)] = F(\omega)$ ，证明：

$$
\mathcal {F} [ f (t) \cos \omega_ {0} t ] = \frac {1}{2} [ F (\omega - \omega_ {0}) + F (\omega + \omega_ {0}) ]
$$

$$
\mathcal {F} [ f (t) \sin \omega_ {0} t ] = \frac {1}{2 j} [ F (\omega - \omega_ {0}) - F (\omega + \omega_ {0}) ]
$$

21. 若 $\mathcal{F}[f(t)] = F(\omega)$ ，证明：

$$
\mathcal {F} [ f (a t - t _ {0}) ] = \frac {1}{| a |} F \left(\frac {\omega}{a}\right) \mathrm{e} ^ {- \mathrm{j} \frac {\omega}{a} t _ {0}}
$$

其中 a 为非零常数， $t_{0}>0$ .

22. 已知 $\mathcal{F}[f(t)] = F(\omega)$ ，利用傅氏变换的性质求下列函数的傅氏变换：  
(1) $tf(2t)$ (2) $(t - 2)f(t)$ (3) $(t - 2)f(-2t)$ (4) $tf'(t)$ (5) $f(1 - t)$ (6) $f(2t - 5)$ 

23. (1) 设 $\mathcal{F}[e^{-at}u(t)] = \frac{1}{a + j\omega}$ , 求 $\mathcal{F}[te^{-at}u(t)]$ .

(2) 证明： $\vec{r}[tu(t)] = j\pi\delta'(\omega) + \frac{1}{(j\omega)^{2}}.$ 

24. 利用能量积分 $\int_{-\infty}^{+\infty}\left[f(t)\right]^{2}dt=\frac{1}{2\pi}\int_{-\infty}^{+\infty}\left|F(\omega)\right|^{2}d\omega$ ，求下列积分的值：
(1) $\int_{-\infty}^{+\infty}\frac{1-\cos x}{x^{2}}dx$ (2) $\int_{-\infty}^{+\infty}\frac{\sin^{4}x}{x^{2}}dx$ (3) $\int_{-\infty}^{+\infty}\frac{1-\cos x}{(1+x^{2})^{2}}dx$ (4) $\int_{-\infty}^{+\infty}\frac{x^{2}}{(1+x^{2})^{2}}dx$ 

25. 证明下列各式：
(1) $a[f_{1}(t)*f_{2}(t)]=[af_{1}(t)]*[f_{2}(t)]=[f_{1}(t)]*[af_{2}(t)]$ (a为常数)
(2) $e^{at}[f_{1}(t)*f_{2}(t)]=[e^{at}f_{1}(t)]*[e^{at}f_{2}(t)]$ (a为常数)
(3) $\frac{\mathrm{d}}{\mathrm{d}t}[f_{1}(t)*f_{2}(t)]=\left[\frac{\mathrm{d}}{\mathrm{d}t}f_{1}(t)\right]*f_{2}(t)=f_{1}(t)*\left[\frac{\mathrm{d}}{\mathrm{d}t}f_{2}(t)\right]$ 

26. 若 $f_{1}(t) = \left\{ \begin{array}{ll} 0, & t < 0 \\ \mathrm{e}^{-t}, & t \geqslant 0 \end{array} \right.$ , $f_{2}(t) = \left\{ \begin{array}{ll} \sin t, & 0 \leqslant t \leqslant \frac{\pi}{2} \\ 0, & \text{其他} \end{array} \right.$ , 求 $f_{1}(t) * f_{2}(t)$ .

27. 若 $F_{1}(\omega) = \mathcal{F}[f_{1}(t)], F_{2}(\omega) = \mathcal{F}[f_{2}(t)]$ ，证明：

$$
\mathcal {F} \big [ f _ {1} (t) \bullet f _ {2} (t) \big ] = \frac {1}{2 \pi} F _ {1} (\omega) * F _ {2} (\omega)
$$

28. 利用 27 题的结果求下列函数的傅氏变换：
(1) $f(t)=\sin\omega_{0}t\cdot u(t)$ (2) $f(t)=\mathrm{e}^{-\beta t}\sin\omega_{0}t\cdot u(t)$ (3) $f(t)=\mathrm{e}^{-\beta t}\cos\omega_{0}t\cdot u(t)$ (4) $f(t)=\mathrm{e}^{\mathrm{j}\omega_{0}t}\cdot u(t)$ (5) $f(t)=\mathrm{e}^{\mathrm{j}\omega_{0}t}\cdot u(t-t_{0})$ (6) $f(t)=\mathrm{e}^{\mathrm{j}\omega_{0}t}\cdot t\cdot u(t)$ 

29. 已知某信号的相关函数 $R(\tau) = \frac{1}{4} \mathrm{e}^{-2\omega |\tau|}$ ，求它的能量谱密度 $S(\omega)$ .

30. 已知某波形的相关函数 $R(\tau) = \frac{1}{2}\cos \omega_0\tau (\omega_0$ 为常数），求这个波形的能量谱密度 $S(\omega)$ .

31. 若函数 $f_{1}(t) = \begin{cases} \frac{b}{a} t, & 0 \leqslant t \leqslant a \\ 0, & \text{其他} \end{cases}$ 与 $f_{2}(t) = \begin{cases} 1, & 0 \leqslant t \leqslant a \\ 0, & \text{其他} \end{cases}$ ，求 $f_{1}(t)$ 和 $f_{2}(t)$ 的互相关函数 $R_{12}(\tau)$ .

## 第六章 拉普拉斯变换

前一章介绍的傅氏变换在许多领域中发挥着重要的作用，特别是在信号处理领域，直到今天它仍然是最基本的分析和处理工具。可以说信号分析本质上就是傅氏分析即频谱分析。然而求傅氏变换的函数除了要求满足狄氏条件以外，还要在 $(- \infty, + \infty)$ 内满足绝对可积，但绝对可积的条件是比较强的，许多函数即使是很简单的函数（如单位阶跃函数、正弦、余弦函数以及线性函数等）都不满足这个条件；其次，可以进行傅氏变换的函数必须在整个数轴上有定义，但在物理、无线电技术等实际应用中，许多以时间 $t$ 作为自变量的函数往往在 $t < 0$ 时是无意义的或者是不需要考虑的，像这样的函数都不能取傅氏变换。由此可见，傅氏变换的应用范围受到相当大的限制。

对于任意一个函数 $\varphi(t)$ , 能否经过适当地改造使其在进行傅氏变换时能克服上述两个缺点呢? 这就使我们想到前面讲过的单位阶跃函数 $u(t)$ 和指数衰减函数 $\mathrm{e}^{-\beta t} (\beta > 0)$ 所具有的特点. 用前者乘 $\varphi(t)$ 可以使积分区间由 $(- \infty, + \infty)$ 变为 $[0, + \infty)$ , 用后者乘 $\varphi(t)$ 就有可能使其变得绝对可积. 因此, 为了克服傅氏变换的上述不足, 我们自然会想到用 $u(t) \mathrm{e}^{-\beta t} (\beta > 0)$ 来乘 $\varphi(t)$ , 即考察函数

$$
\varphi (t) u (t) \mathrm{e} ^ {- t t}, (\beta > 0)
$$

结果发现，只要 $\beta$ 选取适当，一般来说，这个函数的傅氏变换总是存在的。对函数 $\varphi(t)$ 进行先乘以 $u(t)\mathrm{e}^{-\beta t}(\beta >0)$ ，再取傅氏变换的运算，就产生了拉普拉斯(Laplace)变换。它是从19世纪末英国工程师赫维塞德(Heaviside)所发明的算子法发展而来的，而其数学根源则来自拉普拉斯。

## § 6.1 拉普拉斯变换的概念

## 一、拉普拉斯变换的定义

对函数 $\varphi (t)u(t)\mathrm{e}^{-\beta t}(\beta >0)$ 取傅氏变换，可得

$$
\begin{array}{r l} G _ {\beta} (\omega) & = \int_ {0} ^ {t} \varphi (t) u (t) \mathrm{e} ^ {- \beta t} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \int_ {0} ^ {t} f (t) \mathrm{e} ^ {- (\beta - \mathrm{j} \omega) t} \mathrm{d} t = \int_ {0} ^ {t} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \end{array}
$$

其中

$$
s = \beta + \mathrm{j} \omega , f (t) = \varphi (t) u (t)
$$

若再设

$$
F (s) = G _ {\beta} (\omega) = G _ {\beta} \left(\frac {s - \beta}{\mathrm{j}}\right)
$$

则得

$$
F (s) = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

由此式所确定的函数 $F(s)$ ，实际上是由 $f(t)$ 通过一种新的变换得来的，这种变换我们称为拉普拉斯变换（简称拉氏变换）.

定义6.1 设函数 $f(t)$ 是定义在 $[0, +\infty)$ 上的实值函数，如果对于复参数 $s = \beta + \mathrm{j}\omega$ ，积分

$$
\int_ {0} ^ {+ \cdot} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

在 $s$ 的某一域内收敛，则由此积分所确定的函数可写为

$$
F (s) = \int_ {0} ^ {+ \cdot} f (t) e ^ {- s t} d t\tag{6 - 1}
$$

我们称(6-1)式中的 $F(s)$ 是 $f(t)$ 的拉氏变换（或称为象函数）.记为

$$
F (s) = \mathscr {L} [ f (t) ],
$$

相应地称 $f(t)$ 为 $F(s)$ 的拉氏逆变换（或称为象原函数），记为

$$
f (t) = \mathscr {L} ^ {- 1} [ F (s) ]
$$

由(6-1)式可以看出， $f(t)(t\geqslant0)$ 的拉氏变换，实际上就是 $f(t)u(t)\mathrm{e}^{-\beta t}$ 的傅氏变换.因为

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- \beta t} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t \\ & = \int_ {- \infty} ^ {+ \infty} f (t) u (t) \mathrm{e} ^ {- \beta t} \mathrm{e} ^ {- \mathrm{j} \omega t} \mathrm{d} t = \mathcal {L} [ f (t) u (t) \mathrm{e} ^ {- \beta t} ] \end{array}
$$

例6-1 求出单位阶跃函数的拉氏变换.

解 根据拉氏变换的定义,有

$$
\mathcal {L} [ u (t) ] = \int_ {0} ^ {+ \infty} u (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- s t} \mathrm{d} t
$$

这个积分在 $\operatorname{Re}(s) > 0$ 时收敛，即

$$
\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- s t} \mathrm{d} t = - \frac {1}{s} \mathrm{e} ^ {- s t} \Big | _ {0} ^ {+ \infty} = \frac {1}{s}
$$

例6-2 求指数函数 $f(t) = \mathrm{e}^{kt}$ 的拉氏变换（ $k$ 为实数）.

解 根据(6-1)式,有

$$
\mathcal {L} [ f (t) ] = \int_ {0} ^ {+ \infty} e ^ {k t} e ^ {- s t} d t = \int_ {0} ^ {+ \infty} e ^ {- (s - k) t} d t
$$

这个积分在 $\operatorname{Re}(s) > k$ 时收敛，而且有

$$
\int_ {0} ^ {+ \infty} \mathrm{e} ^ {- (s - k) t} \mathrm{d} t = \frac {1}{s - k}
$$

所以

$$
\mathcal {L} \left[ e ^ {k t} \right] = \frac {1}{s - k}
$$

同理可求出 $\mathrm{e}^{\mathrm{j}\omega t}(\omega$ 为实数)的拉氏变换 $\mathcal{I}[\mathrm{e}^{\mathrm{j}\omega t}] = \frac{1}{s - \mathrm{j}\omega}$ .

## 二、拉氏变换的存在定理

讨论拉氏变换存在的条件实际上就是研究积分 $\int_0^{+\infty}f(t)\mathrm{e}^{-st}\mathrm{d}t$ 是否收敛或者在什么条件下收敛.对这个问题，我们可以由下面定理得到答案.

定理6.1 若函数 $f(t)$ 满足下列条件：

(1) 在 $t \geqslant 0$ 的任一有限区间上分段连续；

(2) 当 $t \to +\infty$ 时， $f(t)$ 的增长速度不超过某一指数函数，亦即存在常数 M > 0 及 $c \geqslant 0$ ，使得

$$
\mid f (t) \mid \leqslant M \mathrm{e} ^ {t} (0 \leqslant t <   + \infty)
$$

成立(满足此条件的函数,称它的增长是指数级的,c为它的增长指数),则 $f(t)$ 的拉氏变换

$$
F (s) = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

在半平面 $\operatorname{Re}(s) > c$ 上一定存在，并且 $F(s)$ 为解析函数.

定理的证明读者可以去查阅有关的参考书，这里我们分析一下如何去理解此定理。从条件2可以看出一个函数即使它的绝对值随着 $t$ 的增大而增大，但只要不比某个指数函数增长更快，拉氏变换就存在。物理学和工程技术中常见的函数大都能满足这两个条件，就连 $u(t)$ 、coskt、 $t^{m}$ 等不满足傅氏积分定理中绝对可积条件的函数都能满足拉氏变换存在定理条件2，如：

$|u(t)|\leqslant1\cdot e^{0t}$ ，此处M=1，c=0；

$\left|\cos kt\right| \leqslant 1 \cdot e^{0t}$ ，此处 M = 1, c = 0.

又由于 $\lim_{t\to -\infty}\frac{t^m}{e^t} = 0$ ，所以 $t$ 充分大以后，有 $t^m\leqslant e^t$ ，所以 $t^m$ 是 $M = 1$ ， $c = 1$ 的指数增长级函数.

由此可见，对于某些问题（如在线性系统分析中），拉氏变换的应用就更为广泛。要指出的是拉氏变换存在定理的条件是充分的。

例6-3 求正弦函数 $f(t) = \sin kt$ （ $k$ 为实数）的拉氏变换.

解 根据(6-1)式,有

$$
\begin{array}{r l} \mathcal {S} [ \sin k t ] & = \int_ {0} ^ {+ \infty} \sin k t \cdot e ^ {- s t} d t = \int_ {0} ^ {+ \infty} \frac {e ^ {i k t} - e ^ {- j k t}}{2 j} \cdot e ^ {- s t} d t \\ & = \frac {1}{2 j} \int_ {0} ^ {+ \infty} [ e ^ {(j k - s) t} - e ^ {- (j k + s) t} ] d t = \frac {1}{2 j} \left[ \frac {e ^ {(j k - s) t}}{j k - s} - \frac {e ^ {- (j k + s) t}}{- (j k + s)} \right] \Big | _ {0} ^ {+ \infty} \\ & = - \frac {1}{2 j} \left[ \frac {1}{j k - s} + \frac {1}{j k + s} \right] = \frac {k}{s ^ {2} + k ^ {2}} \end{array}
$$

上面积分结果成立的条件是 $\operatorname{Re}(s) > 0$ ，所以

$$
\mathcal {L} [ \sin k t ] = \frac {k}{s ^ {2} + k ^ {2}} (\operatorname{Re} (s) > 0)
$$

同理可得

$$
\mathcal {L} [ \cos k t ] = \frac {s}{s ^ {2} + k ^ {2}} (\operatorname{Re} (s) > 0)
$$

例6-4 求单位脉冲函数 $\delta(t)$ 的拉氏变换.

解 根据拉氏变换的定义式,并利用 $\delta$ 函数的筛选性

$$
\int_ {- \infty} ^ {+ \infty} f (t) \delta (t) \mathrm{d} t = f (0)
$$

有

$$
\begin{array}{r l} \mathcal {L} [ \delta (t) ] & = \int_ {0} ^ {+ \infty} \delta (t) e ^ {- s t} d t = \int_ {0 ^ {-}} ^ {+ \infty} \delta (t) e ^ {- s t} d t \\ & = \int_ {- \infty} ^ {+ \infty} \delta (t) e ^ {- s t} d t = e ^ {- s t} | _ {t = 0} = 1 \end{array}
$$

这里要说明的是，为了使脉冲函数 $\delta (t)$ 的拉氏变换可求，拉氏变换的定义应为

$$
\mathcal {S} [ f (t) ] = \int_ {0 ^ {-}} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

但为了书写方便，我们仍写成 $\mathcal{L}[f(t)] = \int_0^{1 / r}f(t)\mathrm{e}^{-n}\mathrm{d}t.$ 

例6-5 求函数 $f(t) = \mathrm{e}^{-at}\delta (t) - ae^{-at}u(t), (a > 0)$ 的拉氏变换.

解 根据(6-1)式,有

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {+ \infty} f (t) e ^ {- s t} d t = \int_ {0} ^ {+ \infty} [ e ^ {- a t} \delta (t) - a e ^ {- a t} u (t) ] e ^ {- s t} d t \\ & = \int_ {0} ^ {+ \infty} \delta (t) e ^ {- (s + a) t} d t - a \int_ {0} ^ {+ \infty} e ^ {- (s + a) t} d t \\ & = e ^ {- (s + a) t} \Big | _ {t = 0} + \frac {a}{s + a} e ^ {- (s - a) t} \Big | _ {0} ^ {+ \infty} \\ & = 1 - \frac {a}{s + a} = \frac {s}{s + a} \quad (\text {Re} (s) > - a) \end{array}
$$

一般地，以 $T$ 为周期的函数 $f(t)$ ，即 $f(t + T) = f(t) (t > 0)$ ，当 $f(t)$ 在一个周期上是分段连续时，有

$$
\mathcal {L} [ f (t) ] = \frac {1}{1 - \mathrm{e} ^ {- s T}} \int_ {0} ^ {T} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \quad (\operatorname{Re} (s) > 0)\tag{6 - 2}
$$

成立, 这就是周期函数的拉氏变换公式. 以下为其证明过程.

证明 由拉氏变换的定义,有

$$
\mathcal {L} [ f (t) ] = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {T} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t + \int_ {T} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

对上式右端第二个积分作变量代换 $t_1 = t - T$ ，考虑 $f(t)$ 的周期性，得

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \int_ {0} ^ {T} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t + \int_ {0} ^ {- \infty} f (t _ {!}) \mathrm{e} ^ {- s t _ {!}} \mathrm{e} ^ {- s T} \mathrm{d} t _ {!} \\ & = \int_ {0} ^ {T} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t + \mathrm{e} ^ {- s T} \mathcal {L} [ f (t) ] \end{array}
$$

从而证得

$$
\mathcal {L} [ f (t) ] = \frac {1}{1 - \mathrm{e} ^ {- s T}} \int_ {0} ^ {T} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

例6-6 求周期性三角波 $f(t) = \left\{ \begin{array}{ll} t, & 0 \leqslant t < b \\ 2b - t, & b \leqslant t < 2b \end{array} \right.$ ，且 $f(t + 2b) = f(t)$ （见图6-1）的拉氏变换.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/fd30e35968ac3905d2b6920b4987aa49cdcf246f96b6399f217aa6f7da608f71.jpg)



图6-1


解 由周期函数的拉氏变换公式, 得

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \frac {1}{1 - \mathrm{e} ^ {- 2 b s}} \int_ {0} ^ {2 b} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{1 - \mathrm{e} ^ {- 2 b s}} (1 - \mathrm{e} ^ {- b s}) ^ {2} \frac {1}{s ^ {2}} \\ & = \frac {1}{s ^ {2}} \frac {(1 - \mathrm{e} ^ {- b s}) ^ {2}}{(1 - \mathrm{e} ^ {- b s}) (1 + \mathrm{e} ^ {- b s})} = \frac {1}{s ^ {2}} \frac {(1 - \mathrm{e} ^ {- b s})}{(1 + \mathrm{e} ^ {- b s})} \\ & = \frac {1}{s ^ {2}} \tanh \frac {b s}{2} \end{array}
$$

前面所举例子都是从定义式出发来求函数的拉氏变换. 但在实际应用中, 有现成的拉氏变换表可查, 本书将工程实际中常遇到的一些函数及其拉氏变换列于附录Ⅱ中, 供读者查用.

例6-7 求 $\mathrm{e}^{-3t}\sin 5t$ 的拉氏变换.

解 根据附录Ⅱ中第21式，将 $a = 5, b = 3, c = 0$ 代入 $F(s)$ 的表达式中，有

$$
\mathcal {L} \left[ \mathrm{e} ^ {- 3 t} \sin 5 t \right] = \frac {5}{(s + 3) ^ {2} + 5 ^ {2}}
$$

例6-8 求 $\frac{1}{t}\sin^2 3t$ 的拉氏变换.

解 对于这种在附录Ⅱ中不能直接找到结果的函数的拉氏变换,应该先对函数作变换,看看能否化成在附录Ⅱ中能找到的函数形式.本例函数可进行如下运算:

$$
\frac {1}{t} \sin^ {2} 3 t = \frac {1}{2 t} (1 - \cos 6 t)
$$

由附录Ⅱ中第37式，取a=6，得

$$
\mathcal {L} \left[ \frac {1}{t} \sin^ {2} 3 t \right] = \mathcal {L} \left[ \frac {1}{2 t} (1 - \cos 6 t) \right] = \frac {1}{4} \ln \frac {s ^ {2} + 6 ^ {2}}{s ^ {2}} = \frac {1}{4} \ln \frac {s ^ {2} + 3 6}{s ^ {2}}
$$

显然，用查表求函数的拉氏变换要比按定义去做方便得多。如果能结合拉氏变换的一些性质，再使用查表的方法，就能更快地找到所求函数的拉氏变换。

## § 6.2 拉氏变换的性质

为了叙述方便,均假定所要求拉氏变换的函数都满足拉氏变换存在定理中的条件,并且把这些函数的增长指数都统一地取为 c. 在证明这些性质时,我们不再重述这些条件.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/4aecefda543b19f11c6b828d89136c128dd5c765d92ffe0d4b4b332a2473b322.jpg)


## 1. 线性性质

设 $a, b$ 是常数， $\mathcal{L}[f_1(t)] = F_1(s)$ ， $\mathcal{L}[f_2(t)] = F_2(s)$ ，则有

$$
\left. \begin{array}{l} \mathscr {L} [ a f _ {1} (t) + b f _ {2} (t) ] = a F _ {1} (s) + b F _ {2} (s) \\ \mathscr {L} ^ {- 1} [ a F _ {1} (s) + b F _ {2} (s) ] = a \mathscr {L} ^ {- 1} [ F _ {1} (s) ] + b \mathscr {L} ^ {- 1} [ F _ {2} (s) ] \end{array} \right\}\tag{6 - 3}
$$

这个性质表明函数线性组合的拉氏变换等于各函数拉氏变换的线性组合. 同理, 象函数线性组合的拉氏逆变换等于各象函数拉氏逆变换的线性组合.

如为了求 $\cos \omega t$ 的拉氏变换，可利用 $\mathcal{P}[\mathrm{e}^{\mathrm{j}\omega t}] = \frac{1}{s - \mathrm{j}\omega}$ 及 $\cos \omega t = \frac{1}{2} (\mathrm{e}^{\mathrm{j}\omega t} + \mathrm{e}^{-\mathrm{j}\omega t})$ 再结合线性性质，得

$$
\mathcal {L} [ \cos \omega t ] = \frac {1}{2} (\mathcal {L} [ e ^ {j \omega t} ] + \mathcal {L} [ e ^ {- j \omega t} ]) = \frac {1}{2} \left(\frac {1}{s - j \omega} + \frac {1}{s + j \omega}\right) = \frac {s}{s ^ {2} + \omega^ {2}}
$$

## 2. 相似性质

若 $\mathcal{L}[f(t)] = F(s)$ ，则对任一常数 $a > 0$ ，有

$$
\mathscr {L} [ f (a t) ] = \frac {1}{a} F \left(\frac {s}{a}\right)\tag{6 - 4}
$$

证明 $\mathcal{L}[f(at)] = \int_0^{+\infty}f(at)\mathrm{e}^{-at}\mathrm{d}t$ 

$$
\xlongequal {\text {令} x = a t} \frac {1}{a} \int_ {0} ^ {+ \infty} f (x) \mathrm{e} ^ {- \frac {s}{a} x} \mathrm{d} x = \frac {1}{a} F \left(\frac {s}{a}\right)
$$

## 3. 微分性质

若 $\mathcal{P}[f(t)] = F(s)$ ，则有

$$
\mathscr {L} [ f ^ {\prime} (t) ] = s F (s) - f (0)\tag{6 - 5}
$$

证明 由拉氏变换的定义及分部积分法，得

$$
\begin{array}{r l} \mathcal {L} [ f ^ {\prime} (t) ] & = \int_ {0} ^ {+ \infty} f ^ {\prime} (t) \mathrm{e} ^ {- s t} \mathrm{d} t = f (t) \mathrm{e} ^ {- s t} \Big | _ {0} ^ {+ \infty} + s \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = s \mathcal {L} [ f (t) ] - f (0) \quad (\mathrm{Re} (s) > c) \\ \mathcal {L} [ f ^ {\prime} (t) ] & = s \mathcal {L} [ f (t) ] - f (0) \end{array}
$$

所以

注意 $f(t)\mathrm{e}^{-st}\Big|_{0}^{+\infty} = -f(0)$ 成立的条件是 $\operatorname {Re}(s) > c$ ，否则积分结果不收敛，即不能求拉氏变换.将(6-5)式推广，有

$$
\mathcal {L} [ f ^ {(n)} (t) ] = s ^ {n} F (s) - s ^ {n - 1} f (0) - s ^ {n - 2} f ^ {\prime} (0) - \dots - f ^ {(n - 1)} (0) (\operatorname{Re} (s) > c)\tag{6 - 6}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/8dd1e5d1f0c30d885ab232fa847ae179ea38a499dd34abb0bf1910f3bf885b8f.jpg)


当初始值 $f(0) = f'(0) = \cdots = f^{(n-1)}(0) = 0$ 时，有

$$
\mathscr {L} \left[ f ^ {\prime} (t) \right] = s F (s), \mathscr {L} \left[ f ^ {\prime \prime} (t) \right] = s ^ {2} F (s), \dots , \mathscr {L} \left[ f ^ {(n)} (t) \right] = s ^ {n} F (s)\tag{6 - 7}
$$

前述性质是求一个函数的导数的拉氏变换, 即导数的象函数的公式. 此外, 还有象函数的导数公式:

若 $\mathcal{V}[f(t)] = F(s)$ ，则

$$
F ^ {\prime} (s) = \mathcal {S} [ - t f (t) ] \quad (\mathrm{Re} (s) > c)\tag{6 - 8}
$$

一般地，有

$$
F ^ {(n)} (s) = \mathscr {L} [ (- t) ^ {n} f (t) ] \quad (\operatorname{Re} (s) > c)\tag{6 - 9}
$$

证明 由 $F(s) = \int_{0}^{+\infty} f(t) \mathrm{e}^{-st} \mathrm{d}t$ 得

$$
\begin{array}{r l} F ^ {\prime} (s) & = \frac {\mathrm{d}}{\mathrm{d} s} \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \frac {\partial}{\partial s} [ f (t) \mathrm{e} ^ {- s t} ] \mathrm{d} t \\ & = \int_ {0} ^ {+ \infty} [ - t f (t) \mathrm{e} ^ {- s t} ] \mathrm{d} t = \mathcal {L} [ - t f (t) ] \end{array}
$$

反复进行上述步骤可得(6-9)式.要注意的是求导与积分的次序交换是有一定条件的,这里假定交换可行.后面如有类似的运算也同样处理.

利用此性质可以用来将 $f(t)$ 的微分方程转化为 $F(s)$ 的代数方程（例子见拉氏变换的应用这一节），还能计算一些函数的拉氏变换.

例6-9 求函数 $f(t) = t^m$ 的拉氏变换，其中 $m$ 是正整数.

解 由于

$$
f (0) = f ^ {\prime} (0) = f ^ {\prime \prime} (0) = \dots = f ^ {(m - 1)} (0) = 0
$$

而

$$
f ^ {(m)} (t) = m!
$$

所以由(6-7)式

$$
\mathscr {L} [ f ^ {(m)} (t) ] = s ^ {m} \mathscr {L} [ f (t) ]
$$

得

$$
\mathscr {L} [ m! ] = s ^ {m} \mathscr {L} [ t ^ {m} ]
$$

而

$$
\mathscr {L} [ m! ] = m! \mathscr {L} [ 1 ] = \frac {m !}{s}
$$

所以

$$
\mathcal {L} [ t ^ {m} ] = \frac {m !}{s ^ {m + 1}} (\operatorname{Re} (s) > 0)
$$

例6-10 求函数 $f(t) = \sin at$ 的拉氏变换.

解 由于 $f(0) = 0, f'(0) = a, f''(t) = -a^2 \sin at$ 

则由(6-6)式，有

即

$$
\begin{array}{r l} \mathcal {L} [ - a ^ {2} \sin a t ] & = \mathcal {L} [ f ^ {\prime \prime} (t) ] = s ^ {2} \mathcal {L} [ f (t) ] - s f (0) - f ^ {\prime} (0) \\ & - a ^ {2} \mathcal {L} [ \sin a t ] = s ^ {2} \mathcal {L} [ \sin a t ] - a \end{array}
$$

移项化简得

$$
\mathcal {L} [ \sin a t ] = \frac {a}{s ^ {2} + a ^ {2}} (\mathrm{Re} (s) > 0)
$$

例6-11 求函数 $f(t) = t\sin at$ 的拉氏变换.

解 因为 $\mathcal{L}[\sin at] = \frac{a}{s^2 + a^2}$ ，由(6-8)式，得

$$
\mathcal {L} [ t \sin a t ] = - \frac {\mathrm{d}}{\mathrm{d} s} \left[ \frac {a}{s ^ {2} + a ^ {2}} \right] = \frac {a \cdot 2 s}{(s ^ {2} + a ^ {2}) ^ {2}} = \frac {2 a s}{(s ^ {2} + a ^ {2}) ^ {2}}
$$

同理可得

$$
\mathcal {S} [ t \cos a t ] = \frac {s ^ {2} - a ^ {2}}{(s ^ {2} + a ^ {2}) ^ {2}}
$$

例6-12 求函数 $f(t) = t^2 \cos^2 t$ 的拉氏变换.

解 因为 $\mathcal{L}[\cos kt] = \frac{s}{s^2 + k^2}$ ，由(6-9)式，得

$$
\begin{array}{r l} \mathcal {L} [ t ^ {2} \cos^ {2} t ] & = \mathcal {L} \left[ t ^ {2} \frac {1 + \cos 2 t}{2} \right] = \frac {1}{2} \frac {\mathrm{d} ^ {2}}{\mathrm{d} s ^ {2}} \left[ \frac {1}{s} + \frac {s}{s ^ {2} + 4} \right] \\ & = \frac {2 (s ^ {6} + 2 4 s ^ {2} + 3 2)}{s ^ {3} (s ^ {2} + 4) ^ {3}} \end{array}
$$

4. 积分性质

若 $\mathcal{L}[f(t)] = F(s)$ ，则

$$
\mathscr {L} \left[ \int_ {0} ^ {t} f (t) \mathrm{d} t \right] = \frac {1}{s} F (s)\tag{6 - 10}
$$

将(6-10)式推广，得

$$
\mathcal {L} \Big [ \underbrace {\int_ {0} ^ {t} \mathrm{d} t \int_ {0} ^ {t} \mathrm{d} t \cdots \int_ {0} ^ {t}} _ {n \text {次}} f (t) \mathrm{d} t \Big ] = \frac {1}{s ^ {n}} F (s)\tag{6-11}
$$

证明 设 $h(t) = \int_{0}^{t} f(t) \, \mathrm{d}t$ ，则有

$$
h ^ {\prime} (t) = f (t), \text {且} h (0) = 0
$$

由上述微分性质，有

$$
\mathcal {L} \left[ h ^ {\prime} (t) \right] = s \mathcal {L} [ h (t) ] - h (0) = s \mathcal {L} [ h (t) ]
$$

即

$$
\mathcal {L} [ h (t) ] = \frac {1}{s} \mathcal {L} [ h ^ {\prime} (t) ] = \frac {1}{s} \mathcal {L} [ f (t) ] = \frac {1}{s} F (s)
$$

从而证得 $\mathcal{L}\left[\int_0^t f(t)\mathrm{d}t\right] = \frac{1}{s} F(s)$ 重复应用(6-10)式，就可得到(6-11)式

对于象函数也有积分性质，若 $\mathcal{L}[f(t)] = F(s)$ ，则

$$
\mathscr {L} \left[ \frac {f (t)}{t} \right] = \int_ {s} ^ {\infty} F (s) d s\tag{6 - 12}
$$

或

$$
f (t) = t \mathcal {L} ^ {- 1} \left[ \int_ {s} ^ {\infty} F (s) d s \right]
$$

一般地，有

$$
\mathcal {L} \Big [ \frac {f (t)}{t ^ {n}} \Big ] = \underbrace {\int_ {s} ^ {\infty} \mathrm{d} s \int_ {s} ^ {\infty} \mathrm{d} s \cdots \int_ {s} ^ {\infty}} _ {n \text {次}} F (s) \mathrm{d} s\tag{6 - 13}
$$

证明

$$
\begin{array}{r l} \int_ {s} ^ {\infty} F (s) \mathrm{d} s & = \int_ {s} ^ {\infty} \left[ \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \right] \mathrm{d} s = \int_ {0} ^ {+ \infty} f (t) \left[ \int_ {s} ^ {\infty} \mathrm{e} ^ {- s t} \mathrm{d} s \right] \mathrm{d} t \\ & = \int_ {0} ^ {+ \infty} f (t) \cdot \frac {1}{t} \mathrm{e} ^ {- s t} \mathrm{d} t = \mathcal {P} \left[ \frac {f (t)}{t} \right] \end{array}
$$

重复利用上式即可得(6-13)式.

例6-13 求函数 $f(t) = \frac{\sin t}{t}$ 的拉氏变换.

解 因为 $\mathcal{L}[\sin t] = \frac{1}{s^2 + 1}$ ，根据上述象函数的积分性质，可知

$$
\mathcal {L} \left[ \frac {\sin t}{t} \right] = \int_ {s} ^ {\infty} \mathcal {L} [ \sin t ] d s = \int_ {s} ^ {\infty} \frac {1}{s ^ {2} + 1} d s = \operatorname{arccot} s
$$

即

$$
\int_ {0} ^ {+ \infty} \frac {\sin t}{t} \mathrm{e} ^ {- s t} \mathrm{d} t = \operatorname{arccot} s = \frac {\pi}{2} - \arctan s
$$

在上式中，如果令 $s = 0$ ，有

$$
\int_ {0} ^ {+ \infty} \frac {\sin t}{t} d t = \frac {\pi}{2}
$$

其结果与狄利克雷积分完全一致.

从上例我们可以得到启示，即在拉氏变换及其一些性质中若取 $s$ 为某些特定值，就可以用来求一些函数的广义积分.如取 $s = 0$ 

若积分 $\int_{0}^{+\infty}\frac{f(t)}{t}\mathrm{d}t$ 存在，则有 $\int_{0}^{+\infty}\frac{f(t)}{t}\mathrm{d}t = \int_{0}^{\infty}F(s)\mathrm{d}s$ 

同理由(6-1)式有

由(6-8)式有

$$
\begin{array}{r l} & \int_ {0} ^ {+ \infty} f (t) \mathrm{d} t = F (0) \\ & \int_ {0} ^ {+ \infty} t f (t) \mathrm{d} t = - F ^ {\prime} (0) \end{array}
$$

需要指出的是,在使用这些公式时必须谨慎,必要时应先考察一下广义积分的存在性.

例6-14 计算下列函数的积分：

(1) $\int_{0}^{+\infty}\mathrm{e}^{-2t}\sin 3t\mathrm{d}t$ 

(2) $\int_{0}^{+\infty}\frac{1 - \cos t}{t}\mathrm{e}^{-5t}\mathrm{d}t$ 

解（1）此积分相当于函数 $\sin 3t$ 拉氏变换后取 $s = 2$ 的值，由于

所以

$$
\begin{array}{r l} \mathcal {L} [ \sin 3 t ] & = \frac {3}{s ^ {2} + 9} \\ \int_ {0} ^ {+ \infty} e ^ {- 2 t} \sin 3 t d t & = \left. \frac {3}{s ^ {2} + 9} \right| _ {t = 2} = \frac {3}{1 3} \end{array}
$$

(2) 由象函数的积分性质(6-12)式, 得

$$
\begin{array}{r l} \mathcal {L} \left[ \frac {1 - \cos t}{t} \right] & = \int_ {s} ^ {\infty} \mathcal {L} [ 1 - \cos t ] \mathrm{d} s = \int_ {s} ^ {\infty} \frac {1}{s (s ^ {2} + 1)} \mathrm{d} s \\ & = \frac {1}{2} \ln \frac {s ^ {2}}{s ^ {2} + 1} \Big | _ {s} ^ {\infty} = \frac {1}{2} \ln \frac {s ^ {2} + 1}{s ^ {2}} \end{array}
$$

即

$$
\int_ {0} ^ {+ \infty} \frac {1 - \cos t}{t} \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{2} \ln \frac {s ^ {2} + 1}{s ^ {2}}
$$

令 $s = 5$ 得

$$
\int_ {0} ^ {+ \infty} \frac {1 - \cos t}{t} \mathrm{e} ^ {- 5 t} \mathrm{d} t = \frac {1}{2} \ln \frac {2 6}{2 5}
$$

## 5. 位移性质

若 $\mathcal{S}[f(t)] = F(s)$ ，则有

$$
\mathcal {L} \big [ \mathrm{e} ^ {a t} f (t) \big ] = F (s - a) (\mathrm{Re} (s - a) > c, a \text {为复常数})\tag{6 - 14}
$$

证明 根据定义(6-1)式,有

$$
\begin{array}{r l} \mathcal {L} [ \mathrm{e} ^ {a t} f (t) ] & = \int_ {0} ^ {+ \infty} \mathrm{e} ^ {a t} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- (s - a) t} \mathrm{d} t = F (s - a) \quad (\operatorname{Re} (s - a) > c) \end{array}
$$

位移性质表明了一个象原函数乘以指数函数 $\mathbf{e}^{a}$ 的拉氏变换等于其象函数作位移 $a$ .

如：由 $\mathcal{V}[t^m] = \frac{m!}{s^{m + 1}}$ 可得

$$
\mathcal {S} \left[ e ^ {a t} t ^ {m} \right] = \frac {m !}{(s - a) ^ {m + 1}}
$$

由 $\mathcal{Y}[\sin at] = \frac{a}{s^2 + a^2}$ ，可得

$$
\mathcal {I} \left[ e ^ {- b t} \sin a t \right] = \frac {a}{(s + b) ^ {2} + a ^ {2}}
$$

## 6. 延迟性质

若 $\mathcal{L}[f(t)] = F(s)$ ，又 $t < 0$ 时 $f(t) = 0$ ，则对于任一非负实数 $\tau$ ，有

$$
\mathscr {L} [ f (t - \tau) ] = \mathrm{e} ^ {- \pi t} F (s)\tag{6 - 15}
$$

证明 根据定义(6-1)式,有

$$
\begin{array}{r l} \mathcal {L} [ f (t - \tau) ] & = \int_ {0} ^ {+ \infty} f (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \int_ {0} ^ {\tau} f (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t + \int_ {\tau} ^ {+ \infty} f (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \int_ {\tau} ^ {+ \infty} f (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t \end{array}
$$

令 $t - \tau = u$ ，则有

$$
\begin{array}{r l} \mathcal {L} [ f (t - \tau) ] & = \int_ {0} ^ {+ \infty} f (u) \mathrm{e} ^ {- s (u + \tau)} \mathrm{d} u = \mathrm{e} ^ {- s \tau} \int_ {0} ^ {+ \infty} f (u) \mathrm{e} ^ {- s u} \mathrm{d} u \\ & = \mathrm{e} ^ {- s \tau} F (s) \quad (\mathrm{Re} (s) > c) \end{array}
$$

如图6-2所示， $f(t - \tau)$ 的图像是由 $f(t)$ 的图像沿 $t$ 轴向右平移距离 $\pmb{\tau}$ 而得，即函数 $f(t - \tau)$ 与 $f(t)$ 相比， $f(t)$ 是从 $t = 0$ 开始有非零数值，而 $f(t - \tau)$ 是从 $t = \tau$ 开始才有非零数值，即延迟了一段时间 $\pmb{\tau}$ .这个性质表明时间函数延迟 $\pmb{\tau}$ 的拉氏变换等于它的象函数乘以指数因子 $\mathrm{e}^{-\pi r}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/c1f7b6267d639f74defa035c9a733a368fe1c83a88c7e23ea0660ad7d3380cdb.jpg)


值得注意的是延迟性质中对 $f(t)$ 的要求，即当 $t < 0$ 时， $f(t) = 0$ ，这样 $f(t - \tau)$ 在 $t < \tau$ 时为

图6-2

零，故 $f(t - \tau)$ 应理解为 $f(t - \tau)u(t - \tau)$ ，而不是 $f(t - \tau)u(t)$ 。因此，(6-15)式完整的写法应为

$$
\mathscr {P} [ f (t - \tau) u (t - \tau) ] = e ^ {- s \tau} F (s)
$$

相应的就有 $\mathcal{L}^{-1}\left[\mathrm{e}^{-\tau t}F(s)\right] = f(t - \tau)u(t - \tau)$ ，运用时要特别注意。

例6-15 求函数 $u(t - 3) = \begin{cases} 0, & t < 3 \\ 1, & t > 3 \end{cases}$ 的拉氏变换.

解 由于 $\mathcal{D}[u(t)] = \frac{1}{s}$ ，根据延迟性质，有

$$
\mathcal {L} [ u (t - 3) ] = \frac {1}{s} \mathrm{e} ^ {- 3 s}
$$

例6-16 求如图6-3所示的阶梯函数 $f(t)$ 的拉氏变换.

解 利用单位阶跃函数,可将这个阶梯函数表示为

$$
\begin{array}{r l} f (t) & = u (t) + u (t - \tau) + u (t - 2 \tau) + \dots \\ & = \sum_ {k = 0} ^ {+ \infty} u (t - k \tau) \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/3c5bbdf16d3f657b195435986ed061c4bfc0816e22857533a96b3c120357b465.jpg)


上式两边取拉氏变换(可以证明右边也能逐项取拉氏变换)，再由拉氏变换的线性性质及延迟性质，可得

图6-3

$$
\mathcal {L} [ f (t) ] = \frac {1}{s} + \frac {1}{s} \mathrm{e} ^ {- s \tau} + \frac {1}{s} \mathrm{e} ^ {- 2 s \tau} + \frac {1}{s} \mathrm{e} ^ {- 3 s \tau} + \dots
$$

当 $\operatorname{Re}(s) > 0$ 时，有 $|\mathrm{e}^{-\pi r}| < 1$ ，所以上式右端为一公比的模小于1的等比级数，从而

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \frac {1}{s} \cdot \frac {1}{1 - \mathrm{e} ^ {- s \tau}} = \frac {1}{s} \cdot \frac {1}{(1 - \mathrm{e} ^ {- \frac {s t}{2}}) (1 + \mathrm{e} ^ {- \frac {s t}{2}})} \\ & = \frac {1}{2 s} \left(1 + \coth \frac {s \tau}{2}\right) (\operatorname{Re} (s) > 0) \end{array}
$$

一般地，若 $\mathcal{L}[f(t)] = F(s)$ ，则对任何 $\tau > 0$ ，有

$$
\mathcal {L} \Big [ \sum_ {k = 0} ^ {+ \infty} f (t - k \tau) \Big ] = \sum_ {k = 0} ^ {+ \infty} \mathcal {L} \big [ f (t - k \tau) \big ] = F (s) \cdot \frac {1}{1 - e ^ {- s t}} \quad (\mathrm{Re} (s) > 0)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/4f3d6323a9a54e0beab89f7c8288e461a7af1e2e73863d0908df73ee3c795031.jpg)


例6-17 求如图6-4所示的半波正弦函数 $f_{T}(t)$ 的拉氏变换.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/93ecec3c74793b275ccfddf724fcddc129f05235ece701bd53e3b64f449c7107.jpg)



图6-4


解 这实际上是周期函数的拉氏变换问题, 可用(6-2)式求. 接下来先求图6-5所示的单个半正弦波 $f(t)$ 的拉氏变换.

由图6-6知 $f(t) = f_{1}(t) + f_{2}(t)$ ，所以

$$
\begin{array}{r l} \mathcal {L} [ f (t) ] & = \mathcal {L} [ f _ {1} (t) ] + \mathcal {L} [ f _ {2} (t) ] \\ & = E \mathcal {L} \left[ \sin \frac {2 \pi}{T} t \cdot u (t) \right] + E \mathcal {L} \left[ \sin \frac {2 \pi}{T} \left(t - \frac {T}{2}\right) \cdot u \left(t - \frac {T}{2}\right) \right] \\ & = \frac {E \frac {2 \pi}{T}}{s ^ {2} + \left(\frac {2 \pi}{T}\right) ^ {2}} (1 + e ^ {- \frac {T}{2} s}) \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/3a3b865c0084b090b27d879beb8ac386f8e2d67083119e7f4fb89496b7e0df50.jpg)



图6-5


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/2ce2d98f7ce5c9d7b402881a9fb3a5264bfcd54e62e002bbadd4462be8ec5b82.jpg)



图6-6


上面求解用到了 $\sin t$ 的拉氏变换结果及延迟性质. 然后求 $f_{T}(t)$ 的拉氏变换, 由公式 (6-2) 得

$$
\mathcal {L} \big [ f _ {T} (t) \big ] = \frac {1}{1 - \mathrm{e} ^ {- s T}} \int_ {0} ^ {T} f _ {T} (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

$$
\begin{array}{l} = \frac {1}{1 - \mathrm{e} ^ {- s T}} \int_ {0} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \frac {1}{1 - \mathrm{e} ^ {- s T}} \mathcal {L} [ f (t) ] \\ = \frac {E \frac {2 \pi}{T}}{s ^ {2} + \left(\frac {2 \pi}{T}\right) ^ {2}} \cdot \frac {1}{(1 - \mathrm{e} ^ {- \frac {T}{2} s})} \end{array}
$$

## § 6.3 拉氏逆变换

前面我们主要讨论了已知象原函数 $f(t)$ 求它的象函数 $F(s)$ ，但在实际应用中常会碰到与此相反的问题，即已知象函数 $F(s)$ 求它的象原函数 $f(t)$ . 我们已经知道了可以利用拉氏变换的性质并根据一些已知的拉氏变换来求象原函数，对于已知的变换则可以通过查表获得（见附录Ⅱ），然而这样的方法使用范围是有限的. 本节介绍更一般性的方法，它直接用象函数表示出象原函数，即所谓的反演积分.

## 一、反演积分公式

由拉氏变换的概念可知，函数 $f(t)$ 的拉氏变换，实际上就是 $f(t)u(t)\mathrm{e}^{-\beta t}$ 的傅氏变换.于是 $f(t)u(t)\mathrm{e}^{-\beta t}$ 满足傅氏积分定理的条件时，按傅氏积分公式，在 $f(t)$ 的连续点处有

$$
\begin{array}{r l} f (t) u (t) \mathrm{e} ^ {- \beta t} & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \left[ \int_ {- \infty} ^ {+ \infty} f (\tau) u (\tau) \mathrm{e} ^ {- \beta \tau} \mathrm{e} ^ {- \mathrm{j} \omega \tau} \mathrm{d} \tau \right] \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega \left[ \int_ {0} ^ {+ \infty} f (\tau) \mathrm{e} ^ {- (\beta + \mathrm{j} \omega) \tau} \mathrm{d} \tau \right] \\ & = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\beta + \mathrm{j} \omega) \mathrm{e} ^ {\mathrm{j} \omega t} \mathrm{d} \omega (t > 0) \end{array}
$$

等式两边同乘以 $\mathrm{e}^{\beta t}$ ，并考虑到它与积分变量 $\omega$ 无关，则

$$
f (t) = \frac {1}{2 \pi} \int_ {- \infty} ^ {+ \infty} F (\beta + j \omega) e ^ {(\beta + j \omega) t} d \omega \quad (t > 0)
$$

令 $\beta + j\omega = s$ ，有

$$
f (t) = \frac {1}{2 \pi \mathrm{j}} \int_ {\beta - j <   s} ^ {\beta + j <   s} F (s) \mathrm{e} ^ {s t} \mathrm{d} s \quad (t > 0)\tag{6-16}
$$

这就是从象函数 $F(s)$ 求它的象原函数 $f(t)$ 的一般公式，右端的积分称为拉氏反演积分.它和(6-1)式 $F(s) = \int_{0}^{+\infty}f(t)\mathrm{e}^{-st}\mathrm{d}t$ 成为一对互逆的积分变换公式，我们也称$f(t)$ 和 $F(s)$ 构成了一个拉氏变换对. 由于(6-16)式是一个复变函数的积分, 计算复变函数的积分通常比较困难, 但当 $F(s)$ 满足一定条件时, 可以用留数方法来计算这个反演积分, 特别当 $F(s)$ 为有理函数时, 计算更为简单.

## 二、利用留数计算反演积分

下面的定理将提供计算上述反演积分的方法.

定理 6.2 若 $s_{1}, s_{2}, \cdots, s_{n}$ 是函数 $F(s)$ 的所有奇点（适当选取 $\beta$ ，使这些奇点全在 $\mathrm{Re}(s) < \beta$ 的范围内），且当 $s \to \infty$ 时， $F(s) \to 0$ ，则有

$$
\frac {1}{2 \pi \mathrm{j}} \int_ {\beta - \mathrm{i} ^ {-}} ^ {\beta + \mathrm{j} ^ {-}} F (s) \mathrm{e} ^ {s t} \mathrm{d} s = \sum_ {k = 1} ^ {n} \operatorname{Res} [ F (s) \mathrm{e} ^ {s t} ]
$$

即

$$
f (t) = \sum_ {k = 1} ^ {n} \operatorname{Res} [ F (s) \mathrm{e} ^ {s t} ] \quad (t > 0)\tag{6 - 17}
$$

上述定理的条件是充分的,它的证明要用到较多的复变函数理论,这里从略,读者可查阅相关的参考资料.

若函数 $F(s)$ 是有理函数： $F(s) = \frac{A(s)}{B(s)}$ ，其中 $A(s), B(s)$ 是不可约的多项式， $B(s)$ 的次数是 $n$ ，而且 $A(s)$ 的次数小于 $B(s)$ 的次数，在这种情况下它满足定理6.2所要求的条件，因此(6-17)式成立。下面给出这种有理函数的象原函数的留数计算法。

情况一：若 $B(s)=0$ 仅有 n 个单根 $s_{1}, s_{2}, \cdots, s_{n}$ ，即这些点都是 $\frac{A(s)}{B(s)}$ 的单极点，根据留数的计算方法，有

$$
\underset {s = s _ {k}} {\operatorname{Res}} \left[ \frac {A (s)}{B (s)} \mathrm{e} ^ {s t} \right] = \frac {A \left(s _ {k}\right)}{B ^ {\prime} \left(s _ {k}\right)} \mathrm{e} ^ {s _ {k} t}
$$

从而根据(6-17)式，有

$$
f (t) = \sum_ {k = 1} ^ {n} \frac {A (s _ {k})}{B ^ {\prime} (s _ {k})} \mathrm{e} ^ {s _ {k} t} \quad (t > 0)\tag{6 - 18}
$$

情况二: 若 $s_{1}$ 是 $B(s)=0$ 的一个 m 重根, 其余 n-m 个根 $s_{m+1}, s_{m+2}, \cdots, s_{n}$ 是 $B(s)=0$ 的单根, 即 $s_{1}$ 是 $\frac{A(s)}{B(s)}$ 的 m 阶极点, $s_{i}(i=m+1,m+2,\cdots,n)$ 是它的单极点, 根据留数的计算方法, 有

$$
\operatorname{Re} _ {s \rightarrow s _ {1}} \left[ \frac {A (s)}{B (s)} \mathrm{e} ^ {s t} \right] = \frac {1}{(m - 1) !} \lim _ {s \rightarrow s _ {1}} \frac {\mathrm{d} ^ {m - 1}}{\mathrm{d} s ^ {m - 1}} \left[ (s - s _ {1}) ^ {m} \frac {A (s)}{B (s)} \mathrm{e} ^ {s t} \right]
$$

所以有

$$
f (t) = \sum_ {i = m + 1} ^ {n} \frac {A \left(s _ {i}\right)}{B ^ {\prime} \left(s _ {i}\right)} \mathrm{e} ^ {s _ {i} t} + \frac {1}{(m - 1) !} \lim _ {s \rightarrow s _ {1}} \frac {\mathrm{d} ^ {m - 1}}{\mathrm{d} s ^ {m - 1}} \left[\left(s - s _ {1}\right) ^ {m} \frac {A (s)}{B (s)} \mathrm{e} ^ {s t} \right] (t > 0)\tag{6 - 19}
$$

公式(6-18)、(6-19)都称为赫维赛德(Heaviside)展开式.在用拉氏变换解常微分方程时经常碰到.

例6-18 求 $F(s) = \frac{3}{s^2 + 9}$ 的逆变换.

解 这里 $B(s) = s^2 + 9$ ，有两个单极点 $s_1 = 3j, s_2 = -3j$ ，由(6-18)式得

$$
\begin{array}{r l} f (t) & = \mathcal {S} ^ {- 1} \left[ \frac {3}{s ^ {2} + 9} \right] = \frac {3}{2 s} \mathrm{e} ^ {s t} \Big | _ {s = 3 j} + \frac {3}{2 s} \mathrm{e} ^ {s t} \Big | _ {s = - 3 j} \\ & = \frac {1}{2 j} (\mathrm{e} ^ {3 j t} - \mathrm{e} ^ {- 3 j t}) = \sin 3 t (t > 0) \end{array}
$$

例6-19 求 $F(s) = \frac{1}{(s - 1)(s - 2)^2}$ 的逆变换.

解 这里 $B(s) = (s - 1)(s - 2)^2, s = 1$ 为单极点， $s = 2$ 为二阶极点，由(6-19)式可得

$$
\begin{array}{r l}f (t)&= \frac {1}{3 s ^ {2} - 1 0 s + 8} \mathrm{e} ^ {s t} \Big | _ {s = 1} + \lim _ {s \rightarrow 2} \frac {\mathrm{d}}{\mathrm{d} s} \left[ (s - 2) ^ {2} \frac {1}{(s - 1) (s - 2) ^ {2}} \mathrm{e} ^ {s t} \right]\\&= \mathrm{e} ^ {t} + \lim _ {s \rightarrow 2} \frac {\mathrm{d}}{\mathrm{d} s} \left[ \frac {1}{s - 1} \mathrm{e} ^ {s t} \right] = \mathrm{e} ^ {t} + \lim _ {s \rightarrow 2} \left[ \frac {t}{s - 1} \mathrm{e} ^ {s t} - \frac {1}{(s - 1) ^ {2}} \mathrm{e} ^ {s t} \right]\\&= \mathrm{e} ^ {t} + (t \mathrm{e} ^ {2 t} - \mathrm{e} ^ {2 t}) = \mathrm{e} ^ {t} + \mathrm{e} ^ {2 t} (t - 1) (t > 0)\end{array}
$$

## 三、利用部分分式法和查表计算逆变换

其实对于前述有理函数也可以不用留数法去求象原函数，这里介绍一种方法叫部分分式法，也就是将所求有理函数分解为最简单的有理分式之和，这些简单的有理分式，直接可查出其象原函数.

例6-20 求 $F(s) = \frac{1}{s^2(s + 1)}$ 的逆变换.

解 因为 $F(s)$ 为一有理分式，令

$$
F (s) = \frac {A}{s} + \frac {B}{s ^ {2}} + \frac {C}{s + 1}
$$

由待定系数法求得 $A = -1, B = 1, C = 1$ ，即

$$
F (s) = \frac {1}{s ^ {2} (s + 1)} = \frac {- 1}{s} + \frac {1}{s ^ {2}} + \frac {1}{s + 1}
$$

所以

$$
f (t) = \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} (s + 1)} \right] = - 1 + t + e ^ {- t} \quad (t > 0)
$$

例6-21 求 $F(s) = \frac{1}{(s + 1)(s - 2)(s + 3)}$ 的逆变换.

解 将 $F(s)$ 展开成部分分式的和

$$
F (s) = \frac {1}{(s + 1) (s - 2) (s + 3)} = \frac {- \frac {1}{6}}{s + 1} + \frac {\frac {1}{1 5}}{s - 2} + \frac {\frac {1}{1 0}}{s + 3}
$$

从而

$$
f (t) = - \frac {1}{6} \mathrm{e} ^ {- t} + \frac {1}{1 5} \mathrm{e} ^ {2 t} + \frac {1}{1 0} \mathrm{e} ^ {- 3 t} \quad (t > 0)
$$

利用部分分式法求解时,最好记住简单的有理分式的逆变换,同时要求能将所求函数顺利展开为最简单分式之和.所以本法的关键是求待定系数,下面分两种情况讨论待定系数的求法.

## 1. $F(s)$ 只有单极点

$F(s)$ 只有单极点，即 $F(s)=\frac{A(s)}{B(s)}$ 的分母 $B(s)=0$ 只有n个单根 $s_{1},s_{2},\cdots,s_{i},\cdots,s_{n}$ ，这种情况可将 $F(s)$ 分解为

$$
F (s) = \frac {A _ {1}}{s - s _ {1}} + \frac {A _ {2}}{s - s _ {2}} + \dots + \frac {A _ {n}}{s - s _ {n}} = \sum_ {i = 1} ^ {n} \frac {A _ {i}}{s - s _ {i}}\tag{6 - 20}
$$

式中 $A_{i}(i=1,2,\cdots,n)$ 为第 i 项部分分式的系数.

为了确定系数 $A_{i}$ ，在式(6-20)两边同乘以 $(s - s_i)$ ，可得

$$
(s - s _ {i}) F (s) = \frac {A _ {1} (s - s _ {i})}{s - s _ {1}} + \dots + \frac {A _ {i - 1} (s - s _ {i})}{s - s _ {i - 1}} + A _ {i} + \frac {A _ {i + 1} (s - s _ {i})}{s - s _ {i + 1}} + \dots + \frac {A _ {n} (s - s _ {i})}{s - s _ {n}}
$$

由于 $n$ 个单根互不相等，则令 $s = s_i$ 上式等号右边除 $A_{i}$ 项外均为零，从而得

$$
A _ {i} = \left[ (s - s _ {i}) F (s) \right] | _ {s = s _ {i}}
$$

如例6-21的 $F(s)$ 只有三个单极点，分别为 $s_1 = -1, s_2 = 2, s_3 = -3$ ，令

$$
F (s) = \frac {A _ {1}}{s + 1} + \frac {A _ {2}}{s - 2} + \frac {A _ {3}}{s + 3}
$$

则

$$
A _ {1} = \frac {1}{(s _ {1} - 2) (s _ {1} + 3)} \Big | _ {s _ {1} = - 1} = - \frac {1}{6}
$$

$$
A _ {2} = \frac {1}{(s _ {2} + 1) (s _ {2} + 3)} \Big | _ {s _ {2} = 2} = \frac {1}{1 5}
$$

$$
A _ {3} = \frac {1}{(s _ {3} + 1) (s _ {3} - 2)} \Big | _ {s _ {3} = - 3} = \frac {1}{1 0}
$$

当然我们用附录Ⅱ现成的拉氏变换公式来查逆变换更简单，根据第47式，立即可得

$$
\begin{array}{r l} f (t) & = \frac {\mathrm{e} ^ {- t}}{(- 2 - 1) (3 - 1)} + \frac {\mathrm{e} ^ {2 t}}{(1 + 2) (3 + 2)} + \frac {\mathrm{e} ^ {- 3 t}}{(1 - 3) (- 2 - 3)} \\ & = - \frac {1}{6} \mathrm{e} ^ {- t} + \frac {1}{1 5} \mathrm{e} ^ {2 t} + \frac {1}{1 0} \mathrm{e} ^ {- 3 t} \end{array}
$$

## 2. $F(s)$ 有重极点

不妨设 $F(s)=\frac{A(s)}{B(s)}$ 的分母 $B(s)=0$ 在 $s=s_{1}$ 处有 m 重根，其余 n-m 个根为单根 $s_{m+1}, s_{m+2}, \cdots, s_{n}$ ，则 $F(s)$ 可分解为

$$
\begin{array}{r l} F (s) & = \frac {A _ {1 m}}{(s - s _ {1}) ^ {m}} + \frac {A _ {1 , m - 1}}{(s - s _ {1}) ^ {m - 1}} + \dots + \frac {A _ {1 1}}{s - s _ {1}} + \sum_ {j = m + 1} ^ {n} \frac {A _ {j}}{s - s _ {j}} \\ & = \sum_ {i = 1} ^ {m} \frac {A _ {1 i}}{(s - s _ {1}) ^ {i}} + \sum_ {j = m + 1} ^ {n} \frac {A _ {j}}{s - s _ {j}} \end{array}\tag{6 - 21}
$$

系数 $A_{j}$ 仍按第一种情况相同方法可确定为

$$
A _ {j} = \left[ (s - s _ {j}) F (s) \right] | _ {, - s _ {j}} (j = m + 1, m + 2, \dots , n)
$$

为确定系数 $A_{1i}$ ，将式(6-21)两边同乘以 $(s - s_1)^m$ ，得

$$
(s - s _ {1}) ^ {m} F (s) = A _ {1 m} + A _ {1, m - 1} (s - s _ {1}) + \dots + A _ {1 1} (s - s _ {1}) ^ {m - 1} + \sum_ {j = m + 1} ^ {n} \frac {A _ {j} (s - s _ {1}) ^ {m}}{s - s _ {j}} \tag {6-22}
$$

令 $s = s_{1}$ ，则上式右边除 $A_{1m}$ 项外，其余各项均为零，于是得

$$
A _ {1 m} = \left[ (s - s _ {1}) ^ {m} F (s) \right] | _ {s = s _ {1}}
$$

对(6-22)式求 $s$ 的一次导数，并令 $s = s_1$ ，可以求得系数 $A_{1,m - 1}$ 为

$$
A _ {1, m - 1} = \frac {\mathrm{d}}{\mathrm{d} s} \left[ (s - s _ {1}) ^ {m} F (s) \right] | _ {s = s _ {1}}
$$

同理，对(6-22)式求 s 的 $(m-i)$ 次导数，并令 $s=s_{1}$ ，可以求得系数 $A_{1i}(i=1,2,\cdots,m)$ 为

$$
A _ {1 i} = \frac {1}{(m - i) !} \frac {\mathrm{d} ^ {m - i}}{\mathrm{d} s ^ {m - i}} \left[ (s - s _ {1}) ^ {m} F (s) \right] | _ {s = s _ {1}}
$$

如对例6-20中 $F(s)$ 有一个二阶极点 $s = 0$ 和一个单极点 $s = -1$ ，令

$$
F (s) = \frac {A _ {1 2}}{s ^ {2}} + \frac {A _ {1 1}}{s} + \frac {A _ {2}}{s + 1}
$$

则

$$
A _ {1 2} = \left[ (s - 0) ^ {2} F (s) \right] | _ {s = 0} = 1
$$

$$
A _ {1 1} = \frac {\mathrm{d}}{\mathrm{d} s} \left[ (s - 0) ^ {2} F (s) \right] | _ {s = 0} = - 1
$$

$$
A _ {2} = [ (s + 1) F (s) ] \mid_ {s = - 1} = 1
$$

值得注意的是,上述讨论对极点是复数时也成立,至于复数情况的详细讨论读者可参阅参考书 $^{①}$ .

例6-22 求 $F(s) = \frac{1}{s(s^2 + 1)^2}$ 的逆变换.

解 虽然 $F(s)$ 是有理分式，但利用部分分式的方法较为麻烦，可以利用查表的方法求得结果。根据附录Ⅱ中第42式，在 $a = 1$ 时，有

$$
f (t) = (1 - \cos t) - \frac {1}{2} t \sin t
$$

例6-23 求 $F(s) = \frac{s^2 - a^2}{(s^2 + a^2)^2}$ 的逆变换.

解 在附录Ⅱ所列的表中找不到现成的公式,但

$$
F (s) = \frac {s ^ {2} - a ^ {2}}{(s ^ {2} + a ^ {2}) ^ {2}} = \frac {s ^ {2}}{(s ^ {2} + a ^ {2}) ^ {2}} - \frac {a ^ {2}}{(s ^ {2} + a ^ {2}) ^ {2}}
$$

等式右边的两项分别是附录Ⅱ中的第41式和第31式，所以

$$
\mathcal {L} ^ {- 1} \left[ \frac {s ^ {2}}{\left(s ^ {2} + a ^ {2}\right) ^ {2}} \right] = \frac {1}{2 a} (\sin a t + a t \cos a t)
$$

$$
\mathcal {L} ^ {- 1} \left[ \frac {a ^ {2}}{(s ^ {2} + a ^ {2}) ^ {2}} \right] = \frac {1}{2 a} (\sin a t - a t \cos a t)
$$

从而有

$$
\mathcal {G} ^ {- 1} \left[ \frac {s ^ {2} - a ^ {2}}{\left(s ^ {2} + a ^ {2}\right) ^ {2}} \right] = t \cos a t
$$

例6-24 求 $F(s) = \frac{1}{s^1 + 5s^2 + 4}$ 的拉氏逆变换.

$$
\begin{array}{r l} F (s) & = \frac {1}{(s ^ {2} + 1) (s ^ {2} + 4)} = \frac {1}{2 ^ {2} - 1 ^ {2}} \cdot \frac {2 ^ {2} - 1 ^ {2}}{(s ^ {2} + 1 ^ {2}) (s ^ {2} + 2 ^ {2})} \\ & = \frac {1}{3} \left[ \frac {1}{s ^ {2} + 1 ^ {2}} - \frac {1}{s ^ {2} + 2 ^ {2}} \right] \end{array}
$$

查表得

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {4} + 5 s ^ {2} + 4} \right] = \mathcal {L} ^ {- 1} \left[ \frac {1}{3} \cdot \frac {2 ^ {2} - 1 ^ {2}}{(s ^ {2} + 1 ^ {2}) (s ^ {2} + 2 ^ {2})} \right] \\ & = \mathcal {L} ^ {- 1} \left[ \frac {1}{3} \left(\frac {1}{s ^ {2} + 1 ^ {2}} - \frac {1}{s ^ {2} + 2 ^ {2}}\right) \right] \\ & = \frac {1}{3} \left[ \sin t - \frac {1}{2} \sin 2 t \right] = \frac {1}{3} \sin t (1 - \cos t) \end{array}
$$

例6-25 求 $F(s) = \frac{s}{s + 2}$ 的拉氏逆变换.

解 由于 $F(s) = \frac{s + 2 - 2}{s + 2} = 1 - \frac{2}{s + 2}$ 

所以

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {s}{s + 2} \right] = \mathcal {L} ^ {- 1} \left[ 1 - \frac {2}{s + 2} \right] \\ & = \mathcal {L} ^ {- 1} [ 1 ] - 2 \mathcal {L} ^ {- 1} \left[ \frac {1}{s + 2} \right] = \delta (t) - 2 e ^ {- 2 t} \end{array}
$$

除了以上介绍的方法以外, 还可以用下一节的卷积定理求逆变换. 总之, 在今后的实际工作中, 应视具体问题而确定求法.

## § 6.4 卷积

## 一、卷积的概念

根据第五章傅氏变换中卷积的定义(5-24)式知两个函数的卷积是指

$$
f _ {1} (t) * f _ {2} (t) = \int_ {- \infty} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau
$$

$$
\begin{array}{r l} f _ {1} (t) * f _ {2} (t) & = \int_ {- \infty} ^ {0} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau + \int_ {0} ^ {t} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau + \int_ {t} ^ {+ \infty} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau \\ & = \int_ {0} ^ {t} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau \end{array}
$$

此时(5-24)式变成

$$
f _ {1} (t) * f _ {2} (t) = \int_ {0} ^ {t} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau\tag{6 - 23}
$$

可见这里的卷积定义和傅氏变换中给出的卷积定义是完全一致的，仍然满足交换律、结合律以及分配律。今后如不特别声明，在求拉氏变换的卷积时都假定这些函数在 $t < 0$ 时恒为零，它们的卷积都按(6-23)式来计算。

例6-26 求函数 $f_{1}(t) = t$ 和 $f_{2}(t) = \sin t$ 的卷积，即求 $t * \sin t$ .

解 根据定义

$$
\begin{array}{r l} t * \sin t & = \int_ {0} ^ {t} \tau \sin (t - \tau) \mathrm{d} \tau = \int_ {0} ^ {t} \tau \mathrm{d} \cos (t - \tau) \\ & = \tau \cos (t - \tau) \Big | _ {0} ^ {t} - \int_ {0} ^ {t} \cos (t - \tau) \mathrm{d} \tau \\ & = t + \sin (t - \tau) \Big | _ {0} ^ {t} = t - \sin t \end{array}
$$

## 二、卷积定理

假定 $f_{1}(t), f_{2}(t)$ 满足拉氏变换存在定理中的条件，且

$$
\mathscr {L} \big [ f _ {1} (t) \big ] = F _ {1} (s), \mathscr {L} \big [ f _ {2} (t) \big ] = F _ {2} (s)
$$

则 $f_{1}(t)*f_{2}(t)$ 的拉氏变换一定存在，且

或

$$
\left. \begin{array}{l} \mathscr {L} [ f _ {1} (t) * f _ {2} (t) ] = F _ {1} (s) \cdot F _ {2} (s) \\ \mathscr {L} ^ {- 1} [ F _ {1} (s) \cdot F _ {2} (s) ] = f _ {1} (t) * f _ {2} (t) \end{array} \right\}\tag{6 - 24}
$$

证明 容易验证 $f_{1}(t)*f_{2}(t)$ 满足拉氏变换存在定理的条件，它的变换式为

$$
\begin{array}{r l} \mathcal {L} [ f _ {1} (t) * f _ {2} (t) ] & = \int_ {0} ^ {t - \infty} [ f _ {1} (t) * f _ {2} (t) ] \mathrm{e} ^ {- s t} \mathrm{d} t \\ & = \int_ {0} ^ {+ \infty} \left[ \int_ {0} ^ {t} f _ {1} (\tau) f _ {2} (t - \tau) \mathrm{d} \tau \right] \mathrm{e} ^ {- s t} \mathrm{d} t \end{array}
$$

从上面这个积分式子可以看出，积分区域如图6-7所示（阴影部分），由于二重积分绝对可积，可以变换积分次序，即

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/0ccfb6dee777ac1b56a3db6a9bf138286512c733c66920df52b525de1f39662b.jpg)



图6-7


$$
\mathcal {L} \left[ f _ {1} (t) * f _ {2} (t) \right] = \int_ {0} ^ {- \infty} f _ {1} (\tau) \left[ \int_ {\tau} ^ {+ \infty} f _ {2} (t - \tau) e ^ {- s t} d t \right] d \tau
$$

令 $t - \tau = u$ ，则有

$$
\int_ {\tau} ^ {+ \infty} f _ {2} (t - \tau) \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} f _ {2} (u) \mathrm{e} ^ {- s (u + \tau)} \mathrm{d} u = \mathrm{e} ^ {- s \tau} F _ {2} (s)
$$

所以

$$
\begin{array}{r l} \mathcal {L} [ f _ {1} (t) * f _ {2} (t) ] & = \int_ {0} ^ {+ \infty} f _ {1} (\tau) \mathrm{e} ^ {- s \tau} F _ {2} (s) \mathrm{d} \tau \\ & = F _ {2} (s) \int_ {0} ^ {+ \infty} f _ {1} (\tau) \mathrm{e} ^ {- s \tau} \mathrm{d} \tau = F _ {1} (s) \cdot F _ {2} (s) \end{array}
$$

利用这个性质可以将两个函数卷积的运算转换为求这两个函数拉氏变换的乘积的逆变换,或者可以将两个函数的拉氏变换的乘积的运算转换为求这两个函数的卷积的拉氏变换.

卷积定理可以推广到多个函数的情形. 若 $f_{k}(t)(k=1,2,\cdots,n)$ 满足拉氏变换存在定理中的条件, 且

$$
\mathscr {L} \left[ f _ {k} (t) \right] = F _ {k} (s) \quad (k = 1, 2, \dots , n)
$$

则有

$$
\mathcal {L} \left[ f _ {1} (t) * f _ {2} (t) * f _ {n} (t) \right] = F _ {1} (s) * F _ {2} (s) \dots F _ {n} (s)
$$

例6-27 若 $F(s) = \frac{1}{(1 + s^2)^2}$ ，求 $f(t)$ .

解 因为

$$
F (s) = \frac {1}{(1 + s ^ {2}) ^ {2}} = \frac {1}{s ^ {2} + 1} \cdot \frac {1}{s ^ {2} + 1}
$$

所以

$$
\begin{array}{r l} f (t) & = \mathcal {L} ^ {- 1} \left[ \frac {1}{s ^ {2} + 1} \cdot \frac {1}{s ^ {2} + 1} \right] = \sin t * \sin t \\ & = \int_ {0} ^ {t} \sin \tau \sin (t - \tau) d \tau \end{array}
$$

$$
\begin{array}{l} = - \frac {1}{2} \int_ {0} ^ {t} [ \cos t - \cos (2 \tau - t) ] d \tau \\ = \frac {1}{2} (\sin t - t \cos t) \end{array}
$$

例6-28 若 $\mathcal{S}[f(t)] = \frac{2}{s(s + 3)^2}$ ，求 $f(t)$ .

解

$$
\mathcal {L} [ f (t) ] = \frac {2}{s (s + 3) ^ {2}} = \frac {2}{s} \cdot \frac {1}{(s + 3) ^ {2}}
$$

而

$$
\mathcal {L} ^ {- 1} \Big [ \frac {2}{s} \Big ] = 2, \mathcal {L} ^ {- 1} \Big [ \frac {1}{(s + 3) ^ {2}} \Big ] \xlongequal {\text {位移性质}} t \mathrm{e} ^ {- 3 t}
$$

所以

$$
\begin{array}{r l} f (t) & = 2 * (t \mathrm{e} ^ {- 3 t}) = \int_ {0} ^ {t} 2 \tau \mathrm{e} ^ {- 3 \tau} \mathrm{d} \tau = 2 \left[ - \frac {1}{3} \tau \mathrm{e} ^ {- 3 \tau} \right] \Big | _ {0} ^ {t} + \frac {2}{3} \int_ {0} ^ {t} \mathrm{e} ^ {- 3 \tau} \mathrm{d} \tau \\ & = - \frac {2}{3} t \mathrm{e} ^ {- 3 t} + \frac {2}{3} \cdot \left(- \frac {1}{3} \mathrm{e} ^ {- 3 \tau} \Big | _ {0} ^ {t}\right) = \frac {2}{9} - \frac {2}{3} \left(t + \frac {1}{3}\right) \mathrm{e} ^ {- 3 t} \end{array}
$$

## § 6.5 常微分方程的拉氏变换求解法

用拉氏变换来解常微分方程，其方法是先取拉氏变换再利用线性性质与微分性质把微分方程化为象函数的代数方程，根据这个代数方程求出象函数，然后取逆变换就得出原来微分方程的解.这种解法的示意见图6-8.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/4645fa939e22358379c15688e1a7364f193c66b3b870538fd9d1cd7f2d24e489.jpg)



图6-8


例6-29 求方程 $x''(t) - 2x'(t) + x(t) = \mathrm{e}^t$ 满足初始条件 $x(0) = x'(0) = 0$ 的解.

解 设 $\mathcal{L}[x(t)] = X(s)$ ，对方程的两边取拉氏变换，利用线性性质和微分性质，并考虑到初始条件，得

$$
s ^ {2} X (s) - 2 s X (s) + X (s) = \frac {1}{s - 1}
$$

整理后求得关于 $X(s)$ 的代数方程

$$
X (s) = \frac {1}{(s - 1) ^ {3}}
$$

这是所求函数 $x(t)$ 的拉氏变换，取它的逆变换便可以得其解.利用查表或赫维赛德展开式可求得其解为

$$
x (t) = \frac {1}{2} t ^ {2} e ^ {t}
$$

例6-30 求方程组

$$
\left\{ \begin{array}{l} x ^ {\prime} (t) + 3 y (t) - 2 x (t) = 2 e ^ {t} \\ y ^ {\prime} (t) + y (t) - x (t) = e ^ {t} \end{array} \right.
$$

满足初始条件

$$
x (0) = y (0) = 1
$$

的解.

解 设 $\mathcal{L}[x(t)] = X(s)$ , $\mathcal{L}[y(t)] = Y(s)$ , 对方程组两个方程两边取拉氏变换, 利用线性性质和微分性质, 并考虑到初始条件, 得

$$
\left\{ \begin{array}{l} s X (s) - 1 + 3 Y (s) - 2 X (s) = 2 \cdot \frac {1}{s - 1} \\ s Y (s) - 1 + Y (s) - X (s) = \frac {1}{s - 1} \end{array} \right.
$$

整理化简后得

$$
X (s) = Y (s) = \frac {1}{s - 1}
$$

取拉氏逆变换得方程组的解为

$$
x (t) = y (t) = \mathrm{e} ^ {\prime}
$$

例6-31 求二阶常系数微分方程组

$$
\left\{ \begin{array}{l} 2 x ^ {\prime \prime} (t) - y ^ {\prime \prime} (t) - 2 x ^ {\prime} (t) + y (t) = - t \\ x ^ {\prime \prime} (t) - y ^ {\prime \prime} (t) + y ^ {\prime} (t) - x (t) = e ^ {t} - 2 \end{array} \right.
$$

满足初始条件

$$
\left\{ \begin{array}{l} x (0) = x ^ {\prime} (0) = 0 \\ y (0) = y ^ {\prime} (0) = 0 \end{array} \right.
$$

的解.

解 令 $\mathcal{L}[x(t)] = X(s)$ ， $\mathcal{L}[y(t)] = Y(s)$ ，对方程组两个方程两边取拉氏变换，利用线性性质和微分性质，并考虑到初始条件，则得

$$
\left\{ \begin{array}{l} 2 s ^ {2} X (s) - s ^ {2} Y (s) - 2 s X (s) + Y (s) = - \frac {1}{s ^ {2}} \\ s ^ {2} X (s) - s ^ {2} Y (s) + s Y (s) - X (s) = \frac {1}{s - 1} - \frac {2}{s} \end{array} \right.
$$

整理化简后得

$$
\left\{ \begin{array}{l} 2 s X (s) - (s + 1) Y (s) = - \frac {1}{s ^ {2} (s - 1)} \\ (s + 1) X (s) - s Y (s) = \frac {- s + 2}{s (s - 1) ^ {2}} \end{array} \right.
$$

解这个代数方程组，即得

$$
\left\{ \begin{array}{l} X (s) = \frac {1}{s (s - 1) ^ {2}} \\ Y (s) = \frac {2 s - 1}{s ^ {2} (s - 1) ^ {2}} \end{array} \right.
$$

接下来我们用赫维赛德展开式来求它们的逆变换.

对于 $X(s) = \frac{1}{s(s - 1)^2}$ 具有一个一阶极点： $s = 0$ ，一个二阶极点： $s = 1$ ，所以

$$
\begin{array}{r l}x (t)&= \frac {1}{3 s ^ {2} - 4 s + 1} \mathrm{e} ^ {s t} \Big | _ {s = 1} + \lim _ {s \rightarrow 1} \frac {\mathrm{d}}{\mathrm{d} s} \left[ (s - 1) ^ {2} \frac {1}{s (s - 1) ^ {2}} \mathrm{e} ^ {s t} \right]\\&= 1 + t \mathrm{e} ^ {t} - \mathrm{e} ^ {t}\end{array}
$$

对于 $Y(s) = \frac{2s - 1}{s^2(s - 1)^2}$ 具有两个二阶极点： $s = 0, s = 1$ ，所以

$$
\begin{array}{r l}y (t)&= \lim _ {s \rightarrow 0} \frac {\mathrm{d}}{\mathrm{d} s} \left[ (s - 0) ^ {2} \frac {2 s - 1}{s ^ {2} (s - 1) ^ {2}} \mathrm{e} ^ {s t} \right] + \lim _ {s \rightarrow 1} \frac {\mathrm{d}}{\mathrm{d} s} \left[ (s - 1) ^ {2} \frac {2 s - 1}{s ^ {2} (s - 1) ^ {2}} \mathrm{e} ^ {s t} \right]\\&= \lim _ {s \rightarrow 0} \left[ t \mathrm{e} ^ {s t} \frac {2 s - 1}{(s - 1) ^ {2}} - \frac {2 s}{(s - 1) ^ {3}} \mathrm{e} ^ {s t} \right] + \lim _ {s \rightarrow 1} \left[ t \mathrm{e} ^ {s t} \frac {2 s - 1}{s ^ {2}} + \frac {2 (1 - s)}{s ^ {3}} \mathrm{e} ^ {s t} \right]\\&= - t + t \mathrm{e} ^ {t}\end{array}
$$

从而求得

$$
\left\{ \begin{array}{l} x (t) = 1 - \mathrm{e} ^ {\prime} + t \mathrm{e} ^ {\prime} \\ y (t) = - t + t \mathrm{e} ^ {\prime} \end{array} \right.
$$

从以上例子可以看出利用拉氏变换求解微分方程的过程中,初始条件也用上去了,求出的结果就是需要的特解.避免了微分方程的一般解法中,先求通解,再根据初始条件确定任意常数的复杂运算.

例 6-32* 如图 6-9 所示的 RC 串联电路中，外加电动势为正弦交流电压 $u(t) = U_{m}\sin (\omega t + \varphi), t = 0$ 时刻开关闭合，设此时刻电容器两端电压为0，即 $u_{c}(0) = 0$ ，求电容器两端的电压 $u_{c}(t)$ 和回路中电流 $i(t)$ 随时间的变化规律.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/36073409768701aa08915bce7d0f95631d9ab16cfa9f3b970b033a30fdebf02a.jpg)



图6-9


解 由基尔霍夫(Kirchhoff)电压定律可得

$$
u _ {R} (t) + u _ {C} (t) = u (t)
$$

将

$$
u _ {R} (t) = R \cdot i (t) = R C \frac {\mathrm{d} u _ {C} (t)}{\mathrm{d} t}
$$

代入上式得

$$
R C \frac {\mathrm{d} u _ {C} (t)}{\mathrm{d} t} + u _ {C} (t) = u (t) = U _ {m} \sin (\omega t + \varphi)
$$

这是一个关于 $u_{c}(t)$ 的一阶线性非齐次微分方程. 设 $\mathcal{L}[u_c(t)] = U_C(s)$ , 现对方程式两边取拉氏变换, 利用线性性质和微分性质, 并考虑初始条件, 可得

$$
\begin{array}{r l} R C s U _ {c} (s) + U _ {c} (s) & = \mathcal {L} [ u (t) ] = \mathcal {L} [ U _ {m} (\sin \omega t \cos \varphi + \cos \omega t \sin \varphi) ] \\ & = \frac {U _ {m} \omega \cos \varphi}{s ^ {2} + \omega^ {2}} + \frac {U _ {m} s \sin \varphi}{s ^ {2} + \omega^ {2}} \\ & = \frac {U _ {m}}{s ^ {2} + \omega^ {2}} (\omega \cos \varphi + s \sin \varphi) \end{array}
$$

即

$$
U _ {C} (s) = \frac {U _ {m} (\omega \cos \varphi + s \sin \varphi)}{R C \left(s + \frac {1}{R C}\right) (s - j \omega) (s + j \omega)}
$$

可以看出 $U_{c}(s)$ 有三个一阶极点，分别为 $s_1 = -\frac{1}{RC}, s_2 = \mathrm{j}\omega, s_3 = -\mathrm{j}\omega.$ 根据赫维塞德展开式得

$$
\begin{array}{l} u _ {c} (t) = \frac {U _ {m}}{R C} \left[ \frac {\omega \cos \varphi - \frac {1}{R C} \sin \varphi}{(- \frac {1}{R C} - j \omega) (- \frac {1}{R C} + j \omega)} e ^ {- \frac {t}{R C}} + \frac {\omega \cos \varphi + j \omega \sin \varphi}{(j \omega + \frac {1}{R C}) (2 j \omega)} e ^ {j \omega t} + \frac {\omega \cos \varphi - j \omega \sin \varphi}{(- j \omega + \frac {1}{R C}) (- 2 j \omega)} e ^ {- j \omega t} \right] \\ = \frac {U _ {m}}{\omega C} \left[ \frac {R \cos \varphi}{(R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}})} - \frac {\frac {1}{\omega C} \sin \varphi}{(R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}})} \right] e ^ {- \frac {t}{R C}} + \frac {U _ {m}}{R C} \left[ \frac {e ^ {j (\omega t + \varphi)}}{(- 2 \omega + \frac {2 j}{R C})} + \frac {e ^ {- j (\omega t + \varphi)}}{(- 2 \omega - \frac {2 j}{R C})} \right] \\ = \frac {1}{\omega C} \frac {U _ {m}}{\sqrt {R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}}}} \left[ \frac {R \cos \varphi}{\sqrt {(R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}})}} + \frac {- \frac {1}{\omega C} \sin \varphi}{\sqrt {(R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}})}} \right] e ^ {- \frac {t}{R C}}. \end{array}
$$

$$
- \frac {1}{\omega C} \cdot \frac {U _ {m}}{\sqrt {R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}}}} \left[ \frac {R \cos (\omega t + \varphi)}{\sqrt {\left(R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}}\right)}} + \frac {- \frac {1}{\omega C} \sin (\omega t + \varphi)}{\sqrt {\left(R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}}\right)}} \right]
$$

在 RC 串联电路中, 其阻抗为

$$
Z = R - \mathrm{j} \frac {1}{\omega C} = | Z | \mathrm{e} ^ {\mathrm{j} \psi}
$$

其中

$$
| Z | = \sqrt {R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}}}, \psi = \arctan \left[ \frac {- 1 / \omega C}{R} \right]
$$

由于

$$
\frac {U _ {m}}{\sqrt {R ^ {2} + \frac {1}{\omega^ {2} C ^ {2}}}} = \frac {U _ {m}}{| Z |} = I _ {m}
$$

所以

$$
\begin{array}{r l} u _ {C} (t) & = \frac {I _ {m}}{\omega C} (\cos \psi \cos \varphi + \sin \psi \sin \varphi) e ^ {- \frac {t}{R C}} \\ & - \frac {I _ {m}}{\omega C} [ \cos \psi \cos (\omega t + \varphi) + \sin \psi \sin (\omega t + \varphi) ] \\ & = \frac {I _ {m}}{\omega C} \cos (\varphi - \psi) e ^ {- \frac {t}{R C}} - \frac {I _ {m}}{\omega C} \cos (\omega t + \varphi - \psi) \end{array}
$$

令 $U_{Cm} = \frac{I_m}{\omega C}$ ，则

$$
u _ {C} (t) = U _ {C m} \cos (\varphi - \psi) \mathrm{e} ^ {- \frac {t}{R C}} - U _ {C m} \cos (\omega t + \varphi - \psi)
$$

由于

$$
i (t) = C \frac {\mathrm{d} u _ {C} (t)}{\mathrm{d} t}
$$

所以

$$
\begin{array}{r l} i (t) & = C \left[ \frac {I _ {m}}{\omega C} \cos (\varphi - \psi) e ^ {- \frac {t}{R C}} \left(- \frac {1}{R C}\right) + \frac {I _ {m}}{\omega C} \sin (\omega t + \varphi - \psi) \cdot \omega \right] \\ & = - \frac {I _ {m}}{R \omega C} \cos (\varphi - \psi) e ^ {- \frac {t}{R C}} + I _ {m} \sin (\omega t + \varphi - \psi) \end{array}
$$

从结果可以看出，电路在接通电源 $u(t)$ 以后 $u_{C}(t)$ 和 $i(t)$ 随时间变化的规律，它们由两部分构成：第一项对应着线性齐次微分方程的通解，称为所求量的暂态分量；第二项对应着线性非齐次微分方程的特解，称为所求量的稳态分量。当 $t \to +\infty$ 时，暂态分量消失，表明过渡过程结束，进入稳定状态。在实际工程中，时间 $t$ 不可能是无限长，我们称 $\tau = RC$ 为时间常数。它是表征过渡过程时间长短的一个物理量，一般当 $t = 3\tau$ 时，就

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/93f9342728b7380e42f9262e0bf7e96f6a2e2067dbb9e4ce3747a151c3fb2802.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/8bf98e9c8a375824189bb14943350bea1319cb2b804de52dadcff10a07ed5296.jpg)


认为过渡过程结束，进入稳定状态.

拉氏变换作为一种数学工具，可以使有关的运算得以简化。同时它也是研究工程实际问题中线性系统特性的有力工具，除了可以用来求解微分方程外，还可以用来建立线性系统的传递函数。

## 小结

为了解决傅氏变换中对原函数 $f(t)$ 的要求过于苛刻的问题，本章从傅氏变换出发，引入指数衰减函数 $\mathrm{e}^{-\beta t}(\beta > 0)$ 和单位阶跃函数 $u(t)$ ，从而放宽了对函数的限制并使之更适合工程实际。由此引出的拉氏变换仍保留了傅氏变换中许多好的性质，而且某些性质（如微分性质、卷积等）比傅氏变换更实用、更方便。另外，拉氏变换仍具有明显的物理意义。它将频率 $\omega$ 变成复频率 $s$ ，从而不仅能刻画函数的振荡频率，而且还能描述振荡幅度的增长（或衰减）速率。

根据拉氏变换与傅氏变换的关系导出的反演积分公式，原则上讲，是一种求拉氏逆变换的通用方法，但当象函数满足一定的条件时可以采用留数法和部分分式法，甚至直接查表求得象原函数。需要注意的是，本章介绍的拉氏变换为单边拉氏变换，相应地还有双边拉氏变换。

本章讨论的主要内容有拉氏变换的概念、拉氏变换的一些基本性质、拉氏逆变换的求解方法及拉氏变换在求解微分方程中的应用。要求理解拉氏变换的概念；熟练运用拉氏变换的一些基本性质；牢固掌握用部分分式法、查表法求拉氏逆变换，会用赫维赛德展开式求逆变换；理解卷积概念及掌握卷积定理；会用拉氏变换求解微分方程。

## 习题六

1. 由拉氏变换的定义求下列函数的拉氏变换，并用查表的方法来验证结果：

(1) $f(t) = \sin t\cos t$ 

(2) $f(t) = \sin \frac{t}{2}$ 

(3) $f(t) = t^2$ 

(4) $f(t) = \mathrm{e}^{-2t}$ 

(5) $f(t) = \sin^2 t$ 

(6) $f(t) = \cosh kt$ 

2. 由拉氏变换的定义求下列函数的拉氏变换：

$$
f (t) = \left\{ \begin{array}{c c} 3, & 0 \leqslant t <   2 \\ - 1, & 2 \leqslant t <   4 \\ 0, & t \geqslant 4 \end{array} \right.
$$

$$
f (t) = \left\{ \begin{array}{l l} 3, & t <   \frac {\pi}{2} \\ \cos t, & t > \frac {\pi}{2} \end{array} \right.
$$

(3) $f(t) = \mathrm{e}^{-2t} + 5\delta (t)$ (4) $f(t) = \cos t\cdot \delta (t) - \sin t\cdot u(t)$ 

3. 设 $f(t)$ 是以 $2\pi$ 为周期的函数，且在一个周期内的表达式为

$$
f (t) = \left\{ \begin{array}{c c} \sin t, & 0 <   t \leqslant \pi \\ 0, & \pi <   t <   2 \pi \end{array} \right.
$$

求 $\mathcal{L}[f(t)]$ .

4. 求下列各图所示周期函数的拉氏变换.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/3c0896742d57f1894e74fe9667e344a290279dc259b111b34a10c4a9b1811394.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/b73f7fad7c21580d2b629015de255118422453e341c3f836e33bb7ecdce21b3c.jpg)



第4题图



5. 利用象函数的微分性质计算下列各式：



(1) $f(t) = t\mathrm{e}^{-3t}\sin 2t$ ，求 $F(s)$



(2) $f(t) = t\int_{0}^{t}\mathrm{e}^{-3t}\sin 2t\mathrm{d}t$ ，求 $F(s)$



(3) $F(s)=\ln\frac{s+1}{s-1}$ ，求 $f(t)$



(4) $f(t) = \int_0^t te^{-3t}\sin 2t\mathrm{d}t$ ，求 $F(s)$



6. 将下列函数 $f(t)$ 的拉氏变换 $F(s)$ 填入表格中.


<table><tr><td></td><td>原函数<eq>f(t)</eq></td><td>象函数<eq>F(s) = \mathcal{L}[f(t)]</eq></td><td></td><td>原函数<eq>f(t)</eq></td><td>象函数<eq>F(s) = \mathcal{L}[f(t)]</eq></td></tr><tr><td>(1)</td><td><eq>e^{2t}\sin t</eq></td><td></td><td>(7)</td><td><eq>u(3t-5)</eq></td><td></td></tr><tr><td>(2)</td><td><eq>e^{-t}u(t)</eq></td><td></td><td>(8)</td><td><eq>t\cos at</eq></td><td></td></tr><tr><td>(3)</td><td><eq>1 + e^{5t}</eq></td><td></td><td>(9)</td><td><eq>\sin(t-a)</eq></td><td></td></tr><tr><td>(4)</td><td><eq>e^{t-3}</eq></td><td></td><td>(10)</td><td><eq>\frac{t}{2a}\sin at</eq></td><td></td></tr><tr><td>(5)</td><td><eq>(t-2)^{2}</eq></td><td></td><td>(11)</td><td><eq>t^{n}e^{at}</eq></td><td></td></tr><tr><td>(6)</td><td><eq>u(1-e^{-t})</eq></td><td></td><td>(12)</td><td><eq>1-te^{t}</eq></td><td></td></tr></table>

7. 利用象函数的积分性质计算下列各式：
(1) $f(t) = \frac{\sin kt}{t}$ ，求 $F(s)$ (2) $f(t) = \frac{e^{-3t}\sin 2t}{t}$ ，求 $F(s)$ (3) $F(s) = \frac{s}{(s^{2}-1)^{2}}$ ，求 $f(t)$ (4) $f(t)=\int_{0}^{t}\frac{e^{-3t}\sin 2t}{t}dt$ ，求 $F(s)$ 

8. 计算下列积分：
(1) $\int_{0}^{+\infty}\frac{e^{-t}-e^{-2t}}{t}dt$ (2) $\int_{0}^{+\infty}\frac{e^{-at}\cos bt-e^{-mt}\cos nt}{t}dt$ (3) $\int_{0}^{+\infty}te^{-2t}dt$ (4) $\int_{0}^{+\infty}te^{-3t}\sin2tdt$ (5) $\int_{0}^{+\infty}t^{3}e^{-t}\sin tdt$ (6) $\int_{0}^{+\infty}\frac{e^{-t}\sin^{2}t}{t}dt$ 

9. 在表格中直接写出 $F(s)$ 的拉氏逆变换 $f(t)$ .

<table><tr><td></td><td>象函数F(s)</td><td>f(t)=<eq>\mathscr{L}^{-1}[F(s)]</eq></td><td></td><td>象函数F(s)</td><td>f(t)=<eq>\mathscr{L}^{-1}[F(s)]</eq></td></tr><tr><td>(1)</td><td><eq>\frac{1}{s^2+9}</eq></td><td></td><td>(4)</td><td><eq>\frac{1}{s^4}</eq></td><td></td></tr><tr><td>(2)</td><td><eq>\frac{1}{(s+1)^4}</eq></td><td></td><td>(5)</td><td><eq>\frac{1}{s+3}</eq></td><td></td></tr><tr><td>(3)</td><td><eq>\frac{2s+3}{s^2+9}</eq></td><td></td><td>(6)</td><td><eq>\frac{s}{(s-1)^2+4}</eq></td><td></td></tr></table>

10. 试用单位阶跃函数表示下列各图所示的函数，并求其拉氏变换.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/1705e3d8bb22643089fd0c7447f8e54e46d646cf02e22409ed2284bcd751a731.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/f28bdd16eda420f07fbabfa4b409458cff8dcd8c4c05955ea9a416749d3e1a82.jpg)


11. 求下列函数的拉氏逆变换：

(1) $\frac{s + 1}{s^2 + s - 6}$ 

(2) $\frac{2s + 5}{s^2 + 4s + 13}$ 

(3) $\frac{s}{(s - a)(s - b)}$ 

(4) $\frac{1}{s^2(s^2 - 1)}$ 

(5) $\frac{s}{s + 2}$ 

(6) $\ln \frac{s^2 - 1}{s^2}$ 

(7) $\frac{s + 2}{(s^2 + 4s + 5)^2}$ 

(8) $\frac{1}{(s^2 + 2s + 2)^2}$ 

(9) $\frac{2s + 1}{s(s + 1)(s + 2)}$ 

(10) $\frac{s}{(s^2 + 1)(s^2 + 4)}$ 

12. 求下列函数在区间 $[0, +\infty)$ 上的卷积：

(1) $1 * 1$ 

(2) $t^{m} * t^{n}(m, n$ 为正整数）

(3) $\sin kt * \sin kt, (k \neq 0)$ 

(4) $t*\mathrm{e}^t$ 

(5) $\sin t * \cos t$ 

(6) $u(t - a)*f(t)(a\geqslant 0)$ 

(7) $t*\sinh t$ 

(8) $\delta (t - a)*f(t)(a\geqslant 0)$ 

13. 利用卷积定理，证明：

(1) $\mathcal{L}\left[\int_{0}^{t}f(t)\mathrm{d}t\right] = \frac{F(s)}{s}$ 

(2) $\mathcal{L}\left[\frac{s}{(s^2 + a^2)^2}\right] = \frac{t}{2a}\sin at$ 

14. 求下列微分方程及方程组的解：

(1) $y' - y = e^{2t}, y(0) = 0$ 

(2) $y'' + 4y' + 3y = e^{-t}, y(0) = y'(0) = 1$ 

(3) $y'' + 3y' + 2y = u(t - 1), y(0) = 0, y'(0) = 1$ 

(4) $y'' - y = 4\sin t + 5\cos 2t, y(0) = -1, y'(0) = -2$ 

(5) $y'' - 2y' + 2y = 2e'\cos t, y(0) = y'(0) = 0$ 

(6) $y'' + y' = e^{2t}, y(0) = y'(0) = y''(0) = 0$ 

(7) $\left\{ \begin{array}{l} x' + y' = 1 \\ x' - y' = t \end{array} \right., x(0) = a, y(0) = b$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/f7388748e6494e831ce0d6b3748de3b1ddb1740129869258b40ddafa9e02df51.jpg)


$$
\left\{ \begin{array}{l} x ^ {\prime} + x - y = e ^ {\prime} \\ y ^ {\prime} + 3 x - 2 y = 2 e ^ {\prime} \end{array} , x (0) = y (0) = 1 \right.
$$

$$
\left\{ \begin{array}{l} (2 x ^ {\prime \prime} - x ^ {\prime} + 9 x) - (y ^ {\prime \prime} + y ^ {\prime} + 3 y) = 0 \\ (2 x ^ {\prime \prime} + x ^ {\prime} + 7 x) - (y ^ {\prime \prime} - y ^ {\prime} + 5 y) = 0 \end{array} , \left\{ \begin{array}{l} x (0) = x ^ {\prime} (0) = 1 \\ y (0) = y ^ {\prime} (0) = 0 \end{array} \right. \right.
$$

$$
\left\{ \begin{array}{l} x ^ {\prime \prime} - x + y + z = 0 \\ x + y + z ^ {\prime \prime} - z = 0, \\ x + y ^ {\prime \prime} - y + z = 0 \end{array} \right. \left\{ \begin{array}{l} x (0) = 1 \\ y (0) = z (0) = x ^ {\prime} (0) = y ^ {\prime} (0) = z ^ {\prime} (0) = 0 \end{array} \right.
$$

15. 求解积分方程 $f(t) = at - \int_{0}^{t}\sin (\tau - t)f(\tau)\mathrm{d}\tau$ . （提示：利用 $f(t)*\sin t = \int_{0}^{t}f(\tau)\sin (t - \tau)\mathrm{d}\tau$ ，然后方程两边取拉氏变换，再利用卷积定理）

16. 设有如图所示的 $RL$ 串联电路，在 $t = t_0$ 时将电路接上直流电源 $E$ ，求电路中的电流 $i(t)$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/a1382249885b7e43195f5b9419411fe063a0281f24d6829e7a55c9226ea60913.jpg)



第16题图


## 第七章 Z 变换

前一章介绍的拉氏变换是研究连续时间函数的重要工具，本章将要介绍的 $Z$ 变换则是研究离散时间函数的重要工具。为使大家对离散函数有一个初步的印象，第一节先介绍离散函数，以后各节再相继引入 $Z$ 变换的概念、 $Z$ 变换的性质、 $Z$ 逆变换及 $Z$ 变换的应用等。

## § 7.1 离散函数

## 一、连续时间函数与离散时间函数

连续时间函数(信号)如图7-1所示,已为我们所熟悉,它的描述函数的定义域是连续的.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/9dae63b05711f12912b6dc70cd735cc9e7192efba1dd4b2f1af8de259803a751.jpg)



图7-1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/ac4c9ac347f2568824090f0ecfebe9518562dbc56dc9b0f42dd752600fb99f57.jpg)



图7-2


离散时间函数的描述函数的定义域是某些离散点的集合,如图7-2所示的离散时间函数 $f(n)$ (n为整数),函数只是在某些离散点上才有意义.这些离散点在时间轴上

可以均匀分布,也可以不均匀分布.
这里我们只讨论均匀分布的离散点.

离散函数可以是连续函数的抽样函数，如图7-3所示， $f(nT_{s})$ 是在 $t = nT_{s}$ 各点的 $f(t)$ 值.

离散函数也可以是非连续函数

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/3909e09800eca153413a560a28b5f9a83ee2d8654ce5694c4bfb8abc5c6f5f91.jpg)



图7-3


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/87c6e03a7b22060f3ad78a69c6505823ca7d765023dee06a6e1b8cd6ae9b33a8.jpg)


的抽样值. 如人口的年平均出生率, 纽约股票市场每天的 Dow-Jones 指数等.

## 二、某些典型的离散时间函数

在离散信号与系统分析中, 常用的基本函数包括单位脉冲序列、单位阶跃序列、正弦序列、指数序列等.

## 1. 单位脉冲序列

单位脉冲序列的定义式为

$$
\delta (n) = \left\{ \begin{array}{l l} 1, & n = 0 \\ 0, & n \neq 0 \end{array} \right.\tag{7-1}
$$

其图形如图7-4所示.序列 $\delta (n)$ 仅在 $n = 0$ 处取单位值，其余 $n\neq 0$ 时均为零.应该注意，单位脉冲函数 $\delta (t)$ 在 $t = 0$ 处可以理解成一个宽度为无穷小，幅度为无穷大，面积为1的窄脉冲，而单位脉冲序列 $\delta (n)$ 在 $n = 0$ 处取有限值1.

根据定义可以得到如下式子：

$$
\delta (n - m) = \left\{ \begin{array}{l l} 1, & n = m \\ 0, & n \neq m \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/a83d59985ce27c6e7caa6d93368fb0c98e1f8af02d1214110e4f02660d0b0916.jpg)



图7-4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/d8e47bff9f9a5c771584032815d7f165dc7e2f16dfb5857bde007af3a166bf97.jpg)



图7-5


称为移位单位脉冲序列，对应的图形如图7-5所示 $(m > 0)$ 

## 2. 单位阶跃序列

单位阶跃序列即为单位阶跃函数的取样函数，定义式为

$$
u (n) = \left\{ \begin{array}{l l} 1, & n \geqslant 0 \\ 0, & n <   0 \end{array} \right.\tag{7-2}
$$

与单位脉冲序列一样有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/c72492f888d5abfb158b0ec010fd4f17ed214174bd87b0854a0fb04b32eb4499.jpg)


它们的图形如图 7-6 所示.

$$
u (n - m) = \left\{ \begin{array}{l l} 1, & n \geqslant m \\ 0, & n <   m \end{array} \right.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/5dd96a43675d29339fff941e421b63b0cf000aee2f0881f294e212965418554f.jpg)



图7-6


由式 $(7-1)$ 、 $(7-2)$ 可得

$$
u (n) = \sum_ {k = 0} ^ {\infty} \delta (n - k)\tag{7 - 3}
$$

和

$$
\delta (n) = u (n) - u (n - 1)\tag{7-4}
$$

## 3. 正弦序列

正弦序列的表示式为

$$
f (n) = A \mathrm{sin} (\omega_ {0} n + \varphi) (\text {或} f (n) = A \mathrm{cos} (\omega_ {0} n + \varphi))\tag{7-5}
$$

式中 $A, \omega_0, \varphi$ 为常数，分别称为正弦序列的振幅、频率、初相。对周期为 $T$ 的正弦函数进行抽样（抽样周期为 $T_s$ ），可得正弦序列

$$
\begin{array}{r l} f (n) & = A \sin \left(\frac {2 \pi}{T} t + \varphi\right) \Big | _ {t = n T _ {s}} \\ & = A \sin \left(\frac {2 \pi}{T} T _ {s} n + \varphi\right) \\ & = A \sin (\omega_ {0} n + \varphi) \qquad (\text {令} \omega_ {0} = \frac {2 \pi}{T / T _ {s}}) \end{array}
$$

对周期 $N = T / T_{s} = 10$ ，初相 $\varphi = 0$ 的正弦序列如图7-7所示，此时 $\omega_0 = \frac{2\pi}{10}$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/1b249753d1bbdeeaccef24440c23a8e20e3338657ab919eea18e1d7bc5f284cd.jpg)



图7-7


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/a57e59d6d8291ec8308826f2f9d05cc0906bb7e884aae5cc822adbdbe72864b5.jpg)


## 4. 指数序列

指数序列的一般表达式为：

$$
f (n) = A \mathrm{e} ^ {s n}\tag{7 - 6}
$$

式中 $A, s$ 可以是实常数，也可以是复常数。根据 $A, s$ 的取值不同，指数序列有以下几种情况：

(1) A 和 s 均为实数, 称为实指数序列;

(2) $A = 1, s = \mathrm{j}\omega_{0}(\omega_{0}$ 为实数), 则

$$
f (n) = \mathrm{e} ^ {\mathrm{j} \omega_ {0} n} = \cos \omega_ {0} n + \mathrm{j} \sin \omega_ {0} n\tag{7 - 7}
$$

称为虚指数序列；

(3) A 和 s 均为复数, 称为一般形式的复指数序列.

设复数 $A = |A| \mathrm{e}^{\mathrm{j}\varphi}, s = \beta + \mathrm{j}\omega_0$ ，并记 $\mathrm{e}^{\beta} = r$ ，则有

$$
\begin{array}{r l} f (n) & = A \mathrm{e} ^ {s n} = | A | \mathrm{e} ^ {\mathrm{j} c} \mathrm{e} ^ {(\beta - | \omega_ {0}) n} = | A | \mathrm{e} ^ {\beta n} \mathrm{e} ^ {\mathrm{j} (\omega_ {0} n + \varphi)} \\ & = | A | r ^ {n} \mathrm{e} ^ {\mathrm{j} (\omega_ {0} n - \varphi)} \\ & = | A | r ^ {n} [ \cos (\omega_ {0} n + \varphi) + \mathrm{j} \sin (\omega_ {0} n + \varphi) ] \end{array}\tag{7 - 8}
$$

可见，复指数序列 $f(n)$ 的实部和虚部均为幅值按指数规律变化的正弦序列.

当 $r > 1$ 时， $f(n)$ 的实部和虚部均为指数增长的正弦序列，如图7-8(a)所示；

当 $r < 1$ 时， $f(n)$ 的实部和虚部均为指数衰减的正弦序列，如图7-8(b)所示；

当 $r = 1$ 时， $f(n)$ 的实部和虚部均为正弦序列.


图7-8


## § 7.2 Z 变换

## 一、Z变换的定义

序列 $f(n)$ 的Z变换定义式如下：

$$
F (z) = \sum_ {n = - \infty} ^ {+ \infty} f (n) z ^ {- n}\tag{7-9}
$$

式中， $z$ 为复数.（7-9）式称为序列 $f(n)$ 的双边 $\mathbf{Z}$ 变换式，可记为

$$
F (z) = \mathcal {Z} [ f (n) ]
$$

$F(z)$ 称为取 $f(n)$ 的 Z 变换.

若 $F(z)$ 为 $f(n)$ 的 $\mathbf{Z}$ 变换，则称 $f(n)$ 为 $F(z)$ 的双边 $\mathbf{Z}$ 逆变换，可记为

$$
f (n) = \mathbb {Z} ^ {- 1} [ F (z) ]
$$

序列的 $Z$ 变换实际上是以序列 $f(n)$ 为加权系数的 $z$ 的幂级数之和. 包含有 $z$ 的正幂项, 也包含有 $z$ 的负幂项. (7-9) 式中, 若 $n$ 取值范围是 0 到 $+\infty$ , 则得序列 $f(n)$ 的单边 $Z$ 变换式, 可记为

$$
F (z) = \mathcal {L} [ f (n) ] = \sum_ {n = 0} ^ {+ \infty} f (n) z ^ {- n}\tag{7 - 10}
$$

$F(z)$ 称为取 $f(n)$ 的单边 $\mathbf{Z}$ 变换（简称 $\mathbf{Z}$ 变换），反之称 $f(n)$ 为 $F(z)$ 的单边 $\mathbf{Z}$ 逆变换（简称 $\mathbf{Z}$ 逆变换）.

显然，如果 $f(n)$ 的定义域为 $[0, +\infty)$ （即 $n \geqslant 0$ ），如令起始时刻为 $n = 0, n < 0$ 时 $f(n)$ 的值为零（这样的信号 $f(n)$ 称为因果信号），则(7-9)式和(7-10)式的结果是完全相同的，与拉氏变换一样，本书只讨论单边 $Z$ 变换，以后若没有特别指明，提到的 $Z$ 变换均指单边 $Z$ 变换.

许多有用的离散时间函数的 Z 变换都可以由 Z 变换的定义式求出，下面列举几例.

例7-1 分别求单位脉冲序列 $\delta(n)$ 、单位阶跃序列 $u(n)$ 、指数序列 $a^{n}u(n)$ 及余弦序列 $(\cos\omega_{0}n) \cdot u(n)$ 的 $Z$ 变换.

解

(1) 根据 Z 变换的定义式(7-10)式, 得单位脉冲序列 $\delta(n)$ 的 Z 变换为

$$
F (z) = \sum_ {n = 0} ^ {+ \infty} \delta (n) z ^ {- n} = 1\tag{7 - 11}
$$

(2) 根据 Z 变换定义式(7-10)式, 得单位阶跃序列 $u(n)$ 的 Z 变换为

$$
F (z) = \sum_ {n = 0} ^ {+ \infty} u (n) z ^ {- n} = \sum_ {n = 0} ^ {+ \infty} z ^ {- n}
$$

上式表明 $F(z)$ 为公比为 $\frac{1}{z}$ 的等比级数的和，若 $|z| > 1$ ，则上述级数收敛，其结果为

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/0387aada47c8641e59bde6d84ff417d9da13664151b53a39b4e46e6557fad124.jpg)


$$
\mathcal {L} [ u (n) ] = \sum_ {n = 0} ^ {+ \infty} z ^ {- n} = \lim _ {n \rightarrow + \infty} \frac {1 - z ^ {- n}}{1 - z ^ {- 1}} = \frac {1}{1 - z ^ {- 1}} = \frac {z}{z - 1}\tag{7 - 12}
$$

在 $z = 1$ 处， $F(z) \to \infty$ ，故称 $z = 1$ 为 $F(z)$ 的极点；而 $z = 0$ 处， $F(z) = 0$ ，故称 $z = 0$ 为 $F(z)$ 的零点.

(3) 指数序列 $a''u(n)$ 的 Z 变换为

$$
\mathcal {L} \left[ a ^ {n} u (n) \right] = \sum_ {n = 1} ^ {+ \infty} a ^ {n} u (n) z ^ {- n} = \sum_ {n = 0} ^ {+ \infty} a ^ {n} z ^ {- n}
$$

上式是一无穷等比级数的求和式，我们已知当 $|z| > |a|$ 时，级数收敛，且

$$
\mathcal {L} \big [ a ^ {n} u (n) \big ] = \frac {1}{1 - \frac {a}{z}} = \frac {z}{z - a}\tag{7 - 13}
$$

若 $a = \mathrm{e}^{\mathrm{j}\omega_0}$ ，当 $|z| > |\mathrm{e}^{\mathrm{j}\omega_0}| = 1$ 时，则有

$$
\mathcal {X} \left[ e ^ {j \omega_ {0} n} u (n) \right] = \frac {z}{z - e ^ {j \omega_ {0}}}\tag{7 - 14}
$$

(4) 余弦序列 $(\cos\omega_{0}n)\cdot u(n)$ 的Z变换

由 $Z$ 变换的定义及(7-14)式，有

$$
\begin{array}{r l} F (z) & = \mathcal {L} [ (\cos \omega_ {0} n) \cdot u (n) ] = \mathcal {L} \left[ \frac {\mathrm{e} ^ {\mathrm{j} \omega_ {0} n} + \mathrm{e} ^ {- \mathrm{j} \omega_ {0} n}}{2} \cdot u (n) \right] \\ & = \frac {1}{2} \{\mathcal {L} [ \mathrm{e} ^ {\mathrm{j} \omega_ {0} n} u (n) ] + \mathcal {L} [ \mathrm{e} ^ {- \mathrm{j} \omega_ {0} n} u (n) ] \} \\ & = \frac {1}{2} \left(\frac {z}{z - \mathrm{e} ^ {\mathrm{j} \omega_ {0}}} + \frac {z}{z - \mathrm{e} ^ {- \mathrm{j} \omega_ {0}}}\right) \\ & = \frac {z (z - \cos \omega_ {0})}{z ^ {2} + 1 - 2 z \cos \omega_ {0}} \\ & = \frac {1 - z ^ {- 1} \cos \omega_ {0}}{1 - 2 z ^ {- 1} \cos \omega_ {0} + z ^ {- 2}} \end{array}
$$

## 二、从抽样函数的拉氏变换引出Z变换

如果把离散函数看成是连续函数的抽样值序列，则 $Z$ 变换可由拉普拉斯变换引入，设连续函数 $f(t)$ 的均匀脉冲抽样函数序列为 $f_{s}(t)$ ，则有

$$
f _ {s} (t) = \sum_ {n = 0} ^ {+ \infty} f (n T) \delta (t - n T)
$$

(7 - 15) 

式中 T 为抽样函数周期. 上式两边取拉氏变换, 得

$$
\mathcal {L} \big [ f _ {s} (t) \big ] = \int_ {0} ^ {+ \infty} f _ {s} (t) \mathrm{e} ^ {- s t} \mathrm{d} t = \int_ {0} ^ {+ \infty} \big [ \sum_ {n = 0} ^ {+ \infty} f (n T) \delta (t - n T) \big ] \mathrm{e} ^ {- s t} \mathrm{d} t
$$

将积分与求和顺序对调，并考虑脉冲函数的筛选性质，便可得到上述抽样函数的拉氏变换

$$
F (s) = \mathscr {L} [ f _ {s} (t) ] = \sum_ {n = 0} ^ {n + s} f (n T) \mathrm{e} ^ {- s n T}
$$

令 $z = e^{x}$ ，并取 $T = 1$ ，则上式化为

$$
F (s) \Big | _ {s = \ln z} = \sum_ {n = 0} ^ {+ \infty} f (n) z ^ {- n}\tag{7 - 16}
$$

比较式 $(7-10)$ 和式 $(7-16)$ ，有

$$
F (s) \Big | _ {s = \ln z} = F (z) \text {或} F (z) \Big | _ {z = e ^ {z}} = F (s)
$$

上式表明，若令均匀抽样函数 $f_{s}(t)$ 的拉氏变换中 $s = \ln z$ ，则和对应的序列 $f(nT)$ 的 $Z$ 变换相等.

## 三、Z变换的存在条件

从上面的例题可以看出, 序列 $f(n)$ 的 $Z$ 变换存在与否, 是需要一定的条件的. 那么, 一个序列究竟要满足什么样的条件, 它的 $Z$ 变换一定存在呢? 下面由定理7.1给出解答.

定理7.1 若序列 $f(n)$ 满足条件：

(1) 在 n<0 时， $f(n)=0$ ;

(2) 对于 $n \geqslant 0$ ，可以找到 M 与 $R_{1}$ 两个正数，使得

$$
\mid f (n) \mid \leqslant M R _ {1} ^ {n}
$$

那么序列 $f(n)$ 的 $Z$ 变换

$$
F (z) = \sum_ {n = 0} ^ {4 - n} f (n) z ^ {- n}
$$

在区域 $|z| > R_{1}$ 上一定存在，右端的级数绝对收敛.

证明 对于 $n \geqslant 0$ ，若可以找到 $M$ 与 $R_{1}$ 两个正数，使得

$$
\mid f (n) \mid \leqslant M R _ {1} ^ {n}
$$

则

$$
\sum_ {n = 0} ^ {+ \infty} | f (n) z ^ {- n} | = \sum_ {n = 0} ^ {+ \infty} | f (n) | | z ^ {- n} | \leqslant \sum_ {n = 0} ^ {+ \infty} M R _ {1} ^ {n} | z | ^ {- n}
$$

上述不等式的右边为一正项无穷等比级数. 如果公比 $\frac{R_1}{|z|} < 1$ ，即 $|z| > R_1$ ，则

$$
\sum_ {n = 0} ^ {+ \infty} M R _ {1} ^ {n} | z | ^ {- n} <   \infty
$$

从而可得

$$
\sum_ {n = 0} ^ {+ \infty} | f (n) z ^ {- n} | <   \infty
$$

故证明了 $f(n)$ 的 $Z$ 变换的级数和在 $|z| > R_{1}$ 区域上绝对收敛 $(|z| > R_{1}$ 称为 $Z$ 变换的收敛域），即 $Z$ 变换一定存在.

## § 7.3 Z 变换的性质

这一节, 我们将介绍 $Z$ 变换的几个基本性质, 它们在 $Z$ 变换的实际应用中都是很有用的. 为了叙述方便, 假定在这些性质中, 凡是要求 $Z$ 变换的函数都满足 $Z$ 变换存在的条件, 在证明这些性质时, 我们不再重述这些条件, 望读者注意.

## 一、线性性质

若 $\alpha, \beta$ 是常数，且

$$
F _ {1} (z) = \mathcal {L} [ f _ {1} (n) ], F _ {2} (z) = \mathcal {L} [ f _ {2} (n) ]
$$

则有

$$
\left. \begin{array}{l} \mathcal {X} [ \alpha f _ {1} (n) + \beta f _ {2} (n) ] = \alpha F _ {1} (z) + \beta F _ {2} (z) \\ \mathcal {Z} ^ {- 1} [ \alpha F _ {1} (z) + \beta F _ {2} (z) ] = \alpha f _ {1} (n) + \beta f _ {2} (n) \end{array} \right\}\tag{7 - 17}
$$

此性质表明, 序列线性组合的 Z 变换等于各序列 Z 变换的线性组合. 根据 Z 变换的定义不难证明, 此处从略.

例7-2 已知 $f_{1}(n) = a^{n}u(n), f_{2}(n) = a^{n}u(n - 1), a > 0$ ，求 $f_{1}(n) - f_{2}(n)$ 的 $Z$ 变换.

解 由于 $\mathcal{X}[f_1(n)] = \frac{z}{z - a}, |z| > a,$ 

$$
\mathcal {L} \big [ f _ {2} (n) \big ] = \sum_ {n = 0} ^ {+ \infty} a ^ {n} u (n - 1) z ^ {- n}
$$

$$
= \sum_ {n = 1} ^ {+ \infty} a ^ {n} z ^ {- n} = \frac {z}{z - a} - 1 = \frac {a}{z - a}, | z | > a
$$

故

$$
\mathcal {I} \left[ f _ {1} (n) - f _ {2} (n) \right] = \frac {z}{z - a} - \frac {a}{z - a} = 1
$$

上述 $f_{1}(n)$ 与 $f_{2}(n)$ 线性组合序列的 $Z$ 变换，因在 $z = a$ 处的极点相互抵消，收敛域扩大至整个 $z$ 平面.

一般来说，叠加后的 $Z$ 变换的收敛域是 $f_{1}(n)$ 与 $f_{2}(n)$ 的收敛域的重叠部分，但当线性组合中出现极点相互抵消的现象时，则收敛域可扩大.

## 二、时移(位移)性质

## (1) 延迟性质(序列右移)

若 $\mathcal{X}[f(n)] = F(z)$ ，则

$$
\mathcal {Z} [ f (n - m) ] = z ^ {- m} F (z) (m \text {为正整数})\tag{7 - 18}
$$

## (2) 超前性质(序列左移)

若 $\mathcal{X}[f(n)] = F(z)$ ，则

$$
\mathcal {L} \big [ f (n + m) \big ] = z ^ {m} \big [ F (z) - \sum_ {k = 0} ^ {m - 1} f (k) z ^ {- k} \big ] (m \text {为正整数})\tag{7-19}
$$

证明

$$
\begin{array}{r l} & {\mathcal {L} \big [ f (n - m) \big ] =  \sum_ {n = 0} ^ {+ \infty} f (n - m) z ^ {- n} \xrightarrow {\text {令} k = n - m}  \sum_ {k = - m} ^ {+ \infty} f (k) z ^ {- (m + k)}} \\ & {\qquad = z ^ {- m}  \sum_ {k = - m} ^ {+ \infty} f (k) z ^ {- k} = z ^ {- m} \big [  \sum_ {k = - m} ^ {- 1} f (k) z ^ {- k} +  \sum_ {k = 0} ^ {+ \infty} f (k) z ^ {- k} \big ]} \end{array}
$$

因为对于 $n < 0, f(n) = 0$ ，即 $f(-1), f(-2), \cdots, f(-m)$ 均为零，故有

$$
\mathcal {L} [ f (n - m) ] = z ^ {- m} F (z)
$$

$$
\begin{array}{r l} (2) \mathcal {L} [ f (n + m) ] & = \sum_ {n = 0} ^ {+ \infty} [ f (n + m) z ^ {- n} ] \xlongequal {\text {令} k = n + m} \sum_ {k = m} ^ {+ \infty} f (k) z ^ {- k + m} \\ & = z ^ {m} \Big [ \sum_ {k = 0} ^ {+ \infty} f (k) z ^ {- k} - \sum_ {k = 0} ^ {m - 1} f (k) z ^ {- k} \Big ] \\ & = z ^ {m} \Big [ F (z) - \sum_ {k = 0} ^ {m - 1} f (k) z ^ {- k} \Big ] \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/da10bd4d065c7202e76282a70cf7cb777f430af45731cc0c7478c8805da7fee1.jpg)


此性质表明了序列在时域位移后的 Z 变换与原 Z 变换的关系.

例7-3 已知某周期序列 $f_{N}(n) = f(n + kN)$ ， $k$ 为整数， $N > 0$ 为周期，主值区序列为 $f_{0}(n)$ . 且有

$$
\mathcal {L} \big [ f _ {0} (n) \big ] = F _ {0} (z) = \sum_ {n = 0} ^ {N - 1} f _ {0} (n) z ^ {- n}, | z | > 1
$$

求 $f_{N}(n)$ 的 $Z$ 变换 $F_{N}(z)$ .

解 $f_{N}(n)$ 实际上可视为 $f_{0}(n)$ 右移 N, 2N, …之后叠加而成，即

$$
f _ {N} (n) = f _ {0} (n) + f _ {0} (n - N) + f _ {0} (n - 2 N) + \dots
$$

利用 Z 变换的时移性质, 由(7-18)式, 可得

$$
F _ {N} (z) = F _ {0} (z) \left[ 1 + z ^ {- N} + z ^ {- 2 N} + \dots \right] = F _ {0} (z) \sum_ {m = 0} ^ {+ \infty} z ^ {- m N}
$$

若 $|z^{-N}| < 1$ （即 $|z| > 1$ ），则方括号内的几何级数收敛，即有

$$
\sum_ {m = 0} ^ {+ \infty} z ^ {- m N} = \frac {z ^ {N}}{z ^ {N} - 1}
$$

故上述周期序列的 $Z$ 变换为

$$
F _ {N} (z) = \frac {z ^ {N}}{z ^ {N} - 1} F _ {0} (z) (\mid z \mid > 1)
$$

例7-4 求 $\delta(n - m)$ 和 $u(n - m)$ 的Z变换 $(m > 0)$ .

解 由于 $\mathcal{X}[\delta(n)] = 1, \mathcal{X}[u(n)] = \frac{z}{z - 1}$ , 根据(7-18)式, 得

$$
\mathcal {L} [ \delta (n - m) ] = z ^ {- m}, \mathcal {L} [ u (n - m) ] = \frac {z ^ {1 - m}}{z - 1}
$$

## 三、Z域微分性质

若 $\mathcal{X}[f(n)] = F(z)$ ，则

$$
\mathcal {Z} [ n f (n) ] = - z \frac {\mathrm{d}}{\mathrm{d} z} F (z)\tag{7 - 20}
$$

证明 由定义知

$$
F (z) = \sum_ {n = 0} ^ {+ \infty} f (n) z ^ {- n}
$$

上式两边对 $z$ 求导，则有

$$
\frac {\mathrm{d} F (z)}{\mathrm{d} z} = \frac {\mathrm{d}}{\mathrm{d} z} \sum_ {n = 0} ^ {+ \infty} f (n) z ^ {- n}
$$

变换求和与求导的顺序，则上式变为

$$
\begin{array}{r l} \frac {\mathrm{d} F (z)}{\mathrm{d} z} & = \sum_ {n = 0} ^ {+ \infty} f (n) \frac {\mathrm{d}}{\mathrm{d} z} z ^ {- n} = \sum_ {n = 0} ^ {+ \infty} f (n) \cdot (- n) \cdot z ^ {- n - 1} \\ & = - z ^ {- 1} \sum_ {n = 0} ^ {+ \infty} n f (n) z ^ {- n} = - z ^ {- 1} \mathcal {L} [ n f (n) ] \end{array}
$$

故有

$$
\mathcal {L} [ n f (n) ] = - z \frac {\mathrm{d}}{\mathrm{d} z} F (z)
$$

由(7-20)式还可推出

$$
\mathcal {L} [ n ^ {k} f (n) ] = \left[ - z \frac {\mathrm{d}}{\mathrm{d} z} \right] ^ {k} F (z)
$$

式中符号 $\left[-z\frac{\mathrm{d}}{\mathrm{d}z}\right]^k F(z)$ 表示

$$
\underbrace {- z \frac {\mathrm{d}}{\mathrm{d} z} \left\{- z \frac {\mathrm{d}}{\mathrm{d} z} \cdots \left[ - z \frac {\mathrm{d}}{\mathrm{d} z} F (z) \right] \right\}} _ {k \text {个}}
$$

的计算.

例7-5 已知 $\mathcal{X}[a^n u(n)] = F(z) = \frac{z}{z - a}$ ，求序列 $n \cdot a^n u(n)$ 的 $Z$ 变换.

解 由式(7-20)得

$$
\begin{array}{r l} \mathcal {Z} [ n a ^ {\prime \prime} u (n) ] & = - z \frac {\mathrm{d}}{\mathrm{d} z} F (z) \\ & = - z \frac {\mathrm{d}}{\mathrm{d} z} \left(\frac {z}{z - a}\right) = \frac {z a}{(z - a) ^ {2}} \end{array}
$$

四、Z域尺度变换性质

若 $\mathcal{L}[f(n)] = F(z), |z| > 1$ ，则当 $a$ 为常数时，有

$$
\mathcal {X} \big [ a ^ {n} f (n) \big ] = F \Big (\frac {z}{a} \Big), \left| \frac {z}{a} \right| > R\tag{7 - 21}
$$

证明 由于

$$
\mathcal {L} \left[ a ^ {n} f (n) \right] = \sum_ {n = 0} ^ {+ \infty} a ^ {n} f (n) z ^ {- n} = \sum_ {n = 0} ^ {+ \infty} f (n) \left(\frac {z}{a}\right) ^ {- n}
$$

所以有

$$
\mathcal {X} [ a ^ {n} f (n) ] = F \left(\frac {z}{a}\right)
$$

该尺度变换性质表明序列 $f(n)$ 乘以指数序列 $a^n$ 相应于 $z$ 平面的尺度变化为 $\left(\frac{z}{a}\right)$ .

利用这一结果，可求得当 $a = \mathrm{e}^{\mathrm{j}\omega_0}$ 时，有

$$
\mathcal {X} \left[ e ^ {i \omega_ {0} n} f (n) \right] = F \left(\frac {z}{e ^ {i \omega_ {0}}}\right)
$$

若 $f(n) = u(n)$ ，则有

$$
\mathcal {L} \left[ \mathrm{e} ^ {\mathrm{j} \omega_ {0} n} u (n) \right] = \frac {z / \mathrm{e} ^ {\mathrm{j} \omega_ {0}}}{(z / \mathrm{e} ^ {\mathrm{j} \omega_ {0}}) - 1} = \frac {z}{z - \mathrm{e} ^ {\mathrm{j} \omega_ {0}}}
$$

$\mathcal{X}[u(n)] = \frac{z}{z - 1}$ 的极点为 $z = 1$ ，而 $\mathcal{X}[\mathrm{e}^{\mathrm{j}\omega_0n}u(n)]$ 的极点为 $z = \mathrm{e}^{\mathrm{j}\omega_0}$ ，相当于原极点逆时针旋转了 $\omega_0$ 弧度角.

一般来说，用 $\mathrm{e}^{\mathrm{i}\omega_0n}$ 乘以序列 $f(n)$ ，其Z变换的极点与原极点相比，幅值不变，但相角增加了 $\omega_0$ 弧度，因此式(7-21)又称为频移性质.

## 五、时域卷积性质

已知 $\mathcal{X}[f_1(n)] = F_1(z),\mathcal{X}[f_2(n)] = F_2(z)$ ，且 $f_{1}(n),f_{2}(n)$ 为因果序列，则有

$$
\mathcal {X} \left[ f _ {1} (n) * f _ {2} (n) \right] = F _ {1} (z) \cdot F _ {2} (z)\tag{7 - 21}
$$

证明 根据 $Z$ 变换的定义有

$$
\begin{array}{r l} \mathcal {L} [ f _ {1} (n) * f _ {2} (n) ] & = \sum_ {n = 0} ^ {\infty} \left[ \sum_ {m = - \infty} ^ {+ \infty} f _ {1} (m) f _ {2} (n - m) \right] z ^ {- n} \\ & = \sum_ {n = 0} ^ {\infty} \left[ \sum_ {m = 0} ^ {n} f _ {1} (m) f _ {2} (n - m) \right] z ^ {- n} \end{array}
$$

从上面这个求和式子可以看出，求和区域如图7-9阴影部分所示，由于绝对收敛，变换求和次序，即

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/47ffd06e92847a75b7136ff388c49d846136ca8beca450f43108fe6fb2ab82e1.jpg)



图7-9


$$
\begin{array}{r l} \mathcal {L} [ f _ {1} (n) * f _ {2} (n) ] & = \sum_ {m = 0} ^ {+ \infty} f _ {1} (m) \Big [ \sum_ {n = m} ^ {+ \infty} f _ {2} (n - m) z ^ {- n} \Big ] \\ & \xlongequal {\text {令} k = n - m} \sum_ {m = 0} ^ {+ \infty} f _ {1} (m) \Big [ \sum_ {k = 0} ^ {+ \infty} f _ {2} (k) z ^ {- k - m} \Big ] \\ & = \sum_ {m = 0} ^ {+ \infty} f _ {1} (m) z ^ {- m} \sum_ {k = 0} ^ {+ \infty} f _ {2} (k) z ^ {- k} \\ & = F _ {1} (z) F _ {2} (z) \end{array}
$$

上式表明,两时间因果序列卷积的 Z 变换等于该两序列 Z 变换的积,此特性在 Z 变换的应用中是十分重要的.

例7-6 求下列两序列的卷积的 $Z$ 变换

$$
f _ {1} (n) = u (n), f _ {2} (n) = a ^ {n} u (n) - a ^ {n - 1} u (n - 1), | a | <   1
$$

解 利用 Z 变换的卷积性质先求两序列的 Z 变换

$$
F _ {1} (z) = \mathcal {X} [ u (n) ] = \frac {z}{z - 1}, | z | > 1
$$

利用 Z 变换的时移性质, 可得

$$
\begin{array}{r l} F _ {2} (z) & = \mathcal {X} [ a ^ {n} u (n) - a ^ {n - 1} u (n - 1) ] \\ & = \mathcal {X} [ a ^ {n} u (n) ] - z ^ {- 1} \mathcal {X} [ a ^ {n} u (n) ] \\ & = (1 - z ^ {- 1}) \frac {z}{z - a} = \frac {z - 1}{z - a}, | z | > | a | \end{array}
$$

于是

$$
\begin{array}{r l} \mathcal {L} [ f _ {1} (n) * f _ {2} (n) ] & = F _ {1} (z) F _ {2} (z) \\ & = \frac {z}{z - 1} \cdot \frac {z - 1}{z - a} = \frac {z}{z - a}, \quad | z | > | a | \end{array}
$$

## § 7.4 Z 逆变换

由已知 $F(z)$ 及其收敛域求对应的 $f(n)$ 的运算，称为 $\mathbf{Z}$ 逆变换，记为

$$
f (n) = \mathcal {L} ^ {- 1} [ F (z) ]
$$

求 Z 逆变换有三种方法: 幂级数展开法(长除法), 部分分式法, 留数法.

## 一、幂级数展开法

根据 $Z$ 变换的定义 $F(z) = \sum_{n=0}^{+\infty} f(n) z^{-n}$ , 若把已知的 $F(z)$ 在给定的收敛域内展开成 $z$ 的幂级数之和, 则该级数的各系数就是离散序列 $f(n)$ 的对应项.

$F(z)$ 一般为有理分式，表达式为 $F(z) = \frac{N(z)}{M(z)}$ ，用代数学中的长除法就可求得 $f(n)$ 

例7-7 求 $F(z) = \frac{10z}{z^2 - 3z + 2}$ 的 $Z$ 逆变换，收敛域为 $|z| > 2$ .

解 将 $F(z)$ 的分子分母按 $z$ 的降幂排列，用长除法求解，有

$$
\begin{array}{r l} z ^ {2} - 3 z + 2 & \frac {1 0 z ^ {- 1} + 3 0 z ^ {- 2} + 7 0 z ^ {- 3}}{1 0 z} \\ & \frac {1 0 z - 3 0 + 2 0 z ^ {- 1}}{3 0 - 2 0 z ^ {- 1}} \\ & \frac {3 0 - 9 0 z ^ {- 1} + 6 0 z ^ {- 2}}{7 0 z ^ {- 1} - 6 0 z ^ {- 2}} \\ & \frac {7 0 z ^ {- 1} - 2 1 0 z ^ {- 2} + 1 4 0 z ^ {- 3}}{1 5 0 z ^ {- 2} - 1 4 0 z ^ {- 3}} \\ & \vdots \end{array}
$$

得 $F(z) = 10z^{-1} + 30z^{-2} + 70z^{-3} + 150z^{-4} + \dots$ 

因此有 $f(0) = 0, f(1) = 10, f(2) = 30, f(3) = 70, f(4) = 150, \cdots$ 

利用幂级数展开法求 $Z$ 逆变换，方法简单、直观，但有时不易得到 $f(n)$ 的通式.

## 二、部分分式法

当 $F(z)$ 表达式为有理分式时，可用部分分式法求其 $Z$ 逆变换，即先将 $F(z) / z$ 展开成部分分式之和 $\sum_{m} \frac{A_m}{z - z_m}$ ，然后再乘以 $z$ ，则有 $F(z) = \sum_{m} \frac{A_m z}{z - z_m}$ . 再对每一项作 $Z$ 逆变换，即可得 $f(n)$ . 这同用部分分式法求拉氏逆变换是很相似的，区别是 $Z$ 逆变换要先将象函数除以 $z$ ，展开成部分分式之和，再乘以 $z$ . 原因是常用指数函数 $Z$ 变换的形式为 $\frac{z}{z - a}$ ，这一点读者务必引起注意.

如对例7-7用部分分式法求解 $F(z)$ 的 $Z$ 逆变换有

$$
F (z) = \frac {1 0 z}{z ^ {2} - 3 z + 2} = \frac {1 0 z}{(z - 1) (z - 2)}
$$

将 $F(z) / z$ 展开成部分分式

$$
\frac {F (z)}{z} = \frac {- 1 0}{z - 1} + \frac {1 0}{z - 2}
$$

则

$$
F (z) = \frac {- 1 0 z}{z - 1} + \frac {1 0 z}{z - 2}
$$

$$
\mathcal {L} ^ {- 1} \left[ \frac {- 1 0 z}{z - 1} \right] = - 1 0 u (n)
$$

$$
\mathcal {Z} ^ {- 1} \left[ \frac {1 0 z}{z - 2} \right] = 1 0 \cdot 2 ^ {n} \cdot u (n)
$$

故有

$$
f (n) = 1 0 \cdot 2 ^ {n} \cdot u (n) - 1 0 u (n) = 1 0 (2 ^ {n} - 1) u (n)
$$

由上式可得

$$
f (0) = 0, f (1) = 1 0, f (2) = 3 0, f (3) = 7 0, f (4) = 1 5 0, \dots
$$

结果与用长除法相同,不过那里很难给出 $f(n)$ 的通解.

与拉氏变换一样，如果 $\frac{F(z)}{z}$ 中除有 $M$ 个一阶极点外，尚有 $z = z_{M + 1}$ 为一个 $L$ 阶的高阶极点存在，则可将 $\frac{F(z)}{z}$ 分解成如下形式：

$$
F (z) = \sum_ {m = 1} ^ {M} \frac {A _ {m} z}{z - z _ {m}} + \sum_ {i = 1} ^ {L} \frac {B _ {i} z}{(z - z _ {M + 1}) ^ {i}}\tag{7-22}
$$

式中

$$
A _ {m} = \left[ (z - z _ {m}) \frac {F (z)}{z} \right] \Big | _ {z = z _ {m}} \quad (m = 1, 2, \dots , M)\tag{7 - 23}
$$

$$
B _ {i} = \frac {1}{(L - i) !} \left\{\frac {\mathrm{d} ^ {l - i}}{\mathrm{d} z ^ {l - i}} \left[ (z - z _ {M + 1}) ^ {L} \frac {F (z)}{z} \right] \right\} \Big | _ {z = z _ {M + 1}}\tag{7 - 24}
$$

确定了 $A_{m}$ 与 $B_{i}$ 之后， $F(z)$ 的 $Z$ 逆变换可由附录Ⅲ所列的表中直接查出.

例7-8 求 $F(z) = \frac{z^2 + 2}{(z - 1)(z - 2)}$ 的 $Z$ 逆变换，收敛域为 $|z| > 2$ .

解 由于 $\frac{F(z)}{z}$ 的极点全为一阶极点，可展开为

$$
\frac {F (z)}{z} = \frac {z ^ {2} + 2}{z (z - 1) (z - 2)} = \frac {A _ {1}}{z} + \frac {A _ {2}}{z - 1} + \frac {A _ {3}}{z - 2}
$$

由式(7-23)求 $A_{1}, A_{2}, A_{3}$ ，得

$$
A _ {1} = \left[ z \cdot \frac {F (z)}{z} \right] \Big | _ {z = 0} = 1
$$

$$
A _ {2} = \left[ (z - 1) \cdot \frac {F (z)}{z} \right] \Big | _ {z = 1} = - 3
$$

$$
A _ {3} = \left[ (z - 2) \cdot \frac {F (z)}{z} \right] \Big | _ {z = 2} = 3
$$

从而得

$$
\frac {F (z)}{z} = \frac {1}{z} - \frac {3}{z - 1} + \frac {3}{z - 2}
$$

所以

$$
F (z) = 1 - \frac {3 z}{z - 1} + \frac {3 z}{z - 2}
$$

又由于

$$
\mathcal {L} [ \delta (n) ] = 1
$$

$$
\mathcal {I} [ u (n) ] = \frac {z}{z - 1}, | z | > 1
$$

$$
\mathcal {X} [ 2 ^ {n} u (n) ] = \frac {z}{z - 2}, | z | > 2
$$

所以得 $F(z)$ 的象原函数为

$$
f (n) = \delta (n) - 3 \cdot u (n) + 3 \cdot (2) ^ {n} \cdot u (n)
$$

收敛域为公共部分 $|z| > 2$ 

例7-9 求 $F(z) = \frac{z + 2}{(z - 1)(z - 2)^2}$ 的 $Z$ 逆变换，收敛域为 $|z| > 2$ .

解 由于 $\frac{F(z)}{z}$ 的极点 $z = 0, z = 1$ 为一阶极点， $z = 2$ 为二阶极点，由式(7-23)和式(7-24)可将 $\frac{F(z)}{z}$ 展开为

$$
\begin{array}{r l} \frac {F (z)}{z} & = \frac {z + 2}{z (z - 1) (z - 2) ^ {2}} = \frac {A _ {1}}{z} + \frac {A _ {2}}{z - 1} + \frac {B _ {1}}{z - 2} + \frac {B _ {2}}{(z - 2) ^ {2}} \\ & = - \frac {\frac {1}{2}}{z} + \frac {3}{z - 1} - \frac {\frac {5}{2}}{z - 2} + \frac {2}{(z - 2) ^ {2}} \end{array}
$$

所以

$$
F (z) = - \frac {1}{2} + \frac {3 z}{z - 1} - \frac {\frac {5}{2} z}{z - 2} + \frac {2 z}{(z - 2) ^ {2}}
$$

上式右边最后一个分式的 Z 逆变换查附录Ⅲ可知

$$
\mathcal {L} [ n \cdot 2 ^ {n} \cdot u (n) ] = \frac {2 z}{(z - 2) ^ {2}}, | z | > 2
$$

所以得 $F(z)$ 的象原函数为

$$
f (n) = - \frac {1}{2} \delta (n) + 3 \cdot u (n) - \frac {5}{2} \cdot (2) ^ {n} \cdot u (n) + n \cdot 2 ^ {n} \cdot u (n)
$$

## 三、留数法

已知序列 $f(n)$ 的 $Z$ 变换为

$$
F (z) = \sum_ {n = 0} ^ {+ \infty} f (n) z ^ {- n}
$$

其收敛域为 $|z| > R (R > 0$ 为实数），如图7-10中阴影部分所示.其逆变换可以根据复变函数中的柯西积分定理求得.将上式两边同乘以 $z^{k - 1}$ ，并沿围线 $c$ 积分（见图7-10)，得

$$
\frac {1}{2 \pi \mathrm{j}} \oint_ {c} F (z) z ^ {k - 1} \mathrm{d} z = \frac {1}{2 \pi \mathrm{j}} \oint_ {c} \sum_ {n = 0} ^ {+ \infty} f (n) z ^ {- n + k - 1} \mathrm{d} z
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/5cea29bca313102a71a538a34a2424bb63d6b6c3efeab2f2a5125c239ac6e9d9.jpg)


此处 $c$ 是在收敛域内包围坐标原点的反时针方向的围线. 交换上式右边求和与积分的顺序, 则上式可写为

图7-10

$$
\frac {1}{2 \pi \mathrm{j}} \oint_ {c} F (z) z ^ {k - 1} \mathrm{d} z = \sum_ {n = 0} ^ {+ \infty} f (n) \frac {1}{2 \pi \mathrm{j}} \oint_ {c} z ^ {- n + k - 1} \mathrm{d} z\tag{7 - 25}
$$

当 $k \geqslant n + 1$ 时，函数 $z^{-n + k - 1}$ 在封闭曲线 $c$ 上及其所包围的单连通区域内解析，则有

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/aebdaa7ac1140ece021d7cf2c1747823fcf256d4bdf9bd3aed1efda6e7f3ecd3.jpg)


$$
\frac {1}{2 \pi \mathrm{j}} \oint_ {c} z ^ {- n + k - 1} \mathrm{d} z = 0
$$

当 $k \leqslant n$ 时， $z^{-n + k - 1}$ 在区域内除原点外是解析的，作一个以原点为中心，适当小的 $\rho$ 为半径的圆 $c_{R}$ ，使 $c_{R}$ 在 $c$ 内。由柯西积分定理的推论可知：

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{j}} \oint_ {\epsilon} z ^ {- n + k - 1} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{j}} \oint_ {c _ {R}} z ^ {- n - k - 1} \mathrm{d} z \\ & = \frac {1}{2 \pi \mathrm{j}} \oint_ {c _ {R}} (\rho e ^ {\mathrm{j} \theta}) ^ {- n + k - 1} \mathrm{d} (\rho e ^ {\mathrm{j} \theta}) \\ & = \frac {1}{2 \pi \mathrm{j}} \int_ {0} ^ {2 \pi} (\rho e ^ {\mathrm{j} \theta}) ^ {- n + k - 1} \rho e ^ {\mathrm{j} \theta} \mathrm{j} \mathrm{d} \theta \\ & = \frac {1}{2 \pi} \rho^ {- n + k} \int_ {0} ^ {2 \pi} e ^ {\mathrm{j} \theta (- n + k)} \mathrm{d} \theta \\ & = \left\{ \begin{array}{l l} 1, k = n \\ \frac {1}{2 \pi \mathrm{j} (k - n)} \rho^ {- n + k} e ^ {\mathrm{j} (k - n) \theta} \Big | _ {0} ^ {2 \pi}, k <   n \\ 0, k <   n \end{array} \right. \\ & = \left\{ \begin{array}{l l} 1, k = n \\ 0, k <   n \end{array} \right. \end{array}
$$

综上可知

$$
\frac {1}{2 \pi \mathrm{j}} \oint_ {c} z ^ {- n + k - 1} \mathrm{d} z = \left\{ \begin{array}{l l} 1, & k = n \\ 0, & k \neq n \end{array} \right.
$$

故(7-25)式等号右边各项仅当 $k = n$ 时， $f(n)$ 的系数不为零，于是

$$
f (n) = \frac {1}{2 \pi \mathrm{j}} \oint_ {c} F (z) z ^ {n - 1} \mathrm{d} z\tag{7-26}
$$

(7-26)式就是求 $Z$ 逆变换的围线积分表示式. 借助于留数定理, 可得上述围线积分等于围线所包含的 $F(z)x^{n-1}$ 的所有极点的留数之和, 即

$$
f (n) = \sum_ {m} \operatorname{Res} [ F (z) \cdot z ^ {n - 1} ] \Big | _ {z = \tau_ {m}}\tag{7 - 27}
$$

其中 $z_{m}$ 是围线 $c$ 内 $F(z)z^{n - 1}$ 的极点， $\operatorname {Res}[F(z)\cdot z^{n - 1}]\Big|_{z = z_m}$ 为极点 $z_{m}$ 的留数.

一般来说，若 $F(z)z^{n - 1}$ 可以表示成 $z$ 的有理分式，此时留数可按如下方式计算：

如果 $F(z)z^{n - 1}$ 在 $z = z_{m}$ 是一阶极点，则有

$$
\operatorname{Res} \left[ F (z) \cdot z ^ {n - 1} \right] \Big | _ {z = z _ {m}} = \left[ (z - z _ {m}) F (z) z ^ {n - 1} \right] \Big | _ {z = z _ {m}}\tag{7 - 28}
$$

如果 $F(z)z^{n - 1}$ 在 $z = z_{m}$ 处有 $L$ 阶极点，则有

$$
\left. \operatorname{Res} [ F (z) z ^ {n - 1} ] \right| _ {z = z _ {m}} = \frac {1}{(L - 1) !} \left\{\frac {\mathrm{d} ^ {L - 1}}{\mathrm{d} z ^ {L - 1}} [ (z - z _ {m}) ^ {L} F (z) z ^ {n - 1} ] \right\} \Bigg | _ {z = z _ {m}}\tag{7 - 29}
$$

例7-10 求 $F(z) = \frac{5z}{7z - 3z^2 - 2}$ 的 $Z$ 逆变换，其收敛域为 $|z| > 2$ .

解 由式(7-27)和式(7-28)知， $F(z)$ 的逆变换为

$$
\begin{array}{r l} f (n) & = \sum_ {m} \mathrm{Res} [ F (z) z ^ {n - 1} ] \Big | _ {z = z _ {m}} \\ & = \sum_ {m} \mathrm{Res} \left[ \frac {- \frac {5}{3} z ^ {n}}{(z - \frac {1}{3}) (z - 2)} \right] \Big | _ {z = z _ {m}} \\ & = \left[ \frac {- \frac {5}{3} z ^ {n}}{z - 2} \right] \Big | _ {z = \frac {1}{3}} + \left[ \frac {- \frac {5}{3} z ^ {n}}{z - \frac {1}{3}} \right] \Big | _ {z = 2} \\ & = \left(\frac {1}{3}\right) ^ {n} - 2 ^ {n} \quad (n \geqslant 0) \end{array}
$$

或写成

$$
f (n) = \left[ \left(\frac {1}{3}\right) ^ {n} - 2 ^ {n} \right] u (n)
$$

值得注意的是，求极点的函数不是 $F(z)$ ，而是 $F(z) \cdot z^{n-1}$ ，有时要讨论 $n (n \geqslant 0)$ 的情况，如对

$$
F (z) = \frac {z - 0 . 5}{z + 0 . 5}
$$

当 $n = 0$ 时， $F(z) \cdot z^{n-1} = F(z) \cdot z^{-1} = \frac{z - 0.5}{z + 0.5} \cdot \frac{1}{z}$ 有两个一阶极点 $\left\{ \begin{array}{l} z_1 = 0 \\ z_2 = -0.5 \end{array} \right.$ . 当 $n \geqslant 1$ 时，只有一个一阶极点 $z = -0.5$ .

为了说明讨论 $n(n \geqslant 0)$ 取值的必要性，我们再用留数法来求例7-9的Z逆变换.由式(7-27)得

$$
f (n) = \sum_ {m} \operatorname{Res} [ F (z) \cdot z ^ {n - 1} ] \Big | _ {z = z _ {m}} = \sum_ {m} \operatorname{Res} \left[ \frac {(z + 2) z ^ {n - 1}}{(z - 1) (z - 2) ^ {2}} \right] \Big | _ {z = z _ {m}}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/10414f3e22e07f8f52ddb0121807dafc654887085fb266281b825ace942780ac.jpg)


当 $n = 0$ 时

$$
F (z) \cdot z ^ {n - 1} \Big | _ {n = 0} = \frac {(z + 2)}{z (z - 1) (z - 2) ^ {2}}
$$

所以

$$
\begin{array}{r l} f (0) & = \left[ z \cdot \frac {(z + 2)}{z (z - 1) (z - 2) ^ {2}} \right] \Big | _ {z = 0} + \left[ (z - 1) \cdot \frac {(z + 2)}{z (z - 1) (z - 2) ^ {2}} \right] \Big | _ {z = 1} \\ & \quad + \frac {1}{(2 - 1) !} \left\{\frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - 2) ^ {2} \cdot \frac {(z + 2)}{z (z - 1) (z - 2) ^ {2}} \right] \right\} \Big | _ {z = 2} \\ & = - \frac {1}{2} + 3 - \frac {5}{2} \end{array}
$$

当 $n \geqslant 1$ 时

$$
F (z) \cdot z ^ {n - 1} = \frac {(z + 2) z ^ {n - 1}}{(z - 1) (z - 2) ^ {2}} = \frac {z ^ {n} + 2 \cdot z ^ {n - 1}}{(z - 1) (z - 2) ^ {2}}
$$

所以

$$
\begin{array}{r l} f (n) & = \left[ (z - 1) \cdot \frac {z ^ {n} + 2 \cdot z ^ {n - 1}}{(z - 1) (z - 2) ^ {2}} \right] \Big | _ {z = 1} + \frac {1}{(2 - 1) !} \left\{\frac {\mathrm{d}}{\mathrm{d} z} \left[ (z - 2) ^ {2} \cdot \frac {z ^ {n} + 2 \cdot z ^ {n - 1}}{(z - 1) (z - 2) ^ {2}} \right] \right\} \Big | _ {z = 2} \\ & = 3 + n \cdot 2 ^ {n} - \frac {5}{2} \cdot 2 ^ {n} = 3 \cdot u (n) + n \cdot 2 ^ {n} \cdot u (n) - \frac {5}{2} \cdot (2) ^ {n} \cdot u (n) \end{array}
$$

显然上式当 $n = 0$ 时，值为 $3 - \frac{5}{2}$ ，与实际不符。综合上述两种情况，当 $n \geqslant 0$ 时，有

$$
f (n) = - \frac {1}{2} \delta (n) + 3 \cdot u (n) + n \cdot 2 ^ {n} \cdot u (n) - \frac {5}{2} \cdot (2) ^ {n} \cdot u (n)
$$

与部分分式法计算的结果一致.

总之，在今后的实际工作中，应视具体问题而确定求法.

## § 7.5 Z 变换在离散系统中的应用

Z 变换在离散系统分析中得到广泛的应用. 描述线性时不变离散系统的数学模型是常系数线性差分方程. 本节将利用 Z 变换来解常系数线性差分方程.

利用 $Z$ 变换的时移性质可把差分方程变成代数方程，然后求出待求量的 $Z$ 变换表达式，再经逆变换得到原差分方程的解。用 $Z$ 变换求解差分方程的方法与用拉氏变换解微分方程的过程是类似的。下面举例说明求解差分方程的具体方法。

例7-11 某离散系统的差分方程为

$$
y (n) - 0. 5 y (n - 1) = \delta (n)
$$

求 $y(n)$ 

解 设 $\mathcal{X}[y(n)] = Y(z)$ ，对差分方程的两边取 $Z$ 变换，并由 $Z$ 变换的时移性质，得

$$
\mathcal {Z} [ y (n) ] - 0. 5 \mathcal {Z} [ y (n - 1) ] = \mathcal {Z} [ \delta (n) ]
$$

即

$$
Y (z) - 0. 5 Y (z) \cdot z ^ {- 1} = 1
$$

这便是含未知量 $Y(z)$ 的代数方程，整理后解出 $Y(z)$ ，得

$$
Y (z) = \frac {z}{z - 0 . 5}
$$

这便是所求函数的 $Z$ 变换，取它的逆变换便可以得出所求函数 $y(n)$ 。由 $Z$ 变换的尺度变换性质

$$
\mathcal {L} \left[ a ^ {n} \cdot u (n) \right] = \frac {z}{z - a}
$$

可知

$$
y (n) = (0. 5) ^ {n} \cdot u (n)
$$

这便是所求差分方程的解.

例7-12 求以下差分方程的解

$$
y (n) + 2 y (n - 1) = (n - 2) \cdot u (n)
$$

解 设 $\mathcal{Z}[y(n)] = Y(z)$ ，对差分方程的两边取 $Z$ 变换，并由 $Z$ 变换的时移性质，得

$$
\mathcal {L} [ y (n) ] + 2 \mathcal {L} [ y (n - 1) ] = \mathcal {L} [ (n - 2) \cdot u (n) ]
$$

其中

$$
\mathcal {L} [ (n - 2) u (n) ] = \frac {z}{(z - 1) ^ {2}} - \frac {2 z}{z - 1} = \frac {- 2 z ^ {2} + 3 z}{z - 1}
$$

从而得

$$
Y (z) + 2 Y (z) \cdot z ^ {- 1} = \frac {- 2 z ^ {2} + 3 z}{(z - 1) ^ {2}}
$$

这便是含未知量 $Y(z)$ 的代数方程. 整理后解出 $Y(z)$ , 得

$$
Y (z) = \frac {(- 2 z + 3) z ^ {2}}{(z + 2) (z - 1) ^ {2}}
$$

这便是所求函数的 $Z$ 变换. 取它的逆变换便可以得出所求函数 $y(n)$ .

现在我们采用留数法来求其 $Z$ 逆变换. 由(7-27)式知, $Y(z)$ 的逆变换为

$$
\begin{array}{r l} y (n) & = \sum_ {m} \operatorname{Res} [ Y (z) z ^ {n - 1} ] \Big | _ {z = z _ {m}} \\ & = \sum_ {m} \operatorname{Res} \left[ \frac {(- 2 z + 3) z ^ {n + 1}}{(z + 2) (z - 1) ^ {2}} \right] \Big | _ {z = z _ {m}} \end{array}
$$

$Y(z)\cdot z^{n - 1}$ 在一阶极点 $z = -2$ 处的留数为

$$
\operatorname{Res} [ Y (z) \cdot z ^ {n - 1} ] \Big | _ {z = - 2} = \left[ \frac {(- 2 z + 3) z ^ {n + 1}}{(z - 1) ^ {2}} \right] \Big | _ {z = - 2} = \frac {7}{9} \cdot (- 2) ^ {n + 1}
$$

$Y(z)\cdot z^{n - 1}$ 在二阶极点 $z = 1$ 处的留数为

$$
\begin{array}{r l} & \mathrm{Res} [ Y (z) \cdot z ^ {n - 1} ] \Big | _ {z = 1} = \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {(- 2 z + 3) z ^ {n + 1}}{z + 2} \right] \Big | _ {z = 1} \\ & \quad = \left\{z ^ {n + 1} \cdot \frac {\mathrm{d}}{\mathrm{d} z} \left[ \frac {(- 2 z + 3)}{z + 2} \right] + \frac {- 2 z + 3}{z + 2} \cdot \frac {\mathrm{d}}{\mathrm{d} z} z ^ {n + 1} \right\} \Big | _ {z = 1} \\ & \quad = \left\{\left[ \frac {- 2}{z + 2} + \frac {2 z - 3}{(z + 2) ^ {2}} \right] z ^ {n + 1} + \frac {- 2 z + 3}{z + 2} (n + 1) z ^ {n} \right\} \Big | _ {z = 1} \\ & \quad = \frac {n}{3} - \frac {4}{9} \end{array}
$$

得所求差分方程的解为

$$
y (n) = \frac {7}{9} \cdot (- 2) ^ {n - 1} + \frac {n}{3} - \frac {4}{9}
$$

## 小结

本章从抽样信号的拉氏变换中引出Z变换的概念，讨论了Z变换的一些基本性质，以及Z逆变换的求解方法，并介绍了它在解差分方程方面的应用.

由前面可知，拉氏变换是傅里叶变换的推广，与此类似，可以认为Z变换是离散时间傅里叶变换的推广。因此，Z变换的性质、求Z逆变换的方法以及应用与拉氏变换有着非常相似之处。只不过两者在定义域上不同而已，前者是对离散函数的变换，后者则是对连续函数的变换。Z变换是在变换域里研究离散时间信号与系统的重要工具。

## 习题七

1. 求下列各序列的 $Z$ 变换 $F(z)$ 

$$
(1) f (n) = \left(\frac {1}{2}\right) ^ {n} u (n) + \delta (n)
$$

$$
(2) f (n) = \left(\frac {1}{3}\right) ^ {- n} u (n)
$$

$$
(3) f (n) = \left(\frac {1}{2}\right) ^ {n} [ u (n) - u (n - 1) ]
$$

$$
(4) f (n) = n \cdot u (n)
$$

$$
f (n) = n \cdot \mathrm{e} ^ {- a n} u (n) \tag {5}
$$

2. 求下列各 $F(z)$ 的 $Z$ 逆变换：

$$
F (z) = \frac {1}{1 - a z ^ {- 1}}, \qquad | z | > | a | \tag {1}
$$

$$
F (z) = \frac {1 - 0 . 5 z ^ {- 1}}{1 + 0 . 5 z ^ {- 1}}, \qquad | z | > 0. 5 \tag {2}
$$

$$
F (z) = \frac {1 - 0 . 5 z ^ {- 1}}{1 + \frac {3}{4} z ^ {- 1} + \frac {1}{8} z ^ {- 2}}, \qquad | z | > \frac {1}{2} \tag {3}
$$

$$
(4) F (z) = \frac {1 - a z ^ {- 1}}{z ^ {- 1} - a}, \qquad | z | > | \frac {1}{a} |
$$

$$
F (z) = \frac {1 0}{(1 - 0 . 5 z ^ {- 1}) (1 - 0 . 2 5 z ^ {- 1})}, \qquad | z | > 0. 5
$$

$$
(6) F (z) = \frac {z ^ {- 1}}{(1 - 6 z ^ {- 1}) ^ {2}}, \qquad | z | > 6
$$

$$
(7) F (z) = \frac {- 3 z ^ {- 1}}{2 - 5 z ^ {- 1} + 2 z ^ {- 2}}, \qquad | z | > 2
$$

$$
(8) F (z) = \frac {z}{(z - 1) ^ {2} (z - 2)}, \qquad | z | > 2
$$

$$
(9) F (z) = \frac {z ^ {2}}{(z e - 1) ^ {3}}, \qquad | z | > \frac {1}{e}
$$

$$
(1 0) F (z) = \frac {1 0 z}{(z - 1) (z - 3)}, \qquad | z | > 3
$$

3. 已知 $f(n)$ 的 $Z$ 变换为 $F(z)$ ，试证明下列关系：

(1) $\mathcal{L}\left[\mathrm{e}^{-an}f(n)\right] = F(\mathrm{e}^a z)$ 

(2) $\mathcal{X}[f(n + m)u(n)] = z^{m}\left[F(z) - \sum_{k=0}^{m-1} f(k)z^{-k}\right]$ 

4. 利用 Z 变换性质, 求下列各序列的 Z 变换:
(1) $(3^{n}+3^{-n})u(n)$ (2) $(n-2)^{2}\cdot u(n)$ (3) $(-1)^{n}(n+1)\cdot u(n)$ (4) $(n+1)(n-1)\cdot u(n)$ 

5. 利用卷积定理求卷积 $y(n)=x(n)*h(n)$ ，
(1) $x(n)=a^{n}u(n), h(n)=b^{n}u(n)$ (2) $x(n)=a^{n}u(n), h(n)=\delta(n-2)$ (3) $x(n)=a^{n}u(n), h(n)=u(n-1)$ 

6. 用 Z 变换解下列差分方程：

(1) $y(n)-0.5y(n-1)=3\delta(n)$ 

(2) $y(n) + 0.2y(n - 1) - 0.24y(n - 2) = \delta (n)$ 

(3) $y(n) + 0.1y(n - 1) - 0.02y(n - 2) = u(n)$ 

(4) $y(n) + 5y(n - 1) = n \cdot u(n)$ 

## 第八章* 线性代数与积分变换的 MATLAB 实现

MATLAB 是一种用于科学工程计算的高效率高级语言. MATLAB 为矩阵实验室 (MATrix LABoratory) 的简称, 1967 年由 Clere Moler 用 FORTRAN 语言编写而成. 后来改用 C 语言编写, 是提供使用 LINPACK 和 EIPACK 矩阵软件包接口的. 自 1984 年由 MathWorks 公司正式把 MATLAB 推向市场以来, MATLAB 就因其强大的数值运算和图形处理功能引起了科学计算和工程领域的广泛关注.

考虑到本书的编写目的，除了介绍 MATLAB 的安装、启动及一部分基本知识外，以后各节直接介绍如何利用 MATLAB 的命令和函数进行矩阵运算和解方程，如何利用 MATLAB 的符号运算来求有关的矩阵运算、方程组及积分变换。同时在附录Ⅳ中给出与以上内容有关的命令函数表。要学习更多的 MATLAB 知识，请读者自行阅读有关参考书。

## § 8.1 MATLAB 的基础知识

## 一、MATLAB 的发展历史

MATLAB 从发展到现在已经经历了 20 多年的时间. 20 世纪 70 年代中期, 美国新墨西哥大学计算机系的系主任 Clere Moler 博士(现 MathWorks 公司的首席科学家), 在教授线性代数课程时, 发现用其他高级语言编程极为不便, 便构思开发了 MATLAB. 该软件利用了当时广为流行的 EISPACK(基于特征值计算的软件包) 和 LINPACK(线性代数软件包) 中的可靠子程序, 利用 FORTRAN 语言编写的集命令翻译、科学计算于一体的交互式软件系统. 1983 年早春, Clere Moler 到 Stanford 大学访问. 作为工程师的 John Little(MathWorks 公司总裁) 被 MATLAB 所深深吸引, 他敏锐地察觉到 MATLAB 在工程领域潜在的应用天地, 同年他和 Cleve Moler、Steve Bangert 一起用 C 语言合作开发了第二代专业版 MATLAB. 1984 年, Cleve Moler 和 John Little 成立了 MathWorks 公司, 正式把 MATLAB 推向市场. 1992 年, MathWorks 公司推出了具有划时代意义的 MATLAB 4.0 版本. 并于 1993 年推出了其微机版, 可以配合 Microsoft Windows 一起使用. 1997 年推出了 Windows 95 下的 MATLAB 5.0 和 SIMULINK 2.0. 后来, MATLAB 又升级到 5.2 版本、5.3 版本. 现在，MATLAB已经升级到7.0版本。该版本的MATLAB运算功能得到进一步的扩充；对于图形的处理，可以用相应的编辑工具实现所见即所得；用户界面更为友好，也更符合用户的习惯；新增了与Java语言的接口；它还对绝大多数工具箱进行了功能扩充，使新老用户从中得到更大的益处。

现在，MATLAB已经被广泛应用于数值计算、图形处理、符号运算、数学建模、小波分析、系统辨识、实时控制和动态仿真等研究领域.

## 二、MATLAB的安装与启动

## 1. MATLAB 的安装

以 MATLAB 6.5 的安装过程为例,说明如何安装 MATLAB. 主要过程有以下 5 个步骤:

步骤一: 将 MATLAB 6.5 光盘放入光驱, 然后双击 setup.exe 文件, 计算机就开始安装初始化. 首先出现如图 8-1 所示的界面; 紧接着出现如图 8-2 所示的版本信息界面; 单击 Next 按钮, 将出现如图 8-3 所示的用户权限界面.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/95041f00c5e6e885fa5d8f608137b9545fadca0b36e8ae9623ad3e8389830687.jpg)



图8-1 MATLAB6.5的安装界面


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/17d1bec5bae44500af35ffaf96572c57f7fa13216d4ab1a789b5426a6b700ab3.jpg)



图8-2 MATLAB6.5的版本信息界面


步骤二: 在图 8-3 所示对话框中输入 PLP(个人注册码), 单击 Next 按钮, 则出现如图 8-4 所示的协议信息界面. 单击 Yes 按钮(表示接受协议), 则出现如图 8-5 所示的用户信息输入界面, 填入用户名及公司名称以后, 将出现如图 8-6 所示的选择安装界面.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/3508406edb302312512b361cf880725701177795a9c5cf74459e28ffe8943e2b.jpg)



图8-3 MATLAB6.5的用户权限界面


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/f9693e9681b8ca1c9afa1c1317d4fef84203dfa3ebae93e934616c94e77468dd.jpg)



图8-4 MATLAB6.5的协议信息界面


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/5bcda2349ef85b6fb413bd59aace9dd2984b09a2d2b531242b92d57a994fd0be.jpg)



图8-5 用户信息输入界面


步骤三: 在图 8-6 所示界面中位于前面的对话框中选择 No(不上网升级更新版本), 将出现如图 8-7 所示的安装选择界面, 此界面中分为四个部分, 第一部分为

MATLAB的安装路径输入窗口，可以用Browse按钮改变路径，也可手工输入路径。若要安装到D盘，只需将C改为D即可，建议不要安装在操作系统所在盘（如常用的C盘）。第二部分有三项选择，建议选择第二条，即表示只安装MATLAB的系列产品。第三部分为选择文档的语种，若不用日文，就选择第一条。第四部分为选择MATLAB的安装组件，若硬盘空间足够，建议全部安装，否则只要将不要安装的组件前的√去掉即可。单击Next按钮，进入MATLAB的实际安装状态。此时系统一般会出现如图8-8所示的一个对话框，提示现在 D 盘不存在路径为“D:\MATLAB6p5”目录，是否进行相应的创建。单击 Yes 按钮，则系统自动创建该目录文件夹，并从光盘开始拷贝文件到硬盘。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/0250fac3f3838043ccb3a5b9d7600b3b11b3752bf419e261de33226f3e49c449.jpg)



图8-6 MATLAB6.5的选择安装界面1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/1d2775ef925da33c030905a355cbd77f4131fc18c006d958087c4ce8d06287bd.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/7d5d068113e8d34ec9bcac7d162e8be9f1bf6837f68380f07b472d56870fb7ea.jpg)



图8-8 目录提示对话框


步骤四: 这是一个系统将 MATLAB 安装拷贝的过程, 此时安装界面不断发生变化, 位于屏幕中间的进度条反映了 MATLAB 的安装进度, 图 8-9 是安装过程中出现的一个界面. 安装到进度提示 70% 时出现如图 8-10 所示的对话框, 要求插入第二张光盘, 然后选择 OK, 继续安装.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/3714df3d098a56670bd2c109abf169be60564cefcc1e4b64c5b6aa7be957ceb2.jpg)



图8-9 MATLAB的安装进度界面


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/7bace736ea741166aeef76f5fa474c513ae7d59a46fc16be5252d1c6ba5931a9.jpg)



图8-10 提示插入光盘对话框


步骤五: 在再出现的对话框中单击 Next 按钮, 安装到最后阶段会出现如图 8-11 所示的对话框, 提示用户马上重新启动计算机或者以后再启动计算机, 默认的是前者. 单击 Finish 按钮, 计算机将重新启动. 至此, 就完成了 MATLAB 6.5 的安装.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/6afcd3e7b136f723d99db5fabc82762f2c1752216a3558145b3f3b3fc92ee3bc.jpg)



图8-11 MATLAB的安装完毕对话框


## 2. MATLAB 的启动

启动 MATLAB 的常用方法有两种: 利用快捷键启动以及由开始菜单启动.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/4cc9b0adc2dd3f3fcbc9d3018f5b7914290f5156552fa3fdb2bee681fefeb15a.jpg)


(1) 利用快捷键启动 MATLAB 安装完毕, 重新启动计算机以后, 会在桌面上自动建立启动 MATLAB 的快捷方式图标, 如图 8-12 所示. 用鼠标双击该快捷键方式就可以启动 MATLAB.MATLAB 启动后的初始界面如图 8-13 所示.


图8-12 MATLAB的快捷方式图标


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/645f681bfc2f545a82da7d8cc59ec690781709844401fd8efeb72dda6c7b4553.jpg)



图8-13 MATLAB启动后的初始界面


(2) 由开始菜单启动 MATLAB 如果用户使用的是 Windows 操作系统，并且不习惯使用快捷键方法启动 MATLAB，则可以执行“开始/程序/MATLAB 6.5/MATLAB 6.5”命令，即可启动 MATLAB 工作方式。

MATLAB 启动时执行两个脚本文件：MATLABrc.m 和 Startup.m. 其中 MATLABrc.m 是 MATLAB 系统自带的，通常不需要改变. Startup.m 一般包括增加一些专用默认属性到 MATLAB 的命令中. 如经常把一个或多个 path 命令加入 Startup.m 中，以增加另外的目录到 MATLAB 的搜索路径.

## 三、MATLAB 的命令窗口 (Command Window)

MATLAB 6.5 版与以前版本相比工作环境发生了很大变化,该版引入了大量的交互工作界面(通用操作界面、工具专业界面、帮助界面和演示界面等).所有这些交互界面按一定的次序和关系被链接在一个被称为“MATLAB 操作桌面(MATLAB Desktop)”的高度集成工作界面中.图 8-13 是 MATLAB 操作桌面的默认外形.该桌面的上层铺放着三个最常用的界面;命令窗口(Command Window),工作空间(Workspace)和历史命令窗口(Command History).在默认情况下,还有一个只能看到“窗名”的常用交互界面当前目录窗口(Current Directory).

MATLAB 的命令窗口是 MATLAB 的重要组成部分, 是用户和 MATLAB 交互的工具. 该窗口在默认情况下位于 MATLAB 桌面的右方, 若想得到脱离操作桌面的集合独立命令窗口, 只要单击该命令窗口右上角的斜上箭头键即可. 若想复原, 可单击该命令窗口上方菜单栏的 View 选项中的 Dock Command Window.

命令窗口中有命令提示符“>>”，我们想要 MATLAB 直接做的工作都可通过在命令提示符“>>”后输入命令即可。如在提示符后输入如下三行命令，MATLAB 显示相应的结果。

```txt
>> a= [1 2 3 4] % 定义变量 a 为 1 行 4 列矩阵
显示
a =
1 2 3 4
>> b= [1;2;3;4] % 定义变量 b 为 4 行 1 列矩阵
显示
b =
1
2
3
4
>> c= a * b % 矩阵 c 为 a 矩阵与 b 矩阵乘积
显示
c =
```

“%”符号是 MATLAB 的注释符号. 执行上述两个命令后, 在工作空间 (Workspace) 窗口中会看到增加的三个变量, 如图 8-14 所示. 此窗口称工作空间浏览器 (或称内存浏览器), 默认地放置于 MATLAB 操作桌面的左上侧.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/354d48cf4a03015359d9490fb0dd674a46b71dade9d6d962463844f901288e01.jpg)



图8-14 工作空间浏览器中的变量


## 四、MATLAB的程序编辑器

对于一般性问题,通过在命令窗口中直接输入一组命令去求解也许是比较简捷的,但当要解决的问题所需的命令较多和所用命令结构较复杂时,或当一组命令通过改变少量参数就可以被反复使用去解决不同问题时,直接在命令窗口中输入命令的方法显得烦琐和笨拙.M脚本文件和M函数文件就是用来解决这个问题的.

MATLAB 提供了一个内置的具有编辑和调试功能的程序编辑器, 可用来编辑 M 脚本文件和 M 函数. 有三种方式可以进入程序编辑器:

(1) 选择菜单栏的 File 选项中的 New 或 Open 选项。(如图 8-15)

(2) 选择工具栏的 New 或 Open 按钮.

(3) 在命令编辑区中键入 edit 命令.

进入后的程序编辑器如图8-16所示，M文件直接采用MATLAB命令编写，就像在MATLAB的命令窗口直接输入命令一样，因此调试方便，并且增强了程序的交互性。M文件与其他文本文件一样，可以在任何文本编辑器中进行编辑、存储、修改和读取。

为“.m”的文本文件中，即为M脚本文件。运行该文件时，MATLAB只是简单地从文件中读取一条命令，送到MATLAB中去执行；与在命令窗口中直接运行命令一样，脚本运行产生变量都是驻留在MATLAB基本空间中的。

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/a4b7d344e299e8c1e952bdfe772889c57c5027d8650f9e95bd8f38fdf8ac1461.jpg)



图8-15 进入程序编辑器的一种方式


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/2241e52338cd441138d36f29a70a4d018d18c83f61e22cbceeb11bd6e4147724.jpg)


得到如图8-17所示的漂亮三维图形，ones、size、sqrt、sin、mesh均为函数，其功用读者可暂时不去理会.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/c11d20deb826d55b2de4fff01177ba09ec1d0363d49b3234e71460709c98f2b3.jpg)



图8-17


M 脚本文件：

在如图8-16所示的M文件编辑器中输入如下代码：

单击 M 文件编辑器的 save 图表或选中 File/Save 下拉菜单项，便出现标准的文件保存对话框，如图 8-18 所示。在文件保存对话框中，选定文件夹，填写文件名，单击save 按钮, 即把 example1.m 脚本文件存放到了指定的目录中. 选中 M 文件编辑器下拉菜单项 Debug/Run 即可在图形窗口中看到如图 8-17 所示的曲线, 也可在 MATLAB 命令窗口中键入此 M 文件名, 不需带扩展名.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/71832e1dadb62e1ac4e5fda5d60dd00c881238dd9881e8854496ef5d012b2c19.jpg)



图8-18 保存文件对话框


M 函数文件是一个特殊的 M 文件, 其常用格式如下:

function 返回变量列表 = 函数名(输入变量列表)

## 注释说明语句段

## 函数体语句

这里输入变量的个数以及输出变量的个数是由 MATLAB 本身提供的两个保留变量 nargin 和 nargout 来给出的. 输入变量要用逗号隔开, 输出变量多于一个时, 要用方括号括起来. 我们可以借助“help 函数名”命令显示其中的注释说明语句段. 这样建立的函数与 MATLAB 提供的函数一样调用.

注意 m 函数文件与脚本文件有着鲜明的区别：

(1) 一个函数文件可以有 0 个, 1 个或多个输入参数和返回值.

(2) 函数文件要在文件的开头定义函数名, 且必须包含 function 字符. 如:

$$
\text { function } [ y 1, y 2, y 3 ] = \text { example2 } (x, a, b, c)
$$

则该函数文件名也必须存为 example2.m，而脚本文件无此要求.

(3) 函数文件的变量仅函数运行期间有效(除非用 global 把变量说明成全局变量, 否则函数文件中的变量均为局部变量). 当函数运行完毕后, 这些变量也就消失了.

说明 调用函数时所用的输入输出变量名并不要求与编写函数文件时所用的输入输出变量名相同.

```matlab
例 8-2 对所给两个方阵 A、B 求行列式值，求出 A*B. 可在 M 编辑器中键入如下代码：
function [A1,B1,C]=example2(A,B)
% 求两个方阵的行列式值
%C 为两个矩阵的乘积
Al=det(A);
Bl=det(B);
C=A*B

然后把该文件保存在 example2.m 中，即建立了 example2.m 函数，调用时，可在命令窗口中按如下方式进行：
>> x=[1 2 3;4 0 2;-1 3 1];
>> y=[-1 -1 2;3 1 1;2 0 5];
>> [x1,y1,z]=example2(x,y)

C=
11 1 19
0 -4 18
12 4 6

x1 =
18
y1 =
4
z =
11 1 19
0 -4 18
12 4 6

注意 在 MATLAB 命令窗口中没有“>>”的行是 MATLAB 根据我们在“>>”之后输入的命令给出的相应显示.
```

## § 8.2 MATLAB 的矩阵运算

## 一、矩阵的定义

MATLAB里的矩阵用中括号括起来，同一行的数据用空格或逗号隔开，不同行用分号隔开(或换行)，如：

```txt
(2) 若其中无标量, 则两矩阵必须具有相同阶数, 即行数相同, 列数相同.
如:
>> a= [1 1 1 1 ;1 2 3 4;1 3 6 10]; % 最后的分号 MATLAB 只进行一次操作, 不显示结果
>> b= [-1 0 - 1 0;2 0 1 7;3 0 2 5];
```

```txt
>> a=[1 2 3
4 5 6]
a =
1 2 3
4 5 6
>> b=[1 1 0 0;3 2 1 7;6 4 9 5]
b =
1 1 0 0
3 2 1 7
6 4 9 5 
```

在 MATLAB 中列向量被当作只有一列的矩阵, 行向量被当作只有一行的矩阵; 标量被认为是只有一行一列的矩阵. 如:

```haskell
>> c = [-1; -2; -3; -6]
c =
-1
-2
-3
-6
>> d = [5, 6, 7, 8]
d =
5 6 7 8
>> e = 5
e =
5 
```

## 二、矩阵的加减运算

MATLAB 中, 矩阵的加减运算扩展了线性代数中的加减运算规定, 能够相加减的矩阵满足以下两个条件之一即可:

(1) 其中一个为标量；

```txt
% 利用 MATLAB 函数 magic 生成一个三阶魔方阵
```

```txt
>> x = a + b    % 最后没有分号 MATLAB 不但进行一次操作, 而且显示结果
x =
    0    1    0    1
    3    2    4    11
    4    3    8    15
>> y = x - b
y =
    1    1    1    1
    1    2    3    4
    1    3    6    10
>> z = a + 2
z =
    3    3    3    3
    3    4    5    6
    3    5    8    12
```

## 三、乘法运算

矩阵乘法运算包括一个数乘以一个矩阵、两个矩阵相乘及两个矩阵对应元素相乘三种运算，其运算符都含有星号“*”.

## 1. 数乘

```txt
>> A= magic(3) %  
A =  
8 1 6  
3 5 7  
4 9 2  
>> 2 * A  
ans =  
16 2 12  
6 10 14  
8 18 4 
```

ans 为 MATLAB 的默认变量, 当不给表达式赋予某一变量时, MATLAB 就将此表达式值赋给默认变量 ans. 我们可以从左上方的 MATLAB 工作空间 (Workspace) 中看到此变量的出现, 其大小类型随每次表达式的不同而改变.

## 2. 点乘

点乘运算符为“.*”，用来求矩阵对应元素之间的乘积，显然“.*”的条件是两矩阵为同型矩阵.

```txt
>> B= [1:3;2:2:6] %形式1:3指的是从1开始增1,直到3组成一维数组
%形式2:2:6为从2开始增2,直到6组成一维数组
B =
1 2 3
2 4 6
>> C=-B;
>> X=C.*B
X =
-1 -4 -9
-4 -16 -36
```

## 3. 矩阵相乘

两矩阵可以相乘的条件是必须为左矩阵的列数与右矩阵的行数相等，接前述数乘、点乘中定义的变量举例如下：

```txt
>> B * A
ans =
26 38 26
52 76 52
>> A * B
??? Error using == > *
Inner matrix dimensions must agree.
不满足相乘条件时 MATLAB 给出出错信息.
```

## 四、矩阵的转置

矩阵的转置用符号“！”来实现，但要注意，复矩阵转置时，若用“！”表示复共轭转置，如要非复共轭转置，则要用“.！”或“conj”实现.

```txt
>> x = B'
x =
1 2
2 4
3 6
>> z = [3 - i 2 + 3i] 
```

$\%$ 一行矩阵或称行向量

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/ac367b917a24d37f5577c454fad80da171f43d1cfeef62b3de3a6a6a524ef0d9.jpg)


```txt
z =
3.0000 - 1.0000i 2.0000 + 3.0000i
>> z¹ % 复共轭转置
ans =
3.0000 + 1.0000i
2.0000 - 3.0000i
>> z.¹ % 非复共轭转置
ans =
3.0000 - 1.0000i
2.0000 + 3.0000i
>> conj(z¹) % 非复共轭转置
ans =
3.0000 - 1.0000i
2.0000 + 3.0000i
>> conj(z)
ans =
3.0000 + 1.0000i 2.0000 - 3.0000i
```

注意 此处“conj”的使用, 如果 z 变量不加“1”, 结果是求共轭复数, 从此可知 “conj(z¹)” 对 z 变量求了两次共轭.

## 五、特殊矩阵

## 1. 单位矩阵

MATLAB 中的单位矩阵和数学上的单位矩阵的含义稍有不同, 它可以是长方阵, 只要行数和列数相同的元素全为 1, 其余全为 0 便是单位矩阵. 创建单位矩阵可以用 “eye” 函数, 如:

```python
>> eye(3)
ans =
    1    0    0
    0    1    0
    0    0    1
>> eye(2,4)
ans =
    1    0    0    0
    0    1    0    0 
```

% 产生 $3 \times 3$ 的单位矩阵

$\%$ 产生 $2\times 4$ 的单位矩阵

<table><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>0</td><td>0</td></tr></table>

```txt
>> eye(4,2) 
```

```txt
ans = 
```

<table><tr><td>1</td><td>0</td></tr><tr><td>0</td><td>1</td></tr><tr><td>0</td><td>0</td></tr><tr><td>0</td><td>0</td></tr></table>

% 产生 $4 \times 2$ 的单位矩阵

2. 全零矩阵

可用“zeros”函数，如：

```txt
>> A= zeros(3) 
```

```txt
>> zeros(2,3) 
```

```txt
ans = 
```

<table><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>0</td><td>0</td></tr></table>

3. 全1矩阵

可用“ones”创建，如：

```txt
>> ones(3,4) 
```

```txt
ans = 
```

<table><tr><td>1</td><td>1</td><td>1</td><td>1</td></tr><tr><td>1</td><td>1</td><td>1</td><td>1</td></tr><tr><td>1</td><td>1</td><td>1</td><td>1</td></tr></table>

可以利用全一矩阵生成元素均相等的矩阵，如：

```txt
>> ones(3,4) * pi 
```

```txt
ans = 
```

其他特殊矩阵不再一一列举，下面统一用表8-1列出，供大家在使用时查阅.


表 8-1 特殊矩阵


<table><tr><td>函数名</td><td>意义</td></tr><tr><td>[ ]</td><td>空矩阵</td></tr><tr><td>zeros</td><td>全部元素都为0的矩阵</td></tr><tr><td>eye</td><td>求单位阵</td></tr><tr><td>ones</td><td>全部元素都为1的矩阵</td></tr><tr><td>magic</td><td>魔方阵</td></tr><tr><td>pascal</td><td>帕斯卡(pascal)三角矩阵</td></tr><tr><td>compan</td><td>友矩阵</td></tr><tr><td>gallery</td><td>几个小的实验矩阵</td></tr><tr><td>hadamard</td><td>哈达马德(hadamard)矩阵</td></tr><tr><td>vander</td><td>范德蒙(vander)矩阵</td></tr><tr><td>hankel</td><td>汉克尔(hankel)矩阵</td></tr><tr><td>hilb</td><td>希尔伯特(hilb)矩阵</td></tr><tr><td>invhilb</td><td>逆希尔伯特矩阵</td></tr><tr><td>rand</td><td>元素服从0~1之间均匀分布的随机矩阵</td></tr><tr><td>randn</td><td>元素服从均值为0方差为1的正态分布的随机矩阵</td></tr><tr><td>rosser</td><td>对称特征值试验矩阵</td></tr><tr><td>toeplitz</td><td>托普利兹(toeplitz)矩阵</td></tr><tr><td>wilkinson</td><td>威尔金森(wilkinson)特征值测试矩阵</td></tr></table>

## 六、求行列式值

可用“det”函数求方阵的行列式，如：

```txt
>> A= [8,6,5;3,2,1;7,3,2]
A =
    8    6    5
    3    2    1
    7    3    2
>> D= det(A)
D =
    ~11 
```

```txt
>> inv(A) % A 为前述矩阵
ans =
-0.0909 -0.2727 0.3636
-0.0909 1.7273 -0.6364
0.4545 -1.6364 0.1818
>> ans * A
ans =
1.0000 0.0000 0.0000
0 1.0000 -0.0000
0 -0.0000 1.0000
```

## 七、矩阵的逆

如果矩阵 A 为方阵且非奇异(即 $\det(A)\neq0$ ) 则， $A^{-1}$ 存在可用函数“inv”求出，如：

经验证 $\mathrm{inv}(A)*A=E$ 为单位矩阵.

在求解诸如 A 为方阵的矩阵方程 AX=B 或 XA=B 时，可以用如下方法求：

```matlab
>> A= [1 2;3 4];
>> B= [3;7];
>> x= inv(A) * B
x =
    1
    1
>> A= [1 1 -1;2 1 0;1 -1 1];
>> B= [1 -1 3;4 3 2];
>> x= B * inv(A)
x =
    -3.0000    2.0000    0.0000
    -4.0000    5.0000    -2.0000 
```

如果忽略舍入误差,命令 X=A\B 和 X=inv(A)*B 应该得到相同的结果,但计算时应尽量使用前者.因为斜杠和反斜杠运算符的数值计算更准确,占用内存更小,算得更快.对斜杠和反斜杠运算符在后面再作详细介绍.

## 八、特征值和特征向量

利用函数“eig”计算方阵 A 的特征值以列向量形式返回. 如果 A 是实对称矩阵, 特征值为实数, 否则特征值常为复数, 如:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/b0226f98111525d680c1319e5a3eae9a06bd0e7654e38f4a5147df9dfba3dc83.jpg)


A =
    1 -1 2
    -1 3 0
    2 0 2
>> eig(A)
ans =
    -0.7321
    2.7321
    4.0000
B =
    0 1
    -1 0
>> eig(B)
ans =
    0 + 1.0000i
    0 - 1.0000i 

求特征值和特征向量可以用双赋值语句得到：

```txt
>> [x,v]= eig(B)
x =
0.7071 0.7071
0+0.7071i 0-0.7071i
v =
0+1.0000i 0
0 0-1.0000i 
```

v 的对角线元素是特征值，x 的列为相应的特征向量，使 Bx = vx 成立.

## 九、线性方程组

线性方程组的求解问题应写成矩阵方程形式：

$$
\boldsymbol {A} \boldsymbol {X} = \boldsymbol {B}
$$

用 $X = A \backslash B$ 来求解方程，正斜杠字符“\”为运算符号；假若方程为 $XA = B$ 的形式，需用反斜杠“/”，即 $X = B / A$ 。根据线性代数知识，对于 $AX = B$ 中的矩阵 $A$ 的维数为 $m * n$ 时，该方程解可分为三类：

(1) m=n 且矩阵 A 为满秩(秩 R=n)，求得唯一解；

(2) m > n 秩 A 不等于增广矩阵 (AB) 的秩, 求最小二乘解;

(3) m < n 秩 A 等于增广矩阵 (AB) 的秩且都小于 n，无实际意义。MATLAB 把矩阵分为以下几种情况：

(1) A 为三角矩阵或三角矩阵的某种变换；

(2) 对称正定矩阵；

(3) 非奇异的方阵；

(4) 长方阵, 超定 $(m>n)$ ;

(5) 长方阵, 欠定 $(m<n)$ .

对于不同的矩阵 A, 斜杠运算会根据实际问题选取相应的解法.

例8-3 求解如下方程组

$$
\left\{ \begin{array}{l} x _ {1} + x _ {3} = 2 \\ 2 x _ {1} + x _ {2} = 0 \\ - 3 x _ {1} + 2 x _ {2} - 5 x _ {3} = 4 \end{array} \right.
$$

解 可按如下方式求得

```txt
>> A= [1 0 1;2 1 0;-3 2 -5]
A =
    1 0 1
    2 1 0
    -3 2 -5
>> B= [2;0;4]
B =
    2
    0
    4
>> X= A\B
X =
    -7
    14
    9 
```

例8-4 求如下矩阵方程中的 $\pmb{X}$ 

(1) 

$$
\left( \begin{array}{c c} 1 & 1 \\ 0 & 2 \\ 1 & - 1 \end{array} \right) \boldsymbol {X} = \left( \begin{array}{c} 2 \\ 8 \\ - 6 \end{array} \right)
$$

(2) 

$$
\mathbf {X} \left( \begin{array}{c c c} 2 & 1 & - 1 \\ 2 & 1 & 0 \\ 1 & - 1 & 1 \end{array} \right) = \left( \begin{array}{c c c} 1 & - 1 & 3 \\ 4 & 3 & 2 \end{array} \right)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/0993adbb55f62869c7c8755b6a8d0b9a6e956981b00fd1fe061673cce7974b17.jpg)


```txt
解 可按如下方式求得
(1)
>> A = [1 1; 0 2; 1 -1]
A =
    1   1
    0   2
    1   -1
>> B = [2; 8; -6]
B =
    2
    8
    -6
>> X = A \ B
X =
    -2.0000
    4.0000
(2)
>> A = [2 1 -1; 2 1 0; 1 -1 1];
>> B = [1 -1 3; 4 3 2];
>> X = B / A
X =
    -2.0000   2.0000   1.0000
    -2.6667   5.0000   -0.6667
```

超定方程组常用在曲线拟合上，下面是一个曲线拟合的例子.

例8-5 试验观测到8个时刻的 $x$ 值如下

<table><tr><td>t</td><td>0.0</td><td>0.4</td><td>0.7</td><td>1.1</td><td>1.7</td><td>2.2</td><td>2.5</td><td>2.8</td></tr><tr><td>x</td><td>0.81</td><td>0.69</td><td>0.61</td><td>0.60</td><td>0.54</td><td>0.51</td><td>0.48</td><td>0.44</td></tr></table>

已知数据 $x$ 为时间 $t$ 的衰减指数曲线，即 $x$ 向量为单位列向量和衰减指数列向量的线性组合 $x(t) = c_{1} + c_{2}\mathrm{e}^{-t}$ . 试拟合出 $c_{1}$ 和 $c_{2}$ .

解 可用如下方式求解

>> t= [0.0 0.4 0.7 1.1 1.7 2.2 2.5 2.8]'; % 这一行与下一行命令形成两个列向量
>> x= [0.81 0.69 0.61 0.60 0.54 0.48 0.44]';


$y(t) = 0.4547 + 0.3551\mathrm{e}^{-t}$


```txt
>> E= [ones(size(t)) exp(-t)] % 求出单位列向量和衰减指数列向量并组成矩阵 E
E =
1.0000 1.0000
1.0000 0.6703
1.0000 0.4966
1.0000 0.3329
1.0000 0.1827
1.0000 0.1108
1.0000 0.0821
1.0000 0.0608
>> c = E\x % 求出 c 的最小二乘解
c =
0.4547
0.3551
从而求得拟合的曲线为
```

## § 8.3 符号矩阵

从前一节的例子中我们已经发现,有时计算所得结果是用小数表示的近似值,而不像我们手工算得的分数形式.那么如何才能叫 MATLAB 像我们人脑一样来进行计算呢?MATLAB 的设计师们已经考虑到了这一点,他们设计了符号数学工具箱来解决此类问题.利用 MATLAB 所具有的符号数学工具箱,能使用字符串来进行符号分析,而不是基于数组的数值分析,符号数学工具箱中的工具是建立在功能强大的 Maple 软件基础上,最初由加拿大的滑铁卢(Waterloo)大学开发的,当要求 MATLAB 进行符号运算时,他就请求 Maple 去计算并将结果返回到 MATLAB 命令窗口.符号数学工具箱中包括复合、简化、微分、积分以及求解代数方程和微分方程的工具,另外还有一些用于线性代数的工具,求解逆矩阵、行列式、正则表示式的精确结果.找出符号矩阵的特征值而没有数值计算引入的误差.本节介绍符号计算入门知识和符号矩阵的求解.

## 一、符号运算概述

## 1. 创建符号变量

MATLAB中创建符号变量是利用命令sym和syms来实现的.sym命令用于创建某个符号变量, 而 syms 命令则可以一次创建任意多个符号变量. 常用的使用格式如表 8-2 所列.


表 8-2 命令 sym、syms 的使用格式


<table><tr><td>格式</td><td>功能</td></tr><tr><td>f=sym(arg)</td><td>把数字、字符串或表达式 arg 转换成符号对象 f</td></tr><tr><td>f=sym(argv, flagn)</td><td>把数值或数值表达式 argn 转换成 flagn 格式的符号对象</td></tr><tr><td>argv=sym(&#x27;argv&#x27;, flagv)</td><td>按 flagv 指定的要求把字符串&#x27;argv&#x27;定义为符号对象 argv</td></tr><tr><td>syms(&#x27;argv1&#x27;, &#x27;argv2&#x27;, ..., &#x27;argvk&#x27;)或 syms argv1 argv2 ... argvk</td><td>把字符 argv1、argv2、...、argvk 定义为基本符号对象</td></tr></table>

以下为创建符号对象的几个例子：

```txt
>> Mr= sym('mister')
Mr =
mister
>> B= sym('Boss')
B =
Boss
若用 size()命令来查看前面几个字符变量的大小,结果如下:
>> size(Mr)
ans =
    1    1
>> size(B)
ans =
    1    1
与以下结果相比较
>> Mr='Mister';
>> size(Mr)
ans =
    1    6
>> B='Boss';
>> size(B)
ans =
    1    4
```

可以看出符号型数据变量与字符型数据变量是有区别的,不要混淆.其主要区别在于:字符型数据变量同数值型变量一样是以矩阵的形式进行保存的,而符号变量则不然,在工作空间 workspace 中变量的符号标志也不一样.

## 2. 创建符号矩阵

符号表达式是代表数字、函数、算术和变量的 MATLAB 字符串，或字符串数组，不要求变量有预先确定的值。符号方程是含有等号的符号表达式。符号矩阵是数组，其元素是符号表达式。

创建符号表达式有两种方法:一是用 sym 命令直接创建符号表达式:二是按普通书写形式创建符号表达式.如:

```txt
直接创建
>> f = sym('a * x^2 + b * x + c') % 直接创建符号表达式
f =
a * x^2 + b * x + c
>> pretty(f) % pretty 函数把表达式转换为手写形式
2
a x + b x + c
>> f - a
??? Undefined function or variable 'a'.
```

直接创建符号表达式的缺点是式中的变量 a, b, c, x 均未得到说明或创建，因此输入 f-a 时，系统不认识符号变量 a. 换成另一种方法则不然.

```txt
>> clear %清空工作空间  
>> syms a b c x  
>> f = a * x^2 + b * x + c  
f =  
a * x^2 + b * x + c  
>> g = f - a  
g =  
a * x^2 + b * x + c - a
```

但在创建符号方程时要注意，此时不能用 $\mathrm{equ} = \mathrm{a} * \mathrm{b}^{\wedge}\mathrm{z} + \mathrm{b} * \mathrm{x} + \mathrm{c} = 0$ 格式，见如下输入：

```txt
>> equ1=('a*x^2+b*x+c=0')
equ1 =
a*x^2+b*x+c=0
>> equ2=('cosx+sinx=e^x')
equ2 =
cosx+sinx=e^x
对于创建符号矩阵，有以下四种方法：
```

(1) 用 sym 命令直接创建符号矩阵 用 sym 命令直接创建符号矩阵时, 矩阵的元素可以是任何符号变量或符号表达式甚至是符号方程，并且元素的长度允许不等，输入符号矩阵时矩阵行与行之间用“；”隔开.各矩阵元素之间用“，”或“空格”隔开.如：

```txt
>> ml= sym('[a b 1/0;a+b=04cosx;3*22^3c]')
ml =
[a, b, 1/0]
[a+b=0, 4, cosx]
[3*2, 2^3, c] 
```

（2）用类似创建普通数值矩阵的方法创建符号矩阵 这种方法与普通书写形式类似，只是在创建符号矩阵前要将所用的全部符号变量用 syms(或 sym) 创建完毕. 如：

```txt
>> syms a b c x
>> equ= sym('a+b= 0');
>> y= sym('cosx');
>> z= 2^3;
>> w= sym('0/1');
>> M=[a b w;equ 4 y;3 * 2 z c]
M =
[ a, b, 0/1 ]
[ a+b= 0, 4, cosx ]
[ 6, 8, c ] 
```

（3）由数值矩阵转化为符号矩阵 将数值矩阵 M 转化为符号矩阵 S 的命令为：S=syms(M). 如：

```txt
>> M = [0 2 5;7 6 3]
M =
    0    2    5
    7    6    3
>> S = sym(M)
S =
[0, 2, 5]
[7, 6, 3] 
```

值得注意的是, 若 M 中的元素是以分数形式或浮点数形式给出时, 在 M 被转化为符号矩阵 S 时, 都将以最接近原来矩阵的精确的有理形式给出. 如:

```txt
>> M1= [1/2 0.333 2^0.5;log(3) 1.2 2/0.3]
M1 =
0.5000 0.3330 1.4142 
```

```txt
1.0986 1.2000 6.6667
>> S1= sym(M1)
S1 =
[ 1/2, 333/1000, sqrt(2)]
[ 4947709893870346 * 2^(-52), 6/5, 20/3 ] 
```

（4）用矩阵元素的通式创建符号矩阵 当符号矩阵较大或符号矩阵的元素较多时，可以根据矩阵特点找出规律，写出通式，这样创建符号矩阵就非常快捷.

例8-6 试创建以下三个符号矩阵

解 先用edit命令写出format函数，存为format.m.在创建上述符号矩阵时用此函数来实现，此函数代码如下：

```matlab
function M=format(row, col, frc)
% format: 函数的功能是利用矩阵元素的通式创建符号矩阵
% row: 待创建符号矩阵的行数
% col: 待创建符号矩阵的列数
% frc: 矩阵元素的通式
for R=1:row
    for C=1:col
    c=sym(C);
    r=sym(R);
    M(R,C)=subs(sym(frc));
    end
end
```

调用格式: $\det(A)$ 

再编一个 tongshi.m 文件如下：

```matlab
syms x y c r
a= (c+ (r-1) * 4) * x+ (r+ (c-1) * 5) * y;
b= cos(c+ (r-1) * 3);
d= exp(r+ (c-1) * 5);
A= format(4, 3, a)
B= format(3, 3, b)
C= format(3, 4, d) 
```

将两个文件存盘后在命令窗口中输入“tongshi”，执行结果为

```txt
>> tongshi
A=
[ x+ y, 2 * x+ 6 * y, 3 * x+ 11 * y]
[ 5 * x+ 2 * y, 6 * x+ 7 * y, 7 * x+ 12 * y]
[ 9 * x+ 3 * y, 10 * x+ 8 * y, 11 * x+ 13 * y]
[ 13 * x+ 4 * y, 14 * x+ 9 * y, 15 * x+ 14 * y]
B=
[cos(1), cos(2), cos(3)]
[cos(4), cos(5), cos(6)]
[cos(7), cos(8), cos(9)]
C=
[ exp(1), exp(6), exp(11), exp(16)]
[ exp(2), exp(7), exp(12), exp(17)]
[ exp(3), exp(8), exp(13), exp(18)] 
```

当然，tongshi 函数也可用命令形式，直接得到结果，读者不妨试着在命令窗口中输入如下命令：

```javascript
A= format(4,3,'(c+(r-1)4)x+(r+(c-1)5)y')
B= format(3,3,'cos(c+(r-1)*3)')
C= format(3,4,'exp(r+(c-1)*5)')
运行结果是一样的.
```

## 3. 符号矩阵的有关操作命令

(1) det 命令(求矩阵的行列式).

已知矩阵： $A = \begin{pmatrix} x & y & z \\ 1 & 2 & 3 \\ 4 & 5 & 6 \end{pmatrix}$ 

其行列式值可按如下命令来实现：

```txt
>> syms x y z
>> A= [x y z;1 2 3;4 5 6]; 
```

% 将表达式 a1 由机器格式转化为手写格式

$$
\begin{array}{c c c} \left[ \begin{array}{c c c} x & y & z \end{array} \right] \\ \left[ \begin{array}{c c c} & & \end{array} \right] \\ \left[ \begin{array}{c c c} 1 & 2 & 3 \end{array} \right] \\ \left[ \begin{array}{c c c} & & \end{array} \right] \\ \left[ \begin{array}{c c c} 4 & 5 & 6 \end{array} \right] \end{array}
$$

```txt
>> a1= det(A)
a1 =
-3 * x + 6 * y - 3 * z 
```

$\%$ 求矩阵A的行列式值

(2) inv 命令(矩阵求逆).

调用格式: inv(A)

功能: 返回矩阵 A 的逆阵

接上例计算 $\pmb{A}$ 的逆阵如下：

$$
\begin{array}{l} \text { >>   a2 =   inv(A) } \\ \text { a2 = } \\ \left[ 1 / (x - 2 * y + z), \quad 1 / 3 * (6 * y - 5 * z) / (x - 2 * y + z), \quad - 1 / 3 * (3 * y - 2 * z) / (x - 2 * y + z) \right] \\ \left[ - 2 / (x - 2 * y + z), - 2 / 3 * (3 * x - 2 * z) / (x - 2 * y + z), \quad 1 / 3 * (3 * x - z) / (x - 2 * y + z) \right] \\ \left[ 1 / (x - 2 * y + z), \quad 1 / 3 * (5 * x - 4 * y) / (x - 2 * y + z), \quad - 1 / 3 * (2 * x - y) / (x - 2 * y + z) \right] \\ \text { >>   pretty(a2) } \end{array}
$$

$$
\begin{array}{l} \left[ \begin{array}{c c} & 1 \\ \hline \end{array} \right. \\ \left[ \begin{array}{c c} & x - 2 y + z \\ \hline \end{array} \right. \\ \left[ \begin{array}{c c} & \end{array} \right. \end{array}
$$

$$
\begin{array}{c} 6 \mathrm{y-5z} \\ 1 / 3 - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - \\ \mathrm{x-2y+z} \end{array}
$$

$$
\begin{array}{l} \left[ \begin{array}{c c} & 2 \\ \hline - & \end{array} \right. \\ \left[ \begin{array}{c c} x - 2 y + z \\ \hline \end{array} \right. \\ \left[ \begin{array}{c c} & \end{array} \right. \end{array}
$$

$$
\begin{array}{c} 3 \mathrm{x-2z} \\ - 2 / 3 \text {----} \\ \mathrm{x-2y} \end{array}
$$

$$
\begin{array}{c} 3 \text {y - 2 z} \\ - 1 / 3 \text {- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - } \\ \text {x-2y+z} \\ \text {3 x-z} \\ 1 / 3 \text {- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - } \\ \text {x-2y+z} \\ \text {]} \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/7bc122a94671604836441dcff9e1f8f275105ad7f5777407b93b5fde817b1afe.jpg)


```txt
(3) rank 命令(求矩阵的秩).
调用格式:rank(A)
如上例 A 的秩可由如下方式求得:
>> rank(A)
ans =
3
(4) diag 命令(求矩阵的对角线).
调用格式:
a. diag(v, k)
```

<table><tr><td>[1</td><td>5 x - 4 y</td><td>2 x - y</td></tr><tr><td>[----]</td><td>1/3----</td><td>-1/3----]</td></tr><tr><td>[x - 2 y + z</td><td>x - 2 y + z</td><td>x - 2 y + z]</td></tr></table>

手写格式直观,我们也习惯于看这种形式,上式就是 $A^{-1}=\frac{A^{*}}{|A|}$ .

当 $\mathbf{v}$ 是由 $\mathbf{n}$ 个元素组成的矢量时，该命令的返回值是阶数为 $\mathrm{n + abs(k)}$ 的方阵，其中第 $\mathbf{k}$ 条对角线由矢量 $\mathbf{v}$ 的元素组成。其余元素由0组成。当 $\mathbf{k} = 0$ 时， $\mathbf{v}$ 为主对角线；当 $\mathbf{k} > 0$ 时， $\mathbf{v}$ 位于主对角线之上；当 $\mathbf{k} < 0$ 时， $\mathbf{v}$ 位于主对角线之下。

diag(v,0)完全相同，把矢量 v 置于主对角线上.

```txt
c. diag(A,k) 
```

其中 A 为矩阵. 该命令返回值是由矩阵 A 的第 k 条对角线的元素所组成的列矢量.

```txt
d. diag(A) 
```

相当于 $\mathrm{diag}(A,0)$ ，得到矩阵 A 的主对角线元素所组成的列矢量。

例如：

已知向量 $v=(2\quad a\quad3\quad4)$ ，矩阵 $A=\begin{pmatrix}1&2&3\\5&x&x^{2}-1\\0&2&2\end{pmatrix}$ ，请看如下运算：

```matlab
>> syms a x    % 变量说明
>> v = [2 a 3 4];
>> al = diag(v, l)    % 得到 4 + 1 = 5 阶的矩阵 al，其中主对角线 % 之上的第 1 对角线由 v 的元素组成
```

<table><tr><td colspan="2">a1=</td></tr><tr><td colspan="2">[0,2,0,0,0]</td></tr><tr><td colspan="2">[0,0,a,0,0]</td></tr><tr><td colspan="2">[0,0,0,3,0]</td></tr><tr><td colspan="2">[0,0,0,0,4]</td></tr><tr><td colspan="2">[0,0,0,0,0]</td></tr><tr><td>&gt;&gt; a2= diag(v,-1)</td><td>%得到4+1=5阶的矩阵a2,其中主对角线</td></tr><tr><td></td><td>%之下的第1对角线由v的元素组成</td></tr><tr><td colspan="2">a2=</td></tr><tr><td colspan="2">[0,0,0,0,0]</td></tr><tr><td colspan="2">[2,0,0,0,0]</td></tr><tr><td colspan="2">[0,a,0,0,0]</td></tr><tr><td colspan="2">[0,0,3,0,0]</td></tr><tr><td colspan="2">[0,0,0,4,0]</td></tr><tr><td>&gt;&gt; a3= diag(v)</td><td>%得到4阶的矩阵a3,其中主对角线由矢量v的元素组成</td></tr><tr><td colspan="2">a3=</td></tr><tr><td colspan="2">[2,0,0,0]</td></tr><tr><td colspan="2">[0,a,0,0]</td></tr><tr><td colspan="2">[0,0,3,0]</td></tr><tr><td colspan="2">[0,0,0,4]</td></tr><tr><td colspan="2">&gt;&gt; A=[123;5x x^2-1;022]; %A为一符号矩阵</td></tr><tr><td>&gt;&gt; b1= diag(A,1)</td><td>%b1是一个列矢量,其元素由矩阵A的第一对角线组成</td></tr><tr><td colspan="2">b1=</td></tr><tr><td colspan="2">[2]</td></tr><tr><td colspan="2">[x^2-1]</td></tr><tr><td>&gt;&gt; b2= diag(A,0)</td><td>%b2是一个列矢量,其元素由矩阵A的主对角线组成</td></tr><tr><td colspan="2">b2=</td></tr><tr><td colspan="2">[1]</td></tr><tr><td colspan="2">[x]</td></tr><tr><td colspan="2">[2]</td></tr><tr><td>&gt;&gt; b3= diag(A,-1)</td><td>%b3是一个列矢量,其元素由位于矩阵A主对角线下的</td></tr><tr><td></td><td>%第一对角线组成</td></tr><tr><td colspan="2">b3=</td></tr><tr><td colspan="2">[5]</td></tr><tr><td colspan="2">[2]</td></tr></table>

(5) triu 命令(抽取矩阵的上三角部分).

调用格式：

```txt
a. triu(A) 
```

抽取矩阵的上三角部分组成一个新的矩阵. 其余元素用 0 填充.

```javascript
b. triu(A,k) 
```

抽取矩阵的第 k 条对角线以上的三角部分组成一个新矩阵，其余元素用 0 填充。当 k=0 时，triu(A,0) 与 triu(A) 功能完全相同；当 k>0 抽取的元素对应矩阵 A 主对角线以上，第 k 条对角线以上的部分；k<0，抽取的元素对应矩阵 A 主对角线以下，第 k 条对角线以上的部分。

```matlab
接上例：
>> A1= triu(A)    %抽取矩阵A的主对角线以上的部分，组成矩阵A1的上三角
    %部分，其余元素补0

A1 =
[ 1, 2, 3 ]
[ 0, x, x^2 - 1 ]
[ 0, 0, 2 ]

>> A2= triu(A,0)    %抽取矩阵A的主对角线以上的部分，组成矩阵A2的上三角
    %部分，其余元素补0

A2 =
[ 1, 2, 3 ]
[ 0, x, x^2 - 1 ]
[ 0, 0, 2 ]

>> A3= triu(A,1)    %从A的第一对角线开始抽取A的上三角部分，组成矩阵A3，
    %其余元素补0

A3 =
[ 0, 2, 3 ]
[ 0, 0, x^2 - 1 ]
[ 0, 0, 0 ]

>> A4= triu(A,-1)    %从A的主对角线下的第一对角线开始抽取A的上三角部分，
    %组成矩阵A4.其余元素补0

A4 =
[ 1, 2, 3 ]
[ 5, x, x^2 - 1 ]
[ 0, 2, 2 ]
```

tril 命令与 triu 命令相反，为抽取矩阵的下三角部，调用格式与 triu 一样，只是方向相反，在此不一一举例.

(6) rref 命令(求矩阵的缩减行阶梯矩阵).

矩阵的缩减行阶梯矩阵即行最简形矩阵.

调用格式: $R=rref(A)$ 

功能: 返回 A 矩阵的缩减行阶梯矩阵, 计算过程使用的是高斯—约当消元法和行主元法.

例8-7 试求下列矩阵的行最简形矩阵(缩减行阶梯矩阵)

$$
\mathbf {A} = \left( \begin{array}{c c c c} 1 & 0 & 2 & - 1 \\ 2 & 0 & 3 & 1 \\ 3 & 0 & 4 & - 3 \end{array} \right)
$$

$$
\boldsymbol {B} = \left( \begin{array}{c c c c} a & 1 & 2 & 4 \\ b & a & 3 & d \\ 4 & d & c & 5 \end{array} \right)
$$

```txt
(1)
>> A= sym([1 0 2 -1;2 0 3 1;3 0 4 -3]) %符号矩阵A由数值型矩阵转化而来
A =
[ 1, 0, 2, -1]
[ 2, 0, 3, 1]
[ 3, 0, 4, -3]
>> a1=rref(A)
a1 =
[ 1, 0, 0, 0]
[ 0, 0, 1, 0]
[ 0, 0, 0, 1]
>> B=[a 1 2 4;b a 3 d;4 d c 5]
(2)
B =
[a, 1, 2, 4]
[b, a, 3, d]
[ 4, d, c, 5]
>> b1=rref(B) %求矩阵B的缩减行阶梯矩阵b1
b1 =
[1, 0, 0, (4*c*a-10*a-d*c-12*d+2*d^2+15)/(c*a^2-c*b-8*a-3*a+2*d*b+12)]
```

$$
[ 0, 1, 0, \quad (a * d * c - 1 5 * a + 4 8 - 4 * c * b + 1 0 * b - 8 * d) / (c * a ^ {\wedge} 2 - c * b - 8 * a - 3 *
$$

$$
[ 0, 0, 1, \quad (5 * a ^ {\wedge} 2 - 5 * b - 1 6 * a - d ^ {\wedge} 2 * a + 4 * d * b + 4 * d) / (c * a ^ {\wedge} 2 - c * b - 8 * a -
$$

% 将 b1 表达式由机器格式转化为手写格式

$$
\% 1 = c a - c b - 8 a - 3 d a + 2 d b + 1 2
$$

(7) eig 命令(求矩阵的特征值和特征矢量).

调用格式：

a. $\mathrm{E} = \mathrm{eig(A)}$ 

返回由方阵A的特征值组成的矢量：

b. $[\mathrm{V},\mathrm{D}] = \mathrm{eig}(\mathrm{A})$ 

返回方阵 A 的特征值矩阵 D 和特征矢量矩阵 V，其中 A、V、D 之间满足 AV=VD；特征值矩阵 D 是以 A 的特征值为对角线的元素生成的对角阵；矩阵 A 的第 k 个特征值对应的特征矢量是矩阵 V 的第 k 列矢量，只有这样才有 AV=VD。

例8-8 已知矩阵 $\mathbf{A} = \begin{pmatrix} 1 & 2 \\ 2 & 3 \end{pmatrix}$ ，试求 $\mathbf{A}$ 的特征矢量、特征值矩阵以及特征矢量阵.

解

>> X= [1 2;2 3]; 

```txt
>> A= sym(X);    % A 为矩阵 X 转化来的符号矩阵
>> E1= eig(A)    % E1 是由矩阵 A 的特征值所组成的矢量
E1 =
[2+5^ (1/2)]
[2 - 5^ (1/2)]
>> [V1,D1]= eig(A)
V1 =    % V1 是矩阵 A 的特征矢量矩阵
[    1,    1]
[ 1/2+1/2*5^ (1/2), 1/2-1/2*5^ (1/2)]
D1 =    % D1 是矩阵 A 的特征值矩阵
[2+5^ (1/2),    0]
[    0,    2-5^ (1/2)]
```

(8) jordan 命令(求矩阵的约当标准形).

调用格式：
a. jordan(X)
返回方阵 X 的约当标准形，即将 X 标准化变成相似对角阵.
b. $[V, J] = \text{Jordan}(X)$ 

除了返回矩阵 X 的约当标准形外，还给出相似变换阵 V，并有 $V \backslash A * V = J$ ，即 $V^{-1} A * V = J$ .

例8-9 将如下矩阵对角化(即求出约当标准形)及相应的相似变换阵

$$
\boldsymbol {A} = \left( \begin{array}{l l l} 1 & 2 & 3 \\ 2 & 1 & 3 \\ 3 & 3 & 6 \end{array} \right)
$$

```txt
>> A= sym([1 2 3;2 1 3;3 3 6]);
>> al=jordan(A) % 返回矩阵 A 的约当标准形
al =
[0, 0, 0]
[0, -1, 0]
[0, 0, 9]
>> [V1,J1]=jordan(A) % 返回矩阵 A 的约当标准形 J1,返回相似变换阵 V1
V1 =
[1/3, 1/2, 1/6]
```

```txt
[1/3, -1/2, 1/6]
[ -1/3, 0, 1/3 ]
J1 =
[ 0, 0, 0 ]
[ 0, -1, 0 ]
[ 0, 0, 9 ] 
```

(9) poly 命令(求矩阵的特征多项式).

调用格式: $P=\text{poly}(X)$ 

功能: 若 X 为 $n \times n$ 的方阵, 则返回 X 的特征多项式 P

例8-10 试求如下矩阵 $X$ 的特征多项式

$$
\boldsymbol {X} = \left( \begin{array}{c c} a & b \\ c & d \end{array} \right)
$$

```txt
解
>> syms a b c d
>> X = [a b;c d];
>> P = poly(X) % 返回矩阵 X 的特征多项式
P =
x^2 - x * d - a * x + a * d - b * c
```

4. 线性代数方程组的求解

调用格式： $X =$ linsolve(A，B)

功能: 求 AX=B 的解, 返回 X

要求:该命令对矩阵 A 有严格的限制,A 必须是满秩的.

例8-11 求解如下线性系统

$$
\left( \begin{array}{c c c} a & d & g \\ b & e & h \\ c & f & k \end{array} \right) \boldsymbol {X} = \left( \begin{array}{c} m \\ n \\ p \end{array} \right)
$$

```erlang
解
>> syms a b c d e f g h k m n p
>> A = [a d g; b e h; c f k];
>> B = [m; n; p];
>> X = linsolve(A, B) % 得到 AX = B 的解 X
X =
```

$$
\begin{array}{r l} & {\left[ (d * n * k - d * h * p - g * f * n + g * e * p - m * e * k + m * f * h) / (- a * e * k + a * f * h + b * d * k - f * b * g + e * c * g - c * d * h) \right]} \\ & {\left[ (- a * n * k + a * h * p - b * g * p - h * c * m + n * c * g + b * m * k) / (- a * e * k + a * f * h + b * d * k - f * b * g + e * c * g - c * d * h) \right]} \\ & {\left[ (- f * b * m + a * f * n - a * e * p + e * c * m + b * d * p - c * d * n) / (- a * e * k + a * f * h + b * d * k - f * b * g + e * c * g - c * d * h) \right]} \\ & {\gg \text {pretty(X)} \quad \% \text {将X转化为手写格式}} \\ & {\left[ d n k - d h p - g f n + g e p - m e k - m f h \right]} \\ & {\left[ \quad \frac {}{} \right]} \\ & {\left[ \quad \% 1 \quad \right]} \\ & {\left[ \quad \right]} \\ & {\left[ - a n k + a h p - b g p - h c m - n c g + b m k \right]} \\ & {\left[ \quad \frac {}{} \right]} \\ & {\left[ \quad \% 1 \quad \right]} \\ & {\left[ \quad \right]} \\ & {\left[ - f b m + a f n - a e p + e c m + b d p - c d n \right]} \\ & {\left[ \quad \frac {}{} \right]} \\ & {\left[ \quad \% 1 \quad \right]} \\ & {\% 1 = - a e k + a f h + b d k - f b g + e c g - c d h} \end{array}
$$

显然手写格式要直观一些.

例8-12 求解如下线性方程组

$$
\left\{ \begin{array}{l} x _ {1} + x _ {2} + x _ {3} + x _ {4} = 5 \\ x _ {1} + 2 x _ {2} - x _ {3} + 4 x _ {4} = - 2 \\ 2 x _ {1} - 3 x _ {2} - x _ {3} - 5 x _ {4} = - 2 \\ 3 x _ {1} + x _ {2} + 2 x _ {3} + 1 1 x _ {4} = 0 \end{array} \right.
$$

## 解

```txt
>> A= sym([1 1 1 1;1 2 -1 4;2 -3 -1 -5;3 1 2 11])
A =
[ 1, 1, 1, 1]
[ 1, 2, -1, 4]
[ 2, -3, -1, -5]
[ 3, 1, 2, 11]
>> B= sym([5;-2;-2;0]) 
```

```txt
B =
[ 5]
[ -2]
[ -2]
[ 0]
>> X = linsolve(A,B)
X =
[ 1]
[ 2]
[ 3]
[ -1]
当然直接用数值计算也能得到同样的结果：
>> A = [1 1 1 1;1 2 -1 4;2 -3 -1 -5;3 1 2 11];
>> B = [5;-2;-2;0];
>> X = linsolve(A,B)
X =
[ 1]
[ 2]
[ 3]
[ -1]
```

作为符号矩阵的结束, 必须说明的是, 前述命令在数值型矩阵的运算中其调用形式要丰富得多, 功能也要强大得多, 读者可用 help 命令查阅. 之所以只在符号运算这一章讲述这些内容, 是为了突出 MATLAB 的符号处理功能是十分强大的, 为不出现重复介绍, 对数值矩阵读者可以自行验算.

## § 8.4 高级符号运算功能的实现——积分变换

本节主要介绍 MATLAB 提供的积分变换命令. MATLAB 提供了丰富的积分变换命令, 当读者掌握了这些命令以后就会发现使用 MATLAB 实现复杂的积分变换是很容易的一件事情.

## 一、傅氏变换及其逆变换

## 1. 傅氏变换

用来计算傅里叶(Fourier)变换的MATLAB命令为fourier，该命令按傅氏积分

公式

$$
F (w) = \int_ {- \infty} ^ {+ \infty} f (x) \mathrm{e} ^ {- \mathrm{i} x w} \mathrm{d} x
$$

计算，其调用的格式有以下几种：

$$
a. F = f o u r i e r (f)
$$

当 $f$ 是变量 $w$ 的函数即 $f = f(w)$ 时，则变换结果为 $F = F(t)$ ；当 $f$ 是其他变量的函数时，变换结果为 $w$ 的函数，即 $F = F(w)$ 。如果 $f$ 的表达式里有很多变量，则 MATLAB 按变量的优先级进行变换， $x$ 的优先权最大，即只要表达式中有 $x$ 则对 $x$ 进行变换，其他变量作常数处理；接下来是 $w$ ，如果表达式中没有 $x$ 和 $w$ 这两个变量，则该命令将对系统默认的变量进行傅里叶变换。

$$
b. F = f o u r i e r (f, v)
$$

该调用格式是用来指定变换结果为变量 v 的函数，即 $F = F(v)$ .

$$
\mathrm{c.} \quad \mathrm{F} = \text { fourier } (\mathrm{f}, \mathrm{u}, \mathrm{v})
$$

该调用格式是用来指定要对函数表达式作关于变量 u 的傅里叶变换，并且变换结果为变量 v 的函数.

## 2. 傅氏逆变换

用来计算傅氏逆变换的 MATLAB 命令为 ifourier, 该命令按公式

$$
f (x) = \frac {1}{2 \pi} \int_ {- \infty} ^ {\infty} F (w) e ^ {i w t} d w
$$

计算,其调用的格式有以下几种:

$$
a. f = i f o u r i e r (F)
$$

F 为待进行傅里叶逆变换的代数表达式,该命令对 F(w) 实行傅里叶逆变换得到一个自变量为 x 的函数 f(x). 如果 F=F(x) 则该命令将返回一个自变量为 t 的函数 f(t). 如果是其他变量的函数,甚至有好几个变量,最好用下面 c 格式.

$$
b. f = \text { ifourier } (F, v)
$$

该调用格式是用来指定变换结果为变量 v 的函数，即 $f = f(v)$ .

$$
c. f = \text { ifourier } (F, u, v)
$$

该调用格式是用来指定要对函数表达式作关于变量 u 的傅氏逆变换，并且变换结果为变量 v 的函数.

## 例8-13 求下列函数的傅氏变换

$$
f (t) = \sin^ {3} t \tag {1}
$$

$$
f (x) = \frac {1}{x}
$$

$$
(3) \delta (t - c)
$$

```txt
解 (1)
>> syms t
>> fourier((sin(t))^3)
ans =
1/4 * i * pi * Dirac(w - 3) - 3/4 * i * pi * Dirac(w - 1) + 3/4 * i * pi * Dirac(w + 1) - 1/4 * i * pi * Dirac(w + 3)
Dirac 函数就是在积分变换中提到的 δ 函数.
(2)
>> syms x
>> F = fourier(1/x)
F =
i * pi * (Heaviside(-w) - Heaviside(w))
(3)
>> clear
>> syms t c w
>> F = fourier(sym('Dirac(t - c)'), t, w) % 对 t 求傅氏变换，结果为 w 的函数
F =
exp(-i * c * w)
```

注意 这里 $\delta(t - c)$ 函数输入格式要转换为符号对象 MATLAB 才能认识.

例8-14 对函数 $F(y) = \mathrm{e}^{-\frac{9y^2}{2}}$ 进行傅氏逆变换，并把结果表示为自变量b的函数.

```txt
解
>> syms y b
>> f= ifourier(exp(-9 * (y^2)/2), y, b)
f=
1/18 * 2^(1/2) * 9^(1/2)/pi^(1/2) * exp(-1/18 * b^2)
上述函数即为高斯分布函数。
```

上述函数即为高斯分布函数：

$$
f (b) = \frac {1}{3 \sqrt {2 \pi}} \mathrm{e} ^ {- \frac {h ^ {2}}{1 8}}
$$

## 二、拉氏变换及其逆变换

## 1. 拉氏变换

$$
F (s) = \int_ {c t} ^ {+ \infty} f (t) \mathrm{e} ^ {- s t} \mathrm{d} t
$$

计算，其调用格式有以下几种：

```txt
a. F=laplace(f) 
```

f 为待进行拉普拉斯变换的代数表达式，其默认变量为 t，若 f 中不含 t 则针对系统默认的变量对表达式进行拉普拉斯变换，该调用格式返回的函数其默认自变量为 s，即 $F = F(s)$ 。如果 f 是 s 的函数，即 $f = f(s)$ ，则返回结果为 $F = F(t)$ 。

```txt
b. F=laplace(f, t) 
```

指定返回结果是 F 自变量为 t 的函数, 而不是系统默认的 s.

```javascript
c. F=laplace(f, u, v) 
```

该调用格式要求对 f 中的 u 变量进行拉普拉斯变换, 返回值的自变量指定为 v, 而不是系统默认的 s.

## 2. 拉氏逆变换

MATLAB 实现拉普拉斯逆变换的命令为 ilaplace, 该命令按公式

$$
f (t) = \frac {1}{2 \pi \mathrm{i}} \int_ {\beta - 1} ^ {\beta + 1} F (s) \mathrm{e} ^ {s t} \mathrm{d} s
$$

计算，其调用格式有以下几种：

```txt
a. f=ilaplace(F) 
```

F 为待进行拉普拉斯逆变换的代数表达式, 其默认变量为 s, 该调用格式返回的函数其默认自变量为 t. 如果 $F = F(t)$ , 则该调用格式返回结果为 $f = f(x)$ .

```txt
b. f=ilaplace(F, v) 
```

该调用格式用来指定返回结果 $f$ 是自变量为 $v$ 的函数，而不是系统默认的 $t$ .

c. $f = \text{ilaplace}(F, u, v)$ 

要求对 F 中的 u 变量进行拉普拉斯逆变换, 返回值的自变量指定为 v.

## 例8-15 写出以下命令执行结果

```matlab
syms a b c s t w x y
F1= laplace(b * t^2)    % 对 b * t^2 进行拉普拉斯变换
F2= laplace(1+ exp(a * s))    % 对 exp(a * s)进行拉普拉斯变换
F3= laplace(cos(w * x), y)    % 按系统默认变量对 sin(w * x)进行拉氏变换并把结果表示
    % 为 y 的函数
F4= laplace(x * sin(c * x), c, t)    % 对 x * sin(c * x)中的 c 进行拉氏变换并把结果表示为 t 的% 函数
```

```txt
F5= laplace(diff(sym('f(t)')) % 先求 f(t)的微分再求拉氏变换
解
>> syms a b c s t w x y
>> F1= laplace(b * t^2)
F1=
2 * b/s^3
>> F2= laplace(1+ exp(a * s))
F2=
1/t+ 1/(t - a)
>> F3= laplace(cos(w * x), y)
F3=
y/(y^2 + w^2)
>> F4= laplace(x * sin(c * x), c, t)
F4=
x^2/(t^2 + x^2)
>> F5= laplace(diff(sym('f(t)'))) 
F5=
s * laplace(f(t), t, s) - f(0)
```

例8-16 对函数 $f(t) = \mathrm{e}^{rt + 2t}$ 进行拉氏变换，先用系统默认变量求，再把所得结果表示为变量 $y$ 的函数，然后指定对变量 $s$ 进行变换，结果表示为变量 $u$ 的函数.

解
>> syms t x y s u
>> f = exp(x * t + 2 * t);
>> F1 = laplace(f) % F1 是变量 s、x 的函数
F1 =
1/(s - x - 2)
>> F2 = laplace(f, y) % F2 是变量 y、x 的函数
F2 =
1/(y - x - 2)
>> F3 = laplace(f, s, u) % 对 f 中的变量 s 求拉氏变换，结果表示为 u 的函数
F3 =
exp(x * t + 2 * t)/u
例 8 - 17 试求下列函数的拉氏逆变换
(1) $\frac{1}{t + 3}$ (2) $\frac{1}{s^2 + 4}$ (3) $\frac{2s + 3}{s^2 + 9}$ (4) $\frac{3y}{y^2 + w^2}$ 

```matlab
解
>> syms s t w x y
>> f1= ilaplace(1/(t+3)) % 第(1)题所得结果是变量 x 的函数
f1 =
exp(-3 * x)
>> f2= ilaplace(1/(s^2+4)) % 第(2)题所得结果是变量 t 的函数
f2 =
1/4 * 4^(1/2) * sin(4^(1/2) * t)
>> f3= ilaplace((2 * s+3)/(s^2+9)) % 第(3)题所得结果是变量 t 的函数
f3 =
2 * cos(3 * t)+sin(3 * t)
>> f4= ilaplace(3 * y/(y^2+w^2)) % 第(4)题系统对默认变量 y 求拉氏变换, 所得 % 结果是变量 t 的函数
f4 =
3 * cos((w^2)(1/2) * t)
>> f4= ilaplace(3 * y/(y^2+w^2),w,x) % 第(4)题指定对 w 求拉氏变换, 所得结果是变量 x 的函数
f4 =
3 * y/(y^2)(1/2) * sin((y^2)(1/2) * x)
```

## 三、Z变换及其逆变换

## 1. Z 变换

MATLAB 实现 Z 变换的命令为 ztrans, 该命令按公式

$$
F (z) = \sum_ {n = 0} ^ {+ \infty} f (n) z ^ {- n}
$$

计算单边 $Z$ 变换，其调用格式有以下几种：

```lisp
a. F=ztrans(f) 
```

f 为待进行 Z 变换的表达式, 其默认变量为 n, 返回的函数其默认自变量为 z. 如果 $f = f(z)$ 则该命令返回结果是变量 w 的函数. 若 f 中没有 n、z 这两变量, 那么该命令针对系统默认的变量进行变换.

该调用格式用来指定返回结果是自变量为 $\mathbf{v}$ 的函数，而不是系统默认的 $z$ 

该调用格式用来指定对 f 中的 m 变量进行 Z 变换，返回值的自变量指定为 v.

## 2. Z 逆变换

MATLAB 实现 Z 逆变换的命令为 iztrans，该命令按公式

$$
f (n) = \frac {1}{2 \pi \mathrm{i}} \oint_ {z ^ {n - 1} R} F (z) z ^ {n - 1} \mathrm{d} z
$$

计算，其中 $n=1,2,\cdots$ ，其调用格式有以下几种：

a. $f = \mathrm{iztrans}(\mathbb{F})$ 

F 为待进行 Z 逆变换的表达式, 其默认变量为 z, 返回的函数其默认自变量为 n. 如果 F 的自变量是 n, 则该命令返回结果是变量为 k 的函数. 若 F 中没有 z、n 这两变量, 那么该命令针对系统默认的变量进行变换.

```txt
b. f=iztrans(F, m) 
```

该调用格式用来指定返回结果是自变量为 $\mathfrak{m}$ 的函数.

```txt
c. f=iztrans(F, v, m) 
```

该调用格式用来指定对 v 变量进行 Z 逆变换，返回值的自变量指定为 m.

## 例8-18 按要求求下列函数的Z变换

(1) 3" 要求：用默认变量求，返回结果 F1 用默认变量表示.

(2) $3^{k}\sin (2n)$ 要求：用默认变量求，返回结果F2表示成 $\mathbf{v}$ 的函数.

(3) $3^{k}\cos(kn)$ 要求：先用默认变量求，再对变量 k 求，返回结果 F31、F32 均表示成 v 的函数.

(4) $3^{kxz}$ 要求：先用默认变量求，返回结果F41用默认变量；再对变量k、n、z求，返回结果F42、F43、F44都表示成变量v的函数.

```txt
解
>> syms k n v z
>> F1 = ztrans(3^n)
F1 =
1/3 * z/(1/3 * z - 1)
>> F2 = ztrans((3^k) * sin(2 * n), v)
F2 =
2 * 3^k * v * cos(1) * sin(1)/(2 * v + v^2 - 4 * v * cos(1)^2 + 1)
>> F31 = ztrans((3^k) * cos(k * n), v)
F31 =
3^k * (v - cos(k)) * v/(v^2 - 2 * v * cos(k) + 1)
```

```txt
>> F32= ztrans((3^k) * cos(k * n), k, v)
F32=
1/3 * (1/3 * v - cos(n)) * v/(1/9 * v^2 - 2/3 * v * cos(n) + 1)
>> F41= ztrans(3^(k * n * z))
F41=
z/exp(log(3) * k * z)/(z/exp(log(3) * k * z) - 1)
>> F42= ztrans(3^(k * n * z), k, v)
F42=
v/exp(log(3) * n * z)/(v/exp(log(3) * n * z) - 1)
>> F43= ztrans(3^(k * n * z), n, v)
F43=
v/exp(log(3) * k * z)/(v/exp(log(3) * k * z) - 1)
>> F44= ztrans(3^(k * n * z), z, v)
F44=
v/exp(log(3) * k * n)/(v/exp(log(3) * k * n) - 1) 
```

例8-19 求下列函数的 $Z$ 逆变换.

(1) $\frac{2z}{z-5}$ ，按默认变量求.

(2) $\frac{n}{n+1}$ ，按默认变量求.

(3) $e^{\frac{z}{2}}$ ，对变量z求，结果表示为变量k的函数.

解

```txt
(1)
>> syms z
>> iztrans((2 * z)/(z - 5))
ans=
2 * 5^n
(2)
>> syms n
>> iztrans(n/(n + 1))
ans=
(-1)^k
(3)
>> syms x z k 
```

```julia
>> iztrans(exp(x/z), z, k)
ans=
x^k/k! 
```

MATLAB可以进行数值计算、符号计算、可以使数据可视化等.利用各种工具箱，可解几乎所有工程计算问题，在这里只是就线性代数矩阵运算、矢量运算、积分变换作一个抛砖引玉的介绍.有了这些介绍，相信读者对书中前七章的大部分习题都可用MATLAB来做出答案，在书后的参考答案中，作者已经使用MATLAB进行了验证，读者不妨一试，本章也就不再安排习题.必须说明的是，作者将本章内容放在本书中并不是有意让读者放弃对线性代数与积分变换基本概念的学习、理解，甚至完全依赖MATLAB来解题，特别在学习阶段是不可取的，MATLAB仅仅只是供人使用的功能强大的工具.

在线性代数与积分变换中还用到的 MATLAB 命令列于后面附录 IV.

## 附录Ⅰ 傅氏变换简表

<table><tr><td rowspan="2">序号</td><td colspan="3">象原函数f(t)</td><td colspan="2">象函数F(ω)</td></tr><tr><td>函数名称</td><td>表达式</td><td>图象</td><td>表达式</td><td>频谱|F(ω)|的图像</td></tr><tr><td>1</td><td>三角形脉冲</td><td>{A(1-2|t|, |t|&lt;τ/20, |t|&gt;τ/2}</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/64bc2537f547230bdbb97374756f36a9050dc60e26ab7bb5d9d50e52cd9b60c3.jpg"/></td><td>4A(1-cos ωτ/2/τω2)</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/389729fc39ad0fe18c507a8fe4b270324c397efd055472c5bbd0ab854ce96b68.jpg"/></td></tr><tr><td>2</td><td>矩形单脉冲</td><td>{E, |t|≤τ/20, |t|≥τ/2}</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/d0dea9d4963e443f3a43b37c9dcbe2c9fb6ed9711fe1f9af5e7c1079caf331b0.jpg"/></td><td>2E sin ωτ/2ω</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/b28dae743503c66f1e66dd00339f551aa035aa807f700ffdbdc8679c3ca90b1c.jpg"/></td></tr><tr><td>3</td><td>指数衰减函数</td><td>e-βu(t)(β&gt;0)</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/be189519bfa460e231d4bbab629b860c065be00c13573c9d631286fbdd063e09.jpg"/></td><td>1/β+jω</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/5cd070d4850b107e0057687671885893805ca765bdeda2b68c677c6bf8e7ed18.jpg"/></td></tr><tr><td>4</td><td>钟形脉冲</td><td>Ae-βr2(β&gt;0)</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/012c4995c4dbe3879f909d449adce1c8add0588ed68c4a5bc996191730e6dd59.jpg"/></td><td>√π/βAe-α2/ij</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/8660a6bf4f2816e4ad7f12bf4847054f8544a584b291ec059b3a75bb8a4d78f3.jpg"/></td></tr><tr><td>5</td><td>高斯分布函数</td><td>1/√2πσ e-t2/2σ2</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/47194ce6943e98a6ff3e936ce2126cdfe90a7763cccc0e60d2196c89c508b19d.jpg"/></td><td>e-ε2ω2/2</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/8be7e52eb39b4fafb99c65ad4df49945080a70a0484c2025292e69b3a9496924.jpg"/></td></tr><tr><td rowspan="2">序号</td><td colspan="3">象原函数<eq>f(t)</eq></td><td colspan="2">象函数<eq>F(\omega)</eq></td></tr><tr><td>函数名称</td><td>表达式</td><td>图象</td><td>表达式</td><td>频谱<eq>|F(\omega)|</eq>的图像</td></tr><tr><td rowspan="2">6</td><td rowspan="2">傅里叶核</td><td rowspan="2"><eq>\frac{\sin\omega_{0}t}{\pi t}</eq></td><td rowspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/33f8f8530ef611a55c1d06ac13575060e5cedcf18854989ae96259ad493ac98a.jpg"/></td><td rowspan="2"><eq>\begin{cases}1,|\omega|&lt;\omega_{0}\\0,|\omega|&gt;\omega_{0}\end{cases}</eq></td><td rowspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/6a598a43fde99dfa26cb65c6786bfad26bdd19dfd36d8fb78aba9544ac21bf8d.jpg"/></td></tr><tr></tr><tr><td>7</td><td>单位脉冲</td><td><eq>\delta(t)</eq></td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/692c90f96292f94770d78f8112bad2e4a905835c3531f31ad0444cc61b0efe5e.jpg"/></td><td>1</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/9c3efebc6c2998b0039647789431846d248b06b9cc961bd5364041c685723067.jpg"/></td></tr><tr><td rowspan="2">8</td><td rowspan="2">周期性脉冲</td><td rowspan="2"><eq>\sum_{n=-1}^{+}\delta(t-nT)</eq>(T为周期)</td><td rowspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/4c728e518c6aad6d298edd5404c58c250cebd35c1a3d9d47bee917dac2e769f4.jpg"/></td><td rowspan="2"><eq>\frac{2\pi}{T}\sum_{n=-1}^{+}\delta(\omega-\frac{2n\pi}{T})</eq></td><td rowspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/767da856d4ecb9d98bc547238437a875bd63d91fc7b5c9d1ba88ddb84f1ace09.jpg"/></td></tr><tr></tr><tr><td>9</td><td>单位函数</td><td><eq>u(t)</eq></td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/00004b85a8fd3c827efe05cb8c17ceaaf759ce93f3058c9cd6095c089d75a812.jpg"/></td><td><eq>\frac{1}{j\omega}+\pi\delta(\omega)</eq></td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/4cdf040f774dca5d4beeedbb4ec78d513655a5b9f87b4332a01b4500d2dc21ec.jpg"/></td></tr><tr><td rowspan="2">10</td><td rowspan="2">矩形射频脉冲</td><td rowspan="2"><eq>\begin{cases}E\cos\omega_{0}t,|t|&lt;\frac{\tau}{2}\\0,|t|&gt;\frac{\tau}{2}\end{cases}</eq></td><td rowspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/e8fc95ce75fb4e0be083f1fdaa14e67177120ebfa5f19233110f16f3c87c1f9c.jpg"/></td><td rowspan="2"><eq>\frac{E\tau}{2}\left[\frac{\sin(\omega-\omega_{0})\frac{\tau}{2}}{(\omega-\omega_{0})\frac{\tau}{2}}+\frac{\sin(\omega+\omega_{0})\frac{\tau}{2}}{(\omega+\omega_{0})\frac{\tau}{2}}\right]</eq></td><td rowspan="2"><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/bc223b1a7667888856dc4575b63b1918789a2d756550e755d6b184ecb79ed897.jpg"/></td></tr><tr></tr></table>


续表


<table><tr><td>序号</td><td>象原函数f(t)</td><td>象函数F(ω)</td></tr><tr><td>11</td><td>1</td><td>2πδ(ω)</td></tr><tr><td>12</td><td>sgn t</td><td><eq>\frac{2}{j\omega}</eq></td></tr><tr><td>13</td><td>t"</td><td>2πj"δ(n)(ω)</td></tr><tr><td>14</td><td>|t|</td><td><eq>-\frac{2}{\omega^2}</eq></td></tr><tr><td>15</td><td><eq>\frac{1}{|t|}</eq></td><td><eq>\frac{\sqrt{2\pi}}{| \omega |}</eq></td></tr><tr><td>16</td><td><eq>\frac{1}{\sqrt{|t|}}</eq></td><td><eq>\sqrt{\frac{2\pi}{|\omega|}}</eq></td></tr><tr><td>17</td><td>ejat</td><td>2πδ(ω-a)</td></tr><tr><td>18</td><td>t"ejat</td><td>2πj"δ(n)(ω-a)</td></tr><tr><td>19</td><td>cosω0t</td><td>π[δ(ω+ω0)+δ(ω-ω0)]</td></tr><tr><td>20</td><td>sinω0t</td><td>jπ[δ(ω+ω0)-δ(ω-ω0)]</td></tr><tr><td>21</td><td>sin at2</td><td><eq>\sqrt{\frac{\pi}{a}}\cos\left(\frac{\omega^2}{4a}+\frac{\pi}{4}\right)</eq></td></tr><tr><td>22</td><td>cos at2</td><td><eq>\sqrt{\frac{\pi}{a}}\cos\left(\frac{\omega^2}{4a}-\frac{\pi}{4}\right)</eq></td></tr><tr><td>23</td><td><eq>\frac{1}{t}\sin at</eq></td><td><eq>\begin{cases}\pi,|\omega|\leq a\\0,|\omega|&gt;a\end{cases}</eq></td></tr><tr><td>24</td><td><eq>\frac{1}{t^2}\sin^2 at</eq></td><td><eq>\begin{cases}\pi(a-\frac{|\omega|}{2}),|\omega|\leq 2a\\0,|\omega|&gt;2a\end{cases}</eq></td></tr><tr><td>25</td><td><eq>\frac{\sin at}{\sqrt{|t|}}</eq></td><td>j<eq>\sqrt{\frac{\pi}{2}}\left(\frac{1}{\sqrt{|\omega+a|}}-\frac{1}{\sqrt{|\omega-a|}}\right)</eq></td></tr><tr><td>26</td><td><eq>\frac{\cos at}{\sqrt{|t|}}</eq></td><td><eq>\sqrt{\frac{\pi}{2}}\left(\frac{1}{\sqrt{|\omega+a|}}+\frac{1}{\sqrt{|\omega-a|}}\right)</eq></td></tr><tr><td>27</td><td>u(t-c)</td><td>1/jωe-ja+πδ(ω)</td></tr><tr><td>28</td><td>u(t)·tn</td><td>n!/(jω)n+1+πj*δ(n)(ω)</td></tr><tr><td>29</td><td>u(t)sina</td><td>a/a2-ω2+π/2j[δ(ω-ω0)-δ(ω+ω0)]</td></tr><tr><td>30</td><td>u(t)cosat</td><td>jω/a2-ω2+π/2[δ(ω-ω0)+δ(ω+ω0)]</td></tr><tr><td>31</td><td>u(t)eia</td><td>1/j(ω-a)+πδ(ω-a)</td></tr><tr><td>32</td><td>u(t-c)eia</td><td>1/j(ω-a)e-(jω-a)c+πδ(ω-a)</td></tr><tr><td>33</td><td>u(t)eia t"</td><td>n!/[j(ω-a)]n+1+πj*δ(n)(ω-a)</td></tr><tr><td>34</td><td>δ(t-c)</td><td>e-ja</td></tr><tr><td>35</td><td>δ(a)(t)</td><td>(jω)n</td></tr><tr><td>36</td><td>δ(n)(t-c)</td><td>(jω)n e-ja</td></tr><tr><td>37</td><td>ea(t), Re(a)&lt;0</td><td>-2a/ω2+a2</td></tr><tr><td>38</td><td>e-a2, Re(a)&gt;0</td><td>√(π/2)e-2/4a</td></tr><tr><td>39</td><td>1/a2+t2, Re(a)&lt;0</td><td>-π/a e^a|ω|</td></tr><tr><td>40</td><td>t/(a2+t2)2, Re(a)&lt;0</td><td>jωπ/2a e^a|ω|</td></tr><tr><td>41</td><td>e^b/a2+t2, Re(a)&lt;0, b为实数</td><td>-π/a e^a|ω-b|</td></tr><tr><td>42</td><td>cosbt/a2+t2, Re(a)&lt;0, b为实数</td><td>-π/2a [e^a|ω-b| + e^a|ω+b|]</td></tr><tr><td>43</td><td><eq>\frac{\sin bt}{a^2 + t^2}</eq>, Re(a)&lt;0,b为实数</td><td><eq>-\frac{\pi}{2aj}\left[e^{a|\omega - b|} - e^{a|\omega + b|}\right]</eq></td></tr><tr><td>44</td><td><eq>\frac{1}{\cosh at}</eq></td><td><eq>\frac{\pi}{a}\frac{1}{\cosh\frac{\pi\omega}{2a}}</eq></td></tr><tr><td>45</td><td><eq>\frac{\sin hat}{\sinh\pi t}</eq>, <eq>-\pi &lt; a &lt; \pi</eq></td><td><eq>\frac{\sin a}{\cosh\omega + \cos a}</eq></td></tr><tr><td>46</td><td><eq>\frac{\sin hat}{\cosh\pi t}</eq>, <eq>-\pi &lt; a &lt; \pi</eq></td><td><eq>-2j\frac{\sin\frac{a}{2}\sinh\frac{\omega}{2}}{\cosh\omega + \cos a}</eq></td></tr><tr><td>47</td><td><eq>\frac{\cosh at}{\cosh\pi t}</eq>, <eq>-\pi &lt; a &lt; \pi</eq></td><td><eq>2\frac{\cos\frac{a}{2}\cosh\frac{\omega}{2}}{\cosh\omega + \cos a}</eq></td></tr></table>

## 附录Ⅱ 拉氏变换简表

<table><tr><td>序号</td><td>象原函数 f(t), t≥0</td><td>象函数 F(s)</td></tr><tr><td>1</td><td>1</td><td>1/s</td></tr><tr><td>2</td><td>sgn(t)</td><td>1/s</td></tr><tr><td>3</td><td>u(t)</td><td>1/s</td></tr><tr><td>4</td><td>δ(t)</td><td>1</td></tr><tr><td>5</td><td>δ(n)(t)</td><td>s"</td></tr><tr><td>6</td><td>e"</td><td>1/s-a</td></tr><tr><td>7</td><td>tm, (m&gt;-1)</td><td>Γ(m+1)/sm+1</td></tr><tr><td>8</td><td>t·u(t)</td><td>1/s2</td></tr><tr><td>9</td><td>tm·u(t), (m&gt;-1)</td><td>Γ(m+1)/sm+1</td></tr><tr><td>10</td><td>tm e", (m&gt;-1)</td><td>Γ(m+1)/(s-a)m+1</td></tr><tr><td>11</td><td>sinat</td><td>a/s2+a2</td></tr><tr><td>12</td><td>cosat</td><td>s/s2+a2</td></tr><tr><td>13</td><td>sin2t</td><td>1/2(1/s-s2+4)</td></tr><tr><td>14</td><td>cos2t</td><td>1/2(1/s+s2+4)</td></tr><tr><td>15</td><td>tm sinat, (m&gt;-1)</td><td>Γ(m+1)/2j(s2+a2)m+1·[(s+ja)m+1-(s-ja)m+1]</td></tr><tr><td>16</td><td>twcosat, (m&gt;-1)</td><td>Γ(m+1)/2(s2+a2)m-1·[(s+ja)m+1+(s-ja)m-1]</td></tr><tr><td>17</td><td>sinhat</td><td>a/s2-a2</td></tr><tr><td>18</td><td>coshat</td><td>s/s2-a2</td></tr><tr><td>19</td><td>t·sinhat</td><td>2as/(s2-a2)2</td></tr><tr><td>20</td><td>t·coshat</td><td>s2+a2/(s2-a2)2</td></tr><tr><td>21</td><td>e"sin(at+c)</td><td>(s+b)sinc+acosc/(s+b)2+a2</td></tr><tr><td>22</td><td>sinatsinbt</td><td>2abs/[s2+(a+b)2][s2+(a-b)2]</td></tr><tr><td>23</td><td>e"−e"</td><td>a-b/(s-a)(s-b)</td></tr><tr><td>24</td><td>ae"−be"</td><td>(a-b)s/(s-a)(s-b)</td></tr><tr><td>25</td><td>1/a sinat - 1/b sinbt</td><td>b2-a2/(s2+a2)(s2+b2)</td></tr><tr><td>26</td><td>cosat-cosbt</td><td>(b2-a2)s/(s2+a2)(s2+b2)</td></tr><tr><td>27</td><td>1/ a2(1-cosat)</td><td>1/s(s2+a2)</td></tr><tr><td>28</td><td>1/a3(at-sinat)</td><td>1/s2(s2+a2)</td></tr><tr><td>29</td><td>1/a4(cosat-1)+1/2a2t2</td><td>1/s3(s2+a2)</td></tr><tr><td>30</td><td>1/a1(coshat-1)-1/2a2t2</td><td>1/s3(s2-a2)</td></tr><tr><td>31</td><td>1/2a3(sinat-atcosat)</td><td>1/(s2+a2)2</td></tr><tr><td>32</td><td>sinatcoshat-cosatsinhat</td><td>4a3/s1+4a4</td></tr><tr><td>33</td><td><eq>\frac{1}{2a^2}\sin at\sin hat</eq></td><td><eq>\frac{s}{s^4 + 4a^4}</eq></td></tr><tr><td>34</td><td><eq>\frac{1}{2a^3}(\sin hat - \sin at)</eq></td><td><eq>\frac{1}{s^4 - a^4}</eq></td></tr><tr><td>35</td><td><eq>\frac{1}{2a^2}(\coshat - \cos at)</eq></td><td><eq>\frac{s}{s^4 - a^4}</eq></td></tr><tr><td>36</td><td><eq>\frac{2}{t}\sin hat</eq></td><td><eq>\ln \frac{s+a}{s-a} = 2\arctanh \frac{a}{s}</eq></td></tr><tr><td>37</td><td><eq>\frac{2}{t}(1 - \cos at)</eq></td><td><eq>\ln \frac{s^2 + a^2}{s^2}</eq></td></tr><tr><td>38</td><td><eq>\frac{2}{t}(1 - \cosh at)</eq></td><td><eq>\ln \frac{s^2 - a^2}{s^2}</eq></td></tr><tr><td>39</td><td><eq>\frac{1}{t}\sin at</eq></td><td><eq>\arctan \frac{a}{s}</eq></td></tr><tr><td>40</td><td><eq>\frac{1}{t}(\coshat - \cos bt)</eq></td><td><eq>\ln \sqrt{\frac{s^2 + b^2}{s^2 - a^2}}</eq></td></tr><tr><td>41</td><td><eq>\frac{1}{2a}(\sin at + at\cos at)</eq></td><td><eq>\frac{s^2}{(s^2 + a^2)^2}</eq></td></tr><tr><td>42</td><td><eq>\frac{1}{a^2}(1 - \cos at) - \frac{1}{2a^3}tsinat</eq></td><td><eq>\frac{1}{s(s^2 + a^2)^2}</eq></td></tr><tr><td>43</td><td><eq>(1 - at)e^{-at}</eq></td><td><eq>\frac{s}{(s + a)^2}</eq></td></tr><tr><td>44</td><td><eq>t\left(1 - \frac{a}{t}t\right)e^{-at}</eq></td><td><eq>\frac{s}{(s + a)^3}</eq></td></tr><tr><td>45</td><td><eq>\frac{1}{a}(1 - e^{-at})</eq></td><td><eq>\frac{1}{s(s + a)}</eq></td></tr><tr><td>462</td><td><eq>\frac{1}{ab} + \frac{1}{b - a}\left(\frac{e^{-bt}}{b} - \frac{e^{-at}}{a}\right)</eq></td><td><eq>\frac{1}{s(s + a)(s + b)}</eq></td></tr><tr><td>472</td><td><eq>\frac{e^{-at}}{(b - a)(c - a)} + \frac{e^{-bt}}{(a - b)(c - b)} + \frac{e^{-at}}{(a - c)(b - c)}</eq></td><td><eq>\frac{1}{(s + a)(s + b)(s + c)}</eq></td></tr><tr><td>482</td><td><eq>\frac{ae^{-at}}{(c - a)(a - b)} + \frac{be^{-bt}}{(a - b)(b - c)} + \frac{ce^{-at}}{(b - c)(c - a)}</eq></td><td><eq>\frac{s}{(s + a)(s + b)(s + c)}</eq></td></tr><tr><td>492</td><td><eq>\frac{a^2e^{-at}}{(c - a)(b - a)} + \frac{b^2e^{-bt}}{(a - b)(c - b)} + \frac{c^2e^{-at}}{(b - c)(a - c)}</eq></td><td><eq>\frac{s^2}{(s + a)(s + b)(s + c)}</eq></td></tr><tr><td>502</td><td>e-α-e^k[(1-(a-b)t)]/(a-b)^2</td><td>1/(s+a)(s+b)^2</td></tr><tr><td>512</td><td>[a-b(a-b)t]e^-k-a e^-u/(a-b)^2</td><td>s/(s+a)(s+b)^2</td></tr><tr><td>52</td><td>e-α-e^k/2(cos√3at/2-√3sin√3at/2)</td><td>3a^2/s^3+a^3</td></tr><tr><td>53</td><td>1/√πt</td><td>1/s</td></tr><tr><td>54</td><td>2√t/π</td><td>1/s√s</td></tr><tr><td>55</td><td>1/√πt e^α(1+2at)</td><td>s/(s-a)√s-a</td></tr><tr><td>56</td><td>1/2√πt^3(e^k-e^u)</td><td>√s-a-√s-b</td></tr><tr><td>57</td><td>1/√πt cos2√at</td><td>1/s e^-a/s</td></tr><tr><td>58</td><td>1/√πt cosh2√at</td><td>1/s e^a/s</td></tr><tr><td>59</td><td>1/√πt sin2√at</td><td>1/s√s e^-a/s</td></tr><tr><td>60</td><td>1/√πt sinh2√at</td><td>1/s√s e^n</td></tr><tr><td>61</td><td>1/t (e^k-e^u)</td><td>ln s-a/s-b</td></tr><tr><td>623</td><td>1/πt sin(2a√t)</td><td>erf(a/s)</td></tr><tr><td>634</td><td>1/√πt e^-2√f</td><td>1/s e^a/√s erfc(a/s)</td></tr><tr><td>64</td><td>erfc(a/2√t)</td><td>1/s e-af</td></tr><tr><td>65</td><td>erf(t/2a)</td><td>1/s e2,2 erfc(as)</td></tr><tr><td>66</td><td>1/√πe-2√a</td><td>1/s eα erfc(√a/s)</td></tr><tr><td>67</td><td>1/√π(t+a)</td><td>1/√s e∞ erfc(√as)</td></tr><tr><td>68</td><td>1/√a erf(√at)</td><td>1/s√s+a</td></tr><tr><td>69</td><td>1/√a eω erf(c√at)</td><td>1/√s(s-a)</td></tr><tr><td>70°</td><td>Jn(at)</td><td>1/√s2+a2</td></tr><tr><td>71°</td><td>Io(at)</td><td>1/√s2-a2</td></tr><tr><td>72</td><td>Jn(2√at)</td><td>1/s e-a</td></tr><tr><td>73</td><td>e-bIo(at)</td><td>1/√(s+b)2-a2</td></tr><tr><td>74</td><td>t·Jn(at)</td><td>s/(s2+a2)3/2</td></tr><tr><td>75</td><td>t·Io(at)</td><td>s/(s2-a2)3/2</td></tr><tr><td>76</td><td>J0(a√t(t+2b))</td><td>1/√s2+a2e(b-s-√c2+a2)</td></tr></table>

① $\Gamma(m)=\int_{0}^{+\infty}x^{m-1}e^{-x}dx\quad(m>0)$ ，称为 $\Gamma$ 函数 (Gamma 函数)，其递推公式为 $\Gamma(m+1)=m\Gamma(m)$ .
当 m 为正整数时 $\Gamma(m+1)=m!$ ; 当 m 取值在两整数之间时，由递推公式可得 $\Gamma(m+1)=m\Gamma(m)=\cdots=m(m-1)(m-2)\cdots(m-n)\Gamma(m-n)(0<m-n<1)$ .

② 式中 $a, b, c$ 为不相等的常数.

③ $\operatorname{erf}(x) = \frac{2}{\sqrt{\pi}} \int_{0}^{x} \mathrm{e}^{-t^2} \, \mathrm{d}t$ ，称为误差函数.

$\operatorname{erfc}(x) = 1 - \operatorname{erf}(x) = \frac{2}{\sqrt{\pi}}\int_{r}^{+\infty}\mathrm{e}^{-r^2}\mathrm{d}t$ ，称为余误差函数.

④ $I_{n}(x)=\mathrm{j}^{-n}J_{n}(j,x)$ ， $J_{n}$ 称为第一类 n 阶贝塞尔(Bessel)函数。 $I_{n}$ 称为第一类 n 阶变形的贝塞尔函数，或称为虚宗量的贝塞尔函数。

## 附录Ⅲ Z 变换简表

<table><tr><td>序号</td><td>序列</td><td>Z变换</td><td>收敛域</td></tr><tr><td>1</td><td>δ(n)</td><td>1</td><td>整个z平面</td></tr><tr><td>2</td><td>u(n)</td><td>z/z-1</td><td>|z|&gt;1</td></tr><tr><td>3</td><td>δ(n-m)</td><td>z&quot;</td><td>除z=0(m&gt;0)或z=∞(m&lt;0)外的z平面</td></tr><tr><td>4</td><td>a*u(n)</td><td>z/z-a</td><td>|z|&gt;a</td></tr><tr><td>5</td><td>nu(n)</td><td>z/(z-1)2</td><td>|z|&gt;1</td></tr><tr><td>6</td><td>na*u(n)</td><td>az/(z-a)2</td><td>|z|&gt;a</td></tr><tr><td>7</td><td>n(n-1)···(n-m+1)/m!u(n)</td><td>z/(z-1)m+1</td><td>|z|&gt;1</td></tr><tr><td>8</td><td>(n+1)a*u(n)</td><td>z²/(z-a)²</td><td>|z|&gt;a</td></tr><tr><td>9</td><td>[sinωn]u(n)</td><td>[sinωn]z/z²-[2cosωn]z+1</td><td>|z|&gt;1</td></tr><tr><td>10</td><td>[cosωn]u(n)</td><td>z²-[cosωn]z/z²-[2cosωn]z+1</td><td>|z|&gt;1</td></tr></table>

## 附录IV 线性代数与积分变换中使用的MATLAB命令函数

<table><tr><td>序号</td><td>命令函数</td><td>功能说明</td></tr><tr><td>1</td><td>balance</td><td>为改善特征值精度对矩阵进行的平衡处理</td></tr><tr><td>2</td><td>cdf2rdf</td><td>复对角型变为实分块对角型</td></tr><tr><td>3</td><td>cond</td><td>矩阵条件数</td></tr><tr><td>4</td><td>condeig</td><td>计算特征值、特征向量,同时给出条件数</td></tr><tr><td>5</td><td>condest</td><td>求1--范数矩阵条件数</td></tr><tr><td>6</td><td>det</td><td>行列式</td></tr><tr><td>7</td><td>diag</td><td>矩阵对角元素提取,创建对角阵</td></tr><tr><td>8</td><td>dmperm</td><td>矩阵Dulmage-Mendelsohn分解</td></tr><tr><td>9</td><td>chol</td><td>Cholesky分解</td></tr><tr><td>10</td><td>eig</td><td>求特征值和特征向量</td></tr><tr><td>11</td><td>eigs</td><td>求指定的几个特征值</td></tr><tr><td>12</td><td>expm</td><td>常用矩阵指数函数</td></tr><tr><td>13</td><td>expml</td><td>Pade法求指数函数</td></tr><tr><td>14</td><td>expm2</td><td>Taylor法求矩阵指数</td></tr><tr><td>15</td><td>eye</td><td>单位阵</td></tr><tr><td>16</td><td>fft</td><td>离散Fourier变换</td></tr><tr><td>17</td><td>fft2</td><td>二维离散Fourier变换</td></tr><tr><td>18</td><td>fftn</td><td>高维离散 Fourier变换</td></tr><tr><td>19</td><td>fliplr</td><td>矩阵的左右翻转</td></tr><tr><td>20</td><td>flipud</td><td>矩阵的上下翻转</td></tr><tr><td>21</td><td>full</td><td>把稀疏矩阵转换为非稀疏矩阵</td></tr><tr><td>22</td><td>funm</td><td>计算一般矩阵函数</td></tr><tr><td>23</td><td>gallery</td><td>特殊测试矩阵</td></tr><tr><td>24</td><td>hess</td><td>Heisenberg形式</td></tr><tr><td>25</td><td>hilb</td><td>Hilbert 矩阵</td></tr><tr><td>26</td><td>ifft</td><td>离散 Fourier 逆变换</td></tr><tr><td>27</td><td>ifft2</td><td>二维离散 Fourier 逆变换</td></tr><tr><td>28</td><td>ifftn</td><td>高维离散 Fourier 逆变换</td></tr><tr><td>29</td><td>ifourier</td><td>Fourier 逆变换</td></tr><tr><td>30</td><td>ilaplace</td><td>Laplace 逆变换</td></tr><tr><td>31</td><td>inv</td><td>求矩阵的逆</td></tr><tr><td>32</td><td>invhilb</td><td>Hilbert 矩阵的准确逆</td></tr><tr><td>33</td><td>ipermute</td><td>广义反转置</td></tr><tr><td>34</td><td>iztrans</td><td>符号计算 Z 逆变换</td></tr><tr><td>35</td><td>issparse</td><td>若是稀疏矩阵则为真</td></tr><tr><td>36</td><td>jacobian</td><td>符号计算中求 Jacobian 矩阵</td></tr><tr><td>37</td><td>jordan</td><td>符号计算中求 Jordan 标准型</td></tr><tr><td>38</td><td>kron</td><td>矩阵的 Kronecker 乘积</td></tr><tr><td>39</td><td>laplace</td><td>Laplace变换</td></tr><tr><td>40</td><td>ln</td><td>矩阵的自然对数</td></tr><tr><td>41</td><td>logm</td><td>矩阵对数</td></tr><tr><td>42</td><td>lu</td><td>LU分解(由高斯消去法得到系数矩阵)</td></tr><tr><td>43</td><td>magic</td><td>魔方阵</td></tr><tr><td>44</td><td>meshgrid</td><td>产生“格点”矩阵</td></tr><tr><td>45</td><td>min</td><td>找向量中最小元素,若是矩阵找出每一列向量的最小元素</td></tr><tr><td>46</td><td>ndgrid</td><td>产生高维格点矩阵</td></tr><tr><td>47</td><td>nnz</td><td>矩阵的非零元素总数</td></tr><tr><td>48</td><td>nonzeros</td><td>矩阵的非零元素</td></tr><tr><td>49</td><td>norm</td><td>矩阵或向量范数</td></tr><tr><td>50</td><td>normest</td><td>估计矩阵2范数</td></tr><tr><td>51</td><td>orth</td><td>正交化</td></tr><tr><td>52</td><td>pinv</td><td>伪逆</td></tr><tr><td>53</td><td>plotmatrix</td><td>矩阵的散点图</td></tr><tr><td>54</td><td>poly</td><td>矩阵的特征多项式、根集对应的多项式</td></tr><tr><td>55</td><td>polyvalm</td><td>计算矩阵多项式</td></tr><tr><td>56</td><td>qr</td><td>QR分解(正交三角矩阵分解)</td></tr><tr><td>57</td><td>qrdelete</td><td>从正交分解中消去一列</td></tr><tr><td>58</td><td>qrinsert</td><td>从正交分解中插入一列</td></tr><tr><td>59</td><td>qz</td><td>广义特征值</td></tr><tr><td>60</td><td>rank</td><td>矩阵的秩</td></tr></table>

续 表

<table><tr><td>序号</td><td>命令函数</td><td>功能说明</td></tr><tr><td>61</td><td>rcond</td><td>逆条件值估计</td></tr><tr><td>62</td><td>rot90</td><td>矩阵旋转90°</td></tr><tr><td>63</td><td>rref</td><td>简化矩阵为行阶梯形形式</td></tr><tr><td>64</td><td>rsf2csf</td><td>实数块对角阵转为复数特征值对角阵</td></tr><tr><td>65</td><td>schur</td><td>舒尔分解</td></tr><tr><td>66</td><td>size</td><td>矩阵的大小</td></tr><tr><td>67</td><td>sparse</td><td>创建稀疏矩阵</td></tr><tr><td>68</td><td>spconvert</td><td>把外部数据转换为稀疏矩阵</td></tr><tr><td>69</td><td>spdiags</td><td>稀疏对角阵</td></tr><tr><td>70</td><td>speye</td><td>稀疏单位阵</td></tr><tr><td>71</td><td>spones</td><td>用1代替非零元素</td></tr><tr><td>72</td><td>sprandsym</td><td>稀疏随机对称阵</td></tr><tr><td>73</td><td>sprandn</td><td>随机稀疏矩阵</td></tr><tr><td>74</td><td>sprank</td><td>稀疏结构的秩</td></tr><tr><td>75</td><td>sqrtm</td><td>平方根矩阵</td></tr><tr><td>76</td><td>spy</td><td>画稀疏结构图</td></tr><tr><td>77</td><td>svd</td><td>奇异值分解</td></tr><tr><td>78</td><td>trace</td><td>对角元素之和</td></tr><tr><td>79</td><td>tril</td><td>下三角阵</td></tr><tr><td>80</td><td>triu</td><td>上三角阵</td></tr><tr><td>81</td><td>ztrans</td><td>符号计算Z变换</td></tr></table>


注：对于命令的详细使用情况，可以用“help命令”得到。对于更多的其他命令，请读者自行查阅有关的参考书。


## 参考答案

## 习题一

$$
1. (1) (- 1) ^ {1 + 2} \left| \begin{array}{c c} 0 & - 1 \\ 1 & 2 \end{array} \right|, (- 1) ^ {2 + 3} \left| \begin{array}{c c} 2 & 1 \\ 1 & - 2 \end{array} \right|, (- 1) ^ {3 + 1} \left| \begin{array}{c c} 1 & 3 \\ 4 & - 1 \end{array} \right|
$$

$$
(2) (- 1) ^ {1 + 2} \left| \begin{array}{r r r} 0 & - 1 & 1 \\ 1 & 2 & 2 \\ - 2 & 2 & 1 \end{array} \right|, (- 1) ^ {2 + 3} \left| \begin{array}{r r r} 4 & - 1 & 1 \\ 1 & 4 & 2 \\ - 2 & 0 & 1 \end{array} \right|, (- 1) ^ {3 + 1} \left| \begin{array}{r r r} - 1 & 3 & 1 \\ 5 & - 1 & 1 \\ 0 & 2 & 1 \end{array} \right|
$$

2. (1) -5; (2) $3abc - a^3 - b^3 - c^3$ 

(3) $\sin \alpha \cos \beta - \sin \alpha \cos \gamma - \sin \beta \cos \alpha + \sin \beta \cos \gamma + \sin \gamma \cos \alpha - \sin \gamma \cos \beta$ 

3. (1) 0; (2) -4; (3) 12; (4) $abcd + ab + ad + cd + 1$ ; (5) 4 $abcdef$ ; (6) 25 

4. (1) $[x + (n - 1)a](x - a)^{n-1}$ ; (2) $a^{n-2}(a^2 - 1)$ ; (3) $-2(n - 2)!$ ; (4) $(-1)^{n+1}n!$ ; 

$$
(5) a _ {1} a _ {2} \dots a _ {n} \left(1 + \sum_ {i = 1} ^ {n} \frac {1}{a _ {i}}\right)
$$

$$
6. x _ {1} = - 1, x _ {2} = 1, x _ {3} = - 2, x _ {4} = 2
$$

7.2 

$$
8. (1) x _ {1} = - 2, x _ {2} = 1, x _ {3} = 0, x _ {4} = \frac {1}{2}
$$

$$
x _ {1} = \frac {1 5 0 7}{6 6 5}, x _ {2} = - \frac {2 2 9}{1 3 3}, x _ {3} = \frac {3 7}{3 5}, x _ {4} = - \frac {7 9}{1 3 3}, x _ {5} = \frac {2 1 2}{6 6 5}
$$

$$
(3) x _ {1} = 1, x _ {2} = 2, x _ {3} = 3, x _ {4} = - 1
$$

## 习题二

$$
1. (1) \left( \begin{array}{r r r} 2 & 3 & 9 \\ - 6 & 9 & 1 3 \end{array} \right)
$$

$$
\left( \begin{array}{l l} 7 & - 1 \\ 2 & 2 \end{array} \right) \tag {2}
$$

$$
2. (1) \mathbf {X} = \left( \begin{array}{c c c} 3 & 2 & 1 \\ 2 & - 1 & 9 \end{array} \right)
$$

$$
(2) \mathbf {Y} = \left( \begin{array}{c c c} 3 & 2 & 1 \\ 2 & - 1 & 9 \end{array} \right) \tag {2}
$$

$$
\mathbf {X} = \left( \begin{array}{c c c} 1 & - \frac {4}{3} & \frac {5}{3} \\ \frac {7}{3} & \frac {4}{3} & 1 \end{array} \right), \quad \mathbf {Y} = \left( \begin{array}{c c c} 0 & - \frac {4}{3} & \frac {4}{3} \\ \frac {5}{3} & \frac {5}{3} & - 2 \end{array} \right) \tag {3}
$$

3. (1) (100) 

$$
\left( \begin{array}{c c c} 3 & 2 & 1 \\ 6 & 4 & 2 \\ 9 & 6 & 3 \end{array} \right)
$$

$$
\left( \begin{array}{c c} 2 & 4 \\ 3 & 6 \\ 1 & 2 \end{array} \right), (4) \left( \begin{array}{c} 2 5 \\ 3 2 \\ 9 \end{array} \right)
$$

(5) $a_{11}x_1^2 + a_{12}x_1x_2 + a_{13}x_1x_3 + a_{21}x_2x_4 + a_{22}x_2^2 + a_{23}x_2x_3 + a_{31}x_3x_4 + a_{32}x_3x_5 + a_{33}x_3^2$ 

(6) $\left[ \begin{array}{ccc}6 & -3 & 8\\ 20 & -2 & -6 \end{array} \right]$ 

4.（1）不等于 （2）不等于 （3）不等于

5.（1）成立 （2）不成立 （3）不成立 （4）不成立 （5）不成立 （6）成立

6. $\left( \begin{array}{ccc}4 & 8 & 12\\ 3 & 15 & 13\\ 11 & 7 & -7 \end{array} \right),\left( \begin{array}{ccc}0 & -2 & 0\\ -3 & -1 & 3\\ 1 & 3 & 9 \end{array} \right)$ 

7. $(a^{2} + b^{2} + c^{2} + d^{2})^{2}$ 

8. (1) $\mathbf{A}^2 = \begin{bmatrix} 1 & 0 \\ 2\lambda & 1 \end{bmatrix}, \mathbf{A}^3 = \begin{bmatrix} 1 & 0 \\ 3\lambda & 1 \end{bmatrix}, \cdots, \mathbf{A}^k = \begin{bmatrix} 1 & 0 \\ k\lambda & 1 \end{bmatrix}$ (2) $\mathbf{A}^k = \begin{bmatrix} \lambda_1^k & & \mathbf{0} \\ & \lambda_2^k & \\ & & \ddots \\ \mathbf{0} & & \lambda_n^k \end{bmatrix}$ 

$$
\left( \begin{array}{c c c} \frac {1 3}{7} & - 2 & - \frac {1 2}{7} \\ - \frac {2}{7} & 3 & \frac {1 8}{7} \\ \frac {2}{7} & 0 & \frac {3}{7} \end{array} \right)
$$

12. $\left( \begin{array}{ccc}0 & 0 & 0\\ 0 & 0 & 0\\ 0 & 0 & 0 \end{array} \right)$ 

13. (1) 可逆, $\begin{pmatrix} -4 & 3 \\ 3 & -2 \end{pmatrix}$ 

(2) 可逆， $\begin{pmatrix}\cos\theta & \sin\theta \\-\sin\theta & \cos\theta\end{pmatrix}$ 

(3) 可逆, $\begin{pmatrix}1&0&0\\-\frac{1}{2}&\frac{1}{2}&0\\0&-\frac{1}{3}&\frac{1}{3}\end{pmatrix}$ 

(4) 可逆, $\begin{pmatrix}-2&1&0\\-\frac{13}{2}&3&-\frac{1}{2}\\-16&7&-1\end{pmatrix}$ 

(5) 可逆, $\begin{pmatrix}1 & -2 & 0 & 0 \\ -2 & 5 & 0 & 0 \\ 0 & 0 & 2 & -3 \\ 0 & 0 & -5 & 8\end{pmatrix}$ 

14. $\binom{-2}{4}$ 

(6) 可逆， $\begin{pmatrix}\frac{1}{a_{1}}&\quad&\mathbf{0}\\&\frac{1}{a_{2}}&\quad&\ddots\\&\mathbf{0}&\quad&\frac{1}{a_{n}}\end{pmatrix}$ 

15. (1) $\left[ \begin{array}{cc}9 & -20\\ -3 & 7 \end{array} \right]$ (3) $\left[ \begin{array}{ll}1 & 1\\ \frac{1}{4} & 0 \end{array} \right]$ 

16. (1) $\left\{ \begin{array}{l} x_{1} = 57 \\ x_{2} = 22 \end{array} \right.$ 

17. $\left\{ \begin{array}{l} x_{1} = \frac{1}{6} y_{1} + \frac{1}{6} y_{2} + \frac{1}{6} y_{3} \\ x_{2} = -\frac{5}{6} y_{1} + \frac{1}{6} y_{2} + \frac{7}{6} y_{3} \\ x_{3} = -\frac{1}{2} y_{1} + \frac{1}{2} y_{2} + \frac{1}{2} y_{3} \end{array} \right.$ 

18. $\left( \begin{array}{ll}2731 & 2732\\ -683 & -684 \end{array} \right)$ 

19. $|\mathbf{A}^8| = 10^{16},\mathbf{A}^4 = \begin{bmatrix} 5^4 & 0 & 0 & 0\\ 0 & 5^4 & 0 & 0\\ 0 & 0 & 2^4 & 0\\ 0 & 0 & 2^6 & 2^4 \end{bmatrix}$ 

20. (1) $\begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$ 

(3) 

$$
\left( \begin{array}{c c c c c} 1 & - 1 & 0 & 2 & 0 \\ 0 & 0 & 1 & - 2 & 0 \\ 0 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right)
$$

21.（1）秩为2，最高阶非零子式为 $\begin{vmatrix}3&1\\ 1&-1\end{vmatrix}$ 

(3) 秩为 3, 最高阶非零子式为 $\begin{vmatrix}1 & \lambda & 2 \\ 2 & -1 & 5 \\ 1 & 10 & 1\end{vmatrix}$ 

(4) 秩为 3, 最高阶非零子式为 $\begin{vmatrix}0 & 16 & 5 \\ 1 & -5 & -1 \\ -1 & -11 & -4\end{vmatrix}$ 

(2) $\left( \begin{array}{ccc} - 2 & 2 & 1\\ -\frac{8}{3} & 5 & -\frac{2}{3} \end{array} \right)$ 

(4) 

$$
\left( \begin{array}{c c c} 2 & - 1 & 0 \\ 1 & 3 & - 4 \\ 1 & 0 & - 1 \end{array} \right)
$$

$$
\left\{ \begin{array}{l} x _ {1} = - 7 \\ x _ {2} = 1 4 \\ x _ {3} = 9 \end{array} \right.
$$

(2) 

$$
\left( \begin{array}{c c c c} 0 & 1 & 0 & 5 \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0 \end{array} \right)
$$

(4) 

$$
\left( \begin{array}{c c c c c} 1 & 0 & 2 & 0 & - 2 \\ 0 & 1 & - 1 & 0 & 3 \\ 0 & 0 & 0 & 1 & 4 \\ 0 & 0 & 0 & 0 & 0 \end{array} \right)
$$

(2) 秩为 3, 最高阶非零子式为 $\begin{vmatrix} 3 & 2 & -1 \\ 2 & -1 & -3 \\ 7 & 0 & -8 \end{vmatrix}$ 

22. (1) 

$$
\left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = C _ {1} \left( \begin{array}{c} \frac {3}{2} \\ 1 \\ 0 \\ 0 \end{array} \right) + C _ {2} \left( \begin{array}{c} \frac {3}{2} \\ 0 \\ - 2 \\ 1 \end{array} \right) + \left( \begin{array}{c} \frac {1}{2} \\ 0 \\ 0 \\ 0 \end{array} \right) (C _ {1}, C _ {2}
$$

为任意常数）

(2) 

$$
\left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = C \left( \begin{array}{c} \frac {4}{3} \\ - 3 \\ \frac {4}{3} \\ 1 \end{array} \right)
$$

(C 为任意常数)

23. (1) 

$$
\left( \begin{array}{c c c} \frac {7}{6} & \frac {2}{3} & - \frac {3}{2} \\ - 1 & - 1 & 2 \\ - \frac {1}{2} & 0 & \frac {1}{2} \end{array} \right)
$$

(2) 

$$
\left( \begin{array}{c c c c} 1 & 1 & - 2 & - 4 \\ 0 & 1 & 0 & - 1 \\ - 1 & - 1 & 3 & 6 \\ 2 & 1 & - 6 & - 1 0 \end{array} \right)
$$

24. (1) $\left[ \begin{array}{rr}10 & 2\\ -15 & -3\\ 12 & 4 \end{array} \right]$ 

(2) 

$$
\left( \begin{array}{c c c} - 3 & 2 & 0 \\ - 4 & 5 & - 2 \end{array} \right)
$$

25. 

$$
\left( \begin{array}{c c c c} 1 & 0 & 0 & 0 \\ - 2 & 1 & 0 & 0 \\ 1 & - 2 & 1 & 0 \\ 0 & 1 & - 2 & 1 \end{array} \right)
$$

26. 

$$
\left( \begin{array}{c c c} 6 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 1 \end{array} \right)
$$

## 习题三

1. (1, 0, -1), (0, 1, 2) 

2. $\left(\frac{1}{2}, -3, \frac{1}{3}, -\frac{4}{3}\right)^{\mathrm{T}}$ 

3. (1) $\pmb{\beta} = 2\pmb{\alpha}_{1} + \pmb{\alpha}_{2} + \pmb{\alpha}_{3}$ (2) $\pmb{\beta} = 2\pmb{\alpha}_{1} - \pmb{\alpha}_{2} + 5\pmb{\alpha}_{3}$ 

4.（1）线性无关 （2）线性相关 （3）线性相关

6. 当 $mt \neq 1$ 时线性无关，当 $mt = 1$ 时线性相关

7. (1) 秩为 3, 最大无关组为 $(\pmb{\alpha}_{1}, \pmb{\alpha}_{2}, \pmb{\alpha}_{3})$ 

(2) 秩为 2, 最大无关组为 $(\pmb{a}_1, \pmb{a}_2)$ 或 $(\pmb{a}_2, \pmb{a}_3)$ 

(3) 秩为 4, 最大无关组为 $(\pmb{a}_1, \pmb{a}_2, \pmb{a}_3, \pmb{a}_4)$ 

8. (1) 第 1、2、3 行 (2) 第 1、2、4 行

9. (1) 

$$
\boldsymbol {\zeta} _ {1} = \left( \begin{array}{l} 0 \\ 1 \\ 1 \\ 0 \end{array} \right), \boldsymbol {\zeta} _ {2} = \left( \begin{array}{l} 1 \\ 0 \\ 2 \\ 0 \end{array} \right), \mathbf {X} = k _ {1} \boldsymbol {\zeta} _ {1} + k _ {2} \boldsymbol {\zeta} _ {2} (k _ {1}, k _ {2} \in \mathbf {R})
$$

(2) 只有零解

$$
(3) \zeta_ {1} = \left( \begin{array}{c} 0 \\ 1 \\ 0 \\ 4 \end{array} \right), \zeta_ {2} = \left( \begin{array}{c} - 4 \\ 0 \\ 1 \\ - 3 \end{array} \right), \mathbf {X} = k _ {1} \zeta_ {1} + k _ {2} \zeta_ {2}, (k _ {1}, k _ {2} \in \mathbb {R})
$$

$$
\zeta_ {1} = \left( \begin{array}{l} 1 \\ 0 \\ 0 \\ \vdots \\ 0 \\ 0 \\ - n \end{array} \right), \zeta_ {2} = \left( \begin{array}{c} 0 \\ 1 \\ 0 \\ \vdots \\ 0 \\ 0 \\ - (n - 1) \end{array} \right), \dots , \zeta_ {n - 1} = \left( \begin{array}{l} 0 \\ 0 \\ 0 \\ \vdots \\ 0 \\ 1 \\ - 2 \end{array} \right) \tag {4}
$$

$$
\mathbf {X} = k _ {1} \zeta_ {1} + k _ {2} \zeta_ {2} + \dots + k _ {n - 1} \zeta_ {n - 1} (k _ {1}, k _ {2}, \dots , k _ {n - 1} \in \mathbf {R})
$$

10. $\lambda = 1$ 或 $\mu = 0$ 

11. $\lambda = 1$ 时， $\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} = \begin{pmatrix} 1 + C_1 \\ C_1 \\ C_1 \end{pmatrix} (C_1 \in \mathbb{R})$ 

$$
\lambda = - 2 \text {时}, \left( \begin{array}{c} {{x _ {1}}} \\ {{x _ {2}}} \\ {{x _ {3}}} \end{array} \right) = \left( \begin{array}{c} {{2 + C _ {2}}} \\ {{2 + C _ {2}}} \\ {{C _ {2}}} \end{array} \right) (C _ {2} \in \mathbf {R})
$$

12. $a = 1, b = -1$ 时有解， $\begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} = C_1 \begin{bmatrix} 0 \\ 1 \\ 1 \\ 0 \end{bmatrix} + C_2 \begin{bmatrix} -4 \\ 1 \\ 0 \\ 1 \end{bmatrix} + \begin{bmatrix} 0 \\ 1 \\ 0 \\ 0 \end{bmatrix} (C_1, C_2 \in \mathbb{R})$ 

$$
\left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = C \left( \begin{array}{c} - 1 \\ 1 \\ 1 \\ 0 \end{array} \right) + \left( \begin{array}{c} 5 \\ 0 \\ - 1 3 \\ 2 \end{array} \right) (C \in \mathbf {R})\tag{2}
$$

$$
\left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = C _ {1} \left( \begin{array}{c} - 9 \\ 1 \\ 7 \\ 0 \end{array} \right) + C _ {2} \left( \begin{array}{c} - 4 \\ 0 \\ \frac {7}{2} \\ 1 \end{array} \right) + \left( \begin{array}{c} - 1 7 \\ 0 \\ 1 4 \\ 0 \end{array} \right) (C _ {1}, C _ {2} \in \mathbf {R})
$$

(3) 

$$
\left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = C \left( \begin{array}{c} 2 7 \\ 4 \\ 4 1 \\ 1 \end{array} \right) + \left( \begin{array}{c} 2 \\ - 1 \\ 3 \\ 0 \end{array} \right) (C \in \mathbf {R})
$$

$$
\left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = C _ {1} \left( \begin{array}{c} \frac {3}{2} \\ 1 \\ 0 \\ 0 \end{array} \right) + C _ {2} \left( \begin{array}{c} - \frac {1}{1 6} \\ 0 \\ - \frac {1 1}{8} \\ 1 \end{array} \right) + \left( \begin{array}{c} \frac {1}{2} \\ 0 \\ 0 \\ 0 \end{array} \right) (C _ {1}, C _ {2} \in \mathbf {R})
$$

14. 由二次曲线方程的一般式 $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$ 求得方程为 $y^2 - y = 0$ 

15. $x = C\begin{pmatrix} 3 \\ 4 \\ 5 \\ 6 \end{pmatrix} + \begin{pmatrix} 2 \\ 3 \\ 4 \\ 5 \end{pmatrix}$ ( $C \in \mathbf{R}$ ) 

## 习题四

1. (1) $\lambda_{1} = -1$ 时, 特征向量 $C_{1}\left( \begin{array}{c} -1 \\ 1 \end{array} \right)$ ( $C_{1} \neq 0$ )

$\lambda_{2} = 3$ 时，特征向量 $C_2\binom{1}{1}(C_2 \neq 0)$ 

(2) $\lambda_{1} = 0$ 时，特征向量 $C_{1}\left[ \begin{array}{c} -1\\ -1\\ 1 \end{array} \right]$ ( $C_{1} \neq 0$ )

$\lambda_{2}=-1$ 时，特征向量 $C_{2}\begin{pmatrix}-1\\1\\0\end{pmatrix}(C_{2}\neq0)$ 

$\lambda_{3}=9$ 时，特征向量 $C_{3}\begin{pmatrix}1\\1\\2\end{pmatrix}(C_{3}\neq0)$ 

(3) $\lambda_{1} = \lambda_{2} = \lambda_{3} = -1$ 时，特征向量 $C\begin{bmatrix} -1\\ -1\\ 1 \end{bmatrix}$ ( $C \neq 0$ )

(4) $\lambda_{1} = -2$ 时，特征向量 $C_{1}\left( \begin{array}{c} -4\\ 5\\ 0\\ 0 \end{array} \right)$ ( $C_{1} \neq 0$ )

$\lambda_{2} = 3$ 时，特征向量 $C_2 \begin{bmatrix} 0 \\ 0 \\ 1 \\ -1 \end{bmatrix} (C_2 \neq 0)$ $\lambda_{3} = 6$ 时，特征向量 $C_3 \begin{bmatrix} 0 \\ 0 \\ 2 \\ 1 \end{bmatrix} (C_3 \neq 0)$ $\lambda_{4} = 7$ 时，特征向量 $C_4 \begin{bmatrix} 1 \\ 1 \\ 0 \\ 0 \end{bmatrix} (C_4 \neq 0)$ (5) $\lambda_{1} = -2$ 时，特征向量 $C_1 \begin{bmatrix} -1 \\ 1 \\ 1 \end{bmatrix} (C_1 \neq 0)$ $\lambda_{2} = \lambda_{3} = 1$ 时，特征向量 $C_2 \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}, C_3 \begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix} (C_2 \neq 0, C_3 \neq 0)$ (6) $\lambda_{1} = -2$ 时，特征向量 $C_1 \begin{bmatrix} -1 \\ 1 \\ 1 \\ 1 \end{bmatrix} (C_1 \neq 0)$ $\lambda_{2} = \lambda_{3} = \lambda_{4} = 2$ 时，特征向量 $C_2 \begin{bmatrix} 1 \\ 1 \\ 0 \\ 0 \end{bmatrix}, C_3 \begin{bmatrix} 1 \\ 0 \\ 1 \\ 0 \end{bmatrix}, C_4 \begin{bmatrix} 1 \\ 0 \\ 0 \\ 1 \end{bmatrix} (C_2 \neq 0, C_3 \neq 0, C_4 \neq 0)$ 2. $n$ 重特征值 $\lambda = 0$ ，特征向量 $C \begin{bmatrix} 1 \\ 0 \\ 0 \\ \vdots \\ 0 \end{bmatrix} (C \neq 0)$ 3. $x = 4, y = 5$ 4. $\frac{1}{3} \begin{pmatrix} 2 + 5^{100} & -1 + 5^{100} \\ -2 + 2 \times 5^{100} & 1 + 2 \times 5^{100} \end{pmatrix}$ 5. $-5, 1, 1; -\frac{4}{5}, 2, 2$ 6. (1) $P = \begin{bmatrix} 1 & 1 \\ -1 & -2 \end{bmatrix}, A = \begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$ 

(2) 不相似于对角阵

$$
\boldsymbol {P} = \left( \begin{array}{c c c} 1 & 1 & 1 \\ 0 & 1 & 0 \\ 1 & 1 & - 1 \end{array} \right), \boldsymbol {\Lambda} = \left( \begin{array}{c c c} 1 & & \\ & 1 & \\ & & - 1 \end{array} \right)
$$

$$
(4) \boldsymbol {P} = \left( \begin{array}{c c c} - 2 & 1 & 1 \\ 1 & 0 & - 2 \\ 0 & 1 & 3 \end{array} \right), \boldsymbol {\Lambda} = \left( \begin{array}{c c c} 2 & & \\ & 2 & \\ & & - 4 \end{array} \right)
$$

$$
\mathbf {A} = \left( \begin{array}{c c c} - \frac {1}{3} & 0 & 2 \\ 0 & \frac {1}{3} & \frac {2}{3} \\ \frac {2}{3} & \frac {2}{3} & 0 \end{array} \right) \quad (2) \mathbf {A} = \left( \begin{array}{c c c} 4 & 1 & 1 \\ 1 & 4 & 1 \\ 1 & 1 & 4 \end{array} \right) \tag {1}
$$

8.28 

$$
9. \boldsymbol {e} _ {1} = \frac {1}{\sqrt {3}} \left( \begin{array}{l} 1 \\ 1 \\ 1 \end{array} \right), \boldsymbol {e} _ {2} = \frac {1}{\sqrt {2}} \left( \begin{array}{c} - 1 \\ 0 \\ 1 \end{array} \right), \boldsymbol {e} _ {3} = \frac {1}{\sqrt {6}} \left( \begin{array}{l} 1 \\ - 2 \\ 1 \end{array} \right)
$$

10. (1) 否 (2) 否

$$
\boldsymbol {P} = \left( \begin{array}{c c c} \frac {2}{3} & \frac {1}{3} & \frac {2}{3} \\ \frac {1}{3} & \frac {2}{3} & - \frac {2}{3} \\ - \frac {2}{3} & \frac {2}{3} & \frac {1}{3} \end{array} \right), \boldsymbol {\Lambda} = \left( \begin{array}{c c c} 1 & & \\ & - 2 & \\ & & 4 \end{array} \right)
$$

$$
\boldsymbol {P} = \left( \begin{array}{c c c} \frac {- 2}{\sqrt {5}} & \frac {2}{3 \sqrt {5}} & \frac {1}{3} \\ \frac {1}{\sqrt {5}} & \frac {4}{3 \sqrt {5}} & \frac {2}{3} \\ 0 & \frac {5}{3 \sqrt {5}} & - \frac {2}{3} \end{array} \right), \boldsymbol {\Lambda} = \left( \begin{array}{c c c} 1 & & \\ & 1 & \\ & & 1 0 \end{array} \right) \tag {2}
$$

$$
\boldsymbol {P} = \left( \begin{array}{c c c} \frac {1}{\sqrt {3}} & - \frac {1}{\sqrt {2}} & - \frac {1}{\sqrt {6}} \\ \frac {1}{\sqrt {3}} & \frac {1}{\sqrt {2}} & - \frac {1}{\sqrt {6}} \\ \frac {1}{\sqrt {3}} & 0 & \frac {2}{\sqrt {6}} \end{array} \right), \boldsymbol {\Lambda} = \left( \begin{array}{c c c} 0 & & \\ & 3 & \\ & & 3 \end{array} \right) \tag {3}
$$

(4) 

$$
\boldsymbol {P} = \left( \begin{array}{c c c c} \frac {1}{\sqrt {2}} & \frac {1}{\sqrt {6}} & - \frac {1}{\sqrt {1 2}} & - \frac {1}{2} \\ \frac {1}{\sqrt {2}} & - \frac {1}{\sqrt {6}} & \frac {1}{\sqrt {1 2}} & \frac {1}{2} \\ 0 & \frac {2}{\sqrt {6}} & \frac {1}{\sqrt {1 2}} & \frac {1}{2} \\ 0 & 0 & \frac {3}{\sqrt {1 2}} & - \frac {1}{2} \end{array} \right), \boldsymbol {\Lambda} = \left( \begin{array}{c c c c} 1 & & & \\ & 1 & & \\ & & 1 & \\ & & & - 3 \end{array} \right)\tag{14. (1}
$$

$$
f = (x _ {1}, x _ {2}, x _ {3}) \left( \begin{array}{c c c} 1 & \frac {1}{2} & \frac {1}{2} \\ \frac {1}{2} & 0 & 0 \\ \frac {1}{2} & 0 & 0 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right)\tag{2}
$$

$$
f = (x _ {1}, x _ {2}, x _ {3}, x _ {4}) \left( \begin{array}{c c c c} 0 & \frac {1}{2} & \frac {1}{2} & 0 \\ \frac {1}{2} & 0 & \frac {1}{2} & 0 \\ \frac {1}{2} & \frac {1}{2} & 0 & \frac {1}{2} \\ 0 & 0 & \frac {1}{2} & 0 \end{array} \right) \left( \begin{array}{c} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right)\tag{3}
$$

$$
f = (x, y, z) \left( \begin{array}{c c c} 1 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 1 \end{array} \right) \left( \begin{array}{c} x \\ y \\ z \end{array} \right)\tag{15. (1}
$$

$$
f = 2 y _ {1} ^ {2} + 2 y _ {2} ^ {2} - \frac {5 7}{8} y _ {3} ^ {2}, \mathbf {C} = \left( \begin{array}{c c c} 1 & 0 & - 2 \\ 0 & 1 & \frac {1}{4} \\ 0 & 0 & 1 \end{array} \right) \quad (2) f = z _ {1} ^ {2} - z _ {2} ^ {2} - z _ {3} ^ {2}, \mathbf {C} = \left( \begin{array}{c c c} 1 & 1 & - 1 \\ 1 & - 1 & - 1 \\ 0 & 0 & 1 \end{array} \right)\tag{16. (1}
$$

$$
f = y _ {1} ^ {2} + y _ {2} ^ {2} - y _ {3} ^ {2} - y _ {4} ^ {2}, \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = \left( \begin{array}{c c c c} \frac {1}{\sqrt {2}} & 0 & 0 & - \frac {1}{\sqrt {2}} \\ \frac {1}{\sqrt {2}} & 0 & 0 & \frac {1}{\sqrt {2}} \\ 0 & - \frac {1}{\sqrt {2}} & \frac {1}{\sqrt {2}} & 0 \\ 0 & \frac {1}{\sqrt {2}} & \frac {1}{\sqrt {2}} & 0 \end{array} \right) \left( \begin{array}{l} y _ {1} \\ y _ {2} \\ y _ {3} \\ y _ {4} \end{array} \right)
$$

$$
f = y _ {1} ^ {2} + y _ {2} ^ {2} - y _ {3} ^ {2} + 3 y _ {4} ^ {2}, \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \\ x _ {4} \end{array} \right) = \left( \begin{array}{c c c c} 0 & \frac {1}{\sqrt {2}} & \frac {1}{2} & - \frac {1}{2} \\ \frac {1}{\sqrt {2}} & 0 & - \frac {1}{2} & - \frac {1}{2} \\ 0 & \frac {1}{\sqrt {2}} & - \frac {1}{2} & \frac {1}{2} \\ \frac {1}{\sqrt {2}} & 0 & \frac {1}{2} & \frac {1}{2} \end{array} \right) \left( \begin{array}{l} y _ {1} \\ y _ {2} \\ y _ {3} \\ y _ {4} \end{array} \right) \tag {2}
$$

$$
(3) f = y _ {1} ^ {2} + 2 y _ {2} ^ {2} + 5 y _ {3} ^ {2}, \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c c c} 0 & 1 & 0 \\ \frac {1}{\sqrt {2}} & 0 & \frac {1}{\sqrt {2}} \\ - \frac {1}{\sqrt {2}} & 0 & \frac {1}{\sqrt {2}} \end{array} \right) \left( \begin{array}{l} y _ {1} \\ y _ {2} \\ y _ {3} \end{array} \right)
$$

$$
(4) f = y _ {1} ^ {2} + y _ {2} ^ {2} + 4 y _ {3} ^ {2}, \left( \begin{array}{l} x _ {1} \\ x _ {2} \\ x _ {3} \end{array} \right) = \left( \begin{array}{c c c} 0 & - \frac {\sqrt {2}}{\sqrt {3}} & \frac {1}{\sqrt {3}} \\ 0 & \frac {1}{\sqrt {3}} & \frac {\sqrt {2}}{\sqrt {3}} \\ 1 & 0 & 0 \end{array} \right) \left( \begin{array}{l} y _ {1} \\ y _ {2} \\ y _ {3} \end{array} \right)
$$

17.（1）正定 （2）既非正定也非负定 （3）既非正定也非负定 （4）既非正定也非负定

## 习题五

3. $a(\omega) = \frac{2\sin\omega}{\pi\omega}$ 

$$
f _ {T} (t) = \frac {A}{2} + \sum_ {m = - \infty} ^ {+ \infty} \frac {- 2 A}{\pi^ {2} (2 m + 1) ^ {2}} e ^ {j (2 m + 1) \omega t}
$$

5. 图示的表达为 $f_{T}(t) = A \left| \sin \frac{\omega}{2} t \right|$ ，且 $f_{T}(t)$ 为偶函数，其傅氏级数形式为

$$
f _ {T} (t) = - \frac {2 A}{\pi} \sum_ {n = - \infty} ^ {+ \infty} \frac {1}{4 n ^ {2} - 1} e ^ {i n \omega t}
$$

6. (1) $F(\omega) = \frac{A(1 - \mathrm{e}^{-\mathrm{j}\omega \tau})}{\mathrm{j}\omega} = \frac{2A}{\omega}\mathrm{e}^{-\mathrm{j}\omega \tau / 2}\sin (\omega \tau / 2)$ 

$$
F (\omega) = \frac {A}{T \omega^ {2}} [ (1 + \mathrm{j} \omega T) \mathrm{e} ^ {- \mathrm{j} \omega T} - 1 ] \tag {2}
$$

$$
f (t) = \frac {4}{\pi} \int_ {0} ^ {+ \infty} \frac {\sin \omega - \omega \cos \omega}{\omega^ {3}} \cos \omega t d \omega \tag {1}
$$

$$
f (t) = \frac {2}{\pi} \int_ {0} ^ {+ \infty} \frac {(5 - \omega^ {2}) \cos \omega t + 2 \omega \sin \omega t}{2 5 - 6 \omega^ {2} + \omega^ {4}} \mathrm{d} \omega \tag {2}
$$

(3) $f(t) = \frac{2}{\pi}\int_{0}^{+\infty}\frac{\sin\omega}{\omega}\cos \omega t\mathrm{d}\omega (|t|\neq 2)$ 

$$
f (t) = \frac {1}{\pi} \int_ {0} ^ {+ \infty} (\cos \omega t - \omega \sin \omega t) \mathrm{d} \omega \tag {4}
$$

8. (1) $F(\omega) = \frac{2\beta}{\beta^2 + \omega^2}$ 

(2) $F(\omega)=\frac{2\omega^{2}+4}{\omega^{1}+4}$ 

(3) $F(\omega) = \frac{-2\mathrm{j}\sin\omega\pi}{1 - \omega^2}$ 

9. (1) $F(\omega) = \frac{\pi}{2}\mathrm{j}[\delta (\omega + 2) - \delta (\omega - 2)]$ 

(2) $F(\omega) = \frac{\pi}{4}\mathrm{j}[\delta (\omega -3) - 3\delta (\omega -1) + 3\delta (\omega +1) - \delta (\omega +3)]$ 

(3) $F(\omega) = \frac{\pi}{2} \left[ (\sqrt{3} + j) \delta(\omega + 5) + (\sqrt{3} - j) \delta(\omega - 5) \right]$ 

10. $F(\omega) = \frac{2}{\mathrm{j}\omega}$ 

11. $F(\omega) = \cos \omega a + \cos \frac{\omega a}{2}$ 

12. (1) $f(t) = \begin{cases} \frac{1}{2} [u(1 + t) + u(1 - t) - 1], & |t| \neq 1 \\ \frac{1}{4}, & |t| = 1 \end{cases}$ 

(2) $f(t) = \cos \omega_0 t$ 

16. $F(\omega) = \frac{4A}{\tau\omega^2}\left(1 - \cos \frac{\omega\tau}{2}\right)$ 

17. $A_{0} = 2 \mid c_{0} \mid = h, A_{n} = 2 \mid c_{n} \mid = \frac{h}{n\pi}, \omega_{n} = n\omega = \frac{2n\pi}{T} (n = 1, 2, \dots)$ 

22. (1) $\frac{\mathrm{d}}{\mathrm{d}\omega}\left[\frac{\mathrm{j}}{2} F\left(\frac{\omega}{2}\right)\right]$ 

(2) $\mathrm{j}F(\omega) - 2F(\omega)$ 

(3) $\frac{\mathrm{d}}{\mathrm{d}\omega}\left[\frac{\mathrm{j}}{2} F\left(-\frac{\omega}{2}\right) - F\left(-\frac{\omega}{2}\right)\right]$ 

(4) $-F(\omega) - \omega F'(\omega)$ 

(5) $\mathrm{e}^{-\mathrm{i}\omega}F(-\omega)$ 

(6) $\frac{1}{2}\mathrm{e}^{-\frac{5}{2}\mathrm{i}\omega}F\left(\frac{\omega}{2}\right)$ 

23. (1) $\frac{1}{(a + \mathrm{j}\omega)^2}$ 

24. (1) $\pi$ (2) $\frac{\pi}{2}$ (3) $\frac{\pi}{2}$ (4) $\frac{\pi}{2}$ 

26. $f_{1}(t)*f_{2}(t) = \left\{ \begin{array}{ll}0, & t\leqslant 0\\ \frac{1}{2} (\sin t - \cos t + \mathrm{e}^{-t}), & 0 <   t\leqslant \frac{\pi}{2}\\ \frac{1}{2}\mathrm{e}^{-t}(1 + \mathrm{e}^{\frac{\pi}{2}}), & t > \frac{\pi}{2} \end{array} \right.$ 

28. (1) $F(\omega) = \frac{\omega_0}{\omega_0^2 - \omega^2} + \frac{\pi}{2j} [\delta (\omega - \omega_0) - \delta (\omega + \omega_n)]$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/8b759e22d1f9f8fbd615e7f5a9341786fd0f89aaf5e2e4e036f1fba990a69af0.jpg)


(2) $F(\omega)=\frac{\omega_{0}}{(\beta+\mathrm{j}\omega)^{2}+\omega_{0}^{2}}$ 

(3) $F(\omega) = \frac{\beta + \mathrm{j}\omega}{(\beta + \mathrm{j}\omega)^2 + \omega_0^2}$ 

(4) $F(\omega) = \frac{1}{\mathrm{j}(\omega - \omega_0)} + \pi \delta (\omega - \omega_0)$ 

(5) $F(\omega) = \frac{1}{\mathrm{j}(\omega - \omega_0)}\mathrm{e}^{-\mathrm{j}(\omega - \omega_0)t_0} + \pi \delta (\omega - \omega_0)$ 

(6) $F(\omega) = -\frac{1}{(\omega - \omega_0)^2} + \pi \mathrm{j}\delta'(\omega - \omega_0)$ 

29. $S(\omega) = \frac{a}{4a^2 + \omega^2}$ 

30. $S(\omega) = \frac{\pi}{2} [\delta (\omega -\omega_0) + \delta (\omega +\omega_0)]$ 

31. $R_{12}(\tau) = \left\{ \begin{array}{ll}\frac{b}{2a} (a^2 -\tau^2), - a\leqslant \tau \leqslant 0\\ \frac{b}{2a} (a - \tau)^2,0 <   \tau \leqslant a\\ 0,|\tau | > a \end{array} \right.$ 

## 习题六

1. (1) $F(s) = \frac{1}{s^2 + 4}$ 

(2) $F(s) = \frac{2}{4s^2 + 1}$ 

(3) $F(s) = \frac{2}{s^3}$ 

(4) $F(s) = \frac{1}{s + 2}$ 

(5) $F(s) = \frac{2}{s(s^2 + 4)}$ 

(6) $F(s) = \frac{s}{s^2 - k^2} (s > k)$ 

2. (1) $F(s) = \frac{1}{s} (3 - 4e^{-2s} + e^{-4s})$ 

(2) $F(s) = \frac{3}{s} (1 - e^{-\frac{\pi s}{2}}) - \frac{1}{s^2 + 1} e^{-\frac{\pi s}{2}}$ 

(3) $F(s) = \frac{1}{s + 2} + 5 = \frac{5s + 11}{s + 2}$ 

(4) $F(s) = 1 - \frac{1}{s^2 + 1} = \frac{s^2}{s^2 + 1}$ 

3. $\mathcal{L}[f(t)] = \frac{1}{(1 - e^{-m})(s^2 + 1)}$ 

4. (1) $\mathcal{S}[f(t)] = \frac{1 + bs}{s^2} - \frac{b}{s(1 - e^{-bs})}$ 

(2) $\mathcal{P}[f(t)] = \frac{1}{s(1 + e^{-\omega})}\tanh as$ 

5. (1) $F(s) = \frac{4(3 + s)}{[(s + 3)^2 + 4]^2}$ 

(2) $F(s) = \frac{2(3s^2 + 12s + 13)}{s^2[(s + 3)^2 + 4]^2}$ 

(3) $f(s) = \frac{2}{t}\sinh t$ 

(4) $F(s) = \frac{4(3 + s)}{s[(s + 3)^2 + 4]^2}$ 

6. (1) $\frac{1}{(s - 2)^2 + 1}$ (2) $\frac{1}{s + 1}$ (4) $\frac{\mathrm{e}^{-s}}{s - 1}$ (5) $\frac{2 - 4s + 4s^2}{s^3}$ 

(3) $\frac{1}{s} + \frac{1}{s - 5}$ 

(6) $\frac{1}{s}$ 

(7) $\frac{1}{s} e^{-\frac{5}{3} s}$ 

(8) $\frac{s^2 - a^2}{(s^2 + a^2)^2}$ 

(9) $\frac{\cos a - s\sin a}{s^2 + 1}$ 

(10) $\frac{s}{(s^2 + a^2)^2}$ 

(11) $\frac{n!}{(s - a)^{n+1}}$ ( $n$ 为正整数) (12) $\frac{1}{s} -\frac{1}{(s - 1)^2}$ 

7. (1) $F(s) = \operatorname{arccot} \frac{s}{k}$ 

(2) $F(s) = \operatorname{arccot}\frac{s + 3}{2}$ 

(3) $F(s) = \frac{t}{2}\sinh t$ 

(4) $F(s) = \frac{1}{s} \operatorname{arccot} \frac{s + 3}{2}$ . 

8. (1) $\ln 2$ 

(2) $\frac{1}{2} \ln \frac{m^2 + n^2}{a^2 + b^2}$ 

(3) $\frac{1}{4}$ 

(4) $\frac{12}{169}$ 

(5) 0 

(6) $\frac{1}{4}\ln 5$ 

9. (1) $\frac{1}{3}\sin 3t$ 

(2) $f(t) = \frac{1}{6} t^3\mathrm{e}^{-t}$ 

(3) $f(t) = 2\cos 3t + \sin 3t$ 

(4) $f(t) = \frac{1}{6} t^3$ 

(5) $f(t) = \mathrm{e}^{-3t}$ 

(6) $e^t\cos 2t + \frac{1}{2}e^t\sin 2t$ 

10. (1) $f(t) = Au(t) - 2Au(t - \tau) + 2Au(t - 2\tau) - \dots + (-1)^{*}2Au(t - n\tau) + \dots$ 

$$
\mathscr {L} [ f (t) ] = \frac {A}{s} \tanh \frac {\pi}{2}
$$

(2) $f(t) = 8u(t) - 2u(t - 2)$ 

$$
\mathcal {S} [ f (t) ] = \frac {2}{s} (4 - e ^ {- 2 s})
$$

11. (1) $\frac{3}{5} e^{2t} + \frac{2}{5} e^{-3t}$ 

(2) $2e^{-2t}\cos3t+\frac{1}{2}e^{-2t}\sin3t$ 

(3) $f(t) = \frac{ae^{a t} - be^{b t}}{a - b}$ 

(4) $f(t) = \sinh t - t$ 

(5) $f(t) = \delta (t) - 2\mathrm{e}^{-2t}$ 

(6) $f(t) = \frac{2(1 - \cosh t)}{t}$ 

(7) $f(t) = \frac{1}{2} t\mathrm{e}^{-2t}\sin t$ 

(8) $f(t) = \frac{1}{2} e^{-t} (\sin t - t \cos t)$ 

(9) $f(t) = \frac{1}{2} (1 + 2e^{-t} - 3e^{-2t})$ 

(10) $f(t) = \frac{1}{3}\cos t - \frac{1}{3}\cos 2t$ 

12. (1) t 

(2) $\frac{m!n!}{(m + n + 1)!} t^{m + n + 1}$ 

(3) $\frac{1}{2k}\sin kt - \frac{t}{2}\cos kt$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/37738bab7d5ea159ab01ae2d7369f51bcd0cb29951191c391006fdbc5b75dc0f.jpg)


(4) $e' - t - 1$ 

(5) $\frac{1}{2} t\sin t$ 

(6) $\left\{ \begin{array}{ll} 0, & t < a, \\  \int_{a}^{t} f(t - \tau) \mathrm{d}\tau \end{array} \right.$ 

(7) $\sinh t - t$ 

(8) $\left\{ \begin{array}{l} 0, t < a, 0 \leqslant a \leqslant t \\ f(t - a) \end{array} \right.$ 

14. (1) $y(t) = \mathrm{e}^{2t} - \mathrm{e}^t$ 

(2) $y(t) = \frac{1}{4} [(7 + 2t)]\mathrm{e}^{-t} - 3\mathrm{e}^{-3t}]$ 

(3) $y(t) = \left[\frac{1}{2} - e^{-(t-1)} + \frac{1}{2} e^{-2(t-1)}\right] u(t-1) + e^{-t} - e^{-2t}$ 

(4) $y(t) = -2\sin t - \cos t$ 

(5) $y(t) = te' \sin t$ 

(6) $y(t) = -\frac{1}{2} + \frac{1}{10} e^{2t} + \frac{2}{5} \cos t - \frac{1}{5} \sin t$ 

(7) $\left\{ \begin{array}{l} x(t) = a + \frac{1}{2} t + \frac{1}{4} t^2 \\ y(t) = b + \frac{1}{2} t - \frac{1}{4} t^2 \end{array} \right.$ 

(8) $\left\{ \begin{array}{l} x(t) = \mathrm{e}^t \\ y(t) = \mathrm{e}^t \end{array} \right.$ 

$$
x (t) = \frac {2}{3} \cos 2 t + \frac {1}{3} \sin 2 t + \frac {1}{3} e ^ {t}
$$

(10) $\left\{ \begin{array}{l} x(t) = \frac{2}{3} \cosh (\sqrt{2} t) + \frac{1}{3} \cos t \\ y(t) = z(t) = -\frac{1}{3} \cosh (\sqrt{2} t) + \frac{1}{3} \cos t \end{array} \right.$ 

15. $f(t) = a\left(t + \frac{t^3}{6}\right)$ 

16. $i(t) = \frac{E}{R} [1 - \mathrm{e}^{-\frac{R}{L}(t - t_0)}]$ 

## 习题七

1. (1) $F(z) = \frac{4z - 1}{2z - 1}$ 

(2) $F(z) = \frac{z}{z - 3}$ 

(3) $F(z) = 1$ 

(4) $F(z) = \frac{z}{(z - 1)^2}$ 

(5) $F(z) = \frac{e^a z}{(e^a z - 1)^2}$ 

2. (1) $f(n) = a^n \cdot u(n)$ 

(2) $f(n) = -\delta (n) + 2\left(-\frac{1}{2}\right)^{n - 1}u(n)$ 

(3) $f(n) = 4 \cdot \left(-\frac{1}{2}\right)^n u(n) - 3 \cdot \left(-\frac{1}{4}\right)^n u(n)$ 

(4) $f(n) = -a\delta (n) + \left(\frac{1}{a}\right)^n\cdot \frac{(a^2 - 1)}{a}$ 

(5) $f(n) = [20 \cdot (2)^{-n} - 10 \cdot (4)^{-n}] u(n)$ 

(6) $f(n) = n \cdot 6^{n-1} \cdot u(n)$ 

(7) $f(n) = (2^{-n} - 2^n)u(n)$ 

(8) $f(n) = (2^{n} - n - 1)u(n)$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/77cd5876-e971-44ce-a7dc-59b6213e8dcb/4d92c033a02a341c7186326c499e29db62907e709fdc1c2e50c84b465948bb4b.jpg)


(9) $f(n) = \frac{n(n + 1)}{2\mathrm{e}^2}\mathrm{e}^{-n}u(n)$ 

(10) $f(n) = 5 \cdot (3^n - 1)u(n)$ 

4. (1) $F(z) = \frac{6z^2 - 10z}{(z - 3)(3z - 1)}$ 

(2) $F(z) = \frac{z(z + 1)}{(z - 1)^3} - \frac{4z}{(z - 1)^2} + \frac{4z}{z - 1}$ 

(3) $F(z) = \frac{z^2}{(z + 1)^2}$ 

(4) $F(z) = \frac{z(z + 1)}{(z - 1)^3} - \frac{z}{z - 1}$ 

5. (1) $y(n) = \frac{1}{a - b} (a^{n + 1} - b^{n + 1})u(n)$ 

(2) $y(n) = a^{n-2}u(n) - a^{-2}\delta(n) - a^{-1}\delta(n - 1)$ 

(3) $y(n) = \frac{1 - a^n}{1 - a} u(n)$ 

6. (1) $y(n) = 3 \cdot (0.5)^n u(n)$ 

(2) $y(n) = [(0,4)^{n+1} - (-0.6)^{n+1}]u(n)$ 

(3) $\left[\frac{25}{27} + \frac{1}{9} \cdot \left(-\frac{1}{5}\right)^n - \frac{1}{27} \cdot \left(\frac{1}{10}\right)^n\right] u(n)$ 

(4) $\left[\frac{5}{6} n + \frac{5}{36} - \frac{5}{36} \cdot \left(-\frac{1}{5}\right)^n\right] u(n)$ 

## 参考文献



1. 同济大学数学教研室. 工程数学: 线性代数(第3版). 北京: 高等教育出版社, 1999





2. 张令松. 工程数学(第 2 版). 北京: 机械工业出版社, 1999





3. 南京工学院数学教研组. 积分变换(第3版). 北京: 高等教育出版社, 1989





4. 姜建国. 信号与系统分析基础. 北京: 清华大学出版社, 1994





5. 郑君里. 信号与系统(第2版). 北京: 高等教育出版社, 2000





6. 金忆丹. 复变函数与拉普拉斯变换(第2版). 杭州: 浙江大学出版社, 1994





7. 李红, 谢松法. 复变函数与积分变换. 北京: 高等教育出版社, 1999





8. 刘学生. 线性代数全程学习指导与解题能力训练. 大连: 大连理工大学出版社, 2002





9. 四川工业学院数学教研室. 工程数学常见题型分析. 西安: 电子科技大学出版社, 1996





10. 谢延波, 王爱茹, 杨中兵. 线性代数同步测试. 沈阳: 东北大学出版社, 2002





11. 李建林. 复变函数与积分变换典型题分析解集(第2版). 西安: 西北工业大学出版社, 2001





12. 张爱和, 高尚华. 积分变换解题指南. 北京: 高等教育出版社, 1986





13. 贺才兴. 工程数学题典(二). 上海: 上海交通大学出版社, 2002





14. 陈生潭. 信号与系统(第2版). 西安: 电子科技大学出版社, 2001





15. 尹泽明, 丁春利. 精通 MATLAB 6. 北京: 清华大学出版社, 2002





16. 刘宏友, 彭锋. MATLAB 6. x 符号运算及其应用. 北京: 机械工业出版社, 2003



```ini
[General Information]
书名=线性代数与积分变换-陈文鑫
作者=
页数=297
SS号=11293573
DX号=
出版日期=
出版社=
```

书名
前言
目录
第一章 行列式
§ 1.1 二阶与三阶行列式
§ 1.2 n阶行列式
§ 1.3 行列式的性质
§ 1.4*行列式的计算
§ 1.5 克莱姆（Cramer）法则
小结
习题一
第二章 矩阵及其运算
§ 2.1 矩阵
§ 2.2 矩阵的运算
§ 2.3 逆矩阵
§ 2.4*矩阵分块法
§ 2.5 矩阵的初等变换
小结
习题二
第三章 向量组的线性相关性与线性方程组
§ 3.1 n维向量及其线性运算
§ 3.2 向量的线性相关性
§ 3.3 向量组的秩
§ 3.4 线性方程组
小结
习题三
第四章 方阵的特征值及二次型
§ 4.1 方阵的特征值和特征向量
§ 4.2 相似矩阵
§ 4.3 实对称矩阵的相似矩阵
§ 4.4*二次型及其标准型
小结
习题四
第五章 傅里叶变换
§ 5.1*傅氏积分
§ 5.2傅氏变换

§ 5.3单位脉冲函数及其傅氏变换
§ 5.4傅氏变换的性质
§ 5.5卷积定理与相关函数
小结
习题五

第六章 拉普拉斯变换
§ 6.1拉普拉斯变换的概念
§ 6.2拉氏变换的性质
§ 6.3拉氏逆变换
§ 6.4卷积
§ 6.5常微分方程的拉氏变换求解法
小结
习题六

第七章 Z变换
§ 7.1离散函数
§ 7.2 Z变换
§ 7.3 Z变换的性质
§ 7.4 Z逆变换
§ 7.5 Z变换在离散系统中的应用
小结
习题七

第八章*线性代数与积分变换的MATLAB实现
§ 8.1MATLAB的基础知识
§ 8.2 MATLAB的矩阵运算
§ 8.3符号矩阵
§ 8.4高级符号运算功能的实现——积分变换

附录Ⅰ傅氏变换简表

附录Ⅱ拉氏变换简表

附录ⅢZ变换简表

附录Ⅳ线性代数与积分变换中使用的MATLAB命令函数

参考答案

参考文献
