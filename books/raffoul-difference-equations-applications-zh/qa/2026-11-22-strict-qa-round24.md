# Raffoul《Difference Equations and Applications》第24轮严格质检

日期2026-11-22，接续第23轮提交539e6846809f8ad8084fb2103cd2ec9b65a6fc13。本轮已直接修订正式中文LaTeX章节 chapter-06-part-65a.tex 的原著定义6.5.1、定理6.5.1（式6.5.2—6.5.6）与例6.18周围的译校审查内容，推送main并同步Python数学回归。

**重要Q1来源界限：** 没有重新取得Raffoul英文同版原PDF物理445—453页的真实可读页，所有下面的假设和量词依赖已入库的中文版TeX。原英文如只要求沿某条轨道或随n缩小的状态区域而非全时间、固定邻域内所有x，以下全称不可能性推论不可直接归属原书原印。

## 一、定理6.5.1全时间全邻域假设的精确指数必要条件

当前转录假设是
\[
\lambda_1\|x\|^p\le V(n,x)\le\lambda_2\|x\|^q,\quad
\Delta V(n,x)\le-\lambda_3\|x\|^r+k a^{-\delta n},\quad
V(n,x)-V(n,x)^{r/q}\le\gamma a^{-\delta n}.
\]
参数均正，a>1，D是含原点的固定开邻域；对每个n及D中所有合法状态都成立，且下一步V有定义并非负。

1. **p≥q：** 若p<q，固定n，令非零x→0，第一式除以λ2‖x‖^p即强迫\(0<\lambda_1/\lambda_2\le\|x\|^{q-p}\to0\)，矛盾。
2. **r≤q：** 若s=r/q>1，固定小非零x使\(0<A=\lambda_1\|x\|^p\le V(n,x)\le B=\lambda_2\|x\|^q<1\)对所有n成立。紧区间[A,B]上\(u-u^s\)有与n无关正最小值m>0；第三式却要求\(m\le\gamma a^{-\delta n}\to0\)，矛盾。
3. **r≥q：** 由下一步V非负得\(\Delta V\ge -V(n,x)\ge-\lambda_2\|x\|^q\)。结合第二式得到\(\lambda_3\|x\|^r\le\lambda_2\|x\|^q+k a^{-\delta n}\)。固定非零x令n→∞得\(\lambda_3\|x\|^r\le\lambda_2\|x\|^q\)。若r<q，令x→0强迫正数\(\lambda_3/\lambda_2\le\|x\|^{q-r}\to0\)，矛盾。

故这些假设在所声明全称解释下可满足的**必要（非充分）条件**是
\[
\boxed{p\ge q=r}.
\]
r<q的精确有理数证书：r=1、q=2、λ3=1/2、λ2=1、固定x=1/4，取k=1、a=2、δ=1。比较式应为\(1/8\le1/16+2^{-n}\)，但从n≥5右端至多3/32<1/8，直接矛盾。此证书只展示一组局部不可能关系，不主张满足其余所有原著条件。

## 二、原书弱UES定义与通常一致Lyapunov稳定不同

当前定义6.5.1的“UES”要求\(|x(n_0+h)|\le C(|x_0|)a^{-\delta h}\)，C独立n0，却没有要求\(C(\rho)\to0\)或\(C(\rho)\le K\rho\)。构造连续的非自治标量系统
\[
F(n,x)=\begin{cases}
2^n x/(1+2^n|x|),&n\text{为偶数},\\
0,&n\text{为奇数}.
\end{cases}
\]
每条轨道从任意n0出发一步后绝对值≤1，最多两步后为零，故取\(a=2,\delta=1,C(\rho)=\rho+2\)便逐字满足原书的弱UES估计。然而n0=2m、x0=2^{-2m}→0时，\(x(n_0+1)=1/2\)，使ε=1/4不存在统一初值稳定半径；所以不一致Lyapunov稳定。这只反驳**定义之间不加条件的等同**，不主张这个例子满足原著定理6.5.1的全部Lyapunov假设。

## 三、原书例6.18独立给出真正满足现存定理却不满足线性增益UES的实例

方程\(x(n+1)=\sigma x(n)+R x(n)^{1/3}a^{-ln}\)。选\(\sigma=0,R=1/4,a=2,l=4,V(n,x)=x^2\)，取
\[
p=q=r=2,\quad \lambda_1=\lambda_2=1,\quad
\lambda_3=47/48,\quad\alpha=99/100,\quad
\delta=12,\quad\gamma=1.
\]
幅度原条件为R²/3=1/48<1；由Young估计得到对应V差分条件；(6.5.4)为47/48≤99/100；(6.5.5)为V−V=0；(6.5.6)为12>log_2 48，因2^12>48。故在当前数学转录下确可采用该原著较弱UES充分定理。

但n0=0、x0=2^{-3m}时，
\[
x(1)=2^{-m-2},\qquad |x(1)|/|x_0|=2^{2m-2}\to\infty.
\]
所以不存在固定有限K及0<ρ<1使通常的线性增益型\(|x(n_0+h)|\le K|x_0|\rho^h\)在原点邻域内成立；h=1就已矛盾。弱UES结论本身没有被否定，只是不能擅自升级为强UES。

## 四、代码/台账/真实验收

- 正式文件：books/raffoul-difference-equations-applications-zh/chapters/chapter-06-part-65a.tex。已写入全部分支严格证明、原书例6.18完整具体参数核算、量词回源边界。
- 新脚本：scripts/test_raffoul_round24_weak_ues_and_vacuity.py，含**66个标准库Fraction/unittest方法定义**，覆盖p<q、r<q、r>q及正确p≥q=r必要性、弱UES与真实一致Lyapunov差异、原例6.18定量Young证书。曾发现一条测试字面锚点将“本书较弱UES定义”错写成“本书较弱定义”，已在提交前更正并逐项用GitHub TeX内容回读核验所涉文本锚点。
- .github/workflows/raffoul-strict-qa.yml已在push/PR路径过滤及unittest命令登记新脚本；scripts/audit_raffoul_test_inventory.py最低阈值更新为**38个数学脚本、971个Python方法定义**。之前37/905+新增1/66=38/971。
- 本轮仅确认已提交的数学证明、独立Fraction计算与源码/工作流登记，**没有真实971/971 GitHub Runner执行成功日志**。历史270道不同原编号原题Q2追踪材料不重复加数；Q1同版英文原页本轮新增0、Q3原图/整书XeLaTeX/PDF逐页Q5/Runner全部Q6仍无新出版级验收。

## 五、另一书与下一轮

Kelley–Peterson《Difference Equations: An Introduction with Applications》第二版仍只有15个ElegantBook工程和20个书目/来源审核方法，共35项非数学定义；可信同版原文数学Q1=0页、原数学题Q2=0、原图Q3=0。作者第二版Errata、important Correction、Additional Exercises、样章PDF本体未真正取得；网页同作者另一册The Theory of Differential Equations勘误不得混用。

第25轮优先回源核对Raffoul英文定理6.5.1的实际量词与D的前向不变性、是否只沿轨道适用；继续数学审查第6章剩余指数稳定命题。Kelley先获取可核验第二版原PDF或作者勘误附件，再按原页Q1、原题Q2逐页数学审查。远端Actions成功日志、整书XeLaTeX与PDF全页视觉终审未真实取得前不得声称Q5/Q6通过。
