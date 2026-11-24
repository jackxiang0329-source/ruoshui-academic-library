# 第一百零七批固定源码审计：整性逼近与局部至全局 Wu 衰减

基线 cd2ee794f97be8183ea56028d118743e4f8e0f56（第700章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。S=src/Formalism/LocalToGlobal/SiegelLatticeTheory。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/AdelicClassFiniteness/DictRing.lean | 66c5adbad51a80b82b63c1ff4f54a427439ba51f | dual_denominator、dual_dense |
| S/ClosedLocalOrbits/GaugeLatticeShifts/RCocompactPfApprox.lean | ead97352727bb8c61718824d81b4dbda5e58927a | ratApprox_of、jbDenom_holds |
| S/HaarTransversals/UnitaryHaarProducts/HermitianETransportInvariant.lean | f04ac05788191fd5a12f12b016a05523918fd3bc | 双曲投影与格子坐标运输 |
| S/FlagStabilizerTensors/RootLatticeThresholds/WuDecayAll.lean | 54e6a5ca6fd3d558e1e2a9ee79521845c2c76ae9 | localRepresentationL2、locReprod_scalar、局部至全局组装 |
| S/FlagStabilizerTensors/RootLatticeThresholds/WuDecayClosed.lean | 6af41f868016cc5f2d28413ca3d2b2121bc5b893 | 实际局部分析依赖与 jsz 路径 |

701–704：张量清分母、整数环同余逼近、反 Hermitian 投影整性与误差、双曲投影保持格子。保留 af_approx 的实际局部完成识别、cg_Kg、CayCont 及几何输入。
705–707：局部正有限 L2 因子、全局复现析出的局部非零标量、局部紧支撑复现与加权衰减的全局组装。
708：区分已定位的源定理、中文推导、尚需核对的传递依赖。

## 原证明与中文重构验收的区别（2026-11-24）

[Rubinstein 独立验证](https://mrubinst.github.io/grh-lean-verification/) 报告 175187 个模块编译及内核重放全部通过，五个终端定理只依赖 propext、Classical.choice、Quot.sound，nanoda 接受 1484729 项声明。[Sutherland 验证记录](https://math.mit.edu/~drew/grh/) 另报告独立检查结果。原证明范围为 RH 与 Dirichlet L 函数 GRH，并非任意自守 L 函数。

中文稿不是对原 Lean 工程重新宣称未证明，也不以章节数量作为完成百分比。验收分为：
1. 终端五个定理：建立实际传递依赖清单，区分必要路径与旁支。
2. 主链：每个关键输入有明确中文证明或精确且核对过的可引用定理；不把源调用包装当独立证明。
3. 第211章等秩反例：核对实际传递依赖及适用范围，不能仅以文本搜索断言终端不依赖。
4. 排版及交付：统一交叉引用、消除重复、编译完整 TeX；独立核验与外部报告分列。

优先追踪 WuDecayClosed 的 BesselMapUniq、局部矩阵系数加权估计、local_scalar_reduction、local_uniqueness_reduction、DecLow/DecInf，以及 KerSide/hpin、分歧秩、CutUp/adm2 的终端路径。当前未建立完整传递清单，不给虚假剩余批次或完成百分比。未重读原 PDF，未独立 Lean replay、公理审计或 XeLaTeX 编译；本中文重构尚未独立完成。
