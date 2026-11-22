# III.6 真实算术家族的损失假设核查

本文件逐项核查 Lean 形式化实现中从实际的算术数据 \`ldAt\` 到 \`PrimeClassLossHypotheses\` 和 \`stLoss7\` 的依赖。对应完整版中文 PDF 为80页；完整的六页 LaTeX 扩展可在当前对话中获取。

## 1. 真实数据与分类

- \`PsAt L\`：\`p < bndP L\`、素数且 \`InertK D p\` 的有限集合。
- \`sAt L K\`：\`p < ceil X'\` 且满足 \`G.Cand D L K p\` 的候选集合。
- \`TTv D\`：真实标签集合 \`D.host.TT\` 经 \`A.val\` 的映像。
- \`ldAt X K C bo\`：固定全部局部指数、权重、增益、分母修正、\`loG\`、\`flG\` 的数据记录。

必须纠正一种容易造成论证错误的口头分类：\`clAt\` **首先判定 \`p ∉ L.drop\`，成立则返回 \`served\`**；只有 \`p ∈ L.drop\` 时，才继续依次判 \`high\`、\`second\`、最后 \`first\`。对被服务素数的上界 \`p ≤ X''\` 另外来自 \`served_le\`，不能仅凭分类顺序推出。

令 \`m = card (SizeData₂.lifts D)\`、\`T = card (TTv D)\`。对应 \`card_lifts\`、\`card_TTv\` 和 \`ParTie\` 得到
\[
\operatorname{unitU}(P,m,T)=Tmb.
\]

## 2. PrimeClassLossHypotheses 十项字段

1. 标签集合非空：\`ChosenTT\`。
2. 所选素数为奇素数：\`mem_PsAt\`、\`two_not_inert\`。
3. \`Sig p ≥ 0\`：\`Sig_nonneg\`。
4. 候选权重小和 \`lhsW ≤ x^{-9}\`：\`ChW_at\`、\`cands_eq\`、\`ParTie\`。
5. 坏轨道加权计数 \(\le T x^{-2+\varepsilon}\)：\`ChBadp_at\`、\`bad_card_at\`。
6. \`ioP\` 被 \`Sig\` 逐素数控制：\`ioP_le\`。
7. 局部参数与赋值、增益、损失相容：\`lossHyp_at\`；其中关键的 \`loss_bound_at\` 使用 \`LinkG_at\` 提供的局部增益。
8. 第一类素数的阶数、窄带控制：\`firstHyp_at\`。
9. 第二类素数属于候选集合且超过阈值：\`second_spec\`。
10. 已服务素数处未服务标签意味着坏轨道：\`unserved_bad\`。

这十项与 \`loss_setting_family\` 中构造 \`PrimeClassLossHypotheses\` 的十个字段逐项对应，不应把它们当作已由组合预算本身自动得到。

## 3. 三项独立可核的有限求和

**未服务标签：** 设 \(\mathcal T\setminus\mathcal T_p\subseteq\mathcal B_p\)，非空时 \(p\in\mathcal R\)，且
\[
\sum_{p\in\mathcal R}\frac{\log p}{p}|\mathcal B_p|\le R.
\]
由有限集合包含及非负性立刻得到
\[
\sum_{p\in\mathrm{served}}4ma\frac{\log p}{p}|\mathcal T\setminus\mathcal T_p|\le4maR.
\]
取 \(R=T x^{-2+\varepsilon}\)，即为 \`out_discriminant_bound\`。

**第二类阈值：** 设 \(\theta>0\)，定义
\[
W(p)=2\,\mathbf1_{\{\mathrm{Sig}(p)>\theta\}}+4\,\mathrm{Sig}(p),\quad
\Lambda=\sum_{p\in\mathcal S}\frac{\log p}{p}W(p).
\]
由 \`second_spec\` 可得
\[
4amT\sum_{\mathrm{second}}\frac{\log p}{p}\le2amT\Lambda.
\]

**分母指标：** 逐项应用
\(\mathrm{io}(p)\le4amT\,\mathrm{Sig}(p)/p\)，得到
\[
\sum_{p\in\mathcal S}(\log p)\,\mathrm{io}(p)\le amT\Lambda.
\]
这里左端是 \(\log p\) 权重，不能将其误改为 \((\log p)/p\)。由 \`ChW_at\` 的 \(\Lambda\le x^{-9}\)，上述两项分别是 \`tSecondD\` 和 \`tIoD\` 的真实预算。

## 4. 从记录到家族的量词

\`loss_setting_family\` 将具体 \`PtH\`、\`LinkG_at\`、\`ParTie\`、\`ChBadp_at\`、\`ChW_at\` 数据转换为 \`PrimeClassLossHypotheses\`。随后 \`joint_discriminant_eventually\` 在固定 \(\varepsilon,e,K\) 后提供足够大的起点，给出
\[
ASK-Ga\le(3P.C+13)Tmb,\qquad IO\le Tmb.
\]
通过 \`P.C ≤ K ≤ |K|\`，得到 \`losses_of_small_share_weight\` 使用的常数 \`3|K|+13\`。

关键量词区别：\`losses_of_small_share_weight\` 的结论仍为 **\`ChW_at → Loss_at\`**，它不负责选权重；\`chosenW_of\` 从 \`LinkG\` 给出 \`ChosenW\`，再由 \`lossF_of_7W\` 组合。家族成员的统一性来自有限多个起始规模的最大值，不存在对所有 \(\varepsilon\) 都统一的固定 \(x_0\)。

这项核查只闭合了分类逻辑、字段识别、有限求和与量词输送。上游算术性质 \`PtH\`、\`LinkG_at\`、\`lossHyp_at\`、\`firstHyp_at\` 仍需独立的纸面证明；其存在于 Lean 源码不等于在中文讲义中已全部重证。

## 5. 对应 Lean 源文件

- [SuppSat.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/GlobalTheory/SuppSat.lean)
- [PowFourLtCeilThresholdPrime.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/GlobalTheory/PowFourLtCeilThresholdPrime.lean)
- [LossRequirementsOfSmallShares.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/LocalToGlobal/GlobalTheory/LossRequirementsOfSmallShares.lean)
- [PrimeClassLossHypothesesSatisfiable.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/SizeWindowBrackets/PrimeClassLossHypothesesSatisfiable.lean)
- [DiscriminantSettingSatisfied.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/SizeWindowBrackets/ChainSlopeWindows/DiscriminantSettingSatisfied.lean)
