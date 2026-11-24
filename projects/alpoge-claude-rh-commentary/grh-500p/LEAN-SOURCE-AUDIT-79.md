# 第九十七批固定源码审计：格子超模性、极值、HN 多边形及度量扭曲

基线 6ccf93c92041536e5ed1f41777ede9be1d37c4ff（第620章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。H=src/Formalism/HarderNarasimhan/HarderNarasimhanProofs；L=src/Formalism/LatticeSlopes/LatticeSlopesProofs。以下为本批实际读取的声明或证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| H/ExistsSmulMemOfFinrankEq.lean | 2f54850a06e53b84e2864c3ce734035c0564556c | 同秩整数倍及 SatR |
| H/SatBasic.lean | d1bc25bb41981bb4a1d107b19630be97010c3a3b | 同秩度数、饱和、零格子、商 |
| L/DegQuot.lean | 4293b156ddced2f179c245027d45d314b7d317fa | 商基、正交投影及 Gram 行列式 |
| H/DegSupermodZ.lean | 3eaa8605e1f937ea00a6d25d0ca5d5fc8b9a895e | 饱和指数修正、投影收缩 |
| H/DegSupermod.lean | e8a064f1e78bb08854f9688518417d07c66ea3f4 | 母格子单射下和交传递 |
| L/ShortVector.lean | 452c424ec2239f898310cf3e4074978eac9ad6ba | Minkowski 闭立方体短向量 |
| L/FiniteSaturated.lean | a29491ec10023ba13c74f4c005be90c310b2213d | 有界余体积有限性、秩归纳 |
| H/RatioMax.lean | 6b3577a4f952c64f575098ccbf53b3e3c97c3091 | 最大增量斜率 |
| H/FinSup.lean | 04d9c2c00f3d56ddd30cd5a335f3e343d5b4f125 | Noetherian 有限上确界 |
| H/MuChar.lean | 6d9adec89a6c2185fdaee4964753d1e5f2c566b2 | 最大最小斜率刻画 |
| H/HNSlopes.lean | 4bf33837e1bbdc7941b5b0c0224dcf0877dc6de4 | 临界阈值达到、多边形度数、支撑线 |
| H/RescaleCovol.lean | a97813696e34680382c52ee003b9471fd7e76115 | 各无穷位块余体积 |
| H/TwistFinrankEq.lean | 0a1964f6fc60d02d10280fae2c8542204601533c | 全复数域次数、统一平移 |
| H/ShiftInvariance.lean | 8d633427ec2f148a230aaa0b21aa259b1fb8c332 | 饱和、截断及多边形平移 |

621：整数倍刻画、R 子模饱和、正交商格子度数可加性；不将非饱和商当作自由格子。
622：两个相对饱和指数及商投影收缩，证明度数超模性；母格子单射保持交。
623：Minkowski 短向量及秩归纳有限性，另给外积有限性证法；Minkowski 为标准输入。
624：有限候选取最大值、任意候选饱和；有限上确界不等于原族有限。
625：最大最小斜率的非空有界集合、正秩差、零秩及满秩子格子的分别处理。
626：阈值达到与单调斜率列表，不预设秩函数连续。
627：任意正 epsilon 夹逼、截断度数取等、全部子格子的多边形上界，不主张每个整数秩取等。
628：全复数域无穷位块余体积，度数和斜率统一平移；保留 PlaceSplit、PlLat、GramBlock 的实际输入。

下一批优先检查 place_decomposition、place_lattice_structure、gram_block_determinant、离散整数格子基的实线性无关及全局 Minkowski 嵌入，随后继续 BesselId 的算术供给、真实分歧秩公式、CutUp/adm2、强迹几何输入。第211章等秩反例完整传递依赖隔离仍未完成。未重读原 PDF、未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
