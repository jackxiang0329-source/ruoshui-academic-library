# 第四十三批固定源码审计
基线 839100a1f7f6b082665881a5863b4465e419d540（第188章）。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。
直接读取文件及 blob：
- src/Development/AutomorphicSpectrum/Proofs/GlobalProofs/SiegelSetUnitary.lean — db1f3a5025ef373ed4093abeb7b1b5a2c975b6d9（实际约化装配，叶引理未逐个重证）。
- src/Development/AbelianVarietyTheory/PublishedTheorems/Divisors₂/IsSmoothModerateOfIsAutFunSm.lean — 872cfa3cd2caf7530c3d5861997891e9d750c0e8；IsTorusElt、cone、modulus、SiegelSetUnitary 完整量词。
- src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/LintegralSiegelConeInvModulusLtTopWeil.lean — 529895aa0979141cb2220e25b2978fa076eb7903。
- src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/ThetaRapidDecaySiegelSet.lean — 050351b0ab00126126c6f54ae24cd59776e48122。
- 同目录 SiegelSetCompactReduction.lean — daa9827b2130088e0e06cfc6b3ed23d0fc358fab。
- src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilConvergenceOfSiegelSet.lean — 0e446feb9f8d1b9df11c03538102c9a558311fe8。
- src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/LocalInductionFinitePlace.lean — 9bb43181f62f46bd7c7192499e2a616e1a33103d：IsotropicLatticeCount 的实际三项结论。
- 同目录 SiegelWeilFiniteVolumeCase.lean — 5a6aa8d3608fc10756427d7fb9792946ac62ca6f。
- src/Formalism/SharpRestriction/GlobalSchurBounds/StandardLattice.lean — cb758a6c5f78e610b8f946d4b733d07902b15f5d：SW1a1/a2/b1/b2/c1/c2/c3。
- src/Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/GenusMassVolumes.lean — 525618b770cb535fd890f10277af11ffbe76af40：sizeInf、sizeTup、RapidDecay、latV、IsPureFin、IsContDensity。IsPureFin 确实要求每处 IsSB，几乎处处 latV 指示，有限乘积；sizeTup 为嵌入基坐标模长和；IsContDensity 要求连续性及所有紧集推前积分恒等式。

189–193：明确以固定源 SiegelSetUnitary 的覆盖、紧共轭、Haar 支配为输入；Witt 分解、根指数、锥积分精确常数和必要充分性、尾界、分母、整数坐标和、SW1a1/a2、IsotropicLatticeCount 三项估计。其中小半径平均 R^((2M−2)D) 不是大球估计推论，单独分活跃前缀积分。普通多列格点和增长 t_i^(2Dℓ)，源实际 WeilConvergenceOfSiegelSet 的不同 kernel 增长 t_i^(D X.rank) 不混用。
194–195：二次型局部连续推前密度，实连续 RapidDecay 的加权一致逼近，奇好处有限域计数、Hensel 提升与零纤维递推、Euler 乘积可乘性。SW1b1 全局平均等式未证明。
196：自由框架处 Gram 微分满射、局部坐标纤维与非退化轨道；全局纤维测度、轨道展开、Tamagawa 体积和源 SW1b2/c1/c2/c3 尚待闭合。
未独立重证 SiegelSetUnitary 约化叶引理、真实 Theta kernel 算术识别、GL3 三素数排除集合或上同调谱匹配；未重读原PDF、未独立 Lean kernel replay、未确认 XeLaTeX 编译。
