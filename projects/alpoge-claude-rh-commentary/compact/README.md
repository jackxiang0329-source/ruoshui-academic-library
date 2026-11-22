# 黎曼猜想：证明思路（49页）

本版沿原44页稿推进局部算术整性；对照原始 Lean 源码，将 Frobenius 积分条件 `IP` 的坐标提升完整改写为全次数系数证明，并建立一阶双扩张条件 `F1` 的整坐标运输定理。原来的各版 LaTeX 和178页译注均保留。

## 最新文件

- [RH_Proof_49p.tex](RH_Proof_49p.tex)：49页主 LaTeX 源码（使用下列四个章节文件）
- [IP_F1_source_proof.tex](IP_F1_source_proof.tex)：积分坐标提升、正反两向证明、椭圆曲线 F1 运输
- [PairRules_Dwork.tex](PairRules_Dwork.tex)：Dwork 整性判据与双扩张配对规则
- [B4_biextension_proof.tex](B4_biextension_proof.tex)：两种差分同余与驯性轨道平均
- [B4_to_real_kernel.tex](B4_to_real_kernel.tex)：真实 theta 核的标准局部数据与 (B4)
- [build.sh](build.sh)：XeLaTeX 两遍编译

编译环境需 XeLaTeX、ctex、TikZ、Noto Serif/Sans CJK SC。在本目录执行 `bash build.sh`，输出 `RH_Proof_49p.pdf`。

## 本轮新闭合的数学引理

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

`f1O` 用曲线立方积分公式（`cube`、`parO`）建立 Weierstrass 模型上的三变量指数整性。该深层定理在49页中文稿中尚未独立重证。全局的十一类损失 (III.138)、余体积周期 (S6) 及主不等式 (M) 也没有独立全部闭合。

## Lean 源码追踪

- [IP 定义与前提](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/LetterShift.lean)
- [原积分提升定理](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/KummerThetaLogarithms/IpNormPowSubPowLe.lean)
- [F1 的运输](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/KummerThetaLogarithms/CoboundaryCommutesHomomorphism.lean)
- [曲线双扩张积分](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/FrobeniusFibreCurves/FinalB.lean)
- [实际曲线到 F1 的连接](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/KummerThetaLogarithms/LubinTateLogIsArtinHasse.lean)

## 历史文件

- [44页版本](RH_Proof_44p.tex)
- [41页版本](RH_Proof_41p.tex)
- [38页版本](RH_Proof_38p.tex)
