# 第四十五批固定源码审计
基线 cab80006b5e34533a20005d9fe338d1e548265bd，第204章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。
直接读取：
- src/Formalism/SharpRestriction/GlobalSchurBounds/StandardLattice.lean — cb758a6c5f78e610b8f946d4b733d07902b15f5d：SW1c1、SW1c2。
- src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/LocalInductionFinitePlace.lean — 9bb43181f62f46bd7c7192499e2a616e1a33103d：SchwartzBruhatConvergence 的 n≤M 与 Multipliable、局部归纳、纯积。
- 同目录 FundamentalDomainPigeonhole.lean — 321ec4e091a66f63886eac4563884bc321fb3ce9：IsGramFib 与 HaarScalingGramMap。
- lake-manifest.json — b4d1ec31575a26b2159ec3a262b482bc051f3f6f；mathlib 锁定 0df444a360eaa60ab8c11dca51a86af692955474。直接读取该版本 Mathlib/Topology/Algebra/InfiniteSum/Defs.lean，blob e53ce4e397d95c44ea06b46e2f790d7dc1553723：HasProd、Multipliable 默认 unconditional。
- src/Formalism/LocalToGlobal/GlobalTheory/GL5/Statement.lean — 0c920a7767d85d1fd82dc30d6f7d01bc2e8382c7：WeilSiegelCM。
- src/Formalism/LocalToGlobal/GlobalTheory/VolumeCarry/VolumeTheoremTwoOfC3Stable.lean — be534515a1bc01c5714c70f05f220dda0bb85e36：StabVol 的实际 IsVolMeas 与 massRatioRightSide。
- src/Formalism/GL3MeanSquares/ZeroFreeRegionGl2PrimeChoiceResults.lean — 6425db0ab2f90e8ea80b3f479062dd0c2b5ad7f7。

205：非退化目标紧邻域的定量次浸没、网格纤维质量多项式界及 RapidDecay 一致尾估计。
206–207：任意有限处零 Gram 自由纤维的整行格分层；好处全迷向 primitive 计数、非分歧与分裂精确 Euler 因子及非 primitive 相对质量可和。
208：实处零 Gram 自由纤维的正定矩阵/Stiefel 分解及绝对积分。
209–210：高阶全迷向稳定子、整轨道、Landherr 局部整体、Tamagawa 归一与 SW1c1/c2 稳定范围的非负/复值平均推导；依赖经典 Witt、Landherr、Tamagawa（含幺幂半直积）输入，非独立 Lean 内核验证。
211：数学反例 F=Q,E=Q(i),M=n=1,J=T=1，奇素数因子 1−χ4(q)/q，惰性素数子集积无界。固定 Mathlib 的默认无条件乘积不收敛，SchwartzBruhatConvergence 等秩范围过强。建议 n<M 或仅 n+2≤M；原 SW1c1 稳定范围不受该反例直接影响。未修改外部镜像，未构造形式化反例证明项，未证明该辅助命题是最终定理的必要依赖。
212：真实 GL5 WeilSiegelCM、StabVol 及 GL3 prime-choice 接口定位。IsVolMeas 归一常数与 massRatioRightSide 尚需重构，不能直接以 Tamagawa 比值1代替。未独立重证约化叶引理、实际 Theta kernel、GL3 三素数排除集、上同调谱匹配。未确认 XeLaTeX 编译或独立 Lean replay。
