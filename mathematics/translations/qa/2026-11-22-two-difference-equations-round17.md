# 两本差分方程译稿：第十七轮严格数学质检统一交接

日期：2026-11-22。实际修改均提交到用户私有GitHub仓库 jackxiang0329-source/ruoshui_math_tran 的main分支；无需本地交付文件。承接第十六轮最新提交`aa49aa375b8a4ac05cdcd9d81995e36b66cf32ee`，本轮未重复旧题录入。

## 一、Raffoul《Difference Equations and Applications》（2025）

**正式改动1**：`books/raffoul-difference-equations-applications-zh/chapters/chapter-06-part-66.tex`。旧正文笼统称$l^2$充分条件比$l^1$更严格；本轮用两组有限支撑有理数Volterra核严格证明两组**充分判据不相互包含**：例A $a_0=1/2,a_1=0,a_{n\ge2}=1/2$、$b(1,0)=3/5$，$l^2$判据取$\lambda=3/5,\alpha=3/10$全部成立，而$l^1$判据对任何$\lambda\ge1$在$n=0$失败；例B $a_n=1/10$、$b(10,j)=2/5$（$0\le j<10$），$l^1$判据取$\lambda=1,\alpha=2/5$成立，而$l^2$由$n=10$强迫$\lambda\ge41/10$，导致$n=0$第一条件至少超出$13/20$。并严格说明**稳定性质本身**仍有$l^1\subset l^2$，不要混淆“性质”和“判据”。

**正式改动2**：`books/raffoul-difference-equations-applications-zh/chapters/chapter-07-part-723.tex`。前轮已有时变延迟交换误差$J(t)=c(t)[x(t+1-g(t))-x(t+1-g(t+1))]$，本轮进一步证明**任意有界整数变时滞中性系统的可核验压缩充分定理**：在原旧核中增加$2|c(r)|$并令全核$\le\alpha<1$，可通过修正参数变分算子Banach不动点证明等有界及稳定，附加基础乘积衰减可证明AS。该定理明确标为**译校者独立新证明**，不是原著定理的原印内容。对$g(t)=1$（偶数）、$2$（奇数），$a=1/10,b=0,c=1/20,v=1/4$，核界精确为$13/30<1/2$；还直接证明历史最大范数$H_{t+3}\le H_t/5$，因此零解全局一致指数稳定。若删去时变修正$J$，取指定初始历史后，第一步旧公式与原递推精确差$1/20$。

**源代码和审校台账**：新建 scripts/test_raffoul_round17_volterra_criteria.py（30个unittest方法定义）、scripts/test_raffoul_round17_variable_delay.py（28个方法定义）；两者均在 .github/workflows/raffoul-strict-qa.yml 的push/PR触发路径及标准库测试命令中。主报告：books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round17.md；同步更新本书errata.md、quality-check.md、progress.md。

**准确统计**：第十六轮582+本轮58=**640个Raffoul Python unittest方法定义、28份数学测试脚本**，绝不等同于640/640实际GitHub Runner全过；历史270个不同编号题的Q2材料覆盖不重复加数。两份正式TeX的花括号、TeX环境配对、Python方法定义数和CI三处引用已从GitHub回读静态核查，未取得整个GitHub Actions完整成功日志或整书XeLaTeX/完整PDF视觉验收。

**来源门槛**：本轮只从已存中文TeX独立进行Q2数学二审，没有获得对应英文原PDF新页；不能未经Q1源页核对将结论缺陷判为作者原书原印错误。Q1新增英文源页0；Q3/Q5/Q6整书最终验收未通过，六维Q1—Q6总体尚未出版级完成。

## 二、Kelley–Peterson《Difference Equations: An Introduction with Applications》（第2版）

再次查看了本书GitHub主稿、封面、15项模板测试、独立Actions和质量台账；本书目前仍为缺原件的ElegantBook工程骨架，**没有可可靠校对的第二版译稿正文**。连通Google Drive的Kelley、Peterson、差分方程等检索未返回同版原书；Library的DjVu类型遍历虽未返回匹配，但跨挂载Drive递归目录存在限制，不能宣称彻底排除云端所有原始文件。

因此本轮可证据支持的**Kelley第二版Q1原源页=0、Q2原数学题=0、Q3原图=0**。已有15项只是工程模板测试定义，不能当成原书公式/翻译质检，也不把Raffoul新增58项合并入第二本。

## 三、下轮断点

Raffoul从第6.6节推论6.3/6.4原英文源页核对开始，继续第7章时变延迟的方程索引及其余定义、例题的严格审校，并争取全书真正XeLaTeX编译、PDF视觉及CI日志证据。Kelley需要同一第二版可读取PDF/DjVu原页及扉页版次确认后才可进行有来源的逐式翻译审核。
