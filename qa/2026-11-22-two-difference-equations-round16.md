# 两本差分方程第十六轮严格质检：统一交接记录

日期：2026-11-22。私有仓库：jackxiang0329-source/ruoshui_math_tran，main分支。承接第十五轮 SHA 13bdff5c25b4c2a32e431fd4fef4accae27f25af；各图书质量台账独立，不混算数学数量。

## Raffoul《Difference Equations and Applications》（2025）

本轮直接修订了四份正式LaTeX章节/题解：
1. chapters/chapter-06.tex：定理6.1.1改为严谨的**双半径、紧致环带**离散Lyapunov稳定证明；原有条件已足够，不再要求额外先验的不变子水平集。
2. chapters/chapter-06-part-65b.tex：现存原著定理6.5.2的条件**确实不够**，严格反例 \(x(n+1)=(n+1)/(n+2)x(n)\) 同时满足所列六项条件却只按 \(1/n\) 衰减。修正版增设统一正漂移 \(m=\inf_n\lambda_3(n)/\lambda_2(n)^{r/q}>0\) 及 \(0<-\ln(1-m)/\ln a<\delta\)。
3. chapters/chapter-06-qa-solutions-14-19.tex：习题6.18新增 \(P=\operatorname{diag}(2,3)\)，准确 \(A^{\mathsf T}PA=\operatorname{diag}(5/4,5/6)\)、\(V_{n+1}\le5V_n/8\) 的一步证明。
4. chapters/chapter-07-part-722.tex：原著例7.2给出二步映射 \(G=O\circ E\) 的精确标量返回比、严格递减性及临界 \(k_c=\sqrt2-1\)。低于临界零解唯一且全局一致指数稳定（已核对偶/奇两种起始相位）；临界零解GAS但以多项式下界证明非指数；高于临界零解不稳定且恰有两条额外非零二周期解。

上述数学证明详见 books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round16.md；并已更新本书errata.md、progress.md、quality-check.md。

回归测试新建 scripts/test_raffoul_round16_lyapunov_audit.py（30个unittest方法定义）及 scripts/test_raffoul_round16_periodic_example72.py（18个方法定义），二者进入 .github/workflows/raffoul-strict-qa.yml 的push/PR路径及unittest命令。历史534+本轮48=**582个Python方法定义**、总**26份Raffoul数学测试脚本**。这些仅是定义数量，不是582/582实际Runner通过；此前Actions曾出现无实际steps的情况，须以完整日志为凭。旧270道不同原编号习题有可追踪Q2材料，本轮只深化已存在命题和例题，不重复增加编号数。

**证据边界**：本轮仅从已存中文版数学文本开展Q2独立严审；未可靠获取Raffoul第6—7章原英文页面做新增Q1逐页逐式对照。不能未经Q1确认将错误直接归属为原作者原印；旧图Q3、整书ElegantBook XeLaTeX、PDF逐页Q5视觉、全部Q6回归和整书Q1—Q6终验仍未通过。

## Kelley–Peterson《Difference Equations: An Introduction with Applications》（第2版）

当前可访问会话文件及Library检索仍无可可靠逐页解码并确认同版次的原PDF/DjVu正文。现有GitHub项目是ElegantBook工程/封面及既往15个模板结构测试方法定义，不能当作已有数学翻译。故本轮第二本**可信源页Q1=0、原编号数学题Q2=0、原图Q3=0**；Q4仅工程术语准备，Q5/Q6整书终验也未通过。Raffoul的48项数学回归绝不混入。

## 下一轮接续断点

Raffoul优先寻找可核对的英文第6章§6.1/§6.5及第7章§7.2源页并确认定理条件归属，继续严格复核§6.6 Volterra核函数、时变延迟与二周期边界，随后整书TeX复编/PDF视觉终检。Kelley先取得第2版可信可读的原书扉页/目录/正文，再启动真正原文逐式Q1/Q2审校。**所有源码改动仅通过GitHub保存，不生成本地交付文件。**
