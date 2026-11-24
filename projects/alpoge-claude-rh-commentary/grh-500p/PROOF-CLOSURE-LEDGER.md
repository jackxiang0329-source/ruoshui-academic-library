# 终端证明义务台账（闭合阶段 01，v0.108）

基线 31bc65523cb7d9cd7e113e964168910a40292c26；固定源 [7cbf7a0](https://github.com/CocoSgt/riemann-hypothesis-lean/tree/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4)。本表只记录实际读取的证明体直接调用；不是完整传递依赖图。状态：P=中文条件式数学归约完成；S=源码直接调用已核对；O=底层义务未闭合；V=仅外部验证，不是本轮内核重放。S/P 均不表示独立证明整个定理。

| ID | 节点 | 直接必要输入（按证明体） | 状态 |
|---|---|---|---|
| T1–T2 | riemannHypothesis / riemannZeta_eq_zero_re | rhOfAll → rh_of_every → rh_of_right + allChi | P |
| T3 | LFunction_ne_zero_of_half_lt_re | allChi | S |
| T4 | LFunction_eq_zero_re | claimAll.2.1 → Claim.strip allChi | P |
| T5 | LFunction_eq_zero_re_of_isPrimitive | critAll → critLine allChi | P |
| H | allChi | UpperTheory.FinalTheorems.everyCharacter | S |
| H1 | everyCharacter | everyCharacter_of_row galoisLocalGlobalStrong_recParameter | S |
| G | galoisLocalGlobalStrong_recParameter | galoisRepresentations_of_thetaLift tLiftK | S |
| G1 | galoisRepresentations_of_thetaLift | galoisLocalGlobalStrong_of_geometry_lift geoOne_holds up | S/O |
| G2 | tLiftK | tLift_holds_k | S/O |
| L | recTExists | artEx, cuspEx, exists_isLExt, extDim, extTw, extDual, extInj, extDepth, typeIff 等 | S/O |
| W | vwin_of_row | automorphic_window_of_inputs (OpenImageCondition.mk h) baseChangeN h | S/O |
| W1 | automorphic_window_of_inputs | v_window_of_depth_zero_residual_bc_cm + cm_abelian_inputs_from_literature | S/O |
| J | everyCharacter_of_row | every_character_of_literature_of_vWin ⟨h,recTExists,h⟩ (vwin_of_row h) | S |
| J1 | every_character_of_literature_of_vWin | published_results_eigen, published_results_first, theta_integrals_agree_and_local_matching_of_literature 的两个分量, topCovolSlim2_use_alt_alt, local_langlands_gl_recT_exists_of_literature, VWin | S/O |
| J2 | every_character_of_theta_integrals_local_matching | every_character_of_green_v_win; green_of_regular; nonempty_hyps_definite_side_of_closed_bound; boundAtTwoThree_linked_of_recT; parametersOfDependence | S/O |
| B | 第211章 SchwartzBruhatConvergence | 文本命中为定义与 SiegelWeilPureFormCase 的前件；没有完整证明项依赖图 | O |
| Q | 全文排版与逻辑一致性 | 207 个直接 input（无重复路径）；第1–18章未合订；实际编译待核验 | O |

## 固定源证据

| 路径（相对于 src） | Blob SHA |
|---|---|
| Main.lean | dbd5db70bc11b35f18fa5751216ab335321e7bfc |
| Statements.lean | 1cd1bce93344065936b2b392b23306254e0785ef |
| Supplements/Kernels/MainTheorems.lean | 6a542d7ce969a791fd12ce575f587e6bc29044bf |
| Supplements/Kernels/MainTheoremsAll.lean | dfba1103254494332179b9c893fabe94ac6a45a1 |
| Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean | ee340012ab19713a8acfecf8adc6a331cbc2f1a4 |
| Development/AutomorphicArithmetic/CharacterBoxes/ClaimStrip.lean | 60b3e96d81c2cb7d821d14c978b38bd9fd0d97f8 |
| Formalism/GammaFactorNonvanishing/CritLine.lean | 95fa4da5c50119db164aa93944d106f22fdb576d |
| Formalism/GammaFactorNonvanishing/RhOfRight.lean | 3604637147a33e72248faddd775ea750e7846ead |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/RowSrc.lean | f769999ac5e49241993e5efbf81e4d2cded18acd |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/IntegralStructures/GaloisRepresentationsOfThetaLift.lean | 869a5e68fcff90c1ee29a6dae75594ed8a59ada9 |
| Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/ThetaParseval/ThetaKernels/TLiftK.lean | e9101ee7d8551561a1d6ca3b18fdcfe84dbfc713 |
| Development/AutomorphicArithmetic/Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean | 268786576f96cb5a2cea5fab2da4cf4f291c1116 |
| Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/VwinOfRow.lean | 4cba179acd45ac08d3cad21f51c9b9d62715a9a4 |
| Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/TopMainZj.lean | 23b7a05606074da30e6f8eb3b3821e877a968d3e |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean | a13ba1f8c38d4dbf2ddd809fbf9610a007936c24 |
| Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/SiegelEisensteinSecondTermHypotheses.lean | 42abe20ee235820aaa924dbabce5e1d2c2540380 |

## 审计边界及附录规则
* 不把 import 图、结构体所有字段、搜索结果当作证明项传递依赖；直接传参证明可能未被下游使用，必须查 elaborated proof term。
* 第211章反例保留。固定第205–212章 blob 6a344dc632a8d6b7d2404a15bfcb7bae17d8d828；从终端名称搜索命中不能证明反例隔离。待运行 proof-term 工具并复核实际语义。
* 现有 main.tex 是历史全稿/资料附录入口（19–708）。新 closure-main.tex 为主链入口。历史编号与交叉引用先保持，不删旧文件。第677–684与685–692的范数、tau、MultPoly、列界、IUnfold 主题重叠；前者的 Cartan 覆盖与后者的截面构造不完全重复。仅将两组完整材料作为主链附录引用，不宣称整批无依赖或删除独有部分。
* 第1–18章未合订，不能把690章视为完整稿。所有终端依赖尚未遍历，不给闭合率。源码 P 级归约与 Lean 验证严格分列。
* 经典函数方程及 Gamma 无零点采用精确 Mathlib 声明：DirichletCharacter.LFunction_changeLevel、DirichletCharacter.IsPrimitive.completedLFunction_one_sub（由源码 hψ'.completedLFunction_one_sub 调用）、Complex.Gammaℝ_ne_zero_of_re_pos、riemannZeta_one_sub、riemannZeta_zero、DirichletCharacter.LFunction_modOne_eq。纸面对应参见 NIST DLMF §25.15(i) 式25.15.4–5、§25.4 式25.4.1、§5.2(i)。深层文献引用须另核对定理的假设、版本及精确归一，不以书名代替证明。

下一优先级：展开 J2 的 Top.every_character_of_green_v_win 与 nonempty_hyps_definite_side_of_closed_bound，再与旧第564、579–588章逐项映射；并行追踪 G1 的几何 realization 与 theta lift 两条输入。只有取得终端依赖图后才可判定旁支。不另增加编号章。
## J2 的下一层闭合：已核对真实证明体

- TopPlug.lean（blob c51cb6b5bd4bf2944ace89e00a2990da16bd519a）：取 la=3/2>1，消去 Nonempty HypsAlt 得实际见证，利用 shape_closed_link_n_of_green、forall_goal_of_shape_of_hyps 构造 TopG；对每个 PChar 由 supplyChi ψ (hV ψ) 构造 HostExW。应用 zeroFreeAll_of_topG，再以 imprimitive 得 H。此为条件式归约，未将 HypsAlt 存在性标记为完成。
- ZeroFreeAllOfTopG.lean（blob 54d1b4b84e8c4b97c98379f0bf1bd6bf2f3b2da1）：对每个 ψ，hypV_of_cls 取阈值 Fm.x1+1；eFamC_of_cls 取指数4与同一阈值，使用 Fm.L_x 与 Fm.L_eps。TopG 给 eD,eL,ε₁ 与全窗口连通族；把同一个 Fm 的类条件 c 转成 EFamC、c.1、d，连同 level_gm_le_on_family_scales、formB 送入 zeroFreeOn_of_tiedWin_cyc。不得以稀疏采样点代替全窗口。旧第564章等已展开该机制，现列为主链支撑，不重写新章。
- SiegelEisensteinSecondTermHypotheses.lean（同上固定 blob）：实际先构造 hS=FunctionalsSeparate，继而 hRat=RowRat、hFit=ConstantFunctionFits。evaluation_grid_of_join 给 CF1 与网格评价供给，rowFun_at_gridA_alt 给 CF0 与行函数供给。取 C=max(CF0,CF1) 后，两条供给分别由 C≥CF1、C≥CF0 同时成立。参数、GridA(C)、extensionWithOrigin 及 AtProperty 必须用同一个 C；由 open0 与 open_and_linked_of_stronger_extension_alt 运输 OpenParameterStatements，再结合 hX 供给 linked_bundles_l3。最终 hypotheses_nonempty_of_unramified_exponents_alt P hRat hL C GridA(C) hEv (hN C) hFun hL3 得 HypsAlt。此处证明了组装的量词与共同阈值，不独立证明各深层供给。

## 构建和验收实测

- 新主链稿 closure-main.tex 已实际进行 XeLaTeX/latexmk 编译：临时源码 Git blob 哈希 4315b86d313fd29de3cd0404b7cda831d96b92e1，与仓库回读一致；PDF 3页；最终日志未出现 undefined references、multiply-defined labels、undefined citation/reference，且未见 overfull/underfull 或 Warning。已生成页面预览并检查正文页面。仅证明新入口可编译，不是数学验证或历史全稿编译。
- 历史入口 main.tex 的207个直接 input 路径没有重复；未完成对全部文件的递归检查。audit/check_tex.py 已提交，用于两入口的递归输入、标签、引用与引文报告；其正则检查仅是预检。
- .github/workflows/grh-closure-tex.yml 已提交，分别编译 closure-main 与 main，并保存预检、PDF、日志。本轮可用运行查询未返回该 push 的工作流记录，且该接口仅过滤 PR 运行；不得宣称全稿 CI 成功。
- audit/TerminalDeps.lean 已提交：对五个根追踪类型与定义/定理/opaque 证明体常量，并扩展归纳类型及 recursor 元数据，保留 witness parent，输出未解析项与五个 #print axioms。尚未在固定上游环境编译运行；不可把工具设计等同已获得依赖图，亦不能把 syntactic reachability 直接等同语义必要性。
