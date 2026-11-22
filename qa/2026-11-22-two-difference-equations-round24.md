# 两本差分方程译著第24轮最大量严格数学质检：正式交接

日期2026-11-22。直接连接并原地修改用户私有GitHub仓库jackxiang0329-source/ruoshui_math_tran的main分支，承接第23轮交接提交539e6846809f8ad8084fb2103cd2ec9b65a6fc13。没有在本地制作最终交付文件；正式TeX、回归、CI、勘误和两书质检报告均直接上传GitHub。

## 一、Raffoul《Difference Equations and Applications》：第6章指数稳定性再发现实质逻辑边界

位置：books/raffoul-difference-equations-applications-zh/chapters/chapter-06-part-65a.tex，原著定义6.5.1/定理6.5.1及原例6.18。

### 1. 对所转录Lyapunov条件，证明全称量词下的必要指数关系是p≥q=r

当前转录同时要求（1）固定正系数下λ1‖x‖^p≤V(n,x)≤λ2‖x‖^q；（2）ΔV≤−λ3‖x‖^r+k a^(−δn)；（3）V−V^(r/q)≤γ a^(−δn)，参数a>1,δ>0。在固定含0开邻域D内、所有n和合法x处成立，并且下一步V有定义且非负的解释下，本轮给出**三个分开的必要性证明**：
- p≥q：若p<q，状态x→0使正比λ1/λ2≤‖x‖^(q−p)→0，矛盾。
- r≤q：若r>q，固定小非零x，在0<A≤V(n,x)≤B<1上，V−V^(r/q)具有独立于n的严格正下界，与随n→∞右端γa^(−δn)→0矛盾。
- r≥q：因为V(n+1,f(n,x))≥0，ΔV≥−V≥−λ2‖x‖^q。与负漂移条件合并、先n→∞后x→0，r<q时必需的正比λ3/λ2≤‖x‖^(q−r)不可能。

故**当前全称量词假设能同时成立的必要条件是**
\[
\boxed{p\ge q=r.}
\]
还给r<q精确有理数证书x=1/4、λ3=1/2、λ2=1，取k=1,a=2,δ=1：对于n≥5将错误要求1/8≤1/16+1/32=3/32。这不是直接宣称原著数学结论错误，而是指出当前译稿假设可能有量词缺漏。**未读取原英文物理445—453页**，须先确认作者到底要求全D、沿解、还是时变邻域，以及f是否保持Lyapunov定义域；只有当前全称解释下本推论适用。

### 2. 弱UES的定义与通常一致Lyapunov稳定不可混用

当前书内UES定义允许初值增益C(‖x0‖)与n0无关，但未要求C(ρ)随ρ→0或≤Kρ。构造连续非自治F(n,x)=2^n x/(1+2^n|x|)在偶n，奇n时=0。所有轨道两步归零，取a=2,δ=1,C(ρ)=ρ+2即满足源定义的UES；但n0=2m、x0=2^(−2m)时x(n0+1)=1/2而初值趋0，故不能一致Lyapunov稳定。这反驳定义直接等价，并不声称构造满足原著定理6.5.1全部假设。

### 3. 对原例6.18本身做真正贴近教材的强弱UES对照

直接选择σ=0,R=1/4,a=2,l=4,V=x²，p=q=r=2、λ1=λ2=1、λ3=47/48、α=99/100、δ=12、γ=1。式(6.5.2)—(6.5.6)在当前转录下逐个成立：Young漂移、R²/3=1/48、V−V=0、12>log₂48。故弱UES确有充分证书。

但固定n0=0，取x0=2^(−3m)，则x1=2^(−m−2)，相对放大率2^(2m−2)→∞。所以**不可能**满足通常要求固定K的线性增益型强UES，不应把作者原有较弱UES自动翻译为标准定义。具体证书及全部条件证明见books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round24.md。

### 4. 本轮数学回归与真正全库计数

新增scripts/test_raffoul_round24_weak_ues_and_vacuity.py **66个标准库Fraction/unittest方法定义**，覆盖定义差异、非自治两步归零、有理数参数证书、p<q/r>q/r<q不可能性、原例6.18的强UES反例等。测试曾有“本书较弱定义”与TeX“本书较弱UES定义”不符的**假失败文字锚点**，已严格回读修正。已登记.github/workflows/raffoul-strict-qa.yml的两处路径过滤和执行命令，并把scripts/audit_raffoul_test_inventory.py最低阈值设为38份脚本/971个方法定义。

**本轮确实从GitHub逐份重读全部38份注册脚本、分四批计数：257+182+243+289=971个方法定义**；38份均在CI中三次登记。详细每文件台账见qa/2026-11-22-raffoul-test-inventory-round24.md。**定义数和静态登记≠971/971真实远端GitHub Actions Runner成功，不能虚报Q6**。历史270道不同原编号题已有Q2可追踪材料保持原去重数量，不以重审旧定理重复加题。

## 二、Kelley–Peterson《Difference Equations: An Introduction with Applications》第2版

本轮取得一个具有**PDF真实页面证据**的来源排除结果：亲自打开作者网站 https://www.math.unl.edu/~apeterson1/sample_book.pdf，并在PDF零基第0页截图核验扉页。其真实书名为**Dynamic Equations on Time Scales**、作者为**Martin Bohner和Allan Peterson**、标PRELIMINARY FINAL May 4, 2001；目标书却是**Walter G. Kelley与Allan C. Peterson合著Difference Equations第二版**。所以这个作者站点PDF虽然可打开也**必须拒绝混入**，并列出具体文档标题、作者、年份等可核查证据。此前已排除的同作者另书The Theory of Differential Equations的勘误是另一项独立误导来源。

新的来源审查文档books/kelley-peterson-difference-equations-zh/qa/2026-11-22-strict-qa-round24.md已提交。独立来源测试scripts/test_kelley_second_ed_official_sources.py本轮新增6项错书样章源验证（并修正一条Markdown强调引起的误匹配），该脚本现26项，加原ElegantBook排版结构15项，合计**41个仅工程/书目测试定义**，不是41道数学原题，且无41/41真实Runner成功证据。

官方作者网页sample_kp.html虽可检索同版目录但实际直接打开仍超时，正式Errata、important Correction与Additional Exercises and Answers的附件本体也未取得；用户可访问Library与Google Drive先前均未发现可可靠辨认且解码的第二版PDF/DjVu。故Kelley**Q1可靠第二版数学原页=0、Q2原数学题=0、Q3原图=0**，不伪造正文页/定理/题目。详细阻塞已单独同步该书quality-check.md、progress.md和README.md。

## 三、Q1—Q6剩余验收与第25轮断点

- 两本书均缺真实逐页同版英文原件，无法把新的独立数学命题直接归为源英文作者印刷错误。当前原英文Q1本轮新增0、未完成全书原图Q3、正式XeLaTeX编译及PDF逐页视觉Q5。
- GitHub可见的源码存在、工作流登记和独立精确分数运算不等于远端全部数学unittest真实通过。没有完整对应Runner成功job/steps/logs，Q6仍为未验收。
- 第25轮优先获取Raffoul英文定理6.5.1的全部真实量词与D前向不变性，继续第6章指数稳定性和第7章中性时滞；Kelley优先恢复正确第二版原书或作者实际样章及勘误附件，先确认作者/书名/版次/目录再开始真正Q1/Q2。数学证明、脚本计数和两书来源门槛须继续独立管理。
