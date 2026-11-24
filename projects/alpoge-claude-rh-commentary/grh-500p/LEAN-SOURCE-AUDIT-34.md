# 第五十二批固定源码审计：受限局部对应与残余可容许性
基线 0132d50cd2e193ea88f2f18fc50f936e846c66cf，第260章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取关键定义/证明片段（路径相对于 src/Development）：
- AutomorphicArithmetic/Foundations/LocalLanglands/RecTTransport.lean — 631f12febe08029e0d1d11139a704a6aaab367fb：GoodMap、CuspT、JunkEx、Par、TypeAt、IndEx、Expo、GoodSeg。
- 同目录 LocalCentralUnits/CuspEx.lean — 3c2550dd844817d87bf5eacae0fb1498df8603b0；GoodMap.lean — 1223776d8052ec8c0e7fba84b94780fda55a60f2。
- JunkEx.lean — f3c62285ff5d609ea0032c5f0be843451a897570；ExponentMulAbsPow.lean — 0ef94a48be4acf09edadefd011f3110fa43caefe。
- CentralUnit.lean — 457b406cc2652f723ff98927964e50d2a0f9a21b；TameUniq.lean — 79c1421916a98253dca5785cf687c3d425cd73eb；ParUniq.lean — 87d971db5f5faa95d960b55914583b51d6baf31d。
- DetByType.lean — df921e1cb033a12cb6d93974fbcff4746d3e60c9；TwTame.lean — 0b571b6d5f85b283d8bcb8662c86cf664e037212。
- TypeIff.lean — 66486e8cde481d31df09d42f1eac000443e34b11；ExtInj.lean — b5b50a203b3a0a62cb982835d6fc46b6332a183d。
- AbelianVarietyTheory/Definitions/NonGaloisDescent/CuspLaws.lean — 698957f9595361c9b0c4e581ffec23e79fac69fc。
- AbelianVarietyTheory/Proofs/InertiaEigenvalues/MemMaximalIdealIff.lean — bb1405be55ef38c10c3b288cbeaeb8adf95999c9。
- AbelianVarietyTheory/Proofs/FoundationProofs/GeneralAdmissibleOfIrreducibilityStmt.lean — d314be0fb5cabce1ef197a81ebfa51db60074913。

261：真实 cuspEx 不是完整 LLC；GoodCusp 以外使用 J_n.lpTw(e x) 辅助参数。CuspT 与完整 CuspLaws 的公理强度不同；最终所有精确律的调用必须核验 Good。此区别本身不证明最终 GRH 有误。
262–264：以经典 Green（含中心字符、扭曲、对偶及命名）、深度零分类和局部类域论为输入，构造循环 Weil 参数及 determinant、唯一性；Cartan 与紧群平均证明深度零扭曲充要条件，GoodMap 良定义；以 U1/U2 的正则加法字符构造不可约、单位模且非 tame 字符扭曲的 J_n；实绝对值中心归一。未逐一重放源所有运输接口。
265：标准 Zelevinsky–Langlands 多重段及 Frobenius 半单 WD 分类输入下扩张、目标 Good 时单射；实际 extDim/extTw/extDual/extDepth 和最终 Good 适用范围尚需核验。
266–268：真实 charpoly_cConj 的 (1-n) cyclotomic 扭曲、野惯性 p 群刚性、row_clauses 的 BB 与指定值避开；整性和闭合整数环条件下最大理想约化；任意特征的非退化迹 Gram 矩阵、满矩阵代数传递与扩标下降；在 IsRowOfTriple、WildOne、TypePlaceCover、blockCharConj、真实 Galois 模型等输入下恢复 admissible_at_of_irreducible_tame/Gen.adm2 的数学推导。
未构造实际 IsTripleWith/IsTripleOf 或 RowRepAtG，未证明 Galois 局部整体兼容、Theta、权一几何与最终 VWin。未独立执行 Lean kernel replay，未确认 XeLaTeX 全量编译。最终 GRH 未闭合。下一批应沿 IsTripleOf 的实际构造及局部参数 Good 的调用链反向推进。
