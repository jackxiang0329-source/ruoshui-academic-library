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

## 闭合阶段02（v0.109）：同一行见证、窗口及三个汇合点

基线 c02004e640c957c19594e855fa93b15be06d9274。以下为固定上游 7cbf7a0 的实际读取证明体，不是内核依赖扫描结果。正文新增 closure-joins.tex，而不是另增历史编号章。

| 义务 | 本轮进展 | 保留条件 |
|---|---|---|
| H-prim | 完整本原化；χ非主推出诱导本原ψ非主，故 s=1 时非主情形也涵盖；Euler 修正因子在 Re s>0 非零 | 本原右半平面无零点 |
| H-win | C=eD+eL+7 在 ε 前固定，ε=min(ε₁/2,d/[2(|C|+1)])，d=min(Re s−1/2,1/2)，θ=1/2+d/2；完整窗口经阈值 max(1,x₁,Y₀) 截取后仍完整 | 实际族供给、Gm估计、Landau核心 |
| J-row | RowL.and、RowL.elim、Row.elim 的同一 slot、bundle、族、选择函数逻辑已纸面展开 | 每一原始行供给、ExBL、memberTop |
| J-hyps | nonempty_hyps_of_allRows_alt 明确传入 WuDecayOfGap、RowsFinDim、TypeP、RowNGP、RowMainEqP、质量/体积比及 genusMassAt_two | 这些输入的中文证明与传递审计 |
| G | coreAll_of → rest → Row0.row0b，分别来自 seed、cong、TLiftK、congPhi、descOffT、limFinOdd、spherical/unlinked/Iwahori 相容 | 实际几何及局部整体相容 |
| W | LemmaK、四类计数 I/II/III/V → HVCore.of_four_alt；同一 hK 用于窗口 401 和计数归约 | 实际计数、patching、FW 等供给 |
| B | 仍未取得实际证明项可达图 | 不能断言第211章反例已隔离 |

### FormB 精确归约（新增闭合目标 F）

LevelFamily.lean 构造有限指标集合 KEPT 的子类型，权 a(ψ)=1（ψ=PChar.one）或 Λ.wt ψ。后者按源定义为1或 (3o+1)⁻¹，o∈ℕ，故严格正。若本原 ψ 是主特征，则导子为1，故源 CharFamily 的 adm 条件成立。将主特征从有限和中析出，以 Gz_eq、gChi_eq 得 Gm(F,y)=Λ.Gm(y)；其余项在 erase one 上权一致。ZeroFree(F,θ) 与 Λ.ZeroFreeAbove(θ) 只是同一索引的子类型量词运输，不改 L 函数。保留 Gz_eq、gChi_eq 的实际定义识别。

Imports.lean 的 formB 取 δ=la−1>0、C=1，把每个完整区间 [Y,Y^la] 原样送入 zeroFree_of_rpow_window，不是把 x 的局部估计当作最终全局界。WindowHypOfRpow.lean 取非负支配 R(y)=|C|y^θ，对 Y≥1：
∫_[Y,Y^(1+δ)] R(y)y^(−θ−1)dy = |C|δ log Y。
对任意 η>0，令 K=|C|δ≥0；log Y≤Y^(η/2)/(η/2)，选 Y 足够大使 Y^(η/2)≥K/(η/2)，于是 K log Y≤Y^η。若 K=0 自动成立。选窗口起点≥max(Y₀,Y₁)，则支配函数连续且在闭有界正区间可积，满足 WindowHyp。lemmaL 调用 poleData、windowHypU_of_windowHyp、landau_window；对 θ<Re s<1 的零点用 zeroSet 成员及 landau_window 排除；对 Re s≥1 由 CharFamilyLFunctionNeZeroOfOneLeRe（主模1用 riemannZeta_ne_zero_of_one_le_re，非主用 DirichletCharacter.LFunction_ne_zero_of_one_le_re）排除。后者是 Lean 的总定义；中文解析叙述只在非极点处断言函数值非零。本轮将 FormB 从笼统义务精确缩减为 poleData / landau_window / WindowHypU / Gz_eq / gChi_eq 的真实证明依赖，不能声称已独立证明这几个底层定理。旧第565–572、563–564章作为支撑材料，避免重复。

### 本轮实际固定源文件（20项）
A=src/Development/AutomorphicArithmetic；T=A/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries；G=A/Foundations/GaloisRepresentations；V=A/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases；F=src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses；D=A/DedekindLFunctions/LandauTheorems；B=src/Development/AbelianVarietyTheory/Definitions/GlobalTwisting。

| 文件 | Blob SHA |
|---|---|
| T/HypothesesNonemptyOfUnramifiedExponents.lean | c0ce994aa86f737b707b5617fb10bcfb35c0117e |
| G/IntegralStructures/Development.lean | 4d4d9506494734f28fce7d39bac1a50650ecf148 |
| G/IntegralStructures/GeometricFlagBases/WeightOneGeometricRealization.lean | 4af6c909184001b272f7bfc504eac4606dcda763 |
| G/ThetaParseval/ThetaKernels/TPGHolds.lean | c621b46b313d554ed00af05fb0ab8eb4c5050c60 |
| T/ShapeOf.lean | 236d0eadd60b292bd0a832114f8c4a6253131250 |
| A/CharacterBoxes/Imprimitive.lean | 97cbdce9fcc91c4f0dcc25fef62daf4c95724afa |
| T/NonemptyHypsOfAllRows.lean | 6a09205dfc3e57486ecbc27517072f3c27f09a51 |
| V/WindowBoundOfLiteratureLevel.lean | 01c499108485b16d33791a9e46fbb1e2af865522 |
| F/TopWin.lean | a6ac464a67f99a546566ee3a3e0fd1db1f4c2550 |
| A/CharacterBoxes/ClassSel.lean | bb17cd650ebccefed17812bdc2c16cf7d4c3d8b1 |
| F/ExplicitFormulaErrorOfHostConditions.lean | ed60b4b997cd4703713660b185b9e43fd95559a1 |
| F/Window.lean | 099d96fec932b03a505ea79a81c45bcc3fbf0ea3 |
| B/EventuallyAllScaleContextsAndOfBoth.lean | 9cf715e78a3b56d5730b0a8795f9599561bc00ed |
| B/ValidForConstructedPointClassesEventuallyWorking.lean | 6f511130184c1e9d96637efe81b84fe54d7ec8ec |
| V/HVCore.lean | f4b900eb48df14f16eea03d08b7d9ef077f3d4a1 |
| A/PrimitiveCosets/LevelFamily.lean | d08c25d0cb674297482bec9a235401c14bfb22fa |
| A/PrimitiveCosets/Imports.lean | 2dc9b4e690951c66ffe443e279fcada259bcce13 |
| D/WindowHypOfRpow.lean | dde1c159371538875c28374574ca7e452b0450d9 |
| D/lemmaL.lean | 6c37aebd05121b6d68e3532d8529f0ce8357386f |
| D/CharFamilyLFunctionNeZeroOfOneLeRe.lean | e3aaad883b956e2d45c50bdf6d58367d6f9ef109 |

### 实际构建及附卷修复
- closure-main.tex blob 88b144924ad7bfeae7fae4bf09d5d5a3e1dee787；closure-joins.tex blob 72f755ee915ccb6667286b30c567580e67c6b788；与实际临时编译文件 git hash-object 一致。latexmk/XeLaTeX 输出5页；最终日志无未定义引用/引文及重复标签，存在一处 0.11343pt overfull hbox（非致命）。
- 固定基线末16个输入文件实际回读，128个 chapter 命令与128个 label 命令；其中13个有文本模式下划线候选，共399条候选行（此为候选计数，不等于数学错误）。已逐项修复 621–628 的3条和669–676的58条候选行，回读相同扫描规则均为0，章节/标签保留。修复提交 4572df342f12c4ba71b8483a55c9781d1b1f2d1d、d1657b2f7f0db56c53d16069e783186c671d4fcd。其余候选待审，不能机械全局转义数学下标。
- 完整207文件批量读取触及连接器工具调用上限，未生成完整 archive-static 报告。CI 状态接口返回空列表，不代表编译成功。历史主入口未完成全量编译；Lean TerminalDeps 未执行。既未删除旧内容，亦未证明其全局非必要性。
- 后续优先在固定源读 poleData、landau_window 的实际链并与旧章节映射；并核对 HypsAlt 中实际使用的 WuDecayOfGap、RowsFinDim、RowNGP、RowMainEqP；执行依赖图与历史全稿编译，不再将主链输入仅按章节数衡量。


## 闭合阶段03（v0.110）：解析终端完整证明

新增 closure-landau.tex，并由 closure-main.tex 直接纳入；没有新增历史编号章。

- **F-PoleData（纸面闭合，经典输入除外）**：精确使用 ramp(y/n−1)_+，非主特征加 yL'/L(1)，模1减 y log y 加 (1+γ)y。Fubini 的绝对积分和由 Σ(log n)n^(−σ)/[σ(σ−1)] 支配；主特征用 f=(s−1)ζ(s) 在1处延拓、f(1)=1、f'(1)=γ；分子在1为0，可除以 s−1。共同极点留数 −Σ a_i(m_i+m'_i)/[2ρ(ρ−1)] 非零且实极点为正。固定族增长常数明确，与窗口位置无关。
- **F-Landau（纸面闭合）**：Gamma 尾核与单侧正部上界，最近极点两分支和 Cauchy 系数矛盾在主稿内连续给出。采用与源等价的概率尾估计，不冒称相同数值常数或逐 proof term 复刻。参数次序为固定族、θ、δ、σ、几何半径，随后选 η 与 U；不需要最右零点存在。
- **F-FormB（数学判据闭合）**：完整幂宽窗口到 Laplace 积分，再排除极点。LevelFamily 的定义识别承接 v0.109；实际算术窗口供给、TopG、HypsAlt 未证明。四个终端归约及 H 不再把 Landau 判据当作额外未证假设。
- **经典无零线**：Euler 乘积及 3+4cos t+cos2t≥0 排除 Re s=1 非实零点，实点1非主情形引用 DLMF 25.15.9；主特征的极点不当作零点。ζ Laurent 展开引用 DLMF 25.2.4；Dirichlet 级数、Euler 乘积引用 25.15.1–4。此节的证明仅依赖经典理论，不调用目标 H；不能推广为全工程无循环已经审计。

### 固定 Lean 证据（7cbf7a0）
以下文件均位于 src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/，已实际读取证明体：
| 文件 | Blob SHA |
|---|---|
| mellinGchiOfNeOne.lean | 675a25d278977948c8327f0e1e2e31fb3a990a7d |
| mellinGchiModOne.lean | 11776c96437e9a4e53fbc3ff06c5e2e8e3c640bc |
| GchiGrowth.lean | 0adbad2399f91f6cd547c9195d4464ccb5512d45 |
| GchiConj.lean | 63cdd6a1ec3e729a5465803a19ebcf5ab9c9577c |
| poleData.lean | 1f7fdc4409d2f1185700764c51d5c17a907d76e1 |
| landauWindow.lean | 7915058f10b33a52652290cd887cbccdc00e676a |
| CharFamilyLFunctionNeZeroOfOneLeRe.lean | e3aaad883b956e2d45c50bdf6d58367d6f9ef109 |

### 验收边界
主稿静态扫描：23 个 label、25 个 ref/eqref；重复标签 0、未定义引用 0、未定义引文 0。静态检查不等于编译。
Actions run 45349301049（提交 1b3a6da）实际返回 failure，作业列表 2 项；不得宣称本次全稿编译通过。未运行 Lean 传递公理审计，未经过独立专家复核，不宣称数学创新或独立完整 GRH。
下一步优先实际 level_gm_le_on_family_scales 的算术误差与全窗口供给、J2 的 definite-side 构造和 WuDecayOfGap，避免重复已闭合解析判据。

修订后主入口增加中文摘要，closure-joins 同步已完成判据。最终三文件回读静态检查：23 个标签、26 处引用、重复 0、缺失引用 0、缺失引文 0；两个 input 均存在。run 45349301049 两个作业（main 与 closure-main）均 failure 且 steps=[]，无编译日志，不能归因于 TeX 错误。主稿及附卷的实际编译仍待验收。


## 闭合阶段04（v0.111）：算术窗口的有限群及尺寸误差

基线 c2f0cd76f498fe6c084ed9509a175e2e330dcd19。新增 closure-arithmetic.tex，纳入中文主稿，不新增历史编号章。独立完成陪集份额的有限群证明、对偶计数和 SizeWindows 数值证明；条件式完成字符搬移、正权识别、补集求和、最后指数吸收及同一宿主阈值。所有条件均保留，未证明实际宿主或算术间隙存在。

| 节点 | 本轮实际证明 | 仍待独立核验 |
|---|---|---|
| A-card/share | 商群对偶大小 4o；份额误差 oΔ|T| | 真实 Shares 供给 |
| A-read | 保留集双射、正权识别、补集的 4o 项上界 | Artin 本原读取、HostAx、EAtH.bdG |
| A-size | 四项系数 2,2,4,2；10→22→26；21/8+3/8=3 | SizeData₂、RestSize 的真实供给 |
| A-move | 按平凡、保留、补集三类控制，统一 A1；保留 DerivInt 前件 | derivative_integral_all、ch_balance |
| A-absorb | eD+eL+6 到 +7，阈值 (1+4o)^(1/ε) | ch_top、CharacterBalanceMoves.core |
| A-window | 同一 F、同一 i0、同一 TT、最大阈值 | ChainTied、EFamC、TopG、HostExW |

固定源 7cbf7a0；P=src/Development/AutomorphicArithmetic/PrimitiveCosets；D=src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems；S=src/Formalism/SizeWindowBrackets。
| 路径 | Blob SHA |
|---|---|
| P/LevelGmLeOnFamilyScales.lean | de994949e6fd2d7238cfcb1c19d361ccdfe904fc |
| P/WindowInequalityOfArtinInputs.lean | c349e34925ac26b8bc76bd36e9b91562f86d6b8d |
| P/CoreGm.lean | 3ba7a590e84c5993882ea6c5dcf9fdbed5f07d4d |
| P/CoreAtH.lean | 0ba3621036f19146e7e67fa9c0e8a1c38661a097 |
| P/CardPsiA.lean | 4fe4ded735dd1ba55db3a01fc181ad794a2c4a0a |
| P/TopsSum.lean | da934dfb2e0eabfccea5df2c4177fcf0c01c3f43 |
| P/PrimRead.lean | 3960cf3e7d166f6664405a0d5fcb995924621ffb |
| P/GmAEq.lean | 2f1a763f43d65eea1f6e61018c8b70c02d2dfa03 |
| P/SigALe.lean | e9c80e2017ec149ac559bc20c184b9264b9ec0c2 |
| P/charsA.lean | 7d6a3faa3f6dcc1923a65473d848d8da0601e7a2 |
| D/ChCore.lean | 878f5077bc382426c7da988e5a375b85deeaa7de |
| D/ChTop.lean | ce06a34a9e0b1b332e10d3b7efb04a06e9ab77f5 |
| S/GrowthBoundGivesRiemannHypothesis.lean | a3ece4b4aea97a95ba2977fa9e8d437e72677774 |
| S/ChainSlopeWindows/LipschitzWeightAndMinimum.lean | 4012be2d32b5475bb420d1cd8da4aa1ebb4c6e6b |

实际依赖：ch_top → each_unit_bound_statement、errX5at_le、BNBoundsU；ch_core → derivative_integral_all、one_char、CharacterBalanceMoves.core、size_windows_split、proposition_size_bound。后两条主链仍有必要输入未闭合。本轮所有新增数学证明均不调用 H，但不据此宣称全图无循环。尤其 bdG 只作用于宿主补集，必须独立追溯；禁止用目标 GRH 供给。未运行 Lean 内核重放；没有独立专家复核；没有宣称学术创新或无条件 GRH。实际编译需另据日志核验。


### v0.111 实际验收补录
提交 c9a82f0d6f06eab2b80adc39d66a1c83b8106869，新增正文 blob 91c381f18712d8a74dd79c300ce0af3ed06a0c04。四文件静态扫描 30 标签、34 引用，重复及缺失均为0。Actions 45349867247、45349867340 均 failure；后者主稿与历史入口作业 138293329151、138293329468 均无 steps 数据，日志下载返回 404 BlobNotFound。不能归因于 TeX 源码，不能宣告编译通过。

## 闭合阶段05（v0.112）：有限 Fourier 平衡至尺寸括号

新增 closure-balance.tex，主稿连续纳入，不增加历史章号。
- B-ortho：有限群分歧陪集正交性、补集符号字符和；primVal 的素数幂与平凡字符计算为定义层恒等式，实际 Artin 识别另计。
- B-exact：三类素数分别给2、0、1系数，有限截断严格无误差，主项与 De 的复数等式纸面闭合（HostFactsS、权及截断前件保留）。
- B-thick：厚项和薄项的逐点误差、X'/3 的阈值与2f计数；LipW、ThinScales 仍须实际供给。
- B-average：子群正交性与所有平移的平均，严格推出 QδY/2≤E+2Q/x；取 arith-move 的 Y 后接 arith-size，不再把 CharacterBalanceMoves.core 当作额外黑箱。

固定源 7cbf7a0；D=src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems；S=src/Formalism/SizeWindowBrackets/ChainSlopeWindows。
| 文件 | Blob SHA | 证明项 |
|---|---|---|
| D/ChBalance.lean | 37648715bcf507e086374e8cc476ee746fd274f4 | askExp, ch_balance |
| S/StronglyIrreducible.lean | 94a385f59f3781ae6b1ab4beddc73850708a2bc6 | colour_sum, primitive_value_trivial, primitive_value_pow, ortho_coset, orthogonality_ramified, inner_eq |
| D/ChCore.lean | 878f5077bc382426c7da988e5a375b85deeaa7de | sum_A, sum_Th, th_le, core, ch_core |

剩余重点：ch_top 的间隙供给、lipschitz_weight_all、derivative_integral_all、ThinScales、HostFactsS 和真实 Artin 读取、全窗口 ChainTied/EFamC/TopG/HostExW、几何链。未做全 Lean 证明项传递审计及专家复核。主稿五文件静态扫描 35 标签、43 引用，重复、未定义引用和引文均0；不等于 TeX 实际编译。


## 闭合阶段06（独立附录 v0.113）：统一搬移与权函数稳定性

基线主稿保持 v0.112；新增 audit/v0113/uniform_bounds.tex，实际 XeLaTeX 单独编译退出0，2页，源 blob eafc592e3d469e5bf54a7468eb91e972f92d40e6 与本地哈希一致。初等证明 Ψ(t)≤3t、-1-log2≤A(t)-log t≤3，给出 DerivInt 的绝对常数 Cd=4，完整重构 LipW 的系数3及主特征差的符号处理。仅在 DerivInt 实际所需 y,z≥1 范围闭合，不冒称替代源 GzLipschitz 全命题。已将显式假设、源码映射、文献定位及贡献与复核状态分别归档于 audit/v0113/。ThinScales 上游定位 thinChoice_host→QH.thin、QH.small_zeros、hbox；bdG 上游 boundedTw→PairGood.bounds。二者尚未闭合。未运行 Lean 内核；全文编译仍未通过，未安排到外部专家，禁止宣称已证明 GRH。


## 闭合阶段07（独立附录 v0.114）：薄尺度积分与素数对窗口

新增 audit/v0114/thin_pair.tex（实际 XeLaTeX 退出0，3页，blob 846bf10884b026ff28191eabc97cdbdd9e2772a1）；共2定理4引理。闭合有限导子的 NoExc、尾积分、主/非主特征平滑积分识别、盒高度的对数范围和 kappa4 最后常数吸收。QH.thin 条件式归约至实际 psi_thin；其经典无零区、显式公式和零点计数输入未闭合。PairGood.bounds 直接追到 pairEx→pair_exists→pair_share→stage1/stage2，后两阶段坏集合控制尚未闭合；kappa4_loglog 的盒估计仍开放。完整映射、参数、局部循环审计及构建记录见同目录三份 Markdown。主稿维持 v0.112，不冒称全文编译或独立专家复核通过。无无条件 GRH 结论。


## 闭合阶段08（v0.115）：中文字体修复、全窗口坏集桥梁

修复 v0.114 中文字体及 Unicode 映射，新增 audit/v0115/thin_pair_zh.tex、stage_window.tex，两份实际编译退出0、均3页，源码哈希核对。条件式闭合 bad_share 的截断导数、变点均方与二进窗口和；闭合 stage 坏集并集及 stage1/2 参数相容性。真实 meanSqK、count_bad、count_a、box_of_S、诱导唯一性与同余构造仍开放。主稿维持 v0.112，全文编译及独立复核未完成。
