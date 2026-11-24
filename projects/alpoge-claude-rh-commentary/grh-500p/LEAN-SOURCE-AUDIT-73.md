# 第九十一批固定源码审计：Mellin 正则化、导数矩及 TopG 九组连接

基线 523fccccc1209fcb6c00bf9c1ba562bca26655f5（第572章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。A = src/Development/AutomorphicArithmetic/；L = A/DedekindLFunctions/LandauTheorems/；P = A/PrimitiveCosets/；C = A/CharacterBoxes/。实际读取以下声明或关键证明片段，非独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| L/MellinRamp.lean | f0a83b2bfc171061bfd86c2e00a0a5b963a3122e | ramp Mellin 变换 |
| L/mellinGchiOfNeOne.lean | 675a25d278977948c8327f0e1e2e31fb3a990a7d | 绝对积分交换、非主字符 |
| L/mellinGchiModOne.lean | 11776c96437e9a4e53fbc3ff06c5e2e8e3c640bc | 模1修正项及对数积分 |
| L/poleData.lean | 1f7fdc4409d2f1185700764c51d5c17a907d76e1 | dslope、zeta 正则化 |
| L/CharFamilyLFunctionNeZeroOfOneLeRe.lean | e3aaad883b956e2d45c50bdf6d58367d6f9ef109 | mathlib 实部1非消失输入 |
| L/IteratedDerivLaplace.lean | c1c05ec801b258064f1e14fb9d7e624eb7345382 | 局部可积支配、逐阶微分 |
| L/LandauCoeff.lean | dc8287f2dbe7c767dcb77893eaf53d07092ed1f3 | 导数矩恒等式 |
| P/GChiEq.lean | d7abdea8d4ea78d5f4144e8781ab33dc1760069c | ramp 与修正项识别 |
| P/GzEq.lean | ee8161fad71e4610eef5f9a362ec6fbee4a57e01 | 三种 Gz 定义识别 |
| P/LevelFamily.lean | d08c25d0cb674297482bec9a235401c14bfb22fa | KEPT 子类型、正权及无零等价 |
| P/CoreGm.lean | 3ba7a590e84c5993882ea6c5dcf9fdbed5f07d4d | CErr 与最终指数吸收 |
| P/WindowInequalityOfArtinInputs.lean | c349e34925ac26b8bc76bd36e9b91562f86d6b8d | 统一阈值、同一主机 |
| P/LevelGmLeOnFamilyScales.lean | de994949e6fd2d7238cfcb1c19d361ccdfe904fc | ChainTied 到 CoreAtH |
| C/DivinNOfHypV.lean | 5321920359316653b7627951429a6d7555c311b0 | vvRecord、DIVinN 预算 |
| C/DesWin.lean | 94820ef32775f43f41c61da2b892a121d0549b86 | 九组 Closed 与同一设计 |
| C/ShapeWin.lean | 884e55f808de32034259a8bb2d74043e2e933430 | TopShape 组装 |
| A/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopShape.lean | 3f791ca182db235c4a8ff582d3f038019320d5cd | TopShapeAlt 实际组装 |

573：ramp 精确积分与绝对可积交换，零指标单列。
574：非主字符 Euler 对数导数及线性修正，实部1非消失独立保留。
575：模1主字符的对数修正、Laurent 展开及差商消去；zeta 的 Lean 总定义值与真实极点区分。
576：一般 dslope 延拓及非零点主部，实部1实际 mathlib 调用；未读 mathlib 底层公理依赖。
577：局部统一支配与 Laplace 逐阶微分；Gchi 二次增长的独立纸面粗界。
578：Level 与 CharFamily 的正权及 KEPT 精确识别。
579：CoreAtH 条件下指数吸收、统一阈值及同一主机的 EAtH。
580：VVle 非负级数及除性预算，topDesWin 九组 Closed 条件，TopShape 与 TopShapeAlt 区分；固定 Cabs=2,C0=3,eD=2,eL=0。

错误大小写路径 landauCoeff.lean 返回404，已改读 LandauCoeff.lean，不计失败路径。下一批重点审 ch_core、ch_top、charsA、gmA_eq、sigA_le、closed_linkDIVt_of_closed_bridge_kernel、wire_sel_alt、link_gl、link_brest_alt、closed_linkIRR_of_join_count、designExists_of_tuSize_aux4n_litThin，以及 Closed.and 的统一量词和 J.linkMu_of_linkDIV。此前 fieldChi、shortNorm/smallOne、Abs.coord_count、PNTFinal、Siegel 下界、meanSq_abs 等仍保留。第211章等秩反例完整传递常量隔离未完成。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
