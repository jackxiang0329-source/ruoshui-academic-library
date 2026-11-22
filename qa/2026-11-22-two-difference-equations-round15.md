# 两本差分方程译稿第十五轮严格质检：统一交接

日期：2026-11-22。GitHub私有仓库 jackxiang0329-source/ruoshui_math_tran，直接提交至main，排版保持ElegantBook/LaTeX风格。

## 一、Raffoul《Difference Equations and Applications》（2025）

本轮以**已有正式中文TeX数学内容**而非不可见的原英文页面，独立深查第5章原编号习题**5.37、5.38、5.39、5.40、5.48、5.49、5.51**（7道历史已有题，不新增不同编号覆盖数）。

- 5.37：参数$c_1=1$导致连续平衡点线，泛型四平衡点声明需限域；轴上及共存点乘子全部显式求出。
- 5.38：$r=1$时共存公式$0/0$且整条$(u,0)$轴不动；$r>1$时$det J_*=rlog r/(r-1)>1$，共存点严格不稳定。
- 5.39：共存点$J_*=egin{psmallmatrix}1&-K\s&Kend{psmallmatrix}$，完整三条严格Schur条件及消亡点$a+r=1$连续平衡点边界，严格区分“线性化判据充分”与“非线性渐近稳定性当且仅当”。
- 5.40：两类Jordan块的任意T次矩阵根给出明确构造，区分复数域一般根与共轭实二维块的实根。
- 5.48：对可逆、非临界周期外力系统证明现存周期公式满足**实际递推和整周期不变性**；奇异时改用线性相容条件。
- 5.49：用有界轨道Cesaro平均构造周期Poincare映射固定点，严格证明无周期解则无前向有界解，且无需可逆性。
- 5.51：二步Hill单周期矩阵显式求出，完整稳定参数恰为$0<alpha^2-eta^2<4$或$(alpha,eta)=(0,0)$，其余实参数均不稳定。

**GitHub已改文件**：books/raffoul-difference-equations-applications-zh/chapters/chapter-05-part-57-exercises.tex 与 chapter-05-part-58-exercises.tex；详细新报告在 books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round15.md；同步更新errata.md、quality-check.md、progress.md。

**回归方法定义**：新增 scripts/test_raffoul_round15_equilibria_floquet.py 共**27个标准库unittest方法定义**，已经加入 .github/workflows/raffoul-strict-qa.yml 的2组路径过滤与测试命令。前轮507 + 本轮27 = **534个方法定义**，共**24份Raffoul数学测试脚本**。已核对正式TeX括号配平、应有数学表达式与CI三处调用，并做独立SymPy/Jordan/二周期有理数代数验算；**没有取得整套27/27 Python或534/534远端Runner实际执行通过的日志**。

原有270道不同编号题历史Q2材料不重复加数。本轮未有可读原英文PDF物理第363—389页，不能登记为新增Q1逐页原文校对。原书总544物理页逐式二审、图形Q3、完整ElegantBook XeLaTeX多轮复编和PDF逐页视觉及Q1—Q6出版级终验都仍缺证据。

## 二、Kelley–Peterson《Difference Equations: An Introduction with Applications》（第二版）

再次确认当前没有能可靠解码、并核实同版次的原文PDF/DjVu。现有GitHub内容是ElegantBook模板、封面与先前15个结构方法定义，而不是已翻译原文。可信Q1对页**0页**、Q2原题**0题**、Q3原图**0张**，Q1—Q6整书均未验收。Raffoul上述全部数学改动和新增测试**不混记**第二本。

## 三、下一轮明确断点

Raffoul先补取得英文原PDF物理363—389页后完成新补七题的Q1中英逐式校对，再做§5.8剩余定理/习题及第6章二审；Kelley必须先取得可读的同一第二版原件、核对扉页和目录，才能进入可信源文数学质检。GitHub Actions如仍无真实runner步骤日志，就按**未获验证**管理，不以“工作流触发/测试方法存在”冒称成功。
