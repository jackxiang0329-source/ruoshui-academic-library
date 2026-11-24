# 第三十五批固定源码与外部定理审计

基线 a527b7a61028c2ca9b9de38974f4f21557b91129；固定原 Lean 提交 40e56bab026552e089d7afcfeff08d2defb9c005。直接回读 src/Formalism/GL3MeanSquares/SecondEstimateOfIntervalHypothesis.lean，blob bdea967f4db26bfc2b040f01beeebbed0ff8909c，核对 IntervalHyp、UptoHyp、ExistsSplitGoodPrimePair 的真实类型。未定位原 Lean 下游实现，不称逐语义认证。

外部文献：J. Thorner and A. Zaman, A unified and improved Chebotarev density theorem, Algebra & Number Theory 13 (2019), no.5, 1039–1071, https://doi.org/10.2140/ant.2019.13.1039 。出版PDF https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf 。已核对原刊第1042页定理1.4及例外零定义、第1051页定理3.1与3.2、第1052页定理3.3文本。引用最终定理1.4而不是以固定模数有理 PNT 代替；第3.3允许平凡 Hecke 特征，修正第129章。所有素理想到射线互素理想的差≤log B/log2。独立给出误差吸收及短区间推导；未独立重证文献的无对数密度、推斥、平滑计数。

第136—138章为第34、37、117—125章在实际六扭转族、固定 K≥1 的加强证明。共同截断改为 x^(400K)，候选模数大素因子必须大于该截断；不能省略 K 固定的前提。均方对全候选集，非任意子集归一。第137章仍为 Dirichlet 字符，不混同数域 Hecke 族。原重构PDF未重读，未进行独立 kernel replay 或 PDF 编译。全局证明仍未完成。
