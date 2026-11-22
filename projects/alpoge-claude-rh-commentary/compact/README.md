# 黎曼猜想：证明思路（38页）

以 178 页 QC17 中文译注为底稿，按解析归约、局部赋值、格与范数、主不等式的次序整理。保留原有译注，不覆盖旧稿。

## 文件

- [RH_Proof_38p.tex](RH_Proof_38p.tex)：主 LaTeX 文稿，正文插入下列补充章节
- [B4_to_real_kernel.tex](B4_to_real_kernel.tex)：从复乘局部数据、双扩张同余到实际 theta 核 (B4) 的衔接
- [build.sh](build.sh)：XeLaTeX 两遍编译脚本

编译环境需要 \`xelatex\`、\`ctex\`、TikZ、AMS 宏包以及 Noto Serif/Sans CJK SC 字体。在本目录执行：

\`\`\`bash
bash build.sh
\`\`\`

输出 \`RH_Proof_38p.pdf\`，预计 38 页（依字体和 TeX 发行版可能有细小差异）。

## (B4) 的严格依赖

本轮对照以下原始 Lean 定理建立了真实核的接口：

1. \`BeData\` 与 \`BeStd\`（椭圆曲线局部数据、Frobenius、轨道基与级数）
2. \`bHyps_of_beStd\`（\`BeStd\` 蕴含 (B1)–(B4)）
3. \`normalisedFamily_standardBases_integrality\`（实际整格标准基下的 theta 展开）
4. \`admissibleKernelSeries_inertPrimeNonConjugateFrob\`（传递至全部相关地方和实际核）

两种差分的整性对应 \`biextension_hypotheses_of_level_one\` 及 \`StdHyp.b4_of_coeff_subst_letterLog\`。当前文稿详细写出了这些条件的逻辑衔接、坐标代入和一个“整性不随形式对数代入自动保持”的独立反例。复乘曲线与双扩张的深层几何定理仍依据原始 Lean 开发，未在这份短文中独立重证。

特别注意：\`ThetaExpansionAllPlaces\` 对余因子 \`U\` 的要求是**所有系数整**，不强制 \`U(0)=1\`。因而 (T2) 中使用 \`U\in\mathcal O[[X]]\` 而不是单位级数条件。

## 对应源码

- [ProductZerothFirstParts.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Formalism/SharpRestriction/Divisibility/ProductZerothFirstParts.lean)
- [BeData.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Development/AbelianVarietyTheory/Definitions/GaloisGeometry/BeData.lean)
- [StandardSeriesBConditionsLargePrime.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/StandardSeriesBConditionsLargePrime.lean)
- [NormalisedFamilyStandardBasesIntegrality.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/NormalisedFamilyStandardBasesIntegrality.lean)
- [AdmissibleKernelSeriesInertPrimeNonConjugateFrob.lean](https://github.com/tamnd/riemann-lean/blob/main/lean/src/Development/AbelianVarietyTheory/Proofs/SatakeParameters/AdmissibleKernelSeriesInertPrimeNonConjugateFrob.lean)
