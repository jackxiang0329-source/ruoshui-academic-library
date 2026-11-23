# 第三十一批固定 Lean 源码审计

基线 6e74cfc51e3154cd78a7146c1df2cea73d771b64；原 Lean 固定提交 40e56bab026552e089d7afcfeff08d2defb9c005。以下为直接读取的源文件 blob：

| 路径（LandauZeroFreeBounds 下） | blob SHA |
|---|---|
| LogDerivRegionChiOf.lean | 282c7417f72a6e98cca2ead361b08f23fbea0dee |
| ExceptionalZeroBounds/LDerivNearOne.lean | 776bf51be8f7e768ee9d338b23205247e4753d67 |
| ExceptionalZeroBounds/LogDerivRegionChiOf.lean | f8f98ee55efb45a7c8084d324f91827b8de7c59e |
| ExceptionalZeroBounds/LandauLemmaLfunctionZeros.lean | c725663e00b28d7efabb106737f6d9594034e6e4 |
| ExceptionalZeroBounds/LogDerivSubExceptionalZeros.lean | 2fb597282f9abee3fb22e7c15b5459de7595bd82 |
| ExceptionalZeroBounds/RectShiftChi.lean | 55ad33606ec69ff9d9c5df7e0318c564629798d5 |
| ExceptionalZeroBounds/SmoothChiOf.lean | 7a1ca7dd8c5f68107ee04bf4daaae9f00b90374e |
| ExceptionalZeroBounds/PsiChiBoundOf.lean | 78168f644f1c52eafa7347bb2150809efa161371 |
| ExceptionalZeroBounds/SiegelWalfiszOf.lean | d82640170cd91c36b873872bbbf6e92762d0c255 |

另外在 src/Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/ 下：
PNTEOf.lean 69fb97f9bd646a9fb357b6ba1739cf82a173e9ed；
PNTRangeA.lean 91acb9e608ae0b94882fe181ddb0917d86335d99；
PNTFinal.lean 616aec99297d346eb1570dc53468c5e9bf79886c。
PNTFinal 的真实最终接口是 prime_count_of_psi (glue_ranges psi_relative_near_range (psi_relative_far_range explicitS_proof' differenced_explicit_formula (zero_sum_bound_lossy logDensityM_proof' deuringHeilbronnMB_proof')))；本轮集中 near range，不宣称全接口逐行语义认证。

核验要点：平滑权重 y/n−1；非主零点重数一才可完全消去；左边可能不含 B，须补遗漏项；主极点二阶留数含 −γ；去平滑不可对复字符用单调性；异常项先除以 y 再作差，消去 1−β；eta 的非有效常数不能去掉。原稿 PDF 未重读，数学替代证明的常数允许不同于原 Lean 源；未重放 Lean kernel，未确认 XeLaTeX。
