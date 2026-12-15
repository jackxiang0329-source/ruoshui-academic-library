# 两本差分方程最新中文译稿：第22轮最大量严格数学质检与交接

日期：2026-11-22；GitHub私有仓库`jackxiang0329-source/ruoshui_math_tran`主分支main。上轮第21轮基线为`b30a25d69e1d9f647547ffb065b863df0e0fd89e`。**所有交付文件直接推送GitHub，没有生成与本轮无关的本地交付稿。**

## A. Raffoul《Difference Equations and Applications》：§7.2.3新的实质数学修复

本轮再次严审§7.2.3有界时滞中性方程、原引理7.4与定理7.2.9—7.2.11的固定点证明，并将独立变时滞、非线性译校推广同时纳入检查。

**发现漏洞**：旧证明中的候选空间写为全部整数轴\(\mathbb Z\)，但历史\(Z_0=\{t_0-k,\dots,t_0\}\)只是有限集，原参数变分与已修正的变时滞版本仅决定未来\(t\ge t_0\)，未规定任意早于\(t_0-k\)的负时刻输出。因此不能宣称已在全\(\mathbb Z\)定义压缩映射。严谨版本必须限定于
\[
\boxed{
I_{t_0,k}=\{t_0-k,t_0-k+1,\dots\},\quad
S_\psi=\{z:I_{t_0,k}\to\mathbb R:\ z|_{Z_0}=\psi,\
\|z\|_{\infty,I_{t_0,k}}\le B_2\}.}
\]
这一闭集完备，正时间公式、核收缩及自映射半径可照原已核对不等式有效应用。原定理7.2.9—7.2.11、已入库的译校时变中性定理以及非线性时变推广中的空间定义与趋零子空间均已**直接更正正式LaTeX**。

**严格反例**：取\(t_0=0,k=2\)、全部\(a=b=c=0\)、\(v(t)=1/4\)、\(g(t)=2\)，历史集\(\{-2,-1,0\}\)为0。原核和严格为
\[
\sum_{r=0}^{t-1}|a(r)-v(r)|\left|\prod_{s=r+1}^{t-1}v(s)\right|
=\frac13(1-4^{-t})\le\frac13<\frac12.
\]
但若把未给历史的\(t<-2\)输出擅自保留输入，令两序列只在\(t=-3\)分别取\(1/4\)、0，则扩展映射前后两序列上确界距离都为\(1/4\)，**并非严格收缩**。这证明原双侧定义的不严谨确实可影响不动点论证，而不否定正确半轴上的真实稳定性。

新增`scripts/test_raffoul_round22_neutral_history_domain.py`，28个标准库Fraction/unittest方法定义，已在严格CI的两处路径过滤与一次执行命令登记；对应正式TeX为`books/raffoul-difference-equations-applications-zh/chapters/chapter-07-part-723.tex`。详细证明及工作流边界见该书`qa/2026-11-22-strict-qa-round22.md`。

**全量数量真正回读验证**：本轮从GitHub分3批逐份读取当前严格工作流内全部36份Raffoul回归脚本，每批的test_定义数是**312、222、323**，所以有**36份、857个已登记方法定义**，且全部36份各在工作流中引用3次。完整逐脚本清单见仓库`qa/2026-11-22-raffoul-test-inventory-round22.md`。这些是方法定义存在与CI注册数量，**绝不等于远端Runner实际857/857通过**；独立Python Fraction内存核验了上述几组新核等式与双侧距离反例，但不是整个工作流成功日志。

历史270道不同原编号原题有Q2材料可追踪的去重账不因为本轮旧定理重审而增加。没有新获取对应原英文第495—505页源图来做Q1逐式回核，原图Q3、整书XeLaTeX、最终PDF全页视觉Q5及全体Actions成功Q6仍未完成出版级终审。

## B. Kelley–Peterson《Difference Equations: An Introduction with Applications》第二版：Q0来源真实性再质检

**对前轮来源登记的确定性纠错**：
- 出版社Elsevier该第二版页面公开摘要标示**2nd Edition — May 5, 2000**，此前本工程误写“2000-06-16”；现已在`books/kelley-peterson-difference-equations-zh/qa/2026-11-22-official-second-ed-sources-round21.md`明确修正为**2000-05-05**。作者大学书目、Google Books书目另常记2001，最后仍须用户同版原件版权页判明日期/印次。
- 本书两位作者Kelley/Peterson还著有**另一册** *The Theory of Differential Equations*，网络检索到的`ErrataKPDEbook/LatestBookCorrectionsKP.pdf`是该**另一书**的2016年勘误，严禁由于作者相同、都为“second edition”而错误导入本书。已增加可追踪“错误书名黑名单”。
- 作者大学公开可索引的`sample_kp.html`展示SECOND EDITION、作者、目录关键词，作者主页也列本书Errata/important Correction/Additional Exercises and Answers资料入口，但本轮实际直接打开作者主页及样章HTML仍然超时，未取得原样章PDF或作者勘误附件文件本体/确切href。目录的搜索摘要是Q0证据，**不是任何可核实数学原页Q1**。

已在Kelley独立脚本`scripts/test_kelley_second_ed_official_sources.py`追加8个来源真实性、日期纠错、禁止跨书误引的unittest方法定义：该脚本现20个；加原ElegantBook骨架15个，本书累计**35个仅工程/书目方法定义**，绝不混算Raffoul 857项，也不把书目检查冒作数学Q2。两份脚本均由Kelley自己的GitHub Actions登记，但真实Runner的35/35成功证据也未取得。

Kelley第二版**可信可读同版原数学正文Q1=0页、数学原题Q2=0题、原图Q3=0图**；不伪造第二版章节译文、习题、定理、更正或双语校勘成果。出版Q5/Q6尚未验收。

## C. 第23轮精确续接与六维验收边界

1. **Raffoul**：继续核对原英文§7.2.3引理7.4、定理7.2.9—11物理495—505页与现存中文版原印/译校区分；追查§6.5例6.19尚未取得的完整英文参数限制。数学已修订的是对**现存中文公式**的严格验证，不能未读原页就认定原书原印错误。
2. **Kelley**：首先实际下载并阅读正确书名的作者官方勘误、重要更正、补充练习/答案及第二版样章，或恢复以前确认格式但不可解码的DjVu原件；先验扉页、目录、版次，才能开始原页Q1、逐式数学Q2。不能用*The Theory of Differential Equations*的PDF填充。
3. **构建测试**：争取真正的GitHub Actions job ID/steps/logs或可靠的本地执行输出，逐项核对857项Raffoul定义、35项Kelley工程/书目定义；随后XeLaTeX全书编译、PDF逐页视觉检查。当前commits combined statuses为空且可用workflow runs检索只覆盖PR首批，不能判定push CI真实通过；在此之前两本书整体Q1—Q6出版级验收均不得标通过。

**本轮两书改动、具体方法数、已验证数学反例和待补原页均独立留档，下一轮可直接接续。**
