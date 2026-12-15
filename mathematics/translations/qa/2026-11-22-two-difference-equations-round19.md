# 两本差分方程译著第十九轮：严格数学质检统一交接

日期：2026-11-22。私有Github仓库：jackxiang0329-source/ruoshui_math_tran，分支main；前一轮交接提交98fea29ccc7c60a40547499b26a9f26e3ae84b8f。本轮按原计划，先实际逐份核对全部Raffoul数学测试脚本，再继续第7章大压缩与周期边界的独立严证。所有改动通过GitHub原地保存，不制作本地交付文件。

## 一、Raffoul《Difference Equations and Applications》（2025）

**正式译稿修订①**：books/raffoul-difference-equations-applications-zh/chapters/chapter-07-part-721.tex。
原引理7.3已转录的条件(7.2.27)仅给出积分算子保持函数闭球，但**不能保证大压缩**。这轮将以前只有“需要再假设绝对核和K≤1”的提示升级为两个真正分开的反例，且完全满足(7.2.27)：
- 令a(t)=3/5，固定初值ψ0=0，H(u)=u-u³，核绝对和K=Σ_{j≥1}(3/5)^j=3/2。对数学上代数正确的修正算子B取z(s)=(-1)^s/3（s≥1）、z(s)=0（s≤0）、w=0，严格得‖Bz−Bw‖∞=(4/3)‖z−w‖∞=4/9（原输入距离1/3），且t=4时已严格扩张。
- 对原印的另一算子B_src本身，取同一系数，但p(s)=1/3（s≥1）、p(s)=0（s≤0），q=0，直接得到‖B_src p−B_src q‖∞=4/9=(4/3)‖p−q‖∞。因此原印与代数修正版的条件漏洞**分别**得到严格反例，而非借一个算子的行为冒充另一个的失效。
- 已有的新增统一K≤1条件是足以恢复大压缩的**一组充分条件**；并未宣称其是必要条件。

**正式译稿修订②**：books/raffoul-difference-equations-applications-zh/chapters/chapter-07-part-722.tex。
原著定理7.2.7的非零a(t)条件源于除法型积分因子，**不是经典周期Green算子本身的数学必要条件**。对任意可为零的T周期a，只用前向迭代得到x(t)=A x(t−T)+Σ f_r∏a；A=∏_{s=0}^{T−1}a_s≠1即可定义同样的经典周期算子。分子N(t)满足N(t+1)=a(t)N(t)+(1−A)f(t,x(t))，因此证明了不动点与原方程的反向等价；照旧用统一Lipschitz压缩常数小于1即可得到唯一周期解，不需要a(t)逐点非零。

验证用T=2、a(偶)=0、a(奇)=2、f(t,x)=x/5+1：周期积A=0，两相位Green核上界1和3，故压缩常数3/5<1，唯一**非零**二周期解精确为偶时40/7、奇时15/7。进一步将原著例7.2 f=kx/(1+x²)的全局Lipschitz界k代入，说明经典周期方法实际上在0<k<1/3时可用，不能把“原著带非零假设的定理无法引用”错称为“整个经典方法不可能适用”。这不改变之前证明的精确唯一性阈值k≤√2−1。

详细证明、归属限制及符号见 books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round19.md，已同步本书errata.md、quality-check.md、progress.md。

**实际全量回读统计：** GitHub原工作流列出的先前30份Raffoul数学测试脚本已分别读取，统计出682个方法定义，确认第十八轮台账并无算术遗漏；新建 scripts/test_raffoul_round19_large_contraction_counterexample.py（25个方法定义）与 scripts/test_raffoul_round19_periodic_zero_coefficients.py（24个定义）。累计**32份已登记数学测试脚本、731个Python unittest方法定义**。新增 scripts/audit_raffoul_test_inventory.py，利用AST静态语法解析、重复定义检测与工作流三处登记核对，把台账验证变成未来每次推送的自动关口。详表：qa/2026-11-22-raffoul-test-inventory-round19.md。工作流.github/workflows/raffoul-strict-qa.yml已包含32份脚本和该前置关口；已对正式TeX花括号/环境、脚本定义与工作流路径做GitHub回读静态检查。

**不可越级声称的进度：** 731是方法定义的源码数量，不是731/731远端Runner实际成功。此轮没有新获取/打开Raffoul英文原版物理479—494页进行新的逐式Q1复核；完整原图Q3、整书XeLaTeX、PDF逐页视觉Q5与所有CI日志Q6仍未验收。以前“270道不同原编号题具Q2可追踪材料”的统计保持原值，不把本轮旧引理与旧例题的再次审查重复计题。两书整体Q1—Q6出版级终验未通过。

## 二、Kelley–Peterson《Difference Equations: An Introduction with Applications》（第二版）

此前可访问用户文件、Library与连通Google Drive的多轮准确书名/作者检索均未取得可可靠逐页解码且能用扉页目录证实同一第2版的原始PDF/DjVu。当前没有新上传的可核验同版原件，GitHub本书只有ElegantBook结构、矢量封面和术语/质检工程，**没有可信可逐页比对的第二版正文译文**。已有独立15个模板unittest方法定义仅用于静态工程结构，不算数学原著Q2，不进入Raffoul的731项。

本书本轮依然只可确认**原源页Q1=0、原数学题Q2=0、原图Q3=0**；Q4只是术语骨架，Q5和完整Q6没有终验。不能用另一版或其它差分方程书代填数学正文。虽然本轮仍未恢复原件，但其质检台账已独立追加本轮准确阻塞原因及两书分账。

## 三、下轮接续

先核查本轮新增AST盘点/731项严格测试的真实GitHub Actions步骤及日志，修复实际运行错误；继续Raffoul第7章其它大压缩及边界周期的数学证明、全书TeX引用与公式符号。若取得Raffoul英文同版原件，则优先逐页核第7章原式7.2.26—7.2.38；若恢复Kelley第二版可靠可读原件，则先确认扉页目录版次并开始逐页Q1/Q2，不能跳过来源验证。
