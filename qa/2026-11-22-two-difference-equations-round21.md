# 两本差分方程译著第21轮严格质检：数学原例与权威同版资料同步推进

日期：2026-11-22。用户私有GitHub主仓库 jackxiang0329-source/ruoshui_math_tran；沿第20轮最后统一交接SHA a7c418d0770580862cbea270851d1a52eb0a49f9 继续，所有可交付内容均直接推送main，未把临时本地文件当作数学审稿结果。

## 第一册：Raffoul《Difference Equations and Applications》现存中文TeX的Q2深审

**正式修订**：books/raffoul-difference-equations-applications-zh/chapters/chapter-07-part-722.tex。第20轮以后继续核验第7.2.8节辅助周期核。原定理7.2.8将精确系数|a(t)−v(t)|扩大成|a(t)|+|v(t)|。针对原例7.2的a(偶)=0、a(奇)=2，本轮证明：对任何非零二周期辅助v(0)=u、v(1)=w，若uw=1，辅助周期算子分母已失效；若uw≠1，其原印粗略核在偶相位的下界为
\[
\frac{|uw|+2+|w|+k(1+|w|)}{|1-uw|}
\ge\frac{|uw|+2+|w|+k(1+|w|)}{1+|uw|}>1
\]
（任意k≥0）。所以**不是只选错了某个v，而是对任何v原定理的粗略充分条件都不能用于本例**。这是严格全称数学反证；与该方程实际存在唯一周期解不矛盾。

进一步提出并证明**保留准确残差|a-v|+k的独立周期Banach压缩充分定理**，避免过早拆散a-v。对于v_even=1/10、v_odd=2、k=1/10，辅助周期积为1/5，两个相位核商精确是5/8、21/80，均<1，明确证明译校增强版可用。得到较保守充分范围0≤k<1/5；以前第19轮经典零系数Green核充分条件0<k<1/3，实际直接二步动力学给真实阈值0<k≤sqrt(2)−1，三者应严格区分。完整证明见 books/raffoul-difference-equations-applications-zh/qa/2026-11-22-strict-qa-round21.md。

新增scripts/test_raffoul_round21_periodic_auxiliary_sharp.py（42个标准库unittest方法定义），主要是精确Fraction核验任何v的粗界失效、精确残差修补、两相位精确核值、真实周期算子Q的有限样本及源TeX锚点。已接入.github/workflows/raffoul-strict-qa.yml的两处路径过滤和一次数学unittest命令，自动AST盘点门槛由34脚本/787方法升级到**35份数学脚本/829个测试方法定义**。这些数据是**GitHub源码已登记的方法定义数，不是829/829远端Runner实际成功日志**。历史270道不同原编号题有可追踪Q2材料的覆盖数不重复增加；本轮是旧定理/原例的严证加强，而不是新增原编号题。

**不能误标完成：** 本轮没有访问到Raffoul原英文第7.2.8物理488—494页新的可信原页，故没有Q1英文逐页核对或错误原印归属的新结论；Q3原图、全书XeLaTeX及PDF逐页视觉Q5、真正全CI成功日志Q6均未终验。Elsevier官网显示本书首次发行/出版在2024年，本稿历史标记“2025”，可能是出版/印次/版权年的口径差别；应在原同版版权页逐项核对，不无据擅改书目年份。

## 第二册：Kelley—Peterson《Difference Equations: An Introduction with Applications》第二版的作者一手源索引

**首次有效的外部权威来源增量：** 从Elsevier/Academic Press 2nd Edition出版社书目核对作者Walter G. Kelley、Allan C. Peterson与独立书目ISBN 012403330X / 9780124033306，并在本书合作者Allan C. Peterson的美国内布拉斯加大学林肯分校官方个人主页找到对**2001年第二版**的独立书目以及针对该第二版的Errata、important Correction、Additional Exercises and Answers三个索引入口。作者亦提供第二版样章、前言、目录/Chapter 1页面入口。该资源来自作者与出版社本人/机构，不与1991年第一版或Raffoul混淆。

完整可证据追溯的权威URL、内容覆盖及“作者链接已发现≠已实际读到文件数学内容”的边界见 books/kelley-peterson-difference-equations-zh/qa/2026-11-22-official-second-ed-sources-round21.md。官网主索引页面实际打开曾超时，勘误/样章文件本体及其真实页号**尚未读取**；搜索目录文本不能当完整原页数学对校。因此本书新增的是**Q0书目来源定位**，Q1真实可读数学原页仍0页、Q2数学原题0题、Q3原图0张。

新增scripts/test_kelley_second_ed_official_sources.py（12个标准库unittest方法定义）检查同版书目信息、作者/出版社来源URL、ISBN和“不冒充已读勘误”的质量边界，已登记独立.github/workflows/kelley-second-ed-scaffold-qa.yml。以前15项属于ElegantBook模板，此轮共**27项Kelley独立工程/书目方法定义**，**不算数学Q2，也不混算入Raffoul的829项**；没有27/27实际远端Runner日志。同步更新本书README.md、progress.md、quality-check.md；没有编造数学章节或伪造原编号习题。

## 下轮准确断点

1. **Kelley优先**真正取得作者Errata/important Correction/Additional Exercises的文件内容，及已标识为第二版的第一章样稿PDF/HTML；核对每一页图像、公式、页码再开始Q1/Q2数学质检。此前用户曾上传的DjVu如果重新可解码，必须先验扉页版次、目录一致性，不拿1991年第1版代替。
2. **Raffoul**找回第7.2.8及例6.19对应英文原版物理页，确认原书参数量词及原印与现存中文TeX是否完全一致；继续未审的边界数学证明与图示、TeX交叉引用。
3. **共同出版闸门**读取真实GitHub Actions各job步骤日志，实际执行全部回归，进行整书XeLaTeX及PDF每页视觉校验。在成功记录缺失时严格禁止将方法定义数量或静态检查当作Q6全过。

以上改动均已保存为本轮独立交接记录，方便下一次直接续接，不因多轮对话重复录入以前的原题数。


### 第21轮追加：精确残差判据对该原例的最优认证区间

不仅固定选择$u=1/10,w=2$得到$k<1/5$，进一步证明：对任意$0\le k<1/3$，取$u=(1-3k)/8>0$、$w=2$，有$P=2u<1$及
\[
C_{\mathrm{even}}=\frac{2u+3k}{1-2u},
\qquad C_{\mathrm{odd}}=
\frac{u+(1+u)k}{1-2u}.
\]
两核分母减去分子分别等于$(1-3k)/2>0$与$(5+3k^2)/8>0$，所以都严格小于1。反向，若$k\ge1/3$，对任意非零$u,w$（$uw=1$时算子先失效），由$|2-w|+|w|\ge2$知$k|w|+|2-w|+k\ge1$，故偶相位精确残差核商
\[
\frac{|uw|+k|w|+|2-w|+k}{|1-uw|}\ge1.
\]
因此**此类全局Lipschitz＋逐项绝对值辅助周期判据存在合法$v$可认证的充要范围恰为$0\le k<1/3$**，而真实动力学的唯一性临界为$k\le\sqrt2-1$。这属于**判据最优认证阈值**，不等同于方程真实临界。源TeX已补证明，原脚本增补12个精确Fraction方法定义，本轮脚本总数不变、该脚本方法数由30增至**42**，Raffoul全部方法定义由817增至**829**。仍未取得真实829/829 Runner通过日志。
