# 两本最新差分方程中文译稿：第25轮最大量严格质检与Github交接

日期2026-11-22；用户私有GitHub仓库 jackxiang0329-source/ruoshui_math_tran 的main。接续第24轮最终提交c1f89dd17c48097bbe07a4e40fc016591157fa0e；本轮所有正式TeX、测试、两个独立来源清单、源身份审计脚本、GitHub Actions和报告都直接提交到GitHub，没有将临时本地文件当最终交付。

## 重大新发现：Raffoul来源真实性P0，先阻止未经核页的错误归属

本轮直接查证Elsevier/Academic Press本书正式ISBN 9780443314926，官方页数**338页**，ScienceDirect目录第1章印刷1–25、第3章83–136、第4章137–164、第5章165–233、第6章235–284、Appendix A309–317、Index321–324。官方书目2024年首发及2025年版权可同时成立。

而当前仓库README曾多次声称已翻译至“原PDF物理第544页”，第6章TeX开篇391–399、第6.5节445–453、第7章开篇471–479、§7.2.3第495–505。这些**物理页序号**与官方**印刷页数**不同，可能是重新分页的同版PDF，也可能源文与现有映射发生问题，不能仅由544>338断言作者或来源错误。但在**尚未取得原文件、SHA256、PDF真正物理总页数、扉页ISBN及印刷页到物理页的双向映射**前，必须将所有历史“原PDF物理页”标为**legacy_unmapped**；历史“已读到第544页”不是当前可审计的Q1原英文逐页数学一致性证据。原作者“原印错误”归属设为source-attribution-pending；此前已独立证明的数学公式、反例仍作为Q2保留。

相关直接GitHub交付：
- qa/2026-11-22-raffoul-source-identity-round25.md —— 官方ISBN/章节印刷页/8处源码历史物理页标签完整对照及误判边界；
- qa/raffoul-source-provenance.json —— 出版社身份、未获原PDF指纹与Q1状态的机器可审台账；
- scripts/audit_raffoul_source_provenance.py —— 在GitHub Actions中显示醒目Q0/Q1“SOURCE_Q1_UNVERIFIED”警告；若未来有人未提供真实源文件SHA256、首页/版权/ISBN/逐页映射就切换为已验证，脚本硬性报错；
- README.md、quality-check.md、progress.md、errata.md —— 已添加显式源页溯源P0风险声明，保留旧数学稿，不擅自删除已有习题或宣称全部源版不可信。

**出版社依据：**
- https://www.inspectioncopy.elsevier.com/book/details/9780443314926 （338页）；
- https://www.sciencedirect.com/book/monograph/9780443314926/difference-equations-and-applications （ISBN、印刷章/索引页码、2025版权信息）。

## Raffoul数学Q2：例6.17新增最大不变欧氏闭球与真正强UES

正式LaTeX新增完整带证明译校增强定理：
\[
x_{n+1}=-x_n/2+y_n^2,\qquad y_{n+1}=-y_n/2-x_ny_n,\quad V_n=x_n^2+y_n^2.
\]
由精确恒等式
\[
V_{n+1}=(1/4+y_n^2)V_n,
\]
可见**闭球x²+y²≤3/4前向不变**。核心符号平方和证书
\[
\boxed{\frac12-(\frac34-x^2)(x+\frac12)^2
=\frac{(2x-1)^2(4(x+1)^2+1)}{16}\ge0}
\]
迫使所有该球内一步后的\(y^2\le1/2\)，故
\[
\boxed{V_{n+2}\le\frac34V_n,\qquad
\|z_{n_0+h}\|_2
\le(3/4)^{\lfloor h/2\rfloor/2}\|z_{n_0}\|_2}.
\]
按每步通常强UES可取固定常数K=(4/3)^{1/4}、ρ=(3/4)^{1/4}。当R>sqrt3/2时，边界初值(0,R)一步给V1=R²(1/4+R²)>R²，立即离开半径R的球。因此**sqrt3/2为全部原点中心前向不变欧氏闭球的最大半径**，比旧充分范围V0<1/2更强。本轮关键平方和多项式已独立符号化简确证，随后用有理数短程轨道与浮点长期轨道交叉检验；这是**译校独立数学Q2加强，非原作者印误判断**。

正式源文件：books/raffoul-difference-equations-applications-zh/chapters/chapter-06-part-65a.tex；
完整证明：books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round25.md。

## 数学回归：39份/1009个定义，另发现并修复潜在CI超时

新增scripts/test_raffoul_round25_example617_optimal_ball.py **38个unittest方法定义**，涵盖能量精确等式、SOS非负恒等式、最优不变半径反例、所有起始时间的两步一致指数收缩、源TeX数学锚点。初始版本在20与30步二次非线性轨道上错误使用完整Fraction，真实尝试时发现分子分母快速平方膨胀导致程序超时；本轮已**主动修复**：只对短步数学等式用精确Fraction，对60步长期烟雾回归采用float和明确容差，保持正式证明以精确符号为准。更正后代表性格点中145条有理数初始状态的4步严格检验及60步浮点轨道检查已独立执行并通过。

原第24轮38份/971定义加本轮1份/38定义，数学源码累计**39份测试脚本/1009个unittest方法定义**，严格Actions的push和PR路径、unittest命令已各登记一次；scripts/audit_raffoul_test_inventory.py最低盘点门槛同步为39/1009。全库每文件清单见qa/2026-11-22-raffoul-test-inventory-round25.md。**定义数并非1009/1009在真实远端Runner通过**；新增2个源身份审计脚本与数学unittest严格分账，不计入1009。

历史270个不同编号题是已有Q2追踪材料的去重数据，不是270道同版原英文Q1已独立核验的题。本轮新增真正可读原英语数学Q1页=0，原图Q3、整书XeLaTeX与PDF逐页视觉Q5、真实完整GitHub Runner Q6仍未出版级验收。

## Kelley–Peterson第二版：另立书目和错书样章阻断闸门

出版方Elsevier/Academic Press《Difference Equations: An Introduction with Applications》，作者Walter G. Kelley与Allan C. Peterson，第二版；作者本人大学主页索引列同书2001年第二版、官方勘误/重要更正/新增习题入口。但实际作者页面HTML一直超时，正确第二版的原数学章PDF/勘误附件本体还未成功打开；上一轮实际读到的sample_book.pdf确属**Bohner/Peterson另一书Dynamic Equations on Time Scales**，同作者另书The Theory of Differential Equations的2016年勘误也拒绝导入。

本轮新建books/kelley-peterson-difference-equations-zh/qa/2026-11-22-strict-qa-round25.md及qa/kelley-second-ed-source-provenance.json，新增scripts/audit_kelley_second_ed_source_provenance.py并将其接入第二本独立.github/workflows/kelley-second-ed-scaffold-qa.yml，让“数学源原页不可读”和“另书污染”在CI有醒目警告。15个ElegantBook结构加26个作者/出版社真实性检查合计**41项非数学方法定义**，本轮不增加任何数学定义，不能混入Raffoul的1009。Kelley真实第二版数学Q1=0原页、Q2=0原题、Q3=0原图不变；无41/41真实Runner成功、原书译稿XeLaTeX/PDF最终验收。

## 第26轮准确断点

1. **P0**取得用户的Raffoul原始PDF，记录文件SHA256/总物理页，核对扉页作者ISBN与版权、各章标题及官方印刷→物理→TeX映射，再决定之前Q1源页面对照能否被独立认证。
2. **Kelley Q0/Q1**必须实际取得正确书名、正确第二版的作者样章/勘误及原书PDF/DjVu；没有数学源页之前只做来源准入，不擅自填充虚假原题。
3. **Q2**继续定理6.5.1不同量词及例6.17后续最优边界，强化精确数学证明而非靠测试方法数量。
4. **Q5/Q6**从真实GitHub Actions job/steps/logs核验两套工作流，整书XeLaTeX编译与PDF每页视觉核查；目前没有真实日志，禁止标“全部测试通过”“出版级Q1—Q6全部合格”。
