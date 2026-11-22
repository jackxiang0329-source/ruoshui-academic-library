# 两本差分方程中文译稿：第十轮严格质检（2026-11-22）

> 接续第九轮，对Raffoul (2025)及Kelley–Peterson第二版独立记账。这轮专门查“数学测试能通过，但模型/图形不忠实于原书”的严重风险；全部成果直接写入GitHub main。既有270个原编号题Q2覆盖量不重复计数。

## 1. 原书图5.6(d)：确证上一轮自测合格、原图却画错方向

依据用户Raffoul原PDF物理第339页原印FIGURE 5.6(d)，实际图中是多条水平方向向外伸展、左右远离中间纵轴的轨道。第九轮首次复绘却误取$A=\operatorname{diag}(1,0.62)$，使点沿竖直方向趋向横轴，并误称“稳定平衡点直线”。旧测试虽然验证了该错误自选矩阵和所画坐标的一致性，却没有独立约束原图方向，导致“测试绿、原图错”。这一处归类为**译校者复绘错误/Q1—Q3缺陷，而非原作者原印错误**。

**已经实际修复并推送**：figures/raffoul-figure-5-6.tex的(d)子图改用$A=\operatorname{diag}(1.25,1)$。由$w_1(n)=1.25^nw_1(0), w_2(n)=w_2(0)$，生成5个原图所示的水平高度、每层左右各1条，合计10条方向向外的真实离散轨道，每条有13个采样点和计算得到的箭头。$w_1=0$的竖直轴是平衡点集合、原点沿横向不稳定；与图5.7(a)的$A=\operatorname{diag}(1,0.6)$（竖向收缩、横轴平衡）严格区分。

已同步修复scripts/test_raffoul_phase_figures_round9.py的第509条测试：不再验证旧错误模型，而是要求按原第339页的横向运动检查全部10条轨道、13点/轨及源图方向。**真实独立JS检查：直接读取最新GitHub TeX并逐段计算矩阵积，285项断言全部PASS。** 但没有取得这张修订后新图的完整ElegantBook成品XeLaTeX与全页视觉检查成功记录，不能标为Q3/Q5全书通过。

## 2. 测试导入缺陷：修好，但不虚报为CI修复

scripts/test_raffoul_figures_round9.py此前导入其他scripts模块时，在仓库根直接执行python3 scripts/test_raffoul_figures_round9.py可触发ModuleNotFoundError。已在导入前明确把仓库根加入Python搜索路径。使用临时独立Python项目重现了直接执行失败和模块执行成功的差异。

**重要更正**：现有GitHub工作流实际使用python3 -m unittest -v，而非直接脚本运行；因此此缺陷仅影响直接调用方式，**没有证据可把GitHub Actions失败归因为该导入错误**。最新GitHub Actions的job仍然runner_name为空、steps=0、conclusion=failure；缺失真实Runner执行日志，不得声称全量数学测试通过。

## 3. 习题5.39：证明q=1边界在实际生物正参数范围内存在

模型$u_{n+1}=u_n(a+r e^{-dv_n})$，$v_{n+1}=ru_n(1-e^{-dv_n})$，参数$0<a<1,r,d>0$。正共存点定义$s=a+r-1>0$、$L=\ln(r/(1-a))>0$与$K=(1-a)L/s$。Jacobian为
\[
J_*=\begin{pmatrix}1&-K\\s&K\end{pmatrix},\qquad p=1+K,\quad q=(1+s)K.
\]
前轮只确定了$q<1$时局部指数稳定、$q>1$时不稳定，$q=1$的非线性等号边界未终审。

本轮构造严格参数族：任意$t>1$，取
\[
b=\frac1{\ln t}-\frac1{t-1},\qquad
a=1-b,\qquad r=bt,\quad d>0.
\]
以$G(h)=(h+2)\ln(1+h)-2h$及$G'(h)=\ln(1+h)-h/(1+h)>0$证明$0<b<1/2$，从而$1/2<a<1$、$r>0$、$s=b(t-1)>0$，完全符合原题正性和共存条件。此时
\[
\boxed{q=1,\quad p=1+\frac{\ln t}{t-1}\in(1,2),\quad p^2-4<0}.
\]
因此**确实存在**一整族非实、模1的共轭线性乘子；原著“当且仅当$q<1$”的等号部分不是可被参数限制自动排除的虚假端点。

若固定$t$使$b=b_*\pm\varepsilon$，则$q(b,t)=\ln t/(t-1)+b\ln t=1\pm\varepsilon\ln t$，所以正参数空间中严格稳定侧与不稳定侧均可任意接近$q=1$。这些证明均已写入chapters/chapter-05-qa-solutions-30-39.tex。

**必须保留的限制**：单位圆线性特征值既不能证明也不能排除非线性AS，仍需Neimark–Sacker高阶正常形或其它独立非线性判据，不能提前宣布原书充要断言成立或不成立。本轮真实本地Python针对8组参数数值验证$q=1$、负判别式、正性条件，并针对3组参数用中心有限差分独立计算Jacobian，全部通过。

## 4. 回归与交付的真实口径

- 新增scripts/test_raffoul_round10_source_borders.py：**14项Python unittest方法定义**，检查原图5.6(d)原始横向形状、10条真实轨道、图5.7对照、5.39边界族、谱/正平衡与Jacobian、工作流真实入口；已接入.github/workflows/raffoul-strict-qa.yml的push/PR过滤和测试执行序列。
- 以前共有341个方法定义，本轮增加14，合计**355个测试方法定义**。本轮**未**取得14/14在完整源码环境真实执行成功或355/355全套Runner执行成功的证据；真实执行的成果是285项源图坐标JS检查和专项Python数学计算。CI最近的runner仍无执行步骤。
- Raffoul旧有270个不同原编号习题的Q2可追踪材料继续有效，5.39属于**原题重复深度二校**、不是新题或新译页。
- Q1/Q3这次发现且修正了源图方向错误；最新版5.6(d)没有正式完整PDF的新版视觉终验。Q2明确了实际非双曲边界但未解决5.39的非线性AS。全544页原文逐式终校、全书XeLaTeX、PDF逐页视觉、书目索引和Q6远端真实成功记录仍缺，**Q1—Q6出版级全验收未完成**。
- 第二本Kelley–Peterson第二版：再次搜索Google Drive（精确作者Kelley、Peterson无匹配）；模糊Difference Equations仅返回与该书无关的Universal_Root_Representation_Monograph.pdf。仍没有可读的同版次DjVu/PDF供原页审查，故**源页核验0、数学严审0题、Q1—Q6均未通过**。不以Raffoul或异版书代替。

## 5. 下一轮优先级

新图5.6(d)真正整书编译与原PDF第339页逐幅比对；5.39非双曲$q=1$高阶稳定性；图5.4—5.7其他子图的来源形状交叉核验；原书544页公式/定义/参考文献的终验；排查GitHub Actions在runner分配之前失败的原因。第二本须等实际可靠同版次原件可读取后继续Q1/Q2。
