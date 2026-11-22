# Raffoul（2025）第十六轮：指数稳定性反例、Lyapunov稳定证明与二次型复核

日期：2026-11-22。基于GitHub main第十五轮SHA 13bdff5c25b4c2a32e431fd4fef4accae27f25af。**本轮数学质检基于已入库中文版TeX而非新获取的原英文PDF页面，不能声称已完成对应原书物理391—459页的Q1逐字对照，更不能将译稿中的定理错处直接归咎于原作者。**

## A. 定理6.5.2：现存假设实际上不足以推出指数稳定

正式改动：chapters/chapter-06-part-65b.tex。取整个实数状态空间上的非自治标量系统
\[
x(n+1)=\frac{n+1}{n+2}x(n),\quad V(n,x)=x^2.
\]
令 \(p=q=r=2\)、\(\lambda_1(n)=\lambda_2(n)=1\)，
\(\lambda_3(n)=1-[(n+1)/(n+2)]^2=(2n+3)/(n+2)^2>0\)。
取 \(a=2,\delta=1,k=1,\gamma=1,\alpha=4/5\)。
则 \(0<\lambda_3(n)\le3/4<\alpha\)；
\(\Delta V=-\lambda_3(n)x^2\le-\lambda_3(n)x^2+2^{-n}\)；
\(V-V^{r/q}=0\le2^{-n}\)；
\(\lambda_1\equiv1\)非减；
\(\inf_n[-\ln(1-\lambda_3(n))/\ln2]=0<\delta\)。
因此现存(6.5.12)—(6.5.16)的全部条件成立。

然而对任意固定的起始时刻和非零初值有
\[
x(n)=\frac{n_0+1}{n+1}x(n_0),
\]
只以 \(O(n^{-1})\) 衰减，不可能被任何有限初值系数乘以正指数衰减上界控制。故此系统是渐近稳定、但**不是指数稳定**。这是满足全部已转录假设的严格反例，不只是证明技巧不足。

可证明的修正版须另外要求
\[
m=\inf_n\frac{\lambda_3(n)}{\lambda_2(n)^{r/q}}>0,\qquad
0<M=-\frac{\ln(1-m)}{\ln a}<\delta.
\]
在此条件下 \(a^M\lambda_3(n)/\lambda_2(n)^{r/q}\ge a^Mm=a^M-1\)，可合法控制原证明的乘积差分，进而推出指数衰减。原定理的逐项正与上界小于1不足以给出该统一下界。

## B. 定理6.1.1：现有译校错误地追加了不必要的前向不变假设

正式改动：chapters/chapter-06.tex。离散轨道确可跨越一个球面，但在定理本身已经给出的 \(f(0)=0\)、\(f\) 连续、\(V\) 正定及局部 \(\Delta V\le0\) 下，选半径 \(0<\eta<\varepsilon\) 使 \(f(B_\eta)\subset B_\varepsilon\)，并以紧致环带 \(\eta\le\|x\|\le\varepsilon\) 上 \(V\) 的正最小值 \(m\) 构造初值阈值 \(V(x_0)<m\)。若某次第一次离开 \(B_\eta\)，其落点仍在 \(B_\varepsilon\) 故必须 \(V\ge m\)，与沿先前轨道的 \(V\le V(x_0)<m\) 矛盾。因此原点稳定。**原有条件已经足够**，不能把“预先存在前向不变子水平集”错误地作为新增独立假设。

## C. 习题6.18：精确有理数矩阵补充证明

已在 chapters/chapter-06-qa-solutions-14-19.tex 增补与既有两步范数证明相独立的一步证书：
\[
A=\begin{pmatrix}1/2&1/2\\-1/2&1/3\end{pmatrix},\quad
P=\operatorname{diag}(2,3),\quad
A^{\mathsf T}PA=\operatorname{diag}(5/4,5/6).
\]
以 \(V=x^{\mathsf T}Px\)，有
\(\Delta V=-3x_1^2/4-13x_2^2/6\)，故
\(V_{n+1}\le(5/8)V_n\)；给出全局一致指数稳定的直接Lyapunov证明。

## D. 本轮回归与两书独立账

新增 scripts/test_raffoul_round16_lyapunov_audit.py 的**30个Python unittest方法定义**（包含有理数迭代、全部反例假设、几何衰减与二次型校验及正式TeX一致性）；登记进入 .github/workflows/raffoul-strict-qa.yml 的push/PR及实际测试命令。前轮534+30=**564个方法定义**、共**25份Raffoul数学回归脚本**。此数字**不是564/564均已在真实Runner上通过**；正式XeLaTeX、PDF逐页视觉及整书六维Q1—Q6终验仍缺证据。历史原编号Q2材料为270道，本轮是既有定理与题目深化，不新增编号题。

同时更正第十五轮质检报告残留的“5题/20项”误写，实际为7题/27项方法定义。Kelley–Peterson《Difference Equations: An Introduction with Applications》第2版仍无可靠可读同版原页，可信源页Q1=0、数学Q2=0、原图Q3=0。Raffoul本轮新增30项不混入第二本。

下一断点：获取英文同版原源页后进行第6章§6.1、§6.5定理归属Q1复核；继续§6.6及第7章时滞、临界周期解的数学边界二审。Kelley第二版须先解决可信同版原件的可读性。
