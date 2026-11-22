# 两本差分方程译稿第十二轮严格质检：统一交接摘要
日期：2026-11-22。仓库：jackxiang0329-source/ruoshui_math_tran，main分支。

## 一本有真实源页的Raffoul（2025）

来源：用户原PDF物理334、337—341页。实际完成：

1. **源原著错误**：非奇异$A$不能推出原点是唯一平衡点；正确充要条件$\det(I-A)\neq0$，$A=\operatorname{diag}(1,2)$为显式反例。正式TeX已改。
2. **平衡点直线完整数学分类**：$A=\operatorname{diag}(1,\mu)$，区分固定点Lyapunov稳定、整个固定集合横向吸引、单点局部AS；严格区别$|\mu|<1$、$\mu=-1$、$\mu=1$、$|\mu|>1$，用$\mu=-2$否定原印仅用$\mu<1$的不足条件。原书第340页对一般极限多余且误导性的初值条件已修正。
3. **图5.6(c)真实性阻塞**：原书S形曲线有水平轴穿越，而当前译校采用的稳定正Jordan示例满足$w_2(n)=.78^nw_2(0)$，第二坐标非零时不变号。译校图的矩阵计算正确，**图与原图的来源形状不能认证**。已在正式插图TeX、figure-audit和质量记录保留Q1/Q3待验，不把自造矩阵自测等同源图真实性。
4. **真实测试**：8,743项Python Fraction精确代数断言全PASS；399项GitHub当前数值图形JS断言全PASS。新增22项标准库unittest**本地实际22/22 PASS**，且与Github最终脚本进行5,446字节FNV1a32哈希校验一致（d751f9a7），确认真实运行的正是当前提交版本；另14个图源外部约束unittest方法已登记CI，尚没有真实Runner完成日志。
5. **静态与局部构建**：最新正式TeX新增章节环境/括号配对无误，main.tex共126条直接input，未截断Git树126/126路径存在；代表性中文数学新公式真实XeLaTeX局部单页烟测成功，**不是**整本ElegantBook编译或PDF逐页终验。

Raffoul现有**19份数学测试Python脚本、417个unittest方法定义**（非417/417实际执行通过）。历史第1—7章仍为**270道不同原编号题有可追踪Q2材料**，本轮加深旧资料而不重复加题数。全544页与Q1—Q6出版终验依然未完成。

正式报告：books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round12.md；
数学勘误：books/raffoul-difference-equations-applications-zh/errata.md；
图形审查：books/raffoul-difference-equations-applications-zh/figure-audit.md；
测试：scripts/test_raffoul_round12_equilibria_jordan.py、scripts/test_raffoul_round12_fig55_fig56_source_alignment.py。

## 另一本：Kelley–Peterson《Difference Equations: An Introduction with Applications》（第2版）

现有真实GitHub工程目录**9份骨架文件**：README、ElegantBook类、主稿、TikZ封面及书目/质检/进度记录；**无可与原书逐页对应的正文源稿或习题**。历史DjVu文件格式识别不等于当前可读原件，过时README已订正。

本轮独立对现有工程执行**15项JS静态源码检查全部PASS**，验证XeLaTeX声明、Noto/Fandol后备字体、ElegantBook 4.7、可重复TikZ封面、四种图案、etoolbox依赖、目录/正文框架、唯一文件引用、无伪造章节与正确书名作者。

新增独立scripts/test_kelley_second_ed_scaffold.py（**15个标准库unittest方法定义**）、.github/workflows/kelley-second-ed-scaffold-qa.yml，**尚未在远端Runner实际成功执行该15项Python脚本**，亦尚未取得真实完整XeLaTeX/PDF成品。此类工程检查绝不等于原版数学或翻译合格。**可信原版核验0页、数学Q2 0题、Q1—Q6未通过**。

独立记录：books/kelley-peterson-difference-equations-zh/quality-check.md。

## CI / 两书共同的未结案

最新对应GitHub Actions运行：
- Raffoul严格数学与TeX源质检：run 44994195167，job为failure，**runner_name为空、steps=0**。
- Kelley第二版骨架质检：run 44994165712，job为failure，**runner_name为空、steps=0**。

以上是Runner在任何测试步骤执行之前失败的记录，不能用作新测试本身PASS/FAIL依据。完整ElegantBook两遍编译、全页PDF视觉、原书544页逐式审查、5.39非双曲边界高阶证明、Kelley同版次可读原件均未完成。

本轮新增Python回归**36个Raffoul方法+15个Kelley方法=51个方法定义**；实际本地完整执行并确认文件与GitHub字节一致的是Raffoul的22项，其他方法的Github Runner日志仍缺。两书结果严格独立记账；禁止以模板Q5静态检查替代原页Q1/Q2。
