# 第五十四批固定源码审计：Rallis、局部 bump、Lefschetz 局部项和迹极限
基线 9cb2e75635d4dd9f2eb6bc39ac5ac440abaae1a1，第276章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。

实际读取关键定义及证明片段（路径相对于 src/Development）：
- AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/ThetaKernels/TPGRallis.lean — 08ba03346c17fddf8078b6f8bea4f2999251d265；GalTPDefs.lean — 42831f56b9baacfaca0cde1207a1337882556e4c。
- 同目录 TPGBumpAny.lean — 2ac04f9989ef190f9efa276e829b572c3f7a91f6；TPGDatum.lean — 72796e60af788a3ea681f7c67db205a5f8163bba；TPGReadLift.lean — 2a9786b248fa8803457aa2c58630a7c59ee431ea。
- 同目录 ThkBaseSWStd.lean — fe446a7c245359e46b6c645733378d5c10831de5；ThkBaseEisCont.lean — 8da9f2fdc1d4c25a5beb7e43c32e1ef39a1c62e7；ThkBaseHgtInt.lean — a4f88bdb288c019ecc8a9b6f1c8c44269e822f38；ThkBaseUnfoldB.lean — 7dc60d0698029b82fb1101b98ccf39ec748ecd5a。
- 同目录 BaseKnownTheoremsS.lean — 4689901a3c98f0033ea4dcd8e18c0838ceba4ecf；SiegelWeilFinFinal.lean — de3e61f9a41df6dccf70e9e53818f402b912e527；SiegelWeilFinLt.lean — 55d9f9d6e5eead266d55b444723405f1e12b6188；SiegelWeilActTop.lean — d9c7a2c7c64cb5a419b07e746eab6b1c04bb1c7b；SiegelWeilFinPre.lean — d123eea90753c5d32c3b6e09a3dba07e873c9848；SiegelWeilFinMid.lean — 4adc188d8ebc7836fa45274508ce3d94c988772d。
- WeilBound/CoreStatements/AutomorphicKernels/SiegelWeilFormula/SiegelWeilStandard/SiegelWeilStd.lean — fa7cbd3fa829f36b8a35e68b62e1661857fed732。
- AbelianVarietyTheory/Definitions/Divisors/IsGaloisCover.lean — b01d0b537323ad55b4f50ad52b0018990f226e3c；AutomorphicArithmetic/Foundations/EtaleClopenDescent/ExistsChartLiftOfFiniteCover.lean — aa898cb3ce99a811c8b03688d252f5a23a259f1b。
- AutomorphicArithmetic/Foundations/GaloisRepresentations/LefschetzSigmaSums/KsHodgeOfGeo.lean — a7d61d0d4c186d70c262692c7344dacc013c7d83；HodgeTraceOfLefschetzAndGroupSide.lean — 65c990e6ffacb42c8d79f1628f3cedb04e316d2f。
- AbelianVarietyTheory/Definitions/GaloisGeometry/PolyApproxZeroPadic.lean — 79e89a77b5bf809bd5e1bdf6bac0d9c0f5ee0150。
- AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsLimitRep.lean — 1fdc3fb79b4aa724e4933ecea29c6304e46d027b；ApproximatedTraceSystemLocallyCauchyStatement.lean — 9d70c3f5f6b5bbb49507a1b98e8b59e66de95523；IsPseudoCharacterOfApproximatedByTracesStatement.lean — a08974f7bbf780fe823311f645cbfa5ff03187b5；ContinuousOfContinuousTrace.lean — bbea9fb0b64e0485042fbb0f53b795ccf6c7755d。
- AutomorphicArithmetic/Foundations/GaloisRepresentations/TraceLimits/ExistsTraceLimit.lean — 2b634d251aabf0cdbcc1b52d9dc41005a8162ed0。

277–278：实际 Rallis_k 的 s0=(d-n)/2、q=d/2、Re z>t0-n/2；全纯积分局部支配、离散极点绕开、doubling 归一和绝对积分 Fubini。保留 swFull 与 far unfolding、Eisenstein 延拓输入。第211章等秩反例依旧；本轮搜索 SchwartzBruhatConvergence 只找到声明和 SiegelWeilPureFormCase，不足以判断传递依赖；实际 SiegelWeilStd_k 另有全称秩范围，NonVan_k 只用 d≥2n，不将两种边界混同。
279–280：自对偶格分离、Heisenberg 不同特征值正交、右逆 congruence、Datum 系数归一、真实 split_part 局部映射的线性/共轭线性及等变性。真实所有坏处格数据、vacFix、Iwasawa 截断与 AbsIso/read_pair_pk 尚待证明。
281–282：IsTan 的余切坐标识别、非退化固定点局部正则序列、Koszul 正合与 Cauchy residue；未证明全局 chart_lift/field0。实际 KSHodge 依赖 FixK、weighted_count_definite_unitary、trace_definite_forms_identity 等，有限维迹匹配只给 Euler 重数，不能替代几何及指定次数的 HodgeEig。
283–284：准确 PolyApprox（同一有限线性组合对全部整数多项式一致逼近），有限系数域完备性与稠密交滤子，保留全多项式不等式，反对称化基本迹恒等式，经典特征0伪字符实现输入与半单矩阵迹坐标连续性。实际 SeedFinOdd/CongFinOdd 产生 PolyApprox、局部 crystalline/de Rham 闭性和真实全局表示尚未闭合。

未独立执行 Lean kernel replay，未确认 XeLaTeX 全量编译。最终 GRH 未闭合。下一阶段优先真实稳定格数据、Rallis 的 far 轨道展开、SiegelWeilFinCore/holLeadB、权一 seed 与 congruence 的 PolyApprox 来源，以及全局 Cech 局部化。
