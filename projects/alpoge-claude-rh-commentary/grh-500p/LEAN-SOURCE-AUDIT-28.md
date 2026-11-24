# 第四十六批固定源码审计
基线 d4027d9849e99a605ce0e59085d4dcea9b5d8da1，第212章。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。
直接读取：
- src/Formalism/SharpRestriction/GlobalSchurBounds/StandardLattice.lean — cb758a6c5f78e610b8f946d4b733d07902b15f5d：IsVolMeas、VolTie。
- src/Formalism/LocalRingCardinality/DataCD.lean — 449d5479b4d8ec9baeaebd3459f95232094ae222：IsOmegaLeb、OmegaDensity、CDHaar。
- src/Formalism/LocalRingCardinality/DataSpaces.lean — f1d2da346f8996c2527724b50fd6409dc8ab937b：HSpace 自对偶基础格。
- src/Formalism/HermitianLattices/StatementMass.lean — 33a3ea93298eff7969409462ddfc1ed22f173939：IsCMUnram、mass、vInv、fDeg、eulerFac。
- src/Formalism/LocalToGlobal/SiegelLatticeTheory/SiegelMassRatios/MassRatio.lean — 539b59a4106b68cb814370ba07a71cdb42ee86ff：rText、DegEq、DiscSq、EulerEq。
- src/Formalism/SharpRestriction/GlobalSchurBounds/TheoremThreeOfExplicitAndCompact.lean — 88a7ed3b02e836b2523c15f0ddfdeeec1cc256ec。
- src/Formalism/LocalToGlobal/UnitaryNorms/RealPl.lean — 2c747634c0220e2d0a75ab06cd8406dd1765e927：tauPl 等价。
- src/Formalism/ThetaLiftIndependence/Statement.lean — 0cbe89264b4f4920f2c0d4beab1af5bc3a915547：IsClassReps。
- src/Formalism/GL3MeanSquares/SecondEstimateOfIntervalHypothesis.lean — bdea967f4db26bfc2b040f01beeebbed0ff8909c：真实三项解析假设与 ChoiceOfTwoPrimes。
- 同目录 HookFormulaTorsion/PrimePairOfBoxAndWeakMeanSquareHypotheses.lean — 47d502f556f090699c0b0212b6f7e8f2a878bcd6：两阶段选择与六个 GoodFor。
- 同目录 HookFormulaTorsion/SecondEstimateOfHypothesis.lean — 31bef6f9c6e966714d7ad18c1b0d48604006e3bf：数值排除。

213–216：源 IsVolMeas 的有限紧开质量1、CDHaar 规范及 Frobenius 紧群体积递推，含二进非分歧处的范数单位密度，标准全局迹角色的不同理想因子、massRatioRightSide 精确公式、StabVol 与 VolTie 的条件式数学推导。采用经典 Witt/Landherr/Tamagawa、相对判别式及 Haar 商积分；未独立重证这些全局定理。Tau 枚举已找到明确源等价，IsClassReps 量词已核对，genus 局部化及具体 Lean 实例仍待检查。
217–219：实际 BoxCountHyp/BoxTailHyp/MeanSquareHyp 下两阶段选素数、CRT 分裂、六个 GoodFor、三个平滑和及几何排除之后的组合选择；没有证明三项解析假设本身或实际几何排除基数。
220：等秩反例的直接名称搜索仅定位定义及蕴含前件；不是完整调用图。稳定范围不依赖过强等秩断言，不据此否定或确认最终 GRH。
未修改外部镜像、未独立 Lean kernel replay、未确认 XeLaTeX 编译。实际 GL3 几何排除基数、Theta 算术识别、上同调谱匹配及最终证明链仍待重构。
