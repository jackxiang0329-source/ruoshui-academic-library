# 第三十九批源码审计与独立正性检验

基线 ba328f307af4f1e9db05ab3f666b65775654ea84（第151—156章）。
对话稿第115—124章已经校订为独立 supplements/chat-batch32-corrected.tex（提交 750efd96cf49c5123302ba479135106db8c34287），不覆盖正式章节；其中直接引用 Thorner–Zaman arXiv:2108.10878 Cor.1.5，保留截断显式公式的条件义务。

本次可读取镜像：CocoSgt/riemann-hypothesis-lean，固定 commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。该镜像对此前 40e56bab026552e089d7afcfeff08d2defb9c005 返回404；不能据此声称两个提交相同。直接读取以下文件：
- src/Formalism/GL3MeanSquares/HookFormulaTorsion/CharacterExistsAllEmbeddings.lean: 710faf89296c22441ea27d05d83be3f660795fed
- src/Formalism/LocalToGlobal/TorsionIntegrality/SecondCoefficientNorms/BinomialSeriesCoefficients/TraceDiagonalBis.lean: 3ef5b9306f61fae0857d6c26e6e3161925cf4dd6
- src/Formalism/GL3MeanSquares/SignsFromTrianglesSquares.lean: 2ee66d9ffadf8635c6bd093a8fc46aadae6bc30e
- src/GroundTheory/HeightsAndTheta/Theta/WeilBox.lean: f7f0ca723eee765a8d12af39379021a8119bd304
- src/GroundTheory/HeightsAndTheta/Theta/WeilNonarch.lean: 5139baf0632b09e3b249d48fb3f17dd94bc88c60
- src/GroundTheory/HeightsAndTheta/Theta/WeilNonarchProps.lean: 4bc9bf4bc8eac3b55f39a2aa1fa98129a8f26cdc
- src/GroundTheory/HeightsAndTheta/Theta/GaussianExample.lean: 69638c095d53b173ffc98ced0423e1f4b4dcaaeb（阅读但未作为证明前提）。

157：全嵌入单位圆可除性、抽象群同态延拓、整系数形式幂级数子环与逆。
158：SumExpansion、GramExpansion 的纸面有限展开；实际商模映射识别仍须核查。
159：有限 Gauss 和模长、根基及奇阶偶二次角色唯一性；不推出精确相位。
160：Heisenberg 余循环、点态范数及加权 L2 等距；全纯域不变需另证。
161：明确整数指标 Theta 的范数，保留 Mathlib jacobiTheta₂ 定义版本匹配。
162：局部 Schwartz–Bruhat Fourier 支撑及 Haar Jacobian；局部 Weil 指数存在性、唯一性与精确值尚未证成。
163–164：独立数学路线，利用紧支撑测试函数平移、半正定 Cauchy–Schwarz、Laplace 极点检测证明 Weil 零点二次型等价判据；条件式 Hilbert 商空间与 Stone 生成元，识别谱构造循环。不是源主线的替代，也不是无条件证明正性。

没有执行独立 Lean kernel replay 或 XeLaTeX 编译；原 PDF 未重读。正式 GL3 几何排除集合、实际算术谱匹配、Theta 全局识别与上同调仍需继续。新增正文已接入 main.tex。
