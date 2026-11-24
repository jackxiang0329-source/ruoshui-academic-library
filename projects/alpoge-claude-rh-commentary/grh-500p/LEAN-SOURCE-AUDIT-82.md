# 第一百批固定源码审计：等变列、类代表、乘数与 Poincare 平方可积

基线 abd32f6fac61443385516704856a23755bf7a86a（第644章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。F=src/Development/AbelianVarietyTheory/Proofs/FlagMeasures；S=src/Formalism/LocalToGlobal/SiegelLatticeTheory；P=src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula。实际读取如下声明或证明片段，非独立内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| F/AdFormsOfEquivariant.lean | 47bdb95a591540280546ce246aeaaa2f76202be1 | 共轭线性、正向等变 |
| F/AdFormFromEquivariant.lean | f96070bf3b4e2590a82789f5c995c50a95a7a4c4 | 逐点原像及逆向等变 |
| F/ColsSharpDictionary.lean | b7bfc44c5843ed33c51f25067bccdffa326d15a0 | Riesz 识别与判零 |
| F/ColumnDictionaryIsometricOfRepresentatives.lean | 4a8dd6f949ffc531bafd7e5cbf0c53ea2c031359 | 真实内积顺序 |
| F/TransportCoeffMapBijectiveOntoValuesStatement.lean | 84df2850b74a5edd6579fad551cc83f1076300aa | 实际调用包装 |
| F/TransportRepresentsClassesWeightOneStatement.lean | bc0b73091aa3abd5206f4c93fdca33a3dedef6c7 | 实际调用包装 |
| F/SumInnerClassRepsIndep.lean | 01c674fc3065461493e78ff9bcf1f979db5d63fb | 代表双射及有限求和 |
| P/QuotientIntegralBound/QuotientLIntegralLeMultiplicityLIntegral.lean | f9f203e746fc29e4a63ef014fc57463f015df81f | J≤I 与 PoincareSeriesFinite |
| F/TransportCoeffMapBijectiveOntoValues.lean | b85c140b7904f066d8668c9219cdd72c68501c1a | J_isom、参考满射 |
| F/TransportRepresentsClassesWeightOne.lean | a7d87a67894a339b37b0f1566a66968e0bc7b030 | 类代表及权重一 |
| S/HaarTransversals/FoldBound.lean | e3d137671dd7e7c58e32eec50b2b37745c36afc2 | 横截面重编号、非负 Tonelli |
| P/MultiplicityMeasurability/MeasurableMult.lean | 03b8e35646c32e50d5b2a27501210da0c9ed089d | 紧集乘数、闭投影、可测性 |
| S/SiegelMassRatios/ColsDim.lean | 7aace7e1570fb2ca1bf4201f50b11e80c6d9695a | colsEquiv、sharp_bijective |
| F/ConjLinearOntoOfInjectiveOfLeRange.lean | 47b54ca864690049087a7593791c2bfeadbf40f8 | 实维数夹逼 |
| S/HaarTransversals/PoincareSeriesSquareIntegrable.lean | d81b48d3d01931080e03e226f044802999df3d96 | Finite、MemLp、Inner 的区别 |
| P/PoincareSeriesMeasurability/FoldL2DoubleCoset.lean | 8b264e72f019ae3135608d22541f423b228c2400 | 实际 L2 三结论 |

645：正向等变，J 共轭线性导致逆字符恢复；保留有理点正向满射及水平匹配。
646：逐点唯一原像、逆向等变，参考满射与真实 J 单射给实维数夹逼。
647：对偶列与 Riesz 双射；复标量共轭，不能误称复线性。
648：双陪集指标唯一、StabTriv 与权重一；classReps_dictionary 仅搜索声明及调用，未读完整证明。
649：有限代表求和无关性，真实 ColT 内积顺序 T'、T，等距不自动给 hpin。
650：逐 x 的紧集乘数有限、闭 hitSet 的紧投影及可数上确界可测；不声称全局统一界。
651：非负 Tonelli、横截面乘法重编号与绝对收敛。
652：平方可积点态界及积分 aJI≤aI²；lintegralTransversalSum 的纸面机制已写，源底层未读。PoincareSeriesInner 与真实 BesselUnfold 分开。

下一批优先 FoldUnfold/lintegralTransversalSum、FoldL2ComplexOf、ComplexDoubleCoset、非负双陪集展开、真实 BesselUnfold 接口桥接，以及参考系数映射、hpin、KerSide。分歧秩、CutUp/adm2 与第211章反例完整传递隔离仍未完成。未重读原 PDF，未独立 Lean kernel replay、公理审计或 XeLaTeX 编译；GRH 尚未独立证明。
