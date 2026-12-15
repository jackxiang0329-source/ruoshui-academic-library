# 两本差分方程译稿第十四轮严格质检：统一交接记录

日期：2026-11-22。仓库jackxiang0329-source/ruoshui_math_tran，main分支。译稿保持ElegantBook/LaTeX风格，正式数学证明、代码、勘误与记录均直接推送GitHub，不虚增原编号题数。

## 一、Raffoul《Difference Equations and Applications》（2025）

以用户实际原PDF物理第346—356页的**页面图像**为权威，严格对照第五章§5.7正式TeX：

1. 第346页不动点第二分量写成$f_1$而非$f_2$；给出$f_1=x/2$、$f_2=y/3+2/3$精确反例，正式译文附源页纠错。
2. 第347页原印Taylor各一阶偏导后漏相应扰动$\eta_1,\eta_2$；第350—351页还漏展开常量$x^*$，错写$g(x^*)=x^*$。译稿已有正确版本，本轮复核并保证来源误印归档。
3. 第350页原引理5.1对一般非线性局部AS把严格Schur条件说成双向等价，**数学上不成立**。新增两对$C^\infty$二维映射：同一个边界Jacobain分别可对应局部AS和不稳定。正根谱diag$(1,1/2)$及负根谱diag$(-1,1/2)$两类都给出完整证明；Schur对非线性AS只是充分而非必要。
4. 第352页Gronwall常数$G$丢失：非正规幂零矩阵$\begin{psmallmatrix}0&2\\0&0\end{psmallmatrix}$的线性零扰动在一步就否定原印强界；正式TeX已保留正确$G\|x_0\|(\xi+G\eta)^n$。
5. **第354页原著定理5.7.3其实是假的**，而非仅“尚未证明”。以光滑耗散ODE$\dot u=v,\dot v=-u^3-v^3$的时间1映射构造满足全部一致小量条件的真实非线性离散系统：Lyapunov$V=u^4/4+v^2/2$、$\dot V=-v^4$，LaSalle证明非线性**全局AS**；Jacobian却为非平凡Jordan块$\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}$，线性系统**不稳定**。完整严格推导已入章节。
6. 原书例5.17（355—356页）可比原印“稳定”更强：精确$V_{n+1}=(1-x_n^2)^2V_n$证明局部**渐近稳定**；完整两步/极限证明已入正式正文。

新增回归：
- scripts/test_raffoul_round14_linearization.py：30个unittest方法定义，其中**26项数学部分在本地真实执行26/26 PASS**；余4项源代码存在性检查在GitHub真实源码另行核验。
- scripts/test_raffoul_round14_example517.py：12个unittest定义，**本地12/12 PASS**。
- GitHub正式源码8/8独立验证PASS；两脚本均已登记严格Actions文件触发器与执行列表。

前轮Raffoul**465个方法定义**，本轮+42，现**507个unittest方法定义**，总**23份数学Python测试脚本**。**并不代表507/507真实运行成功**。既有**270道不同编号题**有可追踪Q2审核材料，本轮源原著定理深审**不重计新题**。整书544原PDF物理页逐式Q1、所有插图Q3、两遍完整ElegantBook XeLaTeX、PDF逐页视觉以及Q1—Q6出版级终验仍未完成。

详见books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round14.md及errata.md、quality-check.md、progress.md。

## 二、Kelley–Peterson《Difference Equations: An Introduction with Applications》（第2版）

当前容器文件和用户Library/对话附件再次检查DjVu/Djv、准确书名作者，**仍没有可可靠解码并验证同版次的原书页面**。本书正式GitHub工程只有ElegantBook主稿/封面和先前15项静态模板QA方法，不能当成数学翻译。第十四轮**原版源页Q1=0页、数学题Q2=0题、原图Q3=0张**，六维均未通过。Raffoul新增42个方法定义绝不并入该书。

详见books/kelley-peterson-difference-equations-zh/quality-check.md。

## 三、尚需处理的交付依赖

GitHub Actions此前多轮显示空runner、steps=0就失败；这不证明数学脚本PASS也不证明其FAIL。需要真实Runner获得测试日志，再正式构建完整两书XeLaTeX/PDF、逐页视觉校对。Raffoul下一断点可继续5.7—5.8源印定理、5.39非双曲$q=1$高阶稳定性与5.6图形源忠实；Kelley必须先取得同版可读原件。
