# 第四十一批固定源码审计
基线 c1260bbe4bafd3c4dfe321ef6bdfca4386997a22（第172章）。
固定外部镜像 CocoSgt/riemann-hypothesis-lean commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4，直接读取以下文件：
- src/GroundTheory/GlobalFields/TateThesis/AdelePoisson.lean — ca7034390bf02b67a26c39a274fde8e80af40056，核对 cosetIndicator、span 与全局求和声明。
- src/GroundTheory/HeightsAndTheta/Theta/AdelicFourier.lean — e3ee2e93bc29b49b8fa0128ec6d80b898d1f3efd。
- src/GroundTheory/HeightsAndTheta/Theta/WeilNonarch.lean — 5139baf0632b09e3b249d48fb3f17dd94bc88c60。
- src/Formalism/PeriodIntegrals/UnitaryGroupMassFormula/GramFibrationFormulas/WeilRepresentationIrreducible.lean — 1298275dd0df724046fbed7142999f2565385a69，实际核对 B1、LocDataV、Fstar、opF、modW、WeilIndexFourierFormula、RealGaussianWeilIndex。
- 同目录 IsGoodV.lean — f08715719bf7871972d9391f8d8552bb5ebdbf82，latE、latW、六组格条件。

173：Q2 标准有限处负号角色的两类一维相位；任意 dyadic 扩张的有限算法，不宣称统一简化闭式。
174：一般角色尺度、自对偶测度及复处相位1。
175：一般数域的不同理想、迹对偶、有限 CRT、Minkowski 体积及实格 Poisson；保留经典定理输入。
176：由 Fourier—二次乘子算子恒等式及 Poisson 不变 Theta 泛函，独立推导全局 Weil 指数乘积1。
177–178：非退化极化配对的尺度公式与 min 上界；自对偶好格三项输出；源 IsGoodV 真格条件导出迹对偶、B1 对偶及 modW 尺度。仍须核对 qR=B1(x,x)/2、IsCharAF 局部非平凡性与 SelfDual 的具体类型定义，未声称完整 WeilIndexFourierFormula 类型已认证。
179：源 RealGaussianWeilIndex 的 2M 维、2^M、正负符号、复平方根分支及非零因子精确公式。
180：Theta 格求和正规收敛、基本算子不变性；不推出全局元表示分裂或任意 Theta lift 群商积分。
经典背景参考：Hoermann Weil 表示讲义 https://fhoermann.org/weil.pdf ；Poonen 数论讲义 https://math.mit.edu/~poonen/786/notes.pdf （本轮搜索定位 Poisson 主题，未声称逐页复核）。
正文已接入主入口。本批不声称原 PDF 重读、XeLaTeX 编译、Lean kernel replay 或 GRH 已证。实际 SL2/Weil 算子类、不可约性、全局 Theta lift、GL3 几何排除集及上同调谱匹配仍须核验。
