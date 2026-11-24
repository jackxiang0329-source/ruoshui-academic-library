# 第九十批固定源码审计：零点检测、对偶计数及 Landau 窗口核

基线 eaa2e92d4bb09120ea3c63972f1bc7959cf9a287（第564章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。J = src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/；L = src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/。实际读取下列声明或关键证明片段，非独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| J/CountZMoll.lean | 695887c563f93af1e9b005e4eb49336710efa378 | 有限 Möbius 卷积与平方系数 |
| J/CountZDetect.lean | 2ffebebe6a5054dbdf724750e312d1199a497802 | 截断、零点检测及二进块 |
| J/CountZDual.lean | d48f134703bca4d6d18eae55220aef0077972906 | Gram 行和对偶 |
| J/CountZPair.lean | b63ed7d2bf0182fc97e7224e2fc8d432b9c1d20b | 不同本原字符、周期和 |
| J/CountZTwist.lean | a4a026dcec6190158e35f297b9d92465f2c4b5cc | 部分求和、复幂权 |
| J/CountZBlock.lean | 35d9ee9d0b4bd41289b802707d9f32f139383ede | Gram 非对角界、检测块计数 |
| J/CountZNum.lean | 5b0665a4e4ed2e6e6cbeb516a1061445c6d5d68a | 指数余量、吸收阈值 |
| J/CountZFinal.lean | 2ad2aed402df5c9d2d56f604aa7e763bd716966b | 按块分组及模1例外 |
| L/LogDerivLocal.lean | 56dd45f8630096e041bdad64152e07862e0d4c27 | 零点局部因子分解 |
| L/poleData.lean | 1f7fdc4409d2f1185700764c51d5c17a907d76e1 | 正权留数非抵消 |
| L/LandauDichotomy.lean | 947dae363ce629febcba27b1b70355438f8639a0 | 最近极点几何二分 |
| L/LandauNearest.lean | 6a177498987e1ef453727131bf2004bc797a01a2 | 避开有限等距中心 |
| L/landauTails.lean | 0e55797bac5320acf02d9acc832ca53df716e436 | Chernoff 尾部及显式参数 |
| L/LandauKernelMax.lean | b230a9e40c3710eac205f32ceb8a44f2d003b647 | 正核最大值 |
| L/WindowHypOfRpow.lean | dde1c159371538875c28374574ca7e452b0450d9 | 幂宽窗口积分 |
| L/WindowHypUOfWindowHyp.lean | 701f0502ae106ab89e390105cd9c98e6cf881e1a | 对数坐标及 Jacobian |
| L/landauWindowIneq.lean | cda93b0185260d72395d2ef2c90314e0fa7128ef | 单侧界、实部加和及尾核 |

565：有限卷积消去低阶项，除数界独立纸面证明及平方系数界。
566：非主字符周期和与部分求和，检测块选择；不是全体零点计数。
567：有限 Gram 对偶与不同本原字符扭曲，非单位位置单列。
568：检测块吸收与 Q^(1/4) 坏字符计数，保留实部1非消失。
569：正权字符族的共同留数非抵消及实极点正性，保留 Mellin 识别、主字符处理。
570：局部有限极点的几何二分、有限等距中心避让。
571：显式 Chernoff 尾积分，统一 sigma、k 及窗口正核上界。
572：幂宽窗口积分变换，单侧 Chebyshev 界足够控制 |g|+g，导数矩及上界。

首次误用大写 LandauTails.lean 路径返回404，已用声明检索纠正为 landauTails.lean；失败路径不计入审计。下一批优先读取 mellinGchiOfNeOne、mellinGchiModOne、CharFamilyLFunctionNeZeroOfOneLeRe、landau_coeff、level_family、level_gm_le_on_family_scales、FamilyClassConnected、TopG 的实际证明；保留此前 fieldChi、shortNorm/smallOne、boundedTw、admissibleClassesTwistedChar、Abs.coord_count、PNTFinal、Siegel 下界、meanSq_abs 等未闭合输入。第211章等秩反例完整传递常量隔离仍未完成。未重读原 PDF、未独立 Lean kernel replay、公理审计或 XeLaTeX 编译。GRH 尚未独立证明。
