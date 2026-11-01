# 第 4 章 §4.5 习题 1–10：复初等函数与柯西–黎曼方程

**原始依据：**原 PDF 第94–95页（印刷页81–82），逐题对照 chapters/ch04-surprises-exercises.tex。注意原 PDF 部分共轭上划线在纯文本提取中容易消失，已对照原书页图和既有译文。以下为**独立数学质检解答**，不是作者附带答案，不替换原题或改变数学编号。

## 1. \(\sin z,\cos z\) 的实部和虚部

把 \(z=x+iy\) 代入指数定义：
\[
\boxed{\sin(x+iy)=\sin x\cosh y+i\cos x\sinh y},
\]
\[
\boxed{\cos(x+iy)=\cos x\cosh y-i\sin x\sinh y}.
\]
因此 \(\operatorname{Re}\sin z=\sin x\cosh y\)，
\(\operatorname{Im}\sin z=\cos x\sinh y\)；
\(\operatorname{Re}\cos z=\cos x\cosh y\)，
\(\operatorname{Im}\cos z=-\sin x\sinh y\)。

## 2. 两个指定的非实三角函数值

\(\cos(iy)=\cosh y\)。选择
\(y=\operatorname{arcosh}2=\log(2+\sqrt3)\)，得
\[
\boxed{\cos(i\log(2+\sqrt3))=2}.
\]
\(\sin(iy)=i\sinh y\)，取
\(y=\operatorname{arsinh}4=\log(4+\sqrt{17})\)，得
\[
\boxed{\sin(i\log(4+\sqrt{17}))=4i}.
\]
这些是存在性例子，不必求全部反函数分支。

## 3. 复正弦和余弦的零点

由 \(e^{iz}-e^{-iz}=0\) 得 \(e^{2iz}=1\)，所以
\[
\boxed{\sin z=0\iff z=k\pi,\quad k\in\mathbb Z}.
\]
同理 \(e^{2iz}=-1\)，得到
\[
\boxed{\cos z=0\iff z=\pi/2+k\pi,\quad k\in\mathbb Z}.
\]
没有遗漏非实零点；对复指数取等于1、−1的所有解时须考虑 \(2\pi i\mathbb Z\)。

## 4. 共轭函数及线性分量

对于 \(z\mapsto\bar z\)，在任意 \(z_0\) 处的差商是
\(\overline h/h\)，沿实数 \(h\to0\) 时为1，沿纯虚 \(h\to0\) 时为−1；因此处处不可复导。

对 \(f(z)=a\operatorname{Re}z+ib\operatorname{Im}z=ax+iby\)，有
\(u_x=a,v_y=b,u_y=v_x=0\)。柯西–黎曼方程恰在
\[
\boxed{a=b}
\]
时处处成立；此时 \(f(z)=az\) 确实整函数。要注意这比“只在个别点满足”更强。

## 5. \(z e^{i\bar z}\) 的柯西–黎曼条件

利用 Wirtinger 记号
\(\partial_{\bar z}=(\partial_x+i\partial_y)/2\)，有
\[
\frac{\partial}{\partial\bar z}\Big(ze^{i\bar z}\Big)
=iz e^{i\bar z}.
\]
指数从不为零，因此该导数恰在 \(\boxed{z=0}\) 时为0。原题问是否**在整个 \(\mathbb C\)** 上满足柯西–黎曼，答案是**否**；实际只有原点满足，而且原点处 \(f'(0)=1\) 可由极限直接验证。

## 6. \(\cos(iz)=\cosh z\) 的柯西–黎曼条件

原题是 \(\cos(iz)\)，**没有复共轭符号**。由复三角函数与双曲函数的恒等式，
\[
\cos(iz)=\cosh z.
\]
令 \(z=x+iy\)，则
\[
\cosh(x+iy)=\cosh x\cos y+i\sinh x\sin y.
\]
因此
\[
u_x=\sinh x\cos y=v_y,\qquad
u_y=-\cosh x\sin y=-v_x.
\]
所以柯西–黎曼方程在整个 \(\mathbb C\) 上成立；函数 \(\cos(iz)=\cosh z\) 是整函数，当然也在任意非空开子集上成立。上一版将原题误读成 \(\cos(i\bar z)\)，并据此声称只在离散点成立，该结论与原题不符，现已纠正。
## 7. 已知虚部求整函数

\[
\boxed{f(z)=ia z^2+ib}
\]
的虚部恰为 \(a(x^2-y^2)+b\)，因为
\(iaz^2=ia(x^2-y^2)-2axy\)。
还可任意增加实常数而不改变虚部。

## 8. 非零点的模长函数

对 \(z_0\ne0\)，沿增量 \(h=t z_0/|z_0|\)（实 \(t\to0\)）与
\(h=it z_0/|z_0|\) 取差商。前一方向模长的一阶变化非零，而后一方向模长的一阶变化为0，因此它们的复差商极限不同，故
\[
\boxed{z\mapsto|z|\text{ 在任何 }z_0\ne0\text{ 不可导。}}
\]
等价的 C-R 理由是：实部 \(u=|z|\)、虚部 \(v=0\)，在非零点 \((u_x,u_y)=(x/r,y/r)\) 不可能同时为零。

## 9. \(|z|^2\) 与 \(|z|\) 在零点

\(|z|^2=z\bar z=x^2+y^2\)。C-R 条件为 \(2x=0,2y=0\)，只在 \(z=0\) 满足；直接求差商
\[
\frac{|h|^2-0}{h}=\bar h\longrightarrow0
\]
确实证明它在零点可导、\(f'(0)=0\)，其他点不可导。

而 \(|z|\) 在零点的差商 \(|h|/h\) 沿正、负实方向分别为 \(1,-1\)，极限不存在，故也不可导。

## 10. 已知实部求整函数

因为
\[
\operatorname{Re}(z^3)=x^3-3xy^2,\qquad
\operatorname{Re}(e^z)=e^x\cos y,
\]
故可取
\[
\boxed{f(z)=z^3+e^z}.
\]
增加任意纯虚常数仍符合条件。原题只要求构造一个函数，不必给出全部可能函数。

## 本批质检范围

已对照原PDF第94–95页与原译稿前10题，复共轭与 Wirtinger 计算经独立复核；答案另存本文件、未混入原书中文正文。第11–22题的拓扑/恒等定理/复对数详见本章下一份质检文件。
