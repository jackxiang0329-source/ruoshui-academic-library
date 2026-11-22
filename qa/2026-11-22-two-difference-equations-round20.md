# 两本差分方程翻译工程：第20轮严格数学质检交接

日期：2026-11-22。用户私有GitHub仓库 jackxiang0329-source/ruoshui_math_tran，全部TeX修订、Python数学回归、CI和台账直接保存main分支，不把临时本地文件当交付。上轮基线为第19轮main提交dc65117811959a105a7f23c968f2ab1f85c88ffc。

## A. Raffoul《Difference Equations and Applications》：第20轮正式数学审校

**例6.19，章节 chapters/chapter-06-part-65b.tex：两类真正的不稳定性证明。** 现存中文稿模型x(n+1)=σx(n)+R x(n)^(1/3)+a^(γ1 n)sin x(n)。取a=2、γ1=1、γ2=2、η=1/2、σ=0、R=1/4，则已展示的加权条件两式分别1/12<1与−1≤−1/2，但对0<x<1/16有下一步x_next≥R x^(1/3)>2^(2/3)x，任何小正初值最终都离开此邻域，**不是通常Lyapunov稳定**。更普遍地σ≥0、R>0、a>1、γ1≥0均存在同样的正立方根增长不稳定区。另取R=σ=0，x(n+1)=2^n sin(x(n))，对任意N≥2设置x(N)=1/4并向后逆推x(j)=arcsin(2^(−j)x(j+1))，由arcsin u≤2u得到x(0)≤(1/4)2^[N−N(N−1)/2]→0而未来终值始终1/4；这是**第二组独立的严格轨道构造**。已用独立Python内存计算核查若干N与正初值。数学分类上必须区分Lyapunov稳定S与第6章源定义可允许非线性初值系数C的特殊较弱ES。

**特别重要的来源限定：** 本轮未实际取得例6.19原英文物理456—458页的可信同版完整原文，只审了GitHub现存中文转录的模型与其中展示的**部分**加权限制。故不可以说本轮反例一定符合原书所有未完整转录的额外参数限制，也不能直接认定作者原印结论为假；必须先原页回源确认。此风险已醒目标在正式TeX及本轮报告。

**大压缩定义域，章节 chapters/chapter-07-part-721.tex：** 原转录引理7.2以双侧时间Z的有界空间M为定义域，然而参数变分算子(7.2.26)/(7.2.26*)仅给出t≥0输出。将引理7.3/定理7.2.5的数学有效版本统一限制为非负时间Banach闭球M⁺。再取a=1/4、ψ0=0使原核式(7.2.27)和更强K=1/3≤1同时成立，构造z,w在t≥0全部相同、仅t=−1相差1/4的两条双侧序列；若t<0简单保留历史，则输出距离仍1/4，故双侧保历史的映射无法严格收缩。这是与第19轮原核条件不蕴含K≤1**分开的独立漏洞**。原双侧M转录保留，避免未经英文Q1就无痕修改出处。

**本轮代码：** 新增scripts/test_raffoul_round20_example619_instability.py（32个Python unittest方法定义：有理数加权条件、正立方根增长、正弦反向arcsin轨道等）；新增scripts/test_raffoul_round20_large_contraction_domain.py（24个方法：双侧历史域失败与非负时间M⁺合法映射）。两脚本各自加入 .github/workflows/raffoul-strict-qa.yml 的push过滤、PR过滤、unittest命令；scripts/audit_raffoul_test_inventory.py 的静态登记阈值同步为34个数学脚本、787方法定义。

**准确增量：** 第19轮已实读并核对32脚本、731个unittest方法定义；本轮新增2脚本/56方法定义，所以现在**34脚本/787方法定义**。这只是源码存在和工作流登记，不是787/787远端Runner实际执行通过，无法代表逐题Q2数量。历史“270个不同原编号题已有可追踪Q2材料”保持，例6.19和引理7.3是已存在内容的深化而非新原题录入。原英文源页Q1本轮新增0；完整Q3原图、XeLaTeX、正式PDF逐页Q5、真实成功CI Q6仍无新验收证据。两书出版级Q1—Q6不能标为通过。

Raffoul完整数学报告：books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round20.md。已同步books/raffoul-difference-equations-applications-zh/errata.md、quality-check.md、progress.md。

## B. Kelley–Peterson《Difference Equations: An Introduction with Applications》第2版：独立事实边界

本轮再次用可访问会话和Library按同版书名、Kelley/Peterson、PDF/DjVu检索，没有取到能可靠解码且由扉页与目录证实为原第2版的英文原件。已有GitHub本书main.tex仅是ElegantBook工程骨架、封面、术语/质量进度，无可验证的第二版原书正文；以前15个独立Python定义属于静态工程模板质检，**不是数学Q2**。故本轮该书可信同版源页Q1=0、原数学题Q2=0、原图Q3=0；Q4仅工程/术语，Q5整书原文翻译PDF与Q6正式CI均未通过出版级终审。把Raffoul新增56个方法/反例错误混计入本书是禁止的。文件搜索范围并非所有用户云端目录，未找到≠证明绝不存在。

该书边界已单独更新books/kelley-peterson-difference-equations-zh/quality-check.md，没有伪造章节或数学题。

## C. 第21轮可直接续接的准确断点

1. Raffoul优先恢复原英文物理456—458页例6.19的全部参数量词及指数稳定定义，判断本轮反例是否允许以及需要限制R的符号/衰减项；继续第7章定理7.2.3—7.2.5的大压缩时间域、端点边界、结构公式，对每一条新修订区分Q1原页与Q2独立证明。
2. 查询真正的GitHub Actions实际运行job/步骤日志；当前只能验证源码存在与登记，禁止将测试定义数量当成功率。进一步核对XeLaTeX整书构建、图/公式溢出、PDF全部页面，保留Q1—Q6门槛。
3. Kelley第二版必须先取得可靠可读、扉页及目录同版的PDF/DjVu。确认后从原文第一页开始逐页严格双语校勘及数学证明，不用其它版本顶替。
