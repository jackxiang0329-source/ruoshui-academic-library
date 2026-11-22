# 两本差分方程译稿第十五轮严格质检：统一交接

日期：2026-11-22。GitHub私有仓库 jackxiang0329-source/ruoshui_math_tran，直接更新main，排版仍用ElegantBook/LaTeX。

## 一、Raffoul《Difference Equations and Applications》（2025）

基于已在仓库的中文版正式TeX而非原英文新页，本轮独立深化第5章原编号习题 **5.37、5.38、5.39、5.40、5.48、5.49、5.51**（7道历史已入库题，不虚增编号题覆盖数）。

- **5.37**：$c_1=1$出现连续平衡点线；精确推得泛型轴上及共存点的特征乘子，补齐参数范围。
- **5.38**：$r=1$时共存点公式为$0/0$，整个$(u,0)$轴不动；$r>1$时$\det J_*=r\log r/(r-1)>1$，共存点确实不稳定。
- **5.39**：共存点Jacobian为$J_*=\begin{psmallmatrix}1&-K\\s&K\end{psmallmatrix}$；完成三条Schur条件及$a+r=1$边界，严格区分线性化充分判据与一般非线性双向断言。
- **5.40**：对Jordan块构造任意$T$次矩阵根，说明复根与实二维共轭块实根的区别。
- **5.48**：严格证明可逆非临界周期外力系统的原译稿公式同时满足递推和周期性；临界时使用线性相容条件。
- **5.49**：以有界轨道的Cesaro均值构造周期Poincaré映射固定点，证明无周期解则无有界前向解；不需要矩阵可逆。
- **5.51**：Hill方程完整稳定参数集是$0<\alpha^2-\beta^2<4$或$(\alpha,\beta)=(0,0)$；其余实参数不稳定，特别将等号例外归类完成。

直接修改的正式源：books/raffoul-difference-equations-applications-zh/chapters/chapter-05-part-57-exercises.tex 和 chapter-05-part-58-exercises.tex。完整数学证明详见 books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round15.md；同步更新errata.md、quality-check.md、progress.md。

新增 scripts/test_raffoul_round15_equilibria_floquet.py 的 **27个Python标准库unittest方法定义**，并加入 .github/workflows/raffoul-strict-qa.yml 两套路径过滤和执行命令。Raffoul从此前507个方法定义增至**534个定义、24份数学脚本**；既有270个不同编号题的历史覆盖仍按270计。已做独立SymPy符号运算、精确二周期有理数算例、TeX括号配对与工作流引用核查，但**没有取得新增27/27或累计534/534的GitHub Runner成功执行日志**。

原英文原PDF物理363—389页本轮不可读取，**本轮没有新增Q1英中逐页逐式核验**；Q3原图、Q5完整PDF视觉、Q6完整复编和Q1—Q6出版级终验仍未完成。

## 二、Kelley–Peterson《Difference Equations: An Introduction with Applications》（第二版）

目前依然没有能够可靠读取并确认同一第二版的原PDF/DjVu正文。仓库现有ElegantBook工程、封面及旧有15个排版结构测试方法，不能冒充原著正文翻译。本书可信Q1源页**0页**、Q2数学原题**0题**、Q3原图**0张**，Q1—Q6均未达到整书验收。Raffoul全部新增七题证明与27方法不混算。

## 三、下轮接续

Raffoul若恢复原英文363—389物理页，优先将本轮七题逐页回源比对，再严审§5.8剩余定理及第6章；Kelley先解决同版原件的可读性并验扉页、目录。GitHub Actions如果没有实际Runner步骤日志，就保持“未获验证”。
