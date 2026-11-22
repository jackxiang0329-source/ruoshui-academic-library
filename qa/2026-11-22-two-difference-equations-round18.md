# 两本差分方程译著：第十八轮严格质检统一交接

日期：2026-11-22。GitHub私有仓库：jackxiang0329-source/ruoshui_math_tran。主分支main直接更新（未创建本地交付稿）。承接第十七轮交接SHA 61d63f66b353ae5daab5269512b473ce301373cb。全部数学证据以可访问的已入库TeX为本轮审查对象，未伪造原英文新页面。

## 一、Raffoul《Difference Equations and Applications》（2025）

**已修订正式TeX：**
- books/raffoul-difference-equations-applications-zh/chapters/chapter-06-part-66.tex。对推论6.3/6.4完善任意初始时刻n0及已有历史φ的稳定性证明：从(6.6.5)/(6.6.7)保证每个列尾核和C_j有限，取Kλ(n0)=1+λΣ_{j<n0}C_j；一阶泛函推出sup|x(n)|≤Kλ(n0)‖φ‖及Σ|x(n)|≤Kλ(n0)‖φ‖/α；二次泛函推出sup|x(n)|≤√Kλ(n0)‖φ‖、Σx(n)²≤Kλ(n0)‖φ‖²/α。不把依赖n0的稳定常数冒作一致稳定。
- books/raffoul-difference-equations-applications-zh/chapters/chapter-07-part-723.tex。对原中性方程(7.2.47)的非线性q(t,x,x_delay)，补出明确证明的译校新定理(7.2.48*)：局部Lipschitz L/E和有界整数时滞下，修正压缩核同时包括L、E与时滞交换误差2|c|。在严格的自映射半径和辅助积有界条件下推出局部S，有辅助积衰减再推出局部AS。以交替1/2时滞与q(t,x,y)=.01tanh(x)tanh(y)构造非线性例：核上界23/50<1/2；直接三步历史范数H_{t+3}≤21H_t/100，严格获得任意初始相位的全局一致指数稳定。

完整证明及全部证据限定详见 books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round18.md；亦已更新本书errata.md、quality-check.md、progress.md。

**数学测试新录入：** scripts/test_raffoul_round18_volterra_history.py有22个标准库unittest方法定义（Fraction精确历史核、任意n0初始历史及泛函求和）；scripts/test_raffoul_round18_nonlinear_neutral.py有20个方法定义（tanh非线性、严格核系数、奇偶时滞、全局三步收缩与TeX源码一致性），两者均加入.github/workflows/raffoul-strict-qa.yml的push/PR触发及执行命令。

**当前累计：** 第十七轮640个方法定义＋本轮42个＝**682个Python测试方法定义、30份Raffoul数学测试脚本**。它们是代码存在数量，不是682/682已在真实GitHub Runner执行通过。独立内存演算核验了10组Volterra历史和16组非线性初始历史（各65步），无违反正式不等式；这不等于全称数学证明或出版终验。

历史270道不同原编号题有可追踪Q2材料，本轮只深化旧推论/模型，不新增不同原题编号。**本轮没有新增真实英文Q1原书物理页对照；Q3原图、全书XeLaTeX/最终PDF逐页视觉Q5、完整成功CI Q6均未验收**。Q1—Q6整书出版终验仍未通过。

## 二、Kelley–Peterson《Difference Equations: An Introduction with Applications》（第2版）

再次针对准确书名和DjVu/PDF检索用户可访问文件Library/会话与已连接Google Drive，没有取得能够可靠解码、验证扉页/目录与同一第二版的原书正文。检索可能受跨云端目录范围限制，因此只说“本次未找到可用证据”，不作绝对不存在的断言。GitHub本书仍为ElegantBook中文排版骨架、封面、进度与质量台账，先前15个Python标准库模板测试方法定义不能计为任何原版数学Q2核验。

因此Kelley本轮可信**Q1原书逐页0页、Q2原数学题0道、Q3原图0张**，整书Q4—Q6亦未完成。Raffoul的42项新增数学方法定义和全部数学修订**不计入第二本**。

## 三、第十九轮接续

优先核对Raffoul第6.6节、7.2.3节对应英文源页中的量词/假设，然后继续第7章大压缩自映射边界、周期系统非双曲条件和全稿交叉引用；Kelley须取得真正可读取且核实版次的用户原始PDF/DjVu，先验扉页目录再开始Q1/Q2逐页逐式审校。
