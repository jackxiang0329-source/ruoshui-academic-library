# Raffoul（2025）第十八轮严格数学质检：Volterra全初始历史与非线性变时滞

日期：2026-11-22。承接第十七轮主分支提交61d63f66b353ae5daab5269512b473ce301373cb。直接修订已入库中文版LaTeX，**本轮没有取得原英文PDF物理459—470、495—505页的可靠新源图**，因此不得把本轮独立数学验算虚报为Q1英文逐字对校，亦不得未经回源把译稿命题问题归为作者原印错误。

## 1. 第6.6节推论6.3：任意初始历史完整稳定性证明

令 \(C_j=\sum_{s=j+1}^{\infty}|b(s,j)|\)。因为条件(6.6.5)中 \(\lambda>0\)，每个 \(C_j\) 自动有限。给定任意固定初始时刻 \(n_0\ge0\) 和有限历史 \(\phi(0),\ldots,\phi(n_0)\)，取
\[
K_\lambda(n_0)=1+\lambda\sum_{j=0}^{n_0-1}C_j<\infty.
\]
原非负Lyapunov泛函
\[
V_1(n)=|x(n)|+\lambda\sum_{j=0}^{n-1}\sum_{s=n}^{\infty}|b(s,j)|\,|x(j)|
\]
满足 \(V_1(n_0)\le K_\lambda(n_0)\|\phi\|_\infty\)。结合 \(\Delta V_1(n)\le-\alpha|x(n)|\)、
\(V_1(n)\ge|x(n)|\) 直接推出
\[
\boxed{\sup_{n\ge n_0}|x(n)|\le K_\lambda(n_0)\|\phi\|_\infty,\quad
\sum_{n=n_0}^\infty|x(n)|\le K_\lambda(n_0)\|\phi\|_\infty/\alpha.}
\]
故稳定性与 \(l^1\) 求和性分别得证，无须把“前向稳定”额外当作未经证明的假设。由于 \(K_\lambda(n_0)\) 可依赖 \(n_0\)，不擅自称一致稳定。

## 2. 第6.6节推论6.4：二次型初始历史控制

条件(6.6.7)在 \(\lambda>0\) 下同样给出各 \(C_j<\infty\)。对
\(V_2(n)=x(n)^2+\lambda\sum_{j<n}\sum_{s\ge n}|b(s,j)|x(j)^2\)，
有 \(V_2(n_0)\le K_\lambda(n_0)\|\phi\|_\infty^2\)。再由
\(\Delta V_2\le-\alpha x(n)^2\)、\(V_2\ge x(n)^2\)，严格得
\[
\boxed{\sup_{n\ge n_0}|x(n)|
\le\sqrt{K_\lambda(n_0)}\,\|\phi\|_\infty,\quad
\sum_{n=n_0}^\infty x(n)^2
\le K_\lambda(n_0)\|\phi\|_\infty^2/\alpha.}
\]
把旧稿模糊的“适当可和性”补为明确的初始数据常数及证明。上一轮对两组充分判据逻辑上不互相包含、但稳定性质 \(l^1\subset l^2\) 的区分继续保留。

## 3. 第7.2.3节非线性中性方程：补成严格定理

原模型 \(x(t+1)=a(t)x(t)+c(t)\Delta x(t-g(t))+q(t,x(t),x(t-g(t)))\) 仅提出向非线性推广的建议。本轮用已证明的时变交换误差
\(J(r)=c(r)[x(r+1-g(r))-x(r+1-g(r+1))]\)
给出严格扩展。设 \(1\le g(t)\le k\) 为整数时滞，\(q(t,0,0)=0\)，并在状态球半径 \(K\) 内有一致Lipschitz常数 \(L,E\)。令 \(\phi(r)=c(r)-c(r-1)v(r)\)，若辅助非零乘积有界、且
\[
\boxed{|c(t-1)|+\sum_{r=t_0}^{t-1}
(|a(r)-v(r)|+L+|\phi(r)|+E+2|c(r)|)
\left|\prod_{u=r+1}^{t-1}v(u)\right|\le\alpha<1,}
\]
则由修正参数变分算子在小闭球上的自映射及压缩性，推出零解局部稳定。若辅助乘积还趋零，再由固定前段与尾核估计推出局部渐近稳定。已写入正式章节，标为译校补充(7.2.48*)，**绝不冒称原书印有本新定理**。

## 4. 同时非线性、交替时滞的独立全局UES证书

取 \(g(t)=1\)（偶数）或 \(2\)（奇数），\(a=1/10,c=1/20,v=1/4\)，
\[
q(t,x,y)=\tfrac1{100}\tanh(x)\tanh(y).
\]
因 \(\tanh\) 为1-Lipschitz且模长不超过1，可取 \(L=E=1/100\)，\(\phi=3/80\)，新判据的核系数之和为 \(123/400\)；总充分界为
\[
\boxed{\tfrac1{20}+\tfrac{123}{400}\cdot\tfrac43=\tfrac{23}{50}<\tfrac12.}
\]
进一步，令 \(H_t=\max_{t-2\le j\le t}|x(j)|\)。由于 \(|q(t,x,y)|\le|x|/100\)，
\[
|x(t+1)|\le\tfrac{21}{100}H_t,\quad
H_{t+3}\le\tfrac{21}{100}H_t.
\]
于是 \(|x(t_0+h)|\le(21/100)^{\lfloor h/3\rfloor}H_{t_0}\) 对任意起始相位和历史成立，**严格证明全局一致指数稳定**。

另在不创建本地交付文件的独立JS数学核验中，检查10组不同历史起点的有理数Volterra泛函估计、16组不同时刻与带符号历史的非线性轨道各65步，未见违反上述不等式的样本。真实数学依据为精确代数证明，不把有限轨道检查当作全称证明。

## 5. 本轮代码和Q1—Q6边界

正式修订两份：chapters/chapter-06-part-66.tex 和 chapters/chapter-07-part-723.tex。新增严格回归脚本 scripts/test_raffoul_round18_volterra_history.py（22个标准库unittest方法定义）与 scripts/test_raffoul_round18_nonlinear_neutral.py（20个方法定义），已接入 .github/workflows/raffoul-strict-qa.yml 的push/PR路径与执行命令。从GitHub回读，两份TeX的环境与花括号配对、脚本方法数、工作流调用均通过静态检查。

Raffoul数学测试脚本历史28份＋2份＝**30份**，方法定义640＋42＝**682个**。这不是682/682全部实际Runner运行通过；尚未取得完整XeLaTeX/PDF终验记录。历史270道不同原编号题的Q2材料不重复加数，本轮深化已有两条推论与既有非线性模型，不是新增编号题。原英文源页Q1本轮新审核0；Q3原图、Q5整书逐页视觉、Q6完整Runner均缺完整成功证据。

Kelley–Peterson第二版独立维护：可信同版原文Q1=0页、数学原题Q2=0题、原图Q3=0张，原DjVu/PDF仍无法可靠核验；不能将Raffoul新增42个方法定义和数学证明记入第二本。两书整体Q1—Q6出版级终验均未通过。

## 6. 下一轮准确断点

优先用同版英文原页对照Raffoul第6.6节两条推论条件及(7.2.47)非线性建议；继续检查第7章大压缩自映射、周期条件及尚有边界的旧例题。Kelley需要取得可可靠读取且核对过扉页、目录的同一第2版PDF/DjVu原件后才能进行真正原文逐式二审。
