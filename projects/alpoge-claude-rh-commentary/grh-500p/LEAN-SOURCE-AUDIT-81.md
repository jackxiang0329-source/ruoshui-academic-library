# 第九十九批固定源码审计：精确高度、商格子与列字典

基线 12b0550fed2bf2a59353ce35556667ef8aefbb4b（第636章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。H=src/Formalism/HarderNarasimhan；S=src/Formalism/LocalToGlobal/SiegelLatticeTheory；F=src/Development/AbelianVarietyTheory/Proofs/FlagMeasures。以下是本批实际读取的声明或证明片段，不是独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| H/HarderNarasimhanProofs/HtGram.lean | 2d2b86ea27cfacd6dcb75579424c95375dc0bb8f | majAt、realif、det_gmat、htGram_of |
| H/HarderNarasimhanProofs/HtImage.lean | 3ebe7b186e60bc72c4d04804ad614c58c0a469c3 | 饱和核、商同构、块维数、HtImage |
| S/FlagStabilizerTensors/ColDict.lean | 56b083e5528511a3faf6b697635b2a5c5e6a55db | Into、Bij、Isom、ColumnDictionary |
| F/ColumnDictionaryIntoStepZeroForms.lean | 8c1f04058a64861adee4116bbd294e27bf149257 | colDictInto_of_levelMatch |
| F/ColumnDictionaryBijectiveOfLevelMatch.lean | 76627ea50632bd1f066990a23f33f13ba8d99ed7 | colDict_bij_of_levelMatch 两方向 |
| F/ColDictCoreHolds.lean | f21401a831e00f0e5c0f95c7f4df24458a53633f | ColDictCore 组装 |
| F/ColsSharpDictionary.lean | b7bfc44c5843ed33c51f25067bccdffa326d15a0 | 等变、判零与满射 |
| S/HaarTransversals/UnitaryHaarProducts/InHHCut.lean | 7ead8c1bf99029cef1a4ce5384a206b76ecaa2f0 | foldOK_of、pser_Re、inHH_of |
| S/HaarTransversals/WuDecay.lean | 334cf439a37c7bcbd70086a204267b822311f603 | FoldOK 的共同量词 |

StatementPl.lean 与 KerJoinS.lean 的固定源码记录沿用第80份审计（本轮未重新读取，不计入上表）。

637：真实 majAt 的实内积及标量公式、实化行列式；奇异及零维矩阵也成立。
638：gmat 的双线性 Kronecker 分解及行列式，不以二次型识别一般非对称矩阵。
639：HtGram 自由模精确高度与同秩有限指数修正。
640：真实像映射、饱和核及商格子同构。
641：正交商分块维数 2s、HtImage 及正秩的 htMap 斜率方向；零秩单列。
642：列字典实际正向构造，保留 hσ、LevelMatch、adForms_of_equivariant 等。
643：单射、满射分别追踪到类代表、J 与逆向等变构造，hpin 和等距为独立条件。
644：FoldOK 的共同紧集与支配、绝对收敛和水平卷积固定；未发现实际 BesselUnfold 的无条件闭合证明，不能拿其他同名局部展开替代。

下一批优先 adForms_of_equivariant、adForm_from_equivariant、cols_sharp_abstract、transportCoeffMap_bijective_onto_values、transport_represents_classes_weight_one、columnDictionary_isometric_of_representatives、PhReprod/IFinite、PoincareSeriesFinite/MemLp。保留真实 BesselUnfold、KerSide、hpin、分歧秩、CutUp/adm2 与此前几何输入；第211章等秩反例完整传递依赖隔离未完成。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
