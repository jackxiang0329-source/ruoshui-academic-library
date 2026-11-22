# 黎曼猜想：证明思路（44页）

本版在原41页基础上，继续展开双扩张配对规则的严格推导，保留原有译注与历史版本。

## 最新文件

- [RH_Proof_44p.tex](RH_Proof_44p.tex)：44页主文件，调用三个增补章节
- [PairRules_Dwork.tex](PairRules_Dwork.tex)：多变量 Dwork 整性判据、形式群配对规则、三重差分及系数公式
- [B4_biextension_proof.tex](B4_biextension_proof.tex)：双扩张差分同余与驯性轨道平均
- [B4_to_real_kernel.tex](B4_to_real_kernel.tex)：真实 theta 核的标准局部数据与 (B4)
- [build.sh](build.sh)：XeLaTeX 两遍编译

在此目录执行 \`bash build.sh\`，生成 \`RH_Proof_44p.pdf\`。

## 本轮已写出证明的命题

1. 在完备无分歧 $p$-进整环中，
   \[
   \exp H\in1+\mathfrak m\mathcal O[[X]]
   \iff H-p^{-1}\varphi(H)\in\mathfrak m\mathcal O[[X]].
   \]
2. 在一阶双扩张条件及整系数形式坐标提升成立时，局部双扩张的两种配对差分均指数整。
3. 双扩张余边经形式对数化后，两种缺口均为同一三重差分，其多项式系数由多项式系数公式给出。

**依赖边界：** 从 \`IP\` 到整系数坐标的提升依赖原始形式化定理 \`integral_part_lemma\`；真实椭圆曲线满足 \`F1\` 仍使用原稿几何构造。纸面算术导出尚未完成主不等式 (M)。

## 原始 Lean 对应

- [配对规则的形式推导](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/KummerThetaLogarithms/SubstFirstCoboundaryThree.lean)
- [积分坐标提升](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/KummerThetaLogarithms/IpNormPowSubPowLe.lean)
- [双扩张同余的轨道传递](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/TorsionIntegrality/GaussSumParity/KummerThetaLogarithms/BiextensionHypothesesOfConditions.lean)

---

## 历史版本

- [RH_Proof_41p.tex](RH_Proof_41p.tex)
- [RH_Proof_38p.tex](RH_Proof_38p.tex)
- [B4 驯性范数整性判据](../notes/B4_驯性范数整性判据.md)
