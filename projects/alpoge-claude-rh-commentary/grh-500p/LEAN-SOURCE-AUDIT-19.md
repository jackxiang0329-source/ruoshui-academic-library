# 第三十七批固定源码审计

基线 3a2b71c2e3965692add49dd8465911a4906eb402；固定 Lean 提交 40e56bab026552e089d7afcfeff08d2defb9c005。

实际回读文件与 blob SHA：

| 源文件（src/Formalism/ 下） | blob SHA |
|---|---|
| LogVandermondeBounds/MultinomialPowerBound.lean | a5d5d38d5553908366b168c32756e5985eb1a986 |
| GL3MeanSquares/ConcavityEquidistribution.lean | 7c9b2fbc272ec6b3d4f9d3f1e17939df51eca9e2 |
| GL3MeanSquares/InverseNormLeOfIntegerInner.lean | b033d91d1156cd49b2763aed69b71bc02fdd69c1 |
| GL3MeanSquares/HookFormulaTorsion/HookRowProductEqFactorial.lean | e7da2b56b872cde91bfb55bf40beca2375fda98b |
| GL3MeanSquares/HookFormulaTorsion/SumLogFactorialRowsBounds.lean | 284028716a370c96a8347877dbf0c69086e899dc |
| GL3MeanSquares/HookFormulaTorsion/SquareMomentArithmeticBound.lean | 95ee678355bdc573b7fca4f0a5900deb1bf13a12 |
| GL3MeanSquares/HookFormulaTorsion/SquareMomentFromBound.lean | 75456269660bd8046a7f24794ca8de17d4662acc |
| GL3MeanSquares/HookFormulaTorsion/OrthogonalMinorBound.lean | d65aa8ad25328e05415056bd7e8d25c5bcd2c174 |

已核对实际类型 Interlace、B0、len、Iset、ev、sep、InterlacingSeparation、hookF、HookProductBounds、WeylDimensionBounds、DegreeEqHeadMinusBalance、CoordinatesBoundedByBalance、InterlacingLogSquareBound、LargestPlaceHookBound、ThinPlaceHookBound、MeanLogNormBound、ZetaBoundApplication、Numbers、Sqm_from、PropZ_i/ii/iii/tail。145章的 Weyl 是源定义的乘积界，不声称独立重证 Weyl 表示维数定理；146章给逐行补集的替代证明，不混同 Young 表数公式；147章直接以钩长夹逼，最高处常数不超过源 21+(3+C0)^2+C0(2+C0)。148—150章对实际源前件作数学合成，不假定真实模型已验证。PropZ_i 的负项仅一次，Hook 主项 m 次；PropZ_tail 分母严格正。未做逐tactic语义认证、完整原PDF比对、独立 kernel replay 或编译。后续重点查 IntegralMultipleNormLowerBound 中真实布局与范数下界、斜率/模空间识别。
