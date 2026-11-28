## 第1章 复数与复变函数

# 本章知识结构及内容小结

【本章知识结构】

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/effa4f7840db40530ec750df7705742d7afce68150d3a05c8548a95f6f6ffaf7.jpg)


## 第1章 复数与复变函数

## 【本章内容小结】

## 1. 复数概述

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复数定义(代数形式)</td><td>形如<eq>z = x + iy</eq>或<eq>z = x + yi</eq>的数,称为复数,其中<eq>x,y</eq>为任意实数,<eq>i</eq>满足<eq>i^{2} = -1</eq>,称为虚数单位.实数<eq>x,y</eq>分别称为复数<eq>z</eq>的实部和虚部,记为<eq>x = Re z, y = Im z</eq>.</td><td></td></tr><tr><td>复数相等(代数形式)</td><td>复数<eq>z_{1} = x_{1} + iy_{1}</eq>及<eq>z_{2} = x_{2} + iy_{2}</eq>相等,是指它们的实部与实部相等,虚部与虚部相等,即<eq>x_{1} + iy_{1} = x_{2} + iy_{2} \Leftrightarrow x_{1} = x_{2}, y_{1} = y_{2}</eq></td><td></td></tr><tr><td>共轭复数</td><td>复数<eq>z = x + iy</eq>的共轭复数记为<eq>\overline{z} = \overline{x + iy} = x - iy</eq></td><td></td></tr><tr><td>复数的运算法则</td><td>对于复数<eq>z_{1} = x_{1} + iy_{1}, z_{2} = x_{2} + iy_{2}</eq>,规定:(1)<eq>z_{1} \pm z_{2} \xlongequal{\Delta} (x_{1} \pm x_{2}) + i(y_{1} \pm y_{2})</eq>(2)<eq>z_{1}z_{2} \xlongequal{\Delta} (x_{1}x_{2} - y_{1}y_{2}) + i(x_{1}y_{2} + x_{2}y_{1})</eq>(3)<eq>\frac{z_{1}}{z_{2}} \xlongequal{\Delta} \frac{z_{1}\overline{z}_{2}}{z_{2}\overline{z}_{2}} = \frac{x_{1}x_{2} + y_{1}y_{2}}{x_{2}^{2} + y_{2}^{2}} + i\frac{y_{1}x_{2} - x_{1}y_{2}}{x_{2}^{2} + y_{2}^{2}} (z_{2} \neq 0)</eq>(4)全体复数按上述运算后构成复数域,常用C表示.(5)在复数域中一般不能比较大小</td><td></td></tr><tr><td>复平面</td><td>1. 复数<eq>z = x + iy</eq>本质上由一对有序实数<eq>(x,y)</eq>唯一确定,<eq>(x,y)</eq>称为复数<eq>z</eq>的实数对形式,可以借助于横坐标为<eq>x</eq>,纵坐标为<eq>y</eq>的点来表示复数<eq>z = x + iy</eq>(图1-1),这样表示复数<eq>z</eq>的平面称为复平面或<eq>z</eq>平面,复平面也常用C表示.2. 在复平面上,从原点到点<eq>z = x + iy</eq>所引的向量与这个复数<eq>z</eq>构成一一对应关系,这种对应关系使复数的加(减)法与向量的加(减)法之间保持一致.</td><td><img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/e83c812a0d8657f021eeb34141d64accf9924f90253388ad317876a125d5e7f2.jpg"/>图1-1</td></tr></table>

## 第1章 复数与复变函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复数的模</td><td>1.用向量<eq>\overrightarrow{Oz}</eq>来表示复数<eq>z=x+iy</eq>,向量<eq>\overrightarrow{Oz}</eq>的长度称为复数z的模或绝对值,以符号|z|或r表示,因而有<eq>r=|z|=\sqrt{x^{2}+y^{2}}\geqslant0</eq>且<eq>|z|=0\Leftrightarrow z=0</eq>2.有关模的几个不等式(或结论)(1)<eq>|x|\leqslant|z|,|y|\leqslant|z|,|z|\leqslant|x|+|y|</eq>(2)<eq>|z_{1}+z_{2}|\leqslant|z_{1}|+|z_{2}|</eq>(三角不等式)<eq>||z_{1}|-|z_{2}||\leqslant|z_{1}-z_{2}|</eq>(3)<eq>|z_{1}-z_{2}|</eq>表示点<eq>z_{1}</eq>与点<eq>z_{2}</eq>的距离,记为<eq>d(z_{1},z_{2})=|z_{1}-z_{2}|</eq></td><td></td></tr><tr><td>复数的辐角</td><td>1.实轴正向到非零复数<eq>z=x+iy</eq>所对应的向量<eq>\overrightarrow{Oz}</eq>间的夹角<eq>\theta</eq>合于<eq>\tan\theta=\frac{y}{x}</eq>称为复数z的辐角,记为<eq>\theta=Arg z</eq>2.任一非零复数z有无穷多个辐角,现以<eq>\arg z</eq>表示其中的一个特定值并称合条件<eq>-\pi&lt;\arg z\leqslant\pi</eq>的一个为<eq>\operatorname{Arg}z</eq>的主值,或称之为z的主辐角,于是<eq>\theta=\operatorname{Arg}z=\arg z+2k\pi(k=0,\pm1,\cdots)</eq>3.复数z常用三种形式<eq>z=x+iy</eq>(代数形式)<eq>=r(\cos\theta+i\sin\theta)</eq>(三角形式)<eq>=re^{\mathrm{i}\theta}</eq>(指数形式)</td><td>利用指数形式,得到两个复数<eq>z_{1}=r_{1}e^{\mathrm{i}\theta_{1}},z_{2}=r_{2}e^{\mathrm{i}\theta_{2}}</eq>相等的等价刻画:<eq>z_{1}=z_{2}\Leftrightarrow r_{1}=r_{2}</eq>,<eq>\theta_{1}=\theta_{2}</eq>(或<eq>\theta_{1}=\theta_{2}+2k\pi,k\in\mathbf{Z}</eq>)</td></tr><tr><td>复数的乘幂与方根</td><td>1.作为乘积的特例,考虑非零复数z的正整数次幂<eq>z^{n}</eq>,设<eq>z=re^{\mathrm{i}\theta}</eq>,则<eq>z^{n}=r^{n}e^{\mathrm{i}n\theta}=r^{n}(\cos n\theta+i\sin n\theta)</eq>从而有<eq>|z^{n}|=|z|^{n}</eq>,<eq>\operatorname{Arg}(z^{n})=n\operatorname{Arg}z</eq>当r=1时,则得棣莫弗公式<eq>(\cos\theta+i\sin\theta)^{n}=\cos n\theta+i\sin n\theta</eq>2.非零复数<eq>z=re^{\mathrm{i}\theta}</eq>的一切n次方根(即二项方程<eq>w^{n}=z</eq>的一切根)总体记为<eq>\sqrt[n]{z}</eq>,则<eq>w_{k}=(\sqrt[n]{z})_{k}=\sqrt[n]{r}e^{\mathrm{i}\frac{\theta+2k\pi}{n}}</eq><eq>k=0,1,2,\cdots,n-1</eq></td><td>n次方根几何意义:均匀分布在中心在原点,半径为<eq>\sqrt[n]{r}</eq>的圆周上,即它们是内接于该圆周的正n边形的n个顶点.</td></tr></table>

## 第1章 复数与复变函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>共轭复数的性质</td><td>1. <eq>\overline{(\bar{z})} = z, \overline{z_1 \pm z_2} = \bar{z}_1 \pm \bar{z}_2</eq>2. <eq>\overline{z_1 z_2} = \bar{z}_1 \bar{z}_2, (\frac{\overline{z_1}}{z_2}) = \frac{\bar{z}_1}{\bar{z}_2} (z_2 \ne 0)</eq>3. <eq>|z|^2 = \bar{z}\bar{z}, \text{Re } z = \frac{z + \bar{z}}{2}, \text{Im } z = \frac{z - \bar{z}}{2i}</eq>4. 设<eq>R(a,b,c)</eq>表示对于复数<eq>a,b,c,\cdots</eq>的任一有理运算,则<eq>\overline{R(a,b,c,\cdots)} = R(\bar{a},\bar{b},\bar{c},\cdots)</eq></td><td>性质3在复数运算、化简中经常用到.</td></tr><tr><td>复数在几何上的应用</td><td>1. 用复数刻画常用的平面曲线(1)过两点<eq>z_1</eq>、<eq>z_2</eq>的直线段:<eq>z = z_1 + t(z_2 - z_1), t \in [0,1]</eq>;(2)以点<eq>z_0</eq>为心,<eq>R</eq>为半径的圆周:<eq>|z - z_0| = R</eq>;(3)从<eq>z_0</eq>出发与正实轴夹角为<eq>\theta_0</eq>的一条射线:<eq>\arg(z - z_0) = \theta_0</eq>2. 应用复数证明几何问题</td><td>侧重于写出常用曲线的复方程</td></tr></table>

## 2. 复平面上的点集

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复平面点集若干概念</td><td>1.由不等式<eq>|z-z_0|&lt;\rho</eq>所确定的平面点集,称为点<eq>z_0</eq>的<eq>\rho</eq>-邻域,记为<eq>N_\rho(z_0)</eq>;并称<eq>0&lt;|z-z_0|&lt;\rho</eq>为点<eq>z_0</eq>的去心<eq>\rho</eq>-邻域,记为<eq>N_\rho(z_0)\backslash\{z_0\}</eq>2.考虑点集E,若平面上一点<eq>z_0</eq>(不必属于E)的任意邻域内都有E的无穷多个点,则称<eq>z_0</eq>为E的聚点或极限点;若<eq>z_0</eq>属于E,但非E的聚点,则称<eq>z_0</eq>为E的孤立点;若<eq>z_0</eq>不属于E,又非E的聚点,则称<eq>z_0</eq>为E的外点.3.若点集E的每个聚点都属于E,则称E为闭集;若点集E的点<eq>z_0</eq>有一邻域全含于E内,则称<eq>z_0</eq>为E的内点;若点集E的点皆为内点,则称E为开集;若在<eq>z_0</eq>的任意邻域内,同时有属于点集E和不属于E的点,则称<eq>z_0</eq>为E的边界点,点集E的全部边界点所组成的点集称为E的边界.</td><td>I.点的分类要指明相对于哪个点集.II.以下五种说法等价:(1)<eq>z_0</eq>为E的聚点;(2)<eq>z_0</eq>的任一邻域含有异于<eq>z_0</eq>而不属于E的一点;(3)<eq>z_0</eq>的任一邻域含有E的无穷多个点;(4)<eq>z_0</eq>的任一邻域含有E的两个点;(5)可从E取出点列<eq>\{z_n\}</eq>,使得<eq>z_n \to z_0</eq>,<eq>n \to \infty</eq>.</td></tr></table>

## 第1章 复数与复变函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>区域与若尔当曲线</td><td>1.具备下列性质的非空点集D称为区域:(1)D为开集(2)D中任意两点可用全在D中的折线连接2.区域D加上它的边界C称为闭域,记为<eq>\overline{D} = D + C</eq>.3.设x(t),y(t)是实变数t的两个实函数,在区间[α,β]上连续,则由方程组<eq>\begin{cases} x = x(t) \\ y = y(t) \end{cases}, (\alpha \leqslant t \leqslant \beta)</eq>或由复数方程z=x(t)+iy(t)(α≤t≤β)(简记为z=z(t))所确定的点集C,称为z平面上的一条连续曲线,z=x(t)+iy(t)称为C的参数方程,z(α),z(β)分别称为C的起点和终点.4.无重点的连续曲线,称为简单曲线或若尔当(Jordan)曲线;z(α)=z(β)的简单曲线称为简单闭曲线.5.D为复平面上的区域,若在D内无论怎样画简单闭曲线,其内部仍含于D,则称D为单连通区域;非单连通的区域称为多连通区域.6.(若尔当定理)任一简单闭曲线C将z平面唯一地分成C,I(C),E(C)三个点集(如图1-2所示),它们具有如下性质:(1)彼此不交;(2)I(C)是一个有界区域(称为C的内部)(3)E(C)是一个无界区域(称为C的外部)(4)若简单折线P的一个端点属于I(C),另一个端点属于E(C),则P必与C有交点.<img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/3a5138a3ca2a6fde69371004129b2cfa81430b42d8e7b14e8f7286530a090032.jpg"/>图1-2</td><td>I.区域是开的,不包含它的边界点.II.简单闭曲线C有两个相反方向,一般取“逆时针”方向为正方向;“顺时针”方向为负方向.在复变函数中所提曲线都是有方向的,一般用C表示取简单闭曲线正向;C-表示取负向.III.判断单连通还是多连通区域,直观上就是看是否有“洞”.无“洞”的称为单连通区域;有“洞”的称为多连通区域.IV.常见区域:(1)<img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/a3e7f9c3bf1f3f45611b1df3b0309d47bb48a443089b7f7c518482c068b1f553.jpg"/>圆域(2)<img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/0464e6be6df4b81c0f501f89a2951de12dac0daa15103fd92e90a222cd4045db.jpg"/>带形区域:y1&lt;Im z&lt;y2(3)<img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/0b004d0ec3bb1000bc7df5ff591054a1d2ba534e22e5cbdcaffc1a6189ca504c.jpg"/>环域:r&lt;|z|</td></tr></table>

## 第1章 复数与复变函数

## 3. 复变函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复变函数的概念</td><td>1. 设<eq>E</eq>为一复数集,若对<eq>E</eq>内每一复数<eq>z</eq>,有唯一确定的复数<eq>w</eq>与之对应,则称在<eq>E</eq>上确定了一个单值函数<eq>w = f(z), z \in E</eq>.若对<eq>E</eq>内每一复数<eq>z</eq>,有几个或无穷多个<eq>w</eq>与之对应,则称在<eq>E</eq>上确定了一个多值函数<eq>w = f(z), z \in E</eq>.2. 若对<eq>z</eq>平面上的点集<eq>E</eq>的任一点<eq>z</eq>,有<eq>w</eq>平面上点集<eq>F</eq>的点<eq>w</eq>,使<eq>w = f(z)</eq>,则称<eq>w = f(z)</eq>把<eq>E</eq>变(映)入<eq>F</eq>,或称<eq>w = f(z)</eq>是<eq>E</eq>到<eq>F</eq>的入变换.3. 如果<eq>f(E) \subseteq F</eq>,且对<eq>F</eq>中任一点<eq>w</eq>,有<eq>E</eq>的点<eq>z</eq>,使得<eq>w = f(z)</eq>,则称<eq>w = f(z)</eq>把<eq>E</eq>变(映)成<eq>F</eq>,或称<eq>w = f(z)</eq>是<eq>E</eq>到<eq>F</eq>的满变换.4. 若<eq>w = f(z)</eq>是点集<eq>E</eq>到<eq>F</eq>的满变换,且对<eq>F</eq>中每一点<eq>w</eq>,在<eq>E</eq>中有一个(或至少有两个)点与之相对应,则在<eq>F</eq>上确定了一个单值(或多值)函数,记为<eq>z = f^{-1}(w)</eq>,它就称为函数<eq>w = f(z)</eq>的反函数或称为变换<eq>w = f(z)</eq>的逆变换;若<eq>z = f^{-1}(w)</eq>也是<eq>F</eq>到<eq>E</eq>的单值变换,则称<eq>w = f(z)</eq>是<eq>E</eq>到<eq>F</eq>的双方单值变换或一一变换.</td><td>I.主要考虑单值函数单复变的复函数<eq>w = f(z)(z = x + iy)</eq>等价于两个二元实函数<eq>u = u(x,y), v = v(x,y)</eq>.II.熟悉从变换角度理解复变函数,把它看作是两张复平面上两个点集之间的对应,如图1-3所示.<img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/313db6ac74df1843bab4432e3a5ef4672784ff817e38726651c9e0e808824aba.jpg"/>图1-3</td></tr><tr><td>复变函数的极限与连续(I)</td><td>1. 设<eq>w = f(z)</eq>于点集<eq>E</eq>上有定义,<eq>z_0</eq>为<eq>E</eq>的聚点,若存在一复数<eq>w_0</eq>,使对<eq>\forall \varepsilon &gt; 0</eq>,<eq>\exists \delta &gt; 0</eq>,只要<eq>0 &lt; |z - z_0| &lt; \delta, z \in E</eq>,就有<eq>|f(z) - w_0| &lt; \varepsilon</eq>,则称函数<eq>w = f(z)</eq>沿<eq>E</eq>于<eq>z_0</eq>有极限<eq>w_0</eq>,并记为<eq>\lim_{\substack{z \to z_0 \\ z \in E}} f(z) = w_0</eq>2. 设函数<eq>f(z) = u(x,y) + iv(x,y)</eq>在点集<eq>E</eq>上有定义,<eq>z_0 = x_0 + iy_0</eq>为<eq>E</eq>的聚点,则<eq>\lim_{\substack{z \to z_0 \\ z \in E}} f(z) = \eta = a + ib</eq><eq>\Leftrightarrow \lim_{(x,y) \to (x_0, y_0)} u(x,y) = a</eq><eq>\lim_{(x,y) \to (x_0, y_0)} v(x,y) = b</eq></td><td></td></tr></table>

## 第1章 复数与复变函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复变函数的极限与连续(II)</td><td>3.设<eq>w=f(z)</eq>在点集<eq>E</eq>上有定义,<eq>z_0</eq>为<eq>E</eq>的聚点,且<eq>z_0\in E</eq>,若<eq>\lim_{\substack{z\to z_0 \\ z\in E}}f(z)=f(z_0)</eq>,即对<eq>\forall\varepsilon&gt;0,\exists\delta&gt;0</eq>,当<eq>|z-z_0|&lt;\delta,z\in E</eq>时,有<eq>|f(z)-f(z_0)|&lt;\varepsilon</eq>,则称<eq>f(z)</eq>沿<eq>E</eq>于<eq>z_0</eq>连续.4.设函数<eq>f(z)=u(x,y)+\mathrm{i}v(x,y)</eq>在点集<eq>E</eq>上有定义,<eq>z_0\in E</eq>,则<eq>f(z)</eq>沿<eq>E</eq>在点<eq>z_0=x_0+\mathrm{i}y_0</eq>连续<eq>\Leftrightarrow u(x,y),v(x,y)</eq>沿<eq>E</eq>于点<eq>(x_0,y_0)</eq>连续.5.设函数<eq>f(z)</eq>在有界闭集<eq>E</eq>上连续,则(1)<eq>f(z)</eq>在<eq>E</eq>上有界,即<eq>\exists M&gt;0</eq>,使得对<eq>\forall z\in E</eq>有<eq>|f(z)|\leqslant M</eq>;(2)<eq>|f(z)|</eq>在<eq>E</eq>上有最大值与最小值,即在<eq>E</eq>上有两点<eq>z_1,z_2</eq>,使得<eq>|f(z)|\leqslant |f(z_1)|</eq>,<eq>|f(z)|\geqslant |f(z_2)|</eq>(<eq>z\in E</eq>),(3)<eq>f(z)</eq>在<eq>E</eq>上一致连续,即对<eq>\forall\varepsilon&gt;0</eq>,<eq>\exists\delta&gt;0</eq>,使得当<eq>|z_1-z_2|&lt;\delta</eq>时,有<eq>|f(z_1)-f(z_2)|&lt;\varepsilon</eq>.</td><td>I.极限<eq>\lim_{\substack{z\to z_0 \\ z\in E}}f(z)</eq>中变量<eq>z\to z_0</eq>,方式是任意的,可以沿着从四面八方通向<eq>z_0</eq>的任何路径趋向于<eq>z_0</eq>.II.<eq>w=f(z)</eq>在<eq>z_0</eq>点连续<eq>\Leftrightarrow</eq><eq>\begin{cases}(1)f(z) \text{在 } z_0 \text{ 有定义}\\(2)\lim_{z\to z_0}f(z) \text{ 存在}\\(3)\lim_{z\to z_0}f(z)=f(z_0)\end{cases}</eq></td></tr></table>

## 1. 复球面与无穷远点

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复球面与无穷远点</td><td>1. <eq>z</eq> 平面上一个以原点为中心的圆周 <eq>C</eq>,在球面上对应的也是一个圆周 <eq>\Gamma</eq>.当圆周 <eq>C</eq> 的半径越大时,圆周 <eq>\Gamma</eq> 就趋向于北极 <eq>N</eq>,因此,北极 <eq>N</eq> 可以看成是与 <eq>z</eq> 平面上的一个模为无穷大的假想点相对应,这个假想点称为无穷远点,并记为 <eq>\infty</eq>.复平面加上点 <eq>\infty</eq> 后被称为扩充复平面,常记作 <eq>C_{\infty}</eq>.与它对应的整个球面,称为复球面.2. 在扩充复球面上,无穷远点的邻域为以原点为心的某圆周的外部,即 <eq>\infty</eq> 的 <eq>\varepsilon</eq>-邻域 <eq>N_{\varepsilon}(\infty)</eq> 是指合于条件 <eq>|z| &gt; 1/\varepsilon</eq> 的点集,它正好对应着复球面上以北极点 <eq>N</eq> 为心的一个球盖.</td><td>扩充复平面 <eq>C_{\infty}</eq> 的几何模型就是复球面,比较直观,且把无穷远点表示出来(如图 1-4 所示)<img src="https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/aa3de9b709c6883bd4228967789311dd7eaec3802859b3fd325abc34ec188889.jpg"/>图 1-4</td></tr></table>

## 第1章 复数与复变函数

## 5. 重点、难点与考点

<table><tr><td>重点</td><td>复数的性质、运算,复变函数的概念.</td></tr><tr><td>难点</td><td>复变函数的概念、性质.</td></tr><tr><td>考点</td><td>复数的运算.</td></tr></table>

## 经典例题解析

基本题型 1: 复数的相关运算

例1 求下列复数的运算.

(1) 把复数 $z = -1 + 3i$ 表示成指数形式；

(2) 计算复数 $\left(\frac{1-\sqrt{3}i}{2}\right)^{3}$ ;

(3) 解方程 $z^{3} + 1 = 0$ .

【思路探索】此类型题目要求熟记各种公式,并能灵活运用.

解：(1) 由于 $z = -1 + 3\mathrm{i}$ 在第二象限，所以

$$
\arg (- 1 + 3 \mathrm{i}) = \arctan \left(\frac {3}{- 1}\right) + \pi = \arctan (- 3) + \pi ,
$$

$$
\vert - 1 + 3 \mathrm{i} \vert = \sqrt {1 0},
$$

∴z=-1+3i的指数形式为 $\sqrt{10}e^{i[\arctan(-3)+\pi]}$ .

(2) 先将复数转化为指数形式, 再利用幂的运算进行计算, 从而

$$
\left(\frac {1 - \sqrt {3} \mathrm{i}}{2}\right) ^ {3} = (\mathrm{e} ^ {\mathrm{i} \frac {\pi}{3}}) ^ {3} = \mathrm{e} ^ {\mathrm{i} - \pi} = - 1.
$$

(3) 由方程 $z^3 + 1 = 0$ ，得 $z^3 = -1 = \mathrm{e}^{\mathrm{i}\pi}$ ，

由方根公式, 得

$$
z = \sqrt [ 3 ]{1} \mathrm{e} ^ {\mathrm{i} \frac {\pi + 2 k \pi}{3}}, (k = 0, 1, 2),
$$

即 $z_0 = \mathrm{e}^{\mathrm{i}\frac{\pi}{3}} = \frac{1}{2} +\frac{\sqrt{3}}{2}\mathrm{i},$ 

$$
z _ {1} = \mathrm{e} ^ {\mathrm{i} \frac {\pi + 2 \pi}{3}} = \mathrm{e} ^ {\mathrm{i} \pi} = - 1,
$$

$$
z _ {2} = \mathrm{e} ^ {\mathrm{i} \frac {\pi + 4 \pi}{3}} = \mathrm{e} ^ {\mathrm{i} \frac {5 \pi}{3}} = \frac {1}{2} - \frac {\sqrt {3}}{2} \mathrm{i}.
$$

基本题型Ⅱ：有关模的不等式及共轭复数性质

例2 设 $|z_k| = 1 (k = 1, 2, \dots, n)$ .

试证： $\left|\sum_{k = 1}^{n}\frac{1}{z_k}\right| = \left|\sum_{k = 1}^{n}z_k\right|$ 

## 第1章 复数与复变函数

【思路探索】借助于 $|z|^2 = z \cdot \bar{z} = |\bar{z}|^2$ ，将左端化简即证.

证明: 因为 $\left|\sum_{k=1}^{n}\frac{1}{z_{k}}\right|=\left|\sum_{k=1}^{n}\frac{z_{k}\overline{z}_{k}}{z_{k}}\right|=\left|\sum_{k=1}^{n}\overline{z}_{k}\right|=\left|\left(\sum_{k=1}^{n}z_{k}\right)\right|=\left|\sum_{k=1}^{n}z_{k}\right|$ 从而得证.

例3 试证：(1) $\frac{z_1}{z_2} \geqslant 0 (z_2 \neq 0) \Leftrightarrow |z_1 + z_2| = |z_1| + |z_2|$ ;

(2) $\frac{z_{k}}{z_{j}}\geqslant0(z_{j}\neq0,k\neq j,k,j=1,2,\cdots,n)$ 

$\Leftrightarrow |z_{1}+z_{2}+\cdots+z_{n}|=|z_{1}|+|z_{2}|+\cdots+|z_{n}|.$ 

证明:(1) 若 $\frac{z_{1}}{z_{2}}\geqslant0(z_{2}\neq0),\frac{z_{1}}{z_{2}}$ 为非负实数,

则 $\left|\frac{z_1}{z_2} + 1\right| = \left|\frac{z_1}{z_2}\right| + 1 = \frac{z_1}{z_2} + 1,$ 

两边同时乘以 $|z_2|$ ，得 $|z_1 + z_2| = |z_1| + |z_2|$ .

反之，由 $|z_1 + z_2| = |z_1| + |z_2|$ ，两边平方，得 $\operatorname{Re}(z_1\bar{z}_2) = |z_1\bar{z}_2|$ 

$$
z _ {1} \bar {z} _ {2} \geqslant 0
$$

$$
\frac {z _ {1}}{z _ {2}} = \frac {z _ {1} \bar {z} _ {2}}{\left| z _ {2} \right| ^ {2}} \geqslant 0.
$$

$$
" \Leftarrow "
$$

$$
\mid z _ {1} \mid + \mid z _ {2} \mid + \dots + \mid z _ {n} \mid = \mid (z _ {1} + z _ {2}) + \dots + z _ {n} \mid
$$

$$
\leqslant \left| z _ {1} + z _ {2} \right| + \left| z _ {3} \right| + \dots + \left| z _ {n} \right|,
$$

可推得 $|z_1| + |z_2| \leqslant |z_1 + z_2|$ ，且 $|z_1 + z_2| \leqslant |z_1| + |z_2|$ ，

$$
\mid z _ {1} + z _ {2} \mid = \mid z _ {1} \mid + \mid z _ {2} \mid
$$

$$
\frac {z _ {1}}{z _ {2}} \geqslant 0
$$

$$
k, j
$$

$$
\mid z _ {k} + z _ {j} \mid = \mid z _ {k} \mid + \mid z _ {j} \mid
$$

从而由(1)可知 $\frac{z_{k}}{z_{j}}\geqslant0(z_{j}\neq0,k\neq j,k,j=1,2,\cdots,n).$ 

基本题型Ⅲ: 判断满足条件的点集所表示的曲线, 并判断是单连通区域还是多连通区域

例 4 满足下列条件的点集是什么?若是区域,是单连通区域还是多连通区域?
(1) | z | < 1, $Rez \leqslant \frac{1}{2}$ ; (2) $\arg(z - i) = \frac{\pi}{4}$ ; (3) $\left|\frac{z-1}{z+1}\right| \leqslant 2$ .

【思路探索】主要是理解复数差的模的几何意义及常用曲线的复数表示方法.

解:(1) 满足条件的点 z 所组成的点集是以原点为圆心, 1 为半径的圆盘和以直线 $Rez = \frac{1}{2}$ 为右边界的部分(包 $Rez = \frac{1}{2}$ ) 的公共部分; 不是区域。(如图 1-5 阴影部分所示).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/1ec567108b0051175af5ba4099215f5974a0c4f2519407a79d8676e041c6be56.jpg)


(2) 满足条件的点 z 为以 i 为端点, 斜率为 1 的半射线 (不

图1-5

包括端点 i)(如图 1-6);不是区域.

(3) 上式可化为 $\left| z-1 \right| \leqslant 2 \left| z+1 \right|$ ,

由此可得 $\left(x + \frac{5}{3}\right)^2 + y^2 \geqslant \left(\frac{4}{3}\right)^2,$ 

因此满足条件的点集为以 $\left(-\frac{5}{3},0\right)$ 为圆心， $\frac{4}{3}$ 为半径的

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/36b15d88db06028e6ff61739ee96df03e322b7b52cadf17ac02e7a84d998fccd.jpg)


圆盘外所有点的集合(如图 1-7); 它是闭域.


图1-6


基本题型Ⅷ：求解曲线在变换下的像集

例 5 (1) 在变换 $w = \mathrm{i}z$ 下, 圆周 $|z - 1| = 1$ 的像.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/7c3c04b20ae6da134c0bdb288b919d433aa6dea15dc55613b5d952893bca7b6d.jpg)


(2) 设 $w = x^{2} + iy^{2}, z = x + iy$ ，求 z 平面上的直线 x = a, y = a 的像.

图1-7

【思路探索】着重将函数从变换角度理解,找到点与点之间的对应关系,从而找到曲线在变换下的像集.

解：(1) 设 $z = r e^{i\theta}, w = \rho e^{i\varphi}$ ,

由于 $w = \mathrm{i}z\Leftrightarrow \rho \mathrm{e}^{\mathrm{i}\varphi} = \mathrm{i}re^{\mathrm{i}\theta} = r\mathrm{e}^{\mathrm{i}(\theta +\frac{\pi}{2})}$ 

$$
\Leftrightarrow \rho = r, \varphi = \theta + \frac {\pi}{2}.
$$

即点 z 变换为 w 时, 模不变, 辐角沿正向旋转 $\frac{\pi}{2}$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/98c842ac8646cf1f58f6b266b82a5505a0ec2fab71f54054d533d2142d0740b7.jpg)


所以 $w = \mathrm{i}z$ 把 $z$ 平面上圆周 $|z - 1| = 1$ 变成 $w$ 平面上的圆周 $|\omega -\mathrm{i}| = 1.$ 如图1-8所示.


图1-8


(2) 设 $w = u + \mathrm{i}v$ ，则 $u = x^2, v = y^2$ .

当直线 $x = a, y = a$ 时，得 $u = a^2, v = a^2$ ，于是这些直线在 $\omega$ 平面上的像是半直线 $u = a^2, v \geqslant 0; v = a^2, u \geqslant 0.$ 

基本题型 V：判断函数极限存在性及连续性

例6 (1) 问下列函数在原点是否连续？

$$
f (z) = \left\{ \begin{array}{l l} 0, & z = 0, \\ \frac {\mathrm{Re} z}{| z |}, & z = 0; \end{array} \right.
$$

(2) 求证: $\lim_{z\to0}\frac{z}{|z|}$ 不存在.

【思路探索】利用定义及有关性质证明,特别注意到复变函数中 $z \rightarrow z_{0}$ 方式是任意的.

解:(1) 令 $z = x + iy$ ，则 $\frac{Rez}{|z|} = \frac{x}{\sqrt{x^{2} + y^{2}}}$ ，

当 z 沿射线 $y = kx (x > 0)$ 趋向于 0 时，

$$
\begin{aligned} \lim_{z\to 0}f(z) & = \lim_{\substack{x\to 0\\ y = kx(x > 0)}}\frac{\text{Re} z}{|z|} = \lim_{x\to 0^{+}}\frac{x}{\sqrt{x^{2} + k^{2}x^{2}}} \\ & = \lim_{x\to 0^{+}}\frac{x}{x\sqrt{1 + k^{2}}} = \frac{1}{\sqrt{1 + k^{2}}}. \end{aligned}
$$

## 第1章 复数与复变函数

随 k 的值而变, 故 $\lim_{z\to0}f(z)$ 不存在, 从而 $f(z)$ 在 z=0 不连续.

(2) 设 $z = x + iy$ ,

当 $z$ 沿正实轴趋向于0时， $z = x(x > 0)$ ，则

$$
\lim _ {z \to 0} \frac {z}{| z |} = \lim _ {x \to 0 ^ {+}} \frac {x}{x} = 1;
$$

当 $z$ 沿负实轴趋向于0时， $z = x(x < 0)$ ，则

$$
\lim _ {z \to 0} \frac {z}{| z |} = \lim _ {x \to 0 ^ {-}} \frac {x}{(- x)} = - 1,
$$

所以 $\lim_{z\to 0}\frac{z}{|z|}$ 不存在.

## 本章教材习题全解

(一)

1. 设 $z = \frac{1 - \sqrt{3}\mathrm{i}}{2}$ , 求 $|z|$ 及 $\operatorname{Arg} z$ .

解： $|z| = \sqrt{\left(\frac{1}{2}\right)^2 + \left(-\frac{\sqrt{3}}{2}\right)^2} = 1,$ 

$$
\begin{array}{r l} \operatorname{Arg} z & = \arg z + 2 k \pi = \arctan \frac {- \frac {\sqrt {3}}{2}}{\frac {1}{2}} + 2 k \pi \\ & = \arctan (- \sqrt {3}) + 2 k \pi \\ & = - \frac {\pi}{3} + 2 k \pi (k = 0, \pm 1, \pm 2, \dots). \end{array}
$$

2. 设 $z_{1} = \frac{1 + \mathrm{i}}{\sqrt{2}}, z_{2} = \sqrt{3} - \mathrm{i}$ , 试用指数形式表 $z_{1}z_{2}$ 及 $\frac{z_1}{z_2}$ .

解： $z_{1} = \frac{1 + \mathrm{i}}{\sqrt{2}} = \mathrm{e}^{\frac{\pi}{4}\mathrm{i}},$ 

$$
z _ {2} = \sqrt {3} - \mathrm{i} = 2 \mathrm{e} ^ {- \frac {\pi}{6} \mathrm{i}},
$$

$$
z _ {1} z _ {2} = \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}} \cdot 2 \mathrm{e} ^ {- \frac {\pi}{6} \mathrm{i}} = 2 \mathrm{e} ^ {\frac {\pi}{1 2} \mathrm{i}},
$$

$$
\frac {z _ {1}}{z _ {2}} = \frac {\mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}}}{2 \mathrm{e} ^ {- \frac {\pi}{6} \mathrm{i}}} = \frac {1}{2} \mathrm{e} ^ {\frac {5}{1 2} \pi \mathrm{i}}.
$$

3. 解二项方程 $z^{4} + a^{4} = 0 (a > 0)$ .

解：由 $z^4 + a^4 = 0$ 得 $z^4 = -a^4$ 

## 第1章 复数与复变函数

则二项方程的根为

$$
\begin{array}{r l} w _ {k} & = (\sqrt [ 4 ]{- a ^ {4}}) _ {k} = a (\sqrt [ 4 ]{- 1}) _ {k} \\ & = a \mathrm{e} ^ {\mathrm{i} \frac {\pi + 2 k \pi}{4}} (k = 0, 1, 2, 3), \end{array}
$$

因此， $w_0 = a\mathrm{e}^{\mathrm{i}\frac{\pi}{4}} = \frac{a}{\sqrt{2}} (1 + \mathrm{i})$ 

$$
w _ {1} = a \mathrm{e} ^ {\mathrm{i} \frac {\pi + 2 \pi}{4}} = a \mathrm{e} ^ {\mathrm{i} \frac {3 \pi}{4}} = \frac {a}{\sqrt {2}} (- 1 + \mathrm{i}),
$$

$$
w _ {2} = a \mathrm{e} ^ {\mathrm{i} \frac {\pi + 4 \pi}{4}} = a \mathrm{e} ^ {\mathrm{i} \frac {5 \pi}{4}} = \frac {a}{\sqrt {2}} (- 1 - \mathrm{i}),
$$

$$
w _ {3} = a \mathrm{e} ^ {\mathrm{i} \frac {\pi + 6 \pi}{4}} = a \mathrm{e} ^ {\mathrm{i} \frac {7 \pi}{4}} = \frac {a}{\sqrt {2}} (1 - \mathrm{i}).
$$

4. 证明 $|z_1 + z_2|^2 + |z_1 - z_2|^2 = 2(|z_1|^2 + |z_2|^2)$ ，并说明其几何意义。

证明:(证法一) 利用 $P_{17}$ 例 1.10 的结论, 可得

$$
\mid z _ {1} + z _ {2} \mid^ {2} = \mid z _ {1} \mid^ {2} + \mid z _ {2} \mid^ {2} + 2 \mathrm{Re} (z _ {1} \bar {z} _ {2}),
$$

用类似的方法,可得

$$
\left| z _ {1} - z _ {2} \right| ^ {2} = \left| z _ {1} \right| ^ {2} + \left| z _ {2} \right| ^ {2} - 2 \operatorname{Re} \left(z _ {1} \bar {z} _ {2}\right),
$$

因而 $|z_1 + z_2|^2 + |z_1 - z_2|^2 = 2(|z_1|^2 + |z_2|^2)$ .

(证法二) 设 $z_{1}=x_{1}+iy_{1}, z_{2}=x_{2}+iy_{2}$ ，则

$$
\mid z _ {1} + z _ {2} \mid^ {2} = (x _ {1} + x _ {2}) ^ {2} + (y _ {1} + y _ {2}) ^ {2},
$$

$$
\mid z _ {1} - z _ {2} \mid^ {2} = (x _ {1} - x _ {2}) ^ {2} + (y _ {1} - y _ {2}) ^ {2},
$$

$$
\begin{array}{r l} \text {从而} | z _ {1} + z _ {2} | ^ {2} + | z _ {1} - z _ {2} | ^ {2} & = 2 (x _ {1} ^ {2} + x _ {2} ^ {2} + y _ {1} ^ {2} + y _ {2} ^ {2}) \\ & = 2 (| z _ {1} | ^ {2} + | z _ {2} | ^ {2}). \end{array}
$$

几何意义:平行四边形两对角线的平方和等于各边平方和.

【方法点击】证法一主要利用共轭复数 $|z|^2 = \bar{z}$ 及有关性质进行推理；证法二主要利用复数模的定义进行化简整理.

5. 设 $z_{1}$ 、 $z_{2}$ 、 $z_{3}$ 三点适合条件：

$z_{1}+z_{2}+z_{3}=0$ 及 $\left|z_{1}\right|= \left|z_{2}\right|= \left|z_{3}\right|=1.$ 

试证明 $z_{1}$ 、 $z_{2}$ 、 $z_{3}$ 是一个内接于单位圆周 $|z|=1$ 的正三角形的顶点.

证明:(证法一) 由第4题及本题条件有

$$
\left| z _ {1} - z _ {2} \right| ^ {2} = 2 \left(\left| z _ {1} \right| ^ {2} + \left| z _ {2} \right| ^ {2}\right) - \left| - z _ {3} \right| ^ {2} = 3,
$$

同理 $|z_2 - z_3|^2 = |z_3 - z_1|^2 = 3,$ 

所以 $|z_1 - z_2| = |z_2 - z_3| = |z_3 - z_1| = \sqrt{3}$ .

因此 $z_{1}$ 、 $z_{2}$ 、 $z_{3}$ 是内接于单位圆周的等边三角形的顶点.

（证法二）由题设 $|z_1| = |z_2| = |z_3| = 1$ ，可设

$$
z _ {k} = \mathrm{e} ^ {\mathrm{i} \theta_ {k}}, k = 1, 2, 3,
$$

由题设 $z_{1} + z_{2} + z_{3} = 0$ ，可得

$$
\mathrm{e} ^ {\mathrm{i} \theta_ {1}} + \mathrm{e} ^ {\mathrm{i} \theta_ {2}} + \mathrm{e} ^ {\mathrm{i} \theta_ {3}} = 0,
$$

从而 $\cos\theta_{1}+\cos\theta_{2}+\cos\theta_{3}=0,$ 

## 第1章 复数与复变函数

$\sin\theta_{1}+\sin\theta_{2}+\sin\theta_{3}=0.$ 

所以 $(\cos \theta_{1} + \cos \theta_{2})^{2} + (\sin \theta_{1} + \sin \theta_{2})^{2}$ $= (-\cos \theta_3)^2 +(-\sin \theta_3)^2,$ 

即 $2 + 2\cos \theta_{1}\cos \theta_{2} + 2\sin \theta_{1}\sin \theta_{2} = 1.$ 

从而 $\cos\left(\theta_{2}-\theta_{1}\right)=-\frac{1}{2}.$ 

$$
\theta_ {2} - \theta_ {1} = \frac {2 \pi}{3}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/37ac24817e689e2d2f0c71af6f46ac967c7d47c7167776f43eb75f8951cf09cc.jpg)


同理可证 $\theta_{1} - \theta_{3} = \frac{2}{3}\pi$ 


图1-9


所以 $z_{1}, z_{2}, z_{3}$ 为内接于单位圆周的正三角形的顶点. (证法三) 考虑恒等式 $(z - z_{1})(z - z_{2})(z - z_{3}) = z^{3} - (z_{1} + z_{2} + z_{3})z^{2} + (z_{1}z_{2} + z_{2}z_{3} + z_{3}z_{1})z - z_{1}z_{2}z_{3}$ 由题设条件 $z_{1} + z_{2} + z_{3} = 0$ 及 $z_{k}\bar{z}_{k} = 1 (k = 1,2,3)$ , 可推出 $z_{1}z_{2} + z_{2}z_{3} + z_{3}z_{1} = 0$ . 从而由(1)，得 $(z - z_{1})(z - z_{2})(z - z_{3}) = z^{3} - z_{1}z_{2}z_{3} = z^{3} - a,$ 其中 $a = z_{1}z_{2}z_{3}, |a| = |z_{1}| |z_{2}| |z_{3}| = 1.$ 又因为 $|z_{1}z_{2}z_{3}| = |z_{1}| |z_{2}| |z_{3}| = 1,$ 所以， $z_{1}, z_{2}, z_{3}$ 是三项方程 $z^{3} - a = 0 (|a| = 1)$ 的3个根，于是，由教材第14页的讨论及图1-9，可见 $z_{1}, z_{2}, z_{3}$ 是内接于单位圆周的正三角形的3个顶点.

【方法点击】证法一主要利用三边相等来证明正三角形；证法二借助于三边所对的圆心角为 $\frac{2}{3}\pi$ 来证明结论；证法三通过证明三个顶点为三项方程 $z^3 - a = 0 (|a| = 1)$ 的三个根来说明.

6. 下列关系表示的点 z 的轨迹的图形是什么? 它是不是区域?

(1) $|z - z_1| = |z - z_2|, (z_1 \neq z_2)$ ; 

(2) $|z|\leqslant |z - 4|$ ; 

(3) $\left|\frac{z-1}{z+1}\right|<1;$ 

(4) $0 < \arg (z - 1) < \frac{\pi}{4}$ 且 $2 \leqslant \operatorname{Re} z \leqslant 3$ ;

(5) $|z| > 2$ 且 $|z - 3| > 1$ ;

(6) $\operatorname{Im} z > 1$ 且 $|z| < 2$ ;

(7) $|z| < 2$ 且 $0 < \arg z < \frac{\pi}{4}$ ;

(8) $\left|z-\frac{i}{2}\right|>\frac{1}{2}$ 且 $\left|z-\frac{3i}{2}\right|>\frac{1}{2}.$ 

解:(1) 点 z 的轨迹是 $z_{1}$ 与 $z_{2}$ 两点连线的中垂线; 不是区域.

(2) 利用复平面上两个复数差的模的几何意义, 可知满足条件的点 $z$ 的轨迹是以直线 $x = 2$ 为右界的左半平面 (包括直线 $x = 2$ ); 不是区域. 如图 1-10 所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/772aeeee93f25ca76a1a3701a323d3ec909b950606d915a5a4b02388ada14ecd.jpg)


(3) 由 $\left|\frac{z - 1}{z + 1}\right| < 1$ 推出 $|z - 1| < |z + 1|$ , 与 (2) 同理可得, 满足条件的点 $z$ 轨迹是以虚轴为左界的右半平面 (不包括虚轴), 是区域. 如图 1-11 所示.


图1-10


(4) (解法一) 利用复数与向量的对应关系知, 不等式 $0 < \arg(z - 1) < \frac{\pi}{4}$ 所表示的点 $z$ 为图中虚线所夹的张角为 $\frac{\pi}{4}$ 的角域部分, 从而满足条件的点 $z$ 的轨迹是直线 $\operatorname{Re} z = 2$ , $\operatorname{Re} z = 3$ 为上下底, 图1-12中阴影所示的梯形 (不包括上、下边界); 不是区域.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/1099567f835280f8a3eaf382ed4ab8217ab0d4d472d1273bf36e65184cd86e08.jpg)



图1-11


(解法二) 由 $\left\{ \begin{array}{l} 0 < \arg (z - 1) < \frac{\pi}{4}, \\ 2 \leqslant \operatorname{Re} z \leqslant 3, \end{array} \right.$ 得 $\left\{ \begin{array}{l} 0 < \arctan \frac{y}{x - 1} < \frac{\pi}{4}, \\ 2 \leqslant x \leqslant 3, \end{array} \right.$ 即 $\left\{ \begin{array}{l} 0 < y < x - 1, \\ 2 \leqslant x \leqslant 3. \end{array} \right.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/6d434a291cfbc7418c200167ca17f5b323c1e13e1c92207948dd0341ef648710.jpg)


图 1-12 中阴影所示的梯形(不包括上、下边界). 不是区域.


图1-12


(5) 点 z 的轨迹是以原点为圆心, 2 为半径以及 $(3,0)$ 为圆心, 1 为半径的两闭圆的外部. 如图 1-13 所示.

(6) 点 $z$ 的轨迹是在直线 $\operatorname{Im} z = 1$ 的上方 (不包括直线 $\operatorname{Im} z = 1$ ) 且在以原点为圆心, 2 为半径的圆内部分; 是区域, 如图 1-14 所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/814cc2c7e949e8f983661ed5e61fdc7b6f76d49660f9d7e7e753ca0e7ff97903.jpg)



图1-13


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/177934259b91c9325a3f77d6f48ec3ee170fc59d3677b3bac35f32ebe79f0528.jpg)



图1-14


(7) 点 z 的轨迹是如图 1-15 阴影部分所示; 是区域.

(8) 点 z 的轨迹是以 $\left(0, \frac{1}{2}\right)$ 为圆心， $\frac{1}{2}$ 为半径以及以 $\left(0, \frac{3}{2}\right)$ 为圆心， $\frac{1}{2}$ 为半径的两闭圆的外部，如图 1-16 所示；是区域.

## 第1章 复数与复变函数

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/ddf1e3125cae3ebd0c9354b0b4180c40b93eb451c5c1d8b6f00b190e32cbea56.jpg)



图1-15


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/4b15f26bfb841c7d7ee9c811108ce9d84f4a6b9638b1ae1442ae43db56260b9a.jpg)



图1-16


7. 证明: $z$ 平面上的直线方程可以写成 $a \bar { z } + \bar { a } z = c ( a$ 是非零复常数, $c$ 是实常数). 证明: 一方面, 直线方程的一般式为 $a x + b y + c = 0$ ①

其中，a,b,c 均为实常数，且 a,b 不全为零.

将 $x = \frac{z + \overline{z}}{2}, y = \frac{z - \overline{z}}{2\mathrm{i}}$ 代入 ① 式化简，得

$$
\frac {1}{2} (a - b \mathrm{i}) z + \frac {1}{2} (a + b \mathrm{i}) \bar {z} + c = 0.
$$

令 $\frac{1}{2}(a+bi)=\alpha\neq0$ ，得 $\alpha\bar{z}+\bar{\alpha}z+c=0$ 。

另一方面，设有方程 $\alpha \overline{z} +\overline{\alpha} z = c$ ，其中，复数 $\alpha \neq 0,c$ 为常数

将 $z = x + \mathrm{i}y$ 代入上式，且令 $\alpha = \frac{1}{2} (a + \mathrm{i}b)$ ，化简即得.

8. 证明: z 平面上的圆周可以写成

$$
A z \bar {z} + \beta \bar {z} + \bar {\beta} z + C = 0
$$

其中 A、C 为实数， $A \neq 0, \beta$ 为复数，且 $\left|\beta\right|^{2} > AC$ .

证明: 证明思路同第 7 题.

一方面，圆周的一般方程为 $A(x^{2} + y^{2}) + Bx + Dy + C = 0$ 

① 

其中， $A \neq 0$ ，且 A, B, C, D 为实数， $B^{2} + D^{2} > 4AC$ ，

② 

将 $x = \frac{z + \overline{z}}{2}, y = \frac{z - \overline{z}}{2\mathrm{i}}$ 代入①式，化简即得，

其中 A, C 为实常数, $A \neq 0$ , $\beta = \frac{1}{2}(B + Di)$ .

且由 ② 式知 $|\beta|^2 = \frac{1}{4}(B^2 + D^2) > \frac{1}{4}(4AC) = AC,$ 

故 ② 式成立.

反过来，将上面过程逆推即得.

9. 试证: 复平面上三点 $a + bi, 0, \frac{1}{-a + bi}$ 共直线.

证明:(证法一) 利用教材第 18 页例 1.12 的结论, 只须说明 $\frac{z_{3}-z_{1}}{z_{2}-z_{1}}$ 为实数.

从而令 $z_{1} = 0, z_{2} = \frac{1}{-a + bi}, z_{3} = a + bi,$ 

则 $\frac{z_3 - z_1}{z_2 - z_1} = \frac{a + bi}{\frac{1}{-a + bi}} = (a + bi)(-a + bi) = -(a^2 + b^2)$ 为实数.

## 第1章 复数与复变函数

$\therefore a+bi,0,\frac{1}{-a+bi}$ 共线.

(证法二) 借助于教材第 18 页例 1.12 的结论,也可说明

$$
\operatorname{Im} \left(\frac {z _ {3} - z _ {1}}{z _ {2} - z _ {1}}\right) = 0.
$$

(证法三) 由于 $\frac{z_{3}-z_{1}}{z_{2}-z_{1}}$ 为实数

$$
\Leftrightarrow \frac {z _ {3} - z _ {1}}{z _ {2} - z _ {1}} = \left(\frac {z _ {3} - z _ {1}}{z _ {2} - z _ {1}}\right) = \frac {\overline {{{z}}} _ {3} - \overline {{{z}}} _ {1}}{\overline {{{z}}} _ {2} - \overline {{{z}}} _ {1}}
$$

将等式展开，即证 $\bar{z}_1z_2 + \bar{z}_2z_3 + \bar{z}_3z_1$ 为实数.

【方法点击】证法二主要利用 z 为实数 $\Leftrightarrow$ Imz = 实数；证法三主要利用 z 为实数 $\Leftrightarrow z = \bar{z}$ .

10. 求下列方程(t 是实参数)给出的曲线:

(1) $z = (1 + \mathrm{i})t;$ 

(2) $z = a\cos t + \mathrm{i}b\sin t;$ 

(3) $z = t + \frac{\mathrm{i}}{t}$ ; 

(4) $z = t^2 +\frac{\mathrm{i}}{t^2}.$ 

解:(1) 令 $z = x + iy$ , 得 $\left\{\begin{aligned}x &= t \\ y &= t\end{aligned}\right.$ 

消去参数, 得 y = x.

从而曲线为第一、三象限角平分线.

(2) 令 $z = x + \mathrm{i}y$ ，得 $\left\{ \begin{array}{l} x = a \cos t \\ y = b \sin t \end{array} \right.$ 

消去参数, 得 $\frac{x^{2}}{a^{2}} + \frac{y^{2}}{b^{2}} = 1$ ,

故曲线为一椭圆.

(3) 令 $z = x + \mathrm{i}y$ ，得 $\left\{ \begin{array}{l} x = t \\ y = \frac{1}{t} \end{array} \right.$ 

消去参数, 得 $y = \frac{1}{x}$ ,

从而曲线为双曲线.

(4) 令 $z = x + \mathrm{i}y$ ，得 $\left\{ \begin{array}{l} x = t^2 \\ y = \frac{1}{t^2} \end{array} \right.$ 

消去参数, 得 $y = \frac{1}{x}$ ,

注意到 $x = t^2 > 0$ ，从而曲线为双曲线 $y = \frac{1}{x}$ 在第一象限的一支.

11. 函数 $w = \frac{1}{z}$ 将 z 平面上的下列曲线变成 w 平面上的什么曲线 ( $z = x + iy, w = u + iv$ )?
(1) $x^{2} + y^{2} = 4;$ (2) y = x;
(3) x = 1; (4) $(x - 1)^{2} + y^{2} = 1.$ 

解:(1)由于 $x^{2}+y^{2}=|z|^{2}=4$ ,

从而 $|w| = \frac{1}{|z|} = \frac{1}{2}$ 

这表示在 $w$ 平面上变成的曲线为以原点为圆心， $\frac{1}{2}$ 为半径的圆周.

(2) 由 $w = \frac{1}{x + \mathrm{i}y}$ , 得

$$
u + \mathrm{i} v = \frac {x}{x ^ {2} + y ^ {2}} - \mathrm{i} \frac {y}{x ^ {2} + y ^ {2}},
$$

从而

$$
\left\{ \begin{array}{l} u = \frac {x}{x ^ {2} + y ^ {2}}, \\ v = \frac {- y}{x ^ {2} + y ^ {2}}, \end{array} \right.
$$

将 $y = x$ 代入上式，并消去参数，得 $v = -u$ 

从而曲线变成 w 平面上第二、四象限的角平分线.

(3) 由(2)并将 x = 1 代入, 得

$$
\left\{ \begin{array}{l} u = \frac {1}{1 + y ^ {2}}, \\ v = - \frac {y}{1 + y ^ {2}}, \end{array} \right.
$$

因而 $u^2 + v^2 = \frac{1 + y^2}{(1 + y^2)^2} = \frac{1}{1 + y^2} = u,$ 

即 $(u - \frac{1}{2})^2 + v^2 = \left(\frac{1}{2}\right)^2.$ 

这表示曲线变成 $w$ 平面上以 $(\frac{1}{2},0)$ 为圆心， $\frac{1}{2}$ 为半径的圆周.

(4) (解法一) 由 $(x - 1)^2 + y^2 = 1$ 可得 $\frac{x}{x^2 + y^2} = \frac{1}{2}$ ,

而由 $w = \frac{1}{z} \Leftrightarrow u = \frac{x}{x^2 + y^2}, v = \frac{-y}{x^2 + y^2}$ ,

从而曲线变成 w 平面的直线 $u = \frac{1}{2}$ .

(解法二)由 $(x-1)^{2}+y^{2}=1$ 可得 $x^{2}-2x+y^{2}=0$ ,

由 $w = \frac{1}{2}$ 可得

$x = \frac{u}{u^2 + v^2}, y = \frac{-v}{u^2 + v^2},$ 

## 第1章 复数与复变函数

代入上式,得

$$
\left(\frac {u}{u ^ {2} + v ^ {2}}\right) ^ {2} - \frac {2 u}{u ^ {2} + v ^ {2}} + \left(\frac {- v}{u ^ {2} + v ^ {2}}\right) ^ {2} = 0.
$$

由于 $u^2 + v^2 \neq 0$ 

上式化为 $(1 - 2u)(u^2 + v^2) = 0$ 

从而 $u = \frac{1}{2}$ 

故曲线变成 w 平面上的直线 $u = \frac{1}{2}$ .

【方法点击】要求出某条曲线在给定变换下的像,主要是找到在w平面上对应的u,v之间的关系式.

12. 试证：

(1) 多项式 $p(z)=a_{0}z^{n}+a_{1}z^{n-1}+\cdots+a_{n}(a_{0}\neq0)$ 在 z 平面上连续；

(2) 有理分式函数

$$
f (z) = \frac {a _ {0} z ^ {n} + a _ {1} z ^ {n - 1} + \cdots + a _ {n}}{b _ {0} z ^ {m} + b _ {1} z ^ {m - 1} + \cdots + b _ {m}}
$$

$(a_{0}\neq0,b_{0}\neq0)$ 在 z 平面上除使分母为零的点外都连续.

证明:(1)(证法一) 由于 $\varphi(z)=z$ 在平面上连续,由连续函数的四则运算性质知, $f(z)=z^{n}$ 在 z 平面上处处连续,从而再由四则运算性质知, $p(z)=a_{0}z^{n}+a_{1}z^{n-1}+\cdots+a_{n}(a_{0}\neq0)$ 在 z 平面上连续.

(证法二) 首先考虑函数 $f(z)=z^{n}$ 在 z 平面上的连续性.

在 $z$ 平面上任意取定一点 $z_0$ ，来说明 $\lim_{z\to z_0}z^n = z_0^n.$ 

不妨先假定 $|z - z_0| < 1$ 即 $|z| < |z_0| + 1 = M,$ 

因为 $|z^n - z_0^n| \leqslant |z - z_0| (|z|^{n-1} + |z|^{n-2}|z_0| + \cdots + |z_0|^{n-1}) < nM^{n-1}|z - z_0|$ ,

故对任给 $\varepsilon > 0$ ，只需取 $0 < \delta < \min \left\{1, \frac{\varepsilon}{nM^{n-1}}\right\}$ ，

当 $|z - z_0| < \delta$ 时，就有 $|z^n - z_0^n| < \varepsilon,$ 

由连续定义知 $f(z)$ 在 $z_{0}$ 点连续.

根据 $z_{0}$ 的任意性知， $f(z)=z^{n}$ 在 z 平面上连续，

再由连续函数的四则运算性质, 知 $p(z) = a_{0}z^{n} + \cdots + a_{n}(a_{0} \neq 0)$ 在 z 平面上连续.

(2) 由连续函数运算性质知两个连续函数相除, 在分母不为零时仍连续, 因此有理分式函数

$$
f (z) = \frac {a _ {0} z ^ {n} + a _ {1} z ^ {n - 1} + \cdots + a _ {n}}{b _ {0} z ^ {m} + b _ {1} z ^ {m - 1} + \cdots + b _ {m}} (a _ {0} \neq 0, b _ {0} \neq 0)
$$

在 z 平面上除使分母为零的点外都连续.

13. 试证: $\arg z(-\pi < \arg z \leqslant \pi)$ 在负实轴上(包括原点)不连续, 除此而外在 $z$ 平面上处处连续.

## 第1章 复数与复变函数

注 若 $0 \leqslant \arg z < 2\pi$ ，则 $\arg z$ 在正实轴（包括原点）上不连续，在 $z$ 平面上其他点处处连续.

证明:(1)z=0时, $\arg z$ 无意义,故 $\arg z$ 在z=0处不连续.

(2) 在负实轴上任取一点, $z_{0} = -x_{0}(x_{0} > 0)$ , 当 $z$ 从负实轴上方趋于 $z_{0}$ 时, $\arg z$ 趋于 $\pi$ , 当 $z$ 从负实轴下方趋于 $z_{0}$ 时, $\arg z$ 趋于 $-\pi$ , 所以 $\arg z$ 在 $z_{0}$ 点不连续, 从而在负实轴上不连续.

(3) 对任取的其它点 $z_0 \neq 0$ , 且不在负实轴上, 对任给 $\varepsilon > 0$ , 取中心在点 $z_0$ , 不包含负实轴上的点但包含在张角为 $2\varepsilon$ 的角形内的最大圆半径为

$$
\delta (= | z _ {0} | \times \sin \varepsilon \leqslant | z _ {0} |)
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/8607bbb3-0b47-4ce1-ab51-da6f2b04f527/6571ce383fb8cc21834f1285d0ffd1bb26466ee7e5b48c440aa46d682251d87f.jpg)


当 $|z - z_0| < \delta$ 时，总有 $|\arg z - \arg z_0| < \varepsilon.$ 

如图1-17所示，综上讨论可知， $f(z) = \arg z$ 除原点及

图1-17

负实轴上的点外处处连续.

【方法点击】注意 $\arg z$ 函数的定义，并利用连续的定义证明，若 $0 \leqslant \arg z \leqslant 2\pi$ ，同样的方法可以证明 $\arg z$ 在正实轴上（包含原点）不连续，在 $z$ 平面上其它点处处连续。

14. 命函数 $f(z)=\left\{\begin{aligned}&\frac{xy}{x^{2}+y^{2}},\text{若 }z\neq0,\\ &0,\quad\text{若 }z=0,\end{aligned}\right.$ 试证： $f(z)$ 在原点不连续.

证明: 当动点 z 沿直线 y = kx 趋向于原点时, 函数值 $f(z) = \frac{xy}{x^{2} + y^{2}} = \frac{k}{1 + k^{2}}$ 趋向于 $\frac{k}{1 + k^{2}}$ .

这个极限值随 k 的不同而变化, 从而 $f(z)$ 在 z = 0 不连续.

15. 试证: 函数 $f(z)=\bar{z}$ 在 z 平面上处处连续.

证明:(证法一) 由连续函数定义即得.

(证法二) 由连续函数的充要条件知，

$f(z)=z$ 连续 $\Leftrightarrow$ 实部 x，虚部 y 连续.

从而 x, -y 连续，故 $f(z) = \bar{z}$ 连续.

16. 试问函数 $f(z) = \frac{1}{1 - z}$ 在单位圆 $|z| < 1$ 内是否连续？是否一致连续？证明：（证法一）因为函数 $\varphi(z) = 1 - z$ 连续，

当 $|z| < 1$ 时， $\varphi(z) \neq 0$ 

从而 $f(z) = \frac{1}{1 - z}$ 在 $|z| < 1$ 内连续.

(证法二) 在 $\left| z \right| < 1$ 内任意取定一点 $z_{0} \left( \left| z_{0} \right| < 1 \right)$ .

令 $\delta_{1} = \frac{1 - |z_{0}|}{2}$ ，不妨先假定 $|z - z_0| < \delta_1$ 

则 $|1 - z_0| \geqslant 1 - |z_0| > \frac{1 - |z_0|}{2} = \delta_1$ 

$$
\begin{array}{r l} | 1 - z | = & | (1 - z _ {0}) - (z - z _ {0}) | \geqslant | 1 - z _ {0} | - | z - z _ {0} | \\ & \geqslant (1 - | z _ {0} |) - \delta_ {1} = \delta_ {1} \end{array}
$$

从而 $|f(z) - f(z_0)| = \left|\frac{1}{1 - z} -\frac{1}{1 - z_0}\right|$ $= \left|\frac{z - z_0}{(1 - z)(1 - z_0)}\right|\leqslant \frac{|z - z_0|}{\delta_1^2}$ 

因而对任给 $\varepsilon > 0$ ，取 $\delta = \min \{\delta_1, \mathfrak{e}\delta_1^2\}$ ，当 $|z - z_0| < \delta$ 时，有

$$
\mid f (z) - f \left(z _ {0}\right) \mid <   \varepsilon .
$$

由于 $z_0$ 的任意性，知 $f(z)$ 在 $|z| < 1$ 内连续.

下面证明 $f(z)$ 在 $|z|<1$ 内不一致连续.

对 $\varepsilon_0 = \frac{1}{2}$ , 无论 $\delta$ 多么小, 总可选取 $z_1 = 1 - \frac{1}{n}, z_2 = 1 - \frac{2}{n}$ , 虽然有 $|z_1 - z_2| = \frac{1}{n} < \delta$ (只要 $n > \frac{1}{\delta}$ 即可), 但是 $|f(z_1) - f(z_2)| = \frac{n}{2} \geqslant \varepsilon_0$ . 故 $f(z) = \frac{1}{1 - z}$ 在 $|z| < 1$ 内不一致连续.

17. 一个复数列 $z_{n} = x_{n} + \mathrm{i}y_{n}(n = 1,2,\dots)$ 以 $z_{0} = x_{0} + \mathrm{i}y_{0}$ 为极限的定义为: 任给 $\varepsilon > 0$ , 存在一个正整数 $N = N(\varepsilon)$ , 使当 $n > N$ 时, 恒有

$$
\mid z _ {n} - z _ {0} \mid <   \varepsilon
$$

试证:复数列 $\{z_{n}\}$ 以 $z_{0}=x_{0}+iy_{0}$ 为极限的充要条件为实数列 $\{x_{n}\}$ 及 $\{y_{n}\}$ 分别以 $x_{0}$ 及 $y_{0}$ 为极限。(这是一个定理.)

提示:一方面从 $\left|x_{n}-x_{0}\right|\leqslant\left|z_{n}-z_{0}\right|$ 及 $\left|y_{n}-y_{0}\right|\leqslant\left|z_{n}-z_{0}\right|$ 推出条件的必要性;另一方面,从 $\left|z_{n}-z_{0}\right|\leqslant\left|x_{n}-x_{0}\right|+\left|y_{n}-y_{0}\right|$ 推出条件的充分性.

注:本题的定理有如下的三角表示:复数列 $z_{n}=r_{n}(\cos\theta_{n}+\mathrm{i}\sin\theta_{n})(n=1,2,\cdots)$ 以 $z_{0}=r_{0}(\cos\theta_{0}+\mathrm{i}\sin\theta_{0})(z_{0}\neq0,z_{0}\neq\infty)$ 为极限的充要条件是实数列 $\{r_{n}\}$ 及 $\{\theta_{n}\}$ 分别以 $r_{0}$ 及 $\theta_{0}$ 为极限(必要性证明只要适当选择 $\theta_{n}$ 及 $\theta_{0}$ 的值).

证明：“ $\Rightarrow$ ”（必要性）：设 $\lim z_{n} = z_{0} = x_{0} + \mathrm{i}y_{0}$ ，由定义知对 $\forall \varepsilon > 0, \exists N$ ，当 $n > N$ 

时，恒有 $|z_{n} - z_{0}| < \varepsilon$ ，从而由复数模的定义知 $|x_{n} - x_{0}| \leqslant |z_{n} - z_{0}| < \varepsilon$ 

$$
\mid y _ {n} - y _ {0} \mid \leqslant \mid z _ {n} - z _ {0} \mid <   \varepsilon .
$$

即 $x_{n}\rightarrow x_{0},y_{n}\rightarrow y_{0},n\rightarrow \infty .$ 

“⇐”(充分性):由复数模的定义知

$$
\left| z _ {n} - z _ {0} \right| = \left| \left(x _ {n} - x _ {0}\right) + \mathrm{i} \left(y _ {n} - y _ {0}\right) \right|
$$

$$
\leqslant \left| x _ {n} - x _ {0} \right| + \left| y _ {n} - y _ {0} \right|
$$

因此，当 $x_{n}\rightarrow x_{0},y_{n}\rightarrow y_{0}(n\to \infty)$ 时，必有 $z_{n}\rightarrow z_{0}(n\rightarrow \infty),$ 

即对 $\forall \varepsilon > 0, \exists N$ , 当 $n > N$ 时, $|z_n - z_0| < \varepsilon$ .

18. 一个复数列 $z_{n} = x_{n} + \mathrm{i}y_{n}(n = 1,2,\dots)$ 有极限的充要条件（即柯西准则）是：任给 $\varepsilon > 0$ ，存在正整数 $N = N(\varepsilon)$ ，使当 $n > N$ 时，恒有

$$
\mid z _ {n + p} - z _ {n} \mid <   \varepsilon (p = 1, 2, \dots).
$$

提示 利用上题、不等式(1.1)及实数情形的柯西准则.

## 第1章 复数与复变函数

证明：“ $\Rightarrow$ ”（必要性）设 $\lim_{n\to \infty}z_n = z_0$ ，

则利用第17题结论知，对 $\forall \varepsilon > 0, \exists N = N\left(\frac{\varepsilon}{2}\right)$ ，使当 $n > N$ 时， $|z_n - z_0| < \frac{\varepsilon}{2}$ ，从而对任何自然数 $p$ ，也有 $|z_{n+p} - z_0| < \frac{\varepsilon}{2}$ .

因而 $|z_{n+p} - z_n| \leqslant |z_{n+p} - z_0| + |z_n - z_0| < \varepsilon$ .

“ $\Leftarrow$ ”(充分性)

设对 $\forall \varepsilon > 0, \exists N(\varepsilon) > 0$ ，当 $n, n + p > N$ 时，有 $|z_{n+p} - z_n| < \varepsilon$ . 从而 $|x_{n+p} - x_n| \leqslant |z_{n+p} - z_n| < \varepsilon,$ $|y_{n+p} - y_n| \leqslant |z_{n+p} - z_n| < \varepsilon,$ 

由实数序列的柯西收敛准则知，存在两个实数 $x_0, y_0$ ，使得 $x_n \to x_0, y_n \to y_0 (n \to \infty)$ .

再利用第17题结论知， $z_{n} = x_{n} + \mathrm{i}y_{n}\rightarrow x_{0} + \mathrm{i}y_{0}(n\to \infty).$ 

19. 试证: 任何有界的复数列必有一个收敛的子数列.
证明: 设 $z_{n} = x_{n} + iy_{n}$ ，且 $\{z_{n}\}$ 有界.

即 $\exists M>0$ , 使得 $\left|z_{n}\right|\leqslant M, n=1,2,\cdots.$ 

又因为 $|x_{n}|\leqslant |z_{n}|,|y_{n}|\leqslant |z_{n}|$ 

从而实数列 $\{x_{n}\} ,\{y_{n}\}$ 都有界.

根据实数列的致密性定理,存在子列 $\{x_{n_k}\} \subseteq \{x_n\}$ , 使得 $\{x_{n_k}\}$ 收敛于某常数, 记为 $a$ . 相应地, 复数列 $\{z_{n_k} = x_{n_k} + \mathrm{i}y_{n_k}\}$ 也有界, 从而存在子列 $\{y_{n_{k_j}}\} \subseteq \{y_{n_k}\}$ 收敛于某常数, 记为 $b$ , 同时子列 $\{x_{n_{k_j}}\} \subseteq \{x_{n_k}\}$ 仍收敛于常数 $a$ , 从而所设数列 $\{z_n\}$ 中有一子数列 $\{z_{n_{k_j}} = x_{n_{k_j}} + \mathrm{i}y_{n_{k_j}}\}$ 收敛于 $a + \mathrm{i}b$ .

20. 如果复数列 $\{z_{n}\}$ 合于 $\lim_{n\to\infty}z_{n}=z_{0}\neq\infty$ ，试证： $\lim_{n\to\infty}\frac{z_{1}+z_{2}+\cdots+z_{n}}{n}=z_{0}$ .
当 $z_{0} = \infty$ 时，结论是否正确？

证明:(证法一)

(1) 若 $z_{0}=0$ ，则对 $\forall\varepsilon>0,\exists N$ ，使得 n>N 时，有 $\left|z_{n}\right|<\frac{\varepsilon}{2}$ .

$$
\begin{array}{r l} z _ {n} ^ {\prime} & = \frac {1}{n} (z _ {1} + z _ {2} + \dots + z _ {n}) \\ & = \frac {z _ {1} + z _ {2} + \cdots + z _ {N}}{n} + \frac {z _ {N + 1} + z _ {N + 2} + \cdots + z _ {n}}{n}, \end{array}
$$

固定 N, 取 $N_{0} = \max\left\{N, \left[\frac{2}{\varepsilon} \mid z_{1} + z_{2} + \cdots + z_{N}\mid\right]\right\}$ ,

则当 $n > N_0$ 时，显然有 $\frac{1}{n} |z_1 + z_2 + \dots + z_N| < \frac{\varepsilon}{2}$ 

$$
\left| z _ {n} ^ {\prime} \right| \leqslant \left| \frac {z _ {1} + z _ {2} + \cdots + z _ {N}}{n} \right| + \left| \frac {z _ {N + 1} + z _ {N + 2} + \cdots + z _ {n}}{n} \right|
$$
## 第1章 复数与复变函数

$$
<   \frac {\varepsilon}{2} + \left(\frac {n - N}{n}\right) \frac {\varepsilon}{2} <   \varepsilon ,
$$

从而 $\lim_{n\to\infty}\frac{z_{1}+z_{2}+\cdots+z_{n}}{n}=z_{0}.$ 

(2) 若 $z_0 \neq 0$ , 则 $\lim_{n \to \infty} (z_n - z_0) = 0$ ,

$$
\begin{array}{r l} \text {从而} | z _ {n} ^ {\prime} - z _ {0} | & = \left| \frac {(z _ {1} - z _ {0}) + (z _ {2} - z _ {0}) + \cdots + (z _ {n} - z _ {0}) + n z _ {0}}{n} - z _ {0} \right| \\ & = \left| \frac {(z _ {1} - z _ {0}) + (z _ {2} - z _ {0}) + \cdots + (z _ {n} - z _ {0})}{n} \right| \xrightarrow [ (n \to \infty) ]{\text {由(1)知}} 0 \end{array}
$$

（证法二）由于 $\lim_{n\to \infty}z_n = z_0$ ，由定义知，对 $\forall \varepsilon >0,\exists N_1$ ，当 $n > N_{1}$ 时，有 $|z_n - z_0| <   \frac{\varepsilon}{2}.$ 

$$
\begin{array}{r l} & {\text {从而} \left| \frac {z _ {1} + z _ {2} + \cdots + z _ {n}}{n} - z _ {0} \right| = \left| \frac {(z _ {1} - z _ {0}) + (z _ {2} - z _ {0}) + \cdots + (z _ {n} - z _ {0})}{n} \right|} \\ & {\leqslant \left| \frac {(z _ {1} - z _ {0}) + (z _ {2} - z _ {0}) + \cdots + (z _ {N _ {1}} - z _ {0})}{n} \right| + \left| \frac {(z _ {N _ {1} + 1} - z _ {0}) + \cdots + (z _ {n} - z _ {0})}{n} \right|} \\ & {\text {取} N _ {2} = \left[ \frac {2 | (z _ {1} - z _ {0}) + \cdots + (z _ {N _ {1}} - z _ {0}) |}{\varepsilon} \right]} \end{array}
$$

则当 $n > N_{2}$ 时，有

$$
\left| \frac {(z _ {1} - z _ {0}) + (z _ {2} - z _ {0}) + \cdots + (z _ {N _ {1}} - z _ {0})}{n} \right| <   \frac {\varepsilon}{2},
$$

从而取 $N = \max \{N_1, N_2\}$ ，当 $n > N$ 时，有

$$
\left| \frac {z _ {1} + z _ {2} + \cdots + z _ {n}}{n} - z _ {0} \right| <   \frac {\varepsilon}{2} + \frac {\varepsilon}{2} \cdot \frac {n - N _ {1}}{n} <   \varepsilon ,
$$

故 $\lim_{n\to\infty}\frac{z_{1}+z_{2}+\cdots+z_{n}}{n}=z_{0}.$ 

当 $z_{0}=\infty$ 时，本题结论不一定成立，例如，若数列 $\{z_{n}\}$ 为 1, -1, 3, -3, 5, -5, …，则

$$
z _ {n} ^ {\prime} = \frac {z _ {1} + z _ {2} + \cdots + z _ {n}}{n} = \left\{ \begin{array}{l l} 1, & n = 2 k - 1, \\ 0, & n = 2 k. \end{array} \right. (k = 1, 2, \dots)
$$

显然 $\{z_n'\}$ 不收敛，但 $\lim_{n\to \infty}z_n = \infty$ 

【方法点击】第17题～第19题与在实数范围内的结论相同，并且思想方法也完全类似.

## (二)

## 1. 将复数

$$
\frac {(\cos 5 \varphi + \mathrm{i} \sin 5 \varphi) ^ {2}}{(\cos 3 \varphi - \mathrm{i} \sin 3 \varphi) ^ {3}}
$$

化为指数形式和三角形式.

## 第1章 复数与复变函数

解： $\frac{(\cos 5\varphi + i\sin 5\varphi)^2}{(\cos 3\varphi - i\sin 3\varphi)^3} = \frac{(e^{5\varphi i})^2}{(e^{-3\varphi i})^3} = \frac{e^{10\varphi i}}{e^{-9\varphi i}} = e^{19\varphi i}$ 

三角形式为 $\cos 19\varphi + i \sin 19\varphi.$ 

2. 如果 $z = \mathrm{e}^{\mathrm{i}t}$ , 试证:

$$
z ^ {n} + \frac {1}{z ^ {n}} = 2 \cos n t;
$$

$$
z ^ {n} - \frac {1}{z ^ {n}} = 2 \mathrm{i} \sin n t,
$$

其中 n 为正整数.

解:由于 $z = e^{it}$ ，从而

$$
z ^ {n} = \mathrm{e} ^ {\mathrm{i} n t} = \cos n t + \mathrm{i} \sin n t,
$$

$$
\frac {1}{z ^ {n}} = z ^ {- n} = \mathrm{e} ^ {- \mathrm{i} n t} = \cos n t - \mathrm{i} \sin n t,
$$

因而 $z^n+\frac1{z^n} = 2\cos nt, z^n-\frac1{z^n} = 2\mathrm{i}\sin nt.$ 

3. 设 $x_{n} + \mathrm{i}y_{n} = (1 - \mathrm{i}\sqrt{3})^{n}(x_{n}, y_{n}$ 为实数； $n$ 为正整数).

试证: $x_{n}y_{n-1}-x_{n-1}y_{n}=4^{n-1}\sqrt{3}.$ 

证明:由于 $(1-\mathrm{i}\sqrt{3})^{n}=(2\mathrm{e}^{-\frac{\pi}{3}\mathrm{i}})^{n}=2^{n}(\cos\frac{n\pi}{3}-\mathrm{i}\sin\frac{n\pi}{3})$ ,

从而 $x_{n} = 2^{n}\cos \frac{n\pi}{3},y_{n} = -2^{n}\sin \frac{n\pi}{3},$ 

将 $x_{n}, y_{n}$ 代入 $x_{n}y_{n-1} - x_{n-1}y_{n}$ 化简即得.

【方法点击】第1题～3题主要是熟练运用复数的代数形式、三角形式、指数形式作相应的运算.

4. 设 $z = x + \mathrm{i}y$ ，试证：

$$
\frac {| x | + | y |}{\sqrt {2}} \leqslant | z | \leqslant | x | + | y |.
$$

证明:(证法一) 显然 $\left| z \right| = \left| x + iy \right| \leqslant \left| x \right| + \left| y \right|$ ,

故只需证 $|x| + |y| \leqslant \sqrt{2} |z|$ .

事实上，因为 $(|x| - |y|)^2 \geqslant 0$ ，即 $|x|^2 + |y|^2 \geqslant 2|xy|$ ，

所以， $|x|^2 + |y|^2 + 2|x||y| \leqslant 2(|x|^2 + |y|^2)$ ，

即 $(|x|+|y|)^{2}\leqslant2(|x|^{2}+|y|^{2})$ ,

故有 $|x| + |y| \leqslant \sqrt{2}\sqrt{|x|^2 + |y|^2} = \sqrt{2}|z|$ .

(证法二) $\frac{|x| + |y|}{\sqrt{2}} \leqslant |z|$ 

$$
\Leftrightarrow \frac {1}{2} (| x | + | y |) ^ {2} \leqslant | z | ^ {2} = x ^ {2} + y ^ {2}
$$

$$
\Leftrightarrow | x | ^ {2} + | y | ^ {2} + 2 | x | | y | \leqslant 2 (x ^ {2} + y ^ {2})
$$

$$
\Leftrightarrow (| x | - | y |) ^ {2} \geqslant 0.
$$

5. 设 $z_{1}$ 及 $z_{2}$ 是两个复数，试证： $|z_{1} - z_{2}| \geqslant ||z_{1}| - |z_{2}||$ 。

证明：利用公式 $|z_1 - z_2|^2 = |z_1|^2 + |z_2|^2 - 2\mathrm{Re}(z_1\bar{z}_2)$ 

及 $\operatorname{Re}(z_1\bar{z}_2)\leqslant |z_1\bar{z}_2| = |z_1||z_2|$ 

可推得 $|z_1-z_2|^2\ge |z_1|^2+|z_2|^2-2|z_1||z_2|=(|z_1|-|z_2|)^2$。

从而 $|z_1-z_2|\ge\big||z_1|-|z_2|\big|$。

6. 设 $a,b\in\mathbb R$，$|z|=1$ 且 $bz+a\ne0$，试证：$\left|\frac{az+b}{bz+a}\right|=1$。

证明：（证法一）应用公式 $|z|^2 = z\bar{z}$ 以及 $z + \bar{z} = 2\mathrm{Re}z$ ，化简左端平方即得证.

(证法二) 因为 $|z|=1$，所以 $z\bar z=1$。

从而 $|bz+a|=|z|\,|b+a\bar z|=|\overline{az+b}|=|az+b|$（$a,b$ 为实数），故商的模为 $1$。

7. 已知正方形 $z_{1}z_{2}z_{3}z_{4}$ 的相对顶点 $z_{1}(0, -1)$ 和 $z_{3}(2,5)$ , 求顶点 $z_{2}$ 和 $z_{4}$ 的坐标.

解: 如图 1-18 所示, 设 $z_{0}$ 为对角线 $z_{1}z_{3}$ 的中点,

则 $z_0 = \frac{z_1 + z_3}{2} = 1 + 2\mathrm{i}.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/de04b98b0dc9fc8cdc608cb88993d5ede656c951c99e8387bd632317b8222922.jpg)


分别左旋与右旋向量 $\overrightarrow{z_{0}z_{3}}$ 各 $\frac{\pi}{2}$ ，写成复数等式后，即可由

图1-18

此解得顶点 $z_{2}$ 的坐标为 $(4,1)$ ; 顶点 $z_{4}$ 的坐标为 $(-2,3)$ .

【方法点击】主要利用复数与向量的对应,以及复数所对应的向量的旋转.

8. 试证: 以 $z_{1}, z_{2}, z_{3}$ 为顶点的三角形和以 $w_{1}, w_{2}, w_{3}$ 为顶点的三角形同向相似的充要条件为

$$
\left| \begin{array}{c c c} z _ {1} & w _ {1} & 1 \\ z _ {2} & w _ {2} & 1 \\ z _ {3} & w _ {3} & 1 \end{array} \right| = 0.
$$

证明： $\triangle z_{1}z_{2}z_{3}$ 和 $\triangle w_{1}w_{2}w_{3}$ 同向相似的充要条件为

$$
\left\{ \begin{array}{l} \angle z _ {3} = \arg \left(\frac {z _ {2} - z _ {3}}{z _ {1} - z _ {3}}\right) = \arg \left(\frac {w _ {2} - w _ {3}}{w _ {1} - w _ {3}}\right) = \angle w _ {3}, \\ \frac {\mid z _ {2} - z _ {3} \mid}{\mid z _ {1} - z _ {3} \mid} = \frac {\mid w _ {2} - w _ {3} \mid}{\mid w _ {1} - w _ {3} \mid} \end{array} . \right.
$$

合并上述条件，即得 $\frac{z_{2}-z_{3}}{z_{1}-z_{3}}=\frac{w_{2}-w_{3}}{w_{1}-w_{3}}$ 

经过适当变形,即可得证.

9. 试证: 四个相异点 $z_{1}, z_{2}, z_{3}, z_{4}$ 共圆周或共直线的充要条件是

$\frac{z_{1}-z_{4}}{z_{1}-z_{2}}:\frac{z_{3}-z_{4}}{z_{3}-z_{2}}$ 为实数(如图 1-19).

## 第1章 复数与复变函数

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/fa1db0a1a4acc086616eeec38ac85827e269e5eaaf82b27aa4f41e872e1257fb.jpg)



(a)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/35444bdc00c76a1ba54550539515781d0d13a850f165923c1418030df6150f03.jpg)



(b)



图1-19


证明:(1) 设 $\frac{z_{1}-z_{4}}{z_{1}-z_{2}},\frac{z_{3}-z_{4}}{z_{3}-z_{2}}$ 中有一个为实数,则由教材例1.12知,

$\frac{z_1 - z_4}{z_1 - z_2}:\frac{z_3 - z_4}{z_3 - z_2}$ 为实数，是四相异点 $z_{1},z_{2},z_{3},z_{4}$ 共线的充要条件.

(2) 设 $\frac{z_1 - z_4}{z_1 - z_2}, \frac{z_3 - z_4}{z_3 - z_2}$ 都不是实数, 即 $z_1, z_3$ 都不在过点 $z_2, z_4$ 的直线上, 从而 $\alpha = \arg \frac{z_1 - z_4}{z_1 - z_2}$ 与 $\beta = \arg \frac{z_3 - z_4}{z_3 - z_2}$ 都不取 0 与 $\pi$ .

如果 $\frac{z_1 - z_4}{z_1 - z_2}:\frac{z_3 - z_4}{z_3 - z_2} >0$ ，则 $\alpha -\beta = 2k\pi (k$ 为一整数）.

此时 $z_{1}, z_{3}$ 必在过 $z_{2}, z_{4}$ 的直线的同侧（即 $z_{1}, z_{3}$ 同属以此直线为边界的同一半平面），且 $z_{1}, z_{2}, z_{3}, z_{4}$ 四点共圆周（图1-19(b)). 否则，如图(1-19(a)，由平面几何知识可见：

$$
\alpha - \beta = \alpha + (- \beta) = \pi ,
$$

这与 $\alpha-\beta=k(2\pi)$ 矛盾.

反之，亦真。

类似地, 如果 $\frac{z_1 - z_4}{z_1 - z_2} : \frac{z_3 - z_4}{z_3 - z_2} < 0$ , 则 $\alpha - \beta = (2k' + 1)\pi (k'$ 为一整数). 此时, $z_1, z_3$ 必在过 $z_2, z_4$ 的直线的异侧 (即 $z_1, z_3$ 分属以此直线为边界的两个半平面), 且 $z_2, z_2, z_3, z_4$ 四点共圆周 (图1-19(a)), 否则, 如图1-19(b), 可见 $\alpha - \beta = 0$ 这与 $\alpha - \beta = (2k' + 1)\pi$ 矛盾. 反之, 亦直

10. 试证:两向量 $\overrightarrow{Oz_{1}}(z_{1}=x_{1}+iy_{1})$ 与 $\overrightarrow{Oz_{2}}(z_{2}=x_{2}+iy_{2})$ 互相垂直的充要条件是 $z_{1}\bar{z}_{2}+\bar{z}_{1}z_{2}=0.$ 

证明:(证法一) 如图 1-20 所示,

$$
\begin{array}{r l} & {\overrightarrow {O z _ {1}} \perp \overrightarrow {O z _ {2}} \Rightarrow \arg z _ {1} - \arg z _ {2} = \pm \frac {\pi}{2}} \\ & {\Rightarrow \frac {z _ {1}}{z _ {2}} = \pm \left| \frac {z _ {1}}{z _ {2}} \right| \mathrm{i} ^ {\text {两端平方}} z _ {1} \bar {z} _ {2} + \bar {z} _ {1} z _ {2} = 0} \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/2c014bdd96c2ad6fce125a3ff7d4653f92e6692f9b744bdbc7d1e6f1cf680140.jpg)


反之亦然.

图1-20

(证法二)

$$
\begin{array}{r l} \overrightarrow {O z _ {1}} \perp \overrightarrow {O z _ {2}} & \Leftrightarrow | z _ {1} - z _ {2} | ^ {2} = | z _ {1} | ^ {2} + | z _ {2} | ^ {2} \\ & \Leftrightarrow \mathrm{Re} (z _ {1} \bar {z} _ {2}) = 0 \Leftrightarrow z _ {1} \bar {z} _ {2} + \bar {z} _ {1} z _ {2} = 0. \end{array}
$$

## 第1章 复数与复变函数

## 11. 试证: 方程

$$
\left| \frac {z - z _ {1}}{z - z _ {2}} \right| = k (0 <   k \neq 1, z _ {1} \neq z _ {2})
$$

表示 $z$ 平面上一个圆周，其圆心为 $z_0$ ，半径为 $\rho$ ，且

$$
z _ {0} = \frac {z _ {1} - k ^ {2} z _ {2}}{1 - k ^ {2}}, \rho = \frac {k | z _ {1} - z _ {2} |}{| 1 - k ^ {2} |}.
$$

证明: 因为 $\left|\frac{z-z_{1}}{z-z_{2}}\right|=k$ ，从而 $\left|\frac{z-z_{1}}{z-z_{2}}\right|^{2}=k^{2}$ .
因而 $\left(\frac{z-z_{1}}{z-z_{2}}\right)\left(\frac{\bar{z}-\bar{z}_{1}}{\bar{z}-\bar{z}_{2}}\right)=k^{2}$ 所以 $\left|z\right|^{2}-z_{1}\bar{z}-\bar{z}_{1}z+\left|z_{1}\right|^{2}=k^{2}\left(\left|z\right|^{2}-z_{2}\bar{z}-\bar{z}_{2}z+\left|z_{2}\right|^{2}\right)$ ,
即 $\left|z\right|^{2}(1-k^{2})-\bar{z}(z_{1}-k^{2}z_{2})-z(\bar{z}_{1}-k^{2}\bar{z}_{2})=k^{2}\left|z_{2}\right|^{2}-\left|z_{1}\right|^{2}$ 亦即 $\left|z\right|^{2}-\frac{\bar{z}(z_{1}-k^{2}z_{2})}{1-k^{2}}-\frac{z(\bar{z}_{1}-k^{2}\bar{z}_{2})}{1-k^{2}}+\frac{\left|z_{1}-k^{2}z_{2}\right|^{2}}{(1-k^{2})^{2}}$ $=\frac{k^{2}\left|z_{2}\right|^{2}-\left|z_{1}\right|^{2}}{1-k^{2}}+\frac{\left|z_{1}-k^{2}z_{2}\right|^{2}}{(1-k^{2})^{2}}$ 亦即 $\left(z-\frac{z_{1}-k^{2}z_{2}}{1-k^{2}}\right)\left(\bar{z}-\frac{\bar{z}_{1}-k^{2}\bar{z}_{2}}{1-k^{2}}\right)$ $=\frac{(1-k^{2})(k^{2}\mid z_{2}\mid^{2}-\mid z_{1}\mid^{2})+(z_{1}-k^{2}z_{2})(\bar{z}_{1}-k^{2}\bar{z}_{2})}{(1-k^{2})^{2}}$ 从而 $\left|z-\frac{z_{1}-k^{2}z_{2}}{1-k^{2}}\right|^{2}=\frac{k^{2}\left(\left|z_{2}\right|^{2}+\left|z_{1}\right|^{2}-z_{2}\bar{z}_{1}-z_{1}\bar{z}_{2}\right)}{(1-k^{2})^{2}}$ $=\frac{k^{2}\left|z_{1}-z_{2}\right|^{2}}{(1-k^{2})^{2}}$ 故 $\left|z-\frac{z_{1}-k^{2}z_{2}}{1-k^{2}}\right|=\frac{k\left|\begin{matrix}z_{1}-z_{2}\\ 1-k^{2}\end{matrix}\right|}{\left|\begin{matrix}1-k^{2}\\ 1-k^{2}\end{matrix}\right|}$ 这表示圆心在 $z_{0}=\frac{z_{1}-k^{2}z_{2}}{1-k^{2}}$ ，半径为 $\rho=\frac{k\left|\begin{matrix}z_{1}-z_{2}\\ 1-k^{2}\end{matrix}\right|}{(0<k\neq1,z_{1}\neq z_{2})}$ 的圆.

12. 试证

$$
\mathrm{Re} z > 0 \Leftrightarrow \left| \frac {1 - z}{1 + z} \right| <   1,
$$

并能从几何意义上来读本题.

证明： $\left|\frac{1 - z}{1 + z}\right| < 1\Leftrightarrow |1 - z| < |1 + z|\Leftrightarrow |1 - z|^2 < |1 + z|^2$ 

$$
\stackrel {\text {令} z = x + \mathrm{i} y} {\Longleftrightarrow} (1 - x) ^ {2} + y ^ {2} <   (1 + x) ^ {2} + y ^ {2} \Leftrightarrow x > 0 \Leftrightarrow \operatorname{Re} z > 0.
$$

几何意义:右半平面上的点到点(1,0)的距离小于到点(-1,0)的距离.

## 同步自测题及参考答案

## 同步自测题

1. 将下列复数化为三角形式、指数形式，并求出其辐角.

(1) $z = \frac{1}{2} (1 - \sqrt{3}\mathrm{i})$ (2) $\sqrt{z} = (\sqrt{2} -\mathrm{i})^3$ 

(3) $z = 1 + \sin \alpha +\mathrm{i}\cos \alpha , - \pi <  \alpha <  - \frac{\pi}{2}.$ 

2. $\left(\frac{1 + \sqrt{3}i}{1 - \sqrt{3}i}\right)^{10}$ 的值为

3. 方程 $z^{3} + 8 = 0$ 的所有根为 ____.

4. 若 $|\beta| < 1$ ，求证：

$$
\left| \frac {\alpha - \beta}{1 - \overline {{\alpha}} \beta} \right| \quad \left\{ \begin{array}{l l} = 1, & \text {当} | \alpha | = 1, \\ <   1, & \text {当} | \alpha | <   1, \\ > 1, & \text {当} | \alpha | > 1. \end{array} \right.
$$

5. 满足下列关系的点 $z$ 的轨迹是什么? 如果是区域, 是单连通还是多连通?

(1) $\operatorname{Im} z = 3$ ; 

(2) $|z+2|+|z-2|=5;$ 

(3) $0 < \arg \left(\frac{z - i}{z + i}\right) < \frac{\pi}{4}.$ 

6. 下列复数列是否有极限? 如果有, 请求出其极限.

$$
\frac {3 + 4 \mathrm{i}}{6}, \left(\frac {3 + 4 \mathrm{i}}{6}\right) ^ {2}, \dots , \left(\frac {3 + 4 \mathrm{i}}{6}\right) ^ {n}, \dots ; \tag {1}
$$

(2) 1, i, -1, -i, 1, i, -1, -i, …. 

7. 试证明: 如果 $f(z)$ 在 $z_{0}$ 连续, 那么 $\left|f(z)\right|$ 在 $z_{0}$ 也连续.

## 参考答案

1. 解：(1) $z = \cos\left(\frac{-\pi}{3}\right) + i \sin\left(\frac{-\pi}{3}\right) = e^{i\left(-\frac{\pi}{3}\right)}$ ,
Arg $z = -\frac{\pi}{3} + 2k\pi, k = 0, \pm 1, \pm 2, \cdots$ (2) $z = (\sqrt{2} - i)^{3}$ , $|z|=|\sqrt{2}-i|^{3}=3\sqrt{3}$ , $\arg(\sqrt{2}-i)^{3}=\arctan\frac{5}{\sqrt{2}}-\pi,$ 

$$
\begin{array}{r l} & {\therefore \mathrm{Arg} (\sqrt {2} - \mathrm{i}) ^ {3} = \arctan \frac {5}{\sqrt {2}} - \pi + 2 k \pi , k = 0, \pm 1, \pm 2, \dots ,} \\ & {z = (\sqrt {2} - \mathrm{i}) ^ {3} = 3 \sqrt {3} \mathrm{e} ^ {\mathrm{i} \left(\arctan \frac {5}{\sqrt {2}} - \pi\right)}} \\ & {= 3 \sqrt {3} \Big [ \cos \Big (\arctan \frac {5}{\sqrt {2}} - \pi \Big) + \mathrm{i} \sin \Big (\arctan \frac {5}{\sqrt {2}} - \pi \Big) \Big ].} \\ & {(3) z = 1 + \sin \alpha + \mathrm{i} \cos \alpha} \\ & {\qquad = 1 + \cos \Big (\frac {\pi}{2} - \alpha \Big) + \mathrm{i} \sin \Big (\frac {\pi}{2} - \alpha \Big)} \\ & {\qquad = 2 \cos^ {2} \Big (\frac {\pi}{4} - \frac {\alpha}{2} \Big) + \mathrm{i} 2 \cos \Big (\frac {\pi}{4} - \frac {\alpha}{2} \Big) \sin \Big (\frac {\pi}{4} - \frac {\alpha}{2} \Big)} \\ & {\qquad = 2 \cos \Big (\frac {\pi}{4} - \frac {\alpha}{2} \Big) \Big [ \cos \Big (\frac {\pi}{4} - \frac {\alpha}{2} \Big) + \mathrm{i} \sin \Big (\frac {\pi}{4} - \frac {\alpha}{2} \Big) \Big ],} \end{array}
$$

因为 $-\pi < \alpha < -\frac{\pi}{2}$ , 所以 $\frac{\pi}{2} < \frac{\pi}{4} - \frac{\alpha}{2} < \frac{3}{4}\pi$ ,

因此 $\cos \left(\frac{\pi}{4} -\frac{\alpha}{2}\right) <   0,$ 

所以 $|z| = -2\cos \left(\frac{\pi}{4} -\frac{\alpha}{2}\right)$ 

由于 $-\cos \left(\frac{\pi}{4} - \frac{\alpha}{2}\right) = \cos \left(\frac{5}{4}\pi - \frac{\alpha}{2}\right)$ , $-\sin \left(\frac{\pi}{4} - \frac{\alpha}{2}\right) = \sin \left(\frac{5}{4}\pi - \frac{\alpha}{2}\right)$ ,

从而 $z$ 的三角形式为：

$$
z = - 2 \cos \left(\frac {\pi}{4} - \frac {\alpha}{2}\right) \left[ \cos \left(\frac {5}{4} \pi - \frac {\alpha}{2}\right) + i \sin \left(\frac {5}{4} \pi - \frac {\alpha}{2}\right) \right],
$$

指数形式为：

$$
z = - 2 \cos \left(\frac {\pi}{4} - \frac {\alpha}{2}\right) \mathrm{e} ^ {i \left(\frac {5}{4} \pi - \frac {\alpha}{2}\right)},
$$

辐角为: $\operatorname{Arg} z = \frac{5}{4}\pi - \frac{\alpha}{2} + 2k\pi, k = 0, \pm 1, \cdots.$ 

2. $-\frac{1}{2} + \frac{\sqrt{3}}{2}\mathrm{i}$ . 

3. $1 + \sqrt{3}i, -2, 1 - \sqrt{3}i.$ 

4. 证明:(1) 当 $|\alpha| = 1$ 时, $\left|\frac{\alpha - \beta}{1 - \overline{\alpha}\beta}\right| = \left|\frac{\alpha - \beta}{\alpha\overline{\alpha} - \overline{\alpha}\beta}\right| = \frac{1}{|\overline{\alpha}|}\left|\frac{\alpha - \beta}{\alpha - \beta}\right| = 1.$ 

(2) 当 $|\alpha| < 1$ , $|\beta| < 1$ 时, 有 $\left|\frac{\alpha - \beta}{1 - \overline{\alpha}\beta}\right| < 1$ , 此时证明思路同课本第 18 页例 1.11 相同.

(3) 当 $\left|\alpha\right|>1,\left|\beta\right|<1$ 时, 思路也同(2)类似.

5. 解: (1) 满足条件的点 z 的轨迹是过点 $(0,3)$ 且平行于实轴的一条直线 (如图 1-21); 不是区域.

## 第1章 复数与复变函数

(2) 根据复数差的模的几何意义和椭圆的定义, 可知满足条件的点 $z$ 的轨迹是以 $(2,0), (-2,0)$ 为焦点, $\frac{5}{2}$ 为半长轴的椭圆; 不是区域.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/12d87a2109076b474275793e54928ad823905ec17ce713bea8b7d30b02c953ee.jpg)


(3) 因为 $\frac{z - \mathrm{i}}{z + \mathrm{i}} = \frac{x^2 + y^2 - 1}{x^2 + (y + 1)^2} + \mathrm{i}\frac{-2x}{x^2 + (y + 1)^2}$ ,

图1-21

又 $0 < \arg \left(\frac{z - \mathrm{i}}{z + \mathrm{i}}\right) < \frac{\pi}{4},$ 

所以 $\frac{x^2 + y^2 - 1}{x^2 + (y + 1)^2} > 0, \frac{-2x}{x^2 + (y + 1)^2} > 0,$ 

从而 $\left\{\begin{aligned}-2x&>0,\\ x^{2}+y^{2}&-1>0,\\ -2x&<x^{2}+y^{2}-1,\end{aligned}\right.$ 

所以 $\left\{\begin{aligned}x<0,\\ x^{2}+y^{2}>1,\\ (x+1)^{2}+y^{2}>2,\end{aligned}\right.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/23bbd19319e5316957cbe889ac51e7483b514524c2443f0a1ce2905fff10c54f.jpg)



图1-22


它表示在圆 $(x+1)^{2}+y^{2}=(\sqrt{2})^{2}$ 外且属于左半平面的所有点的集合；是单连通区域（如图1-22阴影所示）.

6. 解: (1) 有, 极限为 0; (2) 不存在.

7. 证明：(证法一) 由于 $f(z)$ 在 $z_0$ 连续，即

对 $\forall \varepsilon > 0, \exists \delta > 0$ ，当 $|z - z_0| < \delta$ 时，有 $|f(z) - f(z_0)| < \varepsilon$ 

从而 $\left|\left|f(z)\right|-\left|f(z_{0})\right|\right|\leqslant\left|f(z)-f(z_{0})\right|<\varepsilon,$ 

所以， $|f(z)|$ 在 $z_{0}$ 连续.

(证法二)

$$
\begin{array}{l}\lim _ {z \rightarrow z _ {0}} f (z) = \lim _ {\substack {x \rightarrow x _ {0}\\y \rightarrow y _ {0}}} \sqrt {[ u (x , y) ] ^ {2} + [ v (x , y) ] ^ {2}}\\= \sqrt {[ u (x _ {0} , y _ {0}) ] ^ {2} + [ v (x _ {0} , y _ {0}) ] ^ {2}} = | f (z _ {0}) |.\end{array}
$$

## 第2章 解析函数

# 本章知识结构及内容小结

【本章知识结构】

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/3922546621885b3dd9ee75f34c7cb9ef44349c69598bb4f644bfaae6c020991e.jpg)


## 【本章内容小结】

## 1. 解析函数的概念

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复变函数的导数的定义</td><td>设函数<eq>w=f(z)</eq>在点<eq>z_0</eq>的邻域内(或含<eq>z_0</eq>的区域<eq>D</eq>内)有定义,考虑比值<eq>\frac{\Delta w}{\Delta z}=\frac{f(z)-f(z_0)}{z-z_0}</eq><eq>=\frac{f(z_0+\Delta z)-f(z_0)}{\Delta z}(\Delta z\neq 0)</eq>,如果当<eq>z</eq>按任意方式趋于<eq>z_0</eq>时,即当<eq>\Delta z</eq>按任意方式趋于零时,比值<eq>\Delta w/\Delta z</eq>的极限都存在,且其值有限,则称此极限为函数<eq>f(z)</eq>在点<eq>z_0</eq>的导数,并记为<eq>f&#x27;(z_0)</eq>,即<eq>f&#x27;(z_0)=\lim_{\Delta z\to 0}\frac{\Delta w}{\Delta z}=\lim_{z\to z_0}\frac{f(z)-f(z_0)}{z-z_0}</eq>,这时也称函数<eq>f(z)</eq>在<eq>z_0</eq>点可导.</td><td>复变函数导数定义,形式上与实变函数导数定义一致,但要比实变函数情形要求严得多.</td></tr><tr><td>复变函数微分的定义</td><td>若函数<eq>w=f(z)</eq>在点<eq>z</eq>可导,则称<eq>f&#x27;(z)\Delta z</eq>为函数<eq>w=f(z)</eq>在点<eq>z</eq>的微分,记为<eq>dw</eq>或<eq>df(z)</eq>,此时也称<eq>f(z)</eq>在点<eq>z</eq>可微,即<eq>dw=f&#x27;(z)\Delta z</eq>.</td><td>I.函数<eq>f(z)</eq>在点<eq>z</eq>可导与<eq>f(z)</eq>在点<eq>z</eq>可微等价.II.函数<eq>f(z)</eq>在点<eq>z</eq>可微<eq>\Rightarrow f(z)</eq>在点<eq>z</eq>连续;反之不一定成立.在复变函数中,处处连续又处处不可微的函数随手可得.</td></tr><tr><td>解析函数概念</td><td>1.如果函数<eq>f(z)</eq>在区域<eq>D</eq>内每一点都可微,则称<eq>f(z)</eq>在区域<eq>D</eq>内可微.2.若函数<eq>w=f(z)</eq>在区域<eq>D</eq>内可微,则称<eq>f(z)</eq>为区域<eq>D</eq>内的解析函数(或全纯函数、正则函数).此时也称<eq>f(z)</eq>在区域<eq>D</eq>内解析.3.若<eq>f(z)</eq>在点<eq>z_0</eq>不解析,但在<eq>z_0</eq>的任一邻域内总有<eq>f(z)</eq>的解析点,则称<eq>z_0</eq>为<eq>f(z)</eq>的奇点.</td><td>I.<eq>f(z)</eq>在某点<eq>z_0</eq>解析,则表示<eq>f(z)</eq>在该点<eq>z_0</eq>的某一邻域内解析.因此,<eq>f(z)</eq>在点<eq>z_0</eq>解析与在<eq>z_0</eq>点可微有如下关系:<eq>f(z)</eq>在点<eq>z_0</eq>解析<eq>\Downarrow \uparrow</eq><eq>f(z)</eq>在点<eq>z_0</eq>可微II.<eq>f(z)</eq>在闭域<eq>\overline{D}</eq>上解析,则表示<eq>f(z)</eq>在包含<eq>\overline{D}</eq>的某个区域内解析.</td></tr></table>

## 第2章 解析函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>解析函数基本性质</td><td>与数学分析一样,解析函数也有如下基本性质:(1)若<eq>f_1(z),f_2(z)</eq>在区域D内解析,则其和,差,积,商(在商的情形,要求分母在D内不为零)也在D内解析,且<eq>[f_1(z)\pm f_2(z)]&#x27; = f&#x27;_1(z)\pm f&#x27;_2(z)</eq><eq>[f_1(z)\cdot f_2(z)]&#x27; = f&#x27;_1(z)f_2(z)+f_1(z)f&#x27;_2(z)</eq><eq>\left[\frac{f_1(z)}{f_2(z)}\right]&#x27;=\frac{f&#x27;_1(z)f_2(z)-f_1(z)f&#x27;_2(z)}{[f_2(z)]^2}</eq>(<eq>f_2(z)\neq 0</eq>)(2)(复合函数求导法则)设<eq>\xi=f(z)</eq>在区域D内解析,<eq>w=g(\xi)</eq>在区域G内解析,若<eq>\forall z\in D</eq>均有<eq>\xi=f(z)\in G</eq>,则<eq>w=g[f(\xi)]</eq>在D内解析,且<eq>\frac{\mathrm{d}g[f(z)]}{\mathrm{d}z}=\frac{\mathrm{d}g(\xi)}{\mathrm{d}\xi}\cdot\frac{\mathrm{d}f(z)}{\mathrm{d}z}</eq></td><td></td></tr></table>

## 2. 柯西—黎曼方程(简称 C.—R. 方程)

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>可微的必要条件</td><td>定理2.1设函数<eq>f(z) = u(x,y) + \mathrm{i}v(x,y)</eq>在区域D内有定义,且在D内一点<eq>z = x + \mathrm{i}y</eq>可微,则有(1)在点<eq>(x,y)</eq>处偏导数<eq>u_x, u_y, v_x, v_y</eq>都存在;(2)<eq>u(x,y), v(x,y)</eq>在点<eq>(x,y)</eq>满足C.-R.方程.</td><td>定理2.1的逆不成立.</td></tr><tr><td>可微的充要条件</td><td>定理2.2设<eq>f(z) = u(x,y) + \mathrm{i}v(x,y)</eq>在区域D内有定义,则<eq>f(z)</eq>在D内一点<eq>z = x + \mathrm{i}y</eq>可微(或在D内解析)的充要条件是:(1)<eq>u(x,y), v(x,y)</eq>在点<eq>(x,y)</eq>(或在D内)可微;(2)<eq>u(x,y), v(x,y)</eq>在点<eq>(x,y)</eq>(或在D内)满足C.-R.方程.当上述条件满足时,有<eq>f'(z) = \frac{\partial u}{\partial x} + \mathrm{i}\frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} - \mathrm{i}\frac{\partial u}{\partial y}</eq><eq>= \frac{\partial u}{\partial x} - \mathrm{i}\frac{\partial u}{\partial y} = \frac{\partial v}{\partial y} + \mathrm{i}\frac{\partial v}{\partial x}.</eq></td><td>定理2.2常用作涉及到有关抽象函数解析的证明.</td></tr><tr><td>可微的充分条件</td><td>推论2.3设函数<eq>f(z) = u(x,y) + \mathrm{i}v(x,y)</eq>在区域D内有定义,则<eq>f(z)</eq>在D内一点<eq>z = x + \mathrm{i}y</eq>可微(或在D内可微)的充分条件是:(1)<eq>u_x, u_y, v_x, v_y</eq>在点(x,y)处(或D内)连续;(2)<eq>u(x,y), v(x,y)</eq>在点(x,y)处(或D内)满足C.-R.方程.</td><td>常用推论2.3判断具体给出表达式函数可微性.</td></tr></table>

## 3. 初等解析函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>指数函数</td><td>1. 对于任意复数<eq>z = x + iy</eq>,则规定<eq>e^{z} = e^{x+iy} = e^{x} (\cos y + i \sin y)</eq>为复指数函数.2. 复指数函数<eq>e^{z}</eq>具有以下基本性质:(1)当<eq>z = x (y = 0, x</eq>为实数)时,则<eq>e^{z} = e^{x}</eq>即为通常的实指数函数;(2)<eq>|e^{z}| = e^{x} &gt; 0</eq>(故<eq>e^{z} \neq 0</eq>),<eq>\text{Arg } e^{z} = y + 2k\pi</eq>,<eq>k \in \mathbb{Z}</eq>,在<eq>z</eq>平面上<eq>e^{z} \neq 0</eq>;(3)<eq>e^{z}</eq>在平面上解析,且<eq>(e^{z})&#x27; = e^{z}</eq>;(4)加法定理成立,即<eq>e^{z_{1} + z_{2}} = e^{z_{1}} \cdot e^{z_{2}}</eq>;(5)<eq>e^{z}</eq>以<eq>2\pi i</eq>为基本周期,因为对任意整数<eq>k</eq>,<eq>e^{z + 2k\pi i} = e^{z} \cdot e^{2k\pi i} = e^{z}</eq>;(6)<eq>\lim_{z \to \infty} e^{z}</eq>不存在,即<eq>e^{\infty}</eq>无意义;(7)<eq>e^{z_{1}} = e^{z_{2}} \Leftrightarrow z_{1} = z_{2} + 2k\pi i \quad (k = 0, \pm 1, \cdots)</eq>.</td><td>数学分析中的微分中值定理不能直接推广到复平面上来.</td></tr><tr><td>三角函数</td><td>1. 规定<eq>\sin z = \frac{e^{iz} - e^{-iz}}{2i}</eq>,<eq>\cos z = \frac{e^{iz} + e^{-iz}}{2}</eq>为复数<eq>z</eq>的正弦函数和余弦函数.2. 正弦函数和余弦函数的性质:(1)当<eq>z</eq>为实数时,与通常的实正弦和余弦函数一致;(2)它们都在<eq>z</eq>平面上解析,且<eq>(\sin z)&#x27; = \cos z</eq>,<eq>(\cos z)&#x27; = -\sin z</eq>;(3)<eq>\sin z</eq>是奇函数,<eq>\cos z</eq>是偶函数,且通常的三角恒等式亦成立,如<eq>\sin^{2} z + \cos^{2} z = 1</eq>,</td><td></td></tr></table>

## 第2章 解析函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>三角函数</td><td><eq>\sin(z_1 + z_2) = \sin z_1 \cos z_2 + \cos z_1 \sin z_2,</eq><eq>\cos(z_1 + z_2) = \cos z_1 \cos z_2 - \sin z_1 \sin z_2,</eq>等等.(4) <eq>\sin z</eq> 及 <eq>\cos z</eq> 均以 <eq>2\pi</eq> 为基本周期;(5) <eq>\sin z</eq> 的零点 (即 <eq>\sin z = 0</eq> 的根) 为 <eq>z = n\pi</eq>(<eq>n = 0, \pm 1, \cdots</eq>);(6) 在复数域内不等式 <eq>|\sin z| \leqslant 1, |\cos z| \leqslant 1</eq> 不成立.3. 规定 <eq>\tan z = \frac{\sin z}{\cos z}, \cot z = \frac{\cos z}{\sin z},</eq><eq>\sec z = \frac{1}{\cos z}, \csc z = \frac{1}{\sin z},</eq>为复数 <eq>z</eq> 的正切、余切、正割、余割函数.这四个函数均在 <eq>z</eq> 平面上除分母为零的点外解析,且<eq>(\tan z)&#x27; = \sec^2 z, \quad (\cot z)&#x27; = -\csc^2 z,</eq><eq>(\sec z)&#x27; = \sec z \cdot \tan z, (\csc z)^2 = -\csc z \cdot \cot z.</eq>正切、余切的基本周期为 <eq>\pi</eq>,正割、余割的基本周期为 <eq>2\pi.</eq></td><td></td></tr></table>

## 4. 初等多值函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>根式函数</td><td>规定根式函数<eq>w = \sqrt[n]{z}</eq>为幂函数<eq>z = w^n</eq>的反函数(<eq>n \in \mathbb{N}^+, n \geqslant 2</eq>).(1)幂函数<eq>w = z^n (n \geqslant 2, n \in \mathbb{N})</eq>的单叶性区域,是顶点在原点<eq>z = 0</eq>,张度不超过<eq>\frac{2\pi}{n}</eq>的角形区域.(2)<eq>w = \sqrt[n]{z}</eq>的单值解析分支.<eq>w_k = (\sqrt[n]{z})_k = \sqrt[n]{r(z)} e^{i\frac{\theta(z) + 2k\pi}{n}}, (z \in G) \quad (k = 0, 1, 2, \cdots, n - 1)</eq>称为<eq>\sqrt[n]{z}</eq>的<eq>n</eq>个单值连续分支函数.(3)<eq>w = \sqrt[n]{z}</eq>的支点与支割线.<eq>\sqrt[n]{z}</eq>仅以<eq>z = 0</eq>及<eq>z = \infty</eq>为支点,联结支点的割线叫支割线.</td><td>I.支割线可以区分为两岸.每一单值分支在支割线上是不连续的,但可连续延拓到割线的两岸.II.支割线不唯一.支割线改变各单值分支的定义域,值域也随之改变.对<eq>w = \sqrt[n]{z}</eq>,当以负实轴为支割线时,当<eq>z = x &gt; 0</eq>时取正值的那个分支称为<eq>\sqrt[n]{z}</eq>的主值支.</td></tr></table>

## 第2章 解析函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>对数函数</td><td>1.规定对数函数是指数函数的反函数,即若<eq>e^{w} = z</eq>(<eq>z \neq 0, \infty</eq>)则复数<eq>w</eq>称为复数<eq>z</eq>的对数,记为<eq>w = \ln z</eq>.2.运算性质:(1)<eq>\ln z = \ln |z| + i\text{Arg } z</eq><eq>= \ln |z| + i\text{arg } z + i2k\pi</eq>,<eq>k = 0, \pm 1, \pm 2, \cdots</eq>;(2)<eq>\ln(z_1 \cdot z_2) = \ln z_1 + \ln z_2 (z_1, z_2 \neq 0, \infty)</eq>;(3)<eq>\ln\left(\frac{z_1}{z_2}\right) = \ln z_1 - \ln z_2</eq>;(4)通常把<eq>\ln z = \ln |z| + i\text{arg } z</eq>称为对数函数主值支.<eq>w = \ln z</eq>以<eq>z = 0</eq>与<eq>z = \infty</eq>为支点,连接0与<eq>\infty</eq>任一(广义)简单曲线可作为其支割线.</td><td>一个复数<eq>z (z \neq 0, \infty)</eq>的对数仍是复数,它可以取无穷多个值,任二相异值之差为<eq>2\pi i</eq>的一个整数倍.</td></tr><tr><td>一般幂函数与一般指数函数</td><td><eq>w = z^a = e^{a\ln z} (z \neq 0, \infty)</eq>为一般的幂函数.一般地说,它是多值函数,并以<eq>z = 0, \infty</eq>为支点.又称<eq>w = a^z</eq>记<eq>e^{z\ln a}</eq>为一般的指数函数,它是无穷多个独立的单值函数.</td><td></td></tr><tr><td>具有有限个支点的情形</td><td>讨论函数<eq>w = f(z) = \sqrt[n]{P(z)}</eq>的支点,其中<eq>P(z)</eq>为任意的N次多项式<eq>P(z) = A(z - a_1)^{\alpha_1} \cdots (z - a_m)^{a_m}, a_1, \cdots, a_m</eq>是<eq>P(z)</eq>的一切相异零点.<eq>\alpha_1, \alpha_2, \cdots, \alpha_m</eq>分别是它们的重数,合于<eq>\alpha_1 + \cdots + \alpha_m = N</eq>有以下结论:(1)<eq>f(z)</eq>的可能支点为<eq>a_1, \cdots, a_m</eq>和<eq>\infty</eq>.(2)当且仅当<eq>n</eq>不能整除<eq>\alpha_i</eq>时,<eq>a_i</eq>是<eq>\sqrt[n]{P(z)}</eq>的支点.(3)当且仅当<eq>n</eq>不能整除<eq>N</eq>时,<eq>\infty</eq>是<eq>\sqrt[n]{P(z)}</eq>的支点.(4)如果<eq>n</eq>能整除<eq>\alpha_1, \alpha_2, \cdots, \alpha_m</eq>中若干个之和,则<eq>a_1, a_2, \cdots, a_m</eq>中对应的那几个就可以联结成割线抱成团,即变点<eq>z</eq>沿只包含它们在其内部的简单闭曲线转一整周后,函数值不变.</td><td></td></tr></table>

## 第2章 解析函数

## 5. 重点、难点与考点

<table><tr><td>重点</td><td>函数可微、解析性的判定及常见初等解析函数性质.</td></tr><tr><td>难点</td><td>初等多值函数支点及相关计算.</td></tr><tr><td>考点</td><td>函数可微、解析性的判定,常见初等解析函数性质.</td></tr></table>

## 经典例题解析

基本题型 I: 判断函数的可微性及解析性

例 1 判断下列函数的可微性和解析性, 若可微并求出其导数.

(1) $f(z)=(z-1)^{5}$ ; 

(2) $f(z)=(x^{2}-y^{2}-x)+\mathrm{i}(2xy-y^{2})$ ; 

(3) $f(z) = \operatorname{Im} z.$ 

【思路探索】 判断函数可微性常用方法:①定义;②找到实部,虚部,借助于推论2.3;③可导函数的性质,可结合题目特点,恰当选择.

解:(1) 因为 $(z-1)$ 在 z 平面上处处解析,由可导函数运算法则,知 $f(z)=(z-1)^{5}$ 在 z 平面上处处解析,且 $f'(z)=5(z-1)^{4}$ .

(2) 因为 $u(x,y)=(x^{2}-y^{2}-x)$ , $v(x,y)=2xy-y^{2}$ ,

所以 $u_{x}=2x-1,u_{y}=-2y,v_{x}=2y,v_{y}=2x-2y$ 

此四个偏导数在 $C$ 上连续，又当且仅当 $y = \frac{1}{2}$ 时，C.-R.方程成立，故 $f(z)$ 仅在直线 $y = \frac{1}{2}$ 上可导，由于直线无平面内点，再由解析的定义知， $f(z)$ 在直线 $y = \frac{1}{2}$ 上点点不解析，从而 $f(z)$ 在 $C$ 上处处不解析.

又在 $y = \frac{1}{2}$ 上

$$
\begin{array}{r l} f ^ {\prime} (z) \mid_ {y = \frac {1}{2}} & = (u _ {x} + \mathrm{i} v _ {x}) \mid_ {y = \frac {1}{2}} = (2 x - 1 + 2 y \mathrm{i}) \mid_ {y = \frac {1}{2}} \\ & = 2 x - 1 + \mathrm{i}. \end{array}
$$

$$
\begin{array}{r l} \frac {\Delta w}{\Delta z} & = \frac {f (z + \Delta z) - f (z)}{\Delta z} = \frac {\mathrm{Im} (z + \Delta z) - \mathrm{Im} z}{\Delta z} = \frac {\mathrm{Im} \Delta z}{\Delta z} \\ & = \frac {\mathrm{Im} (\Delta x + \mathrm{i} \Delta y)}{\Delta x + \mathrm{i} \Delta y} = \frac {\Delta y}{\Delta x + \mathrm{i} \Delta y}, \end{array}
$$

当 $\Delta z$ 沿平行于实轴方向（ $\Delta y = 0, \Delta x \to 0$ ）趋向于零时，

$$
\lim _ {\Delta z \to 0} \frac {\Delta w}{\Delta z} = \lim _ {\Delta y = 0 \atop \Delta x \to 0} \frac {\Delta y}{\Delta x + \mathrm{i} \Delta y} = \lim _ {\Delta x \to 0} \frac {0}{\Delta x} = 0,
$$

当 $\Delta z$ 沿平行于虚轴方向 ( $\Delta x = 0, \Delta y \rightarrow 0$ ) 趋向于零时，

$$
\lim _ {\Delta z \to 0} \frac {\Delta w}{\Delta z} = \lim _ {\Delta x = 0 \atop \Delta y \to 0} \frac {\Delta y}{\Delta x + \mathrm{i} \Delta y} = \lim _ {\Delta y \to 0} \frac {\Delta y}{\mathrm{i} \Delta y} = - \mathrm{i},
$$

因此 $\lim_{\Delta z\to 0}\frac{\Delta w}{\Delta z}$ 不存在.

所以 $f(z)=\operatorname{Im}z$ 在复平面上处处不可导, 自然也处处不解析.

基本题型Ⅱ:C.-R.方程的灵活运用

例2 若函数 $f(z)$ 在区域 $D$ 内解析, 且满足下列条件之一, 试证 $f(z)$ 必为常数.

(1) $\overline{f(z)}$ 在 $D$ 内解析；

(2) $v=u^{2}$ . 

【思路探索】分别由题设条件及C.-R.方程得:在D内 $u_{x}=u_{y}=v_{x}=v_{y}=0$ ，从而u,v在D内为常数.

证明:不妨设 $f(z)=u+iv$ ,

(1) 因为 $f(z)$ 在 D 内解析, 所以满足 C. -R. 方程

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x},
$$

又 $\overline{f(z)} = u - \mathrm{i}v$ 在 $D$ 内解析，也满足C.-R.方程

$$
\frac {\partial u}{\partial x} = \frac {\partial (- v)}{\partial y}, \frac {\partial u}{\partial y} = - \frac {\partial (- v)}{\partial x},
$$

从而应有 $\frac{\partial u}{\partial x} = \frac{\partial u}{\partial y} = \frac{\partial v}{\partial x} = \frac{\partial v}{\partial y} = 0$ 恒成立，故在 $D$ 中 $u, v$ 为常数，从而 $f(z)$ 为常数.

(2) (证法一) 因为 $f(z)$ 在 $D$ 内解析, 且有 $f(z) = u + \mathrm{i}u^2$ , 由 C. - R. 方程, 有

$$
\left\{ \begin{array}{l} \frac {\partial u}{\partial x} = 2 u \frac {\partial u}{\partial y}, \\ \frac {\partial u}{\partial y} = - 2 u \frac {\partial u}{\partial x}, \end{array} \right.
$$

则可推出 $\frac{\partial u}{\partial x} = \frac{\partial u}{\partial y} = 0$ ，即 $u$ 为常数，从而 $v$ 也为常数

故 $f(z)$ 必为 $D$ 中常数.

(证法二) 若 u 为常数, 则从 $v = u^{2}$ 知 v 也为常数, 从而 $f(z)$ 为常数.

若 u 不为常数，则 u, v 均不为常数，这时 $u_{x}$ 与 $u_{y}, v_{x}$ 与 $v_{y}$ 不同时恒等于零.
从 $v = u^{2}$ 知 $u^{2} - v = 0$ ,

两边分别对 x, y 求偏导数, 联立方程组得

$$
\left\{ \begin{array}{l} 2 u u _ {x} - v _ {x} = 0 \\ 2 u u _ {y} - v _ {y} = 0 \end{array} \right.\tag{①}
$$

而由 C.-R. 方程, 在 D 内

$$
u _ {x} = v _ {y}, u _ {y} = - v _ {x},\tag{②}
$$

## 第2章 解析函数

将 ② 代入 ①, 在 D 内有 $u_{x}^{2} + u_{y}^{2} = 0$ ,

$$
v _ {x} ^ {2} + v _ {y} ^ {2} = 0,
$$

从而在 $D$ 内有 $u_{x} = u_{y} = v_{x} = v_{y} = 0$ ，这与前面结论矛盾，由此证明 $f(z)$ 在 $D$ 内必为常数.

## 本章教材习题全解

## (一)

1. 设连续曲线 $C: z = z(t), t \in [\alpha, \beta]$ , 有

$$
z ^ {\prime} (t _ {0}) \neq 0 \quad (t _ {0} \in [ \alpha , \beta ]),
$$

则(试证)曲线 C 在点 $z(t_{0})$ 有切线.

证明： $\exists \delta > 0$ ，使对 $\forall t_1 \in (t_0 - \delta, t_0 + \delta) \setminus \{t_0\}$ ，有 $z(t_1) \neq z(t_0)$ ，即 $C$ 在 $z(t_0)$ 的对应去心邻域内无重点，即能够联结割线 $\overrightarrow{z(t_0)z(t_1)}$ ，否则就存在数列 $\{t_{1n}\} \to t_0$ ，使得 $z(t_{1n}) = z(t_0)$ ，于是有

$$
z ^ {\prime} (t _ {0}) = \lim _ {t _ {1 n} \to t _ {0}} \frac {z (t _ {1 n}) - z (t _ {0})}{t _ {1 n} - t _ {0}} = 0,
$$

这与假设 $z^{\prime}(t_0)\neq 0$ 矛盾.

$$
t _ {1} \in (t _ {0}, t _ {0} + \delta) \Rightarrow t _ {1} > t _ {0},
$$

因为 $\arg \frac{z(t_1) - z(t_0)}{t_1 - t_0} = \arg [z(t_1) - z(t_0)]$ 

所以 $\lim_{t_{1}\to t_{0}}\arg\left[z(t_{1})-z(t_{0})\right]$ （过 $z(t_{0})$ 割线 $\overrightarrow{z(t_{0})z(t_{1})}$ 倾角的极限） $=\lim_{t_{1}\to t_{0}}\arg\frac{z(t_{1})-z(t_{0})}{t_{1}-t_{0}}$ $=\arg\left[\lim_{t_{1}\to t_{0}}\frac{z(t_{1})-z(t_{0})}{t_{1}-t_{0}}\right]$ $=\arg z^{\prime}(t_{0})$ 

因此，割线确实有极限位置，即曲线 C 在点 $z(t_{0})$ 的切线存在，其倾角为 $\arg z'(t_{0})$ .

【方法点击】 $z(t_0)$ 的某去心邻域内能聚结割线 $\overline{z(t_0)z(t_1)}$ ，则此割线的极限位置就是切线.

2. 洛必达(L'Hospital)法则 若 $f(z)$ 及 $g(z)$ 在点 $z_{0}$ 解析,且

$$
f (z _ {0}) = g (z _ {0}) = 0, g ^ {\prime} (z _ {0}) \neq 0,
$$

则(试证)

$$
\lim _ {z \rightarrow z _ {0}} \frac {f (z)}{g (z)} = \frac {f ^ {\prime} \left(z _ {0}\right)}{g ^ {\prime} \left(z _ {0}\right)}.
$$

证明：因为 $f(z)$ 及 $g(z)$ 在 $z_0$ 点解析，则 $f'(z_0)$ 及 $g'(z_0)$ 存在.

所以 $\lim_{z\to z_0}\frac{f(z)}{g(z)} = \lim_{z\to z_0}\frac{f(z) - f(z_0)}{g(z) - g(z_0)}$ $= \lim_{z\to z_0}\frac{\frac{f(z) - f(z_0)}{z - z_0}}{\frac{g(z) - g(z_0)}{z - z_0}} = \frac{f'(z_0)}{g'(z_0)}$ 

3. 设 $f(z) = \left\{ \begin{array}{l l} \frac{x^3 - y^3 + \mathrm{i}(x^3 + y^3)}{x^2 + y^2}, & z \neq 0, \\ 0, & z = 0, \end{array} \right.$ 

试证 $f(z)$ 在原点满足C.-R.方程，但却不可微

证明:(1) 先让 $f(z)$ 在原点满足 C.-R. 方程

(方法一) 考虑极限 $\lim_{z\to0}\frac{f(z)-f(0)}{z}$ ,

由教材第 52,53 页(2.5) 及(2.6),有

当 $z$ 沿虚轴趋向于0时的极限为

$$
- \mathrm{i} u _ {y} + v _ {y} = \lim_ {\substack {y \rightarrow 0\\x = 0}} \frac {f (z) - f (0)}{z} = \lim_ {y \rightarrow 0} \frac {- y ^ {3} (1 - \mathrm{i})}{\mathrm{i} y ^ {3}} = 1 + \mathrm{i};
$$

当 $z$ 沿实轴趋向于0时的极限为

$$
u _ {x} + \mathrm{i} v _ {x} = \lim _ {\substack {y = 0\\x \rightarrow 0}} \frac {f (z) - f (0)}{z} = \lim _ {x \rightarrow 0} \frac {x ^ {3} (1 + \mathrm{i})}{x ^ {3}} = 1 + \mathrm{i}.
$$

所以在原点满足 C. - R. 方程.

(方法二) $u_{x}(0,0)=\lim_{x\to0}\frac{u(x,0)-u(0,0)}{x}=1,$ 

同理可求得

$$
u _ {y} (0, 0) = - 1, v _ {x} (0, 0) = 1, v _ {y} (0, 0) = 1,
$$

所以在原点满足 C. - R. 方程.

(2) 再证 $f(z)$ 在原点不可微

当 z 沿直线 $y = mx (m \neq 0) \rightarrow 0$ 时，

$$
\begin{aligned} & \lim_{z\to 0}\frac{f(z) - f(0)}{z}\\ & = \lim_{\substack{x\to 0\\ y = mx}}\frac{\frac{x^{3} - m^{3}x^{3} + \mathrm{i}(x^{3} + m^{3}x^{3})}{x^{2} + m^{2}x^{2}}}{\mathrm{i}mx}\\ & = \lim_{x\to 0}\frac{x^{3}[1 - m^{3} + \mathrm{i}(1 + m^{3})]}{x^{3}[(1 + m^{2})]\mathrm{i}m} = \frac{1 - m^{3} + \mathrm{i}(1 + m^{3})}{(1 + m^{2})\mathrm{i}m}, \end{aligned}
$$

其极限值随 m 而变，

所以 $\lim_{z\to 0}\frac{f(z) - f(0)}{z}$ 不存在，从而函数 $f(z)$ 在 $z = 0$ 不可导.

【方法点击】 判断分段函数在分段点 $z_0$ 的可微（导）性，只能借助于定义，来判断极限 $\lim_{z\to z_0}\frac{f(z) - f(z_0)}{z - z_0}$ 的存在性.

4. 试证下列函数在 $z$ 平面上任何点都不解析：

(1) $|z|$ ; (2) $x + y$ ; (3) $\operatorname{Re} z$ ; (4) $\frac{1}{z}$ . 

证明：(1) 当 $z \neq 0$ 时，即 $x, y$ 至少有一个不等于0时，或有 $u_x \neq v_y$ ，或有 $u_y \neq -v_x$ 故 $|z|$ 至多在原点可微.

(2) 在 C 上处处不满足 C. - R. 方程.

(3) 同(2).

(4) $\frac{1}{\overline{z}} = \frac{z}{\overline{z} z} = \frac{x + \mathrm{i}y}{x^2 + y^2}$ 除原点外，C. - R. 方程处处不成立.

【方法点击】由于孤立的可微点不是解析点,故只须证明各函数除个别点外处处不满足解析的必要条件:C. - R. 方程.

5. 试判断下列函数的可微性和解析性：
(1) $f(z) = xy^{2} + ix^{2}y;$ (2) $f(z) = x^{2} + iy^{2};$ (3) $f(z) = 2x^{3} + 3iy^{3};$ (4) $f(z) = x^{3} - 3xy^{2} + i(3x^{2}y - y^{3}).$ 

解：(1) $u(x,y) = xy^2, v(x,y) = x^2y,$ 

此时仅当 x = y = 0 时, 有

$$
u _ {x} = y ^ {2} = v _ {y} = x ^ {2}, u _ {y} = 2 x y = - v _ {x} = - 2 x y,
$$

且这四个偏导数在原点连续，故 $f(z)$ 只在原点可微.

并且 $f^{\prime}(0) = (u_{x} + \mathrm{i}v_{x})\mid_{(0,0)} = (x^{2} + \mathrm{i}2xy)\mid_{(0,0)} = 0.$ 

(2) $u(x,y) = x^{2},v(x,y) = y^{2}$ ，此时仅在直线 $y = x$ 上有

$$
u _ {x} = 2 x = v _ {y} = 2 y, u _ {y} = 0 = - v _ {x} = 0,
$$

且这四个偏导数在直线 y = x 上连续，故 $f(z)$ 在直线 y = x 上可微，但不解析.
(3) $u(x, y) = 2x^{3}, v(x, y) = 3y^{3}$ ,

$$
u _ {x} = 6 x ^ {2} = v _ {y} = 9 y ^ {2}, u _ {y} = 0 = - v _ {x} = 0,
$$

故只在曲线 $\frac{y^2}{\frac{1}{3}} -\frac{x^2}{\frac{1}{2}} = 0$ 上可微，但不解析.

(4) $u(x,y) = x^3 - 3xy^2, v(x,y) = 3x^2y - y^3$ ，在全平面上有 $\dot{u}_x = 3x^2 - 3y^2 = v_y = 3x^2 - 3y^2,$ $u_y = -6xy = -v_x = -6xy.$ 

且在全平面上这四个偏导数连续,故可微且解析.

【方法点击】如只在孤立点或仅在直线上可微,则均未形成由可微点构成的圆邻域,故都在其上不解析,利用教材中推论2.3考查可微性,然后应用解析的定义.

6. 若函数 $f(z)$ 在区域 $D$ 内解析, 且满足下列条件之一, 试证 $f(z)$ 在 $D$ 内必为常数.

(1) 在 D 内 $f'(z) = 0$ ; (2) $\overline{f(z)}$ 在 D 内解析;

(3) $|f(z)|$ 在 $D$ 内为常数； (4) $\operatorname{Re} f(z)$ 或 $\operatorname{Im} f(z)$ 在 $D$ 内为常数.

证明：设 $f(z) = u(x,y) + \mathrm{i}v(x,y)$ 

(1) $\forall z = x + \mathrm{i}y\in D,0 = f'(z) = u_x + \mathrm{i}v_x\xrightarrow{\text{C. - R. 方程}} v_y = -\mathrm{i}u_y$ 可得

$u_{x}=u_{y}=v_{x}=v_{y}=0$ ，最后由数学分析中二元实函数的结论可得证.

(2) 若 $\overline{f(z)}=(x,y)-\mathrm{i}v(x,y)$ 解析, 由 C.-R. 方程很容易得到 $u_{x}=u_{y}=v_{x}=v_{y}=0$ , 从而 $u(x,y), v(x,y)$ 在 D 内为常数, 故 $f(z)$ 亦为常数.

(3) 若 $\left|f(z)\right|\equiv C=0$ ，则显然 $f(z)\equiv0$ .

若 $|f(z)| \equiv C \neq 0$ , 有 $f(z) \neq 0$ .

(方法一) 由 $\overline{f(z)} \cdot f(z) \equiv C^2$ ，可推得 $\overline{f(z)} \equiv \frac{C^2}{f(z)}$ 也是解析函数，

则利用(2)可知 $f(z)$ 在 D 内为常数.

(方法二) $u^{2}+v^{2}=C^{2}\neq0$ ,分别对x,y微分,再应用C.-R.方程,讨论解二元一次齐次方程组,即得在D内 $u_{x}=v_{y}=u_{y}=v_{x}=0$ .

(4) 若 $u(x, y) \equiv C$ , 则 $u_x = u_y \equiv 0$ , 由 C. -R. 方程, 得 $v_x = -u_y \equiv 0, u_x = v_y \equiv 0$ .

因此 $u(x,y)\equiv C_1,v(x,y)\equiv C_2,f(z) = C_1 + \mathrm{i}C_2$ 为常数.

若 $\operatorname{Im} f(z)$ 在 $D$ 内为常数，同上可得.

7. 如果 $f(z)$ 在区域 D 内解析, 试证 $\overline{\mathrm{i}f(z)}$ 在区域 D 内也解析.

证明: 设 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ ，则

$$
\mathrm{i} \overline {{f (z)}} = \overline {{\mathrm{i} (u (x , y) - \mathrm{i} v (x , y))}} = v (x, y) - \mathrm{i} u (x, y)
$$

又因为 $f(z)$ 解析，故 $u_{x} = v_{y}, u_{y} = -v_{x}$ .

若要使 $\mathrm{i}\overline{f(z)}$ 解析，只需 $v_{x} = (-u)_{y} = -u_{y}, v_{y} = -(-u)_{x} = u_{x}$ .

这显然可以成立,因此 $\overline{\mathrm{i}f(z)}$ 在区域D内解析.

8. 试证下列函数在 z 平面上解析, 并分别求出其导函数.

(1) $f(z) = x^{3} + 3x^{2}yi - 3xy^{2} - y^{3}i;$ 

(2) $f(z) = \mathrm{e}^{x}(x\cos y - y\sin y) + \mathrm{i}\mathrm{e}^{x}(y\cos y + x\sin y);$ 

(3) $f(z) = \sin x \cdot \cosh y + i \cos x \cdot \sinh y;$ 

(4) $f(z)=\cos x\cdot\cosh y-i\sin x\cdot\sinh y.$ 

证明:(1)由 $u(x,y)=x^{3}-3xy^{2},v(x,y)=3x^{2}y-y^{3}$ ，则

$$
u _ {x} = 3 x ^ {2} - 3 y ^ {2}, u _ {y} = - 6 x y, v _ {x} = 6 x y, v _ {y} = 3 x ^ {2} - 3 y ^ {2},
$$

故 $u_x, u_y, v_x, v_y$ 在 $z$ 平面上连续，且满足 C. - R. 方程

$$
u _ {x} = v _ {y}, u _ {y} = - v _ {x}.
$$

所以 $f(z)$ 在 $z$ 平面上解析，且

$$
f (z) = u _ {x} + \mathrm{i} v _ {x} = \left(3 x ^ {2} - 3 y ^ {2}\right) + \mathrm{i} 6 x y = 3 z ^ {2}.
$$

(2) 因为 $u(x, y) = \mathrm{e}^{x}(x\cos y - y\sin y), v(x, y) = \mathrm{e}^{x}(y\cos y + x\sin y)$ ，则 $u_{x} = \mathrm{e}^{x}(x\cos y - y\sin y + \cos y), u_{y} = \mathrm{e}^{x}(-x\sin y - y\cos y - \sin y)$ $v_{x} = \mathrm{e}^{x}(y\cos y + x\sin y + \sin y), v_{y} = \mathrm{e}^{x}(\cos y - y\sin y + x\cos y)$ 

故 $u_{x}, u_{y}, v_{x}, v_{y}$ 在 $z$ 平面上连续，且满足C.-R.方程

$$
u _ {x} = v _ {y}, u _ {y} = - v _ {x}.
$$

所以 $f(z)$ 在 $z$ 平面上解析，且有

$$
f ^ {\prime} (z) = u _ {x} + \mathrm{i} v _ {x}
$$

$$
\begin{array}{l} = \mathrm{e} ^ {x} (x \cos y - y \sin y + \cos y) + \mathrm{ie} ^ {x} (y \cos y + x \sin y + \sin y) \\ = \mathrm{e} ^ {x} [ x (\cos y + \mathrm{i} \sin y) + \mathrm{i} y (\cos y + \mathrm{i} \sin y) + (\cos y + \mathrm{i} \sin y) ] \\ = \mathrm{e} ^ {x} \cdot \mathrm{e} ^ {\mathrm{i} y} (x + \mathrm{i} y + 1) \\ = \mathrm{e} ^ {z} (z + 1). \end{array}
$$

(3) 因为 $u(x, y) = \sin x \cosh y, v(x, y) = \cos x \sinh y$ , 则 $u_x = \cos x \cosh y, v_x = -\sin x \sinh y, u_y = \sin x \sinh y, v_y = \cos x \cosh y$ 故 $u_x, v_x, u_y, v_y$ 在 $z$ 平面上连续, 且满足 C. - R. 方程

$$
u _ {x} = v _ {y}, u _ {y} = - v _ {x}
$$

所以， $f(z)$ 在 $z$ 平面上解析，且

$$
\begin{array}{r l} f ^ {\prime} (z) & = u _ {x} + \mathrm{i} v _ {x} \\ & = \cos x \cosh y - \mathrm{i} \sin x \sinh y \\ & = \cos x \cdot \frac {\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}}{2} - \mathrm{i} \sin x \cdot \frac {\mathrm{e} ^ {y} - \mathrm{e} ^ {- y}}{2} \\ & = \frac {1}{2} [ \mathrm{e} ^ {y} (\cos x - \mathrm{i} \sin x) + \mathrm{e} ^ {- y} (\cos x + \mathrm{i} \sin x) ] \\ & = \frac {1}{2} (\mathrm{e} ^ {y - \mathrm{i} x} + \mathrm{e} ^ {\mathrm{i} x - y}) = \frac {1}{2} (\mathrm{e} ^ {- \mathrm{i} z} + \mathrm{e} ^ {\mathrm{i} z}) = \cos z. \end{array}
$$

(4) 因为 $u(x,y)=\cos x\cosh y, v(x,y)=-\sin x\sinh y$ ，则 $u_{x}=-\sin x\cosh y,u_{y}=\cos x\sinh y,$ $v_{x}=-\cos x\sinh y,v_{y}=-\sin x\cosh y.$ 

故 $u_{x}, u_{y}, v_{x}, v_{y}$ 在 $z$ 平面上连续，且满足C.-R.方程

$$
u _ {x} = v _ {y}, u _ {y} = - v _ {x}
$$

所以， $f(z)$ 在 $\pmb{z}$ 平面上解析，且

$$
\begin{array}{r l} f ^ {\prime} (z) & = u _ {x} + \mathrm{i} v _ {x} = - \sin x \cosh y - \mathrm{i} \cos x \sinh y \\ & = - \mathrm{i} \left[ - \mathrm{i} \sin x \cdot \frac {\mathrm{e} ^ {y} + \mathrm{e} ^ {- y}}{2} + \cos x \cdot \frac {\mathrm{e} ^ {y} - \mathrm{e} ^ {- y}}{2} \right] \\ & = \frac {1}{2 \mathrm{i}} \left[ \mathrm{e} ^ {- \mathrm{i} x + y} - \mathrm{e} ^ {\mathrm{i} x - y} \right] = \frac {1}{2 \mathrm{i}} (\mathrm{e} ^ {- \mathrm{i} z} - \mathrm{e} ^ {\mathrm{i} z}) = - \sin z. \end{array}
$$

9. 试证下面的定理：

设 $f(z)=u(r,\theta)+\mathrm{i}v(r,\theta),z=re^{\mathrm{i}\theta},$ 

若 $u(r,\theta),v(r,\theta)$ 在点 $(r,\theta)$ 是可微的，且满足极坐标的C.-R.方程：

$$
\frac {\partial u}{\partial r} = \frac {1}{r} \frac {\partial v}{\partial \theta}, \frac {\partial v}{\partial r} = - \frac {1}{r} \frac {\partial u}{\partial \theta} (r > 0),
$$

则 $f(z)$ 在点 $z$ 是可微的，并且

$$
\begin{array}{r l} f ^ {\prime} (z) & = (\cos \theta - \mathrm{i} \sin \theta) \left(\frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r}\right) \\ & = \frac {r}{z} \left(\frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r}\right). \end{array}
$$

注:这里要适当割破 z 平面(如沿负实轴割破),否则 $\theta(z)$ 就不是单值的.
证明:由题设条件可知:

(1) 二元函数 $u(x, y), v(x, y)$ 在点 $(x, y)$ 可微；

(2) $u(x,y),v(x,y)$ 在点 $(x,y)$ 满足C.-R.方程：

$$
u _ {x} = v _ {y}, u _ {y} = - v _ {x}.
$$

又因为 $\left\{ \begin{array}{l}x = r\cos \theta ,\\ y = r\sin \theta , \end{array} \right.$ 

① 

在全平面,从而在点 $(r,\theta)$ 附近有一阶连续偏导数,且

$$
\frac {\partial (x , y)}{\partial (r , \theta)} \Big | _ {(r, \theta)} = \left| \begin{array}{c c} {\cos \theta} & {- r \sin \theta} \\ {\sin \theta} & {r \cos \theta} \end{array} \right| = r \neq 0 \quad (\text {因为} r > 0),
$$

故由数学分析中的反函数存在定理知,在相应点 $(x,y)$ 附近,函数组①存在唯一具有一阶连续偏导的反函数组

$$
\left\{ \begin{array}{l} r = r (x, y), \\ \theta = \theta (x, y), \end{array} \right.
$$

所以, $r(x,y),\theta(x,y)$ 在点 $(x,y)$ 可微. 又因 $u(r,\theta),v(r,\theta)$ 在点 $(r,\theta)$ 可微, 故复合函数 $u(x,y),v(x,y)$ 在点 $(x,y)$ 可微. 由复合函数, 反函数求偏导法则及极坐标的 C.-R. 方程知

$$
\begin{array}{r l} & {\frac {\partial u}{\partial x} = \frac {\partial u}{\partial r} \cdot \frac {\partial r}{\partial x} + \frac {\partial u}{\partial \theta} \cdot \frac {\partial \theta}{\partial x} \xlongequal {\mathrm{C.-R.方程}} \frac {1}{r} \cdot \frac {\partial v}{\partial \theta} \cdot \frac {\partial v}{\partial x} - r \cdot \frac {\partial v}{\partial r} \cdot \frac {\partial \theta}{\partial x}} \\ & {\qquad = \frac {1}{r} \left(\frac {\partial v}{\partial x} \cdot \frac {\partial x}{\partial \theta} + \frac {\partial v}{\partial y} \cdot \frac {\partial y}{\partial \theta}\right) \cdot \frac {\frac {\partial y}{\partial \theta}}{\frac {\partial (x , y)}{\partial (r , \theta)}} - r \left(\frac {\partial v}{\partial x} \cdot \frac {\partial x}{\partial r} + \frac {\partial v}{\partial y} \cdot \frac {\partial y}{\partial r}\right) \frac {- \frac {\partial y}{\partial r}}{\frac {\partial (x , y)}{\partial (r , \theta)}}} \\ & {\qquad = \frac {1}{r} \left[ \frac {\partial v}{\partial x} (- r \sin \theta) + \frac {\partial v}{\partial y} \cdot r \cos \theta \right] \cos \theta} \\ & {\qquad - r \left[ \frac {\partial v}{\partial x} \cdot \cos \theta + \frac {\partial v}{\partial y} \cdot \sin \theta \right] (- \frac {\sin \theta}{r})} \\ & {= - \frac {\partial v}{\partial x} \sin \theta \cos \theta + \frac {\partial v}{\partial y} \cos^ {2} \theta + \frac {\partial v}{\partial x} \cdot \sin \theta \cos \theta + \frac {\partial v}{\partial y} \cdot \sin^ {2} \theta} \\ & {= \frac {\partial v}{\partial y},} \\ & {\text {同理可证}  \frac {\partial u}{\partial y} = -  \frac {\partial v}{\partial x}.} \end{array}
$$

即满足定理 2.2 的两个条件, 所以 $f(z)$ 在点 $z = x + iy$ 可微.

(证法一) 运用复合函数反函数求偏导法则及极坐标 C. - R. 方程, 得

$$
\begin{array}{r l} f ^ {\prime} (z) & = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} \\ & = \frac {\partial u}{\partial r} \cdot \frac {\partial r}{\partial x} + \frac {\partial u}{\partial \theta} \cdot \frac {\partial \theta}{\partial x} + \mathrm{i} \left(\frac {\partial v}{\partial r} \cdot \frac {\partial r}{\partial x} + \frac {\partial v}{\partial \theta} \cdot \frac {\partial \theta}{\partial x}\right) \\ & = \frac {\partial u}{\partial r} \cos \theta + \frac {\partial u}{\partial \theta} \left(- \frac {\sin \theta}{r}\right) + \mathrm{i} \left[ \frac {\partial v}{\partial r} \cos \theta + \frac {\partial v}{\partial \theta} \left(\frac {- \sin \theta}{r}\right) \right] \\ & = \frac {\partial u}{\partial r} \cos \theta + \frac {\partial v}{\partial r} \sin \theta + \mathrm{i} \left(\frac {\partial v}{\partial r} \cos \theta - \frac {\partial u}{\partial r} \sin \theta\right) \end{array}
$$

$$
\begin{array}{l} = (\cos \theta - \mathrm{i} \sin \theta) \left(\frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r}\right) \\ = \frac {r}{z} \left(\frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r}\right). \end{array}
$$

(证法二) 令 $z = r\mathrm{e}^{\mathrm{i}\theta}$ ,

则 $f(z) = f(re^{\mathrm{i}\theta}) = u(x,y) + \mathrm{i}v(x,y),$ 

$$
f ^ {\prime} (z) \cdot \mathrm{e} ^ {\mathrm{i} \theta} = \frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r},
$$

$$
f ^ {\prime} (z) = \frac {1}{\mathrm{e} ^ {\mathrm{i} \theta}} \left(\frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r}\right) = \frac {r}{z} \left(\frac {\partial u}{\partial r} + \mathrm{i} \frac {\partial v}{\partial r}\right).
$$

10. 设 $z = x + \mathrm{i}y$ ，试求

(1) $|\mathrm{e}^{\mathrm{i} - 2z}|$ ; (2) $\left|\mathrm{e}^{z^2}\right|;$ (3) $\operatorname {Re}\left(\mathrm{e}^{\frac{1}{z}}\right)$ . 

解:(1) $\left|e^{i-2z}\right|=\left|e^{-2x+i(1-2y)}\right|=e^{-2x}$ ;

(2) $|\mathrm{e}^{z^2}| = |\mathrm{e}^{x^2 - y^2 + \mathrm{i}2xy}| = \mathrm{e}^{x^2 - y^2}$ ; 

(3) 因为 $e^{\frac{1}{z}} = e^{\frac{x-iy}{x^{2}+y^{2}}}$ $= e^{\frac{x}{x^{2}+y^{2}}} \cdot e^{-i\frac{y}{x^{2}+y^{2}}}$ $= e^{\frac{x}{x^{2}+y^{2}}} \left( \cos \frac{y}{x^{2}+y^{2}} - i \sin \frac{y}{x^{2}+y^{2}} \right)$ ,

所以 $\operatorname{Re}(\mathrm{e}^{\frac{1}{z}}) = \mathrm{e}^{\frac{x}{x^2 + y^2}}\cos \frac{y}{x^2 + y^2}$ .

## 11. 试证

(1) $\overline{\mathrm{e}^z} = \mathrm{e}^{\bar{z}}$ ; (2) $\overline{\sin z} = \sin \bar{z}$ ; (3) $\overline{\cos z} = \cos \bar{z}$ . 

证明:(1) 因为 $e^{z} = e^{x} (\cos y + i \sin y)$ ,

所以 $\overline{\mathrm{e}^z} = \mathrm{e}^x (\cos y - \mathrm{i}\sin y)$ 

$$
\mathrm{e} ^ {\bar {z}} = \mathrm{e} ^ {x - \mathrm{i} y} = \mathrm{e} ^ {x} (\cos y - \mathrm{i} \sin y),
$$

从而得证.

(2) 因为 $\sin z = \frac{e^{z} - e^{-iz}}{2i}$ ,

所以 $\sin \overline{z} = \frac{\mathrm{e}^{\mathrm{i}\overline{z}} - \mathrm{e}^{-\mathrm{i}\overline{z}}}{2\mathrm{i}} = \frac{\mathrm{e}^{\overline{-\mathrm{i}z}} - \mathrm{e}^{\overline{\mathrm{i}z}}}{2\mathrm{i}}$ $= \left(\frac{-\mathrm{e}^{-\mathrm{i}z} + \mathrm{e}^{\mathrm{i}z}}{2\mathrm{i}}\right) = \overline{\sin z}.$ 

(3) 因为 $\cos z = \frac{e^{iz} + e^{-iz}}{2}$ ,

所以 $\cos \bar{z} = \frac{\mathrm{e}^{\mathrm{i}\bar{z}} + \mathrm{e}^{-\mathrm{i}\bar{z}}}{2} = \left(\frac{\overline{\mathrm{e}^{-\mathrm{i}z} + \mathrm{e}^{\mathrm{i}z}}}{2}\right) = \overline{\cos z}.$ 

【方法点击】第10,11题分别应用 $e^{z},\cos z,\sin z$ 的定义进行验证.

12. 试证: 对任意的复数 z 及整数 m,

$$
(\mathrm{e} ^ {z}) ^ {m} = \mathrm{e} ^ {m z}.
$$

证明:分别就 m 为正整数,零,负整数的情形证明,仅以正整数为例.(数学归纳法)

当 m = 1 时, 等式显然成立.

假设 m = k - 1 时成立，即有 $(\mathrm{e}^{z})^{k-1} = \mathrm{e}^{(k-1)z}$ .

那么当 $m = k$ 时，

$$
\left(\mathrm{e} ^ {z}\right) ^ {k} = \left(\mathrm{e} ^ {z}\right) ^ {(k - 1)} \cdot \mathrm{e} ^ {z} = \mathrm{e} ^ {(k - 1) z} \cdot \mathrm{e} ^ {z} = \mathrm{e} ^ {k z},
$$

则等式成立.

故 $(e^{z})^{m}=e^{mz}\quad(m\in\mathbb{Z}^{+})$ .

13. 试求下面各式之值：

(1) $e^{3+i}$ ;

(2) $\cos(1-i)$ . 

解：(1) $e^{3+i}=e^{3}\cdot e^{i}=e^{3}(\cos1+\mathrm{i}\sin1)$ ;

$$
\begin{array}{r l} \cos (1 - i) & = \frac {e ^ {i (1 - i)} - e ^ {- i (1 - i)}}{2} \\ & = \frac {e ^ {1 + i} - e ^ {- 1 - i}}{2} \\ & = \frac {e (\cos 1 + i \sin 1) + e ^ {- 1} (\cos 1 - i \sin 1)}{2} \\ & = (\cos 1) \left(\frac {e + e ^ {- 1}}{2}\right) + i (\sin 1) \left(\frac {e - e ^ {- 1}}{2}\right). \end{array} \tag {2}
$$

14. 试验证：

(1) $\lim_{z\to 0}\frac{\sin z}{z} = 1;$ (2) $\lim_{z\to 0}\frac{\mathrm{e}^z - 1}{z} = 1;$ (3) $\lim_{z\to 0}\frac{z - z\cos z}{z - \sin z} = 3.$ 

证明：(1) 由于 $f(z) = \sin z$ 及 $g(z) = z$ 在点 $z = 0$ 解析，且 $f(0) = g(0) = 0$ ，

$g^{\prime}(0) = 1 \neq 0$ ，因此 $\lim_{z \to 0} \frac{\sin z}{z} = \frac{(\sin z)^{\prime}}{(z^{\prime})}\bigg|_{z=0} = \cos z\big|_{z=0} = 1.$ 

(2) 因为 $f(z)=\mathrm{e}^{z}-1$ 及 $g(z)=z$ 在点 z=0 解析，且 $f(0)=g(0)=0$ ， $g'(0)=1\neq0$ ，由第 2 题结论

$$
\lim _ {z \rightarrow 0} \frac {\mathrm{e} ^ {z} - 1}{z} = \left. \frac {\left(\mathrm{e} ^ {z} - 1\right) ^ {\prime}}{z ^ {\prime}} \right| _ {z = 0} = \mathrm{e} ^ {z} | _ {z = 0} = 1.
$$

(3) 因为 $f(z)=z-z\cos z$ 及 $g(z)=z-\sin z$ 在点 z=0 解析，且 $f(0)=g(0)=0, f'(0)=g'(0)=0, f''(0)=g''(0)=0, g'''(0)=1\neq0$ ，由第 2 题结论，知

$$
\begin{array}{r l}\lim _ {z \rightarrow 0} \frac {z - z \cos z}{z - \sin z}&= \lim _ {z \rightarrow 0} \frac {1 - \cos z + z \sin z}{1 - \cos z}\\&= \lim _ {z \rightarrow 0} \frac {\sin z + \sin z + z \cos z}{\sin z}\\&= \lim _ {z \rightarrow 0} \frac {2 \cos z + \cos z + z \sin z}{\cos z} = 3.\end{array}
$$

15. 设 $a, b$ 为复常数, $b \neq 0$ , 试证

$$
\begin{array}{l} \cos a + \cos (a + b) + \dots + \cos (a + n b) \\ = \frac {\sin \frac {n + 1}{2} b}{\sin \frac {b}{2}} \cos \left(a + \frac {n b}{2}\right); \end{array}\tag{1}
$$

$$
\begin{array}{r l} {\text {及}} & {\sin a + \sin (a + b) + \dots + \sin (a + n b)} \\ & {=  \frac {\sin \frac {n + 1}{2} b}{\sin \frac {b}{2}} \sin \left(a + \frac {n b}{2}\right);} \end{array}\tag{2}
$$

注:分别证明(1)和(2).由于a和b是复数,不能从 $(1)+i\cdot(2)$ 着手化简后,再比较“实、虚”部.

证明:因为 $\cos z=\frac{e^{iz}+e^{-iz}}{2}$ ,

$$
\begin{array}{r l} & {\text {所以} \cos a + \cos (a + b) + \dots + \cos (a + n b)} \\ & {= \frac {1}{2} (\mathrm{e} ^ {\mathrm{i} a} + \mathrm{e} ^ {- \mathrm{i} a}) + \frac {1}{2} [ \mathrm{e} ^ {\mathrm{i} (a + b)} + \mathrm{e} ^ {- \mathrm{i} (a + b)} ] + \dots + \frac {1}{2} [ \mathrm{e} ^ {\mathrm{i} (a + n b)} + \mathrm{e} ^ {- \mathrm{i} (a + n b)} ]} \\ & {= \frac {1}{2} [ \mathrm{e} ^ {\mathrm{i} a} + \mathrm{e} ^ {\mathrm{i} (a + b)} + \dots + \mathrm{e} ^ {\mathrm{i} (a + n b)} ] + \frac {1}{2} [ \mathrm{e} ^ {- \mathrm{i} a} + \mathrm{e} ^ {- \mathrm{i} (a + b)} + \dots + \mathrm{e} ^ {- \mathrm{i} (a + n b)} ]} \\ & {= \frac {1}{2} \Big [ \mathrm{e} ^ {\mathrm{i} a} \cdot \frac {1 - \mathrm{e} ^ {\mathrm{i} (n + 1) b}}{1 - \mathrm{e} ^ {\mathrm{i} b}} + \mathrm{e} ^ {- \mathrm{i} a} \cdot \frac {1 - \mathrm{e} ^ {\mathrm{i} (n + 1) b}}{1 - \mathrm{e} ^ {\mathrm{i} b}} \Big ]} \\ & {= \frac {1}{2} \Bigg [ \frac {\sin \frac {n + 1}{2} b}{\sin \frac {b}{2}} \cdot \mathrm{e} ^ {\mathrm{i} (\frac {a + n b}{2})} + \frac {\sin \frac {n + 1}{2} b}{\sin \frac {b}{2}} \cdot \mathrm{e} ^ {- \mathrm{i} (\frac {a + n b}{2})} \Bigg ]} \\ & {= \frac {\sin \frac {n + 1}{2} b}{\sin \frac {b}{2}} \cos (a + \frac {n b}{2}) = \text {右边}.} \end{array}
$$

同理可证(2).

16. 试证：

(1) $\sin (\mathrm{i}z) = \mathrm{i}\sinh z;$ (2) $\cos (\mathrm{i}z) = \cosh z;$ (3) $\sinh (\mathrm{i}z) = \mathrm{i}\sin z;$ 

(4) $\cosh (\mathrm{i}z) = \cos z;$ (5) $\tan (\mathrm{i}z) = \mathrm{i}\tanh z;$ (6) $\tanh (\mathrm{i}z) = \mathrm{i}\tan z.$ 

证明:(1) $\sin(iz)=\frac{e^{i(iz)}-e^{-i(iz)}}{2i}=\frac{e^{-z}-e^{z}}{2i}=i\frac{e^{z}-e^{-z}}{2}=i\sinh z.$ 

(2) $\cos (iz) = \frac{e^{i(iz)} + e^{-i(iz)}}{2} = \frac{e^z + e^{-z}}{2} = \cosh z.$ 

(3) $\sinh (\mathrm{i}z) = \frac{\mathrm{e}^{\mathrm{i}z} - \mathrm{e}^{-\mathrm{i}z}}{2} = \mathrm{i}\frac{\mathrm{e}^{\mathrm{i}z} - \mathrm{e}^{-\mathrm{i}z}}{2\mathrm{i}} = \mathrm{i}\sin z.$ 

(4) $\cosh (\mathrm{i}z) = \cos (\mathrm{i}\cdot \mathrm{i}z) = \cos (-z) = \cos z$ （利用(2)).

(5) $\tan (\mathrm{i}z) = \frac{\sin (\mathrm{i}z)}{\cos (\mathrm{i}z)} = \frac{\mathrm{i}\sinh z}{\cosh z} = \mathrm{i}\tanh z$ （利用(1)，(2)).

(6) $\tanh (iz) = \frac{\sinh (iz)}{\cosh (iz)} = \frac{\mathrm{i}\sin z}{\cos z} = \mathrm{i}\tan z$ （利用(3)，(4)).

17. 试证：

(1) $\cosh^2 z - \sinh^2 z = 1$ ; 

(2) $\operatorname{sech}^2 z + \tanh^2 z = 1$ ; 

(3) $\cosh(z_{1}+z_{2})=\cosh z_{1}\cosh z_{2}+\sinh z_{1}\sinh z_{2}.$ 

证明：(1) $\cosh^2 z - \sinh^2 z = \cosh^2 z + (\mathrm{i}\sinh z)^2$ $= \cos^2 (\mathrm{i}z) + \sin^2 (\mathrm{i}z) = 1;$ 

(2) $\operatorname{sech}^2 z + \tanh^2 z = \frac{1}{\cosh^2 z} + \frac{\sinh^2 z}{\cosh^2 z} = \frac{\cosh^2 z}{\cosh^2 z} = 1;$ 

$$
\begin{array}{r l} (3) \cosh (z _ {1} + z _ {2}) & = \cos (\mathrm{i} z _ {1} + \mathrm{i} z _ {2}) \\ & = \cos (\mathrm{i} z _ {1}) \cos (\mathrm{i} z _ {2}) - \sin (\mathrm{i} z _ {1}) \sin (\mathrm{i} z _ {2}) \\ & = \cosh z _ {1} \cosh z _ {2} - \mathrm{i} ^ {2} \sinh z _ {1} \sinh z _ {2} \\ & = \cosh z _ {1} \cosh z _ {2} + \sinh z _ {1} \sinh z _ {2}. \end{array}
$$

18. 若 $z = x + \mathrm{i}y$ ，试证：

(1) $\sin z = \sin x \cdot \cosh y + \mathrm{i}\cos x \cdot \sinh y;$ 

(2) $\cos z = \cos x \cdot \cosh y - \mathrm{i}\sin x \cdot \sinh y$ ; 

(3) $|\sin z|^2 = \sin^2 x + \sinh^2 y;$ 

(4) $|\cos z|^2 = \cos^2 x + \sinh^2 y.$ 

证明：(1) $\sin z = \sin (x + \mathrm{i}y)$ $= \sin x\cos (\mathrm{i}y) + \cos x\sin (\mathrm{i}y)$ $= \sin x\cosh y + \mathrm{i}\cos x\sinh y.$ 

(2) $\cos z = \cos (x + \mathrm{i}y)$ $= \cos x\cos (\mathrm{i}y) - \sin x\sin (\mathrm{i}y)$ $= \cos x\cosh y + \mathrm{i}\sin x\sinh y.$ 

$$
\begin{array}{r l} (3) | \sin z | ^ {2} & = | \sin x \cosh y + \mathrm{i} \cos x \sinh y | ^ {2} \\ & = \sin^ {2} x \cosh^ {2} y + \cos^ {2} x \sinh^ {2} y \\ & = \sin^ {2} x (\cosh^ {2} y - \sinh^ {2} y) + (\cos^ {2} x + \sin^ {2} x) \sinh^ {2} y \\ & = \sin^ {2} x + \sinh^ {2} y. \end{array}
$$

$$
\begin{array}{r l} (4) \mid \cos z \mid^ {2} & = \mid \cos x \cosh y - \mathrm{i} \sin x \sinh y \mid^ {2} \\ & = \cos^ {2} x \cosh^ {2} y + \sin^ {2} x \sinh^ {2} y \\ & = \cos^ {2} x (\sinh^ {2} y + 1) + \sin^ {2} x \sinh^ {2} y \\ & = \cos^ {2} x + \cos^ {2} x \sinh^ {2} y + \sin^ {2} x \sinh^ {2} y \\ & = \cos^ {2} x + (\cos^ {2} x + \sin^ {2} x) \sinh^ {2} y \\ & = \cos^ {2} x \sinh^ {2} y. \end{array}
$$

19. 试证 $(\sinh z)' = \cosh z; (\cosh z)' = \sinh z.$ 

证明： $(\sinh z)' = \left(\frac{\mathrm{e}^z - \mathrm{e}^{-z}}{2}\right)' = \frac{\mathrm{e}^z + \mathrm{e}^{-z}}{2} = \cosh z,$ 

$$
(\cosh z) ^ {\prime} \stackrel {\cdot} {=} \left(\frac {e ^ {z} + e ^ {- z}}{2}\right) ^ {\prime} = \frac {e ^ {z} - e ^ {- z}}{2} = \sinh z.
$$

【方法点击】第15题～19题均利用各类三角函数的定义来验证.

20. 试解方程：

(1) $e^{z}=1+\sqrt{3}i;$ (2) $\ln z=\frac{\pi i}{2};$ (3) $1+e^{z}=0;$ 

(4) $\cos z + \sin z = 0$ ; (5) $\tan z = 1 + 2i$ . 

解:(1) $z = \ln(1 + \sqrt{3}i)$ $=\ln\left|1+\sqrt{3}i\right|+i\mathrm{Arg}(1+\sqrt{3}i)$ $=\ln2+i[\arg(1+\sqrt{3}i)+2k\pi]$ $=\ln2+i\left(\frac{\pi}{3}+2k\pi\right)\quad(k=0,\pm1,\cdots).$ 

(2) 由于 $\ln z = \frac{\pi}{2}\mathrm{i}$ , 则有 $z = \mathrm{e}^{\frac{\pi}{2}\mathrm{i}} = \mathrm{i}$ .

(3) 由 $\mathrm{e}^z = -1$ ，得 $z = \mathrm{Ln}(-1) = \mathrm{i}(\pi + 2k\pi), k \in \mathbb{Z}$ .

(4) 由 $\cos z = -\sin z$ ，即 $\tan z = -1$ ，所以

$$
\begin{array}{r l} z & = \frac {1}{2 \mathrm{i}} \mathrm{Ln} \frac {1 - \mathrm{i}}{1 + \mathrm{i}} \\ & = \frac {1}{2 \mathrm{i}} \left[ \ln \sqrt {2} - \frac {\pi}{4} \mathrm{i} - \left(\ln \sqrt {2} + \frac {\pi}{4} \mathrm{i}\right) + 2 k \pi \mathrm{i} \right] \\ & = - \frac {\pi}{4} + k \pi (k \in \mathbb {Z}). \end{array}
$$

$$
\begin{array}{r l} z & = \arctan (1 + 2 i) \\ & = \frac {1}{2 i} \mathrm{Ln} \frac {1 + i (1 + 2 i)}{1 - i (1 + 2 i)} \\ & = \frac {1}{2 i} \mathrm{Ln} \frac {- 1 + i}{3 - i} \\ & = \frac {1}{2} \left[ (2 k + 1) \pi - \arctan \frac {1}{2} \right] - \frac {i}{2} \ln \frac {\sqrt {5}}{5} \quad (k = 0, \pm 1, \dots). \end{array} \tag {5}
$$

21. 设 $z = r\mathrm{e}^{\mathrm{i}\theta}$ , 试证

$$
\operatorname{Re} [ \ln (z - 1) ] = \frac {1}{2} \ln (1 + r ^ {2} - 2 r \cos \theta).
$$

证明:因为 $\ln(z-1)=\ln(re^{i\theta}-1)$ $=\ln\left|re^{i\theta}-1\right|+\mathrm{i}\arg(re^{i\theta}-1)$ ,

所以 $\mathrm{Re}[\ln(z-1)]=\ln\left|re^{i\theta}-1\right|$ $=\ln\sqrt{(r\cos\theta-1)^{2}+(r\sin\theta)^{2}}$ $=\frac{1}{2}\ln(r^{2}\cos^{2}\theta-2r\cos\theta+1+r^{2}\sin^{2}\theta)$ $=\frac{1}{2}\ln(1+r^{2}-2r\cos\theta)$ .

22. 设 $w = \sqrt[3]{z}$ 确定在从原点 $z = 0$ 起沿正实轴割破了的 $z$ 平面上, 并且 $w(i) = -i$ , 试求 $w(-i)$ 之值.

解:(方法一) $w_{k}(z)=\sqrt[3]{r(z)}e^{i}\frac{\theta(z)+2k\pi}{3},(z\in G;0<\theta(z)<2\pi,k=0,1,2)$ 

(1) 利用 $w(i) = -i$ 定 k, k = 2.

## 第2章 解析函数

(2) 求 $w_{2}(-i)$ .

(方法二)作图(图2-1)，

$$
f (z) = \sqrt [ 3 ]{z} \Rightarrow \Delta_ {C} \arg f (z) = \frac {1}{3} \Delta_ {C} \arg t = \frac {\pi}{3}.
$$

再由教材公式(2.25)计算 $f(-i)=e^{-\frac{\pi}{6}i}$ .

23. 设 $w = \sqrt[3]{z}$ 确定在从原点 $z = 0$ 起沿负实轴割破了的 $z$ 平面上, 并且 $w(-2) = -\sqrt[3]{2}$ (这是边界上岸点对应的函数值), 试求 $w(i)$ 之值.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/4eff4645d1fbea37f0d649666365893d7f3ed6313509c2b8f81844c4eca84ad1.jpg)



图2-1


解:(方法一) $-2=2e^{i\pi},i=e^{i\frac{\pi}{2}}$ ,

由 $w(-2) = -\sqrt[3]{2}$ 定 $k, k = 1$ ，从而 $w_{1}(i) = e^{\frac{5}{6}\pi i}$ .

(方法二)作图(图2-2),

$f(z) = \sqrt[3]{z}$ , 而 $\arg f(-2) = \arg (-\sqrt[3]{2}) = \pi$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/3820f3d6ef61c0a2da03ea4153b39dde584430542a5a47e90c2f3fa0d7f2a822.jpg)


又因为 $\Delta c\arg z = -\frac{\pi}{2},\Delta c\arg f(z) = \frac{1}{3}\Delta c\arg z = -\frac{\pi}{6},$ 

再应用公式计算 $f(i)=\mathrm{e}^{\frac{5}{6}\pi i}$ .

图2-2

【方法点击】 根式函数有关的计算,主要用(方法二)计算辐角变化量来计算,此方法简单,计算量小,而且与辐角的具体取值无关,只需准确求出辐角变化量,需要作出几何图形.

24. 试求 $(1+i)^{i}$ 及 $3^{i}$ 之值.

$$
\begin{array}{r l} \text {解:} (1 + \mathrm{i}) & = \mathrm{e} ^ {\mathrm{i} \mathrm{Ln} (1 + \mathrm{i})} \\ & = \mathrm{e} ^ {\mathrm{i} [ \ln | 1 + \mathrm{i} | + \mathrm{i} (\arg (1 + \mathrm{i}) + 2 k \pi) ]} \\ & = \mathrm{e} ^ {\mathrm{i} [ \ln \sqrt {2} + \mathrm{i} \left(\frac {\pi}{4} + 2 k \pi\right) ]} \\ & = \mathrm{e} ^ {\mathrm{i} \ln \sqrt {2} - \left(\frac {\pi}{4} + 2 k \pi\right)} \\ & = \mathrm{e} ^ {\mathrm{i} \ln \sqrt {2}} \cdot \mathrm{e} ^ {- \left(\frac {\pi}{4} + 2 k \pi\right)} \quad (k = 0, \pm 1, \pm 2, \dots). \\ 3 ^ {\mathrm{i}} & = \mathrm{e} ^ {\mathrm{i} \mathrm{Ln} 3} = \mathrm{e} ^ {\mathrm{i} [ \ln 3 + \mathrm{i} (\arg 3 + 2 k \pi) ]} \\ & = \mathrm{e} ^ {\mathrm{i} \ln 3 - 2 k \pi} = \mathrm{e} ^ {\mathrm{i} \ln 3} \cdot \mathrm{e} ^ {- 2 k \pi} \quad (k = 0, \pm 1, \pm 2, \dots). \end{array}
$$

25. 已知 $f(z) = \sqrt{z^4 + 1}$ 在 $Ox$ 轴上 $A$ 点 $(OA = R > 1)$ 的初值为 $+\sqrt{R^4 + 1}$ , 令 $z$ 由 $A$ 起沿正向在以原点为中心的圆周上走 $\frac{1}{4}$ 圆周而至 $Oy$ 轴的 $B$ 点, 问 $f(z)$ 在 $B$ 点的终值为何?

解: $z$ 在 $z$ 平面上沿 $z = 0$ 为心, $R > 1$ 为半径的圆周 $C$ 从 $A$ 走到 $B$ , 经过变换 $\omega = z^4$ , 其像点 $\omega$ 在 $\omega$ 平面上沿以 $\omega = 0$ 为心, $R^4 > 1$ 为半径的像圆周 $\Gamma$ 从 $A'$ 走到 $B'$ , 刚好绕 $\omega = \sqrt{\omega + 1}$ 的支点 -1 转一整周, 故它在 $B'$ 的值为 $-( \sqrt{\omega + 1}) A'$ , 因此

$$
f (z) \mid_ {B} = - f (z) \mid_ {A} = - \sqrt {R ^ {4} + 1}.
$$

## 第2章 解析函数

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/b57b1c547c4fdf6cec5692495430e6eb227c9662495c6e51eb424dc33f2ff110.jpg)



图2-3


【方法点击】题设函数 $f(z)=\sqrt{z^{4}+1}$ 是具有 4 个有限支点的二值函数，讨论起来比较繁琐，而经过代数变换 $\omega=z^{4}$ 后，就化简成具有单有限支点 -1 的二值函数 $w=\sqrt{\omega+1}$ .

26. 试证: 在将 z 平面适当割开后, 函数

$$
f (z) = \sqrt [ 3 ]{(1 - z) z ^ {2}}
$$

能分出三个单值解析分支. 并求出在点 $z = 2$ 取负值的那个分支在 $z = \mathrm{i}$ 的值.

证明:(1) $f(z)$ 的支点为 $z = 0, z = 1$ . 将 $z$ 平面沿 $[0,1]$ 割破, 则变点 $z$ 既不能单独绕 0 或 1 转一周. 于是, 在这样割破了的 $z$ 平面上任一区域 $G$ 内, $f(z)$ 就能分出 3 个单值解析分支.

(2) (法一) 令 $1 - z = r_{1}\mathrm{e}^{\mathrm{i}\theta_{1}}, z = r_{2}\mathrm{e}^{\mathrm{i}\theta_{2}}$ 

$$
f _ {k} (z) = \sqrt [ 3 ]{r _ {1} (z) r _ {2} ^ {2} (z)} \mathrm{e} ^ {\mathrm{i} \frac {\theta_ {1} + 2 \theta_ {2} + 2 k \pi}{3}} \quad (z \in G, k = 0, 1, 2).
$$

当 z=2 时， $\theta_{1}=\pi,\theta_{2}=0,r_{1}=1,r_{2}=2,$ 

由已知条件 $\arg f_{k}(z) = \pi$ 定 $k, k = 1$ ，然后计算 $f_{1}(i) = -\sqrt[6]{2} \mathrm{e}^{\mathrm{i}\frac{7}{12}\pi}$ .

(法二)作图2-4，

由 2 到 i, 取路线 $C_{1}$ .

$$
\Delta c _ {1} \arg f (z) = \frac {7}{1 2} \pi ,
$$

再按公式(2.25) 计算 $f(i)$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/146e6907e49f5e3782b260414c9b9011f11f5d14ea92b42f85cb28629f7b5645.jpg)


(法三) 作图 2-4, 由 2 到 i, 取路线 $C_{2}$ .

$$
\Delta c _ {2} \arg f (z) = - \frac {1 7}{1 2} \pi ,
$$

图2-4

再按公式(2.25) 计算 $f(i)$ .

(二)

1. 设函数 $f(z) = \frac{z}{1 - z^2}$ ，试证

$$
\operatorname{Re} \left[ z \frac {f ^ {\prime} (z)}{f (z)} \right] > 0, (| z | <   1).
$$

注:这里 $f(z)=\frac{z}{1-z^{2}}$ 是单位圆 $|z|<1$ 内的单叶解析星像函数.

证明: 因为 $z\frac{f'(z)}{f(z)}=\frac{1+z^{2}}{1-z^{2}}=\frac{1-|z|^{4}+2\mathrm{i}\mathrm{Im}(z^{2})}{|1-z^{2}|^{2}}$ 

且 $|z| < 1$ 

所以 $\operatorname{Re}\left[z\frac{f'(z)}{f(z)}\right] > 0.$ 

2. 设 $f(z) = \frac{z}{1 - z}$ ，试证

$$
\mathrm{Re} \Big [ 1 + z \frac {f ^ {\prime \prime} (z)}{f ^ {\prime} (z)} \Big ] > 0, (| z | <   1).
$$

注：这里 $f(z) = \frac{z}{1 - z}$ 是单位圆 $|z| < 1$ 内的单叶解析凸像函数.

证明: 同第 1 题.

$$
1 + z \frac {\bar {f} ^ {\prime \prime} (z)}{f ^ {\prime} (z)} = \frac {1 + z}{1 - z} = \frac {1 - | z | ^ {2} + \mathrm{i} 2 \operatorname{Im} z}{| 1 - z | ^ {2}}
$$

3. 若函数 $f(z)$ 在上半 $z$ 平面内解析, 试证函数 $\overline{f(\bar{z})}$ 在下半 $z$ 平面内解析.
证明:(法一)在下半平面任取一点 $z_0$ , 当 $z$ 在下半平面时, 有 $\overline{z_0}, \overline{z}$ 属于上半平面.

所以 $\lim_{z\to z_0}\frac{\overline{f(\overline{z})} - \overline{f(\overline{z}_0)}}{z - z_0} = \lim_{z\to z_0}\left[\frac{\overline{f(\overline{z})} - f(\overline{z}_0)}{\overline{z} - \overline{z}_0}\right]$ $= \lim_{\overline{z}\to \overline{z}_0}\left[\frac{\overline{f(\overline{z})} - f(\overline{z}_0)}{\overline{z} - \overline{z}_0}\right] = \overline{f'(\overline{z}_0)}.$ 

这是因为 $f(z)$ 在上半平面内解析, 从而有

$\lim_{\bar{z}\to \bar{z}_0}\left[\frac{f(\bar{z}) - f(\bar{z}_0)}{\bar{z} - \bar{z}_0}\right] = f'(\bar{z}_0)$ 的缘故.（其共轭极限定义，显然可证）

由 $z_{0}$ 的任意性知， $\overline{f(\bar{z})}$ 在下半平面内解析.

(法二) 设 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ ,

$$
\overline {{f (\bar {z})}} = u (x, - y) - \mathrm{i} v (x, - y).
$$

若 $f(z)$ 在上半平面内解析, 则有

$$
\frac {\partial u (x , y)}{\partial x} = \frac {\partial v (x , y)}{\partial y}, \frac {\partial u (x , y)}{\partial y} = - \frac {\partial v (x , y)}{\partial x}.
$$

因此

$$
\frac {\partial u (x , - y)}{\partial x} = \frac {\partial v (x , - y)}{\partial (- y)} = \frac {\partial [ - v (x , - y) ]}{\partial y},
$$

$$
\frac {\partial u (x , - y)}{\partial (- y)} = - \frac {\partial v (x , - y)}{\partial x} = \frac {\partial [ - v (x , - y) ]}{\partial x},
$$

即 $\frac{\partial u(x, - y)}{\partial y} = -\frac{\partial[-v(x, - y)]}{\partial x}$ .

由上面两式知， $\overline{f(\bar{z})}$ 的实部、虚部满足 C.-R. 方程，且它的实、虚部可微，从而 $\overline{f(\bar{z})}$ 在下半平面内解析.

*4. (形式导数)(1) 设二元实变函数 $u(x, y)$ 有偏导数, 此函数可以写成 $z = x + \mathrm{i}y$ 及 $\bar{z}$ 的函数

$$
u = u \left(\frac {z + \bar {z}}{2}, \frac {z - \bar {z}}{2 \mathrm{i}}\right).
$$

试证(形式地)

$$
\frac {\partial u}{\partial z} = \frac {1}{2} \left(\frac {\partial u}{\partial x} - \mathrm{i} \frac {\partial u}{\partial y}\right), \frac {\partial u}{\partial \bar {z}} = \frac {1}{2} \left(\frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial u}{\partial y}\right).
$$

(2) 设复变函数 $f(z) = u(x, y) + \mathrm{i}v(x, y)$ ，且 $u(x, y)$ 和 $v(x, y)$ 都有偏导数。试证（形式地）：对于 $f(z)$ ，柯西一黎曼方程可以写成

$$
\frac {\partial f}{\partial \bar {z}} = \frac {\partial u}{\partial \bar {z}} + \mathrm{i} \frac {\partial v}{\partial \bar {z}} = 0.
$$

(由此可见,解析函数是以条件 $\frac{\partial f}{\partial\bar{z}}=0$ 为其特征的.因此,我们不妨说,一个解析函数与 $\bar{z}$ 无关,而是z的函数.)

证明:(形式地)(1)由于 $x=\frac{1}{2}(z+\bar{z}),y=\frac{1}{2i}(z-\bar{z})$ .

这里视 $z, \bar{z}$ 为两个独立变量，根据复合函数求偏导数的法则，即可形式地得证.

$$
\frac {\partial f}{\partial \bar {z}} = \frac {\partial u}{\partial \bar {z}} + \mathrm{i} \frac {\partial v}{\partial \bar {z}} \stackrel {(1)} {=} \frac {1}{2} \left(\frac {\partial u}{\partial x} - \frac {\partial v}{\partial y}\right) + \frac {\mathrm{i}}{2} \left(\frac {\partial u}{\partial y} + \frac {\partial v}{\partial x}\right), \tag {2}
$$

所以 $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x} (\mathrm{C. - R.}) \Leftrightarrow \frac{\partial f}{\partial \overline{z}} = 0.$ 

5. 试证： $|\operatorname{Im}z| \leqslant |\sin z| \leqslant \mathrm{e}^{|\operatorname{Im}z|}$ .

证明： $|\sin z| = |\sin (x + \mathrm{i}y)|$ $= \sqrt{\sin^2 x\cosh^2 y + (1 - \sin^2 x)\sinh^2 y}$ $= \sqrt{\operatorname{sh}^2 y + \sin^2 x},$ 

所以 |sinh y|≤√sinh²y+sin²x=|sinz|
而 |sinh y|≥|y|=|Im z|，故左边成立.

右边证明可应用 $\sin z$ 的定义及三角不等式来证明.

6. 若 $|z| \leqslant R$ ，试证

$$
\mid \sin z \mid \leqslant \cosh R, \mid \cos z \mid \leqslant \cosh R.
$$

证明:由本章习题(一)中,第17题(1),第18题(3)可知

即

$$
\begin{array}{r l} \mid \sin z \mid^ {2} & = \sin^ {2} x + \sinh^ {2} y \leqslant 1 + \sinh^ {2} y = \cosh^ {2} y \leqslant \cosh^ {2} R \\ & \mid \sin t \mid \leqslant \cosh R \end{array}
$$

同样由第 18 题(4)，第 17 题(1)，有

$$
\mid \cos z \mid^ {2} = \cos^ {2} x + \sinh^ {2} y \leqslant 1 + \sinh^ {2} y = \cosh^ {2} y \leqslant \cosh^ {2} R
$$

即 $|\cos z| \leqslant \cosh R$ .

7. 证明函数 $f(z) = z^2 + 2z + 3$ 在单位圆 $|z| < 1$ 内是单叶的.

提示:对圆内的任二相异点 $z_{1}, z_{2}$ ，证明

$$
\left| \frac {f (z _ {1}) - f (z _ {2})}{z _ {1} - z _ {2}} \right| > 0.
$$

证明: 据定义, 任二相异点 $z_{1}, z_{2}$ 为单位圆 $|z| < 1$ , 有

$$
\begin{array}{r l} \left| \frac {f (z _ {1}) - f (z _ {2})}{z _ {1} - z _ {2}} \right| & = \left| \frac {(z _ {1} ^ {2} + 2 z _ {1} + 3) - (z _ {2} ^ {2} + 2 z _ {2} + 3)}{z _ {1} - z _ {2}} \right| \\ & = | z _ {1} + z _ {2} + 2 | \geqslant 2 - | z _ {1} | - | z _ {2} | > 2 - 1 - 1 = 0, \end{array}
$$

故函数 $f(x)$ 在 $|z|<1$ 内是单叶的.

8. 试证多值函数 $f(z) = \sqrt[4]{(1 - z)^3 (1 + z)}$ 在割去线段 $[-1, 1]$ 的 $z$ 平面上可以分出四个单值解析分支. 求函数在割线上岸取正值的那个分支在点 $z = \pm i$ 的值.

证明: 因为 $f(z)$ 有支点 -1、1，取其支割线 $[-1,1]$ ，作图（图 2-5）.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/b2a424571c20de8bdae32ea26278bc421041204ce2bd6f45b4fb0a903837ee81.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/b954cdbdd9655fe886afb77782fc73af5d85b3fbcc432aab9cba68cacc6397a4.jpg)



图2-5



图2-6


(1) $\Delta c_{1} \arg f(z) = -\frac{\pi}{8}, f(i) = \sqrt{2} e^{-\frac{\pi}{8} i}$ . 

(2) $\Delta c_{2} \arg f(z) = -\frac{11}{8}\pi$ ，或 $\Delta c_{3} \arg f(z) = -\frac{5}{8}\pi, f(-i) = \sqrt{2} e^{\frac{5}{8}\pi i}$ .

9. 已知 $f(z) = \sqrt{(1 - z)(1 + z^2)}$ 在 $z = 0$ 的值为 1. 令 $z$ 描绘路线 OPA (如图 2-6) 点 $A$ 为 2, 试求 $f(z)$ 在点 $A$ 的值.

解: $f(z)$ 的支点为1,±i及∞,此时支割线可取为,沿虚轴割开[-i,i];沿实轴割开[1,+∞]. 路线 OPA 未穿过支割线,记路线 OPA 为C,

$$
\begin{array}{l} \Delta_ {c} \arg f (z) = \frac {1}{2} [ \Delta_ {c} \arg (1 - z) + \\ \Delta_ {c} \arg (z - (- i)) + \Delta_ {c} \arg (z - i) ] \\ = \frac {1}{2} [ 0 + (- \pi) ] = - \frac {\pi}{2}, \end{array}
$$

故 $f(z) = -\sqrt{5}\mathrm{i}.$ 

10. 试证 $f(z) = \sqrt{z(1 - z)}$ 在割去线段 $0 \leqslant \operatorname{Re} z \leqslant 1$ 的 $z$ 平面上能分出两个单值解析分支. 并求出在支割线 $0 \leqslant \operatorname{Re} z \leqslant 1$ 上岸取正值时的那一支在 $z = -1$ 的值, 以及它的二阶导数在 $z = -1$ 的值.

证明： $f(z)$ 的支点为 0 和 1，取支割线 $[0,1]$ （图

2-7), 按复合函数求导法则

$$
f ^ {\prime} (z) = \frac {1}{2} - \frac {f (z)}{z (1 - z)} \frac {\mathrm{d}}{\mathrm{d} z} [ z (1 - z) ]
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/1b023e5e76c52089d5c117d01fd26dacd8c84e308cf199a45f01f2935bd31922.jpg)



图2-7


## 第2章 解析函数

$$
= \frac {1}{2} f (z) \left(\frac {1}{z} - \frac {1}{1 - z}\right),
$$

$$
\begin{array}{r l} f ^ {\prime \prime} (z) & = \frac {1}{2} f ^ {\prime} (z) \left(\frac {1}{z} - \frac {1}{1 - z}\right) + \frac {1}{2} f (z) \left(\frac {1}{z} - \frac {1}{1 - z}\right) ^ {\prime} \\ & = \frac {1}{4} f (z) \left(\frac {1}{z} - \frac {1}{1 - z}\right) ^ {2} - \frac {1}{2} f (z) \left[ \frac {1}{z ^ {2}} + \frac {1}{(1 - z) ^ {2}} \right], \end{array}\tag{①}
$$

取路线 C 如图 2-7 所示.

$$
\Delta_ {C} \arg f (z) = \frac {\pi}{2}, \text {则有} f (- 1) = \sqrt {2} \mathrm{e} ^ {\frac {\pi}{2} \mathrm{i}} \mathrm{e} ^ {\mathrm{i} \cdot \theta} = \sqrt {2} \mathrm{i},\tag{②}
$$

② 代入 ① 得 $f''(-1) = -\frac{\sqrt{2}}{16} \mathrm{i}$ .

## 同步自测题及参考答案

## 同步自测题

1. 指出下列函数 $f(z)$ 的解析性区域, 并求出其导数.

(1) $f(z)=x^{3}-y^{3}+i2x^{2}y^{2};$ 

(2) $\frac{az+b}{cz+d}(c,d$ 中至少有一个不为零).

2. 讨论函数 $f(z)=z\mathrm{Re}z$ 的可导性和解析性.

3. 设 $z = x + \mathrm{i}y$ ，试证函数

$$
w = f (z) = \frac {x}{x ^ {2} + y ^ {2}} - \mathrm{i} \frac {y}{x ^ {2} + y ^ {2}}
$$

除原点外在全复平面解析, 当 $z \neq 0$ 时, 求出 $f'(z)$ .

4. 若 $f(z)$ , $g(z)$ 在单连通区域 D 内解析, $\alpha, \beta \in D$ , 证明 $\int_{\alpha}^{\beta} f(z) g'(z) dz = f(z) g(z) \bigg|_{\alpha}^{\beta} - \int_{\alpha}^{\beta} f'(z) g(z) dz$ .

## 参考答案

1. 解：(1) $u(x, y) = x^3 - y^3, v(x, y) = 2x^2y^2$ 

$$
u _ {x} = 3 x ^ {2}, u _ {y} = - 3 y ^ {2}, v _ {x} = 4 x y ^ {2}, v _ {y} = 4 x ^ {2} y,
$$

此四偏导数在 z 平面上连续,要满足 C. - R. 方程,

必须要 $3x^{2} = 4x^{2}y, 4xy^{2} = 3y^{2}$ 成立，即仅当 $x = 0, y = 0$ 和 $x = \frac{3}{4}, y = \frac{3}{4}$ 时才成立. 故由推论2.3知，此函数仅在点(0,0)及 $\left(\frac{3}{4}, \frac{3}{4}\right)$ 两点可微，从而在

z 平面上处处不解析.

且 $f^{\prime}(0) = (u_{x} + \mathrm{i}v_{x})\mid_{(0,0)} = (3x^{2} + \mathrm{i}4xy^{2})\mid_{(0,0)} = 0,$ 

$$
\begin{array}{r l} f ^ {\prime} \left(\frac {3}{4} + \frac {3}{4} \mathrm{i}\right) & = (u _ {x} + \mathrm{i} v _ {x}) \mid (\frac {3}{4}, \frac {3}{4}) \\ & = (3 x ^ {2} + 4 x y ^ {2} \mathrm{i}) \mid (\frac {3}{4}, \frac {3}{4}) \\ & = \frac {3 ^ {3}}{4 ^ {2}} (1 + \mathrm{i}) = \frac {2 7}{1 6} (1 + \mathrm{i}). \end{array}
$$

(2) $f(z)=\frac{az+b}{cz+d}$ ，当c=0时， $f(z)=\frac{a}{d}z+\frac{b}{d}$ 在复平面上处处解析且 $f'(z)=\frac{a}{d}$ ；当 $c\neq0$ 时， $f(z)$ 为分式函数，在分母不为零处（即 $z\neq-\frac{d}{c}$ ）解析， $f'(z)=\frac{ad-bc}{(cz+d)^2}$ .

2. 解:(方法一)

(1) 因为 $\lim_{\Delta z \to 0} \frac{f(z) - f(0)}{z} = \lim_{z \to 0} \frac{z Re z}{z} = \lim_{z \to 0} Re z = 0$ 

所以 $f(z)$ 在 z = 0 处可导.

(2) 当 $z \neq 0$ 时, 有

$$
\begin{array}{r l} \frac {f (z + \Delta z) - f (z)}{\Delta z} & = \frac {(z + \Delta z) \mathrm{Re} (z + \Delta z) - z \mathrm{Re} z}{\Delta z} \\ & = \frac {z}{\Delta z} [ \mathrm{Re} (z + \Delta z) - \mathrm{Re} z ] + \mathrm{Re} (z + \Delta z) \end{array}
$$

令 $\Delta z = \Delta x + i\Delta y,$ 

于是， $\frac{f(z + \Delta z) - f(z)}{\Delta z} = z\frac{\Delta x}{\Delta x + \mathrm{i}\Delta y} +x + \Delta x.$ 

当 $z + \Delta z$ 沿平行于虚轴方向趋于 $z$ 时（即 $\Delta x = 0, \Delta y \to 0$ ），上述比值其极限为 $x$ ；

当 $z + \Delta z$ 沿平行于实轴方向趋于 $z$ 时（即 $\Delta y = 0, \Delta x \to 0$ ），上述比值其极限为 $z + x$ .

所以当 $z \neq 0$ 时， $\lim_{\Delta z \to 0} \frac{f(z + \Delta z) - f(x)}{\Delta z}$ 不存在.

故 $f(z)$ 在 $z \neq 0$ 时不可导，于是得知 $f(z) = z\mathrm{Re}z$ 仅在原点 $z = 0$ 可导，此外处处不可导，故由解析的定义知 $f(z) = z\mathrm{Re}z$ 在 $z$ 平面上处处不解析。（方法二）令 $z = x + \mathrm{i}y$ ，则 $f(z) = (x + \mathrm{i}y)x = x^2 + \mathrm{i}xy$ 

$$
u (x, y) = x ^ {2}, v (x, y) = x y,
$$

$$
u _ {x} = 2 x, u _ {y} = 0, v _ {x} = y, v _ {y} = x,
$$

此四偏导数在 z 平面连续. 要满足 C. -R. 方程, 必须要 x = y = 0 成立.
即 $f(z) = x^{2} + ixy$ 仅在原点 z = 0 处可导, 从而在 z 平面上处处不解析.

3. 证明: 因 $u = \frac{x}{x^2 + y^2}, v = \frac{-y}{x^2 + y^2} (x, y) \neq (0, 0)$ ,

且

$$
\frac {\partial u}{\partial x} = \frac {y ^ {2} - x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}}, \frac {\partial u}{\partial y} = \frac {- 2 x y}{(x ^ {2} + y ^ {2}) ^ {2}},
$$

$$
\frac {\partial v}{\partial x} = \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}}, \frac {\partial v}{\partial y} = \frac {y ^ {2} - x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}},
$$

上述偏导数显然是连续的,又显然有

$$
\frac {\partial u}{\partial x} = \frac {\partial v}{\partial y}, \frac {\partial u}{\partial y} = - \frac {\partial v}{\partial x},
$$

故 $f(z)$ 在 $z \neq 0$ 可导，即除原点外在全平面解析且 $(z \neq 0)$ 

$$
\begin{array}{r l} f ^ {\prime} (z) & = \frac {\partial u}{\partial x} + \mathrm{i} \frac {\partial v}{\partial x} = \frac {y ^ {2} - x ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} + \mathrm{i} \frac {2 x y}{(x ^ {2} + y ^ {2}) ^ {2}} \\ & = \frac {- (x - \mathrm{i} y) ^ {2}}{(x ^ {2} + y ^ {2}) ^ {2}} = \frac {- (\bar {z}) ^ {2}}{(| z | ^ {2}) ^ {2}} = - \frac {1}{z ^ {2}}. \end{array}
$$

4. 证明: 因为 $f(z), g(z)$ 在单连通区域 $D$ 内解析, 故 $f(z) \cdot g(z)$ 也在 $D$ 内解析, 且

$$
[ f (z) g (z) ] ^ {\prime} = f ^ {\prime} (z) g (z) + f (z) g ^ {\prime} (z)
$$

所以 $f(z) \cdot g(z)$ 是 $f'(z)g(z) + f(z)g'(z)$ 的原函数. 对 $\alpha, \beta \in D$ , 有

$$
\int_ {a} ^ {\beta} \left[ f ^ {\prime} (z) g (z) + f (z) g ^ {\prime} (z) \right] \mathrm{d} z = \left[ f (z) g (z) \right] \Bigg | _ {a} ^ {\beta},
$$

$$
\text {即} \int_ {\alpha} ^ {\beta} f (z) g ^ {\prime} (z) \mathrm{d} z = f (z) g (z) \Big | _ {\alpha} ^ {\beta} - \int_ {\alpha} ^ {\beta} f ^ {\prime} (z) g (z) \mathrm{d} z.
$$

# 第3章 复变函数的积分

## 本章知识结构及内容小结

【本章知识结构】

复积分定义

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/00afe4bb496a81485646bc9b90e42a537a8f0b08e71c2f37a3545eba43afe767.jpg)


摩勒拉(Morera)定理

## 第3章 复变函数的积分

## 【本章内容小结】

## 1. 复积分的概念及其简单性质

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复积分的定义</td><td>定义3.1 设有向曲线<eq>C: z = z(t), (a \leqslant t \leqslant \beta)</eq>以<eq>a = z(\alpha)</eq>为起点,<eq>b = z(\beta)</eq>为终点,<eq>f(z)</eq>沿C有定义,顺着C从a到b的方向在C上取分点:<eq>a = z_0, z_1, \cdots, z_{n-1}, z_n = b</eq>.把曲线C分成若干个弧段,在从<eq>z_{k-1}</eq>到<eq>z_k(k=1,2,\cdots,n)</eq>的每一弧段上任取一点<eq>\xi_k</eq>作成和数 <eq>S_n = \sum_{k=1}^{n} f(\xi_k) \Delta z_k</eq>.其中<eq>\Delta z_k = z_k - z_{k-1}</eq>当分点无限增多,而这些弧段长度的最大值趋于零时,如果和数<eq>S_n</eq>的极限存在且等于J,则称<eq>f(z)</eq>沿C(从a到b)可积,而称J为<eq>f(z)</eq>沿C(从a到b)的积分,并以记号<eq>\int_c f(z) dz</eq>表示<eq>J = \int_c f(z) dz</eq></td><td>I.<eq>\int_c f(z) dz</eq>表示沿C的正方向的积分,<eq>\int_c f(z) dz</eq>表示沿C的负方向的积分.II.如果J存在,我们一般不能把J写成<eq>\int_a^b f(z) dz</eq>的形式,因为J的值不仅和a,b有关,而且和积分路径C有关.III.f(z)沿曲线C可积的必要条件为<eq>f(z)</eq>沿C有界.</td></tr><tr><td>复积分的计算</td><td>1. 定理3.1 若函数<eq>f(z) = u(x,y) + iv(x,y)</eq>沿曲线C连续,则<eq>f(z)</eq>沿C可积,且<eq>\int_c f(z) dz = \int_c u dx - v dy + i \int_c v dx + u dy</eq>.2. 设有光滑曲线<eq>C: z = z(t) = x(t) + iy(t), (\alpha \leqslant t \leqslant \beta)</eq>,又设<eq>f(z)</eq>沿C连续.令<eq>f[z(t)] = u[x(t), y(t)] + iv[x(t), y(t)] = u(t) + iv(t)</eq>则<eq>\int_c f(z) dz = \int_a^\beta f[z(t)] z&#x27;(t) dt</eq>此方法称为参数方程法.</td><td>定理3.1说明复积分的计算问题可以转化为两个二元实函数的曲线积分的计算问题.定理3.1中公式可以在形式上看成函数<eq>f(z) = u + iv</eq>与微分<eq>dz = dx + idy</eq>相乘后得到的.这样看,便于记忆.</td></tr></table>

## 第③章 复变函数的积分

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复积分的基本性质</td><td>1.设函数<eq>f(z),g(z)</eq>沿曲线<eq>C</eq>连续,则有下列与数学分析中的曲线积分相类似的性质:(1)<eq>\int_{C}af(z)\mathrm{d}z=a\int_{C}f(z)\mathrm{d}z,a</eq>是复常数;(2)<eq>\int_{C}[f(z)+g(z)]\mathrm{d}z=\int_{C}f(z)\mathrm{d}z+\int_{C}g(z)\mathrm{d}z</eq>;(3)<eq>\int_{C}f(z)\mathrm{d}z=\int_{C_1}f(z)\mathrm{d}z+\int_{C_2}f(z)\mathrm{d}z</eq>,其中<eq>C</eq>由曲线<eq>C_1</eq>和<eq>C_2</eq>衔接而成;(4)<eq>\int_{C^-}f(z)\mathrm{d}z=-\int_{C}f(z)\mathrm{d}z</eq>;(5)<eq>\left|\int_{C}f(z)\mathrm{d}z\right|\leqslant\int_{C}|f(z)||dz|=\int_{C}|f(z)|ds.</eq>2.定理3.2(积分估值)若沿曲线<eq>C</eq>,函数<eq>f(z)</eq>连续,且有正数<eq>M</eq>使<eq>|f(z)|\leqslant M,L</eq>为<eq>C</eq>之长,则<eq>\left|\int_{C}f(z)\mathrm{d}z\right|\leqslant ML.</eq></td><td>数学分析中的积分中值定理,不能直接推广到复积分上来.</td></tr></table>

## 2. 柯西积分定理

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>柯西积分定理</td><td>定理3.3 设函数<eq>f(z)</eq>在<eq>z</eq>平面上的单连通区域<eq>D</eq>内解析,<eq>C</eq>为<eq>D</eq>内任一条周线,则<eq>\int_{C}f(z)\mathrm{d}z=0</eq>.定理3.4 设函数<eq>f(z)</eq>在<eq>z</eq>平面上的单连通区域<eq>D</eq>内解析,<eq>C</eq>为<eq>D</eq>内任一闭曲线(不必是简单的),则<eq>\int_{C}f(z)\mathrm{d}z=0</eq>.定理3.5 设函数<eq>f(z)</eq>在<eq>z</eq>平面上的单连通区域<eq>D</eq>内解析,则<eq>f(z)</eq>在<eq>D</eq>内积分与路径无关.即对<eq>D</eq>内任意两点<eq>z_0</eq>和<eq>z_1</eq>,积分<eq>\int_{z_0}^{z_1}f(z)\mathrm{d}z</eq>之值,不依赖于<eq>D</eq>内连线起点<eq>z_0</eq>与终点<eq>z_1</eq>的曲线.</td><td></td></tr></table>

## 第3章 复变函数的积分

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>不定积分</td><td>1.定理3.6 设<eq>f(z)</eq>在单连通区域<eq>D</eq>内解析,则由(3.5)定义的函数<eq>F(z)</eq>在<eq>D</eq>内解析,且<eq>F&#x27;(z)=f(z)</eq>.定理3.7 设(1)<eq>f(z)</eq>在单连通区域<eq>D</eq>内连续.(2)<eq>\int_{C}f(\xi)d\xi</eq>沿区域<eq>D</eq>内任一条周线<eq>C</eq>的积分为零,则函数<eq>F(z)=\int_{z_0}^z f(\xi)d\xi(z_0</eq>为<eq>D</eq>内一定点)在<eq>D</eq>内解析,且<eq>F&#x27;(z)=f(z)</eq>(<eq>z\in D</eq>)2.定义3.2 在区域<eq>D</eq>内,如果函数<eq>f(z)</eq>连续,则称符合条件<eq>\Phi&#x27;(z)=f(z)</eq>(<eq>z\in D</eq>)的函数<eq>\Phi(z)</eq>为<eq>f(z)</eq>的一个不定积分或原函数(显然<eq>\Phi(z)</eq>必在<eq>D</eq>内解析).定理3.8 在定理3.6及定理3.7的条件下,如果<eq>\Phi(z)</eq>为<eq>f(z)</eq>在单连通区域<eq>D</eq>内的任意一个原函数,则<eq>\int_{z_0}^z f(\zeta)d\xi=\Phi(z)-\Phi(z_0)</eq>(<eq>z,z_0\in D</eq>).</td><td></td></tr><tr><td>柯西积分定理的推广</td><td>1.定理3.3′设<eq>C</eq>是一条周线,<eq>D</eq>是<eq>C</eq>的内部,<eq>f(z)</eq>在闭区域<eq>\overline{D}=D+C</eq>上解析,则<eq>\int_{C}f(z)=0</eq>.定理3.9 设<eq>C</eq>是一条周线,<eq>D</eq>是<eq>C</eq>的内部,<eq>f(z)</eq>在<eq>D</eq>内解析,在<eq>\overline{D}=D+C</eq>上连续,则<eq>\int_{C}f(z)dz=0</eq>.2.定义3.3 考虑<eq>n+1</eq>条周线<eq>C_0,C_1,\cdots,C_n</eq>,其中<eq>C_1,C_2,\cdots,C_n</eq>中每一条都在其余各条的外部,而它们又全都在<eq>C_0</eq>的内部,在<eq>C_0</eq>的内部同时<eq>C_1,C_2,\cdots,C_n</eq>外部的点集构成一个有界的<eq>n+1</eq>连通区域<eq>D</eq>,以<eq>C_0,C_1,C_2,\cdots,C_n</eq>为它的边界,在这种情况下,我们称区域<eq>D</eq>的边界是一条复周线.<eq>C=C_0+C_1+C_2+\cdots+C_n</eq>它包括取正方向的<eq>C_0</eq>,以及取负方向的<eq>C_1,C_2,\cdots,C_n</eq>,换句话说,假如观察者沿复周线<eq>C</eq>的正方向绕行时,区域<eq>D</eq>的点总在它的左手边.</td><td>I.容易证明柯西积分定理3.3是定理3.3′等价,定理3.3,定理3.3′及定理3.9统称为柯西积分定理.II.定理3.10将柯西积分定理从以一条(单)周线为边界的有界单连通区域,推广到以多条周线组成的“复周线”为边界的有界多连通区域.</td></tr></table>

## 第3章 复变函数的积分

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>柯西积分定理的推广</td><td>3. 定理 3.10 设 <eq>D</eq> 是由复周线 <eq>C = C_0 + C_1^-</eq><eq>+\cdots+C_n^-</eq> 所围成的有界多连通区域,<eq>f(z)</eq> 在 <eq>D</eq> 内解析,在 <eq>\overline{D}=D+C</eq> 上连续,则:<eq>\int_{C}f(z)\mathrm{d}z=0</eq>,或写成<eq>\int_{C_0}f(z)\mathrm{d}z=\int_{C_1}f(z)\mathrm{d}z+\cdots+\int_{C_n}f(z)\mathrm{d}z</eq>(沿外边界积分等于沿内边界积分之和)</td><td></td></tr></table>

## 3. 柯西积分公式及其推论

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>柯西积分公式</td><td>1.定理3.11 设区域D的边界是周线(或复周线)C,函数f(z)在D内解析,在<eq>\overline{D} = D + C</eq>上连续,则有<eq>f(z) = \frac{1}{2\pi\mathrm{i}}\int_{C}\frac{f(\zeta)}{\zeta - z}\mathrm{d}\zeta \quad (z \in D)</eq>此即为柯西积分公式.2.由定理3.11的特殊情形,有如下的解析函数平均值定理.定理3.12 如果函数f(z)在圆<eq>|\zeta - z_0| &lt; R</eq>内解析,在闭圆<eq>|\zeta - z_0| \leqslant R</eq>上连续,则<eq>f(z_0) = \frac{1}{2\pi}\int_{0}^{2\pi}f(z_0 + \mathrm{Re}^{\mathrm{i}\varphi})\mathrm{d}\varphi</eq>.即f(z)在圆心<eq>z_0</eq>的值等于它在圆周上的值的算术平均数.</td><td>I.定理3.11中柯西积分公式,是解析函数的积分表达式,因而是今后我们研究解析函数各种局部性质的重要工具.II.柯西积分公式可以改写成<eq>\int_{C}\frac{f(\zeta)}{\zeta - z}\mathrm{d}\zeta = 2\pi\mathrm{i}f(z) \quad (z \in D)</eq>.借此公式,可以计算某些周线积分.III.在两种情形的柯西积分公式中,<eq>\zeta = z</eq>是被积函数<eq>F(\zeta) = \frac{f(\zeta)}{\zeta - z}</eq>在C内部的唯一奇点,如果给定的积分被积函数F(ζ)在C内部有两个以上奇点,就不能直接应用柯西积分公式.</td></tr><tr><td>解析函数的无穷可微性(I)</td><td>1.定理3.13 在定理3.10的条件下,函数f(z)在区域D内有各阶导数,且有<eq>f^{(n)}(z) = \frac{n!}{2\pi\mathrm{i}}\int_{C}\frac{f(\xi)}{(\xi - z)^{n+1}}\mathrm{d}\xi</eq><eq>(z \in D, n = 1,2,\cdots)</eq>这是一个用解析函数f(z)的边界值表示其各阶导函数内部值的积分公式.</td><td>I.定理3.13中的公式可改写成<eq>\int_{C}\frac{f(\zeta)}{(\zeta - z)^{n+1}}\mathrm{d}\zeta = \frac{2\pi\mathrm{i}}{n!}f^{(n)}(z)</eq><eq>(z \in D, n = 1,2,\cdots)</eq>,应用此公式,可以计算一些周线的积分.II.<eq>\zeta = z</eq>是被积函数F(ζ)在C内部的唯一奇点,如果F(ζ)在C内部有两个以上的奇点,就不能直接应用.</td></tr></table>

## 第③章 复变函数的积分

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>解析函数的无穷可微性(II)</td><td>2.定理3.14 设<eq>f(z)</eq>在区域D内解析,则<eq>f(z)</eq>在D内具有各阶导数,并且它们也都在D内解析.3.定理3.15 函数<eq>f(z)=u(x,y)+iv(x,y)</eq>在区域D内解析的充要条件是(1)<eq>u_x,u_y,v_x,v_y</eq>在D内连续;(2)<eq>u(x,y),v(x,y)</eq>在D内满足C.-R.方程.</td><td>III.定理3.14说明,只要<eq>f(z)</eq>在区域D内解析,(仅假设<eq>f&#x27;(z)</eq>在D内存在),就可推出<eq>f(z)</eq>的各阶导数在D内存在且连续.而在数学分析中,由<eq>f&#x27;(z)</eq>在<eq>[a,b]</eq>上存在且连续,还不能推出<eq>f&#x27;&#x27;(z)</eq>在<eq>[a,b]</eq>上存在,这就是复变函数较之实变函数优越的地方.</td></tr><tr><td>柯西不等式与刘维尔(Liouville)定理</td><td>1.柯西不等式 设函数<eq>f(z)</eq>在区域D内解析,a为D内一点,以a为心作圆周<eq>\gamma:|\zeta-a|=R</eq>,只要<eq>\gamma</eq>及其内部均含于D,则有<eq>|f^{(n)}(a)|\leqslant\frac{n!M(R)}{R^n}</eq>,其中<eq>M(R)=\max_{|z-a|=R}|f(z)|</eq>,<eq>n=1,2,\cdots</eq>.2.刘维尔定理 有界整函数<eq>f(z)</eq>必为常数.</td><td>I.柯西不等式是对解析函数各阶导数模的估计式,说明解析函数在解析点a的各阶导数的估计与它的解析区域的大小密切相关.II.刘维尔(Liouville)定理的逆也真,即常数是有界整函数;此定理的逆否定理为:非常数的整函数必无界.</td></tr><tr><td>摩勒拉(Morera)定理</td><td>1.定理3.16 若函数<eq>f(z)</eq>在单连通区域D内连续,且对D内的任一周线C,有<eq>\int_{C}f(z)\mathrm{d}z=0</eq>,则<eq>f(z)</eq>在D内解析.2.定理3.17 函数<eq>f(z)</eq>在区域G内解析的充要条件是(1)<eq>f(z)</eq>在G内连续;(2)对任一周线C,只要C及其内部全含于G内,就有<eq>\int_{C}f(z)\mathrm{d}z=0</eq>.这个定理是刻画解析函数的第三个等价定理.</td><td></td></tr></table>

## 第③章 复变函数的积分

## 4. 解析函数与调和函数的关系

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>调和函数</td><td>1.定义3.5如果二元实函数<eq>H(x,y)</eq>在区域<eq>D</eq>内有二阶连续偏导数,且满足拉普拉斯方程<eq>\Delta H=0</eq>,则称<eq>H(x,y)</eq>为区域<eq>D</eq>内的调和函数。2.定义3.6在区域<eq>D</eq>内满足C.-R.方程<eq>\frac{\partial u}{\partial x}=\frac{\partial v}{\partial y},\frac{\partial u}{\partial y}=-\frac{\partial v}{\partial x}</eq>,的两个调和函数<eq>u,v</eq>中,<eq>v</eq>称为<eq>u</eq>在区域<eq>D</eq>内的共轭调和函数。</td><td><eq>v</eq>的共轭调和函数为<eq>-u</eq>。</td></tr><tr><td>解析与调和关系</td><td>1.定理3.18若<eq>f(z)=u(x,y)+iv(x,y)</eq>在区域<eq>D</eq>内解析,则在区域<eq>D</eq>内<eq>v(x,y)</eq>必为<eq>u(x,y)</eq>的共轭调和函数。2.定理3.19设<eq>u(x,y)</eq>是在单连通区域<eq>D</eq>内的调和函数,则存在由<eq>v(x,y)=\int_{(x_0,y_0)}^{(x,y)}-\frac{\partial u}{\partial y}\mathrm{d}x+\frac{\partial u}{\partial x}\mathrm{d}y+C</eq>所确定的<eq>v(x,y)</eq>使<eq>u+iv=f(z)</eq>是<eq>D</eq>内的解析函数,其中<eq>(x_0,y_0)</eq>是<eq>D</eq>内定点,<eq>(x,y)</eq>是<eq>D</eq>内的动点,<eq>C</eq>是一个任意常数,积分与路径无关。</td><td>I.如单连通区域<eq>D</eq>包含原点,则定理3.19中<eq>v(x,y)</eq>中<eq>(x_0,y_0)</eq>。显然,可取成原点<eq>(0,0)</eq>;如<eq>D</eq>非单连通区域,则积分<eq>v(x,y)</eq>得到一个多值函数。II.刻画解析函数的又一等价定理<eq>f(z)=u(x,y)+iv(x,y)</eq>在区域<eq>D</eq>内解析定理3.16<eq>\Leftrightarrow</eq>在区域<eq>D</eq>内<eq>v(x,y)</eq>是<eq>u(x,y)</eq>的共轭调和函数。III.已知虚部<eq>v(x,y)</eq>求实部<eq>u(x,y)</eq>的方法类似。</td></tr></table>

## 5. 重点、难点与考点

<table><tr><td>重点</td><td>复积分的概念及计算.</td></tr><tr><td>难点</td><td>柯西积分公式的应用.</td></tr><tr><td>考点</td><td>复积分的计算及积分公式的应用.</td></tr></table>

## 经典例题解析

## 基本题型 I: 复积分的计算

例1 计算下列各复积分：

(1) $\int_{C} |z| \mathrm{d}z$ ，其中 $C$ 为自原点到 $1 + \mathrm{i}$ 的直线段.

(2) $\int_{C}(z^{2}+\sin z)\mathrm{d}z,$ 

其中 C 为摆线: $x = a(\theta - \sin \theta)$ , $y = a(1 - \cos \theta)$ 从 $\theta = 0$ 到 $\theta = 2\pi$ 的一段.

(3) $\frac{1}{2\pi\mathrm{i}}\int_{C}\frac{\mathrm{e}^{z}}{z(1 - z)^{3}}\mathrm{d}z$ ，其中 $C$ 为不通过0与1的周线.

【思路探索】本章复积分计算主要有以下几种方法：

① 当给定起点、终点的积分路径,通常有两种思路:

(i) 复 Newton-Leibnitz 公式, 找到被积函数的原函数, 但要看被积函数是否在某一个包含起点、终点在内的单连通区域内解析;

（ii）若积分路径参数方程易写出，可采用参数方程法，写出路径参数方程，确定起点和终点所对应的参数值，从而确定积分的上、下限.

② 周线或复周线积分的计算, 可先判断被积函数在复(周)线内部有无奇点. 若有奇点, 先借助复周线 Cauchy 积分定理挖去, 再利用 Cauchy 积分定理或 Cauchy 积分公式相关结论来计算.

解:(1) C 的参数方程为: $z = t + it, 0 \leqslant t \leqslant 1$ ,

$\mathrm{dz} = (1 + \mathrm{i})\mathrm{dt}, |z| = |t + \mathrm{i}t| = \sqrt{2} t$ （因为 $t > 0$ ）

所以 $\int_{C}|z|\mathrm{d}z = \int_{0}^{1}\sqrt{2} t(1 + \mathrm{i})\mathrm{d}t$ $= \sqrt{2}(1 + \mathrm{i})\int_{0}^{1}t\mathrm{d}t = \frac{\sqrt{2}}{2} (1 + \mathrm{i}).$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/a8fec5b4ef86366d7f528acdaea6c45b360d8906120162f1b273869617691bd9.jpg)


$$
\int_ {C} (z ^ {2} + \sin z) \mathrm{d} z
$$

$$
= \int_ {0} ^ {2 \pi a} (x ^ {2} + \sin x) \mathrm{d} x = \left(\frac {1}{3} x ^ {3} - \cos x\right) \Bigg | _ {0} ^ {2 \pi a}
$$

图3-1

$$
= \frac {8}{3} \pi^ {3} a ^ {3} - \cos (2 \pi a) + 1.
$$

(3) 分别就点 0,1 与 C 的各种不同位置关系, 利用 Cauchy 积分定理、Cauchy 积分公式与高阶求导公式来计算.

（Ⅰ）若点0,1均不在C内部时，如图3-2所示.

则被积函数 $f(z) = \frac{\mathrm{e}^z}{z(1 - z)^3}$ 在以 $C$ 为边界的有界闭域 $\overline{D}$ 上解析，由Cauchy积分定理

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/28c5ed09821328f434d1e445098de1dd18dee7abd749ab2129aa3aa4631bf826.jpg)



图3-2


## 第3章 复变函数的积分

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z = 0.
$$

(Ⅱ) 若点 O 在 C 内部, 而点 1 在 C 外部时, 如图 3-3 所示.

则被积函数 $f(z) = \frac{\mathrm{e}^z}{z(1 - z)^3}$ 在 $C$ 内部除了奇点 $z = 0$ 外解析，以 $z = 0$ 为心， $\rho$ 为半径作充分小的圆 $C_0: |z| = \rho$ ，则由复周线 $C + C_0^-$ 的Cauchy积分定理与Cauchy积分公式，知

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/ba0cc8a5b1ea124dedcbca30cd26beb17a14112679bc94abc798862bb962ffa8.jpg)


$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{i}} \int_ {c _ {0}} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z \\ & = \frac {1}{2 \pi \mathrm{i}} \int_ {c _ {0}} \frac {\overline {{(1 - z) ^ {3}}}}{z} \mathrm{d} z \\ & = \left. \frac {\mathrm{e} ^ {z}}{(1 - z) ^ {3}} \right| _ {z = 0} = 1. \end{array}
$$


图3-3


（Ⅲ）若 z=1 在 C 的内部，而点 z=0 在 C 的外部，如图 3-4 所示. 同理有

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{i}} \int_ {c _ {1}} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z \\ & = - \frac {1}{2 \pi \mathrm{i}} \int_ {c _ {1}} \frac {\frac {\mathrm{e} ^ {z}}{z}}{(z - 1) ^ {3}} \mathrm{d} z \\ & = - \left. \frac {1}{2 !} \left(\frac {\mathrm{e} ^ {z}}{z}\right) ^ {\prime \prime} \right| _ {z = 1} \\ & = - \frac {\mathrm{e}}{2}. \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/297dc65c67ad1e8a5862b3382e4a4402ae58ff697e62ebf30b3badfee290471c.jpg)



图3-4


(Ⅳ) 若 z=0 与 z=1 均在 C 内部, 如图 3-5 所示. 则由复周线 $C+C_{0}^{-}+C_{1}^{-}$ 的 Cauchy 积分定理, 知

$$
\begin{array}{l} \frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z \\ = \frac {1}{2 \pi \mathrm{i}} \int_ {C _ {0}} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z + \frac {1}{2 \pi \mathrm{i}} \int_ {C _ {1}} \frac {\mathrm{e} ^ {z}}{z (1 - z) ^ {3}} \mathrm{d} z \\ = 1 - \frac {\mathrm{e}}{2}. \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/255655b50e6b67bebd02d724bd7d1cc57f0fe9f7e062360c9679ab7b45fbf0c8.jpg)


基本题型Ⅱ:由复积分证明实积分结论

例2 由积分 $\int_{C:|z|=1} \frac{\left(z+\frac{1}{z}\right)^{2n}}{z} dz$ 之值 求证: $\int_{0}^{2\pi} (\cos \theta)^{2n} d\theta = 2\pi \cdot \frac{(2n-1)!!}{(2n)!!}$ .

图3-5

【思路探索】一方面复积分直接利用有关公式和定理可以计算；另一方面复积分也可借助于参数方程法计算,从而转化成定积分,两种方法结果作比较就可得证.
证明:令 $f(z)=(1+z^{2})^{2n}$ , 由高阶求导公式, 得 $\int_{C:|z|=1}\frac{\left(z+\frac{1}{z}\right)^{2n}}{z}\mathrm{d}z$ $=\int_{C:|z|=1}\frac{(1+z^{2})^{2n}}{z^{2n+1}}\mathrm{d}z$ $=\frac{2\pi\mathrm{i}}{(2n)!}f^{(2n)}(0).$ 而二项式公式给出 $f(z)=1+2nz^{2}+\frac{2n(2n-1)}{2!}z^{4}+\cdots+\frac{2n(2n-1)\cdots[2n-(n-1)]}{n!}z^{2n}+\cdots+z^{4n},$ 因而 $f^{(2n)}(0)=\frac{2n(2n-1)\cdots[2n-(n-1)]}{n!}(2n),$ 从而 $\int_{C:|z|=1}\frac{\left(z+\frac{1}{z}\right)^{2n}}{z}\mathrm{d}z=2\pi\mathrm{i}\frac{2n(2n-1)\cdots[2n-(n-1)]}{n!}.$ 另一方面，C 的参数方程为 C: $z = e^{i\theta}, 0 \leqslant \theta \leqslant 2\pi.$ 则 $\int_{C:|z|=1}\frac{\left(z+\frac{1}{z}\right)^{2n}}{z}\mathrm{d}z=\int_{0}^{2\pi}\frac{\left(\mathrm{e}^{\mathrm{i}\theta}+\mathrm{e}^{-\mathrm{i}\theta}\right)^{2n}}{\mathrm{e}^{\mathrm{i}\theta}}\cdot\mathrm{i}\mathrm{e}^{\mathrm{i}\theta}\mathrm{d}\theta$ $=2^{2n}\mathrm{i}\int_{0}^{2\pi}(\cos\theta)^{2n}\mathrm{d}\theta,$ 比较①与②即得 $\int_{0}^{2\pi}(\cos\theta)^{2n}\mathrm{d}\theta=2\pi\cdot\frac{(2n)!}{(2^{n}n!)(2^{n}n!)}=2\pi\cdot\frac{(2n-1)!!}{(2n)!!}.$ 

基本题型 Ⅲ: 有关复积分不等式的证明

## 例3 求证下列不等式：

(1) $\left|\int_{\Gamma}(x^2 +\mathrm{i}y^2)\mathrm{d}z\right| \leqslant 2,\Gamma$ 为连结点一i到i的直线段.

(2) $\left|\int_{\mathrm{e}}\mathrm{e}^{\mathrm{i}z}\mathrm{d}z\right| < \pi$ ，其中 $C$ 为圆周 $|z| = R$ 的上半圆周从 $R$ 到一 $R.$ 

【思路探索】 复积分不等式的证明有以下几种方法：

① 复积分不等式性质放缩；② 积分估值定理；③ Cauchy 不等式.

可根据题目特点,适当选择恰当方法.

解:(1) $\Gamma$ 的参数方程为: $z = it, t \in [-1, 1]$ 

从而 $|x^{2} + \mathrm{i}y^{2}| = |\mathrm{i}y^{2}| = |\mathrm{i}t^{2}| \leqslant 1.$ 

而 $\Gamma$ 的长度为 2, 于是由积分估值定理有

$$
\left| \int_ {\Gamma} (x ^ {2} + \mathrm{i} y ^ {2}) \mathrm{d} z \right| \leqslant 1 \cdot 2 = 2.
$$

(2) $C$ 的参数方程为: $z = \mathrm{e}^{\mathrm{i}\theta}, 0 \leqslant \theta \leqslant \pi$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/0642d69b29c545aba26cea5d32ab8a1b123a187ae64d149d79b485b918cdae70.jpg)



图3-5


## 第③章 复变函数的积分

从而 $\left|\int_{C}e^{iz}dz\right|\leqslant\int_{C}|e^{iz}||dz|$ $=\int_{0}^{\pi}e^{-R\sin\theta}Rd\theta$ $\leqslant2\int_{0}^{\frac{\pi}{2}}e^{-\frac{2}{\pi}R\theta}Rd\theta$ $=-\pi e^{-\frac{2R}{\pi}\theta}\bigg|_{0}^{\frac{\pi}{2}}=\pi(1-e^{-R})<\pi.$ 

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/3a5feb8a967295daef4eff69d073765455458e2c7c5649d3e169f3bfaa59f891.jpg)



图3-6


基本题型 IV: Liouville 定理的运用

例 4 Liouville 定理的几何意义是: 非常数整函数的

值不能全含于一圆之内,试证非常数整函数的值不能全含于一圆之外.

【思路探索】用 Liouville 定理解决题目时,需要满足两个条件:①整函数;②有界.通常情况下都需要构造一个新的有界整函数,利用反证法来证明.

证明:(反证法)假设函数 $f(z)$ 值全含于某一圆周 $|w|=R$ 之外, 即对任何 z, 都有

$$
\mid f (z) \mid > R \quad (R > 0).
$$

下面考虑函数, $g(z)=\frac{1}{f(z)}$ ,

即可得到与 Liouville 定理矛盾.

基本题型 V: 由解析函数的实部(虚部)求出解析函数表达式

例5 已知 $u(x,y) = x^3 + 6x^2y - 3xy^2 - 2y^3$ ，求解析函数 $f(z) = u + \mathrm{i}v$ ，使满足条件 $f(0) = 0$ .

【思路探索】此类题目主要是借助于 C. - R. 方程计算线性积分来.

解:(1) $u_{x}=3x^{2}+12xy-3y^{2},u_{xx}=6x+12y,$ 

$$
u _ {y} = 6 x ^ {2} - 6 x y - 6 y ^ {2}, u _ {y y} = - 6 x - 1 2 y.
$$

在 z 平面上 $u(x,y)$ 有二阶连续偏导数，且满足 $u_{xx} + u_{yy} = 0$ ，故 $u(x,y)$ 在 C 上调和.

$$
\begin{array}{r l} & {( \text {法一}) \mathrm{d} v = v _ {x} \mathrm{d} x + v _ {y} \mathrm{d} y \xlongequal {\mathrm{C.} - \mathrm{R.}} u _ {y} \mathrm{d} x + u _ {x} \mathrm{d} y} \\ & {\Rightarrow v (x, y) = \int_ {(0, 0)} ^ {(x, y)} - (6 x ^ {2} - 6 x y - 6 y ^ {2}) \mathrm{d} x + (3 x ^ {2} + 1 2 x y - 3 y ^ {2}) \mathrm{d} y} \\ & {\qquad = \int_ {0} ^ {x} (- 6 x ^ {2}) \mathrm{d} x + \int_ {0} ^ {y} (3 x ^ {2} + 1 2 x y - 3 y ^ {2}) \mathrm{d} y} \\ & {\qquad = - 2 x ^ {3} + 3 x ^ {2} y + 6 x y ^ {2} - y ^ {3} + C,} \end{array}
$$

$$
\text {而} f (z) = u + \mathrm{i} v = x ^ {3} + 6 x ^ {2} y - 3 x y ^ {2} - 2 y ^ {3} + \mathrm{i} (- 2 x ^ {3} + 3 x ^ {2} y + 6 x y ^ {2} - y ^ {3} + C)
$$

令 $x = z, y = 0$ ，则 $f(z) = z^3 - 2\mathrm{i}z^3 + \mathrm{i}C = (1 - 2\mathrm{i})z^3 + \mathrm{i}C.$ 

由条件 $f(0) = 0$ ，得 $C = 0$ ，从而 $f(z) = (1 - 2\mathrm{i})z^3.$ 

(法二) $dv = v_{x}dx + v_{y}dy \stackrel{C.-R.}{=} u_{y}dx + u_{x}dy$ $\Rightarrow v=\int-u_{y}dx+\psi(y)$ （两端对 x 积分，视 y 为参数）

$$
\begin{array}{r l} & {= \int (- 6 x ^ {2} + 6 x y + 6 y ^ {2}) \mathrm{d} x + \psi (y)} \\ & {= - 2 x ^ {3} + 3 x ^ {2} y + 6 x y ^ {2} + \psi (y).} \\ & {3 x ^ {2} + 1 2 x y - 3 y ^ {2} = u _ {x} = v _ {y} = 3 x ^ {2} + 1 2 x y + \psi^ {\prime} (y)} \\ & {\Rightarrow \psi^ {\prime} (y) = - 3 y ^ {2} \Rightarrow \psi (y) = - 3 \int y ^ {2} \mathrm{d} y + C = - y ^ {3} + C,} \\ & {\text {从而} v (x, y) = - 2 x ^ {3} + 3 x ^ {2} y + 6 x y ^ {2} - y ^ {3} + C (\text {下同法一}).} \end{array}
$$

## 本章教材习题全解

## (一)

1. 计算积分 $\int_{C} (x - y + \mathrm{i}x^{2}) \mathrm{d}z$ ，积分路径 $C$ 是连接由 0 到 $1 + \mathrm{i}$ 的直线段。

解: C 的参数方程为: $z = t + it, t \in [0,1]$ ,

于是

$$
\begin{array}{r l} \int_ {C} (x - y + \mathrm{i} x ^ {2}) \mathrm{d} z & = \int_ {0} ^ {1} (t - t + \mathrm{i} t ^ {2}) \mathrm{d} (t + \mathrm{i} t) \\ & = (1 + \mathrm{i}) \mathrm{i} \int_ {0} ^ {1} t ^ {2} \mathrm{d} t \\ & = (\mathrm{i} - 1) \cdot \left. \frac {t ^ {3}}{3} \right| _ {0} ^ {1} \\ & = - \frac {1 - \mathrm{i}}{3}. \end{array}
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/35ef4750fd28eb80bbfdeacd1427e916d79f75249d099a779f199b164e937fb3.jpg)



图3-7


2. 计算积分 $\int_{-1}^{1}|z|\mathrm{d}z$ ，积分路径是(1)直线段；(2)上半单位圆周；(3)下半单位圆周.

解：(1) $C: z = t, -1 \leqslant t \leqslant 1$ ，因此 $\int_{C} |z| \mathrm{d}z = \int_{-1}^{1} |t| \mathrm{d}t = 1$ .

(2) $C: z = \mathrm{e}^{\mathrm{i}\theta}, \theta$ 是从 $\pi$ 变到 0, 因此

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/8c8186c66ac57890ffea21a0c93841554d3f66b3eaf95b45153d103c5291a796.jpg)



图3-8


$$
\int_ {C} | z | \mathrm{d} z = \int_ {\pi} ^ {0} \mathrm{de} ^ {\mathrm{i} \theta} = \mathrm{i} \int_ {\pi} ^ {0} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta = \mathrm{i} \int_ {\pi} ^ {0} (\cos \theta + \mathrm{i} \sin \theta) \mathrm{d} \theta = 2.
$$

(3) 下半圆周方程为 $z = e^{i\theta}, \pi \leqslant \theta \leqslant 2\pi$ ，则

$$
\int_ {- 1} ^ {1} | z | \mathrm{d} z = \int_ {\pi} ^ {2 \pi} \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta = \left. \mathrm{e} ^ {\mathrm{i} \theta} \right| _ {\pi} ^ {2 \pi} = 2.
$$

3. 利用积分估值,证明

(1) $\left|\int_{C}(x^{2}+\mathrm{i}y^{2})\mathrm{d}z\right|\leqslant2$ ，其中C是连接-i到i的直线段；
(2) $\left|\int_{C}(x^{2}+ \mathrm{i}y^{2})\mathrm{d}z\right|\leqslant\pi$ ，其中C是连接-i到i的右半圆周.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/ba16a1602372d16070faa9f5df61e96fa33bfd652f9ffb8f34eca594ea8d0d66.jpg)



图3-9


证明:(1) $C:z=i t,-1\leqslant t\leqslant1,$ 

因为 $|f(z)| = |x^2 + \mathrm{i}y^2| = |\mathrm{i}t^2| = t^2 \leqslant 1$ ，而积分路径长为 $|\mathrm{i} - (-\mathrm{i})| = 2$ ，故 $\left|\int_{C}(x^2 + \mathrm{i}y^2) \mathrm{d}z\right| \leqslant 1 \times 2 = 2.$ (2) $C: z = \mathrm{e}^{\mathrm{i}\theta}, -\frac{\pi}{2} \leqslant \theta \leqslant \frac{\pi}{2}$ ,

而 $|f(z)| = |x^2 + \mathrm{i}y^2| = \sqrt{x^4 + y^4} \leqslant x^2 + y^2 = 1$ ，右半圆周长为 $\pi$ 所以 $\left|\int_{-i}^{i}(x^2 + \mathrm{i}y^2) \mathrm{d}z\right| \leqslant 1 \cdot \pi = \pi.$ 

4. 不用计算,验证下列积分之值为零,其中 C 均为单位圆周 $\left| z \right| = 1$ .

(1) $\int_{c} \frac{\mathrm{d}z}{\cos z}$ ; (2) $\int_{c} \frac{\mathrm{d}z}{z^2 + 2z + 2}$ ; (3) $\int_{c} \frac{\mathrm{e}^z \mathrm{~d}z}{z^2 + 5z + 6}$ ; (4) $\int_{c} z \cos z^2 \mathrm{~d}z$ . 

证明:(1) 因为距离原点最近的奇点 $z=\pm\frac{\pi}{2}$ ，在单位圆 $|z|\leqslant1$ 外部。所以 $\frac{1}{\cos z}$ 在 $|z|\leqslant1$ 上处处解析，由柯西积分定理知 $\int_{C}\frac{dz}{\cos z}=0$ 。

(2) $\frac{1}{z^2 + 2z + 2} = \frac{1}{(z + 1)^2 + 1}$ , 因奇点 $z = -1 + \mathrm{i}$ 在单位圆 $|z| \leqslant 1$ 外部, 所以 $\frac{1}{z^2 + 2z + 2}$ 在 $|z| \leqslant 1$ 处处解析, 由柯西积分定理知 $\int_{C} \frac{\mathrm{d}z}{z^2 + 2z + 2} = 0$ . (3) $\frac{\mathrm{e}^z}{z^2 + 5z + 6} = \frac{\mathrm{e}^z}{(z + 2)(z + 3)}$ , 因奇点 $z = -2, -3$ 在单位圆 $|z| \leqslant 1$ 外部, $\frac{\mathrm{e}^z}{z^2 + 5z + 6}$ 在 $|z| \leqslant 1$ 上处处解析, 由柯西积分定理 $\int_{C} \frac{\mathrm{e}^z}{z^2 + 5z + 6} \mathrm{d}z = 0$ .

(4) 因为 $z \cos z^{2}$ 在 $|z| \leqslant 1$ 上处处解析，且柯西积分定理知 $\int_{C} z \cos z^{2} dz = 0$ .

$$
\int_ {- 2} ^ {- 2 + \mathrm{i}} (z + 2) ^ {2} \mathrm{d} z
$$

$$
\int_ {0} ^ {\pi + 2 \mathrm{i}} \cos \frac {z}{2} \mathrm{d} z.
$$

解:(1) 因 $f(z)=(z+2)^{2}$ 在 z 平面上解析, 且 $\frac{(z+2)^{3}}{3}$ 是 $(z+2)^{2}$ 的一个原函数, 所以

$$
\int_ {- 2} ^ {- 2 + \mathrm{i}} (z + 2) ^ {2} \mathrm{d} z = \frac {(z + 2) ^ {3}}{3} \Big | _ {- 2} ^ {- 2 + \mathrm{i}} = - \frac {\mathrm{i}}{3}.
$$

(2) 因 $f(z) = \cos \frac{z}{2}$ 在 $z$ 平面上解析, 且 $2\sin \frac{z}{2}$ 为 $\cos \frac{z}{2}$ 的一个原函数, 所以

$$
\begin{array}{r l} \int_ {0} ^ {\pi + 2 i} \cos \frac {z}{2} d z & = 2 \sin \frac {z}{2} \Big | _ {0} ^ {\pi + 2 i} = 2 \sin \frac {\pi + 2 i}{2} \\ & = 2 \cdot \frac {e ^ {i \frac {\pi + 2 i}{2}} - e ^ {- i \frac {\pi + 2 i}{2}}}{2 i} = \frac {i e ^ {- 1} + i e}{i} = e ^ {- 1} + e. \end{array}
$$

## 第3章 复变函数的积分

## 6. 求积分

$$
\int_ {0} ^ {2 \pi a} (2 z ^ {2} + 8 z + 1) \mathrm{d} z
$$

之值,其中积分路径是连接0到 $2\pi a$ 的摆线:

$$
x = a (\theta - \sin \theta), y = a (1 - \cos \theta).
$$

解: 由于 $f(z)=2z^{2}+8z+1$ 在 z 平面上解析, 所以在 z 平面内积分与路径无关. 因此, 选择最简单的路径为连接 0 与 $2\pi a$ 的直线段 $[0,2\pi a]$ , 则

$$
\int_ {0} ^ {2 \pi a} (2 z ^ {2} + 8 z + 1) \mathrm{d} z = \left(\frac {2}{3} z ^ {3} + 4 z ^ {2} + z\right) \Big | _ {0} ^ {2 \pi a} = \frac {1 6}{3} \pi^ {3} a ^ {3} + 1 6 \pi^ {2} a ^ {2} + 2 \pi a.
$$

【方法点击】 计算给定起点、终点的复积分,一般有两种方法可选择:①观察积分是否与路径无关,选择特殊的较简单的积分路径;②借助于复 Newton-Leibnitz 公式计算,只需要找到被积函数的一个原函数;③参数方程法,把路径的参数方程写出来并计算.

7.（分部积分法）设函数 $f(z), g(z)$ 在单连通区域 $D$ 内解析， $\alpha, \beta$ 是 $D$ 内两点，试证

$$
\int_ {\alpha} ^ {\beta} f (z) g ^ {\prime} (z) \mathrm{d} z = [ f (z) g (z) ] _ {\alpha} ^ {\beta} - \int_ {\alpha} ^ {\beta} g (z) f ^ {\prime} (z) \mathrm{d} z.
$$

证明: 因 $f(z)$ , $g(z)$ 在单连通区域 D 内解析, 所以 $f(z)g(z)$ 和 $[f(z) \cdot g(z)]'$ 在 D 内解析, 且 $[f(z)g(z)]' = f'(z)g(z) + f(z)g'(z)$ 仍解析, 所以 $f(z)g(z)$ 是 $f'(z)g(z) + f(z)g'(z)$ 的一个原函数.

从而 $\int_{\alpha}^{\beta}[f'(z)g(z) + f(z)g'(z)]\mathrm{d}z = [f(z)g(z)]_{\alpha}^{\beta},$ 

因此得 $\int_{\alpha}^{\beta}f(z)g'(z)\mathrm{d}z = [f(z)g(z)]_{\alpha}^{\beta} - \int_{\alpha}^{\beta}f'(z)g(z)\mathrm{d}z.$ 

8. 由积分 $\int_{c} \frac{\mathrm{d}z}{z + 2}$ 之值证明

$$
\int_ {0} ^ {\pi} \frac {1 + 2 \cos \theta}{5 + 4 \cos \theta} \mathrm{d} \theta = 0,
$$

其中 C 取单位圆周 $\left| z \right| = 1$ .

证明:一方面通过 C 的参数方程 $z = e^{i\theta}, 0 \leqslant \theta \leqslant 2\pi$ , 计算积分 $\int_{C} \frac{dz}{z+2}$ , 得

$$
\begin{array}{r l} \int_ {c} \frac {\mathrm{d} z}{z + 2} & = \int_ {0} ^ {2 \pi} \frac {\mathrm{de} ^ {\mathrm{i} \theta}}{\mathrm{e} ^ {\mathrm{i} \theta} + 2} \\ & = \int_ {0} ^ {2 \pi} \frac {(- \sin \theta + \mathrm{i} \cos \theta)}{\cos \theta + \mathrm{i} \sin \theta + 2} \mathrm{d} \theta \\ & = \int_ {0} ^ {2 \pi} \frac {- 2 \sin \theta + (2 \cos \theta + 1) \mathrm{i}}{4 \cos \theta + 5} \mathrm{d} \theta . \end{array}
$$

而另一方面由柯西积分定理知 $\int_{c}\frac{\mathrm{d}z}{z + 2} = 0,$ 

故 $\int_0^{2\pi}\frac{1 + 2\cos\theta}{5 + 4\cos\theta}\mathrm{d}\theta = 0.$ 

再应用变量代换, $\theta=2\pi-\varphi$ ,即可证明.

9. 计算 $(C: |z| = 2)$ 

(1) $\int_{c} \frac{2z^{2} - z + 1}{z - 1} dz$ ; (2) $\int_{c} \frac{2z^{2} - z + 1}{(z - 1)^{2}} dz$ . 

解:(1) 因为 $f(z)=2z^{2}-z+1$ 在 $|z|\leqslant2$ 上是解析的, 且 z=1 落在 $|z|<2$ 内部, 根据柯西积分公式得

$$
\int_ {| z | = 2} \frac {2 z ^ {2} - z + 1}{z - 1} \mathrm{d} z = 2 \pi \mathrm{i} (2 z ^ {2} - z + 1) \mid_ {z = 1} = 4 \pi \mathrm{i}.
$$

(2) 可令 $f(z)=2z^{2}-z+1$ ，则由导函数的积分表达式得

$$
\int_ {| z | = 2} \frac {2 z ^ {2} - z + 1}{(z - 1) ^ {2}} \mathrm{d} z = 2 \pi \mathrm{i} f ^ {\prime} (z) \mid_ {z = 1} = 2 \pi \mathrm{i} (4 z - 1) \mid_ {z = 1} = 6 \pi \mathrm{i}.
$$

10. 计算积分：

$$
\int_ {C _ {j}} \frac {\sin \frac {\pi}{4} z}{z ^ {2} - 1} \mathrm{d} z, \quad (j = 1., 2, 3)
$$

(1) $C_1: |z + 1| = \frac{1}{2}$ ; (2) $C_2: |z - 1| = \frac{1}{2}$ ; (3) $C_3: |z| = 2$ . 

解:(1) $\int_{c_{1}}\frac{\sin\frac{\pi}{4}z}{z^{2}-1}dz=\int_{c_{1}}\frac{\sin\frac{\pi}{4}z/(z-1)}{z+1}dz$ 

$$
= 2 \pi \mathrm{i} \cdot \frac {\sin \frac {\pi}{4} z}{z - 1} \Big | _ {z = - 1} = \frac {\sqrt {2}}{2} \pi \mathrm{i}.
$$

$$
\int_ {c _ {2}} \frac {\sin \frac {\pi}{4} z}{z ^ {2} - 1} \mathrm{d} z = \int_ {c _ {2}} \frac {\sin \frac {\pi}{4} z / (z - 1)}{z - 1} \mathrm{d} z
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/2cb2e52ec86108b1df3f9f9e225aadc6e00f9aa7b223c7ac941fa4066cd44a9c.jpg)


$$
= 2 \pi \mathrm{i} \cdot \left. \frac {\sin \frac {\pi}{4} z}{z + 1} \right| _ {z = 1} = \frac {\sqrt {2}}{2} \pi \mathrm{i}.
$$

图3-10

(3) 由复闭路的柯西积分定理得

$$
\begin{array}{r l} \int_ {c _ {3}} \frac {\sin \frac {\pi}{4} z}{z ^ {2} - 1} \mathrm{d} z & = \int_ {c _ {1}} \frac {\sin \frac {\pi}{4} z}{z ^ {2} - 1} \mathrm{d} z + \int_ {c _ {2}} \frac {\sin \frac {\pi}{4} z}{z ^ {2} - 1} \mathrm{d} z \\ & = \frac {\sqrt {2}}{2} \pi \mathrm{i} + \frac {\sqrt {2}}{2} \pi \mathrm{i} = \sqrt {2} \pi \mathrm{i}. \end{array}
$$

11. 求积分

$$
\int_ {C} \frac {\mathrm{e} ^ {z}}{z} \mathrm{d} z (C: | z | = 1),
$$

从而证明

$$
\int_ {0} ^ {\pi} \mathrm{e} ^ {\cos \theta} \cos (\sin \theta) \mathrm{d} \theta = \pi .
$$

证明:整体思路同第8题

$$
\int_ {C} \frac {\mathrm{e} ^ {z}}{z} \mathrm{d} z = \int_ {0} ^ {2 \pi} \frac {\mathrm{e} ^ {\cos \theta + \mathrm{i} \sin \theta}}{\cos \theta + \mathrm{i} \sin \theta} \mathrm{d} (\cos \theta + \mathrm{i} \sin \theta)
$$

$$
\begin{array}{l} = \int_ {0} ^ {2 \pi} (\mathrm{e} ^ {\cos \theta} - \mathrm{e} ^ {\mathrm{i} \sin \theta}) \mathrm{id} \theta \\ = \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\cos \theta} \cdot [ \cos (\sin \theta) + \mathrm{i} \sin (\sin \theta) ] \mathrm{id} \theta \\ = \int_ {0} ^ {2 \pi} - \mathrm{e} ^ {\cos \theta} \sin (\sin \theta) + \mathrm{i} \mathrm{e} ^ {\cos \theta} \cdot \cos (\sin \theta) \mathrm{d} \theta , \end{array}
$$

再利用柯西积分公式 $\int_{C} \frac{\mathrm{e}^{z}}{z} \mathrm{d}z = 2\pi \mathrm{i} \cdot \mathrm{e}^{0} = 2\pi \mathrm{i}$ .

则 $\int_0^{2\pi}\mathrm{e}^{\cos \theta}\cos (\sin \theta)\mathrm{d}\theta = 2\pi$ ，由于 $\mathrm{e}^{\cos \theta}\cos (\sin \theta)$ 关于 $\theta = \pi$ 对称，

因此 $\int_0^\pi \mathrm{e}^{\cos \theta}\cos (\sin \theta)\mathrm{d}\theta = \pi .$ 

12. 设 C 表圆周 $x^{2} + y^{2} = 3$ , $f(z) = \int_{C} \frac{3\zeta^{2} + 7\zeta + 1}{\zeta - z} \, d\zeta$ , 求 $f'(1 + i)$ .

提示: 令 $\varphi(\zeta)=3\zeta^{2}+7\zeta+1.$ 

解: 令 $\varphi(\xi)=3\xi^{2}+7\xi+1$ ,

则 $f(z) = \int_{C}\frac{\varphi(\xi)}{\xi - z}\mathrm{d}\xi = 2\pi \mathrm{i}\varphi (z) = 2\pi \mathrm{i}\bullet (3z^{2} + 7z + 1),$ 

从而 $f'(z)=2\pi i(6z+7)$ .

因此 $f'(1+i)=2\pi i(6+6i+7)=2\pi(-6+13i)$ .

13. 设 $C: z = z(t) (\alpha \leqslant t \leqslant \beta)$ 为区域 $D$ 内的光滑曲线, $f(z)$ 于区域 $D$ 内单叶解析且 $f'(z) \neq 0, w = f(z)$ 将 $C$ 映成曲线 $\Gamma$ , 求证 $\Gamma$ 亦为光滑曲线.

提示:光滑曲线 C 的特点是:C 是若尔当曲线且 $z'(t) \neq 0$ 连续于 $\alpha \leqslant t \leqslant \beta$ . 现要证 $\Gamma: w = f[z(t)]$ 亦具有类似的性质.

证明: 本题需要用到第 6 章定理 6.11, $f(z)$ 在 D 内单叶解析 $\Rightarrow f'(z) \neq 0$ , $(z \in D)$ .

利用光滑曲线的定义.

由题知， $C:z = z(t)(\alpha \leqslant t\leqslant \beta)$ 为 $D$ 内光滑曲线.由光滑曲线的定义有

(1) C 为若尔当曲线, 即 $t_{1} \neq t_{2}$ 时, $z(t_{1}) \neq z(t_{2})$ ;

(2) $z'(t) \neq 0$ ,且连续于 $[\alpha, \beta]$ .

要证 $\Gamma$ 为光滑曲线, 只须验证以上两条即可.

而在 $w = f(z)$ 的变换下，C 的象曲线下的参数方程为

$$
\Gamma : w = w (t) = f [ z (t) ], \alpha \leqslant t \leqslant \beta .
$$

(1) 因 $t_1 \neq t_2$ 时, $z_1(t_1) \neq z_2(t_2)$ , 又因 $f(z)$ 为单叶函数. 所以当 $z_1 \neq z_2$ 时, $f(z_1) \neq f(z_2)$ . 因此, 当 $t_1 \neq t_2$ 时, 有 $w(t_1) \neq w(t_2)$ .

(2) 因为 $z'(t) \neq 0$ 且在 $[\alpha, \beta]$ 内连续，又因 $f'(z) \neq 0$ ，则由解析函数的无穷可微性知 $f''(z)$ 在 $D$ 内亦存在，所以 $f'(z)$ 在 $D$ 内连续，则由复合函数求导法则得 $w'(t) = f'(z)z'(t) \neq 0$ ，且在 $[\alpha, \beta]$ 内连续.

14. 同前题的假设,证明积分换元公式

$$
\int_ {\Gamma} \Phi (w) \mathrm{d} w = \int_ {C} \Phi [ f (z) ] f ^ {\prime} (z) \mathrm{d} z.
$$

## 第3章 复变函数的积分

其中 $\Phi(w)$ 沿 $\Gamma$ 连续.

证明:先说明公式的合理性.由上题知C与 $\Gamma$ 均为光滑曲线,因 $\Phi(w)$ 沿 $\Gamma$ 连续以及 $f(z),f''(z)$ 在包含C的区域D内解析,因此 $\Phi[f(z)]f'(z)$ 也连续,故公式中的两端积分存在.

由教材中公式(3.2)知

$$
\begin{array}{r l} \int_ {C} \Phi [ f (z) ] f ^ {\prime} (z) \mathrm{d} z & = \int_ {a} ^ {\beta} \Phi [ f (z (t)) ] f ^ {\prime} [ z (t) ] z ^ {\prime} (t) \mathrm{d} t \\ & = \int_ {a} ^ {\beta} \Phi [ w (t) ] w ^ {\prime} (t) \mathrm{d} t = \int_ {\Gamma} \Phi (w) \mathrm{d} w. \end{array}
$$

15. 设函数 $f(z)$ 在 $z$ 平面上解析, 且 $|f(z)|$ 恒大于一个正的常数, 试证 $f(z)$ 必为常数.

证明:因 $\left|f(z)\right|$ 恒大于一正的常数,则 $\frac{1}{\left|f(z)\right|}$ 必恒小于一正的常数,则应用刘维尔定理 $\frac{1}{f(z)}$ 为常数,故 $f(z)$ 为常数.

16. 分别由下列条件求解析函数 $f(z)=u+iv$ .

(1) $u = x^{2} + xy - y^{2},$ $f(\mathrm{i}) = -1 + \mathrm{i};$ (2) $u = \mathrm{e}^{x}(x\cos y - y\sin y),$ $f(0) = 0;$ (3) $v = \frac{y}{x^2 + y^2},$ $f(2) = 0.$ 

解:(1)由C.-R.方程, $v_{y}=u_{x}=2x+y$ ,则

$$
v = \int (2 x + y) \mathrm{d} y = 2 x y + \frac {y ^ {2}}{2} + \Phi (x).
$$

又因 $u_{y} = -v_{x}$ ，从而 $x - 2y = -(2y + \Phi'(x))$ 

则 $\Phi'(x)=x$ , 即 $\Phi(x)=\frac{x^{2}}{2}+C$ . 故

$$
f (z) = u + \mathrm{i} v = \left(x ^ {2} + x y - y ^ {2}\right) + \mathrm{i} \left(2 x y + \frac {y ^ {2}}{2} + \frac {x ^ {2}}{2} + C\right).
$$

又因为 $f(\mathrm{i}) = -1 + \mathrm{i}$ ，即 $f(\mathrm{i}) = -(1)^2 +\mathrm{i}\left(\frac{1^2}{2} +C\right) = -1 + \mathrm{i},$ 所以 $C = \frac{1}{2}$ .故 $f(z) = x^{2} + xy - y^{2} + \mathrm{i}\left(2xy + \frac{y^{2}}{2} +\frac{x^{2}}{2} +\frac{1}{2}\right)$ 

(2) 由 C. - R. 方程, $v_y = u_x = e^x (x \cos y - y \sin y) + e^x \cdot \cos y$ , 则 $v = \int (x e^x \cos y - e^x y \sin y + e^x \cos y) dy$ $= x e^x \sin y + e^x \sin y - \int e^x y \sin y dy$ $= x e^x \sin y + e^x \sin y - e^x (-y \cos y + \int \cos y dy)$ $= x e^x \sin y + e^x \sin y + e^x \cos y - e^x \sin y + \varphi(x)$ $= x e^x \sin y + e^x y \cos y + \varphi(x),$ 

## 第③章 复变函数的积分

又因 $u_{y} = -v_{x}$ ，故

$$
- \mathrm{e} ^ {x} \sin y - \mathrm{e} ^ {x} \sin y - \mathrm{e} ^ {x} y \cos y = - (\mathrm{e} ^ {x} \sin y + x \mathrm{e} ^ {x} \sin y + \mathrm{e} ^ {x} \cos y + \Phi^ {\prime} (x))
$$

即 $\Phi'(x)=0,\Phi(x)=C.$ 故

$$
f (z) = \mathrm{e} ^ {x} (x \cos y - y \sin y) + \mathrm{i} (x \mathrm{e} ^ {x} \sin y + \mathrm{e} ^ {x} y \cos y + C)
$$

又因 $f(0) = 0$ ，故 $f(0) = \mathrm{i}C = 0\Rightarrow C = 0$ ，故

$$
f (z) = \mathrm{e} ^ {x} (x \cos y - y \sin y) + \mathrm{ie} ^ {x} (x \sin y + y \cos y).
$$

(3) 由 C. -R. 方程, $u_{y} = -v_{x} = \frac{2xy}{(x^{2} + y^{2})^{2}}$ , 所以

$$
u = \int \frac {2 x y}{\left(x ^ {2} + y ^ {2}\right) ^ {2}} \mathrm{d} y = - \frac {x}{x ^ {2} + y ^ {2}} + \varphi (x).
$$

又因 $u_{x} = v_{y}$ ，故 $\left(-\frac{x}{x^2 + y^2}\right)'_x + \varphi'(x) = \left(\frac{y}{x^2 + y^2}\right)'_y.$ 即 $\varphi'(x) = 0.$ 所以 $\varphi(x) = C.$ 故

$$
f (z) = - \frac {x}{x ^ {2} + y ^ {2}} + C + \mathrm{i} \frac {y}{x ^ {2} + y ^ {2}}.
$$

又因为 $f(2) = 0$ ，所以 $C = -\frac{1}{2}$ 故

$$
f (z) = - \frac {x}{x ^ {2} + y ^ {2}} + \mathrm{i} \cdot \frac {y}{x ^ {2} + y ^ {2}} + \frac {1}{2}.
$$

## 17. 设函数 $f(z)$ 在区域 D 内解析, 试证

$$
\left(\frac {\partial^ {2}}{\partial x ^ {2}} + \frac {\partial^ {2}}{\partial y ^ {2}}\right) | f (z) | ^ {2} = 4 | f ^ {\prime} (z) | ^ {2}.
$$

证明： $f(z)=u+\mathrm{i}v,\mid f(z)\mid^{2}=u^{2}+v^{2},f'(z)=u_{x}+\mathrm{i}v_{x}.$ 

因 $f(z)$ 在 $D$ 内解析，则有 $u_{x} = v_{y}, u_{y} = -v_{x}$ 及 $\Delta u = 0, \Delta v = 0,$ 

并且 $\frac{\partial}{\partial x} |f(z)|^2 = 2uu_x + 2vv_x, \frac{\partial}{\partial y} |f(z)|^2 = 2uu_y + 2vv_y.$ 

再求偏导 $\frac{\partial^2}{\partial x^2} |f(z)|^2 = 2(u_x^2 + v_x^2 + uu_{xx} + vv_{xx})$ 

① 

$$
\frac {\partial^ {2}}{\partial y ^ {2}} | f (z) | ^ {2} = 2 \left(u _ {y} ^ {2} + v _ {y} ^ {2} + u u _ {y y} + v v _ {y y}\right),\tag{②}
$$

①+②得

$$
\left(\frac {\partial^ {2}}{\partial x ^ {2}} + \frac {\partial^ {2}}{\partial y ^ {2}}\right) | f (z) | ^ {2} = 4 \left(u _ {x} ^ {2} + v _ {x} ^ {2}\right) = 4 | f ^ {\prime} (z) | ^ {2}.
$$

18. 设函数 $f(z)$ 在区域 $D$ 内解析, 且 $f'(z) \neq 0$ , 试证 $\ln |f'(z)|$ 为区域 $D$ 内的调和函数.

证明： $f(z)$ 在 D 内解析，则 $f'(z)$ 在 D 内亦解析。已知 $f'(z) \neq 0$ ，则 $\ln f'(z)$ 在 D

内解析,于是其实部 $\ln\left|f'(z)\right|$ 为 D 内的调和函数.

19. 设流体流动的水平及垂直分速为 $ky, kx (k > 0$ 为常数), 试求复势并画出势线及流线.

证明： $f(z) = \int_{z_0}^{z}\overline{v(z)}\mathrm{d}z = -\frac{k}{2} z^2,$ 

势函数和流函数分别为 $\varphi (x,y) = kxy$ 

$$
\varphi (x, y) = - \frac {k}{2} (x ^ {2} - y ^ {2}),
$$

故势线与流线是双曲线.

20. 某流动的复势为 $f(z) = \frac{1}{z^2 - 1}$ ，试分别求出沿圆周

(1) $C_1: |z - 1| = \frac{1}{2}$ ; (2) $C_2: |z + 1| = \frac{1}{2}$ ; (3) $C_3: |z| = 3$ , 

的流量及环量.

解:根据环量与流量的定义来计算.

$$
f (z) = \frac {1}{z ^ {2} - 1} = \frac {x ^ {2} - y ^ {2} - 1}{(x ^ {2} - y ^ {2} - 1) ^ {2} + 4 x ^ {2} y ^ {2}} - \frac {2 x y}{(x ^ {2} - y ^ {2} - 1) ^ {2} + 4 x ^ {2} y ^ {2}} \mathrm{i},
$$

环量 $\Gamma_{c_1} = \int_{c_1}\frac{x^2 - y^2 - 1}{(x^2 - y^2 - 1)^2 + 4x^2y^2}\mathrm{d}x + \frac{-2xy}{(x^2 - y^2 - 1)^2 + 4x^2y^2}\mathrm{d}y = 0,$ 

$$
= \int_ {c _ {1}} \frac {2 x y}{(x ^ {2} - y ^ {2} - 1) ^ {2} + 4 x ^ {2} y ^ {2}} \mathrm{d} x + \frac {x ^ {2} - y ^ {2} - 1}{(x ^ {2} - y ^ {2} - 1) ^ {2} + 4 x ^ {2} y ^ {2}} \mathrm{d} y = 0
$$

同理，在 $C_2, C_3$ 处亦为0.

## (二)

1. 设函数 $f(z)$ 在 $0 < |z| < 1$ 内解析，且沿任何圆周 $C: |z| = r, 0 < r < 1$ 的积分值为零。问 $f(z)$ 是否必须在 $z = 0$ 处解析？试举例说明之。

解: $f(z)$ 不必需在 $z = 0$ 解析, 如 $f(z) = \frac{1}{z}$ 在 $z = 0$ 处不解析.

2. 沿从 1 到 -1 的如下路径求 $\int_{C} \frac{1}{\sqrt{z}} dz$ .

(1) 上半单位圆周; (2) 下半单位圆周, 其中 $\sqrt{z}$ 取主值支.

解: 若沿负实轴 $(-∞,0]$ 割开z平面, $\sqrt{z}$ 就能分成两个单值解析分支, 即

$$
(\sqrt {z}) _ {k} = \sqrt {| z |} \mathrm{e} ^ {\mathrm{i} \frac {\arg z + 2 k \pi}{2}} (- \pi <   \arg z <   \pi , k = 0, 1)\tag{①}
$$

(1) 在 $C_{1}: z = e^{i\theta}, 0 \leqslant \theta \leqslant \pi$ 上, $\sqrt{z}$ 取主值支. 这时①式中 arg z 代换为 $\theta, k = 0$ , 则 $\sqrt{z} = e^{i\frac{\theta}{2}}$ , 故 $\int_{C_{1}} \frac{dz}{\sqrt{z}} = -2 + 2i$ .

(2) 在 $C_2: z = \mathrm{e}^{-\mathrm{i}\theta}, 0 \leqslant \theta \leqslant \pi$ (即 $-\pi \leqslant -\theta \leqslant 0$ ) 上 $\sqrt{z}$ 取主值支. 这时 ① 式中 $\arg z$ 代换为 $-\theta, k = 0$ , 则 $\int_{C_2} \frac{\mathrm{d}z}{\sqrt{z}} = -2 - 2\mathrm{i}$ .

3. 试证

$$
\left| \int_ {c} \frac {z + 1}{z - 1} \mathrm{d} z \right| \leqslant 8 \pi ,
$$

其中 C 为圆周 $\left| z-1 \right| = 2$ .

证明: 利用积分估值定理及三角不等式

$$
\left| \frac {z + 1}{z - 1} \right| = \left| 1 + \frac {2}{z - 1} \right| \leqslant 1 + \left| \frac {2}{z - 1} \right| \leqslant 2,
$$

且由积分估值定理有

$$
\left| \int_ {C} \frac {z + 1}{z - 1} \mathrm{d} z \right| \leqslant 2 \cdot 4 \pi = 8 \pi .
$$

4. 设 $a, b$ 为实数， $s = \sigma + it (\sigma > 0)$ 时，试证

$$
\left| e ^ {b s} - e ^ {a s} \right| \leqslant | s | | b - a | e ^ {\max \{a, b \} \cdot \sigma}.
$$

因为 $f(z) = \mathrm{e}^{zs}$ 在单连通区域 $z$ 平面上解析，则 $\left|\mathrm{e}^{bs} - \mathrm{e}^{as}\right| = \left|\int_{a}^{b}s\mathrm{e}^{s\tau}\mathrm{d}\tau \right|$ 由积分估值定理 $\left|\int_{a}^{b}s\mathrm{e}^{s\tau}\mathrm{d}\tau \right|\leqslant M\bullet |b - a|,$ 其中 $M$ 可由 $|se^{s\tau}| = |s|\bullet |e^{s\tau}| = |s|\bullet |e^{(\sigma +it)\bullet \tau}| = |s|\bullet e^{\sigma \tau}\bullet |e^{it\tau}|\leqslant |s|\bullet e^{\sigma \tau}$ $= |s|\bullet e^{\max \{a,b\} \cdot \tau}$ 

得出.

5. 设在区域 $D = \{z \mid |\arg z| < \frac{\pi}{2}\}$ 内的单位圆周 $|z| = 1$ 上任取一点 $z$ , 用 $D$ 内曲线 $C$ 连接 0 与 $z$ , 试证

$$
\mathrm{Re} \int_ {c} \frac {\mathrm{d} z}{1 + z ^ {2}} = \frac {\pi}{4}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/c77ddfab831ea0aa1de3d456a618df97b55122217e3ca7cb380616b2b4802015.jpg)



图3-11


证明:(法一)因为 $\frac{1}{1+z^{2}}$ 在包含原点,包含D的一个单连通子区域内解析,于是在此区域内积分与路径无关,如图3-11所示. $\int_{c}\frac{\mathrm{d}z}{1+z^{2}}$ $=\int_{c_{1}}\frac{\mathrm{d}z}{1+z^{2}}+\int_{c_{2}}\frac{\mathrm{d}z}{1+z^{2}}=\int_{0}^{1}\frac{\mathrm{d}x}{1+x^{2}}+\int_{0}^{\theta}\frac{\mathrm{i}\mathrm{e}^{\mathrm{i}\theta}}{1+\mathrm{e}^{\mathrm{i}2\theta}}\mathrm{d}\theta$ $=\arctan x\bigg|_{0}^{1}+\mathrm{i}\int_{0}^{\theta}\frac{1}{\mathrm{e}^{-\mathrm{i}\theta}+\mathrm{e}^{\mathrm{i}\theta}}\mathrm{d}\theta=\frac{\pi}{4}+\mathrm{i}\int_{0}^{\theta}\frac{1}{2\cos\theta}\mathrm{d}\theta,$ 从而 $\operatorname{Re}\int_{c}\frac{\mathrm{d}z}{1+z^{2}}=\frac{\pi}{4}.$ (法二)利用复Newton-Leibnitz公式 $\int_{c}\frac{\mathrm{d}z}{1+z^{2}}=\frac{1}{2\mathrm{i}}\ln\left.\frac{1+\mathrm{i}z}{1-\mathrm{i}z}\right|_{0}^{z}=\frac{1}{2\mathrm{i}}\left[\ln\left|\frac{1+\mathrm{i}z}{1-\mathrm{i}z}\right|+\mathrm{i}\arg\left(\frac{1+\mathrm{i}z}{1-\mathrm{i}z}\right)\right.$ 只须证 $\arg\left(\frac{1+\mathrm{i}z}{1-\mathrm{i}z}\right)=\frac{\pi}{2}.$ 下面化简复数: $\frac{1+\mathrm{i}z}{1-\mathrm{i}z}=\frac{(1+\mathrm{i}z)(1+\mathrm{i}\bar{z})}{|1-\mathrm{i}z|^{2}}$ 

$$
\begin{array}{l} = \frac {1 + \mathrm{i} z + \mathrm{i} \overline {{z}} - | z | ^ {2}}{| 1 - \mathrm{i} z | ^ {2}} \\ = \frac {\mathrm{i} (\overline {{z}} + z)}{| 1 - \mathrm{i} z | ^ {2}} = \mathrm{i} \frac {2 \mathrm{Re} z}{| 1 - \mathrm{i} z | ^ {2}}, \end{array}
$$

由题意知 $\operatorname{Re} z > 0$ ，从而复数 $\frac{1 + \mathrm{i}z}{1 - \mathrm{i}z}$ 落在上半虚轴上，

因而 $\arg \left(\frac{1 + \mathrm{i}z}{1 - \mathrm{i}z}\right) = \frac{\pi}{2}$ .

## 6. 试计算积分

$$
\int_ {C} (| z | - \mathrm{e} ^ {z} \sin z) \mathrm{d} z
$$

之值,其中 C 为圆周 $\left| z \right| = a > 0$ .

解: $f(z) = \mathrm{e}^{z}\sin z$ 在圆周 $|z| = a$ 内解析, 故其积分值与路径无关, 只与起点, 终点有关, 而积分路径为封闭的圆周, 故 $\int_{C} \mathrm{e}^{z} \sin z = 0$ .

因此，原式 $= \int_{C}|z|\mathrm{d}z - \int_{C}\mathrm{e}^{z}\sin z\mathrm{d}z = \int_{C}a\mathrm{d}z = a\int_{C}\mathrm{d}z = 0.$ 

7. 设(1) $f(z)$ 在 $|z| \leqslant 1$ 上连续；(2) 对任意的 $r(0 < r < 1)$ ，

试证

$$
\begin{array}{l} \int_ {| z | = r} f (z) \mathrm{d} z = 0, \\ \int_ {| z | = 1} f (z) \mathrm{d} z = 0. \end{array}
$$

证明: 因为 $f(z)$ 在闭域 $|z| \leqslant 1$ 上连续, 故 $f(z)$ 在 $|z| \leqslant 1$ 上一致连续, 即对 $\forall \varepsilon > 0, \exists \delta > 0$ , 对 $|z| \leqslant 1$ 上任意两点 $z', z''$ , 只要 $|z' - z''| < \delta$ , 就有 $|f(z') - f(z'')| < \varepsilon$ , 取 $\rho > 1 - \delta (\delta < 1)$ , 于是对任何两点 $z' = e^{i\varphi}, z'' = \rho e^{i\varphi} (0 \leqslant \varphi \leqslant 2\pi)$ , 有 $|z' - z''| = 1 - \rho < \delta$ , 故 $|f(e^{i\varphi} - f(\rho e^{i\varphi}))| < \varepsilon$ ,

而 $\int_{|z| = \rho}f(z)\mathrm{d}(z) = 0.$ 

所以

$$
\begin{array}{r l} \left| \int_ {| z | = 1} f (z) \mathrm{d} z \right| & = \left| \int_ {| z | = 1} f (z) \mathrm{d} z - \frac {1}{\rho} \int_ {| z | = \rho} f (z) \mathrm{d} z \right| \\ & = \left| \int_ {0} ^ {2 \pi} f (\mathrm{e} ^ {\mathrm{i} \varphi}) \mathrm{i} \mathrm{e} ^ {\mathrm{i} \varphi} \mathrm{d} \varphi - \frac {1}{\rho} \int_ {0} ^ {2 \pi} f (\rho \mathrm{e} ^ {\mathrm{i} \varphi}) \mathrm{i} \rho \mathrm{e} ^ {\mathrm{i} \varphi} \mathrm{d} \varphi \right| \\ & \leqslant \int_ {0} ^ {2 \pi} | f (\mathrm{e} ^ {\mathrm{i} \varphi}) - f (\rho \mathrm{e} ^ {\mathrm{i} \varphi}) | \cdot | \mathrm{i} \mathrm{e} ^ {\mathrm{i} \varphi} | \mathrm{d} \varphi \\ & = \int_ {0} ^ {2 \pi} | f (\mathrm{e} ^ {\mathrm{i} \varphi}) - f (\rho \mathrm{e} ^ {\mathrm{i} \varphi}) | \mathrm{d} \varphi <   2 \pi \varepsilon , \end{array}
$$

因而 $\int_{|z|=1} f(z) \, \mathrm{d}z = 0$ .

8. 设(1) 函数 $f(z)$ 当 $|z - z_0| > r_0 > 0$ 时是连续的；(2) $M(r)$ 表 $|f(z)|$ 在 $K_r: |z - z_0| = r > r_0$ 上的最大值；(3) $\lim_{r \to +\infty} rM(r) = 0$ . 试证

$$
\lim _ {r \rightarrow + \infty} \int_ {K _ {r}} f (z) \mathrm{d} z = 0.
$$

提示:应用积分估值定理.

证明:首先由题设积分 $\int_{K_{r}}f(z)\mathrm{d}z$ 存在,应用积分估值定理

$$
\left| \int_ {K _ {r}} f (z) \mathrm{d} (z) \right| \leqslant M (r) \cdot 2 \pi r,
$$

而由题设(3) $\lim_{r\to+\infty}M(r)\cdot r=0$ ，故得证.

9. 证明：

(1) 若函数 $f(z)$ 在点 z = a 的邻域内连续，则

$$
\lim _ {r \to 0} \int_ {| z - a | = r} \frac {f (z)}{z - a} \mathrm{d} z = 2 \pi \mathrm{i} f (a);
$$

(2) 若函数 $f(z)$ 在原点 z = 0 的邻域内连续，则

$$
\lim _ {r \rightarrow 0} \int_ {0} ^ {2 \pi} f (r e ^ {i \theta}) d \theta = 2 \pi f (0).
$$

证明:(1) 参见教材(3.16)式的证明.

因为 $f(z)$ 在点 $z = 0$ 的邻域内连续，则 $\forall \varepsilon > 0, \exists \delta > 0, \forall z \in z = 0$ 的邻域，有 $|f(z) - f(0)| < \varepsilon.$ 所以

$$
\begin{array}{r l} \left| \int_ {0} ^ {2 \pi} f (r e ^ {i \theta}) d \theta - 2 \pi f (0) \right| & = \left| \int_ {0} ^ {2 \pi} f (r e ^ {i \theta}) - f (0) d \theta \right| \\ & \leqslant \int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) - f (0) | d \theta \\ & <   \int_ {0} ^ {2 \pi} \varepsilon d \theta = 2 \pi \varepsilon . \end{array}
$$

故 $\lim_{n\to 0}\int_{0}^{2\pi}f(re^{\mathrm{i}\theta})\mathrm{d}\theta = 2\pi f(0).$ 

(2) 取(1)中的 a = 0 ，再利用圆周的参数方程化简(1)中等式左端即得.

10. 设函数 $f(z)$ 在 $|z| < 1$ 内解析，在闭圆 $|z| \leqslant 1$ 上连续，且 $f(0) = 1$ ，求积分

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \left[ 2 \pm \left(z + \frac {1}{z}\right) \right] f (z) \frac {\mathrm{d} z}{z}
$$

之值.

$$
\begin{array}{r l} {\text {解:}} & {\frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \left[ 2 \pm \left(z + \frac {1}{z}\right) \right] f (z)   \frac {\mathrm{d} z}{z}} \\ & {= \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \left[ \frac {2 f (z)}{z} \pm \frac {(z ^ {2} + 1) f (z)}{z ^ {2}} \right] \mathrm{d} z} \\ & {= \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \frac {2 f (z)}{z} \mathrm{d} z \pm \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \frac {(z ^ {2} + 1) f (z)}{z ^ {2}} \mathrm{d} z} \\ & {= 2 f (z)   | _ {z = 0} \pm [ (z ^ {2} + 1) f (z) ] ^ {\prime}   | _ {z = 0}} \\ & {= 2 f (0) \pm f ^ {\prime} (0) = 2 \pm f ^ {\prime} (0).} \end{array}
$$

11. 若函数 $f(z)$ 在区域 $D$ 内解析, $C$ 为 $D$ 内以 $a, b$ 为端点的直线段. 试证: 存在数 $\lambda, |\lambda| \leqslant 1$ , 与 $\xi \in C$ 使得

$$
f (b) - f (a) = \lambda (b - a) f ^ {\prime} (\xi).
$$

证明:由题设, $f'(z)$ 在D内含C之单连通子区域内解析,

$$
\mid f (b) - f (a) \mid = \left| \int_ {a} ^ {b} f ^ {\prime} (z) \mathrm{d} z \right| \leqslant \int_ {a} ^ {b} \mid f ^ {\prime} (z) \mid \mid \mathrm{d} z \mid\tag{①}
$$

考虑到 $|f'(z)|$ 在有界闭集 $C$ 上的连续性, 必存在点 $\xi \in C$ , 使得 $|f'(\xi)|$ 是 $|f'(z)|$ 在 $C$ 上的最大值.

$$
\int_ {a} ^ {b} | f ^ {\prime} (z) | | \mathrm{d} z | \leqslant | f ^ {\prime} (\xi) | | b - a |.\tag{②}
$$

由 ①, ② 得

$$
\mid f (b) - f (a) \mid \leqslant \mid f ^ {\prime} (\xi) \mid \mid b - a \mid .\tag{③}
$$

如果 $\forall \eta \in C$ , 都有 $f'(\eta) = 0$ , 则沿 $C, f'(z) \equiv 0$ , 于是沿 $C, f(z)$ 为常数, 故 $f(b) = f(a)$ , 即题中等式成立.

如果存在 $\xi \in C$ , 使 $f'(\xi) \neq 0$ , 且是 $|f'(z)|$ 在 $C$ 上的最大值, 则令 $\lambda = \frac{f(b) - f(a)}{f'(\xi)(b - a)}$ , 则题中等式自然成立, 且其中 $|\lambda| = \frac{|f(b) - f(a)|}{|f'(\xi)||b - a|} \leqslant 1$ 由③式可得.

12. 如果在 $|z| < 1$ 内函数 $f(z)$ 解析，且

$$
\mid f (z) \mid \leqslant \frac {1}{1 - \mid z \mid}.
$$

试证：

$$
\mid f ^ {(n)} (0) \mid \leqslant (n + 1)! \left(1 + \frac {1}{n}\right) ^ {n} <   \mathrm{e} (n + 1)!, (n = 1, 2, \dots).
$$

提示: 可取积分路径为圆周 C: $|z| = \frac{n}{n+1}$ , 然后应用高阶导数公式.

证明: 取圆周 $\left| z \right| = \rho < 1$ 

由于 $f(z)$ 在 $|z| < 1$ 内解析，故知 $f(z)$ 在 $|z| \leqslant \rho$ 上解析，且有

$$
\mid f (z) \mid \leqslant \frac {1}{1 - \mid z \mid} = \frac {1}{1 - \rho}.
$$

由柯西不等式,知

$$
\mid f ^ {(n)} (0) \mid \leqslant \frac {n ! M (\rho)}{\rho^ {n}} = \frac {n !}{\rho^ {n} (1 - \rho)}.
$$

对于 $\rho$ 在(0,1)的区间上，当 $\rho = \frac{n}{n + 1}$ 时， $\rho^n (1 - \rho)$ 取最大值

$$
\left(\frac {n}{n + 1}\right) ^ {n} \cdot \left(1 - \frac {n}{n + 1}\right).
$$

于是 $\frac{n!}{\rho^n(1 - \rho)}$ 的最小值为 $\frac{(n + 1)!}{\left(\frac{n}{n + 1}\right)^n}$ .

当 $n \to \infty$ 时， $\left(\frac{n}{n+1}\right)^n \to \frac{1}{\mathrm{e}}$ .

故得 $|f^n (0)|$ 的估值为 $|f^{(n)}(0)|\leqslant (n + 1)!e.$ 

13. 设在 $|z| \leqslant 1$ 上函数 $f(z)$ 解析, 且 $|f(z)| \leqslant 1$ , 试证: $|f'(0)| \leqslant 1$ .

注：很清楚，由 $f(z) = z$ 知，这是可能的最好界.

证明：由柯西不等式 $|f^{(n)}(a)| \leqslant \frac{n!M(R)}{R^n}$ ，其中 $M(R) = \max_{|z - a| = R} |f(z)|, n = 1$ 

2, $\cdots$ 可知

$$
\begin{array}{r l} | f ^ {\prime} (0) | & = \left| \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 1} \frac {f (z)}{z ^ {2}} \mathrm{d} z \right| \\ & \leqslant \frac {1}{2 \pi} \int_ {| z | = 1} \frac {| f (z) |}{| z | ^ {2}} \cdot | \mathrm{d} z | \\ & \leqslant \frac {1}{2 \pi} \int_ {| z | = 1} \frac {1}{1 ^ {2}} | \mathrm{d} z | = \frac {1}{2 \pi} \cdot 2 \pi \cdot 1 = 1. \end{array}
$$

14. 设 $f(z)$ 为非常数的整函数, 又设 $R, M$ 为任意正数. 试证: 满足 $|z| > R$ 且 $|f(z)| > M$ 的 $z$ 必存在.

提示:用反证法,并应用刘维尔定理.

证明:(反证法)

假设满足 $|z| > R$ 且 $|f(z)| > M$ 的 $z$ 不存在，则必存在某正数 $R, M$ ，使得对于任何的 $z, |z| > R$ 时， $|f(z)| \leqslant M$ 。又由 $f(z)$ 的连续性，则当 $|z| \leqslant R$ 时， $f(z)$ 必有最大值，设其为 $M_1$ 。令 $M_0 = \max \{M, M_1\}$ ，则在 $|z| < +\infty$ 时，有 $|f(z)| \leqslant M_0$ 。于是 $f(z)$ 在全平面上是有界的，则由刘维尔定理， $f(z)$ 必为常数，矛盾。

15. 已知 $u + v = (x - y)(x^2 + 4xy + y^2) - 2(x + y)$ ，试确定解析函数 $f(z) = u + \mathrm{i}v$ .

解: 把所给式子对 x, y 求偏导, 有

$$
\left\{ \begin{array}{l} u _ {x} + v _ {x} = x ^ {2} + 4 x y + y ^ {2} + (x - y) (2 x + 4 y) - 2 \\ \quad = 3 x ^ {2} + 6 x y - 3 y ^ {2} - 2 \\ u _ {y} + v _ {y} = - (x ^ {2} + 4 x y + y ^ {2}) - (x - y) (4 x + 2 y) - 2 \\ \quad = 3 x ^ {2} - 6 x y - 3 y ^ {2} - 2. \end{array} \right.
$$

由 C. - R. 方程有 $u_{x} = v_{y}, u_{y} = -v_{x}$ ，则

① 

①式+②式得

$$
\left\{ \begin{array}{l} u _ {x} + v _ {x} = 3 x ^ {2} + 6 x y - 3 y ^ {2} - 2 \\ - v _ {x} + u _ {x} = 3 x ^ {2} - 6 x y - 3 y ^ {2} - 2 \end{array} \right. \text {异} u _ {x} = 3 x ^ {2} - 3 y ^ {2} - 2, v _ {x} = 1 2 x y.\tag{②}
$$

① 式 - ② 式得

③ 

④ 

由 ④ 式对 x 积分, 有

$$
v = \int 1 2 x y \mathrm{d} x = 6 x ^ {2} y + \varphi (y),\tag{⑤}
$$

对 ⑤ 式两端对 y 微分, 有 $v_{y} = 6x^{2} + \varphi'(y)$ 

则由 $u_{x} = v_{y}$ ，有 $3x^{2} - 3y^{2} - 2 = 6x^{2} + \varphi^{\prime}(y)$ ，即

$$
\varphi^ {\prime} (y) = 3 x ^ {2} - 3 y ^ {2} - 2 - 6 x ^ {2} = - 3 x ^ {2} - 3 y ^ {2} - 2.
$$

故 $\varphi(y) = \int (-3x^2 - 3y^2 - 2)\mathrm{d}y = -3x^2 y - y^3 - 2y + c,$ 

所以代入 ⑤ 式, 有 $v = 3x^{2}y - y^{3} - 2y + c$ .

$$
\begin{array}{r l} \text {则} u & = (x - y) (x ^ {2} + 4 x y + y ^ {2}) - 2 (x + y) - (3 x ^ {2} y - y ^ {3} - 2 y + c) \\ & = x ^ {3} - 3 x y ^ {2} - 2 x - c, \end{array}
$$

$$
f (z) = u + \mathrm{i} v = \left(x ^ {3} - 3 x y ^ {2} - 2 x + c\right) + \mathrm{i} \left(3 x ^ {2} y - y ^ {3} - 2 y + c\right)
$$

## 第3章 复变函数的积分

$$
\begin{array}{r l} & = (x + \mathrm{i} y) ^ {3} - 2 (x + \mathrm{i} y) + k \\ & = z ^ {3} - 2 z + k \quad (k \text {为任意常数}). \end{array}
$$

16. 设(1) 区域 $D$ 是有界区域, 其边界是周线或复周线 $C$ ; (2) 函数 $f_{1}(z)$ 及 $f_{2}(z)$ 在 $D$ 内解析, 在闭域 $\overline{D} = D + C$ 上连续; (3) 沿 $C, f_{1}(z) = f_{2}(z)$ , 试证: 在整个闭域 $\overline{D}$ 上, $f_{1}(z) \equiv f_{2}(z)$ .

证明: 在 D 内, 由条件(1), (2) 知满足柯西积分公式的条件,

故在 D 内 $f_{1}(z)=f_{2}(z)$ .

在 C 上, 由条件(3) 知 $f_{1}(z)=f_{2}(z)$ .

故在 $\overline{D} = D + C$ 上有 $f_{1}(z)\equiv f_{2}(z)$ 

## 同步自测题及参考答案

## 同步自测题

1. 计算积分 $\int_{C:|z|=1} \frac{\mathrm{e}^z}{z^n} \mathrm{d}z$ , 其中 $n$ 为整数.

2. 计算积分 $\int_{C} |z - 1||\mathrm{d}z|$ ，其中 $C$ 为单位圆的上半圆周。

3. 设 $f(z)$ 是整函数, $n$ 为正整数, 试证当

$$
\lim _ {z \rightarrow \infty} \frac {f (z)}{z ^ {n}} = 0
$$

时， $f(z)$ 至多是 $n - 1$ 次多项式.

4. 设函数 $f(z)$ 在连通区域 $G$ 内是解析的，且在 $G$ 内的闭曲线 $r$ 上满足 $|f(z) - 1| < 1$ .

证明： $\int \frac{f'(z)}{f(z)}\mathrm{d}z = 0.$ 

5. 设函数 $f(z)$ 当 $|z - z_0| > r_0 (0 < r_0 < r)$ 时解析, $\lim_{z \to \infty} zf(z) = A$ , 则对任何 $r > r_0$ , 有 $\frac{1}{2\pi i} \int_{K_r} f(z) dz = A$ , 其中, $K_r: |z - z_0| = r$ .

6. 设解析函数 $w = f(z) = P(x, y) + \mathrm{i}Q(x, y)$ 的实部 $P$ 只为 $u = x^2 + Ay^2$ 的函数，试求常数 $A$ 之值 ( $A = 0$ 除外)，并给出 $f(z)$ 之式.

7. 如果函数 $f(z)$ 在简单闭曲线 $C$ 的外部区域 $G$ 内及 $C$ 上每一点解析，且 $\lim_{z\to \infty}f(z) = \alpha$ ，那么（无界区域Cauchy积分公式）

$$
\frac {1}{2 \pi \mathrm{i}}   \int_ {C} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = \left\{ \begin{array}{c c} {{- f (z) + \alpha , \text {当} z \in G \text {时};}} \\ {{\alpha , \qquad \text {当} z \in G \text {的内部区域时}}} \end{array} \right.
$$

## 参考答案

1. 解: (I) 当 $n \leqslant 0$ 时, $f(z) = \frac{\mathrm{e}^z}{z^n}$ 在 $|z| \leqslant 1$ 上解析, 故此时 $\int_{C: |z| = 1} \frac{\mathrm{e}^z}{z^n} \mathrm{d}z = 0$ .

（Ⅱ）当 $n = 1$ 时，根据柯西积分公式知

$$
\int_ {C: | z | = 1} \frac {\mathrm{e} ^ {z}}{z} \mathrm{d} z = 2 \pi \mathrm{i} \mathrm{e} ^ {z} \mid_ {z = 0} = 2 \pi \mathrm{i}.
$$

（Ⅲ）当 n > 1 时，根据高阶求导公式知

$$
\int_ {C: | z | = 1} \frac {\mathrm{e} ^ {z}}{z ^ {n}} \mathrm{d} z = \frac {2 \pi \mathrm{i}}{(n - 1) !} (\mathrm{e} ^ {z}) ^ {(n - 1)} \Bigg | _ {z = 0} = \frac {2 \pi \mathrm{i}}{(n - 1) !}.
$$

2. 解: C 的参数方程为: $z = e^{i\theta}, 0 \leqslant \theta \leqslant \pi,$ 

$$
\begin{array}{r l} {\text {从而}} & {\int_ {C} | z - 1 | | \mathrm{d} z |} \\ & {= \int_ {0} ^ {\pi} | \mathrm{e} ^ {\mathrm{i} \theta} - 1 | | \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} | \mathrm{d} \theta} \\ & {= \int_ {0} ^ {\pi} \sqrt {(\cos \theta - 1) ^ {2} + \sin^ {2} \theta} \mathrm{d} \theta} \\ & {= \int_ {0} ^ {\pi} \sqrt {4 \sin^ {2} \frac {\theta}{2}}   \mathrm{d} \theta = 2 \int_ {0} ^ {\pi} \sin \frac {\theta}{2} \mathrm{d} \theta = 4.} \end{array}
$$

3. 证明: 只须证对任何的 $z, f^n(z) = 0$ 即可.

从 $\lim_{z\to \infty}\frac{f(z)}{z^n} = 0$ 可知，对于任意的 $\varepsilon >0$ ，存在 $R > 0$ ，当 $|z| > R$ 时，总有 $|f(z)| <   \varepsilon |z|^n$ 成立.

在 $z$ 平面上任取一点 $z$ , 再取以 $z$ 为中心, 以 $r$ 为半径的圆周 $C$ , 使圆周 $C_1 = \{z: |z| = R\} \subset \operatorname{int}(C)$ . 这时对于 $\xi \in C$ , $|f(\xi)| < \varepsilon |\xi|^n \leqslant \varepsilon (|z| + r)^n$ .

由柯西不等式可得

$$
\mid f ^ {(n)} (z) \mid \leqslant \frac {n !}{r ^ {n}} \varepsilon (\mid z \mid + r) ^ {n} = n! \varepsilon \left(1 + \frac {\mid z \mid}{r}\right) ^ {n} \leqslant n! 2 ^ {n} \varepsilon .
$$

因为 $\varepsilon > 0$ 是任意的, 所以 $f^{(n)}(z) = 0$ .

故 $f(z)$ 至多是 $n - 1$ 次多项式.

4. 证明:由于 $f(z)$ 解析, 又由 $|f(z)-1|<1$ 可知 $f(z)$ 在 $r$ 上及 $r$ 内部不为零, 因此 $\frac{f'(z)}{f(z)}$ 在 $r$ 上及 $r$ 内部解析. 根据柯西定理积分为零.

5. 证明:由 $\lim_{z\to\infty}zf(z)=A$ 得

$\forall \varepsilon > 0, \exists R (> r_0)$ , 使得 $|z| > R$ 时有 $|zf(z) - A| \leqslant \varepsilon$ .

① 

又因为 $f(z)$ 在 $\mid z - z_0\mid >r_0$ 解析，由复周线柯西积分定理，知对任意 $\widetilde{R}$ $>R$ 有

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {K _ {r}} f (z) \mathrm{d} z = \frac {1}{2 \pi \mathrm{i}} \int_ {C _ {\tilde {R}}} f (z) \mathrm{d} z\tag{②}
$$

## 第3章 复变函数的积分

其中， $C_{\tilde{R}}: |z| = \tilde{R} (>R)$ ,

结合 ①, ② 两式有

$$
\begin{array}{r l} \left| \frac {1}{2 \pi \mathrm{i}} \int_ {K _ {r}} f (z) \mathrm{d} z - A \right| & = \left| \frac {1}{2 \pi \mathrm{i}} \int_ {C _ {\tilde {R}}} f (z) \mathrm{d} z - A \right| \\ & = \left| \frac {1}{2 \pi \mathrm{i}} \int_ {C _ {\tilde {R}}} (f (z) - \frac {A}{z}) \mathrm{d} z \right| \\ & = \left| \frac {1}{2 \pi \mathrm{i}} \int_ {C _ {\tilde {R}}} \frac {z f (z) - A}{z} \mathrm{d} z \right| \\ & \leqslant \frac {1}{2 \pi} \int_ {C _ {\tilde {R}}} \frac {| z f (z) - A |}{| z |} | \mathrm{d} z | \\ & \leqslant \frac {1}{2 \pi} \cdot \frac {\varepsilon}{R} \cdot 2 \pi R = \varepsilon , \end{array}
$$

由极限定义结论得证.

6. 解: 因 P 必为 Laplace 方程之解, 而

$$
\frac {\partial P}{\partial x} = P _ {u} ^ {\prime} \cdot 2 x, \frac {\partial P}{\partial y} = P _ {u} ^ {\prime} \cdot 2 A y,
$$

$$
\frac {\partial^ {2} P}{\partial x ^ {2}} = P _ {u} ^ {\prime \prime} \cdot 4 x ^ {2} + 2 P _ {u} ^ {\prime},
$$

$$
\frac {\partial^ {2} P}{\partial y ^ {2}} = P _ {u} ^ {\prime \prime} \cdot 4 A ^ {2} y ^ {2} + 2 A P _ {u} ^ {\prime},
$$

所以 $0 = \frac{\partial^2P}{\partial x^2} +\frac{\partial^2P}{\partial y^2} = 4(x^2 +A^2y^2)P''_u + 2(1 + A)P'_u,$ 

即必有 $\frac{P'}{P'} = -\frac{1 + A}{2(x^{2} + A^{2}y^{2})}.$ 

因 $P'$ 与 $P''$ 只能为 u 的函数, 故上式右端亦只能为 u 的函数, 由此即得 A 应有之值为 A = 1 或 A = -1.

(1) 当 A = 1，此时 $u = x^{2} + y^{2}$ .

而 P 适合 $\frac{P''}{P'} = -\frac{1}{u}$ ，求积得 $P' = \frac{C}{u}$ (C 为实常数)，

所以 $P = C\ln u + C' = C\ln (x^2 + y^2) + C'(C'$ 为实常数).

由C.-R.方程得 $\frac{\partial P}{\partial x} = C\frac{2x}{x^2 + y^2} = \frac{\partial Q}{\partial y},$ 

$$
\frac {\partial P}{\partial y} = C \frac {\partial y}{x ^ {2} + y ^ {2}} = - \frac {\partial Q}{\partial x}.
$$

所以

$$
\begin{array}{r l} Q & = \int \mathrm{d} Q = \int \frac {\partial Q}{\partial x} \mathrm{d} x + \frac {\partial Q}{\partial y} \mathrm{d} y = \int - \frac {\partial P}{\partial y} \mathrm{d} x + \frac {\partial P}{\partial x} \mathrm{d} y \\ & = 2 C \int \frac {x \mathrm{d} y - y \mathrm{d} x}{x ^ {2} + y ^ {2}} + C ^ {\prime \prime} = 2 C \operatorname{arctg} \frac {y}{x} + C ^ {\prime \prime}, \end{array}
$$

从而

$$
\begin{array}{r l} f (z) & = C \left[ \ln (x ^ {2} + y ^ {2}) + 2 \mathrm{i} \operatorname{arctg} \frac {y}{x} \right] + C ^ {\prime} + \mathrm{i} C ^ {\prime \prime} \\ & = \mathrm{e} \ln z + k (z \neq 0, \infty) (\mathrm{e} \text {为实常数}, k \text {为复}) \end{array}
$$

这里 $\ln z$ 是 $\operatorname{Ln} z$ 的主值支，故 $f(z)$ 在沿负实轴割破的 $z$ 平面上解析.

(2) 当 $A = -1$ 时, $u = x^{2} - y^{2}$ , 而 $P$ 适合 $P'' = 0$ , 所以 $P = C_{u} + C' = C(x^{2} - y^{2}) + C'$ . 由 C. - R. 方程 $\frac{\partial P}{\partial x} = 2C_{x} = \frac{\partial Q}{\partial y}, \frac{\partial P}{\partial y} = -2C_{y} = -\frac{\partial Q}{\partial x}$ . 所以 $Q = 2C \int (y \mathrm{~d} x + x \mathrm{~d} y) + C'' = 2C_{xy} + C''$ . 于是 $f(z) = C(x^{2} - y^{2} + 2 \mathrm{i} x y) + C' + \mathrm{i} C'' = C(x + \mathrm{i} y)^{2} + C' + \mathrm{i} C'' = C_{z^{2}} + k$ , 这里 $C$ 为实常数, $k$ 为复常数, $f(z)$ 在 $z$ 平面上解析.

7. 证明: 对于任意取定的点 $z \in G$ (图3-12), 取充分大的正数 $R_{0}$ , 作圆周 $k_{R_{0}}: |z| = R_{0}$ , 包含曲线 $C$ 及点 $z$ , 则依假设条件知 $f(z)$ 在 $C$ 与 $k_{R_{0}}$ 所围的复连通区域 $G'$ 内及边界上解析根据 Cauchy 积分公式得 $f(z) = \frac{1}{2\pi\mathrm{i}} \int_{C^{-}} \frac{f(\xi)}{\xi - z} \mathrm{d}\xi + \frac{1}{2\pi\mathrm{i}} \int_{k_{R_{0}}} \frac{f(\xi)}{\xi - z} \mathrm{d}\xi$ , 所以

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/c9616610cbab43ad6dec8f685c2f0f1680a4e667b716e6520637ef727c61fce8.jpg)



图3-12


$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = - f (z) + \frac {1}{2 \pi \mathrm{i}} \int_ {k _ {R _ {0}}} \frac {f (\xi)}{\xi - z} = \mathrm{d} \xi .\tag{①}
$$

设 $F(\xi) = \frac{f(\xi)}{\xi - z}$ , 则 $F(\xi)$ 在 $|\xi| \geqslant R_0$ 上解析.

又因为 $\lim_{z\to \infty}f(z) = \alpha$ ，所以 $\lim_{\xi \to \infty}\xi F(\xi) = \lim_{\xi \to \infty}\frac{f(\xi)}{1 - \frac{z}{\xi}} = \alpha .$ 

故根据以往结果，对任何 $R \geqslant R_0$ ，有 $\frac{1}{2\pi\mathrm{i}} \int_{k_R} F(\xi) \, \mathrm{d}\xi = \alpha.$ 

$$
k _ {R}: | z | = R.
$$

再由柯西定理有 $\int_{k_{R_0}} F(\xi) \mathrm{d}\xi = \int_{k_R} F(\xi) \mathrm{d}\xi.$ 

由此，由 ① 式得 $\frac{1}{2\pi\mathrm{i}}\int_{C}\frac{f(\xi)}{\xi - z}\mathrm{d}\xi = -f(z) + \alpha.$ 

又若 $z \in \operatorname{int}(c)$ 则 $\frac{f(\xi)}{\xi - z}$ 在 $\overline{G'}$ 上解析, 从而根据复连通区域的 Cauchy 定理, 有

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = \frac {1}{2 \pi \mathrm{i}} \int_ {k _ {R _ {0}}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = a.\tag{②}
$$

由 ①, ② 即得的求结果.

# 第 4 章 | 解析函数的幂级数表示法

# 本章知识结构及内容小结

【本章知识结构】

复数项级数

复级数的基本性质

一致收敛函数项级数

解析函数项级数

幂级数的敛散性

幂级数收敛半径的求法

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/9729be12d3d18041b7826854451ad333440059424969186d25d38156f1db30ab.jpg)


幂级数

解析函数的幂级数表示法幂级数和函数的解析性

解析函数的
泰勒(Taylor)定理泰勒(Taylor)定理

幂级数的和函数在收敛圆周上的状况

一些初等函数的泰勒展式

解析函数零点的
孤立性及唯一性定理解析函数零点的孤立性

唯一性定理

最大模原理

## 第4章 解析函数的幂级数表示法

## 【本章内容小结】

## 1. 复级数的基本性质

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>复数项级数</td><td>定义4.1 对于复数项的无穷级数<eq>\sum_{n=1}^{\infty} a_n = a_1 + a_2 + \cdots + a_n + \cdots,</eq>命 <eq>s_n = a_1 + a_2 + \cdots + a_n</eq>(部分和).若复数列 <eq>s_n (n=1, 2, \cdots)</eq> 以有限复数 <eq>s</eq> 为极限,即若<eq>\lim_{n \to \infty} s_n = s,</eq>则称复数项无穷级数收敛于 <eq>s</eq>,且称 <eq>s</eq> 为级数的和,写成<eq>s = \sum_{n=1}^{\infty} a_n.</eq>若复数列 <eq>s_n (n=1,2, \cdots)</eq> 无有限极限,则称级数为发散.定理4.1 设 <eq>\alpha_n = a_n + ib_n (n=1,2, \cdots), a_n</eq> 及 <eq>b_n</eq> 为实数,则复级数 <eq>\sum_{n=1}^{\infty} \alpha_n</eq> 收敛于 <eq>s = a + ib (a,b \text{为实数})</eq> 的充要条件为:实级数 <eq>\sum_{n=1}^{\infty} a_n</eq> 及 <eq>\sum_{n=1}^{\infty} b_n</eq> 分别收敛于 <eq>a</eq> 及 <eq>b</eq>.定理4.2 复级数 <eq>\sum_{n=1}^{\infty} a_n</eq> 收敛的充要条件为:对任给 <eq>\varepsilon &gt; 0</eq>,存在正整数 <eq>N = N(\varepsilon)</eq>,当 <eq>n &gt; N</eq>,对 <eq>\forall p \in \mathbb{N}</eq>,有<eq>|a_{n+1} + a_{n+2} + \cdots + a_{n+p}| &lt; \varepsilon</eq>特别,当 <eq>p = 1</eq> 时,则必 <eq>|a_{n+1}| &lt; \varepsilon</eq>,即 <eq>\lim_{n \to \infty} a_n = 0</eq>.定理4.3 复级数 <eq>\sum_{n=1}^{\infty} a_n</eq> 收敛的一个充分条件为级数 <eq>\sum_{n=1}^{\infty} |a_n|</eq> 收敛.定义4.2 若级数 <eq>\sum_{n=1}^{\infty} |a_n|</eq> 收敛,则原级数 <eq>\sum_{n=1}^{\infty} a_n</eq> 称为绝对收敛,非绝对收敛的收敛级数,称为条件收敛.定理4.4 (1)一个绝对收敛的复级数的各项可以任意重排次序,而不致改变其绝对收敛性,亦不致改变其和.(2)两个绝对收敛的复级数 <eq>s = \sum_{n=1}^{\infty} a_n, s&#x27; = \sum_{n=1}^{\infty} a&#x27;_n</eq>,则其柯西乘积 <eq>\sum_{n=1}^{\infty} (a_1 a&#x27;_n + a_2 a&#x27;_{n-1} + \cdots + a_n a&#x27;_1) = \sum_{n=1}^{\infty} \sum_{k=1}^{\infty} (a_k a&#x27;_{(n+1)-k})</eq> 也绝对收敛,且其和为 <eq>ss&#x27;</eq>.</td><td>I. 若实级数 <eq>\sum_{n=1}^{\infty} a_n</eq> 与 <eq>\sum_{n=1}^{\infty} b_n</eq> 中有一个发散 <eq>\Rightarrow</eq> 复级数 <eq>\sum_{n=1}^{\infty} \alpha_n</eq> 发散.II. 若级数 <eq>\sum_{n=1}^{\infty} \alpha_n</eq> 收敛 <eq>\Rightarrow</eq> 数列 <eq>\{\alpha_n\}</eq> 有界.III. 若 <eq>\alpha_n \to 0, n \to \infty \Rightarrow</eq> 级数 <eq>\sum_{n=1}^{\infty} \alpha_n</eq> 发散.IV. 若级数 <eq>\sum_{n=1}^{\infty} a_n</eq> 中略去有限个项,则所得级数与原级数同为收敛或发散.</td></tr></table>

## 第4章 解析函数的幂级数表示法

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>一致收敛的复函数项级数</td><td>定义4.3 设复变函数项级数<eq>f_1(z) + f_2(z) + \cdots + f_n(z) + \cdots</eq>的各项均在点集E上有定义,且在E上存在一个函数f(z),对于E上的每一点z,级数均收敛于f(z),则称f(z)的级数的和函数,记为<eq>f(z) = \sum_{n=1}^{\infty} f_n(z)</eq>.定义4.4 对于定义4.3中的级数,如果在点集E上有一个函数f(z),使对任意给定的ε&gt;0,存在正整数N=N(ε),当n&gt;N时,对一切的z∈E均有<eq>|f(z) - s_n(z)| &lt; \varepsilon</eq>则称级数在E上一致收敛于f(z).定义4.4′ <eq>\sum_{n=1}^{\infty} f_n(z)</eq> 在点集E上不一致收敛于f(z)⇔∃某个ε0&gt;0,对任何整数N&gt;0,∃整数n0&gt;N时,总有某个z0∈E,使<eq>|f(z_0) - s_{n_0}(z_0)| \geqslant \varepsilon_0</eq>.定理4.5(柯西一致收敛准则) 定义4.3中定义的级数在点集E上一致收敛于某函数的充要条件是:任给ε&gt;0,存在正整数N=N(ε),使当n&gt;N时,对一切z∈E,有<eq>|f_{n+1}(z) + \cdots + f_{n+p}(z)| &lt; \varepsilon \quad (p=1,2,\cdots)</eq>定理4.5′ <eq>\sum_{n=1}^{\infty} f_n(z)</eq> 在点集E上不一致收敛⇔∃某个ε0&gt;0,对任何正整数N,∃整数n0,使当n0&gt;N,总有某个z0∈E及某个正整数p0,有<eq>|f_{n_0+1}(z_0) + f_{n_0+2}(z_0) + \cdots + f_{n_0+p_0}(z_0)| \geqslant \varepsilon_0</eq>优级数准则:如果有正数列Mn(n=1,2,···),使对一切z∈E,有<eq>|f_n(z)| \leqslant M_n(n=1,2,\cdots)</eq>而且正项级数<eq>\sum_{n=1}^{\infty} M_n</eq>收敛,则复函数项级数<eq>\sum_{n=1}^{\infty} f_n(z)</eq>在集E上绝对收敛且一致收敛.这样的正项级数<eq>\sum_{n=1}^{\infty} M_n</eq>称为复函数项级数<eq>\sum_{n=1}^{\infty} f_n(z)</eq>的优级数.</td><td>I.定义4.3的“ε-N”说法:任给ε&gt;0,以及给定的z∈E,存在正整数N=N(ε,z),使当n&gt;N时,有<eq>|f(z) - s_n(z)| &lt; \varepsilon</eq>式中<eq>s_n(z) = \sum_{k=1}^{n} f_k(z)</eq>.II.定义4.3中的正整数N=N(ε,z),一般地说,不仅依赖于ε,而且依赖于z.III.根据定义4.4,证明定义4.3中的级数在点集E上一致收敛于f(z)的关键,是找不依赖于z的正整数N,使当n&gt;N时,<eq>|f(z) - s_n(z)| &lt; \varepsilon</eq>成立.因此,一般是先如下加强不等式<eq>|f(z) - s_n(z)| \leqslant P_n(z) \leqslant Q_n</eq>,并对∀ε&gt;0,由Qn&lt;ε找N.IV.优级数准则是一个被广泛应用的方法.因为它把判别复函数项级数的一致收敛性转化为判别正项级数的收敛性,而实现后者较容易;另外,优级数准则同时还可以判定绝对收敛性.</td></tr></table>

## 第4章 解析函数的幂级数表示法

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>解析函数项级数</td><td>定理4.6 设级数<eq>\sum_{n=1}^{\infty}f_n(z)</eq>的各项的点集E上连续,并且一致收敛于<eq>f(z)</eq>,则和函数<eq>f(z)=\sum_{n=1}^{\infty}f_n(z)</eq>也在E上连续。定理4.7 设函数<eq>\sum_{n=1}^{\infty}f_n(z)</eq>的各项在曲线C上连续,并且在C上一致收敛于<eq>f(z)</eq>,则沿C可以逐项积分<eq>\int_{C}f(z)\mathrm{d}z=\sum_{n=1}^{\infty}\int_{C}f_n(z)\mathrm{d}z</eq>。定义4.5 设函数<eq>f_n(z)(n=1,2,\cdots)</eq>定义于区域D内,若级数<eq>\sum_{n=1}^{\infty}f_n(z)</eq>在D内任一有界闭集上一致收敛,则称此级数在D内内闭一致收敛。定理4.8 级数<eq>\sum_{n=1}^{\infty}f_n(z)</eq>在圆K:<eq>|z-a|&lt;R</eq>内闭一致收敛的充要条件为:对任意正数ρ,只要ρ级数<eq>\sum_{n=1}^{\infty}f_n(z)</eq>在闭圆<eq>\overline{k}_{\rho}:\left|z-a\right|\leqslant\rho</eq>上一致收敛。定理4.9 设(1)函数<eq>f_n(z)(n=1,2,\cdots)</eq>在区域D内解析。(2)<eq>\sum_{n=1}^{\infty}f_n(z)</eq>在D内内闭一致收敛于函数<eq>f(z)</eq>:<eq>f(z)=\sum_{n=1}^{\infty}f_n(z)</eq>,则(1)函数<eq>f(z)</eq>在区域D内解析。(2)<eq>f^{(p)}(z)=\sum_{n=1}^{\infty}f_n^{(p)}(z)</eq>(<eq>z\in D,p=1,2,\cdots</eq>)。</td><td>I.级数<eq>\sum_{n=1}^{\infty}f_n(z)</eq>在D内一致收敛<eq>\not\equiv</eq>在D内内闭一致收敛。II.定理4.9还有如下结论:<eq>\sum_{n=1}^{\infty}f_n^{(p)}(z)</eq>在D内内闭一致收敛于<eq>f^{(p)}(z)(p=1,2,\cdots)</eq>。</td></tr></table>

## 第4章 解析函数的幂级数表示法

## 2. 幂级数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>幂级数的敛散性</td><td>具有<eq>\sum_{n=0}^{\infty}c_n(z-a)^n=c_0+c_1(z-a)+c_2(z-a)^2+\cdots</eq>形式的复函数项级数,其中<eq>c_0,c_1,c_2,\cdots</eq>和a都是复常数.定理4.10 如果幂级数<eq>\sum_{n=0}^{\infty}c_n(z-a)^n</eq>在某点<eq>z_1(\neq a)</eq>收敛,则它必在圆<eq>K:|z-a|&lt;|z_1-a|</eq>(即以a为中心,圆周通过<eq>z_1</eq>的圆)内绝对收敛且内闭一致收敛.推理4.11 若幂级数<eq>\sum_{n=0}^{\infty}c_n(z-a)^n</eq>在某点<eq>z_2(\neq a)</eq>发散,则它在以a为心并通过<eq>z_2</eq>的圆周外部发散.</td><td></td></tr><tr><td>收敛半径R的求法</td><td>定理4.12 如果幂级数<eq>\sum_{n=0}^{\infty}c_n(z-a)^n</eq>的系数<eq>c_n</eq>合于<eq>\lim_{n\to\infty}\left|\frac{c_{n+1}}{c_n}\right|=l</eq>, (达朗贝尔(D&#x27;Alembert))或<eq>\lim_{n\to\infty}\sqrt[n]{|c_n|}=l</eq>, (柯西)或<eq>\lim_{n\to\infty}\sqrt[n]{|c_n|}=l</eq>, (柯西—阿达马)则幂级数<eq>\sum_{n=0}^{\infty}c_n(z-a)^n</eq>的收敛半径<eq>R=\begin{cases}\frac{1}{l},&amp;l\neq0,l\neq+\infty;\\0,&amp;l=+\infty;\\+\infty,&amp;l=0.\end{cases}</eq></td><td>所有幂级数<eq>\sum_{n=0}^{\infty}c_n(z-a)^n</eq>在收敛圆周上的敛散性有如下三种可能:(1)处处发散;(2)既有收敛点,又有发散点;(3)处处收敛.</td></tr><tr><td>幂级数和函数的解析性</td><td>定理4.13 (1)幂级数 <eq>f(z)=\sum_{n=0}^{\infty}c_n(z-a)^n</eq>的和函数<eq>f(z)</eq>在其收敛圆<eq>K:|z-a|&lt;R(0&lt;R\leqslant+\infty)</eq>内解析.(2)在<eq>K</eq>内,幂级数<eq>f(z)=\sum_{n=0}^{\infty}c_n(z-a)^n</eq>可以逐项求导至任意阶,即<eq>f^{(p)}(z)=p!c_p+(p+1)p\cdots2c_{p+1}(z-a)+\cdots+n(n-1)\cdots(n-p+1)c_n(z-a)^{n-p}+\cdots,(p=1,2,\cdots)</eq>.还有,<eq>f^{(p)}(z)</eq>与<eq>f(z)</eq>的收敛半径<eq>R</eq>相同.(3)<eq>c_p=\frac{f^{(p)}(a)}{p!}(p=0,1,2,\cdots)</eq>.</td><td></td></tr></table>

## 第4章 解析函数的幂级数表示法

## 3. 解析函数的泰勒(Taylor)展式

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>泰勒(Taylor)定理</td><td>定理4.14(泰勒定理)设<eq>f(z)</eq>在区域<eq>D</eq>内解析,<eq>a\in D</eq>,只要圆<eq>K:|z-a|由第三章的柯西不等式知,若\( f(z)</eq>在<eq>|z-a|&lt;R</eq>内解析,则其泰勒系数<eq>c_n</eq>满足柯西不等式<eq>|c_n|\leqslant\frac{\max\limits_{|z-a|=ρ}|f(z)|}{ρ^n}(0&lt;ρ&lt;R,n=0,1,2,\cdots).</eq>其中系数<eq>c_n=\frac{1}{2\pi\mathrm{i}}\int_{\Gamma_\rho}\frac{f(\zeta)}{(\zeta-a)^{n+1}}\mathrm{d}\zeta=\frac{f^{(n)}(a)}{n!}.</eq><eq>(\Gamma_\rho:|\zeta-a|=ρ,0&lt;ρ&lt;R;n=0,1,2,\cdots)</eq>且展式是唯一的。定义4.6上面定理的展式称为<eq>f(z)</eq>在点<eq>a</eq>的泰勒展式,系数<eq>c_n</eq>称为其泰勒系数,而<eq>\sum_{n=0}^{\infty}c_n(z-a)^n</eq>此时称为<eq>f(z)</eq>在点<eq>a</eq>的泰勒级数。定理4.15函数<eq>f(z)</eq>在区域<eq>D</eq>内解析的充要条件为:<eq>f(z)</eq>在<eq>D</eq>内任一点<eq>a</eq>的邻域内可展成<eq>z-a</eq>的幂级数,即泰勒级数。</td><td>由第三章的柯西不等式知,若<eq>f(z)</eq>在<eq>|z-a|&lt;R</eq>内解析,则其泰勒系数<eq>c_n</eq>满足柯西不等式<eq>|c_n|\leqslant\frac{\max\limits_{|z-a|=ρ}|f(z)|}{ρ^n}(0&lt;ρ&lt;R,n=0,1,2,\cdots).</eq></td></tr><tr><td>幂级数的和函数在其收敛圆周上的状况</td><td>定理4.16如果幂级数<eq>\sum_{n=0}^{\infty}c_n(z-a)^n</eq>的收敛半径<eq>R&gt;0</eq>,且<eq>f(z)=\sum_{n=0}^{\infty}c_n(z-a)^n</eq><eq>(z\in K:|z-a|I.即使幂级数在其收敛圆周上处处收敛,其和函数在收敛圆周上仍然至少有一个奇点。则\( f(z)</eq>在收敛圆周<eq>C:|z-a|=R</eq>上至少有一奇点,即不可能有这样的函数<eq>F(z)</eq>存在,它在<eq>|z-a|&lt;R</eq>内与<eq>f(z)</eq>恒等,而在<eq>C</eq>上处处解析。确定收敛半径<eq>R</eq>的求法:设<eq>f(z)</eq>在点<eq>a</eq>解析,<eq>b</eq>是<eq>f(z)</eq>的奇点中距<eq>a</eq>最近的一个奇点,则<eq>|b-a|=R</eq>即为<eq>f(z)</eq>在点<eq>a</eq>的邻域内的幂级数展式<eq>\sum_{n=0}^{\infty}c_n(z-a)^n</eq>的收敛半径。</td><td>I.即使幂级数在其收敛圆周上处处收敛,其和函数在收敛圆周上仍然至少有一个奇点。II.此定理在一方面建立了幂级数的收敛半径与此幂级数所代表的函数的性质之间的密切关系;同时还表明幂级数的理论只有在复数域内才弄得完全明白。</td></tr></table>

## 第4章 解析函数的幂级数表示法

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>一些初等函数的泰勒展式</td><td><eq>e^{z} = \sum_{n=0}^{\infty} \frac{z^{n}}{n!} \quad (|z| &lt; +\infty),</eq><eq>\cos z = \sum_{n=0}^{\infty} \frac{(-1)^{n} z^{2n}}{(2n)!} \quad (|z| &lt; +\infty),</eq><eq>\sin z = \sum_{n=0}^{\infty} \frac{(-1)^{n} z^{2n+1}}{(2n+1)!} \quad (|z| &lt; +\infty),</eq><eq>(\ln(1+z))_{k} = 2k\pi i + z - \frac{z^{2}}{2} + \frac{z^{3}}{3} + \cdots + (-1)^{n-1} \frac{z^{n}}{n} + \cdots \quad (|z| &lt; 1; k=0, \pm 1, \pm 2, \cdots),</eq><eq>(1+z)^{\alpha} \xlongequal{\text{主值支}} 1 + \alpha + \frac{\alpha(\alpha-1)}{2!} z^{2} + \cdots + \frac{\alpha(\alpha-1) \cdots (\alpha-n+1)}{n!} z^{n} + \cdots \quad (|z| &lt; 1),</eq><eq>\frac{1}{1-z} = \sum_{n=0}^{\infty} z^{n} \quad (|z| &lt; 1).</eq></td><td></td></tr></table>

4. 解析函数零点的孤立性及唯一性定理

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td rowspan="2">解析函数零点的孤立性</td><td>定义4.7 设函数<eq>f(z)</eq>在解析区域<eq>D</eq>内点<eq>a</eq>的值为零,则称<eq>a</eq>为解析函数<eq>f(z)</eq>的零点.定理4.17 不恒为零的解析函数<eq>f(z)</eq>以<eq>a</eq>为<eq>m</eq>级零点的充要条件为<eq>f(z)=(z-a)^{m}\varphi(z)</eq>,其中<eq>\varphi(z)</eq>在点<eq>a</eq>的邻域<eq>|z-a|为方便应用,推论4.19中条件(2)可代换成更强的条件“\( f(z)</eq>在<eq>K</eq>内某一子区域(或一小段弧)上等于0”.</td><td rowspan="2">为方便应用,推论4.19中条件(2)可代换成更强的条件“<eq>f(z)</eq>在<eq>K</eq>内某一子区域(或一小段弧)上等于0”.</td></tr><tr><td>定理4.18 如在<eq>|z-a|&lt;R</eq>内的解析函数<eq>f(z)</eq>不恒为零,<eq>a</eq>为其零点,则必有<eq>a</eq>的一个邻域,使得<eq>f(z)</eq>在其中无异于<eq>a</eq>的零点.(简单说来就是:不恒为零的解析函数的零点必是孤立的).推论4.19 设(1)函数<eq>f(z)</eq>在邻域<eq>K:|z-a|&lt;R</eq>内解析;(2)在<eq>K</eq>内有<eq>f(z)</eq>的一列零点<eq>\{z_{n}\}(z_{n} \neq a)</eq>收敛于<eq>a</eq>,则<eq>f(z)</eq>在<eq>K</eq>内必恒为零.</td></tr></table>

## 第4章 解析函数的幂级数表示法

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>唯一性定理</td><td>定理4.20 设(1)函数<eq>f_1(z)</eq>和<eq>f_2(z)</eq>在区域D内解析;(2)D内有一个收敛于<eq>a\in D</eq>的点列<eq>\{z_n\}(z_n\neq a)</eq>,在其上<eq>f_1(z)</eq>和<eq>f_2(z)</eq>值相等,则<eq>f_1(z)</eq>和<eq>f_2(z)</eq>在D内恒等.推论4.21 设在区域D内解析函数<eq>f_1(z)</eq>及<eq>f_2(z)</eq>在D内的某一子区域(或一小段弧)上相等,则它们必在区域D内恒等.推论4.22 一切在实轴上成立的恒等式(例如,<eq>\sin^2 z+\cos^2 z=1</eq>,<eq>\sin 2z=2\sin z\cos z</eq>等等)在z平面上也成立,只要这个恒等式的等号两边在z平面上都是解析的.</td><td>I.推论4.19显然包含在定理4.20中,因此它们和推论4.21、4.22在引用时都称为解析函数的唯一性定理.II.唯一性定理揭示了解析函数一个非常深刻的性质,函数在区域D内的局部值确定了函数在区域D内整体的值,即局部与整体之间有着十分紧密的内在联系.</td></tr><tr><td>最大模原理</td><td>定理4.23 (最大模原理)设函数<eq>f(z)</eq>在区域D内解析,则<eq>|f(z)|</eq>在D内任何点都不能达到最大值,除非在D内<eq>f(z)</eq>恒等于常数.推论4.24 设(1)函数<eq>f(z)</eq>在有界区域D内解析,在闭域<eq>\overline{D}=D+\partial D</eq>上连续;(2)<eq>|f(z)|\leqslant M</eq>(<eq>z\in\overline{D}</eq>),则除<eq>f(z)</eq>为常数的情形外,<eq>|f(z)|&lt;M</eq>(<eq>z\in D</eq>).</td><td>I.在柯西不等式中的<eq>M(R)=\max_{|z-a|=R}|f(z)|</eq>,现在也可以理解为<eq>M(R)=\max_{|z-a|\leqslant R}|f(z)|</eq>II.这里可以应用第七章定理7.1的保域定理,来作出最大模原理的几何解释.III.最大模原理说明了解析函数在区域边界上的最大模可以限制区域内的最大模.这也是解析函数特有的性质.</td></tr></table>


5. 重点、难点与考点


<table><tr><td>重点</td><td>泰勒定理,解析函数零点孤立性、唯一性及最大模原理.</td></tr><tr><td>难点</td><td>唯一性及最大模原理.</td></tr><tr><td>考点</td><td>泰勒定理,解析函数零点孤立性、唯一性及最大模原理.</td></tr></table>

## 经典例题解析

基本题型 I: 复级数敛散性的判定

例 1 判断下列复级数的敛散性, 若收敛指明条件收敛还是绝对收敛.
(1) $\sum_{n=1}^{\infty}\frac{i^{n}}{n};$ (2) $\sum_{n=1}^{\infty}\frac{i^{n}}{n!};$ (3) $\sum_{n=1}^{\infty}e^{in}.$ 

【思路探索】 复数项级数敛散性判定常考虑以下几方面：

① 先观察通项极限是否趋向于零,若不趋向于零,必发散;若趋向于零,再作进一步判断;

② 分别观察实部与虚部所组成级数的敛散性；

③ 通项取模之后的正项级数的敛散性.

解:(1) 因为 $\sum_{n=1}^{\infty}\frac{i^{n}}{n}=i-\frac{1}{2}-\frac{i}{3}+\frac{1}{4}+\frac{i}{5}+\cdots$ $=\left(-\frac{1}{2}+\frac{1}{4}-\frac{1}{6}+\cdots\right)+i\left(1-\frac{1}{3}+\frac{1}{5}-\cdots\right)$ 

而级数 $\sum_{n=1}^{\infty} \frac{(-1)^n}{2n}$ 与级数 $\sum_{n=1}^{\infty} \frac{(-1)^{n-1}}{(2n-1)}$ 都收敛.

所以级数 $\sum_{n=1}^{\infty} \frac{\mathrm{i}^{n}}{n}$ 收敛.

但级数 $\sum_{n=1}^{\infty}\left|\frac{\mathrm{i}^n}{n}\right| = \sum \frac{1}{n}$ 发散，所以级数 $\sum_{n=1}^{\infty}\frac{\mathrm{i}^n}{n}$ 条件收敛.

(2) 因为 $\sum_{n=1}^{\infty}\left|\frac{i^{n}}{n!}\right|=\sum_{n=1}^{\infty}\frac{1}{n!}$ 收敛, 所以级数 $\sum_{n=1}^{\infty}\frac{i^{n}}{n!}$ 绝对收敛.

(3) 因为 $\lim_{n\to\infty}e^{in}\rightarrow0$ ，所以级数 $\sum_{n=1}^{\infty}e^{in}$ 发散.
基本题型Ⅱ：复函数项级数一致收敛的判定

例2 求证: 级数 $\sum_{n=1}^{\infty}\frac{z^{n}}{1-z^{n}}$ 在 $|z|\geqslant1$ 上发散; 在 $|z|<1$ 内绝对级敛且内闭一致收敛, 但非一致收敛.

【思路探索】 复函数项级数一致收敛,常有以下几种方法:

① 定义. 此种方法前提是部分和与和函数都能通过观察计算出;

② 柯西(Cauchy)准则判别法；

③ 优级数判别法.

不一致收敛的判定可根据定义或柯西(Cauchy)准则对应给出.

证明:(1) 因为当 $\left| z \right| \geqslant 1$ 时,有

$$
\left| \frac {z ^ {n}}{1 - z ^ {n}} \right| \geqslant \frac {| z | ^ {n}}{1 + | z | ^ {n}} \geqslant \frac {| z | ^ {n}}{| z | ^ {n} + | z | ^ {n}} = \frac {1}{2},
$$

所以当 $|z|\geqslant 1$ 时，级数发散.

(2) 设 $|z| \leqslant \rho < 1$ , 则存在正整数 $N$ , 当 $n > N$ 时, $|z|^n \leqslant \rho^n < \frac{2}{3}$ , 从而 $\left|\frac{z^n}{1 - z^n}\right| \leqslant \frac{|z|^n}{1 - |z|^n} < \frac{\rho^n}{1 - \frac{2}{3}} = 3\rho^n (n > N)$ ,

而 $\sum_{n=1}^{\infty} 3\rho^n$ 为收敛的优级数. 因此级数 $\sum_{n=1}^{\infty} \frac{z^n}{1 - z^n}$ 在 $|z| < 1$ 内绝对收敛且内闭一致收敛.

(3) 级数在 $|z| < 1$ 内非一致收敛. 事实上, 在 $|z| < 1$ 内存在一个点列 $z_{n} = \frac{n}{n + 1}$ (从比 1 小的正数去接近 1), 使得

$$
\begin{array}{r l}\left| \sum_ {k = n} ^ {\infty} f _ {k} (z _ {n}) \right|&= \frac {\left(\frac {n}{n + 1}\right) ^ {n}}{1 - \left(\frac {n}{n + 1}\right) ^ {n}} + \frac {\left(\frac {n}{n + 1}\right) ^ {n + 1}}{1 - \left(\frac {n}{n + 1}\right) ^ {n + 1}} + \dots\\&> \left(\frac {n}{n + 1}\right) ^ {n} + \left(\frac {n}{n + 1}\right) ^ {n + 1} + \dots\\&= (n + 1) \left(\frac {n}{n + 1}\right) ^ {n}\\&= (n + 1) \left(\frac {1}{1 + \frac {1}{n}}\right) ^ {n} \rightarrow \infty \quad n \rightarrow \infty ,\end{array}
$$

故级数 $\sum_{n=1}^{\infty} \frac{z^n}{1 - z^n}$ 在 $|z| < 1$ 内不一致收敛.

基本题型Ⅲ: 求幂级数收敛半径

例3 求下列幂级数的收敛半径：

(1) $\sum_{n=1}^{\infty} \frac{1}{n(n+1)} z^n$ ; (2) $\sum_{n=0}^{\infty} [2 + (-1)^n]^n z^n$ . 

【思路探索】套用柯西—阿达马公式直接计算.

解:(1) 因为 $c_{n}=\frac{1}{n(n+1)}$ ,

$$
\begin{array}{l}R = \lim _ {n \rightarrow \infty} \left| \frac {c _ {n}}{c _ {n + 1}} \right| = \lim _ {n \rightarrow \infty} \frac {1}{n (n + 1)} / \frac {1}{(n + 1) (n + 2)}\\= \lim _ {n \rightarrow \infty} \frac {(n + 2) (n + 1)}{n (n + 1)} = 1.\end{array}
$$

(2) $c_{n}=\left[2+(-1)^{n}\right]^{n}$ , 

虽然 $\sqrt[n]{|c_{n}|}=2+(-1)^{n}$ ，当 $n\to\infty$ 时，极限不存在，但却有 $\lim_{n\to\infty}\sqrt[n]{2|c_{n}|}=$ $\overline{\lim}_{n\to\infty}[2+(-1)^{n}]=3$ ，所以此幂级数收敛半径 $R=\frac{1}{3}$ .

基本题型 IV: 将函数展成泰勒级数

例4 将下列函数展成 $z$ 的幂级数：

## 第4章 解析函数的幂级数表示法

(1) $f(z) = \frac{4z^2 + 30z + 68}{(z + 4)^2(z - 2)};$ (2) $f(z) = \frac{z}{\mathrm{e}^z - 1}$ . 

【思路探索】 把函数在某解析点邻域内展成泰勒级数通常有两种方法：

① 泰勒定理. 将系数 $c_{n}$ 逐项求出, 此方法在具体解题时很少用, 主要是由于计算量偏大.

② 间接法. 借助于熟知的一些初等函数的泰勒展式, 通过级数的四则运算复合而得到的, 这是最常用的方法.

解:(1) $f(z)=\frac{4z^{2}+30z+68}{(z+4)^{2}(z-2)}$ $=\frac{4}{z-2}-\frac{2}{(z+4)^{2}}$ ,

$$
\begin{array}{r l} \text {而} \frac {4}{z - 2} & = \frac {- 2}{1 - \frac {z}{2}} = - 2 \left(1 + \frac {z}{2} + \frac {z ^ {2}}{2 ^ {2}} + \dots\right) \\ & = - 2 \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}}, | z | <   2. \end{array}
$$

$$
\begin{array}{r l} \frac {- 2}{(z + 4) ^ {2}} & = \frac {- 1}{8} \cdot \frac {1}{\left(1 + \frac {z}{4}\right) ^ {2}} \\ & = - \frac {1}{8} \cdot \left[ 1 - 2 \left(\frac {z}{4}\right) + \frac {6}{2 !} \left(\frac {z}{4}\right) ^ {2} - \dots \right] ^ {2} \\ & = \frac {1}{8} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n + 1} (n + 1) \left(\frac {z}{4}\right) ^ {n}, | z | <   4 \end{array}
$$

故

$$
\begin{array}{r l} f (z) & = - 2 \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n}} + \frac {1}{8} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n + 1} (n + 1) \left(\frac {z}{4}\right) ^ {n} \\ & = \sum_ {n = 0} ^ {\infty} \left[ (- 1) ^ {n + 1} \frac {n + 1}{2 ^ {2 n + 3}} - \frac {1}{2 ^ {n - 1}} \right] z ^ {n}, | z | <   2 \end{array}
$$

【方法点击】这里收敛半径 $R = \min \{R_1, R_2\}$ ，这里2恰好是 $z_0 = 0$ 到最近奇点 $z = 2$ 的距离，即奇点在收敛圆上.

(2) $f(z)$ 在 z 平面上除 0 及 $2k\pi i(k=\pm1,\pm2,\cdots)$ 外解析, 由于

$$
\mathrm{e} ^ {z} - 1 = z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots ,
$$

于是 $f(z)=\frac{z}{\mathrm{e}^{z}-1}=\frac{1}{z+\frac{z^{2}}{2!}+\frac{z^{3}}{3!}+\cdots}.$ 

利用待定系数法求 $f(z)$ 的展式：

设 $f(z)$ 在 $|z| < 2\pi$ 内有展式

$$
f (z) = c _ {0} + c _ {1} z + c _ {2} z ^ {2} + \dots ,
$$

则有 $(c_{0}+c_{1}z+c_{2}z^{2}+\cdots)\cdot\left(1+\frac{z^{2}}{2!}+\frac{z^{3}}{3!}+\cdots\right)=1.$ 

将左端相乘后,比较两端系数,有

## 第4章 解析函数的幂级数表示法

$$
c _ {0} = 1, c _ {0} \cdot \frac {1}{2 !} + c _ {1} = 0, \dots
$$

$$
c _ {0} \cdot \frac {1}{(n + 1) !} + c _ {1} \cdot \frac {1}{n !} + \dots + c _ {n - 1} \cdot \frac {1}{2 !} + c _ {n} = 0,
$$

可以解得：

$$
c _ {0} = 1, c _ {1} = - \frac {1}{2}, c _ {2} = \frac {1}{1 2}, c _ {3} = 0, \dots ,
$$

故 $f(z)=1-\frac{z}{2}+\frac{z^{2}}{12}-\cdots,\quad|z|<2\pi.$ 

基本题型 V: 泰勒定理在证明中的应用

例5 若 $f(z)$ 为整函数，且 $\lim_{r\to +\infty}\frac{M(r)}{r^n} < + \infty .$ 其中， $M(r) = \max_{|z| = n}|f(z)|$ $\Rightarrow f(z)$ 是不高于 $n$ 次的多项式.

【思路探索】将函数在某一恰当解析点展成泰勒级数,证明展式中系数从 $c_{n}$ 之后全为零即可.

证明: 因为 $f(z)$ 为整函数, 可设

$$
f (z) = \sum_ {k = 0} ^ {\infty} c _ {k} z ^ {k}, | z | <   + \infty
$$

其系数的柯西不等式为

$$
\mid c _ {k} \mid \leqslant \frac {M (r)}{r ^ {k}}, (k = 0, 1, 2, \dots)
$$

当 $k \geqslant n + 1$ 时，令 $k = n + p (p \geqslant 1)$ ，则

$$
\lim _ {r \rightarrow + \infty} \frac {M (r)}{r ^ {k}} = \lim _ {r \rightarrow + \infty} \frac {1}{r ^ {p}} \cdot \frac {M (r)}{r ^ {n}} = 0 \quad (k \geqslant n + 1).
$$

所以，当 $k \geqslant n + 1$ 时， $c_k = 0$ ，故 $f(z)$ 是不高于 $n$ 次的多项式.

【方法点击】当 $n = 0$ 时，这个命题就是刘维尔定理，所以它是刘维尔定理的推广.

基本题型 VI: 零点阶数的判定

例6 判断下列函数在零点 $z = 0$ 的阶：

(1) $f(z) = \sin z - \tan z;$ (2) $f(z) = \sin z^2 (\cos z^2 -1).$ 

【思路探索】 判断函数零点阶数有两种方法：

① 定义,通过一直求函数导数,直到找到第一个不为零的导数.其求导次数就为零点阶数;

② 将函数在零点邻域展泰勒级数. 特别当零点阶数比较高时, 此方法比较简单.

解:(1) $f'(0)=(\sin z-\tan z)'\bigg|_{z=0}=(\cos z-\sec^{2}z)\bigg|_{z=0}=0,$ 

$$
f ^ {\prime \prime} (0) = (- \sin z - 2 \sec^ {2} z \tan z) \Big | _ {z = 0} = 0,
$$

$$
f ^ {\prime \prime \prime} (0) = (- \cos z - 2 \sec^ {2} z \tan^ {2} z - 2 \sec^ {4} z) \Big | _ {z = 0} = - 3 \neq 0,
$$

## 第4章 解析函数的幂级数表示法

从而 z = 0 为 $f(z) = \sin z - \tan z$ 的 3 阶零点.

(2) $f(z) = \left(z^{2} - \frac{z^{6}}{3!} +\frac{z^{10}}{5!} -\dots\right)\left(-\frac{z^{4}}{2!} +\frac{z^{8}}{4!} -\dots\right)$ $= z^{6}\varphi (z)\quad (|z| <   + \infty),$ 

其中， $\varphi(z) = \left(1 - \frac{z^4}{3!} + \frac{z^8}{5!} - \cdots\right)\left(-\frac{1}{2!} + \frac{z^4}{4!} - \cdots\right)$ 在 $z$ 平面上解析，

且 $\varphi(0) = -\frac{1}{2} \neq 0$ ，所以 $z = 0$ 为 $f(z)$ 的6级零点.

基本题型Ⅶ:唯一性定理的应用

例7 问在原点解析，在 $z = \frac{1}{n} (n = 1,2,\dots)$ 处取下列各组值的函数是否存在？

(1) $1,1,\frac{1}{3},\frac{1}{3},\frac{1}{5},\frac{1}{5},\cdots;$ 

(2) $\frac{1}{3},\frac{2}{5},\frac{3}{7},\frac{4}{9},\cdots.$ 

【思路探索】此种类型主要是先观察自变量与函数值之间的关系:若存在明确关系,直接找到表达式,用唯一性定理验证;若不存在此类函数,利用反证法进行说明.

解:(1) 不存在. 事实上, 若存在函数 $f(z)$ 在 $z=0$ 解析且满足 $f\left(\frac{1}{2k-1}\right)= \frac{1}{2k-1}(k=1,2,\cdots)$ . 由于点列 $\left\{\frac{1}{2k-1}\right\}$ 以 $z=0$ 为极限点, 故由唯一性定理知 $f(z) \equiv z$ (在 $z=0$ 的邻域内), 这与题设 $f\left(\frac{1}{2k}\right)=\frac{1}{2k-1}$ 矛盾.

(2) 由于函数的值点列为 $\frac{n}{2n + 1} = \frac{1}{2 + \frac{1}{n}} (n = 1,2,\dots)$ , 故可作函数 $f(z) = \frac{1}{2 + z}$ , 它在原点 $z = 0$ 解析, 在 $z = \frac{1}{n}$ 取值 $f\left(\frac{1}{n}\right) = \frac{1}{2 + \frac{1}{n}} = \frac{n}{2n + 1} (n = 1,2,\dots)$ . 故所求合题设条件的函数存在, 就是 $f(z) = \frac{1}{2 + z}$ .

基本题型 VIII: 最大模原理的应用

例 8 设 D 是一个有界区域, 其边界为 $\partial D$ , 若 $f_{n}(z)(n=1,2,\cdots)$ 在区域 D 内解析, 在闭域 $\overline{D}$ 上连续, 且级数

$$
\sum_ {n = 1} ^ {\infty} f _ {n} (z) = f _ {1} (z) + f _ {2} (z) + \dots + f _ {n} (z) + \dots
$$

在 $\partial D$ 上一致连续，则 $\sum_{n=1}^{\infty} f_n(z)$ 在闭域 $\overline{D}$ 上一致收敛.

【思路探索】由题设条件,只须证明在 $\partial D$ 上成立的不等式

$$
\left| f _ {n + 1} (z) + f _ {n + 2} (z) + \dots + f _ {n + p} (z) \right| <   \varepsilon
$$

## 第4章 解析函数的幂级数表示法

在区域 D 内也成立, 这对在 D 内解析的函数

$$
f _ {n + 1} (z) + f _ {n + 2} (z) + \dots + f _ {n + p} (z)
$$

来说,自然要用到最大模原理.

证明:由题设条件,对 $\forall\varepsilon>0,\exists N$ , 当 n>N 时, 对 $\forall p\in N$ , 有

$$
\left| f _ {n + 1} (z) + f _ {n + 2} (z) + \dots + f _ {n + p} (z) \right| <   \varepsilon
$$

在 $\partial D$ 上成立，

又由最大模原理, 这个不等式在 D 内也成立, 因此在 $\overline{D}$ 上成立, 再由柯西一致收敛准则知, $\sum_{n=1}^{\infty} f_{n}(z)$ 在闭域 $\overline{D}$ 上一致收敛.

## 本章教材习题全解

## (一)

1. 判断下列级数的敛、散性.

(1) $\sum_{n=1}^{\infty} \frac{i^n}{n}$ ; (2) $\sum_{n=1}^{\infty} \frac{(3+5i)^n}{n!}$ ; (3) $\sum_{n=1}^{\infty} \left(\frac{1+5i}{2}\right)^n$ . 

解:(1) 因为 $i^{2} = -1, i^{3} = -1, i^{4} = 1, \cdots, i^{1} = i$ ，所以

$$
s _ {4 n} = \left(- \frac {1}{2} + \frac {1}{4} - \frac {1}{6} + \dots + \frac {1}{4 n}\right) + i \left(1 - \frac {1}{3} + \frac {1}{5} - \dots - \frac {1}{4 n - 1}\right)
$$

利用交错级数收敛性判别法及极限运算法则知 $\lim_{n\to \infty}s_{4n}$ 存在.

设为 $l$ ，此外，显然有

$$
a _ {4 n + 1} = \frac {\mathrm{i}}{4 n + 1} \rightarrow 0, a _ {4 n + 2} = \frac {- 1}{4 n + 2} \rightarrow 0, a _ {4 n + 3} = \frac {- \mathrm{i}}{4 n + 3} \rightarrow 0.
$$

由此得到 $\lim_{n\to\infty}s_n=l$ ，因此级数收敛，但非绝对收敛。

(2) $\sum_{n=1}^{\infty}\left|\frac{(3+5\mathrm{i})^{n}}{n!}\right|=\sum_{n=1}^{\infty}\frac{1}{n!}(\sqrt{34})^{n}\leqslant\sum_{n=1}^{\infty}\frac{6^{n}}{n!}$ , 可知原级数绝对收敛.

(3) 由于 $\lim_{n\to \infty}\sqrt[n]{|a_n|} = \lim_{n\to \infty}\sqrt[n]{\left|\frac{1 + 5\mathrm{i}}{2}\right|^n} = \left|\frac{1 + 5\mathrm{i}}{2}\right| = \frac{\sqrt{26}}{2} > 1$ ，故原级数发散.

2. 试确定下列幂级数的收敛半径：
(1) $\sum_{n=0}^{\infty}\frac{z^{n}}{n};$ (2) $\sum_{n=0}^{\infty}\frac{nz^{n}}{2^{n}};$ (3) $\sum_{n=1}^{\infty}n^{n}z^{n}.$ 

解：(1) $R = \lim_{n\to \infty}\left|\frac{c_n}{c_{n + 1}}\right| = \lim_{n\to \infty}\frac{n + 1}{n} = 1;$ (2) $R = \lim_{n\to \infty}\left|\frac{c_n}{c_{n + 1}}\right| = \lim_{n\to \infty}\frac{n}{n + 1}\cdot 2 = 2;$ 

## 第4章 解析函数的幂级数表示法

(3) $R = \frac{1}{\lim_{n\to\infty}\sqrt[n]{|c_n|}} = \lim_{n\to\infty}\frac{1}{n} = 0.$ 

3. 如果 $\lim_{n\to \infty}\frac{c_{n + 1}}{c_n}$ 存在 $(\neq \infty)$ ，试证下列三个幂级数有相同的收敛半径：

(1) $\sum c_{n}z^{n}$ (原级数);

(2) $\sum \frac{c_n}{n + 1} z^{n + 1}$ (原级数逐项积分后所成级数);

(3) $\sum nc_{n}z^{n - 1}$ (原级数逐项求导后所成级数).

证明：(1) 如果 $\lim_{n\to \infty}\frac{c_{n + 1}}{c_n} = \lambda \neq \infty$ ，则 $\lim_{n\to \infty}\left|\frac{c_{n + 1}}{c_n}\right| = |\lambda |\neq \infty$ ，则由定理4.12

$\sum c_{n}z^{n}$ 的收敛半径为 $R = \left\{ \begin{array}{ll}\frac{1}{|\lambda|} = \lim_{n\to \infty}\left|\frac{c_n}{c_{n + 1}}\right| & \lambda \neq 0\\ +\infty & \lambda = 0 \end{array} \right.$ 

4. 设 $\sum_{n=0}^{\infty} c_n z^n$ 的收敛半径为 $R (0 < R < +\infty)$ , 并且在收敛圆周上一点绝对收敛. 试证明这个级数对于所有的点 $z: |z| \leqslant R$ 为绝对收敛且一致收敛.

证明：因为 $\sum_{n = 0}^{\infty}|c_nz_0^n| = \sum_{n = 0}^{\infty}|c_n|R^n$ 收敛，而当 $|z|\leqslant R$ 时，

$\sum_{n=0}^{\infty}|c_n z^n| \leqslant \sum_{n=0}^{\infty}|c_n|R^n$ ，因此 $\sum c_n z^n$ 在 $|z| \leqslant R$ 上绝对收敛且一致收敛.

5. 将下列函数展成 z 的幂级数，并指出展式成立的范围：

(1) $\frac{1}{az + b} (a, b$ 为复数，且 $b \neq 0)$ ; (2) $\int_{0}^{z} \mathrm{e}^{z^2} \mathrm{d}z$ ; (3) $\int_{0}^{z} \frac{\sin z}{z} \mathrm{d}z$ ; (4) $\sin^2 z$ ; (5) $\frac{1}{(1 - z)^2}$ .

解:(1) 因为 $\left|u\right|<1$ 时, $\frac{1}{1+u}=\sum_{n=0}^{\infty}(-1)^{n}u^{n}$ . 所以当 $\left|\frac{a}{b}z\right|<1$ ,

即 $|z| < \left|\frac{b}{a}\right|$ 时，有 $\frac{1}{az + b} = \frac{1}{b\left(\frac{a}{b}z + 1\right)} = \frac{1}{b}\sum_{n=0}^{\infty}(-1)^n \cdot \left(\frac{a}{b}z\right)^n$ $= \sum_{n=0}^{\infty}(-1)^n \cdot \frac{a^n}{b^{n+1}} z^n.$ 

(2) 因 $e^{z} = \sum_{n=0}^{\infty} \frac{z^{n}}{n!}, |z| < +\infty$ ，而 $e^{z^{2}}$ 在 z 平面解析

$$
\mathrm{e} ^ {z ^ {2}} = \sum_ {n = 0} ^ {\infty} \frac {z ^ {2 n}}{n !}, (| z | <   + \infty)
$$

逐项积分,得

$$
\int_ {0} ^ {z} \mathrm{e} ^ {z ^ {2}} \mathrm{d} z = \sum_ {n = 0} ^ {\infty} \int_ {0} ^ {z} \frac {z ^ {2 n}}{n !} \mathrm{d} z = \sum_ {n = 0} ^ {\infty} \frac {z ^ {2 n + 1}}{n ! (2 n + 1)} \quad (| z | <   + \infty)
$$

## 第4章 解析函数的幂级数表示法

(3) 因为 $\frac{\sin z}{z} = \frac{1}{z} \sum_{n=0}^{\infty} (-1)^n \cdot \frac{z^{2n+1}}{(2n+1)!} = \sum_{n=0}^{\infty} (-1)^n \cdot \frac{z^{2n}}{(2n+1)!}$ 由于 $\lim_{z \to 0} \frac{\sin z}{z} = 1$ , 则 $z = 0$ 为可去奇点, 可补充定义被积函数 $f(0) = 1$ , 于是上式收敛范围为 $|z| < +\infty$ , 合于逐项积分条件. 所以 $\int_{0}^{z} \frac{\sin z}{z} dz = \int_{0}^{z} \sum_{n=0}^{\infty} (-1)^n \frac{z^{2n}}{(2n+1)!} dz$ $= \sum_{n=0}^{\infty} (-1)^n \int_{0}^{z} \frac{z^{2n}}{(2n+1)!} dz$ $= \sum_{n=0}^{\infty} (-1)^n \cdot \frac{z^{2n+1}}{(2n+1)(2n+1)!} (|z| < +\infty)$ .

(4) $\sin^2 z = \frac{1 - \cos 2z}{2} = \frac{1}{2} - \frac{1}{2} \sum_{n=0}^{\infty} (-1)^n \cdot \frac{(2z)^{2n}}{(2n)!}$ $= \frac{1}{2} \sum_{n=1}^{\infty} (-1)^{n-1} \cdot \frac{(2z)^{2n}}{(2n)!} (|z| < +\infty)$ .

(5) $\frac{1}{(1-z)^2} = \left(\frac{1}{1-z}\right)' = \left(\sum_{n=0}^{\infty} z^n\right)' = \sum_{n=1}^{\infty} n z^{n-1} (|z| < 1)$ .

6. 写出 $\mathrm{e}^{z}\ln(1+z)$ 的幂级数展式至含 $z^{5}$ 项为止，其中 $\ln(1+z)\bigg|_{z=0}=0$ .
解：由题设条件可知 $\ln(1+z)$ 是主值支.
又由 $\ln(1+z)=z-\frac{z^{2}}{2}+\frac{z^{3}}{3}+\cdots+(-1)^{n-1}\frac{z^{n}}{n}+\cdots$ （ $|z|<1$ ）
与 $e^{z}=1+z+\frac{z^{2}}{2!}+\cdots+\frac{z^{n}}{n!}+\cdots$ （ $|z|<+\infty$ ）
则在它们的公共收敛域 $|z|<1$ 内作柯西乘积，得 $\mathrm{e}^{z}\ln(1+z)=z+\frac{z^{2}}{2}+\frac{z^{3}}{3}+\frac{3z^{5}}{40}+\cdots$ （ $|z|<1$ ）.

7. 将下列函数按 z-1 的幂展开，并指明其收敛范围：
(1) $\sin z;$ (2) $\frac{z-1}{z+1};$ (3) $\frac{z}{z^{2}-2z+5};$ (4) $\sqrt[3]{z}\left(\sqrt[3]{1}=\frac{-1+\sqrt{3}i}{2}\right).$ 

解:(1) $\sin z=\sin(1+z-1)=\cos 1\sin(z-1)+\sin 1\cos(z-1)$ ，而 $\sin(z-1)$ ， $\cos(z-1)$ 可利用公式写出z-1的展示.
(2) $\frac{z-1}{z+1}=\frac{z-1}{z-1+2}=\frac{z-1}{2}\cdot\frac{1}{1+\frac{z-1}{2}}$ 再利用公式 $\frac{1}{1+z}=\sum_{n=0}^{\infty}(-1)^{n}z^{n},(|z|<1)$ (3) $\frac{z}{z^{2}-2z+5}=\frac{z-1+1}{(z-1)^{2}+4}=\frac{1}{4}[(z-1)+1]\frac{1}{1+\left(\frac{z-1}{2}\right)^{2}}$ ，再利用公式

## 第4章 解析函数的幂级数表示法

$\frac{1}{1 + z^2} = \sum_{n=0}^{\infty} (-1)^n z^{2n}$ （|z| < 1）这里 |z - 1| < 2.

(4) 由于 $\sqrt[3]{z}$ 的支点为 $0$ 和 $\infty$ , 沿负实轴 $(- \infty, 0)$ 割开 $z$ 平面, 则指定分支就在 $|z - 1| < 1$ 内单值解析, $\sqrt{z} = \sqrt[3]{1} \cdot [1 + (z - 1)]^{\frac{1}{3}}$ , 再利用二项式展式.

8. 指出下列函数在零点 z = 0 的阶.

(1) $z^{2}(e^{z^{2}}-1);$ (2) $6\sin z^{3}+z^{3}(z^{6}-6).$ 

解:(1) $z^{2}(e^{z^{2}}-1)=z^{2}\left(\sum_{n=0}^{\infty}\frac{(z^{2})^{n}}{n!}-1\right)=z^{2}\sum_{n=1}^{\infty}\frac{z^{2n}}{n!}=z^{4}\cdot\sum_{n=1}^{\infty}\frac{z^{2}(n-1)}{n!}$ 

故 z=0 为 4 级零点.

$$
\begin{array}{r l} 6 \sin z ^ {3} + z ^ {3} (z ^ {6} - 6) & = 6 \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \cdot \frac {z ^ {2 n + 1}}{(2 n + 1) ^ {n}} + z ^ {3} (z ^ {6} - 6) \\ & = 6 z ^ {1 5} \left(\frac {1}{5 !} - \frac {z ^ {6}}{7 !} + \frac {z ^ {1 2}}{9 !} + \dots\right) \end{array}
$$

故 z = 0 为 15 级零点.

9. 设 $z_{0}$ 是函数 $f(z)$ 的 $m$ 阶零点, 又是 $g(z)$ 的 $n$ 阶零点, 试问下列函数在 $z_{0}$ 处具有何种性质?

(1) $f(z) + g(z)$ ; (2) $f(z) \cdot g(z)$ ; (3) $\frac{f(z)}{g(z)}$ .

证明:(1) 因为 $z_{0}$ 为 $f(z)$ 的 m 阶零点

$$
f (z) = a _ {m} \left(z - z _ {0}\right) ^ {m} + a _ {m + 1} \left(z - z _ {0}\right) ^ {m + 1} + \dots ,
$$

其中 $a_{m} \neq 0$ .

又 $z_0$ 为 $g(z)$ 的 $n$ 阶零点，

$$
g (z) = b _ {n} \left(z - z _ {0}\right) ^ {n} + b _ {n + 1} \left(z - z _ {0}\right) ^ {n + 1} + \dots ,
$$

其中 $b_{n} \neq 0$ .

如果 $m > n$ ，则

$$
f (z) + g (z) = \left(z - z _ {0}\right) ^ {n} \left[ b _ {n} + b _ {n + 1} \left(z - z _ {0}\right) + \dots + \left(b _ {m} + a _ {m}\right) \left(z - z _ {0}\right) ^ {m - n} + \dots \right]
$$

$z_{0}$ 为 $f(z)+g(z)$ 的 n 阶零点.

如果 n > m，同理可得 $z_{0}$ 为 $f(z) + g(z)$ 的 m 阶零点.

如果 $m = n$ ，当 $a_{m} + b_{m}\neq 0$ 时， $z_0$ 为 $f(z) + g(z)$ 的 $m$ 阶零点；当 $a_{m} + b_{m} = 0$ 时，零点 $z_0$ 的阶数大于 $n$ 

(2) $f(z) \cdot g(z) = a_{m}b_{n}(z - z_{0})^{m + n} + (a_{m + 1}b_{n} + a_{m}b_{n + 1})(z - z_{0})^{m + n + 1} + \dots$ 

故 $z_0$ 为 $f(z) \cdot g(z)$ 的 $m + n$ 阶零点

(3) $\frac{g(z)}{f(z)} = (z - z_0)^{n - m}\frac{b_n + b_{n + 1}(z - z_0) + \cdots}{a_m + a_{m + 1}(z - z_0) + \cdots}$ 

由此可见，

如果 $m < n$ ，则 $z_0$ 为 $g(z) / f(z)$ 的 $n - m$ 阶零点；

如果 $m > n$ ，则 $z_0$ 为 $g(z) / f(z)$ 的 $m - n$ 阶零点；

如果 $m = n$ ，则 $z_0$ 为 $g(z) / f(z)$ 的可去奇点.

10. 设 $z_0$ 为解析函数 $f(z)$ 的至少 $n$ 阶零点, 又为解析函数 $\varphi(z)$ 的 $n$ 阶零点,

## 第4章 解析函数的幂级数表示法

则(试证)

$$
\lim _ {z \rightarrow z _ {0}} \frac {f (z)}{\varphi (z)} = \frac {f ^ {(n)} \left(z _ {0}\right)}{\varphi^ {(n)} \left(z _ {0}\right)} (\varphi^ {(n)} \left(z _ {0}\right) \neq 0).
$$

注:由解析函数的无穷可微性,本题就构成一般形式的洛必达法则.
证明:利用定理 4.17, 因 $z_{0}$ 为解析函数 $f(z)$ 的至少 n 级零点, 则有 $f(z)=(z-z_{0})^{m}g(z)\quad(m\geqslant n)$ ，其中 $g(z_{0})=\frac{f^{(m)}(z_{0})}{m!}\neq0.$ 同理 $\varphi(z)=(z-z_{0})^{n}\varphi(z)$ ，其中 $\varphi(z_{0})=\frac{\varphi^{(n)}(z_{0})}{n!}\neq0$ 则本题得证.

11. 在原点解析, 而在 $z = \frac{1}{n} (n = 1,2,\dots)$ 处取下列各组值的函数是否存在: (1) $0,1,0,1,0,1,\dots$ ; (2) $0, \frac{1}{2}, 0, \frac{1}{4}, 0, \frac{1}{6}, \dots$ ; (3) $\frac{1}{2}, \frac{1}{2}, \frac{1}{4}, \frac{1}{4}, \frac{1}{6}, \frac{1}{6}, \dots$ ; (4) $\frac{1}{2}, \frac{2}{3}, \frac{3}{4}, \frac{4}{5}, \frac{5}{6}, \dots$ .

解:(1) 不存在.事实上,若存在函数 $f(z)$ 在 z=0 解析且满足 $f\left(\frac{1}{2k-1}\right)=0(k=1,2,\cdots)$ , 因零点列 $\left\{\frac{1}{2k-1}\right\}$ 以 z=0 为极限点, 故由唯一性定理知, 在 z=0 的邻域内 $f(z)\equiv0$ , 这与题设 $f\left(\frac{1}{2k}\right)=1\neq0$ 矛盾.

(2) 不存在. 事实上, 若存在函数 $f(z)$ 在 $z = 0$ 解析且满足 $f\left(\frac{1}{2k - 1}\right) = 0 (k = 1,2,\dots)$ , 因零点列 $\left\{\frac{1}{2k - 1}\right\}$ 以 $z = 0$ 为极限点, 故由唯一性定理知, 在 $z = 0$ 的邻域内 $f(z) \equiv 0$ , 这与题设 $f\left(\frac{1}{2k}\right) = \frac{1}{2k} \neq 0$ 矛盾.

(3) 不存在. 事实上, 若存在函数 $f(z)$ 在点 $z = 0$ 解析且满足 $f\left(\frac{1}{2k}\right) = \frac{1}{2k} (k = 1,2,\dots)$ 由于点列 $\left\{\frac{1}{2k}\right\}$ 以 $z = 0$ 为极限点, 故由唯一性定理知, 在 $z = 0$ 的邻域内 $f(z) \equiv z$ , 这与题设 $f\left(\frac{1}{2k - 1}\right) = \frac{1}{2k}$ 矛盾.

(4) 由于函数的值点列为 $\frac{n}{n + 1} = \frac{1}{1 + \frac{1}{n}} (n = 1,2,\dots)$ . 故可作函数 $f(z) = \frac{1}{1 + z}$ , 它在原点 $z = 0$ 解析, 在 $z = \frac{1}{n}$ 取值 $f\left(\frac{1}{n}\right) = \frac{1}{1 + \frac{1}{n}} = \frac{n}{n + 1} (n = 1,2,\dots)$ , 故所求符合题设条件要求, 即 $f(z) = \frac{1}{1 + z}$ .

12. 设(1) $f(z)$ 在区域 $D$ 内解析；

(2) 在某一点 $z_0 \in D$ 有

## 第4章 解析函数的幂级数表示法

$$
f ^ {(n)} \left(z _ {0}\right) = 0, n = 1, 2, \dots
$$

试证 $f(z)$ 在 D 内必为常数.

证明: 因为 $f(z)$ 在点 $z_{0}$ 解析, 由泰勒定理

$$
f (z) = \sum_ {n = 0} ^ {\infty} \frac {f ^ {n} \left(z _ {0}\right)}{n !} \left(z - z _ {0}\right) ^ {n} \quad (z \in K: | z - z _ {0} | <   R, K \subset D).
$$

再由题设 $f^{(n)}(z_{0})=0,n=1,2,\cdots$ 

则 $f(z) = f(z_0),(z\in K\subset D)$ 

由唯一性定理得 $f(z) \equiv f(z_{0}), (z \in D).$ 

13.（最小模原理）若区域 $D$ 内不恒为常数的解析函数 $f(z)$ ，在 $D$ 内的点 $z_0$ 有 $f(z_0) \neq 0$ ，则 $|f(z_0)|$ 不可能是 $|f(z)|$ 在 $D$ 内的最小值，试证之。

提示: 反证法, 应用最大模原理.

注：最小模原理的推论：

设(1) 函数 $f(z)$ 在有界区域 D 内解析, 在有界闭域 $\bar{D} = D + \partial D$ 上连续;

(2) $f(z) \neq 0 (z \in D);$ 

(3) 存在 m > 0，使 $\left|f(z)\right| \geqslant m (z \in \overline{D})$ ,

则除 $f(z)$ 为常数外， $|f(z)| > m(z \in D)$ .

证明:(反证法) 假设 $\left|f(z_{0})\right|$ 是 $\left|f(z)\right|$ 在 D 内的最小值, 因 $f(z_{0})\neq0$ , 则 $\frac{1}{\left|f(z_{0})\right|}$ 是 $\frac{1}{\left|f(z)\right|}$ 在 D 内的最大值, $f(z)$ 为解析函数, 由最大模原理, $\frac{1}{f(z)}$ 在 D 内恒为常数, 与题设矛盾, 故 $\left|f(z_{0})\right|$ 不可能是 $\left|f(z)\right|$ 在 D 内的最小值.

14. 设 $D$ 是周线 $C$ 的内部, 函数 $f(z)$ 在区域 $D$ 内解析, 在闭域 $\overline{D} = D + C$ 上连续, 其模 $|f(z)|$ 在 $C$ 上为常数. 试证: 若 $f(z)$ 不恒等于一个常数, 则 $f(z)$ 在 $D$ 内至少有一个零点.

证明:(反证法)设 $f(z)$ 在 D 内处处不为零, 则由最小, 最大模原理, 在 D 内

$f(z)$ | 即不能达到最小值,也不能达到最大值.

而题设 $|f(z)|$ 在闭域 $\overline{D}$ 上连续，故 $|f(z)|$ 在 $\overline{D}$ 上有最大值 $M$ 和最小值 $m$ ，而由上所述，这些都只能在边界 $C$ 上达到，但题设 $|f(z)|$ 在 $C$ 上为常数.故

$$
M = | f (z) | = m \quad (z \in C).\tag{1}
$$

再由最大,最小模原理, $M<|f(z)|<M=m(z\in D)$ 即

$$
\mid f (z) \mid = m \quad (z \in D)\tag{2}
$$

由(1)、(2)， $|f(z)|$ 在 $\overline{D}$ 上恒为常数 m，由第二章习题(一)6(3)知， $f(z)$ 在 D 内必为常数，矛盾.

## (二)

1. 设级数 $\sum_{n=1}^{\infty} f_n(z)$ 在点集 $E$ 上一致收敛于 $f(z)$ ，且在 $E$ 上 $|g(z)| < M(M <$ 

## 第4章 解析函数的幂级数表示法

$+\infty)$ ，则级数

$$
\sum_ {n = 1} ^ {\infty} g (z) f _ {n} (z)
$$

在 E 上一致收敛于 $g(z) \cdot f(z)$ . 试证之.

证明:由于级数 $\sum_{n=1}^{\infty}f_{n}(z)$ 收敛于 $f(z)$ ，故 $\forall\varepsilon>0,\exists N=N(\varepsilon)$ ，当 n>N 及一切 $z\in E$ ，有 $\left|s_{n}(z)-f(z)\right|<\frac{\varepsilon}{M}$ 。题设 $\left|g(z)\right|<M,(M<+\infty)$ 推得 $\left|s_{n}(z)g(z)-f(z)g(z)\right|<\varepsilon$ ，故得证。

2. 试证: 在单位圆 $\left| z \right| < 1$ 内, 级数

$$
z + (z ^ {2} - z) + \dots + (z ^ {n} - z ^ {n - 1}) + \dots
$$

收敛于函数 $f(z) \equiv 0$ ，但它并非一致收敛的。

证明：该级数的部分和 $s_{n}(z)=z+(z^{2}-z)+\cdots+(z^{n}-z^{n-1})=z^{n}$ 

显然，对任何 $z(|z| < 1)$ ，有 $\lim_{n \to \infty} s_n(z) = 0$ ，用 $\varepsilon - N$ 的语言来叙述就是：对任何固定的 $z$ 及任意 $\varepsilon > 0$ ，存在正整数 $N$ ，当 $n > N$ 时，有

$$
\mid s _ {n} (z) - f (z) \mid = \mid z \mid^ {n} <   \varepsilon .
$$

另一方面，对于任何固定的 $n$ ，取 $z = \frac{1}{\sqrt[n]{2}} < 1$ ，有 $|z|^n = \frac{1}{2}$ ，因而 $|z|^n$ 不可能任意小，这就证得级数在圆 $|z| < 1$ 内非一致收敛.

3. 试证

(1) 如果 $\sum_{n=1}^{\infty} v_{n} = \delta$ 绝对收敛, 则

$$
| \delta | \leqslant | v _ {1} | + | v _ {2} | + \dots + | v _ {n} | + \dots .
$$

(2) 对任一复数 z

$$
\mid \mathrm{e} ^ {z} - 1 \mid \leqslant \mathrm{e} ^ {| z |} - 1 \leqslant \mid z \mid \mathrm{e} ^ {| z |}.
$$

(3) 当 $0 < |z| < 1$ 时

$$
\frac {1}{4} | z | <   \left| e ^ {z} - 1 \right| <   \frac {7}{4} | z |.
$$

证明：(1) $|\sigma_n| = |v_1 + v_2 + \dots + v_n| \leqslant |v_1| + \dots + |v_n|$ ，两边取极限

$$
| \delta | = \lim _ {n \rightarrow \infty} | \sigma_ {n} | \leqslant | v _ {1} | + | v _ {2} | + \dots + | v _ {n} | + \dots .
$$

(2) 

$$
\begin{array}{r l} \left| e ^ {z} - 1 \right| & = \left| z + \frac {z ^ {2}}{2 !} + \dots + \frac {z ^ {n}}{n !} + \dots \right| \\ & \leqslant | z | + \frac {| z | ^ {2}}{2 !} + \dots + \frac {| z | ^ {n}}{n !} + \dots \\ & = e ^ {| z |} - 1. \end{array}
$$

$$
\begin{array}{r l} \mathrm{e} ^ {| z |} - 1 & = | z | + \frac {| z | ^ {2}}{2 !} + \dots + \frac {| z | ^ {n}}{n !} + \dots \\ & = | z | \left(1 + \frac {| z |}{2 !} + \dots + \frac {| z | ^ {n - 1}}{n !} + \dots\right) \end{array}
$$

$$
\begin{array}{l} \leqslant | z | (1 + | z | + \dots + \frac {| z | ^ {n}}{n !} + \dots) \\ = | z | e ^ {| z |}, \end{array}
$$

因为 $\mathrm{e}^z = \sum_{n=0}^{\infty} \frac{z^n}{n!}, (|z| < \infty)$ , 所以

$$
\mid \mathrm{e} ^ {z} - 1 \mid = \left| \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !} - 1 \right| = \left| \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n !} \right| \leqslant \sum_ {n = 1} ^ {\infty} \frac {| z | ^ {n}}{n !} = \mathrm{e} ^ {| z |} - 1.
$$

又因为

$$
\begin{array}{r l} \mathrm{e} ^ {| z |} - 1 & = | z | + \frac {1}{2 !} | z | ^ {2} + \dots + \frac {1}{n !} | z | ^ {n} + \dots \\ & = | z | \left(1 + \frac {1}{2 !} | z | + \dots + \frac {1}{n !} | z | ^ {n - 1} + \dots\right) \\ & \leqslant | z | \left(1 + | z | + \frac {1}{2 !} | z | ^ {2} + \dots\right) = | z | \mathrm{e} ^ {| z |} \end{array}
$$

所以 $|\mathrm{e}^z - 1| \leqslant \mathrm{e}^{|z|} - 1 \leqslant |z| \mathrm{e}^{|z|}$ .

$$
\begin{array}{r l} & \text {(3)} | e ^ {z} - 1 | = \left| z + \frac {z ^ {2}}{2 !} + \dots + \frac {z ^ {n}}{n !} + \dots \right| \\ & = | z | \left| 1 + \frac {z}{2 !} + \dots + \frac {z ^ {n - 1}}{n !} + \dots \right| \\ & > | z | \left[ 1 - \left(\frac {1}{2 !} + \dots + \frac {1}{n !} + \dots\right) \right] \\ & = | z | \left\{1 - \left[ \frac {1}{2} + \frac {1}{2} \left(\frac {1}{3} + \frac {1}{3 \cdot 4} + \dots\right) \right] \right\} \\ & > | z | \left\{1 - \left[ \frac {1}{2} + \frac {1}{2} \left(\frac {1}{3} + \frac {1}{3 ^ {2}} + \dots + \frac {1}{3 ^ {n}} + \dots\right) \right] \right\} \\ & = | z | \left\{1 - \left[ \frac {1}{2} + \frac {1}{2} \cdot \frac {1}{3} \cdot \frac {3}{2} \right] \right\} = \frac {1}{4} | z |. \end{array}
$$

另一边

$$
\begin{array}{l} \mid e ^ {z} - 1 \mid \stackrel {(1)} {\leqslant} \mid z \mid \left(1 + \frac {\mid z \mid}{2 !} + \dots + \frac {\mid z \mid^ {n - 1}}{n !} + \dots\right) \\ <   ^ {(0 <   | z | <   1)} \mid z \mid \left(1 + \frac {1}{2 !} + \dots + \frac {1}{n !} + \dots\right) \\ \leqslant \mid z \mid \left\{1 + \frac {1}{2} + \frac {1}{2} \left[ \frac {1}{3} + \frac {1}{4 \cdot 3} + \dots + \frac {1}{n (n - 1) \cdots 4 \cdot 3} + \dots \right] \right\} \\ = \mid z \mid \left\{1 + \frac {1}{2} + \frac {1}{2} \left[ \frac {1}{3} + \frac {1}{3 ^ {2}} + \dots + \frac {1}{3 ^ {n}} + \dots \right] \right\} \\ = \mid z \mid \left(1 + \frac {1}{2} + \frac {1}{2} \cdot \frac {1}{3} \cdot \frac {1}{1 - \frac {1}{3}}\right) \\ = \frac {7}{4} \mid z \mid . \end{array}
$$

4. 设 $f(z) = \sum_{n=0}^{\infty} a_n z^n (a_0 \neq 0)$ 的收敛半径 $R > 0$ ，且

## 第4章 解析函数的幂级数表示法

$$
M = \max _ {| z | \leqslant \rho} | f (z) | \quad (\rho <   R).
$$

试证:在圆

$$
| z | <   \frac {| a _ {0} |}{| a _ {0} | + M} \rho
$$

内 $f(z)$ 无零点.

提示:由柯西不等式 $\left|a_{n}\right|\leqslant\frac{M}{\rho^{n}}$ ，在圆 $\left|z\right|<\rho$ 内可证 $\left|f(z)-a_{0}\right|\leqslant M\frac{\left|z\right|}{\rho-\left|z\right|}$ ，从而在题设圆内可证 $\left|f(z)\right|>0$ 。

证明:由柯西不等式 $\left|a_{n}\right|\leqslant\frac{M}{\rho^{n}}(n=0,1,2,\cdots)$ ，于是不难推知当 $\left|z\right|<\rho$ 时

$$
\begin{array}{r l} | f (z) - a _ {0} | & \leqslant | a _ {1} | | z | + | a _ {2} | | z | ^ {2} + \dots + | a _ {n} | | z | ^ {n} + \dots \\ & \leqslant M \left(\frac {| z |}{\rho} + \frac {| z | ^ {2}}{\rho^ {2}} + \dots + \frac {| z | ^ {n}}{\rho^ {n}} + \dots\right) \\ & = M \frac {| z |}{\rho - | z |} \end{array}
$$

因此，在圆 $|z| < \frac{|a_0|}{|a_0| + M}\rho (< \rho)$ 内，就有

$$
\mid f (z) - a _ {0} \mid <   M \frac {\frac {\mid a _ {0} \mid}{\mid a _ {0} \mid + M} ^ {\rho}}{\rho - \frac {\mid a _ {0} \mid}{\mid a _ {0} \mid + M} ^ {\rho}} = \mid a _ {0} \mid ,
$$

再由 $|a_0| - |f(z)| \leqslant |f(z) - a_0|$ （三角不等式），即知

$$
\mid a _ {0} \mid - \mid f (z) \mid <   \mid a _ {0} \mid \Rightarrow \mid f (z) \mid > 0
$$

这就证明了在圆 $|z| < \frac{|a_0|}{|a_0| + M}\rho$ 内 $f(z)$ 无零点.

5. 设在 $|z| < R$ 内解析的函数 $f(z)$ 有泰勒展式

$$
f (z) = a _ {0} + a _ {1} z + a _ {2} z ^ {2} + \dots + a _ {n} z ^ {n} + \dots ,
$$

试证: 当 $0 \leqslant r < R$ 时

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) | ^ {2} d \theta = \sum_ {n = 0} ^ {\infty} | a _ {n} | ^ {2} r ^ {2 n}.
$$

提示： $|f(z)|^{2}=f(z)\cdot\overline{f(z)}$ 

证明:首先,在圆 $\left|z\right|<R$ 内作同心圆周 $C:z=re^{i\theta},0\leqslant\theta\leqslant2\pi,0<r<R.$ 

对任意的非负整数 m 与 n，当 $|z|=r<R$ 时，

$$
\frac {1}{2 \pi} \int_ {0} ^ {2 \pi} z ^ {n} \overline {{z ^ {m}}} \mathrm{d} \theta = \frac {r ^ {n + m}}{2 \pi} \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\mathrm{i} (n - m) \theta} \mathrm{d} \theta = \left\{ \begin{array}{l l} 0, m \neq n; \\ r ^ {2 n}, m = n. \end{array} \right.
$$

因为 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在 $C: |z| = r < R$ 上是绝对且一致收敛的，所以可以调换项的次序，也能逐项积分。于是，

$$
\begin{array}{r l} \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} | f (r e ^ {i \theta}) | ^ {2} d \theta & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n} \cdot \sum_ {m = 0} ^ {\infty} \overline {{a _ {m}}} \overline {{z ^ {m}}} d \theta \\ & = \frac {1}{2 \pi} \sum_ {m, n = 0} ^ {\infty} a _ {n} \overline {{a _ {m}}} \int_ {0} ^ {2 \pi} z ^ {n} \overline {{z ^ {m}}} d \theta = \sum_ {n = 0} ^ {\infty} | a _ {n} | ^ {2} r ^ {2 n} \end{array}
$$

而当 $r = 0$ 时， $|f(0)|^2 = |a_0|^2$ 显然成立.

6. 设 $f(z)$ 是一个整函数, 且假定存在着一个非负整数 $n$ , 以及两个正数 $R$ 与 $M$ , 使当 $|z| \geqslant R$ 时, $|f(z)| \leqslant M |z|^n$ .

提示:估计 $f(z)$ 积分形式的泰勒系数.

注：当 $n = 0$ 时，这就是通常的刘维尔定理，故本题是刘维尔定理的推广.

证明：I. n > 0 时， $f(z)$ 为一个整函数，故可设 $f(z) = a_{0} + a_{1}z + a_{2}z^{2} + \cdots + z_{k}z^{k} + \cdots (|z| < +\infty)$ . 由题设，任取 $R_{1} \geqslant R$ ，作圆周 $C_{R_{1}} : |z| = R_{1}$ ，于是

$$
\mid a _ {k} \mid = \left| \frac {1}{2 \pi c} \int_ {C _ {R _ {1}}} \frac {f (\zeta)}{\zeta^ {k + 1}} d \zeta \right| \leqslant M R _ {1} ^ {n - k}
$$

当 k > n 时，令 $R_{1} \rightarrow +\infty$ ，就有 $a_{k} = 0 (k = n + 1, n + 2, \cdots)$ .

Ⅱ. $n = 0$ 时，由题意知当 $|z| \leqslant R$ 时， $f(z)$ 在其上连续，必有 $|f(z)| \leqslant M$ ，从而在 $C$ 上 $|f(z)| \leqslant \max \{M_1, M\}$ ，由 Liouville 定理知 $f(z)$ 为常数。

综上所述， $f(z)$ 是一个至多 n 次的多项式或一常数.

7. 设(1) $f(z)$ 在邻域 $K: |z - z_0| < R$ 内解析, $z_0$ 是 $f(z)$ 的 $m$ 阶零点;

(2) $z_{1} \neq z_{0}, z_{1} \in K.$ 

问函数

$$
F (z) = \int_ {z _ {0}} ^ {z} f (\zeta) \mathrm{d} \zeta \quad (z \in K)
$$

及函数

$$
\varphi (z) = \int_ {z _ {1}} ^ {z} f (\zeta) \mathrm{d} \zeta \quad (z \in K)
$$

在点 $z_0$ 的性质如何？（这里积分路径都假定在 $K$ 内.）

证明:(1) 设 $z_{0}$ 是 $f(z)$ 的 m 阶零点, 于是在 $z_{0}$ 的某邻域 K 内

$$
f (z) = c _ {m} \left(z - z _ {0}\right) ^ {m} + c _ {m + 1} \left(z - z _ {0}\right) ^ {m + 1} + \dots \quad \left(c _ {m} \neq 0\right)
$$

取 $\delta^{\prime}(0 < \delta^{\prime} < \delta)$ ，于是在区域 $N^{\prime}(z_{0},\delta^{\prime})$ 内

$$
f (z) = c _ {m} \left(z - z _ {0}\right) ^ {m} + c _ {m + 1} \left(z - z _ {0}\right) ^ {m + 1} + \dots
$$

一致收敛，逐项积分可得

$$
\begin{array}{r l} \int_ {z _ {0}} ^ {z} f (\zeta) \mathrm{d} \zeta & = \int_ {z _ {0}} ^ {z} \left[ c _ {m} (\zeta - z _ {0}) ^ {m} + c _ {m + 1} (\zeta - z _ {0}) ^ {m + 1} + \dots \right] \mathrm{d} \zeta \\ & = \int_ {z _ {0}} ^ {z} c _ {m} (\zeta - z _ {0}) ^ {m} \mathrm{d} \zeta + \int_ {z _ {0}} ^ {z} c _ {m + 1} (\zeta - z _ {0}) ^ {m + 1} \mathrm{d} \zeta + \dots \\ & = \frac {c _ {m}}{m + 1} (z - z _ {0}) ^ {m + 1} + \dots + \frac {c _ {m + 1}}{m + 2} (z - z _ {0}) ^ {m + 2} + \dots \end{array}
$$

令 $F(z) = \frac{c_m}{m + 1} (z - z_0)^{m + 1} + \frac{c_{m + 1}}{m + 2} (z - z_0)^{m + 2} + \dots$ 

故 $z_0$ 是 $F(z)$ 的 $m + 1$ 阶零点.

(2) 设 $\varphi(z) = \int_{z_1}^{z} f(\zeta) \mathrm{d}\zeta$ ，作函数 $F(z) = \varphi(z) - \int_{z_1}^{z_0} f(\zeta) \mathrm{d}\zeta,$ 

则 $F(z) = \int_{z_1}^{z}f(\zeta)\mathrm{d}\zeta -\int_{z_1}^{z_0}f(\zeta)\mathrm{d}\zeta = \int_{z_0}^{z}f(\zeta)\mathrm{d}\zeta$ 

由(1)知 $z_{0}$ 为 $F(z)$ 的 $m+1$ 阶零点，故

$\varphi(z)-\int_{z_{1}}^{z_{0}}f(\zeta)\mathrm{d}\zeta$ 以 $z_{0}$ 为 $m+1$ 阶零点.

## 第4章 解析函数的幂级数表示法

即在 $z_0$ 处， $\varphi (z)$ 取值 $\int_{z_1}^{z_0}f(\zeta)\mathrm{d}\zeta m + 1$ 次.

8. 设(1) 区域 D 含有实轴的一段 L;

(2) 函数 $u(x,y)+\mathrm{i}v(x,y)$ 及

$$
u (z, 0) + \mathrm{i} v (z, 0) \quad (z = x + \mathrm{i} y)
$$

都在区域 $D$ 内解析, 则(试证)在 $D$ 内

$$
u (x, y) + \mathrm{i} v (x, y) \equiv u (z, 0) + \mathrm{i} v (z, 0).
$$

注:应用此题,可将一些符合条件的解析函数

$$
u (x, y) + \mathrm{i} v (x, y)
$$

(见第二、三章内的一些例题和习题),化成 z 的一元函数

$$
u (z, 0) + \mathrm{i} v (z, 0)
$$

(即令 y = 0, x = z). 读者不妨自己去验证一下.

$$
f _ {1} (z) = u (x, y) + \mathrm{i} v (x, y)
$$

$$
f _ {2} (z) = u (x, 0) + \mathrm{i} v (x, 0)
$$

$$
f (z) = f _ {1} (z)
$$

$$
\subset G, f _ {1} (z), f _ {2} (z)
$$

$$
f _ {1} (z) = f _ {2} (z)
$$

9. 设(1) 函数 $f(z)$ 在区域 D 内解析, $f(z) \neq$ 常数;

(2) $C$ 为 $D$ 内任一条周线, 只要 $\overline{I(C)}$ 全含于 $D$ ;

(3) A 为任一复数.

试证: $f(z)=A$ 在C的内部 $I(C)$ 只有有限个根.

证明:(反证法)设存在这样的周线 $C,\overline{I(C)}\subset D$ ,且有一复数A,使得 $f(z)=A$ ,在C内部 $I(C)$ 有无穷多个根,即 $f(z)-A=0$ 在C内部 $I(C)$ 有无穷多个零点,必存在零点列 $\{z_{n}\}\rightarrow z_{0}\in D$ ,从而由唯一性定理, $f(z)\equiv A(z\in D)$ 这与题论 $f(z)\not\equiv$ 常数矛盾.
(一般证法) 考虑函数 $g(z)=f(z)-A$ , 显然 $g(z)\neq$ 常数, 根据唯一性定理, $g(z)$ 在 D 内任何闭曲线 C 内部至多只有有限个零点, 即 $f(z)$ 在 C 内部 I(C) 上至多只有有限个点上取值为 A.

10. 问 $|\mathrm{e}^z|$ 在闭圆 $|z - z_0| \leqslant 1$ 上的何处达到最大?并求出最大值.

证明:由最大模原理,对于整函数 $e^{z}$ 来说,只有在边界 $\left| z - z_{0} \right| = 1$ 上的点 z = 1 + $z_{0}$ 上 $e^{z}$ ,故取到最大模 $\mathrm{e}^{\mathrm{Re}(z_{0}) + 1}$ .

11. 设函数 $f(z)$ 在 $|z| < R$ 内解析, 令

$$
M (r) = \max _ {| z | = r} | f (z) | \quad (0 \leqslant r <   R).
$$

试证: $M(r)$ 在区间 $[0,R)$ 上是一个上升函数,且若存在 $r_{1}$ 及 $r_{2}(0\leqslant r_{1},r_{2}<R)$ ,使得 $M(r_{1})=M(r_{2})$ ,则 $f(z)\equiv$ 常数.

证明:由最大模原理 $M(r)=\max_{|z|<r}|f(z)|$ ，显然 $M(r)$ 是单调上升函数，若存在 $r_{1}<r_{2}$ ，使 $M(r_{1})=M(r_{2})$ ，即在 $|z|<r_{2}$ 内存在点 $z_{1}=r_{1}e^{i\theta}$ 使 $|f(z_{1})|=M(r_{2})$ ，即在内点处达到最大模，由最大模原理知 $f(z)\equiv$ 常数.

# 同步自测题及参考答案

## 同步自测题

1. 讨论下列级数的敛散性：
(1) $\sum_{n=1}^{\infty}\frac{\cos in}{2^{n}}$ (2) $\sum_{n=1}^{\infty}\left(\frac{a}{n}-\frac{b}{n+1}\right)$ 

2. 证明: 级数 $\sum_{n=1}^{\infty}(-1)^{n-1}\frac{1}{c+n-1}$ 收敛, 但不绝对收敛.

3. 求下列幂级数的收敛半径：

(1) $\sum_{n=1}^{\infty} \frac{z^n}{n^p}$ ( $p$ 为正整数); (2) $\sum_{i=1}^{\infty} \mathrm{e}^{\mathrm{i}\frac{\pi}{n}} z^n$ .

4. 将函数 $f(z)=\frac{1}{(z-a)(z-b)}$ 在 z=0 的邻域内展成级数. (其中 $0<|a|<|b|$ )

5. 函数 $\sin\frac{1}{1-z}$ 有无穷多个零点, $z_{n}=1-\frac{1}{n\pi}, n=1,2,\cdots$ , 但 $\sin\frac{1}{1-z}$ 并不是常数, 这与唯一性定理是否矛盾?

6. 为什么在区域 $|z| < R$ 内解析且在区间 $(-R, R)$ 取实数值的函数 $f(z)$ 展开成 $z$ 的幂级数时，展开的系数都是实数？

## 参考答案

1. 解: (1) 令 $z_{n} = \frac{\cos in}{2^{n}} = \frac{1}{2^{n}} \cdot \frac{e^{n} + e^{-n}}{2} = \frac{e^{n} + e^{-n}}{2^{n+1}}$ $= \frac{1}{2} \left( \frac{e}{2} \right)^{n} + \frac{1}{2} \left( \frac{1}{2e} \right)^{n},$ 

因为 $\sum_{n=1}^{\infty} \frac{1}{2} \left( \frac{\mathrm{e}}{2} \right)^n$ 发散, $\sum_{n=1}^{\infty} \frac{1}{2} \left( \frac{1}{2\mathrm{e}} \right)^n$ 收敛, 则原级数发散.

$$
c _ {n} = \frac {a}{n} - \frac {b}{n + 1} = \left(\frac {a}{n} - \frac {a}{n + 1}\right) + \left(\frac {a}{n + 1} - \frac {b}{n + 1}\right) = a _ {n} + b _ {n}
$$

$$
\sum_ {k = 1} ^ {n} a _ {k} = \sum_ {k = 1} ^ {n} \left(\frac {a}{k} - \frac {a}{k + 1}\right) = a - \frac {a}{n + 1} \xrightarrow {n \rightarrow \infty} a,
$$

所以 $\sum_{n=1}^{\infty} a_n$ 收敛, 故级数 $\sum_{n=1}^{\infty} c_n$ 与 $\sum_{n=1}^{\infty} b_n$ 同时收敛或同时发散. 当 $a = b$ 时, 级数 $\sum_{n=1}^{\infty} c_n = \sum_{n=1}^{\infty} a_n$ 收敛;

## 第4章 解析函数的幂级数表示法

当 $a \neq b$ 时，由 $\sum_{n=1}^{\infty} b_n = (a - b) \sum_{n=1}^{\infty} \frac{1}{n+1}$ 发散，知 $\sum_{n=1}^{\infty} c_n$ 发散.

2. 证明: 因 $c_{n} = (-1)^{n-1} \frac{1}{i + n - 1} = (-1)^{n-1} \frac{(n - 1) - i}{(n - 1)^{2} + 1}$ 

所以 $\sum_{n=1}^{\infty}(-1)^{n-1}\frac{1}{c+n-1} = \sum_{n=1}^{\infty}(-1)^{n-1}\frac{n-1}{(n-1)^2+1}-\mathrm{i}\sum_{n=1}^{\infty}(-1)^{n-1}\frac{1}{(n-1)^2+1}.$ 

(1) 交错级数 $\sum_{n=1}^{\infty} (-1)^{n-1} \frac{n-1}{(n-1)^2 + 1}$ 的通项绝对值单调趋于零, 所以收敛, 而级数 $\sum_{n=1}^{\infty} (-1)^{n-1} \frac{\mathrm{i}}{(n-1)^2 + 1}$ 显然是绝对收敛的, 所以此级数收敛. (2) 但 $\left|\frac{n-1}{(n+1)^2 + 1}(-1)^{n-1}\right| = \frac{n-1}{n^2 - 2n + 2} > \frac{1}{n} \quad (n > 3)$ 故 $\left|(-1)^{n-1} \frac{1}{c + n - 1}\right| \geqslant \frac{n-1}{n^2 - 2n + 2} > \frac{1}{n} \quad (n > 3)$ 而级数 $\sum_{n=1}^{\infty} \frac{1}{n}$ 发散, 所以原级数不绝对收敛.

3. 解: (1) $a_{n} = \frac{1}{n^{p}}$ , 所以 $\lambda = \lim_{n \to \infty} \left| \frac{a_{n+1}}{a_{n}} \right| = \lim_{n \to \infty} \left( \frac{n}{n+1} \right)^{p} = \lim_{n \to \infty} \frac{1}{\left( 1 + \frac{1}{n} \right)^{p}} = 1.$ 所以收敛半径 $R = \frac{1}{\lambda} = 1$ .
(2) $a_{n} = e^{i \frac{\pi}{n}}, |a_{n}| = 1, \lim_{n \to \infty} \sqrt[n]{|a_{n}|} = 1$ ,
所以收敛半径 $R = 1$ .

4. 解: $\frac{1}{(z - a)(z - b)}$ 在 $z = 0$ 的邻域的展式, 即在 $|z| < |a|$ 内展开, 得 $\frac{1}{(z - a)(z - b)} = \frac{1}{(a - b)}\left(\frac{1}{b - z} - \frac{1}{a - z}\right)$ $= \frac{1}{a - b}\left[\frac{1}{b} \cdot \frac{1}{1 - \frac{z}{b}} - \frac{1}{a} \cdot \frac{1}{1 - \frac{z}{a}}\right]$ $= \frac{1}{a - b}\sum_{n=0}^{\infty} \frac{a^{n+1} - b^{n+1}}{a^{n+1} \cdot b^{n+1}} z^n$ 

5. 解: 不矛盾.

虽然 $\sin\frac{1}{1-z}$ 在无穷点集 $\left\{1-\frac{1}{n\pi}, n=1,2,\cdots\right\}$ 上取值为 0，但这个点集的

## 第4章 解析函数的幂级数表示法

唯一的一个凝聚点 $z_0 = 1$ ，并不在 $\sin \frac{1}{1 - z}$ 的解析域 $|z| < 1$ 内，而唯一性定理要求点集的凝聚点必须属于函数的解析域内，才能由无穷点集上的值确定函数在整个解析域的值，因此 $\sin \frac{1}{1 - z}$ 不恒为零与解析函数的唯一性定理不矛盾。

6. 证明:由解析函数展开式成泰勒级数的唯一性得:

$f(z)$ 在 $|z| < R$ 内的展开式应与 $f(x)$ 在 $|x| < R$ 内展开式一致, $f(x)$ 在 $|x| < R$ 内展开式的系数是实数. 于是, $f(z)$ 在 $z = 0$ 处的展开式的系数 $C_n = \frac{f^{(n)}(0)}{n!}, C_n$ 均为实数.

# 第 5 章 解析函数的洛朗展式与孤立奇点

# 本章知识结构及内容小结

【本章知识结构】

解析函数的洛朗展式

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/f45ab8c50b42d61b1da0cbb1b7ed2a78096e2bf80fa9e3a74fa85b168249dbeb.jpg)


解析函数的洛朗
展式与孤立奇点

## 第5章 解析函数的洛朗展式与孤立奇点

## 【本章内容小结】

## 1. 解析函数的洛朗展式

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>双边幂级数</td><td><eq>\sum_{n=-\infty}^{\infty}c_n(z-a)^n=\sum_{n=-1}^{\infty}c_n(z-a)^n+\sum_{n=0}^{\infty}c_n(z-a)^n</eq>称为双边幂级数定理5.1 设双边幂级数的收敛圆环为<eq>H:r&lt;|z-a|则(1)</eq>此双边幂级数在<eq>H</eq>内绝对收敛且内闭一致收敛于<eq>f(z)=f_1(z)+f_2(z)</eq>;(2)函数<eq>f(z)</eq>在<eq>H</eq>内解析;(3)函数<eq>f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n</eq>在<eq>H</eq>内可逐项求导<eq>p</eq>次(<eq>p=1,2,\cdots</eq>);(4)函数<eq>f(z)</eq>可沿<eq>H</eq>内曲线<eq>c</eq>逐项积分.</td><td></td></tr><tr><td>解析函数的洛朗展式</td><td>定理5.2(洛朗定理) 在圆环<eq>H:r&lt;|z-a|内解析的函数\(f(z)</eq>必可展成双边幂级数<eq>f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n</eq>其中<eq>c_n=\frac{1}{2\pi i}\int_{\Gamma}\frac{f(\xi)}{(\xi-a)^{n+1}}d\xi\quad(n=0,\pm 1,\cdots)</eq><eq>\Gamma</eq>为圆周<eq>|\Gamma-a|= \rho(r\(\text{并且展式是唯一的(即}f(z)</eq>及圆环<eq>H</eq>唯一地决定了系数<eq>c_n</eq>).定义5.1 定理5.2中的<eq>f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n</eq>称为函数<eq>f(z)</eq>在点<eq>a</eq>的洛朗展式,<eq>c_n</eq>称为其洛朗系数,展式等号右边的级数称为洛朗级数.</td><td>I.泰勒级数是洛朗级数的特殊情形。II.在求一些初等函数的洛朗展式时,我们也往往不直接通过洛朗系数公式计算<eq>c_n</eq>,而主要是间接法.通过利用已知的一些初等函数的泰勒展式来展开.</td></tr></table>


第5章 解析函数的洛朗展式与孤立奇点


<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>解析函数在孤立奇点邻域内的洛朗展式</td><td>定义5.2 如果函数<eq>f(z)</eq>在点<eq>a</eq>的某一去心邻域<eq>K-\{a\}:0&lt;|z-a|&lt;R</eq>(即除去圆心<eq>a</eq>的某圆)内解析,点<eq>a</eq>是<eq>f(z)</eq>的奇点,则称<eq>a</eq>为<eq>f(z)</eq>的一个孤立奇点.</td><td>因函数<eq>f(z)</eq>在<eq>K-\{a\}</eq>内是单位值的,故也称<eq>a</eq>为<eq>f(z)</eq>的单值性孤立奇点,如以后遇到<eq>f(z)</eq>在<eq>K-\{a\}</eq>内是多值的,则称<eq>a</eq>为<eq>f(z)</eq>的多值性孤立奇点,即支点以后若无特别的声明,提到孤立奇点总指单值性孤立奇点,当然,以后会遇到非孤立奇点.</td></tr></table>

## 2. 解析函数的孤立奇点

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>孤立奇点的三种类型</td><td>如<eq>a</eq>是<eq>f(z)</eq>的孤立奇点,则<eq>f(z)</eq>在点<eq>a</eq>的某一去心邻域<eq>K-\{a\}</eq>内可以展成洛朗级数<eq>f(z)=\sum_{n=-\infty}^{\infty}c_n(z-a)^n</eq>我们称非负幂部分<eq>\sum_{n=0}^{\infty}c_n(z-a)^n</eq>为<eq>f(z)</eq>在点<eq>a</eq>的正则部分.而称负幂部分<eq>\sum_{n=1}^{\infty}c_{-n}(z-a)^{-n}</eq>为<eq>f(z)</eq>在点<eq>a</eq>的主要部分.定义5.3 设<eq>a</eq>为函数<eq>f(z)</eq>的孤立奇点(1)如果<eq>f(z)</eq>在点<eq>a</eq>的主要部分为零,则称<eq>a</eq>为<eq>f(z)</eq>的可去奇点.(2)如果<eq>f(z)</eq>在点<eq>a</eq>的主要部分为有限多项,设为<eq>\frac{c_{-m}}{(z-a)^m}+\frac{c_{-(m-1)}}{(z-a)^{m-1}}+\cdots+\frac{c_{-1}}{z-a} \quad (c_{-m}\neq 0)</eq>则称<eq>a</eq>为<eq>f(z)</eq>的<eq>m</eq>阶极点,一阶极点也称为单极点.(3)如果<eq>f(z)</eq>在点<eq>a</eq>的主要部分有无限多项,则称<eq>a</eq>为<eq>f(z)</eq>的本质奇点.</td><td></td></tr></table>

## 第5章 解析函数的洛朗展式与孤立奇点

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>可去奇点</td><td>定理5.3 如果<eq>a</eq>为函数<eq>f(z)</eq>的孤立奇点,则下列三条是等价的.因此,它们中的任何一条都是可去奇点的特征.(1)<eq>f(z)</eq>在点<eq>a</eq>的主要部分为零;(2)<eq>\lim_{z\to a}f(z)=b(\neq\infty)</eq>;(3)<eq>f(z)</eq>在点<eq>a</eq>的某去心邻域内有界.施瓦茨(Schwarz)引理:如果函数<eq>f(z)</eq>在单位圆<eq>|z|&lt;1</eq>内解析,并且满足条件<eq>f(0)=0,|f(z)|&lt;1(|z|&lt;1)</eq>则在单位圆<eq>|z|&lt;1</eq>内恒有<eq>|f(z)|\leqslant|z|</eq>,且有<eq>|f&#x27;(0)|\leqslant1</eq>.如果上式等号成立,或在圆<eq>|z|&lt;1</eq>内一点<eq>z_0\neq0</eq>处前一式等号成立,则(当且仅当)<eq>f(z)=e^{ia}z(|z|&lt;1)</eq>其中<eq>a</eq>为一实常数.</td><td><eq>f(z)=c_0+c_1(z-a)+c_2(z-a)^2+\cdots(0&lt;|z-a|</td></tr><tr><td>极点</td><td>定理5.4 如果函数\(f(z)</eq>以点<eq>a</eq>为孤立奇点,则下列三条是等价的.因此,它们中的任何一条都是<eq>m</eq>阶极点的特征(1)<eq>f(z)</eq>在点<eq>a</eq>的主要部分为<eq>\frac{c_{-m}}{(z-a)^m}+\cdots+\frac{c_{-1}}{z-a}(c_{-m}\neq0)</eq>;(2)<eq>f(z)</eq>在点<eq>a</eq>的某去心邻域内能表成<eq>f(z)=\frac{\lambda(z)}{(z-a)^m}</eq>,其中<eq>λ(z)</eq>在点<eq>a</eq>邻域内解析,且<eq>λ(a)\neq0</eq>;(3)<eq>g(z)=\frac{1}{f(z)}</eq>以点<eq>a</eq>为<eq>m</eq>阶零点(可去奇点要当作解析点看,只要令<eq>g(a)=0</eq>).定理5.5 函数<eq>f(z)</eq>的孤立奇点<eq>a</eq>为极点的充要条件是<eq>\lim_{z\to a}f(z)=\infty</eq>.</td><td></td></tr></table>

## 第5章 解析函数的洛朗展式与孤立奇点

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>本质奇点</td><td>定理5.6 函数<eq>f(z)</eq>的孤立奇点<eq>a</eq>为本质奇点的充要条件是<eq>\lim_{z\to a}f(z)\neq\begin{cases}b(\text{有限数})\\ \infty\end{cases}</eq>,即<eq>\lim_{z\to a}f(z)</eq>不存在定理5.7 若<eq>z=a</eq>为函数<eq>f(z)</eq>的本质奇点,且在点<eq>a</eq>的充分小去心邻域内不为零,则<eq>z=a</eq>必为<eq>\frac{1}{f(z)}</eq>的本质奇点.定理5.8(魏尔斯特拉斯定理)如果<eq>a</eq>为函数<eq>f(z)</eq>的本质奇点,则对于任何常数<eq>A</eq>,不管它是有限数还是无穷,都有一个收敛于<eq>a</eq>的点列<eq>\{z_n\}</eq>,使得<eq>\lim_{n\to\infty}f(z_n)=A</eq>.定理5.9(皮卡(大)定理)如果<eq>a</eq>为函数<eq>f(z)</eq>的本质奇点,则对于每一个<eq>A\neq\infty</eq>,除掉可能一个值<eq>A=A_0</eq>外,必有趋于<eq>a</eq>的无限点列<eq>\{z_n\}</eq>使得<eq>f(z_n)=A(n=1,2,\cdots)</eq>.</td><td>根据本书所遇到的奇点情况来看,可以列表如下:奇点<eq>\left\{\begin{array}{l}\text{孤立}\\\text{奇点}\end{array}\right.\left\{\begin{array}{l}\text{可去奇点}\\\text{极点}\end{array}\right.\left\{\begin{array}{l}(\text{单值})\\\text{函数的})\end{array}\right.</eq>非孤立奇点支点(多值函数的)</td></tr></table>

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>无穷远点∞为孤立奇点的定义及分类</td><td>5.4 设函数<eq>f(z)</eq>在无穷远点(去心)邻域<eq>N-\{\infty\}:+\infty&gt;|z|&gt;r\geqslant0</eq>内解析,则称点∞为<eq>f(z)</eq>的一个孤立奇点.设点∞为<eq>f(z)</eq>的孤立奇点,利用变换<eq>z&#x27;=\frac{1}{z}</eq>,于是<eq>φ(z&#x27;)=f\left(\frac{1}{z&#x27;}\right)=f(z).</eq></td><td></td></tr></table>

## 第5章 解析函数的洛朗展式与孤立奇点

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>无穷远点∞为孤立奇点的定义及分类</td><td>在去心邻域<eq>K\setminus\{0\}</eq>:<eq>0&lt;|z&#x27;|&lt;\frac{1}{r}</eq>(如<eq>r=0</eq>规定<eq>\frac{-1}{r}=+\infty</eq>)内解析,<eq>z&#x27;=0</eq>就为<eq>\varphi(z&#x27;)</eq>的孤立奇点,还可以看出:(1)对应于扩充<eq>z</eq>平面上无穷远点的去心邻域<eq>N\setminus\{\infty\}</eq>,有扩充<eq>z&#x27;</eq>平面上原点的去心邻域.(2)在对应点<eq>z</eq>与<eq>z&#x27;</eq>上,<eq>f(z)</eq>与<eq>\varphi(z&#x27;)</eq>的值相等.(3)<eq>\lim_{z\to\infty}f(z)=\lim_{z&#x27;\to0}\varphi(z&#x27;)</eq>,或两个极限都不存在.定义5.5 若<eq>z&#x27;=0</eq>为<eq>\varphi(z&#x27;)</eq>的可去奇点(解析点)、<eq>m</eq>阶极点或本质奇点,则相应地称<eq>z=\infty</eq>为<eq>f(z)</eq>的可去奇点(解析点)、<eq>m</eq>阶极点或本质奇点.定理<eq>5.3&#x27;</eq>(对应于定理5.3) 函数<eq>f(z)</eq>的孤立奇点<eq>z=\infty</eq>为可去奇点的充要条件是下列三条中的任何一条成立:(1)<eq>f(z)</eq>在<eq>z=\infty</eq>的主要部分为零;(2)<eq>\lim_{z\to\infty}f(z)=b(\neq\infty)</eq>;(3)<eq>f(z)</eq>在<eq>z=\infty</eq>的某去心邻域<eq>N\setminus\{\infty\}</eq>内有界.定理<eq>5.4&#x27;</eq>(对应于定理5.4) 函数<eq>f(z)</eq>的孤立奇点<eq>z=\infty</eq>为<eq>m</eq>阶极点的充要条件是下列三条中的任何一条成立:(1)<eq>f(z)</eq>在<eq>z=\infty</eq>的主要部分为<eq>b_1z+b_2z^2+\cdots+b_mz^m(b_m\neq0)</eq>;(2)<eq>f(z)</eq>在<eq>z=\infty</eq>的某去心邻域<eq>N\setminus\{\infty\}</eq>内能表成<eq>f(z)=z^m\cdot\mu(z)</eq>其中<eq>\mu(z)</eq>在<eq>z=\infty</eq>的邻域<eq>N</eq>内解析,且<eq>\mu(\infty)\neq0</eq>;(3)<eq>g(z)=\frac{1}{f(z)}</eq>以<eq>z=\infty</eq>为<eq>m</eq>阶零点(只要令<eq>g(\infty)=0</eq>).定理<eq>5.5&#x27;</eq>(对应于定理5.5) 函数<eq>f(z)</eq>的孤立奇点∞为极点的充要条件是<eq>\lim_{z\to\infty}f(z)=\infty</eq>.定理<eq>5.6&#x27;</eq>(对应于定理5.6) 函数<eq>f(z)</eq>的孤立奇点∞为本质奇点的充要条件是下列两条中的任何一条成立:(1)<eq>f(z)</eq>在<eq>z=\infty</eq>的主要部分有无穷多项正幂不等于零.(2)<eq>\lim_{z\to\infty}f(z)</eq>不存在(即当<eq>z</eq>趋向于∞时,<eq>f(z)</eq>不趋向于任何(有限或无穷)极限).</td><td>无穷远点邻域的概念推广如下:无穷远点邻域正好对应着以北极点<eq>N</eq>为心的一个球盖,在复平面<eq>C_\infty</eq>上就是任何一个圆周的外部(包含点∞).确切地说,<eq>N(\infty):r&lt;|z-a|</eq>就称为以<eq>z=a</eq>为中心的∞的邻域(包含点∞);<eq>N(\infty)-\{\infty\}:r&lt;|z-a|&lt;+\infty</eq>就称为以<eq>z=a</eq>为中心的∞的去心邻域.</td></tr></table>

## 第5章 解析函数的洛朗展式与孤立奇点

## 4. 整函数与亚纯函数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>整函数</td><td>在整个z平面上解析的函数f(z)称为整函数.定理5.10 若f(z)为一整函数,则(1)z=∞为f(z)的可去奇点的充要条件为:f(z)=常数c0.(2)z=∞为f(z)的m阶极点的充要条件为:f(z)是一个m次多项式<eq>c_0 + c_1 z + \cdots + c_m z^m (c_m \ne 0).</eq>(3)z=∞为f(z)的本质奇点的充要条件为:展式f(z)=<eq>\sum_{n=0}^{\infty} c_n z^n (0 \le |z| &lt; +\infty)</eq>有无穷多个cn不等于零.</td><td></td></tr><tr><td>亚纯函数</td><td>定义5.6 在z平面上除极点外无其他类型奇点的单值解析函数称为亚纯函数.定理5.11 函数f(z)为有理函数的充要条件为:f(z)在扩充z平面上除极点外没有其他类型的奇点.定义5.7 非有理函数的亚纯函数称为超越亚纯函数.</td><td></td></tr></table>

5. 重点、难点与考点

<table><tr><td>重点</td><td>解析函数的洛朗展式,孤立奇点分类.</td></tr><tr><td>难点</td><td>孤立奇点分类.</td></tr><tr><td>考点</td><td>解析函数洛朗展式,孤立奇点分类.</td></tr></table>

## 经典例题解析

基本题型 I: 环域内展洛朗级数

例 1 将下列函数在指定环域内展为洛朗级数.

(1) $f(z) = \frac{z^2 - 2z + 5}{(z - 2)(z^2 + 1)}, 1 < |z| < 2;$ 

## 第5章 解析函数的洛朗展式与孤立奇点

(2) $f(z) = \frac{\mathrm{e}^z}{z^2}$ 在 $0 < |z| < +\infty$ .

【思路探索】在环域内展洛朗级数,主要是用间接法,借助于常用的初等解析函数的泰勒展式,经过复合,计算而得到.

解:(1)

$$
\begin{array}{r l} f (z) & = \frac {z ^ {2} - 2 z + 5}{(z - 2) (z ^ {2} + 1)} \\ & = \frac {1}{z - 2} - \frac {2}{z ^ {2} + 1} \\ & = - \frac {1}{2} \cdot \frac {1}{1 - \frac {z}{2}} - \frac {2}{z ^ {2}} \cdot \frac {1}{1 + \frac {1}{z ^ {2}}} \\ & = - \frac {1}{2} \sum_ {n = 0} ^ {\infty} \left(\frac {z}{2}\right) ^ {n} - \frac {2}{z ^ {2}} \sum_ {n = 0} ^ {\infty} \left(- \frac {1}{z ^ {2}}\right) ^ {n} \\ & = - \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{2 ^ {n + 1}} + \sum_ {n = 0} ^ {\infty} (- 1) ^ {n + 1} \frac {2}{z ^ {2 n + 2}}, 1 <   | z | <   2. \end{array} \tag {1}
$$

(2) (法一) 因为 $f(z)$ 在 $z$ 平面上除了 $z = 0$ 外解析, 所以在环域 $0 < |z| < +\infty$ 内解析, 取 $C$ 为圆周 $C: |z| = \rho (0 < \rho < +\infty)$ ,

则

$$
f (z) = \sum_ {n = - \infty} ^ {\infty} c _ {n} z ^ {n},
$$

$$
\begin{array}{r l} C _ {n} & = \frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\xi^ {n + 1}} \mathrm{d} \xi \\ & = \frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {\mathrm{e} ^ {\xi}}{\xi^ {n + 3}} \mathrm{d} \xi \quad (n = 0, \pm 1, \pm 2, \dots \dots); \end{array}
$$

而当 $n \leqslant -3$ 时， $\frac{\mathrm{e}^{\xi}}{\xi^{n+3}}$ 在 $C$ 内部解析，故 $C_n = 0$ .

当 $n \geqslant -2$ 时，由高阶求导公式，得

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {\mathrm{e} ^ {\xi}}{\xi^ {n + 3}} \mathrm{d} \xi = \left. \frac {1}{(n + 2) !} (\mathrm{e} ^ {\xi}) ^ {(n + 2)} \right| _ {\xi = 0} = \frac {1}{(n + 2) !}.
$$

即 $C_n = \frac{1}{(n + 2)!}$ 

于是 $f(z)=\frac{1}{z^{2}}+\frac{1}{z}+\frac{1}{z!}+\frac{z}{3!}+\frac{z^{2}}{4!}+\cdots(0<|z|<+\infty)$ .

(法二)

$$
\begin{array}{r l} f (z) & = \frac {\mathrm{e} ^ {z}}{z ^ {2}} = \frac {1}{z ^ {2}} \sum_ {n = 0} ^ {+ \infty} \frac {z ^ {n}}{n !} \\ & = \frac {1}{z ^ {2}} (1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots + \frac {z ^ {n}}{n !} + \dots) \\ & = \frac {1}{z ^ {2}} + \frac {1}{z} + \frac {1}{2 !} + \frac {z}{3 !} + \dots + \frac {z ^ {n - 2}}{n !} + \dots (0 <   | z | <   + \infty). \end{array}
$$

基本题型Ⅱ:孤立奇点去心邻域内展成洛朗级数

例2 将函数 $f(z) = \frac{1}{z^2 + 1}$ 分别在 $z = -\mathrm{i}$ 与 $z = \infty$ 展成级数.

## 第5章 解析函数的洛朗展式与孤立奇点

【思路探索】在孤立奇点去心邻域内展洛朗级数方法同例1,需要注意去心邻域取最大的.

解: $f(z)$ 的有限奇点为 $z = \mathrm{i}$ 与 $z = -\mathrm{i}$ , 从而 $f(z)$ 在孤立奇点 $z = -\mathrm{i}$ 可以展成洛朗级数, 又因 $-\mathrm{i}$ 到另一奇点 $z = \mathrm{i}$ 的距离为 2 , 所以应在环域 $0 < |z + \mathrm{i}| < 2$ 与 $2 < |z + \mathrm{i}| < +\infty$ 内展开, 于是在 $0 < |z + \mathrm{i}| < 2$ 内, 有

$$
\begin{array}{r l} \frac {1}{z ^ {2} + 1} & = \frac {1}{(z + \mathrm{i}) (z - \mathrm{i})} = \frac {1}{z + \mathrm{i}} \cdot \frac {1}{(z + \mathrm{i}) - 2 \mathrm{i}} \\ & = \frac {1}{z + \mathrm{i}} \frac {- 1}{2 \mathrm{i} \left(1 - \frac {z + \mathrm{i}}{2 \mathrm{i}}\right)} \\ & = - \frac {1}{2 \mathrm{i}} \frac {1}{z + \mathrm{i}} \sum_ {n = 0} ^ {\infty} \left(\frac {z + \mathrm{i}}{2 \mathrm{i}}\right) ^ {n} \\ & = - \sum_ {n = 0} ^ {\infty} \frac {(z + \mathrm{i}) ^ {n - 1}}{(2 \mathrm{i}) ^ {n + 1}} \end{array}
$$

在 $2 < |z + \mathrm{i}| < +\infty$ 内，有

$$
\begin{array}{r l} \frac {1}{z ^ {2} + 1} & = \frac {1}{z + \mathrm{i}} \frac {1}{z + \mathrm{i}} \frac {1}{1 - \frac {2 \mathrm{i}}{z + \mathrm{i}}} \\ & = \frac {1}{(z + \mathrm{i}) ^ {2}} \sum_ {n = 0} ^ {\infty} \left(\frac {2 \mathrm{i}}{z + \mathrm{i}}\right) ^ {n} = \sum_ {n = 0} ^ {\infty} \frac {(2 \mathrm{i}) ^ {n}}{(z + \mathrm{i}) ^ {n + 2}} \end{array}
$$

又由于 $f(z)$ 以 $z = \pm i$ 为有限奇点，故 $f(z)$ 在 $1 < |z| < +\infty$ 内解析，因而 $f(z)$ 。在 $1 < |z| < +\infty$ 内可以展成洛朗级数，即 $f(z)$ 可以在 $z = \infty$ 处展成洛朗级数，因为 $|z| > 1$ ，所以 $\left|\frac{1}{z}\right| < 1$ ，则 $\frac{1}{z^2 + 1} = \frac{1}{z^2\left(1 + \frac{1}{z^2}\right)} = \frac{1}{z^2}\sum_{n=0}^{\infty}(-1)^n\frac{1}{z^{2n}} = \sum_{n=0}^{\infty}(-1)^n\frac{1}{z^{2(n+1)}}.$ 

基本题型Ⅲ：判断函数奇点类型

例 3 讨论下列函数的奇点类型(包含无穷远点):

(1) $f(z) = \frac{(e^z - 1)^3 (z - 3)^4}{(\sin \pi z)^4}$ ; 

(2) $\cot z - \frac{1}{z}$ . 

【思路探索】主要是先找到奇点;再判断是否为孤立奇点,若为孤立奇点利用相应的刻画条件去判断即可.此类题目主要是灵活运用孤立奇点的各种等价刻画条件.

解：(1) 易知函数 $f(z)$ 除使分母为零的点 $z=0, \pm1, \pm2, \cdots$ 外，在 $|z|<+\infty$ 内解析，由于 $(\sin\pi z)'=\pi\cos\pi z$ 在 $0, \pm1, \pm2, \cdots$ 处均不为零，因此这些点都是 $\sin\pi z$ 的一阶零点。从而是 $(\sin\pi z)^{4}$ 的四阶零点，所以这些点中除去 0,3 外（因 0,3 也是分子的零点）都是 $f(z)$ 的四阶极点。

因 z=0 是 $e^{z}-1$ 的一阶零点，从而是 $(e^{z}-1)^{3}$ 的三阶零点，所以 z=0 是 $f(z)$ 

## 第5章 解析函数的洛朗展式与孤立奇点

的一阶极点.

至于 $z = 3$ ，因为

$$
\begin{array}{r l} \lim _ {z \to 3} f (z) & = \lim _ {z \to 3} (\mathrm{e} ^ {z} - 1) ^ {3} \left(\frac {z - 3}{\sin \pi z}\right) ^ {4} \\ & = (\mathrm{e} ^ {3} - 1) ^ {3} \lim _ {\xi \to 0} \left(\frac {\pi \xi}{\sin \pi \xi}\right) ^ {4} \frac {1}{\pi^ {4}} (\text {令} \xi = z - 3) \\ & = \frac {(\mathrm{e} ^ {3} - 1) ^ {3}}{\pi^ {4}} \end{array}
$$

所以 z = 3 是 $f(z)$ 的可去奇点.

关于 $z = \infty$ ，因为 $f(z)$ 的四阶极点 $\pm k (k = 4, 5, \cdots)$ 以 $\infty$ 为极限（当 $k \to \infty$ 时），所以 $\infty$ 不是 $f(z)$ 的孤立奇点。综上所述，函数 $f(z)$ 有如下类型的奇点：0（1 阶极点），3（可去奇点）， $\pm 1, \pm 2, -3, \pm 4, \pm 5, \cdots$ （均为 4 阶极点）， $\infty$ （非孤立奇点）

(2) 容易求得 $z = k\pi$ (k 为整数) 是 $\cot z$ 的一阶极点, 这是因为

$(\sin z)' \Big|_{z=k\pi} = \cos k\pi = (-1)^k \neq 0$ ，当 $k=0$ 时， $z=0$ ，而

$$
\lim _ {z \rightarrow 0} \left(\cot z - \frac {1}{z}\right) = \lim _ {z \rightarrow 0} \frac {z - \sin z}{z \sin z} = \lim _ {z \rightarrow 0} \frac {z ^ {3} / 3 ! - \frac {z ^ {5}}{5 !} + \cdots}{z \left(z - \frac {z ^ {3}}{3 !} + \cdots\right)} = 0.
$$

所以, $z = 0$ 是函数 $f(z)$ 的可去奇点, $z_{k} = k\pi (k$ 为不等于零的整数)是 $f(z)$ 的一阶极点.

又 $z = \infty$ 是极点 $z_{k}$ 当 $k\to \infty$ 时的极限点，不是孤立奇点.

## 本章教材习题全解

(一)

1. 将下列各函数在指定圆环内展为洛朗级数.

(1) $\frac{z + 1}{z^2(z - 1)}, 0 < |z| < 1; 1 < |z| < +\infty.$ 

(2) $\frac{z^2 - 2z + 5}{(z - 2)(z^2 + 1)}, 1 < |z| < 2.$ 

(3) $\frac{\mathrm{e}^z}{z(z^2 + 1)}, 0 < |z| < 1$ ，只要含 $\frac{1}{z}$ 到 $z^2$ 各项.

解：(1) $1^{\circ}0 < |z| < 1, \frac{z + 1}{z^{2}(z - 1)} = \frac{z + 1}{z^{2}} \cdot \frac{1}{z - 1}$ 

$$
\begin{array}{l} = - \left(\frac {1}{z} + \frac {1}{z ^ {2}}\right) \sum_ {n = 0} ^ {\infty} z ^ {n} \\ = - \frac {1}{z ^ {2}} - \frac {2}{z} - 2 \sum_ {n = 0} ^ {\infty} z ^ {n} \end{array}
$$

$2^{\circ}$ 由 $1 < |z| < +\infty$ 得 $\left|\frac{1}{z}\right| < 1,$ 

从而 $\frac{z + 1}{z^2(z - 1)} = \frac{z + 1}{z^3\left(1 - \frac{1}{z}\right)} = \frac{z + 1}{z^3} \cdot \frac{1}{1 - \frac{1}{z}}$ $= \left(\frac{1}{z^3} + \frac{1}{z^2}\right) \sum_{n=0}^{\infty} \frac{1}{z^n}$ $= \frac{1}{z^2} + 2 \sum_{n=0}^{\infty} \frac{1}{z^{n+3}}.$ 

(2) 由 $1 < |z| < 2$ 可得 $\left|\frac{1}{z}\right| < 1, \left|\frac{z}{2}\right| < 1.$ 

$$
\begin{array}{r l} \frac {z ^ {2} - 2 z + 5}{(z - 2) (z ^ {2} + 1)} & = \frac {1}{z - 2} - \frac {2}{z ^ {2} + 1} \\ & = - \frac {1}{2} \frac {1}{1 - \frac {z}{2}} - \frac {2}{z ^ {2}} \cdot \frac {1}{1 + \frac {1}{z ^ {2}}} \\ & = 2 \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \cdot \frac {1}{z ^ {2 n}} - \sum_ {n = 0} ^ {\infty} - \frac {z ^ {n}}{2 ^ {n + 1}} \\ \frac {\mathrm{e} ^ {z}}{z (z ^ {2} + 1)} & = \mathrm{e} ^ {z} \cdot \frac {1}{z} \cdot (1 + z ^ {2}) ^ {- 1} = \frac {1}{z} + 1 - \frac {z}{2} - \frac {5}{6} z ^ {2} + \dots \\ & = \frac {1}{z} \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !} \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} z ^ {2 n}. \end{array}
$$

2. 将下列各函数在指定点的去心邻域内展成洛朗级数, 并指出其收敛范围.

(1) $\frac{1}{(z^2 + 1)^2}, z = i;$ 

(2) $z^{2}e^{\frac{1}{z}},z=0$ 及 $z=\infty;$ 

(3) $\mathrm{e}^{\frac{1}{1 - z}}, z = 1$ 及 $z = \infty$ .

解:(1) $\frac{1}{(z^{2}+1)^{2}}=\frac{-1}{4(z-i)^{2}}\left[\sum_{n=0}^{\infty}(-1)^{n}\left(\frac{z-i}{2i}\right)^{n}\right]^{2}$ $=\frac{-1}{4(z-i)^{2}}\sum_{n=0}^{\infty}(-1)^{n}(n+1)\left(\frac{z-i}{2i}\right)^{n}(0<|z-i|<2).$ 

(2) 因 $\mathrm{e}^{\frac{1}{z}} = \sum_{n=0}^{\infty} \frac{z^{-n}}{n!} (0 < |z| < +\infty)$ ,

$$
\begin{array}{r l} z ^ {2} \mathrm{e} ^ {\frac {1}{z}} & = \sum_ {n = 0} ^ {\infty} \frac {1}{n !} z ^ {- n + 2} = \sum_ {n = 0} ^ {\infty} \frac {1}{n ! z ^ {n - 2}} \\ & = \sum_ {n = - 2} ^ {\infty} \frac {1}{(n + 2) !} \cdot \frac {1}{z ^ {n}} (0 <   | z | <   + \infty). \end{array}
$$

## 第5章 解析函数的洛朗展式与孤立奇点

$$
1 ^ {\circ} \mathrm{e} ^ {\frac {1}{1 - z}} = \mathrm{e} ^ {- \frac {1}{z - 1}} = \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n}}{n !} \frac {1}{(z - 1) ^ {n}} (0 <   | z - 1 | <   + \infty);
$$

$$
2 ^ {\circ} 1 <   | z | <   + \infty \Rightarrow \left| \frac {1}{z} \right| <   1.
$$

$$
\begin{array}{r l} (1 - z) ^ {- n} & = (- 1) ^ {n} z ^ {- n} \left(1 - \frac {1}{z}\right) ^ {- n} \\ & = (- 1) ^ {n} \sum_ {k = 0} ^ {\infty} \left[ \begin{array}{c} n + k - 1 \\ k \end{array} \right] z ^ {- n - k} (n = 1, 2, \dots) (*) \end{array}
$$

因此

$$
\begin{array}{l} \mathrm{e} ^ {\frac {1}{1 - z}} = 1 + \sum_ {n = 1} ^ {\infty} \frac {(1 - z) ^ {- n}}{n !} \\ \stackrel {(*)} {=} 1 + \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n}}{n !} \sum_ {k = 0} ^ {\infty} \left[ \begin{array}{c} n + k - 1 \\ k \end{array} \right] z ^ {- n - k} \\ = 1 + \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n}}{n !} \sum_ {m = n} ^ {\infty} \left[ \begin{array}{c} m - 1 \\ m - n \end{array} \right] z ^ {- m} \\ = 1 + \sum_ {m = 1} ^ {\infty} \left[ \sum_ {n = 1} ^ {m} \frac {(- 1) ^ {n}}{n !} \left[ \begin{array}{c} m - 1 \\ m - n \end{array} \right] \right] z ^ {- m} \\ = 1 - \frac {1}{z} - \frac {1}{2} \frac {1}{z ^ {2}} - \frac {1}{6} \frac {1}{z ^ {3}} \dots (1 <   | z | <   + \infty). \end{array}
$$

3. 试证

$$
\sin \left[ t \left(z + \frac {1}{z}\right) \right] = c _ {0} + \sum_ {n = 1} ^ {\infty} c _ {n} \left(z ^ {n} + z ^ {- n}\right), 0 <   | z | <   + \infty
$$

其中 t 为与 z 无关的实参数，

$$
\begin{array}{r l} c _ {n} & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \sin (2 t \cos \theta) \cos n \theta \mathrm{d} \theta , \\ & (n = 0, 1, 2, \dots). \end{array}
$$

证明:根据洛朗定理,可设

$$
\sin \left[ t \left(z + \frac {1}{z}\right) \right] = \sum_ {n = - \infty} ^ {\infty} c _ {n} z ^ {n} \quad (0 <   | z | <   + \infty)
$$

其中

$$
c _ {n} = \frac {1}{2 \pi \mathrm{i}} \int_ {| \xi | = 1} \frac {\sin \left[ t \left(\xi + \frac {1}{\xi}\right) \right]}{\xi^ {n + 1}} \mathrm{d} \xi , (n = 0, \pm 1, \dots)
$$

于是

$$
\begin{array}{r l} c _ {n} & = \frac {1}{2 \pi \mathrm{i}} \int_ {0} ^ {2 \pi} \frac {\sin [ t (\mathrm{e} ^ {\mathrm{i} \theta} + \mathrm{e} ^ {- \mathrm{i} \theta} ]}{\mathrm{e} ^ {\mathrm{i} (n + 1) \theta}} \mathrm{i} \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta \\ & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {\sin (2 t \cos \theta)}{\mathrm{e} ^ {\mathrm{i} n \theta}} \mathrm{d} \theta \end{array}
$$

下面再分别计算 $c_{0}, c_{n}, c_{-n} (n \geqslant 1)$ .

4. 求出下列函数的奇点, 并确定它们的类别 (对于极点, 要指出它们的阶), 对于无穷远点也要加以讨论.
(1) $\frac{z-1}{z(z^{2}+4)^{2}}$ ; (2) $\frac{1}{\sin z+\cos z}$ ; (3) $\frac{1-e^{z}}{1+e^{z}}$ ; (4) $\frac{1}{(z^{2}+i)^{3}}$ ;

## 第5章 解析函数的洛朗展式与孤立奇点

(5) $\tan^2 z$ ; (6) $\cos \frac{1}{z + i}$ ; (7) $\frac{1 - \cos z}{z^2}$ ; (8) $\frac{1}{e^z - 1}$ . 

解:(1) 因为 $\frac{z-1}{z(z^{2}+4)^{2}}$ 是有理函数,且分子,分母无公共零点,因此分母的零点就是函数的极点,令分母 $z(z^{2}+4)^{2}=0$ ,得 $z=0$ ,以及±2i,分别是分母的一级和二级零点,从而分别是函数的一级和二级极点.又因 $\frac{z-1}{z(z^{2}+4)^{2}}\rightarrow0,z\rightarrow\infty$ 所以 $z=\infty$ 为可去奇点.

(2)由定理5.4(3)知 $\sin z+\cos z$ 的 $m$ 级零点,就是 $\frac{1}{\sin z+\cos z}$ 的 $m$ 级极点,且分母零点的极限点必为函数的极限点,因为 $\sin z+\cos z=\sqrt{2}\sin\left(z+\frac{\pi}{4}\right)$ 则令 $\sin z+\cos z=0$ ,得 $z=k\pi-\frac{\pi}{4}(k=0,\pm1,\pm2,\cdots)$ .且又因 $\left[\sqrt{2}\sin\left(z+\frac{\pi}{4}\right)\right]' \bigg|_{z=k\pi-\frac{\pi}{4}}=\sqrt{2}\cos k\pi=\sqrt{2}(-1)^{k}\neq0\quad(k=0,\pm1,\cdots)$ 故 $z=k\pi-\frac{\pi}{4}(k=0,\pm1,\pm2,\cdots)$ 各为分母 $\sin z+\cos z$ 的一级零点,即为 $\frac{1}{\sin z+\cos z}$ 的一级极点.

又因 $z=k\pi-\frac{\pi}{4}\xrightarrow{k\to\infty}\infty$ ,即 $z=\infty$ 是极点的极限点,即为函数的非孤立奇点.

(3)因 $z=(2k+1)\pi i$ 时,分母 $1+e^{z}=0$ ,且 $(1+e^{z})'\bigg|_{z=(2k+1)\pi i}=-1\neq0$ ,

所以, $z=(2k+1)\pi i$ 是分母的一级零点,而此时分子 $(1-e^{z})\bigg|_{z=(2k+1)\pi i}\neq0$ ,

故 $z=(2k+1)\pi i(k=0,\pm1,\cdots)$ 各为函数的一级极点,因分子,分母在 $z$ 平面解析,所以除此之外在 $z$ 平面上无其他奇点.

又因 $z=(2k+1)\pi i\longrightarrow\infty,k\to\infty$ 即 $z=\infty$ 为函数的非孤立奇点.

(4)令分母 $(z^{2}+i)^{3}=0$ ,解得 $z=\pm\frac{\sqrt{2}}{2}(1-i)$ ,即为所给函数的极点.

且因 $(z^{2}+i)^{3}\bigg|_{z=\pm\frac{\sqrt{2}}{2}(1-i)}=0,[(z^{2}+i)^{3}]'\bigg|_{z=\pm\frac{\sqrt{2}}{2}(1-i)}\neq0.$ 故 $z=\pm\frac{\sqrt{2}}{2}(1-i)$ 均为所给函数的三级极点.

又因 $\frac{1}{(z^{2}+1)^{3}}\longrightarrow0,z\to\infty$ 所以 $z=\infty$ 为函数的可去奇点.

(5) 因为 $\tan^2 z = \frac{\sin^2 z}{\cos^2 z}$ , 分子分母均在 $z$ 平面解析且无公共零点, 所以分母的零点即为 $\tan^2 z$ 的极点, 令 $\cos^2 z = 0$ , 解得

$$
z = k \pi + \frac {\pi}{2}, \text {且} (\cos^ {2} z) ^ {\prime} \Big | _ {z = k \pi + \frac {\pi}{2}} = 0,
$$

$$
(\cos^ {2} z) ^ {\prime \prime} \Big | _ {z = k \pi + \frac {\pi}{2}} \neq 0 (k = 0, \pm 1, \pm 2, \dots),
$$

所以 $z = k\pi + \frac{\pi}{2}$ 是 $\cos^2 z$ 的二级零点，从而是 $\tan^2 z$ 的二级极点.

(6) $\cos \frac{1}{z + \mathrm{i}} = 1 - \frac{1}{2!(z + \mathrm{i})^2} +\frac{1}{4!(z + \mathrm{i})^4}\dots$ 

所以， $z = -\mathrm{i}$ 为其本性奇点.又因 $\lim_{z\to \infty}\cos \frac{1}{z + \mathrm{i}} = 1,$ 

所以 $z = \infty$ 为可去的奇点.

(7) 因 $\lim_{z\to \infty}\frac{1 - \cos z}{z^2} = \lim_{z\to 0}\frac{\sin^2\frac{z}{2}}{2\left(\frac{z}{2}\right)^2} = \frac{1}{2}$ 

故 z = 0 为其可去奇点.

又因为在 $\infty$ 的去心邻域，即 $0 < |z| < +\infty$ 内有洛朗展式.

$$
\frac {1 - \cos z}{z ^ {2}} = \frac {1}{z ^ {2}} \left[ 1 - \left(1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} - \dots\right) \right] = \frac {1}{2 !} - \frac {z ^ {2}}{4 !} + \frac {z ^ {4}}{6 !} - \dots
$$

其中含无穷多个正幂项,所以 $z=\infty$ 为本性奇点.

(8) 因为当且仅当 $z = 2k\pi \mathrm{i}$ 时 $(k = 0, \pm 1, \pm 2, \dots)$ , 分母 $\mathrm{e}^z - 1 = 0$ 且 $(\mathrm{e}^z - 1)' \bigg|_{z = 2k\pi \mathrm{i}} \neq 0$ , 所以 $z = 2k\pi \mathrm{i}$ 为分母的一级零点, 而分子是常数 1. 因此, $z = 2k\pi \mathrm{i}$ 为其一级极点.

5. 下列函数在指定点的去心邻域内能否展为洛朗级数.

(1) $\cos \frac{1}{z}, z = 0$ ; (2) $\cos \frac{1}{z}, z = \infty$ ; 

(3) $\frac{1}{\sin \frac{1}{z}}, z = 0;$ 

$$
\cot z, z = \infty .
$$

解: 先判断各函数的奇点的类型.

(1)、(2) 的 $\cos\frac{1}{z}$ 只以 z=0 及 $z=\infty$ 为奇点.

(3) z = 0 不是孤立奇点, 是极点的极限点.

(4) 分母的零点是 $z = k\pi (k \in \mathbb{Z})$ ，这是 $\cot z$ 的极点，且 $(\sin z)' \bigg|_{k\pi} = -1 \neq 0$ . 所以 $z = k\pi$ 是分母的一级零点，因此是 $\cot z$ 的一极点，而 $z = \infty$ 不是孤立奇点，是极点的极限点.

## 第5章 解析函数的洛朗展式与孤立奇点

由三个函数均为单值函数,由洛朗定理,在孤立奇点的去心邻域内均能展开成洛朗级数,在非孤立奇点的邻域内则不能.

6. 函数 $f(z), g(z)$ 分别以 $z = a$ 为 $m$ 阶极点及 $n$ 阶极点. 试问 $z = a$ 为 $f(z) + g(z), f(z)g(z)$ 及 $f(z) / g(z)$ 的什么点?

解:由于 z=a 是 $f(z)$ 与 $g(z)$ 的 m 级与 n 级极点

所以 $f(z) = \frac{f_1(z)}{(z - a)^m}, g(z) = \frac{g_1(z)}{(z - a)^n}$ 

其中 $f_{1}(z)$ 与 $g_{1}(z)$ 在 $z = a$ 解析，且 $f_{1}(a) \neq 0$ 与 $g_{1}(a) \neq 0$ . 于是

$$
f (z) + g (z) = \left\{ \begin{array}{l l} \frac {f _ {1} (z) + (z - a) ^ {m - n} g _ {1} (z)}{(z - a) ^ {m}} & (m > n) \\ \frac {(z - a) ^ {n - m} f _ {1} (z) + g _ {1} (z)}{(z - a) ^ {n}} & (n > m) \\ \frac {f _ {1} (z) + g _ {1} (z)}{(z - a) ^ {n}} & (m = n) \end{array} \right.
$$

其中当 $m > n$ 时，分子以 $z = a$ 代入得， $f_{1}(a) \neq 0$ 。当 $n > m$ 时，代入 $z = a$ 于分子中得 $g_{1}(a) \neq 0$ ，当 $m = n$ 时，分子以 $z = a$ 代入为 $f_{1}(a) + g_{1}(a)$ ，又显然各个分子在 $z = a$ 是解析的，所以有结论：

当 $m \neq n$ 时，点 $a$ 是 $f(z) + g(z)$ 的 $\max \{m, n\}$ 级极点；当 $m = n$ 时，若 $f_{1}(a) + g(a) \neq 0$ ，点 $a$ 是 $f(z) + g(z)$ 的 $n$ 级极点，若 $f_{1}(a) + g(a) = 0$ ，点 $a$ 是低于 $n$ 级极点或可去奇点， $f(z) \cdot g(z) = \frac{f_{1}(z)g_{1}(z)}{(z - a)^{m + n}}$ .

因 $f_{1}(z)g_{1}(z)$ 在 $z = n$ 解析，且 $f_{1}(a)g_{1}(a)\neq 0$ ，所以 $z = a$ 是 $f(z)g(z)$ 的 $m$ $+n$ 级极点.

$$
\frac {f (z)}{g (z)} = \left\{ \begin{array}{l l} \frac {1}{(z - a) ^ {n - m}} \cdot \frac {f _ {1} (z)}{g _ {1} (z)} & (m <   n) \quad a \text {是} n - m \text {级极点} \\ (z - a) ^ {m - n} \cdot \frac {f _ {1} (z)}{g _ {1} (z)} & (m > n) \quad a \text {是} m - n \text {级零点} \\ \frac {f _ {1} (z)}{g _ {1} (z)} & (m = n) \quad a \text {是可去奇点} \end{array} \right.
$$

7. 设函数 $f(z)$ 不恒为零且以 $z = a$ 为解析点或极点，而函数 $\varphi(z)$ 以 $z = a$ 为本质奇点，试证 $z = a$ 是 $\varphi(z) \pm f(z), \varphi(z) \cdot f(z)$ 及 $\varphi(z) / f(z)$ 的本质奇点.

证明: 因 $f(z) \not\equiv 0$ , 如果 z = a 为 $f(z)$ 的零点, z = a 只能为 $f(z)$ 的孤立零点.

(反证法) 如果 z = a 不是 $\varphi(z) \pm f(z)$ , $\varphi(z) \cdot f(z)$ 及 $\varphi(z)/f(z)$ 的本性奇点, 则由上题的结论知, $\varphi(z)$ 就以 z = a 为可去奇点或极点, 这与题设矛盾.

点, 则由上题的结论知, $\varphi(z)$ 就以 $z = a$ 为可去奇点或极点, 这与题设矛盾. 8. 判定下列函数的奇点及其类别 (包括无穷远点). (1) $\frac{1}{\mathrm{e}^z - 1} - \frac{1}{z}$ ; (2) $\mathrm{e}^{z - \frac{1}{z}}$ ; (3) $\sin \frac{1}{z} + \frac{1}{z^2}$ ; (4) $\mathrm{e}^z \cos \frac{1}{z}$ ; (5) $\frac{\mathrm{e}^{\frac{1}{z - 1}}}{\mathrm{e}^z - 1}$ .

解:(1) 在 $0 < |z| < \delta < 2\pi$ 内, 有

## 第5章 解析函数的洛朗展式与孤立奇点

$$
\frac {1}{\mathrm{e} ^ {z} - 1} = \frac {1}{z + \frac {z ^ {2}}{2 !} + \cdots + \frac {z ^ {n}}{n !} + \cdots} = \frac {1}{z} - \frac {1}{2} + \frac {z}{n} + \dots
$$

则 $\lim_{z\to 0}\left(\frac{1}{\mathrm{e}^z - 1} -\frac{1}{z}\right) = -\frac{1}{2}$ ，故 $z = 0$ 为 $\frac{1}{\mathrm{e}^z - 1} -\frac{1}{z}$ 的可去奇点.

令 $e^{z}-1=0$ , 得 $z=2k\pi i (k=0, \pm1, \cdots)$ 是 $e^{z}-1$ 的一级零点，从而是 $\frac{1}{e^{z}-1}$ 的一级极点.

当 $k = 0$ 时，得 $z = 0$ 为函数的可去奇点，而 $z = 2k\pi \mathrm{i}(k = \pm 1, \pm 2, \dots)$ 为 $\frac{1}{z}$ 的解析点，故 $z = 2k\pi \mathrm{i}(k = \pm 1, \dots)$ 为函数的一级极点.

又因 $z = zk\pi \mathrm{i}\longrightarrow \infty ,k\to \infty$ 故 $z = \infty$ 为函数的非孤立奇点.

(2) (i) 因 $e^{z}\frac{1}{z}=e^{z}$ , $e^{\frac{1}{z}}$ , 而

$$
\mathrm{e} ^ {\frac {1}{z}} = \sum_ {n = 0} ^ {\infty} \frac {\left(\frac {1}{z}\right) ^ {n}}{n !} = 1 + \frac {1}{z} + \frac {1}{2 ! z ^ {2}} + \dots (0 <   | z | <   + \infty)
$$

含无穷多个负幂项, 所以 $z = 0$ 是 $\mathrm{e}^{\frac{1}{z}}$ 的本性奇点. 又因在 0 点的邻域内 $\mathrm{e}^{\frac{1}{z}}$ 不为零, 由定理 5.7 知 $z = 0$ 也为 $\frac{1}{\mathrm{e}^{\frac{1}{z}}} = \mathrm{e}^{-\frac{1}{z}}$ 的本性奇点, 而 $z = 0$ 为 $\mathrm{e}^{z}$ 的解析点, 由第 7 题结论知, $z = 0$ 为 $\mathrm{e}^{z} \cdot \mathrm{e}^{-\frac{1}{z}} = \mathrm{e}^{z - \frac{1}{z}}$ 的本性奇点.

(ii) 对 $z = \infty$ ，令 $\xi = \frac{1}{z}$ ，则

$$
\mathrm{e} ^ {z - \frac {1}{z}} = \mathrm{e} ^ {\frac {1}{\xi} - \xi} = \mathrm{e} ^ {- (\xi - \frac {1}{\xi})}
$$

由(1)可知, $\xi=0$ 为 $e^{\xi-\frac{1}{\xi}}$ 的本性奇点,再由定理5.7可见 $\xi=0$ 为 $e^{-(\xi-\frac{1}{\xi})}$ 的本性奇点,即 $z=\infty$ 为 $e^{-\frac{1}{z}}$ 的本性奇点.

(3) 因为 $\lim_{z\to\infty}\left(\sin\frac{1}{z}+\frac{1}{z^{2}}\right)=0$ ，所以 $z=\infty$ 是可去奇点.
由第7题结论可知 z=0 为本性奇点.

(4) 由第 7 题结论可知 z = 0 及 $z = \infty$ 为本性奇点.

(5) 因 $z = 1$ 是 $\mathrm{e}^{\frac{1}{z - 1}}$ 的本性奇点, 是 $\mathrm{e}^{z - 1}$ 的解析点, 且 $\mathrm{e}^z - 1$ 不恒为零, 所以由第7题结论知 $z = 1$ 是 $\frac{\mathrm{e}^{\frac{1}{z - 1}}}{\mathrm{e}^z - 1}$ 的本性奇点.

因当 $z = 2k\pi i (k = 0, \pm 1, \cdots)$ 时，分母 $e^{z} - 1 = 0$ ，而此时分子不等于 0，且 $(e^{z}-1)^{\prime}\bigg|_{z=2k\pi i}=1\neq0,$ 

所以 $z = 2k\pi i (k = 0, \pm 1, \cdots)$ 为函数的一级极点.

又由于 $k \to \infty$ 时， $z = 2k\pi \mathrm{i} \to \infty$ ，所以 $z = \infty$ 为非孤立奇点。

9. 试证: 在扩充 z 平面上解析的函数 $f(z)$ 必为常数(刘维尔定理).

证明: 因 $f(z)$ 在 z 平面上解析, 则 $f(z)$ 必为整函数, 而整函数只以 $\infty$ 点为孤立奇

## 第5章 解析函数的洛朗展式与孤立奇点

点, 而 $f(z)$ 在 $\infty$ 点解析, 故 $\infty$ 点只能是 $f(z)$ 的可去奇点, 由定理 5.10 知, $f(z) = c_{0}$ (常数).

10. 刘维尔定理的几何意义是“非常数整函数的值不能全含于一圆之内”, 试证明: 非常数整函数的值不能全含于一圆之外.

证明:(反证法)

设 $w = f(z)$ 为整函数且非常数, 若值全含于一圆之外, 即存在 $w_{0}$ 及 $\varepsilon_{0} > 0$ , 使得对任何 $z$ , 恒有 $|f(z) - w_{0}| > \varepsilon_{0}$ , 则有非常数整函数 $g(z) = \frac{1}{f(z) - w_{0}}$ (因 $|f(z) - w_{0}| > \varepsilon_{0}$ ). 所以在 $z$ 平面上任何点 $z$ , 分母 $f(z) - w_{0} \neq 0$ , 从而 $g(z)$ 在 $z$ 平面上解析, 即为整函数. 又因 $f(z)$ 非常数, 所以 $g(z)$ 非常数, 其值全含于一圆 $|g(z)| < \frac{1}{\varepsilon_{0}}$ 之内, 与刘维尔定理矛盾.

11. 设幂级数 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 所表示的和函数 $f(z)$ 在其收敛圆周上只有唯一的一阶极点 $z_0$ . 试证: $\frac{a_n}{a_{n+1}} \to z_0$ , 因而 $\left| \frac{a_n}{a_{n+1}} \right| \to |z_0| (|z_0| = r \text{ 是收敛半径})$ .

证明:由题意, $f(z)$ 在 $z_{0}$ 的去心邻域内的洛朗展开式可设为

$$
f (z) = \frac {c _ {- 1}}{z - z _ {0}} + \sum_ {n = 0} ^ {\infty} c _ {n} (z - z _ {0}) ^ {n} (c _ {- 1} \neq 0)\tag{①}
$$

令 $g(z) = f(z) - \frac{c_{-1}}{z - z_0}$ , 因 $f(z)$ 与 $\frac{c_{-1}}{z - z_0}$ 在 $|z| \leqslant r$ 上除去 $z_0$ 外解析, 所以 $g(z)$ 在 $|z| \leqslant r$ 上除去 $z_0$ 外解析. 又由式 ① 可知 $g(z) = \sum_{n=0}^{\infty} c_n (z - z_0)^n$ 在 $z_0$ 的邻域内解析, 故 $g(z)$ 在 $|z| \leqslant r$ 上解析.

函数 $g(z)$ 在 $|z| < r$ 内的泰勒展式为(间接法, 利用 $f(z)$ 与 $\frac{c_{-1}}{z - z_0}$ 的展开式) $g(z) = \sum_{n=0}^{\infty} a_n z^n + c_{-1} \sum_{n=0}^{\infty} \frac{1}{z_0^{n+1}} z^n$ . 而直接法又给出 $g(z) = \sum_{n=0}^{\infty} \frac{g^{(n)}(0)}{n!} z^n \stackrel{\text{定义}}{=} \sum_{n=0}^{\infty} b_n z^n$ , 从而 $b_n = a_n + \frac{c_{-1}}{z_0^{n+1}}$ 或 $a_n = b_n - \frac{c_{-1}}{z_0^{n+1}}$ 

$$
\frac {a _ {n}}{a _ {n + 1}} = z _ {0} \left(\frac {b _ {n} z _ {0} ^ {n} - \frac {c _ {- 1}}{z _ {0}}}{b _ {n + 1} z _ {0} ^ {n + 1} - \frac {c _ {- 1}}{z _ {0}}}\right)\tag{②}
$$

因为 $g(z) = \sum_{n=0}^{\infty} b_n z^n$ 在 $|z| \leqslant r$ 上解析，所以当 $z = z_0$ 时，级数 $\sum_{n=0}^{\infty} b_n z_0^n$ 是收敛的，一般项 $b_n z_0^n \to 0 (n \to \infty)$ ，故由 ② 即知 $\lim_{n \to \infty} \frac{a_n}{a_{n+1}} = z_0$ .

## 第5章 解析函数的洛朗展式与孤立奇点

## (二)

1. 下列多值函数在指定点的去心邻域内能否有分支可展成洛朗级数.

(1) $\sqrt{z}, z = 0$ ; (2) $\sqrt{z(z - 2)}, z = 1$ ; (3) $\sqrt{\frac{z}{(z - 1)(z - 2)}}, z = \infty$ ; 

(4) $\ln \frac{1}{z - 1}, z = \infty$ ; (5) $\ln \frac{(z - 1)(z - 3)}{(z - 2)(z - 4)}, z = \infty$ . 

解:(2)、(5)中的指定点,z=1与 $z=\infty$ 不是所给函数的支点,故能展成洛朗级数,其它的则不能.

2. 函数

$$
f (z) = \frac {1}{z (z - 1) ^ {2}}
$$

在 $z = 1$ 处有一个二阶极点；这个函数又有下列洛朗展式：

$$
\frac {1}{z (z - 1) ^ {2}} = \frac {1}{(z - 1) ^ {3}} - \frac {1}{(z - 1) ^ {4}} + \frac {1}{(z - 1) ^ {5}} + \dots ,   (1 <   | z - 1 | <   + \infty)
$$

于是就说“z=1 又是 $f(z)$ 的本质奇点”. 这个说法对吗?

解: 不正确. 因为 $f(z)$ 在 z=1 处的去心邻域应是 $0<|z-1|<1$ , 而 $1<|z-1|<+\infty$ 正好是以 1 为中心的无穷远点的去心邻域. 所以根据题中的洛朗展式, 只能判定 $z=\infty$ 是 $f(z)$ 的可去奇点.

3. 设函数 $f(z)$ 在点 a 解析, 试证函数

$$
g (z) = \left\{ \begin{array}{l l} \frac {f (z) - f (a)}{z - a}, z \neq a, \\ f ^ {\prime} (a), & z = a, \end{array} \right.
$$

在点 a 也解析.

证明: 由孤立奇点的定义, 又由 $f(z)$ 在点 $a$ 解析, 故知 $a$ 为 $g(z)$ 的孤立奇点, 且

$$
\lim _ {z \to a} g (z) = \lim _ {z \to a} \frac {f (z) - f (a)}{z - a} = f ^ {\prime} (a) = g (a),
$$

故 $a$ 为 $g(z)$ 的可去奇点.

故在 a 也解析.

4. 设 $f(z)$ 为整函数, 试证

$$
g (z) = \left\{ \begin{array}{l l} \frac {f (z) - f (0)}{z}, & z \neq 0, \\ f ^ {\prime} (0), & z = 0, \end{array} \right.
$$

也是一个整函数.

证明: 本题为第 3 题 a = 0 时的特例.

5. 试证: 若 a 为 $f(z)$ 的单值性孤立奇点, 则 a 为 $f(z)$ 的 m 阶极点的充要条件是

$$
\lim _ {z \to a} (z - a) ^ {m} f (z) = \alpha (\neq 0, \infty),
$$

其中 m 是正整数.

## 第5章 解析函数的洛朗展式与孤立奇点

证明:由定理 5.4 的条件(2). $f(z)=\frac{\lambda(z)}{(z-a)^{m}}$ , 其中 $\lambda(z)$ 在点 a 邻域内解析, 且 $\lambda(a)\neq0$ 为 $f(z)$ 以 a 为 m 阶极点的特征, 则

$$
\lim _ {z \rightarrow a} (z - a) ^ {m} f (z) = \lim _ {z \rightarrow a} (z - a) ^ {m} \frac {\lambda (z)}{(z - a) ^ {m}} = \lambda (a) = \alpha \neq 0
$$

6. 若 $a$ 为 $f(z)$ 的单值性孤立奇点， $(z - a)^k f(z)(k$ 为正整数）在点 $a$ 的去心邻域内有界。试证： $a$ 是 $f(z)$ 的不高于 $k$ 阶的极点或可去奇点。

证明:(法一) 令 $g(z)=(z-a)^{k}f(z)$ . 由题设, $g(z)$ 在 $K\backslash\{a\}:0<|z-a|<R$ 内有界. 由定理 5.3(3), a 为 $g(z)$ 的可去奇点, 则 a 为 $g(z)$ 的解析点. 又由定理 5.4(2), 若 a 为 $f(z)$ 的 m 级极点, 则在点 a 的某去心邻域内能表成 $f(z)=\frac{\lambda(z)}{(z-a)^{m}}$ , 其中 $\lambda(z)$ 在点 a 邻域内解析, 且 $\lambda(a)\neq0$ .

若 $m > k$ ，则 $g(z)$ 以 $a$ 为 $m - k$ 级极点，与 $a$ 为 $g(z)$ 的可去奇点矛盾，故 $m \leqslant k$ . 另一方面若 $a$ 为 $f(z)$ 的可去奇点，则 $g(z)$ 在 $a$ 点仍解析. 故题目也成立，综合有： $a$ 是 $f(z)$ 的不高于 $k$ 级的极点或可去奇点.

（法二）由题意，定义函数 $g(z) = (z - a)^k f(z)$ ，其中 $0 < |z - a| < R$ 内解析 $\Leftrightarrow$ 在 $0 < |z - a| < R$ 内 $g(z) = \sum_{n=-\infty}^{\infty} c_n (z - a)^n$ ，其中 $c_n = \frac{1}{2\pi i} \int_{|z - a| = r} \frac{g(z)}{(z - a)^{n+1}} dz.$ 再由 $|g(z)| \leqslant m$ （有界）又知

$$
\left| c _ {n} \right| \leqslant \frac {1}{2 \pi} \int_ {| z - a | = r} \left| \frac {g (z)}{(z - a) ^ {n + 1}} \right| | d z | \leqslant \frac {M}{r ^ {n}} \quad (n = 0, \pm 1, \pm 2, \dots , 0 <   r <   R)
$$

$$
\mid c _ {- n} \mid \leqslant M r ^ {n} \rightarrow 0 \quad (\text {当} r \rightarrow 0, n = 1, 2, 3, \dots)
$$

即 $c_{n}=0(n=1,2,3,\cdots)$ ，从而 a 为 $g(z)$ 的可去奇点，补充定义可使 $g(z)$ 在 a 点解析。又因为 $f(z)=\frac{g(z)}{(z-a)^{k}}$ ，所以

(i) 当 $g(a) \neq 0$ 时, a 为 $f(z)$ 的 k 级极点.

(ii) 当 $g(a)=0, g'(a)=\cdots=g^{(l-1)}(a)=0, g^{(l)}(a)\neq0(1\leqslant l\leqslant k)$ 时，a 为 $f(z)$ 的 k-l 级极点.

（iii）当 $g(a)=g'(a)=\cdots=g^{(k)}(a)=0$ 时，a 为 $f(z)$ 的可去奇点（解析点）.

7. 考查函数

$$
f (z) = \sin \left(\frac {1}{\sin \frac {1}{z}}\right)
$$

的奇点类型.

解: 令 $w = \frac{1}{\sin \frac{1}{z}}$ ，即 $f(z) = \sin w$ ，由于 $\sin w$ 只有唯一的奇点即本性奇点 w =

## 第5章 解析函数的洛朗展式与孤立奇点

$\infty$ ，与之对应的是 $\sin \frac{1}{z}$ 的零点，即

$$
z = \frac {1}{k \pi} (k = \pm 1, \pm 2, \dots) \text {与} z = \infty
$$

于是它们都是 $f(z)$ 的本性奇点.

$z = 0$ 是 $f(z)$ 的本性奇点列 $\left\{\frac{1}{k\pi}\right\}$ 的极限点，是非孤立奇点.

8. 试证: 在扩充 z 平面上只有一个一阶极点的解析函数 $f(z)$ 必有如下形式:

$$
f (z) = \frac {a z + b}{c z + d}, a d - b c \neq 0.
$$

证明: 设 $z_{0}$ 为 $f(z)$ 在扩充复平面上仅有的一个一级极点.

(i) 当 $z_0 \neq \infty$ ，在 $z_0$ 的去心邻域内有

$$
f (z) = \frac {c _ {- 1}}{z - z _ {0}} + c _ {0} + c _ {1} (z - z _ {0}) + \dots \quad (c _ {- 1} \neq 0)\tag{①}
$$

令 $g(z) = f(z) - \frac{c_{-1}}{z - z_0}$ ，则 $g(z)$ 在扩充复平面除去 $z_0$ 外解析。又由式 ① 得在 $z_0$ 的去心邻域内

$$
g (z) = c _ {0} + c _ {1} \left(z - z _ {0}\right) + c _ {2} \left(z - z _ {0}\right) ^ {2} + \dots
$$

补充定义 $g(z_0) = c_0$ 可知 $g(z)$ 在 $z_0$ 的邻域内解析，所以 $g(z)$ 在扩充复平面上处处解析，等价地 $g(z)$ 在复平面内处处解析而且当 $z = \infty$ 时 $g(z)$ 也解析.

由 $g(z)$ 在无穷远点解析知 $\lim_{z\to \infty}g(z)$ 存在等于 $g(\infty)$ ，从而存在正数 $R$ 与 $M_{1}$ ，当 $|z| > R$ 时， $|g(z)| \leqslant M_{1}$ （在 $\infty$ 的邻域内有界）。又 $g(z)$ 在 $|z| \leqslant R$ 上解析， $|g(z)|$ 在 $|z| \leqslant R$ 上连续有界、即存在正数 $M_{2}$ ，使当 $|z| \leqslant R$ 时 $|g(z)| \leqslant M_{2}$ ，所以 $|g(z)|$ 在扩充复平面内是有界的： $|g(z)| \leqslant M = \max \{M_{1}, M_{2}\}$ ，故由所给的刘维尔定理得 $g(z) \equiv c$ 常数，等价地在扩充复平面上

$$
f (z) = g (z) + \frac {c _ {- 1}}{z - z _ {0}} = c + \frac {c _ {- 1}}{z - z _ {0}} = \frac {a z + b}{c z + d}
$$

其中 $a = c, b = c_{-1} - c_{z_0}, c = 1, d = -z_0, ad - bc = -c_{-1} \neq 0$ 

（ii）当 $z_0 = \infty$ 时， $f(z)$ 在复平面内处处解析且以 $\infty$ 为一级极点，于是在 $\infty$ 的去心邻域内

$$
f (z) = \dots + \frac {c _ {- 2}}{z ^ {2}} + \frac {c _ {- 1}}{z} + c _ {0} + c _ {1} z \quad (c _ {1} \neq 0)\tag{②}
$$

令 $g(z) = f(z) - c_{1}z$ ，则 $g(z)$ 在复平面内处处解析，且在 $\infty$ 的去心邻域内

$$
g (z) = \dots + \frac {c _ {- 2}}{z ^ {2}} + \frac {c _ {- 1}}{z} + c _ {0}
$$

补充定义 $g(\infty) = c_0$ 可知 $g(z)$ 在 $\infty$ 的邻域内解析，所以 $g(z)$ 在扩充复平面上处处解析，同上（i）可证： $g(z) = c$ （常数），故在扩充复平面上

$$
f (z) = g (z) + c _ {1} z = c + c _ {1} z = \frac {a z + b}{c z + d}
$$

## 第5章 解析函数的洛朗展式与孤立奇点

其中 $a = c_{1}, b = c, c = 0, d = 1, ad - bc = c_{1} \neq 0$ .

9.（含点 $\infty$ 的区域的柯西积分定理）设 $C$ 是一条周线，区域 $D$ 是 $C$ 的外部（含点 $\infty)$ ， $f(z)$ 在 $D$ 内解析且连续到 $C$ ；又设

$$
\lim _ {z \to \infty} f (z) = c _ {0} \neq \infty ,
$$

则

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {c ^ {-}} f (z) \mathrm{d} z = - c _ {- 1},
$$

这里 $c_{0}$ 及 $c_{-1}$ 是 $f(z)$ 在无穷远点去心邻域内的洛朗展式的系数. 试证之.

提示 设 $R$ 充分大, 使 $C$ 及其内部全含于圆周 $\Gamma: |z| = R$ 的内部 (图5-1). 其次, 证明

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma^ {-}} f (z) \mathrm{d} z = - c _ {- 1}.
$$

再应用复周线的柯西积分定理,就会得证.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/abb24c96a004a0867dfbe1e0aebffcbe24632a31f4a54a6b680c43cde222be23.jpg)



图5-1


证明: 因 $f(z)$ 在点 $\infty$ 解析, $\infty$ 就为可去奇点, 构造圆周 $\Gamma: |z| = R$ , 这里 R 充分大, 使 C 及其内部全含于 $\Gamma$ , 则得到点 $\infty$ 的去心邻域: $0 < R < |z| < +\infty$ , 则 $f(z)$ 在其内部可展成洛朗级数, 设为

$$
f (z) = c _ {0} + \frac {c _ {- 1}}{z} + \dots + \frac {c _ {- n}}{z ^ {n}} + \dots (c _ {0} \text {可为} 0)
$$

由定理5.2知 $c_{-1} = \frac{1}{2\pi\mathrm{i}}\int_{\Gamma}f(z)\mathrm{d}z$ 即 $-c_{-1} = \frac{1}{2\pi\mathrm{i}}\int_{\Gamma^{-}}f(z)\mathrm{d}z$ 

故由复周线的柯西积分定理可知 $\frac{1}{2\pi\mathrm{i}}\int_{C^{-}}f(z)\mathrm{d}z = -c_{-1}$ 

10.（含点 $\infty$ 的区域的栖西积分公式）假设条件同前题，则

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {c ^ {-}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = \left\{ \begin{array}{l l} f (z) - f (\infty), & z \in D, \\ 0 - f (\infty), & z \notin \overline {{D}}. \end{array} \right.
$$

这里 $C^{-}$ 表示的方向, 含点 $\infty$ 的区域 D 恰在一人沿它前进的左方.

提示 例如就定点 $z \in D$ 来说, 以 $z$ 为心作充分大圆周 $\Gamma_z$ , 使 $C$ 及其内部全含于 $\Gamma_z$ 内部 (如图5-2). $L = \Gamma_z + C^{-}$ 构成一复周线. 则应用有界区域的柯西积分式

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {L} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = f (z).
$$

再进一步由 $f(\xi)$ 在 $R < |\xi - z| < +\infty$ 内的洛朗展式可以证明

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = f (\infty).
$$

## 第5章 解析函数的洛朗展式与孤立奇点

$(R < |\xi - z| < +\infty)$ 就是以 $z$ 为中心的点 $\infty$ 的去心邻域.）

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/862f81c82c4c768188ffce499f544c6abf45d16991f19a529cb32703f34b0800.jpg)



图5-2


证明:1) 设 $z \in D$ , 以 $z$ 为心作充分大圆周 $\Gamma_z: |\xi - z| = R$ , 使 $C$ 及其内部全含于 $\Gamma_z$ 的内部则 $L = \Gamma_z + C^{-1}$ 构成一复围线, 则应用有界区域的柯西积分公式

$$
f (z) = \frac {1}{2 \pi \mathrm{i}} \int_ {L} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi\tag{①}
$$

$f(\xi)$ 在 $0 < R < |\xi - z| < +\infty$ 内的洛朗展式可设为

$$
f (\xi) = c _ {0} + \frac {c _ {- 1}}{\xi - z} + \dots + \frac {c _ {- n}}{(\xi - z) ^ {n}} + \dots (c _ {0} \text {可为} 0)
$$

由此可得

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z}} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma_ {z}} \frac {c _ {0}}{\xi - z} \mathrm{d} \xi = c _ {0} = f (\infty)\tag{②}
$$

由 ①, ② 即可推出要证的结果.

2) 设 $z \notin \overline{D}$ , 由 ①

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {L} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = 0\tag{③}
$$

由 ②③ 即可推出要证的结果.

11. 应用上题公式计算积分

$$
I = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 9 9} \frac {\mathrm{d} z}{(z - 2) (z - 4) (z - 6) \cdots (z - 9 8) (z - 1 0 0)}.
$$

注 第9、10两题中的区域D和边界C可代以更一般的形式:设D是扩充z平面上包含点 $\infty$ 的区域,其边界C由有限条互不包含且互不相交的周线 $C_{1},C_{2},\cdots,C_{m}$ 组成,即

$$
C = C _ {1} + C _ {2} + \dots + C _ {m}.
$$

证明:由于函数 $f(z)=\frac{1}{\prod_{k=1}^{49}(z-2k)}$ 在含点 $\infty$ 的无界闭域 $|z|\geqslant99$ 上解析且

$\lim_{z \to \infty} f(z) = 0 = f(\infty)$ , 于是应用上题计算积分

$$
I = - \frac {1}{2 \pi \mathrm{i}} \int_ {c ^ {-}} \frac {f (z)}{z - 1 0 0} \mathrm{d} z = - f (1 0 0) = \frac {- 1}{\prod_ {k = 1} ^ {4 9} (1 0 0 - 2 k)} = - \frac {1}{9 8 !}.
$$

12. 设解析函数 $f(z)$ 在扩充 $z$ 平面上只有孤立奇点, 则奇点的个数必为有限个. 试证之.

证明:先考察在充分大的圆周 $\Gamma:\left|z\right|=R$ 内,令除 $z=\infty$ 外, $f(z)$ 的一切有限奇

## 第5章 解析函数的洛朗展式与孤立奇点

点都全含于 $\Gamma$ 的内部, 此时, $f(z)$ 在 $\Gamma$ 内部的奇点个数只能有限, 否则无限多个奇点必有一聚点, 此时, 它当然为非孤立奇点, 矛盾. 故在 $C$ 上, 从而在 $C_{\infty}$ 上命题亦成立.

13. 求在扩充 z 平面上只有 n 个一阶极点的解析函数的一般形式.

证明:有两种可能情形

1) $f(z)$ 有 n 个一级极点，且都不为零，设为 $\alpha_{1}, \alpha_{2}, \cdots, \alpha_{n}$ ，此时 $\infty$ 为 $f(z)$ 的可去奇点。由定理 5.4(2) 写出 $f(z) = \frac{\varphi(z)}{(z - \alpha_{1})(z - \alpha_{2})\cdots(z - \alpha_{n})}$ ，其中 $\varphi(z)$ 在 z 平面上解析且不恒等于零，因为 $z = \infty$ 此时不是 $f(z)$ 的极点，故 $\varphi(z)$ 展式中，z 的最高次幂不能大于 n，即 $\varphi(z) = a_{0} + a_{1}z + \cdots + a_{n}z^{n}, \varphi(\alpha_{k}) \neq 0$ ，所以

$$
f (z) = \frac {a _ {0} + a _ {1} z + \cdots + a _ {n} z ^ {n}}{(z - \alpha_ {1}) (z - \alpha_ {2}) \cdots (z - \alpha_ {n})},
$$

其中 $\alpha_{k}$ 互异，且 $\alpha_{k}(k=0,1,\cdots,n)$ 至少有一个不为零.

2) $\infty$ 为 $f(z)$ 的一级极点，若 $\alpha_{k}(k=1,2,\cdots,n)$ 只有一个为 $\infty$ ，把其余 n-1 个依次排列为 $\alpha_{1},\alpha_{2},\cdots,\alpha_{n-1}$ ，利用定理 5.4'(2) 得

$$
f (z) = \frac {a _ {0} + a _ {1} z + \cdots + a _ {n} z ^ {n}}{(z - \alpha_ {1}) (z - \alpha_ {2}) \cdots \cdots (z - \alpha_ {n - 1})}
$$

其中 $a_{n} \neq 0$ ，且当 $i \neq j$ 时， $\alpha_{i} \neq \alpha_{j} (1 \leqslant i, j \leqslant n - 1)$ .

14. 设(1) C 是一条周线, $f(z)$ 在 C 的内部是亚纯的, 且连续到 C;

(2) $f(z)$ 沿C不为零，

则(试证)函数 $f(z)$ 在 C 的内部至多只有有限个零点和极点.

$$
I (C) = D
$$

1) 设在区域 D 中去掉所有的极点, 得一区域 $D_{1}$ , 由题设知, 在 $D_{1}$ 内 $f(z) \neq$ 

0. (反证法) 若 $f(z)$ 在 $D_{1}$ 内有无限多个零点, 亦即在 $D$ 内有无限多个零点, 那么我们不妨取出其中彼此不同的零点组成一个点列 $\{z_{n}\}$ , 它是有界的, 因而有一收敛子点到 $\{z_{n}\} \rightarrow z_{0}$ , 本题设 $z_{0}$ 只能在 $D_{1}$ 内, 又由唯一性定理, 在 $D_{1}$ 内 $f(z) \equiv 0$ , 矛盾, 于是 $f(z)$ 在 $D$ 内至多只有限个零点.

2) 考察 $\frac{1}{f(z)}$ . 满足题设条件, 由 1) 知 $\frac{1}{f(z)}$ 在 $D$ 内至多只有有限个零点, 从而 $f(z)$ 在 $D$ 内至多只有有限个极点.

15. 在施瓦茨引理的假设条件下, 如果原点是 $f(z)$ 的 $\lambda$ 阶零点, 求证

$$
\left| \frac {f ^ {\lambda} (0)}{\lambda !} \right| \leqslant 1.
$$

要想这里的等号成立，必需 $f(z) = \mathrm{e}^{\mathrm{i}\alpha}z^{\lambda}(\alpha$ 为实数， $|z| < 1)$ 

证明：由题设条件可设 $f(z)=c_{\lambda}z^{\lambda}+c_{\lambda+1}z^{\lambda+1}+\cdots$ 

$$
= z ^ {\lambda} \left(c _ {\lambda} + c _ {\lambda + 1} z + \dots\right) \quad \left(c _ {\lambda} = f ^ {(\lambda)} (0) / \lambda ! \neq 0\right)
$$

又令 $\varphi(z)=\left\{\begin{aligned}f(z)/z^{\lambda}&\quad z\neq0;\\ f^{(\lambda)}(0)/\lambda!&\quad z=0.\end{aligned}\right.$ 

再应用最大模原理.

## 第5章 解析函数的洛朗展式与孤立奇点

16. 若 $f(z)$ 在圆 $|z| < R$ 内解析, $f(0) = 0$ , $|f(z)| \leqslant M < +\infty$ , 则

(1) $|f(z)| \leqslant \frac{M}{R} |z|, |z| < R$ , 且有 $|f'(0)| \leqslant \frac{M}{R}$ ;

(2) 若在圆内有一点 $z(0 < |z| < R)$ 使

$$
\mid f (z) \mid = \frac {M}{R} \mid z \mid ,
$$

就有 $f(z) = \frac{M}{R}\mathrm{e}^{\mathrm{i}a}z$ （ $\alpha$ 为实数， $|z| <   R)$ 

注 (1) 当 $R = 1, M = 1$ 时, 本题就是我们前面证明过的施瓦茨引理, 故本题为其更一般的形式.

(2) 本题的结果也有如下一个简单改进: 我们保留本题的假设条件不变, 如是 z = 0 是 $f(z)$ 的 $\lambda$ 阶零点, 则

$$
| f (z) | \leqslant {\frac {M}{R}} | z | ^ {\lambda} (| z | <   R), \text {且有} \left| {\frac {f ^ {(\lambda)} (0)}{\lambda !}} \right| \leqslant {\frac {M}{R}}.
$$

如果这些关系中,有一个取等号,这只有

$$
f (z) = \frac {M}{R} \mathrm{e} ^ {\mathrm{i} a} z ^ {\lambda} (\alpha \text {为实数}, | z | <   R).
$$

(当 $\lambda = 1$ 时, 这些就是本题的结果.)

证明:令 z 是圆 $\left| z \right| < R$ 内任一点, r 满足 $\left| z \right| < r < R$ . 由最大模原理知 $\left| \varphi(z) \right|$ 

$|\leqslant |\varphi (\xi)|(|\xi | = r,|z| <   r <   R)$ ，即 $|\varphi (z)\leqslant \left|\frac{f(\xi)}{\xi}\right|\leqslant \frac{M}{r}.$ 

令 $r\to R$ ，则

$$
\mid \varphi (z) \mid = \left| \frac {f (z)}{z} \right| \leqslant \frac {M}{R},\tag{*}
$$

特别

$$
\mid \varphi (0) \mid = \mid f ^ {\prime} (0) \mid \leqslant M / R
$$

即

$$
\mid f (z) \mid^ {(*)} \leqslant \frac {M}{R} \mid z \mid \quad (\mid z \mid <   R).
$$

2) 若圆 $|z| < R$ 内有一点 $z_{1}$ , 使 $|f(z)| = \frac{M}{R} |z|, (0 < |z| < R)$ , 即 $|\varphi(z)| = \left|\frac{f(z)}{z}\right| = \frac{M}{R}$ , 这说明在式 (*) 中, 等号在圆 $|z| < R$ 内某一点达到. 由最大模原理知 $|\varphi(z)| = |c| = \frac{M}{R}$ , 所以 $f(z) = \frac{M}{R} e^{i\alpha} z (\alpha$ 为实数).

## 同步自测题及参考答案

## 同步自测题

1. 求出下列函数的奇点，并确定它们的类别（对于极点，要指出它们的级），对于无

## 第5章 解析函数的洛朗展式与孤立奇点

穷远点也要加以讨论.

$$
f (z) = \frac {z ^ {6} + 1}{z \left(z ^ {2} + 1\right) ^ {2}};
$$

(2) $f(z) = \frac{z^5}{(1 - z)^2}$ ; 

$$
f (z) = \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}};
$$

(4) $f(z) = \frac{\sin z - z}{z^3};$ 

(5) $f(z) = \frac{1}{1 + \mathrm{e}^z}$ ; 

$$
f (z) = \sec^ {2} z;
$$

(7) $f(z)=\frac{1}{\sin z-\sin a}$ (a为常数).

2. 试在原点去心邻域内把函数 $f(z) = \frac{\mathrm{e}^z}{z^5}$ 展开成洛朗级数.

3. 设 $f(z)$ 在 $z$ 平面上解析, 且当 $z \to \infty$ 时, $\frac{f(z)}{z} \to 1$ , 证明 $f(z)$ 必有一个零点.

4. 设 $0 < |a| < |b|$ , 把函数 $f(z) = \frac{1}{(z - a)(z - b)}$ 按下列要求展开

(1) $0 < |z - a| < |b - a|$ ; 

(2) $b < |z| < +\infty.$ 

5. 设函数 $f(z)$ 不恒为常数, 且在 $0 < |z - a| < R$ 内解析, 如果 $a$ 是 $f(z)$ 的零点的极限点, 试证 $a$ 必为 $f(z)$ 的本性奇点.

## 参考答案

1. 解: (1) 这是有理分式函数, 故分母的零点 0, -i 及 i 是这个函数的极点, 下面考查它们的级.

z=0 是分母的一级零点, 又非分子 $z^{6}+1$ 的零点, 数 z=0 为 $f(z)$ 的一级极点.

注意到 $z^6 + 1 = (z^2 + 1)(z^4 - z^2 + 1)$ ,

$$
\frac {z ^ {6} + 1}{z (z ^ {2} + 1) ^ {2}} = \frac {z ^ {4} - z ^ {2} + 1}{z (z - \mathrm{i}) [ z - (- \mathrm{i}) ]},
$$

可见 $z = \pm i$ 各是分母的一级零点，而不是分子的零点，因此都是 $f(z)$ 的一级极点.

再考查 $\infty$ ，因为

$$
\frac {z ^ {6} + 1}{z \left(z ^ {2} + 1\right) ^ {2}} = \frac {z ^ {6} \left(1 + \frac {1}{z ^ {6}}\right)}{z ^ {5} \left(1 + \frac {2}{z ^ {2}} + \frac {1}{z ^ {4}}\right)} = z \left(1 - \frac {2}{z ^ {2}} + \dots\right)
$$

其中， $\mu(z)=1-\frac{2}{z^{2}}\cdots$ 在点 $z=\infty$ 解析，且 $\mu(\infty)=1\neq0$ .

由定理 $5.4'$ 的 $(5.11)'$ 式, 可见 $z = \infty$ 是 $f(z)$ 的一级极点.

(2) 显然 z = 1 是 $f(z)$ 的二级极点, 下面考查点 $\infty$ , 由于

## 第5章 解析函数的洛朗展式与孤立奇点

$$
f (z) = z ^ {3} \cdot {\frac {z ^ {2}}{(1 - z) ^ {2}}} = z ^ {3} \left({\frac {z}{z - 1}}\right) ^ {2}, \text {其中}
$$

$$
w (z) = \left[ \frac {1}{1 - \frac {1}{z}} \right] ^ {2}
$$

在点 $z = \infty$ 解析，且 $\mu (\infty) = 1\neq 0$ ，可见 $z = \infty$ 是 $f(z)$ 的三级极点.

(3) $f(z)$ 只以 $z = 0$ 和 $z = \infty$ 为奇点，而 $f(z) = \frac{1}{z^2} +\frac{1}{z^3}$ 

就是 $f(z)$ 在 $0 < |z| < +\infty$ 内的洛朗展式.

在 $z = 0$ 的主部为 $\frac{1}{z^2} +\frac{1}{z^3}$ ，故 $z = 0$ 为 $f(z)$ 的三级极点，又在 $z = \infty$ 的主部为零，故 $z = \infty$ 为 $f(z)$ 的可去奇点.

由于 $f(z) = \frac{z + 1}{z^3},\frac{1}{f(z)} = z^2\left(1 - \frac{1}{z + 1}\right)$ 以 $z = \infty$ 为二级极点，故 $f(z)$ 以 $z = \infty$ 为二级零点.

(4) 求 $f(z)$ 的洛朗展式

$$
\begin{array}{r l} f (z) & = \frac {\sin z - z}{z ^ {3}} = \frac {1}{z ^ {3}} \left[ \sum_ {n = 0} ^ {\infty} \frac {(- 1) ^ {n} z ^ {2 n + 1}}{(2 n + 1) !} - z \right] \\ & = \frac {1}{z ^ {3}} \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n} z ^ {2 n + 1}}{(2 n + 1) !} \quad (0 <   | z | <   + \infty) \end{array}
$$

由此可见， $f(z)$ 在 $z = 0$ 的主要部分（负幂）为零；在 $z = \infty$ 的主要部分（正幂）有无限项，故 $z = 0$ 为 $f(z)$ 的可去奇点 $z = \infty$ 为 $f(z)$ 的本性奇点.

(5) 解 $1 + \mathrm{e}^{z} = 0$ 得 $\frac{1}{f(z)}$ 的零点

$$
z _ {k} = (2 k + 1) \pi \mathrm{i} \quad (k = 0, \pm 1, \dots)
$$

又因为 $(1 + \mathrm{e}^z)'|z = z_k = \mathrm{e}^z |z = z_k\neq 0$ ，故 $z_{k}$ 都是 $\frac{1}{f(z)}$ 的一级零点，由定理5.4(3)， $z_{k}$ 均为 $f(z)$ 的一级极点.

当 $k \to \infty$ 时, $z_{k} \to \infty$ , 故点 $\infty$ 是 $f(z)$ 的非孤立奇点, 即极点列 $\{z_{k}\}$ 的聚点. (6) 因 $\sec^2 z = \frac{1}{\cos^2 z}$ , 且 $\cos z$ 的零点为

$$
z _ {k} = \left(k + \frac {1}{2}\right) \pi (k = 0, \pm 1, \dots)
$$

$$
\left(\cos^ {2} z\right) ^ {\prime} \Big | _ {z = z _ {k}} = - 2 \sin z \cos z \Big | _ {z = z _ {k}} = 0
$$

$$
\begin{array}{r l} (\cos^ {2} z) ^ {\prime \prime} \Big | _ {z = z _ {k}} & = - (\sin 2 z) ^ {\prime} \Big | _ {z = z _ {k}} = - 2 \cos 2 z \Big | _ {z = z _ {k}} \\ & = - 2 \cos (2 k + 1) \pi = - 2 \cos \pi = 2 \neq 0 \end{array}
$$

故 $\cos^{2}z$ 以 $z_{k}=\left(k+\frac{1}{2}\right)\pi(k=0,\pm1,\cdots)$ 为二级零点，从而 $\sec^{2}z$ 就以 $z_{k}=\left(ki+\frac{1}{2}\right)\pi(k=0,\pm1,\cdots)$ 为二级极点. 又因当 $k\to\infty,\{z_{k}\}\to\infty$ , 故

## 第5章 解析函数的洛朗展式与孤立奇点

点 $\infty$ 为 $\sec^{2}z$ 的非孤立奇点，即极点列 $\{z_{k}\}$ 的聚点.

(7) 因为 $\sin z - \sin a$ 仅以 $k\pi + (-1)^{k}a (k = 0, \pm 1, \cdots)$ 为孤立零点，又因为

$$
\begin{array}{r l} (\sin z - \sin a) ^ {\prime} \Big | _ {z = k \pi + (- 1) ^ {k} a} & = \cos [ k \pi + (- 1) ^ {k} a ] \\ & = (- 1) ^ {k} \cos a, \end{array}
$$

$$
\begin{array}{r l} (\sin z - \sin a) ^ {\prime \prime} \Big | _ {z = k \pi + (- 1) ^ {k} a} & = - \sin [ k \pi + (- 1) ^ {k} a ] \\ & = - \sin \alpha , \end{array}
$$

所以，当 $\cos a \neq 0$ 时， $k\pi + (-1)^{k}a (k = 0, \pm 1, \cdots)$ 各为 $\frac{1}{\sin z - \sin a}$ 的一级极点；当 $\cos a = 0$ 时，必然 $\sin a \neq 0$ ，因而 $k\pi + (-1)^{k}a (k = 0, \pm 1, \cdots)$ 各为 $\frac{1}{\sin z - \cos a}$ 的二级极点.

又因极点列 $\{k\pi + (-1)^k a\} \to \infty (k \to \infty)$ ，故点 $\infty$ 为非孤立奇点.

2. 解:(间接法)

$$
\begin{array}{l} f (z) = \frac {1}{z ^ {5}} \cdot \mathrm{e} ^ {z} = \frac {1}{z ^ {5}} \sum_ {n = 0} ^ {\infty} \frac {z ^ {n}}{n !} \\ = \frac {1}{z ^ {5}} + \frac {1}{z ^ {4}} + \frac {1}{2 !} \frac {1}{z ^ {3}} + \frac {1}{3 !} \frac {1}{z ^ {2}} + \frac {1}{4 !} \frac {1}{z} + \frac {1}{5 !} + \frac {1}{6 !} z + \dots . \\ (0 <   | z | <   + \infty) \end{array}
$$

(直接法)

作圆周 $\Gamma: |z| = \rho, 0 < \rho < +\infty$ ，依洛朗系数公式，则

$$
\begin{array}{r l} c _ {n} & = \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma} \frac {f (\xi)}{\xi^ {n + 1}} \mathrm{d} \xi = \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma} \frac {\mathrm{e} ^ {\xi}}{\xi^ {n + 6}} \mathrm{d} \xi \\ & = \left. \frac {1}{(n + 5) !} \mathrm{e} ^ {\xi} \right| _ {\xi = 0} = \frac {1}{(n + 5) !} (n \geqslant 0), \end{array}
$$

$$
c _ {- n} = \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma} \frac {\mathrm{e} ^ {\xi}}{\xi^ {- n + 1}} \mathrm{d} \xi = \frac {1}{(- n + 5) !} (n = 1, 2, 3, 4, 5).
$$

3. 证明:由题设可知 $f(z)$ 必为一整函数, 即 $f(z)$ 只以 $z = \infty$ 为孤立奇点. 于是可设

$$
f (z) = c _ {0} + c _ {1} z + c _ {2} z ^ {2} + \dots + c _ {n} z ^ {n} + \dots \quad (0 \leqslant | z | <   + \infty)
$$

又由题设

$$
\lim _ {z \rightarrow \infty} \frac {f (z)}{z} = 1\tag{①}
$$

可见 $z = \infty$ 为 $\frac{f(z)}{z}$ 的可去奇点，从而 $z = \infty$ 为 $f(z)$ 的一级极点，故必

$$
f (z) = c _ {0} + c _ {1} z\tag{②}
$$

② 代入 ① 后, 必 $c_{1} = 1$ , 故必 $f(z) = c_{0} + z$ , 即 $f(z)$ 必有 (且只有) 一个零点.

## 第5章 解析函数的洛朗展式与孤立奇点

4. 解: (1) $f(z)=\frac{1}{(z-a)(z-b)}$ 在 $0<|z-a|<|b-a|$ 内展开, 得

$$
\begin{array}{r l} f (z) & = \frac {1}{(z - a) (z - b)} = \frac {1}{a - b} \left(\frac {1}{z - a} - \frac {1}{z - b}\right) \\ & = \frac {1}{a - b} \left(\frac {1}{z - a} - \frac {1}{z - a + (a - b)}\right) \\ & = \frac {1}{a - b} \left(\frac {1}{z - a} - \frac {1}{(b - a) \left(1 - \frac {z - a}{b - a}\right)}\right) \\ & = \frac {1}{a - b} \cdot \frac {1}{z - a} + \frac {1}{a - b} \sum_ {n = 0} ^ {\infty} \frac {(z - a) ^ {n}}{(b - a) ^ {n + 1}}. \end{array}
$$

(2) $f(z)$ 在 $|b| < |z| < +\infty$ 内展开，得

$$
\begin{array}{r l} f (z) & = \frac {1}{(z - a) (z - b)} = \frac {1}{a - b} \left(\frac {1}{z - a} - \frac {1}{z - b}\right) \\ & = \frac {1}{a - b} \cdot \frac {1}{z} \left(\frac {1}{1 - \frac {a}{z}} - \frac {1}{1 - \frac {b}{z}}\right) \\ & = \frac {1}{a - b} \cdot \frac {1}{z} \left[ \sum_ {n = 0} ^ {\infty} \left(\frac {a}{z}\right) ^ {n} - \left(\frac {b}{z}\right) ^ {n} \right] \\ & = \frac {1}{a - b} \sum_ {n = 0} ^ {\infty} \left(\frac {a ^ {n} - b ^ {n}}{z ^ {n + 1}}\right). \end{array}
$$

5. 证明: 首先证明 $a$ 为 $f(z)$ 的奇点, 我们用反证法. 设 $a$ 不是 $f(z)$ 的奇点, 而 $a$ 又为 $f(z)$ 零点的极限点, 则 $a$ 为 $f(z)$ 的非孤立零点, 必存在一个圆域 $|z - a| < \rho < R$ , 使 $f(z) \equiv 0$ . 由唯一性定理, 在 $|z - a| < R$ 内, $f(z) \equiv 0$ 与题设矛盾, 故 $a$ 为 $f(z)$ 的孤立奇点.

其次证明 a 为 $f(z)$ 的本性奇点.

因为 $f(z)$ 在 $0 < |z - a| < R$ 内解析，且以 $a$ 为孤立奇点，故 $f(z)$ 在 $0 < |z - a| < R$ 内可展开成级数

$$
f (z) = \dots + \frac {c _ {- m}}{(z - z _ {0}) ^ {m}} + \dots + \frac {c _ {1}}{z - z _ {0}} + c _ {0} + c _ {1} (z - z _ {0}) + c _ {2} (z - z _ {0}) ^ {2} +
$$

显然, ① 上式不可能无负幂项, 否则 $z = a$ 为可去奇点或解析点, 即 $f(z) \equiv$ 常数, 这与题设矛盾.

② 上式不可能有有限个负幂项, 否则 $z = a$ 为 $f(z)$ 的极点, $\lim_{z \to a} f(z) = \infty$ , 即对任意一个 $M > 0$ , 当 $0 < |z - a| < r < R$ 时, $|f(z)| > M$ , 这与 $a$ 为 $f(z)$ 零点的极限点矛盾, 故 $z = a$ 为本性奇点.

## 第6章 留数理论及应用

# 本章知识结构及内容小结

【本章知识结构】

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/4d6995ffaf63a34f6e68fb5a32b8f8b7ff1558342fa4c98cbea5181c01ccb844.jpg)


## 第6章 留数理论及其应用

## 【本章内容小结】

## 1. 留数

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>留数的定义及留数定理</td><td>定义6.1 设函数<eq>f(z)</eq>以有限点<eq>a</eq>为孤立奇点,即<eq>f(z)</eq>在点<eq>a</eq>的某去心邻域<eq>0&lt;|z-a|&lt;R</eq>内解析,则称积分<eq>\frac{1}{2\pi\mathrm{i}}\int_{\Gamma}f(z)\mathrm{d}z(\Gamma:|z-a|= \rho,0&lt;\rho&lt;R)</eq>为<eq>f(z)</eq>在点<eq>a</eq>的留数,记为<eq>\operatorname{Res}f(z)</eq>.由柯西积分定理可知,当<eq>0&lt;\rho&lt;R</eq>,留数的值与<eq>\rho</eq>无关,利用洛朗系数公式有<eq>\frac{1}{2\pi\mathrm{i}}\int_{\Gamma}f(z)\mathrm{d}z=c_{-1}</eq>,即<eq>\operatorname{Res}f(z)=c_{-1}</eq>.这里<eq>c_{-1}</eq>是<eq>f(z)</eq>在<eq>z=a</eq>处的洛朗展式中<eq>\frac{1}{z-a}</eq>这一项的系数.定理6.1(柯西留数定理)<eq>f(z)</eq>在周线或复周线<eq>C</eq>所范围的区域<eq>D</eq>内,除<eq>a_1,a_2,\cdots,a_n</eq>外解析,在闭域<eq>\overline{D}=D+C</eq>上除<eq>a_1,a_2,\cdots,a_n</eq>外连续,则<eq>\int_{C}f(z)\mathrm{d}z=2\pi\mathrm{i}\sum_{k=1}^{n}\operatorname{Res}f(z)</eq></td><td>I.当有限奇点<eq>a</eq>为可去奇点时<eq>\Rightarrow\operatorname{Res}f(z)=0</eq>。II.柯西留数定理把计算周线积分的整体问题,化为计算各孤立奇点处留数的局部问题.</td></tr><tr><td>留数的求法</td><td>定理6.2 设<eq>a</eq>为<eq>f(z)</eq>的<eq>n</eq>阶级点<eq>f(z)=\frac{\varphi(z)}{(z-a)^n}</eq>,其中<eq>\varphi(z)</eq>在点<eq>a</eq>解析,<eq>\varphi(a)\neq 0</eq>,则<eq>\operatorname{Res}f(z)=\frac{\varphi^{n-1}(a)}{(n-1)!}</eq>这里符号<eq>\varphi^{(0)}(a)</eq>代表<eq>\varphi(a)</eq>,且有<eq>\varphi^{n-1}(a)=\lim_{z\to a}\varphi^{n-1}(z)</eq>.推论6.3 设<eq>a</eq>为<eq>f(z)</eq>的一阶极点,<eq>\varphi(z)=(z-a)f(z)</eq>.则<eq>\operatorname{Res}f(z)=\varphi(a)</eq>.推论6.4 设<eq>a</eq>为<eq>f(z)</eq>的二阶极点,<eq>\varphi(z)=(z-a)^2f(z)</eq>,则<eq>\operatorname{Res}f(z)=\varphi&#x27;(a)</eq>.</td><td></td></tr></table>

## 第6章 留数理论及其应用

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>留数的求法</td><td>定理6.5 设<eq>a</eq>为<eq>f(z)=\frac{\varphi(z)}{\psi(z)}</eq>的一阶极点(只要<eq>\varphi(z)</eq>及<eq>\psi(z)</eq>在点<eq>a</eq>解析,且<eq>\varphi(a)\neq0</eq>,<eq>\psi(a)=0,\psi&#x27;(a)\neq0</eq>),则<eq>\operatorname{Res}_{z=a}f(z)=\frac{\varphi(a)}{\psi&#x27;(a)}</eq>.</td><td></td></tr><tr><td>函数在无穷远点的留数</td><td>定义6.2 设<eq>\infty</eq>为函数<eq>f(z)</eq>的一个孤立奇点,即<eq>f(z)</eq>在去心邻域<eq>N-\{\infty\}:0\leqslant r&lt;|z|&lt;+\infty</eq>内解析,则称<eq>\frac{1}{2\pi\mathrm{i}}\int_{\Gamma^{-}}f(z)\mathrm{d}z(\Gamma:|z|=\rho&gt;r)</eq>为<eq>f(z)</eq>在点<eq>\infty</eq>的留数,记为<eq>\operatorname{Res}_{z=\infty}f(z)</eq>.这里<eq>\Gamma^{-}</eq>是指顺时针方向.定理6.6 如果函数<eq>f(z)</eq>在扩充<eq>z</eq>平面上只有有限个孤立奇点(包括无穷远点),设为<eq>a_1,a_2,\cdots,a_n,\infty</eq>,则<eq>f(z)</eq>在各点的留数总和为零.</td><td>I.由定义6.2知,若<eq>\infty</eq>为<eq>f(z)</eq>的孤立奇点<eq>\Rightarrow \operatorname{Res}_{z=\infty}f(z)=-c_{-1}</eq>其中,<eq>c_{-1}</eq>为函数<eq>f(z)</eq>在<eq>\infty</eq>去心邻域内洛朗展式中<eq>\frac{1}{z}</eq>这一项的系数.II.虽然在<eq>f(z)</eq>的有限可去奇点<eq>a</eq>处,必有<eq>\operatorname{Res}_{z=a}f(z)=0</eq>,但是,如果点<eq>\infty</eq>为<eq>f(z)</eq>的可去奇点(或解析点),则<eq>\operatorname{Res}_{z=\infty}f(z)</eq>不一定为零.III.计算留数<eq>\operatorname{Res}_{z=\infty}f(z)</eq>的另一个公式<eq>\operatorname{Res}_{z=\infty}f(z)=-\operatorname{Res}_{t=0}\left[f\left(\frac{1}{t}\right)\frac{1}{t^2}\right]</eq></td></tr></table>

## 2. 用留数定理计算实积分

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td><eq>\int_{0}^{2\pi}R(\cos \theta, \sin \theta) d\theta</eq>型积分</td><td>这里<eq>R(\cos \theta, \sin \theta)</eq>表示<eq>\cos \theta, \sin \theta</eq>的有理函数,并且在<eq>[0, 2\pi]</eq>上连续,若命<eq>z = e^{i\theta}</eq>,则<eq>\cos \theta = \frac{z + z^{-1}}{2}, \sin \theta = \frac{z - z^{-1}}{2i}, d\theta = \frac{dz}{iz}</eq>.当<eq>\theta</eq>经历变程<eq>[0, 2\pi]</eq>时,<eq>z</eq>沿圆周<eq>|z| = 1</eq>的正方向绕行一周,因此有<eq>\int_{0}^{2\pi}R(\cos \theta, \sin \theta) d\theta = \int_{|z|=1} R\left(\frac{z + z^{-1}}{2}, \frac{z - z^{-1}}{2i}\right) \frac{dz}{iz}</eq>右端是<eq>z</eq>的有理函数的周线积分,并且积分路径上无奇点,应用留数定理就可求得其值.</td><td>I.这里关键一步是引进变换<eq>z = e^{i\theta}</eq>,至于被积函数<eq>R(\cos \theta, \sin \theta)</eq>在<eq>[0, 2\pi]</eq>上的连续性可不必先检验,只要看变换后的被积函数在<eq>|z| = 1</eq>上是否有奇点.</td></tr></table>

## 第6章 留数理论及其应用

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td><eq>\int_{-\infty}^{+\infty}\frac{P(x)}{Q(x)}dx</eq>型积分</td><td>引理6.1 设<eq>f(z)</eq>沿圆弧<eq>S_R: z=Re^{i\theta}(\theta_1 \leqslant \theta \leqslant \theta_2, R</eq>充分大)上连续,且<eq>\lim_{R \to +\infty}zf(z)=\lambda</eq>于<eq>S_R</eq>上一致成立.(即与<eq>\theta_1 \leqslant \theta \leqslant \theta_2</eq>中的<eq>\theta</eq>无关)则<eq>\lim_{R \to +\infty}\int_{S_R}f(z)dz=i(\theta_2 - \theta_1)\lambda</eq>定理6.7 设<eq>f(z)=\frac{P(z)}{Q(z)}</eq>为有理分式,其中<eq>P(z)=c_0z^m+c_1z^{m-1}+\cdots+c_m\quad(c_0 \ne 0)</eq>与<eq>Q(z)=b_0z^n+b_1z^{n-1}+\cdots+b_n\quad(b_0 \ne 0)</eq>与互质多项式,且符合条件:(1)<eq>n-m \geqslant 2</eq>;(2)在实轴上<eq>Q(z) \ne 0</eq>,于是有<eq>\int_{-\infty}^{+\infty}f(x)dx=2\pi i\sum_{Ima_k&gt;0}Resf(z).</eq></td><td></td></tr><tr><td><eq>\int_{-\infty}^{+\infty}\frac{P(x)}{Q(x)}e^{imx}dx</eq>型积分</td><td>引理6.2(若尔当引理)设函数<eq>g(z)</eq>沿半圆周<eq>\Gamma_R: z=Re^{i\theta}(0 \leqslant \theta \leqslant \pi, R</eq>充分大)上连续,且<eq>\lim_{R \to +\infty}g(z)=0</eq>在<eq>\Gamma_R</eq>上一致成立,则<eq>\lim_{R \to +\infty}\int_{\Gamma_R}g(z)e^{imz}dz=0</eq>(<eq>m&gt;0</eq>).定理6.8 设<eq>g(z)=\frac{P(z)}{Q(z)}</eq>,其中<eq>P(z)</eq>及<eq>Q(z)</eq>是互质多项式,且符合条件:(1)<eq>Q(z)</eq>的次数比<eq>P(z)</eq>的次数高;(2)在实轴上<eq>Q(z) \ne 0</eq>;(3)<eq>m&gt;0</eq>.则有<eq>\int_{-\infty}^{+\infty}g(x)e^{imx}dx=2\pi i\sum_{Ima_k&gt;0}Res[g(z)e^{imz}].</eq></td><td></td></tr><tr><td>积分路径上有奇点的积分</td><td>引理6.3 设<eq>f(z)</eq>沿圆弧<eq>S_r: z-a=re^{i\theta}(\theta_1 \leqslant \theta \leqslant \theta_2, r</eq>充分小)上连续,且<eq>\lim_{r \to 0}(z-a)f(z)=\lambda</eq>于<eq>S_r</eq>上一致成立,则有<eq>\lim_{r \to 0}\int_{S_r}f(z)dz=i(\theta_2 - \theta_1)\lambda</eq></td><td></td></tr></table>

## 第6章 留数理论及其应用

## 3. 辐角原理及其应用

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>对数留数</td><td><eq>\frac{1}{2\pi\mathrm{i}}\int_{C}\frac{f&#x27;(z)}{f(z)}\mathrm{d}z</eq>称为<eq>f(z)</eq>的对数留数.引理6.4(1)设<eq>a</eq>为<eq>f(z)</eq>的<eq>n</eq>阶零点,则<eq>a</eq>必为函数<eq>\frac{f&#x27;(z)}{f(z)}</eq>的一阶极点,并且<eq>\operatorname{Res}_{z=a}\left[\frac{f&#x27;(z)}{f(z)}\right]=n</eq>;(2)设<eq>b</eq>为<eq>f(z)</eq>的<eq>m</eq>阶极点,则<eq>b</eq>必为函数<eq>\frac{f&#x27;(z)}{f(z)}</eq>的一阶极点,且<eq>\operatorname{Res}_{z=b}\left[\frac{f&#x27;(z)}{f(z)}\right]=-m</eq>.定理6.9设<eq>C</eq>是一条周线,<eq>f(z)</eq>符合条件:(1)<eq>f(z)</eq>在<eq>C</eq>的内部是亚纯的;(2)<eq>f(z)</eq>在<eq>C</eq>上解析且不为零.则<eq>\frac{1}{2\pi\mathrm{i}}\int_{C}\frac{f&#x27;(z)}{f(z)}\mathrm{d}z=N(f,C)-P(f,C)</eq>其中<eq>N(f,C)</eq>与<eq>P(f,C)</eq>分别表示<eq>f(z)</eq>在<eq>C</eq>内部的零点与极点的个数(一个<eq>n</eq>阶零点算作<eq>n</eq>个零点,而一个<eq>m</eq>阶极点算作<eq>m</eq>个极点).</td><td></td></tr><tr><td>辐角原理</td><td>在定理6.9的条件下,<eq>f(z)</eq>在周线<eq>C</eq>内部的零点个数与极点个数之差,等于当<eq>z</eq>沿<eq>C</eq>之正向绕行一周后<eq>\arg f(z)</eq>的改变量<eq>\Delta c\arg f(z)</eq>除以<eq>2\pi</eq>,即<eq>N(f,C)-P(f,C)=\frac{\Delta c\arg f(z)}{2\pi}</eq>.特别说来,如<eq>f(z)</eq>在周线<eq>C</eq>上及<eq>C</eq>之内部均解析,且<eq>f(z)</eq>在<eq>C</eq>上不为零,则<eq>N(f,C)=\frac{\Delta c\arg f(z)}{2\pi}</eq>.</td><td>若将定理6.9的条件(2)减弱为:“<eq>f(z)</eq>连续到边界<eq>C</eq>,且沿<eq>Cf(z)\neq0</eq>”,则辐角原理仍成立.</td></tr><tr><td>儒歇定理</td><td>定理6.10(儒歇定理)设<eq>C</eq>是一条周线,函数<eq>f(z)</eq>及<eq>\varphi(z)</eq>满足条件:(1)它们在<eq>C</eq>的内部均解析,且连续到<eq>C</eq>;(2)在<eq>C</eq>上,<eq>|f(z)|&gt;|\varphi(z)|</eq>.则函数<eq>f(z)</eq>与<eq>f(z)+\varphi(z)</eq>在<eq>C</eq>的内部有同样多的零点,即<eq>N(f+\varphi,C)=N(f,C)</eq></td><td></td></tr></table>

## 第6章 留数理论及其应用

## 5. 重点、难点与考点

<table><tr><td>重点</td><td>留数的求法,用留数计算实积分,辐角原理,儒歇定理.</td></tr><tr><td>难点</td><td>留数的求法,辐角原理.</td></tr><tr><td>考点</td><td>留数的求法,儒歇定理,辐角原理,留数计算实积分.</td></tr></table>

## 经典例题解析

基本题型 I: 留数的计算

例 1 计算下列函数 $f(z)$ 在其孤立奇点(包括无穷远点)处的留数.

(1) $f(z) = \frac{\mathrm{e}^z - 1}{z^5}$ ; 

(2) $f(z) = \frac{1}{\sin\frac{1}{z}}.$ 

【思路探索】计算函数的孤立奇点的留数,主要是先分清孤立奇点的类型,灵活运用留数的计算公式及结论.特别当无穷远点也为孤立奇点时,注意其计算方法的多样性,针对不同题目,选择恰当方法.

解:(1)由于z=0分别是分子 $e^{z}-1$ 的一阶零点,分母 $z^{5}$ 的五阶零点,所以z=0是 $f(z)$ 的4阶极点.

在 $0 < |z| < +\infty$ 内将 $f(z)$ 展成洛朗级数

$$
\begin{array}{r l} \frac {\mathrm{e} ^ {z} - 1}{z ^ {5}} & = \frac {1}{z ^ {5}} \left(1 + z + \frac {z ^ {2}}{2 !} + \frac {z ^ {3}}{3 !} + \dots - 1\right) \\ & = \frac {1}{z ^ {4}} + \frac {1}{2 ! z ^ {3}} + \frac {1}{3 ! z ^ {2}} + \frac {1}{4 ! z} + \frac {1}{5 !} + \dots \end{array}
$$

由此得 $\operatorname{Res}_{z=0}f(z)=\frac{1}{4!}=\frac{1}{24}.$ 

同时 $z = \infty$ 为函数的孤立奇点，从而 $\operatorname{Res}_z f(z) = -\frac{1}{24}$ .

(2) 函数 $f(z)=\frac{1}{\sin\frac{1}{z}}$ 的奇点: $0,\infty,\frac{1}{k\pi}(k=\pm1,\pm2,\cdots)$ . 显然 0 为非孤立奇点, $\frac{1}{k\pi}$ 为 $\sin\frac{1}{z}$ 的一阶零点, 所以 $\frac{1}{k\pi}$ 为 $\frac{1}{\sin\frac{1}{z}}$ 的一阶极点, 从而 $\mathrm{Res}_{z=\frac{1}{k\pi}}f(z)=\left.\frac{1}{\left(\sin\frac{1}{z}\right)^{\prime}}\right|_{z=\frac{1}{k\pi}}=\frac{(-1)^{k+1}}{k^{2}\pi^{2}},k=\pm1,\pm2,\cdots.$ 

由公式 $\operatorname{Res}_{z = \infty}f(z) = -\operatorname{Res}_{t = 0}\left[\frac{1}{t^2} f\left(\frac{1}{t}\right)\right]$ $= -\operatorname{Res}_{t = 0}\frac{1}{t^2\sin t},$ 

易知 $t = 0$ 为 $\frac{1}{t^2\sin t}$ 的三阶极点，

$$
\begin{array}{l}\text {以Res} _ {z = \infty} f (z) = - \underset {t = 0} {\operatorname{Res}} \left(\frac {1}{t ^ {2} \sin t}\right)\\= - \frac {1}{2} \lim _ {t \rightarrow 0} \left(\frac {1}{t ^ {2} \sin t} \cdot t ^ {3}\right) ^ {\prime \prime}\\= - \frac {1}{2} \lim _ {t \rightarrow 0} \frac {t \sin^ {2} t + 2 \cos t (\sin t - t \cos t)}{\sin^ {3} t}\\= - \frac {1}{6}.\end{array}
$$

基本题型Ⅱ：用留数计算复积分

例2 用留数计算下列各复积分：

(1) $\int_{C:|z|=1} \frac{\tan \pi z}{z^3} dz$ ; 

(2) $\int_{C:|z|=\frac{5}{2}}\frac{1}{(z-3)(z^{5}-1)}dz;$ 

(3) $\int_{C} \frac{\cos z}{z^3 (z - 1)} \, \mathrm{d}z.$ 

其中 C 为 z 平面上任意一条不经过 z = 0, z = 1 的简单闭曲线.

【思路探索】利用留数计算复积分,一般先要求出被积函数在积分路径内部的孤立奇点,判定类型,计算出留数,然后应用留数定理便可得到所求的积分值.

解:(1) 在 $\left| z \right| < 1$ 内, 函数 $f(z) = \frac{\tan \pi z}{z^{3}}$ 有一阶极点 $\frac{1}{2}$ , $-\frac{1}{2}$ 及三阶极点 0.

$$
\begin{array}{l}\underset {z = \frac {1}{2}} {\operatorname{Res}} f (z) = \lim _ {z \rightarrow \frac {1}{2}} \left(z - \frac {1}{2}\right) \frac {\tan \pi z}{z ^ {3}}\\= - \frac {8}{\pi} \lim _ {z \rightarrow \frac {1}{2}} \frac {\pi \left(z - \frac {1}{2}\right)}{\sin \left(\pi z - \frac {1}{2} \pi\right)} = - \frac {8}{\pi}.\end{array}
$$

同理

$$
\begin{array}{l}\underset {z = - \frac {1}{2}} {\operatorname{Res}} f (z) = \lim _ {z \rightarrow - \frac {1}{2}} \left(z + \frac {1}{2}\right) \frac {\tan \pi z}{z ^ {3}}\\= \frac {8}{\pi} \lim _ {z \rightarrow - \frac {1}{2}} \frac {\pi \left(z + \frac {1}{2}\right)}{\sin \left(\pi z - \frac {1}{2} \pi\right)} = \frac {8}{\pi}.\end{array}
$$

而 $\frac{\tan\pi z}{z^3}$ 在 $0 < |z| < 1$ 内的洛朗展式为

$$
\frac {\tan \pi z}{z ^ {3}} = \frac {1}{z ^ {3}} \left(z + \frac {1}{3} z ^ {3} + \frac {2}{1 5} z ^ {5} + \dots\right),
$$

故 $\operatorname{Res}_{z=0}f(z)=0.$ 

从而

$$
\begin{array}{l} \int_ {C: | z | = 1} \frac {\tan \pi z}{z ^ {3}} \mathrm{d} z \\ = 2 \pi \mathrm{i} \left[ \operatorname{Res} f (z) + \operatorname{Res} f (z) + \operatorname{Res} f (z) \right] \\ = 2 \pi \mathrm{i} \left(\frac {8}{\pi} - \frac {8}{\pi} + 0\right) = 0. \end{array}
$$

(2) 在 $|z| < \frac{5}{2}$ 内函数 $f(z) = \frac{1}{(z - 3)(z^5 - 1)}$ 奇点只有使 $z^5 - 1 = 0$ 的 5个根 $z_k (k = 0, 1, 2, 3, 4)$ , 由留数定理, 有

$$
\int_ {C: | z | = \frac {5}{2}} \frac {\mathrm{d} z}{(z - 3) (z ^ {5} - 1)} = 2 \pi \mathrm{i} \sum_ {k = 0} ^ {4} \operatorname{Res} f (z).
$$

但是计算五个留数的工作量很大,由于在扩充复平面上一共有7个奇点,即除 $z_{k}(k=0,1,2,3,4)$ 外还有3和 $\infty$ ,故知

$$
\sum_ {k = 0} ^ {4} \operatorname{Res} f (z) = - \left[ \operatorname{Res} f (z) + \operatorname{Res} f (z) \right]
$$

而 $z = 3$ 为 $f(z)$ 的一阶极点，且

$$
\underset {z = 3} {\operatorname{Res}} f (z) = \lim _ {z \rightarrow 3} (z - 3) \cdot \frac {1}{(z - 3) (z ^ {5} - 1)} = \frac {1}{2 4 2}.
$$

利用 $f(z)$ 在 $3 < |z| < +\infty$ 内的洛朗展式

$$
\begin{array}{r l} f (z) & = \frac {1}{(z - 3) (z ^ {5} - 1)} \\ & = \frac {1}{z \left(1 - \frac {3}{z}\right) \cdot z ^ {5} \left(1 - \frac {1}{z ^ {5}}\right)} \\ & = \frac {1}{z ^ {6}} \cdot \left(1 + \frac {3}{z} + \frac {9}{z ^ {2}} + \dots\right) \left(1 + \frac {1}{z ^ {5}} + \frac {1}{z ^ {1 0}} + \dots\right) \end{array}
$$

知 $\operatorname{Res} f(z) = 0$ ，故

$$
\int_ {C: | z | = \frac {5}{2}} \frac {\mathrm{d} z}{(z - 3) (z ^ {5} - 1)} = - 2 \pi \mathrm{i} \left(\frac {1}{2 4 2} + 0\right) = - \frac {\pi \mathrm{i}}{1 2 1}
$$

(3) 函数 $f(z) = \frac{\cos z}{z^3 (z - 1)}$ 在 $C$ 内的奇点个数, 因 $C$ 的不同情况而异, 设 $0 < |z| < 1$ , 在圆环内展开 $f(z)$ 为洛朗级数

$$
\begin{array}{r l} f (z) & = \frac {\cos z}{z ^ {3} (z - 1)} \\ & = - \frac {1}{z ^ {3}} (1 + z + z ^ {2} + \dots) \left(1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} - \dots\right) \\ & = - (z ^ {- 3} + z ^ {- 2} + z ^ {- 1} + \dots) \left(1 - \frac {z ^ {2}}{2 !} + \frac {z ^ {4}}{4 !} - \dots\right), \end{array}
$$

## 第6章 留数理论及其应用

因此，若 $z = 0$ 为 $f(z)$ 的奇点，则 $\operatorname{Res}_{z=0} f(z) = C_{-1} = -\frac{1}{2}$ .

又若 $z = 1$ 在 $C$ 内部，则就是 $f(z)$ 的1阶极点，因此

$\underset {z = 1}{\operatorname{Res}}f(z) = \lim_{z\to 1}(z - 1)\frac{\cos z}{z^3(z - 1)} = \cos 1.$ 

分以下情况讨论：

1) 若 C 内不含 z = 0, z = 1，则原积分 = 0;

2) 若 C 内只含 z = 0，不含 z = 1，则原积分 = -πi；

3) 若 C 内不含 z = 0，只含 z = 1，则原积分 = $2\pi \cos 1$ ;

4) 若 C 内部含 z = 0 与 z = 1，则原积分 $= 2\pi i \left( \cos 1 - \frac{1}{2} \right)$ .

基本题型 Ⅲ: 用留数计算实积分

例 3 计算下列各实积分:

(1) $I = \int_{0}^{2\pi}\sin^{2n}x\mathrm{d}x (n \text{为自然数})$ ; 

(2) $I = \int_{0}^{+\infty}\frac{x\sin mx}{(x^{2} + a^{2})^{2}}\mathrm{d}x (m > 0,a > 0).$ 

【思路探索】用留数理论来计算某些实的定积分或广义积分,其要点是弄清各种实积分的类型,代入相应公式进行计算即可.

解:(1) 由于 $\sin^{2n}x=\left[\frac{1}{2\mathrm{i}}(\mathrm{e}^{\mathrm{i}x}-\mathrm{e}^{-\mathrm{i}x})\right]^{2n}$ $=(-1)^{n}2^{-2n}\mathrm{e}^{\mathrm{i}2nx}(1-\mathrm{e}^{-2\mathrm{i}x})^{2n}$ 

及 $\int_0^{2\pi}\sin^{2n}x\mathrm{d}x = 2\int_0^\pi \sin^{2n}x\mathrm{d}x,$ 

故令 $\mathrm{e}^{\mathrm{i}2x} = z$ ，则 $|\mathrm{e}^{2\mathrm{i}x}| = |z| = 1,2\mathrm{i}\mathrm{e}^{2\mathrm{i}x}\mathrm{d}x = \mathrm{d}z,\mathrm{d}x = -\frac{\mathrm{d}z}{2\mathrm{i}z},$ 

所以 $I = \int_{0}^{2\pi}\sin^{2n}x\mathrm{d}x$ $= 2\int_0^\pi \sin^{2n}x\mathrm{d}x$ $= \frac{(-1)^n}{2^{2n}}\cdot 2\int_{|z| = 1}z^n (1 - z^{-1})^{2n}\cdot \frac{1}{2\mathrm{i}z}\mathrm{d}z$ $= \frac{(-1)^n}{2^{2n}\mathrm{i}}\int_{|z| = 1}z^{n - 1}\left(1 - \frac{1}{z}\right)^{2n}\mathrm{d}z$ $= \frac{(-1)^n}{2^{2n}\mathrm{i}}\int_{|z| = 1}\frac{(z - 1)^{2n}}{z^{n + 1}}\mathrm{d}z$ 

由于 $z = 0$ 为 $f(z) = \frac{(z - 1)^{2n}}{z^{n + 1}}$ 的 $n + 1$ 阶极点，且只有它在 $|z| = 1$ 的内部，由公式知

## 第6章 留数理论及其应用

$$
\underset {z = 0} {\operatorname{Res}} f (z) = \frac {1}{n !} [ (z - 1) ^ {2 n} ] ^ {(n)} \Bigg | _ {z = 0}.
$$

由留数定理，

$$
\begin{array}{r l} I & = \frac {(- 1) ^ {n}}{2 ^ {2 n} \mathrm{i}} \cdot 2 \pi \mathrm{i} \cdot \underset {z = 0} {\operatorname{Res}} f (z) \\ & = \frac {(- 1) ^ {n}}{2 ^ {2 n - 1}} \frac {\pi}{n !} [ (z - 1) ^ {2 n} ] ^ {(n)} \Bigg | _ {z = 0} \\ & = \frac {2 \pi \cdot 2 n (n - 1) \cdots (n + 1)}{2 ^ {2 n} n !}. \end{array}
$$

(2) $f(z) = \frac{z}{(z^2 + a^2)^2}\mathrm{e}^{\mathrm{i}mz}$ 在上半平面内只有一个二阶极点 $z = ai$ ，且

$$
\underset {z = a \mathrm{i}} {\operatorname{Res}} f (z) = \left[ \frac {z}{(z ^ {2} + a ^ {2}) ^ {2}} \mathrm{e} ^ {\mathrm{i} m z} \right] ^ {\prime} \Bigg | _ {z = a \mathrm{i}} = \frac {m}{4 a} \mathrm{e} ^ {- m a},
$$

$$
\begin{array}{r l} \text {以} I & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x \sin m x}{(x ^ {2} + a ^ {2}) ^ {2}} \mathrm{d} x \\ & = \frac {1}{2} \operatorname{Im} [ 2 \pi \mathrm{i} \cdot \underset {z = a \mathrm{i}} {\operatorname{Res}} f (z) ] = \operatorname{Im} \left[ \pi \mathrm{i} \cdot \frac {m}{4 a} \mathrm{e} ^ {- m a} \right] = \frac {m \pi}{4 a} \mathrm{e} ^ {- m a}. \end{array}
$$

基本题型 IV: 判断函数零点个数及分布

例4 求证：方程 $kz^{4} = \sin z(k > 2)$ 在 $|z| < 1$ 内有4个根.

【思路探索】用儒歇定理来验证主要是选择3个元素:两个函数及周线,然后验证条件即可得证.

证明:设 $f(z)=kz^{4}$ , $g(z)=-\sin z$ , 显然 $f(z)$ , $g(z)$ 在 $|z|\leqslant1$ 上解析, 且在 $|z|=1$ 上

$$
\mid f (z) \mid = \mid k z ^ {4} \mid = k > 2,
$$

$$
\mid g (z) \mid = \mid - \sin z \mid \leqslant c h 1 = \frac {1}{2} \left(\frac {1}{e} + e\right) <   \frac {1}{2} (1 + 3) = 2,
$$

即在 $|z| = 1$ 上， $|f(z)| > |g(z)|$ 

由儒歇定理,方程 $kz^{4}-\sin z=0(k>2)$ 在单位圆 $|z|<1$ 内有 4 个根.

例5 若 $\{f_{n}(z)\}$ 为区域 $D$ 内的解析函数列, 它在 $D$ 内内闭一致收敛到 $f(z)$ , $f(z)$ 不恒为零; 又设 $C$ 是一条连同其内部全都含于 $D$ 的围线, $f(z)$ 在 $C$ 上无零点, 则存在自然数 $N$ , 使当 $n > N$ 时, $f_{n}(z)$ 与 $f(z)$ 在 $C$ 内部有相同数目的零点.

证明:由题设及魏尔斯特拉斯定理知, $f(z)$ 在D内解析,且 $\min\left|f(z)\right|=m>0.$ 

因为 $f_{n}(z)(n=1,2,\cdots)$ 在 C 上一致收敛于 $f(z)$ ,

即 $\exists N$ ，使得 $n > N$ 时， $\forall z\in C$ 有 $|f_n(z) - f(z)| <   m.$ 

所以，由 $f_{n}(z) = f(z) + [f_{n}(z) - f(z)]$ ，知

$$
\mid f (z) \mid \geqslant m > \mid f _ {n} (z) - f (z) \mid \quad (z \in C, n > N)
$$

由儒歇定理知， $N(f_{n}(z),C)=N(f(z),C)\quad(n>N)$ 

## 本章教材习题全解

## (一)

1. 求下列函数 $f(z)$ 在指定点的留数.
(1) $\frac{z}{(z-1)(z+1)^{2}}$ 在 $z=\pm1,\infty;$ (2) $\frac{1}{\sin z}$ 在 $z=n\pi(n=0,\pm1,\cdots)$ ;
(3) $\frac{1-e^{2z}}{z^{4}}$ 在 $z=0,\infty;$ (4) $e^{\frac{1}{z-1}}$ 在 $z=1,\infty;$ (5) $\frac{z^{2n}}{(z-1)^{n}}$ 在 $z=1,\infty;$ (6) $\frac{e^{z}}{z^{2}-1}$ 在 $z=\pm1,\infty.$ 

解:(1) z = 1 是一级极点, 故由推论 6.3 知

$$
\underset {z = 1} {\operatorname{Res}} f (z) = (z - 1) \cdot \frac {1}{(z - 1) (z + 1) ^ {2}} \Big | _ {z = 1} = \frac {1}{4}.
$$

而 $z = -1$ 是二级极点，同前由推论6.4知

$$
\underset {z = - 1} {\operatorname{Res}} f (z) = \left[ (z + 1) ^ {2} \frac {z}{(z - 1) (z + 1) ^ {2}} \right] ^ {\prime} \Bigg | _ {z = - 1} = - \frac {1}{4}.
$$

$z = \infty$ 是可去奇点，则由教材(6.2)式知

$$
\underset {z = \infty} {\operatorname{Res}} f (z) = - (\underset {z = 1} {\operatorname{Res}} f (z) + \underset {z = - 1} {\operatorname{Res}} f (z)) = - \left(\frac {1}{4} - \frac {1}{4}\right) = 0.
$$

(2) 因 $z = n\pi (n = 0, \pm 1, \cdots)$ 为分母 $\sin z$ 的一级零点，知 $z = n\pi (n = 0, \pm 1, \cdots)$ 为 $\frac{1}{\sin z}$ 的一级极点，故由定理 6.5 知

$$
\underset {z = n \pi} {\operatorname{Res}} f (z) = \frac {1}{(\sin z) ^ {\prime}} \Big | _ {z = n \pi} = (- 1) ^ {n}.
$$

(3) 由 $\frac{1 - \mathrm{e}^{2z}}{z^4} = \frac{1}{z^4}\left(-2z - \frac{(2z)^2}{2!} - \frac{(2z)^3}{3!} - \dots\right) = -\frac{2}{z^3} - \frac{2}{z^2} - \frac{4}{3z} - \dots$ 所以 $\operatorname{Res}_{z=0} f(z) = -\frac{4}{3}$ .

又由 $z = 0$ 是唯一有限奇点，故 $\operatorname{Res} f(z) = -\operatorname{Res} f(z) = -\left(-\frac{4}{3}\right) = \frac{4}{3}$ .

(4) 由 $e^{\frac{1}{z-1}} = 1 + \frac{1}{z-1} + \frac{1}{2!(z-1)^{2}} + \cdots$ ，所以 $\operatorname{Res}_{z=1} f(z) = 1$ .

又因 $z = 1$ 是唯一的有限奇点，所以 $\operatorname{Res} f(z) = -\operatorname{Res} f(z) = -1.$ 

(5) 因 $z = 1$ 为 $\frac{z^{2n}}{(z - 1)^n}$ 的 $n$ 级极点, 所以

$$
\underset {z = 1} {\operatorname{Res}} \frac {z ^ {2 n}}{(z - 1) ^ {n}} = (z ^ {2 n}) ^ {(n - 1)} \Big | _ {z = 1} = \frac {(2 n) !}{(n - 1) ! (n + 1) !},
$$

## 第6章 留数理论及其应用

$\operatorname{Res}_{z = \infty}\frac{z^{2n}}{(z - 1)^n} = -\operatorname{Res}_{z = 1}\frac{z^{2n}}{(z - 1)^n} = -\frac{(2n)!}{(n - 1)!(n + 1)!}$ . (6) $\operatorname{Res}_{z = 1}\frac{\mathrm{e}^z}{z^2 - 1} = (z - 1)\cdot \left.\frac{\mathrm{e}^z}{z^2 - 1}\right|_{z = 1} = \frac{\mathrm{e}}{2},$ $\operatorname{Res}_{z = -1}\frac{\mathrm{e}^z}{z^2 - 1} = (z + 1)\cdot \left.\frac{\mathrm{e}^z}{z^2 - 1}\right|_{z = -1} = -\frac{\mathrm{e}^{-1}}{2},$ $\operatorname{Res}_{z = \infty}\frac{\mathrm{e}^z}{z^2 - 1} = -\left(\operatorname{Res}_f(z) + \operatorname{Res}_f(z)\right) = \frac{\mathrm{e}^{-1} - \mathrm{e}}{2}.$ 

2. 求下列函数 $f(z)$ 在其孤立奇点(包括无穷远点)处的留数(m 是正整数).
(1) $z^{m}\sin\frac{1}{z}$ ;

(2) $\frac{z^{2m}}{1+z^{m}}$ ;

(3) $\frac{1}{(z-\alpha)^{m}(z-\beta)}(\alpha\neq\beta)$ ;

(4) $\frac{\mathrm{e}^{z}}{z^{2}(z-\pi\mathrm{i})^{4}}$ .

解:(1) 函数 $z^{m}\sin\frac{1}{z}$ 仅有两个孤立奇点 z=0 和 $\infty$ ，因 $z^{m}\sin\frac{1}{z}=z^{m}\left(\frac{1}{z}-\frac{1}{3!z^{3}}+\frac{1}{5!z^{5}}-\cdots+(-1)^{k}\cdot\frac{1}{(2k+1)!z^{2k+1}}+\cdots\right)$ $=z^{m-1}-\frac{z^{m-3}}{3!}+\frac{z^{m-5}}{5!}-\cdots+(-1)^{k}\cdot\frac{z^{m-(2k+1)}}{(2k+1)!}+\cdots(k=0,1,2,\cdots)$ 当 m 为奇数时，洛朗展式不含 $\frac{1}{z}$ 的项，故 $\operatorname{Res}_{z=0}f(z)=0,\operatorname{Res}_{z=\infty}f(z)=-\operatorname{Res}_{z=0}f(z)=0.$ 当 m 为偶数时，洛朗展式中含 $\frac{1}{z}$ 的项的系数为 $\frac{(-1)^{k}}{(2k+1)!}$ ，故 $\operatorname{Res}_{z=0}f(z)=\frac{(-1)^{k}}{(2k+1)!},\operatorname{Res}_{z=\infty}f(z)=-\operatorname{Res}_{z=0}f(z)=\frac{(-1)^{k+1}}{(2k+1)!}.$ (2) $z=\infty$ 是 $\frac{z^{2m}}{1+z^{m}}$ 的 m 级极点，令分母 $1+z^{m}=0$ ，得 $z^{m}=-1=\cos\pi+\mathrm{i}\sin\pi=\mathrm{e}^{\mathrm{i}\pi}$ 因此 $z_{k}=\mathrm{e}^{\mathrm{i}\frac{\pi(2k+1)}{m}}=\mathrm{e}_{k}(k=0,1,\cdots,m-1)$ ，

且 $(1+z^{m})^{\prime}\bigg|_{z=e_{k}}\neq0$ ，因此 $e_{k}$ 是 $f(z)$ 的一级极点， $\operatorname{Res}_{z=e_{k}}f(z)=\frac{z^{2m}}{(1+z^{m})^{\prime}}\bigg|_{z=e_{k}}=\frac{z^{2m}}{mz^{m-1}}\bigg|_{z=e_{k}}$ $=\frac{e_{k}^{m+1}}{m}=\frac{e_{k}}{m}\cdot e_{k}^{m}=\frac{e_{k}}{m}\cdot e^{\mathrm{i}\pi(2k+1)}=-\frac{e_{k}}{m}$ 则 $\operatorname{Res}_{z=\infty}f(z)=-\sum_{k=0}^{m-1}\left(-\frac{e_{k}}{m}\right)=\frac{1}{m}\sum_{k=0}^{m-1}e_{k}=\frac{1}{m}\sum_{k=0}^{m-1}e^{\frac{\mathrm{i}\pi(2k+1)}{m}}$ $=\left\{\begin{aligned}-1,&m=1;\\0,&m>1.\end{aligned}\right.$ (3) 孤立奇点为 $z=\alpha,\beta,\infty$ ，且

## 第6章 留数理论及其应用

$$
\underset {z = \beta} {\operatorname{Res}} f (z) = \frac {2}{(z - \alpha) ^ {m}} \Big | _ {z = \beta} = \frac {2}{(\beta - \alpha) ^ {m}}.
$$

由于 $z = \infty$ 至少是 $\frac{2}{(z - \alpha)^m (z - \beta)}$ 的二级极点，因此 $\operatorname{Res} f(z) = 0$ .

由此有 $\operatorname{Res} f(z) = -\frac{1}{(\beta - \alpha)^m}$ .

(4) $f(z)$ 以 $z = 0$ 为二级极点, $z = \pi \mathrm{i}$ 为四级极点, $z = \infty$ 为本性奇点.

1) $\operatorname{Res} f(z) = \frac{\pi - 4\mathrm{i}}{\pi^5}$ ; 

$$
\underset {z = \pi \mathrm{i}} {\operatorname{Res}} f (z) = \frac {1}{3 !} \left[ \frac {\mathrm{e} ^ {z}}{z ^ {2}} \right] ^ {(3)} \Big | _ {z = \pi \mathrm{i}} = \frac {\pi^ {3} + 6 \pi^ {2} i - 1 8 \pi - 2 4 \mathrm{i}}{6 \pi^ {5}};
$$

$$
\underset {z = \infty} {\operatorname{Res}} f (z) = - \left[ \underset {z = 0} {\operatorname{Res}} f (z) + \underset {z = \pi i} {\operatorname{Res}} f (z) \right] = - \frac {\pi^ {3} + 6 \pi^ {2} i - 1 2 \pi - 4 8 i}{6 \pi^ {5}}.
$$

3. 计算下列各积分：

(1) $\int_{|z|=1} \frac{\mathrm{d} z}{z \sin z}$ ; (2) $\frac{1}{2\pi i} \int_{|z|=2} \frac{e^{zi}}{1+z^2} dz$ ; 

(3) $\int_{C} \frac{\mathrm{d}z}{(z - 1)^2 (z^2 + 1)}, C: x^2 + y^2 = 2(x + y)$ ; 

(4) $\int_{|z|=1}\frac{\mathrm{d}z}{(z-a)^{n}(z-b)^{n}}\quad\left(\begin{matrix}|a|<1\\ |b|<1\end{matrix},a\neq b,n\text{为正整数}\right)$ 

解：(1) 奇点 $z = n\pi (n = 0, \pm 1, \cdots)$ ，但在单位圆 $|z| = 1$ 内只含有唯一的二级极点 z = 0，在 $0 < |z| < +\infty$ 内有

$$
\frac {1}{z \sin z} = \frac {1}{z \left(z - \frac {z ^ {3}}{3 !} + \frac {z ^ {5}}{5 !} - \dots\right)} = \frac {1}{z ^ {2}} + \frac {1}{6} + \frac {7 z ^ {2}}{3 6 0} + \dots
$$

不含 $\frac{1}{z}$ 的项,所以 $\operatorname{Res}_{z=0}\frac{1}{z\sin z}=0.$ 

故由留数定理得

$$
\int_ {| z | = 1} \frac {\mathrm{d} z}{z \sin z} = 2 \pi \mathrm{i} \underset {z = 0} {\operatorname{Res}} \frac {1}{z \sin z} = 0.
$$

$$
\begin{array}{r l} \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = 2} \frac {\mathrm{e} ^ {\mathrm{i} z}}{1 + z ^ {2}} \mathrm{d} z & = \frac {1}{2 \pi \mathrm{i}} \cdot 2 \pi \mathrm{i} \cdot [ \underset {z = \mathrm{i}} {\operatorname{Res}} f (z) + \underset {z = - i} {\operatorname{Res}} f (z) ] \\ & = \frac {\mathrm{e} ^ {- 1} - \mathrm{e}}{2 \mathrm{i}}. \end{array} \tag {2}
$$

(3) 积分路径是一个中心在(1,1)，半径为 $\sqrt{2}$ 的圆周，被积函数共有三个极点 1,i,-i，其中1与i位于C的内部，而且 $\operatorname{Res}_{z=1}f(z)=-\frac{1}{2},\operatorname{Res}_{z=i}f(z)=\frac{1}{4}$ ，则 $\int_{C}f(z)=2\pi\mathrm{i}\left(-\frac{1}{2}+\frac{1}{4}\right)=-\frac{\pi}{2}\mathrm{i}$ .

(4) 若 $n \leqslant 0$ , 则由柯西定理知积分值为零; 若 $n \geqslant 1$ , 则由柯西定理及留数定理得, 原式 $= 2 \pi \mathrm{i}(\operatorname{Res} f(z) + \operatorname{Res} f(z)) = -2 \pi \mathrm{i} \operatorname{Res} f(z)$ .

## 第6章 留数理论及其应用

由于 $\frac{1}{(z - a)^n (z - b)^n}$ 以 $z = \infty$ 至少为二级零点，因此 $\operatorname{Res}_z f(z) = 0$ ，故积分值为零.

4. 求下列各积分之值：

$$
\int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{a + \cos \theta} (a > 1); (2) \int_ {0} ^ {2 \pi} \frac {\mathrm{d} x}{(2 + \sqrt {3} \cos x) ^ {2}};
$$

(3) $\int_{0}^{\pi}\tan(\theta+\mathrm{i}a)\mathrm{d}\theta$ (a为实数且 $a\neq0$ ).

解:(1)作变换 $z = e^{i\theta}$ ，则 $\cos\theta = \frac{z + z^{-1}}{2}$ ， $d\theta = \frac{dz}{iz}$ ，于是

$$
\begin{array}{r l} \int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{a + \cos \theta} & = \int_ {| z | = 1} \frac {1}{a + \frac {z + z ^ {- 1}}{2}} \cdot \frac {\mathrm{d} z}{\mathrm{i} z} \\ & = \frac {2}{\mathrm{i}} \int_ {| z | = 1} \frac {\mathrm{d} z}{z ^ {2} + 2 a z + 1} \\ & = \frac {2}{\mathrm{i}} \int_ {| z | = 1} \frac {\mathrm{d} z}{[ z - (- a + \sqrt {a ^ {2} + 1}) ] [ z - (- a - \sqrt {a ^ {2} - 1}) ]} \end{array}
$$

被积函数有两个一级极点 $z = -a \pm \sqrt{a^2 - 1}$ , 但由于条件 $a > 1$ , 可知只有奇点 $z = -a + \sqrt{a^2 - 1}$ 在单位圆 $|z| = 1$ 内, 且

$$
\underset {z = - a + \sqrt {a ^ {2} - 1}} {\text { Res }} f (z) = \frac {1}{z - (- a - \sqrt {a ^ {2} - 1})} \Big | _ {z = - a + \sqrt {a ^ {2} - 1}} = \frac {1}{\sqrt {a ^ {2} - 1}},
$$

$$
\int_ {0} ^ {2 \pi} \frac {\mathrm{d} \theta}{a + \cos \theta} = 2 \pi \mathrm{i} \cdot \frac {2}{\mathrm{i}} \cdot \underset {z = - a + \sqrt {a ^ {2} - 1}} {\text { Res }} \frac {1}{z ^ {2} + 2 a + 1} = \frac {2 \pi}{\sqrt {a ^ {2} - 1}}.
$$

$$
\begin{array}{r l} 2) \int_ {0} ^ {2 \pi} \frac {\mathrm{d} x}{(2 + \sqrt {3} \cos x) ^ {2}} & = \int_ {| z | = 1} \frac {1}{\left(2 + \sqrt {3} \cdot \frac {z + \frac {1}{z}}{2}\right) ^ {2}} \frac {\mathrm{d} z}{\mathrm{i} z} \\ & = \frac {4}{\mathrm{i}} \int_ {| z | = 1} \frac {z \mathrm{d} z}{(4 z + \sqrt {3} z ^ {2} + \sqrt {3}) ^ {2}} \\ & = \frac {4}{3 \mathrm{i}} \int_ {| z | = 1} \frac {z \mathrm{d} z}{\left(z ^ {2} + \frac {4}{\sqrt {3}} z + 1\right) ^ {2}} \end{array}
$$

由于分母有两个根 $z_{1} = -\frac{1}{\sqrt{3}}, z_{2} = \frac{-3}{\sqrt{3}} = -\sqrt{3}$ , 其中 $|z_{1}| < 1, |z_{2}| > 1$ , 因此由留数定理原积分 $= \frac{4}{3\mathrm{i}} \cdot 2\pi \mathrm{i} \cdot \operatorname{Res}_{z = z_{1}} \frac{z}{\left(z^{2} + \frac{4}{\sqrt{3}} z + 1\right)^{2}} = 4\pi$ .

(3) 因 $\tan (\theta + \mathrm{i}a) = \frac{1}{\mathrm{i}} \cdot \frac{\mathrm{e}^{\mathrm{i}(\theta + \mathrm{i}a)} - \mathrm{e}^{-\mathrm{i}(\theta + \mathrm{i}a)}}{\mathrm{e}^{\mathrm{i}(\theta + \mathrm{i}a)} + \mathrm{e}^{-\mathrm{i}(\theta + \mathrm{i}a)}} = \frac{1}{i} \cdot \frac{\mathrm{e}^{2\mathrm{i}(\theta + \mathrm{i}a)} - 1}{\mathrm{e}^{2\mathrm{i}(\theta + \mathrm{i}a)} + 1},$ 

令 $z = \mathrm{e}^{2\mathrm{i}(\theta + a\mathrm{i})}$ ，则 $\mathrm{dz} = \mathrm{e}^{2\mathrm{i}(\theta + a\mathrm{i})} \cdot 2\mathrm{id}\theta$ ，所以 $\mathrm{d}\theta = \frac{\mathrm{dz}}{2\mathrm{i}z}$ 即将 $[0, \pi]$ 变成圆周

$C: |z| = |e^{2i(\theta + ai)}| = e^{-2a}$ , 故

$$
\int_ {0} ^ {\pi} \tan (\theta + \mathrm{i} a) \mathrm{d} \theta = \frac {1}{\mathrm{i}} \cdot \int_ {c} \frac {z - 1}{z + 1} \cdot \frac {\mathrm{d} z}{2 \mathrm{i} z} = - \frac {1}{2} \int_ {c} \frac {z - 1}{z (z + 1)} \mathrm{d} z
$$

(i) 当 $a > 0$ 时, 因半径 $\mathrm{e}^{-2a} < 1$ , 在 $C$ 内仅有一个一级极点 $z = 0$ , 故 $\int_{0}^{\pi} \tan (\theta + \mathrm{i}a) \mathrm{d}\theta = -\frac{1}{2} \cdot 2\pi \mathrm{i} \underset{z=0}{\operatorname{Res}} f(z) = -\pi \mathrm{i}(-1) = \pi \mathrm{i}$ .

（ii）当 $a < 0$ 时，因半径 $\mathrm{e}^{-2a} > 1$ ，则在 $C$ 内有三个一级极点 $z = 0, z = -1$ ，故 $\int_{0}^{\pi}\tan (\theta +\mathrm{i}a)\mathrm{d}\theta = -\frac{1}{2}\cdot 2\pi \mathrm{i}\big[\underset {z = 0}{\mathrm{Res}}f(z) + \underset {z = -1}{\mathrm{Res}}f(z)\big] = -\pi \mathrm{i}(-1 + 2) = -\pi \mathrm{i}.$ 

5. 求下列各积分：
(1) $\int_{0}^{+\infty}\frac{x^{2}}{(x^{2}+1)(x^{2}+4)}dx;$ (2) $\int_{-\infty}^{+\infty}\frac{x^{2}}{(x^{2}+a^{2})^{2}}dx(a>0);$ (3) $\int_{-\infty}^{+\infty}\frac{\cos x}{(x^{2}+1)(x^{2}+9)}dx;$ (4) $\int_{0}^{+\infty}\frac{x\sin mx}{x^{4}+a^{4}}dx\binom{m>0}{a>0}.$ 

解:(1) 因被积函数是偶函数, 所以原式 $=\frac{1}{2}\int_{-\infty}^{+\infty}\frac{\mathrm{d}x}{(x^{2}+1)(x^{2}+4)}$ 被积函数的关系函数为 $R(z)=\frac{z^{2}}{(z^{2}+1)(z^{2}+4)}$ $=\frac{z^{2}}{(z+i)(z-i)(z+2i)(z-2i)}$ 

是 z 的有理函数, 且分母次数比分子次数高 2 次, 四个极点均不在实轴上, 所以积分存在.
在上半平面仅有两个一级极点 z = i 和 z = 2i, 且 $\mathrm{Res}_{z=\mathrm{i}}R(z)=\left.\frac{z^{2}}{(z+\mathrm{i})(z^{2}+4)}\right|_{z=\mathrm{i}}=-\frac{1}{6\mathrm{i}},$ $\mathrm{Res}_{z=2\mathrm{i}}R(z)=\left.\frac{z^{2}}{(z^{2}+1)(z+2i)}\right|_{z=2\mathrm{i}}=-\frac{1}{3\mathrm{i}}.$ 由定理 6.7 知 $\int_{0}^{+\infty}\frac{x^{2}}{(x^{2}+1)(x^{2}+4)}dx=\frac{1}{2}\int_{-\infty}^{+\infty}\frac{x^{2}dx}{(x^{2}+1)(x^{2}+4)}$ $=\frac{1}{2}\cdot2\pi\mathrm{i}\cdot\left(-\frac{1}{6\mathrm{i}}+\frac{1}{3\mathrm{i}}\right)=\frac{\pi}{6}.$ 

(2) 由于 $\lim_{z\to \infty}z\cdot \frac{z^2}{(z^2 + a^2)^2} = 0$ ，且上半平面只有一个极点 $z = ai$ ，因此 $\int_{-\infty}^{+\infty}\frac{x^2\mathrm{d}x}{(x^2 + a^2)^2} = 2\pi \mathrm{i}\cdot \operatorname {Res}_{z = ai}\frac{z^2}{(z^2 + a^2)^2}$ $= 2\pi \mathrm{i}\cdot \left(\frac{z^2}{(z + ai)^2}\right)'\Big|_{z = ai} = \frac{\pi}{2a}.$ 

(3) 利用 $\frac{1}{(z^2 + 1)(z^2 + 9)} \to 0 (z \to \infty)$ 以及约当引理, 且分母在上半平面只有两个孤立奇点 $z = i, 3i$ , 得到 $\int_{-\infty}^{+\infty} \frac{\cos x \mathrm{d}x}{(x^2 + 1)(x^2 + 9)}$ 

## 第6章 留数理论及其应用

$$
\begin{array}{l} = \operatorname{Re} \left\{2 \pi \mathrm{i} \left(\underset {z = \mathrm{i}} {\operatorname{Res}} \frac {\mathrm{e} ^ {\mathrm{i} z}}{(z ^ {2} + 1) (z ^ {2} + 9)} + \underset {z = 3 \mathrm{i}} {\operatorname{Res}} \frac {\mathrm{e} ^ {\mathrm{i} z}}{(z ^ {2} + 1) (z ^ {2} + 9)}\right) \right\} \\ = \operatorname{Re} \left\{2 \pi \mathrm{i} \left(\frac {\mathrm{e} ^ {\mathrm{i} z}}{(z ^ {2} + 1) ^ {\prime} (z ^ {2} + 9)} \Big | _ {z = \mathrm{i}} + \frac {\mathrm{e} ^ {\mathrm{i} z}}{(z ^ {2} + 1) (z ^ {2} + 9) ^ {\prime}} \Big | _ {z = 3 \mathrm{i}}\right) \right\} \\ = \operatorname{Re} 2 \pi \mathrm{i} \left(\frac {\mathrm{e} ^ {- 1}}{1 6 \mathrm{i}} + \frac {\mathrm{e} ^ {- 3}}{- 4 8 \mathrm{i}}\right) = \frac {\pi}{2 4 \mathrm{e} ^ {3}} (3 \mathrm{e} ^ {2} - 1). \end{array}
$$

(4) 被积函数为偶函数, 所以

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {x \sin_ {x} ^ {m}}{x ^ {4} + a ^ {4}} \mathrm{d} x & = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x \sin m x}{x ^ {4} + a ^ {4}} \mathrm{d} x \\ & = \frac {1}{2} \operatorname{Im} \int_ {- \infty} ^ {+ \infty} \frac {x e ^ {i m x}}{x ^ {4} + a ^ {4}} \mathrm{d} x \end{array}
$$

设 $f(z) = \frac{ze^{\mathrm{i}mz}}{z^4 + a^4}$ , 它共有四个一级极点, 即 $a_k = ae^{\frac{\pi + 2k\pi}{4} i} (k = 0,1,2,3)$ .

由定理6.5得 $\operatorname{Res}f(z) = \frac{ze^{\mathrm{i}mz}}{(z^4 + a^4)}\Big|_{z = a_k} = \frac{e^{\mathrm{i}mu_k}}{4a_k^2} (k = 0,1,2,3)$ 

因 $a > 0$ ，所以 $f(z)$ 在上半平面只有两个一级极点 $a_0$ 及 $a_1$ ，于是

$$
\begin{array}{r l} \int_ {- \infty} ^ {+ \infty} \frac {x e ^ {i m x}}{x ^ {4} + a ^ {4}} d x & = 2 \pi i \sum_ {\operatorname{Im} a _ {k} > 0} \operatorname{Res} \left(\frac {z e ^ {i m z}}{z ^ {4} + a ^ {4}}\right) \\ & = \frac {\pi i}{a ^ {2}} e ^ {- \frac {m a}{\sqrt {2}}} \sin \frac {m a}{\sqrt {2}}, \end{array}
$$

$$
\begin{array}{r l} \int_ {0} ^ {+ \infty} \frac {x \sin m x}{(x ^ {4} + a ^ {4})} \mathrm{d} x & = \frac {1}{2} \operatorname{Im} \int_ {- \infty} ^ {+ \infty} \frac {x \mathrm{e} ^ {\mathrm{i} m x}}{x ^ {4} + a ^ {4}} \mathrm{d} x \\ & = \frac {\pi}{2 a ^ {2}} \mathrm{e} ^ {- \frac {m a}{\sqrt {2}}} \cdot \sin \frac {m a}{\sqrt {2}}. \end{array}
$$

6. 仿照例 6.15 的方法计算下列积分：

(1) $\int_{0}^{+\infty}\frac{\sin x}{x(x^2 + a^2)}\mathrm{d}x(a > 0)$ ; (2) $\int_{0}^{+\infty}\frac{\sin x}{x(x^2 + 1)^2}\mathrm{d}x.$ 

解:(1) $\int_{0}^{+\infty}\frac{\sin x}{x(x^{2}+a^{2})}dx$ 存在,且

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x (x ^ {2} + a ^ {2})} \mathrm{d} x = \frac {1}{2} P. V. \int_ {- \infty} ^ {+ \infty} \frac {\sin x}{x (x ^ {2} + a ^ {2})} \mathrm{d} x
$$

再利用 $P.V.\int_{-\infty}^{+\infty}\frac{P(x)}{Q(x)}\mathrm{e}^{\mathrm{i}mx}\mathrm{d}x$ 

$$
= 2 \pi \mathrm{i} \left[ \sum_ {\operatorname{Im} a _ {k} > 0} \operatorname{Res} \left(\frac {P (z)}{Q (z)} \mathrm{e} ^ {\mathrm{im} z}\right) + \frac {1}{2} \sum_ {j = 1} ^ {n} \operatorname{Res} \left(\frac {P (z)}{Q (z)} \mathrm{e} ^ {\mathrm{im} z}\right) \right]
$$

其中 $P(z)$ 与 $Q(z)$ 为互质多项式, $Q(z)$ 的次数比 $P(z)$ 的次数高 $Q(z)$ 有有限个一级零点 $x_{1}, x_{2}, x_{3}, \cdots, x_{n}$ .

即得原式 $= \frac{\pi}{2a^2} (1 - \mathrm{e}^{-a})$ 

(2) $\int_{0}^{+\infty}\frac{\sin x}{x(x^{2}+1)^{2}}dx$ 存在，且

## 第6章 留数理论及其应用

$$
\int_ {0} ^ {+ \infty} \frac {\sin x}{x (x ^ {2} + 1) ^ {2}} \mathrm{d} x = \frac {1}{2} P. V. \int_ {- \infty} ^ {+ \infty} \frac {\sin x}{x (x ^ {2} + 1)} \mathrm{d} x = \frac {\pi}{2} \left(1 - \frac {3}{2 e}\right).
$$

7. 从 $\int_{C} \frac{\mathrm{e}^{\mathrm{i}z}}{\sqrt{z}} \mathrm{d}z$ 出发, 其中 $C$ 是如图6-1所示之周线 $(\sqrt{z}$ 沿正实轴取正值), 证明

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/76656911011eca0c52c8a8eb0c1edf65a6135926fa56aee5c53d177e48c38379.jpg)



图6-1


$$
\int_ {0} ^ {+ \infty} \frac {\cos x}{\sqrt {x}} \mathrm{d} x = \int_ {0} ^ {+ \infty} \frac {\sin x}{\sqrt {x}} \mathrm{d} x = \sqrt {\frac {\pi}{2}}.
$$

解:由柯西积分定理

$$
\int_ {C} \frac {\mathrm{e} ^ {\mathrm{i} z}}{\sqrt {z}} \mathrm{d} z = \int_ {r} ^ {R} \frac {\mathrm{e} ^ {\mathrm{i} x}}{\sqrt {x}} \mathrm{d} x + \int_ {C _ {r} ^ {-}} \frac {\mathrm{e} ^ {2 z}}{\sqrt {z}} \mathrm{d} z + \int_ {C _ {R}} \frac {\mathrm{e} ^ {\mathrm{i} z}}{\sqrt {z}} \mathrm{d} z + i \int_ {R} ^ {r} \frac {\mathrm{e} ^ {- y}}{\sqrt {y \mathrm{i}}} \mathrm{d} y\tag{①}
$$

其中 $\sqrt{yi} = \sqrt{y}\mathrm{e}^{\frac{\pi}{4}\mathrm{i}}$ 为所取合条件的分支，在 $[r,R]$ 上 $\sqrt{z} = \sqrt{x} (x > 0)$ 

(1) 应用引理 6.4, 则得到 $\lim_{r\to0}\int_{C_{r}}\frac{e^{iz}}{\sqrt{z}}dz=0.$ 

② 

(2) 在 $C_R$ 上, $z = \mathrm{Re}^{i\theta}\left(0 \leqslant \theta \leqslant \frac{\pi}{2}\right)$ , 应用若尔当不等式, 得

$$
\left| \int_ {C _ {R}} \frac {\mathrm{e} ^ {\mathrm{i} z}}{\sqrt {z}} \mathrm{d} z \right| \leqslant \frac {\pi}{2 \sqrt {R}} (1 - \mathrm{e} ^ {- R}) \rightarrow 0 \quad (R \rightarrow + \infty).\tag{③}
$$

(3) 当 $r \to 0, R \to +\infty$ 时，①式最后一项

$$
\begin{array}{r l} \mathrm{i} \int_ {+ \infty} ^ {0} \frac {\mathrm{e} ^ {- y}}{\sqrt {y \mathrm{i}}} \mathrm{d} y & = - \int_ {0} ^ {+ \infty} \frac {\mathrm{i} \mathrm{e} ^ {- y} \mathrm{d} y}{\sqrt {y} \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}}} \\ & = - \frac {\mathrm{i} 2 \sqrt {2}}{1 + \mathrm{i}} \int_ {0} ^ {+ \infty} \mathrm{e} ^ {- t ^ {2}} \mathrm{d} t (\text {令} y = t ^ {2}) \\ & = - \left(\sqrt {\frac {\pi}{2}} + \mathrm{i} \sqrt {\frac {\pi}{2}}\right). \end{array}\tag{④}
$$

令 $r \to 0, R \to +\infty$ ，①式两端取极限，并将 ②③④代入化简即得.

8. 从 $\int_{C} \frac{\sqrt{z} \ln z}{(1 + z)^2} \mathrm{d}z$ 出发, 其中 $C$ 是如图6-2所示的周线, 证明:

$$
\int_ {0} ^ {+ \infty} \frac {\sqrt {x} \ln x}{(1 + x) ^ {2}} \mathrm{d} x = \pi ,
$$

$$
\int_ {0} ^ {+ \infty} \frac {\sqrt {x}}{(1 + x) ^ {2}} \mathrm{d} x = \frac {\pi}{2}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/bd9a6a6b59a200612476df6e21392802817a1372547aeae025098fdba95d53f2.jpg)



图6-2


证明: 在 C 的内部 $f(z)$ 只有奇点 z = -1 (二级极点) 应用推论 6.4, 得

$\operatorname{Res}_{z=-1}f(z)=\frac{\pi}{2}-i,$ 由留数定理

$$
\begin{array}{r l} 2 \pi \mathrm{i} \left(\frac {\pi}{2} - \mathrm{i}\right) & = \int_ {C} \frac {\sqrt {z} \ln z}{(1 + z) ^ {2}} \mathrm{d} z \\ & = \int_ {r} ^ {R} \frac {\sqrt {x} \ln x}{(1 + x) ^ {2}} \mathrm{d} x + \int_ {C _ {R}} \frac {\sqrt {z} \ln z}{(1 + z) ^ {2}} \mathrm{d} z \\ & + \int_ {R} ^ {r} \frac {\sqrt {x} \mathrm{e} ^ {\pi \mathrm{i}} (\ln x + 2 \pi \mathrm{i})}{(1 + x) ^ {2}} \mathrm{d} x + \int_ {C _ {r} ^ {-}} \frac {\sqrt {z} \ln z}{(1 + z) ^ {2}} \mathrm{d} z \end{array}\tag{①}
$$

应用引理 6.1 及 6.4 分别估计 ① 式右端第二、四两个积分, 当 $R \to +\infty$ , $r \to 0$ 时, 值均为零. 于是由 ① 式比较两端实虚部即可得证.

9. 证明

$$
I = \int_ {0} ^ {1} \frac {\mathrm{d} x}{(1 + x ^ {2}) \sqrt {1 - x ^ {2}}} = \frac {\pi}{2 \sqrt {2}}.
$$

提示 取辅助函数

$$
f (z) = \frac {1}{(1 + z ^ {2}) \sqrt {1 - z ^ {2}}}
$$

沿图 6-3 所示之路径 C 积分, 其中根式是沿 $l'$ 取正值的那一支. $C_{r}: |z+1| = r$ , $C_{r}': |z-1| = r$ , $C_{R}: |z| = R$ , r 充分小, R 充分大.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/b6b1297cc0add0970357a572b46c2a521418b00e104a9565ce6962e9581e529d.jpg)



图6-3


证明:(1) 应用留数定理

$$
\begin{array}{r l} 2 \pi \mathrm{i} [ \underset {z = i} {\operatorname{Res}} f (z) + \underset {z = - i} {\operatorname{Res}} f (z) ] & = \int_ {C} f (z) \mathrm{d} z \\ & = \int_ {t ^ {\prime}} \frac {\mathrm{d} x}{(1 + x ^ {2}) \sqrt {1 - x ^ {2}}} - \int_ {C _ {r} ^ {\prime \prime}} + \int_ {C _ {R}} \\ & + \int_ {t ^ {\prime}} \frac {\mathrm{d} x}{(1 + x ^ {2}) \sqrt {1 - x ^ {2}}} - \int_ {C _ {r} ^ {\prime}} \end{array}\tag{①}
$$

(2) 由引理 6.4

$$
\lim _ {r \rightarrow 0} \frac {z + 1}{(1 + z ^ {2}) \sqrt {1 - z ^ {2}}} = 0, \lim _ {r \rightarrow 0} \frac {z - 1}{(1 + z ^ {2}) \sqrt {1 - z ^ {2}}} = 0,
$$

$$
\Rightarrow \lim _ {r \rightarrow 0} \int_ {C _ {r} ^ {\prime}} f (z) = 0, \lim _ {r \rightarrow 0} \int_ {C _ {r} ^ {\prime \prime}} f (z) \mathrm{d} z = 0.\tag{②}
$$

由引理6.1，

$$
\lim _ {R \rightarrow + \infty} \frac {z}{(1 + z ^ {2}) \sqrt {1 - z ^ {2}}} = 0 \Rightarrow \lim _ {R \rightarrow + \infty} \int_ {C _ {R}} \frac {\mathrm{d} z}{(1 + z ^ {2}) \sqrt {1 - z ^ {2}}} = 0.\tag{③}
$$

$$
\underset {z = \mathrm{i}} {\operatorname{Res}} f (z) = \frac {1}{(z + \mathrm{i}) \sqrt {1 - z ^ {2}}} \Big | _ {z = \mathrm{i}} = \frac {1}{2 \mathrm{i} \sqrt {1 - z ^ {2}}} \Big | _ {z = \mathrm{i}},
$$

$$
\underset {z = - \mathrm{i}} {\operatorname{Res}} f (z) = \frac {1}{(z - \mathrm{i}) \sqrt {1 - z ^ {2}}} \Big | _ {z = - \mathrm{i}} = \frac {1}{- 2 \mathrm{i} \sqrt {1 - z ^ {2}}} \Big | _ {z = - \mathrm{i}}.
$$

(4) 设 $g(z)=\sqrt{1-z^{2}}$ 是沿 $l'$ 取正值的那一支. 由教材公式(2.25)

$$
g (i) = \sqrt {| 1 - i ^ {2} |} e ^ {i \Delta_ {L} \operatorname{argg} (z)} \cdot e ^ {i \cdot 0} = \sqrt {2} e ^ {i \cdot 0} e ^ {i \cdot 0} = \sqrt {2}
$$

$$
\begin{array}{r l} g (- \mathrm{i}) & = \sqrt {| 1 - (- \mathrm{i}) ^ {2} |} \mathrm{e} ^ {\mathrm{i} \Delta_ {L} ^ {\prime} \arg (z)} \cdot \mathrm{e} ^ {\mathrm{i} \cdot 0} \\ & = \sqrt {2} \mathrm{e} ^ {\mathrm{i} \pi} \mathrm{e} ^ {\mathrm{i} \cdot 0} = - \sqrt {2} \end{array}
$$

(5) 当 $r \rightarrow 0$ 时, 化简 ① 式右端的第四项积分

$$
\int_ {1} ^ {- \mathrm{i}} - \frac {\mathrm{d} x}{(1 + x ^ {2}) \sqrt {1 - x ^ {2}} \mathrm{e} ^ {- \mathrm{i} \pi}} = \int_ {- 1} ^ {1} \frac {\mathrm{d} x}{(1 + x ^ {2}) \sqrt {1 - x ^ {2}}},
$$

因为这时动点 z 已从上岸 $l'$ 绕 1（即沿 $C_{r}''$ ）到达下岸 $l''$ .

$$
\begin{array}{r l} \Delta c _ {r} ^ {\prime \prime} - \arg \sqrt {1 - z ^ {2}} & = \frac {1}{2} \left[ \Delta c _ {r} ^ {\prime \prime} - \arg (1 + z) + \Delta c _ {r} ^ {\prime \prime} - \arg (1 - z) \right] \\ & = \frac {1}{2} (0 - 2 \pi) = - \pi \end{array}
$$

最后,化简 ① 式后,得 $\int_{-1}^{1}\frac{\mathrm{d}x}{(1+x^{2})\sqrt{1-x^{2}}}=\frac{\pi}{\sqrt{2}}.$ 

10. 证明方程

$$
c ^ {z - \lambda} = z (\lambda > 1)
$$

在单位圆 $\left| z \right| < 1$ 内恰有一个根，且为实根.

证明:令 $f(z)=-z,\varphi(z)=\mathrm{e}^{z-\lambda}$ ，显然它们在 $|z|\leqslant1$ 上解析，在单位圆周 $|z|=$ 

$$
1 \text {上,} | \varphi (t) | = \mathrm{e} ^ {x} | \mathrm{e} ^ {\pi} \leqslant \mathrm{e} ^ {\mathrm{i} - \lambda} <   1 = | - z | = | f (z) |
$$

由儒歇定理知，在 $|z| < 1$ 内， $f(z) + \varphi(z) = \mathrm{e}^{z - \lambda} - z$ 与 $f(z) = -z$ 有相同

## 第6章 留数理论及其应用

的零点个数. 又因 $F(x) = \mathrm{e}^{x - \lambda} - x$ 连续于[0,1], 且 $F(0) = \mathrm{e}^{-\lambda} > 0$ ,

$F(1)=\mathrm{e}^{1-\lambda}-1<0.$ 故 $e^{-\lambda}=z$ 的根在 $(0,1)$ 内，且为正实数.

11. 证明方程

$$
\mathrm{e} ^ {z} - \mathrm{e} ^ {\lambda} z ^ {n} = 0 (\lambda > 1)
$$

在单位圆 $|z| < 1$ 内有 $n$ 个根.

证明: 在 $|z| = 1$ 上, 有 $|\mathrm{e}^z| = \mathrm{e}^x \leqslant \mathrm{e} < \mathrm{e}^\lambda = |\mathrm{e}^\lambda z^n|$ , 且 $\mathrm{e}^z, -\mathrm{e}^\lambda z^n$ 均在 $|z| \leqslant 1$ 上解析. 故由儒歇定理在 $|z| < 1$ 内, $-\mathrm{e}^\lambda z^n$ 与 $\mathrm{e}^z - \mathrm{e}^\lambda z^n$ 有同样多的零点, 而 $-\mathrm{e}^\lambda z^n$ 在 $|z| < 1$ 内, 只有 $n$ 重零点 $z = 0$ . 故得证.

12. 若 $f(z)$ 在周线 $C$ 内部除有一个一阶级点外解析, 且连续到 $C$ , 在 $C$ 上 $|f(z)| = 1$ . 证明

$$
f (z) = a \quad (\mid a \mid > 1)
$$

在 C 内部恰好有一个根.

提示 用辐角原理证明

$$
N (f (z) - a, C) - P (f (z) - a, C) = 0.
$$

证明: 设 $f(z)-a$ 在 C 的内部的零点个数为 N, 下证 N=1.

由于 $f(z)$ 在 $C$ 的内部只有一个极点，故 $f(z) - a$ 在 $C$ 内的极点个数为1.依辐角原理有

$$
N - 1 = \frac {1}{2 \pi} \Delta_ {c} \arg [ g (z) - a ].\tag{①}
$$

$$
\Delta_ {c} \arg [ g (z) - a ] = \Delta_ {c} \arg \left[ a \left(\frac {g (z)}{a} - 1\right) \right]
$$

$$
= \Delta_ {c} \mathrm{arg} a + \Delta_ {c} \mathrm{arg} \left[ \frac {g (z)}{a} - 1 \right]\tag{②}
$$

因为 $\Delta c\arg a = 0$ 再令 $w = \frac{g(z)}{a} - 1$ ,

③ 

则在 $C$ 上有 $|w + 1| = \left|\frac{g(z)}{a}\right| < 1$ （因为 $|a| > 1, |g(z)| = 1$ ），于是 $C$ 的

像位于 $|w + 1| < 1$ 内，所以 $\Delta c\arg w = \Delta c\arg \left[\frac{g(z)}{a} - 1\right] = 0.$ 

将此结果与 ③ 式代入 ② 得 $\Delta c\arg [f(z) - a] = 0.$ 

再由 ① 式得 N = 1.

13. 若 $f(z)$ 在周线 C 内部亚纯且连续到 C，试证：

(1) 若 $z \in C$ 时, $|f(z)| < 1$ , 则方程 $f(z) = 1$ 在 $C$ 的内部根的个数, 等于 $f(z)$ 在 $C$ 的内部的极点个数.

(2) 若 $z \in C$ 时, $|f(z)| > 1$ , 则方程 $f(z) = 1$ 在 $C$ 的内部根的个数, 等于 $f(z)$ 在 $C$ 的内部的零点个数.

证明:由题设 $f(z)$ 满足辐角原理条件,自然 $f(z)-1$ 也满足辐角原理条件.

故

$$
N (f, C) - P (f, C) = \frac {\Delta c \arg f (z)}{2 \pi}\tag{①}
$$

$$
N (f (z) - 1, C) - P (f (z) - 1, C) = \frac {1}{2 \pi} [ \Delta_ {C} \arg f (z) - 1 ].\tag{②}
$$

## 第6章 留数理论及其应用

(1) 当 $z \in C, |f(z)| < 1$ 时, $\Delta_{C} \arg(f(z) - 1) = 0$ . 由②得 $N(f(z) - 1, C) = P(f(z) - 1, C) = P(f(z), C)$ .

(2) 当 $z \in C, |f(z)| > 1$ 时, $\Delta_{C} \arg(f(z) - 1) = \Delta_{C} \arg f(z)$ . 由 ①、② 得 $N(f(z) - 1, C) - P(f(z) - 1, C) = N(f(z), C) - P(f(z), C)$ 因 $P(f(z) - 1, C) = P(f(z), C)$ , 从而 $N(f(z) - 1, C) = N(f(z), C)$ 或令 $g(z) = \frac{1}{f(z)}$ , 则满足 ①, 所以

$$
N (f (z) - 1, C) = N (g (z) - 1, C) \stackrel {(3)} {=} P (f (z), C) = N (f (z), C).
$$

14. 设 $\varphi(z)$ 在 $C: |z| = 1$ 内部解析, 且连续到 $C$ , 在 $C$ 上 $|\varphi(z)| < 1$ . 试证: 在 $C$ 内部只有一个点 $z_0$ , 使 $\varphi(z_0) = z_0$ .

证明:设 $f(z)=-z, g(z)=\varphi(z)$ ，则在 C 上

$$
\mid g (z) \mid = \mid \varphi (z) \mid <   1 = \mid - z \mid = \mid f (z) \mid
$$

由儒歇定理, $f(z)$ 与 $f(z) + g(z) = \varphi(z) - z$ 在 $C$ 内零点个数相同, 而 $f(z) = -z$ 在 $C: |z| = 1$ 内只有一个零点, 所以 $f(z) + g(z) = \varphi(z) - z$ 在 $C$ 内只有一个零点记为 $z_0$ , 即 $C$ 内只有一个点 $z_0$ 使 $\varphi(z_0) - z_0 = C$ 或 $\varphi(z_0) = z_0$ .

## (二)

1. 计算积分
(1) $\int_{C:|z|=2} \frac{z}{\frac{1}{2}-\sin^2 z} \mathrm{d}x$ ;
(2) $\int_{C:|z|=2} \frac{z}{z^4 - 1} \mathrm{d}z$ ;
(3) $\int_{C:|z|=2} \frac{\mathrm{d}z}{(z + \mathrm{i})^{10}(z - 1)(z - 3)}$ ;
(4) $\int_{0}^{\frac{\pi}{2}} \frac{\mathrm{d}x}{a + \sin^2 x} (a > 0)$ ;
(5) $\int_{0}^{+\infty} \frac{x \sin ax}{x^2 + b^2} \mathrm{d}x \quad (a > 0, b > 0)$ .

解:(1) 被积函数 $f(z)=\frac{z}{\frac{1}{2}-\sin^{2}z}$ 的奇点为 $z=n\pi\pm\frac{\pi}{4}(n=0,\pm1,\cdots)$ ，但仅有 $z=\pm\frac{\pi}{4}$ 在 C 的内部，各为 $f(z)$ 的一级极点，从而
由留数定理, 积分 $I = -\pi^{2}i$ .
(2) 被积函数 $f(z)=\frac{z}{z^{4}-1}$ 的奇点为 $z_{k}=e^{\frac{2k\pi i}{4}}=e^{\frac{k\pi i}{2}}(k=0,1,2,3)$ 都在 $|z|=2$ 的内部.
由留数定理,有

## 第6章 留数理论及其应用

$$
\int_ {| z | = 2} \frac {z}{z ^ {4} - 1} \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 0} ^ {3} \operatorname{Res} f (z) = - 2 \pi \mathrm{i} \underset {z = \infty} {\operatorname{Res}} f (z)\tag{①}
$$

$$
\underset {z = \infty} {\operatorname{Res}} f (z) = - \underset {t = 0} {\operatorname{Res}} \left[ f \left(\frac {1}{t}\right) \cdot \frac {1}{t ^ {2}} \right] = \underset {t = 0} {\operatorname{Res}} \left[ \frac {\frac {1}{t}}{\left(\frac {1}{t}\right) ^ {4} - 1} \cdot \frac {1}{t ^ {2}} \right] = 0\tag{②}
$$

将 ② 式代入 ① 式得 $\int_{|z|=2} \frac{z}{z^4 - 1} dz = 0$ .

$$
\begin{array}{r l} I & = 2 \pi \mathrm{i} \left[ \underset {z = - \mathrm{i}} {\operatorname{Res}} f (z) + \underset {z = 1} {\operatorname{Res}} f (z) \right] \\ & = - 2 \pi \mathrm{i} \left[ \underset {z = 3} {\operatorname{Res}} f (z) + \underset {z = \infty} {\operatorname{Res}} f (z) \right] = - \frac {\pi \mathrm{i}}{(3 + \mathrm{i}) ^ {1 0}}. \end{array}
$$

$$
\begin{array}{r l} I & = \int_ {0} ^ {\frac {\pi}{2}} \frac {\mathrm{d} x}{a + \frac {1 - \cos 2 x}{2}} \xlongequal {\text {令} t = 2 x} \int_ {0} ^ {\pi} \frac {\frac {\mathrm{d} t}{2}}{a + \frac {1 - \cos t}{2}} \\ & = \int_ {0} ^ {\pi} \frac {\mathrm{d} t}{2 a + 1 - \cos t} = \frac {1}{2} \int_ {- \pi} ^ {\pi} \frac {\mathrm{d} t}{2 a + 1 - \cos t}, \end{array} \tag {4}
$$

令 $z = \mathrm{e}^{it}$ ，则 $I = -\frac{1}{i}\int_{|z| = 1}\frac{\mathrm{d}z}{(z - \alpha)(z - \beta)}$ 

其中 $\alpha = 2a + 1 + 2\sqrt{a(a + 1)},\beta = 2a + 1 - 2\sqrt{a(a + 1)}.$ 

由于 $\alpha \beta = 1, |\beta| < 1, |\alpha| > 1$ ，故在 $|z| = 1$ 内只有一个一级极点 $z = \beta$ 

而 $\operatorname{Res} f(z) = \frac{1}{\beta - \alpha} = -\frac{1}{4\sqrt{a(a + 1)}}$ ，故 $I = \frac{\pi}{2\sqrt{a(a + 1)}}$ .

(5) 因被积函数是偶函数, 故

$$
I = \int_ {0} ^ {+ \infty} \frac {x \sin a x}{x ^ {2} + b ^ {2}} \mathrm{d} x = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x \sin a x}{x ^ {2} + b ^ {2}} \mathrm{d} x,
$$

根据定理6.8，有

$$
I = \int_ {0} ^ {+ \infty} \frac {x \sin a x}{x ^ {2} + b ^ {2}} \mathrm{d} x = \frac {1}{2} \int_ {- \infty} ^ {+ \infty} \frac {x \sin a x}{x ^ {2} + b ^ {2}} \mathrm{d} x = \frac {1}{2} \cdot 2 \pi \mathrm{i} \underset {z = i b} {\operatorname{Res}} \left(\frac {z e ^ {i a x}}{z ^ {2} + b ^ {2}}\right) = \frac {\pi}{2} e ^ {- a b}.
$$

2. 计算积分

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {\mathrm{d} \xi}{\xi (\xi - z)},
$$

其中 C 为单位圆周 $\left|\xi\right|=1, z\notin C.$ 

解：(1) 当 $z \notin I(C)$ 且 $z \neq 0$ 时，积分为零.

(2) 当 $z \in I(C)$ 且 z = 0 时, 积分亦为零.

(3) 当 $z \in E(C)$ 时, 应用留数定理原积分为 $-\frac{1}{z}$ .

3. 设 $f(z)$ 在 $|z| < 1$ 内解析，在 $|z| \leqslant 1$ 上连续，试证：

$$
(1 - | z | ^ {2}) f (z) = \frac {1}{2 \pi \mathrm{i}} \int_ {C: | \xi | = 1} f (\xi) \left(\frac {1 - \bar {z} \xi}{\xi - z}\right) \mathrm{d} \xi ,
$$

其中 z 属于 C 的内部.

证明: 当 $|z| < 1$ 时, 函数 $f(\xi)\left(\frac{1 - z\xi}{\xi - z}\right)$ 在 C: $|\xi| = 1$ 的内部只有 $\xi = z$ 一个一级极点, 则利用留数定理即得.

4. 试证：

$$
\left(\frac {z ^ {n}}{n !}\right) ^ {2} = \frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {z ^ {n} \mathrm{e} ^ {z \xi}}{n ! \xi^ {n}} \cdot \frac {\mathrm{d} \xi}{\xi},
$$

这里 C 是围绕原点的一条周线.

证明: 因 $f(\xi) = \frac{z^{n} e^{z\xi}}{n! \xi^{n+1}}$ 以 $\xi = 0$ 为 $n + 1$ 级极点，且在 C 的内部，应用定理 6.2 求 $\operatorname{Res}_{\xi=0}f(\xi)$ ，再利用留数定理即得：

$$
\begin{array}{r l} \text {右端} & = \frac {1}{2 \pi \mathrm{i}} \int_ {C} f (\xi) \cdot \frac {\mathrm{d} \xi}{\xi^ {n + 1}} = \frac {1}{n !} f ^ {(n)} (\xi) \Big | _ {\xi} = 0 \\ & = \frac {(z ^ {n}) ^ {2}}{(n !) ^ {2}} = \left(\frac {z ^ {n}}{n !}\right) ^ {2} = \text {左端} \end{array}
$$

5. 试证: 含点 $\infty$ 的区域的留数定理(在例 6.20 中列出并引用过).

证明:设 $\Gamma:\left|z\right|=R,R$ 充分大,使得 $z_{1},z_{2},\cdots,z_{n}$ 及 C 都含于 $\Gamma$ 的内部.由有界区域的残数定理(定理 6.1).

$$
\int_ {\Gamma + C ^ {-}} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} f (z)
$$

$$
\text {即} \int_ {\Gamma} f (z) \mathrm{d} z + \int_ {C ^ {-}} f (z) \mathrm{d} z = 2 \pi \mathrm{i} \sum_ {k = 1} ^ {n} \operatorname{Res} f (z)\tag{①}
$$

$$
\text {而} \operatorname{Res} _ {z = \infty} f (z) = \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma^ {-}} f (z) \mathrm{d} z = - \frac {1}{2 \pi \mathrm{i}} \int_ {\Gamma} f (z) \mathrm{d} z\tag{②}
$$

将 ② 式代入 ① 式

$$
\begin{array}{r l} \int_ {C ^ {-}} f (z) \mathrm{d} z & = 2 \pi \mathrm{i} \left(\sum_ {k = 1} ^ {n} \underset {z = z _ {k}} {\operatorname{Res}} f (z) + \int_ {\Gamma^ {-}} f (z) \mathrm{d} z\right) \\ & = 2 \pi \mathrm{i} \left(\sum_ {k = 1} ^ {n} \underset {z = z _ {k}} {\operatorname{Res}} f (z) + \underset {z = \infty} {\operatorname{Res}} f (z)\right) \end{array}
$$

6. 试证：

$$
I _ {1} = \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\cos \theta} \cos (n \theta - \sin \theta) \mathrm{d} \theta = \frac {2 \pi}{n !}.
$$

提示 考虑 $I_{1} + iI_{2}$ ，其中

$$
I _ {2} = \int_ {0} ^ {2 \pi} \mathrm{e} ^ {\cos \theta} \sin (n \theta - \sin \theta) \mathrm{d} \theta .
$$

证明:考察 $I_{1} + iI_{2} = \int_{0}^{2\pi} e^{in\theta} e^{e^{-i\theta}} d\theta$ ，其中 $I_{2} = \int_{0}^{2\pi} e^{\cos\theta} \sin(n\theta - \sin\theta) d\theta$ .

令 $z = \mathrm{e}^{\mathrm{i}\theta}$ ，则 $I_{1} + \mathrm{i}I_{2} = \frac{1}{\mathrm{i}}\int_{|z| = 1}\mathrm{e}^{\frac{1}{z}}\cdot z^{n - 1}\mathrm{d}z = \left\{ \begin{array}{l}0,n <   0;\\ \frac{2\pi}{n!},n\geqslant 0. \end{array} \right.$ 

这里 $z^{n - 1}\mathrm{e}^{\frac{1}{z}} = z^{n - 1} + z^{n - 2} + \dots +\frac{1}{n!}\cdot \frac{1}{z} +\dots$ 

## 第6章 留数理论及其应用

则 $I_{1}=\left\{\begin{aligned}&0,n<0;\\ &\frac{2\pi}{n!},n\geqslant0.\end{aligned}\right.$ 

7. 设函数 $f(z)$ 在 $|z| \leqslant r$ 上解析，在 $|z| = r$ 上 $f(z) \neq 0$ . 试证：在 $|z| = r$ 上，

$$
\operatorname{Re} \left(z \frac {f ^ {\prime} (z)}{f (z)}\right)
$$

的最大值至少等于 $f(z)$ 在 $|z| < r$ 内的零点个数.

提示 应用定理 6.9.

证明:由定理 6.9 的公式(6.26)

$$
N (f (z), C) = \frac {1}{2 \pi \mathrm{i}} \int_ {| z | = r} \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} \frac {f ^ {\prime} (r \mathrm{e} ^ {\mathrm{i} \theta})}{f (r \mathrm{e} ^ {\mathrm{i} \theta})} r \mathrm{e} ^ {\mathrm{i} \theta} \mathrm{d} \theta ,
$$

令 $z = r\mathrm{e}^{\mathrm{i}\theta}$ 并两边取实部得 $N = \frac{1}{2\pi}\int_{0}^{2\pi}\mathrm{Re}\left\{z\frac{f'(z)}{f(z)}\right\} \mathrm{d}\theta \leqslant \max_{|z| = r}\mathrm{Re}\left\{\frac{zf'(z)}{f(z)}\right\} .$ 

8. 设 C 是一条周线, 且设

(1) $f(z)$ 符合定理 6.9 的条件 $[a_{k}(k=1,2,\cdots,p)$ 为 $f(z)$ 在 $C$ 内部的不同的零点，其阶相应为 $n_{k}; b_{j} (j=1,2,\cdots,q)$ 为 $f(z)$ 在 $C$ 内部的不同的极点，其阶相应为 $m_{j}]$ ;

(2) $\varphi(z)$ 在闭域 $\overline{I(C)}$ 上解析.

则有(试证)

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \varphi (z) \frac {f ^ {\prime} (z)}{f (z)} \mathrm{d} z = \sum_ {k = 1} ^ {p} n _ {k} \varphi (a _ {k}) - \sum_ {j = 1} ^ {q} m _ {j} \varphi (b _ {j})
$$

(这是定理 6.9 的推广, $\varphi(z)=1$ 时就是定理 6.9).

证明:已知 $f(z)=C_{n_{k}}^{(k)}(z-a_{k})^{n_{k}}+C_{n_{k+1}}^{(k)}(z-a_{k})^{n_{k}+1}+\cdots,C_{n_{k}}^{(k)}\neq0$ 

$$
\varphi (z) = \varphi \left(a _ {k}\right) - \varphi^ {\prime} \left(a _ {k}\right) \left(z - a _ {k}\right) + \dots ,
$$

因此 $f'(z)=n_{k}C_{n_{k}}^{(k)}(z-a_{k})^{n_{k}-1}=1+\cdots.$ 

因此

$$
\begin{array}{l} \varphi (z) = \frac {f ^ {\prime} (z)}{f (z)} = [ \varphi (a _ {k}) + \varphi^ {\prime} (a _ {k}) (z - a _ {k}) + \dots ] \cdot \frac {n _ {k} C _ {n _ {k}} ^ {(k)} (z - a _ {k}) ^ {n _ {k} - 1} + \cdots}{C _ {n _ {k}} ^ {(k)} (z - a _ {k}) ^ {n _ {k}} + \cdots} \\ = \frac {n _ {k}}{z - a _ {k}} [ \varphi (a _ {k}) + \dots ] \cdot \frac {1 + \cdots}{1 + \cdots} \\ = \frac {n _ {k}}{z - a _ {k}} [ \varphi (a _ {k}) + \dots ], \end{array}
$$

因此 $\varphi(z)\frac{f'(z)}{f(z)}$ 在 $z=a_{k}$ 的留数为 $n_{k}\varphi(a_{k})(1\leqslant i\leqslant p)$ .

同样可证 $\varphi(z)\frac{f'(z)}{f(z)}$ 在 $z = b_{j}$ 处的留数为 $-m_{j}\varphi(b_{j})(1\leqslant j\leqslant q)$ .

因此由留数定理得证.

9. 设 C 是一条周线, 且设

(1) $f(z)$ , $\varphi(z)$ 在 C 内部亚纯, 且连续到 C,

(2) 沿 $C, |f(z)| > |\varphi(z)|$ ，则（试证） $N(f(z) + \varphi(z), C) - P(f(z) + \varphi(z), C) = N(f(z), C) - P(f(z), C)$ .

## 第6章 留数理论及其应用

注 这是儒歇定理的推广形式. 为了给出它的一个应用, 可参阅: “钟玉泉. 一个解析函数定理的推广. 四川大学学报(自然科学版), 1990(1), 86 ~ 87.”

证明:由题中(2)，沿周线 C 有

$$
\mid f (z) \mid > 0, \mid f (z) + \varphi (z) \mid > \mid f (z) \mid - \mid \varphi (z) \mid > 0,
$$

于是 $f(z)$ 及 $f(z) + \varphi (z)$ 都满足辐角原理条件，故有

$$
N (f (z) + \varphi (z), C) - P (f (z) + \varphi (z), C) = \frac {1}{2 \pi} \Delta_ {C} \arg (f (z) + \varphi (z)),
$$

$$
N (f (z), C) - P (f (z), C) = \frac {1}{2 \pi} \Delta_ {C} \arg f (z).
$$

而此条件在教材(6.30)式已证明过.

10. 如果 $|a| > \frac{\mathrm{e}^R}{R^n}$ , 试证方程

$e^{z}=az^{n}(n$ 为正整数 $)$ 

在圆 $|z| < R$ 内恰有 $n$ 个根.

证明: 设 $f(z) = -az^{n}, g(z) = e^{z}$ ，则

(1) $f(z), g(z)$ 在 $|z| \leqslant R$ 内解析.

(2) 在 $|z| = R$ 上，

$$
\mid g (z) \mid = \mid e ^ {z} \mid = e ^ {R}, \mid f (z) \mid = \mid - a z ^ {n} \mid = \mid a \mid \mid z \mid^ {n} > \frac {e ^ {R}}{R ^ {n}} \cdot R ^ {n} = e ^ {R} = \mid g (z) \mid
$$

由儒歇定理, $f(z)$ 与 $f(z) + g(z)$ 在 $|z| < R$ 内有相同的零点个数. 而 $f(z)$ 在 $|z| < R$ 内有 $n$ 个一重零点 $z = 0$ . 也就是说 $\mathrm{e}^z = az^n$ 在 $|z| < R$ 内恰有 $n$ 个根.

## 11. 试证方程

$$
\sin z = 2 z ^ {4} - 7 z + 1
$$

在单位圆 $|z| < 1$ 内恰有一个根.

提示 应用第二章习题(二)5.

证明:同第10题,设 $f(z)=-7z,g(z)=\sin z-2z^{4}-1$ ,则

(1) $f(z), g(z)$ 在 $|z| \leqslant 1$ 内解析.

(2) 在 $\left| z \right| = 1$ 上, 由第二章习题(二)5, 知

$$
\mid g (z) \mid = \mid \sin z - 2 z ^ {4} - 1 \mid \leqslant 1 + 2 \mid z \mid^ {4} + e ^ {\left| \mathrm{Im} z \right|} <   \mid f (z) \mid ,
$$

再利用儒歇定理.

12. 试证方程

$$
z + \mathrm{e} ^ {- z} = a (a > 1)
$$

在 $\operatorname{Re} z > 0$ 内只有一个根，且为实根.

证明:(法一) 本题可利用儒歇定理.

(法二) 若 $z = x + iy$ 满足 $z = a - e^{-z}$ ，则有

$x + \mathrm{i}y = a - \mathrm{e}^{-x}\cos y + \mathrm{i}\mathrm{e}^{-x}\sin y,$ 即

$$
\left\{ \begin{array}{l} x = a - \mathrm{e} ^ {- x} \cos y, \\ y = \mathrm{e} ^ {- x} \sin y. \end{array} \right.
$$

由 $|\sin y| \leqslant |y|$ 知，后一式只可能在 $y = 0$ 时得到满足，由此推出，原方程只可能有实根.

再从第一式, 考虑函数 $x + \mathrm{e}^{-x}$ , 当 $x \to 0$ 时, 它趋向于 1; 而当 $x \to +\infty$ 时, 它趋向于 $+\infty$ . 此外 $(x + \mathrm{e}^{-x})' = 1 - \mathrm{e}^{-x} > 0$ , 因此它单调上升, 因此有且只有一个 $x$ 满足 $x + \mathrm{e}^{-x} = a$ , 这表示在右半平面有且只有一个实根.

## 13. 方程

$$
z ^ {4} - 8 z + 1 0 = 0
$$

在圆 $|z| < 1$ 与在圆环 $1 < |z| < 3$ 内各有几个根？

证明:(1) 在 $\left| z \right| = 1$ 上有 $10 > \left| z^{4} - 8z \right|$ . 由儒歇定理, 它在 $\left| z \right| < 1$ 内无根.

(2) 在 $|z| = 3$ 上, $|z^4| = 81 > |-8z + 10|$ 而 $z^4$ 在 $|z| < 3$ 内有 4 个根. 由儒歇定理, $z^4 - 8z + 10$ 在 $|z| < 3$ 内也有 4 个根. 由此看出它在 $1 < |z| < 3$ 内有 4 个根.

## 14. 应用儒歇定理证明例 3.11.

证明:(1) 若 $f(0)=0$ . 命题显然成立.

(2) 若 $f(0) \neq 0$ , 则在 $|z| = R$ 上可证 $|-f(0)| < |f(z)|$ 由儒歇定理, $f(z)$ 与 $f(z) - f(0)$ 有相同零点个数, 而 $f(z) - f(0)$ 在 $|z| \leqslant R$ 内至少有一零点. 故 $f(z)$ 在 $|z| < R$ 内至少有一零点.

15. 设 $D$ 是周线 $C$ 的内部, $f(z)$ 在闭域 $\overline{D} = D + C$ 上解析. 试证: 在 $D$ 内不可能存在一点 $z_0$ 使

$$
\mid f (z) \mid <   \mid f (z _ {0}) \mid \quad (z \in C).
$$

证明:(反证法)应用儒歇定理,考虑 $-f(z_{0})$ 与 $f(z)-f(z_{0})$ .假设成立,则对 $-f(z_{0}),f(z)-f(z_{0})$ 用儒歇定理, $-f(z_{0})$ 与 $f(z)-f(z_{0})$ 在D内有相同零点个数,而 $f(z)-f(z_{0})$ 在D内至少有一个零点,因而 $-f(z_{0})$ 在D内亦应至少有一个零点,此显然不可能,矛盾.假设不成立.

16. 设(1) $f(z)$ 在点 $z_{0}$ 解析, $f(z_{0}) = w_{0}$ ;

(2) $f(z)-w_{0}$ 以 $z_{0}$ 为 n 阶零点.

试证:对于充分小的 $\varepsilon > 0$ , 能确定 $\delta > 0$ , 使对满足 $|a - w_{0}| < \delta$ 的 a, 函数 $f(z) - a$ 在圆 $|z - z_{0}| < \varepsilon$ 内恰有 n 个一阶零点.

证明:由解析函数零点的孤立性.存在 $\varepsilon > 0$ , 使在圆周 C: $|z - z_{0}| = \varepsilon$ 上 $f(z) -$ 

$w_{0} \neq 0$ . 而在 $C$ 的内部 $f(z) - w_{0}$ 无异于 $z_{0}$ 的零点, 且 $f(z) - w_{0}$ 在闭圆 $\overline{I(C)}$ 上解析.

又设 $\delta = \min_{z\in C}|f(z) - w_0|$ ，于是在 $C$ 上有

$$
\left| - \left(a - w _ {0}\right) \right| <   \left| f (z) - w _ {0} \right|.
$$

再由儒歇定理, 即可证得 $N(f(z)-a,C)=n$ , 按照定理 6.9 中的约定, $f(z)-a$ 在 C 内部的这 n 个零点都只能是一级的, 否则将有 $N(f(z)-a,C)>n$ .

## 同步自测题及参考答案

## 同步自测题

1. 利用留数定理计算积分：

(1) $\oint_{|z|=2} \frac{2z-1}{z(z-1)^2} dz$ ; 

(2) $\int_{C} \frac{1}{1 + z^4} \mathrm{d}z$ ，其中 $C$ 为正向椭圆： $x^2 - xy + y^2 + x + y = 0 (z = x + \mathrm{i}y)$ .

2. 计算 $\int_{|z|=1} \frac{1}{\mathrm{e}^{\frac{1}{z}} - 1} \mathrm{d} z.$ 

3. 试计算积分 $\int_{0}^{\infty} \frac{x \cdot \sin \beta x}{(x^{2} + b^{2})} \mathrm{d}x, \beta > 0, b > 0.$ 

4. 设 C 是一条围线, 其内部 D 包含点 z = 0; $f(z)$ 与 $g(z)$ 在 D 内是解析的, 在 $\overline{D}$ 上连续; $g(z)$ 在 D 内只有一级零点 $a_{k}, a_{k} \neq 0 (k = 1, 2, \cdots, n)$ , 求

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {f (z)}{z g (z)} \mathrm{d} z.
$$

5. 设 C 为逐段光滑闭曲线, $\operatorname{int}(C)=G$ , 函数 $f(z)$ 在 G 内除极点 $a_{1}, a_{2}, \cdots, a_{n}$ (均 $\neq 0$ ) 外解析, 在 $\overline{G}=G \cup C$ 上除这些点外连续,

则

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = f (z) - \sum_ {k = 1} ^ {n} G _ {k} (z).
$$

其中 $z \neq 0$ ，且 $z \in G$ 及 $z \neq a_{k} (k = 1, 2, \cdots, n)$ ， $G_{k}(z)$ 为 $f(z)$ 在点 $a_{k}$ 的 Laurent 展开式的主要部分，试证之.

6. 利用儒歇定理确定下列方程在 $B = \{z: |z| < 1\}$ 内的根的个数.

(1) $z^{8}-5z^{5}-2z+1=0;$ 

(2). $z^{6}+6z+12=0.$ 

7. 方程 $z^4 - 5z + 1 = 0$ 在 $|z| < 1$ 与圆环域: $1 < |z| < 2$ 内各有几个根?

## 参考答案

1. 解: (1) 令 $f(z)=\frac{2z-1}{z(z-1)^{2}}$ ,

$f(z)$ 在圆周 $|z| = 2$ 内只有二个极点， $z = 0$ 为一级极点， $z = 1$ 为二级极点，由留数计算规则知：

$$
\underset {z = 0} {\operatorname{Res}} f (z) = \frac {2 z - 1}{(z - 1) ^ {2}} \Bigg | _ {z = 0} = - 1
$$

$$
\underset {z = 1} {\operatorname{Res}} f (z) = \left(\frac {2 z - 1}{z}\right) ^ {\prime} \Bigg | _ {z = 1} = 1
$$

由留数定理得：

$$
\oint_ {| z | = 2} \frac {2 z - 1}{z (z - 1) ^ {2}} \mathrm{d} z = 2 \pi \mathrm{i} (- 1 + 1) = 0.
$$

(2)所给椭圆的内部由不等式 $x^{2} - xy + y^{2} + x + y < 0$ 来描述,被积函数 $\frac{1}{1 + z^4}$ 的4个一阶极点 $\pm \frac{1}{\sqrt{2}} \pm \frac{1}{\sqrt{2}}\mathrm{i}$ 中只有一个即 $z_{0} = -\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}}\mathrm{i}$ 位于椭圆 $C$ 的内部,所以由留数定理

$$
\int_ {c} \frac {\mathrm{d} z}{1 + z ^ {4}} = 2 \pi \mathrm{iRes} \left[ \frac {1}{1 + z ^ {4}}, z _ {0} \right] = 2 \pi \mathrm{i} \frac {1}{4 z _ {0} ^ {3}} = \frac {\pi}{2 \sqrt {2}} (- 1 + \mathrm{i}).
$$

2. 解: 因 $f(z)$ 在 $1 < |z| < +\infty$ 内解析, 故可展成洛朗级数, 我们有

$$
\begin{array}{r l} f (z) & = 1 / \left(\frac {1}{z} + \frac {1}{2 z ^ {2}} + \frac {1}{6 z ^ {3}} + \dots\right) \\ & = 1 / \frac {1}{z} \left(1 + \frac {1}{2 z} + \frac {1}{6 z ^ {2}} + \dots\right) \\ & = z \left(1 - \frac {1}{2 z} + \frac {1}{1 2 z ^ {2}} + \dots\right) \\ & = z - \frac {1}{2} + \frac {1}{1 2 z} + \dots \end{array}
$$

故 $-\frac{1}{12} = \underset {z = \infty}{\mathrm{Res}} f(z) = \frac{1}{2\pi\mathrm{i}}\int_{C^{-}}f(z)\mathrm{d}z (C:|z| = 1)$ 所以 $\int_{C}f(z)\mathrm{d}z = 2\pi \mathrm{i}\cdot \frac{1}{12} = \frac{\pi\mathrm{i}}{6}.$ 

3. 解: 令 $f(z) = \frac{ze^{\mathrm{i}\beta z}}{z^2 + b^2}$ , 容易验证 $f(z)$ 满足若尔当引理条件, 故

$$
\begin{array}{l} \int_ {- \infty} ^ {+ \infty} \frac {x e ^ {i \beta x}}{x ^ {2} + b ^ {2}} d x = 2 \pi i \underset {z = b i} {\operatorname{Res}} \left(\frac {z e ^ {i \beta z}}{z ^ {2} + b ^ {2}}\right) \\ = 2 \pi i \frac {z e ^ {i \beta z}}{(z ^ {2} + b z) ^ {\prime}} \Big | _ {z = b i} = 2 \pi i \frac {1}{2} e ^ {- \beta} = \pi i e ^ {- \beta} \end{array}
$$

所以 $\int_{-\infty}^{+\infty}\frac{x\sin\beta x}{x^2 + b^2}\mathrm{d}x = \pi \mathrm{e}^{-\beta}$ 

4. 解: (1) 若 z = 0, 与 $z = a_{k} (k = 1, 2, \cdots, n)$ 都是 $f(z)$ 的零点 $(f(z) \neq 0)$ , 由于 z = 0 与 $z = a_{k} (k = 1, 2, \cdots, n)$ 是 $zg(z)$ 的一级零点, 所以 z = 0 与 $z = a_{k} (k = 1, 2, \cdots, n)$ 都是 $\varphi(z) = \frac{f(z)}{zg(z)}$ 的可去奇点, 于是由留数定理知

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {c} \frac {f (z)}{z g (z)} \mathrm{d} z = \sum \operatorname{Res} [ \varphi (z) ] = 0.
$$

(2) 若 z=0 与 $z=a_{k}(k=1,2,\cdots,n)$ 都不是 $f(z)$ 的零点，则它们都是 $\varphi(z)$ 的一级极点，于是由推论 6.3 有

$$
\underset {z = 0} {\operatorname{Res}} [ \varphi (z) ] = \frac {f (z)}{g (z)} \Big | _ {z = 0} = \frac {f (0)}{g (0)}.
$$

而由定理6.5有

$$
\underset {z = a _ {k}} {\operatorname{Res}} [ \varphi (z) ] = \left[ \frac {\frac {f (z)}{z}}{g ^ {\prime} (z)} \right] \Big | _ {z = a _ {k}} = \frac {f \left(a _ {k}\right)}{a _ {k} g ^ {\prime} \left(a _ {k}\right)} (k = 1, 2, \dots , n),
$$

故由残数定理 $\frac{1}{2\pi\mathrm{i}}\int_{C}\frac{f(z)}{zg(z)}\mathrm{d}z = \frac{f(0)}{g(0)} +\sum_{k = 1}^{n}\frac{f(a_k)}{a_kg'(a_k)}.$ 

5. 证明: 该证明题实为一计算题, 为此需弄清被积函数在 $\overline{G}$ 上的条件

令

$$
F (\xi) = \frac {f (\xi)}{\xi - z},
$$

由 $F(\xi)$ 的形式及 $F(z)$ 在 $\overline{G}$ 上的条件, 知 $F(\xi)$ 当 $\xi \in \operatorname{int}(C)$ 时只有 $(n+1)$ 个极点为 $z, a_{1}, a_{2}, \cdots, a_{n}$ , 由留数基本定理, 得

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = \underset {\xi = z} {\operatorname{Res}} F (\xi) + \sum_ {k = 1} ^ {n} \underset {\xi = a _ {k}} {\operatorname{Res}} F (\xi)\tag{①}
$$

显然， $z$ 为 $F(\xi)$ 的一阶极点，于是

$$
\underset {\xi = z} {\operatorname{Res}} F (\xi) = \lim _ {\xi - z} (\xi - Z) \frac {f (\xi)}{\xi - z} = f (z).\tag{②}
$$

设 $a_1, a_2, \cdots, a_n$ 分别为 $F(\xi)$ 的 $m_1, m_2, \cdots, m_n$ 阶极点，为了计算 $\operatorname{Res} F(\xi)$ ，将 $F(\xi)$ 在 $a_k$ 展成洛朗级数。首先，将 $f(\xi)$ 在 $0 < |\xi - a_k| < \rho$ （使 $|\xi - a_k| \leqslant \rho$ 位于 $G$ 内部）内展成洛朗级数有

$$
\begin{array}{r l} f (\xi) & = \frac {C _ {- m _ {k}}}{(\xi - a _ {k}) m _ {k}} + \frac {C _ {- m _ {k} + 1}}{(\xi - a _ {k}) m _ {k} ^ {- 1}} + \dots + \frac {C _ {- 1}}{\xi - a _ {k}} + \sum_ {n = 1} ^ {\infty} C _ {n} (\xi - a _ {k}) ^ {n} \\ & = G _ {k} (\xi) + \varphi_ {k} (\xi) \end{array}
$$

其中 $G_{k}(\xi)$ 与 $\varphi_{k}(\xi)$ 分别为 $f(\xi)$ 在点 $a_{k}$ 的洛朗级数的主要部分与解析部分.

其次，将 $\frac{1}{\xi - z}$ 在点 $a_{k}$ 展成洛朗级数，由于 $a_{k}$ 为 $\frac{1}{\xi - z}$ 的解析点，所以即是将 $\frac{1}{\xi - z}$ 在 $a_{k}$ 亦即在 $|\xi - a_{k}| < |z - a_{k}|$ 内展成幂级数有

$$
\begin{array}{r l} \frac {1}{\xi - z} & = \frac {1}{\xi - a _ {k} - z + a _ {k}} = \frac {1}{(z - a _ {k}) - (\xi - a _ {k})} \\ & = - \frac {1}{(z - a _ {k}) \left(1 - \frac {\xi - a _ {k}}{z - a _ {k}}\right)} \\ & = - \frac {1}{z - a _ {k}} \sum_ {n = 0} ^ {\infty} \left(\frac {\xi - a _ {k}}{z - a _ {k}}\right) ^ {n} \\ & = - \frac {1}{z - a _ {k}} - \frac {\xi - a _ {k}}{(z - a _ {k}) ^ {2}} - \dots - \frac {(\xi - a _ {k}) ^ {m _ {k} - 1}}{(z - a _ {k}) ^ {m _ {k}}} \dots \end{array}
$$

因此在 $0 < |\xi - a_k| < \min(\rho, |z - a_k|)$ 时有

$$
F (\xi) = \frac {f (\xi)}{\xi - z} = \left[ G _ {k} (\xi) + \varphi_ {k} (\xi) \right] \left[ - \frac {1}{z - a _ {k}} \dots - \frac {\left(\xi - a _ {k}\right) ^ {m _ {k} - 1}}{\left(z - a _ {k}\right) ^ {m _ {k}}} - \dots \right]
$$

## 第6章 留数理论及其应用

整理后，在右端级数的展式中，项 $\frac{1}{\xi - a_k}$ 的系数为

$$
- \frac {C _ {- m _ {k}}}{(z - a _ {k}) ^ {m _ {k}}} - \dots - \frac {C _ {- 2}}{(z - a _ {k}) ^ {2}} - \frac {C _ {- 1}}{(z - a _ {k})}
$$

这恰是 $-G_{k}(\xi)$ 在点 $z$ 的值；于是

$$
\underset {\xi = a _ {k}} {\operatorname{Res}} F (\xi) = - G _ {k} (z), k = 1, 2, \dots , n.\tag{③}
$$

将 ②、③ 式代入 ① 式得

$$
\frac {1}{2 \pi \mathrm{i}} \int_ {C} \frac {f (\xi)}{\xi - z} \mathrm{d} \xi = f (z) - \sum_ {k = 1} ^ {n} G _ {k} (z).
$$

6. 解: (1) 设 $f(z) = -5z^{5}$ , $\varphi(z) = z^{8} - 2z + 1$ , 则它们在 $|z| < 1$ 内解析连续到 C: $|z| = 1$ , 在 C 上, $|f(z)| = 5$ , $|\varphi(z)| \leqslant 4$ , $\therefore |f| > |\varphi|$ .

由儒歇定理， $N(f+\varphi,C)=N(f,C)=5.$ 

(2) 设 $f(z)=12,\varphi(z)=z^{6}+6z,\therefore$ 在 $|z|<1$ 内无根，则 $N(f+\varphi,C)=N(f,C)=0.$ 

7. 解: 首先确定所给方程在 $\left|z\right|<1$ 内有几个根.

取 $f(z) = -5z, \varphi(z) = z^4 + 1$ 

则儒歇定理的诸条件均满足,所以方程 $z^{4}-5z+1=0$ 在 $|z|<1$ 内根的个数与 $f(z)=-5z$ 在 $|z|<1$ 内的零点个数相同且都为 1.

由于在 $|z| = 1$ 上有 $|f(z)| > |\varphi (z)|$ ，所以 $f(z)\in \varphi (z)$ 在 $C$ 上不会为零(否则， $|f(z)| = |\varphi (z)|)$ 

其次，为确定所给方程在 $|z| < 2$ 内有几个根，取

$$
f (z) = z ^ {4}, \varphi (z) = - 5 z + 1.
$$

则 $f(z)$ 与 $\varphi(z)$ 在 $|z| \leqslant 2$ 上均解析, 且在 $|z| = 2$ 上有 $|f(z)| > |\varphi(z)|$ . 所以在 $|z| < 2$ 内方程 $z^4 - 5z + 1 = 0$ 的根的个数与方程 $z^4 = 0$ 的根的个数相同且都为 4.

总之，方程 $z^4 - 5z + 1 = 0$ 在 $|z| < 1$ 内有一个根，在圆环 $1 < |z| < 2$ 内有3个根.

## 第 7 章 共形映射

# 本章知识结构及内容小结

【本章知识结构】

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/e3020320115258c3a883541b17a0c2b2412918b4d3dbe8d163f04b23a3a05561.jpg)


## 【本章内容小结】

## 1. 解析变换的特性

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>解析变换的保域性</td><td>定理7.1(保域定理) 设<eq>w=f(z)</eq>在区域D内解析且不恒为常数,则D的像<eq>G=f(D)</eq>也是一个区域。推论7.2 设<eq>w=f(z)</eq>在区域D内单叶解析,则D的像<eq>G=f(D)</eq>也是一个区域。定理7.3 设函数<eq>w=f(z)</eq>在点<eq>z_{0}</eq>解析,且<eq>f&#x27;(z_{0})\neq0</eq>,则<eq>f(z)</eq>在一个领域内单叶解析。</td><td>定理7.1可以推广成这样的形式:<eq>w=f(z)</eq>在扩充z平面的区域D内亚纯,且不恒为常数,则D的像<eq>G=f(D)</eq>为扩充w平面上的区域。</td></tr><tr><td>解析变换的保角性</td><td>定义7.1 若函数<eq>w=f(z)</eq>在点<eq>z_{0}</eq>的邻域内有定义,且在点<eq>z_{0}</eq>具有(1)伸缩率不变性。(2)过<eq>z_{0}</eq>的任意两曲线的夹角在变换<eq>w=f(z)</eq>下,既保持大小,又保持方向。则称函数<eq>w=f(z)</eq>在点<eq>z_{0}</eq>是保角的,或称<eq>w=f(z)</eq>在点<eq>z_{0}</eq>处是保角变换。如果<eq>w=f(z)</eq>在区域D内处处都是保角的,则称<eq>w=f(z)</eq>在区域D内是保角的,或称<eq>w=f(z)</eq>在区域D内是保角变换。定理7.4 如<eq>w=f(z)</eq>在区域D内解析,则它在导数不为零的点处是保角的。推论7.5 如<eq>w=f(z)</eq>在区域D内单叶解析,则<eq>w=f(z)</eq>在D内是保角的。</td><td></td></tr><tr><td>单叶解析变换的共形性</td><td>定义7.2 如果<eq>w=f(z)</eq>在区域D内是单叶且保角的,则称此变换<eq>w=f(z)</eq>在D内是共形的,也称它为D内的共形映射。定理7.6 设<eq>w=f(z)</eq>在区域D内单叶解析,则(1)<eq>w=f(z)</eq>将D共形映射成区域<eq>G=f(D)</eq>(2)反函数<eq>z=f^{-1}(w)</eq>在区域G内单叶解析,且<eq>f^{-1}&#x27;(w_{0})=\frac{1}{f&#x27;(z_{0})}.</eq><eq>(z_{0}\in D,w_{0}=f(z_{0})\in G)</eq></td><td></td></tr></table>

## 第7章 共形映射

## 2. 分式线性变换

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>分式线性变换的共形性</td><td>定义7.3 二曲线在无穷远点处的交角为<eq>\alpha</eq>,就是指它们在反演变换下的像曲线在原点处的交角为<eq>\alpha</eq>.定理7.7 分式线性变换在扩充<eq>z</eq>平面上是共形的.</td><td></td></tr><tr><td>分式线性变换的保交比性</td><td>定义7.4 扩充平面上有顺序的四个相异点<eq>z_{1},z_{2},z_{3},z_{4}</eq>构成下面的量,称为它们的交比,记为<eq>(z_{1},z_{2},z_{3},z_{4})</eq><eq>(z_{1},z_{2},z_{3},z_{4})=\frac{z_{4}-z_{1}}{z_{4}-z_{2}}:\frac{z_{3}-z_{1}}{z_{3}-z_{2}}</eq>.定理7.8 在分式线性变换下,四点的交比不变.定理7.9 设分式线性变换将扩充<eq>z</eq>平面上的三个相异点<eq>z_{1},z_{2},z_{3}</eq>指定为<eq>w_{1},w_{2},w_{3}</eq>,则此分式线性变换就被唯一的确定,并且可以写成<eq>\frac{w-w_{1}}{w-w_{2}}:\frac{w_{3}-w_{1}}{w_{3}-w_{2}}=\frac{z-z_{1}}{z-z_{2}}:\frac{z_{3}-z_{1}}{z_{3}-z_{2}}</eq></td><td>当四点中有一点为<eq>\infty</eq>时,应将包含此点的项用1代替,例如<eq>z_{1}=\infty</eq>时,即有<eq>(\infty,z_{2},z_{3},z_{4})=\frac{1}{z_{4}-z_{2}}:\frac{1}{z_{3}-z_{2}}</eq>亦即先视<eq>z_{1}</eq>为有限,再令<eq>z_{1}\rightarrow\infty</eq>取极限而得.</td></tr><tr><td>分式线性变换的保圆周(圆)性</td><td>定理7.10 分式线性变换将平面上的圆周(直线)变为圆周或直线.</td><td>当<eq>\gamma</eq>或<eq>\Gamma=L(\gamma)</eq>为直线时,其所界的圆是以它为边界的两个半平面.</td></tr><tr><td>分式线性变换的保对称点性</td><td>定义7.5 <eq>z_{1},z_{2}</eq>关于圆周<eq>\gamma:|z-a|=R</eq>对称是指<eq>z_{1},z_{2}</eq>都在过圆心<eq>a</eq>的同一条射线上,且合<eq>|z_{1}-a||z_{2}-a|=R^{2}</eq>.定理7.11 扩充<eq>z</eq>平面上两点<eq>z_{1},z_{2}</eq>关于圆周<eq>\gamma</eq>对称的充要条件是,通过<eq>z_{1},z_{2}</eq>的任意圆周都与<eq>\gamma</eq>正交.定理7.12 设扩充<eq>z</eq>平面上两点<eq>z_{1},z_{2}</eq>关于圆周<eq>\gamma</eq>对称,<eq>w=L(z)</eq>为一分式线性变换,则<eq>w_{1}=L(z_{1}),w_{2}=L(z_{2})</eq>两点关于圆周<eq>\Gamma=L(\gamma)</eq>为对称.</td><td>I.规定圆心<eq>a</eq>与点<eq>\infty</eq>也是关于<eq>\gamma</eq>为对称的.II.由定义即知,<eq>z_{1},z_{2}</eq>关于圆周<eq>\gamma:|z-a|=R</eq>对称,必须且只须<eq>z_{2}-a=\frac{R^{2}}{(z_{1}-a)}</eq></td></tr><tr><td>分式线性变换的应用</td><td>1.把上半z平面共形映成上半w平面的分式线性变换可以写成:<eq>w=\frac{az+b}{cz+d}</eq>其中a,b,c,d∈R且满足条件ad-bc&gt;0.2.将上半平面Im z&gt;0共形映成单位圆|w|&lt;1,且将上半平面一点z=a(Im a&gt;0)映成w=0的分式线性变换为: <eq>w=e^{i\beta}\frac{z-a}{z-\bar{a}}(|a|&lt;1)</eq> 其中β为实数.3.将单位圆|z|&lt;1共形映射成单位圆|w|&lt;1,并使一点z=a(|a|&lt;1)变到w=0的分式线性变换为: <eq>w=e^{i\beta}\frac{z-a}{1-\bar{a}z}(|a|&lt;1)</eq> 其中,β为实数.</td><td></td></tr><tr><td colspan="3">3.共形映射的黎曼存在定理和边界对应定理</td></tr><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>黎曼存在定理</td><td>定理7.13(黎曼存在与唯一性定理)扩充z平面上的单连通区域D,其边界点不止一点,则有一个在D内的单叶解析函数w=f(z),它将D共形映射成单位圆|w|&lt;1;且当符合条件f(a)=0,f′(a)&gt;0,(a∈D)时,这种函数f(z)就只有一个.</td><td>I.唯一性条件<eq>f(a)=0,f'(a)&gt;0(a\in D)</eq>的几何意义是:指定a∈D,变成单位圆的圆心,而在点a的旋转角<eq>arg f'(a)=0</eq>.它依赖于三个实参数.II.在将单连通区域D共形映射成单连通区域G的一般情形,唯一性条件可表成<eq>f(a)=b,\arg f'(a)=\alpha</eq>.其中a∈D,b∈G,而α为实参数.在D,G的边界均是周线的情形,唯一性条件也可表成<eq>f(a)=b,f(\xi)=\eta</eq>其中a∈D,b∈G,ξ为D之边界点,η为G之边界点.III.从上述情形,唯一性条件还可表成<eq>f(\xi_i)=\eta_i(i=1,2,3)</eq>其中ξi及ηi分别是D及G的边界上指定的三点(但绕行方向应一致).区域的边界点的位置可用一个实参数来确定.</td></tr></table>

## 第7章 共形映射

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>边界对应定理</td><td>定理7.14(边界对应定理)设(1)有界单连通区域<eq>D</eq>与<eq>G</eq>的边界分别为周线<eq>C</eq>与<eq>\Gamma</eq>;(2)<eq>w=f(z)</eq>将<eq>D</eq>共形映射成<eq>G</eq>.则<eq>f(z)</eq>可以扩张成<eq>F(z)</eq>,使在<eq>D</eq>内<eq>F(z)=f(z)</eq>,在<eq>\overline{D}=D+C</eq>上<eq>F(z)</eq>连续并将<eq>C</eq>双方单值且双方连续地变成<eq>\Gamma</eq>.定理7.15(边界对应定理的逆定理,判断解析函数单叶性的充分条件)设单连通区域<eq>D</eq>及<eq>G</eq>,分别是两条周线<eq>C</eq>与<eq>\Gamma</eq>的内部,且设函数<eq>w=f(z)</eq>满足下列条件:(1)<eq>w=f(z)</eq>在区域<eq>D</eq>内解析,在<eq>D+C</eq>上连续;(2)<eq>w=f(z)</eq>将<eq>C</eq>双方单值地变成<eq>\Gamma</eq>.则(1)<eq>w=f(z)</eq>在<eq>D</eq>内单叶;(2)<eq>G=f(D)</eq>(从而<eq>w=f(z)</eq>将<eq>D</eq>共形映射成<eq>G</eq>).</td><td></td></tr></table>


4. 重点、难点与考点


<table><tr><td>重点</td><td>分式线性变换及应用,黎曼存在定理,边界存在定理.</td></tr><tr><td>难点</td><td>黎曼存在定理,边界存在定理.</td></tr><tr><td>考点</td><td>分式线性变换及应用,黎曼存在定理.</td></tr></table>

## 本章教材习题全解

## (一)

1. 求 $w = z^2$ 在 $z = i$ 处的伸缩率和旋转角. 问此变换将经过点 $z = i$ 且平行于实轴正方向的曲线的切线方向变换成 $w$ 平面上哪一个方向? 并作图.

解:由 $f(z)=z^{2}$ 得 $f'(z)=2z,f'(i)=2i,$ 

故 $w = z^2$ 在 $z = \mathrm{i}$ 处的伸缩率 $= |f^{\prime}(\mathrm{i})| = 2$ ，旋转角 $= \arg f^{\prime}(\mathrm{i}) = \frac{\pi}{2}$ 又 $f(\mathrm{i}) = -1$ ，由导数 $f^{\prime}(\mathrm{i})$ 的辐角（旋转角）的几何意义可知，过 $z = \mathrm{i}$ 且平行于实轴正向的曲线的切线方向经过映射 $w = z^2$ 后变为过 $w = -1$ 且平行于虚轴（v轴）正向的曲线的切线方向（辐角增加 $\frac{\pi}{2}$ )，见图7-1所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/d518930f0fb5a8388d81f0723cb376b99ec6f1a93e3e87800509fb3d1707b485.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/dfe22251f742c5cf134053b6266d69fbd7058e24b3317e9c9485edd23e6d1ab7.jpg)



图7-1


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/41de11604ddc3d50b433fcdde3a907f9ee7b7174049c50f23892813aa1781362.jpg)


2. 试利用保域定理 7.1 简捷地证明第二章习题(一)6(3)、(4).

证明: 假设 $f(z)$ 在 D 内不恒为常数, 由保域定理知 $f(D)$ 为一区域, 这与 $|f(z)|$ 在 D 内为常数矛盾, 第二章习题(一)6(3)证毕.

同样假设 $f(z)$ 在 $D$ 内不恒为常数，由保域定理知 $f(D)$ 为一区域，这与 $\operatorname{Re} f(z)$ 或 $\operatorname{Im} f(z)$ 在 $D$ 内为常数矛盾，第二章习题(一)6(4)证毕.

3. 在整线性变换 $w = \mathrm{i}z$ 下，下列图形分别变成什么图形？

(1) 以 $z_{1} = \mathrm{i}, z_{2} = -1, z_{3} = 1$ 为顶点的三角形；

(2) 闭圆 $\left| z-1 \right| \leqslant 1.$ 

解:(1) 因映射 $w = iz = ze^{\frac{\pi}{2}i}$ 为一旋转变换(旋转角为 $\frac{\pi}{2}$ , 这一结论也可由 $\frac{dw}{dz} = i$ 得到), 所以它将以 $z_{1} = i, z_{2} = -1, z_{3} = 1$ 为顶点的三角形映射为以 $w_{1} = -1, w_{2} = -i, w_{3} = i$ 为顶点的三角形(即原图形绕原点旋转 $\frac{\pi}{2}$ 即可);

(2) 将闭圆域 $\left| z-1 \right| \leqslant 1$ 映射为闭圆域 $\left| w-i \right| \leqslant 1$ 

(原图形绕原点旋转 $\frac{\pi}{2}$ 即可).

4. 下列各题中，给出了三对对应点 $z_{1} \leftrightarrow w_{1}, z_{2} \leftrightarrow w_{2}, z_{3} \leftrightarrow w_{3}$ 的具体数值，写出相应的分式线性变换，并指出此变换把通过 $z_{1}, z_{2}, z_{3}$ 的圆周的内部，或直线左边（顺着 $z_{1}, z_{2}, z_{3}$ 观察）变成什么区域.  
(1) $1 \leftrightarrow 1, i \leftrightarrow 0, -i \leftrightarrow -1$ ; (2) $1 \leftrightarrow \infty, i \leftrightarrow -1, -1 \leftrightarrow 0$ ;  
(3) $\infty \leftrightarrow 0, i \leftrightarrow i, 0 \leftrightarrow \infty$ ; (4) $\infty \leftrightarrow 0, 0 \leftrightarrow 1, 1 \leftrightarrow \infty$ .

解:(1)所求线性变换为 $(1,i,-i,z)=(1,0,-1,w)$ 即 $w=\frac{(1+i)(z-i)}{1+z+3i(1-z)}.$ 

(2) 因 $1 \leftrightarrow \infty, -1 \leftrightarrow 0$ , 故可设线性变换 $w = k \cdot \frac{z + 1}{z - 1}$ . 又因 $i \leftrightarrow -1$ , 故 $-1 = k \cdot \frac{i + 1}{i - 1} \Rightarrow k = -i$ , 故 $w = \frac{i(z + 1)}{1 - z}$ .

(3) 因 $\infty \leftrightarrow 0, 0 \leftrightarrow \infty$ , 故可设线性变换 $w = k \cdot \frac{1}{z}$ . 又 $i \leftrightarrow i$ , 故 $i = k \cdot \frac{1}{i} \Rightarrow k = -1$ , 故 $w = -\frac{1}{z}$ .

(4) 因 $\infty \leftrightarrow 0, 1 \leftrightarrow \infty$ , 故可设线性变换 $w = \frac{k}{z - 1}$ . 又因 $0 \leftrightarrow 1$ , 故 $1 = \frac{k}{0 - 1} \Rightarrow k = -1$ , 故 $w = \frac{1}{1 - z}$ .

5. $z$ 平面上有三个互相外切的圆周, 切点之一在原点, 函数 $\omega = \frac{1}{z}$ 将此三个圆周所围成的区域变成 $\omega$ 平面上什么区域?

解:设三个切点为 O, a, b, 则曲边三角形的三条曲边为 $\widehat{Ob}, ab, bO$ , 由于线性变换 $w = \frac{1}{z}$ 的保圆性, 所以在此变换下, 圆弧 $\widehat{Oa}, \widehat{ab}, \widehat{bO}$ 都变成了圆弧. 但 $z = 0 \rightarrow w = \frac{1}{z}w = \infty$ , 因 $\widehat{Oa}, \widehat{bO}$ 过原点 O, 所以它们变成了 w 平面上两条射线 $a' \infty$ 和 $b' \infty$ ; 因 $\widehat{ab}$ 不过原点 z = 0, 所以其像仍是半径为有限的圆弧; 同时, 由于线性变换 $w = \frac{1}{z}$ 的保角性, 故知两射线 $a' \infty$ 和 $b' \infty$ 都与圆弧 $\widehat{a'b'}$ 为半圆周. 故函数 $w = \frac{1}{z}$ 将题设三个圆周所围成的区域变成了 w 平面上由半圆周 $\widehat{a'b'}$ 和两条射线 $a' \infty, b' \infty$ 所围成的区域, 如图 7-2 所示.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/dc845ac6afc6a041a205f3b8210c8cd64279e1606301b888ccd6144f8a05f8cc.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/1728945c2997456f0d8403b1c4a6ed8004622a401d58e86f17598ecd6fe18869.jpg)



图7-2


6. 如 $w = \frac{az + b}{cz + d}$ 将单位圆周变成直线, 其系数应满足什么条件?

解:为使分式线性函数 $w=\frac{az+b}{cz+d}$ 不为常数,应有 $ad-bc\neq0$ .

其次, 若使 $z$ 平面上的圆周 $|z| = 1$ 变成 $w$ 平面上的直线, 必使 $w$ 平面上的圆周通过无穷远点 $\infty$ , 即直线过无穷远点, 因而在 $w$ 平面上对应点 $z$ 必过点 $-\frac{d}{c}$ , 且 $|z| = \left| -\frac{d}{c} \right| = 1$ , 所以

$$
a d - b c \neq 0, | c | = | d |
$$

是系数应满足的条件.

7. 分别求将上半 $z$ 平面 $\operatorname{Im} z > 0$ 共形映射成单位圆 $|w| < 1$ 的分式线性变换 $w = L(z)$ , 使符合条件:

(1) $L(\mathrm{i}) = 0, L'(\mathrm{i}) > 0$ ; 

(2) $L(i)=0,\arg L'(i)=\frac{\pi}{2}.$ 

解: 由教材中例 7.7, 可设 $a = \mathrm{i}$ , 故 $\bar{a} = \bar{\mathrm{i}} = -\mathrm{i}$ , 所以可设所求将上半 $z$ 平面保形变换成单位圆, 使 $\mathrm{i} \to 0$ 的线性变换为

$$
L (z) = k \cdot \frac {z - \mathrm{i}}{z + \mathrm{i}}.
$$

(1) $L^{\prime}(\mathrm{i}) = L^{\prime}(z)\bigg|_{z = \mathrm{i}} = k\left(\frac{z - \mathrm{i}}{z + \mathrm{i}}\right)^{\prime}\bigg|_{z = \mathrm{i}} = -k\cdot \frac{\mathrm{i}}{2} >0$ ，故 $k = \mathrm{i}$ ，从而

$$
w = \mathrm{i} \cdot \frac {z - \mathrm{i}}{z + \mathrm{i}}.
$$

(2) 设 $k = \mathrm{e}^{\mathrm{i}\theta}$ , 则 $L^{\prime}(\mathrm{i}) = \mathrm{e}^{-\mathrm{i}\theta} \cdot \frac{\mathrm{i}}{2} = \mathrm{e}^{\mathrm{i}(\theta + \frac{3}{2}\pi)} \cdot \frac{1}{2}$ , 故由 $\theta + \frac{3}{2}\pi = \frac{\pi}{2}, \theta = -\pi$ 得

$$
w = - \frac {z - \mathrm{i}}{z + \mathrm{i}} = \frac {\mathrm{i} - z}{\mathrm{i} + z}.
$$

8. 分别求将单位圆 $|z| < 1$ 共形映射成单位圆 $|w| < 1$ 的分式线性变换 $w = L(z)$ , 使符合条件:

(1) $L\left(\frac{1}{2}\right)=0,L(1)=-1;$ 

(2) $L\left(\frac{1}{2}\right)=0,\arg L'\left(\frac{1}{2}\right)=-\frac{\pi}{2}.$ 

解:由教材中例7.8可知,将单位圆 $|z|<1$ ,保形变换成单位圆 $|w|<1$ ,使 $\frac{1}{2}\leftrightarrow0$ 的线性变换为

$$
w = k \cdot \frac {z - \frac {1}{2}}{z - \frac {1}{\frac {1}{2}}} = k \cdot \frac {z - \frac {1}{2}}{z - 2}.
$$

(1) 因为 $L(1) = -1$ ，有 $-1 = k \cdot k \frac{1 - \frac{1}{2}}{1 - 2}$ ，即 k = 2，所以 $w = \frac{2z - 1}{z - 2}$ .

(2) 设 $k = \mathrm{e}^{\mathrm{i}\theta}$ , 有

$$
L ^ {\prime} (z) \Big | _ {z = \frac {1}{2}} = \mathrm{e} ^ {\mathrm{i} \theta} \cdot \frac {2 z - 1}{z - 2} \Big | _ {z = \frac {1}{2}} = \frac {4}{9} \mathrm{e} ^ {\mathrm{i} (\theta + \pi)}
$$

故 $\theta + \pi = -\frac{\pi}{2}$ , 即 $\theta = -\frac{3}{2}\pi$ , 所以 $w = i \cdot \frac{2z - 1}{z - 2}$ .

9. 求出将圆 $|z - 4\mathrm{i}| < 2$ 变成半平面 $v > u$ 的共形映射，使得圆心变到-4，而圆周上的点2i变到 $\omega = 0$ 

解:(法一) 将 w 平面内的半平面 v > u 旋转 $-\frac{\pi}{4}$ 即得上半平面, 即旋转变换 $w_{1} = w e^{-\pi i/4}$ 将半平面 v > u 映射成上半平面 $\mathrm{Im}(w_{1}) > 0$ , 其逆变换 $w = w_{1} e^{\pi i/4}$ 将上半平面 $\mathrm{Im}(w_{1}) > 0$ 映射为半平面 v > u.

平移与伸缩变换 $z_{1} = \frac{1}{2} (z - 4\mathrm{i})$ 

将圆域 $|z - 4\mathrm{i}| < 2$ 映射为圆域 $|z_{1}| < 1$ ，而上半平面 $\operatorname{Im}(w_1) > 0$ 到单位圆 $|z_1| < 1$ 的变换为 $z_{1} = \mathrm{e}^{\mathrm{i}\theta}\frac{w_{1} - \lambda}{w_{1} - \bar{\lambda}} (\theta$ 为实数， $\operatorname {Im}(\lambda) > 0)$ 

或 $w_{1} = \frac{\bar{\lambda}z_{1} - \mathrm{e}^{\mathrm{i}\theta}\lambda}{z_{1} - \mathrm{e}^{\mathrm{i}\theta}}$ 

复合上述变换得 $w = e^{\pi i/4} \left( \frac{\bar{\lambda} \frac{z - 4i}{2} - e^{i\theta} \lambda}{\frac{z - 4i}{2} - e^{i\theta}} \right)$ 

① 

这就是把圆域 $|z - 4\mathrm{i}| < 2$ 映射成半平面 $v > u$ 的分式线性变换 $\omega(z)$ . (如图7-3所示)

由条件 $w(4\mathrm{i}) = -4, w(2\mathrm{i}) = 0$ 得

$$
\begin{array}{r l} \lambda \mathrm{e} ^ {\pi \mathrm{i} / 4} & = - 4 \Rightarrow \lambda = - 2 \sqrt {2} (1 - \mathrm{i}), \\ \mathrm{e} ^ {\frac {\pi}{4} \mathrm{i}} \left(\frac {- \bar {\lambda} \mathrm{i} - \mathrm{e} ^ {\mathrm{i} \theta} \lambda}{- \mathrm{i} - \mathrm{e} ^ {\mathrm{i} \theta}}\right) & = 0 \Rightarrow - \bar {\lambda} \mathrm{i} = \mathrm{e} ^ {\mathrm{i} \theta} \lambda \\ \mathrm{e} ^ {\mathrm{i} \theta} & = \frac {- \bar {\lambda} \mathrm{i}}{\lambda} = 1. \end{array}
$$

取 $\theta = 0$ ，于是将 $\lambda = -2\sqrt{2}(1 - \mathrm{i})$ （或 $-4\mathrm{e}^{-\frac{\pi}{4}\mathrm{i}}),\theta = 0$ 代入 ① 即得所求的分式线性变换为

$$
w = - 4 \mathrm{i} \cdot \frac {z - 2 \mathrm{i}}{z - 2 (1 + 2 \mathrm{i})}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/829bde1eee2812cbc6b69ceceb2dffa6d6b2146685383d08029f99499aaf896a.jpg)


## 第7章 共形映射


图7-3


（法二）已知 $z = 4\mathrm{i}\leftrightarrow w = -4,z = 2\mathrm{i}\leftrightarrow w = 0.$ 由线性变换的保对称点性可见 $z = \infty \leftrightarrow w = -4\mathrm{i}.$ 由此仍可求得所求变换.

（法三）设 $z_0$ 为圆周 $|z - 4\mathrm{i}| = 2$ 上的一点，且 $L(z_0) = \infty$ ，于是所求变换可设为 $w = k\frac{z - 2\mathrm{i}}{z - z_0}$ . 再由题设条件 $L(4\mathrm{i}) = -4$ ，而由保对称点性 $L(\infty) = -4\mathrm{i}$ . 解此二元方程组，即得 $k = -4\mathrm{i}, z_0 = 2(1 + 2\mathrm{i})$ 

10. 求出将上半 $z$ 平面 $\operatorname{Im} z > 0$ 共形映射成圆 $|w| < R$ 的分式线性变换 $w = L(z)$ , 使符合条件 $L(\mathrm{i}) = 0$ ; 如果再要求 $L'(\mathrm{i}) = 1$ , 此变换是否存在?

解:由线性变换的保对称点性及保交比性有

$$
(0, \infty , R e ^ {i a}, w) = (i, - i, 0, z)
$$

由此可得所求线性变换为 $w = 2i \frac{z - i}{z + i}$ .

因需要 $L'(i)=1$ ，

$$
L ^ {\prime} (\mathrm{i}) = L ^ {\prime} (z) \left| _ {z = \mathrm{i}} = \left(R \mathrm{e} ^ {\mathrm{i} \theta} \cdot \frac {z - \mathrm{i}}{z + \mathrm{i}}\right) ^ {\prime} \right| _ {z = \mathrm{i}} = - \frac {\mathrm{i}}{2} R \mathrm{e} ^ {\mathrm{i} \theta} = \frac {1}{2} R \mathrm{e} ^ {\mathrm{i} (\theta + \frac {3}{2} \pi)} = 1.
$$

所以 $\theta +\frac{3}{2}\pi = 0,R = 2$ ，即 $\theta = -\frac{3}{2}\pi ,R = 2.$ 

11. 求将圆 $|z| < \rho$ 共形映射成圆 $|w| < R$ 的分式线性变换, 使 $z = a(|a| < \rho)$ 变成 $w = 0$ .

解: 已知 $z = a \leftrightarrow w = 0$ ，则由线性变换的保对称点性， $z = \frac{\rho^{2}}{\bar{a}} \leftrightarrow w = \infty$ ，并设 z = $\rho \leftrightarrow w = Re^{i\alpha}$ ，由此三对对应点即可决定 $w = L(z) = R\rho e^{i\alpha} \cdot \frac{z - a}{\rho^{2} - \bar{a}z}$ .

12. 求出圆 $|z| < 2$ 到半平面 $\operatorname{Re} w > 0$ 的共形映射 $w = f(z)$ , 使符合条件

$$
f (0) = 1 \quad \arg f ^ {\prime} (0) = \frac {\pi}{2}.
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/384335eab20079d6e8504a92c8da02ad3a39660b9441177a97d7dca2e184435a.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/9468f2d3b071bd589a0cee966f8fd7ff71176cbef9c2e6b973cb903a275ce902.jpg)


## 第7章 共形映射

解:(1) 应用条件 $L(0)=1$ 并由图 7-4, 即可得 $\frac{z}{2}=e^{i\theta}\frac{w-1}{w+1}$ .

(2) 应用条件 $\arg L'(0) = \frac{\pi}{2}$ 即得 $e^{i\theta} = -i$ , 由此得到所求的保形变换为 $w = -\frac{z - 2i}{z + 2i}$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/cf3dc67d5ebb4411646dde7e116df4cc326061123dd29691d91b58b6dd3f01b3.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/b8182d033d868b98f51876f75fb2941a5e812c9329a82106012969e56d02bd8b.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/31aa2eec126d74417a26d9ece79cf918631fcd4df1de18668d7d45715deb9ff2.jpg)



图7-4


13. 试求以下各区域(除去阴影的部分)到上半平面的一个共形映射.

(1) $|z+i|<2,\mathrm{Im}z>0$ (图7-5).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/228e9cf92f6535b985f2f4e50aeef8dbd243b3b2dbfb5bb6f4893c66ccce4355.jpg)



图7-5


解:(1)作如下变换:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/19b092a22fdb5eefeeaf5e4322a6748d417c3dfa999004c3eae0596d681e163b.jpg)



图7-6


故所求变换为

$$
w = - \left(\frac {z + \sqrt {3}}{z - \sqrt {3}}\right) ^ {3}.
$$

## 第7章 共形映射

(2) $|z + \mathrm{i}| > \sqrt{2}, |z - \mathrm{i}| < \sqrt{2}$ (图7-7).

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/1157d0eca1ce88fcb90ac2ab7e81ebbf3725211ea67b63092bfa16b47cab85b7.jpg)



图7-7


解:(2)如图所示变换

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/eb09576f6a3f3e147095736f6d9e3116923c7f877ced684b6aa9f53799f59d13.jpg)



图7-8


故所求变换为 $w = -\mathrm{i}\left(\frac{z+1}{z-1}\right)^{2}$ .

(3) $|z| < 2, |z - 1| > 1$ (图7-9)

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/61bdb77fa00eddd18df56ad4507a2ff6cc43837852351c91db650101ef568458.jpg)



图7-9


## 第7章 共形映射

解：(3)

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/6b1f457d88f6758785acfd2a3e88d2f95ac72a6bc4d06f8314a7d3cc8e0e0462.jpg)



图7-10


故所求变换为 $w = e^{2\pi i \frac{z}{z-2}}$ .

14. 求出角形区域 $0 < \arg z < \frac{\pi}{4}$ 到单位圆 $|w| < 1$ 的一个共形映射.

解: 作如下变换:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/65a4b446ea127c4e354fcea3174f49577fc120d7c14e945836ce7825b9ead455.jpg)



图7-11


故所求变换为

$$
w = \frac {z ^ {4} - \mathrm{i}}{z ^ {4} + \mathrm{i}}
$$

15. 求出将上半单位圆变成上半平面的共形映射, 使 z = 1, -1, 0 分别变成 $w = -1, 1, \infty$ .

解：作如下变换：

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/403f8f11897027ee1ccb3fcf4db62dd3c5a2746b0d4707e9c5e4d262b9d8b933.jpg)



图7-12


故所求变换为

$$
w = - \frac {1}{2} \left(z + \frac {1}{z}\right)
$$

16. 求出第一象限到上半平面的共形映射, 使 $z = \sqrt{2} \mathrm{i}, 0, 1$ 对应地变成 $w = 0, \infty, -1$ .

解:作如下变换:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/e916261031028dfd08de2bf286d97e6bb430bc4f38e8b8486bf49ed1901c5429.jpg)



故所求的变换为



图7-13


$$
w = - \frac {z ^ {2} + 2}{3 z ^ {2}}
$$

17. 将扩充 z 平面割去 $1 + i$ 到 $2 + 2i$ 的线段后剩下的区域共形映射成上半平面.
解:作如下变换:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/1372f63367749369daaac98d56ae52bd439845652b34063c67961df7d179d7de.jpg)



图7-14


故所求变换为

$$
w = \sqrt {\frac {(1 + \mathrm{i}) - z}{z - (2 + 2 \mathrm{i})}}
$$

18. 将单位圆割去 0 到 1 的半径后剩下的区域共形映射成上半平面.
解:作如下变换:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/de7984a21a4aa0f6675711813a5052d3d89064969dfe40f16ea4807d5712eee5.jpg)



图7-15


故所求的变换为

$$
w = \left(\frac {\sqrt {z} + 1}{\sqrt {z} - 1}\right) ^ {2}
$$

故所求变换为

19. 将一个从中心起沿实轴上的半径割开了的单位圆共形映射成单位圆, 使符合条件: 割缝上岸的 1 变成 1 , 割缝下岸的 1 变成 -1 , 0 变成 -i .

解:作如下变换:

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/eefd1be314b63169dfb0ff4b2140e75a36e2e17ae15769e1095a46725b66d4e2.jpg)



图7-16


$$
w = \frac {z + 1 + 2 \mathrm{i} \sqrt {z}}{\mathrm{i} (z + 1) + 2 \sqrt {z}}
$$

## (二)

1. 证明定理7.3.(只须就 $z_0 = 0$ 的情形证明)

提示:不妨假设 $f(0)=0$ , 否则, 代替 $f(z)$ 总可以考虑 $F(z)=f(z)-f(0)$ , 而 $F(0)=0, F'(0)=f'(0)\neq0$ ; 接着可以应用儒歇定理.

证明:(1)不妨假设 $f(0)=0$ , 由于 $f'(0)\neq0$ . 故 z=0 是 $f(z)$ 的一级零点. 又由于不恒为零的解析函数 $f(z)$ 零点的孤立性, 存在 r>0, 使 $f(z)$ 在闭圆 $|z| \leqslant r$ 上解析. 在圆周

$C: |z| = r$ 上 $f(z) \neq 0$ , 且 $|f(z)| \geqslant m > 0$ . $(m = \min_{z \in C} |f(z)|)$ 

① 

(2) 因 $f(z)$ 在点 z=0 连续，对 $\forall \varepsilon > 0$ ，存在 $\delta > 0$ ，使当 $|z| < \delta < r$ 时，

$$
\mid f (z) \mid <   m \quad (\mid z \mid <   \delta)\tag{②}
$$

(3) 于是, $w = f(z)$ 在邻域 $|z| < \delta$ 内单叶,否则,设在 $|z| < \delta$ 内存在异于

0 的两点, $z_{1}\neq z_{2}$ ,有 $f(z_{1})=f(z_{2})=w_{0}\neq0,\quad|w_{0}|<m.$ 

③ 

于是在 $C: |z| = \gamma$ 上 $|f(z)| \geqslant m > |w_0| = |-w_0|$ . 而由儒歇定理

$$
N (f (z) - w _ {0}, C) = N (f (z), C) = 1,
$$

这与 $f(z) - w_0 = 0$ 在 $|z| < \delta < \gamma$ 内的解是 $z_{1}, z_{2}$ 矛盾.

2. 如果单叶解析函数 $w = f(z)$ 把 $z$ 平面上可求面积的区域 $D$ 共形映射成 $w$ 平面上的区域 $G$ , 试证 $G$ 的面积

$$
A = \iint_ {G} | f ^ {\prime} (z) | ^ {2} \mathrm{d} x \mathrm{d} y, (z = x + \mathrm{i} y).
$$

证明:由题设, $w=f(z)$ 在点 $z\in D$ 的伸缩率为 $|f'(z)|$ 满足

$$
0 \neq | f ^ {\prime} (z) | ^ {2} = \left| \begin{array}{c c} u _ {x} & u _ {y} \\ v _ {x} & v _ {y} \end{array} \right| = \frac {\partial (u , v)}{\partial (x , y)},
$$

故 $A = \iint_{G} \mathrm{d}u \mathrm{d}v = \iint_{G} |f'(z)| \mathrm{d}x |f'(z)| \mathrm{d}y = \iint_{G} |f'(z)|^2 \mathrm{d}x \mathrm{d}y.$ 

3. 试证: $w = z + \frac{1}{z}$ 把圆周 $|z| = c$ 变成椭圆周

$$
u = \left(c + \frac {1}{c}\right) \cos \theta , v = \left(c - \frac {1}{c}\right) \sin \theta (0 \leqslant \theta \leqslant 2 \pi).
$$

证明: 圆周 $\left| z \right| = c$ 的参数方程为 $z = c e^{i\theta}, 0 \leqslant \theta \leqslant 2\pi$ ，在映射 $w = z + \frac{1}{z}$ 下像曲线参数方程为

$$
w = c \mathrm{e} ^ {\mathrm{i} \theta} + \frac {1}{c \mathrm{e} ^ {\mathrm{i} \theta}} = \left(c + \frac {1}{c}\right) \cos \theta + \mathrm{i} \left(c - \frac {1}{c}\right) \sin \theta (0 \leqslant \theta \leqslant 2 \pi)
$$

即像曲线为椭圆

$$
u = \left(c + \frac {1}{c}\right) \cos \theta , v = \left(c - \frac {1}{c}\right) \sin \theta (0 \leqslant \theta \leqslant 2 \pi)
$$

4. $w = \frac{\mathrm{i}}{z}$ 把半带形

$$
\mathrm{Re} z > 0, 0 <   \mathrm{Im} z <   1
$$

变成什么？

解: 变成 w 平面上的 Re $w > 0$ , $\left| w - \frac{1}{2} \right| > \frac{1}{2}$ , Im w > 0 的区域.

5. 求分式线性变换 $w = L(z)$ ，使点 1 变到 $\infty$ ，点 i 是二重不动点.

解: 因 $1 \rightarrow \infty$ , 则可设 $w = \frac{az + b}{z - 1}$ , 故 c = 1, d = -1.

又因 i 为 $w = L(z)$ 之二重不动点，由教材中例 7.4 知，当 $\Delta = (a - d)^{2} + 4bc =$ i时，有一个二重不动点 $z=\frac{a-d}{2c}$ ，故知 $a=-1+2i, b=1$ ，故所求线性变换为 $w = L(z) = \frac{(2i-1)z+1}{z-1}.$ 

6. 证明:有二相异有限不动点 p, q 的分式线性变换可写成

$$
\frac {w - p}{w - q} = k \frac {z - p}{z - q}, k \text {是非零复常数.}
$$

证明: 设 $w = L(z)$ 为所求线性变换, 除题设外还可设 $w_{0} = L(z_{0})$ , 必然 $z_{0} \neq w_{0}$ 且 $z_{0} \neq p, z_{0} \neq q, w_{0} \neq p, w_{0} \neq q$ , 除非 $w = L(z)$ 为恒等变换, 再由三对对应点唯一确定一个线性变换, 就可得到证明.

7. 证明: 只有一个不动点(二重有限) $p$ 的分式线性变换可写成

$$
\frac {1}{w - p} = \frac {1}{z - p} + k, k \text {是非零复常数.}
$$

证明: 设所求线性变换为

$$
w = \frac {a z + b}{c z + d} (a d - b c \neq 0)\tag{①}
$$

其不动点 $z$ 满足方程

$$
c z ^ {2} - (a - d) z - b = 0 (c \neq 0)\tag{②}
$$

② 的二根设为 $p, q$ , 则

$$
c p ^ {2} - (a - d) p - b = 0
$$

$$
c q ^ {2} - (a - d) q - b = 0
$$

由 ① 得

$$
b - d p = - p (a - c p)\tag{①'}
$$

由 ② 得

$$
b - d q = - q (a - c q)\tag{②'}
$$

于是 $w - p = \frac{az + b}{cz + d} -p = \frac{(a - cp)z + b - dp}{cz + d}$ 

$$
\stackrel {① ^ {\prime}} {=} \frac {(a - c p) (z - p)}{c z + d}\tag{③}
$$

同理

$$
w - q = \frac {(a - c q) (z - q)}{c z + d}\tag{④}
$$

1) 若 $p \neq q$ ，则线性变换可写成

$$
\frac {w - p}{w - q} = k \frac {z - p}{z - q} (k = \frac {a - c p}{a - c q}).
$$

2) 当 p = q 时，由③有 $\frac{1}{w - p} = \frac{1}{a - cp} \frac{cz + d}{z - p}$ $= \frac{d + cp}{a - cp} \cdot \frac{1}{z - p} + \frac{c}{a - cp}.$ 

⑤ 

但此时由 ②, 必有 $p (= q) = \frac{a - d}{2c}$ 

$$
d + c p = \frac {a + d}{2}, \frac {c}{a - c p} = \frac {2 c}{a + d}.
$$

代入 ⑤ 即有 $\frac{1}{w - p} = \frac{1}{z - p} + k\left(k = \frac{2c}{a + d}\right)$ .

8. 证明: 以 p, q 为对称点的圆周的方程为

$$
\left| \frac {z - p}{z - q} \right| = k > 0,
$$

当 k=1 时, 退化为以 p,q 为对称点的直线.

证明:考虑线性变换 $w=\frac{z-p}{z-q}$ 

由于线性变换的保圆周性, 圆周 $|w|=k$ 的原像 $\left|\frac{z-p}{z-q}\right|=k$ 是扩充 $z$ 平面上的圆周方程, 但当 $\gamma\neq1$ 时, $z=\infty$ 不满足此方程, 这时此方程就表示有限平面上的通常圆周.

因为题中线性变换分别把 $p \to 0, q \to \infty$ ，而 $w$ 平面上 0 与 $\infty$ 关于圆周 $|w| = k$ 对称，所以由线性变换的保对称性知：0 与 $\infty$ 的原像 $p$ 与 $q$ 关于 $|w| = k$ 的原像 $\left|\frac{z - p}{z - q}\right| = k$ 对称.

当 $k = 1$ 时， $\left|\frac{z - p}{z - q}\right| = k > 0$ 表示的扩充 $z$ 平面上的圆周就退化为以 $p,q$ 为对称点的直线.

9. 求分式线性变换

$$
w = \frac {a z + b}{c z + d}, a d - b c \neq 0
$$

使扩充 z 平面上由三圆弧所围成的三角形与扩充 w 平面上的直线三角形相对应的充要条件.

证明: 必要性: 若分式线性映射 $w = \frac{az + b}{cz + d}$ 使 z 平面上的由三圆弧所围成的三角形 ABC 与 w 平面上的直线三角形 $A'B'C'$ 相对应时, 必有 w 平面上的三直线通过 $w = \infty$ 点, 即三直线交于 $w = \infty$ 点, 因而对应的 z 平面上的三圆弧必交于一点 $z = -\frac{d}{c}$ (如图 7-17), 这就是必要条件.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/ef1d7c2d834e51253ad6690ca32d6f133f6e7cd27ccbc497d05942aafacec432.jpg)



图 7-17


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/ba2e8268330a86f3f0e598a42061839b3c40b02dca5bad8c52d2a3bbd828a2ba.jpg)


充分性: 如果当 w 平面上的某三圆弧交于一点 $z = -\frac{d}{c}$ 时, 则三圆周在分式线性函数 $w = \frac{az + b}{cz + d}$ 映射下, 其像必是过 $w = \infty$ 点的三直线, 因而曲线三角形 ABC 被映射成直线三角形 $A'B'C'$ . 即 w 平面上的某三圆周交于一点 z = - $\frac{d}{c}$ 也是三角形 ABC 映射成三角形 $A'B'C'$ 的充分条件.

10. 设函数 $w = f(z)$ 在 $|z| < 1$ 内解析, 且是将 $|z| < 1$ 共形映射成 $|w| < 1$ 的分式线性变换. 试证

(1) $|f'(z)| = \frac{1 - |f(z)|^2}{1 - |z|^2} (|z| < 1);$ 

(2) $|f'(a)| = \frac{1}{1 - |a|^2}$ , 

其中 a 在单位圆 $\left| z \right| < 1$ 内, $f(a) = 0$ .

提示:应用例 7.8.

证明:由题设,应有 $f(z)=\mathrm{e}^{\mathrm{i}\theta}\frac{z-a}{1-\bar{a}z}.$ 

欲证 $|f'(z)| = \frac{1 - |f(z)|^2}{1 - |z|^2},$ 

① 

只须证 $1 - |f(z)|^2 = |f'(z)| \cdot (1 - |z|^2)$ .

② 

而 $f^{\prime}(z) = \mathrm{e}^{\mathrm{i}\theta}\frac{1 - |a|^{2}}{(1 - \bar{a}z)^{2}}$ ，所以

$$
\mid f ^ {\prime} (z) \mid = \frac {1 - \mid a \mid^ {2}}{\mid 1 - \bar {a} z \mid^ {2}}\tag{③}
$$

$$
\begin{array}{r l} \text {又} | f (z) | ^ {2} & = f (z) \cdot \overline {{f (z)}} = \mathrm{e} ^ {\mathrm{i} \theta} \cdot \frac {z - a}{1 - \bar {a} z} \cdot \mathrm{e} ^ {- \mathrm{i} \theta} \frac {\bar {z} - \bar {a}}{1 - a \bar {z}} \\ & = \frac {z \bar {z} - \bar {a} z - a \bar {z} + | a | ^ {2}}{| 1 - \bar {a} z | ^ {2}}. \end{array}\tag{④}
$$

将 ④ 代入 ② 式, 并依 ③ 可得

$$
\begin{array}{r l} 1 - | f (z) | ^ {2} & = 1 - \frac {\bar {z} z - \bar {a} z - a \bar {z} + | a | ^ {2}}{| 1 - \bar {a} z | ^ {2}} \\ & = \frac {1 - | a | ^ {2}}{| 1 - \bar {a} z | ^ {2}} \cdot (1 - | z | ^ {2}) \\ & = | f ^ {\prime} (z) | (1 - | z | ^ {2}). \end{array}
$$

因而 ① 式得证.

将 $z$ 换成 $a$ ，并由 $f(a) = 0$ 便可证得 $\mid f'(a)\mid = \frac{1}{1 - \mid a\mid^2}.$ 

11. 若 $w = f(z)$ 是将 $|z| < 1$ 共形映射成 $|w| < 1$ 的单叶解析函数，且

$$
f (0) = 0, \arg f ^ {\prime} (0) = 0.
$$

试证: 这个变换只能是恒等变换, 即 $f(z) \equiv z$ .

提示:应用施瓦茨引理先证明 $f(z)=\mathrm{e}^{\mathrm{i}\alpha}z$ .

证明:由施瓦茨引理 $\left|f(z)\right|\leqslant\left|z\right|(\left|z\right|<1)$ ,

① 

$$
| z | = \left| f ^ {- 1} (w) \right| \leqslant \left| w \right| (\left| w \right| <   1).\tag{②}
$$

由 ①、②

$$
\mid f (z) \mid \equiv \mid z \mid , f (z) = \mathrm{e} ^ {\mathrm{i} a} z.\tag{③}
$$

再由条件 $\arg f'(0) = 0$ ，知 $\theta = 0$ ，即 $f(z) = z.$ 

12. 设函数 $w = f(z)$ 在 $|z| < 1$ 内单叶解析，且将 $|z| < 1$ 共形映射成 $|w| < 1$ ，试证 $w = f(z)$ 必是分式线性函数。

提示: 设 $f(0) = w_{0}$ , $|w_{0}| < 1$ . 由例 7.8 则可作出符合上题条件的变换.

证明: 设 $f(0) = w_{0}, |w_{0}| < 1$ ，则由教材中例 7.8，必有一线性变换 $\eta = L(w)$ ，它将 $|w| < 1$ 保形变换成 $|\eta| < 1$ ，且 $L(w_{0}) = 0$ ，即 $\eta = e^{i\theta} \frac{w - w_{0}}{1 - \overline{w}_{0} w}$ .

于是单叶解析函数 $\eta = L(w) = \eta (f(z))$ 就将 $|z| < 1$ 保形变换成 $|\eta| < 1$ , 且 $L(f(0)) = 0$ , 故由上题③式 $L(f(z)) = \mathrm{e}^{\mathrm{i}\theta}z$ , 由于线性变换的逆变换仍是线性变换. 所以 $w = f(z)$ 必是 $z$ 的线性函数, 即

$$
f (z) = \frac {- d \mathrm{e} ^ {\mathrm{i} \theta} z + b}{c \mathrm{e} ^ {\mathrm{i} \theta} z - a}
$$

13. 设在 $|z| < 1$ 内 $f(z)$ 解析, 且 $|f(z)| < 1$ ; 但 $f(a) = 0(|a| < 1)$ . 试证: 在 $|z| < 1$ 内,

$$
\mid f (z) \mid \leqslant \left| \frac {z - a}{1 - \bar {a} z} \right|.
$$

提示:应用例 7.8 及施瓦茨引理.

证明: $w = \varphi(z) = \frac{z - a}{1 - \bar{a}z}$ 在 $|z| < 1$ 内解析, 把 $|z| < 1$ 映为 $|w| < 1$ , 且 $\varphi(a) = 0$ , 它的反函数 $z = \varphi^{-1}(w)$ 在 $|w| < 1$ 内解析, 把 $|w| < 1$ 映为 $|z| < 1$ , 且 $\varphi^{-1}(0) = a$ . 于是复合函数 $F(w) = f[\varphi^{-1}(w)]$ 在 $|w| < 1$ 内解析, $|F(0)| = f[\varphi^{-1}(0)] = f(a) = 0$ , 当 $|w| < 1$ 时, $|F(w)| = |f[\varphi^{-1}(w)]| = |f(z)| < 1$ , 由施瓦茨引理, $|F(w)| \leqslant |w|$ , 即

$$
\mid f (z) \mid \leqslant \frac {\mid z - a \mid}{\mid 1 - \bar {a} z \mid}.
$$

14. 应用施瓦茨引理证明: 把 $|z| < 1$ 变成 $|w| < 1$ , 且把 $a(|a| < 1)$ 变成 0 的共形映射一定有下列形状

$$
w = \mathrm{e} ^ {\mathrm{i} \theta} \frac {z - a}{1 - \bar {a} z},
$$

这里 $\theta$ 是实常数.

证明: 同第 13 题证明. 当 $\left|F(w)\right|\leqslant\left|w\right|$ 取符号时, 即 $\left|F(w)\right|=\left|w\right|$ , 由施瓦茨引理另一结论, 有 $F(w)=\mathrm{e}^{\mathrm{i}\theta}w$ . 将

$$
w = \frac {z - a}{1 - \bar {a} z}   \text {与}   F (w) = f (\varphi^ {- 1} (w))   \text {代入}   F (w) = \mathrm{e} ^ {\mathrm{i} \theta} w
$$

得 $f(z) = w = \mathrm{e}^{\mathrm{i}\theta}\frac{z - a}{1 - \bar{a}z}.$ 

## 同步自测题及参考答案

## 同步自测题

1. 试作一单叶解析函数 $w = f(z)$ 把 $|z| < 1$ 映成 $|w| < 1$ ，并且使 $f(0) = \frac{1}{2}$ ， $f'(0) > 0$ .

2. 问线性变换 $w = \frac{z}{z - 1}$ 将闭单位圆 $|z| \leqslant 1$ 映成 $w$ 平面上的什么区域？

3. 试将线性变换 $w = \frac{3z + 4}{\mathrm{i}z - 1}$ 分解成为四个简单(线性)变换组合.

4. 试写出在线性变换

$$
w = \frac {z - i}{(2 - i) z - 1}\tag{①}
$$

下，直线 $C: \operatorname{Im} z = 0$ （实轴）的象 $\Gamma$ 的方程，并求 $w_0 = 2$ 关于 $\Gamma$ 的对称点.

## 参考答案

1. 解: 设 $w = f(z) = \mathrm{e}^{\mathrm{i}\theta} \frac{z - a}{1 - az} (|a| < 1)$ ，将 $|z| < 1$ 映成 $|w| < 1$ ，由 $f(0) = \frac{1}{2}$ ，得 $\frac{1}{2} = -a e^{\mathrm{i}\theta}$ ，

又 $f^{\prime}(z) = \mathrm{e}^{\mathrm{i}\theta}\cdot \frac{1 - |a|^{2}}{(1 - az)^{2}}$ ，故由 $f^{\prime}(0) > 0$ ，得 $\mathrm{e}^{\mathrm{i}\theta}(1 - |a|^2) > 0.$ 

但已知 $|a| < 1$ ，故 $\mathrm{e}^{\mathrm{i}\theta} = 1$ ，从而 $\theta = 0$ ，因此 $a = -\frac{1}{2}$ ，

故 $w = \frac{2z + 1}{z + 2}$ 即为所求.

2. 解: 由线性变换 $w = \frac{z}{z - 1}$ , 利用教材中公式 (7.4), 得到它的逆变换为 $z = \frac{w}{w - 1}$ , 故有

$$
\begin{array}{r l} & {\left| \frac {w}{w - 1} \right| = | z | \leqslant 1} \\ & {\Rightarrow | w | ^ {2} \leqslant | w - 1 | ^ {2} = (w - 1) (\overline {{{w}}} - 1)} \\ & {\qquad = | w | ^ {2} - (w + \overline {{{w}}}) + 1} \\ & {\Rightarrow w + \overline {{{w}}} \leqslant 1 \Rightarrow \frac {1}{2} (w + \overline {{{w}}}) \leqslant \frac {1}{2}} \\ & {\Rightarrow \mathrm{Re} (w) \leqslant \frac {1}{2}} \end{array}
$$

故所给线性变换 $w = \frac{z}{z - 1}$ 将单位闭圆 $|z| \leqslant 1$ 映成 $w$ 平面上的闭半平面 $\operatorname{Re}(w) \leqslant \frac{1}{2}$ ，即它将单位圆 $|z| < 1$ 保形变换成半平面 $\operatorname{Re}(w) < \frac{1}{2}$ ，并将单位圆周 $|z| = 1$ 一一地变为直线 $\operatorname{Re}(w) = \frac{1}{2}$ .

3. 解: $w = \frac{a}{c} + \frac{bc - ad}{c(cz + d)} = \frac{3}{i} + \frac{4i - 3(-1)}{i(iz - 1)}$ $= -(3 + 4i)\frac{1}{z + i} - 3i$ 

因此可以分解为 $z_{1} = z + \mathrm{i},z_{2} = \frac{1}{z_{1}},z_{3} = |3 + 4\mathrm{i}|z_{2} = 5z_{2},z_{4} = \mathrm{e}^{\mathrm{i}\alpha}z_{3}(\alpha =$ $\arctan \frac{4}{3}),z_5 = \mathrm{e}^{\mathrm{i}\pi}z_4,w = z_5 - 3\mathrm{i}$ 

4. 解: 因为 ① 的逆变换为

$$
z = \frac {w - \mathrm{i}}{(2 - \mathrm{i}) w - 1}\tag{②}
$$

故 $C: z - \bar{z} = 0$ 的象曲线 $\Gamma$ 的方程为

化简得

即

$$
\begin{array}{r l} & \frac {w - \mathrm{i}}{(2 - \mathrm{i}) w - 1} - \frac {\overline {{w}} + \mathrm{i}}{(2 + \mathrm{i}) \overline {{w}} - 1} = 0 \\ & w \overline {{w}} - (1 - \mathrm{i}) w - (1 + \mathrm{i}) \overline {{w}} + 1 = 0 \\ & | w - (1 + \mathrm{i}) | = 1 \end{array}\tag{③}
$$

又因为 $w_{0}=2$ 的原象为(代入②)

$$
z _ {0} = \frac {2 - \mathrm{i}}{2 (2 - \mathrm{i}) - 1} = \frac {8 + \mathrm{i}}{1 3}
$$

而 $z_0$ 关于 $C: \operatorname{Im} z = 0$ 的对称点为 $z_1 = \bar{z}_0 = \frac{8 - \mathrm{i}}{13}$ ; 所以由线性变换的保对称点性知, $w_0$ 关于 $\Gamma$ 的对称点 $w_1$ 就是 $z_1$ 的像.

即由 ① 式

$$
w _ {1} = \frac {z _ {1} - \mathrm{i}}{(2 - \mathrm{i}) z _ {1} - 1} = \frac {8 - \mathrm{i} - 1 3 \mathrm{i}}{(2 - \mathrm{i}) (8 - \mathrm{i}) - 1 3} = \frac {3 + \mathrm{i}}{2}
$$

或直接由公式(7.5) $^{'}$ 

$$
w _ {1} - (1 + \mathrm{i}) = \frac {1 2}{2 - (1 + \mathrm{i})} = \frac {1}{1 + \mathrm{i}} = \frac {1 - \mathrm{i}}{2}
$$

同样可得 $w_{1}=\frac{3+i}{2}$ .

# 第8章 解析延拓

# 本章知识结构及内容小结

【本章知识结构】

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/7024565032cf1804ad044117788582e4fcb46b650e804f165c8936e0042a10a4.jpg)


## 【本章内容小结】

1. 解析延拓的概念与幂级数延拓

<table><tr><td>名称</td><td>内容</td></tr><tr><td>解析延拓的概念</td><td>定义8.1 设函数<eq>f(z)</eq>在区域D内解析,考虑一个包含D的更大区域G,如果存在函数<eq>F(z)</eq>在G内解析,并且在D内<eq>F(z)=f(z)</eq>,则称函数<eq>f(z)</eq>可以解析延拓到G内,并称<eq>F(z)</eq>为<eq>f(z)</eq>在区域G内的解析延拓.定义8.2 设D是一区域,<eq>f(z)</eq>是D内的单值解析函数,这种区域和函数的组合称为一个解析函数元素,记成<eq>\{D,f(z)\}</eq>;两个解析函数元素当且仅当其区域重合,而且在其上对应的函数值相等时,则称是恒等的.定理8.1 (相交区域的解析延拓原理) 设<eq>\{D_1,f_1(z)\},\{D_2,f_2(z)\}</eq>为两个解析函数元素,符合于(1)区域<eq>D_1</eq>及<eq>D_2</eq>有一公共区域<eq>d_{12}</eq></td></tr></table>

## 第8章 解析延拓

<table><tr><td>名称</td><td>内容</td></tr><tr><td>解析延拓的概念</td><td>(2)<eq>f_1(z) = f_2(z)(z \in d_{12})</eq>,则<eq>\{D_1 + D_2, F(z)\}</eq>也是一个解析函数元素,其中<eq>F(z) = \begin{cases} f_1(z) &amp; \text{当 } z \in D_1 - d_{12} \\ f_2(z) &amp; \text{当 } z \in D_2 - d_{12} \\ f_1(z) = f_2(z) &amp; \text{当 } z \in d_{12} \end{cases}</eq>定义8.3 如果(1)<eq>D_1 \cdot D_2 = d_{12}</eq>为一区域(2)<eq>f_1(z) = f_2(z) \quad (z \in d_{12})</eq>则两个解析函数元素<eq>\{D_1, f_1(z)\}</eq>及<eq>\{D_2, f_2(z)\}</eq>称为互为直接解析延拓.定义8.4 给定解析函数元素集<eq>\{\{D_1, f_1(z)\}, \{D_2, f_2(z)\}, \cdots, \{D_n, f_n(z)\}\}</eq>,如果每一个解析函数元素是前一个解析函数元素的直接解析延拓,则称这些解析函数元素组成解析延拓链.链把开始元素<eq>\{D_1, f_1(z)\}</eq>和最后元素<eq>\{D_n, f_n(z)\}</eq>连接起来.显然,方向相反的同一个链把解析函数元素<eq>\{D_n, f_n(z)\}</eq>和<eq>\{D_1, f_1(z)\}</eq>连接起来,这两个解析函数元素称为互为(间接)解析延拓.</td></tr></table>

## 2. 透弧解析延拓、对称原理

<table><tr><td>名称</td><td>内容</td></tr><tr><td>透弧直接解析延拓</td><td>定理8.2(潘勒韦(Painleve′)连续延拓原理)设{D1,f1(z)}及{D2,f2(z)}为两个解析函数元素,符合于(1)区域D1与D2不相交,但有一段公共边界,除掉其端点后的开弧记为Γ;(2)f1(z)在D1+Γ上连续,f2(z)在D2+Γ上连续;(3)沿Γ,f1(z)=f2(z),则{D1+Γ+D2,F(z)}也是一个解析函数元素,其中<eq>F(z)=\begin{cases}f_1(z)&amp; 当 z\in D_1\\f_1(z)=f_2(z)&amp; 当 z\in \Gamma\\f_2(z)&amp; 当 z\in D_2.\end{cases}</eq>定义8.5 满足定理8.2条件的两个解析函数元素{D1,f1(z)},{D2,f2(z)}称为互为(透弧)直接解析延拓.</td></tr></table>

## 第8章 解析延拓

<table><tr><td>名称</td><td>内容</td></tr><tr><td>黎曼—施瓦茨对称原理</td><td>定理8.3 设(1)D及<eq>D^{*}</eq>为z平面上两个区域,分别在上半平面与下半平面,对于x轴对称,并且它们的边界都包含x轴上一条线段S;(2)<eq>\{D,f(z)\}</eq>为解析函数元素,<eq>f(z)</eq>在D+S上连续且在S上取实数值.则存在一个函数F(z)满足下列条件:1<eq>F(z)</eq>在区域<eq>D+S+D^{*}</eq>内解析;2在D内<eq>F(z)=f(z)</eq>;3在<eq>D^{*}</eq>内<eq>F(z)=\overline{f(\bar{z})}</eq>.(即<eq>\{D^{*},\overline{f(\bar{z})}\}</eq>是<eq>\{D,f(z)\}</eq>透过弧S的直接解析延拓).定理8.4 设(1)D及<eq>D^{*}</eq>为z平面上的两个区域,分别在上半平面与下半平面,关于x轴对称,并且它们的边界都包含x轴上一条线段S;(2)G及<eq>G^{*}</eq>为w平面上的两个区域,分别在上半平面与下半平面,关于u轴对称,并且它们的边界都包含u轴上一条线段T;(3)<eq>w=f(z)</eq>在D内单叶解析,在D+S上连续,且将D共形映射成G,将S一一变换成<eq>T=f(S)</eq>,则存在一个函数<eq>w=F(z)</eq>满足下列条件:1<eq>w=F(z)</eq>在区域<eq>D+S+D^{*}</eq>内单叶解析,并将区域<eq>D+S+D^{*}</eq>共形映射成<eq>G+T+G^{*}</eq>;2在D内,<eq>F(z)=f(z)</eq>;3在<eq>D^{*}</eq>内,<eq>F(z)=\overline{f(\bar{z})}</eq>(即<eq>\{D^{*},\overline{f(\bar{z})}\}</eq>是<eq>\{D,f(z)\}</eq>透过弧S的直接解析延拓)定理8.5(对称原理的一般形式)设(1)d及<eq>d^{*}</eq>是z平面上关于圆弧或直线段s对称的两个区域,它们分居于s的两侧,且它们的边界都包含s.(2)<eq>g</eq>及<eq>g^{*}</eq>为w平面上关于圆弧或直线段t对称的两个区域,它们分居于t的两侧,且它们的边界都包含t.(3)<eq>w=f_{1}(z)</eq>在d内单叶解析,在<eq>d+s</eq>上连续,并将d共形映射成g,把s一一地变换成<eq>t=f_{1}(s)</eq>,则存在一个函数<eq>w=F(z)</eq>满足下列条件:1<eq>w=F(z)</eq>在区域<eq>d+s+d^{*}</eq>内单叶解析,并将区域<eq>d+s+d^{*}</eq>共形映射成<eq>g+t+g^{*}</eq>.2在d内<eq>F(z)=f_{1}(z)</eq>.3在<eq>d^{*}</eq>内<eq>F(z)=f_{2}(z)</eq><eq>\{d^{*},f_{2}(z)\}</eq>是<eq>\{d,f_{1}(z)\}</eq>透过弧s的直接解析延拓.</td></tr></table>

## 第8章 解析延拓


3. 完全解析函数及黎曼面的概念


<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>完全解析函数</td><td>定义8.6 一个一般解析函数<eq>F(z)</eq>是由解析函数<eq>\{D,f(z)\}</eq>的一个非空集这样组成的:当其非一元集时,任意两个解析函数元素经由一条链而互为解析延拓,其中链的每一环节都是<eq>F(z)</eq>的一元,<eq>F(z)</eq>的定义区域是各<eq>f(z)</eq>定义区域之并集(它也是一个区域).定义8.7 一个完全解析函数<eq>F(z)</eq>是一个一般解析函数,它包含其任一解析函数元素的所有解析延拓.<eq>F(z)</eq>的定义区域<eq>G</eq>称为它的存在区域.<eq>G</eq>的边界称为<eq>F(z)</eq>的自然边界.</td><td>I.完全解析函数<eq>F(z)</eq>的自然边界必为<eq>F(z)</eq>一切解析函数元素的一切奇点所组成,从而<eq>F(z)</eq>的自然边界点也就是<eq>F(z)</eq>的奇点。II.一个完全解析函数<eq>F(z)</eq>显然是不能再扩大的,这可能是单值的(这时,它的存在区域就是通常<eq>z</eq>平面上的区域),也可能多值的.还可看出,每一个解析函数元素必属于唯一完全解析函数.</td></tr><tr><td>单值性定理</td><td>定理8.6 若<eq>f(z)</eq>在扩充平面上的单连通区域<eq>D</eq>内解析,则<eq>f(z)</eq>在<eq>D</eq>内单值.定义8.8 若围绕以<eq>z_0</eq>为心的充分小的圆周,延拓一完全解析函数<eq>F(z)</eq>的解析函数元素<eq>\{D_1,f_1(z)\}</eq>,当变点回转至原来的位置时,若函数值与原来的值相异,则称此<eq>z_0</eq>点为此函数<eq>F(z)</eq>的支点,具有支点的完全解析函数<eq>F(z)</eq>称为多值解析函数.</td><td></td></tr></table>

<table><tr><td>重点</td><td>解析延拓,对称原理.</td></tr><tr><td>难点</td><td>解析延拓,对称原理,黎曼面.</td></tr><tr><td>考点</td><td>解析延拓.</td></tr></table>

## 本章教材习题全解

## (一)

1. 证明: 函数 $z^{-2}$ 是函数

$$
f (z) = \sum_ {n = 0} ^ {\infty} (n + 1) (z + 1) ^ {n}
$$

由区域 $|z + 1| < 1$ 向外的解析延拓.

证明： $f(z)$ 是区域 $\mid z + 1\mid <  1$ 内的解析函数，因

$$
- \frac {1}{z} = \frac {1}{1 - (z + 1)} = \sum_ {n = 0} ^ {\infty} (z + 1) ^ {n} \quad (| z + 1 | <   1)
$$

由定理4.13知，在 $|z + 1| < 1$ 内可逐项微分，得

$$
z ^ {- 2} = \sum_ {n = 1} ^ {\infty} n (z + 1) ^ {n - 1} = \sum_ {n = 0} ^ {\infty} (n + 1) (z + 1) ^ {n} = f (z)
$$

而 $f(z) = z^{-2}$ 在全复平面仅有一个奇点 $z = 0$ ，除 $z = 0$ 外在全复平面上解析，由解析延拓定义知， $z^{-2}$ 是 $f(z)$ 由 $|z + 1| < 1$ 向外的解析延拓.

2. 证明: 函数 $\frac{1}{1 + z^2}$ 是函数

$$
f (z) = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} z ^ {2 n}
$$

由单位圆 $\left| z \right| < 1$ 向外的解析延拓.

证明：首先， $f(z)$ 在 $|z| < 1$ 内解析，其次，在 $|z| < 1$ 内

$$
F (z) = \frac {1}{1 + z ^ {2}} = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} z ^ {2 n} = f (z).
$$

而 $F(z) = \frac{1}{1 + z^2}$ 在 $z$ 平面上除 $z = \pm \mathrm{i}$ 外解析，

所以 $F(z)$ 是 $f(z) = \sum_{n=0}^{\infty} (-1)^{n} z^{2n}$ 由 $|z| < 1$ 向外延拓的完全解析函数.

3. 已给函数

$$
f _ {1} (z) = 1 + 2 z + (2 z) ^ {2} + (2 z) ^ {3} + \dots ,
$$

证明: 函数

$$
f _ {2} (z) = \frac {1}{1 - z} + \frac {z}{(1 - z) ^ {2}} + \frac {z ^ {2}}{(1 - z) ^ {3}} + \dots
$$

是函数 $f_{1}(z)$ 的解析延拓.

证明:因 $f_{1}(z)=\frac{1}{1-2z}(|2z|<1\Rightarrow|z|<\frac{1}{2})$ ,

$$
f _ {2} (z) = \frac {1}{1 - z} \cdot \frac {1}{1 - \frac {z}{1 - z}} = \frac {1}{1 - 2 z} \quad (\left| \frac {z}{1 - z} \right| <   1 \Rightarrow \operatorname{Re} z <   \frac {1}{2})
$$

因此 $\left\{|z| < \frac{1}{2}, f_1(z)\right\}$ 及 $\left\{\operatorname{Re} z < \frac{1}{2}, f_2(z)\right\}$ 均为完全解析函数 $\frac{1}{1 - 2z}$ 的解析元素. 又由于 $\operatorname{Re} z < \frac{1}{2}$ 包含圆 $|z| < \frac{1}{2}$ , 所以后者是前者向外的解析延拓.

4. 试证：

及

$$
\begin{array}{r l} f _ {1} (z) & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \mathrm{i} ^ {n} z ^ {n} \\ f _ {2} (z) & = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {(1 + \mathrm{i}) ^ {n} z ^ {n}}{(1 - z) ^ {n + 1}} \end{array}
$$

互为直接解析延拓.

证明:依照定义8.3,我们来求出元素 $(f_{1},G_{1})$ 与 $(f_{2},G_{2})$ ,使 $G_{1}\cap G_{2}$ 上 $f_{1}(z)=$ 

$f_{2}(z)$ ，即可因 $f_{1}(z) = \sum_{n = 0}^{\infty}(-\mathrm{i}z)^{n} = \frac{1}{1 + \mathrm{i}z},G_{1}:|z| <   1;$ 

$$
f _ {2} (z) = \sum_ {n = 0} ^ {\infty} (- 1) ^ {n} \frac {(1 + \mathrm{i}) ^ {n} z ^ {n}}{(1 - z) ^ {n + 1}} = \frac {1}{1 - z} \sum_ {n = 0} ^ {\infty} \left[ - \frac {(1 + \mathrm{i}) z}{1 - z} \right] ^ {n} = \frac {1}{1 + \mathrm{i} z},
$$

$$
G _ {2}: | (1 + \mathrm{i}) z | <   | 1 - z | (\text {即} (x + 1) ^ {2} + y ^ {2} <   2)
$$

显然 $G_{1} \cap G_{2} = g \neq 0$ ，当 $z \in g$ 时 $f_{1}(z) = f_{2}(z) = \frac{1}{1 + \mathrm{i}z}$ .

所以 $f_{1}(z)$ 与 $f_{2}(z)$ 互为直接解析延拓.

5. 级数

与级数

$$
- \frac {1}{z} - \sum_ {n = 0} ^ {\infty} z ^ {n} \sum_ {n = 1} ^ {\infty} \frac {1}{z ^ {n + 1}}
$$

的收敛区域无公共部分,试证:它们互为(间接)解析延拓.

证明:由于 $-\frac{1}{z}-\sum_{n=0}^{\infty}z^{n}=\frac{1}{z(z-1)}$ ，所以此级数在 $0<|z|<1$ 内收敛于 $\frac{1}{z(z-1)}$ ，而 $\frac{1}{z(z-1)}$ 在 z 平面上除 z=0 与 z=1 外都解析，而在 $|z|>1$ 内，有 $\frac{1}{z(z-1)}=\frac{1}{z}\frac{1}{z\left(1-\frac{1}{z}\right)}=\frac{1}{z^{2}}\left(1+\frac{1}{z}+\frac{1}{z^{2}}+\cdots\right)=\frac{1}{z^{2}}+\frac{1}{z^{3}}+\cdots,$ 因此级数 $\sum_{n=1}^{\infty}\frac{1}{z^{n+1}}$ 是级数 $-\frac{1}{z}-\sum_{n=0}^{\infty}z^{n}$ 越过圆弧 $\{|z|=1,0<\arg z<2\pi\}$ 解析延拓到 $|z|>1$ 内所得的函数.

## 6. 已给函数

$$
f _ {1} (z) = \sum_ {n = 1} ^ {\infty} \frac {z ^ {n}}{n},
$$

证明: 函数

$$
f _ {2} (z) = \ln \frac {2}{3} + \sum_ {n = 1} ^ {\infty} \left(\frac {2}{3}\right) ^ {n} \frac {(z + \frac {1}{2}) ^ {n}}{n}
$$

是函数 $f_{1}(z)$ 的解析延拓.

证明: 因 $f_{1}(z)=\sum_{n=1}^{\infty}\frac{z^{n}}{n}=-\ln(1-z)(D;\mid z\mid<1)$ 

而

$$
\begin{array}{r l} f _ {2} (z) & = \ln \frac {2}{3} + \sum_ {n = 1} ^ {\infty} \left(\frac {2}{3}\right) ^ {n} \frac {(z + \frac {1}{2}) ^ {n}}{n} \\ & = \ln \frac {2}{3} + \sum_ {n = 1} ^ {\infty} \frac {\left(\frac {2 z + 1}{3}\right) ^ {n}}{n} \\ & = \ln \frac {2}{3} - \ln \frac {2}{3} - \ln (1 - z) = - \ln (1 - z) \end{array}
$$

由 $\left|\frac{2z + 1}{3}\right| < 1$ ，得 $G: \left|z + \frac{1}{2}\right| < \frac{3}{2}, G \supset D, f_2(z)$ 在 $G$ 内解析，在 $D$ 上， $f_2(z) = f_1(z)$ ，故 $f_2(z)$ 为 $f_1(z)$ 在 $G$ 内的解析延拓.

7. 设

$$
f (z) = z - \frac {z ^ {2}}{2} + \frac {z ^ {3}}{3} - \dots (| z | <   1),
$$

试证：

$$
f (a) + f \left(\frac {z - a}{1 + a}\right)
$$

与 $f(z)$ 互为直接解析延拓 ( $|a| < 1$ 且 $\operatorname{Im} a \neq 0$ ).

证明: 在 $G_{1}=\{z:|z|<1\}$ 内, 显然有 $f(z)=\log(1+z)$ , 对于 $|a|<1$ , 则 $f(a)=\log(1+a)$ , 设 $F(z)=f(a)+f\left(\frac{z-a}{1+a}\right)$ , 而 $f\left(\frac{z-a}{1+a}\right)=\frac{z-a}{1+a}-\frac{1}{2}\left(\frac{z-a}{1+a}\right)^{2}+\frac{1}{3}\left(\frac{z-a}{1+a}\right)^{3}+\cdots$ , 这个级数在 $G_{2}=\{z:|z-a|<|1+a|\}$ 内收敛于 $\log\left(1+\frac{z-a}{1+a}\right)$ . 即在 $G_{2}$ 内有 $F(z)=\log(1+a)+\log\left(1+\frac{z-a}{1+a}\right)=\log(1+z)$ , 而 $G_{1}, G_{2}$ 都包含 a, 因此它们的交集 $G_{1} \cap G_{2} \neq \emptyset$ , 且在 $G_{1} \cap G_{2}$ 内有 $F(z)=f(z)$ , 所以 $(f(z), G_{1})$ 与 $(F(z), G_{2})$ 互为直接解析延拓.

8. 证明

$$
f (z) = \sum_ {n = 1} ^ {\infty} z ^ {n!} = z + z ^ {2} + z ^ {6} + \dots + z ^ {n!} + \dots
$$

以单位圆周 $|z| = 1$ 为自然边界.

证明： $f(z) = \sum_{n = 1}^{\infty}z^{n!}$ 的收敛半径 $R = 1$ 下面用反证法,倘若 $|z|=1$ 不是 $f(z)$ 的自然边界,则在 $|z|=1$ 上就有一段弧完全由 $f(z)$ 的正则点所组成,而其中有无穷多个形如 $z_0 = \mathrm{e}^{2\pi i \frac{p}{q}} (p, q$ 是自然数)的点,实际上形如 $z_0 = \mathrm{e}^{2\pi i \frac{p}{q}}$ 的点在 $|z|=1$ 上是稠密的(即 $|z|=1$ 上任一点 $z$ 的任意邻域内都含有形如 $z_0$ 的点).所以我们只要证明这样的点不是 $f(z)$ 的正则点即可,亦即,只须证明,当 $z \to z_0$ 时, $f(z) \to \infty$ 即可.为此,令 $z = \rho z_0$ , $(0 < \rho < 1)$ , 则

$$
f (z) = \sum_ {n = 1} ^ {q - 1} z ^ {n!} + \sum_ {n = q} ^ {\infty} z ^ {n!}
$$

因为当 $n \geqslant q$ 时， $z^n! = (\rho e^{2\pi i \frac{p}{q}})^{n!} = \rho^{n!}$ 

又设 $M = 2q + N$ ，其中 $N$ 是一个任意大的正整数，于是

$$
\begin{array}{r l} | f (z) | & > \sum_ {n = q} ^ {\infty} \rho^ {n!} - \sum_ {n = 1} ^ {n - 1} | z | ^ {n!} > \sum_ {n = 0} ^ {M} \rho^ {n!} - \sum_ {n = 1} ^ {a - 1} \rho^ {n!} \\ & > \rho^ {M!} (M - q + 1) - (q - 1) \end{array}
$$

$$
\operatorname * {\text {而}} _ {\rho \to 1 ^ {-}} [ \rho^ {M _ {1}} (M - q + 1) - q - 1 ] = M - 2 q + 2 = N + 2
$$

因此，适当地选择 $\rho_0$ ，对于所有的 $\rho$ 值 $(\rho_0 < \rho < 1)$ ，就必然有 $|f(z)| > N$ 由于 $N$ 是一个可以任意大的正整数，故有，当点 $z$ 沿半径趋向于点 $z_0 (\rho \to 1)$ 时， $|f(z)| \to \infty$ 

9. 假设函数 $f(z)$ 在原点邻域内是解析的, 且适合方程

$$
f (2 z) = 2 f (z) \cdot f ^ {\prime} (z),
$$

试证: $f(z)$ 可以解析延拓到整个z平面上.

证明: 证法一 因 $f(z)$ 在原点解析, 所以 $f'(z)$ 在原点也解析, 于是可设 $f(z)$ 与 $f'(z)$ 在 $|z| < r$ 内解析. 故 $f(2z) = 2f(z)f'(z)$ 在 $|z| < r$ 内也解析. 令 $w_1 = 2z$ , 则 $f(w_1)$ 在 $|w_1| = 2|z| < 2r$ 内解析. 因而 $f(2w_1) = 2f(w_1)f'(w_1)$ 在 $|w_1| < 2r$ 也解析.

令 $w_{2} = 2w_{1}$ ，则 $f(w_{2})$ 在 $\mid w_2\mid = 2\mid w_1\mid <  2\cdot 2r = 4r$ 内解析.

如此类推，用归纳法可得 $f(w_{n})$ 在 $|\omega_n| < 2^n r$ 内解析.

这里 n 是任意自然数, 故 $f(z)$ 可以延拓到整个复平面上.

证法二 因为 $f(z)$ 在原点邻域内解析, 故 $f(z)$ 在原点邻域内可以展成幂级数

$$
f (z) = f (0) + \frac {f ^ {\prime} (0)}{1 !} z + \frac {f ^ {\prime \prime} (0)}{2 !} z ^ {2} + \dots + \frac {f ^ {(n)} (0)}{n !} z ^ {n} + \dots\tag{1}
$$

$$
f ^ {\prime} (z) = f ^ {\prime} (0) + \frac {f ^ {\prime \prime} (0)}{1 !} z + \frac {f ^ {\prime \prime \prime} (0)}{2 !} z ^ {2} + \dots + \frac {f ^ {(n + 1)} (0)}{n !} z ^ {n} + \dots
$$

依级数的乘法有

$$
\begin{array}{l} f (z) \cdot f ^ {\prime} (z) = f (0) \cdot f ^ {\prime} (0) + [ f (0) \cdot f ^ {\prime \prime} (0) + f ^ {\prime} (0) \cdot f ^ {\prime} (0) ] z + \dots \\ + \left[ \frac {f (0) \cdot f ^ {(n + 1)} (0)}{n !} + \frac {f ^ {\prime} (0) \cdot f ^ {(n)} (0)}{1 ! (n - 1) !} + \dots + \frac {f ^ {(n)} (0) \cdot f ^ {\prime} (0)}{n !} \right] z ^ {n} + \dots \end{array}
$$

而 $f(2z)$ 在原点邻域有展开式

$$
f (2 z) = f (0) + \frac {2 f ^ {\prime} (0)}{1 !} z + \frac {2 ^ {2} f ^ {\prime \prime} (0)}{2 !} z ^ {2} + \dots + \frac {2 ^ {n} f ^ {(n)} (0)}{n !} z ^ {n} + \dots
$$

又因为在原点邻域内有 $f(2z)=2f(z)\cdot f'(z)$ 成立.

故级数展开式中同次幂的系数相等.
即 $f(0)=2f(0)\cdot f'(0)$ . $\frac{2f'(0)}{1!}=2\left[f(0)f''(0)+f'(0)f'(0)\right]$ , $\frac{2^{2}f''(0)}{2!}=2\left[\frac{f(0)f'''(0)}{2!}+\frac{f'(0)f''(0)}{1!}+\frac{f''(0)f'(0)}{2!}\right],\cdots$ $\frac{2^{n}f^{(n)}(0)}{n!}=2\left[\frac{f(0)f^{(n+1)}(0)}{n!}+\frac{f'(0)f^{(n)}(0)}{1!(n-1)!}+\cdots+\frac{f^{(n)}(0)f'(0)}{n!}\right],\cdots$ 

如果 $f(0) \neq 0$ ，则得

$$
f ^ {\prime} (0) = \frac {1}{2}, f ^ {\prime \prime} (0) = \frac {1}{4 f (0)},
$$

$$
f ^ {\prime \prime \prime} (0) = \frac {1}{2 ^ {3} [ f (0) ] ^ {2}}, \dots ,
$$

$$
f ^ {(n)} (0) = \frac {1}{2 ^ {n} [ f (0) ] ^ {n - 1}}, \dots
$$

因为 $\lim_{n\to \infty}\sqrt[n]{\frac{f^{(n)}(0)}{n!}} = \lim_{n\to \infty}\frac{1}{2|f(0)|}\sqrt[n]{\frac{|f(0)|}{n!}} = 0.$ 

所以级数(1)的收敛半径为 $R = \infty$ ，故 $f(z)$ 可以延拓到整个平面.若 $f(0) = 0$ ，而 $f^{\prime}(0)\neq 0$ ，则得 $f^{\prime}(0) = 1,f^{\prime \prime}(0) = f^{(4)}(0) = \dots = f^{(2k)}(0) = 0,(k = 1,2,\dots)$ $f^{(5)}(0) = [f'''(0)]^2,f^{(7)}(0) = [f'''(0)]^3,\dots ,f^{(2k + 1)}(0) = [f'''(0)]^k,\dots$ 若令 $f'''(0) = a$ ，则 $f(z) = z + \frac{a}{3!} z^3 +\frac{a^2}{5!} z^5 +\dots +\frac{a^k}{(2k + 1)!} z^{2k + 1} + \dots$ 因为 $\lim_{k\to \infty}\sqrt[2k + 1]{\left|\frac{a^k}{(2k + 1)!}\right|} = 0$ ，所以收敛半径 $R = \infty$ 故 $f(z)$ 也可延拓到整个平面如果 $f(0) = f'(0) = 0$ ，则得 $f^{(n)}(0) = 0(n = 1,2,\dots)$ .这时 $f(z)\equiv 0.$ 综上所述， $f(z)$ 可以延拓到整个 $z$ 平面.

10. 试作出函数 $\sqrt{z(z - 1)}$ 的黎曼面.

解： $\sqrt{z(z-1)}$ 以0与1为支点，取两张沿 $[0,1]$ 割破的z平面 $M_{1}$ 与 $M_{2}$ .粘合 $M_{1}$ 的上岸与 $M_{2}$ 的下岸，并想象 $M_{2}$ 的上岸与 $M_{1}$ 的下岸粘合.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/861228243794a9703b6a0a307dcad180ada62ecd6508d80143d13ebf90373c02.jpg)



图8-1


## (二)

## 1. 已给函数

$$
f _ {1} (z) = z - \frac {1}{2} z ^ {2} + \frac {1}{3} z ^ {3} - \dots ,
$$

证明: 函数

$$
f _ {2} (z) = \ln 2 - \frac {1 - z}{2} - \frac {(1 - z) ^ {2}}{2 \cdot 2 ^ {2}} - \frac {(1 - z) ^ {3}}{3 \cdot 2 ^ {3}} - \dots
$$

是函数 $f_{1}(z)$ 的解析延拓.

证明: 因 $f_{1}(z)=z-\frac{1}{2}z^{2}+\frac{1}{3}z^{3}-\cdots=\ln(1+z)(D_{1}:|z|<1)$ 

$$
\begin{array}{r l} f _ {2} (z) & = \ln 2 - \frac {1 - z}{2} - \frac {(1 - z) ^ {2}}{2 \cdot 2 ^ {2}} - \frac {(1 - z) ^ {3}}{3 \cdot 2 ^ {3}} - \dots \\ & = \ln 2 - \ln \left(1 + \frac {- 1 + z}{2}\right) \\ & = \ln (1 + z) (D _ {2}: | z - 1 | <   2 \end{array}
$$

可见， $\{D_1, f_1(z)\}$ 及 $\{D_2, f_2(z)\}$ 都是完全解析函数 $\ln(1+z)$ 解析元素。又由于 $D_1 \subset D_2$ ，所以， $f_2(z)$ 是 $f_1(z)$ 向外的解析延拓。

2. 幂级数

$$
\sum_ {n = 1} ^ {\infty} \frac {1}{n} z ^ {n}
$$

与

$$
\mathrm{i} \pi + \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \frac {1}{n} (z - 2) ^ {n}
$$

的收敛圆无公共部分,试证:它们互为解析延拓.

证明: 设两个幂级数的和函数分别为 $f_{1}(z)$ 与 $f_{2}(z)$ ，则

$$
\begin{array}{r l} f _ {1} (z) & = \sum_ {n = 1} ^ {\infty} \frac {1}{n} z ^ {n} = - \ln (1 - z), | z | <   1 \quad (\because f ^ {\prime} (z) = \sum_ {n = 1} ^ {\infty} z ^ {n - 1} = \frac {1}{1 - z}) \\ f _ {2} (z) & = \mathrm{i} \pi + \sum_ {n = 1} ^ {\infty} (- 1) ^ {n} \frac {(z - 2) ^ {n}}{n} \\ & = - \ln (z - 1) + \mathrm{i} \pi \\ & = - \ln (z - 1) + \ln (- 1) \\ & = - \ln (1 - z) \quad (| z - 2 | <   1) \end{array}
$$

$$
\begin{array}{r l} \text {令} f _ {3} (z) & = - \ln (1 - z) = - \ln \{- i - [ z - (1 + i) ] \} \\ & = - \ln (- i) - \ln \left[ 1 + \frac {z - (1 + i)}{i} \right] \\ & = \frac {\pi i}{2} - \sum_ {n = 1} ^ {\infty} \frac {(- 1) ^ {n - 1}}{n} \left[ \frac {z - (1 + i)}{i} \right] ^ {n} \quad (| z - (1 + i) | <   1) \end{array}
$$

于是得到: $f_{3}(z)$ 为 $f_{1}(z)$ 在 $G_{3}: |z - (1 + \mathrm{i})| < 1$ 内的直接解析延拓; $f_{2}(z)$ 为 $f_{3}(z)$ 在 $G_{2}: |z - 2| < 1$ 内的直接解析延拓. 所以, $f_{1}(z)$ 与 $f_{2}(z)$ 所对应的元素互为解析延拓.

## 3. 试证: 级数

$$
\sum_ {n = 0} ^ {\infty} [ z (4 - z) ] ^ {n}
$$

的和函数 $f(z)$ 在点 $z = 0$ 的邻域及 $z = 4$ 的邻域内都可以展成幂级数，且其和函数 $f_{1}(z)$ 与 $f_{2}(z)$ 可以从一方解析延拓至另一方.

证明: $f(z) = \sum_{n=0}^{\infty}\left[z(4 - z)\right]^n = \frac{1}{1 - z(4 - z)} = \frac{1}{z^2 - 4z + 1}$ ( $|z(4 - z)| < 1$ ). 于是 $z = 0$ 和 $z = 4$ 两点都在 $f(z)$ 的收敛域内, 因而可在 $z = 0$ 及 $z = 4$ 的邻域内展成泰勒级数. 若其和函数为 $f_1(z)$ 与 $f_2(z)$ , 则 $f(z)$ 是 $f_1(z)$ 与 $f_2(z)$ 的直接解析延拓, 而 $(z^2 - 4z + 1)$ 又是 $f(z)$ 在全平面除去 $z = 2 \pm \sqrt{3}$ 外的直接延拓, 故 $f_1(z)$ 与 $f_2(z)$ 所对应的元素可以从一方解析延拓至另一方.

4. 试证: 级数

$$
f (z) = \sum_ {n = 0} ^ {\infty} \left(\frac {1 + z}{1 - z}\right) ^ {n}
$$

所定义的函数在左半平面内解析,并可解析延拓到除去点 z=0 外的整个 z 平面.

证明:由于 $f_{n}(z)=\left(\frac{1+z}{1-z}\right)^{n}$ 在 Re z<0 内是解析的,令 $w=\frac{1+z}{1-z}$ ,它把 Re z=0 映射为 $|w|=1$ ; 把 Re z<0 映射为 $|w|<1$ . 而级数 $\sum_{n=0}^{\infty}w^{n}$ 的收敛圆为 $|w|<1$ ,且和函数为 $\frac{1}{1-w}$ , 所以 $\sum_{n=0}^{\infty}f_{n}(z)$ 在 Re z<0 内为内闭的一致收敛于 $f(z)=\frac{z-1}{2z}$ , 故 $f(z)$ 在 Re z<0 内解析.

又由于 $\frac{z-1}{2z}$ 在 z 平面上除 z=0 外, 处处解析, 故 $f(z)$ 可以解析延拓到除 z=0 外的整个 z 平面上.

5. 试证: 单位圆周 $\left| z \right| = 1$ 是函数

$$
f (z) = \sum_ {n = 0} ^ {\infty} \frac {z ^ {2 ^ {n} + 2}}{(2 ^ {n} + 1) (2 ^ {n} + 2)}
$$

的自然边界.

证明:由题中 $f(z)=\sum_{n=0}^{\infty}\frac{z^{2^{n}+2}}{(2^{n}+1)(2^{n}+2)}$ (*) 知

$$
f ^ {\prime} (z) = \sum_ {n = 0} ^ {\infty} \frac {z ^ {2 ^ {n} + 1}}{2 ^ {n} + 1}\tag{1}
$$

$$
f ^ {\prime \prime} (z) = \sum_ {n = 0} ^ {\infty} z ^ {2 ^ {n}}\tag{2}
$$

由教材中例 5.4 知 $\left| z \right| = 1$ 是级数(2)的自然边界.

下面证 $|z| = 1$ 也是 $(\ast)$ 的自然边界, 若否, 则 $|z| = 1$ 上有一小段弧, 其上所有点都是 $f(z)$ 的解析点. 从而此小段弧上的点亦是 $f''(z)$ 的解析点, 这与

$|z|=1$ 为其自然边界矛盾.

6. 试证: 如果 $f(z)$ 在区域 $D$ 内是连续的, 并且除去 $D$ 内一条直线段上的点外, 在区域 $D$ 内的每一点都有导数, 则 $f(z)$ 在区域 $D$ 内是解析的.

证明: 存在含于 D 内的两个区域 $D_{1}$ 和 $D_{2}$ ，它们分别位于 L 的两侧，并以 L 为公共边界，由班勒卫原理， $f(z)$ 在区域 $D_{1} \cup L \cup D_{2}$ 内解析，从而 $f(z)$ 在 D 内解析.

7. 试证: 如果整函数

$$
f (z) = \sum_ {n = 0} ^ {\infty} a _ {n} z ^ {n}
$$

在实轴上取实值,则系数 $a_{n}$ 都是实的.

证明: 因为 $f(z)$ 为整函数, 所以 $f(z) = \sum_{n=0}^{\infty} a_n z^n$ 在整个复平面解析, 且由条件, $f(z)$ 在实轴上取实值, 据唯一性定理, 可以把下半平面上的 $f(z)$ 看作上半平面上的 $f(z)$ 由对称原理解析延拓而得到, 于是在下半平面应有 $f(z)=\overline{f(\bar{z})}$ ，即 $\sum_{n=0}^{\infty}a_{n}z^{n}=\overline{\sum_{n=0}^{\infty}a_{n}\bar{z}^{n}}=\sum_{n=0}^{\infty}\bar{a}_{n}\bar{z}^{n}=\sum_{n=0}^{\infty}\bar{a}_{n}z^{n}.$ 

因此， $a_{n}=\bar{a}_{n}(n=0,1,2,\cdots)$ ，从而 $a_{n}$ 为实数.

8. 试判定下列函数,哪些是单值函数?哪些是多值函数?
(1) $\sqrt{1-\sin^{2}z}$ ; (2) $\sqrt{\cos z}$ ; (3) $\frac{\sin\sqrt{z}}{\sqrt{z}}$ ;
(4) $\sqrt{e^{z}}$ ; (5) Ln sin z.

证明:(1) 因为 $\sqrt{1-\sin^{2}z}=\sqrt{\cos^{2}z}=\pm\cos z$ ，即 $w=\cos z$ 与 $w=-\cos z$ ，这是两个单值函数，因为其中一个不能借助于解析延拓而得到另一个.
(2) $\sqrt{\cos z} = \sqrt{\xi}, \xi = 0$ 为支点.
即 $\sqrt{\cos z}$ 为双值函数, $z = (2k + 1)\frac{\pi}{2}(k = 0, \pm 1, \pm 2, \cdots)$ 是支点.
(3) $\frac{\sin\sqrt{z}}{\sqrt{z}}=\frac{1}{\sqrt{z}}\sum_{n=0}^{\infty}(-1)^{n}\frac{(\sqrt{z})^{2n+1}}{(2n+1)!}=\sum_{n=0}^{\infty}(-1)^{n}\frac{z^{n}}{(2n+1)!}$ 这显然是单值函数.
(4) $\sqrt{e^{z}} = \sqrt{\xi}, \xi = 0$ 为支点, 但 $e^{z} \neq 0$ .
所以这里 $\sqrt{\xi}$ 没有支点, 只是分离的两支, 当然不能由一支延拓为另一支. 故 $\sqrt{e^{z}}$ 为两个单值函数 $w = e^{\frac{\pi}{2}}$ 与 $w = -e^{\frac{\pi}{2}}$ .
(5) Ln sin z = Ln ξ, ξ = 0 为支点
即 $z = k\pi (k = 0, \pm 1, \pm 2, \cdots)$ 为支点
所以 w = Ln sin z 为无穷多值函数.

9. 求将上半平面 $\operatorname{Im} z > 0$ 共形映射成边长为 2 的等边三角形的函数 (设三个顶点为 $-1, 1, \sqrt{3}i$ ).

解: 克利斯托费尔 — 施瓦茨积分取形式

$$
w = C \int_ {0} ^ {z} z ^ {- \frac {2}{3}} (z - 1) ^ {- \frac {2}{3}} \mathrm{d} z + C _ {1}
$$

由 $z = 0 \leftrightarrow w = -1 \Rightarrow C_1 = -1$ .

由 $z = 1 \leftrightarrow w = 1$ 得 $1 = C \int_{0}^{1} x^{-\frac{2}{3}} (1 - x)^{-\frac{2}{3}} \mathrm{e}^{-\frac{2}{3} \pi i} \mathrm{d}x - 1.$ 

$$
\begin{array}{r l} 2 \mathrm{e} ^ {\frac {2}{3} \pi \mathrm{i}} & = C \int_ {0} ^ {1} x ^ {\frac {1}{3} - 1} (1 - x) ^ {\frac {1}{3} - 1} \mathrm{d} x = C B \left(\frac {1}{3}, \frac {1}{3}\right) \\ & = C \frac {\Gamma \left(\frac {1}{3}\right) \Gamma \left(\frac {1}{3}\right)}{\Gamma \left(\frac {1}{3} + \frac {1}{3}\right)} = C \frac {\Gamma^ {2} \left(\frac {1}{3}\right)}{\Gamma \left(\frac {2}{3}\right)}. \end{array}
$$

由此得 $C = \frac{\Gamma\left(\frac{2}{3}\right)}{\Gamma^2\left(\frac{1}{3}\right)}\cdot 2\mathrm{e}^{\frac{2}{3}\pi \mathrm{i}} = \frac{\Gamma\left(\frac{2}{3}\right)}{\Gamma^2\left(\frac{1}{3}\right)} (-1 + \sqrt{3}\mathrm{i}).$ 

$$
\therefore w = (- 1 + \sqrt {3} \mathrm{i}) \frac {\Gamma \left(\frac {2}{3}\right)}{\Gamma^ {2} \left(\frac {1}{3}\right)} \int_ {0} ^ {z} z ^ {- \frac {2}{3}} (z - 1) ^ {- \frac {2}{3}} \mathrm{d} z - 1.
$$

<table><tr><td><eq>A_j</eq></td><td><eq>\alpha_j</eq></td><td><eq>a_j</eq></td></tr><tr><td>-1</td><td><eq>\frac{1}{3}</eq></td><td>0</td></tr><tr><td>1</td><td><eq>\frac{1}{3}</eq></td><td>1</td></tr><tr><td><eq>\sqrt{3}i</eq></td><td><eq>\frac{1}{3}</eq></td><td><eq>\infty</eq></td></tr></table>

10. 试求由上半平面到图 8-2 所示广义多角形区域的共形映射.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/8b2b2cf3192b21ec83aad3b3102d2b03c7d6100ac09b873e698205d87b086a00.jpg)


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/fc6ab244e6d98aa63c48ecae3989975210b7d1b6a1f259ec67df0b950cf33074.jpg)



图8-2


解:由克利斯托费尔—施瓦茨积分公式

$$
\begin{array}{l} w = A \int_ {0} ^ {z} \frac {\sqrt {z}}{(z - 1) (z + a)} \mathrm{d} z + C \xlongequal {z = t ^ {2}} A \int_ {0} ^ {t ^ {2}} \frac {2 t ^ {2} \mathrm{d} t}{(t ^ {2} - 1) (t ^ {2} + a)} + C \\ = \frac {2 A \sqrt {a}}{1 + a} \tan^ {- 1} \frac {z}{\sqrt {a}} + \frac {A}{1 + a} \left(\ln \frac {z - 1}{z + 1} - \pi \mathrm{i}\right) + C \end{array}
$$

由 $z = 0\leftrightarrow w = 0$ 得

$$
0 = 0 + \frac {A}{1 + a} (\pi \mathrm{i} - \pi \mathrm{i}) + C \Rightarrow C = 0.
$$

又当 $z$ 在 $(0,1)$ 上变化时，对应的点 $\omega$ 应在正虚轴的 $(A_{1}, A_{2})$ 上变化。取 $z_{1}, z_{2} \in (0,1)$ ，则对应的 $w_{1}, w_{2}$ 应为纯虚数。

$$
w _ {1} = A \frac {2 \sqrt {a}}{1 + a} \tan^ {- 1} \frac {z _ {1}}{\sqrt {a}} + \frac {A}{1 - a} \left(\ln \frac {z _ {1} - 1}{z _ {1} + 1} - \pi i\right).\tag{①}
$$

$$
w _ {2} = A \frac {2 \sqrt {a}}{1 + a} \tan^ {- 1} \frac {z _ {2}}{\sqrt {a}} + \frac {A}{1 + a} \left(\ln \frac {z _ {2} - 1}{z _ {2} + 1} - \pi i\right).\tag{②}
$$

①-②,再注意到

$$
\frac {z _ {1} - 1}{z _ {1} + 1} \text {或} \frac {z _ {2} - 1}{z _ {2} + 1}
$$

的辐角均为 $\pi$ ，则

$$
w _ {1} - w _ {2} = A \frac {2 \sqrt {a}}{1 + a} \left(\tan^ {- 1} \frac {z _ {1}}{\sqrt {a}} - \tan^ {- 1} \frac {z _ {2}}{\sqrt {a}}\right) + \frac {A}{1 + a} \left(\ln \frac {z _ {1} - 1}{z _ {1} + 1} - \ln \frac {z _ {2} - 1}{z _ {2} + 1}\right).
$$

上式左边为纯虚数, 右边也应为纯虚数, 故 A 为纯虚数, 设为 $A_{0}i$ , 又因 z = $\infty \leftrightarrow w = -h - Hi$ 

所以

$$
\begin{array}{r l} - h - H \mathrm{i} & = \frac {2 A \sqrt {a}}{1 + a} \tan^ {- 1} \infty + \frac {A}{1 + a} (\ln 1 - \pi \mathrm{i}) \\ & = \frac {\sqrt {a} \pi}{1 + a} A _ {0} \mathrm{i} + \frac {A _ {0} \pi}{1 + a} \end{array}
$$

比较上式两端实虚部, 得

$$
- h = \frac {A _ {0} \pi}{1 + a}\tag{③}
$$

$$
- H = \frac {\sqrt {a} \pi A _ {0}}{1 + a}\tag{④}
$$

由 ③④ 解出 $a = \frac{H^2}{h^2}, A_0 = -\frac{h^2 + H^2}{\pi h}$ , 所以 $A = A_0\mathrm{i} = -\frac{h^2 + H^2}{\pi h\mathrm{i}}$ 故所求保形变换为

$$
w = \frac {h ^ {2} + H ^ {2}}{\pi h \mathrm{i}} \int_ {0} ^ {z} \frac {\sqrt {z}}{(z - 1) (z + a)} \mathrm{d} z.
$$

## 同步自测题及参考答案

## 同步自测题

1. 级数 $-\frac{1}{z}-1-z-z^{2}-\cdots$ 在 $0<|z|<1$ 内所定义的函数是否可以解析延拓

为级数 $\frac{1}{z^{2}}+\frac{1}{z^{3}}+\frac{1}{z^{4}}+\cdots$ 在 $|z|>1$ 内所定义的函数？

2. 把多值函数 $f(z) = \ln r + \mathrm{i}\theta (z = r\mathrm{e}^{\mathrm{i}\theta})$ 

$$
0 <   \theta <   5 \cdot \frac {\pi}{2}
$$

化为单值解析分支,并作黎曼面.

3. 求把图中上半 $z$ 平面 $(a)$ 变成 $w$ 平面上区域 $(b)$ (除去阴影部分) 的保形变换. 如图8-3.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/5ef3d944a4c90fd3a1a723743198896e0d42898e19807b61f4805b4715016950.jpg)



(a)



图8-3


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/5ab7ba6d4a84b1cb9f7ec6300699b8e8c99df545025bb0f9866cd33f1737e8a2.jpg)


## 参考答案

1. 解: $-\frac{1}{z} - 1 - z - z^2 - \cdots = -\frac{1}{z} (1 + z + z^2 + \cdots)$ $= -\frac{1}{z} \cdot \frac{1}{1 - z} = \frac{-1}{z(1 - z)} \quad (0 < |z| < 1)$ 

(1) 

$$
\begin{array}{r l} \frac {1}{z ^ {2}} + \frac {1}{z ^ {3}} + \frac {1}{z ^ {4}} + \dots & = \frac {1}{z ^ {2}} \left(1 + \frac {1}{z} + \frac {1}{z ^ {2}} + \dots\right) \\ & = \frac {1}{z ^ {2}} \cdot \frac {1}{1 - \frac {1}{z}} = \frac {- 1}{z (1 - z)} \quad (| z | > 1) \end{array}\tag{2}
$$

又函数 $\frac{-1}{z(1 - z)}$ 在复平面上除 $z = 0$ 和 $z = 1$ 外处处解析，故这一函数元素即是函数元素(1)，又是函数元素(2)的直接解析延拓.

因此第一个级数在 $0 < |z| < 1$ 内所定义的函数可以解析延拓为第二个级数在 $|z| > 1$ 内所定义的函数.

2. 解: 把 $f(z)$ 用下列方法分为单值解析分支。(图 8-4)

$$
f _ {1} (z) = \ln r + \mathrm{i} \theta , D _ {1}: 0 <   \theta <   \pi ;
$$

$$
f _ {2} (z) = \ln r + \mathrm{i} \theta , D _ {2}: \frac {\pi}{2} <   \theta <   \frac {3 \pi}{2};
$$

$$
f _ {3} (z) = \ln r + \mathrm{i} \theta , D _ {3}: \pi <   \theta <   2 \pi ;
$$

$$
f _ {4} (z) = \ln r + \mathrm{i} \theta , D _ {4}: \frac {3 \pi}{2} <   \theta <   \frac {5 \pi}{2}.
$$

粘合

$$
D _ {1} \cap D _ {2}: \frac {\pi}{2} <   \theta <   \pi ;
$$

$$
D _ {2} \cap D _ {3}: \pi <   \theta <   \frac {3 \pi}{2};
$$

得黎曼面如图 8-5.

$$
D _ {3} \cap D _ {4}: \frac {3 \pi}{2} <   \theta <   2 \pi .
$$

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/604a28a49742ea34c473139da2dcbf9a1e7e5e77baa0ed4e54c0e904809f0e33.jpg)



图8-4


![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/1fd9f3218ca541f564276f0dc2b2ec411e089a5218e043d7744d12a25dbd0008.jpg)



图8-5


3. 解: 根据克利斯托费尔—施瓦茨公式, 所求变换为

即

$$
\begin{array}{r l} w & = k \int (z + 1) ^ {2 - 1} (z - 0) ^ {0 - 1} \mathrm{d} z + C \\ & = k \int \left(1 + \frac {1}{z}\right) \mathrm{d} z + C \\ w & = k (z + \ln z) + C \end{array}\tag{①}
$$

为了确定常数 k 与 C，把上式改写成

$$
u + \mathrm{i} v = \left(k _ {1} + \mathrm{i} k _ {2}\right) (x + \mathrm{i} y + \ln | z | + \mathrm{i} \arg z) + C _ {1} + \mathrm{i} C _ {2}
$$

比较两端虚部得

$$
v = k _ {1} y + k _ {2} x + k _ {2} \ln | z | + k _ {1} \arg z + C _ {2}\tag{②}
$$

当 $w$ 沿 $AB$ 趋于 $\infty$ 时， $v = \pi$ ，这时 $z$ 沿实轴从-1趋于零，于是 $y = 0, \arg z = \pi$ ，所以由②式得

$$
\pi = \lim _ {x \rightarrow 0 ^ {-}} (k \cdot 0 + k _ {2} x + k _ {2} \ln | z | + k _ {1} \pi + C _ {2})
$$

显然,为了使上式右端有限, $k_{2}$ 必须为零,故

$$
\pi = k _ {1} \pi + C _ {2}\tag{③}
$$

又当 w 沿 OB 趋于无穷时, v = 0. 这时 z 沿正实轴趋于零. 即 y = 0, $\arg z = 0$ . 所以由②得

$$
0 = \lim _ {x \to 0 ^ {+}} (k _ {1} \cdot 0 + C _ {2}) = C _ {2}\tag{④}
$$

④ 代入 ③ 得 $k_{1} = 1$ ，从而 $k = k_{1} + \mathrm{i}k_{2} = 1$ 

④、⑤代入 ① 得

$$
w = z + \ln z + C _ {1}\tag{⑤}
$$

最后，当 $w = \pi \mathrm{i}$ 时， $z = -1$ 。从上式得 $\pi \mathrm{i} = -1 + \pi \mathrm{i} + C_1$ ，所以 $C_1 = 1$ ，因此，保形变换为 $w = z + \ln z + 1$ 。

# 第9章 调和函数

# 本章知识结构及内容小结

【本章知识结构】

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/7fcd00a30d660fa1114d103461919cd7e41b6e1eeec79fff3be35870ebac9b0a.jpg)


【本章内容小结】

## 1. 平均值定理与极值原理

<table><tr><td>名称</td><td>内容</td></tr><tr><td>平均值定理</td><td>定理9.1 如果函数<eq>u(z)</eq>在圆<eq>|\zeta-z_{0}|&lt;R</eq>内是一个调和函数,在闭圆<eq>|\zeta-z_{0}|\leqslant R</eq>上连续,则<eq>u(z_{0})=\frac{1}{2\pi}\int_{0}^{2\pi}u(z_{0}+Re^{\vartheta})d\varphi</eq>即<eq>u(z)</eq>在圆心<eq>z_{0}</eq>的值等于它在圆周上的值的算术平均数.</td></tr><tr><td>极值原理</td><td>定理9.2 设<eq>u(z)</eq>在区域<eq>D</eq>内是调和函数,且不恒等于常数,则<eq>u(z)</eq>在<eq>D</eq>的内点处不能达到最大值或最小值.推论9.3 设(1)<eq>u(z)</eq>在有界区域<eq>D</eq>内调和,在<eq>\overline{D}</eq>上连续;(2)沿边界<eq>C</eq>常有<eq>u(z)\leqslant M</eq>.则除<eq>u(z)</eq>为常数情形外,在<eq>D</eq>内一切点处必常有<eq>u(z)&lt;M</eq>.即,如<eq>u(z)</eq>非常数,则<eq>u(z)</eq>在<eq>D</eq>内不能达到最大值<eq>M</eq>,而只能在边界上达到.</td></tr></table>

## 第9章 调和函数

## 2. 泊松积分公式与狄利克雷问题

<table><tr><td>名称</td><td>内容</td><td>说明</td></tr><tr><td>泊松积分公式</td><td><eq>u(r,\varphi)=\frac{1}{2\pi}\int_{0}^{2\pi}u(R,\theta)\frac{R^{2}-r^{2}}{R^{2}-2Rr\cos(\theta-\varphi)+r^{2}}d\theta</eq><eq>u(z)=\frac{1}{2\pi}\int_{0}^{2\pi}u(Re^{\mathrm{i}\theta})\frac{R^{2}-r^{2}}{R^{2}-2Rr\cos(\theta-\varphi)+r^{2}}d\theta</eq><eq>u(z)=\frac{1}{2\pi}\int_{0}^{2\pi}u(e^{\mathrm{i}\theta})\frac{1-r^{2}}{1-2r\cos(\theta-\varphi)+r^{2}}d\theta</eq>均称为对于圆的泊松积分.定理9.4 任何一个在圆内调和且在闭圆上连续的函数,圆内的值都可以用圆周上的值的积分即泊松积分表示.</td><td>泊松积分公式推广了平均值公式,而把后者作为特例(<eq>r=0</eq>的情形).</td></tr><tr><td>狄利克雷问题</td><td>求出一个在区域D内调和并且在<eq>\overline{D}=D+C</eq>上连续的函数<eq>u(z)</eq>,使它在C上取已知值<eq>\tilde{u}(\zeta)</eq>:<eq>u(\zeta)=\tilde{u}(\zeta),\zeta\in C.</eq>例如,在某区域内求流体(无源,无旋)的速度或静电场(无电荷)的电位,当这区域边界上的速度或电位已经知道时,这便是狄利克雷问题.定理9.5 (狄利克雷问题解的唯一性定理) 在已知区域D,对于给定的边界值<eq>\tilde{u}(\zeta)</eq>,狄利克雷问题的解不能多于一个.</td><td></td></tr></table>

3. 重点、难点与考点

<table><tr><td>重点</td><td>极值原理,平均值定理.</td></tr><tr><td>难点</td><td>狄利克雷问题,极值原理.</td></tr><tr><td>考点</td><td>极值原理,平均值定理.</td></tr></table>

## 本章教材习题全解

## (一)

1. 设(1) $u(x, y)$ 为区域 $D$ 内的调和函数；(2) 圆 $|z - a| < R$ 全含于 $D$ . 求证：当 $z = a + r e^{i \theta}, r < R$ 时，

$$
\begin{array}{r l} u (r, \theta) & = \operatorname{Re} f (a + r e ^ {i \theta}) \\ & = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} r ^ {n} (a _ {n} \cos n \theta + b _ {n} \sin n \theta), \end{array}
$$

且展式是唯一的.

证明:由条件(1)知 $u(x,y)$ 是 D 内的调和函数,则也必为圆 K: $|z-a|<R$ 内的调和函数,由教材中定理 3.19. 必在圆 K 内存在与 $u(x,y)$ 共轭的调和函数 $v(x,y)$ ,使 $f(z)=u(x,y)+\mathrm{i}v(x,y)$ 在 K 内解析. 所以在 K 内由泰勒定理可展开成 z-a 的幂级数: $f(z)=\sum_{n=0}^{\infty}c_{n}(z-a)^{n},z\in K$ ①

此时引入以 $a$ 为极点的极坐标 $(r, \theta)$ ，因而 $z = a + r\mathrm{e}^{\mathrm{i}\theta}(r < R)$ ，则①式化简为 $f(a + r\mathrm{e}^{\mathrm{i}\theta}) = \sum_{n=0}^{\infty} c_n r^n \mathrm{e}^{\mathrm{i}n\theta}$ ，令 $c_n = c_n' + c_n''\mathrm{i}(c_n', c_n''$ 为实数）

则 $u(r,\theta) + \mathrm{i}v(r,\theta) = \sum_{n = 0}^{\infty}(c_n' + c_n''\mathrm{i})r^n (\cos n\theta +\mathrm{i}\sin n\theta)$ 

令 $c_{0}^{\prime} = \frac{a_{0}}{2}, c_{n}^{\prime} = a_{n}, -c_{n}^{\prime \prime} = b_{n}$ , 则

$$
u (r, \theta) = \frac {a _ {0}}{2} + \sum_ {n = 1} ^ {\infty} r ^ {n} (a _ {n} \cos n \theta + b _ {n} \sin n \theta)\tag{②}
$$

由 ① 的唯一性故知 ② 的唯一性.

2. 如果 $u(z)$ 在 z 平面内是有界的调和函数, 试证 $u(z)$ 恒等于常数.

证明:由定理 3.19, 必存在 $f(z)$ 在 $C$ 上解析, 且有 $\operatorname{Re} f(z) = u(z)$ , 又由题设 $|u(z)| \leqslant M < +\infty$ . 因此, $|\mathrm{e}^{f(z)}| \leqslant \mathrm{e}^M$ . 再根据刘维尔定理, 可知整函数 $\mathrm{e}^{f(z)}$ 必为常数, 从而 $u(z)$ 也必为常数.

3. 设 $f(z)$ 为一整函数且不恒等于一常数, $u(x, y) = \operatorname{Re} f(z)$ , 则对于任一实数 $a$ , 必有平面上的点 $(x_0, y_0)$ 使 $u(x_0, y_0) = a$ .

证明:分两种情况讨论.

(1) 若 $f(z)$ 为一多项式, 其值必填满 w 平面, 故其实部可取实轴上任一值.

(2) 若 $f(z)$ 为一超越整函数, 必以 $\infty$ 为本性奇点. 由定理 5.9, $f(z)$ 必取每一个有限值无穷多次, 最多除去一个例外值, 即例外有限值最多一个.

今设 $u(x, y)$ 不取实轴上的有限点 $a_0$ ，则 $f(z)$ 不取过 $a_0$ 的直线 $u = a_0$ 上的任何值，这与上面的讨论矛盾。

4. 设(1) $u(x, y)$ 是区域 $D$ 内的调和函数；(2) 圆 $K$ 全含于 $D, u(x, y)$ 在 $K$ 内恒等于一常数 $a$ . 求证 $u(x, y)$ 在 $D$ 内恒等于 $a$ .

证明:作辅助函数 $\psi(x,y)=u(x,y)-p(x,y)$ ，则 $\psi(x,y)$ 也在 D 内调和，且在单连通区域 K 内 $\psi(x,y)\equiv0$ 。由定理 3.19，在 K 内设与 $\psi(x,y)$ 共轭的调和函数为 $\varphi(x,y)$ ，作 $f(z)=\psi(x,y)+\mathrm{i}\varphi(x,y)$ ，则 $f(z)$ 在 K 内解析。

因在 K 内 $\varphi_{x} = -\psi_{y} \equiv 0, \varphi_{y} = \psi_{x} \equiv 0.$ 故在 K 内 $\varphi(x, y) = b$ (常数)，从而 $f(z)$ 在 K 内等于常数 bi. 又由解析函数的唯一性定理知 $f(z)$ 在 D 内恒等于常数 $bi$ ，于是 $D$ 内必有 $\psi (x,y)\equiv 0$ ，从而在 $D$ 内.

$$
u (x, y) \equiv p (x, y) \equiv a.
$$

5. 设(1) $u(x,y)$ 为区域 D 内的调和函数；

(2) $(x_{0},y_{0})\in D,u(x_{0},y_{0})=a;$ 

(3) $U$ 是 $(x_0, y_0)$ 的一个邻域, $U \subseteq D$ ,

求证: U 内有无穷多个点, $u(x, y)$ 在其上的值都是 a.

证明: 若在 D 内点 $u(x,y) \neq$ 常数, 由条件(2), (3) 及定理 3.19, 可在 U 内作以 $u(x,y)$ 为实部的解析函数 $f(z) = u(x,y) + \mathrm{i}v(x,y) \neq$ 常数.
由保域定理知，含点 $w_{0}=f(z_{0})$ 的 U 象 $G=f(U)$ 也是一个区域， $z_{0}=x_{0}+iy_{0}$ （如图 9-1）.
设 $w_{1}$ 为过 a 平行于虚轴上异于 $w_{0}$ 的点且 $w_{1} \in G = f(U)$ . 则方程 $w_{1} = f(z)$ 必在 U 内有解，这样的 $w_{1}$ 在 G 内有无穷多个点，其实部 $u(x_{1},y_{1})=a$ .

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/dd14067321a5416cae7c1c2b7c19b3851619317fa411e647bfc7094b19c33389.jpg)



图9-1


6. 试求在单位圆 K 内调和、在闭圆 $\overline{K}$ 上（除去其上两点 $\alpha, \beta$ 外）连续的函数，这个函数在圆弧 $\alpha\beta$ 上取值 1，在单位圆周的其余部分上取值 0.

证明:在平面上适当取坐标系,使其 $\alpha$ 和 $\beta$ 的辐角均在 $(0,2\pi)$ 内(图9-2).

由题设，令

$$
u (\mathrm{e} ^ {i \theta}) = \left\{ \begin{array}{l l} 1, 0 <   \alpha <   \theta <   \beta <   2 \pi ; \\ 0, 0 \leqslant \theta \leqslant \alpha \text {或} \beta \leqslant \theta \leqslant 2 \pi \end{array} \right.\tag{*}
$$

又设 $|z| < 1$ 内的点 $z = r\mathrm{e}^{\mathrm{i}\varphi}(0 \leqslant r < 1, 0 \leqslant \varphi \leqslant 2\pi)$ 

由单位圆内的泊松积分公式

$$
\begin{array}{r l} u (r, \varphi) & = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (\mathrm{e} ^ {\mathrm{i} \theta}) \frac {1 - r ^ {2}}{1 - 2 r \cos (\theta - \varphi) + r ^ {2}} \mathrm{d} \theta \\ & = \frac {1}{2 \pi} \int_ {\alpha} ^ {\beta} \frac {1 - r ^ {2}}{1 - 2 r \cos (\theta - \varphi) + r ^ {2}} \mathrm{d} \theta \end{array}
$$

由不定积分公式

$$
\begin{array}{r l} u (r, \varphi) & = \frac {1 - r ^ {2}}{2 \pi} \cdot \frac {2}{\sqrt {(1 + r ^ {2}) ^ {2} - (- 2 r) ^ {2}}} \cdot \arctan \left[ \sqrt {\frac {(1 + r ^ {2}) + 2 r}{(1 + r ^ {2}) - 2 r}} \tan \frac {\theta - \varphi}{2} \right] _ {\alpha} ^ {\beta} \\ & = \frac {1}{\pi} \left[ \arctan \left(\frac {1 + r}{1 - r} \tan \frac {\beta - \varphi}{2}\right) - \arctan \left(\frac {1 + r}{1 - r} \tan \frac {\alpha - \varphi}{2}\right) \right] \end{array}
$$

## 第9章 调和函数

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/7e9ba74236b2bc3b59455f85f0848b61dec2057caee48c6be89fe1ab5d0b93e5.jpg)



图9-2


## (二)

1. 试用调和函数的平均值定理证明：

$$
\int_ {0} ^ {\pi} \ln (1 - 2 r \cos \theta + r ^ {2}) \mathrm{d} \theta = 0,
$$

其中-1<r<1.

提示: 当 $0 \leqslant r < 1$ 时, 令 $z = r e^{i\theta}$ , 考虑 $\mathrm{Ln}(1 - z)$ 在 $|z| < 1$ 内的一个单值解析分支 $\ln(1 - z)$ . 于是 $u(z) = \mathrm{Re}[\ln(1 - z)]$ 在 $|z| < 1$ 内调和. 且有 $u(0) = \mathrm{Re}[\ln 1] = 0$ . 再利用第二章习题(一)21 的结果; 当 $-1 \leqslant r < 0$ 时, 可考虑 $\mathrm{Ln}(1 + z)$ 在 $|z| < 1$ 内的一个单值解析分支 $\ln(1 + z)$ , 再作类似于上段的讨论, 即可得到证明.

证明: 当 $0 \leqslant r < 1$ 时, 考虑函数 $\mathrm{Ln}(1 - z)$ 在 $|z| < 1$ 内的一个解析分支. 显然

$u(z) = \mathrm{Re}[\ln (1 - z)]$ 在 $|z| < 1$ 内调和，且有 $u(0) = \mathrm{Re}[\ln 1] = 0.$ 在圆周 $|z| = r < 1$ 上，有

$$
u (r \mathrm{e} ^ {\mathrm{i} \theta}) = \operatorname{Re} [ \ln (1 - z) ] = \ln | 1 - r \mathrm{e} ^ {\mathrm{i} \theta} | = \frac {1}{2} \ln (1 - 2 r \cos \theta + r ^ {2})
$$

应用调和函数的算术平均值公式,可得

$$
u (0) = \frac {1}{2 \pi} \int_ {0} ^ {2 \pi} u (r e ^ {i \theta}) d \theta
$$

即

$$
\begin{array}{r l} 0 & = \frac {1}{4 \pi} \int_ {0} ^ {2 \pi} \ln (1 - 2 r \cos \theta + r ^ {2}) \mathrm{d} \theta \\ & = \frac {2}{4 \pi} \int_ {0} ^ {\pi} \ln (1 - 2 r \cos \theta + r ^ {2}) \mathrm{d} \theta \end{array}
$$

于是得到,当 $0 \leqslant r < 1$ 时

$$
\int_ {0} ^ {\pi} \ln (1 - 2 r \cos \theta + r ^ {2}) \mathrm{d} \theta = 0
$$

当 $-1 < r \leqslant 0$ 时, 可考虑 $\ln(1 + z)$ 在 $|z| < 1$ 内的一个解析分支. $\ln(1 + z)$ 在 $|z| \leqslant r_1 < 1$ 上作类似于上述的讨论, 即可证得

$$
\int_ {0} ^ {\pi} \ln (1 + 2 r _ {1} \cos \theta + r _ {1} ^ {2}) = 0, (0 \leqslant r _ {1} <   1)
$$

于是得到,当 $-1<r\leqslant0$ 时

$$
\int_ {0} ^ {\pi} \ln (1 - 2 r \cos \theta + r ^ {2}) d \theta = \int_ {0} ^ {\pi} \ln [ 1 + 2 (- r) \cos \theta + (- r) ^ {2} ] d \theta
$$

$$
= \int_ {0} ^ {\pi} \ln [ 1 + 2 r _ {1} \cos \theta + r _ {1} ^ {2} ] \mathrm{d} \theta (r _ {1} = - r)
$$

故由上述讨论可知 $\int_0^\pi \ln (1 - 2r\cos \theta + r^2)\mathrm{d}\theta = 0(-1 < r < 1)$ 

2. 如果两个二元实函数 $u_{1}(x, y)$ 与 $u_{2}(x, y)$ 在区域 $D$ 内为调和，在闭域 $\overline{D}$ 上连续，且在 $D$ 的所有边界点处有

$$
u _ {1} (x, y) = u _ {2} (x, y),
$$

试证: 在 D 内恒有

$$
u _ {1} (x, y) = u _ {2} (x, y).
$$

提示: 考虑 $u(x,y)=u_{1}(x,y)-u_{2}(x,y)$ .

证明:令 $u(x,y)=u_{1}(x,y)-u_{2}(x,y)$ ，易知函数 $u(x,y)$ 在 $\overline{D}$ 上连续，在 D 内调和，在边界点处 $u(x,y)=0$ ；故 $u(x,y)$ 在 $\overline{D}$ 上的最大值与最小值都在边界上取得，故在 D 内的任一点 $(x,y)$ 都有

$$
0 \leqslant u (x, y) \leqslant 0
$$

从而 $u(x,y)\equiv 0,(x,y)\in G.$ 亦即 $u_{1}(x,y)\equiv u_{2}(x,y),(x,y)\in G.$ 

3. 设二元实函数 $u(x, y)$ 是在 $0 < |z| < \rho (< +\infty)$ 内的有界调和函数. 试证: 适当定义 $u(0,0)$ 后, $u(x, y)$ 是在 $|z| < \rho$ 内的调和函数.

证明:(1) 研究 $u(z)$ 在 $D:0<|z|<\rho$ 内的共轭调和函数.

$$
v (z) = \int_ {z _ {0}} ^ {z} - u _ {y} \mathrm{d} x + u _ {x} \mathrm{d} y + c\tag{*}
$$

上式中的 $c$ 是某一确定的复数, 积分路径是联结 $z_0$ 和 $z$ 且在 $D$ 内的任一简单逐段光滑曲线, 由于 $D$ 是去心圆, 不单连通, $v(z)$ 就可能是 $z$ 的多值函数. 设 $r$ 是在 $D$ 内的一条围线, 原点在 $r$ 的内部, 则当 $z$ 沿 $r$ 的正向绕行一周时, $v(z)$ 有增量.

$$
\Gamma = \int_ {r} - u _ {y} \mathrm{d} x + u _ {x} \mathrm{d} y
$$

于是 $(\ast)$ 式可写成 $v(z) = v_0(z) + k\Gamma + c$ 

其中 $v_{0}(z)$ 是 (*) 式中积分的一支, k 为任一整数.

(2) 当 $\Gamma = 0$ 时, $v(z)$ 是 $D$ 内的单值调和函数. 从而 $f(z) = u(z) + \mathrm{i}v(z)$ 是 $D$ 内的单值解析函数. 于是令

$$
g (z) = \mathrm{e} ^ {f (z)} = \mathrm{e} ^ {u (z) + \mathrm{i} v (z)}
$$

它也是 D 内的单值解析函数.

又由 $u(z)$ 在 $D$ 内有界知 $g(z)$ 也在 $D$ 内有界. 因此, $z = 0$ 是 $g(z)$ 的可去奇点, 规定 $g(0) = \lim_{z \to 0} g(z)$ , 相应地, 就规定了 $u(0,0) = \lim_{z \to 0} u(z)$ . 作了这样规定后, $g(z)$ 在 $|z| < \rho$ 内解析, 因而 $f(z)$ 在 $|z| < \rho$ 内解析, 从而 $u(z)$ 在 $|z| < \rho$ 内调和.

(3) 当 $\Gamma \neq 0$ 时, 考虑 $f(z) = u(z) + \mathrm{i}v(z) - \frac{\Gamma}{2\pi}\ln z$ 

它在 $D$ 内单值解析, 这是因为当 $z$ 沿 $r$ 正向 (负向) 绕行一周时, $\mathrm{i}v(z)$ 有增量$\mathrm{i}\Gamma (-\mathrm{i}\Gamma)$ ，而 $-\frac{\Gamma}{2\pi}\ln z$ 有增量 $-\frac{\Gamma}{2\pi}\cdot 2\pi \mathrm{i} = -\mathrm{i}\Gamma (\mathrm{i}\Gamma)$ ，从而 $f(z)$ 无增量，并且 $f(z)$ 的实部 $u(z) - \frac{\Gamma}{2\pi}\ln |z|$ 及虚部 $v(z) - \frac{\Gamma}{2\pi}\arg z$ 为共轭调和函数.令 $g(z) = \mathrm{e}^{\frac{2\pi}{\Gamma}(u + \mathrm{i}v)} = \mathrm{e}^{\frac{2\pi}{\Gamma}(u + \mathrm{i}v - \frac{\Gamma}{2\pi}\ln z + \frac{\Gamma}{2\pi}\ln z)}$ $= \mathrm{e}^{\ln z}\mathrm{e}^{\frac{2\pi}{\Gamma} f(z)} = z\mathrm{e}^{\frac{2\pi}{\Gamma} f(z)}$ 

它也是 $D$ 内的单值解析函数, 又 $|g(z)| = |z| \mathrm{e}^{\frac{2\pi}{\Gamma} u(z)}$ , 由于 $u(z)$ 在 $D$ 内有界, 可知 $g(z)$ 也在 $D$ 内有界. 因此, $z = 0$ 是 $g(z)$ 的可去奇点, 同样, 可证得适当规定 $u(0,0)$ 后, $u(z)$ 在 $|z| < \rho$ 内调和.

![image](https://cdn-mineru.openxlab.org.cn/result/2026-11-28/049edc45-e209-43b3-b185-dd61d4299c80/c66b0781c053723fdd63bdfa74fd937ab0d80a71b394fc80e079fede165f42cb.jpg)



图9-3
