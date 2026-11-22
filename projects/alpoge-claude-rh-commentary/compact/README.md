# 黎曼猜想：证明思路（100页）

## 本轮新增：LPprime 证书的零秩边界与正秩门槛

- [100页完整源码](RH_Proof_100p_full.tex)
- [100页模块化主源码](RH_Proof_100p.tex)
- [LPprime 逐项核查](LPprime_Rank_Audit.tex)

核查 Lean 原定义 `LPprimeAt`、`GoodRankK` 及 `lpprime_one`：
`κ≥1` 时 `LPprime` 等价于 `4*(D+1)≤cStar`，因为可选空边族与零秩；
`adm7` 中的 `κ=1` 子条件因此不提供正秩。
`adm6` 中 `κ=kapIIf=min(1,K.kII*|TT|*rG²*k*x^{-A})`；只有严格小于1才强制非空且有效的配对矩阵。
此外区分 `LocalDataSystem` 记录的假设与形式化装配定理的结论。尚未独立闭合实际算术家族、(S6) 或主不等式 (M)。

文稿的 PDF 在对话附件提供；GitHub 版本为较精简的相同五项证明结构，并非本地 PDF 源的逐字节副本。

---

# 黎曼猜想：证明思路（95页）

## 95页版：AuxBlock8 上游计数与实际赋值条件

- [95页独立源码](RH_Proof_95p_full.tex)
- [95页模块化源码](RH_Proof_95p.tex)
- [五页上游计数章节](AuxBlock8_Upstream_Counts.tex)
- [Lean 上游依赖核查](AuxBlock8_Upstream_Audit.md)

从 `AuxBlock8.Pf.stmtF` 追溯到六组计数来源，证明统一阈值、常数选取与服务素数加权求和；保留 `AdmF` 的全部前提，尤其 `adm6`、`adm7` 的 `LPprime` 局部赋值。主不等式 (M) 尚未独立闭合。

## 90页版：第一类局部计数与离散赋值格指数

- [RH_Proof_90p_full.tex](RH_Proof_90p_full.tex)：完整可独立编译的 LaTeX
- [RH_Proof_90p.tex](RH_Proof_90p.tex)：模块化主文件，包含新增章节
- [AuxBlock8_Conclusion1_proof.tex](AuxBlock8_Conclusion1_proof.tex)：局部计数、包络比较、DVR 格指数与格长度传递

对照 `SmallOrderPrimes.lean`，明确 `AuxBlock8.Conclusion1` 包含两项不同结论：逐项增益 $0\le g_j\le4Ta/p$，以及实际素数和与增益的比较。由 `lo_le_loG`、`fl_le_flG` 和重编号严格传递到 `LinkG_at`。另独立证明离散赋值环上 $\operatorname{length}_R(\Lambda/A\Lambda)=v(\det A)$，并列出用于真实局部格所需的结构输入。

**闭合范围：**新增章节的单调性、格长度与有限和传递引理已纸面闭合；`KudlaFamilyStatement` 与 `AuxBlock8.Conclusion1` 的上游算术证明仍须沿源码核证。此版没有宣称黎曼猜想的完整证明。


## 最新增订：真实格的局部增益接口

- [RH_Proof_85p_full.tex](RH_Proof_85p_full.tex)：完整 XeLaTeX 主源码
- [RH_Proof_85p.tex](RH_Proof_85p.tex)：模块化主文件
- [LinkG_ActualLatticeProof.tex](LinkG_ActualLatticeProof.tex)：本轮新增五页，详证服务素数的奇幂和、有限集重编号、局部亏量转写、地方-素数求和，及 LinkG_at 的上游依赖

严格区分两个层次：loss_bound_at 在 PtH 和 LinkG_at 前提下将实际不等式变为抽象预算；实际格不等式则是 LinkG_at 第三组条件，经 linkG_at_of 追溯至 AuxBlock8.Conclusion1 等更上游的代数几何输入。本轮没有独立重证该上游深层定理，因此不能将全局主不等式 (M) 视为已证明。

当前 GitHub 85 页源码采用与本地 PDF 同一证明结构和定理接口，但两份源码说明文字有差异，不能声称字节一致。本目录的 build.sh 以 GitHub 版模块化源码编译。

## 历史版本


## 本版新增：三项大小窗口与真实损失接口

- [完整74页 LaTeX 文件](RH_Proof_74p_full.tex)
- [模块化74页主文件](RH_Proof_74p.tex)
- [高区间、阶数、窄带和算术家族的六页详细论证](ThreeBuckets_LossBound.tex)

本版对照 \`OneLeThresholdMulPowers.lean\` 中的 \`size_prime_high_bound\`、\`size_orders_bucket_bound\`、\`size_band_bound\`，提取全部实际使用的窗口证书，分别证明
\[
\mathscr D_4\le(2C\log4+3s)U,\quad
\mathscr D_7\le\tfrac{64}{100}sU,\quad
\mathscr D_8\le\tfrac{40}{100K}sU.
\]
并依据 \`SecondKindLoss\` 的实际声明列出素数支持、奇数次幂、服务类损失及未服务类增益为零的约束。定理 27 必须以 \`first_kind_bound\` 所确定的通用阶数常数为输入，不能将 \`P.Cord\` 任意化。需要注意：这是带明确参数前提的算术预算证明；对实际家族的 \`PrimeClassLossHypotheses\` 实例化、周期/余体积以及主不等式 (M) 仍是后续问题。

本版 PDF 经 XeLaTeX 两遍编译，新增六页排版已核对。其他历史版本保留，PDF 二进制可从会话下载。

## 上一版：68页


本版在原49页稿基础上，补全 Weierstrass σ 加法公式与形式群立方整性的纸面推导；此前沿原44页稿推进局部算术整性，对照原始 Lean 源码，将 Frobenius 积分条件 `IP` 的坐标提升完整改写为全次数系数证明，并建立一阶双扩张条件 `F1` 的整坐标运输定理。原来的各版 LaTeX 和178页译注均保留。


## 62页版新增：WpInU 与 σ 加法公式

- [RH_Proof_62p_full.tex](RH_Proof_62p_full.tex)：与62页PDF一致的独立编译源码
- [RH_Proof_62p.tex](RH_Proof_62p.tex)：引用各章的模块化主文件
- [WpInU_AddSgStar_proof.tex](WpInU_AddSgStar_proof.tex)：本轮五页、定理18–21及证明
- [CurveHyp_weierstrass_integrality_62.tex](CurveHyp_weierstrass_integrality_62.tex)：修订局部曲线章节的衔接语句

在整 Weierstrass 模型上由不变微分构造对数坐标，证明 Laurent 解满足
\(Z'^2=4Z^3-g_2Z-g_3\) 且唯一；由此建立 \(x(t)=\wp(\ell(t))-b_2/12\)（对应 Lean 的 WpInU）。再由弦切法导出 \(\wp(u\pm v)\) 的精确公式，比较两个 Laurent 单位的对数二阶导数，证明规范化 σ 加法公式（AddSigma）。二次因子 \(\exp(-s_2u^2/2)\) 在加法恒等式两侧完全抵消，故得到 AddSgStar。

相应 Lean 来源：TwoTorsionIntegral.lean、WpShape.lean、CurveHyp.lean、PderivZeroZeroWeierstrassDifference.lean、FinalA.lean。以上局部恒等式不自动证明十一类损失 (III.138)、余体积 (S6) 或主不等式 (M)。

## 57页版新增：整 Weierstrass 模型的 CurveHyp 因子

- [RH_Proof_57p_full.tex](RH_Proof_57p_full.tex)：完整独立编译版
- [RH_Proof_57p.tex](RH_Proof_57p.tex)：模块化主文件
- [CurveHyp_weierstrass_integrality.tex](CurveHyp_weierstrass_integrality.tex)：本轮新增四页论证
- [SigmaCube_F1_57.tex](SigmaCube_F1_57.tex)：更新前后衔接语句，历史 53 页模块保持原样

在 $t=-x/y,\ w=-1/y$ 的局部坐标下，用整系数递推构造 $w=t^3U$ 和 $\epsilon=U^{-1}\in1+t\mathcal O[[t]]$。再从 $x([-1]P)=x(P)$ 及形式加法律的根因子，连续两次应用形式幂级数的因子定理，严格构造
\[
S^2\epsilon(T)-T^2\epsilon(S)=c(T,S)F(T,S)F(T,\iota(S)),
\quad c\in\mathcal O[[T,S]],\ c(0,0)=-1.
\]
此步是实际曲线二变量因子整性的独立纸面证明。$\wp$ 坐标匹配仍使用源码中的 \`WpInU\`；$\sigma$ 加法公式对应 \`AddSgStar\`。局部定理闭合不自动给出全局主不等式 (M)。

对应 Lean：\`CompInv.lean\`、\`CurveSer.lean\`、\`StatementI.lean\` 中的 \`CubeTwoR\`、\`FormalGroupConstCoeffZero.lean\` 中的 \`cube_two_relation\`，以及 \`BridgeJ.lean\` 中的 \`bridgeCurve_of\`。

## 上一版本（53页）

## 本轮新增：十一项损失的精确预算（68页）

- [RH_Proof_68p_full.tex](RH_Proof_68p_full.tex)：68页完整 XeLaTeX 源码
- [RH_Proof_68p.tex](RH_Proof_68p.tex)：模块化主文件
- [ElevenLosses_Arithmetic.tex](ElevenLosses_Arithmetic.tex)：新增六页关于十一项损失与总预算的严格论证

对照 Lean 中的 \`tDetD\`、\`size_core\`、\`out_discriminant_bound\`、\`second_discriminant_bound\`、\`io_discriminant_bound\`、\`joint_discriminant_eventually\`，本轮精确列出全部11项预算。证明“坏轨道计数控制未服务标签损失”、阈值控制第二类与指标、以及十项小预算加一项高区间预算得到
\[
  (2(\log 4)C+13s)|T|mb\le (3C+13)|T|mb,\quad 0\le s\le1.
\]
其中 \`tIoD\` 是独立的指标预算，不属于十一项；\(13=10+3\)，\(3C\) 来自 \(2\log4<3\)。十项具体参数窗口大小估计和实际算术数据满足全部前提，仍以原始形式化定理为输入；没有把抽象合计误称为全局主不等式 (M) 的独立证明。

源码：
- [WindowSettingSatisfiable.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/SizeWindowBrackets/WindowSettingSatisfiable.lean)
- [DiscriminantSettingSatisfied.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/DiscriminantSettingSatisfied.lean)
- [AdmissibleSchurLemma.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/AdmissibleSchurLemma.lean)
- [LossRequirementsOfSmallShares.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/GlobalTheory/LossRequirementsOfSmallShares.lean)

## 前一版本（62页）



## 最新文件

- [RH_Proof_53p_full.tex](RH_Proof_53p_full.tex)：不依赖外部章节文件的完整 53 页 LaTeX 源码（可直接 XeLaTeX 编译）
- [RH_Proof_53p.tex](RH_Proof_53p.tex)：53页主 LaTeX 源码（引用下列五个章节文件）
- [SigmaCube_F1.tex](SigmaCube_F1.tex)：σ 加法、平行四边形整性、立方分解与曲线 F1
- [RH_Proof_49p.tex](RH_Proof_49p.tex)：历史49页主 LaTeX 源码
- [IP_F1_source_proof.tex](IP_F1_source_proof.tex)：积分坐标提升、正反两向证明、椭圆曲线 F1 运输
- [PairRules_Dwork.tex](PairRules_Dwork.tex)：Dwork 整性判据与双扩张配对规则
- [B4_biextension_proof.tex](B4_biextension_proof.tex)：两种差分同余与驯性轨道平均
- [B4_to_real_kernel.tex](B4_to_real_kernel.tex)：真实 theta 核的标准局部数据与 (B4)
- [build.sh](build.sh)：XeLaTeX 两遍编译

编译环境需 XeLaTeX、ctex、TikZ、Noto Serif/Sans CJK SC。在本目录执行 `bash build.sh`，输出 `RH_Proof_53p.pdf`。

## 本版新增的立方积分推导

在 `CurveHyp` 的全部条件（尤其是整系数级数 `c`，`c(0,0)=-1`）和正规化 σ 加法公式成立时，严格推出

\[\operatorname{par}_F\phi=-\log(-c),\qquad \exp(\operatorname{par}_F\phi)=(-c)^{-1}\in\mathcal O[[X,Y]].\]

令 `B=[1/2]_F(F(Y,Z))`、`C=[1/2]_F(F(Y,[-1]_F Z))`、`A=F(X,B)`，则

\[\Delta_F^3\phi=\Pi_\phi(A,B)-\Pi_\phi(A,C)+\Pi_\phi(B,C)-\Pi_\phi(B,B).\]

这个四项恒等式及其整性后果现有完整纸面证明，故在给定几何输入下 `f1O` 的代数后半段已经闭合。**仍需从真实 Weierstrass 整模型证明 `CurveHyp` 中 `c` 的全部系数整性，并落实 `AddSgStar` 与真实模型的兼容性**；不能据此宣称完整证明链无条件闭合。

## 此前已闭合的数学引理

记 $q=p^2$、$\sigma$ 为无分歧整环的 Frobenius 提升，
\[
  \lambda_p(T)=\sum_{j\ge0}\frac{T^{p^{2j}}}{p^j},
  \qquad \Phi(G)=\sigma^2(G)(X^{p^2}).
\]
对常数项为零的有限变量级数 $G$，完整证明
\[
  G-\frac1p\Phi(G)\in\mathcal O[[X]]
  \quad\Longleftrightarrow\quad
  \exists!\,g\in(X)\mathcal O[[X]]:\ G=\lambda_p(g).
\]
从右到左使用 $(A-B)^{p^r}$ 的整除性；从左到右按总次数恢复 $g$ 的全部系数。这是原 Lean 的 `integral_part_lemma` 在高度二对数下的直接纸面证明。

同时证明：若 $\theta$ 是整系数形式群同态，且两个局部势函数的差具有整系数指数，则一阶双扩张条件 $F1$ 随 $\theta$ 传递。该结论对应 `transport_first_level_holds`。

## 仍在引用的实际椭圆曲线输入

`f1O` 用曲线立方积分公式（`cube`、`parO`）建立 Weierstrass 模型上的三变量指数整性。53页稿已经展开 `parO → cube → f1O` 的形式代数传递，但仍以真实曲线的 σ 加法公式、`CurveHyp` 的整性数据及实际模型识别为输入。全局的十一类损失 (III.138)、余体积周期 (S6) 及主不等式 (M) 也没有独立全部闭合。

## Lean 源码追踪

- [CurveHyp 精确定义](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/FrobeniusFibreCurves/CurveHyp.lean)
- [parO 的曲线整性推导](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/FrobeniusFibreCurves/LogarithmicSubstitution/InVarAddInVarNeZero.lean)
- [cube_identity 的四项代数恒等式](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/FrobeniusFibreCurves/LogarithmicSubstitution/ConstantCoeffEqZeroOfParallelogram.lean)
- [IP 定义与前提](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/LetterShift.lean)
- [原积分提升定理](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/KummerThetaLogarithms/IpNormPowSubPowLe.lean)
- [F1 的运输](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/KummerThetaLogarithms/CoboundaryCommutesHomomorphism.lean)
- [曲线双扩张积分](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/FrobeniusFibreCurves/FinalB.lean)
- [实际曲线到 F1 的连接](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/KummerThetaLogarithms/LubinTateLogIsArtinHasse.lean)

## 历史文件

- [44页版本](RH_Proof_44p.tex)
- [41页版本](RH_Proof_41p.tex)
- [38页版本](RH_Proof_38p.tex)


## 80页版新增：真实算术家族的损失接口

- [RH_Proof_80p_full.tex](RH_Proof_80p_full.tex)：独立编译版全文
- [RH_Proof_80p.tex](RH_Proof_80p.tex)：模块化主文件
- [RealFamilyLossInterface.tex](RealFamilyLossInterface.tex)：六页条件映射与有限求和证明
- [RealFamily_Loss_Audit.md](RealFamily_Loss_Audit.md)：Lean 十项输入的逐条索引

纠正 `clAt` 的真实分支顺序，核验 `PrimeClassLossHypotheses` 十项字段、`stLoss7` 的条件与量词。未独立重证全部上游算术性质，也未推出主不等式 (M)。
