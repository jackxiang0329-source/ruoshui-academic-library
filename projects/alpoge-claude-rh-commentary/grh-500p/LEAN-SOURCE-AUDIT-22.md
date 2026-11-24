# 第四十批固定源码审计
基线 6fa10b6a208e0f658c3a39ff4e40a7f32c2c2e。固定镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4。
直接读取：
- src/GroundTheory/HeightsAndTheta/Theta/WeilNonarch.lean — 5139baf0632b09e3b249d48fb3f17dd94bc88c60。
- src/GroundTheory/HeightsAndTheta/Theta/WeilNonarchProps.lean — 4bc9bf4bc8eac3b55f39a2aa1fa98129a8f26cdc。
- src/GroundTheory/HeightsAndTheta/Theta/AdelicFourier.lean — e3ee2e93bc29b49b8fa0128ec6d80b898d1f3efd。
- src/GroundTheory/GlobalFields/TateThesis/AdelePoisson.lean — ca7034390bf02b67a26c39a274fde8e80af40056（定位三个 Poisson 声明，未逐行重构一般数域证明）。
- src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/WeilRepresentationIrreducible.lean — 1298275dd0df724046fbed7142999f2565385a69（定位 WeilIndexFourierFormula、RealGaussianWeilIndex，尚未完成全部类型参数比对）。

165–167：明确 char F≠2、A 对称可逆、连续非平凡角色、自对偶 Haar 测度；不要求剩余特征奇数。格对偶、稳定有限截断、根基平凡、精确模长、配方、Fubini、唯一性、合同/反号/直和。经典局部 Fourier 反演、导子理想、Haar 变量代换作为输入。源的 IsWeilIndex 是定义，不能从选择函数本身得存在性；非退化情形已给数学证明，非完整 Lean 声明验证。
168：仅对奇剩余特征、导子整数环给一维有限 Gauss 相位；保留角色依赖，不任取平方根。双曲平面相位1不受剩余特征2限制。
169：实高斯阻尼、复平方根分支及支配收敛，保留源 Hermitian 维数归一化待匹配。
170：有理基变换、全局乘积公式、Schwartz–Bruhat 稳定及非对称配对的二次 Fourier 修正。
171–172：Q 上有限陪集 Poisson、实 Theta 变换、Mellin 分割和函数方程。一般数域理想格、实际全局 Theta lift 仍待独立重构。
尚未证明剩余特征2的普遍显式相位、全局 Weil 指数乘积、真实 GL3 排除集合、上同调谱匹配。不把局部 Gauss 和模长、Theta 正性或函数方程当作 GRH 正性。原 PDF 未重新读取，未执行独立 Lean kernel replay，未确认 XeLaTeX 编译。
