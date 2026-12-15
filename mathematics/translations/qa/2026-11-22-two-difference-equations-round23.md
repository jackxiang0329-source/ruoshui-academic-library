# 两本最新中文译著差分方程：第23轮严格数学质检统一交接

日期2026-11-22；私有仓库 jackxiang0329-source/ruoshui_math_tran，main分支，前一轮最终GitHub提交73c53f8b4a7b2a06273f18a9246ecf52cc76c517。用户要求继续最大量严格质检、所有修改直接推送GitHub、不把本地文件当最终交付。本轮如实区分新的数学Q2证明、同版英文源页Q1、原图Q3、排版Q5与远端执行Q6。

## 第一册 Raffoul《Difference Equations and Applications》：§7.2.3数学核心新增

前几轮已发现原书转录的任意变时滞中性方程中，直接将常时滞求和分部公式用于时变g(t)会漏掉交换项
\[
J(r)=c(r)[x(r+1-g(r))-x(r+1-g(r+1))].
\]
第23轮进一步证明该项只在真正的时滞切换位置可能非零。定义\(\chi(r)=1_{\{g(r+1)\ne g(r)\}}\)，严格有
\[
|J_z(r)-J_w(r)|\le2|c(r)|\chi(r)\|z-w\|_\infty.
\]
因此在有限历史半轴空间中，已证明的变时滞固定点判据式(7.2.41*)可以把粗糙的\(2|c|\)替换为\(2|c|\chi\)，得到独立译校式(7.2.41**)，保留等有界、稳定与辅助积趋零时渐近稳定性，也给出非线性局部Lipschitz模型的相应修订。

**真正有区分度的线性实例**：a=v=1/10,b=0,c=6/25，g(t)=1在t≤10、g(t)=2在t≥11，只有r=10切换一次。旧核t=2已为1257/1250>1，长期极限76/75>1，无法提供统一\(\alpha<1\)；新切换核全时刻≤24/25<1。另由原递推直接令H_t=max_{t−2≤j≤t}|x(j)|，严格得
\[
H_{t+3}\le\frac{29}{50}H_t
\]
从而**全局一致指数稳定**，不是只依靠辅助固定点法。

**真正有区分度的非线性实例**：同系数、同一次切换，但增加
\(q(t,x,y)=10^{-3}\tanh(x)\tanh(y)\)，满足q(0,0)=0、L=E=10^-3全局Lipschitz。新非线性切换核≤433/450<1、旧粗核极限457/450>1。对原非线性方程独立证明
\[
H_{t+3}\le\frac{581}{1000}H_t,
\]
因此也**全局一致指数稳定**。数学推导和各项有理数均在当前独立Python Fraction/实轨道上复核，两个实例均已直接写回正式章节 chapters/chapter-07-part-723.tex。

**代码与真实台账**：新增 scripts/test_raffoul_round23_switch_sensitive_neutral.py，最终48个unittest方法定义（32线性指标/核/窗口，16非线性Lipschitz/核/轨道）。工作流.github/workflows/raffoul-strict-qa.yml已在push过滤、PR过滤、unittest命令各登记一次，scripts/audit_raffoul_test_inventory.py最低阈值变更为37份脚本/905个方法定义。第22轮已实际逐份读回36份/857定义，本轮新脚本已回读48定义，合计**37份脚本/905个已登记数学方法定义**。仓库级完整明细见qa/2026-11-22-raffoul-test-inventory-round23.md，本书详细证明见books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round23.md。

这**不是905项在远端GitHub Runner全部执行成功**；不能将独立数值复算、源代码可读取、工作流登记或AST门槛误标Q6。既有270道不同原编号Q2追踪材料不因重新审旧定理而重复计数。此轮未取得原书同版英文物理495—505页新Q1对照，原图Q3、整书XeLaTeX及PDF逐页视觉Q5和完整Runner Q6仍待出版终验。

## 第二册 Kelley—Peterson《Difference Equations: An Introduction with Applications》第2版

本轮重新以准确书名、作者、中文“差分方程”在用户对话/Library及已连接Google Drive检索原件。未找到可确认第二版数学正文并解码的PDF/DjVu；Drive宽泛“Difference Equations”结果是**其它书名的PDF**，不能当源原件。按权威网页再次确认Elsevier该书2nd Edition（2000-05-05）；Google Books实体书目2001及ISBN 012403330X/9780124033306；作者Allan Peterson大学主页与sample_kp.html公开搜索索引明确指向同书第二版、书目录及Errata、important Correction、Additional Exercises and Answers，但**网页直接打开超时，未得到其原样章PDF或勘误附件内容/精确链接**。不能把相同作者另一书The Theory of Differential Equations的2016年勘误内容导入这本Difference Equations。

本轮新的来源真实性报告已直接保存books/kelley-peterson-difference-equations-zh/qa/2026-11-22-strict-qa-round23.md，并同步本书quality-check.md和progress.md。Kelley现有35个Python测试方法定义都是15个ElegantBook结构和20个权威书目/错书排除工程质检，**不是数学原题**，不混入Raffoul的905。Kelley真实同版数学Q1原页0、Q2原题0、Q3原图0；Q5、Q6仍没有真实通过证据。外部及用户文件搜索局限于当前可访问范围，不能断言不存在于别的云盘或用户设备。

## 第24轮可继续的具体断点

优先获取正确同版Kelley样章、作者更正或用户DjVu原件真实文件，先看扉页/目录和数学原页再计Q1/Q2；Raffoul继续第7章时变中性核边界与其它定理，取得对应英文原版原页后再判明错误归属。必要的真实Actions job/steps/logs及整书XeLaTeX编译、PDF每页视觉检查须实做实记；没有日志不准写“905/905已通过”或“出版级Q1—Q6全通过”。
