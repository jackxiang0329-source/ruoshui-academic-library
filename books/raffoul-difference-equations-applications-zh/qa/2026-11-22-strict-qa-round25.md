# Raffoul《Difference Equations and Applications》第25轮严格质检：源书身份P0与例6.17的最优不变球

日期2026-11-22，接续第24轮main交接 c1f89dd17c48097bbe07a4e40fc016591157fa0e。所有成品原地推送GitHub，用户不需要本地生成最终PDF。**本轮同时分账Q0原书来源真实性与Q2独立数学正确性。**

## A. 重大P0原书身份证据：正式338页与历史“PDF物理544页”缺乏映射

官方Elsevier/Academic Press《Difference Equations and Applications》ISBN **978-0-443-31492-6**，正式检视书目列**Page Count 338**（https://www.inspectioncopy.elsevier.com/book/details/9780443314926）；ScienceDirect同版目录（https://www.sciencedirect.com/book/monograph/9780443314926/difference-equations-and-applications）印刷第1章1—25、第3章83—136、第4章137—164、第5章165—233、第6章235—284、附录A309—317、索引321—324页；官网书目2024年出版、2025年版权是不同口径，不应擅自认为另版。

但GitHub译稿README历史称“原PDF物理页至544”；第一章标17—57，第3章149—154、第4章237—240、第5章280—291、第6章开篇391—399且§6.5另标445—453，第7章开篇471—479且§7.2.3标495—505。数套标签在章节顺序上可能对应重排后的一个较长PDF，但**目前没有该文件本体、SHA256、真实总物理页、扉页版权ISBN截图及印刷→物理页→TeX公式的可审核映射**。**不得把338与544直接看作书目伪造证据，也不得将历史物理页号继续当作已经证实的Q1同版英语逐页核对**。

为此已在仓库根建立：
- qa/2026-11-22-raffoul-source-identity-round25.md —— 官方出版社证据、全部8个源码物理页标签、待映射状态及要求；
- qa/raffoul-source-provenance.json —— 机器可审的ISBN、出版与版权年、338官方页数、逐章官方印刷页、8处历史标签、原文件身份未确认的null字段；
- scripts/audit_raffoul_source_provenance.py —— CI独立来源门槛：在无文件指纹和页图时向Actions发出显著Q0/Q1**未认证**警告；将来如果有任何人把状态设成source_verified却没有真实SHA256、标题/版权/ISBN/页映射全证据，硬性失败。
- .github/workflows/raffoul-strict-qa.yml —— 已将此来源检查注册为**单独的Q0步骤**，不会将“Q1未知”误报为Python数学unittest本身失败。

本轮已回读json、8个GitHub源码页码文本及两套工作流的实际登记；该验证证明了**机器警告能检查既有源码与账目一致**，并没有访问同版原英文数学页。原书所谓“作者印误”归属需在取得源英文页图后恢复，已独立证明的中文数学Q2结论仍可保留。

## B. 第6章原例6.17：最大原点中心前向不变闭球及显式两步UES

正式文件 books/raffoul-difference-equations-applications-zh/chapters/chapter-06-part-65a.tex。已转录原例6.17：
\[
x_{n+1}=-\frac12x_n+y_n^2,\qquad
y_{n+1}=-\frac12y_n-x_n y_n.
\]
沿\(V_n=x_n^2+y_n^2\)有严格恒等式
\[
\boxed{V_{n+1}=(1/4+y_n^2)V_n}.
\]
之前充分条件只给\(V_0<1/2\)的前向不变小球，统一因子\(V_{n+1}\le(3/4)V_n\)。本轮**真正拓展且给出最大性证明**：

1. 对闭球\(B_*=\{x^2+y^2\le3/4\}\)任何点，有\(V_{n+1}\le V_n\le3/4\)，故前向不变；半径为\(R_*=\sqrt3/2\)。
2. 对每一步\(y_{n+1}=-y_n(x_n+1/2)\)及\(y_n^2\le3/4-x_n^2\)，精确因式分解
\[
\begin{aligned}
\frac12-y_{n+1}^2
&\ge\frac12-(3/4-x_n^2)(x_n+1/2)^2\\
&=\boxed{\frac{(2x_n-1)^2(4(x_n+1)^2+1)}{16}\ge0}.
\end{aligned}
\]
本轮使用独立符号代数验证等号恒等式，未凭有限小数猜测。
3. 所以\(y_{n+1}^2\le1/2\)，从而
\[
\boxed{V_{n+2}\le(3/4)V_{n+1}\le(3/4)V_n}.
\]
从任意初始时刻\(n_0\)有
\[
\boxed{\|(x_{n_0+h},y_{n_0+h})\|_2
\le(3/4)^{\lfloor h/2\rfloor/2}
\|(x_{n_0},y_{n_0})\|_2
\le(4/3)^{1/4}(3/4)^{h/4}\|(x_{n_0},y_{n_0})\|_2}.
\]
这是**通常线性增益型的统一指数稳定**，即使初值恰在闭球边界也成立。
4. 对任何\(R>\sqrt3/2\)，选该更大球边界点\((0,R)\)。下一时刻
\[
V_1=R^2(1/4+R^2)>R^2,
\]
所以任何更大的**以原点为中心的欧氏闭球**都不是前向不变的。注意这一最大性只限于“原点中心欧氏球”类别，未主张最大不变集合不存在更大或非球形形状。

这是**译校自证新增定理，不是作者原印**。严格表述已写回TeX正文，且不需依赖尚未核实的“原PDF物理页”来认定数学推理成立。

## C. 本轮测试与真实CI边界

新增 scripts/test_raffoul_round25_example617_optimal_ball.py，**38个标准库unittest方法定义**，使用Fraction精确格点、闭球能量恒等式、平方和分解、两步/多步收缩、最优半径外的显式逃离、真实强UES常数与TeX源文本锚点。全部注册于严格GitHub Actions的push与PR两处路径以及unittest执行命令。历史第24轮38脚本/971方法定义，本轮+1脚本/38方法定义，所以为**39份数学脚本/1009方法定义**。自动AST盘点门槛也已更新为39/1009。

本轮没有取得**1009/1009真实远端Runner成功日志**，没有全书XeLaTeX成功编译与PDF每页视觉记录。历史“270个不同原编号习题Q2追踪材料”不因复审旧例而重复增长，也不是270题同版英语原页Q1通过。本轮新增真实可核原英文数学页Q1=0，原图Q3未新增，Q5/Q6仍为待验。

## D. Kelley–Peterson第二版严格独立状态

第二本另有books/kelley-peterson-difference-equations-zh/qa/2026-11-22-strict-qa-round25.md及qa/kelley-second-ed-source-provenance.json；官方第二版身份核对，作者错样章/另书错勘误均列拒绝清单。源数学正文仍不可得，Q1可读同版原页0、Q2数学原题0、Q3原图0。现有41个非数学测试定义(15模板、26来源)不混计Raffoul的1009。已追加Kelley专属机器来源审计脚本与Actions警告步骤，不将Q1未知伪装为数学审校完成。

## E. 第26轮断点

**最高优先级：** 取得Raffoul原始PDF文件、校验SHA256/总物理页/ISBN扉页，并在第1、3、6、7章各抽两页与官方印刷页和现有Tex对照；同版确认后才逐项把“源印”归属由pending转为verified。Kelley先真正读取正确第二版样章/作者更正文件（若有用户DjVu重新接入必须先验版次）。数学上继续第6章原例6.17后续边界与各定理；真实CI成功、整书XeLaTeX和PDF逐页Q5必须有运行日志与可视证据。
