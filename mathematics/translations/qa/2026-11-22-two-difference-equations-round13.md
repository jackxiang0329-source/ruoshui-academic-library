# 两本差分方程译稿第十三轮严格质检：仓库级交接

时间：2026-11-22。原仓库jackxiang0329-source/ruoshui_math_tran，正式变更全部直接写main，未把临时计算文件冒充译文提交。

## 一、Raffoul（2025）真实原书物理338—343页

原源PDF逐页实证，新发现并确认以下严重错印/条件遗漏：

1. 原PDF338—339页对$0<|\lambda_1|<1<\lambda_2$的鞍点系统，误称初值$w_{20}=0$时稳定轴上的轨道发散；事实上$W(n)=(\lambda_1^nw_{10},0)\to0$，非零$w_{20}$才离轴发散。因此稳定方向为$w_1$轴、应称鞍点而非无稳定方向的源点。
2. 原PDF339—340页，当$\lambda_1<0,\lambda_2>1$时，奇偶镜像只改变$w_1$符号，即相对$w_2$纵轴反射；原书的固定奇偶象限及“横纵轴交替反射”缺少初值符号，不能一概而论。
3. 原PDF341页$\lambda_1=1,\lambda_2>1$时，整条$w_1$轴固定不动，因此原印“所有轨道范数趋于无穷”遗漏$w_{20}\ne0$条件。
4. **原PDF342页Jordan块四项连锁错误**：非平凡上三角Jordan递推不是解耦方程；第二式错用第一分量；通解漏掉系数$n$；$w_{10}=0$时轨道不保持在$w_2$轴。正确$J^n=\begin{psmallmatrix}\lambda^n&n\lambda^{n-1}\\0&\lambda^n\end{psmallmatrix}$。取$\lambda=2,W(0)=(0,1)$，真实$W(2)=(4,4)$，漏因子公式却给$w_1(2)=2$。
5. 同页还错误地给出普适单值对数轨道公式。最强反例$\lambda=3/4,W_0=(8,3)$，有$W_1=(9,9/4),W_2=(9,27/16)$，同一条真实离散轨道在两步中第一分量相同而第二分量不同，根本不存在全程适用的单值$w_2=F(w_1)$；且此处所有所需实对数的变量/底数均有定义。
6. 原书第339页引用Figure5.5(f)描述负特征值反射鞍点，但译校图figures/raffoul-figure-5-5.tex当前取正$\lambda_1=0.68$，是普通鞍点，不能认证为源反射轨道；已在TeX和figure-audit中明确Q1/Q3待验。

以上已正式增补chapters/chapter-05-part-56.tex，并同步errata.md、figure-audit.md、quality-check.md、progress.md、README.md和本轮详细报告。

**真实数学运行**：Python Fraction独立完成20,720项正负鞍点/象限/反射精确断言、46,840项Jordan矩阵与递推精确断言，共**67,560项全部PASS**；另独立核验单值曲线反例PASS。
**新增测试资产**：scripts/test_raffoul_round13_saddle_source.py（22个Python unittest方法定义）、scripts/test_raffoul_round13_jordan_original.py（26个定义），均已登记.github/workflows/raffoul-strict-qa.yml。此前417个定义+本轮48个=**465个定义**；不冒称48/48新方法在远端Runner执行或465/465全量通过。

源本PDF一共544物理页，本轮并未完成其余来源页逐式二校，也没有完整ElegantBook两遍XeLaTeX和PDF全页视觉通过；此前270个不同原编号题的可追踪Q2审校材料沿用，不重复增加数字。全书Q1—Q6仍未出版级验收通过。

详细报告：books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round13.md。

## 二、Kelley–Peterson第二版

本轮运行环境再查当前DjVu/Djv及作者相关源文件，仍无可信可读取的同版次原PDF/DjVu。独立目录现仍是ElegantBook、封面、README、质检与术语骨架；此前15项脚本仅为模板QA，不等于数学翻译。本轮真实第二版源页Q1核验**0页**、Q2原题**0道**、Q3原图**0张**。不能将Raffoul的错误、定理、回归方法计入第二本。本书Q1—Q6未通过。

第二本记录：books/kelley-peterson-difference-equations-zh/quality-check.md。

## 三、CI与下一断点

GitHub最新对应Raffoul workflow仍在分配Runner前失败，作业runner_name为空、steps=0，**不能用它判断程序本身的PASS或FAIL**。精确数学断言的本地通过与远端测试方法运行是两种不同证据。

下一轮优先：原书第五章其余错误定理的完整源页追踪，Fig5.5(f)负特征根轨道重绘与原图示意属性核查、Fig5.6(c)跨轴S形来源对校、5.39非双曲$q=1$高阶稳定性、整书实际编译/全页视觉。Kelley须先有可读同版次原书才可来源型翻译质检。
