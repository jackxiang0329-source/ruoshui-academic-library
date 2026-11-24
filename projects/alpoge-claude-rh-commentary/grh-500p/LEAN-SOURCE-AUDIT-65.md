# 第八十三批固定源码审计：覆盖下降、相对对数算子与终端依赖

基线 7340e560d84f1c9d8424abf6f346f14a0f90121a（第508章）。固定 [Lean 镜像 7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。B = src/Development/AutomorphicSpectrum/Proofs/BlockDecomposition/；H = src/Development/WeilBound/CoreStatements/PadicHodgeComparison/HodgeSurjectivity/；A = src/Development/AutomorphicArithmetic/。实际读取下列文件或关键证明片段；不是内核重放。

| 文件 | Blob SHA | 核查范围 |
|---|---|---|
| B/SglMem.lean | 84a988b46e687fd552c81ea8513b4708ef07e193 | kill、step、up/down、lift、surj、sprop、surjS |
| B/FormConsMul.lean | b819e7689db0bc100d137adb3cd90ac0a4bed114 | lam_one、eta_diff、cone_apply、relNull_top |
| B/LamFamily.lean | dab2c60f2e9b0c00831203496acf29e885d41efc | lam_family、cov_kill |
| H/RelativeLiftCosieves/RelLiftOf.lean | 5c1237eeaadc12b14917ac64db198d6d9ad5fa08 | extZ、d_extZ、relLiftOf_pf |
| H/EtaleChartBaseChange/RelInjOf.lean | d755c7449cdfa0a998a8efc5e44199382239d9ed | ri_glob、relInjOf_pf |
| H/EtaleChartBaseChange/OptUCoverPre.lean | 6afbfd1c89893501256b9d3d72e52d26d0ee1969 | optU、capU_pre、relInj_loc |
| src/Main.lean | dbd5db70bc11b35f18fa5751216ab335321e7bfc | 五个终端声明 |
| src/Supplements/Kernels/MainTheorems.lean | 6a542d7ce969a791fd12ce575f587e6bc29044bf | allChi、claimAll、critAll、rhOfAll |
| src/Supplements/Kernels/MainTheoremsAll.lean | dfba1103254494332179b9c893fabe94ac6a45a1 | 导入入口 |
| src/Supplements/Kernels/MainTheoremsCritical.lean | 34d133d368c93518bf52927bada45b00ec5fe982 | 导入入口 |
| A/CharacterBoxes/MainConclusion.lean | ee340012ab19713a8acfecf8adc6a331cbc2f1a4 | everyCharacter_of_row、everyCharacter |
| A/CharacterBoxes/ClaimStrip.lean | 60b3e96d81c2cb7d821d14c978b38bd9fd0d97f8 | prim_zero、prim_reflect、strip、zeta |
| A/CharacterBoxes/EveryCharacter.lean | 6ac769568b67f85f33565ba3e1eef7b91f53c55f | EveryCharacter、plugWin、plugAll |
| src/Formalism/GammaFactorNonvanishing/CritLine.lean | 95fa4da5c50119db164aa93944d106f22fdb576d | critLine、rh_of_every |
| A/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean | 4cba179acd45ac08d3cad21f51c9b9d62715a9a4 | vwin_of_row |
| A/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean | a13ba1f8c38d4dbf2ddd809fbf9610a007936c24 | 终端调用、三条 Siegel–Weil 相关支路 |

另名称检索定位 TopMainZj.lean 的 automorphic_window_of_inputs → v_window_of_depth_zero_residual_bc_cm，以及 FockAnisoFree.lean 的 Sw47.weilUnitary → weilSiegelFormulaUnitary_of_two、weilThetaConvergence、PositivityTheory.Rg.Wsf.weilSiegelFormula。仅检索片段，不计入上表逐文件读取，也不视为传递依赖核验。

509：最高竖次数逐级消去，零次边界单列；总次数有限对角与逐元组乘积区分。
510：唯一非零同调行提升、相容右逆、增强行同构给 OneSurj。
511：主理想相对微分形式的楔积除法、单位变换差；乘 f 无核不可删。
512：lam_one 的线性构造、自然性、交叠差与 cone_apply；几何比较和 CovDesc 仍是输入。
513：cosieve 零延拓只在限制后与微分交换；RelLift 的相对闭代表。
514：Option 吹起覆盖、局部 ChartBij/IsoBij、MVBij 和 TopRes 的相对零回传。
515：Main → allChi → everyCharacter_of_row；右半平面无零至临界线的条件归约。
516：三支 Siegel–Weil 相关直接调用，VWin 的 OpenImageCondition/baseChangeN/Row 输入；第211章反例仍未完成传递依赖隔离。

保留 CovDesc/ChartBij/IsoBij/OnIso、仿射形式比较、Gysin、Kunneth、权重迹、PD.invdR/LocTied、ConeLocal、Rees 局部 NI、Harris–Taylor、FixK/GeoStep、RowSrc、baseChangeN、VWin 和 Siegel–Weil 三支的实质依赖。未重读原 PDF、未独立 Lean kernel replay 或确认 XeLaTeX 编译；GRH 尚未独立证明。
